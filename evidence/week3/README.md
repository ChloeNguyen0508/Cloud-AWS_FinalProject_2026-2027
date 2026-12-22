# Minh chứng Week 3

| Ảnh | Nội dung |
|---|---|
| 00-app-rt-clean.png | mtv-app-rt chỉ còn route local, không còn route tới NAT đã xóa |
| 01-db-subnet-group-tags.png | Tag Project và Owner của DB subnet group |
| 02-rds-tags.png | Tag Project và Owner của RDS |
| 03-cfn-parameters.png | Tham số khi tạo stack mtv-vpc-cfn, NAT tắt |
| 04-cfn-complete.png | Stack mtv-vpc-cfn đạt CREATE_COMPLETE |
| 05-cfn-resources.png | 22 tài nguyên do CloudFormation tạo |
| 06-cfn-resource-map.png | VPC mới có 6 subnet, chỉ route table public ra Internet Gateway |
| 07-cfn-sg.png | 3 Security Group do CloudFormation tạo |
| 08-cfn-deleted.png | Đã xóa stack chạy thử |
| 09-monitoring-stack.png | Stack mtv-monitoring: SNS topic, 5 alarm, dashboard |
| 10-cpu-load.png | Cho web server chạy nặng, 2 tiến trình yes dùng gần 100% CPU |
| 11-alarm-list.png | mtv-web-cpu-high chuyển sang In alarm |
| 12-alarm-cpu.png | Biểu đồ CPU vượt ngưỡng 60% |
| 13-alarm-email.png | Email cảnh báo gửi qua SNS |
| 14-dashboard.png | Dashboard mtv-dashboard lúc đang có cảnh báo |
| 15-app-rt-nat.png | mtv-app-rt có route ra NAT để test tích hợp |
| 16-browser-db.png | Trình duyệt đi qua đủ 3 tầng, ghi và đọc được RDS |
| 17-security-check.png | Kết quả rà soát bảo mật bằng AWS CLI |
| 18-budget.png | Chi phí Learner Lab sau Week 3 |
