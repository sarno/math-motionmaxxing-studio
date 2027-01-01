#!/usr/bin/env python3
"""build_bab05_contoh_soal_2.py - Generate 5 portrait quiz videos (HyperFrames + Gadis TTS + offline KaTeX)
for Bab 5 Persamaan Kuadrat: CONTOH SOAL & PEMBAHASAN - 2 (No. 12-16, halaman cetak 97-100).

Tema visual berbeda dari Contoh Soal & Pembahasan 1 (mint/sky + grid kotak):
  Royal Orchid / Amethyst Violet & Apricot Coral + dot-matrix grid,
  top coral bar, left violet accent bar, circular presenter badge, dan coretan rose-coral.

Usage:
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_2.py --soal 12
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_2.py --all
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_2.py --all --skip-audio
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
BAB_SLUG = "bab-05-persamaan-kuadrat"
BAB_DIR = ROOT / "chapters" / BAB_SLUG
OUT_DIR = ROOT / "out" / BAB_SLUG

FPS = 30
SR = 44100
INTER_LINE_GAP = 0.50
THINK_SEC = 12.0
TAIL_HOLD = 1.20
VOICE = "id-ID-GadisNeural"
PRESENTER = "presenter.png"

# Distinct visual theme for Contoh Soal & Pembahasan - 2 (Amethyst Violet & Sunset Coral)
THEMES = {
    "orchid": {
        "bg": "#0d0816",
        "glow1": "#3b165e",
        "glow2": "#401e1c",
        "card": "#1a1228",
        "card_inner": "#120c1d",
        "border": "#443062",
        "accent": "#c084fc",
        "accent_soft": "#2a1742",
        "gold": "#fdba74",
        "gold_soft": "#382012",
        "coral": "#fb923c",
        "trap": "#fda4af",
        "trap_bg": "#33121b",
        "trap_border": "#f43f5e",
        "text": "#f7f3ff",
        "muted": "#c6b9dc",
        "ink": "#fb7185",
        "ink_alt": "#fb7185",
        "ans_num_bg": "#fdba74",
        "ans_num_fg": "#130a1e",
        "cap_hi": "#facc15",
    },
}

SVG_NUM_LINE_13 = """
<svg class="diag-svg" viewBox="0 0 820 220" role="img" aria-label="Garis bilangan pembuat nol minus 4 dan 8 dengan tanda plus minus plus">
  <!-- Highlighted outer regions -->
  <line x1="74" y1="112" x2="296" y2="112" stroke="#c084fc" stroke-width="12" stroke-linecap="round"/>
  <polygon points="56,112 88,94 88,130" fill="#c084fc"/>
  <line x1="524" y1="112" x2="746" y2="112" stroke="#c084fc" stroke-width="12" stroke-linecap="round"/>
  <polygon points="764,112 732,94 732,130" fill="#c084fc"/>
  <!-- Shaded bands above positive regions -->
  <rect x="78" y="46" width="218" height="44" rx="12" fill="rgba(192,132,252,0.18)" stroke="#c084fc" stroke-width="2" stroke-dasharray="8 6"/>
  <rect x="524" y="46" width="218" height="44" rx="12" fill="rgba(192,132,252,0.18)" stroke="#c084fc" stroke-width="2" stroke-dasharray="8 6"/>
  <!-- Middle base line -->
  <line x1="296" y1="112" x2="524" y2="112" stroke="#6c5a8a" stroke-width="6"/>
  <!-- Signs -->
  <text x="187" y="80" text-anchor="middle" fill="#fdba74" font-size="44" font-weight="900">+</text>
  <text x="410" y="84" text-anchor="middle" fill="#fda4af" font-size="48" font-weight="900">−</text>
  <text x="633" y="80" text-anchor="middle" fill="#fdba74" font-size="44" font-weight="900">+</text>
  <!-- Filled critical dots -->
  <circle cx="296" cy="112" r="15" fill="#fdba74" stroke="#120c1d" stroke-width="5"/>
  <circle cx="524" cy="112" r="15" fill="#fdba74" stroke="#120c1d" stroke-width="5"/>
  <!-- Labels -->
  <text x="296" y="172" text-anchor="middle" fill="#f7f3ff" font-size="40" font-weight="850">−4</text>
  <text x="524" y="172" text-anchor="middle" fill="#f7f3ff" font-size="40" font-weight="850">8</text>
  <text x="410" y="206" text-anchor="middle" fill="#c6b9dc" font-size="24" font-weight="700">uji m = 0 → negatif · bulatan penuh (≥ 0)</text>
</svg>
""".strip()

SVG_INTERSECT_14 = """
<svg class="diag-svg" viewBox="0 0 820 260" role="img" aria-label="Irisan tiga garis bilangan syarat p lebih dari 4">
  <!-- Vertical guides at 0 and 4 -->
  <line x1="300" y1="22" x2="300" y2="210" stroke="rgba(255,255,255,0.2)" stroke-width="2" stroke-dasharray="6 6"/>
  <line x1="520" y1="22" x2="520" y2="210" stroke="rgba(255,255,255,0.2)" stroke-width="2" stroke-dasharray="6 6"/>
  <!-- Overlap highlight column p > 4 -->
  <rect x="520" y="22" width="246" height="186" rx="14" fill="rgba(192,132,252,0.18)" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="8 6"/>
  <!-- Track 1: p >= 0 -->
  <text x="36" y="60" fill="#c6b9dc" font-size="25" font-weight="800">(1) p ≥ 0</text>
  <line x1="170" y1="52" x2="760" y2="52" stroke="#443062" stroke-width="4"/>
  <line x1="300" y1="52" x2="752" y2="52" stroke="#a78bfa" stroke-width="8" stroke-linecap="round"/>
  <circle cx="300" cy="52" r="10" fill="#a78bfa" stroke="#120c1d" stroke-width="3"/>
  <!-- Track 2: p > 0 -->
  <text x="36" y="122" fill="#c6b9dc" font-size="25" font-weight="800">(2) p &gt; 0</text>
  <line x1="170" y1="114" x2="760" y2="114" stroke="#443062" stroke-width="4"/>
  <line x1="300" y1="114" x2="752" y2="114" stroke="#fdba74" stroke-width="8" stroke-linecap="round"/>
  <circle cx="300" cy="114" r="10" fill="#120c1d" stroke="#fdba74" stroke-width="4"/>
  <!-- Track 3: p < 0 or p > 4 -->
  <text x="36" y="184" fill="#c6b9dc" font-size="25" font-weight="800">(3) kali &gt; 0</text>
  <line x1="170" y1="176" x2="760" y2="176" stroke="#443062" stroke-width="4"/>
  <line x1="178" y1="176" x2="294" y2="176" stroke="#fb7185" stroke-width="8" stroke-linecap="round"/>
  <line x1="526" y1="176" x2="752" y2="176" stroke="#fb7185" stroke-width="8" stroke-linecap="round"/>
  <circle cx="300" cy="176" r="10" fill="#120c1d" stroke="#fb7185" stroke-width="4"/>
  <circle cx="520" cy="176" r="10" fill="#120c1d" stroke="#fb7185" stroke-width="4"/>
  <!-- Axis labels -->
  <text x="300" y="242" text-anchor="middle" fill="#f7f3ff" font-size="32" font-weight="850">0</text>
  <text x="520" y="242" text-anchor="middle" fill="#f7f3ff" font-size="32" font-weight="850">4</text>
  <text x="644" y="242" text-anchor="middle" fill="#c084fc" font-size="30" font-weight="900">IRISAN: p &gt; 4</text>
</svg>
""".strip()

SVG_PARABOLA_16 = """
<svg class="diag-svg" viewBox="0 0 820 265" role="img" aria-label="Parabola terbuka ke atas dengan angka 1 di antara kedua akar sehingga f(1) negatif">
  <!-- X-axis -->
  <line x1="76" y1="128" x2="744" y2="128" stroke="#c6b9dc" stroke-width="4"/>
  <polygon points="758,128 734,116 734,140" fill="#c6b9dc"/>
  <text x="772" y="137" fill="#c6b9dc" font-size="28" font-weight="800">x</text>
  <!-- Parabola curve (vertex at x=420, y=236; roots at x=228 and x=612) -->
  <path d="M 164 26 Q 420 446 676 26" fill="none" stroke="#c084fc" stroke-width="9" stroke-linecap="round"/>
  <!-- Shaded negative region indicator at x=1 (468, y≈229? compute: Q(420,446) t=0.58 => roughly x=461, y=233) -->
  <line x1="468" y1="128" x2="468" y2="230" stroke="#fb7185" stroke-width="5" stroke-dasharray="8 6"/>
  <!-- Dots for roots & x=1 -->
  <circle cx="236" cy="128" r="12" fill="#fdba74" stroke="#120c1d" stroke-width="4"/>
  <circle cx="604" cy="128" r="12" fill="#fdba74" stroke="#120c1d" stroke-width="4"/>
  <circle cx="468" cy="128" r="10" fill="#fb7185" stroke="#120c1d" stroke-width="3"/>
  <circle cx="468" cy="230" r="12" fill="#fb7185" stroke="#120c1d" stroke-width="4"/>
  <!-- Labels (placed below x-axis so they never touch the parabola arms) -->
  <text x="214" y="168" text-anchor="end" fill="#fdba74" font-size="34" font-weight="850">x₂ &lt; 1</text>
  <text x="626" y="168" text-anchor="start" fill="#fdba74" font-size="34" font-weight="850">x₁ &gt; 1</text>
  <text x="468" y="102" text-anchor="middle" fill="#fda4af" font-size="34" font-weight="900">1</text>
  <rect x="492" y="198" width="186" height="50" rx="14" fill="#33121b" stroke="#f43f5e" stroke-width="3"/>
  <text x="585" y="233" text-anchor="middle" fill="#fda4af" font-size="30" font-weight="900">f(1) &lt; 0</text>
