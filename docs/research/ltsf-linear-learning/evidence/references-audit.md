# Kiểm tra tài liệu tham khảo và hỗ trợ nhận định

Ngày tra cứu: 10/12/2026. Thực hiện bởi trợ lý AI; không phải đánh giá độc lập của con người. Phạm vi là tổng quan nền có chủ đích để hiểu Zeng và cộng sự, không phải systematic review, không có tuyên bố độ bao phủ toàn ngành hay PRISMA.

## Chọn và thu thập

Giữ Zeng làm trọng tâm; bổ sung đúng năm mô hình/khái niệm xuất hiện trong phần đối chứng: Transformer gốc, Informer, Autoformer, FEDformer, Pyraformer. Giữ arXiv v3 riêng để đọc phụ lục và ghi Scientific Agent Skills riêng như nguồn phương pháp làm tài liệu, không như bằng chứng khoa học về dự báo. Không bổ sung các bài mới chỉ để mở rộng danh sách.

Đã dùng công cụ tìm kiếm với các truy vấn tên chính xác, tiếp theo mở proceedings NeurIPS/PMLR, arXiv và repo tác giả. Crossref dùng cho hai bài AAAI. PubMed không phù hợp với truy vấn kiến trúc học máy nên không được dùng chỉ để đạt số lượng database. OpenReview và trang AAAI trực tiếp gặp anti-bot, đã ghi rõ; không vượt qua. Metadata thay thế từ Crossref, proceedings và repo tác giả có thể truy xuất.

## Bản ghi và điều được nguồn hỗ trợ

