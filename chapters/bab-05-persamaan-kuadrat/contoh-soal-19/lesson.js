'use strict';
window.__ready = (async () => {
  const D = window.LESSON_DATA;
  const fps = D.fps || 30;
  const F = s => Math.round(s * fps);

  document.querySelectorAll('[data-tex]').forEach(el => {
    katex.render(el.dataset.tex, el, { throwOnError: true, strict: 'error', displayMode: false });
    const k = el.querySelector('.katex');
    if (k) k.setAttribute('data-layout-allow-overlap', 'true');
  });

  await document.fonts.ready;
  await Promise.all(Array.from(document.images, img => img.complete ? Promise.resolve() : img.decode().catch(() => {})));

  // Auto-fit wide equations cleanly (keep comfortable mobile floor)
  document.querySelectorAll('.problem-math, .formula-row').forEach(el => {
    const k = el.querySelector('.katex');
    if (!k) return;
    const avail = el.clientWidth - 18;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(el).fontSize);
      el.style.fontSize = Math.max(36, base * avail / w) + 'px';
    }
  });
  // Auto-fit answer banner wide equations (e.g. No. 19)
  document.querySelectorAll('.answer-banner .ans-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const banner = el.closest('.answer-banner');
    if (!k || !banner) return;
    const avail = 830 - 150;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(banner).fontSize);
      el.style.fontSize = Math.max(32, base * avail / w) + 'px';
    }
  });
  // Auto-fit option formulas
  document.querySelectorAll('.options .opt-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const li = el.closest('li');
    if (!k || !li) return;
    const avail = li.clientWidth - 118;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(li).fontSize);
      el.style.fontSize = Math.max(28, base * avail / w) + 'px';
    }
  });

  // Measure scribble paths AFTER KaTeX rendering and BEFORE Motion hides scenes
  const measuredPaths = {};
  D.steps.forEach(st => {
    const beatEl = document.getElementById('beat-' + st.index);
    const area = beatEl ? beatEl.querySelector('.rows-area') : null;
    const svg = document.getElementById('scrib-' + st.index);
    if (!area || !svg || !st.scribble) return;
    const aRect = area.getBoundingClientRect();
    const w = Math.max(1, aRect.width);
    const h = Math.max(1, aRect.height);
    svg.setAttribute('viewBox', '0 0 ' + w.toFixed(1) + ' ' + h.toFixed(1));
    const rowObj = st.rows[Math.min(st.scribble.target || 0, st.rows.length - 1)];
    const targetEl = document.getElementById(rowObj.id);
    const kEl = targetEl ? targetEl.querySelector('.katex') : null;
    if (!kEl) return;
    const r = kEl.getBoundingClientRect();
    const x1 = r.left - aRect.left;
    const x2 = r.right - aRect.left;
    const y1 = r.top - aRect.top;
    const y2 = r.bottom - aRect.top;
    const pathEl = document.getElementById('ink-' + st.index);
    if (!pathEl) return;
    if (st.scribble.kind === 'oval') {
      const padX = 24, padY = 16;
      const lx = Math.max(8, x1 - padX), rx = Math.min(w - 8, x2 + padX);
      const ty = Math.max(8, y1 - padY), by = Math.min(h - 8, y2 + padY);
      const rCorner = Math.min(24, (by - ty) * 0.42, (rx - lx) * 0.16);
      const mx = (lx + rx) / 2;
      pathEl.setAttribute('d',
        'M ' + (lx + rCorner) + ' ' + ty +
        ' Q ' + mx + ' ' + (ty - 5) + ' ' + (rx - rCorner) + ' ' + (ty + 1) +
        ' Q ' + (rx + 4) + ' ' + (ty + 2) + ' ' + rx + ' ' + (ty + rCorner) +
        ' L ' + (rx - 1) + ' ' + (by - rCorner) +
        ' Q ' + (rx + 2) + ' ' + (by + 4) + ' ' + (rx - rCorner) + ' ' + by +
        ' Q ' + mx + ' ' + (by + 5) + ' ' + (lx + rCorner) + ' ' + (by - 1) +
        ' Q ' + (lx - 4) + ' ' + (by - 2) + ' ' + lx + ' ' + (by - rCorner) +
        ' L ' + (lx + 1) + ' ' + (ty + rCorner) +
        ' Q ' + (lx - 2) + ' ' + (ty - 3) + ' ' + (lx + rCorner + 10) + ' ' + ty
      );
    } else {
      const lx = Math.max(12, x1 + 6), rx = Math.min(w - 12, x2 - 6);
      const yy = Math.min(h - 10, y2 + 10);
      pathEl.setAttribute('d', 'M ' + lx + ' ' + yy + ' Q ' + ((lx+rx)/2) + ' ' + (yy+8) + ' ' + rx + ' ' + (yy-2));
    }
    measuredPaths[st.index] = true;
  });

  const M = Motion.film({ fps, duration: D.duration, width: 1080, height: 1920 });
  window.LESSON_M = M;

  function cueFrame(lineIdx, token, fallbackFrame) {
    if (!token) return fallbackFrame;
    const ln = D.lines[lineIdx];
    if (!ln) return fallbackFrame;
    const tok = token.toLowerCase();
    const hit = D.words.find(w =>
      w.start >= ln.start - 0.01 && w.start < ln.end + 0.01 &&
      w.word.toLowerCase().replace(/[.,!?]+$/g, '') === tok
    );
    return hit ? F(hit.start) : fallbackFrame;
  }

  function enter(el, f, dy = 14) {
    M.show(el, f);
    M.kf(el, 'opacity', [[f, 0], [f + 8, 1, 'softLand']]);
    M.kf(el, 'y', [[f, dy], [f + 10, 0, 'softLand']]);
  }

  // Scenes visibility
  for (let i = 0; i < D.beatStarts.length; i++) {
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    M.show(`#beat-${i}`, a, b);
  }

  // Timer during thinking pause right after Beat 0 speech
  const tStart = F(D.timerStart);
  const tEnd = F(D.beatStarts[1]);
  M.show('#timer', tStart, tEnd);
  M.kf('#timer-fill', 'scaleX', [[tStart, 1], [tEnd, 0, 'cruise']]);
  M.kf('#seconds', 'textContent', [[tStart, D.thinkSec], [tEnd, 0]], {
    step: fps, ease: 'cruise', fmt: v => String(Math.max(0, Math.round(v)))
  });

  // Steps animation
  D.steps.forEach(st => {
    const i = st.index;
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    const maxSafe = Math.max(a + 18, Math.round(a + (b - a) * 0.68));
    let lastReveal = a + 6;
    st.rows.forEach((r, idx) => {
      const f = idx === 0 ? a + 3 : Math.min(maxSafe - 16, cueFrame(i, r.cue, a + Math.round((b - a) * (0.22 + 0.16 * idx))));
      enter(`#${r.id}`, f, 12);
      lastReveal = Math.max(lastReveal, f);
    });
    if (st.hasSvg) {
      const sf = Math.min(maxSafe - 14, a + 10);
      enter(`#s${i}-svg`, sf, 12);
      lastReveal = Math.max(lastReveal, sf);
    }
    if (st.hasAns) {
      const af = Math.min(maxSafe - 10, cueFrame(i, 'jawabannya', lastReveal + 10));
      enter(`#s${i}-ans`, af, 14);
      lastReveal = Math.max(lastReveal, af);
    }
    if (st.hasNote) {
      enter(`#s${i}-note`, Math.min(maxSafe, lastReveal + 8), 8);
    }
    if (st.hasTrick) {
      const tf = Math.min(Math.round(a + (b - a) * 0.72), cueFrame(i, 'trik', lastReveal + 14));
      enter(`#s${i}-trick`, tf, 10);
    }
    if (measuredPaths[i]) {
      const drawAt = Math.min(Math.round(a + (b - a) * 0.62), lastReveal + 4);
      M.kf('#ink-' + i, 'strokeDashoffset', [[a, 110], [Math.max(a + 1, drawAt - 1), 110], [drawAt + 12, 0, 'glide']]);
    }
  });

  // Presenter speaking indicator bars from WordBoundary
  document.querySelectorAll('.voice i').forEach((bar, index) => {
    const levels = new Map([[0, 0.25]]);
    D.words.forEach((w, i) => {
      const a = F(w.start), z = F(w.end);
      if (z - a < 2) return;
      levels.set(a, 0.25);
      levels.set(Math.round((a + z) / 2), 0.48 + ((i + index * 3) % 5) * 0.11);
      levels.set(z, 0.25);
    });
    levels.set(F(D.duration), 0.25);
    M.kf(bar, 'scaleY', [...levels].sort(([x], [y]) => x - y));
  });

  // Word-synced captions
  const emphRe = new RegExp(D.emphasis, 'i');
  D.captions.forEach(c => {
    M.show(`#cap-${c.id}`, F(c.start), F(c.end));
    c.words.forEach((w, j) => {
      const a = F(w.start);
      const z = Math.max(a + 1, F(w.end));
      const hi = emphRe.test(w.word) ? D.capHi : '#fde68a';
      M.kf(`#w-${c.id}-${j}`, 'color', [
        [0, D.textColor],
        [Math.max(0, a - 1), D.textColor],
        [a, hi],
        [z, hi],
        [z + 1, D.textColor],
      ]);
    });
  });

  // Bottom progress bar
  M.kf('#progress-fill', 'scaleX', [[0, 0], [F(D.duration), 1, 'cruise']]);

  window.addEventListener('hf-seek', e => M.seek(e.detail.time));
  M.seek(0);
  window.__timelines = window.__timelines || {};
  window.__timelines.main = M.tl;

  window.__qa = () => {
    const issues = [];
    document.querySelectorAll('.problem-math, .formula-row').forEach(el => {
      const k = el.querySelector('.katex');
      if (!k) return;
      const rw = k.getBoundingClientRect().width;
      const cw = el.clientWidth;
      if (rw > cw + 2) issues.push({ id: el.id || el.className, katexW: Math.round(rw), boxW: cw });
    });
    return { issues, duration: D.duration, timerStart: D.timerStart };
  };
})();