</svg>
""".strip()


QUESTIONS = [
    {
        "num": 12,
        "theme": "orchid",
        "title_lines": ["Akar Kembar", "Cari Nilai p"],
        "short_topic": "Syarat Akar Kembar D = 0",
        "thumb_sub": "Jangan Bongkar Terlalu Cepat!",
        "thumb_tex": r"x^2+(p-2)x+4=0",
        "page": 97,
        "problem_text": "Agar persamaan kuadrat berikut mempunyai <strong>akar kembar</strong>, maka nilai <strong>p</strong> adalah ...",
        "problem_tex": r"x^2 + (p - 2)x + 4 = 0",
        "problem_chips": [r"\text{Akar kembar}", r"D = 0"],
        "options_layout": "stack",
        "options": [
            ("A", r"p = -6 \;\text{atau}\; p = 4"),
            ("B", r"p = -2 \;\text{atau}\; p = 6"),
            ("C", r"p = -3 \;\text{atau}\; p = 4"),
            ("D", r"p = -3 \;\text{atau}\; p = -4"),
            ("E", r"p = 1 \;\text{atau}\; p = -122"),
        ],
        "hook_vo": "Persamaan kuadrat ini punya akar kembar. Bisa cari dua nilai pe dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Pakai syarat akar kembar",
                "rows": [
                    {"tex": r"(p - 2)^2 - 4(1)(4) = 0", "size": "lg", "color": "text"},
                    {"tex": r"(p - 2)^2 = 16", "size": "xl", "color": "accent", "cue": "pindahin"},
                ],
                "note": "Tahan dulu, nggak usah buru-buru dibongkar!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Akar kembar itu artinya diskriminan sama dengan nol. Masukin be kuadrat dikurangi empat aa ce sama dengan nol. Nah, nggak usah dibongkar, pindahin aja enam belas ke kanan jadi pe dikurangi dua kuadrat sama dengan enam belas.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Tarik akar dua versi (±)",
                "rows": [
                    {"tex": r"p - 2 = \pm 4", "size": "xl", "color": "gold"},
                    {"tex": r"p = 6 \;\text{atau}\; p = -2", "size": "lg", "color": "accent", "cue": "ketemu"},
                ],
                "trap": "Koreksi buku: 4 − 16 = −12 (bukan −18). Awas lupa tanda ±!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Narik akar enam belas itu ada dua versi, jangan cuma ambil positif empat, nanti satu jawaban minggat. Jadi pe dikurangi dua sama dengan plus minus empat. Ketemu pe sama dengan enam atau negatif dua.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cek cepat, langsung beres!",
                "rows": [
                    {"tex": r"p = -2 \;\text{atau}\; p = 6", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"p = -2 \;\text{atau}\; p = 6",
                "trick": "Ketemu (p − k)² = n²? Langsung tarik ±n, nggak perlu bongkar kuadrat!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jadi jawabannya B, pe sama dengan negatif dua atau enam. Oya, di buku tertulis minus delapan belas, yang benar minus dua belas ya. Trik kilatnya, ketemu bentuk kuadrat sama dengan angka, langsung tarik akar plus minus aja!",
            },
        ],
        "seo_titles": [
            "Syarat Akar Kembar Persamaan Kuadrat: Cari Nilai p | Latihan TKA Matematika SMA",
            "Diskriminan D = 0 Tanpa Bongkar Kuadrat | Latihan UTBK-SNBT",
            "Menentukan Parameter p Agar Akar Kembar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih cara memakai syarat diskriminan akar kembar (D = 0) untuk mencari parameter persamaan kuadrat sebagai latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Strategi menarik akar kuadrat langsung tanpa membongkar bentuk aljabar juga berguna untuk efisiensi waktu pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menerapkan D = 0 lalu langsung menarik akar ± dari bentuk kuadrat sempurna, sekaligus meluruskan salah cetak satu konstanta pada buku sumber.",
        "seo_tags": "akar kembar, diskriminan, persamaan kuadrat, D sama dengan 0, mencari nilai p, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan buru-buru bongkar (p − 2)²! Pindahin 16 ke kanan, tarik ±4, auto ketemu dalam hitungan detik.",
        "emphasis": r"^(kembar|diskriminan|pindahin|dua|versi|minggat|plus|minus|jawabannya|trik|kilatnya|b)[.,!?]?$",
    },
    {
        "num": 13,
        "theme": "orchid",
        "title_lines": ["Akar-Akar Nyata", "Rentang Nilai m"],
        "short_topic": "Syarat Akar Real D ≥ 0",
        "thumb_sub": "Awas Lupa Tanda Sama Dengan!",
        "thumb_tex": r"x^2+(m-2)x+9=0",
        "page": 98,
        "problem_text": "Persamaan kuadrat berikut mempunyai <strong>akar-akar nyata</strong>. Nilai <strong>m</strong> yang memenuhi adalah ...",
        "problem_tex": r"x^2 + (m - 2)x + 9 = 0",
        "problem_chips": [r"\text{Akar nyata}", r"D \ge 0"],
        "options_layout": "stack",
        "options": [
            ("A", r"-8 \le m \le 4"),
            ("B", r"-4 \le m \le 8"),
            ("C", r"m \le -4 \;\text{atau}\; m \ge 10"),
            ("D", r"m \le -8 \;\text{atau}\; m \ge 4"),
            ("E", r"m \le -4 \;\text{atau}\; m \ge 8"),
        ],
        "hook_vo": "Persamaan ini punya akar-akar nyata. Bisa cari rentang nilai em dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Syarat akar nyata: D ≥ 0",
                "rows": [
                    {"tex": r"D = b^2 - 4ac \ge 0", "size": "lg", "color": "gold"},
                    {"tex": r"(m - 2)^2 - 4(1)(9) \ge 0", "size": "lg", "color": "text", "cue": "masukin"},
                ],
                "trap": "Awas! Akar nyata pakai D ≥ 0, bukan D > 0. Kembar juga nyata!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Kata kuncinya akar nyata, bukan berlainan. Jadi syaratnya diskriminan lebih dari atau sama dengan nol, jangan sampai tanda sama dengannya ketinggalan. Masukin koefisiennya, jadi em dikurangi dua kuadrat dikurangi tiga puluh enam lebih dari atau sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Rapihkan & faktorkan",
                "rows": [
                    {"tex": r"m^2 - 4m - 32 \ge 0", "size": "lg", "color": "text"},
                    {"tex": r"(m - 8)(m + 4) \ge 0", "size": "xl", "color": "accent", "cue": "faktorkan"},
                ],
                "note": "Pembuat nolnya di m = −4 dan m = 8.",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Bongkar terus rapihkan, dapat em kuadrat dikurangi empat em dikurangi tiga puluh dua lebih dari atau sama dengan nol. Faktorkan menjadi em dikurangi delapan dikali em ditambah empat. Pembuat nolnya negatif empat dan delapan.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Uji tanda garis bilangan",
                "rows": [
                    {"tex": r"(m - 8)(m + 4) \ge 0", "size": "md", "color": "gold"},
                ],
                "svg_extra": SVG_NUM_LINE_13,
                "note": "Ambil daerah positif (+) beserta batas −4 dan 8.",
                "vo": "Pasang negatif empat dan delapan pakai bulatan penuh di garis bilangan. Uji em nol di tengah, hasilnya negatif tiga puluh dua, jadi tengah negatif dan pinggirnya positif. Karena tandanya lebih dari atau sama dengan nol, kita ambil area pinggir.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Himpunan penyelesaian m",
                "rows": [
                    {"tex": r"m \le -4 \;\text{atau}\; m \ge 8", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"m \le -4 \;\text{atau}\; m \ge 8",
                "trick": "Koefisien m² positif & tanda ≥ 0? Langsung ambil pinggir: kiri atau kanan!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jadi hasilnya em kurang dari sama dengan negatif empat, atau em lebih dari sama dengan delapan. Jawabannya E. Trik kilatnya, kalau kuadrat positif dan tandanya lebih dari sama dengan nol, otomatis ambil area pinggir!",
            },
        ],
        "seo_titles": [
            "Syarat Akar Real Persamaan Kuadrat & Garis Bilangan | Latihan TKA Matematika SMA",
            "Pertidaksamaan Diskriminan D ≥ 0 | Latihan UTBK-SNBT",
            "Menentukan Batas m Agar Akar-Akar Nyata | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih penerapan syarat akar nyata (D ≥ 0) dan penyelesaian pertidaksamaan kuadrat dengan garis bilangan untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Ketelitian membaca batas pertidaksamaan dan tanda uji daerah ini juga penting dalam soal Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menyusun D ≥ 0, memfaktorkan pertidaksamaan kuadrat, lalu menguji tanda pada garis bilangan untuk menentukan daerah yang memenuhi.",
        "seo_tags": "akar nyata, akar real, diskriminan, pertidaksamaan kuadrat, garis bilangan, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Beda satu garis kecil di ≥ bisa bikin salah opsi! Lihat cara baca garis bilangan buat syarat akar nyata.",
        "emphasis": r"^(nyata|diskriminan|faktorkan|negatif|positif|pinggir|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 14,
        "theme": "orchid",
        "title_lines": ["Dua Akar Positif", "Irisan 3 Syarat"],
        "short_topic": "Dua Akar Real Positif",
        "thumb_sub": "Jangan Sampai Kurang 1 Syarat!",
        "thumb_tex": r"x^2-2px+(p^2-4p)=0",
        "page": 98,
        "problem_text": "Jika persamaan berikut mempunyai <strong>dua akar positif</strong>, konstanta <strong>p</strong> memenuhi ...",
        "problem_tex": r"x^2 - 2px + (p^2 - 4p) = 0",
        "problem_chips": [r"x_1 > 0,\; x_2 > 0", r"3\text{ syarat}"],
        "options_layout": "grid",
        "options": [
            ("A", r"p > 0"),
            ("B", r"p > 4"),
            ("C", r"-4 < p < 0"),
            ("D", r"0 < p < 4"),
            ("E", r"-4 < p < 4"),
        ],
        "hook_vo": "Dua akar positif sekaligus! Bisa cari syarat nilai pe dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Syarat (1): diskriminan D ≥ 0",
                "rows": [
                    {"tex": r"(-2p)^2 - 4(1)(p^2 - 4p) \ge 0", "size": "md", "color": "text"},
                    {"tex": r"16p \ge 0 \;\Rightarrow\; p \ge 0", "size": "xl", "color": "accent", "cue": "sisa"},
                ],
                "note": "4p² dan −4p² langsung saling menghabiskan!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Untuk dua akar positif, ada tiga pos pemeriksaan. Pos pertama, diskriminan lebih dari atau sama dengan nol. Empat pe kuadratnya saling coret, sisa enam belas pe lebih dari sama dengan nol, jadi pe lebih dari sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Syarat (2) jumlah & (3) kali",
                "rows": [
                    {"tex": r"x_1 + x_2 = 2p > 0 \;\Rightarrow\; p > 0", "size": "md", "color": "gold"},
                    {"tex": r"x_1 x_2 = p^2 - 4p > 0", "size": "lg", "color": "text", "cue": "ketiga"},
                ],
                "trap": "Koreksi buku: x₁ + x₂ itu 2p (bukan p² − 4p)!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Pos kedua, jumlah akar sama dengan dua pe harus positif, jadi pe lebih dari nol. Hati-hati, di buku baris ini salah ketik ya. Pos ketiga, hasil kali akar pe kuadrat dikurangi empat pe harus lebih dari nol.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Cari irisan ketiga syarat",
                "rows": [
                    {"tex": r"p(p - 4) > 0 \;\Rightarrow\; p < 0 \text{ atau } p > 4", "size": "md", "color": "accent"},
                ],
                "svg_extra": SVG_INTERSECT_14,
                "note": "Irisan ketiga syarat cuma di p > 4.",
                "vo": "Faktorkan jadi pe kali pe dikurangi empat lebih dari nol, artinya pe kurang dari nol atau pe lebih dari empat. Lihat garis irisan tiga syarat ini. Daerah yang dilewati ketiganya sekaligus cuma pe lebih dari empat.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Batas akhir nilai p",
                "rows": [
                    {"tex": r"p > 4", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"p > 4",
                "trick": "Dua akar positif = paket 3 syarat: D ≥ 0, jumlah > 0, dan kali > 0!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jadi jawabannya B, pe lebih dari empat. Trik kilatnya, untuk dua akar positif wajib pakai paket komplit tiga syarat, D tidak negatif, jumlah positif, dan kali positif!",
            },
        ],
        "seo_titles": [
            "Syarat Dua Akar Positif Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Irisan Diskriminan, Jumlah, dan Hasil Kali Akar | Latihan UTBK-SNBT",
            "Menentukan Konstanta p Untuk Dua Akar Positif | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini membedah cara menentukan batas konstanta agar persamaan kuadrat punya dua akar positif untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Keterampilan mengiriskan beberapa syarat pertidaksamaan sekaligus ini sangat berguna pada soal Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita mengecek ketiga syarat (D ≥ 0, jumlah akar > 0, hasil kali akar > 0), meluruskan salah ketik pada baris jumlah akar di buku, lalu mengiriskannya.",
        "seo_tags": "dua akar positif, sifat akar persamaan kuadrat, irisan pertidaksamaan, diskriminan, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Nol itu bukan positif! Ini cara cepat mengiriskan 3 syarat dua akar positif tanpa salah batas.",
        "emphasis": r"^(positif|tiga|pos|sisa|ketiga|irisan|jawabannya|trik|kilatnya|b)[.,!?]?$",
    },
    {
        "num": 15,
        "theme": "orchid",
        "title_lines": ["Akar Real", "Cari Nilai αβ"],
        "short_topic": "Substitusi & Cek Akar Real",
        "thumb_sub": "Jangan Ketipu 2 Kandidat p!",
        "thumb_tex": r"x^2+x=\dfrac{2}{x^2+x+1}",
        "page": 99,
        "problem_text": "Jika <strong>α</strong> dan <strong>β</strong> akar-akar <strong>real</strong> persamaan berikut, nilai <strong>αβ</strong> adalah ...",
        "problem_tex": r"x^2 + x = \dfrac{2}{x^2 + x + 1}",
        "problem_chips": [r"\alpha, \beta \in \mathbb{R}", r"\text{Cari } \alpha\beta"],
        "options_layout": "grid",
        "options": [
            ("A", r"2 \;\text{atau}\; -1"),
            ("B", r"-2 \;\text{atau}\; 1"),
            ("C", r"-2 \;\text{atau}\; -1"),
            ("D", r"-2"),
            ("E", r"-1"),
        ],
        "hook_vo": "Bentuknya kayak kembaran kiri dan kanan. Bisa cari nilai alfa kali beta dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Misalkan bentuk yang kembar",
                "rows": [
                    {"tex": r"p = x^2 + x", "size": "lg", "color": "gold"},
                    {"tex": r"p = \dfrac{2}{p + 1} \;\Rightarrow\; p^2 + p - 2 = 0", "size": "md", "color": "text", "cue": "kali"},
                ],
                "note": "Penyebut x² + x + 1 selalu positif, aman dikali silang.",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Aslinya simpel, lihat ada bentuk kembar eks kuadrat ditambah eks. Langsung misalin jadi pe aja biar nggak rame kayak grup chat kelas. Kali silang, dapat pe kuadrat ditambah pe dikurangi dua sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Cari dua kandidat nilai p",
                "rows": [
                    {"tex": r"(p + 2)(p - 1) = 0", "size": "lg", "color": "text"},
                    {"tex": r"p = 1 \;\text{atau}\; p = -2", "size": "xl", "color": "accent", "cue": "dapat"},
                ],
                "note": "Tahan! Jangan langsung milih opsi yang isinya dua angka.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Faktorkan jadi pe ditambah dua kali pe dikurangi satu sama dengan nol. Dapat pe sama dengan satu atau negatif dua. Eits, jangan buru-buru pilih opsi A ya, kita wajib cek mana yang beneran punya akar real!",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Saring pakai diskriminan",
                "rows": [
                    {"tex": r"p = 1:\; x^2+x-1=0 \;\Rightarrow\; D = 5 > 0", "size": "md", "color": "accent"},
                    {"tex": r"p = -2:\; x^2+x+2=0 \;\Rightarrow\; D = -7 < 0", "size": "md", "color": "text", "cue": "imajiner"},
                ],
                "trap": "Jebakan! p = −2 punya D < 0 (imajiner), wajib dibuang!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Cek satu-satu. Untuk pe sama dengan satu, diskriminannya lima, positif, jadi punya akar real. Untuk pe sama dengan negatif dua, diskriminannya negatif tujuh, alias imajiner, jadi wajib kita coret dari daftar!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Hitung αβ yang lolos",
                "rows": [
                    {"tex": r"\alpha\beta = \dfrac{c}{a} = \dfrac{-1}{1} = -1", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"\alpha\beta = -1",
                "trick": "Ada kata akar real setelah substitusi? Wajib saring semua kandidat pakai D ≥ 0!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Dari yang lolos yaitu eks kuadrat ditambah eks dikurangi satu sama dengan nol, hasil kali akarnya ce per aa sama dengan negatif satu. Jawabannya E. Trik kilatnya, tiap ada kata akar real setelah substitusi, wajib saring pakai diskriminan!",
            },
        ],
        "seo_titles": [
            "Persamaan Kuadrat Substitusi & Jebakan Akar Real | Latihan TKA Matematika SMA",
            "Cara Mencari αβ Setelah Misal p = x² + x | Latihan UTBK-SNBT",
            "Menyaring Kandidat Akar Real dengan Diskriminan | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih teknik substitusi bentuk berulang dan pengecekan syarat akar real menggunakan diskriminan untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Kebiasaan menyaring kandidat yang tidak memenuhi syarat domain atau realitas akar ini juga krusial pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita memisalkan p = x² + x untuk menemukan dua kandidat, menyaring keduanya dengan D ≥ 0 agar hanya akar real yang dipakai, lalu menghitung hasil kali akarnya.",
        "seo_tags": "substitusi persamaan kuadrat, akar real, hasil kali akar, jebakan diskriminan, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan langsung pilih dua jawaban! Satu kandidat di soal ini ternyata imajiner pas dicek diskriminannya.",
        "emphasis": r"^(kembar|kali|dapat|real|imajiner|coret|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 16,
        "theme": "orchid",
        "title_lines": ["Akar Mengapit 1", "Cari Nilai a"],
        "short_topic": "Akar di Kiri dan Kanan Angka 1",
        "thumb_sub": "Cukup Cek f(1) < 0, Beres!",
        "thumb_tex": r"x^2+ax+(a-1)=0",
        "page": 99,
        "problem_text": "Persamaan berikut punya akar-akar <strong>x₁ &gt; 1</strong> dan <strong>x₂ &lt; 1</strong>. Nilai <strong>a</strong> yang memenuhi adalah ...",
        "problem_tex": r"x^2 + ax + (a - 1) = 0",
        "problem_chips": [r"x_2 < 1 < x_1", r"\text{Cari } a"],
        "options_layout": "grid",
        "options": [
            ("A", r"a > 0"),
            ("B", r"a < 0"),
            ("C", r"a \ne -2"),
            ("D", r"a > -2"),
            ("E", r"-2 < a < 0"),
        ],
        "hook_vo": "Satu akar di kanan angka satu, satunya di kiri. Bisa cari nilai aa dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Pakai logika grafik parabola",
                "rows": [
                    {"tex": r"f(x) = x^2 + ax + (a - 1)", "size": "lg", "color": "gold"},
                ],
                "svg_extra": SVG_PARABOLA_16,
                "note": "Terbuka ke atas: angka 1 di antara akar ⇔ f(1) < 0.",
                "vo": "Nggak usah ribet bongkar panjang. Karena koefisien eks kuadrat positif, parabolanya senyum ke atas. Supaya angka satu kejepit di antara kedua akar, posisi grafiknya di eks sama dengan satu wajib di bawah sumbu eks, alias ef satu kurang dari nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Substitusi x = 1 ke f(x)",
                "rows": [
                    {"tex": r"1^2 + a(1) + (a - 1) < 0", "size": "lg", "color": "text"},
                    {"tex": r"2a < 0 \;\Rightarrow\; a < 0", "size": "xl", "color": "accent", "cue": "hilang"},
                ],
                "note": "Cek faktor: (x + 1)(x + a − 1) = 0 ⇒ akar −1 dan 1 − a.",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Langsung masukin eks sama dengan satu. Satu ditambah aa ditambah aa dikurangi satu kurang dari nol. Satunya hilang, sisa dua aa kurang dari nol, jadi aa kurang dari nol. Bonus, persamaan ini juga bisa difaktorkan langsung jadi negatif satu dan satu dikurangi aa.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Awas jebakan koreksi buku!",
                "rows": [
                    {"tex": r"D = (a - 2)^2 > 0", "size": "lg", "color": "gold"},
                    {"tex": r"a \ne 2 \quad (\text{bukan } a \ne -2)", "size": "md", "color": "text", "cue": "bukan"},
                ],
                "trap": "Koreksi buku: (a − 2)² > 0 → a ≠ 2. Jangan kepancing opsi E!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Awas jebakan opsi E! Di buku tertulis aa tidak sama dengan negatif dua, padahal dari aa dikurangi dua kuadrat lebih dari nol, yang benar aa tidak sama dengan dua, bukan negatif dua. Karena dua di luar aa kurang dari nol, syaratnya tetap aa kurang dari nol.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Nilai a yang memenuhi",
                "rows": [
                    {"tex": r"a < 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"a < 0",
                "trick": "Angka k di antara akar parabola terbuka ke atas? Cukup cek f(k) < 0!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jadi jawabannya B, aa kurang dari nol. Trik kilatnya, kalau ada angka ka kejepit di antara akar parabola yang terbuka ke atas, cukup uji ef ka kurang dari nol!",
            },
        ],
        "seo_titles": [
            "Syarat Akar Persamaan Kuadrat Mengapit Angka 1 | Latihan TKA Matematika SMA",
            "Trik Grafik f(k) Negatif Untuk Posisi Akar Kuadrat | Latihan UTBK-SNBT",
            "Menentukan Nilai a Saat Satu Akar di Atas dan Bawah 1 | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini menunjukkan cara cepat menentukan batas koefisien saat dua akar persamaan kuadrat mengapit sebuah bilangan untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Visualisasi grafik parabola dan syarat f(1) < 0 ini melatih intuisi fungsi yang sering berguna pada Penalaran Matematika dan Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita memakai sifat parabola terbuka ke atas sehingga cukup menguji f(1) < 0, lalu meluruskan salah ketik syarat diskriminan a ≠ −2 pada buku sumber.",
        "seo_tags": "posisi akar persamaan kuadrat, akar mengapit bilangan, grafik parabola, f(k) kurang dari 0, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Nggak usah panjang-panjang! Karena parabola senyum ke atas, angka 1 kejepit akar cukup cek f(1) < 0.",
        "emphasis": r"^(senyum|kejepit|hilang|bukan|jebakan|jawabannya|trik|kilatnya|b)[.,!?]?$",
    },
]


def ensure_shared_assets(lesson_dir: Path) -> None:
    assets_dir = lesson_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    pairs: list[tuple[Path, Path]] = [
        (ROOT / "runtime" / "vendor" / "gsap.min.js", assets_dir / "gsap.min.js"),
        (ROOT / "runtime" / "motion.js", assets_dir / "motion.js"),
        (ROOT / "runtime" / "fonts" / "InterVariable.woff2", assets_dir / "fonts" / "InterVariable.woff2"),
        (ROOT / "assets" / PRESENTER, assets_dir / PRESENTER),
    ]
    katex_root = ROOT / "katex"
    for p in katex_root.rglob("*"):
        if p.is_file():
            pairs.append((p, assets_dir / "katex" / p.relative_to(katex_root)))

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


def decode_mono(mp3_path: Path, sr: int = SR) -> np.ndarray:
    tmp_wav = mp3_path.parent / f".{mp3_path.stem}.dec.wav"
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(mp3_path), "-ar", str(sr), "-ac", "1", str(tmp_wav)],
            check=True,
        )
        arr, _ = sf.read(str(tmp_wav), dtype="float32")
        if arr.ndim > 1:
            arr = arr.mean(axis=1)
        return arr
    finally:
        if tmp_wav.exists():
            tmp_wav.unlink()


def apply_fade(seg: np.ndarray, fade_in_ms: float = 4.0, fade_out_ms: float = 28.0) -> np.ndarray:
    out = seg.copy()
    n_in = min(int(SR * fade_in_ms / 1000.0), len(out) // 4)
    n_out = min(int(SR * fade_out_ms / 1000.0), len(out) // 2)
    if n_in > 1:
        ramp = 0.5 - 0.5 * np.cos(np.linspace(0, math.pi, n_in, dtype=np.float32))
        out[:n_in] *= ramp
    if n_out > 1:
        ramp = 0.5 + 0.5 * np.cos(np.linspace(0, math.pi, n_out, dtype=np.float32))
        out[-n_out:] *= ramp
    return out


def build_audio(q: dict, lesson_dir: Path, skip_tts: bool = False) -> dict:
    audio_dir = lesson_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    vo_txt = audio_dir / "vo.txt"
    vo_mp3 = audio_dir / "vo.mp3"
    lines_path = audio_dir / "vo.lines.json"
    words_path = audio_dir / "vo.words.json"

    script_lines = [q["hook_vo"]] + [s["vo"] for s in q["steps"]]
    vo_txt.write_text("\n".join(script_lines) + "\n", encoding="utf-8")

    if not skip_tts or not (vo_mp3.exists() and lines_path.exists() and words_path.exists()):
        print(f"  [TTS] Generating Gadis VO for contoh-soal-{q['num']:02d}...")
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "edge_vo.py"),
                "--script", str(vo_txt),
                "--out", str(vo_mp3),
                "--presenter", PRESENTER,
                "--rate=+4%",
                "--pitch=+0Hz",
                "--pause", "0.45",
            ],
            check=True,
        )

    lines = json.loads(lines_path.read_text(encoding="utf-8"))
    words = json.loads(words_path.read_text(encoding="utf-8"))
    est_words = [w for w in words if w.get("est")]
    if est_words:
        raise RuntimeError(f"contoh-soal-{q['num']:02d}: found {len(est_words)} estimated word timings!")

    raw = decode_mono(vo_mp3, SR)
    total_samples = len(raw)

    line_word_groups: list[list[dict]] = []
    w_idx = 0
    for i, ln in enumerate(lines):
        next_start = lines[i + 1]["start"] if i + 1 < len(lines) else float("inf")
        group = []
        while w_idx < len(words) and words[w_idx]["start"] < next_start - 0.001:
            group.append(words[w_idx])
            w_idx += 1
        line_word_groups.append(group)
    if w_idx != len(words):
        raise RuntimeError(f"contoh-soal-{q['num']:02d}: unmatched words ({w_idx} vs {len(words)})")

    out_chunks: list[np.ndarray] = []
    new_lines: list[dict] = []
    new_words: list[dict] = []
    cursor_sec = 0.0
    timer_start = 0.0

    for i, ln in enumerate(lines):
        old_start = float(ln["start"])
        old_end = float(ln["end"])
        next_old_start = float(lines[i + 1]["start"]) if i + 1 < len(lines) else total_samples / SR
        max_tail_end = min(total_samples / SR, next_old_start - 0.05)
        slice_start_sec = max(0.0, old_start)
        slice_end_sec = min(max_tail_end, max(old_end + 0.16, old_end))

        new_start = cursor_sec
        offset = new_start - old_start
        new_end = round(old_end + offset, 6)

        if i == 0:
            timer_start = math.ceil(new_end * FPS) / FPS
            max_rel_tail = max(old_end, old_start + (timer_start - new_start))
            slice_end_sec = min(max_tail_end, max(old_end + 0.12, max_rel_tail))
            slice_end_sec = min(slice_end_sec, old_start + (timer_start - new_start))

        s0 = int(round(slice_start_sec * SR))
        s1 = int(round(slice_end_sec * SR))
        seg = apply_fade(raw[s0:s1])
        out_chunks.append(seg)
        cursor_sec += len(seg) / SR

        new_lines.append({"text": ln["text"], "start": round(new_start, 6), "end": new_end})
        for w in line_word_groups[i]:
            new_words.append({
                "word": w["word"],
                "start": round(float(w["start"]) + offset, 6),
                "end": round(float(w["end"]) + offset, 6),
                "est": False,
            })

        if i == 0:
            target_next = timer_start + THINK_SEC
            pad_samples = max(0, int(round((target_next - cursor_sec) * SR)))
            out_chunks.append(np.zeros(pad_samples, dtype=np.float32))
            cursor_sec += pad_samples / SR
        elif i < len(lines) - 1:
            target_next = new_end + INTER_LINE_GAP
            pad_samples = max(0, int(round((target_next - cursor_sec) * SR)))
            out_chunks.append(np.zeros(pad_samples, dtype=np.float32))
            cursor_sec += pad_samples / SR

    last_end = new_lines[-1]["end"]
    duration = math.ceil((last_end + TAIL_HOLD) * FPS) / FPS

    norm_wav = audio_dir / "vo_norm.wav"
    if not skip_tts or not norm_wav.exists():
        stitched = np.concatenate(out_chunks)
        tmp_wav = audio_dir / ".vo_spaced.tmp.wav"
        sf.write(str(tmp_wav), stitched, SR, subtype="PCM_16")
        try:
            subprocess.run(
                [
                    "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                    "-i", str(tmp_wav),
                    "-af", "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad",
                    "-t", f"{duration:.6f}",
                    str(norm_wav),
                ],
                check=True,
            )
        finally:
            if tmp_wav.exists():
                tmp_wav.unlink()

    timing = {
        "duration": duration,
        "voice": VOICE,
        "timerStart": timer_start,
        "thinkSec": THINK_SEC,
        "lines": new_lines,
        "words": new_words,
    }
    (audio_dir / "timing.js").write_text(
        "window.LESSON_TIMING = " + json.dumps(timing, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    return timing


def group_caption_chunks(lines: list[dict], words: list[dict], timer_start: float, duration: float) -> list[dict]:
    chunks: list[dict] = []
    cid = 0
    for i, ln in enumerate(lines):
        tokens = [w for w in words if ln["start"] <= w["start"] < ln["end"] + 0.002]
        groups: list[list[dict]] = []
        cur: list[dict] = []
        chars = 0
        for idx, w in enumerate(tokens):
            txt = w["word"]
            next_chars = chars + (1 if cur else 0) + len(txt)
            if cur and (len(cur) >= 4 or next_chars > 24):
                groups.append(cur)
                cur = []
                chars = 0
            cur.append(w)
            chars += (1 if len(cur) > 1 else 0) + len(txt)
            if re.search(r"[.,!?]$", txt) and idx < len(tokens) - 1:
                groups.append(cur)
                cur = []
                chars = 0
        if cur:
            if len(cur) == 1 and groups and len(groups[-1]) < 5:
                prev_len = sum(len(x["word"]) for x in groups[-1]) + len(groups[-1]) - 1
                if prev_len + 1 + len(cur[0]["word"]) <= 27:
                    groups[-1].append(cur[0])
                else:
                    groups.append(cur)
            else:
                groups.append(cur)

        limit = timer_start if i == 0 else (lines[i + 1]["start"] if i + 1 < len(lines) else duration)
        for g_idx, grp in enumerate(groups):
            g_start = grp[0]["start"]
            g_end = groups[g_idx + 1][0]["start"] if g_idx + 1 < len(groups) else min(limit, grp[-1]["end"] + 0.28)
            g_end = max(g_start + 0.08, g_end)
            chunks.append({"id": cid, "start": round(g_start, 6), "end": round(g_end, 6), "words": grp})
            cid += 1
    return chunks


def escape_attr(s: str) -> str:
    return html_lib.escape(s, quote=True)


def build_html_and_assets(q: dict, lesson_dir: Path, timing: dict) -> None:
    t = THEMES[q["theme"]]
    num_s = f"{q['num']:02d}"
    duration = timing["duration"]
    timer_start = timing["timerStart"]
    lines = timing["lines"]
    words = timing["words"]

    beat_starts = [0.0] + [lines[i]["start"] for i in range(1, len(lines))]
    beat_ends = beat_starts[1:] + [duration]
    chunks = group_caption_chunks(lines, words, timer_start, duration)

    # Consistent vertical layout matching CS1 quiz coordinates, distinct visual skin
    visual_h = 374 if q["num"] == 15 else 358
    answer_top = 286 + visual_h + 24
    answer_h = 1528 - answer_top

    css = f"""@font-face {{
  font-family: "Inter";
  src: url("assets/fonts/InterVariable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: block;
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {t['bg']}; color: {t['text']}; font-family: Inter, system-ui, sans-serif; }}
#main {{
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(ellipse at 86% 10%, {t['glow1']} 0%, transparent 48%),
    radial-gradient(ellipse at 12% 82%, {t['glow2']} 0%, transparent 50%),
    {t['bg']};
}}
/* Distinct dot-matrix background (different from CS1 square line grid) */
.bg-dots {{
  position: absolute; inset: 0; pointer-events: none;
  background-image: radial-gradient(rgba(216,180,254,0.13) 2px, transparent 2px);
  background-size: 40px 40px;
}}

