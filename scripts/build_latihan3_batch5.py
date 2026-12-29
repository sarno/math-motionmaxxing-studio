#!/usr/bin/env python3
"""Build Latihan Soal 3 Logaritma — Batch 5 (No. 33–40), Dark + Rose theme."""
from __future__ import annotations

import json
import math
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHAPTER = ROOT / "chapters" / "bab-03-logaritma"
OUT_DIR = ROOT / "out" / "bab-03-logaritma"
PYTHON = ROOT / ".venv" / "bin" / "python"

STYLE_CSS = """\
:root {
  --ink: #fbf6f9;
  --muted: #dfb9cc;
  --mint: #ff8fc7;
  --deep: #24131d;
  font-family: Inter, sans-serif;
  color: var(--ink);
}
* { box-sizing: border-box; }
body { margin: 0; background: #1f1119; }
.stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background:
    radial-gradient(ellipse at 86% 23%, #592842, transparent 42%),
    repeating-linear-gradient(90deg, transparent 0 89px, #ffd1e608 89px 90px),
    repeating-linear-gradient(0deg, transparent 0 89px, #ffd1e608 89px 90px),
    #1f1119;
}
.masthead, footer {
  position: absolute;
  left: 70px;
  right: 70px;
  display: flex;
  justify-content: space-between;
  font-size: 25px;
  font-weight: 750;
  letter-spacing: .15em;
  color: var(--muted);
}
.masthead { top: 132px; padding-bottom: 25px; border-bottom: 2px solid #824968; }
.masthead span:last-child { color: var(--mint); }
.title { position: absolute; z-index: 6; left: 70px; top: 258px; }
h1 { margin: 0; font-size: 112px; line-height: .95; letter-spacing: -.084em; font-weight: 860; }
h1 span { color: var(--mint); }
.portrait { position: absolute; z-index: 5; top: 229px; right: 56px; width: 414px; height: 585px; }
.portrait img { position: absolute; top: 30px; right: 22px; width: 369px; }
.halo {
  position: absolute;
  top: 15px;
  left: 8px;
  width: 394px;
  aspect-ratio: 1;
  border-radius: 50%;
  border: 2px solid #ff8fc779;
  box-shadow: 0 0 0 16px #ff8fc719, inset 0 0 0 13px #ff8fc711;
}
.voice {
  position: absolute;
  z-index: 7;
  top: 518px;
  right: 102px;
  display: flex;
  align-items: center;
  gap: 6px;
  height: 47px;
  padding: 8px 16px;
  border: 1px solid #b55d89;
  border-radius: 99px;
  background: #3b1b2d;
}
.voice i { width: 5px; height: 25px; border-radius: 12px; background: var(--mint); transform-origin: center; }
.card {
  position: absolute;
  z-index: 10;
  left: 70px;
  right: 70px;
  top: 598px;
  height: 826px;
  padding: 42px 43px;
  background: #331b29;
  border: 2px solid #824968;
  border-radius: 22px;
}
.label { margin: 0 0 22px; color: var(--mint); font-size: 24px; font-weight: 810; letter-spacing: .14em; }
h2 { font-size: 50px; letter-spacing: -.042em; margin: 0; line-height: 1.12; }
.prompt {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  min-height: 144px;
  margin-top: 24px;
  padding: 20px 18px;
  font-size: 40px;
  background: var(--deep);
  border: 1px solid #6b3b56;
  border-radius: 22px;
}
.prompt .graph-wrap { width: 100%; display: flex; justify-content: center; }
.prompt .graph-svg { width: 540px; height: 230px; overflow: visible; }
.options { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 24px; }
.options div, .answer {
  display: flex;
  align-items: center;
  gap: 16px;
  min-height: 88px;
  padding: 12px 18px;
  border: 1px solid #6b3b56;
  border-radius: 18px;
  background: #422335;
  font-size: 32px;
  font-weight: 650;
}
.options b, .answer b {
  display: grid;
  place-items: center;
  flex-shrink: 0;
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: #341828;
  color: var(--mint);
  font-size: 25px;
}
.rows { display: grid; gap: 17px; margin-top: 34px; }
.rows > div {
  position: relative;
  display: grid;
  place-items: center;
  min-height: 126px;
  padding: 14px 18px;
  background: var(--deep);
  border: 1px solid #6b3b56;
  border-radius: 20px;
  font-size: 44px;
}
.rows .result, .rows .answer { background: #52233c; border-color: #d1639b; color: var(--mint); }
.rows .answer { display: flex; justify-content: center; font-size: 50px; }
.result > svg { position: absolute; width: 620px; height: 118px; pointer-events: none; overflow: visible; }
.result > svg > path { fill: none; stroke: #ffd180; stroke-width: 4; stroke-linecap: round; }
.note { margin: 28px 0 0; font-size: 29px; color: #ffd180; line-height: 1.3; }
.timer, .caption { position: absolute; left: 70px; right: 70px; top: 1458px; }
.timer > div:first-child { display: flex; align-items: center; justify-content: space-between; font-size: 25px; font-weight: 750; letter-spacing: .13em; }
.timer strong { position: relative; width: 100px; height: 72px; font-size: 61px; color: var(--mint); font-variant-numeric: tabular-nums; }
.timer p { margin: 20px 0 0; color: var(--muted); font-size: 29px; }
.track { height: 10px; margin-top: 12px; border-radius: 9px; background: #5e3049; overflow: hidden; }
.track i { display: block; height: 100%; background: var(--mint); transform-origin: left; }
.caption { display: grid; place-items: start center; }
.caption p {
  grid-area: 1 / 1;
  max-width: 100%;
  margin: 0;
  text-align: center;
  padding: 17px 30px;
  border-radius: 24px;
  border: 1px solid #824968;
  background: #140b10;
  color: var(--ink);
  font-size: 39px;
  font-weight: 690;
  line-height: 1.27;
}
footer { top: 1696px; padding-top: 20px; font-size: 21px; border-top: 1px solid #824968; }
.qsub { font-size: 30px; color: var(--muted); text-align: center; margin: 0; }
"""

SINGLE_COL_CSS = """
.quiz { top: 570px; height: 952px; }
.quiz .options { grid-template-columns: 1fr; gap: 10px; margin-top: 20px; }
.quiz .options div { min-height: 86px; font-size: 33px; }
.timer, .caption { top: 1548px; }
footer { top: 1762px; }
"""

