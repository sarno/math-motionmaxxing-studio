#!/usr/bin/env python3
"""build_bab05_contoh_soal_3.py - Generate 7 portrait quiz videos (HyperFrames + Gadis TTS + offline KaTeX)
for Bab 5 Persamaan Kuadrat: CONTOH SOAL & PEMBAHASAN - 3 (No. 17-23, halaman cetak 101-106).

Tema visual berbeda dari Contoh Soal & Pembahasan 1 (mint/sky + grid kotak)
dan Contoh Soal & Pembahasan 2 (orchid violet/coral + dot-matrix):
  Obsidian Blueprint — Signal Amber & Electric Lime + diagonal blueprint hatch,
  bottom amber deck bar, right lime accent bar, arched presenter portrait, dan coretan amber.

Usage:
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_3.py --soal 17
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_3.py --all
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_3.py --all --skip-audio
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

# Distinct visual theme for Contoh Soal & Pembahasan - 3 (Obsidian Blueprint: Signal Amber & Electric Lime)
THEMES = {
    "blueprint": {
        "bg": "#0a0c11",
        "glow1": "#3b2708",
        "glow2": "#182e10",
        "card": "#141822",
        "card_inner": "#0d1017",
        "border": "#333c4f",
        "accent": "#a3e635",
        "accent_soft": "#1b2a10",
        "gold": "#fbbf24",
        "gold_soft": "#2f2209",
        "amber": "#f59e0b",
        "trap": "#fca5a5",
        "trap_bg": "#311315",
        "trap_border": "#ef4444",
        "text": "#f8fafc",
        "muted": "#cbd5e1",
        "ink": "#fbbf24",
        "ink_alt": "#fbbf24",
        "ans_num_bg": "#a3e635",
        "ans_num_fg": "#0b1206",
        "cap_hi": "#facc15",
    },
}

SVG_INVERSE_20 = """
<svg class="diag-svg" viewBox="0 0 820 198" role="img" aria-label="Diagram invers akar tambah 2 menjadi substitusi x kurang 2">
  <rect x="26" y="42" width="246" height="106" rx="18" fill="#1b2a10" stroke="#a3e635" stroke-width="3.5"/>
  <text x="149" y="84" text-anchor="middle" fill="#cbd5e1" font-size="24" font-weight="800">AKAR BARU</text>
  <text x="149" y="128" text-anchor="middle" fill="#a3e635" font-size="38" font-weight="900">y = x + 2</text>

  <line x1="288" y1="95" x2="522" y2="95" stroke="#fbbf24" stroke-width="6" stroke-linecap="round"/>
  <polygon points="536,95 508,79 508,111" fill="#fbbf24"/>
  <rect x="336" y="34" width="144" height="44" rx="12" fill="#2f2209" stroke="#f59e0b" stroke-width="2.5"/>
  <text x="408" y="65" text-anchor="middle" fill="#fbbf24" font-size="24" font-weight="900">BALIKKAN</text>

  <rect x="548" y="42" width="246" height="106" rx="18" fill="#2f2209" stroke="#fbbf24" stroke-width="3.5"/>
  <text x="671" y="84" text-anchor="middle" fill="#cbd5e1" font-size="24" font-weight="800">GANTI x JADI</text>
  <text x="671" y="128" text-anchor="middle" fill="#fbbf24" font-size="38" font-weight="900">x − 2</text>

  <text x="410" y="184" text-anchor="middle" fill="#cbd5e1" font-size="24" font-weight="700">substitusi balik langsung ke persamaan awal</text>
</svg>
""".strip()

SVG_INVERSE_21 = """
<svg class="diag-svg" viewBox="0 0 820 206" role="img" aria-label="Diagram invers 2x kurang 2 menjadi y tambah 2 dibagi 2">
  <rect x="20" y="42" width="256" height="110" rx="18" fill="#1b2a10" stroke="#a3e635" stroke-width="3.5"/>
  <text x="148" y="84" text-anchor="middle" fill="#cbd5e1" font-size="24" font-weight="800">AKAR BARU</text>
  <text x="148" y="129" text-anchor="middle" fill="#a3e635" font-size="36" font-weight="900">y = 2x − 2</text>

  <line x1="290" y1="97" x2="520" y2="97" stroke="#fbbf24" stroke-width="6" stroke-linecap="round"/>
  <polygon points="534,97 506,81 506,113" fill="#fbbf24"/>
  <rect x="334" y="34" width="146" height="44" rx="12" fill="#2f2209" stroke="#f59e0b" stroke-width="2.5"/>
  <text x="407" y="65" text-anchor="middle" fill="#fbbf24" font-size="24" font-weight="900">INVERS</text>

  <rect x="546" y="38" width="254" height="118" rx="18" fill="#2f2209" stroke="#fbbf24" stroke-width="3.5"/>
  <text x="673" y="72" text-anchor="middle" fill="#cbd5e1" font-size="23" font-weight="800">NILAI x</text>
  <text x="673" y="107" text-anchor="middle" fill="#fbbf24" font-size="31" font-weight="900">y + 2</text>
  <line x1="615" y1="116" x2="731" y2="116" stroke="#fbbf24" stroke-width="3.5"/>
  <text x="673" y="143" text-anchor="middle" fill="#fbbf24" font-size="28" font-weight="900">2</text>

  <text x="410" y="190" text-anchor="middle" fill="#cbd5e1" font-size="24" font-weight="700">urutan dibalik: tambah 2 dulu, baru bagi 2</text>
</svg>
""".strip()

SVG_SCALE_22 = """
<svg class="diag-svg" viewBox="0 0 820 218" role="img" aria-label="Trik cepat akar 3 kali lipat mengalikan koefisien dengan 1, 3, dan 9">
  <!-- Header row -->
  <text x="150" y="42" text-anchor="middle" fill="#cbd5e1" font-size="25" font-weight="800">koef x²</text>
  <text x="410" y="42" text-anchor="middle" fill="#cbd5e1" font-size="25" font-weight="800">koef x</text>
  <text x="670" y="42" text-anchor="middle" fill="#cbd5e1" font-size="25" font-weight="800">konstanta</text>

  <!-- Old coefficients -->
  <rect x="70" y="58" width="160" height="58" rx="14" fill="#0d1017" stroke="#333c4f" stroke-width="3"/>
  <rect x="330" y="58" width="160" height="58" rx="14" fill="#0d1017" stroke="#333c4f" stroke-width="3"/>
  <rect x="590" y="58" width="160" height="58" rx="14" fill="#0d1017" stroke="#333c4f" stroke-width="3"/>
  <text x="150" y="99" text-anchor="middle" fill="#f8fafc" font-size="36" font-weight="850">1</text>
  <text x="410" y="99" text-anchor="middle" fill="#f8fafc" font-size="36" font-weight="850">p</text>
  <text x="670" y="99" text-anchor="middle" fill="#f8fafc" font-size="36" font-weight="850">q</text>

  <!-- Multipliers -->
  <text x="150" y="143" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="900">× 3⁰ = ×1</text>
  <text x="410" y="143" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="900">× 3¹ = ×3</text>
  <text x="670" y="143" text-anchor="middle" fill="#fbbf24" font-size="26" font-weight="900">× 3² = ×9</text>

  <!-- New coefficients -->
  <rect x="70" y="156" width="160" height="54" rx="14" fill="#1b2a10" stroke="#a3e635" stroke-width="3"/>
  <rect x="330" y="156" width="160" height="54" rx="14" fill="#1b2a10" stroke="#a3e635" stroke-width="3"/>
  <rect x="590" y="156" width="160" height="54" rx="14" fill="#1b2a10" stroke="#a3e635" stroke-width="3"/>
  <text x="150" y="194" text-anchor="middle" fill="#a3e635" font-size="34" font-weight="900">1</text>
  <text x="410" y="194" text-anchor="middle" fill="#a3e635" font-size="34" font-weight="900">3p</text>
  <text x="670" y="194" text-anchor="middle" fill="#a3e635" font-size="34" font-weight="900">9q</text>
