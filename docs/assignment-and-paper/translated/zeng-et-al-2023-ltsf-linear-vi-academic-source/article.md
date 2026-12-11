<!-- vlc-disable: NUM001, NUM003, LAW001 -->
<!-- SOURCE PAGE 1; printed 11121 -->

<!-- 1-0 -->
# Transformer có hiệu quả trong dự báo chuỗi thời gian không?

<!-- 1-1 -->
Ailing Zeng<sup>1,2*</sup>, Muxi Chen<sup>1*</sup>, Lei Zhang<sup>2</sup>, Qiang Xu<sup>1</sup>

<!-- 1-2 -->
<sup>1</sup>The Chinese University of Hong Kong<br>
<sup>2</sup>International Digital Economy Academy<br>
{zengailing, leizhang}@idea.edu.cn,{mxchen21, qxu}@cse.cuhk.edu.hk

<!-- 1-3 -->
## Tóm tắt

<!-- 1-4 -->
Gần đây, số lượng giải pháp dựa trên Transformer cho bài toán dự báo chuỗi thời gian dài hạn (long-term time series forecasting, LTSF) đã tăng mạnh. Mặc dù hiệu năng liên tục được cải thiện trong vài năm qua, trong công trình này, chúng tôi đặt câu hỏi về tính xác đáng của hướng nghiên cứu đó. Cụ thể, có thể xem Transformer là giải pháp thành công nhất để trích xuất tương quan ngữ nghĩa (semantic correlation) giữa các phần tử trong một chuỗi dài. Tuy nhiên, khi mô hình hoá chuỗi thời gian (time series), mục tiêu là trích xuất quan hệ thời gian (temporal relation) trong một tập hợp có thứ tự gồm các điểm liên tiếp. Việc sử dụng mã hoá vị trí (positional encoding) và các token để tạo biểu diễn nhúng (embedding) cho các chuỗi con trong Transformer giúp bảo toàn một phần thông tin về thứ tự, nhưng bản chất bất biến đối với phép hoán vị (permutation-invariant) của cơ chế tự chú ý (self-attention) tất yếu dẫn đến mất mát thông tin thời gian. Để kiểm chứng nhận định này, chúng tôi giới thiệu một nhóm mô hình tuyến tính một lớp hết sức đơn giản, có tên LTSF-Linear, để so sánh. Kết quả thực nghiệm trên chín bộ dữ liệu thực tế cho thấy, một cách đáng ngạc nhiên, LTSF-Linear vượt trội hơn các mô hình LTSF phức tạp hiện có dựa trên Transformer trong mọi trường hợp, và thường với khoảng cách lớn. Hơn nữa, chúng tôi tiến hành các nghiên cứu thực nghiệm toàn diện nhằm tìm hiểu tác động của nhiều yếu tố thiết kế trong các mô hình LTSF đối với khả năng trích xuất quan hệ thời gian của chúng. Chúng tôi hy vọng phát hiện đáng ngạc nhiên này sẽ mở ra những hướng nghiên cứu mới cho bài toán LTSF. Chúng tôi cũng đề xuất xem xét lại tính xác đáng của các giải pháp dựa trên Transformer cho những bài toán phân tích chuỗi thời gian khác (ví dụ: phát hiện bất thường) trong tương lai.

<!-- 1-5 -->
## Giới thiệu

Chuỗi thời gian hiện diện khắp nơi trong thế giới vận hành dựa trên dữ liệu ngày nay. Với dữ liệu lịch sử cho trước, dự báo chuỗi thời gian (time series forecasting, TSF) là một bài toán đã được nghiên cứu từ lâu, có phạm vi ứng dụng rộng, bao gồm nhưng không giới hạn ở ước lượng lưu lượng giao thông, quản lý năng lượng và đầu tư tài chính. Trong vài thập niên qua, các giải pháp TSF đã phát triển từ những phương pháp thống kê truyền thống (ví dụ: ARIMA (Ariyo, Adewumi, and Ayo 2014)) và kỹ thuật học máy (ví dụ: GBRT (Friedman 2001)) sang các giải pháp dựa trên học sâu, ví dụ: (Bai, Kolter, and Koltun 2018; Liu et al. 2022).

<!-- 1-6 -->
Transformer (Vaswani et al. 2017) có thể được xem là kiến trúc mô hình hoá chuỗi thành công nhất, thể hiện hiệu năng vượt trội trong nhiều ứng dụng, chẳng hạn như xử lý ngôn ngữ tự nhiên (natural language processing, NLP) (Devlin et al. 2018), nhận dạng tiếng nói (Dong, Xu, and Xu 2018) và thị giác máy tính (Liu et al. 2021b). Gần đây, số lượng giải pháp phân tích chuỗi thời gian dựa trên Transformer cũng tăng mạnh, như được tổng quan trong (Wen et al. 2022). Các mô hình nổi bật nhất, tập trung vào bài toán dự báo chuỗi thời gian dài hạn (LTSF) vốn ít được nghiên cứu hơn và nhiều thách thức, bao gồm LogTrans (Li et al. 2019) (NeurIPS 2019), Informer (Zhou et al. 2021) (Bài báo xuất sắc nhất AAAI 2021), Autoformer (Xu et al. 2021) (NeurIPS 2021), Pyraformer (Liu et al. 2021a) (Báo cáo miệng tại ICLR 2022), Triformer (Cirstea et al. 2022) (IJCAI 2022) và gần đây là FEDformer (Zhou et al. 2022) (ICML 2022).

