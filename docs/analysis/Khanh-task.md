# Giao việc · Khánh · Thuật toán

| Người viết | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Khánh | **Mục 1–3 của §3.2** · Từ câu hỏi nghiên cứu đến cách Linear, DLinear và NLinear dự báo | Nguyên | [output/01-method-analysis.md](output/01-method-analysis.md) |

## Tổng quan

Viết trọn ba mục đầu của [đề Lab 03](../lab-03-guidelines.pdf#page=2). Dẫn người đọc từ bài toán dự báo dài hạn, qua các phương pháp đối chứng, đến công thức và luồng dự báo của LTSF-Linear. Đầu ra cần giúp người đọc giải thích được mô hình nhận gì, làm gì với đầu vào và trả về gì.

## Đọc đúng đoạn trong PDF

Số trang tính từ trang đầu của [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf).

| Mục §3.2 | Đọc từ đâu đến đâu | Viết gì vào đầu ra |
| --- | --- | --- |
| **1. Bài toán và phương pháp đề xuất** | **Tr. 1–2:** từ *Abstract* qua *Introduction*, đọc tiếp hết *Preliminaries: TSF Problem Formulation*. Dừng trước *Transformer-Based LTSF Solutions*. **Tr. 3, cột phải:** đọc đoạn ngay dưới *An Embarrassingly Simple Baseline for LTSF* và đoạn giới thiệu lớp tuyến tính dưới Hình 2. | Nêu câu hỏi nghiên cứu, giải thích IMS và DMS, và nói vì sao tác giả dùng lớp tuyến tính dự báo trực tiếp nhiều bước để kiểm tra giả thuyết. |
| **2. Công trình liên quan** | **Tr. 2–3:** từ *Transformer-Based LTSF Solutions* đến ngay trước *An Embarrassingly Simple Baseline for LTSF*, gồm **Hình 1** và các đoạn về decomposition, embedding, self-attention và decoder. Đối chiếu đoạn *Compared methods* ở **tr. 5** và cột mô hình trong **Bảng 2, tr. 4**. Tra *References* ở **tr. 8** khi cần. | Tóm tắt các phương pháp liên quan và vai trò của FEDformer, Autoformer, Informer, Pyraformer và Closest Repeat trong phần đối chứng. Phân biệt mô hình được nhắc trong phần tổng quan với mô hình có kết quả trong Bảng 2. |
| **3. Mô hình và lý thuyết** | **Tr. 2:** tra ký hiệu ở *Preliminaries*. **Tr. 3:** từ *An Embarrassingly Simple Baseline for LTSF*, xem **Hình 2** và công thức dưới hình. **Tr. 4:** đọc đoạn ngay dưới Bảng 2 về ma trận trọng số và DLinear. **Đầu tr. 5, cột trái:** đọc hết phần DLinear và NLinear, dừng ngay trước *Experiments*. | Giải thích $L$, $T$, $C$, đầu vào và đầu ra, phép chiếu tuyến tính theo trục thời gian, cách DLinear tách trend và phần dư rồi cộng hai dự báo, và cách NLinear trừ rồi cộng lại giá trị cuối. Phân biệt mục tiêu dự báo nhiều bước với hàm loss cụ thể. Nếu PDF chưa nêu loss hoặc cách huấn luyện, ghi vào phần cần xác minh. |

Thêm một sơ đồ luồng hoặc một ví dụ tính tay cho một biến thể. Ghi toàn bộ phần viết vào [file đầu ra](output/01-method-analysis.md) theo ba tiêu đề đã tạo sẵn.
