#!/usr/bin/env python3
"""build_bab04_latihan_batch3.py - Generate Latihan Soal 4 No. 15-21 (Cobalt Blueprint Deck, Azzam + Ardi)."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters" / "bab-04-persamaan-garis"
OUT_DIR = ROOT / "out" / "bab-04-persamaan-garis"

BASE_STYLE_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #eff6ff; font-family: Inter, system-ui, sans-serif; }
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 16% 12%, #0f2b5c 0%, transparent 48%),
    radial-gradient(ellipse at 86% 84%, #0c3540 0%, transparent 46%),
    #070d1a;
}

/* Header Blueprint: Technical Tag + Title LEFT, Framed Square Azzam RIGHT */
.top-bar {
  position: absolute; z-index: 3; top: 90px; left: 56px; width: 882px; height: 204px;
  display: flex; align-items: center; justify-content: space-between; gap: 24px;
}
.title-box { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.badge-pill {
  margin: 0; padding: 7px 18px; border-radius: 6px;
  border: 2px solid #3b82f6; background: #0c1f40; color: #fde047;
  font-size: 25px; font-weight: 850; letter-spacing: .07em;
}
h1 {
  margin: 0; font-size: 68px; font-weight: 860; line-height: .96; letter-spacing: -2.4px;
  color: #eff6ff;
}
.presenter {
  position: relative; flex: 0 0 192px; width: 192px; height: 192px;
  border-radius: 18px; border: 3px solid #60a5fa;
  background: radial-gradient(circle at 50% 78%, #163b73, #091326 72%);
  box-shadow: 0 0 0 4px #070d1a, 0 0 0 6px rgba(96, 165, 250, 0.45), 0 0 28px rgba(59, 130, 246, 0.25);
  overflow: hidden;
}
.presenter img {
  width: 100%; height: 100%; object-fit: cover; object-position: center top; padding-top: 0;
}
.voice {
  position: absolute; right: 10px; bottom: 10px;
  display: flex; gap: 4px; align-items: center;
  padding: 5px 8px; border: 2px solid #60a5fa; border-radius: 8px; background: #0a1b38;
}
.voice i { width: 4px; height: 14px; border-radius: 2px; background: #fde047; }

/* Orthogonal Blueprint Grid Visual Deck with yellow corner ticks */
.visual-deck {
  position: absolute; z-index: 2; top: 314px; left: 56px; width: 882px; height: 472px;
  border-radius: 18px; border: 2px solid #2563eb;
  background-color: #0a1529;
  background-image:
    linear-gradient(rgba(59, 130, 246, 0.16) 1px, transparent 1px),
    linear-gradient(90deg, rgba(59, 130, 246, 0.16) 1px, transparent 1px);
  background-size: 28px 28px;
  overflow: hidden; padding: 22px 26px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
}
.tick { position: absolute; width: 22px; height: 22px; border-color: #facc15; border-style: solid; pointer-events: none; z-index: 5; }
.tick.tl { top: 8px; left: 8px; border-width: 4px 0 0 4px; }
.tick.tr { top: 8px; right: 8px; border-width: 4px 4px 0 0; }
.tick.bl { bottom: 8px; left: 8px; border-width: 0 0 4px 4px; }
.tick.br { bottom: 8px; right: 8px; border-width: 0 4px 4px 0; }

.visual-deck > svg { width: 826px; height: 420px; display: block; }
.visual-deck > svg text {
  font-size: 28px; font-weight: 800; paint-order: stroke; stroke: #0a1529;
  stroke-width: 7px; stroke-linejoin: round;
}
.axis { fill: none; stroke: #94a3b8; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.axis-label { fill: #dbeafe; font-style: italic; }
.line-cobalt { fill: none; stroke: #60a5fa; stroke-width: 8; stroke-linecap: round; }
.line-yellow { fill: none; stroke: #facc15; stroke-width: 8; stroke-linecap: round; }
.line-teal { fill: none; stroke: #2dd4bf; stroke-width: 8; stroke-linecap: round; }
.line-coral { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; }
.chalk-yellow { fill: none; stroke: #facc15; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-cobalt { fill: none; stroke: #60a5fa; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-teal { fill: none; stroke: #2dd4bf; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-coral { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.cobalt { color: #93c5fd; fill: #60a5fa; }
.yellow { color: #fde047; fill: #facc15; }
.teal { color: #5eead4; fill: #2dd4bf; }
.coral { color: #fda4af; fill: #fb7185; }

/* Structured Algebra Problem Cards inside Visual Deck */
.info-card {
  width: 100%; padding: 18px 24px; border-radius: 14px;
  border: 2px solid #254b8a; background: #0e1d36;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.info-card.col { flex-direction: column; align-items: center; text-align: center; gap: 14px; padding: 24px 26px; }
.info-card.teal-b { border-color: #1c6b66; background: #0c2329; }
.info-card.yellow-b { border-color: #8f7414; background: #1f1b0a; }
.info-tag {
  flex: 0 0 auto; padding: 6px 15px; border-radius: 6px;
  border: 2px solid #3b82f6; background: #0c234a; color: #93c5fd;
  font-size: 23px; font-weight: 850; letter-spacing: .06em;
}
.info-tag.teal { border-color: #2dd4bf; background: #0d2f2f; color: #5eead4; }
.info-tag.yellow { border-color: #facc15; background: #2c2408; color: #fde047; }
.info-math { font-size: 40px; color: #eff6ff; white-space: nowrap; }
.info-math.xl { font-size: 54px; }
.info-math.lg { font-size: 46px; }
.info-math.md { font-size: 36px; }
.info-math.sm { font-size: 31px; }
.cond-row { display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }
.cond-pill {
  padding: 9px 22px; border-radius: 8px; border: 2px solid #facc15;
  background: #2b2309; color: #fde047; font-size: 27px; font-weight: 820;
}
.cond-pill.cobalt { border-color: #3b82f6; background: #0c234a; color: #bfdbfe; }
.cond-pill.teal { border-color: #2dd4bf; background: #0d2f2f; color: #99f6e4; }

/* Answer Deck (Right Cobalt Accent Stripe) */
.answer-deck {
  position: absolute; z-index: 3; top: 806px; left: 56px; width: 882px; height: 646px;
  border-radius: 18px; border: 2px solid #1e3a8a; border-right: 7px solid #3b82f6;
  background: #0d182d; overflow: hidden;
}
.headings { position: absolute; top: 26px; left: 30px; right: 32px; height: 70px; }
h2 {
  position: absolute; inset: 0; margin: 0; display: flex; align-items: center; gap: 14px;
  font-size: 44px; font-weight: 820; letter-spacing: -1.3px; color: #eff6ff; white-space: nowrap;
}
.smart-badge {
  display: inline-block; padding: 6px 15px; border-radius: 6px;
  border: 2px solid #facc15; background: #2b2309; color: #fde047;
  font-size: 22px; font-weight: 850; letter-spacing: .06em;
}
.details { position: absolute; inset: 108px 30px 28px; }
.options {
  position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
  gap: 14px; margin: 0; padding: 0; list-style: none;
}
.options li {
  display: flex; align-items: center; gap: 20px; padding: 10px 22px;
  border: 2px solid #1e3a8a; border-radius: 12px; background: #081121; font-size: 48px; font-weight: 760;
}
.options b {
  display: grid; place-items: center; flex: 0 0 54px; height: 54px; font-size: 36px;
  border-radius: 8px; color: #fde047; background: #132d5e; border: 2px solid #60a5fa;
}
.options.frac li { font-size: 38px; gap: 14px; padding: 8px 16px; }
.options.stack { grid-template-columns: 1fr; gap: 12px; }
.options.stack li { font-size: 42px; padding: 8px 24px; }
.options.stack.tall li { font-size: 36px; padding: 6px 22px; }
.step {
  position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 22px; padding: 14px 8px; text-align: center;
}
.formula { font-size: 62px; white-space: nowrap; color: #eff6ff; }
.formula.xl { font-size: 88px; }
.formula.lg { font-size: 72px; }
.formula.md { font-size: 52px; }
.formula.sm { font-size: 42px; }
.formula.xs { font-size: 35px; }
.formula.xxs { font-size: 31px; }
/* Accent overrides MUST come after .formula */
.formula.cobalt { color: #93c5fd; }
.formula.yellow { color: #fde047; }
.formula.teal { color: #5eead4; }
.formula.coral { color: #fda4af; }
.step p { margin: 0; font-size: 37px; font-weight: 660; line-height: 1.24; color: #cbd5e1; }
.tip-pill {
  padding: 8px 22px; border-radius: 99px; border: 2px solid #fb7185;
  background: #2f1420; color: #fda4af; font-size: 24px; font-weight: 820; letter-spacing: .04em;
}
.tip-pill.yellow { border-color: #ca8a04; background: #2b2309; color: #fde047; }
.tip-pill.teal { border-color: #2dd4bf; background: #0d2f2f; color: #99f6e4; }
.answer {
  background: #0c2628; border-radius: 16px; border: 2px solid #2dd4bf; color: #5eead4; gap: 18px;
}
.answer .formula { font-size: 82px; color: #5eead4; }
.answer .formula.md { font-size: 56px; }
.answer .formula.sm { font-size: 48px; }
.answer p#answer-letter { font-size: 50px; color: #fde047; font-weight: 800; margin: 0; }
.trick-box {
  padding: 15px 22px; border-radius: 12px; border: 2px solid #ca8a04;
  background: #221c07; color: #fef9c3; font-size: 29px; font-weight: 720; line-height: 1.28;
  max-width: 774px;
}
.trick-box b { color: #fde047; letter-spacing: .04em; }

/* Timer, Captions & Progress (same coordinates as Batch 1 & 2) */
#timer { position: absolute; z-index: 4; top: 1474px; left: 56px; width: 882px; }
.timer-row { display: flex; align-items: center; justify-content: space-between; font-size: 36px; font-weight: 800; color: #60a5fa; }
#seconds { position: relative; width: 92px; height: 68px; text-align: right; color: #fde047; font-size: 58px; font-variant-numeric: tabular-nums; }
#seconds span { position: absolute; right: 0; }
.timer-track, .progress { height: 8px; border-radius: 99px; background: #162b4d; overflow: hidden; }
#timer-fill, #progress-fill {
  height: 100%; border-radius: inherit; transform-origin: left center;
  background: linear-gradient(90deg, #3b82f6 0%, #2dd4bf 55%, #facc15 100%);
}
#timer p { margin: 14px 0 0; font-size: 36px; color: #cbd5e1; }
#captions { position: absolute; z-index: 4; top: 1620px; left: 56px; width: 882px; height: 130px; }
.caption { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; font-size: 46px; font-weight: 760; line-height: 1.12; }
.caption div { padding: 12px 24px; border: 2px solid #2563eb; border-radius: 14px; background: #0c182e; }
.progress { position: absolute; z-index: 4; top: 1774px; left: 56px; width: 882px; }
.katex { font-size: 1.04em; }
"""

