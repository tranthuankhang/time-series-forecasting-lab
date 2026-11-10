# Giao việc · Bạn 3 · Review cả sáu mục

| Người phụ trách | Phạm vi | File đầu ra |
| --- | --- | --- |
| Bạn 3 · Review | **Rà mục 1–6 của §3.2** · Độ đầy đủ, độ chính xác, căn cứ và tính nhất quán | [output/03-review.md](output/03-review.md) |

## Tổng quan

Đọc [§3.2 của đề Lab 03](../lab-03-guidelines.pdf#page=2) và đối chiếu hai bản nháp [mục 1–3](output/01-method-analysis.md) và [mục 4–6](output/02-experiment-analysis.md) với [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf). Review từng bản ngay khi nhận được, sau đó rà lại những chỗ hai bản dùng chung thuật ngữ hoặc đưa ra kết luận liên quan.

## Đọc đúng đoạn để đối chiếu

| Mục rà soát | Vị trí trong PDF bài báo | Điều cần kiểm tra |
| --- | --- | --- |
| **1. Bài toán và phương pháp đề xuất** | **Tr. 1–2:** *Abstract*, *Introduction* và *Preliminaries*, dừng trước *Transformer-Based LTSF Solutions*. **Tr. 3:** đoạn mở đầu mục *An Embarrassingly Simple Baseline for LTSF*. | Câu hỏi nghiên cứu, phân biệt IMS/DMS và vai trò của LTSF-Linear. |
| **2. Công trình liên quan** | **Tr. 2–3:** từ *Transformer-Based LTSF Solutions* đến mục baseline tuyến tính, gồm Hình 1. **Tr. 5:** *Compared methods*. | Mô hình được nhắc trong phần tổng quan và mô hình thực sự được đối chứng. |
| **3. Mô hình và lý thuyết** | **Tr. 2:** ký hiệu ở *Preliminaries*. **Cuối tr. 3–đầu tr. 5:** từ mục baseline tuyến tính, qua Hình 2 và đoạn dưới Bảng 2, đến ngay trước *Experiments*. | Đầu vào, đầu ra, công thức, thứ tự xử lý của DLinear/NLinear và căn cứ cho mọi nhận định về training loss. |
| **4. Chỉ số đánh giá** | **Tr. 5:** đoạn *Evaluation metric*. **Tr. 4:** tiêu đề và chú thích Bảng 2. | Công thức, ý nghĩa và hướng tốt hơn của MSE/MAE. |
| **5. Dữ liệu và thí nghiệm** | **Tr. 4:** Bảng 1 và chú thích Bảng 2. **Tr. 5:** *Experimental Settings*, dừng trước *Comparison with Transformers*. **Tr. 7:** Bảng 8 nếu bản nháp có số liệu hiệu năng. | Số liệu dataset, nguồn kết quả, điều kiện thí nghiệm và chi tiết nào còn thiếu trong PDF. |
| **6. Kết quả và thảo luận** | **Tr. 4–5:** Bảng 2, *Comparison with Transformers* và Hình 3. **Tr. 6–7:** đoạn *How effective are different embedding strategies?* và Bảng 6. **Tr. 7:** *Conclusion and Future Work*. | So đúng dataset, horizon và metric. Đối chiếu số ablation và phạm vi kết luận. Nếu bản nháp dùng Hình 3, kiểm tra chênh lệch horizon giữa chú thích và đoạn văn. |

## Cách ghi góp ý

- Trong [file review](output/03-review.md), đánh dấu từng mục là **Chưa rà**, **Cần sửa** hoặc **Đạt** sau khi đối chiếu.
- Với mỗi góp ý, ghi đoạn cần sửa, lý do, căn cứ trong PDF và đề xuất sửa. Ưu tiên lỗi ảnh hưởng đến cách hiểu mô hình, tính đúng của số liệu hoặc kết luận.
- Gửi góp ý cho người sở hữu mục đó. Khi họ cập nhật bản nháp, xác nhận những góp ý quan trọng đã được xử lý rồi cập nhật trạng thái.
