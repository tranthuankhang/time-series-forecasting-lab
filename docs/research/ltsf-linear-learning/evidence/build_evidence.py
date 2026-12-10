"""Local, deterministic extraction/check preparation; no model or network calls."""
from pathlib import Path
import csv, hashlib, json, re, subprocess, sys
import pymupdf

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
PDF = ROOT/'docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf'
doc = pymupdf.open(PDF)
pages = [p.get_text() for p in doc]
(OUT/'paper-pages.md').write_text(''.join(f'<!-- page: {i+1} -->\n{t}\n' for i,t in enumerate(pages)),encoding='utf-8')
# Grade remains unknown: no converter quality classifier was run.
(OUT/'paper-pages.quality.json').write_text(json.dumps({'grade':'unknown','reason':'PyMuPDF extraction; tables and formulas checked against PDF renders, not converter-graded.'}),encoding='utf-8')
preflight = subprocess.run([sys.executable,str(ROOT/'.agents/skills/academic-research-suite/ars/scripts/pdf_read_preflight.py'),str(PDF)],capture_output=True,text=True,encoding='utf-8')
(OUT/'pdf-preflight.json').write_text(preflight.stdout,encoding='utf-8')
(OUT/'pdf-preflight-stderr.txt').write_text(preflight.stderr,encoding='utf-8')
rows = re.findall(r'(96|192|336|720|24|36|48|60)\s+(\d+)%\s+((?:\d+\.\d{3}\s+){16})',pages[3])
assert len(rows)==36
datasets=['Electricity','Exchange-Rate','Traffic','Weather','ILI','ETTh1','ETTh2','ETTm1','ETTm2']
models=['Linear','NLinear','DLinear','FEDformer','Autoformer','Informer','Pyraformer','Repeat']
records=[]
for i,(h,imp,values) in enumerate(rows):
    nums=values.split(); record={'dataset':datasets[i//4],'horizon':int(h),'IMP_printed_percent':int(imp)}
    for j,m in enumerate(models):
        record[m+'_MSE']=nums[2*j];record[m+'_MAE']=nums[2*j+1]
    record['best_linear_MSE']=min(float(record[m+'_MSE']) for m in models[:3])
    record['best_transformer_MSE']=min(float(record[m+'_MSE']) for m in models[3:7])
    record['linear_strict_win']=record['best_linear_MSE']<record['best_transformer_MSE']
    record['relative_reduction_best_families_percent']=100*(record['best_transformer_MSE']-record['best_linear_MSE'])/record['best_transformer_MSE']
    records.append(record)
with (OUT/'full-table-2.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.DictWriter(f,fieldnames=list(records[0]));writer.writeheader();writer.writerows(records)
summary={'source':'Local PDF page 4, Table 2; extraction checked with table2-page.png','rows':len(records),'linear_strict_wins':sum(r['linear_strict_win'] for r in records),'exceptions':[r for r in records if not r['linear_strict_win']], 'computed_not_reported_headline':True,'rounding':'Numbers printed to three decimals; comparison uses published rounded numbers.','percent_examples':{'Traffic96_vs_FEDformer':100*(.587-.410)/.587,'Exchange720_vs_FEDformer':100*(1.195-.643)/1.195,'ILI24_vs_FEDformer':100*(3.228-1.683)/3.228,'ILI24_vs_best_Transformer':100*(1.420-1.683)/1.420,'Exchange96_shuffle_increase':100*(.133-.080)/.080}}
(OUT/'table-2-check.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
claims=[]
def add(cid,kind,claim,page,quote,numbers=(),derived=()):
    assert quote in pages[page-1], (cid,quote)
    claims.append({'id':cid,'kind':kind,'claim':claim,'evidence':[{'page':page,'quote':quote,'numbers':list(numbers)}],'derived_numbers':list(derived)})
add('method-shared','method','LTSF-Linear chia sẻ trọng số giữa các biến và không mô hình hóa tương quan không gian.',4,'Note that LTSF-Linear shares weights across different vari-\nates and does not model any spatial correlations.')
add('method-DLinear','method','DLinear tách trend bằng moving average, lấy remainder rồi dùng hai lớp tuyến tính và cộng dự báo.',4,'It first decomposes a raw data input into a\ntrend component by a moving average kernel and a re-\nmainder (seasonal) component. Then, two one-layer lin-\near layers are applied to each component, and we sum up\nthe two features to get the final prediction.')
add('method-NLinear','method','NLinear trừ giá trị cuối chuỗi trước lớp tuyến tính và cộng lại trước dự báo cuối.',5,'first subtracts the input by the last value of the se-\nquence. Then, the input goes through a linear layer, and\nthe subtracted part is added back before making the final\nprediction.')
add('design-baselines','design','Bài so sánh bốn phương pháp Transformer gồm FEDformer bản Fourier, Autoformer, Informer và Pyraformer.',5,'We\ninclude\nfour\nrecent\nTransformer-based methods: FEDformer (Fourier) (Zhou\net al. 2022), Autoformer (Xu et al. 2021), Informer (Zhou\net al. 2021), Pyraformer (Liu et al. 2021a).')
add('design-Repeat','method','Closest Repeat lặp giá trị cuối của cửa sổ nhìn lại.',5,'Closest Repeat (Repeat),\nwhich repeats the last value in the look-back window.')
add('design-table-source','design','Các cột có dấu sao do nhóm tác giả triển khai; kết quả còn lại lấy từ FEDformer.',4,'- Methods* are implemented by us; Other results are from FEDformer (Zhou et al. 2022).')
add('design-horizons','design','ILI có các horizon 24, 36, 48, 60; các bộ còn lại có 96, 192, 336, 720.',4,'ILI dataset is\nwith forecasting horizon T ∈{24, 36, 48, 60}. For the others, T ∈{96, 192, 336, 720}.', ['24','36','48','60','96','192','336','720'])
for dataset,h,cid,claim,vals in [
 ('Traffic',96,'result-traffic','Trên Traffic horizon 96, ba mô hình tuyến tính đều có MSE 0.410; FEDformer có MSE 0.587.',['96','0.410','0.587']),
 ('Exchange-Rate',720,'result-exchange','Trên Exchange-Rate horizon 720, DLinear có MSE 0.643, FEDformer 1.195 và Repeat 0.823.',['720','0.643','1.195','0.823']),
 ('ILI',24,'result-ILI-exception','Trên ILI horizon 24, NLinear có MSE 1.683 và Pyraformer có MSE 1.420; Pyraformer thấp hơn.',['24','1.683','1.420'])]:
    i=next(i for i,r in enumerate(records) if r['dataset']==dataset and r['horizon']==h)
    rh,imp,value=rows[i]; quote=rh+'\n'+imp+'% '+value if rh+'\n'+imp+'% '+value in pages[3] else None
    if quote is None:
        # Exact raw span is retained, including differing table cell whitespace.
        match=list(re.finditer(r'(96|192|336|720|24|36|48|60)\s+(\d+)%\s+((?:\d+\.\d{3}\s+){16})',pages[3]))[i]
        quote=match.group()
    add(cid,'result',claim,4,quote,vals)
    if dataset=='Traffic':
        add('derived-traffic-reduction','result','Mức giảm MSE tương đối của họ tuyến tính so với FEDformer trên Traffic là 0.30153 (phần của một đơn vị; tự tính từ số in).',4,quote,['0.410','0.587'],[{'value':'0.30153','from':'(0.587 - 0.410) / 0.587'}])
    if dataset=='Exchange-Rate':
        add('derived-exchange-reduction','result','Mức giảm MSE tương đối của DLinear so với FEDformer trên Exchange-Rate là 0.46192 (phần của một đơn vị; tự tính từ số in).',4,quote,['0.643','1.195'],[{'value':'0.46192','from':'(1.195 - 0.643) / 1.195'}])
add('result-fig4-protocol','design','Hình 4 dùng horizon cố định 720 trên Electricity; trục ngang là look-back, trục dọc là MSE.',6,'Figure 4: The MSE results (Y-axis) of models with different\nlook-back window sizes (X-axis) of long-term forecasting\n(T=720) on Electricity.',['4','720'])
add('result-fig3-caption','design','Chú thích Hình 3 ghi look-back 96 và horizon 192 trên Electricity.',5,'Figure 3: Illustration of the long-term forecasting outputs\n(Y-axis) of five models with an input length L=96 and output\nlength T=192 (X-axis) on Electricity.',['3','96','192'])
add('result-fig3-body','limitation','Lời văn mô tả Hình 3 lại ghi horizon 336, khác với chú thích.',5,'output horizon is 336 steps, Transformers fail to capture the\nscale and bias of the future data .',['3','336'])
add('design-shuffle','design','Thử nghiệm xáo trộn có Shuf. toàn chuỗi và Half-Ex. đổi hai nửa; tác giả chạy năm lần.',7,'Table 5: The MSE comparisons of models when shuffling the raw input sequence. Shuf. randomly shuffles the input sequence.\nHalf-EX. randomly exchanges the first half of the input sequences with the second half. We run five times.',['5'])
add('result-short-training','limitation','Thử nghiệm giảm dữ liệu huấn luyện không cho phép kết luận nên dùng ít dữ liệu hơn.',7,'While we cannot conclude that we\nshould use fewer data for training, it demonstrates that the\ntraining data scale is not the limiting reason.')
add('design-efficiency','design','Bảng 8 đo hiệu quả trên Electricity với look-back 96, horizon 720; thời gian suy luận trung bình năm lần.',7,'Transformers under L=96 and T=720 on the Electricity.\nMACs are the number of multiply-accumulate operations.\nThe inference time averages 5 runs.',['8','96','720','5'])
add('limitation-capacity','limitation','Tác giả thừa nhận LTSF-Linear có dung lượng mô hình hạn chế và chỉ là baseline đơn giản cạnh tranh.',7,'Future work. LTSF-Linear has a limited model capacity,\nand it merely serves a simple yet competitive baseline with\nstrong interpretability for future research.')
(OUT/'card.json').write_text(json.dumps({'paper':'paper-pages.md','title':doc.metadata['title'],'claims':claims},ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Bảng nhận định có căn cứ theo trang','','Trạng thái: bản nháp đã kiểm cơ học; xem `card-check.json` và verdict phản biện riêng nếu có. Các trích dẫn dưới đây lấy trực tiếp lớp văn bản PDF, không dịch ngược từ lời diễn giải. Số tự tính được tách riêng.','','| ID / loại | Nhận định | Trang và nguyên văn | Số in / số tự tính |','|---|---|---|---|']
for c in claims:
    ev=c['evidence'][0]
    quoted=ev['quote'].replace('\n',' ').replace('|','\\|')
    numbers=', '.join(ev['numbers']) or 'Không dùng số'
    derived='; '.join(str(d['value'])+' = '+d['from'] for d in c['derived_numbers'])
    lines.append('| '+c['id']+' / '+c['kind']+' | '+c['claim']+' | Tr.'+str(ev['page'])+': “'+quoted+'” | '+numbers+('; **Tự tính:** '+derived if derived else '')+' |')
(OUT/'claims.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Prepared',len(records),'rows;',len(claims),'claims;',summary['linear_strict_wins'],'strict wins. SHA256',hashlib.sha256(PDF.read_bytes()).hexdigest())
