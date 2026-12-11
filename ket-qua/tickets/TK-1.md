# TK-1 · Cyclist nghi ngược hướng trên lo3

- **Mã:** TK-1
- **Batch:** lo3
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** 7/17 Cyclist trong bán kính 50 m có góc lệch tuyệt đối hơn 135° so với Car gần nhất trong 8 m.
- **Bằng chứng:** `batch_report.json` chưa tạo quy tắc L-YAW riêng; phép đo từ `data/lo3/prelabel.json` cho 17 cặp, 7 cặp (41,2%) ngược hướng theo ngưỡng >135°.
- **Ví dụ:** Cần ghi frame/box_id sau khi đối chiếu 2 box Cyclist nghi ngược trong CVAT.
- **Tác động:** Nghi ảnh hưởng ít nhất 7 Cyclist trong phạm vi đo; nếu ngược hướng thực sự trên camera, yaw sai có thể làm sai va chạm/suy hướng đầu xe.
- **Đề nghị:** Đội model kiểm tra quy đổi yaw 0–360° và đầu–đuôi Cyclist; chỉ áp dụng phép `--dyaw` cả lô sau khi ≥2 box được xác nhận cùng loại lỗi trên camera.
- **Đã làm:** Chưa sửa `lo3`; giữ phiên bản gốc cho tới khi xác nhận trực tiếp.
