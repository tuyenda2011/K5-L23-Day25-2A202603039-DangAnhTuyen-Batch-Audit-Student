# TK-2 · Độ cao đáy box của Car/Cyclist ở lo6

- **Mã:** TK-2
- **Batch:** lo6
- **Mức:** chinh (đáng kể; cần xác minh trực quan trước khi chốt)
- **Trạng thái:** cần thêm bằng chứng; chưa gửi Coach
- **Kiểu:** L-Z (nghi vấn, chưa xác nhận sau sửa)
- **Hiện tượng:** Trên pre-label lo6, median đáy box `z − h/2` cao hơn mốc README **+0,510 m ở Car (n=128)** và **+0,670 m ở Cyclist (n=59)**. Đối chiếu 117 Car và 56 Cyclist có ước lượng local-ground cho median residual tương ứng **+0,518 m** và **+0,555 m**.
- **Bằng chứng:** `local/p4/lz_analysis.md` tính lại các median, độ lệch theo frame và local-ground từ `data/lo6/prelabel.json` cùng LiDAR cục bộ. Báo cáo P1 `report/team/03039_DangAnhTuyen.md` độc lập cũng nêu +0,518 m (Car) và +0,555 m (Cyclist). Kiểm tra API chỉ đọc ngày 2026-12-11 xác nhận task `D25-DANGANHTUYEN-lo6` (task 2/job 2) có 192 cuboid trên 6 frame; 192/192 khớp hình học, class và thuộc tính với pre-label hiện tại. Việc này xác nhận phiên bản annotation, không xác nhận box đúng với vật thể trên ảnh.
- **Ví dụ:** ứng viên kiểm tra số liệu trong bán kính 35 m: `s01f43:p12` Car, đáy −1,420 m, local-ground −1,937 m, residual +0,517 m ở 30,7 m; `s01f43:p27` Cyclist, đáy −1,129 m, local-ground −1,891 m, residual +0,762 m ở 21,4 m. Đây là box ID theo thứ tự pre-label/CVAT; chưa ghi nhận là đã mở xem trực quan.
- **Tác động:** Nếu xu hướng được xác nhận và vẫn còn trong bản cuối, có thể ảnh hưởng hệ thống 128 Car và 59 Cyclist. Pedestrian chỉ có 5 box nên không dùng để kết luận lỗi hàng loạt. Chưa có JSON cuối, QC hoặc batch report sau sửa để xác định số lỗi còn lại.
- **Đề nghị:** Đội model kiểm tra lệch trục/offset Z, frame và alignment; đối chiếu box ở nhiều frame với mặt đường/camera. Chỉ áp dụng transform cả lô nếu reviewer xác nhận cùng chiều, gần cùng biên độ trên mẫu theo audit plan, rồi chạy lại report và QC với hash mới.
- **Đã làm:** Đã đối chiếu số đo độc lập, lưu danh sách box ứng viên và xác minh task annotation hiện khớp pre-label. Chưa sửa annotation hoặc ghi CVAT; không có lượt mở nào được ghi. Cần audit log/ngân sách chung, xác nhận reviewer, bản cuối P2 và batch report sau sửa trước khi chốt mức độ, trạng thái hay nguyên nhân gốc.

## Nguồn và giới hạn

- `ket-qua/audit_plan.md` quy định xác nhận L-Z bằng thống kê trên class đủ mẫu và review trực tiếp; local-ground chỉ là chỉ báo hỗ trợ, có thể nhiễu bởi dốc, lề đường hoặc vật thể lân cận.
- `local/p4/lz_analysis.md` và `local/p4/cvat/lo6_box_mapping.csv` là tệp làm việc cục bộ; không đưa dữ liệu cảm biến vào repository.
- Phiếu này khác TK-3: TK-3 ghi nhận L-XY ở lo1; TK-2 theo dõi nghi vấn độ cao ở lo6.