# TK-3 · Lệch tâm ngang hàng loạt (L-XY) trên toàn bộ lô lo1

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ 219 box trong bán kính 50 m (tổng 220 box) của `lo1` bị dịch ngang hệ thống khoảng `(+0,35; −0,35)` m so với cụm điểm LiDAR thực tế (`Car` lệch trung vị `dx = +0,263 m`, `Cyclist` lệch `(dx = +0,213 m, dy = −0,240 m)`).
- **Bằng chứng:** `batch_report.json` cảnh báo lệch tâm ngang trên `lo1`; đo tổng điểm LiDAR nằm bên trong 219 box tăng từ **30.406 điểm** (bản gốc) lên **45.760 điểm (+50,5%)** sau khi dịch `(--dx -0.35 --dy 0.35)` (`Car`: 25.385 → 35.591 điểm; `Cyclist`: 5.189 → 8.895 điểm). Kiểm tra trực quan trên CVAT (`audit_log.csv`, `reviewer=P1`) ở góc nhìn từ trên xuống xác nhận các box `Car` bị lệch đồng nhất khỏi cụm điểm LiDAR.
- **Ví dụ:** `s01f29:p11` (`pp_id=518`, Car, khoảng cách 9,4 m), `s01f29:p2` (`pp_id=122`, Car, 12,4 m), `s01f59:p26` (`pp_id=632`, Car, 9,5 m).
- **Tác động:** Ảnh hưởng **220 box** trên tất cả các class (`142 Car`, `69 Cyclist`, `9 Pedestrian`). Nếu Release bản gốc chưa sửa, gần như toàn bộ box sẽ lệch tâm > 0,3 m (`E7`), gây tốn công sửa lại toàn lô và làm sai lệch dữ liệu huấn luyện.
- **Đề nghị:** Đội model/pipeline kiểm tra lại bước hiệu chỉnh ngoại tham số (extrinsic calibration) hoặc phép chuyển hệ tọa độ XY khi xuất pre-label cho `lo1` để tránh offset cố định trên mặt bằng.
- **Đã làm:** Nhóm đã áp dụng phép dịch ngang `scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --dx -0.35 --dy 0.35` cho toàn bộ 220 box (đạt tổng 45.760 điểm LiDAR trong box, tăng 50,5%); chỉ còn lại các sai số lẻ tự nhiên của model.
