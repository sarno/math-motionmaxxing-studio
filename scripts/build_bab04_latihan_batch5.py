#!/usr/bin/env python3
"""build_bab04_latihan_batch5.py - Generate Latihan Soal 4 No. 29-35 (Magenta Cyber Chalk, Azzam + Ardi)."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters" / "bab-04-persamaan-garis"
OUT_DIR = ROOT / "out" / "bab-04-persamaan-garis"

BASE_STYLE_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #fdf4ff; font-family: Inter, system-ui, sans-serif; }
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 12%, #47123c 0%, transparent 50%),
    radial-gradient(ellipse at 86% 82%, #0e3342 0%, transparent 48%),
    #0e0814;
}

/* Header Cyber Chalk: Title Box LEFT, Asymmetric Chamfered Azzam RIGHT */
.top-bar {
  position: absolute; z-index: 3; top: 90px; left: 56px; width: 882px; height: 204px;
  display: flex; align-items: center; justify-content: space-between; gap: 28px;
}
.title-box { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.badge-pill {
  margin: 0; padding: 7px 18px 7px 16px; border-radius: 6px 14px 14px 6px;
  border: 2px solid #f43f97; border-left: 7px solid #22d3ee;
  background: #230d2b; color: #f9a8d4;
  font-size: 25px; font-weight: 850; letter-spacing: .06em;
}
h1 {
  margin: 0; font-size: 68px; font-weight: 860; line-height: .96; letter-spacing: -2.4px;
  color: #fdf4ff;
}
.presenter {
  position: relative; flex: 0 0 192px; width: 192px; height: 192px;
  border-radius: 36px 10px 36px 10px; border: 3.5px solid #f43f97;
  background: radial-gradient(circle at 50% 78%, #3f1242, #12081a 74%);
  box-shadow: 0 0 0 4px rgba(34, 211, 238, 0.24), 0 0 28px rgba(244, 63, 151, 0.34);
  overflow: hidden;
}
.presenter img {
  width: 100%; height: 100%; object-fit: cover; object-position: center top; padding-top: 0;
}
.voice {
  position: absolute; left: 50%; bottom: 10px; transform: translateX(-50%);
  display: flex; gap: 4px; align-items: center;
  padding: 5px 10px; border: 2px solid #22d3ee; border-radius: 99px; background: #1a0b24;
}
.voice i { width: 4px; height: 14px; border-radius: 3px; background: #f43f97; }

/* Cyber Chalkboard Visual Deck with dashed inner trim + 4 glowing L-notches */
.visual-deck {
  position: absolute; z-index: 2; top: 314px; left: 56px; width: 882px; height: 472px;
  border-radius: 26px; border: 2px solid #7d2658;
  background-color: #140b1c;
  background-image:
    linear-gradient(rgba(244, 63, 151, 0.09) 1px, transparent 1px),
    linear-gradient(90deg, rgba(34, 211, 238, 0.08) 1px, transparent 1px);
  background-size: 32px 32px;
  overflow: hidden; padding: 22px 26px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
}
.visual-deck::before {
  content: ""; position: absolute; inset: 10px; border-radius: 18px;
  border: 1.5px dashed rgba(103, 232, 249, 0.25); pointer-events: none; z-index: 4;
}
.notch {
  position: absolute; width: 22px; height: 22px; pointer-events: none; z-index: 5;
}
.notch.tl { top: 14px; left: 14px; border-top: 4px solid #22d3ee; border-left: 4px solid #22d3ee; border-top-left-radius: 5px; }
.notch.tr { top: 14px; right: 14px; border-top: 4px solid #f43f97; border-right: 4px solid #f43f97; border-top-right-radius: 5px; }
.notch.bl { bottom: 14px; left: 14px; border-bottom: 4px solid #f43f97; border-left: 4px solid #f43f97; border-bottom-left-radius: 5px; }
.notch.br { bottom: 14px; right: 14px; border-bottom: 4px solid #22d3ee; border-right: 4px solid #22d3ee; border-bottom-right-radius: 5px; }

.visual-deck > svg { width: 826px; height: 420px; display: block; position: relative; z-index: 2; }
.visual-deck > svg text {
  font-size: 27px; font-weight: 800; paint-order: stroke; stroke: #140b1c;
  stroke-width: 7px; stroke-linejoin: round;
}
.axis { fill: none; stroke: #a792b5; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.axis-label { fill: #f5d0fe; font-style: italic; }
.line-mag { fill: none; stroke: #f43f97; stroke-width: 8; stroke-linecap: round; }
.line-cyan { fill: none; stroke: #22d3ee; stroke-width: 8; stroke-linecap: round; }
.line-lemon { fill: none; stroke: #fde047; stroke-width: 8; stroke-linecap: round; }
.line-mint { fill: none; stroke: #34d399; stroke-width: 8; stroke-linecap: round; }
.chalk-lemon { fill: none; stroke: #fde047; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-mag { fill: none; stroke: #f43f97; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-cyan { fill: none; stroke: #22d3ee; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-mint { fill: none; stroke: #34d399; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.mag { color: #f9a8d4; fill: #f9a8d4; }
.cyan { color: #67e8f9; fill: #67e8f9; }
.lemon { color: #fde047; fill: #fde047; }
.mint { color: #6ee7b7; fill: #34d399; }

/* Structured Algebra Cards inside Visual Deck */
.info-card {
  position: relative; z-index: 2;
  width: 100%; padding: 16px 24px; border-radius: 16px;
  border: 2px solid #7d2658; background: #1d0e28;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.info-card.compact { padding: 12px 22px; gap: 14px; }
.info-card.col { flex-direction: column; align-items: center; text-align: center; gap: 14px; padding: 20px 24px; }
.info-card.cyan-b { border-color: #15768a; background: #0d1f29; }
.info-tag {
  flex: 0 0 auto; padding: 6px 15px; border-radius: 10px 4px 10px 4px;
  border: 2px solid #f43f97; background: #301036; color: #f9a8d4;
  font-size: 22px; font-weight: 850; letter-spacing: .05em;
}
.info-tag.cyan { border-color: #22d3ee; background: #0d2b38; color: #67e8f9; }
.info-tag.lemon { border-color: #fde047; background: #2d260b; color: #fef08a; }
.info-math { font-size: 38px; color: #fdf4ff; white-space: nowrap; }
.info-math.lg { font-size: 42px; }
.info-math.md { font-size: 35px; }
.info-math.sm { font-size: 31px; }
.stmt-grid {
  position: relative; z-index: 2;
  width: 100%; display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px;
}
.stmt-pill {
  padding: 12px 10px; border-radius: 14px 6px 14px 6px;
  border: 2px solid #22d3ee; background: #0d2633;
  color: #67e8f9; text-align: center; font-size: 28px; font-weight: 850;
}
.stmt-pill b { color: #fde047; margin-right: 6px; }
.cond-row { position: relative; z-index: 2; display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }
.cond-pill {
  padding: 8px 18px; border-radius: 99px; border: 2px solid #fde047;
  background: #2c250b; color: #fef08a; font-size: 24px; font-weight: 820;
}
.cond-pill.mag { border-color: #f43f97; background: #301036; color: #fbcfe8; }
.cond-pill.cyan { border-color: #22d3ee; background: #0d2b38; color: #a5f3fc; }

/* Answer Deck (Bottom Neon Magenta Stripe + Top Cyan Hairline) */
.answer-deck {
  position: absolute; z-index: 3; top: 806px; left: 56px; width: 882px; height: 646px;
  border-radius: 26px; border: 2px solid #6b224d; border-bottom: 7px solid #f43f97;
  box-shadow: inset 0 3px 0 #22d3ee;
  background: #160d20; overflow: hidden;
}
.headings { position: absolute; top: 26px; left: 30px; right: 32px; height: 70px; }
h2 {
  position: absolute; inset: 0; margin: 0; display: flex; align-items: center; gap: 14px;
  font-size: 44px; font-weight: 820; letter-spacing: -1.3px; color: #fdf4ff; white-space: nowrap;
}
.smart-badge {
  display: inline-block; padding: 6px 15px; border-radius: 10px 4px 10px 4px;
  border: 2px solid #22d3ee; background: #0d2b38; color: #67e8f9;
  font-size: 22px; font-weight: 850; letter-spacing: .06em;
}
.details { position: absolute; inset: 108px 30px 28px; }
.options {
  position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
  gap: 14px; margin: 0; padding: 0; list-style: none;
}
.options li {
  display: flex; align-items: center; gap: 18px; padding: 10px 22px;
  border: 2px solid #591c43; border-radius: 14px; background: #100816; font-size: 46px; font-weight: 760;
}
.options b {
  display: grid; place-items: center; flex: 0 0 54px; height: 54px; font-size: 34px;
  border-radius: 14px 4px 14px 4px; color: #67e8f9; background: #2c1033; border: 2px solid #f43f97;
}
.options.frac li { font-size: 36px; gap: 14px; padding: 8px 16px; }
.options.stack { grid-template-columns: 1fr; gap: 12px; }
.options.stack li { font-size: 42px; padding: 8px 24px; }
.options.stack.tall li { font-size: 38px; padding: 6px 22px; }
.step {
  position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 22px; padding: 14px 8px; text-align: center;
}
.formula { font-size: 62px; white-space: nowrap; color: #fdf4ff; }
.formula.xl { font-size: 86px; }
.formula.lg { font-size: 70px; }
.formula.md { font-size: 52px; }
.formula.sm { font-size: 42px; }
.formula.xs { font-size: 36px; }
.formula.xxs { font-size: 31px; }
/* Accent overrides MUST come after .formula */
.formula.mag { color: #f9a8d4; }
.formula.cyan { color: #67e8f9; }
.formula.lemon { color: #fde047; }
.formula.mint { color: #6ee7b7; }
.step p { margin: 0; font-size: 36px; font-weight: 660; line-height: 1.24; color: #e2d4ec; }
.tip-pill {
  padding: 8px 22px; border-radius: 99px; border: 2px solid #f43f97;
  background: #330f2b; color: #f9a8d4; font-size: 24px; font-weight: 820; letter-spacing: .04em;
}
.tip-pill.lemon { border-color: #fde047; background: #2d260b; color: #fef08a; }
.tip-pill.cyan { border-color: #22d3ee; background: #0d2b38; color: #a5f3fc; }
.answer {
  background: #0b2420; border-radius: 20px; border: 2.5px solid #34d399; color: #6ee7b7; gap: 18px;
}
.answer .formula { font-size: 80px; color: #6ee7b7; }
.answer .formula.md { font-size: 56px; }
.answer .formula.sm { font-size: 46px; }
.answer .formula.xs { font-size: 40px; }
.answer p#answer-letter { font-size: 50px; color: #fde047; font-weight: 820; margin: 0; }
.trick-box {
  padding: 15px 22px; border-radius: 14px; border: 2px solid #f43f97;
  background: #230e2b; color: #fae8ff; font-size: 29px; font-weight: 720; line-height: 1.28;
  max-width: 780px;
}
.trick-box b { color: #67e8f9; letter-spacing: .04em; }

/* Timer, Captions & Progress (same proven coordinates as Batch 1-4) */
#timer { position: absolute; z-index: 4; top: 1474px; left: 56px; width: 882px; }
.timer-row { display: flex; align-items: center; justify-content: space-between; font-size: 36px; font-weight: 800; color: #f9a8d4; }
#seconds { position: relative; width: 92px; height: 68px; text-align: right; color: #67e8f9; font-size: 58px; font-variant-numeric: tabular-nums; }
#seconds span { position: absolute; right: 0; }
.timer-track, .progress { height: 8px; border-radius: 99px; background: #26122f; overflow: hidden; }
#timer-fill, #progress-fill {
  height: 100%; border-radius: inherit; transform-origin: left center;
  background: linear-gradient(90deg, #f43f97 0%, #22d3ee 60%, #fde047 100%);
}
#timer p { margin: 14px 0 0; font-size: 36px; color: #d4c3e0; }
#captions { position: absolute; z-index: 4; top: 1620px; left: 56px; width: 882px; height: 130px; }
.caption { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; font-size: 46px; font-weight: 760; line-height: 1.12; }
.caption div { padding: 12px 24px; border: 2px solid #f43f97; border-radius: 14px; background: #190d24; }
.progress { position: absolute; z-index: 4; top: 1774px; left: 56px; width: 882px; }
.katex { font-size: 1.04em; }
"""

