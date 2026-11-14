# Giao việc · Khánh · Thuật toán

| Người viết | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Khánh | **Mục 1–3 của §3.2** · Từ câu hỏi nghiên cứu đến cách Linear, DLinear và NLinear dự báo | Nguyên | [output/01-method-analysis.md](output/01-method-analysis.md) |

## Tổng quan

Viết trọn ba mục đầu của [đề Lab 03](../lab-03-guidelines.pdf#page=2). Dẫn người đọc từ bài toán dự báo dài hạn, qua các phương pháp đối chứng, đến công thức và luồng dự báo của LTSF-Linear. Đầu ra cần giúp người đọc giải thích được mô hình nhận gì, làm gì với đầu vào và trả về gì.

## Đọc đúng đoạn theo từng mục

Số trang tính từ trang đầu của [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf).

| Mục §3.2 | Đọc từ đâu đến đâu | Viết gì vào đầu ra |
| --- | --- | --- |
| **1. Bài toán và phương pháp đề xuất** | **Tr. 1–2:** từ *Abstract* qua *Introduction*, đọc tiếp hết *Preliminaries: TSF Problem Formulation*. Dừng trước *Transformer-Based LTSF Solutions*. **Tr. 3, cột phải:** đọc hai đoạn giới thiệu LTSF-Linear trước và sau **Hình 2**. | Định nghĩa bài toán dự báo dài hạn có giám sát và nêu câu hỏi nghiên cứu. Giải thích IMS dự báo lặp từng bước và DMS dự báo trực tiếp cả horizon. So với các Transformer đối chứng cũng dùng DMS, LTSF-Linear dùng lớp tuyến tính theo trục thời gian. Giải thích vì sao tác giả chọn baseline này để kiểm tra giả thuyết. |
| **2. Công trình liên quan** | **Tr. 1:** đoạn mở đầu *Introduction* về các hướng dự báo trước Transformer. **Tr. 2–3:** từ *Transformer-Based LTSF Solutions* đến ngay trước *An Embarrassingly Simple Baseline for LTSF*, gồm **Hình 1**. Đối chiếu *Compared methods* ở **tr. 5** và **Bảng 2, tr. 4**. Tra *References* ở **tr. 8** khi cần. | Tóm tắt các hướng thống kê, học máy và học sâu mà bài báo nhắc đến, rồi nêu ý tưởng chính của FEDformer (Fourier), Autoformer, Informer và Pyraformer. Giải thích Closest Repeat dự báo bằng cách lặp giá trị cuối cửa sổ. Ghi rõ mô hình nào được so sánh trong Bảng 2 và mô hình nào được nhắc để làm bối cảnh. |
| **3. Mô hình và lý thuyết** | **Tr. 2:** ký hiệu trong *Preliminaries*. **Tr. 3:** **Hình 2** và công thức dưới hình. **Tr. 4:** hai cột dưới **Bảng 2** về trọng số dùng chung và DLinear. **Đầu tr. 5, cột trái:** đọc hết DLinear và NLinear, dừng ngay trước *Experiments*. Xem thêm các nguồn về mô hình và huấn luyện bên dưới. | Giải thích $L$, $T$, $C$, đầu vào $L$ bước và đầu ra $T$ bước cho mỗi biến. Viết công thức chiếu tuyến tính và giải thích trọng số dùng chung giữa các biến, với dự báo tính riêng cho từng biến. Mô tả DLinear tách trend bằng trung bình trượt, dự báo riêng trend và phần dư rồi cộng lại. Mô tả NLinear trừ giá trị cuối trước khi chiếu và cộng lại sau khi chiếu. Nêu mục tiêu tối ưu MSE trên các giá trị tương lai và cách huấn luyện dựa trên mã tác giả. |

Ở mục 3, đọc **Phụ lục B.2, tr. 9 bản arXiv v3** để xác nhận cửa sổ trung bình trượt của DLinear là 25. Trong mã tác giả, đọc `_select_optimizer` và `_select_criterion` để xác nhận Adam và MSE loss. Đọc đoạn tính `loss` trong `train` để thấy loss được tính trên $T$ bước dự báo và giá trị thật tương ứng. Dẫn bài báo cho công thức mô hình và dẫn mã cho loss và optimizer. [Phụ lục B.2](https://arxiv.org/pdf/2205.13504v3#page=9) · [Optimizer và loss](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L42-L47) · [Cách tính loss khi train](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L150-L170)

Có thể minh họa một biến thể bằng sơ đồ luồng hoặc ví dụ tính tay. Ghi toàn bộ phần viết vào [file đầu ra](output/01-method-analysis.md) theo ba tiêu đề đã tạo sẵn.
