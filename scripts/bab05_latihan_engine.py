#!/usr/bin/env python3
"""bab05_latihan_engine.py - Shared HyperFrames engine for Bab 5 Persamaan Kuadrat:
LATIHAN SOAL 5 (No. 1-43), presenter Azzam + Edge TTS Ardi (id-ID-ArdiNeural),
6 distinct visual themes (one per batch of 8 questions).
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
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BAB_SLUG = "bab-05-persamaan-kuadrat"
BAB_DIR = ROOT / "chapters" / BAB_SLUG
OUT_DIR = ROOT / "out" / BAB_SLUG

FPS = 30
SR = 44100
INTER_LINE_GAP = 0.50
DEFAULT_THINK_SEC = 12.0
TAIL_HOLD = 1.20
VOICE = "id-ID-ArdiNeural"
PRESENTER = "presenter-azzam.png"

# Six unmistakably distinct dark-mode SaaS visual themes for Batches 1-6
THEMES: dict[str, dict] = {
    # Batch 1 (No. 1-8): Arctic Cobalt & Solar Cyan
    "cobalt": {
        "name": "Arctic Cobalt & Solar Cyan",
        "bg": "#070d18",
        "glow1": "#0c2d57",
        "glow2": "#10323f",
        "card": "#0f1829",
        "card_inner": "#09101c",
        "border": "#243b5e",
        "accent": "#38bdf8",
        "accent_soft": "#0c2940",
        "gold": "#facc15",
        "gold_soft": "#2c2408",
        "amber": "#eab308",
        "trap": "#fecaca",
        "trap_bg": "#361419",
        "trap_border": "#f43f5e",
        "text": "#f8fafc",
        "muted": "#cbd5e1",
        "ink": "#facc15",
        "ans_num_bg": "#38bdf8",
        "ans_num_fg": "#041220",
        "cap_hi": "#facc15",
        "pattern_css": (
            "background-image: linear-gradient(rgba(56,189,248,0.06) 1px, transparent 1px), "
            "linear-gradient(90deg, rgba(56,189,248,0.06) 1px, transparent 1px); "
            "background-size: 40px 40px;"
        ),
        "presenter_side": "right",
        "presenter_radius": "24px 8px 24px 8px",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.54), 0 0 0 5px rgba(56,189,248,0.22)",
        "prob_accent_border": "border-top: 7px solid #38bdf8; border-left: 4px solid #facc15;",
        "ans_accent_border": "border-left: 9px solid #facc15; border-top: 3px solid #38bdf8;",
    },
    # Batch 2 (No. 9-16): Volcanic Crimson & Warm Ivory Gold
    "crimson": {
        "name": "Volcanic Crimson & Warm Ivory Gold",
        "bg": "#12070b",
        "glow1": "#451020",
        "glow2": "#311a0a",
        "card": "#1e0e14",
        "card_inner": "#12080c",
        "border": "#522536",
        "accent": "#fb7185",
        "accent_soft": "#3a1320",
        "gold": "#fcd34d",
        "gold_soft": "#332508",
        "amber": "#f59e0b",
        "trap": "#fde68a",
        "trap_bg": "#361e0c",
        "trap_border": "#fb923c",
        "text": "#fff1f2",
        "muted": "#fecdd3",
        "ink": "#fcd34d",
        "ans_num_bg": "#fb7185",
        "ans_num_fg": "#1e060b",
        "cap_hi": "#fcd34d",
        "pattern_css": (
            "background-image: radial-gradient(rgba(251,113,133,0.12) 1.6px, transparent 1.6px); "
            "background-size: 28px 28px;"
        ),
        "presenter_side": "left",
        "presenter_radius": "94px 94px 20px 20px",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.56), 0 0 0 5px rgba(252,211,77,0.22)",
        "prob_accent_border": "border-bottom: 7px solid #fb7185; border-right: 4px solid #fcd34d;",
        "ans_accent_border": "border-right: 9px solid #fb7185; border-bottom: 3px solid #fcd34d;",
    },
    # Batch 3 (No. 17-24): Emerald Chalkboard & Tangerine
    "emerald": {
        "name": "Emerald Chalkboard & Tangerine",
        "bg": "#06120e",
        "glow1": "#0a3326",
        "glow2": "#2e1a09",
        "card": "#0e1f1a",
        "card_inner": "#081410",
        "border": "#224a3e",
        "accent": "#34d399",
        "accent_soft": "#0c2e22",
        "gold": "#fb923c",
        "gold_soft": "#341c0a",
        "amber": "#f97316",
        "trap": "#fecaca",
        "trap_bg": "#361317",
        "trap_border": "#ef4444",
        "text": "#f0fdf4",
        "muted": "#bbf7d0",
        "ink": "#fb923c",
        "ans_num_bg": "#34d399",
        "ans_num_fg": "#051912",
        "cap_hi": "#fde047",
        "pattern_css": (
            "background-image: repeating-linear-gradient(-45deg, rgba(52,211,153,0.05) 0px, "
            "rgba(52,211,153,0.05) 2px, transparent 2px, transparent 34px);"
        ),
        "presenter_side": "right",
        "presenter_radius": "28px",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.54), 0 0 0 5px rgba(251,146,60,0.24)",
        "prob_accent_border": "border-left: 8px solid #34d399; border-top: 3px solid #fb923c;",
        "ans_accent_border": "border-top: 8px solid #fb923c; border-left: 3px solid #34d399;",
    },
    # Batch 4 (No. 25-32): Amethyst Dusk & Laser Peach
    "amethyst": {
        "name": "Amethyst Dusk & Laser Peach",
        "bg": "#0e0819",
        "glow1": "#31165e",
        "glow2": "#3b1730",
        "card": "#19102b",
        "card_inner": "#100a1c",
        "border": "#3f2c66",
        "accent": "#a78bfa",
        "accent_soft": "#241740",
        "gold": "#fda4af",
        "gold_soft": "#3a1522",
        "amber": "#fb7185",
        "trap": "#fde68a",
        "trap_bg": "#35210c",
        "trap_border": "#f59e0b",
        "text": "#f5f3ff",
        "muted": "#ddd6fe",
        "ink": "#fde047",
        "ans_num_bg": "#a78bfa",
        "ans_num_fg": "#120926",
        "cap_hi": "#fde047",
        "pattern_css": (
            "background-image: radial-gradient(rgba(167,139,250,0.13) 1.5px, transparent 1.5px), "
            "radial-gradient(rgba(253,164,175,0.08) 1.5px, transparent 1.5px); "
            "background-size: 36px 36px; background-position: 0 0, 18px 18px;"
        ),
        "presenter_side": "left",
        "presenter_radius": "50%",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.56), 0 0 0 5px rgba(167,139,250,0.28)",
        "prob_accent_border": "border-right: 8px solid #a78bfa; border-bottom: 3px solid #fda4af;",
        "ans_accent_border": "border-bottom: 8px solid #fda4af; border-right: 3px solid #a78bfa;",
    },
    # Batch 5 (No. 33-40): Bronze Atelier & Electric Teal
    "bronze": {
        "name": "Bronze Atelier & Electric Teal",
        "bg": "#110d08",
        "glow1": "#3e270c",
        "glow2": "#0b2e2c",
        "card": "#1d160e",
        "card_inner": "#120e09",
        "border": "#4d3a24",
        "accent": "#2dd4bf",
        "accent_soft": "#0b2c28",
        "gold": "#f59e0b",
        "gold_soft": "#332107",
        "amber": "#d97706",
        "trap": "#fecaca",
        "trap_bg": "#361414",
        "trap_border": "#ef4444",
        "text": "#fffbeb",
        "muted": "#fde68a",
        "ink": "#2dd4bf",
        "ans_num_bg": "#f59e0b",
        "ans_num_fg": "#1a1104",
        "cap_hi": "#2dd4bf",
        "pattern_css": (
            "background-image: repeating-linear-gradient(45deg, rgba(245,158,11,0.045) 0px, "
            "rgba(245,158,11,0.045) 2px, transparent 2px, transparent 30px);"
        ),
        "presenter_side": "right",
        "presenter_radius": "38px 10px 38px 10px",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.55), 0 0 0 5px rgba(45,212,191,0.22)",
        "prob_accent_border": "border-top: 7px solid #f59e0b; border-right: 4px solid #2dd4bf;",
        "ans_accent_border": "border-right: 9px solid #2dd4bf; border-top: 3px solid #f59e0b;",
    },
    # Batch 6 (No. 41-43): Prism Graphite & Neon Lime-Fuchsia
    "prism": {
        "name": "Prism Graphite & Neon Lime-Fuchsia",
        "bg": "#0a0c10",
        "glow1": "#29102e",
        "glow2": "#162a0d",
        "card": "#141720",
        "card_inner": "#0c0e14",
        "border": "#303647",
        "accent": "#a3e635",
        "accent_soft": "#1b2a0f",
        "gold": "#f472b6",
        "gold_soft": "#341126",
        "amber": "#ec4899",
        "trap": "#fde68a",
        "trap_bg": "#32200a",
        "trap_border": "#f59e0b",
        "text": "#f8fafc",
        "muted": "#cbd5e1",
        "ink": "#f472b6",
        "ans_num_bg": "#a3e635",
        "ans_num_fg": "#0b1404",
        "cap_hi": "#a3e635",
        "pattern_css": (
            "background-image: linear-gradient(rgba(244,114,182,0.05) 1px, transparent 1px), "
            "linear-gradient(90deg, rgba(163,230,53,0.05) 1px, transparent 1px); "
            "background-size: 32px 32px;"
        ),
        "presenter_side": "left",
        "presenter_radius": "16px 68px 16px 68px",
        "presenter_ring": "0 12px 32px rgba(0,0,0,0.56), 0 0 0 5px rgba(244,114,182,0.24)",
        "prob_accent_border": "border-bottom: 7px solid #a3e635; border-left: 4px solid #f472b6;",
        "ans_accent_border": "border-left: 9px solid #f472b6; border-bottom: 3px solid #a3e635;",
    },
}


def run_cmd(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=str(ROOT),
        check=True,
        text=True,
        capture_output=capture,
        encoding="utf-8",
        errors="replace",
    )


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

    think_sec = float(q.get("think_sec", DEFAULT_THINK_SEC))
    script_lines = [q["hook_vo"]] + [s["vo"] for s in q["steps"]]
    vo_txt.write_text("\n".join(script_lines) + "\n", encoding="utf-8")

    if not skip_tts or not (vo_mp3.exists() and lines_path.exists() and words_path.exists()):
        print(f"  [TTS] Generating Ardi VO for latihan-05-soal-{q['num']:02d}...")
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
        raise RuntimeError(f"latihan-05-soal-{q['num']:02d}: found {len(est_words)} estimated word timings!")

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
        raise RuntimeError(f"latihan-05-soal-{q['num']:02d}: unmatched words ({w_idx} vs {len(words)})")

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
            target_next = timer_start + think_sec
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
        "thinkSec": think_sec,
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


def build_html_and_assets(q: dict, lesson_dir: Path, timing: dict, theme_key: str) -> None:
    t = THEMES[theme_key]
    num_s = f"{q['num']:02d}"
    duration = timing["duration"]
    timer_start = timing["timerStart"]
    think_sec = int(round(timing["thinkSec"]))
    lines = timing["lines"]
    words = timing["words"]

    beat_starts = [0.0] + [lines[i]["start"] for i in range(1, len(lines))]
    beat_ends = beat_starts[1:] + [duration]
    chunks = group_caption_chunks(lines, words, timer_start, duration)

    visual_h = int(q.get("problem_height", 360))
    answer_top = 286 + visual_h + 24
    answer_h = 1528 - answer_top

    header_flex = "row-reverse" if t["presenter_side"] == "left" else "row"
    title_align = "flex-end" if t["presenter_side"] == "left" else "flex-start"
    title_text_align = "right" if t["presenter_side"] == "left" else "left"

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
.bg-tex {{
  position: absolute; inset: 0; pointer-events: none;
  {t['pattern_css']}
}}

/* Top Header */
.top-bar {{
  position: absolute; z-index: 12; top: 64px; left: 52px; width: 920px; height: 198px;
  display: flex; flex-direction: {header_flex}; align-items: center; justify-content: space-between; gap: 22px;
}}
.title-box {{ flex: 1; min-width: 0; display: flex; flex-direction: column; align-items: {title_align}; text-align: {title_text_align}; gap: 12px; }}
.badge-pill {{
  margin: 0; padding: 8px 20px; border-radius: 8px;
  display: inline-flex; align-items: center; gap: 10px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']}; color: {t['gold']};
  font-size: 24px; font-weight: 870; letter-spacing: .06em; white-space: nowrap;
}}
.badge-sq {{ width: 12px; height: 12px; background: {t['accent']}; transform: rotate(45deg); display: inline-block; }}
h1 {{
  margin: 0; font-size: 60px; font-weight: 890; line-height: 1.02; letter-spacing: -2.1px;
  color: {t['text']};
}}
.presenter {{
  position: relative; flex: 0 0 184px; width: 184px; height: 192px;
  border-radius: {t['presenter_radius']}; border: 4px solid {t['accent']};
  background: radial-gradient(circle at 50% 78%, {t['glow1']}, {t['card_inner']} 78%);
  box-shadow: {t['presenter_ring']};
  overflow: hidden;
}}
.presenter img {{ width: 100%; height: 100%; object-fit: cover; object-position: center top; display: block; }}
.voice {{
  position: absolute; left: 50%; transform: translateX(-50%); bottom: 9px;
  display: flex; gap: 5px; align-items: center;
  padding: 5px 10px; border: 2px solid {t['gold']}; border-radius: 8px; background: {t['card_inner']};
}}
.voice i {{ width: 5px; height: 14px; border-radius: 2px; background: {t['accent']}; transform-origin: center bottom; }}

/* Problem Deck */
.problem-deck {{
  position: absolute; z-index: 10; top: 286px; left: 52px; width: 920px; height: {visual_h}px;
  border-radius: 22px; border: 2px solid {t['border']}; {t['prob_accent_border']}
  background: {t['card']};
  box-shadow: 0 18px 44px rgba(0,0,0,0.46);
  padding: 18px 30px 20px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px;
  overflow: hidden;
}}
.problem-text {{
  margin: 0; font-size: {q.get('problem_font', 36)}px; font-weight: 660; line-height: 1.24; color: {t['text']};
  text-align: center;
}}
.problem-text strong {{ color: {t['gold']}; font-weight: 850; }}
.problem-math {{ font-size: 68px; color: {t['text']}; white-space: nowrap; text-align: center; }}
.problem-math.md {{ font-size: 54px; }}
.chip-row {{ display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: wrap; }}
.chip {{
  padding: 9px 20px; border-radius: 10px;
  border: 2px solid {t['accent']}; background: {t['accent_soft']}; color: {t['text']};
  font-size: 34px; font-weight: 790;
}}

/* Active Answer/Step Deck */
.answer-deck {{
  position: absolute; z-index: 10; top: {answer_top}px; left: 52px; width: 920px; height: {answer_h}px;
  border-radius: 22px; border: 2px solid {t['border']}; {t['ans_accent_border']}
  background: {t['card']};
  box-shadow: 0 20px 46px rgba(0,0,0,0.48);
  overflow: hidden;
}}
.scene-clip {{ position: absolute; inset: 0; }}
.step-inner {{
  position: absolute; inset: 0; padding: 26px 34px;
  display: flex; flex-direction: column;
}}
.step-head {{
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 14px;
}}
.step-badge {{
  padding: 8px 16px; border-radius: 8px;
  background: {t['accent_soft']}; border: 2px solid {t['accent']}; color: {t['accent']};
  font-size: 24px; font-weight: 880; letter-spacing: .05em; white-space: nowrap;
}}
.step-title {{
  flex: 1; margin: 0; font-size: 38px; font-weight: 840; letter-spacing: -1px;
  color: {t['text']}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.options-wrap {{ flex: 1; display: flex; flex-direction: column; justify-content: center; }}
.options {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin: 0; padding: 0; list-style: none;
}}
.options.stack {{ grid-template-columns: 1fr; gap: 12px; }}
.options li {{
  display: flex; align-items: center; gap: 18px; padding: 14px 20px;
  border: 2px solid {t['border']}; border-radius: 14px; background: {t['card_inner']};
  font-size: 46px; font-weight: 780; color: {t['text']};
}}
.options.stack li {{ padding: 12px 22px; font-size: 42px; }}
.options b {{
  display: grid; place-items: center; flex: 0 0 56px; height: 56px; border-radius: 12px;
  font-size: 34px; font-weight: 900;
  color: {t['ans_num_fg']}; background: {t['gold']}; border: 2px solid {t['amber']};
}}
.options .opt-tex {{ white-space: nowrap; }}

.rows-area {{
  position: relative; flex: 1;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 36px;
}}
.rows-area.has-svg {{ gap: 18px; justify-content: center; }}
.diag-svg {{ width: 812px; height: auto; display: block; flex-shrink: 0; }}
.formula-row {{
  width: 100%; display: flex; align-items: center; justify-content: center; text-align: center;
  white-space: nowrap; color: {t['text']}; font-size: 70px;
}}
.formula-row.xl {{ font-size: 84px; }}
.formula-row.lg {{ font-size: 68px; }}
.formula-row.md {{ font-size: 54px; }}
.formula-row.sm {{ font-size: 46px; }}
.formula-row.c-accent {{ color: {t['accent']}; }}
.formula-row.c-gold {{ color: {t['gold']}; }}
.formula-row.c-text {{ color: {t['text']}; }}
.katex {{ font-size: 1em; }}

.note-box {{
  margin-top: 10px; padding: 13px 20px; border-radius: 10px;
  border: 2px solid {t['border']}; border-left: 6px solid {t['accent']}; background: {t['card_inner']};
  font-size: 32px; font-weight: 680; line-height: 1.26; color: {t['muted']}; text-align: center;
}}
.trap-box {{
  margin-top: 10px; padding: 13px 20px; border-radius: 12px;
  border: 2px solid {t['trap_border']}; background: {t['trap_bg']};
  font-size: 30px; font-weight: 760; line-height: 1.26; color: {t['trap']}; text-align: center;
}}
.answer-banner {{
  display: inline-flex; align-items: center; justify-content: center; align-self: center; gap: 18px;
  padding: 14px 32px; border-radius: 16px;
  background: {t['accent_soft']}; border: 3px solid {t['accent']};
  font-size: 50px; font-weight: 860; color: {t['text']}; margin-top: 6px; max-width: 100%;
}}
.answer-banner b {{
  display: grid; place-items: center; flex: 0 0 64px; width: 64px; height: 64px; border-radius: 14px;
  background: {t['ans_num_bg']}; color: {t['ans_num_fg']}; font-size: 40px; font-weight: 900;
}}
.trick-box {{
  margin-top: 12px; padding: 15px 20px; border-radius: 14px;
  border: 2px solid {t['gold']}; background: {t['gold_soft']};
  font-size: 31px; font-weight: 740; line-height: 1.26; color: {t['gold']}; text-align: center;
}}
.trick-box strong {{ color: {t['text']}; letter-spacing: .04em; margin-right: 6px; }}

/* Hand-drawn SVG annotation layer */
.scribble {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 6; }}
.scribble path {{
  fill: none; stroke: {t['ink']}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round;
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
  padding: 14px 26px; border-radius: 16px;
  background: rgba(10, 12, 18, 0.96); border: 2px solid {t['accent']};
  font-size: 46px; font-weight: 780; line-height: 1.22; color: {t['text']};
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
    pm_cls = f'problem-math {q.get("problem_math_size", "")}'.strip()
    prob_math_html = f'<div class="{pm_cls}" data-tex="{escape_attr(q["problem_tex"])}"></div>' if q.get("problem_tex") else ""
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
      <h2 class="step-title">Coba jawab dalam {think_sec} detik!</h2>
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
            extra += f'<div id="s{s_idx}-ans" class="answer-banner"><b>{html_lib.escape(step["answer_letter"])}</b><span class="ans-tex" data-tex="{escape_attr(step["answer_text"])}"></span></div>'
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
  <title>Bab 5 Latihan 5 Soal {num_s} · {html_lib.escape(q['short_topic'])}</title>
  <link rel="stylesheet" href="assets/katex/katex.min.css">
  <style>{css}</style>
</head>
<body>
  <main id="main" data-composition-id="main" data-width="1080" data-height="1920" data-fps="30" data-duration="{duration:.6f}" data-start="0">
    <div class="bg-tex" data-layout-ignore></div>

    <header class="top-bar">
      <div class="title-box">
        <p class="badge-pill"><span class="badge-sq"></span>BAB 5 · LATIHAN 5 · NO. {num_s}</p>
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
      <div class="timer-row"><span>WAKTU BERPIKIR</span><strong id="seconds">{think_sec}</strong></div>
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
        "thinkSec": think_sec,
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
      el.style.fontSize = Math.max(32, base * avail / w) + 'px';
    }
  });
  document.querySelectorAll('.answer-banner .ans-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const banner = el.closest('.answer-banner');
    if (!k || !banner) return;
    const avail = 820 - 150;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(banner).fontSize);
      el.style.fontSize = Math.max(28, base * avail / w) + 'px';
    }
  });
  document.querySelectorAll('.options .opt-tex').forEach(el => {
    const k = el.querySelector('.katex');
    const li = el.closest('li');
    if (!k || !li) return;
    const avail = li.clientWidth - 114;
    const w = k.getBoundingClientRect().width;
    if (avail > 0 && w > avail) {
      const base = parseFloat(getComputedStyle(li).fontSize);
      el.style.fontSize = Math.max(26, base * avail / w) + 'px';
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
      const padX = 22, padY = 14;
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

  for (let i = 0; i < D.beatStarts.length; i++) {
    const a = F(D.beatStarts[i]);
    const b = i + 1 < D.beatStarts.length ? F(D.beatStarts[i + 1]) : F(D.duration);
    M.show(`#beat-${i}`, a, b);
  }

  const tStart = F(D.timerStart);
  const tEnd = F(D.beatStarts[1]);
  M.show('#timer', tStart, tEnd);
  M.kf('#timer-fill', 'scaleX', [[tStart, 1], [tEnd, 0, 'cruise']]);
  M.kf('#seconds', 'textContent', [[tStart, D.thinkSec], [tEnd, 0]], {
    step: fps, ease: 'cruise', fmt: v => String(Math.max(0, Math.round(v)))
  });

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

  M.kf('#progress-fill', 'scaleX', [[0, 0], [F(D.duration), 1, 'cruise']]);

  window.addEventListener('hf-seek', e => M.seek(e.detail.time));
  M.seek(0);
  window.__timelines = window.__timelines || {};
  window.__timelines.main = M.tl;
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
  <title>Thumbnail Latihan 5 Soal {num_s}</title>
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
    .tex {{ position: absolute; inset: 0; pointer-events: none; {t['pattern_css']} }}
    .pill {{
      display: inline-flex; align-items: center; gap: 12px; align-self: flex-start; margin: 0;
      padding: {'12px 26px' if vertical else '9px 22px'}; border-radius: 8px;
      background: {t['gold_soft']}; border: 3px solid {t['gold']}; color: {t['gold']};
      font-size: {'30px' if vertical else '22px'}; font-weight: 880; letter-spacing: .06em; z-index: 10;
    }}
    .sq {{ width: 14px; height: 14px; background: {t['accent']}; transform: rotate(45deg); display: inline-block; }}
    h1 {{
      margin: {'26px 0 12px' if vertical else '20px 0 10px'};
      font-size: {'102px' if vertical else '72px'}; font-weight: 900; line-height: 1.02; letter-spacing: -3px;
      max-width: {'960px' if vertical else '710px'}; z-index: 10;
    }}
    .sub {{
      margin: 0; font-size: {'43px' if vertical else '32px'}; font-weight: 790; color: {t['accent']};
      max-width: {'960px' if vertical else '690px'}; z-index: 10;
    }}
    .person {{
      position: absolute; z-index: 5; object-fit: contain; object-position: center bottom;
      {'left: 50%; transform: translateX(-50%); top: 650px; width: 810px; height: 900px;' if vertical else 'right: 16px; top: 44px; width: 520px; height: 676px;'}
    }}
    .card-wrap {{
      {'position: absolute; left: 60px; right: 60px; bottom: 132px; z-index: 10; margin-top: 112px;' if vertical else 'position: relative; z-index: 10; margin-top: auto; max-width: 720px;'}
    }}
    .card {{
      background: {t['card']}; border: 3px solid {t['accent']}; {t['prob_accent_border']} border-radius: 22px;
      padding: {'42px 34px' if vertical else '26px 32px'};
      box-shadow: 0 24px 56px rgba(0,0,0,0.56); text-align: center;
    }}
    .math {{ font-size: {'68px' if vertical else '48px'}; color: {t['gold']}; white-space: nowrap; }}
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
    <div class="tex"></div>
    <p class="pill"><span class="sq"></span>BAB 5 · LATIHAN 5 · NO. {num_s}</p>
    <h1>{title_html}</h1>
    <p class="sub">{html_lib.escape(q['thumb_sub'])}</p>
    <img class="person" src="assets/{PRESENTER}" alt="">
    <div class="card-wrap">
      <div class="card">
        <div class="math" id="f"></div>
        <p class="cta">Bisa jawab dalam {think_sec} detik?</p>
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
      if (avail > 0 && kw > avail) el.style.fontSize = Math.max(30, parseFloat(getComputedStyle(el).fontSize) * avail / kw) + 'px';
    }}
    window.__ready = document.fonts.ready;
  </script>
</body>
</html>
"""
        (lesson_dir / fname).write_text(t_html, encoding="utf-8")

    # SEO metadata .txt (tanpa bocor jawaban & tanpa < / >)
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

