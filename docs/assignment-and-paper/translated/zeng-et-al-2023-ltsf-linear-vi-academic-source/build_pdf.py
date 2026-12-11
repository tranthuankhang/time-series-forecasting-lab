"""Native Windows academic PDF builder. Run with Python, PyMuPDF and mistune.
Inputs: output_chunk*.md and assets; regenerates article.md/html and a new PDF.
"""
import pathlib,re,json,html,unicodedata,io
import pymupdf as f
import mistune
BASE=pathlib.Path(__file__).resolve().parent
if (BASE/'run-path.txt').exists(): RUN=pathlib.Path((BASE/'run-path.txt').read_text(encoding='utf8'))
else: RUN=BASE
OUT=RUN.parent
NAME='zeng-et-al-2023-ltsf-linear-vi-academic'
fontroot=pathlib.Path('C:/Windows/Fonts')
archive=f.Archive(str(RUN))
for fn in ['times.ttf','timesbd.ttf','timesi.ttf','timesbi.ttf']:
    archive.add(str(fontroot/fn),fn)
CSS='''
@font-face{font-family:Academic;src:url(times.ttf)}
@font-face{font-family:Academic;src:url(timesbd.ttf);font-weight:bold}
@font-face{font-family:Academic;src:url(timesi.ttf);font-style:italic}
@font-face{font-family:Academic;src:url(timesbi.ttf);font-style:italic;font-weight:bold}
body{font-family:Academic;font-size:10pt;line-height:1.15;margin:0;color:#000}
p{margin:0 0 5pt;text-align:justify} h1{font-size:17pt;line-height:1.16;margin:0 0 12pt;text-align:center}
h2{font-size:11.5pt;line-height:1.15;margin:10pt 0 5pt;text-align:center}
h3{font-size:10.5pt;line-height:1.15;margin:7pt 0 4pt}
h4{font-size:10.2pt;margin:6pt 0 3pt} ul,ol{margin:3pt 0 6pt;padding-left:13pt}
li{margin:0 0 4pt;text-align:justify} img{max-width:100%} .caption{font-size:9.3pt;line-height:1.13}
.legend{font-size:8.9pt;line-height:1.12} .front p{text-align:center;font-size:11pt;margin-bottom:5pt}
.asset-text{font-size:8.9pt;line-height:1.1}.asset-text li{margin-bottom:2pt}.asset-text p{margin-bottom:3pt}
.foot{font-size:8.7pt;line-height:1.1} a{color:#000;text-decoration:none}
'''
mdrender=mistune.create_markdown(escape=False)
def mathhtml(tex):
    t=tex.strip()
    t=re.sub(r'\\(?:widehat|hat)\s*\{?X\}?','X̂',t)
    t=re.sub(r'\\mathbb\{R\}','ℝ',t)
    for a,b in [('\\times','×'),('\\in','∈'),('\\gg','≫'),('\\ldots','...'),('\\cdots','...'),('\\sim','∼'),('\\leq','≤'),('\\geq','≥'),('\\{','{'),('\\}','}'),('\\,',' '),('\\!','')]:t=t.replace(a,b)
    t=re.sub(r'\\(?:mathbf|mathrm|mathcal)\{([^{}]*)\}',r'\1',t)
    t=html.escape(t)
    t=re.sub(r'\^\{([^{}]*)\}',r'<sup>\1</sup>',t)
    t=re.sub(r'_\{([^{}]*)\}',r'<sub>\1</sub>',t)
    t=re.sub(r'\^([A-Za-z0-9])',r'<sup>\1</sup>',t)
    t=re.sub(r'_([A-Za-z0-9])',r'<sub>\1</sub>',t)
    return '<span class="math">'+t+'</span>'
def tohtml(md):
    md=re.sub(r'\$\$?(.*?)\$\$?',lambda m:mathhtml(m.group(1)),md,flags=re.S)
    s=mdrender(md)
    s=re.sub(r'<p>((?:Hình|Bảng) \d+[^<]*(?:<(?!/p>)[\s\S])*?)</p>',r'<p class="caption">\1</p>',s) if False else s
    s=re.sub(r'<p>(?=(?:Hình|Bảng) \d)', '<p class="caption">',s)
    s=re.sub(r'<p>(?=(?:<strong>)?(?:Chú giải|Nhãn|Ghi chú))','<p class="legend">',s)
    s=s.replace('<p><sup>1</sup>Do giới hạn','<p class="foot"><sup>1</sup>Do giới hạn')
    s=s.replace('<p>*Các tác giả này','<p class="foot">*Các tác giả này')
    return s

