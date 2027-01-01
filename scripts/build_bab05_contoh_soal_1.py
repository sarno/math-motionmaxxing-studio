#!/usr/bin/env python3
"""build_bab05_contoh_soal_1.py - Generate 11 portrait quiz videos (HyperFrames + Gadis TTS + offline KaTeX)
for Bab 5 Persamaan Kuadrat: CONTOH SOAL & PEMBAHASAN - 1 (halaman cetak 91-97).

Usage:
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_1.py --soal 1
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_1.py --all
  .venv/Scripts/python.exe scripts/build_bab05_contoh_soal_1.py --all --skip-audio   # rebuild HTML/CSS only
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
INTER_LINE_GAP = 0.52
THINK_SEC = 12.0
TAIL_HOLD = 1.15
VOICE = "id-ID-GadisNeural"
PRESENTER = "presenter.png"

THEMES = {
    "mint": {
        "bg": "#080f14",
        "glow1": "#154442",
        "glow2": "#2a2114",
        "card": "#131922",
        "card_inner": "#0d1219",
        "border": "#2a3c44",
        "accent": "#8de9d2",
        "accent_soft": "#173432",
        "gold": "#ffdf8b",
        "gold_soft": "#302612",
        "trap": "#fda4af",
        "trap_bg": "#2b141a",
        "trap_border": "#fb7185",
        "text": "#f3f7fa",
        "muted": "#b4c6d4",
        "ink": "#8de9d2",
        "ink_alt": "#ffdf8b",
    },
    "sky": {
        "bg": "#090b16",
        "glow1": "#163358",
        "glow2": "#2c2212",
        "card": "#131724",
        "card_inner": "#0c101b",
        "border": "#2d3a56",
        "accent": "#38bdf8",
        "accent_soft": "#112842",
        "gold": "#fbbf24",
        "gold_soft": "#2f240e",
        "trap": "#fda4af",
        "trap_bg": "#2b141d",
        "trap_border": "#fb7185",
        "text": "#f2f6ff",
        "muted": "#b4c2dc",
        "ink": "#38bdf8",
        "ink_alt": "#fbbf24",
    },
}

POOL_SVG = """
<svg class="pool-svg" viewBox="0 0 820 310" role="img" aria-label="Kolam renang luas 180 meter persegi dikelilingi jalan selebar 2 meter">
  <rect x="130" y="24" width="560" height="248" rx="18" fill="#182738" stroke="#38bdf8" stroke-width="4" stroke-dasharray="10 6"/>
  <rect x="206" y="76" width="408" height="144" rx="10" fill="#0d4a6e" stroke="#7dd3fc" stroke-width="4"/>
  <text x="410" y="158" text-anchor="middle" fill="#e0f2fe" font-size="34" font-weight="800">180 m²</text>
  <text x="410" y="114" text-anchor="middle" fill="#bae6fd" font-size="25" font-weight="700">x</text>
  <text x="234" y="158" text-anchor="middle" fill="#bae6fd" font-size="25" font-weight="700">y</text>
  <!-- Jalan 2 m indicators -->
  <path d="M132 148 H204 M142 140 L132 148 L142 156 M194 140 L204 148 L194 156" fill="none" stroke="#fbbf24" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="168" y="132" text-anchor="middle" fill="#fde68a" font-size="24" font-weight="800">2 m</text>
  <path d="M616 148 H688 M626 140 L616 148 L626 156 M678 140 L688 148 L678 156" fill="none" stroke="#fbbf24" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="652" y="132" text-anchor="middle" fill="#fde68a" font-size="24" font-weight="800">2 m</text>
  <path d="M410 26 V74 M402 36 L410 26 L418 36 M402 64 L410 74 L418 64" fill="none" stroke="#fbbf24" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="458" y="58" text-anchor="middle" fill="#fde68a" font-size="24" font-weight="800">2 m</text>
  <text x="410" y="256" text-anchor="middle" fill="#fde68a" font-size="24" font-weight="800">Jalan sekeliling 2 m · x − y = 3 m</text>
