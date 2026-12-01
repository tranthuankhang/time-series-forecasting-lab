# Giải thích code DLinear · §3.3.2

Trong lượt chạy thử ETTh1 của Khang, mỗi mẫu gồm 336 giờ quan sát của 7 biến. DLinear dùng mẫu đó để dự báo cả 7 biến trong 96 giờ kế tiếp. Ta có thể lần theo một cửa sổ từ dòng dữ liệu trong CSV đến những giá trị được dùng để tính MSE và MAE. Các liên kết mã nguồn bên dưới trỏ tới commit `0c11366` mà nhóm sử dụng. [Lệnh và môi trường](../../README.md#tải-etth1-và-kiểm-tra-một-lượt-chạy) · [Log chạy thử](evidence/setup/etth1-smoke.log)

## Lệnh và luồng thực thi

Từ thư mục `LTSF-Linear/`, lệnh chạy thử của nhóm là

```bash
python -u run_longExp.py --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_336_96_smoke --model DLinear --data ETTh1 --features M --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 --batch_size 32 --learning_rate 0.005 --train_epochs 1
```

`run_longExp.py` đặt seed 2021, đọc tham số và ghép tên cấu hình `setting` từ mã lượt chạy cùng các tham số. Với `--itr 1` và `--is_training 1`, script tạo một đối tượng `Exp_Main`. Hàm `_build_model()` chọn lớp `DLinear.Model`. Script gọi `train(setting)`, sau đó gọi `test(setting)` vì `train_only=False`. Chính `test()` tạo các dự báo trên những cửa sổ đã có giá trị thật để chấm điểm. Log ghi lượt này chạy trên CPU. [Đặt seed](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/run_longExp.py#L8-L11) · [Điểm vào và thứ tự gọi hàm](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/run_longExp.py#L95-L128) · [Exp_Main._build_model](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L22-L43) · [Cấu hình thực tế](evidence/setup/etth1-smoke.log#L1-L4)

## Đọc dữ liệu, chia tập và tạo cửa sổ

`Exp_Main._get_data()` gọi `data_provider(args, flag)`. Tham số `--data ETTh1` chọn lớp `Dataset_ETT_hour`. Trong `__read_data__()`, lớp này đọc `./dataset/ETTh1.csv` theo thứ tự dòng. Với `--features M`, cột đầu `date` dùng để tạo đặc trưng thời gian, còn 7 cột số đều là biến đầu vào và biến cần dự báo. `StandardScaler` học trung bình và độ lệch chuẩn **riêng cho từng biến** từ 8.640 giờ train đầu tiên, rồi dùng cùng các thống kê đó để chuẩn hóa cả ba tập. [data_provider](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/data_provider/data_factory.py#L4-L53) · [Dataset_ETT_hour.__read_data__](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/data_provider/data_loader.py#L43-L80)

Mã quy ước mỗi tháng có 30 ngày, lấy lần lượt 12, 4 và 4 tháng. Bảng dùng chỉ số dòng bắt đầu từ 0, với khoảng `[a, b)` gồm dòng `a` đến hết dòng `b − 1`. Ở validation và test, loader lùi điểm bắt đầu 336 giờ để có đủ lịch sử cho dự báo đầu tiên của mỗi tập. Các giờ cần dự báo vẫn nằm trọn trong tập tương ứng.

| Tập | Khoảng dòng loader lấy từ CSV | Khoảng mục tiêu của cửa sổ đầu | Số cửa sổ |
| --- | --- | --- | ---: |
| Train | [0, 8640) | [336, 432) | 8.209 |
| Validation | [8304, 11520) | [8640, 8736) | 2.785 |
| Test | [11184, 14400) | [11520, 11616) | 2.785 |

**Theo dấu cửa sổ test đầu tiên.** `__getitem__(0)` trả về `seq_x` gồm 336 dòng từ 11184 đến 11519. Vì `label_len=48`, `seq_y` có 144 dòng, gồm 48 giờ cuối của đầu vào và 96 giờ tiếp theo. Vòng test lấy `batch_y[:, -96:, :]`, nên mục tiêu đầu tiên là 7 giá trị ở dòng 11520. Loader cũng trả về dấu thời gian của hai đoạn. Nhánh DLinear gọi `model(batch_x)` và chỉ nhận chuỗi quan sát. Khi cửa sổ dịch một giờ, cả đầu vào và mục tiêu đều dịch một dòng. Hàm `__len__()` tính số cửa sổ bằng độ dài đoạn dữ liệu trừ 336, trừ 96 rồi cộng 1, khớp cả ba số trong log. [Dataset_ETT_hour.__getitem__ và __len__](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/data_provider/data_loader.py#L82-L96) · [Cắt mục tiêu trong test](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L248-L266) · [Số cửa sổ trong log](evidence/setup/etth1-smoke.log#L5-L7)

## Mô hình DLinear và kích thước tensor

Gọi `B` là số cửa sổ trong một batch. Với batch test đầu tiên, `B=32`. Để dự báo cửa sổ vừa xét, `Model.forward()` thực hiện các phép sau. [DLinear.Model và các hàm forward](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/models/DLinear.py#L6-L87) · [Mô tả DLinear trong bài báo](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

| Bước | Phép biến đổi | Kích thước đầu ra |
| --- | --- | --- |
| 1. Tách xu hướng | `moving_avg.forward()` lặp giá trị đầu và cuối mỗi chuỗi thêm 12 lần ở mỗi phía, rồi lấy trung bình trượt 25 giờ với bước trượt 1. Nhờ đệm biên, mỗi giờ đầu vào có một giá trị xu hướng tương ứng. | `B × 336 × 7` |
| 2. Tách phần dư | `series_decomp.forward()` lấy đầu vào trừ xu hướng. Hàm trả về phần dư và xu hướng. | Mỗi nhánh `B × 336 × 7` |
| 3. Dự báo từng nhánh | `permute(0, 2, 1)` đưa trục 336 giờ về cuối. `Linear_Seasonal` chiếu phần dư và `Linear_Trend` chiếu xu hướng từ 336 xuống 96 bước. Với `individual=False`, mỗi nhánh có một bộ trọng số và bias dùng chung cho cả 7 biến. | Mỗi nhánh `B × 7 × 96` |
| 4. Ghép dự báo | Cộng hai đầu ra theo từng biến, từng giờ, rồi đổi lại thứ tự trục. | `B × 96 × 7` |

Như vậy, ở batch test đầu tiên, `outputs[0, 0, :]` chứa 7 dự báo cho dòng 11520. Phần tử `outputs[0, 95, :]` chứa 7 dự báo cho dòng 11615. Mô hình tạo cả 96 bước trong một lần gọi. [Model.forward](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/models/DLinear.py#L72-L87)

## Huấn luyện, checkpoint, dự báo và tính metric

1. **Cập nhật trọng số.** Trong `Exp_Main.train()`, mỗi batch đầy đủ có 32 cửa sổ. Mã xóa gradient cũ, chạy mô hình, rồi dùng `nn.MSELoss()` lấy trung bình bình phương sai số trên `32 × 96 × 7` phần tử. `loss.backward()` tính gradient, sau đó Adam cập nhật hai lớp tuyến tính với learning rate ban đầu 0,005. Loader xáo trộn cửa sổ train và bỏ batch thiếu. Vì vậy 8.209 cửa sổ cho 256 bước cập nhật trong log. Loader validation cũng dùng `shuffle=True` và `drop_last=True`, nên mỗi lượt đánh giá lấy 87 × 32 = 2.784 trong 2.785 cửa sổ. Cửa sổ bị bỏ phụ thuộc vào thứ tự sau khi xáo trộn. [Chọn Adam và MSELoss](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L45-L51) · [Vòng huấn luyện](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L120-L185) · [Quy tắc tạo batch](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/data_provider/data_factory.py#L18-L52)
2. **Chọn checkpoint.** Cuối mỗi epoch, `vali()` tính loss ở chế độ đánh giá, tắt tính gradient. `train()` in cả validation loss và test loss, rồi truyền **validation loss** cho `EarlyStopping`. Với `delta=0`, lớp này lưu trọng số vào `./checkpoints/<setting>/checkpoint.pth` khi loss bằng hoặc thấp hơn mức tốt nhất và dừng sau 3 epoch liên tiếp có loss cao hơn mức đó. Lượt thử kết thúc sau một epoch theo lệnh chạy. Log ghi validation loss 0,7159958 và thao tác lưu mô hình. Dòng `Updating learning rate to 0.005` xuất hiện vì với `lradj=type1`, hàm `adjust_learning_rate()` giữ mức 0,005 ở cuối epoch 1. Nếu tiếp tục huấn luyện, hàm giảm một nửa ở cuối mỗi epoch tiếp theo, bắt đầu bằng 0,0025 ở cuối epoch 2. Trước khi trả về, `train()` nạp lại checkpoint đã chọn. [Cuối vòng train](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L187-L210) · [EarlyStopping và save_checkpoint](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/utils/tools.py#L33-L62) · [adjust_learning_rate](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/utils/tools.py#L9-L30) · [Log cuối epoch](evidence/setup/etth1-smoke.log#L13-L16)
3. **Chấm trên tập test.** `Exp_Main.test()` duyệt các cửa sổ theo thứ tự thời gian và giữ cả batch cuối. Tại cùng chỉ số cửa sổ, giờ và biến, mã ghép dự báo với giá trị thật đã chuẩn hóa. Hai mảng `preds` và `trues` sau khi nối đều có kích thước `2785 × 96 × 7`. Hàm `metric()` gọi `MSE` và `MAE` để lấy trung bình lần lượt của bình phương và trị tuyệt đối của sai số trên toàn bộ phần tử. Do đó hai chỉ số được tính trên thang chuẩn hóa theo từng biến. Mã ghi kết quả vào `result.txt` và lưu dự báo ở `./results/<setting>/pred.npy`. [Exp_Main.test](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L212-L301) · [MSE, MAE và metric](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/utils/metrics.py#L15-L44)

**Đọc hai dòng test trong log.** Dòng cuối epoch ghi `Test Loss: 0.4223829`. Hàm `vali()` cho mỗi batch trọng số như nhau khi lấy trung bình loss. Với 2.785 cửa sổ, có 87 batch đủ 32 mẫu và một batch chỉ có 1 mẫu. Ở lần chấm cuối, `test()` cho mỗi phần tử trọng số như nhau. Kết quả cuối của **lượt chạy thử một epoch** là **MSE 0,421914** và **MAE 0,433181**. Kết quả tái lập chính thức của nhóm được theo dõi trong tài liệu ETTh1 của Danh. [Cách vali lấy trung bình](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/exp/exp_main.py#L85-L97) · [Log test](evidence/setup/etth1-smoke.log#L13-L18) · [Tái lập ETTh1](reproduction-etth1.md)
