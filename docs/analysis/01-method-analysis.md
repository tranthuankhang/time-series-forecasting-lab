# Phân tích phương pháp · Are Transformers Effective for Time Series Forecasting?

**Tác giả:** Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu (AAAI 2023)
**Phạm vi:** Mục 1–3 của §3.2 (Bài toán, Công trình liên quan, Mô hình & Lý thuyết)
**Tài liệu đối chiếu:** [PDF bài báo AAAI trong repo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf) (in số trang 11121 ở chân trang)

**Đọc nhanh:** LTSF-Linear nhận $L$ bước quá khứ của $C$ biến và dự báo trực tiếp $T$ bước. Linear chiếu thẳng; DLinear tách xu hướng và phần dư; NLinear lấy giá trị cuối làm mốc. Các ví dụ tính tay bên dưới do nhóm đặt để giải thích cơ chế, không phải kết quả thí nghiệm của bài báo.

---

## 1. Bài toán và Câu hỏi nghiên cứu: Đánh giá hiệu quả thực tế của Transformer

### 1.1. Bối cảnh nghiên cứu và Đặt vấn đề

Trong những năm gần đây, kiến trúc Transformer đã tạo nên bước đột phá lớn trong xử lý ngôn ngữ tự nhiên và thị giác máy tính. Từ thành công đó, nhiều nghiên cứu đã áp dụng Transformer vào bài toán **dự báo chuỗi thời gian dài hạn (Long-term Time Series Forecasting - LTSF)** trong các lĩnh vực như khí tượng, giao thông, tài chính và năng lượng.

Có thể tóm tắt câu hỏi nghiên cứu của bài báo như sau:

> Liệu Transformer có thực sự hiệu quả cho dự báo chuỗi thời gian dài hạn khi so với một mô hình tuyến tính đơn giản?

### 1.2. Định nghĩa bài toán

* **Đặc điểm dữ liệu:** Chuỗi thời gian đa biến gồm $C$ biến số (ví dụ: nhiệt độ, độ ẩm, áp suất không khí...) được quan sát tuần tự theo thời gian.
* **Cửa sổ đầu vào ($L$ bước):** Mô hình nhận một đoạn lịch sử quan sát gồm $L$ bước thời gian liên tiếp (ví dụ: 96 bước thời gian trong quá khứ).
* **Độ dài dự báo ($T$ bước - *horizon*):** Mô hình dự báo $T$ bước tiếp theo (ví dụ: $T \in \{96, 192, 336, 720\}$ trong nhiều thí nghiệm của bài báo). Dự báo dài hạn không bắt buộc $T$ phải lớn hơn $L$. (PDF tr. 2, *Preliminaries*; tr. 4, Bảng 2.)
* **Thiết lập học có giám sát (Supervised Regression):** Mỗi mẫu huấn luyện gồm một đoạn quá khứ làm đặc trưng đầu vào và đoạn nối tiếp ngay sau đó làm nhãn mục tiêu (ground truth). Nhãn là giá trị thực tế đã ghi nhận trong lịch sử, không đòi hỏi chi phí gán nhãn thủ công.
  * **Ví dụ minh họa:** Với dữ liệu quan sát theo giờ, mô hình nhận $L=96$ giờ quá khứ để dự báo $T=24$ giờ tiếp theo. Khi huấn luyện, 24 giờ thực tế được dùng để tính sai số tối ưu; khi triển khai, mô hình chỉ nhận 96 giờ quá khứ để tạo dự báo.

### 1.3. Hai chiến lược dự báo nhiều bước: IMS vs DMS

Khi cần dự báo một chuỗi dài hạn gồm nhiều bước, trong nghiên cứu tồn tại hai chiến lược chính:

