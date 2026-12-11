<!-- vlc-disable: NUM001, NUM003, LAW001 -->
<!-- SOURCE PAGE 6; printed 11126 -->

<!-- figure4 -->
![figure4](assets/figure4.png)

<!-- 6-10 -->
Hình 4: Kết quả MSE (trục Y) của các mô hình với kích thước cửa sổ quan sát quá khứ khác nhau (trục X) trong dự báo dài hạn (T=720) trên Electricity.


<!-- 6-11 -->
so sánh độ chính xác dự báo cho cùng 720 bước thời gian tương lai bằng dữ liệu từ hai cửa sổ quan sát quá khứ khác nhau: (i). thiết lập đầu vào ban đầu L=96 (gọi là Close) và (ii). thiết lập đầu vào xa L=96 (gọi là Far), nằm trước 96 bước thời gian ban đầu. Hiệu năng của các Transformer tiên tiến nhất giảm nhẹ, cho thấy các mô hình này chỉ nắm bắt thông tin thời gian tương tự nhau từ các đoạn chuỗi thời gian liền kề. Việc nắm bắt các đặc trưng nội tại của bộ dữ liệu thường không đòi hỏi nhiều tham số, tức là một tham số có thể biểu diễn tính chu kỳ. Sử dụng quá nhiều tham số thậm chí sẽ gây quá khớp.

<!-- 6-12 -->
**Cơ chế tự chú ý có hiệu quả đối với LTSF không?** Chúng tôi kiểm chứng liệu các thiết kế phức tạp này trong Transformer hiện có (ví dụ: Informer) có thiết yếu hay không. Trong Bảng 4, chúng tôi dần chuyển đổi Informer thành Linear. Trước tiên, chúng tôi thay mỗi lớp tự chú ý bằng một lớp tuyến tính, gọi là Att.-Linear, vì một lớp tự chú ý có thể được xem là một lớp kết nối đầy đủ (fully connected layer) với trọng số thay đổi động. Tiếp đó, chúng tôi loại bỏ các thiết kế phụ trợ khác (ví dụ: FFN) trong Informer, chỉ giữ lại các lớp biểu diễn nhúng và các lớp tuyến tính, gọi là Embed + Linear. Cuối cùng, chúng tôi đơn giản hoá mô hình thành một lớp tuyến tính. Có thể quan sát thấy hiệu năng của Informer tăng lên khi mô hình được đơn giản hoá dần, qua đó đặt dấu hỏi về sự cần thiết của các mô đun này.

<!-- table4 -->
![table4](assets/table4.png)

<!-- 6-18 -->
Bảng 4: So sánh MSE khi dần chuyển đổi Informer thành một mô hình Linear, theo các cột từ trái sang phải.

Chú giải chữ trong bảng: Methods: các phương pháp.

<!-- 6-19 -->
<!-- 6-20 -->
**Các LTSF-Transformer hiện có có bảo toàn tốt thứ tự thời gian không?** Tự chú ý vốn bất biến đối với phép hoán vị, tức là không phụ thuộc vào thứ tự. Tuy nhiên, trong dự báo chuỗi thời gian, thứ tự của chuỗi thường đóng vai trò rất quan trọng. Chúng tôi cho rằng ngay cả khi có biểu diễn nhúng vị trí và thời gian, các phương pháp dựa trên Transformer hiện có vẫn bị mất thông tin thời gian. Trong Bảng 5, chúng tôi xáo trộn đầu vào thô trước khi áp dụng các chiến lược biểu diễn nhúng. Hai chiến lược xáo trộn được đưa ra: Shuf. xáo trộn ngẫu nhiên toàn bộ chuỗi đầu vào, còn Half-Ex. hoán đổi nửa đầu với nửa sau của chuỗi đầu vào. Điều thú vị là so với thiết lập ban đầu (Ori.) trên Exchange Rate, hiệu năng của tất cả các phương pháp dựa trên Transformer không biến động ngay cả khi chuỗi đầu vào bị xáo trộn ngẫu nhiên. Ngược lại, hiệu năng của LTSF-Linear suy giảm đáng kể. Những kết quả này cho thấy các LTSF-Transformer với các biểu diễn nhúng vị trí và thời gian khác nhau chỉ bảo toàn được rất ít quan hệ thời gian và dễ quá khớp với dữ liệu tài chính có nhiễu, trong khi LTSF-Linear đơn giản có thể mô hình hoá thứ tự một cách tự nhiên và tránh quá khớp nhờ có ít tham số hơn.

