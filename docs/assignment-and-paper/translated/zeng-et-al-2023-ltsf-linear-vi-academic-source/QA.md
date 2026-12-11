# Biên bản kiểm tra bản dịch

## Đối chiếu nguồn

- Đọc đủ 8 trang nguồn, gồm thân bài và danh mục tài liệu tham khảo. Không có phụ lục trong tệp được giao.
- Đối chiếu 3 phần dịch; giữ đủ 89 mốc nội dung/trang được đánh dấu trong bản trích xuất và đủ 12 tham chiếu hình/bảng.
- Kiểm tra câu hỏi nghiên cứu, giả thuyết về xu hướng/tính chu kỳ, phân biệt IMS/DMS, thiết kế Linear/DLinear/NLinear, thiết lập thực nghiệm và giới hạn kết luận trên các bộ dữ liệu được khảo sát.
- Giữ các từ hạn định: có thể, đưa ra giả thuyết, cho rằng, cho thấy, dường như, ít nhất trên các bộ dữ liệu hiện có. Không bổ sung kết luận hoặc tài liệu bên ngoài.
- Phục hồi công thức từ trang PDF: dữ liệu lịch sử, giá trị dự báo, X̂ᵢ = WXᵢ, W ∈ ℝ^(T×L), O(L²), O(L log L), O(L). Không thay đổi chỉ số hay số liệu.
- Giữ nguyên 4 hình và 8 bảng dưới dạng PDF vector. Toàn bộ 964 token số trích xuất được khớp đúng thứ tự với tài sản nguồn khi kiểm tra vùng đặt trong PDF dịch.
- Toàn bộ các mục tài liệu tham khảo khớp nguồn sau khi loại tiêu đề và số trang; chỉ dịch tên mục.
- Giữ nguyên các điểm không nhất quán có sẵn: 336 bước trong đoạn văn/Hình 3 T=192; 'ba bộ dữ liệu' trong đoạn mô tả nhưng hình chỉ hiển thị Electricity; độ phân giải '5min' trong Bảng 1.

## Biên tập tiếng Việt

- Mỗi phần có lượt biên tập tiếng Việt riêng sau lượt đối chiếu nguồn; người ghép tiếp tục rà thuật ngữ, văn phong và câu chuyển tiếp.
- Thống nhất cách viết mô hình cơ sở, cửa sổ quan sát quá khứ, phân rã, xu hướng, tính mùa vụ, tính chu kỳ, quan hệ thời gian, tự chú ý, mã hoá vị trí, biểu diễn nhúng và dịch chuyển phân phối.
- Nối lại các câu bị hình, bảng hoặc ranh giới trang ngắt; đối chiếu lại những câu đã nối với nguồn.
- Sửa lỗi mất dấu nối LTSF-Linear do bước trích xuất văn bản. Giữ tên tác giả, cơ quan, email, mô hình, bộ dữ liệu, trích dẫn và mã định danh.
- Chuẩn hoá Unicode NFC. Validator: 3 tệp, 0 lỗi sau cấu hình ngoại lệ số liệu và cảnh báo quảng cáo không áp dụng; chi tiết trong vietnamese-lint.json. Các ngoại lệ này giữ đúng yêu cầu của người dùng, không thay số liệu theo định dạng vi-VN.

## Kiểm tra PDF

- Khổ Letter 612 × 792 pt, 12 trang, thân bài hai cột với cỡ chữ 10 pt.
- Render toàn bộ trang bằng PyMuPDF và Poppler; xem tất cả trang và kiểm tra phóng đại các công thức/dấu tiếng Việt.
- Mọi font trong PDF đều có dữ liệu nhúng. Văn bản có thể tìm kiếm và sao chép; không có U+FFFD hoặc TeX thô chưa xử lý.
- Kiểm tra dấu tiếng Việt, tràn/cắt cột, thứ tự đọc, công thức, nhãn hình/bảng và tài liệu tham khảo.
- Hình/bảng giữ nguyên chữ tiếng Anh trong tài sản gốc; nhãn được dịch đầy đủ trong chú giải ngay bên dưới. Ngắt dòng/trang và một số vị trí hình/bảng khác bản gốc; có khoảng trắng trước các khối toàn chiều rộng.

## Môi trường và khả năng tái tạo

Pipeline translate-book chính không được thực thi: convert.py chỉ hỗ trợ macOS/Linux; máy thiếu Pandoc/Calibre và lệnh kiểm tra WSL trả Wsl/E_ACCESSDENIED. Đã dùng quy trình thay thế chạy trên Windows với ba tác vụ dịch độc lập, bảng thuật ngữ chung, PyMuPDF và mistune. Không tuyên bố các script convert/merge/run_state của translate-book đã chạy. Các tệp manifest/state trong gói này là bản ghi riêng của quy trình thay thế.
