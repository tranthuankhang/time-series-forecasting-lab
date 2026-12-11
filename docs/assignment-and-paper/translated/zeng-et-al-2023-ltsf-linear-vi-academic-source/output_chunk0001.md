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

Lớp tự chú ý trong kiến trúc Transformer không thể bảo toàn thông tin vị trí của chuỗi thời gian. Tuy nhiên, thông tin vị trí cục bộ, tức thứ tự của chuỗi thời gian, là quan trọng. Bên cạnh đó, thông tin thời gian toàn cục, chẳng hạn như các dấu thời gian phân cấp (tuần, tháng, năm) và các dấu thời gian độc lập với cấu trúc phân cấp (agnostic timestamps; ngày lễ và sự kiện), cũng cung cấp thông tin hữu ích (Zhou et al. 2021). Để tăng cường ngữ cảnh thời gian của đầu vào chuỗi thời gian, một thiết kế thường dùng trong các phương pháp tiên tiến nhất (state of the art, SOTA) dựa trên Transformer là đưa vào một số biểu diễn nhúng, chẳng hạn mã hoá vị trí cố định,

<!-- 2-14 -->
<sup>1</sup>Do giới hạn số trang, chúng tôi trình bày phần thảo luận về các giải pháp dự báo không dựa trên Transformer trong Phụ lục.
