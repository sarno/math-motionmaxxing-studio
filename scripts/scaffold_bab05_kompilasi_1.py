#!/usr/bin/env python3
"""Scaffold kompilasi landscape Bab 5 Contoh Soal & Pembahasan 1 (No. 1-11): intro, frame panel, timing, metadata."""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "chapters" / "bab-05-persamaan-kuadrat" / "kompilasi-contoh-soal-1-no-01-11"
REF = ROOT / "chapters" / "bab-04-persamaan-garis" / "kompilasi-gradien-dan-contoh-soal-01-07"
PY = ROOT / ".venv" / "Scripts" / "python.exe"

# (nomor, judul chapter, label sidebar, fokus)
SEGS = [
    ("01", "Soal 01 — Koefisien dan akar lain", "Koefisien & akar lain", "Masukkan akar yang diketahui, lalu pakai hasil kali akar."),
    ("02", "Soal 02 — Akar tunggal a + b", "Akar tunggal a + b", "Akar kembar berarti bentuk kuadrat sempurna."),
    ("03", "Soal 03 — Pecahan bersusun tak hingga", "Pecahan bersusun", "Misalkan bagian yang berulang sebagai x."),
    ("04", "Soal 04 — Selisih kuadrat akar", "Selisih kuadrat akar", "Ubah ke jumlah dan hasil kali akar."),
    ("05", "Soal 05 — Akar saling berkebalikan", "Akar berkebalikan", "Berkebalikan berarti hasil kali akar sama dengan satu."),
    ("06", "Soal 06 — Akar p+1 dan p-1", "Akar p+1 dan p−1", "Jumlahkan akar agar +1 dan −1 saling hilang."),
    ("07", "Soal 07 — Syarat x1 + 2x2", "Syarat x₁ + 2x₂", "Kurangkan syarat dengan rumus jumlah akar."),
    ("08", "Soal 08 — Jumlah kuadrat akar", "Jumlah kuadrat akar", "Pakai S kuadrat dikurangi 2P."),
    ("09", "Soal 09 — Trik pangkat lima akar", "Trik α⁵ + β⁵", "Pakai hubungan rekurensi, bukan mengurai pangkat."),
    ("10", "Soal 10 — Substitusi paket akar", "Substitusi paket", "Ganti paket α² − α dengan satu angka."),
    ("11", "Soal 11 — Soal cerita luas jalan kolam", "Soal cerita kolam", "Ubah cerita jadi persamaan kuadrat."),
]

VO = """Persamaan kuadrat bikin pusing? Tenang, akarnya bisa ditaklukkan pakai trik.
Kita bahas sebelas contoh soal Bab Lima, dari cari koefisien sampai soal cerita kolam.
Coba jawab dulu tiap soalnya. Mau lompat ke nomor tertentu? Pakai timestamp di deskripsi.
"""

INTRO_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Intro — Full Materi</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="intro">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080">
    <section class="copy" aria-labelledby="title">
      <div class="eyebrow">Full Materi · Bab 5</div>
      <h1 id="title">Persamaan Kuadrat</h1>
      <p class="summary">Bentuk umum, akar, dan 11 contoh soal</p>
      <ul class="topics">
        <li class="topic"><strong>Koefisien &amp; akar</strong><span>Soal 1–4</span></li>
        <li class="topic"><strong>Jumlah &amp; hasil kali akar</strong><span>Soal 5–8</span></li>
        <li class="topic"><strong>Trik akar &amp; cerita</strong><span>Soal 9–11</span></li>
      </ul>
      <p class="hint">Pilih nomor soal lewat timestamp di deskripsi.</p>
    </section>
    <div id="captions" aria-hidden="true"></div>
    <div id="voice" aria-hidden="true"><i></i><i></i><i></i></div>
    <img class="presenter" src="../../../assets/presenter.png" alt="">
  </main>
  <script src="../../../runtime/vendor/gsap.min.js"></script>
  <script src="../../../runtime/motion.js"></script>
  <script src="audio/timing.js"></script>
  <script src="intro.js"></script>
