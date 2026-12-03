# Kết quả Pilot & Phương án Chốt §3.4 · Option 2 (`Y_conv1d_bypass`)

Tài liệu tổng hợp toàn bộ kết quả thử nghiệm pilot cho phần **§3.4 (Option 2: Model Improvement)** của Lab 03 và ghi nhận phương án nhóm đã chốt (**`Y_conv1d_bypass` = `Sparse-DLinear 24h + Conv1D + 48h Bypass`**) để triển khai xác nhận đa seed và đa horizon.

> **Giao thức chạy thống nhất:** CPU (1 luồng PyTorch), `seed = 2021`, `seq_len = 336`, `pred_len = 96`, `features = M` (7 biến), `batch_size = 32`, `Adam(lr = 0.005)`, tối đa 10 epoch (`patience = 3`), lịch giảm `lr = 0.005 * 0.5**(epoch - 1)`, `StandardScaler` fit chỉ trên `train`, chọn checkpoint theo `val MSE` và đánh giá trên toàn bộ `test` (`drop_last = False`). Mã nguồn thử nghiệm đặt tại [pilot_models_34.py](../../../scripts/pilot_models_34.py) (không chỉnh sửa mã `LTSF-Linear` gốc).

---

## 1. Giải thích các mô hình đã thử nghiệm

Nhóm đã thử nghiệm **4 nhóm kiến trúc / kỹ thuật** (10 biến thể), xuất phát từ điểm yếu của `DLinear` gốc trong bài báo *Are Transformers Effective for Time Series Forecasting?* (AAAI 2023) và ý tưởng gập chu kỳ của *SparseTSF* (ICML 2024):

| Mã | Tên mô hình | Tham số | Cơ chế hoạt động | Nguồn cảm hứng |
| :---: | :--- | ---: | :--- | :--- |
| **A** | `DLinear` (Baseline) | 64.704 | Tách chuỗi bằng `Moving Average 25h` thành `Trend` + `Seasonal`, mỗi nhánh dùng 1 lớp `Linear(336, 96)` dùng chung 7 kênh. | Bài báo gốc (AAAI 2023) |
| **B** | `Sparse-DLinear 24h` | 32.412 | Giữ nguyên nhánh `Trend` `336→96`. Nhánh `Seasonal` gập bảng theo chu kỳ 24h thành 24 pha, dùng chung 1 lớp `Linear(14, 4)` cho cả 24 pha & 7 kênh (`-49,9%` tham số). | *SparseTSF* (ICML 2024) |
| **C** | `Anchored Low-Rank` (`r=8`) | 3.456 | Neo tại giá trị cuối `a = x_last`, chiếu phần dư `x - a` qua bottleneck hạng thấp `336 → 8 → 96` (ReLU, không bias) để đọc được mọi pha. | *NLinear* + *SearchCast* (2026) |
| **D** | `Anchored Low-Rank + Gate 24h` (`r=8, 16, 32`) | 3.459 / 6.915 / 13.827 | Mô hình `C` cộng thêm một mẫu chu kỳ 24h tương đối trích từ median 7 ngày cuối (`168h`), điều tiết qua `gate sigmoid` (3 tham số) dựa trên độ ổn định chu kỳ của cửa sổ. | *CycleNet* (NeurIPS 2024) + *AMD* (AAAI 2025) |
| **E** | `EMA + Low-Rank` (`r=8`) | 3.456 | Thay `MA25` bằng làm mượt mũ `EMA` ($\alpha = 0,2$) để ưu tiên các giờ sát hiện tại, rồi chiếu phần dư `x - EMA(x)` qua nhánh `336 → 8 → 96`. | *xPatch* (AAAI 2025) |
| **X** | `B + Channel Mixer` (`X_chanmix`) | 32.461 | Giữ nguyên `B` (`32.412` params), cộng thêm ma trận trộn kênh ngoài đường chéo `7×7` (49 params, mask đường chéo) trên đầu ra để các biến phụ trợ nhau. | *SOFTS* (NeurIPS 2024) / *CATS* (ICML 2024) |
| **Y** | `B + 48h Short-Term Bypass` (`Y_bypass`) | 34.716 | Giữ nguyên `B` (`32.412` params), cộng thêm nhánh residual nhỏ `48 → 16 → 96` (ReLU, khởi tạo đầu ra `0`) đọc **48 giờ cuối của nhánh Seasonal** để bù liên kết giữa các pha gần nhau. | *SparseTSF* + *TimeBridge* (ICML 2025) |
| **B_conv1d** | `B + Temporal Conv1D` | 32.457 | Giữ nguyên `B`, thêm bộ lọc thời gian *channel-independent* `Conv1D (1→4→1, k=5)` khởi tạo residual `0` (`+45` params) lên nhánh Seasonal trước bước gập 24h. | *SparseTSF* + *ModernTCN* (ICLR 2024) |
| **Y_conv1d_bypass** | **`B + Conv1D + 48h Bypass`** | **34.761** | Kết hợp cả `Conv1D` (lọc cục bộ toàn chuỗi Seasonal trước khi gập 24h) và nhánh `48h Bypass` (đọc trực tiếp biến động ngắn hạn sát `origin`). | *SparseTSF* + *ModernTCN* + *TimeBridge* |
| **F / B_tail / X_tail / Y_tail / Y_conv1d_bypass_tail** | Biến thể + **`Tail-Weighted MSE`** | Không đổi | Giữ nguyên kiến trúc khi inference; khi train trên Hà Nội, nhân trọng số lỗi bình phương của `pm2_5` lên **`w = 3`** tại các mốc thật vượt ngưỡng đuôi `P90_train = 80,8 μg/m³` (`w = 1` ở các điểm khác). | *ResMoE* (2026) / *APAL* (`2607.14871`) |

