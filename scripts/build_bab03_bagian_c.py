#!/usr/bin/env python3
"""Scaffold, normalize & SEO metadata generator for Bab 3 Bagian C (Pertidaksamaan & Fungsi Logaritma) + Contoh Soal 18-24."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_DIR = ROOT / "chapters" / "bab-03-logaritma"
OUT_DIR = ROOT / "out" / "bab-03-logaritma"

INDEX_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="../pertidaksamaan-log.css">
</head>
<body>
<div id="main" data-width="1080" data-height="1920"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../pertidaksamaan-log.js"></script>
</body>
</html>
"""

THUMB_V_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title} — Thumbnail Vertical</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="../pertidaksamaan-log.css">
</head>
<body>
<div id="main" class="thumbnail" data-width="1080" data-height="1920"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../pertidaksamaan-log.js"></script>
</body>
</html>
"""

THUMB_W_HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title} — Thumbnail YouTube</title>
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<link rel="stylesheet" href="../pertidaksamaan-log.css">
</head>
<body>
<div id="main" class="thumbnail wide" data-width="1280" data-height="720"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../pertidaksamaan-log.js"></script>
</body>
</html>
"""

LESSONS: list[dict] = [
    # ------------------------------------------------------------------
    # 03-pertidaksamaan-dan-fungsi-logaritma (Materi C, hlm. 53-54)
    # ------------------------------------------------------------------
    {
        "slug": "03-pertidaksamaan-dan-fungsi-logaritma",
        "mode": "materi",
        "seriesBadgeLeft": "BAB 3",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "KURVA & ATURAN",
        "accent": "#74D4B0",
        "thumbChip": "MATERI BAB 3",
        "thumbSubchip": "FUNGSI & PERTIDAKSAMAAN",
        "thumbTitle": "Kapan Tanda Log Dibalik?",
        "thumbSubtitle": "Pahami lewat grafik, langsung hafal tanpa nebak!",
        "thumbPill": "CEK BASISNYA",
        "thumbCallout": "Basis pecahan bikin kurva turun & tanda berbalik!",
        "thumbMath": [
            r"\log_2 x \ge \log_2 8",
            r"\log_{\frac12} x \ge \log_{\frac12} 8",
        ],
        "thumbCta": "Lihat kurva & irisan syaratnya",
        "title": "Pertidaksamaan dan Fungsi Logaritma",
        "beats": [
            {
                "kicker": "PEMBUKA",
                "modePill": "CEK BASISNYA",
                "accent": "#74D4B0",
                "title": "Kapan tanda pertidaksamaan dibalik?",
                "subtitle": "Jawabannya nggak perlu dihafal kaku, lihat aja grafiknya.",
                "heroQuestion": True,
                "rows": [
                    {"tex": r"\log_2 x \ge \log_2 8", "lead": True},
                    {"tex": r"\log_{\frac12} x \ge \log_{\frac12} 8"},
                ],
                "note": "Dua soal kelihatan kembar, tapi arah tanda akhirnya berlawanan!",
                "voice": "Di pertidaksamaan logaritma, masalah paling klasik itu satu: kapan tandanya tetap, dan kapan harus dibalik? Santai, jangan dihafal kayak password Wi-Fi. Kalau kamu lihat grafiknya sekali aja, auto nempel di kepala.",
            },
            {
                "kicker": "GRAFIK FUNGSI",
                "modePill": "KURVA LOG",
                "accent": "#74D4B0",
                "title": "Dua wajah kurva fungsi logaritma",
                "subtitle": "Bentuk dasar y = logₐ x dengan a > 0, a ≠ 1, dan x > 0.",
                "compact": True,
                "logGraph": {"title": "Bandingkan arah kurva"},
                "note": "Koreksi cetak hlm. 54: kurva menurun memakai syarat 0 < a < 1 (bukan a > 1).",
                "voice": "Nih lihat dua kurva ini. Saat basisnya lebih dari satu kayak dua, kurvanya naik terus ke kanan. Sebaliknya, saat basisnya pecahan antara nol dan satu kayak setengah, kurvanya malah meluncur turun. Catatan kecil, di buku label kurva turun salah cetak jadi lebih dari satu, yang benar antara nol dan satu ya.",
            },
            {
                "kicker": "5 SIFAT KURVA",
                "modePill": "FUNGSI & INVERS",
                "accent": "#7FB8F6",
                "title": "Ciri wajib grafik logaritma",
                "subtitle": "Paling sering muncul di soal teori dan pilihan ganda.",
                "compact": True,
                "rules": [
                    {"badge": "1", "title": "Selalu di kanan sumbu-y", "desc": "Karena domainnya x > 0.", "tex": r"x > 0"},
                    {"badge": "2", "title": "Memotong sumbu-x di (1, 0)", "desc": "Log basis apa pun dari 1 adalah 0.", "tex": r"\log_a 1 = 0"},
                    {"badge": "3", "title": "Asimtot tegak x = 0", "desc": "Kurva makin mepet tapi tak pernah menyentuh.", "tex": r"x = 0"},
                    {"badge": "4", "title": "Monoton naik vs turun", "desc": "Naik untuk a > 1, turun untuk 0 < a < 1.", "tex": r"a > 1"},
                    {"badge": "5", "title": "Invers fungsi eksponen", "desc": "Kebalikan langsung dari pangkat.", "tex": r"f^{-1}(x)=a^x"},
                ],
                "voice": "Lima sifat wajib grafik logaritma: selalu di kanan sumbu ye, memotong sumbu eks di satu koma nol, punya asimtot tegak eks sama dengan nol, naik kalau basis lebih dari satu dan turun kalau pecahan, serta jadi invers dari fungsi eksponen.",
            },
            {
                "kicker": "ATURAN PERTIDAKSAMAAN",
                "modePill": "TETAP VS BALIK",
                "accent": "#F4B860",
                "title": "Intinya cuma lihat besar basisnya!",
                "subtitle": "Arah tanda mengikuti arah kurva naik atau turun.",
                "compareCards": [
                    {
                        "kind": "keep",
                        "badge": "a > 1 · Tetap",
                        "title": "Kurva Naik",
                        "tex": r"\log_a f \ge \log_a g \Rightarrow f \ge g",
                        "note": "Berlaku juga untuk ≤, >, dan <. Arah tanda tidak berubah.",
                    },
                    {
                        "kind": "flip",
                        "badge": "0 < a < 1 · Balik",
                        "title": "Kurva Turun",
                        "tex": r"\log_a f \ge \log_a g \Rightarrow f \le g",
                        "note": "Hati-hati! Tanda ≥ dibalik jadi ≤, dan > dibalik jadi <.",
                    },
                ],
                "note": "Koreksi cetak hlm. 53: simbol rusak pada buku berarti tanda ≤.",
                "voice": "Dari grafik tadi langsung keluar aturan pertidaksamaan. Kalau basis lebih dari satu, kurvanya naik, jadi tanda tetap! Kalau basisnya pecahan antara nol dan satu, kurvanya turun, jadi tanda wajib dibalik. Sesimpel itu.",
            },
            {
                "kicker": "CONTOH KILAT",
                "modePill": "BANDINGKAN",
                "accent": "#B7A6F6",
                "title": "Lihat bedanya di dua contoh ini",
                "subtitle": "Bandingkan hasil akhir basis 2 dengan basis ½.",
                "rows": [
                    {"label": "a = 2", "tex": r"\log_2(x-1) \ge 2 \;\Rightarrow\; x-1 \ge 4 \;\Rightarrow\; x \ge 5", "lead": True},
                    {"label": "a = ½", "tex": r"\log_{\frac12}(x-1) \ge 2 \;\Rightarrow\; x-1 \le \frac14 \;\Rightarrow\; 1 < x \le \frac54"},
                ],
                "note": "Pada contoh kedua, batas bawah x > 1 muncul dari syarat numerus x − 1 > 0.",
                "voice": "Nih bedanya langsung kelihatan. Kalau basis dua, eks kurang satu tetap lebih besar atau sama dengan empat, jadi eks lebih dari atau sama dengan lima. Tapi kalau basis setengah, tandanya berbalik jadi kurang dari atau sama dengan seperempat, lalu dikunci batas syarat eks lebih dari satu.",
            },
            {
                "kicker": "ATURAN EMAS",
                "modePill": "WAJIB IRISAN",
                "accent": "#F08A7E",
                "title": "Hasil akhir = irisan dengan syarat log!",
                "subtitle": "Hampir semua jebakan pilihan ganda berasal dari lupa mengiris.",
                "rows": [
                    {"tex": r"\text{HP Akhir} = \text{Solusi Soal} \;\cap\; \text{Syarat Log}", "lead": True},
                    {"label": "Syarat", "tex": r"f(x) > 0,\quad g(x) > 0,\quad a > 0,\; a \neq 1"},
                ],
                "trap": {
                    "title": "Kesalahan Paling Sering!",
                    "text": "Dapat interval dari pemfaktoran lalu langsung memilih opsi tanpa mengiris syarat numerus > 0.",
                },
                "voice": "Dan ini aturan emas yang nggak boleh ditawar: jawaban akhir selalu irisan antara hasil pertidaksamaan dan syarat logaritma. Numerus wajib positif, basis kalau berupa variabel wajib positif dan bukan satu. Lupa mengiris? Auto kena jebakan opsi.",
            },
            {
                "kicker": "DEMO IRISAN",
                "modePill": "3 TRACK",
                "accent": "#74D4B0",
                "title": "Begini cara mengiris di garis bilangan",
                "subtitle": "Contoh dari log½(x² − 3) > 0 (akan dibahas tuntas di soal 19).",
                "compact": True,
                "intersectionLine": {
                    "title": "Contoh irisan 3 jalur",
                    "resultTex": r"-2 < x < -\sqrt{3} \text{ atau } \sqrt{3} < x < 2",
                    "range": [-2.7, 2.7],
                    "guides": [{"at": -2}, {"at": -1.73}, {"at": 1.73}, {"at": 2}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -2, "to": 2}],
                            "points": [
                                {"at": -2, "label": "-2", "filled": False},
                                {"at": 2, "label": "2", "filled": False},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": -2.6, "to": -1.73}, {"from": 1.73, "to": 2.6}],
                            "points": [
                                {"at": -1.73, "label": "-√3", "filled": False},
                                {"at": 1.73, "label": "√3", "filled": False},
                            ],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": -2, "to": -1.73}, {"from": 1.73, "to": 2}],
                            "points": [
                                {"at": -2, "label": "-2", "filled": False},
                                {"at": -1.73, "label": "-√3", "filled": False},
                                {"at": 1.73, "label": "√3", "filled": False},
                                {"at": 2, "label": "2", "filled": False},
                            ],
                        },
                    ],
                },
                "note": "Daerah yang diarsir di kedua jalur atas itulah himpunan penyelesaian akhirnya.",
                "voice": "Lihat tiga jalur garis bilangan ini. Jalur pertama hasil pertidaksamaan antara minus dua dan dua. Jalur kedua syarat numerus di luar minus akar tiga sampai akar tiga. Bagian yang kena dua-duanya langsung turun jadi irisan akhir di jalur hijau paling bawah. Enak banget dilihat!",
            },
            {
                "kicker": "CHECKLIST 3 LANGKAH",
                "modePill": "ANTI-SALAH",
                "accent": "#F4B860",
                "title": "Urutan kerja biar anti-kecele",
                "subtitle": "Pakai resep yang sama untuk semua soal 18 sampai 24.",
                "rules": [
                    {"badge": "1", "title": "Cek basisnya dulu", "desc": "Lebih dari 1 tetap, pecahan 0 < a < 1 balik tanda.", "tex": r"a > 1 \;\text{vs}\; \frac{1}{n}"},
                    {"badge": "2", "title": "Selesaikan pertidaksamaan", "desc": "Hati-hati uji tanda + / − / + pada bentuk kuadrat & pecahan.", "tex": r"+\mid -\mid +"},
                    {"badge": "3", "title": "Iris dengan syarat log", "desc": "Numerus > 0, basis > 0 & ≠ 1, penyebut ≠ 0.", "tex": r"S_1 \cap S_2"},
                ],
                "voice": "Catat tiga langkah sakti ini: pertama cek basis biar arah tanda aman, kedua selesaikan pertidaksamaan dan uji tandanya, ketiga wajib iris dengan syarat logaritma. Mau soal sepanjang apa pun, resepnya tetap ini.",
            },
            {
                "kicker": "PENUTUP",
                "modePill": "SIAP LATIHAN",
                "accent": "#74D4B0",
                "title": "Paham kurva, bebas jebakan!",
                "subtitle": "Yuk lanjut hajar Contoh Soal nomor 18 sampai 24.",
                "answerBanner": {"label": "Rumus Inti", "tex": r"a>1:\text{ tetap},\;\; 0<a<1:\text{ balik}"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Ingat kurva naik (tetap) vs turun (balik), lalu selalu kunci jawaban lewat irisan syarat domain!",
                },
                "voice": "Gampang banget kan? Ingat kurva naik berarti tetap, kurva turun berarti balik, dan wajib iris syarat domain di akhir. Yuk langsung gas ke contoh soal delapan belas sampai dua puluh empat!",
            },
        ],
        "seo": {
            "titles": [
                "Pertidaksamaan & Fungsi Logaritma: Kapan Tanda Dibalik? | TKA SMA",
                "Grafik Fungsi Logaritma & Irisan Syarat Domain | Bekal UTBK-SNBT",
                "Belajar Pertidaksamaan Logaritma dari Kurva | TKA Matematika",
            ],
            "desc_intro": (
                "Kapan tanda pertidaksamaan logaritma tetap dan kapan harus dibalik? "
                "Di materi persiapan TKA SMA ini kita pahami langsung dari grafik fungsi logaritma "
                "(a > 1 naik vs 0 < a < 1 turun), sifat asimtot dan invers, plus metode garis bilangan "
                "3 jalur untuk bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Membaca grafik fungsi logaritma, menentukan arah tanda pertidaksamaan berdasarkan basis, dan mencari irisan domain numerus.",
            "source": "Bab 3 Logaritma, bagian C. Pertidaksamaan dan Fungsi Logaritma, hlm. 53–54. (Catatan: koreksi label kurva turun hlm. 54 dari a > 1 menjadi 0 < a < 1 dan simbol ≤ hlm. 53.)",
            "tags": "pertidaksamaan logaritma, fungsi logaritma, grafik logaritma, syarat numerus, materi TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Jangan hafal kaku kapan tanda log dibalik! Lihat kurva naik vs turun di video ini, auto nempel. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Kapan tanda pertidaksamaan dibalik?",
                "Grafik fungsi logaritma (koreksi label buku)",
                "Lima sifat grafik & invers",
                "Aturan tetap vs balik tanda",
                "Contoh perbandingan basis 2 vs 1/2",
                "Aturan emas irisan syarat",
                "Demo garis bilangan 3 jalur",
                "Checklist 3 langkah anti-salah",
                "Penutup dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-18 (hlm. 54-55) — fix book typo x+5 -> x+3
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-18",
        "mode": "soal",
        "number": 18,
        "seriesBadgeLeft": "SOAL 18",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "a = 2 · TETAP",
        "accent": "#74D4B0",
        "thumbChip": "CONTOH SOAL 18",
        "thumbSubchip": "BASIS > 1",
        "thumbTitle": "Jangan Lupa Iris Domain!",
        "thumbSubtitle": "Basis 2 bikin tanda tetap, tapi x ≤ −5 wajib gugur.",
        "thumbPill": "IRISAN DOMAIN",
        "thumbCallout": "Mana interval x yang beneran lolos?",
        "thumbMath": [r"\log_2(x-3)+\log_2(x+3)\ge 4"],
        "thumbCta": "Tebak opsinya dulu, baru simak",
        "title": "Contoh Soal 18 · Pertidaksamaan Logaritma",
        "miniSoal": r"\log_2(x-3)+\log_2(x+3)\ge 4",
        "question": [r"\log_2(x-3)+\log_2(x+3)\ge 4"],
        "options": [
            r"x \ge 5",
            r"x \ge 3",
            r"-3 < x < 3",
            r"-3 < x \le 5",
            r"3 \le x < 5",
        ],
        "answer": "A",
        "beats": [
            {
                "kicker": "SOAL 18 · HLM 54–55",
                "title": "Basis 2, tanda tetap — hati-hati syarat!",
                "subtitle": "Gabungkan dua log jadi satu, lalu iris dengan syarat awal.",
                "prompt": "Penyelesaian dari pertidaksamaan logaritma ini adalah…",
                "voice": "Soal delapan belas! Pemanasan yang enak banget buat pertidaksamaan logaritma. Basisnya dua, jadi tanda aman tetap. Yang penting nanti jangan lupa syarat domain di akhir!",
            },
            {
                "kicker": "LANGKAH 1 · GABUNG LOG",
                "title": "Tambah jadi kali, lalu lepas log",
                "subtitle": "Karena basis 2 > 1, tanda ≥ tidak dibalik.",
                "rows": [
                    {"tex": r"\log_2\bigl((x-3)(x+3)\bigr) \ge 4", "lead": True},
                    {"tex": r"x^2 - 9 \ge 2^4 = 16"},
                ],
                "note": "Selisih kuadrat: (x − 3)(x + 3) = x² − 9.",
                "voice": "Ubah penjumlahan log jadi perkalian di dalam satu log. Karena basisnya dua alias lebih dari satu, lepas lognya tanpa membalik tanda. Dapat eks kuadrat kurang sembilan lebih dari atau sama dengan enam belas.",
            },
            {
                "kicker": "LANGKAH 2 · FAKTORKAN",
                "title": "Cari daerah positif dari (x − 5)(x + 5) ≥ 0",
                "subtitle": "Uji tanda: + | − | + dengan batas tertutup.",
                "rows": [
                    {"tex": r"x^2 - 25 \ge 0 \;\Rightarrow\; (x-5)(x+5) \ge 0", "lead": True},
                    {"tex": r"x \le -5 \;\;\text{atau}\;\; x \ge 5"},
                ],
                "note": "Karena tandanya ≥, bulatan di -5 dan 5 penuh (ikut).",
                "voice": "Pindah enam belas ke kiri jadi eks kuadrat kurang dua puluh lima. Faktorkan jadi eks kurang lima kali eks tambah lima. Karena tandanya lebih dari atau sama dengan nol, ambil daerah luar: kurang dari sama dengan minus lima, atau lebih dari sama dengan lima.",
            },
            {
                "kicker": "LANGKAH 3 · IRIS SYARAT",
                "title": "Iris dengan syarat awal x > 3!",
                "subtitle": "Dari x − 3 > 0 (x > 3) dan x + 3 > 0 (x > −3).",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"x \ge 5",
                    "range": [-6.5, 6.8],
                    "guides": [{"at": -5}, {"at": 3}, {"at": 5}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -6.3, "to": -5}, {"from": 5, "to": 6.6}],
                            "points": [
                                {"at": -5, "label": "-5", "filled": True},
                                {"at": 5, "label": "5", "filled": True},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 3, "to": 6.6}],
                            "points": [{"at": 3, "label": "3", "filled": False}],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 5, "to": 6.6}],
                            "points": [{"at": 5, "label": "5", "filled": True}],
                        },
                    ],
                },
                "note": "Koreksi cetak hlm. 55: syarat kedua berasal dari x + 3 > 0 (bukan x + 5 > 0).",
                "voice": "Cek syarat numerus: eks kurang tiga positif artinya eks lebih dari tiga, dan eks tambah tiga positif artinya eks lebih dari minus tiga. Catatan kecil, buku sempat salah tulis jadi eks tambah lima. Irisan keduanya tetap eks lebih dari tiga, lalu iris lagi dengan daerah luar tadi: cuma tersisa eks lebih dari atau sama dengan lima!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Solusi akhirnya x ≥ 5!",
                "subtitle": "Sisi negatif gugur oleh syarat domain.",
                "answerBanner": {"label": "Jawaban A", "tex": r"x \ge 5"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Ambil syarat numerus paling ketat dulu (x > 3), langsung coret semua kandidat di kirinya!",
                },
                "voice": "Jawabannya eks lebih dari atau sama dengan lima, opsi A! Trik kilatnya: dari beberapa syarat numerus, langsung ambil batas paling ketat biar proses irisannya super cepat.",
            },
        ],
        "seo": {
            "titles": [
                "Pertidaksamaan Logaritma Basis 2 & Irisan Domain | TKA SMA #18",
                "Contoh Soal 18: Gabung Log dan Saring Syarat Numerus | UTBK-SNBT",
                "Latihan Pertidaksamaan Logaritma x ≥ 5 #18 | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal pertidaksamaan logaritma basis 2 untuk persiapan TKA SMA. "
                "Fokus pada sifat penjumlahan log, pemfaktoran kuadrat, dan irisan syarat numerus "
                "x > 3 sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Sifat penjumlahan logaritma, aturan basis > 1 (tanda tetap), pertidaksamaan kuadrat, dan irisan domain di garis bilangan.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 18, hlm. 54–55. (Catatan: koreksi typo syarat buku x + 5 > 0 menjadi x + 3 > 0.)",
            "tags": "pertidaksamaan logaritma, irisan garis bilangan, syarat numerus logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Sisi kiri x ≤ −5 auto gugur saat diiris syarat domain x > 3! Simak langkah rapi soal #18. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 18",
                "Gabung log dan lepas pangkat",
                "Faktorkan pertidaksamaan kuadrat",
                "Irisan garis bilangan & catatan typo buku",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-19 (hlm. 55)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-19",
        "mode": "soal",
        "number": 19,
        "seriesBadgeLeft": "SOAL 19",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "a = ½ · DIBALIK",
        "accent": "#F4B860",
        "thumbChip": "CONTOH SOAL 19",
        "thumbSubchip": "BASIS PECAHAN",
        "thumbTitle": "Balik Tanda + Iris Domain!",
        "thumbSubtitle": "Awas ketipu opsi B gara-gara lupa syarat x² − 3 > 0.",
        "thumbPill": "JEBAKAN KLASIK",
        "thumbCallout": "Kenapa ada lubang di tengah interval?",
        "thumbMath": [r"\log_{\frac12}(x^2-3) > 0"],
        "thumbCta": "Cek irisan 3 jalurnya",
        "title": "Contoh Soal 19 · Pertidaksamaan Logaritma",
        "miniSoal": r"\log_{\frac12}(x^2-3) > 0",
        "question": [r"\log_{\frac12}(x^2-3) > 0"],
        "options": [
            r"-\sqrt{3} < x < \sqrt{3}",
            r"-2 < x < 2",
            r"-2 < x < -\sqrt{3}\text{ atau }\sqrt{3} < x < 2",
            r"x \ge 2\text{ atau }x \le -2",
            r"x > 2\text{ atau }x < \sqrt{3}",
        ],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 19 · HLM 55",
                "title": "Basis setengah: tanda wajib dibalik!",
                "subtitle": "Ini soal paling ikonik buat menguji refleksmu.",
                "prompt": "Nilai-nilai x yang memenuhi pertidaksamaan ini adalah…",
                "voice": "Soal sembilan belas! Basisnya setengah, artinya lampu kuning nyala: tanda wajib dibalik! Dan di tengah nanti ada bolongan gara-gara syarat numerus.",
            },
            {
                "kicker": "LANGKAH 1 · BALIK TANDA",
                "title": "Tanda > berubah jadi < !",
                "subtitle": "Karena 0 < ½ < 1, kurva logaritmanya turun.",
                "rows": [
                    {"tex": r"x^2 - 3 < \left(\frac12\right)^0 = 1", "lead": True},
                    {"tex": r"x^2 - 4 < 0 \;\Rightarrow\; (x-2)(x+2) < 0"},
                    {"tex": r"-2 < x < 2"},
                ],
                "note": "Berapa pun basis valid dipangkatkan 0 selalu sama dengan 1.",
                "voice": "Balik tanda lebih besar menjadi lebih kecil, lalu tulis setengah pangkat nol sama dengan satu. Pindah ke kiri jadi eks kuadrat kurang empat lebih kecil dari nol, artinya daerah antara minus dua dan dua.",
            },
            {
                "kicker": "LANGKAH 2 · SYARAT NUMERUS",
                "title": "Numerus wajib positif: x² − 3 > 0",
                "subtitle": "Jangan berhenti di −2 < x < 2!",
                "rows": [
                    {"tex": r"x^2 - 3 > 0", "lead": True},
                    {"tex": r"(x - \sqrt{3})(x + \sqrt{3}) > 0"},
                    {"tex": r"x < -\sqrt{3} \;\;\text{atau}\;\; x > \sqrt{3}"},
                ],
                "note": "Akar 3 kira-kira 1,73 — masih di dalam rentang (-2, 2).",
                "voice": "Sekarang syarat numerus: eks kuadrat kurang tiga harus lebih dari nol. Faktorkan dengan akar tiga, ambil daerah luar: kurang dari minus akar tiga atau lebih dari akar tiga. Ingat, akar tiga itu sekitar satu koma tujuh tiga.",
            },
            {
                "kicker": "LANGKAH 3 · IRISAN 3 JALUR",
                "title": "Bagian tengah bolong oleh syarat!",
                "subtitle": "Irisan menghasilkan dua potongan interval terpisah.",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"-2<x<-\sqrt{3}\text{ atau }\sqrt{3}<x<2",
                    "range": [-2.7, 2.7],
                    "guides": [{"at": -2}, {"at": -1.73}, {"at": 1.73}, {"at": 2}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -2, "to": 2}],
                            "points": [
                                {"at": -2, "label": "-2", "filled": False},
                                {"at": 2, "label": "2", "filled": False},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": -2.6, "to": -1.73}, {"from": 1.73, "to": 2.6}],
                            "points": [
                                {"at": -1.73, "label": "-√3", "filled": False},
                                {"at": 1.73, "label": "√3", "filled": False},
                            ],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": -2, "to": -1.73}, {"from": 1.73, "to": 2}],
                            "points": [
                                {"at": -2, "label": "-2", "filled": False},
                                {"at": -1.73, "label": "-√3", "filled": False},
                                {"at": 1.73, "label": "√3", "filled": False},
                                {"at": 2, "label": "2", "filled": False},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Jangan Klik Opsi B!",
                    "text": "Opsi B (−2 < x < 2) memasukkan x = 0 yang bikin numerus jadi −3 (negatif!).",
                },
                "voice": "Iris kedua jalur! Lihat opsi B minus dua sampai dua itu jebakan karena nol masuk di sana dan bikin isi log jadi minus tiga. Jadi hasil sahnya terpotong dua sayap: minus dua sampai minus akar tiga, atau akar tiga sampai dua.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Dua interval simetris: opsi C!",
                "subtitle": "Cek cepat: x = 0 memang bikin numerus negatif.",
                "answerBanner": {"label": "Jawaban C", "tex": r"-2<x<-\sqrt{3}\text{ atau }\sqrt{3}<x<2"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Pada 0 < a < 1 dan logₐ f(x) > 0, langsung gabung jadi satu baris: 0 < f(x) < 1!",
                },
                "voice": "Jawabannya C! Trik kilatnya keren banget: kalau basis pecahan dan log lebih dari nol, langsung aja apit numerusnya di antara nol dan satu! Nol kurang dari eks kuadrat kurang tiga kurang dari satu. Super ngebut!",
            },
        ],
        "seo": {
            "titles": [
                "Basis 1/2: Balik Tanda & Iris Syarat Log | TKA SMA #19",
                "Trik Cepat Numerus 0 Sampai 1 di log½(x²−3) | UTBK-SNBT #19",
                "Jebakan Pertidaksamaan Logaritma Basis Pecahan #19 | TKA",
            ],
            "desc_intro": (
                "Latihan soal pertidaksamaan logaritma basis pecahan 1/2 untuk persiapan TKA SMA. "
                "Belajar membalik arah tanda, mengiris syarat numerus x² − 3 > 0, dan memakai "
                "shortcut 0 < f(x) < 1 sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Aturan basis 0 < a < 1 (tanda dibalik), pertidaksamaan kuadrat bentuk akar, dan irisan 3 jalur di garis bilangan.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 19, hlm. 55.",
            "tags": "logaritma basis setengah, pertidaksamaan logaritma, tanda dibalik, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Jangan klik B! Nol masuk di sana dan bikin numerus jadi negatif. Cek trik 0 < f(x) < 1 di soal #19! #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 19",
                "Balik tanda karena basis 1/2",
                "Syarat numerus x² − 3 > 0",
                "Irisan 3 jalur & jebakan opsi B",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-20 (hlm. 55-56)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-20",
        "mode": "soal",
        "number": 20,
        "seriesBadgeLeft": "SOAL 20",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "BASIS 10 · TETAP",
        "accent": "#7FB8F6",
        "thumbChip": "CONTOH SOAL 20",
        "thumbSubchip": "SOLUSI SMART",
        "thumbTitle": "Selesai 3 Detik dari Syarat!",
        "thumbSubtitle": "Cuma syarat x > 0 langsung eliminasi 4 opsi lain.",
        "thumbPill": "SOLUSI SMART",
        "thumbCallout": "Lihat opsi mana yang seluruhnya positif!",
        "thumbMath": [r"2\log x \le \log(2x+5) + 2\log 2"],
        "thumbCta": "Pembahasan lengkap + trik kilat",
        "title": "Contoh Soal 20 · Pertidaksamaan Logaritma",
        "miniSoal": r"2\log x \le \log(2x+5) + 2\log 2",
        "question": [r"2\log x \le \log(2x+5) + 2\log 2"],
        "options": [
            r"-\frac52 < x \le 10",
            r"-2 \le x \le 10",
            r"0 < x \le 10",
            r"-2 < x < 0",
            r"-\frac52 \le x < 0",
        ],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 20 · HLM 55–56",
                "title": "Tanpa tulis basis artinya basis 10!",
                "subtitle": "Ada cara normal yang rapi, dan ada Solusi Smart 3 detik.",
                "prompt": "Nilai x yang memenuhi pertidaksamaan ini adalah…",
                "voice": "Soal dua puluh! Kalau logaritma nggak nulis basis, artinya basis sepuluh alias tanda tetap. Kita bahas cara lengkapnya dulu, terus di akhir aku kasih liat trik tiga detiknya!",
            },
            {
                "kicker": "LANGKAH 1 · GABUNG LOG",
                "title": "Naikkan koefisien 2 jadi pangkat",
                "subtitle": "Satukan ruas kanan menjadi satu logaritma.",
                "rows": [
                    {"tex": r"\log(x^2) \le \log(2x+5) + \log(2^2)", "lead": True},
                    {"tex": r"\log(x^2) \le \log\bigl(4(2x+5)\bigr)"},
                    {"tex": r"x^2 \le 8x + 20"},
                ],
                "note": "Karena basis 10 > 1, tanda ≤ tetap.",
                "voice": "Naikkan angka dua ke pangkat masing-masing: eks kuadrat dan dua kuadrat alias empat. Gabung penjumlahan log di kanan jadi perkalian. Lepas lognya karena basis sepuluh lebih dari satu, dapat eks kuadrat kurang dari sama dengan delapan eks tambah dua puluh.",
            },
            {
                "kicker": "LANGKAH 2 · FAKTORKAN",
                "title": "Cari daerah negatif di antara akar",
                "subtitle": "Bentuk (x − 10)(x + 2) ≤ 0.",
                "rows": [
                    {"tex": r"x^2 - 8x - 20 \le 0", "lead": True},
                    {"tex": r"(x - 10)(x + 2) \le 0"},
                    {"tex": r"-2 \le x \le 10"},
                ],
                "note": "Awas, ini belum final — masih harus diiris syarat awal!",
                "voice": "Pindah semua ke kiri lalu faktorkan jadi eks kurang sepuluh kali eks tambah dua. Karena tandanya kurang dari sama dengan nol, ambil daerah tengah: dari minus dua sampai sepuluh.",
            },
            {
                "kicker": "LANGKAH 3 · IRIS SYARAT",
                "title": "Kunci dengan syarat awal x > 0!",
                "subtitle": "Dari x > 0 dan 2x + 5 > 0 (x > −5/2), paling ketat x > 0.",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"0 < x \le 10",
                    "range": [-3.2, 11.2],
                    "guides": [{"at": -2}, {"at": 0}, {"at": 10}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -2, "to": 10}],
                            "points": [
                                {"at": -2, "label": "-2", "filled": True},
                                {"at": 10, "label": "10", "filled": True},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 0, "to": 11.0}],
                            "points": [{"at": 0, "label": "0", "filled": False}],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 0, "to": 10}],
                            "points": [
                                {"at": 0, "label": "0", "filled": False},
                                {"at": 10, "label": "10", "filled": True},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Awas Ketipu Opsi B!",
                    "text": "Opsi B (−2 ≤ x ≤ 10) lupa syarat x > 0 dari suku 2 log x.",
                },
                "voice": "Iris dengan syarat numerus paling ketat, yaitu eks lebih dari nol. Hati-hati, nolnya bulat kosong karena tidak ikut! Semua angka negatif terpotong bersih, tinggal nol kurang dari eks kurang dari sama dengan sepuluh.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Bonus Solusi Smart 3 detik!",
                "subtitle": "Trik eliminasi super cepat untuk soal pilihan ganda.",
                "answerBanner": {"label": "Jawaban C", "tex": r"0 < x \le 10"},
                "tip": {
                    "label": "SOLUSI SMART",
                    "text": "Dari syarat x > 0 saja, langsung coret opsi A, B, D, E yang memuat angka negatif. Sisa C!",
                },
                "voice": "Jawabannya C! Nah, ini Solusi Smart tiga detik: dari soal awal aja kelihatan ada log eks, jadi eks wajib positif. Cek semua opsi: cuma C yang seratus persen positif! Hemat banget buat ujian.",
            },
        ],
        "seo": {
            "titles": [
                "Trik 3 Detik Eliminasi Opsi Logaritma | TKA SMA #20",
                "Pertidaksamaan Logaritma Basis 10 dan Syarat x Positif #20 | UTBK-SNBT",
                "Solusi Smart Soal 2 log x ≤ log(2x+5) + 2 log 2 | TKA",
            ],
            "desc_intro": (
                "Latihan soal pertidaksamaan logaritma basis 10 untuk persiapan TKA SMA. "
                "Pelajari pengerjaan aljabar lengkapnya sekaligus trik eliminasi 3 detik hanya "
                "berbekal syarat domain x > 0 untuk menghemat waktu di Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Sifat koefisien dan penjumlahan log, pertidaksamaan kuadrat, batas terbuka vs tertutup, dan strategi eliminasi opsi lewat syarat domain.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 20, hlm. 55–56.",
            "tags": "pertidaksamaan logaritma basis 10, solusi smart logaritma, eliminasi pilihan ganda, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Cara biasa 1 menit, cara Solusi Smart cuma 3 detik dari syarat x > 0! Cek di soal #20. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 20",
                "Naikkan koefisien & gabung log",
                "Faktorkan kuadrat",
                "Irisan syarat x > 0 & jebakan opsi B",
                "Jawaban akhir dan Solusi Smart 3 detik",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-21 (hlm. 56)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-21",
        "mode": "soal",
        "number": 21,
        "seriesBadgeLeft": "SOAL 21",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "KUADRAT LOG",
        "accent": "#B7A6F6",
        "thumbChip": "CONTOH SOAL 21",
        "thumbSubchip": "PERMISALAN",
        "thumbTitle": "Hati-Hati Batas Nol!",
        "thumbSubtitle": "Pecah log₂(2x) dulu, nanti angka 2 langsung saling habis.",
        "thumbPill": "ANTI-LUPA",
        "thumbCallout": "Bedanya opsi C dan D cuma 1 syarat!",
        "thumbMath": [r"(\log_2 x)^2 + 2\log_2(2x) > 2"],
        "thumbCta": "Jangan sampai ketipu opsi C",
        "title": "Contoh Soal 21 · Pertidaksamaan Logaritma",
        "miniSoal": r"(\log_2 x)^2 + 2\log_2(2x) > 2",
        "question": [r"(\log_2 x)^2 + 2\log_2(2x) > 2"],
        "options": [
            r"\{x \mid 1 < x < 4\}",
            r"\{x \mid \frac14 < x < 1\}",
            r"\{x \mid x < \frac14 \text{ atau } x > 1\}",
            r"\{x \mid 0 < x < \frac14 \text{ atau } x > 1\}",
            r"\{x \mid 0 < x < 1 \text{ atau } x > 4\}",
        ],
        "answer": "D",
        "beats": [
            {
                "kicker": "SOAL 21 · HLM 56",
                "title": "Pecah dulu log₂(2x), jadi super rapi!",
                "subtitle": "Ada angka 2 yang nanti langsung saling menghapus.",
                "prompt": "Himpunan penyelesaian pertidaksamaan ini adalah…",
                "voice": "Soal dua puluh satu! Bentuk kuadrat logaritma ketemu pertidaksamaan. Tenang, jangan langsung bingung sama dua eks di dalam log. Begitu dipecah, angkanya langsung ramah banget!",
            },
            {
                "kicker": "LANGKAH 1 · PECAH LOG₂(2x)",
                "title": "log₂(2x) = 1 + log₂ x",
                "subtitle": "Angka 2 di kiri dan kanan saling coret.",
                "rows": [
                    {"tex": r"(\log_2 x)^2 + 2(1 + \log_2 x) > 2", "lead": True},
                    {"tex": r"(\log_2 x)^2 + 2 + 2\log_2 x > 2"},
                    {"tex": r"(\log_2 x)^2 + 2\log_2 x > 0"},
                ],
                "note": "Jauh lebih ringan setelah konstanta 2 hilang!",
                "voice": "Pecah log dua dari dua eks menjadi satu ditambah log dua eks. Kalikan dua masuk kurung, muncul angka tambah dua di kiri dan dua di kanan. Langsung coret habis!",
            },
            {
                "kicker": "LANGKAH 2 · PERMISALAN",
                "title": "Misalkan p = log₂ x lalu faktorkan",
                "subtitle": "Tanda > berarti ambil daerah luar akar.",
                "rows": [
                    {"label": "Misal p = log₂ x", "tex": r"p(p + 2) > 0", "lead": True},
                    {"tex": r"p < -2 \;\;\text{atau}\;\; p > 0"},
                    {"tex": r"x < 2^{-2} = \frac14 \;\;\text{atau}\;\; x > 2^0 = 1"},
                ],
                "note": "Basis 2 > 1, jadi saat balik ke x arah tanda tetap.",
                "voice": "Misalkan pe sama dengan log dua eks, faktorkan jadi pe kali pe tambah dua lebih dari nol. Ambil daerah luar: pe kurang dari minus dua, atau pe lebih dari nol. Balikin ke eks dengan basis dua: kurang dari seperempat, atau lebih dari satu.",
            },
            {
                "kicker": "LANGKAH 3 · IRIS SYARAT",
                "title": "Kunci sayap kiri dengan x > 0!",
                "subtitle": "Opsi C dan D hampir kembar — beda satu batas nol.",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"0 < x < \frac14 \text{ atau } x > 1",
                    "range": [-0.5, 2.0],
                    "guides": [{"at": 0}, {"at": 0.25}, {"at": 1}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -0.4, "to": 0.25}, {"from": 1, "to": 1.9}],
                            "points": [
                                {"at": 0.25, "label": "1/4", "filled": False},
                                {"at": 1, "label": "1", "filled": False},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 0, "to": 1.9}],
                            "points": [{"at": 0, "label": "0", "filled": False}],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 0, "to": 0.25}, {"from": 1, "to": 1.9}],
                            "points": [
                                {"at": 0, "label": "0", "filled": False},
                                {"at": 0.25, "label": "1/4", "filled": False},
                                {"at": 1, "label": "1", "filled": False},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Jangan Ketipu Opsi C!",
                    "text": "Opsi C menulis x < 1/4 tanpa batas bawah 0 — angka negatif langsung melanggar syarat log!",
                },
                "voice": "Nah, hati-hati di sini! Opsi C dan D kelihatan mirip banget. Bedanya, opsi C lupa mengunci eks harus lebih dari nol. Setelah diiris syarat domain, sayap kiri terpotong jadi nol sampai seperempat.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Himpunan penyelesaiannya: opsi D!",
                "subtitle": "Teliti satu batas nol = poin aman.",
                "answerBanner": {"label": "Jawaban D", "tex": r"0 < x < \frac14 \text{ atau } x > 1"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Kalau hasilmu mengandung 'x < angka positif', otomatis tambah batas '0 <' dari syarat logaritma!",
                },
                "voice": "Jawabannya D! Trik kilatnya gampang banget: tiap kali ketemu eks lebih kecil dari pecahan positif, langsung pasang rem nol di sebelah kiri biar syarat logaritma nggak pernah kelewat.",
            },
        ],
        "seo": {
            "titles": [
                "Pertidaksamaan Kuadrat Logaritma: C vs D Beda 1 Syarat! | TKA #21",
                "Cara Pecah log₂(2x) dan Irisan Domain Positif #21 | UTBK-SNBT",
                "Latihan Himpunan Penyelesaian Kuadrat Logaritma | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan pertidaksamaan kuadrat logaritma untuk persiapan TKA SMA. "
                "Pelajari trik memecah log₂(2x), permisalan p(p + 2) > 0, dan kehati-hatian "
                "mengunci batas bawah 0 < x agar tidak terjebak opsi pengecoh — bekal UTBK-SNBT."
            ),
            "skills": "Sifat perkalian logaritma, permisalan bentuk kuadrat, pertidaksamaan eksponen basis 2, dan pembatasan domain x > 0.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 21, hlm. 56.",
            "tags": "pertidaksamaan kuadrat logaritma, permisalan logaritma, syarat x lebih dari nol, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Opsi C dan D beda tipis banget, cuma satu angka nol! Cek biar nggak kecele di soal #21. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 21",
                "Pecah log₂(2x) dan coret 2",
                "Permisalan p dan faktorkan",
                "Irisan garis bilangan & jebakan opsi C",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-22 (hlm. 57) — fix broken '"' & x != 1 error in book
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-22",
        "mode": "soal",
        "number": 22,
        "seriesBadgeLeft": "SOAL 22",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "PECAHAN · x ≠ 1",
        "accent": "#F08A7E",
        "thumbChip": "CONTOH SOAL 22",
        "thumbSubchip": "KOREKSI PENTING",
        "thumbTitle": "Awas Penyebut Nol x ≠ 1!",
        "thumbSubtitle": "Pecahan logaritma + syarat basis 1/x bikin x = 1 wajib bolong.",
        "thumbPill": "CEK KOREKSI",
        "thumbCallout": "Kenapa angka 1 nggak boleh ikut?",
        "thumbMath": [r"\log_2 x - \log_{\frac1x}\!\left(\frac12\right) \ge 0"],
        "thumbCta": "Simak uji tanda pecahannya",
        "title": "Contoh Soal 22 · Pertidaksamaan Logaritma",
        "miniSoal": r"\log_2 x - \log_{\frac1x}\!\left(\frac12\right) \ge 0",
        "question": [r"\log_2 x - \log_{\frac1x}\!\left(\frac12\right) \ge 0"],
        "options": [
            r"\frac12 \le x < 1",
            r"1 \le x \le 2",
            r"1 < x \le 2",
            r"\frac12 \le x < 1 \text{ atau } x > 2",
            r"\frac12 \le x < 1 \text{ atau } x \ge 2",
        ],
        "answer": "E",
        "beats": [
            {
                "kicker": "SOAL 22 · HLM 57",
                "title": "Pecahan logaritma & koreksi penting!",
                "subtitle": "Ada simbol cetak rusak di buku — kita rapikan sekaligus luruskan x ≠ 1.",
                "prompt": "Nilai-nilai x yang memenuhi pertidaksamaan ini adalah…",
                "note": "Koreksi cetak hlm. 57: simbol rusak \" diganti ≤, dan x = 1 wajib dikeluarkan (x < 1).",
                "voice": "Soal dua puluh dua! Ini soal level mantap. Sekalian info jujur: di buku tanda pertidaksamaannya sempat rusak cetaknya dan masih ngikutin angka satu. Di sini kita rapikan simbolnya dan pakai langkah yang seratus persen benar ya.",
            },
            {
                "kicker": "LANGKAH 1 · SAMAKAN BASIS",
                "title": "Ubah log₁/ₓ(½) jadi 1 / log₂ x",
                "subtitle": "Pangkat −1 di basis dan argumen saling membagi (+1).",
                "rows": [
                    {"tex": r"\log_{\frac1x}\!\left(\frac12\right) = \log_{x^{-1}}(2^{-1}) = \log_x 2", "lead": True},
                    {"tex": r"\log_x 2 = \frac{1}{\log_2 x}"},
                ],
                "note": "Ingat syarat basis 1/x ≠ 1 → x ≠ 1 dan x > 0.",
                "voice": "Lihat suku kedua: seper eks itu eks pangkat minus satu, setengah itu dua pangkat minus satu. Minus satu bagi minus satu jadi positif satu! Jadi tinggal log eks dari dua, alias satu per log dua eks.",
            },
            {
                "kicker": "LANGKAH 2 · UJI TANDA PECAHAN",
                "title": "Samakan penyebut dengan p = log₂ x",
                "subtitle": "Jangan sekali-kali kali silang dengan p (bisa negatif!).",
                "rows": [
                    {"tex": r"p - \frac{1}{p} \ge 0 \;\Rightarrow\; \frac{p^2 - 1}{p} \ge 0", "lead": True},
                    {"tex": r"\frac{(p - 1)(p + 1)}{p} \ge 0"},
                    {"tex": r"-1 \le p < 0 \;\;\text{atau}\;\; p \ge 1"},
                ],
                "note": "Pembuat nol penyebut (p = 0) wajib bulat kosong!",
                "voice": "Misalkan pe sama dengan log dua eks. Samakan penyebut jadi pe kuadrat kurang satu per pe, jangan dikali silang ya karena pe bisa negatif! Faktorkan pembilangnya, uji tanda pecahan: dapat minus satu sampai kurang dari nol, atau lebih dari sama dengan satu.",
            },
            {
                "kicker": "LANGKAH 3 · KEMBALIKAN KE x",
                "title": "Bulatan di 1 wajib kosong (x ≠ 1)!",
                "subtitle": "Basis 2 > 1, konversi tiap batas tanpa membalik tanda.",
                "compact": True,
                "intersectionLine": {
                    "title": "Uji tanda & syarat x > 0, x ≠ 1",
                    "resultTex": r"\frac12 \le x < 1 \text{ atau } x \ge 2",
                    "range": [0.0, 2.8],
                    "guides": [{"at": 0.5}, {"at": 1.0}, {"at": 2.0}],
                    "tracks": [
                        {
                            "label": "Dari Nilai p",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": 0.5, "to": 1.0}, {"from": 2.0, "to": 2.7}],
                            "signs": [
                                {"at": 0.25, "sign": "−"},
                                {"at": 0.75, "sign": "+"},
                                {"at": 1.5, "sign": "−"},
                                {"at": 2.35, "sign": "+"},
                            ],
                            "points": [
                                {"at": 0.5, "label": "1/2", "filled": True},
                                {"at": 1.0, "label": "1", "filled": False},
                                {"at": 2.0, "label": "2", "filled": True},
                            ],
                        },
                        {
                            "label": "Syarat Basis",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 0.08, "to": 1.0}, {"from": 1.0, "to": 2.7}],
                            "points": [
                                {"at": 0.08, "label": "0", "filled": False},
                                {"at": 1.0, "label": "1", "filled": False},
                            ],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 0.5, "to": 1.0}, {"from": 2.0, "to": 2.7}],
                            "points": [
                                {"at": 0.5, "label": "1/2", "filled": True},
                                {"at": 1.0, "label": "1", "filled": False},
                                {"at": 2.0, "label": "2", "filled": True},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Jangan Kali Silang & Jangan Ikutkan x = 1!",
                    "text": "Jika x = 1, penyebut log₂ 1 = 0 DAN basis 1/x = 1 (terlarang di logaritma).",
                },
                "voice": "Kembalikan ke eks: dua pangkat minus satu itu setengah, dua pangkat nol itu satu, dua pangkat satu itu dua. Ingat, angka satu wajib bulat kosong karena bikin penyebut nol dan basis seper eks jadi satu. Dua-duanya terlarang!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Jawaban bersih: opsi E (dengan x < 1)!",
                "subtitle": "Teliti pembilang penuh, penyebut selalu kosong.",
                "answerBanner": {"label": "Jawaban E", "tex": r"\frac12 \le x < 1 \text{ atau } x \ge 2"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Pertidaksamaan pecahan: nol pembilang ikut kalau ada '=', tapi nol penyebut SELAMANYA bolong!",
                },
                "voice": "Jawabannya E, setengah kurang dari sama dengan eks kurang dari satu, atau eks lebih dari sama dengan dua! Trik kilatnya: pada pecahan, pembuat nol di bawah selamanya bulat kosong!",
            },
        ],
        "seo": {
            "titles": [
                "Pertidaksamaan Pecahan Logaritma: Jangan Kali Silang! | TKA #22",
                "Koreksi x ≠ 1 di Soal log₂ x − log₁/ₓ(½) ≥ 0 | UTBK-SNBT #22",
                "Uji Tanda Pecahan & Syarat Basis Logaritma #22 | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal pertidaksamaan pecahan logaritma tingkat lanjut untuk persiapan TKA SMA. "
                "Membahas cara mengubah log₁/ₓ(½), uji tanda pecahan tanpa kali silang, dan koreksi "
                "penting kenapa x = 1 wajib dikeluarkan sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Perubahan basis logaritma, pertidaksamaan rasional, uji tanda tanpa kali silang, dan penggabungan syarat basis x > 0, x ≠ 1.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 22, hlm. 57. (Catatan: koreksi simbol cetak \" menjadi ≤ dan syarat tegas x < 1 / x ≠ 1.)",
            "tags": "pertidaksamaan pecahan logaritma, uji tanda rasional, koreksi syarat basis, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Jangan kali silang variabel dan jangan ikutkan x = 1! Cek uji tanda lengkapnya di soal #22. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 22 & catatan koreksi buku",
                "Ubah log₁/ₓ(½) menjadi 1/log₂ x",
                "Uji tanda pecahan tanpa kali silang",
                "Garis bilangan syarat x ≠ 1",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-23 (hlm. 57-58)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-23",
        "mode": "soal",
        "number": 23,
        "seriesBadgeLeft": "SOAL 23",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "TUKAR SILANG",
        "accent": "#9EE078",
        "thumbChip": "CONTOH SOAL 23",
        "thumbSubchip": "SIFAT UNIK",
        "thumbTitle": "Tukar x dan 2, Auto Beres!",
        "thumbSubtitle": "Pecahan kelihatan serem, padahal cukup 1 sifat ajaib.",
        "thumbPill": "TRIK AJAIB",
        "thumbCallout": "Opsi A & B negatif, langsung coret!",
        "thumbMath": [r"\frac{2x^{\log 4x}}{x^{\log 2x}} < \frac12"],
        "thumbCta": "Lihat sifat tukar silang log",
        "title": "Contoh Soal 23 · Pertidaksamaan Logaritma",
        "miniSoal": r"\frac{2x^{\log 4x}}{x^{\log 2x}} < \frac12",
        "question": [r"\frac{2x^{\log 4x}}{x^{\log 2x}} < \frac12"],
        "options": [
            r"x < -100",
            r"x < -10",
            r"0 < x < \frac{1}{100}",
            r"\frac{1}{100} < x < \frac{1}{10}",
            r"2 < x < 10",
        ],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 23 · HLM 57–58",
                "title": "Pecahan eksponen log? Tenang, gampang!",
                "subtitle": "Dari syarat awal x > 0 saja, opsi A dan B sudah gugur.",
                "prompt": "Nilai x yang memenuhi pertidaksamaan ini adalah…",
                "voice": "Soal dua puluh tiga! Bentuknya kelihatan kayak boss terakhir, padahal aslinya cuma butuh satu sifat tukar silang! Dan bonus: opsi A dan B negatif, jadi auto gugur sejak awal.",
            },
            {
                "kicker": "LANGKAH 1 · KURANGKAN PANGKAT",
                "title": "Gabung pangkat x di pembilang & penyebut",
                "subtitle": "log 4x − log 2x langsung menciut jadi log 2!",
                "rows": [
                    {"tex": r"2\cdot x^{\log 4x - \log 2x} < 2^{-1}", "lead": True},
                    {"tex": r"2\cdot x^{\log\!\left(\frac{4x}{2x}\right)} < 2^{-1}"},
                    {"tex": r"2\cdot x^{\log 2} < 2^{-1}"},
                ],
                "note": "Huruf x di dalam log langsung saling habis membagi.",
                "voice": "Bagi eks pangkat log empat eks dengan eks pangkat log dua eks. Kurangkan pangkatnya: log empat eks kurang log dua eks jadi log empat eks bagi dua eks, yaitu log dua! Langsung bersih banget.",
            },
            {
                "kicker": "LANGKAH 2 · TUKAR SILANG",
                "title": "Pakai sifat x^(log 2) = 2^(log x)!",
                "subtitle": "Satukan basis 2 di kiri, jangan lupa faktor 2¹.",
                "rows": [
                    {"tex": r"2^1 \cdot 2^{\log x} < 2^{-1}", "lead": True},
                    {"tex": r"2^{1 + \log x} < 2^{-1}"},
                    {"tex": r"1 + \log x < -1 \;\Rightarrow\; \log x < -2"},
                ],
                "note": "Basis 2 > 1, jadi tanda < tetap.",
                "voice": "Sekarang pakai sifat ajaib: eks pangkat log dua itu sama dengan dua pangkat log eks. Tukar tempat! Gabungkan dengan dua pangkat satu di depan, jadinya dua pangkat satu tambah log eks kurang dari dua pangkat minus satu. Samakan pangkatnya, dapat log eks kurang dari minus dua.",
            },
            {
                "kicker": "LANGKAH 3 · IRIS SYARAT",
                "title": "Ubah ke pecahan lalu kunci x > 0!",
                "subtitle": "Basis 10: log x < −2 artinya x < 10⁻² = 1/100.",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"0 < x < \frac{1}{100}",
                    "range": [-0.008, 0.018],
                    "guides": [{"at": 0}, {"at": 0.01}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -0.007, "to": 0.01}],
                            "points": [{"at": 0.01, "label": "1/100", "filled": False}],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 0, "to": 0.017}],
                            "points": [{"at": 0, "label": "0", "filled": False}],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 0, "to": 0.01}],
                            "points": [
                                {"at": 0, "label": "0", "filled": False},
                                {"at": 0.01, "label": "1/100", "filled": False},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Awas Opsi A & Faktor 2¹!",
                    "text": "Jangan lupa menambahkan pangkat 1 dari angka 2 di depan 2^(log x), dan wajib kunci x > 0.",
                },
                "voice": "Karena basis sepuluh lebih dari satu, eks kurang dari sepuluh pangkat minus dua alias seperseratus. Iris dengan syarat awal eks lebih dari nol, langsung terkunci di antara nol dan seperseratus!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Solusi bersih: 0 < x < 1/100!",
                "subtitle": "Dari kelihatan ribet jadi super memuaskan.",
                "answerBanner": {"label": "Jawaban C", "tex": r"0 < x < \frac{1}{100}"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Hafalkan sifat x^(log b) = b^(log x): menukar posisi basis pangkat & numerus sering jadi kunci!",
                },
                "voice": "Jawabannya C, nol kurang dari eks kurang dari seperseratus! Simpan sifat tukar silang tadi, soal eksponen-logaritma sekeren apa pun langsung tunduk.",
            },
        ],
        "seo": {
            "titles": [
                "Trik Tukar Silang x^(log 2) = 2^(log x) | TKA SMA #23",
                "Pecahan Eksponen Logaritma Jadi 3 Langkah #23 | UTBK-SNBT",
                "Latihan Pertidaksamaan Eksponen & Logaritma | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal gabungan eksponen dan pertidaksamaan logaritma untuk persiapan TKA SMA. "
                "Pelajari sifat pengurangan pangkat logaritma dan sifat tukar silang c^(log b) = b^(log c) "
                "sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Pembagian eksponen dengan pangkat log, sifat pengurangan log, pertukaran silang c^(log b) = b^(log c), dan irisan domain x > 0.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 23, hlm. 57–58.",
            "tags": "sifat tukar silang logaritma, pertidaksamaan eksponen logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Kelihatan kayak boss terakhir, padahal cukup 1 sifat tukar silang! Simak trik soal #23. #Logaritma #Eksponen #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 23 & eliminasi opsi negatif",
                "Kurangkan pangkat log 4x − log 2x",
                "Tukar silang menjadi 2^(1 + log x)",
                "Irisan syarat x > 0",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-24 (hlm. 58-59) — anti-brute-force route via log_2 both sides
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-24",
        "mode": "soal",
        "number": 24,
        "seriesBadgeLeft": "SOAL 24",
        "seriesBadgeRight": "PERTIDAKSAMAAN",
        "modePill": "TANPA BAGI 2 KASUS",
        "accent": "#F5A87A",
        "thumbChip": "CONTOH SOAL 24",
        "thumbSubchip": "PENUTUP SERI",
        "thumbTitle": "Nggak Usah Bagi 2 Kasus!",
        "thumbSubtitle": "Pasang log₂ di kedua ruas, langsung jadi kuadrat simpel.",
        "thumbPill": "JALUR PINTAS",
        "thumbCallout": "Jangan klik B gara-gara lupa x > 0!",
        "thumbMath": [r"(2x)^{1+\log_2(2x)} > 64x^3"],
        "thumbCta": "Cara super cepat tanpa ribet",
        "title": "Contoh Soal 24 · Pertidaksamaan Logaritma",
        "miniSoal": r"(2x)^{1+\log_2(2x)} > 64x^3",
        "question": [r"(2x)^{1+\log_2(2x)} > 64x^3"],
        "options": [
            r"\frac14 < x < 4",
            r"x < \frac14 \text{ atau } x > 4",
            r"0 < x < \frac14 \text{ atau } x > 4",
            r"0 < x < \frac14",
            r"x > \frac14 \text{ atau } x > 2",
        ],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 24 · HLM 58–59",
                "title": "Penutup seri: ada jalan pintas keren!",
                "subtitle": "Di buku dibagi 2 kasus basis, kita cukup pakai log₂ kedua ruas!",
                "prompt": "Nilai x yang memenuhi pertidaksamaan ini adalah…",
                "voice": "Soal dua puluh empat, penutup seri! Di buku penyelesaiannya dibagi dua kasus yang panjang banget. Sini aku kasih jalur pintas yang super bersih: cukup pasang log dua di kedua ruas, tanda nggak perlu dipecah!",
            },
            {
                "kicker": "LANGKAH 1 · PASANG LOG₂",
                "title": "Ubah 64x³ = 8(2x)³ lalu log₂ kedua ruas",
                "subtitle": "Basis 2 > 1, jadi tanda > langsung tetap!",
                "rows": [
                    {"tex": r"(2x)^{1+\log_2(2x)} > 2^3 \cdot (2x)^3", "lead": True},
                    {"tex": r"\bigl(1 + \log_2(2x)\bigr)\cdot\log_2(2x) > 3 + 3\log_2(2x)"},
                ],
                "note": "Karena 2x wajib > 0 (syarat log awal), mengambil log₂ di kedua ruas sah 100%.",
                "voice": "Lihat baik-baik: enam puluh empat eks pangkat tiga itu delapan kali dua eks pangkat tiga, alias dua pangkat tiga kali dua eks pangkat tiga. Sekarang pasang log dua di kedua ruas! Karena basis dua lebih dari satu, tandanya aman tetap!",
            },
            {
                "kicker": "LANGKAH 2 · PERMISALAN",
                "title": "Misalkan p = log₂(2x) lalu faktorkan",
                "subtitle": "Berubah menjadi pertidaksamaan kuadrat yang super jinak.",
                "rows": [
                    {"label": "Misal p = log₂(2x)", "tex": r"p^2 + p > 3 + 3p", "lead": True},
                    {"tex": r"p^2 - 2p - 3 > 0 \;\Rightarrow\; (p - 3)(p + 1) > 0"},
                    {"tex": r"p < -1 \;\;\text{atau}\;\; p > 3"},
                ],
                "note": "Tanda > menghasilkan daerah luar akar.",
                "voice": "Misalkan pe sama dengan log dua dari dua eks. Dapat pe kuadrat tambah pe lebih dari tiga tambah tiga pe. Pindah ke kiri dan faktorkan: pe kurang tiga kali pe tambah satu lebih dari nol. Ambil daerah luar: kurang dari minus satu, atau lebih dari tiga.",
            },
            {
                "kicker": "LANGKAH 3 · BALIK & IRIS",
                "title": "Kembalikan ke x lalu kunci x > 0!",
                "subtitle": "2x < 2⁻¹ = ½ (x < ¼) atau 2x > 2³ = 8 (x > 4).",
                "compact": True,
                "intersectionLine": {
                    "title": "Irisan pertidaksamaan & syarat",
                    "resultTex": r"0 < x < \frac14 \text{ atau } x > 4",
                    "range": [-0.8, 5.2],
                    "guides": [{"at": 0}, {"at": 0.25}, {"at": 4}],
                    "tracks": [
                        {
                            "label": "Pertidaksamaan",
                            "kind": "ineq",
                            "color": "#F4B860",
                            "intervals": [{"from": -0.7, "to": 0.25}, {"from": 4, "to": 5.0}],
                            "points": [
                                {"at": 0.25, "label": "1/4", "filled": False},
                                {"at": 4, "label": "4", "filled": False},
                            ],
                        },
                        {
                            "label": "Syarat Log",
                            "kind": "domain",
                            "color": "#7FB8F6",
                            "intervals": [{"from": 0, "to": 5.0}],
                            "points": [{"at": 0, "label": "0", "filled": False}],
                        },
                        {
                            "label": "Irisan Akhir",
                            "kind": "final",
                            "color": "#74D4B0",
                            "intervals": [{"from": 0, "to": 0.25}, {"from": 4, "to": 5.0}],
                            "points": [
                                {"at": 0, "label": "0", "filled": False},
                                {"at": 0.25, "label": "1/4", "filled": False},
                                {"at": 4, "label": "4", "filled": False},
                            ],
                        },
                    ],
                },
                "trap": {
                    "title": "Jangan Klik Opsi B!",
                    "text": "Opsi B lupa syarat numerus 2x > 0, sehingga x negatif ikut terbawa.",
                },
                "voice": "Kembalikan ke eks: dua eks kurang dari setengah jadi eks kurang dari seperempat, dan dua eks lebih dari delapan jadi eks lebih dari empat. Jangan ketipu opsi B! Kunci dulu dengan syarat dua eks lebih dari nol. Hasilnya nol sampai seperempat, atau lebih dari empat.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Tuntas semua: soal 18 sampai 24!",
                "subtitle": "Cara singkat 4 baris, tanpa ribet bagi kasus.",
                "answerBanner": {"label": "Jawaban C", "tex": r"0 < x < \frac14 \text{ atau } x > 4"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Ketemu variabel di basis & pangkat sekaligus? Ambil log basis tetap (> 1) di kedua ruas agar anti-bagi-kasus!",
                },
                "voice": "Jawabannya C! Mantap, seluruh materi dan contoh soal Bab tiga sampai nomor dua puluh empat resmi tamat. Trik penutupnya: kalau variabel nongol di basis dan pangkat sekaligus, pasang log basis tetap di kedua ruas biar langsung beres!",
            },
        ],
        "seo": {
            "titles": [
                "Trik Anti-Bagi-Kasus Eksponen-Logaritma | TKA SMA #24",
                "Pasang log₂ Kedua Ruas di Pertidaksamaan Log #24 | UTBK-SNBT",
                "Penutup Seri Pertidaksamaan Logaritma #24 | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal pertidaksamaan eksponen-logaritma penutup seri Contoh Soal & Pembahasan – 3 "
                "untuk persiapan TKA SMA. Temukan jalur pintas memakai log₂ di kedua ruas tanpa membagi "
                "dua kasus basis sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Faktorisasi 64x³ = 8(2x)³, mengambil log₂ pada kedua ruas tanpa membalik tanda, permisalan kuadrat, dan irisan syarat 2x > 0.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 3, no. 24, hlm. 58–59.",
            "tags": "pertidaksamaan logaritma tingkat lanjut, trik log kedua ruas, anti bagi kasus, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Cara buku bagi 2 kasus panjang, cara ini cukup pasang log₂ di kedua ruas! Tamat soal #24. #Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 24 & ide jalur pintas",
                "Ubah 64x³ lalu pasang log₂ kedua ruas",
                "Permisalan p dan faktorkan kuadrat",
                "Irisan garis bilangan & jebakan opsi B",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
]


def fmt_mmss(sec: float) -> str:
    s = max(0, int(round(sec)))
    return f"{s // 60:02d}:{s % 60:02d}"


def scaffold() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item in LESSONS:
        slug = item["slug"]
        d = CHAPTER_DIR / slug
        (d / "audio").mkdir(parents=True, exist_ok=True)
        (d / "stills").mkdir(parents=True, exist_ok=True)
        (d / "stills_vertical").mkdir(parents=True, exist_ok=True)
        (d / "stills_youtube").mkdir(parents=True, exist_ok=True)

        lesson_data = {k: v for k, v in item.items() if k != "seo"}
        (d / "lesson.json").write_text(
            json.dumps(lesson_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        vo_lines = [b["voice"].strip() for b in item["beats"]]
        (d / "audio" / "vo.txt").write_text("\n".join(vo_lines) + "\n", encoding="utf-8")

        (d / "index.html").write_text(INDEX_HTML.format(title=item["title"]), encoding="utf-8")
        (d / "thumb-vertical.html").write_text(THUMB_V_HTML.format(title=item["title"]), encoding="utf-8")
        (d / "thumb-youtube.html").write_text(THUMB_W_HTML.format(title=item["title"]), encoding="utf-8")
        print(f"SCAFFOLDED {slug} ({len(vo_lines)} beats)")


def normalize_audio() -> None:
    for item in LESSONS:
        slug = item["slug"]
        d = CHAPTER_DIR / slug / "audio"
        mp3 = d / "vo.mp3"
        lines_path = d / "vo.lines.json"
        wav = d / "vo_norm.wav"
        if not mp3.exists() or not lines_path.exists():
            print(f"SKIP NORM {slug}")
            continue
        vo_lines = json.loads(lines_path.read_text(encoding="utf-8"))
        dur = vo_lines[-1]["end"] + 1.15
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(mp3),
            "-af", "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad",
            "-t", f"{dur:.3f}",
            str(wav),
        ]
        subprocess.run(cmd, check=True)
        print(f"NORM_OK {slug} ({dur:.2f}s)")


def write_seo() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item in LESSONS:
        slug = item["slug"]
        seo = item["seo"]
        lines_path = CHAPTER_DIR / slug / "audio" / "vo.lines.json"
        if not lines_path.exists():
            print(f"SKIP SEO {slug}")
            continue
        vo_lines = json.loads(lines_path.read_text(encoding="utf-8"))
        ts_lines = [
            f"{fmt_mmss(0.0 if idx == 0 else ln['start'])} {lbl}"
            for idx, (ln, lbl) in enumerate(zip(vo_lines, seo["timestamps_labels"]))
        ]
        for t in seo["titles"]:
            assert len(t) <= 100, f"Title too long ({len(t)}): {t}"
            assert "<" not in t and ">" not in t, f"Invalid char in title: {t}"

        txt = f"""Opsi judul YouTube/Shorts

{chr(10).join(f'{i+1}. {t}' for i, t in enumerate(seo['titles']))}

Deskripsi YouTube

{seo['desc_intro']}

Keterampilan yang dilatih: {seo['skills']} Tebak jawabannya dulu sebelum pembahasan selesai.

#Logaritma #PertidaksamaanLogaritma #TKASMA #UTBKSNBT

{chr(10).join(ts_lines)}

Sumber: {seo['source']}

Tag/keyword

{seo['tags']}

Caption TikTok/Reels

{seo['caption']}

Aset

- {slug}.mp4
- thumbnail-{slug}-vertical.png
- thumbnail-{slug}-youtube.png
"""
        out_txt = OUT_DIR / f"{slug}.txt"
        out_txt.write_text(txt, encoding="utf-8")
        print(f"SEO_OK {out_txt.relative_to(ROOT)}")


def print_still_times() -> None:
    for item in LESSONS:
        slug = item["slug"]
        lines_path = CHAPTER_DIR / slug / "audio" / "vo.lines.json"
        if not lines_path.exists():
            continue
        vo_lines = json.loads(lines_path.read_text(encoding="utf-8"))
        times = [f"{ln['start'] + (ln['end'] - ln['start']) * 0.88:.2f}" for ln in vo_lines]
        print(f"{slug}\t{','.join(times)}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "scaffold"
    if mode == "scaffold":
        scaffold()
    elif mode == "normalize":
        normalize_audio()
    elif mode == "seo":
        write_seo()
    elif mode == "times":
        print_still_times()
    else:
        raise SystemExit(f"Unknown mode: {mode}")
