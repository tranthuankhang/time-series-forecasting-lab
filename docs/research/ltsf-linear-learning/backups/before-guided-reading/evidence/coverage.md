# Bao phủ nguồn PDF và bản giải thích

Nguồn chính: PDF AAAI 2023, 8 trang PDF tương ứng trang in 11121–11128; SHA256 `365a43dc42b12b28ab9f30d16a5e6900f3970bd3640fab8cc1a2df96d6e6f2dc`. Đọc đủ văn bản, chú thích, bảng và hình. Bảng dưới ánh xạ nội dung thực chất tới các chủ đề trong `huong-dan-hoc.md` và HTML cùng nguồn; đây là bản kiểm kê nguồn, không phải bằng chứng người học đã hiểu.

| Đối tượng thực sự trong PDF | Trang PDF | Vai trò / điểm phải giải thích | Nơi giải thích theo chủ đề | Chương chính xác trong tài liệu học |
|---|---:|---|---|---|
| Abstract và Introduction | 1–2 | Nghi vấn lợi ích kiến trúc khi baseline trước dùng IMS; giả thuyết trend/periodicity; ba đóng góp | Bài toán, động cơ, IMS/DMS, giới hạn kết luận; slide1,3 | 1–2,4,17 |
| Preliminaries: TSF Problem Formulation | 2 | C biến, L lịch sử, T tương lai; IMS và DMS; bias/variance không phải định luật luôn đúng | Cửa sổ và nhãn; luồng tensor; slide3,4 | 3–4 |
| Transformer-Based LTSF Solutions: decomposition, input embeddings | 2–3 | Moving average, positional vs temporal timestamp; không đồng nhất các kiến trúc | Kiến thức nền và đối chứng; slide6 | 2,4,8 |
| Self-attention schemes; Decoders | 3 | LogTrans, Informer, Pyraformer, Autoformer, FEDformer; độ phức tạp và DMS | Attention, cơ chế baseline, chi phí thực tế | 4,16 |
| Hình1, toàn bộ hộp và chú thích | 3 | Hộp nét liền thiết yếu, nét đứt tùy chọn; các encoder/decoder khác nhau; LogTrans dùng IMS trong hình | Đọc sơ đồ Transformer; slide6 | 4 |
| An Embarrassingly Simple Baseline for LTSF | 3–5 | Phép chiếu theo thời gian; chia sẻ giữa biến; DLinear; NLinear | Ba mô hình, ví dụ tính tay, giả định; slide5 | 5–10 |
| Hình2 và công thức không đánh số `X̂_i=WX_i` | 3–4 | Mỗi đích dùng trọng số riêng trên lịch sử, W kích thước T×L; công thức paper lược bias | Linear, trọng số, tensor và code | 5–6 |
| Bảng1 | 4 | Thống kê 9 bộ, phân biệt mốc và mẫu; ETTm in5min mâu thuẫn với code và nguồn bổ sung15min | Dữ liệu; slide7; mục cần đối chiếu | 11 |
| Bảng2, tất cả36 hàng MSE/MAE, IMP và chú thích dấu sao | 4 | Kết quả đủ8 phương pháp; min từng họ, 35/36 strict wins; ILI24 ngoại lệ; nguồn kết quả không cùng chạy lại | Kết quả chính; slide9; toàn bộ số tại evidence/full-table-2.csv | 13 |
| Experiments / Experimental Settings | 5 | Dataset, MSE/MAE, bốn Transformer và Repeat | Quy trình đánh giá, lỗi và chuẩn hóa; slide7,8 | 11–12 |
| Comparison with Transformers: quantitative | 5 | Cải thiện so FEDformer; Repeat mạnh trên Exchange; không khẳng định mọi Linear thắng | Đọc số liệu, ngoại lệ và baseline; slide9 | 13 |
| Comparison with Transformers: qualitative; Hình3 | 5 | Ví dụ Electricity Sequence1951, Variate36; scale/bias; lời văn336 vs caption192 | Hình minh họa dự báo; slide8; cảnh báo nguồn | 14 |
| More Analyses: tăng look-back; Hình4 | 5–6 | T720 cố định, L24…720 trên Electricity; xu hướng đường không chứng minh phổ quát | Học từ lịch sử dài; slide10 | 14 |
| What can be learned for long-term forecasting; Bảng3 | 5–6 | Close/Far đều L96, cùng đích720; Electricity, Traffic; Autoformer Traffic Far hơi tốt hơn | Thí nghiệm độ gần, giả thuyết tác giả và ngoại lệ | 15 |
| Are self-attention schemes effective; Bảng4 | 6 | Thay attention rồi bỏ thành phần tới Linear trên Exchange và ETTh1; bước đầu không luôn cải thiện | Tối giản kiến trúc; slide10 và mở rộng | 15 |
| Temporal order; Bảng5 | 6–7 | Ori/Shuf/Half-Ex trên Exchange, ETTh1, bốn horizon,5lần; khác mức nhạy không phải chứng minh mất toàn bộ thứ tự | Thứ tự thời gian, attention và giới hạn chẩn đoán | 15 |
| Embedding strategies; Bảng6 | 6–7 | Traffic L96,4horizon, bỏ vị trí/lịch/cả hai; Informer khác Autoformer/FEDformer | Vị trí và dấu thời gian; slide6,10 | 15 |
| Training data size; Bảng7 | 6–7 | Traffic 70% đầy đủ vs8760giờ; không suy ra ít dữ liệu luôn tốt | Lượng dữ liệu huấn luyện và giới hạn suy luận | 15 |
| Efficiency; Bảng8 | 7 | Electricity L96,T720; MACs, tham số, inference time, bộ nhớ,5lần, TitanXp; Transformer gốc cùng DMS | Chi phí và số tham số; slide10 mở rộng | 9,16 |
| Conclusion and Future Work | 7 | Baseline, dung lượng hạn chế, câu hỏi kiến trúc và benchmark tương lai | Phân tích phê bình, kết luận có phạm vi | 17 |
| Acknowledgments và References | 7–8 | Hành chính và danh mục nguồn; không phải đóng góp kỹ thuật | Nhận diện nguồn và tài liệu tham khảo | 21 |
| Appendix được dẫn ở footnote và lời văn nhưng không nằm trong PDF8trang | — | Không có trang phụ lục cục bộ để đọc; không suy đoán số bảng/hình/công thức phụ lục | Ghi giới hạn truy cập; nguồn arXiv được nhận diện riêng nếu lấy được | 21–22 |

