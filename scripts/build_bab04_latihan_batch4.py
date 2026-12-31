#!/usr/bin/env python3
"""build_bab04_latihan_batch4.py - Generate Latihan Soal 4 No. 22-28 (Copper Sand Atelier, Azzam + Ardi)."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters" / "bab-04-persamaan-garis"
OUT_DIR = ROOT / "out" / "bab-04-persamaan-garis"

BASE_STYLE_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #fef7ee; font-family: Inter, system-ui, sans-serif; }
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 10%, #4a2614 0%, transparent 48%),
    radial-gradient(ellipse at 86% 84%, #2e2416 0%, transparent 48%),
    #120e0b;
}

/* Header Atelier Inverted: Arched-top Azzam LEFT, Title Box RIGHT */
.top-bar {
  position: absolute; z-index: 3; top: 90px; left: 56px; width: 882px; height: 204px;
  display: flex; align-items: center; justify-content: space-between; gap: 28px;
}
.presenter {
  position: relative; flex: 0 0 192px; width: 192px; height: 192px;
  border-radius: 96px 96px 22px 22px; border: 3.5px solid #ea7c41;
  background: radial-gradient(circle at 50% 78%, #472515, #160e0a 74%);
  box-shadow: 0 0 0 5px rgba(234, 124, 65, 0.16), 0 0 28px rgba(234, 124, 65, 0.24);
  overflow: hidden;
}
.presenter img {
  width: 100%; height: 100%; object-fit: cover; object-position: center top; padding-top: 0;
}
.voice {
  position: absolute; left: 50%; bottom: 10px; transform: translateX(-50%);
  display: flex; gap: 4px; align-items: center;
  padding: 5px 10px; border: 2px solid #ea7c41; border-radius: 99px; background: #26160e;
}
.voice i { width: 4px; height: 14px; border-radius: 3px; background: #f5d08a; }
.title-box { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.badge-pill {
  margin: 0; padding: 7px 18px; border-radius: 12px;
  border: 2px solid #ea7c41; border-bottom: 4px solid #f5d08a;
  background: #26170f; color: #f5d08a;
  font-size: 25px; font-weight: 850; letter-spacing: .06em;
}
h1 {
  margin: 0; font-size: 68px; font-weight: 860; line-height: .96; letter-spacing: -2.4px;
  color: #fef7ee;
}

/* Warm Architectural Studio Paper Visual Deck with diamond corner gems */
.visual-deck {
  position: absolute; z-index: 2; top: 314px; left: 56px; width: 882px; height: 472px;
  border-radius: 28px; border: 2px solid #7c4224;
  background-color: #18120e;
  background-image:
    linear-gradient(rgba(234, 124, 65, 0.11) 1px, transparent 1px),
    linear-gradient(90deg, rgba(245, 208, 138, 0.08) 1px, transparent 1px);
  background-size: 36px 36px;
  box-shadow: inset 0 0 0 6px #18120e, inset 0 0 0 7.5px rgba(245, 208, 138, 0.22);
  overflow: hidden; padding: 22px 26px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
}
.gem {
  position: absolute; width: 11px; height: 11px; background: #f5d08a;
  transform: rotate(45deg); pointer-events: none; z-index: 5;
  box-shadow: 0 0 8px rgba(245, 208, 138, 0.45);
}
.gem.tl { top: 14px; left: 14px; }
.gem.tr { top: 14px; right: 14px; }
.gem.bl { bottom: 14px; left: 14px; }
.gem.br { bottom: 14px; right: 14px; }

.visual-deck > svg { width: 826px; height: 420px; display: block; }
.visual-deck > svg text {
  font-size: 27px; font-weight: 800; paint-order: stroke; stroke: #18120e;
  stroke-width: 7px; stroke-linejoin: round;
}
.axis { fill: none; stroke: #a89682; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.axis-label { fill: #f5e6d3; font-style: italic; }
.line-copper { fill: none; stroke: #ea7c41; stroke-width: 8; stroke-linecap: round; }
.line-sand { fill: none; stroke: #f5d08a; stroke-width: 8; stroke-linecap: round; }
.line-patina { fill: none; stroke: #38d9c0; stroke-width: 8; stroke-linecap: round; }
.line-rose { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; }
.chalk-sand { fill: none; stroke: #f5d08a; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-copper { fill: none; stroke: #ea7c41; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-patina { fill: none; stroke: #38d9c0; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-rose { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.copper { color: #f59e6c; fill: #f59e6c; }
.sand { color: #fde68a; fill: #f5d08a; }
.patina { color: #5eead4; fill: #38d9c0; }
.rose { color: #fda4af; fill: #fb7185; }

/* Structured Algebra Problem Cards inside Visual Deck */
.info-card {
  width: 100%; padding: 18px 24px; border-radius: 16px;
  border: 2px solid #7c4224; background: #211711;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.info-card.compact { padding: 12px 22px; gap: 14px; }
.info-card.col { flex-direction: column; align-items: center; text-align: center; gap: 14px; padding: 24px 26px; }
.info-card.patina-b { border-color: #217368; background: #102421; }
.info-card.sand-b { border-color: #9e7e3e; background: #241d11; }
.info-tag {
  flex: 0 0 auto; padding: 6px 15px; border-radius: 10px;
  border: 2px solid #ea7c41; background: #331c10; color: #f5d08a;
  font-size: 23px; font-weight: 850; letter-spacing: .05em;
}
.info-tag.patina { border-color: #38d9c0; background: #0e2c28; color: #5eead4; }
.info-tag.sand { border-color: #f5d08a; background: #2e2412; color: #fde68a; }
.info-math { font-size: 40px; color: #fef7ee; white-space: nowrap; }
.info-math.xl { font-size: 50px; }
.info-math.lg { font-size: 44px; }
.info-math.md { font-size: 36px; }
.info-math.sm { font-size: 32px; }
.cond-row { display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }
.cond-pill {
  padding: 8px 17px; border-radius: 99px; border: 2px solid #f5d08a;
  background: #2b2111; color: #fde68a; font-size: 24px; font-weight: 820;
}
.cond-pill.copper { border-color: #ea7c41; background: #331c10; color: #fcd5b8; }
.cond-pill.patina { border-color: #38d9c0; background: #0e2c28; color: #99f6e4; }

/* Answer Deck (Top Copper Accent Bar) */
.answer-deck {
  position: absolute; z-index: 3; top: 806px; left: 56px; width: 882px; height: 646px;
  border-radius: 28px; border: 2px solid #6b3a20; border-top: 7px solid #ea7c41;
  background: #19130f; overflow: hidden;
}
.headings { position: absolute; top: 26px; left: 30px; right: 32px; height: 70px; }
h2 {
  position: absolute; inset: 0; margin: 0; display: flex; align-items: center; gap: 14px;
  font-size: 44px; font-weight: 820; letter-spacing: -1.3px; color: #fef7ee; white-space: nowrap;
}
.smart-badge {
  display: inline-block; padding: 6px 15px; border-radius: 8px;
  border: 2px solid #f5d08a; background: #2b2111; color: #fde68a;
  font-size: 22px; font-weight: 850; letter-spacing: .06em;
}
.details { position: absolute; inset: 108px 30px 28px; }
.options {
  position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
  gap: 14px; margin: 0; padding: 0; list-style: none;
}
.options li {
  display: flex; align-items: center; gap: 18px; padding: 10px 22px;
  border: 2px solid #5c331c; border-radius: 14px; background: #120d0a; font-size: 46px; font-weight: 760;
}
.options b {
  display: grid; place-items: center; flex: 0 0 54px; height: 54px; font-size: 34px;
  border-radius: 99px; color: #f5d08a; background: #331c10; border: 2px solid #ea7c41;
}
.options.frac li { font-size: 36px; gap: 14px; padding: 8px 16px; }
.options.stack { grid-template-columns: 1fr; gap: 12px; }
.options.stack li { font-size: 42px; padding: 8px 24px; }
.options.stack.tall li { font-size: 37px; padding: 6px 22px; }
.step {
  position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 22px; padding: 14px 8px; text-align: center;
}
.formula { font-size: 62px; white-space: nowrap; color: #fef7ee; }
.formula.xl { font-size: 86px; }
.formula.lg { font-size: 70px; }
.formula.md { font-size: 52px; }
.formula.sm { font-size: 42px; }
.formula.xs { font-size: 36px; }
.formula.xxs { font-size: 31px; }
/* Accent overrides MUST come after .formula */
.formula.copper { color: #f59e6c; }
.formula.sand { color: #fde68a; }
.formula.patina { color: #5eead4; }
.formula.rose { color: #fda4af; }
.step p { margin: 0; font-size: 36px; font-weight: 660; line-height: 1.24; color: #e2d5c5; }
.tip-pill {
  padding: 8px 22px; border-radius: 99px; border: 2px solid #fb7185;
  background: #30141c; color: #fda4af; font-size: 24px; font-weight: 820; letter-spacing: .04em;
}
.tip-pill.sand { border-color: #d4a656; background: #2b2111; color: #fde68a; }
.tip-pill.patina { border-color: #38d9c0; background: #0e2c28; color: #99f6e4; }
.answer {
  background: #0e2421; border-radius: 20px; border: 2.5px solid #38d9c0; color: #7ef2df; gap: 18px;
}
.answer .formula { font-size: 80px; color: #7ef2df; }
.answer .formula.md { font-size: 56px; }
.answer .formula.sm { font-size: 46px; }
.answer .formula.xs { font-size: 40px; }
.answer p#answer-letter { font-size: 50px; color: #f5d08a; font-weight: 820; margin: 0; }
.trick-box {
  padding: 15px 22px; border-radius: 14px; border: 2px solid #ea7c41;
  background: #26180f; color: #fef3dc; font-size: 29px; font-weight: 720; line-height: 1.28;
  max-width: 780px;
}
.trick-box b { color: #f5d08a; letter-spacing: .04em; }

/* Timer, Captions & Progress (same proven coordinates as Batch 1-3) */
#timer { position: absolute; z-index: 4; top: 1474px; left: 56px; width: 882px; }
.timer-row { display: flex; align-items: center; justify-content: space-between; font-size: 36px; font-weight: 800; color: #f59e6c; }
#seconds { position: relative; width: 92px; height: 68px; text-align: right; color: #f5d08a; font-size: 58px; font-variant-numeric: tabular-nums; }
#seconds span { position: absolute; right: 0; }
.timer-track, .progress { height: 8px; border-radius: 99px; background: #2c1b12; overflow: hidden; }
#timer-fill, #progress-fill {
  height: 100%; border-radius: inherit; transform-origin: left center;
  background: linear-gradient(90deg, #ea7c41 0%, #f5d08a 55%, #38d9c0 100%);
}
#timer p { margin: 14px 0 0; font-size: 36px; color: #d8c7b4; }
#captions { position: absolute; z-index: 4; top: 1620px; left: 56px; width: 882px; height: 130px; }
.caption { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; font-size: 46px; font-weight: 760; line-height: 1.12; }
.caption div { padding: 12px 24px; border: 2px solid #ea7c41; border-radius: 14px; background: #1c140f; }
.progress { position: absolute; z-index: 4; top: 1774px; left: 56px; width: 882px; }
.katex { font-size: 1.04em; }
"""

