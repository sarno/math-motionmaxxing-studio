const { duration, lines, words } = window.LESSON_TIMING;
const fps = 30;
const frame = time => Math.round(time * fps);
const start = lines.map(line => frame(line.start));
start.push(frame(duration));

function cue(lineIndex, token) {
  const { start, end } = lines[lineIndex];
  const word = words.find(word =>
    word.start >= start && word.start < end && word.word.toLowerCase().replace(/[.,!?]$/, '') === token
  );
  if (!word) throw new Error('Missing narration cue: ' + token);
  return word.start;
}

document.querySelectorAll('[data-math]').forEach(element => {
  katex.render(element.dataset.math, element, { trust: context => context.command === '\\htmlClass' });
});

const M = Motion.film({ fps, duration, width: 1080, height: 1920 });
document.querySelectorAll('h2').forEach((heading, i) => M.show(heading, start[i], start[i + 1]));
document.querySelectorAll('.detail').forEach((detail, i) => M.show(detail, start[i], start[i + 1]));
M.show('#graph', 0, start[4]);
M.show('#graph', start[6]);
M.show('#parallel', 0, start[1]);
M.show('#parallel', start[6], start[7]);
M.show('#m2-parallel', start[6], start[7]);
M.show('#perpendicular', start[7], start[8]);
M.show('#points', start[1], start[3]);
M.show('#m1', start[6]);
M.show('#horizontal', start[8]);
M.show('#slope-value', frame(cue(2, 'dua')), start[3]);
M.show('#general-value', frame(cue(5, 'gradiennya')), start[6]);
M.show('#product-example', frame(cue(7, 'kali')), start[8]);

function draw(group, at, until) {
  const path = document.querySelector(group + ' .chalk');
  M.show(group, frame(at), until);
  M.kf(path, 'strokeDashoffset', [[frame(at), 100], [frame(at + 0.4), 0]], { ease: 'softLand' });
}

draw('#rise', cue(1, 'naik'), start[3]);
draw('#run', cue(1, 'geser'), start[3]);
draw('#tilt', cue(3, 'sudut'), start[4]);
draw('#angle', lines[8].start, start[11]);
M.kf('#progress-fill', 'scaleX', [[0, 0], [start[11] - 1, 1]], { ease: 'cruise' });

document.querySelectorAll('.voice i').forEach((bar, index) => {
  const levels = new Map([[0, 0.23]]);
  words.forEach((word, i) => {
    const first = frame(word.start);
    const last = frame(word.end);
    if (last - first < 3) return;
    levels.set(first, 0.25);
    levels.set(Math.floor((first + last) / 2), 0.45 + ((i + index * 3) % 6) * 0.095);
    levels.set(last, 0.23);
  });
  M.kf(bar, 'scaleY', [...levels].sort(([a], [b]) => a - b));
});

const captions = document.querySelector('#captions');
const highlightWords = /^(gradien(?:nya)?|sejajar|tegak|lurus|tangen|koefisien|minus|sudut(?:nya)?|mutlaknya)[.,!?]?$/i;
// Word counts per spoken phrase, keyed to the lines in audio/vo.txt.
const phraseLengths = [
  [3, 4, 2], [5, 2, 5], [4, 3, 3, 2], [3, 4, 3], [5, 4, 3], [3, 5, 4],
  [3, 3, 2, 4], [3, 2, 3, 5], [3, 3, 5, 3], [5, 3, 2], [4, 3, 5],
];
lines.forEach((line, lineIndex) => {
  const tokens = words.filter(word => word.start >= line.start && word.start < line.end);
  let offset = 0;
  const groups = phraseLengths[lineIndex].map(length => {
    const group = tokens.slice(offset, offset + length);
    offset += length;
    return group;
  });
  if (offset !== tokens.length) throw new Error('Caption phrase lengths do not match line ' + (lineIndex + 1));

  groups.forEach((group, groupIndex) => {
    const caption = document.createElement('div');
    caption.className = 'caption';
    const bubble = document.createElement('div');
    caption.append(bubble);
    captions.append(caption);

    group.forEach((word, index) => {
      if (index) bubble.append(' ');
      const token = document.createElement('span');
      token.textContent = word.word;
      bubble.append(token);
      if (highlightWords.test(word.word)) {
        M.kf(token, 'color', [[0, '#f4f7fb'], [Math.max(0, frame(word.start) - 1), '#f4f7fb'], [frame(word.start), '#ffd279']], { ease: 'cruise' });
      }
    });

    const nextGroup = groups[groupIndex + 1];
    const lastWord = group.at(-1);
    const until = nextGroup ? nextGroup[0].start : Math.min(lastWord.end + 0.28, start[lineIndex + 1] / fps);
    M.show(caption, frame(group[0].start), frame(until));
  });
});
