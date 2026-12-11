# Trạng thái bản bàn giao nộp

Bản bàn giao có đủ các file chính. Các phần chưa hoàn tất được liệt kê dưới đây.

- QC chính thức: 0/60 mẫu có kết quả xác nhận.
- Đã đo tự động 60 mẫu: 24 mẫu có cờ; 3 mẫu vượt ngưỡng kích thước E3 theo rule_size. Các cờ không đồng nghĩa lỗi đã xác nhận.
- Nhận định hình học sơ bộ nằm trong qc_visual_findings.md, chưa được thành viên xác nhận. Các hình dựng chỉ giữ cục bộ.
- Sáu quyết định làm việc hiện là Hold; root_cause đã phân loại tạm thời, chưa xác nhận độc lập; xem lý do và giới hạn trong diagnosis.json.
- Bản cuối lo1 còn cần đối chiếu chênh lệch số hộp; lo4 còn chờ lựa chọn bản cuối. Nếu đổi phiên bản, cần chạy lại báo cáo và rút lại QC.
- Checkpoint lock chưa đạt do thiếu kết quả QC hợp lệ.

Các tag lock-d25 và submit-d25 đánh dấu bản bàn giao nguyên trạng, không chứng nhận checkpoint thành công. Đọc cùng qc.csv, diagnosis.json và decision.md để đối chiếu trạng thái thực tế.
