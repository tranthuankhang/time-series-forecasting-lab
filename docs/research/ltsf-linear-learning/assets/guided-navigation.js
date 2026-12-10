// Progressive navigation only. The reading itself needs no JavaScript.
(() => {
  const entries = window.__GUIDED_READING__.entries;
  const order = window.__GUIDED_READING__.formalOrder;
  const slideMap = window.__GUIDED_READING__.slideMap;
  const byId = new Map(entries.map(e => [e.id, e]));
  const crumb = document.getElementById('current-breadcrumb');
  const pdf = document.getElementById('current-pdf');
  const pager = document.getElementById('current-pager');
  const regions = [
    ['dau-trang', 'Bắt đầu: chọn lượt đọc'],
    ['luot-1', 'Lượt 1: Đọc định hướng — lộ trình, không phải mục của paper'],
    ['luot-2', 'Lượt 2: Đọc theo mục gốc'],
    ['phu-luc-bo-sung', 'Phụ lục bổ sung — nguồn arXiv:2205.13504v3'],
    ['paper-title-context', 'Ngữ cảnh giới thiệu nhóm — không phải mục trong paper'],
    ['ban-do-slide', 'Bản đồ hai chiều: paper ↔ slide'],
    ['thuat-ngu', 'Tra thuật ngữ — công cụ hỗ trợ'],
    ['lo-trinh-slide', 'Luyện thuyết trình slide 1–10 — phần hỗ trợ'],
    ['doi-chieu', 'Đối chiếu nguồn và số liệu — phần hỗ trợ'],
    ['nguon-va-kiem-tra', 'Nguồn, độ bao phủ và kiểm tra'],
    ['bibtex', 'Bibliography — nguồn tham khảo'],
    ...Array.from({length: 10}, (_, i) => ['slide-'+(i+1), 'Luyện nói → Slide '+(i+1)])
  ];
  const labels = new Map(regions);
  const markers = [...entries.map(e => e.id), ...regions.map(r => r[0])]
    .map(id => document.getElementById(id)).filter(Boolean);
  let last = '';
  function link(target, label) {
    const a = document.createElement('a'); a.href = '#'+target; a.textContent = label; return a;
  }
  function show(id) {
    if (id === last) return;
    last = id; pager.replaceChildren();
    document.querySelectorAll('[data-entry]').forEach(a => a.removeAttribute('aria-current'));
    const e = byId.get(id);
    if (e) {
      pdf.hidden = false;
      crumb.textContent = e.breadcrumb || e.original+' — '+e.vi;
      pdf.href = e.pdfHref;
      pdf.textContent = (e.kind === 'appendix-heading' ? 'Mở phụ lục PDF' : 'Mở đúng trang PDF')+' ↗';
      const a = document.querySelector('[data-entry="'+id+'"]');
      if (a) {
        a.setAttribute('aria-current', 'location');
        const pane = a.closest('aside'), box = a.getBoundingClientRect(), frame = pane.getBoundingClientRect();
        if (box.top < frame.top + 8 || box.bottom > frame.bottom - 8)
          pane.scrollTop += box.top - frame.top - 34;
      }
      let formal = e;
      while (formal && !order.includes(formal.id)) formal = byId.get(formal.parent);
      if (formal) {
        const i = order.indexOf(formal.id);
        if (i > 0) pager.append(link(order[i-1], '← Mục trước'));
        if (i < order.length-1) pager.append(link(order[i+1], 'Mục tiếp →'));
      }
    } else {
      pdf.hidden = true;
      crumb.textContent = labels.get(id) || 'Phần hỗ trợ';
      if (['dau-trang', 'luot-1', 'luot-2'].includes(id)) document.querySelector('.layout > aside').scrollTop = 0;
      const slide = /^slide-(\d+)$/.exec(id);
      if (slide) {
        const first = slideMap[slide[1]]?.[0];
        if (first) pager.append(link(first, 'Quay về phần cần học →'));
      } else pager.append(link(id === 'luot-1' ? 'paper-abstract' : 'luot-1', id === 'luot-1' ? 'Bắt đầu Abstract →' : 'Lượt đọc định hướng'));
    }
  }
  let scheduled = false;
  function update() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(() => {
      scheduled = false;
      const threshold = document.querySelector('.current-location').getBoundingClientRect().bottom + 90;
      let active = null, nearest = -Infinity;
      for (const node of markers) {
        const top = node.getBoundingClientRect().top;
        if (top <= threshold && top >= nearest) { nearest = top; active = node; }
      }
      show(active?.id || 'dau-trang');
    });
  }
  addEventListener('hashchange', () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (byId.has(id) || labels.has(id)) show(id);
    setTimeout(update, 80);
  });
  addEventListener('scroll', update, {passive: true});
  update();
})();
