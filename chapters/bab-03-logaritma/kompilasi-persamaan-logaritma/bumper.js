const SECTIONS = [
  {
    part: 1,
    chip: 'Materi',
    range: 'MATERI B',
    accent: '#147A6F',
    title: 'Materi Persamaan Logaritma',
    subtitle: '3 pola inti + aturan emas syarat basis dan numerus.',
    pill: 'KONSEP DASAR',
    bubble: 'Pahami polanya sekali, semua soal No. 10–17 auto gampang!',
    tex: String.raw`\log_a f(x) = \log_a g(x) \;\Rightarrow\; f(x) = g(x)`,
  },
  {
    part: 2,
    chip: '10–12',
    range: 'SOAL 10–12',
    accent: '#C8553D',
    title: 'Pola Dasar & Beda Basis',
    subtitle: 'Filter akar gugur, basis desimal, dan trik pecah 24.',
    pill: 'CEK SYARAT',
    bubble: 'Nggak usah log 192 — pecah secukupnya biar hemat energi!',
    tex: String.raw`8^{x+1} = 24^{x-1} \;\Rightarrow\; 2^6 = 3^{x-1}`,
  },
  {
    part: 3,
    chip: '13–15',
    range: 'SOAL 13–15',
    accent: '#7C3F6B',
    title: 'Log Bertumpuk & Basis Variabel',
    subtitle: 'Kupas log dari luar, simplifikasi target, & eliminasi basis.',
    pill: 'ANTI-PRANK',
    bubble: 'Termasuk catatan koreksi label opsi C pada soal nomor 13.',
    tex: String.raw`\log_4(x^2) = \log_{2^2}(x^2) = \log_2 x`,
  },
  {
    part: 4,
    chip: '16–17',
    range: 'SOAL 16–17',
    accent: '#4B4699',
    title: 'Bentuk Kuadrat & Trik Vieta',
    subtitle: 'Solusi Smart hasil kali akar & awas jebakan tanda minus.',
    pill: 'SOLUSI SMART',
    bubble: 'Langsung pakai rumus cepat pangkat minus b per a!',
    tex: String.raw`x_1 \cdot x_2 = p^{-\frac{b}{a}}`,
  },
];

const main = document.getElementById('main');
const fps = 30;
const SVG_NS = 'http://www.w3.org/2000/svg';

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null && text !== '') node.textContent = text;
  return node;
}

function fitTex(box, pad = 36) {
  const kf = box.querySelector('.katex');
  if (!kf) return;
  const maxW = box.clientWidth - pad;
  if (maxW <= 40) return;
  const w = kf.getBoundingClientRect().width;
  if (w > maxW) {
    const cur = parseFloat(getComputedStyle(box).fontSize);
    box.style.fontSize = Math.max(20, cur * (maxW / w) * 0.95).toFixed(1) + 'px';
  }
}

function makeChips(className) {
  const row = el('div', className);
  for (const s of SECTIONS) {
    const pill = el('div', 't-sec-pill', s.chip);
    pill.style.background = s.accent;
    row.append(pill);
  }
  return row;
}

async function renderThumb() {
  main.append(el('div', 'backdrop'));
  const isWide = main.classList.contains('wide');

  if (isWide) {
    const left = el('div', 'thumb-w-left');
    const badges = el('div', 'thumb-w-badges');
    badges.append(el('div', 't-badge-main', 'BAB 3 · BAGIAN B'));
    badges.append(el('div', 't-badge-dur', '12 MENIT · FULL'));

    const h1 = el('h1', 'thumb-w-h1');
    h1.innerHTML = '<span>Persamaan Logaritma</span><br>+ Soal No. 10–17';
    const sub = el('p', 'thumb-w-sub', 'Materi 3 pola inti + 8 pembahasan anti-jebakan');

    const card = el('div', 'thumb-w-card');
    const f = el('div', 'thumb-w-formula');
    katex.render(String.raw`\log_a f(x) = c \;\Rightarrow\; f(x) = a^c \;\mid\; x_1 x_2 = p^{-b/a}`, f, { displayMode: false, throwOnError: true });
    card.append(f, makeChips('thumb-w-secs'));
    left.append(badges, h1, sub, card);

    const pres = el('div', 'thumb-w-pres');
    const img = el('img');
    img.src = '../../../assets/presenter-azzam.png';
    img.alt = 'Azzam';
    pres.append(img);

    const sticker = el('div', 'thumb-w-sticker', 'NO. 10–17 FULL');
    main.append(left, pres, sticker);
    await document.fonts.ready;
    fitTex(f, 36);
  } else {
    const top = el('div', 'thumb-v-top');
    top.append(el('div', 't-badge-main', 'BAB 3 · BAGIAN B'));
    top.append(el('div', 't-badge-dur', '12 MENIT'));

    const title = el('div', 'thumb-v-title');
    const h1 = el('h1');
    h1.innerHTML = '<span>Persamaan</span><br>Logaritma';
    title.append(h1, el('p', '', 'Materi lengkap + 8 pembahasan soal No. 10–17'));

    const pres = el('div', 'thumb-v-pres');
    const img = el('img');
    img.src = '../../../assets/presenter-azzam.png';
    img.alt = 'Azzam';
    pres.append(img);

    const stat = el('div', 'thumb-v-stat');
    stat.append(el('strong', '', '10–17'));
    stat.append(el('span', '', 'Materi 3 pola inti + trik cepat Vieta'));

    const card = el('div', 'thumb-v-card');
    const f = el('div', 'thumb-v-formula');
    katex.render(String.raw`x_1 \cdot x_2 = p^{-\frac{b}{a}}`, f, { displayMode: false, throwOnError: true });
    card.append(f, makeChips('thumb-v-secs'));

    const foot = el('div', 'thumb-v-foot', 'TKA SMA · UTBK-SNBT · MATEMATIKA');
    main.append(top, title, pres, stat, card, foot);
    await document.fonts.ready;
    fitTex(f, 36);
  }

  Motion.film({ fps, width: Number(main.dataset.width), height: Number(main.dataset.height), duration: 1 });
}

