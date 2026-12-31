#!/usr/bin/env python3
"""build_bab04_latihan_batch2.py - Generate Latihan Soal 4 No. 8-14 (Crimson Graphite Arena, Azzam + Ardi)."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters" / "bab-04-persamaan-garis"
OUT_DIR = ROOT / "out" / "bab-04-persamaan-garis"

BASE_STYLE_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #fff1f2; font-family: Inter, system-ui, sans-serif; }
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 86% 12%, #451423 0%, transparent 48%),
    radial-gradient(ellipse at 14% 84%, #172947 0%, transparent 46%),
    #120c0f;
}

/* Header Inverted: Circular Azzam LEFT, Sharp Badge + Title RIGHT */
.top-bar {
  position: absolute; z-index: 3; top: 90px; left: 56px; width: 882px; height: 204px;
  display: flex; align-items: center; justify-content: space-between; gap: 28px;
}
.presenter {
  position: relative; flex: 0 0 192px; width: 192px; height: 192px;
  border-radius: 999px; border: 4px solid #f43f5e;
  background: radial-gradient(circle at 50% 78%, #4d192a, #160c11 72%);
  box-shadow: 0 0 0 6px rgba(244, 63, 94, 0.16), 0 0 30px rgba(244, 63, 94, 0.28);
  overflow: hidden;
}
.presenter img {
  width: 100%; height: 100%; object-fit: cover; object-position: center top; padding-top: 0;
}
.voice {
  position: absolute; left: 50%; bottom: 10px; transform: translateX(-50%);
  display: flex; gap: 4px; align-items: center;
  padding: 5px 10px; border: 2px solid #f43f5e; border-radius: 99px; background: #220e15;
}
.voice i { width: 4px; height: 14px; border-radius: 3px; background: #fde68a; }
.title-box { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.badge-pill {
  margin: 0; padding: 7px 18px 7px 16px; border-radius: 10px;
  border: 2px solid #4c1d2c; border-left: 6px solid #f43f5e;
  background: #221118; color: #fda4af;
  font-size: 25px; font-weight: 850; letter-spacing: .06em;
}
h1 {
  margin: 0; font-size: 68px; font-weight: 860; line-height: .96; letter-spacing: -2.4px;
  color: #fff1f2;
}

/* Dot-Matrix Rose Visual Deck (top crimson accent bar) */
.visual-deck {
  position: absolute; z-index: 2; top: 314px; left: 56px; width: 882px; height: 472px;
  border-radius: 24px; border: 2px solid #3f1d2a; border-top: 5px solid #f43f5e;
  background-color: #151015;
  background-image: radial-gradient(rgba(244, 63, 94, 0.22) 1.8px, transparent 1.8px);
  background-size: 28px 28px;
  overflow: hidden; padding: 22px 26px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
}
.visual-deck > svg { width: 826px; height: 420px; display: block; }
.visual-deck > svg text {
  font-size: 28px; font-weight: 800; paint-order: stroke; stroke: #151015;
  stroke-width: 7px; stroke-linejoin: round;
}
.axis { fill: none; stroke: #94a3b8; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.axis-label { fill: #e2e8f0; font-style: italic; }
.line-crimson { fill: none; stroke: #f43f5e; stroke-width: 8; stroke-linecap: round; }
.line-ice { fill: none; stroke: #60a5fa; stroke-width: 8; stroke-linecap: round; }
.line-mint { fill: none; stroke: #4ade80; stroke-width: 8; stroke-linecap: round; }
.line-amber { fill: none; stroke: #fbbf24; stroke-width: 8; stroke-linecap: round; }
.chalk-amber { fill: none; stroke: #fbbf24; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-crimson { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-ice { fill: none; stroke: #60a5fa; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-mint { fill: none; stroke: #4ade80; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.crimson { color: #fb7185; fill: #fb7185; }
.ice { color: #93c5fd; fill: #60a5fa; }
.mint { color: #86efac; fill: #4ade80; }
.amber { color: #fde68a; fill: #fbbf24; }

/* Structured Algebra Problem Cards inside Visual Deck */
.info-card {
  width: 100%; padding: 17px 24px; border-radius: 18px;
  border: 2px solid #492332; background: #1c1319;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.info-card.compact { padding: 13px 20px; gap: 12px; }
.info-card.col { flex-direction: column; align-items: center; text-align: center; gap: 14px; padding: 24px 26px; }
.info-card.ice-b { border-color: #2c4a7a; background: #121b2b; }
.info-card.amber-b { border-color: #926015; background: #22190c; }
.info-card.mint-b { border-color: #1f6b41; background: #0f2018; }
.info-tag {
  flex: 0 0 auto; padding: 6px 15px; border-radius: 10px;
  border: 2px solid #f43f5e; background: #31121e; color: #fda4af;
  font-size: 23px; font-weight: 850; letter-spacing: .05em;
}
.info-tag.ice { border-color: #60a5fa; background: #14243e; color: #93c5fd; }
.info-tag.amber { border-color: #fbbf24; background: #2d200b; color: #fde68a; }
.info-tag.mint { border-color: #4ade80; background: #102a1d; color: #86efac; }
.info-math { font-size: 40px; color: #fff1f2; white-space: nowrap; }
.info-math.lg { font-size: 46px; }
.info-math.md { font-size: 36px; }
.info-math.sm { font-size: 31px; }
.info-math.xs { font-size: 31px; }
.mat-pair { display: flex; align-items: center; justify-content: center; gap: 22px; flex-wrap: nowrap; }
.cond-row { display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }
.cond-pill {
  padding: 9px 22px; border-radius: 10px; border: 2px solid #60a5fa;
  background: #14243e; color: #bfdbfe; font-size: 27px; font-weight: 820;
}
.cond-pill.crimson { border-color: #f43f5e; background: #31121e; color: #fda4af; }
.cond-pill.amber { border-color: #fbbf24; background: #2d200b; color: #fde68a; }
.cond-pill.mint { border-color: #4ade80; background: #102a1d; color: #86efac; }

/* Answer Deck (Left Crimson Accent Stripe) */
.answer-deck {
  position: absolute; z-index: 3; top: 806px; left: 56px; width: 882px; height: 646px;
  border-radius: 24px; border: 2px solid #3f1d2a; border-left: 7px solid #f43f5e;
  background: #181217; overflow: hidden;
}
.headings { position: absolute; top: 26px; left: 32px; right: 28px; height: 70px; }
h2 {
  position: absolute; inset: 0; margin: 0; display: flex; align-items: center; gap: 14px;
  font-size: 44px; font-weight: 820; letter-spacing: -1.3px; color: #fff1f2; white-space: nowrap;
}
.smart-badge {
  display: inline-block; padding: 6px 15px; border-radius: 10px;
  border: 2px solid #fbbf24; background: #2d200b; color: #fde68a;
  font-size: 22px; font-weight: 850; letter-spacing: .06em;
}
.details { position: absolute; inset: 108px 30px 28px; }
.options {
  position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
  gap: 14px; margin: 0; padding: 0; list-style: none;
}
.options li {
  display: flex; align-items: center; gap: 20px; padding: 10px 22px;
  border: 2px solid #492332; border-radius: 16px; background: #110c10; font-size: 48px; font-weight: 760;
}
.options b {
  display: grid; place-items: center; flex: 0 0 54px; height: 54px; font-size: 36px;
  border-radius: 12px; color: #fde68a; background: #361321; border: 2px solid #f43f5e;
}
.options.frac li { font-size: 42px; gap: 16px; padding: 8px 18px; }
.options.stack { grid-template-columns: 1fr; gap: 12px; }
.options.stack li { font-size: 42px; padding: 8px 24px; }
.step {
  position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 22px; padding: 14px 8px; text-align: center;
}
.formula { font-size: 62px; white-space: nowrap; color: #fff1f2; }
.formula.xl { font-size: 88px; }
.formula.lg { font-size: 72px; }
.formula.md { font-size: 52px; }
.formula.sm { font-size: 42px; }
.formula.xs { font-size: 35px; }
.formula.xxs { font-size: 31px; }
/* Accent overrides MUST come after .formula */
.formula.crimson { color: #fb7185; }
.formula.ice { color: #93c5fd; }
.formula.mint { color: #86efac; }
.formula.amber { color: #fde68a; }
.step p { margin: 0; font-size: 37px; font-weight: 660; line-height: 1.24; color: #e2cfd6; }
.tip-pill {
  padding: 8px 22px; border-radius: 99px; border: 2px solid #f43f5e;
  background: #33131f; color: #fda4af; font-size: 24px; font-weight: 820; letter-spacing: .04em;
}
.tip-pill.amber { border-color: #b47817; background: #2d200b; color: #fde68a; }
.tip-pill.ice { border-color: #3b82f6; background: #14243e; color: #bfdbfe; }
.answer {
  background: #11241b; border-radius: 20px; border: 2px solid #4ade80; color: #86efac; gap: 18px;
}
.answer .formula { font-size: 82px; color: #86efac; }
.answer .formula.md { font-size: 58px; }
.answer .formula.sm { font-size: 50px; }
.answer p#answer-letter { font-size: 50px; color: #fde68a; font-weight: 800; margin: 0; }
.trick-box {
  padding: 15px 22px; border-radius: 16px; border: 2px solid #b47817;
  background: #23190b; color: #fef3c7; font-size: 29px; font-weight: 720; line-height: 1.28;
  max-width: 774px;
}
.trick-box b { color: #fde047; letter-spacing: .04em; }

/* Timer, Captions & Progress (same coordinates as Batch 1) */
#timer { position: absolute; z-index: 4; top: 1474px; left: 56px; width: 882px; }
.timer-row { display: flex; align-items: center; justify-content: space-between; font-size: 36px; font-weight: 800; color: #fb7185; }
#seconds { position: relative; width: 92px; height: 68px; text-align: right; color: #fde68a; font-size: 58px; font-variant-numeric: tabular-nums; }
#seconds span { position: absolute; right: 0; }
.timer-track, .progress { height: 8px; border-radius: 99px; background: #311a23; overflow: hidden; }
#timer-fill, #progress-fill {
  height: 100%; border-radius: inherit; transform-origin: left center;
  background: linear-gradient(90deg, #f43f5e 0%, #fbbf24 55%, #60a5fa 100%);
}
#timer p { margin: 14px 0 0; font-size: 36px; color: #dfc7cf; }
#captions { position: absolute; z-index: 4; top: 1620px; left: 56px; width: 882px; height: 130px; }
.caption { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; font-size: 46px; font-weight: 760; line-height: 1.12; }
.caption div { padding: 12px 24px; border: 2px solid #7a2940; border-radius: 18px; background: #1c1016; }
.progress { position: absolute; z-index: 4; top: 1774px; left: 56px; width: 882px; }
.katex { font-size: 1.04em; }
"""

