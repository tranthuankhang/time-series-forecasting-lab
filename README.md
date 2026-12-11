# Time Series Forecasting Lab — LTSF-Linear Reproduction & SparseConvBypass Improvement

Dự án nghiên cứu, tái lập và cải tiến mô hình dự báo chuỗi thời gian đa biến dài hạn (**Long-term Time Series Forecasting — LTSF**) dựa trên họ mô hình tuyến tính **LTSF-Linear** (Zeng et al., AAAI 2023).

Repository bao gồm đầy đủ mã nguồn, quy trình cài đặt môi trường, dữ liệu đối chiếu và bằng chứng thực nghiệm cho ba nội dung chính:
1. **Phân tích bài báo gốc & giải thích mã nguồn DLinear:** Hệ thống hóa phương pháp (Linear, DLinear, NLinear), công trình đối chứng, giao thức thực nghiệm và luồng thực thi chi tiết của DLinear.
2. **Tái lập DLinear trên ETTh1 & đánh giá trên bộ dữ liệu mới (Hanoi Air Quality):** Tái lập chính thức kết quả đa biến `336 → 96` giờ trên ETTh1 từ đúng commit mã nguồn tác giả và kiểm chứng khả năng tổng quát hóa của DLinear trên dữ liệu chất lượng không khí Hà Nội (`96, 192, 336, 720` giờ).
3. **Đề xuất & đánh giá mô hình cải tiến (`SparseConvBypass`):** Giữ nguyên nhánh xu hướng của DLinear và thay phép chiếu tuyến tính đặc ở nhánh phần dư bằng khối `Conv1D` hai lớp, phép gập chiếu theo pha chu kỳ và nhánh bypass ngắn hạn — so sánh công bằng trên 9 bộ dữ liệu chuẩn, kiểm tra độ ổn định qua 3 seed, bóc tách thành phần (ablation), dự báo Hà Nội 4–30 ngày và đo thời gian suy luận trên CPU.

---

## Nguồn bài báo & Công trình tham khảo

