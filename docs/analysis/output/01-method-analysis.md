# Phân tích phương pháp · Mục 1–3

Phân tích bài báo *Are Transformers Effective for Time Series Forecasting?* của Ailing Zeng, Muxi Chen, Lei Zhang và Qiang Xu, công bố tại AAAI 2023. Bài báo đề xuất nhóm mô hình LTSF-Linear để kiểm tra hiệu quả của các Transformer trong dự báo chuỗi thời gian dài hạn. Số trang dưới đây được tính từ trang đầu của [PDF bài AAAI trong repo](../../zeng-et-al-2023-ltsf-linear.pdf), có số in 11121.

## 1. Bài toán và phương pháp đề xuất

**Bài toán.** Dự báo chuỗi thời gian dùng dữ liệu quá khứ để ước lượng các giá trị tương lai. Bài báo xét chuỗi có $C$ biến tại mỗi thời điểm. Mô hình nhận $L$ bước quá khứ và dự báo $T$ bước tiếp theo. $L$ là độ dài cửa sổ đầu vào; $T$ là độ dài dự báo, còn gọi là *horizon*. Bài toán dài hạn xét nhiều bước tương lai, không yêu cầu $T$ phải lớn hơn $L$. (PDF tr. 2, *Preliminaries*.)

Đây là bài toán hồi quy có giám sát. Mỗi mẫu gồm một đoạn quá khứ làm đầu vào và đoạn tiếp theo làm nhãn. Nhãn là giá trị thực tế đã ghi, không cần người gán thủ công. Ví dụ minh họa: với dữ liệu theo giờ, mô hình có thể nhận 96 giờ quá khứ để dự báo 24 giờ tiếp theo. Khi huấn luyện, 24 giờ thực tế đó dùng để tính sai số; khi dự báo tương lai chưa xảy ra, mô hình chỉ nhận đoạn quá khứ.

**Hai cách dự báo nhiều bước.** Bài báo phân biệt IMS và DMS như sau. (PDF tr. 2.)

| Cách dự báo | Cách thực hiện | Đặc điểm |
| --- | --- | --- |
| Iterated Multi-Step (IMS) | Học dự báo một bước, rồi lặp quá trình để tạo các bước tiếp theo. Dự báo trước đó được dùng trong quá trình dự báo sau. | Sai số có thể truyền và tích lũy qua các bước. |
| Direct Multi-Step (DMS) | Tối ưu trực tiếp mục tiêu dự báo nhiều bước. Trong các mô hình được xét ở đây, mô hình xuất toàn bộ $T$ bước trong một lần. | Tránh tích lũy sai số do đưa dự báo trước trở lại làm đầu vào. |

DMS vẫn có sai số dự báo. Lợi ích trên không có nghĩa DMS luôn tốt hơn IMS trên mọi dữ liệu. Bài báo cho rằng IMS phù hợp hơn khi bộ dự báo một bước chính xác và khoảng dự báo ngắn. DMS có lợi thế khi sai lệch của dự báo một bước khó loại bỏ hoặc cần dự báo xa. (PDF tr. 2.)

**Câu hỏi nghiên cứu.** Tác giả đặt câu hỏi liệu Transformer có thực sự hiệu quả cho dự báo dài hạn. Một lý do là thứ tự thời gian rất quan trọng đối với chuỗi số. Tác giả cho rằng các Transformer được khảo sát chưa khai thác tốt thông tin này, dù đã bổ sung mã hóa vị trí. Lý do thứ hai nằm ở cách so sánh: nhiều nghiên cứu trước dùng Transformer với DMS nhưng dùng các baseline ngoài Transformer với IMS. Vì vậy, cải thiện có thể đến từ cách dự báo DMS, thay vì chỉ từ kiến trúc Transformer. (PDF tr. 1–3.)

**Phương pháp đề xuất.** Để kiểm tra giả thuyết trên, tác giả xây dựng LTSF-Linear: nhóm mô hình dùng phép chiếu tuyến tính theo trục thời gian để dự báo trực tiếp $T$ bước. Nhóm gồm Linear, DLinear và NLinear. Linear dùng một lớp tuyến tính. DLinear bổ sung phân rã xu hướng và phần dư. NLinear đưa dữ liệu về mức tương đối so với giá trị cuối rồi khôi phục mức đó sau phép chiếu. (PDF tr. 3–5, Hình 2.)