THUMB_CSS = """\
.thumbnail .title { top: 275px; }
.thumbnail .title h1 { font-size: 122px; }
.thumbnail .portrait { right: 56px; top: 255px; }
.thumbnail .card { top: 690px; height: auto; padding: 54px 44px; }
.thumbnail h2 { font-size: 54px; }
.thumbnail .prompt { font-size: 34px; gap: 10px; }
.thumbnail .options div { font-size: 30px; gap: 12px; padding: 10px 14px; min-height: 82px; }
.thumbnail .wide { width: 1280px; height: 720px; }
.wide .masthead { top: 48px; left: 58px; right: 58px; font-size: 20px; }
.thumbnail .wide .title { top: 148px; left: 58px; }
.thumbnail .wide h1 { font-size: 98px; }
.thumbnail .wide .portrait { width: 430px; top: 107px; right: 40px; }
.thumbnail .wide .portrait img { width: 405px; right: 5px; }
.thumbnail .wide .card { top: 382px; left: 58px; right: auto; width: 730px; padding: 30px 34px; }
.thumbnail .wide h2 { font-size: 46px; }
.thumbnail .wide .prompt { font-size: 29px; min-height: 88px; margin-top: 18px; gap: 10px; }
.thumbnail .wide .graph-svg { width: 430px; height: 158px; }
"""

THUMB_SINGLE_COL_CSS = """\
.thumbnail .tall .options { grid-template-columns: 1fr; gap: 9px; }
.thumbnail .tall .options div { min-height: 82px; }
"""

THUMB_JS = """\
'use strict';
for (const element of document.querySelectorAll('[data-tex]')) {
  katex.render(element.dataset.tex, element, { throwOnError: true });
}
"""

LESSON_JS = """\
'use strict';

const { duration, lines, words, quizStart, quizEnd } = window.quizTiming;
const frame = seconds => Math.ceil(seconds * 30 - 1e-6);
const M = Motion.film({ width: 1080, height: 1920, fps: 30, duration });

for (const element of document.querySelectorAll('[data-tex]')) {
  katex.render(element.dataset.tex, element, {
    throwOnError: true,
    trust: context => context.command === '\\\\htmlClass',
  });
}

const phases = ['.quiz', '#log', '#basis', '#substitute', '#answer', '#issue', '#tip'];
const wordsByLine = lines.map(({ start }, i) =>
  words.filter(word => word.start >= start && word.start < (lines[i + 1]?.start ?? duration))
);
function cueFrame(line, cue) {
  const match = wordsByLine[line].find(({ word }) => word.toLowerCase().replace(/[^a-z0-9]/g, '') === cue);
  if (!match) throw new Error('Cue tidak ditemukan di baris ' + line + ': ' + cue);
  return frame(match.start);
}

for (const [i, phase] of phases.entries()) {
  const start = frame(lines[i].start);
  const end = frame(lines[i + 1]?.start ?? duration);
  M.show(phase, start, end);

  if (i > 0) {
    M.kf(phase, 'y', [[start, 12], [start + 9, 0, 'softLand']]);
  }

  for (const element of document.querySelectorAll(phase + ' [data-cue]')) {
    const onset = cueFrame(i, element.dataset.cue);
    M.show(element, onset);
    M.kf(element, 'y', [[onset, 18], [onset + 9, 0, 'softLand']]);

    const stroke = element.querySelector(':scope > svg > path');
    if (stroke) {
      const length = stroke.getTotalLength() + 1;
      stroke.style.strokeDasharray = String(length);
      M.kf(stroke, 'strokeDashoffset', [[onset, length], [onset + 19, 0, 'softLand']]);
    }
  }
}

M.show('.timer', frame(quizStart), frame(quizEnd));
M.kf('.track i', 'scaleX', [[frame(quizStart), 1], [frame(quizEnd), 0]]);
const countdown = document.querySelector('#seconds');
countdown.textContent = '';
for (let second = 0; second < 20; second++) {
  const numeral = document.createElement('span');
  numeral.style.display = 'inline-block';
  numeral.style.position = 'absolute';
  numeral.style.right = '0';
  numeral.textContent = String(20 - second).padStart(2, '0');
  countdown.append(numeral);
  M.show(numeral, frame(quizStart + second), frame(quizStart + second + 1));
}

const caption = document.querySelector('.caption');
for (const [index, lineWords] of wordsByLine.entries()) {
  let chunk = [];
  for (const word of lineWords) {
    chunk.push(word);
    const text = chunk.map(item => item.word).join(' ');
    const isLast = word === lineWords.at(-1);
    if (text.length < 29 && !/[.!?,]$/.test(word.word) && !isLast) continue;

    const paragraph = document.createElement('p');
    for (const [j, item] of chunk.entries()) {
      if (j > 0) paragraph.append(' ');
      const span = document.createElement('span');
      span.textContent = item.word
        .replace(/^eks\\b/i, 'x')
        .replace(/^ye\\b/i, 'y')
        .replace(/^te\\b/i, 't')
        .replace(/^en\\b/i, 'N');
      paragraph.append(span);
      const on = frame(item.start);
      const off = Math.max(on + 1, frame(item.end));
      M.kf(span, 'color', [
        [Math.max(0, on - 1), '#fbf6f9'],
        [on, '#ffd180'],
        [off - 1, '#ffd180'],
        [off, '#fbf6f9'],
      ]);
    }
    caption.append(paragraph);
    const nextWord = lineWords[lineWords.indexOf(word) + 1];
    const beatEnd = index === 0 ? quizStart : (lines[index + 1]?.start ?? duration);
    const until = nextWord?.start ?? Math.min(word.end + .22, beatEnd);
    M.show(paragraph, frame(chunk[0].start), frame(until));
    chunk = [];
  }
}

const bars = document.querySelectorAll('.voice i');
for (const [index, lineWords] of wordsByLine.entries()) {
  const start = frame(lineWords[0].start);
  const end = frame(lineWords.at(-1).end);
  M.show('.voice', start, end);
  M.kf('.portrait img', 'y', [[start, 0], [start + 12, -7, 'softLand'], [start + 30, 0, 'softInOut']]);
  bars.forEach((bar, i) => {
    const points = [[start, .35]];
    for (let f = start + 4; f < end; f += 4) {
      points.push([f, .32 + .62 * Math.abs(Math.sin(f * .66 + i * 1.4 + index))]);
    }
    points.push([end, .32]);
    M.kf(bar, 'scaleY', points);
  });
}
"""

OVAL_SVG = (
    '<svg viewBox="0 0 420 116" preserveAspectRatio="none" aria-hidden="true">'
    '<path d="M 343 17 C 244 -2 41 0 17 43 C -20 103 198 122 359 95 '
    'C 439 82 437 31 361 17 C 339 12 316 11 298 12"/></svg>'
)

