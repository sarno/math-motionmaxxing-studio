#!/usr/bin/env python3
"""Scaffold kompilasi landscape Bab 5 Contoh Soal & Pembahasan 3 (No. 17-23)
dengan tema Obsidian Blueprint — Signal Amber & Electric Lime (serasi dengan klip No. 17-23).
"""
from __future__ import annotations

import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "chapters" / "bab-05-persamaan-kuadrat" / "kompilasi-contoh-soal-3-no-17-23"
PY = ROOT / ".venv" / "Scripts" / "python.exe"
FPS = 30

# (nomor, judul chapter, label sidebar, fokus)
SEGS = [
    ("17", "Soal 17 — Susun PK baru dari dua akar", "Susun dari dua akar", "Pakai pola x² − (jumlah)x + (kali) = 0. Minus dulu, baru plus."),
    ("18", "Soal 18 — PK baru pecahan α/β dan β/α", "Akar α/β dan β/α", "Ubah jadi jumlah dan kali akar. Jangan pakai rumus ABC."),
    ("19", "Soal 19 — PK baru variabel t berparameter a", "Variabel t & param a", "Hitung t₁ dan t₂ dalam a, lalu hati-hati sebar tanda minus."),
    ("20", "Soal 20 — Akar digeser +2 pakai trik invers", "Akar digeser (α + 2)", "Balikkan jadi x − 2, langsung substitusi tanpa pecahan."),
    ("21", "Soal 21 — Akar 2x − 2 dengan invers 2 langkah", "Invers 2x − 2", "Ganti x jadi (y + 2)/2 lalu kalikan 4 biar bebas pecahan."),
    ("22", "Soal 22 — Akar tiga kali lipat (×1, ×3, ×9)", "Akar 3 kali lipat", "Substitusi x/3 lalu kali 9. Koefisien dikali 1, k, k²."),
    ("23", "Soal 23 — Pecah (p + q) biar akar simpel", "Pecah (p + q) + p + 1", "Substitusi p + q = −2 dulu agar menyusut jadi p\u00a0−\u00a01 & q\u00a0−\u00a01."),
]

VO = """Susun persamaan kuadrat baru dari dua akar, pecahan simetris, sampai bentuk yang kelihatan ribet? Aslinya simpel kalau tahu jurus invers.
Kita bahas tujuh contoh soal Bab Lima Bagian Tiga, lengkap dari pola dasar sampai trik pecah pe tambah ki.
Coba jawab dulu tiap soalnya. Mau lompat ke nomor tertentu? Pakai timestamp di deskripsi.
"""

