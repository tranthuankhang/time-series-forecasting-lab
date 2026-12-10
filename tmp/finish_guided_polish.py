from pathlib import Path
import re,unicodedata,json,functools
R=Path('docs/research/ltsf-linear-learning')
P=R/'huong-dan-hoc.md'
snapshot=Path('tmp/guided-pre-polish.md')
if not snapshot.exists():snapshot.write_text(P.read_text(encoding='utf8'),encoding='utf8')
original=snapshot.read_text(encoding='utf8')
protected=[]
def hold(m):protected.append(m.group());return f'ZZPROTECTED{len(protected)-1}ZZ'
# Preserve all source markup, anchors, math, file targets and English quotations.
pat=r'```[\s\S]*?```|(?m:^#{1,6} .*?$)|\$\$[\s\S]*?\$\$|(?<!\$)\$[^\n$]+\$|`[^`\n]+`|<!--([\s\S]*?)-->|<[^>]+>|“[A-Za-z0-9 ,.:;?()*/—–-]+”|https?://[^\s)<>]+|\]\([^\n)]*\)'
text=re.sub(pat,hold,original)
vowels=set('aăâeêioôơuưyàáạảãằắặẳẵầấậẩẫèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ')
def runs(t):return sum(c in vowels and (i==0 or t[i-1] not in vowels) for i,c in enumerate(t))
def syllable(t):
 tones=sum(c in '\u0300\u0301\u0303\u0309\u0323' for c in unicodedata.normalize('NFD',t))
 return tones<=1 and runs(t)==1 and not t.endswith(('l','r','s','v','đ','h')) and re.match(r'^[a-zà-ỹ]+$',t)
# Words ending nh/ch are valid; final single h is not.
def valid(t):return syllable(t) or (t.endswith(('nh','ch')) and runs(t)==1 and len(t)<=7 and sum(c in '\u0300\u0301\u0303\u0309\u0323'for c in unicodedata.normalize('NFD',t))<=1)
sources=[original,(R/'backups/before-guided-reading/huong-dan-hoc.md').read_text(encoding='utf8'),(R/'huong-dan-thuyet-trinh-slide-01-10.md').read_text(encoding='utf8')]
for name in ['paragraph-guide.json','appendix-structure.json','source-version.md','references-audit.md']:
 sources.append((R/'evidence'/name).read_text(encoding='utf8'))
vocab={t.lower() for s in sources for t in re.findall(r'[A-Za-zÀ-ỹ]+',s) if len(t)<=7 and valid(t.lower())}
vocab.update('cố định trang in tiếng Anh coi giữ này các cho cả vì từ khi là do trong đang một việc những khác tự từng mọi khoa phép lý giải trước sau đầu ngoài trong riêng như nếu không nên bài toàn đến cứ cùng gốc thực lẫn trừ tuyến độ nhận dùng đủ sau bên đoạn dù đóng mở có rất hứa quý ý mới thử nữa giới phạm vai trò ô trục làn sóng ghi đè vế khái niệm mạng lưới neo công cụ tục'.split())
changed={}
@functools.lru_cache(None)
def segment(t):
 if t in vocab:return [t]
 best=None
 for k in range(min(7,len(t)),0,-1):
  if t[:k] not in vocab:continue
  rest=segment(t[k:]) if k<len(t) else []
  if rest is None:continue
  result=[t[:k]]+rest
  if best is None or len(result)<len(best):best=result
 return best
terms=['AAAI','arXiv','LTSF-Transformers','LTSF-Transformer','LTSF-Linear','Transformers','Transformer','NLinear','DLinear','Linear','Informer','Autoformer','FEDformer','Pyraformer','Repeat','Electricity','Exchange-Rate','Exchange','Traffic','Weather','ILI','ETTh1','ETTh2','ETTm1','ETTm2','ETT','DMS','IMS','LTSF','MSE','MAE','FFN','GPU','PDF','Introduction','Preliminaries','Baseline','Experiments','Abstract','ExperimentalSettings','Experimental','MoreAnalyses','Conclusion','limitedcapacity','look-back','horizon','benchmark','embedding','attention','positional','temporal','channel','sharing','accuracy','residual','groundtruth','self-attention','auto-correlation','BigO','caption','float','pixel','kernel','train','validation','test','source','metadata','normalization','References','ScientificAgentSkills']
terms+=['Auto-Correlation','AttentionIsAllYouNeed','ETTh','ETTm','Evaluationmetric','Comparedmethods','LogTrans','pretraining','Granularity','Timesteps','Variates','AverageDrop','bias','bibliography','code','decoder','Decoders','Dataset','dataset','qualitative','support','family','heading','panel','comparator','metric','batchdimension','forecast','ablation','Fourier','timestamp','checkpoint','script','protocol','MACs','TitanXp','Ori','Short','Close','Far','All','Zeng','paper','scale','harness','artifact','claimchecks','leakage','overfit','blocktext','LaTeX']
text=text.replace('arXivv3','arXiv v3').replace('ScientificAgentSkills','Scientific Agent Skills').replace('ExperimentalSettings','Experimental Settings').replace('MoreAnalyses','More Analyses').replace('limitedcapacity','limited capacity')
def splitterm(m):
 a,b=m.span()
 if a and b<len(text)and text[a-1].isascii()and text[a-1].isalpha()and text[b].isascii()and text[b].isalpha():return m.group()
 return (' 'if a and text[a-1].isalnum() else '')+m.group()+(' 'if b<len(text)and text[b].isalpha() else '')
