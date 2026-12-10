import pathlib,re,json
from bs4 import BeautifulSoup
R=pathlib.Path(__file__).resolve().parents[1];O=R/'docs/research/ltsf-linear-learning';E=O/'evidence'
p=O/'references.bib';s=p.read_text(encoding='utf8')
t=(E/'pyraformer-record.html').read_text(encoding='utf8')
m=re.search(r'@inproceedings\{liu2022pyraformer,[\s\S]*?\n\s*\}',t)
assert m
s+='\n'+m.group(0).replace('year={2022}','year={2022},\n    url={https://openreview.net/forum?id=0EXmFzUn5I}')+'\n'
s=s.replace('pages = {},\n','')
s=s.replace('Zeng_2023','zeng2023ltsf').replace('Zhou_2021','zhou2021informer').replace('NIPS2017_3f5ee243','vaswani2017attention').replace('NEURIPS2021_bcc0d400','wu2021autoformer').replace('pmlr-v162-zhou22g','zhou2022fedformer')
# ArXiv authors/title have been read from the identified landing record and local source.
s+='\n@misc{zeng2022arxivv3,\n author={Zeng, Ailing and Chen, Muxi and Zhang, Lei and Xu, Qiang},\n title={Are Transformers Effective for Time Series Forecasting?},\n year={2022},\n eprint={2205.13504},\n archivePrefix={arXiv},\n version={3},\n url={https://arxiv.org/abs/2205.13504v3},\n note={Version 3, 17 August 2022; supplementary source, distinct from AAAI 2023 PDF}\n}\n'
p.write_text(s,encoding='utf8')
