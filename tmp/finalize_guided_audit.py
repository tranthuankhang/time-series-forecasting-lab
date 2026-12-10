from pathlib import Path
import subprocess,json,hashlib,re
R=Path('docs/research/ltsf-linear-learning')
script=Path('.agents/skills/academic-research-suite/ars/scripts/pdf_read_preflight.py')
pdf=Path('tmp/arxiv/2205.13504v3/arxiv-v3.pdf')
done=subprocess.run(['python',str(script),str(pdf)],capture_output=True,text=True,encoding='utf8')
if done.returncode or not done.stdout.strip():raise RuntimeError(done.stderr)
receipt=json.loads(done.stdout)
(R/'evidence/arxiv-pdf-preflight.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf8')
print('arXiv page-anchor structural preflight:',receipt.get('verdict'))
p=R/'evidence/reuse-audit.md';s=p.read_text(encoding='utf8')
prefix='**Phạm vi ghi chú:** báo cáo dưới đây ghi bước tái kiểm tra nguồn phụ lục trong lần sửa. Nội dung chính và HTML cũng đã được sửa ở các bước khác; xem `verification.md` để biết toàn bộ lần cập nhật.\n\n'
if '**Phạm vi ghi chú:**' not in s:s=s.replace('\n\n','\n\n'+prefix,1)
s+='\n## Bổ sung khi hoàn tất điều hướng PDF\n\nLần hoàn tất đã chạy structural preflight cho PDF arXiv v3 vì biên nhận này chưa có trước đó và nay có liên kết trang trực tiếp: xem `arxiv-pdf-preflight.json`. Không chạy lại preflight PDF AAAI vì hash không đổi. Không tải mới nguồn hay tra DOI lại.\n'
p.write_text(s,encoding='utf8')
p=R/'evidence/source-version.md';s=p.read_text(encoding='utf8')
if 'hàng ILI ghi' not in s:s+='\n## Đối chiếu bổ sung khi dựng bản đọc có hướng dẫn\n\nD.3 v3 nói L=96 cho heatmap, nhưng hàng ILI ở Hình7 trang13 ghi In36. Giữ cả hai chỉ dẫn và không tự khẳng định cấu hình đúng của hàng ILI. Bảng9 vàHình5 nằm cùng trang vật lý11 nhưng thuộc lập luận C.1 vàD.1 riêng; hai ảnh đã được tách để đặt đúng vị trí đọc.\n'
p.write_text(s,encoding='utf8')
p=R/'evidence/content-revision.json';j=json.loads(p.read_text(encoding='utf8'))
j['currentMarkdownSha256']=hashlib.sha256((R/'huong-dan-hoc.md').read_bytes()).hexdigest()
j['mathUnchangedByProseRevision']=True
j['remainingKnownAccessLimits']=['No experimental reproduction','No independent human learner evaluation','Citation index lookup limit for Pyraformer retained from prior source audit']
p.write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf8')
verification='''# Kiểm tra bản đọc theo cấu trúc gốc — lần sửa hoàn tất

Ngày: 10/12/2026, Asia/Bangkok. Đây là sửa và kiểm tra tài liệu học hiện có, không phải một lần huấn luyện hay tái lập benchmark. Bản trước được giữ ở `backups/before-guided-reading/`, gồm HTML, ba Markdown chính, bibliography, renderer và evidence trước khi thay đổi đáng kể. File slide gốc không bị sửa.

## Cấu trúc và hai lượt đọc

- Trích lại cây từ typography và luồng đọc hai cột của PDF thật: **12 heading chính/thứ cấp**, tất cả không đánh số. Ba mục con chính thức của Experiments được giữ nguyên cấp và thứ tự. Nhãn đầu đoạn/bullet/câu hỏi không bị giả làm đề mục của tác giả.
- Mục lục giữ tiếng Anh, kèm tiếng Việt; có **50 điểm đọc** gồm mục gốc, cụm đoạn và 11 heading của phụ lục v3. Mã `paper-...`/`app-...` được nói rõ là mã tài liệu học.
- Lượt 1 là lộ trình định hướng riêng, liên kết đến cùng nội dung sâu: Title/Abstract → Conclusion → bằng chứng then chốt → Introduction. Có năm câu tự kiểm cụ thể. Nó không bị trình bày như thứ tự paper.
- Lượt 2 đi Abstract → References theo nguồn, sau đó tới khu **Phụ lục bổ sung — arXiv:2205.13504v3**. Heading A–D và các tiểu mục lấy từ PDF/LaTeX của v3, không tự gán cho bản AAAI.
- Mỗi mục/cụm có “Đang đọc”, trang PDF, dấu nhận diện và giải thích vai trò trước–sau. Nền tảng/ví dụ/suy luận được chuyển vào chỗ cần dùng, không còn thay cây paper bằng chương chủ đề. Bảng1/2 ởtr4, Hình4 ởtr6 và các hình/bảng v3 có liên kết trang riêng để giữ vị trí float khác với đoạn văn.

## Áp dụng và tái sử dụng skill

| Skill | Bước thực chất trong lần sửa | Phần tái sử dụng có căn cứ |
|---|---|---|
| paper-reading | Deep protocol, reading-modes và quality gates; tái cấu trúc theo paper; kiểm hai lượt và walkthrough thực tế | Phép giải thích sâu, ví dụ, math và hình cũ còn đúng |
| academic-research-suite | Tiếp tục deep-research ở phạm vi đọc/kiểm một paper đã xác định, kiểm sự nối lập luận và giới hạn | Không mở intake đề tài mới, manuscript pipeline, screening hay PRISMA |
| read-arxiv-paper | Đối chiếu main→sections→supp, heading và trang phụ lục v3 đã có; tách bảng/hình float | Cùng LaTeX/PDFv3, hash khớp; không tải lại |
| formula-derivation | Giữ đối tượng dự báo/giả định, đặt suy diễn cạnh Baseline; kiểm math không đổi khi sửa câu chữ | Linear/NLinear/DLinear, padding, affine, shift, gradient, MAE/MSE và ví dụ đã đối chiếu |
| scientific-critical-thinking | Giữ comparator/protocol/metric/ngoại lệ bên cạnh từng phép thử; tách giả thuyết, kết quả và diễn giải | Các cảnh báo không suy rộng, look-back khác và nguồn cột Bảng2 |
| paper-card | Ràng buộc lại theo hash nguồn; không đổi claim/quote/số của19card đã kiểm | `card-check.json`, `review-verdicts.json`, `review-merged-check.json`:19accepted từ lượt trước; không giả là review mới |
| literature-review | Giữ nhóm nền nhỏ theo cơ chế tại References, chỉ dẫn nên đọc gì khi còn vướng | Nhật ký tìm nguồn cũ; không mở tổng quan hệ thống mới |
| citation-management | Kiểm bibliography và nguồn metadata hiện có phù hợp các liên hệ mới | 8entry không đổi; không thêm nguồn hay chạy lại mọi truy vấn |
| citation-verification | Giữ đúng phân biệt phiên bản/nhận định và giới hạn index; không coi DOI là chứng minh claim | Verifier trước exit1 vì Pyraformer không tìm qua index, có đối chiếu nguồn gốc riêng; không sửa log thànhpass |

Nguồn Scientific Agent Skills tiếp tục được ghi nhận cho quy trình, không phải bằng chứng hiệu quả dự báo. Các bước có trợ lý AI hỗ trợ; phản biện card ở lượt trước là phiên khác cùng họ mô hình, không phải con người hay cross-model validation mới.

## Nội dung và số liệu

- Hash PDF AAAI và v3 khớp hồ sơ cũ. Preflight AAAI cấu trúc8tr được dùng lại; preflight arXiv15tr chạy bổ sung lần này, xem `arxiv-pdf-preflight.json`. Phạm vi là cấu trúc, không chứng nhận các con số đúng.
- `paragraph-guide-check.json`:30opening thật tìm thấy đúng trang sau chuẩn hóa khoảng trắng. `appendix-structure-check.json`:11heading/opening và22hỏi đáp phụ lục đã đối chiếu. Các opening là mốc tìm đoạn, không sao chép toàn văn.
- `check-learning.py` chạy lại sau sửa: đúng10tên/thứ tựslide, đủ10nhãn PHỤC VỤSLIDE, ví dụ[7,10]/[22/3,34/3], tham số32352/64704/139680, bảng36hàng và35strictwins theo ôMSEin.
- Công thức không bị thay đổi bởi bước sửa câu chữ; giữ nhãn Ví dụ giảng dạy/Diễn giải từ code/Suy luận bổ sung. PDF chính không đánh số phương trình; không gán Eq.(1)…cho tác giả.
- Giữ cảnh báo ETTm5/15phút, Hình3T192/336, Bảng5AverageDrop vàhai cặpPyraformerMSE/MAE không nhất quán nếu cùng support. Bổ sung cảnh báo Fig7v3: lờiL96 nhưng hàngILIghiIn36. Không đoán số thay thế.
- Đã xem ảnh cắt7bảng gốc: giữ header, tất cả hàng vàcaption/chú thích. Bảng2 dùng CSV đầy đủ tại đúng Quantitative results. Hình/table9 vàhistogram5v3 được tách về C.1/D.1 thay vì đặt chung sai câu hỏi.
- Rà câu chữ mới, các đoạn khó và24câu tự kiểm cấp mục; sửa từ dính và đơn vị. Dấu nhận diện/cấp mục tiếng Anh, mãneo, số liệu vàmath được giữ. Không coi kiểm tra chính tả tự động là đánh giá khả năng hiểu.

## Kiểm tra HTML thực tế

Các lệnh tái chạy được: `node build-html.cjs`, `node evidence/check-html.cjs`, `node evidence/check-guided-routes.cjs`, `python evidence/check-learning.py`. Báo cáo JSON và screenshot đi cùng evidence.

- Chrome headless/Playwright, offline, chạy cảJavaScript bật/tắt; không requestHTTP/HTTPS, không pageerror. Hình/font/math nhúng trongHTML; tài liệu không phụ thuộc script để đọc.
- Đối chiếu trực tiếp với cây nguồn:12headingAAAI và11headingv3 đúng tên/cấp/cha/thứtự; mọi điểm đọc có nội dung, không chỉheading. Mọi anchor nội bộ cóđích, khôngtrùngid. Bảng2 chỉnhúngmộtlần.
- Mở mọi disclosure rồi đo320,360,390,1280px: khôngtrànngangtrang; khung côngthức/bảng tiếp cận được. Kiểm chuộtmở,Enterđóng,Space mởđápán chạy thực tế.
- Đi thử5điểm củaLượt1; bấm liên tiếp nútTiếp qua23headingnguồn kể cảphụlụcriêng; đi từcả10slidevềphầnpaper cần học.
- Kiểm tất cảlinkPDFcục bộ: filetồn tại, pagefragmenttrongphạmvi8/15tr. Bấm thật mởPDFchínhtr1,tr4vàv3tr13;URLfilevà`#page`khớp. Đây khôngphải xácnhậnvisualzoom của mọi PDFviewer.
- Thanhvịtrícậpnhật khi đọcnguồn, chọnmục vàkhi chuyểnquaLượt1/phầnslide/đốichiếu. Ởphầnhỗtrợkhônggiảđangđọcmộtmụcpaper;linkPDFtựẩn. Cóđiềuhướngtĩnhtrước/saukhiscripttắt.
- Đãxemscreenshotđịnhhướng,methoddesktop/mobilevàslides;calloutslidekhôngbịCSSsidebarghim/cắt. NútTiếpởlốivàomụcchađểkhôngquayvònglạitiểumụcđãđọcxong.

## Rà độ sâu — nhận định biên tập của AI

| Chiều rubric | Mức | Vị trí chứng minh khả năng dựng lại lập luận |
|---|---:|---|
| Định hướng toàn bài |3|Lượt1,Introduction6cụm,ExperimentalSettings→Comparison→Analyses vàConclusion|
| Lý do thiết kế |3|IntroDMSconfound,Baseline mởđầu,Linear/DLinear/NLinear cómụcđích vàđánhđổirõ|
| Cơ chế/toán |3|Preliminariesvà3cụmBaseline:shape,trừ/cộngmốc,padding,tínhhai nhánh,đẳngthứcbổsungvàgiớihạn|
| Diễn giải bằng chứng |3|Quantitative,Qualitative,bảycâuhỏiAnalyses:setup,metric,quan sát,âm tính,phạmvikếtluận|
| Đọc độc lập |3|Kiến thức,ví dụ,hình/bảng,đápán vàlời thoại cótrongHTML;hai lượt vàbảnđồslidehoạt độngoffline|

Các mức trên là tự rà biên tập có vị trí kiểm tra, không là kết quả nghiên cứu người học hoặc chứng nhận khoa học. Câu hỏi nguồn còn mở vẫn được giữ cạnh nhận định; không gọi chúng đã được giải quyết.

## Điều chưa làm hoặc chưa biết

Không chạy lại huấn luyện, không có đánh giá người học độc lập, không có predictions/artifact để sửa các ô sai hoặc cấu hình hình gốc. Giới hạn truy nguồn/citation trước vẫn công khai. Thư mụcbackup cho phép xem trước–sau; Markdown hiện tại là nguồn biên tập chuẩn, `revise-guide.py` chỉ là script chuyển cấu trúc một lần, không cần chạy lại khi sửa chữ.
'''
(R/'evidence/verification.md').write_text(verification,encoding='utf8')
print('Wrote current verification and source-audit boundaries')
