#!/usr/bin/env python3
"""build_bab04_latihan_batch1.py - Generate Latihan Soal 4 No. 2-7 (Emerald Matrix Studio, Azzam + Ardi)."""
from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters" / "bab-04-persamaan-garis"
OUT_DIR = ROOT / "out" / "bab-04-persamaan-garis"

BASE_STYLE_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #ecfdf5; font-family: Inter, system-ui, sans-serif; }
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 16% 10%, #104034 0%, transparent 46%),
    radial-gradient(ellipse at 88% 82%, #332710 0%, transparent 46%),
    #081210;
}

/* Header: Pill Tag + Title LEFT, Squircle Presenter RIGHT (Azzam) */
.top-bar {
  position: absolute; z-index: 3; top: 90px; left: 56px; width: 882px; height: 204px;
  display: flex; align-items: center; justify-content: space-between; gap: 24px;
}
.title-box { flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.badge-pill {
  margin: 0; padding: 7px 20px; border-radius: 99px;
  border: 2px solid #34d399; background: #0c2921; color: #fde68a;
  font-size: 26px; font-weight: 850; letter-spacing: .06em;
}
h1 {
  margin: 0; font-size: 70px; font-weight: 860; line-height: .96; letter-spacing: -2.6px;
  color: #ecfdf5;
}
.presenter {
  position: relative; flex: 0 0 192px; width: 192px; height: 192px;
  border-radius: 44px; border: 3px solid #34d399;
  background: radial-gradient(circle at 50% 78%, #164437, #0a1815 72%);
  box-shadow: 0 0 26px rgba(52, 211, 153, 0.22);
  overflow: hidden;
}
.presenter img {
  width: 100%; height: 100%; object-fit: cover; object-position: center top; padding-top: 0;
}
.voice {
  position: absolute; right: 10px; bottom: 10px;
  display: flex; gap: 4px; align-items: center;
  padding: 5px 8px; border: 2px solid #34d399; border-radius: 14px; background: #0a1e18;
}
.voice i { width: 4px; height: 14px; border-radius: 3px; background: #fde68a; }

/* Diagonal Matrix Visual Deck */
.visual-deck {
  position: absolute; z-index: 2; top: 314px; left: 56px; width: 882px; height: 472px;
  border-radius: 26px; border: 2px solid #1e4d3f;
  background-color: #0b1714;
  background-image:
    repeating-linear-gradient(45deg, rgba(52, 211, 153, .07) 0 1.5px, transparent 1.5px 34px),
    repeating-linear-gradient(-45deg, rgba(52, 211, 153, .07) 0 1.5px, transparent 1.5px 34px);
  overflow: hidden; padding: 24px 28px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px;
}
.visual-deck > svg { width: 822px; height: 416px; display: block; }
.visual-deck > svg text {
  font-size: 30px; font-weight: 800; paint-order: stroke; stroke: #0b1714;
  stroke-width: 7px; stroke-linejoin: round;
}
.axis { fill: none; stroke: #7ea395; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }
.axis-label { fill: #d1fae5; font-style: italic; }
.line-emerald { fill: none; stroke: #34d399; stroke-width: 8; stroke-linecap: round; }
.line-gold { fill: none; stroke: #fbbf24; stroke-width: 8; stroke-linecap: round; }
.line-coral { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; }
.line-sky { fill: none; stroke: #38bdf8; stroke-width: 8; stroke-linecap: round; }
.chalk-coral { fill: none; stroke: #fb7185; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-emerald { fill: none; stroke: #34d399; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-gold { fill: none; stroke: #fbbf24; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.chalk-sky { fill: none; stroke: #38bdf8; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
.emerald { color: #34d399; fill: #34d399; }
.gold { color: #fde68a; fill: #fbbf24; }
.coral { color: #fda4af; fill: #fb7185; }
.sky { color: #7dd3fc; fill: #38bdf8; }

/* Structured Algebra Problem Cards inside Visual Deck */
.info-card {
  width: 100%; padding: 20px 26px; border-radius: 20px;
  border: 2px solid #245344; background: #0f1f1a;
  display: flex; align-items: center; justify-content: space-between; gap: 18px;
}
.info-card.col { flex-direction: column; align-items: center; text-align: center; gap: 14px; padding: 26px 26px; }
.info-card.gold-b { border-color: #9a6d17; background: #1f190b; }
.info-card.coral-b { border-color: #a8324a; background: #261219; }
.info-card.emerald-b { border-color: #34d399; background: #0c261f; }
.info-tag {
  flex: 0 0 auto; padding: 7px 16px; border-radius: 12px;
  border: 2px solid #34d399; background: #0c2921; color: #34d399;
  font-size: 24px; font-weight: 850; letter-spacing: .05em;
}
.info-tag.gold { border-color: #fbbf24; background: #2d210b; color: #fde68a; }
.info-tag.coral { border-color: #fb7185; background: #2e131b; color: #fda4af; }
.info-math { font-size: 40px; color: #ecfdf5; white-space: nowrap; }
.info-math.lg { font-size: 48px; }
.info-math.sm { font-size: 35px; }
.cond-row { display: flex; align-items: center; justify-content: center; gap: 16px; flex-wrap: wrap; }
.cond-pill {
  padding: 10px 24px; border-radius: 99px; border: 2px solid #fbbf24;
  background: #2d210b; color: #fde68a; font-size: 29px; font-weight: 820;
}
.cond-pill.emerald { border-color: #34d399; background: #0c2921; color: #6ee7b7; }
.cond-pill.coral { border-color: #fb7185; background: #2e131b; color: #fda4af; }

/* Answer Deck (Bottom Emerald Accent Bar) */
.answer-deck {
  position: absolute; z-index: 3; top: 806px; left: 56px; width: 882px; height: 646px;
  border-radius: 26px; border: 2px solid #225445; border-bottom: 6px solid #34d399;
  background: #0f1d19; overflow: hidden;
}
.headings { position: absolute; top: 26px; left: 30px; right: 28px; height: 70px; }
h2 {
  position: absolute; inset: 0; margin: 0; display: flex; align-items: center; gap: 14px;
  font-size: 45px; font-weight: 820; letter-spacing: -1.4px; color: #ecfdf5; white-space: nowrap;
}
.smart-badge {
  display: inline-block; padding: 6px 16px; border-radius: 99px;
  border: 2px solid #fbbf24; background: #2d210b; color: #fde68a;
  font-size: 23px; font-weight: 850; letter-spacing: .06em;
}
.details { position: absolute; inset: 108px 30px 28px; }
.options {
  position: absolute; inset: 0; display: grid; grid-template-columns: 1fr 1fr;
  gap: 14px; margin: 0; padding: 0; list-style: none;
}
.options li {
  display: flex; align-items: center; gap: 22px; padding: 10px 24px;
  border: 2px solid #245344; border-radius: 18px; background: #0a1613; font-size: 50px; font-weight: 760;
}
.options b {
  display: grid; place-items: center; flex: 0 0 54px; height: 54px; font-size: 38px;
  border-radius: 14px; color: #fde68a; background: #14362b; border: 2px solid #34d399;
}
.options.stack { grid-template-columns: 1fr; gap: 12px; }
.options.stack li { font-size: 44px; padding: 8px 24px; }
.step {
  position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 22px; padding: 14px 8px; text-align: center;
}
.formula { font-size: 62px; white-space: nowrap; color: #ecfdf5; }
.formula.xl { font-size: 88px; }
.formula.lg { font-size: 72px; }
.formula.md { font-size: 52px; }
.formula.sm { font-size: 42px; }
.formula.xs { font-size: 35px; }
.formula.xxs { font-size: 31px; }
.formula.emerald { color: #34d399; }
.formula.gold { color: #fde68a; }
.formula.coral { color: #fda4af; }
.formula.sky { color: #7dd3fc; }
.step p { margin: 0; font-size: 38px; font-weight: 660; line-height: 1.22; color: #b8d8cc; }
.tip-pill {
  padding: 8px 22px; border-radius: 99px; border: 2px solid #a8324a;
  background: #2e131b; color: #fda4af; font-size: 24px; font-weight: 820; letter-spacing: .04em;
}
.tip-pill.gold { border-color: #9a6d17; background: #2d210b; color: #fde68a; }
.answer {
  background: #0c2921; border-radius: 22px; border: 2px solid #34d399; color: #6ee7b7; gap: 18px;
}
.answer .formula { font-size: 84px; color: #6ee7b7; }
.answer .formula.sm { font-size: 52px; }
.answer p#answer-letter { font-size: 50px; color: #fde68a; font-weight: 800; margin: 0; }
.trick-box {
  padding: 15px 22px; border-radius: 18px; border: 2px solid #9a6d17;
  background: #221a0a; color: #fef3c7; font-size: 30px; font-weight: 720; line-height: 1.28;
  max-width: 770px;
}
.trick-box b { color: #fde047; letter-spacing: .04em; }

/* Timer, Captions & Progress */
#timer { position: absolute; z-index: 4; top: 1474px; left: 56px; width: 882px; }
.timer-row { display: flex; align-items: center; justify-content: space-between; font-size: 36px; font-weight: 800; color: #34d399; }
#seconds { position: relative; width: 92px; height: 68px; text-align: right; color: #fde68a; font-size: 58px; font-variant-numeric: tabular-nums; }
#seconds span { position: absolute; right: 0; }
.timer-track, .progress { height: 8px; border-radius: 99px; background: #1c3a30; overflow: hidden; }
#timer-fill, #progress-fill {
  height: 100%; border-radius: inherit; transform-origin: left center;
  background: linear-gradient(90deg, #34d399 0%, #fbbf24 55%, #38bdf8 100%);
}
#timer p { margin: 14px 0 0; font-size: 36px; color: #b8d8cc; }
#captions { position: absolute; z-index: 4; top: 1620px; left: 56px; width: 882px; height: 130px; }
.caption { position: absolute; inset: 0; display: grid; place-items: center; text-align: center; font-size: 46px; font-weight: 760; line-height: 1.12; }
.caption div { padding: 12px 24px; border: 2px solid #246b55; border-radius: 20px; background: #0d1d19; }
.progress { position: absolute; z-index: 4; top: 1774px; left: 56px; width: 882px; }
.katex { font-size: 1.04em; }
"""

THUMB_CSS = """* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, system-ui, sans-serif; color: #ecfdf5; }
main {
  position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 18% 18%, #104034, transparent 52%),
    radial-gradient(ellipse at 86% 82%, #332710, transparent 50%),
    #081210;
}
header { position: relative; z-index: 2; display: flex; flex-direction: column; align-items: flex-start; }
.pill {
  margin: 0 0 22px; padding: 10px 26px; border-radius: 99px;
  border: 3px solid #34d399; background: #0c2921; color: #fde68a;
  font-weight: 850; letter-spacing: .06em;
}
h1 { margin: 0; font-weight: 860; line-height: .96; letter-spacing: -.045em; }
.subtitle { margin: 18px 0 0; color: #fda4af; font-weight: 780; letter-spacing: -.02em; }
.diagram { position: absolute; z-index: 1; }
.portrait { width: 1080px; height: 1920px; padding: 192px 84px; }
.portrait .pill { font-size: 32px; }
.portrait h1 { font-size: 118px; }
.portrait .subtitle { font-size: 46px; }
.portrait .diagram { width: 912px; left: 84px; top: 904px; }
.landscape { width: 1280px; height: 720px; padding: 124px 66px; }
.landscape .pill { font-size: 24px; padding: 8px 20px; margin-bottom: 18px; }
.landscape h1 { font-size: 84px; }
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
        M.kf(span, 'color', [[0, '#ecfdf5'], [Math.max(0, frame(word.start) - 1), '#ecfdf5'], [frame(word.start), '#fde047']]);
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
        <pattern id="diag" width="32" height="32" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <path d="M0 0H32M0 0V32" fill="none" stroke="rgba(52,211,153,0.12)" stroke-width="1.5"/>
        </pattern>
      </defs>
      <rect x="2" y="2" width="536" height="398" rx="30" fill="#0b1714" stroke="#34d399" stroke-width="3.5"/>
      <rect x="2" y="2" width="536" height="398" rx="30" fill="url(#diag)"/>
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
        "slug": "latihan-04-soal-02",
        "num": "02",
        "h1": "Dua Garis<br>Tegak Lurus",
        "thumb_sub": "Trik Anti Pecahan!",
        "vo": [
            "Garis ge dan garis ha ini saling tegak lurus. Bisa cari nilai aa dalam dua belas detik?",
            "Pertama, kelompokkin dulu koefisien eks dan ye. Garis ge jadi aa tambah dua eks tambah aa kurang dua ye. Garis ha jadi minus satu kurang tiga aa eks tambah lima tambah tiga aa ye.",
            "Pakai cara anti ribet buat tegak lurus, A satu A dua tambah B satu B dua sama dengan nol. Masukin aja semua koefisiennya tanpa pakai pecahan.",
            "Waktu dibongkar, minus tiga aa kuadrat ketemu plus tiga aa kuadrat. Kerennya, kuadratnya langsung hilang! Sisa minus delapan aa kurang dua belas sama dengan nol.",
            "Pindahin jadi delapan aa sama dengan minus dua belas. Sederhanain bagi empat, dapat aa sama dengan minus tiga per dua.",
            "Jawabannya A. Trik kilatnya, pakai rumus A satu A dua tambah B satu B dua sama dengan nol biar hitungannya bebas pecahan.",
        ],
        "visual": """
      <div class="info-card">
        <span class="info-tag">GARIS g</span>
        <div class="info-math sm" data-math="a(x + y) + 2(x - y) = 0"></div>
      </div>
      <div class="info-card">
        <span class="info-tag gold">GARIS h</span>
        <div class="info-math sm" data-math="(5y - x) + 3a(y - x) = 5"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill emerald">g ⊥ h (Tegak Lurus)</span>
        <span class="cond-pill">Cari nilai a</span>
      </div>""",
        "headings": [
            "Berapa nilai <em>a</em>?",
            "Kelompokkan koefisien",
            "<span class=\"smart-badge\">ANTI RIBET</span> Syarat tegak lurus",
            "Kuadrat saling coret!",
            "Hitung nilai akhir <em>a</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="-\\dfrac{3}{2}"></span></li>
          <li><b>B</b><span data-math="-1"></span></li>
          <li><b>C</b><span data-math="\\dfrac{2}{3}"></span></li>
          <li><b>D</b><span data-math="1"></span></li>
          <li><b>E</b><span data-math="\\dfrac{3}{2}"></span></li>
        </ul>
        <section class="step">
          <div class="formula xs emerald" data-math="g:\\;(a+2)x + (a-2)y = 0"></div>
          <div class="formula xs gold" id="s1-h" data-math="h:\\;(-1-3a)x + (5+3a)y = 5"></div>
          <p>Pisahkan koefisien <em>x</em> dan <em>y</em> tiap garis.</p>
        </section>
        <section class="step">
          <div class="formula sm gold" data-math="A_1 A_2 + B_1 B_2 = 0"></div>
          <div class="formula xxs" id="s2-sub" data-math="(a+2)(-1-3a) + (a-2)(5+3a) = 0"></div>
          <p>Langsung kali koefisien tanpa pecahan!</p>
        </section>
        <section class="step">
          <div class="formula xxs" data-math="(-3a^2 - 7a - 2) + (3a^2 - a - 10) = 0"></div>
          <div class="formula md coral" id="s3-cancel" data-math="-8a - 12 = 0"></div>
          <p><span data-math="-3a^2 + 3a^2 = 0"></span> — langsung habis!</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="8a = -12"></div>
          <div class="formula lg emerald" id="s4-ans" data-math="a = -\\dfrac{3}{2}"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="a = -\\dfrac{3}{2}"></div>
          <p id="answer-letter">Jawaban <b>A</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Pakai <span data-math="A_1A_2 + B_1B_2 = 0"></span> biar hitung tegak lurus bebas pecahan!</div>
        </section>""",
        "cues": [
            (1, "ha", "M.show('#s1-h', cue(1, 'ha'), starts[2]);"),
            (2, "masukin", "M.show('#s2-sub', cue(2, 'masukin'), starts[3]);"),
            (3, "hilang", "M.show('#s3-cancel', cue(3, 'hilang'), starts[4]);"),
            (4, "sederhanain", "M.show('#s4-ans', cue(4, 'sederhanain'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(tegak|lurus|koefisien|anti|ribet|pecahan|hilang|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M110 318L422 96" stroke="#34d399" stroke-width="9" stroke-linecap="round"/>
      <path d="M174 72L368 344" stroke="#fbbf24" stroke-width="9" stroke-linecap="round"/>
      <path d="M250 218L270 204L284 224" stroke="#fda4af" stroke-width="5" fill="none"/>
      <text x="108" y="274" fill="#34d399" font-size="36" font-family="Inter,sans-serif" font-weight="800">g</text>
      <text x="198" y="96" fill="#fde68a" font-size="36" font-family="Inter,sans-serif" font-weight="800">h</text>
      <rect x="336" y="294" width="168" height="66" rx="16" fill="#2d210b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="420" y="339" text-anchor="middle" fill="#fde68a" font-size="32" font-family="Inter,sans-serif" font-weight="800">a = ?</text>""",
        "seo_titles": [
            "Cari Parameter Dua Garis Tegak Lurus | Latihan TKA Matematika SMA",
            "Trik Cepat Garis Tegak Lurus Tanpa Pecahan | UTBK-SNBT",
            "Koefisien Garis Lurus Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan nilai parameter a agar dua garis berbentuk aljabar saling tegak lurus sebagai penguatan konsep TKA Matematika SMA. Gunakan rumus koefisien bebas pecahan dan penyederhanaan aljabar sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak perlu ribet bikin pecahan! Pakai rumus koefisien buat garis tegak lurus. Coba cari nilai a dalam 12 detik!",
        "seo_tags": "dua garis tegak lurus, cari parameter a garis, persamaan garis lurus, A1A2 + B1B2 = 0, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-03",
        "num": "03",
        "h1": "Syarat Garis<br>Tegak Lurus",
        "thumb_sub": "Rumus Wajib Hafal!",
        "vo": [
            "Dua garis aa satu eks tambah be satu ye sama dengan ce satu, dan aa dua eks tambah be dua ye sama dengan ce dua, saling tegak lurus. Syarat mana yang benar? Jawab dalam dua belas detik.",
            "Ingat gradien dari bentuk umum. Garis pertama punya gradien minus aa satu per be satu. Garis kedua punya gradien minus aa dua per be dua.",
            "Karena tegak lurus, hasil kali gradiennya minus satu. Minus ketemu minus jadi positif, jadi aa satu aa dua per be satu be dua sama dengan minus satu.",
            "Tinggal kali silang, dapat aa satu aa dua sama dengan minus be satu be dua. Pindah ke kiri, tandanya jadi plus, aa satu aa dua tambah be satu be dua sama dengan nol.",
            "Jawabannya D. Trik kilatnya gampang banget, tegak lurus tinggal kaliin koefisien eks ditambah kaliin koefisien ye sama dengan nol.",
        ],
        "visual": """
      <svg viewBox="0 0 822 416" role="img" aria-label="Dua garis tegak lurus l1 dan l2">
        <path class="line-emerald" d="M180 340L604 88"/>
        <path class="line-gold" d="M285 34L499 394"/>
        <text x="116" y="378" class="emerald" font-size="30">ℓ₁: a₁x + b₁y = c₁</text>
        <text x="488" y="68" class="gold" font-size="30">ℓ₂: a₂x + b₂y = c₂</text>
        <g id="hl-sq">
          <path class="chalk-coral" d="M373 225L362 206L381 195" pathLength="100"/>
          <rect x="60" y="60" width="184" height="58" rx="16" fill="#2e131b" stroke="#fb7185" stroke-width="2.5"/>
          <text x="152" y="100" text-anchor="middle" class="coral" font-size="28">m₁ · m₂ = −1</text>
        </g>
        <circle cx="392" cy="214" r="8" fill="#ecfdf5" stroke="#0b1714" stroke-width="3"/>
      </svg>""",
        "headings": [
            "Syarat tegak lurus?",
            "Gradien kedua garis",
            "Kalikan kedua gradien",
            "Kali silang &amp; rapikan",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options stack" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="a_1 b_1 - a_2 b_2 = 0"></span></li>
          <li><b>B</b><span data-math="a_1 a_2 - b_1 b_2 = 0"></span></li>
          <li><b>C</b><span data-math="a_1 b_1 + a_2 b_2 = 0"></span></li>
          <li><b>D</b><span data-math="a_1 a_2 + b_1 b_2 = 0"></span></li>
          <li><b>E</b><span data-math="a_1 b_2 + a_2 b_1 = 0"></span></li>
        </ul>
        <section class="step">
          <div class="formula md emerald" data-math="m_1 = -\\dfrac{a_1}{b_1}"></div>
          <div class="formula md gold" id="s1-m2" data-math="m_2 = -\\dfrac{a_2}{b_2}"></div>
          <p>Rumus gradien bentuk <span data-math="ax+by=c"></span>.</p>
        </section>
        <section class="step">
          <div class="formula sm" data-math="\\left(-\\dfrac{a_1}{b_1}\\right)\\left(-\\dfrac{a_2}{b_2}\\right) = -1"></div>
          <div class="formula md coral" id="s2-pos" data-math="\\dfrac{a_1 a_2}{b_1 b_2} = -1"></div>
          <p>Minus kali minus jadi positif!</p>
        </section>
        <section class="step">
          <div class="formula md" data-math="a_1 a_2 = -b_1 b_2"></div>
          <div class="formula md emerald" id="s3-move" data-math="a_1 a_2 + b_1 b_2 = 0"></div>
        </section>
        <section class="step answer">
          <div class="formula sm" data-math="a_1 a_2 + b_1 b_2 = 0"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Tegak lurus → kali koefisien <em>x</em> + kali koefisien <em>y</em> = 0!</div>
        </section>""",
        "cues": [
            (1, "kedua", "M.show('#s1-m2', cue(1, 'kedua'), starts[2]);"),
            (2, "tegak", "drawPath('#hl-sq', cue(2, 'tegak'), starts[5]);"),
            (2, "positif", "M.show('#s2-pos', cue(2, 'positif'), starts[3]);"),
            (3, "pindah", "M.show('#s3-move', cue(3, 'pindah'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(gradien|tegak|lurus|positif|silang|pindah|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M96 300L438 96" stroke="#34d399" stroke-width="10" stroke-linecap="round"/>
      <path d="M188 54L348 352" stroke="#fbbf24" stroke-width="10" stroke-linecap="round"/>
      <path d="M242 213L229 189L253 176" stroke="#fb7185" stroke-width="6" fill="none"/>
      <rect x="318" y="302" width="184" height="62" rx="16" fill="#2e131b" stroke="#fb7185" stroke-width="2.5"/>
      <text x="410" y="344" text-anchor="middle" fill="#fda4af" font-size="28" font-family="Inter,sans-serif" font-weight="800">m₁ · m₂ = −1</text>""",
        "seo_titles": [
            "Syarat Dua Garis Bentuk Umum Tegak Lurus | Latihan TKA Matematika SMA",
            "Bukti Cepat Rumus Tegak Lurus a1a2 + b1b2 = 0 | UTBK-SNBT",
            "Hubungan Koefisien Dua Garis Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menurunkan syarat dua garis lurus bentuk umum saling tegak lurus sebagai penguatan konsep TKA Matematika SMA. Kuasai pembuktian dari hasil kali gradien menjadi hubungan koefisien sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Nggak cuma hafal, ini bukti super cepat syarat dua garis tegak lurus! Coba jawab dalam 12 detik.",
        "seo_tags": "syarat dua garis tegak lurus, rumus tegak lurus garis, gradien bentuk umum, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-04",
        "num": "04",
        "h1": "Cari Koordinat<br>Garis ⊥",
        "thumb_sub": "Awas Jebakan Minus!",
        "vo": [
            "Garis ge lewat dua koma satu dan minus satu koma tiga. Garis ha lewat minus satu koma satu dan empat koma ka. Kalau ha tegak lurus ge, berapa nilai ka dalam dua belas detik?",
            "Pertama, cari gradien garis ge pakai selisih ye bagi selisih eks. Tiga kurang satu per minus satu kurang dua, hasilnya minus dua per tiga.",
            "Karena ha tegak lurus ge, pakai trik cepat aja. Balik pecahan dan balik tandanya, langsung dapat gradien ha sama dengan tiga per dua.",
            "Sekarang tulis gradien ha dari dua titiknya. Hati-hati jebakan penyebut ya, empat kurang minus satu itu lima, bukan tiga. Jadi ka kurang satu per lima sama dengan tiga per dua.",
            "Kaliin lima ke kanan, ka kurang satu sama dengan lima belas per dua, alias tujuh setengah. Tambah satu, ketemu ka sama dengan delapan setengah.",
            "Jawabannya E. Trik kilatnya, untuk gradien tegak lurus cukup balik pecahan dan balik tanda, lalu waspada minus ketemu minus.",
        ],
        "visual": """
      <svg viewBox="0 0 822 416" role="img" aria-label="Garis g dan h saling tegak lurus dengan koordinat titik">
        <path class="axis" d="M52 354H468m-13-7 13 7-13 7M160 390V28m-7 13 7-13 7 13"/>
        <text x="454" y="388" class="axis-label" font-size="26">x</text>
        <text x="176" y="48" class="axis-label" font-size="26">y</text>
        <path class="line-emerald" d="M74 213L282 351"/>
        <path class="line-gold" d="M104 348L314 33"/>
        <g id="hl-perp">
          <path class="chalk-coral" d="M166 255L179 264L170 277" pathLength="100"/>
          <text x="322" y="138" class="gold" font-size="28">mₕ = 3/2</text>
        </g>
        <circle cx="124" cy="246" r="8" fill="#34d399" stroke="#0b1714" stroke-width="2.5"/>
        <circle cx="232" cy="318" r="8" fill="#34d399" stroke="#0b1714" stroke-width="2.5"/>
        <circle cx="124" cy="318" r="8" fill="#fde68a" stroke="#0b1714" stroke-width="2.5"/>
        <circle cx="304" cy="48" r="8" fill="#fde68a" stroke="#0b1714" stroke-width="2.5"/>
        <text x="44" y="246" class="emerald" font-size="23">(−1,3)</text>
        <text x="242" y="318" class="emerald" font-size="23">(2,1)</text>
        <text x="44" y="338" class="gold" font-size="23">(−1,1)</text>
        <text x="318" y="56" class="gold" font-size="24">(4, k)</text>
        <rect x="498" y="42" width="302" height="332" rx="20" fill="#0f1f1a" stroke="#245344" stroke-width="2.5"/>
        <text x="649" y="88" text-anchor="middle" class="emerald" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="106" x2="770" y2="106" stroke="#245344" stroke-width="2"/>
        <text x="649" y="158" text-anchor="middle" fill="#ecfdf5" font-size="25">g: (2,1) &amp; (−1,3)</text>
        <text x="649" y="216" text-anchor="middle" fill="#fde68a" font-size="25">h: (−1,1) &amp; (4,k)</text>
        <rect x="546" y="256" width="206" height="58" rx="14" fill="#2d210b" stroke="#fbbf24" stroke-width="2"/>
        <text x="649" y="295" text-anchor="middle" class="gold" font-size="30">h ⊥ g · k = ?</text>
      </svg>""",
        "headings": [
            "Berapa nilai <em>k</em>?",
            "Cari gradien garis <em>g</em>",
            "Trik gradien tegak lurus",
            "Susun persamaan gradien <em>h</em>",
            "Hitung nilai <em>k</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="2\\frac{1}{2}"></span></li>
          <li><b>B</b><span data-math="3"></span></li>
          <li><b>C</b><span data-math="4\\frac{1}{2}"></span></li>
          <li><b>D</b><span data-math="6"></span></li>
          <li><b>E</b><span data-math="8\\frac{1}{2}"></span></li>
        </ul>
        <section class="step">
          <div class="formula md" data-math="m_g = \\dfrac{3 - 1}{-1 - 2}"></div>
          <div class="formula lg emerald" id="s1-mg" data-math="m_g = -\\dfrac{2}{3}"></div>
        </section>
        <section class="step">
          <div class="tip-pill gold">BALIK PECAHAN &amp; BALIK TANDA</div>
          <div class="formula md" data-math="m_g = -\\dfrac{2}{3} \\;\\perp\\; m_h"></div>
          <div class="formula lg gold" id="s2-mh" data-math="m_h = \\dfrac{3}{2}"></div>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: 4 − (−1) = 5, BUKAN 3!</div>
          <div class="formula md" data-math="\\dfrac{k - 1}{4 - (-1)} = \\dfrac{3}{2}"></div>
          <div class="formula md sky" id="s3-eq" data-math="\\dfrac{k - 1}{5} = \\dfrac{3}{2}"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="k - 1 = \\dfrac{15}{2} = 7\\dfrac{1}{2}"></div>
          <div class="formula lg emerald" id="s4-k" data-math="k = 8\\dfrac{1}{2}"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="k = 8\\dfrac{1}{2}"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Gradien tegak lurus cukup balik pecahan &amp; tanda, lalu teliti minus ketemu minus!</div>
        </section>""",
        "cues": [
            (1, "hasilnya", "M.show('#s1-mg', cue(1, 'hasilnya'), starts[2]);"),
            (2, "balik", "drawPath('#hl-perp', cue(2, 'balik'), starts[6]); M.show('#s2-mh', cue(2, 'balik'), starts[3]);"),
            (3, "lima", "M.show('#s3-eq', cue(3, 'lima'), starts[4]);"),
            (4, "delapan", "M.show('#s4-k', cue(4, 'delapan'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(gradien|tegak|lurus|balik|jebakan|lima|delapan|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M90 202L364 360" stroke="#34d399" stroke-width="9" stroke-linecap="round"/>
      <path d="M126 360L334 52" stroke="#fbbf24" stroke-width="9" stroke-linecap="round"/>
      <path d="M180 280L199 292L211 273" stroke="#fb7185" stroke-width="5" fill="none"/>
      <circle cx="152" cy="238" r="9" fill="#34d399"/>
      <circle cx="290" cy="318" r="9" fill="#34d399"/>
      <circle cx="318" cy="76" r="9" fill="#fde68a"/>
      <text x="336" y="84" fill="#fde68a" font-size="28" font-family="Inter,sans-serif" font-weight="800">(4, k)</text>
      <rect x="366" y="294" width="144" height="66" rx="16" fill="#2d210b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="438" y="339" text-anchor="middle" fill="#fde68a" font-size="32" font-family="Inter,sans-serif" font-weight="800">k = ?</text>""",
        "seo_titles": [
            "Cari Koordinat k dari Dua Garis Tegak Lurus | Latihan TKA Matematika SMA",
            "Trik Balik Gradien Tegak Lurus Anti Jebakan Minus | UTBK-SNBT",
            "Hitung Konstanta Titik pada Garis Tegak Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan ordinat k dari dua titik pada garis yang tegak lurus terhadap garis lain sebagai penguatan konsep TKA Matematika SMA. Gunakan trik membalik pecahan dan tanda gradien serta ketelitian pengurangan bilangan negatif sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Hati-hati penyebut 4 − (−1) = 5, bukan 3! Coba cari nilai k dalam 12 detik.",
        "seo_tags": "cari koordinat garis tegak lurus, gradien dua titik, persamaan garis lurus, jebakan tanda minus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-05",
        "num": "05",
        "h1": "Koefisien Garis<br>Tegak Lurus",
        "thumb_sub": "Pakai Rumus Nomor 3!",
        "vo": [
            "Ada dua garis, dua eks tambah tiga ye sama dengan enam, dan satu tambah aa eks kurang enam ye sama dengan tujuh. Supaya saling tegak lurus, berapa nilai aa dalam dua belas detik?",
            "Langsung pakai solusi smart dari soal nomor tiga tadi, A satu A dua tambah B satu B dua sama dengan nol. Ambil koefisiennya, dua, tiga, satu tambah aa, dan minus enam.",
            "Hati-hati ya, koefisien ye garis kedua itu minus enam, jangan lupa minusnya. Jadi dua kali satu tambah aa kurang delapan belas sama dengan nol. Pindah ke kanan, dua kali satu tambah aa sama dengan delapan belas.",
            "Bagi dua kedua ruas, dapat satu tambah aa sama dengan sembilan. Jangan berhenti di sini, kurangi satu, ketemu aa sama dengan delapan.",
            "Jawabannya D. Trik kilatnya, rumus A satu A dua tambah B satu B dua sama dengan nol bikin soal tegak lurus kelar super cepat.",
        ],
        "visual": """
      <div class="info-card">
        <span class="info-tag">GARIS 1</span>
        <div class="info-math lg" data-math="2x + 3y = 6"></div>
      </div>
      <div class="info-card">
        <span class="info-tag gold">GARIS 2</span>
        <div class="info-math" data-math="(1 + a)x - 6y = 7"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill emerald">Saling Tegak Lurus (⊥)</span>
        <span class="cond-pill">Cari nilai a</span>
      </div>""",
        "headings": [
            "Berapa nilai <em>a</em>?",
            "<span class=\"smart-badge\">SOLUSI SMART</span> Pakai rumus cepat",
            "Hati-hati tanda minus!",
            "Selesaikan nilai <em>a</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="-10"></span></li>
          <li><b>B</b><span data-math="-5"></span></li>
          <li><b>C</b><span data-math="-3"></span></li>
          <li><b>D</b><span data-math="8"></span></li>
          <li><b>E</b><span data-math="12"></span></li>
        </ul>
        <section class="step">
          <div class="formula md gold" data-math="A_1 A_2 + B_1 B_2 = 0"></div>
          <div class="formula sm emerald" id="s1-coef" data-math="2(1 + a) + 3(-6) = 0"></div>
          <p>Ambil langsung koefisien <em>x</em> dan <em>y</em>.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: B₂ = −6, BUKAN +6!</div>
          <div class="formula md" data-math="2(1 + a) - 18 = 0"></div>
          <div class="formula md sky" id="s2-sim" data-math="2(1 + a) = 18"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="1 + a = 9"></div>
          <div class="formula xl emerald" id="s3-a" data-math="a = 8"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="a = 8"></div>
          <p id="answer-letter">Jawaban <b>D</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Rumus <span data-math="A_1A_2 + B_1B_2 = 0"></span> bikin soal tegak lurus kelar super cepat!</div>
        </section>""",
        "cues": [
            (1, "ambil", "M.show('#s1-coef', cue(1, 'ambil'), starts[2]);"),
            (2, "pindah", "M.show('#s2-sim', cue(2, 'pindah'), starts[3]);"),
            (3, "kurangi", "M.show('#s3-a', cue(3, 'kurangi'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(solusi|smart|tegak|lurus|minus|pindah|kurangi|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <rect x="64" y="64" width="412" height="84" rx="18" fill="#0f1f1a" stroke="#34d399" stroke-width="3"/>
      <text x="270" y="119" text-anchor="middle" fill="#ecfdf5" font-size="36" font-family="Inter,sans-serif" font-weight="800">2x + 3y = 6</text>
      <text x="270" y="196" text-anchor="middle" fill="#fb7185" font-size="44" font-family="Inter,sans-serif" font-weight="800">⊥</text>
      <rect x="64" y="218" width="412" height="84" rx="18" fill="#0f1f1a" stroke="#fbbf24" stroke-width="3"/>
      <text x="270" y="273" text-anchor="middle" fill="#fde68a" font-size="34" font-family="Inter,sans-serif" font-weight="800">(1 + a)x − 6y = 7</text>
      <text x="270" y="356" text-anchor="middle" fill="#34d399" font-size="34" font-family="Inter,sans-serif" font-weight="800">a = ?</text>""",
        "seo_titles": [
            "Cari Nilai a pada Dua Garis Tegak Lurus | Latihan TKA Matematika SMA",
            "Trik Cepat A1A2 + B1B2 = 0 Tegak Lurus | UTBK-SNBT",
            "Syarat Tegak Lurus Sistem Persamaan Linier | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan nilai parameter a agar dua persamaan linier membentuk garis yang saling tegak lurus sebagai penguatan konsep TKA Matematika SMA. Gunakan rumus koefisien A1A2 + B1B2 = 0 dengan ketelitian tanda negatif sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Pakai rumus kilat dari soal sebelumnya, 5 detik juga beres! Coba cari nilai a dalam 12 detik.",
        "seo_tags": "sistem persamaan linier tegak lurus, cari nilai a garis, A1A2 + B1B2 = 0, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-06",
        "num": "06",
        "h1": "Titik Terletak<br>pada Garis",
        "thumb_sub": "Jangan Ketuker Tanda!",
        "vo": [
            "Titik Pe tiga koma minus dua terletak pada garis aa eks kurang ye tambah tujuh sama dengan nol. Bisa hitung nilai aa dalam dua belas detik?",
            "Kalau sebuah titik terletak pada garis, artinya koordinatnya memenuhi persamaan. Langsung masukin eks sama dengan tiga dan ye sama dengan minus dua.",
            "Nah, hati-hati jebakan tanda di sini ya. Minus ketemu minus dua berubah jadi plus dua! Jadi tiga aa tambah dua tambah tujuh sama dengan nol, alias tiga aa tambah sembilan sama dengan nol.",
            "Pindah sembilan ke kanan jadi tiga aa sama dengan minus sembilan. Bagi tiga kedua ruas, ketemu aa sama dengan minus tiga.",
            "Jawabannya E. Trik kilatnya simpel, wajib kasih kurung tiap masukin angka negatif supaya tanda nggak ketuker.",
        ],
        "visual": """
      <svg viewBox="0 0 822 416" role="img" aria-label="Titik P(3, -2) terletak pada garis ax - y + 7 = 0">
        <path class="axis" d="M56 230H468m-13-7 13 7-13 7M180 390V28m-7 13 7-13 7 13"/>
        <text x="454" y="264" class="axis-label" font-size="26">x</text>
        <text x="196" y="48" class="axis-label" font-size="26">y</text>
        <path class="line-emerald" d="M161 26L351 386"/>
        <g id="hl-pt">
          <circle cx="294" cy="278" r="24" fill="none" stroke="#fbbf24" stroke-width="5" pathLength="100"/>
          <text x="326" y="330" class="gold" font-size="25">x=3, y=−2</text>
        </g>
        <circle cx="294" cy="278" r="9" fill="#fde68a" stroke="#0b1714" stroke-width="3"/>
        <text x="316" y="274" class="gold" font-size="27">P(3, −2)</text>
        <rect x="498" y="54" width="302" height="308" rx="20" fill="#0f1f1a" stroke="#245344" stroke-width="2.5"/>
        <text x="649" y="102" text-anchor="middle" class="emerald" font-size="24">DIKETAHUI</text>
        <line x1="528" y1="120" x2="770" y2="120" stroke="#245344" stroke-width="2"/>
        <text x="649" y="176" text-anchor="middle" fill="#fde68a" font-size="28">P(3, −2)</text>
        <text x="649" y="232" text-anchor="middle" fill="#ecfdf5" font-size="27">ax − y + 7 = 0</text>
        <rect x="556" y="268" width="186" height="58" rx="14" fill="#2d210b" stroke="#fbbf24" stroke-width="2"/>
        <text x="649" y="307" text-anchor="middle" class="gold" font-size="30">a = ?</text>
      </svg>""",
        "headings": [
            "Berapa nilai <em>a</em>?",
            "Substitusi titik P(3, −2)",
            "Hati-hati minus ketemu minus",
            "Selesaikan nilai <em>a</em>",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="\\dfrac{5}{3}"></span></li>
          <li><b>B</b><span data-math="-\\dfrac{5}{35}"></span></li>
          <li><b>C</b><span data-math="\\dfrac{7}{2}"></span></li>
          <li><b>D</b><span data-math="3"></span></li>
          <li><b>E</b><span data-math="-3"></span></li>
        </ul>
        <section class="step">
          <div class="formula md" data-math="ax - y + 7 = 0"></div>
          <div class="formula md emerald" id="s1-sub" data-math="a(3) - (-2) + 7 = 0"></div>
          <p>Kasih kurung saat masukin angka negatif.</p>
        </section>
        <section class="step">
          <div class="tip-pill">JEBAKAN: −(−2) = +2!</div>
          <div class="formula md" data-math="3a + 2 + 7 = 0"></div>
          <div class="formula md gold" id="s2-sum" data-math="3a + 9 = 0"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="3a = -9"></div>
          <div class="formula xl emerald" id="s3-a" data-math="a = -3"></div>
        </section>
        <section class="step answer">
          <div class="formula" data-math="a = -3"></div>
          <p id="answer-letter">Jawaban <b>E</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Selalu kasih tanda kurung tiap substitusi bilangan negatif biar tanda nggak ketuker!</div>
        </section>""",
        "cues": [
            (1, "masukin", "drawPath('#hl-pt', cue(1, 'masukin'), starts[5]); M.show('#s1-sub', cue(1, 'masukin'), starts[2]);"),
            (2, "sembilan", "M.show('#s2-sum', cue(2, 'sembilan'), starts[3]);"),
            (3, "bagi", "M.show('#s3-a', cue(3, 'bagi'), starts[4]);"),
            (4, "jawabannya", "M.show('#answer-letter', cue(4, 'jawabannya'), starts[5]);"),
        ],
        "emphasis": r"^(titik|masukin|jebakan|tanda|sembilan|bagi|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M56 218H482m-14-7 14 7-14 7M178 364V38m-7 14 7-14 7 14" stroke="#7ea395" stroke-width="4" fill="none" stroke-linecap="round"/>
      <path d="M160 40L366 364" stroke="#34d399" stroke-width="9" stroke-linecap="round"/>
      <circle cx="302" cy="264" r="14" fill="#fde68a" stroke="#0b1714" stroke-width="3.5"/>
      <text x="328" y="256" fill="#fde68a" font-size="30" font-family="Inter,sans-serif" font-weight="800">P(3, −2)</text>
      <rect x="280" y="64" width="222" height="66" rx="16" fill="#0f1f1a" stroke="#34d399" stroke-width="2.5"/>
      <text x="391" y="108" text-anchor="middle" fill="#ecfdf5" font-size="26" font-family="Inter,sans-serif" font-weight="800">ax − y + 7 = 0</text>
      <text x="391" y="346" text-anchor="middle" fill="#fda4af" font-size="32" font-family="Inter,sans-serif" font-weight="800">a = ?</text>""",
        "seo_titles": [
            "Cari Nilai a dari Titik pada Garis | Latihan TKA Matematika SMA",
            "Substitusi Titik Negatif ke Persamaan Garis | UTBK-SNBT",
            "Trik Anti Salah Tanda Titik di Garis Lurus | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan menentukan nilai parameter a ketika sebuah titik koordinat terletak pada garis lurus sebagai penguatan konsep TKA Matematika SMA. Gunakan teknik substitusi dengan tanda kurung pada bilangan negatif sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Soal cepat tapi banyak yang kepleset tanda minus! Coba cari nilai a dalam 12 detik.",
        "seo_tags": "titik terletak pada garis, substitusi koordinat garis, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
    {
        "slug": "latihan-04-soal-07",
        "num": "07",
        "h1": "Dua Garis<br>Berimpit",
        "thumb_sub": "Tanpa Cari Nilai a!",
        "vo": [
            "Sistem persamaan ini punya solusi selain nol koma nol. Bisa cari nilai aa kuadrat tambah enam aa tambah tujuh belas dalam dua belas detik?",
            "Dua garis lewat nol koma nol punya solusi lain cuma kalau keduanya berimpit. Artinya rasio koefisiennya sama, aa tambah tiga per satu sama dengan satu per aa tambah tiga.",
            "Kali silang, dapat aa tambah tiga kuadrat sama dengan satu. Bongkar pelan-pelan, jadi aa kuadrat tambah enam aa tambah sembilan sama dengan satu.",
            "Nah, ini trik anti ribetnya. Jangan capek-capek nyari nilai aa dulu ya! Lihat yang ditanya, ujungnya tujuh belas. Dari sembilan ke tujuh belas, cukup tambah delapan di kedua ruas.",
            "Jadi aa kuadrat tambah enam aa tambah tujuh belas sama dengan satu tambah delapan, yaitu sembilan. Jauh lebih cepat tanpa cari nilai aa.",
            "Jawabannya B. Trik kilatnya, kalau yang ditanya berupa paket aljabar utuh, langsung manipulasi ke bentuk itu aja.",
        ],
        "visual": """
      <div class="info-card col">
        <span class="info-tag">SISTEM PERSAMAAN</span>
        <div class="info-math lg" data-math="\\begin{cases}(a+3)x + y = 0 \\\\ x + (a+3)y = 0\\end{cases}"></div>
      </div>
      <div class="cond-row">
        <span class="cond-pill coral">Solusi ≠ (0, 0) saja</span>
        <span class="cond-pill">Cari: a² + 6a + 17</span>
      </div>""",
        "headings": [
            "Nilai <em>a² + 6a + 17</em>?",
            "Syarat berimpit lewat (0, 0)",
            "Kali silang &amp; kuadratkan",
            "<span class=\"smart-badge\">ANTI RIBET</span> Tambah 8 kedua ruas",
            "Langsung ketemu hasilnya!",
            "Hasil akhir ketemu",
        ],
        "details": """
        <ul class="options" aria-label="Pilihan jawaban">
          <li><b>A</b><span data-math="16"></span></li>
          <li><b>B</b><span data-math="9"></span></li>
          <li><b>C</b><span data-math="4"></span></li>
          <li><b>D</b><span data-math="1"></span></li>
          <li><b>E</b><span data-math="0"></span></li>
        </ul>
        <section class="step">
          <div class="formula sm gold" data-math="\\text{solusi} \\neq (0,0) \\;\\Longrightarrow\\; \\text{berimpit}"></div>
          <div class="formula md emerald" id="s1-rat" data-math="\\dfrac{a + 3}{1} = \\dfrac{1}{a + 3}"></div>
        </section>
        <section class="step">
          <div class="formula md" data-math="(a + 3)^2 = 1"></div>
          <div class="formula md sky" id="s2-exp" data-math="a^2 + 6a + 9 = 1"></div>
        </section>
        <section class="step">
          <div class="tip-pill gold">JANGAN CARI NILAI a! LANGSUNG +8</div>
          <div class="formula sm" data-math="a^2 + 6a + 9 = 1"></div>
          <div class="formula sm emerald" id="s3-add" data-math="a^2 + 6a + 9 + 8 = 1 + 8"></div>
        </section>
        <section class="step">
          <div class="formula md emerald" data-math="a^2 + 6a + 17 = 9"></div>
          <p id="s4-note">Jauh lebih cepat tanpa cari nilai <em>a</em>!</p>
        </section>
        <section class="step answer">
          <div class="formula" data-math="9"></div>
          <p id="answer-letter">Jawaban <b>B</b></p>
          <div class="trick-box"><b>TRIK KILAT:</b> Kalau yang ditanya paket aljabar utuh, langsung manipulasi ke bentuk itu aja!</div>
        </section>""",
        "cues": [
            (1, "rasio", "M.show('#s1-rat', cue(1, 'rasio'), starts[2]);"),
            (2, "bongkar", "M.show('#s2-exp', cue(2, 'bongkar'), starts[3]);"),
            (3, "tambah", "M.show('#s3-add', cue(3, 'tambah'), starts[4]);"),
            (4, "cepat", "M.show('#s4-note', cue(4, 'cepat'), starts[5]);"),
            (5, "jawabannya", "M.show('#answer-letter', cue(5, 'jawabannya'), starts[6]);"),
        ],
        "emphasis": r"^(berimpit|rasio|silang|bongkar|anti|ribetnya|tambah|sembilan|jawabannya|kilatnya)[.,!?]?$",
        "thumb_svg": """
      <path d="M56 318H482m-14-7 14 7-14 7M146 364V38m-7 14 7-14 7 14" stroke="#7ea395" stroke-width="4" fill="none" stroke-linecap="round"/>
      <path d="M90 364L394 74" stroke="#34d399" stroke-width="14" stroke-linecap="round" opacity="0.55"/>
      <path d="M90 364L394 74" stroke="#fde68a" stroke-width="6" stroke-dasharray="14 10" stroke-linecap="round"/>
      <circle cx="146" cy="318" r="10" fill="#fb7185"/>
      <text x="164" y="352" fill="#fda4af" font-size="26" font-family="Inter,sans-serif" font-weight="800">(0, 0)</text>
      <rect x="242" y="218" width="260" height="72" rx="16" fill="#2d210b" stroke="#fbbf24" stroke-width="2.5"/>
      <text x="372" y="264" text-anchor="middle" fill="#fde68a" font-size="28" font-family="Inter,sans-serif" font-weight="800">a² + 6a + 17 = ?</text>""",
        "seo_titles": [
            "Syarat Dua Garis Berimpit Tanpa Cari a | Latihan TKA Matematika SMA",
            "Trik Cepat Sistem Homogen Garis Berimpit | UTBK-SNBT",
            "Manipulasi Aljabar Garis Berimpit | Bekal Ujian Sekolah SMA",
        ],
        "seo_open": "Latihan memanfaatkan syarat dua garis berimpit yang melalui titik asal untuk mencari nilai bentuk aljabar tanpa menghitung nilai a satu per satu sebagai penguatan konsep TKA Matematika SMA. Gunakan rasio koefisien dan manipulasi langsung sebagai bekal Pengetahuan Kuantitatif dan Penalaran Matematika UTBK-SNBT maupun persiapan ujian sekolah SMA.",
        "seo_caption": "Jangan capek nyari nilai a dulu! Langsung tambah 8 ke kedua ruas. Coba selesaikan dalam 12 detik!",
        "seo_tags": "dua garis berimpit, solusi non trivial sistem linier, manipulasi aljabar, persamaan garis lurus, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
    },
]


def main() -> None:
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

Sumber soal: Bab 4 Persamaan Garis, Latihan Soal 4 (Soal Latihan - 1) No. {int(item["num"])}, halaman 80–81, dari PDF yang disediakan.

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
