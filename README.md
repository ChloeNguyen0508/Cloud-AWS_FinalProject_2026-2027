# Designing a Multi-Tier VPC (Public/Private Subnets) for a Three-Tier Web Application

- Đồ án cuối kỳ môn Cloud Computing, HK1, đợt 2, 2026-2027
- Sinh viên thực hiện: Nguyễn Huỳnh Minh Tuyết, MSSV 24110144
- GVHD: Huỳnh Xuân Phụng
- Region: us-east-1 (AWS Academy Learner Lab)

## Giới thiệu

Đồ án dựng một VPC có public subnet và private subnet trên 2 Availability Zone, chạy ứng dụng web 3 tầng. Người dùng chỉ truy cập được web server. App server và database nằm trong private subnet.

![Sơ đồ kiến trúc](docs/architecture-v3.png)

## Các tầng

| Tầng | Tài nguyên | Subnet | Security Group cho phép |
|---|---|---|---|
| Web | EC2 t3.micro, Nginx | 10.0.1.0/24 (public) | Port 80 từ Internet |
| App | EC2 t3.micro, Flask | 10.0.11.0/24 (private) | Port 8080 từ mtv-web-sg |
| Database | RDS MySQL db.t3.micro | 10.0.21.0/24 (private) | Port 3306 từ mtv-app-sg |

AZ us-east-1b có 3 subnet dự phòng: 10.0.2.0/24, 10.0.12.0/24, 10.0.22.0/24.

## Bảo mật

- Không mở port 22, vào máy bằng SSM Session Manager.
- Mật khẩu RDS nằm trong Secrets Manager, không có trong code.
- RDS không public, ổ đĩa đã mã hóa, app kết nối bằng TLS.
- Điểm chưa đạt và cách khắc phục: [docs/security-review.md](docs/security-review.md)

## Kết quả

- CloudFormation dựng lại phần mạng: 22 tài nguyên, CREATE_COMPLETE.
- Kịch bản test: 9/9 PASS, chi tiết ở [docs/test-report.md](docs/test-report.md).
- CloudWatch: 5 alarm, 1 dashboard, đã thử cảnh báo CPU và nhận được email.
- Chi phí từ 10/12 đến 31/12/2026: $3.56 trên $50, chưa trừ credit.
- Video demo: [xem trên Google Drive](https://drive.google.com/file/d/1mv_TZ77OedQAqivpwyePVhun8cbFOwRA/view)

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| app/ | Code app server và cấu hình Nginx |
| cloudformation/ | Template dựng VPC và template giám sát |
| docs/ | Sơ đồ, so sánh SG và NACL, rà soát bảo mật, kết quả test |
| tests/ | Kịch bản test tự động |
| evidence/ | Ảnh minh chứng theo từng tuần |

## Cách chạy

1. Dựng phần mạng và giám sát: xem [cloudformation/README.md](cloudformation/README.md).
2. Cài ứng dụng: xem [app/README.md](app/README.md).
3. Chạy test: python3 tests/run-tests.py <IP public của web server>

NAT Gateway chỉ tạo khi cần và xóa ngay sau khi dùng để tiết kiệm chi phí.

## Sử dụng AI

Sinh viên có dùng Claude để hỗ trợ hướng dẫn, viết code và soạn tài liệu. Chi tiết từng phần nằm trong báo cáo hằng tuần.