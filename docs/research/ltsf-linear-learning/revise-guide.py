"""Reorganize verified teaching material around the actual, unnumbered PDF tree.
The immutable before-guided-reading backup is the source of reused explanations.
Run after paper-structure/paragraph-guide/appendix-structure have been written.
"""
from pathlib import Path
import re,json,html,hashlib
R=Path(__file__).resolve().parent
B=R/'backups/before-guided-reading'
old=(B/'huong-dan-hoc.md').read_text(encoding='utf8')
parts=re.split(r'^## (\d+)\. ([^\n]+)\n',old,flags=re.M)
chap={int(parts[i]):parts[i+2].strip() for i in range(1,len(parts),3)}
titles={int(n):t for n,t in re.findall(r'^### Slide (\d+) · (.+)$',(R.parents[2]/'presentation/noi-dung-slide.md').read_text(encoding='utf8'),re.M) if int(n)<=10}
structure=json.loads((R/'evidence/paper-structure.json').read_text(encoding='utf8'))
guide=json.loads((R/'evidence/paragraph-guide.json').read_text(encoding='utf8'))
appendix=json.loads((R/'evidence/appendix-structure.json').read_text(encoding='utf8'))
def items(obj):
 if isinstance(obj,list):return obj
 for k in ('entries','units','sections','paragraphs','headings','items'):
  if k in obj:return obj[k]
 raise ValueError(list(obj))
G={x['id']:x for x in items(guide)}
A={x['id']:x for x in items(appendix)}
def clean(s):
 s=re.sub(r'^>[^\n]*(?:\n>[^\n]*)*\n?', '',s,flags=re.M) if False else s
 s=re.sub(r'^> \*\*🎤[\s\S]*?(?=\n\n[^>]|\Z)','',s,flags=re.M)
 s=s.replace('🎤 LIÊN QUAN SLIDE','🎤 PHỤC VỤ SLIDE')
 # Remove obsolete chapter navigation; retain verified explanations and examples.
 links={1:'paper-abstract',2:'paper-introduction',3:'paper-preliminaries',4:'paper-transformers',5:'paper-linear',6:'paper-linear',7:'paper-nlinear',8:'paper-dlinear',9:'paper-dlinear',10:'paper-baseline',11:'paper-dataset',12:'paper-metrics',13:'paper-quantitative',14:'paper-long-input',15:'paper-analyses',16:'paper-efficiency',17:'paper-future-work',18:'slide-1',19:'paper-preliminaries',20:'thuat-ngu',21:'paper-references',22:'phu-luc-bo-sung',23:'paper-references'}
 def back(m):
  n=int(m.group(1));return '[phần giải thích tương ứng](#'+links.get(n,'paper-baseline')+')'
 s=re.sub(r'[Cc]hương\s*(\d+)(?:[–-]\d+)?',back,s)
 s=re.sub(r'^#{3,6} (.+)$',r'##### Kiến thức mở rộng — \1',s,flags=re.M)
 return s.strip()
def before(s,token):return s.split(token,1)[0].strip()
def between(s,start,end=None):
 q=s.split(start,1)[1]
 return q.split(end,1)[0].strip() if end else q.strip()