THUMB_CSS = """* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; color: #eff6ff; }
main {
  position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 16%, #10326b, transparent 52%),
    radial-gradient(ellipse at 86% 84%, #0c3b47, transparent 50%),
    #070d1a;
}
header { position: relative; z-index: 2; display: flex; flex-direction: column; align-items: flex-start; }
.pill {
  margin: 0 0 22px; padding: 10px 24px; border-radius: 8px;
  border: 3px solid #3b82f6; background: #0c1f40; color: #fde047;
  font-weight: 850; letter-spacing: .07em;
}
h1 { margin: 0; font-weight: 860; line-height: .96; letter-spacing: -.045em; }
.subtitle { margin: 18px 0 0; color: #5eead4; font-weight: 780; letter-spacing: -.02em; }
.diagram { position: absolute; z-index: 1; }
.portrait { width: 1080px; height: 1920px; padding: 192px 84px; }
.portrait .pill { font-size: 32px; }
.portrait h1 { font-size: 118px; }
.portrait .subtitle { font-size: 46px; }
.portrait .diagram { width: 912px; left: 84px; top: 904px; }
.landscape { width: 1280px; height: 720px; padding: 124px 66px; }
.landscape .pill { font-size: 24px; padding: 8px 18px; margin-bottom: 18px; }
.landscape h1 { font-size: 82px; }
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
    word.word.toLowerCase().replace(/[.,!?]$/, '') === target);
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
        M.kf(span, 'color', [[0, '#eff6ff'], [Math.max(0, frame(word.start) - 1), '#eff6ff'], [frame(word.start), '#fde047']]);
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
        <pattern id="bpGrid" width="28" height="28" patternUnits="userSpaceOnUse">
          <path d="M28 0H0V28" fill="none" stroke="rgba(59,130,246,0.18)" stroke-width="1.3"/>
        </pattern>
      </defs>
      <rect x="2" y="2" width="536" height="398" rx="22" fill="#0a1529" stroke="#3b82f6" stroke-width="3.5"/>
      <rect x="2" y="2" width="536" height="398" rx="22" fill="url(#bpGrid)"/>
      <path d="M18 42V18H42M498 18H522V42M522 360V384H498M42 384H18V360" fill="none" stroke="#facc15" stroke-width="4.5" stroke-linecap="square"/>
      {svg_body}
    </svg>
  </main>
</body>
</html>
"""


def assert_cue(vo_lines: list[str], line_idx: int, token: str, slug: str) -> None:
    words = [re.sub(r"[.,!?]$", "", w.lower()) for w in vo_lines[line_idx].split()]
    if token.lower() not in words:
        raise AssertionError(f"{slug}: cue token '{token}' not found in line {line_idx}: {vo_lines[line_idx]}")


