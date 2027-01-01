#!/usr/bin/env python3
"""build_bab05_latihan_batch5.py - Latihan Soal 5 No. 33-40 (Bronze Atelier & Electric Teal, Azzam + Ardi)."""
from __future__ import annotations

from bab05_latihan_engine import run_batch_cli

THEME_KEY = "bronze"

SVG_SCALE_36 = """
<svg class="diag-svg" viewBox="0 0 820 198" role="img" aria-label="Trik cepat akar 2 kali lipat mengalikan koefisien dengan 1, 2, dan 4">
  <text x="150" y="40" text-anchor="middle" fill="#fde68a" font-size="25" font-weight="800">koef x²</text>
  <text x="410" y="40" text-anchor="middle" fill="#fde68a" font-size="25" font-weight="800">koef x</text>
  <text x="670" y="40" text-anchor="middle" fill="#fde68a" font-size="25" font-weight="800">konstanta</text>
  <rect x="70" y="54" width="160" height="54" rx="14" fill="#120e09" stroke="#4d3a24" stroke-width="3"/>
  <rect x="330" y="54" width="160" height="54" rx="14" fill="#120e09" stroke="#4d3a24" stroke-width="3"/>
  <rect x="590" y="54" width="160" height="54" rx="14" fill="#120e09" stroke="#4d3a24" stroke-width="3"/>
  <text x="150" y="92" text-anchor="middle" fill="#fffbeb" font-size="34" font-weight="900">1</text>
  <text x="410" y="92" text-anchor="middle" fill="#fffbeb" font-size="34" font-weight="900">8</text>
  <text x="670" y="92" text-anchor="middle" fill="#fffbeb" font-size="34" font-weight="900">10</text>
  <text x="150" y="135" text-anchor="middle" fill="#f59e0b" font-size="26" font-weight="900">× 2⁰ = ×1</text>
  <text x="410" y="135" text-anchor="middle" fill="#f59e0b" font-size="26" font-weight="900">× 2¹ = ×2</text>
  <text x="670" y="135" text-anchor="middle" fill="#f59e0b" font-size="26" font-weight="900">× 2² = ×4</text>
  <rect x="70" y="146" width="160" height="48" rx="12" fill="#0b2c28" stroke="#2dd4bf" stroke-width="3"/>
  <rect x="330" y="146" width="160" height="48" rx="12" fill="#0b2c28" stroke="#2dd4bf" stroke-width="3"/>
  <rect x="590" y="146" width="160" height="48" rx="12" fill="#0b2c28" stroke="#2dd4bf" stroke-width="3"/>
  <text x="150" y="180" text-anchor="middle" fill="#2dd4bf" font-size="32" font-weight="900">1</text>
  <text x="410" y="180" text-anchor="middle" fill="#2dd4bf" font-size="32" font-weight="900">16</text>
  <text x="670" y="180" text-anchor="middle" fill="#2dd4bf" font-size="32" font-weight="900">40</text>
</svg>
""".strip()

