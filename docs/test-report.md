# Kịch bản test và kết quả

Chạy ngày 22/12/2026 lúc 18:26 (11:26 UTC) bằng tests/run-tests.py từ CloudShell, đi vào hệ thống qua Internet. Kết quả: 9/9 PASS. Ảnh: evidence/week4/00-test-result.png.

| Mã | Kịch bản | Mong đợi | Kết quả |
|---|---|---|---|
| T1 | Mở trang chủ qua web server | Có nội dung do app server trả về | PASS, 11 ms |
| T2 | Gọi /health | App server báo ok | PASS, 3 ms |
| T3 | Gọi /db | Ghi và đọc được RDS | PASS, 112 ms |
| T4 | Kết nối port 22 của web server | Bị chặn | PASS |
| T5 | Kết nối port 8080 của web server | Bị chặn | PASS |
| T6 | Gọi thẳng app server port 8080 | Không tới được | PASS |
| T7 | Gọi thẳng RDS port 3306 | Không tới được | PASS |
| T8 | 200 yêu cầu tới trang chủ, 10 cùng lúc | Không có lỗi | PASS, 200/200 |
| T9 | 100 yêu cầu tới /db, 5 cùng lúc | Không có lỗi | PASS, 100/100 |

## Số liệu đo tốc độ

| Trang | Trung bình | p95 | Chậm nhất | Yêu cầu mỗi giây |
|---|---|---|---|---|
| / | 10 ms | 12 ms | 15 ms | 1002.3 |
| /db | 160 ms | 205 ms | 226 ms | 30.8 |

p95 là mốc mà 95% yêu cầu có thời gian phản hồi bằng hoặc nhanh hơn.

Trang /db chậm hơn vì mỗi lần gọi, app phải lấy mật khẩu từ Secrets Manager, mở kết nối TLS mới tới RDS, rồi ghi và đọc dữ liệu. Có thể cải thiện bằng cách lưu tạm mật khẩu và dùng lại kết nối.

CloudShell chạy trong hạ tầng AWS nên độ trễ thấp hơn so với người dùng truy cập từ Việt Nam.

## Test cảnh báo CloudWatch

- Cho web server chạy lệnh yes trên 2 nhân CPU trong 15 phút, CPU lên gần 100%.
- mtv-web-cpu-high chuyển từ OK sang ALARM lúc 18:01, email cảnh báo tới cùng phút.
- Hết tải, CPU giảm và alarm tự về OK.
- Ảnh: evidence/week3/10 đến 13, evidence/week4/01-dashboard-after-test.png.