THUMB_CSS = """* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; color: #fef7ee; }
main {
  position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 14%, #522a15, transparent 52%),
    radial-gradient(ellipse at 86% 84%, #163b36, transparent 50%),
    #120e0b;
}
header { position: relative; z-index: 2; display: flex; flex-direction: column; align-items: flex-start; }
.pill {
  margin: 0 0 22px; padding: 10px 24px; border-radius: 12px;
  border: 3px solid #ea7c41; border-bottom: 5px solid #f5d08a;
  background: #26170f; color: #f5d08a;
  font-weight: 850; letter-spacing: .07em;
}
h1 { margin: 0; font-weight: 860; line-height: .96; letter-spacing: -.045em; color: #fef7ee; }
.subtitle { margin: 18px 0 0; color: #5eead4; font-weight: 780; letter-spacing: -.02em; }
.diagram { position: absolute; z-index: 1; }
.portrait { width: 1080px; height: 1920px; padding: 192px 84px; }
.portrait .pill { font-size: 32px; }
.portrait h1 { font-size: 118px; }
.portrait .subtitle { font-size: 46px; }
.portrait .diagram { width: 912px; left: 84px; top: 904px; }
.landscape { width: 1280px; height: 720px; padding: 124px 66px; }
.landscape header { max-width: 630px; }
.landscape .pill { font-size: 24px; padding: 8px 18px; margin-bottom: 18px; }
.landscape h1 { font-size: 74px; }
.landscape .subtitle { font-size: 31px; }
.landscape .diagram { width: 516px; right: 50px; top: 152px; }
"""


def make_lesson_js(cues_js: str, total_beats: int, emphasis_re: str) -> str:
    return f"""const {{ duration, timerStart, lines, words }} = window.LESSON_TIMING;
const fps = 30;
const frame = seconds => Math.round(seconds * fps);
const starts = [...lines.map(line => frame(line.start)), frame(duration)];
const countdown = frame(timerStart);

document.querySelectorAll('[data-math]').forEach(element => katex.render(element.dataset.math, element));
window.__ready = document.fonts.ready;

const M = Motion.film({{ fps, duration, width: 1080, height: 1920 }});
document.querySelectorAll('h2').forEach((heading, i) => M.show(heading, starts[i], starts[i + 1]));
document.querySelectorAll('.details > *').forEach((step, i) => M.show(step, starts[i], starts[i + 1]));

function cue(lineIndex, token) {{
  const line = lines[lineIndex];
  const target = token.toLowerCase();
  const match = words.find(word => word.start >= line.start && word.start < line.end &&
    word.word.toLowerCase().replace(/[.,!?:;]$/, '') === target);
  if (!match) return starts[lineIndex];
  return frame(match.start);
}}

function drawPath(selector, start, end, dur = 18) {{
  M.show(selector, start, end);
  document.querySelectorAll(selector + ' [pathLength]').forEach(el => {{
    M.kf(el, 'strokeDashoffset', [[start, 100], [start + dur, 0, 'softLand']]);
  }});
}}

M.show('#timer', countdown, starts[1]);
M.kf('#timer-fill', 'scaleX', [[countdown, 1], [starts[1], 0, 'cruise']]);
const seconds = document.querySelector('#seconds');
for (let i = 0; i < 12; i++) {{
  const digit = document.createElement('span');
  digit.textContent = String(12 - i);
  seconds.append(digit);
  M.show(digit, countdown + i * fps, countdown + (i + 1) * fps);
}}

{cues_js}

M.kf('#progress-fill', 'scaleX', [[0, 0], [starts[{total_beats}] - 1, 1, 'cruise']]);

document.querySelectorAll('.voice i').forEach((bar, index) => {{
  const levels = new Map([[0, 0.22]]);
  words.forEach((word, i) => {{
    const from = frame(word.start);
    const until = frame(word.end);
    if (until - from < 3) return;
    levels.set(from, 0.24);
    levels.set(Math.round((from + until) / 2), 0.45 + ((i + index * 3) % 6) * 0.09);
    levels.set(until, 0.22);
  }});
  M.kf(bar, 'scaleY', [...levels].sort(([a], [b]) => a - b));
}});

function groupPhrases(tokens) {{
  const groups = []; let cur = []; let chars = 0;
  tokens.forEach((w, idx) => {{
    const nextChars = chars + (cur.length ? 1 : 0) + w.word.length;
    if (cur.length && (cur.length >= 4 || nextChars > 24)) {{ groups.push(cur); cur = []; chars = 0; }}
    cur.push(w); chars += (cur.length > 1 ? 1 : 0) + w.word.length;
    if (/[.,!?]$/.test(w.word) && idx < tokens.length - 1) {{ groups.push(cur); cur = []; chars = 0; }}
  }});
  if (cur.length) {{
    if (cur.length === 1 && groups.length && groups.at(-1).length < 5 &&
        groups.at(-1).map(x => x.word).join(' ').length + 1 + cur[0].word.length <= 28) {{
      groups.at(-1).push(cur[0]);
    }} else groups.push(cur);
  }}
  return groups;
}}

const emphasis = /{emphasis_re}/i;
const captionArea = document.querySelector('#captions');
lines.forEach((line, i) => {{
  const tokens = words.filter(word => word.start >= line.start && word.start < line.end + 0.001);
  const groups = groupPhrases(tokens);
  groups.forEach((group, gIdx) => {{
    const caption = document.createElement('div');
    caption.className = 'caption';
    const box = document.createElement('div');
    caption.append(box);
    captionArea.append(caption);
    group.forEach((word, j) => {{
      if (j > 0) box.append(' ');
      const span = document.createElement('span');
      span.textContent = word.word;
      box.append(span);
      if (emphasis.test(word.word)) {{
        M.kf(span, 'color', [[0, '#fef7ee'], [Math.max(0, frame(word.start) - 1), '#fef7ee'], [frame(word.start), '#fde68a']]);
      }}
    }});
    const limit = i === 0 ? countdown : starts[i + 1];
    const nextGroup = groups[gIdx + 1];
    const end = nextGroup ? frame(nextGroup[0].start) : Math.min(limit, frame(group.at(-1).end + 0.28));
    M.show(caption, frame(group[0].start), end);
  }});
}});
"""


def make_thumb_html(mode: str, num: str, title_html: str, subtitle: str, svg_body: str) -> str:
    w, h = (1080, 1920) if mode == "portrait" else (1280, 720)
    return f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Latihan Soal 4 No. {num}</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="thumbnail.css">
</head>
<body>
  <main class="{mode}" data-composition-id="main" data-width="{w}" data-height="{h}">
    <header>
      <p class="pill">LATIHAN SOAL 4 · NO. {num}</p>
      <h1>{title_html}</h1>
      <p class="subtitle">{subtitle}</p>
    </header>
    <svg class="diagram" viewBox="0 0 540 402" aria-hidden="true">
      <defs>
        <pattern id="csGrid" width="36" height="36" patternUnits="userSpaceOnUse">
          <path d="M36 0H0V36" fill="none" stroke="rgba(234,124,65,0.14)" stroke-width="1.3"/>
        </pattern>
      </defs>
      <rect x="2" y="2" width="536" height="398" rx="24" fill="#18120e" stroke="#ea7c41" stroke-width="3.5"/>
      <rect x="2" y="2" width="536" height="398" rx="24" fill="url(#csGrid)"/>
      <rect x="11" y="11" width="518" height="380" rx="18" fill="none" stroke="rgba(245,208,138,0.28)" stroke-width="1.5"/>
      <polygon points="24,18 30,24 24,30 18,24" fill="#f5d08a"/>
      <polygon points="516,18 522,24 516,30 510,24" fill="#f5d08a"/>
      <polygon points="24,372 30,378 24,384 18,378" fill="#f5d08a"/>
      <polygon points="516,372 522,378 516,384 510,378" fill="#f5d08a"/>
      {svg_body}
    </svg>
  </main>