</svg>
""".strip()


QUESTIONS = [
    {
        "num": 1,
        "theme": "mint",
        "title_lines": ["Cari Nilai a", "&amp; Akar Lain"],
        "short_topic": "Akar Diketahui, Cari Koefisien",
        "thumb_sub": "Jangan Langsung Difaktorkan!",
        "thumb_tex": r"ax^2+5x-12=0",
        "page": 91,
        "problem_text": "Jika salah satu akar persamaan berikut adalah <strong>2</strong>, maka ...",
        "problem_tex": r"ax^2 + 5x - 12 = 0",
        "problem_chips": [r"x_1 = 2", r"\text{Cari } a \text{ dan } x_2"],
        "options_layout": "stack",
        "options": [
            ("A", r"a=\tfrac{1}{2},\text{ akar lain }12"),
            ("B", r"a=\tfrac{1}{4},\text{ akar lain }12"),
            ("C", r"a=\tfrac{1}{3},\text{ akar lain }-12"),
            ("D", r"a=\tfrac{2}{3},\text{ akar lain }10"),
            ("E", r"a=\tfrac{1}{2},\text{ akar lain }-12"),
        ],
        "hook_vo": "Satu akar sudah dikasih tahu, dua. Bisa cari nilai aa dan akar lainnya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi akar x = 2",
                "rows": [
                    {"tex": r"a(2)^2 + 5(2) - 12 = 0", "size": "lg", "color": "text"},
                    {"tex": r"4a - 2 = 0 \;\Rightarrow\; a = \tfrac{1}{2}", "size": "lg", "color": "accent", "cue": "hasilnya"},
                ],
                "note": "Akar selalu bikin ruas kiri jadi nol.",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Karena dua itu akar, langsung masukin aja ke persamaan. Empat aa ditambah sepuluh dikurangi dua belas sama dengan nol. Berarti empat aa sama dengan dua, hasilnya aa setengah.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Pakai hasil kali akar",
                "rows": [
                    {"tex": r"x_1 \cdot x_2 = \dfrac{c}{a}", "size": "lg", "color": "gold"},
                    {"tex": r"2 \cdot x_2 = \dfrac{-12}{\tfrac{1}{2}} = -24", "size": "md", "color": "text", "cue": "kalinya"},
                ],
                "trap": "Hati-hati! Nilai c = −12, tanda minusnya wajib ikut.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Biar nggak capek memfaktorkan, pakai rumus hasil kali akar aja. Hasil kalinya ce per aa. Hati-hati, ce itu negatif dua belas, jangan sampai minusnya ketinggalan. Dua kali eks dua sama dengan negatif dua puluh empat.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Akar lainnya ketemu!",
                "rows": [
                    {"tex": r"x_2 = \dfrac{-24}{2} = -12", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"a = \tfrac{1}{2},\; x_2 = -12",
                "trick": "Habis ketemu a, langsung pakai hasil kali akar c/a biar anti ribet.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Bagi dua, ketemu eks dua sama dengan negatif dua belas. Jadi jawabannya E. Trik kilatnya, habis dapat koefisien, langsung sikat pakai ce per aa daripada bongkar faktor lagi.",
            },
        ],
        "seo_titles": [
            "Cari Koefisien dan Akar Lain Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Substitusi Akar & Hasil Kali Akar Persamaan Kuadrat | Latihan UTBK-SNBT",
            "Menentukan Nilai a dan Akar Lain dari Satu Akar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih cara mencari koefisien a dan akar lain persamaan kuadrat saat satu akarnya diketahui sebagai latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Keterampilan substitusi dan hubungan hasil kali akar ini juga relevan untuk kemampuan aljabar Pengetahuan Kuantitatif pada UTBK-SNBT."
        ),
        "seo_summary": "Kita memasukkan akar yang diketahui untuk menemukan koefisien, lalu memakai hubungan hasil kali akar tanpa perlu memfaktorkan ulang.",
        "seo_tags": "persamaan kuadrat, akar persamaan kuadrat, hasil kali akar, mencari nilai a, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Satu akar udah dikasih tahu? Jangan langsung ribet faktorkan! Pakai trik hasil kali akar ini biar auto beres.",
        "emphasis": r"^(dua|akar|setengah|minus|negatif|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 2,
        "theme": "mint",
        "title_lines": ["Akar Tunggal", "Cari a + b"],
        "short_topic": "Akar Kembar Persamaan Kuadrat",
        "thumb_sub": "Ubah ke Kuadrat Sempurna!",
        "thumb_tex": r"\tfrac{1}{4}x^2+bx+a=0",
        "page": 91,
        "problem_text": "Jika <strong>2</strong> adalah satu-satunya akar persamaan berikut, nilai <strong>a + b</strong> = ...",
        "problem_tex": r"\tfrac{1}{4}x^2 + bx + a = 0",
        "problem_chips": [r"\text{Akar tunggal } x = 2", r"\text{Cari } a + b"],
        "options_layout": "grid",
        "options": [
            ("A", r"32"),
            ("B", r"2"),
            ("C", r"0"),
            ("D", r"-2"),
            ("E", r"-32"),
        ],
        "hook_vo": "Dua adalah satu-satunya akar persamaan ini. Bisa cari nilai aa ditambah be dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Hilangkan pecahan dulu",
                "rows": [
                    {"tex": r"\tfrac{1}{4}x^2 + bx + a = 0 \;\xrightarrow{\times 4}", "size": "md", "color": "text"},
                    {"tex": r"x^2 + 4bx + 4a = 0", "size": "xl", "color": "accent", "cue": "hasilnya"},
                ],
                "note": "Koefisien x² jadi 1 supaya gampang dicocokkan.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Biar pecahannya nggak ganggu, kita kali semua suku dengan empat. Hasilnya eks kuadrat ditambah empat be eks ditambah empat aa sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Susun dari akar tunggal 2",
                "rows": [
                    {"tex": r"(x - 2)^2 = 0", "size": "lg", "color": "gold"},
                    {"tex": r"x^2 - 4x + 4 = 0", "size": "xl", "color": "text", "cue": "bongkar"},
                ],
                "note": "Akar tunggal berarti kedua akarnya kembar di 2.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Karena dua adalah satu-satunya akar, berarti akarnya kembar. Bentuknya pasti eks dikurangi dua kuadrat sama dengan nol. Kalau kita bongkar, jadi eks kuadrat dikurangi empat eks ditambah empat sama dengan nol.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Cocokkan koefisiennya",
                "rows": [
                    {"tex": r"4b = -4 \;\Rightarrow\; b = -1", "size": "lg", "color": "text"},
                    {"tex": r"4a = 4 \;\Rightarrow\; a = 1", "size": "lg", "color": "accent", "cue": "berarti"},
                ],
                "trap": "Jangan ketukar! Di soal ini huruf a jadi konstanta, bukan depan x².",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Tinggal cocokin posisi. Empat be sama dengan negatif empat, jadi be negatif satu. Jangan ketukar posisi ya, di sini aa itu konstanta. Berarti empat aa sama dengan empat, jadi aa satu.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Jumlahkan a dan b",
                "rows": [
                    {"tex": r"a + b = 1 + (-1) = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"a + b = 0",
                "trick": "Akar tunggal r selalu berbentuk (x − r)² = 0. Langsung cocokkan koefisien!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jumlahin aja, satu ditambah negatif satu sama dengan nol. Jawabannya C. Trik kilatnya, kalau ada akar tunggal er, langsung bikin eks dikurangi er kuadrat sama dengan nol.",
            },
        ],
        "seo_titles": [
            "Akar Tunggal Persamaan Kuadrat: Cari Nilai a + b | Latihan TKA Matematika SMA",
            "Menentukan Koefisien dari Akar Kembar | Latihan UTBK-SNBT",
            "Soal Akar Satu-satunya Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih cara membaca syarat akar tunggal (akar kembar) dan mencocokkan koefisien persamaan kuadrat untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Strategi menyusun ulang bentuk kuadrat sempurna ini membantu menyelesaikan soal manipulasi aljabar pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita membersihkan pecahan dengan mengalikan empat, menyusun bentuk kuadrat sempurna dari akar kembar, lalu mencocokkan koefisiennya.",
        "seo_tags": "akar tunggal, akar kembar, persamaan kuadrat, kuadrat sempurna, TKA Matematika SMA, UTBK SNBT, Pengetahuan Kuantitatif, ujian sekolah SMA",
        "tiktok_cap": "Jangan bingung kalau huruf a malah jadi konstanta! Trik akar tunggal ini bikin kamu auto paham.",
        "emphasis": r"^(kembar|bongkar|ketukar|konstanta|nol|jawabannya|trik|kilatnya|c)[.,!?]?$",
    },
    {
        "num": 3,
        "theme": "mint",
        "title_lines": ["Pecahan Berulang", "Tak Hingga"],
        "short_topic": "Pecahan Bersusun Tak Hingga",
        "thumb_sub": "Misalkan Ekornya x!",
        "thumb_tex": r"\cfrac{2}{5+\cfrac{6}{5+\cdots}}",
        "page": 92,
        "problem_class": "tall-frac",
        "problem_text": "Tentukan nilai dari pecahan bersusun tak hingga berikut:",
        "problem_tex": r"\cfrac{2}{5 + \cfrac{6}{5 + \cfrac{6}{5 + \cdots}}}",
        "problem_chips": [r"\text{Pola berulang tak hingga}"],
        "options_layout": "grid",
        "options": [
            ("A", r"\dfrac{2}{11}"),
            ("B", r"\dfrac{1}{4}"),
            ("C", r"\dfrac{1}{2}"),
            ("D", r"\dfrac{4}{11}"),
            ("E", r"\dfrac{1}{3}"),
        ],
        "hook_vo": "Pecahan bersusun kayak tangga tak berujung ini kelihatannya serem. Bisa cari nilainya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Misalkan penyebutnya x",
                "rows": [
                    {"tex": r"x = 5 + \dfrac{6}{5 + \frac{6}{5 + \cdots}}", "size": "md", "color": "text"},
                    {"tex": r"x = 5 + \dfrac{6}{x},\quad x > 0", "size": "lg", "color": "accent", "cue": "persamaannya"},
                ],
                "note": "Karena tak hingga, ekor di bawah sama persis dengan x.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Aslinya simpel banget, jangan ketipu tampangnya. Misalin aja seluruh penyebut di bawah angka dua itu sebagai eks. Karena berulang terus tanpa habis, persamaannya jadi eks sama dengan lima ditambah enam per eks, dengan eks positif.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Ubah ke persamaan kuadrat",
                "rows": [
                    {"tex": r"x^2 = 5x + 6", "size": "lg", "color": "text"},
                    {"tex": r"x^2 - 5x - 6 = 0", "size": "xl", "color": "gold", "cue": "pindahin"},
                ],
                "note": "Kalikan kedua ruas dengan x, lalu kumpulkan ke kiri.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Kali kedua ruas dengan eks, dapat eks kuadrat sama dengan lima eks ditambah enam. Pindahin ke kiri, jadi eks kuadrat dikurangi lima eks dikurangi enam sama dengan nol.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Faktorkan & pilih yang positif",
                "rows": [
                    {"tex": r"(x - 6)(x + 1) = 0", "size": "lg", "color": "text"},
                    {"tex": r"x = 6 \quad (x = -1 \text{ ditolak})", "size": "md", "color": "accent", "cue": "ambil"},
                ],
                "trap": "Semua suku di penyebut positif, jadi x = −1 wajib dicoret!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Kita faktorkan jadi eks dikurangi enam kali eks ditambah satu. Karena semua angkanya positif, nilai eks nggak mungkin negatif satu. Jadi kita ambil eks sama dengan enam.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Bagi pembilang dengan x",
                "rows": [
                    {"tex": r"\dfrac{2}{x} = \dfrac{2}{6} = \dfrac{1}{3}", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "E",
                "answer_text": r"\dfrac{1}{3}",
                "trick": "Ekor berulang tak hingga langsung ganti jadi x, lalu jangan lupa pembilang di atas!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Terakhir, jangan lupa masih ada angka dua di paling atas. Dua dibagi enam sama dengan satu per tiga. Jawabannya E. Trik kilatnya, ganti ekor berulang jadi eks, terus cek pembilang di atas.",
            },
        ],
        "seo_titles": [
            "Pecahan Bersusun Tak Hingga Pakai Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Menghitung Pecahan Berulang Tak Hingga | Latihan UTBK-SNBT",
            "Soal Pecahan Bertingkat Tak Terbatas | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini menunjukkan cara mengubah pecahan bersusun tak hingga menjadi persamaan kuadrat sederhana untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Teknik pemodelan pola berulang seperti ini sangat berguna untuk soal manipulasi aljabar dan Penalaran Matematika pada UTBK-SNBT."
        ),
        "seo_summary": "Kita memisalkan bagian penyebut yang berulang sebagai x, menyelesaikan persamaan kuadratnya, membuang akar negatif, lalu membagi pembilang atas.",
        "seo_tags": "pecahan bersusun tak hingga, pecahan berulang, persamaan kuadrat, pemodelan aljabar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Pecahan bersusun tak hingga bikin pusing? Ganti ekornya jadi x, satu langkah langsung kelar!",
        "emphasis": r"^(serem|simpel|positif|pindahin|negatif|enam|atas|jawabannya|trik|kilatnya|e)[.,!?]?$",
    },
    {
        "num": 4,
        "theme": "mint",
        "title_lines": ["Selisih Kuadrat", "Akar p dan q"],
        "short_topic": "Identitas Simetris Akar",
        "thumb_sub": "Jangan Cari p & q Satu-satu!",
        "thumb_tex": r"p^2-2pq+q^2=8a",
        "page": 93,
        "problem_text": "Akar-akar persamaan berikut adalah <strong>p</strong> dan <strong>q</strong>. Cari nilai <strong>a</strong>!",
        "problem_tex": r"x^2 + ax - 4 = 0",
        "problem_chips": [r"p^2 - 2pq + q^2 = 8a", r"\text{Cari nilai } a"],
        "options_layout": "grid",
        "options": [
            ("A", r"-8"),
            ("B", r"-4"),
            ("C", r"4"),
            ("D", r"6"),
            ("E", r"8"),
        ],
        "hook_vo": "Diketahui pe kuadrat dikurangi dua pe ki ditambah ki kuadrat sama dengan delapan aa. Bisa cari aa dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Ambil jumlah dan hasil kali",
                "rows": [
                    {"tex": r"p + q = -a", "size": "xl", "color": "accent"},
                    {"tex": r"p \cdot q = -4", "size": "xl", "color": "gold", "cue": "hasil"},
                ],
                "note": "Dari x² + ax − 4 = 0, koefisien depannya 1.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Jangan cari pe dan ki satu-satu, nanti keburu tua. Langsung ambil jumlah akar pe tambah ki sama dengan negatif aa, dan hasil kali akar pe kali ki sama dengan negatif empat.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Ubah ke bentuk (p + q) dan pq",
                "rows": [
                    {"tex": r"p^2 - 2pq + q^2 = (p+q)^2 - 4pq", "size": "md", "color": "text"},
                    {"tex": r"= (-a)^2 - 4(-4) = a^2 + 16", "size": "md", "color": "accent", "cue": "hasilnya"},
                ],
                "trap": "Awas jebakan! −4 × (−4) itu +16, bukan −16.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Ubah bentuk yang diketahui jadi pe tambah ki kuadrat dikurangi empat pe ki. Masukin nilainya, hasilnya aa kuadrat ditambah enam belas. Awas jebakan tanda, negatif empat kali negatif empat itu positif enam belas.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Samakan dengan 8a",
                "rows": [
                    {"tex": r"a^2 + 16 = 8a", "size": "lg", "color": "text"},
                    {"tex": r"a^2 - 8a + 16 = 0 \;\Rightarrow\; (a-4)^2 = 0", "size": "md", "color": "gold", "cue": "kuadrat"},
                ],
                "note": "Ternyata langsung jadi kuadrat sempurna!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Samain sama delapan aa, lalu pindah ke kiri jadi aa kuadrat dikurangi delapan aa ditambah enam belas sama dengan nol. Ternyata itu bentuk kuadrat sempurna, aa dikurangi empat kuadrat sama dengan nol.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Nilai a langsung ketemu",
                "rows": [
                    {"tex": r"a = 4", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"a = 4",
                "trick": "Ingat! p² − 2pq + q² = (p + q)² − 4pq = D/a². Anti cari akar satu-satu!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jadi aa sama dengan empat, jawabannya C. Trik kilatnya, ubah pe kuadrat minus dua pe ki tambah ki kuadrat jadi jumlah kuadrat minus empat hasil kali, atau langsung de per aa kuadrat.",
            },
        ],
        "seo_titles": [
            "Identitas Selisih Kuadrat Akar Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Cara Cepat Olah p² - 2pq + q² Tanpa Cari Akar | Latihan UTBK-SNBT",
            "Menentukan Nilai a dari Hubungan Akar p dan q | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Latihan ini membahas cara mengolah bentuk kuadrat selisih akar menjadi kombinasi jumlah dan hasil kali akar sebagai persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Penguasaan identitas aljabar ini membantu menghemat waktu hitung pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita memakai rumus jumlah dan hasil kali akar, mengubah p² − 2pq + q² menjadi (p+q)² − 4pq, lalu menyelesaikan kuadrat sempurna untuk nilai a.",
        "seo_tags": "hubungan akar persamaan kuadrat, jumlah dan hasil kali akar, diskriminan, identitas aljabar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan cari p dan q satu-satu! Pakai trik identitas akar ini, langsung jadi kuadrat sempurna.",
        "emphasis": r"^(tua|negatif|enam|belas|jebakan|kuadrat|sempurna|empat|jawabannya|trik|kilatnya|c)[.,!?]?$",
    },
    {
        "num": 5,
        "theme": "mint",
        "title_lines": ["Kedua Akar", "Berkebalikan"],
        "short_topic": "Syarat Akar Saling Berkebalikan",
        "thumb_sub": "Cukup Lihat Ujung & Depan!",
        "thumb_tex": r"x_1 \cdot x_2 = 1",
        "page": 93,
        "problem_text": "Jika kedua akar persamaan berikut saling <strong>berkebalikan</strong>, nilai <strong>a</strong> = ...",
        "problem_tex": r"x^2 - (2a+3)x + 3a = 0",
        "problem_chips": [r"x_1 = \dfrac{1}{x_2}", r"\text{Cari nilai } a"],
        "options_layout": "grid",
        "options": [
            ("A", r"1"),
            ("B", r"\dfrac{1}{3}"),
            ("C", r"\dfrac{1}{4}"),
            ("D", r"-\dfrac{3}{2}"),
            ("E", r"-2"),
        ],
        "hook_vo": "Kedua akar persamaan ini saling berkebalikan. Bisa temukan nilai aa dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Arti akar berkebalikan",
                "rows": [
                    {"tex": r"x_1 = \dfrac{1}{x_2}", "size": "xl", "color": "text"},
                    {"tex": r"x_1 \cdot x_2 = 1", "size": "xl", "color": "accent", "cue": "hasil"},
                ],
                "note": "Contoh: 2 dan ½ dikalikan hasilnya 1.",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Akar saling berkebalikan artinya satu akar itu satu per akar lainnya. Kalau dikalikan, hasil kalinya pasti sama dengan satu.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Abaikan suku tengah!",
                "rows": [
                    {"tex": r"\dfrac{c}{A} = 1 \;\Rightarrow\; \dfrac{3a}{1} = 1", "size": "lg", "color": "gold"},
                    {"tex": r"3a = 1", "size": "xl", "color": "text", "cue": "tiga"},
                ],
                "trap": "Suku −(2a+3)x cuma pengecoh, nggak perlu disentuh!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Nah, suku tengah yang ada dua aa tambah tiga itu cuma numpang lewat alias pengecoh. Langsung pakai rumus hasil kali akar, konstanta dibagi koefisien depan sama dengan satu. Berarti tiga aa sama dengan satu.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Satu langkah langsung kelar",
                "rows": [
                    {"tex": r"a = \dfrac{1}{3}", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"a = \dfrac{1}{3}",
                "trick": "Akar berkebalikan ⇒ konstanta sama dengan koefisien x² (c = A).",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Bagi tiga, ketemu aa sama dengan satu per tiga. Jawabannya B. Trik kilatnya, kalau ada kalimat akar saling berkebalikan, langsung samain aja konstanta belakang dengan koefisien paling depan.",
            },
        ],
        "seo_titles": [
            "Syarat Dua Akar Saling Berkebalikan | Latihan TKA Matematika SMA",
            "Trik Cepat Soal Akar Berkebalikan Persamaan Kuadrat | Latihan UTBK-SNBT",
            "Menentukan Nilai a pada Akar Berkebalikan | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video singkat ini menjelaskan cara memanfaatkan syarat dua akar saling berkebalikan pada persamaan kuadrat untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Kemampuan mengenali informasi relevan dan mengabaikan suku pengecoh sangat berguna untuk kecepatan hitung Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita mengubah syarat berkebalikan menjadi hasil kali akar sama dengan satu, lalu langsung menyamakan konstanta dengan koefisien x².",
        "seo_tags": "akar berkebalikan, persamaan kuadrat, hasil kali akar, trik cepat matematika, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Suku tengahnya cuma numpang lewat! Kalau akar berkebalikan, 3 detik juga kelar.",
        "emphasis": r"^(berkebalikan|satu|pengecoh|belakang|depan|jawabannya|trik|kilatnya|b)[.,!?]?$",
    },
    {
        "num": 6,
        "theme": "mint",
        "title_lines": ["Akar Berbentuk", "(p+1) &amp; (p−1)"],
        "short_topic": "Dua Akar Berbentuk p+1 dan p−1",
        "thumb_sub": "Jumlahkan Biar +1 &amp; −1 Hilang!",
        "thumb_tex": r"(p+1)+(p-1)=4",
        "page": 94,
        "problem_text": "Jika <strong>(p + 1)</strong> dan <strong>(p − 1)</strong> akar persamaan berikut, nilai <strong>a</strong> = ...",
        "problem_tex": r"x^2 - 4x + a = 0",
        "problem_chips": [r"x_1 = p+1,\; x_2 = p-1", r"\text{Cari nilai } a"],
        "options_layout": "grid",
        "options": [
            ("A", r"0"),
            ("B", r"1"),
            ("C", r"2"),
            ("D", r"3"),
            ("E", r"4"),
        ],
        "hook_vo": "Akar-akarnya pe tambah satu dan pe kurang satu. Bisa cari nilai aa dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Jumlahkan kedua akar",
                "rows": [
                    {"tex": r"(p+1) + (p-1) = -\dfrac{-4}{1}", "size": "lg", "color": "text"},
                    {"tex": r"2p = 4 \;\Rightarrow\; p = 2", "size": "xl", "color": "accent", "cue": "hilang"},
                ],
                "trap": "Hati-hati tanda! Rumus jumlah akar −b/a = −(−4) = +4.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Paling enak kita jumlahin dulu, karena plus satu dan minus satu langsung hilang. Hati-hati tanda minus di rumus jumlah akar ya, negatif dari negatif empat itu positif empat. Jadi dua pe sama dengan empat, pe ketemu dua.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Temukan kedua akarnya",
                "rows": [
                    {"tex": r"x_1 = 2 + 1 = 3", "size": "xl", "color": "gold"},
                    {"tex": r"x_2 = 2 - 1 = 1", "size": "xl", "color": "gold", "cue": "satu"},
                ],
                "note": "Substitusi p = 2 ke masing-masing akar.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Karena pe dua, langsung kelihatan kedua akarnya. Yang pertama dua tambah satu jadi tiga, yang kedua dua kurang satu jadi satu.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Kalikan untuk nilai a",
                "rows": [
                    {"tex": r"a = x_1 \cdot x_2 = 3 \cdot 1 = 3", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"a = 3",
                "trick": "Kalau akar berbentuk (p+k) dan (p−k), jumlahkan dulu agar k langsung habis!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Nilai aa itu hasil kali akar. Tiga dikali satu sama dengan tiga. Jawabannya D. Trik kilatnya, kalau lihat akar kembar beda tanda seperti ini, jumlahkan dulu biar angkanya langsung bersih.",
            },
        ],
        "seo_titles": [
            "Akar (p+1) dan (p-1) pada Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Cari Nilai a dari Dua Akar Simetris | Latihan UTBK-SNBT",
            "Hubungan Jumlah dan Hasil Kali Akar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini melatih penggunaan rumus jumlah dan hasil kali akar ketika kedua akar berbentuk p+1 dan p−1 sebagai persiapan TKA Matematika SMA dan ujian sekolah SMA. "
            "Strategi eliminasi simbol yang cepat ini mendukung penyelesaian soal aljabar pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menjumlahkan kedua akar agar +1 dan −1 saling menghilangkan, menemukan nilai p, lalu mengalikan kedua akar untuk memperoleh a.",
        "seo_tags": "persamaan kuadrat, jumlah akar, hasil kali akar, hubungan akar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Lihat (p+1) dan (p−1)? Jumlahkan aja dulu biar +1 dan −1 langsung hilang!",
        "emphasis": r"^(hilang|positif|dua|tiga|satu|jawabannya|trik|kilatnya|d)[.,!?]?$",
    },
    {
        "num": 7,
        "theme": "sky",
        "title_lines": ["Syarat Linier", "x₁ + 2x₂ = 1"],
        "short_topic": "Persamaan Kuadrat Bersyarat Akar",
        "thumb_sub": "Eliminasi dengan Jumlah Akar!",
        "thumb_tex": r"x_1+2x_2=1",
        "page": 94,
        "problem_text": "Persamaan berikut berakar <strong>x₁</strong> dan <strong>x₂</strong>. Jika <strong>x₁ + 2x₂ = 1</strong>, nilai <strong>a</strong> = ...",
        "problem_tex": r"x^2 + ax - 2a^2 = 0",
        "problem_chips": [r"x_1 + 2x_2 = 1", r"\text{Cari nilai } a"],
        "options_layout": "grid",
        "options": [
            ("A", r"-\dfrac{1}{3}"),
            ("B", r"-\dfrac{1}{4}"),
            ("C", r"\dfrac{1}{4}"),
            ("D", r"\dfrac{1}{3}"),
            ("E", r"\dfrac{2}{3}"),
        ],
        "hook_vo": "Ada syarat eks satu tambah dua eks dua sama dengan satu. Bisa cari nilai aa dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Eliminasi dengan jumlah akar",
                "rows": [
                    {"tex": r"x_1 + 2x_2 = 1", "size": "lg", "color": "text"},
                    {"tex": r"x_1 + x_2 = -a \;\Rightarrow\; x_2 = 1 + a", "size": "md", "color": "accent", "cue": "kurangin"},
                ],
                "note": "Persamaan (1) dikurangi persamaan (2) langsung dapat x₂.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Kita pasangkan syarat soal sama rumus jumlah akar, eks satu tambah eks dua sama dengan negatif aa. Langsung kurangin aja, eks satu hilang, jadi eks dua sama dengan satu tambah aa.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Cari pasangan x₁",
                "rows": [
                    {"tex": r"x_1 + (1 + a) = -a", "size": "lg", "color": "text"},
                    {"tex": r"x_1 = -1 - 2a", "size": "xl", "color": "gold", "cue": "hasilnya"},
                ],
                "note": "Substitusi x₂ = 1 + a ke jumlah akar.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Masukin balik eks dua ke jumlah akar. Pindahkan satu tambah aa ke kanan, hasilnya eks satu sama dengan negatif satu dikurangi dua aa.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Masukkan ke hasil kali akar",
                "rows": [
                    {"tex": r"(-1 - 2a)(1 + a) = -2a^2", "size": "lg", "color": "text"},
                    {"tex": r"-2a^2 - 3a - 1 = -2a^2", "size": "lg", "color": "accent", "cue": "coret"},
                ],
                "trap": "Tanda minus di (−1−2a) kena semua suku saat dikalikan!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Sekarang pakai hasil kali akar sama dengan negatif dua aa kuadrat. Pas dibuka, hati-hati tanda minusnya kena semua suku. Eh, negatif dua aa kuadrat di kiri dan kanan bisa langsung kita coret!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Sisa persamaan linier simpel",
                "rows": [
                    {"tex": r"-3a - 1 = 0 \;\Rightarrow\; a = -\dfrac{1}{3}", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "A",
                "answer_text": r"a = -\dfrac{1}{3}",
                "trick": "Kurangkan syarat linier dengan x₁+x₂ = −b/a, biar kuadratnya sering saling coret!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Sisa negatif tiga aa sama dengan satu, berarti aa negatif satu per tiga. Jawabannya A. Trik kilatnya, eliminasi syarat soal pakai jumlah akar, terus manfaatkan hasil kali akar.",
            },
        ],
        "seo_titles": [
            "Persamaan Kuadrat dengan Syarat x1 + 2x2 = 1 | Latihan TKA Matematika SMA",
            "Eliminasi Jumlah Akar untuk Cari Koefisien | Latihan UTBK-SNBT",
            "Menentukan Nilai a dari Hubungan Linier Akar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih cara menyelesaikan persamaan kuadrat bersyarat linier antar akar menggunakan eliminasi dan hasil kali akar untuk TKA Matematika SMA dan ujian sekolah SMA. "
            "Alur berpikir sistematis ini membantu menyelesaikan soal aljabar parameter pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita mengurangkan syarat soal dengan rumus jumlah akar untuk mendapatkan kedua akar dalam variabel a, lalu memasukkan ke rumus hasil kali akar hingga suku kuadratnya saling coret.",
        "seo_tags": "persamaan kuadrat, syarat akar, x1 + 2x2, jumlah dan hasil kali akar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan panik lihat −2a²! Begitu dibuka, suku kuadratnya malah saling coret sendiri.",
        "emphasis": r"^(kurangin|hilang|hasilnya|minus|coret|negatif|jawabannya|trik|kilatnya|a)[.,!?]?$",
    },
    {
        "num": 8,
        "theme": "sky",
        "title_lines": ["Jumlah Kuadrat", "Akar = 48"],
        "short_topic": "Jumlah Kuadrat Akar x₁² + x₂²",
        "thumb_sub": "Jangan Lupa Syarat p &gt; 0!",
        "thumb_tex": r"x_1^2+x_2^2=48",
        "page": 95,
        "problem_text": "Persamaan berikut (<strong>p &gt; 0</strong>) berakar <strong>x₁, x₂</strong>. Jika <strong>x₁² + x₂² = 48</strong>, nilai <strong>p</strong> = ...",
        "problem_tex": r"x^2 - px + p = 0",
        "problem_chips": [r"p > 0", r"x_1^2 + x_2^2 = 48"],
        "options_layout": "grid",
        "options": [
            ("A", r"2"),
            ("B", r"4"),
            ("C", r"6"),
            ("D", r"8"),
            ("E", r"10"),
        ],
        "hook_vo": "Jumlah kuadrat akar sama dengan empat puluh delapan, dengan pe lebih dari nol. Bisa cari pe dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Ambil S dan P dari soal",
                "rows": [
                    {"tex": r"S = x_1 + x_2 = p", "size": "xl", "color": "accent"},
                    {"tex": r"P = x_1 \cdot x_2 = p", "size": "xl", "color": "gold", "cue": "hasil"},
                ],
                "note": "Dua-duanya kebetulan bernilai p!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Dari eks kuadrat dikurangi pe eks ditambah pe sama dengan nol, kita langsung dapat jumlah akar es sama dengan pe, dan hasil kali akar pe besar juga sama dengan pe.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Pakai identitas S² − 2P",
                "rows": [
                    {"tex": r"x_1^2 + x_2^2 = S^2 - 2P = 48", "size": "md", "color": "text"},
                    {"tex": r"p^2 - 2p - 48 = 0", "size": "xl", "color": "accent", "cue": "pindahin"},
                ],
                "note": "Jangan sampai lupa koefisien −2 pada −2P!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Masukin ke rumus jumlah kuadrat akar, es kuadrat dikurangi dua pe besar sama dengan empat puluh delapan. Jangan lupa angka duanya ya. Pindahin ke kiri jadi pe kuadrat dikurangi dua pe dikurangi empat puluh delapan sama dengan nol.",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Faktorkan & cek syarat p > 0",
                "rows": [
                    {"tex": r"(p - 8)(p + 6) = 0", "size": "lg", "color": "text"},
                    {"tex": r"p = 8 \quad \text{atau} \quad p = -6", "size": "lg", "color": "gold", "cue": "positif"},
                ],
                "trap": "Di soal tertulis p > 0, jadi p = −6 wajib gugur!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Cari dua angka yang dikali negatif empat puluh delapan dan dijumlah negatif dua, ketemu negatif delapan dan enam. Karena soal minta pe positif, negatif enam kita coret.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Nilai p yang memenuhi",
                "rows": [
                    {"tex": r"p = 8", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"p = 8",
                "trick": "Hafal satu paket: x₁² + x₂² = S² − 2P, lalu selalu cek syarat tanda variabel!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jadi nilai pe adalah delapan, jawabannya D. Trik kilatnya, ingat selalu jumlah kuadrat akar itu es kuadrat dikurangi dua pe, dan selalu cek syarat lebih dari nol.",
            },
        ],
        "seo_titles": [
            "Jumlah Kuadrat Akar x1² + x2² = 48 | Latihan TKA Matematika SMA",
            "Menentukan Parameter p dari Identitas Kuadrat Akar | Latihan UTBK-SNBT",
            "Soal x1² + x2² Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini melatih penyelesaian soal jumlah kuadrat akar persamaan kuadrat dengan identitas S² − 2P sebagai latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Ketelitian memilih nilai parameter berdasarkan syarat p > 0 juga melatih logika aljabar pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita menyatakan jumlah dan hasil kali akar dalam p, menyusun persamaan kuadrat dari S² − 2P = 48, memfaktorkannya, lalu memilih nilai p yang positif.",
        "seo_tags": "jumlah kuadrat akar, x1 kuadrat tambah x2 kuadrat, persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Ingat satu rumus aja: S² − 2P! Jangan lupa coret akar yang melanggar syarat p > 0.",
        "emphasis": r"^(duanya|pindahin|positif|coret|delapan|jawabannya|trik|kilatnya|d)[.,!?]?$",
    },
    {
        "num": 9,
        "theme": "sky",
        "title_lines": ["Pangkat Lima", "α⁵ + β⁵"],
        "short_topic": "Jumlah Pangkat Lima Akar",
        "thumb_sub": "Pakai Trik Pola Fibonacci!",
        "thumb_tex": r"\alpha^5 + \beta^5 = \text{?}",
        "page": 95,
        "problem_text": "Jika <strong>α</strong> dan <strong>β</strong> akar persamaan berikut, nilai <strong>α⁵ + β⁵</strong> = ...",
        "problem_tex": r"x^2 - x - 1 = 0",
        "problem_chips": [r"\text{Cari } \alpha^5 + \beta^5"],
        "options_layout": "grid",
        "options": [
            ("A", r"3"),
            ("B", r"5"),
            ("C", r"6"),
            ("D", r"11"),
            ("E", r"13"),
        ],
        "hook_vo": "Disuruh cari alfa pangkat lima ditambah beta pangkat lima. Ini bukan ujian kesabaran kok! Bisa dapat dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari modal S₁ dan S₂ dulu",
                "rows": [
                    {"tex": r"S_1 = \alpha+\beta = 1,\quad P = \alpha\beta = -1", "size": "md", "color": "text"},
                    {"tex": r"S_2 = S_1^2 - 2P = 1 - 2(-1) = 3", "size": "md", "color": "accent", "cue": "hasilnya"},
                ],
                "trap": "Hati-hati! −2 × (−1) = +2, jadi S₂ = 3 (bukan −1).",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Jangan dikali manual sampai keriting. Kita cari modal awal dulu, es satu sama dengan satu dan pe sama dengan negatif satu. Jadi es dua itu satu kuadrat dikurangi dua kali negatif satu, hasilnya tiga.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Pola ajaib dari x² = x + 1",
                "rows": [
                    {"tex": r"x^2 = x + 1 \;\Rightarrow\; x^n = x^{n-1} + x^{n-2}", "size": "md", "color": "gold"},
                    {"tex": r"S_n = S_{n-1} + S_{n-2}", "size": "xl", "color": "accent", "cue": "jumlah"},
                ],
                "note": "Berlaku untuk αⁿ + βⁿ karena keduanya akar!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Nah ini trik gokilnya. Dari persamaan awal, eks kuadrat sama dengan eks tambah satu. Artinya setiap pangkat baru itu cuma jumlah dua pangkat sebelumnya, persis kayak deret Fibonacci!",
            },
            {
                "label": "LANGKAH 3",
                "heading": "Naikkan pelan sampai S₅",
                "rows": [
                    {"tex": r"S_3 = S_2 + S_1 = 3 + 1 = 4", "size": "lg", "color": "text"},
                    {"tex": r"S_4 = 4 + 3 = 7,\quad S_5 = 7 + 4 = 11", "size": "md", "color": "gold", "cue": "empat"},
                ],
                "note": "Barisan S₁, S₂, S₃, S₄, S₅ → 1, 3, 4, 7, 11.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Tinggal jumlahin berantai aja! Es tiga sama dengan tiga tambah satu jadi empat. Es empat sama dengan empat tambah tiga jadi tujuh. Nah, es lima sama dengan tujuh tambah empat jadi sebelas.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Secepat itu ketemu!",
                "rows": [
                    {"tex": r"\alpha^5 + \beta^5 = 11", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"11",
                "trick": "Kalau x² = x + 1, langsung pakai pola Fibonacci Sₙ = Sₙ₋₁ + Sₙ₋₂!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jawabannya D, sebelas. Trik kilatnya, kalau ketemu persamaan eks kuadrat minus eks minus satu sama dengan nol, langsung jumlahin dua suku sebelumnya kayak Fibonacci!",
            },
        ],
        "seo_titles": [
            "Trik Cepat α⁵ + β⁵ Persamaan Kuadrat x²-x-1=0 | Latihan TKA Matematika SMA",
            "Menghitung Jumlah Pangkat Lima Akar ala Fibonacci | Latihan UTBK-SNBT",
            "Pengembangan Hubungan Akar Pangkat Lima | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Pembahasan ini menampilkan cara cepat menghitung α⁵ + β⁵ tanpa penjabaran panjang untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Mengenali pola rekurensi dari x² = x + 1 melatih fleksibilitas aljabar yang berguna di Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita mencari nilai awal S₁ dan S₂, lalu memakai hubungan rekurensi Sₙ = Sₙ₋₁ + Sₙ₋₂ untuk langsung menemukan S₅.",
        "seo_tags": "alfa pangkat 5 tambah beta pangkat 5, jumlah pangkat akar, fibonacci, persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Disuruh hitung α⁵ + β⁵ jangan langsung nangis! Pakai pola Fibonacci, 10 detik kelar!",
        "emphasis": r"^(keriting|hasilnya|tiga|gokilnya|fibonacci|berantai|sebelas|jawabannya|trik|kilatnya|d)[.,!?]?$",
    },
    {
        "num": 10,
        "theme": "sky",
        "title_lines": ["Solusi Smart", "Paket α² − α"],
        "short_topic": "Substitusi Langsung Paket Akar",
        "thumb_sub": "Jangan Bongkar Kurungnya!",
        "thumb_tex": r"(\alpha^2-\alpha-6)(\beta^2-\beta+6)",
        "page": 96,
        "problem_text": "Jika <strong>α, β</strong> akar <strong>x² − x − 3 = 0</strong>, hitung nilai bentuk ini:",
        "problem_tex": r"(\alpha^2 - \alpha - 6)(\beta^2 - \beta + 6)",
        "problem_chips": [r"x^2 - x - 3 = 0"],
        "options_layout": "grid",
        "options": [
            ("A", r"-9"),
            ("B", r"-18"),
            ("C", r"-27"),
            ("D", r"12"),
            ("E", r"15"),
        ],
        "hook_vo": "Tampangnya rame banget kayak grup chat kelas. Bisa hitung perkalian ini dalam dua belas detik tanpa bongkar kurung?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Ambil paket dari persamaan",
                "rows": [
                    {"tex": r"x^2 - x - 3 = 0 \;\Rightarrow\; x^2 - x = 3", "size": "md", "color": "text"},
                    {"tex": r"\alpha^2 - \alpha = 3,\quad \beta^2 - \beta = 3", "size": "lg", "color": "accent", "cue": "pasti"},
                ],
                "trap": "Jangan bongkar kurung atau pakai rumus abc! Itu jebakan waktu.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Stop, jangan bongkar kurungnya! Lihat persamaan awal, pindahin negatif tiga ke kanan. Jadi eks kuadrat minus eks sama dengan tiga. Karena alfa dan beta itu akar, berarti alfa kuadrat minus alfa pasti tiga, beta kuadrat minus beta juga tiga.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Substitusi langsung angkanya",
                "rows": [
                    {"tex": r"(\underbrace{\alpha^2 - \alpha}_{3} - 6)(\underbrace{\beta^2 - \beta}_{3} + 6)", "size": "md", "color": "text"},
                    {"tex": r"= (3 - 6)(3 + 6) = (-3)(9)", "size": "lg", "color": "gold", "cue": "ganti"},
                ],
                "note": "Langsung berubah jadi perkalian dua angka kecil!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Tinggal ganti dua paket tadi dengan angka tiga. Kurung depan jadi tiga dikurangi enam, kurung belakang jadi tiga ditambah enam. Simpel banget, negatif tiga dikali sembilan.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Langsung kelar!",
                "rows": [
                    {"tex": r"(-3)(9) = -27", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"-27",
                "trick": "Kalau bentuk di dalam kurung mirip persamaan awal, langsung substitusi sebagai satu paket!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Hasilnya negatif dua puluh tujuh. Jawabannya C. Trik kilatnya, kalau lihat suku kuadrat di dalam kurung mirip sama soal, ganti aja satu paket langsung biar hemat waktu.",
            },
        ],
        "seo_titles": [
            "Trik Substitusi Paket (α²-α-6)(β²-β+6) | Latihan TKA Matematika SMA",
            "Hitung Cepat Bentuk Aljabar Akar Tanpa Rumus abc | Latihan UTBK-SNBT",
            "Soal Smart Persamaan Kuadrat x² - x - 3 = 0 | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini mengajarkan trik substitusi langsung dari definisi akar persamaan kuadrat untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Kebiasaan mengenali pola paket aljabar tanpa menjabarkan kurung sangat menghemat waktu pada Pengetahuan Kuantitatif UTBK-SNBT."
        ),
        "seo_summary": "Kita memindahkan konstanta pada persamaan awal untuk mendapat x² − x = 3, lalu langsung mengganti paket α² − α dan β² − β dengan angka 3.",
        "seo_tags": "solusi smart, persamaan kuadrat, substitusi akar, trik cepat matematika, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan bongkar kurungnya! Ganti α² − α jadi 3, hitungan ribet langsung berubah jadi anak SD.",
        "emphasis": r"^(rame|stop|pasti|ganti|simpel|sembilan|jawabannya|trik|kilatnya|c)[.,!?]?$",
    },
    {
        "num": 11,
        "theme": "sky",
        "title_lines": ["Luas Jalan", "Keliling Kolam"],
        "short_topic": "Aplikasi Luas Persamaan Kuadrat",
        "thumb_sub": "Awas! Lebar Jalan +4, Bukan +2",
        "thumb_tex": r"xy = 180,\; x-y=3",
        "page": 96,
        "svg_extra": POOL_SVG,
        "problem_text": "Kolam luas <strong>180 m²</strong>, selisih panjang &amp; lebar <strong>3 m</strong>. Di sekelilingnya ada jalan lebar <strong>2 m</strong>. Luas jalan = ...",
        "problem_tex": "",
        "problem_chips": [],
        "options_layout": "grid",
        "options": [
            ("A", r"24\text{ m}^2"),
            ("B", r"54\text{ m}^2"),
            ("C", r"68\text{ m}^2"),
            ("D", r"108\text{ m}^2"),
            ("E", r"124\text{ m}^2"),
        ],
        "hook_vo": "Kolam renang seratus delapan puluh meter persegi dikelilingi jalan selebar dua meter. Bisa cari luas jalannya dalam dua belas detik?",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari ukuran kolam renang",
                "rows": [
                    {"tex": r"xy = 180,\quad x = y + 3", "size": "lg", "color": "text"},
                    {"tex": r"y^2 + 3y - 180 = 0 \;\Rightarrow\; (y+15)(y-12)=0", "size": "md", "color": "accent", "cue": "faktorkan"},
                ],
                "note": "Ambil ukuran positif: y = 12 m dan x = 15 m.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Misalin panjang kolam eks dan lebarnya ye. Karena selisih tiga dan luas seratus delapan puluh, kita dapat ye kuadrat ditambah tiga ye dikurangi seratus delapan puluh sama dengan nol. Kita faktorkan, ambil nilai positif ye dua belas, jadi eks lima belas.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Hitung ukuran luar total",
                "rows": [
                    {"tex": r"P = x + 2 + 2 = 19\text{ m}", "size": "lg", "color": "gold"},
                    {"tex": r"L = y + 2 + 2 = 16\text{ m}", "size": "lg", "color": "gold", "cue": "lebar"},
                ],
                "trap": "Jebakan klasik! Jalan di kiri & kanan menambah +4 m, bukan +2 m.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Nah ini jebakan klasiknya, jangan sampai ketipu! Jalan selebar dua meter itu ada di kiri dan kanan, jadi panjang luarnya ditambah empat menjadi sembilan belas meter. Lebar luarnya juga ditambah empat menjadi enam belas meter.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Luas luar dikurangi kolam",
                "rows": [
                    {"tex": r"L_{\text{jalan}} = (19)(16) - 180", "size": "lg", "color": "text"},
                    {"tex": r"= 304 - 180 = 124\text{ m}^2", "size": "xl", "color": "accent", "cue": "seratus"},
                ],
                "answer_letter": "E",
                "answer_text": r"124\text{ m}^2",
                "trick": "Jalan di sekeliling selalu menambah 2×lebar jalan di panjang maupun lebar!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Luas jalan tinggal luas total dikurangi luas kolam. Tiga ratus empat dikurangi seratus delapan puluh sama dengan seratus dua puluh empat meter persegi. Jawabannya E. Trik kilatnya, jalan sekeliling selalu tambah dua kali lebarnya di tiap sisi.",
            },
        ],
        "seo_titles": [
            "Soal Cerita Persamaan Kuadrat: Luas Jalan Kolam | Latihan TKA Matematika SMA",
            "Aplikasi Persamaan Kuadrat Luas Persegi Panjang | Latihan UTBK-SNBT",
            "Menghitung Luas Jalan di Sekeliling Kolam Renang | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": (
            "Video ini membedah soal cerita aplikasi persamaan kuadrat tentang luas jalan di sekeliling kolam renang untuk latihan TKA Matematika SMA dan ujian sekolah SMA. "
            "Kemampuan menerjemahkan deskripsi geometri ke persamaan dan membaca ukuran total juga relevan untuk Penalaran Matematika pada UTBK-SNBT."
        ),
        "seo_summary": "Kita mencari panjang dan lebar kolam lewat persamaan kuadrat, menambahkan dua kali lebar jalan untuk ukuran luar, lalu mengurangkan luas kolam dari luas total.",
        "seo_tags": "soal cerita persamaan kuadrat, aplikasi persamaan kuadrat, luas jalan keliling kolam, TKA Matematika SMA, UTBK SNBT, Penalaran Matematika, ujian sekolah SMA",
        "tiktok_cap": "Awas jebakan +2 vs +4! Karena jalan ada di kiri-kanan dan atas-bawah, tiap ukuran wajib ditambah 4 meter.",
        "emphasis": r"^(faktorkan|positif|jebakan|empat|sembilan|enam|seratus|jawabannya|trik|kilatnya|e)[.,!?]?$",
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
            if cur and (len(cur) >= 4 or next_chars > 25):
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
                if prev_len + 1 + len(cur[0]["word"]) <= 28:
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

    # Tall card layout specifically for nested continued fraction (Soal 03) or SVG diagram (Soal 11)
    is_tall_frac = q.get("problem_class") == "tall-frac"
    has_svg = bool(q.get("svg_extra"))
    visual_h = 468 if (is_tall_frac or has_svg) else 360
    answer_top = 290 + visual_h + 26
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
    radial-gradient(ellipse at 14% 8%, {t['glow1']} 0%, transparent 46%),
    radial-gradient(ellipse at 92% 78%, {t['glow2']} 0%, transparent 48%),
    {t['bg']};
}}
.bg-grid {{
  position: absolute; inset: 0; pointer-events: none;
  background-image:
    linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px);
  background-size: 64px 64px;
}}

/* Top Header (safe right margin >= 108px for Shorts UI) */
.top-bar {{
  position: absolute; z-index: 12; top: 68px; left: 52px; width: 920px; height: 198px;
  display: flex; align-items: center; justify-content: space-between; gap: 20px;
}}
.title-box {{ flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }}
.badge-pill {{
  margin: 0; padding: 8px 20px; border-radius: 99px;
  border: 2px solid {t['accent']}; background: {t['accent_soft']}; color: {t['gold']};
  font-size: 27px; font-weight: 800; letter-spacing: .05em; white-space: nowrap;
}}
h1 {{
  margin: 0; font-size: 64px; font-weight: 860; line-height: 1.02; letter-spacing: -2.2px;
  color: {t['text']};
}}
.presenter {{
  position: relative; flex: 0 0 184px; width: 184px; height: 184px;
  border-radius: 42px; border: 3px solid {t['accent']};
  background: radial-gradient(circle at 50% 78%, {t['glow1']}, {t['card_inner']} 76%);
  box-shadow: 0 10px 30px rgba(0,0,0,0.45);
  overflow: hidden;
}}
.presenter img {{ width: 100%; height: 100%; object-fit: cover; object-position: center top; display: block; }}
.voice {{
  position: absolute; right: 10px; bottom: 10px;
  display: flex; gap: 4px; align-items: center;
  padding: 5px 8px; border: 2px solid {t['accent']}; border-radius: 14px; background: {t['card_inner']};
}}
.voice i {{ width: 4px; height: 16px; border-radius: 3px; background: {t['gold']}; transform-origin: center bottom; }}

/* Problem Deck (Top Card - always visible) */
.problem-deck {{
  position: absolute; z-index: 10; top: 290px; left: 52px; width: 920px; height: {visual_h}px;
  border-radius: 28px; border: 2px solid {t['border']};
  background: {t['card']};
  box-shadow: 0 16px 40px rgba(0,0,0,0.38);
  padding: 24px 32px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px;
  overflow: hidden;
}}
.problem-deck.tall-frac {{ gap: 10px; padding: 18px 28px; }}
.problem-text {{
  margin: 0; font-size: 38px; font-weight: 640; line-height: 1.24; color: {t['text']};
  text-align: center;
}}
.problem-text strong {{ color: {t['gold']}; font-weight: 820; }}
.problem-math {{ font-size: 74px; color: {t['text']}; white-space: nowrap; text-align: center; }}
.problem-deck.tall-frac .problem-math {{ font-size: 52px; }}
.chip-row {{ display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }}
.chip {{
  padding: 10px 22px; border-radius: 99px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']}; color: {t['gold']};
  font-size: 32px; font-weight: 780;
}}
.pool-svg {{ width: 820px; height: 300px; display: block; }}

/* Active Answer/Step Deck */
.answer-deck {{
  position: absolute; z-index: 10; top: {answer_top}px; left: 52px; width: 920px; height: {answer_h}px;
  border-radius: 28px; border: 2px solid {t['border']}; border-bottom: 6px solid {t['accent']};
  background: {t['card']};
  box-shadow: 0 18px 44px rgba(0,0,0,0.42);
  overflow: hidden;
}}
.scene-clip {{ position: absolute; inset: 0; }}
.step-inner {{
  position: absolute; inset: 0; padding: 28px 34px 28px;
  display: flex; flex-direction: column;
}}
.step-head {{
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 18px;
}}
.step-badge {{
  padding: 8px 18px; border-radius: 12px;
  background: {t['accent_soft']}; border: 2px solid {t['accent']}; color: {t['accent']};
  font-size: 26px; font-weight: 850; letter-spacing: .05em; white-space: nowrap;
}}
.step-title {{
  flex: 1; margin: 0; font-size: 40px; font-weight: 820; letter-spacing: -1px;
  color: {t['text']}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.options-wrap {{ flex: 1; display: flex; flex-direction: column; justify-content: center; }}
.options {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 0; padding: 0; list-style: none;
}}
.options.stack {{ grid-template-columns: 1fr; gap: 14px; }}
.options li {{
  display: flex; align-items: center; gap: 22px; padding: 16px 24px;
  border: 2px solid {t['border']}; border-radius: 20px; background: {t['card_inner']};
  font-size: 50px; font-weight: 760; color: {t['text']};
}}
.options.stack li {{ padding: 12px 24px; font-size: 42px; }}
.options b {{
  display: grid; place-items: center; flex: 0 0 58px; height: 58px; border-radius: 14px;
  font-size: 38px; font-weight: 850;
  color: {t['gold']}; background: {t['gold_soft']}; border: 2px solid {t['gold']};
}}
.options .opt-tex {{ white-space: nowrap; }}

.rows-area {{
  position: relative; flex: 1;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 46px;
}}
.formula-row {{
  width: 100%; display: flex; align-items: center; justify-content: center; text-align: center;
  white-space: nowrap; color: {t['text']}; font-size: 68px;
}}
.formula-row.xl {{ font-size: 84px; }}
.formula-row.lg {{ font-size: 70px; }}
.formula-row.md {{ font-size: 56px; }}
.formula-row.c-accent {{ color: {t['accent']}; }}
.formula-row.c-gold {{ color: {t['gold']}; }}
.formula-row.c-text {{ color: {t['text']}; }}
.katex {{ font-size: 1em; }}

.note-box {{
  margin-top: 12px; padding: 16px 22px; border-radius: 16px;
  border-left: 6px solid {t['accent']}; background: {t['card_inner']};
  font-size: 34px; font-weight: 660; line-height: 1.28; color: {t['muted']}; text-align: center;
}}
.trap-box {{
  margin-top: 12px; padding: 16px 22px; border-radius: 16px;
  border: 2px solid {t['trap_border']}; background: {t['trap_bg']};
  font-size: 32px; font-weight: 740; line-height: 1.28; color: {t['trap']}; text-align: center;
}}
.answer-banner {{
  display: inline-flex; align-items: center; gap: 20px;
  padding: 16px 36px; border-radius: 22px;
  background: {t['accent_soft']}; border: 3px solid {t['accent']};
  font-size: 54px; font-weight: 840; color: {t['text']}; margin-top: 6px;
}}
.answer-banner b {{
  display: grid; place-items: center; width: 66px; height: 66px; border-radius: 16px;
  background: {t['gold']}; color: #0a0f14; font-size: 46px; font-weight: 900;
}}
.trick-box {{
  margin-top: 14px; padding: 18px 24px; border-radius: 18px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
  font-size: 33px; font-weight: 720; line-height: 1.3; color: {t['gold']}; text-align: center;
}}
.trick-box strong {{ color: {t['text']}; letter-spacing: .04em; margin-right: 6px; }}

/* Hand-drawn SVG annotation layer */
.scribble {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 6; }}
.scribble path {{
  fill: none; stroke: {t['ink_alt']}; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round;
  stroke-dasharray: 100 120; stroke-dashoffset: 110;
}}

/* Countdown timer (shown during thinking pause right after Beat 0 speech) */
#timer {{
  position: absolute; z-index: 20; top: 1546px; left: 52px; width: 920px;
  padding: 14px 24px 16px; border-radius: 20px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
}}
.timer-row {{ display: flex; align-items: center; justify-content: space-between; font-size: 28px; font-weight: 820; color: {t['gold']}; letter-spacing: .06em; }}
#seconds {{ font-size: 42px; font-variant-numeric: tabular-nums; color: {t['text']}; }}
.timer-track {{ margin-top: 10px; height: 12px; border-radius: 99px; background: rgba(255,255,255,0.14); overflow: hidden; }}
#timer-fill {{ width: 100%; height: 100%; background: {t['gold']}; transform-origin: left center; }}
#timer p {{ margin: 8px 0 0; font-size: 26px; font-weight: 660; color: {t['muted']}; text-align: center; }}

/* Caption bar (above bottom Shorts overlay) */
#captions {{
  position: absolute; z-index: 30; top: 1572px; left: 52px; width: 920px; height: 130px;
  display: flex; align-items: center; justify-content: center;
}}
.cap-clip {{
  position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
}}
.cap-clip > div {{
  padding: 14px 28px; border-radius: 20px;
  background: rgba(12, 16, 24, 0.94); border: 2px solid {t['border']};
  font-size: 46px; font-weight: 760; line-height: 1.22; color: {t['text']};
  text-align: center; box-shadow: 0 10px 26px rgba(0,0,0,0.45);
}}
.cap-clip span {{ display: inline-block; }}

/* Bottom progress bar */
.progress {{
  position: absolute; z-index: 35; top: 1732px; left: 52px; width: 920px; height: 8px;
  border-radius: 99px; background: rgba(255,255,255,0.14); overflow: hidden;
}}
#progress-fill {{ width: 100%; height: 100%; background: {t['accent']}; transform-origin: left center; }}
"""

    # Build problem deck HTML
    prob_chips_html = "".join(
        f'<span class="chip" data-tex="{escape_attr(c)}"></span>' for c in q.get("problem_chips", [])
    )
    prob_math_html = f'<div class="problem-math" data-tex="{escape_attr(q["problem_tex"])}"></div>' if q.get("problem_tex") else ""
    prob_svg_html = q.get("svg_extra", "")
    prob_cls = "problem-deck tall-frac" if is_tall_frac else "problem-deck"
    problem_html = f"""<section class="{prob_cls}">
  <p class="problem-text">{q['problem_text']}</p>
  {prob_svg_html}
  {prob_math_html}
  {f'<div class="chip-row">{prob_chips_html}</div>' if prob_chips_html else ''}
</section>"""

    # Build Beat 0 (options) + Steps 1..N HTML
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
    <div class="rows-area">
      {''.join(rows_markup)}
      <svg class="scribble" id="scrib-{s_idx}" viewBox="0 0 852 600" aria-hidden="true"><path id="ink-{s_idx}" pathLength="100" d="M 100 100 L 200 100"/></svg>
    </div>
    {extra}
  </div>
