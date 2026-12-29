const PARTS = [
  {
    part: 1,
    range: '1–8',
    bg: '#0c171a',
    deep: '#101b21',
    accent: '#79f2cb',
    muted: '#b1c6c3',
    title: 'Sifat Dasar & Rantai Logaritma',
    subtitle: 'Ubah basis, kuasai pangkat, dan coret rantai log.',
    tex: String.raw`\log_a b \cdot \log_b c = \log_a c`,
    note: '8 soal kuis dengan hitung mundur + pembahasan ringkas.',
  },
  {
    part: 2,
    range: '9–16',
    bg: '#0c1424',
    deep: '#111b2c',
    accent: '#82b5ff',
    muted: '#b6c7dc',
    title: 'Persamaan & Syarat Domain',
    subtitle: 'Samakan basis, faktorkan, dan saring akar yang gugur.',
    tex: String.raw`\log_a f(x) = \log_a g(x)`,
    note: 'Termasuk catatan koreksi kunci pada soal nomor 14.',
  },
  {
    part: 3,
    range: '17–24',
    bg: '#171028',
    deep: '#1a1429',
    accent: '#c6a3ff',
    muted: '#cdbfda',
    title: 'Log Bertingkat & Bentuk Kuadrat',
    subtitle: 'Kupas log bertumpuk, pakai permisalan, & cek hasil kali akar.',
    tex: String.raw`x^{\log_{10} x} = 10.000`,
    note: 'Termasuk catatan perbedaan kunci pada soal nomor 23.',
  },
  {
    part: 4,
    range: '25–32',
    bg: '#21140e',
    deep: '#241a15',
    accent: '#ffc380',
    muted: '#dac8b6',
    title: 'Persamaan Lanjut & Pertidaksamaan',
    subtitle: 'Mulai masuk irisan garis bilangan dan syarat numerus.',
    tex: String.raw`\log_2(x-1) + \log_2(x+1) \le 3`,
    note: 'Termasuk koreksi cetak tanda pada soal nomor 28.',
  },
  {
    part: 5,
    range: '33–40',
    bg: '#1f1119',
    deep: '#24131d',
    accent: '#ff8fc7',
    muted: '#dfb9cc',
    title: 'Pertidaksamaan, Grafik & Aplikasi',
    subtitle: 'Basis pecahan, fungsi logaritma, dan soal cerita penutup.',
    tex: String.raw`\log_{1/2}(2x^2 + 3x + 1) < 0`,
    note: 'Bagian penutup seri lengkap 40 soal Latihan Logaritma!',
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

function renderThemesRow(className) {
  const row = el('div', className);
  for (const p of PARTS) {
    const pill = el('div', 't-theme-pill', p.range);
    pill.style.background = p.accent;
    row.append(pill);
  }
  return row;
}

async function renderThumb() {
  main.append(el('div', 'thumb-bg'));
  const isWide = main.classList.contains('wide');

  if (isWide) {
    const left = el('div', 'thumb-w-left');
    const badges = el('div', 'thumb-w-badges');
    badges.append(el('div', 't-badge-main', 'BAB 3 · LOGARITMA'));
    badges.append(el('div', 't-badge-dur', '59 MENIT · 40 SOAL'));

    const h1 = el('h1', 'thumb-w-h1');
    h1.innerHTML = 'Kompilasi <span>40 Soal</span><br>Logaritma SMA';
    const sub = el('p', 'thumb-w-sub', 'Kuis hitung mundur + pembahasan lengkap No. 1–40');

    const card = el('div', 'thumb-w-card');
    const f = el('div', 'thumb-w-formula');
    katex.render(String.raw`\log_a(xy) = \log_a x + \log_a y \;\mid\; \log_{1/2} f(x) < 0`, f, { displayMode: false, throwOnError: true });
    card.append(f, renderThemesRow('thumb-w-themes'));

    left.append(badges, h1, sub, card);

    const hero = el('div', 'thumb-w-hero');
    const img = el('img');
    img.src = '../../../assets/presenter.png';
    img.alt = 'Presenter';
    hero.append(img);

    const sticker = el('div', 'thumb-w-sticker', 'NO. 1–40 FULL');
    main.append(left, hero, sticker);
    await document.fonts.ready;
    const kf = f.querySelector('.katex');
    if (kf && kf.getBoundingClientRect().width > f.clientWidth - 40) {
      f.style.fontSize = (parseFloat(getComputedStyle(f).fontSize) * (f.clientWidth - 40) / kf.getBoundingClientRect().width * 0.96).toFixed(1) + 'px';
    }
  } else {
    const top = el('div', 'thumb-v-top');
    top.append(el('div', 't-badge-main', 'BAB 3 · LOGARITMA'));
    top.append(el('div', 't-badge-dur', '59 MENIT'));

    const title = el('div', 'thumb-v-title');
    const h1 = el('h1');
    h1.innerHTML = 'Full <span>40 Soal</span><br>Logaritma';
    title.append(h1, el('p', '', 'Kuis hitung mundur + pembahasan tuntas No. 1–40'));

    const stat = el('div', 'thumb-v-stat');
    stat.append(el('strong', '', '1–40'));
    stat.append(el('span', '', '5 bagian bertema + koreksi kunci buku'));

    const hero = el('div', 'thumb-v-hero');
    const img = el('img');
    img.src = '../../../assets/presenter.png';
    img.alt = 'Presenter';
    hero.append(img);

    const card = el('div', 'thumb-v-card');
    const f = el('div', 'thumb-v-formula');
    katex.render(String.raw`\log_a(xy) = \log_a x + \log_a y`, f, { displayMode: false, throwOnError: true });
    card.append(f, renderThemesRow('thumb-v-themes'));

    const foot = el('div', 'thumb-v-foot', 'TKA SMA · UTBK-SNBT · MATEMATIKA');
    main.append(top, title, stat, hero, card, foot);
  }

  await document.fonts.ready;
  Motion.film({ fps, width: Number(main.dataset.width), height: Number(main.dataset.height), duration: 1 });
}

async function renderBumper(partNum) {
  const cfg = PARTS.find(p => p.part === partNum) || PARTS[0];
  main.style.setProperty('--bg', cfg.bg);
  main.style.setProperty('--deep', cfg.deep);
  main.style.setProperty('--accent', cfg.accent);
  main.style.setProperty('--muted', cfg.muted);

  main.append(el('div', 'backdrop'));

  const top = el('header', 'bumper-top');
  const brand = el('div', 'pill-brand');
  brand.append(el('span', 'dot'), document.createTextNode('LATIHAN SOAL 3'));
  top.append(brand, el('div', 'pill-range', `NO. ${cfg.range} / 40`));

  const hero = el('div', 'bumper-hero');
  hero.append(el('div', 'part-kicker', `BAGIAN ${cfg.part} DARI 5`));
  hero.append(el('h1', 'part-title', cfg.title));
  hero.append(el('p', 'part-subtitle', cfg.subtitle));

  const pres = el('div', 'bumper-presenter');
  pres.append(el('div', 'halo'));
  const img = el('img');
  img.src = '../../../assets/presenter.png';
  img.alt = 'Presenter';
  pres.append(img);

  const card = el('div', 'bumper-card');
  card.append(el('div', 'card-label', 'FOKUS BAGIAN INI'));
  const math = el('div', 'card-math');
  katex.render(cfg.tex, math, { displayMode: false, throwOnError: true });
  card.append(math);
  card.append(el('p', 'card-note', cfg.note));

  const svg = document.createElementNS(SVG_NS, 'svg');
  svg.setAttribute('class', 'doodle');
  svg.setAttribute('viewBox', '0 0 240 20');
  const path = document.createElementNS(SVG_NS, 'path');
  path.setAttribute('d', 'M 6 13 Q 70 4 126 11 T 234 9');
  svg.append(path);
  card.append(svg);

  const strip = el('div', 'batch-strip');
  for (const p of PARTS) {
    const chip = el('div', p.part === cfg.part ? 'batch-chip active' : 'batch-chip');
    chip.append(el('span', '', `BAG. ${p.part}`), document.createTextNode(p.range));
    strip.append(chip);
  }

  const prog = el('div', 'bumper-progress');
  const fill = el('div');
  prog.append(fill);

  const foot = el('div', 'bumper-foot');
  foot.append(el('span', '', 'BAB 3 · LOGARITMA'), el('span', '', 'KOMPILASI LENGKAP 40 SOAL'));

  main.append(top, hero, pres, card, strip, prog, foot);

  await document.fonts.ready;

  // Auto-fit formula if wider than card math box
  const katexEl = math.querySelector('.katex');
  if (katexEl) {
    const maxW = math.clientWidth - 40;
    const w = katexEl.getBoundingClientRect().width;
    if (w > maxW) {
      const cur = parseFloat(getComputedStyle(math).fontSize);
      math.style.fontSize = Math.max(24, cur * (maxW / w) * 0.94).toFixed(1) + 'px';
    }
  }

  const totalFrames = 75; // 2.5s @ 30fps
  const M = Motion.film({ fps, width: 1080, height: 1920, duration: totalFrames / fps });

  const len = path.getTotalLength();
  path.style.strokeDasharray = String(len);

  M.enter(top, { at: 0, frames: 10, from: { y: -16, opacity: 0 } });
  M.enter(hero, { at: 4, frames: 12, from: { y: 24, opacity: 0 } });
  M.enter(pres, { at: 6, frames: 14, from: { y: 34, opacity: 0 } });
  M.enter(card, { at: 8, frames: 14, from: { y: 30, opacity: 0 } });
  M.kf(path, 'strokeDashoffset', [[0, len], [18, len], [42, 0]]);
  M.kf(fill, 'scaleX', [[0, 0], [totalFrames - 1, 1]]);
  M.kf(pres, 'y', [[0, 0], [36, -6, 'softLand'], [totalFrames - 1, 0, 'softLand']]);

  M.seek(0);
}

if (main.classList.contains('thumbnail')) {
  window.__ready = renderThumb();
} else {
  const part = Number(main.dataset.part || 1);
  window.__ready = renderBumper(part);
}
