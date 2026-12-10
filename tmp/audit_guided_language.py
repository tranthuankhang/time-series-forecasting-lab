from pathlib import Path
import re,json
p=Path('docs/research/ltsf-linear-learning/huong-dan-hoc.md');s=p.read_text(encoding='utf8')
for a,b in [('Cột right → page 3 left.','Cột phải → trang 3, cột trái.'),('Cột right → page 4 left.','Cột phải → trang 4, cột trái.'),('Cột right → page 5 left.','Cột phải → trang 5, cột trái.'),('Cột right → page 6 left.','Cột phải → trang 6, cột trái.'),('Cột right → page 7 left.','Cột phải → trang 7, cột trái.'),('Cột left → right.','Cột trái → cột phải.'),('Cột right.','Cột phải.'),('Cột left.','Cột trái.'),('vàr tạo hai vector Tchiều','và r tạo hai vector có T phần tử'),('ETTm15 phút','ETTm: 15 phút')]:s=s.replace(a,b)
p.write_text(s,encoding='utf8')
fixes={'CùngT':'Cùng T','KéoL':'Kéo L','XétL':'Xét L','chiềuL':'chiều L','cóN':'có N','cóT':'có T','cùngL':'cùng L','cùngT':'cùng T','cảT':'cả T','cỡBCTL':'cỡ BCTL','giữT':'giữ T','hiểuQ':'hiểu Q','làkWh':'là kWh','lệT':'lệ T','nhãnL':'nhãn L','nêuL':'nêu L','nêuT':'nêu T','sửL':'sử L','thànhT':'thành T','trậnL':'trận L','trịL':'trị L','trụcL':'trục L','tăngL':'tăng L','vàL':'và L','vàT':'và T','ĐổiL':'Đổi L','đổiL':'đổi L','đổiT':'đổi T','độC':'độ C','ởL':'ở L','ởNLP':'ở NLP','ởT':'ở T','Tgiữ':'T giữ','Lhệ':'L hệ','CaptionT':'Caption T','theoL':'theo L','đọc§':'đọc §'}
for a,b in fixes.items():s=s.replace(a,b)
p.write_text(s,encoding='utf8')
t=re.sub(r'\$\$[\s\S]*?\$\$|(?<!\$)\$[^\n$]+\$|`[^`]+`|<[^>]+>|https?://[^\s)]+|\]\([^\n)]*\)',' ',s)
mixed=sorted(set(w for w in re.findall(r'[A-Za-zÀ-ỹ]+',t) if any(ord(c)>127 for c in w)and any('A'<=c<='Z'for c in w[1:])))
print(json.dumps(mixed,ensure_ascii=False))
print('\n'.join(w+': '+t[max(0,t.index(w)-35):t.index(w)+90].replace('\n',' ')for w in mixed))
