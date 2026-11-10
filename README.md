# Time Series Forecasting Lab

Đồ án Lab 03 môn Machine Learning về dự báo chuỗi thời gian dài hạn (LTSF), dựa trên bài báo về họ mô hình LTSF-Linear.

## Giai đoạn hiện tại · §3.2 Phân tích bài báo

Nhóm đang đọc paper, giải thích phương pháp và phân tích kết quả tác giả đã công bố. Hai bạn viết bản phân tích, một bạn rà soát cả sáu mục. Phần viết code, tải dữ liệu và chạy thực nghiệm bắt đầu ở §3.3.

- [Bạn 1 · Mục 1–3 · Bài toán, công trình liên quan và mô hình](docs/analysis/01-task-method.md)
- [Bạn 2 · Mục 4–6 · Chỉ số, dữ liệu, thí nghiệm và kết quả](docs/analysis/02-task-experiments.md)
- [Bạn 3 · Review cả sáu mục](docs/analysis/03-task-review.md)

Xem [kế hoạch chung](docs/analysis/overall-plan.md) để điền tên người phụ trách và tra thứ tự làm việc. Cả ba lưu bài phân tích hoặc nhận xét vào [thư mục đầu ra](docs/analysis/output/).

## Bắt đầu từ đây

1. **[Đề bài Lab 03](docs/lab-03-guidelines.pdf)** là nguồn chính thức cho yêu cầu và cách chấm. Đọc §3.1–3.4 để xác định phạm vi, rồi xem §4–5 để kiểm tra nội dung nộp và rubric.
2. **[Bài báo LTSF-Linear](docs/zeng-et-al-2023-ltsf-linear.pdf)** là tài liệu tham chiếu cho phương pháp và thí nghiệm. Bài báo so sánh Linear, NLinear và DLinear với các mô hình Transformer được chọn trên chín bộ dữ liệu. Đọc trang 3–5 của PDF để nắm cách dự báo nhiều bước. Xem Bảng 1 cho thông tin dataset và Bảng 2 cho kết quả MSE/MAE theo từng horizon.

## Checklist theo đề bài

- [ ] Phân tích bài báo theo sáu mục trong đề (§3.2, đang thực hiện).
- [ ] Triển khai hoặc tái lập mô hình. Giải thích luồng code, dữ liệu, cách huấn luyện và cách đánh giá (§3.3).
- [ ] Tái lập ít nhất một kết quả chính hoặc chạy đánh giá tương đương nếu không thể tái lập đầy đủ. Đánh giá thêm trên ít nhất một bộ dữ liệu mà bài báo chưa sử dụng (§3.3).
- [ ] Chọn đúng một hướng đóng góp là ứng dụng thực tế hoặc cải tiến mô hình. Đánh giá đóng góp bằng kết quả thực nghiệm (§3.4).
- [ ] Chuẩn bị mã nguồn hoặc link GitHub kèm hướng dẫn cài đặt và chạy, video tối đa 30 phút, và báo cáo PDF theo mẫu IEEE Conference (§4).

## Trích dẫn bài báo

Ailing Zeng, Muxi Chen, Lei Zhang, và Qiang Xu (2023). *Are Transformers Effective for Time Series Forecasting?* Proceedings of the AAAI Conference on Artificial Intelligence, 37(9), 11121–11128. [DOI 10.1609/aaai.v37i9.26317](https://doi.org/10.1609/aaai.v37i9.26317).
