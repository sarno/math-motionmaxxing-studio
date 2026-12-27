#!/usr/bin/env python3
"""build_merasionalkan.py
Tema baru: "Emerald Chalk Lab" (Deep-Teal / Amber Slate)
Untuk Bab 2 Bentuk Akar — Subbab B. Merasionalkan Bentuk Akar (Contoh Soal #8–#15).

Tahap:
  1. --stage prepare : buat folder, tulis audio/vo.txt & out/*.txt metadata
  2. --stage build   : baca vo.lines.json + vo.words.json, tulis index.html,
                       thumb-vertical.html, thumb-youtube.html
"""
from __future__ import annotations

import argparse
import html
import json
import math
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_DIR = ROOT / "chapters" / "bab-02-bentuk-akar"
OUT_DIR = ROOT / "out" / "bab-02-bentuk-akar"

# --- Konfigurasi 8 soal (No. 8 s.d. 15) ---
LESSONS: list[dict[str, Any]] = [
    {
        "num": 8,
        "slug": "contoh-soal-08",
        "out_name": "contoh-soal-08-merasionalkan",
        "kicker": "JANGAN KALI 4√6!",
        "kicker_sub": "Rasionalkan Cukup Pakai",
        "thumb_hook": "JANGAN KALI 4√6!",
        "thumb_sub": "Hemat Hitung, Anti Ribet",
        "prompt": "Bentuk sederhana dari:",
        "soal_tex": r"\dfrac{3}{4\sqrt{6}}",
        "opts": [
            ("A", r"\dfrac{1}{4}\sqrt{6}"),
            ("B", r"\dfrac{1}{5}\sqrt{6}"),
            ("C", r"\dfrac{1}{6}\sqrt{6}"),
            ("D", r"\dfrac{1}{8}\sqrt{6}"),
            ("E", r"\dfrac{1}{12}\sqrt{6}"),
        ],
        "opt_full_last": True,
        "answer_letter": "D",
        "answer_tex": r"\dfrac{1}{8}\sqrt{6}",
        "formula_label": "TRIK SEKAWAN TUNGGAL",
        "formula_tex": r"\dfrac{a}{k\sqrt{b}} = \dfrac{a}{k\sqrt{b}} \cdot \dfrac{\sqrt{b}}{\sqrt{b}}",
        "legend": [
            ("Penyebut punya", r"\sqrt{6}", "teal", "Cukup kali √6"),
            ("Angka bulat", r"4", "amber", "Nggak usah ikut dikali"),
        ],
        "steps": [
            (r"\dfrac{3}{4\sqrt{6}} \cdot \dfrac{\sqrt{6}}{\sqrt{6}}", "teal"),
            (r"= \dfrac{3\sqrt{6}}{4 \cdot 6} = \dfrac{3\sqrt{6}}{24}", "amber"),
            (r"= \dfrac{1}{8}\sqrt{6}", "lime"),
        ],
        "trap_tip": "Awas! Mengali dengan 4√6 bikin angka jadi gendut (96). Cukup kali √6 aja biar cepet!",
        "final_calc_tex": r"\dfrac{3\sqrt{6}}{24} = \dfrac{1}{8}\sqrt{6}",
        "quick_tip": "TRIK KILAT: Ada angka di depan akar penyebut? Cukup kalikan akarnya aja, angkanya biarin santai!",
        "hl_words": ["rasionalkan", "akar", "enam", "sekawan", "tiga", "empat", "delapan", "seperdelapan", "coret", "hemat", "pilihan", "de", "d", "kilat"],
        "vo_lines": [
            "Lihat pecahan ini guys, ada akar enam nongkrong di bawah! Kita disuruh nyederhanain tiga per empat akar enam.",
            "Triknya simpel banget: penyebut nggak boleh pakai akar, jadi kita kali sekawan. Nah, cukup kali akar enam per akar enam aja, nggak usah bawa empatnya biar angkanya nggak gendut.",
            "Atas dikali atas jadi tiga akar enam. Bawahnya, akar enam kali akar enam jadi enam, terus dikali empat sama dengan dua puluh empat.",
            "Jangan sampai ketipu ya, jangan langsung berhenti di sini! Tiga dan dua puluh empat sama sama dibagi tiga, jadi tinggal satu per delapan akar enam.",
            "Nah langsung beres! Jawabannya pilihan de, seperdelapan akar enam. Trik kilatnya: ada angka di depan akar penyebut, cukup kali akarnya aja!",
        ],
        "word_map": {"de": "D", "de,": "D,", "aa": "a", "be": "b", "eks": "x"},
        "yt_titles": [
            "Merasionalkan Bentuk Akar #8: Jangan Kali 4√6! Pakai Cara Simpel Ini",
            "Trik Cepat Rasionalkan Penyebut 3/(4√6) | Matematika SMA Bab 2",
            "Anti Salah Hitung! Pembahasan Bentuk Akar Soal #8 (1 Menit Paham)",
        ],
        "yt_desc_intro": "Pecahan dengan akar di penyebut kayak 3/(4√6) itu aslinya gampang banget kalau kamu nggak ikut mengali angka depannya.",
        "tags": "merasionalkan bentuk akar, contoh soal bentuk akar, matematika sma kelas 10, trik cepat akar, rasionalkan penyebut",
    },
    {
        "num": 9,
        "slug": "contoh-soal-09",
        "out_name": "contoh-soal-09-merasionalkan",
        "kicker": "BALIK TANDANYA!",
        "kicker_sub": "Jurus Sekawan Beda Tanda",
        "thumb_hook": "BALIK TANDANYA!",
        "thumb_sub": "Rasionalkan Kurang Jadi Tambah",
        "prompt": "Bentuk sederhana dari:",
        "soal_tex": r"\dfrac{8}{\sqrt{6} - \sqrt{2}}",
        "opts": [
            ("A", r"4(\sqrt{6} + \sqrt{2})"),
            ("B", r"4(\sqrt{6} - \sqrt{2})"),
            ("C", r"2(\sqrt{6} + \sqrt{2})"),
            ("D", r"2(\sqrt{6} - \sqrt{2})"),
            ("E", r"\sqrt{6} - \sqrt{2}"),
        ],
        "opt_full_last": True,
        "answer_letter": "C",
        "answer_tex": r"2(\sqrt{6} + \sqrt{2})",
        "formula_label": "RUMUS SEKAWAN SELISIH",
        "formula_tex": r"(\sqrt{a} - \sqrt{b})(\sqrt{a} + \sqrt{b}) = a - b",
        "legend": [
            ("Penyebut minus", r"\sqrt{6} - \sqrt{2}", "rose", "Tanda kurang"),
            ("Kalikan sekawan", r"\sqrt{6} + \sqrt{2}", "teal", "Balik jadi tambah"),
        ],
        "steps": [
            (r"\dfrac{8}{\sqrt{6} - \sqrt{2}} \cdot \dfrac{\sqrt{6} + \sqrt{2}}{\sqrt{6} + \sqrt{2}}", "teal"),
            (r"= \dfrac{8(\sqrt{6} + \sqrt{2})}{6 - 2} = \dfrac{8(\sqrt{6} + \sqrt{2})}{4}", "amber"),
            (r"= 2(\sqrt{6} + \sqrt{2})", "lime"),
        ],
        "trap_tip": "Awas ketuker tanda! Kalau bawahnya minus, sekawannya wajib PLUS, jangan minus lagi.",
        "final_calc_tex": r"\dfrac{8}{4}(\sqrt{6} + \sqrt{2}) = 2(\sqrt{6} + \sqrt{2})",
        "quick_tip": "TRIK KILAT: Lihat tanda penyebut, langsung balik buat sekawan, bawahnya tinggal a kurang b!",
        "hl_words": ["sekawan", "kurang", "tambah", "plus", "minus", "akar", "enam", "dua", "delapan", "empat", "ce", "c", "balik", "kilat"],
        "vo_lines": [
            "Penyebutnya ada dua akar yang musuhan pakai tanda kurang nih! Kita cari bentuk sederhana dari delapan per akar enam kurang akar dua.",
            "Tenang, kuncinya tinggal balik tandanya buat cari sekawan. Karena bawahnya kurang, kita kali akar enam tambah akar dua di atas dan bawah.",
            "Nah bagian bawah langsung cakep nih! Pakai rumus selisih kuadrat, akarnya langsung hilang jadi enam kurang dua, sama dengan empat.",
            "Atasnya jangan buru buru dikali masuk ya, biarin aja delapan dalam kurung. Soalnya delapan dibagi empat langsung pas jadi dua!",
            "Hasil akhirnya dua dikali akar enam tambah akar dua, pilihan ce! Trik kilatnya: balik tanda penyebut, bawahnya tinggal selisih angkanya aja!",
        ],
        "word_map": {"ce": "C", "ce!": "C!"},
        "yt_titles": [
            "Rasionalkan 8/(√6 − √2) dalam 1 Menit | Trik Sekawan Matematika SMA",
            "Cara Cepat Merasionalkan Bentuk Akar #9 (Tinggal Balik Tandanya!)",
            "Jangan Buru-Buru Dikali Masuk! Pembahasan Bentuk Akar Soal #9",
        ],
        "yt_desc_intro": "Ketemu penyebut dua akar dengan tanda kurang? Nggak usah panik, tinggal balik tandanya jadi tambah dan pakai selisih kuadrat.",
        "tags": "merasionalkan penyebut, sekawan bentuk akar, contoh soal bentuk akar 9, matematika sma, bab 2 bentuk akar",
    },
    {
        "num": 10,
        "slug": "contoh-soal-10",
        "out_name": "contoh-soal-10-merasionalkan",
        "kicker": "SOAL CERITA AKAR",
        "kicker_sub": "Keliling Segitiga Siku Sama Kaki",
        "thumb_hook": "KELILING = 8 CM",
        "thumb_sub": "Cari Sisi Segitiga Sama Kaki!",
        "prompt": "Keliling ΔABC = 8 cm (siku di A, AB = AC). Panjang AB:",
        "soal_tex": r"AB = AC = a, \quad BC = a\sqrt{2}",
        "extra_svg": "triangle",
        "opts": [
            ("A", r"4\sqrt{2}\text{ cm}"),
            ("B", r"(4 - \sqrt{2})\text{ cm}"),
            ("C", r"(4 - 2\sqrt{2})\text{ cm}"),
            ("D", r"(8 - 2\sqrt{2})\text{ cm}"),
            ("E", r"(8 - 4\sqrt{2})\text{ cm}"),
        ],
        "opt_full_last": True,
        "answer_letter": "E",
        "answer_tex": r"(8 - 4\sqrt{2})\text{ cm}",
        "formula_label": "MODEL KELILING SEGITIGA",
        "formula_tex": r"a + a + a\sqrt{2} = 8 \implies a(2 + \sqrt{2}) = 8",
        "legend": [
            ("Sisi miring", r"BC = \sqrt{a^2 + a^2} = a\sqrt{2}", "teal", "Pythagoras"),
            ("Catatan buku", r"\text{Keliling } = 8\text{ cm}", "amber", "Pembahasan buku typo 18"),
        ],
        "steps": [
            (r"a = \dfrac{8}{2 + \sqrt{2}} \cdot \dfrac{2 - \sqrt{2}}{2 - \sqrt{2}}", "teal"),
            (r"= \dfrac{8(2 - \sqrt{2})}{4 - 2} = \dfrac{8(2 - \sqrt{2})}{2}", "amber"),
            (r"= 4(2 - \sqrt{2}) = (8 - 4\sqrt{2})\text{ cm}", "lime"),
        ],
        "trap_tip": "Awas typo pembahasan buku yang tulis 18! Yang benar sesuai soal adalah 8 cm → jawabannya tetap E.",
        "final_calc_tex": r"4(2 - \sqrt{2}) = 8 - 4\sqrt{2}",
        "quick_tip": "TRIK KILAT: Siku sama kaki? Sisi miring selalu a√2, keliling langsung a(2 + √2), baru rasionalkan!",
        "hl_words": ["segitiga", "keliling", "delapan", "sisi", "miring", "pythagoras", "sekawan", "kurang", "akar", "dua", "empat", "e", "typo", "kilat"],
        "vo_lines": [
            "Sekarang naik level ke soal cerita nih guys! Keliling segitiga siku sama kaki aa be ce itu delapan senti meter. Kita disuruh cari panjang sisi aa be.",
            "Misalin aa be dan aa ce sama dengan aa. Pakai Pythagoras, sisi miring be ce langsung jadi aa akar dua. Jadi kelilingnya dua aa tambah aa akar dua sama dengan delapan.",
            "Kumpulin aa nya jadi aa dikali dua tambah akar dua sama dengan delapan. Maka aa itu delapan per dua tambah akar dua, lalu kita kali sekawannya dua kurang akar dua.",
            "Hati hati ya guys, di pembahasan buku sempat ada salah ketik angka delapan belas, padahal soal aslinya tetap delapan! Bawahnya empat kurang dua sama dengan dua.",
            "Delapan dibagi dua jadi empat, kita kali masuk jadi delapan kurang empat akar dua senti meter, pilihan e! Trik kilatnya: siku sama kaki itu miringnya pasti aa akar dua!",
        ],
        "word_map": {"aa": "A", "be": "B", "ce": "C", "e!": "E!"},
        "yt_titles": [
            "Keliling Segitiga Siku Sama Kaki 8 cm, Cari Sisi AB! (Bentuk Akar #10)",
            "Cara Cepat Soal Cerita Merasionalkan Bentuk Akar + Koreksi Typo Buku",
            "Trik Pythagoras & Sekawan Akar Soal #10 | Matematika SMA Bab 2",
        ],
        "yt_desc_intro": "Soal cerita geometri dicampur merasionalkan bentuk akar? Gampang! Plus kita bongkar salah ketik kecil di pembahasan buku biar kamu nggak bingung.",
        "tags": "soal cerita bentuk akar, keliling segitiga siku sama kaki, merasionalkan bentuk akar, contoh soal 10, matematika sma",
    },
    {
        "num": 11,
        "slug": "contoh-soal-11",
        "out_name": "contoh-soal-11-merasionalkan",
        "kicker": "JANGAN DISAMAIN PENYEBUT!",
        "kicker_sub": "Rasionalkan Satu per Satu",
        "thumb_hook": "SATU PER SATU!",
        "thumb_sub": "Malah Auto Saling Coret!",
        "prompt": "Jika dirasionalkan, maka:",
        "soal_tex": r"1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{1 - \sqrt{2}}",
        "opts": [
            ("A", r"-1 - \dfrac{1}{2}\sqrt{2}"),
            ("B", r"-1 - \sqrt{2}"),
            ("C", r"-\dfrac{1}{2}\sqrt{2}"),
            ("D", r"\dfrac{1}{2}\sqrt{2}"),
            ("E", r"2 + \dfrac{1}{2}\sqrt{2}"),
        ],
        "opt_full_last": True,
        "answer_letter": "C",
        "answer_tex": r"-\dfrac{1}{2}\sqrt{2}",
        "formula_label": "STRATEGI ANTI-RIBET",
        "formula_tex": r"\text{Rasionalkan tiap pecahan} \;\longrightarrow\; \text{baru jumlahkan!}",
        "legend": [
            ("Suku ke-2", r"\dfrac{1}{\sqrt{2}} = \dfrac{1}{2}\sqrt{2}", "teal", "Kali √2 / √2"),
            ("Suku ke-3", r"\dfrac{1}{1 - \sqrt{2}} = -1 - \sqrt{2}", "amber", "Bawahnya 1 − 2 = −1"),
        ],
        "steps": [
            (r"\dfrac{1}{\sqrt{2}} \cdot \dfrac{\sqrt{2}}{\sqrt{2}} = \dfrac{1}{2}\sqrt{2}", "teal"),
            (r"\dfrac{1}{1 - \sqrt{2}} \cdot \dfrac{1 + \sqrt{2}}{1 + \sqrt{2}} = \dfrac{1 + \sqrt{2}}{-1} = -1 - \sqrt{2}", "amber"),
            (r"1 + \dfrac{1}{2}\sqrt{2} - 1 - \sqrt{2} = -\dfrac{1}{2}\sqrt{2}", "lime"),
        ],
        "trap_tip": "Awas minus satu di penyebut! 1 − 2 = −1 mengubah +(1 + √2) menjadi −1 − √2.",
        "final_calc_tex": r"(1 - 1) + \left(\dfrac{1}{2} - 1\right)\sqrt{2} = -\dfrac{1}{2}\sqrt{2}",
        "quick_tip": "TRIK KILAT: Ketemu deret pecahan akar? Jangan samain penyebut dulu — rasionalkan satu per satu!",
        "hl_words": ["pecahan", "rasionalkan", "satu", "akar", "dua", "minus", "negatif", "setengah", "coret", "hilang", "ce", "c", "kilat"],
        "vo_lines": [
            "Ketemu penjumlahan pecahan akar kayak gini? Jangan disamain penyebutnya ya, itu malah bikin pusing! Kita hitung satu tambah seper akar dua tambah seper satu kurang akar dua.",
            "Jurusnya kita rasionalkan satu per satu aja. Suku kedua, seper akar dua kita kali akar dua per akar dua, langsung jadi setengah akar dua.",
            "Suku ketiga, seper satu kurang akar dua kita kali satu tambah akar dua. Nah bagian bawahnya satu kurang dua sama dengan negatif satu!",
            "Hati hati jebakan tanda minus di sini guys! Dibagi negatif satu bikin tandanya berubah semua jadi minus satu kurang akar dua.",
            "Sekarang kita gabungin: satu dikurang satu langsung lenyap! Setengah akar dua kurang satu akar dua jadi minus setengah akar dua, pilihan ce!",
        ],
        "word_map": {"ce!": "C!"},
        "yt_titles": [
            "Jangan Samain Penyebut! Trik Cepat Soal 1 + 1/√2 + 1/(1−√2)",
            "Merasionalkan Bentuk Akar #11: Awas Jebakan Tanda Minus Satu!",
            "Rasionalkan Satu per Satu Jadi Auto Coret! | Matematika SMA Bab 2",
        ],
        "yt_desc_intro": "Kalau ketemu penjumlahan pecahan akar, jangan buru-buru disamain penyebutnya. Rasionalkan satu per satu justru bikin angkanya langsung saling coret!",
        "tags": "merasionalkan bentuk akar, pecahan bentuk akar, contoh soal 11, trik matematika sma, bab 2 bentuk akar",
    },
    {
        "num": 12,
        "slug": "contoh-soal-12",
        "out_name": "contoh-soal-12-merasionalkan",
        "kicker": "JANGAN DIBONGKAR PANGKAT 3!",
        "kicker_sub": "Pasangin Sekawan Biar Jadi 1",
        "thumb_hook": "JANGAN DIBONGKAR!",
        "thumb_sub": "Pasangan Sekawan Langsung = 1",
        "prompt": "Hasil dari:",
        "soal_tex": r"\dfrac{5(\sqrt{3} + \sqrt{2})(\sqrt{3} - \sqrt{2})^3}{2\sqrt{2} - \sqrt{3}}",
        "opts": [
            ("A", r"\sqrt{3} - \sqrt{2}"),
            ("B", r"3\sqrt{3} - 2\sqrt{2}"),
            ("C", r"2\sqrt{2} - 3\sqrt{3}"),
            ("D", r"3\sqrt{2} - 2\sqrt{3}"),
            ("E", r"4\sqrt{2} - 3\sqrt{3}"),
        ],
        "opt_full_last": True,
        "answer_letter": "E",
        "answer_tex": r"4\sqrt{2} - 3\sqrt{3}",
        "formula_label": "PECAH PANGKAT 3 JADI SEKAWAN",
        "formula_tex": r"(\sqrt{3}+\sqrt{2})(\sqrt{3}-\sqrt{2}) = 3 - 2 = 1",
        "legend": [
            ("Pasangan emas", r"(\sqrt{3}+\sqrt{2})(\sqrt{3}-\sqrt{2})", "teal", "Langsung = 1"),
            ("Sisa kuadrat", r"(\sqrt{3}-\sqrt{2})^2 = 5 - 2\sqrt{6}", "amber", "Jauh lebih ringan"),
        ],
        "steps": [
            (r"\dfrac{5 \cdot 1 \cdot (5 - 2\sqrt{6})}{2\sqrt{2} - \sqrt{3}} \cdot \dfrac{2\sqrt{2} + \sqrt{3}}{2\sqrt{2} + \sqrt{3}}", "teal"),
            (r"= \dfrac{5(10\sqrt{2} + 5\sqrt{3} - 4\sqrt{12} - 2\sqrt{18})}{8 - 3}", "amber"),
            (r"= 10\sqrt{2} + 5\sqrt{3} - 8\sqrt{3} - 6\sqrt{2} = 4\sqrt{2} - 3\sqrt{3}", "lime"),
        ],
        "trap_tip": "Awas (2√2)² = 4×2 = 8, bukan 4! Jadi 8 − 3 = 5 langsung mencoret angka 5 di atas.",
        "final_calc_tex": r"(10 - 6)\sqrt{2} + (5 - 8)\sqrt{3} = 4\sqrt{2} - 3\sqrt{3}",
        "quick_tip": "TRIK KILAT: Ada pangkat tiga bareng sekawannya? Pisahin satu buat sekawan biar langsung jadi satu!",
        "hl_words": ["pangkat", "tiga", "sekawan", "satu", "lima", "coret", "akar", "dua", "delapan", "empat", "minus", "e", "kilat"],
        "vo_lines": [
            "Tampangnya memang serem kayak soal bos terakhir guys, tapi jangan dibongkar pangkat tiganya ya! Kita sederhanakan pecahan bentuk akar ini.",
            "Pinjem satu buah akar tiga kurang akar dua untuk dipasangin sama akar tiga tambah akar dua. Hasilnya tiga kurang dua sama dengan satu, langsung hilang!",
            "Sisanya tinggal kuadrat, yaitu lima kurang dua akar enam. Nah sekarang kita rasionalkan penyebutnya dengan mengali dua akar dua tambah akar tiga.",
            "Awas jangan salah hitung penyebut ya: dua akar dua kuadrat itu delapan, dikurang tiga sama dengan lima. Angka limanya langsung coret sama yang di atas!",
            "Rapihin akar dua belas jadi dua akar tiga, dan akar delapan belas jadi tiga akar dua. Hasil akhirnya empat akar dua kurang tiga akar tiga, pilihan e!",
        ],
        "word_map": {"e!": "E!"},
        "yt_titles": [
            "Soal Bos Terakhir? Trik Pangkat 3 Bentuk Akar #12 (Langsung Jadi 1!)",
            "Jangan Bongkar Pangkat 3! Rasionalkan Bentuk Akar Soal #12",
            "Pembahasan Cepat 5(√3+√2)(√3−√2)³ / (2√2−√3) | Matematika SMA",
        ],
        "yt_desc_intro": "Kelihatannya panjang banget karena ada pangkat tiga, padahal kalau dipasangkan dengan sekawannya langsung berubah jadi 1!",
        "tags": "bentuk akar pangkat 3, merasionalkan bentuk akar sulit, contoh soal 12, matematika sma, utbk bentuk akar",
    },
    {
        "num": 13,
        "slug": "contoh-soal-13",
        "out_name": "contoh-soal-13-merasionalkan",
        "kicker": "JANGAN LUPA KALI a·b!",
        "kicker_sub": "Rasionalkan Lalu Cocokkan",
        "thumb_hook": "CARI NILAI a·b!",
        "thumb_sub": "Awas Jebakan Penyebut −1",
        "prompt": "Jika bilangan bulat a dan b memenuhi persamaan berikut, nilai ab:",
        "soal_tex": r"\dfrac{\sqrt{5} - \sqrt{6}}{\sqrt{5} + \sqrt{6}} = a + b\sqrt{30}",
        "opts": [
            ("A", r"-22"),
            ("B", r"-11"),
            ("C", r"-9"),
            ("D", r"2"),
            ("E", r"13"),
        ],
        "opt_full_last": True,
        "answer_letter": "A",
        "answer_tex": r"-22",
        "formula_label": "POLA RATA-RATA & COCOKKAN",
        "formula_tex": r"\dfrac{\sqrt{5}-\sqrt{6}}{\sqrt{5}+\sqrt{6}} \cdot \dfrac{\sqrt{5}-\sqrt{6}}{\sqrt{5}-\sqrt{6}} = \dfrac{(\sqrt{5}-\sqrt{6})^2}{5 - 6}",
        "legend": [
            ("Pembilang kuadrat", r"5 - 2\sqrt{30} + 6 = 11 - 2\sqrt{30}", "teal", "Pola (a−b)²"),
            ("Penyebut minus", r"5 - 6 = -1", "rose", "Balik semua tanda!"),
        ],
        "steps": [
            (r"= \dfrac{11 - 2\sqrt{30}}{-1} = -11 + 2\sqrt{30}", "teal"),
            (r"a = -11, \quad b = 2", "amber"),
            (r"a \cdot b = (-11)(2) = -22", "lime"),
        ],
        "trap_tip": "Awas! Banyak yang berhenti di a = −11 (opsi B), padahal yang ditanya a × b = −22!",
        "final_calc_tex": r"(-11) \times 2 = -22",
        "quick_tip": "TRIK KILAT: Pembilang & penyebut sekawan? Atas tinggal dikuadratin, bawah selisih, jangan lupa cek yang ditanya!",
        "hl_words": ["akar", "lima", "enam", "sekawan", "kuadrat", "tiga", "puluh", "minus", "sebelas", "dua", "kali", "aa", "be", "a", "kilat"],
        "vo_lines": [
            "Kita disuruh cari nilai aa kali be, dari pecahan akar lima kurang akar enam per akar lima tambah akar enam sama dengan aa tambah be akar tiga puluh.",
            "Langsung kali sekawan penyebutnya, yaitu akar lima kurang akar enam. Nah bagian atas jadi bentuk kuadrat sempurna, bagian bawah jadi lima kurang enam.",
            "Hitung atasnya: lima tambah enam jadi sebelas, dikurang dua akar tiga puluh. Bawahnya lima kurang enam sama dengan minus satu.",
            "Bagi minus satu bikin semua tandanya terbalik jadi minus sebelas tambah dua akar tiga puluh! Artinya aa sama dengan minus sebelas dan be sama dengan dua.",
            "Jangan sampai ketipu berhenti di minus sebelas ya, karena yang ditanya aa kali be! Minus sebelas kali dua sama dengan minus dua puluh dua, pilihan aa!",
        ],
        "word_map": {"aa": "a", "aa!": "A!", "be": "b"},
        "yt_titles": [
            "Merasionalkan Bentuk Akar #13: Awas Berhenti di a = −11!",
            "Trik Cepat Cari a·b dari (√5 − √6)/(√5 + √6) | Matematika SMA",
            "Bentuk Akar Sekawan & Jebakan Penyebut Minus Satu | Soal #13",
        ],
        "yt_desc_intro": "Pola soal klasik ulangan dan UTBK! Hati-hati tanda minus satu di penyebut dan jangan lupa mengalikan nilai a dan b di akhir.",
        "tags": "merasionalkan bentuk akar, soal ulangan bentuk akar, contoh soal 13, matematika sma, utbk matematika",
    },
    {
        "num": 14,
        "slug": "contoh-soal-14",
        "out_name": "contoh-soal-14-merasionalkan",
        "kicker": "CORET (a − b) LANGSUNG!",
        "kicker_sub": "Bentuk Aljabar Variabel a, b",
        "thumb_hook": "CORET (a − b)!",
        "thumb_sub": "Nggak Usah Pusing Huruf Semua!",
        "prompt": "Bentuk sederhana dari:",
        "soal_tex": r"\dfrac{a\sqrt{a} - b\sqrt{b}}{\sqrt{a} - \sqrt{b}}",
        "opts": [
            ("A", r"a + b - \sqrt{ab}"),
            ("B", r"a - b + \sqrt{ab}"),
            ("C", r"a + b + \sqrt{ab}"),
            ("D", r"a - b - \sqrt{ab}"),
            ("E", r"-a - b - \sqrt{ab}"),
        ],
        "opt_full_last": True,
        "answer_letter": "C",
        "answer_tex": r"a + b + \sqrt{ab}",
        "formula_label": "DUA JALAN: SEKAWAN & KUBIK",
        "formula_tex": r"\dfrac{p^3 - q^3}{p - q} = p^2 + pq + q^2",
        "legend": [
            ("Misalkan", r"p = \sqrt{a}, \;\; q = \sqrt{b}", "teal", "Jadi pangkat 3"),
            ("Cek cepat", r"a\sqrt{a} = (\sqrt{a})^3", "amber", "Selisih kubik!"),
        ],
        "steps": [
            (r"\dfrac{a\sqrt{a} - b\sqrt{b}}{\sqrt{a} - \sqrt{b}} \cdot \dfrac{\sqrt{a} + \sqrt{b}}{\sqrt{a} + \sqrt{b}}", "teal"),
            (r"= \dfrac{(a^2 - b^2) + \sqrt{ab}(a - b)}{a - b}", "amber"),
            (r"= \dfrac{(a-b)(a+b+\sqrt{ab})}{a-b} = a + b + \sqrt{ab}", "lime"),
        ],
        "trap_tip": "Awas tanda tengah! Kalau soalnya MINUS (a√a − b√b), hasilnya justru PLUS semua: a + b + √ab.",
        "final_calc_tex": r"p^2 + pq + q^2 = a + b + \sqrt{ab}",
        "quick_tip": "TRIK KILAT: Lihat a√a sebagai (√a)³! Pakai rumus selisih kubik, langsung keluar a + b + √ab!",
        "hl_words": ["variabel", "huruf", "sekawan", "kubik", "pangkat", "tiga", "coret", "plus", "tambah", "ce", "c", "kilat"],
        "vo_lines": [
            "Isinya huruf semua tanpa angka, tenang bukan soal horor kok! Kita sederhanakan aa akar aa kurang be akar be, dibagi akar aa kurang akar be.",
            "Cara standarnya tinggal kali sekawan akar aa tambah akar be di atas dan bawah. Bagian bawah langsung jadi aa kurang be.",
            "Bagian atas setelah dikali dan dikelompokin jadi aa kuadrat kurang be kuadrat, ditambah akar aa be dikali aa kurang be. Nah, aa kurang be nya bisa dikeluarin lalu dicoret!",
            "Hati hati jebakan tanda ya! Kalau soalnya pakai tanda minus di tengah, hasilnya justru positif semua yaitu aa tambah be tambah akar aa be.",
            "Jawabannya pilihan ce! Trik kilatnya: anggap aa akar aa itu akar aa pangkat tiga, langsung pakai rumus selisih kubik biar selesai dalam tiga detik!",
        ],
        "word_map": {"aa": "a", "be": "b", "ce!": "C!"},
        "yt_titles": [
            "3 Detik Selesai! Trik Selisih Kubik Bentuk Akar Soal #14",
            "Cara Mudah Sederhanakan (a√a − b√b)/(√a − √b) | Matematika SMA",
            "Isinya Huruf Semua? Begini Cara Simpel Merasionalkan Soal #14",
        ],
        "yt_desc_intro": "Soal aljabar bentuk akar yang penuh variabel a dan b? Pakai cara sekawan bisa, pakai trik selisih kubik malah bisa 3 detik selesai!",
        "tags": "bentuk akar aljabar, selisih kubik bentuk akar, merasionalkan bentuk akar, contoh soal 14, matematika sma",
    },
    {
        "num": 15,
        "slug": "contoh-soal-15",
        "out_name": "contoh-soal-15-merasionalkan",
        "kicker": "JANGAN CARI NILAI x!",
        "kicker_sub": "Pakai Perkalian Sekawan",
        "thumb_hook": "JANGAN CARI x!",
        "thumb_sub": "Langsung Sekawanin → 15 ÷ 5 = 3!",
        "prompt": r"Jika $\sqrt{3x+2} + \sqrt{3x-13} = 5$, maka nilai:",
        "soal_tex": r"\sqrt{3x+2} - \sqrt{3x-13} = \dots",
        "opts": [
            ("A", r"1"),
            ("B", r"2"),
            ("C", r"3"),
            ("D", r"5"),
            ("E", r"7"),
        ],
        "opt_full_last": True,
        "answer_letter": "C",
        "answer_tex": r"3",
        "formula_label": "IDENTITAS SEKAWAN AJAIB",
        "formula_tex": r"(\sqrt{a} + \sqrt{b})(\sqrt{a} - \sqrt{b}) = a - b",
        "legend": [
            ("Diketahui", r"\sqrt{a} + \sqrt{b} = 5", "teal", "Nggak usah cari x!"),
            ("Selisih dalam akar", r"(3x+2) - (3x-13) = 15", "amber", "3x langsung lenyap!"),
        ],
        "steps": [
            (r"5 \cdot (\sqrt{a} - \sqrt{b}) = (3x+2) - (3x-13)", "teal"),
            (r"5 \cdot (\sqrt{a} - \sqrt{b}) = 3x + 2 - 3x + 13 = 15", "amber"),
            (r"\sqrt{a} - \sqrt{b} = \dfrac{15}{5} = 3", "lime"),
        ],
        "trap_tip": "Awas salah tanda! −(3x − 13) = −3x + 13, jadi 2 + 13 = 15 (bukan 2 − 13 = −11).",
        "final_calc_tex": r"\dfrac{(3x+2) - (3x-13)}{5} = \dfrac{15}{5} = 3",
        "quick_tip": "TRIK KILAT: Ditanya sekawan dari yang diketahui? Tinggal bagi selisih dalam akar dengan angka yang diketahui!",
        "hl_words": ["eks", "x", "jangan", "sekawan", "kurang", "lima", "belas", "tiga", "plus", "minus", "ce", "c", "kilat"],
        "vo_lines": [
            "Jangan coba coba cari nilai eks di soal ini ya guys, nanti malah capek sendiri! Diketahui akar tiga eks tambah dua ditambah akar tiga eks kurang tiga belas sama dengan lima.",
            "Yang ditanya persis bentuk sekawannya yang pakai tanda kurang! Kita misalin aja akar depan itu akar aa dan akar belakang itu akar be.",
            "Kalikan kedua bentuk sekawan itu: hasilnya langsung aa kurang be. Nah, karena akar tambah nya sudah tau lima, kita tinggal bagi selisih dalam akar dengan lima!",
            "Hati hati jebakan tanda minus ya! Dua dikurang minus tiga belas itu sama dengan dua tambah tiga belas, hasilnya lima belas. Tiga eks nya otomatis saling coret!",
            "Terakhir tinggal lima belas dibagi lima sama dengan tiga, pilihan ce! Trik kilatnya: ditanya sekawan, langsung bagi selisih dalam akar sama angka yang diketahui!",
        ],
        "word_map": {"eks": "x", "aa": "a", "be": "b", "ce!": "C!"},
        "yt_titles": [
            "Jangan Cari Nilai x! Trik Sekawan Ajaib Bentuk Akar Soal #15",
            "Cuma 1 Baris Hitung! Pembahasan Bentuk Akar #15 (15 ÷ 5 = 3)",
            "Trik Cepat UTBK: Ditanya Sekawan Langsung Bagi Selisih Dalam Akar!",
        ],
        "yt_desc_intro": "Kalau kamu coba kuadratin untuk mencari nilai x, bakal panjang banget. Pakai identitas perkalian sekawan, 3x langsung hilang dan tinggal 15 ÷ 5!",
        "tags": "trik sekawan bentuk akar, contoh soal 15 bentuk akar, matematika sma, soal utbk bentuk akar, jangan cari x",
    },
]


