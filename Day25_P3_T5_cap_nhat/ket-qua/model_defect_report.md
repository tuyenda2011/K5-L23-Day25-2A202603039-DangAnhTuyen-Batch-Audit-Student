# Báo cáo lỗi model · Nhóm DangAnhTuyen

## 1. Tóm tắt

Bản tổng hợp từ dữ liệu trước sửa và bàn giao P2 tại `d800d3b` (nhánh `origin/duc/day25-p2-batch`); không phải phán quyết QC cuối. Trong 1.060 cuboid ở bán kính ngang 50 m, 456 cuboid có 516 cờ script (43,0%); không coi cờ là lỗi đã xác nhận. P1 báo lỗi L-XY lo1 và L-Z lo6; P2 đã tạo hai JSON sửa. Lo4 có dấu hiệu L-SIZE, bản scale thử chưa được chọn. Lo3: P3 xem 3 Cyclist, 0/3 sai hướng; không xoay hàng loạt.

## 2. Lỗi theo class × khoảng cách × batch

Đếm cuboid duy nhất có cờ trước sửa, không đếm trùng nhiều mã. Bảng dưới đây sử dụng kết quả `local/p3_flag_ranges.md` do P3 chạy trên flags.csv và prelabel gốc của đủ sáu lô. Đây là cờ nghi vấn, không phải lỗi đã xác nhận.

| Batch | Class | <15 m | 15–<30 m | 30–50 m | Tổng box có cờ | Nguồn |
|---|---|---:|---:|---:|---:|---|
| lo1 | Car | 10 | 22 | 24 | 56 | flags.csv + prelabel gốc |
| lo1 | Cyclist | 7 | 23 | 8 | 38 | flags.csv + prelabel gốc |
| lo1 | Pedestrian | 0 | 2 | 4 | 6 | flags.csv + prelabel gốc |
| lo2 | Bus | 0 | 0 | 1 | 1 | flags.csv + prelabel gốc |
| lo2 | Car | 1 | 3 | 4 | 8 | flags.csv + prelabel gốc |
| lo2 | Cyclist | 0 | 5 | 4 | 9 | flags.csv + prelabel gốc |
| lo2 | Pedestrian | 1 | 0 | 1 | 2 | flags.csv + prelabel gốc |
| lo2 | Truck | 0 | 1 | 0 | 1 | flags.csv + prelabel gốc |
| lo3 | Car | 4 | 6 | 23 | 33 | flags.csv + prelabel gốc |
| lo3 | Cyclist | 4 | 5 | 6 | 15 | flags.csv + prelabel gốc |
| lo3 | Pedestrian | 0 | 1 | 2 | 3 | flags.csv + prelabel gốc |
| lo4 | Car | 17 | 24 | 24 | 65 | flags.csv + prelabel gốc |
| lo4 | Cyclist | 3 | 10 | 1 | 14 | flags.csv + prelabel gốc |
| lo4 | Pedestrian | 0 | 0 | 2 | 2 | flags.csv + prelabel gốc |
| lo5 | Car | 8 | 17 | 16 | 41 | flags.csv + prelabel gốc |
| lo5 | Cyclist | 3 | 9 | 6 | 18 | flags.csv + prelabel gốc |
| lo5 | Pedestrian | 2 | 3 | 2 | 7 | flags.csv + prelabel gốc |
| lo6 | Car | 29 | 32 | 32 | 93 | flags.csv + prelabel gốc |
| lo6 | Cyclist | 9 | 25 | 6 | 40 | flags.csv + prelabel gốc |
| lo6 | Pedestrian | 0 | 2 | 2 | 4 | flags.csv + prelabel gốc |

| Khoảng cách | Số box có cờ | Tỷ trọng trong 456 box có cờ |
|---|---:|---:|
| <15 m | 98 | 21,5% |
| 15–<30 m | 190 | 41,7% |
| 30–50 m | 168 | 36,8% |