GRAPH_39_SVG = """\
<div class="graph-wrap">
<svg class="graph-svg" viewBox="0 0 540 230" aria-label="Grafik C1 dan C2">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#dfb9cc"/>
    </marker>
  </defs>
  <line x1="154" y1="16" x2="154" y2="218" stroke="#ff8fc755" stroke-width="2" stroke-dasharray="6 6"/>
  <line x1="25" y1="142" x2="515" y2="142" stroke="#dfb9cc" stroke-width="2.5" marker-end="url(#arr)"/>
  <line x1="270" y1="220" x2="270" y2="18" stroke="#dfb9cc" stroke-width="2.5" marker-end="url(#arr)"/>
  <text x="520" y="148" fill="#dfb9cc" font-size="21" font-style="italic" font-family="Inter, sans-serif">x</text>
  <text x="278" y="22" fill="#dfb9cc" font-size="21" font-style="italic" font-family="Inter, sans-serif">y</text>
  <text x="252" y="166" fill="#dfb9cc" font-size="18" font-family="Inter, sans-serif">0</text>
  <!-- C1: y = log2(x), shifted origin at x=270, scale 58px/unit x, 38px/unit y -->
  <path d="M 278 216 C 284 190 296 164 328 142 C 362 119 412 96 496 76" fill="none" stroke="#fbf6f9" stroke-width="3.6" stroke-linecap="round"/>
  <circle cx="328" cy="142" r="5.5" fill="#fbf6f9"/>
  <text x="332" y="168" fill="#fbf6f9" font-size="19" font-weight="600" font-family="Inter, sans-serif">(1, 0)</text>
  <text x="468" y="64" fill="#fbf6f9" font-size="20" font-weight="700" font-family="Inter, sans-serif">C₁</text>
  <!-- C2: y = log2(x+2), shifted 2 units left (116px) -->
  <path d="M 162 216 C 168 190 180 164 212 142 C 246 119 296 96 380 76" fill="none" stroke="#ff8fc7" stroke-width="4.2" stroke-linecap="round"/>
  <circle cx="212" cy="142" r="6" fill="#ffd180"/>
  <text x="200" y="126" text-anchor="end" fill="#ffd180" font-size="19" font-weight="700" font-family="Inter, sans-serif">(−1, 0)</text>
  <text x="348" y="64" fill="#ff8fc7" font-size="20" font-weight="700" font-family="Inter, sans-serif">C₂</text>
</svg>
</div>"""

