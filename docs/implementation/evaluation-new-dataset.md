# Đánh giá DLinear trên dữ liệu mới · §3.3.3–3.3.4

Nhóm đánh giá DLinear trên dữ liệu chất lượng không khí Hà Nội với bốn khoảng dự báo từ 4 đến 30 ngày. [Task Nguyên](../implementation_tasks/Nguyen-task.md)

## Nguồn, biến dự báo và tần suất

Hanoi Air Quality gồm 35.064 mốc giờ liên tiếp (`freq='h'`) tại tọa độ Hà Nội (21.0285, 105.8542), từ 2022-12-01 00:00 đến 2026-11-30 23:00 theo giờ `Asia/Ho_Chi_Minh`. Dữ liệu là nồng độ ước tính từ mô hình CAMS. DLinear nhận và dự báo cả bảy biến `pm10`, `carbon_monoxide`, `nitrogen_dioxide`, `sulphur_dioxide`, `ozone`, `dust` và `pm2_5`. Nhóm chọn `pm2_5` để phân tích lỗi riêng. [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api)

Bộ Hanoi Air Quality nằm ngoài chín bộ dữ liệu ở Bảng 1. Chuỗi có dao động theo ngày và mùa, cùng các đợt nồng độ tăng cao, phù hợp để kiểm tra dự báo nhiều ngày và khảo sát lỗi ở các đỉnh ô nhiễm. Mỗi cửa sổ dùng 336 giờ lịch sử (14 ngày) để dự báo 96, 192, 336 hoặc 720 giờ (tương ứng 4, 8, 14 và 30 ngày). [Bài báo, Bảng 1](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4)

## Chuẩn bị dữ liệu, chia tập và điều chỉnh cấu hình

