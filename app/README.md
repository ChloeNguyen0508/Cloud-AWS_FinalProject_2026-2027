# Code ứng dụng

| File | Chạy trên | Nội dung |
|---|---|---|
| app.py | App server | App Flask port 8080. Trang / hiện thông tin, /health kiểm tra app, /db đọc ghi RDS |
| mtv-app.service | App server | Cho app tự chạy khi bật máy (systemd) |
| nginx-mtv.conf | Web server | Nginx nhận port 80, chuyển yêu cầu sang app server port 8080 |

## Kết nối database

- App lấy username và password RDS từ AWS Secrets Manager lúc chạy, code không chứa mật khẩu.
- Kết nối tới RDS được mã hóa bằng TLS.
- Địa chỉ RDS và mã secret nằm trong file /opt/mtv-app/app.env trên app server, không đưa lên GitHub.