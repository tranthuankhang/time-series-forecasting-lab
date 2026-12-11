> Cập nhật bản đọc liền mạch: bảng này là hồ sơ đối chiếu nguồn; các mã và trang không còn in lặp trong nội dung học. Vị trí neo và thứ tự mục gốc vẫn giữ nguyên. Lượt định hướng cũ đã được bỏ theo yêu cầu mới nhất; kiểm tra giao diện hiện tại xem `continuous-html-check.json`.

# Bao phủ và bản đồ cấu trúc của bản đọc có hướng dẫn

Nguồn chính: PDF AAAI8trang; hash và preflight không đổi. Số trang là trang vật lý PDF. Tất cả mục/phương trình trong PDF chính không đánh số. Mã paper-.../app-... là mã tài liệu học. Cấp dưới đây lấy từ cây đã trích `paper-structure.json`; kind=paragraph là mốc đoạn, không phải heading chính thức. Phụ lục arXivv3 có cây riêng ở `appendix-structure.json`.

| Mục/đoạn gốc | Cấp và loại | Trang nguồn | Đoạn giải thích | Hình/bảng/công thức | Slide |
|---|---|---|---|---|---|
| Abstract | 1 / heading | PDF AAAI2023 1 | [Mở #paper-abstract](../index.html#paper-abstract) |  | 1 |
| Introduction | 1 / heading | PDF AAAI2023 1,2 | [Mở #paper-introduction](../index.html#paper-introduction) |  | 1 |
| Time series are ubiquitous | 3 / paragraph | PDF AAAI2023 1 | [Mở #paper-intro-context](../index.html#paper-intro-context) |  |  |
| The main working power | 3 / paragraph | PDF AAAI2023 1 | [Mở #paper-intro-attention](../index.html#paper-intro-attention) |  |  |
| Moreover, while existing | 3 / paragraph | PDF AAAI2023 1 | [Mở #paper-intro-dms](../index.html#paper-intro-dms) |  | 3 |
| Not all time series are predictable | 3 / paragraph | PDF AAAI2023 1 | [Mở #paper-intro-hypothesis](../index.html#paper-intro-hypothesis) |  |  |
| To sum up, the contributions | 3 / paragraph | PDF AAAI2023 2 | [Mở #paper-intro-contributions](../index.html#paper-intro-contributions) |  |  |
| With the above, we conclude | 3 / paragraph | PDF AAAI2023 2 | [Mở #paper-intro-scope](../index.html#paper-intro-scope) |  |  |
| Preliminaries: TSF Problem Formulation | 1 / heading | PDF AAAI2023 2 | [Mở #paper-preliminaries](../index.html#paper-preliminaries) | Ký hiệu L×C→T×C; batch; IMS/DMS; hình ETTh2 của dự án | 3,4 |
| Transformer-Based LTSF Solutions | 1 / heading | PDF AAAI2023 2,3 | [Mở #paper-transformers](../index.html#paper-transformers) | Hình 1 (PDF tr.3) | 6 |
| Time series decomposition: | 3 / paragraph | PDF AAAI2023 2 | [Mở #paper-decomposition](../index.html#paper-decomposition) |  |  |
| Input embedding strategies: | 3 / paragraph | PDF AAAI2023 2,3 | [Mở #paper-embedding](../index.html#paper-embedding) |  |  |
| Self-attention schemes: | 3 / paragraph | PDF AAAI2023 3 | [Mở #paper-attention](../index.html#paper-attention) |  |  |
| Decoders: | 3 / paragraph | PDF AAAI2023 3 | [Mở #paper-decoders](../index.html#paper-decoders) | Hình1 (tr3), theo mục cha Transformer-Based LTSF Solutions | 6 |
| An Embarrassingly Simple Baseline for LTSF | 1 / heading | PDF AAAI2023 3,4,5 | [Mở #paper-baseline](../index.html#paper-baseline) | Hình 2 (PDF tr.3) |  |
| To validate this hypothesis, we present the simplest DMS | 3 / paragraph | PDF AAAI2023 3,4 | [Mở #paper-linear](../index.html#paper-linear) | Công thức không đánh số: X̂ᵢ=WXᵢ (PDF tr.3,4); Hình2 (tr3), theo mục cha Baseline | 5 |
| Specifically, DLinear is a combination of a Decompo- | 3 / paragraph | PDF AAAI2023 4,5 | [Mở #paper-dlinear](../index.html#paper-dlinear) | Diễn giải từ code: MA25, padding, hai nhánh; ví dụ giảng dạy K3; suy luận affine và tham số | 5 |
| Meanwhile, to boost the performance of LTSF-Linear | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-nlinear](../index.html#paper-nlinear) | Diễn giải từ code: trừ/cộng mốc cuối; suy luận dịch mức | 5 |
| Experiments | 1 / heading | PDF AAAI2023 5,6,7 | [Mở #paper-experiments](../index.html#paper-experiments) |  |  |
| Experimental Settings | 2 / heading | PDF AAAI2023 5 | [Mở #paper-settings](../index.html#paper-settings) |  |  |
| Dataset. | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-dataset](../index.html#paper-dataset) | Bảng 1 (PDF tr.4) | 7 |
| Evaluation metric. | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-metrics](../index.html#paper-metrics) | MAE/MSE, trung bình theo cửa sổ×horizon×kênh; z-score theo code | 8 |
| Compared methods. | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-methods](../index.html#paper-methods) |  | 6 |
| Comparison with Transformers | 2 / heading | PDF AAAI2023 5 | [Mở #paper-comparison](../index.html#paper-comparison) |  |  |
| Quantitative results. | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-quantitative](../index.html#paper-quantitative) | Bảng 2 (PDF tr.4) | 9 |
| Qualitative results. | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-qualitative](../index.html#paper-qualitative) | Hình 3 (PDF tr.5) | 8 |
| More Analyses on Transformer-Based Solutions | 2 / heading | PDF AAAI2023 5,6,7 | [Mở #paper-analyses](../index.html#paper-analyses) |  |  |
| Can existing LTSF-Transformers extract temporal relations well from longer input sequences? | 3 / paragraph | PDF AAAI2023 5 | [Mở #paper-long-input](../index.html#paper-long-input) | Hình 4 (PDF tr.6) | 10 |
| What can be learned for long-term forecasting? | 3 / paragraph | PDF AAAI2023 5,6 | [Mở #paper-close-far](../index.html#paper-close-far) | Bảng 3 (PDF tr.5) | 10 |
| Are the self-attention scheme effective for LTSF? | 3 / paragraph | PDF AAAI2023 6 | [Mở #paper-simplification](../index.html#paper-simplification) | Bảng 4 (PDF tr.6) |  |
| Can existing LTSF-Transformers preserve temporal order well? | 3 / paragraph | PDF AAAI2023 6 | [Mở #paper-order](../index.html#paper-order) | Bảng 5 (PDF tr.7) | 10 |
| How effective are different embedding strategies? | 3 / paragraph | PDF AAAI2023 6 | [Mở #paper-embedding-ablation](../index.html#paper-embedding-ablation) | Bảng 6 (PDF tr.7) |  |
| Is training data size a limiting factor for existing LTSF-Transformers? | 3 / paragraph | PDF AAAI2023 6,7 | [Mở #paper-data-size](../index.html#paper-data-size) | Bảng 7 (PDF tr.7) |  |
| Is efficiency really a top-level priority? | 3 / paragraph | PDF AAAI2023 7 | [Mở #paper-efficiency](../index.html#paper-efficiency) | Bảng 8 (PDF tr.7) | 10 |
| Conclusion and Future Work | 1 / heading | PDF AAAI2023 7 | [Mở #paper-conclusion](../index.html#paper-conclusion) |  | 1 |
| Conclusion. | 3 / paragraph | PDF AAAI2023 7 | [Mở #paper-conclusion-statement](../index.html#paper-conclusion-statement) |  |  |
| Future work. | 3 / paragraph | PDF AAAI2023 7 | [Mở #paper-future-work](../index.html#paper-future-work) |  |  |
| Acknowledgments | 1 / heading | PDF AAAI2023 7 | [Mở #paper-acknowledgments](../index.html#paper-acknowledgments) |  |  |
| References | 1 / heading | PDF AAAI2023 8 | [Mở #paper-references](../index.html#paper-references) |  |  |
| A. Related Work: Non-Transformer-Based TSF Solutions | 1 / appendix-heading | arXiv:2205.13504v3 9 | [Mở #app-a](../index.html#app-a) |  |  |
| B. Experimental Details | 1 / appendix-heading | arXiv:2205.13504v3 9 | [Mở #app-b](../index.html#app-b) |  |  |
| B.1. Data Descriptions | 2 / appendix-heading | arXiv:2205.13504v3 9 | [Mở #app-b1](../index.html#app-b1) |  | 7 |
| B.2. Implementation Details | 2 / appendix-heading | arXiv:2205.13504v3 9 | [Mở #app-b2](../index.html#app-b2) |  | 8 |
| C. Additional Comparison with Transformers | 1 / appendix-heading | arXiv:2205.13504v3 10,11,12 | [Mở #app-c](../index.html#app-c) |  |  |
| C.1. Comparison of Univariate Forecasting | 2 / appendix-heading | arXiv:2205.13504v3 10,11 | [Mở #app-c1](../index.html#app-c1) | Bảng9v3 (PDFv3 tr11) |  |
| C.2. Comparison under Different Look-back Windows | 2 / appendix-heading | arXiv:2205.13504v3 10,12 | [Mở #app-c2](../index.html#app-c2) | Hình6v3 (PDFv3 tr12) |  |
| D. Ablation study on the LTSF-Linear | 1 / appendix-heading | arXiv:2205.13504v3 10,11,13 | [Mở #app-d](../index.html#app-d) |  |  |
| D.1. Motivation of NLinear | 2 / appendix-heading | arXiv:2205.13504v3 10,11 | [Mở #app-d1](../index.html#app-d1) | Hình5v3 (PDFv3 tr11) |  |
| D.2. The Features of LTSF-Linear | 2 / appendix-heading | arXiv:2205.13504v3 10 | [Mở #app-d2](../index.html#app-d2) |  |  |
| D.3. Interpretability of LTSF-Linear | 2 / appendix-heading | arXiv:2205.13504v3 10,11,13 | [Mở #app-d3](../index.html#app-d3) | Hình7v3 (PDFv3 tr13) |  |

## Kiểm tra phủ đối tượng

Cả4hình,8bảng và công thức gốc không đánh số đều có mốc lập luận cụ thể. Bảng1/2 float ởtr4 trước heading Experiments tr5;Hình4 float tr6 nhưng đoạn đặt vấn đề bắt đầu tr5. Table9/Fig5v3 ởtr11;Fig6v3 tr12;Fig7v3 tr13. Vị trí vật lý không làm thay đổi mục giải thích.

## Giữ chiều sâu và giới hạn

Các phép tính Linear/NLinear/DLinear,shape,bias,padding,shift,MAE/MSE và suy luận affine được tái dùng,đặt dưới đúng mục Baseline hoặc ExperimentalSettings. Không gọi chúng là Eq.(1)…của tác giả. Mọi mục chính và cụm thực nghiệm có diễn giải,điều kiện,câu tự kiểm cùng đáp án;kiến thức cốt lõi không bị thay bằng liên kết.

Nguồn/citation/card không đổi nên dùng biên nhận cũ theohash,không chạy lại mạng. Card19claims từng qua checker+review cùng họmôhình khácphiên;đây khôngphải kiểmngười học hoặc xác nhận thựcnghiệm. Không tái lập huấnluyện. Cảnh báo ETTm5/15,Hình3T192/336,Table5AverageDrop,PyraformerMSE/MAEvàkhácbiệtphiênbản được giữ.
