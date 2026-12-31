const { frames, lines, words } = window.INTRO_TIMING;
const fps = 30;
const time = seconds => Math.round(seconds * fps);
const duration = frames / fps;
document.querySelector('#main').dataset.duration = duration;
const M = Motion.film({ fps, duration, width: 1920, height: 1080 });

function reveal(target, frame, distance) {
  M.show(target, frame);
  M.kf(target, 'opacity', [[frame, 0], [frame + 14, 1]]);
  M.kf(target, 'y', [[frame, distance], [frame + 14, 0, 'softLand']]);
}

reveal('.eyebrow', 0, 16);
reveal('.presenter', 2, 36);
reveal('#title', 5, 24);
reveal('.summary', 13, 20);
const topicStart = time(lines[1].start);
document.querySelectorAll('.topic').forEach((card, i) => reveal(card, topicStart + i * 16, 18));
reveal('.hint', time(lines[2].start + 1.8), 16);

document.querySelectorAll('#voice i').forEach((bar, index) => {
  const levels = new Map([[0, 0.24]]);
  words.forEach((word, i) => {
    const start = time(word.start);
    const end = time(word.end);
    if (end - start < 3) return;
    levels.set(start, 0.24);
    levels.set(Math.floor((start + end) / 2), 0.48 + ((i + 3 * index) % 6) * 0.085);
    levels.set(end, 0.24);
  });
  M.kf(bar, 'scaleY', [...levels].sort(([a], [b]) => a - b));
});

const captions = document.querySelector('#captions');
const captionWordLimit = Number(document.querySelector('#main').dataset.captionWordLimit || 7);
lines.forEach(line => {
  const tokens = words.filter(word => word.start >= line.start && word.start < line.end + 0.001);
  let group = [];
  tokens.forEach((word, i) => {
    group.push(word);
    if (group.length < captionWordLimit && !/[!?.,]$/.test(word.word) && i < tokens.length - 1) return;
    const caption = document.createElement('div');
    caption.className = 'caption';
    caption.textContent = group.map(token => token.word).join(' ');
    captions.append(caption);
    const from = time(group[0].start);
    const to = time(Math.min(word.end + 0.42, tokens[i + 1]?.start ?? duration));
    M.show(caption, from, to);
    group = [];
  });
});
