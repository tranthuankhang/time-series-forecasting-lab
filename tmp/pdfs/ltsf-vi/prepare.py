import json,re,pathlib,pymupdf as fitz,hashlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
BASE=pathlib.Path(__file__).parent
OUT=ROOT/'docs/assignment-and-paper/translated'
OUT.mkdir(exist_ok=True)
RUN=OUT/'zeng-et-al-2023-ltsf-linear-vi-academic-source'
if RUN.exists():
    n=2
    while RUN.with_name(RUN.name+f'-v{n}').exists():n+=1
    RUN=RUN.with_name(RUN.name+f'-v{n}')
RUN.mkdir(); (RUN/'assets').mkdir()
(BASE/'run-path.txt').write_text(str(RUN),encoding='utf8')
doc=fitz.open(ROOT/'docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf')
assets={
'figure1':(3,(53,54,559,180)),
'figure2':(3,(337,492,541,603)),
'table1':(4,(68,50,544,102)),
'table2':(4,(55,132,553,536)),
'figure3':(5,(321,51,559,217)),
'table3':(5,(353,616,524,664)),
'figure4':(6,(68,53,270,222)),
'table4':(6,(60,560,286,653)),
'table5':(7,(60,50,551,171)),
'table6':(7,(59,216,287,360)),
'table7':(7,(91,507,256,575)),
'table8':(7,(324,285,552,376)),
}
for name,(page,rect) in assets.items():
    doc[page-1].get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(rect)).save(RUN/'assets'/f'{name}.png')
(RUN/'asset-regions.json').write_text(json.dumps(assets,indent=2),encoding='utf8')
data=json.loads((BASE/'blocks.json').read_text(encoding='utf8'))
chunks=[]
for group in [(1,2),(3,4,5),(6,7)]:
    txt=[]
    for pi in group:
        txt.append(f'<!-- SOURCE PAGE {pi}; printed {11120+pi} -->')
        items=[]
        for b in data[pi-1]['blocks']:
            r=fitz.Rect(b['bbox'])
            if r.y0>715:continue
            if any(p==pi and fitz.Rect(rect).contains(r.tl) and fitz.Rect(rect).contains(r.br) for p,rect in assets.values()):continue
            t=b['text'].strip()
            if t in ('\x00','L2\x01'):continue
            if pi==2 and 4<=int(b['id'].split('-')[1])<=9:continue
            if pi==1 and b['id']=='1-12':continue
            t=re.sub(r'(?<=\w)-\n(?=\w)','',t)
            t=t.replace('\n',' ')
            if pi==1 and b['id']=='1-6':t+=' '+data[0]['blocks'][8]['text'].replace('-\n','').replace('\n',' ')
            if pi==1 and b['id']=='1-8':continue
            if pi==2 and b['id']=='2-10':t+=' '+data[1]['blocks'][11]['text'].replace('-\n','').replace('\n',' ')
            if pi==2 and b['id']=='2-11':continue
            if pi==2 and b['id']=='2-3':pass
            items.append((0 if r.x0<305 else 1,r.y0,t,b['id']))
        if pi==2:
            items.append((0,554.2,'## Preliminaries: TSF Problem Formulation\n\nFor time series containing $C$ variates, given historical data $X = \\{X_1^t, ..., X_C^t\\}_{t=1}^{L}$, wherein $L$ is the look-back window size and $X_i^t$ is the value of the $i$th variate at the $t$th time step. The time series forecasting task is to predict the values $\\hat X = \\{\\hat X_1^t, ..., \\hat X_C^t\\}_{t=L+1}^{L+T}$ at the $T$ future time steps. When $T > 1$, iterated multi-step (IMS) forecasting (Taieb, Hyndman et al. 2012) learns a single-step forecaster and iteratively applies it to obtain multi-step predictions. Alternatively, direct multi-step (DMS) forecasting (Chevillon 2007) directly optimizes the multi-step forecasting objective at once.','2-formula'))
        for name,(p,rect) in assets.items():
            if p==pi:
                col=0 if rect[0]<305 else 1
                # Full-width tables / figure precede both columns.
                if rect[2]-rect[0]>400: col=-1
                items.append((col,rect[1],f'![{name}](assets/{name}.png)',name))
        # Full-width captions precede column body too.
        for j,(col,y,t,bid) in enumerate(items):
            if bid in ['3-20','4-1','4-21','7-5']:items[j]=(-1,y,t,bid)
        items.sort(key=lambda x:(x[0],x[1]))
        txt.extend('<!-- '+bid+' -->\n'+t for _,_,t,bid in items)
    chunks.append('\n\n'.join(txt)+'\n')
for i,t in enumerate(chunks,1):(RUN/f'chunk{i:04}.md').write_text(t,encoding='utf8')
terms={
'time series':'chuỗi thời gian','time series forecasting':'dự báo chuỗi thời gian','long-term time series forecasting':'dự báo chuỗi thời gian dài hạn','look-back window':'cửa sổ quan sát quá khứ','forecasting horizon':'chân trời dự báo','variate':'biến','multivariate':'đa biến','univariate':'đơn biến','self-attention':'tự chú ý','multi-head self-attention':'tự chú ý đa đầu','permutation-invariant':'bất biến đối với phép hoán vị','positional encoding':'mã hoá vị trí','embedding':'biểu diễn nhúng','temporal relation':'quan hệ thời gian','temporal dependency':'phụ thuộc thời gian','trend':'xu hướng','seasonality':'tính mùa vụ','seasonal component':'thành phần mùa vụ','periodicity':'tính chu kỳ','trend-cyclical component':'thành phần xu hướng–chu kỳ','decomposition':'phân rã','regression':'hồi quy','moving average kernel':'nhân trung bình trượt','distribution shift':'dịch chuyển phân phối','baseline':'mô hình cơ sở','benchmark':'bộ dữ liệu chuẩn đánh giá','iterated multi-step forecasting':'dự báo nhiều bước lặp','direct multi-step forecasting':'dự báo nhiều bước trực tiếp','autoregressive':'tự hồi quy','inductive bias':'thiên kiến quy nạp','overfitting':'quá khớp','mean squared error':'sai số bình phương trung bình','mean absolute error':'sai số tuyệt đối trung bình','encoder':'bộ mã hoá','decoder':'bộ giải mã','ablation study':'thí nghiệm loại bỏ thành phần','inference':'suy luận','semantic correlation':'tương quan ngữ nghĩa'}
gl={'version':2,'terms':[{'id':k,'source':k,'target':v,'category':'technical','aliases':[],'gender':'unknown','confidence':'high','frequency':0,'evidence_refs':[],'notes':''} for k,v in terms.items()],'high_frequency_top_n':20,'applied_meta_hashes':{}}
(RUN/'glossary.json').write_text(json.dumps(gl,ensure_ascii=False,indent=2),encoding='utf8')
(RUN/'glossary.md').write_text('# Bảng thuật ngữ Anh–Việt\n\n| Tiếng Anh | Tiếng Việt |\n|---|---|\n'+''.join(f'| {k} | {v} |\n' for k,v in terms.items()),encoding='utf8')
(RUN/'manifest.json').write_text(json.dumps({'source_sha256':hashlib.sha256((ROOT/'docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf').read_bytes()).hexdigest(),'workflow':'Native Windows PDF fallback; translate-book conversion/build not executed','chunks':[{'id':f'chunk{i:04}','pages':list(group)} for i,group in enumerate([(1,2),(3,4,5),(6,7)],1)]},indent=2),encoding='utf8')
print(RUN)