QUESTIONS = [
    {
        "num": 33,
        "page": 113,
        "short_topic": "Akar Baru Dua Lebih Besar",
        "title_lines": ["PKB Akar", "Tambah 2"],
        "problem_text": "Persamaan kuadrat yang akar-akarnya <strong>dua lebih besar</strong> dari akar persamaan berikut adalah ....",
        "problem_tex": r"3x^2 - 12x + 2 = 0",
        "options": [
            ("A", r"3x^2 - 24x + 38 = 0"),
            ("B", r"3x^2 + 24x + 38 = 0"),
            ("C", r"3x^2 - 24x - 38 = 0"),
            ("D", r"3x^2 - 24x + 24 = 0"),
            ("E", r"3x^2 - 24x - 24 = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Pakai trik invers: ganti x jadi x − 2!",
        "thumb_tex": r"x \longrightarrow x - 2",
        "hook_vo": "Bikin persamaan kuadrat baru yang akarnya dua lebih besar. Jangan tambah dua, tapi kurang dua! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(kurang|dua|tiga|duapuluh|empat|tigapuluh|delapan|invers|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Balik arah: ganti x → x − 2",
                "rows": [
                    {"tex": r"y = x + 2 \implies x = y - 2", "size": "lg", "color": "gold"},
                    {"tex": r"3(x - 2)^2 - 12(x - 2) + 2 = 0", "size": "md", "color": "accent", "cue": "substitusi"},
                ],
                "trap": "Salah kaprah klasik: akar +2 itu substitusinya (x − 2), bukan (x + 2)!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Trik kilat persamaan kuadrat baru selalu kebalik! Akar dua lebih besar berarti substitusi eks dengan eks kurang dua.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Bongkar pelan & teliti",
                "rows": [
                    {"tex": r"3(x^2 - 4x + 4) - 12x + 24 + 2 = 0", "size": "sm", "color": "text"},
                    {"tex": r"3x^2 - 12x + 12 - 12x + 26 = 0", "size": "md", "color": "gold", "cue": "gabung"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Bongkar kuadratnya lalu kali tiga: tiga eks kuadrat kurang dua belas eks tambah dua belas. Belakangnya kurang dua belas eks tambah dua puluh enam.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Gabung suku sejenis",
                "rows": [
                    {"tex": r"3x^2 - 24x + 38 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "A",
                "answer_text": r"3x^2 - 24x + 38 = 0",
                "trick": "Akar baru (x + k) → langsung substitusi x diganti (x − k) di persamaan awal!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Gabungkan jadi tiga eks kuadrat kurang dua puluh empat eks tambah tiga puluh delapan sama dengan nol. Jawabannya aa. Trik kilat: geser kanan berarti substitusi minus!",
            },
        ],
        "seo_titles": [
            "Persamaan Kuadrat Baru Akar Tambah 2 | Latihan TKA Matematika SMA",
            "Trik Substitusi Invers PKB | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Menyusun PKB dari Akar (x₁+2, x₂+2) | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menyusun persamaan kuadrat baru yang akarnya dua lebih besar menggunakan metode substitusi invers untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Strategi substitusi cepat ini sangat hemat waktu pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan mengganti x menjadi (x − 2) secara langsung tanpa mencari nilai jumlah dan hasil kali akar baru secara terpisah.",
        "seo_tags": "persamaan kuadrat baru, substitusi invers, akar tambah 2, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Awas kebalik! Akar baru +2 berarti masukinnya (x − 2), bukan (x + 2). #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 34,
        "page": 113,
        "short_topic": "Bandingkan PKB dengan y = x + 3",
        "title_lines": ["Cocokkan Dua", "Persamaan"],
        "problem_text": "Akar <strong>y² − 2y + a = 0</strong> adalah <strong>3 lebih besar</strong> dari akar <strong>x² − bx − 32 = 0</strong>. Nilai <strong>a + b</strong>?",
        "problem_tex": r"y = x + 3",
        "options": [("A", r"-9"), ("B", r"11"), ("C", r"-39"), ("D", r"23"), ("E", r"-7")],
        "thumb_sub": "Substitusi langsung y = x + 3!",
        "thumb_tex": r"(x+3)^2 - 2(x+3) + a = 0",
        "hook_vo": "Akar persamaan ye tiga lebih besar dari akar persamaan eks. Tinggal ganti ye jadi eks tambah tiga! Bisa cari aa tambah be dalam dua belas detik?",
        "emphasis": r"^(tiga|empat|minus|tigapuluh|lima|sembilan|aa|be|cocokkan|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi y = x + 3",
                "rows": [
                    {"tex": r"(x + 3)^2 - 2(x + 3) + a = 0", "size": "md", "color": "text"},
                    {"tex": r"x^2 + 6x + 9 - 2x - 6 + a = 0", "size": "md", "color": "gold", "cue": "bongkar"},
                    {"tex": r"x^2 + 4x + (a + 3) = 0", "size": "xl", "color": "accent", "cue": "rapikan"},
                ],
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Di sini justru enak banget karena langsung tertulis ye sama dengan eks tambah tiga. Masukkan ke persamaan ye, bongkar dan rapikan jadi eks kuadrat tambah empat eks tambah aa tambah tiga.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Cocokkan dengan x² − bx − 32 = 0",
                "rows": [
                    {"tex": r"-b = 4 \implies b = -4", "size": "lg", "color": "gold"},
                    {"tex": r"a + 3 = -32 \implies a = -35", "size": "lg", "color": "accent", "cue": "tiga"},
                ],
                "trap": "Hati-hati tanda minus di depan b! −b = 4 artinya b = −4, bukan +4.",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Samakan koefisiennya! Minus be sama dengan empat, jadi be minus empat. Lalu aa tambah tiga sama dengan minus tiga puluh dua, jadi aa minus tiga puluh lima.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Jumlahkan a + b",
                "rows": [
                    {"tex": r"a + b = -35 + (-4) = -39", "size": "lg", "color": "accent"},
                ],
                "answer_letter": "C",
                "answer_text": r"-39",
                "trick": "Kalau y sudah dalam x (y = x + 3), substitusi langsung bikin variabel langsung sama!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jumlahkan minus tiga puluh lima tambah minus empat, hasilnya minus tiga puluh sembilan. Jawabannya ce. Trik kilat: cocokkan koefisien satu per satu dengan tanda minusnya!",
            },
        ],
        "seo_titles": [
            "Menentukan a + b Dua Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Substitusi Langsung y = x + 3 | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Hubungan Akar Dua Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara mencocokkan koefisien dua persamaan kuadrat ketika akar persamaan satu tiga lebih besar dari lainnya untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Manipulasi substitusi langsung seperti ini sangat praktis untuk Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan mengganti y dengan x + 3 agar kedua persamaan sama-sama dalam x, lalu membaca nilai a dan b secara akurat.",
        "seo_tags": "persamaan kuadrat baru, hubungan dua persamaan, nilai a+b, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Nggak usah pakai rumus Vieta panjang! Ganti y = x + 3, langsung cocokin koefisiennya. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 35,
        "page": 114,
        "short_topic": "PKB Akar (p+2) dan (q+2)",
        "title_lines": ["PKB Akar", "(p+2), (q+2)"],
        "problem_text": "Jika <strong>p, q</strong> akar persamaan berikut, maka persamaan baru yang akarnya <strong>(p + 2)</strong> dan <strong>(q + 2)</strong> adalah ....",
        "problem_tex": r"3x^2 - 2x - 5 = 0",
        "options": [
            ("A", r"3x^2 - 11x + 14 = 0"),
            ("B", r"3x^2 - 14x + 11 = 0"),
            ("C", r"x^2 - 14x + 11 = 0"),
            ("D", r"x^2 + 9x + 14 = 0"),
            ("E", r"x^2 - 9x + 14 = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Ganti x jadi x − 2, selesai!",
        "thumb_tex": r"3(x-2)^2 - 2(x-2) - 5 = 0",
        "hook_vo": "Akar baru pe tambah dua dan ki tambah dua. Koefisien depannya tetap tiga! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(tiga|empat|sebelas|duabelas|minus|invers|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi x → x − 2",
                "rows": [
                    {"tex": r"3(x - 2)^2 - 2(x - 2) - 5 = 0", "size": "md", "color": "accent"},
                ],
                "note": "Geser akar +2 tidak mengubah koefisien x², jadi pasti tetap 3x²!",
                "scribble": {"target": 0, "kind": "underline"},
                "vo": "Ganti eks dengan eks kurang dua! Oh iya, menggeser akar nggak ngubah koefisien eks kuadrat, jadi otomatis opsi ce, de, dan ee udah gugur duluan!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Bongkar & gabungkan",
                "rows": [
                    {"tex": r"3(x^2 - 4x + 4) - 2x + 4 - 5 = 0", "size": "sm", "color": "text"},
                    {"tex": r"3x^2 - 12x + 12 - 2x - 1 = 0", "size": "md", "color": "gold", "cue": "kali"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Bongkar pelan: tiga eks kuadrat kurang dua belas eks tambah dua belas, lalu kurang dua eks kurang satu.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Rapikan suku akhir!",
                "rows": [
                    {"tex": r"3x^2 - 14x + 11 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"3x^2 - 14x + 11 = 0",
                "trick": "Eliminasi opsi langsung: pergeseran akar (x + k) selalu mempertahankan koefisien a!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Gabungkan dapat tiga eks kuadrat kurang empat belas eks tambah sebelas sama dengan nol. Jawabannya be. Trik kilat: cek dulu koefisien depan di opsi buat langsung coret pilihan palsu!",
            },
        ],
        "seo_titles": [
            "PKB Akar (p+2) dan (q+2) | Latihan TKA Matematika SMA",
            "Trik Eliminasi Koefisien Tetap PKB | Latihan UTBK-SNBT",
            "Menyusun Persamaan Kuadrat Baru | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih penyusunan persamaan kuadrat baru berakar (p + 2) dan (q + 2) menggunakan substitusi invers untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Memahami sifat koefisien tetap membantu mengeliminasi opsi salah dengan cepat di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan langsung mencoret tiga opsi yang salah koefisien depan, lalu mengganti x dengan (x − 2) hingga memperoleh bentuk akhir.",
        "seo_tags": "persamaan kuadrat baru, akar p+2 q+2, substitusi invers, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Trik kilat: geser akar nggak ubah koefisien x², langsung gugurin 3 opsi sekaligus! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 36,
        "page": 114,
        "short_topic": "Trik Skala Akar Dua Kali Lipat",
        "title_lines": ["Akar 2× Lipat", "Kali 1, 2, 4"],
        "problem_text": "Persamaan kuadrat yang akar-akarnya <strong>dua kali</strong> dari akar persamaan berikut adalah ....",
        "problem_tex": r"x^2 + 8x + 10 = 0",
        "options": [
            ("A", r"x^2 + 16x + 20 = 0"),
            ("B", r"x^2 + 16x + 40 = 0"),
            ("C", r"x^2 + 16x + 80 = 0"),
            ("D", r"x^2 + 16x + 120 = 0"),
            ("E", r"x^2 + 16x + 160 = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Cukup kali koefisien dengan 1, 2, 4!",
        "thumb_tex": r"\times 2^0, \;\; \times 2^1, \;\; \times 2^2",
        "hook_vo": "Akar baru dua kali lipat dari persamaan ini. Nggak usah tulis pecahan, cukup kali satu, dua, empat! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(dua|empat|enambelas|empatpuluh|skala|pangkat|konstanta|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Mengapa dikali 1, 2, 4?",
                "rows": [
                    {"tex": r"\left(\frac{x}{2}\right)^2 + 8\left(\frac{x}{2}\right) + 10 = 0", "size": "md", "color": "text"},
                    {"tex": r"x^2 + 16x + 40 = 0 \quad (\times 4)", "size": "lg", "color": "accent", "cue": "empat"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Ganti eks jadi eks per dua, lalu kalikan semua suku dengan empat. Hasilnya otomatis koefisien pertama kali satu, tengah kali dua, belakang kali empat!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Hafalkan tabel cepat ini!",
                "rows": [
                    {"tex": r"\text{Akar } k\text{ kali} \implies (a,\; k b,\; k^2 c)", "size": "md", "color": "gold"},
                ],
                "svg_extra": SVG_SCALE_36,
                "trap": "Jebakan klasik: mengira konstanta juga dikali 2 jadi 20 (opsi A), padahal dikali 2² = 4!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Lihat polanya: satu tetap satu, delapan kali dua jadi enam belas, sepuluh kali empat jadi empat puluh. Jangan sampai kejebak kali dua jadi dua puluh ya!",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "3 detik beres!",
                "rows": [
                    {"tex": r"x^2 + 16x + 40 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "B",
                "answer_text": r"x^2 + 16x + 40 = 0",
                "trick": "Akar k kali lipat → kalikan koefisien berturut-turut dengan 1, k, dan k²!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Jawabannya be. Trik kilat: mau bikin akar ka kali lipat, tinggal kali satu, ka, ka kuadrat dari depan ke belakang!",
            },
        ],
        "seo_titles": [
            "Trik Cepat PKB Akar 2 Kali Lipat (1, 2, 4) | Latihan TKA Matematika SMA",
            "Rumus Skala Akar (a, kb, k²c) | Latihan UTBK-SNBT",
            "Persamaan Kuadrat Baru Akar 2x | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini membagikan trik skala koefisien (1, k, k²) untuk menyusun persamaan kuadrat baru yang akarnya dua kali lipat bagi persiapan TKA Matematika SMA dan ujian sekolah SMA. Rumus instan ini membantu menghindari jebakan dan menghemat waktu di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan melihat asal rumus dari substitusi x → x/2 lalu langsung menguasai pola pengali 1, 2, dan 4.",
        "seo_tags": "persamaan kuadrat baru, akar 2 kali lipat, rumus cepat pkb, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan kejebak 10×2 = 20! Akar 2× lipat pengalinya 1, 2, dan 4! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 37,
        "page": 114,
        "short_topic": "Dua Persamaan Selisih Satu Akar 3",
        "title_lines": ["Selisih Akar", "Tiga Satuan"],
        "problem_text": "Salah satu akar <strong>x² − 3x − 2p = 0</strong> adalah <strong>3 lebih besar</strong> dari salah satu akar <strong>x² − 3x + p = 0</strong>. Bilangan asli <strong>p</strong>?",
        "problem_tex": r"r \text{ dan } r + 3",
        "options": [("A", r"1"), ("B", r"2"), ("C", r"3"), ("D", r"4"), ("E", r"5")],
        "thumb_sub": "Kurangkan langsung biar r² hilang!",
        "thumb_tex": r"6r - 3p = 0 \implies r = \frac{p}{2}",
        "hook_vo": "Salah satu akar persamaan kiri tiga lebih besar dari akar persamaan kanan. Cari bilangan asli pe dalam dua belas detik!",
        "emphasis": r"^(tiga|enam|dua|asli|nol|kurangkan|setengah|pe|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi r dan r + 3",
                "rows": [
                    {"tex": r"r^2 - 3r + p = 0", "size": "lg", "color": "text"},
                    {"tex": r"(r + 3)^2 - 3(r + 3) - 2p = 0", "size": "md", "color": "gold", "cue": "masukkan"},
                    {"tex": r"r^2 + 3r - 2p = 0", "size": "lg", "color": "accent", "cue": "rapikan"},
                ],
                "scribble": {"target": 2, "kind": "underline"},
                "vo": "Misalkan akar persamaan kedua itu er, berarti akar persamaan pertama er tambah tiga. Bongkar er tambah tiga kuadrat, jadi er kuadrat tambah tiga er kurang dua pe sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Kurangkan untuk hilangkan r²!",
                "rows": [
                    {"tex": r"(r^2 + 3r - 2p) - (r^2 - 3r + p) = 0", "size": "sm", "color": "text"},
                    {"tex": r"6r - 3p = 0 \implies r = \frac{p}{2}", "size": "xl", "color": "accent", "cue": "enam"},
                ],
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Langsung kurangkan kedua persamaan biar er kuadratnya hilang! Sisa enam er kurang tiga pe sama dengan nol, berarti er sama dengan pe per dua.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Pilih p bilangan asli",
                "rows": [
                    {"tex": r"\left(\frac{p}{2}\right)^2 - 3\left(\frac{p}{2}\right) + p = 0", "size": "md", "color": "text"},
                    {"tex": r"p^2 - 2p = 0 \implies p = 2", "size": "xl", "color": "accent", "cue": "dua"},
                ],
                "answer_letter": "B",
                "answer_text": r"2",
                "trap": "Nol bukan bilangan asli, jadi dari p(p − 2) = 0 ambil p = 2!",
                "trick": "Dua persamaan koefisien x² sama? Selalu eliminasi r² dengan mengurangkan!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Masukkan er sama dengan pe per dua ke persamaan pertama, dapet pe kuadrat kurang dua pe sama dengan nol. Karena bilangan asli nggak termasuk nol, pilih pe sama dengan dua. Jawabannya be. Trik kilat: kurangkan dua persamaan untuk langsung membunuh suku kuadrat!",
            },
        ],
        "seo_titles": [
            "Satu Akar 3 Lebih Besar dari Persamaan Lain | Latihan TKA Matematika SMA",
            "Eliminasi r² Dua Persamaan Kuadrat | Latihan UTBK-SNBT",
            "Menentukan Bilangan Asli p dari Akar | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menghilangkan suku kuadrat saat membandingkan akar dua persamaan kuadrat yang berselisih tiga untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Eliminasi aljabar seperti ini juga sering dipakai di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan memisalkan kedua akar sebagai r dan r + 3, mengurangkan kedua persamaan hingga mendapat r = p/2, lalu menentukan bilangan asli p.",
        "seo_tags": "dua persamaan kuadrat, selisih akar, eliminasi kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Ketemu r² di dua persamaan? Kurangkan aja biar r²-nya lenyap, langsung dapet r = p/2! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 38,
        "page": 114,
        "short_topic": "Cocokkan Dua Persamaan Skala 2×",
        "title_lines": ["Skala 2× Lipat", "Cari a + b"],
        "problem_text": "Akar <strong>x² + 5x + a = 0</strong> adalah <strong>dua kali</strong> akar <strong>2x² + bx − 3 = 0</strong>. Nilai <strong>a + b</strong> adalah ....",
        "problem_tex": r"\times 1, \;\; \times 2, \;\; \times 4",
        "options": [("A", r"2"), ("B", r"1"), ("C", r"-1"), ("D", r"-2"), ("E", r"-3")],
        "thumb_sub": "Pakai trik 1, 2, 4 lalu bagi 2!",
        "thumb_tex": r"x^2 + bx - 6 = 0",
        "hook_vo": "Akar persamaan pertama dua kali lipat akar persamaan kedua. Langsung pakai trik satu dua empat! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(dua|empat|enam|lima|minus|satu|skala|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Kalikan persamaan kedua (1, 2, 4)",
                "rows": [
                    {"tex": r"2x^2 + bx - 3 = 0", "size": "lg", "color": "text"},
                    {"tex": r"2x^2 + 2bx - 12 = 0 \quad (\times 1,\; 2,\; 4)", "size": "md", "color": "gold", "cue": "kali"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Gunakan trik skala dua kali lipat di persamaan kedua: kali satu, dua, dan empat! Jadi dua eks kuadrat tambah dua be eks kurang dua belas sama dengan nol.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Bagi 2 biar koefisien x² sama!",
                "rows": [
                    {"tex": r"x^2 + bx - 6 = 0", "size": "xl", "color": "accent"},
                    {"tex": r"x^2 + 5x + a = 0", "size": "lg", "color": "text"},
                ],
                "trap": "Wajib samakan koefisien x² jadi 1 dulu sebelum mencocokkan nilai a dan b!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Bagi semua dengan dua supaya depannya sama-sama satu! Tinggal eks kuadrat tambah be eks kurang enam sama dengan nol.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cocokkan langsung a dan b",
                "rows": [
                    {"tex": r"b = 5, \quad a = -6", "size": "xl", "color": "gold"},
                    {"tex": r"a + b = -6 + 5 = -1", "size": "xl", "color": "accent", "cue": "minus"},
                ],
                "answer_letter": "C",
                "answer_text": r"-1",
                "trick": "Setelah skala (1, k, k²), selalu normalkan koefisien x² sebelum cocokkan a dan b.",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Cocokkan! Be langsung lima, dan aa minus enam. Jumlahkan hasilnya minus satu, jawabannya ce. Trik kilat: jangan pernah lupa bagi koefisien depan sebelum membandingkan dua persamaan!",
            },
        ],
        "seo_titles": [
            "Trik 1-2-4 Akar Dua Kali Lipat | Latihan TKA Matematika SMA",
            "Cocokkan Nilai a + b Dua Persamaan | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Persamaan Kuadrat Baru Akar 2× | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih kombinasi trik skala akar 2 kali lipat (1, 2, 4) dengan penyamaan koefisien x² untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Strategi perbandingan koefisien cepat ini sangat membantu di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan mengubah persamaan kedua dengan pola 1, 2, 4, membaginya dengan 2, lalu langsung membaca nilai a dan b.",
        "seo_tags": "persamaan kuadrat baru, akar 2 kali lipat, nilai a+b, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Kali (1, 2, 4), bagi 2, cocokin! Cuma 3 langkah langsung dapet a + b. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 39,
        "page": 114,
        "short_topic": "PKB Berakar a dan b (Transformasi 3x−1)",
        "title_lines": ["Transformasi", "Akar 3x − 1"],
        "problem_text": "Akar <strong>x² + bx − 50 = 0</strong> adalah <strong>1 lebih kecil</strong> dari <strong>3 kali</strong> akar <strong>x² + x + a = 0</strong>. PKB berakar <strong>a</strong> dan <strong>b</strong>?",
        "problem_tex": r"y = 3x - 1 \implies x = \frac{y + 1}{3}",
        "problem_math_size": "md",
        "options": [
            ("A", r"x^2 - x - 30 = 0"),
            ("B", r"x^2 + x - 30 = 0"),
            ("C", r"x^2 - 5x - 6 = 0"),
            ("D", r"x^2 + 5x - 6 = 0"),
            ("E", r"x^2 - 6x + 5 = 0"),
        ],
        "options_layout": "stack",
        "think_sec": 15.0,
        "thumb_sub": "Invers: tambah 1 dulu, baru bagi 3!",
        "thumb_tex": r"a = -6, \;\; b = 5",
        "hook_vo": "Akar barunya tiga eks kurang satu, lalu bikin persamaan baru dari aa dan be! Bisa selesaikan dalam lima belas detik?",
        "emphasis": r"^(invers|tiga|lima|enam|minus|tigapuluh|satu|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Substitusi balik x = (y + 1)/3",
                "rows": [
                    {"tex": r"\left(\frac{y+1}{3}\right)^2 + \left(\frac{y+1}{3}\right) + a = 0", "size": "sm", "color": "text"},
                    {"tex": r"(y + 1)^2 + 3(y + 1) + 9a = 0", "size": "md", "color": "gold", "cue": "kali"},
                    {"tex": r"y^2 + 5y + (4 + 9a) = 0", "size": "lg", "color": "accent", "cue": "rapikan"},
                ],
                "scribble": {"target": 2, "kind": "underline"},
                "vo": "Dari ye sama dengan tiga eks kurang satu, balik jadi eks sama dengan ye tambah satu bagi tiga. Masukkan lalu kali sembilan, dapet ye kuadrat tambah lima ye tambah empat tambah sembilan aa.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Cocokkan dengan y² + by − 50 = 0",
                "rows": [
                    {"tex": r"b = 5", "size": "xl", "color": "gold"},
                    {"tex": r"4 + 9a = -50 \implies 9a = -54 \implies a = -6", "size": "sm", "color": "accent", "cue": "enam"},
                ],
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Cocokkan! Be langsung lima. Lalu empat tambah sembilan aa sama dengan minus lima puluh, jadi sembilan aa minus lima puluh empat, ketemu aa minus enam.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Susun PKB berakar −6 dan 5",
                "rows": [
                    {"tex": r"(x + 6)(x - 5) = 0", "size": "lg", "color": "text"},
                    {"tex": r"x^2 + x - 30 = 0", "size": "xl", "color": "accent", "cue": "gabung"},
                ],
                "answer_letter": "B",
                "answer_text": r"x^2 + x - 30 = 0",
                "trap": "Hati-hati tanda! Akar −6 dan +5 faktornya (x + 6)(x − 5), jadi tengahnya +x, bukan −x.",
                "trick": "Susun PKB langsung dari (x − a)(x − b) = 0 kalau akarnya bulat kecil!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Bikin persamaan baru dari akar minus enam dan lima: eks tambah enam kali eks kurang lima, jadi eks kuadrat tambah eks kurang tiga puluh sama dengan nol. Jawabannya be!",
            },
        ],
        "seo_titles": [
            "PKB Transformasi Linear 3x − 1 | Latihan TKA Matematika SMA",
            "Cari Nilai a & b lalu Susun PKB | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Invers Akar Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih transformasi linear akar persamaan kuadrat y = 3x − 1 dengan substitusi invers untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Penyusunan dua tahap seperti ini sering menguji ketelitian tanda pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan mengganti x = (y + 1)/3, menentukan a = −6 dan b = 5 lewat pencocokan koefisien, lalu menyusun persamaan kuadrat baru berakar a dan b.",
        "seo_tags": "persamaan kuadrat baru, transformasi akar, substitusi invers, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Urutan invers y = 3x − 1: tambah 1 dulu, baru bagi 3! Hati-hati tanda tengah PKB akhirnya. #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 40,
        "page": 115,
        "short_topic": "PKB Berakar a/b dan b/a",
        "title_lines": ["PKB Akar", "a/b dan b/a"],
        "problem_text": "Jika <strong>a, b</strong> akar <strong>2x² + 3x − 2 = 0</strong>, persamaan kuadrat baru dengan akar <strong>a/b</strong> dan <strong>b/a</strong> adalah ....",
        "problem_tex": r"\frac{a}{b} \;\text{ dan }\; \frac{b}{a}",
        "options": [
            ("A", r"4x^2 + x + 1 = 0"),
            ("B", r"4x^2 + 15x + 1 = 0"),
            ("C", r"4x^2 + 17x + 1 = 0"),
            ("D", r"x^2 + 4x + 1 = 0"),
            ("E", r"4x^2 + 17x + 4 = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Cek cepat: hasil kalinya pasti 1!",
        "thumb_tex": r"\frac{a}{b} \cdot \frac{b}{a} = 1 \implies A = C",
        "hook_vo": "Akar baru aa per be dan be per aa. Lihat hasil kalinya pasti satu, jadi ujung depan dan belakang wajib sama! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(satu|ujung|depan|belakang|empat|tujuhbelas|tujuh|belas|simetris|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Trik eliminasi: P_baru = 1!",
                "rows": [
                    {"tex": r"P_{\text{baru}} = \frac{a}{b} \cdot \frac{b}{a} = 1", "size": "lg", "color": "gold"},
                    {"tex": r"\text{Ujung depan} = \text{ujung belakang!}", "size": "md", "color": "accent", "cue": "ujung"},
                ],
                "note": "Langsung gugurkan opsi A, B, dan C — tersisa D (1, 1) atau E (4, 4)!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Sebelum hitung apa pun, kali kedua akar barunya pasti satu! Artinya koefisien depan dan belakang wajib kembar. Opsi aa, be, ce langsung gugur berjamaah!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Hitung jumlah akar baru",
                "rows": [
                    {"tex": r"a + b = -\frac{3}{2}, \quad ab = -1", "size": "lg", "color": "text"},
                    {"tex": r"S_{\text{baru}} = \frac{a^2 + b^2}{ab} = \frac{\frac{9}{4} + 2}{-1} = -\frac{17}{4}", "size": "md", "color": "accent", "cue": "tujuh"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Sekarang cari jumlahnya: aa kuadrat tambah be kuadrat dibagi aa be. Sembilan per empat tambah dua dibagi minus satu, hasilnya minus tujuh belas per empat.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Masukkan ke x² − Sx + P = 0",
                "rows": [
                    {"tex": r"x^2 + \frac{17}{4}x + 1 = 0", "size": "lg", "color": "text"},
                    {"tex": r"4x^2 + 17x + 4 = 0 \;\; (\times 4)", "size": "xl", "color": "accent", "cue": "empat"},
                ],
                "answer_letter": "E",
                "answer_text": r"4x^2 + 17x + 4 = 0",
                "trick": "Akar a/b dan b/a selalu menghasilkan persamaan simetris (A = C) — bahkan di soal ini persamaannya bisa difaktorkan: akar ½ dan −2!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Masukkan lalu kali empat: empat eks kuadrat tambah tujuh belas eks tambah empat sama dengan nol. Jawabannya ee. Trik kilat: cek hasil kali akar dulu buat gugurin opsi palsu!",
            },
        ],
        "seo_titles": [
            "PKB Akar a/b dan b/a (Simetris A = C) | Latihan TKA Matematika SMA",
            "Trik Eliminasi Hasil Kali Akar = 1 | Latihan UTBK-SNBT",
            "Menyusun Persamaan Kuadrat Baru Pecahan | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menyusun persamaan kuadrat baru berakar a/b dan b/a sekaligus trik eliminasi opsi simetris untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Strategi mengecek hasil kali akar lebih dulu sangat menghemat waktu pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan menggugurkan tiga opsi dengan sifat P = 1 lalu menghitung jumlah akar baru secara akurat.",
        "seo_tags": "persamaan kuadrat baru, akar a/b dan b/a, eliminasi opsi, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Hasil kali (a/b)·(b/a) = 1 bikin opsi A, B, C langsung gugur! #PersamaanKuadrat #MatematikaSMA #UTBKSNBT",
    },
]

if __name__ == "__main__":
    run_batch_cli(QUESTIONS, THEME_KEY, __doc__ or "")