def fmt_prompt_html(prompt: str) -> str:
    """Jika prompt mengandung $...$, render span KaTeX inline."""
    if "$" not in prompt:
        return html.escape(prompt)
    parts = re.split(r"(\$[^$]+\$)", prompt)
    out = []
    for p in parts:
        if p.startswith("$") and p.endswith("$"):
            out.append('<span class="inline-katex" data-tex="' + html.escape(p[1:-1], quote=True) + '"></span>')
        else:
            out.append(html.escape(p))
    return "".join(out)


def build_metadata(lesson: dict[str, Any]) -> str:
    num = lesson["num"]
    titles = "\n".join(f"{i+1}. {t}" for i, t in enumerate(lesson["yt_titles"]))
    return f"""========================================================
METADATA VIDEO — BAB 2 BENTUK AKAR (CONTOH SOAL #{num})
Subbab: B. Merasionalkan Bentuk Akar
Tema: Emerald Chalk Lab (Deep-Teal / Amber Slate)
========================================================

[3 OPSI JUDUL YOUTUBE / SHORTS (≤ 100 karakter)]
{titles}

[DESKRIPSI YOUTUBE]
{lesson['yt_desc_intro']}

Di video singkat ini kita bahas tuntas Contoh Soal #{num} (Bab 2: Bentuk Akar — B. Merasionalkan Bentuk Akar) dengan gaya santai, anti-brute-force, dan bebas jebakan tanda.

Jawaban akhir: {lesson['answer_letter']}
Trik kilat: {lesson['quick_tip'].replace('TRIK KILAT: ', '')}

Simpan video ini buat belajar ulang sebelum ulangan atau UTBK!

#BentukAkar #MerasionalkanBentukAkar #MatematikaSMA #TrikMatematika #UTBK

[TAG / KEYWORD]
{lesson['tags']}

[CAPTION TIKTOK / REELS]
{lesson['thumb_hook']} {lesson['thumb_sub']} — Contoh Soal #{num} Bab Bentuk Akar, cukup 1 menit auto paham! Jawabannya {lesson['answer_letter']} ya guys. Save dulu biar nggak lupa pas ulangan! #matematika #bentukakar #merasionalkan #belajarbareng #trikcepat

[DAFTAR FILE ASET]
- Video MP4      : out/bab-02-bentuk-akar/{lesson['out_name']}.mp4
- Thumb Vertikal : out/bab-02-bentuk-akar/thumbnail-{lesson['slug']}-vertical.png
- Thumb YouTube  : out/bab-02-bentuk-akar/thumbnail-{lesson['slug']}-youtube.png
- Source HTML    : chapters/bab-02-bentuk-akar/{lesson['slug']}/index.html
"""


