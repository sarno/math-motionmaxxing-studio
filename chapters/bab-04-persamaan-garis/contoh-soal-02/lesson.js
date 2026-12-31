const { duration, timerStart, lines, words } = window.LESSON_TIMING;
const fps = 30;
const frame = seconds => Math.round(seconds * fps);
const starts = [...lines.map(line => frame(line.start)), frame(duration)];
const countdown = frame(timerStart);

document.querySelectorAll('[data-math]').forEach(element => katex.render(element.dataset.math, element));

// Align matrix chalk overlays strictly after KaTeX webfonts are ready
function alignMatrixOverlays() {
  const board = document.querySelector('.board');
  const mtable = document.querySelector('#mat-eq .katex-html .mtable');
  if (!board || !mtable) return;
  const bb = board.getBoundingClientRect();
  const leaves = [...mtable.querySelectorAll('span')]
    .filter(el => el.children.length === 0 && el.textContent.replace(/\u200b/g, '').trim() !== '')
    .map(el => el.getBoundingClientRect())
    .filter(r => r.width > 0 && r.height > 0);
  if (leaves.length < 4) return;
  const minTop = Math.min(...leaves.map(r => r.top));
  const maxBot = Math.max(...leaves.map(r => r.bottom));
  const midY = (minTop + maxBot) / 2;
  const rowRects = (arr) => {
    const l = Math.min(...arr.map(r => r.left)) - bb.left - 16;
    const t = Math.min(...arr.map(r => r.top)) - bb.top - 7;
    const r = Math.max(...arr.map(r => r.right)) - bb.left + 16;
    const b = Math.max(...arr.map(r => r.bottom)) - bb.top + 7;
    return { x: l, y: t, width: r - l, height: b - t };
  };
  const topLeaves = leaves.filter(r => (r.top + r.bottom) / 2 < midY).sort((a, b) => a.left - b.left);
  const botLeaves = leaves.filter(r => (r.top + r.bottom) / 2 >= midY).sort((a, b) => a.left - b.left);
  const b1 = rowRects(topLeaves);
  const b2 = rowRects(botLeaves);
  const r1 = document.querySelector('#hl-row1 rect');
  const t1 = document.querySelector('#hl-row1 text');
  const r2 = document.querySelector('#hl-row2 rect');
  const t2 = document.querySelector('#hl-row2 text');
  const linesD = document.querySelectorAll('#hl-diag line');
  if (r1) Object.entries(b1).forEach(([k, v]) => r1.setAttribute(k, v));
  if (t1) { t1.setAttribute('x', b1.x + b1.width / 2); t1.setAttribute('y', b1.y - 16); }
  if (r2) Object.entries(b2).forEach(([k, v]) => r2.setAttribute(k, v));
  if (t2) { t2.setAttribute('x', b2.x + b2.width / 2); t2.setAttribute('y', b2.y + b2.height + 38); }
  if (linesD.length === 2 && topLeaves.length >= 2 && botLeaves.length >= 2) {
    const c = (r) => ({ x: (r.left + r.right) / 2 - bb.left, y: (r.top + r.bottom) / 2 - bb.top });
    const a = c(topLeaves[0]), two = c(topLeaves.at(-1));
    const one = c(botLeaves[0]), b = c(botLeaves.at(-1));
    linesD[0].setAttribute('x1', a.x - 10); linesD[0].setAttribute('y1', a.y - 10);
    linesD[0].setAttribute('x2', b.x + 10); linesD[0].setAttribute('y2', b.y + 10);
    linesD[1].setAttribute('x1', two.x + 10); linesD[1].setAttribute('y1', two.y - 10);
    linesD[1].setAttribute('x2', one.x - 10); linesD[1].setAttribute('y2', one.y + 10);
  }
}
window.__ready = document.fonts.ready.then(() => { alignMatrixOverlays(); });

const M = Motion.film({ fps, duration, width: 1080, height: 1920 });
document.querySelectorAll('h2').forEach((heading, i) => M.show(heading, starts[i], starts[i + 1]));
document.querySelectorAll('.details > *').forEach((step, i) => M.show(step, starts[i], starts[i + 1]));

function cue(lineIndex, token) {
  const line = lines[lineIndex];
  const target = token.toLowerCase();
  const match = words.find(word => word.start >= line.start && word.start < line.end &&
    word.word.toLowerCase().replace(/[.,!?]$/, '') === target);
  if (!match) return starts[lineIndex];
  return frame(match.start);
}

