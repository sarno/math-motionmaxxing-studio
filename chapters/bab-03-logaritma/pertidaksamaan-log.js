const main = document.getElementById('main');
const fps = 30;
const toFrame = s => Math.round(s * fps);
const SVG_NS = 'http://www.w3.org/2000/svg';

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null && text !== '') node.textContent = text;
  return node;
}

function svgEl(tag, attrs = {}) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  return node;
}

async function readJson(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error('Gagal membaca ' + path);
  return res.json();
}

function renderTex(tex, target) {
  katex.render(tex, target, { displayMode: false, throwOnError: true });
}

function mathRow(item, isQuestion = false) {
  const obj = typeof item === 'string' ? { tex: item } : item;
  const row = el('div', 'math-row');
  if (obj.lead) row.classList.add('lead');
  if (isQuestion) row.classList.add('question-box');
  if (obj.label) {
    row.classList.add('with-label');
    row.append(el('span', 'row-label', obj.label));
  }
  const wrap = el('span', 'tex-wrap');
  renderTex(obj.tex, wrap);
  row.append(wrap);
  return row;
}

/* SVG Coordinate Plot of y = log_2(x) and y = log_{1/2}(x) */
function buildLogGraph(cfg) {
  const box = el('div', 'graph-box');
  const head = el('div', 'graph-head');
  head.append(el('span', '', cfg.title || 'Grafik Fungsi Logaritma'));
  const legend = el('div', 'graph-legend');
  const l1 = el('span', 'legend-item');
  const sw1 = el('span', 'legend-swatch');
  sw1.style.background = '#74D4B0';
  l1.append(sw1, document.createTextNode('a > 1 (naik)'));
  const l2 = el('span', 'legend-item');
  const sw2 = el('span', 'legend-swatch');
  sw2.style.background = '#F4B860';
  l2.append(sw2, document.createTextNode('0 < a < 1 (turun)'));
  legend.append(l1, l2);
  head.append(legend);
  box.append(head);

  const W = 840;
  const H = 410;
  const xMin = -0.6;
  const xMax = 6.2;
  const yMin = -2.8;
  const yMax = 2.8;
  const padL = 48;
  const padR = 36;
  const padT = 26;
  const padB = 34;

  const px = x => padL + ((x - xMin) / (xMax - xMin)) * (W - padL - padR);
  const py = y => padT + ((yMax - y) / (yMax - yMin)) * (H - padT - padB);

  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}`, class: 'log-graph-svg' });

  // Subtle integer grid
  for (let gx = 1; gx <= 6; gx++) {
    svg.append(svgEl('line', {
      x1: px(gx), y1: padT, x2: px(gx), y2: H - padB,
      stroke: 'rgba(240,245,243,0.07)', 'stroke-width': 1.5,
    }));
  }
  for (let gy = -2; gy <= 2; gy++) {
    if (gy === 0) continue;
    svg.append(svgEl('line', {
      x1: px(0), y1: py(gy), x2: W - padR, y2: py(gy),
      stroke: 'rgba(240,245,243,0.07)', 'stroke-width': 1.5,
    }));
  }

  // Vertical asymptote x = 0 highlighted
  svg.append(svgEl('line', {
    x1: px(0), y1: padT - 4, x2: px(0), y2: H - padB + 4,
    stroke: '#F08A7E', 'stroke-width': 3.5, 'stroke-dasharray': '9 7',
  }));
  svg.append(svgEl('rect', {
    x: px(0) + 14, y: padT - 4, width: 158, height: 32, rx: 9,
    fill: '#151E22', stroke: '#F08A7E', 'stroke-width': 1.5, opacity: 0.94,
  }));
  const asyLabel = svgEl('text', {
    x: px(0) + 93, y: padT + 19,
    fill: '#F08A7E', 'font-size': 18, 'font-weight': 820,
    'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
  });
  asyLabel.textContent = 'Asimtot x = 0';
  svg.append(asyLabel);

  // X axis
  svg.append(svgEl('line', {
    x1: padL - 8, y1: py(0), x2: W - padR + 12, y2: py(0),
    stroke: '#A7BBB5', 'stroke-width': 3,
  }));
  svg.append(svgEl('path', {
    d: `M ${W - padR + 4} ${py(0) - 7} L ${W - padR + 16} ${py(0)} L ${W - padR + 4} ${py(0) + 7}`,
    fill: 'none', stroke: '#A7BBB5', 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
  }));
  const xTxt = svgEl('text', {
    x: W - padR + 16, y: py(0) + 28,
    fill: '#D7E3DF', 'font-size': 21, 'font-weight': 800,
    'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'end',
  });
  xTxt.textContent = 'x';
  svg.append(xTxt);

  // Axis ticks
  for (const gx of [1, 2, 4]) {
    const t = svgEl('text', {
      x: px(gx), y: py(0) + (gx === 1 ? 30 : 28),
      fill: '#A7BBB5', 'font-size': 19, 'font-weight': 700,
      'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
    });
    t.textContent = String(gx);
    svg.append(t);
  }

  // Sample real curves
  const buildCurve = (fn, color) => {
    const pts = [];
    const steps = 140;
    for (let i = 0; i <= steps; i++) {
      // Cluster samples near x=0 using quadratic spacing
      const u = i / steps;
      const x = 0.14 + (5.86) * (u * u);
      const y = fn(x);
      if (y < yMin - 0.1 || y > yMax + 0.1) continue;
      pts.push(`${pts.length ? 'L' : 'M'} ${px(x).toFixed(1)} ${py(y).toFixed(1)}`);
    }
    const path = svgEl('path', {
      d: pts.join(' '),
      fill: 'none', stroke: color, 'stroke-width': 6,
      'stroke-linecap': 'round', 'stroke-linejoin': 'round',
    });
    svg.append(path);
    return path;
  };

  const curveUp = buildCurve(x => Math.log2(x), '#74D4B0');
  const curveDown = buildCurve(x => -Math.log2(x), '#F4B860');

  // Curve labels (clear of curves)
  const upLbl = svgEl('text', {
    x: px(3.65), y: py(2.0) - 32,
    fill: '#74D4B0', 'font-size': 22, 'font-weight': 850,
    'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
  });
  upLbl.textContent = 'y = log₂ x  (a > 1)';
  svg.append(upLbl);

  const dnLbl = svgEl('text', {
    x: px(3.65), y: py(-2.0) + 46,
    fill: '#F4B860', 'font-size': 22, 'font-weight': 850,
    'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
  });
  dnLbl.textContent = 'y = log½ x  (0 < a < 1)';
  svg.append(dnLbl);

  // Intercept point (1, 0)
  svg.append(svgEl('circle', {
    cx: px(1), cy: py(0), r: 10,
    fill: '#F5F8F6', stroke: '#151E22', 'stroke-width': 4,
  }));
  const ptTag = svgEl('rect', {
    x: px(1) + 12, y: py(0) - 42, width: 78, height: 32, rx: 10,
    fill: '#F5F8F6',
  });
  svg.append(ptTag);
  const ptTxt = svgEl('text', {
    x: px(1) + 51, y: py(0) - 20,
    fill: '#151E22', 'font-size': 20, 'font-weight': 880,
    'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
  });
  ptTxt.textContent = '(1, 0)';
  svg.append(ptTxt);

  box.append(svg);
  return { box, curves: [curveUp, curveDown] };
}

/* Multi-Track Intersection Number Line (up to 3 tracks) */
function buildIntersectionLine(cfg) {
  const box = el('div', 'inter-box');
  const head = el('div', 'inter-head');
  head.append(el('span', '', cfg.title || 'Irisan Garis Bilangan'));
  const resLbl = el('b', '');
  renderTex(cfg.resultTex, resLbl);
  head.append(resLbl);
  box.append(head);

  const W = 860;
  const tracks = cfg.tracks || [];
  const rowH = 92;
  const H = tracks.length * rowH + 22;
  const padL = 196;
  const padR = 44;
  const [minV, maxV] = cfg.range;
  const xOf = v => padL + ((v - minV) / (maxV - minV)) * (W - padL - padR);

  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}`, class: 'inter-svg' });
  svg.style.height = H + 'px';

  // Vertical dashed guide lines aligned across all tracks
  for (const g of cfg.guides || []) {
    const gx = xOf(g.at);
    svg.append(svgEl('line', {
      x1: gx, y1: 18, x2: gx, y2: H - 14,
      stroke: 'rgba(240,245,243,0.18)', 'stroke-width': 2, 'stroke-dasharray': '5 6',
    }));
  }

  tracks.forEach((tr, idx) => {
    const y = idx * rowH + 50;
    const isFinal = tr.kind === 'final';
    const color = tr.color || (isFinal ? '#74D4B0' : tr.kind === 'domain' ? '#7FB8F6' : '#F4B860');

    // Track label on the left
    const lblBg = svgEl('rect', {
      x: 0, y: y - 19, width: 168, height: 38, rx: 10,
      fill: isFinal ? color : '#202C30',
      stroke: isFinal ? color : '#35474D',
      'stroke-width': 1.5,
    });
    svg.append(lblBg);
    const lbl = svgEl('text', {
      x: 84, y: y + 7,
      fill: isFinal ? '#131C1F' : '#E5EEEC',
      'font-size': 18, 'font-weight': 860,
      'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
    });
    lbl.textContent = tr.label;
    svg.append(lbl);

    // Axis line
    svg.append(svgEl('line', {
      x1: padL - 12, y1: y, x2: W - padR + 12, y2: y,
      stroke: '#52686F', 'stroke-width': 3.5, 'stroke-linecap': 'round',
    }));
    svg.append(svgEl('path', {
      d: `M ${W - padR + 4} ${y - 7} L ${W - padR + 16} ${y} L ${W - padR + 4} ${y + 7}`,
      fill: 'none', stroke: '#52686F', 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
    }));
    svg.append(svgEl('path', {
      d: `M ${padL - 4} ${y - 7} L ${padL - 16} ${y} L ${padL - 4} ${y + 7}`,
      fill: 'none', stroke: '#52686F', 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
    }));

    // Shaded interval bars
    for (const iv of tr.intervals || []) {
      const x1 = xOf(iv.from);
      const x2 = xOf(iv.to);
      svg.append(svgEl('rect', {
        x: Math.min(x1, x2), y: y - (isFinal ? 13 : 10),
        width: Math.max(4, Math.abs(x2 - x1)), height: isFinal ? 26 : 20, rx: 9,
        fill: color, opacity: isFinal ? 0.58 : 0.34,
        stroke: color, 'stroke-width': isFinal ? 2.5 : 1.5,
      }));
    }

    // Optional sign-test badges above axis
    for (const sg of tr.signs || []) {
      const sx = xOf(sg.at);
      const sTxt = svgEl('text', {
        x: sx, y: y - 22,
        fill: sg.sign === '+' ? '#74D4B0' : '#F08A7E',
        'font-size': 24, 'font-weight': 900,
        'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
      });
      sTxt.textContent = sg.sign;
      svg.append(sTxt);
    }

    // Boundary dots (hollow or filled) with auto-offset for tight label pairs
    const pts = [...(tr.points || [])].sort((a, b) => a.at - b.at);
    pts.forEach((pt, pi) => {
      const px = xOf(pt.at);
      svg.append(svgEl('circle', {
        cx: px, cy: y, r: isFinal ? 10 : 8.5,
        fill: pt.filled ? color : '#151E22',
        stroke: color, 'stroke-width': 3.5,
      }));
      if (pt.label) {
        let dx = 0;
        const prev = pts[pi - 1];
        const next = pts[pi + 1];
        if (next && Math.abs(xOf(next.at) - px) < 56) dx = -12;
        else if (prev && Math.abs(px - xOf(prev.at)) < 56) dx = 12;
        const t = svgEl('text', {
          x: px + dx, y: y + 32,
          fill: isFinal ? '#F5F9F7' : '#C8D6D2',
          'font-size': 18, 'font-weight': 800,
          'font-family': 'Inter, system-ui, sans-serif', 'text-anchor': 'middle',
        });
        t.textContent = pt.label;
        svg.append(t);
      }
    });
  });

  box.append(svg);
  return { box };
}