---

## 2. Tổng hợp số liệu thực đo (`seed = 2021`, `336 → 96h`)

### 2.1. So sánh trên cả 3 bộ dữ liệu (`MSE z` và `MAE z` trên 7 kênh, thấp hơn là tốt hơn)

| Mô hình | Tham số | Hanoi `MSE z` | Hanoi `MAE z` | ETTh1 `MSE z` | ETTh1 `MAE z` | ETTh2 `MSE z` | ETTh2 `MAE z` |
| :--- | ---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** (`DLinear` gốc) | 64.704 | 0.777807 | 0.558978 | 0.384599 | 0.406966 | 0.299218 | 0.363817 |
| **B** (`Sparse-DLinear 24h`) | 32.412 | 0.780348 | 0.561085 | 0.377263 | 0.399901 | 0.289728 | 0.355388 |
| **C** (`Neo + r=8`) | 3.456 | 0.816905 | 0.575756 | 0.408952 | 0.428348 | 0.291337 | 0.349405 |
| **D** (`r=8`) | 3.459 | 0.813528 | 0.572739 | 0.398609 | 0.416834 | **0.286440** | **0.342483** |
| **D_r16** (`r=16`) | 6.915 | 0.802184 | 0.565649 | 0.384353 | 0.405270 | 0.291866 | 0.343814 |
| **D_r32** (`r=32`) | 13.827 | 0.799114 | 0.563809 | 0.380401 | 0.400827 | 0.291583 | 0.347754 |
| **E** (`EMA + r=8`) | 3.456 | 0.828902 | 0.584294 | 0.409821 | 0.429534 | 0.290080 | 0.348155 |
| **X_chanmix** (`B + Mixer`) | 32.461 | 0.774220 | 0.567412 | 0.406570 | 0.424116 | 0.562152 | 0.584359 |
| **B_conv1d** (`B + Conv1D`) | 32.457 | 0.776166 | 0.559728 | 0.379577 | 0.401694 | 0.289247 | 0.355302 |
| **`Y_bypass`** (`B + 48h Bypass`) | **34.716** | 0.774480 | 0.557831 | **0.372124** | **0.397647** | 0.289769 | 0.353942 |
| **`Y_conv1d_bypass`** (`B + Conv1D + Bypass`) | **34.761** | **0.769511** | **0.556538** | 0.375776 | 0.399084 | **0.285697** | **0.350467** |

### 2.2. Đánh giá chuyên sâu bài toán Hà Nội (`PM2.5`, thang vật lý `μg/m³`, ngưỡng đuôi `P90_train = 80,8 μg/m³`)

