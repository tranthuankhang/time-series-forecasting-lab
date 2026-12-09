# Dự báo chuỗi thời gian dài hạn

**Dùng khi thuyết trình.** Slide 1–10 giới thiệu bài toán, kiến trúc và thực nghiệm của bài báo. Slide 11–20 trình bày phần cải tiến (`Improve? → Result?`) cho Lab 3 Option 2. Phần chữ, bảng và hình trước mỗi mục *Ghi chú người nói* / *Script thuyết trình* là nội dung để chiếu trên Canva. [Yêu cầu Lab 3, §3.2–3.4 và §4](../docs/assignment-and-paper/lab-03-guidelines.pdf#page=2)

### Slide 1 · Dự báo chuỗi thời gian dài hạn

*Are Transformers Effective for Time Series Forecasting?*
Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu · AAAI 2023

Lab 3 · Nhập môn Học máy
Phân tích họ mô hình LTSF-Linear và cải tiến DLinear

**Ghi chú người nói**

Nhóm chọn bài báo vì tác giả đặt một câu hỏi có thể kiểm tra bằng thực nghiệm. Khi cần dự báo xa, một mô hình học trực tiếp từ các giá trị quá khứ có thể cạnh tranh đến đâu với Transformer? [Bài báo gốc, DOI 10.1609/aaai.v37i9.26317](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf)

### Slide 2 · Thành viên nhóm

| Thành viên | Phần việc                                                                                                 |
| ------------ | ----------------------------------------------------------------------------------------------------------- |
| Khánh       | Phân tích phương pháp và giải thích luồng xử lý của DLinear                                     |
| Danh         | Phân tích thí nghiệm trong bài báo và tái lập kết quả trên ETTh1                                |
| Nguyên      | Rà soát phần phương pháp và đánh giá mô hình trên dữ liệu chất lượng không khí Hà Nội |
| Khang        | Rà soát phần thực nghiệm, chuẩn bị môi trường và hướng dẫn chạy lại                         |

**Ghi chú người nói**

Giới thiệu thành viên, sau đó chuyển sang câu hỏi nghiên cứu chung của nhóm. [Phân công phân tích bài báo](../docs/analysis_tasks/overall-plan.md) · [Phân công tái lập](../docs/implementation_tasks/overall-plan.md)

## 1. Bài toán và động cơ nghiên cứu

### Slide 3 · Bài toán dự báo chuỗi thời gian dài hạn

- **Bài toán:** Từ lịch sử nhiều biến theo thời gian, dự báo đồng thời nhiều bước tương lai (ví dụ: dữ liệu theo giờ → 24 bước = 1 ngày).
- **Bối cảnh:** Nhiều mô hình Transformer dự báo cả đoạn tương lai trong một lần, thay vì dự báo cuốn chiếu từng bước dễ cộng dồn sai số.
- **Câu hỏi của bài báo:** Khi cùng dự báo trực tiếp nhiều bước, **Transformer có chính xác hơn một mô hình tuyến tính đơn giản không?**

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

| Mô hình         | Cách tạo dự báo                                                                                                                                                      | Ý tưởng                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| **Linear**  | Tính tổng có trọng số từ các quan sát quá khứ                                                                                                                  | Mỗi bước tương lai học một bộ trọng số cho các thời điểm trong quá khứ. |
| **NLinear** | Lấy số đo gần nhất làm mốc, dự báo mức thay đổi so với mốc đó rồi cộng lại mốc                                                                       | Học mức thay đổi tương đối khi mặt bằng của chuỗi dịch chuyển.            |
| **DLinear** | Làm mượt chuỗi bằng trung bình của 25 mốc lân cận. Dự báo riêng đường đã làm mượt và phần chênh so với đường đó, rồi cộng hai kết quả. | Cho xu hướng và dao động quanh xu hướng hai bộ trọng số riêng.               |

**Ghi chú người nói**

Cả ba mô hình áp dụng cùng bộ trọng số cho các biến. Chẳng hạn, dự báo nhiệt độ dầu chỉ dùng lịch sử nhiệt độ dầu. Với NLinear, nếu toàn bộ cửa sổ tăng thêm 10 đơn vị, chuỗi sau khi trừ mốc cuối vẫn giống trước và dự báo cuối cùng cũng dịch lên 10. Với DLinear, phần dư có thể chứa nhịp lặp, biến động bất thường và nhiễu. Chính phép chiếu phần dư này là nơi nhóm sẽ thử giảm số tham số. [Bài báo, Hình 2 và mô tả ba biến thể](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Phân tích phương pháp của nhóm](../docs/analysis/01-method-analysis.md)

### Slide 6 · Các mô hình đối chứng trong bài báo

![Sơ đồ gốc các công đoạn từ chuỗi đầu vào đến dự báo trong họ Transformer](assets/zeng-figure-1.png)

Đọc hình từ trái sang phải. Mô hình chuẩn bị các số đo, biểu diễn chúng cùng thông tin thời gian, tìm quan hệ giữa các quan sát (*encoder*), rồi tạo dự báo (*decoder*). Mỗi màu ở hai cột cuối ứng với một kiến trúc. [Hình 1 của bài báo, tr. 3](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3)

| Phương pháp           | Cách khai thác lịch sử                                                                                            |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| **Informer**       | Chọn một số vị trí nổi bật trong chuỗi để so với các thời điểm khác, nhờ đó giảm số phép tính. |
| **Autoformer**     | Tách xu hướng rồi tìm những đoạn có nhịp giống nhau khi dịch chuỗi về trước hoặc sau.                |
| **FEDformer**      | Tách xu hướng và phân tích các dao động lặp nhanh hoặc chậm bằng phép biến đổi Fourier.              |
| **Pyraformer**     | Xem chuỗi ở nhiều mức chi tiết để tìm quan hệ giữa các thời điểm gần nhau lẫn cách xa nhau.          |
| **Closest Repeat** | Lặp giá trị cuối của từng biến cho mọi bước tương lai. Phương pháp này không cần huấn luyện.      |

**Ghi chú người nói**

LogTrans cũng xuất hiện trong sơ đồ tổng quan. Bảng kết quả chính của tác giả chọn bốn Transformer liệt kê trên slide. Bốn Transformer cho phép kiểm tra liệu các cơ chế xử lý chuỗi dài có đem lại lợi thế về sai số. Repeat trả lời một câu hỏi cơ bản hơn. Nếu chỉ giữ nguyên giá trị vừa quan sát, việc học mô hình giúp ta dự báo tốt hơn bao nhiêu? Cùng với ba mô hình tuyến tính, đây là tám phương pháp có số liệu trong Bảng 2. [Bài báo, Compared methods](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)

## 3. Thực nghiệm của bài báo

### Slide 7 · Quy mô và đặc điểm của chín bộ dữ liệu

| Bộ dữ liệu | Đại lượng quan sát                                      | Khoảng cách giữa hai mốc | Số mốc mỗi bộ | Số biến |
| ------------- | ------------------------------------------------------------ | ---------------------------- | ----------------: | --------: |
| ETTh1, ETTh2  | Tải điện và nhiệt độ dầu tại hai trạm              | 1 giờ                       |            17.420 |         7 |
| ETTm1, ETTm2  | Tải điện và nhiệt độ dầu tại hai trạm              | 15 phút                     |            69.680 |         7 |
| Electricity   | Điện năng tiêu thụ của khách hàng                    | 1 giờ                       |            26.304 |       321 |
| Traffic       | Tỷ lệ chiếm dụng đường tại các cảm biến           | 1 giờ                       |            17.544 |       862 |
| Weather       | Các đại lượng khí tượng tại Jena                    | 10 phút                     |            52.696 |        21 |
| Exchange-Rate | Tỷ giá hối đoái                                         | 1 ngày                      |             7.588 |         8 |
| ILI           | Các chỉ số giám sát bệnh có triệu chứng giống cúm | 1 tuần                      |               966 |         7 |

**Ghi chú người nói**

Một mốc là một lần ghi nhận tất cả các biến. Số mẫu học phụ thuộc số cửa sổ lấy được từ các mốc này. Ví dụ, cùng dự báo 96 bước nhưng trên ETTh đó là bốn ngày, còn trên ETTm là một ngày. Tần suất 15 phút của ETTm lấy theo dữ liệu thực và phụ lục tác giả. [Bài báo, Bảng 1](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Đối chiếu nguồn và tần suất dữ liệu](../docs/analysis/02-experiment-analysis.md)

### Slide 8 · Quy trình đánh giá và ý nghĩa của sai số

- **Phạm vi:** 8 phương pháp × 4 tầm dự báo (`96, 192, 336, 720` bước; riêng `ILI` là `24, 36, 48, 60` tuần).
- **Chia theo thời gian:** `Train` → `Validation` → `Test` (chỉ fit chuẩn hóa trên `Train`).
- **Thước đo (càng thấp càng tốt):** `MAE` đo độ lệch tuyệt đối trung bình; `MSE` bình phương độ lệch nên phạt nặng các sai số lớn.

![Điện tiêu thụ thực tế và dự báo của bốn mô hình trong ví dụ Electricity của tác giả](assets/zeng-figure-3.png)

Sau vạch đứt là đoạn cần dự báo. Đường đỏ sẫm là điện tiêu thụ thực tế đã chuẩn hóa. Ở cùng một giờ, khoảng cách theo chiều dọc từ đường dự báo tới đường đỏ chính là độ lệch đem chấm. [Hình 3 của bài báo, tr. 5](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=5)

**Ghi chú người nói**

Bốn bộ ETT dùng 12 tháng đầu để học, 4 tháng kế để chọn mô hình và 4 tháng tiếp theo để kiểm thử, mỗi tháng quy ước 30 ngày. Năm bộ còn lại chia xấp xỉ 70/10/20. MSE và MAE lấy trung bình qua cửa sổ, bước dự báo và biến trên thang chuẩn hóa. Các mô hình cùng dự báo trực tiếp nhưng có thể nhận lượng lịch sử khác nhau. Cấu hình mặc định là 336 bước cho họ tuyến tính và 96 cho Transformer, với thiết lập riêng cho ILI. [Bảng 2 và thiết lập thí nghiệm](../docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4) · [Phụ lục và giao thức được nhóm đối chiếu](../docs/analysis/02-experiment-analysis.md)

### Slide 9 · Kết quả so sánh các phương pháp trong bài báo

Trong **35/36** cặp *bộ dữ liệu × tầm dự báo* ở Bảng 2, MSE thấp nhất của ba mô hình tuyến tính thấp hơn MSE thấp nhất của bốn Transformer. Ba trường hợp dưới đây cho thấy vì sao vẫn cần xem từng đối chứng.

| MSE trên test | Traffic · 96 giờ | Exchange-Rate · 720 lần ghi tỷ giá theo ngày | ILI · 24 tuần |
| -------------- | -----------------: | ------------------------------------------------: | --------------: |
| Linear         |    **0,410** |                                             0,964 |           1,947 |
| NLinear        |    **0,410** |                                             1,033 |           1,683 |
| DLinear        |    **0,410** |                                   **0,643** |           2,215 |
| FEDformer      |              0,587 |                                             1,195 |           3,228 |
| Autoformer     |              0,613 |                                             1,447 |           3,483 |
| Informer       |              0,719 |                                             2,478 |           5,764 |
| Pyraformer     |              2,085 |                                             1,943 | **1,420** |
| Closest Repeat |              2,723 |                                             0,823 |           6,587 |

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

## 4. Cải tiến của nhóm và kết quả

### Slide 11 · Từ điểm yếu của DLinear đến thiết kế 3 mảnh ghép

- **Nhắc lại `DLinear` gốc:** Đầu vào `336h` tách thành 2 nhánh song song — **`Xu hướng` (`336 → 96`) + `Phần dư` (`336 → 96`)**.
- **Động cơ cải tiến nhánh `Phần dư`:** Ma trận đặc `336 → 96` tốn **`32.352` tham số** vì nối mọi cặp giờ quá khứ với mọi giờ tương lai.
- **Nếu chỉ gập `24h` thuần theo pha (lấy ý tưởng từ *SparseTSF*):** Giảm mạnh tham số nhưng thiết kế còn **2 điểm cần bù**:
  1. *Thiếu ngữ cảnh lân cận:* Mỗi cột giờ đứng riêng, chưa nhìn trực tiếp các giờ liền trước/liền sau.
  2. *Chưa có đường đọc liền mạch cuối cửa sổ:* Cần đường đọc trực tiếp `48` giá trị phần dư gần nhất sát thời điểm dự báo.
- **Giải pháp của nhóm — phối hợp 3 mảnh ghép:**
  - **Gập `24h` (`60` tham số):** Giữ nhịp lặp theo ngày & cắt giảm phần lớn tham số.
  - **Thêm `Conv1D` (`+45` tham số):** Vá điểm mù 1 — trượt kính lúp `9` giờ qua cả `14` ngày để giữ ngữ cảnh lân cận.
  - **Thêm `Bypass 48h` (`+2.304` tham số):** Vá điểm mù 2 — đường tắt phi tuyến đọc thẳng `2` ngày gần nhất sát thời điểm dự báo.

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Ở slide trước, ta thấy nhìn lịch sử dài hơn giúp mô hình tuyến tính dự báo tốt hơn. Nhưng khi nhìn vào bên trong `DLinear` gốc, nhóm thấy một câu hỏi lớn: **có cần nối từng giờ trong 336 giờ quá khứ với từng giờ trong 96 giờ tương lai không?**"
>
> *[Dừng 1 nhịp · Chỉ vào phần Điểm yếu của DLinear]*  
> "Cách nối đặc đó làm riêng nhánh phần dư tốn tới **32.352 tham số**. Động cơ của nhóm là giảm bớt số tham số đó bằng cách áp dụng ý tưởng gập bảng theo pha `24` giờ (kế thừa từ *SparseTSF*) để các ngày dùng chung một quy luật."
>
> *[Chỉ vào 2 điểm cần bù]*  
> "Tuy nhiên, **nếu chỉ gập 24 giờ thuần túy thì thiết kế còn 2 điểm cần bù**: thứ nhất là **thiếu ngữ cảnh các giờ lân cận** — cùng là 8 giờ sáng 25 °C nhưng chưa thấy ngay trước đó chuỗi đang đi lên hay tụt xuống; thứ hai là **chưa có đường đọc liền mạch 48 giờ gần nhất** sát thời điểm dự báo."
>
> *[Chốt 3 mảnh ghép]*  
> "Chính vì vậy, nhóm không chọn một mảnh đơn lẻ mà ghép 3 phần bổ trợ cho nhau: **Gập 24 giờ** để nén tham số và giữ nhịp dài hạn, **`Conv1D`** để vá điểm mù lân cận, và **`Bypass 48 giờ`** để vá biến động sát hiện tại. Cụ thể cách nén tham số và hành vi từng nhánh hoạt động ra sao, mời thầy và các bạn xem ở 2 slide tiếp theo."

### Slide 12 · Ý tưởng cốt lõi: Vì sao giảm được gần hết tham số phần dư?

- **Tham số là gì?** Là các **con số (trọng số)** mô hình phải học và lưu lại để nhân với dữ liệu quá khứ khi dự báo.
- **DLinear gốc nối kiểu "ai cũng nối với ai":** **336 giờ quá khứ × 96 giờ tương lai + 96 = 32.352 tham số** chỉ riêng cho phần dư.
- **Cách gập bảng 24 giờ:** Xếp 336 giờ thành **14 ngày × 24 cột giờ**. Mỗi cột giờ chỉ nhìn đúng cột của mình (`14 → 4`) và **cả 24 cột dùng chung 1 bộ quy tắc** → chỉ còn **60 tham số** (`14 × 4 + 4`).

![Minh họa gập 336 giờ thành bảng 14×24 và dùng chung phép chiếu tuyến tính 14→4 cho cả 24 cột](assets/folding-24h-grid.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Từ ý tưởng 3 mảnh ghép vừa nêu ở slide trước, trước hết hãy đi sâu vào mảnh nền tảng đầu tiên: **tại sao cách gập bảng 24 giờ lại giảm được gần hết tham số của nhánh phần dư?**"

> *[Dừng 1 nhịp · Chỉ tay vào khái niệm tham số]*
> "Trước hết, **tham số** ở đây chính là **số lượng con số trọng số mà mô hình phải học và ghi nhớ**. Với `DLinear` gốc, để biến 336 giờ thành 96 giờ cho riêng nhánh phần dư, nó phải học **32.352 con số** theo kiểu nối chéo toàn bộ — giờ nào cũng nối với giờ nào."
>
> *[Chỉ vào bảng lưới 14×24 màu cam]*
> "Nhóm nhận thấy chuỗi theo giờ có nhịp lặp theo ngày. Hãy tưởng tượng **một quán cà phê muốn đoán 8 giờ sáng mai có đông khách không**: ta mở sổ 14 ngày, xếp mỗi ngày thành một hàng, rồi **nhìn thẳng xuống cột 8 giờ**. Vẫn là cột 8 giờ đó, giờ ta áp vào dữ liệu nhiệt độ hay điện: thay vì nối chéo tất cả, mô hình chỉ lấy **14 giá trị cùng giờ để đoán 4 ngày tới**, và **cả 24 khung giờ dùng chung đúng một phép tính** `14 → 4`. Nhờ vậy, nhánh này rút từ **32.352 tham số xuống chỉ còn đúng 60 tham số**."

*Khi chỉ hình:* Phép chiếu dùng chung cho từng cột của bảng phần dư đã lọc (nên dự báo 08:00 và 09:00 vẫn khác nhau khi đầu vào khác nhau). Ý tưởng gập chu kỳ kế thừa từ [SparseTSF, ICML 2024](https://proceedings.mlr.press/v235/lin24n.html).

### Slide 13 · Hành vi mô hình cải tiến: Ba đường phối hợp dự báo

- **1. Nhánh Xu hướng (`32.352` tham số):** Giữ nguyên như `DLinear`, giữ **mặt bằng tổng thể** đi chậm qua nhiều ngày.
- **2. Nhánh Chu kỳ qua `Conv1D` (`45 + 60` tham số):** `Conv1D` lướt qua **9 giờ lân cận** để bắt hướng tăng/giảm quanh từng giờ, rồi mới **gập 24 giờ** (`14 → 4`).
- **3. Nhánh `Bypass 48 giờ` (`2.304` tham số):** Đọc riêng **2 ngày gần nhất** trước `Conv1D` để bù ngay biến động bất thường sát hiện tại.

![Sơ đồ kiến trúc SparseConvBypass gồm nhánh xu hướng, nhánh chu kỳ qua Conv1D và nhánh hiệu chỉnh ngắn hạn 48 giờ](assets/dlinear-cai-tien.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Nhưng nếu chỉ gập thẳng cột 8 giờ lại thì mô hình sẽ **bị mù các giờ xung quanh** — ví dụ hai buổi sáng đều 25 °C lúc 8 giờ, nhưng một ngày vừa tăng vọt từ 20 °C lên, còn ngày kia đang tụt từ 30 °C xuống."
>
> *[Chỉ vào 3 đường trên sơ đồ kiến trúc]*
> "Vì vậy, mô hình cải tiến phối hợp **ba hành vi rõ rệt**:
> - **Thứ nhất, nhánh Xu hướng trên cùng** giữ nguyên `32.352` tham số của `DLinear` để giữ ổn định cái nền đi chậm.
> - **Thứ hai, nhánh Chu kỳ ở giữa**: trước khi gập bảng 24 giờ, dữ liệu đi qua lớp **`Conv1D` lướt qua 9 giờ lân cận** (chỉ tốn **45 tham số**) để mỗi điểm giờ mang theo dấu hiệu *đang đi lên hay đi xuống*, rồi mới qua phép gập **60 tham số**.
> - **Thứ ba, nhánh Bypass dưới cùng**: đọc liền mạch **48 giờ gần nhất** (tốn **2.304 tham số**) để phản ứng nếu hai ngày vừa rồi có biến động lệch khỏi thói quen 14 ngày."

### Slide 14 · Mức giảm tham số & Ví dụ phối hợp 3 nhánh

- **Tổng tham số nhánh phần dư:** giảm **92,6%** (`32.352 → 2.409` = `45 + 60 + 2.304`).
- **Tổng toàn mô hình:** giảm **46,3%** (`64.704 → 34.761` tham số, cấu hình theo giờ `336 → 96`).
- **Ví dụ dự báo lúc 8 giờ sáng mai:** Nền xu hướng **30 °C** + nhịp chu kỳ qua `Conv1D` **+2 °C** + biến động 48h gần nhất **−1 °C** = **31 °C**.

![So sánh số tham số: DLinear gốc 64.704 tham số so với bản cải tiến 34.761 tham số, giảm 46,3%](assets/param-reduction.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> *[Chỉ vào biểu đồ thanh ngang so sánh số tham số]*
> "Cộng cả ba mảnh phần dư lại chỉ tốn **2.409 tham số** thay vì **32.352** — **cắt giảm 92,6% nhánh phần dư**, giúp tổng kích thước mô hình giảm **46,3%** từ **64.704 xuống 34.761 tham số**."
>
> *[Dừng 1 nhịp · Chỉ vào ví dụ số cuối slide]*
> "Ví dụ thực tế lúc ghép kết quả dự báo 8 giờ sáng mai: nền xu hướng dự báo **30 °C**, nhánh chu kỳ qua `Conv1D` cộng **+2 °C**, nhánh biến động 48 giờ gần nhất bù **−1 °C** → cộng lại ra kết quả cuối **31 °C**."

*Khi giảng viên hỏi về code & tốc độ:* Cài đặt trong `SparseConvBypass.forward` tại [forecast_models.py](../scripts/forecast_models.py). Cả `Conv1D` (hai lớp `k=5, padding=2`, vùng tiếp nhận 9 bước hai phía bên trong cửa sổ lịch sử) lẫn `moving_avg` (đệm lặp biên) đều chỉ xử lý trong nội bộ 336 giờ lịch sử đã quan sát trước thời điểm dự báo, **không rò rỉ tương lai**; lớp cuối `conv_out` và `bypass_out` đều khởi tạo bằng `0`; với Weather (`P=144`) và ETTm (`P=96`), code đệm đầu chuỗi `(-L) % P` bước để căn pha với `origin`. Về tốc độ: giảm 46,3% giúp **nén bộ nhớ trọng số**, còn trong pilot ETTh2 (CPU M3 Pro, 1 luồng, batch 1) thời gian mỗi forward tăng từ `0,0700 ms` lên `0,1532 ms` (`~2,19×`) do thêm `Conv1D` và đổi layout.

### Slide 15 · ETTh2 theo từng giờ dự báo: Ngày 1 tăng 1,5%, ngày 4 giảm 7,3% so với DLinear

- **Ngày 1 (giờ 1–24):** MSE cao hơn **+1,5%** (`0,1714 → 0,1740`)
- **Ngày 4 (giờ 73–96):** MSE **giảm −7,3%** (`0,3775 → 0,3499`)
- **Gộp cả 4 ngày:** **−3,69% MSE** (`0,2981 → 0,2871`) và **−2,79% MAE** (`0,3625 → 0,3524`) trên **2.785 cửa sổ × 7 biến** (seed 2021).

![MSE chuẩn hóa gộp 7 biến theo từng bước dự báo từ giờ 1 đến giờ 96 trên tập kiểm thử ETTh2](assets/etth2-error-by-horizon.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Vậy khi chạy thực tế trên tập `ETTh2`, **hành vi của mô hình thay đổi theo khoảng thời gian dự báo như thế nào?**"
>
> *[Chỉ vào trục ngang từ 0 đến 96 giờ]*
> "Trục ngang là số giờ dự báo trước: điểm 24 là sai số tại đúng giờ thứ 24, lấy trung bình trên **2.785 lần dự báo × 7 biến**. Ở **ngày đầu tiên (giờ 1–24)**, hai đường bám sát nhau, bản cải tiến **cao hơn 1,5%** MSE."
>
> *[Dừng 1 nhịp · Chỉ vào đoạn cuối từ giờ 73 đến 96]*
> "Nhưng khi sang đến **ngày thứ tư (giờ 73–96)** — dù sai số của cả hai mô hình đều tăng so với ngày 1 — bản cải tiến ở lượt chạy `seed 2021` này vẫn **có MSE thấp hơn `DLinear` gốc tới 7,3%**. Tính chung cả 4 ngày, MSE giảm **3,69%** và MAE giảm **2,79%**." [Phân tích theo khoảng dự báo](../docs/implementation/model-behavior-34.md) · [Hình dự báo 1 cửa sổ dự phòng](assets/etth2-demo-forecast.png)

### Slide 16 · Thêm từng nhánh thay đổi MSE thế nào trên 3 bộ dữ liệu?

- Chạy trên **cùng thiết lập đánh giá (`drop_last=False`, `seed 2021`)** như bảng 9 bộ ở Slide 17 trên **3 bộ dữ liệu khác nhau**:
  - **`Hà Nội` (Không khí đô thị — 35.064 giờ):** `Gập 24h` thuần tăng MSE (`+0,35%`), thêm từng nhánh đều giảm dần và **đủ `Conv1D + Bypass` thấp nhất (`−1,05%`)**.
  - **`ETTh1` (Máy biến áp 1 — 17.420 giờ):** `+ Conv1D` tăng `+2,19%`, **`+ Bypass` kéo về sát `DLinear` (`+0,00%`, `0,370875` vs `0,370864`)**, còn bản đủ tăng `+1,38%`.
  - **`ETTh2` (Máy biến áp 2 — 17.420 giờ):** **`+ Conv1D`** (`−1,13%`) và bản **đủ `Conv1D + Bypass` giảm sâu nhất (`−3,69%`)**. *(Lưu ý: giữ nguyên checkpoint benchmark `ETTh2` và đặt phần hiệu chỉnh `conv_out = 0` lúc test làm MSE vọt `+29,8%`, đặt `Bypass = 0` lúc test giảm nhẹ `−3,5%`; còn khi train lại từ đầu bỏ `Bypass` thì `ETTh2` lại kém hơn bản đủ: `0,2948` vs `0,2871`).*

![Biểu đồ 3 panel so sánh chênh lệch MSE so với DLinear gốc qua 4 cấu hình trên Hà Nội, ETTh1 và ETTh2](assets/ablation-3-datasets.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Nhiều bạn sẽ hỏi: **tại sao lại kết hợp cả `Conv1D` lẫn `Bypass` — giữ một nhánh thôi có tốt hơn không?** Để kiểm tra công bằng trên **cùng thiết lập đánh giá (`drop_last=False`, `seed 2021`)** như bảng 9 bộ phía sau, nhóm chạy đủ **4 cấu hình** trên **3 bộ dữ liệu khác nhau**:"
>
> *[Chỉ vào tên 3 tập trên 3 panel]*
> "**`Hà Nội`** là chuỗi ô nhiễm đô thị có nhiều biến động ngắn hạn; **`ETTh1`** và **`ETTh2`** là hai trạm biến áp theo giờ nhưng cho phản ứng khá khác nhau khi thêm từng nhánh."
>
> *[Dừng 1 nhịp · Chỉ vào hàng xanh dương trên cả 3 panel]*
> "Điều đầu tiên thấy rõ: nếu chỉ dùng **Gập 24h thuần** (xanh dương), mô hình **tăng MSE so với `DLinear` gốc trên cả 3/3 tập** (`+0,35%`, `+1,21%`, `+0,68%`). Tức là gập chu kỳ đơn thuần chưa đủ."
>
> *[Chỉ từng điểm mạnh/yếu trên 3 panel]*
> "Khi lắp thêm các nhánh phụ: trên **`Hà Nội`**, càng ghép đủ càng giảm lỗi — từ `+0,35%` xuống **`−1,05%`**. Trên **`ETTh1`**, **`Bypass`** kéo lỗi về sát nút **`+0,00%`**, trong khi bản đủ tăng `+1,38%`. Còn trên **`ETTh2`**, bản đủ giảm sâu nhất tới **`−3,69%`**."
>
> *[Chốt ý slide]*
> "Như vậy, ở lượt chạy này, bản đủ đạt MSE tốt nhất trên **2/3 bộ (`Hà Nội` và `ETTh2`)**. Nhóm giữ đủ cả 3 nhánh làm cấu hình chung thống nhất để kiểm tra tiếp trên toàn bộ 9 bộ chuẩn ở slide sau." [Báo cáo ablation đồng nhất](../docs/implementation/unified-ablation-hanoi-34.md) · [Chi tiết thử nghiệm tắt nhánh](../docs/implementation/model-behavior-34.md)

### Slide 17 · Toàn cảnh 9 bộ dữ liệu: Ít tham số hơn 9/9 bộ, chính xác tùy dữ liệu

- **Giảm tham số 9/9 bộ:** giảm **26,1% – 46,3%** tùy tần suất dữ liệu.
- **Độ chính xác (`seed 2021`, `drop_last=False`):**
  - **Giảm cả ΔMSE lẫn ΔMAE trên 3 bộ:** `ETTh2` (`−3,69%` MSE), `Electricity` (`−0,47%` MSE), `Weather` (`−0,25%` MSE); tổng cộng **5/9 bộ** giảm MSE và **4/9 bộ** giảm MAE.
  - **Các trường hợp tăng lỗi:** `Traffic` giảm MAE (`−2,54%`) nhưng tăng MSE (`+6,27%`, cùng dùng `P=24` giờ); `ILI` tăng MSE (`+22,41%`).

![Chênh lệch phần trăm MSE và MAE trên chín bộ dữ liệu so với DLinear gốc](assets/nine-datasets-delta.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Khi mở rộng kiểm tra trên **cả 9 bộ dữ liệu chuẩn của bài báo**, vạch 0 ở giữa chính là `DLinear` gốc — dấu nằm **bên trái vạch 0 nghĩa là sai số giảm**."
>
> *[Dừng 1 nhịp · Chỉ vào tổng thể 9 hàng và hai loại dấu trên hình]*
> "Điểm thắng chắc chắn nhất là **mô hình ít tham số hơn trên cả 9/9 bộ dữ liệu**, cắt giảm từ **26,1% đến 46,3%**. Nhìn vào **chấm tròn xanh (MSE)** và **hình thoi cam (MAE)**: `MAE` tính ngang nhau mọi sai số, còn `MSE` bình phương sai số lên nên **phạt nặng các sai số lớn**. Khi cả hai dấu tổng hợp đều nằm bên trái vạch 0 như `ETTh2`, `Electricity` và `Weather`, nghĩa là **cả hai thước đo cùng cải thiện** — tổng cộng **5/9 bộ giảm MSE** và **4/9 bộ giảm MAE**."
>
> *[Dừng 1 nhịp · Chỉ vào dòng Traffic có 2 dấu tách xa hai bên vạch 0, và dòng ILI]*
> "Còn hai ca đáng chú ý:
> - Trên **`Traffic`** (vẫn dùng `P=24` giờ), hai dấu tách xa về hai phía: **hình thoi cam (MAE)** giảm `2,54%` nhưng **chấm tròn xanh (MSE)** lại tăng `6,27%`. Giả thuyết hợp lý là khi gặp một số ít đỉnh dao động lớn, phần sai lệch lớn bị `MSE` bình phương lên khiến tổng MSE tăng — điều này cần kiểm tra thêm theo từng giờ và từng cảm biến.
> - Còn **`ILI` ở dưới cùng tăng `+22,41%`**, nhóm sẽ mổ xẻ ở Slide 19." [Bảng điểm đầy đủ 9 bộ](../docs/implementation/benchmark-34.md)

*Ghi chú đồng nhất thiết lập:* Toàn bộ Slide 16, 17 và 18 đều chạy trên **cùng thiết lập đánh giá (`drop_last=False`, `seed 2021`)** (riêng benchmark 9 bộ chạy trên Ryzen/WSL 2–3 luồng, còn ablation và Hà Nội chạy trên macOS 1 luồng; ΔMSE của `ETTh1 +1,38%` và `ETTh2 −3,69%` khớp nhau ở độ làm tròn 2 chữ số).

### Slide 18 · Dữ liệu mới: Chất lượng không khí Hà Nội (4–30 ngày)

- **Bộ dữ liệu mới (bắt buộc theo §3.3):** **35.064 mốc giờ** (01/12/2022–30/11/2026), **7 biến chất ô nhiễm** (nồng độ ước tính CAMS qua Open-Meteo, mục tiêu `pm2_5`).
- **So sánh song song 4–30 ngày (cùng giao thức `drop_last=False`, `seed 2021`):**
  - **`MSE z` 7 biến:** Bản cải tiến thắng ở **3/4 tầm dự báo** — **4 ngày** (`0,7778 → 0,7697`, `−1,05%`), **8 ngày** (`0,8377 → 0,8298`, `−0,95%`), **30 ngày** (`0,8965 → 0,8895`, `−0,78%`); riêng **14 ngày** tăng nhẹ (`0,8616 → 0,8678`, `+0,72%`).
  - **`MAE` riêng `PM2.5` (μg/m³):** Hai mô hình bám sát nhau từ **4 đến 30 ngày** (`18,43 vs 18,44` · `19,53 vs 19,60` · `19,96 vs 20,32` · `20,46 vs 20,51`), `DLinear` gốc nhỉnh hơn nhẹ ở cả 4 tầm.

![So sánh DLinear gốc và bản cải tiến trên Hà Nội qua 4 tầm dự báo 4, 8, 14, 30 ngày theo MSE 7 biến và MAE PM2.5](assets/hanoi-pilot-comparison.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Ngoài 9 bộ của bài báo, nhóm đánh giá đầy đủ cặp mô hình trên **bộ dữ liệu mới về chất lượng không khí Hà Nội** qua **cả 4 tầm dự báo từ 4 đến 30 ngày**, theo đúng cùng giao thức chuẩn."
>
> *[Chỉ panel trái — MSE tổng hợp 7 biến]*
> "Ở hình bên trái là **MSE chuẩn hóa gộp cả 7 chất ô nhiễm** (mỗi tầm được huấn luyện riêng và lấy trung bình qua toàn bộ số giờ dự báo — ví dụ mốc 30 ngày là trung bình qua cả `720` bước): dù **giảm gần một nửa số tham số**, bản cải tiến vẫn **đạt MSE thấp hơn `DLinear` gốc ở 3 trên 4 tầm** — giảm `1,05%` ở 4 ngày, `0,95%` ở 8 ngày, và `0,78%` ở **30 ngày**. Riêng mốc 14 ngày tăng nhẹ `0,72%`."
>
> *[Dừng 1 nhịp · Chỉ panel phải — MAE riêng PM2.5]*
> "Tuy nhiên, nhìn trung thực sang hình bên phải cho riêng chỉ số **`PM2.5` (đơn vị μg/m³)**: hai mô hình bám rất sát nhau qua cả 4 tầm (`18,4` lên `20,5 μg/m³`), nhưng **`DLinear` gốc vẫn nhỉnh hơn nhẹ ở cả 4/4 mốc** (chênh khoảng `0,01` đến `0,37 μg/m³`). Như vậy bản cải tiến có lợi thế ở MSE gộp 7 biến (3/4 tầm), còn riêng MAE `PM2.5` thì DLinear nhỉnh hơn." [Đánh giá dữ liệu Hà Nội §3.3](../docs/implementation/evaluation-new-dataset.md) · [Số liệu đồng nhất Hà Nội 4–30 ngày](../docs/implementation/unified-ablation-hanoi-34.md)

### Slide 19 · Điểm yếu thực tế trên dữ liệu tuần `ILI`

- **Điểm yếu 1 — Cấu hình `P=24` tuần không hợp dữ liệu tuần `ILI`:** Gập `24` bước lên dữ liệu tuần làm MSE tăng **+22,41%** (`2,3527 → 2,8800`), trong khi tương quan trên chuỗi gốc `ILITOTAL` ở `24` tuần là `−0,118`, còn **`52` tuần** là `+0,451` (gợi ý thử tiếp `P=52`); `86,1%` phần chênh lệch MSE tăng thêm nằm ở nhóm phần tử có mức thay đổi giữa `2` tuần `≤ P90` của tập train.
- **Điểm yếu 2 — Vẫn hụt đỉnh minh họa (kế thừa từ `DLinear` gốc):** Ở đỉnh test minh họa tại bước `12` (**`111.361 lượt ghi nhận hội chứng giống cúm`**), cả **`DLinear` gốc (`56.033`)** lẫn **bản cải tiến (`47.936`)** đều dự báo thấp hơn rất nhiều.

![Trái: một cửa sổ dự báo minh họa có đỉnh ở bước thứ 12 (111.361 lượt ghi nhận hội chứng giống cúm). Phải: MSE chuẩn hóa gộp 7 biến trên toàn tập kiểm thử ILI.](assets/ili-du-bao-va-mse.png)

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> "Để kết thúc phần trình bày một cách khách quan, nhóm phân tích thẳng **điểm yếu thực tế** trên bộ dữ liệu tuần `ILI` trước khi tổng kết các đánh đổi:"
>
> *[Dừng 1 nhịp · Chỉ vào hình cột bên phải của ILI]*
> "**Điểm yếu thứ nhất — cấu hình `P=24` tuần cho kết quả kém trên dữ liệu tuần `ILI`:** `ILI` ghi nhận theo **tuần**. Khi áp `P=24` tuần, MSE tăng **22,41%** (`86,1%` phần chênh lệch tăng thêm nằm ở nhóm có mức thay đổi giữa 2 tuần `≤ P90` của tập train). Trên chuỗi gốc `ILITOTAL`, tương quan ở `24` tuần bị âm `−0,118`, còn ở `52` tuần là `+0,451` — đây là cơ sở để nhóm **gợi ý thử tiếp `P=52` tuần**."
>
> *[Dừng 1 nhịp · Chỉ vào đỉnh 111.361 ở hình trái của ILI]*
> "**Điểm yếu thứ hai — vẫn hụt ở các đỉnh đột biến:** Ở cửa sổ minh họa trên tập test, khi số lượt ghi nhận hội chứng giống cúm vọt lên **111.361 lượt**, cả `DLinear` gốc (**56.033**) lẫn bản cải tiến (**47.936**) đều đoán thấp hơn rất nhiều."

### Slide 20 · Tổng kết Đánh đổi, Ứng dụng & Hướng phát triển

| Được gì? | Đánh đổi gì? | Minh họa thực tế trong bài |
| :--- | :--- | :--- |
| **Gọn trọng số (`−26,1%` đến `−46,3%`)** | **Chậm hơn trên CPU (`~2,19×`)** | Pilot `ETTh2` (M3 Pro, 1 luồng, median forward batch 1): `0,0700 ms → 0,1532 ms`. |
| **Giảm lỗi trên 5/9 bộ (trình bày đại diện `seed 2021`)** | **Phụ thuộc `P` & cần mở rộng nhiều seed cho các bộ còn lại** | `ILI` (`P=24` tuần) tăng `+22,41%` MSE; trong báo cáo đã kiểm tra bổ sung 3 seed trên `ETTh1`, `ETTh2`, `Hà Nội` (ổn định `3/3` seed trên `ETTh2` và `Hà Nội`, `1/3` trên `ETTh1`). |
| **Cải thiện thêm nhờ nhánh phụ ở 2/3 bộ ablation** | **Thêm siêu tham số cần chỉnh** | Trên `ETTh2`, đặt `Bypass=0` lúc test giảm `−3,5%` nhưng train lại thiếu `Bypass` lại kém hơn (`0,2948` vs `0,2871`). |

- **Lợi thế ứng dụng thực tế:** Giảm gần một nửa số tham số giúp **tiết kiệm dung lượng lưu trữ trọng số** (ví dụ ở cấu hình `ETTh2`, riêng trọng số FP32 giảm từ khoảng **`253 KiB` xuống `136 KiB`**) — đây là điểm thuận lợi khi muốn đưa mô hình lên các hệ thống nhiều cảm biến hoặc thiết bị có bộ nhớ hạn chế (sau khi đo thêm RAM đỉnh và tốc độ trên thiết bị đích).
- **Hướng phát triển tiếp theo:**
  1. **Kiểm chứng chắc chắn hơn:** Thử `52` tuần cho `ILI` và mở rộng chạy nhiều `seed` cho toàn bộ các bộ dữ liệu còn lại (bên cạnh kết quả 3 seed đã chạy cho `ETTh1`, `ETTh2`, `Hà Nội`).
  2. **Tự nhận biết nhịp lặp:** Để mô hình tự tìm đúng chu kỳ (`24 giờ`, `7 ngày`, `52 tuần`...) thay vì người dùng tự điền tay.
  3. **Bắt đỉnh bất thường tốt hơn:** Kết hợp thêm thông tin đã biết tại thời điểm dự báo (dự báo thời tiết, ngày lễ, giờ cao điểm) và ưu tiên phạt nặng khi đoán sai lúc tăng vọt (`ILI`, `Traffic`, `PM2.5`).

**Script thuyết trình (có nhịp dừng & chỗ nhấn)**

> *[Chỉ lần lượt vào 3 hàng của bảng Đánh đổi]*
> "Tóm lại, cải tiến của nhóm là một **sự đánh đổi có chủ đích**:
> - **Thứ nhất**, giảm `26–46%` tham số giúp nhẹ dung lượng lưu trữ, nhưng trên phép đo pilot `ETTh2` (CPU M3 Pro, 1 luồng, median batch 1) thì suy luận chậm hơn khoảng `2,19×` (`0,0700 → 0,1532 ms`).
> - **Thứ hai**, gập chu kỳ đòi hỏi đặt đúng `P` (như bài học `ILI` tăng `22,41%`). Các biểu đồ trình bày hôm nay lấy `seed 2021` làm đại diện (`5/9` bộ giảm MSE, trong đó `ETTh1/ETTh2` từng xem ở pilot); ngoài ra trong báo cáo nhóm cũng đã kiểm tra bổ sung qua 3 seed trên `ETTh1`, `ETTh2` và `Hà Nội`, cho thấy mô hình giảm lỗi ổn định ở `3/3` seed trên `ETTh2` và `Hà Nội`.
> - **Thứ ba**, mô hình có thêm siêu tham số (`P`, `Bypass`), và như thấy ở Slide 16, đặt `Bypass = 0` lúc test trên `ETTh2` giảm nhẹ `3,5%` nhưng train lại thiếu `Bypass` lại cho MSE cao hơn (`0,2948` vs `0,2871`)."
>
> *[Dừng 1 nhịp · Chỉ vào 2 dòng Lợi thế ứng dụng & Hướng phát triển]*
> "Về **giá trị ứng dụng**, việc giảm gần một nửa trọng số (như ở `ETTh2` rút từ khoảng **`253 KiB` xuống `136 KiB`**) là lợi thế rõ ràng khi lưu trữ trên thiết bị bộ nhớ nhỏ — chỉ cần đo thêm tốc độ và RAM thực tế trên thiết bị đích. Trong tương lai, nhóm muốn đi theo **3 hướng rõ ràng**: thứ nhất là **thử `52` tuần cho `ILI` và mở rộng kiểm chứng nhiều `seed` cho toàn bộ các bộ dữ liệu còn lại**; thứ hai là **để mô hình tự nhận biết nhịp lặp** thay vì tự điền tay; và thứ ba là **bổ sung thêm thông tin sẵn có (như dự báo thời tiết, ngày lễ)** cùng cách phạt nặng hơn ở các đỉnh bất thường để bắt các đợt biến động mạnh tốt hơn. Cảm ơn thầy và các bạn đã lắng nghe!" [Phân tích lỗi ILI](../docs/implementation/model-behavior-34.md) · [Bảng benchmark](../docs/implementation/benchmark-34.md) · [Kiểm tra 3 seed](../docs/implementation/multi-seed-34.md)
