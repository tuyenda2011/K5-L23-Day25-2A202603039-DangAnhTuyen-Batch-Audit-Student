# Kế hoạch kiểm định · Nhóm DangAnhTuyen

> Dựa trên `python check_setup.py --data data --counts` (chưa xem tọa độ hay mở box 6 lô):
> - `lo1`: 6 frame — Car 142, Cyclist 69, Pedestrian 9 (tổng 220)
> - `lo2`: 6 frame — Car 82, Cyclist 34, Pedestrian 14, Truck 11, Bus 4 (tổng 145)
> - `lo3`: 6 frame — Car 138, Cyclist 38, Pedestrian 7 (tổng 183)
> - `lo4`: 6 frame — Car 135, Cyclist 30, Pedestrian 5 (tổng 170)
> - `lo5`: 6 frame — Car 123, Cyclist 49, Pedestrian 10 (tổng 182)
> - `lo6`: 6 frame — Car 128, Cyclist 59, Pedestrian 5 (tổng 192)
>
> Nhận xét cỡ mẫu: `Car` (82–142 box/lô) và `Cyclist` (30–69 box/lô) đủ lớn để đo lỗi hàng loạt; `Pedestrian` (5–14), `Truck` (11), `Bus` (4) cỡ mẫu nhỏ nên không vội kết luận lỗi cả lô chỉ từ vài box.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` · Sai độ cao):** Có ít nhất một lô trên class `Car` (82–142 box/lô) bị dịch độ cao hệ thống (toàn bộ box bay cao hoặc chìm xuống dưới mặt đường) do sai trục z hoặc offset độ cao. **Bác bỏ nếu** ở cả 6 lô, trung vị độ lệch đáy box `(z − h/2) − ground_z` trên `Car` đều nằm trong `[-0,25; +0,25]` m và trung vị `z − h/2` lệch `< 0,25` m so với mức tham chiếu `-1,74` m (và so với các lô còn lại).
- **H2 (`L-SIZE` · Sai kích thước):** Có ít nhất một lô trên class `Car` bị co giãn kích thước cả lô (sai hệ số scale khi tạo pre-label) khiến kích thước vượt Bảng 4.3 (`Car`: dài 3,8–5,3 m, rộng 1,7–2,1 m, cao 1,4–2,1 m). **Bác bỏ nếu** ở cả 6 lô, tỉ lệ `Car` nằm trong Bảng 4.3 đều `≥ 80%` và trung vị dài × rộng × cao của `Car` đều lệch `< 10%` so với chuẩn điển hình `4,42 × 1,80 × 1,55` m (và so với trung vị các lô còn lại).
- **H3 (`L-XY` · Lệch vị trí trên mặt bằng):** Có ít nhất một lô trên class `Car` bị dịch ngang hệ thống trên mặt phẳng XY so với cụm điểm LiDAR thực tế của vật. **Bác bỏ nếu** ở cả 6 lô, vector trung vị `(dx, dy)` giữa tâm box và tâm cụm điểm LiDAR bên trong box (`ctx.points_in`) của `Car` đều có độ lớn `√(dx² + dy²) ≤ 0,25` m và không lệch đồng nhất về một hướng so với các lô còn lại.
- **H4 (`L-YAW` · Ngược hướng):** Có ít nhất một lô bị ngược hướng hàng loạt (đặc biệt trên `Cyclist` có 30–69 box/lô hoặc `Car`) do lệch yaw ~180° (π rad). **Bác bỏ nếu** ở cả 6 lô, tỉ lệ `Cyclist` có góc lệch `|Δyaw| > 135°` so với `Car` gần nhất trong 8 m đều `< 40%` và khi mở xác nhận trên ảnh camera (≥ 2 box/lô nghi ngờ) không thấy hướng đầu xe/người đi xe đạp bị đảo ngược có hệ thống.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box (`z − h/2`) và độ lệch với mặt đất quanh box (`ctx.ground_z`) | Car, Cyclist, Pedestrian, Truck, Bus | Đáy tham chiếu README (Car −1,74 m, Cyclist −1,56 m, …), `ctx.ground_z`, và các lô khác | `|median((z − h/2) − ground_z)| > 0,25` m hoặc lệch `> 0,25` m so với trung vị các lô khác (class ≥ 15 box) |
| Trung vị dài, rộng, cao và tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist, Pedestrian, Truck, Bus | Bảng 4.3, Car điển hình `4,42 × 1,80 × 1,55` m, và các lô khác | Tỉ lệ trong Bảng 4.3 `< 80%` hoặc trung vị một chiều lệch `> 10%` so với các lô khác (class ≥ 15 box) |
| Trung vị độ lệch tâm ngang `(dx, dy)` giữa tâm box và tâm điểm LiDAR trong box (`ctx.points_in`) | Car, Cyclist | `0` m và các lô khác | `√(median_dx² + median_dy²) > 0,25` m trên class ≥ 15 box |
| Tỉ lệ `Cyclist` ngược hướng (`|Δyaw| > 135°`) so với `Car` gần nhất trong 8 m (`ctx.neighbors`) | Cyclist | Các lô khác + xác nhận bằng ảnh camera (≥ 2 box) | Tỉ lệ ngược hướng `≥ 40%` (với ≥ 10 cặp có `Car` trong 8 m) |
| Tỉ lệ box bị cảnh báo theo từng mã lỗi `E1–E8` | Tất cả class trong từng lô | Mặt bằng chung các lô khác | Tỉ lệ một mã `E` cao vượt trội `≥ 25%` và cao gấp ≥ 2 lần trung vị các lô còn lại |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box:
- T1 thực hiện trên 1 frame Day 24 nên không tiêu tốn lượt của 6 lô hôm nay (`T1 đã mở = 0`).
- **Vòng 2 (xác nhận lỗi):** với lô bị script cảnh báo, chọn **3 box** thuộc class bị cảnh báo (ưu tiên 2 box có độ lệch/cảnh báo nặng nhất + 1 box gần trung vị ở bán kính ≤ 35 m để dễ quan sát trên LiDAR và ảnh camera). Với lô script không cảnh báo, rút ngẫu nhiên **2 box** (dùng `random.seed("DangAnhTuyen")`, ưu tiên 1 `Car` + 1 `Cyclist`) để tránh bỏ sót lỗi mà script không bắt được.
- **Vòng 3 (xác minh sau sửa):** mở **2 box khác** (chưa mở ở Vòng 2, ưu tiên khác frame, dùng `random.seed("DangAnhTuyen")`) trên bản đã sửa để kiểm tra phép biến đổi không làm hỏng các box khác.
- **Dự phòng (10 lượt):** dùng để mở thêm tối đa 1–2 box cho các lô có kết quả mơ hồ (ví dụ kiểm tra `L-YAW` trên ảnh camera hoặc lô có nhiều class như `lo2`), luôn đảm bảo tổng `opened=Y` toàn nhóm **≤ 40**.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa **3 box**, kiểm tra cả góc nhìn bên (side view) và ảnh camera để xác nhận trước khi sửa cả lô. Nếu **≥ 2/3 box** cho thấy cùng một lỗi hệ thống cùng chiều và cùng biên độ thì **dừng mở**, chuyển sang chạy `scripts/fix_lot.py`. Nếu 3 box không đồng nhất (chỉ là lỗi lẻ hoặc cảnh báo nhầm của script) thì dừng, không sửa hàng loạt.
- **Coi batch không có lỗi hàng loạt khi:** script không có cảnh báo vượt ngưỡng trên class đủ mẫu (`≥ 15` box) so với các lô còn lại **và** kiểm tra ngẫu nhiên **2 box** (có xem góc nhìn bên + camera) không phát hiện lỗi lặp hệ thống (vẫn ghi nhận nếu có lỗi lẻ để đưa vào phiếu lỗi).
- **Kết luận là lỗi hàng loạt (`L-*`) khi:** hội tụ đủ 2 điều kiện: (1) chỉ số thống kê trong `batch_report.json` lệch vượt ngưỡng trên một class đủ mẫu (`≥ 15` box) và lệch rõ rệt so với các lô khác của cùng model, **và** (2) kiểm chứng trực tiếp trên CVAT (góc nhìn bên/camera) xác nhận **≥ 2/3 box** mở xem đều mắc cùng kiểu lỗi với biên độ tương đồng. Nếu bằng chứng chỉ nằm trên class quá ít box (`< 15` box) hoặc mâu thuẫn giữa script và CVAT thì chọn **Hold**, không sửa mù.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
