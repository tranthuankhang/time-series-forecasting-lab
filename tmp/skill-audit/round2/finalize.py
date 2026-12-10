from pathlib import Path
import hashlib
import json
import re
import shutil
import yaml

root = Path.cwd()
base = root / 'tmp/skill-audit/round2'
skills = root / '.agents/skills'
specs = [
    ('citation-management', 'K-Dense-AI/scientific-agent-skills', 'skills/citation-management', 'Broader citation workflow: discovery, metadata, BibTeX formatting, deduplication and validation; complements citation-verification.'),
    ('literature-review', 'K-Dense-AI/scientific-agent-skills', 'skills/literature-review', 'Multi-paper search and thematic synthesis; complements single-paper reading and evidence cards.'),
    ('academic-research-suite', 'Imbad0202/academic-research-skills-codex', 'skills/academic-research-suite', 'Native Codex distribution linked by the original ARS repository; includes research, review and experiment workflows. Only root router is discoverable.'),
    ('formula-derivation', 'wanshuiyin/Auto-claude-code-research-in-sleep', 'skills/skills-codex/formula-derivation', 'Native Codex formula derivation workflow; no mandatory external service or orchestration dependency.'),
]
lock_path = root / '.agents/research-skills.lock.json'
lock = json.loads(lock_path.read_text(encoding='utf-8'))
for name, repo, prefix, note in specs:
    owner = repo.split('/')[0]
    dest = skills / name
    tree = json.loads((base / (owner + '.json')).read_text())
    # Verify against Git blob identities, including line endings, before recording local hashes.
    for entry in tree['tree']:
        if entry['type'] != 'blob' or not entry['path'].startswith(prefix + '/'):
            continue
        local = dest / entry['path'][len(prefix) + 1:]
        data = local.read_bytes()
        actual = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        assert actual == entry['sha'], str(local)
    license_file = skills / 'scientific-critical-thinking/LICENSE' if owner == 'K-Dense-AI' else base / (owner + '-LICENSE')
    shutil.copyfile(license_file, dest / 'LICENSE')
    fm = yaml.safe_load((dest / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1])
    assert fm['name'] == name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name)
    assert 0 < len(fm['description']) <= 1024
    assert len(fm.get('compatibility', '')) <= 500
    files = {p.relative_to(dest).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in sorted(dest.rglob('*'))
             if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}
    lock['skills'].append({'name': name, 'repository': 'https://github.com/' + repo,
                          'commit': tree['sha'], 'source_path': prefix,
                          'installation_note': note + ' Exact upstream bytes restored after Git Windows line-ending conversion.',
                          'sha256': files})
lock['last_updated_on'] = '2026-12-10'
lock['selection_basis'] = 'Task fit and overlapping capabilities, preferring higher-star source ecosystems when applicable; stars are popularity, not demonstrated effectiveness.'
lock['repository_stars_snapshot'] = json.loads((base / 'stars.json').read_text())
lock_path.write_text(json.dumps(lock, indent=2) + '\n', encoding='utf-8')

guide_path = root / '.agents/RESEARCH-SKILLS.md'
guide = guide_path.read_text(encoding='utf-8')
guide = guide.replace('Đã cài cục bộ', 'Đã cài 9 skill nghiên cứu cục bộ', 1)
marker = '\n`paper-reading` có gói Codex sẵn.'
new_rows = '''
| `citation-management` | Tìm metadata, tạo và chuẩn hóa BibTeX, lọc trùng, kiểm tra citation | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/citation-management) |
| `literature-review` | Tìm và tổng hợp nhiều paper theo chủ đề, ghi chiến lược tìm kiếm và giới hạn bao phủ | [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/literature-review) |
| `academic-research-suite` | Bộ Codex có luồng đọc sâu, kiểm tra citation, phản biện và lập kế hoạch tái lập | [ARS-Codex](https://github.com/Imbad0202/academic-research-skills-codex) |
| `formula-derivation` | Xây chuỗi suy diễn, ghi giả định, tách đẳng thức khỏi xấp xỉ và diễn giải | [ARIS bản Codex](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/main/skills/skills-codex/formula-derivation) |
'''
guide = guide.replace(marker, '\n' + new_rows + marker, 1)
start = guide.index('## Những nguồn chưa cài')
end = guide.index('## Kiểm tra cài đặt', start)
comparison = '''## Đối chiếu repo nhiều sao và cách chọn skill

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

'''
guide = guide[:start] + comparison + guide[end:]
guide += '\nLượt bổ sung đã qua 6 quality gates cục bộ áp dụng cho skill ARS, kiểm tra định dạng 4 skill mới, lọc BibTeX/bản ghi trùng và lấy BibTeX thật của LTSF-Linear. Lỗi checksum do CRLF đã xử lý bằng cách khôi phục byte upstream và giữ thuộc tính git trong `.agents/.gitattributes`. Các kiểm tra plugin packaging không áp dụng cho kiểu cài skill trực tiếp; chưa chạy toàn bộ benchmark hay thí nghiệm nghiên cứu.\n'
guide_path.write_text(guide, encoding='utf-8')

report_path = root / '.agents/research-skills-validation.json'
report = json.loads(report_path.read_text())
report['supplemental_installation'] = {
    'new_skills': [s[0] for s in specs],
    'format': '4/4 passed YAML/name/description/compatibility checks',
    'source_integrity': 'All upstream files in 4 added skills match pinned Git blob identities; exact LF bytes restored.',
    'ars_local_quality_gates': json.loads((base / 'ars-gates-final.json').read_text()),
    'k_dense_functional_checks': json.loads((base / 'core-smoke.json').read_text()),
    'ltsf_live_bibtex': 'Fetched DOI 10.1609/aaai.v37i9.26317; local validation: 1 valid entry, zero errors/warnings/duplicates',
    'not_tested': ['Scientific output quality benchmark', 'Complete ARS upstream test suite', 'Desktop plugin packaging (direct skill install)', 'Optional PDF/AI-schematics/Google-Scholar toolchains'],
}
report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print('Added 4 provenance records; guide and validation report updated. Total research skills:', len(lock['skills']))
