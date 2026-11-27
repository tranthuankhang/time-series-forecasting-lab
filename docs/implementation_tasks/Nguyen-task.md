# Giao việc · Nguyên · Đánh giá DLinear trên dữ liệu mới

| Người phụ trách | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Nguyên | **Mục 3 và 4 của §3.3** · Chọn, chuẩn bị, chạy và phân tích dữ liệu mới | Danh | [evaluation-new-dataset.md](../implementation/evaluation-new-dataset.md) và bằng chứng tại `docs/implementation/evidence/new-dataset/` |

## Tổng quan

Đề xuất một bộ chuỗi thời gian ngoài chín bộ trong Bảng 1. Chốt với nhóm nguồn dữ liệu, biến dự báo, tần suất lấy mẫu và số bước dự báo. Ghi rõ số bước tương ứng với bao nhiêu thời gian thực trên bộ mới. [Đề Lab 03, §3.3](../assignment-and-paper/lab-03-guidelines.pdf#page=3) · [Bảng 1, trang 4](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

| Bước | Việc cần làm | Ghi gì vào đầu ra |
| --- | --- | --- |
| **1. Chọn dữ liệu** | Kiểm tra nguồn có tải được, cột thời gian, số quan sát, các biến số và tần suất đủ để tạo cửa sổ train, validation và test. | Tên, link nguồn, quy mô, tần suất, biến cần dự báo và lý do chọn. |
| **2. Chuẩn bị và chạy** | Sắp xếp thời gian, xử lý bản ghi thiếu hoặc trùng nếu có. Ưu tiên dùng loader `custom` của tác giả khi phù hợp. Chia theo thời gian, fit scaler trên train và giữ tập test cho đánh giá cuối. Chọn cửa sổ đầu vào, horizon và số biến phù hợp. | Cách tạo CSV, mốc hoặc tỷ lệ chia, lệnh, seed và những phần đã điều chỉnh. Nếu viết script chuyển đổi CSV, lưu trong `scripts/` và dẫn lệnh. |
| **3. Phân tích kết quả** | Tính MSE/MAE trên test và xem ví dụ dự báo tốt hoặc sai rõ. | Bảng kết quả thực đo, thang đo, log và hình dự báo so với thực tế. Giải thích giới hạn khi đối chiếu với ETTh1 nếu bộ dữ liệu hoặc quy trình khác nhau. |

Bàn giao lệnh, nguồn tải và vị trí bằng chứng cho Khang. Rà chéo tài liệu ETTh1 của Danh và luồng code của Khánh. [Kế hoạch chung](overall-plan.md)
