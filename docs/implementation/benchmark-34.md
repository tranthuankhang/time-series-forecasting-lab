# §3.4 · DLinear và Sparse 24h + Conv1D + bypass 48h

## Câu hỏi và hai mô hình

Khi dùng cùng lượng lịch sử, cách chia dữ liệu và quy trình học, nén nhánh phần dư theo chu kỳ có giúp giảm tham số mà vẫn giữ hoặc cải thiện sai số dự báo đa biến không? Mỗi hàng trong bảng kết quả so hai mô hình được huấn luyện từ đầu trên **cùng một bộ dữ liệu**. Benchmark dùng chín bộ gốc ở Bảng 1 của bài báo. Thí nghiệm dữ liệu mới Hà Nội thuộc §3.3. [Bài báo DLinear](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf) · [Đánh giá Hà Nội](evaluation-new-dataset.md)

- **DLinear** dùng trực tiếp lớp `Model` ở commit tác giả `0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6`, với `individual=False`. Trung bình trượt 25 bước tách đầu vào thành xu hướng và phần dư. Mỗi nhánh có phép chiếu tuyến tính riêng, dùng chung trọng số cho mọi kênh. [Mã baseline](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/models/DLinear.py)
- **SparseConvBypass** giữ nhánh xu hướng. Trên phần dư, khối `Conv1d(1→4, k=5) → ReLU → Conv1d(4→1, k=5)` tạo số hiệu chỉnh cộng vào chuỗi trước khi gập theo chu kỳ. Hai lớp stride 1 tạo vùng tiếp nhận **9 bước trên phần dư** ở bên trong cửa sổ. Mỗi pha dùng cùng một lớp tuyến tính để dự báo qua các chu kỳ. Nhánh bypass đọc trực tiếp phần dư gần nhất **trước Conv1D**, chiếu qua 16 nút ẩn và cộng vào dự báo. Lớp cuối của Conv1D và của bypass khởi tạo bằng 0. Cả hai mô hình tối ưu MSE thường. [Mã mô hình](../../scripts/forecast_models.py)
- **Nguồn ý tưởng.** SparseTSF của Lin và cộng sự dùng phép chiếu qua chu kỳ và đã có tích chập cộng dư trước khi gập chuỗi. ModernTCN là nguồn tham khảo về tích chập theo thời gian. Thiết kế nhóm đánh giá là sự kết hợp nhánh xu hướng DLinear, khối Conv1D hai lớp trên phần dư, phép gập theo pha và bypass ngắn hạn. [SparseTSF, ICML 2024](https://proceedings.mlr.press/v235/lin24n.html) · [Conv1D trong mã SparseTSF](https://github.com/lss-1138/SparseTSF/blob/main/models/SparseTSF.py) · [ModernTCN, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/86b1437c1e4c3b3c4debff98234a67e7-Abstract-Conference.html)

## Giao thức

- Dữ liệu là các CSV đa biến trong `LTSF-Linear/dataset/`. Dùng tất cả kênh số, theo thứ tự thời gian. ETT dùng 12/4/4 tháng liên tiếp, mỗi tháng 30 ngày theo loader của tác giả. CSV ETT có thêm các mốc sau tháng thứ 20, nằm ngoài benchmark. Năm bộ còn lại dùng 70% đầu cho train, 20% cuối cho test (lấy phần nguyên), phần giữa cho validation. Fit `StandardScaler` riêng cho từng kênh bằng các mốc train. [Nguồn bộ dữ liệu](https://drive.google.com/drive/folders/1ZOYpTUa82_jCcxIdTmyr0LXQfvaM9vIy) · [Loader của tác giả](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/data_provider/data_loader.py)
- Mỗi mẫu lấy `L` mốc lịch sử để dự báo `H` mốc tiếp theo. Mọi nhãn của một cửa sổ đều nằm trong split tương ứng. Đầu vào validation/test được phép dùng lịch sử ngay trước ranh giới. Với stride 1, train có `N_train − L − H + 1` cửa sổ, validation và test mỗi tập có `N_split − H + 1`. Các cửa sổ liền kề có nhãn chồng lấn.
- Dùng `L/H = 336/96` bước, riêng ILI dùng `104/24` bước theo script tác giả. Chu kỳ và bypass quy đổi theo 24/48 giờ trên dữ liệu giờ hoặc phút. Với Exchange và ILI, áp dụng 24/48 quan sát liên tiếp, tương ứng 24/48 ngày hoặc tuần. Đây là thử nghiệm chuyển kiến trúc sang dữ liệu thưa. Khi độ dài đầu vào không chia hết cho chu kỳ, lặp mốc đầu ở **đầu** chuỗi phần dư đã lọc để căn pha với thời điểm bắt đầu dự báo. Cắt đầu ra ở đúng horizon. [Cấu hình ILI của tác giả](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/scripts/EXP-LongForecasting/Linear/ili.sh)
- Train riêng từng cặp với seed 2021, batch tối đa 32 cửa sổ, Adam, LR ban đầu 0,005 và giảm một nửa mỗi epoch, tối đa 10 epoch, patience 3. Giữ cả batch cuối. Để giới hạn chi phí trên Traffic và Electricity, mỗi epoch lấy một cửa sổ train mỗi 24 bước, đổi độ lệch từ đầu split theo `7 × (epoch − 1) mod 24`. Hai mô hình dùng cùng lịch lấy mẫu và xáo trộn cùng seed. Mọi bộ còn lại dùng toàn bộ cửa sổ train ở mỗi epoch. **Validation và test dùng toàn bộ cửa sổ với stride 1 trên cả chín bộ.**
- Chọn checkpoint có **MSE validation thấp nhất**. Dùng checkpoint đó để đo **MSE và MAE test** trên thang chuẩn hóa, cộng lỗi theo từng phần tử rồi chia cho `số cửa sổ × H × số kênh`. Cả hai chỉ số càng thấp càng tốt. Mỗi seed cho một cặp điểm trên mỗi bộ. Chênh lệch giữa các bộ còn phụ thuộc thang chuẩn hóa và độ dài thực của một bước dự báo.

**Weather.** CSV gốc có một hàng trùng hoàn toàn (12/05/2020 lúc 06:00) và một khoảng cách 100 phút giữa hai hàng thay vì 10 phút (29/05/2020). Cả hai nằm bên trong train. Giữ nguyên thứ tự hàng như loader của tác giả cho cả hai mô hình. Trên những cửa sổ đi qua các mốc này, 144 và 288 bước tương ứng với 24 và 48 giờ theo tần suất danh định.

<!-- BEGIN MEASUREMENTS -->
## So sánh trên test

ΔMSE = 100 × (MSE cải tiến / MSE DLinear − 1). Giá trị âm là mức giảm lỗi so với baseline cùng hàng.

| Bộ | DLinear MSE | Cải tiến MSE | ΔMSE | DLinear MAE | Cải tiến MAE |
|---|---:|---:|---:|---:|---:|
| ETTh1 | 0.370864 | 0.375981 | +1.38% | 0.392390 | 0.396204 |
| ETTh2 | 0.298114 | 0.287109 | -3.69% | 0.362509 | 0.352393 |
| ETTm1 | 0.301424 | 0.300387 | -0.34% | 0.346169 | 0.351714 |
| ETTm2 | 0.168178 | 0.172289 | +2.44% | 0.263329 | 0.266562 |
| Electricity | 0.174505 | 0.173691 | -0.47% | 0.283244 | 0.276226 |
| Traffic | 0.535637 | 0.569216 | +6.27% | 0.404697 | 0.394412 |
| Weather | 0.178515 | 0.178077 | -0.25% | 0.246086 | 0.244243 |
| Exchange | 0.085527 | 0.083376 | -2.52% | 0.203907 | 0.204256 |
| ILI | 2.352728 | 2.880012 | +22.41% | 1.085770 | 1.287641 |

Ở seed 2021, mô hình cải tiến có MSE test thấp hơn trên **5/9 bộ** và MAE test thấp hơn trên **4/9 bộ**. ΔMSE trải từ **-3.69% (ETTh2)** đến **+22.41% (ILI)**. Một seed chưa đo được độ dao động giữa các lần khởi tạo. ETTh1 và ETTh2 từng được xem khi chọn kiến trúc ở giai đoạn pilot. Các số đo ở đây so hai mô hình chạy cùng giao thức trong repo.

## Checkpoint chọn bằng validation

| Bộ | Mô hình | Epoch tốt nhất / đã chạy | MSE val | MAE val | Tham số học |
|---|---|---:|---:|---:|---:|
| ETTh1 | DLinear | 8 / 10 | 0.651190 | 0.542603 | 64,704 |
| ETTh1 | SparseConvBypass | 4 / 7 | 0.647002 | 0.541305 | 34,761 |
| ETTh2 | DLinear | 6 / 9 | 0.220257 | 0.328902 | 64,704 |
| ETTh2 | SparseConvBypass | 5 / 8 | 0.218160 | 0.325313 | 34,761 |
| ETTm1 | DLinear | 5 / 8 | 0.380932 | 0.408050 | 64,704 |
| ETTm1 | SparseConvBypass | 5 / 8 | 0.374628 | 0.407917 | 37,010 |
| ETTm2 | DLinear | 7 / 10 | 0.118332 | 0.238797 | 64,704 |
| ETTm2 | SparseConvBypass | 8 / 10 | 0.120499 | 0.241086 | 37,010 |
| Electricity | DLinear | 10 / 10 | 0.153670 | 0.261633 | 64,704 |
| Electricity | SparseConvBypass | 10 / 10 | 0.152152 | 0.253255 | 34,761 |
| Traffic | DLinear | 10 / 10 | 0.438480 | 0.361436 | 64,704 |
| Traffic | SparseConvBypass | 10 / 10 | 0.472770 | 0.354914 | 34,761 |
| Weather | DLinear | 5 / 8 | 0.423558 | 0.309693 | 64,704 |
| Weather | SparseConvBypass | 5 / 8 | 0.419664 | 0.307321 | 38,545 |
| Exchange | DLinear | 4 / 7 | 0.129369 | 0.251162 | 64,704 |
| Exchange | SparseConvBypass | 4 / 7 | 0.129982 | 0.255836 | 34,761 |
| ILI | DLinear | 5 / 8 | 0.289542 | 0.361617 | 5,040 |
| ILI | SparseConvBypass | 1 / 4 | 0.257010 | 0.357291 | 3,723 |

## Dữ liệu và số mẫu

Ba số trong một ô lần lượt là train / validation / test. **Mốc** là một hàng CSV. **Cửa sổ** là một mẫu dự báo đa biến. Khoảng số mẫu train mỗi epoch ở cột cuối lấy từ lịch sử chạy của hai mô hình.

| Bộ / CSV | Tần suất | Kênh | Mốc CSV | Mốc chia tập | Cửa sổ hợp lệ | Train dùng/epoch |
|---|---|---:|---:|---|---|---:|
| ETTh1 · `ETTh1.csv` | 1 giờ | 7 | 17420 | 8640 / 2880 / 2880 | 8209 / 2785 / 2785 | 8209 |
| ETTh2 · `ETTh2.csv` | 1 giờ | 7 | 17420 | 8640 / 2880 / 2880 | 8209 / 2785 / 2785 | 8209 |
| ETTm1 · `ETTm1.csv` | 15 phút | 7 | 69680 | 34560 / 11520 / 11520 | 34129 / 11425 / 11425 | 34129 |
| ETTm2 · `ETTm2.csv` | 15 phút | 7 | 69680 | 34560 / 11520 / 11520 | 34129 / 11425 / 11425 | 34129 |
| Electricity · `electricity.csv` | 1 giờ | 321 | 26304 | 18412 / 2632 / 5260 | 17981 / 2537 / 5165 | 749–750 |
| Traffic · `traffic.csv` | 1 giờ | 862 | 17544 | 12280 / 1756 / 3508 | 11849 / 1661 / 3413 | 493–494 |
| Weather · `weather.csv` | 10 phút | 21 | 52696 | 36887 / 5270 / 10539 | 36456 / 5175 / 10444 | 36456 |
| Exchange · `exchange_rate.csv` | 1 ngày | 8 | 7588 | 5311 / 760 / 1517 | 4880 / 665 / 1422 | 4880 |
| ILI · `national_illness.csv` | 1 tuần | 7 | 966 | 676 / 97 / 193 | 549 / 74 / 170 | 549 |

Các khoảng dưới đây gồm cả hai đầu mút của từng đoạn dữ liệu. Cột chu kỳ/bypass và L/H dùng đơn vị bước theo tần suất của hàng tương ứng.

| Bộ | L/H | Chu kỳ/bypass | Đoạn train | Đoạn validation | Đoạn test |
|---|---|---|---|---|---|
| ETTh1 | 336/96 | 24/48 | 2016-07-01 00:00:00 → 2017-06-25 23:00:00 | 2017-06-26 00:00:00 → 2017-10-23 23:00:00 | 2017-10-24 00:00:00 → 2018-02-20 23:00:00 |
| ETTh2 | 336/96 | 24/48 | 2016-07-01 00:00:00 → 2017-06-25 23:00:00 | 2017-06-26 00:00:00 → 2017-10-23 23:00:00 | 2017-10-24 00:00:00 → 2018-02-20 23:00:00 |
| ETTm1 | 336/96 | 96/192 | 2016-07-01 00:00:00 → 2017-06-25 23:45:00 | 2017-06-26 00:00:00 → 2017-10-23 23:45:00 | 2017-10-24 00:00:00 → 2018-02-20 23:45:00 |
| ETTm2 | 336/96 | 96/192 | 2016-07-01 00:00:00 → 2017-06-25 23:45:00 | 2017-06-26 00:00:00 → 2017-10-23 23:45:00 | 2017-10-24 00:00:00 → 2018-02-20 23:45:00 |
| Electricity | 336/96 | 24/48 | 2016-07-01 02:00:00 → 2018-08-07 05:00:00 | 2018-08-07 06:00:00 → 2018-11-24 21:00:00 | 2018-11-24 22:00:00 → 2019-07-02 01:00:00 |
| Traffic | 336/96 | 24/48 | 2016-07-01 02:00:00 → 2017-11-24 17:00:00 | 2017-11-24 18:00:00 → 2018-02-05 21:00:00 | 2018-02-05 22:00:00 → 2018-07-02 01:00:00 |
| Weather | 336/96 | 144/288 | 2020-01-01 00:10:00 → 2020-09-13 05:10:00 | 2020-09-13 05:20:00 → 2020-10-19 19:30:00 | 2020-10-19 19:40:00 → 2021-01-01 00:00:00 |
| Exchange | 336/96 | 24/48 | 1990-01-01 00:00:00 → 2004-07-16 00:00:00 | 2004-07-17 00:00:00 → 2006-08-15 00:00:00 | 2006-08-16 00:00:00 → 2010-10-10 00:00:00 |
| ILI | 104/24 | 24/48 | 2002-01-01 00:00:00 → 2014-12-09 00:00:00 | 2014-12-16 00:00:00 → 2016-10-18 00:00:00 | 2016-10-25 00:00:00 → 2020-06-30 00:00:00 |

Số liệu đầy đủ cho từng lần train, SHA-256 của CSV, số phần tử test và phiên bản môi trường đánh giá được lưu cùng bảng. [Dữ liệu kết quả](evidence/benchmark-34.json)
<!-- END MEASUREMENTS -->

## Chạy lại

Lượt đo dùng CPU AMD Ryzen 7 5800X trong Ubuntu/WSL, 3 luồng PyTorch khi train Traffic, Electricity và Weather, 2 luồng cho các bộ còn lại. Đánh giá test dùng 2 luồng. Đây cũng là số luồng mặc định trong hai script.

Từ thư mục gốc repo, dùng môi trường Python 3.10 và các thư viện trong hướng dẫn Hà Nội của README. Lệnh train ghi checkpoint tốt nhất cùng lịch sử validation theo từng epoch. Lệnh benchmark kiểm tra dữ liệu khớp với checkpoint rồi tính lại các chỉ số test và cập nhật các bảng bên trên. [Cài đặt và tải dữ liệu](../../README.md) · [Train](../../scripts/train_forecasting.py) · [Đánh giá](../../scripts/benchmark_forecasting.py)

```bash
python scripts/train_forecasting.py
python scripts/benchmark_forecasting.py
```