parts=[unicodedata.normalize('NFC',(RUN/f'output_chunk{i:04}.md').read_text(encoding='utf8')) for i in range(1,4)]
text='\n\n'.join(parts)
def join_continuation(start_marker,end_marker):
    global text
    match=re.search(r'<!-- '+re.escape(end_marker)+r' -->\s*([^\n]+)',text)
    if not match:raise RuntimeError('Missing continuation '+end_marker)
    continuation=match.group(1)
    text=text[:match.start()]+text[match.end():]
    match=re.search(r'<!-- '+re.escape(start_marker)+r' -->\s*([^\n]+)',text)
    if not match:raise RuntimeError('Missing start '+start_marker)
    # A heading can occur directly after the source marker; find its last prose paragraph.
    end=text.find('<!--',match.end())
    if end<0:end=len(text)
    before=text[:end].rstrip()
    text=before+' '+continuation+'\n\n'+text[end:]
join_continuation('2-13','3-21')
join_continuation('3-29','4-22')
join_continuation('5-5','5-15')
join_continuation('5-20','6-11')
join_continuation('6-24','7-14')
# Restore the sentence split by source page/chunk boundaries without adding content.
text=re.sub(r'(chúng tôi)\s*(?:<!--[^>]*-->\s*)*\n+(so sánh)',r'\1 \2',text,flags=re.I)
(RUN/'article.md').write_text(text+'\n\n## Tài liệu tham khảo\n\n'+(RUN/'references-original.txt').read_text(encoding='utf8'),encoding='utf8')
text=re.sub(r'<!--.*?-->','',text,flags=re.S)
text=re.sub(r'\n{3,}','\n\n',text).strip()
# Mark pictures separately so that source vector data can be placed without rasterization.
regions=json.loads((RUN/'asset-regions.json').read_text())
blocks=re.split(r'\n\s*\n',text)
units=[];i=0
while i<len(blocks):
    b=blocks[i].strip()
    m=re.search(r'!\[[^\]]*\]\(assets/(\w+)\.png\)',b)
    if not m:units.append(('text',b));i+=1;continue
    name=m.group(1);i+=1;following=[]
    while i<len(blocks):
        s=blocks[i].strip()
        # Captions and the immediate translated label gloss stay with each source asset.
        plain=re.sub(r'[*_#]','',s)
        if re.match(r'^(Hình|Bảng) \d|^(Chú giải|Nhãn|Ghi chú|Dịch nhãn|Các nhãn)',plain) or (following and s.startswith(('- ','| '))):
            following.append(s);i+=1
        else:break
    units.append(('asset',name,'\n\n'.join(following)))

# Title and author block precede the two-column body.
front=[]
while units and units[0][0]=='text' and not re.match(r'^#{1,4}\s+Tóm tắt',units[0][1],re.I):front.append(units.pop(0)[1])
if len(front)>8:raise RuntimeError('Could not find abstract heading')
front_html='<div class="front">'+tohtml('\n\n'.join(front))+'</div>'
html_body=front_html+'\n'+''.join(tohtml(u[1]) if u[0]=='text' else '<div class="figure"><img src="assets/'+u[1]+'.png"/>'+tohtml(u[2])+'</div>' for u in units)
(RUN/'article.html').write_text('<!doctype html><html lang="vi"><meta charset="utf-8"><title>Transformer có hiệu quả trong dự báo chuỗi thời gian?</title><style>'+CSS+'body{max-width:1050px;margin:35px auto}.figure img{display:block;margin:auto;max-width:100%} @media print{body{column-count:2;column-gap:27pt} .front{column-span:all}}</style><body>'+html_body+'<h2>Tài liệu tham khảo</h2><pre style="white-space:pre-wrap">'+html.escape((RUN/'references-original.txt').read_text(encoding='utf8'))+'</pre></body></html>',encoding='utf8')
buf=io.BytesIO();writer=f.DocumentWriter(buf)
PAGE=f.Rect(0,0,612,792);TOP=54;BOTTOM=714
page_index=-1;dev=None;col=0;y=TOP;band_top=TOP;has_columns=False
placements=[];toc=[]
def newpage():
    global dev,page_index,col,y,band_top,has_columns
    if dev is not None:writer.end_page()
    dev=writer.begin_page(PAGE);page_index+=1;col=0;y=TOP;band_top=TOP;has_columns=False
def nextcol():
    global col,y
    if col==0:col=1;y=band_top
    else:newpage()
