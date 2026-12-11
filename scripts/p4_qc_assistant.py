"""Local, read-only-CVAT QC helper. Human review results are written only on explicit confirmation."""

from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import os
import re
from pathlib import Path
import threading
from urllib.parse import urlencode
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
from labkit.qc_contract import FIELDS, LEVELS, CODES, LOTS, population, valid_reviews
from scripts import p4_finalize

QUEUE = ROOT / "local/p4/qc_review_queue_preliminary.csv"
CVAT_DEMO_QUEUE = ROOT / "local/p4/cvat/lo6_qc_review_queue_preliminary.csv"
OFFICIAL = ROOT / "ket-qua/qc.csv"
SESSION = ROOT / "local/p4/qc_assistant_session.json"
STATE_LOCK = threading.Lock()


def load_env(path=ROOT / ".env"):
    """Load simple KEY=VALUE entries without printing any secret values."""
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def lot_files():
    return {lot: (ROOT / "ket-qua" / f"{lot}_fixed.json"
                  if (ROOT / "ket-qua" / f"{lot}_fixed.json").is_file()
                  else ROOT / "data" / lot / "prelabel.json") for lot in LOTS}


def load_queue(path=None):
    path = path or (OFFICIAL if p4_finalize.official_queue_valid() else CVAT_DEMO_QUEUE)
    if not path.is_file():
        raise ValueError(f"Chưa có hàng chờ QC: {path}")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def cvat_url():
    return os.environ.get("CVAT_URL", "http://localhost:8080").rstrip("/")


def connect_cvat(task_id, job_id):
    load_env()
    from cvat_sdk import make_client
    url = cvat_url()
    username = os.environ.get("CVAT_USERNAME") or os.environ.get("CVAT_USER")
    password = os.environ.get("CVAT_PASSWORD")
    token = os.environ.get("CVAT_TOKEN")
    if not token and (not username or not password):
        raise ConnectionError(".env cần CVAT_TOKEN hoặc CVAT_USERNAME và CVAT_PASSWORD.")
    credentials = ("", token) if token else (username, password)
    client = make_client(url, credentials=credentials)
    return client, client.tasks.retrieve(task_id), client.jobs.retrieve(job_id)


def _shape_index(task, job):
    meta = task.get_meta()
    frames = {Path(frame.name).stem.removesuffix("_pcd"): i for i, frame in enumerate(meta.frames)}
    labels = {label.id: label for label in task.get_labels()}
    shapes = job.get_annotations().shapes
    by_frame_pp = {}
    for shape in shapes:
        if getattr(getattr(shape, "type", None), "value", "") != "cuboid" or len(shape.points) != 16:
            continue
        label = labels[shape.label_id]
        spec = {attr.id: attr.name for attr in (getattr(label, "attributes", None) or [])}
        attrs = {spec.get(attr.spec_id): attr.value for attr in (getattr(shape, "attributes", None) or [])}
        pp_id = str(attrs.get("pp_id", "")).strip()
        frame = next((name for name, index in frames.items() if index == shape.frame), None)
        if frame:
            by_frame_pp.setdefault((frame, pp_id), []).append((shape, label, attrs))
    return frames, by_frame_pp


def select_shape(frame_exists, by_frame_pp, frame, pp_id, class_name, source=None):
    """Use a unique pp_id match, or exact geometry if the source has no pp_id."""
    if not frame_exists:
        return None, "Frame không có trong task CVAT"
    if not str(pp_id).strip():
        if not source:
            return None, "Không có pp_id hoặc hình học gốc để đối chiếu"
        matches = [shape for shape, label, attrs in by_frame_pp.get((frame, ""), [])
                   if label.name == class_name and not geometry_warnings(shape, source, attrs)]
        if len(matches) != 1:
            return None, f"Hình học khớp {len(matches)} shape; cần đối chiếu thủ công"
        return matches[0], ""
    matches = [(shape, label) for shape, label, _attrs in by_frame_pp.get((frame, str(pp_id).strip()), [])
               if label.name == class_name]
    if len(matches) != 1:
        return None, f"pp_id/class khớp {len(matches)} shape; cần đối chiếu thủ công"
    return matches[0][0], ""