/* Top Header */
.top-bar {{
  position: absolute; z-index: 12; top: 64px; left: 52px; width: 920px; height: 198px;
  display: flex; align-items: center; justify-content: space-between; gap: 20px;
}}
.title-box {{ flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }}
.badge-pill {{
  margin: 0; padding: 8px 20px; border-radius: 12px;
  display: inline-flex; align-items: center; gap: 10px;
  border: 2px solid {t['coral']}; background: {t['gold_soft']}; color: {t['gold']};
  font-size: 25px; font-weight: 850; letter-spacing: .05em; white-space: nowrap;
}}
.badge-dot {{ width: 12px; height: 12px; border-radius: 50%; background: {t['coral']}; display: inline-block; }}
h1 {{
  margin: 0; font-size: 62px; font-weight: 880; line-height: 1.02; letter-spacing: -2.2px;
  color: {t['text']};
}}
/* Circular presenter portrait (distinct from CS1 rounded square) */
.presenter {{
  position: relative; flex: 0 0 186px; width: 186px; height: 186px;
  border-radius: 50%; border: 4px solid {t['gold']};
  background: radial-gradient(circle at 50% 76%, {t['glow1']}, {t['card_inner']} 76%);
  box-shadow: 0 12px 32px rgba(0,0,0,0.48), 0 0 0 6px rgba(192,132,252,0.18);
  overflow: hidden;
}}
.presenter img {{ width: 100%; height: 100%; object-fit: cover; object-position: center top; display: block; }}
.voice {{
  position: absolute; left: 50%; transform: translateX(-50%); bottom: 10px;
  display: flex; gap: 5px; align-items: center;
  padding: 5px 10px; border: 2px solid {t['accent']}; border-radius: 99px; background: {t['card_inner']};
}}
.voice i {{ width: 5px; height: 15px; border-radius: 3px; background: {t['gold']}; transform-origin: center bottom; }}

