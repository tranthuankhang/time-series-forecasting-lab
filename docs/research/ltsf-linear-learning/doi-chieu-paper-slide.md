# Đối chiếu bài báo, slide và mã nguồn

Nguồn chính: [PDF AAAI 2023,8 trang](../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf), tiêu đề và tác giả khớp metadata PDF. Trang dưới đây là trang PDF 1–8. [Slide nguồn](../../../presentation/noi-dung-slide.md) được đọc toàn bộ; nhiệm vụ này không sửa nội dung nguồn. Phần11–20 của slide là cải tiến và thực nghiệm nhóm, khác đóng góp paper.

## Nguồn nào chứng minh điều gì

| Nguồn | Vai trò và giới hạn |
| --- | --- |
| PDF tr.1–7 và tr.8 tài liệu tham khảo | Nội dung, hình, bảng, kết luận của phiên bản AAAI trong dự án. PDF này không chứa phụ lục dù thân bài dẫn tới Appendix. |
| `docs/analysis/01-method-analysis.md`, `02-experiment-analysis.md`, `03-review.md` | Gợi ý và kết quả đối chiếu của dự án; không thay PDF khi xác định một con số bài gốc. Các link arXiv trong tài liệu không tự chứng minh người soạn đã đọc phiên bản đó. |
| `LTSF-Linear/models/{Linear,NLinear,DLinear}.py` | Xác nhận cấu trúc hiện có trong checkout: bias, sharing/individual, detach mốc cuối, MA25 và lặp biên. Không tự chứng minh đúng commit dùng tạo tất cả số paper. |
| `LTSF-Linear/data_provider/data_loader.py` | Xác nhận split theo thời gian, scaler train-only ở các lớp đánh giá và cách cắt cửa sổ. Lớp `Dataset_Pred` phục vụ dự báo triển khai là ngữ cảnh khác, không dùng làm căn cứ giao thức test. |
| `LTSF-Linear/exp/exp_main.py`, `utils/metrics.py` | Loss MSE, chọn checkpoint bằng validation, metrics tổng hợp qua tensor dự báo. |
| `presentation/assets/etth2-input-output.png` | Hình dự án minh họa một cửa sổ, đơn vị°C, không phải hình thực nghiệm gốc của paper. |
| `presentation/assets/zeng-figure-1..4.png` | Hình từ bài gốc được dùng trong slide. Hình 1 và4 đã xem trực tiếp khi soạn bản hướng dẫn; hình4 đọc trục, legend và ký hiệu thực tế. |

## Đối chiếu đủ 10 slide

| Slide | Nhận định cần kiểm tra | Kết quả và nguồn |
| --- | --- | --- |
|1 · Dự báo chuỗi thời gian dài hạn | Tên bài, tác giả, venue và động cơ | Khớp metadata/trang1 PDF. Câu hỏi về hiệu quả trên benchmark, không phải định lý phủ định Transformer. |
|2 · Thành viên nhóm | Bốn người và phần việc | Là phân công dự án, không thuộc nội dung khoa học paper. Giữ ngắn. |
|3 · Bài toán dự báo chuỗi thời gian dài hạn | DMS so với IMS | PDF tr.1–2: phê bình chiến lược đối chứng; DMS tránh tái sử dụng dự báo lỗi nhưng không bảo đảm luôn tốt hơn. |
|4 · Đầu vào và đầu ra của một dự báo |336×7→96×7;14 và4ngày | Đúng với dữ liệu ETTh2 theo giờ:336/24=14;96/24=4. Hình chỉ OT; vùng cam là nhãn, không phải dự báo. |
|5 · Ba kiến trúc của họ LTSF-Linear | Hai biến thể, sharing,MA25 | PDF tr.3–5 và code xác nhận. Paper công thức giản lược không bias; code có bias. Residual không mặc định mùa vụ thuần túy. |
|6 · Các mô hình đối chứng trong bài báo | Bốn Transformer và Repeat | PDF tr.5 Compared methods, Bảng 2. LogTrans có trong Hình 1 nhưng không có cột Bảng 2; LogTrans là IMS theo hình, nên không nói mọi đường Hình 1 là DMS. |
|7 · Quy mô và đặc điểm của chín bộ dữ liệu | Số mốc,biến,tần suất | Các kích thước khớp Bảng 1; riêng ETTm PDF in5 min nhưng slide15 phút phù hợp code/dữ liệu. Phải công khai sai khác này. |
|8 · Quy trình đánh giá và ý nghĩa của sai số | Split,scaler,MSE/MAE,look-back | Code xác nhận train-only scaler và chia thời gian; horizon theo Bảng 2. Cùng horizon không có nghĩa cùng L. Hình 3 có mâu thuẫn T=192/T=336 trong PDF. |
|9 · Kết quả so sánh các phương pháp trong bài báo |35/36 và số ví dụ | Đã đếm trực tiếp36 hàng MSE:35 thắng,1 thua,bằng0; số ba cột ví dụ khớp Bảng 2. Đây là best-of-family, không phải mọi linear thắng. |
|10 · Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn? | L thay đổi,T cố định | Hình 4 tr.6: Electricity,T=720,L24..720. Có8đường, gồm vanilla Transformer. Linear giảm nhìn chung, không cần khẳng định giảm nghiêm ngặt tại mọi điểm; không đọc số chính xác từ pixel. |

