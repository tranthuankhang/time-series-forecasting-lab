from pathlib import Path
import json,hashlib
import pymupdf
from PIL import Image,ImageOps,ImageDraw
R=Path(__file__).resolve().parent.parent
source=R.parents[1]/'assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf'
d=pymupdf.open(source)
crops={1:(4,(50,50,562,127)),3:(5,(316,615,562,684)),4:(6,(50,560,297,684)),5:(7,(50,51,562,202)),6:(7,(50,216,297,403)),7:(7,(50,507,297,596)),8:(7,(316,284,562,429))}
receipt=[];thumbs=[]
for n,(page,rect) in crops.items():
 out=R/'assets'/f'paper-table-{n}.png'
 clip=pymupdf.Rect(rect)
 d[page-1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=clip).save(out)
 receipt.append({'table':n,'page':page,'rect':rect,'file':str(out.relative_to(R)),'text':d[page-1].get_text(clip=clip)})
 im=Image.open(out).convert('RGB');im.thumbnail((760,560));frame=Image.new('RGB',(780,590),'white');frame.paste(im,(10,30));ImageDraw.Draw(frame).text((10,8),f'Table {n}, PDF page {page}',fill='black');thumbs.append(frame)
montage=Image.new('RGB',(1560,590*4),'#ddd')
for i,im in enumerate(thumbs):montage.paste(im,((i%2)*780,(i//2)*590))
montage.save(R/'evidence/source-tables-contact.png')
(R/'evidence/source-table-crops.json').write_text(json.dumps({'pdfSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'crops':receipt},ensure_ascii=False,indent=2),encoding='utf8')
print('Cropped',len(crops),'tables with original headings and captions')
