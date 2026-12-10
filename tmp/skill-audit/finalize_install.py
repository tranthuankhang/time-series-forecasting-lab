from pathlib import Path
import hashlib
import json
import shutil

root = Path.cwd()
audit = root / 'tmp/skill-audit'
skills = root / '.agents/skills'
specs = [
    ('paper-reading', 'xiaofengShi/paper-reading-skill', '.', 'Upstream Codex runtime package; gallery and website tooling excluded.'),
    ('read-arxiv-paper', 'karpathy/nanochat', '.claude/skills/read-arxiv-paper', 'Adapted workspace paths, source formats, version handling and forecasting context; original retained.'),
    ('scientific-critical-thinking', 'K-Dense-AI/scientific-agent-skills', 'skills/scientific-critical-thinking', 'Unmodified upstream skill and references; analytical use needs no API key.'),
    ('paper-card', 'KalarisLabs/research-agent-skills', 'skills/paper-card', 'Unmodified upstream skill and checker; requires page-marked text and independent review for acceptance.'),
    ('citation-verification', 'KalarisLabs/research-agent-skills', 'skills/citation-verification', 'Unmodified upstream skill and checker; online verification needs network access.'),
]
records = []
for name, repo, source_path, note in specs:
    owner = repo.split('/')[0]
    tree = json.loads((audit / (owner + '.json')).read_text())
    dest = skills / name
    if name != 'paper-reading':
        license_source = next(p for p in (audit / owner).iterdir() if p.name.upper() in ('LICENSE', 'LICENSE.MD', 'LICENSE.TXT'))
        shutil.copyfile(license_source, dest / 'LICENSE')
    if name == 'read-arxiv-paper':
        (dest / 'references').mkdir(exist_ok=True)
        shutil.copyfile(audit / 'karpathy/.claude/skills/read-arxiv-paper/SKILL.md', dest / 'references/upstream-skill.md')
        shutil.copyfile(audit / 'adapted-read-arxiv-paper.md', dest / 'SKILL.md')
    files = {}
    for p in sorted(dest.rglob('*')):
        if p.is_file() and 'node_modules' not in p.parts and '__pycache__' not in p.parts:
            files[p.relative_to(dest).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    records.append({'name': name, 'repository': 'https://github.com/' + repo, 'commit': tree['sha'], 'source_path': source_path, 'installation_note': note, 'sha256': files})
(root / '.agents/research-skills.lock.json').write_text(json.dumps({'installed_on': '2026-12-10', 'skills': records}, indent=2) + '\n', encoding='utf-8')
(root / '.agents/.gitignore').write_text('skills/paper-reading/node_modules/\n', encoding='utf-8')
guide = '''# Skill nghiên cứu LTSF-Linear cho Codex

Đã cài cục bộ trong `.agents/skills`, không thay cấu hình Codex toàn máy. Nguồn, commit và SHA-256 nằm trong [research-skills.lock.json](research-skills.lock.json). Các giấy phép nguồn được giữ trong từng skill. Skill có thể dùng từ lượt tiếp theo; nếu danh sách chưa cập nhật, mở chat mới trong dự án này.

## Các skill đã chọn

| Skill | Dùng khi | Nguồn |
|---|---|---|
| `paper-reading` | Giải thích sâu cơ chế, công thức, hình và thí nghiệm; xuất HTML offline kèm Markdown kiểm chứng | [xiaofengShi](https://github.com/xiaofengShi/paper-reading-skill) |
| `read-arxiv-paper` | Đọc nguồn LaTeX, lần theo công thức và phụ lục, so phiên bản arXiv với PDF | [Karpathy/Nanochat](https://github.com/karpathy/nanochat/tree/master/.claude/skills/read-arxiv-paper) |
| `scientific-critical-thinking` | Đánh giá thiết kế thí nghiệm, thiên lệch, mức độ bằng chứng và giới hạn kết luận | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills) |
| `paper-card` | Trích xuất từng nhận định cùng trang, trích dẫn gốc và số liệu; chạy script dò sai | [KalarisLabs](https://github.com/KalarisLabs/research-agent-skills/tree/main/skills/paper-card) |
| `citation-verification` | Kiểm tra tài liệu tham khảo, DOI và metadata, tránh trích dẫn bịa | [KalarisLabs](https://github.com/KalarisLabs/research-agent-skills/tree/main/skills/citation-verification) |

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

## Những nguồn chưa cài

| Nguồn | Lý do |
|---|---|
| Phần còn lại của K-Dense và KalarisLabs | Chỉ lấy nhóm trực tiếp hữu ích, tránh trùng lặp và hàng trăm skill ngoài phạm vi |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Bộ viết/review/pipeline rộng; README đã chỉ bản Codex riêng, không cần tự chuyển cả bộ Claude để đọc một paper |
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | Có bản Codex; các skill audit đã xem dùng shared references, reviewer routing và điều phối nhiều bước, phù hợp hơn khi có pipeline thí nghiệm thực tế |
| [Orchestra Research](https://github.com/Orchestra-Research/AI-Research-SKILLs) | Phần lớn phục vụ LLM và hạ tầng; skill viết paper chưa cần cho việc nghiên cứu bài đã xuất bản |
| [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Skill phụ thuộc MCP server thực chạy; chép SKILL.md riêng không cung cấp công cụ. Chưa cài server hay sửa cấu hình MCP vì đọc PDF và tải source đã đủ cho nhu cầu này |

## Kiểm tra cài đặt

```powershell
Set-Location .agents/skills/paper-reading
npm run doctor
```

Doctor dùng dữ liệu tổng hợp để kiểm tra HTML offline, toán và tài nguyên nhúng; không chứng minh nội dung nghiên cứu chính xác. Khi khôi phục từ git, chạy `npm ci --ignore-scripts --no-audit --no-fund` tại thư mục trên trước vì `node_modules` không được đưa vào git. Hai checker Python của KalarisLabs dùng standard library; kiểm chứng trích dẫn thật cần mạng.
'''
(root / '.agents/RESEARCH-SKILLS.md').write_text(guide, encoding='utf-8')
print('Finalized', len(records), 'skills; licenses, provenance lock and Vietnamese usage guide saved.')
