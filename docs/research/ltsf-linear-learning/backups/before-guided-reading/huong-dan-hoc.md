<!-- paper-reading-lang: vi -->
<!-- paper-reading-mode: deep -->
<!-- paper-reading-minutes: 180 -->
<!-- Deep Reading coverage
| Source object | Role | Explanation / status |
| --- | --- | --- |
| Abstract, Introduction, Conclusion | Question, contributions, scope | Chapters 1,2,17 / explained |
| Preliminaries | L,T,C, IMS/DMS | Chapters 3,4 / explained |
| Transformer-based solutions, Figure1 | Baseline mechanisms and design | Chapter4 / explained; LogTrans IMS separated |
| Baseline section, unnumbered equation, Figure2 | Linear, NLinear, DLinear | Chapters5–10 / reconstructed with code and worked example |
| Experimental settings, Table1 | Data, metrics, comparators | Chapters11,12 / explained |
| Table2, quantitative results | Main benchmark and exceptions | Chapter13; complete table in HTML/evidence / explained |
| Figure3 and qualitative results | Case study, scale and bias | Chapter14 / explained; horizon conflict retained |
| Figure4 | Sensitivity to L at fixed T | Chapter14 / explained |
| Tables3–7 and analysis subsections | Recency, architecture, order, embeddings, data size | Chapter15 / explained including negative results |
| Table8 | Practical cost | Chapters9,16 / explained |
| Appendix in local PDF | Access boundary | Absent in 8-page file, not an omitted section |
| arXiv2205.13504v3 AppendixA–D, Table9, Figures5–7 | Supplementary methods, experiments, interpretation | Chapter22 / explained as distinct version, conflicts retained |
-->
# Hiểu toàn bài LTSF-Linear — từ cửa sổ dữ liệu đến sức nặng của bằng chứng

**DEEP READING · Tiếng Việt · Bản AAAI 2023 là nguồn chính.** Bài được học là *Are Transformers Effective for Time Series Forecasting?*, Ailing Zeng, Muxi Chen, Lei Zhang và Qiang Xu, AAAI 37(9), 11121–11128. Số trang dưới đây là trang PDF 1–8, tương ứng trang in 11121–11128. Tài liệu dành cho người biết Python và học máy cơ bản; các bước đại số cần cho bài được xây dựng tại chỗ. Thời lượng 180 phút là gợi ý học có tính tay, không phải kết quả đo khả năng hiểu.

PDF địa phương có SHA-256 `365a43dc42b12b28ab9f30d16a5e6900f3970bd3640fab8cc1a2df96d6e6f2dc`. Tệp này **không chứa phụ lục** dù nhiều đoạn dẫn đến Appendix. Nội dung từ nguồn bổ sung được ghi rõ; không coi phụ lục của một phiên bản arXiv là trang tiếp theo của PDF AAAI. Bộ tài liệu do AI hỗ trợ soạn và kiểm tra nguồn, không phải một lần tái lập thí nghiệm huấn luyện.

## 1. Bản đồ lập luận và hai đường học

Luận điểm đáng học nhất là cách kiểm tra một kiến trúc: nếu các nghiên cứu dùng Transformer dự báo trực tiếp nhiều bước nhưng đối chứng cũ dự báo đệ quy, lợi thế có thể đến từ chiến lược dự báo. Zeng và cộng sự đưa vào đối chứng tuyến tính cũng dự báo trực tiếp. Khi đối chứng rất đơn giản cạnh tranh mạnh, cần xem lại mức độ cần thiết của các khối phức tạp. Đây là câu hỏi về **giá trị gia tăng của thiết kế trong một giao thức cụ thể**, không phải cuộc thi xem mô hình nào có tên ấn tượng hơn. [PDF tr. 1–3]

Mạch bằng chứng có ba tầng. Bảng 2 so sánh sai số toàn mô hình trên chín bộ dữ liệu; Hình 4 và Bảng 3–7 chẩn đoán việc dùng lịch sử, thứ tự, embedding và lượng dữ liệu; Bảng 8 kiểm tra chi phí thực tế. Bảng 2 một mình không chứng minh attention là nguyên nhân gây sai số. Các phép chẩn đoán giúp thu hẹp cách diễn giải, nhưng cũng không thành định lý bất khả thi cho Transformer.

**Đường học theo bài báo:** chương 2–4 dựng bài toán và đối chứng; chương 5–10 dựng ba mô hình và phép tính; chương 11–16 đọc toàn bộ thực nghiệm; chương 17–20 nối lập luận, tự kiểm tra và luyện trình bày. Có thể chia ba buổi: nền và Linear; NLinear/DLinear và đánh giá; bằng chứng và luyện nói.

**Đường học theo slide:** slide 1 → chương 1–2; slide 2 → khối giới thiệu dưới đây và hướng dẫn riêng; slide 3 → chương 3–4; slide 4 → chương 3; slide 5 → chương 5–10; slide 6 → chương 4; slide 7 → chương 11; slide 8 → chương 12; slide 9 → chương 13; slide 10 → chương 14–16. Phần lời thoại đầy đủ cho cả mười slide cũng có ngay trong HTML sau nội dung học.

> **🎤 LIÊN QUAN SLIDE 1 — Dự báo chuỗi thời gian dài hạn**
>
> Cần hiểu: tên bài là câu hỏi thực nghiệm, không phải kết luận mọi Transformer đều vô ích. Nên nói: “Nhóm trình bày cách tác giả dùng một đối chứng tuyến tính rất đơn giản để kiểm tra lợi thế của Transformer trong dự báo xa.” Chỉ vào tên bài và AAAI 2023. Nhấn bối cảnh công bố; tránh suy rộng sang mọi mô hình hiện nay. Chuyển: “Trước hết, nhóm xin giới thiệu phần việc của các thành viên.”

> **🎤 LIÊN QUAN SLIDE 2 — Thành viên nhóm**
>
> Cần hiểu: phân công của dự án khác đóng góp khoa học của tác giả. Nên giới thiệu ngắn tên và phần việc đúng bảng slide, không giảng kỹ thuật ở đây. Chỉ lần lượt các dòng thành viên, không đọc lại mọi chữ. Chuyển: “Các phần việc này cùng phục vụ một câu hỏi: từ lịch sử, ta dự báo đoạn tương lai như thế nào?”

## 2. Chuỗi thời gian và điều có thể dự báo

Một chuỗi thời gian là các quan sát gắn với thứ tự thời gian. Dãy nhiệt độ theo giờ `[20, 21, 25, 23]` chứa thông tin khác `[25, 20, 23, 21]`: cùng tập giá trị, khác diễn biến. Một **mốc** là một lần ghi nhận; một **biến/kênh** là đại lượng được ghi. Nếu cùng giờ ghi nhiệt độ và độ ẩm, một dòng dữ liệu có hai biến. Trong dự báo đa biến, đầu vào có nhiều kênh và mục tiêu có thể cũng có nhiều kênh; điều này không buộc kiến trúc phải trộn các kênh.

**Trend** là chuyển động chậm của mức nền trong khoảng đang xét. **Seasonality** là mẫu lặp gắn với chu kỳ như 24 giờ hoặc 7 ngày. **Residual** là phần còn lại sau phép tách đã chọn. Dãy `[10,12,10,12,10,12]` gợi chu kỳ hai mốc; `[10,11,12,13,14,15]` gợi mức tăng; nhưng chỉ sáu số chưa đủ chứng minh cơ chế sinh dữ liệu. Một đột biến do hỏng cảm biến, thay đổi chế độ hoặc nhiễu có thể nằm trong residual cùng với chu kỳ.

Giả sử lịch sử là `[10,12,10,12]`. Tiếp tục `[10,12]` hợp lý nếu cơ chế lặp còn giữ. Nhưng nếu máy ngừng hoạt động, tương lai có thể là `[0,0]`. Mô hình học từ lịch sử không biết sự kiện chưa có tín hiệu đầu vào. Tác giả đưa giả thuyết rằng dự báo xa khả thi ở các chuỗi có trend và periodicity tương đối rõ [PDF tr. 1–2, 5]. Đó là **giả thuyết động cơ**, không phải chứng minh mọi chuỗi có chu kỳ đều dự báo tốt hoặc mọi chuỗi không chu kỳ đều không dự báo được.

**Distribution shift** nghĩa phân phối train và giai đoạn dùng mô hình khác nhau: mức nền tăng, phương sai đổi, chu kỳ đổi hoặc quan hệ vào–ra đổi. NLinear nhắm một dạng rất cụ thể là thay đổi mức cộng; phép trừ một mốc cuối không xử lý mọi loại shift. DLinear tách một đường làm mượt; nó không tự nhận diện nguyên nhân vật lý của trend.

## 3. Cửa sổ, nhãn và kích thước tensor

Chọn một thời điểm phát hành dự báo. Lấy $L$ mốc vừa qua làm đầu vào, $T$ mốc tiếp sau làm nhãn. $C$ là số biến. Trong tài liệu này, $X$ là ma trận lịch sử, $Y$ là tương lai thật và $\widehat Y$ là dự báo:

$$X\in\mathbb R^{L\times C}$$

$$Y,\widehat Y\in\mathbb R^{T\times C}$$

Ký hiệu $X_{j,c}$ là giá trị biến $c$ tại vị trí lịch sử $j$, với $1\le j\le L$. Ký hiệu $Y_{h,c}$ chỉ tương lai thứ $h$, với $1\le h\le T$. Bài báo viết dự báo bằng chỉ số tuyệt đối từ $L+1$ đến $L+T$; ở đây dùng chỉ số horizon $h$ để ít nhầm. Hai cách biểu diễn cùng một đoạn tương lai. [PDF tr. 2]

Ví dụ tự tạo, một biến, dữ liệu `[2,4,6,8,10,12]`, $L=3$, $T=2$, stride 1. Mẫu đầu là `[2,4,6] → [8,10]`; mẫu tiếp theo là `[4,6,8] → [10,12]`. Nhãn đã có sẵn trong lịch sử lưu trữ, không cần người ngồi gán từng số. Khi vận hành ở thời điểm thật, nhãn tương lai chưa có; mô hình chỉ nhận phần lịch sử.

Với một đoạn liên tục có $N$ mốc, không padding và không vượt biên đoạn, số cửa sổ stride $s$ là:

$$n=\max\left(0,\left\lfloor\frac{N-L-T}{s}\right\rfloor+1\right)$$

Đây là **suy luận bổ sung từ cách cắt cửa sổ**, không phải công thức đánh số của paper. Với $N=6,L=3,T=2,s=1$, tử số là 1, nên có 2 mẫu, không phải 6 mẫu. Với $N=5$ chỉ có 1 mẫu. Các mẫu liên tiếp dùng chung nhiều mốc nên không độc lập thống kê. Khi loader dùng thêm $L$ mốc lịch sử trước biên validation/test, phải tính trên đoạn có ngữ cảnh đó; không áp công thức máy móc cho số mốc nhãn riêng.

**Ví dụ slide 4:** ETTh2 ghi theo giờ. $336/24=14$ ngày lịch sử; $96/24=4$ ngày tương lai. Bảy biến được đo tại mỗi giờ nên **336 × 7 → 96 × 7**. Hình slide chỉ vẽ biến nhiệt độ dầu, không có nghĩa mô hình chỉ dự báo một biến. 336 là số hàng đầu vào, không phải số mẫu của toàn tập; 96 là số bước, không phải số biến.

![Hình dự án: một cửa sổ ETTh2, đường lịch sử và nhãn tương lai](assets/etth2-input-output.png)

Đọc hình: đường bên trái vạch là lịch sử được phép dùng. Đường bên phải là quan sát thực dùng chấm điểm, không phải dự báo của mô hình. Chọn hai giờ cùng biến để hình dung một ô đầu vào và một ô nhãn. Nguồn hình: `presentation/assets/etth2-input-output.png`, hình dữ liệu của dự án, không phải Hình 1–4 của tác giả.

Code xử lý một lô $B$ cửa sổ cùng lúc:

$$X_{\mathrm{batch}}\in\mathbb R^{B\times L\times C}$$

$$\widehat Y_{\mathrm{batch}}\in\mathbb R^{B\times T\times C}$$

`B` là batch size, không phải một trục thời gian mới. Ví dụ batch 16: `[16,336,7] → [16,96,7]`. `permute(0,2,1)` chỉ đổi cách sắp trục thành `[16,7,336]` để `nn.Linear` tác động lên trục cuối. Nó không trộn số liệu hay học thêm trọng số. [Code: `LTSF-Linear/models/Linear.py`, `forward`]