### 1. Bài báo gốc được nghiên cứu và tái lập
- **Are Transformers Effective for Time Series Forecasting?**  
  Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu · *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI 2023)*, Vol. 37, No. 9, pp. 11121–11128.  
  - Bài báo chính thức: [DOI 10.1609/aaai.v37i9.26317](https://doi.org/10.1609/aaai.v37i9.26317) · [Bản PDF AAAI 2023 trong repo](docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf)
  - Bản mở rộng có phụ lục: [arXiv:2205.13504v3](https://arxiv.org/abs/2205.13504v3)
  - Mã nguồn công khai của tác giả (commit ghim): [`cure-lab/LTSF-Linear` @ `0c11366`](https://github.com/cure-lab/LTSF-Linear/tree/0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6)

### 2. Hai bài báo nền tảng cho phần cải tiến (`SparseConvBypass`)
1. **SparseTSF: Modeling Long-term Time Series Forecasting with 1k Parameters** *(ICML 2024 Oral)*  
   Shengsheng Lin, Weiwei Lin, Wentai Wu, Haojun Chen, Junjie Yang · *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR Vol. 235, pp. 30211–30226.  
   - Liên kết: [PMLR Proceedings](https://proceedings.mlr.press/v235/lin24n.html) · [arXiv:2405.00946](https://arxiv.org/abs/2405.00946) · [GitHub `lss-1138/SparseTSF`](https://github.com/lss-1138/SparseTSF)
   - *Đóng góp tham khảo:* Ý tưởng gập chuỗi theo chu kỳ (*cross-period sparse forecasting*) và tích chập cộng dư trước khi gập để nén số tham số chiếu theo trục thời gian.
2. **ModernTCN: A Modern Pure Convolution Structure for General Time Series Analysis** *(ICLR 2024 Spotlight)*  
   Donghao Luo, Xue Wang · *International Conference on Learning Representations (ICLR 2024)*.  
   - Liên kết: [OpenReview](https://openreview.net/forum?id=vpJMJerXHU) · [ICLR 2024 Proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/86b1437c1e4c3b3c4debff98234a67e7-Abstract-Conference.html) · [GitHub `luodhhh/ModernTCN`](https://github.com/luodhhh/ModernTCN)
   - *Đóng góp tham khảo:* Hướng tiếp cận dùng tích chập theo trục thời gian để trích xuất ngữ cảnh cục bộ lân cận trước khi dự báo.

---

## Cấu trúc thư mục

```text
time-series-forecasting-lab/
├── README.md                                  # Hướng dẫn cài đặt, dữ liệu và tái lập toàn bộ thí nghiệm
├── REPORT_GUIDE.md                            # Bản đồ ánh xạ nội dung và bằng chứng cho báo cáo IEEE
├── docs/
│   ├── assignment-and-paper/
│   │   ├── lab-03-guidelines.pdf              # Yêu cầu đồ án gốc
│   │   └── zeng-et-al-2023-ltsf-linear.pdf    # Bài báo AAAI 2023 gốc (8 trang)
│   ├── analysis/
│   │   ├── 01-method-analysis.md              # Phân tích bài toán, công trình liên quan và lý thuyết LTSF-Linear
│   │   └── 02-experiment-analysis.md          # Phân tích metric, 9 bộ dữ liệu, thiết lập và kết quả bài báo gốc
│   └── implementation/
│       ├── code-walkthrough.md                # Giải thích luồng thực thi, data loader và tensor shape của DLinear
│       ├── reproduction-etth1.md              # Kết quả tái lập chính thức DLinear trên ETTh1 (336 → 96)
│       ├── evaluation-new-dataset.md          # Đánh giá DLinear trên bộ dữ liệu mới Hanoi Air Quality (4–30 ngày)
│       ├── benchmark-34.md                    # So sánh DLinear và SparseConvBypass trên 9 bộ dữ liệu chuẩn
│       ├── unified-ablation-hanoi-34.md       # Bóc tách 5 biến thể (ablation) và dự báo Hà Nội 4–30 ngày
│       ├── multi-seed-34.md                   # Đánh giá độ ổn định qua 3 seed (2021, 2022, 2023)
│       ├── model-behavior-34.md               # Phân tích sai số theo horizon, trường hợp ILI và tắt nhánh lúc inference
│       ├── inference-latency-34.md            # Đo thời gian suy luận trên CPU (batch 1 và batch 32)
│       └── evidence/                          # Log chạy gốc, JSON bằng chứng (benchmark/ablation/multi-seed/latency) và hình vẽ
├── scripts/
│   ├── forecast_models.py                     # Cài đặt kiến trúc SparseConvBypass và các biến thể ablation
│   ├── train_forecasting.py                   # Huấn luyện công bằng DLinear và SparseConvBypass trên 9 bộ dữ liệu
│   ├── benchmark_forecasting.py               # Đánh giá checkpoint benchmark trên tập test và xuất báo cáo JSON/MD
│   ├── run_unified_ablation_and_hanoi.py      # Chạy ablation 5 biến thể (ETTh1, ETTh2, Hanoi) và 4 horizon Hà Nội
│   ├── run_multi_seed.py                      # Chạy thực nghiệm 3 seed (2021, 2022, 2023) trên ETTh1, ETTh2, Hanoi
│   ├── benchmark_inference_latency.py         # Đo thời gian forward trung vị trên CPU cho 9 bộ dữ liệu
│   ├── verify_and_plot_etth1.py               # Kiểm chứng độc lập MSE/MAE ETTh1 và vẽ 2 cửa sổ tốt/xấu biến OT
│   ├── prepare_hanoi_air_quality.py           # Tải và tiền xử lý dữ liệu chất lượng không khí Hà Nội (Open-Meteo CAMS)
│   └── analyze_hanoi_results.py               # Tính lại metric z-score / µg/m³ cho Hà Nội và vẽ biểu đồ
├── tests/
│   ├── test_forecast_models.py                # Kiểm thử đơn vị shape, số tham số và căn pha của SparseConvBypass
│   ├── test_prepare_hanoi_air_quality.py      # Kiểm thử tiền xử lý dữ liệu Hà Nội
│   └── test_analyze_hanoi_results.py          # Kiểm thử quy trình tính metric dữ liệu Hà Nội
├── report/                                    # main.tex, references.bib, tables/, figures/, make_figures.py và main.pdf
├── presentation/                              # Nội dung slide thuyết trình và tài nguyên hình vẽ
├── LTSF-Linear/                               # (Không theo dõi trên git) Mã nguồn tác giả clone ở Bước 1 + thư mục dataset/
└── outputs/                                   # (Không theo dõi trên git) Checkpoint sinh ra khi huấn luyện mô hình cải tiến
```

### Biên dịch báo cáo IEEE

[Bản PDF](report/main.pdf) dùng XeLaTeX và BibTeX (bộ TeX có IEEEtran và các gói LaTeX tiêu chuẩn). Các hình đã có trong [report/figures/](report/figures/). Để tái tạo cả ba hình, cài Matplotlib và Pillow vào môi trường Python. Chạy từ thư mục gốc của repo:

~~~sh
cd report
python make_figures.py
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
~~~

Script tính chênh lệch MSE và MAE từ JSON gốc của benchmark. Hình Hà Nội lấy các đường dự báo và đường CAMS từ ảnh bằng chứng đã lưu trong repo. Để vẽ lại từ mảng dự báo sau khi huấn luyện, dùng `scripts/analyze_hanoi_results.py` theo hướng dẫn đánh giá Hà Nội.

---

## Bộ dữ liệu sử dụng và liên kết tải

Toàn bộ thí nghiệm sử dụng **10 bộ dữ liệu chuỗi thời gian đa biến**: 9 bộ dữ liệu chuẩn của bài báo Zeng et al. (2023) và 1 bộ dữ liệu mới (**Hanoi Air Quality**) nằm ngoài bài báo gốc.

- **Tải trọn bộ 9 file CSV chuẩn (Google Drive của nhóm tác giả LTSF-Linear):** [LTSF-Linear All Six Datasets (Google Drive)](https://drive.google.com/drive/folders/1ZOYpTUa82_jCcxIdTmyr0LXQfvaM9vIy)  
  Sau khi tải, đặt toàn bộ CSV vào thư mục `LTSF-Linear/dataset/` với đúng tên tệp ở bảng dưới.
- **Tạo tự động bộ dữ liệu mới Hanoi Air Quality:** Chạy `python scripts/prepare_hanoi_air_quality.py` (tải trực tiếp từ Open-Meteo Air Quality API và lưu về `LTSF-Linear/dataset/hanoi_air_quality.csv`).

| Bộ dữ liệu | Tên tệp trong `LTSF-Linear/dataset/` | Số biến ($C$) | Số mốc | Tần suất | Nguồn gốc & Liên kết |
|---|---|---:|---:|---|---|
| **ETTh1** | `ETTh1.csv` | 7 | 17.420 | 1 giờ | [ETDataset (`zhouhaoyi/ETDataset`)](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small) · [Bản CSV đúng commit](https://raw.githubusercontent.com/zhouhaoyi/ETDataset/1d16c8f4f943005d613b5bc962e9eeb06058cf07/ETT-small/ETTh1.csv) |
| **ETTh2** | `ETTh2.csv` | 7 | 17.420 | 1 giờ | [ETDataset (`zhouhaoyi/ETDataset`)](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small) |
| **ETTm1** | `ETTm1.csv` | 7 | 69.680 | 15 phút\* | [ETDataset (`zhouhaoyi/ETDataset`)](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small) |
| **ETTm2** | `ETTm2.csv` | 7 | 69.680 | 15 phút\* | [ETDataset (`zhouhaoyi/ETDataset`)](https://github.com/zhouhaoyi/ETDataset/tree/main/ETT-small) |
| **Electricity** | `electricity.csv` | 321 | 26.304 | 1 giờ | [UCI ElectricityLoadDiagrams20112014](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014) · [Lai et al. benchmark](https://github.com/laiguokun/multivariate-time-series-data) |
| **Traffic** | `traffic.csv` | 862 | 17.544 | 1 giờ | [Caltrans PeMS](https://pems.dot.ca.gov/) · [Lai et al. benchmark](https://github.com/laiguokun/multivariate-time-series-data) |
| **Exchange-Rate** | `exchange_rate.csv` | 8 | 7.588 | 1 ngày | [Lai et al. (2018) multivariate-time-series-data](https://github.com/laiguokun/multivariate-time-series-data) |
| **Weather** | `weather.csv` | 21 | 52.696 | 10 phút | [MPI-BGC Jena Weather Station](https://www.bgc-jena.mpg.de/wetter/) |
| **ILI** | `national_illness.csv` | 7 | 966 | 1 tuần | [CDC FluView / ILINet](https://gis.cdc.gov/grasp/fluview/fluportaldashboard.html) |
| **Hanoi Air Quality** *(mới)* | `hanoi_air_quality.csv` | 7 | 35.064 | 1 giờ | [Open-Meteo Air Quality API (mô hình CAMS)](https://open-meteo.com/en/docs/air-quality-api) |

*\*Lưu ý về ETTm1/ETTm2:* Bảng 1 của bản in AAAI 2023 ghi nhầm `5min`, tuy nhiên dữ liệu CSV thực tế và Phụ lục B.1 bản arXiv v3 đều lấy mẫu mỗi **15 phút**.

**Mã băm đối chiếu (SHA-256) của hai bộ dữ liệu trọng tâm:**
- `ETTh1.csv`: `f18de3ad269cef59bb07b5438d79bb3042d3be49bdeecf01c1cd6d29695ee066`
- `hanoi_air_quality.csv`: `4c325f6c41aceb1590f0d10685225ff8f0a5256f9a04c611e085303a6b404f8a` (tọa độ Hà Nội `21.0285, 105.8542`, `2022-12-01 00:00` đến `2026-11-30 23:00` theo `Asia/Ho_Chi_Minh`, 7 biến: `pm10`, `carbon_monoxide`, `nitrogen_dioxide`, `sulphur_dioxide`, `ozone`, `dust`, `pm2_5`).

> Do tổng dung lượng 10 tệp CSV xấp xỉ ~240 MB và thư mục `LTSF-Linear/` được đặt trong `.gitignore`, các tệp CSV không commit trực tiếp vào GitHub mà được tải từ các nguồn công khai ở trên.

---

## Cài đặt môi trường ảo

Các lệnh dưới đây chạy trong Bash (Linux, macOS hoặc Ubuntu/WSL2 trên Windows) có cài sẵn **Conda**.

### Bước 1 · Clone mã nguồn và lấy đúng commit `LTSF-Linear` của tác giả

```bash
git clone https://github.com/tranthuankhang/time-series-forecasting-lab.git
cd time-series-forecasting-lab

# Tải đúng phiên bản mã nguồn DLinear của tác giả mà nhóm đã sử dụng
git clone https://github.com/cure-lab/LTSF-Linear.git LTSF-Linear
git -C LTSF-Linear checkout --detach 0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6

# Kiểm tra lại commit đã checkout (phải khớp 0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6)
git -C LTSF-Linear rev-parse HEAD
```

### Bước 2 · Tạo môi trường ảo Conda

Dự án dùng **hai môi trường ảo tách biệt** nhằm bảo đảm vừa tái lập nguyên vẹn cấu hình cũ của tác giả (`Python 3.6.9` / `PyTorch 1.9.0`), vừa chạy toàn bộ dữ liệu mới và thí nghiệm cải tiến trên nền Python/PyTorch hiện đại.

#### Môi trường 1: `LTSF_Linear` (Dùng cho tái lập nguyên bản DLinear trên ETTh1)

```bash
conda create -y -n LTSF_Linear python=3.6.9
conda activate LTSF_Linear
python -m pip install -r LTSF-Linear/requirements.txt
python -m pip check
python -c "import sys, torch; print(sys.version); print(torch.__version__)"
```

Phiên bản thư viện chính đã kiểm chứng: `Python 3.6.9`, `torch==1.9.0+cu102`, `numpy==1.19.5`, `pandas==1.1.5`, `scikit-learn==0.24.2`, `matplotlib==3.3.4`.

> **Lưu ý trên GPU đời mới (CUDA sm\_120 / RTX 50-series):** Do `torch==1.9.0+cu102` không hỗ trợ kiến trúc CUDA mới và `run_longExp.py` khai báo `--use_gpu` kiểu `bool`, hãy đặt `CUDA_VISIBLE_DEVICES=""` ở đầu lệnh để ép chạy CPU mà không cần chỉnh sửa mã nguồn tác giả.

#### Môi trường 2: `Hanoi_DLinear` (Dùng cho dữ liệu mới Hà Nội, toàn bộ thí nghiệm cải tiến `SparseConvBypass` và unit tests)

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
```

**Môi trường phần cứng đã kiểm chứng:**
- Tái lập ETTh1: Ubuntu/WSL2 trên CPU Intel Core Ultra 5 245KF (và kiểm tra cài đặt trên AMD Ryzen 7 5800X).
- Đánh giá DLinear trên Hà Nội: macOS arm64 CPU (`--num_workers 0`).
- Benchmark chín bộ, thí nghiệm ba seed và độ trễ CPU: Ubuntu/WSL2 trên CPU AMD Ryzen 7 5800X.
- Ablation và bốn horizon Hà Nội: CPU macOS arm64, một luồng PyTorch (Python 3.10.22, PyTorch 2.14.1, pandas 2.3.3). Kết quả nằm trong [unified-ablation-hanoi-34.json](docs/implementation/evidence/unified-ablation-hanoi-34.json).

---

## Hướng dẫn chạy toàn bộ thí nghiệm

Mọi lệnh bên dưới đều chạy từ **thư mục gốc của repository** sau khi đã đặt đủ CSV vào `LTSF-Linear/dataset/`.

### 1. Kiểm tra cài đặt nhanh (1-epoch smoke test trên ETTh1)

Xác nhận môi trường `LTSF_Linear` và đường dẫn `LTSF-Linear/dataset/ETTh1.csv` hoạt động bình thường trước khi chạy đầy đủ:

```bash
conda activate LTSF_Linear
(
  cd LTSF-Linear &&
  CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 python -u run_longExp.py \
    --is_training 1 --root_path ./dataset/ --data_path ETTh1.csv \
    --model_id ETTh1_336_96_smoke --model DLinear --data ETTh1 --features M \
    --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 \
    --batch_size 32 --learning_rate 0.005 --train_epochs 1
)
```

Kết quả đối chiếu (1 epoch): `MSE 0.421914`, `MAE 0.433181` ([log chạy thử](docs/implementation/evidence/setup/etth1-smoke.log)).

### 2. Tái lập kết quả chính thức DLinear trên ETTh1 (336 → 96 giờ)

Huấn luyện DLinear đa biến với `fix_seed = 2021`, `batch_size = 32`, `learning_rate = 0.005`, `train_epochs = 10`, `patience = 3` (early stopping theo validation loss):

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

- **Kiểm thử lại trực tiếp từ checkpoint đã lưu (`--is_training 0`):**

```bash
(
  cd LTSF-Linear &&
  CUDA_VISIBLE_DEVICES="" python -u run_longExp.py \
    --is_training 0 --root_path ./dataset/ --data_path ETTh1.csv \
    --model_id ETTh1_336_96 --model DLinear --data ETTh1 --features M \
    --seq_len 336 --pred_len 96 --enc_in 7 --des Exp --itr 1 \
    --batch_size 32 --learning_rate 0.005
)
```

- **Tính lại độc lập MSE/MAE và vẽ 2 cửa sổ tốt/xấu trên biến nhiệt độ dầu `OT`:**

```bash
python scripts/verify_and_plot_etth1.py
```

Kết quả đối chiếu chính thức: dừng sớm sau epoch 7, nạp checkpoint epoch 4, đạt **MSE `0.384144`** và **MAE `0.404713`** trên 2.785 cửa sổ test (so với Bảng 2 bài báo: `0.375` / `0.399`). Xem chi tiết tại [Báo cáo tái lập ETTh1](docs/implementation/reproduction-etth1.md).

### 3. Đánh giá DLinear trên bộ dữ liệu mới (Hanoi Air Quality, 4–30 ngày)

```bash
conda activate Hanoi_DLinear

# 3.1. Tải và tạo file LTSF-Linear/dataset/hanoi_air_quality.csv
python scripts/prepare_hanoi_air_quality.py

# 3.2. Huấn luyện và kiểm thử DLinear trên 4 horizon: 96, 192, 336, 720 giờ
(
  cd LTSF-Linear
  for horizon in 96 192 336 720; do
    python -u run_longExp.py \
      --is_training 1 --root_path ./dataset/ --data_path hanoi_air_quality.csv \
      --model_id "HanoiAQ_336_${horizon}" --model DLinear --data custom \
      --features M --target pm2_5 --freq h --seq_len 336 --label_len 48 \
      --pred_len "$horizon" --enc_in 7 --dec_in 7 --c_out 7 --des Exp --itr 1 \
      --batch_size 32 --learning_rate 0.005 --train_epochs 10 --patience 3 \
      --num_workers 0
  done
)

# 3.3. Đối chiếu metric z-score 7 biến, tính MAE/RMSE riêng PM2.5 (µg/m³) và vẽ hình
python scripts/analyze_hanoi_results.py
```

Xem chi tiết kết quả và phân tích lỗi tại [Đánh giá trên dữ liệu chất lượng không khí Hà Nội](docs/implementation/evaluation-new-dataset.md).

### 4. Thực nghiệm mô hình cải tiến (`SparseConvBypass` vs `DLinear`)

Tất cả các thực nghiệm cải tiến dùng môi trường `Hanoi_DLinear`, cùng một giao thức công bằng (`Adam`, `MSELoss`, `batch_size = 32`, giữ batch cuối, `lr = 0.005` giảm một nửa mỗi epoch, tối đa 10 epoch, `patience = 3`, chọn checkpoint theo MSE validation thấp nhất).

```bash
conda activate Hanoi_DLinear
```

1. **Benchmark công bằng trên 9 bộ dữ liệu chuẩn (seed 2021):**
   Huấn luyện 18 checkpoint vào `outputs/benchmark-34/` rồi đánh giá test và cập nhật báo cáo:
   ```bash
   python scripts/train_forecasting.py
   python scripts/benchmark_forecasting.py
   ```
   *Tùy chọn chạy lẻ từng bộ dữ liệu hoặc chỉnh số luồng CPU:* `python scripts/train_forecasting.py --datasets ETTh1 ETTh2 --threads 2`

2. **Thí nghiệm bóc tách thành phần (Ablation 5 biến thể) & dự báo Hà Nội 4–30 ngày:**
   So sánh `DLinear`, `Sparse24h`, `SparseConv1D`, `SparseBypass`, `SparseConvBypass` trên ETTh1, ETTh2, Hanoi (336 → 96) và đánh giá Hà Nội qua 4 horizon `96, 192, 336, 720` giờ:
   ```bash
   python scripts/run_unified_ablation_and_hanoi.py
   ```

3. **Đánh giá độ ổn định qua 3 seed (`2021, 2022, 2023`) trên ETTh1, ETTh2 và Hà Nội (H = 96):**
   Huấn luyện 18 mô hình vào `outputs/multi-seed-34/seed-*/` và lưu thống kê theo cặp vào JSON:
   ```bash
   python scripts/run_multi_seed.py
   # Trên máy ít lõi CPU, chạy tuần tự bằng:
   # python scripts/run_multi_seed.py --workers 1
   ```

4. **Đo thời gian suy luận trên CPU (Batch 1 & Batch 32 trên cả 9 bộ dữ liệu):**
   Chạy sau khi bước benchmark (1) đã tạo đủ 18 checkpoint trong `outputs/benchmark-34/` (chạy khi máy rảnh để tránh nhiễu đo thời gian):
   ```bash
   python scripts/benchmark_inference_latency.py
   ```

### 5. Chạy kiểm thử tự động (Unit Tests)

Kiểm tra shape đầu ra, số tham số, cơ chế căn pha của `SparseConvBypass` và logic tiền xử lý/tính metric dữ liệu Hà Nội:

```bash
conda activate Hanoi_DLinear
python -m unittest discover -s tests -v
```

---

## Tóm tắt kết quả chính

| Hạng mục thực nghiệm | Kết quả định lượng chính | Báo cáo & Bằng chứng |
|---|---|---|
| **Tái lập DLinear trên ETTh1 (336 → 96)** | Nhóm đạt MSE `0.384144` / MAE `0.404713` (bài báo Bảng 2: `0.375` / `0.399`). | [Báo cáo](docs/implementation/reproduction-etth1.md) · [Log](docs/implementation/evidence/etth1/etth1-official-train.log) |
| **DLinear trên dữ liệu mới Hà Nội (4–30 ngày)** | MSE z-score 7 biến tăng từ `0.781644` (96h) lên `0.896896` (720h); MAE riêng PM2.5 từ `18,47` lên `20,48` µg/m³. | [Báo cáo](docs/implementation/evaluation-new-dataset.md) · [Logs](docs/implementation/evidence/new-dataset/) |
| **Benchmark `SparseConvBypass` (9 bộ, seed 2021)** | Giảm **26,1%–46,3%** tham số trên 9/9 bộ (`64.704 → 34.761` ở cấu hình giờ); giảm MSE **5/9** bộ (`-3.69%` trên ETTh2 đến `+22.41%` trên ILI) và MAE **4/9** bộ. | [Báo cáo](docs/implementation/benchmark-34.md) · [JSON](docs/implementation/evidence/benchmark-34.json) |
| **Độ ổn định 3 seed (ETTh1, ETTh2, Hanoi, H = 96)** | Giảm cả MSE & MAE ở **3/3 seed** trên ETTh2 (`-2,98%` MSE) và Hà Nội (`-0,92%` MSE); ETTh1 chỉ giảm **1/3 seed** (`+0,44%` MSE). | [Báo cáo](docs/implementation/multi-seed-34.md) · [JSON](docs/implementation/evidence/multi-seed-34.json) |
| **Ablation 5 biến thể & Hà Nội 4–30 ngày** | `SparseConvBypass` đạt MSE thấp nhất trong 5 biến thể trên ETTh2 (`0.287100`) và Hà Nội (`0.769666`); thắng z-score 3/4 horizon Hà Nội. | [Báo cáo](docs/implementation/unified-ablation-hanoi-34.md) · [JSON](docs/implementation/evidence/unified-ablation-hanoi-34.json) |
| **Phân tích lỗi & thời gian suy luận CPU** | Giải thích suy giảm trên ILI (giả thuyết lệch chu kỳ 24 vs 52 tuần); đánh đổi CPU latency tăng `2,36×–3,44×` (batch 1) và `1,53×–8,30×` (batch 32). | [Hành vi lỗi](docs/implementation/model-behavior-34.md) · [CPU Latency](docs/implementation/inference-latency-34.md) · [JSON](docs/implementation/evidence/inference-latency-34.json) |

---

## Trích dẫn

```bibtex
@inproceedings{zeng2023ltsf,
  title     = {Are Transformers Effective for Time Series Forecasting?},
  author    = {Zeng, Ailing and Chen, Muxi and Zhang, Lei and Xu, Qiang},
  booktitle = {Proceedings of the AAAI Conference on Artificial Intelligence},
  volume    = {37},
  number    = {9},
  pages     = {11121--11128},
  year      = {2023},
  doi       = {10.1609/aaai.v37i9.26317}
}

@inproceedings{lin2024sparsetsf,
  title     = {SparseTSF: Modeling Long-term Time Series Forecasting with 1k Parameters},
  author    = {Lin, Shengsheng and Lin, Weiwei and Wu, Wentai and Chen, Haojun and Yang, Junjie},
  booktitle = {Proceedings of the 41st International Conference on Machine Learning (ICML)},
  series    = {Proceedings of Machine Learning Research},
  volume    = {235},
  pages     = {30211--30226},
  year      = {2024}
}

@inproceedings{luo2024moderntcn,
  title     = {ModernTCN: A Modern Pure Convolution Structure for General Time Series Analysis},
  author    = {Luo, Donghao and Wang, Xue},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2024}
}
```
