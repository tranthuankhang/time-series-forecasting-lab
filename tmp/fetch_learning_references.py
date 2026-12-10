import pathlib, requests, json, re, tarfile, io, hashlib
from bs4 import BeautifulSoup
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/research/ltsf-linear-learning'
EV=OUT/'evidence'
EV.mkdir(parents=True,exist_ok=True)
S=requests.Session()
S.headers['User-Agent']='ResearchLearningMaterials/1.0'
log=[]
def get(url):
    try:
        r=S.get(url,timeout=45);r.raise_for_status()
        log.append(dict(url=url,status=r.status_code,bytes=len(r.content)))
        return r
    except Exception as e:
        log.append(dict(url=url,error=str(e)));return None
parts=[]
for doi in ['10.1609/aaai.v37i9.26317','10.1609/aaai.v35i12.17325']:
    r=get('https://api.crossref.org/works/'+doi+'/transform/application/x-bibtex')
    if r:parts.append(r.text)
for name,url in [
 ('attention','https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html'),
 ('autoformer','https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html'),
 ('fedformer','https://proceedings.mlr.press/v162/zhou22g.html'),
 ('pyraformer','https://raw.githubusercontent.com/ant-research/Pyraformer/master/README.md'),
 ('skills','https://arxiv.org/abs/2609.00065')]:
    r=get(url)
    if not r:continue
    (EV/(name+'-record.html')).write_text(r.text,encoding='utf8')
    soup=BeautifulSoup(r.text,'html.parser')
    if name in ['attention','autoformer']:
        link=next((a.get('href') for a in soup.find_all('a') if a.get_text(strip=True)=='Bibtex'),None)
        if link:
            rr=get(requests.compat.urljoin(url,link))
            if rr:parts.append(BeautifulSoup(rr.text,'html.parser').get_text())
    elif name=='fedformer':
        b=next((x.get_text() for x in soup.find_all(['code','pre']) if '@InProceedings' in x.get_text()),None)
        if b:parts.append(b)
    elif name=='pyraformer':
        m=re.search(r'@inproceedings\{liu2022pyraformer,[\s\S]*?\n\}',r.text)
        if m:parts.append(m.group(0).replace('year={2022}','year={2022},\nurl={https://openreview.net/forum?id=0EXmFzUn5I}'))
    else:
        title=soup.find('meta',attrs={'name':'citation_title'})
        authors=[x.get('content') for x in soup.find_all('meta',attrs={'name':'citation_author'})]
        if title and authors:
            parts.append('@misc{kassis2026skills,\n title={'+title['content']+'},\n author={'+' and '.join(authors)+'},\n year={2026},\n eprint={2609.00065},\n archivePrefix={arXiv},\n doi={10.48550/arXiv.2609.00065},\n url={https://arxiv.org/abs/2609.00065}\n}')
(OUT/'references.bib').write_text('\n\n'.join(parts)+'\n',encoding='utf8')
dest=ROOT/'tmp/arxiv/2205.13504v3';dest.mkdir(parents=True,exist_ok=True)
r=get('https://arxiv.org/src/2205.13504v3')
if r:
    (dest/'source.download').write_bytes(r.content)
    try:
        with tarfile.open(fileobj=io.BytesIO(r.content),mode='r:*') as tf:
            for member in tf.getmembers():
                target=(dest/member.name).resolve()
                if not target.is_relative_to(dest.resolve()) or member.issym() or member.islnk():raise ValueError('unsafe archive member')
            tf.extractall(dest,filter='data')
        log.append({'source_extraction':'safe tar extracted'})
    except tarfile.ReadError:
        if b'\\documentclass' in r.content:(dest/'paper.tex').write_bytes(r.content)
        else:log.append({'source_extraction':'not a recognized TeX/tar source'})
r=get('https://arxiv.org/pdf/2205.13504v3')
if r:(dest/'arxiv-v3.pdf').write_bytes(r.content)
(EV/'retrieval-log.json').write_text(json.dumps(log,indent=2,ensure_ascii=False),encoding='utf8')
print(json.dumps(log,indent=2,ensure_ascii=False))