def build_caption_chunks(
    words_data: list[dict[str, Any]],
    lines_data: list[dict[str, Any]],
    word_map: dict[str, str],
    hl_words: list[str],
    max_words: int = 4,
) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    hl_set = {w.lower().strip(".,!?;:") for w in hl_words}

    for ln in lines_data:
        ls, le = float(ln["start"]), float(ln["end"])
        lw = [
            w for w in words_data
            if float(w["start"]) >= ls - 0.06 and float(w["start"]) <= le + 0.06
        ]
        if not lw:
            continue
        for i in range(0, len(lw), max_words):
            grp = lw[i : i + max_words]
            t0 = round(float(grp[0]["start"]), 3)
            t1 = round(float(grp[-1]["end"]), 3)
            if i + max_words < len(lw):
                nxt_start = float(lw[i + max_words]["start"])
                t1 = round(max(t0 + 0.14, min(t1 + 0.06, nxt_start - 0.02)), 3)
            else:
                t1 = round(max(t0 + 0.20, t1 + 0.10), 3)

            words_out: list[str] = []
            wtimes_out: list[list[float]] = []
            for w in grp:
                raw_txt = str(w["word"]).strip()
                low = raw_txt.lower()
                clean = low.strip(".,!?;:")
                if low in word_map:
                    mapped = word_map[low]
                elif clean in word_map:
                    punct = raw_txt[len(clean):]
                    mapped = word_map[clean] + punct
                else:
                    mapped = raw_txt
                words_out.append(mapped)
                wtimes_out.append([round(float(w["start"]), 3), round(float(w["end"]), 3)])

            chunks.append({
                "start": t0,
                "end": t1,
                "words": words_out,
                "wtimes": wtimes_out,
            })

    for i in range(len(chunks) - 1):
        if chunks[i]["end"] > chunks[i + 1]["start"]:
            chunks[i]["end"] = round(max(chunks[i]["start"] + 0.08, chunks[i + 1]["start"] - 0.02), 3)
    return chunks


