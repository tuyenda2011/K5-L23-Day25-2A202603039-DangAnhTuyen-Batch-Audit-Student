# Báo cáo cá nhân · 03083 Nguyễn Thanh Quang (P4)

**Nhóm:** DangAnhTuyen · **Mã vai:** P4
**Trạng thái:** P4 đã hoàn thành đối chiếu số liệu cục bộ và kiểm chứng metadata/annotation lo6 qua API. Phần review trực quan theo lượt, QC chính thức và quyết định cuối đang chờ artifact/log dùng chung cùng xác nhận reviewer.

## Phần việc và kết quả đã làm

- Nhánh hiện tại là `ThanhQuang`; đã chạy `git fetch origin --prune` và kiểm tra `origin/main` ở `916d337`. Ba commit mới gồm báo cáo P1, TK-3 của P1 và kế hoạch audit. Chưa thấy artifact P2/P3 trên remote hoặc trong dữ liệu cục bộ. Các thay đổi staged và working tree P4 được giữ nguyên.
- **CVAT lo6:** dùng cấu hình `.env` để đọc task 2/job 2. Lần export API hiện tại có 6 frame và 192 cuboid; ánh xạ `pp_id` sang shape ID cho thấy 0 sai khác về frame, class, tọa độ, kích thước, yaw và occlusion so với pre-label hiện tại. Bản export/đối chiếu được giữ trong `local/p4/cvat/` (ignored, chỉ ở máy này). Không đẩy annotation hoặc sửa task. Kết quả xác nhận phiên bản annotation khớp dữ liệu nguồn, không xác nhận box đúng với vật thể trên ảnh.
- **Vòng 1 · lo5:** chạy lại rule cục bộ. Có 61 cờ E2 (Car 36, Cyclist 18, Pedestrian 7), 10 E6 (đều Car), 3 E3 ở Pedestrian; batch rule trả L-NONE. Median kích thước Car 4,12 × 1,74 × 1,50 m và Cyclist 1,89 × 0,70 × 1,76 m nằm trong khoảng README. Pedestrian có median dài 0,98 m (n=10), cùng 3 cờ E3, nên cần chú ý lỗi lẻ nhưng chưa đủ căn cứ quy kết cả lô. Chưa mở box ở vòng này; đây là số liệu P4 cục bộ, không thay batch report chính thức của P2.
- **Vòng 2 · lo4:** đọc audit plan. Phân tích cục bộ cho thấy Cyclist n=30 có median đáy −1,139 m, lệch +0,421 m so mốc; các median theo frame dao động từ −0,927 đến −2,410 m và median base−local-ground +0,213 m. Dấu hiệu thay đổi mạnh theo frame nên chưa kết luận hoặc đề xuất sửa hàng loạt. Chưa nhận audit log/ngân sách mở chung, handoff task lo4 hoặc batch report chính thức; chưa mở box.
- **Vòng 3 · lo3:** Pedestrian n=7 dưới ngưỡng 15 box của audit plan; median base−reference −0,270 m nhưng median base−local-ground +0,005 m, các frame biến thiên rõ. Đây là cảnh báo có khả năng sai dương, không phải bằng chứng L-Z. Chưa có lo3 final JSON/fix log hoặc task được bàn giao để kiểm tra sau sửa; chưa mở box.
- Tạo hàng chờ QC thử nghiệm cục bộ 60 mẫu theo seed `DangAnhTuyen` (lo1 13, lo2 8, lo3 8, lo4 10, lo5 10, lo6 11). Hàng chờ dùng hash pre-label hiện tại và để trống reviewer/kết quả; **không phải `ket-qua/qc.csv` chính thức** vì chưa có xác nhận phiên bản cuối mỗi lô.
- Ánh xạ 11 mẫu thử lo6 sang task/job/shape trong `local/p4/cvat/lo6_qc_review_queue_preliminary.csv`; mỗi dòng có liên kết mở job CVAT, frame và ID box, nhưng trạng thái vẫn `NOT REVIEWED`.
- Hoàn thiện phiếu ứng viên TK-2 tại `ket-qua/tickets/TK-2.md`, không trùng TK-3 của lo1. Hoàn thiện cấu trúc báo cáo/workbook nhưng không ghi kết quả kiểm tra chưa thực hiện.

