#!/usr/bin/env python3
"""build_bab05_latihan_batch3.py - Latihan Soal 5 No. 17-24 (Emerald Chalkboard & Tangerine, Azzam + Ardi)."""
from __future__ import annotations

from bab05_latihan_engine import run_batch_cli

THEME_KEY = "emerald"

SVG_ISO_17 = """
<svg class="diag-svg" viewBox="0 0 820 186" role="img" aria-label="Segitiga sama kaki dengan alas b, sisi miring s = b + 11">
  <polygon points="410,16 250,152 570,152" fill="#0c2e22" stroke="#34d399" stroke-width="5" stroke-linejoin="round"/>
  <line x1="410" y1="16" x2="410" y2="152" stroke="#fb923c" stroke-width="4" stroke-dasharray="9 7"/>
  <rect x="410" y="132" width="20" height="20" fill="none" stroke="#fb923c" stroke-width="3"/>
  <text x="292" y="82" text-anchor="end" fill="#f0fdf4" font-size="28" font-weight="850">s = 25</text>
  <text x="528" y="82" text-anchor="start" fill="#f0fdf4" font-size="28" font-weight="850">s = 25</text>
  <text x="424" y="102" text-anchor="start" fill="#fb923c" font-size="28" font-weight="850">t = 24</text>
  <text x="410" y="179" text-anchor="middle" fill="#34d399" font-size="28" font-weight="900">alas b = 14 (setengahnya 7)</text>
</svg>
""".strip()

SVG_SENG_18 = """
<svg class="diag-svg" viewBox="0 0 820 192" role="img" aria-label="Seng 80x60 dipotong x pada panjang dan lebar">
  <rect x="150" y="18" width="520" height="148" rx="8" fill="#341c0a" stroke="#fb923c" stroke-width="4" stroke-dasharray="10 7"/>
  <rect x="150" y="18" width="400" height="114" rx="8" fill="#0c2e22" stroke="#34d399" stroke-width="5"/>
  <text x="350" y="70" text-anchor="middle" fill="#f0fdf4" font-size="30" font-weight="900">(80 − x)(60 − x) = 2400</text>
  <text x="350" y="108" text-anchor="middle" fill="#34d399" font-size="25" font-weight="800">setengah luas awal</text>
  <text x="610" y="82" text-anchor="middle" fill="#fb923c" font-size="26" font-weight="900">−x</text>
  <text x="350" y="156" text-anchor="middle" fill="#fb923c" font-size="25" font-weight="900">dipotong x</text>
  <text x="410" y="186" text-anchor="middle" fill="#bbf7d0" font-size="23" font-weight="750">panjang awal 80 cm · lebar awal 60 cm</text>
</svg>
""".strip()

SVG_LAND_19 = """
<svg class="diag-svg" viewBox="0 0 820 180" role="img" aria-label="Tanah persegi panjang 15x12 meter dengan diagonal 3 akar 41">
  <rect x="200" y="20" width="420" height="132" rx="10" fill="#0c2e22" stroke="#34d399" stroke-width="5"/>
  <line x1="200" y1="152" x2="620" y2="20" stroke="#fb923c" stroke-width="6" stroke-linecap="round"/>
  <text x="410" y="176" text-anchor="middle" fill="#f0fdf4" font-size="26" font-weight="850">p = 5k = 15 m</text>
  <text x="184" y="96" text-anchor="end" fill="#f0fdf4" font-size="26" font-weight="850">l = 4k = 12 m</text>
  <rect x="330" y="54" width="160" height="44" rx="10" fill="#341c0a" stroke="#fb923c" stroke-width="2.5"/>
  <text x="410" y="85" text-anchor="middle" fill="#fb923c" font-size="25" font-weight="900">d = 3√41 m</text>
</svg>
""".strip()

