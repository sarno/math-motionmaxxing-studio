#!/usr/bin/env python3
"""build_latihan2.py - Reusable generator for Bab 2 Latihan Soal 2 (No. 2-30).

Features:
  - Per-batch distinct color theme (video + vertical/YouTube thumbnail variants)
  - Offline female TTS (arboTTS:nina) + automatic 3.8s thinking pause (3-2-1-GO!)
  - Procedural commercial-clean SFX mix via scripts/sfx_lib.py (-14 LUFS, 48 kHz stereo)
  - Ambient floating math glyphs, flash beat sweep, confetti burst, series pill (n / 30)
  - Outputs videos, thumbnails, and metadata into out/bab-02-latihan-soal-2/

Usage:
  python scripts/build_latihan2.py --batch data/latihan2_batch1.json [--only 2,3] [--skip-audio]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "out" / "bab-02-latihan-soal-2"
CHAP_DIR = ROOT / "chapters" / "bab-02-bentuk-akar"
SFX_LIB = ROOT / "scripts" / "sfx_lib.py"
ARBOTTS_SCRIPT = ROOT / "scripts" / "arbotts_vo.py"
FPS = 30
PAUSE_EXTRA = 3.8

THEMES: dict[str, dict[str, str]] = {
    "sunset-coral": {
        "name": "Sunset Coral / Indigo",
        "ground": "#0D0A14",
        "card_top": "#211933",
        "card_bot": "#120D1F",
        "border": "rgba(251, 146, 60, 0.26)",
        "ink": "#FFF7ED",
        "ink_soft": "#CBD5E1",
        "accent": "#F97316",
        "select": "#818CF8",
        "ok": "#34D399",
        "gold": "#FACC15",
        "grad_1": "rgba(249, 115, 22, 0.22)",
        "grad_2": "rgba(129, 140, 248, 0.20)",
        "bg_top": "#171026",
        "bg_bot": "#09060E",
        "grid": "rgba(251, 146, 60, 0.045)",
        "bar": "linear-gradient(90deg, #F97316 0%, #818CF8 52%, #FACC15 100%)",
        "badge_bg": "rgba(249, 115, 22, 0.20)",
        "badge_bd": "rgba(251, 146, 60, 0.62)",
        "badge_tx": "#FED7AA",
        "b2_bg": "rgba(129, 140, 248, 0.20)",
        "b2_bd": "rgba(165, 180, 252, 0.58)",
        "b2_tx": "#C7D2FE",
        "thumb_style": "pill-tilt",
        "glyph_color": "rgba(251, 146, 60, 0.11)",
        "glow": "rgba(249, 115, 22, 0.44)",
        "glow2": "rgba(129, 140, 248, 0.26)",
        "opt_bg": "rgba(129, 140, 248, 0.22)",
        "opt_bd": "rgba(165, 180, 252, 0.48)",
    },
    "emerald-mint": {
        "name": "Emerald Mint Lab",
        "ground": "#06110E",
        "card_top": "#102821",
        "card_bot": "#091814",
        "border": "rgba(52, 211, 153, 0.28)",
        "ink": "#ECFDF5",
        "ink_soft": "#A7F3D0",
        "accent": "#10B981",
        "select": "#38BDF8",
        "ok": "#4ADE80",
        "gold": "#FDE047",
        "grad_1": "rgba(16, 185, 129, 0.22)",
        "grad_2": "rgba(56, 189, 248, 0.18)",
        "bg_top": "#0A211B",
        "bg_bot": "#040B09",
        "grid": "rgba(52, 211, 153, 0.05)",
        "bar": "linear-gradient(90deg, #10B981 0%, #38BDF8 52%, #FDE047 100%)",
        "badge_bg": "rgba(16, 185, 129, 0.20)",
        "badge_bd": "rgba(52, 211, 153, 0.60)",
        "badge_tx": "#A7F3D0",
        "b2_bg": "rgba(56, 189, 248, 0.18)",
        "b2_bd": "rgba(125, 211, 252, 0.56)",
        "b2_tx": "#BAE6FD",
        "thumb_style": "split-stripe",
        "glyph_color": "rgba(52, 211, 153, 0.11)",
        "glow": "rgba(16, 185, 129, 0.44)",
        "glow2": "rgba(56, 189, 248, 0.24)",
        "opt_bg": "rgba(16, 185, 129, 0.24)",
        "opt_bd": "rgba(52, 211, 153, 0.48)",
    },
    "crimson-gold": {
        "name": "Crimson Rose / Gold",
        "ground": "#14070B",
        "card_top": "#2A121B",
        "card_bot": "#17090F",
        "border": "rgba(251, 113, 133, 0.28)",
        "ink": "#FFF1F2",
        "ink_soft": "#FECDD3",
        "accent": "#F43F5E",
        "select": "#FBBF24",
        "ok": "#34D399",
        "gold": "#FDE047",
        "grad_1": "rgba(244, 63, 94, 0.24)",
        "grad_2": "rgba(251, 191, 36, 0.16)",
        "bg_top": "#220A12",
        "bg_bot": "#0B0306",
        "grid": "rgba(251, 113, 133, 0.048)",
        "bar": "linear-gradient(90deg, #F43F5E 0%, #FBBF24 52%, #C084FC 100%)",
        "badge_bg": "rgba(244, 63, 94, 0.22)",
        "badge_bd": "rgba(251, 113, 133, 0.62)",
        "badge_tx": "#FECDD3",
        "b2_bg": "rgba(251, 191, 36, 0.18)",
        "b2_bd": "rgba(253, 224, 71, 0.56)",
        "b2_tx": "#FEF08A",
        "thumb_style": "corner-box",
        "glyph_color": "rgba(251, 113, 133, 0.11)",
        "glow": "rgba(244, 63, 94, 0.44)",
        "glow2": "rgba(251, 191, 36, 0.24)",
        "opt_bg": "rgba(244, 63, 94, 0.22)",
        "opt_bd": "rgba(251, 113, 133, 0.50)",
    },
    "royal-violet": {
        "name": "Royal Violet / Cyan",
        "ground": "#0B0714",
        "card_top": "#1E1433",
        "card_bot": "#110B20",
        "border": "rgba(192, 132, 252, 0.26)",
        "ink": "#FAF5FF",
        "ink_soft": "#DDD6FE",
        "accent": "#A855F7",
        "select": "#22D3EE",
        "ok": "#34D399",
        "gold": "#FACC15",
        "grad_1": "rgba(168, 85, 247, 0.25)",
        "grad_2": "rgba(34, 211, 238, 0.18)",
        "bg_top": "#140B26",
        "bg_bot": "#07040D",
        "grid": "rgba(192, 132, 252, 0.048)",
        "bar": "linear-gradient(90deg, #A855F7 0%, #22D3EE 52%, #F472B6 100%)",
        "badge_bg": "rgba(168, 85, 247, 0.22)",
        "badge_bd": "rgba(192, 132, 252, 0.62)",
        "badge_tx": "#E9D5FF",
        "b2_bg": "rgba(34, 211, 238, 0.18)",
        "b2_bd": "rgba(103, 232, 249, 0.56)",
        "b2_tx": "#A5F3FC",
        "thumb_style": "pill-tilt",
        "glyph_color": "rgba(192, 132, 252, 0.11)",
        "glow": "rgba(168, 85, 247, 0.45)",
        "glow2": "rgba(34, 211, 238, 0.24)",
        "opt_bg": "rgba(168, 85, 247, 0.24)",
        "opt_bd": "rgba(192, 132, 252, 0.50)",
    },
    "cobalt-lime": {
        "name": "Cobalt Electric / Lime",
        "ground": "#070D19",
        "card_top": "#12213D",
        "card_bot": "#0A1324",
        "border": "rgba(96, 165, 250, 0.26)",
        "ink": "#EFF6FF",
        "ink_soft": "#BFDBFE",
        "accent": "#3B82F6",
        "select": "#A3E635",
        "ok": "#34D399",
        "gold": "#FDE047",
        "grad_1": "rgba(59, 130, 246, 0.25)",
        "grad_2": "rgba(163, 230, 53, 0.16)",
        "bg_top": "#0C1830",
        "bg_bot": "#040812",
        "grid": "rgba(96, 165, 250, 0.048)",
        "bar": "linear-gradient(90deg, #3B82F6 0%, #A3E635 52%, #38BDF8 100%)",
        "badge_bg": "rgba(59, 130, 246, 0.22)",
        "badge_bd": "rgba(96, 165, 250, 0.60)",
        "badge_tx": "#BFDBFE",
        "b2_bg": "rgba(163, 230, 53, 0.16)",
        "b2_bd": "rgba(190, 242, 100, 0.54)",
        "b2_tx": "#ECFCCB",
        "thumb_style": "split-stripe",
        "glyph_color": "rgba(96, 165, 250, 0.11)",
        "glow": "rgba(59, 130, 246, 0.45)",
        "glow2": "rgba(163, 230, 53, 0.22)",
        "opt_bg": "rgba(59, 130, 246, 0.24)",
        "opt_bd": "rgba(96, 165, 250, 0.50)",
    },
    "amber-mint": {
        "name": "Amber Graphite / Mint",
        "ground": "#110E08",
        "card_top": "#261F12",
        "card_bot": "#141009",
        "border": "rgba(245, 158, 11, 0.28)",
        "ink": "#FFFBEB",
        "ink_soft": "#FDE68A",
        "accent": "#F59E0B",
        "select": "#34D399",
        "ok": "#34D399",
        "gold": "#FACC15",
        "grad_1": "rgba(245, 158, 11, 0.22)",
        "grad_2": "rgba(52, 211, 153, 0.16)",
        "bg_top": "#1E170B",
        "bg_bot": "#090704",
        "grid": "rgba(245, 158, 11, 0.046)",
        "bar": "linear-gradient(90deg, #F59E0B 0%, #34D399 52%, #FB7185 100%)",
        "badge_bg": "rgba(245, 158, 11, 0.20)",
        "badge_bd": "rgba(251, 191, 36, 0.60)",
        "badge_tx": "#FDE68A",
        "b2_bg": "rgba(52, 211, 153, 0.18)",
        "b2_bd": "rgba(110, 231, 183, 0.54)",
        "b2_tx": "#A7F3D0",
        "thumb_style": "corner-box",
        "glyph_color": "rgba(245, 158, 11, 0.11)",
        "glow": "rgba(245, 158, 11, 0.44)",
        "glow2": "rgba(52, 211, 153, 0.24)",
        "opt_bg": "rgba(245, 158, 11, 0.22)",
        "opt_bd": "rgba(251, 191, 36, 0.48)",
    },
}


def js_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def build_audio(p: dict[str, Any], lesson_dir: Path) -> dict[str, Any]:
    audio_dir = lesson_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    vo_txt = audio_dir / "vo.txt"
    vo_txt.write_text("\n".join(p["vo"]) + "\n", encoding="utf-8")

    vo_raw = audio_dir / "vo_raw.mp3"
    subprocess.run(
        [
            sys.executable, str(ARBOTTS_SCRIPT),
            "--script", str(vo_txt),
            "--out", str(vo_raw),
            "--voice", "nina",
            "--speed", "1.04",
            "--pause", "0.45",
        ],
        check=True,
    )

    lines = json.loads((audio_dir / "vo_raw.lines.json").read_text(encoding="utf-8"))
    words = json.loads((audio_dir / "vo_raw.words.json").read_text(encoding="utf-8"))

    SR = 44100
    split_t = lines[0]["end"] + 0.10
    tmp_in = audio_dir / ".raw_dec.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(vo_raw), "-ar", str(SR), "-ac", "1", str(tmp_in)],
        check=True,
    )
    arr, _ = sf.read(str(tmp_in), dtype="float32")
    tmp_in.unlink()

    split_idx = int(round(split_t * SR))
    silence = np.zeros(int(round(PAUSE_EXTRA * SR)), dtype=np.float32)
    stitched = np.concatenate([arr[:split_idx], silence, arr[split_idx:]])

    vo_mp3 = audio_dir / "vo.mp3"
    tmp_out = audio_dir / ".vo_paused.wav"
    sf.write(str(tmp_out), stitched, SR, subtype="PCM_16")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_out), "-ar", str(SR), "-ac", "1", "-b:a", "128k", str(vo_mp3)],
        check=True,
    )
    tmp_out.unlink()

    new_lines = []
    for i, ln in enumerate(lines):
        sh = PAUSE_EXTRA if i >= 1 else 0.0
        new_lines.append({"text": ln["text"], "start": round(ln["start"] + sh, 3), "end": round(ln["end"] + sh, 3)})

    repl_map = p.get("caption_replace", {})
    new_words = []
    for w in words:
        sh = PAUSE_EXTRA if w["start"] >= lines[0]["end"] else 0.0
        word_text = w["word"]
        for k, v in repl_map.items():
            if word_text.lower().strip(".,!?;:") == k:
                word_text = word_text.replace(k, v).replace(k.capitalize(), v)
        new_words.append({"word": word_text, "start": round(w["start"] + sh, 3), "end": round(w["end"] + sh, 3), "est": w.get("est", True)})

    (audio_dir / "vo.lines.json").write_text(json.dumps(new_lines, ensure_ascii=False, indent=2), encoding="utf-8")
    (audio_dir / "vo.words.json").write_text(json.dumps(new_words, ensure_ascii=False, indent=2), encoding="utf-8")

    chunks = []
    wi = 0
    for ln in new_lines:
        line_words = []
        while wi < len(new_words) and new_words[wi]["end"] <= ln["end"] + 0.05:
            line_words.append(new_words[wi])
            wi += 1
        buf = []
        for w in line_words:
            buf.append(w)
            flush = len(buf) >= 4 or (len(buf) >= 2 and w["word"][-1] in ".!?:,;")
            if flush:
                chunks.append({"start": buf[0]["start"], "end": buf[-1]["end"], "words": [x["word"] for x in buf], "wtimes": [[x["start"], x["end"]] for x in buf]})
                buf = []
        if buf:
            chunks.append({"start": buf[0]["start"], "end": buf[-1]["end"], "words": [x["word"] for x in buf], "wtimes": [[x["start"], x["end"]] for x in buf]})
    (audio_dir / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")

    dur = round(new_lines[-1]["end"] + 1.0, 2)
    t_ps = round(lines[0]["end"] + 0.15, 3)
    t_pe = round(new_lines[1]["start"] - 0.08, 3)
    b2 = t_pe
    b3 = round((new_lines[1]["end"] + new_lines[2]["start"]) / 2, 3)
    b4 = round((new_lines[2]["end"] + new_lines[3]["start"]) / 2, 3)
    b5 = round((new_lines[3]["end"] + new_lines[4]["start"]) / 2, 3)

    # Procedural SFX cues synced to exact beats & countdown
    t_ans = round(new_lines[4]["start"] + 2.7, 3)
    cues = [
        {"type": "whoosh", "t": 0.00, "vol": 0.15, "dur": 0.28},
        {"type": "pop", "t": 1.9, "vol": 0.10, "pitch": 560},
        {"type": "scribble", "t": round(lines[0]["end"] * 0.45, 2), "vol": 0.09, "dur": 0.22},
        {"type": "pop", "t": t_ps, "vol": 0.15, "pitch": 620},
        {"type": "tick", "t": round(t_ps + 0.45, 3), "vol": 0.26, "accent": False},
        {"type": "tick", "t": round(t_ps + 1.45, 3), "vol": 0.26, "accent": False},
        {"type": "tick", "t": round(t_ps + 2.45, 3), "vol": 0.30, "accent": True},
        {"type": "ding", "t": round(t_ps + 3.45, 3), "vol": 0.22, "freq": 987.77, "dur": 0.72},
        {"type": "whoosh", "t": max(0.0, b2 - 0.02), "vol": 0.16, "dur": 0.28},
        {"type": "pop", "t": round(new_lines[1]["start"] + 3.2, 2), "vol": 0.11, "pitch": 540},
        {"type": "scribble", "t": round(new_lines[1]["end"] - 1.2, 2), "vol": 0.09, "dur": 0.20},
        {"type": "whoosh", "t": max(0.0, b3 - 0.02), "vol": 0.16, "dur": 0.28},
        {"type": "pop", "t": round(new_lines[2]["start"] + 2.8, 2), "vol": 0.12, "pitch": 490},
        {"type": "scribble", "t": round(new_lines[2]["end"] - 1.2, 2), "vol": 0.10, "dur": 0.22},
        {"type": "whoosh", "t": max(0.0, b4 - 0.02), "vol": 0.16, "dur": 0.28},
        {"type": "pop", "t": round(new_lines[3]["start"] + 2.6, 2), "vol": 0.11, "pitch": 560},
        {"type": "scribble", "t": round(new_lines[3]["end"] - 1.2, 2), "vol": 0.09, "dur": 0.20},
        {"type": "whoosh", "t": max(0.0, b5 - 0.02), "vol": 0.16, "dur": 0.28},
        {"type": "scribble", "t": round(new_lines[4]["start"] + 0.9, 2), "vol": 0.09, "dur": 0.22},
        {"type": "ding", "t": t_ans, "vol": 0.19, "freq": 1046.50, "dur": 0.85},
        {"type": "sparkle", "t": round(t_ans + 0.06, 3), "vol": 0.20, "dur": 0.95},
        {"type": "pop", "t": round(new_lines[4]["end"] - 1.6, 2), "vol": 0.12, "pitch": 680},
    ]
    cues_path = audio_dir / "sfx_cues.json"
    cues_path.write_text(json.dumps(cues, indent=2), encoding="utf-8")

    vo_norm = audio_dir / "vo_norm.wav"
    subprocess.run(
        [
            sys.executable, str(SFX_LIB),
            "--vo", str(vo_mp3),
            "--cues", str(cues_path),
            "--duration", str(dur),
            "--out", str(vo_norm),
        ],
        check=True,
    )

    timing = {
        "duration": dur,
        "end_f": int(round(dur * FPS)),
        "pause_s": int(round(t_ps * FPS)),
        "pause_e": int(round(t_pe * FPS)),
        "b2": int(round(b2 * FPS)),
        "b3": int(round(b3 * FPS)),
        "b4": int(round(b4 * FPS)),
        "b5": int(round(b5 * FPS)),
        "t_ans_f": int(round(t_ans * FPS)),
        "lines": new_lines,
    }
    (audio_dir / "timing.json").write_text(json.dumps(timing, indent=2), encoding="utf-8")
    return timing


def render_index_html(p: dict[str, Any], theme: dict[str, str], timing: dict[str, Any], chunks_json: str) -> str:
    n = p["num"]
    sub_label = f"SOAL LATIHAN - {'1' if n <= 16 else '2'}"
    dur = timing["duration"]
    END = timing["end_f"]
    PS, PE = timing["pause_s"], timing["pause_e"]
    B2, B3, B4, B5 = timing["b2"], timing["b3"], timing["b4"], timing["b5"]
    t_ans = min(B5 + 150, max(B5 + 55, timing["t_ans_f"]))

    # Beat 2..4 step enter timings proportionally inside each beat
    def frac(a: int, b: int, r: float) -> int:
        return int(round(a + (b - a) * r))

    next_cta = f"▶ Lanjut No. {n + 1} di video berikutnya!" if n < 30 else "🎉 Semua 30 soal Bab 2 beres!"
    soal_fs = p.get("soal_fs", 44)
    opt_fs = p.get("opt_fs", 34)
    opt_full_cls = "opt opt-full" if p.get("opts_full", False) else "opt"
    opt_e_cls = "opt opt-full"
    hl_words = json.dumps(p.get("hl_words", ["akar", "kuadrat", "hasil", "pilihan", "tebak", "pause", "detik", "lanjut", "kilatnya", "beres"]), ensure_ascii=False)

    # Countdown sub-segments inside PS..PE
    ps_span = max(30, PE - PS)
    c_start = PS + 10
    c_3 = c_start + int(ps_span * 0.28)
    c_2 = c_start + int(ps_span * 0.56)
    c_1 = c_start + int(ps_span * 0.84)

    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Bab 2 Bentuk Akar — Latihan Soal 2 No. {n}</title>
<meta name="viewport" content="width=1080, height=1920">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
:root {{
  --ground: {theme["ground"]};
  --card-top: {theme["card_top"]};
  --card-bot: {theme["card_bot"]};
  --border: {theme["border"]};
  --ink: {theme["ink"]};
  --ink-soft: {theme["ink_soft"]};
  --accent: {theme["accent"]};
  --select: {theme["select"]};
  --ok: {theme["ok"]};
  --gold: {theme["gold"]};
  --font: "Inter", system-ui, -apple-system, sans-serif;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: var(--font); -webkit-font-smoothing: antialiased; }}
#main {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); color: var(--ink); }}

.bg-world {{
  position: absolute; inset: 0;
  background:
    radial-gradient(980px 800px at 50% 26%, {theme["grad_1"]}, transparent 66%),
    radial-gradient(820px 660px at 50% 80%, {theme["grad_2"]}, transparent 72%),
    linear-gradient(180deg, {theme["bg_top"]} 0%, {theme["bg_bot"]} 100%);
}}
.bg-grid {{
  position: absolute; inset: 0;
  background-image: linear-gradient({theme["grid"]} 1px, transparent 1px), linear-gradient(90deg, {theme["grid"]} 1px, transparent 1px);
  background-size: 72px 72px;
  mask-image: radial-gradient(ellipse 90% 74% at 50% 45%, #000 30%, transparent 92%);
  -webkit-mask-image: radial-gradient(ellipse 90% 74% at 50% 45%, #000 30%, transparent 92%);
}}
.ambient-layer {{ position: absolute; inset: 0; pointer-events: none; overflow: hidden; z-index: 2; }}
.amb-glyph {{ position: absolute; font-weight: 800; color: {theme["glyph_color"]}; user-select: none; filter: blur(0.4px); }}
.scene, .cam {{ position: absolute; inset: 0; z-index: 5; }}
.flash-sweep {{ position: absolute; inset: 0; pointer-events: none; z-index: 60; opacity: 0; background: radial-gradient(circle at 50% 35%, rgba(255, 255, 255, 0.22), transparent 70%); }}

.caption-wrap {{
  position: absolute; left: 52px; right: 52px; top: 168px;
  display: flex; justify-content: center; align-items: center; gap: 18px;
  font-size: 54px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.08; text-align: center;
}}
.cap-muted {{ color: rgba(255, 255, 255, 0.74); }}
.cap-select {{ position: relative; display: inline-block; color: #FFFFFF; padding: 6px 20px 10px; border: 4px solid var(--select); background: rgba(255, 255, 255, 0.10); border-radius: 8px; box-shadow: 0 12px 36px rgba(0, 0, 0, 0.28); }}
.cap-handle {{ position: absolute; width: 14px; height: 14px; background: #FFFFFF; border: 3px solid var(--select); border-radius: 2px; }}
.cap-handle.tl {{ left: -9px; top: -9px; }} .cap-handle.tr {{ right: -9px; top: -9px; }} .cap-handle.bl {{ left: -9px; bottom: -9px; }} .cap-handle.br {{ right: -9px; bottom: -9px; }}

.card {{
  position: absolute; left: 68px; width: 944px; z-index: 10;
  background: linear-gradient(180deg, var(--card-top) 0%, var(--card-bot) 100%);
  border: 2px solid var(--border); border-radius: 38px; padding: 42px 40px;
  box-shadow: 0 40px 100px rgba(0, 0, 0, 0.68), inset 0 1px 0 rgba(255, 255, 255, 0.14);
}}
.card::before {{ content: ""; position: absolute; left: 48px; right: 48px; top: -2px; height: 5px; border-radius: 999px; background: {theme["bar"]}; }}
.card-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 26px; gap: 12px; }}
.badge-group {{ display: flex; align-items: center; gap: 10px; }}
.badge {{ display: inline-flex; align-items: center; padding: 10px 20px; border-radius: 999px; background: {theme["badge_bg"]}; border: 2px solid {theme["badge_bd"]}; color: {theme["badge_tx"]}; font-size: 23px; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; }}
.badge.alt {{ background: {theme["b2_bg"]}; border-color: {theme["b2_bd"]}; color: {theme["b2_tx"]}; }}
.badge.green {{ background: rgba(52, 211, 153, 0.18); border-color: rgba(52, 211, 153, 0.58); color: #6EE7B7; }}
.series-pill {{ display: inline-flex; align-items: center; padding: 8px 16px; border-radius: 999px; background: rgba(250, 204, 21, 0.16); border: 2px solid rgba(250, 204, 21, 0.48); color: #FDE68A; font-size: 21px; font-weight: 800; letter-spacing: 0.04em; }}
.card-title {{ font-size: 32px; font-weight: 700; color: #FFFFFF; }}
.prompt-stem {{ font-size: 31px; color: var(--ink-soft); margin-bottom: 18px; font-weight: 500; line-height: 1.3; }}

.math-box {{ padding: 36px 18px; border-radius: 26px; background: rgba(0, 0, 0, 0.36); border: 2px solid rgba(255, 255, 255, 0.12); text-align: center; color: #FFFFFF; overflow: visible; }}
.katex-display {{ margin: 0 !important; }}

.options-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 24px; }}
.opt {{ display: flex; align-items: center; gap: 16px; padding: 17px 20px; border-radius: 22px; background: rgba(255, 255, 255, 0.05); border: 2px solid rgba(255, 255, 255, 0.10); font-size: {opt_fs}px; color: #F1F5F9; }}
.opt-full {{ grid-column: span 2; justify-content: center; }}
.opt-letter {{ width: 44px; height: 44px; border-radius: 13px; background: {theme["opt_bg"]}; border: 1.5px solid {theme["opt_bd"]}; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 800; color: #FFFFFF; flex-shrink: 0; }}

.think-panel {{
  position: absolute; left: 68px; width: 944px; top: 1190px; z-index: 30;
  display: flex; align-items: center; justify-content: center; gap: 36px;
  padding: 30px 38px; border-radius: 34px;
  background: linear-gradient(135deg, rgba(12, 16, 28, 0.96) 0%, rgba(22, 16, 32, 0.96) 100%);
  border: 3px solid rgba(250, 204, 21, 0.72);
  box-shadow: 0 28px 80px rgba(0, 0, 0, 0.72), 0 0 42px rgba(250, 204, 21, 0.20);
}}
.ring-wrap {{ position: relative; width: 148px; height: 148px; flex-shrink: 0; }}
.ring-wrap svg {{ width: 148px; height: 148px; transform: rotate(-90deg); }}
.ring-bg {{ fill: none; stroke: rgba(255, 255, 255, 0.12); stroke-width: 12; }}
.ring-fg {{ fill: none; stroke: #FACC15; stroke-width: 12; stroke-linecap: round; filter: drop-shadow(0 0 10px rgba(250, 204, 21, 0.55)); }}
.ring-num {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-size: 60px; font-weight: 900; color: #FFFFFF; }}
.ring-num.go {{ font-size: 44px; color: #34D399; }}
.think-copy {{ display: flex; flex-direction: column; gap: 8px; }}
.think-badge {{ display: inline-flex; width: fit-content; align-items: center; gap: 8px; padding: 6px 16px; border-radius: 999px; background: rgba(250, 204, 21, 0.18); border: 2px solid rgba(250, 204, 21, 0.58); color: #FDE68A; font-size: 22px; font-weight: 800; letter-spacing: 0.05em; }}
.think-title {{ font-size: 40px; font-weight: 900; color: #FFFFFF; line-height: 1.08; }}
.think-sub {{ font-size: 26px; font-weight: 500; color: #CBD5E1; }}

.formula-card {{ padding: 34px 18px; border-radius: 28px; background: {theme["b2_bg"]}; border: 2px solid {theme["b2_bd"]}; text-align: center; margin-bottom: 26px; color: #FFFFFF; }}
.legend-list {{ display: flex; flex-direction: column; gap: 18px; }}
.legend-row {{ display: flex; align-items: center; justify-content: space-between; gap: 14px; padding: 22px 24px; border-radius: 22px; background: rgba(255, 255, 255, 0.05); border: 2px solid rgba(255, 255, 255, 0.09); font-size: 29px; color: #F1F5F9; }}
.legend-tag {{ font-size: 22px; font-weight: 700; padding: 7px 16px; border-radius: 999px; flex-shrink: 0; }}

.step-stack {{ display: flex; flex-direction: column; gap: 18px; }}
.step-row {{ display: flex; align-items: center; justify-content: space-between; padding: 24px 22px; border-radius: 24px; background: rgba(255, 255, 255, 0.045); border: 2px solid rgba(255, 255, 255, 0.10); }}
.step-row.hl-1 {{ background: {theme["b2_bg"]}; border-color: {theme["b2_bd"]}; }}
.step-row.hl-2 {{ background: {theme["badge_bg"]}; border-color: {theme["badge_bd"]}; }}
.step-row.hl-3 {{ background: rgba(52, 211, 153, 0.13); border-color: rgba(52, 211, 153, 0.48); }}
.step-num {{ width: 44px; height: 44px; border-radius: 13px; background: rgba(255,255,255,0.12); display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: 800; color: #FFFFFF; flex-shrink: 0; margin-right: 14px; }}
.step-math {{ flex: 1; font-size: 34px; color: #FFFFFF; text-align: center; overflow: visible; }}
.tip-pill {{ margin-top: 24px; padding: 17px 22px; border-radius: 18px; background: rgba(251, 191, 36, 0.13); border: 2px solid rgba(251, 191, 36, 0.48); color: #FDE68A; font-size: 24px; font-weight: 600; text-align: center; line-height: 1.32; }}
.tip-pill.green {{ background: rgba(52, 211, 153, 0.13); border-color: rgba(52, 211, 153, 0.48); color: #A7F3D0; }}

.final-calc {{ padding: 32px 16px; border-radius: 26px; background: rgba(0,0,0,0.36); border: 2px solid rgba(255,255,255,0.12); text-align: center; margin-bottom: 22px; color: #FFFFFF; }}
.answer-hero {{ position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; padding: 38px 26px; border-radius: 30px; background: radial-gradient(circle at 50% 0%, rgba(52, 211, 153, 0.26), rgba(52, 211, 153, 0.06)); border: 3px solid rgba(52, 211, 153, 0.78); box-shadow: 0 24px 70px rgba(52, 211, 153, 0.26); }}
.answer-label {{ font-size: 28px; font-weight: 700; color: #6EE7B7; letter-spacing: 0.06em; text-transform: uppercase; }}
.answer-big {{ font-size: {p.get("ans_fs", 60)}px; color: #FFFFFF; line-height: 1.15; text-align: center; }}
.answer-choice {{ padding: 10px 30px; border-radius: 999px; background: var(--ok); color: #05261C; font-size: 32px; font-weight: 800; box-shadow: 0 8px 26px rgba(52, 211, 153, 0.35); }}
.cta-pill {{ margin-top: 16px; padding: 15px 22px; border-radius: 999px; background: {theme["b2_bg"]}; border: 2px solid {theme["b2_bd"]}; color: {theme["b2_tx"]}; font-size: 26px; font-weight: 700; text-align: center; }}
.confetti-layer {{ position: absolute; inset: 0; pointer-events: none; overflow: visible; z-index: 35; }}
.conf-piece {{ position: absolute; width: 16px; height: 10px; border-radius: 3px; opacity: 0; }}

.presenter {{ position: absolute; width: 146px; height: 217px; transform-origin: center 82%; z-index: 5; }}
.presenter-glow {{ position: absolute; left: 50%; top: 38%; width: 178px; height: 178px; transform: translate(-50%, -50%); border-radius: 50%; background: radial-gradient(circle, {theme["glow"]} 0%, {theme["glow2"]} 48%, transparent 72%); pointer-events: none; z-index: 1; }}
.presenter-img {{ position: relative; width: 100%; height: 100%; object-fit: contain; object-position: top center; z-index: 2; filter: drop-shadow(0 12px 24px rgba(0, 0, 0, 0.55)); }}
.voice-pill {{ position: absolute; top: 14px; display: inline-flex; align-items: center; justify-content: center; gap: 5px; padding: 8px 12px; border-radius: 999px; background: rgba(10, 14, 22, 0.92); border: 2px solid {theme["accent"]}; box-shadow: 0 8px 20px rgba(0, 0, 0, 0.48); z-index: 14; }}
.presenter.right .voice-pill {{ right: -18px; }}
.presenter.left .voice-pill {{ left: -18px; }}
.vbar {{ width: 5px; height: 20px; border-radius: 999px; background: {theme["accent"]}; transform-origin: center center; }}
.vbar.b2 {{ background: #FACC15; }} .vbar.b3 {{ background: #34D399; }}

.doodle-layer {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; z-index: 25; }}
.doodle-path {{ fill: none; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 0 8px rgba(255, 255, 255, 0.16)); }}

.caption-bar {{ position: absolute; left: 64px; right: 64px; bottom: 192px; display: flex; justify-content: center; align-items: center; pointer-events: none; z-index: 50; }}
.caption-chunk {{ position: absolute; width: 100%; font-family: var(--font); font-size: 52px; font-weight: 800; line-height: 1.22; text-align: center; letter-spacing: -0.02em; }}
.caption-chunk span {{ display: inline-block; margin-right: 13px; color: #FFFFFF; -webkit-text-stroke: 10px #07090F; paint-order: stroke fill; text-shadow: 0 6px 0 #07090F, -3px 3px 0 #07090F, 3px 3px 0 #07090F; }}
.caption-chunk span:last-child {{ margin-right: 0; }}
.caption-chunk span.hl {{ color: #FACC15; }}

.progress-track {{ position: absolute; left: 88px; right: 88px; bottom: 120px; height: 10px; border-radius: 999px; background: rgba(255, 255, 255, 0.12); overflow: hidden; z-index: 40; }}
.progress-fill {{ height: 100%; width: 100%; border-radius: 999px; transform-origin: left center; background: {theme["bar"]}; }}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{dur}">
  <div class="bg-world"></div>
  <div class="bg-grid"></div>
  <div class="ambient-layer" id="ambLayer"></div>
  <div class="flash-sweep" id="flashSweep"></div>

  <!-- BEAT 1: SOAL + JEDA MIKIR -->
  <section id="s1" class="scene">
    <div id="cam1" class="cam">
      <div class="caption-wrap" id="cap1">
        <span class="cap-muted">{p["h1"][0]}</span>
        <span class="cap-select">{p["h1"][1]}<i class="cap-handle tl"></i><i class="cap-handle tr"></i><i class="cap-handle bl"></i><i class="cap-handle br"></i></span>
      </div>
      <div class="card" id="card1" style="top: 405px;">
        <svg class="doodle-layer" id="doodle1"></svg>
        <div class="card-header">
          <div class="badge-group"><span class="badge">LATIHAN 2 · NO. {n}</span><span class="series-pill">{n} / 30</span></div>
          <span class="card-title">{sub_label.replace("SOAL LATIHAN - ", "Bag. ")}</span>
        </div>
        <div class="prompt-stem">{p["prompt"]}</div>
        <div class="math-box" style="font-size: {soal_fs}px;"><span id="m-soal"></span></div>
        <div class="options-grid">
          <div class="{opt_full_cls}" id="optA"><span class="opt-letter">A</span><span id="m-optA"></span></div>
          <div class="{opt_full_cls}" id="optB"><span class="opt-letter">B</span><span id="m-optB"></span></div>
          <div class="{opt_full_cls}" id="optC"><span class="opt-letter">C</span><span id="m-optC"></span></div>
          <div class="{opt_full_cls}" id="optD"><span class="opt-letter">D</span><span id="m-optD"></span></div>
          <div class="{opt_e_cls}" id="optE"><span class="opt-letter">E</span><span id="m-optE"></span></div>
        </div>
      </div>
      <div class="think-panel" id="thinkPanel">
        <div class="ring-wrap">
          <svg viewBox="0 0 148 148"><circle class="ring-bg" cx="74" cy="74" r="62"></circle><circle class="ring-fg" id="thinkRing" cx="74" cy="74" r="62"></circle></svg>
          <div class="ring-num" id="tNum3">3</div><div class="ring-num" id="tNum2">2</div><div class="ring-num" id="tNum1">1</div><div class="ring-num go" id="tNumGo">GO!</div>
        </div>
        <div class="think-copy">
          <span class="think-badge">⏸ JEDA MIKIR</span>
          <div class="think-title">Pause & Tebak Dulu!</div>
          <div class="think-sub">Kira-kira A, B, C, D, atau E nih?</div>
        </div>
      </div>
      <div class="presenter right" id="heroM1" style="left: 838px; top: 277px;"></div>
    </div>
  </section>

  <!-- BEAT 2: TRIK / LANGKAH 1 -->
  <section id="s2" class="scene">
    <div id="cam2" class="cam">
      <div class="caption-wrap" id="cap2">
        <span class="cap-muted">{p["h2"][0]}</span>
        <span class="cap-select">{p["h2"][1]}<i class="cap-handle tl"></i><i class="cap-handle tr"></i><i class="cap-handle bl"></i><i class="cap-handle br"></i></span>
      </div>
      <div class="card" id="card2" style="top: 418px;">
        <svg class="doodle-layer" id="doodle2"></svg>
        <div class="card-header">
          <div class="badge-group"><span class="badge alt">LANGKAH 1</span><span class="series-pill">{n} / 30</span></div>
          <span class="card-title">{p["b2_title"]}</span>
        </div>
        <div class="formula-card" style="font-size: {p.get("b2_fs", 40)}px;" id="m-b2-main"></div>
        <div class="legend-list">
          <div class="legend-row" id="leg1"><span id="m-leg-1" style="font-size: {p.get("leg_fs", 32)}px; color:#FFFFFF;"></span><span class="legend-tag" style="background:{theme["b2_bg"]};color:{theme["b2_tx"]};">{p["b2_tags"][0]}</span></div>
          <div class="legend-row" id="leg2"><span id="m-leg-2" style="font-size: {p.get("leg_fs", 32)}px; color:#FFFFFF;"></span><span class="legend-tag" style="background:rgba(52,211,153,0.2);color:#6EE7B7;">{p["b2_tags"][1]}</span></div>
          <div class="legend-row" id="leg3"><span>{p["b2_note"]}</span><span class="legend-tag" style="background:rgba(250,204,21,0.2);color:#FDE68A;">{p["b2_tags"][2]}</span></div>
        </div>
      </div>
      <div class="presenter left" id="heroM2" style="left: 96px; top: 288px;"></div>
    </div>
  </section>

  <!-- BEAT 3: LANGKAH 2 -->
  <section id="s3" class="scene">
    <div id="cam3" class="cam">
      <div class="caption-wrap" id="cap3">
        <span class="cap-muted">{p["h3"][0]}</span>
        <span class="cap-select">{p["h3"][1]}<i class="cap-handle tl"></i><i class="cap-handle tr"></i><i class="cap-handle bl"></i><i class="cap-handle br"></i></span>
      </div>
      <div class="card" id="card3" style="top: 415px;">
        <svg class="doodle-layer" id="doodle3"></svg>
        <div class="card-header">
          <div class="badge-group"><span class="badge">LANGKAH 2</span><span class="series-pill">{n} / 30</span></div>
          <span class="card-title">{p["b3_title"]}</span>
        </div>
        <div class="step-stack">
          <div class="step-row hl-1" id="s3r1"><div class="step-num">1</div><div class="step-math" style="font-size: {p.get("s3_fs", 34)}px;" id="m-s3-1"></div></div>
          <div class="step-row hl-2" id="s3r2"><div class="step-num">2</div><div class="step-math" style="font-size: {p.get("s3_fs", 34)}px;" id="m-s3-2"></div></div>
          <div class="step-row hl-3" id="s3r3"><div class="step-num">3</div><div class="step-math" style="font-size: {p.get("s3_fs", 34)}px;" id="m-s3-3"></div></div>
        </div>
        <div class="tip-pill" id="s3tip">{p["b3_tip"]}</div>
      </div>
      <div class="presenter right" id="heroM3" style="left: 838px; top: 286px;"></div>
    </div>
  </section>

  <!-- BEAT 4: LANGKAH 3 -->
  <section id="s4" class="scene">
    <div id="cam4" class="cam">
      <div class="caption-wrap" id="cap4">
        <span class="cap-muted">{p["h4"][0]}</span>
        <span class="cap-select">{p["h4"][1]}<i class="cap-handle tl"></i><i class="cap-handle tr"></i><i class="cap-handle bl"></i><i class="cap-handle br"></i></span>
      </div>
      <div class="card" id="card4" style="top: 415px;">
        <svg class="doodle-layer" id="doodle4"></svg>
        <div class="card-header">
          <div class="badge-group"><span class="badge alt">LANGKAH 3</span><span class="series-pill">{n} / 30</span></div>
          <span class="card-title">{p["b4_title"]}</span>
        </div>
        <div class="step-stack">
          <div class="step-row hl-1" id="s4r1"><div class="step-num">1</div><div class="step-math" style="font-size: {p.get("s4_fs", 34)}px;" id="m-s4-1"></div></div>
          <div class="step-row hl-2" id="s4r2"><div class="step-num">2</div><div class="step-math" style="font-size: {p.get("s4_fs", 34)}px;" id="m-s4-2"></div></div>
          <div class="step-row hl-3" id="s4r3"><div class="step-num">3</div><div class="step-math" style="font-size: {p.get("s4_fs", 34)}px;" id="m-s4-3"></div></div>
        </div>
        <div class="tip-pill" id="s4tip">{p["b4_tip"]}</div>
      </div>
      <div class="presenter left" id="heroM4" style="left: 96px; top: 286px;"></div>
    </div>
  </section>

  <!-- BEAT 5: HASIL AKHIR -->
  <section id="s5" class="scene">
    <div id="cam5" class="cam">
      <div class="caption-wrap" id="cap5">
        <span class="cap-muted">{p["h5"][0]}</span>
        <span class="cap-select" style="border-color: var(--ok); background: rgba(52,211,153,0.18);">{p["h5"][1]}<i class="cap-handle tl" style="border-color: var(--ok);"></i><i class="cap-handle tr" style="border-color: var(--ok);"></i><i class="cap-handle bl" style="border-color: var(--ok);"></i><i class="cap-handle br" style="border-color: var(--ok);"></i></span>
      </div>
      <div class="card" id="card5" style="top: 405px;">
        <svg class="doodle-layer" id="doodle5"></svg>
        <div class="confetti-layer" id="confetti5"></div>
        <div class="card-header">
          <div class="badge-group"><span class="badge green">HASIL AKHIR</span><span class="series-pill">{n} / 30</span></div>
          <span class="card-title">{p.get("b5_title", "Beres Tanpa Ribet")}</span>
        </div>
        <div class="final-calc" style="font-size: {p.get("final_fs", 38)}px;" id="m-final-line1"></div>
        <div class="answer-hero" id="ansHero">
          <div class="answer-label">Jawaban Akhir</div>
          <div class="answer-big" id="m-ans-big"></div>
          <div class="answer-choice">PILIHAN {p["ans_letter"]} ✓</div>
        </div>
        <div class="tip-pill green" id="s5tip">{p["trik_kilat"]}</div>
        <div class="cta-pill" id="s5cta">{next_cta}</div>
      </div>
      <div class="presenter right" id="heroM5" style="left: 838px; top: 277px;"></div>
    </div>
  </section>

  <div class="progress-track"><div class="progress-fill" id="progFill"></div></div>
  <div class="caption-bar" id="captionBar"></div>
</div>

<script src="../../../katex/katex.min.js"></script>
<script src="../../../runtime/vendor/gsap.min.js"></script>
<script src="../../../runtime/motion.js"></script>
<script>
function tex(id, expr, display = false) {{
  katex.render(expr, document.getElementById(id), {{ displayMode: display, throwOnError: false, strict: false }});
}}
tex('m-soal', {js_str(p["soal_tex"])});
tex('m-optA', {js_str(p["opts"]["A"])});
tex('m-optB', {js_str(p["opts"]["B"])});
tex('m-optC', {js_str(p["opts"]["C"])});
tex('m-optD', {js_str(p["opts"]["D"])});
tex('m-optE', {js_str(p["opts"]["E"])});
tex('m-b2-main', {js_str(p["b2_tex"])});
tex('m-leg-1', {js_str(p["b2_legs"][0])});
tex('m-leg-2', {js_str(p["b2_legs"][1])});
tex('m-s3-1', {js_str(p["b3_steps"][0])});
tex('m-s3-2', {js_str(p["b3_steps"][1])});
tex('m-s3-3', {js_str(p["b3_steps"][2])});
tex('m-s4-1', {js_str(p["b4_steps"][0])});
tex('m-s4-2', {js_str(p["b4_steps"][1])});
tex('m-s4-3', {js_str(p["b4_steps"][2])});
tex('m-final-line1', {js_str(p["final_tex"])});
tex('m-ans-big', {js_str(p["ans_tex"])});

function presenterHTML(id) {{
  return `<div class="presenter-glow" id="glow-${{id}}"></div><img class="presenter-img" src="../../../assets/presenter.png" alt="Presenter"><div class="voice-pill" id="vpill-${{id}}"><span class="vbar b1" id="vb-${{id}}-1"></span><span class="vbar b2" id="vb-${{id}}-2"></span><span class="vbar b3" id="vb-${{id}}-3"></span></div>`;
}}
['1','2','3','4','5'].forEach(k => {{ document.getElementById(`heroM${{k}}`).innerHTML = presenterHTML(k); }});

const FPS = 30;
const M = Motion.film({{ fps: FPS, duration: {dur}, width: 1080, height: 1920, clock: 'smooth' }});
const PAUSE_S = {PS}, PAUSE_E = {PE};
const B2 = {B2}, B3 = {B3}, B4 = {B4}, B5 = {B5}, END = {END};

const ambLayer = document.getElementById('ambLayer');
[
  {{ t: '√', x: 74, y: 1520, s: 78, d: 180, r: -14 }},
  {{ t: '+', x: 960, y: 1420, s: 72, d: 210, r: 18 }},
  {{ t: '−', x: 120, y: 820, s: 84, d: 160, r: -8 }},
  {{ t: '²', x: 930, y: 540, s: 74, d: 150, r: 12 }},
  {{ t: '√', x: 890, y: 1680, s: 92, d: 220, r: 22 }},
  {{ t: '×', x: 150, y: 1280, s: 64, d: 190, r: -20 }},
  {{ t: '=', x: 940, y: 1080, s: 70, d: 170, r: 9 }},
  {{ t: '√', x: 510, y: 1610, s: 68, d: 200, r: -10 }},
].forEach((g, idx) => {{
  const el = document.createElement('div'); el.className = 'amb-glyph'; el.textContent = g.t;
  el.style.left = `${{g.x}}px`; el.style.top = `${{g.y}}px`; el.style.fontSize = `${{g.s}}px`; ambLayer.appendChild(el);
  M.kf(el, 'y', [[0, 0], [END - 1, -g.d]]);
  M.kf(el, 'rotation', [[0, g.r], [END - 1, g.r + (idx % 2 === 0 ? 28 : -28)]]);
  M.kf(el, 'opacity', [[0, 0.55], [END / 2, 0.95], [END - 1, 0.55]]);
}});
[B2, B3, B4, B5].forEach(cf => M.kf('#flashSweep', 'opacity', [[Math.max(0, cf - 2), 0], [cf + 1, 0.50, 'softLand'], [cf + 12, 0, 'softLand']]));

const SVG_NS = 'http://www.w3.org/2000/svg';
function relRect(cardEl, targetEl) {{ const c = cardEl.getBoundingClientRect(); const r = targetEl.getBoundingClientRect(); return {{ x: r.left - c.left, y: r.top - c.top, w: r.width, h: r.height }}; }}
function kRect(cardEl, id) {{
  const el = document.getElementById(id);
  const k = el.querySelector('.katex-html') || el.querySelector('.katex') || el;
  const r = relRect(cardEl, k);
  const box = el.closest('.step-row, .math-box, .formula-card, .final-calc');
  if (box && el.querySelector('.mfrac')) {{
    const br = relRect(cardEl, box);
    const bot = Math.max(r.y + r.h, br.y + br.h - 16);
    return {{ x: r.x, y: r.y, w: r.w, h: bot - r.y }};
  }}
  return r;
}}
function afterOpRect(cardEl, id, sel) {{
  const el = document.getElementById(id); const k = el.querySelector('.katex') || el; const full = relRect(cardEl, k);
  const ops = k.querySelectorAll(sel); if (!ops.length) return full;
  const op = relRect(cardEl, ops[ops.length - 1]); const x = op.x + op.w + 10;
  return {{ x, y: full.y, w: Math.max(20, (full.x + full.w) - x), h: full.h }};
}}
function addPath(svg, d, color, width = 5.2) {{
  const p = document.createElementNS(SVG_NS, 'path'); p.setAttribute('d', d); p.setAttribute('class', 'doodle-path'); p.setAttribute('stroke', color); p.setAttribute('stroke-width', String(width)); svg.appendChild(p);
  const len = Math.max(1, p.getTotalLength()); p.style.strokeDasharray = `${{len}}px`; p.style.strokeDashoffset = `${{len}}px`; p.style.opacity = '0';
  return {{ path: p, len }};
}}
function drawAt(item, atFrame, durFrames = 18) {{
  const s = Math.max(1, Math.round(atFrame)), e = s + Math.round(durFrames);
  M.kf(item.path, 'opacity', [[0, 0], [s - 1, 0], [s, 1]]);
  M.kf(item.path, 'strokeDashoffset', [[0, item.len], [s, item.len], [e, 0, 'softLand']], {{ fmt: v => `${{v}}px` }});
}}
function handUnderline(x, y, w) {{ return `M ${{x.toFixed(1)}} ${{(y+2).toFixed(1)}} Q ${{(x+w*0.32).toFixed(1)}} ${{(y+5.5).toFixed(1)}} ${{(x+w*0.65).toFixed(1)}} ${{(y-1.5).toFixed(1)}} T ${{(x+w).toFixed(1)}} ${{(y-1).toFixed(1)}}`; }}
function handCircle(cx, cy, rx, ry) {{
  return [
    `M ${{(cx-rx*0.96).toFixed(1)}} ${{(cy-ry*0.12).toFixed(1)}}`,
    `C ${{(cx-rx*1.05).toFixed(1)}} ${{(cy-ry*1.06).toFixed(1)}}, ${{(cx+rx*0.96).toFixed(1)}} ${{(cy-ry*1.12).toFixed(1)}}, ${{(cx+rx*1.02).toFixed(1)}} ${{(cy-ry*0.06).toFixed(1)}}`,
    `C ${{(cx+rx*1.06).toFixed(1)}} ${{(cy+ry*0.98).toFixed(1)}}, ${{(cx-rx*0.88).toFixed(1)}} ${{(cy+ry*1.08).toFixed(1)}}, ${{(cx-rx*0.98).toFixed(1)}} ${{(cy+ry*0.10).toFixed(1)}}`,
    `C ${{(cx-rx*1.01).toFixed(1)}} ${{(cy-ry*0.32).toFixed(1)}}, ${{(cx-rx*0.68).toFixed(1)}} ${{(cy-ry*0.72).toFixed(1)}}, ${{(cx-rx*0.36).toFixed(1)}} ${{(cy-ry*0.84).toFixed(1)}}`
  ].join(' ');
}}
function handSparkles(cx, cy, rx, ry) {{
  return [[-1.08,-0.42,-1.34,-0.56],[1.08,-0.42,1.34,-0.56],[-1.08,0.46,-1.34,0.60],[1.08,0.46,1.34,0.60]]
    .map(([x1,y1,x2,y2]) => `M ${{(cx+rx*x1).toFixed(1)}} ${{(cy+ry*y1).toFixed(1)}} L ${{(cx+rx*x2).toFixed(1)}} ${{(cy+ry*y2).toFixed(1)}}`).join(' ');
}}

function initDoodles() {{
  const c1 = document.getElementById('card1'), d1 = document.getElementById('doodle1');
  const r1 = kRect(c1, 'm-soal');
  drawAt(addPath(d1, handUnderline(r1.x - 4, r1.y + r1.h + 8, r1.w + 8), '#FACC15', 5.0), {frac(0, PS, 0.45)}, 22);

  const c2 = document.getElementById('card2'), d2 = document.getElementById('doodle2');
  const r2 = kRect(c2, 'm-b2-main');
  drawAt(addPath(d2, handUnderline(r2.x - 4, r2.y + r2.h + 8, r2.w + 8), {js_str(theme["select"])}, 5.0), {frac(B2, B3, 0.25)}, 22);
  const r2l2 = kRect(c2, 'm-leg-2');
  drawAt(addPath(d2, handUnderline(r2l2.x - 2, r2l2.y + r2l2.h + 6, r2l2.w + 4), '#34D399', 4.6), {frac(B2, B3, 0.72)}, 20);

  const c3 = document.getElementById('card3'), d3 = document.getElementById('doodle3');
  const r3tip = relRect(c3, document.getElementById('s3tip'));
  drawAt(addPath(d3, handUnderline(r3tip.x + 26, r3tip.y + r3tip.h - 4, r3tip.w - 52), '#FACC15', 4.5), {frac(B3, B4, 0.45)}, 22);
  const r33 = kRect(c3, 'm-s3-3');
  drawAt(addPath(d3, handUnderline(r33.x - 2, r33.y + r33.h + 6, r33.w + 4), '#34D399', 4.8), {frac(B3, B4, 0.80)}, 20);

  const c4 = document.getElementById('card4'), d4 = document.getElementById('doodle4');
  const r42 = kRect(c4, 'm-s4-2');
  drawAt(addPath(d4, handUnderline(r42.x - 2, r42.y + r42.h + 6, r42.w + 4), {js_str(theme["accent"])}, 4.6), {frac(B4, B5, 0.56)}, 20);
  const r43 = kRect(c4, 'm-s4-3');
  drawAt(addPath(d4, handUnderline(r43.x - 2, r43.y + r43.h + 6, r43.w + 4), '#34D399', 4.8), {frac(B4, B5, 0.82)}, 20);

  const c5 = document.getElementById('card5'), d5 = document.getElementById('doodle5');
  const rF = kRect(c5, 'm-final-line1');
  drawAt(addPath(d5, handUnderline(rF.x - 4, rF.y + rF.h + 6, rF.w + 8), {js_str(theme["select"])}, 5.0), {B5 + 28}, 20);
  const rAns = kRect(c5, 'm-ans-big');
  const ansHasFrac = !!document.getElementById('m-ans-big').querySelector('.mfrac');
  const ansRy = ansHasFrac ? Math.max(rAns.h * 0.85, 74) : (rAns.h * 0.78 + 4);
  drawAt(addPath(d5, handCircle(rAns.x + rAns.w * 0.50, rAns.y + rAns.h * 0.50, rAns.w * 0.56 + 12, ansRy), '#34D399', 6.0), {t_ans + 12}, 22);
  drawAt(addPath(d5, handSparkles(rAns.x + rAns.w * 0.50, rAns.y + rAns.h * 0.50, rAns.w * 0.62 + 12, ansRy * 0.90), '#FACC15', 5.0), {t_ans + 28}, 14);
}}
initDoodles();

// Deterministic confetti burst
const confLayer = document.getElementById('confetti5');
const CONF_COLORS = ['#34D399', '#FACC15', {js_str(theme["select"])}, {js_str(theme["accent"])}, '#A78BFA', '#FFFFFF'];
for (let i = 0; i < 18; i++) {{
  const el = document.createElement('div'); el.className = 'conf-piece';
  el.style.background = CONF_COLORS[i % CONF_COLORS.length]; el.style.left = '464px'; el.style.top = '345px'; confLayer.appendChild(el);
  const angle = (i / 18) * Math.PI * 2 + 0.15; const dist = 210 + (i % 3) * 85;
  const tx = Math.cos(angle) * dist * 1.45, ty = Math.sin(angle) * dist * 0.85 - 40; const f0 = {t_ans + 2};
  M.kf(el, 'opacity', [[0, 0], [f0 - 1, 0], [f0, 1], [f0 + 36, 0.9], [f0 + 56, 0]]);
  M.kf(el, 'x', [[0, 0], [f0, 0], [f0 + 32, tx, 'softLand'], [f0 + 56, tx * 1.15]]);
  M.kf(el, 'y', [[0, 0], [f0, 0], [f0 + 28, ty, 'softLand'], [f0 + 56, ty + 110]]);
  M.kf(el, 'rotation', [[0, 0], [f0, 0], [f0 + 56, (i % 2 === 0 ? 1 : -1) * (180 + (i % 4) * 60)]]);
  M.kf(el, 'scale', [[0, 0.4], [f0, 0.4], [f0 + 10, 1.2, 'popOver'], [f0 + 56, 0.6]]);
}}

// Thinking Countdown Ring
const ringEl = document.getElementById('thinkRing');
const RING_LEN = 2 * Math.PI * 62;
ringEl.style.strokeDasharray = `${{RING_LEN}}px`; ringEl.style.strokeDashoffset = `0px`;
M.show('#thinkPanel', PAUSE_S, PAUSE_E);
M.enter('#thinkPanel', {{ at: PAUSE_S, frames: 10, ease: 'popOver', from: {{ y: 42, scale: 0.9, opacity: 0 }} }});
M.kf(ringEl, 'strokeDashoffset', [[PAUSE_S, 0], [{c_start}, 0], [{c_1}, RING_LEN]], {{ fmt: v => `${{v}}px` }});
M.kf(ringEl, 'stroke', [[PAUSE_S, '#FACC15'], [{c_2}, '#FB7185'], [{c_1}, '#34D399']]);
M.show('#tNum3', {PS}, {c_3}); M.enter('#tNum3', {{ at: {c_start}, frames: 7, ease: 'popOver', from: {{ scale: 1.45, opacity: 0 }} }});
M.show('#tNum2', {c_3}, {c_2}); M.enter('#tNum2', {{ at: {c_3}, frames: 7, ease: 'popOver', from: {{ scale: 1.45, opacity: 0 }} }});
M.show('#tNum1', {c_2}, {c_1}); M.enter('#tNum1', {{ at: {c_2}, frames: 7, ease: 'popOver', from: {{ scale: 1.45, opacity: 0 }} }});
M.show('#tNumGo', {c_1}, {PE}); M.enter('#tNumGo', {{ at: {c_1}, frames: 7, ease: 'popOver', from: {{ scale: 1.5, opacity: 0 }} }});

M.kf('#progFill', 'scaleX', [[0, 0], [END - 1, 1]]);
M.show('#s1', 0, B2); M.show('#s2', B2, B3); M.show('#s3', B3, B4); M.show('#s4', B4, B5); M.show('#s5', B5);

M.enter('#cap1', {{ at: 0, frames: 12, ease: 'softLand', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card1', {{ at: 0, frames: 14, ease: 'snapSettle', from: {{ y: 80, scale: 0.94, opacity: 0 }} }});
M.enter('#m-soal', {{ at: 16, frames: 14, ease: 'softLand', from: {{ scale: 0.92, opacity: 0 }} }});
M.cascade(['#optA','#optB','#optC','#optD','#optE'], {{ at: 58, gaps: [10,10,10,10], fn: (el,f) => M.enter(el, {{ at: f, frames: 12, ease: 'softLand', from: {{ y: 24, opacity: 0 }} }}) }});
M.enter('#heroM1', {{ at: 14, frames: 12, ease: 'popOver', from: {{ y: 52, scale: 0.84, opacity: 0 }} }});
M.drift('#cam1', {{ prop: 'scale', from: 1.0, to: 1.022, start: 0, end: B2 }});

M.cut(B2, {{ hide: ['#s1'], show: ['#s2'] }});
M.enter('#cap2', {{ at: B2, frames: 11, ease: 'softLand', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card2', {{ at: B2, frames: 12, ease: 'snapSettle', from: {{ y: 70, scale: 0.94, opacity: 0 }} }});
M.enter('#m-b2-main', {{ at: B2 + 16, frames: 14, ease: 'crashIn', from: {{ scale: 0.85, opacity: 0 }} }});
M.enter('#leg1', {{ at: {frac(B2, B3, 0.34)}, frames: 12, ease: 'softLand', from: {{ x: -30, opacity: 0 }} }});
M.enter('#leg2', {{ at: {frac(B2, B3, 0.62)}, frames: 12, ease: 'softLand', from: {{ x: -30, opacity: 0 }} }});
M.enter('#leg3', {{ at: {frac(B2, B3, 0.82)}, frames: 12, ease: 'softLand', from: {{ x: -30, opacity: 0 }} }});
M.enter('#heroM2', {{ at: B2 + 12, frames: 12, ease: 'popOver', from: {{ y: 52, scale: 0.84, opacity: 0 }} }});
M.drift('#cam2', {{ prop: 'scale', from: 1.0, to: 1.022, start: B2, end: B3 }});

M.cut(B3, {{ hide: ['#s2'], show: ['#s3'] }});
M.enter('#cap3', {{ at: B3, frames: 11, ease: 'softLand', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card3', {{ at: B3, frames: 12, ease: 'snapSettle', from: {{ y: 70, scale: 0.94, opacity: 0 }} }});
M.enter('#s3r1', {{ at: {frac(B3, B4, 0.10)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#s3tip', {{ at: {frac(B3, B4, 0.30)}, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#s3r2', {{ at: {frac(B3, B4, 0.48)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#s3r3', {{ at: {frac(B3, B4, 0.72)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#heroM3', {{ at: B3 + 12, frames: 12, ease: 'popOver', from: {{ y: 52, scale: 0.84, opacity: 0 }} }});
M.drift('#cam3', {{ prop: 'scale', from: 1.0, to: 1.022, start: B3, end: B4 }});

M.cut(B4, {{ hide: ['#s3'], show: ['#s4'] }});
M.enter('#cap4', {{ at: B4, frames: 11, ease: 'softLand', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card4', {{ at: B4, frames: 12, ease: 'snapSettle', from: {{ y: 70, scale: 0.94, opacity: 0 }} }});
M.enter('#s4r1', {{ at: {frac(B4, B5, 0.10)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#s4tip', {{ at: {frac(B4, B5, 0.28)}, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#s4r2', {{ at: {frac(B4, B5, 0.46)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#s4r3', {{ at: {frac(B4, B5, 0.70)}, frames: 12, ease: 'softLand', from: {{ x: -36, opacity: 0 }} }});
M.enter('#heroM4', {{ at: B4 + 12, frames: 12, ease: 'popOver', from: {{ y: 52, scale: 0.84, opacity: 0 }} }});
M.drift('#cam4', {{ prop: 'scale', from: 1.0, to: 1.022, start: B4, end: B5 }});

M.cut(B5, {{ hide: ['#s4'], show: ['#s5'] }});
M.enter('#cap5', {{ at: B5, frames: 11, ease: 'softLand', from: {{ y: -24, opacity: 0 }} }});
M.enter('#card5', {{ at: B5, frames: 12, ease: 'snapSettle', from: {{ y: 70, scale: 0.94, opacity: 0 }} }});
M.enter('#m-final-line1', {{ at: B5 + 14, frames: 12, ease: 'softLand', from: {{ y: 20, opacity: 0 }} }});
M.enter('#ansHero', {{ at: {t_ans - 4}, frames: 14, ease: 'popOver', from: {{ scale: 0.78, y: 36, opacity: 0 }} }});
M.enter('#s5tip', {{ at: {min(END - 90, t_ans + 46)}, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#s5cta', {{ at: {max(t_ans + 70, END - 95)}, frames: 12, ease: 'popOver', from: {{ y: 20, scale: 0.92, opacity: 0 }} }});
M.enter('#heroM5', {{ at: B5 + 12, frames: 12, ease: 'popOver', from: {{ y: 52, scale: 0.84, opacity: 0 }} }});
M.drift('#cam5', {{ prop: 'scale', from: 1.0, to: 1.02, start: B5, end: END - 24 }});

const CAPTION_CHUNKS = {chunks_json};
const HL_WORDS = new Set({hl_words});
const normWord = (w) => w.toLowerCase().replace(/[^a-z0-9]/g, "");
const capBar = document.getElementById("captionBar");
CAPTION_CHUNKS.forEach((chunk, idx) => {{
  const el = document.createElement("div"); el.className = "caption-chunk"; el.id = `sub-${{idx}}`;
  el.innerHTML = chunk.words.map((w) => `<span class="${{HL_WORDS.has(normWord(w)) ? "hl" : ""}}">${{w}}</span>`).join("");
  capBar.appendChild(el);
  const fStart = Math.max(0, Math.round(chunk.start * FPS)), fEnd = Math.min(END - 1, Math.round(chunk.end * FPS));
  M.show(el, fStart, fEnd); M.enter(el, {{ at: fStart, frames: 7, ease: "popOver", from: {{ scale: 0.86, y: 14, opacity: 0 }} }});
}});

function sortDedup(keys) {{ keys.sort((a, b) => a[0] - b[0]); const out = []; for (const k of keys) {{ if (out.length && out[out.length - 1][0] >= k[0]) out[out.length - 1] = k; else out.push(k); }} return out; }}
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
      yKeys.push([fm, [-7,-3,-9,-4][ph], 'softLand']); rKeys.push([fm, ph % 2 === 0 ? leanDir * 2.8 : leanDir * -1.4, 'softLand']);
      sKeys.push([fm, ph % 2 === 0 ? 1.032 : 1.008, 'softLand']);
      v1Keys.push([fm, [0.85,0.42,0.98,0.56][ph], 'softLand']); v2Keys.push([fm, [0.55,1.00,0.46,0.90][ph], 'softLand']); v3Keys.push([fm, [0.92,0.50,0.72,1.00][ph], 'softLand']);
    }});
    const sf = Math.min(endF - 2, ce + 3);
    if (sf > cs) {{ yKeys.push([sf,0,'softLand']); rKeys.push([sf,leanDir*0.4,'softLand']); sKeys.push([sf,1,'softLand']); v1Keys.push([sf,0.25,'softLand']); v2Keys.push([sf,0.25,'softLand']); v3Keys.push([sf,0.25,'softLand']); }}
    stepIdx++;
  }});
  emphasisFrames.forEach(ef => {{
    if (ef <= startF + 2 || ef >= endF - 14) return;
    yKeys.push([ef-3,-2,'softLand'],[ef+5,-13,'popOver'],[ef+18,0,'softLand']); rKeys.push([ef-3,leanDir*0.5,'softLand'],[ef+5,leanDir*6.0,'popOver'],[ef+18,0,'softLand']);
    sKeys.push([ef-3,1.0,'softLand'],[ef+5,1.07,'popOver'],[ef+18,1.0,'softLand']); gKeys.push([ef+5,1.0,'popOver'],[ef+20,0.45,'softLand']);
  }});
  yKeys.push([endF-1,0]); rKeys.push([endF-1,0]); sKeys.push([endF-1,1]); gKeys.push([endF-1,0.35]); v1Keys.push([endF-1,0.25]); v2Keys.push([endF-1,0.25]); v3Keys.push([endF-1,0.25]);
  M.kf(sel,'y',sortDedup(yKeys)); M.kf(sel,'rotation',sortDedup(rKeys)); M.kf(sel,'scale',sortDedup(sKeys));
  M.kf(glowSel,'opacity',sortDedup(gKeys)); M.kf(b1,'scaleY',sortDedup(v1Keys)); M.kf(b2,'scaleY',sortDedup(v2Keys)); M.kf(b3,'scaleY',sortDedup(v3Keys));
}}

animatePresenter('1', 26, B2, 'right', [{c_start}, {c_1}]);
animatePresenter('2', B2 + 24, B3, 'left', [{frac(B2, B3, 0.25)}, {frac(B2, B3, 0.72)}]);
animatePresenter('3', B3 + 24, B4, 'right', [{frac(B3, B4, 0.45)}, {frac(B3, B4, 0.80)}]);
animatePresenter('4', B4 + 24, B5, 'left', [{frac(B4, B5, 0.56)}, {frac(B4, B5, 0.82)}]);
animatePresenter('5', B5 + 24, END - 24, 'right', [{B5 + 28}, {t_ans + 12}]);

window.__ready = Motion.loaded().then(() => {{ if (/selftest/.test(location.search)) Motion.selfTest(M, {{ samples: 24 }}); }});
</script>
</body>
</html>
"""