Theo class: Car 296; Cyclist 134; Pedestrian 24; Bus 1; Truck 1. Lo6 có 137 box có cờ, cao nhất về số lượng. Chưa có mẫu số theo class/khoảng cách nên không suy ra tỷ lệ lỗi theo các nhóm này.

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
| lo1 | L-XY; quy trình chuyển hệ/cảm biến hoặc model, chưa chốt gốc | P1/TK-3 báo lệch đồng nhất. P2 dịch 220 box dx=-0,35, dy=+0,35 m; điểm trong cùng 219 ID tăng 30.406→45.760. Script sau sửa vẫn cảnh báo L-XY Car (norm 0,273 m), L-Z/L-SIZE; P3 xác minh pp_id 91 và 49: cả hai vẫn lệch (0/2 đạt). P3 báo đã chỉnh sửa bổ sung trên CVAT; Task 60/Job 56 hiện có 64 shapes, trong khi bản fixed có 220 box. Chưa rõ nguyên nhân thiếu 156 box; không dùng snapshot 64 box thay bản fixed. Chưa chốt giữ/hoàn tác phép dịch hàng loạt. |
| lo2 | Chưa xác nhận lỗi cả lô | P1 báo giữ gốc; P2 vẫn cảnh báo L-XY Car (norm 0,555 m) và L-SIZE, có thể do bề mặt nhìn thấy; P3 vòng 3 xem s01f05:p4 (lệch góc, chưa đo góc; E3 chưa xác nhận riêng) và s02f22:p9 (đáy không chạm đất, phù hợp E2; chưa đo độ lệch). Hai mẫu không đạt; chưa có căn cứ sửa hàng loạt. |
| lo3 | L-YAW là nghi vấn chưa xác nhận | 7/17 cặp lệch >135°; P3 mở pp_id 787,957,418, cả 3 đúng yaw. Bác bỏ việc xoay hàng loạt dựa vào mẫu này, không khẳng định toàn lô sạch. pp_id 957 có E2 chưa xác minh. |
| lo4 | Nghi L-SIZE model/quy trình; L-Z Cyclist cần đối chiếu | 0/135 Car trong dải; trung vị 3,540×1,486×1,274 m; thử scale 1,16 giữ đáy đạt 71/135, chưa chốt. Cyclist base−ground trung vị +0,213 m; chờ quan sát. |
| lo5 | Chưa xác nhận lỗi hệ thống | P2 sàng lọc L-SIZE, Car 85/123 đạt Bảng 4.3; không coi ngưỡng <80% là đủ để sửa. |
| lo6 | L-Z; nguyên nhân gốc chưa chốt | P1 báo lệch cao, P2 hạ 192 box 0,45 m: Car +0,518→+0,068 m; Cyclist +0,555→+0,105 m; E2 135→73. Vẫn có cảnh báo L-SIZE/L-XY. P2 cần xác minh trực quan sau sửa. |

Ngưỡng L-SIZE 80% của P2 gắn cờ cả sáu lô; cần đối chiếu peer và biên box thật. Không đồng nhất batch flag với verdict.

## 4. So với Day 24

T1 frame s01f02: 28 box trước sửa, 22 sau sửa; chi phí 10,2/22 đơn vị, tiết kiệm 53,6% theo công quy ước. checks.py gắn 14 cờ trên 11 box; p3 thay đổi hình học mà không có cờ. So với snapshot v1 đang dùng, chi phí 1,5 trước và 9,4 sau sửa; chưa đủ để suy ra chất lượng tăng/giảm. Day 24 tập trung lỗi từng box, Day 25 còn xét sai lệch hệ thống có thể lặp cùng chiều. Cả hai cần kiểm tra trực quan.

## 5. Chưa xem / ngân sách

P3 đã ghi 3 dòng đọc script lo4 (opened=N) và 7 lượt mở: lo3 3, lo1 2, lo2 2. Lo3 chỉ xác minh yaw, 0/3 sai yaw; lo1 0/2 đạt sau dịch XY; lo2 0/2 đạt (lệch góc và đáy không chạm đất). Không suy rộng kết quả mẫu sang cả lô.

Chưa có nhật ký đầy đủ của các thành viên khác để xác nhận tổng nhóm <=40 lượt. Chưa xác minh trực quan lo6 và chưa chốt phép scale lo4 từ bàn giao hiện có; QC cuối và quyết định giữ/hoàn tác cần nhóm xác nhận. Không sử dụng snapshot lo1 64 box làm bản cuối. Bảng khoảng cách đã đủ sáu lô; không có bảng lỗi trực quan theo khoảng cách.
