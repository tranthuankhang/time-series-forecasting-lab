from pathlib import Path
import json,re,shutil,pymupdf,hashlib,unicodedata
R=Path('docs/research/ltsf-linear-learning')
B=R/'backups/before-continuous-reading'
if not B.exists():
 B.mkdir()
 for name in ['index.html','huong-dan-hoc.md','build-html.cjs'] :shutil.copy2(R/name,B/name)
 shutil.copy2(R/'evidence/guided-structure.json',B/'guided-structure.json')
s=(R/'huong-dan-hoc.md').read_text(encoding='utf8')
M=json.loads((R/'evidence/guided-structure.json').read_text(encoding='utf8'))
def norm(t):return re.sub(r'\s+',' ',re.sub(r'-\s*\n\s*','',unicodedata.normalize('NFKC',t))).strip().replace('-','')
main=pymupdf.open('docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')
supp=pymupdf.open('tmp/arxiv/2205.13504v3/arxiv-v3.pdf')
maintext=norm(' '.join(p.get_text()for p in main))
supptext=norm(' '.join(p.get_text()for p in supp))
# Brief opening/closing quotations are reading boundaries, not new headings.
# Every literal excerpt is checked against the corresponding PDF text layer.
ranges={
'paper-abstract':('Recently, there has been a surge of Transformer-based','other time series analysis tasks (e.g., anomaly detection) in the future.'),
'paper-intro-context':('Time series are ubiquitous in today’s data-driven world.','(Bai, Kolter, and Koltun 2018; Liu et al. 2022).'),
'paper-intro-attention':('The main working power of Transformers is from its','Are Transformers really effective for long-term time series forecasting?'),
'paper-intro-dms':('Moreover, while existing Transformer-based LTSF solutions have demonstrated','strategies to validate their real performance.'),
'paper-intro-hypothesis':('Not all time series are predictable, let alone long-term','the impact of various design elements in them.'),
'paper-intro-contributions':('To sum up, the contributions of this work include:','Our findings would benefit future research in this area.'),
'paper-intro-scope':('With the above, we conclude that the temporal modeling','other time series analysis tasks (e.g., anomaly detection) in the future.'),
'paper-preliminaries':('For time series containing C variates, given historical data','or T is large.'),
'paper-transformers':('Transformer-based models (Vaswani et al. 2017) have','as follows (see Figure 1).'),
'paper-decomposition':('Time series decomposition: For data preprocessing, normalization','moving average kernels with various kernel sizes.'),
'paper-embedding':('Input embedding strategies: The self-attention layer','or learnable timestamps (Xu et al. 2021) are introduced.'),
'paper-attention':('Self-attention schemes: Transformers rely on the self-attention','mechanism to replace the original self-attention layer.'),
'paper-decoders':('Decoders: The vanilla Transformer decoder outputs sequences','we are interested in revisiting the effectiveness of Transformer-based LTSF solutions.'),
'paper-linear':('To validate this hypothesis, we present the simplest DMS','methods, named DLinear and NLinear.'),
'paper-dlinear':('Specifically, DLinear is a combination of a Decomposition','when there is a clear trend in the data.'),
'paper-nlinear':('Meanwhile, to boost the performance of LTSF-Linear','are a simple normalization for the input sequence.'),
'paper-dataset':('Dataset. We conduct extensive experiments on nine','We leave data descriptions in the Appendix.'),
'paper-metrics':('Evaluation metric. Following previous works','Mean Squared Error (MSE) and Mean Absolute Error (MAE).'),
'paper-methods':('We include four recent Transformer-based methods:','which repeats the last value in the look-back window.'),
'paper-quantitative':('Quantitative results. In Table 2, we extensively evaluate','resulting in significant accuracy degradation.'),
'paper-qualitative':('Qualitative results. As shown in Figure 3, we plot','Moreover, they can hardly predict a proper trend on aperiodic data.'),
'paper-long-input':('Can existing LTSF-Transformers extract temporal relations','the input size 96 is exactly suitable for most Transformers.'),
'paper-close-far':('What can be learned for long-term forecasting?','Using too many parameters will even cause overfitting.'),
'paper-simplification':('Are the self-attention scheme effective for LTSF?','thereby challenging the necessity of these modules.'),
'paper-order':('Can existing LTSF-Transformers preserve temporal order well?','the existing Transformers do not preserve temporal order well.'),
'paper-embedding-ablation':('How effective are different embedding strategies?','it suffers less from removing any position/timestamp embeddings.'),
'paper-data-size':('Is training data size a limiting factor for existing LTSF-Transformers?','the training data scale is not the limiting reason.'),
'paper-efficiency':('Is efficiency really a top-level priority?','additional design elements to make practical costs high.'),
'paper-conclusion-statement':('Conclusion. This work questions the effectiveness of','our comprehensive studies can benefit future work in this area.'),
'paper-future-work':('Future work. LTSF-Linear has a limited model capacity,','new model designs, data processing, and benchmarks to tackle LTSF.'),
'app-a':('As a long-standing problem with a wide range of applications,','for CNN-based TSF methods'),
'app-b1':('We use nine wildly-used datasets in the main paper.','from 2002 to 2021.'),
'app-b2':('For existing Transformer-based TSF solutions:','For more hyper-parameters of LTSF-Linear, please refer to our code.'),
'app-c':('We further compare LTSF-Linear with LTSF-Transformer','on all benchmarks.'),
'app-c1':('We present the univariate forecasting results','the distribution shift problem.'),
'app-c2':('In Figure 6, we provide the MSE comparisons','the low information-to-noise ratio in such financial data.'),
'app-d1':('If we normalize the test data by the mean and variance','similar performance with NLinear and DLinear.'),
'app-d2':('Although LTSF-Linear is simple, it has some compelling characteristics:','without tuning model hyper-parameters.'),
'app-d3':('Because LTSF-Linear is a set of linear models,','This indicates that Traffic has a daily periodicity and a weekly periodicity.')
}
checks=[]
for id,(start,end)in ranges.items():
 text=supptext if id.startswith('app-')else maintext
 checks.append({'id':id,'start':start,'end':end,'startFound':norm(start)in text,'endFound':norm(end)in text})
