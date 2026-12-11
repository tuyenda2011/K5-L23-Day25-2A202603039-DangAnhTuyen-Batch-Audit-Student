# TK-2 · Độ cao đáy hộp Car/Cyclist ở lo6

- **Mã:** TK-2
- **Batch:** lo6
- **Phụ trách:** P4; phiên bản dữ liệu và phép sửa do P2 bàn giao.
- **Mức:** chinh, tạm thời; chưa xác nhận bằng kiểm tra trực quan sau sửa.
- **Trạng thái:** mở, chờ kiểm tra sau sửa và QC.
- **Kiểu:** L-Z.
- **Hiện tượng ban đầu:** Car có 128 hộp, trung vị đáy cao hơn mốc tham chiếu +0,510 m; Cyclist có 59 hộp, lệch +0,670 m. Độ lệch so nền cục bộ lần lượt +0,518 và +0,555 m.
- **Bằng chứng sau sửa:** P2 đã bàn giao `lo6_fixed.json`, `script_note.md` và `batch_report_sau_sua.json`. Phép hạ `dz=-0.45` áp dụng cho 192 hộp đưa trung vị độ lệch so nền của Car xuống +0,068 m và Cyclist xuống +0,105 m; số cờ E2 giảm 135 xuống 73. Đây là chỉ số tự động, chưa xác nhận hộp khớp vật thể.
- **Ví dụ ban đầu:** `s01f43:p12` (Car, pp_id 857) và `s01f43:p27` (Cyclist, pp_id 588). Task/job 2/2 và shape 163/178 thuộc lần đối chiếu API bản gốc trước đây; không dùng các ID đó như bằng chứng đã xem bản sửa. P2 bàn giao bản sửa tại task/job 11/11 trên máy chung; cần xác minh ánh xạ khi mở.
- **Tác động:** Phép sửa tác động 192 hộp. Mức lỗi còn lại chưa được xác nhận trực quan; không suy rộng từ 5 Pedestrian thành lỗi cả lớp.
- **Nguyên nhân gốc:** chưa xác nhận; cần phân biệt sai lệch đầu ra model, căn chỉnh cảm biến và quy trình xuất nhãn.
- **Đã làm:** đo trước/sau, có bản sửa và danh sách QC. So khớp API 192/192 ở bản gốc chỉ xác nhận phiên bản. Audit log chưa có lượt mở lo6; fix log vẫn `rechecked=N`; 11 mẫu QC lo6 chưa chấm.
- **Đề nghị và điều kiện đóng:** kiểm tra trực quan bản sửa, ghi người thực hiện cùng bằng chứng; chấm các mẫu QC đúng hash và tổng hợp. Nếu đổi phiên bản phải chạy lại báo cáo, rút lại mẫu và kiểm tra lại. P1 chốt quyết định theo kết quả; hiện giữ Hold.

Nguồn: `script_note.md`, `batch_report_sau_sua.json`, `fix_log.csv`, `audit_log.csv`, `qc.csv`, `diagnosis.json`. Số đo trước sửa trong tài liệu P1/P4 là bằng chứng được bàn giao, không phải lượt kiểm tra mới.