> **🎤 LIÊN QUAN SLIDE 4 — Đầu vào và đầu ra của một dự báo**
>
> Cần hiểu: mẫu, mốc, biến, nhãn và đơn vị giờ. Nói: “Mỗi hàng là một giờ và có bảy số đo. Ta đưa vào 336 giờ, tức 14 ngày, để dự báo 96 giờ tiếp theo, tức bốn ngày. Đường cam là đáp án đã ghi nhận để đánh giá.” Chỉ vạch chia, đường xanh, đường cam rồi hai kích thước. Tránh gọi đường cam là kết quả mô hình. Chuyển: “Vậy mô hình biến 336 giá trị của từng biến thành 96 dự báo bằng cách nào?”

## 4. Vì sao cần đối chứng dự báo trực tiếp

**Hồi quy** là học một hàm xuất số thực từ ví dụ vào–ra. Với forecast, ví dụ là cửa sổ và nhãn tiếp theo. **Recursive/IMS** học dự báo một bước rồi dùng chính dự báo đó cho bước sau. Ví dụ quy tắc đã học là “cộng 1”: bắt đầu ở 10 được 11,12,13; nếu sai bước đầu thành 12, chuỗi sau có thể thành 13,14. Sai số có đường truyền qua đầu vào các bước sau. Không có bảo đảm nó luôn tăng đều: động lực và sai số có thể triệt tiêu nhau.

**Direct multi-step/DMS trong paper** tối ưu cả đoạn tương lai và xuất $T$ bước trong một lần. Mỗi horizon có thể có trọng số riêng. Nó loại đường truyền đệ quy từ dự báo bước trước sang bước sau trong các mô hình đang xét, nhưng vẫn sai do dữ liệu nhiễu, shift, mô hình thiếu dung lượng hoặc học chưa tốt. Tài liệu thống kê đôi khi tách “direct” từng horizon và “multiple-output”; khi trình bày bài này nên giữ định nghĩa DMS mà tác giả dùng. [PDF tr. 2]

Preliminaries còn nêu đánh đổi **bias–variance**. Bias là sai lệch có hệ thống của cách dự báo; variance ở đây là độ biến thiên của mô hình/dự báo khi tập học thay đổi, khác phương sai các giá trị trong một chuỗi. IMS tái sử dụng một mô hình một bước nên có thể ước lượng ít tham số hơn và phương sai thấp hơn; đổi lại, sai lệch một bước có thể lan khi lặp. DMS có thể hợp lý hơn khi mô hình một bước khó đủ chính xác hoặc T lớn. Ví dụ có một quy luật một bước gần hoàn hảo và chỉ cần hai bước, IMS chưa chắc thua một mô hình xuất hàng trăm hệ số từ ít mẫu. Đây là diễn giải đánh đổi mà tác giả nêu, không định luật IMS luôn phương sai thấp hơn trong mọi cách huấn luyện, và cũng không phải NLinear “bias” cùng nghĩa với bias thống kê này: hệ số chệch $b$ chỉ là một tham số cộng của lớp.

> **🎤 LIÊN QUAN SLIDE 3 — Bài toán dự báo chuỗi thời gian dài hạn**
>
> Cần hiểu: đây là hồi quy có giám sát; DMS và IMS khác chiến lược phát dự báo. Nói: “Để kiểm tra phần lợi ích của kiến trúc, tác giả cho mô hình tuyến tính cũng xuất cả đoạn tương lai trong một lần.” Chỉ vào câu hỏi nghiên cứu. Nhấn so sánh cùng chiến lược, tránh nói DMS không có sai số. Chuyển: “Một lần dự báo nhận và trả về những mảng số có kích thước cụ thể như sau.”

### Attention cần hiểu đến đâu

Attention là phép tổng hợp giá trị dựa trên mức phù hợp giữa truy vấn và khóa. Với $L$ token lịch sử, chiều biểu diễn $d$, đặt $Q,K\in\mathbb R^{L\times d_k}$ và $V\in\mathbb R^{L\times d_v}$. Công thức nền từ Vaswani và cộng sự, **không phải công thức mới của Zeng**, là:

$$A=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)$$

$$H=AV$$

$QK^\top$ có kích thước $L\times L$; hàng $j$ cho mức phù hợp của truy vấn $j$ với mọi khóa. Softmax theo hàng biến các điểm thành trọng số dương tổng bằng 1. Nhân $V$ tạo một tổng có trọng số của các vector giá trị. Ví dụ hai trọng số `[0.75,0.25]` và hai giá trị `[10,20]` cho $0.75\cdot10+0.25\cdot20=12.5$. Đây chỉ là minh họa một hàng attention, không phải trọng số đo từ paper. Các phép chiếu tạo $Q,K,V$ học được; trọng số attention thay đổi theo đầu vào, khác ma trận thời gian cố định sau học của Linear.

**Positional encoding** cho biết vị trí tương đối trong cửa sổ, ví dụ mốc thứ 1 hay 96. **Temporal/timestamp encoding** cho biết ngữ cảnh lịch như giờ trong ngày, thứ trong tuần hoặc tháng. Hai cửa sổ đều có vị trí 1 nhưng có thể bắt đầu vào thứ Hai và Chủ nhật. Lịch tương lai có thể biết trước nên cung cấp timestamp không tự động là leakage; cung cấp số đo tương lai chưa có thì là chuyện khác.

**Suy luận bổ sung — chỉnh thuật ngữ “bất biến thứ tự”.** Self-attention không vị trí, không mask cấu trúc có tính **đẳng biến hoán vị**: hoán vị token làm đầu ra hoán vị tương ứng, chứ không nhất thiết đầu ra giữ nguyên. Với ma trận hoán vị $P$, các bước là $Q'=PQ$, $K'=PK$, $V'=PV$; điểm số thành $P(QK^\top)P^\top$; softmax theo hàng cho $A'=PAP^\top$; nên:

$$H'=PAP^\top PV=PH$$

Điều này nói phép toán chưa có khái niệm vị trí riêng, không chứng minh Transformer có vị trí sẽ luôn mất toàn bộ thứ tự. Paper dùng từ *permutation-invariant* và diễn giải mạnh về mất thông tin thời gian [PDF tr. 1–3,6]; nên xem đó là lập luận của tác giả được thí nghiệm kiểm tra, không phát biểu như một định lý đã chứng minh cho toàn kiến trúc.

### Đọc Hình 1 và các mô hình đối chứng

![Hình 1 gốc: các bước của những kiến trúc dự báo Transformer](assets/zeng-figure-1.png)

Đọc từ trái sang phải: tiền xử lý → embedding → encoder → decoder. Hộp nét liền/nét đứt chỉ thao tác thiết yếu/tùy chọn trong sơ đồ tổng hợp; các màu ở hai cột cuối là các kiến trúc khác nhau, không phải năm tầng chạy nối tiếp. Các mô hình cùng dự báo dài hạn nhưng có inductive bias, cách tổng hợp và decoder khác nhau. [PDF tr. 3, Hình 1]

| Mô hình | Thao tác cần hiểu và điều không nên đồng nhất |
|---|---|
| Informer | ProbSparse ưu tiên một số truy vấn có phân bố attention nổi bật; distilling giảm độ dài biểu diễn; decoder tạo đoạn tương lai trực tiếp. Không đơn giản là tùy tiện bỏ mọi điểm ít giá trị. |
| Autoformer | Phân rã chuỗi lặp trong mô hình và auto-correlation tìm độ trễ có mẫu giống nhau, tổng hợp các chuỗi dịch. Khác dot-product attention ở từng cặp token. |
| FEDformer | Phân rã cùng khối miền tần số; bài Zeng so bản Fourier. Fourier biểu diễn dao động chậm/nhanh qua tần số, không biến dự báo thành một quy luật chu kỳ hoàn hảo. Công trình còn có biến thể wavelet. |
| Pyraformer | Attention trên cấu trúc kim tự tháp nhiều độ phân giải, nối mẫu gần và xa qua các mức. Không phải một tên khác của Informer. |
| LogTrans | Logsparse mask và convolutional self-attention, xuất hiện ở Hình 1; không có cột ở Bảng 2 chính. |
| Closest Repeat | Lặp số cuối từng biến cho mọi horizon: không học, không có attention; một đối chứng persistence quan trọng. |

Các tuyên bố độ phức tạp $O(L\log L)$ hoặc $O(L)$ trong mô tả kiến trúc giữ những chiều và giả định khác cố định; chúng không trực tiếp xếp hạng mili giây toàn chương trình. Bảng 8 sẽ kiểm tra điều đó.

Riêng **LogTrans được Hình1 gắn decoder IMS**; không lấy sự có mặt của nó trong sơ đồ để nói mọi Transformer trong hình đều DMS. Bốn Transformer có cột trong Bảng2 chính là phạm vi đối chứng DMS được trình bày.

> **🎤 LIÊN QUAN SLIDE 6 — Các mô hình đối chứng trong bài báo**
>
> Cần hiểu: cơ chế cốt lõi từng baseline và phạm vi cột kết quả. Nói: “Bốn Transformer xử lý lịch sử theo những cách khác nhau: chọn truy vấn, tìm độ trễ lặp, xử lý miền tần số và tổng hợp nhiều mức thời gian. Repeat chỉ giữ nguyên giá trị cuối.” Chỉ hướng trái–phải Hình 1 rồi từng tên trong bảng; nhấn đây không phải một kiến trúc đồng nhất. Tránh kể LogTrans như một cột Bảng 2. Chuyển: “Ta sẽ thử các cách này trên những chuỗi có quy mô và tần suất rất khác nhau.”

## 5. Linear: một lớp học gì

Vấn đề cần giải quyết: biến lịch sử của mỗi kênh thành cả đoạn tương lai mà không dùng hồi quy đệ quy. Với một kênh $c$, vector cột $x_c\in\mathbb R^L$, paper viết:

$$\widehat y_c=Wx_c$$

$W\in\mathbb R^{T\times L}$; hàng $h$ chứa $L$ hệ số dành cho horizon $h$. Nhân hàng với vector cột lấy từng hệ số nhân số tương ứng rồi cộng. Code có bias mặc định của `nn.Linear`, nên công thức đối chiếu code là:

$$\widehat y_{h,c}=\sum_{j=1}^{L}W_{h,j}X_{j,c}+b_h$$

$b\in\mathbb R^T$ là độ dịch riêng cho từng horizon, không nhân với đầu vào. Đây là phép affine; cộng đồng thường vẫn gọi lớp tuyến tính. Không có yêu cầu $W$ dương, tổng hàng bằng 1 hay trọng số giảm theo độ xa. Trọng số âm có thể lấy hiệu để dự báo xu hướng; dự báo theo thời gian có thể cong hoặc dao động, không bắt buộc là đường thẳng. [PDF tr. 3–4; code `models/Linear.py`]

![Hình 2 gốc: mọi điểm lịch sử nối đến các điểm dự báo](assets/zeng-figure-2.png)

Chấm dưới là lịch sử, chấm trên là tương lai; mỗi dây minh họa một hệ số trong $W$. Một chấm tương lai nhận tổng từ cả lịch sử. Hình không cho giá trị hệ số, dấu, bias hay bảy kênh cụ thể; đừng suy từ độ đậm của dây ra trọng số đã học.

**Ví dụ xuyên suốt tự tạo:** chọn $L=3,T=2,C=1$, $x=[2,4,8]^\top$. Tất cả trọng số sau đây do người soạn đặt để tính tay, **không phải trọng số hoặc kết quả công bố**:

$$W=\begin{bmatrix}0&0.5&0.5\\0&0&1\end{bmatrix}$$

$$b=\begin{bmatrix}1\\2\end{bmatrix}$$

Horizon 1: $0\cdot2+0.5\cdot4+0.5\cdot8+1=7$. Horizon 2: $0\cdot2+0\cdot4+1\cdot8+2=10$. Kết quả `[7,10]` có shape `[2]`. Việc horizon đầu nhỏ hơn số cuối 8 hoàn toàn được phép: ta đang học dự báo chứ không ràng buộc phải tăng.

### Trọng số được học ra sao

Code khởi tạo lớp, tính dự báo, tính MSE, dùng gradient và Adam cập nhật tham số qua nhiều cửa sổ. Một cặp vào–ra không đủ xác định mọi hệ số. **Suy luận bổ sung**, với lỗi $e_{n,h,c}=\widehat Y_{n,h,c}-Y_{n,h,c}$, loss trên batch cho gradient:

$$\frac{\partial\mathcal L}{\partial W_{h,j}}=\frac{2}{BTC}\sum_{n=1}^{B}\sum_{c=1}^{C}e_{n,h,c}X_{n,j,c}$$

Giải từng bước: đạo hàm $e^2$ theo $e$ là $2e$; đạo hàm dự báo theo $W_{h,j}$ là đầu vào $X_{n,j,c}$; nhân theo quy tắc dây chuyền rồi cộng những mẫu/kênh dùng hệ số đó. Một bước gradient descent minh họa là $W_{h,j}\leftarrow W_{h,j}-\eta\,\partial\mathcal L/\partial W_{h,j}$ với $\eta>0$; code dùng Adam nên có thêm trạng thái moment, không đúng y hệt bước SGD này.