<!-- 1-7 -->
*Các tác giả này có đóng góp ngang nhau. Bản quyền © 2023, Association for the Advancement of Artificial Intelligence (www.aaai.org). Bảo lưu mọi quyền.

<!-- 1-9 -->
Sức mạnh chủ yếu của Transformer đến từ cơ chế tự chú ý đa đầu (multi-head self-attention), có khả năng nổi bật trong việc trích xuất tương quan ngữ nghĩa giữa các phần tử trong một chuỗi dài (ví dụ: từ trong văn bản hoặc các mảnh ảnh 2D). Tuy nhiên, tự chú ý có tính bất biến đối với phép hoán vị và, ở một mức độ nào đó, “chống lại thứ tự”. Dù các kỹ thuật mã hoá vị trí khác nhau có thể bảo toàn một phần thông tin về thứ tự, mất mát thông tin thời gian vẫn là điều không thể tránh khỏi khi áp dụng tự chú ý lên các biểu diễn đó. Đây thường không phải mối lo ngại nghiêm trọng đối với những ứng dụng giàu ngữ nghĩa như NLP; chẳng hạn, ý nghĩa ngữ nghĩa của một câu phần lớn vẫn được giữ nguyên ngay cả khi thay đổi thứ tự một số từ trong câu. Tuy nhiên, khi phân tích dữ liệu chuỗi thời gian, bản thân dữ liệu số thường thiếu ngữ nghĩa, và điều chủ yếu được quan tâm là mô hình hoá những thay đổi theo thời gian giữa một tập hợp các điểm liên tiếp. Nói cách khác, chính thứ tự đóng vai trò quan trọng nhất. Vì vậy, chúng tôi đặt ra câu hỏi đáng chú ý sau: Transformer có thực sự hiệu quả trong dự báo chuỗi thời gian dài hạn không?

<!-- 1-10 -->
Hơn nữa, mặc dù các giải pháp LTSF hiện có dựa trên Transformer đã cho thấy độ chính xác dự báo được cải thiện đáng kể so với các phương pháp truyền thống, trong các thực nghiệm của chúng, tất cả mô hình cơ sở (baseline) được dùng để so sánh (không dựa trên Transformer) đều thực hiện dự báo tự hồi quy (autoregressive) hoặc dự báo nhiều bước lặp (iterated multi-step forecasting, IMS) (Ariyo, Adewumi, and Ayo 2014; Salinas, Flunkert, and Gasthaus 2017; Bahdanau, Cho, and Bengio 2014; Taylor and Letham 2017), vốn được biết là chịu ảnh hưởng đáng kể của sự tích luỹ sai số trong bài toán LTSF. Do đó, trong công trình này, chúng tôi sử dụng các chiến lược dự báo nhiều bước trực tiếp (direct multi-step forecasting, DMS) để thách thức các giải pháp LTSF dựa trên Transformer, nhằm kiểm chứng hiệu năng thực sự của chúng.

<!-- 1-11 -->
<!-- SOURCE PAGE 2; printed 11122 -->
<!-- 2-0 -->
Không phải mọi chuỗi thời gian đều có thể dự báo được, chưa nói đến dự báo dài hạn (ví dụ: đối với các hệ hỗn loạn). Chúng tôi đưa ra giả thuyết rằng dự báo dài hạn chỉ khả thi đối với những chuỗi thời gian có xu hướng (trend) và tính chu kỳ (periodicity) tương đối rõ ràng. Vì các mô hình tuyến tính đã có thể trích xuất những thông tin này, chúng tôi giới thiệu một nhóm mô hình hết sức đơn giản, có tên LTSF-Linear, làm mô hình cơ sở mới để so sánh. LTSF-Linear thực hiện hồi quy (regression) trên chuỗi thời gian lịch sử bằng một mô hình tuyến tính một lớp để trực tiếp dự báo chuỗi thời gian tương lai. Chúng tôi tiến hành các thực nghiệm sâu rộng trên chín bộ dữ liệu chuẩn đánh giá (benchmark) được sử dụng rộng rãi, bao quát nhiều ứng dụng thực tế: giao thông, năng lượng, kinh tế, thời tiết và dự báo dịch bệnh. Đáng ngạc nhiên, kết quả của chúng tôi cho thấy LTSF-Linear vượt trội hơn các mô hình phức tạp hiện có dựa trên Transformer trong mọi trường hợp, và thường với khoảng cách lớn (20% ∼50%). Hơn nữa, chúng tôi nhận thấy rằng, trái với các tuyên bố trong những công trình Transformer hiện có, phần lớn các mô hình này không trích xuất được quan hệ thời gian từ những chuỗi dài; cụ thể, sai số dự báo không giảm (đôi khi còn tăng) khi kích thước cửa sổ quan sát quá khứ (look-back window) tăng. Cuối cùng, chúng tôi tiến hành nhiều thí nghiệm loại bỏ thành phần (ablation study) trên các giải pháp TSF hiện có dựa trên Transformer để nghiên cứu tác động của những yếu tố thiết kế khác nhau trong chúng.

