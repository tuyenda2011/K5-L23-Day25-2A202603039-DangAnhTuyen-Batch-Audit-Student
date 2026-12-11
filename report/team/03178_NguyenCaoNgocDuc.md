# Báo cáo cá nhân Day 25

- Họ và tên Nguyễn Cao Ngọc Đức
- MSSV 03178
- Mã vai P2
- Nhóm DangAnhTuyen, lớp K5-L23

## Phần việc

- Chuẩn bị dữ liệu và pre-label CVAT cho 6 lô, chạy script sàng lọc trước và sau sửa.
- Rà các chỉ số lo3 và lo4. lo3 có tín hiệu yaw 7/17 cặp. lo4 có 0/135 Car trong dải kích thước, bản thử tăng lên 71/135.
- Tạo bản sửa lo1 và lo6 từ các phép đã có bằng chứng của P1. Sau sửa, rút trước danh sách 60 hộp để chuẩn bị QC. Số lượt mở do reviewer ghi sau khi xem.
- Số đo, tham số sửa và các ca chờ xem nằm trong [ghi chú script](../../ket-qua/script_note.md).

## Exit ticket

1. Lỗi cả lô là sai lệch lặp lại trên nhiều hộp theo cùng kiểu. Ví dụ `L-Z` ở lo6. Trung vị đáy trừ nền của 128 Car là +0,518 m và của 59 Cyclist là +0,555 m trước sửa. Dùng point cloud và cùng cách ước lượng nền để đo lại.
2. Sau khi hạ lo6 0,45 m, hai trung vị lần lượt còn +0,068 m và +0,105 m. Để quyết định giữ bản sửa, xem Side và ảnh camera của ít nhất 2 hộp khác với mẫu trước sửa. Hoàn tác nếu phép dịch làm hỏng các hộp vốn đúng hoặc số đo xấu đi.
3. Nếu chỉ còn 7 hộp đủ điều kiện, xem cả 7 và chọn `Hold`. Ghi lý do trong `qc_shortfall` của lô ở `ket-qua/diagnosis.json` và bù mẫu từ lô khác để đủ tổng QC.