Tác giả giả thuyết rằng dự báo dài hạn phụ thuộc nhiều vào xu hướng và tính chu kỳ. Xu hướng biểu thị biến đổi chung, tương đối chậm; tính chu kỳ biểu thị mẫu lặp theo thời gian. Mô hình tuyến tính có thể học các quan hệ này với cấu trúc đơn giản. Vì thế, LTSF-Linear là baseline để kiểm tra lợi ích của mô hình phức tạp khi cả hai bên đều dùng DMS. Đây là giả thuyết cần kiểm chứng trên dữ liệu, không phải bảo đảm rằng mọi chuỗi đều dự báo được bằng mô hình tuyến tính. (PDF tr. 2–3.)

## 2. Công trình liên quan

**Các hướng trước Transformer.** Bài báo nhắc đến phương pháp thống kê như ARIMA, phương pháp học máy như cây hồi quy tăng cường gradient (GBRT), và các mô hình học sâu. ARIMA mô tả quan hệ với giá trị và sai số quá khứ, kết hợp sai phân khi cần. GBRT học hàm dự báo bằng nhiều cây hồi quy và thường cần đặc trưng được tạo từ dữ liệu chuỗi. Mạng hồi tiếp (RNN) cập nhật trạng thái nhớ qua các bước; mạng tích chập (CNN) dùng bộ lọc để trích xuất mẫu theo thời gian. Các hướng này cung cấp bối cảnh nghiên cứu. (PDF tr. 1; [phụ lục A, arXiv v3, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9).)

**Các Transformer cho dự báo dài hạn.** Self-attention kết hợp thông tin giữa các vị trí theo nội dung đầu vào. Các mô hình bổ sung mã hóa vị trí hoặc thông tin thời gian để biểu diễn thứ tự và bối cảnh. Hình 1 tổng hợp luồng xử lý gồm tiền xử lý, biểu diễn đầu vào, bộ mã hóa và bộ giải mã. Các biến thể thay đổi attention, phân rã chuỗi hoặc cách giải mã để giảm chi phí và cải thiện dự báo. (PDF tr. 2–3, Hình 1.)

| Mô hình đối chứng | Ý tưởng chính được bài báo mô tả |
| --- | --- |
| **Informer** | Dùng ProbSparse self-attention và cơ chế rút gọn biểu diễn để giảm chi phí xử lý chuỗi dài. Bộ giải mã xuất trực tiếp nhiều bước theo DMS. |
| **Autoformer** | Kết hợp phân rã xu hướng–phần còn lại với cơ chế tự tương quan. Tự tương quan khai thác mức tương tự giữa chuỗi và các bản dịch theo độ trễ để kết hợp những mẫu lặp. |
| **FEDformer (Fourier)** | Kết hợp phân rã chuỗi với xử lý trong miền tần số. Thành phần Fourier biểu diễn các dao động của chuỗi; cơ chế phân rã kết hợp xu hướng từ nhiều kích thước cửa sổ trung bình trượt. |
| **Pyraformer** | Dùng attention dạng kim tự tháp để biểu diễn quan hệ thời gian ở nhiều mức. Cấu trúc này giúp kết nối thông tin trên các khoảng thời gian khác nhau với chi phí thấp hơn attention đầy đủ. |

Nguồn cho các mô tả: PDF tr. 2–3 và Hình 1. Attention đầy đủ có chi phí thời gian và bộ nhớ bậc $O(L^2)$ theo độ dài chuỗi. Bài báo mô tả các cơ chế giảm chi phí của Informer, FEDformer và Pyraformer; mục *Compared methods* xác định bản FEDformer dùng trong so sánh chính là bản Fourier. (PDF tr. 3, 5.)

**Closest Repeat.** Đây là baseline DMS không cần học trọng số. Với mỗi biến, nó lặp giá trị cuối cửa sổ cho mọi bước tương lai. Ví dụ minh họa: đầu vào `[10, 12, 11]` cho dự báo hai bước `[11, 11]`. Trong Bảng 2, phương pháp này có tên *Repeat*. (PDF tr. 5, *Compared methods*.)