function buildCompareCards(items) {
  const grid = el('div', 'compare-grid');
  const cards = [];
  for (const c of items) {
    const card = el('div', `cmp-card ${c.kind}`);
    card.append(el('div', 'cmp-badge', c.badge));
    card.append(el('div', 'cmp-title', c.title));
    const m = el('div', 'cmp-math');
    renderTex(c.tex, m);
    card.append(m);
    if (c.note) card.append(el('div', 'cmp-note', c.note));
    grid.append(card);
    cards.push(card);
  }
  return { grid, cards };
}

function buildRuleGrid(rules) {
  const wrap = el('div', 'rule-grid');
  const items = [];
  for (const r of rules) {
    const item = el('div', 'rule-item');
    item.append(el('div', 'rule-badge', r.badge));
    const body = el('div', 'rule-body');
    body.append(el('div', 'rule-title', r.title));
    if (r.desc) body.append(el('div', 'rule-desc', r.desc));
    item.append(body);
    if (r.tex) {
      const mini = el('div', 'rule-mini');
      renderTex(r.tex, mini);
      item.append(mini);
    }
    wrap.append(item);
    items.push(item);
  }
  return { wrap, items };
}

function buildTrap(trap) {
  const box = el('div', 'trap-box');
  box.append(el('div', 'trap-icon', '!'));
  const copy = el('div', 'trap-copy');
  copy.append(el('b', '', trap.title || 'Awas Jebakan'));
  copy.append(document.createTextNode(trap.text));
  box.append(copy);
  return box;
}

