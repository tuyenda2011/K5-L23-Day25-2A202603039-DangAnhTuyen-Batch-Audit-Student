"""Draw the T6 QC sample with a seed, and summarise the graded sample per lot.

    python scripts/qc_sample.py draw data --group N03 --fixed ket-qua --out ket-qua/qc.csv
    python scripts/qc_sample.py summary ket-qua/qc.csv

draw: take --per-lot from every lot, or all its eligible boxes if sparse. Then sample up to --n.
The seed is the group code, so the same command gives the same sample on every machine.
Write the seed into decision.md. Fill reviewer, code, level, note after looking at each box.
Use OK with blank level for a correct box. Otherwise use E1–E8 and nang, chinh or nhe.

summary: per lot, the sample size, severe errors (nang), main errors (nang + chinh), the most
repeated main-error code and the verdict the suggested rule gives: Hold below --per-lot boxes,
Rework when one code repeats on more than 30% of the sample (a lot-wide error the fix left),
Release otherwise. Scattered box errors do not make a lot broken; they go into the tickets.
The group may decide otherwise and says why in decision.md.
"""

import argparse
import csv
from collections import Counter
from pathlib import Path
import random
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from labkit.qc_contract import FIELDS, LOTS, MIN_QC_PER_LOT, MIN_QC_TOTAL, population, valid_reviews  # noqa: E402

REPEAT_SHARE = 0.30


def lot_files(data, fixed):
    return {name: (fixed / f"{name}_fixed.json"
                   if fixed and (fixed / f"{name}_fixed.json").is_file()
                   else data / name / "prelabel.json") for name in LOTS}


def draw(files, group, n, per_lot):
    if per_lot < MIN_QC_PER_LOT or n < max(MIN_QC_TOTAL, len(LOTS) * per_lot):
        raise ValueError("Cần ít nhất 60 box và ít nhất 8 box mỗi lô")
    rng = random.Random(group)
    pool = population(files)
    chosen = []
    for name in LOTS:
        boxes = [box for box in pool if box[0] == name]
        if len(boxes) < per_lot:
            print(f"{name}: rút toàn bộ {len(boxes)} box đủ điều kiện (mục tiêu {per_lot}).", file=sys.stderr)
        chosen.extend(rng.sample(boxes, min(len(boxes), per_lot)))
    if len(pool) < n:
        print(f"Chỉ có {len(pool)} box đủ điều kiện, rút toàn bộ.", file=sys.stderr)
    taken = set(chosen)
    chosen.extend(rng.sample([box for box in pool if box not in taken], min(n, len(pool)) - len(chosen)))
    chosen.sort(key=lambda item: (item[0], item[1], int(item[2][1:])))
    return [dict(zip(FIELDS, (*box, "", "", "", ""))) for box in chosen]


def summary(rows, expected=None):
    out = {name: {"n": 0, "nang": 0, "chinh": 0, "codes": {}, "by_code_level": {}}
           for name in LOTS}
    for row in valid_reviews(rows, expected):
        lot = out[row["lot"]]
        lot["n"] += 1
        level, code = row["level"], row["code"]
        if code != "OK":
            lot["by_code_level"].setdefault(code, {key: 0 for key in ("nang", "chinh", "nhe")})[level] += 1
        if level in ("nang", "chinh"):
            lot[level] += 1
            lot["codes"][code] = lot["codes"].get(code, 0) + 1
    for lot in out.values():
        codes = lot.pop("codes")
        lot["ti_le_loi_chinh"] = round((lot["nang"] + lot["chinh"]) / lot["n"], 3) if lot["n"] else 0
        top = max(codes, key=codes.get) if codes else ""
        lot["lap_nhieu_nhat"] = f"{top} {codes[top]}/{lot['n']}" if top else "-"
        if lot["n"] < MIN_QC_PER_LOT:
            lot["goi_y"] = "Hold"
        elif top and codes[top] / lot["n"] > REPEAT_SHARE:
            lot["goi_y"] = "Rework"
        else:
            lot["goi_y"] = "Release"
    return out