/* Problem Deck (Top coral accent bar, rounder corners) */
.problem-deck {{
  position: absolute; z-index: 10; top: 286px; left: 52px; width: 920px; height: {visual_h}px;
  border-radius: 34px; border: 2px solid {t['border']}; border-top: 6px solid {t['coral']};
  background: {t['card']};
  box-shadow: 0 18px 44px rgba(0,0,0,0.42);
  padding: 22px 34px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
  overflow: hidden;
}}
.problem-text {{
  margin: 0; font-size: 40px; font-weight: 660; line-height: 1.24; color: {t['text']};
  text-align: center;
}}
.problem-text strong {{ color: {t['gold']}; font-weight: 840; }}
.problem-math {{ font-size: 72px; color: {t['text']}; white-space: nowrap; text-align: center; }}
.chip-row {{ display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }}
.chip {{
  padding: 9px 22px; border-radius: 14px;
  border: 2px solid {t['accent']}; background: {t['accent_soft']}; color: {t['text']};
  font-size: 32px; font-weight: 780;
}}

/* Active Answer/Step Deck (Left violet accent stripe!) */
.answer-deck {{
  position: absolute; z-index: 10; top: {answer_top}px; left: 52px; width: 920px; height: {answer_h}px;
  border-radius: 34px; border: 2px solid {t['border']}; border-left: 8px solid {t['accent']};
  background: {t['card']};
  box-shadow: 0 20px 46px rgba(0,0,0,0.46);
  overflow: hidden;
}}
.scene-clip {{ position: absolute; inset: 0; }}
.step-inner {{
  position: absolute; inset: 0; padding: 28px 34px 28px 36px;
  display: flex; flex-direction: column;
}}
.step-head {{
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 18px;
}}
.step-badge {{
  padding: 8px 18px; border-radius: 99px;
  background: {t['accent_soft']}; border: 2px solid {t['accent']}; color: {t['accent']};
  font-size: 25px; font-weight: 860; letter-spacing: .05em; white-space: nowrap;
}}
.step-title {{
  flex: 1; margin: 0; font-size: 40px; font-weight: 830; letter-spacing: -1px;
  color: {t['text']}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.options-wrap {{ flex: 1; display: flex; flex-direction: column; justify-content: center; }}
.options {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 0; padding: 0; list-style: none;
}}
.options.stack {{ grid-template-columns: 1fr; gap: 14px; }}
.options li {{
  display: flex; align-items: center; gap: 20px; padding: 16px 24px;
  border: 2px solid {t['border']}; border-radius: 22px; background: {t['card_inner']};
  font-size: 50px; font-weight: 780; color: {t['text']};
}}
.options.stack li {{ padding: 13px 24px; font-size: 44px; }}
.options b {{
  display: grid; place-items: center; flex: 0 0 58px; height: 58px; border-radius: 50%;
  font-size: 36px; font-weight: 880;
  color: {t['ans_num_fg']}; background: {t['gold']}; border: 2px solid {t['coral']};
}}
.options .opt-tex {{ white-space: nowrap; }}

.rows-area {{
  position: relative; flex: 1;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 38px;
}}
.rows-area.has-svg {{ gap: 18px; justify-content: center; }}
.diag-svg {{ width: 812px; height: auto; display: block; flex-shrink: 0; }}
.formula-row {{
  width: 100%; display: flex; align-items: center; justify-content: center; text-align: center;
  white-space: nowrap; color: {t['text']}; font-size: 72px;
}}
.formula-row.xl {{ font-size: 86px; }}
.formula-row.lg {{ font-size: 72px; }}
.formula-row.md {{ font-size: 58px; }}
.formula-row.c-accent {{ color: {t['accent']}; }}
.formula-row.c-gold {{ color: {t['gold']}; }}
.formula-row.c-text {{ color: {t['text']}; }}
.katex {{ font-size: 1em; }}

.note-box {{
  margin-top: 12px; padding: 15px 22px; border-radius: 18px;
  border-left: 6px solid {t['accent']}; background: {t['card_inner']};
  font-size: 34px; font-weight: 680; line-height: 1.28; color: {t['muted']}; text-align: center;
}}
.trap-box {{
  margin-top: 12px; padding: 15px 22px; border-radius: 18px;
  border: 2px solid {t['trap_border']}; background: {t['trap_bg']};
  font-size: 32px; font-weight: 760; line-height: 1.28; color: {t['trap']}; text-align: center;
}}
.answer-banner {{
  display: inline-flex; align-items: center; justify-content: center; align-self: center; gap: 20px;
  padding: 16px 36px; border-radius: 24px;
  background: {t['accent_soft']}; border: 3px solid {t['accent']};
  font-size: 54px; font-weight: 860; color: {t['text']}; margin-top: 6px;
}}
.answer-banner b {{
  display: grid; place-items: center; width: 66px; height: 66px; border-radius: 50%;
  background: {t['ans_num_bg']}; color: {t['ans_num_fg']}; font-size: 44px; font-weight: 900;
}}
.trick-box {{
  margin-top: 14px; padding: 18px 24px; border-radius: 20px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
  font-size: 33px; font-weight: 740; line-height: 1.3; color: {t['gold']}; text-align: center;
}}
.trick-box strong {{ color: {t['text']}; letter-spacing: .04em; margin-right: 6px; }}

/* Hand-drawn SVG annotation layer (rose-coral marker stroke) */
.scribble {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 6; }}
.scribble path {{
  fill: none; stroke: {t['ink_alt']}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round;
  stroke-dasharray: 100 120; stroke-dashoffset: 110;
}}