</section>"""
        )

    # Captions HTML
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
  <title>Bab 5 Contoh Soal {num_s} · {html_lib.escape(q['short_topic'])}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>{css}</style>
</head>
<body>
  <main id="main" data-composition-id="main" data-width="1080" data-height="1920" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-grid" data-layout-ignore></div>

    <header class="top-bar">
      <div class="title-box">
        <p class="badge-pill">BAB 5 · CONTOH SOAL {num_s} / 11</p>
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

    # Data payload for lesson.js
    lesson_data = {
        "fps": FPS,
        "duration": duration,
        "timerStart": timer_start,
        "thinkSec": THINK_SEC,
        "beatStarts": beat_starts,
        "beatEnds": beat_ends,
        "emphasis": q["emphasis"],
        "textColor": t["text"],
        "steps": [
            {
                "index": i,
                "rows": [
                    {"id": f"s{i}-r{j}", "cue": r.get("cue")}
                    for j, r in enumerate(s["rows"])
                ],
                "scribble": s.get("scribble"),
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
    const avail = el.clientWidth - 20;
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
    const avail = li.clientWidth - 115;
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
      pathEl.setAttribute('d', 'M ' + lx + ' ' + yy + ' Q ' + ((lx+rx)/2) + ' ' + (yy+7) + ' ' + rx + ' ' + (yy-2));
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

  function enter(el, f, dy = 16) {
    M.show(el, f);
    M.kf(el, 'opacity', [[f, 0], [f + 10, 1, 'softLand']]);
    M.kf(el, 'y', [[f, dy], [f + 12, 0, 'softLand']]);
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
    let lastReveal = a + 8;
    st.rows.forEach((r, idx) => {
      const f = idx === 0 ? a + 4 : cueFrame(i, r.cue, a + Math.round((b - a) * 0.35));
      enter(`#${r.id}`, f, 14);
      lastReveal = Math.max(lastReveal, f);
    });
    if (st.hasAns) {
      const af = cueFrame(i, 'jawabannya', lastReveal + 12);
      enter(`#s${i}-ans`, af, 16);
      lastReveal = Math.max(lastReveal, af);
    }
    if (st.hasNote) {
      enter(`#s${i}-note`, Math.min(b - 15, lastReveal + 10), 10);
    }
    if (st.hasTrick) {
      const tf = cueFrame(i, 'trik', Math.min(b - 20, lastReveal + 18));
      enter(`#s${i}-trick`, tf, 12);
    }
    if (measuredPaths[i]) {
      const drawAt = Math.min(b - 22, lastReveal + 6);
      M.kf('#ink-' + i, 'strokeDashoffset', [[a, 110], [drawAt - 1, 110], [drawAt + 14, 0, 'glide']]);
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
      const hi = emphRe.test(w.word) ? '#facc15' : '#fde047';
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
  <title>Thumbnail Soal {num_s}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>
    @font-face {{ font-family: Inter; src: url('assets/fonts/InterVariable.woff2'); font-weight: 100 900; font-display: block; }}
    * {{ box-sizing: border-box; }}
    html, body {{ margin: 0; width: {w}px; height: {hh}px; overflow: hidden; background: {t['bg']}; color: {t['text']}; font-family: Inter, system-ui, sans-serif; }}
    #stage {{
      position: relative; width: {w}px; height: {hh}px; overflow: hidden;
      background:
        radial-gradient(ellipse at 85% 20%, {t['glow1']} 0%, transparent 56%),
        radial-gradient(ellipse at 10% 85%, {t['glow2']} 0%, transparent 56%),
        {t['bg']};
      padding: {'84px 60px' if vertical else '48px 56px'};
      display: flex; flex-direction: column;
    }}
    .pill {{
      display: inline-block; align-self: flex-start; margin: 0;
      padding: {'12px 28px' if vertical else '9px 22px'}; border-radius: 99px;
      background: {t['accent_soft']}; border: 3px solid {t['accent']}; color: {t['gold']};
      font-size: {'32px' if vertical else '24px'}; font-weight: 850; letter-spacing: .06em;
    }}
    h1 {{
      margin: {'26px 0 12px' if vertical else '20px 0 10px'};
      font-size: {'104px' if vertical else '74px'}; font-weight: 900; line-height: 1.02; letter-spacing: -3px;
      max-width: {'960px' if vertical else '700px'}; z-index: 10;
    }}
    .sub {{
      margin: 0; font-size: {'44px' if vertical else '34px'}; font-weight: 760; color: {t['accent']};
      max-width: {'960px' if vertical else '680px'}; z-index: 10;
    }}
    .person {{
      position: absolute; z-index: 5; object-fit: contain; object-position: center bottom;
      {'left: 50%; transform: translateX(-50%); top: 625px; width: 840px; height: 960px;' if vertical else 'right: 18px; top: 44px; width: 520px; height: 676px;'}
    }}
    .card-wrap {{
      {'position: absolute; left: 60px; right: 60px; bottom: 132px; z-index: 10;' if vertical else 'position: relative; z-index: 10; margin-top: auto; max-width: 720px;'}
    }}
    .card {{
      background: {t['card']}; border: 3px solid {t['accent']}; border-radius: 28px;
      padding: {'44px 36px' if vertical else '28px 34px'};
      box-shadow: 0 22px 54px rgba(0,0,0,0.5); text-align: center;
    }}
    .math {{ font-size: {'74px' if vertical else '54px'}; color: {t['gold']}; white-space: nowrap; }}
    .katex {{ font-size: 1em; }}
    .cta {{
      margin: {'26px 0 0' if vertical else '16px 0 0'};
      font-size: {'38px' if vertical else '28px'}; font-weight: 780; color: {t['text']};
    }}
    .foot {{
      position: absolute; left: {'60px' if vertical else '56px'}; bottom: {'48px' if vertical else '24px'};
      font-size: {'28px' if vertical else '20px'}; font-weight: 700; color: {t['muted']}; z-index: 12;
    }}
  </style>
</head>
<body>
  <main id="stage">
    <p class="pill">BAB 5 · SOAL {num_s} / 11</p>
    <h1>{title_html}</h1>
    <p class="sub">{html_lib.escape(q['thumb_sub'])}</p>
    <img class="person" src="assets/{PRESENTER}" alt="">
    <div class="card-wrap">
      <div class="card">
        <div class="math" id="f"></div>
        <p class="cta">Bisa jawab dalam 12 detik?</p>
      </div>
    </div>
    <div class="foot">Persamaan Kuadrat · Matematika SMA</div>
  </main>
  <script src="assets/katex/katex.min.js"></script>
  <script>
    const el = document.getElementById('f');
    katex.render({json.dumps(q['thumb_tex'])}, el, {{ throwOnError: true }});
    const k = el.querySelector('.katex');
    if (k) {{
      const avail = el.clientWidth - 20;
      const kw = k.getBoundingClientRect().width;
      if (avail > 0 && kw > avail) el.style.fontSize = Math.max(36, parseFloat(getComputedStyle(el).fontSize) * avail / kw) + 'px';
    }}
    window.__ready = document.fonts.ready;
  </script>
</body>
</html>
"""
        (lesson_dir / fname).write_text(t_html, encoding="utf-8")

    # Ensure OUT_DIR and write SEO metadata .txt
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

