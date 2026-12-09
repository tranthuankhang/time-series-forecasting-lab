# §3.4 · Độ ổn định qua ba seed

Với 336 giờ lịch sử và 96 giờ dự báo, **SparseConvBypass giảm cả MSE lẫn MAE ở cả ba seed trên ETTh2 và Hà Nội**. Trên ETTh1, mô hình chỉ giảm lỗi ở một seed. Trung bình MSE trên ETTh1 tăng 0,44%, trong khi ETTh2 giảm 2,98% và Hà Nội giảm 0,92% so với trung bình DLinear tương ứng.

## Kết quả trên test

Mỗi ô ghi trung bình ± độ lệch chuẩn mẫu qua ba seed (mẫu số n − 1). Δ là sai số SparseConvBypass trừ DLinear **trên cùng seed**, tính trước khi tổng hợp. Cột cuối đếm số seed có Δ âm. Các chỉ số dùng thang chuẩn hóa trên cả bảy biến.

| Bộ | Chỉ số | DLinear | SparseConvBypass | Δ theo cặp | Số seed giảm lỗi |
|---|---|---:|---:|---:|---:|
| ETTh1 | MSE | 0.374020 ± 0.003668 | 0.375670 ± 0.002302 | 0.001651 ± 0.003006 | 1/3 |
| ETTh1 | MAE | 0.396764 ± 0.004920 | 0.397763 ± 0.002926 | 0.000999 ± 0.002498 | 1/3 |
| ETTh2 | MSE | 0.294615 ± 0.003033 | 0.285840 ± 0.001534 | -0.008776 ± 0.002152 | 3/3 |
| ETTh2 | MAE | 0.359642 ± 0.002483 | 0.350348 ± 0.002126 | -0.009294 ± 0.001337 | 3/3 |
| Hanoi | MSE | 0.779369 ± 0.002312 | 0.772171 ± 0.002421 | -0.007198 ± 0.001131 | 3/3 |
| Hanoi | MAE | 0.559824 ± 0.001324 | 0.557193 ± 0.001527 | -0.002631 ± 0.000544 | 3/3 |

## Từng lượt chạy

Cột epoch ghi checkpoint có MSE validation thấp nhất theo thứ tự DLinear / SparseConvBypass. Mỗi hàng dùng chung split, cùng seed cho khởi tạo và cùng thứ tự xáo trộn cửa sổ giữa hai mô hình.

| Bộ | Seed | Epoch | MSE DLinear | MSE cải tiến | MAE DLinear | MAE cải tiến |
|---|---:|---:|---:|---:|---:|---:|
| ETTh1 | 2021 | 8 / 4 | 0.370864 | 0.375981 | 0.392390 | 0.396204 |
| ETTh1 | 2022 | 6 / 6 | 0.373150 | 0.373229 | 0.395812 | 0.395947 |
| ETTh1 | 2023 | 4 / 4 | 0.378045 | 0.377801 | 0.402090 | 0.401138 |
| ETTh2 | 2021 | 6 / 5 | 0.298114 | 0.287109 | 0.362509 | 0.352393 |
| ETTh2 | 2022 | 5 / 4 | 0.292744 | 0.284135 | 0.358166 | 0.348150 |
| ETTh2 | 2023 | 8 / 8 | 0.292988 | 0.286276 | 0.358251 | 0.350500 |
| Hanoi | 2021 | 8 / 7 | 0.777812 | 0.769675 | 0.558987 | 0.556804 |
| Hanoi | 2022 | 10 / 6 | 0.778270 | 0.772327 | 0.559135 | 0.555899 |
| Hanoi | 2023 | 6 / 6 | 0.782026 | 0.774510 | 0.561350 | 0.558877 |

## Thiết kế và giới hạn

Nhóm chọn ETTh1 và ETTh2 vì hai bộ cho kết quả trái chiều trong [benchmark chín bộ](benchmark-34.md). Hà Nội kiểm tra khả năng dự báo trên dữ liệu ngoài bài báo. Cả 18 lượt đều huấn luyện mới trên cùng máy, kể cả seed 2021. Không cộng thêm hàng 2021 của benchmark hoặc [ablation](unified-ablation-hanoi-34.md) vào mẫu. Hà Nội ở đây chỉ đánh giá H=96 và lỗi tổng hợp bảy biến.

- ETTh1 và ETTh2 chia 12/4/4 tháng, mỗi tháng 30 ngày. Hà Nội chia 24.544 / 3.508 / 7.012 mốc. Chuẩn hóa từng biến bằng tập train. Tất cả cửa sổ có stride 1, test có 2.785 cửa sổ trên mỗi bộ ETT và 6.917 trên Hà Nội.
- [Pipeline huấn luyện](../../scripts/train_forecasting.py) dùng Adam, MSE, batch 32, giữ batch cuối, LR 0,005 giảm một nửa mỗi epoch, tối đa 10 epoch và patience 3. Nạp lại checkpoint tốt nhất theo validation rồi chấm toàn bộ test. Hai mô hình lần lượt có 64.704 và 34.761 tham số.
- CPU AMD Ryzen 7 5800X trên Ubuntu/WSL2, ba tiến trình theo seed, hai luồng PyTorch mỗi tiến trình. Python 3.10.22, PyTorch 2.14.1+cpu, NumPy 1.26.4, pandas 2.2.3, scikit-learn 1.5.2.

Trên ETTh1, độ lệch chuẩn của ΔMSE lớn hơn độ chênh trung bình, và dấu chênh lệch thay đổi theo seed. Trên ETTh2 và Hà Nội, hướng thay đổi nhất quán hơn. Ba seed chỉ mô tả biến thiên do khởi tạo và thứ tự batch trên một lần chia thời gian. ETTh1 và ETTh2 từng được dùng khi chọn kiến trúc. Chưa thể kết luận về ý nghĩa thống kê hoặc độ ổn định trên bảy bộ còn lại của benchmark chín bộ và các horizon khác.

## Chạy lại

Từ gốc repo, chuẩn bị [môi trường và dữ liệu](../../README.md), rồi chạy [script nhiều seed](../../scripts/run_multi_seed.py).

```bash
conda activate Hanoi_DLinear
python scripts/run_multi_seed.py
```

Checkpoint nằm trong `outputs/multi-seed-34/seed-<seed>/<dataset>/`. [JSON đầy đủ](evidence/multi-seed-34.json) lưu SHA-256 của CSV, cấu hình, lịch sử validation, kết quả test và thống kê theo cặp. Lệnh chạy lại thay checkpoint và JSON của riêng thí nghiệm này. Đối chiếu bảng với JSON mới trước khi cập nhật báo cáo.
