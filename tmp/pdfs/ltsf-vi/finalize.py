from pathlib import Path
import re,json,hashlib,subprocess,shutil,zipfile,unicodedata
import pymupdf as f
base=Path(__file__).parent;run=Path((base/'run-path.txt').read_text(encoding='utf8'));pdf=Path((base/'latest-pdf.txt').read_text(encoding='utf8'))
source=Path('docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')
audit={'source_alignment':{},'vietnamese_editing':{},'technical':{}}
# Locale suggestions conflict with the explicit requirement to preserve original numbers.
for i in range(1,4):
    p=run/f'output_chunk{i:04}.md';s=p.read_text(encoding='utf8')
    directive='<!-- vlc-disable: NUM001, NUM003, LAW001 -->\n'
    if not s.startswith(directive):p.write_text(directive+s,encoding='utf8')
    src=(run/f'chunk{i:04}.md').read_text(encoding='utf8')
    before=re.findall(r'<!--\s*([^>]+?)\s*-->',src)
    after=re.findall(r'<!--\s*([^>]+?)\s*-->',s)
    audit['source_alignment'][f'chunk{i:04}']={'source_markers':len(before),'translation_markers':len(after),'all_source_markers_retained':set(before)<=set(after),'source_images':re.findall(r'assets/\w+\.png',src),'translated_images':re.findall(r'assets/\w+\.png',s),'nfc':s==unicodedata.normalize('NFC',s)}
    assert set(before)<=set(after),(i,set(before)-set(after))
    assert re.findall(r'assets/\w+\.png',src)==re.findall(r'assets/\w+\.png',s)
    meta=json.loads((run/f'output_chunk{i:04}.meta.json').read_text(encoding='utf8'))
    assert meta['schema_version']==1 and 'chunk_id' not in meta
    for key in ['new_entities','alias_hypotheses','attribute_hypotheses','conflicts']:assert all(isinstance(x,dict) for x in meta[key])
    assert all(isinstance(x,str) for x in meta['used_term_sources'])
raw=subprocess.run(['python','-X','utf8','.agents/skills/academic-research-suite/ars/scripts/pdf_read_preflight.py',str(source)],capture_output=True,text=True,encoding='utf8')
(run/'source-structural-preflight.json').write_text(raw.stdout,encoding='utf8')
assert json.loads(raw.stdout)['verdict']=='PASS'
args=['python','-X','utf8','.agents/skills/vietnamese-tech-writing/scripts/validate_copy.py']+[str(run/f'output_chunk{i:04}.md') for i in range(1,4)]+['--register','eng-impersonal','--json']
lint=subprocess.run(args,capture_output=True,text=True,encoding='utf8')
(run/'vietnamese-lint.json').write_text(lint.stdout,encoding='utf8')
result=json.loads(lint.stdout);assert result['errors']==0,result
audit['vietnamese_editing']={'validator':result,'scoped_exceptions':['NUM001 and NUM003: original numerical formatting explicitly preserved by user request','LAW001: faithful translation of scientific claims and table rankings, not advertising'],'review':'Separate source fidelity and Vietnamese editorial passes by each chunk translator, followed by parent comparison, terminology review, sentence joining and visual inspection.'}
d=f.open(pdf);fonts={x[0]:x for p in d for x in p.get_fonts()}
font_report=[{'name':x[3],'embedded_bytes':len(d.extract_font(x[0])[3])} for x in fonts.values()]
assert all(x['embedded_bytes']>0 for x in font_report)
original=f.open(source)
orig_ref=original[7].get_text().replace('References','').replace('11128','')
new_ref=f.open(run/'assets'/'references.pdf')[0].get_text()
normalize=lambda s:re.sub(r'\s+','',s)
assert normalize(orig_ref)==normalize(new_ref),'References changed'
technical=json.loads((run/'technical-check.json').read_text(encoding='utf8'))
assert all(a['numeric_sequence_exact'] for a in technical['assets'])
assert len(technical['assets'])==12 and technical['replacement_characters']==0 and not technical['raw_tex']
audit['technical']={'pages':len(d),'font_report':font_report,'all_fonts_embedded':True,'reference_entries_exact':True,'asset_numeric_tokens_exact':sum(a['source_numeric_tokens'] for a in technical['assets']),'all_12_asset_numeric_sequences_exact':True,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'final_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()}
(run/'verification-report.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
# Refresh custom state after parent editorial changes; no pipeline-state claim.
state={'workflow':'native Windows PDF fallback','translate_book_pipeline_executed':False,'chunks':[]}
for i in range(1,4):
    p=run/f'output_chunk{i:04}.md';mp=run/f'output_chunk{i:04}.meta.json'
    state['chunks'].append({'id':f'chunk{i:04}','translation_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'meta_sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),'status':'complete; source and Vietnamese passes finished','observations':json.loads(mp.read_text(encoding='utf8'))})
(run/'translation-state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf8')
shutil.copy2(base/'build_pdf.py',run/'build_pdf.py')
readme='''# Nguồn bản dịch học thuật tiếng Việt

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
'''
(run/'README.md').write_text(readme,encoding='utf8')
print(json.dumps({'pages':len(d),'numeric_tokens':audit['technical']['asset_numeric_tokens_exact'],'fonts_embedded':True,'references_exact':True,'lint_errors':result['errors'],'coverage':audit['source_alignment']},ensure_ascii=False))
