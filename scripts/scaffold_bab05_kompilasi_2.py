#!/usr/bin/env python3
"""Scaffold kompilasi landscape Bab 5 Contoh Soal & Pembahasan 2 (No. 12-16)
dengan tema Royal Orchid / Amethyst Violet & Apricot Coral (serasi dengan klip No. 12-16).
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
HOME = ROOT / "chapters" / "bab-05-persamaan-kuadrat" / "kompilasi-contoh-soal-2-no-12-16"
PY = ROOT / ".venv" / "Scripts" / "python.exe"
FPS = 30

# (nomor, judul chapter, label sidebar, fokus)
SEGS = [
    ("12", "Soal 12 — Akar kembar cari nilai p", "Akar kembar (D\u00a0=\u00a00)", "Pakai D = 0, lalu tarik akar ± tanpa bongkar kuadrat."),
    ("13", "Soal 13 — Akar nyata dan garis bilangan", "Akar nyata (D\u00a0≥\u00a00)", "Akar kembar juga nyata. Uji tanda +, −, + di garis bilangan."),
    ("14", "Soal 14 — Syarat dua akar real positif", "Dua akar positif", "Irisan 3 syarat: D ≥ 0, jumlah > 0, dan kali > 0."),
    ("15", "Soal 15 — Substitusi dan cek akar real", "Substitusi & cek D", "Misalkan p = x² + x, lalu saring kandidat dengan D ≥ 0."),
    ("16", "Soal 16 — Akar mengapit angka 1", "Akar mengapit 1", "Parabola terbuka ke atas: cukup uji f(1) < 0."),
]

VO = """Akar kembar, akar nyata, atau dua akar positif? Semua bisa dibaca cuma dari diskriminan.
Kita bahas lima contoh soal Bab Lima Bagian Dua, dari syarat akar kembar sampai posisi akar mengapit satu.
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
body { margin: 0; color: #f7f3ff; font-family: Inter, system-ui, sans-serif; }
#main {
  width: 1920px; height: 1080px; position: relative; overflow: hidden;
  background:
    radial-gradient(ellipse at 86% 24%, #3b165e 0%, transparent 50%),
    radial-gradient(ellipse at 10% 92%, #401e1c 0%, transparent 54%),
    #0d0816;
}
/* Dot-matrix background matching Contoh Soal 2 vertical clips */
.bg-dots {
  position: absolute; inset: 0; pointer-events: none;
  background-image: radial-gradient(rgba(216,180,254,0.14) 2px, transparent 2px);
  background-size: 40px 40px;
}

/* Intro scene */
.copy { position: absolute; inset: 118px auto auto 108px; width: 1144px; z-index: 2; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 14px;
  padding: 13px 26px; border: 2px solid #fb923c; border-radius: 14px;
  background: #382012; color: #fdba74; font-size: 32px; font-weight: 820; letter-spacing: .04em;
}
.eyebrow-dot { width: 14px; height: 14px; border-radius: 50%; background: #fb923c; display: inline-block; }
h1 { margin: 34px 0 12px; font-size: 110px; font-weight: 900; line-height: 1.02; letter-spacing: -4px; color: #f7f3ff; }
.summary { margin: 0; color: #c084fc; font-size: 50px; font-weight: 760; }
.topics { display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 18px; margin: 46px 0 0; padding: 0; list-style: none; }
.topic {
  padding: 24px 26px; background: #1a1228;
  border: 2px solid #443062; border-top: 6px solid #fb923c; border-radius: 26px;
  box-shadow: 0 14px 34px rgba(0,0,0,0.38);
}
.topic strong { display: block; font-size: 37px; line-height: 1.12; color: #f7f3ff; }
.topic span { display: block; margin-top: 14px; color: #fdba74; font-size: 30px; font-weight: 760; }
.hint {
  margin-top: 40px; border-left: 6px solid #c084fc; padding: 4px 0 4px 22px;
  color: #e6dcf7; font-size: 34px; font-weight: 660;
}
.presenter {
  position: absolute; right: 44px; bottom: 0; width: 650px; height: 910px;
  object-fit: contain; object-position: center bottom; z-index: 1;
}
#captions { position: absolute; z-index: 4; left: 108px; bottom: 92px; width: 1120px; height: 96px; }
.cap-clip { position: absolute; inset: 0 auto auto 0; display: flex; align-items: center; }
.cap-clip > div {
  display: inline-block; padding: 14px 26px;
  border: 2px solid #c084fc; border-radius: 20px;
  background: rgba(18, 12, 29, 0.95); font-size: 42px; font-weight: 760;
  color: #f7f3ff; box-shadow: 0 12px 28px rgba(0,0,0,0.45);
}
.cap-clip span { display: inline-block; }
#voice {
  position: absolute; right: 96px; bottom: 62px; z-index: 5;
  padding: 14px 22px; border-radius: 99px;
  background: #1a1228; border: 2px solid #fdba74;
  display: flex; align-items: center; gap: 9px;
}
#voice i { width: 7px; height: 32px; border-radius: 5px; background: #c084fc; transform-origin: center bottom; }
.progress {
  position: absolute; z-index: 6; left: 108px; bottom: 48px; width: 1120px; height: 8px;
  border-radius: 99px; background: rgba(255,255,255,0.14); overflow: hidden;
}
#progress-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #c084fc, #fb923c); transform-origin: left center; }

/* Framing side panels (for 608x1080 portrait clip centered at x=656) */
.frames #main::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(90deg, #10091c 0 656px, transparent 656px 1264px, #10091c 1264px 100%);
  opacity: .50;
}
.clip-slot {
  position: absolute; inset: 0 auto 0 656px; width: 608px;
  background: #0d0816; box-shadow: 0 0 0 3px #c084fc; z-index: 1;
}
aside { position: absolute; width: 550px; z-index: 2; }
.context { top: 96px; left: 50px; }
.context .eyebrow {
  margin: 0; padding: 0 0 22px; border: 0; border-bottom: 3px solid #fb923c;
  border-radius: 0; background: none; color: #fdba74; font-size: 29px; letter-spacing: .05em;
}
.current { position: absolute; width: 100%; top: 112px; }
.section {
  display: inline-block; margin: 0 0 26px; padding: 12px 24px;
  background: #fdba74; color: #130a1e; font-size: 40px; font-weight: 880; border-radius: 14px;
}
.current h1 {
  margin: 0 0 36px; font-size: 62px; font-weight: 860; line-height: 1.08; letter-spacing: -.035em;
  color: #f7f3ff;
}
.focus {
  margin: 0; padding: 28px 30px;
  border: 2px solid #443062; border-left: 8px solid #c084fc;
  border-radius: 24px; background: #1a1228; color: #eee7fa;
  font-size: 39px; font-weight: 660; line-height: 1.36;
  box-shadow: 0 16px 38px rgba(0,0,0,0.40);
}
.chapters { top: 96px; right: 52px; }
.chapters h2 {
  margin: 0 0 28px; font-size: 46px; font-weight: 860; letter-spacing: -.035em;
  color: #f7f3ff; border-bottom: 3px solid #443062; padding-bottom: 18px;
}
.chapters ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 22px; }
.chapters li {
  position: relative; display: grid; grid-template-columns: 78px 1fr; gap: 16px; align-items: center;
  height: 122px; padding: 0 24px;
  border: 2px solid #443062; border-radius: 22px; background: #161022;
}
.chapters b, .chapters span { position: relative; z-index: 1; }
.chapters b {
  display: grid; place-items: center; width: 64px; height: 64px; border-radius: 50%;
  background: #2a1742; border: 2px solid #c084fc; color: #fdba74; font-size: 34px; font-weight: 880;
}
.chapters span { font-size: 36px; font-weight: 760; line-height: 1.15; color: #f7f3ff; }
.chapters .active {
  position: absolute; inset: -3px; border: 4px solid #fdba74; border-radius: 22px;
  background: linear-gradient(135deg, #2d1849, #241236);
  box-shadow: 0 12px 30px rgba(192,132,252,0.22);
}

/* YouTube 16:9 thumbnail */
.thumb #main { width: 1280px; height: 720px; }
.thumb .copy { inset: 66px auto auto 64px; width: 740px; }
.thumb .eyebrow { font-size: 26px; padding: 10px 20px; }
.thumb h1 { font-size: 98px; margin: 26px 0 12px; letter-spacing: -3.5px; }
.thumb .summary { font-size: 44px; color: #fdba74; }
.thumb .badges { display: flex; gap: 16px; margin-top: 34px; }
.thumb .badges b {
  padding: 14px 24px; border-radius: 16px;
  background: #1a1228; border: 2px solid #c084fc; color: #f7f3ff; font-size: 34px; font-weight: 800;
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
  document.querySelectorAll('.topic').forEach((card, i) => reveal(card, topicStart + i * 18, 16));
  reveal('.hint', F(lines[2].start + 1.8), 14);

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
        [0, '#f7f3ff'],
        [Math.max(0, a - 1), '#f7f3ff'],
        [a, '#facc15'],
        [z, '#facc15'],
        [z + 1, '#f7f3ff'],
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
  <title>Jenis Akar Persamaan Kuadrat · Soal 12–16</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="frames">
  <main id="main" data-width="1920" data-height="1080" data-duration="5">
    <div class="bg-dots"></div>
    <div class="clip-slot" aria-hidden="true"></div>
    <aside class="context" aria-label="Topik yang sedang dibahas">
      <p class="eyebrow">BAB 5 · JENIS AKAR KUADRAT</p>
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
  <title>Thumbnail — Full Materi Jenis Akar Persamaan Kuadrat</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="thumb">
  <main id="main" data-width="1280" data-height="720">
    <div class="bg-dots"></div>
    <section class="copy">
      <div class="eyebrow"><span class="eyebrow-dot"></span>FULL MATERI · BAB 5 · BAG. 2</div>
      <h1>Jenis Akar<br>Kuadrat</h1>
      <p class="summary">Soal 12–16 + Diskriminan</p>
      <div class="badges"><b>Kuis 12 Detik</b><b>TKA · UTBK</b></div>
    </section>
    <img class="presenter" src="assets/presenter.png" alt="">
  </main>
  <script>window.__ready = document.fonts.ready;</script>
</body>
</html>
"""

TITLES = [
    "Jenis Akar Persamaan Kuadrat: 5 Contoh Soal Diskriminan | Latihan TKA Matematika SMA",
    "Akar Kembar, Nyata, dan Dua Akar Positif, Soal 12–16 | Latihan UTBK-SNBT",
    "Syarat Diskriminan dan Posisi Akar Kuadrat | Latihan Ujian Sekolah SMA",
]

METADATA = """OPSI JUDUL YOUTUBE
1. {t1}
2. {t2}
3. {t3}

DESKRIPSI YOUTUBE
Latihan menentukan syarat akar kembar, akar nyata, dua akar positif, serta posisi akar persamaan kuadrat memakai diskriminan untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Penalaran pertidaksamaan, saringan syarat domain, dan logika grafik parabola ini juga melatih Pengetahuan Kuantitatif dan Penalaran Matematika di UTBK-SNBT.

Bahas 5 soal berurutan dari CONTOH SOAL & PEMBAHASAN - 2: syarat akar kembar (D = 0), pertidaksamaan akar nyata dengan garis bilangan (D ≥ 0), irisan tiga syarat dua akar positif, substitusi dan saringan akar real, sampai trik grafik f(1) < 0 untuk akar mengapit 1. Coba jawab dulu selama hitung mundur 12 detik sebelum lihat pembahasannya, termasuk koreksi tiga salah cetak kecil pada buku sumber.

TIMESTAMP
{timestamps}

Sumber: Big Book Matematika SMA, Bab 5 Persamaan Kuadrat, CONTOH SOAL & PEMBAHASAN - 2, nomor 12–16, halaman cetak 97–100. Ini materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

#PersamaanKuadrat #JenisAkar #TKAMatematikaSMA #UTBKSNBT #UjianSekolahSMA

TAG YOUTUBE
jenis akar persamaan kuadrat, diskriminan persamaan kuadrat, akar kembar, akar nyata, dua akar positif, posisi akar kuadrat, TKA Matematika SMA, Pengetahuan Kuantitatif UTBK SNBT, ujian sekolah SMA

CAPTION TIKTOK / REELS
5 soal jenis akar & diskriminan persamaan kuadrat dalam satu video! Coba jawab dulu selama 12 detik, lalu cek trik kilatnya lewat timestamp. #PersamaanKuadrat #JenisAkar #TKAMatematikaSMA

ASET
kompilasi-contoh-soal-2-no-12-16.mp4
thumbnail-kompilasi-contoh-soal-2-no-12-16-youtube.png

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
  <title>Intro — Full Materi Jenis Akar Kuadrat</title>
  <link rel="stylesheet" href="theme.css">
</head>
<body class="intro">
  <main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-dots" data-layout-ignore></div>
    <section class="copy" aria-labelledby="title">
      <div class="eyebrow"><span class="eyebrow-dot"></span>Full Materi · Bab 5 · Bagian 2</div>
      <h1 id="title">Jenis Akar Kuadrat</h1>
      <p class="summary">Diskriminan, sifat akar, dan 5 contoh soal</p>
      <ul class="topics">
        <li class="topic"><strong>Akar kembar &amp; nyata</strong><span>Soal 12–13</span></li>
        <li class="topic"><strong>Dua akar positif</strong><span>Soal 14</span></li>
        <li class="topic"><strong>Substitusi &amp; posisi akar</strong><span>Soal 15–16</span></li>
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
