# Đối chiếu số đo của 60 mẫu QC

Nguồn: chương trình src/qc_measurements.py chạy trên nhãn cuối và LiDAR cục bộ. Không thay kết quả người kiểm tra trong qc.csv; chưa kiểm tra ảnh camera. Không xem cờ E2/E6 là lỗi đã xác nhận hoặc suy ra OK khi không có cờ.

Mỗi dòng đã đối chiếu hash và lớp với mẫu. Nền là ước lượng phân vị 5% từ vành 0–4 m quanh hộp, có thể bị dốc hoặc vật lân cận gây nhiễu. Cột ngoài bảng chỉ so kích thước với Bảng 4.3; E3 dưới đây dùng dung sai 15% của rule_size trong script hiện tại. Ít điểm không chứng minh hộp ma.

| Lô | Frame:hộp | Lớp | Dài/rộng/cao (m) | Điểm trong hộp | Đáy − nền (m) | Chiều ngoài Bảng 4.3 | Cờ tự động |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| lo1 | s01f29:p3 | Cyclist | 1.893/0.717/1.786 | 217 | +0.186 | — | Không có cờ |
| lo1 | s01f59:p13 | Cyclist | 1.935/0.531/1.647 | 56 | -0.225 | — | Không có cờ |
| lo1 | s01f59:p27 | Car | 3.986/1.576/1.371 | 49 | -0.906 | w,h | E2 |
| lo1 | s01f59:p29 | Car | 3.574/1.662/1.468 | 29 | Không đủ nền | l,w | Không có cờ |
| lo1 | s01f59:p34 | Car | 4.034/1.639/1.448 | 43 | +0.363 | w | E2 |
| lo1 | s03f21:p7 | Car | 4.161/1.726/1.881 | 693 | +0.183 | — | Không có cờ |
| lo1 | s03f21:p8 | Car | 4.159/1.750/1.488 | 200 | +0.219 | — | Không có cờ |
| lo1 | s03f49:p5 | Car | 4.231/1.764/1.518 | 44 | +0.674 | — | E2 |
| lo1 | s03f49:p14 | Pedestrian | 0.957/0.839/1.675 | 81 | +0.135 | l | Không có cờ |
| lo1 | s03f49:p24 | Pedestrian | 0.690/0.820/1.971 | 15 | -0.725 | h | E2 |
| lo1 | s03f49:p43 | Car | 4.203/1.797/1.660 | 9 | +1.347 | — | E2 |
| lo1 | s05f39:p1 | Car | 4.455/1.768/1.436 | 737 | -0.116 | — | Không có cờ |
| lo1 | s05f39:p32 | Car | 4.904/1.875/1.866 | 386 | +0.773 | — | E2 |
| lo2 | s01f05:p3 | Cyclist | 2.450/0.778/1.145 | 23 | +0.759 | h | E2,E3 |
| lo2 | s01f05:p11 | Car | 4.396/1.615/1.841 | 37 | +0.039 | w | Không có cờ |
| lo2 | s01f44:p5 | Car | 4.391/1.593/1.445 | 24 | -0.168 | w | Không có cờ |
| lo2 | s01f44:p15 | Cyclist | 2.220/0.667/1.338 | 43 | +0.128 | h | Không có cờ |
| lo2 | s01f44:p28 | Pedestrian | 0.767/0.640/1.705 | 136 | +0.182 | — | Không có cờ |
| lo2 | s03f33:p12 | Cyclist | 2.389/0.886/1.453 | 138 | +0.035 | — | Không có cờ |
| lo2 | s04f12:p4 | Car | 4.529/1.631/1.410 | 866 | +0.124 | w | Không có cờ |
| lo2 | s05f28:p7 | Cyclist | 2.197/0.967/1.816 | 46 | +0.023 | — | Không có cờ |
| lo3 | s01f33:p13 | Cyclist | 1.815/0.502/1.672 | 49 | -0.308 | — | E2 |
| lo3 | s03f14:p6 | Car | 4.202/1.774/1.585 | 146 | +0.088 | — | Không có cờ |
| lo3 | s03f45:p14 | Pedestrian | 0.859/0.865/1.726 | 21 | -0.402 | — | E2 |
| lo3 | s05f12:p6 | Car | 4.422/1.891/1.534 | 81 | +0.060 | — | Không có cờ |
| lo3 | s05f12:p33 | Car | 4.246/1.761/1.559 | 1517 | +0.216 | — | Không có cờ |
| lo3 | s05f24:p16 | Car | 4.284/1.740/1.717 | 34 | +0.145 | — | Không có cờ |
| lo3 | s05f24:p33 | Car | 4.549/1.779/1.411 | 115 | +0.143 | — | Không có cờ |
| lo3 | s05f24:p34 | Car | 3.868/1.726/1.494 | 87 | +0.068 | — | Không có cờ |
| lo4 | s02f06:p5 | Car | 4.003/1.490/1.202 | 58 | +0.292 | w,h | Không có cờ |
| lo4 | s02f06:p19 | Car | 3.431/1.447/1.252 | 2 | +1.455 | l,w,h | E2,E6 |
| lo4 | s02f27:p9 | Car | 3.537/1.492/1.262 | 376 | +0.131 | l,w,h | Không có cờ |
| lo4 | s02f27:p11 | Car | 3.296/1.458/1.270 | 7 | -0.632 | l,w,h | E2 |
| lo4 | s03f52:p21 | Car | 3.192/1.337/1.282 | 55 | +0.154 | l,w,h | E3 |
| lo4 | s03f52:p33 | Car | 3.244/1.431/1.251 | 1 | -0.069 | l,w,h | E3,E6 |
| lo4 | s04f07:p1 | Car | 3.662/1.539/1.361 | 211 | +0.187 | l,w,h | Không có cờ |
| lo4 | s04f07:p11 | Cyclist | 1.675/0.675/1.777 | 52 | +0.537 | — | E2 |
| lo4 | s04f27:p7 | Car | 3.919/1.573/1.229 | 1086 | +0.083 | w,h | Không có cờ |
| lo4 | s05f09:p24 | Car | 3.484/1.569/1.443 | 30 | -0.040 | l,w | Không có cờ |
| lo5 | s01f18:p7 | Cyclist | 1.834/0.573/1.705 | 35 | +0.956 | — | E2 |
| lo5 | s01f18:p10 | Car | 4.232/1.693/1.524 | 1 | +0.013 | w | E6 |
| lo5 | s01f18:p11 | Car | 3.862/1.719/1.650 | 18 | +0.301 | — | E2 |
| lo5 | s01f18:p31 | Pedestrian | 0.878/0.655/1.629 | 18 | -0.194 | — | Không có cờ |
| lo5 | s01f40:p29 | Pedestrian | 0.966/0.559/1.706 | 353 | +0.447 | l | E2 |
| lo5 | s01f40:p38 | Cyclist | 1.886/0.753/1.766 | 87 | +0.717 | — | E2 |
| lo5 | s02f33:p23 | Car | 4.141/1.721/1.672 | 13 | Không đủ nền | — | Không có cờ |
| lo5 | s04f13:p12 | Car | 4.374/1.809/1.420 | 2346 | +0.229 | — | Không có cờ |
| lo5 | s04f13:p27 | Car | 4.091/1.751/1.536 | 40 | -0.056 | — | Không có cờ |
| lo5 | s04f58:p21 | Car | 4.011/1.815/1.578 | 61 | -0.040 | — | Không có cờ |
| lo6 | s01f43:p6 | Car | 4.194/1.809/1.574 | 73 | -0.079 | — | Không có cờ |
| lo6 | s01f43:p18 | Car | 3.727/1.688/1.472 | 68 | -0.595 | l,w | E2 |
| lo6 | s01f56:p11 | Car | 4.612/1.765/1.461 | 1362 | +0.026 | — | Không có cờ |
| lo6 | s01f56:p23 | Cyclist | 2.071/0.710/1.761 | 80 | -0.178 | — | Không có cờ |
| lo6 | s02f34:p2 | Cyclist | 1.936/0.701/1.760 | 124 | +0.736 | — | E2 |
| lo6 | s02f34:p3 | Car | 3.885/1.700/1.452 | 32 | -0.519 | — | E2 |
| lo6 | s02f34:p16 | Car | 3.857/1.706/1.556 | 67 | +0.080 | — | Không có cờ |
| lo6 | s02f34:p22 | Car | 3.758/1.643/1.409 | 59 | -0.159 | l,w | Không có cờ |
| lo6 | s03f57:p6 | Car | 4.042/1.771/1.620 | 36 | +0.422 | — | E2 |
| lo6 | s03f57:p14 | Car | 3.816/1.695/1.527 | 34 | -0.615 | w | E2 |
| lo6 | s04f47:p5 | Car | 4.282/1.704/1.422 | 1756 | +0.040 | — | Không có cờ |

Kết quả: 60 mẫu có ID/lớp/hash khớp; 24 mẫu có cờ tự động.

Chưa đánh giá đầy đủ E1/E4/E5/E7/E8, mức độ lỗi hoặc tính đúng của hộp với vật thể. Cần kiểm tra cảnh trước khi kết luận QC đạt. Những số đo này phục vụ chọn mẫu ưu tiên và đối chiếu, không phải xác nhận của P1–P5.
