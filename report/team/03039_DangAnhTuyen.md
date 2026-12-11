# Báo cáo cá nhân · Day 25

- **Họ và tên:** Đặng Anh Tuyền
- **MSSV:** 03039
- **Mã vai:** P1
- **Nhóm:** DangAnhTuyen (Lớp K5-L23)

## 1. Phần việc đã thực hiện
- Thiết lập và cập nhật danh sách thành viên, phân vai không chồng chéo trong `TEAM.md`.
- Thống kê cỡ mẫu 6 lô (`check_setup.py --counts`), xây dựng và push kế hoạch kiểm định `ket-qua/audit_plan.md` trước hạn 15:00 (gồm 4 giả thuyết có ngưỡng bác bỏ bằng số, bộ chỉ số script và phân bổ ngân sách 40 lượt soi).
- Tạo và quản lý 2 task CVAT `D25-DANGANHTUYEN-lo1` (Task 41, 220 cuboid) và `D25-DANGANHTUYEN-lo2` (Task 42, 145 cuboid).
- Đo kiểm định lượng và kiểm tra trên CVAT cho `lo1` (phát hiện `L-XY`, đề xuất phép sửa `--dx -0.35 --dy 0.35`), `lo2` (`L-NONE`), và `lo6` ở vòng 2 (phát hiện `L-Z`, đề xuất phép sửa `--dz -0.45`).
- Có phiếu lỗi `ket-qua/tickets/TK-3.md` về `L-XY` trên `lo1` và bản tổng hợp chẩn đoán 6 lô tại `ket-qua/diagnosis.json`. Chẩn đoán đang chờ xác nhận: QC lo1/lo2 chưa có reviewer/kết quả trong CSV; chưa có bằng chứng tag `lock-d25` trong danh sách tag cục bộ đã kiểm tra. Chưa xác nhận đã chấm QC hoặc khóa bài lúc 17:25.

## 2. Phiếu tự ghi chép & đối chiếu
- **Lô `lo1`:** Tổng điểm LiDAR trong 219 box tăng từ 30.406 lên 45.760 (+50,5%) khi dịch `dx = -0,35 m, dy = +0,35 m`, khẳng định lỗi `L-XY` trên toàn bộ lô.
- **Lô `lo2`:** Không lệch độ cao (`base − ground_z = +0,079 m`), không lệch ngang (`dxy = (0, 0)`), kích thước Car chuẩn (`4,39 × 1,83 × 1,56 m`) và hướng yaw khớp làn đường với các lô còn lại → giữ nguyên bản gốc (`L-NONE`).
- **Lô `lo6`:** Trung vị `base − ground_z` là `+0,518 m` (Car) và `+0,555 m` (Cyclist), dịch `--dz -0.45` đưa đáy Car từ `−1,23 m` về `−1,68 m` và tăng tổng điểm LiDAR từ 40.497 lên 45.899.
- **Một điều rút ra sau đối chiếu:** Không vội kết luận lỗi cả lô từ các class có cỡ mẫu nhỏ (như `Pedestrian` chỉ 5–14 box hay `Bus` chỉ 2–4 box); luôn đối chiếu chéo với các lô còn lại của cùng model trước khi quyết định sửa.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box (lỗi lẻ `E1–E8`) chỉ xuất hiện rải rác trên từng vật thể riêng lẻ (như box ma ở xa, vật bị che khuất) và không sửa được bằng một phép biến đổi chung; ngược lại, **lỗi cả lô (`L-*`)** là sai lệch có hệ thống lặp lại cùng chiều, cùng biên độ trên hầu hết các box của cả một class (hoặc toàn lô) và lệch rõ rệt so với các lô khác của cùng model, nên có thể khắc phục bằng một phép dịch/xoay/co giãn chung.
   - Ví dụ: **`L-Z`** trên `lo6` — trung vị `base − ground_z` của `Car` (`n = 128`) đạt **`+0,518 m`** (đáy box `z − h/2 = −1,23 m` so với mức tham chiếu `−1,74 m`, trong khi `lo1–lo5` chỉ ở `+0,05` đến `+0,14 m`), và `Cyclist` (`n = 59`) đạt **`+0,555 m`**. Bất kỳ ai chạy lại phép đo `median((z − h/2) − ground_z)` trên `data/lo6/prelabel.json` đều kiểm chứng được độ lệch ~`+0,5 m` này.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Giữ phép sửa khi chỉ số thống kê cả lô trên `batch_report_sau_sua.json` tiến rõ về chuẩn (không còn cảnh báo lỗi cả lô) **và** khi mở kiểm chứng trực quan trên các box khác không làm phát sinh lỗi mới; hoàn tác ngay nếu chỉ số xấu đi hoặc làm lệch các box vốn đúng.
   - Ví dụ trên `lo1` sau khi chạy `fix_lot.py --dx -0.35 --dy 0.35`: tổng số điểm LiDAR nằm bên trong 219 box tăng từ **30.406 điểm** (trước sửa) lên **45.760 điểm** (sau sửa, tăng **+50,5%**; riêng `Car` tăng từ 25.385 lên 35.591 điểm). Để xác minh, ở Vòng 3 chọn mở ít nhất **2 box khác** (chưa mở ở Vòng 2, ưu tiên khác frame, rút bằng seed) trên bản `lo1_fixed.json` trong CVAT (góc nhìn Top và Side) để chắc chắn khung 3D ôm sát cụm điểm LiDAR và không lệch sang chiều ngược lại.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì lô có dưới **8 box** đủ điều kiện QC (trong bán kính ngang 50 m), nhóm phải xem hết toàn bộ 7 box đó (lệnh `qc_sample.py draw` sẽ lấy bù từ lô khác cho đủ tổng 60 box), bắt buộc chọn quyết định **`Hold`** (và giữ `Hold` đến lúc nộp), đồng thời ghi lý do thiếu mẫu vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`).