<!-- 2-1 -->
Tóm lại, các đóng góp của công trình này bao gồm:

<!-- 2-2 -->
- Theo hiểu biết của chúng tôi, đây là công trình đầu tiên đặt câu hỏi về hiệu quả của các mô hình Transformer đang phát triển mạnh đối với bài toán dự báo chuỗi thời gian dài hạn.
- Để kiểm chứng các nhận định của mình, chúng tôi giới thiệu một nhóm mô hình tuyến tính một lớp hết sức đơn giản, có tên LTSF-Linear, và so sánh chúng với các giải pháp LTSF hiện có dựa trên Transformer trên chín bộ dữ liệu chuẩn đánh giá. LTSF-Linear có thể trở thành một mô hình cơ sở mới cho bài toán LTSF.
- Chúng tôi tiến hành các nghiên cứu thực nghiệm toàn diện về nhiều khía cạnh của các giải pháp hiện có dựa trên Transformer, bao gồm khả năng mô hình hoá đầu vào dài, độ nhạy với thứ tự của chuỗi thời gian, tác động của mã hoá vị trí và biểu diễn nhúng chuỗi con, cũng như so sánh hiệu suất tính toán. Những phát hiện của chúng tôi sẽ có ích cho nghiên cứu trong lĩnh vực này trong tương lai.

<!-- 2-3 -->
Từ những kết quả trên, chúng tôi kết luận rằng khả năng mô hình hoá thời gian của Transformer đối với chuỗi thời gian đã bị cường điệu, ít nhất là trên các bộ dữ liệu chuẩn đánh giá LTSF hiện có. Đồng thời, dù LTSF-Linear đạt độ chính xác dự báo tốt hơn so với các công trình hiện có, mô hình này chỉ đóng vai trò là một mô hình cơ sở đơn giản cho nghiên cứu tương lai về bài toán TSF dài hạn đầy thách thức. Từ những phát hiện này, chúng tôi cũng đề xuất xem xét lại tính xác đáng của các giải pháp dựa trên Transformer cho những bài toán phân tích chuỗi thời gian khác (ví dụ: phát hiện bất thường) trong tương lai.

<!-- 2-formula -->
## Kiến thức cơ sở: Phát biểu bài toán TSF

Xét một chuỗi thời gian gồm $C$ biến (variate), với dữ liệu lịch sử cho trước là $X = \{X_1^t, ..., X_C^t\}_{t=1}^{L}$, trong đó $L$ là kích thước cửa sổ quan sát quá khứ và $X_i^t$ là giá trị của biến thứ $i$ tại bước thời gian thứ $t$. Bài toán dự báo chuỗi thời gian là dự báo các giá trị $\hat X = \{\hat X_1^t, ..., \hat X_C^t\}_{t=L+1}^{L+T}$ tại $T$ bước thời gian tương lai. Khi $T > 1$, dự báo nhiều bước lặp (IMS) (Taieb, Hyndman et al. 2012) học một mô hình dự báo một bước rồi áp dụng mô hình đó lặp đi lặp lại để thu được các dự báo nhiều bước. Một cách khác là dự báo nhiều bước trực tiếp (DMS) (Chevillon 2007), trực tiếp tối ưu hoá mục tiêu dự báo nhiều bước trong một lần.

<!-- 2-10 -->
So với kết quả dự báo DMS, các dự báo IMS có phương sai nhỏ hơn nhờ quy trình ước lượng tự hồi quy, nhưng tất yếu chịu ảnh hưởng của sự tích luỹ sai số. Do đó, dự báo IMS phù hợp hơn khi có một mô hình dự báo một bước có độ chính xác cao và T tương đối nhỏ. Ngược lại, dự báo DMS tạo ra các dự báo chính xác hơn khi khó thu được một mô hình dự báo một bước không chệch, hoặc khi T lớn.

<!-- 2-12 -->
## Các giải pháp LTSF dựa trên Transformer

Các mô hình dựa trên Transformer (Vaswani et al. 2017) đã đạt hiệu năng vượt trội trong nhiều bài toán AI lâu đời thuộc lĩnh vực xử lý ngôn ngữ tự nhiên và thị giác máy tính, nhờ hiệu quả của cơ chế tự chú ý đa đầu. Điều này cũng thu hút nhiều sự quan tâm nghiên cứu đối với các kỹ thuật mô hình hoá chuỗi thời gian dựa trên Transformer (Wen et al. 2022). Đặc biệt, rất nhiều công trình nghiên cứu tập trung vào bài toán LTSF (ví dụ: (Li et al. 2019; Liu et al. 2021a; Xu et al. 2021; Zhou et al. 2021, 2022)). Xét khả năng nắm bắt các phụ thuộc tầm xa (long-range dependencies) của mô hình Transformer, phần lớn các công trình này tập trung vào bài toán dự báo dài hạn vốn ít được nghiên cứu hơn (T ≫1)<sup>1</sup>.