def resolve_task(task_list, group, lot, prefer_review=False):
    expected = f"D25-{group}-{lot}".casefold()
    if prefer_review:
        candidates = [task for task in task_list if str(getattr(task, "name", "")).casefold() == f"{expected}-review"]
        if candidates:
            return (candidates[0], "") if len(candidates) == 1 else (None, "Có nhiều task bản sửa")
    matches = [task for task in task_list if str(getattr(task, "name", "")).casefold() == expected]
    return (matches[0], "") if len(matches) == 1 else (None, f"expected one exact task, found {len(matches)}")


def resolve_job(jobs, frame_index):
    matches = [job for job in jobs if int(job.start_frame) <= frame_index <= int(job.stop_frame)]
    return (matches[0], "") if len(matches) == 1 else (None, f"expected one job covering frame, found {len(matches)}")


def geometry_warnings(shape, source, attrs=None):
    """Flag CVAT geometry that differs materially from the exact sampled final version."""
    points = list(map(float, shape.points[:9]))
    xyz = [float(source[k]) for k in ("x", "y", "z")]
    dims = [float(source[k]) for k in ("length", "width", "height")]
    warnings = []
    center_delta = math.dist(points[:3], xyz)
    yaw_delta = abs((points[5] - float(source["yaw"]) + math.pi) % math.tau - math.pi)
    ratios = [points[i+6] / dims[i] for i in range(3)]
    if center_delta > .30:
        warnings.append("Tâm cuboid lệch >0,30 m so với file QC cuối")
    if yaw_delta > math.radians(10):
        warnings.append("Yaw lệch >10° so với file QC cuối")
    if any(abs(ratio - 1) > .15 for ratio in ratios):
        warnings.append("Kích thước lệch >15% so với file QC cuối")
    exact = (all(math.isclose(a, b, rel_tol=0, abs_tol=1e-3) for a, b in zip(points[:3], xyz))
             and all(math.isclose(a, b, rel_tol=0, abs_tol=1e-3) for a, b in zip(points[6:9], dims))
             and yaw_delta <= 1e-3)
    if not exact and not warnings:
        warnings.append("Annotation CVAT không khớp số liệu hình học của file QC cuối")
    attrs = attrs or {}
    expected_attrs = {"pp_id": source.get("pp_id"), "pp_score": source.get("score"), "warn": source.get("warn")}
    for key, expected in expected_attrs.items():
        if expected is None or expected == "":
            continue
        actual = attrs.get(key)
        if key == "pp_score":
            try:
                matches = math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=0.011)
            except (TypeError, ValueError):
                matches = False
            if not matches:
                warnings.append(f"CVAT attribute {key} differs from the final file")
        elif str(actual or "").strip() != str(expected).strip():
            warnings.append(f"CVAT attribute {key} differs from the final file")
    if bool(getattr(shape, "occluded", False)) != bool(source.get("occluded", False)):
        warnings.append("CVAT occluded flag differs from the final file")
    return warnings