<!-- 6-21 -->
Đối với bộ dữ liệu ETTh1, FEDformer và Autoformer đưa thiên kiến quy nạp về chuỗi thời gian vào mô hình, giúp chúng có thể trích xuất một phần thông tin thời gian khi bộ dữ liệu có các mẫu hình thời gian rõ ràng hơn (ví dụ: tính chu kỳ) so với Exchange Rate. Vì vậy, mức suy giảm trung bình của hai Transformer là 73.28% và 56.91% trong thiết lập Shuf., khi toàn bộ thông tin về thứ tự bị mất. Hơn nữa, Informer vẫn ít chịu ảnh hưởng hơn trong cả hai thiết lập Shuf. và Half-Ex. do không có thiên kiến quy nạp về thời gian như vậy. Nhìn chung, mức suy giảm trung bình của LTSF-Linear lớn hơn các phương pháp dựa trên Transformer trong mọi trường hợp, cho thấy các Transformer hiện có không bảo toàn tốt thứ tự thời gian.

<!-- 6-22 -->
**Các chiến lược biểu diễn nhúng khác nhau có hiệu quả như thế nào?** Trong Bảng 6, sai số dự báo của Informer tăng mạnh khi không có biểu diễn nhúng vị trí (wo/Pos.). Việc bỏ biểu diễn nhúng dấu thời gian (timestamp embedding; wo/Temp.) sẽ dần làm giảm hiệu năng của Informer khi độ dài dự báo tăng lên. Vì Informer sử dụng một bước thời gian cho mỗi token, việc đưa thông tin thời gian vào các token là cần thiết.

<!-- 6-23 -->
Thay vì sử dụng một bước thời gian trong mỗi token, FEDformer và Autoformer đưa vào một chuỗi dấu thời gian để nhúng thông tin thời gian. Do đó, chúng có thể đạt hiệu năng tương đương hoặc thậm chí tốt hơn khi không có biểu diễn nhúng vị trí cố định. Tuy nhiên, khi không có biểu diễn nhúng dấu thời gian, hiệu năng của Autoformer suy giảm nhanh chóng do mất thông tin thời gian toàn cục. Trong khi đó, nhờ mô đun tăng cường tần số (frequency-enhanced module) được đề xuất trong FEDformer để đưa vào thiên kiến quy nạp về thời gian, mô hình này ít chịu ảnh hưởng hơn khi loại bỏ bất kỳ biểu diễn nhúng vị trí/dấu thời gian nào.

<!-- 6-24 -->
**Quy mô dữ liệu huấn luyện có phải là yếu tố giới hạn đối với các LTSF-Transformer hiện có không?** Một số người có thể cho rằng hiệu năng kém của các giải pháp dựa trên Transformer là do quy mô nhỏ của các bộ dữ liệu chuẩn đánh giá. Khác với các tác vụ thị giác máy tính hoặc xử lý ngôn ngữ tự nhiên, TSF được thực hiện trên chuỗi thời gian đã thu thập và khó mở rộng quy mô dữ liệu huấn luyện. Trên thực tế, quy mô dữ liệu huấn luyện quả thực có ảnh hưởng đáng kể đến hiệu năng mô hình. Vì vậy, chúng tôi tiến hành thí nghiệm trên Traffic, so sánh hiệu năng của mô hình được huấn luyện trên bộ dữ liệu đầy đủ (17,544*0.7 giờ), gọi là Ori., với mô hình được huấn luyện trên bộ dữ liệu rút ngắn

<!-- SOURCE PAGE 7; printed 11127 -->

<!-- table5 -->
![table5](assets/table5.png)

<!-- 7-5 -->
Bảng 5: So sánh MSE của các mô hình khi xáo trộn chuỗi đầu vào thô. Shuf. xáo trộn ngẫu nhiên chuỗi đầu vào. Half-EX. hoán đổi ngẫu nhiên nửa đầu với nửa sau của các chuỗi đầu vào. Chúng tôi chạy năm lần.

Chú giải chữ trong bảng: Methods: các phương pháp; Predict Length: độ dài dự báo; Average Drop: mức suy giảm trung bình; Ori.: thiết lập ban đầu; Shuf.: xáo trộn ngẫu nhiên; Half-Ex.: hoán đổi hai nửa; N/A: không áp dụng.

<!-- table6 -->
![table6](assets/table6.png)

<!-- 7-13 -->
Bảng 6: So sánh MSE của các chiến lược biểu diễn nhúng khác nhau trong các phương pháp dựa trên Transformer với kích thước cửa sổ quan sát quá khứ 96 và độ dài dự báo {96, 192, 336, 720}.

Chú giải chữ trong bảng: Methods: các phương pháp; Embedding: biểu diễn nhúng; All: tất cả; wo/Pos.: không có biểu diễn nhúng vị trí; wo/Temp.: không có biểu diễn nhúng dấu thời gian; wo/Pos.-Temp.: không có biểu diễn nhúng vị trí và dấu thời gian.

