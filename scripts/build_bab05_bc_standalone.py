"""Build standalone HyperFrames editions for Bab 5 Bagian B and Bagian C.

Reuses the reviewed content, normalized audio slices, and rendered H.264 body
segments from 02-persamaan-kuadrat-a-b-c without modifying editions A or A+B+C.

Usage:
  1. .venv/Scripts/python.exe scripts/build_bab05_bc_standalone.py --topic <slug> --prepare-only
  2. .venv/Scripts/python.exe scripts/edge_vo.py --script chapters/bab-05-persamaan-kuadrat/<slug>/audio/bookends.txt --out chapters/bab-05-persamaan-kuadrat/<slug>/audio/bookends.mp3 --presenter presenter.png --rate=+4% --pitch=+0Hz --pause 0.65
  3. .venv/Scripts/python.exe scripts/build_bab05_bc_standalone.py --topic <slug>
"""
from pathlib import Path
import argparse
import json
import math
import os
import re
import shutil
import subprocess

import build_bab05_full as base
import render_bab05_full as renderer

ROOT = Path(__file__).resolve().parents[1]
BAB_DIR = ROOT / "chapters/bab-05-persamaan-kuadrat"
ABC_DIR = BAB_DIR / "02-persamaan-kuadrat-a-b-c"
ABC_SEGMENTS = ROOT / "tmp/bab05-abc-segments"
OUT = ROOT / "out/bab-05-persamaan-kuadrat"
FPS = 30
SAMPLES_PER_FRAME = 1600  # 48000 / 30

