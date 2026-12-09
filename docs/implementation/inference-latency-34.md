# §3.4 · Thời gian suy luận trên CPU

**SparseConvBypass có ít tham số hơn trên cả chín bộ, nhưng mất nhiều thời gian hơn cho mỗi lượt forward ở cả hai kích thước batch.** Trên ETTh2, số tham số giảm 46,3%. Với một cửa sổ, thời gian trung vị tăng từ 0,1317 lên 0,3138 ms, tương ứng 2,38 lần trên CPU Ryzen 7 5800X.

## Trung vị thời gian theo batch

Đơn vị là **ms cho cả batch**. A là DLinear, B là SparseConvBypass. Tỷ số B/A tính từ hai trung vị trước khi làm tròn. Giá trị lớn hơn 1 nghĩa là B chậm hơn. Cột tham số ghi A / B.

| Bộ | Tham số A / B | A, batch 1 | B, batch 1 | B/A | A, batch 32 | B, batch 32 | B/A |
|---|---:|---:|---:|---:|---:|---:|---:|
| ETTh1 | 64704 / 34761 | 0.1400 | 0.3305 | 2.36× | 1.6079 | 2.6776 | 1.67× |
| ETTh2 | 64704 / 34761 | 0.1317 | 0.3138 | 2.38× | 1.5981 | 2.4671 | 1.54× |
| ETTm1 | 64704 / 37010 | 0.1312 | 0.3198 | 2.44× | 1.5613 | 2.3824 | 1.53× |
| ETTm2 | 64704 / 37010 | 0.1677 | 0.4117 | 2.46× | 1.5781 | 2.4795 | 1.57× |
| Electricity | 64704 / 34761 | 0.7081 | 1.9609 | 2.77× | 41.7089 | 346.1953 | 8.30× |
| Traffic | 64704 / 34761 | 1.6731 | 5.7553 | 3.44× | 224.0182 | 1107.6161 | 4.94× |
| Weather | 64704 / 38545 | 0.1488 | 0.3931 | 2.64× | 2.2656 | 5.0415 | 2.23× |
| Exchange | 64704 / 34761 | 0.1165 | 0.2956 | 2.54× | 1.2671 | 2.1181 | 1.67× |
| ILI | 5040 / 3723 | 0.0882 | 0.2608 | 2.96× | 0.4844 | 0.9048 | 1.87× |

## Phương pháp đo

- Dùng 18 checkpoint seed 2021 của [benchmark](benchmark-34.md), chọn theo MSE validation. Kiểm tra metadata, cấu hình dữ liệu và epoch với JSON benchmark. Lưu SHA-256 từng checkpoint và CSV trong [JSON phép đo](evidence/inference-latency-34.json).
- CPU AMD Ryzen 7 5800X, Ubuntu/WSL2, Python 3.10.22, PyTorch 2.14.1+cpu, MKL-DNN bật. Đặt cả số luồng nội bộ và liên toán tử của PyTorch bằng 1. Chạy sau khi huấn luyện ba seed kết thúc.
- Mỗi cặp nhận cùng một tensor FP32 liên tục gồm 1 hoặc 32 cửa sổ test đầu tiên đã chuẩn hóa, lặp lại tensor này cho mọi lượt. Dùng 336 → 96 bước, riêng ILI dùng 104 → 24. Đo trực tiếp cả batch kể cả trên Traffic và Electricity.
- Đặt `eval()` và `torch.inference_mode()`. Kiểm tra shape và giá trị hữu hạn bằng một lượt riêng. Sau đó làm nóng 10 lượt và đo 50 lượt cho mỗi mô hình, bộ dữ liệu và kích thước batch. Đảo thứ tự A/B sau mỗi cặp. Tổng cộng 1.800 mẫu thời gian được lưu bằng nano giây.
- Dùng `perf_counter_ns()` bao quanh lời gọi `model(x)`. Việc đọc CSV, chuẩn hóa, nạp trọng số, tạo batch và tính metric nằm ngoài khoảng đo. Trung vị tính riêng cho từng mô hình rồi đổi sang ms.

## Diễn giải và giới hạn

Ở batch 1, tỷ số thời gian nằm trong khoảng 2,36–3,44 lần. Ở batch 32, tỷ số dao động từ 1,53 đến 8,30 lần. Electricity có tỷ số lớn nhất ở batch 32, trong khi Traffic mất nhiều thời gian tuyệt đối nhất. Ba mươi hai cửa sổ Traffic gồm 862 kênh mỗi cửa sổ.

Phép chiếu theo pha giảm số trọng số cần lưu. Các bước tích chập, đổi cách sắp xếp tensor và bypass vẫn cần tính toán trên từng chuỗi. Đây là các nguyên nhân có thể làm tăng thời gian, chưa có phép đo tách riêng từng toán tử. Phép đo chỉ phản ánh forward trên một máy với dữ liệu đã sẵn trong bộ nhớ. Chưa đo RAM đỉnh, độ trễ toàn hệ thống hoặc hiệu năng GPU. Số pilot M3 Pro trong nội dung slide thuộc máy khác, không gộp vào bảng này.

## Chạy lại

Chuẩn bị [môi trường, chín CSV và checkpoint benchmark](../../README.md) rồi chạy [script đo](../../scripts/benchmark_inference_latency.py) từ gốc repo khi máy rảnh.

```bash
conda activate Hanoi_DLinear
python scripts/benchmark_inference_latency.py
```

Lệnh chỉ đọc các checkpoint benchmark. Mỗi lần chạy thành công sẽ thay JSON phép đo. Tải hệ thống và phần cứng có thể làm thay đổi trung vị. Khi dùng lượt đo mới, cập nhật cả bảng, môi trường và phần nhận xét đi kèm.
