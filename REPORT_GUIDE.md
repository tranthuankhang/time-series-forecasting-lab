# Hướng dẫn viết báo cáo Lab 03

Nhóm chọn **Option 2 – Model Improvement**. Câu hỏi chính là liệu thay phép chiếu đặc ở nhánh phần dư của DLinear bằng phép chiếu theo pha, Conv1D và bypass có thể giảm số tham số mà vẫn giữ được độ chính xác dự báo hay không. Đánh giá riêng số tham số, sai số và thời gian suy luận.

## Đọc trước khi viết

1. Mở [đề Lab 03](docs/assignment-and-paper/lab-03-guidelines.pdf). Trang 2–3 quy định §3.1–3.3, trang 4–5 quy định §3.4 Option 2, trang 5–7 quy định định dạng và cách chấm. Đề là căn cứ khi tài liệu nội bộ khác nhau. Phân tích bài báo chiếm 40 điểm, triển khai và đánh giá 20 điểm, phân tích thực nghiệm và thảo luận 40 điểm. Bonus tối đa 10 điểm cần lợi ích đo được qua so sánh công bằng.
2. **Dùng đúng IEEE Conference template đính kèm trên Moodle và xuất PDF.** Nhóm cho biết đã cài template, chưa xác định đường dẫn. Kiểm tra thư mục làm báo cáo, tệp dự án và nơi cài mẫu trên máy người viết. Với LaTeX có thể dùng `kpsewhich IEEEtran.cls` để tìm lớp tài liệu rồi kiểm tra tệp chính dùng chế độ conference. Có lớp IEEEtran chưa đủ để xác nhận đúng mẫu môn học. Nếu chưa tìm thấy bản Moodle, hỏi người giữ mẫu về đường dẫn trước khi chốt dàn trang. Giữ bố cục, cỡ chữ, tiêu đề, chú thích và cách trích dẫn của mẫu. Xóa nội dung minh họa.
3. Đọc [bài báo AAAI 2023](docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf), nhất là trang 3–5, Bảng 1–2 và phần thảo luận. [README](README.md) ghi DOI, commit tác giả và môi trường chạy. Kiểm tra tên nhóm, họ tên, MSSV và thông tin tác giả với nhóm trước khi xuất bản cuối.

## Tám phần theo §4

Dùng các tiêu đề của mẫu IEEE. Các số §3.x dưới đây dùng để kiểm tra độ phủ nội dung.

| Phần | Nội dung cần thể hiện |
|---|---|
| Abstract | Nêu bài toán, cách sửa DLinear, phạm vi đánh giá và kết quả định lượng có cả lợi ích lẫn hạn chế. Gắn từng con số với đúng phạm vi thí nghiệm. |
| Introduction | §3.1 và §3.2.1. Định nghĩa dự báo đa biến nhiều bước dưới dạng hồi quy có giám sát, vì sao phù hợp với ML, lý do chọn bài, tác giả, năm, nơi công bố, DOI và căn cứ xếp hạng theo đề. Nêu hạn chế cần giải quyết, giả thuyết và đóng góp của nhóm. |
| Related Work | §3.2.2. Phân biệt IMS và DMS, các Transformer đối chứng, Closest Repeat và họ LTSF-Linear. Phân biệt ý tưởng kế thừa SparseTSF, ModernTCN với cách nhóm kết hợp các nhánh. |
| Proposed Model/Method | §3.2.3, §3.3.1–2 và §3.4.1–3. Nêu đầu vào, đầu ra, phương trình, loss và nguyên lý ba biến thể Linear. Giải thích luồng code từ cửa sổ đến dự báo. Đặt DLinear cạnh mô hình mới, mô tả từng nhánh, phép gập, căn pha, cách cộng đầu ra và tính số tham số. |
| Experimental Setup | §3.2.4–5 và §3.3.3–5. Tách thiết lập bài báo, lượt tái lập và thí nghiệm của nhóm. Ghi nguồn, kích thước, tần suất, chia tập theo thời gian, scaler fit trên train, biên nhãn, L/H, siêu tham số, seed, môi trường, cách chọn checkpoint và tái chạy. Định nghĩa MSE/MAE, cách so với nhãn và lý do dùng. |
| Results and Discussion | §3.2.6, §3.3.3–4 và §3.4.4–6. Tóm tắt phát hiện, baseline, giới hạn và câu hỏi mở của bài gốc. Trình bày tái lập, dữ liệu mới, benchmark, độ biến thiên, ablation, ví dụ dự báo và chi phí suy luận. Phân tích cả trường hợp xấu, phân biệt quan sát với giả thuyết. |
| Conclusion | Trả lời câu hỏi chính, nêu điều kiện mô hình có lợi, đánh đổi, giới hạn và thí nghiệm tiếp theo. Thử chu kỳ 52 tuần trên ILI là hướng tiếp theo. |
| References | Trích dẫn IEEE theo thứ tự xuất hiện. Dùng nguồn gốc cho bài báo, công trình liên quan, code tái sử dụng và dữ liệu. Tài liệu nội bộ dùng để truy vết số liệu của nhóm. |

## Nguồn cho từng bảng và hình

Đọc Markdown để hiểu giao thức. Lấy số chưa làm tròn từ JSON hoặc log cùng hàng khi tính chênh lệch. Chỉ làm tròn ở bước trình bày. Đường dẫn dưới đây tính từ gốc repo.