Ví dụ một đầu vào vô hướng 2, dự báo $2w$, nhãn 6, $w=1$: lỗi $-4$, đạo hàm loss $2(-4)2=-16$. Với bước học minh họa $0.01$, hệ số mới $1.16$, dự báo $2.32$ tiến gần 6. Đây là một ví dụ tối ưu một tham số, không mô phỏng nguyên huấn luyện paper.

## 6. Chia sẻ trọng số khác trộn biến

Trong cấu hình chung, mỗi kênh nhận cùng $W,b$ nhưng chỉ lấy lịch sử của chính nó. Hai biến có thể là nhiệt độ và độ ẩm: chung “cách cân các mốc thời gian”, không cộng độ ẩm vào dự báo nhiệt độ. Toàn ma trận có thể viết:

$$\widehat Y=WX+b\mathbf1_C^\top$$

$WX$ có shape $T\times C$ vì $(T\times L)(L\times C)$. Cột $c$ của kết quả chỉ dùng cột $c$ của $X$. Bias $b\mathbf1_C^\top$ lặp vector $b$ qua các cột. Shape đa biến không chứng minh có tương tác liên biến. [PDF tr. 4; code `individual=False`]

Ví dụ thêm kênh $x_2=[20,40,80]^\top$, với cùng $W,b$ trên: dự báo thứ hai `[61,82]`. Kênh đầu vẫn `[7,10]`. Nếu chỉ sửa 20 thành 200 mà hệ số cột thời gian đầu bằng 0, đầu ra cả hai kênh không đổi; nếu sửa 80 thành 100, chỉ đầu ra kênh hai đổi. Khi học, gradient từ cả hai kênh cộng vào $W$ chung, nên chúng **cùng ảnh hưởng việc học** dù không trao đổi đầu vào trong một lần suy luận.

Code có `individual=True`, mỗi kênh một lớp riêng: vẫn độc lập kênh nhưng **không còn sharing**. Một mô hình trộn biến sẽ có dạng tổng theo cả chỉ số kênh nguồn $c'$; đây là kiến trúc khác, không phải cấu hình mặc định bài đang giải thích. Độc lập kênh và chia sẻ trọng số là hai lựa chọn riêng biệt.

Luồng code cần theo được: `[B,L,C]` → hoán vị `[B,C,L]` → áp `nn.Linear(L,T)` lên trục cuối → `[B,C,T]` → hoán vị về `[B,T,C]`. Ma trận lưu trong PyTorch có shape `[T,L]`; phép tính trên vector hàng thực thi tương đương nhân với $W^\top$. Không mâu thuẫn với công thức vector cột.

## 7. NLinear: trừ một mốc rồi cộng lại

NLinear hỏi: nếu hình dạng tương đối giống nhau nhưng mức nền khác, có thể học phần thay đổi thay vì mức tuyệt đối không? Đặt $a_c=X_{L,c}$ là mốc cuối mỗi cửa sổ. Các bước theo paper tr. 5 và `models/NLinear.py`:

$$z_c=x_c-a_c\mathbf1_L$$

$$u_c=Wz_c+b$$

$$\widehat y_c=u_c+a_c\mathbf1_T$$

$z_c\in\mathbb R^L$ là lịch sử tương đối; $u_c\in\mathbb R^T$ là dự báo chênh với mốc cuối; $\mathbf1_L$ và $\mathbf1_T$ là các vector toàn số 1 có độ dài tương ứng. Trừ cùng một số khỏi mọi mốc; cộng lại cùng số vào mọi horizon. Giá trị cuối $z_{L,c}=0$, nhưng các dự báo $u_{h,c}$ không buộc bằng 0.

**Tiếp tục cùng ví dụ tự tạo.** $x=[2,4,8]$, $a=8$, nên $z=[-6,-4,0]$. Dùng đúng $W,b$ của chương 5 để nhìn tác dụng tiền xử lý:

$$u_1=0(-6)+0.5(-4)+0.5(0)+1=-1$$

$$u_2=0(-6)+0(-4)+1(0)+2=2$$

Cộng mốc: $\widehat y=[-1+8,2+8]=[7,10]$. Trùng Linear trong ví dụ này vì tổng mỗi hàng $W$ bằng 1. Sự trùng không có nghĩa hai cách luôn giống nhau. Giữ $x,b$, thay hàng đầu thành `[0,0,0.5]`: Linear cho $0.5\cdot8+1=5$; NLinear cho $0.5\cdot0+1+8=9$. Các mô hình thực tế còn học ma trận khác nhau nên không dùng ví dụ cùng trọng số để xếp hạng độ chính xác.

### Tính dịch mức: suy diễn chính xác và phạm vi

**Suy luận bổ sung**, cố định tham số và cộng $k$ vào mọi mốc của một kênh. Khi đó $x'_c=x_c+k\mathbf1_L$, mốc mới $a'_c=a_c+k$. Thay vào bước trừ:

$$z'_c=(x_c+k\mathbf1_L)-(a_c+k)\mathbf1_L=z_c$$

Vì đầu vào lớp không đổi, $u'_c=u_c$. Cộng mốc mới:

$$\widehat y'_c=\widehat y_c+k\mathbf1_T$$

Đây là đẳng thức cho phép dịch cộng đồng đều của đầu vào khi tham số cố định. Với ví dụ `[12,14,18]`, đầu vào sau trừ vẫn `[-6,-4,0]`, đầu ra `[17,20]`, đúng bằng `[7,10]+10`. Nó không chứng minh giảm MSE trên mọi dataset và không bao phủ biến đổi phương sai hay chu kỳ.

Khai triển cũng cho một góc nhìn khác:

$$\widehat y_c=Wx_c+b+(\mathbf1_T-W\mathbf1_L)a_c$$

Vì $a_c$ là một phần tử của $x_c$, toàn ánh xạ vẫn affine trong đầu vào, với hệ số hiệu dụng bị ràng buộc tổng mỗi hàng bằng 1. NLinear không tự trở thành mạng phi tuyến chỉ vì có “normalization”.

**Không phải z-score.** Z-score dùng trung bình và độ lệch chuẩn ước lượng từ train; NLinear trừ giá trị cuối từng cửa sổ và không chia độ lệch chuẩn. Code có thể z-score dữ liệu trước rồi vẫn chạy NLinear: hai phép ở hai tầng khác nhau. `seq_last=x[:,-1:,:].detach()` giữ shape `[B,1,C]` cho broadcasting. `detach()` ngắt gradient qua đường mốc này; nó không xóa giá trị và không biến mốc thành số tương lai.

## 8. DLinear: làm mượt, lấy phần dư, hai phép chiếu

DLinear đưa một gợi ý cấu trúc vào mô hình: phần biến đổi chậm và phần chênh quanh nó có thể cần trọng số thời gian khác nhau. Paper mô tả moving average nhưng không cho kernel số cụ thể trong PDF AAAI; code đang đọc cố định **25**, stride 1, lặp giá trị biên. [PDF tr. 4–5; `models/DLinear.py`]

Đặt kernel lẻ $K=2q+1$. Mở rộng chuỗi bằng lặp phần tử đầu/cuối: $\widetilde x_j=x_1$ khi $j<1$, $\widetilde x_j=x_j$ khi $1\le j\le L$, và $\widetilde x_j=x_L$ khi $j>L$. Trung bình ở vị trí $j$ là:

$$m_j=\frac1K\sum_{v=-q}^{q}\widetilde x_{j+v}$$

$$r_j=x_j-m_j$$

$m,r\in\mathbb R^L$, cùng chiều với lịch sử. Padding $q$ phần tử ở mỗi đầu tạo chiều $L+2q$; pooling kernel $K$, stride 1 tạo $L+2q-K+1=L$. Với code $K=25$, $q=12$. Kernel đếm **mốc**, không mặc định giờ hay một chu kỳ đầy đủ: trên ETTh là 25 giờ, trên ETTm là 6 giờ 15 phút.

### Cùng ví dụ, kernel nhỏ để tính tay

Ví dụ giảng dạy vẫn $x=[2,4,8]$. Chọn **K=3 để tính tay, khác kernel 25 của code**. Lặp biên được `[2,2,4,8,8]`. Ba cửa sổ liên tiếp là `[2,2,4]`, `[2,4,8]`, `[4,8,8]`, do đó:

$$m=\begin{bmatrix}8/3\\14/3\\20/3\end{bmatrix}$$

$$r=\begin{bmatrix}-2/3\\-2/3\\4/3\end{bmatrix}$$

Từng vị trí thỏa $m_j+r_j=x_j$. Ví dụ điểm cuối $20/3+4/3=8$. Phần dư âm không phải lỗi; nghĩa là số gốc nằm dưới đường làm mượt tại vị trí đó. Padding 0 thay vì lặp biên sẽ làm số đầu/cuối bị kéo xuống, nên kiểu padding là một phần của cơ chế cần ghi rõ.

Với hai nhánh, đặt $W_m,W_r\in\mathbb R^{T\times L}$ và $b_m,b_r\in\mathbb R^T$:

$$\widehat y_c=(W_m m_c+b_m)+(W_r r_c+b_r)$$

Hai nhánh tạo hai vector dự báo chiều $T$ rồi cộng từng horizon. Chúng không dự báo xong trend rồi đưa dự báo trend vào nhánh residual. Cả hai lấy thành phần của **lịch sử**; kết quả cộng mới là đầu ra.

**Tiếp phép tính tự tạo:** dùng $W_m=W$ ở ví dụ Linear, $b_m=[1,2]$; đặt $W_r=2W,b_r=[0,0]$ để cho hai nhánh khác nhau. Nhánh trend:

$$W_m m+b_m=\begin{bmatrix}20/3\\26/3\end{bmatrix}$$

Vì hàng đầu lấy $(14/3+20/3)/2+1=20/3$; hàng sau lấy $20/3+2=26/3$. Nhánh dư:

$$W_r r=\begin{bmatrix}2/3\\8/3\end{bmatrix}$$

Cộng được $[22/3,34/3]\approx[7.333,11.333]$. Bảng đối chiếu cùng chuỗi: Linear `[7,10]`; NLinear `[7,10]` với ma trận hàng tổng 1 đã chọn; DLinear `[7.333,11.333]` với nhánh dư gấp đôi. Đây là **luồng tính**, không phải benchmark hay bằng chứng DLinear tốt hơn. Muốn so chính xác phải có nhãn thật, huấn luyện và giao thức đánh giá.

### Tại sao trung bình ở giữa cửa sổ không gây nhìn trước tương lai

Tại một vị trí lịch sử, kernel có thể dùng các mốc lịch sử đứng sau vị trí đó. Nhưng khi phát hành dự báo ở cuối cửa sổ, **toàn bộ cửa sổ đã quan sát được**. Không mốc nào sau thời điểm phát hành đi vào phép tách. Vì vậy centered moving average trong cửa sổ lịch sử không tự là leakage. Nếu lấy moving average từ toàn chuỗi gồm cả nhãn tương lai rồi cắt lại đầu vào thì có thể gây leakage: đó là quy trình khác code đang xét.

**Residual không là mùa vụ thuần.** Paper đặt tên `seasonal` cho nhánh còn lại; phép trừ chỉ định nghĩa một bộ lọc, không chứng minh thành phần này tuần hoàn. Nhiễu, spike, thay đổi nhanh và chu kỳ đều có thể ở đó. “DLinear dự báo riêng xu hướng và phần dư” chính xác hơn “DLinear tách được mùa vụ thật”.

> **🎤 LIÊN QUAN SLIDE 5 — Ba kiến trúc của họ LTSF-Linear**
>
> Cần hiểu sâu: phép chiếu thời gian, sharing không mixing, trừ/cộng mốc, padding và hai nhánh. Nên nói: “Linear học tổng có trọng số. NLinear đổi sang mức chênh với số cuối rồi cộng lại. DLinear làm mượt lịch sử, lấy phần dư, chiếu riêng hai phần rồi cộng dự báo.” Chỉ Hình 2 từ chấm dưới lên chấm trên; với DLinear dùng tay tách hai đường song song. Nhấn phần dư có cả nhiễu, kernel 25 theo code. Tránh gọi ba mô hình cùng nối tiếp hoặc NLinear là z-score. Chuyển: “Để biết những mô hình này hữu ích đến đâu, ta cần đối chứng và dữ liệu.”

## 9. DLinear vẫn tuyến tính và số tham số nói gì