**Phạm vi so sánh.** Bảng 2 gồm Linear, NLinear, DLinear, FEDformer, Autoformer, Informer, Pyraformer và Repeat. ARIMA, GBRT và các hướng RNN/CNN được nhắc để làm bối cảnh, không phải các cột đối chứng trong bảng này. LogTrans và Triformer cũng được nhắc trong phần giới thiệu; LogTrans còn xuất hiện ở Hình 1, nhưng cả hai không có cột kết quả trong Bảng 2. (PDF tr. 1, 3–5.)

## 3. Mô hình và lý thuyết

**Đầu vào và đầu ra.** Dùng ký hiệu $X$ cho cửa sổ quá khứ và $Y$ cho đoạn tương lai thực tế. Dấu mũ chỉ giá trị dự báo:

$$
X\in\mathbb{R}^{L\times C},\qquad
Y,\widehat{Y}\in\mathbb{R}^{T\times C}.
$$

Ở đây, $X_{j,c}$ là giá trị biến $c$ tại vị trí quá khứ $j$; $Y_{h,c}$ là giá trị ở bước tương lai $h$. Với mỗi biến $c$, đặt $x_c\in\mathbb{R}^{L}$ và $\widehat{y}_c\in\mathbb{R}^{T}$ là các vector cột tương ứng. Ký hiệu $Y$ ở đây thay cho ký hiệu chuỗi tương lai trong bài báo để phân biệt rõ đầu vào với nhãn. (PDF tr. 2, *Preliminaries*.)

**Linear.** Công thức cốt lõi là phép chiếu theo thời gian:

$$
\widehat{y}_c=W x_c,\qquad W\in\mathbb{R}^{T\times L}.
$$

Tương đương, từng bước dự báo được tính bằng:

$$
\widehat{y}_{h,c}=\sum_{j=1}^{L}W_{h,j}X_{j,c}.
$$

Mỗi hàng của $W$ tạo một bước tương lai. Mỗi cột ứng với một vị trí quá khứ. Do đó, mô hình có thể gán mức đóng góp khác nhau cho từng vị trí thời gian. Các trọng số được học, không bắt buộc dương hoặc có tổng bằng 1. Tính tuyến tính nói về phép biến đổi đầu vào; nó không buộc các giá trị đầu ra nằm trên một đường thẳng theo thời gian. (PDF tr. 3–4, Hình 2; diễn giải từ công thức.)