def cvat_records(queue):
    load_env()
    from cvat_sdk import make_client
    url = cvat_url()
    username = os.environ.get("CVAT_USERNAME") or os.environ.get("CVAT_USER")
    token = os.environ.get("CVAT_TOKEN")
    password = os.environ.get("CVAT_PASSWORD")
    if not token and (not username or not password):
        raise ConnectionError(".env cần CVAT_TOKEN hoặc CVAT_USERNAME và CVAT_PASSWORD.")
    client = make_client(url, credentials=("", token) if token else (username, password))
    try:
        task_list = client.tasks.list()
        team = (ROOT / "TEAM.md").read_text(encoding="utf-8")
        group_match = re.search(r"^- Mã nhóm:\s*(\S+)", team, re.MULTILINE)
        if not group_match:
            raise ValueError("Cannot determine group code from TEAM.md")
        group = group_match.group(1).strip().upper()
        records, task_ids, job_ids = {}, set(), set()
        frame_counts, shape_counts = {}, {}
        files = lot_files()
        source_docs = {}
        for row in queue:
            key = (row["lot"], row["frame"], row["box_id"])
            rec = {"shape_id": None, "mapped": False, "version_matched": False, "geometry": {}, "warnings": [], "url": ""}
            task_ref, task_error = resolve_task(task_list, group, row["lot"],
                                                prefer_review=files[row["lot"]].name.endswith("_fixed.json"))
            if task_error:
                rec["warnings"].append(f"Chưa phát hiện task cho {row['lot']}")
                records[key] = rec
                continue
            task = client.tasks.retrieve(int(task_ref.id))
            jobs = list(task.get_jobs())
            if not jobs:
                rec["warnings"].append(f"Task {task.id} chưa có job")
                records[key] = rec
                continue
            frame_index = {Path(frame.name).stem.removesuffix("_pcd"): i
                           for i, frame in enumerate(task.get_meta().frames)}.get(row["frame"])
            selected_job, job_error = resolve_job(jobs, frame_index) if frame_index is not None else (None, "frame absent")
            if job_error:
                rec["warnings"].append(job_error)
                records[key] = rec
                continue
            job = client.jobs.retrieve(int(selected_job.id))
            if int(job.task_id) != int(task.id):
                raise ValueError(f"Job {job.id} thuộc task {job.task_id}, không phải task {task.id}.")
            frames, shapes = _shape_index(task, job)
            task_ids.add(int(task.id)); job_ids.add(int(job.id))
            frame_counts[int(task.id)] = len(frames)
            shape_counts[int(task.id)] = len(job.get_annotations().shapes)
            if row["lot"] not in source_docs:
                source_docs[row["lot"]] = json.loads(files[row["lot"]].read_text(encoding="utf-8"))
            source_boxes = source_docs[row["lot"]]["frames"].get(row["frame"], [])
            source_index = int(row["box_id"][1:]) - 1
            source_box = source_boxes[source_index] if 0 <= source_index < len(source_boxes) else {}
            source_pp = str(source_box.get("pp_id", "")).strip()
            pp_id = str(row.get("pp_id", "") or source_pp).strip()
            shape, mapping_error = select_shape(row["frame"] in frames, shapes, row["frame"], pp_id,
                                                row["class"], source_box)
            if mapping_error:
                rec["warnings"].append(mapping_error)
            else:
                x, y, z, _rx, _ry, yaw, length, width, height = map(float, shape.points[:9])
                rec.update(shape_id=int(shape.id), mapped=True, geometry={"x": x, "y": y, "z": z,
                    "length": length, "width": width, "height": height, "yaw_deg": math.degrees(yaw) % 360,
                    "bottom_z": z-height/2, "occluded": bool(shape.occluded)})
                shape_attrs = next(attrs for candidate, _label, attrs in shapes[(row["frame"], pp_id)]
                                   if candidate is shape)
                version_warnings = geometry_warnings(shape, source_box, shape_attrs)
                rec["version_matched"] = not version_warnings
                rec["warnings"].extend(version_warnings)
                base = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}.get(row["class"])
                bounds = {"Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
                          "Truck": ((2, 16), (1.5, 2.6), (.8, 4.1)), "Bus": ((10, 18.5), (2.5, 3.1), (3, 3.5)),
                          "Cyclist": ((1.6, 3.5), (.5, 1.5), (1.4, 2)), "Pedestrian": ((.3, .9), (.3, .9), (.9, 1.95))}.get(row["class"])
                if bounds and any(not lo <= v <= hi for v, (lo, hi) in zip((length, width, height), bounds)):
                    rec["warnings"].append("Kích thước ngoài khoảng tham chiếu theo class")
                if base is not None and abs(rec["geometry"]["bottom_z"] - base) > .3:
                    rec["warnings"].append("Đáy box lệch mốc class trên 0,30 m; cần xác nhận bằng quan sát")
                if math.hypot(x, y) > 50:
                    rec["warnings"].append("Tâm box xa hơn 50 m")
            query = {"frame": frames[row["frame"]]} if row["frame"] in frames else {}
            if rec["shape_id"] is not None:
                query.update(object=rec["shape_id"], serverID=rec["shape_id"], type="shape")
            rec["url"] = f"{cvat_url()}/tasks/{task.id}/jobs/{job.id}?{urlencode(query)}"
            records[key] = rec
        return {"connected": True, "task_ids": sorted(task_ids), "job_ids": sorted(job_ids),
                "frame_counts": frame_counts, "shape_counts": shape_counts, "records": records}
    finally:
        client.close()


