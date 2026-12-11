# Kiểm tra tự động đầu vào QC

Nguồn kết quả: chương trình kiểm tra dữ liệu cục bộ. Đây là kiểm tra cấu trúc và tính nhất quán, chưa phải kiểm tra trực quan hộp với vật thể.

| Lô | File dùng rút mẫu | Số mẫu |
| --- | --- | ---: |
| lo1 | ket-qua/lo1_fixed.json | 13 |
| lo2 | data/lo2/prelabel.json | 8 |
| lo3 | data/lo3/prelabel.json | 8 |
| lo4 | data/lo4/prelabel.json | 10 |
| lo5 | data/lo5/prelabel.json | 10 |
| lo6 | ket-qua/lo6_fixed.json | 11 |

Tổng số mẫu: 60. Số mẫu được xác nhận kiểm tra hoàn tất: 0.
Lỗi ID/lớp/hash, mẫu trùng hoặc tọa độ/kích thước không hợp lệ: 0.

Kiểm tra trên không xác nhận độ khít hộp, hướng vật thể, vật bị bỏ sót hay lỗi mức nhẹ/chính/nặng. Không suy ra OK từ việc cấu trúc hợp lệ.

Phụ trách theo TEAM.md: P1 - Đặng Anh Tuyền (chẩn đoán); P2 - Nguyễn Cao Ngọc Đức (phiên bản dữ liệu); P3 - Lê Trung Tá (nhật ký); P4 - Nguyễn Thanh Quang (tổ chức QC); P5 - Trần Thọ Lâm (báo cáo, slide). Tên này là phân công, không phải chữ ký xác nhận kiểm tra.

Bước còn thiếu: chốt phiên bản lo1/lo4; kiểm tra thực tế 60 mẫu và ghi người thực hiện, mã lỗi, mức độ, bằng chứng.

## Sàng lọc hình học trên phiên bản hiện tại

Đã chạy lại src/batch_checks.py trên sáu phiên bản dùng rút mẫu, với LiDAR cục bộ. Có 24/60 mẫu chứa ít nhất một cờ E2/E3/E6. Số cờ theo mã: {'E2': 21, 'E3': 3, 'E6': 3}. Chi tiết từng mẫu ở bảng chi tiết bên dưới (CSV làm việc lưu tại local/qc_auto_screen.csv). Các mẫu không có cờ vẫn chưa được xác nhận đạt; chưa chấm E1/E4/E5/E7/E8 hoặc mức độ từ quan sát. Kết quả này không được nhập làm reviewer hay OK trong qc.csv.

## Chi tiết 60 mẫu sàng lọc

| Lô | Frame | Hộp | Cờ tự động |
| --- | --- | --- | --- |
| lo1 | s01f29 | p3 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s01f59 | p13 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s01f59 | p27 | E2 |
| lo1 | s01f59 | p29 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s01f59 | p34 | E2 |
| lo1 | s03f21 | p7 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s03f21 | p8 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s03f49 | p5 | E2 |
| lo1 | s03f49 | p14 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s03f49 | p24 | E2 |
| lo1 | s03f49 | p43 | E2 |
| lo1 | s05f39 | p1 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo1 | s05f39 | p32 | E2 |
| lo2 | s01f05 | p3 | E2;E3 |
| lo2 | s01f05 | p11 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s01f44 | p5 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s01f44 | p15 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s01f44 | p28 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s03f33 | p12 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s04f12 | p4 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo2 | s05f28 | p7 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s01f33 | p13 | E2 |
| lo3 | s03f14 | p6 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s03f45 | p14 | E2 |
| lo3 | s05f12 | p6 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s05f12 | p33 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s05f24 | p16 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s05f24 | p33 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo3 | s05f24 | p34 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo4 | s02f06 | p5 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo4 | s02f06 | p19 | E2;E6 |
| lo4 | s02f27 | p9 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo4 | s02f27 | p11 | E2 |
| lo4 | s03f52 | p21 | E3 |
| lo4 | s03f52 | p33 | E3;E6 |
| lo4 | s04f07 | p1 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo4 | s04f07 | p11 | E2 |
| lo4 | s04f27 | p7 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo4 | s05f09 | p24 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo5 | s01f18 | p7 | E2 |
| lo5 | s01f18 | p10 | E6 |
| lo5 | s01f18 | p11 | E2 |
| lo5 | s01f18 | p31 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo5 | s01f40 | p29 | E2 |
| lo5 | s01f40 | p38 | E2 |
| lo5 | s02f33 | p23 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo5 | s04f13 | p12 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo5 | s04f13 | p27 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo5 | s04f58 | p21 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s01f43 | p6 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s01f43 | p18 | E2 |
| lo6 | s01f56 | p11 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s01f56 | p23 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s02f34 | p2 | E2 |
| lo6 | s02f34 | p3 | E2 |
| lo6 | s02f34 | p16 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s02f34 | p22 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
| lo6 | s03f57 | p6 | E2 |
| lo6 | s03f57 | p14 | E2 |
| lo6 | s04f47 | p5 | Không có cờ E2/E3/E6; chưa xác nhận đạt |
