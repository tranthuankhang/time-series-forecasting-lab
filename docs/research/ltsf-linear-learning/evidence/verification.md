# Kiểm tra bản đọc theo cấu trúc gốc

Ngày: 10/12/2026, Asia/Bangkok. Đây là sửa tài liệu học, không phải huấn luyện hay tái lập benchmark. Bản trước được giữ tại `backups/before-guided-reading/`, gồm HTML, ba Markdown chính, bibliography, renderer và evidence trước khi sửa đáng kể. File slide nguồn không bị sửa.

## Cấu trúc và hai lượt đọc

Đã trích lại cây từ typography và luồng đọc hai cột của PDF thật: **12 đề mục chính/thứ cấp**, tất cả không đánh số. Ba mục con chính thức của Experiments giữ đúng cấp và thứ tự. Nhãn đầu đoạn, bullet phương pháp và câu hỏi phân tích không bị giả làm đề mục chính thức. PDF không đánh số phương trình.

Bản mới có **50 điểm đọc**, gồm đề mục, cụm đoạn và 11 đề mục phụ lục v3. Mỗi điểm có nguồn, trang, dấu nhận diện và giải thích. Mã `paper-...`/`app-...` là mã tài liệu học. Cây nguồn và bản đồ nằm trong `paper-structure.json`, `appendix-structure.json`, `guided-structure.json` và `coverage.md`.

Lượt 1 là lộ trình định hướng: Title/Abstract → Conclusion → bằng chứng then chốt → Introduction, có năm câu tự kiểm. Lượt 2 đi từ Abstract đến References theo nguồn, rồi tới khu **arXiv:2205.13504v3** được ghi nhãn riêng. Kiến thức nền, tính tay và suy diễn nằm cạnh đoạn cần dùng. Liên kết giữ cả vị trí lập luận và trang vật lý của hình/bảng float.

## Skill và kết quả tái sử dụng

| Skill | Áp dụng trong lần sửa |
|---|---|
| paper-reading | Deep protocol, reading-modes, quality gates; sửa cây đọc, giữ chiều sâu và kiểm hai lượt trên HTML thật. |
| academic-research-suite | Tiếp tục deep-research ở phạm vi học một paper; kiểm chuỗi lập luận và giới hạn. Không mở đề tài, manuscript pipeline hay systematic review mới. |
| read-arxiv-paper | Đối chiếu PDF/LaTeX v3 đã có, heading và trang phụ lục; không tải lại bản khác. |
| formula-derivation | Đặt phép chiếu, trừ/cộng mốc, phân rã, giả định và loss về đúng đoạn; kiểm công thức không đổi khi sửa câu chữ. |
| scientific-critical-thinking | Giữ dataset, horizon, metric, comparator, điều kiện và ngoại lệ cạnh từng nhóm bằng chứng. |
| paper-card | Dùng lại 19 claim có trang/quote/số và checker/review trước vì nguồn và claim không đổi; không giả là review mới. |
| literature-review | Giữ nhóm nền nhỏ, chỉ dẫn đọc tiếp theo khái niệm và nhật ký nguồn cũ. |
| citation-management | Giữ 8 bản ghi đã lấy metadata có nguồn; không thêm tài liệu nên không chạy lại mọi tìm kiếm. |
| citation-verification | Giữ giới hạn tra index và đối chiếu nguồn gốc. Verifier trước exit 1 vì Pyraformer không tìm qua index; không đổi log thành pass hoặc nhập DOI khác phiên bản. |

Nguồn Scientific Agent Skills tiếp tục được ghi nhận cho quy trình, không phải bằng chứng hiệu quả dự báo. Review card trước là phiên AI khác cùng họ mô hình, không phải con người hay một đánh giá cross-model mới.

## Nguồn, toán và số liệu