<!-- 2-13 -->
Khi áp dụng mô hình Transformer nguyên bản cho bài toán LTSF, mô hình có một số hạn chế, bao gồm độ phức tạp thời gian/bộ nhớ bậc hai của cơ chế tự chú ý ban đầu và sự tích luỹ sai số do thiết kế bộ giải mã (decoder) tự hồi quy gây ra. Informer (Zhou et al. 2021) giải quyết những vấn đề này và đề xuất một kiến trúc Transformer mới có độ phức tạp thấp hơn cùng chiến lược dự báo DMS. Sau đó, nhiều biến thể Transformer khác đưa các đặc trưng chuỗi thời gian khác nhau vào mô hình nhằm cải thiện hiệu năng hoặc hiệu suất tính toán (Liu et al. 2021a; Xu et al. 2021; Zhou et al. 2022). Chúng tôi tóm tắt các yếu tố thiết kế của những giải pháp LTSF hiện có dựa trên Transformer như sau (xem Hình 1).

### Phân rã chuỗi thời gian

Trong tiền xử lý dữ liệu, chuẩn hoá để có trung bình bằng không là thao tác phổ biến trong TSF. Bên cạnh đó, Autoformer (Xu et al. 2021) là mô hình đầu tiên áp dụng phân rã (decomposition) mùa vụ–xu hướng sau mỗi khối mạng nơ-ron; đây là một phương pháp tiêu chuẩn trong phân tích chuỗi thời gian nhằm làm cho dữ liệu thô dễ dự báo hơn (Cleveland 1990; Hamilton 2020). Cụ thể, mô hình này sử dụng một nhân trung bình trượt (moving average kernel) trên chuỗi đầu vào để trích xuất thành phần xu hướng–chu kỳ (trend-cyclical component) của chuỗi thời gian. Hiệu giữa chuỗi gốc và thành phần xu hướng được xem là thành phần mùa vụ (seasonal component). Dựa trên cơ chế phân rã của Autoformer, FEDformer (Zhou et al. 2022) còn đề xuất các chiến lược hỗn hợp chuyên gia (mixture of experts) để kết hợp những thành phần xu hướng được trích xuất bằng các nhân trung bình trượt có kích thước khác nhau.

### Các chiến lược biểu diễn nhúng đầu vào

Lớp tự chú ý trong kiến trúc Transformer không thể bảo toàn thông tin vị trí của chuỗi thời gian. Tuy nhiên, thông tin vị trí cục bộ, tức thứ tự của chuỗi thời gian, là quan trọng. Bên cạnh đó, thông tin thời gian toàn cục, chẳng hạn như các dấu thời gian phân cấp (tuần, tháng, năm) và các dấu thời gian độc lập với cấu trúc phân cấp (agnostic timestamps; ngày lễ và sự kiện), cũng cung cấp thông tin hữu ích (Zhou et al. 2021). Để tăng cường ngữ cảnh thời gian của đầu vào chuỗi thời gian, một thiết kế thường dùng trong các phương pháp tiên tiến nhất (state of the art, SOTA) dựa trên Transformer là đưa vào một số biểu diễn nhúng, chẳng hạn mã hoá vị trí cố định, biểu diễn nhúng phép chiếu kênh và các biểu diễn nhúng thời gian có thể học được vào chuỗi đầu vào. Ngoài ra, các biểu diễn nhúng thời gian với một lớp tích chập thời gian (temporal convolution) (Li et al. 2019) hoặc các dấu thời gian có thể học được (Xu et al. 2021) cũng được đưa vào.

<!-- 2-14 -->
<sup>1</sup>Do giới hạn số trang, chúng tôi trình bày phần thảo luận về các giải pháp dự báo không dựa trên Transformer trong Phụ lục.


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
Để kiểm chứng giả thuyết này, chúng tôi trình bày mô hình DMS đơn giản nhất thông qua một lớp tuyến tính theo thời gian, có tên LTSF-Linear, làm mô hình cơ sở để so sánh. Công thức cơ bản của LTSF-Linear trực tiếp thực hiện hồi quy trên chuỗi thời gian quá khứ để dự báo tương lai thông qua phép tính tổng có trọng số (như minh hoạ trong Hình 2). Biểu thức toán học là $\hat{X}_i = W X_i$, trong đó $W \in \mathbb{R}^{T \times L}$ là một lớp tuyến tính theo trục thời gian. $\hat{X}_i$ và $X_i$ lần lượt là dự báo và đầu vào cho từng biến thứ $i$. Lưu ý rằng LTSF-Linear chia sẻ trọng số giữa các biến khác nhau và không mô hình hoá bất kỳ tương quan không gian nào.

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
**Kết quả định tính.** Như thể hiện trong Hình 3, chúng tôi vẽ các kết quả dự báo trên ba bộ dữ liệu chuỗi thời gian được chọn bằng các giải pháp dựa trên Transformer và LTSF-Linear: Electricity (chuỗi 1951, biến 36), với những mẫu hình thời gian khác nhau. Khi độ dài đầu vào là 96 bước và chân trời đầu ra là 336 bước, các Transformer không nắm bắt được thang đo và độ lệch của dữ liệu tương lai. Hơn nữa, chúng khó có thể dự báo xu hướng phù hợp trên dữ liệu phi chu kỳ.

