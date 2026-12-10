# Hướng dẫn thuyết trình slide 1–10

Tài liệu luyện nói bằng tiếng Việt cho bài “Are Transformers Effective for Time Series Forecasting?” của Ailing Zeng, Muxi Chen, Lei Zhang và Qiang Xu, AAAI 2023. Nguồn chính là [PDF 8 trang trong dự án](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf); số trang dưới đây là số trang PDF, không phải số trang kỷ yếu 11121–11128. Tên và thứ tự slide theo [nội dung trình chiếu](../../../presentation/noi-dung-slide.md). Không sửa file trình chiếu gốc.

**Cách luyện:** Đọc “Cần hiểu sâu” trước; khi đứng lớp dùng “Lời thoại”, không đọc toàn bộ công thức. Dừng ở dấu `[ngắt]`, chỉ hình ở dấu `[chỉ]`. Các ví dụ số tự tạo được ghi rõ, không phải trọng số hoặc phép tái lập của bài báo. Có thể dành khoảng 10–13 phút cho 10 slide; đây là gợi ý luyện tập, chưa phải thời gian được đo trên người nói. Nếu lịch trình ngắn hơn, dùng bản nói ngắn. Slide 11–20 là thiết kế và thực nghiệm của nhóm; không gán SparseConvBypass hay kết quả Hà Nội cho Zeng và cộng sự.

## Slide 1 · Dự báo chuỗi thời gian dài hạn

