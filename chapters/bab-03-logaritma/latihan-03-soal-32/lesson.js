'use strict';

const { duration, lines, words, quizStart, quizEnd } = window.quizTiming;
const frame = seconds => Math.ceil(seconds * 30 - 1e-6);
const M = Motion.film({ width: 1080, height: 1920, fps: 30, duration });

for (const element of document.querySelectorAll('[data-tex]')) {
  katex.render(element.dataset.tex, element, {
    throwOnError: true,
    trust: context => context.command === '\\htmlClass',
  });
}

const phases = ['.quiz', '#log', '#basis', '#substitute', '#answer', '#issue', '#tip'];
const wordsByLine = lines.map(({ start }, i) =>
  words.filter(word => word.start >= start && word.start < (lines[i + 1]?.start ?? duration))
);
function cueFrame(line, cue) {
  const match = wordsByLine[line].find(({ word }) => word.toLowerCase().replace(/[^a-z]/g, '') === cue);
  if (!match) throw new Error('Cue tidak ditemukan: ' + cue);
  return frame(match.start);
}

for (const [i, phase] of phases.entries()) {
  const start = frame(lines[i].start);
  const end = frame(lines[i + 1]?.start ?? duration);
  M.show(phase, start, end);

  if (i > 0) {
    M.kf(phase, 'y', [[start, 12], [start + 9, 0, 'softLand']]);
  }

  for (const element of document.querySelectorAll(phase + ' [data-cue]')) {
    const onset = cueFrame(i, element.dataset.cue);
    M.show(element, onset);
    M.kf(element, 'y', [[onset, 18], [onset + 9, 0, 'softLand']]);

    const stroke = element.querySelector('path');
    if (stroke) {
      const length = stroke.getTotalLength() + 1;
      stroke.style.strokeDasharray = String(length);
      M.kf(stroke, 'strokeDashoffset', [[onset, length], [onset + 19, 0, 'softLand']]);
    }
  }
}

M.show('.timer', frame(quizStart), frame(quizEnd));
M.kf('.track i', 'scaleX', [[frame(quizStart), 1], [frame(quizEnd), 0]]);
const countdown = document.querySelector('#seconds');
countdown.textContent = '';
for (let second = 0; second < 20; second++) {
  const numeral = document.createElement('span');
  numeral.style.display = 'inline-block';
  numeral.style.position = 'absolute';
  numeral.style.right = '0';
  numeral.textContent = String(20 - second).padStart(2, '0');
  countdown.append(numeral);
  M.show(numeral, frame(quizStart + second), frame(quizStart + second + 1));
}

const caption = document.querySelector('.caption');
for (const [index, lineWords] of wordsByLine.entries()) {
  let chunk = [];
  for (const word of lineWords) {
    chunk.push(word);
    const text = chunk.map(item => item.word).join(' ');
    const isLast = word === lineWords.at(-1);
    if (text.length < 29 && !/[.!?,]$/.test(word.word) && !isLast) continue;

    const paragraph = document.createElement('p');
    for (const [j, item] of chunk.entries()) {
      if (j > 0) paragraph.append(' ');
      const span = document.createElement('span');
      span.textContent = item.word.replace(/^eks\b/i, "x").replace(/^ye\b/i, "y").replace(/^aa\b/i, "a").replace(/^be\b/i, "b").replace(/^ce\b/i, "c").replace(/^te\b/i, "t").replace(/^ye\b/i, "y").replace(/^te\b/i, "t");
      paragraph.append(span);
      const on = frame(item.start);
      const off = Math.max(on + 1, frame(item.end));
      M.kf(span, 'color', [
        [Math.max(0, on - 1), '#f6faf9'],
        [on, '#f8ce7a'],
        [off - 1, '#f8ce7a'],
        [off, '#f6faf9'],
      ]);
    }
    caption.append(paragraph);
    const nextWord = lineWords[lineWords.indexOf(word) + 1];
    const beatEnd = index === 0 ? quizStart : (lines[index + 1]?.start ?? duration);
    const until = nextWord?.start ?? Math.min(word.end + .22, beatEnd);
    M.show(paragraph, frame(chunk[0].start), frame(until));
    chunk = [];
  }
}

const bars = document.querySelectorAll('.voice i');
for (const [index, lineWords] of wordsByLine.entries()) {
  const start = frame(lineWords[0].start);
  const end = frame(lineWords.at(-1).end);
  M.show('.voice', start, end);
  M.kf('.portrait img', 'y', [[start, 0], [start + 12, -7, 'softLand'], [start + 30, 0, 'softInOut']]);
  bars.forEach((bar, i) => {
    const points = [[start, .35]];
    for (let f = start + 4; f < end; f += 4) {
      points.push([f, .32 + .62 * Math.abs(Math.sin(f * .66 + i * 1.4 + index))]);
    }
    points.push([end, .32]);
    M.kf(bar, 'scaleY', points);
  });
}
