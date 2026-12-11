# TK-3 · Lệch tâm ngang hàng loạt (L-XY) trên toàn bộ lô lo1

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ 219 box trong bán kính 50 m (tổng 220 box) của `lo1` bị dịch ngang hệ thống khoảng `(+0,35; −0,35)` m so với cụm điểm LiDAR thực tế (`Car` lệch trung vị `dx = +0,263 m`, `Cyclist` lệch `(dx = +0,213 m, dy = −0,240 m)`).
- **Bằng chứng:** `batch_report.json` cảnh báo lệch tâm ngang trên `lo1`; tổng điểm LiDAR trong cùng 219 box tăng từ **30.406** lên **45.760 (+50,5%)** sau dịch `--dx -0.35 --dy 0.35` (`Car`: 25.385 → 35.591; `Cyclist`: 5.189 → 8.895). Báo cáo P1 mô tả kiểm tra CVAT ban đầu, nhưng audit_log.csv hiện chưa có dòng P1 để đối chiếu. Hai lượt P3 sau sửa ghi nhận box vẫn lệch, nên tăng điểm chưa chứng minh bản sửa đã đạt.
- **Ví dụ:** `s01f29:p11` (`pp_id=518`, Car, khoảng cách 9,4 m), `s01f29:p2` (`pp_id=122`, Car, 12,4 m), `s01f59:p26` (`pp_id=632`, Car, 9,5 m).
- **Tác động:** Ảnh hưởng **220 box** trên tất cả các class (`142 Car`, `69 Cyclist`, `9 Pedestrian`). Nếu Release bản gốc chưa sửa, gần như toàn bộ box sẽ lệch tâm > 0,3 m (`E7`), gây tốn công sửa lại toàn lô và làm sai lệch dữ liệu huấn luyện.
- **Đề nghị:** Đội model/pipeline kiểm tra lại bước hiệu chỉnh ngoại tham số (extrinsic calibration) hoặc phép chuyển hệ tọa độ XY khi xuất pre-label cho `lo1` để tránh offset cố định trên mặt bằng.
- **Đã làm:** P2 đã dịch 220 box bằng `--dx -0.35 --dy 0.35`; tổng điểm trong cùng 219 box tăng lên 45.760 (+50,5%). P3 ghi hai box `s03f21:p7` (pp_id 91) và `s03f49:p1` (pp_id 49) vẫn lệch sau sửa. Chưa đủ căn cứ kết luận chỉ còn lỗi lẻ hoặc đóng ticket.

## Đối chiếu bàn giao hiện tại

- Audit log hiện chưa có dòng reviewer=P1 để đối chiếu tuyên bố kiểm tra ban đầu; bằng chứng ban đầu ở trên được quy về báo cáo P1, chưa tính vào opened từ log.
- P3 báo chỉnh bổ sung nhưng snapshot lo1_verified.csv chỉ có 64 cuboid so với 220 của bản fixed; chưa xác nhận nguyên nhân chênh lệch hoặc bản cuối đầy đủ.
- Giữ ticket mở và Hold trong chẩn đoán làm việc. P2/P3 cần xác nhận bản cuối; nếu đổi phiên bản, chạy lại report và rút lại QC theo hash mới. Không dùng snapshot thiếu box thay bản fixed khi chưa đối chiếu.
