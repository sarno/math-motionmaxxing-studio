#!/usr/bin/env python3
"""edge_vo.py - Online Microsoft Edge TTS helper for Math Motionmaxxing Studio.

Produces the same artifacts as arbotts_vo.py so the HTML/Motionmaxxing pipeline
works identically:
  - <out> (.mp3 or .wav, 44.1 kHz mono)
  - <stem>.words.json  [{"word","start","end","est":bool}]
  - <stem>.lines.json  [{"text","start","end"}]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import edge_tts
import numpy as np
import soundfile as sf

PRESENTER_VOICES = {
    "presenter.png": "id-ID-GadisNeural",
    "presenter-azzam.png": "id-ID-ArdiNeural",
}
DEFAULT_RATE = "+4%"
DEFAULT_PITCH = "+0Hz"
DEFAULT_PAUSE = 0.45
TARGET_SR = 44100


def normalize_word(word: str) -> str:
    return re.sub(r"[^a-z0-9]", "", word.lower())


def get_lines(args: argparse.Namespace) -> list[str]:
    if args.script:
        raw = Path(args.script).read_text(encoding="utf-8")
    elif args.text:
        raw = args.text
    else:
        raise SystemExit("Berikan --text atau --script")
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    if not lines:
        raise SystemExit("Teks kosong.")
    return lines


def estimate_word_timings(text: str, start_sec: float, dur_sec: float) -> list[dict[str, Any]]:
    words = text.split()
    if not words:
        return []
    weights = [
        max(len(normalize_word(w)), 2) + (1.2 if w[-1] in ".,!?;:" else 0.0)
        for w in words
    ]
    total = sum(weights)
    usable = max(dur_sec - 0.04, 0.08)
    cursor = start_sec + 0.02
    timings: list[dict[str, Any]] = []
    for w, wt in zip(words, weights):
        wd = usable * (wt / total)
        timings.append(
            {
                "word": w,
                "start": round(cursor, 3),
                "end": round(cursor + max(wd, 0.05), 3),
                "est": True,
            }
        )
        cursor += wd
    return timings


async def synth_line(
    text: str,
    voice: str,
    rate: str,
    pitch: str,
    tmp_mp3: Path,
) -> list[dict[str, Any]]:
    backoffs = [2, 4, 8, 12]
    for attempt in range(1, 6):
        word_events: list[dict[str, Any]] = []
        try:
            comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
            with open(tmp_mp3, "wb") as fp:
                async for chunk in comm.stream():
                    ctype = chunk.get("type")
                    if ctype == "audio":
                        fp.write(chunk["data"])
                    elif ctype == "WordBoundary":
                        offset_s = float(chunk["offset"]) / 10_000_000.0
                        dur_s = float(chunk["duration"]) / 10_000_000.0
                        word_events.append(
                            {
                                "word": str(chunk["text"]),
                                "start": offset_s,
                                "end": offset_s + max(dur_s, 0.04),
                                "est": False,
                            }
                        )
            return word_events
        except Exception as exc:
            if tmp_mp3.exists():
                tmp_mp3.unlink()
            if attempt == 5:
                raise
            wait_s = backoffs[attempt - 1]
            print(
                f"[edge_vo] attempt {attempt}/5 failed ({type(exc).__name__}: {exc}); retrying in {wait_s}s...",
                file=sys.stderr,
                flush=True,
            )
            await asyncio.sleep(wait_s)
    return []


def decode_mp3_to_array(mp3_path: Path, sr: int = TARGET_SR) -> np.ndarray:
    tmp_wav = mp3_path.with_suffix(".dec.wav")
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


async def run_all(args: argparse.Namespace) -> None:
    lines = get_lines(args)
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    segments: list[np.ndarray] = []
    all_words: list[dict[str, Any]] = []
    all_lines: list[dict[str, Any]] = []
    cursor_sec = 0.0

    for idx, line_text in enumerate(lines):
        if idx > 0:
            await asyncio.sleep(0.4)
        tmp_mp3 = out_path.parent / f".{out_path.stem}.edge_{idx}.mp3"
        try:
            events = await synth_line(line_text, args.voice, args.rate, args.pitch, tmp_mp3)
            arr = decode_mp3_to_array(tmp_mp3, TARGET_SR)
        finally:
            if tmp_mp3.exists():
                tmp_mp3.unlink()

        line_dur = len(arr) / TARGET_SR
        line_start = cursor_sec

        # Use exact Edge TTS WordBoundary tokens if available, otherwise estimate
        if events:
            tokens = line_text.split()
            if len(tokens) == len(events) and all(
                normalize_word(token) == normalize_word(event["word"])
                for token, event in zip(tokens, events)
            ):
                for token, event in zip(tokens, events):
                    event["word"] = token
            for ev in events:
                all_words.append(
                    {
                        "word": ev["word"],
                        "start": round(cursor_sec + ev["start"], 3),
                        "end": round(cursor_sec + ev["end"], 3),
                        "est": False,
                    }
                )
        else:
            all_words.extend(estimate_word_timings(line_text, cursor_sec, line_dur))

        segments.append(arr)
        cursor_sec += line_dur
        line_end = all_words[-1]["end"] if all_words else cursor_sec
        all_lines.append(
            {
                "text": line_text,
                "start": round(line_start, 3),
                "end": round(line_end, 3),
            }
        )

        if idx < len(lines) - 1 and args.pause > 0:
            silence_len = int(round(TARGET_SR * args.pause))
            segments.append(np.zeros(silence_len, dtype=np.float32))
            cursor_sec += silence_len / TARGET_SR

    stitched = np.concatenate(segments) if len(segments) > 1 else segments[0]
    peak = float(np.abs(stitched).max()) if stitched.size > 0 else 0.0
    if peak > 1e-6:
        stitched = (stitched / peak) * 0.85

    tmp_wav = out_path.parent / f".{out_path.stem}.edge.tmp.wav"
    sf.write(str(tmp_wav), stitched, TARGET_SR, subtype="PCM_16")
    try:
        ff_cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_wav), "-ar", "44100", "-ac", "1"]
        if out_path.suffix.lower() == ".mp3":
            ff_cmd += ["-b:a", "128k"]
        ff_cmd.append(str(out_path))
        subprocess.run(ff_cmd, check=True)
    finally:
        if tmp_wav.exists():
            tmp_wav.unlink()

    words_path = out_path.with_suffix(".words.json")
    lines_path = out_path.with_suffix(".lines.json")
    words_path.write_text(json.dumps(all_words, ensure_ascii=False, indent=2), encoding="utf-8")
    lines_path.write_text(json.dumps(all_lines, ensure_ascii=False, indent=2), encoding="utf-8")

    print(
        f"{out_path} + {words_path.name} + {lines_path.name} "
        f"({cursor_sec:.2f}s, {len(all_lines)} lines, {len(all_words)} words, "
        f"edge:{args.voice} rate={args.rate} pitch={args.pitch})"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--text", help="Teks narasi langsung")
    ap.add_argument("--script", help="File .txt berisi narasi (1 baris per beat)")
    ap.add_argument("--out", required=True, help="Output audio (.mp3 atau .wav)")
    ap.add_argument(
        "--presenter", choices=PRESENTER_VOICES, default="presenter.png",
        help="Nama aset presenter untuk memilih suara. Default: presenter.png (Gadis).",
    )
    ap.add_argument("--voice", help="Override suara Edge TTS yang dipilih dari presenter")
    ap.add_argument("--rate", default=DEFAULT_RATE)
    ap.add_argument("--pitch", default=DEFAULT_PITCH)
    ap.add_argument("--pause", type=float, default=DEFAULT_PAUSE)
    args = ap.parse_args()
    args.voice = args.voice or PRESENTER_VOICES[args.presenter]
    asyncio.run(run_all(args))


if __name__ == "__main__":
    main()
