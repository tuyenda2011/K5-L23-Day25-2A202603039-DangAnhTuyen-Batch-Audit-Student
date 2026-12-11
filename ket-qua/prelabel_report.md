# Pre-label có tiết kiệm công không · Nhóm DangAnhTuyen

Frame Day 24 đã đo: s01f02 · bản CSV sau khi sửa: `local/t1_final.csv` (bản xuất lại đúng frame, 22 cuboid; tệp cung cấp: `t1_final(2).csv`) · lệnh: `python scripts/prelabel.py cost … --frame s01f02`.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 10 | 9 | 9 | 3 | 10,2 |
| pre-label → Day 24 v1 | 23 | 0 | 5 | 0 | 1,5 |
| bản bạn sửa → Day 24 v1 | 10 | 9 | 3 | 4 | 9,4 |

Vẽ mới toàn bộ bản bạn sửa cần công chuẩn: 22 đơn vị. Sửa pre-label tốn 10,2 đơn vị, giảm 11,8 đơn vị, tương đương 53,6% theo cách đo của lab. Đây là chi phí quy ước, không phải thời gian thực đo.

Bản sau sửa có 22 box so với 28 box trước sửa. Script ghép một-một theo BEV IoU ≥ 0,5; giữ/sửa được 19 cặp. Các cặp vượt ngưỡng sửa: p1, p2, p3, p6, p7, p10, p13, p14, p15. Các box ban đầu không ghép được: p19, p20, p21, p22, p24, p25, p26, p27, p28; các box cuối không ghép được: 11091, 11092, 11093. Đây là phân loại theo thuật toán, không phải nhật ký thao tác CVAT; một box sửa mạnh có thể được tính là xóa + thêm. Người thực hiện cho biết đã chỉnh sửa 10 cuboid; cần ghi nhận thao tác thực tế và vật thật bị bỏ sót (nếu có) từ quan sát CVAT.

So với snapshot Day 24 v1 đang dùng (r1_L1_T.csv; cần xác nhận đây là bản Coach chỉ định), chi phí đối chiếu tăng từ 1,5 lên 9,4 đơn vị sau sửa. Không thể kết luận chất lượng giảm hay tăng chỉ từ chi phí này; cần kiểm chứng hình học trên LiDAR/camera và tính đúng đắn của v1. Không nên coi 93,5% là mức tiết kiệm thực nghiệm sau sửa.

## Kết quả kiểm định bằng checks.py (Day 24)

Chạy `python "<Day24>/ket-qua/checks.py" local/t1_pre.csv --data-vf "<Data-VF>" --out local/t1_flags.csv`. Kết quả: 28 cuboid, 14 cờ trên 11 cuboid khác nhau (39,3% số cuboid); 17 cuboid không bị gắn cờ. Cờ là dấu hiệu cần kiểm tra, không phải lỗi đã được xác nhận.

| Mã lỗi | Luật | Số cờ | Box ID | Ý nghĩa |
|---|---|---:|---|---|
| E1 | R_YAW_CONSISTENCY | 8 | p1, p2, p4, p9, p15, p21, p22, p24 | Chênh yaw trên 90° với box cùng lớp trong bán kính 8 m |
| E2 | R_DAY | 5 | p9, p12, p21, p25, p27 | Đáy box lệch mặt đất ước lượng trên 0,3 m |
| E6 | R_PTS | 1 | p27 | Ít hơn 5 điểm LiDAR trong box |

Các box p9, p21 và p27 có hai cờ. E1 là cảnh báo phổ biến nhất, nhưng xe ngược chiều vẫn có thể hợp lệ.

- Một lỗi/dấu hiệu `checks.py` bắt được: p27 bị gắn E6 (ít hơn 5 điểm LiDAR trong cuboid) và E2 (đáy lệch mặt đất). Đây là ứng viên cần kiểm tra trên CVAT, không đủ để tự khẳng định vật thể giả.
- Một trường hợp script bỏ sót nhu cầu chỉnh sửa: p3 không có cờ trong `t1_flags.csv`, nhưng bản sau sửa (box 11062) cho thấy chiều dài thay đổi từ 4,3689 m lên 4,6757 m và tâm y từ -11,5903 m sang -11,7437 m. Điều này cho thấy các luật chưa phát hiện hết sai lệch độ khít/vị trí cuboid. Cần người gán nhãn xác nhận lý do hình học của thao tác này trên point cloud/camera trước khi gọi đó là lỗi đã xác nhận.

Kết luận: QC tự động hỗ trợ ưu tiên kiểm tra, không thay thế quan sát trực tiếp. Cần kết hợp các cảnh báo với chỉnh sửa của người gán nhãn.

## 3 box tôi tin

Các ứng viên tin tưởng ban đầu dựa trên score/npts trong báo cáo gốc, không thay cho quan sát trực tiếp.

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f02 | p1 | Car | 0.9705 | Score cao nhất; npts = 1800; sau sửa vẫn cần chỉnh hình học theo script |
| s01f02 | p2 | Car | 0.9338 | Score cao; npts = 246; sau sửa vẫn cần chỉnh hình học theo script |
| s01f02 | p3 | Car | 0.9189 | Score cao; npts = 239; sau sửa vẫn cần chỉnh hình học theo script |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f02 | p27 | Car | 0.198 | Score thấp; npts = 0; không ghép được với bản cuối |
| s01f02 | p28 | Car | 0.1962 | Score thấp; npts = 64; không ghép được với bản cuối |
| s01f02 | p26 | Car | 0.2013 | Score thấp; npts = 15; không ghép được với bản cuối |

Tôi ưu tiên kiểm tra các box Car có score thấp hoặc ít điểm LiDAR. Score cao giúp ưu tiên nhưng không bảo đảm cuboid đúng hình học: cả p1, p2, p3 đều được script xếp vào nhóm sửa. Kết quả checks.py đã được bổ sung ở trên. Cần xác nhận lý do quan sát trực tiếp cho sáu box và trường hợp p3 trước khi chốt báo cáo.