(R/'evidence/reading-ranges.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf8')
bad=[x for x in checks if not(x['startFound']and x['endFound'])]
if bad:
 print(json.dumps(bad,ensure_ascii=False,indent=2));raise SystemExit('Fix unverified reading boundaries before editing')
def cue(id):
 a,b=ranges[id];return '**Đọc từ** “'+a+'…” **đến** “…'+b+'”\n\n'
# Keep optional practice after the whole reading instead of interrupting it.
practice=[]
def collect(m):practice.append(m.group());return ''
s=re.sub(r'<details class="self-check">[\s\S]*?</details>',collect,s)
# A slide point is a bold sentence plus one concise note, not a full coaching box.
seen=set()
def slide_note(m):
 block=m.group();n=int(re.search(r'Phục vụ slide (\d+)',block).group(1))
 if n in seen:return ''
 seen.add(n)
 speech=re.search(r'\*\*Nên nói:\*\* “([^”]+)”',block)
 avoid=re.search(r'\*\*Tránh nói quá:\*\* ([^\n]+)',block)
 return ('**'+speech.group(1)+'**\n\n' if speech else '')+('*Lưu ý khi nói slide '+str(n)+':* '+avoid.group(1)+'\n\n' if avoid else '')
s=re.sub(r'<aside class="slide-callout"[\s\S]*?</aside>',slide_note,s)
# Strip repeated production/navigation labels and their explanatory boilerplate.
s=re.sub(r'^#### Mốc đọc đoạn[^\n]*\n','',s,flags=re.M)
s=re.sub(r'^\*Đây là nhãn/đầu đoạn[^\n]*\n','',s,flags=re.M)
s=re.sub(r'^\*\*(?:Đang đọc:[^\n]*|Nguồn:|Đối tượng nguồn liên quan:|Đối tượng nguồn bổ sung:|Dấu nhận diện trong PDF:|Dấu nhận diện đoạn mở:|Vai trò trong lập luận:|Cần nắm trước khi đi tiếp:|Câu hỏi còn mở / nối tiếp:|Lưu ý cấu trúc v3:|Dừng lại tự kiểm tra)[\s\S]*?(?=\n\s*\n|\Z)','',s,flags=re.M)
s=re.sub(r'^\*\*(Nối với đoạn trước|Chuẩn bị cho đoạn sau|Vì sao xuất hiện ở đây|Vì sao ở đây|Tác giả đang lập luận|Nối với phần trước|Đi tới phần sau):\*\*\s*','',s,flags=re.M)
s=re.sub(r'^\*\*Kiến thức nền (?:tại điểm xuất hiện|ngay tại đoạn):\*\*\s*','',s,flags=re.M)
s=s.replace('##### Kiến thức mở rộng — ','##### ')
# Move the orientation, glossary/maps and project context out of the main flow.
begin=s.index('<section class="paper-section reading-stop" id="paper-abstract"')
s='# Are Transformers Effective for Time Series Forecasting?\n\nAiling Zeng, Muxi Chen, Lei Zhang và Qiang Xu · AAAI 2023\n\n'+s[begin:]
cut=s.index('<section id="paper-title-context">')
extras=s[cut:]
s=s[:cut]
# Preserve the source outline; add only a short reading boundary before explanation.
chunks=re.split(r'(<section[^>]*id="[^"]+"[^>]*>)',s)
for i in range(1,len(chunks),2):
 id=re.search(r'id="([^"]+)"',chunks[i]).group(1)
 body=chunks[i+1]
 if id in ranges:
  heading=re.match(r'(\s*#{2,3} [^\n]+\n)',body)
  if heading:body=body[:heading.end()]+ '\n'+cue(id)+body[heading.end():]
  else:body='\n\n'+cue(id)+body
 if id in ['app-b','app-d']:
  # These are actual container headings without their own source paragraph.
  h=re.search(r'^#{2,3} [^\n]+',body,re.M)
  marker=re.search(r'<!-- PAPER_PREV_NEXT:[^>]+-->',body)
  body='\n\n'+h.group()+'\n\n'+(marker.group()if marker else '')+'\n\n</section>\n\n'
 chunks[i+1]=body
