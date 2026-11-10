# Giao việc · Bạn 2 · Dữ liệu và thực nghiệm

| Người phụ trách | Phạm vi | File đầu ra |
| --- | --- | --- |
| Bạn 2 · Dữ liệu và thực nghiệm | **Mục 4–6 của §3.2** · MSE/MAE, thiết lập thí nghiệm, kết quả chính và ablation | [output/02-experiment-analysis.md](output/02-experiment-analysis.md) |

## Tổng quan

Viết trọn ba mục cuối của [đề Lab 03](../lab-03-guidelines.pdf#page=2). Giải thích cách tác giả đo lỗi, dữ liệu và mô hình nào được đem ra so sánh, kết quả nào có căn cứ và giới hạn của kết luận. Dùng số liệu do paper báo cáo cho phần này.

## Đọc đúng đoạn trong PDF

Số trang tính từ trang đầu của [PDF bài báo](../zeng-et-al-2023-ltsf-linear.pdf).

| Mục §3.2 | Đọc từ đâu đến đâu | Viết gì vào đầu ra |
| --- | --- | --- |
| **4. Chỉ số đánh giá** | **Tr. 5, cột trái:** trong *Experiments → Experimental Settings*, đọc đoạn *Evaluation metric* giữa *Dataset* và *Compared methods*. Xem tiêu đề cột và chú thích **Bảng 2, tr. 4**. | Viết công thức MSE và MAE, giải thích hai metric đo gì, nhạy với sai số lớn khác nhau ra sao, và vì sao phù hợp để đo sai số dự báo. |
| **5. Dữ liệu và thí nghiệm** | **Tr. 4:** đọc **Bảng 1**, tiêu đề, chú thích và dòng dấu `*` dưới **Bảng 2**. **Tr. 5, cột trái:** đọc từ *Experimental Settings* đến ngay trước *Comparison with Transformers*, gồm *Dataset*, *Evaluation metric* và *Compared methods*. **Tr. 7:** nếu nhắc phần đo hiệu năng, đọc *Is efficiency really a top-level priority?* cùng **Bảng 8**. | Tóm tắt chín dataset, số biến, số bước và tần suất theo Bảng 1. Ghi nguồn, tiền xử lý, split, siêu tham số và môi trường khi PDF có công bố. Phân biệt thiết lập đo hiệu năng ở Bảng 8 với thiết lập huấn luyện chính. Ghi rõ kết quả tự chạy và kết quả lấy từ FEDformer theo chú thích Bảng 2. |
| **6. Kết quả và thảo luận** | **Tr. 4:** đọc **Bảng 2**. **Tr. 5:** đọc từ *Comparison with Transformers* đến ngay trước *More Analyses on Transformer-Based Solutions*, gồm *Quantitative results*, *Qualitative results* và **Hình 3**. **Tr. 6, cột phải:** đọc đoạn *How effective are different embedding strategies?*, dừng trước *Is training data size a limiting factor for existing LTSF-Transformers?*. Đối chiếu **Bảng 6, tr. 7**. **Tr. 7, cột phải:** đọc *Conclusion and Future Work* đến trước *Acknowledgments*. | Giải thích hai hàng tiêu biểu trong Bảng 2 và nêu một ablation từ Bảng 6. Khi so sánh, ghi mô hình, dataset, $T$, metric và cấu hình bị bỏ. Tổng hợp điểm mạnh, giới hạn và một câu hỏi còn mở. Giới hạn kết luận theo các mô hình và bộ dữ liệu được khảo sát. |

## Chỗ cần đối chiếu cẩn thận

- **Bảng 2:** so các mô hình trong cùng dataset và cùng $T$. `IMP.` so kết quả tốt nhất của nhóm tuyến tính với kết quả tốt nhất của nhóm Transformer. `Repeat` là một baseline riêng.
- **Hình 3:** chú thích hình ghi $T=192$, còn đoạn *Qualitative results* ghi horizon 336. Nếu dùng hình, ghi rõ chênh lệch này vào phần cần xác minh.
- **Bảng 6:** ví dụ Informer trên Traffic tại $T=96$, MSE là `0.719` ở hàng `All` và `1.035` ở hàng `wo/Pos.`. Đọc đúng khối mô hình và cột horizon khi chọn ví dụ.
- **Phụ lục:** phần *Dataset* dẫn sang Appendix nhưng PDF trong repo kết thúc ở *References*. Ghi câu hỏi cần xác minh nếu bản PDF thiếu chi tiết về split, tiền xử lý hoặc cấu hình huấn luyện.

Ghi toàn bộ phần viết vào [file đầu ra](output/02-experiment-analysis.md) theo ba tiêu đề đã tạo sẵn.
