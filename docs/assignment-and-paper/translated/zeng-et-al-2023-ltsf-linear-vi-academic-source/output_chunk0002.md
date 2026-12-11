<!-- vlc-disable: NUM001, NUM003, LAW001 -->
<!-- SOURCE PAGE 3; printed 11123 -->

<!-- figure1 -->
![figure1](assets/figure1.png)

<!-- 3-20 -->
Hình 1: Quy trình của các giải pháp TSF dựa trên Transformer hiện có. Trong (a) và (b), các khung nét liền là những thao tác thiết yếu, còn các khung nét đứt được áp dụng tuỳ chọn. (c) và (d) khác nhau giữa các phương pháp (Li et al. 2019; Zhou et al. 2021; Xu et al. 2021; Liu et al. 2021a; Zhou et al. 2022).

Chú giải chữ trong hình:
- Input: Đầu vào; Output: Đầu ra.
- (a) Preprocessing: Tiền xử lý; Normalization: Chuẩn hoá; Timestamp preparation: Chuẩn bị dấu thời gian; Seasonal-trend decomposition: Phân rã mùa vụ–xu hướng.
- (b) Embedding: Biểu diễn nhúng; Channel projection: Phép chiếu kênh; Fixed position: Vị trí cố định; Local timestamp: Dấu thời gian cục bộ; Global timestamp: Dấu thời gian toàn cục.
- (c) Encoder: Bộ mã hoá; LogSparse and convolutional self-attention @LogTrans: Tự chú ý LogSparse và tự chú ý tích chập trong LogTrans; ProbSparse and distilling self-attention @Informer: Tự chú ý ProbSparse và chưng cất tự chú ý trong Informer; Series auto-correlation with decomposition @Autoformer: Tự tương quan chuỗi kết hợp phân rã trong Autoformer; Multi-resolution pyramidal attention @Pyraformer: Chú ý hình chóp đa độ phân giải trong Pyraformer; Frequency enhanced block with decomposition @FEDformer: Khối tăng cường tần số kết hợp phân rã trong FEDformer.
- (d) Decoder: Bộ giải mã; Iterated Multi-Step (IMS) @LogTrans: Dự báo nhiều bước lặp (IMS) trong LogTrans; Direct Multi-Step (DMS) @Informer: Dự báo nhiều bước trực tiếp (DMS) trong Informer; DMS with auto-correlation and decomposition @Autoformer: DMS kết hợp tự tương quan và phân rã trong Autoformer; DMS along spatio-temporal dimension @Pyraformer: DMS theo chiều không gian–thời gian trong Pyraformer; DMS with frequency attention and decomposition @FEDformer: DMS kết hợp chú ý tần số và phân rã trong FEDformer.

<!-- 3-21 -->
biểu diễn nhúng phép chiếu kênh và các biểu diễn nhúng thời gian có thể học được vào chuỗi đầu vào. Ngoài ra, các biểu diễn nhúng thời gian với một lớp tích chập thời gian (temporal convolution) (Li et al. 2019) hoặc các dấu thời gian có thể học được (Xu et al. 2021) cũng được đưa vào.

**Các cơ chế tự chú ý:** Transformer dựa vào cơ chế tự chú ý để trích xuất các phụ thuộc ngữ nghĩa giữa từng cặp phần tử.