Sumber: Big Book Matematika SMA (bab-05-persamaan-kuadrat.pdf), CONTOH SOAL & PEMBAHASAN - 1, Nomor {q['num']}, halaman cetak {q['page']}. Ini adalah materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

TAG
{q['seo_tags']}

HASHTAG
#PersamaanKuadrat #MatematikaSMA #BelajarMatematika #Shorts

CAPTION REELS/TIKTOK
{q['tiktok_cap']}

ASET
contoh-soal-{num_s}.mp4
thumbnail-contoh-soal-{num_s}-youtube.png
thumbnail-contoh-soal-{num_s}-vertical.png

TEKNIS
HyperFrames 0.10.85 · 1080×1920 · 30 fps
Narasi: {VOICE}, rate +4%, pitch +0Hz
Durasi: {duration:.3f} detik ({round(duration * FPS)} frame)
"""
    (OUT_DIR / f"contoh-soal-{num_s}.txt").write_text(meta, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--soal", type=int, nargs="*", help="Specific question numbers (1..11)")
    ap.add_argument("--all", action="store_true", help="Build all 11 questions")
    ap.add_argument("--skip-audio", action="store_true", help="Reuse existing vo.mp3/vo.words.json/vo_norm.wav")
    args = ap.parse_args()

    selected = list(range(1, 12)) if args.all else (args.soal or [])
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