text=re.sub('|'.join(re.escape(t)for t in sorted(terms,key=len,reverse=True)),splitterm,text)
for a,b in [('choL','cho L'),('Cvà','C và'),('Tlà','T là'),('Lchỉ','L chỉ'),('điểmL','điểm L'),('địnhTdo','định T do')]:text=text.replace(a,b)
def splitword(m):
 t=m.group();low=t.lower()
 if not any(ord(c)>127 for c in t)or runs(low)<2:return t
 words=segment(low)
 if words and len(words)>1:
  pos=0;result=[]
  for word in words:result.append(t[pos:pos+len(word)]);pos+=len(word)
  z=' '.join(result);changed[t]=z;return z
 return t
text=re.sub(r'[A-Za-zÀ-ỹ]+',splitword,text)
text=re.sub(r'(?<=[A-Za-zÀ-ỹ])(?=\d)|(?<=\d)(?=[A-Za-zÀ-ỹ])',' ',text)
for a,b in [('v 3','v3'),('In 36','In36'),('ETTh 1','ETTh1'),('ETTh 2','ETTh2'),('ETTm 1','ETTm1'),('ETTm 2','ETTm2')]:text=text.replace(a,b)
text=re.sub(r'(?<=[,;:])(?=[A-Za-zÀ-ỹ0-9])',' ',text)
text=re.sub(r'(?<=[A-Za-zÀ-ỹ0-9])(?=→)|(?<=→)(?=[A-Za-zÀ-ỹ0-9])',' ',text)
text=re.sub(r'[ \t]+\]',' ]',text)
text=re.sub(r'(?m)[ \t]{2,}',' ',text)
text=re.sub(r'ZZPROTECTED (\d+) ZZ',r'ZZPROTECTED\1ZZ',text)
text=re.sub(r'ZZPROTECTED(\d+)ZZ',lambda m:protected[int(m.group(1))],text)
fixes={'trangin':'trang in','Cvà':'C và','DvàB':'D và B','nútSau':'nút Sau','cốđịnh':'cố định','độngcơ':'động cơ','đọcbảng':'đọc bảng','abstractquyền':'Abstract quyền','bổsungriêng':'bổ sung riêng','bổsungv3':'bổ sung v3','chúngghiđè':'chúng ghi đè','cảvếtháchthức':'cả vế thách thức','ghiđè':'ghi đè','gầnnất':'gần nhất','khácbiệtLvànguồn':'khác biệt L và nguồn','khácmili':'khác mili','kháinệm':'khái niệm','khôngmạo':'không mạo','mãneo':'mã neo','mạnglưới':'mạng lưới','ngônngữL':'ngôn ngữ L','nhưnguồn':'như nguồn','phépđổiL':'phép đổi L','phảiba':'phải ba','chínhcủa':'chính của','đượcgiảithíchtừ':'được giải thích từ','ngaycạnh':'ngay cạnh','tiếpđếntr':'tiếp đến tr','vàvếgiới':'và vế giới','vềmọiL':'về mọi L','ĐườngtruyềnO':'Đường truyền O','vectorCbiến':'vector C biến','truyđược':'truy được','CôngcụScientific':'Công cụ Scientific','tụcđượcghinhậntrong':'tục được ghi nhận trong','Môhình':'Mô hình','theoB.1':'theo B.1','nóin':'nó in','quyđịnh':'quy định','hiệuứng':'hiệu ứng','Hiệuứng':'Hiệu ứng','vôích':'vô ích','bảnv3':'bản v3','HeadingA':'Heading A','Baheadingcon':'Ba heading con','ởtr':'ở tr','lêntr':'lên tr','trongcode':'trong code','thànhhai':'thành hai','vàC':'và C','nêukhác':'nêu khác'}
for a,b in sorted(fixes.items(),key=lambda x:len(x[0]),reverse=True):text=text.replace(a,b)
text=text.replace('pre train ing','pretraining').replace('groundtruth','ground truth').replace('Evaluationmetric','Evaluation metric').replace('Comparedmethods','Compared methods').replace('AttentionIsAllYouNeed','Attention Is All You Need').replace('BigO','Big-O').replace(' A u to-',' Auto-')
for a,b in [('paddingvà','padding và'),('đọcđến','đọc đến'),('rđệquy','r đệ quy'),('đoạnDataset','đoạn Dataset'),('vàdataset','và dataset'),('vàqualitative','và qualitative'),('bộ×','bộ ×'),('bản v 3','bản v3')]:text=text.replace(a,b)
for a,b in {'baheadingchính':'ba heading chính','cácTransformer':'các Transformer','cácbenchmarkhiện':'các benchmark hiện','cặpPyraformer':'cặp Pyraformer','dataset×horizon':'dataset × horizon','hayaccuracytăng':'hay accuracy tăng','hiểutemporal':'hiểu temporal','mọiTransformerhiệnnay':'mọi Transformer hiện nay','trướcheading':'trước heading','vớiPDFchính':'với PDF chính','forecast ing':'forecasting','train ing':'training'}.items():text=text.replace(a,b)
suspects=sorted(set(t for t in re.findall(r'[A-Za-zÀ-ỹ]+',re.sub(pat,' ',text)) if any(ord(c)>127 for c in t)and runs(t.lower())>=2))
Path('tmp/guided-polish-preview-final.md').write_text(text,encoding='utf8')
Path('tmp/guided-polish-suspects.json').write_text(json.dumps(suspects,ensure_ascii=False,indent=2),encoding='utf8')
print('splits',len(changed),'remaining',len(suspects));print(json.dumps(suspects,ensure_ascii=False))
