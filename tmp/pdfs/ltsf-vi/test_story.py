import pymupdf as f
from pathlib import Path
a=f.Archive()
a.add('C:/Windows/Fonts/times.ttf','times.ttf')
a.add('C:/Windows/Fonts/timesbd.ttf','timesbd.ttf')
css="@font-face{font-family:VN;src:url(times.ttf)} @font-face{font-family:VN;src:url(timesbd.ttf);font-weight:bold} body{font-family:VN;font-size:10pt;line-height:1.18} p{margin:0 0 5pt}"
s=f.Story('<p id="test">Dự báo chuỗi thời gian, phân rã, mã hoá vị trí, độ chính xác. <b>Thử dấu tiếng Việt: ề ộ ữ.</b></p>',user_css=css,archive=a)
w=f.DocumentWriter('tmp/pdfs/ltsf-vi/test.pdf');dev=w.begin_page(f.Rect(0,0,612,792));print(s.place(f.Rect(54,54,292,704)));s.element_positions(lambda x:print(vars(x)));s.draw(dev);w.end_page();w.close()
d=f.open('tmp/pdfs/ltsf-vi/test.pdf');d[0].get_pixmap(matrix=f.Matrix(2,2)).save('tmp/pdfs/ltsf-vi/test.png');print(d[0].get_text())