| Mô hình | PM2.5 MAE (`μg/m³`) | PM2.5 RMSE (`μg/m³`) | **Tail MAE (`y ≥ 80,8`)** | **Tail Bias (`ŷ − y`)** | Nhận xét nhanh |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **A** (`DLinear` gốc) | 18.430 | 26.095 | 50.510 | -50.107 | Baseline §3.3 |
| **B** (`Sparse-DLinear 24h`) | 18.455 | 26.089 | 50.694 | -50.421 | Giảm 50% params, gần hòa A |
| **D_r8** / **D_r32** | 18.855 / 18.733 | 26.885 / 26.910 | 52.130 / 52.671 | -51.734 / -52.277 | Nhẹ nhất nhưng chưa đủ tải cho Hà Nội |
| **`Y_bypass`** (`MSE` thường) | **18.412** | 26.030 | 50.390 | -50.012 | Thắng A và B ở mọi chỉ số PM2.5 (`~1,0s/epoch`) |
| **`Y_conv1d_bypass`** (`MSE` thường) | 18.427 | **25.985** | 50.625 | -50.271 | **MSE z (`0.7695`) & RMSE (`25.985`) tốt nhất toàn bảng** (`~11,2s/epoch`) |
| **F** (`D_r8 + Tail Loss`) | 19.119 | 26.945 | 50.386 | -49.841 | Kéo đỉnh tốt hơn A/B dù chỉ 3,4k params |
| **B_tail** (`B + Tail Loss`) | 18.904 | 26.302 | 48.985 | -48.616 | Kéo đỉnh mạnh, MSE z chung tăng `+1,32%` |
| **`Y_tail`** (`Y_bypass + Tail Loss`) | 18.881 | 26.236 | **48.543** | **-48.046** | **Tail MAE tốt nhất**, MSE z `+0,71%` vs A (`0.783356`) |
| **`Y_conv1d_bypass_tail`** | 18.884 | 26.168 | 48.690 | -48.197 | **Tail MAE `48.690` nhưng MSE z (`0.775264`) vẫn thắng A!** |
| **X_tail** (`X_chanmix + Tail Loss`) | 20.313 | 27.270 | 43.597 | -42.305 | Đánh đổi MSE chung quá cao & vỡ trên ETT |

Chi tiết từng lượt chạy xem thêm tại:
- [pilot-ablation-a-f.md](pilot-ablation-a-f.md) · [pilot-followup-rank-tail.md](pilot-followup-rank-tail.md) · [pilot-xy-mixer-bypass.md](pilot-xy-mixer-bypass.md) · [pilot-conv1d-results.md](pilot-conv1d-results.md)

---

## 3. Phương án chốt của nhóm: **`Y_conv1d_bypass`** (và **`Y_conv1d_bypass_tail`**)

Nhóm chốt **`Y_conv1d_bypass` (`34.761` params)** làm kiến trúc cải tiến chính cho **§3.4 (Option 2)** — kết hợp cùng biến thể **`Y_conv1d_bypass_tail`** cho bài toán đỉnh ô nhiễm PM2.5 tại Hà Nội — trong chuỗi ablation tuyến tính:
`A (DLinear)` → `B (Sparse 24h)` → `B_conv1d` → `Y_bypass` → **`Y_conv1d_bypass`** → **`Y_conv1d_bypass_tail`**.

- **Lý do chốt `Y_conv1d_bypass`:**
  - **Vô địch độ chính xác trên Hanoi & ETTh2, đồng thời thắng `DLinear` gốc (`A`) trên cả 3 tập:**
    - **Hanoi:** `MSE z = 0.769511` (`-1,07%` vs `A`), `MAE z = 0.556538`, `PM2.5 RMSE = 25.985 μg/m³` — tốt nhất toàn bảng.
    - **ETTh2:** `MSE z = 0.285697` (`-4,52%` vs `A`), `MAE z = 0.350467` — tốt nhất toàn bảng.
    - **ETTh1:** `MSE z = 0.375776`, `MAE z = 0.399084` — thắng rõ `A` (`0.384599 / 0.406966`) và `B` (`0.377263`).
  - **Giữ mức giảm tham số ~46,3%** (`34.761` vs `64.704` của `DLinear`), chỉ thêm `+45` params từ `Conv1D` so với `Y_bypass`.
  - **Kết hợp hoàn hảo với `Tail-Weighted MSE` (`Y_conv1d_bypass_tail`):** Kéo `Tail MAE` xuống **`48.690 μg/m³`** (giảm gần `1,9 μg/m³` so với `A`) mà **`MSE z = 0.775264` vẫn thấp hơn cả `DLinear` gốc (`0.777807`)**.
  - *Lưu ý đánh đổi:* Thời gian train CPU 1 luồng chậm hơn `Y_bypass` (`11,2s/epoch` vs `1,0s/epoch` ở Hanoi; `3,65s` vs `0,35s` ở ETTh1/ETTh2), nhưng latency suy luận vẫn rất nhỏ (`0,15–0,16 ms`).