def render_index_html(lesson: dict[str, Any], lines_data: list[dict[str, Any]], words_data: list[dict[str, Any]]) -> str:
    num = lesson["num"]
    # Hitung cut points antar 5 baris
    cuts = []
    for i in range(4):
        mid = (float(lines_data[i]["end"]) + float(lines_data[i + 1]["start"])) / 2.0
        cuts.append(round(mid, 2))
    dur = round(float(lines_data[-1]["end"]) + 1.15, 2)
    b1, b2, b3, b4 = cuts
    chunks = build_caption_chunks(words_data, lines_data, lesson["word_map"], lesson["hl_words"])

    # Options HTML
    opt_items = []
    for idx, (letter, tex) in enumerate(lesson["opts"]):
        full_cls = " opt-full" if (lesson["opt_full_last"] and idx == 4) else ""
        opt_items.append(
            f'<div class="opt{full_cls}" id="opt{letter}"><span class="opt-letter">{letter}</span><span id="m-opt{letter}"></span></div>'
        )
    opts_html = "\n          ".join(opt_items)

    # Extra triangle SVG for soal 10
    triangle_html = ""
    if lesson.get("extra_svg") == "triangle":
        triangle_html = """
        <div class="tri-wrap">
          <svg viewBox="0 0 320 180" class="tri-svg">
            <polygon points="60,148 240,148 60,34" fill="rgba(13,148,136,0.12)" stroke="#0D9488" stroke-width="4" stroke-linejoin="round"/>
            <polyline points="60,126 82,126 82,148" fill="none" stroke="#D97706" stroke-width="3.5"/>
            <line x1="50" y1="91" x2="70" y2="91" stroke="#D97706" stroke-width="3.5"/>
            <line x1="150" y1="138" x2="150" y2="158" stroke="#D97706" stroke-width="3.5"/>
            <text x="34" y="158" fill="#0F172A" font-size="24" font-weight="800">A</text>
            <text x="250" y="158" fill="#0F172A" font-size="24" font-weight="800">B</text>
            <text x="34" y="34" fill="#0F172A" font-size="24" font-weight="800">C</text>
            <text x="150" y="176" text-anchor="middle" fill="#0F766E" font-size="20" font-weight="700">a</text>
            <text x="30" y="98" text-anchor="middle" fill="#0F766E" font-size="20" font-weight="700">a</text>
            <text x="172" y="82" fill="#B45309" font-size="22" font-weight="800">a√2</text>
          </svg>
        </div>"""

    # Legend HTML
    legend_rows = []
    for i, (label, tex, color, tag) in enumerate(lesson["legend"]):
        legend_rows.append(
            f'<div class="legend-row" id="leg{i+1}">'
            f'  <span class="leg-label">{html.escape(label)}</span>'
            f'  <span class="leg-math" id="m-leg{i+1}"></span>'
            f'  <span class="legend-tag tag-{color}">{html.escape(tag)}</span>'
            f'</div>'
        )
    legend_html = "\n          ".join(legend_rows)

    # Steps HTML
    step_rows = []
    for i, (tex, color) in enumerate(lesson["steps"]):
        step_rows.append(
            f'<div class="step-row hl-{color}" id="st{i+1}">'
            f'  <span class="step-num">{i+1}</span>'
            f'  <div class="step-math" id="m-st{i+1}"></div>'
            f'</div>'
        )
    steps_html = "\n          ".join(step_rows)

    katex_data = {
        "soal": lesson["soal_tex"],
        "opts": {l: t for l, t in lesson["opts"]},
        "formula": lesson["formula_tex"],
        "legend": [t for _, t, _, _ in lesson["legend"]],
        "steps": [t for t, _ in lesson["steps"]],
        "finalCalc": lesson["final_calc_tex"],
        "answer": lesson["answer_tex"],
    }

    # Timestamps stills untuk QA cepat
    stills = [
        round(max(0.8, b1 * 0.55), 2),
        round(b1 + (b2 - b1) * 0.55, 2),
        round(b2 + (b3 - b2) * 0.55, 2),
        round(b3 + (b4 - b3) * 0.65, 2),
        round(b4 + (dur - b4) * 0.55, 2),
    ]
    lines_js = json.dumps(lines_data, ensure_ascii=False)
    chunks_js = json.dumps(chunks, ensure_ascii=False)
    katex_js = json.dumps(katex_data, ensure_ascii=False)
    hl_js = json.dumps(sorted({w.lower().strip(".,!?;:") for w in lesson["hl_words"]}), ensure_ascii=False)

    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Bab 2 Merasionalkan Bentuk Akar — Contoh Soal #{num}</title>