| Chiến lược dự báo                   | Luồng xử lý minh họa                                                                                        | Cơ chế & Đặc điểm                                                                                                                          |
| :--------------------------------------- | :-------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------- |
| **IMS** (*dự báo lặp*)        | Dự báo bước 1 → dùng kết quả đó để dự báo bước 2 → tiếp tục đến bước $T$.              | Sai số có thể truyền sang các bước sau. Bài báo cho rằng IMS phù hợp hơn khi dự báo một bước đủ chính xác và $T$ ngắn. |
| **DMS** (*dự báo trực tiếp*) | Tối ưu mục tiêu nhiều bước; các mô hình được xét ở đây xuất cả $T$ bước trong một lần. | Tránh kiểu tích lũy sai số do dùng lại dự báo cũ, nhưng bản thân dự báo vẫn có thể sai.                                        |

Ví dụ, nếu IMS dự báo bước đầu lệch 1°C, giá trị lệch đó có thể ảnh hưởng bước tiếp theo. DMS không có đường truyền sai số này. Đổi lại, bài báo lưu ý dự báo IMS có phương sai thấp hơn; không thể kết luận DMS luôn chính xác hơn. (PDF tr. 2, *Preliminaries*.)

### 1.4. Lỗ hổng trong các nghiên cứu thực nghiệm trước

Nhóm tác giả chỉ ra hai vấn đề cốt lõi trong các công bố trước đây:

1. **So sánh thiếu công bằng về chiến lược dự báo:** Theo tác giả, các nghiên cứu trước dùng DMS cho Transformer nhưng so với các mốc đối chứng (*baseline*) ngoài Transformer dùng IMS. Vì vậy, chênh lệch kết quả có thể đến từ chiến lược dự báo, không chỉ từ kiến trúc.
2. **Khả năng bảo toàn thứ tự thời gian:** Theo lập luận của tác giả, cơ chế tự chú ý (self-attention) tự nó không ghi nhớ thứ tự. Mã hóa vị trí có bổ sung thông tin này, nhưng các mô hình được khảo sát có thể vẫn chưa khai thác tốt quan hệ thời gian trong chuỗi số. (PDF tr. 1–3.)

### 1.5. Phương pháp đề xuất: Nhóm mô hình LTSF-Linear

Để kiểm chứng công bằng giả thuyết trên, nhóm tác giả đề xuất **LTSF-Linear**: một nhóm mô hình tuyến tính tối giản áp dụng thống nhất chiến lược DMS. Nhóm gồm 3 biến thể:

* **Linear:** Một lớp tuyến tính duy nhất chiếu trực tiếp từ $L$ bước quá khứ sang $T$ bước tương lai.
* **DLinear (Decomposition-Linear):** Dùng trung bình trượt để tách xu hướng và phần dư, dự báo bằng hai nhánh tuyến tính rồi cộng lại. Bài báo gọi phần dư là *seasonal* (thành phần chu kỳ).
* **NLinear (Normalization-Linear):** Trừ giá trị quan sát cuối cùng của đầu vào trước khi chiếu và cộng hoàn nguyên sau khi chiếu nhằm xử lý hiện tượng trôi dạt phân phối (distribution drift).

**Giả thuyết nền tảng:** Tác giả cho rằng những chuỗi có xu hướng và tính chu kỳ rõ có thể dự báo dài hạn bằng mô hình tuyến tính đơn giản. Kết quả phụ thuộc vào dữ liệu và thiết lập thí nghiệm; đây không phải bảo đảm cho mọi chuỗi. (PDF tr. 2–3.)

---

## 2. Công trình liên quan: Các kiến trúc Transformer đối chứng

### 2.1. Từ các phương pháp cũ đến Transformer

Trước Transformer, bài báo nhắc đến ARIMA (mô hình thống kê dựa trên các giá trị và sai số trong quá khứ), GBRT (học bằng nhiều cây hồi quy), cùng các mạng học sâu RNN và CNN. RNN lưu thông tin quá khứ trong trạng thái được cập nhật qua thời gian; CNN dùng bộ lọc để tìm mẫu cục bộ. Đây là bối cảnh nghiên cứu, không phải các cột đối chứng trong Bảng 2. (PDF tr. 1; [phụ lục A bản arXiv v3, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9).)

