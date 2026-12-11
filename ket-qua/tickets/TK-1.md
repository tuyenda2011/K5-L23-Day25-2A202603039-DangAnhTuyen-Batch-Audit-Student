# TK-1 · Kiểm chứng nghi vấn L-YAW Cyclist lo3

- **Mã:** TK-1
- **Batch:** lo3
- **Mức:** chưa xác nhận lỗi; không gán mức lỗi thực tế.
- **Trạng thái:** nghi vấn chưa được xác nhận qua mẫu trực tiếp; không sửa hàng loạt.
- **Kiểu:** L-YAW (giả thuyết).
- **Hiện tượng:** 7/17 cặp Cyclist–Car gần trong 8 m có Δyaw >135° (41,2%).
- **Bằng chứng:** `script_note.md` và báo cáo P2 `d800d3b`; P3 kiểm tra CVAT 3 box:
  - `s03f14:p25`, pp_id=787, 177,25°: đúng yaw.
  - `s03f45:p3`, pp_id=957, 175,72°: đúng yaw; E2 chưa xác minh.
  - `s03f45:p29`, pp_id=418, 171,97°: đúng yaw.
- **Tác động:** 0/3 mẫu xác nhận lỗi yaw; chưa xác định số lỗi thật của toàn lô. Khác hướng lưu thông không đồng nghĩa đảo đầu.
- **Đề nghị:** cải thiện sàng lọc bằng hướng làn/đầu xe; chỉ xoay cả lô khi có bằng chứng trực tiếp đủ mạnh.
- **Đã làm:** giữ pre-label gốc lo3, ghi 3 lượt mở P3 trong `audit_log.csv`. Không tuyên bố box hoàn toàn OK vì chỉ kiểm yaw.

Phiếu ghi nhận cảnh báo chưa được xác nhận, không phải phiếu khẳng định lỗi model. Nếu yêu cầu 3 phiếu lỗi đã xác nhận, nhóm cần thêm bằng chứng trực quan cho một vấn đề khác.