CONFIGS = {
    "03-jenis-akar-persamaan-kuadrat": {
        "short": "B",
        "work_dir": ROOT / "tmp/bab05-b-segments",
        "src_start": 37,
        "src_end": 52,  # inclusive -> 16 body beats (indices 1..16)
        "page_title": "Jenis Akar Persamaan Kuadrat",
        "intro": {
            "section": "Intro — Full Materi",
            "label": "BAB 05 · BAGIAN B",
            "title": "Jenis akar persamaan kuadrat",
            "f1": r"D=b^2-4ac",
            "f2": "",
            "note": "Diskriminan · Sifat akar real · Contoh parameter",
            "vo": (
                "Sekarang kita fokus membedah bagian be, jenis akar persamaan kuadrat. "
                "Mulai dari membaca diskriminan, mengecek sifat akar real lewat jumlah dan hasil kali, "
                "sampai menentukan nilai parameter dari syarat soal. "
                "Ikuti pelan pelan, biar nanti ketemu soal jebakan kamu langsung ngeh."
            ),
            "h1": "Jenis Akar<br><em>kuadrat</em>",
            "summary": "Diskriminan &amp; sifat akar real",
            "cards": [
                ("a. Jenis akar", "D &gt; 0 · D = 0 · D &lt; 0 · Rasional"),
                ("b. Sifat akar real", "Positif · Negatif · Berlawanan · Berkebalikan"),
                ("c. Contoh parameter", "Syarat kembar &amp; akar real"),
            ],
            "hint": "Satu bagian tuntas. Pahami tandanya, bukan sekadar hafal.",
            "formula_tex": "D=b^2-4ac",
        },
        "outro": {
            "section": "Rangkuman dan trik kilat",
            "title": "Rangkuman dan trik kilat bagian B",
            "label": "TRIK KILAT · BAGIAN B",
            "f1": r"D\ge0\ \text{(real)},\qquad D=0\ \text{(kembar)},\qquad D<0\ \text{(tak real)}",
            "f2": r"S=-\frac ba,\qquad P=\frac ca\quad\text{(cek }D\text{ dulu!)}",
            "note": "Trik kilat: selalu cek D ≥ 0 sebelum membaca tanda akar dari S dan P.",
            "cue": "baru pakai jumlah",
            "step_label": "RANGKUMAN",
            "vo": (
                "Trik kilatnya simpel banget. Pertama, selalu cek diskriminan dulu, "
                "karena syarat punya akar real adalah de minimal nol. "
                "Kedua, baru pakai jumlah dan hasil kali akar buat menentukan tandanya. "
                "Ingat, es dan pe positif belum tentu akarnya real kalau diskriminannya negatif. "
                "Cek de dulu, baru aman!"
            ),
        },
        "thumb": {
            "subtitle": "JENIS &amp; SIFAT AKAR",
            "subtitle_size": "0.44em",
            "formula_tex": "D=b^2-4ac",
            "caption": "Cek D dulu, baru baca sifat akar.",
            "footer": "Diskriminan · Sifat akar · Contoh parameter",
        },
        "seo": {
            "titles": [
                "Jenis Akar Persamaan Kuadrat dan Sifat Akar Real | Bekal TKA Matematika SMA",
                "Diskriminan dan Contoh Parameter Jenis Akar | Bekal UTBK-SNBT",
                "Jenis dan Sifat Akar Persamaan Kuadrat Lengkap | Bekal Ujian Sekolah SMA",
            ],
            "desc_open": (
                "Pelajari cara membaca jenis akar persamaan kuadrat dari diskriminan dan menentukan sifat akar real "
                "sebagai bekal TKA Matematika SMA dan ujian sekolah SMA. "
                "Latihan analisis tanda dan pertidaksamaan parameter ini juga menjadi bekal belajar UTBK-SNBT "
                "untuk Penalaran Matematika dan Pengetahuan Kuantitatif."
            ),
            "desc_body": (
                "Video ini membahas arti tanda diskriminan (D > 0, D = 0, D < 0) dan akar rasional vs irasional, "
                "kombinasi D, S, dan P untuk dua akar positif, dua akar negatif, berlainan tanda, berlawanan, "
                "serta saling berkebalikan. Ditutup dengan contoh parameter akar kembar dan akar real."
            ),
            "source": (
                "Sumber: bab-05-persamaan-kuadrat.pdf, bagian B halaman cetak 97–99. "
                "Contoh buku: nomor 12 dan 13; contoh tambahan disusun untuk memperjelas konsep. "
                "Ini materi latihan/bekal, bukan naskah resmi ujian. Catatan buku dilengkapi: "
                "akar real mencakup D = 0; akar real saling berkebalikan dapat kembar; "
                "untuk D < 0 digunakan istilah kompleks tidak real."
            ),
            "tags": (
                "jenis akar persamaan kuadrat, diskriminan, sifat akar real, akar kembar, akar berlawanan, "
                "akar berkebalikan, contoh parameter persamaan kuadrat, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA"
            ),
            "reels_caption": (
                "Jangan asal cek S dan P! Cek diskriminan dulu sebelum nebak tanda akar persamaan kuadrat."
            ),
        },
        "readme": (
            "# Jenis Akar Persamaan Kuadrat — Bagian B (Standalone)\n\n"
            "Video landscape HyperFrames mandiri untuk **Bab 5 Bagian B**.\n"
            "Menggunakan ulang naskah, potongan audio normalisasi, dan 16 segmen H.264 Bagian B "
            "dari `../02-persamaan-kuadrat-a-b-c/` tanpa mengubah edisi A maupun A+B+C.\n\n"
            "- Beat 00: Intro baru (Gadis, `id-ID-GadisNeural`).\n"
            "- Beat 01–16: Segmen `37..52` dari edisi A+B+C (`01 / 16`–`16 / 16`).\n"
            "- Beat 17: Rangkuman dan trik kilat Bagian B (Gadis, `id-ID-GadisNeural`).\n\n"
            "Sumber lokal: PDF Bab 5 halaman cetak 97–99.\n"
        ),
    },
    "04-persamaan-kuadrat-baru": {
        "short": "C",
        "work_dir": ROOT / "tmp/bab05-c-segments",
        "src_start": 53,
        "src_end": 70,  # inclusive -> 18 body beats (indices 1..18)
        "page_title": "Persamaan Kuadrat Baru",
        "intro": {
            "section": "Intro — Full Materi",
            "label": "BAB 05 · BAGIAN C",
            "title": "Persamaan kuadrat baru",
            "f1": r"x^2-S_{\rm baru}x+P_{\rm baru}=0",
            "f2": "",
            "note": "Susun dari akar · Transformasi invers · Kuadrat & gabungan",
            "vo": (
                "Sekarang kita fokus ke bagian ce, persamaan kuadrat baru. "
                "Mulai dari menyusun persamaan kalau akarnya diketahui, trik substitusi invers "
                "buat akar yang digeser, dikali, dibagi, atau dibalik, sampai kuadrat, perbandingan, "
                "dan transformasi gabungan. Ikuti polanya, biar nggak perlu hafal tabel panjang."
            ),
            "h1": "Persamaan<br><em>kuadrat baru</em>",
            "summary": "Susun persamaan &amp; transformasi akar",
            "cards": [
                ("a. Susun dari akar", "Bentuk faktor · Jumlah &amp; hasil kali"),
                ("b. Transformasi akar", "Geser ±n · Kali/bagi · Kebalikan"),
                ("c. Kuadrat &amp; gabungan", "Kuadrat · Perbandingan · 2t − 1"),
            ],
            "hint": "Dua jalur aman: substitusi invers atau jumlah–hasil kali baru.",
            "formula_tex": r"x^2-S_{\rm baru}x+P_{\rm baru}=0",
        },
        "outro": {
            "section": "Rangkuman dan trik kilat",
            "title": "Rangkuman dan trik kilat bagian C",
            "label": "TRIK KILAT · BAGIAN C",
            "f1": r"x^2-S_{\rm baru}x+P_{\rm baru}=0",
            "f2": r"x=g(t)\ \Rightarrow\ t=g^{-1}(x),\qquad f\!\left(g^{-1}(x)\right)=0",
            "note": "Trik kilat: linear/kebalikan → pakai invers; kuadrat/perbandingan → pakai S dan P.",
            "cue": "Kalau transformasinya",
            "step_label": "19 / 19",
            "vo": (
                "Trik kilat bagian ce ada dua jalur. Kalau akarnya digeser, dikali, dibagi, dibalik, "
                "atau gabungan linear, langsung pakai substitusi invers ke persamaan lama. "
                "Kalau transformasinya kuadrat atau perbandingan akar, pakai jumlah dan hasil kali "
                "akar baru biar aman tanpa ribet akar kuadrat. "
                "Selalu cek syarat penyebut tidak nol, dan kamu siap bereskan soalnya!"
            ),
        },
        "thumb": {
            "subtitle": "PERSAMAAN KUADRAT BARU",
            "subtitle_size": "0.39em",
            "formula_tex": "x^2-Sx+P=0",
            "caption": "Susun dari akar &amp; trik invers.",
            "footer": "Geser · Kali/bagi · Kebalikan · Kuadrat",
        },
        "seo": {
            "titles": [
                "Persamaan Kuadrat Baru dan Transformasi Akar | Bekal TKA Matematika SMA",
                "Trik Invers Menyusun Persamaan Kuadrat Baru | Bekal UTBK-SNBT",
                "Menyusun Persamaan Kuadrat Baru Lengkap Bagian C | Bekal Ujian Sekolah SMA",
            ],
            "desc_open": (
                "Pelajari cara menyusun persamaan kuadrat baru dari akar diketahui dan berbagai transformasi akar "
                "sebagai bekal TKA Matematika SMA dan ujian sekolah SMA. "
                "Latihan manipulasi aljabar dan substitusi invers ini juga menjadi bekal belajar UTBK-SNBT "
                "untuk Pengetahuan Kuantitatif."
            ),
            "desc_body": (
                "Video ini membahas penyusunan persamaan kuadrat dari bentuk faktor serta jumlah dan hasil kali akar baru, "
                "transformasi geser (+n/−n), kali/bagi n, kebalikan 1/t, kuadrat akar, perbandingan akar, "
                "hingga transformasi gabungan 2t − 1 lengkap dengan syarat penyebut tidak nol."
            ),
            "source": (
                "Sumber: bab-05-persamaan-kuadrat.pdf, bagian C halaman cetak 100–104. "
                "Contoh buku: nomor 17; contoh tambahan disusun untuk menjelaskan pola transformasi. "
                "Ini materi latihan/bekal, bukan naskah resmi ujian."
            ),
            "tags": (
                "persamaan kuadrat baru, transformasi akar, substitusi invers, akar berkebalikan, "
                "kuadrat akar, perbandingan akar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA"
            ),
            "reels_caption": (
                "Stop hafal tabel panjang! Pakai dua jalur ini untuk menyusun persamaan kuadrat baru dengan cepat."
            ),
        },
        "readme": (
            "# Persamaan Kuadrat Baru — Bagian C (Standalone)\n\n"
            "Video landscape HyperFrames mandiri untuk **Bab 5 Bagian C**.\n"
            "Menggunakan ulang naskah, potongan audio normalisasi, dan 18 segmen H.264 Bagian C "
            "dari `../02-persamaan-kuadrat-a-b-c/` tanpa mengubah edisi A maupun A+B+C.\n\n"
            "- Beat 00: Intro baru (Gadis, `id-ID-GadisNeural`).\n"
            "- Beat 01–18: Segmen `53..70` dari edisi A+B+C (`01 / 19`–`18 / 19`).\n"
            "- Beat 19: Rangkuman dan trik kilat Bagian C (Gadis, `id-ID-GadisNeural`).\n\n"
            "Sumber lokal: PDF Bab 5 halaman cetak 100–104.\n"
        ),
    },
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def run(args):
    subprocess.run(args, check=True)


def probe_duration(path):
    return float(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "csv=p=0",
                str(path),
            ],
            text=True,
        ).strip()
    )


