#!/usr/bin/env python3
"""Scaffold, stitch lossless concat with 5 themed bumpers + 40 embedded chapters, and write SEO metadata."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "chapters" / "bab-03-logaritma" / "kompilasi-latihan-soal-3"
OUT_DIR = ROOT / "out" / "bab-03-logaritma"
OUT_SLUG = "kompilasi-latihan-soal-3-no-01-40"

BUMPER_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Kompilasi Latihan Soal 3 Logaritma — Bagian {part}</title>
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
<title>Kompilasi Latihan Soal 3 Logaritma — Thumbnail Vertical</title>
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
<title>Kompilasi Latihan Soal 3 Logaritma — Thumbnail YouTube</title>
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

PARTS = [
    (1, "Bagian 1: Sifat Dasar & Rantai Logaritma", range(1, 9)),
    (2, "Bagian 2: Persamaan & Syarat Domain", range(9, 17)),
    (3, "Bagian 3: Log Bertingkat & Bentuk Kuadrat", range(17, 25)),
    (4, "Bagian 4: Persamaan Lanjut & Pertidaksamaan", range(25, 33)),
    (5, "Bagian 5: Pertidaksamaan, Grafik & Aplikasi", range(33, 41)),
]

SOAL_LABELS = {
    1: "Sistem Logaritma dan Eksponen",
    2: "Sifat Rantai dan Tukar Basis",
    3: "Logaritma Basis Pecahan dan Eksponen",
    4: "Kebalikan Logaritma (Koreksi Opsi C)",
    5: "Sifat Pangkat dan Rantai Logaritma",
    6: "Pecahan Logaritma dan Substitusi",
    7: "Logaritma dan Pecahan Aljabar",
    8: "Logaritma Kebalikan dan Rantai",
    9: "Persamaan Logaritma Basis Variabel",
    10: "Selisih Kuadrat Logaritma",
    11: "Faktorisasi Eksponen dan Logaritma",
    12: "Logaritma Bertingkat Basis 10",
    13: "Persamaan Logaritma dan Domain",
    14: "Diskriminan Negatif (Koreksi Kunci)",
    15: "Sifat Logaritma dan Syarat Domain",
    16: "Persamaan Logaritma Beda Basis",
    17: "Eksponen dan Logaritma Basis 100",
    18: "Logaritma Bertingkat Basis 4",
    19: "Persamaan Logaritma dan Eksponen",
    20: "Logaritma Bertingkat dan Substitusi",
    21: "Persamaan Eksponen Logaritma",
    22: "Persamaan Logaritma dengan Akar",
    23: "Pangkat Log dan Jumlah Akar (Koreksi Kunci)",
    24: "Hasil Kali Akar Logaritma",
    25: "Persamaan Log dan Selisih Akar",
    26: "Logaritma Bertingkat dan Akar",
    27: "Persamaan Log dan Tukar Basis",
    28: "Persamaan Eksponen Log (Koreksi Cetak)",
    29: "Persamaan Log dan Selisih Akar",
    30: "Eksponen Log dan Hasil Kali Akar",
    31: "Pertidaksamaan Log dan Domain",
    32: "Pertidaksamaan Log dan Irisan Syarat",
    33: "Pertidaksamaan Log Basis Setengah",
    34: "Pertidaksamaan Log dan Numerus",
    35: "Domain Log dengan Nilai Mutlak",
    36: "Pertidaksamaan Pecahan Logaritma",
    37: "Pertidaksamaan Log Kebalikan Basis",
    38: "Pertidaksamaan Log Bentuk Pecahan",
    39: "Pergeseran Grafik Fungsi Logaritma",
    40: "Soal Cerita Pertumbuhan Populasi",
}


def fmt_ts(sec: float) -> str:
    s = max(0, int(round(sec)))
    if s >= 3600:
        return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"
    return f"{s // 60:02d}:{s % 60:02d}"


def escape_meta(text: str) -> str:
    return re.sub(r"([=;#\\])", r"\\\1", text)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def scaffold() -> None:
    (SRC_DIR / "audio").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills_vertical").mkdir(parents=True, exist_ok=True)
    (SRC_DIR / "stills_youtube").mkdir(parents=True, exist_ok=True)

    for p, _, _ in PARTS:
        (SRC_DIR / f"part-{p}.html").write_text(BUMPER_HTML.format(part=p), encoding="utf-8")
    (SRC_DIR / "thumb-vertical.html").write_text(THUMB_V_HTML, encoding="utf-8")
    (SRC_DIR / "thumb-youtube.html").write_text(THUMB_W_HTML, encoding="utf-8")

    silence = SRC_DIR / "audio" / "silence_2.5s.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", "2.5", "-c:a", "pcm_s16le", str(silence),
        ],
        check=True,
    )
    print("SCAFFOLD_OK", SRC_DIR.relative_to(ROOT), "+ silence_2.5s.wav")


def build() -> None:
    segments: list[tuple[str, Path, int | None, int | None]] = []
    for p, p_title, nums in PARTS:
        bmp = SRC_DIR / f"bumper-{p:02d}.mp4"
        assert bmp.exists(), f"Missing bumper {bmp}"
        segments.append(("bumper", bmp, p, None))
        for n in nums:
            mp4 = OUT_DIR / f"latihan-03-soal-{n:02d}.mp4"
            assert mp4.exists(), f"Missing soal {mp4}"
            segments.append(("soal", mp4, p, n))

    # Probe durations & compute chapter markers
    cursor = 0.0
    concat_lines: list[str] = []
    chapters: list[tuple[float, float, str]] = []
    part_starts: dict[int, float] = {}
    soal_starts: list[tuple[int, float]] = []

    pending_bumper_dur = 0.0
    for kind, path, p, n in segments:
        dur = probe_duration(path)
        escaped_path = str(path.resolve()).replace("'", "'\\''")
        concat_lines.append(f"file '{escaped_path}'")
        if kind == "bumper":
            part_starts[p] = cursor
            pending_bumper_dur = dur
            cursor += dur
        else:
            # Attach the bumper duration to the first soal of each part so part 1 starts cleanly at 00:00
            start_ch = cursor - pending_bumper_dur if pending_bumper_dur > 0 else cursor
            end_ch = cursor + dur
            pending_bumper_dur = 0.0
            label = f"Bag. {p} · Soal {n:02d} — {SOAL_LABELS[n]}"
            chapters.append((start_ch, end_ch, label))
            soal_starts.append((n, start_ch))
            cursor += dur

    concat_path = SRC_DIR / "concat.txt"
    concat_path.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

    meta_lines = [
        ";FFMETADATA1",
        f"title={escape_meta('Kompilasi Latihan Soal 3 Logaritma (No. 1-40)')}",
        "artist=Math Motionmaxxing Studio",
        f"comment={escape_meta('40 soal kuis & pembahasan Bab 3 Logaritma SMA (TKA & UTBK-SNBT)')}",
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
    print(f"STITCHING {len(segments)} segments (~{cursor/60:.2f} min) -> {out_mp4.relative_to(ROOT)}")
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat_path),
            "-i", str(meta_path),
            "-map", "0:v:0", "-map", "0:a:0",
            "-map_metadata", "1", "-map_chapters", "1",
            "-c", "copy", "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
    )

    # Copy verified thumbnails
    tv_src = SRC_DIR / "stills_vertical" / "still_0.00s.png"
    ty_src = SRC_DIR / "stills_youtube" / "still_0.00s.png"
    tv_dst = OUT_DIR / f"thumbnail-{OUT_SLUG}-vertical.png"
    ty_dst = OUT_DIR / f"thumbnail-{OUT_SLUG}-youtube.png"
    shutil.copy2(tv_src, tv_dst)
    shutil.copy2(ty_src, ty_dst)

    # Write SEO metadata .txt
    total_mm = int(round(cursor)) // 60
    total_ss = int(round(cursor)) % 60
    titles = [
        "Kompilasi 40 Soal Logaritma SMA (No. 1–40) | Kuis + Pembahasan Lengkap",
        f"FULL {total_mm} MENIT! Latihan Soal 3 Logaritma No. 1–40 | TKA & UTBK-SNBT",
        "Maraton Logaritma SMA: 40 Soal Pilihan Ganda & Trik Cepat (No. 1–40)",
    ]
    for t in titles:
        assert len(t) <= 100, f"Title too long: {t}"
        assert "<" not in t and ">" not in t, f"Bad char in title: {t}"

    part_ts = "\n".join(f"{fmt_ts(part_starts[p])} {ptitle}" for p, ptitle, _ in PARTS)
    soal_ts = "\n".join(f"{fmt_ts(st)} Soal {n:02d} — {SOAL_LABELS[n]}" for n, st in soal_starts)

    txt = f"""Opsi judul YouTube

