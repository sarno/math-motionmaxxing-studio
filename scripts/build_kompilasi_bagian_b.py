#!/usr/bin/env python3
"""Scaffold & lossless concat builder for Kompilasi B. Persamaan Logaritma + Contoh Soal 10-17."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "chapters" / "bab-03-logaritma" / "kompilasi-persamaan-logaritma"
OUT_DIR = ROOT / "out" / "bab-03-logaritma"
OUT_SLUG = "kompilasi-persamaan-logaritma"

BUMPER_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Kompilasi Persamaan Logaritma — Bagian {part}</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="main" data-width="1080" data-height="1920" data-part="{part}"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="bumper.js"></script>
</body>
</html>
"""

THUMB_V_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Kompilasi Persamaan Logaritma — Thumbnail Vertical</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="main" class="thumbnail" data-width="1080" data-height="1920"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="bumper.js"></script>
</body>
</html>
"""

THUMB_W_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Kompilasi Persamaan Logaritma — Thumbnail YouTube</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="main" class="thumbnail wide" data-width="1280" data-height="720"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="bumper.js"></script>
</body>
</html>
"""

GROUPS = [
    (1, "Bagian 1: Materi B. Persamaan Logaritma (3 Pola Inti)", [
        ("02-persamaan-logaritma", "Materi B — Persamaan Logaritma: 3 Pola Inti & Syarat Akar"),
    ]),
    (2, "Bagian 2: Pola Dasar & Beda Basis (Soal 10–12)", [
        ("contoh-soal-10", "Soal 10 — Persamaan Log Basis ½ & Filter Akar"),
        ("contoh-soal-11", "Soal 11 — Mencari Basis x dari Desimal 0,4"),
        ("contoh-soal-12", "Soal 12 — Eksponen Beda Basis Tanpa Log 192"),
    ]),
    (3, "Bagian 3: Log Bertumpuk & Basis Variabel (Soal 13–15)", [
        ("contoh-soal-13", "Soal 13 — Log Bertumpuk (Koreksi Opsi C)"),
        ("contoh-soal-14", "Soal 14 — Log di Eksponen & Target log₄ x²"),
        ("contoh-soal-15", "Soal 15 — Basis Variabel x & Eliminasi Opsi"),
    ]),
    (4, "Bagian 4: Bentuk Kuadrat & Trik Vieta (Soal 16–17)", [
        ("contoh-soal-16", "Soal 16 — Hasil Kali Akar & Solusi Smart"),
        ("contoh-soal-17", "Soal 17 — Pangkat Log & Jebakan Tanda −b/a"),
    ]),
]


def fmt_ts(sec: float) -> str:
    s = max(0, int(round(sec)))
    return f"{s // 60:02d}:{s % 60:02d}"


def escape_meta(text: str) -> str:
    return re.sub(r"([=;#\\])", r"\\\1", text)


def probe_duration(path: Path) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ], text=True).strip())


def scaffold() -> None:
    (SRC_DIR / "audio").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills_vertical").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills_youtube").mkdir(parents=True, exist_ok=True)

    for p, _, _ in GROUPS:
        (SRC_DIR / f"part-{p}.html").write_text(BUMPER_HTML.format(part=p), encoding="utf-8")
    (SRC_DIR / "thumb-vertical.html").write_text(THUMB_V_HTML, encoding="utf-8")
    (SRC_DIR / "thumb-youtube.html").write_text(THUMB_W_HTML, encoding="utf-8")

    silence = SRC_DIR / "audio" / "silence_2.5s.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-t", "2.5", "-c:a", "pcm_s16le", str(silence),
    ], check=True)
    print("SCAFFOLD_OK", SRC_DIR.relative_to(ROOT))