def validate(rows, eligible, minimum_total=MIN_QC_TOTAL, minimum_per_lot=MIN_QC_PER_LOT):
    """Fail closed on duplicate identities, missing reviewers, stale versions, or thin QC."""
    def value(row, key):
        return (row.get(key) or "").strip()

    identities = [(value(row, "lot"), value(row, "frame"), value(row, "box_id")) for row in rows]
    duplicates = {key for key, count in Counter(identities).items() if count > 1}
    issues = []
    if duplicates:
        issues.append(f"{len(duplicates)} duplicate sample identity/identities")
    missing_reviewer = sum(not value(row, "reviewer") for row in rows)
    if missing_reviewer:
        issues.append(f"{missing_reviewer} row(s) missing reviewer")
    invalid_reviewer = sum(bool(value(row, "reviewer")) and not re.fullmatch(r"P[1-5]", value(row, "reviewer"))
                           for row in rows)
    if invalid_reviewer:
        issues.append(f"{invalid_reviewer} row(s) with reviewer outside P1-P5")

    current = {(lot, frame, box_id, label): digest
               for lot, frame, box_id, label, digest in eligible}
    stale = 0
    for row in rows:
        key = tuple(value(row, field) for field in ("lot", "frame", "box_id", "class"))
        if key not in current or value(row, "lot_sha256") != current.get(key):
            stale += 1
    if stale:
        issues.append(f"{stale} row(s) with unknown sample or data version/hash mismatch")

    reviews = valid_reviews(rows, set(eligible))
    if len(reviews) != len(rows):
        issues.append(f"{len(rows) - len(reviews)} row(s) incomplete or invalid (code/level/identity)")
    counts = Counter(row["lot"] for row in reviews)
    total_target = min(minimum_total, len(eligible))
    if len(reviews) < total_target:
        issues.append(f"{len(reviews)}/{total_target} completed reviews overall")
    thin = [f"{lot}={counts[lot]}/{min(minimum_per_lot, sum(item[0] == lot for item in eligible))}"
            for lot in LOTS
            if counts[lot] < min(minimum_per_lot, sum(item[0] == lot for item in eligible))]
    if thin:
        issues.append("per-lot minimum not met: " + ", ".join(thin))
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draw", help="rút mẫu QC có seed")
    d.add_argument("data", type=Path)
    d.add_argument("--group", required=True, help="mã nhóm, dùng làm seed")
    d.add_argument("--n", type=int, default=MIN_QC_TOTAL)
    d.add_argument("--per-lot", type=int, default=MIN_QC_PER_LOT)
    d.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json")
    d.add_argument("--out", type=Path, default=Path("qc.csv"))
    s = sub.add_parser("summary", help="tổng hợp mẫu đã chấm")
    s.add_argument("qc", type=Path)
    s.add_argument("--data", type=Path, help="kiểm ID box trong sáu lô")
    s.add_argument("--fixed", type=Path, help="thư mục chứa cùng các file sửa đã dùng lúc draw")
    v = sub.add_parser("validate", help="kiểm hash, trùng mẫu, reviewer, số lượng và phiên bản dữ liệu")
    v.add_argument("qc", type=Path)
    v.add_argument("--data", type=Path, required=True)
    v.add_argument("--fixed", type=Path, help="thư mục chứa cùng các file sửa đã dùng lúc draw")
    v.add_argument("--n", type=int, default=MIN_QC_TOTAL, help="số review tối thiểu")
    v.add_argument("--per-lot", type=int, default=MIN_QC_PER_LOT, help="số review tối thiểu mỗi lô")
    args = parser.parse_args()
    if args.cmd == "validate" and (args.n < 0 or args.per_lot < 0):
        parser.error("--n và --per-lot phải >= 0")
    if args.cmd == "summary" and args.fixed and not args.data:
        parser.error("--fixed cần --data khi tổng hợp")
    try:
        if args.cmd == "draw":
            if args.out.exists():
                raise ValueError(f"{args.out} đã có; xoá hoặc chọn --out khác để không mất phần đã chấm")
            rows = draw(lot_files(args.data, args.fixed), args.group, args.n, args.per_lot)
            with args.out.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, FIELDS)
                writer.writeheader()
                writer.writerows(rows)
            print(f"seed = {args.group!r}: {len(rows)} box -> {args.out}", file=sys.stderr)
        elif args.cmd == "summary":
            with args.qc.open(newline="", encoding="utf-8-sig") as handle:
                reader = csv.DictReader(handle)
                if not set(FIELDS) <= set(reader.fieldnames or ()):
                    raise ValueError(f"{args.qc}: thiếu cột, cần {','.join(FIELDS)}")
                rows = list(reader)
                expected = set(population(lot_files(args.data, args.fixed))) if args.data else None
                result = summary(rows, expected)
            reviewed = sum(lot["n"] for lot in result.values())
            if reviewed != len(rows):
                print(f"Bỏ {len(rows) - reviewed} dòng trống, trùng hoặc không hợp lệ.", file=sys.stderr)
            print("lot | n | nang | chinh | ti_le_loi_chinh | lap_nhieu_nhat | goi_y")
            for lot in sorted(result, key=lambda name: (len(name), name)):
                r = result[lot]
                print(f"{lot} | {r['n']} | {r['nang']} | {r['chinh']} | {r['ti_le_loi_chinh']} | {r['lap_nhieu_nhat']} | {r['goi_y']}")
        else:
            with args.qc.open(newline="", encoding="utf-8-sig") as handle:
                reader = csv.DictReader(handle, strict=True)
                if not set(FIELDS) <= set(reader.fieldnames or ()):
                    raise ValueError(f"{args.qc}: thiếu cột, cần {','.join(FIELDS)}")
                rows = list(reader)
            eligible = population(lot_files(args.data, args.fixed))
            issues = validate(rows, eligible, args.n, args.per_lot)
            if issues:
                print("QC validation: FAIL")
                for issue in issues:
                    print(f"- {issue}")
                return 1
            print(f"QC validation: PASS ({len(rows)} completed reviews; current data hashes; no duplicate identities)")
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