<meta name="viewport" content="width=1080, height=1920">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
:root {{
  --bg: #F3F8F7;
  --card-top: #FFFFFF;
  --card-bot: #F9FCFB;
  --line: rgba(15, 118, 110, 0.18);
  --ink: #0F172A;
  --muted: #475569;
  --teal: #0F766E;
  --teal-soft: #0D9488;
  --amber: #D97706;
  --amber-soft: #B45309;
  --lime: #16A34A;
  --lime-soft: #15803D;
  --rose: #BE123C;
  --font: "Inter", system-ui, -apple-system, sans-serif;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #F3F8F7; font-family: var(--font); -webkit-font-smoothing: antialiased; }}
#main {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--bg); color: var(--ink); }}

/* Tema Terang: Mint Paper Lab */
.bg-world {{
  position: absolute; inset: 0;
  background:
    radial-gradient(960px 720px at 18% 18%, rgba(20, 184, 166, 0.18), transparent 65%),
    radial-gradient(860px 660px at 84% 74%, rgba(245, 158, 11, 0.14), transparent 70%),
    linear-gradient(175deg, #F6FBFA 0%, #EAF3F1 100%);
}}
.bg-dots {{
  position: absolute; inset: 0;
  background-image: radial-gradient(rgba(13, 148, 136, 0.20) 2px, transparent 2px);
  background-size: 46px 46px;
  mask-image: radial-gradient(ellipse 92% 82% at 50% 44%, #000 28%, transparent 94%);
  -webkit-mask-image: radial-gradient(ellipse 92% 82% at 50% 44%, #000 28%, transparent 94%);
}}
.bg-ring {{
  position: absolute; width: 880px; height: 880px; left: 100px; top: 340px; border-radius: 50%;
  border: 2px dashed rgba(13, 148, 136, 0.18); pointer-events: none;
}}

.scene, .cam {{ position: absolute; inset: 0; }}

/* Headline atas gaya Mint Paper Stamp */
.stamp-wrap {{
  position: absolute; left: 68px; right: 68px; top: 150px;
  display: flex; flex-direction: column; align-items: flex-start; gap: 10px;
}}
.stamp-kicker {{
  display: inline-flex; align-items: center; gap: 10px;
  padding: 8px 20px; border-radius: 10px;
  background: #CCFBF1; border: 2px solid rgba(13, 148, 136, 0.45);
  color: #0F766E; font-size: 24px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase;
}}
.stamp-title {{
  font-size: 58px; font-weight: 900; letter-spacing: -0.03em; line-height: 1.06; color: #0F172A;
  border-left: 10px solid #D97706; padding-left: 22px;
}}
.stamp-title span {{ color: #D97706; }}

/* Kartu Utama Opaque Putih Bersih */
.card {{
  position: absolute; left: 68px; width: 944px; z-index: 10;
  background: linear-gradient(180deg, var(--card-top) 0%, var(--card-bot) 100%);
  border: 2px solid var(--line); border-radius: 34px; padding: 40px 40px;
  box-shadow: 0 30px 76px rgba(15, 23, 42, 0.11), 0 4px 14px rgba(15, 118, 110, 0.06);
}}
.card-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }}
.badge {{
  display: inline-flex; align-items: center; gap: 10px;
  padding: 10px 22px; border-radius: 12px;
  background: #CCFBF1; border: 2px solid rgba(13, 148, 136, 0.45);
  color: #0F766E; font-size: 24px; font-weight: 800; letter-spacing: 0.05em; text-transform: uppercase;
}}
.badge.amber {{ background: #FEF3C7; border-color: rgba(217, 119, 6, 0.45); color: #B45309; }}
.badge.lime {{ background: #DCFCE7; border-color: rgba(22, 163, 74, 0.48); color: #15803D; }}
.card-num {{ font-size: 30px; font-weight: 800; color: #D97706; }}
.prompt-stem {{ font-size: 31px; color: #334155; margin-bottom: 18px; font-weight: 600; line-height: 1.3; }}

.math-box {{
  padding: 36px 20px; border-radius: 24px;
  background: #F1F5F9; border: 2px solid rgba(13, 148, 136, 0.28);
  text-align: center; color: #0F172A; font-size: 46px;
}}
.katex-display {{ margin: 0 !important; }}
.tri-wrap {{ display: flex; justify-content: center; margin-top: 14px; }}
.tri-svg {{ width: 300px; height: 168px; }}

.options-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 24px; }}
.opt {{
  display: flex; align-items: center; gap: 16px; padding: 16px 22px; border-radius: 20px;
  background: #F8FAFC; border: 2px solid #CBD5E1;
  font-size: 32px; color: #0F172A;
}}
.opt-full {{ grid-column: span 2; justify-content: center; }}
.opt-letter {{
  width: 46px; height: 46px; border-radius: 12px;
  background: #CCFBF1; border: 2px solid rgba(13, 148, 136, 0.45);
  display: flex; align-items: center; justify-content: center;
  font-size: 25px; font-weight: 900; color: #0F766E; flex-shrink: 0;
}}

.formula-card {{
  padding: 34px 20px; border-radius: 24px;
  background: #E6F7F5; border: 2px solid rgba(13, 148, 136, 0.45);
  text-align: center; margin-bottom: 24px; color: #0F172A; font-size: 36px;
}}
.formula-label {{
  font-size: 22px; font-weight: 800; letter-spacing: 0.09em; color: #0F766E;
  margin-bottom: 14px; text-transform: uppercase;
}}
.legend-list {{ display: flex; flex-direction: column; gap: 16px; }}
.legend-row {{
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  padding: 20px 24px; border-radius: 20px;
  background: #F8FAFC; border: 2px solid #E2E8F0;
}}
.leg-label {{ font-size: 26px; font-weight: 600; color: #334155; flex-shrink: 0; }}
.leg-math {{ font-size: 30px; color: #0F172A; text-align: center; flex: 1; }}
.legend-tag {{ font-size: 21px; font-weight: 800; padding: 7px 14px; border-radius: 10px; flex-shrink: 0; }}
.tag-teal {{ background: #CCFBF1; color: #0F766E; border: 1.5px solid rgba(13, 148, 136, 0.45); }}
.tag-amber {{ background: #FEF3C7; color: #B45309; border: 1.5px solid rgba(217, 119, 6, 0.45); }}
.tag-rose {{ background: #FFE4E6; color: #BE123C; border: 1.5px solid rgba(190, 18, 60, 0.35); }}

.step-stack {{ display: flex; flex-direction: column; gap: 20px; }}
.step-row {{
  display: flex; align-items: center; gap: 14px; padding: 26px 22px; border-radius: 22px;
  background: #F8FAFC; border: 2px solid #E2E8F0;
}}
.step-row.hl-teal {{ background: #F0FDFA; border-color: rgba(13, 148, 136, 0.42); }}
.step-row.hl-amber {{ background: #FFFBEB; border-color: rgba(217, 119, 6, 0.42); }}
.step-row.hl-lime {{ background: #F0FDF4; border-color: rgba(22, 163, 74, 0.48); }}
.step-num {{
  width: 46px; height: 46px; border-radius: 12px;
  background: #0F172A; display: flex; align-items: center; justify-content: center;
  font-size: 25px; font-weight: 900; color: #FFFFFF; flex-shrink: 0;
}}
.step-math {{ flex: 1; font-size: 32px; color: #0F172A; text-align: center; }}

.tip-pill {{
  margin-top: 24px; padding: 18px 24px; border-radius: 18px;
  background: #FEF3C7; border: 2px solid rgba(217, 119, 6, 0.50);
  color: #92400E; font-size: 24px; font-weight: 700; text-align: center; line-height: 1.32;
}}
.tip-pill.lime {{
  background: #DCFCE7; border-color: rgba(22, 163, 74, 0.48); color: #166534;
}}

.final-calc {{
  padding: 32px 18px; border-radius: 24px; background: #F1F5F9;
  border: 2px solid rgba(13, 148, 136, 0.28); text-align: center; margin-bottom: 24px;
  color: #0F172A; font-size: 38px;
}}
.answer-hero {{
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px;
  padding: 38px 26px; border-radius: 28px;
  background: radial-gradient(circle at 50% 0%, #DCFCE7, #ECFDF5);
  border: 3px solid #16A34A;
  box-shadow: 0 20px 50px rgba(22, 163, 74, 0.16);
}}
.answer-label {{ font-size: 28px; font-weight: 800; color: #15803D; letter-spacing: 0.08em; text-transform: uppercase; }}
.answer-big {{ font-size: 56px; color: #0F172A; line-height: 1.1; }}
.answer-choice {{
  padding: 10px 32px; border-radius: 999px; background: #16A34A; color: #FFFFFF;
  font-size: 34px; font-weight: 900;
}}

/* Avatar Presenter + Voice Indicator */
.presenter {{ position: absolute; width: 146px; height: 217px; transform-origin: center 82%; z-index: 5; }}
.presenter-glow {{
  position: absolute; left: 50%; top: 38%; width: 184px; height: 184px; transform: translate(-50%, -50%);
  border-radius: 50%;
  background: radial-gradient(circle, rgba(20, 184, 166, 0.30) 0%, rgba(245, 158, 11, 0.16) 50%, transparent 74%);
  pointer-events: none; z-index: 1;
}}
.presenter-img {{
  position: relative; width: 100%; height: 100%; object-fit: contain; object-position: top center; z-index: 2;
  filter: drop-shadow(0 12px 22px rgba(15, 23, 42, 0.24));
}}
.voice-pill {{
  position: absolute; top: 14px; display: inline-flex; align-items: center; gap: 5px;
  padding: 8px 12px; border-radius: 999px;
  background: #FFFFFF; border: 2px solid #0D9488;
  box-shadow: 0 8px 18px rgba(15, 23, 42, 0.16); z-index: 14;
}}
.presenter.right .voice-pill {{ right: -16px; }}
.presenter.left .voice-pill {{ left: -16px; }}
.vbar {{ width: 5px; height: 20px; border-radius: 999px; background: #0D9488; transform-origin: center center; }}
.vbar.b2 {{ background: #D97706; }}
.vbar.b3 {{ background: #16A34A; }}

.doodle-layer {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; z-index: 25; }}
.doodle-path {{ fill: none; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 2px 5px rgba(15, 23, 42, 0.16)); }}

/* Word-Synced CaptionBar */
.caption-bar {{
  position: absolute; left: 64px; right: 64px; bottom: 190px;
  display: flex; justify-content: center; align-items: center; pointer-events: none; z-index: 50;
}}
.caption-chunk {{
  position: absolute; width: 100%; font-family: var(--font); font-size: 54px; font-weight: 800;
  line-height: 1.22; text-align: center; letter-spacing: -0.02em;
}}
.caption-chunk span {{
  display: inline-block; margin-right: 13px; color: #FFFFFF;
  -webkit-text-stroke: 11px #0F172A; paint-order: stroke fill;
  text-shadow: 0 6px 0 #0F172A, -3px 3px 0 #0F172A, 3px 3px 0 #0F172A;
}}
.caption-chunk span:last-child {{ margin-right: 0; }}
.caption-chunk span.hl {{ color: #FACC15; }}

.progress-track {{
  position: absolute; left: 84px; right: 84px; bottom: 118px; height: 10px;
  border-radius: 999px; background: rgba(15, 23, 42, 0.12); overflow: hidden; z-index: 40;
}}
.progress-fill {{
  height: 100%; width: 100%; border-radius: 999px; transform-origin: left center;
  background: linear-gradient(90deg, #0D9488 0%, #D97706 52%, #16A34A 100%);
}}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{dur}" data-stills="{','.join(str(x) for x in stills)}">
  <div class="bg-world"></div>
  <div class="bg-dots"></div>
  <div class="bg-ring"></div>

  <!-- ============ BEAT 1: SOAL ============ -->
  <section id="s1" class="scene">
    <div id="cam1" class="cam">
      <div class="stamp-wrap" id="stmp1">
        <span class="stamp-kicker">B. MERASIONALKAN AKAR</span>
        <div class="stamp-title">{html.escape(lesson['kicker'])}</div>
      </div>
      <div class="card" id="card1" style="top: 410px;">
        <svg class="doodle-layer" id="doodle1"></svg>
        <div class="card-header">
          <span class="badge">CONTOH SOAL #{num} · BENTUK AKAR</span>
          <span class="card-num">BAB 2</span>
        </div>
        <div class="prompt-stem">{fmt_prompt_html(lesson['prompt'])}</div>
        <div class="math-box"><span id="m-soal"></span></div>{triangle_html}
        <div class="options-grid">
          {opts_html}
        </div>
      </div>
      <div class="presenter right" id="heroM1" style="left: 838px; top: 282px;"></div>
    </div>
  </section>

  <!-- ============ BEAT 2: KONSEP / SEKAWAN ============ -->
  <section id="s2" class="scene">
    <div id="cam2" class="cam">
      <div class="stamp-wrap" id="stmp2">
        <span class="stamp-kicker">SENJATA UTAMA</span>
        <div class="stamp-title">KALI <span>SEKAWAN!</span></div>
      </div>
      <div class="card" id="card2" style="top: 420px;">
        <svg class="doodle-layer" id="doodle2"></svg>
        <div class="card-header">
          <span class="badge">KUNCI KONSEP</span>
          <span class="card-num">#{num}</span>
        </div>
        <div class="formula-card">
          <div class="formula-label">{html.escape(lesson['formula_label'])}</div>
          <div id="m-formula"></div>
        </div>
        <div class="legend-list">
          {legend_html}
        </div>
      </div>
      <div class="presenter left" id="heroM2" style="left: 96px; top: 292px;"></div>
    </div>
  </section>

  <!-- ============ BEAT 3: LANGKAH 1-2 ============ -->
  <section id="s3" class="scene">
    <div id="cam3" class="cam">
      <div class="stamp-wrap" id="stmp3">
        <span class="stamp-kicker">EKSEKUSI</span>
        <div class="stamp-title">HITUNG <span>SANTAI</span></div>
      </div>
      <div class="card" id="card3" style="top: 420px;">
        <svg class="doodle-layer" id="doodle3"></svg>
        <div class="card-header">
          <span class="badge amber">LANGKAH PENYELESAIAN</span>
          <span class="card-num">STEP 1–2</span>
        </div>
        <div class="step-stack">
          <div class="step-row hl-teal" id="st1_copy">
            <span class="step-num">1</span>
            <div class="step-math" id="m-st1-a"></div>
          </div>
          <div class="step-row hl-amber" id="st2_copy">
            <span class="step-num">2</span>
            <div class="step-math" id="m-st2-a"></div>
          </div>
        </div>
      </div>
      <div class="presenter right" id="heroM3" style="left: 838px; top: 292px;"></div>
    </div>
  </section>

  <!-- ============ BEAT 4: LANGKAH 3 & ANTI-JEBAKAN ============ -->
  <section id="s4" class="scene">
    <div id="cam4" class="cam">
      <div class="stamp-wrap" id="stmp4">
        <span class="stamp-kicker">AWAS JEBAKAN!</span>
        <div class="stamp-title">CEK <span>TANDA &amp; AKHIR</span></div>
      </div>
      <div class="card" id="card4" style="top: 418px;">
        <svg class="doodle-layer" id="doodle4"></svg>
        <div class="card-header">
          <span class="badge amber">SEDERHANAKAN</span>
          <span class="card-num">STEP 3</span>
        </div>
        <div class="step-stack">
          {steps_html}
        </div>
        <div class="tip-pill" id="trapPill">⚠ {html.escape(lesson['trap_tip'])}</div>
      </div>
      <div class="presenter left" id="heroM4" style="left: 96px; top: 290px;"></div>
    </div>
  </section>

  <!-- ============ BEAT 5: JAWABAN & TRIK KILAT ============ -->
  <section id="s5" class="scene">
    <div id="cam5" class="cam">
      <div class="stamp-wrap" id="stmp5">
        <span class="stamp-kicker">AUTO PAHAM!</span>
        <div class="stamp-title">JAWABAN <span>BENAR</span></div>
      </div>
      <div class="card" id="card5" style="top: 422px;">
        <svg class="doodle-layer" id="doodle5"></svg>
        <div class="card-header">
          <span class="badge lime">KESIMPULAN</span>
          <span class="card-num">#{num}</span>
        </div>
        <div class="final-calc" id="m-final-calc"></div>
        <div class="answer-hero" id="ansHero">
          <div class="answer-label">HASIL AKHIR</div>
          <div class="answer-big" id="m-answer"></div>
          <div class="answer-choice">Pilihan {lesson['answer_letter']}</div>
        </div>
        <div class="tip-pill lime" id="quickTip">⚡ {html.escape(lesson['quick_tip'])}</div>
      </div>
      <div class="presenter right" id="heroM5" style="left: 838px; top: 294px;"></div>
    </div>
  </section>

  <div class="caption-bar" id="captionBar"></div>
  <div class="progress-track"><div class="progress-fill" id="progFill"></div></div>
</div>

<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script>
const FPS = 30;
const DUR = {dur};
const END = Math.round(DUR * FPS);
const B2 = Math.round({b1} * FPS);
const B3 = Math.round({b2} * FPS);
const B4 = Math.round({b3} * FPS);
const B5 = Math.round({b4} * FPS);
const K = {katex_js};
const CAPTION_CHUNKS = {chunks_js};
const HL_WORDS = new Set({hl_js});
const normWord = (w) => w.toLowerCase().replace(/[^a-z0-9]/g, "");

function renderTex(el, tex, display=false) {{
  if (!el) return;
  katex.render(tex, el, {{ displayMode: display, throwOnError: false, strict: false }});
}}

// Render all KaTeX BEFORE measuring SVG doodle bounding boxes
renderTex(document.getElementById('m-soal'), K.soal, false);
Object.entries(K.opts).forEach(([ltr, tex]) => renderTex(document.getElementById('m-opt' + ltr), tex, false));
document.querySelectorAll('.inline-katex').forEach(el => renderTex(el, el.dataset.tex, false));
renderTex(document.getElementById('m-formula'), K.formula, false);
K.legend.forEach((tex, i) => renderTex(document.getElementById('m-leg' + (i + 1)), tex, false));
renderTex(document.getElementById('m-st1-a'), K.steps[0], false);
renderTex(document.getElementById('m-st2-a'), K.steps[1], false);
K.steps.forEach((tex, i) => renderTex(document.getElementById('m-st' + (i + 1)), tex, false));
renderTex(document.getElementById('m-final-calc'), K.finalCalc, false);
renderTex(document.getElementById('m-answer'), K.answer, false);

// Auto-fit math inside containers so zero clipping ever occurs
function fitInside(el, maxW) {{
  if (!el) return;
  const inner = el.querySelector('.katex') || el;
  const w = inner.getBoundingClientRect().width;
  if (w > maxW && maxW > 100) {{
    const s = Math.max(0.56, maxW / w);
    inner.style.display = 'inline-block';
    inner.style.transform = `scale(${{s.toFixed(3)}})`;
    inner.style.transformOrigin = 'center center';
  }}
}}
fitInside(document.getElementById('m-soal'), 820);
fitInside(document.getElementById('m-formula'), 800);
fitInside(document.getElementById('m-st1-a'), 760);
fitInside(document.getElementById('m-st2-a'), 760);
K.steps.forEach((_, i) => fitInside(document.getElementById('m-st' + (i + 1)), 760));
fitInside(document.getElementById('m-final-calc'), 800);
fitInside(document.getElementById('m-answer'), 760);

// Mount presenter avatars
function presenterHTML(id) {{
  return `<div class="presenter-glow" id="glow-${{id}}"></div>
    <img class="presenter-img" src="../../../assets/presenter-azzam.png" alt="Presenter">
    <div class="voice-pill" id="vpill-${{id}}">
      <span class="vbar b1" id="vb-${{id}}-1"></span>
      <span class="vbar b2" id="vb-${{id}}-2"></span>
      <span class="vbar b3" id="vb-${{id}}-3"></span>
    </div>`;
}}
['1','2','3','4','5'].forEach(n => {{ document.getElementById(`heroM${{n}}`).innerHTML = presenterHTML(n); }});

const M = Motion.film({{ fps: FPS, duration: DUR, width: 1080, height: 1920, clock: 'smooth' }});

// Helper SVG hand-drawn doodle (coret-coret papan tulis)
function makeDoodlePath(svgId, d, color, width=6) {{
  const svg = document.getElementById(svgId);
  if (!svg) return null;
  const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  p.setAttribute('d', d);
  p.setAttribute('class', 'doodle-path');
  p.setAttribute('stroke', color);
  p.setAttribute('stroke-width', width);
  svg.appendChild(p);
  const len = p.getTotalLength();
  p.style.strokeDasharray = `${{len}}`;
  p.style.strokeDashoffset = `${{len}}`;
  return {{ el: p, len }};
}}

function relRect(cardId, elId) {{
  const c = document.getElementById(cardId).getBoundingClientRect();
  const target = document.getElementById(elId);
  const k = target.querySelector('.katex') || target;
  const parts = k.querySelectorAll('.mord, .mbin, .mrel, .mop, .mopen, .mclose, .frac-line, .sqrt');
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  parts.forEach(p => {{
    const r = p.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    if (r.left < minX) minX = r.left;
    if (r.top < minY) minY = r.top;
    if (r.right > maxX) maxX = r.right;
    if (r.bottom > maxY) maxY = r.bottom;
  }});
  if (!isFinite(minX)) {{
    const e = k.getBoundingClientRect();
    return {{ x: e.left - c.left, y: e.top - c.top, w: e.width, h: e.height }};
  }}
  return {{ x: minX - c.left, y: minY - c.top, w: maxX - minX, h: maxY - minY }};
}}

function underlineDoodle(cardId, svgId, elId, color, pad=14) {{
  const r = relRect(cardId, elId);
  const y = r.y + r.h + 16;
  const x1 = r.x - pad, x2 = r.x + r.w + pad;
  const d = `M ${{x1}} ${{y}} Q ${{(x1+x2)/2}} ${{y+6}} ${{x2}} ${{y-2}}`;
  return makeDoodlePath(svgId, d, color, 6);
}}

function ovalDoodle(cardId, svgId, elId, color, px=32, py=20) {{
  const r = relRect(cardId, elId);
  const cx = r.x + r.w / 2, cy = r.y + r.h / 2;
  const rx = r.w / 2 + px, ry = r.h / 2 + py;
  const d = `M ${{cx-rx}} ${{cy}} C ${{cx-rx}} ${{cy-ry*1.08}}, ${{cx+rx}} ${{cy-ry*1.12}}, ${{cx+rx}} ${{cy}} C ${{cx+rx}} ${{cy+ry*1.05}}, ${{cx-rx*0.92}} ${{cy+ry*1.1}}, ${{cx-rx*0.95}} ${{cy-4}}`;
  return makeDoodlePath(svgId, d, color, 6.5);
}}

// Measure all SVG doodles BEFORE M.show / M.enter hide elements
const d1 = underlineDoodle('card1', 'doodle1', 'm-soal', '#D97706', 20);
const d2 = underlineDoodle('card2', 'doodle2', 'm-formula', '#0D9488', 16);
const d3 = underlineDoodle('card3', 'doodle3', 'm-st2-a', '#D97706', 16);
const d4 = ovalDoodle('card4', 'doodle4', 'm-st3', '#16A34A', 34, 20);
const d5 = ovalDoodle('card5', 'doodle5', 'm-answer', '#D97706', 40, 22);

// Progress bar
M.kf('#progFill', 'scaleX', [[0, 0], [END - 1, 1]]);

// Beat 1: Soal
M.show('#s1', 0, B2);
M.enter('#stmp1', {{ at: 2, frames: 12, ease: 'popOver', from: {{ y: -26, opacity: 0 }} }});
M.enter('#card1', {{ at: 6, frames: 14, ease: 'popOver', from: {{ y: 40, scale: 0.95, opacity: 0 }} }});
M.enter('#heroM1', {{ at: 10, frames: 12, ease: 'popOver', from: {{ y: 48, scale: 0.85, opacity: 0 }} }});
M.kf(d1.el, 'strokeDashoffset', [[0, d1.len], [42, d1.len], [74, 0]]);
M.drift('#cam1', {{ prop: 'scale', from: 1.0, to: 1.02, start: 0, end: B2 }});

// Beat 2: Konsep
M.show('#s2', B2, B3);
M.enter('#stmp2', {{ at: B2 + 2, frames: 12, ease: 'popOver', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card2', {{ at: B2 + 5, frames: 14, ease: 'popOver', from: {{ y: 36, scale: 0.95, opacity: 0 }} }});
M.enter('#heroM2', {{ at: B2 + 10, frames: 12, ease: 'popOver', from: {{ y: 48, scale: 0.85, opacity: 0 }} }});
M.kf(d2.el, 'strokeDashoffset', [[B2, d2.len], [B2 + 40, d2.len], [B2 + 70, 0]]);
M.drift('#cam2', {{ prop: 'scale', from: 1.0, to: 1.02, start: B2, end: B3 }});

// Beat 3: Langkah 1-2
M.show('#s3', B3, B4);
M.enter('#stmp3', {{ at: B3 + 2, frames: 12, ease: 'popOver', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card3', {{ at: B3 + 5, frames: 14, ease: 'popOver', from: {{ y: 36, scale: 0.95, opacity: 0 }} }});
M.enter('#heroM3', {{ at: B3 + 10, frames: 12, ease: 'popOver', from: {{ y: 48, scale: 0.85, opacity: 0 }} }});
M.kf(d3.el, 'strokeDashoffset', [[B3, d3.len], [B3 + 64, d3.len], [B3 + 94, 0]]);
M.drift('#cam3', {{ prop: 'scale', from: 1.0, to: 1.02, start: B3, end: B4 }});

// Beat 4: Langkah 3 & Anti-jebakan
M.show('#s4', B4, B5);
M.enter('#stmp4', {{ at: B4 + 2, frames: 12, ease: 'popOver', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card4', {{ at: B4 + 5, frames: 14, ease: 'popOver', from: {{ y: 36, scale: 0.95, opacity: 0 }} }});
M.enter('#trapPill', {{ at: B4 + 24, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#heroM4', {{ at: B4 + 10, frames: 12, ease: 'popOver', from: {{ y: 48, scale: 0.85, opacity: 0 }} }});
M.kf(d4.el, 'strokeDashoffset', [[B4, d4.len], [B4 + 54, d4.len], [B4 + 84, 0]]);
M.drift('#cam4', {{ prop: 'scale', from: 1.0, to: 1.02, start: B4, end: B5 }});

// Beat 5: Jawaban & Trik Kilat
M.show('#s5', B5, END);
M.enter('#stmp5', {{ at: B5 + 2, frames: 12, ease: 'popOver', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card5', {{ at: B5 + 5, frames: 14, ease: 'popOver', from: {{ y: 36, scale: 0.95, opacity: 0 }} }});
M.enter('#ansHero', {{ at: B5 + 20, frames: 14, ease: 'popOver', from: {{ scale: 0.80, y: 30, opacity: 0 }} }});
M.enter('#quickTip', {{ at: B5 + 42, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#heroM5', {{ at: B5 + 10, frames: 12, ease: 'popOver', from: {{ y: 48, scale: 0.85, opacity: 0 }} }});
M.kf(d5.el, 'strokeDashoffset', [[B5, d5.len], [B5 + 54, d5.len], [B5 + 86, 0]]);
M.drift('#cam5', {{ prop: 'scale', from: 1.0, to: 1.02, start: B5, end: END - 18 }});

// Word-synced CaptionBar
const capBar = document.getElementById('captionBar');
CAPTION_CHUNKS.forEach((chunk, idx) => {{
  const el = document.createElement('div');
  el.className = 'caption-chunk';
  el.id = `sub-${{idx}}`;
  el.innerHTML = chunk.words.map((w) => `<span class="${{HL_WORDS.has(normWord(w)) ? 'hl' : ''}}">${{w}}</span>`).join('');
  capBar.appendChild(el);
  const fStart = Math.max(0, Math.round(chunk.start * FPS));
  const fEnd = Math.min(END - 1, Math.round(chunk.end * FPS));
  M.show(el, fStart, fEnd);
  M.enter(el, {{ at: fStart, frames: 6, ease: 'popOver', from: {{ scale: 0.88, y: 12, opacity: 0 }} }});
}});

// Animate Presenter speaking motion synced to word timings
function sortDedup(keys) {{
  keys.sort((a, b) => a[0] - b[0]);
  const out = [];
  for (const k of keys) {{
    if (out.length && out[out.length - 1][0] >= k[0]) out[out.length - 1] = k;
    else out.push(k);
  }}
  return out;
}}
function animatePresenter(id, startF, endF, side, emphasisFrames = []) {{
  const sel = `#heroM${{id}}`, glowSel = `#glow-${{id}}`, b1 = `#vb-${{id}}-1`, b2 = `#vb-${{id}}-2`, b3 = `#vb-${{id}}-3`;
  const leanDir = side === 'right' ? -1 : 1;
  const yKeys = [[startF, 0]], rKeys = [[startF, 0]], sKeys = [[startF, 1]], gKeys = [[startF, 0.35]];
  const v1Keys = [[startF, 0.25]], v2Keys = [[startF, 0.25]], v3Keys = [[startF, 0.25]];
  let stepIdx = 0;
  CAPTION_CHUNKS.filter(ch => Math.round(ch.end*FPS) > startF && Math.round(ch.start*FPS) < endF - 4).forEach(ch => {{
    const cs = Math.max(startF + 2, Math.round(ch.start * FPS)), ce = Math.min(endF - 4, Math.round(ch.end * FPS));
    if (ce - cs < 8) return;
    gKeys.push([cs, 0.85, 'softLand'], [ce, 0.40, 'softLand']);
    ch.wtimes.forEach(([ws, we], wi) => {{
      const fs = Math.max(startF + 2, Math.round(ws * FPS)), fe = Math.min(endF - 4, Math.round(we * FPS)), fm = Math.round((fs + fe) / 2);
      if (fe - fs < 3 || fm <= startF + 1) return;
      const ph = (stepIdx + wi) % 4;
      yKeys.push([fm, [-6,-3,-8,-4][ph], 'softLand']);
      rKeys.push([fm, ph % 2 === 0 ? leanDir * 2.5 : leanDir * -1.3, 'softLand']);
      sKeys.push([fm, ph % 2 === 0 ? 1.03 : 1.008, 'softLand']);
      v1Keys.push([fm, [0.85,0.42,0.98,0.56][ph], 'softLand']);
      v2Keys.push([fm, [0.55,1.00,0.46,0.90][ph], 'softLand']);
      v3Keys.push([fm, [0.92,0.50,0.72,1.00][ph], 'softLand']);
    }});
    const sf = Math.min(endF - 2, ce + 3);
    if (sf > cs) {{ yKeys.push([sf,0,'softLand']); rKeys.push([sf,leanDir*0.4,'softLand']); sKeys.push([sf,1,'softLand']); v1Keys.push([sf,0.25,'softLand']); v2Keys.push([sf,0.25,'softLand']); v3Keys.push([sf,0.25,'softLand']); }}
    stepIdx++;
  }});
  emphasisFrames.forEach(ef => {{
    if (ef <= startF + 2 || ef >= endF - 14) return;
    yKeys.push([ef-3,-2,'softLand'],[ef+5,-12,'popOver'],[ef+18,0,'softLand']);
    rKeys.push([ef-3,leanDir*0.5,'softLand'],[ef+5,leanDir*5.5,'popOver'],[ef+18,0,'softLand']);
    sKeys.push([ef-3,1.0,'softLand'],[ef+5,1.06,'popOver'],[ef+18,1.0,'softLand']);
    gKeys.push([ef+5,1.0,'popOver'],[ef+20,0.45,'softLand']);
  }});
  yKeys.push([endF-1,0]); rKeys.push([endF-1,0]); sKeys.push([endF-1,1]); gKeys.push([endF-1,0.35]);
  v1Keys.push([endF-1,0.25]); v2Keys.push([endF-1,0.25]); v3Keys.push([endF-1,0.25]);
  M.kf(sel,'y',sortDedup(yKeys)); M.kf(sel,'rotation',sortDedup(rKeys)); M.kf(sel,'scale',sortDedup(sKeys));
  M.kf(glowSel,'opacity',sortDedup(gKeys)); M.kf(b1,'scaleY',sortDedup(v1Keys)); M.kf(b2,'scaleY',sortDedup(v2Keys)); M.kf(b3,'scaleY',sortDedup(v3Keys));
}}

animatePresenter('1', 22, B2, 'right', [60, 140]);
animatePresenter('2', B2 + 18, B3, 'left', [B2 + 60, B2 + 130]);
animatePresenter('3', B3 + 18, B4, 'right', [B3 + 80, B3 + 150]);
animatePresenter('4', B4 + 18, B5, 'left', [B4 + 65, B4 + 135]);
animatePresenter('5', B5 + 18, END - 18, 'right', [B5 + 55, B5 + 125]);

window.__ready = Motion.loaded().then(() => {{ if (/selftest/.test(location.search)) Motion.selfTest(M, {{ samples: 24 }}); }});
</script>
</body>
</html>
"""


def render_thumb_vertical(lesson: dict[str, Any]) -> str:
    num = lesson["num"]
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Thumb Vertikal Soal #{num}</title>
<meta name="viewport" content="width=1080, height=1920">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #F3F8F7; font-family: "Inter", system-ui, sans-serif; color: #0F172A; }}
.stage {{
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background:
    radial-gradient(960px 760px at 50% 22%, rgba(20, 184, 166, 0.22), transparent 65%),
    radial-gradient(840px 640px at 50% 80%, rgba(245, 158, 11, 0.16), transparent 70%),
    linear-gradient(175deg, #F6FBFA 0%, #E7F2F0 100%);
  display: flex; flex-direction: column; align-items: center; padding: 112px 64px 96px;
}}
.dots {{
  position: absolute; inset: 0;
  background-image: radial-gradient(rgba(13, 148, 136, 0.22) 2.5px, transparent 2.5px);
  background-size: 46px 46px; opacity: 0.65;
}}
.top-pill {{
  position: relative; z-index: 10;
  padding: 14px 32px; border-radius: 14px;
  background: #CCFBF1; border: 3px solid rgba(13, 148, 136, 0.60);
  color: #0F766E; font-size: 32px; font-weight: 900; letter-spacing: 0.08em; text-transform: uppercase;
}}
.headline {{
  position: relative; z-index: 10; margin-top: 38px; text-align: center;
  font-size: 92px; font-weight: 900; line-height: 1.02; letter-spacing: -0.03em; color: #0F172A;
}}
.headline span {{ color: #D97706; }}
.subline {{
  position: relative; z-index: 10; margin-top: 22px; text-align: center;
  font-size: 42px; font-weight: 700; color: #0F766E;
}}
.card-wrap {{
  position: relative; z-index: 10; width: 100%; margin-top: 158px;
}}
.presenter {{
  position: absolute; right: 24px; top: -162px; width: 176px; height: 262px; z-index: 2;
  filter: drop-shadow(0 14px 24px rgba(15, 23, 42, 0.25));
}}
.card {{
  position: relative; z-index: 10; width: 100%; padding: 74px 48px; border-radius: 42px;
  background: linear-gradient(180deg, #FFFFFF 0%, #F8FCFB 100%);
  border: 3px solid rgba(13, 148, 136, 0.42);
  box-shadow: 0 36px 84px rgba(15, 23, 42, 0.14);
  text-align: center;
}}
.card-tag {{
  display: inline-block; padding: 14px 30px; border-radius: 999px;
  background: #FEF3C7; border: 2px solid rgba(217, 119, 6, 0.55);
  color: #B45309; font-size: 32px; font-weight: 800; margin-bottom: 42px;
}}
.math {{ font-size: 70px; color: #0F172A; padding: 28px 0; }}
.feat-row {{
  position: relative; z-index: 10; margin-top: 64px; display: flex; gap: 18px; flex-wrap: wrap; justify-content: center;
}}
.feat-chip {{
  padding: 14px 26px; border-radius: 999px;
  background: #FFFFFF; border: 2px solid rgba(13, 148, 136, 0.30);
  color: #0F172A; font-size: 28px; font-weight: 700;
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
}}
.cta {{
  position: relative; z-index: 10; margin-top: auto;
  padding: 24px 54px; border-radius: 999px;
  background: linear-gradient(90deg, #0D9488, #16A34A);
  color: #FFFFFF; font-size: 40px; font-weight: 900; letter-spacing: 0.02em;
  box-shadow: 0 20px 44px rgba(13, 148, 136, 0.28);
}}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-duration="1" class="stage">
  <div class="dots"></div>
  <div class="top-pill">BAB 2 · MERASIONALKAN AKAR</div>
  <div class="headline">{html.escape(lesson['thumb_hook'])}</div>
  <div class="subline">{html.escape(lesson['thumb_sub'])}</div>
  <div class="card-wrap">
    <img class="presenter" src="../../../assets/presenter-azzam.png" alt="Presenter">
    <div class="card">
      <div class="card-tag">CONTOH SOAL #{num}</div>
      <div class="math" id="m"></div>
    </div>
  </div>
  <div class="feat-row">
    <span class="feat-chip">✓ Trik Sekawan</span>
    <span class="feat-chip">✓ Anti Jebakan</span>
    <span class="feat-chip">✓ Trik Kilat</span>
  </div>
  <div class="cta">1 MENIT AUTO PAHAM →</div>
</div>
<script src="../../../katex/katex.min.js"></script>
<script>
const el = document.getElementById('m');
katex.render({json.dumps(lesson['soal_tex'])}, el, {{ displayMode: false, throwOnError: false }});
const k = el.querySelector('.katex') || el;
const w = k.getBoundingClientRect().width;
if (w > 810) {{ k.style.display = 'inline-block'; k.style.transform = `scale(${{(810/w).toFixed(3)}})`; }}
window.__READY = true;
</script>
</body>
</html>
"""


def render_thumb_youtube(lesson: dict[str, Any]) -> str:
    num = lesson["num"]
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Thumb YouTube Soal #{num}</title>
<meta name="viewport" content="width=1280, height=720">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1280px; height: 720px; overflow: hidden; background: #F3F8F7; font-family: "Inter", system-ui, sans-serif; color: #0F172A; }}
.stage {{
  position: relative; width: 1280px; height: 720px; overflow: hidden;
  background:
    radial-gradient(680px 560px at 24% 35%, rgba(20, 184, 166, 0.22), transparent 68%),
    radial-gradient(620px 520px at 84% 70%, rgba(245, 158, 11, 0.16), transparent 72%),
    linear-gradient(135deg, #F6FBFA 0%, #E7F2F0 100%);
  padding: 58px 66px; display: flex; flex-direction: column; justify-content: space-between;
}}
.dots {{
  position: absolute; inset: 0;
  background-image: radial-gradient(rgba(13, 148, 136, 0.20) 2px, transparent 2px);
  background-size: 40px 40px; opacity: 0.65;
}}
.left {{ position: relative; z-index: 10; max-width: 790px; }}
.pill {{
  display: inline-block; padding: 10px 24px; border-radius: 12px;
  background: #CCFBF1; border: 2.5px solid rgba(13, 148, 136, 0.60);
  color: #0F766E; font-size: 24px; font-weight: 900; letter-spacing: 0.08em;
}}
.headline {{
  margin-top: 22px; font-size: 74px; font-weight: 900; line-height: 1.03; letter-spacing: -0.03em; color: #0F172A;
}}
.subline {{ margin-top: 14px; font-size: 32px; font-weight: 700; color: #D97706; }}
.card {{
  position: relative; z-index: 10; margin-top: 28px; display: inline-flex; align-items: center; gap: 24px;
  padding: 28px 38px; border-radius: 26px;
  background: linear-gradient(180deg, #FFFFFF 0%, #F8FCFB 100%);
  border: 3px solid rgba(13, 148, 136, 0.45);
  box-shadow: 0 22px 54px rgba(15, 23, 42, 0.14);
  max-width: 810px;
}}
.card-num {{
  padding: 12px 20px; border-radius: 14px; background: #D97706; color: #FFFFFF;
  font-size: 28px; font-weight: 900; flex-shrink: 0;
}}
.math {{ font-size: 46px; color: #0F172A; }}
.presenter {{
  position: absolute; right: 36px; bottom: -20px; width: 390px; height: 580px; object-fit: contain; z-index: 8;
  filter: drop-shadow(0 18px 36px rgba(15, 23, 42, 0.25));
}}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1280" data-height="720" data-duration="1" class="stage">
  <div class="dots"></div>
  <div class="left">
    <div class="pill">B. MERASIONALKAN AKAR · BAB 2</div>
    <div class="headline">{html.escape(lesson['thumb_hook'])}</div>
    <div class="subline">{html.escape(lesson['thumb_sub'])}</div>
    <div class="card">
      <div class="card-num">#{num}</div>
      <div class="math" id="m"></div>
    </div>
  </div>
  <img class="presenter" src="../../../assets/presenter-azzam.png" alt="Presenter">
</div>
<script src="../../../katex/katex.min.js"></script>
<script>
const el = document.getElementById('m');
katex.render({json.dumps(lesson['soal_tex'])}, el, {{ displayMode: false, throwOnError: false }});
const k = el.querySelector('.katex') || el;
const w = k.getBoundingClientRect().width;
if (w > 600) {{ k.style.display = 'inline-block'; k.style.transform = `scale(${{(600/w).toFixed(3)}})`; }}
window.__READY = true;
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["prepare", "build"], required=True)
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for lesson in LESSONS:
        ldir = CHAPTER_DIR / lesson["slug"]
        adir = ldir / "audio"
        adir.mkdir(parents=True, exist_ok=True)
        if args.stage == "prepare":
            (adir / "vo.txt").write_text("\n".join(lesson["vo_lines"]) + "\n", encoding="utf-8")
            (OUT_DIR / f"{lesson['out_name']}.txt").write_text(build_metadata(lesson), encoding="utf-8")
            print(f"[prepare] #{lesson['num']} -> {ldir.relative_to(ROOT)}")
        else:
            lines_data = json.loads((adir / "vo.lines.json").read_text(encoding="utf-8"))
            words_data = json.loads((adir / "vo.words.json").read_text(encoding="utf-8"))
            (ldir / "index.html").write_text(render_index_html(lesson, lines_data, words_data), encoding="utf-8")
            (ldir / "thumb-vertical.html").write_text(render_thumb_vertical(lesson), encoding="utf-8")
            (ldir / "thumb-youtube.html").write_text(render_thumb_youtube(lesson), encoding="utf-8")
            print(f"[build]   #{lesson['num']} -> index.html + thumbs (dur={lines_data[-1]['end'] + 1.15:.2f}s)")


if __name__ == "__main__":
    main()
