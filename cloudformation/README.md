# CloudFormation

| File | Dựng cái gì |
|---|---|
| mtv-vpc.yaml | Phần mạng: 1 VPC, 6 subnet trên 2 AZ, Internet Gateway, 3 route table, 3 Security Group. NAT Gateway là tùy chọn, mặc định tắt để không tốn tiền |
| mtv-monitoring.yaml | Phần giám sát: 1 SNS topic gửi email, 5 CloudWatch alarm, 1 dashboard |

## Tham số của mtv-vpc.yaml

| Tham số | Mặc định | Ý nghĩa |
|---|---|---|
| NamePrefix | mtv-cfn | Tiền tố tên tài nguyên, để không nhầm với VPC dựng tay |
| ProjectTag | MultiTierVPC | Giá trị tag Project |
| OwnerTag | 24110144 | Giá trị tag Owner |
| EnableNat | false | Chọn true để tạo thêm Elastic IP, NAT Gateway và route cho tầng app |

## Tham số của mtv-monitoring.yaml

| Tham số | Ý nghĩa |
|---|---|
| AlertEmail | Email nhận cảnh báo, nhập lúc tạo stack, không lưu trong file |
| WebInstanceId, AppInstanceId | ID của 2 máy EC2 |
| DbInstanceId | Tên RDS |

## Các alarm

| Alarm | Báo khi |
|---|---|
| mtv-web-cpu-high | CPU web server trung bình 5 phút trên 60% |
| mtv-app-cpu-high | CPU app server trung bình 5 phút trên 60% |
| mtv-web-status-failed | Web server không qua status check |
| mtv-db-cpu-high | CPU RDS trung bình 5 phút trên 60% |
| mtv-db-storage-low | Ổ đĩa RDS còn trống dưới 2 GiB |

## Cách chạy

1. Vào CloudFormation, chọn Create stack, With new resources.
2. Upload file template, đặt Stack name (mtv-vpc-cfn hoặc mtv-monitoring).
3. Kiểm tra tham số, bấm Next tới cuối rồi Submit.
4. Dùng xong thì bấm Delete stack để xóa toàn bộ.

## Kết quả chạy thử mtv-vpc.yaml

Ngày 22/12/2026, us-east-1, EnableNat là false: CREATE_COMPLETE với 22 tài nguyên, sau đó đã xóa stack. Ảnh minh chứng 03 đến 08 nằm trong evidence/week3.