PDF không đánh số phương trình. Không được gán Eq.(1),(2)… là số công thức của tác giả. Các công thức NLinear/DLinear, loss, gradient hay đẳng thức tương đương được tài liệu học triển khai thêm từ mô tả và code phải ghi là diễn giải/suy luận bổ sung.

## Phụ lục nguồn bổ sung arXiv v3 — kiểm kê riêng

Nguồn: `arXiv:2205.13504v3`, ngày17/08/2022, PDF15trang và LaTeX `tmp/arxiv/2205.13504v3/main.tex` → `section/supp.tex`; nhận diện và khác biệt tại `source-version.md`. Các đối tượng sau **không nằm trong PDF AAAI8trang**, không nhập vào phép đếm bảng chính.

| Mục / đối tượng v3 | Nội dung thực chất đã đọc | Chương chính xác |
|---|---|---|
| Appendix A, Non-Transformer TSF | Statistical models, GBRT, RNN/CNN; tách chiến lược IMS/DMS khỏi kiến trúc | 22.A; đối chiếu4 |
| Appendix B.1, Data Descriptions | Miền ứng dụng, nguồn, tần suất; ETTm15minute-level khác bảng chính5min | 22.B.1; đối chiếu11 |
| Appendix B.2, Implementation Details | Nguồn code đối chứng, kernel25, TL/2TL bỏ bias, L336/96 mặc định | 22.B.2; đối chiếu8–9,12 |
| Appendix C.1, Univariate Forecasting | Bốn bộ ETT, bốn horizon, ngoại lệ và hòa theo ô số | 22.C.1 |
| Bảng9v3, toàn bộ cấu trúc và các ví dụ có ngoại lệ | Linear/NLinear/DLinear, FEDformer-f/w, Autoformer, Informer, LogTrans; metric header có lỗi | 22.C.1; hình full table tại assets/arxiv-v3-table9-figure5.png |
| Appendix C.2, Different Look-back Windows | Mở rộng khả năng dùng lịch sử; tỷ giá không hưởng lợi rõ, quy đổi ETTm/ILI mâu thuẫn | 22.C.2 |
| Hình6v3,16panel | ETTh1/2, ETTm1/2, Weather, Traffic, Exchange, ILI; mỗi panel giữ T, đổi L; không đoán y từ pixel | 22.C.2; assets/arxiv-v3-figure6.png |
| Appendix D.1, Motivation of NLinear | Động cơ distribution shift, không chứng minh chữa mọi shift | 22.D.1; đối chiếu7 |
| Hình5v3, histogram4kênh chọn | ETTh1channel6, ETTh2channel3, Electricitychannel3, ILIchannel6; điểm/bin, không phải đường theo thời gian | 22.D.1; assets/arxiv-v3-table9-figure5.png |
| Appendix D.2, Features of LTSF-Linear | O(1) đường truyền không là O(1) tính toán; hiệu quả, diễn giải, dễ dùng có điều kiện | 22.D.2; đối chiếu9,16–17 |
| Appendix D.3, Interpretability | L96, khởi tạo1/L cho hình; trọng số từng nhánh và nhịp Traffic24/168 | 22.D.3 |
| Hình7v3, heatmap trọng số | Trục ngangL, trục dọcT; trend tác động trên đường làm mượt; không suy quan hệ nhân quả | 22.D.3; assets/arxiv-v3-figure7.png |

Độ bao phủ trên là kiểm kê và rà soát nội dung của AI; không phải điểm tự chấm tổng hợp, đánh giá người học độc lập hoặc xác nhận tái lập benchmark.

## Trạng thái kiểm tra

- `pdf-preflight.json`: script ARS chạy trên PDF và trả PASS; đếm khai báo/liệt kê/reader đều8, không cảnh báo. Phạm vi chỉ cấu trúc; không chứng nhận OCR hay sự đúng đắn nội dung.
- Tùy chọn `--output` của script không ghi được sidecar trên Windows vì cần POSIX dirfd. Đã dùng stdout nguyên bản và lưu JSON bằng Python. Không bỏ qua lỗi rồi gọi tùy chọn đó thành công.
- Văn bản trích bằng PyMuPDF, không chạy quality classifier của paper-corpus-rag: grade `unknown`. Chú thích bảng và số trọng yếu đã đối chiếu bản render `table2-page.png`; các kết luận không được chỉ dựa vào xếp thứ tự text trích xuất.
- `card-check.json`: kiểm tra cơ học. Sau đó một reviewer AI khác phiên soạn, cùng họ mô hình, kiểm tra ngữ nghĩa và xuất `review-verdicts.json`; `review-merged-check.json` ghi19 nhận định `accepted`, exit0. Không phải phản biện của con người hoặc khác họ mô hình; `accepted` chỉ xác nhận nguồn hỗ trợ đúng cách phát biểu, không xác thực thí nghiệm công bố.
- Không tái lập huấn luyện hoặc thực nghiệm trong bước kiểm chứng này.
