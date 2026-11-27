# Giao việc · Khang · Chuẩn bị môi trường và chạy thử

| Người phụ trách | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Khang | **Mục 1 và 5 của §3.3** · Chuẩn bị code, chạy thử và hướng dẫn chạy lại | Danh | [README](../../README.md) và log tại `docs/implementation/evidence/setup/etth1-smoke.log` |

## Tổng quan

Chạy ETTh1 một epoch để kiểm tra môi trường, dữ liệu và luồng từ huấn luyện đến tính MSE/MAE trên test. Bàn giao README và log kiểm tra cho nhóm. Danh dùng hướng dẫn này để chạy thí nghiệm ETTh1 chính thức và đối chiếu với bài báo. [Đề Lab 03, §3.3](../assignment-and-paper/lab-03-guidelines.pdf#page=3) · [Hướng dẫn cài đặt](../../README.md#cài-đặt-và-chạy-33) · [Task Danh](Danh-task.md)

| Bước | Làm gì | Ghi gì vào đầu ra |
| --- | --- | --- |
| **1. Xác nhận mã nguồn** | Kiểm tra URL repo tác giả và commit đang dùng. | URL, mã commit đầy đủ và lệnh lấy đúng bản code. |
| **2. Tạo môi trường ảo** | Mở terminal đã có Conda, tạo env `LTSF_Linear` và cài từ `requirements.txt` ở gốc repo tác giả. Xác nhận Python và PyTorch trong env. | Lệnh cài thực tế, phiên bản Python và các thư viện từ `python -m pip freeze`, hệ điều hành và CPU/GPU dùng để chạy. Ghi lại cách xử lý nếu cấu hình gốc cần điều chỉnh. |
| **3. Kiểm tra một lượt chạy** | Đặt `ETTh1.csv` vào `LTSF-Linear/dataset/`, chạy cấu hình một epoch trong README và xác nhận bước test hoàn tất. | Nguồn CSV, lệnh đã dùng, tên lần chạy và log có MSE/MAE. |
| **4. Kiểm chứng và demo** | Lấy góp ý của Danh khi Danh dùng README để chạy ETTh1 chính thức. Sau đó cập nhật hướng dẫn cho cả ETTh1 và dataset mới. | Cách chạy từng thí nghiệm, seed, siêu tham số, nơi xem metric, log và hình. |

Bàn giao cho Danh và Nguyên sau khi có log chạy thử. Trong buổi demo, cả nhóm cần lần được từ lệnh đến checkpoint và kết quả test. [Kế hoạch chung](overall-plan.md)
