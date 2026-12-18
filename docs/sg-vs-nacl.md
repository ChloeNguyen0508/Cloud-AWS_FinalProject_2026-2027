# So sánh Security Group và Network ACL

| Tiêu chí | Security Group (SG) | Network ACL (NACL) |
|---|---|---|
| Gắn vào đâu | Từng tài nguyên (EC2, RDS) | Cả subnet, mọi máy trong subnet đều chịu |
| Có nhớ kết nối không | Có (stateful). Cho vào thì câu trả lời tự được đi ra | Không (stateless). Phải mở cả chiều vào lẫn chiều ra |
| Loại luật | Chỉ có luật cho phép (Allow) | Có cả cho phép (Allow) và từ chối (Deny) |
| Cách xét luật | Xét tất cả luật, khớp một luật là cho qua | Xét theo số thứ tự từ nhỏ tới lớn, khớp luật đầu tiên thì dừng |
| Nguồn trong luật | Dải IP hoặc một Security Group khác | Chỉ dải IP |
| Mặc định | SG mới: chặn hết chiều vào, cho hết chiều ra | NACL mặc định của VPC: cho hết. NACL tự tạo: chặn hết |
| Chiều trả về | Không cần mở thêm | Phải mở cổng tạm (ephemeral port, 1024 đến 65535) |

## Áp dụng trong đồ án

Security Group là lớp bảo vệ chính, xếp thành chuỗi:

| Security Group | Gắn vào | Cho phép vào |
|---|---|---|
| mtv-web-sg | mtv-web-server | Port 80 từ 0.0.0.0/0 |
| mtv-app-sg | mtv-app-server | Port 8080 từ mtv-web-sg |
| mtv-db-sg | RDS mtv-db | Port 3306 từ mtv-app-sg |

- Không Security Group nào mở port 22. Vào máy bằng SSM Session Manager.
- NACL giữ mặc định của mtv-vpc (rule 100 cho phép tất cả), xem ảnh evidence/week2/24-nacl-default.png.
- Kết quả kiểm tra: app server kết nối được RDS port 3306, web server bị chặn (ảnh 19 và 20 trong evidence/week2).

## Vì sao chọn Security Group làm lớp chính

- Dùng được SG khác làm nguồn, nên luật vẫn đúng khi máy đổi IP.
- Stateful nên không phải mở cổng tạm cho chiều trả về, ít luật và ít sai hơn.
- NACL hợp khi cần chặn cả subnet hoặc chặn hẳn một IP xấu, vì Security Group không có luật Deny.