def sub(ch,heading,end=None):return clean(between(chap[ch],heading,end))
def qa(q,a):return f'<details class="self-check"><summary>{q}</summary>\n\n{a}\n\n</details>\n'
def callout(slide,understand,speech,point,emphasis,avoid,question,answer):
 return f'''<aside class="slide-callout" aria-label="Phục vụ slide {slide}">

**🎤 PHỤC VỤ SLIDE {slide} — {titles[slide]}**

**Cần hiểu:** {understand}

**Nên nói:** “{speech}”

**Chỉ hình/bảng:** {point} **Điểm nhấn:** {emphasis}

**Tránh nói quá:** {avoid}

**Có thể được hỏi:** {question} **Trả lời có căn cứ:** {answer}

[Mở hướng dẫn luyện nói slide {slide}](#slide-{slide}).

</aside>'''
calls={
1:callout(1,'Đây là câu hỏi thực nghiệm ở thời điểm công bố2023.','Bài báo kiểm tra lợi thế của Transformer bằng một đối chứng tuyến tính cũng dự báo trực tiếp nhiều bước.','Tên bài và thông tin tác giả ở trang1.','Đóng góp nằm ở cách kiểm tra và bằng chứng.','Không nói mọi Transformer hiện nay đều thua.','Tác giả muốn thay mọi mô hình bằng Linear?','Conclusion tr7 nói Linear là baseline và còn giới hạn dung lượng.'),
2:callout(2,'Phân công nhóm không là đóng góp trong paper.','Nhóm phân công phần phương pháp, thực nghiệm, dữ liệu mới và khả năng chạy lại như bảng thành viên.','Bốn hàng trong slide2; không có hình/bảng paper tương ứng.','Giới thiệu ngắn rồi chuyển bài toán.','Không gán công việc nhóm cho Zeng và cộng sự.','Hà Nội có phải benchmark gốc?','Không. Dataset tr5 và Bảng1 tr4 không có Hà Nội; đây là phần nhóm.'),
3:callout(3,'DMS và IMS là chiến lược đầu ra, không là tên kiến trúc.','Cùng dự báo cả đoạn tương lai trong một lần giúp kiểm tra lợi ích của kiến trúc, giảm sự lẫn với chiến lược dự báo.','Câu hỏi slide3; định nghĩa T tương lai tại Preliminaries tr2.','DMS không dùng dự báo bước trước làm đầu vào bước sau trong mô hình đang xét.','Không nói DMS loại mọi sai số.','DMS có luôn hơn IMS?','Preliminaries tr2 nêu đánh đổi: IMS có thể phù hợp khi dự báo một bước rất tốt và T nhỏ.'),
4:callout(4,'L là số mốc lịch sử,C số biến,T số mốc tương lai; nhãn dùng chấm, không cấp vào mô hình.','336 giờ là14ngày và96giờ là4ngày. Mỗi giờ có7số đo nên336×7đi vào,96×7đi ra.','Vạch chia lịch sử/nhãn,đường xanh rồi cam ở hìnhETTh2 của dự án.','Hình vẽ một kênh để dễ nhìn; tensor có7kênh.','Không gọi đường cam là dự báo.','336 có phải số mẫu học?','Không: đây là chiềuL của một mẫu theo Preliminaries; số cửa sổ phụ thuộc split vàL,T.'),
5:callout(5,'Linear chiếu thời gian;DLinear tách lịch sử rồi chiếu song song;NLinear trừ/cộng mốc cuối.','Ba mô hình khác ở cách xử lý lịch sử trước phép chiếu. Phần dư củaDLinear có thể chứa chu kỳ lẫn nhiễu.','Hình2:chấm dưới lênchấm trên;vớiDLinear chỉ hai nhánh song song;vớiNLinear chỉ mốc cuối.','Sharing không là trộn biến.','Không nói NLinear làz-score,hayresidual là mùa vụ thuần.','Có học tương quan chéo biến không?','PDFtr4 ghi dùng chung trọng số nhưng không mô hình hóa spatial correlations;codeindividual=False áp riêng từngkênh.'),
6:callout(6,'Cácbaseline dùng cơ chế khác nhau,không phải bản sao cùngattention.','Informer chọn truy vấn nổi bật;Autoformer tổng hợp theo độtrễ;FEDformer dùng miền tần số;Pyraformer dùng nhiều mức thời gian.','Hình1 đọc trái→phải,legend kiến trúc ở encoder/decoder.','LogTrans trong hình dùngIMS nhưng không có cộtBảng2AAAI.','Không nói mọiTransformer trongHình1đềuDMS hay đều xử lý giốngnhau.','Vì saoRepeat được đưavào?','Comparedmethods tr5 nêu persistence lặp giá trịcuối,không học,đểkiểm lợiíchcủa môhìnhphức tạp.'),
7:callout(7,'Phân biệt mốc với cửa sổ,tần suất vớihorizon.','Bảng gộp bốn bộETT thànhhai dòng;96bước tươngứng4ngày ởETTh nhưng1ngày ởETTm.','CộtGranularity,Timesteps,Variates củaBảng1tr4.','ETTm15phút theoB.1v3vàcode.','Không nóiBảng1gốc ghi15phút; nóin5phút.','Vìsao7dòng mà9bộ?','Hai dòngETT mỗidòng chứa2bộ,cộng5bộcònlại thành9.'),
8:callout(8,'Chuẩn hóafittrain,MAE/MSEtrungbình theo cửa sổ,horizon,kênh;L cóthểkhác.','Ta chia dữ liệu theo thời gian và dùng thống kêtrain để chuẩn hóa. MSE nhạy với lỗi lớn hơnMAE.','Vạch chia và độ lệch dọc trongHình3; không khẳng địnhTdo caption/lờivănmâu thuẫn.','Cùnghorizon không có nghĩa cùnglook-back.','Không nói tám mô hình cùng chạy lại mọi điều kiện.','Thôngtin lịch tươnglai cóleakage?','Giờ/thứđãbiếttrước khác sốđotươnglai;model không được đọcgroundtruth tươnglai như đặc trưng.'),
9:callout(9,'35/36là minMSE theo từnghọ từ cácôin;phầntrăm cần nêu mốc.','Mô hình tốt nhất tronghọLinear thắng ở35trên36hàngMSE côngbố. Traffic96giảm khoảng30%soFEDformer;ILI24làngoạilệtheosốin.','Bảng2tr4,ba cộttuyến tính và bốn cộtTransformer;ôPyraformerILI24.','Hai cặpPyraformer cóbấtnhấtMSE/MAE,nênkhông xác nhậnmọi ô thựcnghiệm.','Không nói mọiLinearđềuthắng hayaccuracytăng30điểmphầntrăm.','IMP48%ILI24soai?','SoFEDformer3.228vớiNLinear1.683giảm47.86%;soPyraformer1.420thìMSEcao hơn18.52%.'),
10:callout(10,'ĐổiL trong khi giữT720trênElectricity;không đọc dốcpixel như tốcđộ cải thiện mỗi giờ.','Ởđây luôn dự báo30ngày tiếp. Tácgiảchỉtănglịch sử từ1đến30ngày. Bađườngdấuthoi giảmnhìnchung.','CaptionT720,trụcL,trụcMSE,ba dấuthoi và tamgiácxanhđậmInformer ởHình4tr6.','Giới hạn một dataset và các cấu hình được kiểm.','Không nói mọiTransformerđềutăngđơnđiệu hayL dàiluôntốt.','Tănglook-backcóphảidựbáoxa hơn?','Không.Tlàđộdàitươnglai,đượcgiữcốđịnh;Lchỉlàlượnglịch sử.'),
}
# Reused material sliced at argument boundaries; no original topical chapters survive as main headings.
dms=clean(before(chap[4],'### Attention cần hiểu đến đâu'))
attn=clean(between(chap[4],'### Attention cần hiểu đến đâu','### Đọc Hình 1'))
baselines=clean(between(chap[4],'### Đọc Hình 1 và các mô hình đối chứng'))
fig3=clean(between(chap[14],'### Hình 3 là minh họa một chuỗi, không là toàn benchmark','### Hình 4'))
fig4=clean(between(chap[14],'### Hình 4 thay đổi lịch sử, giữ tương lai cố định'))
experiments={
 'close-far':sub(15,'### Bảng 3 — lịch sử gần và xa','### Bảng 4'),
 'simplification':sub(15,'### Bảng 4 — rút gọn Informer','### Bảng 5'),
 'order':sub(15,'### Bảng 5 — phá thứ tự thời gian','### Bảng 6'),
 'embedding-ablation':sub(15,'### Bảng 6 — bỏ positional và timestamp embedding','### Bảng 7'),
 'data-size':sub(15,'### Bảng 7 — cắt ngắn train'),
}
vi={'abstract':'Tóm tắt','introduction':'Mở đầu: từ thành công kiến trúc đến câu hỏi kiểm chứng','preliminaries':'Kiến thức chuẩn bị: phát biểu bài toán dự báo','transformers':'Các giải pháp LTSF dựa trên Transformer','baseline':'Một đối chứng đơn giản đến bất ngờ cho LTSF','experiments':'Thực nghiệm','settings':'Thiết lập thực nghiệm','comparison':'So sánh với Transformer','analyses':'Phân tích sâu các giải pháp Transformer','conclusion':'Kết luận và hướng tiếp theo','acknowledgments':'Lời cảm ơn','references':'Tài liệu tham khảo'}
extra={}
extra['preliminaries']=clean(chap[3])+'\n\n**Kiến thức nền tại đoạn IMS/DMS**\n\n'+dms+'\n\n'+calls[3]+'\n\n'+calls[4]
extra['decomposition']='''**Kiến thức nền ngay tại đoạn:** lấy trung bình trượt để giữ phần chậm rồi trừ khỏi chuỗi gốc. Autoformer đặt thao tác phân rã sau các khối; FEDformer còn trộn trend từ nhiều kích thướckernel. Tác giả đang giới thiệu một gợi ý cấu trúc được mượn lại cho DLinear, chưa trình bày DLinear tại đây. Phần còn lại được gọi seasonal trong mô tả nguồn nhưng phép trừ không chứng minh đó là mùa vụ thuần. Ví dụ và padding đầy đủ sẽ xuất hiện đúng tại [đoạn DLinear](#paper-dlinear); tránh học hai lần cùng phép tính.'''
extra['embedding']='''**Kiến thức nền:** positional encoding nói vị trí trong cửa sổ; temporal/timestamp encoding nói giờ,thứ,tháng hoặc ngữ cảnh lịch. Vịtrí1của hai cửa sổ có thể thuộc hai ngày khácnhau. Channel projection đổi vectorCbiến thành chiều biểu diễn; convolution có thể đưa ngữ cảnh cục bộ vào token. Đây là các nguồn thông tin khác nhau, nên ablation bỏ một loại không là bỏ toàn bộ thứtự. Câu hỏi của tácgiả là những thông tin thêm ấy có được mô hình khai thác đủ tốt không; [Bảng6](#paper-embedding-ablation) sẽ kiểm tra.'''
extra['attention']=attn+'\n\n**Nối lại đoạn gốc:** các mô hình giảm chi phí attention bằng sparse/multi-scale/low-rank hoặc miền tần số. XétL token,dot-product đầy đủ có ma trậnL×L; thay cơ chế có thể đổi cách chi phí tăng theoL. Điều đó chưa bảo đảm nhanh thực tế, sẽ được kiểm tại [Bảng8](#paper-efficiency).'
extra['decoders']=baselines+'\n\n'+calls[6]
extra['linear']=clean(chap[5])+'\n\n**Diễn giải từ code — độc lập kênh và sharing**\n\n'+clean(chap[6])
extra['dlinear']=clean(chap[8])+'\n\n**Suy luận bổ sung cạnh phương pháp — affine và tham số**\n\n'+clean(chap[9])
extra['nlinear']=clean(chap[7])+'\n\n'+calls[5]+'\n\n<details><summary>Kiểm toán suy diễn: giả định và loại phát biểu</summary>\n\n'+clean(chap[10])+'\n\n</details>'
extra['dataset']=clean(chap[11])+'\n\n![Bảng1 nguyên bản, trang4: thống kê dữ liệu; ETTm vẫn giữ5min nhưnguồn](assets/paper-table-1.png)\n\n'+calls[7]
extra['metrics']=clean(chap[12])+'\n\n'+calls[8]
extra['methods']='''**Đối chứng trong đoạn này:** bốn Transformer là FEDformer(Fourier),Autoformer,Informer,Pyraformer, cộng persistence **Closest Repeat**. Cộng ba môhìnhLinear thành8phươngpháp trongBảng2AAAI. Repeat lấy số cuối mỗi biến và phát lại cho cảT,hữu ích khi đoán thay đổi còn tệ hơn giữ nguyên; nó không cần optimizer. [Cơ chế bốn kiến trúc đã học ở phần trước](#paper-decoders). Việc tác giả chuyển từ chọnmetric sang chọncomparator nhắc rằng một điểmMSE không có ý nghĩa nếu không biết so với ai.'''
extra['quantitative']=clean(chap[13])+'\n\n<!-- FULL_TABLE_2 -->\n\n'+calls[9]
extra['qualitative']=fig3
extra['long-input']=fig4+'\n\n'+calls[10]
for key,body in experiments.items():
 number={'close-far':3,'simplification':4,'order':5,'embedding-ablation':6,'data-size':7}[key]
 extra[key]=body+f'\n\n![Bảng{number} gốc từPDF: giữcác hàng/cột,metric và chúthích để đối chiếu](assets/paper-table-{number}.png)'