def save_session(reviews):
    SESSION.parent.mkdir(parents=True, exist_ok=True)
    hashes = {lot: p4_finalize.payload_hash(path) for lot, path in lot_files().items() if path.is_file()}
    SESSION.write_text(json.dumps({"hashes": hashes, "reviews": reviews}, ensure_ascii=False, indent=2), encoding="utf-8")


def read_session():
    current_hashes = {lot: p4_finalize.payload_hash(path) for lot, path in lot_files().items() if path.is_file()}
    if not SESSION.is_file():
        if p4_finalize.official_queue_valid():
            try:
                return {"|".join(row[field] for field in ("lot", "frame", "box_id")): row
                        for row in load_queue(OFFICIAL) if row.get("reviewer")}
            except (OSError, ValueError, KeyError):
                return {}
        return {}
    try:
        saved = json.loads(SESSION.read_text(encoding="utf-8"))
        return saved.get("reviews", {}) if saved.get("hashes") == current_hashes else {}
    except (OSError, ValueError):
        return {}


def save_review(payload):
    key = (payload.get("lot", ""), payload.get("frame", ""), payload.get("box_id", ""))
    with STATE_LOCK:
        if not p4_finalize.official_queue_valid():
            raise ValueError("Pipeline chưa sẵn sàng hoặc hàng chờ/hash chính thức không hợp lệ.")
        rows = load_queue()
        row = next((item for item in rows if (item["lot"], item["frame"], item["box_id"]) == key), None)
        if row is None:
            raise ValueError("Mẫu không tồn tại trong hàng chờ hiện tại.")
        expected_hash = payload.get("lot_sha256")
        current = population(lot_files())
        live = {(lot, frame, box, label): digest for lot, frame, box, label, digest in current}
        identity = (row["lot"], row["frame"], row["box_id"], row["class"])
        if expected_hash != row.get("lot_sha256") or live.get(identity) != row.get("lot_sha256"):
            raise ValueError("Hash/dữ liệu đổi sau khi lấy mẫu. Kết quả chưa được ghi; cần tạo lại queue.")
        reviewer = str(payload.get("reviewer", "")).strip()
        code = str(payload.get("code", "")).strip().upper()
        level = str(payload.get("level", "")).strip()
        if not re.fullmatch(r"P[1-5]", reviewer) or code not in {"OK", *CODES} or (code == "OK" and level) or (code != "OK" and level not in LEVELS):
            raise ValueError("Chọn reviewer thật, mã OK/E1–E8 và mức lỗi hợp lệ.")
        live_record = cvat_records([row])["records"].get(key, {})
        if not live_record.get("mapped") or not live_record.get("version_matched"):
            raise ValueError("CVAT không ánh xạ đúng shape hoặc annotation lệch phiên bản cuối; chưa ghi review.")
        row.update(reviewer=reviewer, code=code, level=level, note=str(payload.get("note", "")).strip())
        save_session({f"{a}|{b}|{c}": {"reviewer": reviewer, "code": code, "level": level,
                                      "note": row["note"], "lot_sha256": row["lot_sha256"]}
                      for a, b, c in keyids(rows) if row_for(rows, (a, b, c)).get("reviewer")})
        # The official CSV is the same template and contains only explicit reviewer confirmations.
        OFFICIAL.parent.mkdir(parents=True, exist_ok=True)
        temp = OFFICIAL.with_suffix(".csv.tmp")
        with temp.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        temp.replace(OFFICIAL)
        return sum(bool(item.get("reviewer")) for item in rows)


