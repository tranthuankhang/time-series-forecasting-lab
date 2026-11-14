# Giao việc · Danh · Dữ liệu và thực nghiệm

| Người viết | Phạm vi | Người rà soát | File đầu ra |
| --- | --- | --- | --- |
| Danh | **Mục 4–6 của §3.2** · MSE/MAE, dữ liệu và thiết lập thí nghiệm, kết quả và thảo luận | Khang | [output/02-experiment-analysis.md](output/02-experiment-analysis.md) |

## Tổng quan

Viết trọn ba mục cuối của [đề Lab 03](../lab-03-guidelines.pdf#page=2). Giải thích cách tác giả đo lỗi, cách tổ chức thí nghiệm, kết quả so với các baseline và giới hạn của kết luận. Lấy số liệu kết quả chính từ bài AAAI.

## Đọc đúng đoạn theo từng mục

Số trang tính từ trang đầu của [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf).

| Mục §3.2 | Đọc từ đâu đến đâu | Viết gì vào đầu ra |
| --- | --- | --- |
| **4. Chỉ số đánh giá** | **Tr. 5, cột trái:** đọc đoạn *Evaluation metric* giữa *Dataset* và *Compared methods*. Xem chú thích **Bảng 2, tr. 4**. Đối chiếu cách lấy trung bình trong [`utils/metrics.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/utils/metrics.py#L15-L19). | Viết công thức MSE và MAE. Nêu cách lấy trung bình sai số qua các cửa sổ dự báo, các bước tương lai và các biến được đánh giá. Giải thích vì sao cả hai phù hợp với dự báo giá trị số, vì sao MSE nhạy hơn với sai số lớn và vì sao giá trị thấp hơn là tốt hơn. |
| **5. Dữ liệu và thí nghiệm** | **Tr. 4:** đọc **Bảng 1** và chú thích **Bảng 2**, kể cả dòng dấu `*`. **Tr. 5, cột trái:** đọc *Experimental Settings* đến trước *Comparison with Transformers*. **Tr. 7:** xem đoạn *Is efficiency really a top-level priority?* và chú thích **Bảng 8** để xác định phần cứng đã báo cáo. Đọc thêm các nguồn ở phần bên dưới. | Trình bày nguồn, quy mô, số biến và tần suất của chín bộ dữ liệu. Mô tả quá trình tạo cửa sổ, chuẩn hóa, chia train/validation/test và vai trò từng tập. Nêu các mô hình đối chứng, $L$, $T$, siêu tham số và môi trường có nguồn xác nhận. Theo dấu `*`, ghi rõ kết quả do tác giả triển khai và kết quả trích từ FEDformer. |
| **6. Kết quả và thảo luận** | **Tr. 4:** **Bảng 2**. **Tr. 5:** đọc *Quantitative results*, *Qualitative results* và **Hình 3** trong *Comparison with Transformers*. **Tr. 7, cột phải:** đọc *Conclusion and Future Work* đến trước *Acknowledgments*. | Tóm tắt kết quả chung trên các benchmark rồi dùng vài hàng tiêu biểu để so LTSF-Linear với Transformer và với Closest Repeat. Ghi rõ mô hình, dataset, $T$ và metric. Nhận xét khi các biến thể tuyến tính cho kết quả khác nhau. Giải thích điểm mạnh, giới hạn về năng lực mô hình và phạm vi của kết luận thực nghiệm. Nêu ít nhất một vấn đề còn mở mà phần thảo luận hoặc *Future Work* gợi ra. |

## Nguồn bổ sung cho mục 5

- **Nguồn và đặc điểm dữ liệu:** đọc *Data Descriptions* để lấy xuất xứ, nội dung và thời gian thu thập của chín bộ dữ liệu. Dùng Bảng 1 của bài AAAI cho số biến và số bước. Bảng 1 ghi ETTm1/ETTm2 là 5 phút, trong khi B.1 và timestamp trong dữ liệu gốc cho thấy 15 phút. Ghi rõ chênh lệch khi trình bày tần suất. [Phụ lục B.1, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9) · [ETT-small gốc](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small)
- **Tiền xử lý và chia tập:** đọc `__read_data__` và `__getitem__` của `Dataset_ETT_hour`, `Dataset_ETT_minute` và `Dataset_Custom`. Mô tả mốc chia theo thời gian của ETT và tỷ lệ xấp xỉ 70/10/20 cho các bộ dùng `Dataset_Custom`. Giải thích cách lấy thống kê chuẩn hóa từ tập train và tạo cửa sổ lịch sử đi cùng $T$ bước mục tiêu. Đọc `train` và `test` để mô tả cách dùng validation loss chọn checkpoint và cách báo cáo MSE/MAE trên tập test. Ghi đây là quy trình của mã tác giả đi kèm mô hình. [Mã nạp dữ liệu](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py) · [Chọn checkpoint](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L173-L194) · [Tính metric trên tập test](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L236-L268)
- **Cấu hình thí nghiệm:** đọc *Implementation Details* cho độ dài đầu vào mặc định ($L=336$ với LTSF-Linear, $L=96$ với Transformer) và cửa sổ trung bình trượt 25 của DLinear. Lấy các horizon $T$ từ chú thích Bảng 2, gồm bộ horizon riêng của ILI. Tra script tương ứng khi ghi batch size và learning rate, rồi xem giá trị mặc định cho epochs và patience. Ví dụ script ILI dùng $L=104$ cho DLinear. Ghi rõ phạm vi áp dụng của mỗi thiết lập và nguồn của nó. [Phụ lục B.2, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9) · [Script dự báo dài hạn](https://github.com/cure-lab/LTSF-Linear/tree/main/scripts/EXP-LongForecasting/Linear) · [Tham số mặc định](https://github.com/cure-lab/LTSF-Linear/blob/main/run_longExp.py#L56-L66)
- **Môi trường:** ghi Conda, Python 3.6.9 và PyTorch 1.9.0 theo hướng dẫn cài đặt và dependencies của repo tác giả. Gắn thông tin NVIDIA Titan Xp với phép đo inference trên Electricity ở Bảng 8, với $L=96$, $T=720$. Ghi mục *Chi tiết cần xác minh* cho cấu hình gốc còn thiếu sau khi đối chiếu các nguồn. [Hướng dẫn môi trường](https://github.com/cure-lab/LTSF-Linear#environment-requirements) · [Dependencies](https://github.com/cure-lab/LTSF-Linear/blob/main/requirements.txt)

## Chỗ cần đối chiếu cẩn thận

- **Bảng 2:** so các mô hình trong cùng dataset, cùng $T$ và cùng metric. `IMP.` là cột so sánh MSE mà tác giả báo cáo. Với ILI tại $T=24$, Pyraformer có MSE 1.420 và NLinear có MSE 1.683 trong khi `IMP.` ghi 48%. Nếu dùng hàng này, nêu số gốc và chênh lệch với cột `IMP.`. Với Exchange-Rate tại $T=96$, `Repeat` bằng DLinear về MSE (0.081) và có MAE thấp hơn (0.196 so với 0.203).
- **Hình 3:** chú thích hình ghi $T=192$, còn đoạn *Qualitative results* ghi horizon 336. Nếu dùng hình, ghi rõ chênh lệch này vào phần cần xác minh.
- **Đọc thêm cho mục 6:** nếu bàn về độ dài đầu vào, xem đoạn đầu *More Analyses on Transformer-Based Solutions* ở tr. 5 và **Hình 4, tr. 6**. Nếu dùng ví dụ ablation về embedding, xem *How effective are different embedding strategies?* ở tr. 6, cột phải, và **Bảng 6, tr. 7**. Ví dụ Informer trên Traffic tại $T=96$ có MSE 0.719 với `All` và 1.035 với `wo/Pos.`.

Ghi toàn bộ phần viết vào [file đầu ra](output/02-experiment-analysis.md) theo ba tiêu đề đã tạo sẵn.