{q['seo_summary']} Coba jawab dulu selama hitung mundur {think_sec} detik sebelum lihat pembahasan dan trik kilatnya di video!

Sumber: Big Book Matematika SMA (bab-05-persamaan-kuadrat.pdf), LATIHAN SOAL 5, Nomor {q['num']}, halaman cetak {q['page']}. Ini adalah materi latihan dan bekal belajar ujian, bukan naskah resmi ujian.

TAG
{q['seo_tags']}

HASHTAG
#PersamaanKuadrat #MatematikaSMA #TKAMatematika #UTBKSNBT #Shorts

CAPTION REELS/TIKTOK
{q['tiktok_cap']}

ASET
latihan-05-soal-{num_s}.mp4
thumbnail-latihan-05-soal-{num_s}-youtube.png
thumbnail-latihan-05-soal-{num_s}-vertical.png

TEKNIS
HyperFrames 0.10.85 · 1080×1920 · 30 fps
Tema: {t['name']}
Presenter: {PRESENTER} · Narasi: {VOICE}, rate +4%, pitch +0Hz
Durasi: {duration:.3f} detik ({round(duration * FPS)} frame)
"""
    (OUT_DIR / f"latihan-05-soal-{num_s}.txt").write_text(meta, encoding="utf-8")


def load_lesson_data(lesson_dir: Path) -> dict:
    raw = (lesson_dir / "lesson-data.js").read_text(encoding="utf-8")
    prefix = "window.LESSON_DATA = "
    assert raw.startswith(prefix)
    body = raw[len(prefix):].rstrip().rstrip(";")
    return json.loads(body)


def make_360px_sheet(pngs: list[Path], out_path: Path) -> None:
    if not pngs:
        return
    thumbs = []
    for p in pngs:
        im = Image.open(p).convert("RGB")
        new_h = int(round(im.height * 360 / im.width))
        thumbs.append(im.resize((360, new_h), Image.Resampling.LANCZOS))
    cols = min(3, len(thumbs))
    rows = (len(thumbs) + cols - 1) // cols
    tw, th = thumbs[0].size
    pad = 12
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (10, 12, 17))
    for i, t_im in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(t_im, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(out_path, quality=92)


def qa_lesson(num: int) -> None:
    num_s = f"{num:02d}"
    lesson_dir = BAB_DIR / f"latihan-05-soal-{num_s}"
    rel_dir = f"chapters/{BAB_SLUG}/latihan-05-soal-{num_s}"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"=== QA latihan-05-soal-{num_s} ===")
    res = subprocess.run(
        ["node", "scripts/hyperframes.mjs", "check", rel_dir, "--json"],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else {}
    errors = data.get("errors", [])
    warnings = data.get("warnings", [])
    print(f"  [CHECK] rc={res.returncode} errors={len(errors)} warnings={len(warnings)}")
    if res.returncode != 0 or errors:
        if res.stderr.strip():
            print("   STDERR:", res.stderr.strip()[:600])
        for e in errors[:10]:
            print("   ERR:", e)
        raise RuntimeError(f"hyperframes check failed for latihan-05-soal-{num_s}")
    if warnings:
        for w in warnings[:4]:
            print("   WARN:", w.get("code") or w.get("message") or str(w)[:120])

    ld = load_lesson_data(lesson_dir)
    at_times = [min(1.6, ld["timerStart"] * 0.5), ld["timerStart"] + ld["thinkSec"] * 0.45]
    for i in range(1, len(ld["beatStarts"])):
        a, b = ld["beatStarts"][i], ld["beatEnds"][i]
        at_times.append(round(a + (b - a) * 0.88, 2))
    at_arg = ",".join(f"{t:.2f}" for t in at_times)

    stills_dir = lesson_dir / "stills"
    if stills_dir.exists():
        shutil.rmtree(stills_dir)
    stills_dir.mkdir(parents=True, exist_ok=True)
    run_cmd([
        "node", "scripts/hyperframes.mjs", "snapshot", rel_dir,
        "--at", at_arg, "--no-end", "--output", f"{rel_dir}/stills",
    ])
    pngs = sorted(stills_dir.glob("frame-*.png"))
    make_360px_sheet(pngs, stills_dir / "preview-360px.jpg")
    print(f"  [SNAPSHOT] {len(pngs)} stills + preview-360px.jpg")

    for kind, w, h, out_name in (
        ("thumb-vertical.html", 1080, 1920, f"thumbnail-latihan-05-soal-{num_s}-vertical.png"),
        ("thumb-youtube.html", 1280, 720, f"thumbnail-latihan-05-soal-{num_s}-youtube.png"),
    ):
        tmp_out = lesson_dir / f"stills_{kind.split('.')[0]}"
        if tmp_out.exists():
            shutil.rmtree(tmp_out)
        run_cmd([
            "node", "scripts/render.mjs", f"{rel_dir}/{kind}",
            "--width", str(w), "--height", str(h), "--still", "0",
            f"{rel_dir}/{tmp_out.name}",
        ])
        rendered = sorted(tmp_out.glob("*.png"))
        assert rendered, f"No thumbnail produced for {kind}"
        dst = OUT_DIR / out_name
        shutil.copy2(rendered[0], dst)
        size_mb = dst.stat().st_size / (1024 * 1024)
        assert size_mb < 2.0, f"Thumbnail too big: {dst} ({size_mb:.2f} MB)"
        print(f"  [THUMB] {out_name} ({size_mb:.2f} MB)")


def render_and_verify(num: int) -> None:
    num_s = f"{num:02d}"
    rel_dir = f"chapters/{BAB_SLUG}/latihan-05-soal-{num_s}"
    out_mp4 = OUT_DIR / f"latihan-05-soal-{num_s}.mp4"
    rel_mp4 = f"out/{BAB_SLUG}/latihan-05-soal-{num_s}.mp4"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"=== RENDER latihan-05-soal-{num_s} ===")
    run_cmd([
        "node", "scripts/hyperframes.mjs", "render", rel_dir,
        "--fps", "30", "--quality", "delivery", "--crf", "18",
        "-o", rel_mp4,
    ])
    probe = run_cmd([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size,bit_rate:stream=codec_type,codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels",
        "-of", "json", str(out_mp4),
    ], capture=True)
    info = json.loads(probe.stdout)
    v_stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    a_stream = next(s for s in info["streams"] if s["codec_type"] == "audio")
    assert v_stream["codec_name"] == "h264"
    assert v_stream["pix_fmt"] == "yuv420p"
    assert v_stream["width"] == 1080 and v_stream["height"] == 1920
    assert v_stream["r_frame_rate"] == "30/1"
    assert a_stream["codec_name"] == "aac"
    assert int(a_stream["sample_rate"]) == 48000
    assert int(a_stream["channels"]) == 2

    run_cmd(["ffmpeg", "-v", "error", "-i", str(out_mp4), "-f", "null", "-"])
    dur = float(info["format"]["duration"])
    size_mb = int(info["format"]["size"]) / (1024 * 1024)
    print(f"  [VERIFIED] {out_mp4.name} | {dur:.2f}s | {size_mb:.2f} MB | 1080x1920 h264 yuv420p 30fps aac 48kHz stereo")


def run_batch_cli(questions: list[dict], theme_key: str, description: str) -> None:
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("--soal", type=int, nargs="*", help="Specific question numbers")
    ap.add_argument("--all", action="store_true", help="Process all questions in this batch")
    ap.add_argument("--build", action="store_true", help="Generate HTML/audio/assets/metadata")
    ap.add_argument("--skip-audio", action="store_true", help="Reuse existing audio files when building")
    ap.add_argument("--qa-only", action="store_true", help="Run hyperframes check, snapshots, and thumbnails")
    ap.add_argument("--render", action="store_true", help="Render final MP4 and verify with ffprobe/ffmpeg")
    args = ap.parse_args()

    q_map = {q["num"]: q for q in questions}
    selected = [q["num"] for q in questions] if args.all else (args.soal or [])
    if not selected:
        ap.error("Specify --soal <nums...> or --all")
    if not (args.build or args.qa_only or args.render):
        args.build = True

    for n in selected:
        q = q_map[n]
        if args.build:
            lesson_dir = BAB_DIR / f"latihan-05-soal-{n:02d}"
            lesson_dir.mkdir(parents=True, exist_ok=True)
            print(f"=== Building latihan-05-soal-{n:02d} ({theme_key}): {q['short_topic']} ===")
            ensure_shared_assets(lesson_dir)
            timing = build_audio(q, lesson_dir, skip_tts=args.skip_audio)
            build_html_and_assets(q, lesson_dir, timing, theme_key)
            print(f"  [OK] duration={timing['duration']:.3f}s timerStart={timing['timerStart']:.3f}s words={len(timing['words'])}")
        if args.qa_only:
            qa_lesson(n)
        if args.render:
            render_and_verify(n)
