# Báo cáo lỗi model · Nhóm DangAnhTuyen

## 1. Tóm tắt

Bản tổng hợp từ dữ liệu trước sửa và bàn giao P2 tại `d800d3b` (nhánh `origin/duc/day25-p2-batch`); không phải phán quyết QC cuối. Trong 1.060 cuboid ở bán kính ngang 50 m, 456 cuboid có 516 cờ script (43,0%); không coi cờ là lỗi đã xác nhận. P1 báo lỗi L-XY lo1 và L-Z lo6; P2 đã tạo hai JSON sửa. Lo4 có dấu hiệu L-SIZE, bản scale thử chưa được chọn. Lo3: P3 xem 3 Cyclist, 0/3 sai hướng; không xoay hàng loạt.

## 2. Lỗi theo class × khoảng cách × batch

Đếm **cuboid duy nhất bị gắn cờ** trước sửa, không đếm trùng nếu nhiều mã. Với lo1/lo6, phân khoảng cách từ JSON đã sửa bằng cách đảo phép dịch P2 (lo1 +0,35 m X, −0,35 m Y; lo6 không đổi XY); đối chiếu đủ 219/192 box trong 50 m. Các lô còn lại không có pre-label gốc trong ZIP, nên chưa chia được theo khoảng cách (—); tổng số cờ theo class vẫn tính được. Chưa có bảng lỗi trực quan theo khoảng cách.

| Batch | Class | <15 m | 15–<30 m | 30–50 m | Tổng box có cờ | Nguồn |
|---|---|---:|---:|---:|---:|---|
| lo1 | Car | 10 | 22 | 24 | 56 | flags.csv |
| lo1 | Cyclist | 7 | 23 | 8 | 38 | flags.csv |
| lo1 | Pedestrian | 0 | 2 | 4 | 6 | flags.csv |
| lo2 | Bus | — | — | — | 1 | flags.csv |
| lo2 | Car | — | — | — | 8 | flags.csv |
| lo2 | Cyclist | — | — | — | 9 | flags.csv |
| lo2 | Pedestrian | — | — | — | 2 | flags.csv |
| lo2 | Truck | — | — | — | 1 | flags.csv |
| lo3 | Car | — | — | — | 33 | flags.csv |
| lo3 | Cyclist | — | — | — | 15 | flags.csv |
| lo3 | Pedestrian | — | — | — | 3 | flags.csv |
| lo4 | Car | — | — | — | 65 | flags.csv |
| lo4 | Cyclist | — | — | — | 14 | flags.csv |
| lo4 | Pedestrian | — | — | — | 2 | flags.csv |
| lo5 | Car | — | — | — | 41 | flags.csv |
| lo5 | Cyclist | — | — | — | 18 | flags.csv |
| lo5 | Pedestrian | — | — | — | 7 | flags.csv |
| lo6 | Car | 29 | 32 | 32 | 93 | flags.csv |
| lo6 | Cyclist | 9 | 25 | 6 | 40 | flags.csv |
| lo6 | Pedestrian | 0 | 2 | 2 | 4 | flags.csv |

| Lô | Box trong 50 m (trước) | Box có cờ | E2 | E3 | E6 |
|---|---:|---:|---:|---:|---:|
| lo1 | 219 | 100 | 90 | 2 | 18 |
| lo2 | 114 | 21 | 15 | 10 | 1 |
| lo3 | 183 | 51 | 47 | 2 | 4 |
| lo4 | 170 | 81 | 52 | 49 | 9 |
| lo5 | 182 | 66 | 61 | 3 | 10 |
| lo6 | 192 | 137 | 135 | 0 | 8 |


## 3. Nguyên nhân gốc và phép sửa

| Lô | Chẩn đoán / nguyên nhân giả thuyết | Bằng chứng và quyết định làm việc |
|---|---|---|
| lo1 | L-XY; quy trình chuyển hệ/cảm biến hoặc model, chưa chốt gốc | P1/TK-3 báo lệch đồng nhất. P2 dịch 220 box dx=-0,35, dy=+0,35 m; điểm trong cùng 219 ID tăng 30.406→45.760. Script sau sửa vẫn cảnh báo L-XY Car (norm 0,273 m), L-Z/L-SIZE; cần P3 xác minh 2 box khác. |
| lo2 | Chưa xác nhận lỗi cả lô | P1 báo giữ gốc; P2 vẫn cảnh báo L-XY Car (norm 0,555 m) và L-SIZE, có thể do bề mặt nhìn thấy; không sửa khi chưa có xác nhận. |
| lo3 | L-YAW là nghi vấn chưa xác nhận | 7/17 cặp lệch >135°; P3 mở pp_id 787,957,418, cả 3 đúng yaw. Bác bỏ việc xoay hàng loạt dựa vào mẫu này, không khẳng định toàn lô sạch. pp_id 957 có E2 chưa xác minh. |
| lo4 | Nghi L-SIZE model/quy trình; L-Z Cyclist cần đối chiếu | 0/135 Car trong dải; trung vị 3,540×1,486×1,274 m; thử scale 1,16 giữ đáy đạt 71/135, chưa chốt. Cyclist base−ground trung vị +0,213 m; chờ quan sát. |
| lo5 | Chưa xác nhận lỗi hệ thống | P2 sàng lọc L-SIZE, Car 85/123 đạt Bảng 4.3; không coi ngưỡng <80% là đủ để sửa. |
| lo6 | L-Z; nguyên nhân gốc chưa chốt | P1 báo lệch cao, P2 hạ 192 box 0,45 m: Car +0,518→+0,068 m; Cyclist +0,555→+0,105 m; E2 135→73. Vẫn có cảnh báo L-SIZE/L-XY. P2 cần xác minh trực quan sau sửa. |

Ngưỡng L-SIZE 80% của P2 gắn cờ cả sáu lô; cần đối chiếu peer và biên box thật. Không đồng nhất batch flag với verdict.

## 4. So với Day 24

T1 frame s01f02: 28 box trước sửa, 22 sau sửa; chi phí 10,2/22 đơn vị, tiết kiệm 53,6% theo công quy ước. checks.py gắn 14 cờ trên 11 box; p3 thay đổi hình học mà không có cờ. So với snapshot v1 đang dùng, chi phí 1,5 trước và 9,4 sau sửa; chưa đủ để suy ra chất lượng tăng/giảm. Day 24 tập trung lỗi từng box, Day 25 còn xét sai lệch hệ thống có thể lặp cùng chiều. Cả hai cần kiểm tra trực quan.

## 5. Chưa xem / ngân sách

Nhật ký cập nhật có 3 lượt P3 mở ở lo3 và 3 dòng đọc script lo4 (opened=N). P1 báo đã xem lo1/lo2/lo6 nhưng thiếu nhật ký mở chính xác từng lượt/vòng; chưa cộng thêm vào ngân sách. Còn cần xác minh lo1/lo2 của P3, lo6 của P2, lo4/lo5 theo phân công và log toàn nhóm; QC chính thức chưa có. Không khẳng định tổng lượt nhóm bằng 3. Cần dữ liệu nhãn gốc lo2–lo5 để chia đủ khoảng cách và review thật để xác định lỗi/mức.
