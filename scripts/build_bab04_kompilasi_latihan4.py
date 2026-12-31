#!/usr/bin/env python3
"""build_bab04_kompilasi_latihan4.py - Scaffold Bab 4 Full Materi Latihan Soal 4 (No. 1-35, Landscape 1920x1080)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "chapters" / "bab-04-persamaan-garis" / "kompilasi-latihan-soal-4-no-01-35"

BATCHES = {
    1: ("Gradien & Hubungan Garis", "emerald", "1–7"),
    2: ("Sudut, Determinan & Aplikasi", "crimson", "8–14"),
    3: ("Titik Potong, Sejajar & Tegak Lurus", "cobalt", "15–21"),
    4: ("Garis Sumbu, Matriks & Jarak", "copper", "22–28"),
    5: ("Translasi, Geometri & SPLDV", "magenta", "29–35"),
}

# (number, short_title, sidebar_label, focus_hint, batch)
# Keep titles strictly free of = ; # \ so ffmetadata stays valid.
ITEMS = [
    (1, "Urutan gradien empat garis", "Urutan gradien 4 garis", "Bandingkan arah naik, turun, dan kemiringan garis dari grafik.", 1),
    (2, "Dua garis tegak lurus", "Dua garis tegak lurus", "Gunakan syarat hasil kali dua gradien sama dengan minus satu.", 1),
    (3, "Syarat garis tegak lurus", "Syarat garis tegak lurus", "Ubah tiap bentuk umum ke gradien lalu uji pasangan tegak lurus.", 1),
    (4, "Cari koordinat garis tegak lurus", "Koordinat garis ⊥", "Hubungkan gradien dua titik dengan garis acuan yang tegak lurus.", 1),
    (5, "Koefisien garis tegak lurus", "Koefisien garis ⊥", "Tukar koefisien x dan y serta balik tanda untuk mencari parameter.", 1),
    (6, "Titik terletak pada garis", "Titik pada garis", "Cek syarat garis segaris dengan menyamakan gradien antar titik.", 1),
    (7, "Dua garis berimpit", "Dua garis berimpit", "Bandingkan rasio koefisien x, y, dan konstanta kedua garis.", 1),
    (8, "Sudut garis AB dan BC", "Sudut garis AB & BC", "Hitung gradien kedua ruas lalu pakai rumus sudut antar garis.", 2),
    (9, "Tangen sudut dua garis", "Tangen sudut 2 garis", "Terapkan rumus selisih gradien dibagi satu tambah hasil kalinya.", 2),
    (10, "Tiga garis satu titik", "Tiga garis 1 titik", "Cari titik potong dua garis awal lalu masukkan ke garis ketiga.", 2),
    (11, "Batas nilai a dan tanda ab", "Batas nilai a & ab", "Tentukan interval titik potong di kuadran sesuai syarat soal.", 2),
    (12, "Determinan dan garis lurus", "Determinan & garis", "Ubah determinan 2x2 menjadi persamaan garis lalu baca gradiennya.", 2),
    (13, "Gradien dari determinan 3x3", "Gradien determinan 3x3", "Ekspansi determinan secukupnya untuk mendapat koefisien x dan y.", 2),
    (14, "Prediksi produksi garis lurus", "Prediksi produksi linear", "Anggap laju perubahan konstan lalu ekstrapolasi nilai yang dicari.", 2),
    (15, "Titik potong cari a tambah b", "Titik potong (a + b)", "Selesaikan sistem dua garis terlebih dulu sebelum menjumlahkan.", 3),
    (16, "Garis sejajar tanpa pecahan", "Garis sejajar praktis", "Pertahankan koefisien x dan y lalu sesuaikan konstanta lewat titik.", 3),
    (17, "Trik cepat garis tegak lurus", "Trik cepat garis ⊥", "Tukar koefisien dan ubah tanda tengah tanpa mengubah ke pecahan.", 3),
    (18, "Garis pecahan sejajar titik", "Garis pecahan sejajar", "Bersihkan penyebut lebih dulu agar hitungan sejajar jauh lebih ringan.", 3),
    (19, "Perbandingan ruas dan tegak lurus", "Perbandingan ruas & ⊥", "Cari titik pembagi ruas lalu susun garis tegak lurus yang diminta.", 3),
    (20, "Titik potong dan tegak lurus", "Potong & tegak lurus", "Temukan titik potong acuan lalu bentuk garis yang tegak lurus.", 3),
    (21, "Garis tegak lurus lewat titik asal", "Garis ⊥ lewat O(0, 0)", "Garis lewat titik asal punya konstanta nol setelah koefisien ditukar.", 3),
    (22, "Garis sumbu tegak lurus", "Garis sumbu ⊥ PQ", "Ambil titik tengah ruas sebagai titik lalu balik tanda gradiennya.", 4),
    (23, "Segitiga sama kaki cari garis BC", "Segitiga sama kaki BC", "Manfaatkan sifat simetri kaki segitiga untuk mencari koordinat titik.", 4),
    (24, "Garis tinggi AD pada segitiga", "Garis tinggi AD", "Garis tinggi selalu tegak lurus terhadap sisi di hadapannya.", 4),
    (25, "Matriks dan garis tegak lurus", "Matriks & garis ⊥", "Operasikan matriks dulu untuk mendapat titik atau koefisien garis.", 4),
    (26, "Determinan dan garis sejajar", "Determinan & sejajar", "Sederhanakan bentuk determinan lalu samakan gradien kedua garis.", 4),
    (27, "Jarak titik dan garis y tujuh", "Jarak titik & garis y=7", "Saring kandidat ordinat dari jarak ke garis horizontal lebih dulu.", 4),
    (28, "Jenis segitiga tanpa hitung titik", "Jenis segitiga dari sudut", "Cek gradien dan sudut dua sisi untuk menguji tumpul atau siku-siku.", 4),
    (29, "Translasi garis lurus", "Translasi garis lurus", "Ingat aturan lawan tanda saat mengganti x dan y pada translasi garis.", 5),
    (30, "Garis dan luas segitiga", "Garis & luas segitiga", "Pasang rasio titik potong sumbu dari gradien lalu cek kuadran I.", 5),
    (31, "Diagonal persegi panjang", "Diagonal persegi panjang", "Tukar pasangan absis dan ordinat dua sudut berhadapan untuk titik lain.", 5),
    (32, "Titik potong garis tinggi", "Titik potong garis tinggi", "Manfaatkan sumbu koordinat sebagai salah satu garis tinggi segitiga.", 5),
    (33, "Segitiga sama kaki dan garis QR", "Sama kaki & garis QR", "Gunakan triple Pythagoras dan ukur panjang ruas dari titik awal tepat.", 5),
    (34, "Titik berat segitiga OAB", "Titik berat OAB", "Titik berat segitiga adalah rata-rata koordinat ketiga titik sudutnya.", 5),
    (35, "SPLDV dan syarat bilangan bulat", "SPLDV bilangan bulat", "Ubah syarat bulat menjadi uji keterbagian lalu cek batas parameter.", 5),
]

THEME_CSS = """* { box-sizing: border-box; }
body {
  margin: 0; color: #f5f7ff; font-family: Inter, system-ui, sans-serif;
}
#main { position: relative; width: 1920px; height: 1080px; overflow: hidden; }