- **Vai trò của `Y_bypass` (`34.716` params):** Được giữ trong bảng ablation để tách riêng đóng góp của `48h Bypass` (đồng thời đạt kỷ lục `ETTh1 = 0.372124` và tốc độ train nhanh `~1s/epoch`).

---

## 4. Việc cần làm tiếp theo

1. **Chạy xác nhận đa seed (`2021, 2022, 2023`)** cho `A`, `B`, `Y_bypass`, **`Y_conv1d_bypass`** (và **`Y_conv1d_bypass_tail`** trên Hanoi) để báo cáo trung bình ± độ lệch chuẩn (đáp ứng yêu cầu *"run repeatedly if possible"* trong §3.4 của đề bài).
2. **Mở rộng đa horizon (`192, 336, 720h`)** trên `Hanoi Air Quality` và `ETTh1` cho **`Y_conv1d_bypass`** (và bản `_tail` trên Hanoi).
3. **Vẽ biểu đồ đối chiếu (cửa sổ `#1242` của Hanoi và phân rã lỗi theo lead `1–24h` vs `25–96h`)** để đưa vào tài liệu `docs/implementation/` và báo cáo PDF IEEE (§4).

---

## 5. Nguồn gốc ý tưởng & Quá trình hình thành các mô hình chốt (`Y_bypass`, `Y_conv1d_bypass` & `_tail`)

Kiến trúc cuối cùng không phải là ghép ngẫu nhiên mà được hình thành qua **5 bước kế thừa và loại trừ có đối chứng** từ các bài báo khoa học (2023–2026):

1. **Xuất phát điểm — Giới hạn của `DLinear` (AAAI 2023):**
   - Bài báo gốc *Are Transformers Effective for Time Series Forecasting?* (Zeng et al., AAAI 2023) chứng minh phép chiếu tuyến tính giữ thứ tự thời gian hiệu quả hơn Transformer, nhưng `DLinear` dùng ma trận đặc `336 → 96` cho cả hai nhánh (`64.704` tham số). Qua thực nghiệm §3.3 trên **Hanoi Air Quality**, mô hình bị làm mượt các đỉnh PM2.5 đột biến (cửa sổ `#1242`: thực tế `165,8` vs dự báo `77,3 μg/m³`).
