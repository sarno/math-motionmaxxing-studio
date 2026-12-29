#!/usr/bin/env python3
"""Scaffold & metadata generator for Bab 3 Bagian B (Persamaan Logaritma) + Contoh Soal 10-17."""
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
<link rel="stylesheet" href="../persamaan-log.css">
</head>
<body>
<div id="main" data-width="1080" data-height="1920"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../persamaan-log.js"></script>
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
<link rel="stylesheet" href="../persamaan-log.css">
</head>
<body>
<div id="main" class="thumbnail" data-width="1080" data-height="1920"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../persamaan-log.js"></script>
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
<link rel="stylesheet" href="../persamaan-log.css">
</head>
<body>
<div id="main" class="thumbnail wide" data-width="1280" data-height="720"></div>
<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script src="../persamaan-log.js"></script>
</body>
</html>
"""

LESSONS: list[dict] = [
    # ------------------------------------------------------------------
    # 02-persamaan-logaritma (Materi Bagian B, hlm. 48)
    # ------------------------------------------------------------------
    {
        "slug": "02-persamaan-logaritma",
        "mode": "materi",
        "seriesBadgeLeft": "BAB 3",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#147A6F",
        "thumbChip": "MATERI BAB 3",
        "thumbSubchip": "PERSAMAAN LOGARITMA",
        "thumbTitle": "Persamaan Logaritma Gampang!",
        "thumbSubtitle": "Cukup hafal 3 pola ini + 1 aturan emas biar akar nggak salah.",
        "thumbPill": "3 POLA INTI",
        "thumbCallout": "Kenapa satu akar sering gugur?",
        "thumbMath": [
            r"\log_2(x+1)=3",
            r"2^{x+1}=3^{x-1}",
        ],
        "thumbCta": "Pelajari polanya dari nol",
        "title": "Persamaan Logaritma: 3 Pola Inti",
        "beats": [
            {
                "kicker": "PEMBUKA",
                "accent": "#147A6F",
                "title": "Ada x di dalam log? Santai aja!",
                "subtitle": "Kelompokkan jadi 3 pola utama, auto beres.",
                "heroQuestion": True,
                "rows": [
                    {"tex": r"\log_2(x+1) = 3", "lead": True},
                    {"tex": r"2^{x+1} = 3^{x-1}"},
                ],
                "note": "Kelihatan ribet di awal, tapi aslinya cuma tiga pola yang diulang-ulang.",
                "voice": "Ketemu eks yang ngumpet di dalam logaritma atau di pangkat yang basisnya beda? Tenang dulu, nggak usah panik kayak lagi ujian dadakan. Semua persamaan logaritma itu aslinya cukup kamu kenali lewat tiga pola aja.",
            },
            {
                "kicker": "POLA 1A · BASIS SAMA",
                "accent": "#147A6F",
                "title": "Basis kembar? Samakan numerus!",
                "subtitle": "Kalau kiri dan kanan lognya sama, langsung coret lognya.",
                "rows": [
                    {"tex": r"\log_a f(x) = \log_a p \;\Rightarrow\; f(x) = p", "lead": True},
                    {"tex": r"\log_a f(x) = \log_a g(x) \;\Rightarrow\; f(x) = g(x)"},
                    {"label": "Contoh", "tex": r"\log_2(x+1) = \log_2 5 \;\Rightarrow\; x = 4"},
                ],
                "note": "Catatan: basis a wajib positif dan tidak sama dengan satu.",
                "voice": "Pola satu A. Kalau basis di kiri dan kanan udah kembar, kamu tinggal samakan aja numerusnya. Contohnya, log dua dari eks tambah satu sama dengan log dua dari lima. Langsung dapat eks tambah satu sama dengan lima, jadi eks sama dengan empat.",
            },
            {
                "kicker": "POLA 1B · BALIK KE PANGKAT",
                "accent": "#2D5DA1",
                "title": "Ruas kanan angka? Balik jadi pangkat",
                "subtitle": "Definisi logaritma jadi senjata paling cepat.",
                "rows": [
                    {"tex": r"\log_a f(x) = c \;\Rightarrow\; f(x) = a^c", "lead": True},
                    {"tex": r"\log_{g(x)} f(x) = c \;\Rightarrow\; f(x) = \bigl(g(x)\bigr)^c"},
                    {"label": "Contoh", "tex": r"\log_3(2x-1) = 2 \;\Rightarrow\; 2x-1 = 9 \;\Rightarrow\; x = 5"},
                ],
                "note": "Berlaku juga saat variabel x duduk di posisi basis.",
                "voice": "Pola satu B. Kalau di kanan cuma ada konstanta ce, balikin aja ke bentuk pangkat. Log tiga dari dua eks kurang satu sama dengan dua, artinya dua eks kurang satu sama dengan tiga kuadrat, yaitu sembilan. Jadi eks sama dengan lima. Gampang kan?",
            },
            {
                "kicker": "POLA 1C · NUMERUS SAMA",
                "accent": "#7C3F6B",
                "title": "Basis beda tapi numerus sama?",
                "subtitle": "Satu-satunya nilai yang bikin keduanya cocok adalah 1.",
                "rows": [
                    {"tex": r"\log_a f(x) = \log_b f(x) \;\;(a \neq b)", "lead": True},
                    {"tex": r"\Longrightarrow\quad f(x) = 1"},
                    {"label": "Contoh", "tex": r"\log_2(x-3) = \log_5(x-3) \;\Rightarrow\; x-3 = 1 \;\Rightarrow\; x = 4"},
                ],
                "note": "Karena log basis apa pun dari 1 hasilnya selalu 0.",
                "voice": "Pola satu C. Basisnya beda, tapi isi lognya malah sama persis. Nah, kapan dua log beda basis bisa menghasilkan angka yang sama? Cuma saat isinya sama dengan satu, karena log berapa pun dari satu itu nol. Jadi tinggal buat efek sama dengan satu.",
            },
            {
                "kicker": "POLA 2 · EKSPONEN BEDA BASIS",
                "accent": "#B86B14",
                "title": "Pangkat beda basis? Kasih log!",
                "subtitle": "Operasikan log di kedua ruas biar pangkatnya turun.",
                "rows": [
                    {"tex": r"a^{f(x)} = b^{g(x)}", "lead": True},
                    {"tex": r"\log\!\left(a^{f(x)}\right) = \log\!\left(b^{g(x)}\right)"},
                    {"tex": r"f(x)\log a = g(x)\log b"},
                ],
                "note": "Trik ekstra: kalau 24 bisa dipecah jadi 8 kali 3, bagi dulu sebelum di-log!",
                "voice": "Pola dua. Ketemu persamaan pangkat yang basisnya beda kayak aa pangkat efek sama dengan be pangkat ge eks. Cara paling aman, kasih log di kedua ruas supaya pangkatnya turun jadi pengali. Setelah itu kumpulkan eks di satu sisi, beres deh.",
            },
            {
                "kicker": "POLA 3 · BENTUK KUADRAT",
                "accent": "#4B4699",
                "title": "Bentuk kuadrat? Pakai permisalan!",
                "subtitle": "Biar mata nggak pusing lihat log bertumpuk.",
                "rows": [
                    {"tex": r"a(\log_p x)^2 + b(\log_p x) + c = 0", "lead": True},
                    {"label": "Misal", "tex": r"u = \log_p x"},
                    {"tex": r"au^2 + bu + c = 0"},
                ],
                "note": "Kalau yang ditanya hasil kali akar, pakai rumus jumlah akar Vieta: u₁ + u₂ = -b/a.",
                "voice": "Pola tiga. Kalau ketemu log dikuadratkan lalu diulang lagi, jangan langsung dihitung mentah. Misalkan aja u sama dengan log pe dari eks, biar berubah jadi persamaan kuadrat biasa. Nah, ini jauh lebih ramah di mata daripada baca log bolak-balik.",
            },
            {
                "kicker": "ATURAN EMAS",
                "accent": "#C8453D",
                "title": "Wajib cek syarat logaritma!",
                "subtitle": "Satu langkah kecil yang paling sering menyelamatkan nilai.",
                "rules": [
                    {"badge": "1", "title": "Syarat Basis", "desc": "Harus positif dan nggak boleh 1.", "tex": r"a > 0,\; a \neq 1"},
                    {"badge": "2", "title": "Syarat Numerus", "desc": "Isi di dalam log wajib positif.", "tex": r"f(x) > 0"},
                ],
                "trap": {
                    "title": "Jangan Buru-Buru Senang!",
                    "text": "Dapat dua akar dari pemfaktoran belum tentu keduanya lolos. Yang melanggar syarat langsung gugur!",
                },
                "voice": "Ini aturan emas yang paling sering bikin anak sekolah kecolongan. Sebelum melingkari jawaban, wajib cek syarat logaritma! Basisnya harus lebih dari nol dan nggak boleh satu. Numerus di dalam log juga wajib lebih dari nol. Kalau ada akar yang melanggar, coret aja, langsung gugur.",
            },
            {
                "kicker": "DEMO FILTER AKAR",
                "accent": "#1F7A4D",
                "title": "Lihat gimana satu akar gugur",
                "subtitle": "Contoh kasus dari persamaan logaritma.",
                "compact": True,
                "rows": [
                    {"tex": r"\log_{\frac12}(x^2 - 3) - \log_{\frac12} x = -1", "lead": True},
                ],
                "numberLine": {
                    "title": "Syarat domain awal",
                    "domainTex": r"x > \sqrt{3} \approx 1{,}73",
                    "range": [-2.5, 4.5],
                    "regions": [{"from": 1.73, "to": 4.4}],
                    "boundaries": [{"at": 1.73, "label": "√3", "filled": False}],
                    "markers": [
                        {"at": -1, "label": "x = -1", "status": "fail"},
                        {"at": 3, "label": "x = 3", "status": "pass"},
                    ],
                },
                "checks": [
                    {"expr": r"x = 3", "status": "pass", "reason": "Masuk domain x > √3. Aman!"},
                    {"expr": r"x = -1", "status": "fail", "reason": "Bikin numerus negatif. Gugur!"},
                ],
                "voice": "Nih liat contohnya di garis bilangan. Syarat awal minta eks lebih dari akar tiga, sekitar satu koma tujuh tiga. Pas kita dapat dua kandidat, yaitu tiga dan minus satu, langsung kelihatan. Tiga lolos karena di daerah aman, sementara minus satu di luar daerah hijau jadi langsung gugur.",
            },
            {
                "kicker": "RANGKUMAN",
                "accent": "#147A6F",
                "title": "Tiga pola, satu kebiasaan",
                "subtitle": "Simpan checklist ini sebelum lanjut latihan soal.",
                "rules": [
                    {"badge": "1", "title": "Pola Dasar", "desc": "Basis sama, balik pangkat, atau numerus sama dengan 1.", "tex": r"f(x)=g(x)"},
                    {"badge": "2", "title": "Beda Basis", "desc": "Kasih log di kedua ruas biar pangkat turun.", "tex": r"\log a^{f}=\log b^{g}"},
                    {"badge": "3", "title": "Kuadrat", "desc": "Pakai permisalan u biar rapi.", "tex": r"au^2+bu+c=0"},
                ],
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Tentukan polanya di awal, dan selalu cek syarat basis & numerus di paling akhir!",
                },
                "voice": "Gampang kan? Rangkumannya simpel banget: kenali salah satu dari tiga pola tadi, selesaikan dengan rapi, lalu tutup dengan cek syarat basis dan numerus. Yuk lanjut ke contoh soal nomor sepuluh sampai tujuh belas biar tanganmu makin panas!",
            },
        ],
        "seo": {
            "titles": [
                "Persamaan Logaritma Lengkap: 3 Pola Inti | TKA SMA",
                "Cara Cepat Paham Persamaan Logaritma | Bekal UTBK-SNBT",
                "Konsep Persamaan Logaritma dan Syarat Akar | TKA Matematika",
            ],
            "desc_intro": (
                "Persamaan logaritma sering bikin bingung gara-gara ada akar yang tiba-tiba gugur. "
                "Di video materi penguatan TKA SMA ini, kita bedah tiga pola dasar persamaan logaritma "
                "plus aturan emas syarat basis dan numerus sebagai bekal Penalaran Matematika dan "
                "Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Mengenali pola persamaan logaritma, mengubah bentuk log ke pangkat, permisalan kuadrat, dan menyaring akar lewat garis bilangan domain.",
            "source": "Bab 3 Logaritma, bagian B. Persamaan Logaritma, halaman cetak 48.",
            "tags": "persamaan logaritma, syarat logaritma, numerus logaritma, pola persamaan logaritma, materi TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif, matematika SMA",
            "caption": "Kenapa satu akar persamaan logaritma sering gugur? Cek 3 pola inti + aturan emasnya di sini! #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Tiga pola persamaan logaritma",
                "Pola 1A: basis sama",
                "Pola 1B: balik ke bentuk pangkat",
                "Pola 1C: numerus sama",
                "Pola 2: eksponen beda basis",
                "Pola 3: bentuk kuadrat log",
                "Aturan emas syarat logaritma",
                "Demo filter akar di garis bilangan",
                "Rangkuman dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-10 (hlm. 49)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-10",
        "mode": "soal",
        "number": 10,
        "seriesBadgeLeft": "SOAL 10",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#C8553D",
        "thumbChip": "CONTOH SOAL 10",
        "thumbSubchip": "PERSAMAAN LOG",
        "thumbTitle": "Satu Akar Pasti Gugur!",
        "thumbSubtitle": "Jangan langsung klik A sebelum cek syarat logaritma.",
        "thumbPill": "JEBAKAN KLASIK",
        "thumbCallout": "Mana nilai x yang benar-benar lolos?",
        "thumbMath": [r"\log_{\frac12}(x^2-3)-\log_{\frac12}x=-1"],
        "thumbCta": "Tebak dulu, baru cek pembahasannya",
        "title": "Contoh Soal 10 · Persamaan Logaritma",
        "miniSoal": r"\log_{\frac12}(x^2-3)-\log_{\frac12}x=-1",
        "question": [r"\log_{\frac12}(x^2-3)-\log_{\frac12}x=-1"],
        "options": [
            r"x=-1\text{ atau }x=3",
            r"x=1\text{ atau }x=-3",
            r"x=1\text{ atau }x=3",
            r"x=1\text{ saja}",
            r"x=3\text{ saja}",
        ],
        "answer": "E",
        "beats": [
            {
                "kicker": "SOAL 10 · HLM 49",
                "title": "Cari nilai x yang valid!",
                "subtitle": "Tebak dulu opsi mana yang kira-kira aman.",
                "prompt": "Nilai x yang memenuhi persamaan ini adalah…",
                "voice": "Soal nomor sepuluh! Kita punya pengurangan dua logaritma dengan basis setengah, hasilnya minus satu. Coba tebak dulu, apakah kedua akarnya nanti bakal lolos, atau ada satu yang nyungsep?",
            },
            {
                "kicker": "LANGKAH 1 · GABUNG LOG",
                "title": "Kurang jadi bagi, kanan jadi pangkat",
                "subtitle": "Basisnya sudah sama, langsung gabung jadi satu log.",
                "rows": [
                    {"tex": r"\log_{\frac12}\!\left(\frac{x^2-3}{x}\right) = -1", "lead": True},
                    {"tex": r"\frac{x^2-3}{x} = \left(\frac12\right)^{-1} = 2"},
                ],
                "note": "Setengah pangkat minus satu artinya dibalik jadi 2.",
                "voice": "Basisnya sama-sama setengah, jadi pengurangan kita ubah jadi pembagian di dalam satu log. Terus balik ke bentuk pangkat: setengah pangkat minus satu itu cukup dibalik aja, hasilnya dua.",
            },
            {
                "kicker": "LANGKAH 2 · FAKTORKAN",
                "title": "Kali silang lalu faktorkan",
                "subtitle": "Rapikan jadi persamaan kuadrat biasa.",
                "rows": [
                    {"tex": r"x^2 - 3 = 2x", "lead": True},
                    {"tex": r"x^2 - 2x - 3 = 0"},
                    {"tex": r"(x - 3)(x + 1) = 0"},
                ],
                "note": "Kandidat sementara: x = 3 atau x = -1.",
                "voice": "Kali silang, dapat eks kuadrat kurang tiga sama dengan dua eks. Pindah semua ke kiri, terus faktorkan jadi eks kurang tiga kali eks tambah satu sama dengan nol. Kandidat sementaranya tiga dan minus satu.",
            },
            {
                "kicker": "LANGKAH 3 · CEK SYARAT",
                "title": "Saring lewat syarat numerus!",
                "subtitle": "Keduanya wajib positif: x² − 3 > 0 dan x > 0.",
                "compact": True,
                "numberLine": {
                    "title": "Irisan syarat numerus",
                    "domainTex": r"x > \sqrt{3} \approx 1{,}73",
                    "range": [-2.5, 4.5],
                    "regions": [{"from": 1.73, "to": 4.4}],
                    "boundaries": [{"at": 1.73, "label": "√3", "filled": False}],
                    "markers": [
                        {"at": -1, "label": "x = -1", "status": "fail"},
                        {"at": 3, "label": "x = 3", "status": "pass"},
                    ],
                },
                "checks": [
                    {"expr": r"x = 3", "status": "pass", "reason": "3 > 0 dan 3² − 3 = 6 > 0. Aman!"},
                    {"expr": r"x = -1", "status": "fail", "reason": "Numerus jadi negatif. Langsung gugur!"},
                ],
                "trap": {
                    "title": "Awas Ketipu Opsi A!",
                    "text": "Banyak yang langsung klik A karena lupa mengecek syarat numerus > 0.",
                },
                "voice": "Nah, di sini jebakannya! Jangan buru-buru klik opsi A kayak refleks. Cek syarat numerus dulu: eks harus lebih dari nol dan eks kuadrat kurang tiga juga harus positif. Kalau minus satu dimasukin, langsung merah semua alias gugur. Cuma tiga yang lolos.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Yang lolos cuma x = 3!",
                "subtitle": "Selamat dari jebakan pilihan ganda.",
                "answerBanner": {"label": "Jawaban E", "tex": r"x = 3\text{ saja}"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Kalau di opsi ada pilihan 'x = ... saja', itu sinyal kuat buat wajib cek syarat numerus!",
                },
                "voice": "Jadi yang memenuhi itu eks sama dengan tiga saja. Jawabannya E! Trik kilatnya: tiap kali lihat opsi bertuliskan 'saja', itu kode keras buat kamu wajib cek syarat numerus biar nggak kena prank soal.",
            },
        ],
        "seo": {
            "titles": [
                "Persamaan Logaritma: Jangan Ketipu Akar Gugur! | TKA SMA #10",
                "Latihan Soal Persamaan Logaritma Basis 1/2 | UTBK-SNBT #10",
                "Pembahasan Soal Logaritma & Syarat Numerus #10 | TKA SMA",
            ],
            "desc_intro": (
                "Latihan soal persamaan logaritma basis pecahan untuk persiapan TKA SMA. "
                "Di soal nomor 10 ini kita berlatih menggabungkan pengurangan logaritma, "
                "menyelesaikan persamaan kuadrat, dan menyaring akar yang melanggar syarat numerus "
                "sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Sifat pengurangan logaritma, pangkat negatif, pemfaktoran kuadrat, dan uji syarat domain numerus.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 10, hlm. 49.",
            "tags": "soal persamaan logaritma, syarat numerus logaritma, logaritma basis pecahan, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Kandidat akarnya dua, tapi yang lolos cuma satu! Jangan klik A sebelum cek syarat numerusnya. #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 10",
                "Gabungkan log & balik pangkat",
                "Kali silang dan faktorkan",
                "Uji syarat numerus di garis bilangan",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-11 (hlm. 49)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-11",
        "mode": "soal",
        "number": 11,
        "seriesBadgeLeft": "SOAL 11",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#147A6F",
        "thumbChip": "CONTOH SOAL 11",
        "thumbSubchip": "BASIS PECAHAN",
        "thumbTitle": "Desimal Jadi Akar Cepat!",
        "thumbSubtitle": "Pindah pangkat pecahan? Jangan lupa dibalik!",
        "thumbPill": "SUPER SIMPEL",
        "thumbCallout": "Berapa nilai basis x yang pas?",
        "thumbMath": [r"\log_x 3 = 0{,}4"],
        "thumbCta": "Tiga langkah langsung kelar",
        "title": "Contoh Soal 11 · Persamaan Logaritma",
        "miniSoal": r"\log_x 3 = 0{,}4 \;\Rightarrow\; x = \dots",
        "question": [r"\log_x 3 = 0{,}4,\quad x = \dots"],
        "options": [
            r"2\sqrt{3}",
            r"4\sqrt{3}",
            r"5\sqrt{3}",
            r"6\sqrt{3}",
            r"9\sqrt{3}",
        ],
        "answer": "E",
        "beats": [
            {
                "kicker": "SOAL 11 · HLM 49",
                "title": "Basis lognya malah dicari!",
                "subtitle": "Ada angka desimal 0,4. Ubah jadi pecahan dulu biar jinak.",
                "prompt": "Jika logaritma di atas bernilai 0,4, maka nilai x adalah…",
                "voice": "Soal sebelas ini pendek tapi sering bikin salah balik pangkat. Basis eks yang dicari, hasilnya nol koma empat. Yuk kita beresin dalam tiga langkah santai.",
            },
            {
                "kicker": "LANGKAH 1 · UBAH DESIMAL",
                "title": "Sulap desimal ke pecahan biasa",
                "subtitle": "0,4 itu sama dengan 4/10, disederhanakan jadi 2/5.",
                "rows": [
                    {"tex": r"0{,}4 = \frac{4}{10} = \frac{2}{5}", "lead": True},
                    {"tex": r"\log_x 3 = \frac{2}{5} \;\Rightarrow\; x^{\frac25} = 3"},
                ],
                "note": "Langsung ubah ke bentuk pangkat dasar.",
                "voice": "Pertama, ubah nol koma empat jadi pecahan biasa, yaitu dua per lima. Terus balikin logaritma ke bentuk pangkat, dapat eks pangkat dua per lima sama dengan tiga.",
            },
            {
                "kicker": "LANGKAH 2 · BALIK PANGKAT",
                "title": "Pangkatkan kedua ruas dengan 5/2",
                "subtitle": "Supaya pangkat 2/5 di sebelah x berubah jadi 1.",
                "rows": [
                    {"tex": r"\left(x^{\frac25}\right)^{\frac52} = 3^{\frac52}", "lead": True},
                    {"tex": r"x = 3^{\frac52}"},
                ],
                "trap": {
                    "title": "Jebakan Pangkat Pecahan!",
                    "text": "Pindah pangkat ke ruas kanan harus dibalik: 2/5 jadi 5/2, bukan tetap 2/5.",
                },
                "voice": "Biar eks sendirian, pangkatkan kedua ruas dengan kebalikan dua per lima, yaitu lima per dua. Ingat ya, pecahannya wajib dibalik! Jangan malas terus ditulis tiga pangkat dua per lima.",
            },
            {
                "kicker": "LANGKAH 3 · PECAH PANGKAT",
                "title": "Pisahkan bilangan bulat dan akar",
                "subtitle": "5/2 itu sama dengan 2 ditambah 1/2.",
                "rows": [
                    {"tex": r"3^{\frac52} = 3^{2 + \frac12} = 3^2 \cdot 3^{\frac12}", "lead": True},
                    {"tex": r"x = 9\sqrt{3}"},
                ],
                "checks": [
                    {"expr": r"x = 9\sqrt{3}", "status": "pass", "reason": "Basis positif dan bukan 1. Valid!"},
                ],
                "voice": "Lima per dua itu dua setengah, alias dua ditambah setengah. Jadi tiga pangkat dua kali tiga pangkat setengah, hasilnya sembilan akar tiga. Cek syarat basis: jelas positif dan bukan satu. Auto aman!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Nilai x adalah 9√3",
                "subtitle": "Cepat, bersih, tanpa hitung akar panjang.",
                "answerBanner": {"label": "Jawaban E", "tex": r"9\sqrt{3}"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Ketemu x^(a/b) = k? Langsung balik jadi x = k^(b/a), lalu pisahkan pangkat bulatnya!",
                },
                "voice": "Jawabannya sembilan akar tiga, alias opsi E! Trik kilatnya gampang diingat: tiap kali eks pangkat pecahan sama dengan konstanta, tinggal pindahkan pecahannya dalam posisi kebalik. Mantap!",
            },
        ],
        "seo": {
            "titles": [
                "Mencari Basis Logaritma dari Bilangan Desimal | TKA SMA #11",
                "Trik Pangkat Pecahan di Persamaan Logaritma #11 | UTBK-SNBT",
                "Latihan Logaritma: Ubah 0,4 ke Bentuk Akar | TKA Matematika",
            ],
            "desc_intro": (
                "Pembahasan latihan soal persamaan logaritma untuk persiapan TKA SMA saat variabel x "
                "berada di posisi basis dan hasilnya berbentuk desimal. Melatih konversi desimal ke "
                "pecahan dan sifat eksponen rasional sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Mengubah desimal ke pecahan sederhana, definisi logaritma ke eksponen, kebalikan pangkat pecahan, dan menyederhanakan bentuk akar.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 11, hlm. 49.",
            "tags": "mencari basis logaritma, pangkat pecahan, bentuk akar logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Kalau ketemu pangkat pecahan 2/5, pindah ruas wajib jadi apa? Cek 3 langkah cepat soal #11! #Logaritma #Eksponen #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 11",
                "Ubah desimal 0,4 ke pecahan",
                "Balik pangkat pecahan",
                "Pecah ke bentuk akar & cek basis",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-12 (hlm. 49-50) — anti-brute-force route
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-12",
        "mode": "soal",
        "number": 12,
        "seriesBadgeLeft": "SOAL 12",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#2D5DA1",
        "thumbChip": "CONTOH SOAL 12",
        "thumbSubchip": "ANTI-RIBET",
        "thumbTitle": "Nggak Usah Log 192!",
        "thumbSubtitle": "Pecah 24 jadi 8×3, solusi langsung ketemu 2 baris.",
        "thumbPill": "JALUR CEPAT",
        "thumbCallout": "Basis log-nya 2 atau 3? Awas ketukar!",
        "thumbMath": [r"8^{x+1} = 24^{x-1}"],
        "thumbCta": "Lihat cara anti-brute-force",
        "title": "Contoh Soal 12 · Persamaan Logaritma",
        "miniSoal": r"8^{x+1} = 24^{x-1}",
        "question": [r"8^{x+1} = 24^{x-1}"],
        "options": [
            r"1 + 6\log_2 3",
            r"1 + 4\log_2 3",
            r"1 + 6\log_3 2",
            r"1 - 4\log_3 2",
            r"1 - 6\log_3 2",
        ],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 12 · HLM 49–50",
                "title": "Eksponen beda basis? Jangan panik!",
                "subtitle": "Ada jalan pintas biar nggak ketemu angka 192.",
                "prompt": "Nilai x yang memenuhi persamaan di atas adalah…",
                "voice": "Soal dua belas! Kiri basis delapan, kanan basis dua puluh empat. Di buku dihitung sampai log seratus sembilan puluh dua, tapi kita pakai jalur hemat energi aja biar otak nggak panas duluan!",
            },
            {
                "kicker": "LANGKAH 1 · PECAH 24",
                "title": "Pecah 24 jadi 8 kali 3",
                "subtitle": "Biar langsung ketemu faktor kembar dengan ruas kiri.",
                "rows": [
                    {"tex": r"8^{x+1} = (8 \cdot 3)^{x-1}", "lead": True},
                    {"tex": r"8^{x+1} = 8^{x-1} \cdot 3^{x-1}"},
                ],
                "note": "Satu langkah ini memangkas separuh hitungan panjang.",
                "voice": "Lihat baik-baik: dua puluh empat itu delapan kali tiga. Jadi ruas kanan kita pecah jadi delapan pangkat eks kurang satu dikali tiga pangkat eks kurang satu. Cakep, udah kembar!",
            },
            {
                "kicker": "LANGKAH 2 · BAGI 8^(x-1)",
                "title": "Coret pangkat yang basisnya 8",
                "subtitle": "Pembagian pangkat kembar berarti eksponennya dikurang.",
                "rows": [
                    {"tex": r"\frac{8^{x+1}}{8^{x-1}} = 3^{x-1}", "lead": True},
                    {"tex": r"8^{(x+1)-(x-1)} = 3^{x-1}"},
                    {"tex": r"8^2 = 3^{x-1} \;\Rightarrow\; 2^6 = 3^{x-1}"},
                ],
                "note": "Ingat: 8 = 2³, jadi 8² = (2³)² = 2⁶ = 64.",
                "voice": "Bagi kedua ruas dengan delapan pangkat eks kurang satu. Di kiri, eks dikurang eks habis, satu dikurang minus satu jadi dua. Dapat delapan kuadrat, yaitu dua pangkat enam, sama dengan tiga pangkat eks kurang satu!",
            },
            {
                "kicker": "LANGKAH 3 · UBAH KE LOG",
                "title": "Tulis x − 1 sebagai logaritma",
                "subtitle": "Perhatikan baik-baik siapa yang jadi basis log.",
                "rows": [
                    {"tex": r"3^{x-1} = 2^6 \;\Rightarrow\; x - 1 = \log_3(2^6)", "lead": True},
                    {"tex": r"x - 1 = 6\log_3 2 \;\Rightarrow\; x = 1 + 6\log_3 2"},
                ],
                "trap": {
                    "title": "Awas Ketukar Opsi A!",
                    "text": "Basis pangkatnya 3, jadi basis log wajib 3 (log₃ 2), bukan log₂ 3!",
                },
                "voice": "Ubah ke logaritma: karena tiga yang dipangkatkan, basis lognya wajib tiga! Jadi eks kurang satu sama dengan log tiga dari dua pangkat enam. Turunkan angka enamnya, lalu pindah minus satu ke kanan. Hati-hati jangan ketukar sama opsi A ya!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Simpel banget, nggak perlu 192!",
                "subtitle": "Jauh lebih cepat dan minim salah hitung.",
                "answerBanner": {"label": "Jawaban C", "tex": r"1 + 6\log_3 2"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Ketemu dua basis yang punya faktor sama (8 & 24)? Pecah secukupnya lalu bagi sebelum pakai log!",
                },
                "voice": "Hasilnya satu ditambah enam log tiga dari dua, opsi C! Trik kilatnya: jangan buru-buru mengalikan angka besar. Kalau basis kiri dan kanan punya faktor sekutu kayak delapan dan dua puluh empat, pecah dan bagi dulu baru di-log.",
            },
        ],
        "seo": {
            "titles": [
                "Trik Cepat 8^(x+1) = 24^(x-1) Tanpa Log 192 | TKA SMA #12",
                "Persamaan Eksponen Beda Basis ke Logaritma #12 | UTBK-SNBT",
                "Jalur Anti-Ribet Soal Eksponen & Logaritma | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan persamaan eksponen beda basis yang diselesaikan dengan logaritma untuk persiapan TKA SMA. "
                "Pelajari trik memecah 24 = 8 × 3 agar tidak perlu menghitung log 192 — keterampilan aljabar cepat "
                "yang sangat kepakai di Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Faktorisasi basis secukupnya, aturan pembagian eksponen, mengubah bentuk pangkat ke logaritma, dan menjaga posisi basis log.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 12, hlm. 49–50.",
            "tags": "persamaan eksponen beda basis, logaritma beda basis, trik cepat logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Cara buku pakai log 192, cara hemat energi cuma 3 langkah! Awas ketukar basis 2 dan 3 ya. #Logaritma #Eksponen #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 12",
                "Pecah 24 jadi 8 × 3",
                "Bagi dengan 8^(x-1)",
                "Ubah ke bentuk log basis 3",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-13 (hlm. 50) — book option label typo fixed (2nd E -> C)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-13",
        "mode": "soal",
        "number": 13,
        "seriesBadgeLeft": "SOAL 13",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#7C3F6B",
        "thumbChip": "CONTOH SOAL 13",
        "thumbSubchip": "LOG BERTUMPUK",
        "thumbTitle": "Kupas Log Bertumpuk!",
        "thumbSubtitle": "Hati-hati! Jangan berhenti di nilai 2^x.",
        "thumbPill": "ANTI-PRANK",
        "thumbCallout": "Satu akar 2^x langsung mustahil!",
        "thumbMath": [r"\log_2\!\bigl(\log_2(2^{x+1}+3)\bigr)=1+\log_2 x"],
        "thumbCta": "Kupas satu per satu dari luar",
        "title": "Contoh Soal 13 · Persamaan Logaritma",
        "miniSoal": r"\log_2(\log_2(2^{x+1}+3))=1+\log_2 x",
        "question": [r"\log_2\!\bigl(\log_2(2^{x+1}+3)\bigr)=1+\log_2 x"],
        "options": [
            r"\log_2 3",
            r"\log_3 2",
            r"\log \frac{2}{3}",
            r"-1\text{ atau }3",
            r"8\text{ atau }\frac{1}{2}",
        ],
        "answer": "A",
        "beats": [
            {
                "kicker": "SOAL 13 · HLM 50",
                "title": "Log di dalam log? Kupas pelan!",
                "subtitle": "Anggap kayak bawang, buka satu lapis per langkah.",
                "prompt": "Nilai x yang memenuhi persamaan ini adalah…",
                "note": "Catatan cetak: label opsi ketiga pada buku tertulis E, diperbaiki menjadi C.",
                "voice": "Soal tiga belas! Kelihatan seram karena ada log di dalam log, kayak drama berlapis. Tapi tenang, kita kupas aja satu per satu dari luar. Catatan kecil, di buku opsi ketiga salah ketik jadi E, kita rapikan jadi C ya.",
            },
            {
                "kicker": "LANGKAH 1 · KUPAS LAPIS LUAR",
                "title": "Samakan log basis 2 di kanan",
                "subtitle": "Ubah angka 1 jadi log₂ 2 supaya bisa digabung.",
                "rows": [
                    {"tex": r"1 + \log_2 x = \log_2 2 + \log_2 x = \log_2(2x)", "lead": True},
                    {"tex": r"\log_2\!\bigl(\log_2(2^{x+1}+3)\bigr) = \log_2(2x)"},
                    {"tex": r"\log_2(2^{x+1}+3) = 2x"},
                ],
                "note": "Lapis log terluar sudah bersih menghilang!",
                "voice": "Pertama, ubah angka satu di kanan jadi log dua dari dua, terus gabung dengan log dua eks menjadi log dua dari dua eks. Karena basis log terluarnya sudah sama, langsung kita coret! Sisa satu lapis log aja.",
            },
            {
                "kicker": "LANGKAH 2 · BENTUK KUADRAT",
                "title": "Balik ke pangkat & misalkan p = 2^x",
                "subtitle": "Perhatikan 2^(x+1) = 2 · 2^x dan 2^(2x) = (2^x)².",
                "rows": [
                    {"tex": r"2^{x+1} + 3 = 2^{2x}", "lead": True},
                    {"label": "Misal p = 2ˣ", "tex": r"2p + 3 = p^2 \;\Rightarrow\; p^2 - 2p - 3 = 0"},
                    {"tex": r"(p - 3)(p + 1) = 0"},
                ],
                "note": "Ingat syarat log di kanan awal: x > 0.",
                "voice": "Balikin lagi ke bentuk pangkat, dapat dua pangkat eks tambah satu ditambah tiga sama dengan dua pangkat dua eks. Misalkan pe sama dengan dua pangkat eks. Jadinya pe kuadrat kurang dua pe kurang tiga sama dengan nol. Faktorkan jadi pe kurang tiga kali pe tambah satu.",
            },
            {
                "kicker": "LANGKAH 3 · SARING NILAI p",
                "title": "Cek kandidat p = 2^x!",
                "subtitle": "Eksponen berbasis positif nggak pernah bernilai negatif.",
                "compact": True,
                "checks": [
                    {"expr": r"2^x = 3 \;\Rightarrow\; x = \log_2 3", "status": "pass", "reason": "Nilai x ≈ 1,58 > 0. Lolos syarat!"},
                    {"expr": r"2^x = -1", "status": "fail", "reason": "2 pangkat berapa pun selalu > 0. Gugur!"},
                ],
                "trap": {
                    "title": "Jangan Klik Opsi D!",
                    "text": "Angka -1 dan 3 itu nilai dari p = 2^x, bukan nilai x yang ditanyakan soal!",
                },
                "voice": "Hati-hati ya, banyak yang tergoda pilih opsi D karena lihat minus satu dan tiga. Padahal itu nilai pe alias dua pangkat eks, bukan nilai eks! Nah, dua pangkat eks sama dengan minus satu jelas mustahil, gugur. Cuma dua pangkat eks sama dengan tiga yang lolos, artinya eks sama dengan log dua dari tiga.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Kupas tuntas, sisa x = log₂ 3",
                "subtitle": "Satu lapis demi satu lapis, langsung akurat.",
                "answerBanner": {"label": "Jawaban A", "tex": r"\log_2 3"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Kalau pakai permisalan p = 2^x, ingat p wajib > 0 dan jangan lupa balikkan ke nilai x di akhir!",
                },
                "voice": "Jawabannya log dua dari tiga, opsi A! Trik kilatnya: tiap kali memisalkan pe sama dengan dua pangkat eks, selalu ingat pe itu pasti positif dan jangan sampai berhenti sebelum kamu balikin ke nilai eks.",
            },
        ],
        "seo": {
            "titles": [
                "Cara Kupas Persamaan Logaritma Bertumpuk | TKA SMA #13",
                "Jebakan Permisalan 2^x di Persamaan Logaritma #13 | UTBK-SNBT",
                "Latihan Logaritma dalam Logaritma & Eksponen | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal persamaan logaritma bersarang untuk persiapan TKA SMA. "
                "Belajar mengupas lapisan logaritma dari luar, memisalkan bentuk kuadrat eksponen p = 2^x, "
                "dan menghindari jebakan berhenti di nilai permisalan — sangat relevan untuk Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Sifat penjumlahan logaritma, persamaan logaritma bertumpuk, permisalan eksponen p = 2^x, dan validasi syarat p > 0 serta x > 0.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 13, hlm. 50. (Catatan: label opsi ketiga pada sumber tertulis E dan diperbaiki menjadi C.)",
            "tags": "logaritma bertumpuk, persamaan logaritma kuadrat, permisalan eksponen, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Nemu log di dalam log? Jangan panik, kupas satu lapis per langkah. Awas jebakan opsi D! #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 13 & catatan opsi buku",
                "Kupas lapisan log terluar",
                "Ubah ke bentuk kuadrat dengan permisalan",
                "Saring kandidat 2^x & jebakan opsi D",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-14 (hlm. 50-51)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-14",
        "mode": "soal",
        "number": 14,
        "seriesBadgeLeft": "SOAL 14",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#B86B14",
        "thumbChip": "CONTOH SOAL 14",
        "thumbSubchip": "TARGET PINTAR",
        "thumbTitle": "Nggak Perlu Cari Nilai x!",
        "thumbSubtitle": "Pangkatnya 2, basisnya 2² — langsung saling coret!",
        "thumbPill": "ANTI-JEBAKAN",
        "thumbCallout": "Jangan berhenti di x = 4 atau 1/4!",
        "thumbMath": [r"x^{\log_2 x}=16,\quad \log_4 x^2=\dots"],
        "thumbCta": "Trik cepat 15 detik tanpa ribet",
        "title": "Contoh Soal 14 · Persamaan Logaritma",
        "miniSoal": r"x^{\log_2 x}=16 \;\Rightarrow\; \log_4 x^2 = \dots",
        "question": [r"x^{\log_2 x}=16,\quad \log_4 x^2=\dots"],
        "options": [
            r"2\text{ atau }-2",
            r"4\text{ atau }\frac{1}{4}",
            r"1\text{ atau }-1",
            r"4\text{ atau }-4",
            r"2\text{ atau }\frac{1}{2}",
        ],
        "answer": "A",
        "beats": [
            {
                "kicker": "SOAL 14 · HLM 50–51",
                "title": "Logaritma duduk di atas pangkat!",
                "subtitle": "Cek dulu yang ditanya soal: bukan x, tapi log₄ x².",
                "prompt": "Jika x memenuhi persamaan di atas, maka nilai log₄ x² adalah…",
                "voice": "Soal empat belas! Ada eks dipangkatkan log dua eks sama dengan enam belas. Eits, jangan langsung kalap nyari eks-nya dulu, baca baik-baik apa yang sebenarnya ditanya soal!",
            },
            {
                "kicker": "LANGKAH 1 · LOG KEDUA RUAS",
                "title": "Pasang log basis 2 di kiri & kanan",
                "subtitle": "Supaya pangkat log₂ x langsung turun ke bawah.",
                "rows": [
                    {"tex": r"\log_2\!\left(x^{\log_2 x}\right) = \log_2 16", "lead": True},
                    {"tex": r"(\log_2 x)\cdot(\log_2 x) = 4"},
                    {"tex": r"(\log_2 x)^2 = 4"},
                ],
                "note": "Karena basis pangkatnya log₂ x, pilih log₂ biar langsung kembar.",
                "voice": "Kita pasang log basis dua di kedua ruas. Pangkatnya turun jadi pengali, ketemu log dua eks lagi! Jadinya log dua eks dikuadratkan sama dengan empat.",
            },
            {
                "kicker": "LANGKAH 2 · TARIK AKAR",
                "title": "Jangan lupakan tanda minus!",
                "subtitle": "Persamaan kuadrat u² = 4 punya dua solusi.",
                "rows": [
                    {"tex": r"(\log_2 x)^2 = 4", "lead": True},
                    {"tex": r"\log_2 x = \pm\sqrt{4} = \pm 2"},
                ],
                "note": "Kedua nilai x (4 dan 1/4) memenuhi syarat x > 0 dan x ≠ 1.",
                "voice": "Tarik akar kedua ruas. Ingat ya, bukan cuma dua, tapi plus minus dua! Karena minus dua dikuadratkan juga empat. Dua-duanya aman karena eks jadi empat atau seperempat, semuanya positif.",
            },
            {
                "kicker": "LANGKAH 3 · SEDERHANAKAN TARGET",
                "title": "Lihat keajaiban di log₄ x²!",
                "subtitle": "Basis 4 = 2² dan argumennya x² — pangkatnya sama-sama 2.",
                "rows": [
                    {"tex": r"\log_4(x^2) = \log_{2^2}(x^2) = \frac{2}{2}\log_2 x", "lead": True},
                    {"tex": r"\log_4(x^2) = \log_2 x = \pm 2"},
                ],
                "trap": {
                    "title": "Awas Ketipu Opsi B!",
                    "text": "Opsi B (4 atau 1/4) itu nilai x-nya, padahal soal menanyakan log₄ x².",
                },
                "voice": "Sekarang lihat yang ditanya: log empat dari eks kuadrat. Empat itu dua kuadrat! Rasio pangkatnya dua bagi dua, ya satu! Jadi log empat dari eks kuadrat itu sama persis dengan log dua eks, yaitu dua atau minus dua. Jangan terkecoh opsi B ya!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Cepat banget: 2 atau −2!",
                "subtitle": "Nggak perlu repot hitung nilai x satu-satu.",
                "answerBanner": {"label": "Jawaban A", "tex": r"2\text{ atau }-2"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Sifat log_(aⁿ)(bⁿ) = log_a(b): pangkat sama di basis & numerus langsung saling habis!",
                },
                "voice": "Jawabannya dua atau minus dua, opsi A! Trik kilatnya: sebelum sibuk nyari nilai eks, cek dulu bentuk yang ditanya. Pangkat kembar di basis dan numerus langsung coret aja!",
            },
        ],
        "seo": {
            "titles": [
                "Trik Log di Pangkat: x^(log₂ x) = 16 | TKA SMA #14",
                "Jangan Terjebak! Yang Ditanya log₄ x² Bukan x | UTBK-SNBT #14",
                "Sifat Pangkat Sama di Basis & Numerus #14 | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal persamaan logaritma dengan variabel pada basis dan pangkat untuk persiapan TKA SMA. "
                "Trik cepat memakai log₂ di kedua ruas dan menyederhanakan target log₄ x² tanpa harus mencari x "
                "satu per satu — keterampilan efisiensi hitung untuk Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Mengambil log pada kedua ruas, persamaan kuadrat u² = 4 (akar ±), dan sifat penyederhanaan pangkat basis & numerus yang sama.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 14, hlm. 50–51.",
            "tags": "logaritma di eksponen, persamaan logaritma, sifat pangkat logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Kelihatan ribet, padahal target log₄ x² langsung sama dengan log₂ x! Awas ketipu opsi B ya. #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 14",
                "Pasang log basis 2 di kedua ruas",
                "Tarik akar (ingat ±)",
                "Sederhanakan log₄ x² & jebakan opsi B",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-15 (hlm. 51)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-15",
        "mode": "soal",
        "number": 15,
        "seriesBadgeLeft": "SOAL 15",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#1F7A4D",
        "thumbChip": "CONTOH SOAL 15",
        "thumbSubchip": "BASIS VARIABEL",
        "thumbTitle": "Opsi 0 & 1 Auto Gugur!",
        "thumbSubtitle": "Eliminasi opsi mustahil sebelum mulai ngitung.",
        "thumbPill": "FILTER BASIS",
        "thumbCallout": "Mana nilai x yang lolos syarat basis?",
        "thumbMath": [r"\log_x(x+2)-3\log_x 2+1=0"],
        "thumbCta": "Gabungkan jadi satu log, beres!",
        "title": "Contoh Soal 15 · Persamaan Logaritma",
        "miniSoal": r"\log_x(x+2)-3\log_x 2+1=0",
        "question": [r"\log_x(x+2)-3\log_x 2+1=0"],
        "options": ["0", "1", "2", "3", "4"],
        "answer": "C",
        "beats": [
            {
                "kicker": "SOAL 15 · HLM 51",
                "title": "Variabel x muncul di basis lagi!",
                "subtitle": "Dari awal aja, opsi 0 dan 1 sudah pasti mustahil.",
                "prompt": "Solusi persamaan logaritma di atas adalah…",
                "voice": "Soal lima belas! Variabel eks ada di basis sekaligus di dalam log. Fun fact sebelum ngitung: opsi A nol dan opsi B satu udah pasti gugur karena syarat basis melarang keduanya. Yuk kita cek mana yang bener!",
            },
            {
                "kicker": "LANGKAH 1 · GABUNG SEMUA",
                "title": "Ubah ke basis x lalu satukan",
                "subtitle": "3 log 2 jadi log 2³ = log 8, dan 1 jadi log x dari x.",
                "rows": [
                    {"tex": r"\log_x(x+2) - \log_x 8 + \log_x x = 0", "lead": True},
                    {"tex": r"\log_x\!\left(\frac{x(x+2)}{8}\right) = 0"},
                ],
                "note": "Tambah jadi kali, kurang jadi bagi — rapi dalam satu log.",
                "voice": "Naikkan angka tiga jadi pangkat dua alias delapan, dan ubah angka satu jadi log eks dari eks. Sekarang semuanya satu basis! Tambah jadi kali, kurang jadi bagi, tinggal gabung jadi satu pecahan di dalam log.",
            },
            {
                "kicker": "LANGKAH 2 · FAKTORKAN",
                "title": "Balik ke pangkat: x⁰ = 1",
                "subtitle": "Berapa pun basis validnya, pangkat nol selalu satu.",
                "rows": [
                    {"tex": r"\frac{x(x+2)}{8} = x^0 = 1", "lead": True},
                    {"tex": r"x^2 + 2x - 8 = 0"},
                    {"tex": r"(x + 4)(x - 2) = 0"},
                ],
                "note": "Kandidat sementara: x = -4 atau x = 2.",
                "voice": "Balikin ke bentuk pangkat: eks pangkat nol itu satu. Kali silang dengan delapan, terus pindah ke kiri jadi eks kuadrat tambah dua eks kurang delapan sama dengan nol. Faktorkan, dapat kandidat minus empat dan dua.",
            },
            {
                "kicker": "LANGKAH 3 · CEK SYARAT BASIS",
                "title": "Saring di garis bilangan syarat!",
                "subtitle": "Basis wajib x > 0 dan x ≠ 1.",
                "compact": True,
                "numberLine": {
                    "title": "Syarat basis & numerus",
                    "domainTex": r"x > 0,\; x \neq 1",
                    "range": [-5, 4],
                    "regions": [{"from": 0, "to": 3.8}],
                    "boundaries": [
                        {"at": 0, "label": "0", "filled": False},
                        {"at": 1, "label": "1", "filled": False},
                    ],
                    "markers": [
                        {"at": -4, "label": "x = -4", "status": "fail"},
                        {"at": 2, "label": "x = 2", "status": "pass"},
                    ],
                },
                "checks": [
                    {"expr": r"x = 2", "status": "pass", "reason": "2 > 0, 2 ≠ 1, dan 2 + 2 = 4 > 0. Lolos!"},
                    {"expr": r"x = -4", "status": "fail", "reason": "Basis & numerus negatif. Gugur!"},
                ],
                "voice": "Sekarang kita saring di garis bilangan. Minus empat jelas jauh di kiri nol, langsung gugur karena basis dan numerusnya negatif. Sementara dua berada di daerah aman, bukan nol, bukan satu, dan bikin eks tambah dua jadi empat. Lolos sempurna!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Solusi validnya adalah 2",
                "subtitle": "Bonus: cepat juga kalau dicek dari opsi!",
                "answerBanner": {"label": "Jawaban C", "tex": r"x = 2"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Angka 0 dan 1 nggak pernah boleh jadi basis logaritma — coret dulu dari opsi pilihan ganda!",
                },
                "voice": "Jawabannya dua, opsi C! Trik kilatnya: tiap kali variabel eks duduk sebagai basis, langsung coret opsi nol, satu, atau bilangan negatif sebelum mulai menghitung. Hemat waktu banget!",
            },
        ],
        "seo": {
            "titles": [
                "Persamaan Logaritma dengan Basis x: Eliminasi Cepat | TKA SMA #15",
                "Gabung Tiga Suku Logaritma & Cek Syarat Basis #15 | UTBK-SNBT",
                "Latihan Persamaan Logaritma Basis Variabel | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan persamaan logaritma dengan variabel x sebagai basis untuk persiapan TKA SMA. "
                "Pelajari cara menggabungkan tiga suku logaritma menjadi satu persamaan kuadrat dan "
                "mengeliminasi opsi mustahil (0, 1, negatif) lebih cepat untuk Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Sifat pangkat, penjumlahan, pengurangan logaritma, aturan x⁰ = 1, pemfaktoran kuadrat, dan penyaringan syarat basis x > 0, x ≠ 1.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 15, hlm. 51.",
            "tags": "logaritma basis variabel, syarat basis logaritma, persamaan logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Sebelum ngitung, opsi A dan B udah auto gugur karena syarat basis! Simak langkah lengkapnya di soal #15. #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 15 & eliminasi cepat",
                "Ubah ke basis x dan gabungkan",
                "Balik ke pangkat x⁰ = 1 & faktorkan",
                "Uji syarat basis di garis bilangan",
                "Jawaban akhir dan trik kilat",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-16 (hlm. 51-52)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-16",
        "mode": "soal",
        "number": 16,
        "seriesBadgeLeft": "SOAL 16",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#4B4699",
        "thumbChip": "CONTOH SOAL 16",
        "thumbSubchip": "SOLUSI SMART",
        "thumbTitle": "Rumus Kilat x₁·x₂!",
        "thumbSubtitle": "Pakai jumlah akar Vieta, nggak perlu faktorkan pun jadi.",
        "thumbPill": "VIETA LOG",
        "thumbCallout": "Jangan ketipu hasil kali 2!",
        "thumbMath": [r"(\log_3 x)^2 - 3(\log_3 x) + 2 = 0"],
        "thumbCta": "Hasil kali x₁·x₂ cuma 10 detik",
        "title": "Contoh Soal 16 · Persamaan Logaritma",
        "miniSoal": r"(\log_3 x)^2 - 3(\log_3 x) + 2 = 0,\quad x_1 x_2 = ?",
        "question": [r"(\log_3 x)^2 - 3(\log_3 x) + 2 = 0", r"x_1 \cdot x_2 = \dots"],
        "options": ["2", "3", "8", "24", "27"],
        "answer": "E",
        "beats": [
            {
                "kicker": "SOAL 16 · HLM 51–52",
                "title": "Cari hasil kali akar tanpa ribet!",
                "subtitle": "Ini pola 3 (bentuk kuadrat log) yang paling sering keluar.",
                "prompt": "Jika x₁ dan x₂ adalah akar-akar persamaan di atas, maka nilai x₁ · x₂ adalah…",
                "voice": "Soal enam belas! Persamaan kuadrat versi logaritma yang jadi langganan ujian. Yang ditanya bukan akar satu-satu, tapi hasil kali eks satu dan eks dua. Ada cara kilat yang super enak dipakai!",
            },
            {
                "kicker": "LANGKAH 1 · PERMISALAN",
                "title": "Ubah ke bentuk kuadrat biasa",
                "subtitle": "Misalkan p = log₃ x supaya rapi dan enak dibaca.",
                "rows": [
                    {"label": "Misal", "tex": r"p = \log_3 x", "lead": True},
                    {"tex": r"p^2 - 3p + 2 = 0"},
                ],
                "note": "Nilai koefisien: a = 1, b = −3, dan c = 2.",
                "voice": "Misalkan pe sama dengan log tiga eks. Persamaannya langsung berubah jinak jadi pe kuadrat kurang tiga pe tambah dua sama dengan nol. A-nya satu, be-nya minus tiga, ce-nya dua.",
            },
            {
                "kicker": "LANGKAH 2 · JUMLAH AKAR VIETA",
                "title": "Pakai jumlah, bukan hasil kali!",
                "subtitle": "Karena di logaritma, penjumlahan berubah jadi perkalian.",
                "rows": [
                    {"tex": r"p_1 + p_2 = -\frac{b}{a} = -\frac{-3}{1} = 3", "lead": True},
                    {"tex": r"\log_3 x_1 + \log_3 x_2 = 3"},
                    {"tex": r"\log_3(x_1 \cdot x_2) = 3"},
                ],
                "trap": {
                    "title": "Jebakan Paling Sering!",
                    "text": "Jangan pakai p₁ · p₂ = c/a = 2 (opsi A). Log(x₁x₂) berasal dari penjumlahan p₁ + p₂!",
                },
                "voice": "Nah, ini triknya! Untuk mencari eks satu kali eks dua, kita justru pakai rumus jumlah akar pe satu tambah pe dua, yaitu minus be per aa, hasilnya tiga. Saat digabung, tambah berubah jadi kali di dalam satu log. Jangan ketipu pakai hasil kali pe ya!",
            },
            {
                "kicker": "LANGKAH 3 · BALIK KE PANGKAT",
                "title": "Satu langkah langsung ketemu 27",
                "subtitle": "Cek cepat lewat pemfaktoran: p = 2 (x = 9) dan p = 1 (x = 3).",
                "rows": [
                    {"tex": r"\log_3(x_1 \cdot x_2) = 3 \;\Rightarrow\; x_1 \cdot x_2 = 3^3 = 27", "lead": True},
                    {"label": "Cek manual", "tex": r"x_1 = 3^2 = 9,\; x_2 = 3^1 = 3 \;\Rightarrow\; 9 \cdot 3 = 27"},
                ],
                "note": "Cocok 100%, bahkan saat persamaan nanti susah difaktorkan!",
                "voice": "Tinggal balik ke pangkat: eks satu kali eks dua sama dengan tiga pangkat tiga, yaitu dua puluh tujuh. Kalau mau cek manual: akarnya sembilan dan tiga, dikali ya tetap dua puluh tujuh. Bedanya, cara Vieta tetap ampuh walau angka kuadratnya jelek.",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Hasil kalinya adalah 27!",
                "subtitle": "Bonus rumus cepat yang wajib disimpan.",
                "answerBanner": {"label": "Jawaban E", "tex": r"x_1 \cdot x_2 = 27"},
                "tip": {
                    "label": "SOLUSI SMART",
                    "text": "Untuk a(log_p x)² + b(log_p x) + c = 0 (akar real), langsung pakai x₁ · x₂ = p^(−b/a)!",
                },
                "voice": "Jawabannya dua puluh tujuh, opsi E! Simpan rumus cepat ini: untuk bentuk kuadrat log berbasis pe dengan akar real, hasil kali eks satu dan eks dua langsung pe pangkat minus be per aa. Praktis parah!",
            },
        ],
        "seo": {
            "titles": [
                "Rumus Cepat Hasil Kali Akar Persamaan Logaritma | TKA SMA #16",
                "Trik Vieta di Persamaan Kuadrat Logaritma #16 | UTBK-SNBT",
                "Soal Langganan Ujian: (log₃ x)² − 3(log₃ x) + 2 = 0 | TKA",
            ],
            "desc_intro": (
                "Latihan persamaan kuadrat logaritma yang sering keluar di ujian sekolah dan TKA SMA. "
                "Pelajari trik memakai jumlah akar Vieta untuk mendapatkan hasil kali x₁·x₂ tanpa perlu "
                "memfaktorkan satu per satu sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Permisalan persamaan kuadrat logaritma, hubungan Vieta p₁ + p₂ = −b/a, sifat penjumlahan logaritma menjadi perkalian, dan rumus cepat p^(−b/a).",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 16, hlm. 51–52.",
            "tags": "persamaan kuadrat logaritma, hasil kali akar logaritma, rumus vieta logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Kenapa mencari x₁·x₂ malah pakai p₁ + p₂? Cek rumus smart 10 detik di soal #16! #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 16",
                "Permisalan ke bentuk kuadrat",
                "Rumus jumlah akar Vieta & jebakan",
                "Balik ke pangkat & cek manual",
                "Jawaban akhir dan Solusi Smart",
            ],
        },
    },
    # ------------------------------------------------------------------
    # contoh-soal-17 (hlm. 52)
    # ------------------------------------------------------------------
    {
        "slug": "contoh-soal-17",
        "mode": "soal",
        "number": 17,
        "seriesBadgeLeft": "SOAL 17",
        "seriesBadgeRight": "PERSAMAAN LOG",
        "accent": "#B53F4B",
        "thumbChip": "CONTOH SOAL 17",
        "thumbSubchip": "PENUTUP SERI",
        "thumbTitle": "Awas Tanda Minus −b/a!",
        "thumbSubtitle": "Pangkat di numerus turun dulu, baru pakai trik soal #16.",
        "thumbPill": "COMBO KILAT",
        "thumbCallout": "Hasilnya 9 atau 1/9?",
        "thumbMath": [r"\log_3 x^{(2+\log_3 x)}=15"],
        "thumbCta": "Turunkan pangkatnya, langsung selesai",
        "title": "Contoh Soal 17 · Persamaan Logaritma",
        "miniSoal": r"\log_3 x^{(2+\log_3 x)} = 15",
        "question": [r"\log_3 x^{(2+\log_3 x)} = 15"],
        "options": [r"\frac{1}{9}", r"\frac{1}{3}", "1", "3", "9"],
        "answer": "A",
        "beats": [
            {
                "kicker": "SOAL 17 · HLM 52",
                "title": "Turunkan pangkat di dalam log!",
                "subtitle": "Setelah turun, langsung ketemu pola yang sama persis dengan soal 16.",
                "prompt": "Hasil kali akar-akar persamaan di atas adalah…",
                "voice": "Soal tujuh belas, penutup seri! Kelihatannya sangar karena ada pangkat berbentuk log di dalam log. Padahal begitu pangkatnya diturunkan, ini langsung jadi kembaran soal nomor enam belas. Gas!",
            },
            {
                "kicker": "LANGKAH 1 · TURUNKAN PANGKAT",
                "title": "Pindahkan pangkat ke depan log",
                "subtitle": "Pakai sifat log(xⁿ) = n · log x.",
                "rows": [
                    {"tex": r"(2 + \log_3 x)\cdot \log_3 x = 15", "lead": True},
                    {"tex": r"(\log_3 x)^2 + 2(\log_3 x) - 15 = 0"},
                ],
                "note": "Jangan lupa pindahkan angka 15 ke kiri agar ruas kanan = 0.",
                "voice": "Turunkan seluruh pangkat dua tambah log tiga eks ke depan. Kalikan masuk, terus pindahkan lima belas ke kiri. Jadinya log tiga eks kuadrat ditambah dua log tiga eks kurang lima belas sama dengan nol.",
            },
            {
                "kicker": "LANGKAH 2 · PERMISALAN",
                "title": "Cek koefisien dengan p = log₃ x",
                "subtitle": "Pastikan akarnya real (D = b² − 4ac > 0).",
                "rows": [
                    {"label": "Misal", "tex": r"p = \log_3 x", "lead": True},
                    {"tex": r"p^2 + 2p - 15 = 0"},
                    {"label": "Cek", "tex": r"D = 2^2 - 4(1)(-15) = 64 > 0"},
                ],
                "note": "a = 1, b = +2, c = −15. Dua akar real pasti ada.",
                "voice": "Misalkan pe sama dengan log tiga eks, dapat pe kuadrat tambah dua pe kurang lima belas sama dengan nol. Diskriminannya enam puluh empat, positif, jadi dua akar realnya pasti ada dan sah pakai Vieta.",
            },
            {
                "kicker": "LANGKAH 3 · RUMUS VIETA",
                "title": "Hati-hati tanda minus di −b/a!",
                "subtitle": "Satu tanda minus membedakan opsi A dan opsi E.",
                "rows": [
                    {"tex": r"p_1 + p_2 = -\frac{b}{a} = -\frac{2}{1} = -2", "lead": True},
                    {"tex": r"\log_3(x_1 \cdot x_2) = -2 \;\Rightarrow\; x_1 \cdot x_2 = 3^{-2} = \frac{1}{9}"},
                ],
                "trap": {
                    "title": "Jebakan Tanda Minus!",
                    "text": "Kalau lupa minus di −b/a, kamu dapat 3² = 9 dan ketipu pilih opsi E!",
                },
                "voice": "Masukkan ke rumus jumlah akar: minus be per aa itu minus dua per satu, yaitu minus dua! Jangan sampai tanda minusnya kececer di jalan ya, nanti malah dapat sembilan dan klik opsi E. Tiga pangkat minus dua itu sepersembilan!",
            },
            {
                "kicker": "HASIL AKHIR",
                "title": "Hasil kali akarnya 1/9!",
                "subtitle": "Semua soal 10 sampai 17 tuntas!",
                "answerBanner": {"label": "Jawaban A", "tex": r"\frac{1}{9}"},
                "tip": {
                    "label": "TRIK KILAT",
                    "text": "Pangkat negatif artinya pecahan: x₁·x₂ = 3^(−b/a) = 3^(−2) = 1/9. Cek tanda b sebelum jawab!",
                },
                "voice": "Jawabannya sepersembilan, opsi A! Mantap, seri persamaan logaritma dari materi sampai soal tujuh belas resmi kelar. Trik penutupnya: selalu double-check tanda minus di minus be per aa sebelum milih opsi!",
            },
        ],
        "seo": {
            "titles": [
                "Awas Minus −b/a! Hasil Kali Akar Logaritma | TKA SMA #17",
                "Sifat Pangkat + Vieta Persamaan Logaritma #17 | UTBK-SNBT",
                "Latihan Persamaan Kuadrat Logaritma Penutup | TKA Matematika",
            ],
            "desc_intro": (
                "Latihan soal persamaan logaritma penutup seri Contoh Soal & Pembahasan – 2 untuk persiapan TKA SMA. "
                "Menggabungkan sifat pangkat logaritma dengan trik jumlah akar Vieta dan pencegahan jebakan tanda negatif "
                "sebagai bekal Pengetahuan Kuantitatif UTBK-SNBT."
            ),
            "skills": "Menurunkan eksponen pada argumen logaritma, menyusun persamaan kuadrat log, verifikasi diskriminan, dan menerapkan x₁·x₂ = p^(−b/a) dengan pangkat negatif.",
            "source": "Bab 3 Logaritma, Contoh Soal & Pembahasan – 2, no. 17, hlm. 52.",
            "tags": "hasil kali akar logaritma, sifat pangkat logaritma, rumus vieta logaritma, latihan TKA SMA, TKA Matematika, UTBK SNBT, pengetahuan kuantitatif",
            "caption": "Sama persis polanya dengan soal #16, tapi satu tanda minus bikin hasilnya 1/9 bukan 9! #Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT",
            "timestamps_labels": [
                "Soal nomor 17",
                "Turunkan pangkat ke depan log",
                "Permisalan dan cek diskriminan",
                "Rumus Vieta & jebakan tanda minus",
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


def write_seo() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for item in LESSONS:
        slug = item["slug"]
        seo = item["seo"]
        lines_path = CHAPTER_DIR / slug / "audio" / "vo.lines.json"
        if not lines_path.exists():
            print(f"SKIP SEO {slug} (missing vo.lines.json)")
            continue
        vo_lines = json.loads(lines_path.read_text(encoding="utf-8"))
        ts_lines = []
        for idx, (ln, lbl) in enumerate(zip(vo_lines, seo["timestamps_labels"])):
            t = 0.0 if idx == 0 else ln["start"]
            ts_lines.append(f"{fmt_mmss(t)} {lbl}")

        titles_block = "\n".join(f"{i+1}. {t}" for i, t in enumerate(seo["titles"]))
        for t in seo["titles"]:
            assert len(t) <= 100, f"Title too long ({len(t)}): {t}"
            assert "<" not in t and ">" not in t, f"Invalid char in title: {t}"

        txt = f"""Opsi judul YouTube/Shorts

{titles_block}

Deskripsi YouTube

{seo['desc_intro']}

Keterampilan yang dilatih: {seo['skills']} Tebak jawabannya dulu sebelum pembahasan selesai.

#Logaritma #PersamaanLogaritma #TKASMA #UTBKSNBT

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


def print_still_times() -> None:
    for item in LESSONS:
        slug = item["slug"]
        lines_path = CHAPTER_DIR / slug / "audio" / "vo.lines.json"
        if not lines_path.exists():
            continue
        vo_lines = json.loads(lines_path.read_text(encoding="utf-8"))
        # Sample near the end of each beat (88%) so all reveals & SVG annotations are visible
        times = []
        for ln in vo_lines:
            t = ln["start"] + (ln["end"] - ln["start"]) * 0.88
            times.append(f"{t:.2f}")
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