</svg>
""".strip()

SVG_SPLIT_23 = """
<svg class="diag-svg" viewBox="0 0 820 198" role="img" aria-label="Pecah 2p tambah q tambah 1 menjadi (p tambah q) tambah p tambah 1 sama dengan p kurang 1">
  <rect x="18" y="34" width="230" height="96" rx="16" fill="#0d1017" stroke="#333c4f" stroke-width="3"/>
  <text x="133" y="95" text-anchor="middle" fill="#f8fafc" font-size="33" font-weight="900">2p + q + 1</text>

  <text x="276" y="96" text-anchor="middle" fill="#fbbf24" font-size="38" font-weight="900">=</text>

  <rect x="304" y="34" width="286" height="96" rx="16" fill="#2f2209" stroke="#fbbf24" stroke-width="3"/>
  <text x="447" y="76" text-anchor="middle" fill="#fbbf24" font-size="32" font-weight="900">(p + q) + p + 1</text>
  <text x="447" y="114" text-anchor="middle" fill="#cbd5e1" font-size="25" font-weight="800">p + q = −2</text>

  <text x="618" y="96" text-anchor="middle" fill="#a3e635" font-size="38" font-weight="900">=</text>

  <rect x="646" y="34" width="156" height="96" rx="16" fill="#1b2a10" stroke="#a3e635" stroke-width="3.5"/>
  <text x="724" y="95" text-anchor="middle" fill="#a3e635" font-size="36" font-weight="900">p − 1</text>

  <text x="410" y="172" text-anchor="middle" fill="#cbd5e1" font-size="26" font-weight="750">cara yang sama → akar kedua langsung jadi q − 1</text>
