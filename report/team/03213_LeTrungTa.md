# Báo cáo cá nhân · Day 25

- **Họ và tên:** Lê Trung Tá
- **MSSV:** 03213
- **Mã vai:** P3
- **Nhóm:** DangAnhTuyen (Lớp K5-L23)

## 1. Phần việc đã thực hiện

- Giữ phạm vi CVAT của `lo5` và chuẩn bị chặng T1 bằng `local/t1_pp.json`, `local/t1_pre.csv`, `local/day24_v1.csv`.
- Điền T1 số liệu so sánh pre-label với Day 24 v1 trên frame `s01f02`: 23 box giữ, 5 box xóa, công sửa 1,5 đơn vị so với công vẽ mới 23 đơn vị, tiết kiệm 93,5%.
- Tạo mẫu nhật ký `audit_log.csv` và `fix_log.csv`, cùng báo cáo lỗi model và phiếu `TK-1.md`.
- Phân tích `lo3` ở bán kính 50 m: 7/17 cặp Cyclist–Car gần nhất có Δyaw >135° (41,2%), tạo cảnh báo `L-YAW` mở chờ xác nhận camera.

## 2. Phiếu tự ghi chép & đối chiếu

- **T1:** Pre-label trên frame `s01f02` có 28 box; so với Day24 v1 còn 23 box trùng, 5 box cần xóa và 0 box cần thêm/sửa trong phép ghép hiện tại.
- **Lô lo5:** Chưa phát hiện cảnh báo batch đủ tin cậy để sửa cả lô; Pedestrian có trung vị dài 0,982 m nhưng cỡ mẫu 10 box nên chưa kết luận `L-SIZE`.
- **Lô lo3:** Chỉ dùng số yaw, chưa sửa mù; cần tối thiểu 2 box xác nhận camera vì YAW của Cyclist có thể do quy đổi đầu–đuôi.
- **Lô lo4:** Trung vị Car là 3,54 × 1,49 × 1,27 m, đều nhỏ hơn Bảng 4.3; nghi `L-SIZE`, nhưng cần xem CVAT trước khi sửa.

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?**
   Lỗi một box là trường hợp lẻ cần thao tác riêng; lỗi cả lô `L-*` lặp cùng kiểu và chiều trên nhiều box cùng class. Ví dụ `lo3` có 7/17 Cyclist–Car cặp gần (41,2%) lệch yaw >135°; đây là tín hiệu batch nhưng chưa đủ xác nhận camera để kết luận sửa hàng loạt.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hoặc hoàn tác?**
   Phải ghi chỉ số trước/sau và mở lại ít nhất 2 box khác trong CVAT. Với `lo1`, tổng điểm LiDAR trong box tăng từ 30.406 lên 45.760 (+50,5%) sau dịch XY; nếu hai box xác minh khác vẫn ôm điểm và không phát sinh sai mới thì giữ, nếu index xấu đi hoặc box lệch ngược thì hoàn tác.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì?**
   Chọn **Hold**, xem hết 7 box, ghi `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"` vào `ket-qua/diagnosis.json`.
