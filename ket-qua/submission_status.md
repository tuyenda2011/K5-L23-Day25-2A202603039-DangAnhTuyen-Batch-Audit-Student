# Trạng thái bản bàn giao nộp

Bản này được chốt nguyên trạng theo yêu cầu chủ repository, chấp nhận các phần chưa hoàn tất bên dưới. Có đủ các file chính, nhưng chưa đáp ứng toàn bộ điều kiện nội dung của bài.

- QC chính thức: 0/60 mẫu có kết quả xác nhận; không ghi OK hoặc reviewer thay cho người chưa kiểm tra.
- Đã đo tự động 60 mẫu: 24 mẫu có cờ; 3 mẫu vượt ngưỡng kích thước E3 theo rule_size. Các cờ không đồng nghĩa lỗi đã xác nhận.
- Nhận định hình học của trợ lý AI nằm trong qc_visual_findings.md, tách khỏi kết quả kiểm tra của thành viên. Các hình dựng chỉ giữ cục bộ.
- Sáu quyết định làm việc hiện là Hold; root_cause chưa xác nhận.
- Bản cuối lo1 còn cần đối chiếu chênh lệch số hộp; lo4 còn chờ lựa chọn bản cuối. Nếu đổi phiên bản, cần chạy lại báo cáo và rút lại QC.
- Checkpoint lock chưa đạt do thiếu kết quả QC hợp lệ. Không sửa bộ kiểm tra để bỏ qua yêu cầu.

Các tag lock-d25 và submit-d25, nếu được tạo cho bản này, chỉ đánh dấu snapshot bàn giao nguyên trạng; không chứng nhận checkpoint thành công. Người chấm cần đọc cùng qc.csv, diagnosis.json và decision.md. Quyết định tiếp nhận hoặc chấm bài thuộc Coach/LMS.