| Key | Nhận diện/nguồn metadata | Điều nguồn thực sự hỗ trợ; phạm vi đã đọc |
|---|---|---|
| zeng2023ltsf | Crossref DOI10.1609/aaai.v37i9.26317; Ailing Zeng, 2023; 37(9),11121–11128; khớp PDF | Toàn bộ PDF8tr là nguồn chính của số liệu và phân tích. Bản ghi arXiv2022 không thay năm của proceedings2023. |
| zeng2022arxivv3 | arXiv2205.13504v3; Zeng;2022; lịch sử17/08/2022 | Đã tải PDF15tr và toàn LaTeX main→sections→supp. Chỉ dùng mở rộng được gắn nhãn; khác biệt tại source-version.md. |
| vaswani2017attention | BibTeX chính thức NeurIPS30,2017; Vaswani và7 đồng tác giả | Proceedings abstract xác nhận kiến trúc attention thay recurrence/convolution; phần§3.2,§3.5 trong paper là vị trí cho scaled dot product và positional encoding. Không dùng điểm BLEU để hỗ trợ hiệu quả dự báo. |
| zhou2021informer | Crossref DOI10.1609/aaai.v35i12.17325; Haoyi Zhou;2021;35(12),11106–11115 | [arXiv abstract](https://arxiv.org/abs/2012.07436) mô tả ProbSparse, distilling và decoder dự báo toàn đoạn một lần. Chỉ đủ cho cơ chế đối chứng ngắn, không audit toàn thực nghiệm Informer. |
| wu2021autoformer | BibTeX chính thức NeurIPS34,2021,22419–22430; Haixu Wu | [Proceedings abstract](https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html) hỗ trợ decomposition bên trong mô hình và Auto-Correlation theo chu kỳ/subseries. Không mô tả như vanilla self-attention. |
| zhou2022fedformer | BibTeX chính thức PMLR162,2022,27268–27286; Tian Zhou | [PMLR abstract](https://proceedings.mlr.press/v162/zhou22g.html) hỗ trợ kết hợp phân rã và biểu diễn tần số. Zeng chọn FEDformer-f (Fourier); không quy mọi phiên bản chỉ có Fourier, vì có wavelet. |
| liu2022pyraformer | BibTeX trong repo chính thức ant-research/Pyraformer; ICLR2022; Shizhan Liu | [Bản conference tại trang tác giả](https://dsg.tuwien.ac.at/~sd/papers/ICLR_2022_SD_Pyraformer.pdf), abstract và§3: PAM có cây liên tỉ lệ và cạnh lân cận cùng tỉ lệ. Nêu tính đa độ phân giải đủ để đọc sơ đồ. Tên Dustdar có biến thể Shahram/Schahram giữa PDF/repo; giữ spelling của BibTeX tác giả, không tự tạo tác giả mới. |
| kassis2026skills | arXiv2609.00065 hiện v2,02/09/2026; Timothy Kassis và4đồng tác giả; DOI10.48550/arXiv.2609.00065 | Bản ghi xác minh được; chỉ ghi nhận nguồn công cụ/quy trình hỗ trợ. Không dùng như chứng cứ độ đúng của tài liệu học hay hiệu quả nghiên cứu; abstract tự nói không có đánh giá cấp tác vụ. |

Các nguồn baseline ngoài Zeng chủ yếu đọc abstract và vị trí cơ chế cần thiết; **không đánh giá hạn chế phương pháp của từng bài từ abstract**, không tuyên bố full-text review cả năm bài.

## Metadata enrichment và trường vắng

Hai AAAI có DOI, volume, issue, pages từ Crossref. Autoformer có pages trong BibTeX proceedings. BibTeX Attention chính thức để pages rỗng; bỏ trường rỗng, không đoán số trang. PMLR/NeurIPS/ICLR không ép gán DOI nếu record chính thức không có. ICLR không tạo volume/pages giả. ArXiv không có journal reference trên record được đọc; giữ dạng preprint. Nguồn Scientific Agent Skills không thêm suffix v2 vào DOI/eprint chung theo yêu cầu skill; phiên bản đọc được ghi tại audit.

## Các kiểm tra máy và giới hạn

- `extract_metadata.py`: chạy lần đầu trong sandbox thất bại DNS; chạy lại quyền mạng cho metadata công khai thành công2/2, lưu `doi-metadata.json`.
- `fetch_learning_references.py`: tải BibTeX trực tiếp từ Crossref và proceedings, log trong `retrieval-log.json`; trích BibTeX Pyraformer từ repo tác giả và metadata kỹ năng từ meta tags arXiv, không nhập từ trí nhớ.
- `validate_citations.py`: chạy thực tế,8entry hợp lệ,0error. Có cảnh báo hai phiên bản Zeng trùng title; giữ riêng có chủ đích vì phải phân biệt bản proceedings và supplementary v3. Không phải duplicate study được đếm thành hai bằng chứng độc lập.
- `format_bibtex.py --deduplicate`: đã chạy như kiểm tra parser, không dùng kết quả để xóa một phiên bản Zeng có chủ đích.
- `verify_citations.py`: kết quả máy nằm trong `citation-verification.json`; trạng thái máy không tự chứng minh claim support. Trạng thái lỗi/rate-limit nếu có giữ nguyên; kiểm chứng nguồn chính thức ở bảng trên là đường đối chiếu riêng, không sửa log máy thành pass.
- Kết quả thực tế của verifier:3 `verified` (hai bài AAAI và nguồn kỹ năng),4 `found-add-doi`,1 `not-found` (Pyraformer),exit1. Pyraformer được xác minh trực tiếp bằng [PDF ICLR trên OpenReview](https://openreview.net/references/pdf?id=HnEg75pAb5), bản tác giả và BibTeX repo; vì vậy `not-found` là giới hạn đường tra index chứ không chứng minh bài không tồn tại. Không tự áp gợi ý DOI preprint cho entry proceedings; đặc biệt gợi ý DOI AAAI2023 cho entry arXiv2022 sẽ nhập nhằng phiên bản nên bị bác bỏ có lý do. Hai phiên bản Zeng được giữ riêng, không tính thành hai nghiên cứu.
- Kiểm tra đính chính/retraction của script chỉ giới hạn thông báo mà Crossref/OpenAlex trả về thời điểm chạy; không phải chứng nhận không có đính chính mọi nơi. Nếu API không trả dữ liệu, ghi chưa kiểm tra thay vì sạch.

Nguồn chính thức đã đủ cho nhận diện metadata của tám entry, nhưng chỉ Zeng là đối tượng đọc toàn bài sâu. Sự đồng ý title/author/year không thay bước kiểm tra nhận định với nội dung nguồn.