Khi dùng Transformer nguyên bản, mỗi điểm thời gian được so với các điểm khác qua cơ chế tự chú ý (*self-attention*):

* Với độ dài chuỗi $L$, chi phí thời gian và bộ nhớ đạt mức bậc hai $O(L^2)$.
* Khi $L$ tăng, chi phí tăng nhanh và có thể gây thiếu bộ nhớ tùy mô hình, độ dài chuỗi và phần cứng.

Để khắc phục, các kiến trúc Transformer đối chứng trong bài báo đã áp dụng các cơ chế cải tiến khác nhau:

---

### 2.2. Bảng tổng hợp các kiến trúc Transformer đối chứng

| Mô hình                     | Kỹ thuật chính                                 | Hiểu ngắn gọn                                                                                                                                     |
| :---------------------------- | :------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Informer**            | ProbSparse attention                              | Chọn một số truy vấn có phân bố chú ý nổi bật để giảm phép tính trên chuỗi dài; bộ giải mã dự báo trực tiếp nhiều bước. |
| **Autoformer**          | Tự tương quan và phân rã chuỗi             | Tìm các mẫu lặp theo độ trễ, đồng thời tách xu hướng khỏi phần còn lại trong các khối xử lý.                                    |
| **FEDformer (Fourier)** | Xử lý trong miền tần số và phân rã chuỗi | Biểu diễn các dao động bằng thành phần tần số; kết hợp xu hướng lấy từ nhiều kích thước trung bình trượt.                     |
| **Pyraformer**          | Attention dạng kim tự tháp                     | Kết nối thông tin ở nhiều mức thời gian, từ khoảng gần đến khoảng xa.                                                                   |

Các kỹ thuật này thay đổi cách xử lý chuỗi và giảm chi phí so với attention đầy đủ. Bài báo mô tả chúng ở PDF tr. 2–3, Hình 1; mục *Compared methods* ở tr. 5 xác định FEDformer dùng trong so sánh là bản Fourier.

> [!NOTE] ✏️ Điểm chung về chiến lược dự báo
> Cả 4 mô hình Transformer trên đều sử dụng chiến lược **DMS** (xuất trực tiếp $T$ bước tương lai trong một lần tính toán). (PDF tr. 2–3, 5.)

### 2.3. Baseline không tham số: Closest Repeat

Phương pháp **Closest Repeat** (trong Bảng 2 viết tắt là *Repeat*) là một mốc đối chứng DMS tối giản không yêu cầu huấn luyện:

* **Cơ chế:** Lặp lại giá trị của điểm quan sát cuối cùng trong quá khứ cho tất cả các bước trong tương lai.
* **Ví dụ minh họa:** Nếu chuỗi quan sát của một biến trong 3 bước quá khứ là $[28, 30, 31]$, dự báo 2 bước tiếp theo sẽ nhận ngay kết quả $[\mathbf{31}, \mathbf{31}]$. (PDF tr. 5.)

### 2.4. Phạm vi các mô hình so sánh thực nghiệm (Bảng 2 trong bài báo)

* **8 phương pháp so sánh trực tiếp trong Bảng 2:** Gồm 3 mô hình tuyến tính đề xuất (**Linear**, **DLinear**, **NLinear**), 4 mô hình Transformer (**FEDformer Fourier**, **Autoformer**, **Informer**, **Pyraformer**) và baseline **Repeat**.
* **Chỉ làm bối cảnh, không có cột kết quả trong Bảng 2:** Các hướng trước Transformer nêu ở mục 2.1, cùng LogTrans và Triformer. LogTrans còn xuất hiện ở Hình 1. (PDF tr. 1, 3–5.)

---

## 3. Mô hình và Lý thuyết: Cấu trúc của nhóm mô hình LTSF-Linear

### 3.1. Bảng so sánh tổng quan ba biến thể LTSF-Linear