THEME_CSS = """@font-face {
  font-family: "Inter";
  src: url("assets/fonts/InterVariable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: block;
}
* { box-sizing: border-box; }
body { margin: 0; color: #f8fafc; font-family: Inter, system-ui, sans-serif; }
#main {
  width: 1920px; height: 1080px; position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 14% 16%, #3b2708 0%, transparent 50%),
    radial-gradient(ellipse at 88% 86%, #182e10 0%, transparent 54%),
    #0a0c11;
}
/* Diagonal blueprint hatch matching Contoh Soal 3 vertical clips */
.bg-hatch {
  position: absolute; inset: 0; pointer-events: none;
  background-image: repeating-linear-gradient(
    -45deg,
    rgba(251, 191, 36, 0.045) 0px,
    rgba(251, 191, 36, 0.045) 2px,
    transparent 2px,
    transparent 34px
  );
}

/* Intro scene */
.copy { position: absolute; inset: 112px auto auto 104px; width: 1160px; z-index: 2; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 14px;
  padding: 12px 24px; border: 2px solid #fbbf24; border-radius: 8px;
  background: #2f2209; color: #fbbf24; font-size: 31px; font-weight: 840; letter-spacing: .05em;
}
.eyebrow-sq { width: 14px; height: 14px; background: #a3e635; transform: rotate(45deg); display: inline-block; }
h1 { margin: 30px 0 12px; font-size: 102px; font-weight: 900; line-height: 1.02; letter-spacing: -3.8px; color: #f8fafc; }
.summary { margin: 0; color: #a3e635; font-size: 46px; font-weight: 760; }
.topics { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 44px 0 0; padding: 0; list-style: none; }
.topic {
  padding: 22px 20px; background: #141822;
  border: 2px solid #333c4f; border-bottom: 6px solid #fbbf24; border-radius: 18px;
  box-shadow: 0 14px 34px rgba(0,0,0,0.40);
}
.topic strong { display: block; font-size: 32px; line-height: 1.16; color: #f8fafc; }
.topic span { display: block; margin-top: 12px; color: #a3e635; font-size: 27px; font-weight: 780; }
.hint {
  margin-top: 38px; border-left: 6px solid #a3e635; padding: 4px 0 4px 22px;
  color: #cbd5e1; font-size: 34px; font-weight: 660;
}
.presenter {
  position: absolute; right: 40px; bottom: 0; width: 650px; height: 910px;
  object-fit: contain; object-position: center bottom; z-index: 1;
}
#captions { position: absolute; z-index: 4; left: 104px; bottom: 92px; width: 1130px; height: 96px; }
.cap-clip { position: absolute; inset: 0 auto auto 0; display: flex; align-items: center; }
.cap-clip > div {
  display: inline-block; padding: 14px 26px;
  border: 2px solid #a3e635; border-radius: 16px;
  background: rgba(13, 16, 23, 0.96); font-size: 42px; font-weight: 760;
  color: #f8fafc; box-shadow: 0 12px 28px rgba(0,0,0,0.48);
}
.cap-clip span { display: inline-block; }
#voice {
  position: absolute; right: 96px; bottom: 62px; z-index: 5;
  padding: 14px 22px; border-radius: 12px;
  background: #141822; border: 2px solid #fbbf24;
  display: flex; align-items: center; gap: 9px;
}
#voice i { width: 7px; height: 32px; border-radius: 3px; background: #a3e635; transform-origin: center bottom; }
.progress {
  position: absolute; z-index: 6; left: 104px; bottom: 48px; width: 1130px; height: 8px;
  border-radius: 4px; background: rgba(255,255,255,0.14); overflow: hidden;
}
#progress-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #fbbf24, #a3e635); transform-origin: left center; }

/* Framing side panels (for 608x1080 portrait clip centered at x=656) */
.frames #main::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(90deg, #0b0e14 0 656px, transparent 656px 1264px, #0b0e14 1264px 100%);
  opacity: .52;
}
.clip-slot {
  position: absolute; inset: 0 auto 0 656px; width: 608px;
  background: #0a0c11; box-shadow: 0 0 0 3px #a3e635; z-index: 1;
}
aside { position: absolute; width: 552px; z-index: 2; }
.context { top: 88px; left: 50px; }
.context .eyebrow {
  margin: 0; padding: 0 0 20px; border: 0; border-bottom: 3px solid #fbbf24;
  border-radius: 0; background: none; color: #fbbf24; font-size: 27px; letter-spacing: .05em;
}
.current { position: absolute; width: 100%; top: 108px; }
.section {
  display: inline-block; margin: 0 0 24px; padding: 11px 22px;
  background: #a3e635; color: #0b1206; font-size: 38px; font-weight: 890; border-radius: 10px;
}
.current h1 {
  margin: 0 0 32px; font-size: 60px; font-weight: 870; line-height: 1.08; letter-spacing: -.035em;
  color: #f8fafc;
}
.focus {
  margin: 0; padding: 26px 28px;
  border: 2px solid #333c4f; border-right: 8px solid #fbbf24;
  border-radius: 18px; background: #141822; color: #e2e8f0;
  font-size: 38px; font-weight: 660; line-height: 1.36;
  box-shadow: 0 16px 38px rgba(0,0,0,0.42);
}
.chapters { top: 68px; right: 50px; }
.chapters h2 {
  margin: 0 0 20px; font-size: 42px; font-weight: 870; letter-spacing: -.035em;
  color: #f8fafc; border-bottom: 3px solid #333c4f; padding-bottom: 14px;
}
.chapters ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 15px; }
.chapters li {
  position: relative; display: grid; grid-template-columns: 68px 1fr; gap: 14px; align-items: center;
  height: 100px; padding: 0 20px;
  border: 2px solid #333c4f; border-radius: 14px; background: #12161f;
}
.chapters b, .chapters span { position: relative; z-index: 1; }
.chapters b {
  display: grid; place-items: center; width: 54px; height: 54px; border-radius: 12px;
  background: #2f2209; border: 2px solid #fbbf24; color: #fbbf24; font-size: 30px; font-weight: 900;
}
.chapters span { font-size: 32px; font-weight: 770; line-height: 1.15; color: #f8fafc; }
.chapters .active {
  position: absolute; inset: -3px; border: 4px solid #a3e635; border-radius: 14px;
  background: linear-gradient(135deg, #1b2a10, #161d14);
  box-shadow: 0 10px 26px rgba(163,230,53,0.18);
}

/* YouTube 16:9 thumbnail */
.thumb #main { width: 1280px; height: 720px; }
.thumb .copy { inset: 66px auto auto 64px; width: 740px; }
.thumb .eyebrow { font-size: 26px; padding: 10px 20px; }
.thumb h1 { font-size: 92px; margin: 26px 0 12px; letter-spacing: -3.2px; }
.thumb .summary { font-size: 42px; color: #a3e635; }
.thumb .badges { display: flex; gap: 16px; margin-top: 34px; }
.thumb .badges b {
  padding: 14px 24px; border-radius: 12px;
  background: #141822; border: 2px solid #fbbf24; color: #f8fafc; font-size: 33px; font-weight: 820;
}
.thumb .presenter { right: 18px; width: 470px; height: 690px; }
"""

