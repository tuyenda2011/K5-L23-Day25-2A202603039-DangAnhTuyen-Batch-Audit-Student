"""Measure the sampled final cuboids locally; do not overwrite reviewer outcomes."""

import csv
import hashlib
import json
from pathlib import Path

from batch_checks import LotContext, SIZES, base, read_lot, rule_size


ROOT = Path(__file__).resolve().parents[1]


def main():
    rows = list(csv.DictReader((ROOT / "ket-qua/qc.csv").open(encoding="utf-8")))
    cache = {}
    results = []
    for row in rows:
        lot = row["lot"]
        if lot not in cache:
            path = ROOT / "ket-qua" / f"{lot}_fixed.json"
            if not path.is_file():
                path = ROOT / "data" / lot / "prelabel.json"
            doc = json.loads(path.read_text(encoding="utf-8"))
            digest = hashlib.sha256(json.dumps(doc["frames"], ensure_ascii=False,
                sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
            boxes = read_lot(path)
            cache[lot] = (digest, {(b["frame"], b["box_id"]): b for b in boxes},
                          LotContext(ROOT / "data" / lot, boxes))
        digest, boxes, ctx = cache[lot]
        if row["lot_sha256"] != digest:
            raise ValueError(f"{lot}: hash differs from sampled version")
        box = boxes[row["frame"], row["box_id"]]
        if box["label"] != row["class"]:
            raise ValueError(f"{lot}: sampled class differs")
        pts = ctx.points_in(box)
        ground = ctx.ground_z(box)
        residual = None if ground is None else base(box) - ground
        codes = []
        if residual is not None and abs(residual) > 0.3:
            codes.append("E2")
        codes.extend(rule_size(box, ctx))
        if len(pts) < 5:
            codes.append("E6")
        outside_table = [k for k, (lo, hi) in zip("lwh", SIZES[box["label"]])
                         if not lo <= box[k] <= hi]
        results.append(dict(row, npts=len(pts), residual=residual, box=box,
                            codes=codes, outside_table=outside_table))
    lines = ["# Đối chiếu số đo của 60 mẫu QC", "",
        "Nguồn: chương trình src/qc_measurements.py chạy trên nhãn cuối và LiDAR cục bộ. "
        "Không thay kết quả người kiểm tra trong qc.csv; chưa kiểm tra ảnh camera. "
        "Không xem cờ E2/E6 là lỗi đã xác nhận hoặc suy ra OK khi không có cờ.", "",
        "Mỗi dòng đã đối chiếu hash và lớp với mẫu. Nền là ước lượng phân vị 5% từ "
        "vành 0–4 m quanh hộp, có thể bị dốc hoặc vật lân cận gây nhiễu. "
        "Cột ngoài bảng chỉ so kích thước với Bảng 4.3; E3 dưới đây dùng dung sai 15% "
        "của rule_size trong script hiện tại. Ít điểm không chứng minh hộp ma.", "",
        "| Lô | Frame:hộp | Lớp | Dài/rộng/cao (m) | Điểm trong hộp | Đáy − nền (m) | Chiều ngoài Bảng 4.3 | Cờ tự động |",
        "| --- | --- | --- | --- | ---: | ---: | --- | --- |"]
    for r in results:
        b = r["box"]
        dims = "/".join(f"{b[k]:.3f}" for k in "lwh")
        delta = "Không đủ nền" if r["residual"] is None else f"{r['residual']:+.3f}"
        lines.append(f"| {r['lot']} | {r['frame']}:{r['box_id']} | {r['class']} | "
                     f"{dims} | {r['npts']} | {delta} | "
                     f"{','.join(r['outside_table']) or '—'} | {','.join(r['codes']) or 'Không có cờ'} |")
    flagged = sum(bool(r["codes"]) for r in results)
    lines += ["", f"Kết quả: {len(results)} mẫu có ID/lớp/hash khớp; {flagged} mẫu có cờ tự động.",
        "", "Chưa đánh giá đầy đủ E1/E4/E5/E7/E8, mức độ lỗi hoặc tính đúng của "
        "hộp với vật thể. Cần kiểm tra cảnh trước khi kết luận QC đạt. Những số đo "
        "này phục vụ chọn mẫu ưu tiên và đối chiếu, không phải xác nhận của P1–P5."]
    (ROOT / "ket-qua/qc_measurements.md").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Measured {len(results)} sampled boxes; {flagged} flagged; reviewer fields unchanged.")


if __name__ == "__main__":
    main()