function fitTexInside(container, paddingPx = 20) {
  const katexEl = container.querySelector('.katex');
  if (!katexEl) return;
  const maxW = container.clientWidth - paddingPx;
  if (maxW <= 40) return;
  const cur = parseFloat(getComputedStyle(container).fontSize);
  const w = katexEl.getBoundingClientRect().width;
  if (w > maxW) {
    container.style.fontSize = Math.max(16, cur * (maxW / w) * 0.95).toFixed(1) + 'px';
  }
}

function fitAllFormulas() {
  for (const row of main.querySelectorAll('.math-row')) {
    const label = row.querySelector('.row-label');
    const pad = label ? label.getBoundingClientRect().width + 68 : 48;
    const wrap = row.querySelector('.tex-wrap');
    if (wrap) {
      const maxW = row.clientWidth - pad;
      const katexEl = wrap.querySelector('.katex');
      if (katexEl && maxW > 40) {
        const w = katexEl.getBoundingClientRect().width;
        if (w > maxW) {
          const cur = parseFloat(getComputedStyle(row).fontSize);
          row.style.fontSize = Math.max(18, cur * (maxW / w) * 0.95).toFixed(1) + 'px';
        }
      }
    }
  }
  for (const box of main.querySelectorAll('.mini-soal-math, .choice .opt-math, .cmp-math, .answer-math, .rule-mini')) {
    fitTexInside(box, 12);
  }
}