LESSONS = [
    {
        "slug": "latihan-04-soal-15",
        "num": "15",
        "sub_src": "Soal Latihan - 1",
        "page": "83",
        "h1": "Titik Potong<br>Cari a + b",
        "thumb_sub": "Awas Tanda Negatif!",
        "vo": [
            "Dua garis ini berpotongan di titik dua koma minus satu. Bisa cari nilai aa tambah be dalam dua belas detik?",
            "Titik potong artinya titik itu dilewati kedua garis sekaligus. Langsung masukin eks sama dengan dua dan ye sama dengan minus satu ke garis pertama.",
            "Dua aa kurang tiga kurang lima sama dengan nol. Jadi dua aa sama dengan delapan, ketemu aa sama dengan empat.",
            "Sekarang masukin ke garis kedua. Hati-hati jebakan tanda ya, minus be kali minus satu itu plus be! Jadi empat tambah be kurang sembilan sama dengan nol, dapat be sama dengan lima.",
            "Terakhir tinggal jumlahin, empat tambah lima hasilnya sembilan.",
            "Jawabannya D. Trik kilatnya, wajib kasih kurung saat substitusi angka negatif biar minus ketemu minus nggak ketuker.",
        ],
        "visual": """
      <div class="info-card">
        <span class="info-tag">GARIS 1</span>
        <div class="info-math lg" data-math="ax + 3y - 5 = 0"></div>
      </div>
      <div class="info-card teal-b">
        <span class="info-tag teal">GARIS 2</span>
        <div class="info-math lg" data-math="2x - by - 9 = 0"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill cobalt">Potong di (2, −1)</span>
        <span class="cond-pill">Cari: a + b</span>
      </div>""",
        "headings": [
            "Berapa nilai <em>a + b</em>?",
            "Substitusi ke garis ke-1",
            "Hitung nilai <em>a</em>",
            "Substitusi ke garis ke-2",
            "Jumlahkan <em>a + b</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="6"></span></li>
          <li><b>B</b><span data-math="7"></span></li>
          <li><b>C</b><span data-math="8"></span></li>
          <li><b>D</b><span data-math="9"></span></li>
          <li><b>E</b><span data-math="10"></span></li>
        </ul>
        <section class="step">
          <div class="formula md" data-math="ax + 3y - 5 = 0"></div>
          <div class="formula md cobalt" id="s1-sub" data-math="a(2) + 3(-1) - 5 = 0"></div>
          <p>Titik potong memenuhi kedua persamaan.</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="2a - 3 - 5 = 0 \\;\\Longrightarrow\\; 2a = 8"></div>
          <div class="formula xl yellow" id="s2-a" data-math="a = 4"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: −b(−1) = +b, BUKAN −b!</div>
          <div class="formula sm" data-math="2(2) - b(-1) - 9 = 0"></div>
          <div class="formula md teal" id="s3-b" data-math="4 + b - 9 = 0 \\;\\Longrightarrow\\; b = 5"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="a + b = 4 + 5"></div>
          <div class="formula xl teal" id="s4-sum" data-math="= 9"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="9"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Selalu kasih tanda kurung saat substitusi negatif biar minus ketemu minus nggak ketuker!</div>
        </section>""",
        "cues": [
            (1, "masukin", "M.show('#s1-sub', cue(1, 'masukin'), starts[2]);"),
            (2, "empat", "M.show('#s2-a', cue(2, 'empat'), starts[3]);"),
            (3, "lima", "M.show('#s3-b', cue(3, 'lima'), starts[4]);"),
            (4, "hasilnya", "M.show('#s4-sum', cue(4, 'hasilnya'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(potong|masukin|delapan|empat|jebakan|lima|sembilan|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="46" y="64" width="448" height="84" rx="14" fill="#0e1d36" stroke="#3b82f6" stroke-width="3"/>
      <text x="270" y="118" text-anchor="middle" fill="#eff6ff" font-size="34" font-family="Inter,sans-serif" font-weight="800">ax + 3y − 5 = 0</text>
      <rect x="46" y="168" width="448" height="84" rx="14" fill="#0c2329" stroke="#2dd4bf" stroke-width="3"/>
      <text x="270" y="222" text-anchor="middle" fill="#99f6e4" font-size="34" font-family="Inter,sans-serif" font-weight="800">2x − by − 9 = 0</text>
      <rect x="74" y="286" width="192" height="62" rx="12" fill="#0c234a" stroke="#60a5fa" stroke-width="2.5"/>
      <text x="170" y="328" text-anchor="middle" fill="#bfdbfe" font-size="29" font-family="Inter,sans-serif" font-weight="800">(2, −1)</text>
      <rect x="286" y="286" width="180" height="62" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="376" y="328" text-anchor="middle" fill="#fde047" font-size="29" font-family="Inter,sans-serif" font-weight="800">a + b = ?</text>""",
        "seo_titles": [
            "Cari a + b dari Titik Potong Dua Garis | Latihan TKA Matematika SMA",
            "Substitusi Titik Potong Anti Salah Tanda | UTBK-SNBT",
            "Hitung Parameter Dua Garis Berpotongan | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan nilai a + b dari dua garis lurus yang berpotongan di satu titik koordinat sebagai penguatan konsep TKA Matematika SMA. Gunakan teknik substitusi bertanda kurung untuk menghindari kesalahan tanda negatif sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Hati-hati −b(−1) jadi +b, bukan −b! Coba hitung nilai a + b dalam 12 detik.",
        "seo_tags": "titik potong dua garis, cari nilai a dan b garis, substitusi koordinat negatif, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-16",
        "num": "16",
        "sub_src": "Soal Latihan - 2",
        "page": "83",
        "h1": "Garis Sejajar<br>Tanpa Pecahan",
        "thumb_sub": "Cukup Tukar Angka c!",
        "vo": [
            "Garis ge lewat satu koma minus dua dan tiga koma satu. Cari persamaan garis ha yang lewat minus satu koma dua dan sejajar ge dalam dua belas detik.",
            "Pertama, hitung gradien garis ge. Hati-hati tanda minus ya, satu kurang minus dua itu tiga! Dibagi tiga kurang satu, hasilnya tiga per dua.",
            "Ini trik anti pecahannya! Kalau gradiennya tiga per dua, persamaan garis sejajarnya pasti berbentuk tiga eks kurang dua ye sama dengan ce. Nggak usah masukin rumus panjang!",
            "Langsung substitusi titik minus satu koma dua ke ruas kiri. Tiga kali minus satu kurang dua kali dua, dapat minus tiga kurang empat sama dengan minus tujuh.",
            "Pindah minus tujuh ke kiri jadi plus tujuh. Ketemu tiga eks kurang dua ye tambah tujuh sama dengan nol.",
            "Jawabannya E. Trik kilatnya, gradien AA per BE langsung jadi AA eks kurang BE ye sama dengan ce, tinggal masukin titiknya.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Dua garis sejajar g dan h pada bidang koordinat">
        <path class="axis" d="M46 250H468m-13-7 13 7-13 7M222 388V30m-7 13 7-13 7 13"/>
        <text x="454" y="286" class="axis-label" font-size="25">x</text>
        <text x="238" y="50" class="axis-label" font-size="25">y</text>
        <path class="line-cobalt" d="M180 398L394 77"/>
        <g id="hl-par">
          <path class="line-yellow" d="M74 300L280 56"/>
          <text x="150" y="114" class="yellow" font-size="25">h ∥ g</text>
        </g>
        <circle cx="264" cy="334" r="8" fill="#60a5fa" stroke="#0a1529" stroke-width="2.5"/>
        <circle cx="348" cy="208" r="8" fill="#60a5fa" stroke="#0a1529" stroke-width="2.5"/>
        <circle cx="180" cy="166" r="9" fill="#fde047" stroke="#0a1529" stroke-width="2.5"/>
        <text x="278" y="348" class="cobalt" font-size="22">(1, −2)</text>
        <text x="360" y="218" class="cobalt" font-size="22">(3, 1)</text>
        <text x="64" y="196" class="yellow" font-size="21">(−1, 2)</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#0e1d36" stroke="#254b8a" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="cobalt" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#254b8a" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#93c5fd" font-size="24">g: (1, −2) &amp; (3, 1)</text>
        <text x="652" y="218" text-anchor="middle" fill="#fde047" font-size="24">h lewat (−1, 2)</text>
        <text x="652" y="268" text-anchor="middle" fill="#5eead4" font-size="24">Syarat: h ∥ g</text>
        <rect x="542" y="298" width="220" height="50" rx="10" fill="#2b2309" stroke="#facc15" stroke-width="2"/>
        <text x="652" y="333" text-anchor="middle" class="yellow" font-size="24">Persamaan h = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis <em>h</em>?",
            "Hitung gradien garis <em>g</em>",
            "<span class=\"smart-badge\">ANTI PECAHAN</span> Pola garis",
            "Substitusi titik (−1, 2)",
            "Pindahkan ke ruas kiri",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="2x + y = 0"></span></li>
          <li><b>B</b><span data-math="3x + 2y - 1 = 0"></span></li>
          <li><b>C</b><span data-math="2x - 3y + 8 = 0"></span></li>
          <li><b>D</b><span data-math="2x - y + 4 = 0"></span></li>
          <li><b>E</b><span data-math="3x - 2y + 7 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="tip-pill">JEBAKAN: 1 − (−2) = 3, BUKAN −1!</div>
          <div class="formula sm" data-math="m_g = \\dfrac{1 - (-2)}{3 - 1}"></div>
          <div class="formula lg cobalt" id="s1-m" data-math="m_g = \\dfrac{3}{2}"></div>
        </section>
        <section class="step">
          <div class="tip-pill yellow">m = A/B  →  Ax − By = c</div>
          <div class="formula md" data-math="m_h = \\dfrac{3}{2} \\;\\Longrightarrow\\; 3x - 2y = c"></div>
          <p id="s2-p">Cepat tanpa rumus pecahan!</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="3(-1) - 2(2) = c"></div>
          <div class="formula lg yellow" id="s3-c" data-math="-3 - 4 = -7 = c"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="3x - 2y = -7"></div>
          <div class="formula md teal" id="s4-fin" data-math="3x - 2y + 7 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="3x - 2y + 7 = 0"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Gradien <span data-math="\\frac{A}{B}"></span> langsung jadi <span data-math="Ax - By = c"></span>, tinggal masukin titiknya!</div>
        </section>""",
        "cues": [
            (1, "hasilnya", "M.show('#s1-m', cue(1, 'hasilnya'), starts[2]);"),
            (2, "sejajarnya", "drawPath('#hl-par', cue(2, 'sejajarnya'), starts[6]); M.show('#s2-p', cue(2, 'rumus'), starts[3]);"),
            (3, "minus", "M.show('#s3-c', cue(3, 'dapat'), starts[4]);"),
            (4, "plus", "M.show('#s4-fin', cue(4, 'plus'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(gradien|hasilnya|anti|sejajarnya|substitusi|tujuh|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M98 318L364 62" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M180 342L446 86" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>
      <text x="274" y="206" fill="#93c5fd" font-size="34" font-family="Inter,sans-serif" font-weight="800">g</text>
      <text x="372" y="190" fill="#fde047" font-size="34" font-family="Inter,sans-serif" font-weight="800">h</text>
      <line x1="414" y1="166" x2="406" y2="190" stroke="#fde047" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="426" y1="166" x2="418" y2="190" stroke="#fde047" stroke-width="4.5" stroke-linecap="round"/>
      <text x="436" y="190" fill="#fde047" font-size="34" font-family="Inter,sans-serif" font-weight="800">g</text>
      <circle cx="236" cy="288" r="10" fill="#fde047"/>
      <text x="256" y="302" fill="#fde047" font-size="25" font-family="Inter,sans-serif" font-weight="800">(−1, 2)</text>
      <rect x="64" y="64" width="166" height="58" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="147" y="104" text-anchor="middle" fill="#fde047" font-size="27" font-family="Inter,sans-serif" font-weight="800">m = 3/2</text>""",
        "seo_titles": [
            "Persamaan Garis Sejajar Tanpa Pecahan | Latihan TKA Matematika SMA",
            "Trik Cepat Gradien ke Bentuk Ax - By = c | UTBK-SNBT",
            "Garis Sejajar Melalui Satu Titik | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menyusun persamaan garis lurus yang sejajar dengan garis melalui dua titik tanpa berurusan dengan pecahan sebagai penguatan konsep TKA Matematika SMA. Gunakan trik langsung mengubah gradien menjadi bentuk umum Ax - By = c sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Stop pakai rumus pecahan panjang! Ubah gradien langsung jadi 3x − 2y = c. Coba jawab dalam 12 detik.",
        "seo_tags": "persamaan garis sejajar, trik anti pecahan garis, gradien dua titik, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-17",
        "num": "17",
        "sub_src": "Soal Latihan - 2",
        "page": "83",
        "h1": "Trik Cepat<br>Garis ⊥",
        "thumb_sub": "Tukar Koefisien Aja!",
        "vo": [
            "Cari persamaan garis yang memotong tegak lurus garis eks kurang tiga ye kurang lima sama dengan nol di titik dua koma minus satu. Bisa dalam dua belas detik?",
            "Jangan repot cari gradien pecahan! Pakai trik tukar koefisien dan balik tanda tengah. Eks kurang tiga ye langsung berubah jadi tiga eks tambah ye sama dengan ce.",
            "Sekarang langsung masukin titik potong dua koma minus satu. Tiga kali dua tambah minus satu, dapat enam kurang satu sama dengan lima.",
            "Hati-hati jebakan opsi A ya! Lima di ruas kanan kalau pindah ke kiri jadi minus lima. Jadi tiga eks tambah ye kurang lima sama dengan nol.",
            "Jawabannya E. Trik kilatnya, untuk garis tegak lurus tinggal tukar koefisien eks dan ye lalu balik satu tanda di tengah.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Dua garis saling tegak lurus di titik (2, -1)">
        <path class="axis" d="M46 186H468m-13-7 13 7-13 7M188 388V30m-7 13 7-13 7 13"/>
        <text x="454" y="222" class="axis-label" font-size="25">x</text>
        <text x="204" y="50" class="axis-label" font-size="25">y</text>
        <path class="line-cobalt" d="M68 300L446 174"/>
        <path class="line-yellow" d="M220 56L334 398"/>
        <g id="hl-sq">
          <path class="chalk-teal" d="M250 247L242 223L266 215" pathLength="100"/>
          <text x="190" y="216" class="teal" font-size="24">90°</text>
        </g>
        <circle cx="272" cy="232" r="9" fill="#2dd4bf" stroke="#0a1529" stroke-width="3"/>
        <text x="292" y="266" class="teal" font-size="24">(2, −1)</text>
        <text x="64" y="336" class="cobalt" font-size="22">x − 3y − 5 = 0</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#0e1d36" stroke="#254b8a" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="cobalt" font-size="24">SYARAT GARIS</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#254b8a" stroke-width="2"/>
        <text x="652" y="170" text-anchor="middle" fill="#93c5fd" font-size="25">⊥ x − 3y − 5 = 0</text>
        <text x="652" y="226" text-anchor="middle" fill="#fde047" font-size="25">Lewat (2, −1)</text>
        <rect x="540" y="274" width="224" height="58" rx="10" fill="#0d2f2f" stroke="#2dd4bf" stroke-width="2"/>
        <text x="652" y="313" text-anchor="middle" class="teal" font-size="24">Tukar &amp; Balik!</text>
      </svg>""",
        "headings": [
            "Persamaan garis ⊥?",
            "<span class=\"smart-badge\">SOLUSI SMART</span> Tukar koefisien",
            "Substitusi titik (2, −1)",
            "Pindah ruas hati-hati!",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="3x + y + 5 = 0"></span></li>
          <li><b>B</b><span data-math="3x - y - 6 = 0"></span></li>
          <li><b>C</b><span data-math="3x + y - 4 = 0"></span></li>
          <li><b>D</b><span data-math="3x - y - 7 = 0"></span></li>
          <li><b>E</b><span data-math="3x + y - 5 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="tip-pill yellow">TUKAR KOEFISIEN &amp; BALIK TANDA TENGAH</div>
          <div class="formula md cobalt" data-math="x - 3y = 5"></div>
          <div class="formula lg yellow" id="s1-swap" data-math="\\perp\\;\\Longrightarrow\\; 3x + y = c"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="3(2) + (-1) = c"></div>
          <div class="formula lg teal" id="s2-c" data-math="6 - 1 = 5 = c"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI A: +5 PINDAH JADI −5!</div>
          <div class="formula md" data-math="3x + y = 5"></div>
          <div class="formula md teal" id="s3-fin" data-math="3x + y - 5 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="3x + y - 5 = 0"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Tegak lurus → tukar koefisien <span data-math="x, y"></span> dan balik satu tanda tengah!</div>
        </section>""",
        "cues": [
            (1, "berubah", "drawPath('#hl-sq', cue(1, 'tukar'), starts[5]); M.show('#s1-swap', cue(1, 'berubah'), starts[2]);"),
            (2, "lima", "M.show('#s2-c', cue(2, 'lima'), starts[3]);"),
            (3, "minus", "M.show('#s3-fin', cue(3, 'minus'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(tukar|balik|berubah|lima|jebakan|minus|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M84 282L456 158" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M214 54L322 356" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>
      <path d="M250 232L241 206L267 197" fill="none" stroke="#2dd4bf" stroke-width="6"/>
      <circle cx="272" cy="222" r="11" fill="#2dd4bf"/>
      <text x="296" y="256" fill="#5eead4" font-size="27" font-family="Inter,sans-serif" font-weight="800">(2, −1)</text>
      <rect x="64" y="64" width="234" height="58" rx="12" fill="#0c234a" stroke="#3b82f6" stroke-width="2.5"/>
      <text x="181" y="104" text-anchor="middle" fill="#93c5fd" font-size="26" font-family="Inter,sans-serif" font-weight="800">x − 3y − 5 = 0</text>
      <rect x="330" y="294" width="176" height="58" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="418" y="334" text-anchor="middle" fill="#fde047" font-size="26" font-family="Inter,sans-serif" font-weight="800">3x + y = ?</text>""",
        "seo_titles": [
            "Trik Tukar Koefisien Garis Tegak Lurus | Latihan TKA Matematika SMA",
            "Cari Garis Tegak Lurus 5 Detik Tanpa Pecahan | UTBK-SNBT",
            "Persamaan Garis Memotong Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menyusun persamaan garis yang memotong tegak lurus garis lain di sebuah titik menggunakan trik tukar koefisien sebagai penguatan konsep TKA Matematika SMA. Kuasai perubahan bentuk Ax + By = C menjadi Bx - Ay = c dengan cepat sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak usah cari gradien pecahan! Tukar koefisien & balik tanda tengah, 5 detik beres. Jawab dalam 12 detik!",
        "seo_tags": "garis tegak lurus trik cepat, tukar koefisien garis, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-18",
        "num": "18",
        "sub_src": "Soal Latihan - 2",
        "page": "84",
        "h1": "Garis Pecahan<br>Sejajar Titik",
        "thumb_sub": "Kali KPK Biar Rapi!",
        "vo": [
            "Persamaan garis lewat dua koma satu dan sejajar eks per empat kurang ye per tiga sama dengan satu, yang mana? Jawab dalam dua belas detik.",
            "Jangan pusing lihat pecahan! Langsung kaliin kedua ruas dengan KPK dari empat dan tiga, yaitu dua belas. Jadinya tiga eks kurang empat ye sama dengan dua belas.",
            "Karena garisnya sejajar, ruas kiri langsung kita copy paste! Tulis tiga eks kurang empat ye sama dengan ce.",
            "Masukin titik dua koma satu. Tiga kali dua kurang empat kali satu, hasilnya enam kurang empat sama dengan dua. Pindah ke kiri jadi tiga eks kurang empat ye kurang dua sama dengan nol.",
            "Jawabannya D. Trik kilatnya, beresin pecahan dengan kali KPK dulu, lalu copy ruas kiri untuk garis sejajar.",
        ],
        "visual": """
      <div class="info-card col">
        <span class="info-tag">GARIS ACUAN</span>
        <div class="info-math xl" data-math="\\dfrac{x}{4} - \\dfrac{y}{3} = 1"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill teal">Sejajar (∥)</span>
        <span class="cond-pill">Lewat titik (2, 1)</span>
      </div>""",
        "headings": [
            "Persamaan garisnya?",
            "<span class=\"smart-badge\">ANTI PECAHAN</span> Kali KPK 12",
            "Copy ruas kiri (sejajar)",
            "Substitusi titik (2, 1)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack tall" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="y = -\\frac{3}{4}x + 2\\frac{1}{2}"></span></li>
          <li><b>B</b><span data-math="y = -\\frac{4}{3}x + 3\\frac{2}{3}"></span></li>
          <li><b>C</b><span data-math="3x - 4y + 5 = 0"></span></li>
          <li><b>D</b><span data-math="3x - 4y - 2 = 0"></span></li>
          <li><b>E</b><span data-math="4x - 3y - 5 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm" data-math="\\left(\\dfrac{x}{4} - \\dfrac{y}{3} = 1\\right) \\times 12"></div>
          <div class="formula lg cobalt" id="s1-kpk" data-math="3x - 4y = 12"></div>
        </section>
        <section class="step">
          <div class="tip-pill teal">SEJAJAR → COPY RUAS KIRI!</div>
          <div class="formula lg yellow" id="s2-copy" data-math="3x - 4y = c"></div>
          <p>Gradien positif <span data-math="\\frac{3}{4}"></span>, bukan negatif seperti opsi A!</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="3(2) - 4(1) = 6 - 4 = 2"></div>
          <div class="formula md teal" id="s3-fin" data-math="3x - 4y - 2 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="3x - 4y - 2 = 0"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Hilangkan pecahan pakai KPK dulu, lalu copy ruas kiri untuk garis sejajar!</div>
        </section>""",
        "cues": [
            (1, "jadinya", "M.show('#s1-kpk', cue(1, 'jadinya'), starts[2]);"),
            (2, "tulis", "M.show('#s2-copy', cue(2, 'tulis'), starts[3]);"),
            (3, "pindah", "M.show('#s3-fin', cue(3, 'pindah'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(pecahan|kpk|jadinya|sejajar|copy|hasilnya|pindah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="64" y="64" width="412" height="126" rx="18" fill="#0e1d36" stroke="#3b82f6" stroke-width="3"/>
      <text x="270" y="142" text-anchor="middle" fill="#eff6ff" font-size="48" font-family="Inter,sans-serif" font-weight="800">x/4 − y/3 = 1</text>
      <text x="270" y="246" text-anchor="middle" fill="#5eead4" font-size="34" font-family="Inter,sans-serif" font-weight="800">Sejajar · lewat (2, 1)</text>
      <rect x="116" y="286" width="308" height="62" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="270" y="328" text-anchor="middle" fill="#fde047" font-size="30" font-family="Inter,sans-serif" font-weight="800">Kali KPK 12!</text>""",
        "seo_titles": [
            "Garis Sejajar Bentuk Pecahan x/4 - y/3 = 1 | TKA Matematika SMA",
            "Trik Kali KPK Persamaan Garis Sejajar | UTBK-SNBT",
            "Ubah Garis Pecahan ke Bentuk Umum | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menyusun persamaan garis sejajar dari persamaan berbentuk pecahan x/4 - y/3 = 1 yang melalui sebuah titik sebagai penguatan konsep TKA Matematika SMA. Gunakan perkalian KPK untuk menghilangkan pecahan dan menyalin ruas kiri sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Lihat pecahan langsung kali KPK 12! Awas jebakan gradien negatif di opsi A. Jawab dalam 12 detik!",
        "seo_tags": "persamaan garis pecahan, garis sejajar KPK, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-19",
        "num": "19",
        "sub_src": "Soal Latihan - 2",
        "page": "84",
        "h1": "Perbandingan<br>Ruas &amp; Garis ⊥",
        "thumb_sub": "Kali Silang Bobotnya!",
        "vo": [
            "Titik D ada di ruas AB dengan perbandingan AD banding BD sama dengan dua banding satu. Cari garis lewat D yang tegak lurus tiga eks kurang dua ye tambah empat sama dengan nol dalam dua belas detik.",
            "Cari titik D dulu pakai rumus kali silang! Satu kali titik A ditambah dua kali titik B, lalu bagi total perbandingan tiga. Hasilnya lima belas per tiga dan dua belas per tiga, jadi D lima koma empat.",
            "Lanjut pakai trik garis tegak lurus. Tiga eks kurang dua ye ditukar jadi dua eks tambah tiga ye sama dengan ce. Perhatikan opsi, ye ditaruh di depan jadi tiga ye tambah dua eks.",
            "Masukin titik lima koma empat. Tiga kali empat tambah dua kali lima, hasilnya dua belas tambah sepuluh sama dengan dua puluh dua. Pindah ke kiri jadi kurang dua puluh dua.",
            "Jawabannya B, tiga ye tambah dua eks kurang dua puluh dua sama dengan nol. Trik kilatnya, perbandingan titik wajib kali silang bobot dan cek urutan variabel di opsi.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Ruas garis AB dibagi titik D dengan perbandingan 2 banding 1">
        <path class="line-cobalt" d="M84 268L416 140"/>
        <circle cx="84" cy="268" r="10" fill="#60a5fa" stroke="#0a1529" stroke-width="3"/>
        <circle cx="305" cy="183" r="11" fill="#fde047" stroke="#0a1529" stroke-width="3"/>
        <circle cx="416" cy="140" r="10" fill="#60a5fa" stroke="#0a1529" stroke-width="3"/>
        <text x="92" y="314" text-anchor="middle" class="cobalt" font-size="23">A(3, 2)</text>
        <text x="410" y="114" text-anchor="middle" class="cobalt" font-size="23">B(6, 5)</text>
        <text x="200" y="196" text-anchor="middle" class="yellow" font-size="26">2</text>
        <text x="372" y="196" text-anchor="middle" class="yellow" font-size="26">1</text>
        <g id="hl-d">
          <path class="chalk-teal" d="M250 56L364 320" pathLength="100"/>
          <text x="276" y="156" text-anchor="end" class="teal" font-size="25">D(5,4)</text>
        </g>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#0e1d36" stroke="#254b8a" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="cobalt" font-size="24">SYARAT SOAL</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#254b8a" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#fde047" font-size="25">AD : BD = 2 : 1</text>
        <text x="652" y="218" text-anchor="middle" fill="#eff6ff" font-size="23">⊥ 3x − 2y + 4 = 0</text>
        <rect x="540" y="274" width="224" height="58" rx="10" fill="#0d2f2f" stroke="#2dd4bf" stroke-width="2"/>
        <text x="652" y="313" text-anchor="middle" class="teal" font-size="24">Lewat D = ?</text>
      </svg>""",
        "headings": [
            "Persamaan lewat D?",
            "Cari titik D (kali silang)",
            "Tukar koefisien tegak lurus",
            "Substitusi D(5, 4)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack tall" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="3y - 2x + 22 = 0"></span></li>
          <li><b>B</b><span data-math="3y + 2x - 22 = 0"></span></li>
          <li><b>C</b><span data-math="2y + 3x - 22 = 0"></span></li>
          <li><b>D</b><span data-math="2y - 3x + 22 = 0"></span></li>
          <li><b>E</b><span>salah semua</span></li>
        </ul>
        <section class="step">
          <div class="tip-pill yellow">KALI SILANG: (1·A + 2·B) / 3</div>
          <div class="formula sm" data-math="D = \\dfrac{1(3,2) + 2(6,5)}{2 + 1} = \\dfrac{(15, 12)}{3}"></div>
          <div class="formula lg yellow" id="s1-d" data-math="D = (5, 4)"></div>
        </section>
        <section class="step">
          <div class="formula md cobalt" data-math="3x - 2y + 4 = 0 \\;\\perp\\; 2x + 3y = c"></div>
          <div class="formula md yellow" id="s2-ord" data-math="3y + 2x = c"></div>
          <p>Perhatikan opsi menaruh <em>y</em> di depan!</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="3(4) + 2(5) = 12 + 10 = 22"></div>
          <div class="formula md teal" id="s3-fin" data-math="3y + 2x - 22 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="3y + 2x - 22 = 0"></div>
          <p id="answer-letter">Jawaban <b>B</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Perbandingan ruas wajib kali silang bobot &amp; cek urutan variabel <span data-math="y, x"></span> di opsi!</div>
        </section>""",
        "cues": [
            (1, "lima", "M.show('#s1-d', cue(1, 'hasilnya'), starts[2]); drawPath('#hl-d', cue(1, 'lima'), starts[5]);"),
            (2, "perhatikan", "M.show('#s2-ord', cue(2, 'perhatikan'), starts[3]);"),
            (3, "pindah", "M.show('#s3-fin', cue(3, 'pindah'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(silang|perbandingan|hasilnya|ditukar|perhatikan|opsi|pindah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M78 296L458 148" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M266 56L378 346" stroke="#2dd4bf" stroke-width="8" stroke-dasharray="14 10" stroke-linecap="round"/>
      <circle cx="78" cy="296" r="11" fill="#60a5fa"/>
      <circle cx="331" cy="197" r="12" fill="#facc15"/>
      <circle cx="458" cy="148" r="11" fill="#60a5fa"/>
      <text x="86" y="344" text-anchor="middle" fill="#93c5fd" font-size="26" font-family="Inter,sans-serif" font-weight="800">A(3,2)</text>
      <text x="438" y="122" text-anchor="middle" fill="#93c5fd" font-size="26" font-family="Inter,sans-serif" font-weight="800">B(6,5)</text>
      <text x="196" y="216" text-anchor="middle" fill="#fde047" font-size="30" font-family="Inter,sans-serif" font-weight="800">2</text>
      <text x="404" y="204" text-anchor="middle" fill="#fde047" font-size="30" font-family="Inter,sans-serif" font-weight="800">1</text>
      <rect x="64" y="64" width="166" height="58" rx="12" fill="#0d2f2f" stroke="#2dd4bf" stroke-width="2.5"/>
      <text x="147" y="104" text-anchor="middle" fill="#5eead4" font-size="26" font-family="Inter,sans-serif" font-weight="800">D = ?</text>""",
        "seo_titles": [
            "Perbandingan Ruas Garis dan Garis Tegak Lurus | TKA Matematika SMA",
            "Trik Kali Silang Titik Bagi AD : BD = 2 : 1 | UTBK-SNBT",
            "Cari Garis Tegak Lurus Lewat Titik Bagi | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan mencari koordinat titik bagi D dengan perbandingan AD : BD = 2 : 1 lalu menyusun garis yang tegak lurus terhadap garis lain sebagai penguatan konsep TKA Matematika SMA. Gunakan perkalian silang bobot dan trik tukar koefisien sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Jangan sampai kebalik bobot 2 : 1 dan urutan y, x di opsi! Coba selesaikan dalam 12 detik.",
        "seo_tags": "perbandingan ruas garis, titik bagi segmen, garis tegak lurus, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-20",
        "num": "20",
        "sub_src": "Soal Latihan - 2",
        "page": "84",
        "h1": "Titik Potong &amp;<br>Garis Tegak Lurus",
        "thumb_sub": "Cepat Pakai Substitusi!",
        "vo": [
            "Cari persamaan garis yang lewat titik potong dua garis ini dan tegak lurus garis dua eks tambah tiga ye sama dengan empat. Jawab dalam dua belas detik.",
            "Cari titik potong dulu pakai substitusi kilat! Dari garis kedua, ye sama dengan tiga eks tambah lima. Masukin ke garis pertama.",
            "Dua eks tambah sembilan eks tambah lima belas sama dengan empat. Jadi sebelas eks sama dengan minus sebelas, ketemu eks minus satu dan ye sama dengan dua.",
            "Sekarang pakai trik tegak lurus. Dua eks tambah tiga ye langsung ditukar jadi tiga eks kurang dua ye sama dengan ce. Masukin minus satu koma dua, dapat minus tujuh.",
            "Hati-hati pindah ruas! Minus tujuh ke kiri jadi plus tujuh. Ketemu tiga eks kurang dua ye tambah tujuh sama dengan nol.",
            "Jawabannya C. Trik kilatnya, jangan kejebak opsi D yang minus tujuh, selalu cek tanda saat pindah ruas.",
        ],
        "visual": """
      <div class="info-card">
        <span class="info-tag">GARIS 1</span>
        <div class="info-math lg" data-math="2x + 3y = 4"></div>
      </div>
      <div class="info-card teal-b">
        <span class="info-tag teal">GARIS 2</span>
        <div class="info-math lg" data-math="-3x + y = 5"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill cobalt">Lewat titik potong</span>
        <span class="cond-pill">⊥ 2x + 3y = 4</span>
      </div>""",
        "headings": [
            "Persamaan garisnya?",
            "Substitusi cepat dari (2)",
            "Cari titik potong (x, y)",
            "Tukar koefisien ⊥ &amp; hitung c",
            "Hati-hati pindah ruas!",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="2x + 3y + 4 = 0"></span></li>
          <li><b>B</b><span data-math="2x - 3y - 4 = 0"></span></li>
          <li><b>C</b><span data-math="3x - 2y + 7 = 0"></span></li>
          <li><b>D</b><span data-math="3x - 2y - 7 = 0"></span></li>
          <li><b>E</b><span data-math="-3x - 2y - 7 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula md teal" data-math="y = 3x + 5"></div>
          <div class="formula sm" id="s1-sub" data-math="2x + 3(3x + 5) = 4"></div>
          <p>Substitusi langsung dari garis kedua.</p>
        </section>
        <section class="step">
          <div class="formula sm" data-math="11x + 15 = 4 \\;\\Longrightarrow\\; 11x = -11"></div>
          <div class="formula lg yellow" id="s2-xy" data-math="x = -1,\\; y = 2"></div>
        </section>
        <section class="step">
          <div class="formula md cobalt" data-math="2x + 3y = 4 \\;\\perp\\; 3x - 2y = c"></div>
          <div class="formula md yellow" id="s3-c" data-math="3(-1) - 2(2) = -7 = c"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI D: −7 PINDAH JADI +7!</div>
          <div class="formula md" data-math="3x - 2y = -7"></div>
          <div class="formula md teal" id="s4-fin" data-math="3x - 2y + 7 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="3x - 2y + 7 = 0"></div>
          <p id="answer-letter">Jawaban <b>C</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Cek tanda saat pindah ruas — jangan ketipu opsi <span data-math="-7"></span>!</div>
        </section>""",
        "cues": [
            (1, "masukin", "M.show('#s1-sub', cue(1, 'masukin'), starts[2]);"),
            (2, "ketemu", "M.show('#s2-xy', cue(2, 'ketemu'), starts[3]);"),
            (3, "dapat", "M.show('#s3-c', cue(3, 'dapat'), starts[4]);"),
            (4, "plus", "M.show('#s4-fin', cue(4, 'plus'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(substitusi|masukin|sebelas|ketemu|ditukar|tujuh|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="46" y="64" width="448" height="84" rx="14" fill="#0e1d36" stroke="#3b82f6" stroke-width="3"/>
      <text x="270" y="118" text-anchor="middle" fill="#eff6ff" font-size="35" font-family="Inter,sans-serif" font-weight="800">2x + 3y = 4</text>
      <rect x="46" y="168" width="448" height="84" rx="14" fill="#0c2329" stroke="#2dd4bf" stroke-width="3"/>
      <text x="270" y="222" text-anchor="middle" fill="#99f6e4" font-size="35" font-family="Inter,sans-serif" font-weight="800">−3x + y = 5</text>
      <rect x="92" y="286" width="356" height="62" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="270" y="328" text-anchor="middle" fill="#fde047" font-size="29" font-family="Inter,sans-serif" font-weight="800">⊥ 2x + 3y = 4</text>""",
        "seo_titles": [
            "Garis Tegak Lurus Lewat Titik Potong | Latihan TKA Matematika SMA",
            "Substitusi Cepat dan Tukar Koefisien Garis | UTBK-SNBT",
            "Titik Potong dan Syarat Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan mencari persamaan garis lurus yang melalui titik potong dua garis sekaligus tegak lurus terhadap salah satu garis tersebut sebagai penguatan konsep TKA Matematika SMA. Gunakan substitusi cepat dan trik tukar koefisien sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Kombinasi substitusi dan tukar koefisien! Awas jebakan opsi D (−7). Jawab dalam 12 detik!",
        "seo_tags": "titik potong dan tegak lurus, substitusi persamaan garis, tukar koefisien garis, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-21",
        "num": "21",
        "sub_src": "Soal Latihan - 2",
        "page": "84",
        "h1": "Garis ⊥ Melalui<br>Titik Pangkal",
        "thumb_sub": "Balik Pecahan &amp; Tanda!",
        "vo": [
            "Garis ha memotong sumbu eks positif di A sepanjang tiga, dan sumbu ye positif di B sepanjang empat. Apa persamaan garis ge lewat titik nol yang tegak lurus ha? Jawab dalam dua belas detik.",
            "Karena di sumbu positif, titik A itu tiga koma nol dan B nol koma empat. Hitung gradien ha pakai selisih ye bagi selisih eks, dapat minus empat per tiga.",
            "Karena garis ge tegak lurus ha, balik pecahan sekaligus balik tandanya! Minus empat per tiga langsung berubah jadi plus tiga per empat.",
            "Karena garis ge lewat titik pangkal nol koma nol, konstantanya nol. Jadi persamaannya langsung ye sama dengan tiga per empat eks.",
            "Jawabannya E. Trik kilatnya, jangan cuma balik pecahan atau cuma balik tanda, untuk tegak lurus wajib balik dua-duanya.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Garis h memotong A(3,0) dan B(0,4) serta garis g melalui O tegak lurus h">
        <path class="axis" d="M62 326H438m-13-7 13 7-13 7M130 374V56m-7 13 7-13 7 13"/>
        <text x="424" y="362" class="axis-label" font-size="25">x</text>
        <text x="148" y="76" class="axis-label" font-size="25">y</text>
        <path class="line-cobalt" d="M130 134L274 326"/>
        <g id="hl-g">
          <path class="line-yellow" d="M130 326L334 173"/>
          <path class="chalk-teal" d="M209.36 266.48L199.76 253.68L212.56 244.08" pathLength="100"/>
          <text x="342" y="168" class="yellow" font-size="26">g ⊥ h</text>
        </g>
        <circle cx="130" cy="326" r="8" fill="#2dd4bf" stroke="#0a1529" stroke-width="2.5"/>
        <circle cx="274" cy="326" r="8" fill="#60a5fa" stroke="#0a1529" stroke-width="2.5"/>
        <circle cx="130" cy="134" r="8" fill="#60a5fa" stroke="#0a1529" stroke-width="2.5"/>
        <text x="96" y="362" class="teal" font-size="23">O(0,0)</text>
        <text x="274" y="364" text-anchor="middle" class="cobalt" font-size="23">A(3, 0)</text>
        <text x="112" y="128" text-anchor="end" class="cobalt" font-size="23">B(0, 4)</text>
        <text x="208" y="218" class="cobalt" font-size="24">h</text>
        <rect x="498" y="48" width="308" height="324" rx="16" fill="#0e1d36" stroke="#254b8a" stroke-width="2.5"/>
        <text x="652" y="96" text-anchor="middle" class="cobalt" font-size="24">DATA SEGITIGA</text>
        <line x1="528" y1="114" x2="776" y2="114" stroke="#254b8a" stroke-width="2"/>
        <text x="652" y="168" text-anchor="middle" fill="#93c5fd" font-size="25">OA = 3, OB = 4</text>
        <text x="652" y="220" text-anchor="middle" fill="#fde047" font-size="25">g lewat O(0, 0)</text>
        <text x="652" y="270" text-anchor="middle" fill="#5eead4" font-size="25">g ⊥ h</text>
        <rect x="542" y="298" width="220" height="50" rx="10" fill="#2b2309" stroke="#facc15" stroke-width="2"/>
        <text x="652" y="333" text-anchor="middle" class="yellow" font-size="24">Persamaan g = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis <em>g</em>?",
            "Hitung gradien garis <em>h</em>",
            "Balik pecahan &amp; tanda!",
            "Garis lewat O(0, 0)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options frac" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="y = x"></span></li>
          <li><b>B</b><span data-math="y = -\\dfrac{4}{3}x"></span></li>
          <li><b>C</b><span data-math="y = \\dfrac{4}{3}x"></span></li>
          <li><b>D</b><span data-math="y = -\\dfrac{3}{4}x"></span></li>
          <li><b>E</b><span data-math="y = \\dfrac{3}{4}x"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm cobalt" data-math="A(3,0),\\; B(0,4)"></div>
          <div class="formula md" id="s1-mh" data-math="m_h = \\dfrac{4 - 0}{0 - 3} = -\\dfrac{4}{3}"></div>
        </section>
        <section class="step">
          <div class="tip-pill yellow">BALIK PECAHAN &amp; BALIK TANDA!</div>
          <div class="formula md" data-math="m_h = -\\dfrac{4}{3} \\;\\perp\\; m_g"></div>
          <div class="formula lg yellow" id="s2-mg" data-math="m_g = \\dfrac{3}{4}"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="y = m_g x + 0"></div>
          <div class="formula xl teal" id="s3-eq" data-math="y = \\dfrac{3}{4}x"></div>
        </section>
        <section class="step answer">
          <div class="formula md" data-math="y = \\dfrac{3}{4}x"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Gradien tegak lurus wajib balik pecahan <em>sekaligus</em> balik tanda!</div>
        </section>""",
        "cues": [
            (1, "dapat", "M.show('#s1-mh', cue(1, 'dapat'), starts[2]);"),
            (2, "balik", "drawPath('#hl-g', cue(2, 'tegak'), starts[5]); M.show('#s2-mg', cue(2, 'berubah'), starts[3]);"),
            (3, "persamaannya", "M.show('#s3-eq', cue(3, 'persamaannya'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|dapat|tegak|balik|berubah|konstantanya|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M72 316H438M136 358V48" stroke="#94a3b8" stroke-width="4.5" fill="none" stroke-linecap="round"/>
      <path d="M136 124L280 316" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M136 316L364 145" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>
      <circle cx="136" cy="316" r="10" fill="#2dd4bf"/>
      <circle cx="280" cy="316" r="10" fill="#60a5fa"/>
      <circle cx="136" cy="124" r="10" fill="#60a5fa"/>
      <text x="280" y="356" text-anchor="middle" fill="#93c5fd" font-size="25" font-family="Inter,sans-serif" font-weight="800">A(3,0)</text>
      <text x="166" y="106" fill="#93c5fd" font-size="25" font-family="Inter,sans-serif" font-weight="800">B(0,4)</text>
      <rect x="330" y="294" width="174" height="58" rx="12" fill="#2b2309" stroke="#facc15" stroke-width="2.5"/>
      <text x="417" y="334" text-anchor="middle" fill="#fde047" font-size="28" font-family="Inter,sans-serif" font-weight="800">g = ?</text>""",
        "seo_titles": [
            "Garis Tegak Lurus Lewat Titik Pangkal | Latihan TKA Matematika SMA",
            "Trik Balik Pecahan dan Tanda Gradien | UTBK-SNBT",
            "Persamaan Garis Melalui O(0,0) Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan persamaan garis melalui titik asal O(0,0) yang tegak lurus terhadap garis dengan potongan sumbu positif OA = 3 dan OB = 4 sebagai penguatan konsep TKA Matematika SMA. Gunakan aturan kebalikan negatif gradien secara tepat sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Ingat: tegak lurus itu balik pecahan DAN balik tanda sekaligus! Jawab dalam 12 detik.",
        "seo_tags": "garis tegak lurus titik asal, gradien potongan sumbu, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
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

        # Verify SEO title lengths
        for t in item["seo_titles"]:
            if len(t) > 100:
                raise AssertionError(f"{slug}: SEO title too long ({len(t)}): {t}")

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
      <div class="title-box">
        <p class="badge-pill">LATIHAN SOAL 4 · NO. {item["num"]}</p>
        <h1>{item["h1"]}</h1>
      </div>
      <div class="presenter">
        <img src="../../../assets/presenter-azzam.png" alt="">
        <div class="voice" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
    </header>

    <section class="visual-deck">
      <span class="tick tl"></span><span class="tick tr"></span>
      <span class="tick bl"></span><span class="tick br"></span>{item["visual"]}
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