/* Countdown timer */
#timer {{
  position: absolute; z-index: 20; top: 1544px; left: 52px; width: 920px;
  padding: 14px 24px 16px; border-radius: 22px;
  border: 2px solid {t['coral']}; background: {t['gold_soft']};
}}
.timer-row {{ display: flex; align-items: center; justify-content: space-between; font-size: 28px; font-weight: 840; color: {t['gold']}; letter-spacing: .06em; }}
#seconds {{ font-size: 44px; font-variant-numeric: tabular-nums; color: {t['text']}; }}
.timer-track {{ margin-top: 10px; height: 13px; border-radius: 99px; background: rgba(255,255,255,0.14); overflow: hidden; }}
#timer-fill {{ width: 100%; height: 100%; background: linear-gradient(90deg, {t['coral']}, {t['accent']}); transform-origin: left center; }}
#timer p {{ margin: 8px 0 0; font-size: 26px; font-weight: 680; color: {t['muted']}; text-align: center; }}

/* Caption bar */
#captions {{
  position: absolute; z-index: 30; top: 1572px; left: 52px; width: 920px; height: 132px;
  display: flex; align-items: center; justify-content: center;
}}
.cap-clip {{
  position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
}}
.cap-clip > div {{
  padding: 14px 28px; border-radius: 22px;
  background: rgba(18, 12, 29, 0.95); border: 2px solid {t['accent']};
  font-size: 48px; font-weight: 780; line-height: 1.22; color: {t['text']};
  text-align: center; box-shadow: 0 12px 28px rgba(0,0,0,0.48);
}}
.cap-clip span {{ display: inline-block; }}

