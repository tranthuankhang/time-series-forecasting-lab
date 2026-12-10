# Đối chiếu code và cảnh báo đọc nguồn

Đây là kiểm tra tĩnh bản code local trong `LTSF-Linear/`, không phải tái lập số liệu của paper.

| Vấn đề | File và dòng cần đọc | Quan sát đã kiểm tra |
|---|---|---|
| Linear và bias | `LTSF-Linear/models/Linear.py`, lớp Model | `nn.Linear(seq_len,pred_len)` có bias mặc định; shared branch hoán vị B,L,C → B,C,L rồi trả B,T,C; `individual=True` là mỗi biến một bộ trọng số, vẫn không trộn biến |
| NLinear | `LTSF-Linear/models/NLinear.py`, forward | `seq_last=x[:,-1:,:].detach()` kích thước B,1,C; trừ bằng broadcast, chiếu theo thời gian, cộng lại mốc; detach chặn gradient qua bản sao mốc, không làm thay đổi giá trị forward |
| DLinear | `LTSF-Linear/models/DLinear.py`, moving_avg và series_decomp | kernel25, stride1; lặp giá trị đầu12lần và cuối12lần; AvgPool1d trên trục thời gian; residual=X−moving_mean; hai Linear có bias; cộng đầu ra; không có activation phi tuyến |
| Train-only scaler ETT | `LTSF-Linear/data_provider/data_loader.py:48`,`:60`,`:136`,`:148` | Chia12/4/4tháng quy ước30ngày; scaler fit đoạn train; ETTm nhân4 mốc/giờ nên15phút, không phải5phút |
| Custom train/validation/test | `LTSF-Linear/data_provider/data_loader.py:235`,`:252` | Train70%, test20%, validation phần còn lại; fit train_data; đầu validation/test lùi L để dùng ngữ cảnh quá khứ; nhãn tương lai vẫn trong tập tương ứng |
| Mẫu và nhãn | `LTSF-Linear/data_provider/data_loader.py:81`,`:95` và các lớp tương tự | `seq_y` có label_len + pred_len phục vụ decoder; nhãn chấm là pred_len cuối, không phải toàn seq_y; số cửa sổ bằng len(data_x)−seq_len−pred_len+1 |
| MAE/MSE | `LTSF-Linear/utils/metrics.py:20`,`:24` | `np.mean` không truyền axis nên trung bình mọi phần tử tensor dự báo/test đã gom: cửa sổ, horizon, biến |
| Cảnh báo phân lớp loader | `LTSF-Linear/data_provider/data_loader.py:351` | `Dataset_Pred` fit trên dữ liệu cung cấp cho dự báo tương lai chưa có nhãn; đừng lấy dòng này để kết luận các loader train/test fit scaler trên test. Phạm vi khẳng định train-only ở đây là các lớp ETT và Custom dùng benchmark |

Số tham số shared có bias: Linear/NLinear = T(L+1); DLinear=2T(L+1). Với L336,T96, một nhánh32.352; DLinear64.704. Với L96,T720, DLinear139.680≈139,7K, khớp Bảng8. Đây là phép tính từ cấu trúc code; không coi là số tham số cải tiến của nhóm.

## Điểm không nhất quán bên trong PDF

1. Bảng1 ghi ETTm `5min`, code dùng4mốc/giờ. Tài liệu học nên ghi rõ15phút lấy từ code/nguồn dữ liệu và cảnh báo lỗi bảng.
2. Hình3 caption ghi L96,T192; lời văn Qualitative results lại ghi T336. Không chốt horizon của hình bằng suy đoán.
3. Abstract nói vượt Transformer trong mọi trường hợp; các số in Bảng2 cho ngoại lệ ILI24 khi so min từng họ. Dùng phát biểu đếm35/36 từ số công bố, không lặp nguyên lời abstract thành kết luận tuyệt đối.
4. Bảng2 cột IMP của ILI24 là48%, khớp so FEDformer chứ không phải Pyraformer tốt nhất. Không dùng IMP để chứng minh thắng tất cả baseline.
5. Bảng4 mô tả tốt dần khi đơn giản hóa nhưng hàng Exchange96 bước đầu0.847→1.003 lại tệ hơn. Nói kết quả cuối tốt hơn, không nói mỗi bước đều cải thiện.
6. Bảng5 hàng Average Drop có dấu/mức không khớp rõ với một số ô, nổi bật Informer trên Exchange: cả4horizon Shuf. đều lớn hơn Ori. nhưng Average Drop in−0.12%. Tài liệu học nên dùng so sánh ô cụ thể và tự ghi công thức nếu tính lại; không nhập lại hàng trung bình như giá trị đã kiểm chứng.
7. PDF nhắc kết quả univariate và dữ liệu trong Appendix nhưng bản8trang kết thúc bằng References, không chứa phụ lục. Phải báo khoảng trống hoặc so với arXiv có gắn phiên bản riêng.
