# Giao việc · Danh · Tái lập kết quả DLinear trên ETTh1

| Người phụ trách | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Danh | **Mục 3 và 4 của §3.3** · Huấn luyện DLinear, kiểm thử và đối chiếu kết quả ETTh1 | Nguyên | Checkpoint của lần chạy chính thức, [reproduction-etth1.md](../implementation/reproduction-etth1.md) và bằng chứng tại `docs/implementation/evidence/etth1/` |

## Tổng quan

Tiếp nhận lệnh và log kiểm tra một epoch từ Khang. Dùng hướng dẫn trong README để chạy ETTh1 chính thức theo lịch huấn luyện gốc. Đối chiếu MSE/MAE từ lần chạy chính thức với Bảng 2 cho DLinear đa biến trên ETTh1, horizon 96. Báo Khang nếu bước nào trong README cần bổ sung. [Lệnh chạy](../../README.md#tải-etth1-và-kiểm-tra-một-lượt-chạy) · [Bảng 2, trang 4](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

| Bước | Việc cần làm | Ghi gì vào đầu ra |
| --- | --- | --- |
| **1. Chuẩn bị** | Dùng đúng commit, `ETTh1.csv` và hướng dẫn môi trường của nhóm. Kiểm tra luồng chia train/validation/test và cách chuẩn hóa. | Nguồn dữ liệu, cấu hình, lệnh, seed, thang đo và cách tránh rò rỉ dữ liệu. |
| **2. Huấn luyện và kiểm thử chính thức** | Dùng mã mô hình `models/DLinear.py` có sẵn. Chạy với `--is_training 1`, 336 bước nhìn lại, 96 bước dự báo, 7 biến, batch size 32 và learning rate 0.005. Dùng lịch huấn luyện gốc trong README. Kiểm tra checkpoint đã tạo và lấy MSE/MAE trên tập test. | Ghi đường dẫn checkpoint, log lần chạy và bảng đối chiếu với **MSE 0.375, MAE 0.399** của bài báo. Ghi sai lệch và khác biệt quan sát được. Nếu chỉ làm được phép đánh giá tương đương, trình bày lý do và điều kiện so sánh. |
| **3. Phân tích lỗi** | Lấy ví dụ dự báo và giá trị thật trên test, rồi xem mô hình làm tốt hoặc sai ở đâu. | Hình có tên biến, số bước, thang đo và nhận xét. Dẫn hình và log từ file Markdown. |

## File sinh ra khi chạy

- `LTSF-Linear/checkpoints/<tên-lần-chạy>/checkpoint.pth` chứa trọng số được lưu theo kết quả validation. Code nạp lại checkpoint đó trước khi tính kết quả test.
- `LTSF-Linear/result.txt` ghi MSE/MAE theo lần chạy. `LTSF-Linear/results/<tên-lần-chạy>/pred.npy` chứa dự báo trên test.
- Trong file Markdown, ghi tên lần chạy và đường dẫn checkpoint chính thức. Giữ checkpoint trên máy chạy để demo hoặc kiểm thử lại. Lưu log và hình được trích dẫn vào thư mục bằng chứng của ETTh1.

Bàn giao lệnh chính thức, vị trí checkpoint và log cho Khang để cập nhật README. Rà chéo tài liệu dataset mới của Nguyên theo quy ước chung. [Kế hoạch chung](overall-plan.md)