**Suy luận bổ sung, không phải định lý tác giả công bố.** Với $L,K$ cố định và padding lặp biên, moving average là một phép tuyến tính $m=Mx$, $M\in\mathbb R^{L\times L}$. Kernel 3 trên ví dụ có ma trận:

$$M=\frac13\begin{bmatrix}2&1&0\\1&1&1\\0&1&2\end{bmatrix}$$

Hàng đầu có hệ số 2 vì giá trị biên xuất hiện hai lần. Phần dư $r=(I-M)x$, $I$ là ma trận đơn vị $L\times L$. Thế vào dự báo:

$$\widehat y=W_mMx+W_r(I-M)x+b_m+b_r$$

$$W_{\mathrm{eff}}=W_mM+W_r(I-M)$$

$$\widehat y=W_{\mathrm{eff}}x+b_{\mathrm{eff}}$$

Do đó phép tách này không tự tăng biểu đạt thành phi tuyến. Nếu đặt hai nhánh cùng $W_0$ thì $W_0M+W_0(I-M)=W_0$, khôi phục mọi Linear về mặt hàm; đặt tổng bias bằng bias Linear là đủ. Khác biệt học thực tế có thể do tham số hóa, tối ưu và gợi ý cấu trúc. Không dùng đẳng thức trên để nói hai cách huấn luyện sẽ cho cùng trọng số hoặc cùng MSE.

Với sharing, Linear/NLinear có $TL+T$ tham số học (trọng số cộng bias). NLinear thêm thao tác dữ liệu nhưng không thêm tham số. DLinear có:

$$P_D=2(TL+T)$$

Với $L=336,T=96$: $336\cdot96=32\,256$ trọng số, thêm 96 bias thành **32.352 mỗi nhánh**; cả DLinear **64.704**. Với $L=96,T=720$: mỗi nhánh $69\,120+720=69\,840$, hai nhánh **139.680**, khớp làm tròn **139,7K** ở Bảng 8. Nếu `individual=True`, nhân thêm $C$. Không nhân số tham số với batch; nhiều cửa sổ dùng cùng tham số.

Chi phí phép chiếu một batch là bậc $O(BCTL)$, hai nhánh gấp khoảng hai lần phần nhân ma trận. Moving average code còn có chi phí phụ thuộc kernel; với $K=25$ cố định, phần này tuyến tính theo chiều dài. Vì $T$ có thể lớn, nói “Linear luôn O(L)” mà không nêu giữ $T,C,B$ cố định là dễ gây hiểu nhầm. Số tham số thấp không chứng minh không thể overfit, và độ phức tạp thấp không bảo đảm thời gian thực tế theo đúng tỷ lệ tham số.

## 10. Bộ suy diễn toán học và điểm dừng của lập luận

**Mục tiêu:** dựng ánh xạ lịch sử → dự báo và loss, không dựng định lý rằng tuyến tính luôn thắng. **Status: COHERENT AS STATED.** Đối tượng xuyên suốt là dự báo $\widehat Y$ trên cùng horizon và sai số với $Y$. **Giả định:** dữ liệu số thực; các cửa sổ cùng $L,T,C$; sharing khi không nói khác; kernel lẻ, lặp biên; tham số cố định khi chứng minh tính dịch mức hoặc gộp lớp. **Chiến lược:** định nghĩa shape → phép chiếu → thay biến → phân rã → sai số.

| Bước | Loại phát biểu | Điều kiện và kết quả |
|---|---|---|
| $\widehat y=Wx+b$ | Định nghĩa mô hình theo code | $W:T\times L$, $b:T$; paper lược bias |
| Trừ $a$, chiếu, cộng $a$ | Định nghĩa NLinear | $a$ là giá trị cuối lịch sử từng kênh |
| NLinear dịch đầu ra theo $k$ | Đẳng thức suy ra | Cộng đồng đều cùng $k$ vào toàn cửa sổ, tham số giữ cố định |
| $m=Mx$, $r=(I-M)x$ | Đẳng thức | Kernel và kiểu padding cố định |
| Gộp DLinear thành affine | Đẳng thức suy ra | Không có khối phi tuyến bổ sung trong hai nhánh |
| “Tách trend giúp học tốt” | Diễn giải thiết kế | Cần kiểm tra bằng dữ liệu; không theo ra từ đại số |
| “Chuỗi có trend/periodicity dễ dự báo xa hơn” | Giả thuyết động cơ | Không là bảo đảm xác suất hay định lý trong bài |
| “Transformer overfit nhiễu” | Diễn giải thực nghiệm của tác giả | Các phép thử phù hợp với diễn giải, chưa xác định duy nhất nguyên nhân |

Không có xấp xỉ ở các phép nhân, trừ và gộp lớp trên. Số thập phân 7.333 là làm tròn của $22/3$, không phải phép xấp xỉ mô hình. Mọi suy luận bổ sung được tách khỏi công thức tác giả; không có nghĩa đã chứng minh cơ chế nhân quả giải thích toàn bộ benchmark.

## 11. Chín bộ dữ liệu: đọc đơn vị trước khi đọc điểm

| Bộ dữ liệu | Mốc / bộ | Biến | Khoảng cách mốc dùng khi giải thích |
|---|---:|---:|---|
| ETTh1, ETTh2 | 17.420 | 7 | 1 giờ |
| ETTm1, ETTm2 | 69.680 | 7 | 15 phút; Bảng 1 PDF in 5 phút, cần ghi lỗi nguồn |
| Electricity | 26.304 | 321 | 1 giờ |
| Traffic | 17.544 | 862 | 1 giờ |
| Weather | 52.696 | 21 | 10 phút |
| Exchange-Rate | 7.588 | 8 | 1 ngày / mốc dữ liệu tỷ giá |
| ILI | 966 | 7 | 1 tuần |

Đây là số liệu mô tả trong **Bảng 1**, không phải số mẫu train/test. Hai ETTh cộng hai ETTm cùng năm bộ khác tạo **chín** bộ, dù bảng có bảy dòng nhóm. “Transformer” trong Electricity Transformer Temperature là **máy biến áp điện**, không liên quan tên kiến trúc Transformer. Traffic đo road occupancy chứ không tùy tiện gọi là đếm xe. ILI là giám sát triệu chứng giống cúm, không đồng nhất với số ca xét nghiệm xác nhận. [PDF tr. 4; mô tả chi tiết được dẫn Appendix ngoài PDF]

**Đối chiếu ETTm:** PDF Bảng 1 in `5min`. Code loader nhân bốn lần số mốc mỗi giờ và mã hóa `minute//15`, phù hợp 15 phút. Phải trình bày đây là đối chiếu nguồn, không nói PDF ghi 15 phút. 96 bước ETTh = 4 ngày; 96 bước ETTm = 24 giờ; 96 bước Weather = 16 giờ. Cùng horizon số bước không có nghĩa cùng thời gian vật lý. Exchange-Rate nên nói 720 mốc ghi theo ngày thay vì hứa đúng 720 ngày lịch liên tiếp nếu chưa kiểm lịch giao dịch.

Nhiều kênh và nhiều mốc không nhất thiết tạo nhiều đơn vị độc lập: cảm biến gần nhau có thể tương quan, cửa sổ chồng lấn. ILI có ít mốc và horizon theo tuần nên không diễn giải điểm số như cùng điều kiện với hàng Traffic. Tần suất và tính chu kỳ quyết định ý nghĩa “lịch sử dài” của từng bộ.

> **🎤 LIÊN QUAN SLIDE 7 — Quy mô và đặc điểm của chín bộ dữ liệu**
>
> Cần hiểu: đếm bộ dữ liệu, tần suất và số mốc khác mẫu. Nói: “Bảng gộp bốn bộ ETT thành hai dòng. Một mốc chứa tất cả các biến; số cửa sổ học còn phụ thuộc lịch sử và horizon. Ví dụ 96 bước là bốn ngày ở ETTh nhưng chỉ một ngày ở ETTm.” Chỉ cột tần suất rồi số biến; không đọc hết mọi số. Nhấn 15 phút ETTm là giá trị đã đối chiếu code. Chuyển: “Các bộ này được chia và chấm như thế nào để số lỗi đáng tin?”

## 12. Giao thức đánh giá, chuẩn hóa và sai số

Đối với dự báo tương lai, chia theo thứ tự thời gian: train trước, validation sau để chọn mô hình, test cuối để ước lượng khả năng dùng về sau. Không xáo các cửa sổ đã chồng lấn rồi chia ngẫu nhiên, vì phần lịch sử/nhãn sát nhau có thể xuất hiện ở cả hai phía. Việc shuffle thứ tự **các batch train** sau khi chia đúng có thể hợp lệ; khác với đảo thời gian trong từng cửa sổ hoặc trộn biên train–test.

Code ETT dùng 12 tháng train, 4 tháng validation, 4 tháng test, mỗi tháng quy ước 30 ngày: ở ETTh là 8.640, 2.880, 2.880 mốc nhãn theo các mốc biên. Tổng phần dùng theo quy ước là 14.400 mốc, khác tổng 17.420 của file. Với ETTm, nhân các mốc biên này với 4. Loader custom dùng khoảng 70/10/20, phần lẻ do ép kiểu nguyên. Đừng nói paper có sẵn mọi con số giao thức này ở Bảng 1; đây là kiểm tra **code** và nguồn bổ sung. [Code `data_provider/data_loader.py`]

Validation/test có thể dùng $L$ mốc quá khứ trước biên để tạo cửa sổ đầu. Điều này hợp lệ nếu nhãn được chấm nằm trong đúng giai đoạn và lịch sử đã có ở thời điểm phát hành. Ví dụ test bắt đầu giờ 1000, lấy đầu vào 904–999 để dự báo 1000–1095 không “dùng train để chấm train”; nó mô phỏng dữ liệu sẵn có. Nguy cơ leakage nằm ở dùng nhãn tương lai, fit tiền xử lý trên tương lai hoặc chọn mô hình nhờ test.

### Z-score chỉ fit trên train

Với kênh $c$, $N_{\mathrm{tr}}$ mốc train, scaler tính:

$$\mu_c=\frac1{N_{\mathrm{tr}}}\sum_{t\in\mathrm{train}}x_{t,c}$$

$$\sigma_c^2=\frac1{N_{\mathrm{tr}}}\sum_{t\in\mathrm{train}}(x_{t,c}-\mu_c)^2$$

$$z_{t,c}=\frac{x_{t,c}-\mu_c}{\sigma_c}$$

Đây là diễn giải StandardScaler trong code, không phải một công thức đánh số paper. Nếu train `[10,12,14]`, trung bình 12, phương sai $8/3$, độ lệch chuẩn khoảng 1.633. Giá trị test 16 được biến thành $(16-12)/1.633\approx2.449$, dùng **cùng** thống kê. Nếu đưa 16 vào tính trung bình trước, mô hình đã được biết một phần phân phối tương lai. Với kênh hằng, sklearn có xử lý scale để tránh chia 0; không tự áp công thức chia 0.

### MAE và MSE đang trung bình qua đâu

Với $N_w$ cửa sổ test, $T$ horizon, $C$ biến và lỗi $e_{n,h,c}=\widehat Y_{n,h,c}-Y_{n,h,c}$:

$$\operatorname{MAE}=\frac1{N_wTC}\sum_{n=1}^{N_w}\sum_{h=1}^{T}\sum_{c=1}^{C}|e_{n,h,c}|$$

$$\operatorname{MSE}=\frac1{N_wTC}\sum_{n=1}^{N_w}\sum_{h=1}^{T}\sum_{c=1}^{C}e_{n,h,c}^2$$

Code `np.mean` trên toàn mảng dự báo–nhãn tương ứng lấy trung bình các trục này trong cấu hình multivariate. Nếu `features=MS`, code chọn kênh mục tiêu cuối; không được mặc định mọi lệnh chạy chấm toàn $C$. Batch huấn luyện thay $N_w$ bằng $B$ và tối ưu MSE; test tổng hợp mọi cửa sổ được loader giữ lại. Một thời điểm thực có thể là nhãn của nhiều cửa sổ/horizon khác nhau, nên đây là lỗi theo **các tình huống phát dự báo**, không nhất thiết mỗi timestamp chỉ được chấm một lần.

Ví dụ tự tạo: hai bước, hai kênh, một cửa sổ, lỗi `[1,-1;2,-4]`. Có 4 ô. MAE $=(1+1+2+4)/4=2$; MSE $=(1+1+4+16)/4=5.5$. Nếu lỗi ban đầu `[1,1,1,1]`, MAE=MSE=1; thay lỗi cuối thành 5 thì MAE=2, MSE=7. Một lỗi lớn làm MSE đổi mạnh hơn. **MAE** có đơn vị của giá trị được chấm; **MSE** có đơn vị bình phương. Trên dữ liệu z-score, chúng là lỗi trên thang chuẩn hóa, không tự là độ C, kWh hay phần trăm. Không so trực tiếp 0.4 ở Traffic với 0.4 ở ILI như cùng mức khó.