INTRO_JS = """'use strict';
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
"""

FRAMES_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Persamaan Kuadrat Baru · Soal 17–23</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="frames">
  <main id="main" data-width="1920" data-height="1080" data-duration="7">
    <div class="bg-hatch"></div>
    <div class="clip-slot" aria-hidden="true"></div>
    <aside class="context" aria-label="Topik yang sedang dibahas">
      <p class="eyebrow">BAB 5 · PERSAMAAN KUADRAT BARU</p>
    </aside>
    <aside class="chapters">
      <h2>Urutan pembahasan</h2>
      <ol></ol>
    </aside>
    <template id="panel-template">
      <section class="current"><p class="section"></p><h1></h1><p class="focus"></p></section>
    </template>
    <template id="row-template"><li><b></b><span></span><div class="active" aria-hidden="true"></div></li></template>
  </main>
  <script src="assets/gsap.min.js"></script>
  <script src="assets/motion.js"></script>
  <script src="lesson-data.js"></script>
  <script>
    const segments = window.SEGMENTS;
    const fps = 30;
    const M = Motion.film({ fps, duration: segments.length, width: 1920, height: 1080 });
    const context = document.querySelector('.context');
    const nav = document.querySelector('ol');
    const panelTemplate = document.querySelector('#panel-template');
    const rowTemplate = document.querySelector('#row-template');
    segments.forEach((segment, i) => {
      const panel = panelTemplate.content.firstElementChild.cloneNode(true);
      panel.querySelector('.section').textContent = 'SOAL ' + segment.number;
      panel.querySelector('h1').textContent = segment.label;
      panel.querySelector('.focus').textContent = segment.focus;
      context.append(panel);
      const row = rowTemplate.content.firstElementChild.cloneNode(true);
      row.querySelector('b').textContent = segment.number;
      row.querySelector('span').textContent = segment.label;
      nav.append(row);
      M.show(panel, i * fps, (i + 1) * fps);
      M.show(row.querySelector('.active'), i * fps, (i + 1) * fps);
    });
    window.__ready = document.fonts.ready;
  </script>
</body>
</html>
"""

THUMB_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Thumbnail — Full Materi Persamaan Kuadrat Baru</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="thumb">
  <main id="main" data-width="1280" data-height="720">
    <div class="bg-hatch"></div>
    <section class="copy">
      <div class="eyebrow"><span class="eyebrow-sq"></span>FULL MATERI · BAB 5 · BAG. 3</div>
      <h1>Persamaan<br>Kuadrat Baru</h1>
      <p class="summary">Soal 17–23 + Trik Invers</p>
      <div class="badges"><b>Kuis 12 Detik</b><b>TKA · UTBK</b></div>
    </section>
    <img class="presenter" src="assets/presenter.png" alt="">
  </main>
  <script>window.__ready = document.fonts.ready;</script>
</body>
</html>
"""

TITLES = [
    "Persamaan Kuadrat Baru: 7 Contoh Soal & Trik Invers | Latihan TKA Matematika SMA",
    "Susun PK Baru dari Akar, Pecahan α/β, dan Trik Invers (17–23) | Latihan UTBK-SNBT",
    "Cara Cepat Menyusun Persamaan Kuadrat Baru (Soal 17–23) | Latihan Ujian Sekolah SMA",
]