/* Bottom progress bar */
.progress {{
  position: absolute; z-index: 35; top: 1734px; left: 52px; width: 920px; height: 9px;
  border-radius: 99px; background: rgba(255,255,255,0.14); overflow: hidden;
}}
#progress-fill {{ width: 100%; height: 100%; background: linear-gradient(90deg, {t['accent']}, {t['coral']}); transform-origin: left center; }}
"""

    prob_chips_html = "".join(
        f'<span class="chip" data-tex="{escape_attr(c)}"></span>' for c in q.get("problem_chips", [])
    )
    prob_math_html = f'<div class="problem-math" data-tex="{escape_attr(q["problem_tex"])}"></div>' if q.get("problem_tex") else ""
    problem_html = f"""<section class="problem-deck">
  <p class="problem-text">{q['problem_text']}</p>
  {prob_math_html}
  {f'<div class="chip-row">{prob_chips_html}</div>' if prob_chips_html else ''}
</section>"""

    scenes_html: list[str] = []
    opt_cls = "options stack" if q.get("options_layout") == "stack" else "options"
    opts_li = "".join(
        f'<li><b>{lbl}</b><span class="opt-tex" data-tex="{escape_attr(tex)}"></span></li>'
        for lbl, tex in q["options"]
    )
    scenes_html.append(
        f"""<section id="beat-0" class="clip scene-clip" data-start="0" data-duration="{beat_ends[0]:.6f}" data-track-index="1" data-track-kind="graphics">
  <div class="step-inner">
    <div class="step-head">
      <span class="step-badge">PILIH JAWABAN</span>
      <h2 class="step-title">Coba hitung dalam 12 detik!</h2>
    </div>
    <div class="options-wrap">
      <ul class="{opt_cls}" aria-label="Pilihan jawaban">{opts_li}</ul>
    </div>
  </div>
</section>"""
    )

    for s_idx, step in enumerate(q["steps"], start=1):
        rows_markup = []
        for r_idx, row in enumerate(step["rows"]):
            rid = f"s{s_idx}-r{r_idx}"
            rows_markup.append(
                f'<div id="{rid}" class="formula-row {row.get("size","lg")} c-{row.get("color","text")}" data-tex="{escape_attr(row["tex"])}"></div>'
            )
        svg_part = ""
        area_cls = "rows-area"
        if step.get("svg_extra"):
            area_cls = "rows-area has-svg"
            svg_part = f'<div id="s{s_idx}-svg" class="svg-wrap">{step["svg_extra"]}</div>'
        extra = ""
        if "answer_letter" in step:
            extra += f'<div id="s{s_idx}-ans" class="answer-banner"><b>{step["answer_letter"]}</b><span data-tex="{escape_attr(step["answer_text"])}"></span></div>'
        if "trap" in step:
            extra += f'<div id="s{s_idx}-note" class="trap-box">⚠ {html_lib.escape(step["trap"])}</div>'
        elif "note" in step:
            extra += f'<div id="s{s_idx}-note" class="note-box">{html_lib.escape(step["note"])}</div>'
        if "trick" in step:
            extra += f'<div id="s{s_idx}-trick" class="trick-box"><strong>TRIK KILAT:</strong> {html_lib.escape(step["trick"])}</div>'

        dur_s = beat_ends[s_idx] - beat_starts[s_idx]
        scenes_html.append(
            f"""<section id="beat-{s_idx}" class="clip scene-clip" data-start="{beat_starts[s_idx]:.6f}" data-duration="{dur_s:.6f}" data-track-index="1" data-track-kind="graphics">
  <div class="step-inner">
    <div class="step-head">
      <span class="step-badge">{html_lib.escape(step['label'])}</span>
      <h2 class="step-title">{html_lib.escape(step['heading'])}</h2>
    </div>
    <div class="{area_cls}">
      {''.join(rows_markup)}
      {svg_part}
      <svg class="scribble" id="scrib-{s_idx}" viewBox="0 0 852 600" aria-hidden="true"><path id="ink-{s_idx}" pathLength="100" d="M 100 100 L 200 100"/></svg>
    </div>
    {extra}
  </div>
