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

function buildNumberLine(nl) {
  const box = el('div', 'numberline-box');
  const head = el('div', 'numberline-head');
  head.append(el('span', '', nl.title || 'Garis Bilangan Syarat'));
  const domainLabel = el('b', '');
  renderTex(nl.domainTex, domainLabel);
  head.append(domainLabel);
  box.append(head);

  const W = 840;
  const H = 128;
  const padL = 56;
  const padR = 56;
  const axisY = 68;
  const [minV, maxV] = nl.range;
  const xOf = v => padL + ((v - minV) / (maxV - minV)) * (W - padL - padR);

  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}`, class: 'numberline-svg' });

  // Shaded allowed region(s)
  for (const reg of nl.regions || []) {
    const x1 = xOf(reg.from);
    const x2 = xOf(reg.to);
    const rect = svgEl('rect', {
      x: Math.min(x1, x2),
      y: axisY - 14,
      width: Math.max(4, Math.abs(x2 - x1)),
      height: 28,
      rx: 10,
      fill: 'rgba(31, 122, 77, 0.22)',
      stroke: 'rgba(31, 122, 77, 0.55)',
      'stroke-width': 2,
    });
    svg.append(rect);
  }

  // Base axis line + arrows
  svg.append(svgEl('line', {
    x1: padL - 22, y1: axisY, x2: W - padR + 22, y2: axisY,
    stroke: '#3C4652', 'stroke-width': 4, 'stroke-linecap': 'round',
  }));
  svg.append(svgEl('path', {
    d: `M ${W - padR + 12} ${axisY - 8} L ${W - padR + 26} ${axisY} L ${W - padR + 12} ${axisY + 8}`,
    fill: 'none', stroke: '#3C4652', 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
  }));
  svg.append(svgEl('path', {
    d: `M ${padL - 12} ${axisY - 8} L ${padL - 26} ${axisY} L ${padL - 12} ${axisY + 8}`,
    fill: 'none', stroke: '#3C4652', 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round',
  }));

  // Boundary dots (hollow or filled)
  for (const b of nl.boundaries || []) {
    const bx = xOf(b.at);
    svg.append(svgEl('circle', {
      cx: bx, cy: axisY, r: 10,
      fill: b.filled ? '#1F7A4D' : '#FFFDF8',
      stroke: b.filled ? '#1F7A4D' : '#1E242B',
      'stroke-width': 4,
    }));
    const lbl = svgEl('text', {
      x: bx, y: axisY + 42,
      'text-anchor': 'middle',
      fill: '#1E242B',
      'font-size': 24,
      'font-weight': 800,
      'font-family': 'Inter, system-ui, sans-serif',
    });
    lbl.textContent = b.label;
    svg.append(lbl);
  }

  // Candidate markers (pass / fail)
  const markerNodes = [];
  for (const m of nl.markers || []) {
    const mx = xOf(m.at);
    const isPass = m.status === 'pass';
    const color = isPass ? '#1F7A4D' : '#C8453D';
    const g = svgEl('g', { class: 'nl-marker' });
    g.append(svgEl('circle', { cx: mx, cy: axisY, r: 11, fill: color }));
    g.append(svgEl('line', {
      x1: mx, y1: axisY - 12, x2: mx, y2: 28,
      stroke: color, 'stroke-width': 3, 'stroke-dasharray': isPass ? '' : '4 4',
    }));
    const pillW = Math.max(106, (m.label || '').length * 14 + 34);
    g.append(svgEl('rect', {
      x: mx - pillW / 2, y: 0, width: pillW, height: 32, rx: 16,
      fill: color,
    }));
    const t = svgEl('text', {
      x: mx, y: 22,
      'text-anchor': 'middle',
      fill: '#FFFDF8',
      'font-size': 19,
      'font-weight': 800,
      'font-family': 'Inter, system-ui, sans-serif',
    });
    t.textContent = m.label;
    g.append(t);
    svg.append(g);
    markerNodes.push(g);
  }

  box.append(svg);
  return { box, markerNodes };
}

function buildCheckCards(checks) {
  const wrap = el('div', 'checks');
  const items = [];
  for (const ch of checks) {
    const card = el('div', `check-card ${ch.status}`);
    const left = el('div', 'check-left');
    const expr = el('div', 'check-expr');
    const texSpan = el('span');
    renderTex(ch.expr, texSpan);
    expr.append(texSpan);

    let strikePath = null;
    if (ch.status === 'fail') {
      const s = svgEl('svg', { class: 'strike-svg', viewBox: '0 0 200 24', preserveAspectRatio: 'none' });
      strikePath = svgEl('path', { d: 'M 2 16 Q 98 6 198 11' });
      s.append(strikePath);
      expr.append(s);
    }

    left.append(expr);
    if (ch.reason) left.append(el('div', 'check-reason', ch.reason));

    const pill = el('div', 'check-pill', ch.status === 'pass' ? '✓ LOLOS' : '✗ GUGUR');
    card.append(left, pill);
    wrap.append(card);
    items.push({ card, strikePath, status: ch.status });
  }
  return { wrap, items };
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

function fitTexInside(container, paddingPx = 28) {
  const katexEl = container.querySelector('.katex');
  if (!katexEl) return;
  const maxW = container.clientWidth - paddingPx;
  if (maxW <= 40) return;
  let size = parseFloat(getComputedStyle(container).fontSize);
  const actualW = katexEl.getBoundingClientRect().width;
  if (actualW > maxW) {
    const nextSize = Math.max(16, size * (maxW / actualW) * 0.96);
    container.style.fontSize = nextSize.toFixed(1) + 'px';
  }
}

function fitAllFormulas() {
  for (const row of main.querySelectorAll('.math-row')) {
    const label = row.querySelector('.row-label');
    const pad = label ? label.getBoundingClientRect().width + 72 : 52;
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
  for (const elBox of main.querySelectorAll('.mini-soal-math, .choice .opt-math, .answer-math, .rule-mini')) {
    fitTexInside(elBox, 12);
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
  } else {
    const uy = y + h + 7;
    const d = `M ${x - 2} ${uy} q ${w * 0.25} 7 ${w * 0.5} 1 t ${w * 0.52} -2`;
    path.setAttribute('d', d);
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
    while (j < spoken.length && j - i < 6 && chars + spoken[j].word.length + 1 <= 36) {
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
        [0, '#FAF7F0'],
        [Math.max(0, b - 1), '#FAF7F0'],
        [b, '#FFD166'],
        [e, '#FFD166'],
        [e + 1, '#FAF7F0'],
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
    rotKeys.push([s, 0], [s + 14, i % 2 ? -1.8 : 1.8, 'softLand'], [e, 0, 'softLand']);
    yKeys.push([s, 0], [s + 10, -5, 'softLand'], [e, 0, 'softLand']);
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
      if (mid > s && mid < e) map.set(mid, [0.95, 0.52, 0.78][(idx + n) % 3]);
      map.set(e, 0.25);
    }
    M.kf(bar, 'scaleY', [...map].sort((a, b) => a[0] - b[0]));
  }
}

function renderVerticalThumb(lesson) {
  main.append(el('div', 'backdrop'));
  const top = el('div', 'thumb-v-top');
  top.append(el('div', 'thumb-chip', lesson.thumbChip || lesson.seriesLabel));
  top.append(el('div', 'thumb-subchip', lesson.thumbSubchip || 'BAB 3 · LOGARITMA'));

  const headBlock = el('div', 'thumb-v-headblock');
  const h1 = el('h1', 'thumb-v-headline', lesson.thumbTitle || lesson.title);
  const sub = el('p', 'thumb-v-sub', lesson.thumbSubtitle || '');
  headBlock.append(h1, sub);

  const pres = el('div', 'thumb-v-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);

  const callout = el('div', 'thumb-v-callout');
  callout.append(el('div', 'pill', lesson.thumbPill || 'TRIK CEPAT'));
  callout.append(el('p', '', lesson.thumbCallout || 'Biar nggak kena jebakan!'));

  const card = el('div', 'thumb-v-card');
  const qList = Array.isArray(lesson.thumbMath) ? lesson.thumbMath : (lesson.question || []);
  for (const tex of qList) card.append(mathRow(tex, true));
  const cta = el('div', 'thumb-cta');
  cta.append(el('span', '', lesson.thumbCta || 'Simak cara simpelnya'));
  cta.append(el('span', '', '→'));
  card.append(cta);

  const footer = el('div', 'thumb-v-footer');
  footer.append(el('span', '', 'TKA SMA · UTBK-SNBT · MATEMATIKA'));

  main.append(top, headBlock, pres, callout, card, footer);
}

function renderWideThumb(lesson) {
  main.append(el('div', 'backdrop'));
  const left = el('div', 'thumb-w-left');
  const badges = el('div', 'thumb-w-badges');
  badges.append(el('div', 'thumb-chip', lesson.thumbChip || lesson.seriesLabel));
  badges.append(el('div', 'thumb-subchip', lesson.thumbSubchip || 'BAB 3 · LOGARITMA'));

  const h1 = el('h1', 'thumb-w-headline', lesson.thumbTitle || lesson.title);

  const card = el('div', 'thumb-w-card');
  const qList = Array.isArray(lesson.thumbMath) ? lesson.thumbMath : (lesson.question || []);
  for (const tex of qList.slice(0, 2)) card.append(mathRow(tex, true));
  const cta = el('div', 'thumb-cta');
  cta.append(el('span', '', lesson.thumbCta || 'Pembahasan santai & anti-jebakan'));
  cta.append(el('span', '', '→'));
  card.append(cta);

  left.append(badges, h1, card);

  const pres = el('div', 'thumb-w-presenter');
  const img = el('img');
  img.src = '../../../assets/presenter-azzam.png';
  img.alt = 'Azzam';
  pres.append(img);

  const sticker = el('div', 'thumb-w-sticker', lesson.thumbPill || 'TRIK KILAT');

  main.append(left, pres, sticker);
}

async function init() {
  const lesson = await readJson('lesson.json');
  main.style.setProperty('--accent', lesson.accent || '#147A6F');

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

  main.append(el('div', 'backdrop'), el('div', 'paper-rule'));

  // Persistent presenter portrait slot (left side of split header)
  const presSlot = el('div', 'presenter-slot');
  const arch = el('div', 'arch-frame');
  const pImg = el('img');
  pImg.src = '../../../assets/presenter-azzam.png';
  pImg.alt = 'Azzam';
  arch.append(pImg);
  const voicePill = el('div', 'voice-pill');
  voicePill.setAttribute('aria-hidden', 'true');
  voicePill.append(el('i'), el('i'), el('i'));
  presSlot.append(arch, voicePill);

  const captionsBar = el('div', 'captions-bar');
  const footer = el('div', 'footer-track');
  const rail = el('div', 'progress-rail');
  const fill = el('div', 'progress-fill');
  rail.append(fill);
  const stepCounter = el('div', 'step-counter');
  footer.append(rail, stepCounter);

  const builtScenes = [];
  const totalBeats = lesson.beats.length;

  for (const [i, beat] of lesson.beats.entries()) {
    const accent = beat.accent || lesson.accent || '#147A6F';
    const scene = el('section', 'scene');
    scene.style.setProperty('--accent', accent);

    // Topbar
    const topbar = el('header', 'topbar');
    const badge = el('div', 'series-badge');
    badge.append(el('span', 'dot'), el('b', '', lesson.seriesBadgeLeft || 'BAB 3'), document.createTextNode(lesson.seriesBadgeRight || 'PERSAMAAN LOG'));
    const stepper = el('div', totalBeats > 6 ? 'stepper many' : 'stepper');
    for (let s = 0; s < totalBeats; s++) {
      const seg = el('i');
      if (s < i) seg.classList.add('done');
      if (s === i) seg.classList.add('active');
      stepper.append(seg);
    }
    topbar.append(badge, stepper);

    // Header copy (right of presenter)
    const hCopy = el('div', 'header-copy');
    const kickerText = beat.kicker || (i === 0 ? 'MULAI' : `LANGKAH ${i}`);
    hCopy.append(el('div', 'kicker', kickerText));
    const h1 = el('h1', beat.title.length > 26 ? 'headline long' : 'headline', beat.title);
    hCopy.append(h1);
    if (beat.subtitle) hCopy.append(el('p', 'subhead', beat.subtitle));

    // Card zone
    const cardZone = el('div', 'card-zone');
    const card = el('div', beat.compact ? 'card compact' : 'card');

    const enterItems = [];
    let doodleTarget = null;
    let doodleKind = 'underline';
    let nlObj = null;
    let checkObj = null;

    // Persistent mini-soal strip on working beats in soal mode
    if (lesson.mode === 'soal' && i >= 1 && lesson.miniSoal) {
      const ms = el('div', 'mini-soal');
      ms.append(el('span', 'mini-soal-label', 'SOAL'));
      const mTex = el('div', 'mini-soal-math');
      renderTex(lesson.miniSoal, mTex);
      ms.append(mTex);
      card.append(ms);
    }

    if (beat.prompt) card.append(el('p', 'prompt', beat.prompt));

    // Question rows + options on opening beat of soal mode
    if (lesson.mode === 'soal' && i === 0 && lesson.question) {
      const qRows = el('div', 'rows');
      lesson.question.forEach((q, idx) => {
        const mr = mathRow(q, true);
        qRows.append(mr);
        if (idx === 0) doodleTarget = mr;
      });
      card.append(qRows);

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
        card.append(choices);
      }
    }

    // Rule grid (concept cards)
    if (beat.rules && beat.rules.length) {
      const rg = buildRuleGrid(beat.rules);
      card.append(rg.wrap);
      enterItems.push(...rg.items);
    }

    // Math rows
    if (beat.rows && beat.rows.length) {
      const rowsDiv = el('div', 'rows');
      beat.rows.forEach((r, idx) => {
        const mr = mathRow(r, Boolean(beat.heroQuestion && idx === 0));
        rowsDiv.append(mr);
        if (idx === 0 && !doodleTarget) doodleTarget = mr;
        else if (idx > 0) enterItems.push(mr);
      });
      card.append(rowsDiv);
    }

    // Number line
    if (beat.numberLine) {
      nlObj = buildNumberLine(beat.numberLine);
      card.append(nlObj.box);
      enterItems.push(nlObj.box);
    }

    // Candidate check cards
    if (beat.checks && beat.checks.length) {
      checkObj = buildCheckCards(beat.checks);
      card.append(checkObj.wrap);
      for (const item of checkObj.items) enterItems.push(item.card);
    }

    // Answer banner on closing beat
    if (beat.answerBanner) {
      const ab = el('div', 'answer-banner');
      ab.append(el('div', 'answer-tag', beat.answerBanner.label));
      const am = el('div', 'answer-math');
      renderTex(beat.answerBanner.tex, am);
      ab.append(am);
      card.append(ab);
      doodleTarget = am;
      doodleKind = 'circle';
      enterItems.push(ab);
    }

    // Anti-jebakan callout
    if (beat.trap) {
      const tb = buildTrap(beat.trap);
      card.append(tb);
      enterItems.push(tb);
    }

    // Trik kilat box
    if (beat.tip) {
      const tipBox = el('div', 'tip-box');
      tipBox.append(el('div', 'tip-label', beat.tip.label || 'TRIK KILAT'));
      tipBox.append(el('div', 'tip-text', beat.tip.text));
      card.append(tipBox);
      enterItems.push(tipBox);
    }

    if (beat.note) card.append(el('p', 'note', beat.note));

    cardZone.append(card);
    scene.append(topbar, hCopy, cardZone);
    main.append(scene);

    builtScenes.push({
      scene, hCopy, h1, card, enterItems, doodleTarget, doodleKind, nlObj, checkObj, accent,
      counterText: `${i + 1} / ${totalBeats}`,
    });
  }

  main.append(presSlot, captionsBar, footer);

  // Wait for fonts, then fit all KaTeX formulas
  await document.fonts.ready;
  fitAllFormulas();

  // Check card bounds & measure doodle rects BEFORE M.show/M.enter hides anything
  const totalEnd = toFrame(lines.at(-1).end + 1.15);
  const M = Motion.film({ fps, width, height, duration: totalEnd / fps });

  // Prepare SVG measurements for doodles & strike-throughs before hiding
  const pendingDoodles = [];
  const pendingStrikes = [];
  builtScenes.forEach((sc, i) => {
    const rect = sc.card.getBoundingClientRect();
    if (rect.bottom > 1426) {
      console.error(`OVERFLOW_CARD beat=${i + 1} bottom=${rect.bottom.toFixed(1)}px (> 1426px)`);
    }
    if (sc.doodleTarget) {
      pendingDoodles.push({ sc, i });
    }
    if (sc.checkObj) {
      for (const item of sc.checkObj.items) {
        if (item.strikePath) {
          const len = item.strikePath.getTotalLength();
          item.strikePath.style.strokeDasharray = String(len);
          pendingStrikes.push({ path: item.strikePath, len, sceneIdx: i });
        }
      }
    }
  });

  // Wire doodles before M.show hides scenes
  for (const { sc, i } of pendingDoodles) {
    const start = i === 0 ? 0 : Math.max(0, toFrame(lines[i].start) - 4);
    attachDoodle(M, sc.card, sc.doodleTarget, start, sc.doodleKind);
  }

  // Wire strike-through animations
  for (const st of pendingStrikes) {
    const line = lines[st.sceneIdx];
    const start = Math.max(0, toFrame(line.start) - 4);
    const drawAt = start + Math.round((toFrame(line.end) - start) * 0.62);
    M.kf(st.path, 'strokeDashoffset', [[0, st.len], [drawAt, st.len], [drawAt + 14, 0]]);
  }

  // Update presenter accent dynamically via per-scene timeline keyframes or fixed
  const fillKeys = [[0, 0], [totalEnd - 1, 1]];
  M.kf(fill, 'scaleX', fillKeys);

  // Build scene timelines & captions
  builtScenes.forEach((sc, i) => {
    const line = lines[i];
    const start = i === 0 ? 0 : Math.max(0, toFrame(line.start) - 4);
    const stop = lines[i + 1] ? toFrame(lines[i + 1].start) - 4 : totalEnd;

    M.show(sc.scene, start, stop);
    M.enter(sc.hCopy, { at: start, frames: 10, from: { y: 18, opacity: 0 } });
    M.enter(sc.card, { at: start, frames: 12, from: { y: 24, opacity: 0 } });

    const usable = Math.max(30, toFrame(line.end) - start - 18);
    if (lesson.mode === 'soal' && i === 0) {
      sc.enterItems.forEach((item, idx) => {
        M.enter(item, { at: start + 14 + idx * 5, frames: 10, from: { y: 10, opacity: 0 } });
      });
    } else {
      const count = sc.enterItems.length;
      sc.enterItems.forEach((item, idx) => {
        const at = start + Math.round((usable * (idx + 0.6)) / Math.max(1, count + 0.4));
        M.enter(item, { at, frames: 10, from: { y: 14, opacity: 0 } });
      });
    }

    // Step counter update
    const cLabel = el('span', '', sc.counterText);
    cLabel.style.position = 'absolute';
    cLabel.style.right = '0';
    footer.append(cLabel);
    M.show(cLabel, start, stop);

    const spoken = words.filter(w => w.start >= line.start - 0.005 && w.start <= line.end + 0.02);
    addCaptions(M, captionsBar, spoken, stop);
  });

  // Hide static empty stepCounter (we use per-scene absolute labels)
  stepCounter.style.width = '78px';
  stepCounter.style.height = '28px';

  // Animate presenter slot & voice bars
  animatePresenter(M, presSlot, lines, words);

  // Also subtly tint the voice-pill bars & arch border per scene accent
  if (builtScenes.length > 0) {
    const firstAccent = builtScenes[0].accent;
    main.style.setProperty('--accent', firstAccent);
    const barNodes = [...presSlot.querySelectorAll('.voice-pill i')];
    const stepColorKeys = [];
    builtScenes.forEach((sc, i) => {
      const s = i === 0 ? 0 : Math.max(0, toFrame(lines[i].start) - 4);
      const stop = lines[i + 1] ? toFrame(lines[i + 1].start) - 4 : totalEnd;
      stepColorKeys.push([s, sc.accent]);
      if (stop - 1 > s) stepColorKeys.push([stop - 1, sc.accent]);
    });
    for (const bar of barNodes) {
      M.kf(bar, 'backgroundColor', stepColorKeys);
    }
    M.kf(fill, 'backgroundColor', stepColorKeys);
  }

  M.seek(0);
}

window.__ready = init();
