# Nhật ký kiểm tra và phạm vi hoàn thành

Ngày kiểm tra: 10/12/2026, theo Asia/Bangkok. Bộ tài liệu do AI hỗ trợ tạo; không có thử nghiệm người học, không tái lập huấn luyện. Tất cả file mới nằm trong thư mục yêu cầu; file slide gốc không bị sửa.

## Workflow và kỹ năng đã dùng thực chất

Chọn ARS **deep-research**, phạm vi xác minh và tổng hợp một công trình đã được người dùng chỉ định, kèm tổng quan nền nhỏ; không mở academic-pipeline viết một nghiên cứu mới. Câu hỏi và đầu ra đã cố định bởi yêu cầu người dùng, không cần sáng tác RQ hay mở screening/PRISMA. Đọc workflow, các hợp đồng bibliography/source verification/synthesis, report compiler và devil's advocate ở phạm vi cần dùng. Giữ mô hình runtime kế thừa; không gọi mô hình/API trả phí khác hay coi khuyến nghị model trong skill là model đã chạy.

- **paper-reading:** đọc Deep protocol, learner calibration, visual/figure guidance, narrow-screen, renderer contract và quality gates; soạn23 chương, bản đồ bao phủ và HTML tiếng Việt tương đương renderer vì renderer gốc chỉ hỗ trợ en/zh-CN. Dùng marked/KaTeX cục bộ của skill, không sửa skill.
- **read-arxiv-paper:** tải source v3, kiểm archive và đường dẫn, theo main→sections→supp; xác định khác biệt bản AAAI và v3. Không thực thi nội dung tải về.
- **formula-derivation:** đóng băng đối tượng dự báo, giả định/shapes; dựng chuỗi Linear→trừ/cộng mốc→phân rã→loss; tách đẳng thức, diễn giải và giả thuyết ở chương5–10. Suy luận thêm được ghi rõ, ví dụ tự tạo dùng thống nhất.
- **scientific-critical-thinking:** cố định đơn vị dataset–horizon, kiểm baseline strategy/look-back, nguồn các cột, phụ thuộc cửa sổ, nhiễu/chọn mô hình và độ chắc chắn; không ép RoB2/GRADE lâm sàng lên benchmark ML.
- **paper-card:**19claims có quote/trang/số, checker thật, review bởi phiên khác rồi merge. Hai bước tách log.
- **literature-review:** tuyển chọn năm nguồn nền đúng cơ chế cần hiểu; query/date và lý do phạm vi trong search-log/references-audit. Không tuyên bố systematic coverage.
- **citation-management:** lấy metadata từ Crossref/proceedings/arXiv/repo tác giả, enrichment và bibliography8entries; chạy parser/validator.
- **citation-verification:** chạy verifier, kiểm nguồn gốc và claim support; giữ exit1/index-not-found Pyraformer và lý do đối chiếu riêng. Không biến DOI gợi ý của bản khác thành xác minh phiên bản đang dùng.

Nguồn quy trình Scientific Agent Skills được xác minh rồi ghi nhận ở bibliography, không dùng làm chứng cứ về dự báo.

## Kiểm tra nguồn và số học

- PDF preflight PASS phạm vi cấu trúc8trang, hash khớp; tùy chọn ghi output trực tiếp của upstream bị lỗi Windows, đã dùng stdout JSON thật, ghi rõ lỗi.
- Văn bản page-marked được trích toàn8trang. Conversion grade **unknown** vì không chạy bộ phân loại chất lượng riêng; đã dùng hình render khi đọc các bảng/hình và giữ mọi mâu thuẫn.
- Bảng2 chép đủ36hàng,8phươngpháp×MSE/MAE. Máy đếm35strict wins best-of-family, ngoại lệ ILI24. Không dùng Bảng2v3 thêmLogTrans.
- `check-learning.py`: kiểm Fraction chính xác cho ví dụ ba mô hình, moving average/residual, tham số32352/64704/139680,10tênslide đúng thứ tự và10khối liên quan slide; trảpass.
- Cặp MSE/MAE Pyraformer tại Exchange96 vàILI24 không thỏa MAE²≤MSE cùng support, ngay cả dung sai làm tròn; ghi cảnh báo chứ không sửa số.
- Card checker ban đầu19verified; checker kèmreview19accepted. Reviewer khác phiên soạn, cùng model family; không human/cross-model validation. Review xác nhận câu nói phù hợp nguồn, không chứng minh nguồn báo đúng thực nghiệm.
- Rà toán bởi phiên AI khác kiểm ví dụ, shift, affine, gradient, số tham số và phụ lục; finding LogTransIMS đã được bổ sung.

