const { duration, timerStart, lines, words } = window.LESSON_TIMING;
const fps = 30;
const frame = seconds => Math.round(seconds * fps);
const starts = [...lines.map(line => frame(line.start)), frame(duration)];
const countdown = frame(timerStart);

document.querySelectorAll('[data-math]').forEach(element => katex.render(element.dataset.math, element));
window.__ready = document.fonts.ready;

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

function drawPath(selector, start, end, dur = 18) {
  M.show(selector, start, end);
  document.querySelectorAll(selector + ' [pathLength]').forEach(el => {
    M.kf(el, 'strokeDashoffset', [[start, 100], [start + dur, 0, 'softLand']]);
  });
}

// 12-second thinking countdown during Beat 0
M.show('#timer', countdown, starts[1]);
M.kf('#timer-fill', 'scaleX', [[countdown, 1], [starts[1], 0, 'cruise']]);
const seconds = document.querySelector('#seconds');
for (let i = 0; i < 12; i++) {
  const digit = document.createElement('span');
  digit.textContent = String(12 - i);
  seconds.append(digit);
  M.show(digit, countdown + i * fps, countdown + (i + 1) * fps);
}

// Synced chalk highlights (only AFTER timer ends!)
drawPath('#hl-d1', cue(2, 'jarak'), starts[7]);
drawPath('#hl-d2', cue(3, 'jarak'), starts[7]);

// Synced step reveals
M.show('#step1-gen', cue(1, 'jadi'), starts[2]);
M.show('#step2-d1', cue(2, 'yaitu'), starts[3]);
M.show('#step3-d2', cue(3, 'hasilnya'), starts[4]);
M.show('#step4-cross', cue(4, 'akarnya'), starts[5]);
M.show('#step5-fac', cue(5, 'sempurna'), starts[6]);
M.show('#answer-letter', cue(6, 'jawabannya'), starts[7]);

M.kf('#progress-fill', 'scaleX', [[0, 0], [starts[7] - 1, 1, 'cruise']]);

// Presenter equalizer bars synced to speech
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
    if (cur.length === 1 && groups.length && groups.at(-1).length < 5 &&
        groups.at(-1).map(x => x.word).join(' ').length + 1 + cur[0].word.length <= 28) {
      groups.at(-1).push(cur[0]);
    } else {
      groups.push(cur);
    }
  }
  return groups;
}

const emphasis = /^(jarak|setengah|mutlak|akar|akarnya|silang|kuadrat|sempurna|jawabannya|kilat|siku-siku)[.,!?]?$/i;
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
        M.kf(span, 'color', [[0, '#f5f3ff'], [Math.max(0, frame(word.start) - 1), '#f5f3ff'], [frame(word.start), '#fde047']]);
      }
    });
    const limit = i === 0 ? countdown : starts[i + 1];
    const nextGroup = groups[gIdx + 1];
    const end = nextGroup ? frame(nextGroup[0].start) : Math.min(limit, frame(group.at(-1).end + 0.28));
    M.show(caption, frame(group[0].start), end);
  });
});