THUMB_CSS = """* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; color: #fff1f2; }
main {
  position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 86% 16%, #4a1525, transparent 52%),
    radial-gradient(ellipse at 14% 84%, #172a4a, transparent 50%),
    #120c0f;
}
header { position: relative; z-index: 2; display: flex; flex-direction: column; align-items: flex-start; }
.pill {
  margin: 0 0 22px; padding: 10px 24px; border-radius: 12px;
  border: 2.5px solid #522030; border-left: 8px solid #f43f5e;
  background: #231018; color: #fda4af;
  font-weight: 850; letter-spacing: .06em;
}
h1 { margin: 0; font-weight: 860; line-height: .96; letter-spacing: -.045em; }
.subtitle { margin: 18px 0 0; color: #93c5fd; font-weight: 780; letter-spacing: -.02em; }
.diagram { position: absolute; z-index: 1; }
.portrait { width: 1080px; height: 1920px; padding: 192px 84px; }
.portrait .pill { font-size: 32px; }
.portrait h1 { font-size: 118px; }
.portrait .subtitle { font-size: 46px; }
.portrait .diagram { width: 912px; left: 84px; top: 904px; }
.landscape { width: 1280px; height: 720px; padding: 124px 66px; }
.landscape .pill { font-size: 24px; padding: 8px 18px; margin-bottom: 18px; border-left-width: 6px; }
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
        M.kf(span, 'color', [[0, '#fff1f2'], [Math.max(0, frame(word.start) - 1), '#fff1f2'], [frame(word.start), '#fde047']]);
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
        <pattern id="roseDots" width="26" height="26" patternUnits="userSpaceOnUse">
          <circle cx="13" cy="13" r="1.8" fill="rgba(244,63,94,0.22)"/>
        </pattern>
      </defs>
      <rect x="2" y="2" width="536" height="398" rx="28" fill="#151015" stroke="#f43f5e" stroke-width="3.5"/>
      <rect x="2" y="2" width="536" height="398" rx="28" fill="url(#roseDots)"/>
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
        "slug": "latihan-04-soal-08",
        "num": "08",
        "h1": "Sudut Garis<br>AB dan BC",
        "thumb_sub": "Cek Gradien Aja!",
        "vo": [
            "Diketahui titik A tiga koma tiga, B empat koma minus satu, dan C minus delapan koma minus empat. Sudut perpotongan garis AB dan BC berapa derajat? Jawab dalam dua belas detik.",
            "Nggak perlu gambar presisi pakai busur! Cukup cek gradien garis AB. Minus satu kurang tiga per empat kurang tiga, hasilnya minus empat per satu, alias minus empat.",
            "Lanjut cek gradien garis BC. Hati-hati tanda minus ya, minus empat kurang minus satu itu minus tiga. Dibagi minus dua belas, dapat satu per empat.",
            "Sekarang kalikan kedua gradiennya. Minus empat kali satu per empat sama dengan minus satu. Artinya AB dan BC saling tegak lurus!",
            "Jawabannya D, sembilan puluh derajat. Trik kilatnya, kalau ada soal sudut perpotongan garis, cek perkalian gradiennya dulu siapa tahu minus satu.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Segitiga siku-siku titik A, B, dan C pada bidang koordinat">
        <path class="axis" d="M40 196H484m-13-7 13 7-13 7M292 384V28m-7 13 7-13 7 13"/>
        <text x="468" y="232" class="axis-label" font-size="25">x</text>
        <text x="308" y="48" class="axis-label" font-size="25">y</text>
        <path class="line-crimson" d="M364 124L388 220"/>
        <path class="line-ice" d="M388 220L100 292"/>
        <g id="hl-sq">
          <path class="chalk-amber" d="M362 226L356 202L381 196" pathLength="100"/>
          <text x="278" y="268" class="amber" font-size="25">90°</text>
        </g>
        <circle cx="364" cy="124" r="9" fill="#fb7185" stroke="#151015" stroke-width="3"/>
        <circle cx="388" cy="220" r="9" fill="#fde68a" stroke="#151015" stroke-width="3"/>
        <circle cx="100" cy="292" r="9" fill="#60a5fa" stroke="#151015" stroke-width="3"/>
        <text x="364" y="102" text-anchor="middle" class="crimson" font-size="24">A(3, 3)</text>
        <text x="412" y="264" text-anchor="middle" class="amber" font-size="24">B(4, −1)</text>
        <text x="112" y="330" text-anchor="middle" class="ice" font-size="24">C(−8, −4)</text>
        <rect x="514" y="48" width="292" height="324" rx="20" fill="#1c1319" stroke="#492332" stroke-width="2.5"/>
        <text x="660" y="96" text-anchor="middle" class="crimson" font-size="24">DIKETAHUI</text>
        <line x1="544" y1="114" x2="776" y2="114" stroke="#492332" stroke-width="2"/>
        <text x="660" y="164" text-anchor="middle" fill="#fda4af" font-size="26">A(3, 3)</text>
        <text x="660" y="212" text-anchor="middle" fill="#fde68a" font-size="26">B(4, −1)</text>
        <text x="660" y="260" text-anchor="middle" fill="#93c5fd" font-size="26">C(−8, −4)</text>
        <rect x="556" y="290" width="208" height="54" rx="12" fill="#2d200b" stroke="#fbbf24" stroke-width="2"/>
        <text x="660" y="326" text-anchor="middle" class="amber" font-size="26">∠ABC = ?</text>
      </svg>""",
        "headings": [
            "Berapa sudut ∠ABC?",
            "Hitung gradien garis AB",
            "Hitung gradien garis BC",
            "Kalikan kedua gradien!",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="30^\\circ"></span></li>
          <li><b>B</b><span data-math="45^\\circ"></span></li>
          <li><b>C</b><span data-math="60^\\circ"></span></li>
          <li><b>D</b><span data-math="90^\\circ"></span></li>
          <li><b>E</b><span data-math="0^\\circ"></span></li>
        </ul>
        <section class="step">
          <div class="formula md" data-math="m_{AB} = \\dfrac{-1 - 3}{4 - 3} = \\dfrac{-4}{1}"></div>
          <div class="formula lg crimson" id="s1-mab" data-math="m_{AB} = -4"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: −4 − (−1) = −3, BUKAN −5!</div>
          <div class="formula sm" data-math="m_{BC} = \\dfrac{-4 - (-1)}{-8 - 4} = \\dfrac{-3}{-12}"></div>
          <div class="formula lg ice" id="s2-mbc" data-math="m_{BC} = \\dfrac{1}{4}"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="m_{AB} \\cdot m_{BC} = (-4) \\cdot \\dfrac{1}{4}"></div>
          <div class="formula lg amber" id="s3-perp" data-math="= -1 \\;\\Longrightarrow\\; AB \\perp BC"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="90^\\circ"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Cek hasil kali gradien dulu — kalau ketemu <span data-math="-1"></span>, langsung siku-siku <span data-math="90^\\circ"></span>!</div>
        </section>""",
        "cues": [
            (1, "hasilnya", "M.show('#s1-mab', cue(1, 'hasilnya'), starts[2]);"),
            (2, "dapat", "M.show('#s2-mbc', cue(2, 'dapat'), starts[3]);"),
            (3, "minus", "M.show('#s3-perp', cue(3, 'minus'), starts[4]); drawPath('#hl-sq', cue(3, 'tegak'), starts[5]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|tanda|minus|kalikan|tegak|lurus|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M356 88L392 232L96 306" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="10" stroke="#f43f5e"/>
      <path d="M392 232L96 306" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M356 241L348 209L380 201" fill="none" stroke="#fbbf24" stroke-width="6"/>
      <circle cx="356" cy="88" r="11" fill="#fb7185"/>
      <circle cx="392" cy="232" r="11" fill="#fde68a"/>
      <circle cx="96" cy="306" r="11" fill="#60a5fa"/>
      <text x="378" y="96" fill="#fda4af" font-size="28" font-family="Inter,sans-serif" font-weight="800">A(3,3)</text>
      <text x="406" y="268" fill="#fde68a" font-size="28" font-family="Inter,sans-serif" font-weight="800">B(4,−1)</text>
      <text x="116" y="346" fill="#93c5fd" font-size="28" font-family="Inter,sans-serif" font-weight="800">C(−8,−4)</text>
      <rect x="76" y="76" width="184" height="66" rx="14" fill="#2d200b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="168" y="120" text-anchor="middle" fill="#fde68a" font-size="32" font-family="Inter,sans-serif" font-weight="800">∠ABC = ?</text>""",
        "seo_titles": [
            "Cari Sudut Perpotongan Dua Garis dari Tiga Titik | TKA Matematika SMA",
            "Cek Sudut 90 Derajat Pakai Perkalian Gradien | UTBK-SNBT",
            "Sudut Antara Garis AB dan BC | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan sudut perpotongan garis AB dan BC dari tiga titik koordinat tanpa menggambar pakai busur sebagai penguatan konsep TKA Matematika SMA. Gunakan rumus gradien dua titik dan uji ketegaklurusan sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Jangan gambar pakai busur dulu! Cek gradien AB dan BC, langsung ketahuan sudutnya dalam 12 detik.",
        "seo_tags": "sudut perpotongan dua garis, gradien dua titik, dua garis tegak lurus, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-09",
        "num": "09",
        "h1": "Tangen Sudut<br>Dua Garis",
        "thumb_sub": "Awas Tanda Plus Minus!",
        "vo": [
            "Garis ge yaitu ye sama dengan aa eks tambah be, dan garis ha yaitu ye sama dengan pe eks tambah ki, berpotongan membentuk sudut fi. Rumus tangen fi mana yang benar? Jawab dalam dua belas detik.",
            "Ingat hubungan gradien dengan sudut kemiringan terhadap sumbu eks. Gradien ge sama dengan aa yaitu tangen alfa, dan gradien ha sama dengan pe yaitu tangen beta.",
            "Dari segitiga di sumbu eks, sudut fi sama dengan alfa kurang beta. Pakai rumus selisih tangen, tangen fi sama dengan tangen alfa kurang tangen beta, per satu tambah tangen alfa kali tangen beta.",
            "Tinggal substitusi aa dan pe. Awas jangan ketuker sama opsi B ya! Pembilangnya minus, penyebutnya plus. Jadi tangen fi sama dengan aa kurang pe, per satu tambah aa pe.",
            "Jawabannya A. Trik kilatnya, ingat tangen selisih itu atas ikut tanda kurang, bawah kebalikannya jadi tambah.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Dua garis g dan h berpotongan membentuk sudut phi terhadap sumbu x">
        <path class="axis" d="M48 330H504m-13-7 13 7-13 7M84 378V34m-7 13 7-13 7 13"/>
        <text x="488" y="366" class="axis-label" font-size="25">x</text>
        <text x="100" y="54" class="axis-label" font-size="25">y</text>
        <path class="line-crimson" d="M214 358L384 56"/>
        <path class="line-ice" d="M100 348L460 112"/>
        <path d="M262 330 A32 32 0 0 0 245 302" fill="none" stroke="#fb7185" stroke-width="5"/>
        <text x="272" y="314" class="crimson" font-size="26">α</text>
        <path d="M170 330 A42 42 0 0 0 163 306" fill="none" stroke="#60a5fa" stroke-width="5"/>
        <text x="179" y="318" class="ice" font-size="26">β</text>
        <g id="hl-phi">
          <path class="chalk-amber" d="M312 184 A36 36 0 0 0 301 214" pathLength="100"/>
          <text x="266" y="196" class="amber" font-size="30">φ</text>
        </g>
        <circle cx="330" cy="152" r="8" fill="#fde68a" stroke="#151015" stroke-width="3"/>
        <text x="394" y="68" class="crimson" font-size="27">g: y = ax + b</text>
        <text x="412" y="176" class="ice" font-size="27">h: y = px + q</text>
        <rect x="526" y="196" width="278" height="170" rx="18" fill="#1c1319" stroke="#492332" stroke-width="2.5"/>
        <text x="665" y="242" text-anchor="middle" class="amber" font-size="24">SUDUT GARIS</text>
        <line x1="556" y1="260" x2="774" y2="260" stroke="#492332" stroke-width="2"/>
        <text x="665" y="302" text-anchor="middle" fill="#fff1f2" font-size="26">φ = α − β</text>
        <text x="665" y="342" text-anchor="middle" class="amber" font-size="26">tan φ = ?</text>
      </svg>""",
        "headings": [
            "Rumus tan φ yang benar?",
            "Gradien = tangen sudut",
            "Rumus selisih tangen",
            "Awas ketuker opsi B!",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options frac" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="\\dfrac{a-p}{1+ap}"></span></li>
          <li><b>B</b><span data-math="\\dfrac{a+p}{1-ap}"></span></li>
          <li><b>C</b><span data-math="\\dfrac{a+p}{1+ap}"></span></li>
          <li><b>D</b><span data-math="\\dfrac{a-p}{1-ap}"></span></li>
          <li><b>E</b><span data-math="\\dfrac{a+p}{1+2ap}"></span></li>
        </ul>
        <section class="step">
          <div class="formula md crimson" data-math="m_g = a = \\tan \\alpha"></div>
          <div class="formula md ice" id="s1-mh" data-math="m_h = p = \\tan \\beta"></div>
          <p>Gradien sama dengan tangen sudut kemiringan.</p>
        </section>
        <section class="step">
          <div class="formula md amber" data-math="\\varphi = \\alpha - \\beta"></div>
          <div class="formula sm" id="s2-tan" data-math="\\tan \\varphi = \\dfrac{\\tan \\alpha - \\tan \\beta}{1 + \\tan \\alpha \\tan \\beta}"></div>
        </section>
        <section class="step">
          <div class="tip-pill">ATAS MINUS, BAWAH PLUS!</div>
          <div class="formula lg mint" id="s3-sub" data-math="\\tan \\varphi = \\dfrac{a - p}{1 + ap}"></div>
          <p>Jangan tertukar dengan opsi B.</p>
        </section>
        <section class="step answer">
          <div class="formula md" data-math="\\dfrac{a - p}{1 + ap}"></div>
          <p id="answer-letter">Jawaban <b>A</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Selisih tangen: pembilang ikut tanda <span data-math="-"></span>, penyebut kebalikannya <span data-math="+"></span>!</div>
        </section>""",
        "cues": [
            (1, "gradien", "M.show('#s1-mh', cue(1, 'gradien'), starts[2]);"),
            (2, "fi", "drawPath('#hl-phi', cue(2, 'fi'), starts[5]);"),
            (2, "selisih", "M.show('#s2-tan', cue(2, 'selisih'), starts[3]);"),
            (3, "pembilangnya", "M.show('#s3-sub', cue(3, 'pembilangnya'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|tangen|alfa|beta|selisih|pembilangnya|penyebutnya|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M56 322H486" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>
      <path d="M168 344L332 62" stroke="#f43f5e" stroke-width="10" stroke-linecap="round"/>
      <path d="M90 344L464 136" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <path d="M274 202 A40 40 0 0 0 264 236" fill="none" stroke="#fbbf24" stroke-width="7"/>
      <text x="214" y="208" fill="#fde68a" font-size="38" font-family="Inter,sans-serif" font-weight="800">φ</text>
      <text x="346" y="88" fill="#fda4af" font-size="28" font-family="Inter,sans-serif" font-weight="800">m = a</text>
      <text x="372" y="236" fill="#93c5fd" font-size="28" font-family="Inter,sans-serif" font-weight="800">m = p</text>
      <rect x="292" y="294" width="210" height="68" rx="14" fill="#2d200b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="397" y="340" text-anchor="middle" fill="#fde68a" font-size="32" font-family="Inter,sans-serif" font-weight="800">tan φ = ?</text>""",
        "seo_titles": [
            "Rumus Tangen Sudut Antara Dua Garis | Latihan TKA Matematika SMA",
            "Bukti Cepat tan φ dari Dua Gradien Garis | UTBK-SNBT",
            "Sudut Perpotongan Dua Garis Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menurunkan rumus tangen sudut perpotongan dua garis lurus dari gradien masing-masing garis sebagai penguatan konsep TKA Matematika SMA. Gunakan identitas selisih tangen dan ketelitian tanda pembilang-penyebut sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Sering kebalik tanda plus dan minus di rumus sudut dua garis? Coba jawab dalam 12 detik!",
        "seo_tags": "tangen sudut dua garis, sudut perpotongan garis lurus, rumus tan selisih, gradien tangen sudut, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-10",
        "num": "10",
        "h1": "Tiga Garis<br>Satu Titik",
        "thumb_sub": "Cari Nilai k Cepat!",
        "vo": [
            "Ada tiga garis lurus yang semuanya berpotongan di satu titik yang sama. Bisa cari nilai ka dalam dua belas detik?",
            "Fokus dulu ke dua garis yang angkanya sudah lengkap. Kalikan garis pertama dengan dua, garis kedua dengan tiga, biar koefisien eks sama-sama enam.",
            "Kurangkan kedua persamaan. Hati-hati jebakan minus ya, dua kurang minus tiga itu lima, bukan minus satu! Jadi ye sama dengan lima.",
            "Masukin ye sama dengan lima ke garis kedua. Dua eks kurang lima belas sama dengan minus satu, pindah ruas jadi dua eks sama dengan empat belas, ketemu eks sama dengan tujuh.",
            "Terakhir, tinggal masukin titik tujuh koma lima ke garis ketiga. Minus tujuh tambah dua kali lima, hasilnya tiga.",
            "Jawabannya E. Trik kilatnya, cari titik potong dari dua garis yang lengkap dulu, baru masukin ke garis yang ada variabel ka.",
        ],
        "visual": """
      <div class="info-card">
        <span class="info-tag">GARIS 1</span>
        <div class="info-math md" data-math="3x - 4y = 1"></div>
      </div>
      <div class="info-card ice-b">
        <span class="info-tag ice">GARIS 2</span>
        <div class="info-math md" data-math="2x - 3y = -1"></div>
      </div>
      <div class="info-card amber-b">
        <span class="info-tag amber">GARIS 3</span>
        <div class="info-math md" data-math="-x + 2y = k"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill crimson">Berpotongan di 1 titik</span>
        <span class="cond-pill amber">Cari nilai k</span>
      </div>""",
        "headings": [
            "Berapa nilai <em>k</em>?",
            "Samakan koefisien <em>x</em>",
            "Eliminasi untuk dapat <em>y</em>",
            "Substitusi untuk dapat <em>x</em>",
            "Masukkan ke garis ke-3",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="-3"></span></li>
          <li><b>B</b><span data-math="-1"></span></li>
          <li><b>C</b><span data-math="0"></span></li>
          <li><b>D</b><span data-math="1"></span></li>
          <li><b>E</b><span data-math="3"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm crimson" data-math="(1) \\times 2 \\;:\\; 6x - 8y = 2"></div>
          <div class="formula sm ice" id="s1-eq2" data-math="(2) \\times 3 \\;:\\; 6x - 9y = -3"></div>
          <p>Pilih dua garis yang sudah lengkap dulu.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: 2 − (−3) = 5, BUKAN −1!</div>
          <div class="formula sm" data-math="(-8y) - (-9y) = 2 - (-3)"></div>
          <div class="formula lg amber" id="s2-y" data-math="y = 5"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="2x - 3(5) = -1"></div>
          <div class="formula md ice" id="s3-x" data-math="2x = 14 \\;\\Longrightarrow\\; x = 7"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="k = -x + 2y = -(7) + 2(5)"></div>
          <div class="formula lg mint" id="s4-k" data-math="k = -7 + 10 = 3"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="k = 3"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Cari titik potong dua garis lengkap dulu, baru substitusi ke garis berparameter <span data-math="k"></span>!</div>
        </section>""",
        "cues": [
            (1, "garis", "M.show('#s1-eq2', cue(1, 'garis'), starts[2]);"),
            (2, "lima", "M.show('#s2-y', cue(2, 'lima'), starts[3]);"),
            (3, "empat", "M.show('#s3-x', cue(3, 'empat'), starts[4]);"),
            (4, "hasilnya", "M.show('#s4-k', cue(4, 'hasilnya'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(lengkap|kurangkan|jebakan|lima|tujuh|terakhir|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M84 316L438 96" stroke="#f43f5e" stroke-width="8" stroke-linecap="round"/>
      <path d="M126 68L406 348" stroke="#60a5fa" stroke-width="8" stroke-linecap="round"/>
      <path d="M72 204L468 204" stroke="#fbbf24" stroke-width="8" stroke-dasharray="16 12" stroke-linecap="round"/>
      <circle cx="262" cy="204" r="14" fill="#4ade80" stroke="#151015" stroke-width="4"/>
      <rect x="292" y="294" width="210" height="68" rx="14" fill="#2d200b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="397" y="340" text-anchor="middle" fill="#fde68a" font-size="32" font-family="Inter,sans-serif" font-weight="800">k = ?</text>""",
        "seo_titles": [
            "Tiga Garis Berpotongan di Satu Titik | Latihan TKA Matematika SMA",
            "Cari Parameter k dari Titik Potong Garis | UTBK-SNBT",
            "Eliminasi Sistem Persamaan Tiga Garis | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan nilai parameter k agar tiga garis lurus berpotongan di satu titik yang sama sebagai penguatan konsep TKA Matematika SMA. Gunakan metode eliminasi untuk menemukan titik potong lalu substitusi sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Tiga garis ketemu di satu titik! Jangan lupa 2 − (−3) = 5. Coba cari nilai k dalam 12 detik.",
        "seo_tags": "tiga garis berpotongan satu titik, garis konkuren, eliminasi substitusi, cari nilai k garis, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-11",
        "num": "11",
        "h1": "Batas Nilai a<br>dan Tanda ab",
        "thumb_sub": "Jangan Lupa Kuadran 3!",
        "vo": [
            "Garis ge memotong sumbu eks di A aa koma nol, dan sumbu ye di B nol koma be. Panjang AB lima dan gradiennya negatif. Pernyataan mana yang benar? Jawab dalam dua belas detik.",
            "Hitung gradiennya dulu. Be kurang nol per nol kurang aa sama dengan minus be per aa. Karena gradien negatif, maka be per aa positif, artinya aa kali be pasti lebih dari nol!",
            "Awas jebakan opsi E ya! Tanda sama bukan cuma positif semua di kuadran satu, tapi bisa juga negatif semua di kuadran tiga. Yang pasti aa dan be tidak boleh nol.",
            "Pakai Pythagoras pada segitiga OAB, aa kuadrat tambah be kuadrat sama dengan dua puluh lima. Karena be kuadrat selalu lebih dari nol, maka aa kuadrat kurang dari dua puluh lima, sehingga aa di antara minus lima dan lima.",
            "Jawabannya A, minus lima kurang dari aa kurang dari lima, dan aa be lebih dari nol. Trik kilatnya, cek apakah titik potongnya boleh nol sebelum pilih tanda sama dengan.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Lingkaran jari-jari 5 dengan garis bergradien negatif di kuadran 1 dan kuadran 3">
        <path class="axis" d="M54 210H474m-13-7 13 7-13 7M264 388V32m-7 13 7-13 7 13"/>
        <text x="460" y="246" class="axis-label" font-size="25">x</text>
        <text x="280" y="52" class="axis-label" font-size="25">y</text>
        <circle cx="264" cy="210" r="140" fill="none" stroke="#492332" stroke-width="3" stroke-dasharray="10 8"/>
        <path class="line-crimson" d="M376 210L264 126"/>
        <circle cx="376" cy="210" r="8" fill="#fb7185" stroke="#151015" stroke-width="2.5"/>
        <circle cx="264" cy="126" r="8" fill="#fb7185" stroke="#151015" stroke-width="2.5"/>
        <text x="372" y="248" text-anchor="middle" class="crimson" font-size="22">A(a,0)</text>
        <text x="276" y="118" class="crimson" font-size="22">B(0,b)</text>
        <g id="hl-q3">
          <path class="line-ice" d="M152 210L264 294"/>
          <circle cx="152" cy="210" r="8" fill="#60a5fa" stroke="#151015" stroke-width="2.5"/>
          <circle cx="264" cy="294" r="8" fill="#60a5fa" stroke="#151015" stroke-width="2.5"/>
          <text x="64" y="194" class="ice" font-size="21">a&lt;0, b&lt;0</text>
        </g>
        <text x="306" y="156" class="amber" font-size="22">AB=5</text>
        <rect x="504" y="48" width="302" height="324" rx="20" fill="#1c1319" stroke="#492332" stroke-width="2.5"/>
        <text x="655" y="96" text-anchor="middle" class="crimson" font-size="24">SYARAT GARIS</text>
        <line x1="534" y1="114" x2="776" y2="114" stroke="#492332" stroke-width="2"/>
        <text x="655" y="168" text-anchor="middle" fill="#fff1f2" font-size="25">A(a, 0) &amp; B(0, b)</text>
        <text x="655" y="220" text-anchor="middle" fill="#fde68a" font-size="26">Jarak AB = 5</text>
        <text x="655" y="272" text-anchor="middle" fill="#93c5fd" font-size="26">Gradien m &lt; 0</text>
        <rect x="546" y="300" width="218" height="50" rx="12" fill="#31121e" stroke="#f43f5e" stroke-width="2"/>
        <text x="655" y="335" text-anchor="middle" class="crimson" font-size="24">Cek a &amp; ab</text>
      </svg>""",
        "headings": [
            "Pernyataan mana benar?",
            "Ubah syarat gradien negatif",
            "Bisa di kuadran 1 atau 3!",
            "Pakai jarak Pythagoras",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="-5 < a < 5,\\; ab > 0"></span></li>
          <li><b>B</b><span data-math="-5 \\le a \\le 5,\\; ab > 0"></span></li>
          <li><b>C</b><span data-math="-5 < a < 5,\\; ab < 0"></span></li>
          <li><b>D</b><span data-math="-5 \\le a \\le 5,\\; ab < 0"></span></li>
          <li><b>E</b><span data-math="0 < a < 5,\\; b > 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula md" data-math="m = -\\dfrac{b}{a} < 0"></div>
          <div class="formula md crimson" id="s1-ab" data-math="\\dfrac{b}{a} > 0 \\;\\Longrightarrow\\; ab > 0"></div>
          <p>Jadi <em>a</em> dan <em>b</em> wajib bertanda sama.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN OPSI E: LUPA KUADRAN 3!</div>
          <div class="formula sm crimson" data-math="a > 0,\\; b > 0 \\quad \\text{(Kuadran I)}"></div>
          <div class="formula sm ice" id="s2-q3" data-math="a < 0,\\; b < 0 \\quad \\text{(Kuadran III)}"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="a^2 + b^2 = 5^2 = 25"></div>
          <div class="formula md amber" id="s3-rng" data-math="b^2 > 0 \\;\\Longrightarrow\\; -5 < a < 5"></div>
          <p>Pakai tanda &lt; karena <em>b</em> tidak boleh nol.</p>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="-5 < a < 5,\\; ab > 0"></div>
          <p id="answer-letter">Jawaban <b>A</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Selalu cek apakah titik boleh nol sebelum memilih tanda <span data-math="\\le"></span> atau <span data-math="<"></span>!</div>
        </section>""",
        "cues": [
            (1, "artinya", "M.show('#s1-ab', cue(1, 'artinya'), starts[2]);"),
            (2, "kuadran", "M.show('#s2-q3', cue(2, 'tiga'), starts[3]); drawPath('#hl-q3', cue(2, 'tiga'), starts[5]);"),
            (3, "kurang", "M.show('#s3-rng', cue(3, 'kurang'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|negatif|positif|jebakan|kuadran|pythagoras|kurang|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M56 202H484M270 364V38" stroke="#94a3b8" stroke-width="4" fill="none" stroke-linecap="round"/>
      <circle cx="270" cy="202" r="130" fill="none" stroke="#492332" stroke-width="3.5" stroke-dasharray="10 8"/>
      <path d="M374 202L270 124" stroke="#f43f5e" stroke-width="10" stroke-linecap="round"/>
      <path d="M166 202L270 280" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>
      <circle cx="374" cy="202" r="10" fill="#fb7185"/>
      <circle cx="270" cy="124" r="10" fill="#fb7185"/>
      <circle cx="166" cy="202" r="10" fill="#60a5fa"/>
      <circle cx="270" cy="280" r="10" fill="#60a5fa"/>
      <text x="358" y="102" fill="#fda4af" font-size="26" font-family="Inter,sans-serif" font-weight="800">K-I</text>
      <text x="116" y="310" fill="#93c5fd" font-size="26" font-family="Inter,sans-serif" font-weight="800">K-III</text>
      <rect x="330" y="314" width="174" height="54" rx="12" fill="#2d200b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="417" y="350" text-anchor="middle" fill="#fde68a" font-size="28" font-family="Inter,sans-serif" font-weight="800">AB = 5</text>""",
        "seo_titles": [
            "Pertidaksamaan Titik Potong Garis Bergradien Negatif | TKA Matematika SMA",
            "Batas Nilai a dan Tanda ab pada Garis Lurus | UTBK-SNBT",
            "Jarak Dua Titik Potong Sumbu dan Gradien | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menganalisis rentang koordinat dan tanda perkalian titik potong sumbu dari garis bergradien negatif sepanjang lima satuan sebagai penguatan konsep TKA Matematika SMA. Gunakan hubungan gradien, jarak Pythagoras, dan pemeriksaan tanda ketat sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Hati-hati terjebak opsi B dan opsi E! Jangan lupa garis turun juga bisa di kuadran III. Jawab dalam 12 detik!",
        "seo_tags": "titik potong sumbu garis, gradien negatif, pertidaksamaan garis lurus, jarak Pythagoras, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-12",
        "num": "12",
        "h1": "Determinan &amp;<br>Garis Lurus",
        "thumb_sub": "Jangan Kali Matriks!",
        "vo": [
            "Gradien ka adalah determinan matriks BC, dan garisnya lewat titik potong A. Mana persamaan garisnya? Jawab dalam dua belas detik.",
            "Pakai trik anti ribet! Nggak usah kalikan matriks B dan C dulu. Determinan BC sama dengan determinan B kali determinan C. Minus dua kali minus enam, dapat ka sama dengan dua belas.",
            "Lanjut cari titik potong A dengan menjumlahkan kedua persamaan. Minus ye dan plus ye langsung habis! Tiga eks sama dengan enam, jadi eks sama dengan dua dan ye sama dengan minus satu.",
            "Sekarang susun persamaan garis lewat dua koma minus satu bergradien dua belas. Awas tanda minus ya, ye kurang minus satu jadi ye tambah satu, sama dengan dua belas kali eks kurang dua.",
            "Bongkar kanan jadi dua belas eks kurang dua puluh empat. Pindah semua ke kiri, ketemu ye kurang dua belas eks tambah dua puluh lima sama dengan nol.",
            "Jawabannya B. Trik kilatnya, pakai sifat determinan hasil kali biar nggak buang waktu mengalikan dua matriks.",
        ],
        "visual": """
      <div class="info-card compact">
        <span class="info-tag">MATRIKS</span>
        <div class="mat-pair">
          <div class="info-math xs" data-math="B=\\begin{pmatrix}3&1\\\\2&0\\end{pmatrix}"></div>
          <div class="info-math xs" data-math="C=\\begin{pmatrix}0&2\\\\3&-6\\end{pmatrix}"></div>
        </div>
      </div>
      <div class="info-card compact ice-b">
        <span class="info-tag ice">TITIK A</span>
        <div class="info-math sm" data-math="2x - y = 5 \\quad\\&\\quad x + y = 1"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill amber">K = det(BC)</span>
        <span class="cond-pill crimson">Garis lewat A, m = K</span>
      </div>""",
        "headings": [
            "Persamaan garisnya?",
            "<span class=\"smart-badge\">ANTI RIBET</span> Sifat determinan",
            "Cari titik potong A",
            "Susun persamaan garis",
            "Rapikan ke bentuk umum",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="x - 12y + 25 = 0"></span></li>
          <li><b>B</b><span data-math="y - 12x + 25 = 0"></span></li>
          <li><b>C</b><span data-math="x + 12y + 11 = 0"></span></li>
          <li><b>D</b><span data-math="y - 12x - 11 = 0"></span></li>
          <li><b>E</b><span data-math="y - 12x + 11 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm amber" data-math="K = \\det(B) \\cdot \\det(C)"></div>
          <div class="formula md" id="s1-det" data-math="= (0 - 2)(0 - 6) = (-2)(-6) = 12"></div>
          <p>Nggak perlu mengalikan matriks B dan C!</p>
        </section>
        <section class="step">
          <div class="formula sm" data-math="(2x - y) + (x + y) = 5 + 1"></div>
          <div class="formula md ice" id="s2-xy" data-math="3x = 6 \\;\\Longrightarrow\\; x = 2,\\; y = -1"></div>
          <p>Jadi titik potongnya <em>A(2, −1)</em>.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: y − (−1) = y + 1!</div>
          <div class="formula sm" data-math="y - (-1) = 12(x - 2)"></div>
          <div class="formula md crimson" id="s3-lin" data-math="y + 1 = 12(x - 2)"></div>
        </section>
        <section class="step">
          <div class="formula sm" data-math="y + 1 = 12x - 24"></div>
          <div class="formula md mint" id="s4-fin" data-math="y - 12x + 25 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="y - 12x + 25 = 0"></div>
          <p id="answer-letter">Jawaban <b>B</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Pakai <span data-math="\\det(BC) = \\det(B)\\det(C)"></span> biar nggak buang waktu kali matriks!</div>
        </section>""",
        "cues": [
            (1, "minus", "M.show('#s1-det', cue(1, 'minus'), starts[2]);"),
            (2, "habis", "M.show('#s2-xy', cue(2, 'habis'), starts[3]);"),
            (3, "tambah", "M.show('#s3-lin', cue(3, 'tambah'), starts[4]);"),
            (4, "pindah", "M.show('#s4-fin', cue(4, 'pindah'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(anti|ribet|determinan|habis|tambah|pindah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="44" y="64" width="452" height="92" rx="18" fill="#1c1319" stroke="#fbbf24" stroke-width="3"/>
      <text x="270" y="122" text-anchor="middle" fill="#fde68a" font-size="31" font-family="Inter,sans-serif" font-weight="800">det(BC) = det(B) · det(C)</text>
      <rect x="44" y="182" width="452" height="84" rx="18" fill="#121b2b" stroke="#60a5fa" stroke-width="3"/>
      <text x="270" y="236" text-anchor="middle" fill="#93c5fd" font-size="31" font-family="Inter,sans-serif" font-weight="800">2x − y = 5  &amp;  x + y = 1</text>
      <rect x="116" y="294" width="308" height="68" rx="14" fill="#31121e" stroke="#f43f5e" stroke-width="2.5"/>
      <text x="270" y="340" text-anchor="middle" fill="#fda4af" font-size="30" font-family="Inter,sans-serif" font-weight="800">Persamaan Garis = ?</text>""",
        "seo_titles": [
            "Persamaan Garis dari Determinan Matriks | Latihan TKA Matematika SMA",
            "Trik Cepat det(BC) = det(B)det(C) pada Soal Garis | UTBK-SNBT",
            "Kombinasi Matriks dan Persamaan Garis Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menyusun persamaan garis lurus yang gradiennya berasal dari determinan hasil kali dua matriks dan melewati titik potong dua garis sebagai penguatan konsep TKA Matematika SMA. Gunakan sifat determinan tanpa mengalikan matriks terlebih dahulu sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Jangan kalikan matriks B dan C dulu! Pakai sifat det(BC) = det(B)·det(C). Jawab dalam 12 detik!",
        "seo_tags": "determinan matriks persamaan garis, sifat determinan BC, titik potong dua garis, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-13",
        "num": "13",
        "h1": "Gradien dari<br>Determinan 3×3",
        "thumb_sub": "Tanpa Cara Sarrus!",
        "vo": [
            "Persamaan garis ini ditulis dalam bentuk determinan tiga kali tiga. Bisa cari gradiennya dalam dua belas detik tanpa cara Sarrus?",
            "Ini trik anti ribetnya! Kalau ada dua baris determinan yang persis sama, nilainya pasti nol. Jadi langsung baca aja baris kedua dan ketiga!",
            "Saat eks koma ye sama dengan satu koma satu, baris pertama sama persis dengan baris kedua. Saat dua koma tiga, sama dengan baris ketiga. Berarti dua titik itu pasti dilewati garis!",
            "Tinggal hitung gradien dari satu koma satu dan dua koma tiga. Tiga kurang satu per dua kurang satu, hasilnya dua!",
            "Jawabannya C. Trik kilatnya, determinan tiga kali tiga untuk garis tinggal ambil dua titik dari baris bawahnya, nggak perlu ekspansi panjang.",
        ],
        "visual": """
      <div class="info-card col">
        <span class="info-tag">PERSAMAAN GARIS</span>
        <div class="info-math lg" data-math="\\begin{vmatrix} 1 & x & y \\\\ 1 & 1 & 1 \\\\ 1 & 2 & 3 \\end{vmatrix} = 0"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill amber">Tanpa cara Sarrus!</span>
        <span class="cond-pill crimson">Cari gradien (m)</span>
      </div>""",
        "headings": [
            "Berapa gradiennya?",
            "<span class=\"smart-badge\">ANTI RIBET</span> Sifat baris sama",
            "Langsung dapat 2 titik!",
            "Hitung gradien dua titik",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="1"></span></li>
          <li><b>B</b><span data-math="-1"></span></li>
          <li><b>C</b><span data-math="2"></span></li>
          <li><b>D</b><span data-math="-2"></span></li>
          <li><b>E</b><span data-math="\\dfrac{1}{2}"></span></li>
        </ul>
        <section class="step">
          <div class="tip-pill amber">2 BARIS IDENTIK → DETERMINAN = 0</div>
          <div class="formula sm" data-math="\\text{Baris 1} = \\text{Baris 2} \\quad\\text{atau}\\quad \\text{Baris 3}"></div>
          <p>Nggak perlu repot ekspansi Sarrus!</p>
        </section>
        <section class="step">
          <div class="formula md crimson" data-math="(x, y) = (1, 1)"></div>
          <div class="formula md ice" id="s2-p2" data-math="(x, y) = (2, 3)"></div>
          <p>Kedua titik ini otomatis terletak pada garis.</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="m = \\dfrac{3 - 1}{2 - 1} = \\dfrac{2}{1}"></div>
          <div class="formula xl mint" id="s3-m" data-math="m = 2"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="m = 2"></div>
          <p id="answer-letter">Jawaban <b>C</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Determinan <span data-math="3\\times 3"></span> garis cukup baca 2 titik di baris bawah, langsung hitung gradien!</div>
        </section>""",
        "cues": [
            (1, "baca", "M.show('#s2-p2', cue(1, 'baca'), starts[2]);"),
            (2, "dua", "M.show('#s2-p2', cue(2, 'dua'), starts[3]);"),
            (3, "hasilnya", "M.show('#s3-m', cue(3, 'hasilnya'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(sarrus|anti|ribetnya|sama|otomatis|gradien|hasilnya|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="64" y="54" width="412" height="218" rx="22" fill="#1c1319" stroke="#f43f5e" stroke-width="3"/>
      <line x1="126" y1="84" x2="126" y2="242" stroke="#fff1f2" stroke-width="5.5" stroke-linecap="round"/>
      <line x1="322" y1="84" x2="322" y2="242" stroke="#fff1f2" stroke-width="5.5" stroke-linecap="round"/>
      <text x="168" y="122" text-anchor="middle" fill="#fda4af" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="224" y="122" text-anchor="middle" fill="#fda4af" font-size="36" font-family="Inter,sans-serif" font-weight="800">x</text>
      <text x="280" y="122" text-anchor="middle" fill="#fda4af" font-size="36" font-family="Inter,sans-serif" font-weight="800">y</text>
      <text x="168" y="176" text-anchor="middle" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="224" y="176" text-anchor="middle" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="280" y="176" text-anchor="middle" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="168" y="230" text-anchor="middle" fill="#93c5fd" font-size="36" font-family="Inter,sans-serif" font-weight="800">1</text>
      <text x="224" y="230" text-anchor="middle" fill="#93c5fd" font-size="36" font-family="Inter,sans-serif" font-weight="800">2</text>
      <text x="280" y="230" text-anchor="middle" fill="#93c5fd" font-size="36" font-family="Inter,sans-serif" font-weight="800">3</text>
      <text x="380" y="176" text-anchor="middle" fill="#fff1f2" font-size="38" font-family="Inter,sans-serif" font-weight="800">= 0</text>
      <rect x="150" y="302" width="240" height="64" rx="14" fill="#2d200b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="270" y="346" text-anchor="middle" fill="#fde68a" font-size="34" font-family="Inter,sans-serif" font-weight="800">m = ?</text>""",
        "seo_titles": [
            "Gradien Garis dari Determinan 3x3 Tanpa Sarrus | TKA Matematika SMA",
            "Trik Baca 2 Titik dari Matriks Determinan Garis | UTBK-SNBT",
            "Persamaan Garis Bentuk Determinan 3x3 | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan gradien garis lurus yang dinyatakan dalam bentuk determinan tiga kali tiga tanpa ekspansi panjang sebagai penguatan konsep TKA Matematika SMA. Gunakan sifat dua baris identik bernilai nol untuk langsung membaca dua titik garis sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak usah pakai cara Sarrus! Tinggal lirik dua baris bawahnya, langsung ketemu gradiennya dalam 12 detik!",
        "seo_tags": "determinan 3x3 persamaan garis, gradien tanpa Sarrus, sifat determinan baris sama, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-14",
        "num": "14",
        "h1": "Prediksi Produksi<br>Garis Lurus",
        "thumb_sub": "Awas Selisih Tahun!",
        "vo": [
            "Grafik produksi pabrik per tahun berbentuk garis lurus. Tahun pertama seratus sepuluh unit, tahun ketiga seratus lima puluh unit. Produksi tahun kelima belas berapa? Jawab dalam dua belas detik.",
            "Karena berupa garis lurus, kenaikan tiap tahunnya selalu sama alias gradien! Dari tahun satu ke tahun tiga naik empat puluh unit dalam dua tahun, jadi naik dua puluh unit per tahun.",
            "Nah, hati-hati jebakan di sini ya. Dari tahun pertama ke tahun kelima belas itu loncat empat belas tahun, bukan lima belas! Kalau kali lima belas nanti kepleset ke opsi C.",
            "Tinggal tambahin ke modal awal. Seratus sepuluh tambah empat belas kali dua puluh, yaitu seratus sepuluh tambah dua ratus delapan puluh, hasilnya tiga ratus sembilan puluh unit.",
            "Jawabannya B. Trik kilatnya, soal cerita garis lurus itu sama aja kayak barisan aritmatika, selalu cek selisih tahunnya.",
        ],
        "visual": """
      <svg viewBox="0 0 826 420" role="img" aria-label="Grafik linear hasil produksi pabrik dari tahun 1 hingga tahun 15">
        <path class="axis" d="M62 346H496m-13-7 13 7-13 7M96 382V34m-7 13 7-13 7 13"/>
        <text x="412" y="384" class="axis-label" font-size="24">Tahun</text>
        <text x="114" y="54" class="axis-label" font-size="24">Unit</text>
        <path class="line-crimson" d="M126 300L198 256"/>
        <path d="M198 256L458 98" fill="none" stroke="#60a5fa" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>
        <circle cx="126" cy="300" r="9" fill="#fb7185" stroke="#151015" stroke-width="2.5"/>
        <circle cx="198" cy="256" r="9" fill="#fde68a" stroke="#151015" stroke-width="2.5"/>
        <circle cx="458" cy="98" r="10" fill="#60a5fa" stroke="#151015" stroke-width="2.5"/>
        <text x="140" y="330" class="crimson" font-size="22">(1, 110)</text>
        <text x="206" y="286" class="amber" font-size="22">(3, 150)</text>
        <text x="430" y="76" text-anchor="middle" class="ice" font-size="23">(15, ?)</text>
        <g id="hl-step">
          <path class="chalk-amber" d="M126 248L198 206" pathLength="100"/>
          <rect x="112" y="136" width="176" height="50" rx="12" fill="#2d200b" stroke="#fbbf24" stroke-width="2"/>
          <text x="200" y="170" text-anchor="middle" class="amber" font-size="23">+20 / thn</text>
        </g>
        <rect x="518" y="48" width="288" height="324" rx="20" fill="#1c1319" stroke="#492332" stroke-width="2.5"/>
        <text x="662" y="96" text-anchor="middle" class="crimson" font-size="24">DATA PRODUKSI</text>
        <line x1="546" y1="114" x2="778" y2="114" stroke="#492332" stroke-width="2"/>
        <text x="662" y="168" text-anchor="middle" fill="#fda4af" font-size="25">Thn 1 → 110 unit</text>
        <text x="662" y="220" text-anchor="middle" fill="#fde68a" font-size="25">Thn 3 → 150 unit</text>
        <text x="662" y="270" text-anchor="middle" fill="#e2cfd6" font-size="23">Grafik garis lurus</text>
        <rect x="556" y="298" width="212" height="52" rx="12" fill="#14243e" stroke="#60a5fa" stroke-width="2"/>
        <text x="662" y="334" text-anchor="middle" class="ice" font-size="25">Thn 15 = ?</text>
      </svg>""",
        "headings": [
            "Produksi tahun ke-15?",
            "Cari laju kenaikan (gradien)",
            "Hati-hati selisih tahun!",
            "Hitung produksi akhir",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="370"></span></li>
          <li><b>B</b><span data-math="390"></span></li>
          <li><b>C</b><span data-math="410"></span></li>
          <li><b>D</b><span data-math="430"></span></li>
          <li><b>E</b><span data-math="670"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm" data-math="m = \\dfrac{150 - 110}{3 - 1} = \\dfrac{40}{2}"></div>
          <div class="formula md amber" id="s1-m" data-math="m = 20 \\text{ unit/tahun}"></div>
          <p>Garis lurus berarti kenaikan tiap tahun tetap.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: 15 − 1 = 14, BUKAN 15!</div>
          <div class="formula md" data-math="\\text{Thn } 1 \\longrightarrow \\text{Thn } 15"></div>
          <div class="formula md ice" id="s2-d" data-math="\\Delta t = 15 - 1 = 14 \\text{ tahun}"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="110 + 14 \\times 20 = 110 + 280"></div>
          <div class="formula xl mint" id="s3-ans" data-math="= 390"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="390"></div>
          <p id="answer-letter">Jawaban <b>B</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Soal cerita garis lurus sama kayak aritmatika — selalu cek selisih <span data-math="(n - 1)"></span>!</div>
        </section>""",
        "cues": [
            (1, "dua", "drawPath('#hl-step', cue(1, 'dua'), starts[5]); M.show('#s1-m', cue(1, 'dua'), starts[2]);"),
            (2, "empat", "M.show('#s2-d', cue(2, 'empat'), starts[3]);"),
            (3, "hasilnya", "M.show('#s3-ans', cue(3, 'hasilnya'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|naik|jebakan|empat|tambahin|hasilnya|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M58 326H478M88 358V48" stroke="#94a3b8" stroke-width="4.5" fill="none" stroke-linecap="round"/>
      <path d="M126 286L208 238" stroke="#f43f5e" stroke-width="10" stroke-linecap="round"/>
      <path d="M208 238L442 102" stroke="#60a5fa" stroke-width="9" stroke-dasharray="14 10" stroke-linecap="round"/>
      <circle cx="126" cy="286" r="11" fill="#fb7185"/>
      <circle cx="208" cy="238" r="11" fill="#fde68a"/>
      <circle cx="442" cy="102" r="12" fill="#60a5fa"/>
      <text x="148" y="316" fill="#fda4af" font-size="26" font-family="Inter,sans-serif" font-weight="800">(1, 110)</text>
      <text x="228" y="268" fill="#fde68a" font-size="26" font-family="Inter,sans-serif" font-weight="800">(3, 150)</text>
      <rect x="294" y="294" width="208" height="68" rx="14" fill="#14243e" stroke="#60a5fa" stroke-width="2.5"/>
      <text x="398" y="340" text-anchor="middle" fill="#93c5fd" font-size="30" font-family="Inter,sans-serif" font-weight="800">Thn 15 = ?</text>""",
        "seo_titles": [
            "Soal Cerita Grafik Linear Produksi Pabrik | TKA Matematika SMA",
            "Prediksi Nilai Tahun ke-15 dari Garis Lurus | UTBK-SNBT",
            "Aplikasi Gradien pada Laju Produksi | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menyelesaikan soal cerita grafik produksi pabrik berbentuk garis lurus untuk memprediksi hasil tahun ke-15 sebagai penguatan konsep TKA Matematika SMA. Gunakan konsep gradien sebagai laju kenaikan tetap dan ketelitian selisih tahun sebagai bekal Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Banyak yang kepleset dikali 15 padahal cuma loncat 14 tahun! Coba hitung dalam 12 detik.",
        "seo_tags": "soal cerita garis lurus, grafik linear produksi pabrik, aplikasi gradien, barisan aritmatika linear, TKA Matematika SMA, Penalaran Matematika UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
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
      <div class="presenter">
        <img src="../../../assets/presenter-azzam.png" alt="">
        <div class="voice" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
      <div class="title-box">
        <p class="badge-pill">LATIHAN SOAL 4 · NO. {item["num"]}</p>
        <h1>{item["h1"]}</h1>
      </div>
    </header>

    <section class="visual-deck">{item["visual"]}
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

Sumber soal: Bab 4 Persamaan Garis, Latihan Soal 4 (Soal Latihan - 1) No. {int(item["num"])}, halaman 82–83, dari PDF yang disediakan.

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