extra['efficiency']=clean(chap[16])+'\n\n![Bảng8 nguyên bản: MACs,tham số,inference time,memory và điềukiện đo](assets/paper-table-8.png)'
extra['future-work']=clean(chap[17])+'\n\n**Chuyển sang phần nhóm khi thuyết trình**\n\n'+clean(chap[18])
extra['references']='''**Đọc References theo vai trò, không đọc nối tiếp như nội dung phương pháp.** Ởtrang8,ARIMA/GBRT/RNN/CNN cungcấp bối cảnh lịch sử;Vaswani cungcấp attention;Informer/Autoformer/FEDformer/Pyraformer cungcấp cơ chế đốichứng;Chevillon/Taieb cungcấp bối cảnh direct/recursive. Không phải mọi tài liệu trong danh mục đều có cột được đánhgiá trongBảng2.

**Nên đọc tiếp theo câu hỏi còn vướng:** chưa hiểuQ,K,V→đọc§3.2 củaAttentionIsAllYouNeed;chưa hiểutemporalbias→đọc mô tảAuto-CorrelationcủaAutoformer;thắc mắcFourier→đọc phần thiết kếFEDformer. Để theo paperZeng trước hết chỉ cần hiểu cơ chế vừa đủ so sánh ở [phần kiến trúc](#paper-transformers). Không cần biến đường học thành một giáo trình Transformer mới.

**Điểm metadata cần biết:** danh mụcZeng dùng dạngXu etal. choAutoformer, nhưng metadata proceedings chính thức cóHaixuWu đứngđầu. Danhmục dưới đây lấy theo bản ghi đã xác minh, không chép máy móc mọi trường từReferences củaZeng.\n\n'''+clean(chap[23])
extra['acknowledgments']='''Tác giả ghi nguồn hỗ trợ Alibaba Group và cảm ơn reviewer. Đây là thông tin bối cảnh tài trợ/đónggóp;không phải một thí nghiệm bổ sung,không xác nhận độc lập cáccon số. Đọc nhanh rồi chuyển References để nhận diện nền tảng và baseline.'''
intro_chunks={
 'intro-context':('Time series are ubiquitous',1,'trái','Bối cảnh và ứng dụng','Tác giả bắt đầu bằng việc đặt dự báo trong một chuỗi phát triển từ thống kê đến học sâu. Đoạn này làm người đọc chấp nhận đây là bài toán có nhu cầu thật trước khi hỏi kiến trúc nào cần thiết. Chưa có kết quả so sánh ở đây; tên ứng dụng là động cơ, không là chứng cứ Transformer tốt hay kém.'),
 'intro-attention':('The main working power',1,'phải','Lập luận về thứ tự','Sau khi nhắc thành công Transformer, tác giả chuyển sang sự khác biệt giữa quan hệ ngữ nghĩa và thay đổi số theo thời gian. Đây là lý do họ nghi ngờ self-attention có thể không phù hợp hoàn toàn vớiLTSF. Cần phân biệt giả thuyết của tác giả với một định lý: positional encoding và temporalbias có thể bảo toàn/khai thác thứtự; thínghiệm tiếp theo phải cho thấy mức độ hiệu quả.'),
 'intro-dms':('Moreover, while existing',1,'phải','Yếu tố chiến lược bị lẫn với kiến trúc','Đây là bước xoay quan trọng hơn một lời phê phánattention trừu tượng: trước đâyTransformer thường dùngDMS,baseline ngoàihọ có thể dùngIMS. Nếu chiến lược khác, không thể gán toàn lợi ích choTransformer. Đoạn này chuẩn bị cho việc xây baselineDMS rất đơn giản; Preliminaries ngay sauIntroduction sẽ định nghĩa hai chiến lược.'),
 'intro-hypothesis':('Not all time series are predictable',1,'phải,tiếp tr2trái','Giả thuyết và baseline kiểm chứng','Từ nhận xét không phải chuỗi nào cũng dự báo xa được,tác giả giả thuyết trend/periodicity là tín hiệu hữuích choLTSF. Vì một phép chiếu tuyến tính có thể khai thác mẫu thời gian,tác giả dùng nó làm phép thử tối thiểu. Lý do đặt nó sau phê bìnhgiao thức là để có một đối chứng cùngDMS,chứ không phải khẳng định thếgiới luôn tuyến tính.'),
 'intro-contributions':('To sum up, the contributions',2,'trái','Ba đóng góp được tuyên bố','Đọc ba bullet như ba nghĩa vụ bằngchứng:tácgiả đặt câu hỏi vềhiệu quảTransformer;đưa baseline và so sánh9benchmark;chẩnđoán thiết kế qua lịch sử,thứtự,embedding vàhiệuquả. Khi đọchếtbài,cần quay lại hỏi mỗi nghĩa vụ đã có phép thử gì và có bị kết luận quá mức không.'),
 'intro-scope':('With the above, we conclude',2,'trái','Giới hạn và bước chuyển','Đoạn chốtIntroduction nói ít nhất trên cácbenchmarkhiện có,tácgiả xem nănglựcTransformer đã đượcđánhgiáquácao;đồngthời nhấnLinear chỉ là baseline cho nghiên cứu tiếp. Giữ cảvếtháchthức vàvếgiới hạn để không biến tiêuđề thành địnhkiến. Bước tiếp theo cần khóa ngônngữL,T,CvàIMS/DMS trước khi bàn kiếntrúc.'),
}
entries=[];out=[]
def source_link(page,arxiv=False):return ('../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf' if arxiv else '../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')+'#page='+str(page)
def section_meta(id,original,translation,level,parent,pages,kind='heading',slides=None,arxiv=False,breadcrumb=None):
 e={'id':id,'original':original,'vi':translation,'level':level,'parent':parent,'pages':pages,'kind':kind,'source':'arXiv:2205.13504v3' if arxiv else 'PDF AAAI2023','pdfHref':source_link(pages[0],arxiv),'slides':slides or [],'breadcrumb':breadcrumb or original}
 entries.append(e);return e
