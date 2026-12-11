"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes, peers=()):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self.peers = peers

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

MIN_CLASS = 15
TYPICAL_CAR = dict(zip("lwh", (4.42, 1.80, 1.55)))


def grouped(boxes):
    groups = {}
    for box in boxes:
        groups.setdefault(box["label"], []).append(box)
    return groups


def peer_median(ctx, cls, measurement):
    values = [statistics.median(map(measurement, peer[cls])) for peer in ctx.peers
              if len(peer.get(cls, [])) >= MIN_CLASS]
    return statistics.median(values) if values else None


def batch_result(code, evidence):
    return {"flag": any(row["trigger"] for row in evidence.values()),
            "type": code, "evidence": evidence}


def batch_rule_base(lot, ctx):
    rows = {}
    for cls, group in grouped(lot).items():
        median = statistics.median(map(base, group))
        peer = peer_median(ctx, cls, base)
        gaps = [base(box) - ground for box in group if (ground := ctx.ground_z(box)) is not None]
        local = statistics.median(gaps) if gaps else None
        local_shift = len(gaps) >= MIN_CLASS and abs(local) > 0.25
        peer_shift = peer is not None and abs(median - peer) > 0.25
        # Small, strongly corroborated cases remain review cues, as in the starter.
        small = (5 <= len(group) < MIN_CLASS and len(gaps) >= 5
                 and abs(local) > 0.50 and abs(median - REF_BASE[cls]) > 0.50)
        rows[cls] = {"n": len(group), "n_ground": len(gaps), "median_base_m": round(median, 3),
                     "reference_m": REF_BASE[cls], "peer_median_m": peer,
                     "median_base_minus_ground_m": None if local is None else round(local, 3),
                     "small_sample_screen": small,
                     "trigger": bool((len(group) >= MIN_CLASS and (local_shift or peer_shift)) or small)}
    result = batch_result("L-Z", rows)
    result["evidence"].update({f"median_base_{cls.lower()}": row["median_base_m"] for cls, row in rows.items()})
    return result


def batch_rule_size(lot, ctx):
    rows = {}
    for cls, group in grouped(lot).items():
        medians = {axis: statistics.median(box[axis] for box in group) for axis in "lwh"}
        peers = {axis: peer_median(ctx, cls, lambda box: box[axis]) for axis in "lwh"}
        delta = {axis: medians[axis] / value - 1 for axis, value in peers.items() if value is not None}
        inside = sum(all(lo <= box[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls])) for box in group)
        rows[cls] = {"n": len(group), "inside_count": inside, "inside_fraction": round(inside / len(group), 4),
                     "medians_m": {k: round(v, 3) for k, v in medians.items()}, "peer_medians_m": peers,
                     "relative_to_peers": {k: round(v, 4) for k, v in delta.items()},
                     "relative_to_typical_car": {k: round(medians[k] / v - 1, 4)
                                                 for k, v in TYPICAL_CAR.items()} if cls == "Car" else {},
                     "trigger": len(group) >= MIN_CLASS and
                     (inside / len(group) < 0.8 or any(abs(v) > 0.10 for v in delta.values()))}
    return batch_result("L-SIZE", rows)


def batch_rule_center(lot, ctx):
    rows = {}
    for cls, group in grouped(lot).items():
        if cls not in {"Car", "Cyclist"}:
            continue
        offsets = []
        for box in group:
            points = ctx.points_in(box)
            if len(points) >= 5:
                offsets.append(np.median(points[:, :2], axis=0) - (box["x"], box["y"]))
        dx, dy = map(float, np.median(offsets, axis=0)) if offsets else (None, None)
        distance = math.hypot(dx, dy) if offsets else None
        rows[cls] = {"n": len(group), "n_supported": len(offsets), "median_dx_m": dx, "median_dy_m": dy,
                     "norm_m": distance, "trigger": len(offsets) >= MIN_CLASS and distance > 0.25}
    return batch_result("L-XY", rows)


def batch_rule_yaw(lot, ctx):
    pairs = []
    for box in lot:
        if box["label"] != "Cyclist":
            continue
        cars = [other for other in ctx.neighbors(box, 8) if other["label"] == "Car"]
        if cars:
            closest = min(cars, key=lambda car: math.hypot(box["x"] - car["x"], box["y"] - car["y"]))
            pairs.append(abs(math.remainder(box["yaw"] - closest["yaw"], math.tau)) > math.radians(135))
    rate = sum(pairs) / len(pairs) if pairs else None
    return batch_result("L-YAW", {"Cyclist": {"opposite": sum(pairs), "pairs": len(pairs),
                       "fraction": rate, "trigger": len(pairs) >= 10 and rate >= 0.4}})


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    by_lot = {name: read_lot(path) for name, (_, path) in lots.items()}
    groups = {name: grouped(boxes) for name, boxes in by_lot.items()}
    counts_by_lot = {}
    for name, (lot_dir, _) in lots.items():
        boxes = by_lot[name]
        ctx = LotContext(lot_dir, boxes, [group for other, group in groups.items() if name != other])
        counts = Counter()
        for box in boxes:
            for rule_name, rule in box_rules:
                for code in rule(box, ctx):
                    counts[code] += 1
                    flags.append((name, box["frame"], box["box_id"], box["label"], code, rule_name))
        counts_by_lot[name] = (len(boxes), counts)
        entries, diagnostics = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            code, evidence = result.get("type"), result.get("evidence", {})
            if code not in LOT_TYPES or not isinstance(evidence, dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            diagnostics[code] = evidence
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": code, "evidence": evidence, "rule": rule_name})
        if entries:
            flagged_codes = {entry["type"] for entry in entries}
            entries[0]["other_checks"] = {code: result for code, result in diagnostics.items()
                                          if code not in flagged_codes}
            report.extend(entries)
        else:
            report.append({"lot": name, "flag": False, "type": "L-NONE", "evidence": diagnostics})
        table.extend(class_table(name, boxes))
    for entry in report:
        name = entry["lot"]
        total, counts = counts_by_lot[name]
        summary = {}
        for code in ("E2", "E3", "E6"):
            fraction = counts[code] / total if total else None
            peers = [peer_counts[code] / n for other, (n, peer_counts) in counts_by_lot.items()
                     if other != name and n]
            peer = statistics.median(peers) if peers else None
            summary[code] = {"count": counts[code], "fraction": fraction, "peer_median": peer,
                             "outlier": bool(fraction is not None and peer is not None
                                             and fraction >= 0.25 and fraction >= 2 * peer)}
        entry["box_screen"] = {"n": total, "codes": summary}
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
