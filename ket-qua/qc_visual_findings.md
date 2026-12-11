# Đối chiếu hình học sơ bộ

Phạm vi đối chiếu: 60 mẫu trên 14 bảng dựng cục bộ, mỗi mẫu gồm góc nhìn trên, bên và một ảnh camera chiếu theo calibration. Các nhận định dưới đây chưa được thành viên xác nhận và không thay kết quả QC chính thức.

Ảnh chiếu là công cụ dựng mới, chưa được xác nhận độc lập về ánh xạ và mô hình méo ảnh. Vì vậy hình chiếu vào cây hoặc vật khác chỉ là nghi vấn, không đủ tự kết luận hộp ma/sai lớp. Các mẫu che khuất hoặc điểm thưa giữ trạng thái chưa kết luận. Không chuyển nhận định này thành OK trong qc.csv.

| Lô | Frame:hộp | Nhận định sau khi xem |
| --- | --- | --- |
| lo1 | s01f29:p3 | Cụm điểm kéo dài ngoài hộp; ảnh chiếu vào bụi cây, chưa xác nhận Cyclist. |
| lo1 | s01f59:p13 | Điểm thưa, ảnh chiếu không thấy rõ vật thể; chưa đủ xác nhận. |
| lo1 | s01f59:p27 | Thấy ô tô nhưng hình chiếu hộp chưa bao trọn xe; cần kiểm tra căn chỉnh. |
| lo1 | s01f59:p29 | Thấy ô tô bị che một phần; ít điểm, chưa kết luận độ khít. |
| lo1 | s01f59:p34 | Thấy ô tô nhưng ảnh chiếu có phần vượt khung; cần camera khác. |
| lo1 | s03f21:p7 | Cụm điểm và ảnh ô tô hiện rõ; mép hộp chưa ôm khít, khớp nghi vấn P3. |
| lo1 | s03f21:p8 | Cụm điểm vượt mép hộp, hình chiếu lệch vùng đầu xe; nghi vị trí/kích thước. |
| lo1 | s03f49:p5 | Ảnh chiếu chủ yếu cây, điểm ít; cần xác minh vật thể. |
| lo1 | s03f49:p14 | Ảnh có người đi xe hai bánh nhưng nhãn Pedestrian; nghi E4, cần đối chiếu phân lớp. |
| lo1 | s03f49:p24 | Điểm thưa, ảnh chiếu vào vùng cây; chưa xác nhận Pedestrian. |
| lo1 | s03f49:p43 | Ảnh chiếu chủ yếu cây, điểm ít; chưa xác nhận Car. |
| lo1 | s05f39:p1 | Ảnh chiếu vào hàng cây và đường; cụm điểm chưa chứng minh là Car. |
| lo1 | s05f39:p32 | Ảnh có xe lớn dạng bus nhưng nhãn Car; nghi E4, cần đối chiếu camera và ánh xạ. |
| lo2 | s01f05:p3 | Chiều cao 1.145 m dưới ngưỡng 1.19 m của rule_size; E3 theo số đo. Vật thể trên ảnh chưa rõ. |
| lo2 | s01f05:p11 | Ảnh chiếu vào bụi cây, điểm thưa; chưa xác nhận Car. |
| lo2 | s01f44:p5 | Ảnh thấy ô tô, có che khuất; chưa đủ kiểm toàn bộ hình học. |
| lo2 | s01f44:p15 | Ảnh có người đi xe hai bánh; hộp thấp, cần kiểm đầu xe và chiều cao. |
| lo2 | s01f44:p28 | Ảnh có người đi xe hai bánh nhưng nhãn Pedestrian; nghi E4. |
| lo2 | s03f33:p12 | Ảnh có người đi xe, cụm điểm hiện rõ; hình chiếu chưa bao trọn toàn bộ phương tiện. |
| lo2 | s04f12:p4 | Ảnh có ô tô sau hàng rào; cụm điểm rõ nhưng cần phân biệt điểm hàng rào. |
| lo2 | s05f28:p7 | Ảnh vào cột và cây; chưa xác nhận Cyclist. |
| lo3 | s01f33:p13 | Ảnh chiếu vào cây, chưa thấy rõ Cyclist. |
| lo3 | s03f14:p6 | Ảnh có ô tô bị xe tải che; hình học còn khó đối chiếu. |
| lo3 | s03f45:p14 | Ảnh vào cây, chưa xác nhận Pedestrian. |
| lo3 | s05f12:p6 | Ảnh có ô tô, cụm điểm thưa; chưa kết luận hướng. |
| lo3 | s05f12:p33 | Ô tô hiện rõ, cụm điểm vượt một số mép; cần kiểm tra độ khít. |
| lo3 | s05f24:p16 | Ảnh có xe lớn ở vùng chiếu; nhãn Car cần đối chiếu. |
| lo3 | s05f24:p33 | Ảnh thấy ô tô, có che khuất cạnh phải; chưa đánh giá toàn bộ hộp. |
| lo3 | s05f24:p34 | Ảnh có ô tô, cụm điểm vượt mép trước; nghi độ khít. |
| lo4 | s02f06:p5 | Ô tô sau cây; hộp thấp và hẹp, cần kiểm tra kích thước thực. |
| lo4 | s02f06:p19 | Hai điểm trong hộp, ảnh vào cây; nghi E6 nhưng chưa xác nhận. |
| lo4 | s02f27:p9 | Ô tô rõ, nhiều điểm vượt hộp; nghi thiếu kích thước. |
| lo4 | s02f27:p11 | Ảnh bị cây/cột che, chưa xác nhận Car. |
| lo4 | s03f52:p21 | Dài 3.192, rộng 1.337 m dưới ngưỡng rule_size; E3 theo số đo. Ô tô có mặt trong ảnh. |
| lo4 | s03f52:p33 | Dài 3.244, rộng 1.431 m dưới ngưỡng rule_size; E3 theo số đo. Chỉ một điểm trong hộp, ảnh chưa rõ xe. |
| lo4 | s04f07:p1 | Ô tô sau hàng rào, cụm điểm vượt mép; cần kiểm độ khít. |
| lo4 | s04f07:p11 | Ảnh vào cây, chưa xác nhận Cyclist. |
| lo4 | s04f27:p7 | Ô tô sau hàng rào; nhiều điểm ngoài hộp và chiều cao thấp. |
| lo4 | s05f09:p24 | Ô tô nhỏ màu vàng hiện rõ; cần kiểm kích thước phù hợp lớp. |
| lo5 | s01f18:p7 | Ảnh cột/cây cạnh bảng; chưa xác nhận Cyclist. |
| lo5 | s01f18:p10 | Một điểm trong hộp, ảnh vào hàng cây; nghi E6 nhưng chưa xác nhận. |
| lo5 | s01f18:p11 | Ảnh vào cột/cây, chưa xác nhận Car. |
| lo5 | s01f18:p31 | Ảnh vào gốc cây, chưa xác nhận Pedestrian. |
| lo5 | s01f40:p29 | Ảnh có xe hai bánh cạnh cột, hộp chiếu vào cột; nghi sai vị trí hoặc ánh xạ. |
| lo5 | s01f40:p38 | Ảnh chiếu vào hoa/cây, chưa xác nhận Cyclist. |
| lo5 | s02f33:p23 | Ảnh thấy ô tô trong dòng xe, điểm thưa; chưa kết luận độ khít. |
| lo5 | s04f13:p12 | Ô tô rõ, cụm điểm tương đối rõ nhưng có điểm vượt mép; cần kiểm lại. |
| lo5 | s04f13:p27 | Ảnh hàng rào và cây che; chưa xác nhận Car. |
| lo5 | s04f58:p21 | Ô tô xa bị che, chưa đủ phân biệt mép hộp. |
| lo6 | s01f43:p6 | Ô tô bị che trong dòng xe; chưa kiểm được đầy đủ hộp. |
| lo6 | s01f43:p18 | Ảnh vào vùng cỏ/cây, chưa xác nhận Car. |
| lo6 | s01f56:p11 | Ô tô rõ, đáy hộp còn cần đối chiếu với mặt đường sau sửa. |
| lo6 | s01f56:p23 | Ảnh vào cây, chưa xác nhận Cyclist. |
| lo6 | s02f34:p2 | Ảnh vào cây, chưa xác nhận Cyclist. |
| lo6 | s02f34:p3 | Ảnh vào cây, điểm nền ngoài hộp; chưa xác nhận Car. |
| lo6 | s02f34:p16 | Ảnh thấy xe lớn phía xa, nhãn Car cần đối chiếu. |
| lo6 | s02f34:p22 | Ảnh vào cây/cột, chưa xác nhận Car. |
| lo6 | s03f57:p6 | Ảnh vào cây và lan can; chưa xác nhận Car. |
| lo6 | s03f57:p14 | Ảnh vào cây, điểm thưa; chưa xác nhận Car. |
| lo6 | s04f47:p5 | Ô tô rõ nhưng cụm điểm vượt mép trái của hộp; cần kiểm vị trí sau sửa. |

Ba mẫu vượt ngưỡng E3 theo kích thước: lo2 s01f05:p3; lo4 s03f52:p21 và s03f52:p33. Mức độ và kết luận lỗi thực tế còn cần xác nhận; không suy ra 57 mẫu còn lại đều đúng.

Tệp xem cục bộ: local/qc_views/index.html. Ảnh chỉ giữ trong local/, không đưa vào bài nộp public.