### Những điều kiện so sánh cần giữ bên cạnh kết quả

Các horizon chính là 96/192/336/720, riêng ILI 24/36/48/60. Thiết lập thường được dẫn cho Bảng 2 là họ tuyến tính $L=336$, Transformer $L=96$, ILI có thiết lập riêng. **PDF AAAI không mô tả đầy đủ mặc định này ngay Bảng 2**; nguồn phụ lục/code phải được ghi riêng. Cùng horizon và cùng split chưa đồng nghĩa cùng lượng lịch sử hay cùng budget tuning. Thay $L$ có thể tăng thông tin cho Linear; Hình 4 cung cấp phép kiểm tra độ nhạy, nhưng không biến Bảng 2 thành đối chứng giữ cố định mọi yếu tố.

Theo chú thích Bảng 2, Linear/NLinear/DLinear, Pyraformer và Repeat có dấu sao là nhóm Zeng triển khai; FEDformer, Autoformer, Informer lấy kết quả từ công trình FEDformer. Không mô tả như cả tám đều được chạy lại trong một harness. Code local `exp_main.py` còn tính và in test loss mỗi epoch, trong khi early stopping chọn theo validation; dòng code đó không tự chứng minh tác giả đã dùng test để chọn, nhưng là điểm cần quản lý khi tái lập để người chạy không nhìn test rồi chỉnh mô hình.

> **🎤 LIÊN QUAN SLIDE 8 — Quy trình đánh giá và ý nghĩa của sai số**
>
> Cần hiểu sâu: thống kê chuẩn hóa chỉ từ train, lỗi nhiều trục, khác $L$ và nguồn kết quả. Nói: “Ta chia đúng thứ tự thời gian và dùng thống kê train để chuẩn hóa cả ba giai đoạn. MAE là độ lệch tuyệt đối trung bình, MSE bình phương nên nhạy với lỗi lớn. Tuy cùng dự báo trực tiếp, các mô hình có thể nhìn lượng lịch sử khác nhau.” Chỉ vạch phân chia ở Hình 3 rồi khoảng cách dọc dự báo–thực tế. Tránh nói cùng toàn bộ điều kiện, tránh gán horizon Hình 3 khi nguồn mâu thuẫn. Chuyển: “Với cách chấm này, bảng kết quả cho thấy gì?”

## 13. Bảng 2: thắng bao nhiêu, so với ai

Đơn vị đếm là **một bộ dữ liệu × một horizon**: $9\times4=36$, không phải 36 lần chạy độc lập. Tại mỗi hàng lấy MSE nhỏ nhất trong ba Linear và MSE nhỏ nhất trong bốn Transformer. Từ các ô in trong bảng có **35 hàng bên tuyến tính nhỏ hơn**, một hàng ngược lại: ILI horizon 24. Đây là phép đếm bổ sung từ bảng, không trích nguyên câu “35/36” của tác giả.

| Cấu hình | Linear | NLinear | DLinear | FEDformer | Autoformer | Informer | Pyraformer | Repeat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Traffic, T=96 | 0.410 | 0.410 | 0.410 | 0.587 | 0.613 | 0.719 | 2.085 | 2.723 |
| Exchange, T=720 | 0.964 | 1.033 | 0.643 | 1.195 | 1.447 | 2.478 | 1.943 | 0.823 |
| ILI, T=24 | 1.947 | 1.683 | 2.215 | 3.228 | 3.483 | 5.764 | 1.420 | 6.587 |

Các số là MSE test **được công bố**, không phải kết quả huấn luyện mới của bộ tài liệu. Bảng đầy đủ được chép theo ô trong evidence và có trong HTML. Bảng chính còn MAE, nên một “thắng” phải nói thước đo nào. ILI/Pyraformer có MAE 2.012 cùng MSE 1.420; cặp này đáng thận trọng vì trên cùng tập phần tử luôn có $\mathrm{MAE}^2\le\mathrm{MSE}$, trong khi $2.012^2>1.420$. Có khả năng lỗi bảng hoặc giao thức báo cáo; **chưa có dữ liệu dự báo gốc để sửa**, vì vậy phép đếm 35/36 vẫn được gọi là đếm các ô MSE **in trong bảng**, không xác nhận ô đó đúng thực nghiệm.

**Suy luận bổ sung về bất đẳng thức:** lấy $a_i=|e_i|$, trung bình bình phương trừ bình phương trung bình là phương sai của $a_i$, luôn không âm. Vì thế $\mathrm{MSE}-\mathrm{MAE}^2\ge0$ khi cả hai trung bình cùng các phần tử. Đây là kiểm tra nội tại, không đủ tìm ra số thay thế. Không âm thầm “sửa” MSE Pyraformer để làm tròn câu chuyện.

Một cặp khác cũng cần đối chiếu: **Pyraformer, Exchange T96: MSE0.376 và MAE1.105**, trong khi $1.105^2=1.221025>0.376$. Hai cặp bất nhất được nhìn trực tiếp trên trang bảng. Chưa có predictions hoặc đính chính xác định số đúng; chỉ ghi nghi vấn về tính nhất quán nếu cùng support/aggregation, không tự chẩn đoán nguyên nhân hay xóa ngoại lệ ILI.

### Phần trăm cải thiện phải có mẫu số

Gọi $E_{\mathrm{base}}$ là MSE mốc đối chứng, $E_{\mathrm{new}}$ là MSE mô hình đang xét. Phần trăm giảm lỗi:

$$I=100\frac{E_{\mathrm{base}}-E_{\mathrm{new}}}{E_{\mathrm{base}}}$$

Traffic 96: $(0.587-0.410)=0.177$; chia 0.587 rồi nhân 100 được **30.15%** so FEDformer. Exchange 720: $(1.195-0.643)/1.195\cdot100=46.19\%$. Đây là giảm **MSE**, không “độ chính xác tăng 46 điểm phần trăm”. Không chia cho số mô hình mới, vì sẽ trả lời câu hỏi khác.

ILI 24: tốt nhất tuyến tính NLinear 1.683 so FEDformer 3.228 giảm **47.86%**, làm tròn 48%, khớp cột IMP. Nhưng so Transformer tốt nhất in bảng, Pyraformer 1.420, tỷ lệ là $(1.420-1.683)/1.420\cdot100=\mathbf{-18.52\%}$: tức MSE cao hơn khoảng 18.52%. Vì thế không dùng IMP để chứng minh “thắng mọi Transformer mọi cấu hình”. Cột IMP và phép đếm best-of-family không phải cùng một quy tắc tự động ở mọi hàng.

Nhìn từng họ cũng quan trọng: Exchange 720, Repeat 0.823 đánh bại Linear 0.964 và NLinear 1.033, dù thua DLinear 0.643. ETTh2 720, Linear 0.698 và DLinear 0.605 thua FEDformer 0.463, còn NLinear 0.394 thắng. Kết luận phù hợp là **mô hình tốt nhất trong họ tuyến tính mạnh trên phần lớn các hàng công bố**, không phải mỗi thành viên luôn thắng. Chọn mô hình tốt nhất theo test hậu nghiệm là cách tóm tắt bảng, không phải một thuật toán triển khai được chọn bằng test; để dùng thật phải chọn bằng validation.

> **🎤 LIÊN QUAN SLIDE 9 — Kết quả so sánh các phương pháp trong bài báo**
>
> Cần hiểu: đơn vị 36, quy tắc min theo họ, mẫu số cải thiện và ngoại lệ ILI. Nói: “Ở 35 trên 36 hàng MSE công bố, mô hình tốt nhất trong ba Linear tốt hơn mô hình tốt nhất trong bốn Transformer. Traffic cho khoảng 30% giảm MSE so FEDformer. Nhưng ILI 24 là ngoại lệ theo số in, và trên tỷ giá Repeat cũng rất mạnh.” Chỉ ba cột cấu hình và ô Pyraformer 1.420. Nhấn đây là số liệu công bố có điểm nghi vấn, tránh ‘mọi Linear thắng’. Chuyển: “Điểm số đó còn đặt ra câu hỏi: mô hình có thực sự dùng được thêm lịch sử không?”

## 14. Hình 3 và Hình 4: đọc hình đúng câu hỏi

### Hình 3 là minh họa một chuỗi, không là toàn benchmark

![Hình 3 gốc: một ví dụ Electricity và các đường dự báo](assets/zeng-figure-3.png)

Đường đỏ sẫm là ground truth, các màu khác là dự báo; vạch đứt phân cách lịch sử và đoạn dự báo. Trục dọc là giá trị trên thang chuẩn hóa; so khoảng cách dọc tại cùng vị trí thời gian. Ví dụ này cho thấy DLinear bám mức nền/biên độ tốt hơn các đường Transformer được vẽ trong trường hợp chọn. Nó không chứng minh mọi kênh/cửa sổ đều thế. Bảng 2 mới là phép tổng hợp nhiều tình huống. [PDF tr. 5]

Nguồn tự mâu thuẫn: chú thích Hình 3 ghi $L=96,T=192$; đoạn qualitative results ghi output horizon 336. Không tự chọn một số làm chân lý. Khi nói trước lớp có thể dùng “sau vạch là vùng dự báo trong ví dụ Electricity” và tránh nêu $T$ của hình. Lời văn còn nhắc “three selected time series datasets” nhưng hình trong PDF chỉ một panel Electricity; không tự vẽ thêm hai panel rồi gọi hình gốc.

### Hình 4 thay đổi lịch sử, giữ tương lai cố định

![Hình 4 gốc: MSE theo look-back trên Electricity với T cố định 720](assets/zeng-figure-4.png)

Trục ngang là **L**: 24,48,72,96,120,144,168,192,336,504,672,720 giờ quá khứ. Trục dọc là MSE; thấp hơn tốt hơn. Mọi điểm đều có **T=720 giờ** = 30 ngày tương lai. Thay L=24 thành 720 nghĩa cung cấp một ngày thành 30 ngày lịch sử, không đổi bài toán thành dự báo xa hơn. [PDF tr. 5–6, Hình 4]

Ba đường Linear, NLinear, DLinear dùng dấu thoi và giảm nhìn chung khi tăng lịch sử; có đoạn gần phẳng nên không biến quan sát thành quy luật giảm nghiêm ngặt ở từng mốc. Informer có tam giác xanh đậm, đường cuối cao hơn đầu. Autoformer dao động, FEDformer gần ổn định qua nhiều mốc; không nói cả bốn Transformer đều tăng đơn điệu. Đường vanilla Transformer cũng có trong hình dù không là cột Bảng 2. Không ghép tám đường hình thành tám phương pháp Bảng 2 vì thành phần khác.

Các mốc L ở trục ngang có khoảng cách số học không đều nhưng vị trí nhãn gần như cách đều; đừng suy hệ số góc vật lý từ độ nghiêng pixel. Không có bảng số gốc kèm hình trong PDF, nên chỉ đọc xu hướng và điểm x theo nhãn, không dựng CSV MSE từ đoán các điểm ảnh. Điều được kiểm tra là khả năng tận dụng thêm lịch sử trong **Electricity, T720, các cấu hình khảo sát**. Đường lỗi giảm có thể phù hợp với học chu kỳ/trend; không chứng minh mô hình đã tìm ra quy luật nhân quả.

> **🎤 LIÊN QUAN SLIDE 10 — Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn?**
>
> Cần hiểu: L và T là hai trục khái niệm độc lập. Nói: “Ở đây luôn dự báo 30 ngày tới. Chỉ lượng lịch sử tăng từ một ngày đến 30 ngày. Ba đường dấu thoi giảm nhìn chung, còn Informer ở phía trên không hưởng lợi tương tự trong cấu hình này.” Chỉ chú thích T720, rồi trục ngang, trục dọc, ba dấu thoi và tam giác Informer. Nhấn phạm vi một bộ dữ liệu; tránh đọc số y chính xác từ mắt. Chuyển: “Các phép thử tiếp theo giúp hiểu điều gì trong kiến trúc đang ảnh hưởng kết quả.”

## 15. Bảng 3–7: các phép chẩn đoán và điều chúng không chứng minh

### Bảng 3 — lịch sử gần và xa

Giữ tương lai cần dự báo 720 bước; lấy một đoạn L96 ngay trước tương lai là Close, hoặc 96 bước ngay trước đoạn đó là Far. Cùng độ dài, khác vị trí lịch sử. Electricity/FEDformer: 0.251 → 0.265; Autoformer: 0.255 → 0.287. Traffic/FEDformer: 0.631 → 0.645; Autoformer: 0.677 → 0.675. [PDF tr. 5–6]

