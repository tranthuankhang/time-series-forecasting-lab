from pathlib import Path
import re,json,unicodedata,functools
P=Path('docs/research/ltsf-linear-learning/huong-dan-hoc.md')
original=P.read_text(encoding='utf8')
protected=[]
def hold(m):
 protected.append(m.group(0));return 'ZZPROTECTED'+str(len(protected)-1)+'ZZ'
# Preserve exact headings, all markup, math, quoted openings, URLs and paths.
pat=r'```[\s\S]*?```|(?m:^#{1,6} .*?$)|\$\$[\s\S]*?\$\$|(?<!\$)\$[^\n$]+\$|`[^`\n]+`|<!--([\s\S]*?)-->|<[^>]+>|“[^”]*”|https?://[^\s)<>]+|\]\([^\n)]*\)'
text=re.sub(pat,hold,original)
vowels=set('aăâeêioôơuưyàáạảãằắặẳẵầấậẩẫèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ')
def runs(t):
 return sum(c in vowels and (i==0 or t[i-1] not in vowels) for i,c in enumerate(t))
tokens=re.findall(r'[A-Za-zÀ-ỹ]+',text)
def valid_syllable(t):
 tones=sum(c in '\u0300\u0301\u0303\u0309\u0323' for c in unicodedata.normalize('NFD',t))
 return tones<=1 and not t.endswith(('l','r','s','v','đ'))
vocab={t.lower() for t in tokens if len(t)<=7 and runs(t.lower())==1 and any(ord(c)>127 for c in t) and valid_syllable(t.lower())}
vocab.update('tác giả mô hình phát triển tính thuyết phục làn sóng công bố bằng chứng kiểm soát tốt đề xuất một họ lớp tuyến thử báo cáo vượt kết quả tuyên trong tóm tắt đọc để và giữ ngoại lệ thay vì cho quyền ghi đè số bảng sao cấu trúc này quan trọng câu hỏi phép nghiên cứu chẩn đoán lời hứa của bài tiêu nghi vấn không tự trả được dựng lý do định nghĩa mới cung cấp trước khi tiếp tách đi tiếp theo thứ tự nguồn lấy giả suy luận bổ sung ngôn ngữ đang xét cùng cũng ngoài rút gọn tối ưu khối phụ cần thiết cô lập riêng thành chạy thiết lập thí nghiệm phạm vi mặc cộng trừ mốc cuối xu hướng phần dư hai nhánh vị trí bước chiều thời gian độ dài thông tin hơn ít chỉ ít nếu khi còn với từ trên dưới giữa đầu cuối sau như những mỗi cả đó ấy việc gần xa ổn tăng giảm xấu khác nhau nhiều toàn nửa hoán đổi nguyên nhân mối liên hệ nhãn năm giờ ngày tuần tháng phút điện giá tỷ giây lời văn thực tế đáng chú ý nhận diện mở phân biệt hiện nay thiếu khớp quá khớp thường dùng cách thành phần giới hạn đúng sai đơn biến đa đủ biết được chưa nằm lên xuống học máy cơ bản nền tượng dữ liệu rõ dễ bằng hoặc đến không gian đưa qua chính bản đếm vào ra sao tránh nói mạnh tiến tiếp cột trái phải đoạn nội dung kích thước tỷ lệ thuộc lượng nhiệm vụ bao quát độc lập nguồn sẵn tại bổ sung riêng trực quan hóa hệ phương trình tham số lợi ích phản ứng đổi chất hiệu quả ý nghĩa tập phần cứng chữ công trình cảm biến gần chẳng hạn mượt lân cận số mốc chu kỳ tính tay áp dụng ý khởi tạo ánh xạ đối chiếu giữ nguyên tự thể hiện ví dụ tiếng Việt tiền xử lý màn hẹp câu chuyển ô màu viết nghe ngắt nhịp chốt luôn cần vốn đã đồng nhất chẳng quy hết khái niệm giúp tầm nguyên quan hệ bảng hình trang cảnh tách được'.split())
@functools.lru_cache(None)
def segment(t):
 if t in vocab:return [t]
 best=None
 for k in range(min(7,len(t)),0,-1):
  a=t[:k]
  if a not in vocab:continue
  tail=segment(t[k:]) if k<len(t) else []
  if tail is None:continue
  result=[a]+tail
  if best is None or len(result)<len(best):best=result
 return best