<!-- 7-14 -->
(8,760 giờ, tức là 1 năm), gọi là Short. Ngoài dự kiến, Bảng 7 cho thấy sai số dự báo khi giảm dữ liệu huấn luyện thường thấp hơn. Điều này có thể là do dữ liệu trọn một năm giữ được các đặc trưng thời gian rõ ràng hơn so với lượng dữ liệu dài hơn nhưng không trọn năm. Mặc dù chúng tôi không thể kết luận rằng nên sử dụng ít dữ liệu hơn để huấn luyện, kết quả này cho thấy quy mô dữ liệu huấn luyện không phải là yếu tố giới hạn.

<!-- table7 -->
![table7](assets/table7.png)

<!-- 7-16 -->
Bảng 7: So sánh MSE với hai quy mô dữ liệu huấn luyện.

Chú giải chữ trong bảng: Methods: các phương pháp; Dataset: bộ dữ liệu; Ori.: bộ dữ liệu ban đầu; Short: bộ dữ liệu rút ngắn.

<!-- 7-17 -->
<!-- 7-20 -->
<!-- 7-23 -->
<!-- 7-24 -->
**Hiệu quả tính toán có thực sự là ưu tiên hàng đầu không?** Các LTSF-Transformer hiện có cho rằng độ phức tạp $O(L^2)$ của Transformer nguyên bản là quá tốn kém đối với bài toán LTSF. Mặc dù chúng chứng minh được khả năng cải thiện độ phức tạp lý thuyết về thời gian và bộ nhớ từ $O(L^2)$ xuống $O(L)$, vẫn chưa rõ liệu 1) thời gian suy luận thực tế và chi phí bộ nhớ trên thiết bị có được cải thiện hay không, và 2) vấn đề bộ nhớ có đến mức không thể chấp nhận và cấp bách đối với GPU hiện nay hay không (ví dụ: NVIDIA Titan XP ở đây). Trong Bảng 8, chúng tôi so sánh hiệu quả tính toán thực tế trung bình qua 5 lần chạy. Điều thú vị là so với Transformer nguyên bản (với cùng bộ giải mã DMS), phần lớn các biến thể Transformer có thời gian suy luận và số tham số tương đương hoặc lớn hơn trong thực tế. Các nghiên cứu tiếp nối này bổ sung thêm nhiều thành phần thiết kế, khiến chi phí thực tế tăng cao.

<!-- table8 -->
![table8](assets/table8.png)

<!-- 7-26 -->
Bảng 8: So sánh hiệu quả tính toán thực tế của các LTSF-Transformer với L=96 và T=720 trên Electricity. MACs là số phép toán nhân–tích luỹ (multiply-accumulate operations). Thời gian suy luận được lấy trung bình qua 5 lần chạy.

Chú giải chữ trong bảng: Method: phương pháp; MACs: số phép toán nhân–tích luỹ; Parameter: số tham số; Time: thời gian; Memory: bộ nhớ; × the same one-step decoder.: × cùng bộ giải mã một bước.

<!-- 7-27 -->
## Kết luận và hướng nghiên cứu tương lai

<!-- 7-28 -->
**Kết luận.** Công trình này đặt dấu hỏi về hiệu quả của các giải pháp dựa trên Transformer mới nổi đang được ưa chuộng cho bài toán dự báo chuỗi thời gian dài hạn. Chúng tôi sử dụng mô hình tuyến tính LTSF-Linear đơn giản đến bất ngờ làm mô hình cơ sở cho dự báo DMS để kiểm chứng các nhận định của mình. Lưu ý rằng đóng góp của chúng tôi không nằm ở việc đề xuất một mô hình tuyến tính, mà ở việc nêu ra một câu hỏi quan trọng, trình bày những so sánh bất ngờ và chứng minh từ nhiều góc độ vì sao các LTSF-Transformer không hiệu quả như các công trình này tuyên bố. Chúng tôi chân thành hy vọng các nghiên cứu toàn diện của mình có thể mang lại lợi ích cho nghiên cứu tương lai trong lĩnh vực này.

<!-- 7-29 -->
**Hướng nghiên cứu tương lai.** LTSF-Linear có năng lực mô hình hạn chế và chỉ đóng vai trò là một mô hình cơ sở đơn giản nhưng có tính cạnh tranh, với khả năng diễn giải cao cho các nghiên cứu tương lai. Do đó, chúng tôi tin rằng còn nhiều tiềm năng trong việc thiết kế mô hình mới, xử lý dữ liệu và xây dựng các bộ dữ liệu chuẩn đánh giá để giải quyết LTSF.

<!-- 7-30 -->
## Lời cảm ơn

<!-- 7-31 -->
Công trình này được Alibaba Group Holding Ltd. hỗ trợ một phần theo khoản tài trợ số TA2015393. Chúng tôi cảm ơn các phản biện ẩn danh vì những nhận xét và đề xuất mang tính xây dựng.
