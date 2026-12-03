# §3.4 · Kết quả pilot A–F

Chạy trên CPU Apple M3 Pro với 1 luồng PyTorch, seed 2021, cửa sổ 336 giờ, horizon 96 giờ và 7 kênh chuẩn hóa theo scaler fit trên train. Dùng batch 32, Adam, LR ở epoch thứ `e` bằng `0.005 × 0.5^(e−1)`, tối đa 10 epoch và patience 3. Chọn checkpoint bằng validation MSE thường. Bỏ batch lẻ khi train như loader gốc. Giữ batch cuối ở validation và test, cộng lỗi theo từng phần tử.

A = DLinear gốc, B = Sparse-DLinear 24h, C = low-rank neo giá trị cuối, D = C + chu kỳ 24h có gate, E = EMA + low-rank, F = D + Tail-Weighted MSE. C–F dùng rank 8. Thời gian epoch chỉ gồm vòng huấn luyện. Latency là median của 500 forward batch 1 sau 50 lần warm-up.

## Test trên 7 kênh

| Dữ liệu | Mô hình | Tham số | Epoch tốt nhất / đã chạy | MSE z | MAE z | s/epoch (TB) | ms/forward (median) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hanoi | A | 64,704 | 8 / 10 | 0.777807 | 0.558978 | 0.991 | 0.0657 |
| Hanoi | B | 32,412 | 7 / 10 | 0.780348 | 0.561085 | 1.039 | 0.0671 |
| Hanoi | C | 3,456 | 5 / 8 | 0.816905 | 0.575756 | 0.173 | 0.0134 |
| Hanoi | D | 3,459 | 5 / 8 | 0.813528 | 0.572739 | 0.588 | 0.0570 |
| Hanoi | E | 3,456 | 6 / 9 | 0.828902 | 0.584294 | 0.275 | 0.0243 |
| Hanoi | F | 3,459 | 5 / 8 | 0.819491 | 0.580758 | 0.630 | 0.0577 |
| ETTh1 | A | 64,704 | 3 / 6 | 0.384599 | 0.406966 | 0.306 | 0.0698 |
| ETTh1 | B | 32,412 | 3 / 6 | 0.377263 | 0.399901 | 0.364 | 0.0727 |
| ETTh1 | C | 3,456 | 8 / 10 | 0.408952 | 0.428348 | 0.062 | 0.0137 |
| ETTh1 | D | 3,459 | 9 / 10 | 0.398609 | 0.416834 | 0.210 | 0.0565 |
| ETTh1 | E | 3,456 | 3 / 6 | 0.409821 | 0.429534 | 0.094 | 0.0245 |
| ETTh2 | A | 64,704 | 6 / 9 | 0.299218 | 0.363817 | 0.316 | 0.0700 |
| ETTh2 | B | 32,412 | 3 / 6 | 0.289728 | 0.355388 | 0.335 | 0.0721 |
| ETTh2 | C | 3,456 | 3 / 6 | 0.291337 | 0.349405 | 0.058 | 0.0135 |
| ETTh2 | D | 3,459 | 3 / 6 | 0.286440 | 0.342483 | 0.204 | 0.0560 |
| ETTh2 | E | 3,456 | 2 / 5 | 0.290080 | 0.348155 | 0.094 | 0.0243 |

## Hà Nội · PM2.5

Ngưỡng P90 từ PM2.5 thô của tập train là **80.8 μg/m³**. Tail MAE và Tail Bias tính trên các cặp cửa sổ–lead có nhãn thực đạt ngưỡng. Bias âm tương ứng với dự báo thấp hơn quan sát.

| Mô hình | MAE (μg/m³) | RMSE (μg/m³) | Tail MAE (μg/m³) | Tail Bias (μg/m³) |
| --- | ---: | ---: | ---: | ---: |
| A | 18.430 | 26.095 | 50.510 | -50.107 |
| B | 18.455 | 26.089 | 50.694 | -50.421 |
| C | 18.907 | 26.926 | 52.342 | -51.951 |
| D | 18.855 | 26.885 | 52.130 | -51.734 |
| E | 19.078 | 27.082 | 52.765 | -52.413 |
| F | 19.119 | 26.945 | 50.386 | -49.841 |

## So sánh chính

- ETTh2: B−A = -0.009491 MSE z (-3.17%), D−B = -0.003287 và D−A = -0.012778. Mốc +7,97% đến từ lượt Sparse trước đó. Các chênh lệch ở đây là số đo của seed 2021.
- Hà Nội, F−D: Tail MAE -1.744 μg/m³, Tail Bias +1.894 μg/m³, MAE PM2.5 +0.263 μg/m³ và MSE z toàn bộ kênh +0.005964.

[JSON chi tiết](evidence/pilot_results.json)