## Cần đối chiếu/sửa trước khi thuyết trình

### 1. Tần suất ETTm trong PDF khác dữ liệu và code

**Quan sát:** Bảng 1 tr.4 in “5 min”; slide 7 ghi15 phút. Code `Dataset_ETT_minute` nhân4 mốc/giờ và xử lý nhóm phút bằng15, phù hợp15 phút. 69.680mốc gấp4lần17.420 cũng là kiểm tra nhất quán, nhưng riêng tỷ số này không đủ chứng minh tần suất.

**Đề xuất diễn đạt:** “ETTm thực tế ghi mỗi15 phút theo dữ liệu/cách đọc code; Bảng 1 PDF có chỗ in5 phút. Nhóm dùng15 phút khi đổi bước sang thời gian.” Giữ số mốc theo Bảng 1; đừng nói Bảng 1 ghi15 phút. Tài liệu phân tích dẫn AppendixB.1 arXivv3; nếu dùng dẫn chứng này cần đọc đúng bản thay vì mặc nhiên nhập vào PDF8 trang.

### 2. Hình 3 không nhất quán về horizon

**Quan sát:** Caption tr.5 ghiL=96,T=192; đoạn Qualitative results ghi đầu vào96 và horizon336. Slide8 hiện tránh khẳng định một T cụ thể, là lựa chọn phù hợp.

**Đề xuất diễn đạt:** “Ví dụ Electricity cho thấy sai mức nền/biên độ giữa các đường; không dùng hình để chốt horizon vì caption và lời văn chưa thống nhất.” Không tự quyếtT=192hay336, không nói hình này chứng minh decomposition là nguyên nhân thắng.

### 3. Đếm35/36 khác tuyên bố ‘all cases’ và khác cộtIMP.

**Quan sát:** Abstract/lời văn dùng cách nói mạnh “all cases”. Tuy nhiên số MSE Bảng 2 cho ILI T=24: minlinear1,683,Pyraformer 1,420. Bảng slide 9 ghi đúng ngoại lệ. CộtIMP.48%khớp FEDformer 3,228 chứ không khớp Pyraformer tốt nhất1,420.

**Đề xuất diễn đạt:** “Đếm từ các ô MSE được công bố, mô hình tốt nhất của họ tuyến tính có lỗi thấp hơn mô hình tốt nhất của bốn Transformer ở35/36cấu hình.” Gắn nhãn phép đếm bổ sung; không quy nó thành một thống kê tác giả đã báo cáo hoặc bằng chứng ý nghĩa thống kê.

### 4. Lịch sử đầu vào không hoàn toàn bằng nhau

**Quan sát:** Giao thức dự án đối chiếu L=336 cho linear,L=96 cho Transformer,ILI thiết lập riêng. Script local DLinear Electricity xác nhậnL=336 và ILI L=104. Không được dùng “cùng DMS” để ngầm nói chỉ kiến trúc khác còn mọi yếu tố giống hệt. PDF8 trang không cho toàn bộ chi tiết AppendixB.2.

**Đề xuất diễn đạt:** “Các mô hình cùng dự báo trực tiếp và cùng horizon; lượng lịch sử và cấu hình theo giao thức từng mô hình có thể khác.” Nếu bị hỏi liệu cải thiện có doL, dẫn Hình 4 là thí nghiệm riêng thay đổiL và thừa nhận Bảng 2 không cô lập hoàn toàn yếu tố này.

