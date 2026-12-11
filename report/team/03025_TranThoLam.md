# Báo cáo cá nhân · Day 25

- **Họ và tên:** Trần Thọ Lâm
- **MSSV:** 2A202603025
- **Mã vai:** P5
- **Nhóm:** DangAnhTuyen (Lớp K5-L23)

## 1. Phần việc đã thực hiện
- **Ghi nhận thực tế tham gia:** Vắng mặt trong khung giờ thực hành trực tiếp trên CVAT buổi chiều do có việc cá nhân; không thực hiện thao tác mở box hay chỉnh sửa annotation trên CVAT và không ghi khống lượt mở vào `ket-qua/audit_log.csv`.
- **Tổng hợp và đối chiếu dữ liệu cuối buổi:** Thu thập, rà soát chéo số liệu từ các báo cáo cá nhân (`03039_DangAnhTuyen.md`, `03178_NguyenCaoNgocDuc.md`, `03213_LeTrungTa.md`, `03083_NguyenThanhQuang.md`) và các tệp kết quả trong `ket-qua/` (`prelabel_report.md`, `audit_plan.md`, `batch_report.json`, `model_defect_report.md`, `decision.md`, `TK-1.md`, `TK-2.md`, `TK-3.md`).
- **Biên soạn báo cáo tổng hợp nhóm (`report/team/group_report.md`):** Tổng hợp bảng chẩn đoán, phép sửa, kết quả kiểm tra trực quan và trạng thái quyết định của cả 6 lô (`lo1`–`lo6`), phản ánh trung thực các điểm nghẽn đồng bộ tệp sau sửa (`P4_BLOCKED`).
- **Chuẩn bị nội dung 5 slide trình bày (`ket-qua/present.pdf`):** Hệ thống hóa số liệu kế hoạch, kết quả sàng lọc script (`516` cờ trên `456/1.060` cuboid), chỉ số trước/sau sửa của `lo1`, `lo6`, các quyết định nhóm đã thay đổi sau khi mở box và danh mục các điểm nhóm bỏ sót/chưa kiểm.

## 2. Phiếu tự ghi chép & đối chiếu
- **Ranh giới giữa cờ script và bằng chứng trực quan:** Trên `lo3`, script cảnh báo `L-Z` từ nhóm mẫu nhỏ `Pedestrian` (`n = 7 < 15`) và phát hiện `7/17` cặp `Cyclist–Car` lệch góc `> 135°`, nhưng khi P3 mở kiểm tra trực tiếp 3 Cyclist (`pp_id` 787, 957, 418) thì `0/3` box bị ngược hướng. Do đó, nhóm bác bỏ việc xoay hàng loạt và giữ nguyên bản gốc `lo3`.
- **Yêu cầu xác minh sau sửa trên CVAT:** Với `lo1`, phép dịch ngang `dx = -0,35 m, dy = +0,35 m` giúp tổng điểm LiDAR trong 219 box tăng từ `30.406` lên `45.760` (`+50,5%`), nhưng script sau sửa vẫn cảnh báo `L-XY` Car (`norm 0,273 m`) và P3 mở 2 mẫu sau sửa (`pp_id` 91, 49) thấy `0/2` đạt. Điều này cho thấy chỉ số tổng tăng chưa đủ để kết luận đạt chuẩn nếu chưa xác minh trực quan trên nhiều box khác.
- **Một điều rút ra sau đối chiếu:** Trong quy trình kiểm định dữ liệu nhóm, mọi tệp sửa (`lo<n>_fixed.json`), báo cáo sau sửa (`batch_report_sau_sua.json`) và nhật ký mở box (`audit_log.csv`) cần được hợp nhất đồng bộ trên nhánh chính đúng mốc giờ để khâu rút mẫu và chấm QC (`qc.csv`) không bị chặn.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box (`E1–E8`) là sai sót cục bộ, xuất hiện rải rác trên từng đối tượng riêng lẻ (như box ma ở xa hoặc vật thể bị che khuất) và không thể khắc phục bằng một phép biến đổi chung; ngược lại, **lỗi cả lô (`L-*`)** là sai lệch có hệ thống, lặp lại cùng chiều và cùng biên độ trên phần lớn box của một class đủ mẫu (hoặc toàn lô), lệch rõ rệt so với các lô còn lại của cùng model và có thể sửa đồng loạt bằng một phép dịch, xoay hoặc co giãn.
   - Ví dụ: **`L-XY`** trên **`lo1`** — khi dịch ngang toàn bộ 220 box theo vector `dx = -0,35 m, dy = +0,35 m`, tổng số điểm LiDAR nằm bên trong 219 cuboid (bán kính ≤ 50 m) tăng từ **30.406 điểm** lên **45.760 điểm** (tăng **+50,5%**, trong đó `Car` tăng từ 25.385 lên 35.591 điểm và `Cyclist` tăng từ 5.189 lên 8.895 điểm). Bất kỳ ai chạy lại phép đếm số điểm LiDAR trong box trước và sau phép dịch `(-0,35; +0,35)` m trên `data/lo1/prelabel.json` đều tái lập được kết quả này.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi đồng thời thỏa mãn hai điều kiện: (1) chỉ số thống kê cả lô trong `batch_report_sau_sua.json` tiến sát về ngưỡng tham chiếu chuẩn (xóa được cảnh báo lỗi cả lô mà không phát sinh cảnh báo hệ thống mới), và (2) khi mở kiểm tra trực quan trên các box khác chưa mở ở vòng trước, khung 3D ôm sát cụm điểm LiDAR và khớp ảnh camera; nếu chỉ số xấu đi hoặc làm lệch các box vốn đúng thì **hoàn tác** ngay.
   - Ví dụ trên **`lo6`** sau khi hạ độ cao `dz = -0,45 m`: trung vị độ lệch đáy box so với mặt đất (`base − ground_z`) của `Car` (`n = 128`) giảm từ **`+0,518 m`** (đáy box `−1,230 m` so với mốc chuẩn `−1,74 m`) xuống còn **`+0,068 m`** (đáy box `−1,680 m`), và tổng điểm LiDAR bên trong 192 box tăng từ **40.497 điểm** lên **45.899 điểm**. Để xác minh sau sửa, dùng hạt giống cố định (`seed = "DangAnhTuyen"`) rút ngẫu nhiên ít nhất **2 box khác** (khác frame với các box đã kiểm tra ở Vòng 2) trên bản `lo6_fixed.json` trong CVAT, quan sát ở góc nhìn ngang (Side view) và ảnh camera để đảm bảo đáy box chạm đúng mặt đường và không bị chìm xuống nền đất.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì số box đủ điều kiện QC (nằm trong bán kính ngang 50 m) của lô này là **7 box < 8 box** (không đạt mức tối thiểu 8 box/lô), nhóm phải kiểm tra toàn bộ 7 box hiện có (lệnh `qc_sample.py draw` sẽ tự động lấy bù từ các lô khác để đủ tổng 60 box), bắt buộc chọn quyết định **`Hold`** cho lô đó và giữ nguyên `Hold` tới lúc nộp bài, đồng thời ghi lý do thiếu mẫu vào trường **`qc_shortfall`** của lô tương ứng trong tệp **`ket-qua/diagnosis.json`**.