<!-- 3-24 -->
Nhằm giảm độ phức tạp thời gian và bộ nhớ $O(L^2)$ của Transformer nguyên bản, các công trình gần đây đề xuất hai chiến lược nâng cao hiệu quả tính toán. Một mặt, LogTrans và Pyraformer đưa trực tiếp thiên kiến thưa (sparsity bias) vào cơ chế tự chú ý. Cụ thể, LogTrans sử dụng mặt nạ Logsparse để giảm độ phức tạp tính toán xuống O (LlogL), còn Pyraformer sử dụng chú ý hình chóp (pyramidal attention) để nắm bắt các phụ thuộc thời gian đa thang theo phân cấp với độ phức tạp thời gian và bộ nhớ O (L). Mặt khác, Informer và FEDformer sử dụng tính hạng thấp (low-rank) của ma trận tự chú ý. Informer đề xuất cơ chế tự chú ý ProbSparse và thao tác chưng cất tự chú ý (self-attention distilling) để giảm độ phức tạp xuống O (LlogL), còn FEDformer thiết kế một khối tăng cường Fourier (Fourier enhanced block) và một khối tăng cường wavelet (wavelet enhanced block) với lựa chọn ngẫu nhiên để đạt độ phức tạp O (L). Cuối cùng, Autoformer thiết kế cơ chế tự tương quan theo chuỗi (series-wise auto-correlation) để thay thế lớp tự chú ý ban đầu.

**Các bộ giải mã:** Bộ giải mã Transformer nguyên bản xuất các chuỗi theo cách tự hồi quy, dẫn đến tốc độ suy luận chậm và hiệu ứng tích luỹ sai số, đặc biệt đối với dự báo dài hạn. Informer thiết kế một bộ giải mã kiểu sinh (generative-style decoder) cho dự báo DMS. Các biến thể Transformer khác sử dụng những chiến lược DMS tương tự. Chẳng hạn, Pyraformer sử dụng một lớp kết nối đầy đủ nối các trục không gian–thời gian làm bộ giải mã. Autoformer cộng hai đặc trưng đã được tinh chỉnh: đặc trưng phân rã từ các thành phần xu hướng–chu kỳ và đặc trưng từ cơ chế tự tương quan xếp chồng dành cho các thành phần mùa vụ, để thu được dự báo cuối cùng. FEDformer cũng sử dụng một cơ chế phân rã với khối chú ý tần số được đề xuất để giải mã các kết quả cuối cùng.

<!-- 3-25 -->
<!-- 3-26 -->
Tiền đề của các mô hình Transformer là tương quan ngữ nghĩa giữa từng cặp phần tử, trong khi bản thân cơ chế tự chú ý bất biến đối với phép hoán vị, và khả năng mô hình hoá quan hệ thời gian của nó phụ thuộc phần lớn vào các mã hoá vị trí gắn với các token đầu vào. Xét dữ liệu số thô trong chuỗi thời gian (ví dụ: giá cổ phiếu hoặc giá trị điện năng), hầu như không có tương quan ngữ nghĩa ở cấp độ từng điểm giữa chúng. Trong mô hình hoá chuỗi thời gian, chúng tôi chủ yếu quan tâm đến các quan hệ thời gian giữa một tập hợp các điểm liên tiếp; thứ tự của các phần tử này đóng vai trò then chốt nhất, thay vì quan hệ giữa từng cặp phần tử. Mặc dù việc sử dụng mã hoá vị trí và dùng token để nhúng các chuỗi con giúp bảo toàn một phần thông tin về thứ tự, bản chất bất biến đối với phép hoán vị của cơ chế tự chú ý tất yếu dẫn đến mất thông tin thời gian. Từ các quan sát trên, chúng tôi quan tâm đến việc xem xét lại tính hiệu quả của các giải pháp LTSF dựa trên Transformer.

<!-- 3-27 -->
## Một mô hình cơ sở đơn giản đến bất ngờ cho LTSF

Trong các thí nghiệm của những giải pháp LTSF dựa trên Transformer hiện có (T ≫1), tất cả các mô hình cơ sở được so sánh (không dùng Transformer) đều là những kỹ thuật dự báo IMS, vốn được biết là chịu hiệu ứng tích luỹ sai số đáng kể. Chúng tôi đưa ra giả thuyết rằng những cải thiện về hiệu năng trong các công trình này phần lớn là nhờ chiến lược DMS được sử dụng.

<!-- figure2 -->
![figure2](assets/figure2.png)

<!-- 3-28 -->
Hình 2: Minh hoạ mô hình tuyến tính cơ bản.