| Cần viết | Tài liệu và bằng chứng |
|---|---|
| Bài báo gốc | [Phương pháp](docs/analysis/01-method-analysis.md) và [thí nghiệm](docs/analysis/02-experiment-analysis.md). Kiểm tra số công bố bằng PDF. [Review](docs/analysis/03-review.md) nhận xét một phiên bản cũ. |
| Luồng code DLinear | [Code walkthrough](docs/implementation/code-walkthrough.md) và commit tác giả trong README. Lượt smoke một epoch chỉ kiểm tra cài đặt. |
| Tái lập ETTh1 | [Báo cáo tái lập](docs/implementation/reproduction-etth1.md), [log chính thức](docs/implementation/evidence/etth1/etth1-official-train.log), [kiểm tra độc lập](docs/implementation/evidence/etth1/etth1-independent-check.log). Lấy metric test cuối sau khi nạp checkpoint tốt nhất. So với Bảng 2, hàng ETTh1, H=96, cột DLinear. |
| Dữ liệu mới §3.3 | [Đánh giá Hà Nội](docs/implementation/evaluation-new-dataset.md) và [bốn log cùng hình](docs/implementation/evidence/new-dataset/). Dữ liệu là ước tính CAMS qua Open-Meteo. Tách lỗi z-score bảy biến và lỗi PM2.5 theo µg/m³. |
| Kiến trúc và huấn luyện §3.4 | [forecast_models.py](scripts/forecast_models.py) và [train_forecasting.py](scripts/train_forecasting.py). Đọc cả cấu hình theo dataset, khởi tạo, cách lấy mẫu train trên Traffic và Electricity, quy tắc chọn checkpoint. |
| Chín bộ, seed 2021 | [Benchmark](docs/implementation/benchmark-34.md) và [JSON](docs/implementation/evidence/benchmark-34.json) tại `records[dataset][model].test`, `parameters` và `data.spec`. Mỗi bộ chỉ có một cấu hình L/H trong benchmark này. |
| Từng thành phần và bốn horizon Hà Nội | [Ablation](docs/implementation/unified-ablation-hanoi-34.md) và [JSON](docs/implementation/evidence/unified-ablation-hanoi-34.json) tại `ablation[dataset].models` hoặc `hanoi_horizons[H].models`. Hai hàng Hà Nội 96 giờ dùng lại lượt ablation. |
| Phân tích lỗi | [Hành vi mô hình](docs/implementation/model-behavior-34.md) và [hình gốc](docs/implementation/evidence/model-behavior/). Tắt tín hiệu lúc inference khác với huấn luyện lại một kiến trúc bỏ nhánh. |
| Độ ổn định tại H=96 | [Ba seed](docs/implementation/multi-seed-34.md) và [JSON](docs/implementation/evidence/multi-seed-34.json). Lấy `summary[dataset][metric]` hoặc `runs[seed][dataset].models[model].test`. Dùng 2021, 2022 và 2023 trong chính tệp này. |
| Latency CPU | [Phép đo](docs/implementation/inference-latency-34.md) và [JSON](docs/implementation/evidence/inference-latency-34.json) tại `records[dataset].batches[B]`. Báo cáo median ms cho cả batch, phần cứng, luồng, warm-up, số lần đo và tỷ số. |

## Kiểm tra trước khi xuất PDF

- **Giữ đúng cặp đối chứng.** ETTh1 có MSE công bố 0.375, tái lập 0.384144 và baseline benchmark 0.370864. Hà Nội H=96 có MSE DLinear 0.781644 ở §3.3 và 0.777812 ở bảng ablation. So cải tiến với baseline cùng bảng, dataset, horizon, seed và giao thức. Ghi rõ điểm giữa các dataset hoặc giao thức khác nhau không tương đương trực tiếp.
- **Ghi rõ phạm vi.** Kết quả 5/9 bộ giảm MSE và 4/9 giảm MAE thuộc benchmark seed 2021. Chỉ ba bộ có đánh giá nhiều seed. ETTh1 và ETTh2 từng được xem khi chọn kiến trúc. Cửa sổ test chồng lấn. Tránh suy rộng từ một ví dụ đỉnh hoặc từ ba seed sang mọi bộ.
- **Kiểm tra đơn vị.** 24 bước là 24 tuần trên ILI và 24 ngày trên Exchange. ETTm trong CSV cách nhau 15 phút dù Bảng 1 ghi 5 phút. Phân biệt số tham số, dung lượng trọng số, RAM và thời gian. Dùng dữ liệu latency mới thay cho số pilot M3 Pro trong lời thoại slide.
- **Kiểm tra nguồn.** Không lấy kết quả từ file phân công, lời thoại slide, log smoke hoặc checklist README. Phân biệt số do Zeng và cộng sự công bố với số nhóm chạy. Khi JSON và Markdown khác nhau ngoài sai số làm tròn, đối chiếu giao thức và hỏi nhóm trước khi chọn số.
- **Kiểm tra bản nộp.** Rà bảng, hình, đơn vị, dấu của chênh lệch, số trích dẫn và khả năng đọc ở kích thước thật. Theo §4, kiểm tra thêm link mã nguồn và dữ liệu, README cài đặt, video Option 2 tối đa 30 phút và gói `[Group-ID].zip`. Nếu dữ liệu lớn đặt ngoài, link công khai phải truy cập được ít nhất hai năm.
