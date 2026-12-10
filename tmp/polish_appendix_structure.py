import json,pathlib
p=pathlib.Path('docs/research/ltsf-linear-learning/evidence/appendix-structure.json')
d=json.loads(p.read_text(encoding='utf8'))
replacements={
'look-back.':'look-back.', 'look-back vốn':'look-back vốn',
'môhình':'mô hình','mô hìnhnào':'mô hình nào','mô hìnhđơn':'mô hình đơn','môhìnhđó':'mô hình đó','môhình nào':'mô hình nào','mộthình':'một hình','tuyến tính,có':'tuyến tính, có',
'dựbáo':'dự báo','dự báoT':'dự báo T','dự báo xa':'dự báo xa','dự báođa':'dự báo đa','dự báođơn':'dự báo đơn','dự báoT':'dự báo T','họcđiều':'học điều',
'đối chứngnghiêm':'đối chứng nghiêm','đốichứng':'đối chứng','bằngchứng':'bằng chứng','bằng chứngMSE':'bằng chứng MSE','cấuhình':'cấu hình','cấu hìnhriêng':'cấu hình riêng','cấu hình và':'cấu hình và',
'tácgiả':'tác giả','phụlục':'phụ lục','bảnbáo':'bản báo','lậpluận':'lập luận','nguồncụcbộ':'nguồn cục bộ','giớihạn':'giới hạn','giới hạncủa':'giới hạn của','giới hạnnhận':'giới hạn nhận',
'thựcnghiệm':'thực nghiệm','thựchiện':'thực hiện','thànhphần':'thành phần','phép thửnhânquả':'phép thử nhân quả','nhânquả':'nhân quả','khảnăng':'khả năng','trọngsố':'trọng số',
'họctập':'học tập','tínhiệu':'tín hiệu','tín hiệu tươnglai':'tín hiệu tương lai','tươnglai':'tương lai','đạisố':'đại số','lịchsử':'lịch sử','lịch sửL':'lịch sử L','mốclịch':'mốc lịch','mốcgần':'mốc gần','mộthiện':'một hiện',
'trựctiếp':'trực tiếp','trựcquan':'trực quan','trực quan hóađược':'trực quan hóa được','trực quan hóađã':'trực quan hóa đã','đặctính':'đặc tính','đặcđiểm':'đặc điểm','khácnhau':'khác nhau','nhưnhau':'như nhau','độnglực':'động lực',
'horizon của':'horizon của','từngpanel':'từng panel','haibias':'hai bias','biếnđổi':'biến đổi','mứcchuỗi':'mức chuỗi','mứctuyệtđối':'mức tuyệt đối','mức cục bộriêng':'mức cục bộ riêng','trừmốc':'trừ mốc','cộngmốc':'cộng mốc','cộnglạimốc':'cộng lại mốc',
'đơnbiến':'đơn biến','đơnvị':'đơn vị','tầnsuất':'tần suất','quyđổi':'quy đổi','giátrị':'giá trị','đầura':'đầu ra','đườngtruyền':'đường truyền','phéptính':'phép tính','chiphí':'chi phí','chi phíthực':'chi phí thực',
'dunglượng':'dung lượng','nănglực':'năng lực','kếtquả':'kết quả','kết luậnmultivariate':'kết luận multivariate','phânbiệt':'phân biệt','phươngpháp':'phương pháp','hànhvi':'hành vi','độngcơ':'động cơ','giảthuyết':'giả thuyết','tínhchất':'tính chất',
'hàngW':'hàng W','ma trậnT':'ma trận T','đọcW':'đọc W','đọcảnh':'đọc ảnh','cáchhiểu':'cách hiểu','bộdữliệu':'bộ dữ liệu','dữliệu':'dữ liệu','điềukiện':'điều kiện','vídụ':'ví dụ','vịtrí':'vị trí','mỗihorizon':'mỗi horizon',
'toàncục':'toàn cục','từngcửa':'từng cửa','cửa sổrồi':'cửa sổ rồi','toàncửa':'toàn cửa','lấychính':'lấy chính','lấptrình':'lập trình','chắctương':'chắc tương','trungbình':'trung bình','phươngsai':'phương sai','độnglực':'động lực',
'nguyênnhân':'nguyên nhân','duynhất':'duy nhất','chuẩnhóa':'chuẩn hóa','huấnluyện':'huấn luyện','sauhuấn':'sau huấn','siêutham':'siêu tham','tham sốhuấn':'tham số huấn','tham sốchỉ':'tham số chỉ','tham sốhơn':'tham số hơn','tham sốvà':'tham số và',
'sốliệu':'số liệu','màulà':'màu là','màuthành':'màu thành','ảnhheatmap':'ảnh heatmap','đọclabel':'đọc label','mỗibước':'mỗi bước','bướcdự':'bước dự','cácô':'các ô','cácbộ':'các bộ','cáchoàncảnh':'các hoàn cảnh','thaymột':'thay một','thay đổiL':'thay đổi L',
'thaotác':'thao tác','hàmsố':'hàm số','thướccủa':'thước của','bảochứng':'bảo chứng','giảmdung':'giảm dung','quákhớp':'quá khớp','thiếukhớp':'thiếu khớp','kểcả':'kể cả','làgiá':'là giá','mộtmốc':'một mốc','mỗimốc':'mỗi mốc',
'vềmốc':'về mốc','nếuhai':'nếu hai','hai meantrùngnhau':'hai mean trùng nhau','Fitlạitrêntestđểép0sẽdùngthôngtintươnglai':'Fit lại trên test để ép 0 sẽ dùng thông tin tương lai','thôngtin':'thông tin','tổngsố':'tổng số','sốnhâncộng':'số nhân cộng','bộtrọng':'bộ trọng','lớptuyến':'lớp tuyến','lớpdày':'lớp dày',
'tăngtheo':'tăng theo','giữamột':'giữa một','khôngnói':'không nói','khôngphải':'không phải','không làsuyra':'không là suy ra','suyraquan hệ':'suy ra quan hệ','phảichọn':'phải chọn','cóthể':'có thể','cókết':'có kết','cócác':'có các','cóđiều':'có điều','cóý':'có ý','cóbộ':'có bộ',
'vẫntạo':'vẫn tạo','ánhxạhiệudụng':'ánh xạ hiệu dụng','giốngnhau':'giống nhau','chứngminh':'chứng minh','đãchọn':'đã chọn','đangdựa':'đang dựa','đặtbài':'đặt bài','gắn vớimỗi':'gắn với mỗi','từquan':'từ quan','biểudiễn':'biểu diễn','bênngoài':'bên ngoài','sangphân':'sang phân','sangnhững':'sang những','sốlỗi':'số lỗi',
'khikhông':'khi không','vớimỗi':'với mỗi','vớihistory':'với history','tronglời':'trong lời','vănsohàng':'văn so hàng','hàngILIvẽIn36':'hàng ILI vẽ In36','ởHình7':'ở Hình 7','chotiếng':'cho tiếng','mẫuvẽ':'mẫu vẽ','nhấn mốc':'nhấn mốc','mộtthaotác':'một thao tác','cụthể':'cụ thể','nhậntrục':'nhận trục','chuỗi mục tiêu':'chuỗi mục tiêu',
'cho biết sauvòng':'cho biết sau vòng','các hàng':'các hàng','đó.':'đó.','củaD':'của D','D.2cầnmột':'D.2 cần một','vẽ.':'vẽ.','khiđơn':'khi đơn','ngaycảkhi':'ngay cả khi','đãđược':'đã được','đúngtrật':'đúng trật','nghĩalà':'nghĩa là','dài hơn':'dài hơn',
'sốđườngphảitính':'số đường phải tính','batch/kênhcònnâng':'batch/kênh còn nâng','thấp hơnbảo':'thấp hơn bảo','chỉlà':'chỉ là','cậpthông':'cập thông','dự báođúng':'dự báo đúng','mộtbước':'một bước','từngbộ':'từng bộ','đầu raT':'đầu ra T',
'bộETT':'bộ ETT','mỗi bộETT':'mỗi bộ ETT','haihorizon':'hai horizon','sốmốc':'số mốc','bốn horizon':'bốn horizon','mỗihorizon':'mỗi horizon','cùnglượng':'cùng lượng','íttham':'ít tham','bộ code':'bộ code','Lkhác':'L khác',
'L336':'L=336','L96':'L=96','T720':'T=720','T1không':'T=1 không','L dài':'L dài','trực tiếp nguồn':'trực tiếp nguồn','thời gian nào':'thời gian nào','MSEthấp':'MSE thấp',
'hai nhánhD':'hai nhánh D','mốc thời gian':'mốc thời gian','mức ởbộ':'mức ở bộ','mức ở bộ':'mức ở bộ',
}
def walk(x):
    if isinstance(x,dict):
        for k,v in x.items():
            if k not in ('original','opening','openingScope','id','parent','number'):x[k]=walk(v)
    elif isinstance(x,list):return [walk(v) for v in x]
    elif isinstance(x,str):
        for a,b in replacements.items():x=x.replace(a,b)
    return x