LESSONS = [
    {
        "num": 33,
        "page": 66,
        "title_topic": "Pertidaksamaan Logaritma Basis Setengah",
        "skill": "membalik tanda pertidaksamaan saat basis antara nol dan satu, serta memfaktorkan bentuk kuadrat",
        "single_col": True,
        "prompt_title": "Himpunan penyelesaiannya?",
        "prompt_html": r'<span data-tex="\log_{1/2}(2x^2+3x+1)&lt;0"></span>',
        "options": [
            ("A", r"\{x \mid -\frac32 &lt; x &lt; 0\}"),
            ("B", r"\{x \mid -1 &lt; x &lt; -\frac12\}"),
            ("C", r"\{x \mid -1 &lt; x &lt; 0\}"),
            ("D", r"\{x \mid x &lt; -\frac32\;\text{atau}\;x &gt; 0\}"),
            ("E", r"\{x \mid x &lt; -1\;\text{atau}\;x &gt; -\frac12\}"),
        ],
        "steps": [
            ("LANGKAH 1", "Cek basisnya", r"0 &lt; \frac12 &lt; 1", "berbalik", r"2x^2+3x+1 &gt; \left(\frac12\right)^0", False, "Basis kurang dari 1, tanda pertidaksamaan berbalik."),
            ("LANGKAH 2", "Ubah ruas kanan", r"\left(\frac12\right)^0 = 1", "satu", r"2x^2+3x+1 &gt; 1", False, "Numerus otomatis positif karena lebih dari 1."),
            ("LANGKAH 3", "Pindahkan ke kiri", r"2x^2+3x+1-1 &gt; 0", "sisa", r"2x^2+3x &gt; 0", True, ""),
            ("LANGKAH 4", "Faktorkan", r"x(2x+3) &gt; 0", "pembuat", r"x = 0\;\text{atau}\;x = -\frac32", False, ""),
            ("LANGKAH 5", "Tentukan interval", r"\text{Uji tanda } (+ \mid - \mid +)", "lebih", r"x &lt; -\frac32\;\text{atau}\;x &gt; 0", False, "Pilih daerah positif karena tandanya lebih dari nol."),
        ],
        "answer_letter": "D",
        "answer_tex": r"x &lt; -\frac32\;\text{atau}\;x &gt; 0",
        "answer_note": "Basis pecahan di bawah satu bikin tanda pertidaksamaan langsung dibalik.",
        "vo": [
            "Pertidaksamaan logaritma basis setengah ini sering bikin kejebak tanda! Coba dalam dua puluh detik!",
            "Lihat basisnya setengah, berada di antara nol dan satu. Jadi tanda pertidaksamaannya wajib berbalik menjadi lebih dari setengah pangkat nol.",
            "Setengah pangkat nol itu satu. Karena numerusnya lebih dari satu, syarat positif otomatis terpenuhi, aman.",
            "Pindahkan satu ke kiri, angka satunya saling habis. Yang sisa tinggal dua eks kuadrat tambah tiga eks lebih dari nol.",
            "Faktorkan jadi eks dikali dua eks tambah tiga. Pembuat nolnya adalah eks sama dengan nol atau minus tiga per dua.",
            "Karena tandanya lebih dari nol, ambil daerah luar. Jadi eks kurang dari minus tiga per dua atau eks lebih dari nol.",
            "Jawabannya D! Trik kilat, ketemu basis pecahan di bawah satu, langsung balik tandanya sebelum hitung.",
        ],
    },
    {
        "num": 34,
        "page": 66,
        "title_topic": "Pertidaksamaan Logaritma dan Syarat Numerus",
        "skill": "menguji syarat numerus, mempertahankan arah tanda pada basis 10, dan memfaktorkan tanpa mencoret faktor",
        "single_col": False,
        "prompt_title": "Batas-batas nilai x?",
        "prompt_html": r'<span data-tex="\log(x-1)^2 &lt; \log(x-1)"></span>',
        "options": [
            ("A", r"x &lt; 2"),
            ("B", r"x &gt; 1"),
            ("C", r"0 &lt; x &lt; 2"),
            ("D", r"1 &lt; x &lt; 2"),
            ("E", r"x &lt; 1\;\text{atau}\;x &gt; 2"),
        ],
        "steps": [
            ("LANGKAH 1", "Cek syarat numerus", r"x-1 &gt; 0", "lebih", r"x &gt; 1", False, "Kalau x = 1, logaritma nol tidak terdefinisi."),
            ("LANGKAH 2", "Bandingkan argumen", r"\text{Basis } 10 &gt; 1", "tetap", r"(x-1)^2 &lt; x-1", False, "Basis lebih dari 1, arah tanda tetap."),
            ("LANGKAH 3", "Pindahkan ke kiri", r"(x-1)^2 - (x-1) &lt; 0", "keluarkan", r"(x-1)\big((x-1)-1\big) &lt; 0", True, ""),
            ("LANGKAH 4", "Sederhanakan faktor", r"(x-1)(x-2) &lt; 0", "antara", r"1 &lt; x &lt; 2", False, "Jangan langsung coret x - 1 tanpa cek tandanya."),
            ("LANGKAH 5", "Iris dengan syarat", r"x &gt; 1 \;\cap\; 1 &lt; x &lt; 2", "cocok", r"1 &lt; x &lt; 2", False, ""),
        ],
        "answer_letter": "D",
        "answer_tex": r"1 &lt; x &lt; 2",
        "answer_note": "Basis 10 naik, tapi syarat x lebih dari 1 tetap wajib dicek.",
        "vo": [
            "Logaritma kiri dan kanan mirip banget! Cari batas nilai eks dalam dua puluh detik!",
            "Pertama cek syarat numerusnya. Karena ada log eks kurang satu, wajib eks lebih dari satu.",
            "Basis logaritma di sini sepuluh, lebih dari satu. Jadi arah tandanya tetap, kita dapat eks kurang satu kuadrat kurang dari eks kurang satu.",
            "Pindahkan semuanya ke kiri biar nggak salah tanda. Keluarkan faktor eks kurang satu supaya hitungnya ringan.",
            "Di dalam kurung tersisa eks kurang dua. Jadi hasilnya ada di antara satu dan dua.",
            "Kalau diiris dengan syarat eks lebih dari satu, intervalnya tetap cocok, yaitu satu kurang dari eks kurang dari dua.",
            "Jawabannya D! Trik kilat, pindahkan ke satu ruas dan faktorkan daripada buru-buru mencoret.",
        ],
    },
    {
        "num": 35,
        "page": 66,
        "title_topic": "Domain Logaritma dengan Nilai Mutlak",
        "skill": "mengubah syarat numerus nilai mutlak menjadi pertidaksamaan ganda dan menganalisis fungsi definit positif",
        "single_col": False,
        "prompt_title": "Syarat agar log(1 − |t|) ada?",
        "prompt_html": r'<span data-tex="t = \frac{x^2-3}{3x+7}"></span>',
        "options": [
            ("A", r"2 &lt; x &lt; 6"),
            ("B", r"-2 &lt; x &lt; 5"),
            ("C", r"-2 \le x \le 6"),
            ("D", r"x \le -2\;\text{atau}\;x &gt; 6"),
            ("E", r"x &lt; -1\;\text{atau}\;x &gt; 3"),
        ],
        "steps": [
            ("LANGKAH 1", "Ubah syarat log", r"1 - |t| &gt; 0", "mutlak", r"-1 &lt; t &lt; 1", False, "Penyebut juga tidak boleh nol."),
            ("LANGKAH 2", "Uji batas t > −1", r"\frac{x^2+3x+4}{3x+7} &gt; 0", "positif", r"3x+7 &gt; 0 \implies x &gt; -\frac73", False, "Pembilang definit positif (D = −7 < 0)."),
            ("LANGKAH 3", "Uji batas t < 1", r"\frac{x^2-3x-10}{3x+7} &lt; 0", "cukup", r"x^2-3x-10 &lt; 0", True, "Penyebut sudah pasti positif dari langkah 2."),
            ("LANGKAH 4", "Faktorkan pembilang", r"(x-5)(x+2) &lt; 0", "intervalnya", r"-2 &lt; x &lt; 5", False, ""),
            ("LANGKAH 5", "Iris kedua batas", r"x &gt; -\frac73 \;\cap\; -2 &lt; x &lt; 5", "hasil", r"-2 &lt; x &lt; 5", False, ""),
        ],
        "answer_letter": "B",
        "answer_tex": r"-2 &lt; x &lt; 5",
        "answer_note": "Cek diskriminan dulu supaya tidak buang waktu memfaktorkan pembilang.",
        "vo": [
            "Logaritma pakai nilai mutlak di dalam pecahan? Tenang, coba kerjain dalam dua puluh detik!",
            "Agar log satu kurang mutlak te terdefinisi, numerusnya harus positif. Artinya mutlak te kurang dari satu, atau minus satu kurang dari te kurang dari satu.",
            "Cek dulu te lebih dari minus satu, kita dapat eks kuadrat tambah tiga eks tambah empat per tiga eks tambah tujuh lebih dari nol. Pembilangnya definit positif, jadi wajib tiga eks tambah tujuh lebih dari nol.",
            "Sekarang cek te kurang dari satu, hasilnya eks kuadrat kurang tiga eks kurang sepuluh per tiga eks tambah tujuh kurang dari nol. Karena penyebutnya sudah positif, cukup pembilangnya yang negatif.",
            "Faktorkan jadi eks kurang lima kali eks tambah dua kurang dari nol. Intervalnya minus dua kurang dari eks kurang dari lima.",
            "Iris dengan syarat eks lebih dari minus tujuh per tiga. Hasil akhirnya tetap minus dua kurang dari eks kurang dari lima.",
            "Jawabannya B! Trik kilat, cek diskriminan kuadrat dulu biar langsung ketahuan mana yang selalu positif.",
        ],
    },
    {
        "num": 36,
        "page": 67,
        "title_topic": "Pertidaksamaan Pecahan Logaritma",
        "skill": "melakukan substitusi logaritma, menyamakan penyebut pecahan, dan mengidentifikasi kuadrat definit positif",
        "single_col": True,
        "prompt_title": "Nilai x yang memenuhi?",
        "prompt_html": r'<span data-tex="\frac{1}{\log_2 x} - \frac{1}{\log_2 x - 1} &lt; 1"></span>',
        "options": [
            ("A", r"x &lt; 1\;\text{atau}\;x &gt; 2"),
            ("B", r"1 &lt; x &lt; 2"),
            ("C", r"0 &lt; x &lt; 2"),
            ("D", r"x &lt; 2\;\text{atau}\;x &gt; 3"),
            ("E", r"0 &lt; x &lt; 1\;\text{atau}\;x &gt; 2"),
        ],
        "steps": [
            ("LANGKAH 1", "Substitusi bentuk log", r"t = \log_2 x,\quad x &gt; 0", "syarat", r"t \ne 0\;\text{dan}\;t \ne 1", False, "Penyebut pecahan tidak boleh nol."),
            ("LANGKAH 2", "Samakan penyebut", r"\frac{1}{t}-\frac{1}{t-1}-1 &lt; 0", "satukan", r"\frac{-(t^2-t+1)}{t(t-1)} &lt; 0", False, ""),
            ("LANGKAH 3", "Kalikan minus satu", r"\frac{t^2-t+1}{t(t-1)} &gt; 0", "positif", r"D = 1-4 = -3 &lt; 0", True, "Pembilang definit positif, selalu lebih dari nol."),
            ("LANGKAH 4", "Tentukan interval t", r"t(t-1) &gt; 0", "dapat", r"t &lt; 0\;\text{atau}\;t &gt; 1", False, ""),
            ("LANGKAH 5", "Kembalikan ke x", r"\log_2 x &lt; 0\;\text{atau}\;\log_2 x &gt; 1", "akhirnya", r"0 &lt; x &lt; 1\;\text{atau}\;x &gt; 2", False, "Jangan lupa batas bawah x lebih dari nol."),
        ],
        "answer_letter": "E",
        "answer_tex": r"0 &lt; x &lt; 1\;\text{atau}\;x &gt; 2",
        "answer_note": "Selalu jaga batas x > 0 saat mengubah t < 0 kembali ke eksponen.",
        "vo": [
            "Pecahan logaritma bikin pusing? Ubah jadi variabel sederhana dalam dua puluh detik!",
            "Misalkan te sama dengan log dua eks, dengan syarat eks lebih dari nol. Karena ada di penyebut, te tidak boleh nol atau satu.",
            "Pindahkan satu ke kiri lalu samakan penyebutnya. Kita satukan jadi minus te kuadrat tambah te kurang satu per te kali te kurang satu, kurang dari nol.",
            "Kalikan kedua ruas dengan minus satu, tanda berbalik jadi lebih dari nol. Lihat pembilangnya, diskriminannya minus tiga, jadi selalu definit positif.",
            "Artinya penyebutnya harus positif, te kali te kurang satu lebih dari nol. Kita dapat te kurang dari nol atau te lebih dari satu.",
            "Kembalikan ke log dua eks. Dari syarat eks lebih dari nol, hasil akhirnya nol kurang dari eks kurang dari satu, atau eks lebih dari dua.",
            "Jawabannya E! Trik kilat, jangan pernah lupa batas bawah nol saat mengubah log negatif balik ke eks.",
        ],
    },
    {
        "num": 37,
        "page": 67,
        "title_topic": "Pertidaksamaan Logaritma Kebalikan Basis",
        "skill": "mengubah logaritma basis x menjadi kebalikan logaritma basis 2 dan menyelesaikan pertidaksamaan rasional",
        "single_col": True,
        "prompt_title": "Nilai x yang memenuhi?",
        "prompt_html": r'<span data-tex="\log_2 x - \log_x 2 &gt; 0"></span>',
        "options": [
            ("A", r"x &gt; \frac12"),
            ("B", r"x &gt; 1"),
            ("C", r"\frac12 &lt; x &lt; 1\;\text{atau}\;x &gt; 2"),
            ("D", r"-1 &lt; x &lt; 0\;\text{atau}\;x &gt; 1"),
            ("E", r"1 &lt; x &lt; 2"),
        ],
        "steps": [
            ("LANGKAH 1", "Tulis syarat dan ubah", r"x &gt; 0,\; x \ne 1", "seper", r"\log_x 2 = \frac{1}{\log_2 x}", False, "Basis log tidak boleh negatif atau satu."),
            ("LANGKAH 2", "Misalkan t = log₂ x", r"t - \frac1t &gt; 0", "atau", r"\frac{t^2-1}{t} &gt; 0", False, ""),
            ("LANGKAH 3", "Faktorkan pembilang", r"\frac{(t-1)(t+1)}{t} &gt; 0", "titik", r"t = -1,\; 0,\; 1", True, "Tiga titik kritis membagi empat daerah tanda."),
            ("LANGKAH 4", "Pilih daerah positif", r"\text{Tanda: } (- \mid + \mid - \mid +)", "daerah", r"-1 &lt; t &lt; 0\;\text{atau}\;t &gt; 1", False, ""),
            ("LANGKAH 5", "Kembalikan ke x", r"2^{-1} &lt; x &lt; 2^0\;\text{atau}\;x &gt; 2^1", "jadi", r"\frac12 &lt; x &lt; 1\;\text{atau}\;x &gt; 2", False, ""),
        ],
        "answer_letter": "C",
        "answer_tex": r"\frac12 &lt; x &lt; 1\;\text{atau}\;x &gt; 2",
        "answer_note": "Jangan kalikan t begitu saja karena tanda t bisa positif atau negatif.",
        "vo": [
            "Basis dan numerusnya tukeran tempat! Bisa selesaikan ini dalam dua puluh detik?",
            "Syaratnya eks positif dan tidak sama dengan satu. Ingat sifat kebalikan, log eks dua itu sama dengan seper log dua eks.",
            "Misalkan te sama dengan log dua eks. Pertidaksamaan jadi te kurang seper te lebih dari nol, atau te kuadrat kurang satu per te lebih dari nol.",
            "Faktorkan pembilangnya. Kita punya tiga titik kritis, yaitu minus satu, nol, dan satu.",
            "Uji tanda di garis bilangan. Daerah positif ada di antara minus satu sampai nol, atau te lebih dari satu.",
            "Ubah balik jadi pangkat dua. Kita dapat setengah kurang dari eks kurang dari satu, atau eks lebih dari dua.",
            "Jawabannya C! Trik kilat, jangan pernah kali silang variabel yang belum tentu positif.",
        ],
    },
    {
        "num": 38,
        "page": 67,
        "title_topic": "Pertidaksamaan Logaritma Bentuk Pecahan",
        "skill": "menentukan syarat numerus rasional sebelum mengalikan kedua ruas dengan variabel x",
        "single_col": True,
        "prompt_title": "Himpunan penyelesaiannya?",
        "prompt_html": r'<span data-tex="\log_2\left(x + \frac{12}{x}\right) \ge 3"></span>',
        "options": [
            ("A", r"\{x\in\mathbb{R} \mid x \le 2\;\text{atau}\;x \ge 6\}"),
            ("B", r"\{x\in\mathbb{R} \mid 0 &lt; x \le 2\;\text{atau}\;x \ge 6\}"),
            ("C", r"\{x\in\mathbb{R} \mid x &lt; 0\;\text{atau}\;2 \le x \le 6\}"),
            ("D", r"\{x\in\mathbb{R} \mid 1 \le x \le 2\;\text{atau}\;x \ge 6\}"),
            ("E", r"\{x\in\mathbb{R} \mid 2 \le x \le 6\}"),
        ],
        "steps": [
            ("LANGKAH 1", "Cek syarat numerus", r"\frac{x^2+12}{x} &gt; 0", "wajib", r"x &gt; 0", False, "Pembilang selalu positif, jadi x wajib positif."),
            ("LANGKAH 2", "Ubah ke bentuk pangkat", r"\text{Basis } 2 &gt; 1", "delapan", r"x + \frac{12}{x} \ge 2^3 = 8", False, ""),
            ("LANGKAH 3", "Kalikan dengan x", r"x^2 + 12 \ge 8x", "pindahkan", r"x^2 - 8x + 12 \ge 0", True, "Aman dikali x karena sudah dipastikan x > 0."),
            ("LANGKAH 4", "Faktorkan", r"(x-2)(x-6) \ge 0", "luar", r"x \le 2\;\text{atau}\;x \ge 6", False, ""),
            ("LANGKAH 5", "Iris dengan syarat", r"x &gt; 0 \;\cap\; (x \le 2\;\text{atau}\;x \ge 6)", "akhirnya", r"0 &lt; x \le 2\;\text{atau}\;x \ge 6", False, ""),
        ],
        "answer_letter": "B",
        "answer_tex": r"0 &lt; x \le 2\;\text{atau}\;x \ge 6",
        "answer_note": "Opsi A adalah jebakan paling klasik buat yang lupa syarat x > 0.",
        "vo": [
            "Hati-hati jebakan klasik di soal nomor tiga puluh delapan ini! Coba dalam dua puluh detik!",
            "Cek syarat numerus dulu. Eks tambah dua belas per eks itu sama dengan eks kuadrat tambah dua belas per eks. Karena pembilang selalu positif, wajib eks lebih dari nol.",
            "Karena basis dua lebih dari satu, arah tanda tetap. Kita dapat eks tambah dua belas per eks lebih dari atau sama dengan delapan.",
            "Sekarang aman banget dikali eks karena kita sudah tahu eks positif. Pindahkan delapan eks ke kiri, jadi eks kuadrat kurang delapan eks tambah dua belas lebih dari atau sama dengan nol.",
            "Faktorkan jadi eks kurang dua kali eks kurang enam. Daerah luar memberi eks kurang dari atau sama dengan dua, atau lebih dari atau sama dengan enam.",
            "Iris lagi dengan syarat eks lebih dari nol! Akhirnya kita dapat nol kurang dari eks kurang dari atau sama dengan dua, atau eks lebih dari atau sama dengan enam.",
            "Jawabannya B! Trik kilat, syarat numerus itu tameng nomor satu biar tidak terjebak opsi A.",
        ],
    },
    {
        "num": 39,
        "page": 67,
        "title_topic": "Pergeseran Grafik Fungsi Logaritma",
        "skill": "membaca pergeseran horizontal grafik fungsi logaritma dari titik potong sumbu-x dan asimtot tegaknya",
        "single_col": False,
        "prompt_title": "C₁: y = log₂ x, maka C₂ = ?",
        "prompt_html": GRAPH_39_SVG,
        "options": [
            ("A", r"\log_2 x - 2"),
            ("B", r"\log_2(x-2)"),
            ("C", r"\log_2(x+2)"),
            ("D", r"\log_2 x + 2"),
            ("E", r"2\log_2 x"),
        ],
        "steps": [
            ("LANGKAH 1", "Bandingkan titik potong", r"C_1:(1,0) \;\to\; C_2:(-1,0)", "kiri", r"\text{Geser 2 satuan ke kiri}", False, "Asimtot tegaknya juga bergeser ke x = −2."),
            ("LANGKAH 2", "Aturan translasi horizontal", r"y = f(x) \xrightarrow{\text{kiri } h} y = f(x+h)", "ganti", r"x \longrightarrow x + 2", False, "Geser kiri berarti di dalam kurung ditambah."),
            ("LANGKAH 3", "Tulis persamaan C₂", r"C_1: y = \log_2 x", "hasilnya", r"C_2: y = \log_2(x+2)", True, "Beda dengan log₂(x) + 2 yang menggeser ke atas."),
            ("LANGKAH 4", "Uji titik (−1, 0)", r"x = -1 \implies \log_2(-1+2)", "cocok", r"\log_2 1 = 0", False, ""),
            ("LANGKAH 5", "Uji asimtot tegak", r"x + 2 = 0", "asimtot", r"x = -2", False, ""),
        ],
        "answer_letter": "C",
        "answer_tex": r"\log_2(x+2)",
        "answer_note": "Ingat kebalikan arah: geser kiri tambah di dalam kurung, geser kanan kurang.",
        "vo": [
            "Grafiknya cuma geser dikit nih! Bisa tebak persamaan Ce dua dalam dua puluh detik?",
            "Lihat titik potongnya dengan sumbu eks. Grafik awal Ce satu lewat di satu koma nol, sedangkan Ce dua lewat di minus satu koma nol. Artinya grafiknya geser dua satuan ke kiri.",
            "Di transformasi fungsi, geser ke kiri sejauh dua satuan artinya ganti eks di dalam kurung dengan eks tambah dua.",
            "Jadi dari ye sama dengan log dua eks, hasilnya langsung berubah jadi ye sama dengan log dua dari eks tambah dua.",
            "Biar makin yakin, uji titik minus satu koma nol. Minus satu tambah dua itu satu, dan log dua dari satu hasilnya nol, cocok banget.",
            "Cek asimtotnya juga, eks tambah dua sama dengan nol memberi asimtot tegak di eks sama dengan minus dua.",
            "Jawabannya C! Trik kilat, geser ke kiri berarti ditambah di dalam kurung, bukan di luar kurung.",
        ],
    },
    {
        "num": 40,
        "page": 67,
        "title_topic": "Soal Cerita Pertumbuhan Populasi Logaritma",
        "skill": "menentukan populasi awal saat t = 0 lalu menyelesaikan persamaan eksponen dengan logaritma basis 2",
        "single_col": False,
        "prompt_title": "Agar N(t) = 3× populasi awal, t = ?",
        "prompt_html": r'<span data-tex="N(t) = 100.000 \cdot 2^{t-2}"></span><p class="qsub">Populasi awal saat t = 0</p>',
        "options": [
            ("A", r"\log_{10} 3"),
            ("B", r"\log_{10} 3 - 2"),
            ("C", r"\log_2 3 - 4"),
            ("D", r"\log_2 3 - 2"),
            ("E", r"\log_2 3"),
        ],
        "steps": [
            ("LANGKAH 1", "Cari populasi awal", r"t = 0", "awal", r"N(0) = 100.000 \cdot 2^{-2}", False, "Jangan asal anggap N(0) = 100.000!"),
            ("LANGKAH 2", "Susun target 3 kali lipat", r"N(t) = 3 \cdot N(0)", "masukkan", r"100.000 \cdot 2^{t-2} = 3 \cdot 100.000 \cdot 2^{-2}", False, ""),
            ("LANGKAH 3", "Coret faktor yang sama", r"2^t \cdot 2^{-2} = 3 \cdot 2^{-2}", "tersisa", r"2^t = 3", True, "Baik 100.000 maupun 2⁻² langsung hilang."),
            ("LANGKAH 4", "Ubah ke logaritma", r"2^t = 3", "ubah", r"t = \log_2 3", False, ""),
            ("LANGKAH 5", "Periksa jebakan", r"t = \log_2 3 \implies 2^{t-2} = 3 \cdot 2^{-2}", "terbukti", r"N(t) = 3N(0)", False, ""),
        ],
        "answer_letter": "E",
        "answer_tex": r"\log_2 3",
        "answer_note": "Saat t = 0, pangkat masih t − 2 = −2, jadi faktor 2⁻² saling coret.",
        "vo": [
            "Soal penutup nomor empat puluh! Jangan sampai ketipu angka seratus ribu, coba dua puluh detik!",
            "Hitung dulu populasi awal saat te sama dengan nol. Masukkan nol ke pangkatnya, kita dapat en nol sama dengan seratus ribu dikali dua pangkat minus dua.",
            "Targetnya tiga kali lipat populasi awal. Masukkan ke persamaan, seratus ribu dikali dua pangkat te kurang dua sama dengan tiga kali seratus ribu dikali dua pangkat minus dua.",
            "Coret seratus ribu dan dua pangkat minus dua di kedua ruas. Rapi banget, tersisa cuma dua pangkat te sama dengan tiga.",
            "Ubah bentuk pangkat ini ke logaritma basis dua. Langsung ketemu te sama dengan log dua tiga.",
            "Kalau dicek balik, dua pangkat te kurang dua memang tepat tiga kali dua pangkat minus dua. Terbukti benar.",
            "Jawabannya E! Trik kilat, selalu substitusi te sama dengan nol untuk mencari nilai awal.",
        ],
    },
]


