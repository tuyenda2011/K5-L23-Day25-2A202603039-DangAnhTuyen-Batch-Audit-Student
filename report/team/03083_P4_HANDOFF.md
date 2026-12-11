# P4 handoff · Nguyễn Thanh Quang · 03083

**To:** P1 / group lead · **Branch:** `ThanhQuang` · **State:** `P4_BLOCKED` (handoff artifacts updated; official QC remains pending).

## Delivered in this handoff

- `ket-qua/decision.md`: per-lot evidence state, provisional Hold recommendations, and explicit conditions for P1's final decision.
- `ket-qua/tickets/TK-2.md`: lo6 L-Z hypothesis with numeric evidence, frame/box/pp_id/CVAT shape candidates, review state, impact, hypotheses, and closure criteria.
- `ket-qua/P4_QC_workbook.xlsx`: three tabs synchronized to the actual shared audit/fix logs and zero confirmed QC reviews. The audit tab contains the three real lo4 candidate rows, each unopened; fix log is header-only; QC decision tab marks all six lots Hold pending evidence.
- `report/team/03083_NguyenThanhQuang.md`: factual work, correct TEAM rotation, QC state, test/tool evidence, limits, and technical exit-ticket answers.

No official `ket-qua/qc.csv` was created because no confirmed final-file versions or human review outcomes are available. Preliminary queues remain local and are not results.

## P2 handoff required

Owner: **P2 · 03178 Nguyễn Cao Ngọc Đức**.

1. Provide `script_note.md` and the six per-lot final-file decisions. Supply `lo<n>_fixed.json` for lots actually changed; explicitly confirm the source pre-label as final for any unchanged lot where the lab allows it.
2. Provide `batch_report_sau_sua.json` recomputed on those exact six final versions and confirm hashes.
3. Hand off the assigned CVAT task/job and live access for P4's round 1 lo5, round 2 lo3, and round 3 lo4 reviews. The five-member mapping in `TEAM.md` controls.

P4 then draws the deterministic sample with seed `DangAnhTuyen`, resolves each sample against the exact final JSON and CVAT job, reviews it directly, records reviewer/code/level/evidence, and runs `summary`, `validate`, and `p4_finalize.py`. Any final-version change after sampling invalidates that sample and requires redraw/review.

## Other dependencies

- P1 (03039) owns the final diagnosis and group verdict. Reconcile P1's lo1/lo2/lo6 report with the synchronized final artifacts and subsequent P4 QC.
- P3 (03213) has provided audit/fix/model artifacts. Confirm whether additional audit or fix rows exist beyond three unopened lo4 candidates and the header-only fix log.
- P5 (03025) still needs an individual report for group submit checkpoint.
- Personal-experience reflections and post-T7 comments need the participant's confirmation; they were not invented.

## Checks run

- `.venv\Scripts\python.exe -m pytest -q`: **79 passed**.
- Global `python -m pytest -q`: collection stopped because global Python lacks SciPy; use the project virtual environment.
- `python scripts/p4_finalize.py`: safely reports not ready; six P2 final files and `batch_report_sau_sua.json` are absent.
- `python -m labkit --checkpoint audit` and `lock`: blocked by missing P2 `script_note.md`/post-fix report and QC/diagnosis requirements.
- `python -m labkit --checkpoint submit`: also blocked by missing `diagnosis.json`, `qc.csv`, and individual reports for 03025 and 03178.
- `git diff --check`: pending after final edits.

No sensor imagery, LiDAR, calibration, credentials, or VF data were copied into Git-tracked files.