THUMB_CSS = """* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; color: #fdf4ff; }
main {
  position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 14%, #4f1342, transparent 52%),
    radial-gradient(ellipse at 86% 84%, #0f3a4a, transparent 50%),
    #0e0814;
}
header { position: relative; z-index: 2; display: flex; flex-direction: column; align-items: flex-start; }
.pill {
  margin: 0 0 22px; padding: 10px 24px 10px 20px; border-radius: 6px 14px 14px 6px;
  border: 3px solid #f43f97; border-left: 8px solid #22d3ee;
  background: #230d2b; color: #f9a8d4;
  font-weight: 850; letter-spacing: .07em;
}
h1 { margin: 0; font-weight: 860; line-height: .96; letter-spacing: -.045em; color: #fdf4ff; }
.subtitle { margin: 18px 0 0; color: #67e8f9; font-weight: 780; letter-spacing: -.02em; }
.diagram { position: absolute; z-index: 1; }
.diagram text {
  paint-order: stroke; stroke: #140b1c; stroke-width: 7px; stroke-linejoin: round;
}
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
        M.kf(span, 'color', [[0, '#fdf4ff'], [Math.max(0, frame(word.start) - 1), '#fdf4ff'], [frame(word.start), '#fde047']]);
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
        <pattern id="mcGrid" width="32" height="32" patternUnits="userSpaceOnUse">
          <path d="M32 0H0V32" fill="none" stroke="rgba(244,63,151,0.13)" stroke-width="1.3"/>
        </pattern>
      </defs>
      <rect x="2" y="2" width="536" height="398" rx="24" fill="#140b1c" stroke="#f43f97" stroke-width="3.5"/>
      <rect x="2" y="2" width="536" height="398" rx="24" fill="url(#mcGrid)"/>
      <rect x="12" y="12" width="516" height="378" rx="17" fill="none" stroke="rgba(103,232,249,0.28)" stroke-width="1.5" stroke-dasharray="7 6"/>
      <path d="M22 40V22H40" fill="none" stroke="#22d3ee" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M500 22H518V40" fill="none" stroke="#f43f97" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M22 362V380H40" fill="none" stroke="#f43f97" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M500 380H518V362" fill="none" stroke="#22d3ee" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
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
        "slug": "latihan-04-soal-29",
        "num": "29",
        "sub_src": "Soal Latihan - 3",
        "page": "86",
        "h1": "Translasi<br>Garis Lurus",
        "thumb_sub": "Trik Lawan Tanda Instan!",
        "vo": [
            "Garis tiga eks kurang dua ye kurang sepuluh sama dengan nol digeser tiga satuan ke atas dan dua ke kiri. Mana persamaan barunya dalam dua belas detik?",
            "Catat vektor gesernya dulu! Dua ke kiri artinya minus dua, tiga ke atas artinya positif tiga. Jadi translasinya te minus dua koma tiga.",
            "Nah, untuk bayangan garis, jangan ketipu arah! Kita substitusi lawan tanda. Eks diganti eks tambah dua, ye diganti ye kurang tiga.",
            "Langsung masukin ke garis awal: tiga kali eks tambah dua, kurang dua kali ye kurang tiga, kurang sepuluh sama dengan nol.",
            "Bongkar konstantanya aja biar ngebut: enam tambah enam kurang sepuluh hasilnya positif dua! Jadi tiga eks kurang dua ye tambah dua sama dengan nol.",
            "Jawabannya B. Trik kilatnya, translasi garis itu selalu substitusi lawan tanda biar nggak nyangkut di opsi A.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Translasi garis g dua satuan ke kiri dan tiga satuan ke atas">
        <path class="axis" d="M40 244H470m-13-7 13 7-13 7M210 388V36m-7 13 7-13 7 13"/>
        <text x="454" y="280" class="axis-label" font-size="24">x</text>
        <text x="226" y="54" class="axis-label" font-size="24">y</text>
        <path class="line-mag" d="M168 380L396 152"/>
        <text x="350" y="294" class="mag" font-size="24">g awal</text>
        <g id="hl-shift">
          <path class="line-cyan" d="M62 342L318 86"/>
          <text x="114" y="128" class="cyan" font-size="24">g' hasil</text>
        </g>
        <g id="hl-vec">
          <path class="chalk-lemon" d="M294 254L238 254L238 170" pathLength="100"/>
          <polygon points="238,162 230,178 246,178" fill="#fde047"/>
          <text x="278" y="298" text-anchor="middle" class="lemon" font-size="22">← 2</text>
          <text x="176" y="218" text-anchor="middle" class="lemon" font-size="22">↑ 3</text>
        </g>
        <circle cx="294" cy="254" r="8" fill="#f43f97" stroke="#140b1c" stroke-width="2.5"/>
        <circle cx="238" cy="170" r="8" fill="#22d3ee" stroke="#140b1c" stroke-width="2.5"/>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIGESER</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="170" text-anchor="middle" fill="#fdf4ff" font-size="24">3x − 2y − 10 = 0</text>
        <text x="652" y="226" text-anchor="middle" fill="#67e8f9" font-size="24">↑ 3 satuan (+3)</text>
        <text x="652" y="272" text-anchor="middle" fill="#67e8f9" font-size="24">← 2 satuan (−2)</text>
        <rect x="536" y="302" width="232" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="23">g' = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis barunya?",
            "Catat vektor translasi",
            "<span class=\"smart-badge\">SMART</span> Pakai lawan tanda",
            "Substitusi ke garis awal",
            "Hitung konstantanya aja",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="3x - 2y - 22 = 0"></span></li>
          <li><b>B</b><span data-math="3x - 2y + 2 = 0"></span></li>
          <li><b>C</b><span data-math="3x - 2y - 10 = 0"></span></li>
          <li><b>D</b><span data-math="3x - 2y - 2 = 0"></span></li>
          <li><b>E</b><span data-math="3x - 2y + 22 = 0"></span></li>
        </ul>
        <div class="step">
          <div class="formula lg cyan" data-math="T = (-2,\\; +3)"></div>
          <p>2 satuan ke kiri = <b>−2</b><br>3 satuan ke atas = <b>+3</b></p>
        </div>
        <div class="step">
          <div class="formula md lemon" data-math="x \\to x + 2 \\quad \\text{dan} \\quad y \\to y - 3"></div>
          <span class="tip-pill">AWAS! Jangan pakai tanda searah (opsi A)</span>
        </div>
        <div class="step">
          <div class="formula sm" data-math="3(x + 2) - 2(y - 3) - 10 = 0"></div>
          <p>Bentuk koefisien <b>3x − 2y</b> tetap sama!</p>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="3x - 2y + (6 + 6 - 10) = 0"></div>
          <div class="formula lg lemon" data-math="3x - 2y + 2 = 0"></div>
        </div>
        <div class="step answer">
          <div class="formula sm" data-math="3x - 2y + 2 = 0"></div>
          <p id="answer-letter">JAWABAN B</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Translasi garis oleh (a, b) selalu ganti x → x − a dan y → y − b (lawan tanda)!</div>
        </div>""",
        "cues": [
            (1, "translasinya", "drawPath('#hl-vec', cue(1, 'translasinya'), starts[6], 20);"),
            (2, "lawan", "drawPath('#hl-shift', cue(2, 'lawan'), starts[6], 22);"),
        ],
        "emphasis": "translasi|lawan|substitusi|positif|dua|enam|sepuluh|B",
        "seo_titles": [
            "Translasi Garis Lurus ke Atas dan Kiri | Latihan TKA Matematika SMA",
            "Bayangan Garis oleh Translasi (a, b) | Bekal UTBK-SNBT",
            "Cara Cepat Menggeser Persamaan Garis Lurus | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan ini melatih kemampuan menentukan persamaan bayangan garis lurus setelah translasi untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Keterampilan transformasi aljabar dengan aturan lawan tanda ini juga berguna saat menghadapi soal Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "translasi garis lurus, pergeseran persamaan garis, lawan tanda translasi, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Garis digeser ke kiri & atas, kenapa banyak yang salah di tanda? Coba jawab dalam 12 detik!",
    },
    {
        "slug": "latihan-04-soal-30",
        "num": "30",
        "sub_src": "Soal Latihan - 3",
        "page": "86",
        "h1": "Garis &amp; Luas<br>Segitiga",
        "thumb_sub": "Pasang Rasio a &amp; b!",
        "vo": [
            "Garis bergradien minus tiga per empat membentuk segitiga luas dua puluh empat di kuadran satu. Apa persamaannya dalam dua belas detik?",
            "Dari gradien minus tiga per empat, langsung pasang rasio titik potong sumbu: be sama dengan tiga ka, aa sama dengan empat ka.",
            "Masukin ke rumus luas segitiga. Setengah kali empat ka kali tiga ka sama dengan dua puluh empat. Jadi enam ka kuadrat sama dengan dua puluh empat.",
            "Bagi enam dapat ka kuadrat empat. Karena di kuadran satu, ambil ka positif dua. Jangan sampai kejebak ambil minus!",
            "Artinya potong sumbu ye di be sama dengan enam, dan potong sumbu eks di delapan. Langsung dapat ye sama dengan minus tiga per empat eks tambah enam.",
            "Jawabannya B. Trik kilatnya, pakai rasio aa dan be dari gradien lalu cek kuadran satu biar tanda tambah enamnya aman.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga di kuadran I dengan luas 24 dan gradien -3/4">
        <path class="axis" d="M68 332H458m-13-7 13 7-13 7M116 382V38m-7 13 7-13 7 13"/>
        <text x="444" y="368" class="axis-label" font-size="24">x</text>
        <text x="86" y="54" class="axis-label" font-size="24">y</text>
        <polygon points="116,332 396,332 116,122" fill="rgba(244,63,151,0.18)" stroke="none"/>
        <path class="line-cyan" d="M90 102.5L428 356"/>
        <text x="206" y="274" text-anchor="middle" class="mag" font-size="27">L = 24</text>
        <g id="hl-ratio">
          <path class="chalk-lemon" d="M116 332L116 122" pathLength="100"/>
          <path class="chalk-lemon" d="M116 332L396 332" pathLength="100"/>
          <text x="80" y="226" text-anchor="middle" class="lemon" font-size="22">3k</text>
          <text x="256" y="370" text-anchor="middle" class="lemon" font-size="22">4k</text>
        </g>
        <g id="hl-pts">
          <circle cx="116" cy="122" r="9" fill="#22d3ee" stroke="#140b1c" stroke-width="2.5"/>
          <text x="150" y="114" class="cyan" font-size="22">(0, 6)</text>
          <circle cx="396" cy="332" r="9" fill="#22d3ee" stroke="#140b1c" stroke-width="2.5"/>
          <text x="396" y="370" text-anchor="middle" class="cyan" font-size="22">(8, 0)</text>
        </g>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="172" text-anchor="middle" fill="#67e8f9" font-size="25">m = −3/4</text>
        <text x="652" y="224" text-anchor="middle" fill="#fde047" font-size="25">Luas = 24 cm²</text>
        <text x="652" y="272" text-anchor="middle" fill="#fdf4ff" font-size="24">Kuadran I</text>
        <rect x="536" y="302" width="232" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="23">Persamaan = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garisnya?",
            "<span class=\"smart-badge\">SMART</span> Pasang rasio a, b",
            "Substitusi ke rumus luas",
            "Cari nilai k positif",
            "Tulis persamaan garis",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options frac" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="y = -\\tfrac{3}{4}x - 6"></span></li>
          <li><b>B</b><span data-math="y = -\\tfrac{3}{4}x + 6"></span></li>
          <li><b>C</b><span data-math="y + 3x = 6"></span></li>
          <li><b>D</b><span data-math="4y + 3x = 6"></span></li>
          <li><b>E</b><span data-math="3y + 4x = 6"></span></li>
        </ul>
        <div class="step">
          <div class="formula md cyan" data-math="m = -\\frac{b}{a} = -\\frac{3}{4}"></div>
          <div class="formula lg lemon" data-math="b = 3k,\\quad a = 4k"></div>
        </div>
        <div class="step">
          <div class="formula md" data-math="\\frac{1}{2}(4k)(3k) = 24"></div>
          <div class="formula lg cyan" data-math="6k^2 = 24"></div>
        </div>
        <div class="step">
          <div class="formula lg lemon" data-math="k^2 = 4 \\implies k = 2"></div>
          <span class="tip-pill">AWAS! Kuadran I wajib k &gt; 0 (bukan −6)</span>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="b = 3(2) = 6,\\quad a = 4(2) = 8"></div>
          <div class="formula lg mint" data-math="y = -\\frac{3}{4}x + 6"></div>
        </div>
        <div class="step answer">
          <div class="formula md" data-math="y = -\\frac{3}{4}x + 6"></div>
          <p id="answer-letter">JAWABAN B</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Pasang b = 3k dan a = 4k dari gradien, lalu cek kuadran I biar intersepnya positif!</div>
        </div>""",
        "cues": [
            (1, "rasio", "drawPath('#hl-ratio', cue(1, 'rasio'), starts[6], 22);"),
            (4, "enam", "drawPath('#hl-pts', cue(4, 'enam'), starts[6], 18);"),
        ],
        "emphasis": "gradien|rasio|luas|kuadran|positif|enam|delapan|B",
        "seo_titles": [
            "Persamaan Garis dari Gradien dan Luas Segitiga | Latihan TKA Matematika SMA",
            "Menghitung Intersep Garis dari Luas Kuadran I | Bekal UTBK-SNBT",
            "Soal Garis Lurus Luas Segitiga 24 cm² | Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini membahas cara menyusun persamaan garis lurus dari gradien dan luas segitiga di kuadran I untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Pemahaman hubungan gradien, titik potong sumbu, dan luas daerah ini relevan untuk Penalaran Matematika UTBK-SNBT.",
        "seo_tags": "garis lurus luas segitiga, gradien dan luas segitiga, kuadran I, TKA Matematika SMA, UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
        "seo_caption": "Modal gradien −3/4 dan luas 24, langsung ketemu garisnya pakai rasio! Coba 12 detik!",
    },
    {
        "slug": "latihan-04-soal-31",
        "num": "31",
        "sub_src": "Soal Latihan - 3",
        "page": "86",
        "h1": "Diagonal<br>Persegi Panjang",
        "thumb_sub": "Tukar Pasangan A &amp; C!",
        "vo": [
            "Persegi panjang AA BE CE DE sisinya sejajar sumbu, titik AA satu koma minus dua dan CE lima koma satu. Garis diagonal BE DE apa dalam dua belas detik?",
            "Karena sejajar sumbu, buat cari titik BE dan DE nggak perlu gambar ribet. Tinggal tukar pasangan koordinatnya! Dapat BE lima koma minus dua dan DE satu koma satu.",
            "Lanjut hitung gradien BE DE. Satu kurang minus dua dibagi satu kurang lima, hasilnya minus tiga per empat.",
            "Langsung ubah ke bentuk cepat! Gradien minus tiga per empat itu otomatis jadi tiga eks tambah empat ye sama dengan ce.",
            "Masukin titik DE satu koma satu: tiga kali satu tambah empat kali satu sama dengan tujuh. Pindah ke kiri, jadi tiga eks tambah empat ye kurang tujuh sama dengan nol.",
            "Jawabannya D. Trik kilatnya, tukar koordinat buat dapat diagonal lain, lalu hati-hati jangan ketuker koefisien kayak opsi A.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Persegi panjang ABCD dengan diagonal BD">
        <path class="axis" d="M48 190H454m-13-7 13 7-13 7M112 378V36m-7 13 7-13 7 13"/>
        <text x="440" y="226" class="axis-label" font-size="24">x</text>
        <text x="80" y="54" class="axis-label" font-size="24">y</text>
        <rect x="164" y="138" width="208" height="156" fill="rgba(34,211,238,0.12)" stroke="#67e8f9" stroke-width="4" stroke-dasharray="10 7"/>
        <g id="hl-diag">
          <path class="line-mag" d="M126 109.5L414 325.5"/>
          <path class="chalk-lemon" d="M164 138L372 294" pathLength="100"/>
        </g>
        <circle cx="164" cy="294" r="8" fill="#a792b5" stroke="#140b1c" stroke-width="2.5"/>
        <text x="152" y="334" text-anchor="middle" fill="#e2d4ec" font-size="21">A(1,−2)</text>
        <circle cx="372" cy="138" r="8" fill="#a792b5" stroke="#140b1c" stroke-width="2.5"/>
        <text x="372" y="114" text-anchor="middle" fill="#e2d4ec" font-size="21">C(5,1)</text>
        <g id="hl-bd">
          <circle cx="372" cy="294" r="9.5" fill="#fde047" stroke="#140b1c" stroke-width="2.5"/>
          <text x="382" y="338" text-anchor="middle" class="lemon" font-size="21">B(5,−2)</text>
          <circle cx="164" cy="138" r="9.5" fill="#fde047" stroke="#140b1c" stroke-width="2.5"/>
          <text x="168" y="112" text-anchor="middle" class="lemon" font-size="21">D(1,1)</text>
        </g>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#fdf4ff" font-size="23">Sisi ∥ sumbu X &amp; Y</text>
        <text x="652" y="218" text-anchor="middle" fill="#67e8f9" font-size="24">A(1, −2)</text>
        <text x="652" y="264" text-anchor="middle" fill="#67e8f9" font-size="24">C(5, 1)</text>
        <rect x="536" y="302" width="232" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="23">Diagonal BD = ?</text>
      </svg>""",
        "headings": [
            "Garis diagonal BD?",
            "<span class=\"smart-badge\">SMART</span> Tukar pasangan A &amp; C",
            "Hitung gradien BD",
            "Tulis bentuk cepat",
            "Masukin titik D(1, 1)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="4x + 3y - 7 = 0"></span></li>
          <li><b>B</b><span data-math="-3x + 4y + 11 = 0"></span></li>
          <li><b>C</b><span data-math="-4x + 3y + 11 = 0"></span></li>
          <li><b>D</b><span data-math="3x + 4y - 7 = 0"></span></li>
          <li><b>E</b><span data-math="3x + 4y - 5 = 0"></span></li>
        </ul>
        <div class="step">
          <div class="formula sm" data-math="A(1,-2),\\; C(5,1)"></div>
          <div class="formula md lemon" data-math="B(5,-2) \\quad \\text{dan} \\quad D(1,1)"></div>
          <p>Pasangkan absis &amp; ordinat silang!</p>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="m_{BD} = \\frac{1 - (-2)}{1 - 5} = -\\frac{3}{4}"></div>
        </div>
        <div class="step">
          <div class="formula lg lemon" data-math="3x + 4y = c"></div>
          <span class="tip-pill">AWAS! Jangan ketuker jadi 4x + 3y (opsi A)</span>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="3(1) + 4(1) = 7"></div>
          <div class="formula lg mint" data-math="3x + 4y - 7 = 0"></div>
        </div>
        <div class="step answer">
          <div class="formula sm" data-math="3x + 4y - 7 = 0"></div>
          <p id="answer-letter">JAWABAN D</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Gradien −3/4 langsung tulis 3x + 4y = c, lalu uji titik D(1, 1)!</div>
        </div>""",
        "cues": [
            (1, "tukar", "drawPath('#hl-bd', cue(1, 'tukar'), starts[6], 18);"),
            (2, "gradien", "drawPath('#hl-diag', cue(2, 'gradien'), starts[6], 20);"),
        ],
        "emphasis": "diagonal|tukar|gradien|bentuk|tujuh|koefisien|D",
        "seo_titles": [
            "Persamaan Diagonal Persegi Panjang dari 2 Titik | Latihan TKA Matematika SMA",
            "Cari Garis Diagonal BD dari Sudut A dan C | Bekal UTBK-SNBT",
            "Trik Cepat Persamaan Garis Diagonal Persegi Panjang | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan ini melatih cara menentukan persamaan garis diagonal persegi panjang dari dua titik sudut berhadapan untuk TKA Matematika SMA dan ujian sekolah SMA. Kemampuan membaca posisi titik pada bidang koordinat dan mengubah gradien ke bentuk umum juga penting untuk Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "diagonal persegi panjang, persamaan garis dua titik, koordinat kartesius, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Cuma dikasih A dan C, opsi A jebakan maut karena sama-sama lewat D(1,1)! Coba 12 detik!",
    },
    {
        "slug": "latihan-04-soal-32",
        "num": "32",
        "sub_src": "Soal Latihan - 3",
        "page": "87",
        "h1": "Titik Potong<br>Garis Tinggi",
        "thumb_sub": "Triple 6-8-10 + Sumbu Y!",
        "vo": [
            "Segitiga AA BE CE punya AA enam koma nol, BE nol koma delapan, CE di sumbu eks negatif, dan AA BE sama dengan AA CE. Mana titik potong garis tingginya dalam dua belas detik?",
            "Liat segitiga AA OO BE: siku-siku dengan enam dan delapan, otomatis miringnya AA BE sepuluh! Jadi AA CE juga sepuluh, maka titik CE di minus empat koma nol.",
            "Garis tinggi pertama gratis banget! Dari BE tegak lurus ke alas sumbu eks, itu jelas sumbu ye alias eks sama dengan nol.",
            "Lanjut gradien sisi BE CE: delapan dibagi empat sama dengan dua. Jadi garis tinggi dari AA gradiennya minus setengah.",
            "Persamaannya ye sama dengan minus setengah kali eks kurang enam. Karena potong sumbu ye, masukin eks nol, dapat ye sama dengan tiga!",
            "Jawabannya D, yaitu nol koma tiga. Trik kilatnya, pakai garis tinggi yang nempel sumbu biar hitungan langsung beres.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga ABC dengan titik potong garis tinggi H(0,3)">
        <path class="axis" d="M40 318H466m-13-7 13 7-13 7M204 384V34m-7 13 7-13 7 13"/>
        <text x="452" y="354" class="axis-label" font-size="24">x</text>
        <text x="220" y="54" class="axis-label" font-size="24">y</text>
        <polygon points="84,318 204,78 384,318" fill="rgba(244,63,151,0.16)" stroke="#f43f97" stroke-width="5"/>
        <g id="hl-alt1">
          <path class="chalk-cyan" d="M204 78L204 318" pathLength="100"/>
          <path class="chalk-cyan" d="M204 298H224V318" pathLength="100"/>
        </g>
        <g id="hl-alt2">
          <path class="chalk-lemon" d="M384 318L132 192" pathLength="100"/>
        </g>
        <g id="hl-h">
          <circle cx="204" cy="228" r="10" fill="#34d399" stroke="#140b1c" stroke-width="2.5"/>
          <text x="256" y="218" class="mint" font-size="23">H(0, 3)</text>
        </g>
        <circle cx="84" cy="318" r="8" fill="#67e8f9" stroke="#140b1c" stroke-width="2.5"/>
        <text x="86" y="362" text-anchor="middle" class="cyan" font-size="22">C(−4, 0)</text>
        <circle cx="384" cy="318" r="8" fill="#f9a8d4" stroke="#140b1c" stroke-width="2.5"/>
        <text x="384" y="362" text-anchor="middle" class="mag" font-size="22">A(6, 0)</text>
        <circle cx="204" cy="78" r="8" fill="#f9a8d4" stroke="#140b1c" stroke-width="2.5"/>
        <text x="256" y="84" class="mag" font-size="22">B(0, 8)</text>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#fdf4ff" font-size="24">A(6, 0) · B(0, 8)</text>
        <text x="652" y="216" text-anchor="middle" fill="#67e8f9" font-size="24">C di sumbu X⁻</text>
        <text x="652" y="266" text-anchor="middle" fill="#fde047" font-size="24">AB = AC (= 10)</text>
        <rect x="526" y="302" width="252" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="22">Titik tinggi = ?</text>
      </svg>""",
        "headings": [
            "Titik potong garis tinggi?",
            "Triple 6–8–10 → titik C",
            "<span class=\"smart-badge\">SMART</span> Garis tinggi = sumbu Y",
            "Gradien tinggi dari A",
            "Potong di x = 0",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span>(0, 4)</span></li>
          <li><b>B</b><span>(4, 0)</span></li>
          <li><b>C</b><span>(3, 3)</span></li>
          <li><b>D</b><span>(0, 3)</span></li>
          <li><b>E</b><span>(3, 0)</span></li>
        </ul>
        <div class="step">
          <div class="formula md cyan" data-math="AB = \\sqrt{6^2 + 8^2} = 10"></div>
          <div class="formula lg lemon" data-math="C = (6 - 10,\\; 0) = (-4,\\; 0)"></div>
        </div>
        <div class="step">
          <div class="formula lg cyan" data-math="\\text{Tinggi dari } B: \\; x = 0"></div>
          <p>Alas AC ada di sumbu X, jadi garis tinggi dari B tepat sumbu Y!</p>
        </div>
        <div class="step">
          <div class="formula md" data-math="m_{BC} = \\frac{8 - 0}{0 - (-4)} = 2"></div>
          <div class="formula lg lemon" data-math="m_{\\perp BC} = -\\frac{1}{2}"></div>
        </div>
        <div class="step">
          <div class="formula sm cyan" data-math="y = -\\frac{1}{2}(x - 6)"></div>
          <div class="formula md mint" data-math="x = 0 \\implies y = 3"></div>
          <span class="tip-pill">AWAS! C bukan (−6, 0) &amp; jangan ketuker (3, 0)</span>
        </div>
        <div class="step answer">
          <div class="formula xl">(0, 3)</div>
          <p id="answer-letter">JAWABAN D</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Manfaatkan sumbu Y sebagai salah satu garis tinggi, cukup potong di x = 0!</div>
        </div>""",
        "cues": [
            (2, "sumbu", "drawPath('#hl-alt1', cue(2, 'sumbu'), starts[6], 20);"),
            (3, "tinggi", "drawPath('#hl-alt2', cue(3, 'tinggi'), starts[6], 20);"),
            (4, "tiga", "drawPath('#hl-h', cue(4, 'tiga'), starts[6], 18);"),
        ],
        "emphasis": "sepuluh|minus|sumbu|gradien|setengah|tiga|D",
        "seo_titles": [
            "Koordinat Titik Potong Garis Tinggi Segitiga | Latihan TKA Matematika SMA",
            "Cari Ortosenter Segitiga di Bidang Koordinat | Bekal UTBK-SNBT",
            "Soal Garis Tinggi Segitiga Sama Kaki AB = AC | Ujian Sekolah SMA",
        ],
        "seo_open": "Pembahasan ini mengulas cara cepat mencari titik potong garis-garis tinggi segitiga pada bidang kartesius untuk TKA Matematika SMA dan ujian sekolah SMA. Memanfaatkan simetri sumbu dan sifat garis tegak lurus sangat membantu efisiensi pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "titik potong garis tinggi, ortosenter segitiga, garis tegak lurus, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Segitiga nempel di sumbu koordinat, titik potong garis tingginya jadi super singkat! Coba 12 detik!",
    },
    {
        "slug": "latihan-04-soal-33",
        "num": "33",
        "sub_src": "Soal Latihan - 3",
        "page": "87",
        "h1": "Segitiga Sama<br>Kaki &amp; Garis QR",
        "thumb_sub": "Rumus Kilat bx + ay = ab!",
        "vo": [
            "Segitiga pe qi er sama kaki dengan pe qi sama dengan pe er sepuluh. Titik pe di minus delapan koma nol dan qi di sumbu ye. Garis qi er apa dalam dua belas detik?",
            "Liat segitiga siku-siku pe oo qi! Alas delapan dan miring sepuluh, langsung pakai triple enam delapan sepuluh. Dapat titik qi di nol koma enam!",
            "Sekarang cari titik er. Karena panjang pe er sepuluh dari minus delapan, tinggal tambah sepuluh aja. Minus delapan tambah sepuluh jadi er dua koma nol.",
            "Karena garis qi er motong sumbu eks di dua dan sumbu ye di enam, pakai rumus kilat! Enam eks tambah dua ye sama dengan enam kali dua, yaitu dua belas.",
            "Sederhanain bagi dua semua ruas, terus pindahin ke kiri. Langsung dapat tiga eks tambah ye kurang enam sama dengan nol.",
            "Jawabannya D. Trik kilatnya, ukur panjang pe er dari minus delapan bukan dari nol, terus pakai be eks tambah aa ye sama dengan aa be.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga sama kaki PQR dengan P(-8,0), Q(0,6), dan R(2,0)">
        <path class="axis" d="M36 300H468m-13-7 13 7-13 7M322 384V34m-7 13 7-13 7 13"/>
        <text x="454" y="336" class="axis-label" font-size="24">x</text>
        <text x="338" y="54" class="axis-label" font-size="24">y</text>
        <polygon points="82,300 322,120 382,300" fill="rgba(34,211,238,0.16)" stroke="#67e8f9" stroke-width="5"/>
        <g id="hl-qr">
          <path class="line-mag" d="M300 54L404 366"/>
          <path class="chalk-lemon" d="M322 120L382 300" pathLength="100"/>
        </g>
        <circle cx="82" cy="300" r="8.5" fill="#f9a8d4" stroke="#140b1c" stroke-width="2.5"/>
        <text x="90" y="344" text-anchor="middle" class="mag" font-size="22">P(−8, 0)</text>
        <g id="hl-q">
          <circle cx="322" cy="120" r="9.5" fill="#fde047" stroke="#140b1c" stroke-width="2.5"/>
          <text x="272" y="106" text-anchor="middle" class="lemon" font-size="22">Q(0, 6)</text>
        </g>
        <g id="hl-r">
          <circle cx="382" cy="300" r="9.5" fill="#fde047" stroke="#140b1c" stroke-width="2.5"/>
          <text x="400" y="344" text-anchor="middle" class="lemon" font-size="22">R(2, 0)</text>
        </g>
        <text x="192" y="190" text-anchor="middle" class="cyan" font-size="22">10</text>
        <text x="228" y="286" text-anchor="middle" class="cyan" font-size="22">10</text>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#fdf4ff" font-size="24">PQ = PR = 10</text>
        <text x="652" y="218" text-anchor="middle" fill="#f9a8d4" font-size="24">P(−8, 0) di sumbu X</text>
        <text x="652" y="268" text-anchor="middle" fill="#67e8f9" font-size="24">Q di sumbu Y</text>
        <rect x="536" y="302" width="232" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="23">Garis QR = ?</text>
      </svg>""",
        "headings": [
            "Persamaan garis QR?",
            "Triple 6–8–10 → titik Q",
            "Geser 10 dari P → titik R",
            "<span class=\"smart-badge\">SMART</span> Rumus potong sumbu",
            "Bagi 2 &amp; rapikan",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="4x - 3y + 24 = 0"></span></li>
          <li><b>B</b><span data-math="4x + 3y + 24 = 0"></span></li>
          <li><b>C</b><span data-math="3x - 4y + 32 = 0"></span></li>
          <li><b>D</b><span data-math="3x + y - 6 = 0"></span></li>
          <li><b>E</b><span data-math="3x + 4y + 8 = 0"></span></li>
        </ul>
        <div class="step">
          <div class="formula md cyan" data-math="OQ = \\sqrt{10^2 - 8^2} = 6"></div>
          <div class="formula lg lemon" data-math="Q(0,\\; 6)"></div>
        </div>
        <div class="step">
          <div class="formula lg cyan" data-math="x_R = -8 + 10 = 2"></div>
          <div class="formula md lemon" data-math="R(2,\\; 0)"></div>
          <span class="tip-pill">AWAS! Ukur PR = 10 dari P(−8, 0), bukan dari O!</span>
        </div>
        <div class="step">
          <div class="formula md" data-math="bx + ay = ab"></div>
          <div class="formula lg lemon" data-math="6x + 2y = 12"></div>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="6x + 2y = 12 \\quad (\\div 2)"></div>
          <div class="formula lg mint" data-math="3x + y - 6 = 0"></div>
        </div>
        <div class="step answer">
          <div class="formula sm" data-math="3x + y - 6 = 0"></div>
          <p id="answer-letter">JAWABAN D</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Garis lewat (a, 0) dan (0, b) langsung tulis bx + ay = ab!</div>
        </div>""",
        "cues": [
            (1, "enam", "drawPath('#hl-q', cue(1, 'enam'), starts[6], 16);"),
            (2, "dua", "drawPath('#hl-r', cue(2, 'dua'), starts[6], 16);"),
            (3, "kilat", "drawPath('#hl-qr', cue(3, 'kilat'), starts[6], 20);"),
        ],
        "emphasis": "sepuluh|triple|enam|dua|kilat|sederhanain|D",
        "seo_titles": [
            "Persamaan Garis QR pada Segitiga Sama Kaki | Latihan TKA Matematika SMA",
            "Rumus Cepat Garis Potong Sumbu bx + ay = ab | Bekal UTBK-SNBT",
            "Menentukan Garis dari Segitiga PQR Sama Kaki | Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini membahas cara menemukan koordinat segitiga sama kaki dengan triple Pythagoras lalu menyusun persamaan garis QR untuk TKA Matematika SMA dan ujian sekolah SMA. Rumus cepat garis potong sumbu sangat berguna untuk menghemat waktu pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "segitiga sama kaki persamaan garis, rumus bx + ay = ab, triple pythagoras, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Hati-hati ukur PR = 10 dari P(−8,0), bukan dari titik asal! Bisa jawab dalam 12 detik?",
    },
    {
        "slug": "latihan-04-soal-34",
        "num": "34",
        "sub_src": "Soal Latihan - 3",
        "page": "87",
        "h1": "Titik Berat<br>Segitiga OAB",
        "thumb_sub": "Rata-Rata 3 Titik Sudut!",
        "vo": [
            "Segitiga OO AA BE sama kaki dengan OO AA sama dengan OO BE. Titik OO di nol koma nol, AA di tiga koma empat, BE di sumbu eks positif. Mana titik beratnya dalam dua belas detik?",
            "Cari panjang OO AA dulu pakai triple tiga empat lima! Absis tiga dan ordinat empat, otomatis miringnya lima.",
            "Karena OO BE sama dengan OO AA sama dengan lima, posisi BE pasti di lima koma nol! Jangan kejebak ngira BE di tiga koma nol.",
            "Sekarang tinggal pakai rumus titik berat, yaitu rata-rata ketiga titik sudutnya! Buat eks: nol tambah tiga tambah lima bagi tiga.",
            "Buat ye: nol tambah empat tambah nol bagi tiga. Jadilah delapan per tiga koma empat per tiga.",
            "Jawabannya D. Trik kilatnya, titik berat itu rata-rata tiga sudut, dan cek urutan eks dulu baru ye biar nggak ketuker opsi A.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga sama kaki OAB dengan titik berat G(8/3, 4/3)">
        <path class="axis" d="M48 318H458m-13-7 13 7-13 7M96 378V38m-7 13 7-13 7 13"/>
        <text x="444" y="354" class="axis-label" font-size="24">x</text>
        <text x="64" y="54" class="axis-label" font-size="24">y</text>
        <polygon points="96,318 264,94 376,318" fill="rgba(244,63,151,0.16)" stroke="#f43f97" stroke-width="5"/>
        <line x1="264" y1="94" x2="236" y2="318" stroke="rgba(103,232,249,0.5)" stroke-width="3" stroke-dasharray="8 6"/>
        <line x1="96" y1="318" x2="320" y2="206" stroke="rgba(103,232,249,0.5)" stroke-width="3" stroke-dasharray="8 6"/>
        <circle cx="96" cy="318" r="8" fill="#e2d4ec" stroke="#140b1c" stroke-width="2.5"/>
        <text x="98" y="362" text-anchor="middle" fill="#e2d4ec" font-size="22">O(0, 0)</text>
        <circle cx="264" cy="94" r="9" fill="#f9a8d4" stroke="#140b1c" stroke-width="2.5"/>
        <text x="264" y="72" text-anchor="middle" class="mag" font-size="22">A(3, 4)</text>
        <g id="hl-b">
          <circle cx="376" cy="318" r="9.5" fill="#fde047" stroke="#140b1c" stroke-width="2.5"/>
          <text x="382" y="362" text-anchor="middle" class="lemon" font-size="22">B(5, 0)</text>
        </g>
        <g id="hl-g">
          <circle cx="245.3" cy="243.3" r="10.5" fill="#34d399" stroke="#140b1c" stroke-width="2.5"/>
          <text x="246" y="218" text-anchor="middle" class="mint" font-size="22">G(8/3, 4/3)</text>
        </g>
        <text x="156" y="190" text-anchor="middle" class="cyan" font-size="22">5</text>
        <text x="236" y="302" text-anchor="middle" class="cyan" font-size="22">5</text>
        <rect x="498" y="50" width="308" height="320" rx="16" fill="#1d0e28" stroke="#7d2658" stroke-width="2.5"/>
        <text x="652" y="98" text-anchor="middle" class="mag" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="116" x2="776" y2="116" stroke="#7d2658" stroke-width="2"/>
        <text x="652" y="166" text-anchor="middle" fill="#fdf4ff" font-size="24">O(0, 0) · A(3, 4)</text>
        <text x="652" y="218" text-anchor="middle" fill="#67e8f9" font-size="24">OA = OB (= 5)</text>
        <text x="652" y="268" text-anchor="middle" fill="#fde047" font-size="24">B di sumbu X⁺</text>
        <rect x="532" y="302" width="240" height="48" rx="10" fill="#2d260b" stroke="#fde047" stroke-width="2"/>
        <text x="652" y="335" text-anchor="middle" class="lemon" font-size="23">Titik berat = ?</text>
      </svg>""",
        "headings": [
            "Koordinat titik berat?",
            "Triple 3–4–5 → panjang OA",
            "Tentukan koordinat B",
            "<span class=\"smart-badge\">SMART</span> Rata-rata absis (x)",
            "Rata-rata ordinat (y)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options frac" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="\\left(\\tfrac{4}{3},\\; \\tfrac{8}{3}\\right)"></span></li>
          <li><b>B</b><span data-math="\\left(\\tfrac{4}{3},\\; \\tfrac{2}{3}\\right)"></span></li>
          <li><b>C</b><span data-math="\\left(\\tfrac{2}{3},\\; \\tfrac{8}{3}\\right)"></span></li>
          <li><b>D</b><span data-math="\\left(\\tfrac{8}{3},\\; \\tfrac{4}{3}\\right)"></span></li>
          <li><b>E</b><span data-math="\\left(\\tfrac{8}{3},\\; \\tfrac{2}{3}\\right)"></span></li>
        </ul>
        <div class="step">
          <div class="formula lg cyan" data-math="OA = \\sqrt{3^2 + 4^2} = 5"></div>
          <p>Triple Pythagoras klasik: <b>3 – 4 – 5</b></p>
        </div>
        <div class="step">
          <div class="formula md lemon" data-math="OB = OA = 5 \\implies B(5,\\; 0)"></div>
          <span class="tip-pill">AWAS! B bukan (3, 0), karena OA = OB</span>
        </div>
        <div class="step">
          <div class="formula md cyan" data-math="x_G = \\frac{0 + 3 + 5}{3} = \\frac{8}{3}"></div>
          <p>Rumus titik berat = rata-rata 3 sudut!</p>
        </div>
        <div class="step">
          <div class="formula md lemon" data-math="y_G = \\frac{0 + 4 + 0}{3} = \\frac{4}{3}"></div>
          <div class="formula md mint" data-math="G\\left(\\frac{8}{3},\\; \\frac{4}{3}\\right)"></div>
        </div>
        <div class="step answer">
          <div class="formula md" data-math="\\left(\\frac{8}{3},\\; \\frac{4}{3}\\right)"></div>
          <p id="answer-letter">JAWABAN D</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Titik berat = (x₁+x₂+x₃)/3, (y₁+y₂+y₃)/3. Jangan ketuker X dan Y!</div>
        </div>""",
        "cues": [
            (2, "lima", "drawPath('#hl-b', cue(2, 'lima'), starts[6], 18);"),
            (3, "rumus", "drawPath('#hl-g', cue(3, 'rumus'), starts[6], 18);"),
        ],
        "emphasis": "triple|lima|berat|delapan|empat|ketuker|D",
        "seo_titles": [
            "Koordinat Titik Berat Segitiga Sama Kaki | Latihan TKA Matematika SMA",
            "Rumus Cepat Titik Berat dari 3 Titik Sudut | Bekal UTBK-SNBT",
            "Cara Mencari Titik Berat Segitiga OAB | Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan ini menjelaskan cara menentukan koordinat titik berat segitiga sama kaki dengan triple Pythagoras dan rata-rata koordinat untuk TKA Matematika SMA dan ujian sekolah SMA. Keterampilan geometri koordinat ini juga membantu mempercepat penyelesaian soal Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "titik berat segitiga, koordinat titik berat, triple 3 4 5, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Jangan sampai ngira B(3,0) atau ketuker X dan Y di opsi A! Bisa jawab dalam 12 detik?",
    },
    {
        "slug": "latihan-04-soal-35",
        "num": "35",
        "sub_src": "Soal Latihan - 3",
        "page": "87",
        "h1": "SPLDV &amp; Syarat<br>Bilangan Bulat",
        "thumb_sub": "Cek Kelipatan 5 Instan!",
        "vo": [
            "Dua eks kurang tiga ye sama dengan tiga belas dan tiga eks tambah dua ye sama dengan be. Jika eks dan ye bulat dan en kuadrat sama dengan eks tambah ye, pernyataan mana yang benar dalam dua belas detik?",
            "Eliminasi dulu biar dapat bentuk bersih! Kita dapat eks sama dengan dua tambah tiga be per tiga belas, dan ye sama dengan dua be per tiga belas kurang tiga.",
            "Agar eks dan ye bulat, wajib be kelipatan tiga belas. Tulis be sama dengan tiga belas ka. Dari batas satu sampai seratus, ka hanya boleh satu sampai tujuh.",
            "Sekarang jumlahin eks dan ye! En kuadrat sama dengan lima ka kurang satu. Pindahin satunya ke kiri, jadi en kuadrat tambah satu wajib kelipatan lima.",
            "Cek satu-satu pilihan en! Empat jadi tujuh belas, salah. Tiga jadi sepuluh, benar karena ka dua. Satu jadi dua, salah. Dua jadi lima, benar karena ka satu.",
            "Jawabannya C, yaitu dua dan empat benar. Trik kilatnya, ubah syarat bulat jadi uji kelipatan lima pada en kuadrat tambah satu.",
        ],
        "visual": """
      <div class="info-card compact">
        <span class="info-tag">SPLDV</span>
        <div class="info-math md" data-math="2x - 3y = 13 \\quad \\text{dan} \\quad 3x + 2y = b"></div>
      </div>
      <div class="info-card cyan-b compact">
        <span class="info-tag cyan">SYARAT</span>
        <div class="info-math md" data-math="n^2 = x + y,\\quad x, y, b \\in \\mathbb{Z}"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill">1 ≤ b ≤ 100</span>
        <span class="cond-pill mag">Nilai n yang memenuhi?</span>
      </div>
      <div class="stmt-grid">
        <div class="stmt-pill"><b>(1)</b>4</div>
        <div class="stmt-pill"><b>(2)</b>3</div>
        <div class="stmt-pill"><b>(3)</b>1</div>
        <div class="stmt-pill"><b>(4)</b>2</div>
      </div>""",
        "headings": [
            "Pernyataan yang benar?",
            "Eliminasi ke bentuk b",
            "Batas kelipatan 13",
            "<span class=\"smart-badge\">SMART</span> Uji kelipatan 5",
            "Cek pernyataan (1)–(4)",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack tall" aria-label="Pilihan jawaban">
          <li><b>A</b><span>(1), (2), (3) benar</span></li>
          <li><b>B</b><span>(1), (3) benar</span></li>
          <li><b>C</b><span>(2), (4) benar</span></li>
          <li><b>D</b><span>(4) benar</span></li>
          <li><b>E</b><span>(1), (2), (3), (4) benar</span></li>
        </ul>
        <div class="step">
          <div class="formula sm cyan" data-math="x = 2 + \\frac{3b}{13}, \\quad y = \\frac{2b}{13} - 3"></div>
          <p>Eliminasi SPLDV langsung pisahkan pecahan <b>b/13</b>!</p>
        </div>
        <div class="step">
          <div class="formula md lemon" data-math="b = 13k \\quad (1 \\le k \\le 7)"></div>
          <span class="tip-pill">AWAS! Wajib cek batas 1 ≤ b ≤ 100</span>
        </div>
        <div class="step">
          <div class="formula md" data-math="n^2 = x + y = 5k - 1"></div>
          <div class="formula lg cyan" data-math="n^2 + 1 = 5k \\; (\\text{kelipatan } 5)"></div>
        </div>
        <div class="step">
          <div class="formula sm" data-math="(1)\\; 4^2+1=17\\;\\times \\qquad (2)\\; 3^2+1=10\\;\\checkmark"></div>
          <div class="formula sm mint" data-math="(3)\\; 1^2+1=2\\;\\times \\qquad (4)\\; 2^2+1=5\\;\\checkmark"></div>
          <p>k = 2 &amp; k = 1 sama-sama di rentang 1 ≤ k ≤ 7!</p>
        </div>
        <div class="step answer">
          <div class="formula md">(2) dan (4) benar</div>
          <p id="answer-letter">JAWABAN C</p>
          <div class="trick-box"><b>TRIK KILAT:</b> Ubah n² = 5k − 1 jadi n² + 1 kelipatan 5, lalu cek rentang k ≤ 7!</div>
        </div>""",
        "cues": [],
        "emphasis": "eliminasi|kelipatan|batas|kuadrat|sepuluh|lima|benar|C",
        "seo_titles": [
            "SPLDV dengan Syarat Bilangan Bulat | Latihan TKA Matematika SMA",
            "Trik Cepat Cek Nilai n dari n² = x + y | Bekal UTBK-SNBT",
            "Soal SPLDV Batas 1 ≤ b ≤ 100 | Ujian Sekolah SMA",
        ],
        "seo_open": "Pembahasan ini melatih strategi menyelesaikan SPLDV dengan syarat solusi bilangan bulat dan batas parameter untuk TKA Matematika SMA dan ujian sekolah SMA. Penalaran keterbagian dan eliminasi cepat seperti ini sangat relevan untuk Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_tags": "SPLDV bilangan bulat, keterbagian kelipatan 5, nilai n kuadrat, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "seo_caption": "Soal tipe pernyataan (1)(2)(3)(4) ini kelihatan seram, padahal cukup cek kelipatan 5! Coba 12 detik!",
    },
]

THUMB_SVGS = {
    "29": """
      <path d="M56 266H328M166 364V66" fill="none" stroke="#a792b5" stroke-width="5" stroke-linecap="round"/>
      <path d="M132 356L310 178" fill="none" stroke="#f43f97" stroke-width="11" stroke-linecap="round"/>
      <path d="M62 310L256 116" fill="none" stroke="#22d3ee" stroke-width="11" stroke-linecap="round"/>
      <path d="M232 256H186V186" fill="none" stroke="#fde047" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="186,174 176,194 196,194" fill="#fde047"/>
      <circle cx="232" cy="256" r="10" fill="#f43f97"/>
      <circle cx="186" cy="186" r="10" fill="#22d3ee"/>
      <rect x="352" y="138" width="144" height="114" rx="16" fill="#230d2b" stroke="#fde047" stroke-width="3.5"/>
      <text x="424" y="186" text-anchor="middle" fill="#67e8f9" font-size="27" font-weight="860">T(−2, 3)</text>
      <text x="424" y="228" text-anchor="middle" fill="#fde047" font-size="23" font-weight="850">Lawan!</text>""",
    "30": """
      <path d="M56 322H362M98 364V58" fill="none" stroke="#a792b5" stroke-width="5" stroke-linecap="round"/>
      <polygon points="98,322 330,322 98,148" fill="rgba(244,63,151,0.22)"/>
      <path d="M74 130L356 341.5" fill="none" stroke="#22d3ee" stroke-width="11" stroke-linecap="round"/>
      <circle cx="98" cy="148" r="10" fill="#fde047"/>
      <circle cx="330" cy="322" r="10" fill="#fde047"/>
      <text x="176" y="274" text-anchor="middle" fill="#f9a8d4" font-size="38" font-weight="880">L = 24</text>
      <text x="134" y="136" fill="#67e8f9" font-size="27" font-weight="850">3k</text>
      <text x="220" y="362" text-anchor="middle" fill="#67e8f9" font-size="27" font-weight="850">4k</text>
      <rect x="356" y="96" width="144" height="92" rx="16" fill="#230d2b" stroke="#f43f97" stroke-width="3.5"/>
      <text x="428" y="152" text-anchor="middle" fill="#fde047" font-size="29" font-weight="860">m = −3/4</text>""",
    "31": """
      <rect x="116" y="114" width="308" height="194" fill="rgba(34,211,238,0.14)" stroke="#67e8f9" stroke-width="6" stroke-dasharray="12 8"/>
      <path d="M78 90L462 332" fill="none" stroke="#f43f97" stroke-width="11" stroke-linecap="round"/>
      <circle cx="116" cy="308" r="12" fill="#e2d4ec"/>
      <text x="112" y="356" text-anchor="middle" fill="#e2d4ec" font-size="28" font-weight="850">A</text>
      <circle cx="424" cy="114" r="12" fill="#e2d4ec"/>
      <text x="424" y="88" text-anchor="middle" fill="#e2d4ec" font-size="28" font-weight="850">C</text>
      <circle cx="424" cy="308" r="13" fill="#fde047"/>
      <text x="424" y="356" text-anchor="middle" fill="#fde047" font-size="28" font-weight="850">B</text>
      <circle cx="116" cy="114" r="13" fill="#fde047"/>
      <text x="112" y="88" text-anchor="middle" fill="#fde047" font-size="28" font-weight="850">D</text>
      <rect x="206" y="168" width="128" height="64" rx="14" fill="#230d2b" stroke="#fde047" stroke-width="3.5"/>
      <text x="270" y="211" text-anchor="middle" fill="#f9a8d4" font-size="30" font-weight="880">BD = ?</text>""",
    "32": """
      <path d="M52 316H486M228 368V48" fill="none" stroke="#a792b5" stroke-width="5" stroke-linecap="round"/>
      <polygon points="108,316 228,84 408,316" fill="rgba(244,63,151,0.18)" stroke="#f43f97" stroke-width="7"/>
      <path d="M228 84V316" fill="none" stroke="#22d3ee" stroke-width="8" stroke-linecap="round"/>
      <path d="M408 316L156 206" fill="none" stroke="#fde047" stroke-width="8" stroke-linecap="round"/>
      <circle cx="228" cy="238" r="14" fill="#34d399" stroke="#140b1c" stroke-width="4"/>
      <text x="258" y="220" fill="#6ee7b7" font-size="31" font-weight="880">H = ?</text>
      <text x="108" y="358" text-anchor="middle" fill="#67e8f9" font-size="26" font-weight="850">C</text>
      <text x="408" y="358" text-anchor="middle" fill="#f9a8d4" font-size="26" font-weight="850">A(6,0)</text>
      <text x="276" y="84" fill="#f9a8d4" font-size="26" font-weight="850">B(0,8)</text>""",
    "33": """
      <path d="M44 300H492M342 366V48" fill="none" stroke="#a792b5" stroke-width="5" stroke-linecap="round"/>
      <polygon points="92,300 342,118 412,300" fill="rgba(34,211,238,0.18)" stroke="#67e8f9" stroke-width="7"/>
      <path d="M318 66L438 358" fill="none" stroke="#f43f97" stroke-width="10" stroke-linecap="round"/>
      <circle cx="92" cy="300" r="11" fill="#f9a8d4"/>
      <text x="106" y="346" text-anchor="middle" fill="#f9a8d4" font-size="26" font-weight="850">P(−8,0)</text>
      <circle cx="342" cy="118" r="12" fill="#fde047"/>
      <text x="288" y="106" text-anchor="middle" fill="#fde047" font-size="26" font-weight="850">Q</text>
      <circle cx="412" cy="300" r="12" fill="#fde047"/>
      <text x="458" y="338" text-anchor="middle" fill="#fde047" font-size="28" font-weight="860">R</text>
      <text x="200" y="190" text-anchor="middle" fill="#67e8f9" font-size="28" font-weight="850">10</text>
      <text x="248" y="286" text-anchor="middle" fill="#67e8f9" font-size="28" font-weight="850">10</text>""",
    "34": """
      <path d="M56 320H476M98 366V54" fill="none" stroke="#a792b5" stroke-width="5" stroke-linecap="round"/>
      <polygon points="98,320 278,94 398,320" fill="rgba(244,63,151,0.18)" stroke="#f43f97" stroke-width="7"/>
      <line x1="278" y1="94" x2="248" y2="320" stroke="#22d3ee" stroke-width="5" stroke-dasharray="9 7"/>
      <line x1="98" y1="320" x2="338" y2="207" stroke="#22d3ee" stroke-width="5" stroke-dasharray="9 7"/>
      <circle cx="258" cy="244" r="15" fill="#34d399" stroke="#140b1c" stroke-width="4"/>
      <text x="258" y="210" text-anchor="middle" fill="#6ee7b7" font-size="30" font-weight="880">G = ?</text>
      <text x="278" y="76" text-anchor="middle" fill="#f9a8d4" font-size="26" font-weight="850">A(3,4)</text>
      <text x="398" y="360" text-anchor="middle" fill="#fde047" font-size="26" font-weight="850">B(?,0)</text>
      <text x="158" y="190" text-anchor="middle" fill="#67e8f9" font-size="27" font-weight="850">5</text>""",
    "35": """
      <rect x="44" y="62" width="452" height="84" rx="16" fill="#230d2b" stroke="#f43f97" stroke-width="3.5"/>
      <text x="270" y="116" text-anchor="middle" fill="#fdf4ff" font-size="34" font-weight="860">2x − 3y = 13   ·   3x + 2y = b</text>
      <rect x="44" y="170" width="452" height="82" rx="16" fill="#0d2633" stroke="#22d3ee" stroke-width="3.5"/>
      <text x="270" y="223" text-anchor="middle" fill="#67e8f9" font-size="38" font-weight="880">n² = x + y   (1 ≤ b ≤ 100)</text>
      <rect x="44" y="280" width="100" height="66" rx="14" fill="#2d260b" stroke="#fde047" stroke-width="3"/>
      <text x="94" y="324" text-anchor="middle" fill="#fde047" font-size="30" font-weight="860">(1) 4</text>
      <rect x="161" y="280" width="100" height="66" rx="14" fill="#2d260b" stroke="#fde047" stroke-width="3"/>
      <text x="211" y="324" text-anchor="middle" fill="#fde047" font-size="30" font-weight="860">(2) 3</text>
      <rect x="278" y="280" width="100" height="66" rx="14" fill="#2d260b" stroke="#fde047" stroke-width="3"/>
      <text x="328" y="324" text-anchor="middle" fill="#fde047" font-size="30" font-weight="860">(3) 1</text>
      <rect x="396" y="280" width="100" height="66" rx="14" fill="#2d260b" stroke="#fde047" stroke-width="3"/>
      <text x="446" y="324" text-anchor="middle" fill="#fde047" font-size="30" font-weight="860">(4) 2</text>""",
}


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
      <span class="notch tl"></span><span class="notch tr"></span>
      <span class="notch bl"></span><span class="notch br"></span>{item["visual"]}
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

        svg_body = THUMB_SVGS[item["num"]]
        (ldir / "thumb-vertical.html").write_text(
            make_thumb_html("portrait", item["num"], item["h1"], item["thumb_sub"], svg_body),
            encoding="utf-8",
        )
        (ldir / "thumb-youtube.html").write_text(
            make_thumb_html("landscape", item["num"], item["h1"], item["thumb_sub"], svg_body),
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