def build() -> None:
    cursor = 0.0
    concat_lines: list[str] = []
    chapters: list[tuple[float, float, str]] = []
    part_starts: dict[int, float] = {}
    item_starts: list[tuple[str, float]] = []

    for p, ptitle, items in GROUPS:
        bmp = SRC_DIR / f"bumper-{p:02d}.mp4"
        assert bmp.exists(), f"Missing {bmp}"
        bdur = probe_duration(bmp)
        part_starts[p] = cursor
        concat_lines.append(f"file '{str(bmp.resolve()).replace(chr(39), chr(39)+chr(92)+chr(39)+chr(39))}'")
        cursor += bdur

        for idx, (slug, label) in enumerate(items):
            mp4 = OUT_DIR / f"{slug}.mp4"
            assert mp4.exists(), f"Missing {mp4}"
            dur = probe_duration(mp4)
            concat_lines.append(f"file '{str(mp4.resolve()).replace(chr(39), chr(39)+chr(92)+chr(39)+chr(39))}'")
            start_ch = cursor - bdur if idx == 0 else cursor
            end_ch = cursor + dur
            chapters.append((start_ch, end_ch, label))
            item_starts.append((label, start_ch))
            cursor += dur

    concat_path = SRC_DIR / "concat.txt"
    concat_path.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

    meta_lines = [
        ";FFMETADATA1",
        f"title={escape_meta('Kompilasi Persamaan Logaritma & Contoh Soal 10-17')}",
        "artist=Math Motionmaxxing Studio",
        f"comment={escape_meta('Materi Bab 3 Bagian B + Contoh Soal & Pembahasan - 2 (No. 10-17)')}",
        "",
    ]
    for st, en, title in chapters:
        meta_lines += [
            "[CHAPTER]",
            "TIMEBASE=1/1000",
            f"START={int(round(st * 1000))}",
            f"END={int(round(en * 1000))}",
            f"title={escape_meta(title)}",
            "",
        ]
    meta_path = SRC_DIR / "ffmetadata.txt"
    meta_path.write_text("\n".join(meta_lines), encoding="utf-8")

    out_mp4 = OUT_DIR / f"{OUT_SLUG}.mp4"
    print(f"STITCHING {len(concat_lines)} segments (~{cursor/60:.2f} min) -> {out_mp4.relative_to(ROOT)}")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_path),
        "-i", str(meta_path),
        "-map", "0:v:0", "-map", "0:a:0",
        "-map_metadata", "1", "-map_chapters", "1",
        "-c", "copy", "-movflags", "+faststart",
        str(out_mp4),
    ], check=True)

    tv_dst = OUT_DIR / f"thumbnail-{OUT_SLUG}-vertical.png"
    ty_dst = OUT_DIR / f"thumbnail-{OUT_SLUG}-youtube.png"
    shutil.copy2(SRC_DIR / "stills_vertical" / "still_0.00s.png", tv_dst)
    shutil.copy2(SRC_DIR / "stills_youtube" / "still_0.00s.png", ty_dst)

    total_mm = int(round(cursor)) // 60
    total_ss = int(round(cursor)) % 60
    titles = [
        "Persamaan Logaritma Lengkap + 8 Contoh Soal (No. 10–17) | TKA SMA",
        f"FULL {total_mm} MENIT! Materi & Pembahasan Persamaan Logaritma | UTBK-SNBT",
        "Belajar Persamaan Logaritma dari Nol: 3 Pola Inti + Soal 10–17",
    ]
    for t in titles:
        assert len(t) <= 100 and "<" not in t and ">" not in t, t

    part_ts = "\n".join(f"{fmt_ts(part_starts[p])} {ptitle}" for p, ptitle, _ in GROUPS)
    item_ts = "\n".join(f"{fmt_ts(st)} {lbl}" for lbl, st in item_starts)

    txt = f"""Opsi judul YouTube

1. {titles[0]}
2. {titles[1]}
3. {titles[2]}

Deskripsi YouTube

Video kompilasi lengkap Bab 3 Logaritma — Bagian B: Persamaan Logaritma dan Contoh Soal & Pembahasan – 2 (Nomor 10 sampai 17) untuk persiapan ujian sekolah SMA, TKA Matematika, dan bekal Penalaran Matematika serta Pengetahuan Kuantitatif UTBK-SNBT.

Total durasi {total_mm} menit {total_ss:02d} detik dengan tema Warm Paper Study Deck yang adem di mata. Mulai dari 3 pola inti persamaan logaritma dan aturan emas syarat akar, lalu lanjut ke 8 soal pilihan ganda dengan trik anti-jebakan. Coba tebak tiap soal dulu sebelum melihat pembahasannya!

Catatan koreksi cetak buku:
- Soal 13 (hlm. 50): label opsi ketiga tercetak ganda sebagai E, diperbaiki menjadi C (log 2/3).

Ringkasan 4 Bagian:
{part_ts}

Daftar Chapter Lengkap:
{item_ts}

Sumber: Bab 3 Logaritma, bagian B dan Contoh Soal & Pembahasan – 2, halaman cetak 48–52.

#Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT #MatematikaSMA

Tag/keyword

persamaan logaritma, kompilasi persamaan logaritma, contoh soal persamaan logaritma, syarat numerus logaritma, rumus vieta logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif

Caption TikTok/Reels

Full materi Persamaan Logaritma (3 pola inti) + 8 pembahasan soal No. 10–17! Adem di mata, cocok buat belajar sebelum ulangan. #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT

Aset

- {OUT_SLUG}.mp4 (1080×1920, 30 fps, lossless concat 4 bumper + 9 video, 9 embedded chapters)
- thumbnail-{OUT_SLUG}-vertical.png
- thumbnail-{OUT_SLUG}-youtube.png
"""
    txt_path = OUT_DIR / f"{OUT_SLUG}.txt"
    txt_path.write_text(txt, encoding="utf-8")

    print(f"BUILD_OK {out_mp4.relative_to(ROOT)} ({out_mp4.stat().st_size/(1024*1024):.2f} MB, {cursor:.2f}s, {len(chapters)} chapters)")
    print(f"COPIED {tv_dst.name} ({tv_dst.stat().st_size/1024:.1f} KB)")
    print(f"COPIED {ty_dst.name} ({ty_dst.stat().st_size/1024:.1f} KB)")
    print(f"SEO_OK {txt_path.relative_to(ROOT)}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "scaffold"
    if mode == "scaffold":
        scaffold()
    elif mode == "build":
        build()
    else:
        raise SystemExit(f"Unknown mode: {mode}")