### 5. Hình 2 chỉ minh họa phép chiếu,không vẽ đủ ba luồng

**Quan sát:** Hình 2 là kết nối Linear theo thời gian. Slide5 dùng hình kèm bảng ba biến thể. Cần nói rõ tiền xử lý NLinear/DLinear qua bảng, không chỉ vào Hình 2 rồi bảo hình đã chứa phân rã.

**Đề xuất diễn đạt:** “Hình này minh họa lõi chiếu thời gian; hai biến thể thay đổi phần trước/sau lõi đó hoặc tách thành hai nhánh.” Bổ sung bằng lời bias của code và residual có nhiễu khi được hỏi.

### 6. Hình 4 cần phát biểu xu hướng có điều kiện

**Quan sát:** TrụcL có khoảng số không đều nhưng đặt các tick gần như đều; NLinear về cuối gần ngang. Transformer khác nhau có đường dao động khác nhau. Hình 4 thêm vanilla Transformer ngoài bốn cột Bảng 2.

**Đề xuất diễn đạt:** “Trên Electricity,T=720,các đường linear giảm MSE nhìn chung khi tăngL; Informer có MSE cuối cao hơn đầu. Các Transformer khác dao động hoặc không có lợi ích tương tự.” Không tuyên bố giảm đơn điệu tại mọi điểm hoặc so độ dốc theo mỗi giờ từ hình.

### 7. Ghi chú slide 10 chứa nhiều thí nghiệm riêng

**Quan sát:** Bảng 3–8 có dataset,độ dài,cấu hình khác nhau. Ví dụ Bảng 4 ExchangeT=96 có0,847→1,003→0,173→0,084, nên bước đầu đơn giản hóa làm lỗi tăng. Bảng 5 và Bảng 2 có giá trị khác nhau cho một số tên mô hình/cặpdataset–T; không ghép chúng thành một đường tái lập chung.

**Đề xuất:** Dùng Hình 4 cho lời thoại chính. Các bảng còn lại làm câu trả lời dự phòng, mỗi lần nêu đủdataset,T,metric và can thiệp. Bảng 7 không chứng minh càng ít dữ liệu càng tốt; Bảng 8 chỉ đo suy luận trong cấu hình nêu rõ.

### 8. Phần sau slide 10 thuộc nhóm

SparseConvBypass,gậpchu kỳ24h,Conv1D,Bypass48h,giảm46,3%tham số,HàNội và các kết quả seed2021 là phần nhóm. Nguồn là code/báo cáo dự án và tài liệu nền riêng (như SparseTSF), không phải kết quả AAAI 2023. Không đưa các số này vào bảng “kết quả paper”. Đặc biệt139,7Ktham số Bảng 8 ởL=96,T=720 không mâu thuẫn64.704tham số DLinear nhóm ởL=336,T=96: đó là hai kích thước khác nhau.

## Kiểm lại35/36 trực tiếp từ Bảng 2

Cách kiểm: dùng PyMuPDF đọc `words` trên trang4, gom các từ số theo tọa độ y và sắp theo x. Thu được36 hàng,16 ô thập phân mỗi hàng:8 phương pháp×2 metric. Lấy các ôMSE ở vị trí0,2,4 cho3 linear và6,8,10,12 cho4 Transformer. Không đưa Repeat vào họTransformer. Khi dùng `get_text(sort=True)`, một số nhãn dataset dính với hàng nên regex theo dòng bỏ sót; vì vậy đã dùng tọa độ để đếm đủ36 hàng. Các số dưới đây là số đã làm tròn được in trongPDF,không phải điểm chưa làm tròn.