d=walk(d)
# Replace densely written explanations with plain Vietnamese, keeping exact source labels above intact.
fix={
'app-d1': {
 'whyHere':'NLinear có cùng lớp tuyến tính với Linear nhưng thêm phép trừ và cộng mốc cuối. Tác giả cần giải thích vì sao thao tác này giúp ở một số bộ dữ liệu, trong khi ít tạo khác biệt ở bộ khác.',
 'before':'Dự báo theo mức tuyệt đối có thể lệch khi trung bình test khác train. Chuẩn hóa bằng thống kê train không bắt buộc trung bình test bằng 0.',
 'explanation':'NLinear trừ mốc cuối trong mỗi cửa sổ, học độ lệch rồi cộng lại mốc đó. Hình 5 so histogram train/test ở các kênh được chọn: ETTh1, ETTh2 và ILI lệch phân bố rõ hơn Electricity. Bảng 2 và 9 cho bằng chứng sai số đi kèm. Các kết quả phù hợp giả thuyết giảm lệch mức, nhưng không chứng minh shift là nguyên nhân duy nhất. Phép dịch cố định toàn cửa sổ được khử chính xác; thay đổi phương sai hoặc động lực không được loại bỏ bằng đẳng thức đó.',
 'after':'D.2 chuyển từ lợi ích có điều kiện của NLinear sang các đặc tính kiến trúc chung của cả họ tuyến tính.'},
'app-d2': {
 'whyHere':'Sau lợi ích riêng của NLinear, tác giả nêu vì sao baseline đơn giản vẫn đáng dùng: đầu ra nhận trực tiếp lịch sử, ít tham số, có thể nhìn trọng số và ít thành phần kiến trúc.',
 'before':'Số tầng ít không tự động đồng nghĩa với mô hình yếu. Cần xét đường truyền tín hiệu, chi phí và dung lượng cùng với kết quả dự báo.',
 'explanation':'Đường truyền tín hiệu tối đa O(1) là số cạnh hoặc tầng từ một mốc lịch sử tới đầu ra; nó không tăng theo L. Đây không phải chi phí tính toán O(1): phép chiếu dày cần O(BCTL), DLinear có hai nhánh. Bảng 8 đo hiệu năng thực tế dưới cấu hình và phần cứng cụ thể. Có thể đọc W không đồng nghĩa suy ra quan hệ nhân quả. Nhận định dễ sử dụng của tác giả cũng không loại bỏ việc chọn L, kernel và tham số huấn luyện.',
 'after':'D.3 minh họa việc đọc trọng số bằng heatmap: xác định trục, màu, nhánh và giới hạn của mẫu quan sát được.'},
'app-d3': {
 'whyHere':'Nhận định diễn giải được ở D.2 cần một ví dụ cụ thể. Tác giả dùng trọng số DLinear để chỉ ra những mẫu lặp hoặc sự ưu tiên mốc gần trong lịch sử.',
 'before':'Công thức cho biết W trộn thời gian; heatmap cho thấy sau huấn luyện những hàng và cột nào có hoa văn lặp hoặc trọng số lớn.',
 'explanation':'Hình 7 ở trang 13 có trục ngang là vị trí lịch sử L, trục dọc là vị trí đầu ra T, màu là trọng số; hai nhánh remainder và trend đi theo cặp. Tác giả khởi tạo trọng số 1/L để hình mượt, không giữ chúng bằng 1/L suốt huấn luyện. Trend của Exchange-Rate nhấn mạnh mốc gần; Traffic xuất hiện mẫu liên hệ nhịp ngày và tuần. Cần đọc nhãn từng panel: lời văn nói L=96, nhưng hàng ILI ghi In36. Hai nhánh có thể có trọng số khác nhau mà vẫn tạo cùng ánh xạ hiệu dụng; không đọc màu như chứng minh nhân quả hay bảo đảm dự báo đúng.',
 'after':'Kết thúc phụ lục, trở về luận điểm chính: baseline đơn giản là mốc đối chứng cần được kiểm tra nghiêm túc. Khả năng đọc W vẫn bị giới hạn bởi dữ liệu, cấu hình và năng lực biểu diễn.'}
}
for x in d['items']:
 if x['id'] in fix:x['narrativeVN']=fix[x['id']]
 if x['id']=='app-d1':x['qa']=[{'question':'Trừ mốc cuối có thay bước fit StandardScaler trên train không?','answer':'Không. Scaler dùng thống kê train cố định; NLinear đặt gốc cục bộ riêng cho mỗi cửa sổ rồi phục hồi mức. Đó là hai thao tác khác nhau.'},{'question':'Vì sao trung bình test vẫn khác 0 sau chuẩn hóa?','answer':'Vì dùng mean và std của train: trung bình test sau biến đổi là (mean_test−mean_train)/std_train. Nó chỉ bằng 0 nếu hai trung bình bằng nhau. Fit lại trên test để ép về 0 sẽ sử dụng thông tin tương lai.'}]
 if x['id']=='app-d2':x['qa']=[{'question':'Đường truyền O(1) có nghĩa dự báo 720 bước nhanh như 1 bước không?','answer':'Không. Chiều dài một đường không phải tổng số đường phải tính. Ma trận T×L có số phép nhân cộng tăng theo T và L; batch và số kênh còn làm tăng chi phí.'},{'question':'Ít tham số hơn có bảo đảm MSE thấp hơn không?','answer':'Không. Dung lượng nhỏ có thể giảm quá khớp nhưng cũng có thể gây thiếu khớp. MSE cần được đánh giá bằng thực nghiệm; số tham số chỉ là một đặc tính kiến trúc.'}]
 if x['id']=='app-d3':x['qa']=[{'question':'Màu trên heatmap là giá trị chuỗi hay trọng số?','answer':'Là trọng số lớp tuyến tính tương ứng một vị trí lịch sử và một bước dự báo. Nó không phải nhiệt độ hoặc MSE; cần xem colorbar của từng panel.'},{'question':'Khởi tạo 1/L có nghĩa DLinear chỉ lấy trung bình không?','answer':'Không. 1/L là giá trị ban đầu trong phép trực quan hóa được mô tả; optimizer sau đó cập nhật trọng số. Heatmap hiển thị trọng số sau huấn luyện, khác nhau giữa các cấu hình.'}]
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
