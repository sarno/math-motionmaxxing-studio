#!/usr/bin/env python3
"""build_bab05_latihan_batch6.py - Latihan Soal 5 No. 41-43 (Prism Graphite & Neon Lime-Fuchsia, Azzam + Ardi)."""
from __future__ import annotations

from bab05_latihan_engine import run_batch_cli

THEME_KEY = "prism"

QUESTIONS = [
    {
        "num": 41,
        "page": 115,
        "short_topic": "PKB Akar (x₁+x₂) dan (x₁·x₂) (Typo Buku)",
        "title_lines": ["Awas Typo", "Tanda Kurang!"],
        "problem_text": "Akar <strong>x² + bx + c = 0</strong> adalah <strong>x₁, x₂</strong>. Soal buku tertulis akar baru <strong>(x₁+x₂)</strong> dan <strong>(x₁−x₂)</strong>. Cek mana yang benar!",
        "problem_tex": r"x^2 + bx + c = 0",
        "options": [
            ("A", r"x^2 + bcx + b - c = 0"),
            ("B", r"x^2 - bcx - b + c = 0"),
            ("C", r"x^2 + (b - c)x + bc = 0"),
            ("D", r"x^2 + (b - c)x - bc = 0"),
            ("E", r"x^2 - (b - c)x + bc = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Simbol '−' seharusnya '·' (kali)!",
        "thumb_tex": r"(x + b)(x - c) = 0",
        "hook_vo": "Hati-hati, soal nomor empat puluh satu ini ada salah cetak simbol di buku! Bisa ketemu mana yang salah dalam dua belas detik?",
        "emphasis": r"^(minus|kali|be|ce|typo|salah|cetak|faktor|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Cek bukti di opsi kunci D",
                "rows": [
                    {"tex": r"x^2 + (b - c)x - bc = 0", "size": "lg", "color": "text"},
                    {"tex": r"(x + b)(x - c) = 0", "size": "xl", "color": "gold", "cue": "faktorkan"},
                    {"tex": r"\text{Akar: } -b \;\text{ dan }\; c", "size": "lg", "color": "accent", "cue": "minus"},
                ],
                "scribble": {"target": 2, "kind": "oval"},
                "vo": "Ayo kita bedah opsi kunci de! Kalau difaktorkan jadi eks tambah be kali eks kurang ce. Jadi akar-akarnya minus be dan ce.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Bandingkan dengan Vieta!",
                "rows": [
                    {"tex": r"x_1 + x_2 = -b", "size": "xl", "color": "accent"},
                    {"tex": r"x_1 \cdot x_2 = c \quad (\text{bukan } x_1 - x_2!)", "size": "lg", "color": "gold", "cue": "bukan"},
                ],
                "trap": "Salah cetak buku: tanda kurang '−' pada (x₁ − x₂) seharusnya tanda kali '·' (x₁ · x₂)!",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Nah ketahuan deh! Minus be itu jumlah akar, sedangkan ce itu hasil kali akar, bukan selisih akar! Ternyata buku salah cetak tanda kurang yang harusnya tanda kali.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "PKB dari (x₁+x₂) & (x₁·x₂)",
                "rows": [
                    {"tex": r"S = -b + c, \quad P = (-b)(c) = -bc", "size": "md", "color": "text"},
                    {"tex": r"x^2 + (b - c)x - bc = 0", "size": "lg", "color": "accent", "cue": "hasilnya"},
                ],
                "answer_letter": "D*",
                "answer_text": r"x^2 + (b - c)x - bc = 0",
                "trick": "Kalau ketemu soal aneh, faktorkan opsi kuncinya buat cek apakah ada salah cetak simbol!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Dengan akar minus be dan ce, persamaannya eks kuadrat tambah be kurang ce eks kurang be ce sama dengan nol. Jawabannya de untuk versi yang benar! Trik kilat: kalau soal terasa janggal, bongkar balik opsi jawabannya.",
            },
        ],
        "seo_titles": [
            "PKB Akar (x₁+x₂) dan (x₁·x₂) & Cek Typo Buku | Latihan TKA Matematika SMA",
            "Membongkar Salah Cetak Soal PKB | Latihan UTBK-SNBT",
            "Sifat Jumlah & Kali Akar ke PKB | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih cara menyusun persamaan kuadrat baru dari jumlah dan hasil kali akar sekaligus membuktikan salah cetak simbol pada soal buku untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Kebiasaan memverifikasi hasil secara aljabar sangat membantu di Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan memfaktorkan opsi kunci D untuk membuktikan bahwa akar kedua seharusnya x₁·x₂ = c, bukan selisih x₁ − x₂.",
        "seo_tags": "persamaan kuadrat baru, koreksi salah cetak, rumus vieta, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Ketemu soal aneh di buku? Yuk kita bongkar bukti typo simbolnya di No. 41! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 42,
        "page": 115,
        "short_topic": "Akar Berkebalikan & Nilai a·b",
        "title_lines": ["Tukar Ujung,", "Cari Nilai a·b"],
        "problem_text": "Akar <strong>2x² + ax − 3 = 0</strong> diketahui <strong>saling berkebalikan</strong> dengan akar <strong>3x² − 5x + 2b = 0</strong>. Nilai <strong>a · b</strong>?",
        "problem_tex": r"a \cdot b = \; ?",
        "options": [("A", r"-10"), ("B", r"-5"), ("C", r"2"), ("D", r"5"), ("E", r"10")],
        "thumb_sub": "Tukar depan-belakang, samain tanda!",
        "thumb_tex": r"2bx^2 - 5x + 3 = 0",
        "hook_vo": "Dua persamaan kuadrat punya akar saling berkebalikan. Cukup tukar depan dan belakang! Bisa cari aa kali be dalam dua belas detik?",
        "emphasis": r"^(tukar|minus|satu|lima|kali|berkebalikan|aa|be|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Balik ujung persamaan kedua",
                "rows": [
                    {"tex": r"3x^2 - 5x + 2b = 0", "size": "lg", "color": "text"},
                    {"tex": r"2bx^2 - 5x + 3 = 0", "size": "xl", "color": "gold", "cue": "tukar"},
                ],
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Gunakan jurus tukar ujung pada persamaan kedua: dua be ke depan, tiga ke belakang. Tengahnya tetap minus lima eks!",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Kalikan −1 biar konstanta sama!",
                "rows": [
                    {"tex": r"-2bx^2 + 5x - 3 = 0", "size": "xl", "color": "accent"},
                    {"tex": r"2x^2 + ax - 3 = 0", "size": "lg", "color": "text"},
                ],
                "trap": "Konstantanya +3 vs −3! Wajib kali −1 dulu supaya tandanya klop sebelum baca a dan b.",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Eh lihat konstantanya beda tanda: plus tiga lawan minus tiga! Kalikan semua dengan minus satu biar konstantanya sama-sama minus tiga.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Cocokkan & kalikan a·b",
                "rows": [
                    {"tex": r"-2b = 2 \implies b = -1, \quad a = 5", "size": "lg", "color": "gold"},
                    {"tex": r"a \cdot b = 5(-1) = -5", "size": "xl", "color": "accent", "cue": "minus"},
                ],
                "answer_letter": "B",
                "answer_text": r"-5",
                "trick": "Dua persamaan berkebalikan? Tukar a↔c di salah satu, lalu samakan satu koefisien yang sudah angka!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Langsung cocok! Minus dua be sama dengan dua, berarti be minus satu. Dan aa sama dengan lima. Kalikan hasilnya minus lima, jawabannya be!",
            },
        ],
        "seo_titles": [
            "Akar Berkebalikan Dua Persamaan Kuadrat | Latihan TKA Matematika SMA",
            "Trik Tukar Koefisien & Samakan Tanda | Latihan UTBK-SNBT",
            "Menentukan Nilai a·b Persamaan Kuadrat | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video ini melatih penyelesaian dua persamaan kuadrat berakar saling berkebalikan menggunakan trik tukar koefisien ujung untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Ketelitian menyamakan tanda sebelum mencocokkan koefisien juga penting pada Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan membalik persamaan kedua, mengalikannya dengan −1 agar konstanta cocok, lalu menghitung a·b dengan akurat.",
        "seo_tags": "akar berkebalikan, dua persamaan kuadrat, tukar koefisien, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Jangan lupa kali −1 biar konstanta +3 jadi −3 sebelum baca a dan b! #PersamaanKuadrat #MatematikaSMA",
    },
    {
        "num": 43,
        "page": 115,
        "short_topic": "Trik Turun Pangkat PKB Penutup",
        "title_lines": ["PKB Penutup", "Super Cerdas!"],
        "problem_text": "Jika <strong>α, β</strong> akar <strong>x² − x − 3 = 0</strong>, maka PKB berakar <strong>(α² − 2α + 2)</strong> dan <strong>(β² − 2β + 2)</strong> adalah ....",
        "problem_tex": r"\alpha^2 - 2\alpha + 2",
        "options": [
            ("A", r"x^2 - 2x - 17 = 0"),
            ("B", r"x^2 - 3x + 13 = 0"),
            ("C", r"x^2 + 4x - 16 = 0"),
            ("D", r"x^2 - 9x + 17 = 0"),
            ("E", r"x^2 + 7x + 19 = 0"),
        ],
        "options_layout": "stack",
        "thumb_sub": "Ganti α² jadi α + 3 → langsung jadi 5 − α!",
        "thumb_tex": r"\alpha^2 - 2\alpha + 2 = 5 - \alpha",
        "hook_vo": "Soal penutup bab lima! Kelihatannya ribet banget, padahal cuma butuh satu substitusi langsung jinak! Bisa jawab dalam dua belas detik?",
        "emphasis": r"^(alfa|beta|lima|tiga|sembilan|tujuhbelas|tujuh|belas|substitusi|jawabannya|trik)$",
        "steps": [
            {
                "label": "LANGKAH 1",
                "heading": "Turunkan pangkat α²!",
                "rows": [
                    {"tex": r"\alpha^2 = \alpha + 3", "size": "xl", "color": "gold"},
                    {"tex": r"(\alpha + 3) - 2\alpha + 2 = 5 - \alpha", "size": "lg", "color": "accent", "cue": "lima"},
                ],
                "note": "Dengan pola yang persis sama, akar kedua langsung berubah jadi 5 − β!",
                "scribble": {"target": 1, "kind": "oval"},
                "vo": "Ini penutup paling manis! Dari persamaan awal, alfa kuadrat sama dengan alfa tambah tiga. Masukkan ke akar baru, eh langsung menyusut jadi lima kurang alfa! Yang satunya otomatis lima kurang beta.",
            },
            {
                "label": "LANGKAH 2",
                "heading": "Ganti x → 5 − x (super cepat!)",
                "rows": [
                    {"tex": r"(5 - x)^2 - (5 - x) - 3 = 0", "size": "lg", "color": "text"},
                    {"tex": r"25 - 10x + x^2 - 5 + x - 3 = 0", "size": "md", "color": "gold", "cue": "bongkar"},
                ],
                "trap": "Invers dari y = 5 − x adalah x = 5 − y (sama persis, unik!).",
                "scribble": {"target": 1, "kind": "underline"},
                "vo": "Karena invers dari lima kurang eks tetap lima kurang eks, langsung aja substitusi ke persamaan awal! Bongkar kuadratnya dan awas tanda minus di depan kurung lima kurang eks.",
            },
            {
                "label": "JAWABAN & TRIK",
                "heading": "Tamat 43/43 dengan rapi!",
                "rows": [
                    {"tex": r"x^2 - 9x + 17 = 0", "size": "xl", "color": "accent"},
                ],
                "answer_letter": "D",
                "answer_text": r"x^2 - 9x + 17 = 0",
                "trick": "Kalau akar baru masih mengandung α², selalu turunkan dulu pakai α² = −(b/a)α − (c/a)!",
                "scribble": {"target": 0, "kind": "oval"},
                "vo": "Gabungkan jadi eks kuadrat kurang sembilan eks tambah tujuh belas sama dengan nol. Jawabannya de! Selamat, seluruh empat puluh tiga soal Latihan Lima resmi tamat. Sampai jumpa di bab berikutnya!",
            },
        ],
        "seo_titles": [
            "PKB Akar (α²−2α+2) Tanpa Hitung Rumit | Latihan TKA Matematika SMA",
            "Trik Turun Pangkat & Invers 5−x | Latihan Pengetahuan Kuantitatif UTBK-SNBT",
            "Pembahasan No 43 Latihan Soal 5 | Latihan Ujian Sekolah SMA",
        ],
        "seo_open": "Video penutup Latihan Soal 5 ini melatih teknik menurunkan pangkat α² pada pembentukan persamaan kuadrat baru untuk persiapan TKA Matematika SMA dan ujian sekolah SMA. Kombinasi penyederhanaan akar dan substitusi invers seperti ini sangat efektif untuk Pengetahuan Kuantitatif UTBK-SNBT.",
        "seo_summary": "Kamu akan menyederhanakan α² − 2α + 2 menjadi 5 − α lalu memakai substitusi langsung x → 5 − x hingga persamaan baru selesai.",
        "seo_tags": "persamaan kuadrat baru, turun pangkat akar, latihan soal 5 no 43, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA",
        "tiktok_cap": "Soal penutup Bab 5! Sekali tukar α² = α + 3, soal serem langsung jadi 5 − α. #PersamaanKuadrat #MatematikaSMA",
    },
]

if __name__ == "__main__":
    run_batch_cli(QUESTIONS, THEME_KEY, __doc__ or "")
