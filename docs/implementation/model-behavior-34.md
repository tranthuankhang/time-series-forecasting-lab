# Khi nào bản cải tiến DLinear dự báo tốt hơn?

Trên chín bộ dữ liệu của bài báo, **Sparse + Conv1D + bypass dùng ít tham số hơn trên cả chín bộ**. Với dữ liệu theo giờ, số tham số giảm **46,3%**. Về độ chính xác, kết quả phụ thuộc cả bộ dữ liệu lẫn thời điểm cần dự báo. **Trên ETTh2, mô hình cải tiến thua nhẹ ở ngày đầu nhưng thắng rõ ở ngày cuối. Trên ILI, nó dự báo thấp đáng kể ở một đỉnh và có MSE cao hơn ở cả bảy kênh.**

Các hình dùng lượt chạy **seed 2021**. Mỗi mô hình học riêng trên từng bộ. Nhóm chọn checkpoint bằng MSE validation thấp nhất rồi tính kết quả bên dưới trên **test**. MSE và MAE dùng dữ liệu chuẩn hóa theo thống kê của train, riêng Hình 3 đổi dự báo về đơn vị gốc. [Giao thức, số mẫu và bảng điểm](benchmark-34.md) · [Số liệu gốc](evidence/benchmark-34.json)

## 1. Mô hình nhìn vào những phần nào của lịch sử?

Lấy ETTh2 làm ví dụ. Mô hình quan sát **14 ngày (336 giờ)** và phải dự báo **4 ngày (96 giờ)**. DLinear lấy trung bình trượt 25 bước làm xu hướng, rồi lấy giá trị quan sát trừ xu hướng để có **phần dư** (*seasonal* trong code). Cải tiến giữ cách dự báo xu hướng và thay cách đọc phần dư.

| Đường đi của tín hiệu | Ví dụ khi cần dự báo lúc 8 giờ sáng | Tác dụng mà nhóm muốn kiểm tra |
|---|---|---|
| **Gập theo chu kỳ 24 giờ** | Xếp 14 ngày thành 14 hàng, mỗi hàng 24 giờ. Lớp tuyến tính nhìn dọc cột 8 giờ qua các ngày. Cả 24 cột dùng chung trọng số. | Khai thác nhịp lặp trong ngày bằng ít tham số. |
| **Conv1D trước khi gập** | Giá trị đưa vào cột 8 giờ có thể mang theo thông tin của các giờ lân cận trong lịch sử. Hai lớp kernel 5 liên tiếp cho vùng tiếp nhận 9 bước trên phần dư. | Phân biệt hai buổi sáng có cùng mức lúc 8 giờ nhưng diễn biến quanh đó khác nhau. |
| **Bypass 48 giờ** | Một nhánh riêng đọc liền mạch 48 giá trị phần dư gần nhất, trước Conv1D, rồi cộng phần hiệu chỉnh vào dự báo của từng giờ tương lai. | Cho mô hình cơ hội phản ứng với biến động mới xuất hiện ở cuối cửa sổ. |

**Vì sao giảm được gần nửa số tham số?** Ở cấu hình theo giờ, DLinear dùng **32.352** tham số cho phép chiếu phần dư từ 336 sang 96 bước. Sau khi gập, mỗi pha chỉ cần chiếu 14 ngày sang 4 ngày bằng **60** tham số dùng chung. Conv1D thêm **45**, bypass thêm **2.304**, còn nhánh xu hướng vẫn dùng **32.352**. Tổng cộng là **34.761** so với **64.704**. Mức giảm thực tế trên chín bộ dao động từ **26,1% đến 46,3%**. [Mã kiến trúc](../../scripts/forecast_models.py) · [Bảng tham số từng bộ](benchmark-34.md)

## 2. Nhìn toàn cảnh qua chín bộ dữ liệu

![Chênh lệch phần trăm của MSE và MAE trên từng bộ so với DLinear](evidence/model-behavior/01-nine-datasets.png)

**Hình 1.** Mỗi hàng là một bộ dữ liệu. Đọc từ vạch 0 ở giữa: điểm nằm bên trái nghĩa là chỉ số đó giảm so với DLinear, bên phải nghĩa là tăng. Hai mô hình dùng cùng các cửa sổ test trong mỗi hàng.

- **ETTh2, Electricity và Weather** có cả hai chỉ số cùng giảm. ETTh2 có mức giảm MSE lớn nhất (**3,69%**). Hai bộ còn lại giảm MSE dưới 0,5%.
- **Traffic** cho thấy việc chọn chỉ số làm thay đổi cách đọc kết quả. MAE giảm từ **0,4047 xuống 0,3944**, trong khi MSE tăng từ **0,5356 lên 0,5692**. Trung bình độ lệch tuyệt đối nhỏ hơn, nhưng khi bình phương để phạt nặng các lỗi lớn, tổng điểm lại xấu đi. Hai con số này chưa cho biết lỗi lớn xảy ra ở cảm biến nào.
- **ILI** là trường hợp cần giải thích nhất: MSE tăng **22,41%**. Tổng cộng, bản cải tiến giảm MSE trên **5/9** bộ và giảm MAE trên **4/9** bộ. Quy mô tham số giảm nhất quán hơn mức thay đổi độ chính xác.