Bài báo viết công thức không có hệ số chệch. Mã dùng `nn.Linear` với hệ số chệch, nên biểu thức sát mã là $\widehat{y}_c=Wx_c+b$, với $b\in\mathbb{R}^{T}$. Các công thức biến thể dưới đây giữ thành phần này. ([Mã Linear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/Linear.py#L17-L32).)

**Dùng chung trọng số.** Trong cấu hình bài báo mô tả, các biến dùng cùng $W$ nhưng được dự báo riêng. Dự báo biến $c$ chỉ nhận lịch sử $x_c$, không trực tiếp kết hợp lịch sử các biến khác. Vì vậy, mô hình không mô hình hóa trực tiếp tương quan giữa các biến. Dùng chung trọng số vẫn cho phép nhiều biến đóng góp vào quá trình học cùng bộ tham số. (PDF tr. 4.)

Mã còn có tùy chọn `individual` để dùng lớp riêng cho từng biến. Tùy chọn đó cần được phân biệt với cấu hình dùng chung trọng số nói trên. ([Mã Linear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/Linear.py#L17-L32).)

**DLinear.** Mô hình kế thừa ý tưởng phân rã từ Autoformer và FEDformer. Với một biến, đặt $m_c$ là xu hướng được ước lượng bằng trung bình trượt và $r_c$ là phần dư:

$$
m_c=\operatorname{MovingAverage}_{25}(x_c),\qquad
r_c=x_c-m_c.
$$

Hai lớp tuyến tính riêng dự báo hai thành phần, rồi cộng kết quả:

$$
\widehat{y}_c=(W_m m_c+b_m)+(W_r r_c+b_r).
$$

$W_m,W_r\in\mathbb{R}^{T\times L}$ là trọng số của nhánh xu hướng và nhánh phần dư; $b_m,b_r\in\mathbb{R}^{T}$ là các hệ số chệch. Hai nhánh chạy song song, không phải hai lớp nối tiếp. Việc tách thành phần giúp mô hình xử lý riêng phần biến đổi chậm và phần dao động còn lại. Bài báo gọi phần dư là thành phần *seasonal*; phép trừ không bảo đảm phần này chỉ chứa chu kỳ, vì nhiễu cũng có thể còn lại. (PDF cuối tr. 4–đầu tr. 5; diễn giải từ phép phân rã.)

Cửa sổ trung bình trượt có 25 bước theo phụ lục và mã. Mã lặp giá trị biên trước khi lấy trung bình để giữ chiều dài $L$. Số 25 là kích thước cửa sổ làm mượt, không phải chu kỳ được học. ([Phụ lục B.2, arXiv v3, tr. 9](https://arxiv.org/pdf/2205.13504v3#page=9); [mã DLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/DLinear.py#L5-L45).)

**NLinear.** Mô hình nhằm giảm ảnh hưởng của thay đổi phân phối, đặc biệt khi mức giá trị thay đổi. Đặt $a_c=X_{L,c}$ là giá trị cuối của biến $c$. Mô hình trừ $a_c$ trước phép chiếu và cộng lại sau phép chiếu:

$$
z_c=x_c-a_c\mathbf{1}_L,
$$

$$
\widehat{y}_c=Wz_c+b+a_c\mathbf{1}_T.
$$

$\mathbf{1}_L$ và $\mathbf{1}_T$ là vector toàn số 1 có độ dài tương ứng. Phép trừ đưa chuỗi về mức tương đối so với điểm cuối; phép cộng khôi phục mức đó cho dự báo. Đây không phải phép chuẩn hóa bằng trung bình và độ lệch chuẩn. (PDF tr. 5; [mã NLinear](https://github.com/cure-lab/LTSF-Linear/blob/main/models/NLinear.py#L23-L35).)

Ví dụ minh họa, không phải kết quả thí nghiệm của bài báo: đầu vào `[10, 12, 13]` trở thành `[-3, -1, 0]`. Giả sử lớp tuyến tính xuất `[1, 2]`, dự báo cuối là `[14, 15]`. Với đầu vào `[100, 102, 103]`, chuỗi sau phép trừ vẫn là `[-3, -1, 0]`. Cùng mô hình sẽ xuất `[104, 105]` sau khi cộng lại 103. Ví dụ cho thấy NLinear giữ được dạng dự báo khi toàn bộ đầu vào dịch lên cùng một mức. Tính chất này không bảo đảm xử lý được mọi loại thay đổi phân phối.

**Mục tiêu học.** Với một nhóm $B$ mẫu và tác vụ dự báo đủ $C$ biến, hàm mất mát là trung bình bình phương sai số trên các bước tương lai:

$$
\mathcal{L}_{\mathrm{MSE}}(\theta)
=\frac{1}{BTC}
\sum_{n=1}^{B}\sum_{h=1}^{T}\sum_{c=1}^{C}
\left(\widehat{Y}_{n,h,c}-Y_{n,h,c}\right)^2.
$$

$n$ là chỉ số mẫu; $\theta$ gồm các trọng số và hệ số chệch cần học. Mục tiêu là tìm $\theta$ làm mất mát nhỏ. Bình phương khiến sai lệch lớn chịu phạt mạnh hơn. Công thức trên diễn đạt phép `MSELoss` khi đầu ra và nhãn đều có kích thước $B\times T\times C$. ([Optimizer và loss](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L42-L47); [chọn đoạn tương lai](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L152-L155).)

**Huấn luyện.** Mã đưa nhóm cửa sổ quá khứ vào mô hình, dự báo $T$ bước, rồi tính MSE với nhãn tương lai. Lan truyền ngược tính gradient; Adam cập nhật tham số. Khi dùng tập validation, mã hỗ trợ dừng sớm theo mất mát validation và nạp lại checkpoint tốt nhất. ([Vòng lặp huấn luyện](https://github.com/cure-lab/LTSF-Linear/blob/main/exp/exp_main.py#L116-L190).)

Ba mô hình đều dự báo trực tiếp nhiều bước và có cấu trúc đơn giản. Linear học phép chiếu theo thời gian; DLinear tách xu hướng trước khi chiếu; NLinear lấy giá trị cuối làm mốc. Sự đơn giản giúp chúng làm mốc đối chứng cho các mô hình phức tạp. Phạm vi kết luận cần gắn với những mô hình, dữ liệu và thiết lập được bài báo khảo sát, không mở rộng thành khẳng định rằng Transformer luôn kém mô hình tuyến tính. (PDF tr. 2–5.)