1. {titles[0]}
2. {titles[1]}
3. {titles[2]}

Deskripsi YouTube

Kompilasi lengkap pembahasan Bab 3 Logaritma — Latihan Soal 3 (Nomor 1 sampai 40) untuk persiapan ujian sekolah SMA, TKA Matematika, dan bekal Penalaran Matematika serta Pengetahuan Kuantitatif UTBK-SNBT!

Total durasi {total_mm} menit {total_ss:02d} detik, terbagi dalam 5 bagian bertema dengan hitung mundur berpikir di tiap soal agar kamu bisa mencoba sendiri sebelum melihat pembahasannya.

Catatan transparansi salah cetak sumber/kunci buku:
- Soal 04: opsi C tercetak log₂ 2 = 1, sedangkan hasil aljabar benar adalah log₂ 3.
- Soal 14: persamaan tercetak memiliki diskriminan negatif (himpunan kosong), berbeda dari kunci C.
- Soal 23: hasil soal tercetak adalah 2 1/4 (opsi A), berbeda dari kunci buku C (4 1/4).
- Soal 28: suku kedua tercetak x² + 1, diperbaiki menjadi x² − 1 agar selaras dengan opsi dan kunci D (hasil 0).

Ringkasan 5 Bagian:
{part_ts}

Daftar Chapter Lengkap (No. 1–40):
{soal_ts}

Sumber: Bab 3 Logaritma, Latihan Soal 3, halaman cetak 60–67 (kunci halaman 726).

#Logaritma #LatihanSoalLogaritma #TKASMA #UTBKSNBT #MatematikaSMA

Tag/keyword

kompilasi soal logaritma, latihan soal 3 logaritma, 40 soal logaritma sma, kuis logaritma, persamaan logaritma, pertidaksamaan logaritma, grafik fungsi logaritma, soal cerita logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif

Caption TikTok/Reels

Maraton 40 soal Logaritma lengkap dari dasar sampai grafik & soal cerita! Cocok buat bekal ulangan, TKA SMA, dan UTBK-SNBT. #Logaritma #TKASMA #UTBKSNBT

Aset

- {OUT_SLUG}.mp4 (1080×1920, 30 fps, lossless concat 5 bumper + 40 soal, 40 embedded chapters)
- thumbnail-{OUT_SLUG}-vertical.png
- thumbnail-{OUT_SLUG}-youtube.png
"""
    txt_path = OUT_DIR / f"{OUT_SLUG}.txt"
    txt_path.write_text(txt, encoding="utf-8")

    print(f"BUILD_OK {out_mp4.relative_to(ROOT)} ({out_mp4.stat().st_size / (1024*1024):.2f} MB, {cursor:.2f}s, {len(chapters)} chapters)")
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
