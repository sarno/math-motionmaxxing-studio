#!/usr/bin/env python3
"""build_bab04_audio.py - Insert 12s thinking pause, generate timing.js & vo_norm.wav.

Usage:
  .venv/bin/python scripts/build_bab04_audio.py chapters/bab-04-persamaan-garis/contoh-soal-02 [...]
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

FPS = 30
SR = 44100
THINK_SECONDS = 12.0
INTER_LINE_GAP = 0.58
TAIL_HOLD = 1.15
VOICE = "id-ID-GadisNeural"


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


def apply_fade(seg: np.ndarray, fade_in_ms: float = 4.0, fade_out_ms: float = 25.0) -> np.ndarray:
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


def process_lesson(lesson_dir: Path) -> None:
    audio_dir = lesson_dir / "audio"
    mp3_path = audio_dir / "vo.mp3"
    lines_path = audio_dir / "vo.lines.json"
    words_path = audio_dir / "vo.words.json"

    lines = json.loads(lines_path.read_text(encoding="utf-8"))
    words = json.loads(words_path.read_text(encoding="utf-8"))

    est_words = [w for w in words if w.get("est")]
    if est_words:
        raise RuntimeError(f"{lesson_dir.name}: found {len(est_words)} estimated word timings!")

    raw = decode_mono(mp3_path, SR)
    total_samples = len(raw)

    # Group words by line index using original line intervals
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
        raise RuntimeError(f"{lesson_dir.name}: unmatched words ({w_idx} vs {len(words)})")

    out_chunks: list[np.ndarray] = []
    new_lines: list[dict] = []
    new_words: list[dict] = []

    cursor_sec = 0.0
    timer_start = 0.0

    for i, ln in enumerate(lines):
        old_start = float(ln["start"])
        old_end = float(ln["end"])
        next_old_start = float(lines[i + 1]["start"]) if i + 1 < len(lines) else total_samples / SR

        # Preserve natural tail up to 0.20s after last WordBoundary without touching next line
        max_tail_end = min(total_samples / SR, next_old_start - 0.05)
        slice_start_sec = max(0.0, old_start)
        slice_end_sec = min(max_tail_end, max(old_end + 0.16, old_end))
        if i == 0:
            # Make timerStart land on an exact frame boundary after line 0 spoken end
            timer_start = math.ceil(old_end * FPS) / FPS
            slice_end_sec = min(max_tail_end, max(old_end + 0.12, timer_start))
            slice_end_sec = min(slice_end_sec, timer_start)

        s0 = int(round(slice_start_sec * SR))
        s1 = int(round(slice_end_sec * SR))
        seg = apply_fade(raw[s0:s1], fade_in_ms=4.0, fade_out_ms=30.0)

        new_start = cursor_sec
        offset = new_start - old_start
        new_end = round(old_end + offset, 6)

        out_chunks.append(seg)
        seg_dur = len(seg) / SR
        cursor_sec += seg_dur

        new_lines.append({
            "text": ln["text"],
            "start": round(new_start, 6),
            "end": new_end,
        })
        for w in line_word_groups[i]:
            new_words.append({
                "word": w["word"],
                "start": round(float(w["start"]) + offset, 6),
                "end": round(float(w["end"]) + offset, 6),
                "est": False,
            })

        if i == 0:
            target_next = timer_start + THINK_SECONDS
            pad_sec = max(0.0, target_next - cursor_sec)
            out_chunks.append(np.zeros(int(round(pad_sec * SR)), dtype=np.float32))
            cursor_sec += int(round(pad_sec * SR)) / SR
        elif i < len(lines) - 1:
            target_next = new_end + INTER_LINE_GAP
            pad_sec = max(0.0, target_next - cursor_sec)
            out_chunks.append(np.zeros(int(round(pad_sec * SR)), dtype=np.float32))
            cursor_sec += int(round(pad_sec * SR)) / SR

    last_end = new_lines[-1]["end"]
    duration = math.ceil((last_end + TAIL_HOLD) * FPS) / FPS

    stitched = np.concatenate(out_chunks)
    tmp_wav = audio_dir / ".vo_spaced.tmp.wav"
    sf.write(str(tmp_wav), stitched, SR, subtype="PCM_16")

    norm_wav = audio_dir / "vo_norm.wav"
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

    timing_data = {
        "duration": duration,
        "voice": VOICE,
        "timerStart": timer_start,
        "lines": new_lines,
        "words": new_words,
    }
    timing_js = audio_dir / "timing.js"
    timing_js.write_text(
        "window.LESSON_TIMING = " + json.dumps(timing_data, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(
        f"OK {lesson_dir.name}: duration={duration:.3f}s timerStart={timer_start:.3f}s "
        f"lines={len(new_lines)} words={len(new_words)} line1={new_lines[1]['start']:.3f}s"
    )


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: build_bab04_audio.py <lesson_dir> [...]")
    for arg in sys.argv[1:]:
        process_lesson(Path(arg).resolve())


if __name__ == "__main__":
    main()