## 3. Sai số thay đổi theo khoảng cách dự báo

![MSE theo từng giờ dự báo của ETTh2 và từng tuần dự báo của ILI](evidence/model-behavior/02-error-by-horizon.png)

**Hình 2.** Điểm ở giờ 24 là sai số khi dự báo trước **đúng 24 giờ**, lấy trung bình trên mọi cửa sổ test và mọi kênh. Hai biểu đồ dùng trục dọc riêng. So hai đường **trong cùng một biểu đồ**. Bảng dưới gộp các bước thành từng khoảng để dễ trình bày.

| Tập test | Khoảng dự báo | MSE DLinear | MSE cải tiến | Điều quan sát được |
|---|---|---:|---:|---|
| ETTh2 · 2.785 cửa sổ | Giờ 1–24 | 0,1714 | 0,1740 | Ngày đầu, bản cải tiến kém nhẹ. |
| ETTh2 | Giờ 73–96 | 0,3775 | 0,3499 | Ngày cuối, MSE giảm khoảng **7,3%**. |
| ILI · 170 cửa sổ | Tuần 1–6 | 1,0530 | 1,6915 | Sai số đã tăng ngay ở sáu tuần đầu. |
| ILI | Tuần 19–24 | 3,2221 | 3,9836 | Khoảng dự báo xa vẫn có sai số cao hơn. |

Trên **ETTh2**, cả hai mô hình đều khó dự báo ngày thứ tư hơn ngày đầu. Điểm mạnh tương đối của bản cải tiến xuất hiện ở khoảng xa, dù kiến trúc có một nhánh chuyên đọc lịch sử gần. Trên **ILI**, MSE tăng ở cả bảy kênh khi xét toàn bộ 24 tuần. Ví dụ, ở kênh tổng số lượt ghi nhận ILI (`ILITOTAL`), MSE chuẩn hóa tăng từ **4,366 lên 5,375**.

## 4. Một đỉnh cụ thể trông như thế nào?

![Đường quan sát và hai đường dự báo 24 tuần cho kênh ILITOTAL](evidence/model-behavior/03-ili-forecast.png)

**Hình 3.** Phần nền xám hiển thị 12 tuần cuối của lịch sử, trong tổng số 104 tuần mà mô hình được xem. Tuần 0 là ngày **12/02/2019**. Từ tuần 1, đường đen là quan sát thực tế, đường xanh là dự báo của DLinear, đường cam nét đứt là dự báo của bản cải tiến. Trục dọc là số lượt ghi nhận ILI trong dữ liệu.

Cả hai đường dự báo đều đi lên trong giai đoạn đầu và đều **ước lượng thiếu độ cao của đỉnh**. Ở tuần thứ 12 (07/05/2019), thực tế đạt **111.361 lượt**. DLinear dự báo khoảng **56.033**, bản cải tiến khoảng **47.936**. Nhìn vào đây, người xem có thể phân biệt được *đoán đúng chiều tăng* với *đoán đúng biên độ*. Trong cả cửa sổ 24 tuần này, MAE tương ứng khoảng **28.442** và **31.867 lượt**.

**Cách chọn ví dụ:** lấy đỉnh cao nhất của `ILITOTAL` trên test, rồi chọn cửa sổ sao cho đỉnh rơi vào bước dự báo thứ 12 (cửa sổ số 121 nếu đếm từ 0). Đây là ví dụ về hành vi ở một đỉnh lớn. Kết luận chung cho ILI dựa trên toàn bộ 170 cửa sổ ở Hình 2.

## 5. Vì sao MSE tăng mạnh trên ILI?

Có hai câu hỏi khác nhau. **Khi nào dự báo khó với cả hai mô hình?** Và **nhóm quan sát nào đóng góp nhiều nhất vào khoảng cách giữa chúng?** Để kiểm tra, với từng kênh, lấy độ lớn thay đổi giữa hai tuần thực tế liên tiếp, rồi tính ngưỡng phân vị 90 (P90) bằng các thay đổi trong **train**. Chẳng hạn, ngưỡng của `ILITOTAL` là khoảng 2.746 lượt. Trên test, gắn mỗi nhãn vào nhóm vượt ngưỡng hoặc nhóm còn lại theo kênh của nó. Đây là cách phân tích lỗi sau dự báo, nhãn tương lai chỉ dùng để chấm điểm.

![MSE của DLinear và bản cải tiến trên ILI, chia theo độ lớn thay đổi tuần của giá trị thực](evidence/model-behavior/04-ili-weekly-change.png)

**Hình 4.** Đơn vị đếm là một bộ *(cửa sổ, tuần dự báo, kênh)*. Có 170 × 24 × 7 = **28.560** phần tử. Các cửa sổ chồng lấn nên cùng một tuần thực tế có thể xuất hiện ở nhiều khoảng dự báo. MSE trong bảng cùng dùng thang chuẩn hóa của benchmark.