<!-- figure3 -->
![figure3](assets/figure3.png)

<!-- 5-14 -->
Hình 3: Minh hoạ các đầu ra dự báo dài hạn (trục Y) của năm mô hình với độ dài đầu vào L=96 và độ dài đầu ra T=192 (trục X) trên Electricity.

Chú giải chữ trong hình:
- GrouthTruth: Giá trị thực tế.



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
Để kiểm chứng giả thuyết trên, trong Bảng 3, chúng tôi so sánh độ chính xác dự báo cho cùng 720 bước thời gian tương lai bằng dữ liệu từ hai cửa sổ quan sát quá khứ khác nhau: (i). thiết lập đầu vào ban đầu L=96 (gọi là Close) và (ii). thiết lập đầu vào xa L=96 (gọi là Far), nằm trước 96 bước thời gian ban đầu. Hiệu năng của các Transformer tiên tiến nhất giảm nhẹ, cho thấy các mô hình này chỉ nắm bắt thông tin thời gian tương tự nhau từ các đoạn chuỗi thời gian liền kề. Việc nắm bắt các đặc trưng nội tại của bộ dữ liệu thường không đòi hỏi nhiều tham số, tức là một tham số có thể biểu diễn tính chu kỳ. Sử dụng quá nhiều tham số thậm chí sẽ gây quá khớp.

<!-- vlc-disable: NUM001, NUM003, LAW001 -->
<!-- SOURCE PAGE 6; printed 11126 -->

<!-- figure4 -->
![figure4](assets/figure4.png)

<!-- 6-10 -->
Hình 4: Kết quả MSE (trục Y) của các mô hình với kích thước cửa sổ quan sát quá khứ khác nhau (trục X) trong dự báo dài hạn (T=720) trên Electricity.




<!-- 6-12 -->
**Cơ chế tự chú ý có hiệu quả đối với LTSF không?** Chúng tôi kiểm chứng liệu các thiết kế phức tạp này trong Transformer hiện có (ví dụ: Informer) có thiết yếu hay không. Trong Bảng 4, chúng tôi dần chuyển đổi Informer thành Linear. Trước tiên, chúng tôi thay mỗi lớp tự chú ý bằng một lớp tuyến tính, gọi là Att.-Linear, vì một lớp tự chú ý có thể được xem là một lớp kết nối đầy đủ (fully connected layer) với trọng số thay đổi động. Tiếp đó, chúng tôi loại bỏ các thiết kế phụ trợ khác (ví dụ: FFN) trong Informer, chỉ giữ lại các lớp biểu diễn nhúng và các lớp tuyến tính, gọi là Embed + Linear. Cuối cùng, chúng tôi đơn giản hoá mô hình thành một lớp tuyến tính. Có thể quan sát thấy hiệu năng của Informer tăng lên khi mô hình được đơn giản hoá dần, qua đó đặt dấu hỏi về sự cần thiết của các mô đun này.

<!-- table4 -->
![table4](assets/table4.png)

<!-- 6-18 -->
Bảng 4: So sánh MSE khi dần chuyển đổi Informer thành một mô hình Linear, theo các cột từ trái sang phải.

Chú giải chữ trong bảng: Methods: các phương pháp.

<!-- 6-19 -->
<!-- 6-20 -->
**Các LTSF-Transformer hiện có có bảo toàn tốt thứ tự thời gian không?** Tự chú ý vốn bất biến đối với phép hoán vị, tức là không phụ thuộc vào thứ tự. Tuy nhiên, trong dự báo chuỗi thời gian, thứ tự của chuỗi thường đóng vai trò rất quan trọng. Chúng tôi cho rằng ngay cả khi có biểu diễn nhúng vị trí và thời gian, các phương pháp dựa trên Transformer hiện có vẫn bị mất thông tin thời gian. Trong Bảng 5, chúng tôi xáo trộn đầu vào thô trước khi áp dụng các chiến lược biểu diễn nhúng. Hai chiến lược xáo trộn được đưa ra: Shuf. xáo trộn ngẫu nhiên toàn bộ chuỗi đầu vào, còn Half-Ex. hoán đổi nửa đầu với nửa sau của chuỗi đầu vào. Điều thú vị là so với thiết lập ban đầu (Ori.) trên Exchange Rate, hiệu năng của tất cả các phương pháp dựa trên Transformer không biến động ngay cả khi chuỗi đầu vào bị xáo trộn ngẫu nhiên. Ngược lại, hiệu năng của LTSF-Linear suy giảm đáng kể. Những kết quả này cho thấy các LTSF-Transformer với các biểu diễn nhúng vị trí và thời gian khác nhau chỉ bảo toàn được rất ít quan hệ thời gian và dễ quá khớp với dữ liệu tài chính có nhiễu, trong khi LTSF-Linear đơn giản có thể mô hình hoá thứ tự một cách tự nhiên và tránh quá khớp nhờ có ít tham số hơn.

