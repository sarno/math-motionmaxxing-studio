#!/usr/bin/env python3
"""Scaffold & lossless concat builder for Kompilasi C. Pertidaksamaan & Fungsi Logaritma + Contoh Soal 18-24."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "chapters" / "bab-03-logaritma" / "kompilasi-pertidaksamaan-logaritma"
OUT_DIR = ROOT / "out" / "bab-03-logaritma"
OUT_SLUG = "kompilasi-pertidaksamaan-logaritma"

BUMPER_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Kompilasi Pertidaksamaan & Fungsi Logaritma — Bagian {part}</title>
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
<title>Kompilasi Pertidaksamaan & Fungsi Logaritma — Thumbnail Vertical</title>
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
<title>Kompilasi Pertidaksamaan & Fungsi Logaritma — Thumbnail YouTube</title>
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
    (1, "Bagian 1: Materi C. Pertidaksamaan & Fungsi Logaritma", [
        ("03-pertidaksamaan-dan-fungsi-logaritma", "Materi C — Kurva Fungsi & Aturan Pertidaksamaan Logaritma"),
    ]),
    (2, "Bagian 2: Irisan Domain, Basis ½ & Eliminasi Opsi (Soal 18–20)", [
        ("contoh-soal-18", "Soal 18 — Basis 2 Tetap & Irisan Domain (Koreksi Buku)"),
        ("contoh-soal-19", "Soal 19 — Basis ½ Balik Tanda & Garis Bilangan 3 Jalur"),
        ("contoh-soal-20", "Soal 20 — Basis 10 & Trik Eliminasi Opsi 3 Detik"),
    ]),
    (3, "Bagian 3: Bentuk Kuadrat & Pecahan Logaritma (Soal 21–22)", [
        ("contoh-soal-21", "Soal 21 — Kuadrat Logaritma: Beda 1 Syarat C vs D"),
        ("contoh-soal-22", "Soal 22 — Pecahan Log Anti-Kali-Silang (Koreksi x < 1)"),
    ]),
    (4, "Bagian 4: Soal HOTS Tukar Silang & Eksponen-Log (Soal 23–24)", [
        ("contoh-soal-23", "Soal 23 — Trik Tukar Silang x^(log 2) = 2^(log x)"),
        ("contoh-soal-24", "Soal 24 — Eksponen-Log Tanpa Bagi 2 Kasus"),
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
        f"title={escape_meta('Kompilasi Pertidaksamaan & Fungsi Logaritma + Contoh Soal 18-24')}",
        "artist=Math Motionmaxxing Studio",
        f"comment={escape_meta('Materi Bab 3 Bagian C + Contoh Soal & Pembahasan - 3 (No. 18-24)')}",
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
        "Pertidaksamaan & Fungsi Logaritma Lengkap + Soal 18–24 | TKA SMA",
        f"FULL {total_mm} MENIT! Kurva, Balik Tanda & Trik Tukar Silang | UTBK-SNBT",
        "Belajar Pertidaksamaan Logaritma dari Nol: Materi C + Soal 18–24",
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

Video kompilasi lengkap Bab 3 Logaritma — Bagian C: Pertidaksamaan dan Fungsi Logaritma serta Contoh Soal & Pembahasan – 3 (Nomor 18 sampai 24) untuk persiapan ujian sekolah SMA, TKA Matematika, dan bekal Penalaran Matematika serta Pengetahuan Kuantitatif UTBK-SNBT.

Total durasi {total_mm} menit {total_ss:02d} detik dengan tema Nordic Slate Chalkboard Studio yang nyaman dipandang lama. Mulai dari grafik fungsi naik vs turun, asimtot x = 0, dan aturan balik tanda basis pecahan, lalu lanjut ke 7 pembahasan soal pilihan ganda lengkap dengan garis bilangan irisan domain, anti-kali-silang, serta trik tukar silang untuk soal tipe HOTS. Coba kerjakan sendiri dulu tiap soal sebelum menyimak pembahasannya!

Catatan koreksi cetak buku:
- Materi C (hlm. 53–54): simbol cetak " diperbaiki menjadi ≤, dan label kurva turun a > 1 diperbaiki menjadi 0 < a < 1.
- Soal 18 (hlm. 55): syarat numerus cetak x + 5 > 0 diperbaiki menjadi x + 3 > 0.
- Soal 22 (hlm. 57): simbol " diperbaiki menjadi ≤, dan batas x ≤ 1 diperbaiki menjadi x < 1 (karena x ≠ 1 agar penyebut log₂ x ≠ 0 dan basis 1/x ≠ 1).

Ringkasan 4 Bagian:
{part_ts}

Daftar Chapter Lengkap:
{item_ts}

Sumber: Bab 3 Logaritma, bagian C dan Contoh Soal & Pembahasan – 3, halaman cetak 53–59.

#Logaritma #PertidaksamaanLogaritma #FungsiLogaritma #TKASMA #UTBKSNBT #MatematikaSMA

Tag/keyword

pertidaksamaan logaritma, fungsi logaritma, kompilasi pertidaksamaan logaritma, contoh soal pertidaksamaan logaritma, irisan domain logaritma, grafik fungsi logaritma, balik tanda logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif, penalaran matematika

Caption TikTok/Reels

Full materi Pertidaksamaan & Fungsi Logaritma + 7 pembahasan soal No. 18–24! Dari aturan balik tanda sampai trik tukar silang anti-bagi-kasus. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT

Aset

- {OUT_SLUG}.mp4 (1080×1920, 30 fps, lossless concat 4 bumper + 8 video, 8 embedded chapters)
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