s=''.join(chunks)
# Replace the remaining long locator for the Transformer-wave paragraph.
s=re.sub(r'\*\*Cụm nối tiếp trong Introduction[^\n]+\*\* \([^\n]+?\)\. ', '**Đọc từ** “Transformer (Vaswani et al. 2017)…” **đến** “…the recent FEDformer (Zhou et al. 2022) (ICML 2022).”\n\n',s)
# Finish the narrative before optional exercises and the glossary.
s=re.sub(r'\*\*Cách đọc hai cột:\*\*[^\n]+\n','',s)
s=re.sub(r'\*\*Theo thứ tự nguồn:\*\*[^\n]+\n','',s)
s=re.sub(r'^\*\*Nguồn/giới hạn cuối tài liệu:\*\*[^\n]+\n?','',s,flags=re.M)
s=re.sub(r'\n{4,}','\n\n\n',s)
s+='\n\n<details id="tu-kiem-tra"><summary>Câu hỏi ôn tập sau khi đọc xong</summary>\n\n'+ '\n\n'.join(practice)+'\n\n</details>\n'
s+='\n\n<details id="tra-cuu-them"><summary>Tra thuật ngữ và tìm phần liên quan đến slide</summary>\n\n'+extras+'\n\n</details>\n'
(R/'huong-dan-hoc.md').write_text(s,encoding='utf8')
(R/'evidence/continuous-reading.json').write_text(json.dumps({'change':'Continuous paper-order reading; source and navigation boilerplate removed; slide points reduced to bold sentence and short note; questions moved after full reading.','boundariesVerified':len(checks),'questionBlocksMoved':len(practice),'boldSlideNotes':len(seen),'sourcePdfUnchanged':True,'markdownSha256':hashlib.sha256(s.encode()).hexdigest()},ensure_ascii=False,indent=2),encoding='utf8')
print('Simplified reading;',len(s),'characters;',len(practice),'question blocks moved to optional practice')