| Biến thể        | Cách làm                                                                 | Mục đích thiết kế                                                |
| :---------------- | :------------------------------------------------------------------------- | :-------------------------------------------------------------------- |
| **Linear**  | Chiếu trực tiếp $L$ bước quá khứ thành $T$ bước tương lai. | Làm mốc đối chứng đơn giản cho bài toán dự báo dài hạn. |
| **DLinear** | Tách xu hướng và phần dư, dự báo bằng hai nhánh rồi cộng lại. | Xử lý riêng xu hướng và dao động của chuỗi.                 |
| **NLinear** | Trừ giá trị cuối trước khi chiếu, cộng lại sau khi chiếu.        | Giảm ảnh hưởng của thay đổi mức giá trị đầu vào.         |

---

### 3.2. Chi tiết toán học và cơ chế từng biến thể

#### Ký hiệu toán học cơ bản

* Cửa sổ quá khứ đầu vào: $X \in \mathbb{R}^{L \times C}$ ($L$ mốc thời gian, $C$ biến).
* Đoạn tương lai thực tế (Ground Truth): $Y \in \mathbb{R}^{T \times C}$.
* Dự báo của mô hình: $\widehat{Y} \in \mathbb{R}^{T \times C}$.
* Xét riêng từng biến thứ $c$: vector đầu vào quá khứ là $x_c \in \mathbb{R}^L$, vector dự báo tương lai là $\widehat{y}_c \in \mathbb{R}^T$. (PDF tr. 2.)

#### 1. Linear: Phép chiếu thời gian trực tiếp

Dự báo cho mỗi biến là một phép biến đổi affine theo trục thời gian:

$$
\widehat{y}_c = W x_c + b, \qquad W \in \mathbb{R}^{T \times L}, \quad b \in \mathbb{R}^T
$$

Tương đương, giá trị dự báo tại bước tương lai thứ $h$ ($1 \le h \le T$) được tính bằng:

$$
\widehat{y}_{h,c} = \sum_{j=1}^{L} W_{h,j} X_{j,c} + b_h
$$

* Mỗi hàng $h$ của ma trận $W$ chứa các trọng số tổng hợp $L$ điểm thời gian quá khứ để tạo ra giá trị dự báo tại thời điểm $h$.
* "Tuyến tính" nói về phép biến đổi đầu vào; $T$ giá trị dự báo không bắt buộc nằm trên một đường thẳng theo thời gian. (PDF tr. 3–4; diễn giải từ công thức.)

> [!TIP] 💡 **Ví dụ minh họa tính toán cụ thể cho Linear:**
> Giả sử mô hình nhận $L=3$ bước quá khứ $x_c = [10, 20, 30]^T$ và cần dự báo $T=2$ bước tiếp theo.
> Sau quá trình huấn luyện, giả sử mô hình học được ma trận trọng số $W \in \mathbb{R}^{2 \times 3}$ và vector hệ số chệch $b \in \mathbb{R}^2$:
>
> $$
> W = \begin{bmatrix} 0.1 & 0.3 & 0.6 \\ 0.1 & 0.2 & 0.7 \end{bmatrix}, \qquad b = \begin{bmatrix} 2 \\ 4 \end{bmatrix}
> $$
>
> Khi đó, 2 bước tương lai được tính trực tiếp:
>
> * **Bước 1:** $\widehat{y}_{1,c} = (0.1 \times 10) + (0.3 \times 20) + (0.6 \times 30) + 2 = 1 + 6 + 18 + 2 = \mathbf{27}$
> * **Bước 2:** $\widehat{y}_{2,c} = (0.1 \times 10) + (0.2 \times 20) + (0.7 \times 30) + 4 = 1 + 4 + 21 + 4 = \mathbf{30}$
>
> $\rightarrow$ Dự báo thu được là $\widehat{y}_c = [27, 30]^T$. Trong ví dụ tự chọn này, điểm gần nhất có trọng số lớn nhất; trọng số thực tế phải được học từ dữ liệu.

#### 2. DLinear: Phân rã xu hướng và chu kỳ

Cơ chế hoạt động gồm 3 bước tuần tự:

