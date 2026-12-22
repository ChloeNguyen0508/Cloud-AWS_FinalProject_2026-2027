# Rà soát bảo mật (Week 3)

Kiểm tra ngày 22/12/2026 trên mtv-vpc, us-east-1, bằng lệnh AWS CLI trong CloudShell. Kết quả lệnh ở evidence/week3/17-security-check.png.

| Hạng mục | Kết quả | Đánh giá |
|---|---|---|
| Cổng quản trị | Không Security Group nào mở port 22, vào máy bằng SSM Session Manager | Đạt |
| mtv-web-sg | Chỉ nhận port 80 từ Internet | Đạt |
| mtv-app-sg | Chỉ nhận port 8080 từ mtv-web-sg | Đạt |
| mtv-db-sg | Chỉ nhận port 3306 từ mtv-app-sg | Đạt |
| IP public | Chỉ web server có, app server không có | Đạt |
| Key pair | 2 máy EC2 không gắn key pair | Đạt |
| IMDSv2 | Bắt buộc trên cả 2 máy EC2 (required) | Đạt |
| RDS | Không public, ổ đĩa đã mã hóa | Đạt |
| Mật khẩu RDS | RDS quản lý trong Secrets Manager, không có trong code hay GitHub | Đạt |
| Đường truyền tới RDS | App kết nối bằng TLS và có kiểm tra chứng chỉ | Đạt |
| Tag | VPC, subnet, RDS, DB subnet group có Project và Owner | Đạt |
| Ổ đĩa EC2 | 2 ổ EBS chưa mã hóa | Chưa đạt |
| Trang web | Đang chạy HTTP, chưa có HTTPS | Chưa đạt |

## Điểm chưa đạt và cách khắc phục

- Ổ EBS chưa mã hóa: lúc tạo EC2 chưa bật tùy chọn mã hóa, mà ổ đã tạo thì không bật trực tiếp được. Cách sửa là chụp snapshot, sao chép snapshot có bật mã hóa, tạo ổ mới rồi thay ổ cũ. Hai máy này không lưu dữ liệu người dùng hay mật khẩu, dữ liệu nằm ở RDS đã mã hóa, nên rủi ro thấp. Khi dựng lại máy sẽ bật mã hóa ngay từ đầu.
- Chưa có HTTPS: cần tên miền và chứng chỉ, thường làm bằng Application Load Balancer với AWS Certificate Manager. Phần này nằm ngoài phạm vi đề, trang demo không nhận thông tin nhạy cảm của người dùng.
