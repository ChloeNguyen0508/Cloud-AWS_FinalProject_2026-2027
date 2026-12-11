Ảnh minh chứng Tuần 1.
# Minh chứng Week 1 (10/12 - 11/12)

Region: us-east-1 (N. Virginia)

| Ảnh | Nội dung minh chứng |
|---|---|
| 00-console.png | Đăng nhập AWS Console qua Learner Lab, Region N. Virginia |
| 01-vpc-create.png | Form tạo VPC mtv-vpc, CIDR 10.0.0.0/16, tag Project và Owner |
| 02-vpc-details.png | VPC đã tạo, trạng thái Available, bật DNS hostnames và DNS resolution |
| 03-vpc-tags.png | Tag của VPC: Name, Project, Owner |
| 04-subnets.png | 6 subnet chia 3 tầng (public, app, db) trên 2 AZ us-east-1a và us-east-1b |
| 05-subnet-tags.png | Tag của subnet mtv-app-a |
| 06-public-ip.png | Bật auto-assign public IPv4 cho public subnet |
| 07-igw.png | Internet Gateway mtv-igw đã gắn (Attached) vào mtv-vpc |
| 08-public-rt-routes.png | mtv-public-rt có route local và route 0.0.0.0/0 ra Internet Gateway |
| 09-public-rt-assoc.png | mtv-public-rt gắn với mtv-public-a và mtv-public-b |
| 10-app-rt-assoc.png | mtv-app-rt gắn với mtv-app-a và mtv-app-b |
| 11-db-rt-assoc.png | mtv-db-rt gắn với mtv-db-a và mtv-db-b |
| 12-route-tables.png | Tổng quan 3 route table, mỗi bảng gắn 2 subnet |
| 13-labrole.png | LabRole có sẵn, có LabInstanceProfile và quyền AmazonSSMManagedInstanceCore |
| 14-budget.png | Budget Learner Lab cuối Week 1: đã dùng $0 trên $50 |