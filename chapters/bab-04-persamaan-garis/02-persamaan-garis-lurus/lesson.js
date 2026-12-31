const { duration, timerStart, lines, words } = window.LESSON_TIMING;
const fps = 30;
const frame = seconds => Math.round(seconds * fps);
const starts = [...lines.map(line => frame(line.start)), frame(duration)];
const countdown = frame(timerStart);

document.querySelectorAll('[data-math]').forEach(element => katex.render(element.dataset.math, element));
window.__ready = document.fonts.ready;

const M = Motion.film({ fps, duration, width: 1080, height: 1920 });
document.querySelectorAll('.f-beat').forEach((el, i) => M.show(el, starts[i], starts[i + 1]));
document.querySelectorAll('.v-beat').forEach((el, i) => M.show(el, starts[i], starts[i + 1]));

// Highlight 6-formula progress chips synced to beats
M.show('#chip-1', starts[1], starts[2]);
M.show('#chip-2', starts[2], starts[3]);
M.show('#chip-3', starts[3], starts[4]);
M.show('#chip-4', starts[4], starts[6]);
M.show('#chip-5', starts[6], starts[7]);
M.show('#chip-6', starts[7], starts[10]);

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

// Synced chalk & reveal cues
drawPath('#b1-step', cue(1, 'rumusnya'), starts[2]);
drawPath('#b2-step', cue(2, 'pakai'), starts[3]);
drawPath('#b3-step', cue(3, 'selisih'), starts[4]);
M.show('#b4-eq', cue(4, 'rumusnya'), starts[5]);
M.show('#b6-res', cue(6, 'ruas'), starts[7]);
M.show('#b9-ans', cue(9, 'hasilnya'), starts[10]);

// 3-second mini-challenge timer inside Beat 8
M.show('#mini-timer', countdown, starts[9]);
M.kf('#mini-fill', 'scaleX', [[countdown, 1], [starts[9], 0, 'cruise']]);
const miniSec = document.querySelector('#mini-sec');
for (let i = 0; i < 3; i++) {
  const d = document.createElement('span');
  d.textContent = String(3 - i);
  miniSec.append(d);
  M.show(d, countdown + i * fps, countdown + (i + 1) * fps);
}

M.kf('#progress-fill', 'scaleX', [[0, 0], [starts[11] - 1, 1, 'cruise']]);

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

// Auto phrase grouping for captions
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

const emphasis = /^(enam|rumus(?:nya)?|gradien|selisih|sejajar|tegak|lurus|tukar|kebalik|koefisien|hasilnya|simpan)[.,!?]?$/i;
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
        M.kf(span, 'color', [[0, '#f6f4f0'], [Math.max(0, frame(word.start) - 1), '#f6f4f0'], [frame(word.start), '#ffb86c']]);
      }
    });
    const limit = i === 8 ? countdown : starts[i + 1];
    const nextGroup = groups[gIdx + 1];
    const end = nextGroup ? frame(nextGroup[0].start) : Math.min(limit, frame(group.at(-1).end + 0.28));
    M.show(caption, frame(group[0].start), end);
  });
});