def write_metadata(item: dict) -> None:
    num = item["num"]
    topic = item["title_topic"]
    skill = item["skill"]
    page = item["page"]
    text = f"""\
PILIHAN JUDUL YOUTUBE

1. Kuis {topic} | Latihan Matematika SMA
2. Soal {topic} untuk Ujian Sekolah dan TKA
3. Pembahasan {topic} | Bekal Aljabar UTBK-SNBT

DESKRIPSI YOUTUBE

Latihan {topic.lower()} untuk persiapan ujian sekolah SMA, TKA, dan penguatan dasar aljabar menuju UTBK-SNBT. Coba soal nomor {num} dan ikuti pembahasannya langkah demi langkah.

Kamu punya 20 detik untuk berpikir sebelum pembahasan. Jeda video jika membutuhkan waktu lebih lama. Pembahasan ini melatih {skill}.

Sumber soal: Bab 3 Logaritma, Latihan Soal 3 nomor {num}, halaman {page}. Kunci jawaban Bab 3, halaman 726.

#Logaritma #MatematikaSMA #UTBKSNBT

TAG YOUTUBE

{topic.lower()}, latihan soal logaritma SMA, ujian sekolah matematika, latihan TKA matematika, bekal UTBK SNBT, kuis matematika SMA

CAPTION TIKTOK / REELS

Kuis {topic.lower()}! Coba kerjakan dulu dalam 20 detik, lalu bahas bersama. #Logaritma #MatematikaSMA #UTBKSNBT

ASET

latihan-03-soal-{num}.mp4
thumbnail-latihan-03-soal-{num}-vertical.png
thumbnail-latihan-03-soal-{num}-youtube.png

RUJUKAN ISTILAH UJIAN

https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/?jenis=mata-pelajaran-pilihan&mapel=matematika-tingkat-lanjut
https://www.snpmb.id/utbk-snbt/informasi-umum
"""
    for i, line in enumerate(text.splitlines()):
        if line.startswith(("1. ", "2. ", "3. ")):
            assert len(line[3:]) <= 100, f"Judul terlalu panjang soal {num}: {line}"
    (OUT_DIR / f"latihan-03-soal-{num}.txt").write_text(text, encoding="utf-8")


