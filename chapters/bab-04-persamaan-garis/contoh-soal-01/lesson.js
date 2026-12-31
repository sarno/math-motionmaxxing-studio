const { duration, timerStart, lines, words } = window.LESSON_TIMING;
const fps = 30;
const frame = seconds => Math.round(seconds * fps);
const starts = [...lines.map(line => frame(line.start)), frame(duration)];
const countdown = frame(timerStart);

document.querySelectorAll('[data-math]').forEach(element => katex.render(element.dataset.math, element));

const M = Motion.film({ fps, duration, width: 1080, height: 1920 });
document.querySelectorAll('h2').forEach((heading, i) => M.show(heading, starts[i], starts[i + 1]));
document.querySelectorAll('.details > *').forEach((step, i) => M.show(step, starts[i], starts[i + 1]));

function cue(lineIndex, token) {
  const line = lines[lineIndex];
  const match = words.find(word => word.start >= line.start && word.start < line.end &&
    word.word.toLowerCase().replace(/[.,!?]$/, '') === token);
  if (!match) throw new Error('Missing narration cue: ' + token);
  return frame(match.start);
}

function draw(group, start, end) {
  const path = document.querySelector(group + ' .chalk');
  M.show(group, start, end);
  M.kf(path, 'strokeDashoffset', [[start, 100], [start + 16, 0, 'softLand']]);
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

M.show('#reference', cue(2, 'mulai'));
draw('#quarter', cue(3, 'sembilan'), cue(3, 'seratus'));
draw('#inclination', cue(3, 'seratus'), starts[7]);
M.show('#total-angle', cue(3, 'seratus'), starts[4]);
M.show('#reference-angle', cue(4, 'sudut'), starts[5]);
M.show('#answer-letter', cue(6, 'jawabannya'), starts[7]);
draw('#descending', cue(7, 'turun'), starts[8]);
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

// Word counts per spoken phrase in audio/vo.txt.
const lengths = [[4, 5, 2], [5, 4], [2, 6, 3, 3], [4, 3, 3, 5], [5, 5], [3, 2, 5], [6, 2], [4, 5, 2]];
const emphasis = /^(gradien(?:nya)?|tangen|negatif|sudut(?:nya)?|positif|jawabannya)[.,!?]?$/i;
const captionArea = document.querySelector('#captions');
lines.forEach((line, i) => {
  const tokens = words.filter(word => word.start >= line.start && word.start < line.end);
  if (tokens.length !== lengths[i].reduce((total, count) => total + count, 0)) {
    throw new Error('Caption phrase lengths do not match narration line ' + (i + 1));
  }
  let offset = 0;
  lengths[i].forEach(count => {
    const group = tokens.slice(offset, offset + count);
    offset += count;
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
    const end = tokens[offset] ? frame(tokens[offset].start) : Math.min(limit, frame(group.at(-1).end + 0.28));
    M.show(caption, frame(group[0].start), end);
  });
});
