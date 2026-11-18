# Phân tích thí nghiệm · Mục 4–6

Bản phân tích phục vụ **Mục 4–6 của §3.2** trong [đề Lab 03](../../lab-03-guidelines.pdf#page=2), thực hiện theo phân công tại [Danh-task.md](../Danh-task.md). Toàn bộ số liệu, bảng biểu và nhận định được đối chiếu trực tiếp từ bài báo khoa học *Are Transformers Effective for Time Series Forecasting?* (Zeng et al., AAAI 2023, [PDF bài báo](../../zeng-et-al-2023-ltsf-linear.pdf)).

---

<!-- Viết theo hướng dẫn trong ../Danh-task.md. Ghi trang, hình hoặc bảng cạnh số liệu và nhận định quan trọng. -->

## 4. Chỉ số đánh giá

Trong bài toán dự báo chuỗi thời gian dài hạn (Long-term Time Series Forecasting - LTSF), tác giả kế thừa thiết lập từ các công trình nghiên cứu trước đó (Informer, Autoformer, FEDformer) và sử dụng hai chỉ số đánh giá tiêu chuẩn *(PDF tr. 5, Experimental Settings – Evaluation metric; Bảng 2, tr. 4)*:

### Công thức toán học
Giả sử ta cần dự báo một chuỗi thời gian đa biến với độ dài tương lai là $T$ bước và số lượng biến (kênh) là $C$. Gọi $y_{t, c}$ là giá trị thực tế (Ground Truth) và $\hat{y}_{t, c}$ là giá trị do mô hình dự báo tại bước thời gian $t$ ($t = 1, \dots, T$) đối với biến thứ $c$ ($c = 1, \dots, C$). Tổng số điểm dữ liệu đánh giá trên tập kiểm thử là $N = T \times C$:

1. **Mean Squared Error (MSE - Sai số bình phương trung bình):**
   $$\text{MSE} = \frac{1}{T \cdot C} \sum_{t=1}^{T} \sum_{c=1}^{C} (y_{t, c} - \hat{y}_{t, c})^2$$

2. **Mean Absolute Error (MAE - Sai số tuyệt đối trung bình):**
   $$\text{MAE} = \frac{1}{T \cdot C} \sum_{t=1}^{T} \sum_{c=1}^{C} |y_{t, c} - \hat{y}_{t, c}|$$

Cả hai chỉ số đều đo lường độ lệch giữa chuỗi dự báo và chuỗi thực tế, với quy ước: **giá trị càng nhỏ thì chất lượng dự báo càng tốt (lower is better)** *(PDF Bảng 2, tr. 4)*.

### Bản chất đo lường và độ nhạy với sai số
* **MSE (Phạt nặng sai số lớn):** Do sai số được bình phương $(y - \hat{y})^2$, MSE cực kỳ nhạy cảm với các điểm dự báo lệch lớn hoặc các giá trị ngoại lai (outliers). Nếu mô hình dự báo sai lệch nghiêm trọng tại các đỉnh sóng (peaks) hoặc các bước chuyển đổi đột ngột của chuỗi thời gian, MSE sẽ tăng vọt. Chỉ số này phản ánh mức độ ổn định và khả năng tránh các sai lầm nghiêm trọng của mô hình.
* **MAE (Đo lường sai số trung bình tuyến tính):** MAE sử dụng khoảng cách tuyệt đối $|y - \hat{y}|$, phân bổ trọng số đồng đều cho mọi mức độ sai số. Do đó, MAE có tính kháng nhiễu cao (robust to outliers) và thể hiện một cách trực quan biên độ sai lệch trung bình thực tế giữa dự báo và dữ liệu gốc trên cùng đơn vị đo lường.

### Tính phù hợp trong bài toán LTSF
LTSF về bản chất là một bài toán **hồi quy (regression)** trên các giá trị liên tục theo thời gian. Việc kết hợp đồng thời cả MSE và MAE mang lại góc nhìn toàn diện:
- MSE đóng vai trò thước đo chính để kiểm định xem mô hình có bị lệch pha (phase shift) hay văng ra khỏi biên độ dao động tự nhiên của chuỗi hay không.
- MAE bổ trợ nhằm bảo đảm sai số trung bình tổng thể duy trì ở mức thấp, tránh trường hợp MSE bị chi phối thái quá bởi một vài điểm dị biệt tạm thời.

---

## 5. Dữ liệu và thí nghiệm

### 5.1. Mô tả 9 bộ dữ liệu thực tế (Benchmark Datasets)
Tác giả tiến hành thực nghiệm trên 9 bộ dữ liệu chuỗi thời gian thực tế phổ biến trong cộng đồng nghiên cứu LTSF *(PDF tr. 4, Bảng 1; tr. 5, Experimental Settings – Dataset)*:

| STT | Bộ dữ liệu | Số biến ($C$) | Chiều dài (Timesteps) | Chu kỳ lấy mẫu (Granularity) | Lĩnh vực và đặc trưng chính |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | **ETTh1** | 7 | 17.420 | 1 giờ (1hour) | Nhiệt độ máy biến áp điện lực (bản 1 giờ, ~2 năm). |
| 2 | **ETTh2** | 7 | 17.420 | 1 giờ (1hour) | Dữ liệu máy biến áp điện lực trạm số 2. |
| 3 | **ETTm1** | 7 | 69.680 | 15 phút (15min)* | Dữ liệu máy biến áp tần suất cao. *(Bảng 1 in nhầm 5min, thực tế chuẩn là 15min)*. |
| 4 | **ETTm2** | 7 | 69.680 | 15 phút (15min)* | Dữ liệu máy biến áp trạm số 2 tần suất cao. |
| 5 | **Traffic** | 862 | 17.544 | 1 giờ (1hour) | Lưu lượng đường cao tốc California, số chiều cực lớn ($C=862$), chu kỳ ngày/tuần rõ. |
| 6 | **Electricity** | 321 | 26.304 | 1 giờ (1hour) | Mức tiêu thụ điện năng của 321 khách hàng, tính mùa vụ và xu hướng mạnh. |
| 7 | **Exchange-Rate** | 8 | 7.588 | 1 ngày (1day) | Tỷ giá hối đoái của 8 quốc gia, chuỗi tài chính nhiều nhiễu, không có chu kỳ cố định. |
| 8 | **Weather** | 21 | 52.696 | 10 phút (10min) | 21 chỉ số khí tượng thời tiết, biến động liên tục nhưng có tính chu kỳ ngày/năm. |
| 9 | **ILI** | 7 | 966 | 1 tuần (1week) | Dữ liệu dịch bệnh cúm (CDC Mỹ), số lượng mẫu rất ngắn ($N=966$), chu kỳ năm. |

### 5.2. Thiết lập dự báo (Forecasting Setup)
* **Cửa sổ quan sát quá khứ (Look-back window $L$):** Cố định mặc định $L = 96$ bước cho 8 bộ dữ liệu đầu tiên. Riêng bộ dữ liệu **ILI** do chu kỳ lấy mẫu theo tuần và số lượng bước ngắn nên sử dụng $L = 36$ bước *(PDF tr. 4, Bảng 2)*.
* **Độ dài dự báo tương lai (Forecasting Horizon $T$):** 
  - Với 8 dataset thông thường: $T \in \{96, 192, 336, 720\}$ bước.
  - Với ILI: $T \in \{24, 36, 48, 60\}$ bước (tương đương dự báo từ nửa năm đến hơn một năm).
* **Phương thức dự báo:** Dự báo đa bước trực tiếp (Direct Multi-step - DMS) cho toàn bộ $T$ bước trong một lượt suy luận, tránh hiện tượng tích lũy sai số đệ quy (Iterated Multi-step - IMS) *(PDF tr. 2, Preliminaries)*.

### 5.3. Các phương pháp đối chứng (Compared Methods)
Bài báo so sánh ba nhóm mô hình *(PDF tr. 4, Bảng 2; tr. 5, Compared methods)*:
1. **Nhóm mô hình Transformer phức tạp (LTSF-Transformers):** 
   - **FEDformer (Fourier/Wavelet):** SOTA tại thời điểm công bố (Zhou et al., ICML 2022).
   - **Autoformer:** Mô hình tích hợp Auto-Correlation và phân rã chuỗi nội tại (Xu et al., NeurIPS 2021).
   - **Informer:** Mô hình sử dụng cơ chế ProbSparse Attention (Zhou et al., AAAI 2021 Best Paper).
   - **Pyraformer:** Mô hình chú ý đa tỷ lệ hình kim tự tháp (Liu et al., ICLR 2022).
2. **Nhóm mô hình tuyến tính đề xuất (LTSF-Linear):**
   - **Linear:** Một lớp tuyến tính duy nhất ($W \in \mathbb{R}^{L \times T}$) ánh xạ trực tiếp từ chuỗi quá khứ sang chuỗi tương lai theo trục thời gian, chia sẻ trọng số giữa các biến độc lập.
   - **DLinear:** Phân rã chuỗi đầu vào thành thành phần xu hướng (Trend) bằng Moving Average và thành phần mùa vụ/dư (Seasonal). Áp dụng hai lớp Linear riêng biệt trên từng thành phần rồi cộng lại: $\hat{X} = \hat{X}_T + \hat{X}_S$.
   - **NLinear (Normalized Linear):** Trừ giá trị cuối cùng của chuỗi quá khứ ($X - X_L$) để đưa mức nền về 0 trước khi đi qua lớp Linear, sau đó cộng lại $X_L$ vào kết quả dự báo nhằm triệt tiêu hiện tượng trôi dạt phân phối (distribution shift).
3. **Mô hình ngây thơ (Naive Baseline):**
   - **Closest Repeat (Repeat):** Lấy giá trị tại bước thời gian cuối cùng của cửa sổ nhìn lại và lặp lại liên tục cho toàn bộ $T$ bước tương lai ($\hat{X}_{L+t} = X_L, \forall t \in [1, T]$). Baseline này không qua huấn luyện, dùng làm mức sàn đối chứng.

### 5.4. Nguồn số liệu và phân biệt thiết lập thực nghiệm
* **Căn cứ nguồn số liệu (Dấu `*` trong Bảng 2):** Chú thích dưới chân Bảng 2 *(PDF tr. 4)* nêu rõ:
  > *"Methods\* are implemented by us; Other results are from FEDformer (Zhou et al. 2022)."*
  
  Điều này khẳng định nhóm tác giả **không huấn luyện lại từ đầu** ba mô hình FEDformer, Autoformer và Informer, mà trích xuất trực tiếp số liệu đã được thẩm định và công bố trong bài báo FEDformer. Ngược lại, các mô hình mang dấu `*` gồm `Linear*`, `NLinear*`, `DLinear*`, `Pyraformer*` và `Repeat*` do chính tác giả tự triển khai mã nguồn và chạy thực nghiệm.
* **Thiết lập đo lường hiệu năng thực tế (Bảng 8, tr. 7):**
  - Khác với thiết lập huấn luyện chính trên cả 9 dataset, phần đo đạc hiệu năng phần cứng được cố định trên bộ dữ liệu **Electricity** với cấu hình $L=96, T=720$.
  - Môi trường phần cứng: Thực hiện trên một card đồ họa phổ thông **NVIDIA Titan XP GPU**.
  - Chỉ tiêu đo lường: Số phép tính tích lũy nhân (MACs), tổng số tham số (Parameters), thời gian suy luận (Inference Time - trung bình qua 5 lần chạy độc lập), và dung lượng bộ nhớ GPU tiêu thụ (Memory cost).

---

## 6. Kết quả và thảo luận

### 6.1. Kết quả định lượng tổng thể (Bảng 2, tr. 4)
Kết quả trên 9 bộ dữ liệu cho thấy các biến thể LTSF-Linear vượt trội so với các Transformer phức tạp ở hầu hết các kịch bản, mang lại mức cải thiện lỗi MSE từ **20% đến 50%** *(PDF tr. 5, Quantitative results)*. Cột **IMP.** trong Bảng 2 ghi nhận tỷ lệ giảm lỗi của mô hình tuyến tính tốt nhất so với Transformer tốt nhất:
$$\text{IMP.} = \frac{\text{MSE}_{\text{Transformer tốt nhất}} - \text{MSE}_{\text{Linear tốt nhất}}}{\text{MSE}_{\text{Transformer tốt nhất}}}$$

#### Hai hàng số liệu tiêu biểu cần phân tích sâu:
1. **Bộ dữ liệu Traffic tại horizon $T = 96$:**
   - FEDformer (Transformer tốt nhất): $\text{MSE} = 0.587$, $\text{MAE} = 0.366$.
   - Autoformer: $\text{MSE} = 0.613$, Informer: $\text{MSE} = 0.719$.
   - Nhóm LTSF-Linear: Cả ba phiên bản Linear, NLinear, DLinear đều đạt $\text{MSE} = 0.410$, với MAE từ $0.279$ đến $0.282$.
   - **Mức cải thiện (IMP.):** Đạt **30%**. Trên một tập dữ liệu có số biến rất lớn (862 biến), một mô hình tuyến tính chỉ học ánh xạ thời gian đơn thuần mà không cần cơ chế chú ý liên biến (cross-variable attention) vẫn giảm lỗi tới gần một phần ba so với SOTA Transformer.
2. **Bộ dữ liệu Exchange-Rate tại horizon cực dài $T = 720$:**
   - FEDformer: $\text{MSE} = 1.195, \text{MAE} = 0.841$; Informer suy giảm nghiêm trọng: $\text{MSE} = 2.478, \text{MAE} = 1.310$.
   - DLinear: $\text{MSE} = 0.643, \text{MAE} = 0.601$ (đạt mức cải thiện **IMP. = 46%** so với FEDformer).
   - **Hiện tượng đặc biệt từ baseline `Repeat`:** Mô hình không cần học `Repeat` đạt $\text{MSE} = 0.823, \text{MAE} = 0.681$, **vượt qua toàn bộ các Transformer** (tốt hơn FEDformer 1.195, Autoformer 1.447, và Informer 2.478). Điều này vạch trần việc các Transformer dự báo sai lệch hoàn toàn về xu hướng trên chuỗi tài chính không chu kỳ, dẫn đến hiện tượng overfit nghiêm trọng vào các nhiễu biến động ngắn hạn.

### 6.2. Kết quả định tính (Qualitative Results - Hình 3, tr. 5)
Trực quan hóa dạng sóng dự báo trên bộ dữ liệu **Electricity** *(PDF tr. 5, Hình 3)* phản ánh rõ các khiếm khuyết cơ bản của Transformer:
- Các mô hình Transformer (Informer, Autoformer, FEDformer) hầu như thất bại trong việc nắm bắt đúng biên độ dao động (scale) và mức độ dịch chuyển nền (bias) của chuỗi tương lai. Đường dự báo của chúng có xu hướng bị bẹp dí, lệch pha hoặc sinh ra các dao động giả không có thật.
- Ngược lại, DLinear bám sát đường thực tế (Ground Truth) nhờ khả năng phân tách rành mạch thành phần xu hướng trơn và thành phần mùa vụ dao động.

### 6.3. Các nghiên cứu bóc tách (Ablation Studies)

#### A. Khả năng tận dụng độ dài cửa sổ nhìn lại $L$ (Hình 4, tr. 6)
- Khi khảo sát $L \in \{24, \dots, 720\}$ cho bài toán dự báo dài hạn $T=720$ trên Electricity: hiệu năng của các Transformer có xu hướng chững lại hoặc suy giảm khi $L$ tăng lên (bị bão hòa tại $L=96$). Điều này chứng minh cơ chế Attention của Transformer dễ bị phân tâm và overfit vào nhiễu khi chuỗi đầu vào quá dài.
- Ngược lại, sai số MSE của tất cả các biến thể LTSF-Linear giảm liên tục khi mở rộng $L$. Việc tăng độ dài ngữ cảnh giúp lớp tuyến tính học được chu kỳ lặp lại đầy đủ và chuẩn xác hơn.

#### B. Thử nghiệm xáo trộn chuỗi và bảo toàn thứ tự thời gian (Bảng 5, tr. 7)
Tác giả thử nghiệm xáo trộn ngẫu nhiên toàn bộ chuỗi đầu vào (**Shuf.**) hoặc hoán đổi nửa đầu với nửa sau (**Half-Ex.**):
- Trên tập **Exchange-Rate ($T=96$)**: Khi xáo trộn ngẫu nhiên (Shuf.), sai số của FEDformer giữ nguyên ở mức $0.160$ (so với gốc $0.161$), Autoformer là $0.158$ (so với gốc $0.152$), Informer là $1.004$ (so với gốc $0.952$). Mức sụt giảm trung bình của cả 3 Transformer gần như bằng $0\%$ (hoặc dưới $1\%$).
- Ngược lại, mô hình Linear tăng vọt sai số từ $0.080$ lên $0.133$ (sụt giảm hiệu năng **27.26%**).
- **Ý nghĩa bản chất:** Cơ chế Self-Attention vốn dĩ bất biến với phép hoán vị (permutation-invariant). Dù có nhúng Positional Embedding, Transformer vẫn mất mát trật tự thời gian nghiêm trọng. Trong khi đó, Linear bảo toàn thứ tự thời gian một cách tự nhiên nhờ ma trận trọng số vị trí cố định.

#### C. Ảnh hưởng của các chiến lược Embedding (Bảng 6, tr. 7)
Khảo sát trên tập dữ liệu Traffic với $L=96$:
- Với **Informer** tại $T = 96$:
  - Cấu hình chuẩn đầy đủ (`All`): $\text{MSE} = 0.719$.
  - Khi loại bỏ Positional Embedding (`wo/Pos.`): $\text{MSE}$ tăng vọt lên **$1.035$** (tăng thêm $+0.316$, tương đương suy giảm hiệu năng hơn 43.9%).
  - Khi loại bỏ Temporal Timestamp Embedding (`wo/Temp.`): $\text{MSE} = 0.754$.
  - Khi bỏ cả hai (`wo/Pos.-Temp.`): $\text{MSE} = 1.038$.
- **Giải thích:** Informer mã hóa mỗi bước thời gian thành một token độc lập, do đó việc mất Positional Embedding làm mô hình mất hoàn toàn khái niệm trước sau. Ngược lại, FEDformer và Autoformer đưa vào cả chuỗi tem thời gian cục bộ nên ít bị tổn thương hơn khi bỏ Positional Embedding đơn lẻ.

#### D. Quá trình tối giản Informer thành Linear (Bảng 4, tr. 6)
Khi từng bước thay thế Attention bằng lớp Linear (`Att.-Linear`), loại bỏ FFN (`Embed + Linear`), và cuối cùng rút gọn thành duy nhất một lớp tuyến tính (`Linear`): sai số MSE trên cả Exchange và ETTh1 liên tục giảm xuống (Ví dụ trên Exchange $T=96$: từ $0.847 \rightarrow 1.003 \rightarrow 0.173 \rightarrow 0.084$). Điều này đặt dấu hỏi lớn về tính cần thiết của các khối Attention phức tạp trong bài toán LTSF.

#### E. Hiệu năng tính toán và tài nguyên thực tế (Bảng 8, tr. 7)
Đo lường trên Electricity ($L=96, T=720$) trên GPU NVIDIA Titan XP:
- **DLinear:** Chỉ cần **139.7K tham số**, **0.04G MACs**, thời gian suy luận siêu tốc **0.4 ms**, và tiêu thụ vỏn vẹn **687 MiB VRAM**.
- **FEDformer / Autoformer:** Tiêu tốn **14.9M – 20.7M tham số** (gấp ~150 lần), thời gian chạy **40.5 ms – 164.1 ms** (chậm hơn từ 100 đến 400 lần), ngốn **4.143 MiB – 7.607 MiB VRAM**.
- **Kết luận:** Các cải tiến giảm độ phức tạp lý thuyết về $\mathcal{O}(L)$ của Transformer sinh ra quá nhiều chi phí phụ trợ (overhead) trong thực tế cài đặt, khiến mô hình cồng kềnh, chậm chạp mà hiệu quả dự báo lại kém xa mô hình tuyến tính.

### 6.4. Điểm mạnh, Giới hạn và Câu hỏi mở (PDF tr. 7, Conclusion & Future Work)
* **Điểm mạnh:**
  - Mô hình LTSF-Linear đạt độ chính xác vượt trội trên các benchmark chuẩn, cấu trúc cực kỳ tinh gọn, tốc độ huấn luyện và suy luận nhanh gấp hàng trăm lần Transformer.
  - Khả năng giải thích cao (interpretable), chi phí tính toán thấp, không đòi hỏi phần cứng đắt tiền.
* **Giới hạn của kết luận bài báo:**
  - Kết luận chủ yếu dựa trên 9 bộ dữ liệu benchmark truyền thống với đặc tính chuỗi tương đối trơn tru, có xu hướng hoặc tính chu kỳ rõ rệt.
  - LTSF-Linear có dung lượng mô hình hạn chế (limited capacity), khó có thể mô hình hóa các mối quan hệ phi tuyến tính phức tạp trong các môi trường động học phi tuyến cao.
  - Chưa khai thác tương quan chéo giữa các biến (cross-variate correlation), mới chỉ áp dụng xử lý độc lập từng biến theo trục thời gian (channel-independent).
* **Câu hỏi nghiên cứu còn mở:**
  - Làm thế nào để xây dựng một kiến trúc mô hình vừa bảo toàn được tính đơn giản, giữ vững thứ tự thời gian như mô hình tuyến tính, vừa có khả năng học biểu diễn phi tuyến và tương quan đa biến sâu sắc mà không vướng phải bẫy overfit và chi phí tính toán khổng lồ của Transformer?

---

## Chi tiết cần xác minh

1. **Thiếu thông tin chi tiết do không có phần Phụ lục (Appendix):**
   - Bản PDF bài báo trong thư mục dừng lại ở trang 8 (*References*), không có phần *Appendix* như được dẫn chiếu ở trang 5 (*"We leave data descriptions in the Appendix"*).
   - Do đó, các thông tin thực nghiệm cụ thể sau đây cần được đối chiếu và xác thực từ mã nguồn chính thức của tác giả:
     + Tỷ lệ phân chia tập Train / Validation / Test (theo quy ước cộng đồng thường là 7:1:2 cho ETT/Traffic/Electricity/Weather và 7:2:1 cho ILI).
     + Hàm mất mát (Loss function) dùng khi huấn luyện (sử dụng MSE Loss hay kết hợp L1 Loss).
     + Bộ tối ưu hóa (Optimizer: Adam), tốc độ học (Learning Rate: thường là $10^{-3}$ hoặc $10^{-4}$), và kích thước batch (Batch size).
     + Phương thức chuẩn hóa dữ liệu đầu vào (Z-score normalization / Instance Normalization).
2. **Sự không nhất quán về thông số giữa văn bản và hình vẽ ở Hình 3 (PDF tr. 5):**
   - Trong đoạn văn mục *Qualitative results* (cột phải, tr. 5), tác giả viết: *"When the input length is 96 steps, and the output horizon is 336 steps, Transformers fail to capture the scale and bias of the future data."*
   - Tuy nhiên, ngay trong phần chú thích bên dưới của **Hình 3 (Figure 3 Caption)** lại ghi: *"Figure 3: Illustration of the long-term forecasting outputs (Y-axis) of five models with an input length L=96 and output length T=192 (X-axis) on Electricity."*
   - Cần ghi nhận độ chênh lệch giữa $T=336$ và $T=192$ này như một lỗi biên tập (inconsistency) trong bài báo gốc.