Chú giải chữ trong hình:
- Future T timesteps: T bước thời gian tương lai.
- History L timesteps: L bước thời gian quá khứ.

<!-- 3-29 -->
Để kiểm chứng giả thuyết này, chúng tôi trình bày mô hình DMS đơn giản nhất thông qua một lớp tuyến tính theo thời gian, có tên LTSF-Linear, làm mô hình cơ sở để so sánh. Công thức cơ bản của LTSF-Linear trực tiếp thực hiện hồi quy trên chuỗi thời gian quá khứ để dự báo tương lai thông qua phép tính tổng có trọng số (như minh hoạ trong Hình 2). Biểu thức toán học là $\hat{X}_i = W X_i$, trong đó

<!-- SOURCE PAGE 4; printed 11124 -->

<!-- table1 -->
![table1](assets/table1.png)

<!-- 4-1 -->
Bảng 1: Thống kê của chín bộ dữ liệu phổ biến cho bài toán LTSF.

Chú giải chữ trong bảng:
- Datasets: Các bộ dữ liệu; Variates: Số biến; Timesteps: Số bước thời gian; Granularity: Độ phân giải thời gian.
- 1hour: 1 giờ; 5min: 5 phút; 1day: 1 ngày; 10min: 10 phút; 1week: 1 tuần.

<!-- table2 -->
![table2](assets/table2.png)

<!-- 4-21 -->
Bảng 2: Sai số dự báo dài hạn đa biến theo MSE và MAE, càng thấp càng tốt. Trong đó, bộ dữ liệu ILI có chân trời dự báo T ∈{24, 36, 48, 60}. Với các bộ dữ liệu còn lại, T ∈{96, 192, 336, 720}. Các kết quả tốt nhất được in đậm, và các kết quả tốt nhất của Transformer được gạch chân. IMP. là kết quả tốt nhất của các mô hình tuyến tính so với kết quả của các giải pháp dựa trên Transformer.

Chú giải chữ trong bảng:
- Methods: Các phương pháp; Metric: Thước đo; IMP.: Mức cải thiện; MSE: Sai số bình phương trung bình; MAE: Sai số tuyệt đối trung bình.
- Methods* are implemented by us; Other results are from FEDformer (Zhou et al. 2022).: Các phương pháp có dấu * do chúng tôi triển khai; các kết quả khác được lấy từ FEDformer (Zhou et al. 2022).

<!-- 4-22 -->
$W \in \mathbb{R}^{T \times L}$ là một lớp tuyến tính theo trục thời gian. $\hat{X}_i$ và $X_i$ lần lượt là dự báo và đầu vào cho từng biến thứ $i$. Lưu ý rằng LTSF-Linear chia sẻ trọng số giữa các biến khác nhau và không mô hình hoá bất kỳ tương quan không gian nào.

<!-- 4-23 -->
<!-- 4-24 -->
LTSF-Linear là một tập hợp các mô hình tuyến tính. Linear nguyên bản là mô hình tuyến tính một lớp. Để xử lý chuỗi thời gian thuộc các lĩnh vực khác nhau (ví dụ: tài chính, giao thông và năng lượng), chúng tôi tiếp tục giới thiệu hai biến thể với hai phương pháp tiền xử lý, có tên DLinear và NLinear.

<!-- 4-25 -->
<!-- SOURCE PAGE 5; printed 11125 -->
<!-- 5-0 -->
- Cụ thể, DLinear kết hợp cơ chế phân rã được sử dụng trong Autoformer và FEDformer với các lớp tuyến tính. Trước tiên, mô hình phân rã dữ liệu đầu vào thô thành một thành phần xu hướng bằng nhân trung bình trượt và một thành phần còn lại (mùa vụ). Sau đó, mỗi thành phần được đưa qua một lớp tuyến tính riêng, và chúng tôi cộng hai đặc trưng để thu được dự báo cuối cùng. Bằng cách xử lý tường minh xu hướng, DLinear cải thiện hiệu năng của mô hình tuyến tính nguyên bản khi dữ liệu có xu hướng rõ ràng.
- Trong khi đó, để cải thiện hiệu năng của LTSF-Linear khi có dịch chuyển phân phối trong bộ dữ liệu, trước tiên NLinear trừ đầu vào cho giá trị cuối cùng của chuỗi. Sau đó, đầu vào đi qua một lớp tuyến tính, và phần đã trừ được cộng trở lại trước khi đưa ra dự báo cuối cùng. Phép trừ và phép cộng trong NLinear là một cách chuẩn hoá đơn giản cho chuỗi đầu vào.

