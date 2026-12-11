from pathlib import Path
import re,json,hashlib
R=Path('docs/research/ltsf-linear-learning')
p=R/'huong-dan-hoc.md';s=p.read_text(encoding='utf8')
old=(R/'backups/before-continuous-reading/huong-dan-hoc.md').read_text(encoding='utf8')
notes=[]
for m in re.finditer(r'<aside class="slide-callout"[\s\S]*?</aside>',old):
 block=m.group();n=int(re.search(r'Phục vụ slide (\d+)',block).group(1))
 if any(x['slide']==n for x in notes):continue
 speech=re.search(r'\*\*Nên nói:\*\* “([^”]+)”',block)
 avoid=re.search(r'\*\*Tránh nói quá:\*\* ([^\n]+)',block)
 note={'slide':n,'speech':speech.group(1),'note':avoid.group(1)};notes.append(note)
 plain='**'+note['speech']+'**\n\n*Lưu ý khi nói slide '+str(n)+':* '+note['note']
 s=s.replace(plain,f'<div class="presenter-note" id="slide-{n}">\n\n'+plain+'\n\n</div>',1)
# The explanation begins immediately after the single reading boundary.
s=re.sub(r'\*\*Cụm mở đầu[^\n]+?\*\* \([^\n]+?\)\. ','',s)
s=re.sub(r'\*\*Cụm chuyển[^\n]+?\*\* \([^\n]+?\)\. ','',s)
s=s.replace('**Vì sao cấu trúc này quan trọng:** ','')
s=s.replace('**Đọc đoạn mở — “In the experiments of existing Transformer-based LTSF”** (tr 3, cột phải). ', '**Đọc từ** “In the experiments of existing Transformer-based LTSF solutions…” **đến** “…the DMS strategy used in them.”\n\n')
s=re.sub(r'\*\*Khu riêng, không nằm trong PDF AAAI 8 trang\.\*\*[^\n]+\n','Các mục A–D dưới đây thuộc phụ lục arXiv v3, không nằm trong PDF AAAI đang đọc. Bảng và hình khác phiên bản được phân biệt khi giải thích.\n',s)
s=re.sub(r'^\*\*Đọc ảnhBảng9[^\n]+\n','',s,flags=re.M)
s=re.sub(r'\n{4,}','\n\n\n',s)
p.write_text(s,encoding='utf8')
(R/'evidence/presenter-notes.json').write_text(json.dumps(sorted(notes,key=lambda x:x['slide']),ensure_ascii=False,indent=2),encoding='utf8')
# Keep the renderer's math/image embedding but remove the UI that interrupted reading.
p=R/'build-html.cjs';j=p.read_text(encoding='utf8')
j=j.replace("heading(t){let plain=", "heading(t){if(renderSource==='main'&&t.depth===1)return '';let plain=")
j=j.replace('<p><a href="../../assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf#page=4" target="_blank" rel="noopener">Nguồn: PDF AAAI trang 4 ↗</a>.</p>','')
j=j.replace("function tocChildren(id){let children=entries.filter(e=>e.parent===id);", "function tocChildren(id){let children=entries.filter(e=>e.parent===id&&e.kind!=='paragraph');")
start=j.index(' for(const [i,id]of order.entries()){')
end=j.index(' const bib=',start)
j=j[:start]+" htmlMain=htmlMain.replace(/<!--\\s*PAPER_PREV_NEXT:[^>]+-->/g,'');\n"+j[end:]
lines=j.splitlines()
body=r''' const body=`<header id="dau-trang"><h1>Are Transformers Effective for Time Series Forecasting?</h1><p>Đọc theo thứ tự bài báo, với phần giải thích tiếng Việt ngay dưới từng đoạn.</p><nav class="routes"><a href="#paper-abstract">Đọc từ đầu</a><a href="#lo-trinh-slide">Tìm ý thuyết trình</a></nav></header><div class="layout"><aside><details><summary>Mục lục bài báo</summary><nav class="paper-toc">${nav}</nav></details></aside><main id="noi-dung"><article class="reading">${htmlMain}</article><details id="lo-trinh-slide" class="support"><summary>Tìm các ý cần nhấn khi nói slide 1–10</summary><nav class="slide-nav">${Array.from({length:10},(_,i)=>`<a href="#slide-${i+1}">Slide ${i+1}: đến câu đã in đậm trong bài</a>`).join('')}</nav></details><footer><a href="#dau-trang">Về đầu bài</a></footer></main></div>`;'''
for i,line in enumerate(lines):
 if line.startswith(' const body='):lines[i]=body
 if line.startswith(' const js='):lines[i]=" const js='';"
 if line.startswith(' let html='):lines[i]=line.replace('<script>${js}</script>','')
j='\n'.join(lines)+'\n'
style=r''' const continuousStyle=`.layout{grid-template-columns:205px minmax(0,900px);max-width:1200px;gap:34px}.layout>aside{top:22px;font-size:.9rem;max-height:calc(100vh - 45px)}.layout>aside summary{padding:6px 0}.reading>.paper-section{margin:0}.presenter-note{margin:22px 0;padding:0;border:0;background:none}.presenter-note p{margin:10px 0}.presenter-note p:last-child{font-size:.94rem;color:#3e5149}h2,h3,h4,.paper-section,[id^="slide-"]{scroll-margin-top:22px}.support{margin-top:32px}header{padding-bottom:24px}header h1{max-width:1000px}#tu-kiem-tra,#tra-cuu-them{margin-top:42px}.reading h2{margin-top:46px}.reading h3{margin-top:32px}.reading h5{font-size:1.04rem}.reading details{margin:20px 0}.paper-toc .kind-paragraph{display:none}@media(max-width:850px){.layout{grid-template-columns:1fr;gap:8px}.layout>aside{max-height:none;border:0;position:static;padding:0 0 12px}.layout>aside details[open]{max-height:300px;overflow:auto}}`;'''
j=j.replace(' const js=',style+'\n const js=')
j=j.replace('${calloutStyle}</style>','${calloutStyle}\n${continuousStyle}</style>')
p.write_text(j,encoding='utf8')
meta=json.loads((R/'evidence/continuous-reading.json').read_text(encoding='utf8'))
meta.update({'markdownSha256':hashlib.sha256(s.encode()).hexdigest(),'sourceLabelsVisible':False,'sidebar':'formal headings only, collapsed by default','slides':'bold sentences and short notes at relevant locations; full script remains in separate Markdown','scriptRequired':False})
(R/'evidence/continuous-reading.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
print('Continuous layout applied; compact slide notes:',len(notes))
