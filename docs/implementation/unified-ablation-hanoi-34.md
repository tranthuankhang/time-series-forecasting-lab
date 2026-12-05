# §3.4 · Ablation và dự báo chất lượng không khí Hà Nội

Adam, seed 2021, batch 32, tối đa 10 epoch, patience 3, LR ban đầu 0.005 và giảm một nửa mỗi epoch. Giữ batch cuối và dùng CPU 1 luồng PyTorch khi train mới và đánh giá. Chọn checkpoint theo MSE validation thấp nhất. Checkpoint benchmark được chấm lại và đối chiếu với bằng chứng gốc khi có sẵn.

ETTh1/ETTh2 dùng cách chia 12/4/4 tháng của benchmark. Hà Nội chia theo thời gian 70/10/20 (24.544 / 3.508 / 7.012 mốc). Scaler được fit trên train. MSE và MAE z-score tính trên toàn bộ cửa sổ test và cả 7 biến.

## A · Ablation 336 → 96 giờ

| Bộ dữ liệu | Mô hình | Tham số | MSE z | MAE z | Nguồn |
|---|---|---:|---:|---:|---|
| ETTh1 | DLinear | 64704 | 0.370864 | 0.392390 | Train mới |
| ETTh1 | Sparse24h | 32412 | 0.375363 | 0.396443 | Train mới |
| ETTh1 | SparseConv1D | 32457 | 0.378968 | 0.398153 | Train mới |
| ETTh1 | SparseBypass | 34716 | 0.370875 | 0.394966 | Train mới |
| ETTh1 | SparseConvBypass | 34761 | 0.375983 | 0.396204 | Train mới |
| ETTh2 | DLinear | 64704 | 0.298114 | 0.362509 | Train mới |
| ETTh2 | Sparse24h | 32412 | 0.300131 | 0.364793 | Train mới |
| ETTh2 | SparseConv1D | 32457 | 0.294758 | 0.362710 | Train mới |
| ETTh2 | SparseBypass | 34716 | 0.297600 | 0.359506 | Train mới |
| ETTh2 | SparseConvBypass | 34761 | 0.287100 | 0.352386 | Train mới |
| Hanoi | DLinear | 64704 | 0.777812 | 0.558987 | Train mới |
| Hanoi | Sparse24h | 32412 | 0.780514 | 0.561147 | Train mới |
| Hanoi | SparseConv1D | 32457 | 0.776308 | 0.559866 | Train mới |
| Hanoi | SparseBypass | 34716 | 0.774612 | 0.557885 | Train mới |
| Hanoi | SparseConvBypass | 34761 | 0.769666 | 0.556792 | Train mới |

## B · Hà Nội từ 4 đến 30 ngày

Lookback 336 giờ, chu kỳ 24 giờ, bypass 48 giờ cho SparseConvBypass. Hai kết quả 96 giờ dùng lại lượt chạy phần A. MAE PM2.5 tính trên thang gốc (µg/m³).

| Horizon (giờ / ngày) | Cửa sổ test | Mô hình | MSE z | MAE z | MAE PM2.5 (µg/m³) |
|---|---:|---|---:|---:|---:|
| 96 / 4 | 6917 | DLinear | 0.777812 | 0.558987 | 18.4307 |
| 96 / 4 | 6917 | SparseConvBypass | 0.769666 | 0.556792 | 18.4377 |
| 192 / 8 | 6821 | DLinear | 0.837724 | 0.586721 | 19.5334 |
| 192 / 8 | 6821 | SparseConvBypass | 0.829765 | 0.583198 | 19.5984 |
| 336 / 14 | 6677 | DLinear | 0.861611 | 0.598025 | 19.9558 |
| 336 / 14 | 6677 | SparseConvBypass | 0.867803 | 0.605548 | 20.3247 |
| 720 / 30 | 6293 | DLinear | 0.896453 | 0.614219 | 20.4640 |
| 720 / 30 | 6293 | SparseConvBypass | 0.889467 | 0.611649 | 20.5072 |

[JSON kết quả đầy đủ](evidence/unified-ablation-hanoi-34.json)
