# Review phân tích bài báo · §3.2

Nguyên rà [mục 1–3 của Khánh](01-method-analysis.md). Khang rà [mục 4–6 của Danh](02-experiment-analysis.md). Dùng [hướng dẫn rà soát](../analysis_tasks/Nguyen-Khang-task.md) để đối chiếu bản nháp với PDF.

Phần 1–3 được đánh giá theo mục đích **tài liệu nội bộ để team đọc hiểu và trích thông tin**; văn phong gần gũi là phù hợp. Điểm dưới đây không phải điểm chấm báo cáo cuối.

## Checklist sáu mục

| Mục §3.2 | Người rà soát | Trạng thái |
| --- | --- | --- |
| 1. Bài toán và phương pháp đề xuất | Nguyên | Đạt |
| 2. Công trình liên quan | Nguyên | Đạt |
| 3. Mô hình và lý thuyết | Nguyên | Đạt |
| 4. Chỉ số đánh giá | Khang | Cần sửa |
| 5. Dữ liệu và thí nghiệm | Khang | Cần sửa |
| 6. Kết quả và thảo luận | Khang | Cần sửa |

## Góp ý

### Khang · Rà trực tiếp bản của Danh · 20/11/2026

Bản được rà là [phân tích mục 4–6](02-experiment-analysis.md) ở commit `41382f8`. Số dòng dưới đây thuộc bản này. Cả ba mục đều **Cần sửa**. Mục 5 cần ưu tiên vì thiếu quy trình thực nghiệm mà đề yêu cầu. Mục 4 đã chọn và giải thích đúng hai chỉ số chính. Mục 6 đã có so sánh baseline, điểm mạnh, giới hạn và câu hỏi mở. Phần cần sửa nhiều nhất ở mục 6 là cách diễn giải các con số. [Đề Lab 03, §3.2, tr. 2](../assignment-and-paper/lab-03-guidelines.pdf#page=2)

Hai ví dụ ở §6.1 đã đủ để so sánh với Transformer và Closest Repeat. Phần giới hạn và câu hỏi mở ở §6.4 cũng đã có đủ ý.

#### Mục 4 · Chỉ số đánh giá

*Gợi ý trình bày (tùy chọn).* Dòng 11 có thể gọi tên MSE và MAE rồi dẫn gọn “PDF tr. 5”. Với bảng hoặc hình, chỉ cần nêu số liệu hoặc nhận xét đang bàn ngay trong Markdown và ghi nguồn cạnh đó.

**R3 · Dòng 14–31.** Giữ hai công thức của Danh. Ở dòng 14, sửa thành “Mỗi cửa sổ dự báo gồm $T$ bước và $C$ biến, nên có $T\times C$ giá trị để tính sai số.” Sau hai công thức, thêm một câu giải thích cách tính trên tập test. Vì các cửa sổ trong cùng cấu hình có cùng kích thước, MSE của tập test bằng trung bình các MSE của từng cửa sổ. MAE được lấy trung bình tương tự.

Mã test tính lỗi trên thang đã chuẩn hóa theo từng biến. Ở dòng 25–31, giải thích ngắn gọn rằng MAE cho biết độ lớn sai số trung bình trên thang này, còn MSE phạt sai số lớn mạnh hơn. Chỉ nhìn MSE thì chưa xác định được sai lệch do pha hay biên độ. [AAAI, tr. 5](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5) · [Chuẩn hóa](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py) · [Hàm test](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L234-L265) · [Hàm MAE/MSE](https://github.com/cure-lab/LTSF-Linear/blob/main/utils/metrics.py#L15-L20)

#### Mục 5 · Dữ liệu và thí nghiệm

**R1 · Ưu tiên cao · §5.2, §5.4 và dòng 152–158.** Phần “Chi tiết cần xác minh” đang để trống quy trình thực nghiệm và gợi ý tỷ lệ chia sai cho ETT và ILI. Đưa các thông tin sau vào thân bài:

- **Chia theo thời gian.** Với bốn bộ ETT, mã dùng lần lượt 12, 4 và 4 tháng (mỗi tháng quy ước 30 ngày) cho train, validation và test. Với năm bộ còn lại, kể cả ILI, tỷ lệ tương ứng xấp xỉ 70%, 10% và 20%. [Mã chia tập](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py)
- **Tiền xử lý và huấn luyện.** Chuẩn hóa từng biến bằng trung bình và độ lệch chuẩn trên train. Mỗi cửa sổ lấy $L$ bước lịch sử để dự báo $T$ bước kế tiếp. Train dùng Adam với MSE loss, validation dùng để chọn checkpoint và dừng sớm, test dùng để báo cáo MSE/MAE. [Mã nạp dữ liệu](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py) · [Mã huấn luyện](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L42-L192)
- **Môi trường.** Danh đã gắn đúng Titan Xp với phép đo suy luận trên Electricity. Để hoàn thành phần nhóm phân công, bổ sung Python 3.6.9 và PyTorch 1.9.0 dưới tên “môi trường cài đặt do repo hướng dẫn”. Phạm vi đã xác nhận của GPU là Bảng 8. [AAAI, tr. 7](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7) · [README tác giả](https://github.com/cure-lab/LTSF-Linear#environment-requirements) · [requirements.txt](https://github.com/cure-lab/LTSF-Linear/blob/main/requirements.txt)

**R2 · §5.2, dòng 53–56.** Giữ các horizon $T$. Sửa độ dài đầu vào mặc định thành $L=336$ cho LTSF-Linear và $L=96$ cho Transformer. DLinear dùng cửa sổ trung bình trượt 25 bước. Riêng ILI, script của DLinear dùng $L=104$, còn script cho FEDformer, Autoformer và Informer dùng $L=36$. [Phụ lục B.2](https://arxiv.org/pdf/2205.13504v3#page=9) · [Script DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/scripts/EXP-LongForecasting/Linear/ili.sh) · [Script FEDformer](https://github.com/MAZiqing/FEDformer/blob/master/scripts/run_M.sh#L176-L200)

**R7 · §5.1, dòng 38–50.** Quy mô chín bộ dữ liệu và ghi chú ETTm lấy mẫu 15 phút đã đúng. Bổ sung nguồn vào bảng hiện có cho ETT (ETDataset), Traffic (PeMS), Electricity (UCI), Exchange-Rate (Lai và cộng sự), Weather (trạm Jena) và ILI (CDC Hoa Kỳ). Sửa đại lượng của Traffic thành *tỷ lệ chiếm dụng đường* và ghi rõ ILI theo dõi bệnh có triệu chứng giống cúm. Có thể dẫn chung Phụ lục B.1 cho các nguồn này. [AAAI, Bảng 1](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Phụ lục B.1](https://arxiv.org/pdf/2205.13504v3#page=9)

**R8 · §5.3–5.4, dòng 62–77.** Bảng 2 dùng FEDformer bản **Fourier**. Trong ký hiệu $\hat X_i=W X_i$ của bài báo, $W\in\mathbb R^{T\times L}$. NLinear trừ rồi cộng lại giá trị cuối từng biến nhằm giảm ảnh hưởng của dịch chuyển phân phối. Giữ danh sách dấu `*` đã đọc đúng: Linear, NLinear, DLinear, Pyraformer và Repeat do nhóm Zeng triển khai. Riêng **trong Bảng 2**, ba cột FEDformer, Autoformer và Informer lấy kết quả từ công trình FEDformer. Sửa thêm trích dẫn ở dòng 63: bài AAAI ghi “Xu et al.” nhưng kỷ yếu NeurIPS liệt kê Haixu Wu là tác giả đầu, nên dùng **Wu et al. (2021)** khi dẫn bài Autoformer. [AAAI, tr. 4–5](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Autoformer, NeurIPS 2021](https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html)

#### Mục 6 · Kết quả và thảo luận

**R9 · §6.1, dòng 88–100.** Giữ hai mức giảm MSE so với FEDformer mà Danh tính đúng, khoảng 30% trên Traffic và 46% trên Exchange-Rate. Ghi 20–50% là mức tác giả nêu cho nhiều trường hợp. Bỏ định nghĩa `IMP.` luôn lấy Transformer tốt nhất làm mốc. Chẳng hạn trên ILI ở $T=24$, mức 48% khớp với FEDformer dù bảng in MSE thấp hơn cho Pyraformer. [AAAI, Bảng 2 và phần thảo luận](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

Để hoàn thành ý so sánh ba biến thể, chỉ cần thêm một câu ngay ở ví dụ Exchange-Rate đã chọn. Tại $T=720$, DLinear đạt MSE 0.643, thấp hơn Linear (0.964) và NLinear (1.033). [Bảng 2](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

**R4 · Ưu tiên cao · §6.3.B, dòng 114–117 · Bảng 5.** Trên Exchange-Rate tại $T=96$, tính mức thay đổi MSE khi xáo trộn bằng $100\,(\mathrm{Shuf.}-\mathrm{Ori.})/\mathrm{Ori.}$. Dấu dương nghĩa là lỗi tăng. [AAAI, Bảng 5](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)

| Mô hình | MSE gốc | MSE xáo trộn | Thay đổi MSE |
| --- | ---: | ---: | ---: |
| Linear | 0.080 | 0.133 | +66.25% |
| FEDformer | 0.161 | 0.160 | −0.62% |
| Autoformer | 0.152 | 0.158 | +3.95% |
| Informer | 0.952 | 1.004 | +5.46% |

**27.26%** là số tác giả in cho Linear ở dòng `Average Drop` qua bốn horizon. Với riêng $T=96$, dùng **+66.25%** và sửa câu nói chung cả ba Transformer thay đổi dưới 1%. [AAAI, Bảng 5](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)

**R5 · §6.3.A và §6.3.D, dòng 110–111, 129.** Ở Hình 4, viết MSE của nhóm tuyến tính “nhìn chung giảm” khi tăng $L$ và bỏ mốc bão hòa chung $L=96$ cho Transformer. Ở Bảng 4, sửa “liên tục giảm” thành “Linear cuối cùng có lỗi thấp hơn Informer ban đầu”. Chính ví dụ của Danh đã cho thấy bước đầu tăng từ 0.847 lên 1.003. [AAAI, Hình 4 và Bảng 4](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6)

**R6 · §6.1–6.4 · Phạm vi của bằng chứng.**

- **Hình 3 và overfit, dòng 100–111.** Hình 3 cho thấy DLinear bám mức nền sát hơn trong ví dụ Electricity này. Bỏ khẳng định phép phân rã là nguyên nhân. Khi bàn về Exchange-Rate và Hình 4, dùng “tác giả cho rằng mô hình có thể overfit vào nhiễu”. Danh đã ghi đúng chênh lệch horizon giữa chú thích Hình 3 và phần văn bản. [AAAI, tr. 5–6](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)
- **Thứ tự thời gian, dòng 117 và 126.** Có thể thay hai câu khẳng định về tính bất biến và việc mô hình “mất hoàn toàn” thứ tự bằng chính quan sát của Danh. Trên Traffic ở $T=96$, bỏ positional embedding làm MSE của Informer tăng từ 0.719 lên 1.035. Điều đó cho thấy thông tin vị trí có ích trong thí nghiệm này. [AAAI, Bảng 5–6](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)
- **Chi phí, dòng 132–140.** Giữ số liệu và cấu hình đo ở Bảng 8. Để tránh gộp hai tỷ số tham số thành “gấp ~150 lần”, có thể dùng trực tiếp các số gốc của DLinear (139.7K), FEDformer (20.68M) và Autoformer (14.91M). Giới hạn kết luận về tốc độ ở **suy luận trên Electricity**. Bảng 8 không đo tốc độ huấn luyện hay xác định phần cứng tối thiểu. [AAAI, Bảng 8](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)
- **Giới hạn, dòng 142.** Sửa nhận xét gộp cả chín bộ dữ liệu là trơn hoặc có chu kỳ rõ. Chính bài báo dùng Exchange-Rate làm ví dụ về chuỗi phi chu kỳ. Giữ hai giới hạn về năng lực mô hình và tương quan giữa các biến, cùng câu hỏi mở Danh đã viết. [AAAI, tr. 5](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)

### Nguyên · Kết quả rà lại mục 1–3

| Mục, đoạn | Góp ý khi rà bản nháp | Căn cứ đối chiếu | Kết quả ở bản hiện tại |
| --- | --- | --- | --- |
| 1, **Bài toán** và **IMS/DMS** | Bản đầu lặp ý, có lỗi gõ `quá kh ứ` và chưa dẫn người đọc vào câu hỏi nghiên cứu đủ nhanh. Cách nói về ưu thế DMS cũng cần tránh khiến người đọc hiểu là luôn chính xác hơn. | PDF tr. 1–3, đặc biệt *Preliminaries* tr. 2. | **Đã xử lý:** Có tóm tắt đầu bài, bảng IMS/DMS ngắn hơn, nêu cả nguy cơ tích lũy sai số của IMS và giới hạn của DMS. Đã kiểm tra lại. |
| 2, **Các hướng trước Transformer** và **Bảng 2** | Cần giải thích ngắn ARIMA, GBRT, RNN/CNN; đồng thời phân biệt các mô hình làm bối cảnh với tám phương pháp thực sự có kết quả trong Bảng 2. | PDF tr. 1, 3–5; [phụ lục A bản arXiv v3, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9). | **Đã xử lý:** Mục 2.1 giải thích các hướng cũ bằng lời ngắn; mục 2.4 tách danh sách đối chứng khỏi các tên chỉ được nhắc tới. Đã kiểm tra lại. |
| 2, **Bốn Transformer đối chứng** | Bảng cũ dày thuật ngữ, khó thấy mỗi mô hình làm gì. | PDF tr. 2–3, Hình 1; *Compared methods* tr. 5. | **Đã xử lý:** Bảng ba cột tóm tắt kỹ thuật và ý chính của Informer, Autoformer, FEDformer (Fourier), Pyraformer; ghi rõ cả bốn dùng DMS. Đã kiểm tra lại. |
| 3, **Linear/DLinear/NLinear** | Công thức và chi tiết mã xuất hiện liên tiếp, khiến luồng đầu vào → biến đổi → dự báo khó theo dõi. | PDF tr. 2–5, Hình 2; [mã Linear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/Linear.py), [DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/DLinear.py), [NLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/NLinear.py). | **Đã xử lý:** Có bảng so sánh trước phần công thức, ví dụ tính tay cho từng biến thể và ghi chú riêng về bias, `individual`, đệm biên. Đã kiểm tra lại. |
| 3, **Ví dụ DLinear và NLinear** | Ví dụ DLinear cũ cho kết quả trung bình trượt sai; ví dụ NLinear gọi phép cộng 90 là “tăng gấp 10 lần”. | [Phụ lục B.2, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9); [mã DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/DLinear.py); PDF tr. 5 về NLinear. | **Đã xử lý:** Ví dụ DLinear dùng 25 điểm và tính đúng trung bình $15{,}2$, phần dư $4{,}8$; ví dụ NLinear ghi rõ dịch chuyển cộng $90$. Đã tính và kiểm tra lại. |
| 3, **Mục tiêu học và huấn luyện** | Cần giữ rõ loss tính trên $T$ bước tương lai, cách tối ưu và phân biệt ví dụ minh họa với kết quả của bài báo. | [Mã loss và Adam](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L42-L47), [vòng lặp huấn luyện](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L116-L190). | **Đạt:** Có công thức MSE cho lô $B\times T\times C$, ví dụ tính tay và mô tả Adam, validation, dừng sớm. Đã kiểm tra lại. |

## Đánh giá hiện tại của Nguyên · Mục 1–3

Bản hiện tại đáp ứng các ý được giao trong §3.2: bài toán và giả thuyết, phương pháp đối chứng, đầu vào/đầu ra, ba biến thể, trọng số dùng chung, MSE và cách huấn luyện. Các ví dụ số đã được kiểm tra; văn phong gần gũi giúp team nắm cơ chế trước khi trích thông tin. Phần mô hình vẫn dài vì giữ cả công thức lẫn ví dụ, nên người đọc có thể xem bảng tổng quan trước rồi mới đọc phần tính toán.

| Tiêu chí | Điểm tham khảo /10 | Căn cứ chấm |
| --- | ---: | --- |
| Độ đúng và bám nguồn | **9** | Công thức và ví dụ khớp PDF, phụ lục và mã trong phạm vi đã rà; phân biệt giả thuyết với kết luận có điều kiện. |
| Mức độ bao phủ và chi tiết | **9** | Đủ các ý mục 1–3, có giải thích, ví dụ và nguồn để team trích chọn. |
| Dễ đọc, trải nghiệm người đọc | **8,5** | Có tóm tắt đầu bài và bảng để đọc lướt; phần công thức vẫn đòi hỏi đọc chậm. |
| Tổng thể | **8,8** | Đạt mục đích tài liệu nội bộ để học và tra cứu; báo cáo cuối cần chọn lọc và diễn đạt theo văn phong của báo cáo. |
