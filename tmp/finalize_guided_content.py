from pathlib import Path
import re,json,hashlib
R=Path('docs/research/ltsf-linear-learning');p=R/'huong-dan-hoc.md';s=p.read_text(encoding='utf8')
def insert_source(id,text):
 global s
 start=s.index(f'id="{id}"')
 at=s.index('**Nguồn:**',start);end=s.index('\n',at)
 if text not in s[at:end+len(text)+20]:s=s[:end]+'\n\n'+text+s[end:]
main='../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf'
supp='../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf'
objects={'paper-dataset':('Bảng 1',4),'paper-quantitative':('Bảng 2',4),'paper-long-input':('Hình 4',6),'paper-order':('Bảng 5',7),'paper-embedding-ablation':('Bảng 6',7),'paper-data-size':('Bảng 7',7),'paper-efficiency':('Bảng 8',7),'paper-decoders':('Hình 1',3),'paper-linear':('Hình 2 và công thức không đánh số',3),'paper-close-far':('Bảng 3',5),'paper-simplification':('Bảng 4',6),'paper-qualitative':('Hình 3',5)}
for id,(label,page) in objects.items():insert_source(id,f'**Đối tượng nguồn liên quan:** [{label}, PDF trang {page}]({main}#page={page}). Vị trí hình/bảng do dàn trang có thể khác trang mở đầu đoạn; đọc nó cùng lập luận của cụm này.')
for id,label,page in [('app-c1','Bảng 9',11),('app-d1','Hình 5',11),('app-c2','Hình 6',12),('app-d3','Hình 7',13)]:insert_source(id,f'**Đối tượng nguồn bổ sung:** [{label}, PDF arXiv v3 trang {page}]({supp}#page={page}); không nằm trong PDF AAAI 8 trang.')
insert_source('paper-preliminaries','**Dấu nhận diện trong PDF:** “For time series containing C variates” — trang 2, cột trái. Đoạn này định nghĩa ký hiệu trước khi phân biệt IMS và DMS.')
insert_source('paper-transformers','**Dấu nhận diện đoạn mở:** “Transformer-based models” — trang 2, cột phải. Tác giả nối thành công ở miền khác với các thiết kế cần kiểm tra trên chuỗi thời gian.')
# Include the Transformer-wave paragraph without inventing another formal heading.
token='id="paper-intro-attention"'
at=s.index('<section',s.index('id="paper-intro-context"')+1)
wave='''**Cụm nối tiếp trong Introduction — “Transformer (Vaswani et al. 2017)”** (trang 1, bắt đầu ở cuối cột trái rồi tiếp sang đầu cột phải). Tác giả nhắc thành công ở ngôn ngữ, giọng nói và thị giác, sau đó liệt kê các biến thể được đưa sang dự báo chuỗi thời gian. Làn sóng này giải thích vì sao câu hỏi của bài đáng đặt, nhưng thành công ở miền khác chưa phải bằng chứng dự báo số tốt hơn một đối chứng phù hợp.

Đoạn này chuẩn bị cho câu hỏi về thứ tự: dữ liệu số theo thời gian có cấu trúc khác token ngôn ngữ. Vì vậy đoạn attention tiếp theo là một động cơ nghiên cứu cần kiểm tra, không phải kết luận đã được chứng minh chỉ bằng phép so sánh với NLP.

'''
if 'Cụm nối tiếp trong Introduction' not in s:s=s[:at]+wave+s[at:]
# The source has container headings B/D, not standalone body paragraphs under them.
for id,first in [('app-b','B.1. Data Descriptions'),('app-d','D.1. Motivation of NLinear')]:insert_source(id,f'**Lưu ý cấu trúc v3:** mục cha này không có đoạn thân riêng trước {first}. Cụm từ mở đầu được dẫn ở đây thuộc tiểu mục đầu tiên, không phải đoạn do tác giả viết dưới mục cha.')
if 'hàng ILI lại ghi' not in s:
 at=s.index('id="app-d3"');end=s.index('**Cần nắm trước khi đi tiếp:**',at)
 note='''**Cần đối chiếu thêm trong nguồn v3:** lời văn D.3 nói cố định L=96, nhưng hàng ILI trong Hình 7 lại ghi `In36`. Chưa có artifact xác định cấu hình đúng của hàng đó; không diễn giải nó như đã xác minh dùng L=96. Giữ nguyên ảnh và cả hai chỉ dẫn nguồn thay vì tự sửa nhãn.

'''
 s=s[:end]+note+s[end:]