def write_sources(item: dict) -> pathlib.Path:
    num = item["num"]
    d = CHAPTER / f"latihan-03-soal-{num}"
    (d / "audio").mkdir(parents=True, exist_ok=True)
    (d / "stills").mkdir(parents=True, exist_ok=True)

    style = STYLE_CSS + (SINGLE_COL_CSS if item["single_col"] else "")
    thumb_css = THUMB_CSS + (THUMB_SINGLE_COL_CSS if item["single_col"] else "")
    (d / "style.css").write_text(style, encoding="utf-8")
    (d / "thumb.css").write_text(thumb_css, encoding="utf-8")
    (d / "lesson.js").write_text(LESSON_JS, encoding="utf-8")
    (d / "thumbnail.js").write_text(THUMB_JS, encoding="utf-8")

    opts_html = "".join(
        f'<div><b>{ltr}</b><span data-tex="{tex}"></span></div>'
        for ltr, tex in item["options"]
    )
    step_ids = ["log", "basis", "substitute", "answer", "issue"]
    steps_html = []
    for sid, (lbl, h2, top_tex, cue, res_tex, use_oval, note) in zip(step_ids, item["steps"]):
        svg = OVAL_SVG if use_oval else ""
        note_html = f'<p class="note">{note}</p>' if note else ""
        steps_html.append(
            f'<section class="card proof" id="{sid}"><p class="label">{lbl}</p>'
            f'<h2>{h2}</h2><div class="rows">'
            f'<div><span data-tex="{top_tex}"></span></div>'
            f'<div class="reveal result" data-cue="{cue}"><span data-tex="{res_tex}"></span>{svg}</div>'
            f'</div>{note_html}</section>'
        )

    index_html = f"""\
<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Latihan Soal 3 · Logaritma · Nomor {num}</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css">
<script defer src="../../../katex/katex.min.js"></script>
<script defer src="../../../runtime/vendor/gsap.min.js"></script>
<script defer src="../../../runtime/motion.js"></script>
<script defer src="audio/timing.js"></script>
<script defer src="lesson.js"></script>
</head>
<body>
<main id="main" class="stage" data-width="1080" data-height="1920">
  <header class="masthead"><span>LATIHAN SOAL 3</span><span>NO. {num} / 40</span></header>
  <div class="title"><h1>Kuis<br>logaritma<span>.</span></h1></div>
  <div class="portrait" aria-hidden="true"><div class="halo"></div><img src="../../../assets/presenter.png" alt=""></div>
  <div class="voice" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <section class="card quiz"><p class="label">PILIH JAWABAN</p><h2>{item['prompt_title']}</h2><div class="prompt">{item['prompt_html']}</div><div class="options">{opts_html}</div></section>
  {"".join(steps_html)}
  <section class="card proof" id="tip"><p class="label">JAWABAN</p><h2>Hasil akhirnya</h2><div class="rows"><div><span data-tex="{item['answer_tex']}"></span></div><div class="reveal answer" data-cue="jawabannya"><b>{item['answer_letter']}</b><span data-tex="{item['answer_tex']}"></span></div></div><p class="note">{item['answer_note']}</p></section>
  <div class="timer">
    <div><span>WAKTU MENGERJAKAN</span><strong id="seconds">20</strong></div>
    <div class="track"><i></i></div>
    <p>Butuh waktu lagi? Pause dulu.</p>
  </div>
  <div class="caption" aria-hidden="true"></div>
  <footer><span>BAB 03</span><span>MATEMATIKA SMA</span></footer>
</main>
</body>
</html>
"""
    (d / "index.html").write_text(index_html, encoding="utf-8")

    thumb_v = f"""\
<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>Thumbnail Kuis Logaritma</title>
<link rel="stylesheet" href="../../../runtime/fonts.css"><link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="thumb.css">
<script defer src="../../../katex/katex.min.js"></script><script defer src="thumbnail.js"></script></head>
<body class="thumbnail"><main id="main" class="stage tall" data-composition-id="main" data-width="1080" data-height="1920">
<header class="masthead"><span>LATIHAN SOAL 3</span><span>NO. {num} / 40</span></header>
<div class="title"><h1>Kuis<br>logaritma<span>.</span></h1></div>
<div class="portrait" aria-hidden="true"><div class="halo"></div><img src="../../../assets/presenter.png" alt=""></div>
<section class="card"><h2>{item['prompt_title']}</h2><div class="prompt">{item['prompt_html']}</div><div class="options">{opts_html}</div></section>
</main></body></html>
"""
    thumb_y = f"""\
<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>Thumbnail Kuis Logaritma</title>
<link rel="stylesheet" href="../../../runtime/fonts.css"><link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="thumb.css">
<script defer src="../../../katex/katex.min.js"></script><script defer src="thumbnail.js"></script></head>
<body class="thumbnail"><main id="main" class="stage wide" data-composition-id="main" data-width="1280" data-height="720">
<header class="masthead"><span>LATIHAN SOAL 3</span><span>NO. {num} / 40</span></header>
<div class="title"><h1>Kuis<br>logaritma<span>.</span></h1></div>
<div class="portrait" aria-hidden="true"><div class="halo"></div><img src="../../../assets/presenter.png" alt=""></div>
<section class="card"><h2>{item['prompt_title']}</h2><div class="prompt">{item['prompt_html']}</div></section>
</main></body></html>
"""
    (d / "thumb-vertical.html").write_text(thumb_v, encoding="utf-8")
    (d / "thumb-youtube.html").write_text(thumb_y, encoding="utf-8")
    (d / "audio" / "vo.txt").write_text("\n".join(item["vo"]) + "\n", encoding="utf-8")

    # Pre-check cue words exist in vo lines
    for i, step in enumerate(item["steps"], 1):
        cue = step[3]
        tokens = {re.sub(r"[^a-z0-9]", "", w.lower()) for w in item["vo"][i].split()}
        assert cue in tokens, f"Cue '{cue}' tidak ada di vo[{i}] soal {num}: {tokens}"
    tokens_last = {re.sub(r"[^a-z0-9]", "", w.lower()) for w in item["vo"][6].split()}
    assert "jawabannya" in tokens_last, f"Cue 'jawabannya' tidak ada di vo[6] soal {num}"

    return d