def row_for(rows, key):
    return next(item for item in rows if (item["lot"], item["frame"], item["box_id"]) == key)


def keyids(rows):
    return [(item["lot"], item["frame"], item["box_id"]) for item in rows]


def page(queue, records, index, reviews, cvat_error="", official=False):
    row = queue[index]
    key = (row["lot"], row["frame"], row["box_id"])
    target = records.get("records", {}).get(key, {})
    geo = target.get("geometry", {})
    stats = " · ".join(f"{name} {geo[name]:.2f}" for name in ("x", "y", "z", "length", "width", "height", "yaw_deg") if name in geo)
    warnings = "; ".join(target.get("warnings", [])) or "Không có cảnh báo hình học tự động"
    prior = reviews.get("|".join(key), {})
    codes = ["OK"] + [f"E{i}" for i in range(1, 9)]
    levels = ["", "nang", "chinh", "nhe"]
    def options(values, chosen):
        return "".join(f'<option value="{html.escape(v)}" {"selected" if v == chosen else ""}>{html.escape(v or "—")}</option>' for v in values)
    review_form = f"""<form method="post" action="/review"><input type="hidden" name="index" value="{index}"><input type="hidden" name="lot_sha256" value="{html.escape(row.get('lot_sha256',''))}">
    <div class="grid"><div><label>Reviewer (chỉ điền reviewer thật)</label><input name="reviewer" value="{html.escape(prior.get('reviewer',''))}" placeholder="P1–P5" required></div><div><label>Kết quả</label><select name="code">{options(codes, prior.get('code',''))}</select></div><div><label>Mức độ (để trống nếu OK)</label><select name="level">{options(levels, prior.get('level',''))}</select></div><div><label>Ghi chú tùy chọn</label><input name="note" value="{html.escape(prior.get('note',''))}"></div></div>
    <p><label><input type="checkbox" name="confirm" value="yes" required> Tôi đã trực tiếp kiểm tra đúng frame/cuboid trên CVAT và xác nhận kết quả này.</label></p><button type="submit">Lưu xác nhận và sang mẫu kế</button></form>""" if official and target.get("mapped") and target.get("version_matched") else "<p class='warn'><b>Chỉ xem.</b> Review bị khóa đến khi mẫu chính thức, mapping và phiên bản annotation đều khớp.</p>"
    return f"""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>P4 QC Assistant</title>
    <style>body{{font:16px Segoe UI,sans-serif;background:#f3f6fa;color:#142238;max-width:940px;margin:30px auto;padding:0 20px}}main{{background:white;border-radius:12px;padding:24px;box-shadow:0 4px 20px #17314a18}}.muted{{color:#52657b}}.warn{{background:#fff1d6;padding:12px;border-radius:8px}}label{{display:block;margin:12px 0 4px}}select,input,textarea,button{{font:inherit;padding:9px;border:1px solid #a8b7c9;border-radius:6px}}button{{cursor:pointer;background:#1a5480;color:white}}a{{display:inline-block;margin:12px 8px 12px 0}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}@media(max-width:650px){{.grid{{grid-template-columns:1fr}}}}</style>
    <main><h1>P4 QC Assistant</h1><p class="muted">Mẫu {index+1}/{len(queue)} · đã xác nhận {sum(bool(v) for v in reviews.values())} · {html.escape(row['lot'])} / {html.escape(row['frame'])} / {html.escape(row['box_id'])} · pp_id {html.escape(row.get('pp_id',''))}</p>
    <p>Class: <b>{html.escape(row['class'])}</b> · Shape ID: <b>{html.escape(str(target.get('shape_id') or 'chưa ánh xạ'))}</b> · {"khớp identity + phiên bản" if target.get('mapped') and target.get('version_matched') else "chưa xác minh identity/phiên bản"}</p>
    <p>Geometric data (m, yaw degrees): {html.escape(stats or "CVAT unavailable")}</p><p class="warn">{html.escape(warnings)}{('<br>'+html.escape(cvat_error)) if cvat_error else ''}</p>
    {('<a target="_blank" rel="noreferrer" href="'+html.escape(target['url'], quote=True)+'">Mở frame/cuboid này trong CVAT</a>') if target.get('url') else ''}
    {review_form}
    <a href="/?i={max(index-1,0)}">← Mẫu trước</a><a href="/?i={min(index+1,len(queue)-1)}">Mẫu sau →</a><p class="muted">Chỉ metadata/annotation geometry được đọc từ CVAT; không tải/chuyển ảnh, point cloud hay BEV tới AI.</p></main></html>"""