| Bộ dữ liệu | T | min MSE linear | min MSE4 Transformer | Linear thấp hơn |
| --- | ---: | ---: | ---: | --- |
|Electricity|96|0,140|0,193|Có|
|Electricity|192|0,153|0,201|Có|
|Electricity|336|0,169|0,214|Có|
|Electricity|720|0,203|0,246|Có|
|Exchange-Rate|96|0,081|0,148|Có|
|Exchange-Rate|192|0,157|0,271|Có|
|Exchange-Rate|336|0,305|0,460|Có|
|Exchange-Rate|720|0,643|1,195|Có|
|Traffic|96|0,410|0,587|Có|
|Traffic|192|0,423|0,604|Có|
|Traffic|336|0,435|0,621|Có|
|Traffic|720|0,464|0,626|Có|
|Weather|96|0,176|0,217|Có|
|Weather|192|0,218|0,276|Có|
|Weather|336|0,262|0,339|Có|
|Weather|720|0,323|0,403|Có|
|ILI|24|1,683|1,420|**Không**|
|ILI|36|1,703|2,679|Có|
|ILI|48|1,719|2,622|Có|
|ILI|60|1,819|2,770|Có|
|ETTh1|96|0,374|0,376|Có|
|ETTh1|192|0,405|0,420|Có|
|ETTh1|336|0,429|0,459|Có|
|ETTh1|720|0,440|0,506|Có|
|ETTh2|96|0,277|0,346|Có|
|ETTh2|192|0,344|0,429|Có|
|ETTh2|336|0,357|0,482|Có|
|ETTh2|720|0,394|0,463|Có|
|ETTm1|96|0,299|0,379|Có|
|ETTm1|192|0,335|0,426|Có|
|ETTm1|336|0,369|0,445|Có|
|ETTm1|720|0,425|0,543|Có|
|ETTm2|96|0,167|0,203|Có|
|ETTm2|192|0,221|0,269|Có|
|ETTm2|336|0,274|0,325|Có|
|ETTm2|720|0,368|0,421|Có|

Kết quả chạy: **36 hàng,35 thắng,1 thua,0 hòa**. Đây là kiểm tra số học và trích xuất tĩnh, không phải chạy lại huấn luyện hoặc kiểm định thống kê. Chênh rất nhỏ nhưETTh1T=96(0,374 so 0,376)được đếm theo quy tắc nhưng chưa có đủ thông tin từ bảng để khẳng định ý nghĩa thống kê.

## Các phép tính dùng trong lời nói

### Cảnh báo bổ sung: Pyraformer có cặp MSE/MAE không nhất quán

Đã xem trực tiếp ảnh trang4 PDF, không chỉ dựa vào văn bản trích xuất. Bảng2 in Pyraformer trên ILI T=24: **MSE1,420, MAE2,012**. Với cùng tập sai số `e_i` và cùng cách lấy trung bình, bất đẳng thức Cauchy–Schwarz cho `(Σ|e_i|/n)² ≤ Σe_i²/n`, tức **MAE² ≤ MSE**. Nhưng `2,012²=4,048144 > 1,420`, nên hai số này không thể cùng đúng theo định nghĩa thông thường. Đây là **suy luận kiểm tra bổ sung**, không phải lời tác giả thừa nhận lỗi.

Bảng2 còn in Pyraformer Exchange-Rate T=96: **MSE0,376, MAE1,105**; `1,105²=1,221025 > 0,376`, cũng không thỏa điều kiện. Sai khác lớn hơn nhiều mức làm tròn ba chữ số thập phân. Chưa đủ bằng chứng để biết ô nào sai, có nhầm metric hay giao thức khác; không tự thay bằng số suy đoán, không sửa bảng slide gốc.

**Hệ quả cho slide9:** Có thể nói35/36 là phép đếm từ các MSE công bố, kèm cảnh báo nguồn; không nói phép đếm đã xác thực thứ hạng thực nghiệm không có lỗi. Ngoại lệ ILI nằm đúng hàng metric có vấn đề. Exchange T96 không đổi kết quả đếm vì FEDformer0,148 vẫn là Transformer tốt nhất trong hàng. Nếu cần khẳng định thứ hạng thực tế, phải có kết quả/chỉnh đính hoặc đánh giá gốc đủ để giải quyết mâu thuẫn.

| Nhận định | Công thức và kết quả | Nhãn |
| --- | --- | --- |
|TrafficT=96,linear soFEDformer|(0,587−0,410)/0,587×100=30,1533%|Suy ra từ Bảng 2; nói khoảng30%giảmMSE|
|ExchangeT=720,DLinear soFEDformer|(1,195−0,643)/1,195×100=46,1925%|Suy ra từ Bảng 2|
|ILI T=24,NLinear soFEDformer|(3,228−1,683)/3,228×100=47,8625%|Giải thíchIMP.48%,không phải bestTransformer|
|ILI T=24,NLinear soPyraformer|(1,420−1,683)/1,420×100=−18,5211%|Lỗi tuyến tính cao hơn18,5%,không phải cải thiện|
|ExchangeT=96,LinearShuf.soOri.|(0,133−0,080)/0,080×100=66,25%|TăngMSE,Bảng 5;khácAverageDrop27,26%|
|DLinear tham sốL=336,T=96|2×(336×96+96)=64.704|Suy luận từ cấu trúc code,biasđược tính|
|DLinear tham sốL=96,T=720|2×(96×720+720)=139.680≈139,7K|Nhất quán Bảng 8|
|FEDformer/DLinear thời gian|40,5/0,4=101,25|Tỷ số số làm tròn,Bảng 8;cần giữ cấu hình phần cứng|