def render_thumb_vertical(p: dict[str, Any], theme: dict[str, str]) -> str:
    n = p["num"]
    style = theme["thumb_style"]
    hl_extra = (
        "border:none; border-radius:999px; background:linear-gradient(90deg," + theme["accent"] + "," + theme["select"] + "); transform:rotate(-1.8deg);"
        if style == "pill-tilt"
        else ("border-left:14px solid " + theme["accent"] + "; border-top:none; border-right:none; border-bottom:none; border-radius:10px; background:rgba(255,255,255,0.12);"
              if style == "split-stripe"
              else "border:6px solid " + theme["select"] + "; background:rgba(255,255,255,0.10); border-radius:12px;")
    )
    handles = (
        '<i class="handle tl"></i><i class="handle tr"></i><i class="handle bl"></i><i class="handle br"></i>'
        if style == "corner-box" else ""
    )
    mascot_side = "left: 34px;" if style == "split-stripe" else "right: 34px;"
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Thumbnail Vertical — Latihan Soal 2 No. {n}</title>
<meta name="viewport" content="width=1080, height=1920">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ width:1080px; height:1920px; overflow:hidden; background:#000; font-family:"Inter",system-ui,-apple-system,sans-serif; -webkit-font-smoothing:antialiased; }}
#main {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:{theme["ground"]}; color:{theme["ink"]}; display:flex; flex-direction:column; align-items:center; justify-content:center; padding:96px 64px; }}
.bg-world {{ position:absolute; inset:0; background:radial-gradient(960px 840px at 50% 24%,{theme["grad_1"]},transparent 64%),radial-gradient(840px 680px at 50% 78%,{theme["grad_2"]},transparent 70%),linear-gradient(180deg,{theme["bg_top"]} 0%,{theme["bg_bot"]} 100%); }}
.bg-grid {{ position:absolute; inset:0; background-image:linear-gradient({theme["grid"]} 1px,transparent 1px),linear-gradient(90deg,{theme["grid"]} 1px,transparent 1px); background-size:72px 72px; mask-image:radial-gradient(ellipse 92% 78% at 50% 50%,#000 35%,transparent 92%); -webkit-mask-image:radial-gradient(ellipse 92% 78% at 50% 50%,#000 35%,transparent 92%); }}
.content {{ position:relative; z-index:10; width:100%; display:flex; flex-direction:column; align-items:center; gap:36px; }}
.top-badge {{ display:inline-flex; align-items:center; gap:14px; padding:16px 38px; border-radius:999px; background:{theme["badge_bg"]}; border:3px solid {theme["badge_bd"]}; color:{theme["badge_tx"]}; font-size:32px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; }}
.headline-wrap {{ display:flex; flex-direction:column; align-items:center; gap:22px; text-align:center; }}
.hl-top {{ font-size:82px; font-weight:900; letter-spacing:-0.04em; line-height:0.98; color:#FFFFFF; text-shadow:0 10px 30px rgba(0,0,0,0.65); }}
.hl-select {{ position:relative; display:inline-block; padding:14px 36px 18px; font-size:60px; font-weight:900; letter-spacing:-0.03em; line-height:1; color:#FFFFFF; {hl_extra} box-shadow:0 24px 60px rgba(0,0,0,0.34); }}
.handle {{ position:absolute; width:22px; height:22px; background:#FFFFFF; border:5px solid {theme["select"]}; border-radius:3px; }}
.handle.tl {{ left:-13px; top:-13px; }} .handle.tr {{ right:-13px; top:-13px; }} .handle.bl {{ left:-13px; bottom:-13px; }} .handle.br {{ right:-13px; bottom:-13px; }}
.card-wrap {{ position:relative; width:100%; margin-top:112px; }}
.math-card {{ position:relative; z-index:10; width:100%; background:linear-gradient(180deg,{theme["card_top"]} 0%,{theme["card_bot"]} 100%); border:3px solid {theme["border"]}; border-radius:44px; padding:70px 24px 56px; text-align:center; box-shadow:0 46px 110px rgba(0,0,0,0.72),inset 0 2px 0 rgba(255,255,255,0.16); }}
.card-tag {{ display:inline-block; padding:10px 28px; border-radius:999px; background:{theme["b2_bg"]}; border:2px solid {theme["b2_bd"]}; color:{theme["b2_tx"]}; font-size:29px; font-weight:800; letter-spacing:0.05em; text-transform:uppercase; margin-bottom:34px; }}
.eq-line {{ font-size:{p.get("tv_fs", 42)}px; color:#FFFFFF; line-height:1.4; }}
.eq-ans {{ margin-top:30px; display:inline-flex; align-items:center; padding:16px 44px; border-radius:26px; background:rgba(52,211,153,0.16); border:3px solid rgba(52,211,153,0.72); color:#6EE7B7; font-size:52px; font-weight:900; }}
.mascot {{ position:absolute; {mascot_side} top:-148px; width:176px; height:262px; z-index:5; }}
.presenter-glow {{ position:absolute; left:50%; top:40%; width:220px; height:220px; transform:translate(-50%,-50%); border-radius:50%; background:radial-gradient(circle,{theme["glow"]} 0%,{theme["glow2"]} 48%,transparent 72%); z-index:1; }}
.mascot img {{ position:relative; width:100%; height:100%; object-fit:contain; object-position:top center; z-index:2; filter:drop-shadow(0 18px 28px rgba(0,0,0,0.62)); }}
.bottom-pill {{ margin-top:12px; padding:22px 40px; border-radius:999px; background:linear-gradient(90deg,#F59E0B 0%,#FACC15 100%); color:#1A1203; font-size:32px; font-weight:900; box-shadow:0 22px 54px rgba(250,204,21,0.28); text-align:center; }}
.sub-hook {{ font-size:32px; font-weight:600; color:rgba(255,255,255,0.82); text-align:center; }}
.katex-display {{ margin:0 !important; }}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-duration="1">
  <div class="bg-world"></div><div class="bg-grid"></div>
  <div class="content">
    <div class="top-badge">BAB 2 · LATIHAN 2 · {n}/30</div>
    <div class="headline-wrap">
      <div class="hl-top">{p["th_top"]}</div>
      <div class="hl-select">{p["th_hl"]}{handles}</div>
    </div>
    <div class="card-wrap">
      <div class="mascot"><div class="presenter-glow"></div><img src="../../../assets/presenter.png" alt="Presenter"></div>
      <div class="math-card">
        <div class="card-tag">SOAL NO. {n}</div>
        <div class="eq-line" id="m-eq"></div>
        <div class="eq-ans" id="m-ans"></div>
      </div>
    </div>
    <div class="bottom-pill">{p["th_pill"]}</div>
    <div class="sub-hook">{p["th_sub"]}</div>
  </div>
</div>
<script src="../../../katex/katex.min.js"></script>
<script>
katex.render({js_str(p.get("thumb_tex", p["soal_tex"]))}, document.getElementById('m-eq'), {{ displayMode:false, throwOnError:false, strict:false }});
katex.render(String.raw`= \;?`, document.getElementById('m-ans'), {{ displayMode:false, throwOnError:false, strict:false }});
window.__duration = 1; window.__seek = () => {{}}; window.__ready = document.fonts.ready;
</script>
</body>
</html>
"""


def render_thumb_youtube(p: dict[str, Any], theme: dict[str, str]) -> str:
    n = p["num"]
    style = theme["thumb_style"]
    hl_extra = (
        "border:none; border-radius:999px; background:linear-gradient(90deg," + theme["accent"] + "," + theme["select"] + "); transform:rotate(-1.6deg);"
        if style == "pill-tilt"
        else ("border-left:12px solid " + theme["accent"] + "; border-top:none; border-right:none; border-bottom:none; border-radius:8px; background:rgba(255,255,255,0.12);"
              if style == "split-stripe"
              else "border:5px solid " + theme["select"] + "; background:rgba(255,255,255,0.10); border-radius:10px;")
    )
    handles = (
        '<i class="handle tl"></i><i class="handle tr"></i><i class="handle bl"></i><i class="handle br"></i>'
        if style == "corner-box" else ""
    )
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Thumbnail YouTube — Latihan Soal 2 No. {n}</title>
<meta name="viewport" content="width=1280, height=720">
<link rel="stylesheet" href="../../../runtime/fonts.css">
<link rel="stylesheet" href="../../../katex/katex.min.css">
<style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ width:1280px; height:720px; overflow:hidden; background:#000; font-family:"Inter",system-ui,-apple-system,sans-serif; -webkit-font-smoothing:antialiased; }}
#main {{ position:relative; width:1280px; height:720px; overflow:hidden; background:{theme["ground"]}; color:{theme["ink"]}; display:flex; align-items:center; justify-content:space-between; padding:54px 54px; gap:36px; }}
.bg-world {{ position:absolute; inset:0; background:radial-gradient(760px 620px at 26% 35%,{theme["grad_1"]},transparent 65%),radial-gradient(660px 580px at 80% 62%,{theme["grad_2"]},transparent 68%),linear-gradient(135deg,{theme["bg_top"]} 0%,{theme["bg_bot"]} 100%); }}
.bg-grid {{ position:absolute; inset:0; background-image:linear-gradient({theme["grid"]} 1px,transparent 1px),linear-gradient(90deg,{theme["grid"]} 1px,transparent 1px); background-size:56px 56px; mask-image:radial-gradient(ellipse 92% 85% at 50% 50%,#000 35%,transparent 94%); -webkit-mask-image:radial-gradient(ellipse 92% 85% at 50% 50%,#000 35%,transparent 94%); }}
.left {{ position:relative; z-index:10; flex:0.95; display:flex; flex-direction:column; align-items:flex-start; gap:22px; }}
.badge {{ display:inline-flex; padding:11px 26px; border-radius:999px; background:{theme["badge_bg"]}; border:2.5px solid {theme["badge_bd"]}; color:{theme["badge_tx"]}; font-size:23px; font-weight:800; letter-spacing:0.06em; text-transform:uppercase; }}
.hl-top {{ font-size:58px; font-weight:900; letter-spacing:-0.04em; line-height:0.98; color:#FFFFFF; text-shadow:0 8px 24px rgba(0,0,0,0.65); }}
.hl-select {{ position:relative; display:inline-block; padding:10px 26px 14px; font-size:44px; font-weight:900; letter-spacing:-0.03em; line-height:1; color:#FFFFFF; {hl_extra} box-shadow:0 18px 46px rgba(0,0,0,0.34); }}
.handle {{ position:absolute; width:16px; height:16px; background:#FFFFFF; border:4px solid {theme["select"]}; border-radius:2px; }}
.handle.tl {{ left:-10px; top:-10px; }} .handle.tr {{ right:-10px; top:-10px; }} .handle.bl {{ left:-10px; bottom:-10px; }} .handle.br {{ right:-10px; bottom:-10px; }}
.sub {{ font-size:26px; font-weight:700; color:#E2E8F0; line-height:1.25; }}
.pill {{ padding:13px 24px; border-radius:999px; background:linear-gradient(90deg,#F59E0B 0%,#FACC15 100%); color:#1A1203; font-size:22px; font-weight:900; }}
.right {{ position:relative; z-index:10; flex:1.22; display:flex; justify-content:center; align-items:center; margin-top:64px; }}
.math-card {{ position:relative; z-index:10; width:100%; background:linear-gradient(180deg,{theme["card_top"]} 0%,{theme["card_bot"]} 100%); border:3px solid {theme["border"]}; border-radius:36px; padding:56px 20px 42px; text-align:center; box-shadow:0 34px 90px rgba(0,0,0,0.72),inset 0 2px 0 rgba(255,255,255,0.16); }}
.card-tag {{ display:inline-block; padding:8px 22px; border-radius:999px; background:{theme["b2_bg"]}; border:2px solid {theme["b2_bd"]}; color:{theme["b2_tx"]}; font-size:22px; font-weight:800; letter-spacing:0.05em; text-transform:uppercase; margin-bottom:24px; }}
.eq-line {{ font-size:{p.get("ty_fs", 34)}px; color:#FFFFFF; line-height:1.4; }}
.eq-ans {{ margin-top:22px; display:inline-flex; padding:12px 36px; border-radius:22px; background:rgba(52,211,153,0.16); border:3px solid rgba(52,211,153,0.72); color:#6EE7B7; font-size:42px; font-weight:900; }}
.mascot {{ position:absolute; right:28px; top:-124px; width:148px; height:220px; z-index:5; }}
.presenter-glow {{ position:absolute; left:50%; top:40%; width:180px; height:180px; transform:translate(-50%,-50%); border-radius:50%; background:radial-gradient(circle,{theme["glow"]} 0%,{theme["glow2"]} 48%,transparent 72%); z-index:1; }}
.mascot img {{ position:relative; width:100%; height:100%; object-fit:contain; object-position:top center; z-index:2; filter:drop-shadow(0 14px 22px rgba(0,0,0,0.62)); }}
.katex-display {{ margin:0 !important; }}
</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1280" data-height="720" data-duration="1">
  <div class="bg-world"></div><div class="bg-grid"></div>
  <div class="left">
    <div class="badge">BAB 2 · LATIHAN 2 · NO. {n}/30</div>
    <div class="hl-top">{p["th_top"]}</div>
    <div class="hl-select">{p["th_hl"]}{handles}</div>
    <div class="sub">{p["th_sub"]}</div>
    <div class="pill">{p["th_pill"]}</div>
  </div>
  <div class="right">
    <div style="position:relative; width:100%;">
      <div class="mascot"><div class="presenter-glow"></div><img src="../../../assets/presenter.png" alt="Presenter"></div>
      <div class="math-card">
        <div class="card-tag">Coba Tebak Dulu!</div>
        <div class="eq-line" id="m-eq"></div>
        <div class="eq-ans" id="m-ans"></div>
      </div>
    </div>
  </div>
</div>
<script src="../../../katex/katex.min.js"></script>
<script>
katex.render({js_str(p.get("thumb_tex", p["soal_tex"]))}, document.getElementById('m-eq'), {{ displayMode:false, throwOnError:false, strict:false }});
katex.render(String.raw`= \;?`, document.getElementById('m-ans'), {{ displayMode:false, throwOnError:false, strict:false }});
window.__duration = 1; window.__seek = () => {{}}; window.__ready = document.fonts.ready;
</script>
</body>
</html>
"""


def write_metadata(p: dict[str, Any], theme: dict[str, str], timing: dict[str, Any]) -> None:
    n = p["num"]
    nn = f"{n:02d}"
    note_typo = f"\nCatatan Koreksi Kunci Buku:\n{p['typo_note']}\n" if p.get("typo_note") else ""
    txt = f"""====================================================================
METADATA SIAP UPLOAD — BAB 2 BENTUK AKAR · LATIHAN SOAL 2 NO. {n} ({n}/30)
====================================================================

Tema Batch: {theme["name"]}

[OPSI JUDUL YOUTUBE / SHORTS (<= 100 karakter, tanpa < / >)]
1. {p["yt_titles"][0]}
2. {p["yt_titles"][1]}
3. {p["yt_titles"][2]}

[DESKRIPSI YOUTUBE]
Pembahasan santai & anti-ribet untuk Bab 2: Bentuk Akar — Latihan Soal 2 Nomor {n} ({n}/30)!
Ada jeda mikir 3 detik biar kamu bisa coba jawab sendiri dulu sebelum pembahasannya dibuka.

{p["prompt_plain"]}
A. {p["opts_plain"]["A"]}
B. {p["opts_plain"]["B"]}
C. {p["opts_plain"]["C"]}
D. {p["opts_plain"]["D"]}
E. {p["opts_plain"]["E"]}

Jawaban benar: Pilihan {p["ans_letter"]} ({p["opts_plain"][p["ans_letter"]]})
{note_typo}
{p["trik_kilat"]}

#MatematikaSMA #BentukAkar #LatihanSoalMatematika #TrikMatematika #BelajarBareng #Shorts

[TAG / KEYWORD]
bentuk akar, matematika sma, latihan soal bentuk akar, pembahasan soal matematika, trik cepat matematika, matematika kelas 10, soal bentuk akar pilihan ganda

[CAPTION TIKTOK / REELS]
Pause dulu & tebak sebelum timernya habis! ⏸️
{p["th_sub"]}
Jawabannya Pilihan {p["ans_letter"]} ✓ — simpan buat belajar ulangan ya!

#matematika #matematikasma #bentukakar #trikmatematika #belajarbareng #edukasi

[DAFTAR FILE ASET]
- Video MP4: out/bab-02-latihan-soal-2/latihan-soal-{nn}-bentuk-akar.mp4 ({timing["duration"]:.2f}s, 1080x1920, 30 fps)
- Thumbnail Vertical (9:16): out/bab-02-latihan-soal-2/thumbnail-latihan-soal-{nn}-vertical.png
- Thumbnail YouTube (16:9): out/bab-02-latihan-soal-2/thumbnail-latihan-soal-{nn}-youtube.png
- Source HTML: chapters/bab-02-bentuk-akar/latihan-soal-{nn}/index.html
- Audio Mix (VO + SFX): chapters/bab-02-bentuk-akar/latihan-soal-{nn}/audio/vo_norm.wav (arboTTS: nina + SFX, -14 LUFS, 48 kHz stereo)
"""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / f"latihan-soal-{nn}-bentuk-akar.txt").write_text(txt, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--batch", required=True, help="JSON file describing batch problems")
    ap.add_argument("--only", help="Comma-separated problem numbers to build")
    ap.add_argument("--skip-audio", action="store_true", help="Reuse existing audio/timing.json")
    args = ap.parse_args()

    spec = json.loads(Path(args.batch).read_text(encoding="utf-8"))
    theme_key = spec["theme"]
    if theme_key not in THEMES:
        raise SystemExit(f"Unknown theme: {theme_key}. Available: {list(THEMES)}")
    theme = THEMES[theme_key]
    only_set = {int(x.strip()) for x in args.only.split(",")} if args.only else None

    for p in spec["problems"]:
        n = int(p["num"])
        if only_set and n not in only_set:
            continue
        nn = f"{n:02d}"
        lesson_dir = CHAP_DIR / f"latihan-soal-{nn}"
        lesson_dir.mkdir(parents=True, exist_ok=True)
        print(f"=== Building No. {n} ({theme['name']}) ===")
        if args.skip_audio and (lesson_dir / "audio" / "timing.json").exists():
            timing = json.loads((lesson_dir / "audio" / "timing.json").read_text(encoding="utf-8"))
        else:
            timing = build_audio(p, lesson_dir)

        chunks_json = (lesson_dir / "audio" / "chunks.json").read_text(encoding="utf-8")
        (lesson_dir / "index.html").write_text(render_index_html(p, theme, timing, chunks_json), encoding="utf-8")
        (lesson_dir / "thumb-vertical.html").write_text(render_thumb_vertical(p, theme), encoding="utf-8")
        (lesson_dir / "thumb-youtube.html").write_text(render_thumb_youtube(p, theme), encoding="utf-8")
        write_metadata(p, theme, timing)
        print(f"  -> OK ({timing['duration']:.2f}s, b2..b5={[timing['b2'], timing['b3'], timing['b4'], timing['b5']]})")


if __name__ == "__main__":
    main()
