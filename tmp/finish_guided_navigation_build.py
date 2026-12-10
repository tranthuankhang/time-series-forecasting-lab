from pathlib import Path
p=Path('docs/research/ltsf-linear-learning/build-html.cjs')
s=p.read_text(encoding='utf8')
lines=s.splitlines()
for i,line in enumerate(lines):
 if line.startswith(' const js='):
  lines[i]=" const js='window.__GUIDED_READING__='+JSON.stringify(structure).replace(/</g,'\\\\u003c')+';\\n'+fs.readFileSync(path.join(root,'assets/guided-navigation.js'),'utf8');"
s='\n'.join(lines)+'\n'
s=s.replace('${esc(first.breadcrumb||first.original)}</span>','Đọc theo nhãn “Đang đọc” tại từng mục</span>')
p.write_text(s,encoding='utf8')
# Quantity spacing in ordinary prose only. Preserve original source headings,
# quotations, anchors, paths, and all mathematics exactly.
import re
p=Path('docs/research/ltsf-linear-learning/huong-dan-hoc.md');s=p.read_text(encoding='utf8');held=[]
def protect(m):held.append(m.group());return f'ZZHELD{len(held)-1}ZZ'
pat=r'```[\s\S]*?```|(?m:^#{1,6} .*?$)|\$\$[\s\S]*?\$\$|(?<!\$)\$[^\n$]+\$|`[^`\n]+`|<!--([\s\S]*?)-->|<[^>]+>|“[A-Za-z0-9 ,.:;?()*/—–-]+”|https?://[^\s)<>]+|\]\([^\n)]*\)'
t=re.sub(pat,protect,s)
t=re.sub(r'(?<=[A-Za-zÀ-ỹ])(?=\d)|(?<=\d)(?=[A-Za-zÀ-ỹ])',' ',t)
for a,b in [('ETTh 1','ETTh1'),('ETTh 2','ETTh2'),('ETTm 1','ETTm1'),('ETTm 2','ETTm2'),('v 3','v3'),('In 36','In36')]:t=t.replace(a,b)
t=re.sub(r'(?<=[,;:])(?=[A-Za-zÀ-ỹ0-9])',' ',t)
t=re.sub(r'\s*×\s*',' × ',t)
t=re.sub(r'ZZHELD (\d+) ZZ',r'ZZHELD\1ZZ',t)
t=re.sub(r'ZZHELD(\d+)ZZ',lambda m:held[int(m.group(1))],t)
p.write_text(t,encoding='utf8')
print('Progressive location script embedded; prose quantities spaced')