## L-Z lo6: số liệu và giới hạn

P4 tính lại median đáy box so mốc cố định: Car −1,230 m (n=128, Δ +0,510 m), Cyclist −0,890 m (n=59, Δ +0,670 m), Pedestrian −0,852 m (n=5, Δ +0,608 m). So với local-ground, Car còn +0,518 m (117 box có ground estimate), Cyclist +0,555 m (56 box). Sáu median theo frame của Car đều cao hơn mốc; Cyclist có box ở năm frame và các median cũng cao hơn mốc. Hai box đại diện số liệu trong TK-2 là ứng viên review, chưa được mở trực quan bởi P4. Local-ground là ước lượng từ ring LiDAR 0–4 m nên có thể bị dốc, lề hoặc vật thể khác làm nhiễu. Không suy rộng Pedestrian n=5; không khẳng định nguyên nhân là model; không có bản cuối sau sửa để đánh giá residual.

## Exit ticket

1. **Phân biệt lỗi lô với lỗi box:** lỗi box E1–E8 là sai riêng lẻ; lỗi L-* cần cùng kiểu sai lặp lại trên class đủ mẫu, có độ lệch thống kê so với nhóm và được xác minh trực tiếp. Ví dụ lo6 có median `base−local-ground` +0,518 m trên 117 Car và +0,555 m trên 56 Cyclist; đây là bằng chứng số mạnh để ưu tiên review, chưa đủ để tự kết luận nếu chưa xem box và bản cuối.
2. **Bằng chứng giữ hay hoàn tác sửa:** so chỉ số trước/sau trên đúng JSON, kiểm tra batch report, sau đó review các box khác frame chưa dùng ở vòng sửa. Báo cáo P1 `report/team/03039_DangAnhTuyen.md` ghi phép thử XY lo1 tăng tổng điểm LiDAR trong 219 box từ 30.406 lên 45.760 (+50,5%). Đây là số liệu bàn giao P1, không phải sửa do P4 thực hiện; cần batch report sau sửa và review Vòng 3 để chốt phép sửa. P4 chưa áp dụng sửa nào lên lo6/lo4/lo3.
3. **Chỉ có 7 box đủ điều kiện QC:** kiểm hết 7 box, ghi `qc_shortfall` và giữ Hold theo hợp đồng QC (`labkit/qc_contract.py`). Lô này không được tính như đã đạt ngưỡng 8 mẫu; không tự điền OK hay bù bằng mẫu ngoài lô.

## Phương pháp kiểm chứng khi có AI hỗ trợ

AI chỉ hỗ trợ diễn giải số liệu nhãn và thiết kế kiểm tra. Các phép tính tọa độ, median, local-ground, hash, đối chiếu shape và đếm mẫu chạy cục bộ bằng code; ảnh camera, point cloud, calibration và dữ liệu VF không gửi cho mô hình. Kết luận gắn với nguồn, phiên bản, cỡ mẫu và giới hạn đo; cờ tự động không được xem là nhãn lỗi trước khi reviewer mở đúng box và ghi kết quả thực tế.

## Trạng thái còn chờ để khóa P4

P2 chưa đồng bộ sáu JSON cuối và hash, nên chưa thể rút mẫu QC chính thức theo đúng phiên bản. Không cần đợi `diagnosis.json`: sau khi P2 chốt bản cuối, P4 có thể rút mẫu, lấy xác nhận reviewer thật, cập nhật `qc.csv` và `decision.md`, rồi P1 dùng hai đầu ra đó để hoàn tất diagnosis. P3 cần đồng bộ audit/fix log chuẩn trước checkpoint audit/lock. Hàng chờ thử ở `local/p4/qc_review_queue_preliminary.csv` không phải kết quả QC. Phần nhận xét sau T7 chưa điền vì chưa có xác nhận cá nhân.