function attachDoodle(M, card, targetEl, startFrame, kind = 'underline') {
  if (!targetEl) return;
  const katexEl = targetEl.querySelector('.katex') || targetEl;
  const cardRect = card.getBoundingClientRect();
  const r = katexEl.getBoundingClientRect();
  if (!r.width || !r.height) return;

  const svg = svgEl('svg', { class: 'doodle' });
  const path = svgEl('path', kind === 'circle' ? { class: 'circle' } : {});
  const x = r.left - cardRect.left;
  const y = r.top - cardRect.top;
  const w = r.width;
  const h = r.height;

  if (kind === 'circle') {
    if (w > 240) {
      // Generous rounded chalk frame for wide expressions / fractions
      const l = x - 18;
      const rEdge = x + w + 18;
      const t = y - 10;
      const b = y + h + 12;
      const rad = 18;
      const d = [
        `M ${l + rad} ${t}`,
        `L ${rEdge - rad} ${t}`,
        `Q ${rEdge} ${t} ${rEdge} ${t + rad}`,
        `L ${rEdge} ${b - rad}`,
        `Q ${rEdge} ${b} ${rEdge - rad} ${b}`,
        `L ${l + rad} ${b}`,
        `Q ${l} ${b} ${l} ${b - rad}`,
        `L ${l} ${t + rad}`,
        `Q ${l} ${t} ${l + rad + 4} ${t + 1}`,
      ].join(' ');
      path.setAttribute('d', d);
    } else {
      const cx = x + w / 2;
      const cy = y + h / 2;
      const rx = w / 2 + 28;
      const ry = h / 2 + 16;
      const d = [
        `M ${cx - rx} ${cy}`,
        `C ${cx - rx} ${cy - 1.32 * ry}, ${cx + rx} ${cy - 1.36 * ry}, ${cx + rx} ${cy}`,
        `C ${cx + rx} ${cy + 1.32 * ry}, ${cx - rx} ${cy + 1.30 * ry}, ${cx - rx + 6} ${cy - 5}`,
      ].join(' ');
      path.setAttribute('d', d);
    }
  } else {
    const uy = y + h + 7;
    path.setAttribute('d', `M ${x - 2} ${uy} q ${w * 0.25} 7 ${w * 0.5} 1 t ${w * 0.52} -2`);
  }
  svg.append(path);
  card.append(svg);

  const len = path.getTotalLength();
  path.style.strokeDasharray = String(len);
  const drawAt = startFrame + 16;
  M.kf(path, 'strokeDashoffset', [[0, len], [drawAt, len], [drawAt + 18, 0]]);
}