## Kiểm tra HTML thực tế

Thực thi Playwright với Chrome headless trên file HTML local, **offline=true, JavaScript=false**, không request HTTP/HTTPS, không page error. Báo cáo máy: `html-check.json`; code: `check-html.cjs`.

- Giao diện và nội dung tiếng Việt, `lang=vi`;245 biểu thức inline/display bằng KaTeX,40 khối display,0parseerror.
-8hình được nhúng data URI và đều tải được; font toán nhúng, không CDN; nguồn số nằm ngay trong HTML.
- Mọi anchor nội bộ có đích. Đường paper và đường slide1–10 đều có nội dung đầy đủ trong trang, không bị thay bằng link sang file khác.
-320,360,390,1280px: page scrollWidth bằng viewport, không tràn ngang trang khi mở mọi disclosure. Bảng/công thức rộng ở khung cuộn cục bộ, tiếp cận bằng focus bàn phím.
- Chuột mở đáp án;Enter đóng,Space mở trên summary; kiểmnativecontrol chạy thật. Tất cả12đápán mở được không cần script. Không có mô phỏng JavaScript chưa kiểm; ví dụ chính là tính tay tĩnh.
- Đã xem screenshot desktop, đường luyệnslide và màn hình hẹp có công thức. Typography, hình, màu và dòng chữ đọc được; không dùng gradient/badge trang trí hay lặp bố cục card. Chỉ dùng khối riêng cho liên hệ slide.

## Rà Deep Reading theo rubric

Đây là nhận định biên tập của AI, không điểm hiệu quả học tập hoặc độ đúng khoa học toàn bộ.

| Chiều | Mức rubric | Bằng chứng nội dung |
|---|---:|---|
| Định hướng toàn bài |3|Ch1 nối baseline DMS→benchmark→chẩn đoán→cost;ch17 phân ranh kết luận;ch22phụlục riêng|
| Lý do thiết kế |3|Ch4 phân kiến trúc/chiến lược;ch7 giải động cơ mức nền và điều kiện;ch8 lý do hai nhánh và rủi ro residual|
| Cơ chế và toán |3|Ch3shapes;ch5–9cùng ví dụ[2,4,8],hai nhánh tính hết,padding,bias,gradient và giới hạn suy luận|
| Diễn giải bằng chứng |3|Ch13quy tắc35/36 và ngoại lệ;ch14L≠T;ch15mỗi Bảng3–7có thiết lập,âm tính và điều không chứng minh;ch16chi phí|
| Đọc độc lập |3|Kiến thức chính,đápán,thuậtngữ,hình/bảng,lời thoại đều nằmHTML; kiểmoffline,noscript và bốn độ rộng thực tế|

Source identity/coverage, fidelity, claim evidence, reader completeness, visual choice, offline delivery, narrow-screen và mode honesty đã rà với vị trí trên; không thấy thiếu core source nào sau khi tách rõ phụ lục v3. Các mâu thuẫn nguồn còn mở được giải thích bên cạnh nhận định, không được đánh dấu đã giải quyết.

## Cần đối chiếu/sửa trước thuyết trình

1. ETTm15phút theoB.1v3/code; Bảng1PDF in5phút. Ghi rõ là đối chiếu, không trích sai bảng.
2. Hình3captionT192/lờivănT336; tránh khẳng định horizon hình cho đến có cấu hình gốc.
3. 35/36là đếm MSEin, best từng họ; giữ ngoại lệILI24 và cảnh báo hai cặp Pyraformer bất nhất.
4. IMP48%ILI24 soFEDformer, không sobestTransformer; giảmMSE không là tăngaccuracy theo điểm phần trăm.
5. Look-back mặc định khác họ, nguồn một số cột lấy từ FEDformer; không nói tám mô hình cùng chạy lại mọi điều kiện.
6. Hình4 giữT720,đổiL;xu hướng không là mọi đường/mọi dataset đều đơn điệu.

Không có kết quả tái lập mới, không có phản biện con người, không có chứng nhận không-retraction toàn diện ngoài phạm vi record/APIs truy được. Citation script exit1 không bị báo thànhpass. Phần này công khai những kiểm tra đã làm và điều chưa biết.
