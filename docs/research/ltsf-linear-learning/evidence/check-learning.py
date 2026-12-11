"""Check teaching arithmetic, slide titles, published-cell count; no model training."""
from pathlib import Path
import csv,json,re,hashlib
from fractions import Fraction as F
root=Path(__file__).resolve().parent.parent
x=[F(2),F(4),F(8)]
W=[[F(0),F(1,2),F(1,2)],[F(0),F(0),F(1)]]
b=[F(1),F(2)]
def mul(A,z):return [sum(a*v for a,v in zip(row,z)) for row in A]
def add(a,b):return [u+v for u,v in zip(a,b)]
lin=add(mul(W,x),b)
nlin=[v+x[-1] for v in add(mul(W,[v-x[-1] for v in x]),b)]
pad=[x[0],*x,x[-1]]
m=[sum(pad[j:j+3])/3 for j in range(3)]
r=[a-v for a,v in zip(x,m)]
dlin=add(add(mul(W,m),b),mul([[2*v for v in row] for row in W],r))
assert lin==nlin==[F(7),F(10)]
assert m==[F(8,3),F(14,3),F(20,3)]
assert r==[F(-2,3),F(-2,3),F(4,3)]
assert dlin==[F(22,3),F(34,3)]
assert 96*(336+1)==32352 and 2*96*(336+1)==64704
assert 2*720*(96+1)==139680
rows=list(csv.DictReader((root/'evidence/full-table-2.csv').open(encoding='utf-8-sig')))
models=['Linear','NLinear','DLinear','FEDformer','Autoformer','Informer','Pyraformer','Repeat']
wins=0;bad=[]
for row in rows:
 a=min(float(row[k+'_MSE']) for k in models[:3]);z=min(float(row[k+'_MSE']) for k in models[3:7]);wins+=a<z
 for k in models:
  mse=float(row[k+'_MSE']);mae=float(row[k+'_MAE'])
  # Allow rounding in three-decimal cells before treating as a warning.
  if (mae-0.0005)**2>mse+0.0005:bad.append({'dataset':row['dataset'],'horizon':row['horizon'],'model':k,'MSE':mse,'MAE':mae})
assert len(rows)==36 and wins==35
slides=(root/'huong-dan-thuyet-trinh-slide-01-10.md').read_text(encoding='utf8')
original=(root.parents[2]/'presentation/noi-dung-slide.md').read_text(encoding='utf8')
titles=re.findall(r'^## Slide (\d+) · (.+)$',slides,re.M)
source_titles=re.findall(r'^### Slide (\d+) · (.+)$',original,re.M)[:10]
assert titles==source_titles and len(titles)==10
main=(root/'huong-dan-hoc.md').read_text(encoding='utf8')
for n,_ in titles:assert 'class="presenter-note" id="slide-'+n+'"' in main
report={'status':'pass','scope':'arithmetic, title/label coverage, transcribed published cells; no training','teaching_example':{'Linear':list(map(str,lin)),'NLinear':list(map(str,nlin)),'DLinear':list(map(str,dlin))},'table2_rows':len(rows),'best_family_strict_wins':wins,'internal_metric_warnings':bad,'slide_titles_exactly_match':True,'slide_related_blocks':10,'parameters':{'one_branch_336_96':32352,'DLinear_336_96':64704,'DLinear_96_720':139680},'pdf_sha256':hashlib.sha256((root.parents[1]/'assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf').read_bytes()).hexdigest()}
(root/'evidence/learning-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False))
