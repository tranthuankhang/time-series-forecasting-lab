# Phân tích thí nghiệm · Mục 4–6

Bản phân tích phục vụ **Mục 4–6 của §3.2** trong [đề Lab 03](../assignment-and-paper/lab-03-guidelines.pdf#page=2), thực hiện theo phân công tại [Danh-task.md](../analysis_tasks/Danh-task.md). Các số liệu kết quả chính, bảng biểu và nhận định được đối chiếu từ bài báo khoa học *Are Transformers Effective for Time Series Forecasting?* (Zeng et al., AAAI 2023, [PDF bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf)); các chi tiết bổ trợ về dữ liệu, cấu hình và quy trình thực nghiệm được xác minh qua [Phụ lục B bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9) và [mã nguồn công khai của nhóm Zeng](https://github.com/cure-lab/LTSF-Linear) theo đúng phần sử dụng.

---

## 4. Chỉ số đánh giá

Trong bài toán dự báo chuỗi thời gian dài hạn (Long-term Time Series Forecasting - LTSF), tác giả kế thừa thiết lập từ các công trình trước đó (Informer, Autoformer, FEDformer) và sử dụng hai chỉ số đánh giá tiêu chuẩn là **MSE** (Mean Squared Error) và **MAE** (Mean Absolute Error) (*PDF tr. 5, Experimental Settings – Evaluation metric; tr. 4, Bảng 2*).

### Công thức toán học
Giả sử ta cần dự báo một chuỗi thời gian đa biến với độ dài tương lai là $T$ bước và số lượng biến (kênh) là $C$. Gọi $y_{t, c}$ là giá trị thực tế (ground truth) và $\hat{y}_{t, c}$ là giá trị do mô hình dự báo tại bước thời gian $t$ ($t = 1, \dots, T$) đối với biến thứ $c$ ($c = 1, \dots, C$). Mỗi cửa sổ dự báo gồm $T$ bước và $C$ biến, nên có $T \times C$ giá trị trong một cửa sổ dự báo để tính sai số:

1. **Mean Squared Error (MSE - Sai số bình phương trung bình):**
   $$\text{MSE} = \frac{1}{T \cdot C} \sum_{t=1}^{T} \sum_{c=1}^{C} (y_{t, c} - \hat{y}_{t, c})^2$$

2. **Mean Absolute Error (MAE - Sai số tuyệt đối trung bình):**
   $$\text{MAE} = \frac{1}{T \cdot C} \sum_{t=1}^{T} \sum_{c=1}^{C} |y_{t, c} - \hat{y}_{t, c}|$$

### Cách tính toán trên tập kiểm thử (Test Set)
Theo mã thực nghiệm công khai của nhóm Zeng ở những cấu hình áp dụng ([Hàm kiểm thử `test()`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L234-L265); [Hàm tính sai số `metric()`](https://github.com/cure-lab/LTSF-Linear/blob/main/utils/metrics.py#L15-L20)), sai số trên tập test được tính bằng cách lấy trung bình qua tất cả các cửa sổ dự báo, các bước dự báo và các biến được đánh giá. Do các cửa sổ trong cùng một cấu hình thực nghiệm đều có cùng kích thước ($T \times C$), MSE trên toàn bộ tập test có thể diễn đạt tương đương là lấy trung bình cộng MSE của từng cửa sổ dự báo riêng lẻ; MAE được lấy trung bình tương tự.

Đặc biệt, mã kiểm thử của tác giả tính toán lỗi trực tiếp trên dữ liệu đã được chuẩn hóa z-score theo từng biến (sử dụng giá trị trung bình và độ lệch chuẩn tính trên tập huấn luyện, xem [`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py#L40-L48)), chứ không hoàn nguyên về đơn vị đo gốc trước khi tính metric.

### Bản chất đo lường và tính phù hợp trong LTSF
LTSF về bản chất là bài toán hồi quy (regression) dự báo giá trị số liên tục theo thời gian. Cả MSE và MAE đều phù hợp cho bài toán này, với quy ước chung: **giá trị càng thấp thì chất lượng dự báo càng tốt (lower is better)** (*PDF tr. 4, Bảng 2*).
* **MAE (Đo độ lớn sai số tuyệt đối trung bình):** Sử dụng khoảng cách tuyệt đối $|y - \hat{y}|$, MAE phản ánh độ lớn sai số tuyệt đối trung bình giữa giá trị dự báo và giá trị thực tế trên thang đo đã chuẩn hóa. MAE phân bổ trọng số tuyến tính cho mọi mức độ sai số nên ít bị chi phối thái quá bởi các giá trị ngoại lai.
* **MSE (Phạt mạnh sai số lớn):** Do sai số được nâng lên lũy thừa bậc hai $(y - \hat{y})^2$, MSE phạt rất nặng các bước dự báo có sai lệch lớn, thúc đẩy mô hình tránh các sai số nghiêm trọng.

Tuy nhiên, MSE và MAE là các chỉ số vô hướng tổng hợp toàn bộ sai lệch trên các bước và các biến, nên bản thân giá trị MSE không thể giúp ta xác định cụ thể lỗi sai đến từ hiện tượng lệch pha thời gian hay sai lệch về biên độ dao động (*PDF tr. 5*).

---

## 5. Dữ liệu và thí nghiệm

### 5.1. Mô tả 9 bộ dữ liệu thực nghiệm (Benchmark Datasets)
Tác giả tiến hành thực nghiệm trên 9 bộ dữ liệu chuỗi thời gian đa biến thực tế phổ biến trong nghiên cứu LTSF (*PDF tr. 4, Bảng 1; tr. 5, Experimental Settings – Dataset*; [Phụ lục B.1, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9)):

| STT | Bộ dữ liệu | Nguồn dữ liệu | Số biến ($C$) | Chiều dài (Timesteps) | Chu kỳ lấy mẫu (Granularity) | Đại lượng và đặc trưng chính |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | **ETTh1** | ETDataset | 7 | 17.420 | 1 giờ (1hour) | Nhiệt độ dầu và phụ tải máy biến áp điện lực (trạm 1, ~2 năm). |
| 2 | **ETTh2** | ETDataset | 7 | 17.420 | 1 giờ (1hour) | Nhiệt độ dầu và phụ tải máy biến áp điện lực (trạm 2). |
| 3 | **ETTm1** | ETDataset | 7 | 69.680 | 15 phút (15min)* | Dữ liệu máy biến áp trạm 1. *(Bảng 1 của bài AAAI in nhầm 5min, theo Phụ lục B.1 và dữ liệu gốc là 15min)*. |
| 4 | **ETTm2** | ETDataset | 7 | 69.680 | 15 phút (15min)* | Dữ liệu máy biến áp trạm 2. *(Bảng 1 của bài AAAI in nhầm 5min, theo Phụ lục B.1 và dữ liệu gốc là 15min)*. |
| 5 | **Traffic** | PeMS | 862 | 17.544 | 1 giờ (1hour) | Tỷ lệ chiếm dụng đường (road occupancy rates) trên cao tốc California ($C=862$ cảm biến), tính chu kỳ mạnh. |
| 6 | **Electricity** | UCI | 321 | 26.304 | 1 giờ (1hour) | Lượng điện tiêu thụ của 321 khách hàng, thể hiện xu hướng và chu kỳ rõ. |
| 7 | **Exchange-Rate** | Lai và cộng sự (2017) | 8 | 7.588 | 1 ngày (1day) | Tỷ giá hối đoái hàng ngày của 8 quốc gia, chuỗi tài chính nhiều biến động, không có chu kỳ cố định. |
| 8 | **Weather** | Trạm Jena | 21 | 52.696 | 10 phút (10min) | 21 chỉ số khí tượng thời tiết (nhiệt độ, độ ẩm...), có chu kỳ ngày/năm. |
| 9 | **ILI** | CDC Hoa Kỳ | 7 | 966 | 1 tuần (1week) | Dữ liệu về bệnh có triệu chứng giống cúm (Influenza-Like Illness), số mẫu rất ngắn ($N=966$), chu kỳ năm. |

### 5.2. Thiết lập dự báo (Forecasting Setup)
* **Cửa sổ quan sát quá khứ (Look-back window $L$):** Theo [Phụ lục B.2, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9), độ dài nhìn lại mặc định được thiết lập là $L = 336$ bước cho nhóm LTSF-Linear và $L = 96$ bước cho các mô hình Transformer. Riêng bộ dữ liệu **ILI** được cấu hình theo phạm vi từng script: script DLinear của nhóm Zeng dùng $L = 104$ ([Script DLinear `ili.sh`](https://github.com/cure-lab/LTSF-Linear/blob/main/scripts/EXP-LongForecasting/Linear/ili.sh)), còn script công khai của FEDformer dùng $L = 36$ bước ([Script FEDformer `run_M.sh`](https://github.com/MAZiqing/FEDformer/blob/master/scripts/run_M.sh#L176-L200)).
* **Cửa sổ lọc xu hướng của DLinear:** DLinear sử dụng bộ lọc trung bình trượt với kích thước cửa sổ cố định là 25 bước để phân tách thành phần xu hướng và phần dư ([Phụ lục B.2, tr. 9 bản arXiv v3](https://arxiv.org/pdf/2205.13504v3#page=9); *PDF tr. 4–5*).
* **Độ dài dự báo tương lai (Forecasting Horizon $T$):**
  - Với 8 bộ dữ liệu thông thường: $T \in \{96, 192, 336, 720\}$ bước (*PDF tr. 4, Bảng 2*).
  - Với ILI: $T \in \{24, 36, 48, 60\}$ bước (*PDF tr. 4, Bảng 2*).
* **Phương thức dự báo:** Thống nhất sử dụng chiến lược dự báo đa bước trực tiếp (Direct Multi-step - DMS) cho toàn bộ $T$ bước trong một lần suy luận (*PDF tr. 2, Preliminaries*).

### 5.3. Quy trình thực nghiệm (Experimental Pipeline)
Quy trình thực nghiệm được xác thực theo mã nguồn công khai của nhóm Zeng ở những cấu hình áp dụng ([`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py); [`exp_main.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py)):
1. **Phân chia tập dữ liệu theo thời gian (Train / Validation / Test):**
   - Theo cách chia trong [`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py#L40-L48), bốn bộ dữ liệu ETT (ETTh1, ETTh2, ETTm1, ETTm2) được chia theo mốc thời gian: 12 tháng đầu cho tập huấn luyện (train), 4 tháng tiếp theo cho tập kiểm định (validation), và 4 tháng cuối cho tập kiểm thử (test), với quy ước mỗi tháng gồm 30 ngày (ví dụ với ETTh là $12 \times 30 \times 24$ bước cho train, $4 \times 30 \times 24$ bước cho validation và $4 \times 30 \times 24$ bước cho test).
   - Năm bộ dữ liệu còn lại (Traffic, Electricity, Exchange-Rate, Weather, ILI) sử dụng lớp `Dataset_Custom` trong [`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py#L217-L222) với tỷ lệ phân chia xấp xỉ 70% train, 10% validation và 20% test theo trật tự thời gian.
2. **Tiền xử lý và chuẩn hóa:** Từng biến số được chuẩn hóa độc lập (z-score normalization) bằng giá trị trung bình (mean) và độ lệch chuẩn (standard deviation) tính riêng trên tập huấn luyện của biến đó ([`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py#L40-L48)), tránh rò rỉ dữ liệu (data leakage).
3. **Tạo cửa sổ trượt:** Mỗi mẫu thực nghiệm được trích xuất bằng một cửa sổ trượt gồm $L$ bước liên tiếp trong quá khứ làm đặc trưng đầu vào và $T$ bước kế tiếp ngay sau đó làm nhãn mục tiêu tương lai ([`data_loader.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/data_provider/data_loader.py#L60-L75)).
4. **Huấn luyện và tối ưu:** Theo mã huấn luyện ([`exp_main.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L130-L170)), các mô hình được huấn luyện bằng bộ tối ưu hóa Adam với hàm mất mát MSE loss tính trên $T$ bước dự báo.
5. **Chọn checkpoint và dừng sớm:** Tập validation được dùng để theo dõi loss sau mỗi epoch; mã áp dụng cơ chế dừng sớm (early stopping) khi validation loss không còn giảm và lưu lại checkpoint có kết quả validation tốt nhất ([`exp_main.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L173-L194)). Checkpoint này sau đó được tải lên tập test độc lập để tính toán và báo cáo các chỉ số MSE và MAE ([`exp_main.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L234-L265)).

### 5.4. Các phương pháp đối chứng (Compared Methods)
Bài báo so sánh ba nhóm mô hình (*PDF tr. 4, Bảng 2; tr. 5, Compared methods*):
1. **Nhóm mô hình Transformer (LTSF-Transformers):**
   - **FEDformer (bản Fourier):** Phiên bản sử dụng phép biến đổi Fourier (Zhou et al., ICML 2022).
   - **Autoformer:** Mô hình tích hợp cơ chế Auto-Correlation và phân rã chuỗi bên trong khối xử lý (Wu et al., NeurIPS 2021).
   - **Informer:** Mô hình với cơ chế ProbSparse Attention (Zhou et al., AAAI 2021).
   - **Pyraformer:** Mô hình chú ý đa tỷ lệ hình kim tự tháp (Liu et al., ICLR 2022).
2. **Nhóm mô hình tuyến tính đề xuất (LTSF-Linear):**
   - **Linear:** Một lớp tuyến tính với ma trận trọng số $W \in \mathbb{R}^{T \times L}$ ánh xạ trực tiếp từ $L$ điểm quá khứ sang $T$ bước tương lai theo trục thời gian, chia sẻ chung trọng số cho mọi biến số độc lập ($\hat{X}_i = W X_i$).
   - **DLinear:** Phân tách chuỗi quá khứ thành thành phần xu hướng bằng Moving Average 25 bước và phần dư, sau đó áp dụng hai lớp Linear riêng biệt trên từng thành phần rồi cộng kết quả lại.
   - **NLinear (Normalized Linear):** Trừ giá trị quan sát cuối cùng của từng biến trong cửa sổ nhìn lại ($X_i - X_{L, i}$) để đưa mức nền về 0 trước khi đi qua lớp Linear, sau đó cộng lại giá trị cuối này vào kết quả dự báo nhằm giảm ảnh hưởng của hiện tượng dịch chuyển phân phối (distribution shift).
3. **Mô hình ngây thơ không tham số (Naive Baseline):**
   - **Closest Repeat (Repeat):** Lấy giá trị tại bước thời gian cuối cùng của cửa sổ nhìn lại và lặp lại liên tục cho toàn bộ $T$ bước tương lai ($\hat{X}_{L+t} = X_L, \forall t \in [1, T]$), không qua huấn luyện, dùng làm mốc sàn đối chứng DMS.

### 5.5. Nguồn số liệu và môi trường thực nghiệm
* **Căn cứ nguồn số liệu (Dấu `*` trong Bảng 2, tr. 4):**
  - Chú thích chân Bảng 2 (*PDF tr. 4*) nêu rõ: *"Methods\* are implemented by us; Other results are from FEDformer (Zhou et al. 2022)."*
  - Theo đó, các mô hình mang dấu `*` gồm `Linear*`, `NLinear*`, `DLinear*`, `Pyraformer*` và `Repeat*` do chính nhóm tác giả Zeng và cộng sự tự triển khai mã nguồn và chạy thực nghiệm.
  - Trong phạm vi Bảng 2, số liệu của ba cột **FEDformer**, **Autoformer** và **Informer** được trích xuất trực tiếp từ kết quả đã công bố trong bài báo FEDformer (Zhou et al., ICML 2022).
* **Môi trường cài đặt và cấu hình phần cứng:**
  - Môi trường cài đặt phần mềm theo hướng dẫn chính thức từ repo của tác giả: **Python 3.6.9** và **PyTorch 1.9.0** ([README repo](https://github.com/cure-lab/LTSF-Linear#environment-requirements); [requirements.txt](https://github.com/cure-lab/LTSF-Linear/blob/main/requirements.txt)).
  - Phần cứng đo lường: Card đồ họa **NVIDIA Titan Xp GPU** được tác giả báo cáo cụ thể gắn với phép đo hiệu năng suy luận ở Bảng 8 trên bộ dữ liệu Electricity với cấu hình $L=96, T=720$ (*PDF tr. 7, Bảng 8*).
  - **Ví dụ cấu hình huấn luyện DLinear trên Electricity:** Trong script công khai [`scripts/EXP-LongForecasting/Linear/electricity.sh`](https://github.com/cure-lab/LTSF-Linear/blob/main/scripts/EXP-LongForecasting/Linear/electricity.sh), script ghi đè tham số với `batch_size=16` và `learning_rate=0.001` ở cả bốn horizon ($T \in \{96, 192, 336, 720\}$); hai số `32` và `0.0001` cùng số epoch tối đa 10 và patience 3 là cấu hình mặc định trong chương trình ([`run_longExp.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/run_longExp.py#L59-L65)) chứ không phải giá trị được áp dụng cho batch size và learning rate khi chạy script này. Quá trình huấn luyện sử dụng bộ tối ưu hóa Adam theo mã huấn luyện ([`exp_main.py`](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L42-L47)), và do script không ghi đè số epoch hay hệ số dừng sớm, chương trình kế thừa cấu hình mặc định là tối đa 10 epoch với patience 3. Phát biểu này giới hạn trong phạm vi cấu hình của script công khai được khảo sát.

---

## 6. Kết quả và thảo luận

### 6.1. Kết quả định lượng tổng thể (PDF tr. 4, Bảng 2; tr. 5)
Trong kết quả thực nghiệm trên 9 bộ dữ liệu, nhóm tác giả nêu rằng các biến thể LTSF-Linear vượt trội so với mô hình SOTA FEDformer trong nhiều trường hợp với mức cải thiện lỗi MSE từ **20% đến 50%** (*PDF tr. 5, Quantitative results*).

Cột **IMP.** trong Bảng 2 phản ánh mức giảm sai số MSE của mô hình tuyến tính tốt nhất so với mô hình Transformer đối chứng (*PDF tr. 4, chú thích Bảng 2: "IMP. is the best result of linear models compared to the results of Transformer-based solutions"*). Đáng lưu ý, cột này không phải lúc nào cũng lấy mô hình Transformer có MSE thấp nhất trong bảng làm mốc:
* **Ví dụ ngoại lệ trên ILI tại $T = 24$ (*PDF tr. 4, Bảng 2*):** NLinear đạt MSE $1.683$, trong khi FEDformer có MSE $3.228$ và Pyraformer đạt MSE $1.420$. Mức ghi nhận **IMP. = 48%** khớp chính xác với tỷ lệ cải thiện so với FEDformer ($100 \times (3.228 - 1.683) / 3.228 \approx 47.9\%$), mặc dù Pyraformer có MSE in trong bảng thấp hơn.

#### Hai trường hợp tiêu biểu phân tích so sánh:
1. **Bộ dữ liệu Traffic tại horizon $T = 96$ (*PDF tr. 4, Bảng 2*):**
   - FEDformer: $\text{MSE} = 0.587, \text{MAE} = 0.366$.
   - Autoformer: $\text{MSE} = 0.613$; Informer: $\text{MSE} = 0.719$.
   - Nhóm LTSF-Linear: Cả ba phiên bản Linear, NLinear, DLinear đều đạt $\text{MSE} = 0.410$, với MAE dao động từ $0.279$ đến $0.282$.
   - **Mức cải thiện so với FEDformer:** Đạt khoảng **30%** ($100 \times (0.587 - 0.410) / 0.587 \approx 30.15\%$). Trên bộ dữ liệu có số chiều rất lớn (862 biến), các mô hình tuyến tính chỉ ánh xạ theo chiều thời gian mà không cần cơ chế chú ý liên biến vẫn đạt sai số thấp hơn đáng kể so với các Transformer phức tạp.
2. **Bộ dữ liệu Exchange-Rate tại horizon dài $T = 720$ (*PDF tr. 4, Bảng 2*):**
   - Các mô hình Transformer: FEDformer đạt $\text{MSE} = 1.195, \text{MAE} = 0.841$; Autoformer đạt $\text{MSE} = 1.447, \text{MAE} = 0.941$; Informer suy giảm với $\text{MSE} = 2.478, \text{MAE} = 1.310$; Pyraformer đạt $\text{MSE} = 1.943, \text{MAE} = 1.206$.
   - So sánh giữa ba biến thể tuyến tính: DLinear đạt $\text{MSE} = 0.643, \text{MAE} = 0.601$, thấp hơn rõ rệt so với Linear ($\text{MSE} = 0.964, \text{MAE} = 0.750$) và NLinear ($\text{MSE} = 1.033, \text{MAE} = 0.780$). So với FEDformer, DLinear giảm lỗi MSE khoảng **46%** ($100 \times (1.195 - 0.643) / 1.195 \approx 46.19\%$).
   - **So sánh với baseline Closest Repeat:** Mô hình không tham số `Repeat` đạt $\text{MSE} = 0.823, \text{MAE} = 0.681$, cho kết quả tốt hơn Linear ($\text{MSE} = 0.964$), NLinear ($\text{MSE} = 1.033$) và toàn bộ bốn mô hình Transformer đối chứng (FEDformer $1.195$, Autoformer $1.447$, Pyraformer $1.943$, Informer $2.478$); trong khi đó, DLinear ($\text{MSE} = 0.643$) vẫn đạt kết quả tốt nhất. Nhóm tác giả lý giải rằng trên chuỗi tỷ giá tài chính không có tính chu kỳ, các Transformer có thể dễ bị overfit vào các biến động nhiễu ngắn hạn trong tập huấn luyện, dẫn đến dự báo sai lệch xu hướng dài hạn (*PDF tr. 5*).

### 6.2. Kết quả định tính (PDF tr. 5, Hình 3)
Hình 3 biểu diễn dạng sóng dự báo của các mô hình trên một chuỗi cụ thể thuộc tập **Electricity** (Sequence 1951, Variate 36):
- Trong ví dụ trực quan này, các mô hình Transformer (Informer, Autoformer, FEDformer) gặp khó khăn trong việc nắm bắt đúng biên độ dao động và mức nền (scale và bias) của dữ liệu tương lai.
- Ngược lại, dự báo của DLinear bám sát mức nền của chuỗi thực tế (ground truth) hơn trong ví dụ Electricity được vẽ.
- *Điểm chưa thống nhất về số liệu:* Phần chú thích bên dưới của Hình 3 (*PDF tr. 5*) ghi cấu hình đầu ra $T=192$, trong khi phần lời văn ở mục *Qualitative results* (*PDF tr. 5, cột phải*) lại ghi horizon 336 bước. Đây là điểm chưa thống nhất trong khâu biên tập của bài báo gốc; bài viết sử dụng cách diễn đạt trung tính và để ngỏ giá trị thực tế đã dùng để vẽ dạng sóng này.

### 6.3. Các nghiên cứu bóc tách (Ablation Studies)

#### A. Khả năng tận dụng độ dài cửa sổ nhìn lại $L$ (PDF tr. 6, Hình 4)
- Thí nghiệm khảo sát $L \in \{24, \dots, 720\}$ cho bài toán dự báo dài hạn $T=720$ trên bộ dữ liệu Electricity: Hình 4 cho thấy sai số MSE của nhóm mô hình tuyến tính (Linear, NLinear, DLinear) nhìn chung giảm khi độ dài nhìn lại $L$ tăng lên.
- Với các mô hình Transformer đối chứng, khi tăng $L$, sai số có xu hướng duy trì ổn định hoặc tăng lên tùy mô hình. Tác giả nhận định một khả năng là khi chuỗi đầu vào quá dài, các mô hình Transformer có xu hướng overfit vào nhiễu thời gian thay vì trích xuất được thêm thông tin hữu ích (*PDF tr. 5–6*).

#### B. Thử nghiệm xáo trộn chuỗi và thứ tự thời gian (PDF tr. 7, Bảng 5)
Tác giả thử nghiệm hai chiến lược làm biến dạng thứ tự thời gian của chuỗi đầu vào: xáo trộn ngẫu nhiên toàn bộ chuỗi (**Shuf.**) hoặc hoán đổi nửa đầu với nửa sau của chuỗi (**Half-Ex.**).

Mức thay đổi sai số khi xáo trộn được tính bằng công thức:
$$\Delta\text{MSE} (\%) = 100 \times \frac{\text{MSE}_{\text{Shuf.}} - \text{MSE}_{\text{Ori.}}}{\text{MSE}_{\text{Ori.}}}$$
trong đó giá trị dương ($+$) biểu thị sai số tăng (hiệu năng giảm), và giá trị âm ($-$) biểu thị sai số giảm.

Trên tập **Exchange-Rate tại $T=96$** (*PDF tr. 7, Bảng 5*):
- **Linear:** MSE tăng từ $0.080$ lên $0.133$, tương ứng mức sai số tăng **+66.25%**. (Con số **27.26%** được in ở hàng `Average Drop` trong Bảng 5 là mức thay đổi trung bình của Linear qua cả bốn horizon $T \in \{96, 192, 336, 720\}$).
- **FEDformer:** MSE thay đổi từ $0.161$ sang $0.160$ (**−0.62%**).
- **Autoformer:** MSE tăng từ $0.152$ lên $0.158$ (**+3.95%**).
- **Informer:** MSE tăng từ $0.952$ lên $1.004$ (**+5.46%**).

*Nhận xét:* Mô hình Linear chịu tác động mạnh khi trật tự thời gian bị phá vỡ vì các trọng số trong ma trận $W$ gắn liền với từng vị trí thời gian cố định. Với các Transformer, mức biến động sai số ở kịch bản này nhỏ hơn nhiều so với Linear, cho thấy sự nhạy cảm khác nhau đối với trật tự thời gian giữa hai nhóm kiến trúc (*PDF tr. 7*).

#### C. Ảnh hưởng của các chiến lược Embedding (PDF tr. 7, Bảng 6)
Khảo sát các thành phần nhúng trên bộ dữ liệu Traffic ($L=96$):
- Với mô hình **Informer** tại $T = 96$:
  - Cấu hình đầy đủ (`All`): $\text{MSE} = 0.719$.
  - Khi loại bỏ Positional Embedding (`wo/Pos.`): $\text{MSE}$ tăng lên **$1.035$** (tăng $+0.316$).
  - Khi loại bỏ Temporal Timestamp Embedding (`wo/Temp.`): $\text{MSE} = 0.754$.
  - Khi loại bỏ cả hai (`wo/Pos.-Temp.`): $\text{MSE} = 1.038$.
- *Nhận xét:* Trên Traffic tại $T=96$, khi bỏ positional embedding (`wo/Pos.`), MSE của Informer tăng từ $0.719$ lên $1.035$. Kết quả cho thấy thông tin vị trí có ích trong cấu hình được khảo sát (*PDF tr. 7, Bảng 6*).

#### D. Quá trình tối giản Informer thành Linear (PDF tr. 6, Bảng 4)
Tác giả tiến hành tối giản từng bước từ Informer về Linear: thay thế các lớp self-attention bằng lớp tuyến tính (`Att.-Linear`), loại bỏ FFN và các thành phần phụ trợ chỉ giữ embedding và linear (`Embed + Linear`), và cuối cùng là mô hình một lớp tuyến tính (`Linear`).

Xét trên tập **Exchange-Rate tại $T=96$**:
- Informer ban đầu đạt $\text{MSE} = 0.847$.
- Bước đầu thay attention bằng linear (`Att.-Linear`), MSE tăng lên $1.003$.
- Khi tiếp tục rút gọn (`Embed + Linear`), MSE giảm xuống $0.173$.
- Cuối cùng, mô hình `Linear` chỉ một lớp đạt $\text{MSE} = 0.084$.

Mô hình Linear cuối cùng có sai số thấp hơn đáng kể so với Informer ban đầu (từ 0.847 xuống 0.084), đặt ra câu hỏi về mức độ cần thiết của các khối kiến trúc phức tạp trong các bài toán dự báo dài hạn được khảo sát (*PDF tr. 6*).

#### E. Đo lường hiệu năng suy luận và tài nguyên thực tế (PDF tr. 7, Bảng 8)
Phép đo hiệu năng thực tế được thực hiện trên tập **Electricity** với cấu hình $L=96, T=720$, chạy trên card đồ họa **NVIDIA Titan Xp GPU**; thời gian suy luận (Inference Time) được lấy trung bình qua 5 lần chạy độc lập:
* **DLinear:** $139.7\text{K}$ tham số, $0.04\text{G}$ MACs, thời gian suy luận $0.4\text{ ms}$, bộ nhớ GPU $687\text{ MiB}$.
* **FEDformer:** $20.68\text{M}$ tham số, $4.41\text{G}$ MACs, thời gian suy luận $40.5\text{ ms}$, bộ nhớ GPU $4143\text{ MiB}$.
* **Autoformer:** $14.91\text{M}$ tham số, $4.41\text{G}$ MACs, thời gian suy luận $164.1\text{ ms}$, bộ nhớ GPU $7607\text{ MiB}$.
* **Informer:** $14.39\text{M}$ tham số, $3.93\text{G}$ MACs, thời gian suy luận $49.3\text{ ms}$, bộ nhớ GPU $3869\text{ MiB}$.
* **Pyraformer:** $241.4\text{M}$ tham số, $0.80\text{G}$ MACs, thời gian suy luận $3.4\text{ ms}$, bộ nhớ GPU $7017\text{ MiB}$.

*Phạm vi nhận xét:* Trong phép đo suy luận cụ thể trên tập Electricity theo Bảng 8, DLinear có số lượng tham số nhỏ hơn nhiều và thời gian suy luận ngắn hơn so với FEDformer và Autoformer. Cần lưu ý rằng Bảng 8 chỉ đo lường thời gian suy luận và bộ nhớ khi chạy trên cấu hình này, không đo tốc độ huấn luyện hay xác định cấu hình phần cứng tối thiểu cần thiết cho từng mô hình.

### 6.4. Điểm mạnh, Giới hạn và Câu hỏi mở (PDF tr. 7, Conclusion & Future Work)
* **Điểm mạnh:**
  - Nhóm mô hình LTSF-Linear có cấu trúc đơn giản, khả năng giải thích rõ ràng (interpretable), số lượng tham số nhỏ và chi phí bộ nhớ suy luận thấp trong các cấu hình được đo.
  - Đạt độ chính xác cao hơn các Transformer đối chứng trên phần lớn các bộ dữ liệu benchmark được khảo sát.
* **Giới hạn của kết luận bài báo:**
  - Kết luận của bài báo dựa trên 9 bộ dữ liệu benchmark và các cấu hình thực nghiệm cụ thể được khảo sát. Các bộ dữ liệu này có đặc trưng khác nhau: nhiều bộ thể hiện tính chu kỳ rõ rệt (như Traffic, Electricity), nhưng cũng có bộ mang tính phi chu kỳ và nhiều nhiễu như Exchange-Rate.
  - LTSF-Linear có dung lượng mô hình hạn chế (limited capacity), khó có thể mô hình hóa các hàm quan hệ phi tuyến tính phức tạp khi dữ liệu đòi hỏi biểu diễn sâu.
  - Cấu hình mặc định xử lý độc lập từng biến theo trục thời gian (channel-independence), chưa trực tiếp khai thác mối tương quan chéo giữa các biến (cross-variable correlation).
* **Câu hỏi nghiên cứu mở:**
  - Bài báo gợi mở câu hỏi cho các nghiên cứu tiếp theo: Làm thế nào để thiết kế các kiến trúc mô hình vừa duy trì được tính đơn giản và hiệu quả trích xuất thời gian như mô hình tuyến tính, vừa có khả năng học các mối quan hệ phi tuyến và tương quan đa biến phức tạp mà không gặp phải hiện tượng overfit hoặc chi phí tính toán cao?

---

## Chi tiết cần xác minh

* **Sự không nhất quán về thông số giữa văn bản và hình vẽ ở Hình 3 (PDF tr. 5):**
  - Trong đoạn văn mục *Qualitative results* (*PDF tr. 5, cột phải*), tác giả viết: *"When the input length is 96 steps, and the output horizon is 336 steps, Transformers fail to capture the scale and bias of the future data."*
  - Tuy nhiên, phần chú thích bên dưới của **Hình 3** (*Figure 3 Caption, tr. 5*) lại ghi: *"Figure 3: Illustration of the long-term forecasting outputs (Y-axis) of five models with an input length L=96 and output length T=192 (X-axis) on Electricity."*
  - Do bài báo không đính kèm phụ lục chi tiết về cấu hình vẽ hình, độ chênh lệch giữa $T=336$ và $T=192$ được ghi nhận là một điểm mâu thuẫn trong khâu biên tập của bài báo gốc, không tự ý khẳng định giá trị nào là đúng.
