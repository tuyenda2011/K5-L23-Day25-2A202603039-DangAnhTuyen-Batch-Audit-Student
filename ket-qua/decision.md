# Quyết định cho 6 batch · Nhóm DangAnhTuyen

**Bản đánh giá hiện có:** dựa trên pre-label hiện tại. Các verdict dưới đây là quyết định làm việc có căn cứ theo dữ liệu đang thấy; chưa phải phán quyết khóa/nộp vì artifact final, log nhóm và QC chính thức chưa được đồng bộ. Không suy từ cờ script thành lỗi reviewer.

Mẫu thử chuẩn bị theo `random.seed("DangAnhTuyen")`, lệnh chính thức khi đủ điều kiện: `python scripts/qc_sample.py draw data --group DangAnhTuyen --fixed ket-qua --out ket-qua/qc.csv`. Hiện chưa có QC review hợp lệ; 60 mẫu trong `local/p4/qc_review_queue_preliminary.csv` dùng pre-label hiện tại và không được tính là QC.

| Batch | Verdict làm việc | Lỗi hệ thống còn trong file hiện tại | QC lỗi chinh/nang | Nguyên nhân gốc (giả thuyết) | Căn cứ và điều kiện cập nhật |
|---|---|---|---|---|---|
| lo1 | **Rework** | L-XY được P1 ghi nhận sau kiểm tra CVAT; chưa thấy final JSON sửa, nên file hiện có vẫn pre-label gốc | Chưa có QC | model (cần P1/P2 xác nhận) | TK-3 ghi phép thử dịch XY làm tăng tổng điểm trong box 30.406→45.760 (+50,5%). Cần JSON cuối và batch rerun; nếu sửa đã được áp dụng và hết lệch, đổi sang Release. |
| lo2 | **Release tạm** | Không có L-* theo kết quả đo/kiểm tra P1 | Chưa có QC | — | P1 báo Car 4,39×1,83×1,56 m, base−ground +0,079 m, không thấy lệch XY/yaw. Chốt lại sau khi nhận final-file/hash và QC. |
| lo3 | **Hold** | Chưa xác nhận; cảnh báo chỉ nằm ở Pedestrian n=7 | Chưa có QC | quy trình đo/địa hình là giả thuyết sai dương, chưa xác nhận | Δ reference −0,270 m nhưng Δ local-ground +0,005 m; median theo frame −1,428 đến −2,089 m. Không kết luận L-Z từ class dưới ngưỡng 15; cần 2 box vòng 3 khác mẫu vòng 2 và bản cuối thực tế. |
| lo4 | **Hold** | Chưa xác nhận; cảnh báo Cyclist n=30 | Chưa có QC | chưa xác định | Median base −1,139 m, Δ reference +0,421 m; Δ local-ground +0,213 m; frame median −0,927 đến −2,410 m. Biến thiên theo frame làm phép sửa chung chưa đủ căn cứ; cần review theo audit plan và batch sau sửa. |
| lo5 | **Hold** | Batch rule L-NONE; chưa loại trừ lỗi lẻ qua review | Chưa có QC | — | P4 đo cục bộ 61 E2, 10 E6, 3 E3; các cảnh báo không phải kết quả reviewer. Car/Cyclist có median kích thước trong dải; Pedestrian median dài 0,98 m (n=10). Cần nhận nhật ký và xác nhận mẫu do P3/P4 được phân công. |
| lo6 | **Rework** | L-Z được P1 ghi nhận trên Car/Cyclist; file hiện tại khớp pre-label, chưa có `lo6_fixed.json` trong handoff | Chưa có QC | model là giả thuyết chính; cần loại trừ frame/calibration/quy trình | Car n=128 Δ reference +0,510 m, local-ground +0,518 m; Cyclist n=59 +0,670/+0,555 m. CVAT API xác nhận 192/192 cuboid khớp pre-label nhưng không tự xác nhận box đúng với vật. Chuyển Release nếu có final JSON sửa, rerun không còn lỗi hệ thống và review sau sửa đạt. |

## QC và tệp cuối

Hiện cả sáu `final_file` trong workspace là `data/lo<n>/prelabel.json` vì không có `ket-qua/lo<n>_fixed.json`. Hash payload `frames` của các phiên bản hiện tại được lưu trong tab `QC_DECISION` của workbook. Chưa có `audit_log.csv`, `fix_log.csv`, `batch_report*.json`, `diagnosis.json` hoặc `qc.csv` đồng bộ trong nhánh này. Vì vậy số lỗi `chinh`, `nang`, tỉ lệ lỗi QC và kết luận cuối sau sửa đều để trống; không thay bằng số cờ.

Không cần chờ `diagnosis.json` để bắt đầu QC. Khi P2 thống nhất sáu JSON cuối và hash, P4 rút mẫu chính thức bằng script, reviewer xem từng box, rồi cập nhật `qc.csv` và quyết định từ kết quả thật. P1 dùng QC và `decision.md` để hoàn tất `diagnosis.json`. Cần đồng bộ log audit/fix chuẩn của P3 để đối chiếu ngân sách và vượt checkpoint audit/lock. Nếu bất cứ JSON nào đổi sau khi rút mẫu, phải rút lại mẫu và hash theo đúng phiên bản mới; không giữ kết quả QC cũ.

Phân bố Rework/Release/Hold hiện khác nhau theo bằng chứng: lo1 và lo6 có báo cáo lỗi hệ thống cụ thể; lo2 có kiểm chứng không thấy lỗi hệ thống; lo3–lo5 còn các câu hỏi khác nhau cần review. Đây chưa phải thay thế chẩn đoán chung của P1.