async function renderBumper(partNum) {
  const cfg = SECTIONS.find(s => s.part === partNum) || SECTIONS[0];
  main.style.setProperty('--accent', cfg.accent);
  main.append(el('div', 'backdrop'));

  const top = el('header', 'bumper-top');
  const brand = el('div', 'pill-brand');
  brand.append(el('span', 'dot'), document.createTextNode('BAB 3 · PERSAMAAN LOG'));
  top.append(brand, el('div', 'pill-range', cfg.range));

  const hero = el('div', 'bumper-hero');
  hero.append(el('div', 'part-kicker', `BAGIAN ${cfg.part} DARI 4`));
  hero.append(el('h1', 'part-title', cfg.title));
  hero.append(el('p', 'part-subtitle', cfg.subtitle));

  const pres = el('div', 'bumper-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);

  const bubble = el('div', 'bumper-note-bubble');
  bubble.append(el('div', 'b-pill', cfg.pill), el('p', '', cfg.bubble));

  const card = el('div', 'bumper-card');
  card.append(el('div', 'card-label', 'FOKUS BAGIAN INI'));
  const math = el('div', 'card-math');
  katex.render(cfg.tex, math, { displayMode: false, throwOnError: true });
  card.append(math);

  const svg = document.createElementNS(SVG_NS, 'svg');
  svg.setAttribute('class', 'doodle');
  svg.setAttribute('viewBox', '0 0 240 20');
  const path = document.createElementNS(SVG_NS, 'path');
  path.setAttribute('d', 'M 6 13 Q 70 4 126 11 T 234 9');
  svg.append(path);
  card.append(svg);

  const strip = el('div', 'section-strip');
  for (const s of SECTIONS) {
    const chip = el('div', s.part === cfg.part ? 'sec-chip active' : 'sec-chip');
    chip.append(el('span', '', `BAG. ${s.part}`), document.createTextNode(s.chip));
    strip.append(chip);
  }

  const prog = el('div', 'bumper-progress');
  const fill = el('div');
  prog.append(fill);

  const foot = el('div', 'bumper-foot');
  foot.append(el('span', '', 'WARM PAPER STUDY DECK'), el('span', '', 'KOMPILASI B · NO. 10–17'));

  main.append(top, hero, pres, bubble, card, strip, prog, foot);

  await document.fonts.ready;
  fitTex(math, 40);

  const totalFrames = 75;
  const M = Motion.film({ fps, width: 1080, height: 1920, duration: totalFrames / fps });

  const len = path.getTotalLength();
  path.style.strokeDasharray = String(len);

  M.enter(top, { at: 0, frames: 10, from: { y: -14, opacity: 0 } });
  M.enter(hero, { at: 4, frames: 12, from: { y: 20, opacity: 0 } });
  M.enter(pres, { at: 6, frames: 13, from: { y: 26, opacity: 0 } });
  M.enter(bubble, { at: 9, frames: 12, from: { x: 18, opacity: 0 } });
  M.enter(card, { at: 8, frames: 14, from: { y: 28, opacity: 0 } });
  M.kf(path, 'strokeDashoffset', [[0, len], [18, len], [42, 0]]);
  M.kf(fill, 'scaleX', [[0, 0], [totalFrames - 1, 1]]);
  M.seek(0);
}

if (main.classList.contains('thumbnail')) {
  window.__ready = renderThumb();
} else {
  window.__ready = renderBumper(Number(main.dataset.part || 1));
}
