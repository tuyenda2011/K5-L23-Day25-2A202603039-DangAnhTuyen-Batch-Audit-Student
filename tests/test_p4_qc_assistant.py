"""P4 assistant safety checks; fixtures use metadata only and never sensor images."""

import csv
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

from labkit.qc_contract import population
from scripts import p4_qc_assistant as assistant
from scripts import p4_finalize
from scripts.qc_sample import validate


def source_box(pp_id="73"):
    return {"x": 3.0, "y": 2.0, "z": -0.95, "length": 4.4, "width": 1.8, "height": 1.5,
            "yaw": 0.4, "label": "Car", "pp_id": pp_id}


class AssistantTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.old_root = assistant.ROOT
        self.old_final_root = p4_finalize.ROOT
        self.old_final_data = p4_finalize.DATA
        self.old_final_out = p4_finalize.OUT
        self.old_final_qc = p4_finalize.QC
        self.old_final_manifest = p4_finalize.MANIFEST
        self.old_official = assistant.OFFICIAL
        self.old_qvalid = p4_finalize.official_queue_valid
        self.old_demo_queue = assistant.CVAT_DEMO_QUEUE
        assistant.ROOT = self.root
        p4_finalize.ROOT = self.root
        p4_finalize.DATA = self.root / "data"
        p4_finalize.OUT = self.root / "ket-qua"
        p4_finalize.QC = p4_finalize.OUT / "qc.csv"
        p4_finalize.MANIFEST = self.root / "local/p4/qc_sample_manifest.json"
        for i in range(1, 7):
            path = self.root / "data" / f"lo{i}" / "prelabel.json"
            path.parent.mkdir(parents=True)
            (path.parent / "lidar").mkdir()
            (path.parent / "lidar" / "s01f00.bin").write_bytes(bytes(16))
            path.write_text(json.dumps({"frames": {"s01f00": [source_box()]}}), encoding="utf-8")
        (self.root / "ket-qua").mkdir(exist_ok=True)
        for i in range(1, 7):
            (self.root / "ket-qua" / f"lo{i}_fixed.json").write_text(
                (self.root / "data" / f"lo{i}" / "prelabel.json").read_text(encoding="utf-8"), encoding="utf-8")

    def tearDown(self):
        assistant.ROOT = self.old_root
        p4_finalize.ROOT = self.old_final_root
        p4_finalize.DATA = self.old_final_data
        p4_finalize.OUT = self.old_final_out
        p4_finalize.QC = self.old_final_qc
        p4_finalize.MANIFEST = self.old_final_manifest
        assistant.OFFICIAL = self.old_official
        p4_finalize.official_queue_valid = self.old_qvalid
        assistant.CVAT_DEMO_QUEUE = self.old_demo_queue
        self.tmp.cleanup()

    def row(self):
        lot_path = assistant.lot_files()["lo1"]
        digest = population({"lo1": lot_path})[0][4]
        return {"lot": "lo1", "frame": "s01f00", "box_id": "p1", "class": "Car",
                "lot_sha256": digest, "reviewer": "", "code": "", "level": "", "note": ""}

    def save_fixture(self, row):
        queue = self.root / "queue.csv"
        with queue.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=assistant.FIELDS)
            writer.writeheader(); writer.writerow(row)
        assistant.OFFICIAL = queue
        assistant.CVAT_DEMO_QUEUE = queue
        p4_finalize.official_queue_valid = lambda *_a, **_k: True
        return assistant.save_review

    def test_wrong_frame_and_pp_id_do_not_resolve(self):
        shape, label = NS(id=17), NS(name="Car")
        index = {("s01f00", "73"): [(shape, label, {})]}
        self.assertIsNone(assistant.select_shape(False, index, "s01f99", "73", "Car")[0])
        self.assertIsNone(assistant.select_shape(True, index, "s01f00", "74", "Car")[0])
        self.assertIsNone(assistant.select_shape(True, index, "s01f00", "73", "Truck")[0])
        self.assertEqual(assistant.select_shape(True, index, "s01f00", "73", "Car")[0].id, 17)

    def test_annotation_geometry_must_match_the_sampled_version(self):
        source = source_box()
        shape = NS(points=[source["x"], source["y"], source["z"], 0, 0, source["yaw"],
                           source["length"], source["width"], source["height"]])
        self.assertEqual(assistant.geometry_warnings(shape, source, {"pp_id": "73"}), [])
        shape.points[5] += 0.2
        self.assertTrue(any("Yaw" in warning for warning in assistant.geometry_warnings(shape, source)))

    def test_annotation_occlusion_and_attributes_are_part_of_version_match(self):
        source = dict(source_box(), score=0.87, warn="manual", occluded=True)
        shape = NS(points=[source["x"], source["y"], source["z"], 0, 0, source["yaw"],
                           source["length"], source["width"], source["height"]], occluded=False)
        warnings = assistant.geometry_warnings(shape, source, {"pp_id": "73", "pp_score": "0.87", "warn": "manual"})
        self.assertTrue(any("occluded" in warning for warning in warnings))
        self.assertEqual(len(warnings), 1)
        warnings = assistant.geometry_warnings(shape, source, {"pp_id": "other", "pp_score": "0.1", "warn": ""})
        self.assertGreaterEqual(len(warnings), 4)

    def test_task_and_job_resolution_reject_missing_or_ambiguous_matches(self):
        task = NS(name="D25-DANGANHTUYEN-lo6", id=5)
        self.assertEqual(assistant.resolve_task([task], "DangAnhTuyen", "lo6")[0], task)
        self.assertIsNone(assistant.resolve_task([], "DangAnhTuyen", "lo6")[0])
        self.assertIsNone(assistant.resolve_task([task, task], "DangAnhTuyen", "lo6")[0])
        jobs = [NS(id=10, start_frame=0, stop_frame=3), NS(id=11, start_frame=4, stop_frame=8)]
        self.assertEqual(assistant.resolve_job(jobs, 4)[0].id, 11)
        self.assertIsNone(assistant.resolve_job(jobs, 9)[0])
        self.assertIsNone(assistant.resolve_job(jobs + [NS(id=12, start_frame=4, stop_frame=8)], 4)[0])

    def test_summary_counts_each_error_code_and_severity(self):
        eligible = set(population(assistant.lot_files()))
        row = self.row()
        rows = [dict(row, reviewer="P4", code="E1", level="nang"),
                dict(row, frame="s01f01", box_id="p1", reviewer="P4", code="E2", level="chinh"),
                dict(row, frame="s01f02", box_id="p1", reviewer="P4", code="E3", level="nhe")]
        # Give the synthetic source the two additional eligible frames.
        path = assistant.lot_files()["lo1"]
        doc = json.loads(path.read_text(encoding="utf-8"))
        for frame in ("s01f01", "s01f02"):
            doc["frames"][frame] = [source_box()]
        path.write_text(json.dumps(doc), encoding="utf-8")
        eligible = set(population(assistant.lot_files()))
        for row in rows:
            row["lot_sha256"] = next(item[4] for item in eligible if item[:3] == (row["lot"], row["frame"], row["box_id"]))
        result = __import__("scripts.qc_sample", fromlist=["summary"]).summary(rows, eligible)["lo1"]
        self.assertEqual(result["by_code_level"], {"E1": {"nang": 1, "chinh": 0, "nhe": 0},
                                                       "E2": {"nang": 0, "chinh": 1, "nhe": 0},
                                                       "E3": {"nang": 0, "chinh": 0, "nhe": 1}})

    def test_cvat_version_mismatch_blocks_review_record(self):
        row = self.row(); save = self.save_fixture(row)
        record = {"shape_id": 17, "mapped": True, "version_matched": False}
        with patch.object(assistant, "cvat_records", return_value={"records": {("lo1", "s01f00", "p1"): record}}):
            with self.assertRaisesRegex(ValueError, "annotation lệch phiên bản"):
                save(dict(row, reviewer="P4", code="OK", level=""))

    def test_bad_sample_hash_or_annotation_version_blocks_review_write(self):
        row = self.row(); row["lot_sha256"] = "0" * 64
        save = self.save_fixture(row)
        with self.assertRaisesRegex(ValueError, "Hash/dữ liệu đổi"):
            save(dict(row, reviewer="P4", code="OK", level="", confirm="yes"))

    def test_changed_final_data_after_draw_blocks_review_write(self):
        row = self.row(); save = self.save_fixture(row)
        path = assistant.lot_files()["lo1"]
        changed = json.loads(path.read_text(encoding="utf-8")); changed["frames"]["s01f00"][0]["x"] += 1
        path.write_text(json.dumps(changed), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Hash/dữ liệu đổi"):
            save(dict(row, reviewer="P4", code="OK", level=""))

    def test_duplicate_samples_and_missing_reviewer_are_invalid(self):
        eligible = population(assistant.lot_files())
        row = self.row(); row.update(reviewer="", code="OK", level="")
        issues = validate([row, dict(row)], eligible, minimum_total=0, minimum_per_lot=0)
        self.assertTrue(any("duplicate" in issue for issue in issues))
        self.assertTrue(any("missing reviewer" in issue for issue in issues))

    def test_reviewer_must_be_a_real_assigned_member(self):
        row = self.row(); save = self.save_fixture(row)
        with self.assertRaisesRegex(ValueError, "reviewer thật"):
            save(dict(row, reviewer="P9", code="OK", level=""))

    def test_cvat_disconnection_is_reported_without_writing(self):
        module = NS(make_client=lambda *_a, **_k: (_ for _ in ()).throw(ConnectionError("offline")))
        with patch.dict(sys.modules, {"cvat_sdk": module}), patch.dict("os.environ", {"CVAT_USERNAME": "test", "CVAT_PASSWORD": "test", "CVAT_TOKEN": ""}):
            with self.assertRaisesRegex(ConnectionError, "offline"):
                assistant.cvat_records([self.row()])

    def test_session_progress_restores_after_restart(self):
        path = self.root / "session.json"
        sample = {"lo1|s01f00|p1": {"reviewer": "P4", "code": "OK", "level": "", "lot_sha256": "a" * 64}}
        with patch.object(assistant, "SESSION", path):
            assistant.save_session(sample)
            self.assertEqual(assistant.read_session(), sample)

    def test_changed_file_version_is_pinned_in_manifest(self):
        files = p4_finalize.final_files()
        before = p4_finalize.manifest(files)
        path = files["lo1"]
        doc = json.loads(path.read_text(encoding="utf-8")); doc["frames"]["s01f00"][0]["x"] += .25
        path.write_text(json.dumps(doc), encoding="utf-8")
        after = p4_finalize.manifest(files)
        self.assertNotEqual(before["files"]["lo1"]["sha256_frames"], after["files"]["lo1"]["sha256_frames"])

    def write_recomputed_batch_report(self):
        from src import batch_checks
        report, _flags, _table = batch_checks.run(batch_checks.find_lots(self.root / "data", self.root / "ket-qua"))
        (self.root / "ket-qua" / "batch_report_sau_sua.json").write_text(json.dumps(report), encoding="utf-8")
        return report

    def test_batch_report_must_match_actual_final_files(self):
        report = self.write_recomputed_batch_report()
        self.assertTrue(p4_finalize.finalized()[0])
        report[0]["evidence"]["forged"] = True
        (self.root / "ket-qua" / "batch_report_sau_sua.json").write_text(json.dumps(report), encoding="utf-8")
        self.assertFalse(p4_finalize.finalized()[0])

    def test_original_lot_can_be_the_final_version_with_matching_report(self):
        (self.root / "ket-qua" / "lo6_fixed.json").unlink()
        self.assertEqual(p4_finalize.final_files()["lo6"], self.root / "data" / "lo6" / "prelabel.json")
        self.assertFalse(p4_finalize.finalized()[0])
        self.write_recomputed_batch_report()
        ready, _ = p4_finalize.finalized()
        self.assertTrue(ready)

    def test_report_can_contain_multiple_distinct_rules_for_one_lot(self):
        report = self.write_recomputed_batch_report()
        report[0].update(flag=True, type="L-Z")
        report.append(dict(report[0], type="L-XY"))
        path = self.root / "ket-qua" / "batch_report_sau_sua.json"
        path.write_text(json.dumps(report), encoding="utf-8")
        from src import batch_checks
        with patch.object(batch_checks, "run", return_value=(report, [], [])):
            self.assertTrue(p4_finalize.finalized()[0])

    def test_official_queue_requires_current_pipeline_hashes(self):
        self.write_recomputed_batch_report()
        status = p4_finalize.prepare()
        self.assertTrue(status["ready"] and p4_finalize.official_queue_valid())
        path = p4_finalize.final_files()["lo1"]
        doc = json.loads(path.read_text(encoding="utf-8")); doc["frames"]["s01f00"][0]["x"] += 0.1
        path.write_text(json.dumps(doc), encoding="utf-8")
        self.assertFalse(p4_finalize.official_queue_valid())

    def test_qc_file_alone_never_enables_official_review(self):
        (self.root / "ket-qua" / "qc.csv").write_text(",".join(assistant.FIELDS) + "\n", encoding="utf-8")
        self.assertFalse(p4_finalize.official_queue_valid())

    def test_workbook_refresh_runs_from_a_standalone_committed_template(self):
        from openpyxl import Workbook, load_workbook
        from scripts.build_workbook import refresh_qc_summary
        path = self.root / "P4_QC_workbook.xlsx"
        book = Workbook(); sheet = book.active; sheet.title = "QC_DECISION"
        sheet.append(["Lot", "QC sample total", "Verified samples", "Errors", "Severe errors", "Significant errors", "Final data version"])
        sheet.append(["lo1"]); book.save(path)
        item = {"n": 1, "nang": 1, "chinh": 0, "by_code_level": {"E1": {"nang": 1}}}
        refresh_qc_summary(path, {"lo1": item}, assistant.lot_files())
        check = load_workbook(path, data_only=False)["QC_DECISION"]
        self.assertEqual([check.cell(2, c).value for c in range(1, 7)], ["lo1", 1, 1, 1, 1, 0])

    def test_old_session_reviews_are_hidden_after_hash_changes(self):
        path = self.root / "session.json"
        sample = {"lo1|s01f00|p1": {"reviewer": "P4", "code": "OK", "level": "", "lot_sha256": "a" * 64}}
        with patch.object(assistant, "SESSION", path):
            assistant.save_session(sample)
            self.assertEqual(assistant.read_session(), sample)
            final = assistant.lot_files()["lo1"]
            doc = json.loads(final.read_text(encoding="utf-8")); doc["frames"]["s01f00"][0]["x"] += 0.1
            final.write_text(json.dumps(doc), encoding="utf-8")
            self.assertEqual(assistant.read_session(), {})

    def test_finalizer_draws_without_diagnosis_and_archives_stale_reviews(self):
        out = self.root / "ket-qua"; out.mkdir(exist_ok=True)
        from src import batch_checks
        final_report, _flags, _table = batch_checks.run(batch_checks.find_lots(self.root / "data", out))
        (out / "batch_report_sau_sua.json").write_text(json.dumps(final_report), encoding="utf-8")
        first = p4_finalize.prepare()
        self.assertTrue(first["ready"] and first["created"])
        queue = p4_finalize.read_rows()
        queue[0].update(reviewer="P4", code="OK", level="")
        with p4_finalize.QC.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=assistant.FIELDS); writer.writeheader(); writer.writerows(queue)
        path = p4_finalize.final_files()["lo1"]
        doc = json.loads(path.read_text(encoding="utf-8")); doc["frames"]["s01f00"][0]["x"] += 0.5
        path.write_text(json.dumps(doc), encoding="utf-8")
        refreshed = p4_finalize.prepare()
        self.assertTrue(refreshed["ready"] and refreshed["created"])
        archive = list((self.root / "local/p4/stale_qc").glob("qc_stale_*.csv"))
        self.assertEqual(len(archive), 1)
        archived = p4_finalize.read_rows(archive[0])
        self.assertEqual(archived[0]["reviewer"], "P4")
        self.assertTrue(all(not row["reviewer"] for row in p4_finalize.read_rows()))

    def test_qc_complete_is_separate_from_failed_group_checkpoint(self):
        self.write_recomputed_batch_report()
        status = p4_finalize.prepare()
        self.assertTrue(status["ready"])
        rows = p4_finalize.read_rows()
        for row in rows:
            row.update(reviewer="P4", code="OK", level="")
        with p4_finalize.QC.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=assistant.FIELDS); writer.writeheader(); writer.writerows(rows)
        (self.root / "ket-qua" / "decision.md").write_text("Seed: random.seed(\"DangAnhTuyen\")\n", encoding="utf-8")
        with patch.object(p4_finalize, "update_workbook_summary"), patch.object(
                p4_finalize.subprocess, "run", return_value=NS(returncode=1, stdout="validator failed", stderr="")):
            result = p4_finalize.finish()
        self.assertTrue(result["qc_complete"])
        self.assertFalse(result["group_checkpoint_complete"])
        self.assertNotIn("complete", result)


if __name__ == "__main__":
    unittest.main()