<!-- 6-21 -->
Đối với bộ dữ liệu ETTh1, FEDformer và Autoformer đưa thiên kiến quy nạp về chuỗi thời gian vào mô hình, giúp chúng có thể trích xuất một phần thông tin thời gian khi bộ dữ liệu có các mẫu hình thời gian rõ ràng hơn (ví dụ: tính chu kỳ) so với Exchange Rate. Vì vậy, mức suy giảm trung bình của hai Transformer là 73.28% và 56.91% trong thiết lập Shuf., khi toàn bộ thông tin về thứ tự bị mất. Hơn nữa, Informer vẫn ít chịu ảnh hưởng hơn trong cả hai thiết lập Shuf. và Half-Ex. do không có thiên kiến quy nạp về thời gian như vậy. Nhìn chung, mức suy giảm trung bình của LTSF-Linear lớn hơn các phương pháp dựa trên Transformer trong mọi trường hợp, cho thấy các Transformer hiện có không bảo toàn tốt thứ tự thời gian.

<!-- 6-22 -->
**Các chiến lược biểu diễn nhúng khác nhau có hiệu quả như thế nào?** Trong Bảng 6, sai số dự báo của Informer tăng mạnh khi không có biểu diễn nhúng vị trí (wo/Pos.). Việc bỏ biểu diễn nhúng dấu thời gian (timestamp embedding; wo/Temp.) sẽ dần làm giảm hiệu năng của Informer khi độ dài dự báo tăng lên. Vì Informer sử dụng một bước thời gian cho mỗi token, việc đưa thông tin thời gian vào các token là cần thiết.

<!-- 6-23 -->
Thay vì sử dụng một bước thời gian trong mỗi token, FEDformer và Autoformer đưa vào một chuỗi dấu thời gian để nhúng thông tin thời gian. Do đó, chúng có thể đạt hiệu năng tương đương hoặc thậm chí tốt hơn khi không có biểu diễn nhúng vị trí cố định. Tuy nhiên, khi không có biểu diễn nhúng dấu thời gian, hiệu năng của Autoformer suy giảm nhanh chóng do mất thông tin thời gian toàn cục. Trong khi đó, nhờ mô đun tăng cường tần số (frequency-enhanced module) được đề xuất trong FEDformer để đưa vào thiên kiến quy nạp về thời gian, mô hình này ít chịu ảnh hưởng hơn khi loại bỏ bất kỳ biểu diễn nhúng vị trí/dấu thời gian nào.

<!-- 6-24 -->
**Quy mô dữ liệu huấn luyện có phải là yếu tố giới hạn đối với các LTSF-Transformer hiện có không?** Một số người có thể cho rằng hiệu năng kém của các giải pháp dựa trên Transformer là do quy mô nhỏ của các bộ dữ liệu chuẩn đánh giá. Khác với các tác vụ thị giác máy tính hoặc xử lý ngôn ngữ tự nhiên, TSF được thực hiện trên chuỗi thời gian đã thu thập và khó mở rộng quy mô dữ liệu huấn luyện. Trên thực tế, quy mô dữ liệu huấn luyện quả thực có ảnh hưởng đáng kể đến hiệu năng mô hình. Vì vậy, chúng tôi tiến hành thí nghiệm trên Traffic, so sánh hiệu năng của mô hình được huấn luyện trên bộ dữ liệu đầy đủ (17,544*0.7 giờ), gọi là Ori., với mô hình được huấn luyện trên bộ dữ liệu rút ngắn (8,760 giờ, tức là 1 năm), gọi là Short. Ngoài dự kiến, Bảng 7 cho thấy sai số dự báo khi giảm dữ liệu huấn luyện thường thấp hơn. Điều này có thể là do dữ liệu trọn một năm giữ được các đặc trưng thời gian rõ ràng hơn so với lượng dữ liệu dài hơn nhưng không trọn năm. Mặc dù chúng tôi không thể kết luận rằng nên sử dụng ít dữ liệu hơn để huấn luyện, kết quả này cho thấy quy mô dữ liệu huấn luyện không phải là yếu tố giới hạn.

<!-- SOURCE PAGE 7; printed 11127 -->

<!-- table5 -->
![table5](assets/table5.png)

<!-- 7-5 -->
Bảng 5: So sánh MSE của các mô hình khi xáo trộn chuỗi đầu vào thô. Shuf. xáo trộn ngẫu nhiên chuỗi đầu vào. Half-EX. hoán đổi ngẫu nhiên nửa đầu với nửa sau của các chuỗi đầu vào. Chúng tôi chạy năm lần.

Chú giải chữ trong bảng: Methods: các phương pháp; Predict Length: độ dài dự báo; Average Drop: mức suy giảm trung bình; Ori.: thiết lập ban đầu; Shuf.: xáo trộn ngẫu nhiên; Half-Ex.: hoán đổi hai nửa; N/A: không áp dụng.

<!-- table6 -->
![table6](assets/table6.png)