def start(e,depth=None):
 out.append(f'<section class="paper-section reading-stop" id="{e["id"]}" data-paper-id="{e["id"]}">\n')
 if e['kind']=='paragraph':
  out.append(f'#### Mốc đọc đoạn — {e["original"]}\n\n*Đây là nhãn/đầu đoạn trong paper hoặc mốc chia cụm của tài liệu học, không phải mục đánh số của tác giả.*\n')
 else:out.append('#'*(depth or e['level']+1)+f' {e["original"]} — {e["vi"]}\n')
 pg='–'.join(map(str,e['pages'])) if len(e['pages'])>1 else str(e['pages'][0])
 out.append(f'**Đang đọc: {e["breadcrumb"]}**\n\n**Nguồn:** {e["source"]}, PDF trang{pg}. [Mở PDF đúng trang]({e["pdfHref"]}). Mã điều hướng của tài liệu học: `{e["id"]}`; mã này không phải số mục của tác giả.\n')
def finish(e,qa_pairs=None,takeaway=None,next_note=None,formal=False):
 if takeaway:out.append('\n**Cần nắm trước khi đi tiếp:** '+takeaway+'\n')
 if qa_pairs:
  out.append('\n**Dừng lại tự kiểm tra**\n')
  for pair in qa_pairs:out.append(qa(pair[0],pair[1]))
 if next_note:out.append('\n**Câu hỏi còn mở / nối tiếp:** '+next_note+'\n')
 if formal:out.append(f'\n<!-- PAPER_PREV_NEXT:{e["id"]} -->\n')
 out.append('\n</section>\n')
def field(entry,*keys,default=''):
 for k in keys:
  if k in entry:return entry[k]
 return default
def guide_for(id):
 if id in G:return G[id]
 return next((v for k,v in G.items() if k.endswith(id) or id.endswith(k)),{})
def source_narrative(g,opening=None):
 op=opening or field(g,'sourceOpening','opening','source_opening')
 if op:out.append('**Dấu nhận diện trong PDF:** “'+str(op)+'”. '+('Cột '+str(g['column'])+'.' if g.get('column') else '')+'\n')
 role=field(g,'role','classification')
 if role:out.append('**Vai trò trong lập luận:** '+str(role)+'\n')
 narrative=field(g,'narrative','narrativeVN','explanation','commentary')
 if isinstance(narrative,list):narrative='\n\n'.join(narrative)
 if isinstance(narrative,dict):narrative='\n\n'.join('**'+{'whyHere':'Vì sao ở đây','before':'Nối với phần trước','explanation':'Tác giả đang lập luận','after':'Đi tới phần sau'}.get(k,k)+':** '+str(v) for k,v in narrative.items())
 if narrative:out.append(str(narrative)+'\n')
 for key,label in [('before','Nối với đoạn trước'),('why','Vì sao xuất hiện ở đây'),('after','Chuẩn bị cho đoạn sau')]:
  if g.get(key):out.append('**'+label+':** '+str(g[key])+'\n')
def parseqa(g):
 vals=field(g,'qa','questions','selfChecks',default=[]);res=[]
 for p in vals:
  if isinstance(p,dict):res.append((field(p,'question','q'),field(p,'answer','a')))
  elif isinstance(p,list):res.append(p)
 return res