def serve(host="127.0.0.1", port=8765):
    from scripts.p4_finalize import finish
    pipeline = finish()
    print(f"P4 pipeline: {pipeline.get('message', 'ready')}")
    if pipeline.get("validation"):
        print("QC còn thiếu/không hợp lệ: " + "; ".join(pipeline["validation"]))
    official = p4_finalize.official_queue_valid()
    queue = load_queue(OFFICIAL if official else CVAT_DEMO_QUEUE)
    records, error = {"records": {}}, ""
    try:
        records = cvat_records(queue)
        print(f"CVAT connected: tasks {records['task_ids']}, jobs {records['job_ids']}, frames {records['frame_counts']}, shapes {records['shape_counts']}; {sum(x['mapped'] for x in records['records'].values())}/{len(queue)} queue items mapped.")
    except Exception as exc:
        error = f"CVAT hiện không kết nối được: {type(exc).__name__}: {exc}"
        print(error)
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                index = max(0, min(int(self.path.split("i=")[-1].split("&")[0]) if "i=" in self.path else 0, len(queue)-1))
                body = page(queue, records, index, read_session(), error, official).encode()
                self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
            except Exception as exc:
                self.send_error(500, str(exc))
        def do_POST(self):
            try:
                from urllib.parse import parse_qs
                data = parse_qs(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode())
                payload = {key: values[0] for key, values in data.items()}
                if not official:
                    raise ValueError("Đang ở chế độ xem 11 candidate sơ bộ; review chưa mở tới khi có bản cuối.")
                if payload.get("confirm") != "yes":
                    raise ValueError("Cần xác nhận đã kiểm tra thực tế trên CVAT.")
                index = int(payload["index"])
                row = queue[index]
                payload.update({field: row[field] for field in ("lot", "frame", "box_id", "class")})
                saved = save_review(payload)
                self.send_response(303); self.send_header("Location", f"/?i={min(index+1,len(queue)-1)}"); self.end_headers()
                print(f"Explicit reviewer confirmation saved; {saved}/{len(queue)}")
            except Exception as exc:
                body = ("<!doctype html><meta charset=utf-8><p>Chưa lưu: " + html.escape(str(exc)) + '</p><a href="/">Quay lại</a>').encode()
                self.send_response(409); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers(); self.wfile.write(body)
        def log_message(self, fmt, *args):
            if args and str(args[1]) not in {"200", "303"}:
                super().log_message(fmt, *args)
    print(f"P4 QC Assistant: http://{host}:{port}  (Ctrl+C để dừng)")
    ThreadingHTTPServer((host, port), Handler).serve_forever()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8765, type=int)
    serve(**vars(parser.parse_args()))
