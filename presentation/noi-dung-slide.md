# Dự báo chuỗi thời gian dài hạn

**Dùng khi thuyết trình.** Slide 1–12 giới thiệu bài báo và phần nhóm tái lập. Slide 13–18 trình bày độc lập phần cải tiến cho video Option 2 của Lab 3. Phần chữ, bảng và hình trước mỗi mục *Ghi chú người nói* là nội dung để chiếu. [Yêu cầu Lab 3, §3.2–3.4 và §4](../docs/assignment-and-paper/lab-03-guidelines.pdf#page=2)

### Slide 1 · Dự báo chuỗi thời gian dài hạn

*Are Transformers Effective for Time Series Forecasting?*  
Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu · AAAI 2023

Lab 3 · Nhập môn Học máy  
Phân tích họ mô hình LTSF-Linear, tái lập kết quả và cải tiến DLinear

**Ghi chú người nói**

Nhóm chọn bài báo vì tác giả đặt một câu hỏi có thể kiểm tra bằng thực nghiệm. Khi cần dự báo xa, một mô hình học trực tiếp từ các giá trị quá khứ có thể cạnh tranh đến đâu với Transformer? [Bài báo gốc, DOI 10.1609/aaai.v37i9.26317](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf)

### Slide 2 · Thành viên nhóm

| Thành viên | Phần việc |
|---|---|
| Khánh | Phân tích phương pháp và giải thích luồng xử lý của DLinear |
| Danh | Phân tích thí nghiệm trong bài báo và tái lập kết quả trên ETTh1 |
| Nguyên | Rà soát phần phương pháp và đánh giá mô hình trên dữ liệu chất lượng không khí Hà Nội |
| Khang | Rà soát phần thực nghiệm, chuẩn bị môi trường và hướng dẫn chạy lại |

**Ghi chú người nói**

Giới thiệu thành viên, sau đó chuyển sang câu hỏi nghiên cứu chung của nhóm. [Phân công phân tích bài báo](../docs/analysis_tasks/overall-plan.md) · [Phân công tái lập](../docs/implementation_tasks/overall-plan.md)

## 1. Bài toán và động cơ nghiên cứu

### Slide 3 · Bài toán dự báo chuỗi thời gian dài hạn

**Bài toán.** Từ lịch sử của nhiều đại lượng được ghi nhận theo thời gian, dự báo giá trị của từng đại lượng ở nhiều thời điểm tiếp theo. Một “bước” ứng với khoảng cách giữa hai lần ghi số liệu. Nếu ghi mỗi giờ, dự báo 24 bước là dự báo từng giờ của ngày kế tiếp. Một dự báo đủ xa giúp người dùng lên kế hoạch, chẳng hạn chuẩn bị nguồn điện cho những ngày nhu cầu tăng.

**Vì sao cần nghiên cứu?** Nhiều công trình dùng Transformer để dự báo cả đoạn tương lai trong một lần, trong khi một số mô hình đối chứng phải dự báo lần lượt từng bước. Sai số ở bước đầu có thể truyền sang các bước sau và ảnh hưởng đến cách đánh giá kiến trúc.

**Câu hỏi của bài báo.** Khi cả hai cùng dự báo trực tiếp nhiều bước, Transformer có dự báo chính xác hơn một mô hình tuyến tính đơn giản không?

**Ghi chú người nói**

Đây là bài toán hồi quy có giám sát. Các đoạn lịch sử cung cấp cả ví dụ lẫn đáp án, nhờ đó mô hình có thể học những quan hệ lặp lại giữa quá khứ và tương lai. Để kiểm tra phần đóng góp của kiến trúc, tác giả xây dựng một đối chứng tuyến tính cũng xuất toàn bộ khoảng dự báo trong một lần. [Bài báo, Introduction và Preliminaries](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=2)

### Slide 4 · Đầu vào và đầu ra của một dự báo

**Đầu vào** gồm `L` mốc lịch sử của `C` biến. **Đầu ra** là `T` giá trị tương lai cho mỗi biến. Khi huấn luyện, đoạn quan sát thực ngay sau lịch sử là nhãn để so với dự báo.

![Lịch sử và nhãn của cửa sổ test đầu tiên trên ETTh2](assets/etth2-input-output.png)

**Ví dụ ETTh2.** Từ 14 ngày số đo theo giờ của một máy biến áp, dự báo 4 ngày kế tiếp cho cả 7 biến. Kích thước một mẫu là **336 × 7 → 96 × 7**. Hình minh họa riêng nhiệt độ dầu.

**Ghi chú người nói**

Một “cửa sổ” là đoạn dữ liệu dùng cho một lần dự báo. Tại vạch dọc, mô hình chỉ biết đường xanh bên trái. Đường cam là nhiệt độ thực tế đã ghi nhận sau thời điểm đó. Đến phần demo, ta sẽ quay lại đúng 96 giờ này để xem hai mô hình dự báo được bao nhiêu. [Định nghĩa bài toán và cách tạo mẫu](../docs/analysis/01-method-analysis.md)

## 2. Kiến trúc và các phương pháp đối chứng

### Slide 5 · Ba kiến trúc của họ LTSF-Linear

![Sơ đồ Linear gốc với các quan sát quá khứ ở dưới và các dự báo ở trên](assets/zeng-figure-2.png)

Mỗi chấm dưới là một giá trị đã biết. Để dự báo một chấm trên, Linear nhân từng giá trị quá khứ với một trọng số đã học rồi cộng lại. Mô hình làm phép tính này cho mọi thời điểm cần dự báo. [Hình 2 của bài báo, tr. 3](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3)

| Mô hình | Cách tạo dự báo | Ý tưởng |
|---|---|---|
| **Linear** | Tính tổng có trọng số từ các quan sát quá khứ | Mỗi bước tương lai học một bộ trọng số cho các thời điểm trong quá khứ. |
| **NLinear** | Lấy số đo gần nhất làm mốc, dự báo mức thay đổi so với mốc đó rồi cộng lại mốc | Học mức thay đổi tương đối khi mặt bằng của chuỗi dịch chuyển. |
| **DLinear** | Làm mượt chuỗi bằng trung bình của 25 mốc lân cận. Dự báo riêng đường đã làm mượt và phần chênh so với đường đó, rồi cộng hai kết quả. | Cho xu hướng và dao động quanh xu hướng hai bộ trọng số riêng. |

**Ghi chú người nói**

Cả ba mô hình áp dụng cùng bộ trọng số cho các biến. Chẳng hạn, dự báo nhiệt độ dầu chỉ dùng lịch sử nhiệt độ dầu. Với NLinear, nếu toàn bộ cửa sổ tăng thêm 10 đơn vị, chuỗi sau khi trừ mốc cuối vẫn giống trước và dự báo cuối cùng cũng dịch lên 10. Với DLinear, phần dư có thể chứa nhịp lặp, biến động bất thường và nhiễu. Chính phép chiếu phần dư này là nơi nhóm sẽ thử giảm số tham số. [Bài báo, Hình 2 và mô tả ba biến thể](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Phân tích phương pháp của nhóm](../docs/analysis/01-method-analysis.md)

### Slide 6 · Các mô hình đối chứng trong bài báo

![Sơ đồ gốc các công đoạn từ chuỗi đầu vào đến dự báo trong họ Transformer](assets/zeng-figure-1.png)

Đọc hình từ trái sang phải. Mô hình chuẩn bị các số đo, biểu diễn chúng cùng thông tin thời gian, tìm quan hệ giữa các quan sát (*encoder*), rồi tạo dự báo (*decoder*). Mỗi màu ở hai cột cuối ứng với một kiến trúc. [Hình 1 của bài báo, tr. 3](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3)

| Phương pháp | Cách khai thác lịch sử |
|---|---|
| **Informer** | Chọn một số vị trí nổi bật trong chuỗi để so với các thời điểm khác, nhờ đó giảm số phép tính. |
| **Autoformer** | Tách xu hướng rồi tìm những đoạn có nhịp giống nhau khi dịch chuỗi về trước hoặc sau. |
| **FEDformer** | Tách xu hướng và phân tích các dao động lặp nhanh hoặc chậm bằng phép biến đổi Fourier. |
| **Pyraformer** | Xem chuỗi ở nhiều mức chi tiết để tìm quan hệ giữa các thời điểm gần nhau lẫn cách xa nhau. |
| **Closest Repeat** | Lặp giá trị cuối của từng biến cho mọi bước tương lai. Phương pháp này không cần huấn luyện. |

**Ghi chú người nói**

LogTrans cũng xuất hiện trong sơ đồ tổng quan. Bảng kết quả chính của tác giả chọn bốn Transformer liệt kê trên slide. Bốn Transformer cho phép kiểm tra liệu các cơ chế xử lý chuỗi dài có đem lại lợi thế về sai số. Repeat trả lời một câu hỏi cơ bản hơn. Nếu chỉ giữ nguyên giá trị vừa quan sát, việc học mô hình giúp ta dự báo tốt hơn bao nhiêu? Cùng với ba mô hình tuyến tính, đây là tám phương pháp có số liệu trong Bảng 2. [Bài báo, Compared methods](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)

## 3. Thực nghiệm của bài báo và phần nhóm tái lập

### Slide 7 · Quy mô và đặc điểm của chín bộ dữ liệu

| Bộ dữ liệu | Đại lượng quan sát | Khoảng cách giữa hai mốc | Số mốc mỗi bộ | Số biến |
|---|---|---|---:|---:|
| ETTh1, ETTh2 | Tải điện và nhiệt độ dầu tại hai trạm | 1 giờ | 17.420 | 7 |
| ETTm1, ETTm2 | Tải điện và nhiệt độ dầu tại hai trạm | 15 phút | 69.680 | 7 |
| Electricity | Điện năng tiêu thụ của khách hàng | 1 giờ | 26.304 | 321 |
| Traffic | Tỷ lệ chiếm dụng đường tại các cảm biến | 1 giờ | 17.544 | 862 |
| Weather | Các đại lượng khí tượng tại Jena | 10 phút | 52.696 | 21 |
| Exchange-Rate | Tỷ giá hối đoái | 1 ngày | 7.588 | 8 |
| ILI | Các chỉ số giám sát bệnh có triệu chứng giống cúm | 1 tuần | 966 | 7 |

**Ghi chú người nói**

Một mốc là một lần ghi nhận tất cả các biến. Số mẫu học phụ thuộc số cửa sổ lấy được từ các mốc này. Ví dụ, cùng dự báo 96 bước nhưng trên ETTh đó là bốn ngày, còn trên ETTm là một ngày. Tần suất 15 phút của ETTm lấy theo dữ liệu thực và phụ lục tác giả. [Bài báo, Bảng 1](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Đối chiếu nguồn và tần suất dữ liệu](../docs/analysis/02-experiment-analysis.md)

### Slide 8 · Quy trình đánh giá và ý nghĩa của sai số

- **Phạm vi so sánh.** Bảng 2 đánh giá 8 phương pháp ở 4 tầm dự báo trên mỗi bộ. Tám bộ dự báo 96, 192, 336 hoặc 720 lần ghi liên tiếp. Với dữ liệu theo giờ, đó là 4, 8, 14 hoặc 30 ngày. Riêng ILI dự báo 24, 36, 48 hoặc 60 tuần.
- **Chia theo thời gian.** Phần đầu của chuỗi dùng để học (train), phần kế tiếp để chọn phiên bản mô hình (validation), và phần cuối để chấm dự báo (test). Chỉ dùng train để tính trung bình và độ lệch chuẩn của từng biến.
- **Chấm trên toàn bộ test.** MAE cho biết dự báo thường lệch bao nhiêu, tính trung bình theo độ lệch tuyệt đối. MSE lấy bình phương từng độ lệch trước khi tính trung bình nên phạt nặng những lần sai nhiều. Cả hai càng thấp càng tốt.

![Điện tiêu thụ thực tế và dự báo của bốn mô hình trong ví dụ Electricity của tác giả](assets/zeng-figure-3.png)

Sau vạch đứt là đoạn cần dự báo. Đường đỏ sẫm là điện tiêu thụ thực tế đã chuẩn hóa. Ở cùng một giờ, khoảng cách theo chiều dọc từ đường dự báo tới đường đỏ chính là độ lệch đem chấm. [Hình 3 của bài báo, tr. 5](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)

**Ghi chú người nói**

Bốn bộ ETT dùng 12 tháng đầu để học, 4 tháng kế để chọn mô hình và 4 tháng tiếp theo để kiểm thử, mỗi tháng quy ước 30 ngày. Năm bộ còn lại chia xấp xỉ 70/10/20. MSE và MAE lấy trung bình qua cửa sổ, bước dự báo và biến trên thang chuẩn hóa. Các mô hình cùng dự báo trực tiếp nhưng có thể nhận lượng lịch sử khác nhau. Cấu hình mặc định là 336 bước cho họ tuyến tính và 96 cho Transformer, với thiết lập riêng cho ILI. [Bảng 2 và thiết lập thí nghiệm](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Phụ lục và giao thức được nhóm đối chiếu](../docs/analysis/02-experiment-analysis.md)

### Slide 9 · Kết quả so sánh các phương pháp trong bài báo

Trong **35/36** cặp *bộ dữ liệu × tầm dự báo* ở Bảng 2, MSE thấp nhất của ba mô hình tuyến tính thấp hơn MSE thấp nhất của bốn Transformer. Ba trường hợp dưới đây cho thấy vì sao vẫn cần xem từng đối chứng.

| MSE trên test | Traffic · 96 giờ | Exchange-Rate · 720 lần ghi tỷ giá theo ngày | ILI · 24 tuần |
|---|---:|---:|---:|
| Linear | **0,410** | 0,964 | 1,947 |
| NLinear | **0,410** | 1,033 | 1,683 |
| DLinear | **0,410** | **0,643** | 2,215 |
| FEDformer | 0,587 | 1,195 | 3,228 |
| Autoformer | 0,613 | 1,447 | 3,483 |
| Informer | 0,719 | 2,478 | 5,764 |
| Pyraformer | 2,085 | 1,943 | **1,420** |
| Closest Repeat | 2,723 | 0,823 | 6,587 |

**Ghi chú người nói**

Trên Traffic, cả ba mô hình tuyến tính cho cùng MSE và giảm khoảng 30% so với FEDformer. Trên Exchange-Rate, riêng việc lặp giá trị cuối đã vượt bốn Transformer, còn DLinear tiếp tục giảm lỗi. ILI ở 24 tuần là ngoại lệ khi so MSE trực tiếp với cả bốn Transformer. Con số 35/36 được đếm từ các ô MSE công bố, mỗi hàng chọn mô hình tốt nhất của từng họ. Theo chú thích bảng, tác giả triển khai ba mô hình tuyến tính, Pyraformer và Repeat, còn kết quả ba Transformer khác lấy từ công trình FEDformer. [Bài báo, Bảng 2, đủ 36 cấu hình và cả MSE/MAE](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

### Slide 10 · Nhìn lại nhiều ngày hơn có giúp dự báo điện tốt hơn?

**Thí nghiệm.** Bộ Electricity ghi điện tiêu thụ của khách hàng mỗi giờ. Tác giả yêu cầu các mô hình cùng dự báo **30 ngày kế tiếp**. Họ chỉ thay đổi lượng lịch sử mô hình được xem, từ **1 ngày** đến **30 ngày**.

![MSE khi tăng số giờ lịch sử, trong khi vẫn dự báo cùng 30 ngày điện tiêu thụ](assets/zeng-figure-4.png)

**Cách đọc.** Trục ngang là số giờ quá khứ được xem (24 giờ = 1 ngày, 720 giờ = 30 ngày). Trục dọc là MSE, càng thấp càng tốt. Theo ba đường có dấu hình thoi từ trái sang phải, cả ba mô hình tuyến tính đều giảm sai số. Informer (tam giác xanh đậm) lại có sai số cao hơn khi xem 30 ngày. [Hình 4 của bài báo, tr. 6](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6)

**Ghi chú người nói**

Điều thay đổi là số ngày quá khứ được cung cấp. Khoảng tương lai cần dự báo luôn dài như nhau. Trên bộ điện này, ba mô hình tuyến tính tận dụng được lịch sử dài hơn. Tác giả còn kiểm tra từng yếu tố bằng các thí nghiệm riêng.

- **Độ gần của lịch sử.** Cùng dự báo 30 ngày điện, FEDformer đạt MSE 0,251 khi xem 4 ngày gần nhất và 0,265 khi chỉ xem 4 ngày ngay trước khoảng đó. [Bảng 3, tr. 5](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)
- **Thứ tự thời gian.** Với tỷ giá ghi theo ngày, giữ các giá trị cũ nhưng đảo lộn thứ tự làm MSE của Linear tăng từ 0,080 lên 0,133 khi dự báo 96 lần ghi tiếp theo. Với giao thông ghi theo giờ, bỏ thông tin cho biết mỗi số đo đứng ở đâu trong chuỗi làm MSE của Informer tăng từ 0,719 lên 1,035 khi dự báo 4 ngày. [Bảng 5–6, tr. 7](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)
- **Kiến trúc và lượng dữ liệu học.** Khi rút gọn dần Informer xuống một lớp tuyến tính, MSE dự báo tỷ giá ở cùng tầm 96 lần ghi giảm từ 0,847 xuống 0,084. Trong một phép thử khác trên giao thông, FEDformer học từ một năm dữ liệu đạt MSE 0,568, so với 0,587 khi học từ toàn bộ tập huấn luyện rồi dự báo 4 ngày. [Bảng 4, tr. 6](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=6) · [Bảng 7, tr. 7](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)
- **Thời gian tạo dự báo.** Khi dùng 4 ngày lịch sử điện để dự báo 30 ngày, DLinear mất 0,4 mili giây, FEDformer mất 40,5 mili giây trên cùng GPU Titan Xp, trung bình 5 lần đo. [Bảng 8, tr. 7](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=7)

### Slide 11 · Tái lập dự báo trên dữ liệu máy biến áp ETTh1

**Kết quả bài báo công bố là MSE = 0,375 và MAE = 0,399.** Đây là sai số của DLinear khi dùng 14 ngày số đo theo giờ của một máy biến áp để dự báo 4 ngày tiếp theo cho cả 7 biến, gồm nhiệt độ dầu và các đại lượng phụ tải. [Bảng 2, hàng ETTh1, tầm 96 giờ, cột DLinear](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

| Nguồn kết quả trên tập kiểm thử | MSE · trung bình bình phương sai số | MAE · độ lệch tuyệt đối trung bình |
|---|---:|---:|
| Zeng và cộng sự công bố | 0,375 | 0,399 |
| Nhóm chạy lại trên 2.785 cửa sổ | 0,384144 | 0,404713 |
| Chênh lệch so với số công bố | +0,009144 | +0,005713 |

**Cách hiểu.** Các biến có đơn vị khác nhau nên mỗi biến được đưa về cùng thang đo trước khi chấm. MAE 0,399 nghĩa là dự báo lệch trung bình khoảng 0,4 độ lệch chuẩn của biến được dự báo. MSE cho trọng số lớn hơn cho những lần dự báo lệch nhiều. Cả hai sai số của nhóm đều cao hơn mức công bố một chút.

**Ghi chú người nói**

Mỗi cửa sổ có 96 giờ cần dự báo cho 7 biến. Nhóm so từng giá trị dự báo với số đo thật, rồi lấy trung bình qua cả 2.785 cửa sổ. Nhóm chạy mã PyTorch của tác giả trên CPU với seed 2021, dùng Adam, tốc độ học ban đầu 0,005 và lô 32 mẫu. Sau lượt học thứ tư, mô hình có MSE thấp nhất trên tập chọn mô hình (validation). Nhóm dùng bộ trọng số đó để chấm trên test và kiểm tra độc lập lại từ dự báo đã lưu. [Báo cáo tái lập và số đo đầy đủ](../docs/implementation/reproduction-etth1.md)

### Slide 12 · Đánh giá trên dữ liệu mới tại Hà Nội

**Dữ liệu mới.** Nhóm dùng 35.064 mốc giờ của 7 chất ô nhiễm tại Hà Nội. Nồng độ do CAMS ước tính, truy xuất qua Open-Meteo. DLinear dùng 14 ngày lịch sử cho mỗi lần dự báo.

| Tầm dự báo | MSE trên 7 biến | MAE trên 7 biến | MAE riêng của PM2.5 (µg/m³) |
|---|---:|---:|---:|
| 4 ngày | 0,782 | 0,561 | 18,47 |
| 8 ngày | 0,836 | 0,586 | 19,48 |
| 14 ngày | 0,861 | 0,598 | 19,96 |
| 30 ngày | 0,897 | 0,614 | 20,48 |

**Ghi chú người nói**

Hai cột giữa dùng dữ liệu chuẩn hóa. Cột cuối đổi về đơn vị nồng độ để đọc được ý nghĩa thực tế. Tại tầm 4 ngày, dự báo PM2.5 lệch trung bình 18,47 µg/m³ so với CAMS. Trong cửa sổ có MAE cao nhất, CAMS đạt đỉnh 165,8 µg/m³, còn giá trị lớn nhất mô hình dự báo là 77,3 µg/m³. Kết quả cho thấy sai số trung bình có thể che đi một đợt ô nhiễm bị đánh giá thấp. Mỗi bộ có đại lượng và thang chuẩn hóa riêng, nên chỉ so các tầm dự báo trong bảng Hà Nội. [Dữ liệu, bốn lần chạy và sai số trong từng cửa sổ](../docs/implementation/evaluation-new-dataset.md)

## 4. Cải tiến của nhóm và kết quả

### Slide 13 · Mục tiêu cải tiến DLinear

**Mô hình gốc.** DLinear tách lịch sử thành xu hướng và phần dư rồi dự báo từng phần. Với 336 giờ đầu vào và 96 giờ đầu ra, riêng lớp tuyến tính dự báo phần dư đã cần **32.352 trong tổng số 64.704 tham số**.

![DLinear gốc tách lịch sử thành xu hướng và phần dư, dự báo từng phần bằng một lớp tuyến tính rồi cộng lại.](assets/dlinear-goc.png)

**Giả thuyết của nhóm.** Nếu phần dư lặp lại theo ngày, các giá trị ở cùng một giờ qua nhiều ngày có thể dùng chung một phép dự báo. Chẳng hạn, để dự báo 8 giờ sáng, mô hình có thể học từ các lần 8 giờ sáng trong lịch sử và dùng những giờ vừa qua để hiệu chỉnh.

**Câu hỏi thực nghiệm.** Có thể giảm bao nhiêu tham số bằng cách này, và sai số thay đổi ra sao khi áp dụng cùng thiết kế trên các loại chuỗi khác nhau?

**Ghi chú người nói**

Đây là điểm bắt đầu cho video cải tiến. Với mỗi biến, lớp tuyến tính gốc học một trọng số cho mỗi cặp vị trí quá khứ và tương lai, cộng thêm một hệ số chệch cho mỗi bước ra. Ý tưởng tiết kiệm đến từ việc dùng chung trọng số giữa các giờ. Đổi lại, mô hình bị ràng buộc bởi chu kỳ ta chọn. [Mục tiêu và mô hình đối chứng của nhóm](../docs/implementation/benchmark-34.md)

### Slide 14 · Kiến trúc của mô hình cải tiến

Nhóm giữ cách DLinear tách chuỗi thành **xu hướng** và **phần dư** (số đo thực tế trừ xu hướng). Điểm thay đổi nằm ở cách dự báo phần dư. Với dữ liệu theo giờ, mô hình nhận 14 ngày lịch sử và dự báo 4 ngày tiếp theo.

![Nhánh xu hướng dùng lớp tuyến tính như DLinear gốc. Từ cùng phần dư, một đường qua Conv1D để dự báo theo chu kỳ, đường còn lại đọc trực tiếp 48 giờ gần nhất để hiệu chỉnh.](assets/dlinear-cai-tien.png)

| Nhánh | Thành phần | Cách hoạt động |
|---|---|---|
| Xu hướng (trend) | **Dự báo xu hướng** | Lấy trung bình 25 giờ lân cận để làm mượt chuỗi. Như trong DLinear, một lớp tuyến tính dùng 336 giờ của đường xu hướng để dự báo 96 giờ tiếp theo. |
| Phần dư (seasonal) | **Dự báo phần dư theo chu kỳ** | Hai lớp tích chập một chiều (Conv1D) dùng thông tin trong 9 giờ lân cận để điều chỉnh phần dư ở mỗi giờ. Mô hình xếp kết quả thành 14 ngày × 24 giờ, rồi gom các giá trị ở cùng một giờ qua 14 ngày. Cả 24 nhóm giờ dùng chung một lớp tuyến tính để dự báo 4 ngày tới. |
| Phần dư (seasonal) | **Hiệu chỉnh theo diễn biến gần nhất** | Một nhánh riêng đọc 48 giờ phần dư gần nhất, trước khi lọc bằng Conv1D. Nhánh này dùng một lớp ẩn 16 nút để tính mức điều chỉnh cho từng giờ trong 96 giờ sắp tới. |

**Dự báo cuối cùng** = xu hướng + phần dư theo chu kỳ + hiệu chỉnh ngắn hạn. Với cấu hình này, số tham số giảm từ **64.704 xuống 34.761**.

**Ví dụ minh họa.** Để dự báo nhiệt độ dầu lúc 8 giờ sáng mai, nhánh chu kỳ xem lại 8 giờ sáng của 14 ngày trước. Giả sử xu hướng dự báo là 30 °C, nhánh chu kỳ dự báo cao hơn nền 2 °C và nhánh ngắn hạn điều chỉnh giảm 1 °C. Nhiệt độ dự báo lúc 8 giờ là **30 + 2 − 1 = 31 °C**.

**Ghi chú người nói**

Trong hàm `SparseConvBypass.forward`, `cycles` gom các giá trị cùng giờ qua nhiều ngày, còn `recent` đọc 48 giờ liên tiếp gần nhất. Nhờ dùng chung trọng số, mô hình học một phép dự báo từ 14 ngày sang 4 ngày rồi áp dụng cho từng giờ trong ngày. Nhóm kế thừa ý tưởng tích chập và gom theo chu kỳ của SparseTSF, kết hợp chúng với nhánh xu hướng của DLinear và nhánh hiệu chỉnh ngắn hạn. [Mã mô hình](../scripts/forecast_models.py) · [SparseTSF, ICML 2024](https://proceedings.mlr.press/v235/lin24n.html)

### Slide 15 · Demo dự báo trên cùng một cửa sổ

Hai mô hình nhận đúng 336 giờ lịch sử ETTh2 đã xem ở slide 4. Hình phóng to **96 giờ tương lai** của kênh nhiệt độ dầu, với dự báo từ hai bộ trọng số nhóm đã huấn luyện.

![Nhiệt độ dầu quan sát và dự báo của hai mô hình trong cửa sổ test đầu tiên của ETTh2](assets/etth2-demo-forecast.png)

| Chấm trên toàn bộ 2.785 cửa sổ test, đủ 7 biến | MSE | MAE |
|---|---:|---:|
| DLinear | 0,298114 | 0,362509 |
| Bản cải tiến | 0,287109 | 0,352393 |

**Ghi chú người nói**

Theo đường đen qua bốn ngày. Cả hai dự báo đều nhận ra nhịp tăng giảm hằng ngày, nhưng các đỉnh chỉ khoảng 27–28 °C trong khi nhiệt độ thực lên khoảng 33–35 °C. Đường đen giải thích sai số ở một biến trong một mẫu. Bảng bên dưới trả lời câu hỏi rộng hơn bằng toàn bộ test ETTh2 trên thang chuẩn hóa. Nhóm chọn trọng số bằng validation trước khi chấm, ở epoch 6 cho DLinear và epoch 5 cho bản cải tiến. [Giao thức và kết quả kiểm thử](../docs/implementation/benchmark-34.md) · [Hàm tính sai số từ checkpoint](../scripts/benchmark_forecasting.py)

### Slide 16 · So sánh hai mô hình trên chín bộ dữ liệu

Mỗi hàng so **DLinear gốc** và **bản cải tiến** được huấn luyện từ đầu trên cùng dữ liệu. Mỗi lần dự báo bao phủ 96 lần ghi kế tiếp (4 ngày với dữ liệu theo giờ, 1 ngày với dữ liệu 15 phút). Riêng ILI dự báo 24 tuần. ΔMSE âm nghĩa là bản cải tiến giảm lỗi.

| Bộ dữ liệu | MSE gốc | MSE cải tiến | ΔMSE | MAE gốc | MAE cải tiến |
|---|---:|---:|---:|---:|---:|
| ETTh1 | 0,3709 | 0,3760 | +1,38% | 0,3924 | 0,3962 |
| ETTh2 | 0,2981 | 0,2871 | −3,69% | 0,3625 | 0,3524 |
| ETTm1 | 0,3014 | 0,3004 | −0,34% | 0,3462 | 0,3517 |
| ETTm2 | 0,1682 | 0,1723 | +2,44% | 0,2633 | 0,2666 |
| Electricity | 0,1745 | 0,1737 | −0,47% | 0,2832 | 0,2762 |
| Traffic | 0,5356 | 0,5692 | +6,27% | 0,4047 | 0,3944 |
| Weather | 0,1785 | 0,1781 | −0,25% | 0,2461 | 0,2442 |
| Exchange-Rate | 0,0855 | 0,0834 | −2,52% | 0,2039 | 0,2043 |
| ILI | 2,3527 | 2,8800 | +22,41% | 1,0858 | 1,2876 |

**Bản cải tiến giảm số tham số trên cả 9 bộ.** MSE giảm trên 5 bộ, MAE giảm trên 4 bộ. Hai chỉ số cùng giảm trên ETTh2, Electricity và Weather.

**Ghi chú người nói**

Nhóm huấn luyện 18 mô hình với seed 2021. Trong mỗi cặp, hai mô hình nhận cùng lịch sử (336 bước, riêng ILI là 104), cách chia tập, chuẩn hóa, lịch học và quy tắc chọn trọng số theo MSE validation. Trên Traffic và Electricity, hai mô hình cùng lấy một cửa sổ train mỗi 24 bước ở mỗi epoch và đổi giờ bắt đầu qua các epoch. Cả chín bộ đều dùng toàn bộ validation và test. Hàng ETTh1 dùng DLinear huấn luyện lại theo giao thức này. Trên Traffic, MAE giảm nhưng MSE tăng, nên đánh giá lợi ích sẽ phụ thuộc vào việc ứng dụng coi trọng độ lệch trung bình hay phạt nặng những sai số lớn. [Bảng kết quả chi tiết và cấu hình của 18 lần chạy](../docs/implementation/benchmark-34.md)

### Slide 17 · Sai số dự báo trên dữ liệu theo tuần

Bộ ILI ghi nhận số lượt khám có triệu chứng giống cúm **mỗi tuần một lần**. Hai điểm liền nhau trên đường đen cách nhau đúng 7 ngày. Trong ví dụ này, tuần 1 (19/02/2019) ghi nhận **44.161 lượt**, tuần 2 (26/02) ghi nhận **44.044 lượt**. Đến tuần 12 (07/05), con số đã lên tới **111.361 lượt**.

![Bên trái là số lượt khám thực tế và dự báo trong một ví dụ ILI. Bên phải là MSE của hai mô hình trên toàn bộ tập kiểm thử ILI.](assets/ili-du-bao-va-mse.png)

**Mô hình sai ở đâu?** Ở đỉnh tuần 12 trên hình trái, DLinear dự báo khoảng 56.033 lượt, bản cải tiến chỉ dự báo khoảng 47.936 lượt. Hình phải cho thấy khi chấm trên **toàn bộ tập kiểm thử**, MSE tăng từ **2,3527 lên 2,8800**, tức bản cải tiến có sai số bình phương trung bình **cao hơn DLinear 22,41%**.

**Chu kỳ đã chọn có thể ảnh hưởng thế nào?** Với dữ liệu theo giờ, nhóm chọn chu kỳ 24 để gom các số đo cùng giờ mỗi ngày. Khi áp dụng con số 24 cho dữ liệu theo tuần, mô hình lại gom **tuần 1 với tuần 25**, **tuần 2 với tuần 26** trong lịch sử. Hai tuần trong mỗi cặp cách nhau gần nửa năm. Một tuần có thể đang ở đợt cao điểm, còn tuần kia có ít lượt khám. Nếu mô hình học dự báo từ các tuần khác nhau như vậy, nó có thể ước tính quá thấp số lượt khám khi nhu cầu thực tế tăng mạnh.

**Ghi chú người nói**

Hình trái minh họa một lần dự báo cho một chỉ số. Vùng xám là lịch sử đã biết, bên phải vùng xám là 24 tuần cần dự báo. Để tính hai cột ở hình phải, nhóm so dự báo với giá trị thật trên thang chuẩn hóa, bình phương từng độ lệch rồi lấy trung bình trên 170 cửa sổ × 24 tuần × 7 chỉ số. Mức tăng 22,41% là chênh lệch của hai số trung bình này. Khi nhóm phân tích riêng các tuần theo mức thay đổi so với tuần trước, khoảng 86% phần MSE tăng thêm đến từ những quan sát có mức thay đổi trong ngưỡng thường gặp của dữ liệu huấn luyện (từ phân vị 90 trở xuống). Sai số tăng cả ở nhiều tuần ngoài đỉnh minh họa.

Vấn đề cần kiểm tra là các tuần được ghép với nhau có diễn biến giống nhau đến đâu. Trên số lượt khám thực tế trong tập huấn luyện, một tuần có nhiều lượt khám thường gần với một tuần cũng có nhiều lượt khám ở cùng thời điểm năm trước hơn là ở thời điểm cách đó 24 tuần. Tương quan giữa số lượt của hai tuần là +0,451 khi cách nhau 52 tuần và −0,118 khi cách nhau 24 tuần. Điều này gợi ý thử chu kỳ một năm. Nhóm cần huấn luyện lại với cả hai chu kỳ để biết lựa chọn 24 tuần giải thích được bao nhiêu trong mức tăng MSE. [Phân tích lỗi trên ILI](../docs/implementation/model-behavior-34.md) · [Kết quả so sánh hai mô hình](../docs/implementation/benchmark-34.md)

### Slide 18 · Kết luận và hướng kiểm chứng

- **Từ bài báo.** Khi đánh giá dự báo dài hạn, một lớp tuyến tính dự báo trực tiếp là mốc đối chứng đáng dùng. Trong phần lớn cấu hình được khảo sát, ít nhất một biến thể tuyến tính đạt MSE thấp hơn bốn Transformer.
- **Từ cải tiến của nhóm.** Dùng chung trọng số theo chu kỳ giúp giảm **26,1–46,3% số tham số** trên chín bộ. Mức tiết kiệm này đi kèm kết quả dự báo trái chiều, từ MSE giảm 3,69% đến tăng 22,41%.
- **Bước kiểm chứng tiếp theo.** Với dữ liệu tuần, thử cả chu kỳ 24 tuần và 52 tuần, dùng tập validation để chọn rồi chấm trên một đoạn thời gian mới. Huấn luyện nhiều lần với các giá trị khởi tạo khác nhau để xem mức chênh lệch có lặp lại.

**Ghi chú người nói**

Nếu mục tiêu là thu nhỏ mô hình, nhóm đã đo được mức giảm tham số ở mọi cấu hình. Nếu mục tiêu là giữ độ chính xác, cần kiểm tra chu kỳ ở đúng tần suất dữ liệu và tiêu chí sai số của ứng dụng. Benchmark hiện dùng một seed và một tầm dự báo cho mỗi bộ. ETTh1 và ETTh2 cũng đã được xem trong giai đoạn chọn kiến trúc. Muốn kết luận thêm về tốc độ, cần đo thời gian suy luận của chính hai mô hình trên cùng phần cứng. [Phạm vi so sánh và giới hạn thực nghiệm](../docs/implementation/benchmark-34.md)
