from PIL import Image
from pathlib import Path
import zipfile,json,hashlib
base=Path(__file__).parent;p=base/'poppler'
files=sorted(p.glob('page-*.png'));assert len(files)==12
images=[Image.open(x).resize((459,594)) for x in files]
for start in range(0,12,4):
    sheet=Image.new('RGB',(918,1228),'#ddd')
    for j,im in enumerate(images[start:start+4]):sheet.paste(im,((j%2)*459,(j//2)*614))
    sheet.save(p/f'sheet-{start//4+1}.png')
run=Path((base/'run-path.txt').read_text(encoding='utf8'))
pdf=Path((base/'latest-pdf.txt').read_text(encoding='utf8'))
report=json.loads((run/'verification-report.json').read_text(encoding='utf8'))
report['technical']['poppler_rendered_pages']=12
(run/'verification-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
stem='zeng-et-al-2023-ltsf-linear-vi-academic-source'
archive=run.parent/(stem+'.zip');version=2
while archive.exists():archive=run.parent/(stem+f'-v{version}.zip');version+=1
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for file in sorted(run.rglob('*')):
        if file.is_file() and not file.name.startswith('task_chunk') and file.name not in ('pdf-extracted.txt',):
            z.write(file,arcname=stem+'/'+str(file.relative_to(run)))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(json.dumps({'pdf':str(pdf.resolve()),'pdf_bytes':pdf.stat().st_size,'source_zip':str(archive.resolve()),'source_zip_bytes':archive.stat().st_size,'glossary':str((run/'glossary.md').resolve())},ensure_ascii=False))