function drawPath(selector, start, end, dur = 16) {
  M.show(selector, start, end);
  document.querySelectorAll(selector + ' [pathLength]').forEach(el => {
    M.kf(el, 'strokeDashoffset', [[start, 100], [start + dur, 0, 'softLand']]);
  });
}

M.show('#timer', countdown, starts[1]);
M.kf('#timer-fill', 'scaleX', [[countdown, 1], [starts[1], 0, 'cruise']]);
const seconds = document.querySelector('#seconds');
for (let i = 0; i < 12; i++) {
  const digit = document.createElement('span');
  digit.textContent = String(12 - i);
  seconds.append(digit);
  M.show(digit, countdown + i * fps, countdown + (i + 1) * fps);
}

drawPath('#hl-row1', cue(1, 'baris'), starts[3]);
drawPath('#hl-row2', cue(3, 'baris'), starts[5]);
drawPath('#hl-diag', cue(5, 'silang'), starts[8]);
M.show('#m2-eq', cue(3, 'gradiennya'), starts[4]);
M.show('#eq-parallel', cue(4, 'tulis'), starts[5]);
M.show('#cross-ab', cue(5, 'silang'), starts[6]);
M.show('#answer-letter', cue(6, 'jawabannya'), starts[7]);
M.kf('#progress-fill', 'scaleX', [[0, 0], [starts[8] - 1, 1, 'cruise']]);

document.querySelectorAll('.voice i').forEach((bar, index) => {
  const levels = new Map([[0, 0.22]]);
  words.forEach((word, i) => {
    const from = frame(word.start);
    const until = frame(word.end);
    if (until - from < 3) return;
    levels.set(from, 0.24);
    levels.set(Math.round((from + until) / 2), 0.45 + ((i + index * 3) % 6) * 0.09);
    levels.set(until, 0.22);
  });
  M.kf(bar, 'scaleY', [...levels].sort(([a], [b]) => a - b));
});

function groupPhrases(tokens) {
  const groups = [];
  let cur = [];
  let chars = 0;
  tokens.forEach((w, idx) => {
    const nextChars = chars + (cur.length ? 1 : 0) + w.word.length;
    if (cur.length && (cur.length >= 4 || nextChars > 24)) {
      groups.push(cur);
      cur = [];
      chars = 0;
    }
    cur.push(w);
    chars += (cur.length > 1 ? 1 : 0) + w.word.length;
    if (/[.,!?]$/.test(w.word) && idx < tokens.length - 1) {
      groups.push(cur);
      cur = [];
      chars = 0;
    }
  });
  if (cur.length) {
    if (cur.length === 1 && groups.length && groups.at(-1).length < 5) {
      const prev = groups.at(-1);
      if (prev.map(x => x.word).join(' ').length + 1 + cur[0].word.length <= 28) {
        prev.push(cur[0]);
      } else {
        groups.push(cur);
      }
    } else {
      groups.push(cur);
    }
  }
  return groups;
}

const emphasis = /^(matriks|sejajar|gradien(?:nya)?|minus|silang|jawabannya|dua|diagonalnya)[.,!?]?$/i;
const captionArea = document.querySelector('#captions');
lines.forEach((line, i) => {
  const tokens = words.filter(word => word.start >= line.start && word.start < line.end + 0.001);
  const groups = groupPhrases(tokens);
  groups.forEach((group, gIdx) => {
    const caption = document.createElement('div');
    caption.className = 'caption';
    const box = document.createElement('div');
    caption.append(box);
    captionArea.append(caption);
    group.forEach((word, j) => {
      if (j > 0) box.append(' ');
      const span = document.createElement('span');
      span.textContent = word.word;
      box.append(span);
      if (emphasis.test(word.word)) {
        M.kf(span, 'color', [[0, '#f5f6fc'], [frame(word.start) - 1, '#f5f6fc'], [frame(word.start), '#ffdc92']]);
      }
    });
    const limit = i === 0 ? countdown : starts[i + 1];
    const nextGroup = groups[gIdx + 1];
    const end = nextGroup ? frame(nextGroup[0].start) : Math.min(limit, frame(group.at(-1).end + 0.28));
    M.show(caption, frame(group[0].start), end);
  });
});