def prepare(slug):
    cfg = CONFIGS[slug]
    topic = BAB_DIR / slug
    audio = topic / "audio"
    audio.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ABC_DIR / "lesson.js", topic / "lesson.js")
    abc_content = read_json(ABC_DIR / "content.json")
    body = [dict(abc_content[i]) for i in range(cfg["src_start"], cfg["src_end"] + 1)]
    intro_b = {
        "title": cfg["intro"]["title"],
        "label": cfg["intro"]["label"],
        "f1": cfg["intro"]["f1"],
        "f2": cfg["intro"]["f2"],
        "note": cfg["intro"]["note"],
        "vo": cfg["intro"]["vo"],
        "section": cfg["intro"]["section"],
        "part": "Intro",
    }
    outro_b = {
        "title": cfg["outro"]["title"],
        "label": cfg["outro"]["label"],
        "f1": cfg["outro"]["f1"],
        "f2": cfg["outro"]["f2"],
        "note": cfg["outro"]["note"],
        "vo": cfg["outro"]["vo"],
        "section": cfg["outro"]["section"],
        "cue": cfg["outro"]["cue"],
        "part": cfg["short"],
    }
    beats = [intro_b, *body, outro_b]
    write_json(topic / "content.json", beats)
    (audio / "bookends.txt").write_text(f"{intro_b['vo']}\n{outro_b['vo']}\n", encoding="utf-8")
    (audio / "vo.txt").write_text("\n".join(b["vo"] for b in beats) + "\n", encoding="utf-8")
    (topic / "README.md").write_text(cfg["readme"], encoding="utf-8")
    print(f"Prepared {slug}: {len(beats)} beats, bookends.txt ready.")


