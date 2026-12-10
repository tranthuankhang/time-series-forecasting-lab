# Nhận diện nguồn và ranh giới phiên bản

Ngày đối chiếu: 10/12/2026 (Asia/Bangkok). Nguồn chính luôn là PDF trong dự án; nguồn arXiv bổ sung được gọi rõ là **arXiv v3**, không đổi ngầm thành bài AAAI.

| Thuộc tính | PDF dự án | Nguồn bổ sung |
|---|---|---|
| Tên | Are Transformers Effective for Time Series Forecasting? | Cùng tên |
| Tác giả | Ailing Zeng, Muxi Chen, Lei Zhang, Qiang Xu | Khớp |
| Định danh | AAAI 2023, 37(9), 11121–11128; DOI 10.1609/aaai.v37i9.26317 | arXiv:2205.13504v3, 17/08/2022 |
| Dung lượng | 8 trang; không có phụ lục trong file | 15 trang; phụ lục A–D ở trang vật lý 9–13; tài liệu tham khảo bắt đầu ở trang 11, tiếp tục xen cùng các hình nổi ở trang 12–13 rồi tới trang 14–15 |
| SHA-256 | `365a43dc42b12b28ab9f30d16a5e6900f3970bd3640fab8cc1a2df96d6e6f2dc` | `97abddd1821cc72942c8d7ddde7e99466bb91f1bddc37c2b54e0e97be7b5be1b` |