</section>"""
        )

    cap_html_parts: list[str] = []
    for c in chunks:
        spans = " ".join(
            f'<span id="w-{c["id"]}-{j}">{html_lib.escape(w["word"])}</span>'
            for j, w in enumerate(c["words"])
        )
        cdur = c["end"] - c["start"]
        cap_html_parts.append(
            f'<div id="cap-{c["id"]}" class="clip cap-clip" data-start="{c["start"]:.6f}" data-duration="{cdur:.6f}" data-track-index="3" data-track-kind="captions"><div>{spans}</div></div>'
        )

    title_html = "<br>".join(q["title_lines"])
    index_html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Bab 5 Contoh 2 Soal {num_s} · {html_lib.escape(q['short_topic'])}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>{css}</style>
</head>
<body>
  <main id="main" data-composition-id="main" data-width="1080" data-height="1920" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-dots" data-layout-ignore></div>

    <header class="top-bar">
      <div class="title-box">
        <p class="badge-pill"><span class="badge-dot"></span>BAB 5 · CONTOH 2 · NO. {num_s}</p>
        <h1>{title_html}</h1>
      </div>
      <div class="presenter">
        <img src="assets/{PRESENTER}" alt="Presenter">
        <div class="voice" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
    </header>

    {problem_html}

    <article class="answer-deck">
      {''.join(scenes_html)}
    </article>

    <div id="timer">
      <div class="timer-row"><span>WAKTU BERPIKIR</span><strong id="seconds">12</strong></div>
      <div class="timer-track"><div id="timer-fill"></div></div>
      <p>Butuh waktu lagi? Pause dulu.</p>
    </div>

    <div id="captions" aria-hidden="true">{''.join(cap_html_parts)}</div>
    <div class="progress" aria-hidden="true"><div id="progress-fill"></div></div>

    <audio id="voiceover" class="clip" src="audio/vo_norm.wav" data-start="0" data-duration="{duration:.6f}" data-track-index="4" data-volume="1"></audio>
  </main>
  <script src="assets/gsap.min.js"></script>
  <script src="assets/katex/katex.min.js"></script>
  <script src="assets/motion.js"></script>
  <script src="lesson-data.js"></script>
  <script src="lesson.js"></script>
</body>
</html>
"""
    (lesson_dir / "index.html").write_text(index_html, encoding="utf-8")

    lesson_data = {
        "fps": FPS,
        "duration": duration,
        "timerStart": timer_start,
        "thinkSec": THINK_SEC,
        "beatStarts": beat_starts,
        "beatEnds": beat_ends,
        "emphasis": q["emphasis"],
        "textColor": t["text"],
        "capHi": t["cap_hi"],
        "steps": [
            {
                "index": i,
                "rows": [
                    {"id": f"s{i}-r{j}", "cue": r.get("cue")}
                    for j, r in enumerate(s["rows"])
                ],
                "scribble": s.get("scribble"),
                "hasSvg": bool(s.get("svg_extra")),
                "hasAns": "answer_letter" in s,
                "hasNote": ("note" in s) or ("trap" in s),
                "hasTrick": "trick" in s,
            }
            for i, s in enumerate(q["steps"], start=1)
        ],
        "lines": lines,
        "words": words,
        "captions": chunks,
    }
    (lesson_dir / "lesson-data.js").write_text(
        "window.LESSON_DATA = " + json.dumps(lesson_data, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    lesson_js = """'use strict';
window.__ready = (async () => {
  const D = window.LESSON_DATA;
  const fps = D.fps || 30;
  const F = s => Math.round(s * fps);

  document.querySelectorAll('[data-tex]').forEach(el => {
    katex.render(el.dataset.tex, el, { throwOnError: true, strict: 'error', displayMode: false });
    const k = el.querySelector('.katex');
    if (k) k.setAttribute('data-layout-allow-overlap', 'true');
  });

  await document.fonts.ready;
  await Promise.all(Array.from(document.images, img => img.complete ? Promise.resolve() : img.decode().catch(() => {})));

  // Auto-fit wide equations cleanly (keep comfortable mobile floor)
  document.querySelectorAll('.problem-math, .formula-row').forEach(el => {
    const k = el.querySelector('.katex');
    if (!k) return;
    const avail = el.clientWidth - 18;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(el).fontSize);
      el.style.fontSize = Math.max(40, base * avail / w) + 'px';
    }
  });
  // Auto-fit option formulas
  document.querySelectorAll('.options .opt-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const li = el.closest('li');
    if (!k || !li) return;
    const avail = li.clientWidth - 118;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(li).fontSize);
      el.style.fontSize = Math.max(30, base * avail / w) + 'px';
    }
  });

  // Measure scribble paths AFTER KaTeX rendering and BEFORE Motion hides scenes
  const measuredPaths = {};
  D.steps.forEach(st => {
    const beatEl = document.getElementById('beat-' + st.index);
    const area = beatEl ? beatEl.querySelector('.rows-area') : null;
    const svg = document.getElementById('scrib-' + st.index);
    if (!area || !svg || !st.scribble) return;
    const aRect = area.getBoundingClientRect();
    const w = Math.max(1, aRect.width);
    const h = Math.max(1, aRect.height);
    svg.setAttribute('viewBox', '0 0 ' + w.toFixed(1) + ' ' + h.toFixed(1));
    const rowObj = st.rows[Math.min(st.scribble.target || 0, st.rows.length - 1)];
    const targetEl = document.getElementById(rowObj.id);
    const kEl = targetEl ? targetEl.querySelector('.katex') : null;
    if (!kEl) return;
    const r = kEl.getBoundingClientRect();
    const x1 = r.left - aRect.left;
    const x2 = r.right - aRect.left;
    const y1 = r.top - aRect.top;
    const y2 = r.bottom - aRect.top;
    const pathEl = document.getElementById('ink-' + st.index);
    if (!pathEl) return;
    if (st.scribble.kind === 'oval') {
      const padX = 28, padY = 18;
      const lx = Math.max(8, x1 - padX), rx = Math.min(w - 8, x2 + padX);
      const ty = Math.max(8, y1 - padY), by = Math.min(h - 8, y2 + padY);
      const rCorner = Math.min(28, (by - ty) * 0.42, (rx - lx) * 0.16);
      const mx = (lx + rx) / 2;
      pathEl.setAttribute('d',
        'M ' + (lx + rCorner) + ' ' + ty +
        ' Q ' + mx + ' ' + (ty - 5) + ' ' + (rx - rCorner) + ' ' + (ty + 1) +
        ' Q ' + (rx + 4) + ' ' + (ty + 2) + ' ' + rx + ' ' + (ty + rCorner) +
        ' L ' + (rx - 1) + ' ' + (by - rCorner) +
        ' Q ' + (rx + 2) + ' ' + (by + 4) + ' ' + (rx - rCorner) + ' ' + by +
        ' Q ' + mx + ' ' + (by + 5) + ' ' + (lx + rCorner) + ' ' + (by - 1) +
        ' Q ' + (lx - 4) + ' ' + (by - 2) + ' ' + lx + ' ' + (by - rCorner) +
        ' L ' + (lx + 1) + ' ' + (ty + rCorner) +
        ' Q ' + (lx - 2) + ' ' + (ty - 3) + ' ' + (lx + rCorner + 10) + ' ' + ty
      );
    } else {
      const lx = Math.max(12, x1 + 6), rx = Math.min(w - 12, x2 - 6);
      const yy = Math.min(h - 10, y2 + 10);
      pathEl.setAttribute('d', 'M ' + lx + ' ' + yy + ' Q ' + ((lx+rx)/2) + ' ' + (yy+8) + ' ' + rx + ' ' + (yy-2));
    }
    measuredPaths[st.index] = true;
  });

  const M = Motion.film({ fps, duration: D.duration, width: 1080, height: 1920 });
  window.LESSON_M = M;

  function cueFrame(lineIdx, token, fallbackFrame) {
    if (!token) return fallbackFrame;
    const ln = D.lines[lineIdx];
    if (!ln) return fallbackFrame;
    const tok = token.toLowerCase();
    const hit = D.words.find(w =>
      w.start >= ln.start - 0.01 && w.start < ln.end + 0.01 &&
      w.word.toLowerCase().replace(/[.,!?]+$/g, '') === tok
    );
    return hit ? F(hit.start) : fallbackFrame;
  }

  function enter(el, f, dy = 14) {
    M.show(el, f);
    M.kf(el, 'opacity', [[f, 0], [f + 8, 1, 'softLand']]);
    M.kf(el, 'y', [[f, dy], [f + 10, 0, 'softLand']]);
  }

  // Scenes visibility
  for (let i = 0; i < D.beatStarts.length; i++) {
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    M.show(`#beat-${i}`, a, b);
  }

  // Timer during thinking pause right after Beat 0 speech
  const tStart = F(D.timerStart);
  const tEnd = F(D.beatStarts[1]);
  M.show('#timer', tStart, tEnd);
  M.kf('#timer-fill', 'scaleX', [[tStart, 1], [tEnd, 0, 'cruise']]);
  M.kf('#seconds', 'textContent', [[tStart, D.thinkSec], [tEnd, 0]], {
    step: fps, ease: 'cruise', fmt: v => String(Math.max(0, Math.round(v)))
  });

  // Steps animation (crisp reveals so all elements are settled well before beat end)
  D.steps.forEach(st => {
    const i = st.index;
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    const maxSafe = Math.max(a + 18, Math.round(a + (b - a) * 0.68));
    let lastReveal = a + 6;
    st.rows.forEach((r, idx) => {
      const f = idx === 0 ? a + 3 : Math.min(maxSafe - 16, cueFrame(i, r.cue, a + Math.round((b - a) * 0.30)));
      enter(`#${r.id}`, f, 12);
      lastReveal = Math.max(lastReveal, f);
    });
    if (st.hasSvg) {
      const sf = Math.min(maxSafe - 14, a + 10);
      enter(`#s${i}-svg`, sf, 12);
      lastReveal = Math.max(lastReveal, sf);
    }
    if (st.hasAns) {
      const af = Math.min(maxSafe - 10, cueFrame(i, 'jawabannya', lastReveal + 10));
      enter(`#s${i}-ans`, af, 14);
      lastReveal = Math.max(lastReveal, af);
    }
    if (st.hasNote) {
      enter(`#s${i}-note`, Math.min(maxSafe, lastReveal + 8), 8);
    }
    if (st.hasTrick) {
      const tf = Math.min(Math.round(a + (b - a) * 0.72), cueFrame(i, 'trik', lastReveal + 14));
      enter(`#s${i}-trick`, tf, 10);
    }
    if (measuredPaths[i]) {
      const drawAt = Math.min(Math.round(a + (b - a) * 0.62), lastReveal + 4);
      M.kf('#ink-' + i, 'strokeDashoffset', [[a, 110], [Math.max(a + 1, drawAt - 1), 110], [drawAt + 12, 0, 'glide']]);
    }
  });

  // Presenter speaking indicator bars from WordBoundary
  document.querySelectorAll('.voice i').forEach((bar, index) => {
    const levels = new Map([[0, 0.25]]);
    D.words.forEach((w, i) => {
      const a = F(w.start), z = F(w.end);
      if (z - a < 2) return;
      levels.set(a, 0.25);
      levels.set(Math.round((a + z) / 2), 0.48 + ((i + index * 3) % 5) * 0.11);
      levels.set(z, 0.25);
    });
    levels.set(F(D.duration), 0.25);
    M.kf(bar, 'scaleY', [...levels].sort(([x], [y]) => x - y));
  });

  // Word-synced captions
  const emphRe = new RegExp(D.emphasis, 'i');
  D.captions.forEach(c => {
    M.show(`#cap-${c.id}`, F(c.start), F(c.end));
    c.words.forEach((w, j) => {
      const a = F(w.start);
      const z = Math.max(a + 1, F(w.end));
      const hi = emphRe.test(w.word) ? D.capHi : '#fde68a';
      M.kf(`#w-${c.id}-${j}`, 'color', [
        [0, D.textColor],
        [Math.max(0, a - 1), D.textColor],
        [a, hi],
        [z, hi],
        [z + 1, D.textColor],
      ]);
    });
  });

  // Bottom progress bar
  M.kf('#progress-fill', 'scaleX', [[0, 0], [F(D.duration), 1, 'cruise']]);

  window.addEventListener('hf-seek', e => M.seek(e.detail.time));
  M.seek(0);
  window.__timelines = window.__timelines || {};
  window.__timelines.main = M.tl;

  window.__qa = () => {
    const issues = [];
    document.querySelectorAll('.problem-math, .formula-row').forEach(el => {
      const k = el.querySelector('.katex');
      if (!k) return;
      const rw = k.getBoundingClientRect().width;
      const cw = el.clientWidth;
      if (rw > cw + 2) issues.push({ id: el.id || el.className, katexW: Math.round(rw), boxW: cw });
    });
    return { issues, duration: D.duration, timerStart: D.timerStart };
  };
})();
"""
    (lesson_dir / "lesson.js").write_text(lesson_js, encoding="utf-8")

    # Thumbnails (static HTML, NO data-composition-id)
    for vertical in (True, False):
        w, hh = (1080, 1920) if vertical else (1280, 720)
        fname = "thumb-vertical.html" if vertical else "thumb-youtube.html"
        t_html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Thumbnail Contoh 2 Soal {num_s}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>
    @font-face {{ font-family: Inter; src: url('assets/fonts/InterVariable.woff2'); font-weight: 100 900; font-display: block; }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; width: {w}px; height: {hh}px; overflow: hidden; background: {t['bg']}; color: {t['text']}; font-family: Inter, system-ui, sans-serif; }}
    #stage {{
      position: relative; width: {w}px; height: {hh}px; overflow: hidden;
      background:
        radial-gradient(ellipse at 86% 18%, {t['glow1']} 0%, transparent 56%),
        radial-gradient(ellipse at 10% 85%, {t['glow2']} 0%, transparent 58%),
        {t['bg']};
      padding: {'82px 60px' if vertical else '46px 56px'};
      display: flex; flex-direction: column;
    }}
    .dots {{
      position: absolute; inset: 0; pointer-events: none;
      background-image: radial-gradient(rgba(216,180,254,0.13) 2px, transparent 2px);
      background-size: 40px 40px;
    }}
    .pill {{
      display: inline-flex; align-items: center; gap: 12px; align-self: flex-start; margin: 0;
      padding: {'12px 26px' if vertical else '9px 22px'}; border-radius: 14px;
      background: {t['gold_soft']}; border: 3px solid {t['coral']}; color: {t['gold']};
      font-size: {'30px' if vertical else '22px'}; font-weight: 860; letter-spacing: .06em; z-index: 10;
    }}
    .dot {{ width: 14px; height: 14px; border-radius: 50%; background: {t['coral']}; display: inline-block; }}
    h1 {{
      margin: {'26px 0 12px' if vertical else '20px 0 10px'};
      font-size: {'104px' if vertical else '74px'}; font-weight: 900; line-height: 1.02; letter-spacing: -3px;
      max-width: {'960px' if vertical else '710px'}; z-index: 10;
    }}
    .sub {{
      margin: 0; font-size: {'44px' if vertical else '33px'}; font-weight: 780; color: {t['accent']};
      max-width: {'960px' if vertical else '690px'}; z-index: 10;
    }}
    .person {{
      position: absolute; z-index: 5; object-fit: contain; object-position: center bottom;
      {'left: 50%; transform: translateX(-50%); top: 640px; width: 820px; height: 920px;' if vertical else 'right: 18px; top: 44px; width: 520px; height: 676px;'}
    }}
    .card-wrap {{
      {'position: absolute; left: 60px; right: 60px; bottom: 132px; z-index: 10; margin-top: 112px;' if vertical else 'position: relative; z-index: 10; margin-top: auto; max-width: 720px;'}
    }}
    .card {{
      background: {t['card']}; border: 3px solid {t['accent']}; border-top: 8px solid {t['coral']}; border-radius: 32px;
      padding: {'42px 34px' if vertical else '26px 32px'};
      box-shadow: 0 24px 56px rgba(0,0,0,0.54); text-align: center;
    }}
    .math {{ font-size: {'72px' if vertical else '52px'}; color: {t['gold']}; white-space: nowrap; }}
    .katex {{ font-size: 1em; }}
    .cta {{
      margin: {'24px 0 0' if vertical else '14px 0 0'};
      font-size: {'38px' if vertical else '28px'}; font-weight: 800; color: {t['text']};
    }}
    .foot {{
      position: absolute; left: {'60px' if vertical else '56px'}; bottom: {'48px' if vertical else '22px'};
      font-size: {'27px' if vertical else '20px'}; font-weight: 700; color: {t['muted']}; z-index: 12;
    }}
  </style>