Khoảng cách lỗi gần–xa nhỏ cho các mô hình/dữ liệu đang xét phù hợp giả thuyết mô hình dùng đặc tính tương đối ổn định, như chu kỳ, hơn động lực rất gần thời điểm phát. Nhưng Traffic/Autoformer còn cải thiện rất nhẹ; không nói mọi mô hình đều xấu đi. Hai đoạn liền nhau có thể có mẫu giống nhau, và đây không phải mọi khoảng cách quá khứ. Phép thử không chứng minh dữ liệu mới nhất vô dụng hay L96 luôn đủ.

### Bảng 4 — rút gọn Informer

Tác giả thay attention bằng linear (`Att.-Linear`), rồi bỏ các khối phụ giữ `Embed + Linear`, cuối cùng còn `Linear`. Exchange T96: **0.847 → 1.003 → 0.173 → 0.084**. Bước đầu **xấu hơn**, nên câu “càng bỏ khối thì từng bước đều tốt hơn” sai ngay hàng này. ETTh1 T96: **0.865 → 0.613 → 0.454 → 0.400**. [PDF tr. 6]

So điểm cuối và đầu cho thấy kiến trúc đơn giản cạnh tranh mạnh trong phép thử này. Nhiều khối bị đổi cùng lúc làm thay đổi dung lượng, đường tối ưu, embedding; không cô lập attention như một nguyên nhân duy nhất. Cũng không trộn Linear 0.084 của Bảng 4 với 0.082 của Bảng 2 thành một lần chạy; chúng thuộc các phép thử khác nhau.

### Bảng 5 — phá thứ tự thời gian

`Shuf.` hoán vị toàn cửa sổ, `Half-Ex.` đổi hai nửa; thao tác trên đầu vào thô trước embedding. Chú thích nói chạy năm lần. Exchange T96: Linear **0.080 → 0.133** khi shuffle, tăng $(0.133-0.080)/0.080\cdot100=66.25\%$; FEDformer **0.161 → 0.160**, Autoformer **0.152 → 0.158**, Informer **0.952 → 1.004**. Tức “Transformer không đổi” là mô tả tương đối, không phải mọi ô hoàn toàn bằng nhau. [PDF tr. 6–7]

Trên ETTh1, shuffle làm FEDformer và Autoformer xấu đi nhiều: trung bình tăng in bảng lần lượt **73.28%**, **56.91%**; Linear **81.06%**. Điều này rất quan trọng: cơ chế có temporal bias vẫn phản ứng với việc phá thứ tự trên chuỗi có mẫu rõ. Không bỏ bằng chứng ETTh1 chỉ vì nó làm câu chuyện “Transformer không học thứ tự” kém đơn giản.

Hàng Average Drop phải đọc theo trung bình các horizon/thiết lập chứ không lấy 27.26% của Linear Exchange làm mức tăng ở T96; riêng T96 là 66.25%. Một số average/sign của Informer không khớp phép tính đơn giản từ các ô làm tròn; giữ số in như nguồn và không dùng chúng làm lời thoại định lượng đã xác nhận. Phép shuffle thay nhiều tính chất đầu vào, có thể tạo input ngoài phân phối; nó đo độ nhạy, không trực tiếp đo lượng “thông tin thứ tự” theo đơn vị bit, cũng không chứng minh cấu trúc nào thật sự hiểu thời gian.

### Bảng 6 — bỏ positional và timestamp embedding

Traffic, L96, horizon 96/192/336/720. Tại T96, Informer đầy đủ **0.719**; bỏ positional **1.035**; bỏ temporal **0.754**; bỏ cả hai **1.038**. Có ích rõ trong cấu hình này. [PDF tr. 7]

FEDformer T96: `All` **0.597**, bỏ positional **0.587**; Autoformer **0.629 → 0.613**. Hai kiến trúc có cơ chế thời gian khác nên không bắt buộc cần cùng mã vị trí cố định. Bỏ temporal ở Autoformer có thể làm lỗi tăng hơn, ví dụ T720 từ **0.638** lên **0.769**, bỏ cả hai **1.300**. Phân biệt thứ tự cục bộ với lịch toàn cục giúp hiểu vì sao bỏ một loại không tương đương bỏ tất cả thời gian.

Điểm `All` FEDformer/Autoformer không đồng nhất cột Bảng 2; bảng chính khớp cấu hình không positional của chúng ở nhiều hàng. Không kể một con số từ bảng này như baseline gốc của bảng kia. Thí nghiệm ablation hỗ trợ giá trị một thành phần **trong kiến trúc và giao thức này**, không cho phép so “0.597 vs 0.587” rồi tuyên bố positional embedding luôn có hại.

### Bảng 7 — cắt ngắn train

Traffic, train gốc khoảng $17\,544\cdot0.7$ giờ so train Short **8.760 giờ**, tròn một năm. FEDformer ở T96: **0.587 → 0.568**; T192 **0.604 → 0.584**; T336 **0.621 → 0.601**; T720 **0.626 → 0.608**. Autoformer T96 **0.613 → 0.594**, nhưng T192 **0.616 → 0.621** xấu hơn. [PDF tr. 6–7]

Kết quả bác bỏ lời giải thích đơn giản rằng chỉ cần nhiều hơn dữ liệu hiện có sẽ tự giải quyết vấn đề, trong phép thử này. Nó không chứng minh càng ít dữ liệu càng tốt, hay scale lớn không giúp mô hình mới. Cắt thời gian đồng thời đổi độ tròn chu kỳ năm, độ gần giai đoạn kiểm thử và phân phối mẫu; tác giả nêu khả năng dữ liệu tròn năm có đặc tính rõ hơn. Đây là **diễn giải**, chưa có đối chứng đủ cô lập lượng dữ liệu khỏi các yếu tố đó.

## 16. Bảng 8: độ phức tạp và chi phí thực tế

Điều kiện: Electricity **L96, T720**, NVIDIA Titan Xp; inference time trung bình **5 lần chạy**. MAC là multiply–accumulate, không mặc định bằng một FLOP theo mọi quy ước. Memory là con số đo trong harness này, không phải cấu hình GPU tối thiểu. [PDF tr. 7]

| Mô hình | Tham số | MACs | Thời gian | Bộ nhớ |
|---|---:|---:|---:|---:|
| DLinear | 139.7K | 0.04G | 0.4 ms | 687 MiB |
| Transformer với decoder DMS | 13.61M | 4.03G | 26.8 ms | 6091 MiB |
| Informer | 14.39M | 3.93G | 49.3 ms | 3869 MiB |
| Autoformer | 14.91M | 4.41G | 164.1 ms | 7607 MiB |
| Pyraformer | 241.4M | 0.80G | 3.4 ms | 7017 MiB |
| FEDformer | 20.68M | 4.41G | 40.5 ms | 4143 MiB |

DLinear nhẹ hơn rõ trong cấu hình đo. FEDformer/DLinear có tỷ lệ thời gian $40.5/0.4=101.25$, nhưng do thời gian làm tròn và phụ thuộc phần cứng, nên khi nói chỉ cần “0.4 ms so với 40.5 ms trong phép đo này”. Pyraformer có tham số rất lớn mà inference 3.4 ms, nhanh hơn nhiều mô hình ít tham số hơn; đây là ví dụ không thể suy tốc độ từ số tham số đơn thuần.

Big-O nói tốc độ tăng khi kích thước tăng với những yếu tố khác giữ cố định. Thời gian GPU còn phụ thuộc song song hóa, kernel, truyền dữ liệu, batch và triển khai. Các kiến trúc giảm attention lý thuyết có thể thêm khối khiến chi phí thực tế vẫn lớn ở L đang xét. Không suy từ Bảng 8 rằng độ phức tạp tiệm cận là vô ích; cũng không đổi số inference này thành tốc độ huấn luyện, độ trễ CPU hay điện năng tiêu thụ.

## 17. Đánh giá khoa học: dữ liệu hỗ trợ kết luận đến đâu

**Câu hỏi cố định:** trên chín benchmark và các horizon/giao thức công bố, họ tuyến tính DMS có phải đối chứng cạnh tranh và một số cơ chế Transformer đang xét có dùng tốt lịch sử/thứ tự không? Đơn vị báo cáo là cấu hình dataset–horizon và các dự báo cửa sổ có phụ thuộc; đây là nghiên cứu benchmark dự báo, không là thử nghiệm can thiệp nhân quả. Vì vậy không áp máy móc RoB 2/GRADE cho thử nghiệm lâm sàng và không cộng điểm checklist thành “chất lượng 9/10”.

**Điểm mạnh có nguồn:** đối chứng đơn giản cùng DMS làm lộ yếu tố chiến lược trước đây có thể bị lẫn với kiến trúc [tr.1–3]; dữ liệu nhiều miền, có persistence baseline [Bảng1–2]; nhiều phép chẩn đoán, có kết quả khác nhau giữa Exchange/ETTh1 [Bảng3–7]; đo chi phí thực tế thay vì chỉ Big-O [Bảng8]; tác giả thừa nhận dung lượng Linear hạn chế [Conclusion/Future work tr.7].

| Quan sát nguồn | Hệ quả khi giải thích | Giới hạn và hướng kiểm tra |
|---|---|---|
| Bảng2 lấy ba cột từ FEDformer, không chạy lại tất cả | Đây là tổng hợp kết quả công bố; không đồng nhất harness | Muốn cô lập kiến trúc cần cùng dữ liệu/split/tiền xử lý/budget và ghi commit |
| Look-back mặc định khác giữa các họ | Lợi thế có thể gồm lượng lịch sử | Báo cả thử L cố định và thử L được tuning bằng validation |
| Chọn min mỗi họ trên test để đếm | Thống kê mô tả benchmark, không chiến lược chọn mô hình triển khai | Chọn model/hyperparameter trên validation, giữ test cho báo cáo cuối |
| Không có khoảng tin cậy đa seed cho mọi ô Bảng2 trong PDF | Chưa định lượng chắc chắn độ chênh nhỏ như 0.374 vs 0.376 | Chạy nhiều seed/harness và báo độ phân tán, không gọi chênh nhỏ “có ý nghĩa thống kê” |
| Các cửa sổ chồng lấn và dataset có tương quan | 36 cấu hình không là 36 mẫu độc lập | Khi suy luận thống kê phải xử lý phụ thuộc và không đếm bừa pseudo-replication |
| Shuffle thay đầu vào, rút gọn thay nhiều khối | Thí nghiệm chẩn đoán không nhận diện duy nhất nguyên nhân | Thiết kế đối chứng chỉ đổi một yếu tố, giữ budget và kiểm input shift |
| Bảng1, Hình3 và một số ô/average có vấn đề | Cần giữ dấu vết bất nhất, không làm sạch bằng đoán | Đối chiếu artifacts/predictions gốc; thiếu thì diễn đạt theo “số in” |

Các hướng kiểm tra ở cột cuối là **đề xuất của người đọc**, không phải thí nghiệm đã chạy hoặc tác giả đã làm. “Không thấy khoảng tin cậy trong PDF tr.4–7” là nhận xét về báo cáo được đọc, không chứng minh tác giả chưa từng đo độ biến thiên. Tương tự, giả thuyết overfit nhiễu phù hợp một số kết quả nhưng các phép thử cũng chịu tác động preprocessing, tuning và inductive bias. Nói đúng mức là công trình đặt ra thách thức mạnh cho những baseline lúc đó và nhấn việc so sánh đơn giản, nghiêm túc.

**Phạm vi kết luận:** nghiên cứu không kiểm mọi Transformer xuất hiện sau AAAI2023, mọi dữ liệu, tác vụ bất thường, xác suất dự báo, biến ngoại sinh hay tương tác chéo phức tạp. Future work đề cập thiết kế, xử lý dữ liệu và benchmark mới; lời kêu gọi xét anomaly detection là hướng nghiên cứu, không phải kết quả anomaly detection đã chứng minh. Câu kết an toàn: “Với các benchmark và cấu hình khảo sát, mô hình tuyến tính DMS là đối chứng rất mạnh; hiệu quả của Transformer cần được kiểm chứng thay vì suy từ thành công ở NLP.”

## 18. Đọc cả mạch slide và giữ ranh giới đóng góp

Slide 1–10 giới thiệu công trình gốc; các hình ETTh2 do dự án dựng chỉ minh họa dữ liệu/cửa sổ. Slide 11 trở đi chuyển sang cải tiến của nhóm: sửa nhánh phần dư DLinear, gập theo chu kỳ 24 giờ, bổ sung ngữ cảnh/lượng hiệu chỉnh theo thiết kế nhóm và đánh giá riêng. Không nói Zeng đề xuất các mảnh cải tiến đó. Con số tham số 32.352 ở một nhánh L336→T96 có thể suy ra từ code gốc, nhưng hiệu quả phương án giảm tham số phải căn cứ log của nhóm, không mượn Bảng2 làm bằng chứng.