chapter2paras=chap[2].split('\n\n')
intro_background='\n\n'.join(chapter2paras[:1])
intro_trend='\n\n'.join(chapter2paras[1:3])
header='''<!-- paper-reading-lang: vi -->
<!-- paper-reading-mode: deep -->
<!-- Deep Reading coverage: every formal heading and paragraph cluster is mapped in evidence/guided-structure.json and evidence/coverage.md. Main PDF: 8 pages, unchanged SHA256; arXiv v3 appendix separately labeled. -->
# Are Transformers Effective for Time Series Forecasting? — đọc bài báo có người hướng dẫn

**DEEP READING · Tiếng Việt.** Nguồn chính là PDF AAAI2023 trongdựán,8trang,trangin11121–11128. Tệp không có phụlục;nguồn bổsungarXivv3 được đặt khu riêng. Hash PDF chính và hồ sơ kiểm chứng được tái sử dụng vì byte nguồn không thay đổi. Tài liệu giả định biết Python/học máy cơ bản; kiến thức khó được giải ngay nơi paper cần nó.

<section id="luot-1" class="orientation">

## Lượt 1: Đọc định hướng

**Nhãn lộ trình, không phải thứ tự mục trong paper.** Chỉ đi các liên kết sau để có bản đồ rồi quay về đầu lượt2; nội dung sâu chỉ có một bản tại đúng vị trí nguồn.

1. **Title và Abstract:** [đọc câu hỏi,đối chứng và kết quả tácgiả báo cáo](#paper-abstract). Chưa cần nhận mọi kết luận như đã chứng minh.
2. **Conclusion and Future Work:** [xem điều tácgiả chốt và dunglượngLinear còn giới hạn](#paper-conclusion). Ghi một câu kết luận có điều kiện.
3. **Bằng chứng then chốt:** [Bảng2—sai số tổng hợp](#paper-quantitative), [Hình4—L tăng,T cốđịnh](#paper-long-input), [Bảng5–6—thứ tự/embedding](#paper-order), [Bảng8—chi phí đo thực](#paper-efficiency). Phân biệt benchmark,chẩn đoán vàminhhọa.
4. **Introduction:** [đọc lại vì sao tácgiả đặt phép so sánh này và tuyên bố đóng góp gì](#paper-introduction). Chú ý sự lẫn DMS/IMS vàkiếntrúc.

Sau lượt này cần tự trả lời năm câu dưới đây; nếu chưa chắc,hãy theo liênkết tới đoạn cần đọc,lời giải không tạo một bản tóm tắt thay bài.

'''
header+=qa('Câu hỏi nghiên cứu và đối chứng tối thiểu là gì?','Kiểm tra hiệu quả cácTransformerLTSFđangxét bằng một baseline tuyến tính cũngDMS. Xem [độngcơ](#paper-intro-dms) và [baseline](#paper-baseline).')
header+=qa('Bằng chứng mạnh nhất và kết luận nào cần thận trọng?','Bảng2bao phủ9bộ×4horizon;35/36là phép đếmMSEin theo best từnghọ. Nó không cô lậpattention là nguyênnhân,vàhai cặpPyraformer đángnghi. Xem [đọcbảng](#paper-quantitative).')
header+=qa('Nên quay lại đọc kỹ những chỗ nào?','Preliminaries choL,T,CvàIMS/DMS;Baseline cho phépchiếu,sharing,trừ/cộngmốc vàhai nhánh;ExperimentalSettings cho chuẩn hóa/giao thức;MoreAnalyses để giữphạmvikếtluận. Bắtđầu [Lượt2](#paper-abstract) từAbstract rồiđi nútSau.')
header+='''
[Bắt đầu Lượt 2 từ Abstract](#paper-abstract) · [Tìm theo slide 1–10](#ban-do-slide)

</section>

<section id="luot-2">

## Lượt 2: Đọc theo mục gốc

Thứ tự dưới đây khớp PDF. Tên tiếngAnh vàcấp heading đượcgiữ;phần Việt kếbên là chúgiải. **PDF chính không đánh số mục hay phươngtrình.** Cácmốc `paper-...` chỉlà mã tài liệu học. Những nhãn đầuđoạn đậm/nghiêng trong paper được giữ như mốc đọcđoạn,không nâng lên thành mục chính. Mỗi khối cótrangvàvài từ nhận diện để mởPDF song song.

</section>
'''
out.append(header)
formal=list(structure['headings'])
heading_map={h['id']:h for h in formal}
paragraphs=structure['paragraphLabels']
lab_by_parent={}
for p in paragraphs:lab_by_parent.setdefault(p['parent'],[]).append(p)
slide_ids={1:['paper-abstract','paper-introduction','paper-conclusion'],2:['paper-title-context'],3:['paper-intro-dms','paper-preliminaries'],4:['paper-preliminaries'],5:['paper-linear','paper-dlinear','paper-nlinear'],6:['paper-transformers','paper-decoders','paper-methods'],7:['paper-dataset','app-b1'],8:['paper-metrics','paper-qualitative','app-b2'],9:['paper-quantitative'],10:['paper-long-input','paper-close-far','paper-order','paper-efficiency']}
def slidesfor(id):return [s for s,ids in slide_ids.items() if id in ids]
for h in formal:
 hid=h['id'];eid='paper-'+hid
 e=section_meta(eid,h['originalEnglish'],vi[hid],h['level'],('paper-'+h['parent']) if h['parent'] else None,h['pages'],slides=slidesfor(eid),breadcrumb=(heading_map[h['parent']]['originalEnglish']+' → ' if h['parent'] else '')+h['originalEnglish'])
 start(e)
 g=guide_for(hid);source_narrative(g)
 if hid=='abstract':
  out.append('''**Cụm mở đầu — “Recently, there has been a surge”** (trang1,cộttrái). Abstract đặt bối cảnh môhìnhTransformer pháttriển nhanh rồi chuyển sang nghi ngờ tínhthuyếtphục của hướng này. Đừng nhầm một lànsóng côngbố với bằngchứng kiểmsoát tốt.

**Cụm chuyển — “To validate our claim”** (cùngcột). Tácgiả đềxuất một họmôhìnhmộtlớptuyếntính,thử9benchmark vàbáocáo vượtTransformer. Đây là kếtquả được tácgiả **tuyênbố** trongtómtắt;đọcBảng2đểkiểm vàgiữngoạilệ thay vìcho abstractquyền ghiđè sốbảng.

**Vìsao cấu trúc này quantrọng:** câu hỏi→phépthử→kếtquả→nghiêncứuchẩnđoán là lời hứacủabài. Một tiêuđềnghi vấn khôngtự trảlờiđược;Introduction sẽ dựnglýdo,Baseline địnhnghĩaphépthử,Experiments mới cungcấp bằngchứng.
'''+calls[1])
 elif hid=='introduction':
  out.append('**Cách đọc hai cột:** bắtđầu dướiheading ởcộttrái tr1,rồi đi hếtcộttrái sangcộtphải;Introduction tiếpđếntr2cộttrái. Đừng đọc theo thứ tự cácblocktext trích tự động nếu nótrộn hai cột.\n')
  for cid,(op,page,col,role,narr) in intro_chunks.items():
   ce=section_meta('paper-'+cid,op,role,3,eid,[page],kind='paragraph',slides=slidesfor('paper-'+cid),breadcrumb=h['originalEnglish']+' → '+role)
   start(ce);source_narrative({'opening':op,'column':col,'role':role,'narrative':narr})
   if cid=='intro-context':out.append('**Kiến thức nền tại điểm xuất hiện:**\n\n'+clean(intro_background)+'\n')
   if cid=='intro-hypothesis':out.append('**Ví dụ giảng dạy cho giả thuyết:**\n\n'+clean(intro_trend)+'\n')
   if cid=='intro-dms':out.append('[Định nghĩa IMS vàDMS được học ngay tại Preliminaries](#paper-preliminaries).\n')
   finish(ce)
 elif hid=='preliminaries':out.append(extra[hid])
 elif hid=='transformers':out.append('Đoạn mởđầu nối thànhcôngTransformerởNLP/CV vớiLTSF,rồi nêu hai vấnđềthiếtkế:attentionbậchai và decoderđệquy. Bốn cụm dướiđây là nhãn đoạn thật trong nguồn. **Hình1 được đặt ởtr3nhưng minh họa cả cụm mô tả tr2–3**; nó sẽ xuất hiện cùng lời giải khi đọcđếnDecoders.\n')
 elif hid=='baseline':out.append('''**Đọc đoạn mở — “In the experiments of existing Transformer-based LTSF”** (tr3,cộtphải). Tácgiả quaylạiyếutố gây lẫnDMS/IMSđãnêu ởIntroduction,không bắtđầubằng một mạnglưới mới. Câu “We hypothesize” đánh dấu giảthuyết lợiích trướcđây phầnlớn doDMS;baseline sauđólàphépthử cạnhtranh để đặt giảthuyết dướiáp lực,không một chứngminh táchmọiyếutố.

**Theo thứ tự nguồn:** trướcLinear/Hình2/côngthức,tiếp đến bulletDLinear(tr4–5),sauđó bulletNLinear(tr5). Đâykhông phảibaheadingchínhcủapaper;ba mã đọcđoạn dướiđây chỉ giúp tìm đúng phươngpháp. Bias,paddingvàbatchdimension đượcghi rõ là đối chiếu code,khôngmạo nhận tácgiả viết thành phươngtrìnhđánh số.
''')
 elif hid=='experiments':out.append('Bài chuyển từ địnhnghĩa môhình sang kiểm chứng:thiếtlập→so sánh toànmôhình→phân tíchchẩnđoán. Bảng1–2đượcfloat lêntr4trướcheadingExperimentsởtr5; vị trítrang khôngbiếnchúng thànhphầnkhác của lập luận. Baheadingcon dướiđây là đúngcấpnguồn,không phải chương kiến thức tựđặt.\n')
 elif hid=='settings':out.append('Theo đúngba nhãn đoạnDataset→Evaluationmetric→Comparedmethods: xácđịnh dữliệunào,đolỗira sao vàsovớiai,trướckhi nhìn sốthắng. Chi tiếtsplit/scalerđượcgiảithíchtừcode ngaycạnhmetric vàgắnnhãn nguồn bổsung.\n')
 elif hid=='comparison':out.append('Tácgiả tách quantitative vàqualitative:điểm tổnghợp trảlờichấtlượngtrên tậpchấm,còn đườngdựbáo minh họa một trườnghợp cụthể. Khônghoánđổivaitròhaiphần vì một hình đẹp khôngđạidiện chotoànbenchmark.\n')
 elif hid=='analyses':out.append('Từ “môhình nào lỗi thấp” chuyển sang “thiếtkế đang khai thác gì”. **Ablation** là đổi/bỏthànhphần trongmộtthiếtlập để quan sátchênhlệch;phépđổiL,lịch sửgần/xa,shuffle vàcắttrainlà nhữngchẩnđoánkhácnhau,khôngđều côlập duy nhấtmộtnguyênnhân. Theo bảycâuhỏiđậm-nghiêng đúngthứtựnguồn.\n')
 elif hid in ('acknowledgments','references'):out.append(extra[hid])
 # Formal section's paragraph clusters follow the source ordering, including floated objects.
 for p in lab_by_parent.get(hid,[]):
  pid=p['id'];peid='paper-'+pid
  pe=section_meta(peid,p['originalEnglish'],p['originalEnglish'],3,eid,p['pages'],kind='paragraph',slides=slidesfor(peid),breadcrumb=e['breadcrumb']+' → '+p['originalEnglish'])
  start(pe)
  pg=guide_for(pid);source_narrative(pg,opening=field(pg,'sourceOpening','opening',default=p['originalEnglish']))
  out.append(extra.get(pid,''))
  pairs=parseqa(pg)
  if not pairs:pairs=[('Đoạn này đang kiểm điều gì?','Đọc nhãn và giữ đúng dữ liệu,đối chứng,metric đã nêu ngay trên;không đổi một kết quả trongthiếtlập này thànhkếtluận mọi môhình.'),('Điều gì chưa theo ra từ bằng chứng?','Quan sát hỗ trợ nhận định trong phạmvi nguồn;diễngiải cơchế chưa là chứngminh nguyênnhân duy nhất.')]
  finish(pe,pairs,next_note=field(pg,'openQuestion','next','transition',default='Giữ câu hỏi của cụm này khi đọc tiếp theo thứ tự nguồn;trang/hình float có thể nằm trước hoặc sau đoạn.'))
 # end-of-section synthesis distinct from the original author's prose
 take={
 'abstract':'Tách câu hỏi,baseline,kết quả tácgiả báo cáo và lời hứa chẩnđoán. Chưa dùng abstract để xóa ngoại lệ Bảng2.',
 'introduction':'Có hai tuyến lập luận:thứtựthờigian và nhiễuDMS/IMS. Tuyến thứhai cho một phép thử rõ hơn;trend/periodicity là giảthuyết độngcơ.',
 'preliminaries':'L×C→T×C;B làsốmẫu cùnglúc;IMS/DMS làchiếnlược;nhãnchỉdùngtínhlỗisau dựbáo.',
 'transformers':'Tiềnxửlý,embedding,encoder,decoder cóvaitròkhác;LogTransIMS tronghìnhkhônglà cộtDMS Bảng2.',
 'baseline':'Linear chiếu thời gian theo kênh;DLinear hai nhánh song song;NLinear trừ/cộngmốc. Côngthứcgốc khôngđánh số;code cóbias.',
 'experiments':'Ba cấp thiếtlập/benchmark/chẩnđoán trảlời ba loại câu hỏi khácnhau.',
 'settings':'Đọc sốmốcvàtần suất,lấytrainfitnormalization,chấmMAE/MSEđúngcáctrục;giữ khácbiệtLvànguồncomparator.',
 'comparison':'Bảng2tổnghợp36cấuhình;hình3chỉminhhọa. Best-of-familykhônglàmọiLinearđềuthắng.',
 'analyses':'Bảynhóm phép thử có âm tính vàngoại lệ;L≠T,order khác timestampvàBigO khácmili giây.',
 'conclusion':'Baseline mạnhlà kếtluậnthựcnghiệm cóphạmvi;limitedcapacity làgiớihạntácgiảthừanhận;khôngsuyrộng mọiTransformerhiệnnay.',
 'acknowledgments':'Thôngtin tài trợ/cảmơn khôngthay thếkiểmchứngkếtquả.',
 'references':'Biếtnguồn nàophụcvụ kháinệm nào vàđọc tiếp cómụcđích;khôngđếm hai phiênbảnZeng thànhhai bằngchứngđộclập.',
 }[hid]
 defaultqa=[('Có thể nói lại thông điệp mục này bằng một câu có điều kiện không?',take),('Mục kế tiếp bổ sung phần nào mà mục này chưa giải quyết?','Dùng nútSau theo thứtựnguồn;không lấy lời hứa hay giảthuyết của mục trước thay kết quả ở mục sau. Các liênkết nguồn ở trên giúp phânbiệt điều tácgiả viết với suy luận bổsung.')]
 if hid=='conclusion':out.append(calls[1])
 finish(e,parseqa(g) or defaultqa,take,next_note={'abstract':'Introduction sẽ giải thích vì sao câu hỏi đáng đặt,không chỉ nhắc kết quả.','introduction':'Preliminaries khóa địnhnghĩa trước khi mô tả kiến trúc.','preliminaries':'Transformer-Based LTSF Solutions liệt kê các cách đáp ứng bài toán vừa định nghĩa.','transformers':'Baseline tiếp theo hỏi một giải pháp tối thiểu cùngDMS có đủ cạnhtranh không.','baseline':'Experiments sẽ kiểm tra;đại số đúng không tự chứngminh sai số thấp.','experiments':'Experimental Settings địnhnghĩa bộthử vàthướcđo.','settings':'Comparison mới là nơi đọc kếtquảđịnhlượng.','comparison':'More Analyses kiểm tra những cách giải thích khảdĩ cho kếtquả.','analyses':'Conclusion tóm phạmviđược nguồn hỗtrợvàhướngmở.','conclusion':'Đọc nhanh Acknowledgments rồiReferences;phụlục khácphiênbản nằm khu riêng.','acknowledgments':'References chỉ cách truy nềntảng/côngtrìnhđối chứng.','references':'Nếu còn thiếu chi tiếtkernel/L/đơnbiến,đi phụlục bổsungv3 cónhãn rõ.'}[hid],formal=True)
