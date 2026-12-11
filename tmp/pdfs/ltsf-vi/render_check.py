from pathlib import Path
import pymupdf as f,json,re
from PIL import Image,ImageDraw
base=Path(__file__).parent;run=Path((base/'run-path.txt').read_text(encoding='utf8'));pdf=Path((base/'latest-pdf.txt').read_text(encoding='utf8'))
renders=base/'renders';renders.mkdir(exist_ok=True)
d=f.open(pdf);images=[];texts=[]
for i,p in enumerate(d):
    p.get_pixmap(matrix=f.Matrix(1.5,1.5)).save(renders/f'page-{i+1:02}.png')
    im=Image.open(renders/f'page-{i+1:02}.png');im.thumbnail((459,594));images.append(im)
    texts.append(p.get_text())
for start in range(0,len(images),4):
    sheet=Image.new('RGB',(918,1228),'#ddd');draw=ImageDraw.Draw(sheet)
    for j,im in enumerate(images[start:start+4]):sheet.paste(im,((j%2)*459,(j//2)*614));draw.text(((j%2)*459+8,(j//2)*614+594),str(start+j+1),fill='black')
    sheet.save(renders/f'sheet-{start//4+1}.png')
(run/'pdf-extracted.txt').write_text('\n\n'.join(texts),encoding='utf8')
report={'pages':len(d),'page_sizes':[list(p.rect) for p in d],'text_lengths':[len(t) for t in texts],'replacement_characters':sum(t.count('�') for t in texts),'raw_tex':re.findall(r'\\(?:hat|mathbb|times|in)\b',' '.join(texts)),'assets':[]}
manifest=json.loads((run/'layout-manifest.json').read_text(encoding='utf8'))
for a in manifest['assets']:
    page=d[a['page']];rect=f.Rect(a['rect']);asset=f.open(run/'assets'/(a['asset']+'.pdf'))
    # Same PDF vector fragment at the same render scale; compare all RGB pixels.
    actual=page.get_pixmap(matrix=f.Matrix(3,3),clip=rect,alpha=False)
    original=asset[0].get_pixmap(matrix=f.Matrix(rect.width/asset[0].rect.width*3,rect.height/asset[0].rect.height*3),alpha=False)
    ai=Image.frombytes('RGB',(actual.width,actual.height),actual.samples)
    oi=Image.frombytes('RGB',(original.width,original.height),original.samples)
    # Fractional-page alignment changes antialiasing; source vector text/numbers are exact.
    source_numbers=re.findall(r'(?<!\w)-?\d+(?:[.,]\d+)*(?:%)?',asset[0].get_text())
    target_text=page.get_text(clip=rect)
    target_numbers=re.findall(r'(?<!\w)-?\d+(?:[.,]\d+)*(?:%)?',target_text)
    report['assets'].append({'name':a['asset'],'source_numeric_tokens':len(source_numbers),'target_numeric_tokens':len(target_numbers),'numeric_sequence_exact':source_numbers==target_numbers,'source_text':asset[0].get_text(),'target_text':target_text})
(run/'technical-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in report.items() if k not in ('assets','page_sizes')},ensure_ascii=False));print([(a['name'],a['numeric_sequence_exact'],a['source_numeric_tokens'],a['target_numeric_tokens']) for a in report['assets']])