</svg>
""".strip()


QUESTIONS = [
    {
        "num": 17,
        "theme": "blueprint",
        "title_lines": ["Susun PK Baru", "Dari Dua Akar"],
        "short_topic": "Menyusun Persamaan Kuadrat dari Akar",
        "thumb_sub": "Hafal Satu Pola, Beres Semua!",
        "thumb_tex": r"y_1 = 5,\; y_2 = -2",
        "page": 101,
        "problem_text": "Persamaan kuadrat yang akar-akarnya<br><strong>5 dan −2</strong> adalah ...",
        "problem_tex": r"x_1 = 5 \quad\text{dan}\quad x_2 = -2",
        "problem_chips": [r"\text{PK baru}", r"\text{Cari jumlah \& kali}"],
        "options_layout": "stack",
        "options": [
            ("A", r"x^2 + 7x + 10 = 0"),
            ("B", r"x^2 - 7x + 10 = 0"),
            ("C", r"x^2 + 3x + 10 = 0"),
            ("D", r"x^2 + 3x - 10 = 0"),
            ("E", r"x^2 - 3x - 10 = 0"),
        ],
        "hook_vo": "Diketahui dua akarnya lima dan negatif dua. Bisa susun persamaan kuadratnya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Hitung jumlah & hasil kali akar",
                "rows": [
                    {"tex": r"x_1 + x_2 = 5 + (-2) = 3", "size": "lg", "color": "gold"},
                    {"tex": r"x_1 \cdot x_2 = 5 \cdot (-2) = -10", "size": "lg", "color": "accent", "cue": "kalinya"},
                ],
                "note": "Dua modal wajib: jumlah = 3, hasil kali = −10.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Gampang parah! Cari dua modal dulu. Jumlah akarnya lima ditambah negatif dua sama dengan tiga. Hasil kalinya lima dikali negatif dua sama dengan negatif sepuluh.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Masukkan ke pola PK baru",
                "rows": [
                    {"tex": r"x^2 - (\text{jumlah})x + (\text{kali}) = 0", "size": "md", "color": "text"},
                    {"tex": r"x^2 - 3x + (-10) = 0", "size": "xl", "color": "accent", "cue": "masukin"},
                ],
                "trap": "Awas ketuker tanda! Jumlah selalu didahului minus (−).",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Sekarang masukin ke pola sakti, eks kuadrat dikurangi jumlah akar kali eks, ditambah hasil kali akar sama dengan nol. Hati-hati, bagian jumlahnya wajib pakai tanda minus di depan, jadi eks kuadrat dikurangi tiga eks dikurangi sepuluh sama dengan nol.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cocokkan dengan opsi",
                "rows": [
                    {"tex": r"x^2 - 3x - 10 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"x^2 - 3x - 10 = 0",
                "trick": "x² − (jumlah)x + (kali) = 0. Minus dulu, baru plus!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jadi jawabannya E, eks kuadrat dikurangi tiga eks dikurangi sepuluh sama dengan nol. Trik kilatnya, ingat urutan tanda minus dulu baru plus, dan cek cepat pakai pemfaktoran eks dikurangi lima kali eks ditambah dua!",
            },
        ],
        "seo_titles": [
            "Menyusun Persamaan Kuadrat dari Dua Akar | Latihan TKA Matematika SMA",
            "Rumus Jumlah dan Kali Akar Untuk PK Baru | Latihan UTBK-SNBT",
            "Cara Cepat Bikin Persamaan Kuadrat Akar 5 dan −2 | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih cara menyusun persamaan kuadrat baru dari dua akar yang diketahui untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Pemahaman pola jumlah dan hasil kali akar ini juga menjadi fondasi cepat pada soal Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menghitung jumlah dan hasil kali kedua akar lalu memasukkannya ke rumus x² − (jumlah)x + (kali) = 0 sambil menghindari jebakan salah tanda.",
        "seo_tags": "persamaan kuadrat baru, menyusun persamaan kuadrat, jumlah dan hasil kali akar, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan sampai ketuker tanda plus dan minus! Ini pola paling gampang buat nyusun persamaan kuadrat dari dua akar.",
        "emphasis": r"^(gampang|modal|kalinya|sakti|minus|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 18,
        "theme": "blueprint",
        "title_lines": ["PK Baru Akar", "α/β dan β/α"],
        "short_topic": "Persamaan Kuadrat Baru Pecahan α/β",
        "thumb_sub": "Cukup Rapihkan Jumlah & Kalinya!",
        "thumb_tex": r"\dfrac{\alpha}{\beta} \;\text{dan}\; \dfrac{\beta}{\alpha}",
        "page": 101,
        "problem_text": "Akar-akar <strong>2x² − 4x + 1 = 0</strong> adalah <strong>α</strong> dan <strong>β</strong>. PK baru berakar <strong>α/β</strong> dan <strong>β/α</strong> adalah ...",
        "problem_tex": r"2x^2 - 4x + 1 = 0",
        "problem_chips": [r"\text{Akar baru: }\dfrac{\alpha}{\beta},\;\dfrac{\beta}{\alpha}"],
        "options_layout": "stack",
        "options": [
            ("A", r"x^2 - 6x + 1 = 0"),
            ("B", r"x^2 + 6x + 1 = 0"),
            ("C", r"x^2 - 3x + 1 = 0"),
            ("D", r"x^2 + 6x - 1 = 0"),
            ("E", r"x^2 - 8x - 1 = 0"),
        ],
        "hook_vo": "Akar barunya dibolak-balik jadi alfa per beta dan beta per alfa. Bisa selesaikan dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Ambil modal dari PK awal",
                "rows": [
                    {"tex": r"\alpha + \beta = -\dfrac{-4}{2} = 2", "size": "lg", "color": "gold"},
                    {"tex": r"\alpha \cdot \beta = \dfrac{1}{2}", "size": "lg", "color": "accent", "cue": "kalinya"},
                ],
                "note": "Jangan cari nilai α dan β satu-satu pakai rumus ABC!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Ini bukan ujian kesabaran, jangan cari alfa dan beta satu-satu pakai rumus abc! Langsung ambil modalnya dari persamaan awal. Jumlah akar alfa tambah beta sama dengan dua, dan hasil kalinya setengah.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Jumlah & kali akar baru",
                "rows": [
                    {"tex": r"\dfrac{\alpha}{\beta}+\dfrac{\beta}{\alpha}=\dfrac{(\alpha+\beta)^2-2\alpha\beta}{\alpha\beta}", "size": "md", "color": "text"},
                    {"tex": r"=\dfrac{2^2 - 2(\tfrac{1}{2})}{\tfrac{1}{2}} = \dfrac{3}{\tfrac{1}{2}} = 6", "size": "lg", "color": "accent", "cue": "masukin"},
                ],
                "note": "Hasil kali akar baru: (α/β)(β/α) = 1 (langsung coret!).",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Samakan penyebut jumlah akar barunya jadi alfa kuadrat tambah beta kuadrat per alfa beta. Ubah atasnya jadi jumlah kuadrat dikurangi dua kali kali. Masukin angkanya, empat dikurangi satu dibagi setengah hasilnya enam. Sedangkan hasil kalinya langsung saling coret jadi satu!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Susun PK baru dengan cepat",
                "rows": [
                    {"tex": r"x^2 - 6x + 1 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "A",
                "answer_text": r"x^2 - 6x + 1 = 0",
                "trick": "Akar α/β & β/α? Pakai acx² − (b² − 2ac)x + ac = 0, langsung jadi!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Tinggal pasang ke pola, dapat eks kuadrat dikurangi enam eks ditambah satu sama dengan nol. Jawabannya A. Trik kilatnya, untuk akar alfa per beta dan beta per alfa, koefisien ujungnya selalu sama yaitu aa kali ce!",
            },
        ],
        "seo_titles": [
            "Persamaan Kuadrat Baru Akar α/β dan β/α | Latihan TKA Matematika SMA",
            "Manipulasi Simetris Akar Persamaan Kuadrat | Latihan UTBK-SNBT",
            "Menyusun PK Baru Bentuk Pecahan α/β | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih manipulasi simetris akar persamaan kuadrat untuk membentuk persamaan baru berakar α/β dan β/α sebagai persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Trik mengganti bentuk kuadrat dengan jumlah dan hasil kali akar ini juga sangat membantu pada soal Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Tanpa mencari nilai akar satu per satu, kita memanfaatkan α + β dan αβ untuk menemukan jumlah serta hasil kali akar baru secara ringkas.",
        "seo_tags": "persamaan kuadrat baru, alfa per beta, sifat akar simetris, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan sentuh rumus ABC! Ini cara anti-ribet bikin PK baru berakar α/β dan β/α.",
        "emphasis": r"^(kesabaran|modalnya|kalinya|coret|masukin|jawabannya|trik|kilatnya|a)[.,!?]?$",
    },
    {
        "num": 19,
        "theme": "blueprint",
        "title_lines": ["PK Baru Variabel t", "Berparameter a"],
        "short_topic": "Persamaan Kuadrat Baru dengan Parameter a",
        "thumb_sub": "Jangan Panik Ada Huruf a!",
        "thumb_tex": r"t_1 = x_1^2 + x_2^2,\; t_2 = x_1 + x_2",
        "page": 102,
        "problem_text": "Jika <strong>x₁, x₂</strong> akar dari <strong>x² − 2x + a = 0</strong>, PK baru berakar <strong>t₁ = x₁²+x₂²</strong> dan <strong>t₂ = x₁+x₂</strong> adalah ...",
        "problem_tex": r"x^2 - 2x + a = 0",
        "problem_chips": [r"t_1 = x_1^2 + x_2^2", r"t_2 = x_1 + x_2"],
        "options_layout": "stack",
        "options": [
            ("A", r"t^2 + (2a - 4)t + a = 0"),
            ("B", r"t^2 - 2t + 4 - 2a = 0"),
            ("C", r"t^2 + (2a - 6)t - 4a + 8 = 0"),
            ("D", r"t^2 + (4a - 8)t + 2a - 6 = 0"),
            ("E", r"t^2 - (2a - 6)t - 4a + 8 = 0"),
        ],
        "hook_vo": "Ada parameter aa dan variabel te sekaligus. Bisa susun persamaan barunya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari nilai t₁ dan t₂",
                "rows": [
                    {"tex": r"x_1 + x_2 = 2,\quad x_1 x_2 = a", "size": "md", "color": "gold"},
                    {"tex": r"t_1 = (x_1+x_2)^2 - 2x_1x_2 = 4 - 2a", "size": "md", "color": "accent", "cue": "pertama"},
                    {"tex": r"t_2 = x_1 + x_2 = 2", "size": "lg", "color": "text", "cue": "kedua"},
                ],
                "note": "Modal awal: x₁ + x₂ = 2 dan x₁x₂ = a.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Jangan panik lihat banyak huruf. Dari persamaan awal, jumlah akarnya dua dan hasil kalinya aa. Maka te pertama yaitu jumlah kuadrat akar sama dengan dua kuadrat dikurangi dua aa, jadi empat dikurangi dua aa. Te kedua langsung sama dengan dua.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Jumlah & kali untuk PK baru",
                "rows": [
                    {"tex": r"t_1 + t_2 = (4 - 2a) + 2 = 6 - 2a", "size": "md", "color": "gold"},
                    {"tex": r"t_1 \cdot t_2 = (4 - 2a)(2) = 8 - 4a", "size": "md", "color": "accent", "cue": "hasil"},
                ],
                "trap": "Koreksi buku: variabel t → t² − (t₁+t₂)t + t₁t₂ = 0.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Sekarang jumlahkan dan kalikan. Te satu tambah te dua sama dengan enam dikurangi dua aa. Hasil kalinya dua kali empat dikurangi dua aa, jadi delapan dikurangi empat aa. Catatan kecil, di buku baris rumusnya tertulis eks, seharusnya pakai variabel te ya.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Rapihkan tanda minus depan t",
                "rows": [
                    {"tex": r"t^2 - (6 - 2a)t + (8 - 4a) = 0", "size": "md", "color": "text"},
                    {"tex": r"t^2 + (2a - 6)t - 4a + 8 = 0", "size": "md", "color": "accent", "cue": "jawabannya"},
                ],
                "answer_letter": "C",
                "answer_text": r"t^2 + (2a - 6)t - 4a + 8 = 0",
                "trick": "Kalikan minus ke dalam kurung: −(6 − 2a) langsung berubah jadi +(2a − 6)!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Masukin ke pola te kuadrat dikurangi enam minus dua aa kali te ditambah delapan minus empat aa. Sebar tanda minusnya jadi tambah dua aa minus enam kali te. Jawabannya C. Trik kilatnya, awas ketuker dengan opsi E yang lupa sebar minus!",
            },
        ],
        "seo_titles": [
            "Persamaan Kuadrat Baru Variabel t Berparameter a | Latihan TKA Matematika SMA",
            "Menghitung Jumlah Kuadrat Akar Dengan Parameter | Latihan UTBK-SNBT",
            "Menyusun PK Baru Berakar t₁ = x₁²+x₂² dan t₂ = x₁+x₂ | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih cara menyusun persamaan kuadrat baru dalam variabel t yang masih memuat parameter a untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Ketelitian mendistribusikan tanda negatif pada koefisien aljabar ini juga sering diuji pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menyatakan kedua akar baru dalam parameter a, menghitung jumlah serta hasil kalinya, lalu menyebarkan tanda negatif dengan rapi untuk mencocokkan opsi.",
        "seo_tags": "persamaan kuadrat baru, parameter a, jumlah kuadrat akar, distribusi tanda minus, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Opsi C sama E cuma beda satu tanda minus! Cek cara sebar minusnya biar nggak kejebak.",
        "emphasis": r"^(panik|pertama|kedua|hasil|catatan|minus|jawabannya|trik|kilatnya|c)[.,!?]?$",
    },
    {
        "num": 20,
        "theme": "blueprint",
        "title_lines": ["Akar Digeser +2", "Pakai Trik Invers"],
        "short_topic": "PK Baru Akar (α+2) dan (β+2)",
        "thumb_sub": "Ganti x Jadi (x − 2), Beres!",
        "thumb_tex": r"3x^2 - 12x + 2 = 0",
        "page": 103,
        "problem_text": "Akar-akar persamaan berikut adalah <strong>α</strong> dan <strong>β</strong>. PK baru yang akar-akarnya <strong>(α + 2)</strong> dan <strong>(β + 2)</strong> adalah ...",
        "problem_tex": r"3x^2 - 12x + 2 = 0",
        "problem_chips": [r"\text{Akar baru: }\alpha + 2,\;\beta + 2"],
        "options_layout": "stack",
        "options": [
            ("A", r"3x^2 - 24x + 38 = 0"),
            ("B", r"3x^2 + 24x + 38 = 0"),
            ("C", r"3x^2 - 24x - 38 = 0"),
            ("D", r"3x^2 - 24x + 24 = 0"),
            ("E", r"3x^2 - 24x - 24 = 0"),
        ],
        "hook_vo": "Kedua akarnya sama-sama ditambah dua. Bisa bikin persamaan kuadrat barunya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Pakai jurus balikkan (invers)",
                "rows": [
                    {"tex": r"y = x + 2 \;\Rightarrow\; x = y - 2", "size": "lg", "color": "accent"},
                ],
                "svg_extra": SVG_INVERSE_20,
                "note": "Akar ditambah 2 → di persamaan cukup ganti x dengan (x − 2)!",
                "vo": "Aslinya simpel banget, nggak usah hitung pecahan per tiga! Pakai jurus invers aja. Karena akar barunya ditambah dua, tinggal kita balikkan jadi eks dikurangi dua, lalu langsung masukin ke persamaan awal.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Substitusi x → (x − 2)",
                "rows": [
                    {"tex": r"3(x - 2)^2 - 12(x - 2) + 2 = 0", "size": "md", "color": "text"},
                    {"tex": r"3(x^2 - 4x + 4) - 12x + 24 + 2 = 0", "size": "md", "color": "gold", "cue": "bongkar"},
                    {"tex": r"3x^2 - 24x + 38 = 0", "size": "xl", "color": "accent", "cue": "gabungin"},
                ],
                "trap": "Awas lupa kali 3 ke semua suku di dalam kurung!",
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Ganti setiap eks dengan eks dikurangi dua. Bongkar kuadratnya, jangan lupa kali tiga ke semua suku di dalam kurung. Terus gabungin yang sejenis, minus dua belas eks ketemu minus dua belas eks jadi minus dua puluh empat eks, dan konstantanya dua belas tambah dua puluh empat tambah dua jadi tiga puluh delapan.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Nol pecahan, langsung beres!",
                "rows": [
                    {"tex": r"3x^2 - 24x + 38 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "A",
                "answer_text": r"3x^2 - 24x + 38 = 0",
                "trick": "Akar digeser (x + k)? Ganti semua x di PK awal dengan kebalikannya: (x − k)!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jadi jawabannya A, tiga eks kuadrat dikurangi dua puluh empat eks ditambah tiga puluh delapan sama dengan nol. Trik kilatnya, tiap akar digeser tambah ka, cukup ganti semua eks dengan eks dikurangi ka!",
            },
        ],
        "seo_titles": [
            "Trik Invers PK Baru Akar (α+2) dan (β+2) | Latihan TKA Matematika SMA",
            "Menyusun Persamaan Kuadrat Baru Tanpa Pecahan | Latihan UTBK-SNBT",
            "Substitusi Balik Persamaan Kuadrat Akar Digeser | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini membedah jurus invers untuk menyusun persamaan kuadrat baru dengan akar (α + 2) dan (β + 2) tanpa repot menghitung pecahan untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Teknik transformasi variabel x menjadi (x − 2) ini juga mempercepat pengerjaan soal aljabar pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita memakai kebalikan dari (α + 2) yaitu (x − 2), langsung mengganti x pada persamaan awal, lalu menggabungkan suku sejenis dengan cepat.",
        "seo_tags": "persamaan kuadrat baru, metode invers akar, substitusi x kurang 2, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Ngapain ribet ngitung pecahan per tiga? Kalau akar ditambah 2, cukup ganti x jadi (x − 2)!",
        "emphasis": r"^(invers|balikkan|bongkar|gabungin|sejenis|jawabannya|trik|kilatnya|a)[.,!?]?$",
    },
    {
        "num": 21,
        "theme": "blueprint",
        "title_lines": ["Akar 2x − 2", "Invers 2 Langkah"],
        "short_topic": "PK Baru Akar (2x₁−2) dan (2x₂−2)",
        "thumb_sub": "Ubah x Jadi (y + 2) / 2!",
        "thumb_tex": r"x^2 - x + 2 = 0",
        "page": 104,
        "problem_text": "Jika <strong>x₁, x₂</strong> akar dari <strong>x² − x + 2 = 0</strong>, PK baru berakar <strong>2x₁ − 2</strong> dan <strong>2x₂ − 2</strong> adalah ...",
        "problem_tex": r"x^2 - x + 2 = 0",
        "problem_chips": [r"\text{Akar baru: }2x_1 - 2,\;2x_2 - 2"],
        "options_layout": "stack",
        "options": [
            ("A", r"8x^2 + 2x + 1 = 0"),
            ("B", r"x^2 + 8x + 2 = 0"),
            ("C", r"x^2 + 2x + 8 = 0"),
            ("D", r"x^2 - 8x - 2 = 0"),
            ("E", r"x^2 - 2x + 8 = 0"),
        ],
        "hook_vo": "Akar barunya dikali dua lalu dikurangi dua. Bisa bikin persamaan barunya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari invers bentuk 2x − 2",
                "rows": [
                    {"tex": r"y = 2x - 2 \;\Rightarrow\; x = \dfrac{y + 2}{2}", "size": "lg", "color": "accent"},
                ],
                "svg_extra": SVG_INVERSE_21,
                "note": "Pindahkan −2 dulu jadi +2, baru bagi 2!",
                "vo": "Sama kayak jurus tadi, kalau bentuk akar barunya seragam, langsung pakai invers! Tulis ye sama dengan dua eks dikurangi dua. Pindahkan negatif dua ke kiri jadi tambah dua, lalu bagi dua. Dapat eks sama dengan ye tambah dua per dua.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Substitusi lalu kali 4",
                "rows": [
                    {"tex": r"\left(\dfrac{y+2}{2}\right)^2 - \left(\dfrac{y+2}{2}\right) + 2 = 0", "size": "md", "color": "text"},
                    {"tex": r"(y + 2)^2 - 2(y + 2) + 8 = 0", "size": "md", "color": "gold", "cue": "kali"},
                    {"tex": r"y^2 + 4y + 4 - 2y - 4 + 8 = 0", "size": "md", "color": "accent", "cue": "coret"},
                ],
                "trap": "Awas! Saat dikali 4, suku kedua jadi −2(y+2), bukan −(y+2)!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Masukin ke persamaan awal, lalu biar pecahannya lenyap langsung kali empat semua suku. Hati-hati, suku tengah punya penyebut dua, jadi saat dikali empat sisanya minus dua kali ye tambah dua. Bongkar semua, positif empat dan negatif empat saling coret!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Sederhanakan & balik ke x",
                "rows": [
                    {"tex": r"y^2 + 2y + 8 = 0", "size": "lg", "color": "gold"},
                    {"tex": r"x^2 + 2x + 8 = 0", "size": "xl", "color": "accent", "cue": "jawabannya"},
                ],
                "answer_letter": "C",
                "answer_text": r"x^2 + 2x + 8 = 0",
                "trick": "Bentuk linear px + q? Inverskan jadi (x − q)/p lalu kalikan p² biar bebas pecahan!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Tinggal sisa ye kuadrat tambah dua ye tambah delapan sama dengan nol. Ganti lagi hurufnya ke eks. Jawabannya C. Trik kilatnya, invers dari dua eks minus dua langsung substitusi lalu kali empat biar pecahannya hilang!",
            },
        ],
        "seo_titles": [
            "PK Baru Akar 2x₁−2 dan 2x₂−2 dengan Invers | Latihan TKA Matematika SMA",
            "Cara Menghilangkan Pecahan Saat Invers Akar Kuadrat | Latihan UTBK-SNBT",
            "Menyusun Persamaan Kuadrat Baru Akar Linear | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih teknik invers dua langkah untuk menyusun persamaan kuadrat baru berakar 2x₁ − 2 dan 2x₂ − 2 sebagai latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Keterampilan mengalikan seluruh persamaan dengan p² untuk menyingkirkan penyebut ini sangat efektif pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita mencari invers x = (y + 2)/2, mensubstitusikan ke persamaan awal, mengalikan seluruh suku dengan 4, lalu menyederhanakannya tanpa salah koefisien.",
        "seo_tags": "persamaan kuadrat baru, invers linear, akar 2x1 kurang 2, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan salah pas kali 4! Suku tengah yang per 2 itu berubah jadi pengali 2, bukan hilang begitu aja.",
        "emphasis": r"^(invers|lenyap|kali|coret|jawabannya|trik|kilatnya|c)[.,!?]?$",
    },
    {
        "num": 22,
        "theme": "blueprint",
        "title_lines": ["Akar 3 Kali Lipat", "Trik 3 Detik!"],
        "short_topic": "PK Baru Akar Tiga Kali Akar Semula",
        "thumb_sub": "Cukup Kali 1, 3, dan 9!",
        "thumb_tex": r"x^2 + px + q = 0",
        "page": 105,
        "problem_text": "Persamaan kuadrat yang akarnya <strong>tiga kali</strong><br>akar <strong>x² + px + q = 0</strong> adalah ...",
        "problem_tex": r"x^2 + px + q = 0",
        "problem_chips": [r"\text{Akar baru: }3x_1 \text{ dan } 3x_2"],
        "options_layout": "stack",
        "options": [
            ("A", r"2x^2 + 3px + 9q = 0"),
            ("B", r"2x^2 - 3px + 18q = 0"),
            ("C", r"x^2 - 3px + 9q = 0"),
            ("D", r"x^2 + 3px - 9q = 0"),
            ("E", r"x^2 + 3px + 9q = 0"),
        ],
        "hook_vo": "Akar barunya masing-masing tiga kali lipat dari persamaan ini. Bisa jawab dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi invers x → x/3",
                "rows": [
                    {"tex": r"\left(\dfrac{x}{3}\right)^2 + p\left(\dfrac{x}{3}\right) + q = 0", "size": "lg", "color": "text"},
                    {"tex": r"\dfrac{x^2}{9} + \dfrac{px}{3} + q = 0", "size": "xl", "color": "gold", "cue": "kuadratkan"},
                ],
                "note": "Akar dikali 3 → inversnya dibagi 3, jadi x diganti x/3.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Akar dikali tiga berarti inversnya dibagi tiga. Langsung ganti semua eks jadi eks per tiga. Kuadratkan yang depan jadi eks kuadrat per sembilan, yang tengah jadi pe eks per tiga, dan ki tetap.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Kali 9 & lihat polanya!",
                "rows": [
                    {"tex": r"x^2 + 3px + 9q = 0", "size": "xl", "color": "accent"},
                ],
                "svg_extra": SVG_SCALE_22,
                "trap": "Awas! Konstanta q ikut dikali 9 (bukan cuma dikali 3)!",
                "vo": "Biar pecahannya kabur semua, kalikan sembilan. Eks kuadrat jadi satu kali, pe eks jadi tiga pe eks, dan ki jadi sembilan ki. Lihat pola kerennya, koefisiennya cukup dikali satu, tiga, dan sembilan dari kiri ke kanan!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cek tanda, langsung kunci!",
                "rows": [
                    {"tex": r"x^2 + 3px + 9q = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"x^2 + 3px + 9q = 0",
                "trick": "Akar k kali lipat? Langsung kalikan koefisien dari kiri: ×1, ×k, ×k²!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Semua tandanya tetap plus ya, nggak berubah! Jadi jawabannya E. Trik kilatnya, kalau akar dikali ka kali lipat, cukup kalikan koefisien dari kiri dengan satu, ka, dan ka kuadrat!",
            },
        ],
        "seo_titles": [
            "PK Baru Akar Tiga Kali Lipat (3x₁ dan 3x₂) | Latihan TKA Matematika SMA",
            "Trik Cepat ×1, ×k, ×k² Persamaan Kuadrat Baru | Latihan UTBK-SNBT",
            "Menyusun Persamaan Kuadrat Baru Akar 3x₁, 3x₂ | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini mengenalkan pola cepat menyusun persamaan kuadrat baru saat setiap akarnya menjadi tiga kali lipat untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Menguasai hubungan perkalian akar dengan faktor 1, k, dan k² membantu menghemat banyak waktu pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menurunkan hasil dari substitusi invers x/3 lalu mengalikannya dengan 9, sekaligus merangkum pola ×1, ×3, dan ×9 yang berlaku umum.",
        "seo_tags": "persamaan kuadrat baru, akar tiga kali lipat, trik cepat persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Akar dikali 3? Nggak usah ngitung panjang, cukup kali koefisien dari kiri: ×1, ×3, ×9!",
        "emphasis": r"^(inversnya|kuadratkan|kabur|kerennya|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 23,
        "theme": "blueprint",
        "title_lines": ["Pecah (p + q)", "Jadi 1 Detik!"],
        "short_topic": "PK Baru Akar (2p+q+1) dan (p+2q+1)",
        "thumb_sub": "Jangan Ekspansi Brutal!",
        "thumb_tex": r"2p + q + 1 \;\text{dan}\; p + 2q + 1",
        "page": 105,
        "problem_text": "Jika <strong>p, q</strong> akar dari <strong>3x² + 6x + 4 = 0</strong>, PK baru berakar <strong>(2p+q+1)</strong> dan <strong>(p+2q+1)</strong> adalah ...",
        "problem_tex": r"3x^2 + 6x + 4 = 0",
        "problem_chips": [r"2p + q + 1", r"p + 2q + 1"],
        "options_layout": "stack",
        "options": [
            ("A", r"x^2 + 4x + 3 = 0"),
            ("B", r"x^2 + 4x + 7 = 0"),
            ("C", r"3x^2 + 12x + 13 = 0"),
            ("D", r"x^2 - 8x + 19 = 0"),
            ("E", r"3x^2 - 24x + 49 = 0"),
        ],
        "hook_vo": "Akar barunya kelihatan gendut banget! Bisa dietin dan jawab dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Dietin akar pakai p + q = −2",
                "rows": [
                    {"tex": r"p + q = -\dfrac{6}{3} = -2", "size": "lg", "color": "gold"},
                ],
                "svg_extra": SVG_SPLIT_23,
                "note": "Dua akar gendut itu ternyata cuma p − 1 dan q − 1!",
                "vo": "Ini masih gendut, kita dietin dulu! Dari persamaan awal, pe tambah ki sama dengan negatif enam bagi tiga, yaitu negatif dua. Pecah dua pe tambah ki tambah satu menjadi pe tambah ki, ditambah pe tambah satu. Masukin negatif dua, langsung kurus jadi pe dikurangi satu! Yang satunya otomatis ki dikurangi satu.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Pakai invers x → (x + 1)",
                "rows": [
                    {"tex": r"y = p - 1 \;\Rightarrow\; p = y + 1", "size": "lg", "color": "gold"},
                    {"tex": r"3(x + 1)^2 + 6(x + 1) + 4 = 0", "size": "md", "color": "text", "cue": "masukin"},
                    {"tex": r"3x^2 + 6x + 3 + 6x + 6 + 4 = 0", "size": "md", "color": "accent", "cue": "bongkar"},
                ],
                "trap": "Invers dari (p − 1) adalah (x + 1), bukan (x − 1)!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Nah, karena akar barunya cuma pe dikurangi satu dan ki dikurangi satu, langsung pakai jurus invers! Ganti semua eks dengan eks ditambah satu. Bongkar semuanya, hati-hati tiga kali kuadrat jangan ada yang ketinggalan ya.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Gabungin, langsung beres!",
                "rows": [
                    {"tex": r"3x^2 + 12x + 13 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"3x^2 + 12x + 13 = 0",
                "trick": "Lihat 2p + q? Selalu pecah jadi (p + q) + p biar langsung menyusut!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Gabungin enam eks tambah enam eks jadi dua belas eks, dan tiga tambah enam tambah empat jadi tiga belas. Jawabannya C. Trik kilatnya, tiap ketemu dua pe tambah ki, langsung pecah jadi pe tambah ki ditambah pe supaya auto simpel!",
            },
        ],
        "seo_titles": [
            "PK Baru Akar (2p+q+1) dan (p+2q+1) | Latihan TKA Matematika SMA",
            "Trik Pecah (p+q) Agar Akar Baru Langsung Simpel | Latihan UTBK-SNBT",
            "Menyusun Persamaan Kuadrat Baru Tanpa Ekspansi Panjang | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini menunjukkan strategi anti-brute-force memecah bentuk 2p + q + 1 menjadi (p + q) + p + 1 sebelum menyusun persamaan kuadrat baru untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Kemampuan menyederhanakan ekspresi simetris seperti ini sangat menguntungkan dalam soal Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menyederhanakan kedua akar baru memakai p + q = −2 sehingga menjadi p − 1 dan q − 1, lalu menyusun persamaan kuadrat barunya lewat substitusi invers x + 1.",
        "seo_tags": "persamaan kuadrat baru, trik pecah akar, substitusi invers, akar 2p tambah q tambah 1, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan langsung dikali pelangi! Pecah 2p + q + 1 pake p + q = −2, langsung menyusut jadi p − 1.",
        "emphasis": r"^(gendut|dietin|kurus|invers|masukin|bongkar|jawabannya|trik|kilatnya|c)[.,!?]?$",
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

    # Slightly taller problem deck for longer texts (18, 19, 23)
    visual_h = 374 if q["num"] in (18, 19, 23) else 356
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
    radial-gradient(ellipse at 14% 12%, {t['glow1']} 0%, transparent 50%),
    radial-gradient(ellipse at 88% 84%, {t['glow2']} 0%, transparent 52%),
    {t['bg']};
}}
/* Distinct diagonal blueprint hatch (different from CS1 square grid & CS2 dot-matrix) */
.bg-hatch {{
  position: absolute; inset: 0; pointer-events: none;
  background-image: repeating-linear-gradient(
    -45deg,
    rgba(251, 191, 36, 0.045) 0px,
    rgba(251, 191, 36, 0.045) 2px,
    transparent 2px,
    transparent 34px
  );
}}

/* Top Header */
.top-bar {{
  position: absolute; z-index: 12; top: 64px; left: 52px; width: 920px; height: 198px;
  display: flex; align-items: center; justify-content: space-between; gap: 20px;
}}
.title-box {{ flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }}
.badge-pill {{
  margin: 0; padding: 8px 20px; border-radius: 6px;
  display: inline-flex; align-items: center; gap: 10px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']}; color: {t['gold']};
  font-size: 25px; font-weight: 860; letter-spacing: .06em; white-space: nowrap;
}}
.badge-sq {{ width: 12px; height: 12px; background: {t['accent']}; transform: rotate(45deg); display: inline-block; }}
h1 {{
  margin: 0; font-size: 62px; font-weight: 890; line-height: 1.02; letter-spacing: -2.2px;
  color: {t['text']};
}}
/* Arched dome presenter portrait (distinct from CS1 rounded square & CS2 circle) */
.presenter {{
  position: relative; flex: 0 0 182px; width: 182px; height: 194px;
  border-radius: 92px 92px 22px 22px; border: 4px solid {t['accent']};
  background: radial-gradient(circle at 50% 78%, {t['glow1']}, {t['card_inner']} 78%);
  box-shadow: 0 12px 32px rgba(0,0,0,0.52), 0 0 0 5px rgba(251,191,36,0.22);
  overflow: hidden;
}}
.presenter img {{ width: 100%; height: 100%; object-fit: cover; object-position: center top; display: block; }}
.voice {{
  position: absolute; left: 50%; transform: translateX(-50%); bottom: 9px;
  display: flex; gap: 5px; align-items: center;
  padding: 5px 10px; border: 2px solid {t['gold']}; border-radius: 8px; background: {t['card_inner']};
}}
.voice i {{ width: 5px; height: 14px; border-radius: 2px; background: {t['accent']}; transform-origin: center bottom; }}

/* Problem Deck (Crisp 20px corners + BOTTOM amber bar) */
.problem-deck {{
  position: absolute; z-index: 10; top: 286px; left: 52px; width: 920px; height: {visual_h}px;
  border-radius: 20px; border: 2px solid {t['border']}; border-bottom: 7px solid {t['gold']};
  background: {t['card']};
  box-shadow: 0 18px 44px rgba(0,0,0,0.45);
  padding: 20px 32px 24px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 15px;
  overflow: hidden;
}}
.problem-text {{
  margin: 0; font-size: 38px; font-weight: 660; line-height: 1.24; color: {t['text']};
  text-align: center;
}}
.problem-text strong {{ color: {t['gold']}; font-weight: 850; }}
.problem-math {{ font-size: 72px; color: {t['text']}; white-space: nowrap; text-align: center; }}
.chip-row {{ display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }}
.chip {{
  padding: 10px 22px; border-radius: 10px;
  border: 2px solid {t['accent']}; background: {t['accent_soft']}; color: {t['text']};
  font-size: 36px; font-weight: 780;
}}

/* Active Answer/Step Deck (Crisp 20px corners + RIGHT lime accent stripe!) */
.answer-deck {{
  position: absolute; z-index: 10; top: {answer_top}px; left: 52px; width: 920px; height: {answer_h}px;
  border-radius: 20px; border: 2px solid {t['border']}; border-right: 9px solid {t['accent']};
  background: {t['card']};
  box-shadow: 0 20px 46px rgba(0,0,0,0.48);
  overflow: hidden;
}}
.scene-clip {{ position: absolute; inset: 0; }}
.step-inner {{
  position: absolute; inset: 0; padding: 26px 36px 26px 32px;
  display: flex; flex-direction: column;
}}
.step-head {{
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 16px;
}}
.step-badge {{
  padding: 8px 16px; border-radius: 8px;
  background: {t['accent_soft']}; border: 2px solid {t['accent']}; color: {t['accent']};
  font-size: 24px; font-weight: 880; letter-spacing: .05em; white-space: nowrap;
}}
.step-title {{
  flex: 1; margin: 0; font-size: 39px; font-weight: 840; letter-spacing: -1px;
  color: {t['text']}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.options-wrap {{ flex: 1; display: flex; flex-direction: column; justify-content: center; }}
.options {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 0; padding: 0; list-style: none;
}}
.options.stack {{ grid-template-columns: 1fr; gap: 13px; }}
.options li {{
  display: flex; align-items: center; gap: 20px; padding: 14px 22px;
  border: 2px solid {t['border']}; border-radius: 14px; background: {t['card_inner']};
  font-size: 48px; font-weight: 780; color: {t['text']};
}}
.options.stack li {{ padding: 13px 22px; font-size: 43px; }}
.options b {{
  display: grid; place-items: center; flex: 0 0 56px; height: 56px; border-radius: 12px;
  font-size: 35px; font-weight: 900;
  color: {t['ans_num_fg']}; background: {t['gold']}; border: 2px solid {t['amber']};
}}
.options .opt-tex {{ white-space: nowrap; }}

.rows-area {{
  position: relative; flex: 1;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 42px;
}}
.rows-area.has-svg {{ gap: 20px; justify-content: center; }}
.diag-svg {{ width: 812px; height: auto; display: block; flex-shrink: 0; }}
.formula-row {{
  width: 100%; display: flex; align-items: center; justify-content: center; text-align: center;
  white-space: nowrap; color: {t['text']}; font-size: 72px;
}}
.formula-row.xl {{ font-size: 86px; }}
.formula-row.lg {{ font-size: 70px; }}
.formula-row.md {{ font-size: 56px; }}
.formula-row.c-accent {{ color: {t['accent']}; }}
.formula-row.c-gold {{ color: {t['gold']}; }}
.formula-row.c-text {{ color: {t['text']}; }}
.katex {{ font-size: 1em; }}

.note-box {{
  margin-top: 12px; padding: 14px 22px; border-radius: 10px;
  border: 2px solid {t['border']}; border-left: 6px solid {t['accent']}; background: {t['card_inner']};
  font-size: 33px; font-weight: 680; line-height: 1.28; color: {t['muted']}; text-align: center;
}}
.trap-box {{
  margin-top: 12px; padding: 14px 22px; border-radius: 12px;
  border: 2px solid {t['trap_border']}; background: {t['trap_bg']};
  font-size: 31px; font-weight: 760; line-height: 1.28; color: {t['trap']}; text-align: center;
}}
.answer-banner {{
  display: inline-flex; align-items: center; justify-content: center; align-self: center; gap: 20px;
  padding: 15px 34px; border-radius: 16px;
  background: {t['accent_soft']}; border: 3px solid {t['accent']};
  font-size: 52px; font-weight: 860; color: {t['text']}; margin-top: 6px; max-width: 100%;
}}
.answer-banner b {{
  display: grid; place-items: center; flex: 0 0 64px; width: 64px; height: 64px; border-radius: 14px;
  background: {t['ans_num_bg']}; color: {t['ans_num_fg']}; font-size: 42px; font-weight: 900;
}}
.trick-box {{
  margin-top: 14px; padding: 16px 22px; border-radius: 14px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
  font-size: 32px; font-weight: 740; line-height: 1.28; color: {t['gold']}; text-align: center;
}}
.trick-box strong {{ color: {t['text']}; letter-spacing: .04em; margin-right: 6px; }}

/* Hand-drawn SVG annotation layer (signal amber marker stroke) */
.scribble {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 6; }}
.scribble path {{
  fill: none; stroke: {t['ink_alt']}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round;
  stroke-dasharray: 100 120; stroke-dashoffset: 110;
}}

/* Countdown timer */
#timer {{
  position: absolute; z-index: 20; top: 1544px; left: 52px; width: 920px;
  padding: 14px 24px 16px; border-radius: 16px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
}}
.timer-row {{ display: flex; align-items: center; justify-content: space-between; font-size: 28px; font-weight: 840; color: {t['gold']}; letter-spacing: .06em; }}
#seconds {{ font-size: 44px; font-variant-numeric: tabular-nums; color: {t['text']}; }}
.timer-track {{ margin-top: 10px; height: 13px; border-radius: 6px; background: rgba(255,255,255,0.14); overflow: hidden; }}
#timer-fill {{ width: 100%; height: 100%; background: linear-gradient(90deg, {t['gold']}, {t['accent']}); transform-origin: left center; }}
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
  padding: 14px 28px; border-radius: 16px;
  background: rgba(13, 16, 23, 0.96); border: 2px solid {t['accent']};
  font-size: 48px; font-weight: 780; line-height: 1.22; color: {t['text']};
  text-align: center; box-shadow: 0 12px 28px rgba(0,0,0,0.52);
}}
.cap-clip span {{ display: inline-block; }}

/* Bottom progress bar */
.progress {{
  position: absolute; z-index: 35; top: 1734px; left: 52px; width: 920px; height: 9px;
  border-radius: 4px; background: rgba(255,255,255,0.14); overflow: hidden;
}}
#progress-fill {{ width: 100%; height: 100%; background: linear-gradient(90deg, {t['gold']}, {t['accent']}); transform-origin: left center; }}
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
            extra += f'<div id="s{s_idx}-ans" class="answer-banner"><b>{step["answer_letter"]}</b><span class="ans-tex" data-tex="{escape_attr(step["answer_text"])}"></span></div>'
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
  <title>Bab 5 Contoh 3 Soal {num_s} · {html_lib.escape(q['short_topic'])}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>{css}</style>
</head>
<body>
  <main id="main" data-composition-id="main" data-width="1080" data-height="1920" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-hatch" data-layout-ignore></div>

    <header class="top-bar">
      <div class="title-box">
        <p class="badge-pill"><span class="badge-sq"></span>BAB 5 · CONTOH 3 · NO. {num_s}</p>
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
      el.style.fontSize = Math.max(36, base * avail / w) + 'px';
    }
  });
  // Auto-fit answer banner wide equations (e.g. No. 19)
  document.querySelectorAll('.answer-banner .ans-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const banner = el.closest('.answer-banner');
    if (!k || !banner) return;
    const avail = 830 - 150;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(banner).fontSize);
      el.style.fontSize = Math.max(32, base * avail / w) + 'px';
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
      el.style.fontSize = Math.max(28, base * avail / w) + 'px';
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
      const padX = 24, padY = 16;
      const lx = Math.max(8, x1 - padX), rx = Math.min(w - 8, x2 + padX);
      const ty = Math.max(8, y1 - padY), by = Math.min(h - 8, y2 + padY);
      const rCorner = Math.min(24, (by - ty) * 0.42, (rx - lx) * 0.16);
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

  // Steps animation
  D.steps.forEach(st => {
    const i = st.index;
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    const maxSafe = Math.max(a + 18, Math.round(a + (b - a) * 0.68));
    let lastReveal = a + 6;
    st.rows.forEach((r, idx) => {
      const f = idx === 0 ? a + 3 : Math.min(maxSafe - 16, cueFrame(i, r.cue, a + Math.round((b - a) * (0.22 + 0.16 * idx))));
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
  <title>Thumbnail Contoh 3 Soal {num_s}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>
    @font-face {{ font-family: Inter; src: url('assets/fonts/InterVariable.woff2'); font-weight: 100 900; font-display: block; }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; width: {w}px; height: {hh}px; overflow: hidden; background: {t['bg']}; color: {t['text']}; font-family: Inter, system-ui, sans-serif; }}
    #stage {{
      position: relative; width: {w}px; height: {hh}px; overflow: hidden;
      background:
        radial-gradient(ellipse at 14% 16%, {t['glow1']} 0%, transparent 56%),
        radial-gradient(ellipse at 90% 84%, {t['glow2']} 0%, transparent 58%),
        {t['bg']};
      padding: {'82px 60px' if vertical else '46px 56px'};
      display: flex; flex-direction: column;
    }}
    .hatch {{
      position: absolute; inset: 0; pointer-events: none;
      background-image: repeating-linear-gradient(
        -45deg,
        rgba(251, 191, 36, 0.05) 0px,
        rgba(251, 191, 36, 0.05) 2px,
        transparent 2px,
        transparent 34px
      );
    }}
    .pill {{
      display: inline-flex; align-items: center; gap: 12px; align-self: flex-start; margin: 0;
      padding: {'12px 26px' if vertical else '9px 22px'}; border-radius: 8px;
      background: {t['gold_soft']}; border: 3px solid {t['gold']}; color: {t['gold']};
      font-size: {'30px' if vertical else '22px'}; font-weight: 880; letter-spacing: .06em; z-index: 10;
    }}
    .sq {{ width: 14px; height: 14px; background: {t['accent']}; transform: rotate(45deg); display: inline-block; }}
    h1 {{
      margin: {'26px 0 12px' if vertical else '20px 0 10px'};
      font-size: {'104px' if vertical else '74px'}; font-weight: 900; line-height: 1.02; letter-spacing: -3px;
      max-width: {'960px' if vertical else '710px'}; z-index: 10;
    }}
    .sub {{
      margin: 0; font-size: {'44px' if vertical else '33px'}; font-weight: 790; color: {t['accent']};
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
      background: {t['card']}; border: 3px solid {t['accent']}; border-bottom: 9px solid {t['gold']}; border-radius: 22px;
      padding: {'42px 34px' if vertical else '26px 32px'};
      box-shadow: 0 24px 56px rgba(0,0,0,0.56); text-align: center;
    }}
    .math {{ font-size: {'70px' if vertical else '50px'}; color: {t['gold']}; white-space: nowrap; }}
    .katex {{ font-size: 1em; }}
    .cta {{
      margin: {'24px 0 0' if vertical else '14px 0 0'};
      font-size: {'38px' if vertical else '28px'}; font-weight: 810; color: {t['text']};
    }}
    .foot {{
      position: absolute; left: {'60px' if vertical else '56px'}; bottom: {'48px' if vertical else '22px'};
      font-size: {'27px' if vertical else '20px'}; font-weight: 700; color: {t['muted']}; z-index: 12;
    }}
  </style>
</head>
<body>
  <main id="stage">
    <div class="hatch"></div>
    <p class="pill"><span class="sq"></span>BAB 5 · CONTOH 3 · NO. {num_s}</p>
    <h1>{title_html}</h1>
    <p class="sub">{html_lib.escape(q['thumb_sub'])}</p>
    <img class="person" src="assets/{PRESENTER}" alt="">
    <div class="card-wrap">
      <div class="card">
        <div class="math" id="f"></div>
        <p class="cta">Bisa jawab dalam 12 detik?</p>
      </div>
    </div>
    <div class="foot">Persamaan Kuadrat Baru · Matematika SMA</div>
  </main>
  <script src="assets/katex/katex.min.js"></script>
  <script>
    const el = document.getElementById('f');
    katex.render({json.dumps(q['thumb_tex'])}, el, {{ throwOnError: true }});
    const k = el.querySelector('.katex');
    if (k) {{
      const avail = el.clientWidth - 20;
      const kw = k.getBoundingClientRect().width;
      if (avail > 0 && kw > avail) el.style.fontSize = Math.max(32, parseFloat(getComputedStyle(el).fontSize) * avail / kw) + 'px';
    }}
    window.__ready = document.fonts.ready;
  </script>
</body>
</html>
"""
        (lesson_dir / fname).write_text(t_html, encoding="utf-8")

    # SEO metadata .txt (tanpa membocorkan jawaban akhir & tanpa < / >)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for t_str in q["seo_titles"]:
        assert len(t_str) <= 100, f"Title too long ({len(t_str)}): {t_str}"
        assert "<" not in t_str and ">" not in t_str
    assert "<" not in q["seo_open"] and ">" not in q["seo_open"]
    assert "<" not in q["seo_summary"] and ">" not in q["seo_summary"]
    meta = f"""PILIHAN JUDUL
1. {q['seo_titles'][0]}
2. {q['seo_titles'][1]}
3. {q['seo_titles'][2]}

DESKRIPSI
{q['seo_open']}

{q['seo_summary']} Coba jawab dulu selama hitung mundur 12 detik sebelum lihat pembahasan dan trik kilatnya di video!

Sumber: Big Book Matematika SMA (bab-05-persamaan-kuadrat.pdf), CONTOH SOAL & PEMBAHASAN - 3, Nomor {q['num']}, halaman cetak {q['page']}. Ini adalah materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

TAG
{q['seo_tags']}

HASHTAG
#PersamaanKuadrat #PersamaanKuadratBaru #MatematikaSMA #Shorts

CAPTION REELS/TIKTOK
{q['tiktok_cap']}

ASET
contoh-soal-{num_s}.mp4
thumbnail-contoh-soal-{num_s}-youtube.png
thumbnail-contoh-soal-{num_s}-vertical.png

TEKNIS
HyperFrames 0.10.85 · 1080×1920 · 30 fps
Tema: Obsidian Blueprint — Signal Amber & Electric Lime (berbeda dari Contoh Soal & Pembahasan 1 dan 2)
Narasi: {VOICE}, rate +4%, pitch +0Hz
Durasi: {duration:.3f} detik ({round(duration * FPS)} frame)
"""
    (OUT_DIR / f"contoh-soal-{num_s}.txt").write_text(meta, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--soal", type=int, nargs="*", help="Specific question numbers (17..23)")
    ap.add_argument("--all", action="store_true", help="Build all 7 questions (17..23)")
    ap.add_argument("--skip-audio", action="store_true", help="Reuse existing vo.mp3/vo.words.json/vo_norm.wav")
    args = ap.parse_args()

    selected = list(range(17, 24)) if args.all else (args.soal or [])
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
