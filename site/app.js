(() => {
  'use strict';
  const D = window.UR;
  const $ = (s, el = document) => el.querySelector(s);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  const SUBJECTS = [
    { key: 'Physics', zh: '物理', color: '#FF4F00' },
    { key: 'Mathematics', zh: '數學', color: '#2662FE' },
    { key: 'Psychology', zh: '心理學', color: '#0FA05C' },
    { key: 'Philosophy', zh: '哲學', color: '#D80C65' },
  ];
  const ARC = { key: 'Archive', zh: '綜合總覽', color: '#8843DB' };
  const TYPES = {
    poster: { en: 'Posters', one: 'Poster', zh: '海報', ratio: '2:3', w: 2, h: 3 },
    card: { en: 'Cards', one: 'Card', zh: '學習圖卡', ratio: '3:4', w: 3, h: 4 },
    banner: { en: 'Banners', one: 'Banner', zh: '橫幅', ratio: '16:9', w: 16, h: 9 },
    bookmark: { en: 'Bookmarks', one: 'Bookmark', zh: '書籤', ratio: '1:3', w: 1, h: 3 },
  };
  const PLAT = {
    archive: { en: 'Library', zh: '定稿參考圖庫' },
    aimode: { en: 'AI Mode', zh: 'Google AI 模式' },
    flow: { en: 'Flow', zh: 'Google Flow' },
    chatgpt: { en: 'ChatGPT', zh: 'OpenAI' },
    jimeng: { en: 'Jimeng', zh: '即夢' },
  };

  const books = D.books.slice().sort((a, b) => a.no.localeCompare(b.no));
  const byNo = Object.fromEntries(books.map(b => [b.no, b]));
  const bySlug = Object.fromEntries(books.map(b => [b.slug, b]));
  const imgsOf = no => D.images.filter(i => i.book === no);
  const imgById = Object.fromEntries(D.images.map(i => [i.id, i]));
  const T = id => `img/t/${id}.webp`;
  const L = id => `img/l/${id}.webp`;
  const cut = (s, sep) => { const i = s.indexOf(sep); return i < 0 ? [s, ''] : [s.slice(0, i), s.slice(i + sep.length)]; };
  const zhMain = b => cut(b.zh, '：');
  const enMain = b => cut(b.en, ': ');
  const tag = s => `<span class="tag ${s === 'READ' ? 'is-read' : 'is-unread'}">${s === 'READ' ? 'Read' : 'Unread'}</span>`;
  const subj = k => SUBJECTS.find(s => s.key === k) || ARC;

  /* ---------- hero stats + legend ---------- */
  $('#s-books').textContent = books.length;
  $('#s-images').textContent = D.images.length;
  $('#s-read').textContent = `${books.filter(b => b.status === 'READ').length}/${books.length}`;
  $('#legend').innerHTML = SUBJECTS.map(s =>
    `<li data-color="${s.color}" style="--c:${s.color}"><i class="sq"></i>${s.key}<b>${books.filter(b => b.subject === s.key).length}</b></li>`).join('');

  /* ---------- index ---------- */
  const ix = { subject: 'all', status: 'all', view: 'wall' };
  function chips(group, items, state) {
    return items.map(it => `<button class="chip" data-g="${group}" data-v="${it.v}" aria-pressed="${state === it.v}"${it.c ? ` style="--c:${it.c}"` : ''}>${it.c ? '<i class="sq"></i>' : ''}${it.label}</button>`).join('');
  }
  function renderIndexFilters() {
    $('#index-filters').innerHTML =
      chips('subject', [{ v: 'all', label: 'All' }, ...SUBJECTS.map(s => ({ v: s.key, label: s.key, c: s.color }))], ix.subject) +
      '<span class="sep"></span>' +
      chips('status', [{ v: 'all', label: 'All' }, { v: 'READ', label: 'Read' }, { v: 'UNREAD', label: 'Unread' }], ix.status) +
      '<span class="sep"></span>' +
      chips('view', [{ v: 'wall', label: 'Wall' }, { v: 'list', label: 'List' }], ix.view);
  }
  function renderIndex() {
    renderIndexFilters();
    const list = books.filter(b => (ix.subject === 'all' || b.subject === ix.subject) && (ix.status === 'all' || b.status === ix.status));
    $('#index-empty').hidden = list.length > 0;
    $('#wall').hidden = ix.view !== 'wall';
    $('#list').hidden = ix.view !== 'list';
    $('#wall').innerHTML = list.map(b => {
      const c = imgById[b.cover] || { w: 2, h: 3 };
      return `<a class="tile" href="#/book/${b.slug}" style="--c:${b.color}">
        <div class="tile-img"><img loading="lazy" decoding="async" src="${T(b.cover)}" width="${c.w}" height="${c.h}" alt="${esc(zhMain(b)[0])}"></div>
        <div class="tile-meta"><span class="no"><i class="sq"></i>NO.${b.no}</span>${tag(b.status)}</div>
        <h3 class="tile-title"><span>${esc(zhMain(b)[0])}</span></h3>
        <p class="tile-en">${esc(enMain(b)[0])}</p>
      </a>`;
    }).join('');
    $('#list').innerHTML = `<div class="row head"><span>No.</span><span>Title</span><span class="c-author">Author</span><span class="c-subj">Discipline</span><span>Status</span><span class="c-count">Img</span></div>` +
      list.map(b => `<a class="row" href="#/book/${b.slug}" data-peek="${T(b.cover)}" style="--c:${b.color}">
        <span class="c-no">${b.no}</span>
        <span class="c-title"><b>${esc(zhMain(b)[0])}</b><em>${esc(b.en)}</em></span>
        <span class="c-author">${esc(b.author)}</span>
        <span class="c-subj"><i class="sq"></i>${b.subject}</span>
        <span class="c-status">${tag(b.status)}</span>
        <span class="c-count">${imgsOf(b.no).length}</span>
      </a>`).join('');
  }
  $('#index-filters').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    ix[b.dataset.g] = b.dataset.v; renderIndex();
  });

  // list hover preview
  const peek = $('#peek');
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (fine) {
    $('#list').addEventListener('mousemove', e => {
      const r = e.target.closest('.row[data-peek]');
      if (!r) { peek.classList.remove('on'); return; }
      if (peek.dataset.src !== r.dataset.peek) { peek.src = r.dataset.peek; peek.dataset.src = r.dataset.peek; }
      const x = Math.min(e.clientX + 28, innerWidth - 200), y = Math.min(e.clientY - 60, innerHeight - 290);
      peek.style.transform = `translate(${x}px, ${Math.max(70, y)}px)`;
      peek.classList.add('on');
    });
    $('#list').addEventListener('mouseleave', () => peek.classList.remove('on'));
  }

  /* ---------- archive ---------- */
  const ax = { type: 'all', subject: 'all', shown: 0, list: [] };
  const CHUNK = 72;
  function renderArchiveFilters() {
    $('#archive-filters').innerHTML =
      chips('type', [{ v: 'all', label: 'All' }, ...Object.entries(TYPES).map(([k, t]) => ({ v: k, label: `${t.en} ${t.ratio}` }))], ax.type) +
      '<span class="sep"></span>' +
      chips('subject', [{ v: 'all', label: 'All' }, ...SUBJECTS.map(s => ({ v: s.key, label: s.key, c: s.color }))], ax.subject);
  }
  function jItem(i) {
    const b = byNo[i.book];
    return `<button class="j" style="--r:${(i.w / i.h).toFixed(4)}" data-id="${i.id}" aria-label="${esc(zhMain(b)[0])} ${TYPES[i.type].one}">
      <img loading="lazy" decoding="async" src="${T(i.id)}" alt="">
      <span class="j-cap" style="--c:${b.color}"><i class="sq"></i>NO.${i.book} · ${TYPES[i.type].one} · ${PLAT[i.platform].en}</span>
    </button>`;
  }
  function renderArchive(reset = true) {
    if (reset) {
      renderArchiveFilters();
      ax.list = D.images.filter(i => (ax.type === 'all' || i.type === ax.type) && (ax.subject === 'all' || byNo[i.book].subject === ax.subject));
      if (ax.type === 'all') ax.list = interleave(ax.list);
      ax.shown = 0;
      $('#just').innerHTML = '';
    }
    const next = ax.list.slice(ax.shown, ax.shown + CHUNK);
    $('#just').insertAdjacentHTML('beforeend', next.map(jItem).join(''));
    ax.shown += next.length;
    $('#more').hidden = ax.shown >= ax.list.length;
    $('#more').textContent = `Load more — ${ax.shown} / ${ax.list.length}`;
  }
  // seeded shuffle: mixes books and formats so the wall reads as one archive
  function interleave(list) {
    const out = list.slice();
    let seed = 1213;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [out[i], out[j]] = [out[j], out[i]]; }
    return out;
  }
  $('#archive-filters').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    ax[b.dataset.g] = b.dataset.v; renderArchive();
  });
  $('#more').addEventListener('click', () => renderArchive(false));
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(es => { if (es[0].isIntersecting && ax.shown && ax.shown < ax.list.length && ax.shown < CHUNK * 3) renderArchive(false); }, { rootMargin: '400px' }).observe($('#more'));
  }
  $('#just').addEventListener('click', e => {
    const j = e.target.closest('.j'); if (!j) return;
    openLB(ax.list, ax.list.findIndex(i => i.id === j.dataset.id), true);
  });

  /* ---------- method ---------- */
  $('#budget').innerHTML = [...SUBJECTS, ARC].map(s =>
    `<div class="budget-row" style="--c:${s.color}"><span class="mono"><i class="sq"></i>${s.key}</span><span class="bar3"><i class="w"></i><i class="k"></i><i class="a"></i></span><span class="mono hex">${s.color}</span></div>`).join('');
  $('#formats').innerHTML = Object.entries(TYPES).map(([k, t], n) =>
    `<div class="fmt" style="--c:${SUBJECTS[n].color}"><div class="box" style="width:${Math.round(130 * t.w / t.h)}px"></div><p class="mono"><b>${D.images.filter(i => i.type === k).length}</b>${t.en} ${t.ratio}<br>${t.zh}</p></div>`).join('');
  $('#engines').innerHTML = ['aimode', 'flow', 'chatgpt', 'jimeng', 'archive'].map(p =>
    `<div><span class="mono">${PLAT[p].en}</span><b>${D.images.filter(i => i.platform === p).length}</b><small>${PLAT[p].zh}</small></div>`).join('');

  /* ---------- book view ---------- */
  const home = $('#home'), bookEl = $('#book');
  let homeScroll = 0, view = 'home', bookImgs = [], covers = [], coverI = 0;
  function renderBook(b) {
    const ims = imgsOf(b.no);
    bookImgs = ims;
    const bans = ims.filter(i => i.type === 'banner');
    const first = bans.find(i => i.id === b.banner) || bans[0];
    covers = first ? [first, ...bans.filter(i => i !== first)] : [];
    coverI = 0;
    const [zh1, zh2] = zhMain(b);
    const k = books.indexOf(b);
    const prev = books[(k - 1 + books.length) % books.length], next = books[(k + 1) % books.length];
    const s = subj(b.subject);
    const gal = Object.entries(TYPES).map(([type, t]) => {
      const list = ims.filter(i => i.type === type);
      if (!list.length) return '';
      return `<section class="gal"><div class="gal-head"><h3>${t.en}<em>${t.zh}</em></h3><span class="mono">${t.ratio} · ${list.length}</span></div>
        <div class="g-grid g-${type}">${list.map(i => `<figure><button class="g" data-id="${i.id}"><img loading="lazy" decoding="async" src="${T(i.id)}" width="${i.w}" height="${i.h}" alt="${esc(zh1)} ${t.one}"></button><figcaption>${PLAT[i.platform].en}</figcaption></figure>`).join('')}</div></section>`;
    }).join('');
    bookEl.style.setProperty('--c', b.color);
    bookEl.innerHTML = `
      <div class="book-top mono"><a href="#home">← Index</a><span>NO.${b.no} — ${k + 1} / ${books.length}</span></div>
      <header class="book-head">
        <div class="big-no ${b.status === 'READ' ? 'is-read' : 'is-unread'}" aria-hidden="true">${b.no}</div>
        <div class="book-titles">
          <h1>${esc(zh1)}</h1>
          ${zh2 ? `<p class="sub">${esc(zh2)}</p>` : ''}
          <p class="en">${esc(b.en)}</p>
          <dl class="facts">
            <div><dt>Author</dt><dd>${esc(b.author)}</dd></div>
            ${b.year ? `<div><dt>Year</dt><dd>${esc(b.year)}</dd></div>` : ''}
            <div><dt>Discipline</dt><dd><i class="sq"></i>${s.key} ${s.zh}</dd></div>
            <div><dt>Status</dt><dd>${tag(b.status)}</dd></div>
            <div><dt>Images</dt><dd>${ims.length}</dd></div>
          </dl>
        </div>
      </header>
      ${covers.length ? `<figure class="book-cover">
        <button class="g cover-stage" data-id="${covers[0].id}" aria-label="Open banner"><img src="${L(covers[0].id)}" alt="${esc(zh1)} Banner"></button>
        ${covers.length > 1 ? `<figcaption class="cover-nav mono">
          <button class="cv-step" data-d="-1" aria-label="Previous banner">←</button>
          <span class="cv-dots">${covers.map((c, n) => `<button data-i="${n}" aria-label="Banner ${n + 1}"${n ? '' : ' class="on"'}></button>`).join('')}</span>
          <span class="cv-count"></span>
          <button class="cv-step" data-d="1" aria-label="Next banner">→</button>
        </figcaption>` : ''}
      </figure>` : ''}
      <div class="book-body">
        <aside class="book-text">
          ${b.question ? `<p class="question">${esc(b.question)}</p>` : ''}
          ${b.thesis ? `<p class="thesis">${esc(b.thesis)}</p>` : ''}
          ${b.intro ? `<p class="intro">${esc(b.intro)}</p>` : ''}
          ${b.ideas.length ? `<ol class="ideas">${b.ideas.map((t, n) => `<li><span>0${n + 1}</span>${esc(t)}</li>`).join('')}</ol>` : ''}
        </aside>
        <div class="book-gal">${gal}</div>
      </div>
      <nav class="pager">
        <a href="#/book/${prev.slug}"><span class="mono">← NO.${prev.no}</span><b>${esc(zhMain(prev)[0])}</b></a>
        <a href="#/book/${next.slug}"><span class="mono">NO.${next.no} →</span><b>${esc(zhMain(next)[0])}</b></a>
      </nav>`;
    document.title = `NO.${b.no} ${zh1} — Unread / Read`;
    updateCoverCount();
  }
  function setCover(n) {
    if (!covers.length) return;
    coverI = (n + covers.length) % covers.length;
    const c = covers[coverI], stage = $('.cover-stage', bookEl);
    if (!stage) return;
    const img = $('img', stage);
    stage.dataset.id = c.id;
    img.classList.add('fade');
    const pre = new Image();
    pre.onload = pre.onerror = () => { if (covers[coverI] !== c) return; img.src = pre.src; img.classList.remove('fade'); };
    pre.src = L(c.id);
    bookEl.querySelectorAll('.cv-dots button').forEach((d, k) => d.classList.toggle('on', k === coverI));
    updateCoverCount();
    [1, -1].forEach(d => { const nb = covers[(coverI + d + covers.length) % covers.length]; new Image().src = L(nb.id); });
  }
  function updateCoverCount() {
    const el = $('.cv-count', bookEl); if (!el) return;
    const pad = x => String(x).padStart(2, '0');
    el.textContent = `${pad(coverI + 1)} / ${pad(covers.length)} — ${PLAT[covers[coverI].platform].en}`;
  }
  let cvx = null;
  bookEl.addEventListener('touchstart', e => { cvx = e.target.closest('.cover-stage') ? e.touches[0].clientX : null; }, { passive: true });
  bookEl.addEventListener('touchend', e => {
    if (cvx === null) return;
    const dx = e.changedTouches[0].clientX - cvx; cvx = null;
    if (Math.abs(dx) > 40) { setCover(coverI + (dx < 0 ? 1 : -1)); e.preventDefault(); }
  });
  bookEl.addEventListener('click', e => {
    const st = e.target.closest('.cv-step'); if (st) { setCover(coverI + Number(st.dataset.d)); return; }
    const dot = e.target.closest('.cv-dots button'); if (dot) { setCover(Number(dot.dataset.i)); return; }
    const g = e.target.closest('.g'); if (!g) return;
    openLB(bookImgs, bookImgs.findIndex(i => i.id === g.dataset.id), false);
  });

  /* ---------- routing ---------- */
  function route() {
    const h = decodeURIComponent(location.hash);
    const m = h.match(/^#\/book\/(.+)$/);
    if (m && bySlug[m[1]]) {
      if (view === 'home') homeScroll = scrollY;
      view = 'book';
      renderBook(bySlug[m[1]]);
      home.hidden = true; bookEl.hidden = false;
      fieldCtl.pause();
      window.scrollTo({ top: 0, behavior: 'instant' });
      setBar();
      return;
    }
    const wasBook = view === 'book';
    view = 'home';
    document.title = 'Unread / Read — 四學科藏書視覺誌';
    bookEl.hidden = true; home.hidden = false;
    fieldCtl.resume();
    const target = h && h !== '#home' && h !== '#top' ? document.querySelector(h.replace(/[^#\w-]/g, '')) : null;
    if (h === '#top') window.scrollTo({ top: 0, behavior: wasBook ? 'instant' : 'smooth' });
    else if (target) target.scrollIntoView({ behavior: wasBook ? 'instant' : 'smooth' });
    else if (wasBook) window.scrollTo({ top: homeScroll, behavior: 'instant' });
    setBar();
  }
  addEventListener('hashchange', route);

  /* ---------- bar ---------- */
  const bar = $('#bar');
  function setBar() { bar.classList.toggle('solid', view === 'book' || scrollY > innerHeight * .9 - 60); }
  addEventListener('scroll', setBar, { passive: true });

  /* ---------- lightbox ---------- */
  const lb = $('#lb'), lbImg = $('#lb-img');
  let lbList = [], lbI = 0, lbFromArchive = false;
  function showLB() {
    const i = lbList[lbI], b = byNo[i.book], t = TYPES[i.type];
    lbImg.src = T(i.id);
    const big = new Image();
    big.onload = () => { if (lbList[lbI] === i) lbImg.src = big.src; };
    big.src = L(i.id);
    lbImg.alt = `${zhMain(b)[0]} ${t.one}`;
    $('#lb-cap').innerHTML = `<i class="sq" style="--c:${b.color}"></i>NO.${b.no} ${esc(zhMain(b)[0])} — ${t.one} ${t.ratio} — ${PLAT[i.platform].en} — ${lbI + 1} / ${lbList.length}`;
    const link = $('#lb-book');
    link.hidden = !lbFromArchive;
    link.href = `#/book/${b.slug}`;
    link.textContent = 'Open book';
  }
  function openLB(list, i, fromArchive) {
    if (i < 0) return;
    lbList = list; lbI = i; lbFromArchive = fromArchive;
    showLB(); lb.hidden = false; document.body.style.overflow = 'hidden';
  }
  function closeLB() { lb.hidden = true; document.body.style.overflow = ''; lbImg.removeAttribute('src'); }
  const step = d => { lbI = (lbI + d + lbList.length) % lbList.length; showLB(); };
  $('#lb-close').onclick = closeLB;
  $('#lb-prev').onclick = () => step(-1);
  $('#lb-next').onclick = () => step(1);
  $('#lb-book').onclick = () => closeLB();
  $('#lb-stage').addEventListener('click', e => { if (e.target === e.currentTarget) closeLB(); });
  addEventListener('keydown', e => {
    if (lb.hidden) {
      if (view === 'book' && covers.length > 1 && !e.metaKey && !e.altKey && !e.ctrlKey) {
        if (e.key === 'ArrowRight') setCover(coverI + 1);
        else if (e.key === 'ArrowLeft') setCover(coverI - 1);
      }
      return;
    }
    if (e.key === 'Escape') closeLB();
    else if (e.key === 'ArrowRight') step(1);
    else if (e.key === 'ArrowLeft') step(-1);
  });
  let tx = null;
  lb.addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (tx === null) return;
    const dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
  });

  /* ---------- hero: contour line field ---------- */
  const noise3 = (() => {
    const g = [1, 1, 0, -1, 1, 0, 1, -1, 0, -1, -1, 0, 1, 0, 1, -1, 0, 1, 1, 0, -1, -1, 0, -1, 0, 1, 1, 0, -1, 1, 0, 1, -1, 0, -1, -1];
    const p = new Uint8Array(256); for (let i = 0; i < 256; i++) p[i] = i;
    let seed = 20261213;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = 255; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = p[i]; p[i] = p[j]; p[j] = t; }
    const P = new Uint8Array(512), M = new Uint8Array(512);
    for (let i = 0; i < 512; i++) { P[i] = p[i & 255]; M[i] = P[i] % 12; }
    const F = 1 / 3, G = 1 / 6;
    const c = (t, gi, x, y, z) => { if (t < 0) return 0; t *= t; return t * t * (g[gi] * x + g[gi + 1] * y + g[gi + 2] * z); };
    return (x, y, z) => {
      const s = (x + y + z) * F, i = Math.floor(x + s), j = Math.floor(y + s), k = Math.floor(z + s);
      const t = (i + j + k) * G, x0 = x - i + t, y0 = y - j + t, z0 = z - k + t;
      let i1, j1, k1, i2, j2, k2;
      if (x0 >= y0) {
        if (y0 >= z0) { i1 = 1; j1 = 0; k1 = 0; i2 = 1; j2 = 1; k2 = 0; }
        else if (x0 >= z0) { i1 = 1; j1 = 0; k1 = 0; i2 = 1; j2 = 0; k2 = 1; }
        else { i1 = 0; j1 = 0; k1 = 1; i2 = 1; j2 = 0; k2 = 1; }
      } else {
        if (y0 < z0) { i1 = 0; j1 = 0; k1 = 1; i2 = 0; j2 = 1; k2 = 1; }
        else if (x0 < z0) { i1 = 0; j1 = 1; k1 = 0; i2 = 0; j2 = 1; k2 = 1; }
        else { i1 = 0; j1 = 1; k1 = 0; i2 = 1; j2 = 1; k2 = 0; }
      }
      const x1 = x0 - i1 + G, y1 = y0 - j1 + G, z1 = z0 - k1 + G;
      const x2 = x0 - i2 + 2 * G, y2 = y0 - j2 + 2 * G, z2 = z0 - k2 + 2 * G;
      const x3 = x0 - 1 + 3 * G, y3 = y0 - 1 + 3 * G, z3 = z0 - 1 + 3 * G;
      const ii = i & 255, jj = j & 255, kk = k & 255;
      return 32 * (
        c(.6 - x0 * x0 - y0 * y0 - z0 * z0, M[ii + P[jj + P[kk]]] * 3, x0, y0, z0) +
        c(.6 - x1 * x1 - y1 * y1 - z1 * z1, M[ii + i1 + P[jj + j1 + P[kk + k1]]] * 3, x1, y1, z1) +
        c(.6 - x2 * x2 - y2 * y2 - z2 * z2, M[ii + i2 + P[jj + j2 + P[kk + k2]]] * 3, x2, y2, z2) +
        c(.6 - x3 * x3 - y3 * y3 - z3 * z3, M[ii + 1 + P[jj + 1 + P[kk + 1]]] * 3, x3, y3, z3));
    };
  })();

  const fieldCtl = (() => {
    const cv = $('#field'), ctx = cv.getContext('2d'), hero = $('.hero');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const INK = '#0A0A0A';
    const LEVELS = []; for (let v = -0.65; v <= 0.66; v += 0.13) LEVELS.push(v);
    const ACC = LEVELS.findIndex(v => v > 0.05);
    let W = 0, H = 0, dpr = 1, cell = 9, cols = 0, rows = 0, vals = null;
    let font = '', fs = 0, tx0 = 0, y1 = 0, y2 = 0;
    let pinned = null, onScreen = true, paused = false, raf = 0, last = 0;
    // 重點等高線輪流換成書目的四個學科色：每色停留 HOLD 毫秒，再用 FADE 毫秒漸變到下一色；
    // 一次只有一種顏色，維持「每張圖只用一種學科色」的規則。滑過圖例時固定為該學科色。
    const HOLD = 4000, FADE = 900, CYC = SUBJECTS.map(s => s.color);
    const CYC_RGB = CYC.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
    const still = Math.floor(Math.random() * CYC.length); // 減少動態時：每次載入固定一色
    function cycleColor(t) {
      if (reduce) return CYC[still];
      const n = CYC.length, k = Math.floor(t / (HOLD + FADE)), f = t - k * (HOLD + FADE);
      if (f < HOLD) return CYC[k % n];
      const a = CYC_RGB[k % n], b = CYC_RGB[(k + 1) % n], u = (f - HOLD) / FADE, e = u * u * (3 - 2 * u);
      return `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * e)).join(',')})`;
    }
    const mouse = { x: 0, y: 0, tx: 0, ty: 0, a: 0, ta: 0 };

    function layout() {
      const r = hero.getBoundingClientRect();
      W = r.width; H = r.height; dpr = Math.min(devicePixelRatio || 1, 2);
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      cell = W < 700 ? 7 : 9;
      cols = Math.ceil(W / cell); rows = Math.ceil(H / cell);
      vals = new Float32Array((cols + 1) * (rows + 1));
      const m = Math.max(20, Math.min(W * 0.04, 64));
      // 大螢幕等比放大（以 1440×860 的畫面為準）：資訊框等元素放大 k 倍，巨字的上下間距也乘 k
      const k = W < 700 ? 1 : Math.min(1.6, Math.max(1, Math.min(W / 1440, H / 860)));
      document.documentElement.style.setProperty('--k', k.toFixed(4));
      const fam = '"Helvetica Neue", Helvetica, "UR Heros", Arial, sans-serif';
      ctx.font = `700 100px ${fam}`;
      const w100 = ctx.measureText('UNREAD').width;
      const meta = $('.hero-meta').getBoundingClientRect();
      const top = meta.bottom - r.top + (W < 700 ? 28 : 40 * k);
      const base = H - m - (W < 700 ? 40 : 34 * k);
      fs = Math.min((W - 2 * m) / w100 * 100 * 0.995, (base - top) / 1.56);
      font = `700 ${fs}px ${fam}`;
      tx0 = m - fs * 0.04;
      y2 = base;
      y1 = y2 - fs * 0.82;
    }
    function march(l) {
      const C = cols + 1;
      for (let j = 0; j < rows; j++) {
        const y = j * cell;
        for (let i = 0; i < cols; i++) {
          const o = j * C + i;
          const a = vals[o], b = vals[o + 1], c = vals[o + C + 1], d = vals[o + C];
          const idx = (a > l ? 8 : 0) | (b > l ? 4 : 0) | (c > l ? 2 : 0) | (d > l ? 1 : 0);
          if (idx === 0 || idx === 15) continue;
          const x = i * cell;
          const tX = x + cell * (l - a) / (b - a), rY = y + cell * (l - b) / (c - b);
          const bX = x + cell * (l - d) / (c - d), lY = y + cell * (l - a) / (d - a);
          const X1 = x + cell, Y1 = y + cell;
          switch (idx) {
            case 1: case 14: ctx.moveTo(x, lY); ctx.lineTo(bX, Y1); break;
            case 2: case 13: ctx.moveTo(bX, Y1); ctx.lineTo(X1, rY); break;
            case 3: case 12: ctx.moveTo(x, lY); ctx.lineTo(X1, rY); break;
            case 4: case 11: ctx.moveTo(tX, y); ctx.lineTo(X1, rY); break;
            case 6: case 9: ctx.moveTo(tX, y); ctx.lineTo(bX, Y1); break;
            case 7: case 8: ctx.moveTo(x, lY); ctx.lineTo(tX, y); break;
            case 5: ctx.moveTo(x, lY); ctx.lineTo(tX, y); ctx.moveTo(bX, Y1); ctx.lineTo(X1, rY); break;
            case 10: ctx.moveTo(tX, y); ctx.lineTo(X1, rY); ctx.moveTo(x, lY); ctx.lineTo(bX, Y1); break;
          }
        }
      }
    }
    function draw(t) {
      mouse.x += (mouse.tx - mouse.x) * 0.09; mouse.y += (mouse.ty - mouse.y) * 0.09;
      mouse.a += (mouse.ta - mouse.a) * 0.05;
      const s = 1 / (W < 700 ? 230 : 360), z = t * 0.000045, C = cols + 1;
      const R = 2 * 130 * 130, A = mouse.a * 0.62;
      for (let j = 0; j <= rows; j++) {
        const y = j * cell;
        for (let i = 0; i <= cols; i++) {
          const x = i * cell;
          let v = noise3(x * s, y * s, z);
          if (A > 0.002) { const dx = x - mouse.x, dy = y - mouse.y; v -= A * Math.exp(-(dx * dx + dy * dy) / R); }
          vals[j * C + i] = v;
        }
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      ctx.lineCap = 'round';
      for (let k = 0; k < LEVELS.length; k++) {
        ctx.beginPath(); march(LEVELS[k]);
        if (k === ACC) { ctx.strokeStyle = pinned || cycleColor(t); ctx.lineWidth = 1.8; }
        else { ctx.strokeStyle = INK; ctx.lineWidth = 0.8; }
        ctx.stroke();
      }
      // knock the field out around the giant type, then set the type
      ctx.font = font; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round';
      ctx.globalCompositeOperation = 'destination-out';
      ctx.lineWidth = Math.max(10, fs * 0.075);
      ctx.strokeText('UNREAD', tx0, y1); ctx.fillText('UNREAD', tx0, y1);
      ctx.strokeText('/ READ', tx0, y2); ctx.fillText('/ READ', tx0, y2);
      ctx.globalCompositeOperation = 'source-over';
      ctx.lineWidth = Math.max(1.2, fs * 0.006); ctx.strokeStyle = INK;
      ctx.strokeText('UNREAD', tx0, y1);
      ctx.fillStyle = INK; ctx.fillText('/ READ', tx0, y2);
    }
    function loop(t) {
      raf = 0;
      if (paused || !onScreen) return;
      if (t - last > 32) { last = t; draw(t); }
      raf = requestAnimationFrame(loop);
    }
    function kick() { if (!raf && !reduce && !paused && onScreen) raf = requestAnimationFrame(loop); }
    function redraw() { layout(); draw(reduce ? 0 : performance.now()); }

    hero.addEventListener('pointermove', e => {
      const r = cv.getBoundingClientRect();
      mouse.tx = e.clientX - r.left; mouse.ty = e.clientY - r.top;
      if (mouse.ta === 0) { mouse.x = mouse.tx; mouse.y = mouse.ty; }
      mouse.ta = 1;
      if (reduce) draw(0);
    });
    hero.addEventListener('pointerleave', () => { mouse.ta = 0; });
    $('#legend').addEventListener('mouseover', e => {
      const li = e.target.closest('li'); pinned = li ? li.dataset.color : null; if (reduce) draw(0);
    });
    $('#legend').addEventListener('mouseleave', () => { pinned = null; if (reduce) draw(0); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(es => { onScreen = es[0].isIntersecting; kick(); }).observe(hero);
    }
    document.addEventListener('visibilitychange', () => { paused = document.hidden || view !== 'home'; kick(); });
    let rt = 0;
    addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(redraw, 120); });
    const start = () => { redraw(); kick(); };
    // 畫布不會觸發網頁字型下載：先載入巨字字型（Windows 用 UR Heros），再開始畫
    if (document.fonts && document.fonts.load) Promise.all([document.fonts.load('700 100px "UR Heros"', 'UNREAD'), document.fonts.ready]).then(start, start); else start();
    return {
      pause() { paused = true; },
      resume() { paused = document.hidden; if (!W) redraw(); kick(); },
    };
  })();

  /* ---------- go ---------- */
  renderIndex();
  renderArchive();
  route();
  setBar();
})();