def build_audio(d: pathlib.Path, num: int, force_tts: bool = False) -> None:
    audio_dir = d / "audio"
    raw_wav = audio_dir / "vo-raw.wav"
    raw_lines_path = audio_dir / "vo-raw.lines.json"
    raw_words_path = audio_dir / "vo-raw.words.json"

    if force_tts or not raw_wav.exists() or not raw_lines_path.exists():
        print(f"[TTS] Generating Edge TTS Gadis for soal {num}...", flush=True)
        subprocess.run(
            [
                str(PYTHON),
                str(ROOT / "scripts" / "edge_vo.py"),
                "--script", str(audio_dir / "vo.txt"),
                "--out", str(raw_wav),
                "--voice", "id-ID-GadisNeural",
                "--rate=+4%",
                "--pitch=+0Hz",
                "--pause", "0.45",
            ],
            check=True,
        )

    raw_lines = json.loads(raw_lines_path.read_text(encoding="utf-8"))
    raw_words = json.loads(raw_words_path.read_text(encoding="utf-8"))

    assert len(raw_lines) == 7, f"Expected 7 lines for soal {num}, got {len(raw_lines)}"
    # Insert 20s pause right before line 1 (matching Batch 4 convention)
    quiz_start = float(raw_lines[1]["start"])
    pause_dur = 20.0
    quiz_end = quiz_start + pause_dur

    lines = [raw_lines[0]]
    for ln in raw_lines[1:]:
        lines.append({
            "text": ln["text"],
            "start": round(ln["start"] + pause_dur, 3),
            "end": round(ln["end"] + pause_dur, 3),
        })

    words = []
    for w in raw_words:
        if w["start"] >= quiz_start - 1e-4:
            words.append({
                "word": w["word"],
                "start": round(w["start"] + pause_dur, 3),
                "end": round(w["end"] + pause_dur, 3),
                "est": w.get("est", False),
            })
        else:
            words.append(w)

    duration = math.ceil((lines[-1]["end"] + 1.3) * 10) / 10
    (audio_dir / "vo.lines.json").write_text(json.dumps(lines, ensure_ascii=False, indent=2), encoding="utf-8")
    (audio_dir / "vo.words.json").write_text(json.dumps(words, ensure_ascii=False, indent=2), encoding="utf-8")
    timing = {
        "duration": duration,
        "lines": lines,
        "words": words,
        "quizStart": quiz_start,
        "quizEnd": quiz_end,
    }
    (audio_dir / "timing.js").write_text(
        "window.quizTiming = " + json.dumps(timing, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Stitch audio with 20s silence inserted at quiz_start and normalize to -14 LUFS 48kHz stereo
    norm_wav = audio_dir / "vo_norm.wav"
    fc = (
        f"[0:a]atrim=0:{quiz_start:.6f},asetpts=PTS-STARTPTS[a0];"
        f"aevalsrc=0:d={pause_dur:.6f}:s=44100[sil];"
        f"[0:a]atrim=start={quiz_start:.6f},asetpts=PTS-STARTPTS[a1];"
        f"[a0][sil][a1]concat=n=3:v=0:a=1,"
        f"pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad[out]"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(raw_wav),
            "-filter_complex", fc,
            "-map", "[out]",
            "-t", f"{duration:.3f}",
            str(norm_wav),
        ],
        check=True,
    )
    print(f"[AUDIO OK] soal {num}: duration={duration:.2f}s quiz={quiz_start:.2f}..{quiz_end:.2f}s", flush=True)


def main() -> None:
    targets = [int(a) for a in sys.argv[1:] if a.isdigit()]
    force_tts = "--force-tts" in sys.argv
    for item in LESSONS:
        if targets and item["num"] not in targets:
            continue
        d = write_sources(item)
        write_metadata(item)
        build_audio(d, item["num"], force_tts=force_tts)
    print("BATCH_5_BUILD_OK", flush=True)


if __name__ == "__main__":
    main()
