'use strict';
window.__ready = (async () => {
  const { frames, lines, words, captions } = window.INTRO_TIMING;
  const fps = 30;
  const F = seconds => Math.round(seconds * fps);
  const duration = frames / fps;

  await document.fonts.ready;
  await Promise.all(Array.from(document.images, img => img.complete ? Promise.resolve() : img.decode().catch(() => {})));

  const M = Motion.film({ fps, duration, width: 1920, height: 1080 });
  window.INTRO_M = M;

  function reveal(target, frame, distance) {
    M.show(target, frame);
    M.kf(target, 'opacity', [[frame, 0], [frame + 12, 1, 'softLand']]);
    M.kf(target, 'y', [[frame, distance], [frame + 14, 0, 'softLand']]);
  }

  reveal('.eyebrow', 0, 14);
  reveal('.presenter', 2, 32);
  reveal('#title', 5, 22);
  reveal('.summary', 12, 18);
  const topicStart = F(lines[1].start);
  document.querySelectorAll('.topic').forEach((card, i) => reveal(card, topicStart + i * 16, 16));
  reveal('.hint', F(lines[2].start + 1.6), 14);

  // Speaking indicator synced with WordBoundary
  document.querySelectorAll('#voice i').forEach((bar, index) => {
    const levels = new Map([[0, 0.24]]);
    words.forEach((word, i) => {
      const start = F(word.start);
      const end = F(word.end);
      if (end - start < 3) return;
      levels.set(start, 0.24);
      levels.set(Math.floor((start + end) / 2), 0.48 + ((i + 3 * index) % 6) * 0.085);
      levels.set(end, 0.24);
    });
    levels.set(F(duration), 0.24);
    M.kf(bar, 'scaleY', [...levels].sort(([a], [b]) => a - b));
  });

  // Word-synced captions
  captions.forEach(c => {
    M.show(`#cap-${c.id}`, F(c.start), F(c.end));
    c.words.forEach((w, j) => {
      const a = F(w.start);
      const z = Math.max(a + 1, F(w.end));
      M.kf(`#w-${c.id}-${j}`, 'color', [
        [0, '#f8fafc'],
        [Math.max(0, a - 1), '#f8fafc'],
        [a, '#facc15'],
        [z, '#facc15'],
        [z + 1, '#f8fafc'],
      ]);
    });
  });

  M.kf('#progress-fill', 'scaleX', [[0, 0], [F(duration), 1, 'cruise']]);

  window.addEventListener('hf-seek', e => M.seek(e.detail.time));
  M.seek(0);
  window.__timelines = window.__timelines || {};
  window.__timelines.main = M.tl;
})();