</body>
</html>
"""


def assert_cue(vo_lines: list[str], line_idx: int, token: str, slug: str) -> None:
    words = [re.sub(r"[.,!?:;]$", "", w.lower()) for w in vo_lines[line_idx].split()]
    if token.lower() not in words:
        raise AssertionError(f"{slug}: cue token '{token}' not found in line {line_idx}: {vo_lines[line_idx]}")


LESSONS = [
    {
        "slug": "latihan-04-soal-22",
        "num": "22",
        "sub_src": "Soal Latihan - 2",
        "page": "84",
        "h1": "Garis Sumbu<br>Tegak Lurus",
        "thumb_sub": "Titik Tengah + Balik Tanda!",
        "vo": [
            "Diketahui titik pe minus dua koma tiga dan qi lima koma satu. Bisa cari persamaan garis lewat titik tengah er yang tegak lurus pe qi dalam dua belas detik?",
            "Cari titik tengah er dulu, tinggal rata-ratain aja! Minus dua tambah lima bagi dua, dan tiga tambah satu bagi dua. Dapat er tiga per dua koma dua.",
            "Lanjut hitung gradien pe qi. Satu kurang tiga dibagi lima kurang minus dua, hasilnya minus dua per tujuh.",
            "Karena tegak lurus, balik pecahan dan balik tanda! Gradien jadi tujuh per dua, langsung tulis tujuh eks kurang dua ye sama dengan ce. Masukin titik er, dapat tiga belas per dua.",
            "Biar nggak ada pecahan, kali dua semua ruas lalu pindah tiga belas ke kiri. Ketemu empat belas eks kurang empat ye kurang tiga belas sama dengan nol.",
            "Jawabannya C. Trik kilatnya, cari titik tengah dengan rata-rata, lalu balik tanda gradien biar nggak kejebak opsi A atau B.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Ruas garis PQ dengan titik tengah R dan garis sumbu tegak lurus">
        <path class="axis" d="M46 290H468m-13-7 13 7-13 7M210 384V34m-7 13 7-13 7 13"/>
        <text x="454" y="326" class="axis-label" font-size="25">x</text>
        <text x="226" y="54" class="axis-label" font-size="25">y</text>
        <path class="line-copper" d="M130 170L410 250"/>
        <g id="hl-perp">
          <path class="line-sand" d="M231.5 344.6L311.2 65.8"/>
          <path class="chalk-patina" d="M289.2 215.5L294.7 196.3L275.5 190.8" pathLength="100"/>
          <text x="322" y="92" class="sand" font-size="24">⊥ PQ</text>
        </g>
        <circle cx="130" cy="170" r="9" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <circle cx="410" cy="250" r="9" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <g id="hl-r">
          <circle cx="270" cy="210" r="10" fill="#38d9c0" stroke="#18120e" stroke-width="2.5"/>
          <text x="314" y="196" class="patina" font-size="22">R(3/2, 2)</text>
        </g>
        <text x="122" y="148" text-anchor="middle" class="copper" font-size="23">P(−2, 3)</text>
        <text x="410" y="290" text-anchor="middle" class="copper" font-size="23">Q(5, 1)</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#211711" stroke="#7c4224" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="copper" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#7c4224" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#fcd5b8" font-size="24">P(−2, 3) · Q(5, 1)</text>
        <text x="652" y="220" text-anchor="middle" fill="#5eead4" font-size="24">R = titik tengah PQ</text>
        <text x="652" y="270" text-anchor="middle" fill="#fde68a" font-size="24">Lewat R &amp; ⊥ PQ</text>
        <rect x="536" y="300" width="232" height="50" rx="10" fill="#2b2111" stroke="#f5d08a" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="sand" font-size="23">Persamaan = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garisnya?",
            "Cari titik tengah <em>R</em>",
            "Hitung gradien <em>PQ</em>",
            "<span class=\"smart-badge\">SMART</span> Balik gradien ⊥",
            "Kali 2 &amp; rapikan",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="14x + 4y - 13 = 0"></span></li>
          <li><b>B</b><span data-math="14x + 4y + 13 = 0"></span></li>
          <li><b>C</b><span data-math="14x - 4y - 13 = 0"></span></li>
          <li><b>D</b><span data-math="14x - 4y + 13 = 0"></span></li>
          <li><b>E</b><span data-math="x - 4y - 13 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm" data-math="R = \\left(\\dfrac{-2+5}{2},\\; \\dfrac{3+1}{2}\\right)"></div>
          <div class="formula lg patina" id="s1-r" data-math="R = \\left(\\dfrac{3}{2},\\; 2\\right)"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="m_{PQ} = \\dfrac{1 - 3}{5 - (-2)}"></div>
          <div class="formula lg copper" id="s2-m" data-math="m_{PQ} = -\\dfrac{2}{7}"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: LUPA BALIK TANDA (OPSI A/B)</div>
          <div class="formula sm sand" id="s3-eq" data-math="m_\\perp = \\dfrac{7}{2} \\;\\Longrightarrow\\; 7x - 2y = c"></div>
          <div class="formula sm patina" id="s3-sub" data-math="7\\left(\\dfrac{3}{2}\\right) - 2(2) = \\dfrac{13}{2} = c"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="7x - 2y = \\dfrac{13}{2} \\quad (\\times 2)"></div>
          <div class="formula md patina" id="s4-fin" data-math="14x - 4y - 13 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="14x - 4y - 13 = 0"></div>
          <p id="answer-letter">Jawaban <b>C</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Rata-ratakan ujung ruas untuk titik tengah, lalu balik pecahan <em>dan</em> tanda gradien!</div>
        </section>""",
        "cues": [
            (1, "dapat", "M.show('#s1-r', cue(1, 'dapat'), starts[2]); drawPath('#hl-r', cue(1, 'dapat'), starts[6]);"),
            (2, "hasilnya", "M.show('#s2-m', cue(2, 'hasilnya'), starts[3]);"),
            (3, "balik", "drawPath('#hl-perp', cue(3, 'balik'), starts[6]); M.show('#s3-eq', cue(3, 'gradien'), starts[4]); M.show('#s3-sub', cue(3, 'masukin'), starts[4]);"),
            (4, "kali", "M.show('#s4-fin', cue(4, 'kali'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(tengah|dapat|gradien|hasilnya|balik|masukin|kali|ketemu|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M92 222L438 308" stroke="#ea7c41" stroke-width="10" stroke-linecap="round"/>
      <path d="M226 356L308 58" stroke="#f5d08a" stroke-width="10" stroke-linecap="round"/>
      <path d="M284 270L290 246L266 240" fill="none" stroke="#38d9c0" stroke-width="6"/>
      <circle cx="92" cy="222" r="11" fill="#f59e6c"/>
      <circle cx="438" cy="308" r="11" fill="#f59e6c"/>
      <circle cx="265" cy="265" r="12" fill="#38d9c0"/>
      <text x="108" y="196" text-anchor="middle" fill="#fcd5b8" font-size="25" font-family="Inter,sans-serif" font-weight="800">P(−2,3)</text>
      <text x="430" y="348" text-anchor="middle" fill="#fcd5b8" font-size="25" font-family="Inter,sans-serif" font-weight="800">Q(5,1)</text>
      <rect x="64" y="64" width="166" height="58" rx="12" fill="#0e2c28" stroke="#38d9c0" stroke-width="2.5"/>
      <text x="147" y="104" text-anchor="middle" fill="#5eead4" font-size="26" font-family="Inter,sans-serif" font-weight="800">R = ?</text>""",
        "seo_titles": [
            "Persamaan Garis Sumbu Tegak Lurus PQ | Latihan TKA Matematika SMA",
            "Trik Titik Tengah dan Gradien Tegak Lurus | UTBK-SNBT",
            "Garis Tegak Lurus Lewat Titik Tengah | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan persamaan garis sumbu yang tegak lurus dengan ruas PQ dan melalui titik tengahnya sebagai penguatan konsep TKA Matematika SMA. Gunakan rata-rata koordinat dan trik tukar koefisien bebas pecahan sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Cari titik tengah R dulu, lalu balik pecahan DAN tanda gradiennya! Coba dalam 12 detik.",
        "seo_tags": "garis sumbu tegak lurus, titik tengah ruas garis, gradien tegak lurus, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-23",
        "num": "23",
        "sub_src": "Soal Latihan - 2",
        "page": "85",
        "h1": "Segitiga Sama Kaki<br>Cari Garis BC",
        "thumb_sub": "Triple 6-8-10 Kilat!",
        "vo": [
            "Segitiga A B C punya titik A di minus enam koma nol, B di sumbu eks, dan C di sumbu ye. Kalau panjang A B sama dengan A C sama dengan sepuluh, apa persamaan garis B C dalam dua belas detik?",
            "Karena A di minus enam koma nol dan B di sumbu eks dengan jarak sepuluh, geser kanan sepuluh langkah. Ketemu B empat koma nol.",
            "Lanjut cari titik C di sumbu ye! Sisi miringnya sepuluh dan jarak A ke nol itu enam. Pakai triple Pythagoras enam, delapan, sepuluh, ketemu C nol koma delapan.",
            "Nah, garis B C memotong sumbu eks di empat dan sumbu ye di delapan. Pakai rumus cepat potong sumbu, jadinya delapan eks tambah empat ye sama dengan tiga puluh dua.",
            "Bagi empat biar ramping jadi dua eks tambah ye sama dengan delapan. Pindahin delapan ke kiri, ketemu ye tambah dua eks kurang delapan sama dengan nol.",
            "Jawabannya D. Trik kilatnya, titik potong sumbu langsung kali silang koefisien, jangan sampai ketuker kayak opsi A.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga ABC dengan A(-6,0), B(4,0), dan C(0,8) pada bidang koordinat">
        <path class="axis" d="M46 316H468m-13-7 13 7-13 7M270 380V34m-7 13 7-13 7 13"/>
        <text x="454" y="352" class="axis-label" font-size="25">x</text>
        <text x="286" y="54" class="axis-label" font-size="25">y</text>
        <path class="line-copper" d="M90 316L270 76"/>
        <path class="line-copper" d="M90 316L390 316"/>
        <g id="hl-bc">
          <path class="line-sand" d="M270 76L390 316"/>
          <text x="348" y="182" class="sand" font-size="24">BC</text>
        </g>
        <path d="M248 316V294H270" fill="none" stroke="#a89682" stroke-width="3.5"/>
        <circle cx="90" cy="316" r="9" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <g id="hl-b">
          <circle cx="390" cy="316" r="10" fill="#38d9c0" stroke="#18120e" stroke-width="2.5"/>
          <text x="390" y="358" text-anchor="middle" class="patina" font-size="23">B(4, 0)</text>
        </g>
        <g id="hl-c">
          <circle cx="270" cy="76" r="10" fill="#38d9c0" stroke="#18120e" stroke-width="2.5"/>
          <text x="252" y="66" text-anchor="end" class="patina" font-size="23">C(0, 8)</text>
        </g>
        <text x="90" y="358" text-anchor="middle" class="copper" font-size="22">A(−6, 0)</text>
        <text x="160" y="186" class="copper" font-size="23">10</text>
        <text x="180" y="302" text-anchor="middle" class="copper" font-size="21">6</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#211711" stroke="#7c4224" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="copper" font-size="24">DATA SEGITIGA</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#7c4224" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#fcd5b8" font-size="24">A(−6, 0)</text>
        <text x="652" y="218" text-anchor="middle" fill="#5eead4" font-size="24">B ∈ sb. x · C ∈ sb. y</text>
        <text x="652" y="268" text-anchor="middle" fill="#fde68a" font-size="24">AB = AC = 10</text>
        <rect x="536" y="300" width="232" height="50" rx="10" fill="#2b2111" stroke="#f5d08a" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="sand" font-size="23">Garis BC = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis <em>BC</em>?",
            "Tentukan koordinat <em>B</em>",
            "<span class=\"smart-badge\">TRIPLE</span> Cari titik <em>C</em>",
            "Rumus potong sumbu",
            "Sederhanakan &amp; susun",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="2y + x - 4 = 0"></span></li>
          <li><b>B</b><span data-math="2y + x + 4 = 0"></span></li>
          <li><b>C</b><span data-math="y + x - 4 = 0"></span></li>
          <li><b>D</b><span data-math="y + 2x - 8 = 0"></span></li>
          <li><b>E</b><span data-math="y - 2x - 8 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm" data-math="A(-6, 0),\\; AB = 10"></div>
          <div class="formula lg patina" id="s1-b" data-math="B(-6 + 10,\\; 0) = (4, 0)"></div>
        </section>
        <section class="step">
          <div class="tip-pill sand">TRIPLE PYTHAGORAS: 6 – 8 – 10!</div>
          <div class="formula sm" data-math="OC = \\sqrt{10^2 - 6^2} = 8"></div>
          <div class="formula lg patina" id="s2-c" data-math="C(0, 8)"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI A: JANGAN TUKAR KOEFISIEN!</div>
          <div class="formula sm" data-math="\\text{Potong } (4, 0) \\text{ dan } (0, 8)"></div>
          <div class="formula md sand" id="s3-eq" data-math="8x + 4y = 32"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="8x + 4y = 32 \\quad (\\div 4)"></div>
          <div class="formula md patina" id="s4-fin" data-math="y + 2x - 8 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="y + 2x - 8 = 0"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Garis lewat <span data-math="(a,0)"></span> dan <span data-math="(0,b)"></span> langsung tulis <span data-math="bx + ay = ab"></span>!</div>
        </section>""",
        "cues": [
            (1, "ketemu", "M.show('#s1-b', cue(1, 'ketemu'), starts[2]); drawPath('#hl-b', cue(1, 'ketemu'), starts[6]);"),
            (2, "ketemu", "M.show('#s2-c', cue(2, 'ketemu'), starts[3]); drawPath('#hl-c', cue(2, 'ketemu'), starts[6]);"),
            (3, "jadinya", "M.show('#s3-eq', cue(3, 'jadinya'), starts[4]); drawPath('#hl-bc', cue(3, 'jadinya'), starts[6]);"),
            (4, "ramping", "M.show('#s4-fin', cue(4, 'ramping'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(geser|ketemu|triple|pythagoras|jadinya|ramping|pindahin|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M62 316H468M274 358V48" stroke="#a89682" stroke-width="4.5" fill="none" stroke-linecap="round"/>
      <path d="M104 316L274 78L390 316Z" fill="rgba(234,124,65,0.14)" stroke="#ea7c41" stroke-width="9" stroke-linejoin="round"/>
      <path d="M274 78L390 316" stroke="#f5d08a" stroke-width="10" stroke-linecap="round"/>
      <circle cx="104" cy="316" r="10" fill="#f59e6c"/>
      <circle cx="390" cy="316" r="10" fill="#38d9c0"/>
      <circle cx="274" cy="78" r="10" fill="#38d9c0"/>
      <text x="114" y="358" text-anchor="middle" fill="#fcd5b8" font-size="25" font-family="Inter,sans-serif" font-weight="800">A(−6,0)</text>
      <text x="396" y="358" text-anchor="middle" fill="#5eead4" font-size="25" font-family="Inter,sans-serif" font-weight="800">B</text>
      <text x="294" y="86" fill="#5eead4" font-size="25" font-family="Inter,sans-serif" font-weight="800">C</text>
      <rect x="64" y="64" width="166" height="58" rx="12" fill="#2b2111" stroke="#f5d08a" stroke-width="2.5"/>
      <text x="147" y="104" text-anchor="middle" fill="#fde68a" font-size="26" font-family="Inter,sans-serif" font-weight="800">6-8-10!</text>""",
        "seo_titles": [
            "Persamaan Garis BC pada Segitiga Sama Kaki | TKA Matematika SMA",
            "Triple Pythagoras dan Rumus Potong Sumbu | UTBK-SNBT",
            "Trik Cepat Garis Lewat Dua Sumbu Koordinat | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan persamaan garis BC pada segitiga sama kaki ABC di bidang koordinat menggunakan triple Pythagoras sebagai penguatan konsep TKA Matematika SMA. Gunakan rumus cepat garis potong sumbu bx + ay = ab sebagai bekal Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Pakai triple 6-8-10 dan rumus potong sumbu! Hati-hati koefisien x dan y jangan ketuker. Jawab dalam 12 detik.",
        "seo_tags": "persamaan garis segitiga sama kaki, triple pythagoras koordinat, rumus potong sumbu, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-24",
        "num": "24",
        "sub_src": "Soal Latihan - 2",
        "page": "85",
        "h1": "Garis Tinggi AD<br>Pada Segitiga",
        "thumb_sub": "Cepat Pakai Sifat ⊥!",
        "vo": [
            "Segitiga A B C punya titik sudut A satu koma sepuluh, B lima koma dua, dan C sembilan koma enam. Bisa cari persamaan garis tinggi A D dalam dua belas detik?",
            "Ingat definisinya dulu! Garis tinggi A D itu ditarik dari titik A dan tegak lurus ke sisi depannya, yaitu garis B C.",
            "Hitung gradien B C. Enam kurang dua dibagi sembilan kurang lima, dapat empat per empat, hasilnya satu.",
            "Karena tegak lurus, gradien A D itu minus satu! Langsung tulis eks tambah ye sama dengan ce.",
            "Masukin titik A satu koma sepuluh. Satu tambah sepuluh sama dengan sebelas, lalu pindah ke kiri jadi eks tambah ye kurang sebelas sama dengan nol.",
            "Jawabannya B. Trik kilatnya, jangan kejebak opsi A yang plus sebelas, selalu cek tanda saat pindah ruas.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga ABC dengan garis tinggi AD tegak lurus sisi BC">
        <path d="M122 62L250 318L378 190Z" fill="rgba(234,124,65,0.14)" stroke="#ea7c41" stroke-width="6.5" stroke-linejoin="round"/>
        <g id="hl-ad">
          <path class="line-sand" d="M122 62L314 254"/>
          <path class="chalk-patina" d="M301.3 241.3L314 228.5L326.7 241.3" pathLength="100"/>
          <text x="188" y="182" class="sand" font-size="25">AD</text>
        </g>
        <circle cx="122" cy="62" r="9" fill="#f5d08a" stroke="#18120e" stroke-width="2.5"/>
        <circle cx="250" cy="318" r="9" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <circle cx="378" cy="190" r="9" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <circle cx="314" cy="254" r="8" fill="#38d9c0" stroke="#18120e" stroke-width="2.5"/>
        <text x="142" y="66" class="sand" font-size="23">A(1, 10)</text>
        <text x="242" y="358" text-anchor="middle" class="copper" font-size="23">B(5, 2)</text>
        <text x="394" y="186" class="copper" font-size="23">C(9, 6)</text>
        <text x="330" y="284" class="patina" font-size="24">D</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#211711" stroke="#7c4224" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="copper" font-size="24">GARIS TINGGI</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#7c4224" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#fde68a" font-size="24">Lewat A(1, 10)</text>
        <text x="652" y="220" text-anchor="middle" fill="#fcd5b8" font-size="24">B(5, 2) · C(9, 6)</text>
        <text x="652" y="270" text-anchor="middle" fill="#5eead4" font-size="24">Syarat: AD ⊥ BC</text>
        <rect x="536" y="300" width="232" height="50" rx="10" fill="#2b2111" stroke="#f5d08a" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="sand" font-size="23">Persamaan AD = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis tinggi <em>AD</em>?",
            "Pahami syarat garis tinggi",
            "Hitung gradien sisi <em>BC</em>",
            "Balik gradien ⊥",
            "Substitusi titik <em>A</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="x - y + 11 = 0"></span></li>
          <li><b>B</b><span data-math="x + y - 11 = 0"></span></li>
          <li><b>C</b><span data-math="x - y + 9 = 0"></span></li>
          <li><b>D</b><span data-math="x + y - 9 = 0"></span></li>
          <li><b>E</b><span data-math="2x - y + 8 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula md sand" id="s1-def" data-math="AD \\perp BC"></div>
          <p>Garis tinggi ditarik dari sudut <em>A</em> tegak lurus sisi depannya (<em>BC</em>).</p>
        </section>
        <section class="step">
          <div class="formula sm" data-math="m_{BC} = \\dfrac{6 - 2}{9 - 5} = \\dfrac{4}{4}"></div>
          <div class="formula lg copper" id="s2-m" data-math="m_{BC} = 1"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="m_{AD} = -1"></div>
          <div class="formula lg sand" id="s3-eq" data-math="x + y = c"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI A: +11 PINDAH JADI −11!</div>
          <div class="formula md" data-math="1 + 10 = 11 = c"></div>
          <div class="formula md patina" id="s4-fin" data-math="x + y - 11 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="x + y - 11 = 0"></div>
          <p id="answer-letter">Jawaban <b>B</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Garis tinggi selalu <span data-math="\\perp"></span> sisi depan — gradien <span data-math="-1"></span> langsung tulis <span data-math="x + y = c"></span>!</div>
        </section>""",
        "cues": [
            (1, "tegak", "M.show('#s1-def', cue(1, 'tegak'), starts[2]); drawPath('#hl-ad', cue(1, 'tegak'), starts[6]);"),
            (2, "hasilnya", "M.show('#s2-m', cue(2, 'hasilnya'), starts[3]);"),
            (3, "tulis", "M.show('#s3-eq', cue(3, 'tulis'), starts[4]);"),
            (4, "pindah", "M.show('#s4-fin', cue(4, 'pindah'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(tinggi|tegak|hasilnya|minus|tulis|sebelas|pindah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M116 74L258 342L432 198Z" fill="rgba(234,124,65,0.14)" stroke="#ea7c41" stroke-width="9" stroke-linejoin="round"/>
      <path d="M116 74L340 274" stroke="#f5d08a" stroke-width="10" stroke-linecap="round"/>
      <path d="M324 260L338 244L354 258" fill="none" stroke="#38d9c0" stroke-width="6"/>
      <circle cx="116" cy="74" r="11" fill="#f5d08a"/>
      <circle cx="258" cy="342" r="10" fill="#f59e6c"/>
      <circle cx="432" cy="198" r="10" fill="#f59e6c"/>
      <circle cx="340" cy="274" r="10" fill="#38d9c0"/>
      <text x="140" y="80" fill="#fde68a" font-size="27" font-family="Inter,sans-serif" font-weight="800">A(1,10)</text>
      <text x="366" y="302" fill="#5eead4" font-size="27" font-family="Inter,sans-serif" font-weight="800">D</text>
      <rect x="314" y="64" width="166" height="58" rx="12" fill="#0e2c28" stroke="#38d9c0" stroke-width="2.5"/>
      <text x="397" y="104" text-anchor="middle" fill="#5eead4" font-size="25" font-family="Inter,sans-serif" font-weight="800">AD ⊥ BC</text>""",
        "seo_titles": [
            "Persamaan Garis Tinggi AD pada Segitiga | Latihan TKA Matematika SMA",
            "Trik Cepat Garis Tinggi Tegak Lurus Sisi Depan | UTBK-SNBT",
            "Cari Persamaan Garis Tinggi Segitiga | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan persamaan garis tinggi AD dari titik sudut A ke sisi BC pada segitiga ABC sebagai penguatan konsep TKA Matematika SMA. Gunakan hubungan tegak lurus gradien m₁ · m₂ = −1 dan substitusi cepat sebagai bekal Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Garis tinggi itu tegak lurus sisi depannya, bukan garis berat! Coba cari AD dalam 12 detik.",
        "seo_tags": "garis tinggi segitiga, persamaan garis tegak lurus, gradien dua titik, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-25",
        "num": "25",
        "sub_src": "Soal Latihan - 2",
        "page": "85",
        "h1": "Matriks &amp;<br>Garis ⊥",
        "thumb_sub": "Jangan Pakai Invers!",
        "vo": [
            "Titik A adalah titik potong dua garis dari persamaan matriks ini. Jika garis el satu lewat A dan titik nol, cari garis el dua lewat dua koma dua yang tegak lurus el satu dalam dua belas detik.",
            "Jangan repot pakai invers matriks! Langsung baca jadi dua persamaan biasa: eks kurang dua ye sama dengan empat, dan tiga eks tambah dua ye sama dengan delapan.",
            "Jumlahkan langsung biar ye langsung hilang! Empat eks sama dengan dua belas, dapat eks tiga dan ye minus setengah. Jadi A tiga koma minus setengah.",
            "Sekarang cari gradien el satu lewat nol koma nol dan A. Minus setengah bagi tiga, hasilnya minus seperenam.",
            "Karena tegak lurus, balik dan ubah tanda jadi enam! Masukin titik dua koma dua ke rumus garis, dapat enam eks kurang sepuluh, lalu faktorin jadi dua kali tiga eks kurang lima.",
            "Jawabannya C. Trik kilatnya, waspada opsi A yang juga lewat dua koma dua tapi lupa balik tanda minus jadi plus.",
        ],
        "visual": """
      <div class="info-card col">
        <span class="info-tag">TITIK POTONG A</span>
        <div class="info-math lg" data-math="\\begin{pmatrix} 1 &amp; -2 \\\\ 3 &amp; 2 \\end{pmatrix}\\begin{pmatrix} x \\\\ y \\end{pmatrix} = \\begin{pmatrix} 4 \\\\ 8 \\end{pmatrix}"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill copper">ℓ₁ lewat O(0,0) &amp; A</span>
        <span class="cond-pill">ℓ₂ lewat B(2,2)</span>
        <span class="cond-pill patina">ℓ₂ ⊥ ℓ₁</span>
      </div>""",
        "headings": [
            "Persamaan garis ℓ<sub>2</sub>?",
            "<span class=\"smart-badge\">ANTI INVERS</span> Baca SPLDV",
            "Eliminasi cepat titik <em>A</em>",
            "Hitung gradien ℓ<sub>1</sub>",
            "Balik gradien &amp; susun ℓ<sub>2</sub>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="y = 14 - 6x"></span></li>
          <li><b>B</b><span data-math="y = 12 - 5x"></span></li>
          <li><b>C</b><span data-math="y = 2(3x - 5)"></span></li>
          <li><b>D</b><span data-math="y = 2(5 - 2x)"></span></li>
          <li><b>E</b><span data-math="y = 2(2x - 3)"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm copper" id="s1-sys" data-math="\\begin{cases} x - 2y = 4 \\\\ 3x + 2y = 8 \\end{cases}"></div>
          <p>Langsung jumlahkan — nggak perlu invers matriks!</p>
        </section>
        <section class="step">
          <div class="formula sm" data-math="4x = 12 \\;\\Longrightarrow\\; x = 3,\\; y = -\\dfrac{1}{2}"></div>
          <div class="formula lg patina" id="s2-a" data-math="A = \\left(3,\\; -\\dfrac{1}{2}\\right)"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="m_{l_1} = \\dfrac{-1/2 - 0}{3 - 0}"></div>
          <div class="formula lg copper" id="s3-m1" data-math="m_{l_1} = -\\dfrac{1}{6}"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI A: BALIK PECAHAN &amp; TANDA!</div>
          <div class="formula sm sand" data-math="m_{l_2} = 6 \\;\\Longrightarrow\\; y - 2 = 6(x - 2)"></div>
          <div class="formula md patina" id="s4-fin" data-math="y = 6x - 10 = 2(3x - 5)"></div>
        </section>
        <section class="step answer">
          <div class="formula md" data-math="y = 2(3x - 5)"></div>
          <p id="answer-letter">Jawaban <b>C</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Ubah matriks ke SPLDV lalu eliminasi — jauh lebih cepat dari rumus invers!</div>
        </section>""",
        "cues": [
            (1, "baca", "M.show('#s1-sys', cue(1, 'baca'), starts[2]);"),
            (2, "jadi", "M.show('#s2-a', cue(2, 'jadi'), starts[3]);"),
            (3, "hasilnya", "M.show('#s3-m1', cue(3, 'hasilnya'), starts[4]);"),
            (4, "faktorin", "M.show('#s4-fin', cue(4, 'faktorin'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(invers|baca|jumlahkan|hilang|ketemu|hasilnya|balik|faktorin|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="46" y="64" width="448" height="148" rx="18" fill="#211711" stroke="#ea7c41" stroke-width="3"/>
      <path d="M98 92H84V186H98M226 92H240V186H226" fill="none" stroke="#fef7ee" stroke-width="4.5" stroke-linecap="round"/>
      <text x="126" y="128" text-anchor="middle" fill="#fef7ee" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="192" y="128" text-anchor="middle" fill="#fef7ee" font-size="36" font-family="Inter,sans-serif" font-weight="800">−2</text>
      <text x="126" y="176" text-anchor="middle" fill="#fef7ee" font-size="36" font-family="Inter,sans-serif" font-weight="800">3</text>
      <text x="192" y="176" text-anchor="middle" fill="#fef7ee" font-size="36" font-family="Inter,sans-serif" font-weight="800">2</text>
      <path d="M268 92H256V186H268M308 92H320V186H308" fill="none" stroke="#f5d08a" stroke-width="4.5" stroke-linecap="round"/>
      <text x="288" y="126" text-anchor="middle" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">x</text>
      <text x="288" y="174" text-anchor="middle" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">y</text>
      <text x="348" y="152" text-anchor="middle" fill="#fef7ee" font-size="38" font-family="Inter,sans-serif" font-weight="800">=</text>
      <path d="M388 92H376V186H388M430 92H442V186H430" fill="none" stroke="#38d9c0" stroke-width="4.5" stroke-linecap="round"/>
      <text x="409" y="128" text-anchor="middle" fill="#5eead4" font-size="36" font-family="Inter,sans-serif" font-weight="800">4</text>
      <text x="409" y="176" text-anchor="middle" fill="#5eead4" font-size="36" font-family="Inter,sans-serif" font-weight="800">8</text>
      <text x="270" y="262" text-anchor="middle" fill="#5eead4" font-size="31" font-family="Inter,sans-serif" font-weight="800">ℓ₂ ⊥ OA · lewat B(2, 2)</text>
      <rect x="102" y="294" width="336" height="58" rx="12" fill="#2b2111" stroke="#f5d08a" stroke-width="2.5"/>
      <text x="270" y="334" text-anchor="middle" fill="#fde68a" font-size="28" font-family="Inter,sans-serif" font-weight="800">Anti Invers!</text>""",
        "seo_titles": [
            "Persamaan Matriks dan Garis Tegak Lurus | Latihan TKA Matematika SMA",
            "Trik Anti Invers Matriks ke Garis Tegak Lurus | UTBK-SNBT",
            "Soal Gabungan Matriks dan Persamaan Garis | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menemukan titik potong dari persamaan matriks 2x2 lalu menyusun garis tegak lurus tanpa menggunakan invers matriks sebagai penguatan konsep TKA Matematika SMA. Gunakan eliminasi SPLDV dan kebalikan negatif gradien sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak usah pakai invers matriks! Langsung jumlahkan SPLDV-nya. Waspada jebakan opsi A!",
        "seo_tags": "persamaan matriks dan garis, garis tegak lurus, eliminasi SPLDV matriks, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-26",
        "num": "26",
        "sub_src": "Soal Latihan - 2",
        "page": "85",
        "h1": "Determinan &amp;<br>Garis Sejajar",
        "thumb_sub": "Kali Silang 2×2 Aja!",
        "vo": [
            "Garis ge dan ha ditulis pakai determinan ini. Mereka berpotongan di A, titik B ada di ge, dan C ada di ha. Cari garis ka lewat A yang sejajar B C dalam dua belas detik.",
            "Buka determinannya pakai kali silang diagonal! Garis ge jadi ye kurang eks sama dengan nol alias ye sama dengan eks. Garis ha jadi eks tambah ye sama dengan satu.",
            "Titik potong A tinggal dibagi dua, dapat setengah koma setengah. Masukin B ke ge berarti pe satu, dan C ke ha berarti qi minus satu.",
            "Hitung gradien B C. Minus satu kurang satu dibagi dua kurang satu, hasilnya minus dua.",
            "Karena sejajar, gradien ka juga minus dua. Masukin titik A setengah koma setengah. Hati-hati tanda ya, minus dua kali minus setengah itu plus satu! Tambah setengah jadi satu setengah.",
            "Jawabannya E. Trik kilatnya, awas jebakan opsi C yang lupa tanda plus satu saat kali minus ketemu minus.",
        ],
        "visual": """
      <div class="info-card compact">
        <span class="info-tag">GARIS g</span>
        <div class="info-math sm" data-math="\\det\\begin{pmatrix} y &amp; x \\\\ 1 &amp; 1 \\end{pmatrix} = 0"></div>
      </div>
      <div class="info-card compact patina-b">
        <span class="info-tag patina">GARIS h</span>
        <div class="info-math sm" data-math="\\det\\begin{pmatrix} x+y &amp; 1 \\\\ 1 &amp; 1 \\end{pmatrix} = 0"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill copper">A = g ∩ h</span>
        <span class="cond-pill patina">B(p,1) ∈ g · C(2,q) ∈ h</span>
        <span class="cond-pill">k // BC lewat A</span>
      </div>""",
        "headings": [
            "Persamaan garis <em>k</em>?",
            "Buka determinan 2×2",
            "Cari titik <em>A, B, C</em>",
            "Hitung gradien <em>BC</em>",
            "Susun garis <em>k</em> lewat <em>A</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options frac" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="y = 2x - 1\\frac{1}{2}"></span></li>
          <li><b>B</b><span data-math="y = 2x + \\frac{1}{2}"></span></li>
          <li><b>C</b><span data-math="y = -2x - 1\\frac{1}{2}"></span></li>
          <li><b>D</b><span data-math="y = -2x + \\frac{1}{2}"></span></li>
          <li><b>E</b><span data-math="y = -2x + 1\\frac{1}{2}"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm copper" id="s1-gh" data-math="g:\\; y = x \\qquad h:\\; x + y = 1"></div>
          <p>Determinan 2×2: diagonal utama dikurang diagonal samping.</p>
        </section>
        <section class="step">
          <div class="formula sm sand" data-math="A\\left(\\tfrac{1}{2},\\; \\tfrac{1}{2}\\right)"></div>
          <div class="formula sm patina" id="s2-bc" data-math="B(1,\\, 1) \\qquad C(2,\\, -1)"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="m_{BC} = \\dfrac{-1 - 1}{2 - 1}"></div>
          <div class="formula xl copper" id="s3-m" data-math="m_{BC} = -2"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: −2(−½) = +1, BUKAN −1!</div>
          <div class="formula sm" data-math="y - \\tfrac{1}{2} = -2\\left(x - \\tfrac{1}{2}\\right)"></div>
          <div class="formula md patina" id="s4-fin" data-math="y = -2x + 1\\frac{1}{2}"></div>
        </section>
        <section class="step answer">
          <div class="formula md" data-math="y = -2x + 1\\frac{1}{2}"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Buka determinan dulu, lalu teliti tanda saat <span data-math="-2(-\\tfrac{1}{2}) = +1"></span>!</div>
        </section>""",
        "cues": [
            (1, "silang", "M.show('#s1-gh', cue(1, 'silang'), starts[2]);"),
            (2, "berarti", "M.show('#s2-bc', cue(2, 'berarti'), starts[3]);"),
            (3, "hasilnya", "M.show('#s3-m', cue(3, 'hasilnya'), starts[4]);"),
            (4, "tambah", "M.show('#s4-fin', cue(4, 'tambah'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(determinannya|silang|setengah|berarti|hasilnya|sejajar|tambah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="46" y="64" width="448" height="84" rx="14" fill="#211711" stroke="#ea7c41" stroke-width="3"/>
      <text x="270" y="118" text-anchor="middle" fill="#fcd5b8" font-size="31" font-family="Inter,sans-serif" font-weight="800">g: det(y, x; 1, 1) = 0</text>
      <rect x="46" y="168" width="448" height="84" rx="14" fill="#0e2c28" stroke="#38d9c0" stroke-width="3"/>
      <text x="270" y="222" text-anchor="middle" fill="#99f6e4" font-size="31" font-family="Inter,sans-serif" font-weight="800">h: det(x+y, 1; 1, 1) = 0</text>
      <rect x="92" y="286" width="356" height="62" rx="12" fill="#2b2111" stroke="#f5d08a" stroke-width="2.5"/>
      <text x="180" y="328" text-anchor="end" fill="#fde68a" font-size="29" font-family="Inter,sans-serif" font-weight="800">k</text>
      <line x1="196" y1="305" x2="189" y2="331" stroke="#fde68a" stroke-width="4" stroke-linecap="round"/>
      <line x1="206" y1="305" x2="199" y2="331" stroke="#fde68a" stroke-width="4" stroke-linecap="round"/>
      <text x="218" y="328" text-anchor="start" fill="#fde68a" font-size="29" font-family="Inter,sans-serif" font-weight="800">BC lewat A</text>""",
        "seo_titles": [
            "Persamaan Garis dari Determinan 2x2 | Latihan TKA Matematika SMA",
            "Trik Cepat Garis Sejajar dari Determinan | UTBK-SNBT",
            "Soal Determinan Matriks dan Garis Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan mengubah persamaan garis berbentuk determinan 2x2 menjadi persamaan linear lalu mencari garis sejajar sebagai penguatan konsep TKA Matematika SMA. Gunakan perkalian silang determinan dan ketelitian tanda pecahan sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Determinan 2×2 tinggal kali silang! Awas tanda −2(−½) jadi +1. Coba jawab dalam 12 detik.",
        "seo_tags": "determinan persamaan garis, garis sejajar determinan, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-27",
        "num": "27",
        "sub_src": "Soal Latihan - 3",
        "page": "86",
        "h1": "Jarak Titik &amp;<br>Garis y = 7",
        "thumb_sub": "Triple 3-4-5 Tanpa Kuadrat!",
        "vo": [
            "Titik mana aja yang berjarak lima dari tiga koma dua, sekaligus berjarak satu dari garis ye sama dengan tujuh? Jawab dalam dua belas detik.",
            "Mulai dari syarat paling gampang! Berjarak satu dari garis ye sama dengan tujuh artinya ada dua kandidat: ye sama dengan delapan atau ye sama dengan enam.",
            "Cek jarak vertikal ke titik tiga koma dua. Kalau ye delapan, jarak vertikalnya sudah enam, lebih dari lima! Otomatis gugur!",
            "Kalau ye enam, jarak vertikalnya empat. Karena miringnya lima, pakai triple Pythagoras tiga, empat, lima, jarak mendatarnya pasti tiga.",
            "Dari eks sama dengan tiga, geser kiri tiga jadi nol dan kanan tiga jadi enam. Ketemu nol koma enam dan enam koma enam.",
            "Jawabannya D. Trik kilatnya di pilihan ganda, cukup cek opsi mana yang kedua titiknya berordinat ye sama dengan enam!",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Lingkaran berpusat di (3,2) berjari-jari 5 berpotongan dengan garis y=6">
        <path class="axis" d="M62 292H458m-13-7 13 7-13 7M150 384V34m-7 13 7-13 7 13"/>
        <text x="444" y="326" class="axis-label" font-size="25">x</text>
        <text x="166" y="54" class="axis-label" font-size="25">y</text>
        <circle cx="228" cy="240" r="130" fill="rgba(234,124,65,0.10)" stroke="#ea7c41" stroke-width="5" stroke-dasharray="10 7"/>
        <line x1="74" y1="110" x2="438" y2="110" stroke="#f59e6c" stroke-width="5"/>
        <text x="76" y="102" class="copper" font-size="22">y = 7</text>
        <g id="hl-lines">
          <line x1="74" y1="84" x2="438" y2="84" stroke="#fb7185" stroke-width="4" stroke-dasharray="8 7"/>
          <text x="436" y="74" text-anchor="end" class="rose" font-size="21">y = 8 ✕</text>
          <line x1="74" y1="136" x2="438" y2="136" stroke="#38d9c0" stroke-width="5"/>
          <text x="436" y="162" text-anchor="end" class="patina" font-size="22">y = 6 ✓</text>
        </g>
        <g id="hl-tri">
          <path class="chalk-sand" d="M228 240L228 136L306 136L228 240" pathLength="100"/>
          <text x="214" y="198" text-anchor="end" class="sand" font-size="21">4</text>
          <text x="268" y="128" text-anchor="middle" class="sand" font-size="21">3</text>
          <text x="284" y="200" class="sand" font-size="21">5</text>
        </g>
        <circle cx="228" cy="240" r="8" fill="#f59e6c" stroke="#18120e" stroke-width="2.5"/>
        <text x="228" y="274" text-anchor="middle" class="copper" font-size="22">(3, 2)</text>
        <g id="hl-pts">
          <circle cx="150" cy="136" r="10" fill="#f5d08a" stroke="#18120e" stroke-width="2.5"/>
          <circle cx="306" cy="136" r="10" fill="#f5d08a" stroke="#18120e" stroke-width="2.5"/>
          <text x="136" y="168" text-anchor="end" class="sand" font-size="21">(0,6)</text>
          <text x="314" y="170" text-anchor="middle" class="sand" font-size="21">(6,6)</text>
        </g>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#211711" stroke="#7c4224" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="copper" font-size="24">SYARAT TITIK</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#7c4224" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#fcd5b8" font-size="24">Jarak ke (3, 2) = 5</text>
        <text x="652" y="220" text-anchor="middle" fill="#5eead4" font-size="24">Jarak ke y = 7 adalah 1</text>
        <rect x="536" y="294" width="232" height="54" rx="10" fill="#2b2111" stroke="#f5d08a" stroke-width="2"/>
        <text x="652" y="331" text-anchor="middle" class="sand" font-size="23">Koordinat = ?</text>
      </svg>""",
        "headings": [
            "Titik mana yang memenuhi?",
            "Syarat jarak ke <em>y</em> = 7",
            "Eliminasi <em>y</em> = 8",
            "<span class=\"smart-badge\">TRIPLE</span> Pakai 3–4–5",
            "Geser kiri &amp; kanan",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="(7, -1) \\text{ dan } (7, 5)"></span></li>
          <li><b>B</b><span data-math="(8, 2) \\text{ dan } (0, -2)"></span></li>
          <li><b>C</b><span data-math="(6, -2) \\text{ dan } (6, 6)"></span></li>
          <li><b>D</b><span data-math="(0, 6) \\text{ dan } (6, 6)"></span></li>
          <li><b>E</b><span data-math="(-2, 2) \\text{ dan } (8, 2)"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm" data-math="|y - 7| = 1"></div>
          <div class="formula lg patina" id="s1-y" data-math="y = 8 \\;\\text{ atau }\\; y = 6"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="y = 8 \\;\\Longrightarrow\\; |\\Delta y| = |8 - 2| = 6"></div>
          <div class="formula lg rose" id="s2-drop" data-math="6 &gt; 5 \\;(\\text{Gugur!})"></div>
        </section>
        <section class="step">
          <div class="tip-pill sand">TRIPLE PYTHAGORAS: 3 – 4 – 5!</div>
          <div class="formula sm" data-math="y = 6 \\;\\Longrightarrow\\; |\\Delta y| = 4,\\; r = 5"></div>
          <div class="formula lg sand" id="s3-dx" data-math="|\\Delta x| = 3"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="x = 3 \\pm 3 \\;\\Longrightarrow\\; x = 0,\\; x = 6"></div>
          <div class="formula md patina" id="s4-pts" data-math="(0, 6) \\text{ dan } (6, 6)"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="(0, 6) \\text{ dan } (6, 6)"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Di pilihan ganda, cukup cari opsi yang kedua titiknya punya <span data-math="y = 6"></span>!</div>
        </section>""",
        "cues": [
            (1, "kandidat", "M.show('#s1-y', cue(1, 'kandidat'), starts[2]); drawPath('#hl-lines', cue(1, 'kandidat'), starts[6]);"),
            (2, "gugur", "M.show('#s2-drop', cue(2, 'gugur'), starts[3]);"),
            (3, "pasti", "M.show('#s3-dx', cue(3, 'pasti'), starts[4]); drawPath('#hl-tri', cue(3, 'triple'), starts[6]);"),
            (4, "ketemu", "M.show('#s4-pts', cue(4, 'ketemu'), starts[5]); drawPath('#hl-pts', cue(4, 'ketemu'), starts[6]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(kandidat|vertikalnya|gugur|triple|pasti|geser|ketemu|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <circle cx="238" cy="246" r="126" fill="rgba(234,124,65,0.12)" stroke="#ea7c41" stroke-width="5.5" stroke-dasharray="12 8"/>
      <line x1="62" y1="118" x2="478" y2="118" stroke="#f59e6c" stroke-width="6"/>
      <line x1="62" y1="146" x2="478" y2="146" stroke="#38d9c0" stroke-width="6"/>
      <circle cx="238" cy="246" r="9" fill="#f59e6c"/>
      <circle cx="162" cy="146" r="11" fill="#f5d08a"/>
      <circle cx="314" cy="146" r="11" fill="#f5d08a"/>
      <text x="238" y="286" text-anchor="middle" fill="#fcd5b8" font-size="25" font-family="Inter,sans-serif" font-weight="800">(3, 2)</text>
      <text x="434" y="108" text-anchor="middle" fill="#f59e6c" font-size="24" font-family="Inter,sans-serif" font-weight="800">y = 7</text>
      <text x="434" y="176" text-anchor="middle" fill="#5eead4" font-size="24" font-family="Inter,sans-serif" font-weight="800">y = 6</text>
      <rect x="64" y="294" width="166" height="58" rx="12" fill="#2b2111" stroke="#f5d08a" stroke-width="2.5"/>
      <text x="147" y="334" text-anchor="middle" fill="#fde68a" font-size="26" font-family="Inter,sans-serif" font-weight="800">3-4-5!</text>""",
        "seo_titles": [
            "Cari Titik Berjarak 5 dari (3,2) dan 1 dari y=7 | TKA Matematika SMA",
            "Trik Triple 3-4-5 Tanpa Persamaan Kuadrat | UTBK-SNBT",
            "Jarak Titik ke Titik dan Garis Mendatar | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan koordinat titik yang berjarak tertentu dari sebuah titik dan garis mendatar y = 7 tanpa membuka persamaan kuadrat sebagai penguatan konsep TKA Matematika SMA. Gunakan analisis jarak vertikal dan triple Pythagoras 3-4-5 sebagai bekal Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak usah kuadratin persamaan lingkaran! Pakai logika y = 6 dan triple 3-4-5. Jawab dalam 12 detik.",
        "seo_tags": "jarak titik ke garis, triple pythagoras 3 4 5, koordinat kartesius, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-28",
        "num": "28",
        "sub_src": "Soal Latihan - 3",
        "page": "86",
        "h1": "Jenis Segitiga<br>Tanpa Hitung Titik",
        "thumb_sub": "Cukup Intip Gradien!",
        "vo": [
            "Garis eks kurang dua ye tambah tujuh sama dengan nol, dua eks tambah lima ye kurang enam sama dengan nol, dan sumbu eks membentuk segitiga apa? Jawab dalam dua belas detik.",
            "Jangan capek nyari titik potong pecahan! Cukup intip sudut alasnya pakai gradien karena alasnya ada di sumbu eks.",
            "Garis pertama punya gradien setengah. Karena kurang dari satu, sudut alas kirinya pasti kurang dari empat puluh lima derajat.",
            "Garis kedua punya gradien minus dua per lima. Besar miringnya dua per lima, juga kurang dari satu, jadi sudut alas kanannya kurang dari empat puluh lima derajat.",
            "Jumlah dua sudut alas kurang dari sembilan puluh derajat. Artinya sudut puncaknya pasti lebih dari sembilan puluh derajat, alias segitiga tumpul!",
            "Jawabannya A. Trik kilatnya, kalau dua garis di atas sumbu eks sama-sama landai di bawah satu, sudut puncaknya pasti tumpul!",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga tumpul yang dibentuk dua garis landai dan sumbu x">
        <path class="axis" d="M46 290H468m-13-7 13 7-13 7M318 364V54m-7 13 7-13 7 13"/>
        <text x="454" y="326" class="axis-label" font-size="25">x</text>
        <text x="334" y="74" class="axis-label" font-size="25">y</text>
        <path d="M80 290L420 290L231.1 214.4Z" fill="rgba(234,124,65,0.16)"/>
        <path class="line-copper" d="M80 290L318 171"/>
        <path class="line-patina" d="M148 181.2L420 290"/>
        <g id="hl-alpha">
          <path class="chalk-sand" d="M126 290A46 46 0 0 0 121.1 269.4" pathLength="100"/>
          <text x="134" y="280" class="sand" font-size="19">&lt;45°</text>
        </g>
        <g id="hl-beta">
          <path class="chalk-sand" d="M374 290A46 46 0 0 1 377.3 272.9" pathLength="100"/>
          <text x="366" y="280" text-anchor="end" class="sand" font-size="19">&lt;45°</text>
        </g>
        <g id="hl-gamma">
          <path class="chalk-rose" d="M198.9 230.5A36 36 0 0 0 264.5 227.8" pathLength="100"/>
          <text x="231" y="256" text-anchor="middle" class="rose" font-size="21">&gt;90°</text>
        </g>
        <text x="72" y="326" class="copper" font-size="21">g₁</text>
        <text x="412" y="326" text-anchor="end" class="patina" font-size="21">g₂</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#211711" stroke="#7c4224" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="copper" font-size="24">TIGA GARIS</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#7c4224" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#fcd5b8" font-size="23">x − 2y + 7 = 0</text>
        <text x="652" y="218" text-anchor="middle" fill="#5eead4" font-size="23">2x + 5y − 6 = 0</text>
        <text x="652" y="266" text-anchor="middle" fill="#e2d5c5" font-size="23">dan sumbu x</text>
        <rect x="536" y="298" width="232" height="50" rx="10" fill="#2b2111" stroke="#f5d08a" stroke-width="2"/>
        <text x="652" y="333" text-anchor="middle" class="sand" font-size="23">Jenis segitiga?</text>
      </svg>""",
        "headings": [
            "Segitiga apa yang terbentuk?",
            "<span class=\"smart-badge\">ANTI RIBET</span> Intip gradien",
            "Cek sudut alas kiri",
            "Cek sudut alas kanan",
            "Hitung sudut puncak",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span>segitiga tumpul</span></li>
          <li><b>B</b><span>segitiga lancip</span></li>
          <li><b>C</b><span>segitiga siku-siku</span></li>
          <li><b>D</b><span>segitiga sama kaki</span></li>
          <li><b>E</b><span>segitiga sama sisi</span></li>
        </ul>
        <section class="step">
          <div class="formula sm sand" id="s1-idea" data-math="|m| &lt; 1 \\;\\Longleftrightarrow\\; \\theta &lt; 45^\\circ"></div>
          <p>Alas ada di sumbu <em>x</em> — nggak perlu cari titik potong!</p>
        </section>
        <section class="step">
          <div class="formula sm copper" data-math="g_1:\\; x - 2y + 7 = 0 \\;\\Longrightarrow\\; m_1 = \\dfrac{1}{2}"></div>
          <div class="formula lg sand" id="s2-a" data-math="\\dfrac{1}{2} &lt; 1 \\;\\Longrightarrow\\; \\alpha &lt; 45^\\circ"></div>
        </section>
        <section class="step">
          <div class="formula sm patina" data-math="g_2:\\; 2x + 5y - 6 = 0 \\;\\Longrightarrow\\; m_2 = -\\dfrac{2}{5}"></div>
          <div class="formula lg sand" id="s3-b" data-math="\\left|-\\dfrac{2}{5}\\right| &lt; 1 \\;\\Longrightarrow\\; \\beta &lt; 45^\\circ"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="\\alpha + \\beta &lt; 90^\\circ"></div>
          <div class="formula lg rose" id="s4-top" data-math="\\gamma = 180^\\circ - (\\alpha + \\beta) &gt; 90^\\circ"></div>
        </section>
        <section class="step answer">
          <div class="formula md">Segitiga Tumpul</div>
          <p id="answer-letter">Jawaban <b>A</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Dua garis di atas sumbu <span data-math="x"></span> sama-sama landai (<span data-math="|m| &lt; 1"></span>) → sudut puncak pasti tumpul!</div>
        </section>""",
        "cues": [
            (1, "intip", "M.show('#s1-idea', cue(1, 'intip'), starts[2]);"),
            (2, "kurang", "M.show('#s2-a', cue(2, 'kurang'), starts[3]); drawPath('#hl-alpha', cue(2, 'sudut'), starts[6]);"),
            (3, "kanannya", "M.show('#s3-b', cue(3, 'kanannya'), starts[4]); drawPath('#hl-beta', cue(3, 'kanannya'), starts[6]);"),
            (4, "puncaknya", "M.show('#s4-top', cue(4, 'puncaknya'), starts[5]); drawPath('#hl-gamma', cue(4, 'puncaknya'), starts[6]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(intip|gradien|setengah|kurang|kanannya|puncaknya|tumpul|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M56 292H484" stroke="#a89682" stroke-width="5" stroke-linecap="round"/>
      <path d="M84 292L454 292L252 192Z" fill="rgba(234,124,65,0.18)"/>
      <path d="M84 292L322 157" stroke="#ea7c41" stroke-width="9" stroke-linecap="round"/>
      <path d="M174 154L454 292" stroke="#38d9c0" stroke-width="9" stroke-linecap="round"/>
      <path d="M214 211A42 42 0 0 0 288 210" fill="none" stroke="#fb7185" stroke-width="7"/>
      <text x="252" y="264" text-anchor="middle" fill="#fda4af" font-size="27" font-family="Inter,sans-serif" font-weight="800">&gt; 90°</text>
      <rect x="64" y="64" width="218" height="58" rx="12" fill="#2b2111" stroke="#f5d08a" stroke-width="2.5"/>
      <text x="173" y="104" text-anchor="middle" fill="#fde68a" font-size="26" font-family="Inter,sans-serif" font-weight="800">|m| &lt; 1 → ?</text>""",
        "seo_titles": [
            "Tentukan Jenis Segitiga dari Tiga Garis | Latihan TKA Matematika SMA",
            "Trik Gradien Kurang dari 1 Tanpa Titik Potong | UTBK-SNBT",
            "Cek Sudut Segitiga Lewat Kemiringan Garis | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan jenis segitiga yang dibentuk oleh dua garis lurus dan sumbu x tanpa menghitung titik potong pecahan sebagai penguatan konsep TKA Matematika SMA. Gunakan perbandingan gradien terhadap 1 dan sudut 45 derajat sebagai bekal Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Stop cari titik potong pecahan! Dua garis landai (|m| < 1) di atas sumbu x langsung ketahuan jenisnya.",
        "seo_tags": "jenis segitiga dari garis, gradien sudut 45 derajat, segitiga tumpul koordinat, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item in LESSONS:
        slug = item["slug"]
        ldir = BAB_DIR / slug
        adir = ldir / "audio"
        adir.mkdir(parents=True, exist_ok=True)

        # Verify cues verbatim against vo lines
        for li, tok, _ in item["cues"]:
            assert_cue(item["vo"], li, tok, slug)

        # Verify SEO title lengths and no forbidden angle brackets
        for t in item["seo_titles"]:
            if len(t) > 100:
                raise AssertionError(f"{slug}: SEO title too long ({len(t)}): {t}")
            if "<" in t or ">" in t:
                raise AssertionError(f"{slug}: SEO title contains < or >: {t}")

        (adir / "vo.txt").write_text("\n".join(item["vo"]) + "\n", encoding="utf-8")
        (ldir / "style.css").write_text(BASE_STYLE_CSS, encoding="utf-8")
        (ldir / "thumbnail.css").write_text(THUMB_CSS, encoding="utf-8")

        headings_html = "\n        ".join(f"<h2>{h}</h2>" for h in item["headings"])
        index_html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Latihan Soal 4 No. {item["num"]} · {item["h1"].replace('<br>', ' ')}</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="../../../katex/katex.min.css">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main id="stage" data-composition-id="main" data-width="1080" data-height="1920">
    <header class="top-bar">
      <div class="presenter">
        <img src="../../../assets/presenter-azzam.png" alt="">
        <div class="voice" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
      <div class="title-box">
        <p class="badge-pill">LATIHAN SOAL 4 · NO. {item["num"]}</p>
        <h1>{item["h1"]}</h1>
      </div>
    </header>

    <section class="visual-deck">
      <span class="gem tl"></span><span class="gem tr"></span>
      <span class="gem bl"></span><span class="gem br"></span>{item["visual"]}
    </section>

    <article class="answer-deck">
      <div class="headings">
        {headings_html}
      </div>
      <div class="details">{item["details"]}
      </div>
    </article>

    <div id="timer">
      <div class="timer-row"><span>WAKTU BERPIKIR</span><strong id="seconds"></strong></div>
      <div class="timer-track"><div id="timer-fill"></div></div>
      <p>Butuh waktu lagi? Pause dulu.</p>
    </div>
    <div id="captions" aria-hidden="true"></div>
    <div class="progress" aria-hidden="true"><div id="progress-fill"></div></div>
  </main>

  <script src="../../../runtime/vendor/gsap.min.js"></script>
  <script src="../../../runtime/motion.js"></script>
  <script src="../../../katex/katex.min.js"></script>
  <script src="audio/timing.js"></script>
  <script src="lesson.js"></script>
</body>
</html>
"""
        (ldir / "index.html").write_text(index_html, encoding="utf-8")

        cues_js = "\n".join(c[2] for c in item["cues"])
        (ldir / "lesson.js").write_text(
            make_lesson_js(cues_js, len(item["vo"]), item["emphasis"]), encoding="utf-8"
        )

        (ldir / "thumb-vertical.html").write_text(
            make_thumb_html("portrait", item["num"], item["h1"], item["thumb_sub"], item["thumb_svg"]),
            encoding="utf-8",
        )
        (ldir / "thumb-youtube.html").write_text(
            make_thumb_html("landscape", item["num"], item["h1"], item["thumb_sub"], item["thumb_svg"]),
            encoding="utf-8",
        )

        # SEO metadata
        meta = f"""OPSI JUDUL YOUTUBE SHORTS
1. {item["seo_titles"][0]}
2. {item["seo_titles"][1]}
3. {item["seo_titles"][2]}

DESKRIPSI YOUTUBE
{item["seo_open"]}

Coba pilih jawaban dalam 12 detik sebelum pembahasan dibuka.

Sumber soal: Bab 4 Persamaan Garis, Latihan Soal 4 ({item["sub_src"]}) No. {int(item["num"])}, halaman {item["page"]}, dari PDF yang disediakan.

#PersamaanGaris #LatihanSoal4 #TKAMatematikaSMA #UTBKSNBT #Shorts

TAG YOUTUBE
{item["seo_tags"]}

CAPTION TIKTOK / REELS
{item["seo_caption"]} #PersamaanGaris #TKAMatematikaSMA #UTBKSNBT

ASET
{slug}.mp4
thumbnail-{slug}-vertical.png
thumbnail-{slug}-youtube.png

RUJUKAN PENAMAAN UJIAN
https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/?jenis=mata-pelajaran-wajib&mapel=matematika
https://www.snpmb.id/utbk-snbt/informasi-umum
"""
        (OUT_DIR / f"{slug}.txt").write_text(meta, encoding="utf-8")
        print(f"OK generated {slug} (lines={len(item['vo'])}, cues={len(item['cues'])})")


if __name__ == "__main__":
    main()