Từ thư mục gốc của repo lab, tạo môi trường cho thí nghiệm Hà Nội theo README, rồi chuẩn bị CSV. README có lệnh cài cho macOS và Ubuntu/WSL. [Chạy lại thí nghiệm Hà Nội](../../README.md#chạy-lại-thí-nghiệm-hà-nội)

```bash
conda activate Hanoi_DLinear
python scripts/prepare_hanoi_air_quality.py
```

Script bỏ phần siêu dữ liệu của CSV nguồn, sắp xếp theo thời gian, xử lý mốc trùng và nội suy giá trị thiếu nếu có. Lượt tải dùng cho thí nghiệm có 0 mốc trùng và 0 giá trị thiếu. File `LTSF-Linear/dataset/hanoi_air_quality.csv` có `date` ở cột đầu và `pm2_5` ở cột cuối. SHA-256 của file là `4c325f6c41aceb1590f0d10685225ff8f0a5256f9a04c611e085303a6b404f8a`. [Script chuẩn bị dữ liệu](../../scripts/prepare_hanoi_air_quality.py)

`Dataset_Custom` chia theo thời gian với tỷ lệ 70/10/20. Số mốc dưới đây là số quan sát trong từng tập trước khi tạo các cửa sổ chồng lấn.

| Tập | Số mốc | Mốc đầu | Mốc cuối |
| --- | ---: | --- | --- |
| Train | 24.544 | 2022-12-01 00:00 | 2025-09-18 15:00 |
| Validation | 3.508 | 2025-09-18 16:00 | 2026-02-11 19:00 |
| Test | 7.012 | 2026-02-11 20:00 | 2026-11-30 23:00 |

`StandardScaler` tính trung bình và độ lệch chuẩn riêng cho mỗi biến chỉ từ 24.544 mốc train, rồi dùng các tham số đó để biến đổi cả ba tập. Cửa sổ test đầu tiên lấy 336 giờ lịch sử ngay trước ranh giới test. Mọi mốc đích của các cửa sổ test đều nằm trong tập test. Với khoảng dự báo `H` giờ, số cửa sổ test là `7.012 − H + 1`.

Nhóm dùng DLinear, loader `custom`, `features=M`, 7 kênh, batch size 32 và learning rate 0,005. `run_longExp.py` đặt seed 2021. Huấn luyện tối đa 10 epoch, dừng sớm với patience 3 và dùng checkpoint có loss validation thấp nhất để kiểm thử. Cả bốn lượt chạy dùng CPU trên macOS arm64 với Python 3.10.22, PyTorch 2.14.1 và NumPy 1.26.4. Trên macOS, giữ `--num_workers 0` để DataLoader đọc batch ngay trong tiến trình chính.

```bash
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
python scripts/analyze_hanoi_results.py
```

Script đọc `pred.npy` của từng lượt chạy trong `LTSF-Linear/results/`, dựng lại đích từ CSV và đối chiếu MSE/MAE toàn bộ bảy biến với log ở sai số tuyệt đối tối đa `1e-5`. [Script phân tích](../../scripts/analyze_hanoi_results.py)

## Kết quả MSE/MAE trên tập test

Hai cột MSE và MAE toàn bộ lấy từ log và tính trung bình trên mọi cửa sổ, bước dự báo và biến đã chuẩn hóa. Các cột PM2.5 tính riêng kênh cuối. MSE dùng bình phương của thang z-score và MAE dùng thang z-score. Hai cột cuối diễn giải độ lớn sai số PM2.5 trên thang nồng độ gốc.

| Dự báo (giờ) | Cửa sổ test | MSE 7 biến (z²) | MAE 7 biến (z) | MSE PM2.5 (z²) | MAE PM2.5 (z) | MAE PM2.5 (μg/m³) | RMSE PM2.5 (μg/m³) | Log |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 96 | 6.917 | 0,781644 | 0,560825 | 0,936555 | 0,683441 | 18,473448 | 26,158546 | [96 giờ](evidence/new-dataset/dlinear-hanoi-336-96.log) |
| 192 | 6.821 | 0,836258 | 0,586001 | 1,022450 | 0,720804 | 19,483380 | 27,331776 | [192 giờ](evidence/new-dataset/dlinear-hanoi-336-192.log) |
| 336 | 6.677 | 0,861389 | 0,598049 | 1,061301 | 0,738353 | 19,957718 | 27,846211 | [336 giờ](evidence/new-dataset/dlinear-hanoi-336-336.log) |
| 720 | 6.293 | 0,896896 | 0,614458 | 1,116294 | 0,757534 | 20,476177 | 28,558553 | [720 giờ](evidence/new-dataset/dlinear-hanoi-336-720.log) |

MSE và MAE toàn bộ tăng qua bốn khoảng dự báo. MAE riêng PM2.5 tăng từ 18,47 μg/m³ ở 4 ngày lên 20,48 μg/m³ ở 30 ngày. Khoảng dự báo dài hơn cũng làm giảm số cửa sổ đủ dữ liệu đích, nên mỗi hàng tổng hợp trên một số cửa sổ khác nhau.

![MSE và MAE trên bảy biến chuẩn hóa theo khoảng dự báo](evidence/new-dataset/hanoi-dlinear-horizon-metrics.png)

MSE/MAE của Hanoi Air Quality và ETTh1 không thể đối chiếu trực tiếp. Nồng độ chất ô nhiễm và các đại lượng tải, nhiệt độ máy biến áp có bản chất vật lý và phân phối khác nhau. Loader `Dataset_ETT_hour` chia ETTh1 theo các đoạn 12/4/4 tháng, trong khi `Dataset_Custom` chia Hà Nội theo tỷ lệ 70/10/20. Mỗi bộ dùng trung bình và độ lệch chuẩn riêng của tập train, nên cùng một sai số z-score tương ứng với độ lệch khác nhau trên thang gốc. [Tái lập ETTh1](reproduction-etth1.md)

## Ví dụ dự báo, phân tích lỗi và bằng chứng

Trong 6.917 cửa sổ dự báo 96 giờ, nhóm chọn hai cửa sổ có MAE PM2.5 thấp nhất và cao nhất. Chỉ số cửa sổ bắt đầu từ 0. Vạch dọc đánh dấu giờ bắt đầu dự báo, sau 336 giờ lịch sử.

| Cửa sổ | Chỉ số | Bắt đầu dự báo | Kết thúc dự báo | MAE (μg/m³) | RMSE (μg/m³) |
| --- | ---: | --- | --- | ---: | ---: |
| Sai số thấp nhất | 73 | 2026-02-14 21:00:00 | 2026-02-18 20:00:00 | 6,18 | 7,80 |
| Sai số cao nhất | 1242 | 2026-04-04 14:00:00 | 2026-04-08 13:00:00 | 56,94 | 64,70 |

![Lịch sử 336 giờ, giá trị CAMS và dự báo DLinear trong hai cửa sổ 96 giờ](evidence/new-dataset/hanoi-dlinear-96-best-vs-worst-pm25.png)

Ở cửa sổ 73, PM2.5 dao động trong khoảng 23,2–71,9 μg/m³. Dự báo bám được một số nhịp tăng giảm trong ngày và mức nền của chuỗi. Các đỉnh ngắn vẫn bị đánh giá thấp, với cực đại dự báo 56,9 μg/m³.

Ở cửa sổ 1242, dự báo đánh giá thấp nồng độ trong phần lớn khoảng 96 giờ. Giá trị CAMS đạt đỉnh 165,8 μg/m³ lúc 12:00 ngày 06/04, trong khi cực đại của cả đường dự báo là 77,3 μg/m³. Khoảng chênh kéo dài qua nhiều giờ giải thích vì sao cả MAE và RMSE đều cao.

DLinear dùng trung bình trượt 25 giờ để tách thành phần xu thế và dùng hai phép chiếu tuyến tính cho xu thế và phần dư. Các dự báo trong hình bám tốt hơn khi dao động ngày tương đối ổn định, còn biên độ dự báo giảm trong đợt nồng độ cao. Bộ đầu vào thiếu biến ngoại sinh như gió và mưa, và phép chiếu tuyến tính giới hạn khả năng học phản ứng phi tuyến ở các đợt cực trị. Kết quả hai cửa sổ cho thấy kiểu sai số này. Việc xác định đóng góp riêng của thời tiết hay kiến trúc cần thêm thí nghiệm. [Bài báo, mô hình DLinear](../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=3)
