# Minh chứng Week 2

| Ảnh | Nội dung |
|---|---|
| 00-web-sg.png | mtv-web-sg: cho phép HTTP 80 từ 0.0.0.0/0 |
| 01-app-sg.png | mtv-app-sg: cho phép TCP 8080 từ mtv-web-sg |
| 02-db-sg.png | mtv-db-sg: cho phép MySQL 3306 từ mtv-app-sg |
| 03-sg-list.png | Danh sách 3 Security Group trong mtv-vpc |
| 04-web-server.png | mtv-web-server ở mtv-public-a, có IP public |
| 05-nat-gateway.png | mtv-nat-a ở mtv-public-a, trạng thái Available |
| 06-app-rt-nat.png | mtv-app-rt có route 0.0.0.0/0 ra NAT |
| 07-app-server.png | mtv-app-server ở mtv-app-a, không có IP public |
| 08-ssm-web.png | Vào web server bằng SSM, ra Internet bằng IP public của máy |
| 09-ssm-app.png | Vào app server bằng SSM, ra Internet bằng IP của NAT |
| 10-app-running.png | App Flask chạy trên app server, port 8080 |
| 11-web-nginx.png | Web server gọi được app server, trực tiếp và qua Nginx |
| 12-web-browser.png | Mở trang web từ trình duyệt qua web server |
| 13-nat-deleted.png | Đã xóa NAT Gateway cuối buổi |
| 14-eip-released.png | Đã trả Elastic IP |
| 15-ec2-stopped.png | Đã dừng 2 máy EC2 |
| 16-db-subnet-group.png | DB subnet group gồm 2 subnet ở 2 AZ |
| 17-rds-mysql.png | RDS mtv-db: private, gắn mtv-db-sg |
| 18-rds-config.png | RDS db.t3.micro, Single-AZ, đã mã hóa, mật khẩu trong Secrets Manager |
| 19-app-db-ok.png | App server kết nối được RDS cổng 3306, đọc ghi thành công |
| 20-web-db-blocked.png | Web server bị Security Group chặn khỏi cổng 3306 |
| 21-browser-db.png | Trình duyệt đi qua đủ 3 tầng, số lượt truy cập tăng dần |
| 22-rds-stopped.png | Đã dừng RDS cuối buổi |
| 23-budget.png | Chi phí Learner Lab sau Week 2 |
| 24-nacl-default.png | NACL mặc định của mtv-vpc, rule 100 cho phép tất cả |