# Appendix: same argument as source, preserve A/B/C/D and exact subsection labels.
out.append('''<section id="phu-luc-bo-sung">

## Phụ lục bổ sung — nguồn arXiv:2205.13504v3

**Khu riêng,không nằm trong PDF AAAI8trang.** arXivv3ngày17/08/2022 có15trang vàLaTeXtruyđược. Bảng2v3cóthêmLogTrans,Hình3v3cóba panel;không dùng chúngghiđè bảng/hìnhAAAI. HeadingA,B,C,DvàB.1…dướiđây làsố trong bảnv3thực;khác vớimãđiềuhướngnội bộ. [Mở PDFv3trang9](../../../tmp/arxiv/2205.13504v3/arxiv-v3.pdf#page=9).

</section>''')
apptext=chap[22]
appchunks=re.split(r'^### (.+)\n',apptext,flags=re.M)
ac={appchunks[i]:appchunks[i+1].strip() for i in range(1,len(appchunks),2)}
appbody={
 'app-a':next(v for k,v in ac.items() if k.startswith('A —')),
 'app-b1':next(v for k,v in ac.items() if k.startswith('B.1')) .split('B.1 ghi rõ',1)[0],
 'app-b2':'B.1 ghi rõ'+next(v for k,v in ac.items() if k.startswith('B.1')).split('B.1 ghi rõ',1)[1],
 'app-c1':next(v for k,v in ac.items() if k.startswith('C.1')),
 'app-c2':next(v for k,v in ac.items() if k.startswith('C.2')),
 'app-d1':next(v for k,v in ac.items() if k.startswith('D.1')),
 'app-d2':next(v for k,v in ac.items() if k.startswith('D.2')),
 'app-d3':next(v for k,v in ac.items() if k.startswith('D.3')),
}
appbody['app-c1']=appbody['app-c1'].replace('arxiv-v3-table9-figure5.png','arxiv-v3-table9.png')
appbody['app-d1']='![Hình5v3:histogram bốn kênh được chọn,nguồn bổsungriêng](assets/arxiv-v3-figure5.png)\n\n'+appbody['app-d1']
for id in ['app-a','app-b','app-b1','app-b2','app-c','app-c1','app-c2','app-d','app-d1','app-d2','app-d3']:
 ag=A.get(id,{})
 name=field(ag,'original','originalEnglish','heading',default=id)
 trans=field(ag,'vi','vietnamese','Vietnamese','translation',default='Phần nguồn bổ sung')
 trans=re.sub(r'^[A-D]\.\d?\.?\s*','',trans)
 pages=field(ag,'contentPages','pages','pagePhysical','page',default=[9]);pages=[pages] if isinstance(pages,int) else pages
 level=field(ag,'level',default=2 if re.search(r'\d$',id) else 1)
 parent=field(ag,'parent',default=None)
 ae=section_meta(id,name,trans,level,parent,pages,kind='appendix-heading',slides=slidesfor(id),arxiv=True,breadcrumb='Phụ lục arXivv3 → '+name)
 start(ae);source_narrative(ag)
 body=appbody.get(id,'Mục này đặt bối cảnh cho các mục con ngay dưới:đọc headingcon theo nguồn để tách chi tiếtthiếtlập,phépthử vàdiễngiải;khôngtrộn cácphần vớiPDFchính.')
 out.append(clean(body))
 if id=='app-c1':out.append('**Đọc ảnhBảng9:** ảnh chỉbảngđơnbiến;histogram được đặtđúng [D.1](#app-d1),không coi vịtrífloat cùngtrang làcùngcâu hỏi.\n')
 finish(ae,parseqa(ag) or [('Nội dung này có nằm trongPDF8trang không?','Không.Nhãn nguồn làarXivv3,trangvật lý ghi ngaytrên.'),('Có được dùng nó sửa ngầm sốliệuAAAI không?','Không.Phải giữ khácbiệtphiênbản vàphạmvi;Bảng2/Hình3củahai bản khácnhau.')],takeaway=field(ag,'takeaway',default='Giữ nguồn arXivv3 vàvai trò cụ thểcủamục này khi quaylại nội dung chính.'),next_note=field(ag,'after','next',default='Liên kết ngược tới nội dung chính tươngứng;không thay lượtđọcsâuAAAI bằng phụlục.'),formal=True)
