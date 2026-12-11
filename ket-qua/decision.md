# Quyết định làm việc · Nhóm DangAnhTuyen
- Seed rút mẫu QC: `random.seed("DangAnhTuyen")`
Phụ trách QC: Nguyễn Thanh Quang (P4). Tổng hợp và chốt chẩn đoán: Đặng Anh Tuyền (P1), theo TEAM.md. Đây là bản tổng hợp chờ xác nhận, chưa phải kết quả khóa/nộp.

## Đầu vào hiện có

P2 đã bàn giao `script_note.md`, báo cáo trước/sau sửa, `lo1_fixed.json`, `lo6_fixed.json` và danh sách chờ kiểm tra `qc.csv`. Bốn lô còn lại dùng nhãn gợi ý ban đầu. Có 60 mẫu được rút với giá trị khởi tạo ngẫu nhiên cố định `DangAnhTuyen`; cả 60 dòng chưa có người kiểm tra và kết quả nên số mẫu QC hoàn thành là 0. Không dùng số cảnh báo của chương trình thay cho số lỗi được người kiểm tra xác nhận.

| Lô | Phiên bản rút mẫu | Mẫu QC chờ | Lượt mở đã ghi (`opened=Y`) | Quyết định làm việc | Điều kiện còn chờ |
| --- | --- | ---: | ---: | --- | --- |
| lo1 | lo1_fixed.json | 13 | 2 | Hold | Hai hộp vẫn lệch sau dịch XY; đối chiếu bản xuất chỉ có 64/220 hộp 3D và chốt bản đầy đủ. |
| lo2 | Nhãn gợi ý ban đầu | 8 | 0 | Hold | Bổ sung hai lượt mở được nhắc trong báo cáo P3 nhưng chưa có nhật ký; thực hiện QC. |
| lo3 | Nhãn gợi ý ban đầu | 8 | 3 | Hold | Ba hộp đã xem đúng hướng, chưa chứng minh đạt mọi tiêu chí; thực hiện QC. |
| lo4 | Nhãn gợi ý ban đầu | 10 | 0 | Hold | Kiểm tra các hộp nghi lỗi L-SIZE và chốt giữ bản gốc hay dùng bản thử thay đổi kích thước. |
| lo5 | Nhãn gợi ý ban đầu | 10 | 0 | Hold | Kiểm tra mẫu thực tế; phân biệt cảnh báo với lỗi đã xác nhận. |
| lo6 | lo6_fixed.json | 11 | 0 | Hold | Số đo Z cải thiện nhưng nhật ký sửa chưa ghi kiểm tra lại; cần kiểm tra sau sửa và thực hiện QC. |

Số lượt mở (`opened`) lấy từ `audit_log.csv` hiện có (5 lượt), không cộng lượt chỉ nhắc trong báo cáo. Mã `L-*` trong `diagnosis.json` là chẩn đoán làm việc; lo4 vẫn là nghi vấn. Trường `final_file` phản ánh phiên bản rút mẫu, không có nghĩa đã đạt QC. Nguyên nhân gốc chưa xác nhận nên `root_cause` để `null`. Giá trị `Hold` nghĩa là tạm giữ, chờ đủ bằng chứng để quyết định.

## Hoàn thiện

1. Đức (P2) và Tá (P3) xác nhận bản đầy đủ lo1, chốt bản lo4 và ghi kết quả giữ/hoàn tác phép sửa.
2. Tá bổ sung nhật ký từ lượt kiểm tra thực tế; người kiểm tra sau sửa cập nhật `fix_log.csv`.
3. Quang cùng người kiểm tra xem đúng phiên bản CVAT, điền người kiểm tra, mã lỗi, mức độ và ghi chú vào các cột `reviewer/code/level/note`. Không điền `OK` cho mẫu chưa xem.
4. Nếu phiên bản đổi, chạy lại báo cáo và rút lại mẫu. Chạy các lệnh tổng hợp, xác thực (`summary/validate`) trên dữ liệu cục bộ; P1 cập nhật `diagnosis.json` và quyết định theo bằng chứng.

Giữ tên và phân công theo `TEAM.md`. Tài liệu này không xác nhận thay lượt kiểm tra chưa thực hiện; QC và các mốc kiểm tra bài nhóm chưa hoàn tất.
