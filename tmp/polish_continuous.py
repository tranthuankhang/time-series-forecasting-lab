from pathlib import Path
import re
root=Path('docs/research/ltsf-linear-learning')
p=root/'huong-dan-hoc.md'
s=p.read_text(encoding='utf8')
fixes={
'hữuích':'hữu ích','cóích':'có ích','vàước lượng':'và ước lượng',
'scale r train':'bộ chuẩn hóa được khớp trên train',
'split/scale rđược':'cách chia tập và chuẩn hóa được',
'câu hỏi → phép thử → kết quả → nghiên cứu chẩn đoán là lời hứa của bài.':'Mạch của bài là câu hỏi → phép thử → kết quả → các thí nghiệm tìm hiểu nguyên nhân.',
'thử 9 benchmark và báo cáo vượt Transformer. Đây là kết quả được tác giả **tuyên bố** trong tóm tắt; đọc Bảng 2 để kiểm và giữ ngoại lệ thay vì cho Abstract quyền ghi đè số bảng.':'thử trên 9 bộ dữ liệu chuẩn và báo cáo kết quả tốt hơn các mô hình Transformer được so sánh. Đây là kết quả tác giả **tuyên bố** trong tóm tắt; Bảng 2 sẽ cho thấy cụ thể mô hình nào thắng ở từng cấu hình và các ngoại lệ cần giữ lại.',
'Đọc ba bullet như ba nghĩa vụ bằng chứng:':'Ba ý đóng góp tương ứng với ba điều cần kiểm chứng:',
'Bốn cụm dưới đây là nhãn đoạn thật trong nguồn. ':'',
'Theo đúng ba nhãn đoạn Dataset → Evaluation metric → Compared methods:':'Phần này đi theo Dataset → Evaluation metric → Compared methods:',
'Tên tiếng Anh là tên nguồn; mã neo là mã tài liệu học. Slide 2 không có đoạn kỹ thuật nguồn tương ứng.':'Slide 2 giới thiệu thành viên nhóm, nên không có đoạn kỹ thuật tương ứng trong bài báo.',
'[D.1 ]':'[D.1]',
}
for a,b in fixes.items():s=s.replace(a,b)
s=re.sub(r'^\*\*Nguồn/giới hạn cuối tài liệu:\*\*.*\n?','',s,flags=re.M)
s=s.replace('.…” **đến**','…” **đến**')
s=re.sub(r'\n{4,}','\n\n\n',s)
p.write_text(s,encoding='utf8')
p=root/'build-html.cjs';s=p.read_text(encoding='utf8')
start=s.index(' const slideText=');end=s.index(' // Exact transcribed table:',start)
s=s[:start]+" let htmlMain=marked.parse(mainText);\n"+s[end:]
s=re.sub(r' let slideNav=.*?\n','',s)
s=s.replace("${e.kind==='paragraph'?'Mốc đoạn · ':''}${e.kind==='paragraph'&&e.vi===e.original?'không phải đề mục đánh số':esc(e.vi)}","${esc(e.vi)}")
s=s.replace('manifest hierarchy; progressive current-location JS; all reading content and static navigation usable without scripts','continuous paper-order reading; formal headings in collapsed TOC; compact bold slide notes; no scripts required')
p.write_text(s,encoding='utf8')
p=root/'evidence/check-learning.py';s=p.read_text(encoding='utf8');s=s.replace("assert '🎤 PHỤC VỤ SLIDE '+n+' —' in main", "assert 'class=\"presenter-note\" id=\"slide-'+n+'\"' in main")
p.write_text(s,encoding='utf8')