function addCaptions(M, host, spoken, stopFrame) {
  let i = 0;
  while (i < spoken.length) {
    let j = i + 1;
    let chars = spoken[i].word.length;
    while (j < spoken.length && j - i < 5 && chars + spoken[j].word.length + 1 <= 29) {
      chars += spoken[j].word.length + 1;
      j++;
    }
    const group = spoken.slice(i, j);
    const pill = el('div', 'caption-pill');
    const from = toFrame(group[0].start);
    const rawClose = spoken[j] ? toFrame(spoken[j].start) : toFrame(group.at(-1).end) + 5;
    const close = Math.max(from + 1, Math.min(rawClose, stopFrame));

    for (const [k, w] of group.entries()) {
      if (k) pill.append(' ');
      const span = el('span', '', w.word);
      pill.append(span);
      const b = toFrame(w.start);
      const e = Math.max(b + 1, toFrame(w.end));
      M.kf(span, 'color', [
        [0, '#F5F8F6'],
        [Math.max(0, b - 1), '#F5F8F6'],
        [b, '#FFD479'],
        [e, '#FFD479'],
        [e + 1, '#F5F8F6'],
      ]);
    }
    host.append(pill);
    M.show(pill, from, close);
    i = j;
  }
}

function animatePresenter(M, slot, lines, words) {
  const rotKeys = [[0, 0]];
  const yKeys = [[0, 0]];
  for (const [i, line] of lines.entries()) {
    const s = toFrame(line.start);
    const e = toFrame(line.end);
    rotKeys.push([s, 0], [s + 14, i % 2 ? -1.7 : 1.7, 'softLand'], [e, 0, 'softLand']);
    yKeys.push([s, 0], [s + 10, -4, 'softLand'], [e, 0, 'softLand']);
  }
  M.kf(slot, 'rotation', rotKeys);
  M.kf(slot, 'y', yKeys);

  for (const [idx, bar] of [...slot.querySelectorAll('.voice-pill i')].entries()) {
    const map = new Map([[0, 0.25]]);
    for (const [n, w] of words.entries()) {
      const s = toFrame(w.start);
      const e = toFrame(w.end);
      const mid = Math.round((s + e) / 2);
      map.set(s, 0.25);
      if (mid > s && mid < e) map.set(mid, [0.95, 0.5, 0.78][(idx + n) % 3]);
      map.set(e, 0.25);
    }
    M.kf(bar, 'scaleY', [...map].sort((a, b) => a[0] - b[0]));
  }
}