changed={}
def split_vn(m):
 t=m.group(0);low=t.lower()
 if not any(ord(c)>127 for c in t) or runs(low)<2:return t
 s=segment(low)
 if s and len(s)>1:
  pos=0;parts=[]
  for part in s:
   parts.append(t[pos:pos+len(part)]);pos+=len(part)
  z=' '.join(parts)
  changed[t]=z;return z
 return t
# Separate concatenated Latin technical names only in prose, preserving exact headings/quotes/math above.
terms=['AAAI2023','arXivv3','arXiv','LTSF-Transformers','LTSF-Transformer','LTSF-Linear','Transformer','Transformers','NLinear','DLinear','Linear','Informer','Autoformer','FEDformer','Pyraformer','Repeat','Electricity','Exchange-Rate','Exchange','Traffic','Weather','ILI','ETTh1','ETTh2','ETTm1','ETTm2','ETT','DMS','IMS','LTSF','MSE','MAE','FFN','GPU','PDF','Introduction','Preliminaries','Baseline','Experiments','Abstract','ExperimentalSettings','MoreAnalyses','Conclusion','limitedcapacity','look-back','horizon','benchmark','embedding','attention','positional','temporal','channel','sharing','minh','min3','min4']
term_pattern='|'.join(re.escape(x) for x in sorted(terms,key=len,reverse=True))
def separate_term(m):
 start,end=m.span();t=m.group(0)
 left=' ' if start>0 and text[start-1].isalnum() else ''
 right=' ' if end<len(text) and text[end].isalpha() else ''
 return left+t+right
text=re.sub(term_pattern,separate_term,text)
# Capitalization shifts such as 'cácTransformer' have now been separated.
text=re.sub(r'[A-Za-zÀ-ỹ]+',split_vn,text)
# Boundaries of numerical quantities in prose; leave digit runs and decimal punctuation unchanged.
text=re.sub(r'(?<=[À-ỹa-zA-Z])(?=\d)', ' ',text)
text=re.sub(r'(?<=\d)(?=[À-ỹa-zA-Z])',' ',text)
# Restore technical spellings after simple quantity boundaries.
for t in ['ETTh1','ETTh2','ETTm1','ETTm2','In36']:
 text=text.replace(re.sub(r'(?<=[A-Za-z])(?=\d)',' ',t),t)
text=text.replace('AAAI2023','AAAI 2023').replace('arXivv3','arXiv v3').replace('ExperimentalSettings','Experimental Settings').replace('MoreAnalyses','More Analyses').replace('limitedcapacity','limited capacity')
text=re.sub(r'(?<=[,;:])(?=[A-Za-zÀ-ỹ0-9])',' ',text)
text=re.sub(r'(?<=[A-Za-zÀ-ỹ])(?=→)|(?<=→)(?=[A-Za-zÀ-ỹ])',' ',text)
text=re.sub(r'(?m)[ \t]{2,}',' ',text)
text=re.sub(r'ZZPROTECTED (\d+) ZZ',r'ZZPROTECTED\1ZZ',text)
text=re.sub(r'ZZPROTECTED(\d+)ZZ',lambda m:protected[int(m.group(1))],text)
# Do not write until the preview has been inspected.
Path('tmp/guided-polish-preview.md').write_text(text,encoding='utf8')
Path('tmp/guided-polish-replacements.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2),encoding='utf8')
print('changes',len(changed),'protected',len(protected),'chars',len(text))
print(json.dumps(changed,ensure_ascii=False,indent=2))
