from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent
S=json.loads((R/'evidence/paper-structure.json').read_text(encoding='utf8'))
M=json.loads((R/'evidence/guided-structure.json').read_text(encoding='utf8'))
objects=[]
for kind,vals in S['objects'].items():
 if kind=='baselineFormula': vals=[vals]
 for x in vals:
  label=('Hình '+str(x['number'])) if kind=='figures' else ('Bảng '+str(x['number'])) if kind=='tables' else 'Công thức không đánh số: X̂ᵢ=WXᵢ'
  objects.append({**x,'label':label,'id':'paper-'+x['belongsTo']})
for e in M['entries']:
 e['objects']=[o['label']+' (PDF tr.'+','.join(map(str,o['pages']))+')' for o in objects if o['id']==e['id']]
 if e['id']=='paper-linear':e['objects']+=['Hình2 (tr3), theo mục cha Baseline']
 if e['id']=='paper-decoders':e['objects']+=['Hình1 (tr3), theo mục cha Transformer-Based LTSF Solutions']
 if e['id']=='app-c1':e['objects']=['Bảng9v3 (PDFv3 tr11)']
 if e['id']=='app-c2':e['objects']=['Hình6v3 (PDFv3 tr12)']
 if e['id']=='app-d1':e['objects']=['Hình5v3 (PDFv3 tr11)']
 if e['id']=='app-d3':e['objects']=['Hình7v3 (PDFv3 tr13)']
 if e['id']=='paper-dlinear':e['objects']+=['Diễn giải từ code: MA25, padding, hai nhánh; ví dụ giảng dạy K3; suy luận affine và tham số']
 if e['id']=='paper-nlinear':e['objects']+=['Diễn giải từ code: trừ/cộng mốc cuối; suy luận dịch mức']
 if e['id']=='paper-preliminaries':e['objects']+=['Ký hiệu L×C→T×C; batch; IMS/DMS; hình ETTh2 của dự án']
 if e['id']=='paper-metrics':e['objects']+=['MAE/MSE, trung bình theo cửa sổ×horizon×kênh; z-score theo code']
(R/'evidence/guided-structure.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')
rows=['# Bao phủ và bản đồ cấu trúc của bản đọc có hướng dẫn','',
'Nguồn chính: PDF AAAI8trang; hash và preflight không đổi. Số trang là trang vật lý PDF. Tất cả mục/phương trình trong PDF chính không đánh số. Mã paper-.../app-... là mã tài liệu học. Cấp dưới đây lấy từ cây đã trích `paper-structure.json`; kind=paragraph là mốc đoạn, không phải heading chính thức. Phụ lục arXivv3 có cây riêng ở `appendix-structure.json`.','',
'| Mục/đoạn gốc | Cấp và loại | Trang nguồn | Đoạn giải thích | Hình/bảng/công thức | Slide |','|---|---|---|---|---|---|']
for e in M['entries']:
 rows.append('| '+e['original']+' | '+str(e['level'])+' / '+e['kind']+' | '+e['source']+' '+','.join(map(str,e['pages']))+' | [Mở #'+e['id']+'](../index.html#'+e['id']+') | '+'; '.join(e['objects'])+' | '+','.join(map(str,e['slides']))+' |')
rows+=['','## Kiểm tra phủ đối tượng','',
'Cả4hình,8bảng và công thức gốc không đánh số đều có mốc lập luận cụ thể. Bảng1/2 float ởtr4 trước heading Experiments tr5;Hình4 float tr6 nhưng đoạn đặt vấn đề bắt đầu tr5. Table9/Fig5v3 ởtr11;Fig6v3 tr12;Fig7v3 tr13. Vị trí vật lý không làm thay đổi mục giải thích.','',
'## Giữ chiều sâu và giới hạn','',
'Các phép tính Linear/NLinear/DLinear,shape,bias,padding,shift,MAE/MSE và suy luận affine được tái dùng,đặt dưới đúng mục Baseline hoặc ExperimentalSettings. Không gọi chúng là Eq.(1)…của tác giả. Mọi mục chính và cụm thực nghiệm có diễn giải,điều kiện,câu tự kiểm cùng đáp án;kiến thức cốt lõi không bị thay bằng liên kết.','',
'Nguồn/citation/card không đổi nên dùng biên nhận cũ theohash,không chạy lại mạng. Card19claims từng qua checker+review cùng họmôhình khácphiên;đây khôngphải kiểmngười học hoặc xác nhận thựcnghiệm. Không tái lập huấnluyện. Cảnh báo ETTm5/15,Hình3T192/336,Table5AverageDrop,PyraformerMSE/MAEvàkhácbiệtphiênbản được giữ.','']
(R/'evidence/coverage.md').write_text('\n'.join(rows),encoding='utf8')
# Replace only the new navigation appendix of the existing comparison, preserve all numerical audit.
p=R/'doi-chieu-paper-slide.md';text=p.read_text(encoding='utf8')
marker='## Bản đồ hai chiều: paper ↔ phần học ↔ slide'
base=text.split(marker,1)[0].rstrip()
lines=[marker,'','Mở các liên kết dưới đây trong HTML; đây là bản đồ hỗ trợ, không thay nhãn Nguồn ở từng cụm.','',
'| Slide | Mục/đoạn cần học |','|---|---|']
byid={e['id']:e for e in M['entries']}
for n,ids in M['slideMap'].items():
 lines.append('| '+n+' | '+'; '.join('['+byid[i]['original']+'](index.html#'+i+')' if i in byid else '[Ngữ cảnh nhóm, không phải mục paper](index.html#'+i+')' for i in ids)+' |')
lines+=['','| Mục/đoạn paper | Trang | Giải thích và đối tượng | Slide |','|---|---|---|---|']
for e in M['entries']:
 if e['slides']:lines.append('| '+e['original']+' | '+e['source']+' '+','.join(map(str,e['pages']))+' | [Đọc tại chỗ](index.html#'+e['id']+') — '+'; '.join(e['objects'])+' | '+','.join(map(str,e['slides']))+' |')
p.write_text(base+'\n\n'+'\n'.join(lines)+'\n',encoding='utf8')
print('maps updated:',len(M['entries']),'reading stops;',len(objects),'original main-paper objects')
