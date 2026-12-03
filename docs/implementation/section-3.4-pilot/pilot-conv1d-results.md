# §3.4 · Kết quả thử nghiệm B + Conv1D & B + Conv1D + Bypass

Conv1D là bộ lọc thời gian channel-independent (`1 -> 4 -> 1`, `kernel_size=5`, khởi tạo residual `0`, `+45` params) đặt trên nhánh Seasonal trước bước gập 24h.

| Dữ liệu | Mô hình | Tham số | Epoch | MSE z | MAE z | s/epoch | ms/forward |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hanoi | B_conv1d | 32,457 | 7/10 | 0.776166 | 0.559728 | 10.747 | 0.1541 |
| Hanoi | Y_conv1d_bypass | 34,761 | 7/10 | 0.769511 | 0.556538 | 11.218 | 0.1641 |
| Hanoi | B_conv1d_tail | 32,457 | 7/10 | 0.782367 | 0.570849 | 11.063 | 0.1383 |
| Hanoi | Y_conv1d_bypass_tail | 34,761 | 7/10 | 0.775264 | 0.567872 | 10.874 | 0.1524 |
| ETTh1 | B_conv1d | 32,457 | 3/6 | 0.379577 | 0.401694 | 3.616 | 0.1364 |
| ETTh1 | Y_conv1d_bypass | 34,761 | 3/6 | 0.375776 | 0.399084 | 3.653 | 0.1525 |
| ETTh2 | B_conv1d | 32,457 | 3/6 | 0.289247 | 0.355302 | 3.646 | 0.1292 |
| ETTh2 | Y_conv1d_bypass | 34,761 | 3/6 | 0.285697 | 0.350467 | 3.703 | 0.1532 |

## Hà Nội · PM2.5 (`P90_train = 80.8 μg/m³`)

| Mô hình | MAE (μg/m³) | RMSE (μg/m³) | Tail MAE (μg/m³) | Tail Bias (μg/m³) |
| --- | ---: | ---: | ---: | ---: |
| B_conv1d | 18.517 | 26.079 | 50.795 | -50.540 |
| Y_conv1d_bypass | 18.427 | 25.985 | 50.625 | -50.271 |
| B_conv1d_tail | 18.955 | 26.274 | 49.002 | -48.639 |
| Y_conv1d_bypass_tail | 18.884 | 26.168 | 48.690 | -48.197 |
