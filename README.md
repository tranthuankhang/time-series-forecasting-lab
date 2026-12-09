# Time Series Forecasting Lab

Đồ án Lab 03 môn Machine Learning về dự báo chuỗi thời gian dài hạn (LTSF), dựa trên bài báo về họ mô hình LTSF-Linear.

## Bắt đầu từ đây

Nếu bạn là thành viên hoặc agent làm việc trong repo này, hãy đọc hai PDF sau trước khi làm task.

1. Đọc trang 3 của đề để nắm năm yêu cầu của §3.3. Xem §4–5 khi kiểm tra nội dung nộp và cách chấm. [Đề bài Lab 03](docs/assignment-and-paper/lab-03-guidelines.pdf#page=3)
2. Đọc trang 3–5 của bài báo để hiểu LTSF-Linear và DLinear. Dùng Bảng 1 để kiểm tra danh sách dataset và Bảng 2 để đối chiếu MSE/MAE. [Bài báo LTSF-Linear](docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3)

## Kế hoạch và đầu ra

- **§3.2 · Phân tích bài báo** · [Kế hoạch và task](docs/analysis_tasks/overall-plan.md) · [Bản phân tích và góp ý](docs/analysis/)
- **§3.3 · Triển khai và đánh giá** · [Kế hoạch chung](docs/implementation_tasks/overall-plan.md) · [Khang](docs/implementation_tasks/Khang-task.md) · [Khánh](docs/implementation_tasks/Khanh-task.md) · [Danh](docs/implementation_tasks/Danh-task.md) · [Nguyên](docs/implementation_tasks/Nguyen-task.md) · [Đầu ra](docs/implementation/)
- **§3.4 · Cải tiến DLinear** · [Benchmark trên chín bộ dữ liệu](docs/implementation/benchmark-34.md) · [Phân tích lỗi](docs/implementation/model-behavior-34.md) · [Ablation và Hà Nội](docs/implementation/unified-ablation-hanoi-34.md)
- **§3.4 · Kiểm tra bổ sung** · [Độ ổn định qua ba seed](docs/implementation/multi-seed-34.md) · [Thời gian suy luận trên CPU](docs/implementation/inference-latency-34.md)

## Cài đặt và chạy §3.3

### Lấy mã nguồn ở đúng commit

Nhóm dùng mã DLinear của tác giả ở commit `0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6`. Từ thư mục gốc repo lab, chạy hai lệnh sau nếu máy chưa có bản clone. Nếu đã clone, dùng `git -C LTSF-Linear rev-parse HEAD` để đối chiếu commit. [Mã nguồn của tác giả](https://github.com/cure-lab/LTSF-Linear/tree/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6)

```bash
git clone https://github.com/cure-lab/LTSF-Linear.git LTSF-Linear
git -C LTSF-Linear checkout --detach 0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6
```

### Tạo và kích hoạt môi trường ETTh1

Mở terminal có Conda ở thư mục gốc repo lab. Trên Windows, nhóm dùng Bash trong Ubuntu/WSL. Với ETTh1, tạo môi trường `LTSF_Linear` theo cấu hình của tác giả. Với dữ liệu Hà Nội, dùng [môi trường và lệnh riêng ở bên dưới](#chạy-lại-thí-nghiệm-hà-nội). [Hướng dẫn môi trường của tác giả](https://github.com/cure-lab/LTSF-Linear/tree/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6#environment-requirements)

```bash
cd LTSF-Linear
conda create -n LTSF_Linear python=3.6.9
conda activate LTSF_Linear
python -m pip install -r requirements.txt
python -c "import sys, torch; print(sys.executable); print(sys.version); print(torch.__version__)"
```

Lệnh cuối cho biết Python đang chạy từ đâu và phiên bản PyTorch đã cài. Cấu hình gốc dùng Python 3.6.9 và PyTorch 1.9.0. Những lần sau, vào lại thư mục `LTSF-Linear/` và chạy `conda activate LTSF_Linear` trước khi chạy thí nghiệm.

### Tải ETTh1 và kiểm tra một lượt chạy

Tải `ETTh1.csv` và đặt tại `LTSF-Linear/dataset/ETTh1.csv`. ETTh1 thuộc bộ Electricity Transformer Temperature (ETT). [Nguồn ETT-small](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small) · [Bản dữ liệu theo README tác giả](https://drive.google.com/drive/folders/1ZOYpTUa82_jCcxIdTmyr0LXQfvaM9vIy)

Trong `LTSF-Linear/` với môi trường đã kích hoạt, chạy DLinear một epoch để kiểm tra setup. Chương trình phải hoàn tất bước test, in MSE/MAE và ghi chúng vào `result.txt`. [Script ETTh1 dùng để lấy cấu hình](https://github.com/cure-lab/LTSF-Linear/blob/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6/scripts/EXP-LongForecasting/Linear/etth1.sh)

```bash
python -u run_longExp.py --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv --model_id ETTh1_336_96_smoke --model DLinear --data ETTh1 --features M --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 --batch_size 32 --learning_rate 0.005 --train_epochs 1
```

**Kết quả chạy thử trên máy Khang · 27/11/2026.** DLinear chạy hết một epoch và bước test trên 2.785 cửa sổ ETTh1, đạt MSE **0.421914** và MAE **0.433181**. Log ghi cấu hình đầy đủ, bước lưu checkpoint và kết quả test cuối cùng. [Log chạy thử](docs/implementation/evidence/setup/etth1-smoke.log)

- **Máy chạy.** WSL 2, Ubuntu 24.04.5 LTS, CPU AMD Ryzen 7 5800X. CUDA báo không khả dụng. Lệnh trên chạy với hai biến môi trường `OMP_NUM_THREADS=4` và `MKL_NUM_THREADS=4`.
- **Môi trường đã kiểm tra.** Python 3.6.9, PyTorch `1.9.0+cu102`, NumPy 1.19.5, pandas 1.1.5, scikit-learn 0.24.2 và Matplotlib 3.3.4. `python -m pip check` hoàn tất thành công.
- **Dữ liệu thực tế.** ETTh1 có 17.420 mốc giờ và 7 biến. SHA-256 của CSV là `f18de3ad269cef59bb07b5438d79bb3042d3be49bdeecf01c1cd6d29695ee066`. [Tải đúng bản CSV đã chạy](https://raw.githubusercontent.com/zhouhaoyi/ETDataset/1d16c8f4f943005d613b5bc962e9eeb06058cf07/ETT-small/ETTh1.csv)

### Tái lập kết quả chính thức trên ETTh1

Danh dùng 336 giờ lịch sử để dự báo 96 giờ tiếp theo trên cả 7 biến. Lượt chạy dừng sau epoch 7 và nạp lại checkpoint của epoch 4, khi validation loss thấp nhất. Trên 2.785 cửa sổ test, nhóm đạt **MSE 0.384144** và **MAE 0.404713**. Bảng 2 của bài báo công bố MSE 0.375 và MAE 0.399 cho cùng cấu hình. [Báo cáo và lệnh chính thức của Danh](docs/implementation/reproduction-etth1.md#nguồn-dữ-liệu-và-cấu-hình-chạy) · [Log huấn luyện và test](docs/implementation/evidence/etth1/etth1-official-train.log)

Sau khi đã đặt `ETTh1.csv` như trên, mở Bash tại **thư mục gốc repo lab** và chạy khối lệnh sau.

```bash
conda activate LTSF_Linear
(
  cd LTSF-Linear &&
  CUDA_VISIBLE_DEVICES="" python -u run_longExp.py \
    --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv \
    --model_id ETTh1_336_96 --model DLinear --data ETTh1 --features M \
    --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 \
    --batch_size 32 --learning_rate 0.005
)
```

Khi đã có `checkpoint.pth` và `pred.npy` từ lượt chạy này, chạy lệnh sau tại thư mục gốc repo để tính lại MSE/MAE và vẽ hai cửa sổ có MAE thấp nhất và cao nhất trên biến nhiệt độ dầu `OT`. Nếu cần nạp checkpoint để kiểm thử riêng, dùng lệnh `--is_training 0` trong báo cáo. [Đường dẫn checkpoint và lệnh kiểm thử](docs/implementation/reproduction-etth1.md#checkpoint-và-log-của-lần-chạy-chính-thức)

```bash
python scripts/verify_and_plot_etth1.py
```

### Chạy lại thí nghiệm Hà Nội

Theo báo cáo của Nguyên, thí nghiệm dùng CPU trên macOS arm64 với Python 3.10.22, PyTorch 2.14.1 và NumPy 1.26.4. Các lệnh sau dùng ba phiên bản đó. Nhóm chọn thêm phiên bản pandas, scikit-learn và Matplotlib cho các bước chuẩn bị dữ liệu và phân tích. [Cấu hình và kết quả gốc của Nguyên](docs/implementation/evaluation-new-dataset.md)

Từ **thư mục gốc repo lab**, trong Bash có Conda, tạo môi trường một lần. Những lần sau chỉ cần chạy `conda activate Hanoi_DLinear`.

```bash
conda create -y -n Hanoi_DLinear python=3.10.22 pip
conda activate Hanoi_DLinear

if [[ "$(uname -s)" == Darwin ]]; then
  python -m pip install torch==2.14.1
else
  python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.14.1
fi

python -m pip install numpy==1.26.4 pandas==2.2.3 scikit-learn==1.5.2 matplotlib==3.9.4
python -m pip check
python scripts/prepare_hanoi_air_quality.py
```

Script ghi `LTSF-Linear/dataset/hanoi_air_quality.csv`. Bản dùng trong báo cáo có 35.064 dòng dữ liệu theo giờ, 7 biến và SHA-256 `4c325f6c41aceb1590f0d10685225ff8f0a5256f9a04c611e085303a6b404f8a` trên macOS/WSL.

Chạy DLinear từ thư mục gốc repo theo [cấu hình huấn luyện và đánh giá của Nguyên](docs/implementation/evaluation-new-dataset.md#chuẩn-bị-dữ-liệu-chia-tập-và-điều-chỉnh-cấu-hình).

**Khi tính lại MSE/MAE để đối chiếu với log gốc của Duy Nguyên**, dùng môi trường Hà Nội theo cấu hình Nguyên đã ghi trong báo cáo. Trên máy Khang, chạy `conda activate Hanoi_DLinear` trước khi chạy `python scripts/analyze_hanoi_results.py` từ thư mục gốc repo.

## §3.4 · Benchmark hai mô hình trên 9 bộ dữ liệu

So sánh **DLinear gốc** với **Sparse 24h + Conv1D + bypass 48h**. Mỗi bộ dữ liệu có hai checkpoint riêng. Bảng kết quả ghi MSE/MAE validation và test, số mốc, số cửa sổ cùng quy ước chu kỳ cho dữ liệu theo phút, ngày và tuần. [Báo cáo benchmark](docs/implementation/benchmark-34.md)

Dùng môi trường `Hanoi_DLinear` và bản clone của tác giả đã hướng dẫn ở trên. Tải 9 CSV vào `LTSF-Linear/dataset/`, giữ đúng tên trong bảng dữ liệu của báo cáo. [Bộ dữ liệu tác giả sử dụng](https://drive.google.com/drive/folders/1ZOYpTUa82_jCcxIdTmyr0LXQfvaM9vIy)

Từ gốc repo, dòng đầu train cả hai mô hình trên từng bộ và lưu checkpoint có MSE validation thấp nhất vào `outputs/benchmark-34/`. Dòng sau nạp các checkpoint để đánh giá test và tạo lại báo cáo. Để chỉ train một cặp, thêm ví dụ `--datasets ETTh1` vào lệnh train.

```bash
python scripts/train_forecasting.py
python scripts/benchmark_forecasting.py
```

### Chạy lại hai thí nghiệm bổ sung

Từ gốc repo, dùng môi trường `Hanoi_DLinear` ở trên. Chạy lần lượt để quá trình huấn luyện không ảnh hưởng đến phép đo thời gian.

| Thí nghiệm | Đầu vào | Lệnh | Số liệu |
|---|---|---|---|
| Ba seed trên ETTh1, ETTh2 và Hà Nội | Hai CSV ETT và `hanoi_air_quality.csv` | `python scripts/run_multi_seed.py` | [JSON theo seed](docs/implementation/evidence/multi-seed-34.json) |
| Thời gian forward trên chín bộ | Chín CSV và 18 checkpoint từ bước benchmark | `python scripts/benchmark_inference_latency.py` | [JSON từng lần đo](docs/implementation/evidence/inference-latency-34.json) |

Lệnh đầu huấn luyện lại 18 mô hình vào `outputs/multi-seed-34/seed-*/`. Thêm `--workers 1` để chạy tuần tự trên máy ít lõi. Lệnh sau chỉ đọc checkpoint ở `outputs/benchmark-34/`. Mỗi lệnh thay thế JSON tương ứng khi hoàn tất. Các bảng Markdown ghi lại lượt đo của nhóm, cần đối chiếu lại khi thay số liệu.

## Checklist theo đề bài

- [x] Phân tích bài báo theo sáu mục trong đề (§3.2).
- [ ] Triển khai hoặc tái lập mô hình. Giải thích luồng code, dữ liệu, cách huấn luyện và cách đánh giá (§3.3).
- [ ] Tái lập ít nhất một kết quả chính hoặc chạy đánh giá tương đương nếu không thể tái lập đầy đủ. Đánh giá thêm trên ít nhất một bộ dữ liệu mà bài báo chưa sử dụng (§3.3).
- [ ] Chọn đúng một hướng đóng góp là ứng dụng thực tế hoặc cải tiến mô hình. Đánh giá đóng góp bằng kết quả thực nghiệm (§3.4).
- [ ] Chuẩn bị mã nguồn hoặc link GitHub kèm hướng dẫn cài đặt và chạy, video tối đa 30 phút, và báo cáo PDF theo mẫu IEEE Conference (§4).

## Trích dẫn bài báo

Ailing Zeng, Muxi Chen, Lei Zhang, và Qiang Xu (2023). *Are Transformers Effective for Time Series Forecasting?* Proceedings of the AAAI Conference on Artificial Intelligence, 37(9), 11121–11128. [DOI 10.1609/aaai.v37i9.26317](https://doi.org/10.1609/aaai.v37i9.26317).
