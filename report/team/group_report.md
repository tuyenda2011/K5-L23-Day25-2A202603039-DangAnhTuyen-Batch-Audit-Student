# Báo cáo nhóm · Day 25

- **Mã nhóm:** DangAnhTuyen
- **Lớp / Level:** K5-L23
- **Liên kết phân công:** [TEAM.md](../../TEAM.md)
- **Thư mục bằng chứng:** [ket-qua/](../../ket-qua/)

## 1. Phân công nhiệm vụ

| Mã vai | MSSV | Họ và tên | Nhiệm vụ chính |
| --- | --- | --- | --- |
| P1 | 03039 | Đặng Anh Tuyền | Lập kế hoạch (`audit_plan.md`), giữ CVAT `lo1–lo2`, tổng hợp `diagnosis.json` & `TK-3.md` |
| P2 | 03178 | Nguyễn Cao Ngọc Đức | Máy chung 6 lô, giữ CVAT `lo3–lo4`, chạy script sàng lọc, xuất `lo1_fixed.json`, `lo6_fixed.json` và rút mẫu 60 box `qc.csv` |
| P3 | 03213 | Lê Trung Tá | Giữ CVAT `lo5`, thực hiện T1 (`prelabel_report.md`), mở kiểm tra `lo1/lo2/lo3` (7 lượt trong log, hai dòng lo2 bổ sung từ báo cáo), tổng hợp `model_defect_report.md` & `TK-1.md` |
| P4 | 03083 | Nguyễn Thanh Quang | Giữ CVAT `lo6`, tổng hợp điều kiện QC (`decision.md`), viết `TK-2.md` |
| P5 | 03025 | Trần Thọ Lâm | Tổng hợp báo cáo nhóm (`group_report.md`), báo cáo cá nhân và nội dung 5 slide (`present.pdf`) |

## 2. Bảng tổng hợp 6 batch (theo `ket-qua/diagnosis.json` & `ket-qua/decision.md`)

*Ghi chú trạng thái QC:* Nhóm đã rút danh sách **60 mẫu QC** với giá trị khởi tạo ngẫu nhiên cố định `DangAnhTuyen` (`lo1`: 13, `lo2`: 8, `lo3`: 8, `lo4`: 10, `lo5`: 10, `lo6`: 11). Tại thời điểm tổng hợp, chưa khóa bài, cả 60 dòng đều chưa có kết quả chấm trực tiếp (`0/60` mẫu QC hoàn thành) và `root_cause` mới được phân loại tạm thời, có lý do và giới hạn trong `diagnosis.json`, nên cả sáu lô tạm **Hold**; trạng thái này không thay yêu cầu hoàn thành QC trước checkpoint lock.

| Batch | Box ≤50 m | Chẩn đoán (`diagnosis.json`) | Phép sửa & phiên bản rút mẫu (`final_file`) | Lượt mở (`audit_log.csv`) & QC | Quyết định | Dẫn chứng |
| --- | ---: | --- | --- | --- | --- | --- |
| **lo1** | 219 | **`L-XY`** (lệch tâm ngang hệ thống khoảng `(+0,35; −0,35)` m) | Dịch ngang `dx = -0,35 m, dy = +0,35 m` cho 220 box (`lo1_fixed.json`); điểm LiDAR trong 219 box tăng **30.406 → 45.760 (+50,5%)** | **2 lượt mở** (`s03f21:p7` / `pp_id 91` và `s03f49:p1` / `pp_id 49`): **0/2 đạt** (vẫn lệch sau dịch); **13 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `TK-3.md` |
| **lo2** | 114 | **`L-NONE`** (`Car` `4,39 × 1,83 × 1,56 m`, `base − ground_z = +0,079 m`, `dxy = (0, 0)`) | Giữ pre-label gốc (không biến đổi) | **2 lượt mở** bổ sung từ báo cáo P3: `s01f05:p4` lệch góc, `s02f22:p9` đáy không chạm đất; chưa đo mức lệch; **8 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `decision.md` |
| **lo3** | 183 | **`L-NONE`** (bác bỏ nghi vấn `L-YAW` từ 7/17 cặp lệch `> 135°`; cảnh báo `L-Z` Pedestrian `n = 7 < 15`) | Giữ pre-label gốc (không xoay hàng loạt) | **3 lượt mở** (`pp_id` 787, 957, 418): **0/3 sai hướng** (chỉ kiểm yaw, riêng `pp_id 957` còn nghi E2); **8 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `TK-1.md` |
| **lo4** | 170 | **Nghi `L-SIZE`** trên `Car` (`0/135` Car đạt Bảng 4.3, trung vị `3,540 × 1,486 × 1,274 m`) | Chưa chốt phép sửa (bản thử `scale 1,16` chỉ đạt 71/135 Car); dùng pre-label gốc cho hàng chờ QC | **0 lượt mở** (`3` ứng viên vẫn `opened=N`); **10 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `model_defect_report.md` |
| **lo5** | 182 | **`L-NONE`** (có 66 box gắn cờ lẻ E2/E3/E6 trên script) | Giữ pre-label gốc (không biến đổi) | **0 lượt mở** trong `audit_log.csv`; **10 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `decision.md` |
| **lo6** | 192 | **`L-Z`** (trung vị `base − ground_z` Car `+0,518 m`, Cyclist `+0,555 m`; đáy Car `−1,230 m` vs chuẩn `−1,74 m`) | Hạ độ cao `dz = -0,45 m` cho 192 box (`lo6_fixed.json`); đưa `base − ground_z` Car còn `+0,068 m`, Cyclist `+0,105 m`, E2 giảm `135 → 73` | **0 lượt mở** trong `audit_log.csv` (`rechecked=N` trong `fix_log.csv`); **11 mẫu QC** chờ chấm | **Hold** | `diagnosis.json`, `TK-2.md` |

