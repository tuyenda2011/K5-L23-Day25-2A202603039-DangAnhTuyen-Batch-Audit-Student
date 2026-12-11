# Day 25 P4 batch decision handoff · DangAnhTuyen

**Status: P4_BLOCKED pending P2 final versions and human QC.** This file records evidence available in the current workspace and provisional recommendations for P1. It is not a locked group verdict. No QC outcomes are asserted.

## Evidence state

- `ket-qua/batch_report.json` is the available pre-fix screening report. `ket-qua/batch_report_sau_sua.json`, `script_note.md`, and all six `ket-qua/lo<n>_fixed.json` files are absent. The only JSON in each local lot folder is `data/lo<n>/prelabel.json`; P2 has not confirmed these as the final versions.
- P3 delivered `prelabel_report.md`, `audit_log.csv`, `fix_log.csv`, `model_defect_report.md`, and TK-1 on `origin/main`. The audit log has three lo4 candidate rows and each has `opened=N`; the fix log has its header only. Thus there are **0 opened review boxes and 0 logged/rechecked fixes** in the shared log.
- No official `ket-qua/qc.csv` exists. Preliminary sample queues are local-only and are not counted. Confirmed QC sample count is **0** for all lots; severity counts remain unmeasured.
- The recorded lo6 CVAT API comparison was read-only: task 2/job 2, six frames, 192 cuboids; it checked annotation-version agreement with the available pre-label, not visual correctness. The CVAT endpoint did not respond during this execution.
- P1's report describes lo1/lo2/lo6 measurements and visual checks, but no synchronized final JSON, post-fix report, diagnosis, or QC CSV is present here. Those claims are attributed to P1 and are not P4 QC results.

## Per-lot recommendation for P1

| Lot | Final file / pre-fix screen | Confirmed QC and residual system errors | Working recommendation | Evidence and next decision condition |
|---|---|---|---|---|
| lo1 | Final not confirmed. Pre-fix report flags L-Z (Cyclist median base −1.183 m, n=69; Pedestrian −1.140 m, n=9). P1 separately reports an L-XY finding and a trial transform, but no final artifact is synced. | 0 QC. Post-fix system status unknown. | **Hold** | Obtain P2 final file and rerun report. Reconcile P1's L-XY evidence and whether its proposed fix was kept or reverted; release only after final-version evidence and review. |
| lo2 | Final not confirmed. Pre-fix report says L-NONE. P1 reports Car 4.39×1.83×1.56 m and base−ground +0.079 m. | 0 QC. | **Hold** | Reconcile P2 final-file/hash and complete review. The pre-fix L-NONE result alone does not close final QC. |
| lo3 | Final not confirmed. Pre-fix report flags L-Z from Pedestrian n=7 (median base −1.730 m); audit plan threshold is 15, so this is a small-class alert. P3's TK-1 separately records a yaw hypothesis (7/17 nearby Cyclist–Car pairs >135°). | 0 QC; no direct review recorded in the shared audit log. | **Hold** | Obtain final version and assigned visual review. Do not infer L-Z or L-YAW from these screening counts alone. |
| lo4 | Final not confirmed. Pre-fix report flags L-Z from Cyclist n=30 (median base −1.139 m). P3's three candidate rows describe small Car dimensions; all remain `opened=N`. | 0 QC; 0 opened boxes. | **Hold** | Obtain final version and direct review. Resolve L-SIZE candidates only after opening the mapped CVAT boxes; assess frame variation before proposing a lot-wide fix. |
| lo5 | Final not confirmed. Pre-fix report says L-NONE. P4's earlier local screen had E2/E3/E6 flags; these are script flags, not confirmed defects. | 0 QC; no shared P4 review result. | **Hold** | Obtain final version and assigned visual review. Keep isolated warnings separate from a lot-wide conclusion. |
| lo6 | Final not confirmed. Pre-fix report flags L-Z: Car median base −1.230 m (n=128, +0.510 m vs reference), Cyclist −0.890 m (n=59, +0.670 m). Prior local-ground residuals were +0.518 m and +0.555 m. | 0 QC; no visual sample review. | **Hold** | TK-2 remains open. Obtain P2's final file and post-fix report, then review the exact sampled CVAT shapes. Do not treat API version matching as a visual finding. |

The available pre-fix report flags lo1, lo3, lo4, and lo6; lo2 and lo5 are L-NONE in that report. Those flags describe the starting files only. They do not determine the post-fix verdict. Each working Hold reflects missing final-version/review evidence, not a finding that the lot is defective.

## QC and release gate

Required draw command after P2 confirms the six final files:

```sh
python scripts/qc_sample.py draw data --group DangAnhTuyen --fixed ket-qua --out ket-qua/qc.csv
```

Then reviewers must inspect the sampled boxes and complete `reviewer`, `code`, `level`, and evidence note. Run:

```sh
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
python scripts/qc_sample.py validate ket-qua/qc.csv --data data --fixed ket-qua
```

Do not report P4 QC complete until the CSV validates against the final hashes, has at least 60 unique completed reviews and at least 8 per lot (or the lab's documented sparse-lot handling), and has no pending rows. If the eligible sample is short, record `qc_shortfall` and Hold under the lab rule. P1 owns the final diagnosis and group verdict.

## Blockers and owners

| Owner | Missing handoff |
|---|---|
| P2 · 03178 Nguyễn Cao Ngọc Đức | `script_note.md`; six confirmed final-file decisions (provide fixed JSON where changed; explicitly confirm unchanged pre-label as final where allowed); `batch_report_sau_sua.json` recomputed from those exact six versions; synchronization of assigned CVAT task/job and review handoffs. |
| P1 · 03039 Đặng Anh Tuyền | Reconcile P1's reported lo1/lo2/lo6 checks with synchronized final artifacts; provide final diagnosis/verdict after P4 QC. |
| P3 · 03213 Lê Trung Tá | Shared audit/fix artifacts are present. Confirm whether any additional review/fix rows exist beyond the three unopened lo4 candidates and header-only fix log. |
| P5 · 03025 Trần Thọ Lâm | Personal report is missing; group submit checkpoint remains blocked independently of P4. |

P4 also needs live CVAT access for the assigned review rotations: round 1 lo5, round 2 lo3, and round 3 lo4 per the five-member table in `TEAM.md`. No review is claimed complete here.
