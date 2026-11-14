# Rà soát bài phân tích · §3.2

| Người phụ trách | Phạm vi | File đầu ra |
| --- | --- | --- |
| Nguyên | **Rà mục 1–3** trong [bản của Khánh](output/01-method-analysis.md) | [output/03-review.md](output/03-review.md) |
| Khang | **Rà mục 4–6** trong [bản của Danh](output/02-experiment-analysis.md) | [output/03-review.md](output/03-review.md) |

## Tổng quan

Mỗi người rà bản nháp được giao khi có, đối chiếu từng yêu cầu trong [§3.2 của đề Lab 03](../lab-03-guidelines.pdf#page=2) với [PDF bài AAAI](../zeng-et-al-2023-ltsf-linear.pdf) và các nguồn được dẫn trong task của người viết.

## Mục 1–3 · Nguyên

| Mục rà soát | Nguồn đối chiếu | Điều cần kiểm tra |
| --- | --- | --- |
| **1. Bài toán và phương pháp đề xuất** | **Tr. 1–2:** *Abstract*, *Introduction* và *Preliminaries*. **Tr. 3:** hai đoạn trước và sau Hình 2. | Có định nghĩa bài toán, phân biệt IMS/DMS, mô tả ý tưởng LTSF-Linear và giải thích điểm khác so với các cách dự báo được bài báo xét. |
| **2. Công trình liên quan** | **Tr. 1:** mở đầu *Introduction*. **Tr. 2–3:** *Transformer-Based LTSF Solutions* và Hình 1. **Tr. 4–5:** Bảng 2 và *Compared methods*. | Có tóm tắt công trình trước đó, ý tưởng chính của bốn Transformer đối chứng và cách Closest Repeat dự báo. Kiểm tra danh sách đối chứng theo Bảng 2. |
| **3. Mô hình và lý thuyết** | **Tr. 2:** *Preliminaries*. **Cuối tr. 3–đầu tr. 5:** Hình 2 và phần mô hình dưới Bảng 2. **Nguồn bổ sung:** B.2 và các đoạn mã huấn luyện trong [task Khánh](Khanh-task.md#đọc-đúng-đoạn-theo-từng-mục). | Có kích thước đầu vào/ra, công thức chiếu theo thời gian, trọng số dùng chung giữa các biến và luồng của ba biến thể. Kiểm tra MSE loss trên $T$ bước và Adam được dẫn từ mã tác giả. |

## Mục 4–6 · Khang

| Mục rà soát | Nguồn đối chiếu | Điều cần kiểm tra |
| --- | --- | --- |
| **4. Chỉ số đánh giá** | **Tr. 4–5:** chú thích Bảng 2 và đoạn *Evaluation metric*. Đối chiếu mã tính metric được dẫn trong [task Danh](Danh-task.md#đọc-đúng-đoạn-theo-từng-mục). | Có công thức, phạm vi lấy trung bình, ý nghĩa, lý do phù hợp và hướng tốt hơn của MSE/MAE. |
| **5. Dữ liệu và thí nghiệm** | **Tr. 4–5:** Bảng 1–2 và *Experimental Settings*. **Tr. 7:** thiết lập của Bảng 8. Đối chiếu [phụ lục và mã tác giả](Danh-task.md#nguồn-bổ-sung-cho-mục-5). | Có nguồn và quy mô của chín bộ dữ liệu, tần suất ETTm kèm ghi chú chênh lệch, tiền xử lý, cách chia và vai trò của train/validation/test, siêu tham số và môi trường. Kiểm tra phạm vi của các cấu hình mặc định, nguồn kết quả theo dấu `*` và việc gắn Titan Xp với phép đo Bảng 8. |
| **6. Kết quả và thảo luận** | **Tr. 4–5:** Bảng 2, *Comparison with Transformers* và Hình 3. **Tr. 7:** *Conclusion and Future Work*. | Có kết quả chính, so sánh với baseline, điểm mạnh, giới hạn và vấn đề còn mở. Kiểm tra cùng dataset, horizon và metric. Nếu bản nháp dùng Hình 3 hoặc hàng ILI $T=24$, kiểm tra các chênh lệch đã ghi trong task Danh. Đối chiếu số liệu ablation khi bản nháp có dùng. |

## Cách ghi góp ý

- Trong [file review](output/03-review.md), cập nhật trạng thái **Chưa rà**, **Cần sửa** hoặc **Đạt** cho các mục mình phụ trách.
- Với mỗi góp ý, ghi đoạn cần sửa, lý do, căn cứ trong PDF và đề xuất sửa. Ưu tiên lỗi ảnh hưởng đến cách hiểu mô hình, tính đúng của số liệu hoặc kết luận.
- Gửi góp ý cho người sở hữu mục đó. Khi họ cập nhật bản nháp, xác nhận những góp ý quan trọng đã được xử lý rồi cập nhật trạng thái.
