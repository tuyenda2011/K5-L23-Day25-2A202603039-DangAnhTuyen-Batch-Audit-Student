# Quyết định làm việc · Nhóm DangAnhTuyen
- Seed rút mẫu QC: `random.seed("DangAnhTuyen")`
Phụ trách QC: Nguyễn Thanh Quang (P4). Tổng hợp và chốt chẩn đoán: Đặng Anh Tuyền (P1), theo TEAM.md. Đây là bản tổng hợp chờ xác nhận, chưa phải kết quả khóa/nộp.

## Đầu vào hiện có

Bổ sung đối chiếu: `qc_measurements.md` ghi số đo đủ 60 mẫu; `qc_visual_findings.md` ghi nhận định sơ bộ từ các góc dựng cục bộ. Ba mẫu vượt ngưỡng E3 theo số đo; ảnh chiếu và các trường hợp che khuất chưa được xác nhận độc lập nên không chuyển các nhận định đó thành kết quả reviewer của P1–P5. Số mẫu QC chính thức hoàn thành vẫn là 0.

P2 đã bàn giao `script_note.md`, báo cáo trước/sau sửa, `lo1_fixed.json`, `lo6_fixed.json` và danh sách chờ kiểm tra `qc.csv`. Bốn lô còn lại dùng nhãn gợi ý ban đầu. Có 60 mẫu được rút với giá trị khởi tạo ngẫu nhiên cố định `DangAnhTuyen`; cả 60 dòng chưa có người kiểm tra và kết quả nên số mẫu QC hoàn thành là 0. Không dùng số cảnh báo của chương trình thay cho số lỗi được người kiểm tra xác nhận.

| Lô | Phiên bản rút mẫu | Mẫu QC chờ | Lượt mở đã ghi (`opened=Y`) | Quyết định làm việc | Điều kiện còn chờ |
| --- | --- | ---: | ---: | --- | --- |
| lo1 | lo1_fixed.json | 13 | 2 | Hold | Hai hộp vẫn lệch sau dịch XY; đối chiếu bản xuất chỉ có 64/220 hộp 3D và chốt bản đầy đủ. |
| lo2 | Nhãn gợi ý ban đầu | 8 | 2 | Hold | Đã bổ sung hai lượt audit vòng 3 từ báo cáo P3: lệch góc và đáy không chạm đất, chưa đo mức lệch; thực hiện QC. |
| lo3 | Nhãn gợi ý ban đầu | 8 | 3 | Hold | Ba hộp đã xem đúng hướng, chưa chứng minh đạt mọi tiêu chí; thực hiện QC. |
| lo4 | Nhãn gợi ý ban đầu | 10 | 0 | Hold | Kiểm tra các hộp nghi lỗi L-SIZE và chốt giữ bản gốc hay dùng bản thử thay đổi kích thước. |
| lo5 | Nhãn gợi ý ban đầu | 10 | 0 | Hold | Kiểm tra mẫu thực tế; phân biệt cảnh báo với lỗi đã xác nhận. |
| lo6 | lo6_fixed.json | 11 | 0 | Hold | Số đo Z cải thiện nhưng nhật ký sửa chưa ghi kiểm tra lại; cần kiểm tra sau sửa và thực hiện QC. |

Số lượt mở (`opened`) lấy từ `audit_log.csv` hiện có: 7 lượt P3, gồm lo1=2, lo2=2, lo3=3. Hai dòng lo2 được bổ sung từ báo cáo P3 và báo cáo lỗi model, có ghi nguồn; không phải hai lượt mở mới. Mẫu lo1 `s03f21:p7` trùng danh sách QC đã được bổ sung ghi chú audit P3, nhưng chưa có kết luận QC T6 hoặc mức độ. Mã `L-*` trong `diagnosis.json` là chẩn đoán làm việc; lo4 vẫn là nghi vấn. `final_file` phản ánh phiên bản rút mẫu, không có nghĩa đã đạt QC. Nguyên nhân gốc chưa xác nhận nên `root_cause` để `null`. `Hold` nghĩa là tạm giữ, chờ đủ bằng chứng để quyết định.

## Hoàn thiện

### Người phụ trách theo TEAM.md

| Vai | Thành viên | Trách nhiệm còn lại |
| --- | --- | --- |
| P1 | Đặng Anh Tuyền | Tổng hợp bằng chứng, xác nhận nguyên nhân gốc và quyết định cuối trong diagnosis.json; cập nhật TK-3; chạy kiểm tra khóa bài khi đủ điều kiện. |
| P2 | Nguyễn Cao Ngọc Đức | Xác nhận bản cuối đầy đủ lo1 và lựa chọn bản lo4; đồng bộ báo cáo sau sửa và rút lại QC nếu phiên bản thay đổi. |
| P3 | Lê Trung Tá | Bổ sung các lượt thực tế còn thiếu trong audit_log.csv; đối chiếu bản xuất lo1 và ghi kết quả kiểm tra lại trong fix_log.csv. |
| P4 | Nguyễn Thanh Quang | Phụ trách 60 mẫu QC: tổ chức xem đúng hộp trên phiên bản cuối, ghi người thực sự kiểm tra và kết quả; tổng hợp, xác thực QC và cập nhật quyết định. |
| P5 | Trần Thọ Lâm | Cập nhật slide, báo cáo nhóm và kết luận theo kết quả đã xác nhận; chuẩn bị bài nộp sau khi khóa kết quả. |

Tên trên là phân công công việc, không phải xác nhận người đó đã hoàn thành kiểm tra. Cột reviewer trong qc.csv chỉ ghi người thực sự đã xem mẫu; ghi chú phân công không được tính là kết quả QC.

1. Đức (P2) và Tá (P3) xác nhận bản đầy đủ lo1, chốt bản lo4 và ghi kết quả giữ/hoàn tác phép sửa.
2. Tá bổ sung nhật ký từ lượt kiểm tra thực tế; người kiểm tra sau sửa cập nhật `fix_log.csv`.
3. Quang cùng người kiểm tra xem đúng phiên bản CVAT, điền người kiểm tra, mã lỗi, mức độ và ghi chú vào các cột `reviewer/code/level/note`. Không điền `OK` cho mẫu chưa xem.
4. Nếu phiên bản đổi, chạy lại báo cáo và rút lại mẫu. Chạy các lệnh tổng hợp, xác thực (`summary/validate`) trên dữ liệu cục bộ; P1 cập nhật `diagnosis.json` và quyết định theo bằng chứng.

Giữ tên và phân công theo `TEAM.md`. Tài liệu này không xác nhận thay lượt kiểm tra chưa thực hiện; QC và các mốc kiểm tra bài nhóm chưa hoàn tất.