QUESTIONS = [
    {
        "num": 17,
        "page": 110,
        "short_topic": "Luas Segitiga Sama Kaki",
        "title_lines": ["Segitiga", "Sama Kaki"],
        "problem_text": "Sisi terpendek <strong>+11 cm</strong> → sama sisi. Jika sisi terpendek <strong>−4 cm</strong> → keliling <strong>60 cm</strong>. Luas segitiga awal?",
        "problem_tex": "",
        "problem_chips": [r"b + 11 = s", r"(b - 4) + 2s = 60"],
        "problem_height": 346,
        "think_sec": 14.0,
        "options": [("A", r"75\text{ cm}^2"), ("B", r"84\text{ cm}^2"), ("C", r"154\text{ cm}^2"), ("D", r"168\text{ cm}^2"), ("E", r"192\text{ cm}^2")],
        "thumb_sub": "Ubah kalimat jadi tripel Pythagoras!",
        "thumb_tex": r"(7, \; 24, \; 25)",
        "hook_vo": "Soal cerita segitiga sama kaki yang berubah-ubah kayak mood teman sekelas. Bisa hitung luas awalnya dalam empat belas detik?",
        "emphasis": r"^(alas|empat|duapuluh|lima|tujuh|seratus|tripel|pythagoras|luas|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari alas b dan kaki s",
                "rows": [
                    {"tex": r"s = b + 11", "size": "lg", "color": "text"},
                    {"tex": r"(b - 4) + 2(b + 11) = 60", "size": "md", "color": "gold", "cue": "substitusi"},
                    {"tex": r"3b = 42 \implies b = 14, \;\; s = 25", "size": "md", "color": "accent", "cue": "empat"},
                ],
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Sisi kaki sama dengan alas tambah sebelas. Substitusi ke kalimat keliling enam puluh: tiga be sama dengan empat puluh dua, jadi alas empat belas dan kaki dua puluh lima.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Tinggi pakai tripel Pythagoras!",
                "rows": [
                    {"tex": r"t = \sqrt{25^2 - 7^2} = 24\text{ cm}", "size": "lg", "color": "gold"},
                ],
                "svg_extra": SVG_ISO_17,
                "trap": "Alasnya 14 cm, jadi yang masuk Pythagoras itu setengahnya, yaitu 7 cm!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Bagi dua alasnya jadi tujuh. Eh langsung inget tripel tujuh, dua puluh empat, dua puluh lima! Jadi tingginya langsung dua puluh empat senti.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Hitung luas segitiga awal",
                "rows": [
                    {"tex": r"L = \frac{1}{2} \times 14 \times 24 = 168\text{ cm}^2", "size": "lg", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"168\text{ cm}^2",
                "trick": "Hafal 4 tripel sakti: (3,4,5), (5,12,13), (7,24,25), (8,15,17).",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Luasnya setengah kali empat belas kali dua puluh empat, sama dengan seratus enam puluh delapan senti meter persegi. Jadi jawabannya de. Trik kilat: tripel tujuh, dua puluh empat, dua puluh lima bikin kamu nggak perlu ngitung akar!",
            },
        ],
        "seo_titles": [
            "Soal Cerita Luas Segitiga Sama Kaki | Latihan TKA Matematika SMA",
            "Model Aljabar & Tripel Pythagoras | Latihan Penalaran Matematika UTBK-SNBT",
            "Menentukan Luas Segitiga dari Keliling | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih pemodelan aljabar pada soal cerita segitiga sama kaki yang dipadukan dengan tripel Pythagoras untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Keterampilan menerjemahkan kalimat menjadi persamaan ini juga sangat sering diuji di Penalaran Matematika UTBK-SNBT.",
        "seo_summary": "Kamu akan menyusun dua persamaan dari kondisi perubahan sisi, mencari alas dan kaki segitiga, lalu menghitung tinggi dengan tripel (7, 24, 25).",
        "seo_tags": "soal cerita segitiga, sama kaki, tripel pythagoras, TKA Matematika SMA, UTBK SNBT, penalaran matematika, ujian sekolah SMA",
        "tiktok_cap": "Jangan hitung akar 625−49 manual! Langsung pakai tripel (7, 24, 25). #MatematikaSMA #Pythagoras #UTBKSNBT",
    },
    {
        "num": 18,
        "page": 110,
        "short_topic": "Seng Dipotong Setengah Luas",
        "title_lines": ["Potong Seng", "Setengah Luas"],
        "problem_text": "Seng <strong>80 × 60 cm</strong> dipotong panjang & lebarnya sama besar (<strong>x</strong>) hingga luasnya jadi <strong>setengah</strong> semula. Nilai <strong>x</strong>?",
        "problem_tex": r"(80 - x)(60 - x) = 2400",
        "problem_math_size": "md",
        "options": [("A", r"10\text{ cm}"), ("B", r"20\text{ cm}"), ("C", r"25\text{ cm}"), ("D", r"30\text{ cm}"), ("E", r"40\text{ cm}")],
        "thumb_sub": "Cek cepat langsung dari opsi!",
        "thumb_tex": r"(80-x)(60-x)=2400",
        "hook_vo": "Irfan mau motong seng delapan puluh kali enam puluh biar luasnya jadi setengahnya. Berapa senti yang dipotong? Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(duapuluh|seratus|enam|empat|nol|setengah|kali|seng|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Susun model luas baru",
                "rows": [
                    {"tex": r"L_{\text{baru}} = \frac{1}{2}(80 \times 60) = 2400", "size": "md", "color": "gold"},
                ],
                "svg_extra": SVG_SENG_18,
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Luas awal empat ribu delapan ratus, jadi setengahnya dua ribu empat ratus. Sisi barunya delapan puluh kurang eks dan enam puluh kurang eks.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Selesaikan persamaan kuadrat",
                "rows": [
                    {"tex": r"4800 - 140x + x^2 = 2400", "size": "md", "color": "text"},
                    {"tex": r"x^2 - 140x + 2400 = 0", "size": "lg", "color": "gold", "cue": "seratus"},
                    {"tex": r"(x - 20)(x - 120) = 0", "size": "lg", "color": "accent", "cue": "faktorkan"},
                ],
                "trap": "x = 120 mustahil ya — masak lebar seng 60 cm dipotong 120 cm!",
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Rapikan jadi eks kuadrat kurang seratus empat puluh eks tambah dua ribu empat ratus sama dengan nol. Faktorkan dapat dua puluh atau seratus dua puluh. Masa seng enam puluh senti mau dipotong seratus dua puluh? Nanti malah hilang semua!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Trik uji opsi super cepat!",
                "rows": [
                    {"tex": r"x = 20 \implies 60 \times 40 = 2400 \;\checkmark", "size": "lg", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"20\text{ cm}",
                "trick": "Pada soal pilihan ganda, langsung coba opsi: 80−20=60, 60−20=40, kaliin 2400!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jadi eks sama dengan dua puluh senti meter, jawabannya be. Trik kilat: di ujian pilihan ganda, langsung uji opsi! Dua puluh kasih enam puluh kali empat puluh, pas banget dua ribu empat ratus.",
            },
        ],
        "seo_titles": [
            "Soal Cerita Persamaan Kuadrat Luas Seng | Latihan TKA Matematika SMA",
            "Trik Uji Opsi Soal Luas Persegi Panjang | Latihan UTBK-SNBT",
            "Aplikasi Persamaan Kuadrat Luas Dipotong | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini membahas pemodelan soal cerita luas persegi panjang yang dipotong sama besar dengan persamaan kuadrat untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Pendekatan logis sekaligus strategi uji opsi juga sangat efisien untuk Penalaran Matematika UTBK-SNBT.",
        "seo_summary": "Kamu akan menyusun persamaan (80 − x)(60 − x) = 2400, membuang akar yang tidak masuk akal, dan menguasai cek cepat lewat opsi.",
        "seo_tags": "soal cerita persamaan kuadrat, luas persegi panjang, penalaran matematika, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Masak seng 60 cm mau dipotong 120 cm? Cek alasan logis + trik uji opsi cepatnya! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 19,
        "page": 111,
        "short_topic": "Diagonal Tanah dari Perbandingan",
        "title_lines": ["Diagonal Tanah", "Rasio 5 : 4"],
        "problem_text": "Tanah persegi panjang berluas <strong>180 m²</strong> dengan perbandingan panjang dan lebar <strong>5 : 4</strong>. Panjang <strong>diagonalnya</strong> adalah ....",
        "problem_tex": r"p : l = 5 : 4, \quad p \cdot l = 180",
        "problem_math_size": "md",
        "options": [("A", r"9\text{ m}"), ("B", r"3\sqrt{41}\text{ m}"), ("C", r"6\sqrt{41}\text{ m}"), ("D", r"9\sqrt{41}\text{ m}"), ("E", r"81\text{ m}")],
        "thumb_sub": "Jangan lupa kaliin lagi ke rasio!",
        "thumb_tex": r"d = \sqrt{p^2 + l^2}",
        "hook_vo": "Tanah berluas seratus delapan puluh dengan rasio sisi lima banding empat. Berapa panjang diagonalnya? Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(tiga|lima|empat|duabelas|limabelas|diagonal|akar|empatpuluh|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cari pengali rasio k",
                "rows": [
                    {"tex": r"p = 5k, \quad l = 4k", "size": "lg", "color": "text"},
                    {"tex": r"(5k)(4k) = 20k^2 = 180", "size": "lg", "color": "gold", "cue": "duapuluh"},
                    {"tex": r"k^2 = 9 \implies k = 3", "size": "xl", "color": "accent", "cue": "tiga"},
                ],
                "trap": "Luas pakai k²! Jangan tulis 9k = 180 ya, yang benar 20k² = 180.",
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Misalkan panjang lima ka dan lebar empat ka. Luasnya dua puluh ka kuadrat sama dengan seratus delapan puluh. Bagi dua puluh dapat ka kuadrat sembilan, berarti ka sama dengan tiga.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Sisi asli & diagonal",
                "rows": [
                    {"tex": r"d = k\sqrt{5^2 + 4^2} = 3\sqrt{41}\text{ m}", "size": "lg", "color": "accent"},
                ],
                "svg_extra": SVG_LAND_19,
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Nggak usah kuadratin lima belas dan dua belas! Langsung aja tarik faktor ka keluar: tiga kali akar lima kuadrat tambah empat kuadrat, jadi tiga akar empat puluh satu meter.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Super cepat pakai faktor k!",
                "rows": [
                    {"tex": r"d = 3\sqrt{25 + 16} = 3\sqrt{41}\text{ m}", "size": "lg", "color": "gold"},
                ],
                "answer_letter": "B",
                "answer_text": r"3\sqrt{41}\text{ m}",
                "trick": "Diagonal rasio 5 : 4 selalu sama dengan k√41 — hitung di angka kecil saja!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jadi panjang diagonalnya tiga akar empat puluh satu meter, jawabannya be. Trik kilat: hitung Pythagoras di angka rasio kecil dulu baru dikali ka biar bebas angka gede!",
            },
        ],
        "seo_titles": [
            "Diagonal Persegi Panjang dari Rasio & Luas | Latihan TKA Matematika SMA",
            "Trik Hitung Diagonal di Angka Kecil | Latihan Penalaran Matematika UTBK-SNBT",
            "Aplikasi Rasio Sisi & Pythagoras | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menghitung diagonal persegi panjang dari perbandingan sisi dan luas tanpa menghitung kuadrat angka besar untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Strategi penyederhanaan faktor skala ini juga sangat bermanfaat di Penalaran Matematika UTBK-SNBT.",
        "seo_summary": "Kamu akan mencari faktor pengali k dari 20k² = 180 lalu langsung menghitung d = k√(5² + 4²) dengan cepat.",
        "seo_tags": "diagonal persegi panjang, perbandingan sisi, pythagoras, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan kuadratin 15 dan 12! Keluarkan k=3 dulu, langsung dapet 3√41. #MatematikaSMA #Pythagoras #UTBKSNBT",
    },
    {
        "num": 20,
        "page": 111,
        "short_topic": "Dua Mobil & Redaksi Typo Buku",
        "title_lines": ["Kecepatan", "Dua Mobil"],
        "problem_text": "Dua mobil menempuh <strong>450 km</strong>. Mobil kedua lebih cepat <strong>15 km/jam</strong> dan <strong>1 jam</strong> lebih singkat. <strong>Selisih kecepatannya?</strong>",
        "problem_tex": r"v_2 = v_1 + 15, \quad t_1 - t_2 = 1",
        "problem_math_size": "md",
        "options": [("A", r"10\text{ km/jam}"), ("B", r"15\text{ km/jam}"), ("C", r"20\text{ km/jam}"), ("D", r"25\text{ km/jam}"), ("E", r"30\text{ km/jam}")],
        "thumb_sub": "Baca pertanyaan akhirnya baik-baik!",
        "thumb_tex": r"v_2 - v_1 = \; ?",
        "hook_vo": "Baca baik-baik sebelum ngitung! Mobil kedua lebih cepat lima belas kilometer per jam. Ditanya selisih kecepatannya. Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(limabelas|selisih|tujuh|sembilan|membaca|kalimat|baca|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cek dulu pertanyaan akhirnya!",
                "rows": [
                    {"tex": r"v_2 = v_1 + 15", "size": "xl", "color": "gold"},
                    {"tex": r"v_2 - v_1 = 15\text{ km/jam}", "size": "xl", "color": "accent", "cue": "limabelas"},
                ],
                "trap": "Redaksi buku agak ketukar, maksudnya mobil kedua 15 km/jam lebih cepat dari mobil pertama!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Wkwk ini plot twist paling lucu di bab lima! Soal udah bilang mobil kedua lebih cepat lima belas kilometer per jam, eh yang ditanya malah selisih kecepatannya. Ya langsung lima belas!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Buktikan juga v₁ dan v₂ aslinya",
                "rows": [
                    {"tex": r"\frac{450}{v_1} - \frac{450}{v_1 + 15} = 1", "size": "lg", "color": "text"},
                    {"tex": r"v_1(v_1 + 15) = 6750", "size": "lg", "color": "gold", "cue": "enam"},
                    {"tex": r"v_1 = 75, \quad v_2 = 90\text{ km/jam}", "size": "lg", "color": "accent", "cue": "tujuh"},
                ],
                "scribble": {"target": 2, "kind": "underline"},
                "vo": "Tapi biar sah sebagai pecinta matematika, kita tetap hitung aslinya. Persamaan waktu kasih ve satu kali ve satu tambah lima belas sama dengan enam ribu tujuh ratus lima puluh. Pas di angka tujuh puluh lima dan sembilan puluh!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cocok 100%!",
                "rows": [
                    {"tex": r"90 - 75 = 15\text{ km/jam}", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"15\text{ km/jam}",
                "trick": "Selalu baca kalimat pertanyaan paling akhir dulu sebelum mulai bongkar rumus!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Sembilan puluh kurang tujuh puluh lima tetap lima belas kilometer per jam. Jadi jawabannya be. Trik kilat: selalu baca kalimat tanya paling ujung dulu, siapa tahu jawabannya udah nyempil di soal!",
            },
        ],
        "seo_titles": [
            "Soal Cerita Kecepatan & Jebakan Baca Soal | Latihan TKA Matematika SMA",
            "Model Waktu-Kecepatan Dua Mobil | Latihan Penalaran Matematika UTBK-SNBT",
            "Aplikasi Persamaan Kuadrat Jarak Kecepatan | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih ketelitian membaca soal cerita jarak, kecepatan, dan waktu serta menyusun model persamaan kuadratnya untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Kebiasaan membaca kalimat tanya terlebih dahulu juga sangat penting di Penalaran Matematika UTBK-SNBT.",
        "seo_summary": "Selain menjawab langsung pertanyaan selisih kecepatan, kamu juga akan membuktikan kecepatan masing-masing mobil dari model 450/v₁ − 450/(v₁+15) = 1.",
        "seo_tags": "soal cerita kecepatan, persamaan kuadrat, jebakan baca soal, TKA Matematika SMA, UTBK SNBT, penalaran matematika, ujian sekolah SMA",
        "tiktok_cap": "Udah capek bikin persamaan, eh ternyata jawabannya udah disebut di kalimat soal! #MatematikaSMA #UTBKSNBT",
    },
    {
        "num": 21,
        "page": 111,
        "short_topic": "Himpunan Bagian dari Akar Kembar",
        "title_lines": ["Akar Kembar &", "Himpunan Bagian"],
        "problem_text": "Jika persamaan berikut mempunyai <strong>akar kembar</strong>, banyaknya <strong>himpunan bagian</strong> dari HP <strong>p</strong> = ....",
        "problem_tex": r"18x^2 - 3px + p = 0",
        "options": [("A", r"0"), ("B", r"1"), ("C", r"2"), ("D", r"3"), ("E", r"4")],
        "thumb_sub": "Jangan berhenti di nilai p saja!",
        "thumb_tex": r"D = 0 \implies 2^{n(HP)}",
        "hook_vo": "Akar kembar lalu ditanya banyak himpunan bagian dari himpunan penyelesaiannya. Jangan berhenti di tengah! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(kembar|nol|delapan|dua|empat|himpunan|bagian|diskriminan|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Syarat akar kembar: D = 0",
                "rows": [
                    {"tex": r"(-3p)^2 - 4(18)(p) = 0", "size": "lg", "color": "text"},
                    {"tex": r"9p^2 - 72p = 0", "size": "xl", "color": "gold", "cue": "sembilan"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Akar kembar artinya diskriminan sama dengan nol. Minus tiga pe kuadrat kurang empat kali delapan belas kali pe, hasilnya sembilan pe kuadrat kurang tujuh puluh dua pe sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Jangan coret huruf p!",
                "rows": [
                    {"tex": r"9p(p - 8) = 0", "size": "xl", "color": "accent"},
                    {"tex": r"p = 0 \quad \text{atau} \quad p = 8", "size": "lg", "color": "gold", "cue": "nol"},
                ],
                "trap": "Kalau nekat bagi p, solusi p = 0 bakal kabur dan jawabanmu jadi salah!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Nah ini jebakan klasik: jangan bagi dengan pe! Faktorkan keluar sembilan pe, supaya dua-duanya ketangkap: pe sama dengan nol atau pe sama dengan delapan.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Hitung banyak himpunan bagian",
                "rows": [
                    {"tex": r"HP = \{0, 8\} \implies n = 2", "size": "lg", "color": "text"},
                    {"tex": r"\text{Himpunan bagian} = 2^n = 2^2 = 4", "size": "md", "color": "accent", "cue": "empat"},
                ],
                "answer_letter": "E",
                "answer_text": r"4",
                "trick": "Awas soal kombo! Nilai p ada 2, himpunan bagiannya 2² = 4 (termasuk himpunan kosong).",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Himpunan penyelesaiannya berisi dua anggota, nol dan delapan. Banyak himpunan bagian itu dua pangkat jumlah anggota, jadi dua pangkat dua sama dengan empat. Jawabannya ee. Trik kilat: jangan pernah coret variabel yang bisa bernilai nol!",
            },
        ],
        "seo_titles": [
            "Akar Kembar & Banyak Himpunan Bagian | Latihan TKA Matematika SMA",
            "Jebakan Coret Variabel p di D = 0 | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Syarat Diskriminan Akar Kembar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih penyelesaian syarat akar kembar D = 0 yang digabungkan dengan konsep himpunan bagian untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Menghindari kesalahan mencoret variabel bernilai nol juga sangat penting di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan memfaktorkan 9p² − 72p = 0 sehingga p = 0 tidak hilang, lalu menghitung banyak himpunan bagian menggunakan rumus 2ⁿ.",
        "seo_tags": "akar kembar, diskriminan nol, himpunan bagian, persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Sekali nekat bagi p, solusi p = 0 langsung kabur! Plus inget rumus 2ⁿ himpunan bagian. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 22,
        "page": 111,
        "short_topic": "Dua Akar Sama pada Koefisien (1−k)",
        "title_lines": ["Dua Akar", "Yang Sama"],
        "problem_text": "Nilai <strong>k</strong> agar persamaan berikut mempunyai <strong>dua akar yang sama</strong> adalah ....",
        "problem_tex": r"(1 - k)x^2 + 4x - 1 = 0",
        "options": [("A", r"-5"), ("B", r"-3"), ("C", r"-1"), ("D", r"5"), ("E", r"6")],
        "thumb_sub": "Awas minus kali minus pada D = 0!",
        "thumb_tex": r"D = b^2 - 4ac = 0",
        "hook_vo": "Dua akar yang sama pada persamaan satu kurang ka eks kuadrat. Hati-hati tanda minus! Bisa cari ka dalam dua belas detik?",
        "emphasis": r"^(lima|enambelas|empat|duapuluh|minus|positif|sama|ka|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Identifikasi a, b, dan c",
                "rows": [
                    {"tex": r"a = 1 - k, \quad b = 4, \quad c = -1", "size": "lg", "color": "gold"},
                    {"tex": r"D = 4^2 - 4(1 - k)(-1) = 0", "size": "lg", "color": "text", "cue": "masukkan"},
                ],
                "trap": "Tanda minus di c = −1 langsung ketemu minus 4 di depan jadi +4!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Catat dulu: aa itu satu kurang ka, be empat, dan ce minus satu. Masukkan ke diskriminan sama dengan nol. Minus empat kali minus satu itu jadi positif empat ya!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Buka kurung & selesaikan",
                "rows": [
                    {"tex": r"16 + 4(1 - k) = 0", "size": "xl", "color": "text"},
                    {"tex": r"20 - 4k = 0", "size": "xl", "color": "accent", "cue": "dua"},
                ],
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Enam belas tambah empat dikurang empat ka sama dengan nol. Rapikan jadi dua puluh kurang empat ka sama dengan nol.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cek cepat k ≠ 1!",
                "rows": [
                    {"tex": r"4k = 20 \implies k = 5", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"5",
                "trick": "Kalikan −4 dengan c dulu sebelum menyentuh kurung (1 − k), biar anti salah tanda.",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Bagi empat dapat ka sama dengan lima, dan aman nggak nolkan koefisien depan. Jadi jawabannya de. Trik kilat: beresin perkalian minus empat kali ce duluan sebelum buka kurung!",
            },
        ],
        "seo_titles": [
            "Cari Nilai k untuk Dua Akar Sama | Latihan TKA Matematika SMA",
            "Hati-hati Tanda pada D = b²−4ac = 0 | Latihan UTBK-SNBT",
            "Syarat Akar Kembar Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih perhitungan syarat diskriminan D = 0 ketika koefisien x² dan konstanta mengandung tanda negatif untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Ketelitian tanda seperti ini menjaga akurasi nilai pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan memproses tanda ganda −4(1 − k)(−1) dengan aman untuk memperoleh nilai k tanpa salah tanda.",
        "seo_tags": "dua akar sama, akar kembar, diskriminan, nilai k, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan buru-buru buka kurung! Kaliin dulu −4 dengan −1 biar aman dari salah tanda. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 23,
        "page": 111,
        "short_topic": "Batas a untuk Akar Real",
        "title_lines": ["Batas Nilai a", "Akar Real"],
        "problem_text": "Persamaan berikut mempunyai <strong>akar-akar yang real</strong> jika nilai <strong>a</strong> memenuhi ....",
        "problem_tex": r"x^2 + (2a - 1)x + (a^2 - 3a - 4) = 0",
        "problem_math_size": "md",
        "options": [
            ("A", r"a \ge 1\frac{5}{8}"),
            ("B", r"a \ge 2\frac{5}{8}"),
            ("C", r"a \ge -2\frac{1}{8}"),
            ("D", r"a \le 2\frac{5}{8}"),
            ("E", r"a \le -2\frac{1}{8}"),
        ],
        "thumb_sub": "4a²-nya ternyata langsung lenyap!",
        "thumb_tex": r"D = b^2 - 4ac \ge 0",
        "hook_vo": "Persamaannya kelihatan panjang banget, tapi ternyata huruf aa kuadratnya bakal ilang sendiri! Bisa cari batas aa dalam dua belas detik?",
        "emphasis": r"^(real|delapan|tujuh|belas|dua|seperdelapan|lenyap|aa|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Syarat akar real: D ≥ 0",
                "rows": [
                    {"tex": r"(2a - 1)^2 - 4(1)(a^2 - 3a - 4) \ge 0", "size": "sm", "color": "text"},
                    {"tex": r"(4a^2 - 4a + 1) - (4a^2 - 12a - 16) \ge 0", "size": "sm", "color": "gold", "cue": "bongkar"},
                ],
                "trap": "Hati-hati tanda minus di luar kurung: −(−12a) jadi +12a dan −(−16) jadi +16!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Akar real berarti diskriminan minimal nol, pakai tanda lebih besar sama dengan ya! Bongkar kedua bagian, dan awas tanda minus di depan kurung kedua membalik semua tanda di dalamnya.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "4a² langsung saling coret!",
                "rows": [
                    {"tex": r"8a + 17 \ge 0", "size": "xl", "color": "accent"},
                    {"tex": r"8a \ge -17 \implies a \ge -\frac{17}{8}", "size": "lg", "color": "gold", "cue": "pindah"},
                ],
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Empat aa kuadrat kurang empat aa kuadrat langsung lenyap! Sisa delapan aa ditambah tujuh belas lebih besar sama dengan nol. Jadi aa lebih besar sama dengan minus tujuh belas per delapan.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Ubah ke pecahan campuran",
                "rows": [
                    {"tex": r"-\frac{17}{8} = -2\frac{1}{8} \implies a \ge -2\frac{1}{8}", "size": "lg", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"a \ge -2\frac{1}{8}",
                "note": "Catatan: opsi D di buku mengalami salah karakter font (seharusnya tanda ≤).",
                "trick": "Kata 'akar real' selalu pakai ≥ (boleh kembar), bukan > saja!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Ubah ke pecahan campuran jadi minus dua seperdelapan, tandanya lebih besar sama dengan. Jawabannya ce. Trik kilat: kalau dibilang akar real tanpa kata berbeda, wajib pakai tanda sama dengan!",
            },
        ],
        "seo_titles": [
            "Batas Nilai a agar Akar Real (D ≥ 0) | Latihan TKA Matematika SMA",
            "Trik Sederhanakan Diskriminan Panjang | Latihan UTBK-SNBT",
            "Pertidaksamaan Diskriminan Akar Real | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menghitung batas nilai parameter agar persamaan kuadrat memiliki akar real dengan syarat D ≥ 0 untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Ketelitian tanda distribusi negatif juga krusial pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan melihat bagaimana suku 4a² saling meniadakan sehingga pertidaksamaan menyusut menjadi 8a + 17 ≥ 0.",
        "seo_tags": "akar real, diskriminan >= 0, batas nilai a, persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Kelihatannya panjang, padahal 4a² langsung lenyap! Awas tanda minus di kurung kedua. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 24,
        "page": 112,
        "short_topic": "Batas k pada Pecahan Kuadrat",
        "title_lines": ["Rentang Nilai k", "Pecahan"],
        "problem_text": "Persamaan berikut mempunyai <strong>akar-akar nyata (real)</strong>. Batas nilai <strong>k</strong> adalah ....",
        "problem_tex": r"\frac{x^2 - 3x + 3}{x - 2} = k",
        "options": [
            ("A", r"k \le -3 \text{ atau } k \ge 1"),
            ("B", r"k \le -1 \text{ atau } k \ge 3"),
            ("C", r"-3 \le k \le 1"),
            ("D", r"-1 \le k \le 3"),
            ("E", r"-1 < k < 3"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Kali silang lalu pakai D ≥ 0!",
        "thumb_tex": r"\frac{x^2 - 3x + 3}{x - 2} = k",
        "hook_vo": "Pecahan kuadrat sama dengan ka punya akar nyata. Ini tipe langganan ujian! Bisa cari rentang ka dalam dua belas detik?",
        "emphasis": r"^(ka|nyata|minus|satu|tiga|garis|bilangan|luar|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Kali silang & susun x",
                "rows": [
                    {"tex": r"x^2 - 3x + 3 = k(x - 2)", "size": "lg", "color": "text"},
                    {"tex": r"x^2 - (3 + k)x + (3 + 2k) = 0", "size": "md", "color": "accent", "cue": "rapikan"},
                ],
                "note": "Ini persamaan (bukan pertidaksamaan), jadi aman kali silang dengan syarat x ≠ 2.",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Karena ini persamaan, aman banget kali silang! Pindah semua ke kiri dan kelompokkan koefisien eks jadi minus tiga tambah ka, konstantanya tiga tambah dua ka.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Pasang syarat D ≥ 0",
                "rows": [
                    {"tex": r"(3 + k)^2 - 4(3 + 2k) \ge 0", "size": "lg", "color": "text"},
                    {"tex": r"k^2 - 2k - 3 \ge 0", "size": "xl", "color": "gold", "cue": "rapikan"},
                    {"tex": r"(k + 1)(k - 3) \ge 0", "size": "xl", "color": "accent", "cue": "faktorkan"},
                ],
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Akar nyata artinya diskriminan minimal nol. Bongkar kuadratnya, dapet ka kuadrat kurang dua ka kurang tiga lebih besar sama dengan nol. Faktorkan jadi ka tambah satu kali ka kurang tiga.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Tanda ≥ → ambil bagian luar!",
                "rows": [
                    {"tex": r"k \le -1 \quad \text{atau} \quad k \ge 3", "size": "lg", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"k \le -1 \text{ atau } k \ge 3",
                "trap": "Tanda ≥ dengan koefisien k² positif hasilnya 'atau' (pinggir), bukan diapit di tengah!",
                "trick": "Tanda ≥ positif → 'atau' (area luar); tanda ≤ positif → 'diapit' (area tengah).",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Karena tanda lebih besar sama dengan nol, ambil daerah luar alias kata atau: ka kurang dari sama dengan minus satu atau ka lebih besar sama dengan tiga. Jawabannya be. Trik kilat: cek x = 2 nggak jadi akar persamaan baru, jadi aman tanpa bolong!",
            },
        ],
        "seo_titles": [
            "Rentang Nilai k Pecahan Kuadrat (D ≥ 0) | Latihan TKA Matematika SMA",
            "Batas Nilai Fungsi Rasional Kuadrat | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Syarat Akar Nyata Persamaan Pecahan | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara mencari rentang nilai k pada persamaan pecahan kuadrat yang memiliki akar nyata menggunakan diskriminan D ≥ 0 untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Teknik menentukan daerah nilai ini juga sangat berguna di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan mengubah persamaan pecahan menjadi bentuk kuadrat dalam x, menyusun D ≥ 0, dan menentukan daerah 'atau' dengan tepat.",
        "seo_tags": "persamaan pecahan kuadrat, rentang nilai k, diskriminan >= 0, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Soal langganan ujian! Tanda ≥ dengan k² positif selalu ambil bagian luar ('atau'). #PersamaanKuadrat #MatematikaSMA",
    },
]

if __name__ == "__main__":
    run_batch_cli(QUESTIONS, THEME_KEY, __doc__ or "")
