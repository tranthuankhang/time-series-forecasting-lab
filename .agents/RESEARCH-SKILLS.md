# Skill nghiên cứu LTSF-Linear cho Codex

Đã cài 9 skill nghiên cứu cục bộ trong `.agents/skills`, không thay cấu hình Codex toàn máy. Nguồn, commit và SHA-256 nằm trong [research-skills.lock.json](research-skills.lock.json). Các giấy phép nguồn được giữ trong từng skill. Skill có thể dùng từ lượt tiếp theo; nếu danh sách chưa cập nhật, mở chat mới trong dự án này.

## Các skill đã chọn

| Skill | Dùng khi | Nguồn |
|---|---|---|
| `paper-reading` | Giải thích sâu cơ chế, công thức, hình và thí nghiệm; xuất HTML offline kèm Markdown kiểm chứng | [xiaofengShi](https://github.com/xiaofengShi/paper-reading-skill) |
| `read-arxiv-paper` | Đọc nguồn LaTeX, lần theo công thức và phụ lục, so phiên bản arXiv với PDF | [Karpathy/Nanochat](https://github.com/karpathy/nanochat/tree/master/.claude/skills/read-arxiv-paper) |
| `scientific-critical-thinking` | Đánh giá thiết kế thí nghiệm, thiên lệch, mức độ bằng chứng và giới hạn kết luận | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills) |
| `paper-card` | Trích xuất từng nhận định cùng trang, trích dẫn gốc và số liệu; chạy script dò sai | [KalarisLabs](https://github.com/KalarisLabs/research-agent-skills/tree/main/skills/paper-card) |
| `citation-verification` | Kiểm tra tài liệu tham khảo, DOI và metadata, tránh trích dẫn bịa | [KalarisLabs](https://github.com/KalarisLabs/research-agent-skills/tree/main/skills/citation-verification) |
| `citation-management` | Tìm metadata, tạo và chuẩn hóa BibTeX, lọc trùng, kiểm tra citation | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/citation-management) |
| `literature-review` | Tìm và tổng hợp nhiều paper theo chủ đề, ghi chiến lược tìm kiếm và giới hạn bao phủ | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/literature-review) |
| `academic-research-suite` | Bộ Codex có luồng đọc sâu, kiểm tra citation, phản biện và lập kế hoạch tái lập | [ARS-Codex](https://github.com/Imbad0202/academic-research-skills-codex) |
| `formula-derivation` | Xây chuỗi suy diễn, ghi giả định, tách đẳng thức khỏi xấp xỉ và diễn giải | [ARIS bản Codex](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/main/skills/skills-codex/formula-derivation) |

`paper-reading` có gói Codex sẵn. Chỉ lấy runtime, không lấy gallery, website hay ví dụ lớn; đã cài dependencies theo lockfile với npm lifecycle scripts bị tắt. `scientific-critical-thinking`, `paper-card` và `citation-verification` giữ nguyên nội dung upstream. Skill Karpathy được chuyển ngữ cảnh Nanochat sang dự án forecasting, dùng thư mục tạm trong workspace, xử lý định dạng source và khác biệt phiên bản; bản gốc nằm ở `read-arxiv-paper/references/upstream-skill.md`.

## Cách dùng

Ví dụ gửi cho Codex:

```text
Dùng $paper-reading ở chế độ Deep Reading để nghiên cứu
docs/assignment-and-paper/zeng-et-al-2023-ltsf-linear.pdf bằng tiếng Việt.
Giải thích Linear, DLinear, NLinear và từng công thức chính; đối chiếu các
thí nghiệm, ablation và giới hạn kết luận. Lưu HTML offline và Markdown
vào docs/research/ltsf-linear/. Phân biệt số liệu paper với kết quả tái lập.
```

```text
Dùng $paper-card trích xuất những kết luận chính của bài LTSF-Linear,
ghi đúng trang, bảng, dataset, horizon, MAE/MSE và điều kiện so sánh.
Kiểm chứng bằng script; ghi rõ trạng thái chưa có phản biện độc lập.
```

```text
Dùng $scientific-critical-thinking đánh giá tính công bằng của baseline,
chia dữ liệu theo thời gian, normalization, look-back, horizon, seed,
và bằng chứng cho kết luận về Transformer trong bài LTSF-Linear.
```

`paper-card` cần văn bản đánh dấu trang dạng `<!-- page: 1 -->`. Có thể chuyển PDF bằng công cụ sẵn có, không bắt buộc cài thêm `paper-corpus-rag`. Kiểm tra PDF trực tiếp khi bảng/công thức trích xuất kém. Script kiểm tra khớp văn bản và số học; chỉ coi nhận định được chấp nhận khi có thêm đánh giá độc lập như upstream quy định. Bản ghi chưa được reviewer kiểm tra phải giữ là draft. Các skill liên quan được nêu trong upstream là tham khảo; chỉ dùng khi thực sự có sẵn.

Với paper forecasting, dùng các tiêu chí thiết kế và thống kê thích hợp; không áp máy móc khung lâm sàng GRADE/Cochrane. PDF hiện có là nguồn chính; nếu tải thêm arXiv phải ghi rõ phiên bản và khác biệt. Cài skill không có nghĩa là đã đọc sâu hay tái lập bài báo.

Renderer upstream hỗ trợ sẵn giao diện `en` và `zh-CN`. Skill yêu cầu HTML được bản địa hóa tương đương nếu dùng tiếng Việt; không coi renderer mặc định là đã hỗ trợ tiếng Việt hoàn chỉnh.

## Đối chiếu repo nhiều sao và cách chọn skill

Kiểm tra ngày 2026-12-10: K-Dense 60.097 sao; ARS gốc 60.247 sao; ARIS 20.658 sao; Orchestra 15.139 sao. Bản ARS-Codex được repo ARS gốc giới thiệu có 15.660 sao riêng, không gán số sao của repo gốc cho bản Codex. Số sao có thể thay đổi; snapshot nằm trong lockfile.

| Chức năng | Đối chiếu | Quyết định |
|---|---|---|
| Quản lý trích dẫn | K-Dense có phạm vi rộng hơn checker của Kalaris: tìm metadata, BibTeX, lọc trùng, validation | Thêm `citation-management`; giữ `citation-verification` cho kiểm tra tồn tại/metadata và trạng thái rút bài |
| Đọc và tổng hợp nghiên cứu | K-Dense xử lý nhiều paper; ARS có luồng nghiên cứu, review và tái lập | Thêm `literature-review` và suite Codex chính thức |
| Đọc sâu một PDF thành HTML | Chưa tìm thấy lựa chọn trong các repo nhiều sao đã kiểm tra thay thế trực tiếp đầu ra HTML offline của xiaofengShi | Giữ `paper-reading` |
| Bảng bằng chứng từng trang | Các suite có kiểm tra claim nhưng chưa xác lập thay thế trực tiếp checker quote/số/trang của `paper-card` | Giữ `paper-card` |
| Phân tích công thức | ARIS có bản Codex tách giả định, identity, proposition, approximation, interpretation | Thêm `formula-derivation` |
| Đọc source arXiv | Đã dùng skill Karpathy; ARIS arXiv thiên về tìm/tải metadata và có helper contracts | Giữ `read-arxiv-paper`; chưa thêm skill arXiv trùng |
| Phản biện | `scientific-critical-thinking` đã lấy từ K-Dense; ARS thêm review workflow | Giữ cả hai theo nhiệm vụ; chưa cài `peer-review` K-Dense vì hướng tới peer review chính thức với intake policy riêng |
| Orchestra | Các skill LLM, viết paper mới và ARA reviewer đã xem không thay thế trực tiếp bộ đọc LTSF-Linear; ARA reviewer cần cấu trúc artifact và Level 1 trước | Chưa thêm |
| arxiv-mcp-server | Cần server đang hoạt động; chép SKILL.md riêng không tạo ra công cụ | Chưa cài server hoặc sửa MCP config |

Đây là so sánh phạm vi và cấu trúc hướng dẫn, chưa phải benchmark chứng minh skill nào nghiên cứu tốt hơn.

## Ưu tiên dùng cho bài LTSF-Linear

- Một bài, cần giải thích và hình: `$paper-reading`; lấy LaTeX khi cần bằng `$read-arxiv-paper`.
- Cần đọc sâu và lập kế hoạch tái lập theo luồng nghiên cứu: `$academic-research-suite`, nêu rõ dùng workflow `deep-research` hoặc `experiment-agent`; chỉ đọc workflow đang cần.
- Tìm related work và so sánh nhiều bài: `$literature-review`.
- Xây bibliography: `$citation-management`; kiểm chứng từng reference: `$citation-verification`.
- Dẫn chứng theo trang và số: `$paper-card`; đánh giá phạm vi kết luận: `$scientific-critical-thinking`.
- Suy diễn công thức: `$formula-derivation`, chỉ định đích lưu trong `docs/research/ltsf-linear/` nếu muốn tránh file mặc định ở project root.

Các skill Codex mới giữ nguyên hướng dẫn upstream, không cần chuyển từ Claude. Suite ARS giữ một router `SKILL.md`; các workflow con dùng `WORKFLOW.md`, giúp không đăng ký hàng nghìn file thành skill riêng. Không bật hook, không đổi model, không sửa cấu hình Codex toàn máy. Mô hình/CLI được nhắc trong tài liệu upstream phải được đối chiếu công cụ thật khi sử dụng.

Các bước PDF/LaTeX export, Google Scholar scraping, Parallel hoặc AI schematics là tùy chọn và có dependencies riêng; chưa cài toàn bộ các gói đó. Phần BibTeX và công cụ xử lý bản ghi đã kiểm tra chạy được với Python hiện có. `search_databases.py` của K-Dense chỉ xử lý bản ghi JSON đã thu thập, không tự tìm trên mạng. Khi tìm paper forecasting, chọn nguồn phù hợp như arXiv, Crossref, OpenAlex, Semantic Scholar; không mặc định ép tìm PubMed từ ví dụ sinh học trong upstream.

## Kiểm tra cài đặt

```powershell
Set-Location .agents/skills/paper-reading
npm run doctor
```

Doctor dùng dữ liệu tổng hợp để kiểm tra HTML offline, toán và tài nguyên nhúng; không chứng minh nội dung nghiên cứu chính xác. Khi khôi phục từ git, chạy `npm ci --ignore-scripts --no-audit --no-fund` tại thư mục trên trước vì `node_modules` không được đưa vào git. Hai checker Python của KalarisLabs dùng standard library; kiểm chứng trích dẫn thật cần mạng.

Kết quả kiểm tra lúc cài: [research-skills-validation.json](research-skills-validation.json). Năm skill qua kiểm tra YAML theo chuẩn Agent Skills; doctor offline thành công; checker bằng chứng bắt đúng số liệu sai; DOI `10.1609/aaai.v37i9.26317` xác minh thành công. Bộ `quick_validate.py` đi kèm chưa nhận trường `compatibility` hợp lệ của ba skill upstream; giữ nguyên trường này theo [đặc tả](https://agentskills.io/specification).

Lượt bổ sung đã qua 6 quality gates cục bộ áp dụng cho skill ARS, kiểm tra định dạng 4 skill mới, lọc BibTeX/bản ghi trùng và lấy BibTeX thật của LTSF-Linear. Lỗi checksum do CRLF đã xử lý bằng cách khôi phục byte upstream và giữ thuộc tính git trong `.agents/.gitattributes`. Các kiểm tra plugin packaging không áp dụng cho kiểu cài skill trực tiếp; chưa chạy toàn bộ benchmark hay thí nghiệm nghiên cứu.