</head>
<body>
  <main id="stage">
    <div class="dots"></div>
    <p class="pill"><span class="dot"></span>BAB 5 · CONTOH 2 · NO. {num_s}</p>
    <h1>{title_html}</h1>
    <p class="sub">{html_lib.escape(q['thumb_sub'])}</p>
    <img class="person" src="assets/{PRESENTER}" alt="">
    <div class="card-wrap">
      <div class="card">
        <div class="math" id="f"></div>
        <p class="cta">Bisa jawab dalam 12 detik?</p>
      </div>
    </div>
    <div class="foot">Jenis Akar Persamaan Kuadrat · Matematika SMA</div>
  </main>
  <script src="assets/katex/katex.min.js"></script>
  <script>
    const el = document.getElementById('f');
    katex.render({json.dumps(q['thumb_tex'])}, el, {{ throwOnError: true }});
    const k = el.querySelector('.katex');
    if (k) {{
      const avail = el.clientWidth - 20;
      const kw = k.getBoundingClientRect().width;
      if (avail > 0 && kw > avail) el.style.fontSize = Math.max(34, parseFloat(getComputedStyle(el).fontSize) * avail / kw) + 'px';
    }}
    window.__ready = document.fonts.ready;
  </script>
</body>
</html>
"""
        (lesson_dir / fname).write_text(t_html, encoding="utf-8")

    # SEO metadata .txt (tanpa membocorkan jawaban akhir)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for t_str in q["seo_titles"]:
        assert len(t_str) <= 100, f"Title too long ({len(t_str)}): {t_str}"
        assert "<" not in t_str and ">" not in t_str
    meta = f"""PILIHAN JUDUL
1. {q['seo_titles'][0]}
2. {q['seo_titles'][1]}
3. {q['seo_titles'][2]}

DESKRIPSI
{q['seo_open']}

{q['seo_summary']} Coba jawab dulu selama hitung mundur 12 detik sebelum lihat pembahasan dan trik kilatnya di video!

Sumber: Big Book Matematika SMA (bab-05-persamaan-kuadrat.pdf), CONTOH SOAL & PEMBAHASAN - 2, Nomor {q['num']}, halaman cetak {q['page']}. Ini adalah materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

TAG
{q['seo_tags']}

HASHTAG
#PersamaanKuadrat #JenisAkar #MatematikaSMA #Shorts

CAPTION REELS/TIKTOK
{q['tiktok_cap']}

ASET
contoh-soal-{num_s}.mp4
thumbnail-contoh-soal-{num_s}-youtube.png
thumbnail-contoh-soal-{num_s}-vertical.png

TEKNIS
HyperFrames 0.10.85 · 1080×1920 · 30 fps
Tema: Orchid Violet & Apricot Coral (berbeda dari Contoh Soal & Pembahasan 1)
Narasi: {VOICE}, rate +4%, pitch +0Hz
Durasi: {duration:.3f} detik ({round(duration * FPS)} frame)
"""
    (OUT_DIR / f"contoh-soal-{num_s}.txt").write_text(meta, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--soal", type=int, nargs="*", help="Specific question numbers (12..16)")
    ap.add_argument("--all", action="store_true", help="Build all 5 questions (12..16)")
    ap.add_argument("--skip-audio", action="store_true", help="Reuse existing vo.mp3/vo.words.json/vo_norm.wav")
    args = ap.parse_args()

    selected = list(range(12, 17)) if args.all else (args.soal or [])
    if not selected:
        ap.error("Specify --soal <nums...> or --all")

    q_map = {q["num"]: q for q in QUESTIONS}
    for n in selected:
        q = q_map[n]
        lesson_dir = BAB_DIR / f"contoh-soal-{n:02d}"
        lesson_dir.mkdir(parents=True, exist_ok=True)
        print(f"=== Building contoh-soal-{n:02d}: {q['short_topic']} ===")
        ensure_shared_assets(lesson_dir)
        timing = build_audio(q, lesson_dir, skip_tts=args.skip_audio)
        build_html_and_assets(q, lesson_dir, timing)
        print(f"  [OK] duration={timing['duration']:.3f}s timerStart={timing['timerStart']:.3f}s words={len(timing['words'])}")


if __name__ == "__main__":
    main()
