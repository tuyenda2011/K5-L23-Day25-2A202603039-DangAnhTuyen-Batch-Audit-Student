# TEAM · Day 25

- Mã nhóm: DangAnhTuyen
- Lớp: K5-L23

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03039 | Đặng Anh Tuyền | P1 | Giữ CVAT lo1-lo2, kế hoạch (audit_plan.md), chẩn đoán & diagnosis.json, TK-3.md, chốt plan & lock-d25 |
| 03178 | Nguyễn Cao Ngọc Đức | P2 | Máy chung (6 lô), giữ CVAT lo3-lo4, batch_checks.py, fix_lot.py, batch_report*.json, lo<n>_fixed.json, rút mẫu QC |
| 03213 | Lê Trung Tá | P3 | Giữ CVAT lo5, chặng T1 (prelabel_report.md), audit_log.csv, fix_log.csv, model_defect_report.md, TK-1.md |
| 03083 | Nguyễn Thanh Quang | P4 | Giữ CVAT lo6, Google Sheet 3 tab, QC (qc.csv), decision.md, TK-2.md |
| 03025 | Trần Thọ Lâm | P5 | Làm phần sau lock-d25: 5 slide (present.pdf), group_report.md, verdict_revised.json (nếu có), chốt submit-d25 |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Đặng Anh Tuyền |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Nguyễn Cao Ngọc Đức |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Lê Trung Tá |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Thanh Quang |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Trần Thọ Lâm |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
