# Giao việc · Danh · Dữ liệu và thực nghiệm

| Người viết | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Danh | **Mục 4–6 của §3.2** · MSE/MAE, dữ liệu và thiết lập thí nghiệm, kết quả và thảo luận | Khang | [02-experiment-analysis.md](../analysis/02-experiment-analysis.md) |

## Tổng quan

Viết trọn ba mục cuối của [đề Lab 03](../assignment-and-paper/lab-03-guidelines.pdf#page=2). Giải thích cách tác giả đo lỗi, cách tổ chức thí nghiệm, kết quả so với các baseline và giới hạn của kết luận. Khi nhắc đến baseline, tập trung vào thiết lập so sánh và kết quả. Lấy số liệu kết quả chính từ bài AAAI.

## Đọc đúng đoạn theo từng mục

Số trang tính từ trang đầu của [PDF bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf).

| Mục §3.2 | Đọc từ đâu đến đâu | Viết gì vào đầu ra |
| --- | --- | --- |
| **4. Chỉ số đánh giá** | **Tr. 5, cột trái:** đọc đoạn *Evaluation metric* giữa *Dataset* và *Compared methods*. Xem chú thích **Bảng 2, tr. 4**. Đối chiếu cách lấy trung bình trong [`utils/metrics.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/utils/metrics.py#L15-L19). | Viết công thức MSE và MAE. Nêu cách lấy trung bình sai số qua các cửa sổ dự báo, các bước tương lai và các biến được đánh giá. Giải thích vì sao cả hai phù hợp với dự báo giá trị số, vì sao MSE nhạy hơn với sai số lớn và vì sao giá trị thấp hơn là tốt hơn. |
| **5. Dữ liệu và thí nghiệm** | **Tr. 4:** đọc **Bảng 1** và chú thích **Bảng 2**, kể cả dòng dấu `*`. **Tr. 5, cột trái:** đọc *Experimental Settings* đến trước *Comparison with Transformers*. **Tr. 7:** xem đoạn *Is efficiency really a top-level priority?* và chú thích **Bảng 8** để xác định phần cứng đã báo cáo. Dùng các nguồn bổ sung bên dưới để xác nhận chi tiết. | Trình bày nguồn, quy mô, số biến và tần suất của chín bộ dữ liệu. Tóm tắt cách tạo cửa sổ, chuẩn hóa và chia train/validation/test, kèm vai trò từng tập. Nêu cấu hình chính và môi trường được báo cáo. Theo dấu `*`, ghi rõ kết quả do tác giả triển khai và kết quả trích từ FEDformer. |
| **6. Kết quả và thảo luận** | **Tr. 4:** **Bảng 2**. **Tr. 5:** đọc *Quantitative results*, *Qualitative results* và **Hình 3** trong *Comparison with Transformers*. **Tr. 7, cột phải:** đọc *Conclusion and Future Work* đến trước *Acknowledgments*. | Tóm tắt kết quả chung trên các benchmark rồi dùng vài hàng tiêu biểu để so LTSF-Linear với Transformer và với Closest Repeat. Ghi rõ mô hình, dataset, $T$ và metric. Nhận xét khi các biến thể tuyến tính cho kết quả khác nhau. Giải thích điểm mạnh, giới hạn về năng lực mô hình và phạm vi của kết luận thực nghiệm. Nêu ít nhất một vấn đề còn mở mà phần thảo luận hoặc *Future Work* gợi ra. |

## Nguồn bổ sung cho mục 5

- **Nguồn dữ liệu.** Dùng Phụ lục B.1 cho xuất xứ và Bảng 1 của bài AAAI cho quy mô. Khi ghi tần suất ETTm1/ETTm2, lưu ý Bảng 1 ghi 5 phút, còn phụ lục và dữ liệu gốc cho thấy 15 phút. [Phụ lục B.1, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9) · [ETT-small gốc](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small)
- **Quy trình đánh giá.** Tóm tắt cách mã tác giả chia ETT theo mốc thời gian và chia các bộ dùng `Dataset_Custom` theo tỷ lệ xấp xỉ 70/10/20. Nêu cách chuẩn hóa theo thống kê tập train, tạo cửa sổ đầu vào và mục tiêu, chọn checkpoint theo lỗi validation và báo cáo MSE/MAE trên test. [Mã nạp dữ liệu](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py) · [Chọn checkpoint](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L173-L194)
- **Siêu tham số chính.** Ghi $L$ mặc định theo Phụ lục B.2, các horizon $T$ theo Bảng 2 (gồm bộ horizon riêng của ILI) và kích thước cửa sổ trung bình trượt của DLinear. Nếu cần minh họa cấu hình huấn luyện, dùng một script tiêu biểu và ghi rõ bộ dữ liệu áp dụng. [Phụ lục B.2, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9) · [Script dự báo dài hạn](https://github.com/cure-lab/LTSF-Linear/tree/main/scripts/EXP-LongForecasting/Linear)
- **Môi trường.** Ghi Python 3.6.9 và PyTorch 1.9.0 theo hướng dẫn của repo tác giả. Gắn NVIDIA Titan Xp với phép đo inference trên Electricity ở Bảng 8. Điền chi tiết cấu hình gốc chưa xác nhận được vào mục *Chi tiết cần xác minh*. [Hướng dẫn môi trường](https://github.com/cure-lab/LTSF-Linear#environment-requirements) · [Dependencies](https://github.com/cure-lab/LTSF-Linear/blob/main/requirements.txt)

## Ghi chú khi dùng số liệu ở mục 6

- **Bảng 2:** so các mô hình trong cùng dataset, cùng $T$ và cùng metric. `IMP.` là cột so sánh MSE mà tác giả báo cáo. Với ILI tại $T=24$, Pyraformer có MSE 1.420 và NLinear có MSE 1.683 trong khi `IMP.` ghi 48%. Nếu dùng hàng này, nêu số gốc và chênh lệch với cột `IMP.`. Với Exchange-Rate tại $T=96$, `Repeat` bằng DLinear về MSE (0.081) và có MAE thấp hơn (0.196 so với 0.203).
- **Hình 3:** chú thích hình ghi $T=192$, còn đoạn *Qualitative results* ghi horizon 336. Nếu dùng hình, ghi rõ chênh lệch này vào phần cần xác minh.
- **Đọc thêm cho mục 6:** nếu bàn về độ dài đầu vào, xem đoạn đầu *More Analyses on Transformer-Based Solutions* ở tr. 5 và **Hình 4, tr. 6**. Nếu dùng ví dụ ablation về embedding, xem *How effective are different embedding strategies?* ở tr. 6, cột phải, và **Bảng 6, tr. 7**. Ví dụ Informer trên Traffic tại $T=96$ có MSE 0.719 với `All` và 1.035 với `wo/Pos.`.

Ghi toàn bộ phần viết vào [file đầu ra](../analysis/02-experiment-analysis.md) theo ba tiêu đề đã tạo sẵn.
