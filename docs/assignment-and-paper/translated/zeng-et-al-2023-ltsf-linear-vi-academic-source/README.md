# Nguồn bản dịch học thuật tiếng Việt

## Tệp chỉnh sửa

- `article.md`: bản ghép đầy đủ, gồm phần tài liệu tham khảo nguyên ngữ.
- `article.html`: bản đọc/chỉnh sửa trong trình duyệt; công thức được biểu diễn bằng HTML.
- `output_chunk0001.md`–`output_chunk0003.md`: ba phần dịch là nguồn đầu vào khi dựng lại.
- `glossary.md`, `glossary.json`: bảng thuật ngữ Anh–Việt.
- `assets/`: 4 hình, 8 bảng và trang tài liệu tham khảo. PDF giữ đồ hoạ vector và văn bản gốc; PNG phục vụ HTML.
- `build_pdf.py`: dựng lại từ các phần dịch bằng Python, PyMuPDF và mistune trên Windows; sử dụng Times New Roman trong C:/Windows/Fonts. Chạy `python build_pdf.py` từ thư mục này. Mỗi lần chạy tạo tên phiên bản mới.
- `verification-report.json`, `technical-check.json`, `vietnamese-lint.json`: kết quả kiểm tra có thể tra cứu.

## Quy trình và phạm vi

Đã dùng hướng dẫn translate-book để chia thành 3 phần dịch độc lập và chia sẻ thuật ngữ. Không chạy convert.py hoặc merge_and_build.py: pipeline chính chặn Windows, không có Pandoc/Calibre, và phép kiểm tra WSL trả về Wsl/E_ACCESSDENIED. Quy trình thay thế chạy trực tiếp trên Windows với PyMuPDF; không gửi bài báo tới API dịch bên ngoài.

Các hướng dẫn vietnamese-tech-writing, scientific-critical-thinking và academic-research-suite được áp dụng để biên tập và kiểm tra tính trung thành của bản dịch; không tạo bài tổng quan, không đánh giá lại nghiên cứu và không thêm tài liệu tham khảo bên ngoài vào bài.

## Những điểm khác bản gốc

- PDF dịch: 12 trang Letter (612 × 792 pt), hai cột; thân bài 10 pt. Ngắt dòng, ngắt trang và vị trí một số hình/bảng thay đổi theo độ dài tiếng Việt. Có khoảng trắng trước các hình/bảng toàn chiều rộng.
- Giữ nguyên đồ thị, màu, ký hiệu, đường biểu diễn và số liệu. Chữ tiếng Anh bên trong hình/bảng được giữ nguyên để tránh sửa sai nội dung; bản dịch nhãn nằm ngay dưới từng hình/bảng. Tiêu đề, chú thích và nội dung chính được dịch đầy đủ.
- Các câu bị ngắt bởi hình/bảng hoặc ranh giới trang được nối lại trong bản ghép để đọc liên tục.
- Giữ nguyên toàn bộ thông tin thư mục; chỉ đổi tiêu đề References thành Tài liệu tham khảo.
- Đánh lại số trang theo bản dịch; tên hội nghị, tác giả, cơ quan, email và ký hiệu chú thích được giữ.
- PDF nguồn có 8 trang và không chứa phụ lục; các dẫn chiếu tới Phụ lục trong thân bài vẫn được giữ. Không tự tìm hoặc thêm phụ lục từ một phiên bản khác.
- Giữ nguyên sự khác nhau giữa 336 bước trong đoạn mô tả Hình 3 và T=192 trong chú thích; giữ cả 'ba bộ dữ liệu' như nguồn dù hình đang trình bày Electricity; giữ '5min' trong Bảng 1. Không tự sửa nội dung khoa học nguồn.

## Kiểm tra

Hai lượt riêng: (1) đối chiếu từng phần nguồn, công thức, chú thích và các mức độ chắc chắn; (2) biên tập tiếng Việt rồi đối chiếu lại các câu sửa. Đã kiểm tra đủ 4 hình và 8 bảng; 964 token số trong các tài sản PDF khớp nguyên thứ tự. Danh mục tài liệu tham khảo khớp văn bản gốc sau khi bỏ tiêu đề và số trang. Mọi font được nhúng; văn bản có thể trích xuất/tìm kiếm; không còn TeX thô hoặc ký tự thay thế U+FFFD. Đã render và xem toàn bộ 12 trang, kiểm tra thêm công thức và dấu tiếng Việt ở độ phóng đại lớn. Kết quả kiểm tra cấu trúc PDF gốc: PASS, 8 trang từ ba tín hiệu độc lập.

Trình kiểm tra tiếng Việt được cấu hình ngoại lệ NUM001/NUM003 vì yêu cầu giữ nguyên dấu thập phân/phân nhóm số; LAW001 không áp dụng cho các tuyên bố khoa học được dịch nguyên ý. Không đổi số liệu hay làm yếu/mạnh hơn nhận định chỉ để thoả gợi ý mặc định của linter.