1. **Phân rã xu hướng (Trend):** Áp dụng bộ lọc trung bình trượt kích thước 25 bước để làm mượt dữ liệu, thu được thành phần xu hướng $m_c = \operatorname{MovingAverage}_{25}(x_c)$.
2. **Tách phần dư (Seasonal):** Lấy chuỗi gốc trừ xu hướng: $r_c = x_c - m_c$. Bài báo gọi phần này là *seasonal*, nhưng nó có thể chứa cả nhiễu, không chỉ chu kỳ.
3. **Dự báo song song và cộng gộp:** Sử dụng hai lớp tuyến tính độc lập cho hai thành phần:

   $$
   \widehat{y}_c = (W_m m_c + b_m) + (W_r r_c + b_r)
   $$

   trong đó $W_m, W_r \in \mathbb{R}^{T \times L}$ và $b_m, b_r \in \mathbb{R}^T$. Hai nhánh có trọng số riêng nên có thể học cách dự báo xu hướng và phần dư khác nhau. (PDF tr. 4–5.)

> [!TIP] 💡 **Ví dụ tính tay cho DLinear:**
> Giả sử đầu vào có **25 điểm**: 12 điểm đầu bằng $10$, 13 điểm sau bằng $20$. Tại điểm thứ 13 (giá trị $20$), trung bình trượt là $(12\times10+13\times20)/25=15{,}2$; phần dư tại đó là $20-15{,}2=4{,}8$.
>
> Mô hình tách **cả chuỗi** thành dãy trung bình trượt và dãy phần dư, đưa chúng qua hai nhánh song song rồi cộng hai dự báo. Nếu hai nhánh cho $21$ và $-2$, kết quả là $19$. Gần hai đầu chuỗi, mã lặp giá trị biên để vẫn tính được cửa sổ 25 bước. Ví dụ này minh họa phép tính, không phải kết quả thí nghiệm. ([Phụ lục B.2, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9); [mã DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/DLinear.py#L5-L45).)

#### 3. NLinear: Lấy giá trị cuối làm mốc

NLinear được đề xuất để giảm ảnh hưởng của thay đổi mức giá trị (*distribution shift*). Cách làm là lấy điểm cuối cửa sổ làm mốc:

1. **Trừ mốc điểm cuối:** Lấy giá trị quan sát cuối cùng $a_c = X_{L,c}$ làm mốc và trừ trên toàn bộ cửa sổ:

   $$
   z_c = x_c - a_c \mathbf{1}_L
   $$

   ($\mathbf{1}_L$ là vector gồm $L$ số 1; giá trị cuối của $z_c$ luôn bằng 0).
2. **Chiếu tuyến tính và hoàn nguyên mốc:**

   $$
   \widehat{y}_c = W z_c + b + a_c \mathbf{1}_T
   $$

> [!TIP] 💡 **Ví dụ tính tay cho NLinear:**
> * $A=[10,12,13]$ → trừ mốc cuối $13$ được $[-3,-1,0]$. Nếu lớp tuyến tính xuất $[1,2]$, dự báo cuối là $[14,15]$.
> * $B=A+90=[100,102,103]$ → trừ mốc cuối $103$ vẫn được $[-3,-1,0]$. Cùng lớp tuyến tính sẽ cho dự báo $[104,105]$.
>
> Cách lấy mốc giữ nguyên **hình dạng tương đối** khi toàn bộ đầu vào cùng tăng thêm $90$; nó không bảo đảm xử lý được mọi dạng thay đổi phân phối. (PDF tr. 5; diễn giải từ công thức.)

---

### 3.3. Dùng chung trọng số giữa các biến

Trong cấu hình mặc định của bài báo, các tác giả áp dụng nguyên lý **Độc lập kênh (Channel-Independence)**:

* Toàn bộ $C$ biến số đều **dùng chung một ma trận trọng số thời gian $W$ và vector chệch $b$ duy nhất**.
* Quá trình dự báo cho biến $c$ chỉ nhận đầu vào từ chính biến đó, không tương tác chéo với các biến khác.
* **Hệ quả:** Số tham số của lớp chiếu không tăng theo số biến trong cấu hình dùng chung; mọi biến cùng đóng góp vào việc học bộ trọng số. Cách này không mô hình hóa trực tiếp tương quan giữa các biến và vẫn có thể bị quá khớp. (PDF tr. 4; diễn giải từ kiến trúc.)

Ví dụ với nhiệt độ và độ ẩm: cả hai đi qua cùng lớp tuyến tính, nhưng dự báo nhiệt độ chỉ dùng lịch sử nhiệt độ, còn dự báo độ ẩm chỉ dùng lịch sử độ ẩm. Cả hai vẫn góp phần học bộ trọng số chung.

---

> [!NOTE] ✏️ Đối chiếu giữa Công thức lý thuyết và Mã nguồn thực tế (PyTorch)
> 1. **Hệ số chệch $b$ (bias):** Bài báo viết công thức lý thuyết giản lược không có $b$ ($\widehat{y} = Wx$); [mã Linear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/Linear.py#L17-L32) dùng `nn.Linear` với hệ số chệch $b \in \mathbb{R}^T$. Các công thức ở trên diễn đạt theo mã.
> 2. **Tham số `individual`:** Mã có tùy chọn `individual=True` để mỗi biến dùng lớp tuyến tính riêng. Phần mô tả trọng số dùng chung ở trên nói về cấu hình `individual=False`; không nên suy từ đó rằng tùy chọn kia luôn kém hơn.
> 3. **Xử lý biên của DLinear:** Để trung bình trượt giữ nguyên độ dài $L$, mã lặp giá trị ở hai biên. Cửa sổ 25 là siêu tham số cố định, không phải tham số học được. ([Mã DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/DLinear.py#L5-L45).)

---

### 3.4. Mục tiêu học và quá trình huấn luyện

Mã tác giả dùng **sai số bình phương trung bình (MSE Loss)** làm mục tiêu học. Với lô dữ liệu có $B$ mẫu, mỗi mẫu dự báo $T$ bước của $C$ biến, công thức là:

$$
\mathcal{L}_{\mathrm{MSE}}(\theta) = \frac{1}{B \cdot T \cdot C} \sum_{n=1}^{B} \sum_{h=1}^{T} \sum_{c=1}^{C} \left( \widehat{Y}_{n,h,c} - Y_{n,h,c} \right)^2
$$

* $\theta$ đại diện cho các trọng số và hệ số chệch cần học (hai bộ trong DLinear).
* Hàm mất mát chỉ tính toán sai số trên $T$ bước tương lai, không tính trên đoạn $L$ bước đầu vào. ([Mã tính loss](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L150-L170).)

> [!TIP] 💡 **Ví dụ minh họa cách hàm MSE phạt sai số:**
> Giả sử mô hình dự báo 2 bước tiếp theo:
>
> * Ở bước 1: Dự báo lệch $1$ đơn vị $\to$ Mức phạt là $1^2 = \mathbf{1}$.
> * Ở bước 2: Dự báo lệch $5$ đơn vị $\to$ bình phương sai lệch là $5^2=\mathbf{25}$.
>   Trung bình hai bước cho $\mathrm{MSE}=(1+25)/2=13$. Sai lệch lớn đóng góp nhiều hơn vào loss; ví dụ này chỉ giải thích cách tính, không nói lên chất lượng dự báo thực tế.

#### Quy trình huấn luyện (Training Pipeline)

* **Thuật toán tối ưu:** Sử dụng **Adam Optimizer** kết hợp lan truyền ngược (Backpropagation) để cập nhật trọng số.
* **Đánh giá và dừng sớm (Early Stopping):** Sau mỗi *epoch* (một lượt học qua dữ liệu), mã kiểm tra loss trên tập validation. Nếu loss không cải thiện qua số lượt quy định, mã dừng học và nạp lại *checkpoint* (bản lưu tham số) tốt nhất. ([Mã huấn luyện](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L116-L190).)
