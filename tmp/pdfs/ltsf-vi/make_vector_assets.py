from pathlib import Path
import json,pymupdf as f
base=Path(__file__).parent
run=Path((base/'run-path.txt').read_text(encoding='utf8'))
source=Path('docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')
regions=json.loads((run/'asset-regions.json').read_text())
for name,(number,box) in regions.items():
    s=f.open(source);p=s[number-1];r=f.Rect(box)
    for outside in [f.Rect(0,0,612,r.y0),f.Rect(0,r.y1,612,792),f.Rect(0,r.y0,r.x0,r.y1),f.Rect(r.x1,r.y0,612,r.y1)]:
        p.add_redact_annot(outside,fill=False)
    p.apply_redactions(images=0,graphics=0,text=0)
    a=f.open();q=a.new_page(width=r.width,height=r.height)
    q.show_pdf_page(q.rect,s,number-1,clip=r)
    a.save(run/'assets'/f'{name}.pdf',garbage=4,deflate=True)
s=f.open(source);p=s[7]
for r in [f.Rect(0,0,612,54),f.Rect(0,714,612,792)]:p.add_redact_annot(r,fill=(1,1,1))
p.apply_redactions(images=0,graphics=0,text=0)
a=f.open();a.insert_pdf(s,from_page=7,to_page=7)
a.save(run/'assets'/'references.pdf',garbage=4,deflate=True)
(run/'references-original.txt').write_text(p.get_text(),encoding='utf8')
print('12 vector assets and original reference page saved')