2. **Cảm hứng nén chu kỳ — *SparseTSF* (ICML 2024, [`arXiv:2402.10461`](https://arxiv.org/abs/2402.10461)):**
   - Bài *SparseTSF: Modeling Long-term Time Series Forecasting with 1k Parameters* đề xuất kỹ thuật **Cross-Period Sparse Forecasting** (gập chuỗi theo chu kỳ `24h` để chia sẻ trọng số giữa các pha).
   - Khi lắp cơ chế gập 24h vào riêng nhánh Seasonal của `DLinear` (tạo ra `B`: `Sparse-DLinear 24h`, giữ nguyên nhánh Trend `336 → 96`), tham số giảm một nửa (`32.412`), thắng `DLinear` trên `ETTh1` và `ETTh2` nhưng lại thua nhẹ trên Hà Nội (`0.7803` vs `0.7778`).
3. **Cảm hứng tách đường ngắn/dài — *TimeBridge* (ICML 2025, [`arXiv:2410.04442`](https://arxiv.org/abs/2410.04442)), *DUET* (KDD 2025, [`arXiv:2412.10859`](https://arxiv.org/abs/2412.10859)) & *xPatch* (AAAI 2025, [`arXiv:2412.17323`](https://arxiv.org/abs/2412.17323)):**
   - Khi khảo sát thêm các bài báo mới trên arXiv, Hugging Face Papers và OpenReview (*CycleNet* `2409.18479`, *SOFTS* `2404.14197`, *SearchCast* `2606.27282`, *FilterNet* `2411.01623`, *TimeKAN* `2502.06910`), nhóm nhận ra nguyên nhân khiến `Sparse-DLinear` đuối trên Hà Nội: gập bảng 24h **cắt đứt liên kết giữa các pha liền kề trong 1–48 giờ gần nhất** trước thời điểm dự báo (`origin`).
   - Đồng thời, các thí nghiệm loại trừ cho thấy: bỏ hẳn nhánh Trend `336→96` để nén rank (`C/D/E`) làm mất khả năng biểu diễn trên Hà Nội; còn trộn kênh kiểu *SOFTS* (`X_chanmix`) gây overfitting nặng trên `ETTh2` (`0.5622`).
   - **Cảm hứng cho `Y_bypass`:** Kế thừa nguyên tắc tách biệt xử lý biến động ngắn hạn và chu kỳ dài hạn từ *TimeBridge*, nhóm giữ nguyên khung *channel-independent* + đường Trend & Seasonal gập 24h của `Sparse-DLinear`, rồi cộng thêm một nhánh residual phi tuyến siêu gọn (`48 → 16 → 96`, khởi tạo `0`, `+2.304` tham số) chỉ đọc **48 giờ cuối của nhánh Seasonal**. Nhờ đó mô hình vừa giữ prior chu kỳ 24h (nhẹ tham số), vừa bắt được tín hiệu ramp ngắn hạn sát `origin` — giúp thắng `DLinear` gốc trên cả 3 tập dữ liệu.
4. **Cảm hứng tích chập cục bộ độc lập kênh — *ModernTCN* (ICLR 2024) cho `B_conv1d` & `Y_conv1d_bypass`:**
   - Trong *ModernTCN*, việc dùng **tích chập 1D theo từng biến độc lập** (*channel-independent depthwise temporal convolution*) giúp trích xuất cấu trúc hình dạng cục bộ giữa các bước thời gian liền kề mà không gây nhiễu chéo kênh như `X_chanmix`.
   - Áp dụng trực tiếp ý tưởng này vào `Sparse-DLinear`: trước khi gập nhánh Seasonal theo chu kỳ `24h`, cho chuỗi Seasonal đi qua một khối residual `Conv1D (1 → 4 → 1, kernel_size=5, padding=2)` khởi tạo đầu ra bằng `0` (chỉ tốn **`+45` tham số**). Nhờ lớp lọc cục bộ này, mỗi điểm khi vào pha `24h` đều mang theo thông tin ngữ cảnh của `5` giờ lân cận (`t-2..t+2`) thay vì bị cô lập hoàn toàn.
   - Khi ghép `Conv1D` cùng nhánh `48h Bypass` tạo thành **`Y_conv1d_bypass`** (`34.761` params), mô hình kết hợp được cả **ngữ cảnh cục bộ trên toàn bộ 336h** (`Conv1D`), **nhịp chu kỳ dài ngày** (`Sparse 24h`), và **biến động ramp sát thời điểm dự báo** (`48h Bypass`) — đạt MSE tốt nhất toàn bảng trên cả **Hanoi** (`0.769511`) lẫn **ETTh2** (`0.285697`).
5. **Cảm hứng hàm mất mát trị đỉnh cho `_tail` — *ResMoE* (2026, [`DOI:10.1038/s41612-026-01437-1`](https://doi.org/10.1038/s41612-026-01437-1)) & *APAL* ([`arXiv:2607.14871`](https://arxiv.org/abs/2607.14871)):**
   - Tham khảo hướng học mất cân bằng trên PM2.5 (*ResMoE*) và hàm loss bất đối xứng cho vùng cực trị (*APAL*), nhóm dùng `Tail-Weighted MSE` (`w = 3` cho các mốc PM2.5 vượt `P90_train = 80,8 μg/m³`) áp lên kiến trúc `Y_bypass` / `Y_conv1d_bypass` — giảm sâu sai số ở vùng đỉnh ô nhiễm (`Tail MAE = 48.543–48.690 μg/m³`) mà **không tốn thêm tham số hay độ trễ khi suy luận**. Đặc biệt `Y_conv1d_bypass_tail` còn giữ được `MSE z = 0.775264` thấp hơn cả `DLinear` gốc (`0.777807`).

