const SECTIONS = [
  {
    part: 1,
    chip: 'Materi',
    range: 'MATERI C',
    accent: '#74D4B0',
    title: 'Pertidaksamaan &\nFungsi Log',
    subtitle: 'Kurva naik vs turun, asimtot x = 0, & aturan balik tanda.',
    pill: 'KONSEP INTI',
    bubble: 'Ingat satu aturan: basis di antara 0 dan 1 bikin tanda dibalik!',
    tex: String.raw`0 < a < 1 \;\Rightarrow\; \text{tanda dibalik}`,
  },
  {
    part: 2,
    chip: '18–20',
    range: 'SOAL 18–20',
    accent: '#F4B860',
    title: 'Irisan Domain &\nBalik Tanda',
    subtitle: 'Basis 2 tetap, basis ½ dibalik, & trik eliminasi opsi 3 detik.',
    pill: 'CEK IRISAN',
    bubble: 'Jangan lupa syarat numerus positif + catatan koreksi Soal 18!',
    tex: String.raw`\log_{\frac{1}{2}} f(x) \ge \log_{\frac{1}{2}} g(x) \;\Rightarrow\; f(x) \le g(x)`,
  },
  {
    part: 3,
    chip: '21–22',
    range: 'SOAL 21–22',
    accent: '#B7A6F6',
    title: 'Kuadrat Log &\nPecahan Log',
    subtitle: 'Misal p = log x, anti-kali-silang, & syarat ketat x ≠ 1.',
    pill: 'ANTI-JEBAKAN',
    bubble: 'Termasuk koreksi cetak Soal 22: x harus kurang dari 1, bukan ≤ 1!',
    tex: String.raw`\frac{p^2 + p - 6}{p} \le 0 \quad (x > 0,\; x \neq 1)`,
  },
  {
    part: 4,
    chip: '23–24',
    range: 'SOAL 23–24',
    accent: '#9EE078',
    title: 'Tukar Silang &\nAnti-Bagi-Kasus',
    subtitle: 'Identitas x^(log 2) = 2^(log x) & log dua ruas bebas bagi kasus.',
    pill: 'SOLUSI SMART',
    bubble: 'Dua soal tipe HOTS jadi super pendek pakai trik tukar silang!',
    tex: String.raw`x^{\log 2} = 2^{\log x}`,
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
    const pres = el('div', 'thumb-w-pres');
    const img = el('img');
    img.src = '../../../assets/presenter-azzam.png';
    img.alt = 'Azzam';
    pres.append(img);
    const sticker = el('div', 'thumb-w-sticker', 'NO. 18–24 FULL');

    const right = el('div', 'thumb-w-right');
    const badges = el('div', 'thumb-w-badges');
    badges.append(el('div', 't-badge-main', 'BAB 3 · BAGIAN C'));
    badges.append(el('div', 't-badge-dur', '10:32 · FULL'));

    const h1 = el('h1', 'thumb-w-h1');
    h1.innerHTML = '<span>Pertidaksamaan</span><br><span>& Fungsi Log</span><br>+ Soal No. 18–24';
    const sub = el('p', 'thumb-w-sub', 'Materi kurva & aturan + 7 pembahasan anti-jebakan');

    const card = el('div', 'thumb-w-card');
    const f = el('div', 'thumb-w-formula');
    katex.render(String.raw`\log_a f(x) \ge \log_a g(x) \;\mid\; x^{\log 2} = 2^{\log x}`, f, { displayMode: false, throwOnError: true });
    card.append(f, makeChips('thumb-w-secs'));
    right.append(badges, h1, sub, card);

    main.append(pres, sticker, right);
    await document.fonts.ready;
    fitTex(f, 36);
  } else {
    const top = el('div', 'thumb-v-top');
    top.append(el('div', 't-badge-main', 'BAB 3 · BAGIAN C'));
    top.append(el('div', 't-badge-dur', '10+ MENIT'));

    const title = el('div', 'thumb-v-title');
    const h1 = el('h1');
    h1.innerHTML = '<span>Pertidaksamaan</span><br>& Fungsi Log';
    title.append(h1, el('p', '', 'Materi lengkap + 7 pembahasan soal No. 18–24'));

    const card = el('div', 'thumb-v-card');
    const f = el('div', 'thumb-v-formula');
    katex.render(String.raw`0 < a < 1 \;\Rightarrow\; \text{balik tanda}`, f, { displayMode: false, throwOnError: true });
    card.append(f, makeChips('thumb-v-secs'));

    const bottom = el('div', 'thumb-v-bottom');
    const pres = el('div', 'thumb-v-pres');
    const img = el('img');
    img.src = '../../../assets/presenter-azzam.png';
    img.alt = 'Azzam';
    pres.append(img);

    const stat = el('div', 'thumb-v-stat');
    stat.append(el('strong', '', '18–24'));
    stat.append(el('span', '', 'Kurva fungsi, irisan domain & trik tukar silang'));
    bottom.append(pres, stat);

    const foot = el('div', 'thumb-v-foot', 'TKA SMA · UTBK-SNBT · MATEMATIKA');
    main.append(top, title, card, bottom, foot);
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
  brand.append(el('span', 'dot'), document.createTextNode('BAB 3 · PERTIDAKSAMAAN LOG'));
  top.append(brand, el('div', 'pill-range', cfg.range));

  const hero = el('div', 'bumper-hero');
  hero.append(el('div', 'part-kicker', `BAGIAN ${cfg.part} DARI 4`));
  hero.append(el('h1', 'part-title', cfg.title));
  hero.append(el('p', 'part-subtitle', cfg.subtitle));

  const card = el('div', 'bumper-card');
  card.append(el('div', 'card-label', 'FOKUS BAGIAN INI'));
  const math = el('div', 'card-math');
  katex.render(cfg.tex, math, { displayMode: false, throwOnError: true });
  card.append(math);

  const svg = document.createElementNS(SVG_NS, 'svg');
  svg.setAttribute('class', 'doodle');
  svg.setAttribute('viewBox', '0 0 280 22');
  const path = document.createElementNS(SVG_NS, 'path');
  path.setAttribute('d', 'M 6 14 Q 82 5 148 12 T 274 10');
  svg.append(path);
  card.append(svg);

  const pres = el('div', 'bumper-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);

  const bubble = el('div', 'bumper-note-bubble');
  bubble.append(el('div', 'b-pill', cfg.pill), el('p', '', cfg.bubble));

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
  foot.append(el('span', '', 'NORDIC SLATE CHALKBOARD STUDIO'), el('span', '', 'KOMPILASI C · NO. 18–24'));

  main.append(top, hero, card, pres, bubble, strip, prog, foot);

  await document.fonts.ready;
  fitTex(math, 44);

  const totalFrames = 75;
  const M = Motion.film({ fps, width: 1080, height: 1920, duration: totalFrames / fps });

  const len = path.getTotalLength();
  path.style.strokeDasharray = String(len);

  M.enter(top, { at: 0, frames: 10, from: { y: -14, opacity: 0 } });
  M.enter(hero, { at: 4, frames: 12, from: { y: 20, opacity: 0 } });
  M.enter(card, { at: 6, frames: 14, from: { y: 26, opacity: 0 } });
  M.enter(pres, { at: 9, frames: 13, from: { y: 24, opacity: 0 } });
  M.enter(bubble, { at: 12, frames: 12, from: { x: 18, opacity: 0 } });
  M.kf(path, 'strokeDashoffset', [[0, len], [18, len], [42, 0]]);
  M.kf(fill, 'scaleX', [[0, 0], [totalFrames - 1, 1]]);
  M.seek(0);
}

if (main.classList.contains('thumbnail')) {
  window.__ready = renderThumb();
} else {
  window.__ready = renderBumper(Number(main.dataset.part || 1));
}