</body>
</html>
"""

THEME_CSS = """* { box-sizing: border-box; }
body { margin: 0; color: #f6f8fc; font-family: Inter, system-ui, sans-serif; }
#main {
  width: 1920px; height: 1080px; position: relative; overflow: hidden;
  background: radial-gradient(ellipse at 83% 38%, #245457 0%, transparent 47%),
    radial-gradient(ellipse at 12% 100%, #2a2531 0%, transparent 53%), #0b0f18;
}
#main::before {
  content: ""; position: absolute; inset: 0;
  background-image: linear-gradient(#78e5cf0c 1px, transparent 1px), linear-gradient(90deg, #78e5cf0c 1px, transparent 1px);
  background-size: 56px 56px;
}
.copy { position: absolute; inset: 126px auto auto 108px; width: 1144px; z-index: 1; }
.eyebrow { display: inline-block; padding: 13px 24px; border: 2px solid #4e9d93; border-radius: 99px; background: #163135; color: #86efdb; font-size: 34px; font-weight: 750; }
h1 { margin: 36px 0 12px; font-size: 112px; line-height: 1.02; letter-spacing: -4px; }
.summary { margin: 0; color: #ffdd86; font-size: 52px; font-weight: 700; }
.topics { display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 18px; margin: 48px 0 0; padding: 0; list-style: none; }
.topic { padding: 22px 24px; background: #171d29; border: 2px solid #36475c; border-radius: 24px; }
.topic strong { display: block; font-size: 40px; line-height: 1.1; }
.topic span { display: block; margin-top: 14px; color: #86efdb; font-size: 32px; }
.hint { margin-top: 40px; border-left: 6px solid #86efdb; padding-left: 20px; color: #e0e8f1; font-size: 34px; }
.presenter { position: absolute; right: 42px; bottom: 0; width: 660px; height: 918px; object-fit: contain; object-position: center bottom; }
#captions { position: absolute; z-index: 2; left: 108px; bottom: 98px; width: 1120px; height: 94px; }
.caption { position: absolute; inset: 0 auto auto 0; display: inline-block; padding: 14px 24px; border: 2px solid #35485c; border-radius: 18px; background: #131c29; font-size: 43px; font-weight: 730; }
#voice { position: absolute; right: 96px; bottom: 62px; padding: 14px 20px; border-radius: 32px; background: #183239; border: 2px solid #5da49e; display: flex; align-items: center; gap: 8px; }
#voice i { width: 7px; height: 31px; border-radius: 5px; background: #86efdb; }

/* panel samping kompilasi */
.frames #main::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, #0d1a20 0 656px, transparent 656px 1264px, #0d1a20 1264px 100%); opacity: .55; }
.clip { position: absolute; inset: 0 auto 0 656px; width: 608px; background: #0b1420; box-shadow: 0 0 0 3px #4e9d93; z-index: 1; }
aside { position: absolute; width: 550px; z-index: 2; }
.context { top: 100px; left: 48px; }
.context .eyebrow { margin: 0; padding: 0 0 22px; border: 0; border-bottom: 3px solid #4e9d93; border-radius: 0; background: none; font-size: 32px; letter-spacing: .06em; }
.current { position: absolute; width: 100%; top: 110px; }
.section { display: inline-block; margin: 0 0 24px; padding: 10px 20px; background: #ffdd86; color: #172241; font-size: 39px; font-weight: 810; border-radius: 10px; }
.current h1 { margin: 0 0 35px; font-size: 68px; font-weight: 820; line-height: 1.05; letter-spacing: -.04em; }
.focus { margin: 0; padding: 24px; border: 2px solid #36475c; border-radius: 18px; background: #171d29; color: #e4eaff; font-size: 38px; line-height: 1.34; }
.chapters { top: 48px; right: 53px; }
.chapters h2 { margin: 0 0 20px; font-size: 44px; letter-spacing: -.035em; }
.chapters ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; }
.chapters li { position: relative; display: grid; grid-template-columns: 60px 1fr; gap: 12px; align-items: center; height: 72px; padding: 0 14px; border: 2px solid #36475c; border-radius: 14px; background: #131c29; }
.chapters b, .chapters span { position: relative; z-index: 1; }
.chapters b { color: #86efdb; font-size: 34px; }
.chapters span { font-size: 29px; font-weight: 690; line-height: 1.1; white-space: nowrap; }
.chapters .active { position: absolute; inset: -2px; border: 3px solid #ffdd86; border-radius: 14px; background: #1d4a4c; }

/* thumbnail */
.thumb #main { width: 1280px; height: 720px; }
.thumb .copy { inset: 70px auto auto 64px; width: 740px; }
.thumb .eyebrow { font-size: 28px; padding: 10px 20px; }
.thumb h1 { font-size: 104px; margin: 26px 0 10px; }
.thumb .summary { font-size: 46px; }
.thumb .badges { display: flex; gap: 14px; margin-top: 34px; }
.thumb .badges b { padding: 14px 22px; border-radius: 14px; background: #171d29; border: 2px solid #4e9d93; font-size: 36px; }
.thumb .presenter { right: 16px; width: 470px; height: 690px; }
"""

FRAMES_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Persamaan Kuadrat · Soal 1–11</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="frames">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-duration="12">
    <div class="clip" aria-hidden="true"></div>
    <aside class="context" aria-label="Topik yang sedang dibahas">
      <p class="eyebrow">BAB 5 · PERSAMAAN KUADRAT</p>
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
  <script src="../../../runtime/vendor/gsap.min.js"></script>
  <script src="../../../runtime/motion.js"></script>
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
  </script>
</body>
</html>
"""

THUMB_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Thumbnail — Full Materi Persamaan Kuadrat</title>
  <link rel="stylesheet" href="../../../runtime/fonts.css">
  <link rel="stylesheet" href="theme.css">
</head>
<body class="thumb">
  <main id="main" data-composition-id="main" data-width="1280" data-height="720">
    <section class="copy">
      <div class="eyebrow">FULL MATERI · BAB 5</div>
      <h1>Persamaan<br>Kuadrat</h1>
      <p class="summary">Soal 1–11 + Trik Akar</p>
      <div class="badges"><b>Kuis 12 Detik</b><b>TKA · UTBK</b></div>
    </section>
    <img class="presenter" src="../../../assets/presenter.png" alt="">
  </main>
</body>
</html>
"""

TITLES = [
    "Persamaan Kuadrat: 11 Contoh Soal Akar dan Koefisien | Latihan TKA Matematika SMA",
    "Jumlah dan Hasil Kali Akar Persamaan Kuadrat, Soal 1–11 | Latihan UTBK-SNBT",
    "Bentuk Umum dan Akar Persamaan Kuadrat Lengkap | Latihan Ujian Sekolah SMA",
]

METADATA = """OPSI JUDUL YOUTUBE
1. {t1}
2. {t2}
3. {t3}

DESKRIPSI YOUTUBE
Latihan mencari koefisien, akar, serta jumlah dan hasil kali akar persamaan kuadrat untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Manipulasi aljabar pada akar-akar ini juga melatih Pengetahuan Kuantitatif di UTBK-SNBT.

Bahas 11 soal berurutan: cari nilai a dan akar lain, akar kembar, pecahan bersusun, selisih dan jumlah kuadrat akar, akar berkebalikan, syarat x1 + 2x2, trik pangkat lima, substitusi paket, sampai soal cerita luas jalan kolam. Coba jawab dulu selama hitung mundur sebelum lihat pembahasannya.

TIMESTAMP
{timestamps}

Sumber: Big Book Matematika SMA, Bab 5 Persamaan Kuadrat, CONTOH SOAL & PEMBAHASAN - 1, nomor 1–11, halaman cetak 91–97. Ini materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

#PersamaanKuadrat #TKAMatematikaSMA #UTBKSNBT #UjianSekolahSMA

TAG YOUTUBE
persamaan kuadrat, akar persamaan kuadrat, jumlah dan hasil kali akar, bentuk umum persamaan kuadrat, soal persamaan kuadrat, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, ujian sekolah SMA

CAPTION TIKTOK / REELS
11 soal persamaan kuadrat dalam satu video. Coba jawab dulu, lalu lompat ke nomor favoritmu lewat timestamp. #PersamaanKuadrat #TKAMatematikaSMA

ASET
kompilasi-contoh-soal-1-no-01-11.mp4
thumbnail-kompilasi-contoh-soal-1-no-01-11-youtube.png

RUJUKAN PENAMAAN UJIAN
https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/
https://www.snpmb.id/utbk-snbt/informasi-umum
"""


def main() -> None:
    for t in TITLES:
        assert len(t) <= 100, (len(t), t)
    (HOME / "audio").mkdir(parents=True, exist_ok=True)
    (HOME / "audio" / "vo.txt").write_text(VO, encoding="utf-8")
    if "--skip-audio" not in sys.argv:
        subprocess.run([str(PY), "scripts/edge_vo.py", "--script", str(HOME / "audio" / "vo.txt"),
                        "--out", str(HOME / "audio" / "vo.mp3"), "--presenter", "presenter.png",
                        "--rate=+4%", "--pitch=+0Hz", "--pause", "0.45"], cwd=ROOT, check=True)
    lines = json.loads((HOME / "audio" / "vo.lines.json").read_text(encoding="utf-8"))
    words = json.loads((HOME / "audio" / "vo.words.json").read_text(encoding="utf-8"))
    frames = math.ceil((lines[-1]["end"] + 1.0) * 30)
    timing = {"voice": "id-ID-GadisNeural", "frames": frames, "lines": lines, "words": words}
    (HOME / "audio" / "timing.js").write_text("window.INTRO_TIMING = " + json.dumps(timing, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    shutil.copy2(REF / "intro.js", HOME / "intro.js")
    shutil.copy2(REF / "build.py", HOME / "build.py")
    (HOME / "intro.html").write_text(INTRO_HTML, encoding="utf-8")
    (HOME / "theme.css").write_text(THEME_CSS, encoding="utf-8")
    (HOME / "frames.html").write_text(FRAMES_HTML, encoding="utf-8")
    (HOME / "thumb-youtube.html").write_text(THUMB_HTML, encoding="utf-8")
    segments = [{"clip": f"contoh-soal-{n}", "title": title, "label": label, "focus": focus, "number": n}
                for n, title, label, focus in SEGS]
    (HOME / "segments.json").write_text(json.dumps(segments, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HOME / "lesson-data.js").write_text("window.SEGMENTS = " + json.dumps(segments, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    (HOME / "metadata.txt").write_text(METADATA.format(t1=TITLES[0], t2=TITLES[1], t3=TITLES[2], timestamps="{timestamps}"), encoding="utf-8")
    print("scaffold ok; intro frames", frames, f"({frames/30:.1f}s)")


if __name__ == "__main__":
    main()