# Slide 2 belongs to project context rather than a fabricated paper section.
out.append('<section id="paper-title-context">\n\n## Ngữ cảnh trình bày — không phải mục trong paper\n\n'+calls[2]+'\n\n</section>')
out.append('<section id="ban-do-slide">\n\n## Bản đồ hai chiều: paper ↔ phần học ↔ slide\n\nTên tiếngAnh là tênnguồn;mãneo là mã tài liệu học. Slide2 không có đoạn kỹthuật nguồn tươngứng.\n')
out.append('| Slide | Các mục/đoạn paper cần học trước |\n|---|---|')
for n,ids in slide_ids.items():
 names={e['id']:e for e in entries}
 out.append('| '+str(n)+' — '+titles[n]+' | '+'; '.join('['+names[x]['original']+'](#'+x+')' if x in names else '[Ngữ cảnh nhóm](#'+x+')' for x in ids)+' |')
out.append('\n| Mục/đoạn paper | Trang nguồn | Phần giải thích / hình,bảng,côngthức | Slide |\n|---|---|---|---|')
for e in entries:
 if e['slides']:out.append('| ['+e['original']+'](#'+e['id']+') | '+e['source']+' '+','.join(map(str,e['pages']))+' | [Đọc giải thích tại chỗ](#'+e['id']+') | '+','.join(map(str,e['slides']))+' |')