def record(pos):
    if pos.heading and pos.open_close&1 and pos.text:toc.append([min(3,max(1,pos.heading-1)),pos.text,page_index+1])
def flow(htmltext,wide=False):
    global y,has_columns
    st=f.Story(htmltext,user_css=CSS,archive=archive)
    tries=0
    while True:
        x0,x1=(54,558) if wide else ((54,292.5) if col==0 else (319.5,558))
        if BOTTOM-y<24:
            nextcol();continue
        more,filled=st.place(f.Rect(x0,y,x1,BOTTOM))
        if filled[3]<=y+0.1 and more:
            nextcol();tries+=1
            if tries>4:raise RuntimeError('Unplaceable text '+htmltext[:200])
            continue
        st.element_positions(record);st.draw(dev);y=filled[3]
        if not wide:has_columns=True
        if not more:break
        if wide:newpage()
        else:nextcol()

newpage()
flow('<p style="font-size:8pt;text-align:center">Hội nghị AAAI lần thứ ba mươi bảy về Trí tuệ nhân tạo (AAAI-23)</p>',True)
y=92;flow(front_html,True);band_top=y+16;y=band_top
for u in units:
    if u[0]=='text':
        flow(tohtml(u[1]));continue
    _,name,caption=u
    n,box=regions[name];r=f.Rect(box);wide=r.width>400
    width=504 if wide else min(238.5,r.width)
    height=width*r.height/r.width
    caphtml='<div class="asset-text">'+tohtml(caption)+'</div>'
    measure=f.Story(caphtml,user_css=CSS,archive=archive)
    _,filled=measure.place(f.Rect(0,0,width,2000));caph=filled[3]
    required=height+caph+10
    if wide:
        if has_columns or col or y+required>BOTTOM:newpage()
    elif y+required>BOTTOM:nextcol()
    if required>BOTTOM-TOP:raise RuntimeError(f'Asset too tall: {name} {required}')
    x0=54 if wide or col==0 else 319.5
    placements.append({'asset':name,'page':page_index,'rect':[x0,y,x0+width,y+height]})
    y+=height+4
    flow(caphtml,wide)
    y+=7
    if wide:band_top=y;col=0
    else:has_columns=True
writer.end_page();writer.close()
doc=f.open(stream=buf.getvalue(),filetype='pdf')
for p in placements:
    a=f.open(RUN/'assets'/(p['asset']+'.pdf'))
    doc[p['page']].show_pdf_page(f.Rect(p['rect']),a,0)
ref=f.open(RUN/'assets'/'references.pdf');doc.insert_pdf(ref)
doc[-1].insert_font(fontname='vnb',fontfile=str(fontroot/'timesbd.ttf'))
doc[-1].insert_textbox(f.Rect(54,54,292,70),'Tài liệu tham khảo',fontname='vnb',fontsize=11.5,align=1)
for i,p in enumerate(doc):
    p.insert_font(fontname='vn',fontfile=str(fontroot/'times.ttf'))
    p.insert_textbox(f.Rect(54,732,558,750),str(i+1),fontname='vn',fontsize=9,align=1)
doc.set_metadata({'title':'Transformer có hiệu quả trong dự báo chuỗi thời gian không?','author':'Ailing Zeng; Muxi Chen; Lei Zhang; Qiang Xu','subject':'Bản dịch tiếng Việt học thuật toàn văn từ PDF AAAI-23 do người dùng cung cấp','keywords':'LTSF, Linear, DLinear, NLinear, dự báo chuỗi thời gian','creator':'Native Windows translation workflow; PyMuPDF'})
valid_toc=[]
for row in toc:
    if not valid_toc:row[0]=1
    else:row[0]=min(row[0],valid_toc[-1][0]+1)
    valid_toc.append(row)
valid_toc.append([1,'Tài liệu tham khảo',len(doc)])
doc.set_toc(valid_toc)
pdf=OUT/(NAME+'.pdf');v=2
while pdf.exists():pdf=OUT/(NAME+f'-v{v}.pdf');v+=1
doc.subset_fonts();doc.save(pdf,garbage=4,deflate=True)
(RUN/'layout-manifest.json').write_text(json.dumps({'pdf':str(pdf),'pages':len(doc),'assets':placements,'toc':valid_toc},ensure_ascii=False,indent=2),encoding='utf8')
(BASE/'latest-pdf.txt').write_text(str(pdf),encoding='utf8')
print(json.dumps({'pdf':str(pdf),'pages':len(doc),'assets':len(placements)},ensure_ascii=False))