## Nguồn code cụ thể để trả lời câu hỏi

- [Linear](../../../LTSF-Linear/models/Linear.py): `nn.Linear(seq_len,pred_len)` và `permute(0,2,1)`; `individual` bật lớp riêng từng kênh.
- [NLinear](../../../LTSF-Linear/models/NLinear.py): `seq_last=x[:,-1:,:].detach()`,trừ,truyền lớp chiếu,cộng lại. `detach()`giữ giá trị nhưng ngắt gradient qua nhánh mốc; không ngăn dùng mốc cho dự báo.
- [DLinear](../../../LTSF-Linear/models/DLinear.py): MA25,lặp12 giá trị biên,phần dư,hai lớp chiếu,cộng.
- [Data loader](../../../LTSF-Linear/data_provider/data_loader.py): ETT12/4/4tháng,custom70/10/20,`scaler.fit(train_data.values)`,cắt cửa sổ; ETTm4 mốc/giờ và nhóm phút15.
- [Metrics](../../../LTSF-Linear/utils/metrics.py): `np.mean(abs(pred−true))` và `np.mean((pred−true)**2)` lấy trung bình mọi chiều.
- [Huấn luyện/test](../../../LTSF-Linear/exp/exp_main.py): Adam,MSEloss,validation/checkpoint và phần lấyT bước dự báo. Một số hàm dự báo triển khai dùng inverse_transform không đồng nghĩa bảng test báo lỗi đơn vị gốc.
- [Script DLinear Electricity](../../../LTSF-Linear/scripts/EXP-LongForecasting/Linear/electricity.sh) xác nhậnL=336,batch16,lr0,001; [scriptILI](../../../LTSF-Linear/scripts/EXP-LongForecasting/Linear/ili.sh) xác nhậnL=104. Không lấy mặc định CLI làm giá trị mọi thực nghiệm khi script có ghi đè.

## Giới hạn của bản đối chiếu

Bản này kiểm tra PDF8 trang,các phân tích nội bộ và code hiện có; không chạy huấn luyện mới. Các điểm dựa arXiv/phụ lục cần được gắn với báo cáo phiên bản của bộ tài liệu; bản PDF chính không chứa phụ lục. Việc biên soạn và rà hiện tại có trợ giúpAI, không tự trở thành phản biện độc lập hoặc tái lập thí nghiệm. Các trích dẫn ngắn và nhận định số cần đọc cùng nguồn gốc, không coi checker văn bản là bằng chứng đúng ngữ nghĩa của một kết luận.

## Bản đồ hai chiều: paper ↔ phần học ↔ slide

Mở các liên kết dưới đây trong HTML; đây là bản đồ hỗ trợ, không thay nhãn Nguồn ở từng cụm.