METADATA = """OPSI JUDUL YOUTUBE
1. {t1}
2. {t2}
3. {t3}

DESKRIPSI YOUTUBE
Latihan menyusun persamaan kuadrat baru dari dua akar, bentuk pecahan simetris, parameter, hingga trik invers dan penyederhanaan akar untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Keterampilan manipulasi aljabar dan transformasi variabel ini juga membantu mempercepat pengerjaan soal Pengetahuan Kuantitatif pada UTBK-SNBT.

Bahas 7 soal berurutan dari CONTOH SOAL & PEMBAHASAN - 3: pola dasar jumlah dan hasil kali akar, akar pecahan α/β dan β/α, persamaan kuadrat baru dalam variabel t berparameter a, trik invers akar digeser dan akar linear 2x − 2, pola skala ×1 ×3 ×9 untuk akar tiga kali lipat, sampai trik pecah (p + q) supaya tidak ekspansi panjang. Coba jawab dulu selama hitung mundur 12 detik di tiap soal sebelum lihat pembahasannya, termasuk koreksi satu salah tulis variabel di buku sumber.

TIMESTAMP
{timestamps}

Sumber: Big Book Matematika SMA, Bab 5 Persamaan Kuadrat, CONTOH SOAL & PEMBAHASAN - 3, nomor 17–23, halaman cetak 101–106. Ini materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

#PersamaanKuadrat #PersamaanKuadratBaru #TKAMatematikaSMA #UTBKSNBT #UjianSekolahSMA

TAG YOUTUBE
persamaan kuadrat baru, menyusun persamaan kuadrat baru, trik invers persamaan kuadrat, akar alfa per beta, akar tiga kali lipat, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, ujian sekolah SMA

CAPTION TIKTOK / REELS
7 soal persamaan kuadrat baru dalam satu video! Mulai dari pola dasar sampai trik invers dan pecah (p + q) biar anti-ribet. #PersamaanKuadrat #PersamaanKuadratBaru #TKAMatematikaSMA

ASET
kompilasi-contoh-soal-3-no-17-23.mp4
thumbnail-kompilasi-contoh-soal-3-no-17-23-youtube.png

RUJUKAN PENAMAAN UJIAN
https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/
https://www.snpmb.id/utbk-snbt/informasi-umum
"""


def ensure_assets(home: Path) -> None:
    assets = home / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    pairs = [
        (ROOT / "runtime" / "vendor" / "gsap.min.js", assets / "gsap.min.js"),
        (ROOT / "runtime" / "motion.js", assets / "motion.js"),
        (ROOT / "runtime" / "fonts" / "InterVariable.woff2", assets / "fonts" / "InterVariable.woff2"),
        (ROOT / "assets" / "presenter.png", assets / "presenter.png"),
    ]
    for src, dst in pairs:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            try:
                if os.path.samefile(src, dst):
                    continue
            except OSError:
                pass
            dst.unlink()
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)


def build_caption_chunks(lines: list[dict], words: list[dict], duration: float, limit: int = 6) -> list[dict]:
    chunks: list[dict] = []
    cid = 0
    for ln in lines:
        tokens = [w for w in words if ln["start"] <= w["start"] < ln["end"] + 0.002]
        grp: list[dict] = []
        for idx, w in enumerate(tokens):
            grp.append(w)
            if len(grp) >= limit or re.search(r"[!?.,]$", w["word"]) or idx == len(tokens) - 1:
                g_start = grp[0]["start"]
                nxt = tokens[idx + 1]["start"] if idx + 1 < len(tokens) else duration
                g_end = min(nxt, w["end"] + 0.42)
                g_end = max(g_start + 0.1, g_end)
                chunks.append({"id": cid, "start": round(g_start, 6), "end": round(g_end, 6), "words": grp})
                cid += 1
                grp = []
    return chunks


