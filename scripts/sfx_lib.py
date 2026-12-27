#!/usr/bin/env python3
"""sfx_lib.py - Deterministic, commercial-clean procedural UI/edtech SFX mixer.

Synthesizes subtle, high-craft sound effects at 48 kHz stereo using numpy only:
  - whoosh   : soft filtered air sweep for scene transitions
  - pop      : warm rounded pop for step cards / badges / tips
  - tick     : crisp gentle woodblock tick for countdown timer (3-2-1)
  - ding     : bright pleasant bell chime for countdown end / answer reveal
  - scribble : very soft marker brush swipe for key SVG underlines/circles
  - sparkle  : subtle harmonic shimmer chord for final answer celebration

Usage:
  python scripts/sfx_lib.py --vo path/to/vo.mp3 --cues path/to/sfx_cues.json \
      --duration 69.5 --out path/to/vo_sfx_norm.wav
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

SR = 48000


def _env_exp(t: np.ndarray, attack: float, decay: float) -> np.ndarray:
    att = np.clip(t / max(attack, 1e-4), 0.0, 1.0)
    dec = np.exp(-np.maximum(t - attack, 0.0) / max(decay, 1e-4))
    return att * dec


def _lowpass_1pole(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    rc = 1.0 / (2.0 * np.pi * max(cutoff_hz, 20.0))
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha * (x[i] - acc)
        y[i] = acc
    return y


def sfx_whoosh(dur: float = 0.28) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    rng = np.random.default_rng(101)
    noise = rng.standard_normal(n).astype(np.float32)
    # Two-stage smoothed bandpass-ish sweep
    body = _lowpass_1pole(noise, 900.0) - _lowpass_1pole(noise, 220.0)
    win = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.6
    # Subtle tonal air pitch-up
    tone = 0.18 * np.sin(2 * np.pi * (140 + 260 * (t / dur)) * t)
    sig = (body * 1.9 + tone) * win
    return _normalize(sig, 0.72)


def sfx_pop(dur: float = 0.11, pitch: float = 520.0) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    freq = pitch * (1.0 + 0.55 * np.exp(-t / 0.018))
    phase = 2.0 * np.pi * np.cumsum(freq) / SR
    sig = np.sin(phase) * _env_exp(t, 0.004, 0.032)
    return _normalize(sig, 0.65)


def sfx_tick(dur: float = 0.09, accent: bool = False) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    f0 = 1180.0 if accent else 920.0
    sig = (
        np.sin(2 * np.pi * f0 * t) * _env_exp(t, 0.0015, 0.018)
        + 0.4 * np.sin(2 * np.pi * (f0 * 2.15) * t) * _env_exp(t, 0.001, 0.009)
    )
    return _normalize(sig, 0.75)


def sfx_ding(dur: float = 0.85, base_freq: float = 880.0) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    sig = (
        1.00 * np.sin(2 * np.pi * base_freq * t) * _env_exp(t, 0.003, 0.28)
        + 0.45 * np.sin(2 * np.pi * base_freq * 1.5 * t) * _env_exp(t, 0.003, 0.20)
        + 0.28 * np.sin(2 * np.pi * base_freq * 2.0 * t) * _env_exp(t, 0.002, 0.14)
        + 0.16 * np.sin(2 * np.pi * base_freq * 3.0 * t) * _env_exp(t, 0.002, 0.09)
    )
    return _normalize(sig, 0.78)


def sfx_scribble(dur: float = 0.20) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    rng = np.random.default_rng(202)
    noise = rng.standard_normal(n).astype(np.float32)
    tex = _lowpass_1pole(noise, 3400.0) - _lowpass_1pole(noise, 1100.0)
    mod = 0.65 + 0.35 * np.sin(2 * np.pi * 24.0 * t)
    env = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.2
    return _normalize(tex * mod * env, 0.45)


def sfx_sparkle(dur: float = 0.95) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0.0, dur, n, endpoint=False)
    notes = [523.25, 659.25, 783.99, 1046.50, 1318.51]  # C5 E5 G5 C6 E6
    sig = np.zeros(n, dtype=np.float32)
    for i, freq in enumerate(notes):
        delay = i * 0.055
        ti = t - delay
        mask = ti >= 0.0
        tone = np.sin(2 * np.pi * freq * np.maximum(ti, 0.0)) * _env_exp(
            np.maximum(ti, 0.0), 0.004, 0.26
        )
        sig += tone * mask * (0.85 - i * 0.08)
    return _normalize(sig, 0.72)


def _normalize(sig: np.ndarray, peak: float = 0.75) -> np.ndarray:
    m = float(np.max(np.abs(sig))) if sig.size else 0.0
    if m < 1e-6:
        return sig.astype(np.float32)
    return (sig / m * peak).astype(np.float32)


def make_sfx(kind: str, cue: dict[str, Any]) -> np.ndarray:
    if kind == "whoosh":
        return sfx_whoosh(float(cue.get("dur", 0.28)))
    if kind == "pop":
        return sfx_pop(float(cue.get("dur", 0.11)), float(cue.get("pitch", 520.0)))
    if kind == "tick":
        return sfx_tick(float(cue.get("dur", 0.09)), bool(cue.get("accent", False)))
    if kind == "ding":
        return sfx_ding(float(cue.get("dur", 0.85)), float(cue.get("freq", 880.0)))
    if kind == "scribble":
        return sfx_scribble(float(cue.get("dur", 0.20)))
    if kind == "sparkle":
        return sfx_sparkle(float(cue.get("dur", 0.95)))
    raise ValueError(f"Unknown SFX kind: {kind}")


def place_sfx(track: np.ndarray, sig: np.ndarray, t_sec: float, vol: float, pan: float = 0.0) -> None:
    start = int(round(max(t_sec, 0.0) * SR))
    if start >= track.shape[0]:
        return
    end = min(track.shape[0], start + len(sig))
    chunk = sig[: end - start] * vol
    # Equal-power stereo pan (-1 left .. +1 right)
    angle = (np.clip(pan, -1.0, 1.0) + 1.0) * (np.pi / 4.0)
    track[start:end, 0] += chunk * np.cos(angle)
    track[start:end, 1] += chunk * np.sin(angle)


def decode_vo(vo_path: Path, dur_sec: float) -> np.ndarray:
    tmp_wav = vo_path.parent / f".{vo_path.stem}.vo48.tmp.wav"
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-i", str(vo_path),
                "-ar", str(SR), "-ac", "1",
                str(tmp_wav),
            ],
            check=True,
        )
        arr, _ = sf.read(str(tmp_wav), dtype="float32")
        if arr.ndim > 1:
            arr = arr.mean(axis=1)
        total = int(round(dur_sec * SR))
        out = np.zeros((total, 2), dtype=np.float32)
        n = min(total, len(arr))
        out[:n, 0] = arr[:n]
        out[:n, 1] = arr[:n]
        return out
    finally:
        if tmp_wav.exists():
            tmp_wav.unlink()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--vo", required=True, help="Base voiceover audio (.mp3/.wav)")
    ap.add_argument("--cues", required=True, help="JSON file of SFX cues")
    ap.add_argument("--duration", type=float, required=True, help="Total duration in seconds")
    ap.add_argument("--out", required=True, help="Normalized output stereo WAV (-14 LUFS, 48 kHz)")
    args = ap.parse_args()

    vo_path = Path(args.vo).resolve()
    cues_path = Path(args.cues).resolve()
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cues: list[dict[str, Any]] = json.loads(cues_path.read_text(encoding="utf-8"))
    vo_stereo = decode_vo(vo_path, args.duration)
    sfx_bed = np.zeros_like(vo_stereo)

    for cue in cues:
        sig = make_sfx(str(cue["type"]), cue)
        place_sfx(
            sfx_bed,
            sig,
            float(cue["t"]),
            float(cue.get("vol", 0.20)),
            float(cue.get("pan", 0.0)),
        )

    mixed = vo_stereo + sfx_bed
    peak = float(np.max(np.abs(mixed))) if mixed.size else 0.0
    if peak > 0.95:
        mixed = mixed / peak * 0.95

    tmp_mix = out_path.parent / f".{out_path.stem}.rawmix.tmp.wav"
    sf.write(str(tmp_mix), mixed, SR, subtype="PCM_16")
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(tmp_mix),
                "-af", f"apad=whole_dur={args.duration},loudnorm=I=-14:TP=-1.0:LRA=7,aformat=channel_layouts=stereo:sample_rates=48000",
                "-t", str(args.duration),
                str(out_path),
            ],
            check=True,
        )
    finally:
        if tmp_mix.exists():
            tmp_mix.unlink()

    print(f"Mixed {len(cues)} SFX cues -> {out_path} ({args.duration:.2f}s, 48kHz stereo, -14 LUFS)")


if __name__ == "__main__":
    main()