function renderVerticalThumb(lesson) {
  main.append(el('div', 'backdrop'));
  const top = el('div', 'thumb-v-top');
  top.append(el('div', 'thumb-chip', lesson.thumbChip || lesson.seriesBadgeLeft));
  top.append(el('div', 'thumb-subchip', lesson.thumbSubchip || 'BAB 3 · LOGARITMA'));

  const headBlock = el('div', 'thumb-v-headblock');
  headBlock.append(el('h1', 'thumb-v-headline', lesson.thumbTitle || lesson.title));
  headBlock.append(el('p', 'thumb-v-sub', lesson.thumbSubtitle || ''));

  const card = el('div', 'thumb-v-card');
  const qList = Array.isArray(lesson.thumbMath) ? lesson.thumbMath : (lesson.question || []);
  for (const tex of qList) card.append(mathRow(tex, true));
  const cta = el('div', 'thumb-cta');
  cta.append(el('span', '', lesson.thumbCta || 'Cek grafik & irisan syaratnya'));
  cta.append(el('span', '', '→'));
  card.append(cta);

  const bottom = el('div', 'thumb-v-bottom');
  const pres = el('div', 'thumb-v-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);

  const callout = el('div', 'thumb-v-callout');
  callout.append(el('div', 'pill', lesson.thumbPill || 'TRIK CEPAT'));
  callout.append(el('p', '', lesson.thumbCallout || 'Tanda tetap atau dibalik?'));
  bottom.append(pres, callout);

  const footer = el('div', 'thumb-v-footer', 'TKA SMA · UTBK-SNBT · MATEMATIKA');
  main.append(top, headBlock, card, bottom, footer);
}

function renderWideThumb(lesson) {
  main.append(el('div', 'backdrop'));
  const pres = el('div', 'thumb-w-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);
  const sticker = el('div', 'thumb-w-sticker', lesson.thumbPill || 'TRIK KILAT');

  const right = el('div', 'thumb-w-right');
  const badges = el('div', 'thumb-w-badges');
  badges.append(el('div', 'thumb-chip', lesson.thumbChip || lesson.seriesBadgeLeft));
  badges.append(el('div', 'thumb-subchip', lesson.thumbSubchip || 'BAB 3 · LOGARITMA'));
  const h1 = el('h1', 'thumb-w-headline', lesson.thumbTitle || lesson.title);

  const card = el('div', 'thumb-w-card');
  const qList = Array.isArray(lesson.thumbMath) ? lesson.thumbMath : (lesson.question || []);
  for (const tex of qList.slice(0, 2)) card.append(mathRow(tex, true));
  const cta = el('div', 'thumb-cta');
  cta.append(el('span', '', lesson.thumbCta || 'Pembahasan santai & anti-jebakan'));
  cta.append(el('span', '', '→'));
  card.append(cta);

  right.append(badges, h1, card);
  main.append(pres, sticker, right);
}

async function init() {
  const lesson = await readJson('lesson.json');
  main.style.setProperty('--accent', lesson.accent || '#74D4B0');
  const width = Number(main.dataset.width || 1080);
  const height = Number(main.dataset.height || 1920);

  if (main.classList.contains('thumbnail')) {
    if (main.classList.contains('wide')) renderWideThumb(lesson);
    else renderVerticalThumb(lesson);
    await document.fonts.ready;
    fitAllFormulas();
    Motion.film({ fps, width, height, duration: 1 });
    return;
  }

  const [lines, words] = await Promise.all([
    readJson('audio/vo.lines.json'),
    readJson('audio/vo.words.json'),
  ]);
  if (lines.length !== lesson.beats.length) {
    throw new Error(`Jumlah baris VO (${lines.length}) != jumlah beat (${lesson.beats.length})`);
  }

  main.append(el('div', 'backdrop'));

  // Bottom Presenter + Caption Dock
  const dock = el('div', 'presenter-dock');
  const presSlot = el('div', 'presenter-squircle');
  const sqInner = el('div', 'squircle-inner');
  const pImg = el('img');
  pImg.src = '../../../assets/presenter-azzam.png';
  pImg.alt = 'Azzam';
  sqInner.append(pImg);
  const voicePill = el('div', 'voice-pill');
  voicePill.setAttribute('aria-hidden', 'true');
  voicePill.append(el('i'), el('i'), el('i'));
  presSlot.append(sqInner, voicePill);

  const captionWrap = el('div', 'caption-bubble-wrap');
  dock.append(presSlot, captionWrap);

  // Bottom Timeline Strip
  const timelineStrip = el('div', 'timeline-strip');
  const dots = el('div', 'step-dots');
  const rail = el('div', 'progress-rail');
  const fill = el('div', 'progress-fill');
  rail.append(fill);
  const stepCounter = el('div', 'step-counter');
  timelineStrip.append(dots, rail, stepCounter);

  const totalBeats = lesson.beats.length;
  const builtScenes = [];

  for (const [i, beat] of lesson.beats.entries()) {
    const accent = beat.accent || lesson.accent || '#74D4B0';
    const scene = el('section', 'scene');
    scene.style.setProperty('--accent', accent);

    // Top studio strip
    const strip = el('header', 'studio-strip');
    const cPill = el('div', 'chapter-pill');
    cPill.append(el('span', 'dot'), el('b', '', lesson.seriesBadgeLeft || 'BAB 3'), document.createTextNode(lesson.seriesBadgeRight || 'PERTIDAKSAMAAN'));
    strip.append(cPill);
    if (beat.modePill || lesson.modePill) {
      strip.append(el('div', 'mode-pill', beat.modePill || lesson.modePill));
    }

    // Full-width editorial header
    const edHead = el('div', 'editorial-header');
    const kr = el('div', 'kicker-row');
    kr.append(el('div', 'kicker', beat.kicker || (i === 0 ? 'MULAI' : `LANGKAH ${i}`)));
    edHead.append(kr);
    edHead.append(el('h1', beat.title.length > 34 ? 'headline long' : 'headline', beat.title));
    if (beat.subtitle) edHead.append(el('p', 'subhead', beat.subtitle));

    // Main chalkboard
    const bZone = el('div', 'board-zone');
    const board = el('div', beat.compact ? 'board compact' : 'board');

    const enterItems = [];
    let doodleTarget = null;
    let doodleKind = 'underline';
    let graphCurves = null;

    if (lesson.mode === 'soal' && i >= 1 && lesson.miniSoal) {
      const ms = el('div', 'mini-soal');
      ms.append(el('span', 'mini-soal-label', 'SOAL'));
      const mt = el('div', 'mini-soal-math');
      renderTex(lesson.miniSoal, mt);
      ms.append(mt);
      board.append(ms);
    }

    if (beat.prompt) board.append(el('p', 'prompt', beat.prompt));

    if (lesson.mode === 'soal' && i === 0 && lesson.question) {
      const qRows = el('div', 'rows');
      lesson.question.forEach((q, idx) => {
        const mr = mathRow(q, true);
        qRows.append(mr);
        if (idx === 0) doodleTarget = mr;
      });
      board.append(qRows);

      if (lesson.options && lesson.options.length) {
        const choices = el('div', 'choices');
        lesson.options.forEach((opt, idx) => {
          const ch = el('div', 'choice');
          if (lesson.options.length === 5 && idx === 4) ch.classList.add('span-full');
          ch.append(el('b', '', 'ABCDE'[idx]));
          const om = el('div', 'opt-math');
          renderTex(opt, om);
          ch.append(om);
          choices.append(ch);
          enterItems.push(ch);
        });
        board.append(choices);
      }
    }

    if (beat.logGraph) {
      const g = buildLogGraph(beat.logGraph);
      board.append(g.box);
      graphCurves = g.curves;
    }

    if (beat.compareCards) {
      const cc = buildCompareCards(beat.compareCards);
      board.append(cc.grid);
      enterItems.push(...cc.cards);
    }

    if (beat.rules) {
      const rg = buildRuleGrid(beat.rules);
      board.append(rg.wrap);
      enterItems.push(...rg.items);
    }

    if (beat.rows) {
      const rowsDiv = el('div', 'rows');
      beat.rows.forEach((r, idx) => {
        const mr = mathRow(r, Boolean(beat.heroQuestion && idx === 0));
        rowsDiv.append(mr);
        if (idx === 0 && !doodleTarget) doodleTarget = mr;
        else if (idx > 0) enterItems.push(mr);
      });
      board.append(rowsDiv);
    }

    if (beat.intersectionLine) {
      const il = buildIntersectionLine(beat.intersectionLine);
      board.append(il.box);
      enterItems.push(il.box);
    }

    if (beat.answerBanner) {
      const ab = el('div', 'answer-banner');
      ab.append(el('div', 'answer-tag', beat.answerBanner.label));
      const am = el('div', 'answer-math');
      renderTex(beat.answerBanner.tex, am);
      ab.append(am);
      board.append(ab);
      doodleTarget = am;
      doodleKind = 'circle';
      enterItems.push(ab);
    }

    if (beat.trap) {
      const tb = buildTrap(beat.trap);
      board.append(tb);
      enterItems.push(tb);
    }

    if (beat.tip) {
      const tipBox = el('div', 'tip-box');
      tipBox.append(el('div', 'tip-label', beat.tip.label || 'TRIK KILAT'));
      tipBox.append(el('div', 'tip-text', beat.tip.text));
      board.append(tipBox);
      enterItems.push(tipBox);
    }

    if (beat.note) board.append(el('p', 'note', beat.note));

    bZone.append(board);
    scene.append(strip, edHead, bZone);
    main.append(scene);

    builtScenes.push({
      scene, edHead, board, enterItems, doodleTarget, doodleKind, graphCurves, accent,
      counterText: `${i + 1} / ${totalBeats}`,
    });
  }

  main.append(dock, timelineStrip);

  await document.fonts.ready;
  fitAllFormulas();

  const totalEnd = toFrame(lines.at(-1).end + 1.15);
  const M = Motion.film({ fps, width, height, duration: totalEnd / fps });

  // Measure board bounds & SVG doodles BEFORE M.show/M.enter hides anything
  builtScenes.forEach((sc, i) => {
    const rect = sc.board.getBoundingClientRect();
    if (rect.bottom > 1352) {
      console.error(`OVERFLOW_BOARD beat=${i + 1} bottom=${rect.bottom.toFixed(1)}px (> 1352px)`);
    }
    const start = i === 0 ? 0 : Math.max(0, toFrame(lines[i].start) - 4);
    if (sc.doodleTarget) attachDoodle(M, sc.board, sc.doodleTarget, start, sc.doodleKind);
    if (sc.graphCurves) {
      sc.graphCurves.forEach((curve, idx) => {
        const len = curve.getTotalLength();
        curve.style.strokeDasharray = String(len);
        const at = start + 14 + idx * 24;
        M.kf(curve, 'strokeDashoffset', [[0, len], [at, len], [at + 32, 0]]);
      });
    }
  });

  // Step dots & progress bar
  const dotColors = [];
  for (let s = 0; s < totalBeats; s++) {
    const d = el('i');
    dots.append(d);
    dotColors.push(d);
  }
  M.kf(fill, 'scaleX', [[0, 0], [totalEnd - 1, 1]]);

  const stepColorKeys = [];
  builtScenes.forEach((sc, i) => {
    const start = i === 0 ? 0 : Math.max(0, toFrame(lines[i].start) - 4);
    const stop = lines[i + 1] ? toFrame(lines[i + 1].start) - 4 : totalEnd;

    stepColorKeys.push([start, sc.accent]);
    if (stop - 1 > start) stepColorKeys.push([stop - 1, sc.accent]);

    M.show(sc.scene, start, stop);
    M.enter(sc.edHead, { at: start, frames: 10, from: { y: 16, opacity: 0 } });
    M.enter(sc.board, { at: start, frames: 12, from: { y: 22, opacity: 0 } });

    const usable = Math.max(30, toFrame(lines[i].end) - start - 18);
    if (lesson.mode === 'soal' && i === 0) {
      sc.enterItems.forEach((item, idx) => {
        M.enter(item, { at: start + 14 + idx * 5, frames: 10, from: { y: 10, opacity: 0 } });
      });
    } else {
      const count = sc.enterItems.length;
      sc.enterItems.forEach((item, idx) => {
        const at = start + Math.round((usable * (idx + 0.55)) / Math.max(1, count + 0.45));
        M.enter(item, { at, frames: 10, from: { y: 14, opacity: 0 } });
      });
    }

    const cLabel = el('span', '', sc.counterText);
    cLabel.style.position = 'absolute';
    cLabel.style.right = '0';
    stepCounter.append(cLabel);
    M.show(cLabel, start, stop);

    // Sync dot width & color with active beat
    const dotNode = dotColors[i];
    const dKeysBg = [];
    const dKeysW = [];
    builtScenes.forEach((other, j) => {
      const js = j === 0 ? 0 : Math.max(0, toFrame(lines[j].start) - 4);
      const je = lines[j + 1] ? toFrame(lines[j + 1].start) - 4 : totalEnd;
      const bg = j === i ? other.accent : j > i ? '#4D6862' : '#33464C';
      const w = j === i ? 28 : 12;
      dKeysBg.push([js, bg]);
      dKeysW.push([js, w]);
      if (je - 1 > js) {
        dKeysBg.push([je - 1, bg]);
        dKeysW.push([je - 1, w]);
      }
    });
    M.kf(dotNode, 'backgroundColor', dKeysBg);
    M.kf(dotNode, 'width', dKeysW);

    const spoken = words.filter(w => w.start >= lines[i].start - 0.005 && w.start <= lines[i].end + 0.02);
    addCaptions(M, captionWrap, spoken, stop);
  });

  // Step-hold accent tint across persistent dock & progress fill
  M.kf(fill, 'backgroundColor', stepColorKeys);
  M.kf(sqInner, 'borderColor', stepColorKeys);
  M.kf(voicePill, 'borderColor', stepColorKeys);
  for (const bar of voicePill.querySelectorAll('i')) {
    M.kf(bar, 'backgroundColor', stepColorKeys);
  }

  animatePresenter(M, presSlot, lines, words);
  M.seek(0);
}

window.__ready = init();
