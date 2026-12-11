# Báo cáo lỗi model · Nhóm DangAnhTuyen

## 1. Tóm tắt

Trong mẫu 50 m, script xác nhận `lo6` có sai độ cao hệ thống; `lo1` có lệch tâm XY; `lo3` nghi ngược hướng Cyclist và `lo4` nghi sai kích thước Car. `lo2` và `lo5` không được xem là lỗi cả lô khi chưa có bằng chứng trực tiếp. Các kết luận phải đối chiếu lại với ảnh camera và View bên trước khi sửa Release.

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | `batch_report.json`; 141 Car trong 50 m |
| lo1 | Cyclist | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | `batch_report.json`; 69 Cyclist trong 50 m |
| lo2 | Car/Cyclist | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | `batch_report.json`; giữ nguyên theo chẩn đoán P1 |
| lo3 | Cyclist | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | `batch_report.json`; 7/17 cặp có Δyaw > 135° |
| lo4 | Car | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Trung vị 3,54 × 1,49 × 1,27 m |
| lo5 | Tất cả | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa có cảnh báo batch đủ tin cậy |
| lo6 | Car/Cyclist | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Chưa tổng hợp CVAT | Đáy Car +0,518 m; Cyclist +0,555 m so với mặt đất |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | quy trình hoặc cảm biến | Lệch tâm hệ thống XY và 219 box nhận thêm 15.354 điểm LiDAR sau phép dịch mẫu |
| lo3 | model | 41,2% Cyclist so Car gần nhất có Δyaw > 135°; cần xác nhận camera |
| lo4 | model | Trung vị Car 3,54 × 1,49 × 1,27 m, thấp hơn Bảng 4.3 ở tất cả 3 chiều |
| lo6 | cảm biến hoặc quy trình | Trung vị đáy box lệch so với ground_z khoảng +0,52 đến +0,56 m |

## 4. So với Day 24

Day 24 có công sửa pre-label gần 93,5% tiết kiệm so với vẽ mới trong frame s01f02. Lỗi model ở Day 25 có dạng khác: lỗi quy trình/cảm biến có thể lặp cả batch (`L-XY`, `L-Z`, `L-SIZE`), trong khi Day 24 chủ yếu đo công sửa từng box và sai lẻ. Lỗi ngược hướng ở lo3 là cảnh báo cần xác nhận đầu–đuôi trên camera, không được suy ra chỉ từ yaw.

## 5. Chưa xem

Chưa xem đủ 2 box xác nhận camera cho lo3 và chưa xem View Side/Top đủ số cho lo4, lo5, lo6. Chưa có T1 CVAT final nên chưa so sánh đầy đủ pre-label → bản sửa → Day24 v1.