<!-- 7-13 -->
Bảng 6: So sánh MSE của các chiến lược biểu diễn nhúng khác nhau trong các phương pháp dựa trên Transformer với kích thước cửa sổ quan sát quá khứ 96 và độ dài dự báo {96, 192, 336, 720}.

Chú giải chữ trong bảng: Methods: các phương pháp; Embedding: biểu diễn nhúng; All: tất cả; wo/Pos.: không có biểu diễn nhúng vị trí; wo/Temp.: không có biểu diễn nhúng dấu thời gian; wo/Pos.-Temp.: không có biểu diễn nhúng vị trí và dấu thời gian.



<!-- table7 -->
![table7](assets/table7.png)

<!-- 7-16 -->
Bảng 7: So sánh MSE với hai quy mô dữ liệu huấn luyện.

Chú giải chữ trong bảng: Methods: các phương pháp; Dataset: bộ dữ liệu; Ori.: bộ dữ liệu ban đầu; Short: bộ dữ liệu rút ngắn.

<!-- 7-17 -->
<!-- 7-20 -->
<!-- 7-23 -->
<!-- 7-24 -->
**Hiệu quả tính toán có thực sự là ưu tiên hàng đầu không?** Các LTSF-Transformer hiện có cho rằng độ phức tạp $O(L^2)$ của Transformer nguyên bản là quá tốn kém đối với bài toán LTSF. Mặc dù chúng chứng minh được khả năng cải thiện độ phức tạp lý thuyết về thời gian và bộ nhớ từ $O(L^2)$ xuống $O(L)$, vẫn chưa rõ liệu 1) thời gian suy luận thực tế và chi phí bộ nhớ trên thiết bị có được cải thiện hay không, và 2) vấn đề bộ nhớ có đến mức không thể chấp nhận và cấp bách đối với GPU hiện nay hay không (ví dụ: NVIDIA Titan XP ở đây). Trong Bảng 8, chúng tôi so sánh hiệu quả tính toán thực tế trung bình qua 5 lần chạy. Điều thú vị là so với Transformer nguyên bản (với cùng bộ giải mã DMS), phần lớn các biến thể Transformer có thời gian suy luận và số tham số tương đương hoặc lớn hơn trong thực tế. Các nghiên cứu tiếp nối này bổ sung thêm nhiều thành phần thiết kế, khiến chi phí thực tế tăng cao.

<!-- table8 -->
![table8](assets/table8.png)

<!-- 7-26 -->
Bảng 8: So sánh hiệu quả tính toán thực tế của các LTSF-Transformer với L=96 và T=720 trên Electricity. MACs là số phép toán nhân–tích luỹ (multiply-accumulate operations). Thời gian suy luận được lấy trung bình qua 5 lần chạy.

Chú giải chữ trong bảng: Method: phương pháp; MACs: số phép toán nhân–tích luỹ; Parameter: số tham số; Time: thời gian; Memory: bộ nhớ; × the same one-step decoder.: × cùng bộ giải mã một bước.

<!-- 7-27 -->
## Kết luận và hướng nghiên cứu tương lai

<!-- 7-28 -->
**Kết luận.** Công trình này đặt dấu hỏi về hiệu quả của các giải pháp dựa trên Transformer mới nổi đang được ưa chuộng cho bài toán dự báo chuỗi thời gian dài hạn. Chúng tôi sử dụng mô hình tuyến tính LTSF-Linear đơn giản đến bất ngờ làm mô hình cơ sở cho dự báo DMS để kiểm chứng các nhận định của mình. Lưu ý rằng đóng góp của chúng tôi không nằm ở việc đề xuất một mô hình tuyến tính, mà ở việc nêu ra một câu hỏi quan trọng, trình bày những so sánh bất ngờ và chứng minh từ nhiều góc độ vì sao các LTSF-Transformer không hiệu quả như các công trình này tuyên bố. Chúng tôi chân thành hy vọng các nghiên cứu toàn diện của mình có thể mang lại lợi ích cho nghiên cứu tương lai trong lĩnh vực này.

<!-- 7-29 -->
**Hướng nghiên cứu tương lai.** LTSF-Linear có năng lực mô hình hạn chế và chỉ đóng vai trò là một mô hình cơ sở đơn giản nhưng có tính cạnh tranh, với khả năng diễn giải cao cho các nghiên cứu tương lai. Do đó, chúng tôi tin rằng còn nhiều tiềm năng trong việc thiết kế mô hình mới, xử lý dữ liệu và xây dựng các bộ dữ liệu chuẩn đánh giá để giải quyết LTSF.

<!-- 7-30 -->
## Lời cảm ơn

<!-- 7-31 -->
Công trình này được Alibaba Group Holding Ltd. hỗ trợ một phần theo khoản tài trợ số TA2015393. Chúng tôi cảm ơn các phản biện ẩn danh vì những nhận xét và đề xuất mang tính xây dựng.


## Tài liệu tham khảo

