from pathlib import Path
import re,json,unicodedata,hashlib
base=Path(__file__).parent;run=Path((base/'run-path.txt').read_text(encoding='utf8'))
log=[]
changes={
1:{'mục tiêu của chúng ta là':'mục tiêu là','điều chúng ta chủ yếu quan tâm':'điều chủ yếu được quan tâm','ngay cả khi ta thay đổi':'ngay cả khi thay đổi','Theo hiểu biết tốt nhất của chúng tôi':'Theo hiểu biết của chúng tôi','LTSFLinear':'LTSF-Linear','các mốc thời gian':'các dấu thời gian','và các mốc thời gian':'và các dấu thời gian','(T ≫1)1.':'(T ≫1)<sup>1</sup>.','1Do giới hạn số trang':'<sup>1</sup>Do giới hạn số trang'},
2:{'một tập điểm liên tục':'một tập hợp các điểm liên tiếp','các thí nghiệm mở rộng':'các thí nghiệm sâu rộng','sai số bình phương trung bình (MSE) và sai số tuyệt đối trung bình (MAE)':'sai số bình phương trung bình (Mean Squared Error, MSE) và sai số tuyệt đối trung bình (Mean Absolute Error, MAE)','Electricity Transformer Temperature — nhiệt độ máy biến áp điện':'Electricity Transformer Temperature - nhiệt độ máy biến áp điện'},
3:{'với trọng số thay đổi linh hoạt':'với trọng số thay đổi động','mô-đun':'mô đun'}
}
for i in range(1,4):
    p=run/f'output_chunk{i:04}.md';s=p.read_text(encoding='utf8')
    before=hashlib.sha256(p.read_bytes()).hexdigest()
    for old,new in changes[i].items():
        if old in s:s=s.replace(old,new);log.append({'chunk':i,'old':old,'new':new})
    if i==1:
        s=s.replace('• Theo hiểu biết','- Theo hiểu biết').replace(' • Để kiểm chứng','\n- Để kiểm chứng').replace(' • Chúng tôi tiến hành','\n- Chúng tôi tiến hành')
    s=unicodedata.normalize('NFC',s)
    p.write_text(s,encoding='utf8')
    log.append({'chunk':i,'before_sha256':before,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(run/'editorial-log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf8')
# Metadata capture is custom native fallback bookkeeping, not translate-book run_state.
state={'workflow':'native Windows PDF fallback','pipeline_executed':False,'chunks':[]}
for i in range(1,4):
    p=run/f'output_chunk{i:04}.md';meta=run/f'output_chunk{i:04}.meta.json'
    m=json.loads(meta.read_text(encoding='utf8'))
    state['chunks'].append({'id':f'chunk{i:04}','translation_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'meta_sha256':hashlib.sha256(meta.read_bytes()).hexdigest(),'meta':m,'status':'translated; two agent passes; parent editorial review'})
(run/'translation-state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf8')
print('Editorial edits saved')
