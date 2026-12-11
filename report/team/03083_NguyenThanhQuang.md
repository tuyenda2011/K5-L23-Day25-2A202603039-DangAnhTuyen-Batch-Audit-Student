# Báo cáo cá nhân · 03083 Nguyễn Thanh Quang (P4)

**Nhóm:** DangAnhTuyen · **Mã vai:** P4 · **Trạng thái:** P4_BLOCKED, bàn giao có ghi rõ phần còn chờ.

## Công việc và bằng chứng đã hoàn thành

- Đồng bộ nhánh `ThanhQuang` tới `origin/main` bằng fast-forward; không ghi đè dữ liệu cục bộ. Đã xác nhận artifact P3 mới trên main.
- Đọc quy định Day 25, phân công `TEAM.md`, phiếu cá nhân, audit plan và các artifact có trong workspace.
- Rà soát sáu lot: workspace có `data/lo1`–`data/lo6` với `prelabel.json`; không có `lo<n>_fixed.json`, `batch_report_sau_sua.json` hoặc `script_note.md`. Vì vậy pre-label chưa được P2 xác nhận là bản cuối và không được dùng để tạo QC chính thức.
- Đối chiếu `ket-qua/audit_log.csv`: có ba ứng viên lo4, cả ba `opened=N`; `ket-qua/fix_log.csv` chỉ có header. Không tính các ứng viên này là lượt mở hoặc phép sửa.
- Đã xem lại số liệu sàng lọc cục bộ: lo5 có các cờ E2/E3/E6 nhưng chúng không phải lỗi reviewer; lo4 có cảnh báo Car nhỏ và Cyclist lệch mốc với median thay đổi theo frame; lo3 Pedestrian n=7 dưới ngưỡng 15; lo6 Car n=128 và Cyclist n=59 lệch đáy box đáng kể theo mốc. Các số đo ưu tiên review, không thay thế xác nhận trực tiếp.
- Bằng chứng lo6 đã ghi nhận trước đây: task `D25-DANGANHTUYEN-lo6` là task 2/job 2, sáu frame, 192 cuboid; phép đọc API so phiên bản annotation với pre-label không thấy mismatch. Đây không phải kiểm tra hình học trên cảnh. CVAT không phản hồi ở lần thử endpoint trong lượt thực thi này.
- Cập nhật `decision.md` với trạng thái và điều kiện quyết định theo từng lot; cập nhật TK-2 thành ticket mở với box ứng viên và điều kiện đóng; đồng bộ workbook với audit/fix log thật và trạng thái QC bằng 0.
- Chạy test bằng `.venv`: **79 passed**. Gọi `pytest` bằng Python global không thu thập được do thiếu SciPy; đây là khác biệt môi trường, không phải lỗi test trong venv.

## Phân công vòng và review trực tiếp

`TEAM.md` (nhóm 5 người) giao P4 lo5 ở vòng 1, lo3 ở vòng 2 và lo4 ở vòng 3. Không có review trực quan nào trong các vòng này được ghi nhận trong audit log hiện có; tôi không khai đã mở CVAT hay đã xác nhận box. Cần P2/P3 bàn giao đúng task/job và người giữ máy để thực hiện.

## Kết quả QC và quyết định

- QC chính thức: **0 mẫu đã review**; không có `ket-qua/qc.csv`. Các hàng chờ preliminary trong `local/` không được tính.
- Số lỗi E1–E8 mức nặng/đáng kể/nhẹ đã xác nhận: chưa có.
- Khuyến nghị làm việc gửi P1: Hold cả sáu lot cho tới khi P2 xác nhận sáu final-file, có batch report sau sửa và reviewer hoàn tất mẫu đúng hash. Đây là trạng thái thiếu bằng chứng, không phải kết luận sáu lot đều lỗi.
- TK-2 lo6: mở/chờ thêm bằng chứng; không khẳng định nguyên nhân gốc và không có phép sửa sau để so sánh.

## Công cụ và giới hạn

Dùng `scripts/p4_finalize.py`, `scripts/qc_sample.py`, `scripts/p4_qc_assistant.py`, `scripts/build_workbook.py`, `labkit` checkpoint và CVAT API read-back đã lưu trước đó. `p4_finalize.py` hiện dừng an toàn khi thiếu sáu file cuối và report sau sửa. Checkpoint audit/lock/submit báo thiếu artifact P2; submit còn thiếu báo cáo MSSV 03025 và 03178. Không có ảnh camera, LiDAR, calibration hay dữ liệu VF nào được gửi tới AI/dịch vụ ngoài.

## Exit ticket

1. Lỗi box riêng lẻ cần một xác nhận E1–E8; lỗi cả lô cần kiểu lặp lại trên class đủ mẫu cùng bằng chứng thống kê và review trực tiếp. Ví dụ lo6 có median đáy Car −1.230 m (n=128) và Cyclist −0.890 m (n=59), lần lượt lệch +0.510 m và +0.670 m so mốc; đây là tín hiệu trên pre-label, chưa xác nhận lỗi cuối.
2. Muốn giữ phép sửa phải so report trước/sau trên đúng JSON, xác nhận lỗi hệ thống đã giảm và xem các box khác frame sau sửa. Chưa có final JSON/report sau sửa trong workspace nên P4 chưa đưa ra phép đo before/after.
3. Nếu chỉ có 7 box đủ điều kiện QC, xem hết 7 box, ghi `qc_shortfall`, và giữ Hold theo lab guideline; không bù bằng cách chọn lại mẫu ngoài lot.

## Phần cần người viết xác nhận

Phiếu trải nghiệm cá nhân và các nhận xét “tôi đã đổi ý” chưa được tự điền vì cần xác nhận trực tiếp từ người thực hiện. P4 review lo5/lo3/lo4, phản hồi sau T7 và mọi lượt mở CVAT vẫn đang chờ.
