# Tái lập DLinear trên ETTh1 · §3.3.3–3.3.4

Tài liệu báo cáo kết quả chạy chính thức, kiểm thử lại checkpoint, đối chiếu với Bảng 2 của bài báo và phân tích lỗi dự báo cho mô hình DLinear đa biến trên bộ dữ liệu ETTh1 (horizon 96). [Task Danh](../implementation_tasks/Danh-task.md) · [Kế hoạch chung](../implementation_tasks/overall-plan.md)

## Nguồn dữ liệu và cấu hình chạy

- **Mã nguồn gốc.** Repo tác giả tại [`cure-lab/LTSF-Linear`](https://github.com/cure-lab/LTSF-Linear/tree/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6), checkout tại đúng commit `0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6` trong `LTSF-Linear/` (không chỉnh sửa mã nguồn tác giả).
- **Dữ liệu ETTh1.** Đặt tại `LTSF-Linear/dataset/ETTh1.csv`, tải từ nguồn ghim trong [README](../../README.md#tải-etth1-và-kiểm-tra-một-lượt-chạy) (`ETDataset` commit `1d16c8f4f943005d613b5bc962e9eeb06058cf07`):
  - **SHA-256:** `f18de3ad269cef59bb07b5438d79bb3042d3be49bdeecf01c1cd6d29695ee066` (khớp đối chiếu).
  - **Quy mô và cấu trúc thực tế:** 17.420 dòng dữ liệu theo bước 1 giờ liên tục từ `2016-07-01 00:00:00` đến `2018-06-26 19:00:00`, đơn điệu tăng dần, 0 giá trị thiếu (`null`), gồm cột `date` và 7 biến số (`HUFL`, `HULL`, `MUFL`, `MULL`, `LUFL`, `LULL`, `OT`).
- **Môi trường thực tế.**
  - **Hệ điều hành và phần cứng:** WSL 2 (`Ubuntu 26.04.1 LTS`, kernel `6.18.33.1-microsoft-standard-WSL2`), CPU `Intel(R) Core(TM) Ultra 5 245KF` (14 luồng), RAM `7.6Gi`. Máy có GPU `NVIDIA GeForce RTX 5060` (CUDA capability `12.0` / `sm_120`).
  - **Môi trường Conda:** `LTSF_Linear`, Python tại `/home/danhpc/miniconda3/envs/LTSF_Linear/bin/python` (`Python 3.6.9`).
  - **Thư viện chính (`requirements.txt` của tác giả):** `torch==1.9.0+cu102`, `numpy==1.19.5`, `pandas==1.1.5`, `scikit-learn==0.24.2`, `matplotlib==3.3.4`, `scipy==1.5.4` (`python -m pip check` không báo xung đột).
  - **Xử lý CUDA trên RTX 5060:** Bản `torch==1.9.0+cu102` chỉ hỗ trợ kiến trúc `sm_37`, `sm_50`, `sm_60`, `sm_70` nên chạy CUDA trên RTX 5060 (`sm_120`) gây lỗi `RuntimeError: CUDA error: no kernel image is available for execution on the device`. Ngoài ra, `run_longExp.py` khai báo `--use_gpu` với `type=bool` nên truyền `--use_gpu False` vẫn bị hiểu là `True`. Để giữ nguyên mã nguồn tác giả ở đúng commit, nhóm đặt biến môi trường `CUDA_VISIBLE_DEVICES=""` khi chạy, ép `torch.cuda.is_available()` về `False` và chạy trên CPU (`Use CPU`). Lượt chạy thử của Khang trước đó cũng ghi nhận chạy trên CPU (`Use CPU`).
- **Lệnh huấn luyện và đánh giá chính thức (chạy từ `LTSF-Linear/`):**

```bash
CUDA_VISIBLE_DEVICES="" python -u run_longExp.py \
  --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv \
  --model_id ETTh1_336_96 --model DLinear --data ETTh1 --features M \
  --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 \
  --batch_size 32 --learning_rate 0.005
```

- **Seed và cấu hình DLinear (xác nhận từ `run_longExp.py`, `models/DLinear.py`, `exp/exp_main.py`, `utils/tools.py`):**
  - **Seed cố định:** `fix_seed = 2021` áp dụng cho `random`, `torch`, `numpy`.
  - **Bài toán và kích thước:** Dự báo đa biến sang đa biến (`features='M'`), đầu vào `seq_len = 336` giờ, đầu ra `pred_len = 96` giờ, `enc_in = dec_in = c_out = 7` biến (`label_len = 48` chỉ truyền cho loader, không dùng trong `DLinear.forward`).
  - **Kiến trúc `DLinear`:** Phân rã chuỗi bằng `series_decomp(kernel_size=25)` (`moving_avg` dùng `AvgPool1d` với padding lặp hai đầu); mặc định `individual = False` nên dùng chung hai lớp tuyến tính `Linear_Seasonal(336, 96)` và `Linear_Trend(336, 96)` cho cả 7 biến rồi cộng hai nhánh đầu ra.
  - **Huấn luyện và lịch học:** Optimizer `Adam` với `learning_rate = 0.005`, `batch_size = 32`, hàm mất mát `MSELoss`, tối đa `train_epochs = 10`, `patience = 3` (early stopping theo `Vali Loss`), lịch giảm learning rate `lradj = 'type1'` (`lr = 0.005 * 0.5**(epoch - 1)` sau mỗi epoch), `num_workers = 10`.

## Chia tập, chuẩn hóa và cách tính MSE/MAE

Theo `Dataset_ETT_hour` (`LTSF-Linear/data_provider/data_loader.py`), trên `ETTh1.csv` (17.420 mốc), giao thức gốc chỉ sử dụng **14.400 mốc đầu tiên** (`20 * 30 * 24` giờ) và chia theo đúng thứ tự thời gian thành ba đoạn nhãn mục tiêu không giao nhau:

| Tập | Vai trò | Chỉ số lát cắt `[border1 : border2]` | Số mốc lát cắt | Đoạn nhãn mục tiêu (chỉ số từ 0, cận trên loại trừ) | Số cửa sổ |
| --- | --- | --- | ---: | --- | ---: |
| `train` | Tối ưu trọng số mô hình và fit `StandardScaler` | `[0 : 8640]` | 8.640 | `[336 : 8640]` (8.304 mốc đích; `[0 : 336]` làm lịch sử đầu) | 8.209 |
| `val` | Chọn `checkpoint.pth` tốt nhất và kích hoạt early stopping | `[8304 : 11520]` | 3.216 | `[8640 : 11520]` (2.880 mốc = 4 tháng) | 2.785 |
| `test` | Đánh giá tổng quát hóa cuối cùng (không tham gia chọn mô hình) | `[11184 : 14400]` | 3.216 | `[11520 : 14400]` (2.880 mốc = 4 tháng) | 2.785 |

- **Phạm vi nhãn mục tiêu của `train` (`[336 : 8640]`):** Tập `train` lấy lát cắt `[0 : 8640]` (8.640 mốc, dùng toàn bộ `[0 : 8640]` để fit `StandardScaler`). Do mỗi cửa sổ cần `seq_len = 336` mốc đầu vào rồi mới dự báo `pred_len = 96` mốc tiếp theo, cửa sổ đầu tiên (`index = 0`) có đầu vào `[0 : 336]` và nhãn `[336 : 432]`, còn cửa sổ cuối (`index = 8208`) có đầu vào `[8208 : 8544]` và nhãn `[8544 : 8640]`. Như vậy, `336` mốc đầu tiên `[0 : 336]` chỉ đóng vai trò lịch sử đầu vào ban đầu, và hợp các vị trí xuất hiện làm nhãn dự báo trong `train` là `[336 : 8640]`.
- **Vì sao `val` và `test` lấy thêm 336 giờ lịch sử trước ranh giới:** Mã nguồn đặt `border1s = [0, 8640 - 336, 11520 - 336]`. Khi lấy lùi thêm `336` giờ trước ranh giới để cung cấp đủ `seq_x` cho các cửa sổ sát đầu tập, cửa sổ `index = 0` của `val` dự báo đúng đoạn nhãn `[8640 : 8736]` (cửa sổ cuối `2784` dự báo `[11424 : 11520]`), và cửa sổ `index = 0` của `test` dự báo đúng `[11520 : 11616]` (cửa sổ cuối `2784` dự báo `[14304 : 14400]`). Nhờ đó, **toàn bộ nhãn dự báo của `val` nằm trọn trong `[8640 : 11520]` (2.880 mốc) và toàn bộ nhãn dự báo của `test` nằm trọn trong `[11520 : 14400]` (2.880 mốc)**, không có bất kỳ nhãn dự báo nào chồng lấn giữa các tập (lưu ý: 336 giờ đầu vào của các cửa sổ sát ranh giới nằm ở phần cuối tập liền trước, đúng quy ước chuẩn ETT của bài báo).
- **Chuẩn hóa tránh rò rỉ dữ liệu:** `StandardScaler` (`scikit-learn`) chỉ gọi `.fit()` trên `train_data = df_data[0:8640]`, sau đó `.transform()` toàn bộ chuỗi bằng trung bình và độ lệch chuẩn của tập `train`. Không có thống kê nào từ `val` hoặc `test` đi vào quá trình chuẩn hóa.
- **Thang đo và công thức metric (`utils/metrics.py`):** Cả MSE và MAE được tính trực tiếp trên **thang chuẩn hóa (z-score)** trên toàn bộ $N = 2.785$ cửa sổ test, $H = 96$ bước dự báo và $C = 7$ biến ($1.871.520$ giá trị):

$$\text{MSE} = \frac{1}{N H C} \sum_{n=1}^{N} \sum_{h=1}^{H} \sum_{c=1}^{C} \left(\hat{y}_{n,h,c} - y_{n,h,c}\right)^2, \qquad \text{MAE} = \frac{1}{N H C} \sum_{n=1}^{N} \sum_{h=1}^{H} \sum_{c=1}^{C} \left|\hat{y}_{n,h,c} - y_{n,h,c}\right|$$

## Checkpoint và log của lần chạy chính thức

- **Tên lượt chạy đầy đủ:** `ETTh1_336_96_DLinear_ETTh1_ftM_sl336_ll48_pl96_dm512_nh8_el2_dl1_df2048_fc1_ebtimeF_dtTrue_Exp_0`
- **Đường dẫn checkpoint chính thức (giữ nguyên trên máy để demo):** `LTSF-Linear/checkpoints/ETTh1_336_96_DLinear_ETTh1_ftM_sl336_ll48_pl96_dm512_nh8_el2_dl1_df2048_fc1_ebtimeF_dtTrue_Exp_0/checkpoint.pth`
- **Đầu ra dự báo test:** `LTSF-Linear/results/ETTh1_336_96_DLinear_ETTh1_ftM_sl336_ll48_pl96_dm512_nh8_el2_dl1_df2048_fc1_ebtimeF_dtTrue_Exp_0/pred.npy` (shape `(2785, 96, 7)`, kiểu `float32`) và bản ghi tương ứng trong `LTSF-Linear/result.txt`.
- **Diễn biến huấn luyện và lưu checkpoint ([etth1-official-train.log](evidence/etth1/etth1-official-train.log)):**

| Epoch | Learning rate (cập nhật cuối epoch) | Train Loss | Vali Loss | Test Loss (theo dõi từng epoch*) | Trạng thái EarlyStopping / Checkpoint |
| ---: | ---: | ---: | ---: | ---: | --- |
| 1 | `0.005` | 0.4029245 | 0.7159958 | 0.4223829 | Giảm (`inf -> 0.715996`), lưu `checkpoint.pth` |
| 2 | `0.0025` | 0.3777461 | 0.7026908 | 0.4617932 | Giảm (`0.715996 -> 0.702691`), lưu `checkpoint.pth` |
| 3 | `0.00125` | 0.3555608 | 0.7140683 | 0.3948340 | Counter `1 / 3` |
| **4** | `0.000625` | 0.3421529 | **0.6486187** | 0.3856722 | **Giảm (`0.702691 -> 0.648619`), lưu `checkpoint.pth` lần cuối** |
| 5 | `0.0003125` | 0.3369668 | 0.6703700 | 0.3762412 | Counter `1 / 3` |
| 6 | `0.00015625` | 0.3338273 | 0.6666238 | 0.3734278 | Counter `2 / 3` |
| 7 | — | 0.3320066 | 0.6627674 | 0.3719860 | Counter `3 / 3` → **Early stopping** |

*\*Phân biệt `Test Loss` từng epoch với MSE test cuối:* Trong `exp/exp_main.py`, giá trị `Test Loss` in ở mỗi epoch được tính bằng hàm `vali()` (`total_loss.append(criterion(pred, true))` rồi `np.average(total_loss)`), tức lấy **trung bình đều trên từng batch**; vì tập test có `2.785` cửa sổ với `batch_size = 32` và `drop_last = False` (`data_factory.py`), batch cuối cùng chỉ có `1` mẫu nhưng vẫn mang trọng số `1/88` ngang với các batch `32` mẫu (đó là lý do `Test Loss` ở epoch 4 là `0.3856722`). Ngược lại, bước `test()` cuối cùng ghép toàn bộ các batch (`np.concatenate`) rồi mới gọi `metric(preds, trues)` để tính MSE/MAE đồng đều trên tất cả `2.785 × 96 × 7` phần tử. Các giá trị `Test Loss` theo epoch chỉ dùng để quan sát diễn biến huấn luyện, không dùng để chọn mô hình hay đối chiếu với Bảng 2.

Huấn luyện dừng sau epoch 7 (`patience = 3`), chương trình nạp lại `checkpoint.pth` đã lưu ở **epoch 4** (theo `Vali Loss` nhỏ nhất) và đánh giá tại bước `test()` cuối trên toàn bộ 2.785 cửa sổ: **`mse:0.3841443955898285`**, **`mae:0.40471312403678894`** (thang chuẩn hóa; kết quả này khớp đúng mục trong `LTSF-Linear/result.txt`, dùng làm kết quả chính thức đối chiếu với Bảng 2, khác với lượt chạy thử 1 epoch setup của Khang trong [etth1-smoke.log](evidence/setup/etth1-smoke.log) vốn đạt MSE `0.421914` và MAE `0.433181`).

- **Kiểm thử lại chỉ chạy test (`--is_training 0`, [etth1-test-only.log](evidence/etth1/etth1-test-only.log)):**

```bash
CUDA_VISIBLE_DEVICES="" python -u run_longExp.py \
  --is_training 0 --root_path ./dataset/ --data_path ETTh1.csv \
  --model_id ETTh1_336_96 --model DLinear --data ETTh1 --features M \
  --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 \
  --batch_size 32 --learning_rate 0.005
```

Log xác nhận `test 2785`, `loading model` từ `checkpoint.pth` và cho kết quả trùng khớp hoàn toàn: **`mse:0.3841443955898285`**, **`mae:0.40471312403678894`**. (Ghi nhận: lượt `--is_training 0` ghi đè `pred.npy` cùng giá trị và nối thêm một dòng bản ghi thứ hai giống hệt vào `LTSF-Linear/result.txt`; log huấn luyện chính thức được giữ riêng hoàn toàn).

- **Kiểm tra độc lập ground truth và metric ([verify_and_plot_etth1.py](../../scripts/verify_and_plot_etth1.py) · [etth1-independent-check.log](evidence/etth1/etth1-independent-check.log)):**
  - Script tái dựng tập `test` qua `Dataset_ETT_hour` ở đúng commit (cùng CSV, scaler chỉ fit trên `train [0:8640]`, thứ tự `shuffle=False, drop_last=False`).
  - `pred.npy` và `true` đều có shape `(2785, 96, 7)`, kiểu `float32`, tất cả phần tử đều hữu hạn (`isfinite == True`).
  - Tính độc lập theo `np.mean((pred - true) ** 2)` và `np.mean(np.abs(pred - true))`:
    - Ở độ chính xác `float32` (đúng kiểu tính trong `exp_main.py`): **`MSE = 0.3841443955898285`**, **`MAE = 0.4047131240367889`** (khớp chính xác tới chữ số thập phân thứ 15 với log chính thức và log test-only).
    - Ở độ chính xác `float64`: **`MSE = 0.3841443346881948`**, **`MAE = 0.4047129897175731`** (sai khác ~`6.1e-8` ở MSE và ~`1.3e-7` ở MAE chỉ do sai số tích lũy khi tính tổng `float32` so với `float64` trên 1.871.520 phần tử).

## Kết quả đối chiếu

| Nguồn | Dataset | Mô hình | Horizon | MSE | MAE | Chênh lệch MSE (Nhóm − Bài báo) | Chênh lệch MAE (Nhóm − Bài báo) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Bài báo, Bảng 2 | ETTh1 | DLinear | 96 | 0.375 | 0.399 | — | — |
| Nhóm (thực đo đầy đủ) | ETTh1 | DLinear | 96 | 0.384144 | 0.404713 | +0.009144 | +0.005713 |
| Nhóm (làm tròn 3 chữ số) | ETTh1 | DLinear | 96 | 0.384 | 0.405 | +0.009 | +0.006 |

- **Điều kiện thực hiện và đối chiếu:** Lượt chạy của nhóm tái lập theo mã nguồn ở commit `0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6`, bộ dữ liệu `ETTh1.csv`, `fix_seed = 2021` và các siêu tham số đã ghi; môi trường thực tế của nhóm là CPU trong WSL 2 (`Ubuntu 26.04.1 LTS`, `Intel(R) Core(TM) Ultra 5 245KF`, `CUDA_VISIBLE_DEVICES=""`, Python `3.6.9`, `torch==1.9.0+cu102`). Trong PDF bài báo, phần đo hiệu năng thực tế (Bảng 8 trên bộ Electricity) có nhắc tới `NVIDIA Titan XP`, nhưng bài báo không ghi rõ toàn bộ cấu hình phần cứng/thư viện cụ thể đã dùng cho hàng ETTh1 của Bảng 2. Vì không có log huấn luyện gốc của tác giả để đối chứng trực tiếp từng biến số, tác động của khác biệt phần cứng thực thi hoặc thứ tự tích lũy dấu phẩy động (CPU WSL so với GPU) mới chỉ là **khả năng chưa được kiểm chứng bằng thí nghiệm đối chứng**.
- **Kết luận theo log và phân tích sai số trong lượt chạy của nhóm:**
  1. **Quá trình dừng sớm và checkpoint đem test cuối:** Theo log chính thức, huấn luyện dừng sau epoch 7 (`Early stopping`, `patience = 3`), `checkpoint.pth` được lưu lần cuối ở **epoch 4** theo `Vali Loss` thấp nhất (`0.648619`) và được nạp lại cho bước `test()` cuối cùng để thu kết quả chính thức (`MSE = 0.3841443955898285`, `MAE = 0.40471312403678894`). Các giá trị `Test Loss` theo dõi trong từng epoch không phải kết quả đối chiếu chính thức với Bảng 2.
  2. **Các biến đóng góp nhiều vào MSE chung của lượt chạy nhóm (thang chuẩn hóa, `float64`):** Vì MSE chung là trung bình đều trên cả 7 biến, sai số không đồng đều giữa các kênh đóng góp trực tiếp vào mức `0.384144` của nhóm: ba biến phụ tải tác dụng (`MUFL`: MSE `0.804346`, MAE `0.600881`; `HUFL`: MSE `0.776394`, MAE `0.601630`; `LUFL`: MSE `0.520160`, MAE `0.504377`) có MSE cao hơn rõ rệt so với nhóm phụ tải phản kháng và nhiệt độ dầu (`HULL`: MSE `0.214253`, `MULL`: MSE `0.173788`, `LULL`: MSE `0.122854`, `OT`: MSE `0.077215`, MAE `0.209092`), chiếm phần lớn tổng MSE trên tập test của nhóm. (Không quy chênh lệch `+0.009144` / `+0.005713` so với Bảng 2 cho một nguyên nhân đơn lẻ khi chưa có số liệu từng biến hoặc log epoch từ lượt chạy của bài báo).

## Ví dụ dự báo, phân tích lỗi và bằng chứng

Hai hình dưới đây vẽ trên biến **`OT` (Oil Temperature)** ở **thang chuẩn hóa z-score** (cùng thang tính MSE/MAE), hiển thị đầy đủ 336 giờ lịch sử đầu vào (`t < 0`), đường ranh giới `t = 0` và 96 giờ dự báo (`t = 0..95`). Cửa sổ được chọn tự động bằng tiêu chí cực trị MAE từng cửa sổ trên biến `OT` trong 2.785 cửa sổ test.

![Trường hợp dự báo bám tốt trên biến OT của ETTh1](evidence/etth1/etth1-forecast-good.png)

![Trường hợp dự báo sai rõ trên biến OT của ETTh1](evidence/etth1/etth1-forecast-poor.png)

- **Trường hợp làm tốt — Cửa sổ test `#668` (`2017-11-20 20:00:00` → `2017-11-24 19:00:00`, MSE `0.0062`, MAE `0.0644`):**
  - *Quan sát từ hình:* Trong 336 giờ lịch sử, `OT` giảm mạnh ở `t ≈ -67` xuống khoảng `-1.87` rồi hồi phục đều về quanh `-1.35` trước `t = 0`. Sang 96 giờ dự báo, chuỗi thực tiếp tục hồi phục chậm theo xu hướng tăng từ `-1.35` lên đỉnh `-0.94` (gần `t = 90`) kèm dao động chu kỳ ngày (~24 giờ). DLinear bám sát cả xu hướng hồi phục nền lẫn pha dao động chu kỳ trong suốt 96 giờ; sai số nhỏ chủ yếu xuất hiện ở biên độ đỉnh/đáy cục bộ (ví dụ hơi vượt mức ở `t = 4..10`, `t = 22..25` và hụt nhẹ đỉnh thật tại `t ≈ 90`).
- **Trường hợp sai rõ — Cửa sổ test `#2201` (`2018-01-23 17:00:00` → `2018-01-27 16:00:00`, MSE `0.4685`, MAE `0.6532`):**
  - *Quan sát từ hình:* Trong suốt 336 giờ lịch sử, `OT` dao động quanh mức `-1.7` đến `-1.0` (khoảng `-1.6` đến `-1.3` ở 50 giờ cuối). Tuy nhiên ngay sau `t = 0`, chuỗi thực giảm sâu và kéo dài từ khoảng `-1.65` xuống `-2.20` (`t = 45..50`) và `-2.27` (`t = 89`). Đường dự báo của DLinear vẫn giữ dao động quanh vùng `-1.5` đến `-1.1` theo chu kỳ ngày tương tự phần lịch sử, dẫn đến độ lệch dương lớn (~0,5–1,0 độ lệch chuẩn) trên hầu hết 96 giờ dự báo.
  - *Giả thuyết về nguyên nhân (chưa kiểm chứng bằng thí nghiệm đối chứng):* Có thể do ánh xạ tuyến tính từ 336 giờ lịch sử chưa đủ để phản ánh một cú chuyển mức giảm đột ngột vừa bắt đầu sau `t = 0`, hoặc do thiếu cơ chế hiệu chỉnh mức nền cục bộ / tín hiệu ngoại sinh nên dự báo tiếp tục neo quanh mặt bằng lịch sử gần nhất.
- **Phạm vi của hai hình.** Hai cửa sổ minh họa sai số trên riêng biến nhiệt độ dầu `OT`, có MSE toàn tập test là `0.0772`. Trên cả 2.785 cửa sổ, ba kênh tải `MUFL`, `HUFL` và `LUFL` đóng góp khoảng **78,1% tổng sai số bình phương**. Tỷ lệ này bằng tổng MSE của ba kênh chia cho tổng MSE của cả bảy kênh, vì mỗi kênh có cùng số giá trị dự báo. [Số liệu theo biến](evidence/etth1/etth1-independent-check.log)

### Danh sách bằng chứng và rà soát

- Log huấn luyện và test chính thức: [etth1-official-train.log](evidence/etth1/etth1-official-train.log)
- Log kiểm thử lại checkpoint (`--is_training 0`): [etth1-test-only.log](evidence/etth1/etth1-test-only.log)
- Log kiểm tra độc lập CSV, split, scaler và metric: [etth1-independent-check.log](evidence/etth1/etth1-independent-check.log)
- Script tái lập kiểm tra và xuất hình: [verify_and_plot_etth1.py](../../scripts/verify_and_plot_etth1.py)
- Hình phân tích lỗi: [etth1-forecast-good.png](evidence/etth1/etth1-forecast-good.png) · [etth1-forecast-poor.png](evidence/etth1/etth1-forecast-poor.png)

**Đối chiếu với thí nghiệm Hà Nội của Nguyên.** Cả hai thí nghiệm đều chia dữ liệu theo thời gian, chuẩn hóa từng biến bằng thống kê của tập train và tính MSE/MAE chung trên bảy biến đã chuẩn hóa. ETTh1 chia train/validation/test theo 12/4/4 tháng, mỗi tháng quy ước 30 ngày. Hà Nội chia theo tỷ lệ 70/10/20 và báo cáo bốn khoảng dự báo. Ở cùng khoảng 96 giờ, ETTh1 có 2.785 cửa sổ test, Hà Nội có 6.917. Hai bộ đo các đại lượng khác nhau và dùng độ lệch chuẩn riêng, nên MSE/MAE giữa hai bộ không tương đương trực tiếp. Hai báo cáo đều minh họa lỗi bằng các cửa sổ có MAE thấp nhất và cao nhất trên một biến, với `OT` theo thang chuẩn hóa ở ETTh1 và PM2.5 theo µg/m³ ở Hà Nội. [Kết quả và ví dụ của Nguyên](evaluation-new-dataset.md#kết-quả-msemae-trên-tập-test)