Nguồn nhận diện: [Crossref DOI](https://api.crossref.org/works/10.1609/aaai.v37i9.26317), [arXiv bản ghi](https://arxiv.org/abs/2205.13504v3), [LaTeX v3](https://arxiv.org/src/2205.13504v3). Trang AAAI trực tiếp trả anti-bot trong lượt duyệt; metadata DOI được lấy thành công bằng script Crossref, không lấy từ trí nhớ.

## Truy nguồn LaTeX

Đã tải và kiểm tra loại archive, loại bỏ đường dẫn vượt thư mục và symlink/hardlink trước khi giải nén. Không biên dịch hay chạy script tải về. File nằm ở `tmp/arxiv/2205.13504v3/`. Điểm vào `main.tex`, lần lượt input `section/Introduction.tex`, `Related_Work.tex`, `Method.tex`, `DLinear.tex`, `Experiment.tex`, `Conclusion.tex`, `supp.tex`, `main.bbl`. Công thức cơ sở nằm `DLinear.tex`; thiết lập và mở rộng ở `supp.tex`. Bản trích PDF v3 được lưu trong `arxiv-v3-pages.txt` để đối chiếu trang vật lý, không dùng thay text PDF AAAI.

## Khác biệt ảnh hưởng trực tiếp tới lời nói

1. **Bảng 2:** v3 thêm cột LogTrans, thành chín phương pháp; PDF AAAI trong dự án chỉ có tám phương pháp và bốn Transformer. Mọi phép đếm 35/36 trong tài liệu thuyết trình phải dùng bảng AAAI, không dùng bảng LaTeX v3. Nhiều ô trùng nhau không làm hai bảng trở thành cùng một nguồn.
2. **Hình 3:** v3 có ba panel Electricity, Exchange-Rate, ETTh2; PDF AAAI chỉ giữ ví dụ Electricity. Cả v3 vẫn có mâu thuẫn chú thích T=192 với lời văn T=336. Không dùng phụ lục để khẳng định đã giải quyết mâu thuẫn.
3. **Bảng 1, ETTm:** cả LaTeX bảng chính v3 ghi `5min`, nhưng phụ lục B.1 ghi rõ `15-minute-level`. Phần C.2 lại tiếp tục dùng quy đổi 5 phút. Giá trị 15 phút trong slide phải được giải thích là được đối chiếu dữ liệu/loader và B.1, không nói rằng bảng chính nguyên bản ghi đúng 15 phút.
4. **Số tham số:** B.2 ghi TL và 2TL, bỏ bias. Code `nn.Linear` mặc định có bias nên số chính xác là T(L+1) và 2T(L+1) khi chia sẻ kênh. Với L=96,T=720: 2×720×97=139680≈139.7K, khớp Bảng 8. Đây là đối chiếu code và phép tính bổ sung, không sửa công thức nguyên văn paper.
5. **ILI trong C.2:** danh sách L có 7 phần tử {26,52,78,104,130,156,208}, danh sách năm có 8 phần tử; đoạn văn nói horizon {26,208}, trong khi nhãn panel Hình 6 dùng {24,60}. Không lặp lại quy đổi sai hoặc dùng nó để mô tả slide 10.
6. **Mặc định L:** B.2 nói L=336 cho tuyến tính và 96 cho Transformer; đây là nguồn bổ sung v3 cần gắn nhãn. Không suy ra mọi ablation, mọi tập ILI hay mọi script đều dùng đúng hai giá trị này.

## Nội dung phụ lục v3 đã đọc và giới hạn diễn giải

**A — công trình không phải Transformer.** Tác giả giới thiệu ARIMA, exponential smoothing, structural models; GBRT cần đặc trưng thủ công; RNN nén lịch sử qua trạng thái, CNN học mẫu cục bộ. Câu quy mọi RNN thành IMS là cách diễn đạt của tác giả trong bối cảnh đối chứng, không phải định lý về mọi kiến trúc RNN: chiến lược đầu ra quyết định recursive/direct. Không biến đoạn này thành bảng xếp hạng thực nghiệm vì phụ lục không kiểm tra tất cả các loại mô hình đó.

**B.1 — dữ liệu.** ETT gồm hai bộ theo giờ và hai bộ 15 phút, bảy biến tải/nhiệt; Traffic là occupancy theo giờ; Electricity là điện tiêu thụ 321 khách hàng; tỷ giá tám quốc gia theo ngày; Weather 21 chỉ báo mỗi 10 phút ở Đức; ILI theo tuần tại Mỹ. Đây là mô tả benchmark được xử lý, không khẳng định kích thước raw dataset trên website gốc bằng kích thước Bảng 1.

**B.2 — triển khai.** Autoformer, Informer và vanilla Transformer dùng triển khai từ Autoformer; FEDformer và Pyraformer từ repo riêng. Kernel DLinear=25. L khác nhau được chọn theo lập luận tuyến tính thiếu khớp với lịch sử ngắn còn các Transformer đang xét dễ quá khớp với lịch sử dài. Đây là so sánh cấu hình hoạt động tốt theo tác giả, không phải kiểm soát cùng lượng thông tin đầu vào.

**C.1 — đơn biến.** Bảng 9 khảo sát bốn bộ ETT, mỗi bộ bốn horizon; NLinear thường mạnh, nhưng cần đọc ô số thay vì màu đậm. Ví dụ ETTh2,T=96: NLinear MSE0.129, FEDformer-f0.128; ETTh2,T=720: NLinear0.225, LogTrans0.218; ETTm2,T=96: NLinear0.063 và FEDformer-w0.063; ETTm2,T=720: NLinear0.170, LogTrans0.160. Vì vậy mở rộng không chứng minh mọi cấu hình đều thắng nghiêm ngặt. Hàng tiêu đề metric trong TeX cũng có nhãn MSE/MAE không nhất quán; nên theo cặp giá trị và PDF chứ không phát lại tiêu đề lỗi.

**C.2 — nhiều L.** Hình 6 có 16 panel trên tám tên benchmark ngoài Electricity đã minh họa ở Hình 4. So hai horizon trong từng bộ để phân biệt kéo dài lịch sử với kéo dài tương lai. Phần lớn ví dụ tuyến tính hưởng lợi từ L dài, nhưng tỷ giá là phản ví dụ được tác giả nêu: lịch sử dài không tự tạo thông tin dự báo khi tín hiệu yếu. Không đoán các điểm số từ đường vẽ. Những quy đổi ETTm/ILI mâu thuẫn đã được giữ là vấn đề nguồn.

**D.1 — NLinear.** Hình 5 là histogram train/test ở các kênh được chọn của ETTh1, ETTh2, Electricity, ILI. ETTh1/ETTh2/ILI cho thấy thay đổi mức phân bố trong ví dụ; Electricity ít rõ hơn. Trừ/cộng mốc cuối đưa dự báo theo mức cục bộ là giả thuyết cơ chế và có so sánh sai số đi kèm; histogram không chứng minh mọi loại shift được xử lý, đặc biệt thay đổi quan hệ động lực hay thay đổi phương sai.

**D.2 — đặc tính.** Đường truyền tín hiệu tối đa O(1) nói số tầng/cạnh nối quá khứ với tương lai, không phải thời gian tính O(1). Phép chiếu dày vẫn cần O(BCTL) phép nhân cộng, DLinear có hai nhánh. Tính dễ đọc trọng số không đồng nghĩa giải thích nhân quả; ít siêu tham số không nghĩa hoàn toàn không cần chọn L, T, kernel, learning rate.

**D.3 — heatmap Hình 7.** Trục ngang là vị trí lịch sử L, trục dọc là vị trí đầu ra T, màu là trọng số; có hai nhánh trend/remainder. Tác giả dùng L=96 và khởi tạo trọng số 1/L để hình mượt, nên đây là cấu hình minh họa riêng. Dải lặp trong Traffic liên hệ nhịp ngày/tuần, trọng số trend ở Exchange nghiêng về mốc gần. Không biến hoa văn heatmap thành chứng minh cơ chế sinh dữ liệu; hai nhánh có thể cho nhiều cặp trọng số với cùng ánh xạ hiệu dụng.

Các mục trên là **nguồn bổ sung đã phân biệt phiên bản**, không bổ sung vào danh sách hình/bảng thật sự có trong PDF AAAI 8 trang.

## Đối chiếu bổ sung khi dựng bản đọc có hướng dẫn

D.3 v3 nói L=96 cho heatmap, nhưng hàng ILI ở Hình7 trang13 ghi In36. Giữ cả hai chỉ dẫn và không tự khẳng định cấu hình đúng của hàng ILI. Bảng9 vàHình5 nằm cùng trang vật lý11 nhưng thuộc lập luận C.1 vàD.1 riêng; hai ảnh đã được tách để đặt đúng vị trí đọc.