s=s.replace('Nguồn bổ sung v3: Bảng 9 đơn biến và Hình 5 phân phối train/test','Nguồn bổ sung v3: Bảng 9, kết quả dự báo đơn biến')
s=s.replace('phần dưới là histogram ở các kênh chọn.','Histogram ở các kênh chọn được đặt tại [D.1](#app-d1), nơi tác giả dùng nó để giải thích động cơ NLinear.')
s=s.replace('Hình 5 ở ảnh Bảng 9/Hình 5','Hình 5 trong nguồn arXiv v3')
s=s.replace('10–11–13','10, 11, 13').replace('10–11–12','10, 11, 12')
# Five explicit orientation checks instead of a count that referred to combined questions.
a=s.index('Sau lượt này cần tự trả lời năm câu');b=s.index('[Bắt đầu Lượt 2 từ Abstract',a)
questions=[
 ('Câu hỏi nghiên cứu là gì?','Các Transformer LTSF đang xét có thật sự hiệu quả hơn một đối chứng đơn giản khi cùng dùng dự báo trực tiếp nhiều bước không? Xem [Introduction](#paper-intro-dms).'),
 ('Tác giả đề xuất đối chứng nào?','Họ LTSF-Linear: Linear, DLinear và NLinear; mỗi mô hình tạo cả đoạn tương lai trực tiếp. Xem [Baseline](#paper-baseline).'),
 ('Bằng chứng mạnh nhất nằm ở đâu?','[Bảng 2](#paper-quantitative) tổng hợp 9 bộ dữ liệu × 4 horizon. Các phép chẩn đoán và chi phí trả lời câu hỏi khác, không thay thế bảng tổng hợp.'),
 ('Kết luận nào cần thận trọng?','Không suy ra mọi Linear đều thắng hoặc mọi Transformer hiện nay đều kém. Phép đếm 35/36 dựa trên MSE in, có ngoại lệ và các ô Pyraformer đáng nghi; xem [cách đọc bảng](#paper-quantitative).'),
 ('Những chỗ nào cần quay lại đọc kỹ?','[Preliminaries](#paper-preliminaries) cho L,T,C và IMS/DMS; [Baseline](#paper-baseline) cho luồng tính; [Experimental Settings](#paper-settings) cho giao thức; [More Analyses](#paper-analyses) cho phạm vi diễn giải.')]
qtext='Sau lượt này, thử trả lời năm câu dưới đây. Các liên kết dẫn tới cùng một bản giải thích sâu, không tạo tài liệu lặp.\n\n'
for q,a_ in questions:qtext+='<details class="self-check"><summary>'+q+'</summary>\n\n'+a_+'\n\n</details>\n\n'
s=s[:a]+qtext+s[b:]
# Minor prose spacing; no transformations of math or original English headings.
s=s.replace(' ](','](').replace('arXiv v3ngày','arXiv v3 ngày').replace('theo best từng họ','theo mô hình tốt nhất của mỗi họ')
p.write_text(s,encoding='utf8')
# The migration generator is intentionally not a routine build step after editorial polishing.
(R/'evidence/content-revision.json').write_text(json.dumps({'source':'existing teaching material + verified paragraph/tree locators','sourcePdfUnchanged':True,'migrationScript':'revise-guide.py (one-time migration; canonical edited source is huong-dan-hoc.md)','currentMarkdownSha256':hashlib.sha256(s.encode()).hexdigest(),'orientationQuestions':5,'objectsLinkedAtArgumentLocations':len(objects)+4,'languageReview':'Automatic word-spacing proposals followed by manual review of new explanations, labels, transitions and source-specific corrections; English headings, source quotes and math retained.'},ensure_ascii=False,indent=2),encoding='utf8')
print('Updated source-specific locators and five orientation checks;',len(s),'characters')