Ariyo, A. A.; Adewumi, A. O.; and Ayo, C. K. 2014. Stock
price prediction using the ARIMA model. In 2014 UKSim-
AMSS 16th International Conference on Computer Mod-
elling and Simulation, 106–112. IEEE.
Bahdanau, D.; Cho, K.; and Bengio, Y. 2014. Neural Ma-
chine Translation by Jointly Learning to Align and Trans-
late. arXiv: Computation and Language arXiv:1409.0473.
Bai, S.; Kolter, J. Z.; and Koltun, V. 2018. An empirical
evaluation of generic convolutional and recurrent networks
for sequence modeling. arXiv preprint arXiv:1803.01271.
Chevillon, G. 2007. Direct multi-step estimation and fore-
casting. Journal of Economic Surveys, 21(4): 746–785.
Cirstea, R.-G.; Guo, C.; Yang, B.; Kieu, T.; Dong, X.;
and Pan, S. 2022. Triformer: Triangular, Variable-Specific
Attentions for Long Sequence Multivariate Time Series
Forecasting–Full Version. arXiv preprint arXiv:2204.13767.
Cleveland, R. B. 1990. STL : A Seasonal-Trend Decomposi-
tion Procedure Based on Loess. Journal of Office Statistics.
Devlin, J.; Chang, M.-W.; Lee, K.; and Toutanova, K. 2018.
Bert: Pre-training of deep bidirectional transformers for lan-
guage understanding. arXiv preprint arXiv:1810.04805.
Dong, L.; Xu, S.; and Xu, B. 2018.
Speech-transformer:
a no-recurrence sequence-to-sequence model for speech
recognition.
In 2018 IEEE International Conference on
Acoustics, Speech and Signal Processing (ICASSP), 5884–
5888. IEEE.
Friedman, J. H. 2001.
Greedy function approximation: a
gradient boosting machine. Annals of statistics, 1189–1232.
Hamilton, J. D. 2020. Time series analysis. Princeton uni-
versity press.
Lai, G.; Chang, W.-C.; Yang, Y.; and Liu, H. 2017. Modeling
Long- and Short-Term Temporal Patterns with Deep Neural
Networks. international acm sigir conference on research
and development in information retrieval.
Li, S.; Jin, X.; Xuan, Y.; Zhou, X.; Chen, W.; Wang, Y.-X.;
and Yan, X. 2019. Enhancing the locality and breaking the
memory bottleneck of transformer on time series forecast-
ing. Advances in Neural Information Processing Systems,
32.
Liu, M.; Zeng, A.; Chen, M.; Xu, Z.; Lai, Q.; Ma, L.; and
Xu, Q. 2022. SCINet: Time Series Modeling and Forecast-
ing with Sample Convolution and Interaction. Thirty-sixth
Conference on Neural Information Processing Systems.
Liu, S.; Yu, H.; Liao, C.; Li, J.; Lin, W.; Liu, A. X.; and
Dustdar, S. 2021a. Pyraformer: Low-complexity pyramidal
attention for long-range time series modeling and forecast-
ing. In International Conference on Learning Representa-
tions.
Liu, Z.; Lin, Y.; Cao, Y.; Hu, H.; Wei, Y.; Zhang, Z.; Lin,
S.; and Guo, B. 2021b. Swin transformer: Hierarchical vi-
sion transformer using shifted windows. In Proceedings of
the IEEE/CVF International Conference on Computer Vi-
sion, 10012–10022.
Salinas, D.; Flunkert, V.; and Gasthaus, J. 2017. DeepAR:
Probabilistic Forecasting with Autoregressive Recurrent
Networks. International Journal of Forecasting.
Taieb, S. B.; Hyndman, R. J.; et al. 2012. Recursive and
direct multi-step forecasting: the best of both worlds, vol-
ume 19. Citeseer.
Taylor, S. J.; and Letham, B. 2017. Forecasting at Scale.
PeerJ Prepr.
Vaswani, A.; Shazeer, N.; Parmar, N.; Uszkoreit, J.; Jones,
L.; Gomez, A. N.; Kaiser, Ł.; and Polosukhin, I. 2017. At-
tention is all you need. Advances in neural information pro-
cessing systems, 30.
Wen, Q.; Zhou, T.; Zhang, C.; Chen, W.; Ma, Z.; Yan, J.; and
Sun, L. 2022. Transformers in Time Series: A Survey. arXiv
preprint arXiv:2202.07125.
Xu, J.; Wang, J.; Long, M.; et al. 2021. Autoformer: Decom-
position transformers with auto-correlation for long-term se-
ries forecasting. Advances in Neural Information Processing
Systems, 34.
Zhou, H.; Zhang, S.; Peng, J.; Zhang, S.; Li, J.; Xiong, H.;
and Zhang, W. 2021.
Informer: Beyond Efficient Trans-
former for Long Sequence Time-Series Forecasting.
In
The Thirty-Fifth AAAI Conference on Artificial Intelligence,
AAAI 2021, Virtual Conference, volume 35, 11106–11115.
AAAI Press.
Zhou, T.; Ma, Z.; Wen, Q.; Wang, X.; Sun, L.; and Jin, R.
2022. FEDformer: Frequency enhanced decomposed trans-
former for long-term series forecasting.
In International
Conference on Machine Learning.
