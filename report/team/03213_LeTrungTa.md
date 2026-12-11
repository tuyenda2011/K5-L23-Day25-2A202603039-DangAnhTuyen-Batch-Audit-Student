# Báo cáo cá nhân · Day 25

- **Họ và tên:** Lê Trung Tá
- **MSSV:** 03213
- **Mã vai:** P3
- **Nhóm:** DangAnhTuyen (K5-L23)

## 1. Phần việc

- Phụ trách lo5 và T1: frame s01f02, 28 cuboid pre-label, 22 sau sửa, công 10,2/22 đơn vị (tiết kiệm 53,6%). checks.py báo 14 cờ/11 box.
- Vòng 1: đọc số liệu lo4, 0/135 Car trong dải kích thước, trung vị 3,540×1,486×1,274 m; chưa mở CVAT ở vòng này.
- Vòng 2: kiểm tra lo3, pp_id 787,957,418, 0/3 lỗi yaw, giữ nguyên. E2 của 957 chưa xác minh.
- Tổng hợp audit log và phép sửa lo1, lo6 do P2 bàn giao; đã xác minh lo1: 0/2 đạt; lo2: p4 lệch góc, p9 đáy không chạm đất. Tổng 7 lượt mở P3.
- T5: tổng hợp 516 cờ trên 456 box/1.060 box, phân biệt cờ script với lỗi thật; cập nhật TK-1; hoàn thành bảng class × khoảng cách × batch (98/190/168 box có cờ).

## 2. Phiếu tự ghi chép

| Phần | Kết luận | Dấu hiệu | Cần làm |
|---|---|---|---|
| T1 | Pre-label giảm công quy ước 53,6% | 28→22 box, chi phí 10,2 | Xác nhận snapshot v1 và nhận xét trực quan |
| Vòng 1 lo4 | Nghi L-SIZE | 0/135 Car đạt dải | Xác minh scale thử, không sửa mù |
| Vòng 2 lo3 | Chưa xác nhận L-YAW | 0/3 mẫu sai yaw | Giữ nguyên; E2 cần xem riêng |
| Vòng 3 lo1/lo2 | 0/2 đạt ở mỗi lô | lo1 pp_id 91,49 vẫn lệch; lo2 p4 lệch góc, p9 đáy không chạm đất | Chờ nhóm chốt phép sửa; không dùng snapshot lo1 64/220 box |
| Cảnh báo script nghi nhầm | L-YAW lo3 | 7/17 cặp lệch >135° nhưng 3 mẫu mở đúng hướng | Không suy hướng thật từ xe gần |
| Box cần chỉnh dù chưa bị cờ | T1 p3 | Chiều dài 4,3689→4,6757 m | Xác nhận nguyên nhân trực quan |

Điều đổi sau kiểm tra: từ nghi L-YAW sang không thực hiện xoay hàng loạt lo3. Chưa có bằng chứng về nội dung Coach công bố ở T7.

## 3. Exit ticket

1. Lỗi cả lô lặp cùng kiểu/chiều trên nhiều box, khác lỗi lẻ. Ví dụ L-Z lo6: trước sửa median đáy trừ nền Car +0,518 m, Cyclist +0,555 m; đo lại trên cùng dữ liệu.
2. Giữ phép sửa khi số đo tốt hơn và ít nhất 2 box khác sau sửa được xác minh không lỗi mới. Lo1: 30.406→45.760 điểm trong cùng 219 ID sau dịch XY, nhưng script vẫn cảnh báo L-XY Car; P3 đã kiểm tra 2 box sau sửa, cả hai vẫn lệch; chưa chấp nhận phép sửa chỉ dựa vào số điểm tăng. Hoàn tác nếu làm lệch box vốn đúng.
3. Nếu chỉ có 7 box đủ QC thì xem hết, chọn Hold, ghi qc_shortfall trong ket-qua/diagnosis.json và lấy bù từ lô khác để đủ tổng 60.