| Độ lớn thay đổi tuần của nhãn test | Số phần tử | MSE DLinear | MSE cải tiến | Phần đóng góp vào chênh MSE chung |
|---|---:|---:|---:|---:|
| Nhỏ hơn hoặc bằng P90 của kênh | 21.745 (76,1%) | 1,6050 | 2,2012 | **86,1%** |
| Vượt P90 của kênh | 6.815 (23,9%) | 4,7386 | 5,0458 | **13,9%** |

**Điểm yếu quan sát được.** Khi giá trị thực thay đổi mạnh, cả hai mô hình đều khó dự báo. Tuy nhiên, mức thua DLinear của bản cải tiến trải rộng hơn các đỉnh. Ở nhóm dưới hoặc bằng ngưỡng, bản cải tiến tăng khoảng **0,5963 MSE** và nhóm này chiếm hơn ba phần tư số phần tử. Ở nhóm vượt ngưỡng, khoảng cách chỉ khoảng **0,3072**. Lấy tỷ trọng mỗi nhóm nhân với chênh MSE của nhóm rồi cộng lại thu được **+0,5273**, tức **+22,41%** so với DLinear. Một tuần có số lượt ghi nhận cao vẫn có thể thuộc nhóm thay đổi ít nếu tuần trước cũng cao.

**Giả thuyết về chu kỳ.** ILI ghi theo tuần, nên phép gập ghép các quan sát cách nhau **24 tuần**. Trên chuỗi `ILITOTAL` gốc của 676 tuần train, tương quan Pearson giữa giá trị hiện tại và giá trị trễ 24 tuần là **−0,118**, còn ở độ trễ 52 tuần là **+0,451**. Cùng một pha 24 tuần vì thế có thể ghép những đoạn diễn biến khác nhau. Đây là dấu hiệu ở một kênh trên chuỗi gốc, trong khi nhánh gập đọc phần dư đã lọc. Muốn kiểm tra nguyên nhân, có thể so chu kỳ 24 và 52 bằng cùng số seed và cùng validation, sau đó đánh giá trên đoạn thời gian chưa dùng để chọn chu kỳ.

## 6. Conv1D và bypass đã học được gì?

Để đo ảnh hưởng của từng nhánh, nhóm dùng lại checkpoint và can thiệp ngay ở bước dự báo. Giữ nguyên toàn bộ trọng số, lần lượt đặt **đầu ra của một nhánh** bằng 0 và tính lại MSE trên toàn bộ test. Khi tắt phần hiệu chỉnh Conv1D, phần dư gốc vẫn đi vào phép gập. Khi tắt bypass, đường Conv1D và gập chu kỳ vẫn hoạt động. Kết quả đo được như sau.

| MSE test | Mô hình đầy đủ | Tắt hiệu chỉnh Conv1D | Tắt bypass |
|---|---:|---:|---:|
| ETTh2 | **0,2871** | 0,3727 | 0,2771 |
| ILI | **2,8800** | 2,7624 | 2,7307 |

**Trên ETTh2**, khi bỏ tín hiệu Conv1D đã học, MSE tăng khoảng **29,8%** so với chính mô hình đầy đủ. Khi bỏ tín hiệu bypass, MSE lại giảm khoảng **3,5%**. **Trên ILI**, tắt riêng từng nhánh đều làm MSE giảm so với checkpoint đầy đủ, nhưng cả hai con số vẫn cao hơn mức **2,3527** của DLinear gốc.

Phép thử cho biết ảnh hưởng của **tín hiệu đang được cộng vào dự báo** ở checkpoint này. Muốn kết luận một kiến trúc bỏ bypass sẽ học tốt hơn, cần train lại nó từ đầu với cùng giao thức và nhiều seed. Tương tự, **24 bước trên ILI là 24 tuần** và bypass đọc **48 tuần**. Việc chu kỳ này có phù hợp với ILI là một giả thuyết có thể kiểm tra bằng cách so các chu kỳ trên validation. Hình 3 riêng lẻ chưa xác định được nguyên nhân.

## Dữ liệu và cách kiểm tra lại

Hình 1 lấy các cặp MSE/MAE test của cả chín bộ. Hình 2–4 và bảng tắt nhánh dùng bốn checkpoint tốt nhất theo validation của hai mô hình trên ETTh2 và ILI, trong `outputs/benchmark-34/`. Với Hình 2, giữ riêng trục bước dự báo khi lấy trung bình lỗi bình phương. Với Hình 3, đổi về đơn vị gốc bằng trung bình và độ lệch chuẩn của kênh trên train. Với bảng tắt nhánh, đặt đầu ra của `conv_out` hoặc `bypass_out` bằng 0 **từng lần riêng biệt**. Vì các cửa sổ test chồng lấn và benchmark dùng một seed, những mức chênh lệch nhỏ nên được trình bày là kết quả của lần chạy này. ETTh2 cũng từng được xem trong giai đoạn chọn kiến trúc. [Kết quả gốc](evidence/benchmark-34.json) · [Mã mô hình](../../scripts/forecast_models.py) · [Cách chạy lại](benchmark-34.md#chạy-lại)
