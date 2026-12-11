"""Prepare or finish the P4 QC handoff from final artifacts and explicit human reviews."""

import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from labkit.qc_contract import FIELDS, LOTS, population, valid_reviews
from scripts.qc_sample import draw, validate, summary

DATA, OUT = ROOT / "data", ROOT / "ket-qua"
QC, MANIFEST = OUT / "qc.csv", ROOT / "local/p4/qc_sample_manifest.json"
SEED = "DangAnhTuyen"


def final_files():
    """Use only the six final files explicitly supplied by P2."""
    return {lot: OUT / f"{lot}_fixed.json" for lot in LOTS}


def payload_hash(path):
    doc = json.loads(path.read_text(encoding="utf-8"))
    payload = json.dumps(doc["frames"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def read_rows(path=None):
    path = path or QC
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != list(FIELDS):
            raise ValueError(f"{path}: header must match the official QC template")
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path}: row width does not match the official QC template")
        return rows


def finalized():
    report = OUT / "batch_report_sau_sua.json"
    files = final_files()
    if not report.is_file() or not all(path.is_file() for path in files.values()):
        return False, "Chưa có đủ sáu file cuối và ket-qua/batch_report_sau_sua.json."
    doc = json.loads(report.read_text(encoding="utf-8"))
    if (not isinstance(doc, list) or not doc
            or any(not isinstance(row, dict) or row.get("lot") not in LOTS
                   or not isinstance(row.get("flag"), bool) or row.get("type") not in
                   {"L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE"}
                   or not isinstance(row.get("evidence"), dict) for row in doc)
            or {row["lot"] for row in doc} != set(LOTS) or len({row["lot"] for row in doc}) != len(LOTS)):
        return False, "batch_report_sau_sua.json sai schema hoặc chưa đủ sáu lot."
    for lot, path in files.items():
        source = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(source.get("frames"), dict):
            raise ValueError(f"{lot}: file cuối thiếu object frames")
        original = json.loads((DATA / lot / "prelabel.json").read_text(encoding="utf-8"))
        if set(source["frames"]) != set(original["frames"]):
            raise ValueError(f"{lot}: phiên bản cuối không có cùng frame inventory với lô gốc")
    from src import batch_checks
    recomputed, _flags, _table = batch_checks.run(batch_checks.find_lots(DATA, OUT))
    if doc != recomputed:
        return False, "batch_report_sau_sua.json does not match a fresh audit of the six current final files."
    return True, ""


def official_queue_valid(files=None):
    """True only for the deterministic queue pinned to the current confirmed finals."""
    files = files or final_files()
    try:
        ready, _reason = finalized()
        if not ready or not QC.is_file() or not MANIFEST.is_file():
            return False
        current = manifest(files)
        pinned = json.loads(MANIFEST.read_text(encoding="utf-8"))
        rows = read_rows()
        eligible = set(population(files))
        expected = draw(files, SEED, 60, 8)
        identity = lambda row: tuple(row.get(k, "") for k in ("lot", "frame", "box_id", "class", "lot_sha256"))
        return (pinned == current and len(rows) == len(expected)
                and [identity(row) for row in rows] == [identity(row) for row in expected]
                and all(identity(row) in eligible for row in rows))
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
        return False


def manifest(files):
    eligible = population(files)
    return {"seed": SEED, "sample_n": min(60, len(eligible)), "minimum_per_lot": 8,
            "files": {lot: {"path": str(path.relative_to(ROOT)), "sha256_file": hashlib.sha256(path.read_bytes()).hexdigest(),
                            "sha256_frames": payload_hash(path)} for lot, path in files.items()},
            "eligible_count": len(eligible)}


def write_manifest(value):
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def prepare():
    ready, reason = finalized()
    if not ready:
        return {"ready": False, "message": reason, "queue": "local/p4/cvat/lo6_qc_review_queue_preliminary.csv",
                "official": False}
    files = final_files()
    current = manifest(files)
    rows = read_rows()
    if rows:
        identities = {(r["lot"], r["frame"], r["box_id"], r["class"], r["lot_sha256"]) for r in rows}
        eligible = set(population(files))
        expected = {(r["lot"], r["frame"], r["box_id"], r["class"], r["lot_sha256"])
                    for r in draw(files, SEED, 60, 8)}
        stale = identities != expected or len(identities) != len(rows) or not identities <= eligible
        if stale:
            if any((r.get("reviewer") or "").strip() for r in rows):
                archive_dir = ROOT / "local/p4/stale_qc"
                archive_dir.mkdir(parents=True, exist_ok=True)
                old_digest = hashlib.sha256(QC.read_bytes()).hexdigest()[:12]
                archive = archive_dir / f"qc_stale_{old_digest}.csv"
                if not archive.exists():
                    archive.write_bytes(QC.read_bytes())
                status_message = f"Prior review archived at {archive.relative_to(ROOT)} because final data changed; seeded queue redrawn."
            else:
                status_message = "Unanswered sample changed; seeded queue redrawn against current final hashes."
            # Replace the stale queue only after preserving any completed reviewer data locally.
            rows = []
        elif rows:
            write_manifest(current)
            return {"ready": True, "created": False, "count": len(rows), "message": "Official queue is pinned to current final file hashes."}
    chosen = draw(files, SEED, 60, 8)
    QC.parent.mkdir(parents=True, exist_ok=True)
    temp = QC.with_suffix(".csv.tmp")
    with temp.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader(); writer.writerows(chosen)
    temp.replace(QC)
    write_manifest(current)
    return {"ready": True, "created": True, "count": len(chosen),
            "message": locals().get("status_message", "Seeded official queue created from all six pinned final versions.")}


def finish():
    status = prepare()
    status["qc_complete"] = False
    status["group_checkpoint_complete"] = False
    if not status.get("ready") or status.get("blocked"):
        return status
    files = final_files()
    rows = read_rows()
    issues = validate(rows, population(files))
    status["reviewed"] = len(valid_reviews(rows, set(population(files))))
    if issues:
        status["validation"] = issues
        return status
    report = summary(rows, set(population(files)))
    batch_report = json.loads((OUT / "batch_report_sau_sua.json").read_text(encoding="utf-8"))
    update_decision(report, files, batch_report)
    update_ticket(report)
    update_workbook_summary(report, files)
    update_individual_report(report, files)
    status["qc_complete"] = True
    status["qc_report"] = report
    checked = subprocess.run([sys.executable, "-m", "labkit", "--checkpoint", "lock"], cwd=ROOT,
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
    status["official_validator"] = {"returncode": checked.returncode,
                                    "output": (checked.stdout + checked.stderr).strip()}
    status["group_checkpoint_complete"] = checked.returncode == 0
    return status


def _replace_section(path, marker, content):
    old = path.read_text(encoding="utf-8")
    if marker in old:
        old = old.split(marker, 1)[0].rstrip()
    path.write_text(old + "\n\n" + marker + "\n\n" + content.rstrip() + "\n", encoding="utf-8")


def update_decision(report, files, batch_report):
    audit_path = OUT / "audit_log.csv"
    audit_counts = {lot: 0 for lot in LOTS}
    audit_findings = {lot: {} for lot in LOTS}
    if audit_path.is_file():
        with audit_path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                if row.get("lot") in audit_counts and row.get("opened") == "Y":
                    audit_counts[row["lot"]] += 1
                    if row.get("code"):
                        key = f"{row['code']}:{row.get('level', '')}"
                        audit_findings[row["lot"]][key] = audit_findings[row["lot"]].get(key, 0) + 1
    fix_counts = {lot: 0 for lot in LOTS}
    fix_path = OUT / "fix_log.csv"
    if fix_path.is_file():
        with fix_path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                if row.get("lot") in fix_counts and row.get("rechecked", "").strip().lower() in {"y", "yes", "true", "1"}:
                    fix_counts[row["lot"]] += 1
    batch_by_lot = {row["lot"]: row for row in batch_report}
    rows = ["Evidence from opened audit rows, rechecked fixes, P2's recomputed report, and confirmed QC. Evidence only; verdicts stay human-owned.",
            "| Lot | Opened audit boxes and findings | Fix rows rechecked | P2 batch result | QC reviews and confirmed code/level counts | Final frames SHA-256 |",
            "|---|---|---:|---|---|---|"]
    for lot in LOTS:
        item = report[lot]
        errors = "; ".join(f"{code}: {levels}" for code, levels in sorted(item["by_code_level"].items())) or "none"
        batch = batch_by_lot[lot]
        evidence = json.dumps(batch["evidence"], ensure_ascii=False, sort_keys=True)
        audit_detail = f"{audit_counts[lot]} opened; {audit_findings[lot] or 'no coded findings'}"
        qc_detail = f"{item['n']} reviews; {errors}"
        rows.append(f"| {lot} | {audit_detail} | {fix_counts[lot]} | {batch['type']} (flag={batch['flag']}; evidence={evidence}) | {qc_detail} | `{payload_hash(files[lot])}` |")
    _replace_section(OUT / "decision.md", "## QC evidence from audit, P2 report, and confirmed reviews", "\n".join(rows))


def update_ticket(report):
    # Keep TK-2's severity/verdict human-owned; append only direct sample-count evidence.
    p = OUT / "tickets/TK-2.md"
    if not p.exists():
        return
    item = report["lo6"]
    text = p.read_text(encoding="utf-8")
    marker = "## QC sau sửa từ reviewer đã xác nhận"
    if marker in text:
        text = text.split(marker, 1)[0].rstrip()
    counts = "; ".join(f"{code}: {levels}" for code, levels in sorted(item["by_code_level"].items())) or "không có lỗi được xác nhận"
    text += f"\n\n{marker}\n\nMẫu lo6: {item['n']} review đã xác nhận; đếm theo mã và mức: {counts}. QC không tự đổi nguyên nhân hoặc trạng thái ticket.\n"
    p.write_text(text, encoding="utf-8")


def update_individual_report(report, files):
    p = ROOT / "report/team/03083_NguyenThanhQuang.md"
    if not p.exists():
        return
    lines = ["QC chính thức sau sửa đã đạt validator dữ liệu: 60 mẫu trở lên nếu đủ population, tối thiểu 8 mẫu mỗi lô nếu đủ box; mỗi hàng có xác nhận reviewer thật.",
             "| Lô | Số review | Lỗi nặng | Lỗi đáng kể | Hash payload frames cuối |", "|---|---:|---:|---:|---|"]
    for lot in LOTS:
        item = report[lot]
        lines.append(f"| {lot} | {item['n']} | {item['nang']} | {item['chinh']} | `{payload_hash(files[lot])}` |")
    lines.append("Các số chỉ lấy từ `ket-qua/qc.csv` đã validate; hàng chờ thử nghiệm và cảnh báo hình học tự động không được tính là review.")
    _replace_section(p, "## QC Assistant · kết quả review đã xác nhận", "\n".join(lines))


def update_workbook_summary(report, files):
    from scripts.build_workbook import refresh_qc_summary
    refresh_qc_summary(ROOT / "ket-qua/P4_QC_workbook.xlsx", report, files)


if __name__ == "__main__":
    try:
        result = finish()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(0 if result.get("group_checkpoint_complete") else 2)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        raise SystemExit(f"P4 finalization stopped safely: {exc}")