def build(slug):
    cfg = CONFIGS[slug]
    topic = BAB_DIR / slug
    audio = topic / "audio"
    assert (audio / "bookends.mp3").exists(), f"Missing {audio / 'bookends.mp3'}; run edge_vo.py first."

    # Refresh content.json from current ABC content + config (idempotent)
    prepare(slug)
    beats = read_json(topic / "content.json")

    bookend_lines = read_json(audio / "bookends.lines.json")
    bookend_words = read_json(audio / "bookends.words.json")
    assert len(bookend_lines) == 2 and all(not w.get("est", True) for w in bookend_words)

    abc_plan = read_json(ABC_DIR / "render-plan.json")
    abc_lines = read_json(ABC_DIR / "audio/vo.lines.json")
    abc_words = read_json(ABC_DIR / "audio/vo.words.json")

    src_start = cfg["src_start"]
    src_end = cfg["src_end"]
    body_start_frame = abc_plan[src_start]["startFrame"]
    body_end_frame = abc_plan[src_end]["endFrame"]
    body_frames = body_end_frame - body_start_frame
    body_old_start = body_start_frame / FPS
    body_old_end = body_end_frame / FPS
    body_dur = body_frames / FPS

    intro_frames = math.ceil(bookend_lines[1]["start"] * FPS)
    intro_end = intro_frames / FPS

    bookend_mp3_dur = probe_duration(audio / "bookends.mp3")
    outro_raw_dur = bookend_mp3_dur - bookend_lines[1]["start"]
    outro_speech_frames = math.ceil(outro_raw_dur * FPS)
    outro_frames = math.ceil((outro_raw_dur + 1.5) * FPS)
    final_frames = intro_frames + body_frames + outro_frames
    final_duration = final_frames / FPS

    bookends_norm = audio / "bookends_norm.wav"
    if not bookends_norm.exists():
        run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(audio / "bookends.mp3"),
                "-af",
                "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1:LRA=7",
                "-ar",
                "48000",
                "-ac",
                "2",
                str(bookends_norm),
            ]
        )

    cut_sample = round(bookend_lines[1]["start"] * 48000)
    intro_samples = intro_frames * SAMPLES_PER_FRAME
    body_start_sample = body_start_frame * SAMPLES_PER_FRAME
    body_end_sample = body_end_frame * SAMPLES_PER_FRAME
    outro_samples = outro_frames * SAMPLES_PER_FRAME
    outro_speech_samples = outro_speech_frames * SAMPLES_PER_FRAME

    # Final normalized audio with exact 1.5s hold at end
    filt_norm = (
        f"[0:a]asplit=2[i][o];"
        f"[i]atrim=end_sample={cut_sample},asetpts=PTS-STARTPTS,apad=whole_len={intro_samples},atrim=end_sample={intro_samples}[intro];"
        f"[1:a]atrim=start_sample={body_start_sample}:end_sample={body_end_sample},asetpts=PTS-STARTPTS[body];"
        f"[o]atrim=start_sample={cut_sample},asetpts=PTS-STARTPTS,apad=whole_len={outro_samples},atrim=end_sample={outro_samples}[outro];"
        f"[intro][body][outro]concat=n=3:v=0:a=1[out]"
    )
    run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(bookends_norm),
            "-i",
            str(ABC_DIR / "audio/vo_norm.wav"),
            "-filter_complex",
            filt_norm,
            "-map",
            "[out]",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(audio / "vo_norm.wav"),
        ]
    )

    # vo_paced.wav is set to exact speech length (without the 1.5s tail) so that
    # build_bab05_full.py's ceil((audio_duration + 1.5)*30)/30 matches final_duration cleanly.
    total_speech_samples = intro_samples + (body_end_sample - body_start_sample) + outro_speech_samples
    run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(audio / "vo_norm.wav"),
            "-af",
            f"atrim=end_sample={total_speech_samples},asetpts=PTS-STARTPTS",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(audio / "vo_paced.wav"),
        ]
    )

    # Exact shifted lines & WordBoundary timestamps
    body_shift = intro_end - body_old_start
    outro_start = intro_end + body_dur
    outro_shift = outro_start - bookend_lines[1]["start"]

    lines = [dict(bookend_lines[0])]
    for i in range(src_start, src_end + 1):
        lines.append(
            dict(
                abc_lines[i],
                start=round(abc_lines[i]["start"] + body_shift, 6),
                end=round(abc_lines[i]["end"] + body_shift, 6),
            )
        )
    lines.append(
        dict(
            bookend_lines[1],
            start=round(bookend_lines[1]["start"] + outro_shift, 6),
            end=round(bookend_lines[1]["end"] + outro_shift, 6),
        )
    )

    words = [dict(w) for w in bookend_words if w["start"] < bookend_lines[1]["start"] - 0.005]
    words += [
        dict(
            w,
            start=round(w["start"] + body_shift, 6),
            end=round(w["end"] + body_shift, 6),
        )
        for w in abc_words
        if abc_lines[src_start]["start"] - 0.01 <= w["start"] <= body_old_end + 0.01
    ]
    words += [
        dict(
            w,
            start=round(w["start"] + outro_shift, 6),
            end=round(w["end"] + outro_shift, 6),
        )
        for w in bookend_words
        if w["start"] >= bookend_lines[1]["start"] - 0.005
    ]

    assert len(lines) == len(beats), (len(lines), len(beats))
    assert words and all(not w.get("est", True) for w in words)
    write_json(audio / "vo.lines.json", lines)
    write_json(audio / "vo.words.json", words)

    # Parameterize build_bab05_full without touching edition 01
    base.TOPIC = topic
    scratch = ROOT / f"tmp/{slug}-metadata"
    scratch.mkdir(parents=True, exist_ok=True)
    base.OUT = scratch
    base.main()

    timeline = read_json(topic / "timeline.json")
    actual_duration = timeline["duration"]
    actual_frames = round(actual_duration * FPS)
    # Pad/trim vo_norm.wav to exact timeline frame count
    padded = audio / "vo_padded.tmp.wav"
    exact_samples = actual_frames * SAMPLES_PER_FRAME
    run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(audio / "vo_norm.wav"),
            "-af",
            f"apad=whole_len={exact_samples},atrim=end_sample={exact_samples}",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(padded),
        ]
    )
    padded.replace(audio / "vo_norm.wav")

    # Verify reused body beat frame counts match 02-persamaan-kuadrat-a-b-c identically
    plan = read_json(topic / "render-plan.json")
    for body_idx, src_idx in enumerate(range(src_start, src_end + 1), start=1):
        assert plan[body_idx]["frames"] == abc_plan[src_idx]["frames"], (
            f"Frame mismatch on beat {body_idx} (src {src_idx}): "
            f"{plan[body_idx]['frames']} != {abc_plan[src_idx]['frames']}"
        )

    # Customize intro HTML, page title, and outro step label
    intro_cfg = cfg["intro"]
    old_h1 = "<h1>Persamaan<br><em>kuadrat</em></h1>"
    new_h1 = f"<h1>{intro_cfg['h1']}</h1>"
    old_summary = '<p class="intro-summary">Bentuk umum &amp; hubungan akar</p>'
    new_summary = f'<p class="intro-summary">{intro_cfg["summary"]}</p>'
    old_grid = (
        '<div class="topic-grid">'
        '<div class="topic"><strong>a. Cari akarnya</strong><span>Faktor · kuadrat sempurna · abc</span></div>'
        '<div class="topic"><strong>b. Olah hubungannya</strong><span>Jumlah · hasil kali · identitas</span></div>'
        "</div>"
    )
    new_grid = (
        '<div class="topic-grid">'
        + "".join(
            f'<div class="topic"><strong>{t}</strong><span>{s}</span></div>'
            for t, s in intro_cfg["cards"]
        )
        + "</div>"
    )
    old_hint = '<p class="intro-hint">Satu alur lengkap. Ikuti polanya, pahami rumusnya.</p>'
    new_hint = f'<p class="intro-hint">{intro_cfg["hint"]}</p>'
    old_formula = 'data-tex="ax^2+bx+c=0"'
    new_formula = f'data-tex="{intro_cfg["formula_tex"]}"'
    last_idx = len(beats) - 1
    outro_step_old = f"{last_idx:02d} / {last_idx:02d}"
    outro_step_new = cfg["outro"]["step_label"]

    for html_path in [topic / "index.html", *[ROOT / p["project"] / "index.html" for p in plan]]:
        text = html_path.read_text(encoding="utf-8")
        text = text.replace(
            "<title>Bentuk Umum dan Akar Persamaan Kuadrat</title>",
            f"<title>{cfg['page_title']}</title>",
        )
        text = text.replace(old_h1, new_h1)
        text = text.replace(old_summary, new_summary)
        text = text.replace(old_grid, new_grid)
        text = text.replace(old_hint, new_hint)
        text = text.replace(old_formula, new_formula)
        text = text.replace(".topic{width:535px", ".topic{width:352px")
        text = text.replace(".topic strong{display:block;font-size:35px}", ".topic strong{display:block;font-size:29px}")
        text = text.replace(outro_step_old, outro_step_new)
        # Keep reused body step labels consistent in root index.html
        if cfg["short"] == "B":
            for k in range(1, 17):
                text = text.replace(f"{k:02d} / 17", f"{k:02d} / 16")
        html_path.write_text(text, encoding="utf-8")

    # Copy exact reviewed body scenes and rendered H.264 segments from A+B+C
    work_dir = cfg["work_dir"]
    work_dir.mkdir(parents=True, exist_ok=True)
    reused_count = 0
    for body_idx, src_idx in enumerate(range(src_start, src_end + 1), start=1):
        src_project = ROOT / abc_plan[src_idx]["project"]
        dst_project = ROOT / plan[body_idx]["project"]
        for fname in ["index.html", "lesson.js"]:
            shutil.copy2(src_project / fname, dst_project / fname)
        src_seg = ABC_SEGMENTS / f"part-{src_idx:02}.mp4"
        src_receipt = ABC_SEGMENTS / f"part-{src_idx:02}.source.sha256"
        if src_seg.exists() and src_receipt.exists():
            info = renderer.probe(src_seg)
            assert int(info.get("nb_frames", 0)) == plan[body_idx]["frames"], (src_idx, info, plan[body_idx]["frames"])
            dst_seg = work_dir / f"part-{body_idx:02}.mp4"
            shutil.copy2(src_seg, dst_seg)
            (work_dir / f"part-{body_idx:02}.source.sha256").write_text(
                renderer.source_hash(plan[body_idx]) + "\n", encoding="utf-8"
            )
            reused_count += 1

    # Customize thumbnails
    th = cfg["thumb"]
    for name in ["thumb-youtube.html", "thumb-vertical.html"]:
        p = topic / name
        text = p.read_text(encoding="utf-8")
        text = text.replace("BAB 05 · FULL MATERI", f"BAB 05 · BAGIAN {cfg['short']}")
        text = text.replace("AKAR &amp; HUBUNGANNYA", th["subtitle"])
        text = text.replace("font-size:.55em", f"font-size:{th['subtitle_size']}")
        text = text.replace("Cari akarnya. Pahami polanya.", th["caption"])
        text = text.replace("Faktor · Kuadrat sempurna · Rumus abc", th["footer"])
        old_tex = r"S=-\\frac ba,\\quad P=\\frac ca"
        text = text.replace(old_tex, th["formula_tex"].replace("\\", "\\\\"))
        p.write_text(text, encoding="utf-8")

    # Write SRT
    def srt_time(t):
        ms = round(t * 1000)
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"

    captions_srt = "\n\n".join(
        f"{i + 1}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n"
        + " ".join(w["word"] for w in c["words"])
        for i, c in enumerate(timeline["captions"])
    ) + "\n"
    (OUT / f"{slug}.srt").write_text(captions_srt, encoding="utf-8")

    # Write SEO metadata following AGENTS.md §8
    seo = cfg["seo"]
    assert all(len(t) <= 100 for t in seo["titles"])
    stamp = lambda t: f"{int(t) // 60:02}:{int(t) % 60:02}"
    chapters_txt = "\n".join(f"{stamp(c['start'])} {c['title']}" for c in timeline["chapters"])
    meta = (
        "PILIHAN JUDUL\n"
        + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(seo["titles"]))
        + "\n\nDESKRIPSI\n"
        + seo["desc_open"]
        + "\n\n"
        + seo["desc_body"]
        + "\n\n"
        + seo["source"]
        + "\n\nTIMESTAMP\n"
        + chapters_txt
        + "\n\nTAG\n"
        + seo["tags"]
        + "\n\nHASHTAG\n#PersamaanKuadrat #MatematikaSMA #BelajarMatematika\n\n"
        + "CAPTION REELS/TIKTOK\n"
        + seo["reels_caption"]
        + "\n\nASET\n"
        + f"{slug}.mp4\nthumbnail-{slug}-youtube.png\nthumbnail-{slug}-vertical.png\n\n"
        + "TEKNIS\n"
        + "HyperFrames 0.10.85 · 1920×1080 · 30 fps\n"
        + "Narasi perempuan: id-ID-GadisNeural, rate +4%, pitch +0Hz\n"
        + f"Durasi: {actual_duration:.3f} detik ({actual_frames} frame)\n"
    )
    (OUT / f"{slug}.txt").write_text(meta, encoding="utf-8")

    write_json(
        topic / "assembly.json",
        {
            "sourceEdition": str(ABC_DIR.relative_to(ROOT)),
            "introFrames": intro_frames,
            "srcStart": src_start,
            "srcEnd": src_end,
            "bodyFrames": body_frames,
            "outroFrames": actual_frames - intro_frames - body_frames,
            "reusedSegmentsCopied": reused_count,
            "duration": actual_duration,
            "frames": actual_frames,
            "voice": "id-ID-GadisNeural",
        },
    )
    print(
        f"Built {slug}: {len(beats)} beats, {actual_duration:.3f}s ({actual_frames} frames), "
        f"{len(words)} exact words, {reused_count}/{src_end - src_start + 1} segments reused."
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--topic", required=True, choices=sorted(CONFIGS.keys()))
    ap.add_argument("--prepare-only", action="store_true")
    args = ap.parse_args()
    if args.prepare_only:
        prepare(args.topic)
    else:
        build(args.topic)


if __name__ == "__main__":
    main()
