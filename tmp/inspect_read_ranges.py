from pathlib import Path
import re,json,pymupdf
R=Path('docs/research/ltsf-linear-learning')
d=pymupdf.open('docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')
def norm(s):return re.sub(r'\s+',' ',re.sub(r'-\s*\n\s*','',s)).strip()
stream='\n'.join(d[i].get_text(clip=pymupdf.Rect(x0,45,x1,715),sort=True)for i in range(7)for x0,x1 in [(53,295),(318,560)])
t=norm(stream)
g=json.loads((R/'evidence/paragraph-guide.json').read_text(encoding='utf8'))['entries']
found=[]
for e in g:
 needle=norm(e['opening']).rstrip('-')
 at=t.find(needle)
 found.append((e,at))
for i,(e,at)in enumerate(found):
 end=found[i+1][1]if i+1<len(found)else t.find('Acknowledgments',at)
 body=t[at:end]
 print(e['id'],'START',at,'END',end,'TAIL:',body[-360:])
Path('tmp/paper-column-flow.txt').write_text(t,encoding='utf8')