Các số demo ETTh2/Hà Nội/ablation/latency trong phần sau thuộc giao thức dự án. Bộ tài liệu này đọc để hiểu mạch và chuẩn bị đoạn nối, **không xác nhận đã chạy lại các log ấy**. Khi hết slide10 có thể nói: “Từ đối chứng mạnh và cấu trúc hai nhánh này, nhóm đặt câu hỏi liệu giảm chi phí của nhánh phần dư có giữ được chất lượng hay không. Phần sau là thiết kế và kết quả của nhóm.”

Không dùng hình dự báo tốt được chọn từ dự án để kết luận toàn test. Một demo minh họa cách mô hình hành xử, còn thống kê tổng hợp cần các cửa sổ/horizon và quy tắc chọn nhất quán. Tên “cải tiến” là mục tiêu thiết kế; nếu kết quả kém ở một bộ hoặc horizon, phải giữ ngoại lệ bên cạnh lợi ích tham số.

## 19. Tự kiểm tra có đáp án giải thích

<details><summary>1. Vì sao 17.420 mốc không phải 17.420 mẫu học?</summary>

Một mẫu cần đủ cả L lịch sử và T nhãn; với stride1 trên đoạn N mốc độc lập biên, có N−L−T+1 cửa sổ. Còn phải chia train/validation/test. Chúng chồng lấn nên số cửa sổ cũng không bằng số đơn vị độc lập.

</details>

<details><summary>2. ETTh2: L336, T96, C7, batch16 có shape nào?</summary>

Một mẫu `[336,7] → [96,7]`, batch `[16,336,7] → [16,96,7]`. Đổi trục trước lớp thành `[16,7,336]`, lớp chiếu tạo `[16,7,96]`, trả về `[16,96,7]`. 336 giờ là 14 ngày; 96 giờ là bốn ngày.

</details>

<details><summary>3. Chung W giữa nhiệt độ và độ ẩm có đưa độ ẩm vào dự báo nhiệt độ không?</summary>

Không trong cấu hình này. Mỗi kênh đi qua cùng hàm theo thời gian riêng rẽ; các kênh cùng đóng góp gradient lúc học. Sharing là dùng chung tham số, mixing là dùng đầu vào kênh khác: hai khái niệm khác nhau.

</details>

<details><summary>4. Tính NLinear cho [12,14,18] với W,b ví dụ</summary>

Mốc 18, sau trừ `[-6,-4,0]`. Lớp cho `[-1,2]`, cộng 18 thành `[17,20]`. Đúng bằng dự báo cho `[2,4,8]` cộng10. Đây là đẳng thức dịch mức, không là bằng chứng thắng trên dữ liệu thực.

</details>

<details><summary>5. DLinear K3 tại mốc đầu của [2,4,8] lấy trung bình gì?</summary>

Lặp biên nên lấy `[2,2,4]`, trung bình8/3, residual2−8/3=−2/3. Không lấy `[0,2,4]`; kernel3 chỉ là minh họa. Code dùng25, lặp12 giá trị ở mỗi đầu.

</details>

<details><summary>6. Nếu hai nhánh DLinear dùng cùng W, tổng dự báo có gì đặc biệt?</summary>

Hai thành phần cộng lại bằng đầu vào; Wm+Wr=W(m+r)=Wx khi cùng W. Tổng bias vẫn phải tính. Điều này giải thích tính affine, không đảm bảo việc tối ưu hai nhánh và một nhánh sẽ tìm cùng nghiệm.

</details>

<details><summary>7. Lỗi [1,1,1,5] cho MAE và MSE nào?</summary>

MAE=8/4=2; MSE=(1+1+1+25)/4=7. Bình phương khiến lỗi5 đóng góp25 vào tổng; số7 không có nghĩa7% và không tự có đơn vị độ C trên dữ liệu chuẩn hóa.

</details>

<details><summary>8. Hình4 tại x=720 có đang tăng horizon lên720 không?</summary>

Không. T đã bằng720 ở mọi điểm. x=720 là lịch sử720 giờ, còn đoạn tương lai vẫn720 giờ. Đổi look-back và đổi horizon trả lời hai câu hỏi khác nhau.

</details>

<details><summary>9. Vì sao IMP48% ở ILI24 không chứng minh thắng mọi Transformer?</summary>

NLinear1.683 so FEDformer3.228 giảm47.86%; nhưng Pyraformer có MSE1.420 in bảng. So mốc đó là MSE cao hơn18.52%. Ô Pyraformer còn bất nhất MSE/MAE, nên giữ đây là đọc số công bố với cảnh báo, không sửa bằng đoán.

</details>

<details><summary>10. Bỏ attention trong Bảng4 có luôn cải thiện ngay không?</summary>

Không: Exchange96 từ Informer0.847 sang Att.-Linear1.003 xấu hơn. Các bước sau0.173 và0.084 tốt hơn. Phải giữ bước âm tính này, không chỉ chọn đầu–cuối rồi nói mọi bước đều giảm.

</details>

<details><summary>11. Tập test có thể dùng lịch sử từ trước biên test không?</summary>

Có, nếu lịch sử đã quan sát tại thời điểm dự báo, nhãn nằm đúng test và scaler không fit bằng test. Điều sai là dùng quan sát tương lai làm đầu vào hoặc lấy test để chỉnh chọn mô hình.

</details>

<details><summary>12. Một câu kết luận nào phù hợp nhất?</summary>

“Tuyến tính DMS là baseline mạnh trên các benchmark/cấu hình khảo sát; cần kiểm tra kỹ lợi ích thực của kiến trúc phức tạp.” Không nói “attention không học được thời gian”, “mọi Transformer đều thua” hoặc “đã tái lập” khi chỉ đối chiếu báo cáo.

</details>

## 20. Thuật ngữ Việt–Anh dùng khi luyện nói

| Thuật ngữ | Hiểu trong bài này |
|---|---|
| Chuỗi thời gian — time series | Quan sát có thứ tự thời gian, không chỉ một tập số |
| Biến/kênh — variate/channel | Một đại lượng được đo qua các mốc |
| Dự báo đa biến — multivariate forecasting | Đầu vào/mục tiêu nhiều biến; không mặc định trộn biến |
| Cửa sổ nhìn lại — look-back window | L mốc đã biết dùng cho một lần dự báo |
| Tầm dự báo — forecast horizon | T mốc tương lai cần dự báo |
| Cửa sổ trượt — sliding window | Dời điểm bắt đầu để tạo các cặp lịch sử–nhãn |
| Nhãn — target/ground truth | Quan sát thực trong đoạn tương lai tương ứng |
| Hồi quy — regression | Học dự báo số thực từ ví dụ vào–ra |
| Dự báo đệ quy — recursive/IMS | Lặp mô hình một bước, dùng dự báo vào bước tiếp |
| Dự báo trực tiếp nhiều bước — DMS | Tối ưu và xuất đoạn tương lai trực tiếp trong bài |
| Tập chọn mô hình — validation set | Giai đoạn sau train dùng chọn checkpoint/cấu hình |
| Rò rỉ dữ liệu — data leakage | Dùng thông tin không sẵn có lúc dự báo hoặc để test tham gia chọn |
| Chuẩn hóa — normalization | Phải nói rõ z-score train hay trừ mốc cuối NLinear |
| Dịch chuyển phân phối — distribution shift | Thống kê/quan hệ dữ liệu khi dùng khác khi học |
| Xu hướng — trend | Thành phần chậm theo cách tách đang dùng |
| Tính mùa vụ — seasonality | Mẫu lặp với chu kỳ; không đồng nhất mọi residual |
| Phần dư — residual/remainder | Chuỗi gốc trừ đường làm mượt |
| Trung bình trượt — moving average | Trung bình các mốc trong cửa sổ lọc |
| Đệm biên — boundary padding | Bổ sung giá trị để giữ độ dài; code lặp số đầu/cuối |
| Lớp tuyến tính — linear layer | Phép chiếu học trọng số; code có thêm bias |
| Trọng số — weight | Hệ số học cho từng cặp vị trí lịch sử–horizon |
| Hệ số chệch — bias | Số cộng học riêng cho từng horizon |
| Độc lập kênh — channel independence | Dự báo mỗi kênh chỉ lấy lịch sử kênh đó |
| Chia sẻ trọng số — weight sharing | Nhiều kênh dùng cùng tham số |
| Tự chú ý — self-attention | Tổng hợp token bằng mức phù hợp Q–K và giá trị V |
| Mã hóa vị trí — positional encoding | Thông tin vị trí trong cửa sổ |
| Mã hóa thời gian — temporal encoding | Thông tin lịch/timestamp |
| Tự tương quan — auto-correlation | Quan hệ chuỗi với bản dịch theo độ trễ |
| Miền tần số — frequency domain | Biểu diễn dao động qua các tần số |
| Đối chứng — baseline | Mốc so để biết phần phức tạp thêm có ích không |
| Bóc tách — ablation | Đổi/bỏ thành phần để kiểm tra đóng góp trong một thiết lập |
| Quá khớp — overfitting | Học chi tiết train không chuyển tốt sang giai đoạn đánh giá |
| Suy luận — inference | Tạo dự báo bằng tham số đã học |
| Tái lập — reproduction | Thực sự chạy lại giao thức, khác chỉ kiểm bảng số |

## 21. Nguồn và quy tắc đối chiếu

