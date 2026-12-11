from pathlib import Path
import re
base=Path(__file__).parent;run=Path((base/'run-path.txt').read_text(encoding='utf8'))
for i in [2,3]:
    path=run/f'output_chunk{i:04}.md';s=path.read_text(encoding='utf8')
    s=re.sub(r'^- Tên (?:mô hình|bộ dữ liệu|mô hình và bộ dữ liệu) giữ nguyên:.*\n','',s,flags=re.M)
    s=re.sub(r'^Chú giải chữ trong hình: Transformer, Informer, Autoformer, FEDformer, Pyraformer, Linear, NLinear và DLinear là tên các mô hình, được giữ nguyên\.\n','',s,flags=re.M)
    s=s.replace('Chú giải chữ trong bảng: Methods: các phương pháp; Informer, Att.-Linear, Embed + Linear và Linear: tên các mô hình hoặc biến thể, được giữ nguyên; Exchange và ETTh1: tên bộ dữ liệu, được giữ nguyên.','Chú giải chữ trong bảng: Methods: các phương pháp.')
    s=s.replace('; Linear, FEDformer, Autoformer và Informer: tên mô hình, được giữ nguyên; Exchange và ETTh1: tên bộ dữ liệu, được giữ nguyên.','.')
    s=s.replace('; Traffic: tên bộ dữ liệu, được giữ nguyên; FEDformer, Autoformer và Informer: tên mô hình, được giữ nguyên.','.')
    s=s.replace('; FEDformer và Autoformer: tên mô hình, được giữ nguyên.','.')
    s=s.replace('; DLinear, Transformer, Informer, Autoformer, Pyraformer và FEDformer: tên mô hình, được giữ nguyên','')
    s=s.replace(' Các ký hiệu đơn vị G, K, M, ms và MiB được giữ nguyên.','')
    path.write_text(s,encoding='utf8')
# Remove the original heading only, leaving every bibliographic entry unchanged.
import pymupdf as f
p=run/'assets'/'references.pdf';d=f.open(p)
for r in d[0].search_for('References'):d[0].add_redact_annot(r,fill=(1,1,1))
d[0].apply_redactions(images=0,graphics=0,text=0)
d.saveIncr()
(run/'references-original.txt').write_text(d[0].get_text(),encoding='utf8')
print('Redundant proper-name legends removed; reference heading translated by builder')