def main() -> None:
    import html as html_lib

    for t in TITLES:
        assert len(t) <= 100, (len(t), t)
        assert "<" not in t and ">" not in t
    assert "<" not in METADATA and ">" not in METADATA
    HOME.mkdir(parents=True, exist_ok=True)
    (HOME / "audio").mkdir(parents=True, exist_ok=True)
    ensure_assets(HOME)

    vo_txt = HOME / "audio" / "vo.txt"
    vo_mp3 = HOME / "audio" / "vo.mp3"
    vo_txt.write_text(VO, encoding="utf-8")
    if "--skip-audio" not in sys.argv or not vo_mp3.exists():
        subprocess.run([
            str(PY), "scripts/edge_vo.py",
            "--script", str(vo_txt),
            "--out", str(vo_mp3),
            "--presenter", "presenter.png",
            "--rate=+4%", "--pitch=+0Hz", "--pause", "0.45",
        ], cwd=ROOT, check=True)

    lines = json.loads((HOME / "audio" / "vo.lines.json").read_text(encoding="utf-8"))
    words = json.loads((HOME / "audio" / "vo.words.json").read_text(encoding="utf-8"))
    est = [w for w in words if w.get("est")]
    if est:
        raise RuntimeError(f"Found {len(est)} estimated word timings in intro!")

    frames = math.ceil((lines[-1]["end"] + 1.0) * FPS)
    duration = frames / FPS

    # Normalize intro audio to -14 LUFS, 48 kHz stereo WAV matching exact duration
    norm_wav = HOME / "audio" / "vo_norm.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(vo_mp3),
        "-af", f"pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad=pad_dur=2,atrim=0:{duration:.6f}",
        str(norm_wav),
    ], check=True)

    captions = build_caption_chunks(lines, words, duration, limit=6)
    timing = {"voice": "id-ID-GadisNeural", "frames": frames, "duration": duration, "lines": lines, "words": words, "captions": captions}
    (HOME / "audio" / "timing.js").write_text(
        "window.INTRO_TIMING = " + json.dumps(timing, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )

    cap_html = "".join(
        f'<div id="cap-{c["id"]}" class="clip cap-clip" data-start="{c["start"]:.6f}" data-duration="{(c["end"] - c["start"]):.6f}" data-track-index="3" data-track-kind="captions"><div>'
        + " ".join(f'<span id="w-{c["id"]}-{j}">{html_lib.escape(w["word"])}</span>' for j, w in enumerate(c["words"]))
        + "</div></div>"
        for c in captions
    )

    index_html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Intro — Full Materi Persamaan Kuadrat Baru</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="intro">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-hatch" data-layout-ignore></div>
    <section class="copy" aria-labelledby="title">
      <div class="eyebrow"><span class="eyebrow-sq"></span>Full Materi · Bab 5 · Bagian 3</div>
      <h1 id="title">Persamaan Kuadrat Baru</h1>
      <p class="summary">Trik invers, skala akar, dan 7 contoh soal</p>
      <ul class="topics">
        <li class="topic"><strong>Pola dasar PK baru</strong><span>Soal 17</span></li>
        <li class="topic"><strong>Pecahan &amp; parameter</strong><span>Soal 18–19</span></li>
        <li class="topic"><strong>Invers &amp; skala akar</strong><span>Soal 20–22</span></li>
        <li class="topic"><strong>Trik pecah (p+q)</strong><span>Soal 23</span></li>
      </ul>
      <p class="hint">Pilih nomor soal lewat timestamp di deskripsi.</p>
    </section>
    <div id="captions" aria-hidden="true">{cap_html}</div>
    <div id="voice" aria-hidden="true"><i></i><i></i><i></i></div>
    <img class="presenter" src="assets/presenter.png" alt="">
    <div class="progress" aria-hidden="true"><div id="progress-fill"></div></div>
    <audio id="voiceover" class="clip" src="audio/vo_norm.wav" data-start="0" data-duration="{duration:.6f}" data-track-index="4" data-volume="1"></audio>
  </main>
  <script src="assets/gsap.min.js"></script>
  <script src="assets/motion.js"></script>
  <script src="audio/timing.js"></script>
  <script src="intro.js"></script>
</body>
</html>
"""
    (HOME / "index.html").write_text(index_html, encoding="utf-8")
    (HOME / "theme.css").write_text(THEME_CSS, encoding="utf-8")
    (HOME / "intro.js").write_text(INTRO_JS, encoding="utf-8")
    (HOME / "frames.html").write_text(FRAMES_HTML, encoding="utf-8")
    (HOME / "thumb-youtube.html").write_text(THUMB_HTML, encoding="utf-8")

    segments = [
        {"clip": f"contoh-soal-{n}", "title": title, "label": label, "focus": focus, "number": n}
        for n, title, label, focus in SEGS
    ]
    (HOME / "segments.json").write_text(json.dumps(segments, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HOME / "lesson-data.js").write_text("window.SEGMENTS = " + json.dumps(segments, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    (HOME / "metadata.txt").write_text(
        METADATA.format(t1=TITLES[0], t2=TITLES[1], t3=TITLES[2], timestamps="{timestamps}"),
        encoding="utf-8",
    )
    print(f"scaffold ok; intro frames={frames} ({duration:.3f}s), captions={len(captions)}")


if __name__ == "__main__":
    main()
