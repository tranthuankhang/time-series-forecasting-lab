from pathlib import Path
import json,hashlib
root=Path('docs/research/ltsf-linear-learning');e=root/'evidence'
p=e/'verification.md';old=p.read_text(encoding='utf8')
skill=old[old.index('## Skill và kết quả tái sử dụng'):old.index('## Nguồn, toán và số liệu')]
text='''# Kiểm tra bản đọc liền mạch

Ngày: 10/12/2026, Asia/Bangkok.

## Thay đổi theo yêu cầu mới nhất

Người dùng yêu cầu bỏ bố cục hai lượt và các khối hướng dẫn gây ngắt mạch. Bản hiện tại đi liên tục từ Abstract đến References, rồi tới phụ lục arXiv v3 có nhãn phiên bản riêng. Giữ nguyên tên, cấp và thứ tự các mục gốc; mỗi cụm chỉ nêu “Đọc từ…đến…” rồi giải thích. Không còn khối Nguồn, mã điều hướng, Mốc đọc đoạn, thanh vị trí hay nút trước/sau. Mục lục chỉ gồm 23 đề mục chính/thứ cấp và mặc định thu gọn.

Phần thuyết trình trong HTML chỉ có câu in đậm và lưu ý ngắn cho từng slide. Hỏi đáp tự kiểm và bản đồ tra cứu được chuyển xuống sau toàn bộ nội dung. Hướng dẫn nói đầy đủ vẫn được giữ ở Markdown riêng. Không sửa file slide gốc. Bản sao trước thay đổi ở `backups/before-continuous-reading/`; bản sao trước đợt sửa cấu trúc ở `backups/before-guided-reading/`.

## Kiểm tra giao diện hiện tại

`node evidence/check-continuous-reading.cjs`: PASS. Chạy Chrome headless, tắt JavaScript, offline. Kiểm đủ 23 đề mục gốc và phụ lục, không trùng ID hoặc đích liên kết bị thiếu, 10 liên kết tới câu slide đều mở được (kể cả slide 2 trong phần thu gọn), 16 ảnh nhúng tải đủ, 244 biểu thức toán không lỗi. Bảng 2 chỉ xuất hiện một bản. Mục lục thu gọn không có nhãn cụm đoạn.

Đã mở toàn bộ phần thu gọn và kiểm các chiều rộng 320, 360, 390, 768, 1280 px: không tràn trang theo chiều ngang; bảng và công thức dài cuộn trong khung riêng. Không có yêu cầu mạng hoặc script. Đã xem ảnh chụp thật `continuous-desktop.png` và `continuous-mobile.png`. Tương tác còn lại chỉ là liên kết và đóng/mở nội dung bằng phần tử HTML gốc; không có mô phỏng JavaScript cần kiểm thử riêng.

Các checker `check-html.cjs`, `check-guided-routes.cjs` và báo cáo cũ kiểm bố cục hai lượt trước đây; không đại diện cho giao diện hiện tại. Kết quả mới nằm ở `continuous-html-check.json`.

## Nội dung và nguồn

- 39 cặp từ mở đầu/kết thúc đã được đối chiếu với luồng văn bản PDF theo cột; xem `reading-ranges.json`. Chuẩn hóa Unicode, dấu nối cuối dòng và khoảng trắng khi tìm, không sửa nội dung nguồn.
- Giữ đủ 12 đề mục chính/thứ cấp AAAI và 11 đề mục phụ lục arXiv v3. Cây gốc và trang vẫn nằm ở `paper-structure.json`, `appendix-structure.json`, `coverage.md`, nhưng không in thông tin kiểm toán lặp trong phần đọc.
- `python evidence/check-learning.py`: PASS cho ví dụ ba mô hình, số tham số, tên/thứ tự 10 slide và 36 hàng Bảng 2. Kết quả đếm vẫn là 35/36 khi chọn MSE thấp nhất của mỗi họ trong các ô in, không phải mọi mô hình tuyến tính đều thắng.
- Hai cặp Pyraformer MSE/MAE bất nhất vẫn được cảnh báo; giữ cả các điểm ETTm 5/15 phút, Hình 3 T=192/336, Average Drop ở Bảng 5, Hình 7 v3 L=96/In36. Không suy rộng kết quả thành mọi Transformer hiện nay đều kém.
- Giữ nhãn Ví dụ giảng dạy, Diễn giải từ code và Suy luận bổ sung. PDF không đánh số phương trình; không gán số phương trình của tác giả.
- Không tải nguồn mới, không đổi bibliography, không chạy lại benchmark hoặc tuyên bố tái lập. Hồ sơ claim–evidence và trích dẫn cũ được tái sử dụng vì nguồn không đổi. Đây không phải một phản biện độc lập mới.

'''+skill
p.write_text(text,encoding='utf8')
p=e/'coverage.md';s=p.read_text(encoding='utf8');note='> Cập nhật bản đọc liền mạch: bảng này là hồ sơ đối chiếu nguồn; các mã và trang không còn in lặp trong nội dung học. Vị trí neo và thứ tự mục gốc vẫn giữ nguyên. Lượt định hướng cũ đã được bỏ theo yêu cầu mới nhất; kiểm tra giao diện hiện tại xem `continuous-html-check.json`.\n\n'
if note not in s:s=note+s
p.write_text(s,encoding='utf8')
p=e/'continuous-reading.json';d=json.loads(p.read_text(encoding='utf8'));d['markdownSha256']=hashlib.sha256((root/'huong-dan-hoc.md').read_bytes()).hexdigest();d['verification']='continuous-html-check.json';p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