Nguồn chính: [Zeng và cộng sự, AAAI2023](https://doi.org/10.1609/aaai.v37i9.26317), PDF dự án 8 trang. Nguồn triển khai: `LTSF-Linear/models/{Linear,NLinear,DLinear}.py`, `data_provider/data_loader.py`, `utils/metrics.py`, `exp/exp_main.py` trong bản checkout đã đọc. Nguồn trình bày: `presentation/noi-dung-slide.md` và hình cục bộ; phân tích trung gian: `docs/analysis/01-method-analysis.md`, `02-experiment-analysis.md`. Phân tích trung gian là chỉ dẫn để tìm nguồn, không thay paper/code khi chúng khác nhau.

Các tài liệu nền được tuyển chọn theo đúng khái niệm cần giải thích: attention nguyên bản; ProbSparse; auto-correlation/phân rã; Fourier/FEDformer; pyramidal attention/Pyraformer. Metadata, link chính thức, phạm vi đã đọc và mức hỗ trợ từng khái niệm được giữ trong bibliography và nhật ký nguồn. Đây là **tổng quan nền có phạm vi nhỏ**, không là systematic review, không có tuyên bố bao phủ toàn bộ lĩnh vực hay cập nhật SOTA2026.

Bảng bao phủ, evidence card, văn bản đánh dấu trang, bảng số chép từ PDF, kết quả checker và nhật ký kiểm tra giao diện nằm trong `evidence/`. Checker tìm đúng quote/số trên trang không tự chứng minh câu diễn giải đúng; tình trạng phản biện riêng được ghi trong kết quả, không gọi author/AI tự kiểm là nghiên cứu độc lập về khả năng học của sinh viên.

Các giới hạn phải giữ khi chia sẻ: không có phụ lục trong PDF chính; mọi đối chiếu arXiv phải có phiên bản; bất nhất ETTm/Hình3/ô số được giữ công khai; không huấn luyện lại benchmark trong nhiệm vụ; không suy luận toàn bộ Transformer hiện đại từ kết quả2023. Những điều này là phạm vi của bằng chứng, không phải lý do bỏ qua kết quả baseline mạnh mà bài đã chỉ ra.

## 22. Phần mở rộng đã đọc từ arXiv v3 — phụ lục A–D

**Nhãn phiên bản bắt buộc:** toàn chương này theo **arXiv:2205.13504v3, ngày17/08/2022**, 15 trang, LaTeX `main.tex` → `section/supp.tex`, không thuộc PDF AAAI8trang. Đã truy được source thật, không chỉ abstract. Bản ghi cùng tên và bốn tác giả nhưng bảng/hình khác: Bảng2v3 có thêm LogTrans; Hình3v3 có ba panel thay vì chỉElectricity. Vì thế mọi phép đếm35/36 ở chương13 và slide9 vẫn dùng bản AAAI. Phụ lục nằm phần sau bản v3, hình nổi ở các trang12–13; số trang vật lý không đồng nhất số trang của bản AAAI.

### A — Những phương pháp không phải Transformer

ARIMA dùng quan hệ giữa giá trị/sai số trễ cùng sai phân để xử lý chuỗi; exponential smoothing cập nhật mức/trend theo trung bình có trọng số ưu tiên dữ liệu gần; structural models mô tả các thành phần trạng thái. Phụ lục nêu chúng thường cần giả định/chuyên môn miền để xây dựng. GBRT học nhiều cây hồi quy nhưng người làm cần thiết kế biến đầu vào như lag, trung bình, lịch. RNN nén lịch sử qua trạng thái cập nhật theo thời gian; CNN dùng bộ lọc cục bộ chung để nhận mẫu. Đây là bối cảnh, không phải bảng benchmark kiểm đủ từng loại.

Điều cần giữ khi giải thích là **kiến trúc khác chiến lược đầu ra**: một RNN có thể xuất cả vector horizon bằng một head; do đó câu trong phụ lục quy RNN-based methods về IMS là mô tả các đối chứng tác giả đang nói đến, không định nghĩa mọi RNN. Tương tự một CNN có thể recursive hoặc direct tùy decoder. Bài học chung là muốn kết luận về kiến trúc phải kiểm soát chiến lược dự báo.

### B.1 — Mô tả dữ liệu và B.2 — nguồn triển khai

ETT ghi tải và nhiệt độ dầu từ hai máy biến áp, hai mức lấy mẫu; Electricity ghi321 khách hàng; Traffic là occupancy cảm biến đường cao tốc San Francisco; Weather ghi21 đại lượng ở Đức mỗi10phút; Exchange ghi tỷ giá8quốc gia; ILI giám sát theo tuần ở Mỹ. Những mô tả này giúp gắn tên bộ với đại lượng thật. Kích thước Bảng1 là benchmark được dùng, không chứng minh dữ liệu raw tải từ website ngày nay có đúng cùng số hàng.

B.1 ghi rõ ETTm **15-minute-level**, khớp loader; nhưng Bảng1v3 và C.2 lại ghi5phút. Không phải mọi chỗ của v3 đều đã sửa lỗi. B.2 xác định kernel DLinear25, nguồn triển khai Transformer từ Autoformer/FEDformer/Pyraformer và mặc định **L336 cho Linear, L96 cho Transformer**. Lý do tác giả đưa ra là Linear thiếu khớp khi lịch sử ngắn còn các Transformer khảo sát dễ overfit với lịch sử dài. Đây là lập luận chọn cấu hình mạnh theo họ, không phải mọi yếu tố được giữ nguyên.

B.2 đếm TL và2TL tham số, bỏ bias. Chương9 đã cộng bias theo code để có139.680 ở L96,T720, phù hợp139.7K. Đường cong hiệu quả và công thức số tham số chỉ khớp khi cùng L,T,sharing và cách tính bias; không lấy số của slide nhóm L336,T96 so với Bảng8L96,T720 rồi quy chênh lệch cho cải tiến.

### C.1 — Dự báo đơn biến, Bảng9

Đơn biến khác thí nghiệm chính ở chỗ đầu vào/mục tiêu là một kênh ETT. Bảng9 so bốn bộ ETT và bốn horizon với Linear/NLinear/DLinear, FEDformer-f/FEDformer-w, Autoformer, Informer, LogTrans. NLinear đặc biệt mạnh ở nhiều hàng ETTh1/ETTh2, phù hợp động cơ sửa mức nền; nhưng cần đọc ô, không tin màu đậm thay số.

| Ví dụ từ Bảng9v3 | MSE NLinear | Mốc Transformer đáng chú ý | Cách đọc |
|---|---:|---|---|
| ETTh1, T96 | 0.053 | Autoformer0.071 | NLinear tốt hơn mốc này |
| ETTh2, T96 | 0.129 | FEDformer-f0.128 | NLinear hơi cao hơn, dù được in đậm |
| ETTh2, T720 | 0.225 | LogTrans0.218 | Không thắng mọi đối chứng |
| ETTm2, T96 | 0.063 | FEDformer-w0.063 | Hòa theo số làm tròn |
| ETTm2, T720 | 0.170 | LogTrans0.160 | Đối chứng thấp hơn |

![Nguồn bổ sung v3: Bảng9 đơn biến và Hình5 phân phối train/test](assets/arxiv-v3-table9-figure5.png)

Trong ảnh, đọc **Bảng9 theo từng hàng**, luôn giữ tên metric và horizon; phần dưới là histogram ở các kênh chọn. Tiêu đề metric của TeX có nhãn không nhất quán tại vài vị trí nên phải đối chiếu cặp số với PDF, không sao chép lỗi tiêu đề. Các ngoại lệ trên giới hạn câu “consistently outperform” theo hướng thắng nhiều trường hợp, không thắng nghiêm ngặt mọi ô. Không nhập kết quả đơn biến này vào đếm36hàng đa biến của bản AAAI.

### C.2 — Hình6, nhiều lịch sử trên nhiều bộ

![Nguồn bổ sung v3: Hình6, MSE theo L cho từng dataset và horizon](assets/arxiv-v3-figure6.png)

Mỗi panel là **một dataset và một horizon cố định**; các đường đổi khi L thay. So trong panel để hỏi lịch sử dài có giúp; so hai panel cùng bộ để xem tác dụng phụ thuộc tầm dự báo. Hình mở rộng ETTh1/ETTh2/ETTm1/ETTm2/Traffic/Weather/Exchange/ILI, còn Electricity đã minh họa ở Hình4. Nhìn chung nhiều chuỗi tuyến tính hưởng lợi lịch sử dài, nhưng tác giả chỉ rõ **Exchange-Rate không cải thiện như vậy**, gán khả năng cho tỷ lệ tín hiệu/nhiễu thấp. Không bỏ phản ví dụ tỷ giá để kết luận tăng L luôn tốt cho Linear.

Cách tự đọc một panel: tìm tên dataset và T trên caption panel; tìm L trên trục ngang; xác định MSE thấp hơn; theo cùng một ký hiệu qua các L; sau đó mới so đường. Không đoán tọa độ y chính xác từ đường vẽ. Tác dụng của T thay đổi số nhãn và độ khó, khác thay L tăng thông tin lịch sử. C.2 có lỗi quy đổi ETTm dựa5phút và danh sách ILI7giá trịL nhưng8giá trịnăm; văn nói horizon26/208 trong khi panel ghi24/60. Tài liệu này dùng nhãn panel khi nói về hình, không coi các quy đổi sai là thiết lập đã xác nhận.

### D.1 — Histogram và động cơ NLinear

Hình5 ở ảnh Bảng9/Hình5 vẽ phân bố số điểm train/test tại các giá trị đã chuẩn hóa cho kênh chọn của ETTh1,ETTh2,Electricity,ILI. Trục ngang là giá trị, trục dọc đếm điểm theo bin; hai màu là hai giai đoạn. Nếu train z-score có mức quanh0, test có thể dịch sang vùng khác vì scaler train không ép trung bình test về0. ETTh1/ETTh2/ILI có dịch chuyển trong ví dụ; Electricity ít rõ hơn. Đọc histogram hỏi “mức test có rời train không?”, không đọc như đường giá trị theo thời gian.

Trừ số cuối giúp mô hình dự báo quanh mức đang thấy trong cửa sổ, rồi cộng mức đó trở lại. So NLinear với Linear và histogram làm động cơ thiết kế hợp lý; histogram một kênh không chứng minh quan hệ nhân quả rằng toàn bộ chênh MSE do mean shift. Dịch mức là điều chương7 chứng minh đại số được; giảm lỗi mọi dạng shift thì không.

### D.2 — Đường truyền, hiệu quả và giới hạn diễn giải

Một phần tử lịch sử nối trực tiếp tới một phần tử tương lai qua một lớp: **maximum signal traversing path O(1)** đếm số tầng/đường nối, không nói chỉ tốn một phép tính cho mọi chiều. Mỗi dự báo vẫn cộng L tích, cả tensor cần cỡBCTL. Các đặc tính ít tham số, inference nhanh được đối chiếu Bảng8; “easy to use” nên hiểu ít khối/siêu tham số kiến trúc hơn, không có nghĩa bỏ validation hoặc không chọn L,learning rate,kernel.

Tính diễn giải ở đây là đọc ảnh hưởng theo vị trí lịch sử qua hệ số. Do các lag tương quan, hệ số lớn không tự chứng minh biến đó là nguyên nhân vật lý. Với DLinear, các cặp hai nhánh khác nhau còn có thể cho cùng ánh xạ hiệu dụng, nên việc diễn giải từng nhánh phải gắn với cách tham số hóa/khởi tạo.

### D.3 — Hình7, đọc heatmap trọng số

![Nguồn bổ sung v3: Hình7, trọng số nhánh trend và remainder](assets/arxiv-v3-figure7.png)

Trục ngang là L vị trí lịch sử, trục dọc là T vị trí tương lai, màu biểu thị hệ số học được; hai nhánh phải đọc riêng theo tiêu đề. Tác giả cố định L96 và dùng khởi tạo **1/L thay cho random** để hoa văn dễ nhìn. Đây là thiết lập minh họa riêng, không suy ra mọi checkpoint chính được khởi tạo như thế.

Một hàng heatmap là cách tạo một horizon: nhân mỗi pixel-hệ-số với số lịch sử tương ứng rồi cộng. Một dải hệ số lặp qua các hàng có thể cho thấy mô hình dùng các lag cùng pha. Traffic theo giờ có24mốc/ngày,168mốc/tuần; các nhịp dải gắn với hai khoảng này là quan sát tác giả dùng để diễn giải tính chu kỳ. Exchange có hoa văn kém rõ, nhánh trend thiên về mốc gần hơn. Tuy vậy màu đẹp không phải bằng chứng mô hình học đúng cơ chế, và ảnh này không thay cho kiểm sai số. Đặc biệt hệ số trong nhánh trend tác động lên **m**, không trực tiếp lênx; muốn ảnh hưởng hiệu dụng của x phải tính cả bộ lọc M như chương9.

Phần phụ lục bổ sung được động cơ/thiết lập/mở rộng/diễn giải, đồng thời làm rõ ngoại lệ và lỗi nguồn. Chương này hoàn tất nội dung thực chất A–D truy được; các bất nhất còn tồn tại được ghi nhận thay vì hòa lẫn với bản AAAI.

## 23. Tài liệu tham khảo chọn lọc

1. Zeng, A., Chen, M., Zhang, L., & Xu, Q. (2023). *Are Transformers Effective for Time Series Forecasting?* Proceedings of the AAAI Conference on Artificial Intelligence,37(9),11121–11128. [Bản ghi DOI](https://doi.org/10.1609/aaai.v37i9.26317). Đây là phiên bản chính.
2. Zeng, A., Chen, M., Zhang, L., & Xu, Q. (2022). Cùng tên, **arXiv v3,17/08/2022**. [Bản v3](https://arxiv.org/abs/2205.13504v3). Chỉ dùng bổ sung có nhãn; cùng công trình, không đếm thành nghiên cứu độc lập thứ hai.
3. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. NeurIPS30. [Nguồn proceedings](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf). Dùng cho công thức attention và vị trí.
4. Zhou, H., Zhang, S., Peng, J., Zhang, S., Li, J., Xiong, H., & Zhang, W. (2021). *Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting*. AAAI35(12),11106–11115. [DOI](https://doi.org/10.1609/aaai.v35i12.17325). Dùng cho ProbSparse,distilling,decoder DMS.
5. Wu, H., Xu, J., Wang, J., & Long, M. (2021). *Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting*. NeurIPS34,22419–22430. [Nguồn proceedings](https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html). Dùng cho decomposition và auto-correlation. Metadata chính thức là Wu đứng đầu; không chép lại dạng Xu et al. bị rút gọn/khác trong danh mục paper Zeng như metadata chuẩn.
6. Zhou, T., Ma, Z., Wen, Q., Wang, X., Sun, L., & Jin, R. (2022). *FEDformer: Frequency Enhanced Decomposed Transformer for Long-term Series Forecasting*. PMLR162,27268–27286. [Nguồn PMLR](https://proceedings.mlr.press/v162/zhou22g.html). Dùng cho Fourier/phân rã, không nhập biến thể wavelet vào cột Fourier của Zeng.
7. Liu, S., Yu, H., Liao, C., Li, J., Lin, W., Liu, A.X., & Dustdar, S. (2022). *Pyraformer: Low-Complexity Pyramidal Attention for Long-Range Time Series Modeling and Forecasting*. ICLR2022. [Nguồn OpenReview](https://openreview.net/forum?id=0EXmFzUn5I). Dùng cho attention đa độ phân giải; nhận diện được bằng nguồn gốc dù script tra index không tìm thấy.
8. Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A.M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*. [arXiv2609.00065](https://arxiv.org/abs/2609.00065). Nguồn quy trình công cụ, không là bằng chứng dự báo hay chứng nhận tài liệu đúng.

Danh sách trên có thể đọc offline; liên kết dùng để đối chiếu khi có mạng. Các trường BibTeX đầy đủ và nguồn metadata được giữ cùng gói. Không có tài liệu nền nào được dùng để thay bảng số của bản AAAI chính.
