# Kế hoạch chung · §3.2 Phân tích bài báo

Đọc [§3.2 của đề Lab 03](../lab-03-guidelines.pdf#page=2) để nắm sáu mục cần phân tích. Dùng [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf) để đối chiếu phương pháp, thí nghiệm và kết quả. Trong các file giao việc, trang 1 là trang PDF có *Abstract*, in số 11121 ở chân trang.

| Người phụ trách | Phạm vi | File giao việc | File đầu ra |
| --- | --- | --- | --- |
| Bạn 1 · Thuật toán | **Mục 1–3** · Bài toán và phương pháp đề xuất, công trình liên quan, mô hình và lý thuyết | [Hướng dẫn đọc và viết](01-task-method.md) | [Bản phân tích phương pháp](output/01-method-analysis.md) |
| Bạn 2 · Dữ liệu và thực nghiệm | **Mục 4–6** · Chỉ số đánh giá, dữ liệu và thí nghiệm, kết quả và thảo luận | [Hướng dẫn đọc và viết](02-task-experiments.md) | [Bản phân tích thí nghiệm](output/02-experiment-analysis.md) |
| Bạn 3 · Review | **Rà cả mục 1–6** theo đề và PDF bài báo | [Hướng dẫn review](03-task-review.md) | [Checklist và góp ý](output/03-review.md) |

## Cách làm việc

1. Điền tên ba bạn vào cột **Người phụ trách**. Bạn 1 và bạn 2 đọc và viết song song. Mỗi bạn phụ trách trọn ba mục của mình.
2. Bạn 3 có thể đọc đề và các đoạn đối chiếu trước, rồi review từng bản nháp ngay khi có. Khi đã có đủ hai bản, rà lại ký hiệu và kết luận xuyên suốt cả sáu mục.
3. Hai bạn viết sửa phần mình phụ trách. Bạn 3 kiểm tra lại các góp ý quan trọng và cập nhật trạng thái trong file review.

## Quy ước cho đầu ra

- Viết vào đúng file Markdown trong [`output/`](output/). Các file giao việc mô tả phạm vi và chỉ đường đọc PDF.
- Ghi trang, bảng hoặc hình ngay cạnh công thức, số liệu và nhận định quan trọng, ví dụ `(PDF tr. 4, Bảng 2)`. Viết công thức bằng `$...$` hoặc `$$...$$` và giải thích ký hiệu khi dùng lần đầu.
- Phân biệt kết quả tác giả báo cáo với nhận xét của nhóm. Khi so sánh số liệu, ghi rõ dataset, mô hình, số bước dự báo và metric.
- Nếu PDF dẫn sang phụ lục hoặc thiếu chi tiết, ghi đúng thông tin cần xác minh. Đầu ra §3.2 là hai bản phân tích và một file review. Việc triển khai và chạy thực nghiệm thuộc §3.3.