## 3. Tóm tắt kết quả các chặng & dẫn chứng trong `ket-qua/`

T1 · Đo mốc đối chiếu ([prelabel_report.md](../../ket-qua/prelabel_report.md)): Frame s01f02 (28 → 22 cuboid) tốn 10,2 / 22 đơn vị công sửa quy ước, tiết kiệm 53,6% so với vẽ mới.

T2 · Kế hoạch kiểm định ([audit_plan.md](../../ket-qua/audit_plan.md)): Đề ra 4 giả thuyết bác bỏ bằng số (L-Z, L-SIZE, L-XY, L-YAW), yêu cầu class n ≥ 15 và ngân sách 40 lượt mở box.

T3 & T5 · Sàng lọc script & Báo cáo lỗi model ([batch_report.json](../../ket-qua/batch_report.json), [model_defect_report.md](../../ket-qua/model_defect_report.md), [script_note.md](../../ket-qua/script_note.md)):

    Phát hiện 516 cờ trên 456 / 1.060 cuboid (43,0%) trong bán kính ≤ 50 m (400 E2, 66 E3, 50 E6), tập trung ở Car (296) và Cyclist (134), phân bố theo khoảng cách <15 m (98), 15–<30 m (190), 30–50 m (168).

    Ghi nhận hạn chế của script (L-SIZE < 80% cờ cả 6 lô; L-XY lệch tâm do LiDAR chỉ thấy một mặt vật; L-Z nhiễu địa hình), đồng thời lập 3 phiếu theo dõi: [TK-1](../../ket-qua/tickets/TK-1.md) (lo3), [TK-2](../../ket-qua/tickets/TK-2.md) (lo6), [TK-3](../../ket-qua/tickets/TK-3.md) (lo1).

T4 & T6 · Nhật ký mở box & Quyết định làm việc ([audit_log.csv](../../ket-qua/audit_log.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)):

    Ghi nhận chính thức 7 lượt mở (opened=Y) của P3 (lo1: 2, lo2: 2, lo3: 3; hai dòng lo2 bổ sung từ báo cáo), nằm trong ngân sách 40 lượt.

    Đã rút đủ 60 mẫu QC (qc.csv, seed DangAnhTuyen) nhưng chưa có lượt chấm xác nhận (0/60), nên toàn bộ 6 lô được giữ Hold


## 4. Kết luận sau phản biện và điều nhóm bỏ sót

*(Ghi nhận hiện trạng nhóm trước phiên phản biện; bổ sung sau khi nhận đáp án T7–T8 từ Coach)*

- **Điều nhóm bỏ sót / chưa kiểm:**
  1. **Chưa hoàn thành chấm 60 mẫu QC trong `ket-qua/qc.csv`:** Đã rút danh sách 60 mẫu (`13/8/8/10/10/11` mẫu mỗi lô) nhưng cả 60 dòng đều chưa điền kết quả kiểm tra trực quan (`0/60`), dẫn tới chưa đủ điều kiện chuyển sang `Release`.
  2. **Mâu thuẫn sau sửa tại `lo1` và chênh lệch số lượng box trên snapshot bổ sung:** Dù phép dịch `dx = -0,35, dy = +0,35 m` tăng tổng điểm LiDAR thêm `+50,5%` (30.406 → 45.760), 2 box mở sau sửa (`s03f21:p7` và `s03f49:p1`) vẫn lệch (`0/2` đạt), đồng thời tệp `lo1_verified.csv` chỉ có `64/220` cuboid nên chưa thể thay thế `lo1_fixed.json`.
  3. **Thiếu nhật ký mở box của P1 và xác minh sau sửa cho `lo6`, `lo4`, `lo5`:** Các lượt mở của P1 trên `lo1, lo2, lo6` chưa được ghi đầy đủ; hai lượt P3 trên `lo2` đã được bổ sung từ báo cáo vào `audit_log.csv`; `lo6` sau hạ `0,45 m` có `rechecked=N` trong `fix_log.csv`; `lo4` và `lo5` chưa có lượt mở kiểm tra trực quan (`0` lượt mở).
- **Lý do giữ quyết định `Hold` cho cả 6 lô:** Theo thang điểm của bài lab, `Hold` phản ánh trung thực tình trạng thiếu bằng chứng xác minh sau sửa và thiếu kết quả QC chính thức, tránh rủi ro bị trừ nặng nếu kết luận sai `Release` hoặc `Rework`.