**Đọc paper trước khi luyện:** [Đến Abstract](index.html#paper-abstract) · [Đến Introduction](index.html#paper-introduction) · [Đến Conclusion and Future Work](index.html#paper-conclusion).

### Mục tiêu và thông điệp chính

Đặt đúng câu hỏi: các Transformer dự báo dài hạn được khảo sát có vượt một baseline tuyến tính cùng chiến lược dự báo trực tiếp hay không? Đây là một nghiên cứu thực nghiệm chất vấn cách đánh giá, không phải chứng minh mọi Transformer đều kém.

### Cần hiểu sâu

“Dài hạn” nói về nhiều bước tương lai; độ dài thời gian thực còn phụ thuộc tần suất dữ liệu. Trong bài, mô hình dùng lịch sử để dự báo cả đoạn tương lai. Đóng góp nổi bật là một baseline đơn giản, các so sánh và thí nghiệm chẩn đoán giúp xem lại lợi ích của kiến trúc phức tạp. Tác giả nói rõ ở kết luận rằng đóng góp không chỉ đến từ việc đề xuất mô hình tuyến tính (PDF tr. 7).

### Lời thoại có thể luyện trực tiếp

“Phần đầu của nhóm trình bày bài báo *Are Transformers Effective for Time Series Forecasting?*, được công bố tại AAAI 2023. `[ngắt]` Câu hỏi nghe khá bất ngờ: với dự báo chuỗi thời gian dài hạn, một mô hình chỉ có lớp tuyến tính có thể cạnh tranh với những kiến trúc Transformer phức tạp đến đâu? Nhóm sẽ giải thích cách tác giả đặt phép so sánh, ba mô hình tuyến tính và những bằng chứng chính. Sau đó, phần sau mới chuyển sang cải tiến và thực nghiệm riêng của nhóm.”

**Nhấn và chỉ:** Chỉ tiêu đề tiếng Anh khi nêu câu hỏi; nhấn “phép so sánh” và “thực nghiệm riêng của nhóm”. Không đọc lần lượt mọi thông tin hành chính.

**Bản ngắn:** “Bài báo AAAI 2023 kiểm tra xem các Transformer dự báo dài hạn được khảo sát có thực sự vượt baseline tuyến tính dự báo trực tiếp hay không.”

**Giảng viên có thể hỏi:** “Bài này nói Transformer không dùng được sao?” — “Không. Bằng chứng gắn với chín benchmark, bốn Transformer trong bảng chính và cấu hình của nghiên cứu. Nó yêu cầu baseline và giao thức so sánh tốt hơn; không kết luận về mọi Transformer hoặc mọi dữ liệu.” (PDF tr. 2, 5, 7.)

**Không nên nói:** “Bài báo chứng minh tuyến tính luôn tốt hơn Transformer.”

**Chuyển slide:** “Trước khi vào bài toán, nhóm xin giới thiệu phần việc của các thành viên.”

## Slide 2 · Thành viên nhóm

**Đọc paper trước khi luyện:** [Đến ngữ cảnh nhóm](index.html#paper-title-context).

### Mục tiêu và thông điệp chính

Giới thiệu trách nhiệm ngắn gọn, tạo cầu nối sang câu hỏi nghiên cứu. Đây là slide phân công, không có nội dung kỹ thuật cần kéo dài.

### Cần hiểu và nội dung đang chiếu

Bảng có bốn thành viên và phần việc của nhóm: Khánh phân tích phương pháp; Danh phân tích thực nghiệm và tái lập ETTh1; Nguyên rà phương pháp và đánh giá Hà Nội; Khang rà thực nghiệm, môi trường và hướng dẫn chạy. Những công việc này thuộc dự án học tập, không phải danh sách tác giả bài báo. Việc rà tài liệu trong nhiệm vụ hiện tại không tự nó xác nhận mọi thực nghiệm của nhóm đã tái lập thành công.

### Lời thoại có thể luyện trực tiếp

“Nhóm gồm Khánh, Danh, Nguyên và Khang. Khánh phụ trách phương pháp; Danh phụ trách thực nghiệm và phần tái lập ETTh1; Nguyên rà phương pháp và đánh giá trên dữ liệu Hà Nội; Khang rà thực nghiệm, môi trường và cách chạy lại. `[ngắt]` Sau đây, nhóm bắt đầu từ việc một dự báo dài hạn thực sự nhận gì và cần trả ra gì.”

**Nhấn và chỉ:** Chỉ theo bốn hàng, mỗi hàng một nhịp; khoảng 20–30 giây. Không giảng DLinear ở đây.

**Bản ngắn:** “Nhóm phân công phần phương pháp, thực nghiệm, dữ liệu mới và kiểm tra khả năng chạy lại cho bốn thành viên như trên.”

**Giảng viên có thể hỏi:** “Hà Nội có thuộc bài gốc không?” — “Không. Đó là dữ liệu mới nhóm đánh giá trong phần sau; bài gốc dùng chín benchmark liệt kê ở slide 7.” (PDF tr. 4–5; nội dung slide 18.)

**Không nên nói:** “Nhóm chúng em là tác giả của ba mô hình LTSF-Linear.”

**Chuyển slide:** “Trước hết, cần định nghĩa rõ bài toán dự báo nhiều bước.”

## Slide 3 · Bài toán dự báo chuỗi thời gian dài hạn

**Đọc paper trước khi luyện:** [Đến Moreover, while existing](index.html#paper-intro-dms) · [Đến Preliminaries: TSF Problem Formulation](index.html#paper-preliminaries).

### Mục tiêu và thông điệp chính

Hiểu đây là hồi quy có giám sát từ đoạn quá khứ sang đoạn tương lai; phân biệt chiến lược dự báo với kiến trúc mô hình.

### Cần hiểu sâu

Một chuỗi thời gian là dãy quan sát theo thứ tự thời gian. Đa biến nghĩa là tại mỗi mốc có nhiều đại lượng. Ví dụ tải điện và nhiệt độ cùng được ghi theo giờ. Từ dữ liệu lịch sử, cắt một đoạn làm đầu vào và đoạn ngay sau làm nhãn; không phải thuê người gán nhãn.

Trong dự báo lặp IMS/recursive, mô hình dự báo bước đầu rồi dùng dự báo đó làm dữ liệu cho bước tiếp theo. Sai số đầu có thể ảnh hưởng các bước sau. Trong cách DMS của những mô hình được xét, đầu vào được biến đổi trực tiếp thành cả đoạn tương lai, tối ưu lỗi nhiều bước. DMS tránh đường truyền sai số do tái sử dụng đầu ra nhưng không bảo đảm dự báo đúng hoặc luôn tốt hơn IMS. Bài báo nêu đánh đổi phương sai và độ chệch ở Preliminaries (tr. 2).

Điểm phê bình của tác giả: nếu Transformer dùng DMS còn đối chứng dùng IMS, phần chênh lệch có thể do chiến lược dự báo. Cho tuyến tính cũng dùng DMS giúp loại một yếu tố gây nhiễu, nhưng chưa khiến mọi yếu tố khác hoàn toàn giống nhau.

### Lời thoại có thể luyện trực tiếp

“Ta có một lịch sử gồm nhiều biến theo thời gian và muốn dự báo cả đoạn tương lai. Ví dụ dữ liệu theo giờ thì 24 bước là một ngày. `[ngắt]` Đây là hồi quy có giám sát: khi học từ dữ liệu cũ, đoạn tương lai thực tế đã có sẵn để làm đáp án. Có hai cách tạo nhiều bước: dự báo lần lượt rồi dùng lại kết quả trước, hoặc xuất cả đoạn trong một lần. Cách thứ nhất có nguy cơ truyền sai số sang bước sau. Bài báo dùng cách thứ hai cho baseline tuyến tính, để hỏi: khi cùng dự báo trực tiếp, Transformer có còn lợi thế về sai số không?”

**Nhấn và chỉ:** Chỉ lần lượt “bài toán” → “bối cảnh” → câu hỏi đậm. Nhấn “cùng dự báo trực tiếp”.

**Bản ngắn:** “Đây là hồi quy từ lịch sử sang nhiều bước tương lai. Tác giả cho tuyến tính cũng dự báo trực tiếp cả đoạn để so với các Transformer theo cùng chiến lược.”

**Giảng viên có thể hỏi:**

- “DMS có học T mô hình riêng không?” — “Khái niệm dự báo trực tiếp có nhiều cách cài đặt; trong LTSF-Linear một lớp có T đầu ra cùng tạo cả đoạn. Không cần T lượt dự báo tuần tự.” (PDF tr. 2–4.)
- “Tại sao biết nhãn tương lai mà không rò rỉ?” — “Nhãn chỉ dùng sau khi tạo dự báo để tính loss hoặc chấm điểm. Trong phép dự báo, mô hình không được đọc các giá trị thực tương lai làm đặc trưng.” (Mã nạp mẫu và huấn luyện.)
- “24 bước luôn là một ngày?” — “Chỉ với dữ liệu theo giờ; ETTm 15 phút thì 24 bước là 6 giờ, ILI thì 24 bước là 24 tuần.”

**Không nên nói:** “DMS không có sai số”, “tất cả Transformer đều dự báo trực tiếp”, hoặc “mọi nghiên cứu trước đều không công bằng” như kết luận tự kiểm chứng của nhóm.

**Chuyển slide:** “Ta cụ thể hóa một lần dự báo bằng hình đầu vào và nhãn trên ETTh2.”

## Slide 4 · Đầu vào và đầu ra của một dự báo

**Đọc paper trước khi luyện:** [Đến Preliminaries: TSF Problem Formulation](index.html#paper-preliminaries).

### Mục tiêu và thông điệp chính

Đọc đúng `336 × 7 → 96 × 7`: 336 mốc lịch sử của 7 biến dự báo 96 mốc tiếp theo của chính 7 biến; hình chỉ vẽ một biến.

### Cần hiểu sâu và nội dung đang chiếu

ETTh2 có tần suất một giờ. Vì `336/24 = 14` và `96/24 = 4`, một mẫu nhìn lại 14 ngày để dự báo 4 ngày. Số 7 là số biến tại mỗi giờ, không phải 7 ngày hay 7 cửa sổ. Toàn bộ đầu vào là ma trận `L × C`; lô B mẫu trong code là `B × L × C` và đầu ra `B × T × C`.

Trục ngang của hình là giờ tương đối với ranh giới dự báo. Đường xanh là nhiệt độ dầu trong lịch sử; vùng cam là 96 giờ **nhãn thực tế**, không phải kết quả mô hình. Đường dọc tại 0 là ranh giới thông tin. Đơn vị trục dọc là °C, khác thang chuẩn hóa ở một số hình sau. Đây là hình dự án vẽ từ ETTh2, không phải Hình 3 của paper.

Một cửa sổ dịch một giờ tạo một ví dụ mới. Với một đoạn riêng dài N mốc, stride 1 và yêu cầu toàn bộ cả lịch sử lẫn nhãn nằm trong đoạn, có `N − L − T + 1` cửa sổ nếu số này dương. Trong code validation/test có thể mượn L mốc lịch sử trước ranh giới split; vì vậy không áp máy móc công thức cho chỉ phần nhãn của split. Việc dùng lịch sử trước ranh giới hợp lệ, miễn nhãn đánh giá nằm đúng split và scaler không fit bằng tương lai.

### Lời thoại có thể luyện trực tiếp

“Hình này là một lần dự báo trên ETTh2. `[chỉ đường xanh]` Bên trái là 336 giờ đã quan sát, tức 14 ngày. `[chỉ đường dọc]` Tại đây ta dừng việc cung cấp số đo cho mô hình. `[chỉ vùng cam]` 96 giờ tiếp theo, tức 4 ngày, là đáp án thực tế để chấm dự báo sau này. Đường cam chưa phải dự báo của mô hình. ETTh2 có 7 biến, nên một mẫu đầy đủ có kích thước 336 nhân 7 và cần trả ra 96 nhân 7; hình chỉ chọn nhiệt độ dầu để dễ nhìn.”

**Nhấn và chỉ:** Dừng sau “đáp án thực tế”; nhấn “chỉ chọn nhiệt độ dầu”. Không đọc đường cam như thể mô hình đã dự đoán đúng.

**Bản ngắn:** “336 giờ lịch sử của 7 biến tạo dự báo 96 giờ cho 7 biến. Hình chỉ vẽ nhiệt độ dầu; phần cam là nhãn để chấm, không được đưa vào đầu vào.”

**Giảng viên có thể hỏi:**

- “Nhãn lấy ở đâu?” — “Lấy từ 96 giờ quan sát thật ngay sau cửa sổ lịch sử trong dữ liệu đã thu.”
- “Tại sao mô hình thấy cả tương lai trên hình?” — “Người xem hình thấy tương lai để hiểu cách đánh giá; mô hình chỉ nhận phía trái ranh giới.”
- “Một hàng ETTh2 là một mẫu học?” — “Một hàng là một mốc có 7 giá trị. Một mẫu cửa sổ gồm nhiều hàng lịch sử và nhiều hàng nhãn.”

Nguồn: PDF tr. 2 định nghĩa bài toán; [mã `Dataset_ETT_hour.__getitem__`](../../../LTSF-Linear/data_provider/data_loader.py); [hình đang chiếu](../../../presentation/assets/etth2-input-output.png).

**Không nên nói:** “336 mẫu đầu vào dự báo 96 biến”, “đường cam là DLinear”, hoặc “mọi cửa sổ là các quan sát độc lập thống kê”.

**Chuyển slide:** “Vậy lớp tuyến tính biến 336 giá trị thành 96 giá trị bằng phép tính nào?”

## Slide 5 · Ba kiến trúc của họ LTSF-Linear

**Đọc paper trước khi luyện:** [Đến To validate this hypothesis, we present the simplest DMS](index.html#paper-linear) · [Đến Specifically, DLinear is a combination of a Decompo-](index.html#paper-dlinear) · [Đến Meanwhile, to boost the performance of LTSF-Linear](index.html#paper-nlinear).

### Mục tiêu và thông điệp chính

Ba mô hình cùng chiếu theo trục thời gian nhưng khác tiền xử lý: trực tiếp; trừ/cộng mốc cuối; tách xu hướng/phần dư rồi chiếu hai nhánh.

### Cần hiểu sâu

Với một biến, `x` có L số. `W` có T hàng và L cột; hàng h tổng hợp L điểm để dự báo bước h. Mã dùng `ŷ_h = Σ_j W_hj x_j + b_h`. Trọng số được học để giảm MSE, không mặc định dương hoặc tổng bằng 1; “tuyến tính” không có nghĩa dự báo phải là đường thẳng theo thời gian. Paper viết giản lược `ŷ = Wx`, còn `nn.Linear` trong code có bias.

**Linear:** `x → Wx+b`. **NLinear:** lấy `a=x_L`; `z=x−a`; `ŷ=Wz+b+a`. Phép trừ và cộng dùng riêng mốc cuối từng biến. Đây không phải z-score vì không chia độ lệch chuẩn. Nếu cộng cùng hằng số δ lên mọi điểm của một biến, z giữ nguyên và đầu ra dịch δ; đó là tính chất đại số, không bảo đảm giải quyết mọi distribution shift.

**DLinear:** dùng moving average 25 mốc, đệm 12 bản sao điểm đầu và 12 bản sao điểm cuối; tính `m=MA25(x)`, `r=x−m`; đầu ra `W_m m+b_m+W_r r+b_r`. Bộ lọc là cố định; hai ma trận chiếu được học riêng. “25 mốc lân cận” gồm mốc trung tâm và 12 mốc mỗi phía **trong cửa sổ lịch sử**. Ở cuối cửa sổ dùng lặp biên, không đọc nhãn tương lai. r có thể chứa chu kỳ, nhiễu và bất thường, không phải thành phần mùa vụ thuần túy.

Trong cấu hình chia sẻ trọng số `individual=False`, mỗi biến dùng chung W nhưng chỉ đọc lịch sử của chính nó; mọi biến cùng góp gradient khi huấn luyện. Chia sẻ quy tắc khác với trộn các biến trong một dự báo. Code còn tùy chọn `individual=True` để dùng lớp riêng mỗi biến; không gán cấu hình này cho mặc định của bài.

**Ví dụ nói thêm nếu được hỏi, số tự tạo:** `x=[10,12,13]`, mốc cuối 13, NLinear nhận `[-3,−1,0]`; nếu lớp chiếu xuất `[1,2]`, cộng 13 được `[14,15]`. Với `x+90=[100,102,103]`, đầu ra thành `[104,105]`. Còn bộ lọc kích thước 3 chỉ dùng để minh họa tính tay: `x=[1,2,3]`, đệm `[1,1,2,3,3]`, trung bình `[4/3,2,8/3]`, phần dư `[−1/3,0,1/3]`. **K=3 là ví dụ giảng dạy; code DLinear gốc dùng K=25.**

Với L=336, T=96, một lớp có `T×L+T=32.352` tham số, DLinear có `64.704` tham số trong cấu hình chung, không nhân với 7. Con số này phục vụ chuyển tiếp tới cải tiến của nhóm, không phải số tham số tại cấu hình L=96,T=720 ở Bảng 8.

### Lời thoại có thể luyện trực tiếp

“Đọc Hình 2 từ dưới lên. `[chỉ một chấm dưới rồi một chấm trên]` Mỗi điểm quá khứ được nhân một trọng số, sau đó cộng lại để tạo một điểm tương lai. Mỗi bước cần dự báo có một bộ trọng số thời gian riêng. `[ngắt]` Linear làm trực tiếp phép tính này. NLinear lấy điểm cuối làm mốc, học độ thay đổi tương đối rồi cộng lại mốc. DLinear làm mượt bằng trung bình 25 mốc để có đường xu hướng, lấy chuỗi gốc trừ xu hướng để có phần dư, rồi dự báo hai phần bằng hai bộ trọng số và cộng kết quả. Phần dư có thể chứa cả nhịp lặp lẫn nhiễu. Cả ba dùng chung quy tắc cho các biến, nhưng dự báo mỗi biến chỉ nhìn lịch sử của chính biến đó.”

**Nhấn và chỉ:** Dành một nhịp riêng cho từng hàng bảng; vẽ động tác tách hai nhánh rồi cộng. Chỉ Hình 2 khi giải thích lớp chiếu; hình này không thể hiện đủ tiền xử lý của cả NLinear và DLinear, nên phải nói rõ luồng hai biến thể bằng bảng.

**Bản ngắn:** “Linear chiếu thẳng. NLinear trừ mốc cuối rồi cộng lại sau dự báo. DLinear tách xu hướng và phần dư, chiếu hai nhánh riêng rồi cộng. Cả ba chiếu theo thời gian, không trộn thông tin giữa các biến trong cấu hình chia sẻ.”

**Giảng viên có thể hỏi:**

- “Không trộn biến sao vẫn học đa biến?” — “Tập dữ liệu và đầu ra có nhiều biến; mô hình áp cùng hàm lên từng biến và học từ loss chung. Đa biến về dữ liệu không đồng nghĩa có tương tác chéo trong forward.” (PDF tr. 4.)
- “NLinear có tự học trung bình, phương sai không?” — “Không; nó trừ mốc cuối và không chia độ lệch chuẩn. Z-score ở data loader là bước khác.” (PDF tr. 5; `NLinear.py`.)
- “Hai nhánh DLinear có nối tiếp nhau không?” — “Không. Sau phân rã, hai chuỗi độ dài L đi qua hai phép chiếu song song rồi cộng thành T bước.”
- “Moving average nhìn phải có rò rỉ không?” — “Nhìn sang các điểm đã quan sát trong cùng lịch sử là hợp lệ. Ở biên phải mã lặp điểm cuối; không dùng các nhãn thật sau ranh giới dự báo.” (`DLinear.py`.)

**Không nên nói:** “DLinear bắt được chu kỳ hoàn hảo”, “NLinear khắc phục mọi dịch chuyển phân phối”, “mỗi biến học một W riêng trong thiết lập chính”, “linear chỉ dự báo được đường thẳng”.

**Chuyển slide:** “Để đánh giá sự đơn giản này, tác giả so với những cơ chế khai thác lịch sử nào?”

## Slide 6 · Các mô hình đối chứng trong bài báo

**Đọc paper trước khi luyện:** [Đến Transformer-Based LTSF Solutions](index.html#paper-transformers) · [Đến Decoders:](index.html#paper-decoders) · [Đến Compared methods.](index.html#paper-methods).

### Mục tiêu và thông điệp chính

Biết bốn Transformer khác nhau ở cơ chế xử lý lịch sử, và biết Repeat là mốc tối thiểu; không biến phần này thành giáo trình Transformer.

### Cần hiểu sâu và nội dung đang chiếu

Hình 1 gồm bốn cột: tiền xử lý, embedding, encoder, decoder. Đường viền liền là thao tác thiết yếu, nét đứt là tùy chọn theo mô tả hình; không phải mọi mô hình đi qua mọi hộp. LogTrans có trong sơ đồ và dùng IMS theo hình, nhưng không nằm trong bốn Transformer của Bảng 2. Bốn cột Transformer chính là FEDformer Fourier, Autoformer, Informer, Pyraformer; thêm ba linear và Repeat thành tám phương pháp.

Attention có thể hiểu là tính mức liên quan giữa các biểu diễn rồi dùng mức đó tổng hợp giá trị. Positional encoding cung cấp vị trí tương đối trong chuỗi; temporal/timestamp embedding cung cấp thông tin lịch như giờ, ngày, tháng. Hai loại không giống nhau. Không nên nói self-attention có positional encoding vẫn hoàn toàn mù thứ tự: đúng hơn, attention thuần không tự biết vị trí; các kiến trúc đã bổ sung tín hiệu thứ tự và những thí nghiệm kiểm tra mức tận dụng chúng.

Informer dùng ProbSparse chọn các query có phân bố chú ý nổi bật và có distilling. Autoformer dùng phân rã và auto-correlation để khai thác quan hệ ở các độ trễ, như tìm nhịp ngày tương đồng. FEDformer bản so sánh dùng Fourier và phân rã; miền tần số giúp biểu diễn thành phần dao động nhanh/chậm, không có nghĩa bỏ hết miền thời gian. Pyraformer dùng liên kết nhiều mức thời gian để rút ngắn đường kết nối giữa quan sát xa nhau. Repeat không học W: giữ giá trị cuối cho toàn bộ T bước, ví dụ `[10,12,13] → [13,13]`.

### Lời thoại có thể luyện trực tiếp

“Sơ đồ này là bản đồ các hướng thiết kế, không phải một mô hình duy nhất. Đọc từ trái sang phải: chuẩn bị dữ liệu, thêm biểu diễn giá trị và thời gian, khai thác lịch sử, rồi tạo dự báo. `[chỉ cột encoder]` Informer giảm tính toán bằng chọn lọc attention; Autoformer tìm các nhịp theo độ trễ; FEDformer dùng biểu diễn tần số; Pyraformer kết nối nhiều mức thời gian. Chúng có thiết kế khác nhau dù đều nằm trong nhóm Transformer của phép so sánh. Tác giả còn đưa vào Repeat: lặp nguyên giá trị cuối. Nếu một mô hình phức tạp không hơn được mốc này thì kết quả cần được xem xét kỹ.”

**Nhấn và chỉ:** Chỉ lần lượt cột a→d; sau đó cột encoder và hàng Repeat của bảng. Không đọc chi tiết từng hộp tiếng Anh.

**Bản ngắn:** “Bốn Transformer dùng bốn cách khai thác lịch sử khác nhau: chọn attention, tìm tương quan trễ, dùng tần số và kết nối nhiều mức. Repeat chỉ giữ giá trị cuối, không cần học.”

**Giảng viên có thể hỏi:**

- “Tại sao Repeat mạnh trên tỷ giá?” — “Giữ mức hiện tại có thể là mốc khó vượt khi biến động tương lai khó dự báo. Bảng 2 cho thấy điều đó trên Exchange-Rate; không suy ra mọi tỷ giá là bước ngẫu nhiên hoặc không thể dự báo.” (PDF tr. 5.)
- “Autoformer có phải attention chuẩn không?” — “Nó đưa auto-correlation và decomposition vào thiết kế; vì vậy cần nói cơ chế cụ thể thay vì đồng nhất mọi Transformer với attention đầy đủ.” (PDF tr. 2–3.)
- “LogTrans đâu?” — “Có trong tổng quan Hình 1; bảng so sánh chính không có cột LogTrans.”

**Không nên nói:** “Mọi Transformer đều bỏ thứ tự”, “mọi mô hình trong Hình 1 đều là DMS”, hoặc “Repeat cũng là một lớp tuyến tính đã huấn luyện”.

**Chuyển slide:** “Các mô hình này được kiểm tra trên những loại dữ liệu nào?”

## Slide 7 · Quy mô và đặc điểm của chín bộ dữ liệu

**Đọc paper trước khi luyện:** [Đến Dataset.](index.html#paper-dataset) · [Đến B.1. Data Descriptions](index.html#app-b1).

### Mục tiêu và thông điệp chính

Phép so sánh trải trên dữ liệu khác nhau về tần suất, độ dài và số biến; phải phân biệt mốc thời gian với mẫu cửa sổ.

### Cần hiểu sâu và nội dung đang chiếu

ETTh1, ETTh2 là hai bộ riêng, mỗi bộ 17.420 mốc và 7 biến, theo giờ. ETTm1, ETTm2 cũng là hai bộ riêng, mỗi bộ 69.680 mốc và 7 biến; tần suất thực tế 15 phút. Bốn ETT cộng Electricity, Traffic, Weather, Exchange-Rate và ILI thành chín bộ, dù bảng gộp chỉ bảy hàng.

Các số còn lại: Electricity 26.304 mốc ×321 biến, 1 giờ; Traffic 17.544×862, 1 giờ; Weather 52.696×21, 10 phút; Exchange-Rate 7.588×8, 1 ngày; ILI 966×7, 1 tuần. Traffic đo tỷ lệ chiếm dụng đường, không phải mặc nhiên số xe. ILI là chỉ số giám sát bệnh có triệu chứng giống cúm, không chỉ ca cúm xét nghiệm xác nhận.

**Cần thận trọng về nguồn:** Bảng 1 PDF tr. 4 in “5min” cho ETTm. Tài liệu dự án dùng 15 phút dựa vào dữ liệu/code và phần đối chiếu arXiv. Code `Dataset_ETT_minute` dùng hệ số 4 mốc mỗi giờ và nhóm phút chia 15, hỗ trợ tần suất 15 phút. Khi trình bày phải công khai sai khác, không nói Bảng 1 PDF ghi 15 phút. Nếu chưa đọc phần phụ lục của phiên bản arXiv thì chỉ dẫn code đã kiểm tra.

Độ dài T là số bước, nên T=96 trên ETTh là 4 ngày, trên ETTm là 1 ngày, trên Weather là 16 giờ. Số mốc không bằng số mẫu: một mẫu cần L mốc lịch sử và T mốc nhãn, nhiều cửa sổ chồng lấn nên không độc lập thống kê.

### Lời thoại có thể luyện trực tiếp

“Bảng gộp thành bảy hàng nhưng thực tế có chín bộ vì ETTh và ETTm mỗi loại có hai bộ. `[chỉ hai hàng đầu]` Mỗi ETTh ghi theo giờ, còn ETTm theo 15 phút. Có một lỗi cần nói rõ: Bảng 1 của PDF in 5 phút, còn dữ liệu và cách đọc trong code tương ứng 15 phút. `[ngắt]` Số mốc là số lần ghi nhận đồng thời các biến, chưa phải số mẫu học. Traffic có tới 862 biến, trong khi ILI chỉ có 966 mốc theo tuần. Vì tần suất khác nhau, cùng 96 bước sẽ tương ứng độ dài thời gian thực khác nhau.”

**Nhấn và chỉ:** Chỉ cột khoảng cách trước, sau đó cột số mốc và số biến. Không đọc đủ mọi số; chọn Traffic và ILI để đối chiếu.

**Bản ngắn:** “Chín bộ khác nhau cả tần suất lẫn số biến. Một mốc là một lần ghi tất cả các biến; mẫu học được tạo bằng cửa sổ. 96 bước không đồng nghĩa cùng số ngày trên mọi bộ.”

**Giảng viên có thể hỏi:**

- “Sao số mốc không bằng số mẫu?” — “Mẫu là một đoạn lịch sử cộng nhãn; với stride 1, một đoạn N mốc chứa tối đa N−L−T+1 cửa sổ nội bộ. Split có lịch sử mượn lại thì phải tính đúng ranh giới.”
- “Chín bộ có đủ đại diện mọi chuỗi không?” — “Không. Chúng cho bằng chứng trên các benchmark phổ biến với một số miền ứng dụng; không đại diện mọi ngành, chế độ hoặc dữ liệu trong tương lai.”
- “Hai ETT cộng lại là 17.420?” — “Không; con số là cho mỗi bộ, theo tiêu đề cột và Bảng 1.”

**Không nên nói:** “Chín bộ đều có chu kỳ mạnh”, “ETTm theo giờ”, “17.420 là số cửa sổ test”, hoặc “có 862 biến nên mô hình chắc chắn học tương quan giữa biến”.

**Chuyển slide:** “Để so sánh trên các bộ khác nhau, cần một quy trình chia thời gian và chấm lỗi rõ ràng.”

## Slide 8 · Quy trình đánh giá và ý nghĩa của sai số

**Đọc paper trước khi luyện:** [Đến Evaluation metric.](index.html#paper-metrics) · [Đến Qualitative results.](index.html#paper-qualitative) · [Đến B.2. Implementation Details](index.html#app-b2).

### Mục tiêu và thông điệp chính

Biết điểm số được tính trên dữ liệu tương lai chưa dùng để học, trên thang chuẩn hóa và theo đúng horizon; nhận ra lượng lịch sử đầu vào có thể khác giữa các mô hình.

### Cần hiểu sâu

Với ETT, code dùng 12 tháng train, 4 tháng validation, 4 tháng test, mỗi tháng quy ước 30 ngày. Năm bộ còn lại dùng `int(0.7N)` train, `int(0.2N)` test và phần còn lại validation. Chuẩn hóa từng biến bằng trung bình μ và độ lệch chuẩn σ **fit trên train**: `z=(x−μ_train)/σ_train`. Validation chọn checkpoint/dừng sớm; test báo cáo cuối, không chọn tham số dựa trên test.

Với N cửa sổ test, mỗi cửa sổ T bước và C biến, MSE là tổng bình phương tất cả NTC sai số chia NTC; MAE là tổng trị tuyệt đối chia NTC. Ví dụ tự tạo với hai sai số 1 và 5: `MAE=(1+5)/2=3`; `MSE=(1²+5²)/2=13`. MSE nhạy lỗi lớn hơn; MSE không phải phần trăm, không trực tiếp chỉ ra sai pha hay sai mức nền. Trên dữ liệu chuẩn hóa, không đọc MSE=0,410 thành “sai 0,410 °C” hay “sai 41%”.

Hình 3 vẽ GroundTruth đỏ sẫm và bốn dự báo; sau vạch đứt mới là khoảng dự báo. Trong một ví dụ, khoảng cách đứng từ dự báo đến thực tế tại cùng giờ là sai số của một phần tử, chưa phải MSE tổng thể của toàn test. Chú thích Hình 3 ghi T=192, đoạn văn ghi T=336; không chốt một T mà che mâu thuẫn. Đường xanh/đỏ của slide 4 và Hình 3 có vai trò khác nhau: đọc theo legend của chính hình.

Họ tuyến tính dùng mặc định L=336 trong giao thức được đối chiếu; Transformer thường L=96; ILI có cấu hình riêng (script DLinear L=104). “Cùng horizon” không phải “cùng look-back”, vì vậy Bảng 2 không phải phép cô lập chỉ một biến kiến trúc với mọi điều kiện giống hệt. Không nói tất cả kết quả trong bảng được nhóm Zeng chạy lại: chú thích có dấu * phân biệt nguồn.

### Lời thoại có thể luyện trực tiếp

“Dữ liệu được chia theo thời gian: học ở đoạn đầu, chọn mô hình ở đoạn kế, rồi kiểm thử ở đoạn cuối. Chuẩn hóa chỉ lấy trung bình và độ lệch chuẩn từ train; dùng cả test để tính hai số đó sẽ làm rò rỉ thông tin. `[ngắt]` MAE lấy độ lệch tuyệt đối trung bình; MSE bình phương độ lệch nên phạt mạnh các lỗi lớn. `[chỉ sau vạch đứt Hình 3]` Khoảng cách đứng giữa đường dự báo và đường thực tế là lỗi tại từng giờ. Điểm số cuối tổng hợp qua các cửa sổ, bước dự báo và biến. Một lưu ý: các mô hình cùng dự báo trực tiếp và cùng horizon, nhưng họ tuyến tính và Transformer có thể nhận lượng lịch sử khác nhau.”

**Nhấn và chỉ:** Vẽ tay train→validation→test; nhấn “chỉ từ train”; chỉ cùng một tọa độ ngang trên hai đường. Tránh đọc quá nhiều chi tiết hyperparameter nếu không được hỏi.

**Bản ngắn:** “Chia theo thời gian, fit scaler trên train, chọn checkpoint bằng validation rồi báo MSE/MAE trên test. Lỗi càng thấp càng tốt; cùng horizon nhưng look-back có thể khác.”

**Giảng viên có thể hỏi:**

- “NLinear đã chuẩn hóa rồi còn z-score làm gì?” — “Z-score là tiền xử lý toàn tập dựa trên thống kê train; NLinear sau đó trừ/cộng điểm cuối từng cửa sổ. Hai phép khác nhau.”
- “Dùng lịch sử train cho cửa sổ validation có leakage không?” — “Không tự động. Quá khứ đó đã có tại thời điểm dự báo; điều quan trọng là nhãn không vượt sai split và không fit preprocessing bằng tương lai.”
- “Cùng MSE có cùng MAE không?” — “Không. Hai metric nhạy phân bố lỗi khác nhau; Traffic T96 ba linear đều MSE 0,410 nhưng MAE 0,282; 0,279; 0,282.” (Bảng 2.)
- “Hình 3 chứng minh decomposition là nguyên nhân thắng?” — “Không. Đây là một ví dụ đầu ra của hệ thống; muốn quy nguyên nhân cho decomposition cần thí nghiệm kiểm soát thành phần.”

Nguồn: PDF tr. 4–5; `data_loader.py`, `exp_main.py`, `metrics.py`; [đối chiếu chi tiết](doi-chieu-paper-slide.md).

**Không nên nói:** “Mọi mô hình được chạy với đúng cùng cấu hình”, “MSE là độ chính xác phần trăm”, “Hình 3 đại diện tất cả cửa sổ”, hoặc “test dùng để chọn mô hình tốt nhất”.

**Chuyển slide:** “Với cách chấm đó, bảng kết quả thực sự nói được điều gì?”

## Slide 9 · Kết quả so sánh các phương pháp trong bài báo

**Đọc paper trước khi luyện:** [Đến Quantitative results.](index.html#paper-quantitative).

### Mục tiêu và thông điệp chính

Họ tuyến tính tốt nhất có MSE thấp hơn Transformer tốt nhất trong 35/36 cấu hình công bố; biết ngoại lệ và biết mẫu số khi tính cải thiện.

### Cần hiểu sâu và cách đọc bảng

Mỗi cấu hình là **một bộ dữ liệu × một horizon**, nên 9×4=36, không phải 36 lần chạy độc lập. Với từng hàng của Bảng 2, lấy `min(Linear,NLinear,DLinear)` và so với `min(FEDformer,Autoformer,Informer,Pyraformer)`. Đếm trên các số đã làm tròn công bố được 35 thắng, 1 thua, 0 hòa. Đây là phép đếm bổ sung từ bảng, không phải một metric tác giả định nghĩa trong paper. Nó không nói mọi linear đều thắng, không nói một linear duy nhất thắng cả 35 hàng, và không chứng minh ý nghĩa thống kê của mỗi chênh lệch.

Slide chọn ba cấu hình:

| Mô hình | Traffic T=96 | Exchange-Rate T=720 | ILI T=24 |
| --- | ---: | ---: | ---: |
| Linear | 0,410 | 0,964 | 1,947 |
| NLinear | 0,410 | 1,033 | 1,683 |
| DLinear | 0,410 | 0,643 | 2,215 |
| FEDformer | 0,587 | 1,195 | 3,228 |
| Autoformer | 0,613 | 1,447 | 3,483 |
| Informer | 0,719 | 2,478 | 5,764 |
| Pyraformer | 2,085 | 1,943 | 1,420 |
| Repeat | 2,723 | 0,823 | 6,587 |

Traffic: `(0,587−0,410)/0,587×100=30,1533%`, nói “MSE thấp hơn khoảng 30% so với FEDformer”, không “chính xác tăng 30 điểm phần trăm”. Exchange T720: DLinear so FEDformer giảm `(1,195−0,643)/1,195×100=46,1925%`; Repeat 0,823 còn tốt hơn cả Linear 0,964 và NLinear 1,033, nhưng kém DLinear. Không nói tất cả tuyến tính hơn Repeat.

ILI T24 là ngoại lệ: NLinear tốt nhất tuyến tính 1,683 vẫn cao hơn Pyraformer 1,420. Mức 48% ở cột IMP. khớp so với FEDformer: `(3,228−1,683)/3,228×100=47,8625%`; nếu lấy Transformer tốt nhất Pyraformer thì “giảm lỗi” là `(1,420−1,683)/1,420×100=−18,5211%`, nghĩa là tuyến tính lỗi cao hơn khoảng 18,5%. Vì vậy không dùng cột IMP. như thể nó luôn so với min của cả bốn Transformer.

**Cảnh báo độ tin cậy của ô công bố:** Hàng Pyraformer ILI T=24 in MSE=1,420 và MAE=2,012. Nếu hai metric tính từ cùng các sai số và cùng trọng số trung bình, phải có `MSE ≥ MAE²`; nhưng `2,012²=4,048144 > 1,420`. Vì vậy cặp này không nhất quán với định nghĩa metric thông thường. Đã xem trực tiếp PDF để loại khả năng chỉ là lỗi trích văn bản. Chưa xác định được ô nào sai hoặc giao thức nào khác; không tự sửa. **35/36 chỉ là phép đếm theo MSE in trong bảng, không xác nhận mọi ô thực nghiệm đều đúng.** Bảng 2 còn in Pyraformer Exchange-Rate T=96 có MSE=0,376, MAE=1,105, cũng vi phạm điều kiện này (`1,105²=1,221025 > 0,376`). Điểm thứ hai không đổi phép đếm ở hàng đó vì Pyraformer không là Transformer tốt nhất.

**Câu nói thêm khi trình bày kết quả:** “Con số35/36 là nhóm đếm theo các MSE được in. Bảng gốc có một cặp MSE/MAE chưa nhất quán ở đúng ngoại lệ ILI, nên nhóm giữ số nguồn và đánh dấu cần xác minh, không coi đây là xác nhận tuyệt đối của thứ hạng.”

Chú thích Bảng 2: Linear, NLinear, DLinear, Pyraformer, Repeat có dấu * do Zeng và cộng sự triển khai; FEDformer, Autoformer, Informer lấy từ công trình FEDformer. Đây là giới hạn cần nêu khi bàn tính đồng nhất của phép so sánh.

### Lời thoại có thể luyện trực tiếp

“Nhóm đếm lại 36 cặp bộ dữ liệu và horizon trong bảng gốc. Với mỗi cặp, chọn MSE nhỏ nhất của ba linear và nhỏ nhất của bốn Transformer. Kết quả là tuyến tính thấp hơn ở 35 trên 36 cặp. `[ngắt]` Điều này không có nghĩa cả ba linear đều thắng. `[chỉ cột Traffic]` Ở Traffic 96 giờ, cả ba đạt 0,410, thấp hơn khoảng 30% so với FEDformer 0,587. `[chỉ Exchange]` Trên tỷ giá, Repeat đã hơn cả bốn Transformer, nhưng DLinear còn tốt hơn Repeat. `[chỉ ILI]` Ngoại lệ là ILI 24 tuần: Pyraformer đạt 1,420, thấp hơn NLinear 1,683. Vì vậy cần xem từng baseline và từng cấu hình, không chỉ đọc một khẩu hiệu tuyến tính thắng.”

**Nhấn và chỉ:** Đặt ngón tay theo từng cột, đọc cặp baseline-kết quả liên tiếp. Dừng sau “không có nghĩa cả ba”; chỉ ô Pyraformer 1,420 để công khai ngoại lệ.

**Bản ngắn:** “Best-of-three linear thắng best-of-four Transformer về MSE ở 35/36 cấu hình công bố. Ngoại lệ ILI 24 tuần; kết quả không đồng nghĩa mọi linear đều thắng mọi baseline.”

**Giảng viên có thể hỏi:**

- “35/36 đếm theo MSE hay MAE?” — “Theo MSE công bố; không thay bằng MAE, không cộng hai metric.”
- “Chọn tốt nhất mỗi họ có thiên vị không?” — “Đây là thống kê mô tả khả năng của từng họ trên bảng đã có; nó không tương đương chọn sẵn một mô hình bằng validation rồi triển khai. Khi tái lập thực tế phải nêu cách chọn mô hình và ngân sách tuning.”
- “ETTh1 T96 chênh 0,374 và 0,376 có đáng kể không?” — “Thấp hơn trên số công bố, nhưng chỉ từ bảng này không có đủ bất định để kết luận khác biệt có ý nghĩa thống kê.”
- “Tại sao IMP. của ILI vẫn ghi 48%?” — “Số đó khớp so với FEDformer, không với Pyraformer. Nhóm giữ số gốc nhưng diễn giải rõ baseline.”
- “Có thực sự mọi tuyến tính thắng không?” — “Không; Exchange T720 là phản ví dụ ngay trên slide: Repeat hơn Linear và NLinear.”

**Không nên nói:** “DLinear thắng 35/36”, “35 lần chạy chứng minh thống kê”, “mọi tuyến tính hơn Transformer”, “độ chính xác tăng 46%” khi đang nói giảm MSE, hoặc “tác giả chạy lại toàn bộ tám cột”.

**Chuyển slide:** “Nếu mô hình thực sự khai thác quan hệ dài hạn, cho thêm lịch sử có giúp nó dự báo tốt hơn không?”

## Slide 10 · Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn?

**Đọc paper trước khi luyện:** [Đến Can existing LTSF-Transformers extract temporal relations well from longer input sequences?](index.html#paper-long-input) · [Đến What can be learned for long-term forecasting?](index.html#paper-close-far) · [Đến Can existing LTSF-Transformers preserve temporal order well?](index.html#paper-order) · [Đến Is efficiency really a top-level priority?](index.html#paper-efficiency).

### Mục tiêu và thông điệp chính

Đọc đúng một thí nghiệm sensitivity: thay đổi L, giữ T=720 trên Electricity. Đồ thị ủng hộ khả năng tận dụng lịch sử của linear trong thí nghiệm này; không chứng minh lịch sử dài luôn có lợi hoặc Transformer hiện nay đều kém.

### Cần hiểu sâu và đọc hình thực tế

Trục ngang là L, số giờ lịch sử, với nhãn `24,48,72,96,120,144,168,192,336,504,672,720`. Khoảng cách vẽ giữa nhãn gần như đều dù chênh số giờ không đều; không suy tốc độ giảm MSE mỗi giờ từ độ dốc hình học. Trục dọc là MSE. T luôn 720 giờ =30 ngày; L chạy từ24 giờ=1 ngày tới720 giờ=30 ngày. Không nhầm đường đi từ trái sang phải là “dự báo xa dần”.

Chú giải có **8 đường**, nhiều hơn bốn Transformer của Bảng 2 vì Hình 4 thêm vanilla Transformer (chấm tròn tím). Informer là tam giác hướng xuống xanh đậm; Autoformer tam giác trái xanh ngọc; FEDformer vuông vàng; Pyraformer sao cam; Linear nét đứt thoi nâu đỏ; NLinear nét đứt thoi đỏ; DLinear nét đứt thoi hồng. Đọc cả ký hiệu và tên để không phụ thuộc màu.

Ba đường thoi giảm nhìn chung và về khoảng0,20 ở cuối; NLinear gần ngang ở đoạn cuối, nên tránh nói mỗi lần tăng L đều làm giảm nghiêm ngặt. Informer có MSE cuối lớn hơn đầu và dao động ở giữa. Autoformer tăng mạnh sớm rồi giảm, vẫn dao động; FEDformer khá phẳng ở vùng giữa rồi tăng về cuối. Không phải mọi đường Transformer tăng đơn điệu. Không tự đoán số chính xác từ pixel; dùng xu hướng định tính nếu nguồn không có bảng điểm gốc.

**Những thí nghiệm phụ trong ghi chú slide:** Đây là các phép kiểm tra riêng, không phải đọc từ Hình 4:

- Bảng3 tr.5: cùng T720, FEDformer Electricity dùng Close L96 đạt0,251, Far L96 đạt0,265; Far là khối96 mốc ngay trước Close. Chênh này chỉ hỗ trợ nhận xét về hai cửa sổ liền nhau, không chứng minh mọi lịch sử xa đều vô ích.
- Bảng4 tr.6: Exchange T96 đi từ Informer0,847 → Att.-Linear1,003 → Embed+Linear0,173 → Linear0,084. Bước đầu xấu đi; không nói quá trình đơn giản hóa giảm lỗi liên tục. Các số ở ablation khác Bảng2; không trộn hai cấu hình như cùng một lượt chạy.
- Bảng5 tr.7: Exchange T96 Linear0,080→0,133 khi Shuf., tăng `(0,133−0,080)/0,080×100=66,25%`. Số27,26% là Average Drop tác giả in qua nhiều horizon, không phải riêng hàng96. Việc xáo trộn là can thiệp mạnh lên phân phối đầu vào; nhạy xáo trộn không tự động chứng minh nguyên nhân lỗi của mô hình khác.
- Bảng6 tr.7: Traffic T96 Informer0,719→1,035 khi bỏ positional embedding; cho thấy thông tin vị trí có ích ở cấu hình này, không phải “mọi Transformer hoàn toàn mất thứ tự”.
- Bảng7 tr.7: Traffic T96 FEDformer train Short một năm đạt0,568 so Ori.0,587. Các horizon và mô hình khác không phải đều cải thiện; Autoformer T192 Short0,621 xấu hơn Ori.0,616. Không nói “dữ liệu ít luôn tốt hơn”.
- Bảng8 tr.7: DLinear0,4ms so FEDformer40,5ms trên Titan Xp, Electricity L96,T720, trung bình5 lượt. Tỷ số101,25 lần là suy ra từ số đã làm tròn, không phải bảo đảm tốc độ mọi phần cứng hay tốc độ train. DLinear139,7K tham số ở cấu hình này khác64.704 tham số L336,T96.

### Lời thoại có thể luyện trực tiếp

“Ở hình này, nhiệm vụ luôn là dự báo cùng 30 ngày điện tiếp theo. `[chỉ trục ngang]` Điều thay đổi chỉ là lượng lịch sử: từ một ngày đến 30 ngày. `[chỉ trục dọc]` MSE càng thấp càng tốt. `[đi theo ba đường thoi]` Ba mô hình tuyến tính giảm lỗi nhìn chung khi được xem thêm lịch sử. `[chỉ tam giác xanh đậm]` Informer thì kết thúc với sai số cao hơn lúc chỉ xem một ngày. Các Transformer khác dao động hoặc không có mức cải thiện tương tự. Kết quả cho thấy trên Electricity và cấu hình này, linear tận dụng lịch sử dài khá hiệu quả. Tác giả còn kiểm tra xáo trộn thứ tự, embedding, lượng dữ liệu train và chi phí để tìm hiểu sâu hơn; chúng là bằng chứng chẩn đoán, chưa phải một định lý về mọi Transformer.”

**Nhấn và chỉ:** Nói “cùng 30 ngày” trước khi di chuyển theo trục ngang. Chỉ ký hiệu thoi trong legend rồi tới các đường; không quét theo màu mà không nêu tên. Có thể kết thúc sau lời thoại chính; chỉ dùng thí nghiệm phụ khi còn thời gian hoặc được hỏi, tránh nhồi sáu bảng vào một slide.

**Bản ngắn:** “Giữ horizon30 ngày, tăng look-back từ1 lên30 ngày: ba linear giảm MSE nhìn chung, còn Informer kết thúc tệ hơn. Đây là kết quả Electricity ở thiết lập cụ thể, không phải quy luật phổ quát.”

**Giảng viên có thể hỏi:**

- “Đây có phải tăng horizon không?” — “Không. Horizon T=720 cố định; chỉ look-back L thay đổi.”
- “Transformer không tận dụng được lịch sử vì thiếu positional encoding?” — “Chưa đủ bằng chứng để kết luận một nguyên nhân duy nhất. Bảng6 cho thấy embedding có tác dụng tùy mô hình; Hình4 là quan sát tổng thể dưới các cấu hình khảo sát.”
- “Sao càng nhiều dữ liệu lại tệ hơn?” — “Ở Hình4 là nhiều lịch sử trong mỗi mẫu, khác với nhiều mẫu train ở Bảng7. Lịch sử có thể thêm nhiễu hoặc làm thay đổi khó khăn tối ưu; đó là diễn giải cần kiểm tra, không kết luận trực tiếp từ đồ thị.”
- “Tác giả chứng minh overfit chưa?” — “Họ đưa ra diễn giải overfit vào nhiễu để giải thích các quan sát. Các bảng này không tự cô lập và chứng minh nguyên nhân duy nhất.”
- “Có thể dùng dữ liệu nhóm để xác nhận Hình4 không?” — “Phải tái lập đúng dataset, split, L, T, seed, preprocessing và tuning trước; điểm ETTh2 hay Hà Nội của nhóm là thực nghiệm khác.”

**Không nên nói:** “Nhìn về tương lai30 ngày thì dữ liệu quá khứ30 ngày luôn tốt nhất”, “mọi Transformer đều tăng lỗi ở mọi điểm”, “Hình4 chứng minh attention vô dụng”, “ít dữ liệu luôn tốt hơn”, “0,4ms là tốc độ trên máy nhóm”.

**Chuyển sang slide11:** “Bài gốc cho thấy baseline đơn giản rất đáng xem xét. Từ đây, nhóm chuyển sang câu hỏi riêng: giữ nhánh xu hướng của DLinear nhưng giảm tham số nhánh phần dư bằng cấu trúc chu kỳ có đánh đổi gì? Đây là thiết kế và thực nghiệm của nhóm, không phải đóng góp được công bố trong bài gốc.”

## Luyện tập cuối trước khi đứng lớp

1. Không nhìn tài liệu, giải thích vì sao336×7→96×7 tương ứng14 ngày→4 ngày trên ETTh2 và chỉ một biến trên hình.
2. Vẽ ba luồng Linear, NLinear, DLinear; nói rõ đại lượng được học và phép cố định.
3. Tính lại30,15% từ0,587 và0,410; giải thích mẫu số.
4. Chỉ ngoại lệ ILI T24; nói lại35/36 mà không dùng câu “mọi linear đều thắng”.
5. Đọc Hình4 bằng lời trong30 giây: dataset, L, T cố định, metric, đường và phạm vi.
6. Trả lời được hai mâu thuẫn nguồn: ETTm5min/15min; Hình3T192/T336.
7. Nói một câu tách kết quả paper với SparseConvBypass/Hà Nội của nhóm.

Tài liệu được biên soạn với trợ giúp AI, đối chiếu PDF và code tĩnh; không phải xác nhận tái lập thực nghiệm mới, phản biện độc lập hoặc đánh giá khả năng hiểu của người học. Các kiểm tra số liệu và giới hạn nằm trong [đối chiếu paper–slide](doi-chieu-paper-slide.md).