| Slide | Mục/đoạn cần học |
|---|---|
| 1 | [Abstract](index.html#paper-abstract); [Introduction](index.html#paper-introduction); [Conclusion and Future Work](index.html#paper-conclusion) |
| 2 | [Ngữ cảnh nhóm, không phải mục paper](index.html#paper-title-context) |
| 3 | [Moreover, while existing](index.html#paper-intro-dms); [Preliminaries: TSF Problem Formulation](index.html#paper-preliminaries) |
| 4 | [Preliminaries: TSF Problem Formulation](index.html#paper-preliminaries) |
| 5 | [To validate this hypothesis, we present the simplest DMS](index.html#paper-linear); [Specifically, DLinear is a combination of a Decompo-](index.html#paper-dlinear); [Meanwhile, to boost the performance of LTSF-Linear](index.html#paper-nlinear) |
| 6 | [Transformer-Based LTSF Solutions](index.html#paper-transformers); [Decoders:](index.html#paper-decoders); [Compared methods.](index.html#paper-methods) |
| 7 | [Dataset.](index.html#paper-dataset); [B.1. Data Descriptions](index.html#app-b1) |
| 8 | [Evaluation metric.](index.html#paper-metrics); [Qualitative results.](index.html#paper-qualitative); [B.2. Implementation Details](index.html#app-b2) |
| 9 | [Quantitative results.](index.html#paper-quantitative) |
| 10 | [Can existing LTSF-Transformers extract temporal relations well from longer input sequences?](index.html#paper-long-input); [What can be learned for long-term forecasting?](index.html#paper-close-far); [Can existing LTSF-Transformers preserve temporal order well?](index.html#paper-order); [Is efficiency really a top-level priority?](index.html#paper-efficiency) |

| Mục/đoạn paper | Trang | Giải thích và đối tượng | Slide |
|---|---|---|---|
| Abstract | PDF AAAI2023 1 | [Đọc tại chỗ](index.html#paper-abstract) —  | 1 |
| Introduction | PDF AAAI2023 1,2 | [Đọc tại chỗ](index.html#paper-introduction) —  | 1 |
| Moreover, while existing | PDF AAAI2023 1 | [Đọc tại chỗ](index.html#paper-intro-dms) —  | 3 |
| Preliminaries: TSF Problem Formulation | PDF AAAI2023 2 | [Đọc tại chỗ](index.html#paper-preliminaries) — Ký hiệu L×C→T×C; batch; IMS/DMS; hình ETTh2 của dự án | 3,4 |
| Transformer-Based LTSF Solutions | PDF AAAI2023 2,3 | [Đọc tại chỗ](index.html#paper-transformers) — Hình 1 (PDF tr.3) | 6 |
| Decoders: | PDF AAAI2023 3 | [Đọc tại chỗ](index.html#paper-decoders) — Hình1 (tr3), theo mục cha Transformer-Based LTSF Solutions | 6 |
| To validate this hypothesis, we present the simplest DMS | PDF AAAI2023 3,4 | [Đọc tại chỗ](index.html#paper-linear) — Công thức không đánh số: X̂ᵢ=WXᵢ (PDF tr.3,4); Hình2 (tr3), theo mục cha Baseline | 5 |
| Specifically, DLinear is a combination of a Decompo- | PDF AAAI2023 4,5 | [Đọc tại chỗ](index.html#paper-dlinear) — Diễn giải từ code: MA25, padding, hai nhánh; ví dụ giảng dạy K3; suy luận affine và tham số | 5 |
| Meanwhile, to boost the performance of LTSF-Linear | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-nlinear) — Diễn giải từ code: trừ/cộng mốc cuối; suy luận dịch mức | 5 |
| Dataset. | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-dataset) — Bảng 1 (PDF tr.4) | 7 |
| Evaluation metric. | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-metrics) — MAE/MSE, trung bình theo cửa sổ×horizon×kênh; z-score theo code | 8 |
| Compared methods. | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-methods) —  | 6 |
| Quantitative results. | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-quantitative) — Bảng 2 (PDF tr.4) | 9 |
| Qualitative results. | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-qualitative) — Hình 3 (PDF tr.5) | 8 |
| Can existing LTSF-Transformers extract temporal relations well from longer input sequences? | PDF AAAI2023 5 | [Đọc tại chỗ](index.html#paper-long-input) — Hình 4 (PDF tr.6) | 10 |
| What can be learned for long-term forecasting? | PDF AAAI2023 5,6 | [Đọc tại chỗ](index.html#paper-close-far) — Bảng 3 (PDF tr.5) | 10 |
| Can existing LTSF-Transformers preserve temporal order well? | PDF AAAI2023 6 | [Đọc tại chỗ](index.html#paper-order) — Bảng 5 (PDF tr.7) | 10 |
| Is efficiency really a top-level priority? | PDF AAAI2023 7 | [Đọc tại chỗ](index.html#paper-efficiency) — Bảng 8 (PDF tr.7) | 10 |
| Conclusion and Future Work | PDF AAAI2023 7 | [Đọc tại chỗ](index.html#paper-conclusion) —  | 1 |
| B.1. Data Descriptions | arXiv:2205.13504v3 9 | [Đọc tại chỗ](index.html#app-b1) —  | 7 |
| B.2. Implementation Details | arXiv:2205.13504v3 9 | [Đọc tại chỗ](index.html#app-b2) —  | 8 |
