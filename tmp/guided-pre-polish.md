<!-- paper-reading-lang: vi -->
<!-- paper-reading-mode: deep -->
<!-- Deep Reading coverage: every formal heading and paragraph cluster is mapped in evidence/guided-structure.json and evidence/coverage.md. Main PDF: 8 pages, unchanged SHA256; arXiv v3 appendix separately labeled. -->
# Are Transformers Effective for Time Series Forecasting? — đọc bài báo có người hướng dẫn

**DEEP READING · Tiếng Việt.** Nguồn chính là PDF AAAI2023 trongdựán,8trang,trangin11121–11128. Tệp không có phụlục;nguồn bổsungarXivv3 được đặt khu riêng. Hash PDF chính và hồ sơ kiểm chứng được tái sử dụng vì byte nguồn không thay đổi. Tài liệu giả định biết Python/học máy cơ bản; kiến thức khó được giải ngay nơi paper cần nó.

<section id="luot-1" class="orientation">

## Lượt 1: Đọc định hướng

**Nhãn lộ trình, không phải thứ tự mục trong paper.** Chỉ đi các liên kết sau để có bản đồ rồi quay về đầu lượt2; nội dung sâu chỉ có một bản tại đúng vị trí nguồn.

1. **Title và Abstract:** [đọc câu hỏi,đối chứng và kết quả tácgiả báo cáo](#paper-abstract). Chưa cần nhận mọi kết luận như đã chứng minh.
2. **Conclusion and Future Work:** [xem điều tácgiả chốt và dunglượngLinear còn giới hạn](#paper-conclusion). Ghi một câu kết luận có điều kiện.
3. **Bằng chứng then chốt:** [Bảng2—sai số tổng hợp](#paper-quantitative), [Hình4—L tăng,T cốđịnh](#paper-long-input), [Bảng5–6—thứ tự/embedding](#paper-order), [Bảng8—chi phí đo thực](#paper-efficiency). Phân biệt benchmark,chẩn đoán vàminhhọa.
4. **Introduction:** [đọc lại vì sao tácgiả đặt phép so sánh này và tuyên bố đóng góp gì](#paper-introduction). Chú ý sự lẫn DMS/IMS vàkiếntrúc.

Sau lượt này cần tự trả lời năm câu dưới đây; nếu chưa chắc,hãy theo liênkết tới đoạn cần đọc,lời giải không tạo một bản tóm tắt thay bài.

<details class="self-check"><summary>Câu hỏi nghiên cứu và đối chứng tối thiểu là gì?</summary>

Kiểm tra hiệu quả cácTransformerLTSFđangxét bằng một baseline tuyến tính cũngDMS. Xem [độngcơ](#paper-intro-dms) và [baseline](#paper-baseline).

</details>
<details class="self-check"><summary>Bằng chứng mạnh nhất và kết luận nào cần thận trọng?</summary>

Bảng2bao phủ9bộ×4horizon;35/36là phép đếmMSEin theo best từnghọ. Nó không cô lậpattention là nguyênnhân,vàhai cặpPyraformer đángnghi. Xem [đọcbảng](#paper-quantitative).

</details>
<details class="self-check"><summary>Nên quay lại đọc kỹ những chỗ nào?</summary>

Preliminaries choL,T,CvàIMS/DMS;Baseline cho phépchiếu,sharing,trừ/cộngmốc vàhai nhánh;ExperimentalSettings cho chuẩn hóa/giao thức;MoreAnalyses để giữphạmvikếtluận. Bắtđầu [Lượt2](#paper-abstract) từAbstract rồiđi nútSau.

</details>

[Bắt đầu Lượt 2 từ Abstract](#paper-abstract) · [Tìm theo slide 1–10](#ban-do-slide)

</section>

<section id="luot-2">

## Lượt 2: Đọc theo mục gốc

Thứ tự dưới đây khớp PDF. Tên tiếngAnh vàcấp heading đượcgiữ;phần Việt kếbên là chúgiải. **PDF chính không đánh số mục hay phươngtrình.** Cácmốc `paper-...` chỉlà mã tài liệu học. Những nhãn đầuđoạn đậm/nghiêng trong paper được giữ như mốc đọcđoạn,không nâng lên thành mục chính. Mỗi khối cótrangvàvài từ nhận diện để mởPDF song song.

</section>


<section class="paper-section reading-stop" id="paper-abstract" data-paper-id="paper-abstract">


## Abstract — Tóm tắt


**Đang đọc: Abstract**

**Nguồn:** PDF AAAI2023, PDF trang1. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-abstract`; mã này không phải số mục của tác giả.


**Cụm mở đầu — “Recently, there has been a surge”** (trang1,cộttrái). Abstract đặt bối cảnh môhìnhTransformer pháttriển nhanh rồi chuyển sang nghi ngờ tínhthuyếtphục của hướng này. Đừng nhầm một lànsóng côngbố với bằngchứng kiểmsoát tốt.

**Cụm chuyển — “To validate our claim”** (cùngcột). Tácgiả đềxuất một họmôhìnhmộtlớptuyếntính,thử9benchmark vàbáocáo vượtTransformer. Đây là kếtquả được tácgiả **tuyênbố** trongtómtắt;đọcBảng2đểkiểm vàgiữngoạilệ thay vìcho abstractquyền ghiđè sốbảng.

**Vìsao cấu trúc này quantrọng:** câu hỏi→phépthử→kếtquả→nghiêncứuchẩnđoán là lời hứacủabài. Một tiêuđềnghi vấn khôngtự trảlờiđược;Introduction sẽ dựnglýdo,Baseline địnhnghĩaphépthử,Experiments mới cungcấp bằngchứng.
<aside class="slide-callout" aria-label="Phục vụ slide 1">

**🎤 PHỤC VỤ SLIDE 1 — Dự báo chuỗi thời gian dài hạn**

**Cần hiểu:** Đây là câu hỏi thực nghiệm ở thời điểm công bố2023.

**Nên nói:** “Bài báo kiểm tra lợi thế của Transformer bằng một đối chứng tuyến tính cũng dự báo trực tiếp nhiều bước.”

**Chỉ hình/bảng:** Tên bài và thông tin tác giả ở trang1. **Điểm nhấn:** Đóng góp nằm ở cách kiểm tra và bằng chứng.

**Tránh nói quá:** Không nói mọi Transformer hiện nay đều thua.

**Có thể được hỏi:** Tác giả muốn thay mọi mô hình bằng Linear? **Trả lời có căn cứ:** Conclusion tr7 nói Linear là baseline và còn giới hạn dung lượng.

[Mở hướng dẫn luyện nói slide 1](#slide-1).

</aside>


**Cần nắm trước khi đi tiếp:** Tách câu hỏi,baseline,kết quả tácgiả báo cáo và lời hứa chẩnđoán. Chưa dùng abstract để xóa ngoại lệ Bảng2.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Tách câu hỏi,baseline,kết quả tácgiả báo cáo và lời hứa chẩnđoán. Chưa dùng abstract để xóa ngoại lệ Bảng2.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Introduction sẽ giải thích vì sao câu hỏi đáng đặt,không chỉ nhắc kết quả.



<!-- PAPER_PREV_NEXT:paper-abstract -->



</section>


<section class="paper-section reading-stop" id="paper-introduction" data-paper-id="paper-introduction">


## Introduction — Mở đầu: từ thành công kiến trúc đến câu hỏi kiểm chứng


**Đang đọc: Introduction**

**Nguồn:** PDF AAAI2023, PDF trang1–2. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-introduction`; mã này không phải số mục của tác giả.


**Cách đọc hai cột:** bắtđầu dướiheading ởcộttrái tr1,rồi đi hếtcộttrái sangcộtphải;Introduction tiếpđếntr2cộttrái. Đừng đọc theo thứ tự cácblocktext trích tự động nếu nótrộn hai cột.


<section class="paper-section reading-stop" id="paper-intro-context" data-paper-id="paper-intro-context">


#### Mốc đọc đoạn — Time series are ubiquitous

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Bối cảnh và ứng dụng**

**Nguồn:** PDF AAAI2023, PDF trang1. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-intro-context`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Time series are ubiquitous”. Cột trái.


**Vai trò trong lập luận:** Bối cảnh và ứng dụng


Tác giả bắt đầu bằng việc đặt dự báo trong một chuỗi phát triển từ thống kê đến học sâu. Đoạn này làm người đọc chấp nhận đây là bài toán có nhu cầu thật trước khi hỏi kiến trúc nào cần thiết. Chưa có kết quả so sánh ở đây; tên ứng dụng là động cơ, không là chứng cứ Transformer tốt hay kém.


**Kiến thức nền tại điểm xuất hiện:**

Một chuỗi thời gian là các quan sát gắn với thứ tự thời gian. Dãy nhiệt độ theo giờ `[20, 21, 25, 23]` chứa thông tin khác `[25, 20, 23, 21]`: cùng tập giá trị, khác diễn biến. Một **mốc** là một lần ghi nhận; một **biến/kênh** là đại lượng được ghi. Nếu cùng giờ ghi nhiệt độ và độ ẩm, một dòng dữ liệu có hai biến. Trong dự báo đa biến, đầu vào có nhiều kênh và mục tiêu có thể cũng có nhiều kênh; điều này không buộc kiến trúc phải trộn các kênh.



</section>


<section class="paper-section reading-stop" id="paper-intro-attention" data-paper-id="paper-intro-attention">


#### Mốc đọc đoạn — The main working power

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Lập luận về thứ tự**

**Nguồn:** PDF AAAI2023, PDF trang1. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-intro-attention`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “The main working power”. Cột phải.


**Vai trò trong lập luận:** Lập luận về thứ tự


Sau khi nhắc thành công Transformer, tác giả chuyển sang sự khác biệt giữa quan hệ ngữ nghĩa và thay đổi số theo thời gian. Đây là lý do họ nghi ngờ self-attention có thể không phù hợp hoàn toàn vớiLTSF. Cần phân biệt giả thuyết của tác giả với một định lý: positional encoding và temporalbias có thể bảo toàn/khai thác thứtự; thínghiệm tiếp theo phải cho thấy mức độ hiệu quả.



</section>


<section class="paper-section reading-stop" id="paper-intro-dms" data-paper-id="paper-intro-dms">


#### Mốc đọc đoạn — Moreover, while existing

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Yếu tố chiến lược bị lẫn với kiến trúc**

**Nguồn:** PDF AAAI2023, PDF trang1. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-intro-dms`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Moreover, while existing”. Cột phải.


**Vai trò trong lập luận:** Yếu tố chiến lược bị lẫn với kiến trúc


Đây là bước xoay quan trọng hơn một lời phê phánattention trừu tượng: trước đâyTransformer thường dùngDMS,baseline ngoàihọ có thể dùngIMS. Nếu chiến lược khác, không thể gán toàn lợi ích choTransformer. Đoạn này chuẩn bị cho việc xây baselineDMS rất đơn giản; Preliminaries ngay sauIntroduction sẽ định nghĩa hai chiến lược.


[Định nghĩa IMS vàDMS được học ngay tại Preliminaries](#paper-preliminaries).



</section>


<section class="paper-section reading-stop" id="paper-intro-hypothesis" data-paper-id="paper-intro-hypothesis">


#### Mốc đọc đoạn — Not all time series are predictable

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Giả thuyết và baseline kiểm chứng**

**Nguồn:** PDF AAAI2023, PDF trang1. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=1). Mã điều hướng của tài liệu học: `paper-intro-hypothesis`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Not all time series are predictable”. Cột phải,tiếp tr2trái.


**Vai trò trong lập luận:** Giả thuyết và baseline kiểm chứng


Từ nhận xét không phải chuỗi nào cũng dự báo xa được,tác giả giả thuyết trend/periodicity là tín hiệu hữuích choLTSF. Vì một phép chiếu tuyến tính có thể khai thác mẫu thời gian,tác giả dùng nó làm phép thử tối thiểu. Lý do đặt nó sau phê bìnhgiao thức là để có một đối chứng cùngDMS,chứ không phải khẳng định thếgiới luôn tuyến tính.


**Ví dụ giảng dạy cho giả thuyết:**

**Trend** là chuyển động chậm của mức nền trong khoảng đang xét. **Seasonality** là mẫu lặp gắn với chu kỳ như 24 giờ hoặc 7 ngày. **Residual** là phần còn lại sau phép tách đã chọn. Dãy `[10,12,10,12,10,12]` gợi chu kỳ hai mốc; `[10,11,12,13,14,15]` gợi mức tăng; nhưng chỉ sáu số chưa đủ chứng minh cơ chế sinh dữ liệu. Một đột biến do hỏng cảm biến, thay đổi chế độ hoặc nhiễu có thể nằm trong residual cùng với chu kỳ.

Giả sử lịch sử là `[10,12,10,12]`. Tiếp tục `[10,12]` hợp lý nếu cơ chế lặp còn giữ. Nhưng nếu máy ngừng hoạt động, tương lai có thể là `[0,0]`. Mô hình học từ lịch sử không biết sự kiện chưa có tín hiệu đầu vào. Tác giả đưa giả thuyết rằng dự báo xa khả thi ở các chuỗi có trend và periodicity tương đối rõ [PDF tr. 1–2, 5]. Đó là **giả thuyết động cơ**, không phải chứng minh mọi chuỗi có chu kỳ đều dự báo tốt hoặc mọi chuỗi không chu kỳ đều không dự báo được.



</section>


<section class="paper-section reading-stop" id="paper-intro-contributions" data-paper-id="paper-intro-contributions">


#### Mốc đọc đoạn — To sum up, the contributions

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Ba đóng góp được tuyên bố**

**Nguồn:** PDF AAAI2023, PDF trang2. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-intro-contributions`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “To sum up, the contributions”. Cột trái.


**Vai trò trong lập luận:** Ba đóng góp được tuyên bố


Đọc ba bullet như ba nghĩa vụ bằngchứng:tácgiả đặt câu hỏi vềhiệu quảTransformer;đưa baseline và so sánh9benchmark;chẩnđoán thiết kế qua lịch sử,thứtự,embedding vàhiệuquả. Khi đọchếtbài,cần quay lại hỏi mỗi nghĩa vụ đã có phép thử gì và có bị kết luận quá mức không.



</section>


<section class="paper-section reading-stop" id="paper-intro-scope" data-paper-id="paper-intro-scope">


#### Mốc đọc đoạn — With the above, we conclude

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Introduction → Giới hạn và bước chuyển**

**Nguồn:** PDF AAAI2023, PDF trang2. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-intro-scope`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “With the above, we conclude”. Cột trái.


**Vai trò trong lập luận:** Giới hạn và bước chuyển


Đoạn chốtIntroduction nói ít nhất trên cácbenchmarkhiện có,tácgiả xem nănglựcTransformer đã đượcđánhgiáquácao;đồngthời nhấnLinear chỉ là baseline cho nghiên cứu tiếp. Giữ cảvếtháchthức vàvếgiới hạn để không biến tiêuđề thành địnhkiến. Bước tiếp theo cần khóa ngônngữL,T,CvàIMS/DMS trước khi bàn kiếntrúc.



</section>



**Cần nắm trước khi đi tiếp:** Có hai tuyến lập luận:thứtựthờigian và nhiễuDMS/IMS. Tuyến thứhai cho một phép thử rõ hơn;trend/periodicity là giảthuyết độngcơ.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Có hai tuyến lập luận:thứtựthờigian và nhiễuDMS/IMS. Tuyến thứhai cho một phép thử rõ hơn;trend/periodicity là giảthuyết độngcơ.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Preliminaries khóa địnhnghĩa trước khi mô tả kiến trúc.



<!-- PAPER_PREV_NEXT:paper-introduction -->



</section>


<section class="paper-section reading-stop" id="paper-preliminaries" data-paper-id="paper-preliminaries">


## Preliminaries: TSF Problem Formulation — Kiến thức chuẩn bị: phát biểu bài toán dự báo


**Đang đọc: Preliminaries: TSF Problem Formulation**

**Nguồn:** PDF AAAI2023, PDF trang2. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-preliminaries`; mã này không phải số mục của tác giả.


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

**Kiến thức nền tại đoạn IMS/DMS**

**Hồi quy** là học một hàm xuất số thực từ ví dụ vào–ra. Với forecast, ví dụ là cửa sổ và nhãn tiếp theo. **Recursive/IMS** học dự báo một bước rồi dùng chính dự báo đó cho bước sau. Ví dụ quy tắc đã học là “cộng 1”: bắt đầu ở 10 được 11,12,13; nếu sai bước đầu thành 12, chuỗi sau có thể thành 13,14. Sai số có đường truyền qua đầu vào các bước sau. Không có bảo đảm nó luôn tăng đều: động lực và sai số có thể triệt tiêu nhau.

**Direct multi-step/DMS trong paper** tối ưu cả đoạn tương lai và xuất $T$ bước trong một lần. Mỗi horizon có thể có trọng số riêng. Nó loại đường truyền đệ quy từ dự báo bước trước sang bước sau trong các mô hình đang xét, nhưng vẫn sai do dữ liệu nhiễu, shift, mô hình thiếu dung lượng hoặc học chưa tốt. Tài liệu thống kê đôi khi tách “direct” từng horizon và “multiple-output”; khi trình bày bài này nên giữ định nghĩa DMS mà tác giả dùng. [PDF tr. 2]

Preliminaries còn nêu đánh đổi **bias–variance**. Bias là sai lệch có hệ thống của cách dự báo; variance ở đây là độ biến thiên của mô hình/dự báo khi tập học thay đổi, khác phương sai các giá trị trong một chuỗi. IMS tái sử dụng một mô hình một bước nên có thể ước lượng ít tham số hơn và phương sai thấp hơn; đổi lại, sai lệch một bước có thể lan khi lặp. DMS có thể hợp lý hơn khi mô hình một bước khó đủ chính xác hoặc T lớn. Ví dụ có một quy luật một bước gần hoàn hảo và chỉ cần hai bước, IMS chưa chắc thua một mô hình xuất hàng trăm hệ số từ ít mẫu. Đây là diễn giải đánh đổi mà tác giả nêu, không định luật IMS luôn phương sai thấp hơn trong mọi cách huấn luyện, và cũng không phải NLinear “bias” cùng nghĩa với bias thống kê này: hệ số chệch $b$ chỉ là một tham số cộng của lớp.

<aside class="slide-callout" aria-label="Phục vụ slide 3">

**🎤 PHỤC VỤ SLIDE 3 — Bài toán dự báo chuỗi thời gian dài hạn**

**Cần hiểu:** DMS và IMS là chiến lược đầu ra, không là tên kiến trúc.

**Nên nói:** “Cùng dự báo cả đoạn tương lai trong một lần giúp kiểm tra lợi ích của kiến trúc, giảm sự lẫn với chiến lược dự báo.”

**Chỉ hình/bảng:** Câu hỏi slide3; định nghĩa T tương lai tại Preliminaries tr2. **Điểm nhấn:** DMS không dùng dự báo bước trước làm đầu vào bước sau trong mô hình đang xét.

**Tránh nói quá:** Không nói DMS loại mọi sai số.

**Có thể được hỏi:** DMS có luôn hơn IMS? **Trả lời có căn cứ:** Preliminaries tr2 nêu đánh đổi: IMS có thể phù hợp khi dự báo một bước rất tốt và T nhỏ.

[Mở hướng dẫn luyện nói slide 3](#slide-3).

</aside>

<aside class="slide-callout" aria-label="Phục vụ slide 4">

**🎤 PHỤC VỤ SLIDE 4 — Đầu vào và đầu ra của một dự báo**

**Cần hiểu:** L là số mốc lịch sử,C số biến,T số mốc tương lai; nhãn dùng chấm, không cấp vào mô hình.

**Nên nói:** “336 giờ là14ngày và96giờ là4ngày. Mỗi giờ có7số đo nên336×7đi vào,96×7đi ra.”

**Chỉ hình/bảng:** Vạch chia lịch sử/nhãn,đường xanh rồi cam ở hìnhETTh2 của dự án. **Điểm nhấn:** Hình vẽ một kênh để dễ nhìn; tensor có7kênh.

**Tránh nói quá:** Không gọi đường cam là dự báo.

**Có thể được hỏi:** 336 có phải số mẫu học? **Trả lời có căn cứ:** Không: đây là chiềuL của một mẫu theo Preliminaries; số cửa sổ phụ thuộc split vàL,T.

[Mở hướng dẫn luyện nói slide 4](#slide-4).

</aside>


**Cần nắm trước khi đi tiếp:** L×C→T×C;B làsốmẫu cùnglúc;IMS/DMS làchiếnlược;nhãnchỉdùngtínhlỗisau dựbáo.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

L×C→T×C;B làsốmẫu cùnglúc;IMS/DMS làchiếnlược;nhãnchỉdùngtínhlỗisau dựbáo.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Transformer-Based LTSF Solutions liệt kê các cách đáp ứng bài toán vừa định nghĩa.



<!-- PAPER_PREV_NEXT:paper-preliminaries -->



</section>


<section class="paper-section reading-stop" id="paper-transformers" data-paper-id="paper-transformers">


## Transformer-Based LTSF Solutions — Các giải pháp LTSF dựa trên Transformer


**Đang đọc: Transformer-Based LTSF Solutions**

**Nguồn:** PDF AAAI2023, PDF trang2–3. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-transformers`; mã này không phải số mục của tác giả.


Đoạn mởđầu nối thànhcôngTransformerởNLP/CV vớiLTSF,rồi nêu hai vấnđềthiếtkế:attentionbậchai và decoderđệquy. Bốn cụm dướiđây là nhãn đoạn thật trong nguồn. **Hình1 được đặt ởtr3nhưng minh họa cả cụm mô tả tr2–3**; nó sẽ xuất hiện cùng lời giải khi đọcđếnDecoders.


<section class="paper-section reading-stop" id="paper-decomposition" data-paper-id="paper-decomposition">


#### Mốc đọc đoạn — Time series decomposition:

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Transformer-Based LTSF Solutions → Time series decomposition:**

**Nguồn:** PDF AAAI2023, PDF trang2. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-decomposition`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Time series decomposition: For data preprocessing, nor-”. Cột right.


**Vai trò trong lập luận:** Giải thích tiền xử lý và cấu trúc trend/remainder của các baseline.


Đoạn này phân biệt chuẩn hóa mức với phân rã chuỗi. Autoformer dùng moving average để tách đường trend-cyclical và lấy phần chênh làm thành phần còn lại; FEDformer mở rộng bằng nhiều kernel và cơ chế trộn. DLinear về sau mượn ý tưởng phân rã đó nhưng thay khối xử lý bằng hai phép chiếu tuyến tính.

Tên 'seasonal' trong paper không chứng minh phần còn lại là mùa vụ thuần: phép trừ giữ mọi thứ không thuộc đường làm mượt,bao gồm nhiễu và đột biến. Cần hiểu chính phép lọc rồi mới diễn giải ý nghĩa của từng nhánh; đừng gán nhãn vật lý chắc chắn chỉ từ tên biến trong code.


**Nối với đoạn trước:** Mô hình có thể đưa tri thức về cấu trúc thời gian vào trước hoặc trong các khối học.


**Chuẩn bị cho đoạn sau:** Embedding giải quyết việc biểu diễn vị trí/lịch,khác với việc làm mượt giá trị.


**Kiến thức nền ngay tại đoạn:** lấy trung bình trượt để giữ phần chậm rồi trừ khỏi chuỗi gốc. Autoformer đặt thao tác phân rã sau các khối; FEDformer còn trộn trend từ nhiều kích thướckernel. Tác giả đang giới thiệu một gợi ý cấu trúc được mượn lại cho DLinear, chưa trình bày DLinear tại đây. Phần còn lại được gọi seasonal trong mô tả nguồn nhưng phép trừ không chứng minh đó là mùa vụ thuần. Ví dụ và padding đầy đủ sẽ xuất hiện đúng tại [đoạn DLinear](#paper-dlinear); tránh học hai lần cùng phép tính.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Trend có phải giá trị thật ẩn được moving average khôi phục chính xác?</summary>

Không. Nó là đường làm mượt theo kernel đã chọn. Kernel và padding khác cho đường khác; muốn gọi nó là trend vật lý cần thêm giả định,không chỉ định nghĩa r=x−m.

</details>


<details class="self-check"><summary>Nếu r có tổng gần0 thì đã chứng minh có chu kỳ chưa?</summary>

Chưa. Trung tâm hoặc lấy phần chênh không tạo tính tuần hoàn. Chu kỳ cần quan sát mẫu lặp theo lag và kiểm tính ổn định; residual có thể chỉ chứa spike hoặc nhiễu không dự báo được.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-embedding" data-paper-id="paper-embedding">


#### Mốc đọc đoạn — Input embedding strategies:

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Transformer-Based LTSF Solutions → Input embedding strategies:**

**Nguồn:** PDF AAAI2023, PDF trang2–3. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2). Mã điều hướng của tài liệu học: `paper-embedding`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Input embedding strategies: The self-attention layer in the”. Cột right → page 3 left.


**Vai trò trong lập luận:** Phân biệt thông tin vị trí cục bộ và dấu thời gian toàn cục.


Vị trí thứ1 trong cửa sổ khác giờ1trong ngày: positional encoding mã hóa thứ tự tương đối,temporal encoding mã hóa lịch như giờ,thứ,tháng. Các phép chiếu kênh hoặc convolution còn biến số đầu vào thành biểu diễn token. Đoạn bắt đầu trang2 và tiếp ngay dưới Hình1 ở trang3.

Hai cửa sổ có cùng vector vị trí vẫn có thể nằm ở hai ngày khác nhau; ngược lại một giờ trong tuần có thể xuất hiện ở nhiều vị trí. Vì thế bỏ positional và bỏ timestamp là hai can thiệp khác nhau trong Bảng6. Dấu thời gian tương lai biết trước không tự là leakage; số đo tương lai chưa quan sát thì khác.


**Nối với đoạn trước:** Decomposition đổi cách nhìn giá trị; embedding còn cung cấp bối cảnh số đó nằm ở đâu và khi nào.


**Chuẩn bị cho đoạn sau:** Self-attention schemes bàn cách tổng hợp các biểu diễn đã chuẩn bị.


**Kiến thức nền:** positional encoding nói vị trí trong cửa sổ; temporal/timestamp encoding nói giờ,thứ,tháng hoặc ngữ cảnh lịch. Vịtrí1của hai cửa sổ có thể thuộc hai ngày khácnhau. Channel projection đổi vectorCbiến thành chiều biểu diễn; convolution có thể đưa ngữ cảnh cục bộ vào token. Đây là các nguồn thông tin khác nhau, nên ablation bỏ một loại không là bỏ toàn bộ thứtự. Câu hỏi của tácgiả là những thông tin thêm ấy có được mô hình khai thác đủ tốt không; [Bảng6](#paper-embedding-ablation) sẽ kiểm tra.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có temporal timestamp thì có thể bỏ mọi positional encoding không?</summary>

Tùy kiến trúc và dữ liệu. Autoformer/FEDformer còn có cơ chế thời gian khác; Informer phản ứng mạnh khi bỏ vị trí trong Bảng6. Không thể từ một kết quả suy ra tất cả cách mã hóa thay thế được nhau.

</details>


<details class="self-check"><summary>Cung cấp thứ trong tuần của ngày cần dự báo có gian lận không?</summary>

Không nếu lịch đó đã biết tại thời điểm phát hành dự báo và giao thức cho phép. Leakage là dùng thông tin tương lai không sẵn có như nhiệt độ thật của ngày ấy,hoặc fit scaler bằng các số đo test.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-attention" data-paper-id="paper-attention">


#### Mốc đọc đoạn — Self-attention schemes:

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Transformer-Based LTSF Solutions → Self-attention schemes:**

**Nguồn:** PDF AAAI2023, PDF trang3. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3). Mã điều hướng của tài liệu học: `paper-attention`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Self-attention schemes: Transformers rely on the self-”. Cột left.


**Vai trò trong lập luận:** Phân biệt các cơ chế giảm chi phí và temporal bias.


Attention chuẩn tính quan hệ mọi cặp token nên phần ma trận có kích thước L×L. Paper nhóm các cách giảm chi phí: LogTrans/Pyraformer đưa cấu trúc thưa; Informer chọn truy vấn hiệu quả hơn; FEDformer làm việc miền tần số; Autoformer thay attention cặp điểm bằng auto-correlation theo chuỗi. Đây là các cơ chế khác nhau dù cùng được gọi họ Transformer.

Big-O theo L luôn giữ một số chiều và giả định khác cố định. Đọc nó như mô tả tốc độ tăng của một thành phần,chưa phải thời gian chạy toàn mạng. Bảng8 sau đó đo chi phí thực tế để kiểm xem các khối phụ có làm mất lợi ích lý thuyết ở cấu hình đang dùng không.


**Nối với đoạn trước:** Sau embedding,mô hình phải quyết định các vị trí trao đổi thông tin như thế nào.


**Chuẩn bị cho đoạn sau:** Decoders quyết định từ thông tin đã tổng hợp tạo T bước ra bằng đường nào.


Attention là phép tổng hợp giá trị dựa trên mức phù hợp giữa truy vấn và khóa. Với $L$ token lịch sử, chiều biểu diễn $d$, đặt $Q,K\in\mathbb R^{L\times d_k}$ và $V\in\mathbb R^{L\times d_v}$. Công thức nền từ Vaswani và cộng sự, **không phải công thức mới của Zeng**, là:

$$A=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)$$

$$H=AV$$

$QK^\top$ có kích thước $L\times L$; hàng $j$ cho mức phù hợp của truy vấn $j$ với mọi khóa. Softmax theo hàng biến các điểm thành trọng số dương tổng bằng 1. Nhân $V$ tạo một tổng có trọng số của các vector giá trị. Ví dụ hai trọng số `[0.75,0.25]` và hai giá trị `[10,20]` cho $0.75\cdot10+0.25\cdot20=12.5$. Đây chỉ là minh họa một hàng attention, không phải trọng số đo từ paper. Các phép chiếu tạo $Q,K,V$ học được; trọng số attention thay đổi theo đầu vào, khác ma trận thời gian cố định sau học của Linear.

**Positional encoding** cho biết vị trí tương đối trong cửa sổ, ví dụ mốc thứ 1 hay 96. **Temporal/timestamp encoding** cho biết ngữ cảnh lịch như giờ trong ngày, thứ trong tuần hoặc tháng. Hai cửa sổ đều có vị trí 1 nhưng có thể bắt đầu vào thứ Hai và Chủ nhật. Lịch tương lai có thể biết trước nên cung cấp timestamp không tự động là leakage; cung cấp số đo tương lai chưa có thì là chuyện khác.

**Suy luận bổ sung — chỉnh thuật ngữ “bất biến thứ tự”.** Self-attention không vị trí, không mask cấu trúc có tính **đẳng biến hoán vị**: hoán vị token làm đầu ra hoán vị tương ứng, chứ không nhất thiết đầu ra giữ nguyên. Với ma trận hoán vị $P$, các bước là $Q'=PQ$, $K'=PK$, $V'=PV$; điểm số thành $P(QK^\top)P^\top$; softmax theo hàng cho $A'=PAP^\top$; nên:

$$H'=PAP^\top PV=PH$$

Điều này nói phép toán chưa có khái niệm vị trí riêng, không chứng minh Transformer có vị trí sẽ luôn mất toàn bộ thứ tự. Paper dùng từ *permutation-invariant* và diễn giải mạnh về mất thông tin thời gian [PDF tr. 1–3,6]; nên xem đó là lập luận của tác giả được thí nghiệm kiểm tra, không phát biểu như một định lý đã chứng minh cho toàn kiến trúc.

**Nối lại đoạn gốc:** các mô hình giảm chi phí attention bằng sparse/multi-scale/low-rank hoặc miền tần số. XétL token,dot-product đầy đủ có ma trậnL×L; thay cơ chế có thể đổi cách chi phí tăng theoL. Điều đó chưa bảo đảm nhanh thực tế, sẽ được kiểm tại [Bảng8](#paper-efficiency).


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>O(L) có nghĩa tăng L không tốn thêm thời gian đáng kể?</summary>

Không. Nó vẫn tăng tuyến tính theoL dưới giả định nhất định; hằng số,chiều ẩn,T,batch và các khối khác còn ảnh hưởng. O(L) cũng không bảo đảm nhanh hơn O(LlogL) ở mọi kích thước thực tế.

</details>


<details class="self-check"><summary>Informer có phải chỉ giữ các giá trị số lớn nhất trong chuỗi không?</summary>

Không. ProbSparse liên quan chọn truy vấn có cấu trúc phân bố điểm attention nổi bật,không phải lấy top giá trị nhiệt độ hay điện tiêu thụ. Không nên thay cơ chế mô hình bằng một quy tắc chọn số lớn tùy tiện.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-decoders" data-paper-id="paper-decoders">


#### Mốc đọc đoạn — Decoders:

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Transformer-Based LTSF Solutions → Decoders:**

**Nguồn:** PDF AAAI2023, PDF trang3. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3). Mã điều hướng của tài liệu học: `paper-decoders`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Decoders: The vanilla Transformer decoder outputs se-”. Cột left → right.


**Vai trò trong lập luận:** Nối chiến lược dự báo với thiết kế đầu ra và kết thúc phần phê bình kiến trúc.


Decoder nguyên bản tạo chuỗi theo đường tự hồi quy,còn các biến thể LTSF được chấm dùng cách phát nhiều bước trực tiếp. Pyraformer có lớp fully connected nối các trục; Autoformer và FEDformer tổng hợp đầu ra từ các thành phần/khối riêng. Vì thế không nên vẽ chung một decoder rồi gán cho mọi baseline.

Đoạn sau nhắc lại mối lo thứ tự để chuyển sang baseline. Nó là lập luận tác giả trước thực nghiệm; việc một thao tác attention thuần thiếu vị trí không đủ chứng minh toàn kiến trúc đã mất toàn bộ thời gian. Cần giữ vai trò của convolution,decomposition,timestamp và decoder khi giải thích.


**Nối với đoạn trước:** Encoder đã có biểu diễn; vẫn cần phân biệt dự báo lặp với tạo toàn đoạn.


**Chuẩn bị cho đoạn sau:** Baseline tuyến tính được đưa vào như một đối chứng DMS tối giản cho câu hỏi đó.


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

<aside class="slide-callout" aria-label="Phục vụ slide 6">

**🎤 PHỤC VỤ SLIDE 6 — Các mô hình đối chứng trong bài báo**

**Cần hiểu:** Cácbaseline dùng cơ chế khác nhau,không phải bản sao cùngattention.

**Nên nói:** “Informer chọn truy vấn nổi bật;Autoformer tổng hợp theo độtrễ;FEDformer dùng miền tần số;Pyraformer dùng nhiều mức thời gian.”

**Chỉ hình/bảng:** Hình1 đọc trái→phải,legend kiến trúc ở encoder/decoder. **Điểm nhấn:** LogTrans trong hình dùngIMS nhưng không có cộtBảng2AAAI.

**Tránh nói quá:** Không nói mọiTransformer trongHình1đềuDMS hay đều xử lý giốngnhau.

**Có thể được hỏi:** Vì saoRepeat được đưavào? **Trả lời có căn cứ:** Comparedmethods tr5 nêu persistence lặp giá trịcuối,không học,đểkiểm lợiíchcủa môhìnhphức tạp.

[Mở hướng dẫn luyện nói slide 6](#slide-6).

</aside>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>DMS có buộc mỗi bước tương lai phải độc lập thống kê không?</summary>

Không. Nó nói cách mô hình xuất và tối ưu nhiều bước,không giả định phân phối tương lai độc lập. Các horizon có thể dùng cùng lịch sử và chung cấu trúc tham số,nhưng không đưa dự báo trước vào đầu vào bước sau như IMS.

</details>


<details class="self-check"><summary>Vì sao không so Linear DMS với decoder autoregressive rồi quy mọi lợi ích cho lớp tuyến tính?</summary>

Vì khác chiến lược phát đầu ra là nhiễu quan trọng bài đang muốn xử lý. Lợi thế có thể do bỏ đường tích lũy lỗi chứ chưa phải đặc tính tuyến tính. Do đó phải nêu cả decoder và kiến trúc khi so.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>



**Cần nắm trước khi đi tiếp:** Tiềnxửlý,embedding,encoder,decoder cóvaitròkhác;LogTransIMS tronghìnhkhônglà cộtDMS Bảng2.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Tiềnxửlý,embedding,encoder,decoder cóvaitròkhác;LogTransIMS tronghìnhkhônglà cộtDMS Bảng2.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Baseline tiếp theo hỏi một giải pháp tối thiểu cùngDMS có đủ cạnhtranh không.



<!-- PAPER_PREV_NEXT:paper-transformers -->



</section>


<section class="paper-section reading-stop" id="paper-baseline" data-paper-id="paper-baseline">


## An Embarrassingly Simple Baseline for LTSF — Một đối chứng đơn giản đến bất ngờ cho LTSF


**Đang đọc: An Embarrassingly Simple Baseline for LTSF**

**Nguồn:** PDF AAAI2023, PDF trang3–4–5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3). Mã điều hướng của tài liệu học: `paper-baseline`; mã này không phải số mục của tác giả.


**Đọc đoạn mở — “In the experiments of existing Transformer-based LTSF”** (tr3,cộtphải). Tácgiả quaylạiyếutố gây lẫnDMS/IMSđãnêu ởIntroduction,không bắtđầubằng một mạnglưới mới. Câu “We hypothesize” đánh dấu giảthuyết lợiích trướcđây phầnlớn doDMS;baseline sauđólàphépthử cạnhtranh để đặt giảthuyết dướiáp lực,không một chứngminh táchmọiyếutố.

**Theo thứ tự nguồn:** trướcLinear/Hình2/côngthức,tiếp đến bulletDLinear(tr4–5),sauđó bulletNLinear(tr5). Đâykhông phảibaheadingchínhcủapaper;ba mã đọcđoạn dướiđây chỉ giúp tìm đúng phươngpháp. Bias,paddingvàbatchdimension đượcghi rõ là đối chiếu code,khôngmạo nhận tácgiả viết thành phươngtrìnhđánh số.


<section class="paper-section reading-stop" id="paper-linear" data-paper-id="paper-linear">


#### Mốc đọc đoạn — To validate this hypothesis, we present the simplest DMS

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: An Embarrassingly Simple Baseline for LTSF → To validate this hypothesis, we present the simplest DMS**

**Nguồn:** PDF AAAI2023, PDF trang3–4. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3). Mã điều hướng của tài liệu học: `paper-linear`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “To validate this hypothesis, we present the simplest DMS”. Cột right → page 4 left.


**Vai trò trong lập luận:** Biến giả thuyết đối chứng thành phép chiếu lịch sử→tương lai.


Mỗi biến có vector Lgiá trị. Ma trận W kích thước T×L lấy tổng có trọng số để tạo từng giá trị tương lai; mỗi hàng ứng với một horizon. Hình2 cho các kết nối đó,không cho số trọng số đã học. Công thức paper là X̂_i=WX_i,không đánh số; code nn.Linear thêm bias theo horizon.

Dòng tiếp ở trang4 nêu chia sẻ W giữa các biến và không mô hình hóa tương quan không gian. Chia sẻ nghĩa chung quy tắc cân các lag,còn đầu ra kênh c vẫn chỉ lấy lịch sử kênh c. Khi huấn luyện,các kênh cùng góp gradient cho W chung; lúc suy luận chúng không tự trao đổi giá trị đầu vào.


**Nối với đoạn trước:** Phần mở mục baseline nhắc lại khả năng lợi ích đến từ DMS; đoạn này dựng mô hình để thử.


**Chuẩn bị cho đoạn sau:** Hai biến thể giữ phép chiếu thời gian nhưng đổi cách chuẩn bị đầu vào: phân rã hoặc trừ mốc cuối.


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

##### Kiến thức mở rộng — Trọng số được học ra sao

Code khởi tạo lớp, tính dự báo, tính MSE, dùng gradient và Adam cập nhật tham số qua nhiều cửa sổ. Một cặp vào–ra không đủ xác định mọi hệ số. **Suy luận bổ sung**, với lỗi $e_{n,h,c}=\widehat Y_{n,h,c}-Y_{n,h,c}$, loss trên batch cho gradient:

$$\frac{\partial\mathcal L}{\partial W_{h,j}}=\frac{2}{BTC}\sum_{n=1}^{B}\sum_{c=1}^{C}e_{n,h,c}X_{n,j,c}$$

Giải từng bước: đạo hàm $e^2$ theo $e$ là $2e$; đạo hàm dự báo theo $W_{h,j}$ là đầu vào $X_{n,j,c}$; nhân theo quy tắc dây chuyền rồi cộng những mẫu/kênh dùng hệ số đó. Một bước gradient descent minh họa là $W_{h,j}\leftarrow W_{h,j}-\eta\,\partial\mathcal L/\partial W_{h,j}$ với $\eta>0$; code dùng Adam nên có thêm trạng thái moment, không đúng y hệt bước SGD này.

Ví dụ một đầu vào vô hướng 2, dự báo $2w$, nhãn 6, $w=1$: lỗi $-4$, đạo hàm loss $2(-4)2=-16$. Với bước học minh họa $0.01$, hệ số mới $1.16$, dự báo $2.32$ tiến gần 6. Đây là một ví dụ tối ưu một tham số, không mô phỏng nguyên huấn luyện paper.

**Diễn giải từ code — độc lập kênh và sharing**

Trong cấu hình chung, mỗi kênh nhận cùng $W,b$ nhưng chỉ lấy lịch sử của chính nó. Hai biến có thể là nhiệt độ và độ ẩm: chung “cách cân các mốc thời gian”, không cộng độ ẩm vào dự báo nhiệt độ. Toàn ma trận có thể viết:

$$\widehat Y=WX+b\mathbf1_C^\top$$

$WX$ có shape $T\times C$ vì $(T\times L)(L\times C)$. Cột $c$ của kết quả chỉ dùng cột $c$ của $X$. Bias $b\mathbf1_C^\top$ lặp vector $b$ qua các cột. Shape đa biến không chứng minh có tương tác liên biến. [PDF tr. 4; code `individual=False`]

Ví dụ thêm kênh $x_2=[20,40,80]^\top$, với cùng $W,b$ trên: dự báo thứ hai `[61,82]`. Kênh đầu vẫn `[7,10]`. Nếu chỉ sửa 20 thành 200 mà hệ số cột thời gian đầu bằng 0, đầu ra cả hai kênh không đổi; nếu sửa 80 thành 100, chỉ đầu ra kênh hai đổi. Khi học, gradient từ cả hai kênh cộng vào $W$ chung, nên chúng **cùng ảnh hưởng việc học** dù không trao đổi đầu vào trong một lần suy luận.

Code có `individual=True`, mỗi kênh một lớp riêng: vẫn độc lập kênh nhưng **không còn sharing**. Một mô hình trộn biến sẽ có dạng tổng theo cả chỉ số kênh nguồn $c'$; đây là kiến trúc khác, không phải cấu hình mặc định bài đang giải thích. Độc lập kênh và chia sẻ trọng số là hai lựa chọn riêng biệt.

Luồng code cần theo được: `[B,L,C]` → hoán vị `[B,C,L]` → áp `nn.Linear(L,T)` lên trục cuối → `[B,C,T]` → hoán vị về `[B,T,C]`. Ma trận lưu trong PyTorch có shape `[T,L]`; phép tính trên vector hàng thực thi tương đương nhân với $W^\top$. Không mâu thuẫn với công thức vector cột.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>W có phải học một hệ số duy nhất cho cảT bước không?</summary>

Không. W cóT hàng,mỗi hàng Lhệ số; horizon khác có thể cân các lag khác. Shared theo kênh không có nghĩa shared một hàng cho mọi horizon.

</details>


<details class="self-check"><summary>Tại sao Linear có thể dự báo đường dao động thay vì đường thẳng?</summary>

Tuyến tính nói quan hệ đại số giữa toàn vector vào và ra khi tham số cố định. Từng horizon có hàng trọng số riêng nên dãy đầu ra có thể tăng,giảm hoặc lặp; không bắt buộc mọi điểm đầu ra nằm trên một đường thẳng theo thời gian.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-dlinear" data-paper-id="paper-dlinear">


#### Mốc đọc đoạn — Specifically, DLinear is a combination of a Decompo-

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: An Embarrassingly Simple Baseline for LTSF → Specifically, DLinear is a combination of a Decompo-**

**Nguồn:** PDF AAAI2023, PDF trang4–5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4). Mã điều hướng của tài liệu học: `paper-dlinear`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Specifically, DLinear is a combination of a Decompo-”. Cột right → page 5 left.


**Vai trò trong lập luận:** Tái tạo phép phân rã và hai nhánh chiếu tuyến tính.


Moving average tạo m,phần dư r=x−m. Hai lớp học riêng trên m vàr tạo hai vector Tchiều rồi cộng từng vị trí. Hai nhánh song song từ lịch sử,không phải dự báo trend trước rồi dùng dự báo ấy làm đầu vào nhánh sau. Đoạn tiếp trang5 giải thích kỳ vọng lợi ích khi trend rõ.

PDF này không cho kernel cụ thể ngay mô tả; code local dùng25 và lặp biên12mốc mỗi phía. Với kernel/padding cố định,m=Mx và toàn DLinear vẫn affine: W_mMx+W_r(I−M)x cộng bias. Khác tham số hóa có thể ảnh hưởng học,nhưng phép phân rã không tự tạo phi tuyến hay chứng minh residual là chu kỳ thuần.


**Nối với đoạn trước:** Một lớp Linear xử lý chung toàn lịch sử; DLinear đặt trước một cách phân tách chậm/nhanh.


**Chuẩn bị cho đoạn sau:** NLinear xử lý một động cơ khác: thay đổi mức nền của cửa sổ.


DLinear đưa một gợi ý cấu trúc vào mô hình: phần biến đổi chậm và phần chênh quanh nó có thể cần trọng số thời gian khác nhau. Paper mô tả moving average nhưng không cho kernel số cụ thể trong PDF AAAI; code đang đọc cố định **25**, stride 1, lặp giá trị biên. [PDF tr. 4–5; `models/DLinear.py`]

Đặt kernel lẻ $K=2q+1$. Mở rộng chuỗi bằng lặp phần tử đầu/cuối: $\widetilde x_j=x_1$ khi $j<1$, $\widetilde x_j=x_j$ khi $1\le j\le L$, và $\widetilde x_j=x_L$ khi $j>L$. Trung bình ở vị trí $j$ là:

$$m_j=\frac1K\sum_{v=-q}^{q}\widetilde x_{j+v}$$

$$r_j=x_j-m_j$$

$m,r\in\mathbb R^L$, cùng chiều với lịch sử. Padding $q$ phần tử ở mỗi đầu tạo chiều $L+2q$; pooling kernel $K$, stride 1 tạo $L+2q-K+1=L$. Với code $K=25$, $q=12$. Kernel đếm **mốc**, không mặc định giờ hay một chu kỳ đầy đủ: trên ETTh là 25 giờ, trên ETTm là 6 giờ 15 phút.

##### Kiến thức mở rộng — Cùng ví dụ, kernel nhỏ để tính tay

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

##### Kiến thức mở rộng — Tại sao trung bình ở giữa cửa sổ không gây nhìn trước tương lai

Tại một vị trí lịch sử, kernel có thể dùng các mốc lịch sử đứng sau vị trí đó. Nhưng khi phát hành dự báo ở cuối cửa sổ, **toàn bộ cửa sổ đã quan sát được**. Không mốc nào sau thời điểm phát hành đi vào phép tách. Vì vậy centered moving average trong cửa sổ lịch sử không tự là leakage. Nếu lấy moving average từ toàn chuỗi gồm cả nhãn tương lai rồi cắt lại đầu vào thì có thể gây leakage: đó là quy trình khác code đang xét.

**Residual không là mùa vụ thuần.** Paper đặt tên `seasonal` cho nhánh còn lại; phép trừ chỉ định nghĩa một bộ lọc, không chứng minh thành phần này tuần hoàn. Nhiễu, spike, thay đổi nhanh và chu kỳ đều có thể ở đó. “DLinear dự báo riêng xu hướng và phần dư” chính xác hơn “DLinear tách được mùa vụ thật”.

**Suy luận bổ sung cạnh phương pháp — affine và tham số**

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


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Trung bình centered có dùng tương lai trái phép không?</summary>

Trong code,nó chỉ dùng toàn cửa sổ lịch sử đã quan sát ở thời điểm phát hành. Mốc đứng sau một vị trí cũ vẫn là quá khứ đối với thời điểm đó. Tách trên toàn chuỗi gồm nhãn rồi cắt lại thì là quy trình khác và có thể leakage.

</details>


<details class="self-check"><summary>Nếu hai nhánh cùng trọng số W thì DLinear khác Linear về hàm không?</summary>

Không khi tổng bias khớp: Wm+Wr=W(m+r)=Wx. Với hai nhánh khác nhau có ánh xạ hiệu dụng khác,nhưng vẫn là affine; không suy từ đồng nhất hàm rằng quá trình tối ưu hay kết quả MSE phải giống nhau.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-nlinear" data-paper-id="paper-nlinear">


#### Mốc đọc đoạn — Meanwhile, to boost the performance of LTSF-Linear

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: An Embarrassingly Simple Baseline for LTSF → Meanwhile, to boost the performance of LTSF-Linear**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-nlinear`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Meanwhile, to boost the performance of LTSF-Linear”. Cột left.


**Vai trò trong lập luận:** Giải thích normalization theo mốc cuối và phạm vi shift được xử lý.


Lấy a là giá trị cuối từng biến,trừa khỏi mọi mốc lịch sử,chiếu phần chênh rồi cộnga vào mọi horizon. Mô hình vì thế học thay đổi quanh mức gần nhất. Đây không phải z-score: không dùng mean train cho phép trừ này,không chia độ lệch chuẩn. Z-score bên loader và phép trừmốc có thể cùng tồn tại.

Giữ tham số cố định,nếu cộng k vào toàn cửa sổ thì a cũng tăngk,đầu vào sau trừ giữ nguyên và dự báo cuối tăng đúngk. Đây là đẳng thức cho dịch cộng đồng đều,không chứng minh chữa mọi distribution shift như thay đổi phương sai hoặc động lực chuỗi. Số cuối còn có thể nhiễu nên lợi ích phải được chấm thực nghiệm.


**Nối với đoạn trước:** DLinear chia các thành phần tín hiệu; NLinear giữ một nhánh nhưng đổi hệ quy chiếu mức.


**Chuẩn bị cho đoạn sau:** Đọc Experimental Settings để biết các mô hình được thử ở đâu và chấm bằng gì.


NLinear hỏi: nếu hình dạng tương đối giống nhau nhưng mức nền khác, có thể học phần thay đổi thay vì mức tuyệt đối không? Đặt $a_c=X_{L,c}$ là mốc cuối mỗi cửa sổ. Các bước theo paper tr. 5 và `models/NLinear.py`:

$$z_c=x_c-a_c\mathbf1_L$$

$$u_c=Wz_c+b$$

$$\widehat y_c=u_c+a_c\mathbf1_T$$

$z_c\in\mathbb R^L$ là lịch sử tương đối; $u_c\in\mathbb R^T$ là dự báo chênh với mốc cuối; $\mathbf1_L$ và $\mathbf1_T$ là các vector toàn số 1 có độ dài tương ứng. Trừ cùng một số khỏi mọi mốc; cộng lại cùng số vào mọi horizon. Giá trị cuối $z_{L,c}=0$, nhưng các dự báo $u_{h,c}$ không buộc bằng 0.

**Tiếp tục cùng ví dụ tự tạo.** $x=[2,4,8]$, $a=8$, nên $z=[-6,-4,0]$. Dùng đúng $W,b$ của [phần giải thích tương ứng](#paper-linear) để nhìn tác dụng tiền xử lý:

$$u_1=0(-6)+0.5(-4)+0.5(0)+1=-1$$

$$u_2=0(-6)+0(-4)+1(0)+2=2$$

Cộng mốc: $\widehat y=[-1+8,2+8]=[7,10]$. Trùng Linear trong ví dụ này vì tổng mỗi hàng $W$ bằng 1. Sự trùng không có nghĩa hai cách luôn giống nhau. Giữ $x,b$, thay hàng đầu thành `[0,0,0.5]`: Linear cho $0.5\cdot8+1=5$; NLinear cho $0.5\cdot0+1+8=9$. Các mô hình thực tế còn học ma trận khác nhau nên không dùng ví dụ cùng trọng số để xếp hạng độ chính xác.

##### Kiến thức mở rộng — Tính dịch mức: suy diễn chính xác và phạm vi

**Suy luận bổ sung**, cố định tham số và cộng $k$ vào mọi mốc của một kênh. Khi đó $x'_c=x_c+k\mathbf1_L$, mốc mới $a'_c=a_c+k$. Thay vào bước trừ:

$$z'_c=(x_c+k\mathbf1_L)-(a_c+k)\mathbf1_L=z_c$$

Vì đầu vào lớp không đổi, $u'_c=u_c$. Cộng mốc mới:

$$\widehat y'_c=\widehat y_c+k\mathbf1_T$$

Đây là đẳng thức cho phép dịch cộng đồng đều của đầu vào khi tham số cố định. Với ví dụ `[12,14,18]`, đầu vào sau trừ vẫn `[-6,-4,0]`, đầu ra `[17,20]`, đúng bằng `[7,10]+10`. Nó không chứng minh giảm MSE trên mọi dataset và không bao phủ biến đổi phương sai hay chu kỳ.

Khai triển cũng cho một góc nhìn khác:

$$\widehat y_c=Wx_c+b+(\mathbf1_T-W\mathbf1_L)a_c$$

Vì $a_c$ là một phần tử của $x_c$, toàn ánh xạ vẫn affine trong đầu vào, với hệ số hiệu dụng bị ràng buộc tổng mỗi hàng bằng 1. NLinear không tự trở thành mạng phi tuyến chỉ vì có “normalization”.

**Không phải z-score.** Z-score dùng trung bình và độ lệch chuẩn ước lượng từ train; NLinear trừ giá trị cuối từng cửa sổ và không chia độ lệch chuẩn. Code có thể z-score dữ liệu trước rồi vẫn chạy NLinear: hai phép ở hai tầng khác nhau. `seq_last=x[:,-1:,:].detach()` giữ shape `[B,1,C]` cho broadcasting. `detach()` ngắt gradient qua đường mốc này; nó không xóa giá trị và không biến mốc thành số tương lai.

<aside class="slide-callout" aria-label="Phục vụ slide 5">

**🎤 PHỤC VỤ SLIDE 5 — Ba kiến trúc của họ LTSF-Linear**

**Cần hiểu:** Linear chiếu thời gian;DLinear tách lịch sử rồi chiếu song song;NLinear trừ/cộng mốc cuối.

**Nên nói:** “Ba mô hình khác ở cách xử lý lịch sử trước phép chiếu. Phần dư củaDLinear có thể chứa chu kỳ lẫn nhiễu.”

**Chỉ hình/bảng:** Hình2:chấm dưới lênchấm trên;vớiDLinear chỉ hai nhánh song song;vớiNLinear chỉ mốc cuối. **Điểm nhấn:** Sharing không là trộn biến.

**Tránh nói quá:** Không nói NLinear làz-score,hayresidual là mùa vụ thuần.

**Có thể được hỏi:** Có học tương quan chéo biến không? **Trả lời có căn cứ:** PDFtr4 ghi dùng chung trọng số nhưng không mô hình hóa spatial correlations;codeindividual=False áp riêng từngkênh.

[Mở hướng dẫn luyện nói slide 5](#slide-5).

</aside>

<details><summary>Kiểm toán suy diễn: giả định và loại phát biểu</summary>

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

</details>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Vì sao cuối chuỗi sau trừ bằng0 mà dự báo không bắt buộc0?</summary>

Vì đó chỉ là một phần tử đầu vào. Các mốc trước có thể khác0,và lớp có nhiều trọng số cùng bias. Đầu ra phần chênh được học rồi cộng lại mức a,không phải lặp duy nhất số0.

</details>


<details class="self-check"><summary>Nếu x tăng thêm10 mà chỉ mốc cuối không tăng thì tính dịch mức còn đúng không?</summary>

Không. Chứng minh yêu cầu toàn cửa sổ,tính cả mốc cuối,được cộng cùng hằng số. Chỉ sửa một nhóm mốc làm thay đổi hình dạng tương đối nên không thuộc phép dịch cộng đồng đều đã chứng minh.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>



**Cần nắm trước khi đi tiếp:** Linear chiếu thời gian theo kênh;DLinear hai nhánh song song;NLinear trừ/cộngmốc. Côngthứcgốc khôngđánh số;code cóbias.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Linear chiếu thời gian theo kênh;DLinear hai nhánh song song;NLinear trừ/cộngmốc. Côngthứcgốc khôngđánh số;code cóbias.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Experiments sẽ kiểm tra;đại số đúng không tự chứngminh sai số thấp.



<!-- PAPER_PREV_NEXT:paper-baseline -->



</section>


<section class="paper-section reading-stop" id="paper-experiments" data-paper-id="paper-experiments">


## Experiments — Thực nghiệm


**Đang đọc: Experiments**

**Nguồn:** PDF AAAI2023, PDF trang5–6–7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-experiments`; mã này không phải số mục của tác giả.


Bài chuyển từ địnhnghĩa môhình sang kiểm chứng:thiếtlập→so sánh toànmôhình→phân tíchchẩnđoán. Bảng1–2đượcfloat lêntr4trướcheadingExperimentsởtr5; vị trítrang khôngbiếnchúng thànhphầnkhác của lập luận. Baheadingcon dướiđây là đúngcấpnguồn,không phải chương kiến thức tựđặt.



**Cần nắm trước khi đi tiếp:** Ba cấp thiếtlập/benchmark/chẩnđoán trảlời ba loại câu hỏi khácnhau.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Ba cấp thiếtlập/benchmark/chẩnđoán trảlời ba loại câu hỏi khácnhau.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Experimental Settings địnhnghĩa bộthử vàthướcđo.



<!-- PAPER_PREV_NEXT:paper-experiments -->



</section>


<section class="paper-section reading-stop" id="paper-settings" data-paper-id="paper-settings">


### Experimental Settings — Thiết lập thực nghiệm


**Đang đọc: Experiments → Experimental Settings**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-settings`; mã này không phải số mục của tác giả.


Theo đúngba nhãn đoạnDataset→Evaluationmetric→Comparedmethods: xácđịnh dữliệunào,đolỗira sao vàsovớiai,trướckhi nhìn sốthắng. Chi tiếtsplit/scalerđượcgiảithíchtừcode ngaycạnhmetric vàgắnnhãn nguồn bổsung.


<section class="paper-section reading-stop" id="paper-dataset" data-paper-id="paper-dataset">


#### Mốc đọc đoạn — Dataset.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → Experimental Settings → Dataset.**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-dataset`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Dataset. We conduct extensive experiments on nine”. Cột left.


**Vai trò trong lập luận:** Khóa mẫu benchmark và phân biệt mô tả với giao thức tạo cửa sổ.


Đoạn liệt kê9bộ đa biến; bốn ETT là bốn benchmark chứ không phải một. Bảng1 được float lên trang4 cho số mốc,số biến,tần suất. Số mốc không phải số cửa sổ huấn luyện: mỗi cửa sổ cần đủ L lịch sử vàTnhãn,và các cửa sổ chồng lấn.

Phải giữ cảnh báo ETTm: bảng in5min nhưng loader và nguồn bổ sung B.1 nói15phút. CùngT96 vì thế là4ngày ở ETTh,1ngày ở ETTm. PDF chính dẫn Appendix nhưng không chứa nó; dữ liệu chi tiết từ arXiv phải gắn nhãn phiên bản riêng,không gọi là trang tiếp theo của PDF này.


**Nối với đoạn trước:** Ba mô hình đã được định nghĩa,nhưng mạnh/yếu luôn phụ thuộc dữ liệu và đơn vị dự báo.


**Chuẩn bị cho đoạn sau:** Hai đoạn kế tiếp xác định metric và tập đối thủ.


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

![Bảng1 nguyên bản, trang4: thống kê dữ liệu; ETTm vẫn giữ5min nhưnguồn](assets/paper-table-1.png)

<aside class="slide-callout" aria-label="Phục vụ slide 7">

**🎤 PHỤC VỤ SLIDE 7 — Quy mô và đặc điểm của chín bộ dữ liệu**

**Cần hiểu:** Phân biệt mốc với cửa sổ,tần suất vớihorizon.

**Nên nói:** “Bảng gộp bốn bộETT thànhhai dòng;96bước tươngứng4ngày ởETTh nhưng1ngày ởETTm.”

**Chỉ hình/bảng:** CộtGranularity,Timesteps,Variates củaBảng1tr4. **Điểm nhấn:** ETTm15phút theoB.1v3vàcode.

**Tránh nói quá:** Không nóiBảng1gốc ghi15phút; nóin5phút.

**Có thể được hỏi:** Vìsao7dòng mà9bộ? **Trả lời có căn cứ:** Hai dòngETT mỗidòng chứa2bộ,cộng5bộcònlại thành9.

[Mở hướng dẫn luyện nói slide 7](#slide-7).

</aside>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Vì sao bảng chỉ7dòng mà nói9bộ?</summary>

ETTh1&ETTh2 được gộp một dòng,ETTm1&ETTm2 gộp một dòng; bốn bộETT cộng5bộkhác là9. Khi đếm36cấu hình,phải tách từng bộ rồi nhân4horizon.

</details>


<details class="self-check"><summary>Một dataset cóN mốc cóN mẫu không?</summary>

Không. Trên đoạn độc lập biên,stride1,cần đủ L+T nên có tối đa N−L−T+1mẫu. Chia thời gian và việc loader mượn ngữ cảnh trước biên còn thay sốcửa sổ; mẫu chồng lấn cũng không là đơn vị thống kê độc lập.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-metrics" data-paper-id="paper-metrics">


#### Mốc đọc đoạn — Evaluation metric.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → Experimental Settings → Evaluation metric.**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-metrics`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Evaluation metric. Following previous works (Zhou”. Cột left.


**Vai trò trong lập luận:** Xác định lỗi được tối ưu/so sánh và cách hiểu thang đo.


Paper dùng MSE vàMAE,cả hai thấp hơn là tốt hơn. Đoạn này chỉ nêu tên metric,còn công thức đầy đủ và các chiều trung bình được tài liệu học triển khai từ định nghĩa và code. Với test đa biến,mảng lỗi có trục cửa sổ,horizon,kênh; np.mean trung bình mọi phần tử trong cấu hình đang xét.

MAE lấy trị tuyệt đối,MSE bình phương nên lỗi lớn đóng góp mạnh hơn. Nếu dữ liệu được z-score bằng thống kê train,điểm số nằm trên thang chuẩn hóa,không trực tiếp làkWh hayđộC. Không so điểm0.4 của hai dataset như cùng độ khó,và không gọi giảmMSE là tăng accuracy theo điểm phần trăm.


**Nối với đoạn trước:** Mỗi phương pháp phải được chấm trên cùng loại dự báo và nhãn tương ứng.


**Chuẩn bị cho đoạn sau:** Đọc danh sách compared methods để giữ đúng tập mô hình trong từng phép min.


Đối với dự báo tương lai, chia theo thứ tự thời gian: train trước, validation sau để chọn mô hình, test cuối để ước lượng khả năng dùng về sau. Không xáo các cửa sổ đã chồng lấn rồi chia ngẫu nhiên, vì phần lịch sử/nhãn sát nhau có thể xuất hiện ở cả hai phía. Việc shuffle thứ tự **các batch train** sau khi chia đúng có thể hợp lệ; khác với đảo thời gian trong từng cửa sổ hoặc trộn biên train–test.

Code ETT dùng 12 tháng train, 4 tháng validation, 4 tháng test, mỗi tháng quy ước 30 ngày: ở ETTh là 8.640, 2.880, 2.880 mốc nhãn theo các mốc biên. Tổng phần dùng theo quy ước là 14.400 mốc, khác tổng 17.420 của file. Với ETTm, nhân các mốc biên này với 4. Loader custom dùng khoảng 70/10/20, phần lẻ do ép kiểu nguyên. Đừng nói paper có sẵn mọi con số giao thức này ở Bảng 1; đây là kiểm tra **code** và nguồn bổ sung. [Code `data_provider/data_loader.py`]

Validation/test có thể dùng $L$ mốc quá khứ trước biên để tạo cửa sổ đầu. Điều này hợp lệ nếu nhãn được chấm nằm trong đúng giai đoạn và lịch sử đã có ở thời điểm phát hành. Ví dụ test bắt đầu giờ 1000, lấy đầu vào 904–999 để dự báo 1000–1095 không “dùng train để chấm train”; nó mô phỏng dữ liệu sẵn có. Nguy cơ leakage nằm ở dùng nhãn tương lai, fit tiền xử lý trên tương lai hoặc chọn mô hình nhờ test.

##### Kiến thức mở rộng — Z-score chỉ fit trên train

Với kênh $c$, $N_{\mathrm{tr}}$ mốc train, scaler tính:

$$\mu_c=\frac1{N_{\mathrm{tr}}}\sum_{t\in\mathrm{train}}x_{t,c}$$

$$\sigma_c^2=\frac1{N_{\mathrm{tr}}}\sum_{t\in\mathrm{train}}(x_{t,c}-\mu_c)^2$$

$$z_{t,c}=\frac{x_{t,c}-\mu_c}{\sigma_c}$$

Đây là diễn giải StandardScaler trong code, không phải một công thức đánh số paper. Nếu train `[10,12,14]`, trung bình 12, phương sai $8/3$, độ lệch chuẩn khoảng 1.633. Giá trị test 16 được biến thành $(16-12)/1.633\approx2.449$, dùng **cùng** thống kê. Nếu đưa 16 vào tính trung bình trước, mô hình đã được biết một phần phân phối tương lai. Với kênh hằng, sklearn có xử lý scale để tránh chia 0; không tự áp công thức chia 0.

##### Kiến thức mở rộng — MAE và MSE đang trung bình qua đâu

Với $N_w$ cửa sổ test, $T$ horizon, $C$ biến và lỗi $e_{n,h,c}=\widehat Y_{n,h,c}-Y_{n,h,c}$:

$$\operatorname{MAE}=\frac1{N_wTC}\sum_{n=1}^{N_w}\sum_{h=1}^{T}\sum_{c=1}^{C}|e_{n,h,c}|$$

$$\operatorname{MSE}=\frac1{N_wTC}\sum_{n=1}^{N_w}\sum_{h=1}^{T}\sum_{c=1}^{C}e_{n,h,c}^2$$

Code `np.mean` trên toàn mảng dự báo–nhãn tương ứng lấy trung bình các trục này trong cấu hình multivariate. Nếu `features=MS`, code chọn kênh mục tiêu cuối; không được mặc định mọi lệnh chạy chấm toàn $C$. Batch huấn luyện thay $N_w$ bằng $B$ và tối ưu MSE; test tổng hợp mọi cửa sổ được loader giữ lại. Một thời điểm thực có thể là nhãn của nhiều cửa sổ/horizon khác nhau, nên đây là lỗi theo **các tình huống phát dự báo**, không nhất thiết mỗi timestamp chỉ được chấm một lần.

Ví dụ tự tạo: hai bước, hai kênh, một cửa sổ, lỗi `[1,-1;2,-4]`. Có 4 ô. MAE $=(1+1+2+4)/4=2$; MSE $=(1+1+4+16)/4=5.5$. Nếu lỗi ban đầu `[1,1,1,1]`, MAE=MSE=1; thay lỗi cuối thành 5 thì MAE=2, MSE=7. Một lỗi lớn làm MSE đổi mạnh hơn. **MAE** có đơn vị của giá trị được chấm; **MSE** có đơn vị bình phương. Trên dữ liệu z-score, chúng là lỗi trên thang chuẩn hóa, không tự là độ C, kWh hay phần trăm. Không so trực tiếp 0.4 ở Traffic với 0.4 ở ILI như cùng mức khó.

##### Kiến thức mở rộng — Những điều kiện so sánh cần giữ bên cạnh kết quả

Các horizon chính là 96/192/336/720, riêng ILI 24/36/48/60. Thiết lập thường được dẫn cho Bảng 2 là họ tuyến tính $L=336$, Transformer $L=96$, ILI có thiết lập riêng. **PDF AAAI không mô tả đầy đủ mặc định này ngay Bảng 2**; nguồn phụ lục/code phải được ghi riêng. Cùng horizon và cùng split chưa đồng nghĩa cùng lượng lịch sử hay cùng budget tuning. Thay $L$ có thể tăng thông tin cho Linear; Hình 4 cung cấp phép kiểm tra độ nhạy, nhưng không biến Bảng 2 thành đối chứng giữ cố định mọi yếu tố.

Theo chú thích Bảng 2, Linear/NLinear/DLinear, Pyraformer và Repeat có dấu sao là nhóm Zeng triển khai; FEDformer, Autoformer, Informer lấy kết quả từ công trình FEDformer. Không mô tả như cả tám đều được chạy lại trong một harness. Code local `exp_main.py` còn tính và in test loss mỗi epoch, trong khi early stopping chọn theo validation; dòng code đó không tự chứng minh tác giả đã dùng test để chọn, nhưng là điểm cần quản lý khi tái lập để người chạy không nhìn test rồi chỉnh mô hình.

<aside class="slide-callout" aria-label="Phục vụ slide 8">

**🎤 PHỤC VỤ SLIDE 8 — Quy trình đánh giá và ý nghĩa của sai số**

**Cần hiểu:** Chuẩn hóafittrain,MAE/MSEtrungbình theo cửa sổ,horizon,kênh;L cóthểkhác.

**Nên nói:** “Ta chia dữ liệu theo thời gian và dùng thống kêtrain để chuẩn hóa. MSE nhạy với lỗi lớn hơnMAE.”

**Chỉ hình/bảng:** Vạch chia và độ lệch dọc trongHình3; không khẳng địnhTdo caption/lờivănmâu thuẫn. **Điểm nhấn:** Cùnghorizon không có nghĩa cùnglook-back.

**Tránh nói quá:** Không nói tám mô hình cùng chạy lại mọi điều kiện.

**Có thể được hỏi:** Thôngtin lịch tươnglai cóleakage? **Trả lời có căn cứ:** Giờ/thứđãbiếttrước khác sốđotươnglai;model không được đọcgroundtruth tươnglai như đặc trưng.

[Mở hướng dẫn luyện nói slide 8](#slide-8).

</aside>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Tại sao lỗi [1,1,1,5] cóMAE2 nhưngMSE7?</summary>

Tổng tuyệt đối là8 chia4 thành2;tổng bình phương1+1+1+25=28 chia4 thành7. Một lỗi5 đóng góp25 vàoMSE; đó là lý do hai metric có thể xếp hạng mô hình khác nhau.

</details>


<details class="self-check"><summary>MAE²≤MSE kiểm được điều gì?</summary>

Khi cùng tập lỗi và cùng trọng số trung bình,phương sai của |e| khôngâm nên bình phương trung bình không lớn hơn trung bình bình phương. Nếu cặp số vi phạm mạnh,cần nghi vấn bảng/giao thức; bất đẳng thức không tự cho số thay thế đúng.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-methods" data-paper-id="paper-methods">


#### Mốc đọc đoạn — Compared methods.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → Experimental Settings → Compared methods.**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-methods`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “We include four recent Transformer-based methods:”. Cột left.


**Vai trò trong lập luận:** Định nghĩa nhóm đối chứng chính và vai trò persistence.


Bốn Transformer là FEDformer bảnFourier,Autoformer,Informer,Pyraformer. Thêm Repeat lặp giá trị cuối cho mọi bước,không học tham số. Cùng3Linear tạo8phương pháp trong Bảng2. Repeat kiểm liệu việc học thực sự hơn một dự báo giữ nguyên mức gần nhất bao nhiêu.

Chú thích Bảng2 cho biết Linear,NLinear,DLinear,Pyraformer,Repeat được tác giả triển khai; ba cộtTransformer khác lấy từ FEDformer. Đây là điều kiện quan trọng của bằng chứng,không được kể như tất cả chạy lại trong cùngharness. LogTrans xuất hiện Hình1 nhưng không thuộc bốn cộtTransformer ở bảnAAAI này.


**Nối với đoạn trước:** Metric đã xác định; một phát biểu 'thắng Transformer' còn cần biết so với mô hình nào.


**Chuẩn bị cho đoạn sau:** Sang quantitative results,giữ rõ metric,min theo họ và nguồn các cột.


**Đối chứng trong đoạn này:** bốn Transformer là FEDformer(Fourier),Autoformer,Informer,Pyraformer, cộng persistence **Closest Repeat**. Cộng ba môhìnhLinear thành8phươngpháp trongBảng2AAAI. Repeat lấy số cuối mỗi biến và phát lại cho cảT,hữu ích khi đoán thay đổi còn tệ hơn giữ nguyên; nó không cần optimizer. [Cơ chế bốn kiến trúc đã học ở phần trước](#paper-decoders). Việc tác giả chuyển từ chọnmetric sang chọncomparator nhắc rằng một điểmMSE không có ý nghĩa nếu không biết so với ai.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Repeat không học thì có đáng so không?</summary>

Có. Nó là mốc persistence cho biết chuỗi khó hơn việc giữ mức cuối bao nhiêu. Trên một số chuỗi nhiều nhiễu,baseline này rất mạnh; bỏ nó có thể làm mô hình phức tạp trông tốt hơn thực tế.

</details>


<details class="self-check"><summary>Kết quả ba cột lấy từ FEDformer có làm nghiên cứu vô giá trị không?</summary>

Không tự động. Chúng vẫn là dữ liệu so sánh công bố,nhưng giới hạn khả năng khẳng định kiểm soát cùng môi trường và tuning. Cần nêu nguồn,kèm yêu cầu chạy đồng nhất nếu muốn cô lập tác động kiến trúc chặt hơn.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>



**Cần nắm trước khi đi tiếp:** Đọc sốmốcvàtần suất,lấytrainfitnormalization,chấmMAE/MSEđúngcáctrục;giữ khácbiệtLvànguồncomparator.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Đọc sốmốcvàtần suất,lấytrainfitnormalization,chấmMAE/MSEđúngcáctrục;giữ khácbiệtLvànguồncomparator.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Comparison mới là nơi đọc kếtquảđịnhlượng.



<!-- PAPER_PREV_NEXT:paper-settings -->



</section>


<section class="paper-section reading-stop" id="paper-comparison" data-paper-id="paper-comparison">


### Comparison with Transformers — So sánh với Transformer


**Đang đọc: Experiments → Comparison with Transformers**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-comparison`; mã này không phải số mục của tác giả.


Tácgiả tách quantitative vàqualitative:điểm tổnghợp trảlờichấtlượngtrên tậpchấm,còn đườngdựbáo minh họa một trườnghợp cụthể. Khônghoánđổivaitròhaiphần vì một hình đẹp khôngđạidiện chotoànbenchmark.


<section class="paper-section reading-stop" id="paper-quantitative" data-paper-id="paper-quantitative">


#### Mốc đọc đoạn — Quantitative results.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → Comparison with Transformers → Quantitative results.**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-quantitative`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Quantitative results. In Table 2, we extensively evaluate”. Cột left.


**Vai trò trong lập luận:** Nối bảng sai số với kết luận đúng đối chứng và đúng mẫu số.


Bảng2 nằm trang4 vì float; lời diễn giải trang5 cho rằng họtuyến tính cạnh tranh mạnh vàRepeat đáng chú ý trênExchange. Muốn kiểm lời tác giả,đếm từng dataset×horizon,giữMSE vàMAE riêng,rồi chọn min3Linear vàmin4Transformer nếu đang phát biểu theo họ. Theo ôMSE in,có35/36hàng tuyến tính thấp hơn; ILI24 là ngoại lệ.

Traffic96 giảm từ0.587 củaFEDformer xuống0.410 là30.15% với mẫu số0.587. Exchange720 DLinear0.643 soFEDformer1.195 giảm46.19%. Không nói mọiLinear thắng: Repeat0.823 còn tốt hơnLinear0.964 vàNLinear1.033 trênExchange720. Riêng ôPyraformer ILI24 cần cảnh báoMSE/MAE bất nhất nội tại,chưa có artifact để sửa.


**Nối với đoạn trước:** Đã có dữ liệu,metric và nhómmôhình; giờ mới xem kết quả tổng thể.


**Chuẩn bị cho đoạn sau:** Quan sát một ví dụ dạng sóng để hiểu điểm số che điều gì,nhưng không thay bảng tổng thể.


Đơn vị đếm là **một bộ dữ liệu × một horizon**: $9\times4=36$, không phải 36 lần chạy độc lập. Tại mỗi hàng lấy MSE nhỏ nhất trong ba Linear và MSE nhỏ nhất trong bốn Transformer. Từ các ô in trong bảng có **35 hàng bên tuyến tính nhỏ hơn**, một hàng ngược lại: ILI horizon 24. Đây là phép đếm bổ sung từ bảng, không trích nguyên câu “35/36” của tác giả.

| Cấu hình | Linear | NLinear | DLinear | FEDformer | Autoformer | Informer | Pyraformer | Repeat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Traffic, T=96 | 0.410 | 0.410 | 0.410 | 0.587 | 0.613 | 0.719 | 2.085 | 2.723 |
| Exchange, T=720 | 0.964 | 1.033 | 0.643 | 1.195 | 1.447 | 2.478 | 1.943 | 0.823 |
| ILI, T=24 | 1.947 | 1.683 | 2.215 | 3.228 | 3.483 | 5.764 | 1.420 | 6.587 |

Các số là MSE test **được công bố**, không phải kết quả huấn luyện mới của bộ tài liệu. Bảng đầy đủ được chép theo ô trong evidence và có trong HTML. Bảng chính còn MAE, nên một “thắng” phải nói thước đo nào. ILI/Pyraformer có MAE 2.012 cùng MSE 1.420; cặp này đáng thận trọng vì trên cùng tập phần tử luôn có $\mathrm{MAE}^2\le\mathrm{MSE}$, trong khi $2.012^2>1.420$. Có khả năng lỗi bảng hoặc giao thức báo cáo; **chưa có dữ liệu dự báo gốc để sửa**, vì vậy phép đếm 35/36 vẫn được gọi là đếm các ô MSE **in trong bảng**, không xác nhận ô đó đúng thực nghiệm.

**Suy luận bổ sung về bất đẳng thức:** lấy $a_i=|e_i|$, trung bình bình phương trừ bình phương trung bình là phương sai của $a_i$, luôn không âm. Vì thế $\mathrm{MSE}-\mathrm{MAE}^2\ge0$ khi cả hai trung bình cùng các phần tử. Đây là kiểm tra nội tại, không đủ tìm ra số thay thế. Không âm thầm “sửa” MSE Pyraformer để làm tròn câu chuyện.

Một cặp khác cũng cần đối chiếu: **Pyraformer, Exchange T96: MSE0.376 và MAE1.105**, trong khi $1.105^2=1.221025>0.376$. Hai cặp bất nhất được nhìn trực tiếp trên trang bảng. Chưa có predictions hoặc đính chính xác định số đúng; chỉ ghi nghi vấn về tính nhất quán nếu cùng support/aggregation, không tự chẩn đoán nguyên nhân hay xóa ngoại lệ ILI.

##### Kiến thức mở rộng — Phần trăm cải thiện phải có mẫu số

Gọi $E_{\mathrm{base}}$ là MSE mốc đối chứng, $E_{\mathrm{new}}$ là MSE mô hình đang xét. Phần trăm giảm lỗi:

$$I=100\frac{E_{\mathrm{base}}-E_{\mathrm{new}}}{E_{\mathrm{base}}}$$

Traffic 96: $(0.587-0.410)=0.177$; chia 0.587 rồi nhân 100 được **30.15%** so FEDformer. Exchange 720: $(1.195-0.643)/1.195\cdot100=46.19\%$. Đây là giảm **MSE**, không “độ chính xác tăng 46 điểm phần trăm”. Không chia cho số mô hình mới, vì sẽ trả lời câu hỏi khác.

ILI 24: tốt nhất tuyến tính NLinear 1.683 so FEDformer 3.228 giảm **47.86%**, làm tròn 48%, khớp cột IMP. Nhưng so Transformer tốt nhất in bảng, Pyraformer 1.420, tỷ lệ là $(1.420-1.683)/1.420\cdot100=\mathbf{-18.52\%}$: tức MSE cao hơn khoảng 18.52%. Vì thế không dùng IMP để chứng minh “thắng mọi Transformer mọi cấu hình”. Cột IMP và phép đếm best-of-family không phải cùng một quy tắc tự động ở mọi hàng.

Nhìn từng họ cũng quan trọng: Exchange 720, Repeat 0.823 đánh bại Linear 0.964 và NLinear 1.033, dù thua DLinear 0.643. ETTh2 720, Linear 0.698 và DLinear 0.605 thua FEDformer 0.463, còn NLinear 0.394 thắng. Kết luận phù hợp là **mô hình tốt nhất trong họ tuyến tính mạnh trên phần lớn các hàng công bố**, không phải mỗi thành viên luôn thắng. Chọn mô hình tốt nhất theo test hậu nghiệm là cách tóm tắt bảng, không phải một thuật toán triển khai được chọn bằng test; để dùng thật phải chọn bằng validation.

<!-- FULL_TABLE_2 -->

<aside class="slide-callout" aria-label="Phục vụ slide 9">

**🎤 PHỤC VỤ SLIDE 9 — Kết quả so sánh các phương pháp trong bài báo**

**Cần hiểu:** 35/36là minMSE theo từnghọ từ cácôin;phầntrăm cần nêu mốc.

**Nên nói:** “Mô hình tốt nhất tronghọLinear thắng ở35trên36hàngMSE côngbố. Traffic96giảm khoảng30%soFEDformer;ILI24làngoạilệtheosốin.”

**Chỉ hình/bảng:** Bảng2tr4,ba cộttuyến tính và bốn cộtTransformer;ôPyraformerILI24. **Điểm nhấn:** Hai cặpPyraformer cóbấtnhấtMSE/MAE,nênkhông xác nhậnmọi ô thựcnghiệm.

**Tránh nói quá:** Không nói mọiLinearđềuthắng hayaccuracytăng30điểmphầntrăm.

**Có thể được hỏi:** IMP48%ILI24soai? **Trả lời có căn cứ:** SoFEDformer3.228vớiNLinear1.683giảm47.86%;soPyraformer1.420thìMSEcao hơn18.52%.

[Mở hướng dẫn luyện nói slide 9](#slide-9).

</aside>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Vì sao cộtIMP48% củaILI24 không chứng minh thắngTransformer tốt nhất?</summary>

NLinear1.683 giảm khoảng47.86% soFEDformer3.228,nhưng Pyraformer cóMSE1.420 inbảng. So với số1.420,MSE tuyến tính cao hơn18.52%. Cần nêu mốcso,không dùngIMP như phépmin4Transformer tự động.

</details>


<details class="self-check"><summary>Chọn min theo test có phải cách chọnmôhình để triểnkhai?</summary>

Không. Ở đây chỉ tóm tắt một bảng công bố hậu nghiệm. Khi triểnkhai,cần chọn biến thể vàsiêutham số bằngvalidation rồi giữtest để báocáo cuối; không chọn theo test rồi coi đó là ước lượng không thiên lệch.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-qualitative" data-paper-id="paper-qualitative">


#### Mốc đọc đoạn — Qualitative results.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → Comparison with Transformers → Qualitative results.**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-qualitative`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Qualitative results. As shown in Figure 3, we plot”. Cột left → right.


**Vai trò trong lập luận:** Đọc mức nền,biên độ và phát hiện bất nhất chú thích.


Hình3 minh họa Electricity Sequence1951,Variate36 trong PDF này. Nhìn vạch chia lịch sử/tương lai,rồi tại cùngx xem khoảng cách dọc dự báo–groundtruth. DLinear bám mức nền/biên độ tốt hơn các đườngđối chứng trong ví dụ chọn; đó không phải mọi cửa sổ,kênh haydataset.

Lời văn nhắc ba dataset nhưng bảnAAAI chỉ giữ mộtpanel; caption ghiL96,T192 còn đoạnvăn ghiT336. Không lấy một số làmđúng bằngđoán. Khi thuyếttrình cóthể tránh nêuT củahình,chỉ nói vùngdựbáo sauvạch và giữ cảnhbáo trong đối chiếu. Bảng2 vẫn là bằngchứng tổnghợp cần đọc cạnh hình.


**Nối với đoạn trước:** Sai số tổng hợp cho mức tốt/xấu nhưng chưa cho thấy dạng dự báo cụ thể.


**Chuẩn bị cho đoạn sau:** Hình4 chuyển từ ví dụ đầu ra sang phép thử có chủ đích về chiều dài lịch sử.


![Hình 3 gốc: một ví dụ Electricity và các đường dự báo](assets/zeng-figure-3.png)

Đường đỏ sẫm là ground truth, các màu khác là dự báo; vạch đứt phân cách lịch sử và đoạn dự báo. Trục dọc là giá trị trên thang chuẩn hóa; so khoảng cách dọc tại cùng vị trí thời gian. Ví dụ này cho thấy DLinear bám mức nền/biên độ tốt hơn các đường Transformer được vẽ trong trường hợp chọn. Nó không chứng minh mọi kênh/cửa sổ đều thế. Bảng 2 mới là phép tổng hợp nhiều tình huống. [PDF tr. 5]

Nguồn tự mâu thuẫn: chú thích Hình 3 ghi $L=96,T=192$; đoạn qualitative results ghi output horizon 336. Không tự chọn một số làm chân lý. Khi nói trước lớp có thể dùng “sau vạch là vùng dự báo trong ví dụ Electricity” và tránh nêu $T$ của hình. Lời văn còn nhắc “three selected time series datasets” nhưng hình trong PDF chỉ một panel Electricity; không tự vẽ thêm hai panel rồi gọi hình gốc.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Nếu một hìnhforecast đẹp thì đã đủ chứngminh môhình tốt hơn chưa?</summary>

Chưa. Mộtcửasổ cóthể đượcchọn vì dễnhìn hoặc đặcbiệt. Cần metric tổnghợp trên test và giao thức chọnvídụ; hình hữuích để hiểu hànhvi,mức vàbiênđộ chứ không thay thốngkê.

</details>


<details class="self-check"><summary>Có nên sửa captionT192 thànhT336 theo lời văn không?</summary>

Không khi thiếu mã/artifact vẽhình. Hai phần nguồn mâu thuẫn; nhiệm vụ đọc phải ghi lại sự khôngthốngnhất,không tự chữa bằngsuyđoán hoặc nhập hình3panel của phiênbảnarXiv vào bảnAAAI.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>



**Cần nắm trước khi đi tiếp:** Bảng2tổnghợp36cấuhình;hình3chỉminhhọa. Best-of-familykhônglàmọiLinearđềuthắng.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Bảng2tổnghợp36cấuhình;hình3chỉminhhọa. Best-of-familykhônglàmọiLinearđềuthắng.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** More Analyses kiểm tra những cách giải thích khảdĩ cho kếtquả.



<!-- PAPER_PREV_NEXT:paper-comparison -->



</section>


<section class="paper-section reading-stop" id="paper-analyses" data-paper-id="paper-analyses">


### More Analyses on Transformer-Based Solutions — Phân tích sâu các giải pháp Transformer


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions**

**Nguồn:** PDF AAAI2023, PDF trang5–6–7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-analyses`; mã này không phải số mục của tác giả.


Từ “môhình nào lỗi thấp” chuyển sang “thiếtkế đang khai thác gì”. **Ablation** là đổi/bỏthànhphần trongmộtthiếtlập để quan sátchênhlệch;phépđổiL,lịch sửgần/xa,shuffle vàcắttrainlà nhữngchẩnđoánkhácnhau,khôngđều côlập duy nhấtmộtnguyênnhân. Theo bảycâuhỏiđậm-nghiêng đúngthứtựnguồn.


<section class="paper-section reading-stop" id="paper-long-input" data-paper-id="paper-long-input">


#### Mốc đọc đoạn — Can existing LTSF-Transformers extract temporal relations well from longer input sequences?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → Can existing LTSF-Transformers extract temporal relations well from longer input sequences?**

**Nguồn:** PDF AAAI2023, PDF trang5. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-long-input`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Can existing LTSF-Transformers extract temporal rela-”. Cột right.


**Vai trò trong lập luận:** Kiểm mô hình có tận dụng thêm lịch sử khi Tgiữ cố định không.


Tác giả đổiL từ24đến720 để dựbáo cùngT720trênElectricity; hình4 nằmtrang6. Trụcngang làlịch sử,không làhorizon. Bađườngtuyếntính giảm nhìnchung,cònTransformer khácnhau: cóđườngdaođộng,gầnổnđịnh hoặcxấuđi. Cần theo từngkýhiệu vàgiữ cùngT khi so.

Kết quả phùhợp nghi vấn các cấu hìnhTransformer chưa khai thác tốt lịch sử dài; 'overfit nhiễu' là diễn giải tác giả,chưa lànguyênnhân được xácđịnh duynhất. Cũng không suy Linear luônhưởnglợi tăngL: phần mởrộngarXiv có phảnvídụExchange. Đây là kếtluận mộtbộ,cấuhình vàphạmvi L cụthể.


**Nối với đoạn trước:** Kết quả tổng thể đặt câu hỏi môhình có thật dùngđược quan hệ xa như kỳvọng không.


**Chuẩn bị cho đoạn sau:** Đổi vịtrí lịch sử màgiữ cùngL trong Bảng3 để hỏi vai trò của độgần.


![Hình 4 gốc: MSE theo look-back trên Electricity với T cố định 720](assets/zeng-figure-4.png)

Trục ngang là **L**: 24,48,72,96,120,144,168,192,336,504,672,720 giờ quá khứ. Trục dọc là MSE; thấp hơn tốt hơn. Mọi điểm đều có **T=720 giờ** = 30 ngày tương lai. Thay L=24 thành 720 nghĩa cung cấp một ngày thành 30 ngày lịch sử, không đổi bài toán thành dự báo xa hơn. [PDF tr. 5–6, Hình 4]

Ba đường Linear, NLinear, DLinear dùng dấu thoi và giảm nhìn chung khi tăng lịch sử; có đoạn gần phẳng nên không biến quan sát thành quy luật giảm nghiêm ngặt ở từng mốc. Informer có tam giác xanh đậm, đường cuối cao hơn đầu. Autoformer dao động, FEDformer gần ổn định qua nhiều mốc; không nói cả bốn Transformer đều tăng đơn điệu. Đường vanilla Transformer cũng có trong hình dù không là cột Bảng 2. Không ghép tám đường hình thành tám phương pháp Bảng 2 vì thành phần khác.

Các mốc L ở trục ngang có khoảng cách số học không đều nhưng vị trí nhãn gần như cách đều; đừng suy hệ số góc vật lý từ độ nghiêng pixel. Không có bảng số gốc kèm hình trong PDF, nên chỉ đọc xu hướng và điểm x theo nhãn, không dựng CSV MSE từ đoán các điểm ảnh. Điều được kiểm tra là khả năng tận dụng thêm lịch sử trong **Electricity, T720, các cấu hình khảo sát**. Đường lỗi giảm có thể phù hợp với học chu kỳ/trend; không chứng minh mô hình đã tìm ra quy luật nhân quả.

<aside class="slide-callout" aria-label="Phục vụ slide 10">

**🎤 PHỤC VỤ SLIDE 10 — Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn?**

**Cần hiểu:** ĐổiL trong khi giữT720trênElectricity;không đọc dốcpixel như tốcđộ cải thiện mỗi giờ.

**Nên nói:** “Ởđây luôn dự báo30ngày tiếp. Tácgiảchỉtănglịch sử từ1đến30ngày. Bađườngdấuthoi giảmnhìnchung.”

**Chỉ hình/bảng:** CaptionT720,trụcL,trụcMSE,ba dấuthoi và tamgiácxanhđậmInformer ởHình4tr6. **Điểm nhấn:** Giới hạn một dataset và các cấu hình được kiểm.

**Tránh nói quá:** Không nói mọiTransformerđềutăngđơnđiệu hayL dàiluôntốt.

**Có thể được hỏi:** Tănglook-backcóphảidựbáoxa hơn? **Trả lời có căn cứ:** Không.Tlàđộdàitươnglai,đượcgiữcốđịnh;Lchỉlàlượnglịch sử.

[Mở hướng dẫn luyện nói slide 10](#slide-10).

</aside>


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>L24→720 có nghĩa dựbáo1ngày→30ngày không?</summary>

Không. TrongHình4,T luôn720giờ=30ngày. L24→720 chỉ đổi quákhứ được nhìn từ1ngày thành30ngày. L vàT làhai lựa chọn khácnhau.

</details>


<details class="self-check"><summary>Tại sao không đọc hệsốgóc từđộ nghiêng pixel củaHình4?</summary>

Các nhãnL có khoảngcách sốhọc khôngđều nhưng được bốtrí gầnđều trênhình. Nên đọc xu hướng theo các mốc thật,không lấy slopepixel làm mức giảmMSE mỗi giờ hoặc tự dựng bảngsố chưa có.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-close-far" data-paper-id="paper-close-far">


#### Mốc đọc đoạn — What can be learned for long-term forecasting?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → What can be learned for long-term forecasting?**

**Nguồn:** PDF AAAI2023, PDF trang5–6. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5). Mã điều hướng của tài liệu học: `paper-close-far`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “What can be learned for long-term forecasting?”. Cột right → page 6 left.


**Vai trò trong lập luận:** Kiểm lịch sử gần/xa và giảthuyết đặc tính ổn định.


Close lấy96mốc sátđích,Far lấy96mốc ngaytrước đoạnClose;cùng dựbáo tươnglai720mốc. Electricity/FEDformer0.251→0.265 chochênhlệch khônglớn; Traffic/Autoformer0.677→0.675 thậmchí tốt hơn nhẹ. Đoạn bắtđầu sauHình3 vàbảng3 ởtrang5,tiếp bên dướiHình4 trang6.

Tácgiả diễn giải dựbáoxa cóthể phụthuộc trend/chu kỳ hơn daođộng gầnsát. Nhưng haiđoạn liềnnhau cóthể vẫn chứamẫu giốngnhau; phép thử này không nói mọi dữliệu gầnnất vôích. Giữđích cốđịnh khác hẳn dịch cảđích sangquákhứ;khi trìnhbày phải chỉ đúng bađoạn Far–Close–future.


**Nối với đoạn trước:** KéoL thay cả lượngthôngtin lẫnsố mốc; tácgiả thử đổi khoảng lịch sử với cùngđộdài.


**Chuẩn bị cho đoạn sau:** Bảng4 thử độ cầnthiết của các khối kiếntrúc thay vì vịtrí đầu vào.


Giữ tương lai cần dự báo 720 bước; lấy một đoạn L96 ngay trước tương lai là Close, hoặc 96 bước ngay trước đoạn đó là Far. Cùng độ dài, khác vị trí lịch sử. Electricity/FEDformer: 0.251 → 0.265; Autoformer: 0.255 → 0.287. Traffic/FEDformer: 0.631 → 0.645; Autoformer: 0.677 → 0.675. [PDF tr. 5–6]

Khoảng cách lỗi gần–xa nhỏ cho các mô hình/dữ liệu đang xét phù hợp giả thuyết mô hình dùng đặc tính tương đối ổn định, như chu kỳ, hơn động lực rất gần thời điểm phát. Nhưng Traffic/Autoformer còn cải thiện rất nhẹ; không nói mọi mô hình đều xấu đi. Hai đoạn liền nhau có thể có mẫu giống nhau, và đây không phải mọi khoảng cách quá khứ. Phép thử không chứng minh dữ liệu mới nhất vô dụng hay L96 luôn đủ.

![Bảng3 gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-3.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Far có phải dựbáo một tươnglai khác Close không?</summary>

Không. Đích720bước được giữ nguyên,chỉ đoạn96bước đầu vào bị lùi. Nếu đổi luônđích thìkhông còn phép thử độgần mô tả trongBảng3.

</details>


<details class="self-check"><summary>ChênhMSE nhỏ có chứngminh môhình chỉ học chu kỳ không?</summary>

Không. Nó phùhợp giảthuyết sửdụng đặc tính ổnđịnh,nhưng nhiềucơchế khác cóthể tạo độnhạy nhỏ. Cần thêm đối chứng vàartifact để xácđịnh thôngtin môhình dùng,không đoán từ một bảnggần–xa.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-simplification" data-paper-id="paper-simplification">


#### Mốc đọc đoạn — Are the self-attention scheme effective for LTSF?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → Are the self-attention scheme effective for LTSF?**

**Nguồn:** PDF AAAI2023, PDF trang6. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6). Mã điều hướng của tài liệu học: `paper-simplification`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Are the self-attention scheme effective for LTSF?”. Cột left.


**Vai trò trong lập luận:** Kiểm chuỗi rútgọn Informer và giới hạn cô lập nguyênnhân.


Bảng4 đi qua Informer→Att.-Linear→Embed+Linear→Linear. VớiExchange96,cácMSE là0.847→1.003→0.173→0.084: điểmcuối tốthơn nhiều nhưng bướcđầu xấuđi. Vìvậy câu tronglời văn hàmý tốtdần cầnđược hạnchế bằngô số,không nói mọibước đều cải thiện.

Phép rútgọn thay dunglượng,đường tốiưu vàcác khốiphụ; nó tạo đối chứng mạnh chotính cầnthiết của kiếntrúc đangxét nhưng không côlập riêngattention lànguồn gây lỗi. Cũng không nhậpLinear0.084 ởbảng4 với0.082 ởbảng2 thànhcùng mộtrun; mỗi bảng thuộc thiếtlập/thửnghiệm riêng.


**Nối với đoạn trước:** Nếu môhình phứctạp không tận dụng thêm lịch sử,cần thử bỏ/thay từng nhómthiếtkế.


**Chuẩn bị cho đoạn sau:** Bảng5 tácđộng lên thứtự dữliệu để đo độnhạy khácnhau giữa môhình.


Tác giả thay attention bằng linear (`Att.-Linear`), rồi bỏ các khối phụ giữ `Embed + Linear`, cuối cùng còn `Linear`. Exchange T96: **0.847 → 1.003 → 0.173 → 0.084**. Bước đầu **xấu hơn**, nên câu “càng bỏ khối thì từng bước đều tốt hơn” sai ngay hàng này. ETTh1 T96: **0.865 → 0.613 → 0.454 → 0.400**. [PDF tr. 6]

So điểm cuối và đầu cho thấy kiến trúc đơn giản cạnh tranh mạnh trong phép thử này. Nhiều khối bị đổi cùng lúc làm thay đổi dung lượng, đường tối ưu, embedding; không cô lập attention như một nguyên nhân duy nhất. Cũng không trộn Linear 0.084 của Bảng 4 với 0.082 của Bảng 2 thành một lần chạy; chúng thuộc các phép thử khác nhau.

![Bảng4 gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-4.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Tại sao Att.-Linear xấu hơn nhưng Linear cuối tốt hơn không mâu thuẫn?</summary>

Cácbước thay các thànhphần khácnhau,cónhững tươngtác giữa embedding,khối phụ và tốiưu. Hiệuứng của một thayđổi không cộng độc lập; rútgọn dần không bảođảm đườngMSE đơnđiệu.

</details>


<details class="self-check"><summary>Bảng4 có chứngminh mọiattention là dưthừa không?</summary>

Không. Nó khảo sát cácbiếnthể củaInformer trên hai bộ vàcác horizon nêu trongbảng. Không bao phủ mọi attention,đầu vào,đặc trưng ngoại sinh hoặc môhình thờiđiểm khác.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-order" data-paper-id="paper-order">


#### Mốc đọc đoạn — Can existing LTSF-Transformers preserve temporal order well?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → Can existing LTSF-Transformers preserve temporal order well?**

**Nguồn:** PDF AAAI2023, PDF trang6. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6). Mã điều hướng của tài liệu học: `paper-order`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Can existing LTSF-Transformers preserve temporal or-”. Cột left → right.


**Vai trò trong lập luận:** Đo độnhạy khi phá thứtự và giữ khácbiệt Exchange/ETTh1.


Shuf hoánvị toàncửa sổ,Half-Ex đổihainửa trước embedding. Bảng5 trang7 báoExchange vàETTh1. Exchange96: Linear0.080→0.133 tăng66.25%,cònFEDformer0.161→0.160 thayđổirấtít. Điều đóchođộnhạy khácnhau trongphép thử,không phảiđo lượng thôngtin thời gian bằngbit.

ETTh1 lại làmAutoformer/FEDformer xấuđinhiều khiShuffle,cho thấy temporalbias cótác dụng trênchuỗi cómẫurõ. Đừng bỏđoạn này đểgiữ câu chuyện 'Transformer khônghọc thứtự'. Một sốAverageDrop nhấtlàInformer khôngkhớp ôin; dùng ôcụthể đãđối chiếu thay vìgán mức trungbình cóvấnđề thành giátrịxácnhận.


**Nối với đoạn trước:** Rútgọn khốixửlý chưa trựctiếp hỏi môhình dùng vịtrí đầu vào mạnhđếnđâu.


**Chuẩn bị cho đoạn sau:** Thửbỏ loạiembedding đểxem cácthiếtkế dựa vào vịtrí/lịch ra sao.


`Shuf.` hoán vị toàn cửa sổ, `Half-Ex.` đổi hai nửa; thao tác trên đầu vào thô trước embedding. Chú thích nói chạy năm lần. Exchange T96: Linear **0.080 → 0.133** khi shuffle, tăng $(0.133-0.080)/0.080\cdot100=66.25\%$; FEDformer **0.161 → 0.160**, Autoformer **0.152 → 0.158**, Informer **0.952 → 1.004**. Tức “Transformer không đổi” là mô tả tương đối, không phải mọi ô hoàn toàn bằng nhau. [PDF tr. 6–7]

Trên ETTh1, shuffle làm FEDformer và Autoformer xấu đi nhiều: trung bình tăng in bảng lần lượt **73.28%**, **56.91%**; Linear **81.06%**. Điều này rất quan trọng: cơ chế có temporal bias vẫn phản ứng với việc phá thứ tự trên chuỗi có mẫu rõ. Không bỏ bằng chứng ETTh1 chỉ vì nó làm câu chuyện “Transformer không học thứ tự” kém đơn giản.

Hàng Average Drop phải đọc theo trung bình các horizon/thiết lập chứ không lấy 27.26% của Linear Exchange làm mức tăng ở T96; riêng T96 là 66.25%. Một số average/sign của Informer không khớp phép tính đơn giản từ các ô làm tròn; giữ số in như nguồn và không dùng chúng làm lời thoại định lượng đã xác nhận. Phép shuffle thay nhiều tính chất đầu vào, có thể tạo input ngoài phân phối; nó đo độ nhạy, không trực tiếp đo lượng “thông tin thứ tự” theo đơn vị bit, cũng không chứng minh cấu trúc nào thật sự hiểu thời gian.

![Bảng5 gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-5.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Môhình ít đổiMSE khiShuffle có chứngminh hoàn toàn không dùng thứtự không?</summary>

Không. Mức nhạy còntùy dữliệu,mask,đườngthôngtin khác vàShift do hoánvị. Kếtquả phùhợp việc dùngít một số quan hệ thứtự nhưng không xácđịnh toàn bộ cơchế hoặc chứngminh tínhbấtbiến của mạng.

</details>


<details class="self-check"><summary>Tăng66.25% củaLinear Exchange96 có phải AverageDrop27.26% không?</summary>

Không. 66.25% tính riêng(0.133−0.080)/0.080;27.26% là hàngtổnghợp qua horizon được in. Phải giữ mẫu số,phạmvi và cảnhbáo những hàngtrungbình khôngkhớp số côngbố.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-embedding-ablation" data-paper-id="paper-embedding-ablation">


#### Mốc đọc đoạn — How effective are different embedding strategies?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → How effective are different embedding strategies?**

**Nguồn:** PDF AAAI2023, PDF trang6. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6). Mã điều hướng của tài liệu học: `paper-embedding-ablation`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “How effective are different embedding strategies?”. Cột right.


**Vai trò trong lập luận:** Kiểm vai trò vịtrí vàtimestamp theo từngkiếntrúc.


Bảng6 trang7 dùngTraffic,L96,bốnhorizon. InformerT96 tăngMSE0.719→1.035 khi bỏpositional,và0.754 khi bỏtemporal. Autoformer/FEDformer không phảnứng giốnghệt; một số cấu hình bỏpositional còn tốthơn,do chúng còn cơ chế phânrã,tươngquan hoặcmiềntầnsố.

Không lấycộtAll củaBảng6 làm nguyêncột ởBảng2: FEDformer0.597 khác0.587 vàAutoformer0.629 khác0.613 ởT96. Bảngchính khớp cấu hìnhkhôngpositional ởnhiều hàng. Bài học là mộtthànhphần cógiátrị phụthuộc kiếntrúc vàgiao thức,không phải positional luônhại hoặc timestamp luônđủ.


**Nối với đoạn trước:** Shuffle phá nhiều quan hệ; ablationembedding nhắm cụthể cách cấp thôngtin thời gian.


**Chuẩn bị cho đoạn sau:** Từthiếtkế,đổi sang giải thích khảdĩ về lượngdữliệu huấnluyện.


Traffic, L96, horizon 96/192/336/720. Tại T96, Informer đầy đủ **0.719**; bỏ positional **1.035**; bỏ temporal **0.754**; bỏ cả hai **1.038**. Có ích rõ trong cấu hình này. [PDF tr. 7]

FEDformer T96: `All` **0.597**, bỏ positional **0.587**; Autoformer **0.629 → 0.613**. Hai kiến trúc có cơ chế thời gian khác nên không bắt buộc cần cùng mã vị trí cố định. Bỏ temporal ở Autoformer có thể làm lỗi tăng hơn, ví dụ T720 từ **0.638** lên **0.769**, bỏ cả hai **1.300**. Phân biệt thứ tự cục bộ với lịch toàn cục giúp hiểu vì sao bỏ một loại không tương đương bỏ tất cả thời gian.

Điểm `All` FEDformer/Autoformer không đồng nhất cột Bảng 2; bảng chính khớp cấu hình không positional của chúng ở nhiều hàng. Không kể một con số từ bảng này như baseline gốc của bảng kia. Thí nghiệm ablation hỗ trợ giá trị một thành phần **trong kiến trúc và giao thức này**, không cho phép so “0.597 vs 0.587” rồi tuyên bố positional embedding luôn có hại.

![Bảng6 gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-6.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Bỏpositional khỏiFEDformer làmMSE thấp hơn có phủnhận vai trò thời gian không?</summary>

Không. FEDformer còn những thiênkiến thời gian và khốimiền tầnsố. Thínghiệm chỉ cho biết loại mãvịtrí cốđịnh thêmvào không cólợi trong cấu hình đó,không xóa mọi thôngtin thứtự/lịch khỏi môhình.

</details>


<details class="self-check"><summary>Vì sao phải nêuL96 khiđọc bảngnày?</summary>

Nó là điều kiện vào của phépablation. Hiệuứng bỏembedding cóthể đổi theochiềudài cửa sổ; không lấyđiểmL96 làm kếtluận vềmọiL hoặc so trực tiếp vớiLinear ởL336 mà khôngnêu khác biệt.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-data-size" data-paper-id="paper-data-size">


#### Mốc đọc đoạn — Is training data size a limiting factor for existing LTSF-Transformers?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → Is training data size a limiting factor for existing LTSF-Transformers?**

**Nguồn:** PDF AAAI2023, PDF trang6–7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6). Mã điều hướng của tài liệu học: `paper-data-size`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Is training data size a limiting factor for existing LTSF-”. Cột right → page 7 left.


**Vai trò trong lập luận:** Kiểm một lời giảithích vềquymôtrain nhưng giữ nhiễu phânphối.


TrênTraffic,tậpOri khoảng70% của17.544giờ được so vớiShort8.760giờ,một năm. Bảng7 choFEDformer thường tốt hơnởShort: T96 từ0.587 xuống0.568. Autoformer cóngoại lệT192 từ0.616 lên0.621,không phải mọiôđều giảm.

Tácgiả không kếtluận nênluôndùng ít dữliệu. Cắtthời gian vừa đổi sốmốc vừa đổi mẫuchukỳ,độgần và phânphối,như diễn giải vềnămtròn trongpaper. Dođó kếtquả thách thức lời giảithích đơn giản 'thiếudữliệu là lýdo duynhất',không phủ nhận khả năngscale lớn hoặc pretraining của những môhình khác.


**Nối với đoạn trước:** Transformer cóthể cần nhiềudữliệu hơn; tácgiả thử xem thêmphần dữliệu hiệncó cóđanggiúp không.


**Chuẩn bị cho đoạn sau:** Cuối cùngđọc chi phí đo thực đểso với các lập luận Big-O.


Traffic, train gốc khoảng $17\,544\cdot0.7$ giờ so train Short **8.760 giờ**, tròn một năm. FEDformer ở T96: **0.587 → 0.568**; T192 **0.604 → 0.584**; T336 **0.621 → 0.601**; T720 **0.626 → 0.608**. Autoformer T96 **0.613 → 0.594**, nhưng T192 **0.616 → 0.621** xấu hơn. [PDF tr. 6–7]

Kết quả bác bỏ lời giải thích đơn giản rằng chỉ cần nhiều hơn dữ liệu hiện có sẽ tự giải quyết vấn đề, trong phép thử này. Nó không chứng minh càng ít dữ liệu càng tốt, hay scale lớn không giúp mô hình mới. Cắt thời gian đồng thời đổi độ tròn chu kỳ năm, độ gần giai đoạn kiểm thử và phân phối mẫu; tác giả nêu khả năng dữ liệu tròn năm có đặc tính rõ hơn. Đây là **diễn giải**, chưa có đối chứng đủ cô lập lượng dữ liệu khỏi các yếu tố đó.

![Bảng7 gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-7.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Short tốt hơn có nghĩa dùng nhiều dữliệu gâyoverfit chắcchắn không?</summary>

Không xácđịnh duynhất được nguyênnhân. Short khác cả khoảngthời gian,cấu trúc chu kỳ vàphânphối. Muốn tách riêng lượngdữliệu cần thiết kế kiểmsoát các yếu tố này vàbáo độbiếnthiên.

</details>


<details class="self-check"><summary>Bảng7 cóbác bỏ việcTransformer hiệnđại cóthể scale tốt không?</summary>

Không. Nó chỉ so hai độdài train của cácmôhình vàdataset đangkhảo sát. Không kiểmscale tiền huấn luyện,thêmchuỗikhác hay nhữngthiếtkế sau2023.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-efficiency" data-paper-id="paper-efficiency">


#### Mốc đọc đoạn — Is efficiency really a top-level priority?

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Experiments → More Analyses on Transformer-Based Solutions → Is efficiency really a top-level priority?**

**Nguồn:** PDF AAAI2023, PDF trang7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7). Mã điều hướng của tài liệu học: `paper-efficiency`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Is efficiency really a top-level priority?”. Cột left → right.


**Vai trò trong lập luận:** Đối chiếu tham số/MACs/thời gian/bộnhớ và phạmvi đo.


Bảng8 giữElectricity,L96,T720,trênTitanXp; thời gian trung bình5lần. DLinear139.7Ktham số,0.4ms soFEDformer20.68M,40.5ms. Đọcđủcảcột: Pyraformer241.4Mtham số nhưng3.4ms,cho thấy tham số không tự xếphạngđộtrễ.

Big-O đếm cách tài nguyên tăng theo kíchthước với giả định giữcác chiều khác. GPU còn phụthuộc kernels,songsong,batch,truyền dữliệu vàkhốiphụ. Vìvậy kếtquả làchi phí suy luận của harness này,không phải tốc độtrain,điện năng,CPU hayGPUtốithiểu. Tham sốDLinear khớp2T(L+1) trongcode cóbias,khác công thức bỏbias ởnguồn bổsung.


**Nối với đoạn trước:** Giảmchi phí attention lýthuyết làđộng cơ của nhiều baseline,cần xem lợiích khi chạy thật.


**Chuẩn bị cho đoạn sau:** ĐọcConclusion như tổnghợp bằngchứng cógiới hạn,không lời phủđịnh toànkiếntrúc.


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

![Bảng8 nguyên bản: MACs,tham số,inference time,memory và điềukiện đo](assets/paper-table-8.png)


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>40.5/0.4=101.25 có nên nói nhanh chínhxác101.25lần không?</summary>

Tỷlệ sốin làđúng nhưng thời gian đãlàmtròn vàphụthuộc phépđo. Nói0.4ms so40.5ms trongcấuhình đượcđo chínhxácvềphạmvi hơn một hệsố phổquát cho mọimáy vàbatch.

</details>


<details class="self-check"><summary>ĐườngtruyềnO(1) củaLinear có mâu thuẫn phépnhânO(BCTL) không?</summary>

Không. O(1) trongphần mởrộng nói sốtầng/cạnh từđầu vàotớiđầu ra; tổng sốphépnhân cộng vẫn tăng theo batch,kênh,T,L. Hai đại lượng đếmkhácnhau,không thaythế lẫnnhau.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>



**Cần nắm trước khi đi tiếp:** Bảynhóm phép thử có âm tính vàngoại lệ;L≠T,order khác timestampvàBigO khácmili giây.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Bảynhóm phép thử có âm tính vàngoại lệ;L≠T,order khác timestampvàBigO khácmili giây.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Conclusion tóm phạmviđược nguồn hỗtrợvàhướngmở.



<!-- PAPER_PREV_NEXT:paper-analyses -->



</section>


<section class="paper-section reading-stop" id="paper-conclusion" data-paper-id="paper-conclusion">


## Conclusion and Future Work — Kết luận và hướng tiếp theo


**Đang đọc: Conclusion and Future Work**

**Nguồn:** PDF AAAI2023, PDF trang7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7). Mã điều hướng của tài liệu học: `paper-conclusion`; mã này không phải số mục của tác giả.


<section class="paper-section reading-stop" id="paper-conclusion-statement" data-paper-id="paper-conclusion-statement">


#### Mốc đọc đoạn — Conclusion.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Conclusion and Future Work → Conclusion.**

**Nguồn:** PDF AAAI2023, PDF trang7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7). Mã điều hướng của tài liệu học: `paper-conclusion-statement`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Conclusion. This work questions the effectiveness of”. Cột right.


**Vai trò trong lập luận:** Khóa đónggóp đánhgiá và kếtluận hỗtrợ bởi benchmark.


Kếtluận của tácgiả nhấn côngtrình không chỉ đềxuấtLinear,mà đặt câu hỏi,đưa so sánh bấtngờ và khảo sát nhiều góc để xét lời hứa của LTSF-Transformers. BaselineDMS đơn giản mạnh làm cho đối chứng vàgiao thức trởthành phần trungtâm của đánhgiá kiếntrúc.

Cách diễnđạt sau khiđối chiếu nguồn là 'trên cácbenchmark vàcấuhình côngbố,họLinear làđối chứng rấtmạnh'. Giữngoại lệ,kháclook-back,nguồn kếtquả và lỗiôin cạnhphátbiểu đó. Không biến nghiêncứu2023 thành phán quyết cho tấtcảTransformer hiệnnay hoặccho mọitácvụ chuỗithờigian.


**Nối với đoạn trước:** Đã đọc cảsai số,phép chẩnđoán và chi phí,cầntrảlời lại câu hỏi mởđầu.


**Chuẩn bị cho đoạn sau:** Future work nói rõ giới hạn dunglượng và phần còn mở.





**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể giữ giátrị bài ngay khi phát hiện lỗi bảng không?</summary>

Có. Đối chứng đơn giản và nhiềuphépthử vẫn cógiátrị,nhưng mức kếtluận phải dựa trên số vàđiều kiện đọcđược. Ghi rõ lỗi,không làmtrơn câu chuyện,giúp tách đónggóp vững khỏi chi tiết chưa xácnhận.

</details>


<details class="self-check"><summary>Câu kết nào phùhợp để nói trước lớp?</summary>

'Các cấu hình được khảo sát cho thấy Linear DMS là đối chứng rấtmạnh; vìthế lợiích của kiếntrúc phức tạp cần được kiểm trên cùng giao thức.' Câu này giữ phát hiện thựcnghiệm mà không khẳngđịnh địnhlý mọimôhình.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<section class="paper-section reading-stop" id="paper-future-work" data-paper-id="paper-future-work">


#### Mốc đọc đoạn — Future work.

*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*


**Đang đọc: Conclusion and Future Work → Future work.**

**Nguồn:** PDF AAAI2023, PDF trang7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7). Mã điều hướng của tài liệu học: `paper-future-work`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Future work. LTSF-Linear has a limited model capacity,”. Cột right.


**Vai trò trong lập luận:** Nêu điểm dừng của tácgiả và mở câu hỏi thiết kế mới.


Tácgiả thừa nhận dunglượngLTSF-Linear hạnchế và xem nó như baseline dễdiễngiải; môhình mới,xửlýdữliệu vàbenchmark còn nhiều dưđịa. Một phép affine không tự biểu diễn quan hệ phi tuyến tùyý hoặc traođổi thôngtin giữakênh khi cấu hìnhđộc lập.

Đây là điểmchuyển phùhợp từpaper sang cảitiến của nhóm: giữ rõ cái gì doZeng đềxuất,cái gì làthiếtkế dựán vàđâu là kếtquả mới cầnlog riêng. Tên 'cải tiến' làmục tiêu,không tự chứngminh đã tốthơn; phải giữ ngoại lệ của thựcnghiệm nhóm khi kể tiếp.


**Nối với đoạn trước:** Một đối chứng mạnh không cónghĩa nó bao phủ mọiquanhệ mà dữliệu cóthểđòihỏi.


**Chuẩn bị cho đoạn sau:** Acknowledgments vàReferences làphầnnguồn/hànhchính; phụ lục arXiv nếuđọc tiếp phải gắn phiênbảnriêng.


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

**Chuyển sang phần nhóm khi thuyết trình**

Slide 1–10 giới thiệu công trình gốc; các hình ETTh2 do dự án dựng chỉ minh họa dữ liệu/cửa sổ. Slide 11 trở đi chuyển sang cải tiến của nhóm: sửa nhánh phần dư DLinear, gập theo chu kỳ 24 giờ, bổ sung ngữ cảnh/lượng hiệu chỉnh theo thiết kế nhóm và đánh giá riêng. Không nói Zeng đề xuất các mảnh cải tiến đó. Con số tham số 32.352 ở một nhánh L336→T96 có thể suy ra từ code gốc, nhưng hiệu quả phương án giảm tham số phải căn cứ log của nhóm, không mượn Bảng2 làm bằng chứng.

Các số demo ETTh2/Hà Nội/ablation/latency trong phần sau thuộc giao thức dự án. Bộ tài liệu này đọc để hiểu mạch và chuẩn bị đoạn nối, **không xác nhận đã chạy lại các log ấy**. Khi hết slide10 có thể nói: “Từ đối chứng mạnh và cấu trúc hai nhánh này, nhóm đặt câu hỏi liệu giảm chi phí của nhánh phần dư có giữ được chất lượng hay không. Phần sau là thiết kế và kết quả của nhóm.”

Không dùng hình dự báo tốt được chọn từ dự án để kết luận toàn test. Một demo minh họa cách mô hình hành xử, còn thống kê tổng hợp cần các cửa sổ/horizon và quy tắc chọn nhất quán. Tên “cải tiến” là mục tiêu thiết kế; nếu kết quả kém ở một bộ hoặc horizon, phải giữ ngoại lệ bên cạnh lợi ích tham số.


**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Thiếu dunglượng có nghĩa Linear sẽ luôn kém khi tăngdữliệu không?</summary>

Không. Nó giới hạn họhàm cóthểbiểudiễn,nhưng sai số tổngthể còn gồm độnhiễu vàước lượng. Môhình phứctạp chỉ hữuích khi dữliệu vàgiao thức cho phép học thêm cấu trúc cóích.

</details>


<details class="self-check"><summary>Có thể dùng Bảng2 chứngminh phươngán sửaDLinear của nhóm tốt hơn không?</summary>

Không. Bảng2 chấm cácmôhình của paper. Phươngán nhóm cần benchmark,split,baseline,metric vàlog riêng; chỉ cóthể dùngpaper làmđộngcơ và đối chứng thiết kế,chứ không mượn kếtquả như đãchấm môhìnhmới.

</details>



**Câu hỏi còn mở / nối tiếp:** Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.



</section>


<aside class="slide-callout" aria-label="Phục vụ slide 1">

**🎤 PHỤC VỤ SLIDE 1 — Dự báo chuỗi thời gian dài hạn**

**Cần hiểu:** Đây là câu hỏi thực nghiệm ở thời điểm công bố2023.

**Nên nói:** “Bài báo kiểm tra lợi thế của Transformer bằng một đối chứng tuyến tính cũng dự báo trực tiếp nhiều bước.”

**Chỉ hình/bảng:** Tên bài và thông tin tác giả ở trang1. **Điểm nhấn:** Đóng góp nằm ở cách kiểm tra và bằng chứng.

**Tránh nói quá:** Không nói mọi Transformer hiện nay đều thua.

**Có thể được hỏi:** Tác giả muốn thay mọi mô hình bằng Linear? **Trả lời có căn cứ:** Conclusion tr7 nói Linear là baseline và còn giới hạn dung lượng.

[Mở hướng dẫn luyện nói slide 1](#slide-1).

</aside>


**Cần nắm trước khi đi tiếp:** Baseline mạnhlà kếtluậnthựcnghiệm cóphạmvi;limitedcapacity làgiớihạntácgiảthừanhận;khôngsuyrộng mọiTransformerhiệnnay.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Baseline mạnhlà kếtluậnthựcnghiệm cóphạmvi;limitedcapacity làgiớihạntácgiảthừanhận;khôngsuyrộng mọiTransformerhiệnnay.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Đọc nhanh Acknowledgments rồiReferences;phụlục khácphiênbản nằm khu riêng.



<!-- PAPER_PREV_NEXT:paper-conclusion -->



</section>


<section class="paper-section reading-stop" id="paper-acknowledgments" data-paper-id="paper-acknowledgments">


## Acknowledgments — Lời cảm ơn


**Đang đọc: Acknowledgments**

**Nguồn:** PDF AAAI2023, PDF trang7. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7). Mã điều hướng của tài liệu học: `paper-acknowledgments`; mã này không phải số mục của tác giả.


Tác giả ghi nguồn hỗ trợ Alibaba Group và cảm ơn reviewer. Đây là thông tin bối cảnh tài trợ/đónggóp;không phải một thí nghiệm bổ sung,không xác nhận độc lập cáccon số. Đọc nhanh rồi chuyển References để nhận diện nền tảng và baseline.


**Cần nắm trước khi đi tiếp:** Thôngtin tài trợ/cảmơn khôngthay thếkiểmchứngkếtquả.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Thôngtin tài trợ/cảmơn khôngthay thếkiểmchứngkếtquả.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** References chỉ cách truy nềntảng/côngtrìnhđối chứng.



<!-- PAPER_PREV_NEXT:paper-acknowledgments -->



</section>


<section class="paper-section reading-stop" id="paper-references" data-paper-id="paper-references">


## References — Tài liệu tham khảo


**Đang đọc: References**

**Nguồn:** PDF AAAI2023, PDF trang8. [Mở PDF đúng trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=8). Mã điều hướng của tài liệu học: `paper-references`; mã này không phải số mục của tác giả.


**Đọc References theo vai trò, không đọc nối tiếp như nội dung phương pháp.** Ởtrang8,ARIMA/GBRT/RNN/CNN cungcấp bối cảnh lịch sử;Vaswani cungcấp attention;Informer/Autoformer/FEDformer/Pyraformer cungcấp cơ chế đốichứng;Chevillon/Taieb cungcấp bối cảnh direct/recursive. Không phải mọi tài liệu trong danh mục đều có cột được đánhgiá trongBảng2.

**Nên đọc tiếp theo câu hỏi còn vướng:** chưa hiểuQ,K,V→đọc§3.2 củaAttentionIsAllYouNeed;chưa hiểutemporalbias→đọc mô tảAuto-CorrelationcủaAutoformer;thắc mắcFourier→đọc phần thiết kếFEDformer. Để theo paperZeng trước hết chỉ cần hiểu cơ chế vừa đủ so sánh ở [phần kiến trúc](#paper-transformers). Không cần biến đường học thành một giáo trình Transformer mới.

**Điểm metadata cần biết:** danh mụcZeng dùng dạngXu etal. choAutoformer, nhưng metadata proceedings chính thức cóHaixuWu đứngđầu. Danhmục dưới đây lấy theo bản ghi đã xác minh, không chép máy móc mọi trường từReferences củaZeng.

1. Zeng, A., Chen, M., Zhang, L., & Xu, Q. (2023). *Are Transformers Effective for Time Series Forecasting?* Proceedings of the AAAI Conference on Artificial Intelligence,37(9),11121–11128. [Bản ghi DOI](https://doi.org/10.1609/aaai.v37i9.26317). Đây là phiên bản chính.
2. Zeng, A., Chen, M., Zhang, L., & Xu, Q. (2022). Cùng tên, **arXiv v3,17/08/2022**. [Bản v3](https://arxiv.org/abs/2205.13504v3). Chỉ dùng bổ sung có nhãn; cùng công trình, không đếm thành nghiên cứu độc lập thứ hai.
3. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. NeurIPS30. [Nguồn proceedings](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf). Dùng cho công thức attention và vị trí.
4. Zhou, H., Zhang, S., Peng, J., Zhang, S., Li, J., Xiong, H., & Zhang, W. (2021). *Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting*. AAAI35(12),11106–11115. [DOI](https://doi.org/10.1609/aaai.v35i12.17325). Dùng cho ProbSparse,distilling,decoder DMS.
5. Wu, H., Xu, J., Wang, J., & Long, M. (2021). *Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting*. NeurIPS34,22419–22430. [Nguồn proceedings](https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html). Dùng cho decomposition và auto-correlation. Metadata chính thức là Wu đứng đầu; không chép lại dạng Xu et al. bị rút gọn/khác trong danh mục paper Zeng như metadata chuẩn.
6. Zhou, T., Ma, Z., Wen, Q., Wang, X., Sun, L., & Jin, R. (2022). *FEDformer: Frequency Enhanced Decomposed Transformer for Long-term Series Forecasting*. PMLR162,27268–27286. [Nguồn PMLR](https://proceedings.mlr.press/v162/zhou22g.html). Dùng cho Fourier/phân rã, không nhập biến thể wavelet vào cột Fourier của Zeng.
7. Liu, S., Yu, H., Liao, C., Li, J., Lin, W., Liu, A.X., & Dustdar, S. (2022). *Pyraformer: Low-Complexity Pyramidal Attention for Long-Range Time Series Modeling and Forecasting*. ICLR2022. [Nguồn OpenReview](https://openreview.net/forum?id=0EXmFzUn5I). Dùng cho attention đa độ phân giải; nhận diện được bằng nguồn gốc dù script tra index không tìm thấy.
8. Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A.M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents*. [arXiv2609.00065](https://arxiv.org/abs/2609.00065). Nguồn quy trình công cụ, không là bằng chứng dự báo hay chứng nhận tài liệu đúng.

Danh sách trên có thể đọc offline; liên kết dùng để đối chiếu khi có mạng. Các trường BibTeX đầy đủ và nguồn metadata được giữ cùng gói. Không có tài liệu nền nào được dùng để thay bảng số của bản AAAI chính.


**Cần nắm trước khi đi tiếp:** Biếtnguồn nàophụcvụ kháinệm nào vàđọc tiếp cómụcđích;khôngđếm hai phiênbảnZeng thànhhai bằngchứngđộclập.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?</summary>

Biếtnguồn nàophụcvụ kháinệm nào vàđọc tiếp cómụcđích;khôngđếm hai phiênbảnZeng thànhhai bằngchứngđộclập.

</details>


<details class="self-check"><summary>Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?</summary>

Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.

</details>



**Câu hỏi còn mở / nối tiếp:** Nếu còn thiếu chi tiếtkernel/L/đơnbiến,đi phụlục bổsungv3 cónhãn rõ.



<!-- PAPER_PREV_NEXT:paper-references -->



</section>


<section id="phu-luc-bo-sung">

## Phụ lục bổ sung — nguồn arXiv:2205.13504v3

**Khu riêng,không nằm trong PDF AAAI8trang.** arXivv3ngày17/08/2022 có15trang vàLaTeXtruyđược. Bảng2v3cóthêmLogTrans,Hình3v3cóba panel;không dùng chúngghiđè bảng/hìnhAAAI. HeadingA,B,C,DvàB.1…dướiđây làsố trong bảnv3thực;khác vớimãđiềuhướngnội bộ. [Mở PDFv3trang9](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9).

</section>

<section class="paper-section reading-stop" id="app-a" data-paper-id="app-a">


## A. Related Work: Non-Transformer-Based TSF Solutions — Công trình liên quan: Các cách dự báo không dùng Transformer


**Đang đọc: Phụ lục arXivv3 → A. Related Work: Non-Transformer-Based TSF Solutions**

**Nguồn:** arXiv:2205.13504v3, PDF trang9. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9). Mã điều hướng của tài liệu học: `app-a`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “As a long-standing problem with a”. 


**Vì sao ở đây:** Phần chính chủ động tập trung Transformer để kiểm tra đối chứng DMS; mục A đưa lại bối cảnh các họ dự báo đã bị lược vì giới hạn trang. Nó giúp đọc đúng điều tác giả đang so sánh, thay vì tưởng dự báo chuỗi thời gian bắt đầu từ Transformer.

**Nối với phần trước:** Sau kết luận bài chính về vai trò của baseline tuyến tính, cần biết các lựa chọn truyền thống học điều gì và chiến lược đầu ra của chúng khác nhau ra sao.

**Tác giả đang lập luận:** ARIMA, làm trơn mũ và mô hình cấu trúc đưa giả định về động lực chuỗi; GBRT học từ đặc trưng thiết kế; RNN lưu lịch sử trong trạng thái còn CNN dùng bộ lọc cục bộ. Đây là phân loại cơ chế, không phải bảng thí nghiệm chứng minh một họ luôn hơn họ khác. Đoạn quy RNN thành IMS được đọc trong ngữ cảnh tác giả: RNN cũng có thể được thiết kế đầu ra nhiều bước, nên recursive/direct là lựa chọn dự báo chứ không tên kiến trúc.

**Đi tới phần sau:** Từ bối cảnh phương pháp, mục B chuyển sang dữ liệu và triển khai cụ thể; câu hỏi tiếp theo là những kết quả đang dựa trên chuỗi nào và cấu hình nào.


ARIMA dùng quan hệ giữa giá trị/sai số trễ cùng sai phân để xử lý chuỗi; exponential smoothing cập nhật mức/trend theo trung bình có trọng số ưu tiên dữ liệu gần; structural models mô tả các thành phần trạng thái. Phụ lục nêu chúng thường cần giả định/chuyên môn miền để xây dựng. GBRT học nhiều cây hồi quy nhưng người làm cần thiết kế biến đầu vào như lag, trung bình, lịch. RNN nén lịch sử qua trạng thái cập nhật theo thời gian; CNN dùng bộ lọc cục bộ chung để nhận mẫu. Đây là bối cảnh, không phải bảng benchmark kiểm đủ từng loại.

Điều cần giữ khi giải thích là **kiến trúc khác chiến lược đầu ra**: một RNN có thể xuất cả vector horizon bằng một head; do đó câu trong phụ lục quy RNN-based methods về IMS là mô tả các đối chứng tác giả đang nói đến, không định nghĩa mọi RNN. Tương tự một CNN có thể recursive hoặc direct tùy decoder. Bài học chung là muốn kết luận về kiến trúc phải kiểm soát chiến lược dự báo.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Mục A có chứng minh Linear vượt tất cả ARIMA/RNN/CNN không?</summary>

Không. Nó mô tả công trình nền; kết quả bảng chính chủ yếu đối chiếu các Transformer được chọn và Repeat. Không có bảng kiểm soát mọi thành viên các họ này ở mục A.

</details>


<details class="self-check"><summary>Có thể kết luận chỉ cần thấy RNN là biết mô hình dự báo recursive không?</summary>

Không. Cần xem decoder và mục tiêu huấn luyện. Một kiến trúc dùng recurrent state vẫn có thể xuất đồng thời vector nhiều bước; phát biểu trong mục A không là định lý loại trừ thiết kế đó.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-a -->



</section>


<section class="paper-section reading-stop" id="app-b" data-paper-id="app-b">


## B. Experimental Details — Chi tiết thực nghiệm


**Đang đọc: Phụ lục arXivv3 → B. Experimental Details**

**Nguồn:** arXiv:2205.13504v3, PDF trang9. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9). Mã điều hướng của tài liệu học: `app-b`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “We use nine wildly-used datasets”. 


**Vì sao ở đây:** Sau danh mục các họ dự báo, tác giả cần làm rõ cơ sở của phép so sánh: đặc trưng dữ liệu và cách hiện thực. Hai câu hỏi này được tách thành B.1 và B.2, không có đoạn lập luận riêng giữa tiêu đề B và B.1.

**Nối với phần trước:** Biết cơ chế mô hình mới cho biết thứ có thể học; chưa biết sai số có thể so sánh dưới điều kiện nào.

**Tác giả đang lập luận:** B.1 định nghĩa đối tượng quan sát, tần suất và nguồn dữ liệu. B.2 ghi nguồn code, kernel làm trơn, cách đếm tham số và look-back mặc định khác nhau giữa hai họ. Đọc hai mục cùng nhau mới tránh nhầm 96 bước luôn bằng 96 giờ hoặc mọi mô hình nhận cùng lượng lịch sử.

**Đi tới phần sau:** Cấu hình nền đã rõ thì mục C có thể kiểm tra xem kết luận giữ được khi chuyển đơn biến hoặc thay đổi chiều dài lịch sử không.


Mục này đặt bối cảnh cho các mục con ngay dưới:đọc headingcon theo nguồn để tách chi tiếtthiếtlập,phépthử vàdiễngiải;khôngtrộn cácphần vớiPDFchính.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>B có một đoạn mở đầu riêng cần đọc trước B.1 không?</summary>

Không. PDF chuyển thẳng từ tiêu đề B. Experimental Details sang B.1. Data Descriptions. Opening trong hồ sơ này trỏ tới đoạn đầu B.1 và được đánh dấu rõ.

</details>


<details class="self-check"><summary>Vì sao không thể lấy mọi thiết lập ở B áp vào mọi bảng của PDF AAAI?</summary>

Đây là phụ lục arXiv v3, có bảng và hình khác bản AAAI; từng phép bóc tách còn có thiết lập riêng. Chỉ dùng như nguồn bổ sung có nhãn, kiểm lại bảng hoặc hình đang nói.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-b -->



</section>


<section class="paper-section reading-stop" id="app-b1" data-paper-id="app-b1">


### B.1. Data Descriptions — Mô tả dữ liệu


**Đang đọc: Phụ lục arXivv3 → B.1. Data Descriptions**

**Nguồn:** arXiv:2205.13504v3, PDF trang9. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9). Mã điều hướng của tài liệu học: `app-b1`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “We use nine wildly-used datasets”. 


**Vì sao ở đây:** Muốn hiểu kết quả cần đổi các chỉ số bước thành đại lượng đo trong đời thực. Mục này giải thích chín bộ thực chất gồm bốn biến thể ETT và năm bộ còn lại, chứ không phải chín bài toán có cùng tần suất.

**Nối với phần trước:** Bảng thống kê trong bài chính cho kích thước; nó chưa đủ nói mỗi biến là gì và một bước kéo dài bao lâu.

**Tác giả đang lập luận:** ETTh ghi theo giờ; ETTm ghi mỗi 15 phút; mỗi bộ có 7 biến tải và nhiệt độ của máy biến áp. Traffic đo tỷ lệ chiếm dụng đường theo giờ; Electricity đo điện tiêu thụ của 321 khách hàng; tỷ giá có 8 biến theo ngày; Weather có 21 chỉ báo mỗi 10 phút; ILI theo tuần. Tần suất ETTm 15 phút ở đây mâu thuẫn với 5min trong bảng chính và C.2, vì vậy cần nêu đối chiếu thay vì âm thầm viết lại nguồn. Số mốc là chiều dài chuỗi, không phải số cửa sổ huấn luyện sau khi chọn L, T và cách chia tập.

**Đi tới phần sau:** Khi đã biết dữ liệu, B.2 trả lời mô hình được chạy với cách cài đặt và lượng lịch sử nào.


ETT ghi tải và nhiệt độ dầu từ hai máy biến áp, hai mức lấy mẫu; Electricity ghi321 khách hàng; Traffic là occupancy cảm biến đường cao tốc San Francisco; Weather ghi21 đại lượng ở Đức mỗi10phút; Exchange ghi tỷ giá8quốc gia; ILI giám sát theo tuần ở Mỹ. Những mô tả này giúp gắn tên bộ với đại lượng thật. Kích thước Bảng1 là benchmark được dùng, không chứng minh dữ liệu raw tải từ website ngày nay có đúng cùng số hàng.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Dự báo 96 bước ở ETTh và ETTm khác nhau bao lâu?</summary>

ETTh: 96 giờ = 4 ngày. Theo tần suất 15 phút của B.1 và dữ liệu, ETTm: 96×15 phút = 24 giờ = 1 ngày. Cần ghi nguồn 15 phút vì bảng chính in 5min.

</details>


<details class="self-check"><summary>Có 17.420 mốc thì có 17.420 mẫu học không?</summary>

Không. Với đoạn liên tục N mốc, stride 1 và nhãn T bước nằm trọn đoạn, số cửa sổ là N−L−T+1 nếu dương. Cách chia tập và cho phép dùng lịch sử sát biên còn ảnh hưởng số mẫu thực tế.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-b1 -->



</section>


<section class="paper-section reading-stop" id="app-b2" data-paper-id="app-b2">


### B.2. Implementation Details — Chi tiết triển khai


**Đang đọc: Phụ lục arXivv3 → B.2. Implementation Details**

**Nguồn:** arXiv:2205.13504v3, PDF trang9. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9). Mã điều hướng của tài liệu học: `app-b2`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “For existing Transformer-based TSF solutions:”. 


**Vì sao ở đây:** Tên kiến trúc chưa xác định toàn bộ phép thử. Mục B.2 cho biết nguồn hiện thực và lựa chọn cấu hình, giúp nhận ra kết quả không xuất phát từ một bộ code duy nhất được chạy với L giống nhau.

**Nối với phần trước:** B.1 cố định đơn vị dữ liệu; còn phải cố định phép xử lý và năng lực mô hình trước khi đọc số lỗi.

**Tác giả đang lập luận:** Autoformer, Informer và vanilla Transformer lấy triển khai từ công trình Autoformer; FEDformer và Pyraformer từ repo riêng. Kernel DLinear bằng 25, kế thừa Autoformer. Tác giả ghi TL cho Linear/NLinear và 2TL cho DLinear: đây là đếm trọng số bỏ bias; nn.Linear có bias cho số đầy đủ T(L+1) và 2T(L+1). Mặc định L=336 cho tuyến tính và L=96 cho Transformer được tác giả lý giải bằng thiếu khớp với lịch sử ngắn và quá khớp với lịch sử dài. Đó là so các cấu hình do tác giả chọn, không phải kiểm soát cùng lượng thông tin đầu vào.

**Đi tới phần sau:** Mục C sẽ thay đổi điều kiện bài toán để kiểm tra độ bền của kết luận, đặc biệt ảnh hưởng L vốn không đồng nhất trong phép so sánh chính.


B.1 ghi rõ ETTm **15-minute-level**, khớp loader; nhưng Bảng1v3 và C.2 lại ghi5phút. Không phải mọi chỗ của v3 đều đã sửa lỗi. B.2 xác định kernel DLinear25, nguồn triển khai Transformer từ Autoformer/FEDformer/Pyraformer và mặc định **L336 cho Linear, L96 cho Transformer**. Lý do tác giả đưa ra là Linear thiếu khớp khi lịch sử ngắn còn các Transformer khảo sát dễ overfit với lịch sử dài. Đây là lập luận chọn cấu hình mạnh theo họ, không phải mọi yếu tố được giữ nguyên.

B.2 đếm TL và2TL tham số, bỏ bias. [phần giải thích tương ứng](#paper-dlinear) đã cộng bias theo code để có139.680 ở L96,T720, phù hợp139.7K. Đường cong hiệu quả và công thức số tham số chỉ khớp khi cùng L,T,sharing và cách tính bias; không lấy số của slide nhóm L336,T96 so với Bảng8L96,T720 rồi quy chênh lệch cho cải tiến.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>DLinear có 139.7K tham số ở L=96, T=720 có khớp 2TL không?</summary>

2TL=138240 chỉ đếm trọng số. Thêm hai bias chiều T được 2×720×97=139680, xấp xỉ 139.7K. Đây là phép đối chiếu code và số học bổ sung; không gán công thức có bias cho nguyên văn tác giả.

</details>


<details class="self-check"><summary>L=336 và L=96 có nghĩa mọi thử nghiệm đều dùng đúng hai số đó không?</summary>

Không. B.2 gọi đó là mặc định; các phép sensitivity/ablation thay L và thiết lập riêng phải đọc theo caption, đặc biệt với ILI và phép đo chi phí.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-b2 -->



</section>


<section class="paper-section reading-stop" id="app-c" data-paper-id="app-c">


## C. Additional Comparison with Transformers — So sánh bổ sung với Transformer


**Đang đọc: Phụ lục arXivv3 → C. Additional Comparison with Transformers**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–11–12. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-c`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “We further compare LTSF-Linear with LTSF-Transformer”. 


**Vì sao ở đây:** Kết quả multivariate trong bài chính có thể phụ thuộc cách đặt bài toán và L. Mục C mở rộng theo hai trục: chỉ dự báo một biến, rồi thay lượng lịch sử trên nhiều benchmark.

**Nối với phần trước:** Mục B giải thích vì sao các họ nhận L khác nhau. Từ đó nảy sinh nhu cầu xem lợi thế có giữ khi thay điều kiện, thay vì chỉ tin một bảng tổng hợp.

**Tác giả đang lập luận:** C.1 dùng Bảng 9 cho dự báo đơn biến trên bốn bộ ETT. C.2 dùng Hình 6 để xem xu hướng lỗi theo L ở nhiều bộ và hai độ dài tương lai. Đây là hai câu hỏi khác nhau: giảm số biến đầu ra không đồng nghĩa tăng look-back. Các bảng và hình nổi ở trang 11–12 thuộc lập luận mục C dù vị trí bố cục không sát đoạn giải thích.

**Đi tới phần sau:** Sau kiểm tra phạm vi lợi thế, mục D quay vào chính LTSF-Linear để giải thích vì sao các biến thể và trọng số có hành vi quan sát được.


Mục này đặt bối cảnh cho các mục con ngay dưới:đọc headingcon theo nguồn để tách chi tiếtthiếtlập,phépthử vàdiễngiải;khôngtrộn cácphần vớiPDFchính.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>C có cùng Bảng 2 và tám phương pháp như PDF AAAI không?</summary>

Không. Phụ lục v3 có Bảng 9 đơn biến và thêm đối chứng LogTrans/FEDformer-w; bảng chính v3 cũng khác PDF dự án. Cần giữ nhãn phiên bản khi trích dẫn.

</details>


<details class="self-check"><summary>Bảng 9 đơn biến có thay được phép đếm 35/36 không?</summary>

Không. 35/36 là phép đếm riêng Bảng 2 đa biến của PDF AAAI với 9 bộ dữ liệu × 4 horizon. Bảng 9 là tập cấu hình và đối chứng khác.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-c -->



</section>


<section class="paper-section reading-stop" id="app-c1" data-paper-id="app-c1">


### C.1. Comparison of Univariate Forecasting — So sánh dự báo đơn biến


**Đang đọc: Phụ lục arXivv3 → C.1. Comparison of Univariate Forecasting**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–11. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-c1`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “We present the univariate forecasting results”. 


**Vì sao ở đây:** Một mô hình xử lý độc lập kênh có thể hưởng lợi từ cấu trúc bài toán. Tác giả kiểm tra dự báo đơn biến để xem lợi thế còn xuất hiện khi không còn cần dự báo nhiều biến cùng lúc.

**Nối với phần trước:** Kết quả chính là multivariate; chuyển sang một chuỗi mục tiêu kiểm tra một phạm vi khác, không tự chứng minh học tương quan chéo là thừa trong mọi dữ liệu.

**Tác giả đang lập luận:** Bảng 9 ở trang 11 gồm 4 bộ ETT × 4 horizon, với hai metric cho mỗi phương pháp. NLinear thường có lỗi thấp; tác giả liên hệ điều đó với shift trong histogram Hình 5. Cần đọc số thay vì chỉ nhìn chữ đậm: ETTh2, T=96 có NLinear 0.129 nhưng FEDformer-f 0.128; ETTh2, T=720 có NLinear 0.225 nhưng LogTrans 0.218. Có cả trường hợp bằng nhau như ETTm2, T=96 ở mức 0.063. Vì vậy câu mọi cấu hình đều thắng nghiêm ngặt không được bảng này hỗ trợ.

**Đi tới phần sau:** C.2 giữ cấu trúc dự báo nhưng thay L để trực tiếp trả lời lịch sử dài hơn có được tận dụng không.


Đơn biến khác thí nghiệm chính ở chỗ đầu vào/mục tiêu là một kênh ETT. Bảng9 so bốn bộ ETT và bốn horizon với Linear/NLinear/DLinear, FEDformer-f/FEDformer-w, Autoformer, Informer, LogTrans. NLinear đặc biệt mạnh ở nhiều hàng ETTh1/ETTh2, phù hợp động cơ sửa mức nền; nhưng cần đọc ô, không tin màu đậm thay số.

| Ví dụ từ Bảng9v3 | MSE NLinear | Mốc Transformer đáng chú ý | Cách đọc |
|---|---:|---|---|
| ETTh1, T96 | 0.053 | Autoformer0.071 | NLinear tốt hơn mốc này |
| ETTh2, T96 | 0.129 | FEDformer-f0.128 | NLinear hơi cao hơn, dù được in đậm |
| ETTh2, T720 | 0.225 | LogTrans0.218 | Không thắng mọi đối chứng |
| ETTm2, T96 | 0.063 | FEDformer-w0.063 | Hòa theo số làm tròn |
| ETTm2, T720 | 0.170 | LogTrans0.160 | Đối chứng thấp hơn |

![Nguồn bổ sung v3: Bảng9 đơn biến và Hình5 phân phối train/test](assets/arxiv-v3-table9.png)

Trong ảnh, đọc **Bảng9 theo từng hàng**, luôn giữ tên metric và horizon; phần dưới là histogram ở các kênh chọn. Tiêu đề metric của TeX có nhãn không nhất quán tại vài vị trí nên phải đối chiếu cặp số với PDF, không sao chép lỗi tiêu đề. Các ngoại lệ trên giới hạn câu “consistently outperform” theo hướng thắng nhiều trường hợp, không thắng nghiêm ngặt mọi ô. Không nhập kết quả đơn biến này vào đếm36hàng đa biến của bản AAAI.

**Đọc ảnhBảng9:** ảnh chỉbảngđơnbiến;histogram được đặtđúng [D.1](#app-d1),không coi vịtrífloat cùngtrang làcùngcâu hỏi.



**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Đơn biến ở đây có nghĩa là chỉ còn một mốc thời gian không?</summary>

Không. Vẫn có L mốc lịch sử và T mốc tương lai, nhưng chỉ một biến hoặc chuỗi mục tiêu; trục thời gian không bị loại bỏ.

</details>


<details class="self-check"><summary>NLinear có MSE thấp hơn Linear trên ETTh1 chứng minh phép trừ mốc cuối xử lý mọi shift không?</summary>

Không. Kết quả phù hợp giả thuyết giảm ảnh hưởng lệch mức ở các bộ được chọn. Shift còn có thể đổi phương sai, quan hệ động lực hoặc biến ngoại sinh mà phép dịch mức không giải quyết.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-c1 -->



</section>


<section class="paper-section reading-stop" id="app-c2" data-paper-id="app-c2">


### C.2. Comparison under Different Look-back Windows — So sánh với các cửa sổ lịch sử khác nhau


**Đang đọc: Phụ lục arXivv3 → C.2. Comparison under Different Look-back Windows**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–12. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-c2`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “In Figure 6, we provide the”. 


**Vì sao ở đây:** Hình 4 trong thân bài chỉ minh họa một số tình huống. Mục này mở rộng phép thử L trên nhiều benchmark để kiểm tra liệu xu hướng có đặc thù của ví dụ điện không.

**Nối với phần trước:** Sau C.1, đã biết lợi thế không chỉ gắn với cùng một dạng đầu ra; nay cần giữ horizon của từng panel và quan sát tác động riêng của look-back.

**Tác giả đang lập luận:** Hình 6 ở trang 12 có 16 panel: mỗi bộ hai horizon, trục ngang là L và trục dọc là MSE. Tuyến tính thường hưởng lợi từ L dài, nhiều Transformer dao động hoặc xấu đi; tỷ giá là ngoại lệ mà tác giả thừa nhận lịch sử dài không cải thiện rõ. Không đoán tọa độ điểm để tạo số liệu mới. Văn bản ETTm ghi 5 phút trái B.1 ghi 15 phút; ILI liệt kê 7 giá trị L nhưng 8 quy đổi năm, và horizon văn bản 26/208 trái nhãn hình 24/60. Các lỗi này cần được chỉ ra, không dùng làm ví dụ quy đổi.

**Đi tới phần sau:** Mục D chuyển từ quan sát bên ngoài sang phân tích chính mô hình tuyến tính: shift, đường truyền tín hiệu và đọc trọng số.


![Nguồn bổ sung v3: Hình6, MSE theo L cho từng dataset và horizon](assets/arxiv-v3-figure6.png)

Mỗi panel là **một dataset và một horizon cố định**; các đường đổi khi L thay. So trong panel để hỏi lịch sử dài có giúp; so hai panel cùng bộ để xem tác dụng phụ thuộc tầm dự báo. Hình mở rộng ETTh1/ETTh2/ETTm1/ETTm2/Traffic/Weather/Exchange/ILI, còn Electricity đã minh họa ở Hình4. Nhìn chung nhiều chuỗi tuyến tính hưởng lợi lịch sử dài, nhưng tác giả chỉ rõ **Exchange-Rate không cải thiện như vậy**, gán khả năng cho tỷ lệ tín hiệu/nhiễu thấp. Không bỏ phản ví dụ tỷ giá để kết luận tăng L luôn tốt cho Linear.

Cách tự đọc một panel: tìm tên dataset và T trên caption panel; tìm L trên trục ngang; xác định MSE thấp hơn; theo cùng một ký hiệu qua các L; sau đó mới so đường. Không đoán tọa độ y chính xác từ đường vẽ. Tác dụng của T thay đổi số nhãn và độ khó, khác thay L tăng thông tin lịch sử. C.2 có lỗi quy đổi ETTm dựa5phút và danh sách ILI7giá trịL nhưng8giá trịnăm; văn nói horizon26/208 trong khi panel ghi24/60. Tài liệu này dùng nhãn panel khi nói về hình, không coi các quy đổi sai là thiết lập đã xác nhận.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Trong một panel khi đi sang phải, mô hình dự báo xa hơn không?</summary>

Không. Horizon của panel giữ nguyên; đi sang phải là cấp thêm lịch sử L. Muốn so hai horizon phải chuyển sang panel khác và chú ý trục y có thể khác thang.

</details>


<details class="self-check"><summary>Tỷ giá không tốt lên với L dài có phủ định toàn bộ họ tuyến tính không?</summary>

Không. Nó giới hạn nhận định thêm lịch sử luôn tốt. Hiệu quả còn phụ thuộc thông tin dự báo trong chuỗi; học quan hệ thời gian không tạo được tín hiệu tương lai vốn yếu.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-c2 -->



</section>


<section class="paper-section reading-stop" id="app-d" data-paper-id="app-d">


## D. Ablation study on the LTSF-Linear — Phân tích bóc tách họ LTSF-Linear


**Đang đọc: Phụ lục arXivv3 → D. Ablation study on the LTSF-Linear**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–11–13. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-d`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “If we normalize the test data”. 


**Vì sao ở đây:** Các mục trước hỏi mô hình nào tốt hơn trong điều kiện nào. D quay lại baseline mới để hiểu hành vi: NLinear phản ứng với mức chuỗi, tuyến tính có đường truyền ngắn và trọng số cho thấy những mẫu gì.

**Nối với phần trước:** C đã đưa thêm bằng chứng so sánh, nhưng điểm MSE tự nó chưa giải thích được phép trừ mốc hoặc cách các hàng W sử dụng lịch sử.

**Tác giả đang lập luận:** D.1 giải động cơ NLinear bằng histogram và kết quả; D.2 liệt kê các đặc tính kiến trúc; D.3 trực quan hóa hai nhánh DLinear. Đây không phải một bộ phép thử nhân quả cho mọi thành phần. Phải phân biệt động cơ, tính chất toán của kiến trúc và bằng chứng thực nghiệm, thay vì coi ba thứ tương đương.

**Đi tới phần sau:** D.3 kết thúc bằng cách đọc trọng số; sau đó quay về giới hạn tổng thể: giải thích một baseline không có nghĩa đóng bài toán dự báo hoặc phủ định mọi Transformer.


Mục này đặt bối cảnh cho các mục con ngay dưới:đọc headingcon theo nguồn để tách chi tiếtthiếtlập,phépthử vàdiễngiải;khôngtrộn cácphần vớiPDFchính.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Mọi nội dung dưới nhãn Ablation đều là kiểm soát chỉ thay một biến không?</summary>

Không. D gồm động cơ chuẩn hóa, danh sách đặc tính và trực quan hóa. Chỉ gọi một phép thử là bóc tách thành phần khi thiết lập thực sự hỗ trợ cách hiểu chỉ thay một thành phần.

</details>


<details class="self-check"><summary>Vì sao opening của D trùng D.1?</summary>

PDF không có đoạn riêng giữa tiêu đề D và D.1. Hồ sơ giữ cấu trúc nguồn bằng cách đánh dấu opening thuộc hậu duệ D.1; không tạo một đoạn mở đầu giả.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-d -->



</section>


<section class="paper-section reading-stop" id="app-d1" data-paper-id="app-d1">


### D.1. Motivation of NLinear — Động cơ của NLinear


**Đang đọc: Phụ lục arXivv3 → D.1. Motivation of NLinear**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–11. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-d1`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “If we normalize the test data”. 


**Vì sao ở đây:** NLinear có cùng lớp tuyến tính với Linear nhưng thêm phép trừ và cộng mốc cuối. Tác giả cần giải thích vì sao thao tác này giúp ở một số bộ dữ liệu, trong khi ít tạo khác biệt ở bộ khác.

**Nối với phần trước:** Dự báo theo mức tuyệt đối có thể lệch khi trung bình test khác train. Chuẩn hóa bằng thống kê train không bắt buộc trung bình test bằng 0.

**Tác giả đang lập luận:** NLinear trừ mốc cuối trong mỗi cửa sổ, học độ lệch rồi cộng lại mốc đó. Hình 5 so histogram train/test ở các kênh được chọn: ETTh1, ETTh2 và ILI lệch phân bố rõ hơn Electricity. Bảng 2 và 9 cho bằng chứng sai số đi kèm. Các kết quả phù hợp giả thuyết giảm lệch mức, nhưng không chứng minh shift là nguyên nhân duy nhất. Phép dịch cố định toàn cửa sổ được khử chính xác; thay đổi phương sai hoặc động lực không được loại bỏ bằng đẳng thức đó.

**Đi tới phần sau:** D.2 chuyển từ lợi ích có điều kiện của NLinear sang các đặc tính kiến trúc chung của cả họ tuyến tính.


![Hình5v3:histogram bốn kênh được chọn,nguồn bổsungriêng](assets/arxiv-v3-figure5.png)

Hình5 ở ảnh Bảng9/Hình5 vẽ phân bố số điểm train/test tại các giá trị đã chuẩn hóa cho kênh chọn của ETTh1,ETTh2,Electricity,ILI. Trục ngang là giá trị, trục dọc đếm điểm theo bin; hai màu là hai giai đoạn. Nếu train z-score có mức quanh0, test có thể dịch sang vùng khác vì scaler train không ép trung bình test về0. ETTh1/ETTh2/ILI có dịch chuyển trong ví dụ; Electricity ít rõ hơn. Đọc histogram hỏi “mức test có rời train không?”, không đọc như đường giá trị theo thời gian.

Trừ số cuối giúp mô hình dự báo quanh mức đang thấy trong cửa sổ, rồi cộng mức đó trở lại. So NLinear với Linear và histogram làm động cơ thiết kế hợp lý; histogram một kênh không chứng minh quan hệ nhân quả rằng toàn bộ chênh MSE do mean shift. Dịch mức là điều [phần giải thích tương ứng](#paper-nlinear) chứng minh đại số được; giảm lỗi mọi dạng shift thì không.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Trừ mốc cuối có thay bước fit StandardScaler trên train không?</summary>

Không. Scaler dùng thống kê train cố định; NLinear đặt gốc cục bộ riêng cho mỗi cửa sổ rồi phục hồi mức. Đó là hai thao tác khác nhau.

</details>


<details class="self-check"><summary>Vì sao trung bình test vẫn khác 0 sau chuẩn hóa?</summary>

Vì dùng mean và std của train: trung bình test sau biến đổi là (mean_test−mean_train)/std_train. Nó chỉ bằng 0 nếu hai trung bình bằng nhau. Fit lại trên test để ép về 0 sẽ sử dụng thông tin tương lai.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-d1 -->



</section>


<section class="paper-section reading-stop" id="app-d2" data-paper-id="app-d2">


### D.2. The Features of LTSF-Linear — Các đặc tính của LTSF-Linear


**Đang đọc: Phụ lục arXivv3 → D.2. The Features of LTSF-Linear**

**Nguồn:** arXiv:2205.13504v3, PDF trang10. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-d2`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Although LTSF-Linear is simple, it has”. 


**Vì sao ở đây:** Sau lợi ích riêng của NLinear, tác giả nêu vì sao baseline đơn giản vẫn đáng dùng: đầu ra nhận trực tiếp lịch sử, ít tham số, có thể nhìn trọng số và ít thành phần kiến trúc.

**Nối với phần trước:** Số tầng ít không tự động đồng nghĩa với mô hình yếu. Cần xét đường truyền tín hiệu, chi phí và dung lượng cùng với kết quả dự báo.

**Tác giả đang lập luận:** Đường truyền tín hiệu tối đa O(1) là số cạnh hoặc tầng từ một mốc lịch sử tới đầu ra; nó không tăng theo L. Đây không phải chi phí tính toán O(1): phép chiếu dày cần O(BCTL), DLinear có hai nhánh. Bảng 8 đo hiệu năng thực tế dưới cấu hình và phần cứng cụ thể. Có thể đọc W không đồng nghĩa suy ra quan hệ nhân quả. Nhận định dễ sử dụng của tác giả cũng không loại bỏ việc chọn L, kernel và tham số huấn luyện.

**Đi tới phần sau:** D.3 minh họa việc đọc trọng số bằng heatmap: xác định trục, màu, nhánh và giới hạn của mẫu quan sát được.


Một phần tử lịch sử nối trực tiếp tới một phần tử tương lai qua một lớp: **maximum signal traversing path O(1)** đếm số tầng/đường nối, không nói chỉ tốn một phép tính cho mọi chiều. Mỗi dự báo vẫn cộng L tích, cả tensor cần cỡBCTL. Các đặc tính ít tham số, inference nhanh được đối chiếu Bảng8; “easy to use” nên hiểu ít khối/siêu tham số kiến trúc hơn, không có nghĩa bỏ validation hoặc không chọn L,learning rate,kernel.

Tính diễn giải ở đây là đọc ảnh hưởng theo vị trí lịch sử qua hệ số. Do các lag tương quan, hệ số lớn không tự chứng minh biến đó là nguyên nhân vật lý. Với DLinear, các cặp hai nhánh khác nhau còn có thể cho cùng ánh xạ hiệu dụng, nên việc diễn giải từng nhánh phải gắn với cách tham số hóa/khởi tạo.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Đường truyền O(1) có nghĩa dự báo 720 bước nhanh như 1 bước không?</summary>

Không. Chiều dài một đường không phải tổng số đường phải tính. Ma trận T×L có số phép nhân cộng tăng theo T và L; batch và số kênh còn làm tăng chi phí.

</details>


<details class="self-check"><summary>Ít tham số hơn có bảo đảm MSE thấp hơn không?</summary>

Không. Dung lượng nhỏ có thể giảm quá khớp nhưng cũng có thể gây thiếu khớp. MSE cần được đánh giá bằng thực nghiệm; số tham số chỉ là một đặc tính kiến trúc.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-d2 -->



</section>


<section class="paper-section reading-stop" id="app-d3" data-paper-id="app-d3">


### D.3. Interpretability of LTSF-Linear — Khả năng diễn giải của LTSF-Linear


**Đang đọc: Phụ lục arXivv3 → D.3. Interpretability of LTSF-Linear**

**Nguồn:** arXiv:2205.13504v3, PDF trang10–11–13. [Mở PDF đúng trang](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=10). Mã điều hướng của tài liệu học: `app-d3`; mã này không phải số mục của tác giả.


**Dấu nhận diện trong PDF:** “Because LTSF-Linear is a set of”. 


**Vì sao ở đây:** Nhận định diễn giải được ở D.2 cần một ví dụ cụ thể. Tác giả dùng trọng số DLinear để chỉ ra những mẫu lặp hoặc sự ưu tiên mốc gần trong lịch sử.

**Nối với phần trước:** Công thức cho biết W trộn thời gian; heatmap cho thấy sau huấn luyện những hàng và cột nào có hoa văn lặp hoặc trọng số lớn.

**Tác giả đang lập luận:** Hình 7 ở trang 13 có trục ngang là vị trí lịch sử L, trục dọc là vị trí đầu ra T, màu là trọng số; hai nhánh remainder và trend đi theo cặp. Tác giả khởi tạo trọng số 1/L để hình mượt, không giữ chúng bằng 1/L suốt huấn luyện. Trend của Exchange-Rate nhấn mạnh mốc gần; Traffic xuất hiện mẫu liên hệ nhịp ngày và tuần. Cần đọc nhãn từng panel: lời văn nói L=96, nhưng hàng ILI ghi In36. Hai nhánh có thể có trọng số khác nhau mà vẫn tạo cùng ánh xạ hiệu dụng; không đọc màu như chứng minh nhân quả hay bảo đảm dự báo đúng.

**Đi tới phần sau:** Kết thúc phụ lục, trở về luận điểm chính: baseline đơn giản là mốc đối chứng cần được kiểm tra nghiêm túc. Khả năng đọc W vẫn bị giới hạn bởi dữ liệu, cấu hình và năng lực biểu diễn.


![Nguồn bổ sung v3: Hình7, trọng số nhánh trend và remainder](assets/arxiv-v3-figure7.png)

Trục ngang là L vị trí lịch sử, trục dọc là T vị trí tương lai, màu biểu thị hệ số học được; hai nhánh phải đọc riêng theo tiêu đề. Tác giả cố định L96 và dùng khởi tạo **1/L thay cho random** để hoa văn dễ nhìn. Đây là thiết lập minh họa riêng, không suy ra mọi checkpoint chính được khởi tạo như thế.

Một hàng heatmap là cách tạo một horizon: nhân mỗi pixel-hệ-số với số lịch sử tương ứng rồi cộng. Một dải hệ số lặp qua các hàng có thể cho thấy mô hình dùng các lag cùng pha. Traffic theo giờ có24mốc/ngày,168mốc/tuần; các nhịp dải gắn với hai khoảng này là quan sát tác giả dùng để diễn giải tính chu kỳ. Exchange có hoa văn kém rõ, nhánh trend thiên về mốc gần hơn. Tuy vậy màu đẹp không phải bằng chứng mô hình học đúng cơ chế, và ảnh này không thay cho kiểm sai số. Đặc biệt hệ số trong nhánh trend tác động lên **m**, không trực tiếp lênx; muốn ảnh hưởng hiệu dụng của x phải tính cả bộ lọc M như [phần giải thích tương ứng](#paper-dlinear).

Phần phụ lục bổ sung được động cơ/thiết lập/mở rộng/diễn giải, đồng thời làm rõ ngoại lệ và lỗi nguồn. Chương này hoàn tất nội dung thực chất A–D truy được; các bất nhất còn tồn tại được ghi nhận thay vì hòa lẫn với bản AAAI.


**Cần nắm trước khi đi tiếp:** Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.



**Dừng lại tự kiểm tra**


<details class="self-check"><summary>Màu trên heatmap là giá trị chuỗi hay trọng số?</summary>

Là trọng số lớp tuyến tính tương ứng một vị trí lịch sử và một bước dự báo. Nó không phải nhiệt độ hoặc MSE; cần xem colorbar của từng panel.

</details>


<details class="self-check"><summary>Khởi tạo 1/L có nghĩa DLinear chỉ lấy trung bình không?</summary>

Không. 1/L là giá trị ban đầu trong phép trực quan hóa được mô tả; optimizer sau đó cập nhật trọng số. Heatmap hiển thị trọng số sau huấn luyện, khác nhau giữa các cấu hình.

</details>



**Câu hỏi còn mở / nối tiếp:** Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.



<!-- PAPER_PREV_NEXT:app-d3 -->



</section>


<section id="paper-title-context">

## Ngữ cảnh trình bày — không phải mục trong paper

<aside class="slide-callout" aria-label="Phục vụ slide 2">

**🎤 PHỤC VỤ SLIDE 2 — Thành viên nhóm**

**Cần hiểu:** Phân công nhóm không là đóng góp trong paper.

**Nên nói:** “Nhóm phân công phần phương pháp, thực nghiệm, dữ liệu mới và khả năng chạy lại như bảng thành viên.”

**Chỉ hình/bảng:** Bốn hàng trong slide2; không có hình/bảng paper tương ứng. **Điểm nhấn:** Giới thiệu ngắn rồi chuyển bài toán.

**Tránh nói quá:** Không gán công việc nhóm cho Zeng và cộng sự.

**Có thể được hỏi:** Hà Nội có phải benchmark gốc? **Trả lời có căn cứ:** Không. Dataset tr5 và Bảng1 tr4 không có Hà Nội; đây là phần nhóm.

[Mở hướng dẫn luyện nói slide 2](#slide-2).

</aside>

</section>

<section id="ban-do-slide">

## Bản đồ hai chiều: paper ↔ phần học ↔ slide

Tên tiếngAnh là tênnguồn;mãneo là mã tài liệu học. Slide2 không có đoạn kỹthuật nguồn tươngứng.


| Slide | Các mục/đoạn paper cần học trước |
|---|---|

| 1 — Dự báo chuỗi thời gian dài hạn | [Abstract](#paper-abstract); [Introduction](#paper-introduction); [Conclusion and Future Work](#paper-conclusion) |

| 2 — Thành viên nhóm | [Ngữ cảnh nhóm](#paper-title-context) |

| 3 — Bài toán dự báo chuỗi thời gian dài hạn | [Moreover, while existing](#paper-intro-dms); [Preliminaries: TSF Problem Formulation](#paper-preliminaries) |

| 4 — Đầu vào và đầu ra của một dự báo | [Preliminaries: TSF Problem Formulation](#paper-preliminaries) |

| 5 — Ba kiến trúc của họ LTSF-Linear | [To validate this hypothesis, we present the simplest DMS](#paper-linear); [Specifically, DLinear is a combination of a Decompo-](#paper-dlinear); [Meanwhile, to boost the performance of LTSF-Linear](#paper-nlinear) |

| 6 — Các mô hình đối chứng trong bài báo | [Transformer-Based LTSF Solutions](#paper-transformers); [Decoders:](#paper-decoders); [Compared methods.](#paper-methods) |

| 7 — Quy mô và đặc điểm của chín bộ dữ liệu | [Dataset.](#paper-dataset); [B.1. Data Descriptions](#app-b1) |

| 8 — Quy trình đánh giá và ý nghĩa của sai số | [Evaluation metric.](#paper-metrics); [Qualitative results.](#paper-qualitative); [B.2. Implementation Details](#app-b2) |

| 9 — Kết quả so sánh các phương pháp trong bài báo | [Quantitative results.](#paper-quantitative) |

| 10 — Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn? | [Can existing LTSF-Transformers extract temporal relations well from longer input sequences?](#paper-long-input); [What can be learned for long-term forecasting?](#paper-close-far); [Can existing LTSF-Transformers preserve temporal order well?](#paper-order); [Is efficiency really a top-level priority?](#paper-efficiency) |


| Mục/đoạn paper | Trang nguồn | Phần giải thích / hình,bảng,côngthức | Slide |
|---|---|---|---|

| [Abstract](#paper-abstract) | PDF AAAI2023 1 | [Đọc giải thích tại chỗ](#paper-abstract) | 1 |

| [Introduction](#paper-introduction) | PDF AAAI2023 1,2 | [Đọc giải thích tại chỗ](#paper-introduction) | 1 |

| [Moreover, while existing](#paper-intro-dms) | PDF AAAI2023 1 | [Đọc giải thích tại chỗ](#paper-intro-dms) | 3 |

| [Preliminaries: TSF Problem Formulation](#paper-preliminaries) | PDF AAAI2023 2 | [Đọc giải thích tại chỗ](#paper-preliminaries) | 3,4 |

| [Transformer-Based LTSF Solutions](#paper-transformers) | PDF AAAI2023 2,3 | [Đọc giải thích tại chỗ](#paper-transformers) | 6 |

| [Decoders:](#paper-decoders) | PDF AAAI2023 3 | [Đọc giải thích tại chỗ](#paper-decoders) | 6 |

| [To validate this hypothesis, we present the simplest DMS](#paper-linear) | PDF AAAI2023 3,4 | [Đọc giải thích tại chỗ](#paper-linear) | 5 |

| [Specifically, DLinear is a combination of a Decompo-](#paper-dlinear) | PDF AAAI2023 4,5 | [Đọc giải thích tại chỗ](#paper-dlinear) | 5 |

| [Meanwhile, to boost the performance of LTSF-Linear](#paper-nlinear) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-nlinear) | 5 |

| [Dataset.](#paper-dataset) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-dataset) | 7 |

| [Evaluation metric.](#paper-metrics) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-metrics) | 8 |

| [Compared methods.](#paper-methods) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-methods) | 6 |

| [Quantitative results.](#paper-quantitative) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-quantitative) | 9 |

| [Qualitative results.](#paper-qualitative) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-qualitative) | 8 |

| [Can existing LTSF-Transformers extract temporal relations well from longer input sequences?](#paper-long-input) | PDF AAAI2023 5 | [Đọc giải thích tại chỗ](#paper-long-input) | 10 |

| [What can be learned for long-term forecasting?](#paper-close-far) | PDF AAAI2023 5,6 | [Đọc giải thích tại chỗ](#paper-close-far) | 10 |

| [Can existing LTSF-Transformers preserve temporal order well?](#paper-order) | PDF AAAI2023 6 | [Đọc giải thích tại chỗ](#paper-order) | 10 |

| [Is efficiency really a top-level priority?](#paper-efficiency) | PDF AAAI2023 7 | [Đọc giải thích tại chỗ](#paper-efficiency) | 10 |

| [Conclusion and Future Work](#paper-conclusion) | PDF AAAI2023 7 | [Đọc giải thích tại chỗ](#paper-conclusion) | 1 |

| [B.1. Data Descriptions](#app-b1) | arXiv:2205.13504v3 9 | [Đọc giải thích tại chỗ](#app-b1) | 7 |

| [B.2. Implementation Details](#app-b2) | arXiv:2205.13504v3 9 | [Đọc giải thích tại chỗ](#app-b2) | 8 |


</section>

<section id="thuat-ngu">

## Tra nhanh thuật ngữ — công cụ hỗ trợ, không phải mục gốc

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

</section>


**Nguồn/giới hạn cuối tài liệu:** PDFchínhkhôngđổi;khôngcóphụlụctrongtệp8trang;arXivv3 đãtách. GiữcảnhbáoETTm5/15phút,Hình3T192/336,AverageDropBảng5vàhai cặpPyraformerMSE/MAE. Khôngtáilậphuấnluyện. Bibliography vàclaimchecks cũ táidùng vìnguồnkhôngđổi;nhật kýsửakếtcấu ghi rõ kiểmtranào làm lại. CôngcụScientificAgentSkills tiếp tụcđượcghinhậntrongbibliography,khônglàbằngchứngdựbáo.
