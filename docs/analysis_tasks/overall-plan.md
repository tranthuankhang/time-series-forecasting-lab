# Kế hoạch chung · §3.2 Phân tích bài báo

Đọc [§3.2 của đề Lab 03](../assignment-and-paper/lab-03-guidelines.pdf#page=2) để nắm sáu mục cần phân tích. Dùng [PDF bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf) để đối chiếu phương pháp, thí nghiệm và kết quả. Trong các file giao việc, trang 1 là trang PDF có *Abstract*, in số 11121 ở chân trang.

| Người phụ trách | Phạm vi | File giao việc | File đầu ra |
| --- | --- | --- | --- |
| Khánh | **Viết mục 1–3** · Bài toán và phương pháp đề xuất, công trình liên quan, mô hình và lý thuyết | [Hướng dẫn đọc và viết](Khanh-task.md) | [Bản phân tích phương pháp](../analysis/01-method-analysis.md) |
| Danh | **Viết mục 4–6** · Chỉ số đánh giá, dữ liệu và thí nghiệm, kết quả và thảo luận | [Hướng dẫn đọc và viết](Danh-task.md) | [Bản phân tích thí nghiệm](../analysis/02-experiment-analysis.md) |
| Nguyên | **Rà mục 1–3** của Khánh | [Hướng dẫn rà soát mục 1–3](Nguyen-Khang-task.md#mục-13--nguyên) | [Checklist và góp ý](../analysis/03-review.md) |
| Khang | **Rà mục 4–6** của Danh | [Hướng dẫn rà soát mục 4–6](Nguyen-Khang-task.md#mục-46--khang) | [Checklist và góp ý](../analysis/03-review.md) |

## Cách làm việc

1. Khánh và Danh đọc và viết song song. Mỗi người phụ trách trọn ba mục của mình.
2. Nguyên rà bản nháp của Khánh khi có. Khang rà bản nháp của Danh. Cả hai ghi góp ý và trạng thái vào file review theo mục mình phụ trách.
3. Khánh và Danh sửa theo góp ý. Người rà soát kiểm tra lại các mục mình phụ trách và cập nhật trạng thái.

## Quy ước cho đầu ra

- Viết vào đúng file Markdown trong [`docs/analysis/`](../analysis/). Mỗi mục cần trả lời đầy đủ các ý tương ứng trong §3.2. Các file giao việc chỉ rõ đoạn cần đọc và nội dung cần viết.
- Ghi trang, bảng hoặc hình ngay cạnh công thức, số liệu và nhận định quan trọng, ví dụ `(PDF tr. 4, Bảng 2)`. Viết công thức bằng `$...$` hoặc `$$...$$` và giải thích ký hiệu khi dùng lần đầu.
- Phân biệt kết quả tác giả báo cáo với nhận xét của nhóm. Khi so sánh số liệu, ghi rõ dataset, mô hình, số bước dự báo và metric.
- Lấy số liệu kết quả chính từ bài AAAI trong repo. Dẫn phụ lục arXiv v3 hoặc mã tác giả cho các chi tiết tương ứng về mô hình, dữ liệu và thiết lập. Ghi rõ nguồn của từng chi tiết và những điểm còn thiếu hoặc bất nhất sau khi đối chiếu. [Phụ lục B](https://arxiv.org/pdf/2205.13504v3#page=9) · [Mã tác giả](https://github.com/cure-lab/LTSF-Linear)
- Đầu ra §3.2 là hai bản phân tích và một file review. Việc triển khai và chạy thực nghiệm thuộc §3.3.