out.append('\n</section>\n\n<section id="thuat-ngu">\n\n## Tra nhanh thuật ngữ — công cụ hỗ trợ, không phải mục gốc\n\n'+clean(chap[20])+'\n\n</section>')
out.append('''
**Nguồn/giới hạn cuối tài liệu:** PDFchínhkhôngđổi;khôngcóphụlụctrongtệp8trang;arXivv3 đãtách. GiữcảnhbáoETTm5/15phút,Hình3T192/336,AverageDropBảng5vàhai cặpPyraformerMSE/MAE. Khôngtáilậphuấnluyện. Bibliography vàclaimchecks cũ táidùng vìnguồnkhôngđổi;nhật kýsửakếtcấu ghi rõ kiểmtranào làm lại. CôngcụScientificAgentSkills tiếp tụcđượcghinhậntrongbibliography,khônglàbằngchứngdựbáo.
''')
doc='\n\n'.join(out)
# Improve joined numeral words in inherited notes without changing source quotation tokens.
(R/'huong-dan-hoc.md').write_text(doc,encoding='utf8')
manifest={'schema':'guided-reading/1','entries':entries,'formalOrder':[e['id'] for e in entries if e['kind']!='paragraph'],'slideMap':{str(k):v for k,v in slide_ids.items()},'orientation':[{'target':'paper-abstract','label':'Title và Abstract'},{'target':'paper-conclusion','label':'Conclusion and Future Work'},{'target':'paper-quantitative','label':'Bảng2'},{'target':'paper-long-input','label':'Hình4'},{'target':'paper-introduction','label':'Introduction'}],'pdfHash':structure['source']['sha256'],'sourceNumbering':'none','equationNumbering':'none'}
(R/'evidence/guided-structure.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
mapping='''# Bản đồ cấu trúc và bao phủ — bản đọc có hướng dẫn

Nguồn chính PDF8trang,đã trích câyheading bằngtypographyvàđọc luồnghai cột. Khôngđánh sốmục/phươngtrìnhtrongnguồn. Tấtcả mã dướiđây là mãhọc. Câynguồnnguyênbản ởpaper-structure.json;v3riêngởappendix-structure.json. Metadata/claimchecker táidùng theo hashkhôngđổi;không tái lập thínghiệm.

| Mục/đoạn nguồn | Cấp / loại | Trang PDF | Đoạn giải thích trongHTML/Markdown | Đối tượng | Slide |
|---|---|---|---|---|---|
'''
objects=structure.get('objects',[])
for e in entries:
 related=[]
 for ob in objects:
  if isinstance(ob,dict) and field(ob,'argumentAnchor','parent','section','unit') in [e['id'],e['id'].replace('paper-','')]:related.append(field(ob,'id','label','name'))
 mapping+='| '+e['original']+' | '+str(e['level'])+' / '+e['kind']+' | '+e['source']+' '+','.join(map(str,e['pages']))+' | [#'+e['id']+'](../index.html#'+e['id']+') | '+','.join(related)+' | '+','.join(map(str,e['slides']))+' |\n'
mapping+='\nMỗi mục/cụm có nhãnĐangđọc,Nguồn,dấunhậndiện,nộidunggiảithích,vaitrò/nốilậpluận,câuhỏitựkiểmvàchuyểný.Kiếnthứcmởrộngkhôngthayheadinggốc;toánvàcodeđượcđặtcạnhBaseline/Settings.Phụlụcv3khôngnhậpcâyAAAI.\n'
(R/'evidence/coverage.md').write_text(mapping,encoding='utf8')
# Keep existing comparison facts; append synchronized bidirectional navigation once.
comparison=(B/'doi-chieu-paper-slide.md').read_text(encoding='utf8')
cross=doc.split('<section id="ban-do-slide">',1)[1].split('</section>',1)[0]
comparison+='\n\n'+cross+'\n\nCác liênkết# ởbảngtrỏvàoidổnđịnhcủaindex.html;trongMarkdown,mởHTMLrồidùngcùngmãneo.Mọiố/claim cũgiữnguyên;khôngcósốliệuhuấnluyệnmới.\n'
(R/'doi-chieu-paper-slide.md').write_text(comparison,encoding='utf8')
# Slide script unchanged in substance; provide exact source-study links under each title.
slide=(B/'huong-dan-thuyet-trinh-slide-01-10.md').read_text(encoding='utf8')
for n,ids in slide_ids.items():
 title=f'## Slide {n} · {titles[n]}'
 route='\n\n**Đọc paper trước khi luyện:** '+' · '.join('[Đến '+(names[x]['original'] if x in names else 'ngữ cảnh nhóm')+'](index.html#'+x+')' for x in ids)+'.'
 slide=slide.replace(title,title+route)
(R/'huong-dan-thuyet-trinh-slide-01-10.md').write_text(slide,encoding='utf8')
print(json.dumps({'characters':len(doc),'formalHeadings':len(formal),'readingStops':len(entries),'appendixHeadings':len(A),'mainHash':hashlib.sha256(doc.encode()).hexdigest()},ensure_ascii=False))