/* ================= INTRO & YOUTUBE THUMBNAIL ================= */
.intro #main, .thumb #main {
  background:
    linear-gradient(#ffffff0d 1px, transparent 1px) 0 0 / 52px 52px,
    linear-gradient(90deg, #ffffff0d 1px, transparent 1px) 0 0 / 52px 52px,
    radial-gradient(ellipse at 20% 24%, #104e42 0%, transparent 48%),
    radial-gradient(ellipse at 86% 18%, #4b1540 0%, transparent 46%),
    radial-gradient(ellipse at 76% 90%, #15346c 0%, transparent 50%),
    #0a0d16;
}
.portrait-board {
  position: absolute; left: 54px; top: 96px; width: 516px; height: 706px;
  border-radius: 34px; border: 3px solid rgba(52, 211, 153, 0.42);
  background:
    radial-gradient(circle at 50% 80%, rgba(34, 211, 238, 0.16), transparent 62%),
    linear-gradient(160deg, rgba(20, 26, 44, 0.88), rgba(10, 13, 24, 0.94));
  box-shadow: 0 0 0 6px rgba(244, 63, 151, 0.12), 0 28px 60px rgba(0, 0, 0, 0.5);
}
.portrait-board::after {
  content: ""; position: absolute; left: 26px; top: 24px; width: 118px; height: 7px;
  border-radius: 99px;
  background: linear-gradient(90deg, #34d399, #22d3ee, #f43f97);
}
.presenter {
  position: absolute; left: 24px; bottom: 0; width: 576px; height: 930px;
  object-fit: contain; object-position: center bottom; z-index: 2;
  filter: drop-shadow(0 18px 34px rgba(0, 0, 0, 0.45));
}
#voice {
  position: absolute; left: 96px; bottom: 72px; z-index: 3;
  display: flex; gap: 8px; align-items: center;
  padding: 14px 18px; border-radius: 99px;
  background: #10182b; border: 2.5px solid #22d3ee;
  box-shadow: 0 12px 26px rgba(0, 0, 0, 0.45);
}
#voice i { width: 7px; height: 30px; border-radius: 4px; background: #fde047; }

.copy {
  position: absolute; z-index: 3; top: 82px; left: 636px; width: 1210px;
}
.intro .eyebrow, .thumb .eyebrow {
  display: inline-block; margin: 0; padding: 12px 24px;
  border-radius: 99px; background: #fde047; color: #121521;
  font-size: 31px; font-weight: 860; letter-spacing: .075em;
}
.intro h1, .thumb h1 {
  margin: 26px 0 12px; font-size: 108px; font-weight: 880;
  line-height: .96; letter-spacing: -.048em; color: #f8faff;
}
.intro h1 span, .thumb h1 span { color: #67e8f9; letter-spacing: -.01em; }
.summary {
  margin: 0; font-size: 46px; font-weight: 760; color: #fde047;
  letter-spacing: -.02em;
}
.topics {
  display: grid; grid-template-columns: repeat(6, 1fr); gap: 15px;
  margin: 34px 0 0; padding: 0; list-style: none;
}
.topic {
  grid-column: span 2;
  padding: 18px 20px; border-radius: 18px;
  background: rgba(16, 22, 38, 0.92);
  border: 2px solid #35415e; border-top: 6px solid var(--acc);
}
.topic.wide { grid-column: span 3; }
.topic b {
  display: inline-block; font-size: 24px; font-weight: 860; letter-spacing: .06em;
  color: var(--acc-soft); margin-bottom: 6px;
}
.topic strong {
  display: block; font-size: 31px; font-weight: 800; line-height: 1.15; color: #f8faff;
}
.t-emerald { --acc: #34d399; --acc-soft: #6ee7b7; }
.t-crimson { --acc: #fb7185; --acc-soft: #fda4af; }
.t-cobalt  { --acc: #60a5fa; --acc-soft: #93c5fd; }
.t-copper  { --acc: #ea7c41; --acc-soft: #f5d08a; }
.t-magenta { --acc: #f43f97; --acc-soft: #f9a8d4; }

.hint {
  margin: 28px 0 0; padding-left: 20px;
  border-left: 6px solid #34d399;
  font-size: 34px; font-weight: 680; color: #dbe6f6;
}
#captions {
  position: absolute; z-index: 4; left: 636px; bottom: 72px; width: 1210px; height: 92px;
}
.caption {
  position: absolute; left: 0; top: 0;
  padding: 14px 24px; border-radius: 14px;
  background: #0d1222; border: 2.5px solid #22d3ee;
  color: #f8faff; font-size: 40px; font-weight: 760; line-height: 1.12;
  white-space: nowrap;
}

/* Thumbnail overrides (1280x720) */
.thumb #main { width: 1280px; height: 720px; }
.thumb .portrait-board { left: 36px; top: 60px; width: 344px; height: 478px; border-radius: 26px; border-width: 2.5px; }
.thumb .portrait-board::after { left: 18px; top: 18px; width: 84px; height: 5px; }
.thumb .presenter { left: 16px; width: 384px; height: 620px; }
.thumb .copy { top: 54px; left: 422px; width: 816px; }
.thumb .eyebrow { font-size: 21px; padding: 9px 18px; }
.thumb h1 { margin: 20px 0 10px; font-size: 80px; }
.thumb .summary { font-size: 32px; }
.thumb .topics { gap: 11px; margin-top: 26px; }
.thumb .topic { padding: 13px 15px; border-radius: 14px; border-top-width: 5px; }
.thumb .topic b { font-size: 17px; margin-bottom: 4px; }
.thumb .topic strong { font-size: 22px; }
.thumb .pill-row { display: flex; gap: 10px; margin-top: 24px; flex-wrap: wrap; }
.thumb .mini-chip {
  padding: 8px 16px; border-radius: 99px; font-size: 20px; font-weight: 820;
  background: #141c31; border: 2px solid #22d3ee; color: #a5f3fc;
}
.thumb .mini-chip.gold { border-color: #fde047; color: #fef08a; background: #2b240b; }

/* ================= FRAMES (1920x1080 SIDE PANELS) ================= */
.frames #main { background: #070b12; }
.batch-layer {
  position: absolute; inset: 0;
  background:
    linear-gradient(var(--grid) 1px, transparent 1px) 0 0 / 48px 48px,
    linear-gradient(90deg, var(--grid) 1px, transparent 1px) 0 0 / 48px 48px,
    linear-gradient(90deg, var(--bg-left) 0 33.8%, var(--bg-right) 33.8% 100%);
}
.theme-emerald {
  --bg-left: #091d19; --bg-right: #061310; --grid: #34d39914;
  --accent: #34d399; --accent-soft: #6ee7b7; --gold: #fde047;
  --card: #0c2621; --card-b: #1e6f5c; --active-bg: #114438;
}
.theme-crimson {
  --bg-left: #261019; --bg-right: #14090e; --grid: #fb718514;
  --accent: #fb7185; --accent-soft: #fda4af; --gold: #fde047;
  --card: #2d121d; --card-b: #7c2d48; --active-bg: #54192d;
}
.theme-cobalt {
  --bg-left: #0f2044; --bg-right: #071022; --grid: #60a5fa18;
  --accent: #60a5fa; --accent-soft: #93c5fd; --gold: #fde047;
  --card: #12264f; --card-b: #2b5da8; --active-bg: #1b3f82;
}
.theme-copper {
  --bg-left: #29180f; --bg-right: #150e0a; --grid: #ea7c4116;
  --accent: #ea7c41; --accent-soft: #f59e6c; --gold: #f5d08a;
  --card: #2c1a11; --card-b: #7c4224; --active-bg: #512a16;
}
.theme-magenta {
  --bg-left: #270e2e; --bg-right: #100816; --grid: #f43f9716;
  --accent: #f43f97; --accent-soft: #f9a8d4; --gold: #22d3ee;
  --card: #220d2b; --card-b: #7d2658; --active-bg: #461442;
}

.clip-slot {
  position: absolute; z-index: 3; inset: 0 auto 0 656px; width: 608px;
  background: #06090f;
  box-shadow: 0 0 0 3px var(--accent);
}

aside { position: absolute; z-index: 2; width: 556px; }
.context { top: 82px; left: 50px; }
.context .eyebrow {
  margin: 0; padding: 0 0 18px;
  border-bottom: 3px solid var(--accent);
  font-size: 30px; font-weight: 850; letter-spacing: .075em; color: var(--accent-soft);
}
.batch-meta {
  display: flex; align-items: center; justify-content: space-between;
  margin: 26px 0 12px; font-size: 25px; font-weight: 800; color: #dbe6f6;
}
.batch-meta span { color: var(--gold); }
.mini-bars { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-bottom: 38px; }
.mini-bars i { display: block; height: 8px; border-radius: 99px; background: rgba(255,255,255,0.16); }
.mini-bars i.done { background: var(--accent-soft); opacity: 0.55; }
.mini-bars i.cur { background: var(--gold); }

.current { position: absolute; left: 50px; top: 274px; width: 556px; z-index: 4; }
.section {
  display: inline-block; margin: 0 0 22px; padding: 10px 22px;
  border-radius: 10px; background: var(--gold); color: #11141f;
  font-size: 38px; font-weight: 860; letter-spacing: .03em;
}
.current h1 {
  margin: 0 0 34px; font-size: 62px; font-weight: 850;
  line-height: 1.05; letter-spacing: -.04em; color: #f8faff;
}
.focus {
  margin: 0; padding: 24px 26px; border-radius: 18px;
  border: 2px solid var(--card-b); border-left: 7px solid var(--accent);
  background: var(--card); color: #e8eefc;
  font-size: 34px; font-weight: 600; line-height: 1.36;
}
.focus-kicker {
  display: block; margin-bottom: 8px; font-size: 21px; font-weight: 860;
  letter-spacing: .08em; color: var(--accent-soft);
}

.chapters { top: 68px; right: 50px; }
.chapters .chap-head {
  display: flex; align-items: baseline; justify-content: space-between;
  margin-bottom: 18px;
}
.chapters h2 { margin: 0; font-size: 40px; font-weight: 850; letter-spacing: -.03em; color: #f8faff; }
.chapters .range-tag { font-size: 26px; font-weight: 820; color: var(--gold); }
.chapters .batch-sub {
  margin: -10px 0 20px; font-size: 25px; font-weight: 700; color: var(--accent-soft);
}
.chapters ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 11px; }
.chapters li {
  position: relative; display: grid; grid-template-columns: 62px 1fr; gap: 14px;
  align-items: center; min-height: 82px; padding: 0 18px;
  border-radius: 12px; border: 2px solid var(--card-b); background: var(--card);
}
.chapters b, .chapters span { position: relative; z-index: 2; }
.chapters b { color: var(--gold); font-size: 34px; font-weight: 850; font-variant-numeric: tabular-nums; }
.chapters span { font-size: 30px; font-weight: 720; line-height: 1.14; color: #eef3ff; }
.chapters .row-active {
  position: absolute; inset: -2px; border-radius: 12px;
  border: 3.5px solid var(--gold); background: var(--active-bg); z-index: 1;
}
.batch-pills {
  display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px;
  margin-top: 26px;
}
.batch-pills div {
  padding: 10px 6px; border-radius: 10px; text-align: center;
  border: 2px solid rgba(255,255,255,0.16); background: rgba(0,0,0,0.22);
  color: rgba(255,255,255,0.62); font-size: 22px; font-weight: 820;
}
.batch-pills div.on {
  border-color: var(--gold); background: var(--active-bg); color: var(--gold);
}
"""

INTRO_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Intro — Full Materi Latihan Soal 4 No. 1–35</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="intro">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-caption-word-limit="7">
    <div class="portrait-board" aria-hidden="true"></div>
    <img class="presenter" src="../../../assets/presenter-azzam.png" alt="">
    <div id="voice" aria-hidden="true"><i></i><i></i><i></i></div>
    <section class="copy" aria-labelledby="title">
      <p class="eyebrow">FULL MATERI · BAB 4</p>
      <h1 id="title">Latihan Soal 4<br><span>No. 1–35</span></h1>
      <p class="summary">35 kuis 12 detik + pembahasan lengkap</p>
      <ul class="topics">
        <li class="topic t-emerald"><b>BAGIAN 1 · 1–7</b><strong>Gradien &amp; Hubungan Garis</strong></li>
        <li class="topic t-crimson"><b>BAGIAN 2 · 8–14</b><strong>Sudut, Determinan &amp; Aplikasi</strong></li>
        <li class="topic t-cobalt"><b>BAGIAN 3 · 15–21</b><strong>Titik Potong &amp; Sejajar ⊥</strong></li>
        <li class="topic t-copper wide"><b>BAGIAN 4 · 22–28</b><strong>Garis Sumbu, Matriks &amp; Jarak</strong></li>
        <li class="topic t-magenta wide"><b>BAGIAN 5 · 29–35</b><strong>Translasi, Geometri &amp; SPLDV</strong></li>
      </ul>
      <p class="hint">Pilih nomor soal lewat timestamp di deskripsi.</p>
    </section>
    <div id="captions" aria-hidden="true"></div>
  </main>
  <script src="../../../runtime/vendor/gsap.min.js"></script>
  <script src="../../../runtime/motion.js"></script>
  <script src="audio/timing.js"></script>
  <script src="intro.js"></script>
</body>
</html>
"""

INTRO_JS = """const { frames, lines, words } = window.INTRO_TIMING;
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
"""

THUMB_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Thumbnail — Full Materi Latihan Soal 4 No. 1–35</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="thumb">
  <main id="main" data-composition-id="main" data-width="1280" data-height="720">
    <div class="portrait-board" aria-hidden="true"></div>
    <img class="presenter" src="../../../assets/presenter-azzam.png" alt="">
    <section class="copy" aria-labelledby="title">
      <p class="eyebrow">FULL MATERI · BAB 4</p>
      <h1 id="title">Latihan Soal 4<br><span>No. 1–35</span></h1>
      <p class="summary">35 Kuis 12 Detik + Pembahasan</p>
      <ul class="topics">
        <li class="topic t-emerald"><b>1–7</b><strong>Gradien &amp; Garis</strong></li>
        <li class="topic t-crimson"><b>8–14</b><strong>Sudut &amp; Determinan</strong></li>
        <li class="topic t-cobalt"><b>15–21</b><strong>Sejajar &amp; Tegak Lurus</strong></li>
        <li class="topic t-copper wide"><b>22–28</b><strong>Garis Sumbu, Matriks &amp; Jarak</strong></li>
        <li class="topic t-magenta wide"><b>29–35</b><strong>Translasi, Geometri &amp; SPLDV</strong></li>
      </ul>
      <div class="pill-row">
        <span class="mini-chip gold">TKA Matematika SMA</span>
        <span class="mini-chip">UTBK-SNBT</span>
        <span class="mini-chip">Ujian Sekolah</span>
      </div>
    </section>
  </main>
</body>
</html>
"""

FRAMES_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Persamaan Garis · Full Latihan Soal 4 (No. 1–35)</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="frames">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-duration="35"></main>
  <script src="../../../runtime/vendor/gsap.min.js"></script>
  <script src="../../../runtime/motion.js"></script>
  <script>
    window.__ready = fetch('segments.json').then(r => r.json()).then(segments => {
      const fps = 30;
      const main = document.querySelector('#main');
      const M = Motion.film({ fps, duration: segments.length, width: 1920, height: 1080 });
      const batchRanges = [
        [1, '1–7'], [2, '8–14'], [3, '15–21'], [4, '22–28'], [5, '29–35'],
      ];

      // Build 5 themed batch layers (background + sidebars)
      for (let b = 1; b <= 5; b++) {
        const items = segments.map((s, idx) => ({ ...s, idx })).filter(s => s.batch === b);
        const first = items[0];
        const bStart = first.idx;
        const bEnd = items.at(-1).idx + 1;

        const layer = document.createElement('div');
        layer.className = 'batch-layer theme-' + first.theme;

        const barsHtml = [1, 2, 3, 4, 5]
          .map(k => `<i class="${k < b ? 'done' : k === b ? 'cur' : ''}"></i>`).join('');

        const rowsHtml = items.map(s => `
          <li>
            <b>${s.number}</b>
            <span>${s.label}</span>
            <div class="row-active" id="row-${s.idx}" aria-hidden="true"></div>
          </li>`).join('');

        const pillsHtml = batchRanges.map(([k, txt]) =>
          `<div class="${k === b ? 'on' : ''}">${txt}</div>`).join('');

        layer.innerHTML = `
          <div class="clip-slot" aria-hidden="true"></div>
          <aside class="context">
            <p class="eyebrow">BAB 4 · LATIHAN SOAL 4</p>
            <div class="batch-meta">
              <strong>BAGIAN ${b} / 5</strong>
              <span>NO. ${first.batchRange}</span>
            </div>
            <div class="mini-bars">${barsHtml}</div>
          </aside>
          <aside class="chapters">
            <div class="chap-head">
              <h2>Urutan Bagian ${b}</h2>
              <span class="range-tag">${first.batchRange}</span>
            </div>
            <p class="batch-sub">${first.batchName}</p>
            <ol>${rowsHtml}</ol>
            <div class="batch-pills">${pillsHtml}</div>
          </aside>`;

        main.append(layer);
        M.show(layer, bStart * fps, bEnd * fps);

        items.forEach(s => {
          const panel = document.createElement('section');
          panel.className = 'current';
          panel.innerHTML = `
            <p class="section">SOAL ${s.number} / 35</p>
            <h1>${s.label}</h1>
            <p class="focus"><span class="focus-kicker">FOKUS PENGERJAAN</span>${s.focus}</p>`;
          layer.append(panel);
          M.show(panel, s.idx * fps, (s.idx + 1) * fps);
          M.show('#row-' + s.idx, s.idx * fps, (s.idx + 1) * fps);
        });
      }
    });
  </script>
</body>
</html>
"""

METADATA_TXT = """OPSI JUDUL YOUTUBE
1. Persamaan Garis Lurus No. 1–35 | Full Latihan TKA Matematika SMA
2. 35 Soal Persamaan Garis Lurus (Kuis + Bahas) | Bekal UTBK-SNBT
3. Full Materi Latihan Soal 4 Persamaan Garis 1–35 | Ujian Sekolah SMA

DESKRIPSI YOUTUBE
Maraton lengkap 35 soal persamaan garis lurus dari gradien, sudut dua garis, determinan, jarak titik, hingga translasi dan geometri koordinat untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Setiap soal dilengkapi kuis 12 detik agar kamu bisa melatih kecepatan aljabar dan strategi Pengetahuan Kuantitatif serta Penalaran Matematika UTBK-SNBT sebelum melihat pembahasan.

Video ini dibagi ke dalam 5 bagian bertema (nomor 1–7, 8–14, 15–21, 22–28, dan 29–35). Gunakan daftar timestamp di bawah untuk langsung melompat ke topik atau nomor soal yang ingin kamu pelajari.

TIMESTAMP
{timestamps}

Sumber soal: Bab 4 Persamaan Garis, Latihan Soal 4 (Soal Latihan - 1, 2, dan 3), nomor 1–35, halaman 80–87 (kunci jawaban halaman 726), dari PDF yang disediakan.

#PersamaanGaris #LatihanSoal4 #TKAMatematikaSMA #UTBKSNBT #UjianSekolahSMA

TAG YOUTUBE
full materi persamaan garis, kompilasi 35 soal persamaan garis, latihan soal 4 persamaan garis, gradien dan hubungan garis, sudut dua garis, determinan garis lurus, garis sejajar dan tegak lurus, translasi garis lurus, titik berat segitiga, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, Penalaran Matematika, ujian sekolah SMA

CAPTION TIKTOK / REELS
Full maraton 35 soal Persamaan Garis lengkap dengan kuis 12 detik dan pembahasan! Pilih nomor favoritmu lewat timestamp di deskripsi. #PersamaanGaris #TKAMatematikaSMA #UTBKSNBT

ASET
kompilasi-latihan-soal-4-no-01-35.mp4
thumbnail-kompilasi-latihan-soal-4-no-01-35-youtube.png

RUJUKAN PENAMAAN UJIAN
https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/?jenis=mata-pelajaran-wajib&mapel=matematika
https://www.snpmb.id/utbk-snbt/informasi-umum
"""

VO_TXT = """Siap maraton tiga puluh lima soal Persamaan Garis bareng aku?
Kita bahas tuntas dari gradien, sudut, determinan, jarak titik, sampai translasi dan geometri koordinat.
Setiap soal ada kuis dua belas detik buat kamu coba dulu. Mau langsung lompat ke nomor tertentu? Cek timestamp di deskripsi.
"""


def main() -> None:
    (HOME / "audio").mkdir(parents=True, exist_ok=True)
    (HOME / "stills_intro").mkdir(parents=True, exist_ok=True)
    (HOME / "stills_frames").mkdir(parents=True, exist_ok=True)

    segments = []
    for num, title, label, focus, batch in ITEMS:
        bname, theme, brange = BATCHES[batch]
        full_title = f"Soal {num:02d} — {title}"
        for bad in ("=", ";", "#", "\\"):
            assert bad not in full_title, f"Forbidden ffmetadata char {bad} in {full_title}"
        segments.append({
            "clip": f"latihan-04-soal-{num:02d}",
            "number": f"{num:02d}",
            "title": full_title,
            "label": label,
            "focus": focus,
            "batch": batch,
            "batchName": bname,
            "batchRange": brange,
            "theme": theme,
        })

    # Verify SEO title constraints
    titles = [line[3:] for line in METADATA_TXT.splitlines() if line.startswith(("1. ", "2. ", "3. "))]
    for t in titles:
        assert len(t) <= 100, f"SEO title > 100 chars: {t}"
        assert "<" not in t and ">" not in t, f"Bad char in SEO title: {t}"

    (HOME / "segments.json").write_text(json.dumps(segments, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HOME / "theme.css").write_text(THEME_CSS, encoding="utf-8")
    (HOME / "intro.html").write_text(INTRO_HTML, encoding="utf-8")
    (HOME / "intro.js").write_text(INTRO_JS, encoding="utf-8")
    (HOME / "thumb-youtube.html").write_text(THUMB_HTML, encoding="utf-8")
    (HOME / "frames.html").write_text(FRAMES_HTML, encoding="utf-8")
    (HOME / "metadata.txt").write_text(METADATA_TXT, encoding="utf-8")
    (HOME / "audio" / "vo.txt").write_text(VO_TXT, encoding="utf-8")

    print(f"OK scaffolded {HOME.relative_to(ROOT)} ({len(segments)} segments, {len(titles)} SEO titles verified)")


if __name__ == "__main__":
    main()
