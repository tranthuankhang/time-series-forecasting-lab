# Tái sử dụng kiểm chứng nguồn cho phần dẫn đọc theo cấu trúc

**Phạm vi ghi chú:** báo cáo dưới đây ghi bước tái kiểm tra nguồn phụ lục trong lần sửa. Nội dung chính và HTML cũng đã được sửa ở các bước khác; xem `verification.md` để biết toàn bộ lần cập nhật.

Lượt cập nhật này chỉ kiểm lại phụ lục từ file **đã có trong workspace** và tạo `appendix-structure.json`. Không tìm kiếm mạng, tải mới, gọi API mô hình hoặc xác minh DOI trực tuyến. Không chỉnh nội dung chính, bibliography hay HTML.

## Cấu trúc vừa kiểm lại

- Đọc lại PDF `tmp/arxiv/2205.13504v3/arxiv-v3.pdf`, trang vật lý 9–11; đối chiếu preview trang 9 và 11–13 cùng `section/supp.tex`.
- Các nhãn A, B, C, D và số tiểu mục lấy trực tiếp từ PDF. Font tiêu đề là `NimbusRomNo9L-Medi`: cấp lớn 11.96pt, cấp nhỏ 10.96pt. Nối xuống dòng trong tiêu đề A và C.2 nhưng không đổi chữ hoặc thứ tự.
- B và D không có đoạn thân riêng trước tiểu mục đầu. `openingScope` chỉ rõ opening thuộc B.1 hoặc D.1; không tạo đoạn trích giả cho mục cha.
- D.3 bắt đầu trang 10, tiếp tục trang 11 và dùng Hình 7 ở trang 13. Vị trí bảng và hình nổi không tạo thêm tiểu mục.
- Opening giữ 4–8 từ đầu, chỉ chuẩn hóa xuống dòng và dấu ngắt từ cuối dòng. Giữ lỗi chữ `wildly-used` của B.1 vì đây là trích nguyên văn, không lặng lẽ đổi thành `widely-used`.
- Narrative và hỏi đáp là diễn giải tiếng Việt của trợ lý. Chúng giữ các vấn đề nguồn: ETTm 5/15 phút, quy đổi ILI ở C.2, metric header Bảng 9, và lời văn L=96 so với hàng ILI ghi In36 ở Hình 7.
- Tách tài nguyên trực tiếp từ **trang vật lý 11** của cùng PDF v3 thành `assets/arxiv-v3-table9.png` và `assets/arxiv-v3-figure5.png`; đã xem ảnh thật, giữ đủ caption riêng của mỗi tài nguyên.

## Hash và preflight được dùng lại

| Nguồn hoặc biên nhận | Kiểm tra lượt này | Phạm vi được giữ |
|---|---|---|
| PDF AAAI gốc | Hash khớp biên nhận cũ | Dùng lại `pdf-preflight.json`: PASS cấu trúc 8 trang, generated_at `2026-12-10T01:26:54.019493+00:00`; không đổi thành kiểm chứng nội dung |
| PDF arXiv v3 | Hash khớp audit cũ; PyMuPDF mở được 15 trang | Không có biên nhận ARS preflight riêng cho arXiv; không giả PASS. Dùng text, trang, ảnh và LaTeX để đối chiếu cụ thể |
| LaTeX và references | Dùng cùng cây nguồn đã tải an toàn trước đó | Không tải bản latest hoặc bản khác; không chạy nội dung tải về hoặc biên dịch TeX |

Hash vừa tính được lưu trong `reuse-hashes.json`:

- AAAI: `365a43dc42b12b28ab9f30d16a5e6900f3970bd3640fab8cc1a2df96d6e6f2dc`.
- arXiv v3: `97abddd1821cc72942c8d7ddde7e99466bb91f1bddc37c2b54e0e97be7b5be1b`.

Byte nguồn không đổi nên biên nhận cũ vẫn ràng buộc đúng file. Đây là kiểm hash, **không phải chạy lại preflight**.

## Tái sử dụng các skill

**read-arxiv-paper:** tái dùng định danh đúng v3, cây `main.tex` → `section/supp.tex`, ranh giới AAAI/arXiv và kiểm an toàn giải nén đã ghi trong `source-version.md` và `retrieval-log.json`. Sửa cấu trúc dẫn đọc không cần tải lại nguồn; chỉ đọc lại heading và thân mục có sẵn.

**academic-research-suite / deep-research:** giữ workflow và phạm vi nghiên cứu một bài báo đã được chọn. Hợp đồng bibliography và source verification đã đọc; hồ sơ mới bổ sung locator và lập luận. Không mở pipeline viết bài mới, giả chạy lại tìm kiếm hoặc thêm một vòng reviewer không thực hiện.

**literature-review:** tái dùng `search-log.json`: năm nguồn nền được chọn có chủ đích, hai bản Zeng được phân biệt, cùng nguồn phương pháp của các skill. Sửa dẫn đọc phụ lục không đổi câu hỏi nền, tiêu chí hay tập ứng viên, nên không tìm kiếm mới. Không gọi đây là systematic review hoặc thêm mẫu số PRISMA.

**citation-management:** tái dùng metadata lấy trực tiếp từ Crossref, proceedings, arXiv và repo tác giả, cùng `doi-metadata.json`, `retrieval-log.json`, `references-audit.md`. `citation-validation.json` ghi 8 entry hợp lệ, 0 lỗi, 2 cảnh báo thiếu trường pages được khuyến nghị và 1 cặp trùng title có chủ đích. Không viết lại metadata từ trí nhớ hoặc sửa bibliography khi không có nguồn trích dẫn mới.

**citation-verification:** giữ nguyên `citation-verification.json`: 3 verified, 4 found-add-doi, 1 not-found, exit 1. Pyraformer đã được xác minh trực tiếp từ nguồn conference và repo tác giả trong lượt trước; không đổi index not-found thành verified của máy. Không áp DOI của bản khác; không báo đã kiểm tra retraction mới trong lượt này.

**paper-reading / Deep Reading:** dùng lại protocol và tiêu chí bao phủ, thêm đường dẫn đọc theo đúng thứ tự của tác giả với before, explanation, after và hai hỏi đáp mỗi mục. Đây là sửa tài liệu giảng giải, không phải chạy lại thực nghiệm hoặc đánh giá học tập độc lập.

**formula-derivation và scientific-critical-thinking:** tiếp tục tách đẳng thức khỏi giả thuyết: dịch mức NLinear; TL bỏ bias; đường truyền O(1) khác chi phí O(BCTL); heatmap khác bằng chứng nhân quả. Không tạo định lý mới chưa được kiểm chứng.

**paper-card:** tái dùng card, checker và review đã có cho PDF chính. Không quy các hỏi đáp phụ lục mới thành claim đã accepted bởi card. JSON cấu trúc phụ lục có locator nguồn riêng, không thay nhãn hoặc kết quả checker cũ.

Đây là kiểm tra của AI trên nguồn cục bộ và cấu trúc bài, không phải phản biện con người. Không khẳng định mọi nội dung arXiv khớp AAAI hoặc các mâu thuẫn nguồn đã được giải quyết.

## Bổ sung khi hoàn tất điều hướng PDF

Lần hoàn tất đã chạy structural preflight cho PDF arXiv v3 vì biên nhận này chưa có trước đó và nay có liên kết trang trực tiếp: xem `arxiv-pdf-preflight.json`. Không chạy lại preflight PDF AAAI vì hash không đổi. Không tải mới nguồn hay tra DOI lại.
