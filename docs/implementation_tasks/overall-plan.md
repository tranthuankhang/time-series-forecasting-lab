# Kế hoạch chung · §3.3 Triển khai và đánh giá

Đọc trang 3 của đề để nắm năm yêu cầu và Bảng 1–2 của bài báo để xác định dataset và số liệu đối chiếu. Nhóm dùng DLinear từ mã nguồn công khai của tác giả tại commit ghi trong README. Phạm vi dự kiến gồm một lần tái lập trên ETTh1 và một lần đánh giá trên dữ liệu mới. [Đề Lab 03](../assignment-and-paper/lab-03-guidelines.pdf#page=3) · [Bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Cài đặt và chạy](../../README.md#cài-đặt-và-chạy-33)

| Người phụ trách | Phạm vi | File giao việc | File đầu ra |
| --- | --- | --- | --- |
| Khang | **Mục 1 và 5** · Chuẩn bị code, dữ liệu, môi trường, chạy thử và hướng dẫn chạy lại | [Task Khang](Khang-task.md) | [README](../../README.md) và log chạy thử tại `docs/implementation/evidence/setup/` |
| Khánh | **Mục 2** · Giải thích code và luồng thực thi DLinear | [Task Khánh](Khanh-task.md) | [Giải thích code](../implementation/code-walkthrough.md) |
| Danh | **Mục 3 và 4** · Huấn luyện và kiểm thử DLinear trên ETTh1 | [Task Danh](Danh-task.md) | Checkpoint chính thức, [kết quả ETTh1](../implementation/reproduction-etth1.md) và bằng chứng tại `docs/implementation/evidence/etth1/` |
| Nguyên | **Mục 3 và 4** · Chọn, chuẩn bị và đánh giá trên dataset mới | [Task Nguyên](Nguyen-task.md) | [Đánh giá dataset mới](../implementation/evaluation-new-dataset.md) và bằng chứng tại `docs/implementation/evidence/new-dataset/` |

## Cách làm việc

1. Khang chuẩn bị lệnh setup và chạy thử một epoch. Cùng lúc, Khánh đọc code, Danh đọc cấu hình ETTh1 và chuẩn bị bảng đối chiếu, Nguyên chọn dataset ngoài chín bộ trong bài.
2. Khang bàn giao commit, bước cài đã kiểm tra, vị trí CSV, lệnh chạy và log thử. Danh chạy ETTh1 chính thức. Nguyên chạy dữ liệu mới với cấu hình đã chốt cho dữ liệu đó. Khánh đối chiếu mô tả code với lần chạy thực tế.
3. Danh góp ý cho README dựa trên lần chạy ETTh1 chính thức. Danh và Nguyên rà chéo cách chia tập, thang đo, metric và ví dụ lỗi. Nguyên rà phần luồng code của Khánh. Khang cập nhật README theo góp ý rồi cùng nhóm diễn tập.

## Quy ước cho đầu ra

- Mỗi lượt chạy chính thức cần lưu cấu hình, seed, lệnh thực tế, MSE/MAE và ví dụ dự báo so với giá trị thật. Ghi nguồn dữ liệu, cách chia tập và thang đo của metric. Khi quy trình hoặc dataset khác nhau, giải thích vì sao các con số không tương đương trực tiếp.
- Ghi rõ số nào lấy từ bài báo, số nào nhóm đo được. Dùng số ETTh1 ở Bảng 2 để đối chiếu với lần chạy chính thức. Log một epoch dùng làm bằng chứng kiểm tra setup.
- Lưu Markdown tại `docs/implementation/`. Khi đã có kết quả, lưu log và hình được dẫn trong đúng thư mục `evidence/` ghi ở từng task. Ghi link tương đối tới bằng chứng từ file thí nghiệm.
- File hướng dẫn chạy chính thức là README. Nếu cần script do nhóm viết, lưu trong `scripts/` ở gốc repo lab và ghi cách chạy vào README.
