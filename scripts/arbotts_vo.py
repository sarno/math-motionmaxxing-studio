#!/usr/bin/env python3
"""arbotts_vo.py - Default local Indonesian TTS (arboTTS) for motionmaxxing.

Produces the same artifacts as voice.py vo so sync.mjs, voice.py split, and mix.py
work unchanged without requiring ELEVENLABS_API_KEY:
  - <out> (.mp3 or .wav, 44.1 kHz mono)
  - <stem>.words.json  [{"word","start","end","est":true}]
  - <stem>.lines.json  [{"text","start","end"}]

Default Python runtime:
  ./.venv/bin/python (macOS/Linux) atau .venv\\Scripts\\python.exe (Windows)
  — install dengan: pip install -r requirements.txt
  (override dengan env var ARBOTTS_PYTHON bila memakai venv terpisah).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import types
from pathlib import Path
from typing import Any

DEFAULT_ARBOTTS_VOICE = "nina"
DEFAULT_ARBOTTS_SPEED = 1.0
CLAUSE_PAUSE_SEC = 0.14
SENTENCE_PAUSE_SEC = 0.28


def load_arbotts_class() -> Any:
    try:
        from arbotts import ArboTTS  # type: ignore

        return ArboTTS
    except ModuleNotFoundError as exc:
        if exc.name == "arbotts":
            raise SystemExit(
                "Package 'arbotts' tidak ditemukan di Python ini. "
                "Aktifkan ./.venv atau install dependensi: pip install -r requirements.txt"
            ) from exc
        # arbotts 3.1.0 __init__.py eagerly imports clone.py (torch),
        # while ONNX synthesis (nina/omar) is PyTorch-free.
        spec = importlib.util.find_spec("arbotts")
        if spec is None or not spec.submodule_search_locations:
            raise SystemExit(f"Gagal menemukan submodule arbotts: {exc}") from exc
        pkg = types.ModuleType("arbotts")
        pkg.__path__ = list(spec.submodule_search_locations)
        sys.modules["arbotts"] = pkg
        from arbotts.synthesizer import ArboTTS  # type: ignore

        return ArboTTS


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
    if len(lines) == 1:
        split = [s.strip() for s in re.split(r"(?<=[.!?])\s+", lines[0]) if s.strip()]
        if split:
            lines = split
    if not lines:
        raise SystemExit("Teks kosong.")
    return lines


def split_clauses(line: str) -> list[tuple[str, float]]:
    clauses = [c.strip() for c in re.split(r"(?<=[,;:])\s+", line.strip()) if c.strip()]
    if not clauses:
        return []
    out: list[tuple[str, float]] = []
    for idx, clause in enumerate(clauses):
        pause = SENTENCE_PAUSE_SEC if idx == len(clauses) - 1 else CLAUSE_PAUSE_SEC
        out.append((clause, pause))
    return out


def chunk_word_timings(text: str, start_sec: float, dur_sec: float) -> list[dict[str, Any]]:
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--text", help="Teks narasi langsung")
    ap.add_argument("--script", help="File .txt berisi narasi (1 baris per beat)")
    ap.add_argument("--out", required=True, help="Output audio (.mp3 atau .wav)")
    ap.add_argument("--voice", default=DEFAULT_ARBOTTS_VOICE, help="Tier arboTTS: nina (default) atau omar")
    ap.add_argument("--lang", default="id", help="Kode bahasa (default: id)")
    ap.add_argument("--speed", type=float, default=DEFAULT_ARBOTTS_SPEED, help="Kecepatan bicara (default: 1.0)")
    ap.add_argument("--pause", type=float, default=SENTENCE_PAUSE_SEC, help="Jeda antar baris/kalimat dalam detik")
    args = ap.parse_args()

    try:
        import certifi

        os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    except ImportError:
        pass

    import numpy as np
    import soundfile as sf

    lines = get_lines(args)
    ArboTTS = load_arbotts_class()
    tts = ArboTTS(tier=args.voice.strip())
    sr = int(getattr(tts, "sampling_rate", 22050))

    segments: list[Any] = []
    all_words: list[dict[str, Any]] = []
    all_lines: list[dict[str, Any]] = []
    cursor_sec = 0.0

    for line_idx, line_text in enumerate(lines):
        line_start = cursor_sec
        clauses = split_clauses(line_text)
        for c_idx, (clause_text, clause_pause) in enumerate(clauses):
            audio_chunk, _ = tts.synthesize(clause_text, lang=args.lang, speed=float(args.speed))
            arr = np.asarray(audio_chunk, dtype=np.float32).squeeze()
            if arr.ndim > 1:
                arr = arr.mean(axis=1)
            chunk_dur = len(arr) / sr
            all_words.extend(chunk_word_timings(clause_text, cursor_sec, chunk_dur))
            segments.append(arr)
            cursor_sec += chunk_dur

            is_last_clause = c_idx == len(clauses) - 1
            is_last_line = line_idx == len(lines) - 1
            if not is_last_line or not is_last_clause:
                pause_sec = args.pause if is_last_clause else clause_pause
                silence_len = int(round(sr * max(pause_sec, 0.0)))
                if silence_len > 0:
                    segments.append(np.zeros(silence_len, dtype=np.float32))
                    cursor_sec += silence_len / sr
        line_end = all_words[-1]["end"] if all_words else cursor_sec
        all_lines.append(
            {
                "text": line_text,
                "start": round(line_start, 3),
                "end": round(line_end, 3),
            }
        )

    stitched = np.concatenate(segments) if len(segments) > 1 else segments[0]
    peak = float(np.abs(stitched).max()) if stitched.size > 0 else 0.0
    if peak > 1e-6:
        stitched = (stitched / peak) * 0.85

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_wav = out_path.parent / f".{out_path.stem}.arbotts.tmp.wav"
    sf.write(str(tmp_wav), stitched, sr, subtype="PCM_16")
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
        f"({cursor_sec:.2f}s, {len(all_lines)} lines, {len(all_words)} words, arboTTS:{args.voice})"
    )


if __name__ == "__main__":
    main()