<!-- 5-1 -->
## Thí nghiệm

### Thiết lập thí nghiệm

**Bộ dữ liệu.** Chúng tôi tiến hành các thí nghiệm sâu rộng trên chín bộ dữ liệu thực tế được sử dụng rộng rãi, gồm ETT (Electricity Transformer Temperature - nhiệt độ máy biến áp điện) (Zhou et al. 2021) (ETTh1, ETTh2, ETTm1, ETTm2), Traffic, Electricity, Weather, ILI, Exchange-Rate (Lai et al. 2017). Tất cả đều là chuỗi thời gian đa biến. Chúng tôi trình bày mô tả dữ liệu trong Phụ lục.

<!-- 5-2 -->
**Thước đo đánh giá.** Theo các công trình trước (Zhou et al. 2021; Xu et al. 2021; Zhou et al. 2022), chúng tôi sử dụng sai số bình phương trung bình (Mean Squared Error, MSE) và sai số tuyệt đối trung bình (Mean Absolute Error, MAE).

<!-- 5-3 -->
**Các phương pháp được so sánh.** Chúng tôi đưa vào bốn phương pháp dựa trên Transformer gần đây: FEDformer (Fourier) (Zhou et al. 2022), Autoformer (Xu et al. 2021), Informer (Zhou et al. 2021), Pyraformer (Liu et al. 2021a). Ngoài ra, chúng tôi đưa vào một phương pháp DMS đơn giản: Closest Repeat (Repeat), phương pháp này lặp lại giá trị cuối cùng trong cửa sổ quan sát quá khứ.

<!-- 5-4 -->
### So sánh với Transformer

**Kết quả định lượng.** Trong Bảng 2, chúng tôi đánh giá toàn diện tất cả các Transformer đã nêu trên chín bộ dữ liệu chuẩn đánh giá, theo thiết lập thí nghiệm của các công trình trước (Xu et al. 2021; Zhou et al. 2022, 2021). Đáng ngạc nhiên, hiệu năng của LTSF-Linear vượt FEDformer tiên tiến nhất trong phần lớn trường hợp, với mức cải thiện 20% ∼50% trong dự báo đa biến, dù LTSF-Linear thậm chí không mô hình hoá tương quan giữa các biến. Trên các bộ dữ liệu chuẩn đánh giá chuỗi thời gian khác nhau, NLinear và DLinear thể hiện ưu thế trong việc xử lý dịch chuyển phân phối và các đặc trưng xu hướng–mùa vụ. Chúng tôi cũng cung cấp kết quả dự báo đơn biến trên các bộ dữ liệu ETT trong Phụ lục; ở đó, LTSF-Linear vẫn nhất quán vượt các giải pháp LTSF dựa trên Transformer với khoảng cách lớn. Nhìn chung, các kết quả này cho thấy những giải pháp LTSF phức tạp dựa trên Transformer hiện có dường như chưa hiệu quả trên chín bộ dữ liệu chuẩn đánh giá hiện có, trong khi LTSF-Linear có thể là một mô hình cơ sở mạnh. Một quan sát thú vị khác là, mặc dù phương pháp Repeat đơn giản cho kết quả kém hơn khi dự báo dài hạn trên dữ liệu có tính mùa vụ (ví dụ: Electricity), phương pháp này lại vượt tất cả các Transformer trên Exchange-Rate (khoảng 45%). Điều này chủ yếu do các giải pháp dựa trên Transformer dự báo sai xu hướng; chúng có thể quá khớp với nhiễu biến đổi đột ngột trong dữ liệu huấn luyện, dẫn đến suy giảm độ chính xác đáng kể.

