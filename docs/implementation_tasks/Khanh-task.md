# Giao việc · Khánh · Hiểu và giải thích code DLinear

| Người phụ trách | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Khánh | **Mục 2 của §3.3** · Dữ liệu, mô hình, huấn luyện và dự báo | Nguyên | [code-walkthrough.md](../implementation/code-walkthrough.md) |

## Tổng quan

Giải thích một lượt chạy DLinear trên ETTh1 từ lệnh đến MSE/MAE. Có thể đọc code song song với lúc Khang setup. Sau khi có log, đối chiếu lại các bước với lần chạy thật. [Đề Lab 03, §3.3](../assignment-and-paper/lab-03-guidelines.pdf#page=3) · [Phân tích phương pháp §3.2](../analysis/01-method-analysis.md)

| Phần | Đọc ở đâu trong repo tác giả | Viết gì vào đầu ra |
| --- | --- | --- |
| **1. Điểm vào** | `run_longExp.py`, lệnh ETTh1 trong README | Các tham số cần hiểu, thứ tự gọi `train()` rồi `test()`. |
| **2. Dữ liệu và cửa sổ** | `data_provider/data_factory.py` và `Dataset_ETT_hour` trong `data_provider/data_loader.py` | Đọc CSV, chia tập theo thời gian, fit scaler trên tập train, cắt cửa sổ. Với cấu hình ETTh1, cho thấy đầu vào 336 bước × 7 biến và mục tiêu 96 bước × 7 biến. |
| **3. DLinear** | `models/DLinear.py` và mô tả DLinear ở trang 4–5 của bài | Cách trung bình trượt tách xu hướng và phần dư, cách hai nhánh tuyến tính dự báo, cách cộng để tạo đầu ra. Ghi kích thước các tensor chính. |
| **4. Huấn luyện và kiểm thử** | `exp/exp_main.py`, `utils/tools.py` và `utils/metrics.py` | MSE loss, Adam, early stopping, checkpoint theo validation, cách đặt dự báo cạnh mục tiêu test và tính MSE/MAE. |

Mỗi phần dẫn tới file và tên hàm đã đọc. Dùng một ví dụ cụ thể từ lượt chạy để người đọc thấy dữ liệu qua từng bước. [Bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)
