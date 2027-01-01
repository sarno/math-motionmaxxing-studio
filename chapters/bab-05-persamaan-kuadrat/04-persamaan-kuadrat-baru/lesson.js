/* Offline math + deterministic Motion authoring, rendered by HyperFrames. */
'use strict';
window.__ready = (async () => {
  document.querySelectorAll('[data-tex]').forEach(el => {
    katex.render(el.dataset.tex, el, { throwOnError: true, strict: 'error', displayMode: false });
    // KaTeX deliberately overlays glyphs for \ne and stacked mathematical marks.
    el.querySelector('.katex').setAttribute('data-layout-allow-overlap', 'true');
  });
  await document.fonts.ready;
  await Promise.all(Array.from(document.images, img => img.decode()));
  const M = Motion.film({ fps: 30, duration: LESSON.duration, width: 1920, height: 1080 });
  window.LESSON_M = M;
  const F = t => Math.round(t * 30);
  // Fit long formulae by measured KaTeX output, maintaining a 52px floor.
  document.querySelectorAll('.equation').forEach(el => {
    const formula = el.querySelector('.katex');
    const initial = parseFloat(getComputedStyle(el).fontSize);
    const w = formula.getBoundingClientRect().width;
    if (w > el.clientWidth - 24) el.style.fontSize = `${Math.max(52, initial * (el.clientWidth - 24) / w)}px`;
  });
  function enter(el, frame, dy = 16) {
    M.show(el, frame);
    M.kf(el, 'opacity', [[frame, 0], [frame + 12, 1, 'softLand']]);
    M.kf(el, 'y', [[frame, dy], [frame + 14, 0, 'softLand']]);
  }
  if (document.querySelector('.intro-copy')) {
    enter('.eyebrow', 0);
    enter('h1', 4, 22);
    enter('.intro-summary', 12);
    document.querySelectorAll('.topic').forEach((el, i) => enter(el, 22 + i * 8));
    enter('.intro-hint', 40);
    enter('.intro-presenter', 3, 28);
    M.hide('.intro-formula', 0);
  }
  LESSON.beats.filter(b => b.index !== 0).forEach(b => {
    const scene = document.getElementById(`beat-${b.index}`);
    const f = F(b.start);
    enter(scene.querySelector('h2'), f, 12);
    enter(scene.querySelector('.card'), f + 2, 12);
    enter(scene.querySelector('.primary'), f + 6, 8);
    const second = F(b.f2At);
    enter(scene.querySelector('.secondary'), second, 12);
    enter(scene.querySelector('.note'), second + 12, 6);
    // KaTeX radicals also contain SVG paths. Only touch our annotation layer.
    const path = scene.querySelector('.scribble path');
    const cardRect = scene.querySelector('.card').getBoundingClientRect();
    const formulaRect = scene.querySelector('.primary .katex').getBoundingClientRect();
    const left = Math.max(80, formulaRect.left - cardRect.left + 8);
    const right = Math.min(1648, formulaRect.right - cardRect.left - 8);
    const y = Math.min(275, formulaRect.bottom - cardRect.top + 14);
    path.setAttribute('d', `M ${left} ${y} Q ${(left+right)/2} ${y+9} ${right} ${y-2}`);
    M.kf(path, 'strokeDashoffset', [[f, 110], [second - 12, 110], [second + 9, 0, 'glide']]);
  });
  LESSON.captions.forEach((c,position) => {
    const i = c.id == null ? position : c.id;
    M.show(`#caption-${i}>div`, F(c.start), F(c.end));
    c.words.forEach((w,j) => {
    const a=F(w.start), z=Math.max(a+1,F(w.end));
    M.kf(`#word-${i}-${j}`, 'color', [[0,'#e0e8f1'],[Math.max(0,a-1),'#e0e8f1'],[a,'#facc15'],[z,'#facc15'],[z+1,'#e0e8f1']]);
    });
  });
  M.kf('.progress-fill', 'scaleX', [[0,LESSON.progressFrom || 0],[F(LESSON.duration),LESSON.progressTo == null ? 1 : LESSON.progressTo]]);
  if(document.querySelector('#think-timer')) {
    const timerAt = F(LESSON.timerAt == null ? LESSON.beats[33].start - 12 : LESSON.timerAt);
    M.show('#think-timer', timerAt);
    M.kf('#think-count','textContent',[[timerAt,12],[timerAt+360,0]],{step:30,ease:'cruise',fmt:v=>String(Math.round(v))});
  }
  // Speaking indicator derives its pulses from the exact WordBoundary events.
  const pulse = [[0,.35]];
  for(const c of LESSON.captions) for(const w of c.words) {
    const a=F(w.start), end=F(w.end);
    if(a > pulse[pulse.length-1][0]) pulse.push([a,.35]);
    if(end > pulse[pulse.length-1][0]) pulse.push([Math.min(end,a+2),1]);
  }
  pulse.push([F(LESSON.duration),.35]);
  M.kf('.voice-dot','opacity',pulse);
  // Runtime bridge: HyperFrames drives the registered paused timeline and emits
  // hf-seek. Reassert M's renderer tracks for exact arbitrary/backwards seeks.
  window.addEventListener('hf-seek', e => M.seek(e.detail.time));
  M.seek(0);
  window.__timelines.main = M.tl;
  window.__mathQA = () => Array.from(document.querySelectorAll('.equation')).map(el => ({
    id: el.id, fontSize: parseFloat(getComputedStyle(el).fontSize),
    width: el.querySelector('.katex').getBoundingClientRect().width,
    available: el.clientWidth, overflow: el.querySelector('.katex').getBoundingClientRect().width > el.clientWidth
  }));
})();