- Hash PDF AAAI và v3 khớp hồ sơ cũ. Dùng lại preflight cấu trúc 8 trang AAAI; chạy bổ sung preflight v3: **PASS, 15 trang**, xem `arxiv-pdf-preflight.json`. Kiểm cấu trúc không chứng nhận số liệu khoa học đúng.
- `paragraph-guide-check.json`: 30 opening tìm thấy đúng trang sau chuẩn hóa khoảng trắng. `appendix-structure-check.json`: 11 đề mục/opening và 22 hỏi đáp phụ lục được đối chiếu.
- `check-learning.py` chạy lại: đúng tên/thứ tự 10 slide, đủ nhãn PHỤC VỤ SLIDE; ví dụ ba mô hình cho `[7,10]`, `[7,10]`, `[22/3,34/3]`; tham số 32.352/64.704/139.680; bảng đủ 36 hàng và 35 lần thắng nghiêm ngặt theo MSE in.
- Công thức không đổi khi sửa câu chữ. Giữ nhãn Ví dụ giảng dạy, Diễn giải từ code và Suy luận bổ sung; không gán số Eq.(1)… cho tác giả.
- Giữ cảnh báo ETTm 5/15 phút, Hình 3 T=192/T=336, Average Drop Bảng 5 và hai cặp MSE/MAE Pyraformer không nhất quán nếu cùng cách chấm. Hình 7 v3 còn có lời văn L=96 nhưng hàng ILI ghi In36; không tự quyết định số đúng.
- Đã xem ảnh cắt 7 bảng gốc, giữ header, hàng và caption/chú thích. Bảng 2 dùng CSV đầy đủ tại Quantitative results. Bảng 9 và Hình 5 v3 được tách về C.1/D.1. Không dựng số đường cong từ pixel.
- Đã sửa từ dính, đơn vị và chỉ dẫn cột; thay câu hỏi cấp mục lặp mẫu bằng 24 câu hỏi cụ thể. Tên mục tiếng Anh, mã neo, opening nguồn, số liệu và toán được giữ.

## Kiểm tra HTML thực tế

Lệnh: `node build-html.cjs`, `node evidence/check-html.cjs`, `node evidence/check-guided-routes.cjs`, `python evidence/check-learning.py`. Báo cáo JSON và screenshot nằm trong evidence.

- Chrome headless qua Playwright, offline, với JavaScript bật và tắt; không request HTTP/HTTPS hay lỗi trang. Hình, font toán và công thức nhúng trong HTML; nội dung vẫn đọc được khi tắt script.
- Đối chiếu cây nguồn: 12 đề mục AAAI và 11 đề mục v3 đúng tên, cấp, mục cha. Mỗi điểm đọc có nội dung. Anchor không thiếu đích hay trùng id; Bảng 2 chỉ nhúng một lần.
- Mở tất cả phần thu gọn rồi đo ở 320, 360, 390 và 1280 px: không tràn ngang trang. Công thức/bảng rộng có khung cuộn. Đã thử chuột mở, Enter đóng và Space mở đáp án.
- Đi thử 5 điểm Lượt 1; bấm liên tiếp nút Tiếp qua 23 đề mục nguồn, kể cả phụ lục riêng; từ cả 10 slide quay về nội dung cần học.
- Tất cả link PDF cục bộ trỏ file tồn tại, số trang trong phạm vi 8/15 trang. Bấm thật mở PDF chính trang 1, trang 4 và v3 trang 13: URL file cùng `#page` khớp. Không coi đây là xác nhận mức zoom của mọi PDF viewer.
- Thanh vị trí cập nhật theo nguồn. Khi sang lộ trình định hướng, phần slide hoặc đối chiếu, nó không giả vẫn đang đọc mục paper trước đó; link PDF tự ẩn. Điều hướng tĩnh vẫn dùng được khi tắt script.
- Đã xem screenshot định hướng, phương pháp desktop/mobile và phần slide. Callout không bị sidebar ghim/cắt. Nút Tiếp ở lối vào mục cha tránh quay vòng về tiểu mục đã đọc.

## Rà độ sâu theo rubric

Đây là đánh giá biên tập của AI, không phải đo khả năng hiểu của sinh viên hay chứng nhận khoa học.

| Chiều | Mức | Vị trí để dựng lại lập luận |
|---|---:|---|
| Định hướng toàn bài | 3 | Lượt 1, các cụm Introduction và Settings → Comparison → Analyses → Conclusion. |
| Lý do thiết kế | 3 | Intro DMS/IMS, đoạn mở Baseline, mục đích và giới hạn ba phương pháp. |
| Cơ chế và toán | 3 | Preliminaries/Baseline: shape, padding, hai nhánh, trừ/cộng mốc, ví dụ và suy diễn. |
| Diễn giải bằng chứng | 3 | Quantitative, Qualitative và bảy nhóm Analyses có thiết lập, quan sát, âm tính và phạm vi. |
| Đọc độc lập | 3 | Kiến thức, hình/bảng, ví dụ, đáp án và lời thoại có trong HTML; hai lượt và bản đồ slide hoạt động offline. |

Điểm nguồn còn mâu thuẫn được giữ cạnh nhận định, không đánh dấu đã giải quyết. Không chạy lại huấn luyện, không có người học đánh giá độc lập và chưa có predictions/artifact để sửa ô số hay cấu hình hình gốc. Markdown hiện tại là nguồn biên tập chuẩn; `revise-guide.py` chỉ là bước chuyển cấu trúc một lần, không cần chạy lại khi sửa chữ.
