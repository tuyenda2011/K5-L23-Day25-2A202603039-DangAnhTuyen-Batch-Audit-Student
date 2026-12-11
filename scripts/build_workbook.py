"""Refresh the committed QC workbook from validated reviewer results.

The template workbook is shipped at ket-qua/P4_QC_workbook.xlsx. This module
has no dependency on ignored local/p4 files, so a clean clone can run P4.
"""

from pathlib import Path


def refresh_qc_summary(workbook_path, report, files):
    from openpyxl import load_workbook

    path = Path(workbook_path)
    book = load_workbook(path)
    if "QC_DECISION" not in book.sheetnames:
        raise ValueError("Workbook is missing its QC_DECISION sheet")
    sheet = book["QC_DECISION"]
    header_row = next((r for r in range(1, min(sheet.max_row, 20) + 1)
                       if any(str(sheet.cell(r, c).value or "").strip().casefold() == "lot"
                              for c in range(1, sheet.max_column + 1))), None)
    if header_row is None:
        raise ValueError("QC_DECISION has no Lot header")
    columns = {str(sheet.cell(header_row, c).value or "").strip(): c
               for c in range(1, sheet.max_column + 1)}
    required = {"Lot"}
    if not required <= columns.keys():
        raise ValueError("QC_DECISION is missing the Lot column")
    for row in range(header_row + 1, sheet.max_row + 1):
        lot = str(sheet.cell(row, columns["Lot"]).value or "").strip().lower()
        if lot not in report:
            continue
        item = report[lot]
        values = {
            "QC sample total": item["n"], "Verified samples": item["n"],
            "Errors": item["nang"] + item["chinh"], "Severe errors": item["nang"],
            "Significant errors": item["chinh"], "Error counts by code and level": str(item["by_code_level"]),
            "Final data version": f"{_frames_hash(files[lot])} (frames SHA-256)",
        }
        for name, value in values.items():
            if name in columns:
                sheet.cell(row, columns[name]).value = value
    book.save(path)


def _frames_hash(path):
    import hashlib
    import json

    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    payload = json.dumps(doc["frames"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
