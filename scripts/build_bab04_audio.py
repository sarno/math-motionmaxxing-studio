#!/usr/bin/env python3
"""build_bab04_audio.py - Insert thinking pause, generate timing.js & vo_norm.wav.

Usage:
  .venv/bin/python scripts/build_bab04_audio.py [--think-after 0] [--think-sec 12.0] <lesson_dir> [...]
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

FPS = 30
SR = 44100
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


def process_lesson(lesson_dir: Path, think_after: int = 0, think_sec: float = 12.0, voice: str = VOICE) -> None:
    audio_dir = lesson_dir / "audio"
    mp3_path = audio_dir / "vo.mp3"
    lines_path = audio_dir / "vo.lines.json"
    words_path = audio_dir / "vo.words.json"

    lines = json.loads(lines_path.read_text(encoding="utf-8"))
    words = json.loads(words_path.read_text(encoding="utf-8"))

    est_words = [w for w in words if w.get("est")]
    if est_words:
        raise RuntimeError(f"{lesson_dir.name}: found {len(est_words)} estimated word timings!")
    if think_after >= len(lines) - 1:
        raise RuntimeError(f"{lesson_dir.name}: think_after={think_after} out of range for {len(lines)} lines")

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

        # Preserve natural tail up to 0.16s after last WordBoundary without touching next line
        max_tail_end = min(total_samples / SR, next_old_start - 0.05)
        slice_start_sec = max(0.0, old_start)
        slice_end_sec = min(max_tail_end, max(old_end + 0.16, old_end))

        new_start = cursor_sec
        offset = new_start - old_start
        new_end = round(old_end + offset, 6)

        if i == think_after and think_sec > 0:
            timer_start = math.ceil(new_end * FPS) / FPS
            max_rel_tail = max(old_end, old_start + (timer_start - new_start))
            slice_end_sec = min(max_tail_end, max(old_end + 0.12, max_rel_tail))
            slice_end_sec = min(slice_end_sec, old_start + (timer_start - new_start))

        s0 = int(round(slice_start_sec * SR))
        s1 = int(round(slice_end_sec * SR))
        seg = apply_fade(raw[s0:s1], fade_in_ms=4.0, fade_out_ms=30.0)

        out_chunks.append(seg)
        cursor_sec += len(seg) / SR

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

        if i == think_after and think_sec > 0:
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
        "voice": voice,
        "timerStart": timer_start,
        "lines": new_lines,
        "words": new_words,
    }
    timing_js = audio_dir / "timing.js"
    timing_js.write_text(
        "window.LESSON_TIMING = " + json.dumps(timing_data, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    after_next = new_lines[think_after + 1]["start"] if think_after + 1 < len(new_lines) else duration
    print(
        f"OK {lesson_dir.name}: duration={duration:.3f}s timerStart={timer_start:.3f}s "
        f"(after line {think_after}, +{think_sec:.1f}s -> line {think_after+1}={after_next:.3f}s) "
        f"lines={len(new_lines)} words={len(new_words)}"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--think-after", type=int, default=0, help="Line index after which to insert thinking pause")
    ap.add_argument("--think-sec", type=float, default=12.0, help="Thinking pause duration in seconds")
    ap.add_argument("--voice", default=VOICE, help="Voice identifier recorded in timing.js")
    ap.add_argument("lesson_dirs", nargs="+", help="Lesson directory paths")
    args = ap.parse_args()
    for arg in args.lesson_dirs:
        process_lesson(Path(arg).resolve(), think_after=args.think_after, think_sec=args.think_sec, voice=args.voice)


if __name__ == "__main__":
    main()