<!-- 5-5 -->
**Kết quả định tính.** Như thể hiện trong Hình 3, chúng tôi vẽ các kết quả dự báo trên ba bộ dữ liệu chuỗi thời gian được chọn bằng các giải pháp dựa trên Transformer và LTSF-Linear: Electricity (chuỗi 1951, biến 36), với những mẫu hình thời gian khác nhau. Khi độ dài đầu vào là 96 bước và

<!-- figure3 -->
![figure3](assets/figure3.png)

<!-- 5-14 -->
Hình 3: Minh hoạ các đầu ra dự báo dài hạn (trục Y) của năm mô hình với độ dài đầu vào L=96 và độ dài đầu ra T=192 (trục X) trên Electricity.

Chú giải chữ trong hình:
- GrouthTruth: Giá trị thực tế.

<!-- 5-15 -->
chân trời đầu ra là 336 bước, các Transformer không nắm bắt được thang đo và độ lệch của dữ liệu tương lai. Hơn nữa, chúng khó có thể dự báo xu hướng phù hợp trên dữ liệu phi chu kỳ.

<!-- 5-16 -->
### Phân tích thêm các giải pháp dựa trên Transformer

**Các LTSF-Transformer hiện có có trích xuất tốt quan hệ thời gian từ các chuỗi đầu vào dài hơn không?** Kích thước cửa sổ quan sát quá khứ tác động lớn đến độ chính xác dự báo vì nó quyết định lượng thông tin có thể học được từ dữ liệu quá khứ. Nói chung, một mô hình TSF mạnh với khả năng trích xuất quan hệ thời gian tốt phải có khả năng đạt kết quả tốt hơn khi kích thước cửa sổ quan sát quá khứ lớn hơn.

<!-- 5-17 -->
Để nghiên cứu tác động của kích thước cửa sổ quan sát quá khứ ở đầu vào, chúng tôi tiến hành thí nghiệm với L ∈{24, ..., 720} cho dự báo dài hạn (T=720). Tương tự các quan sát từ những nghiên cứu trước (Zhou et al. 2021; Wen et al. 2022), hiệu năng của các Transformer hiện có suy giảm hoặc giữ ổn định khi kích thước cửa sổ quan sát quá khứ tăng. Ngược lại, hiệu năng của tất cả các mô hình LTSF-Linear được cải thiện đáng kể khi kích thước cửa sổ quan sát quá khứ tăng. Do đó, khi được cung cấp chuỗi dài hơn, các giải pháp hiện có có xu hướng quá khớp với nhiễu thời gian thay vì trích xuất thông tin thời gian, và kích thước đầu vào 96 vừa đúng là phù hợp với phần lớn các Transformer.

**Có thể học được gì để dự báo dài hạn?** Mặc dù diễn biến thời gian trong cửa sổ quan sát quá khứ tác động đáng kể đến độ chính xác của dự báo chuỗi thời gian ngắn hạn, chúng tôi đưa ra giả thuyết rằng dự báo dài hạn chỉ phụ thuộc vào việc mô hình có thể nắm bắt tốt xu hướng và tính chu kỳ hay không. Nghĩa là chân trời dự báo càng xa thì bản thân cửa sổ quan sát quá khứ càng ít tác động.

<!-- table3 -->
![table3](assets/table3.png)

<!-- 5-19 -->
Bảng 3: So sánh MSE của các chuỗi đầu vào khác nhau.

Chú giải chữ trong bảng:
- Methods: Các phương pháp; Input: Đầu vào; Close: Gần; Far: Xa.

<!-- 5-20 -->
Để kiểm chứng giả thuyết trên, trong Bảng 3, chúng tôi
