# Ghi chú kiểm lô Day 25

## Luật sàng lọc

| Luật | Chỉ số và ngưỡng |
| --- | --- |
| L-Z | Theo lớp, so trung vị đáy với nền quanh hộp và trung vị các lô khác. Cảnh báo ở độ lệch trên 0,25 m khi đủ mẫu. Cỡ lớp chuẩn là 15 hộp. Với 5–14 hộp, chỉ nêu tín hiệu khi cả độ lệch nền và độ lệch tham chiếu đều trên 0,50 m. |
| L-SIZE | Với lớp từ 15 hộp, báo khi dưới 80% nằm trong Bảng 4.3 hoặc một trung vị kích thước lệch trên 10% so với lô khác. Báo cáo kèm trung vị ba chiều và tỷ lệ đạt. |
| L-XY | Tính trung vị điểm nằm trong từng hộp có ít nhất 5 điểm. Với ít nhất 15 hộp cùng lớp Car hoặc Cyclist, báo khi độ lớn vector trung vị từ tâm hộp tới cụm điểm vượt 0,25 m. |
| L-YAW | So Cyclist với Car gần nhất trong 8 m. Báo khi ít nhất 40% cặp lệch trên 135° và có từ 10 cặp. Cần xem camera để xác nhận đầu xe. |

`box_screen` ghi số, tỷ lệ và trung vị các lô khác cho E2, E3, E6. Cờ tỷ lệ bất thường cần đạt ít nhất 25% và gấp đôi trung vị các lô khác. E1, E4, E5, E7 và E8 ở cấp từng box vẫn cần đối chiếu thêm. Các phép đo dùng phạm vi ngang 50 m.

## Chạy trước và sau sửa

| Lô | Tệp dùng cho báo cáo sau sửa | Sửa và bằng chứng |
| --- | --- | --- |
| lo1 | `lo1_fixed.json` | Dịch cả 220 hộp bằng `--dx -0.35 --dy 0.35` theo TK-3. Trên cùng 219 ID đủ 50 m ở bản gốc, tổng lượt điểm trong hộp tăng 30.406 → 45.760. |
| lo2 | Pre-label gốc | P1 xác nhận qua kiểm tra của mình. Sàng lọc L-XY báo lệch trên Car, có thể do LiDAR chủ yếu thấy một mặt vật. Chưa có bằng chứng cho một phép dịch cả lô. |
| lo3 | Pre-label gốc | L-YAW báo 7/17 cặp. P3 đã mở ba Cyclist (pp_id 787, 957, 418) và xác nhận cả ba đúng hướng. Các cặp gần nhau có thể khác hướng lưu thông. |
| lo4 | Pre-label gốc trong báo cáo chung | 0/135 Car nằm trong Bảng 4.3. Bản thử chỉ nhân 135 Car với 1,16 và giữ đáy. Trung vị ba chiều từ 3,540 × 1,486 × 1,274 m lên 4,106 × 1,724 × 1,478 m, tỷ lệ trong bảng từ 0/135 lên 71/135. Chờ P3 đối chiếu mẫu trước khi dùng bản này. |
| lo5 | Pre-label gốc | Giữ nguyên để reviewer xác minh các tín hiệu cục bộ. |
| lo6 | `lo6_fixed.json` | Hạ cả 192 hộp bằng `--dz -0.45` theo phép sửa P1 đề xuất. Độ cao trung vị so nền của Car từ +0,518 xuống +0,068 m, Cyclist từ +0,555 xuống +0,105 m. |

Ngưỡng 80% cho L-SIZE gắn cờ trên cả sáu lô, nên tỷ lệ thấp một mình chưa đủ để quy lỗi scale. Cờ L-XY còn ở lo1 sau sửa dù số lượt điểm trong hộp tăng. Tâm phần điểm nhìn thấy có thể lệch do góc quét và che khuất. Cờ L-Z chỉ dựa trên đáy tham chiếu hoặc trung vị lô khác cũng có thể phản ánh chênh địa hình giữa các frame. Vì vậy P2 không lấy số cờ làm số lỗi audit hoặc kết quả QC.

## Bàn giao cho reviewer

- **P1:** `final_file` hiện là `lo1_fixed.json` và `lo6_fixed.json` cho hai lô đã chạy sửa. Bốn lô còn lại dùng chuỗi rỗng khi giữ bản gốc. Lỗi hệ thống, quyết định và số lượt mở lấy từ bằng chứng của reviewer.
- **P3:** Hai phép sửa và số trước/sau ở bảng trên dùng để hoàn thiện `fix_log.csv`. Đối chiếu `opened` với lượt thực tế. Mẫu đề nghị cho lo4 gồm hai hộp hụt kích thước nhiều và một hộp gần trung vị ở ba frame khác nhau, trong 35 m và có ít nhất 50 điểm trong hộp gốc. Xem theo `pp_id` lần lượt `949` (`s05f09:p1`), `823` (`s04f07:p22`) và `626` (`s04f27:p10`). Lần lượt có 161 → 192, 107 → 359 và 271 → 853 điểm trong hộp trước và sau thử. Cần xem biên hộp để tránh lấy cả điểm nền hoặc vật bên cạnh.
- **P4:** [Danh sách QC](qc.csv) đã rút bằng seed `DangAnhTuyen` trên hai tệp sửa và bốn bản gốc. Có 60 hộp, chia theo lo1–lo6 lần lượt là 13, 8, 8, 10, 10, 11. Mỗi dòng giữ hash payload của lô. Reviewer điền sau khi xem. Nếu chốt bản sửa lo4, chạy lại báo cáo sau sửa và rút lại danh sách trước khi chấm.
- **Task trên máy chung P2:** dùng snapshot sửa tại task/job 9/9 cho lo1 và 11/11 cho lo6. Dùng task/job gốc 4/4, 5/5, 6/6 và 7/7 cho lo2–lo5. Bản thử lo4 ở task/job 10/10.

```powershell
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
python scripts/qc_sample.py draw data --group DangAnhTuyen --fixed ket-qua --out ket-qua/qc.csv
```
