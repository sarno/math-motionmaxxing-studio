#!/usr/bin/env python3
"""render_bab05_contoh_soal_3.py - Check, snapshot stills + 360px preview sheet, thumbnails,
render MP4, and verify streams for Bab 5 Persamaan Kuadrat: CONTOH SOAL & PEMBAHASAN - 3 (17..23).

Usage:
  .venv/Scripts/python.exe scripts/render_bab05_contoh_soal_3.py --all --qa-only
  .venv/Scripts/python.exe scripts/render_bab05_contoh_soal_3.py --all --render
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BAB_SLUG = "bab-05-persamaan-kuadrat"
BAB_DIR = ROOT / "chapters" / BAB_SLUG
OUT_DIR = ROOT / "out" / BAB_SLUG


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
    for i, t in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(t, (pad + c * (tw + pad), pad + r * (th + pad)))
    sheet.save(out_path, quality=92)


def check_and_qa(num: int) -> None:
    num_s = f"{num:02d}"
    lesson_dir = BAB_DIR / f"contoh-soal-{num_s}"
    rel_dir = f"chapters/{BAB_SLUG}/contoh-soal-{num_s}"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"=== QA contoh-soal-{num_s} ===")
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
        raise RuntimeError(f"hyperframes check failed for contoh-soal-{num_s}")
    if warnings:
        for w in warnings[:5]:
            print("   WARN:", w.get("code") or w.get("message") or str(w)[:120])

    # Snapshot key beat moments (Beat 0 hook, mid countdown, late each step)
    ld = load_lesson_data(lesson_dir)
    at_times: list[float] = []
    at_times.append(min(1.6, ld["timerStart"] * 0.5))
    at_times.append(ld["timerStart"] + 5.5)  # mid countdown
    for i in range(1, len(ld["beatStarts"])):
        a = ld["beatStarts"][i]
        b = ld["beatEnds"][i]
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
    sheet360 = stills_dir / "preview-360px.jpg"
    make_360px_sheet(pngs, sheet360)
    print(f"  [SNAPSHOT] {len(pngs)} stills + preview-360px.jpg saved to {stills_dir.relative_to(ROOT)}")

    # Render static thumbnails
    for kind, w, h, out_name in (
        ("thumb-vertical.html", 1080, 1920, f"thumbnail-contoh-soal-{num_s}-vertical.png"),
        ("thumb-youtube.html", 1280, 720, f"thumbnail-contoh-soal-{num_s}-youtube.png"),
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
    rel_dir = f"chapters/{BAB_SLUG}/contoh-soal-{num_s}"
    out_mp4 = OUT_DIR / f"contoh-soal-{num_s}.mp4"
    rel_mp4 = f"out/{BAB_SLUG}/contoh-soal-{num_s}.mp4"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"=== RENDER contoh-soal-{num_s} ===")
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--soal", type=int, nargs="*", help="Specific question numbers (17..23)")
    ap.add_argument("--all", action="store_true", help="Process all 7 questions (17..23)")
    ap.add_argument("--qa-only", action="store_true", help="Run hyperframes check, snapshots, and thumbnails only")
    ap.add_argument("--render", action="store_true", help="Render final MP4 and verify with ffprobe/ffmpeg")
    args = ap.parse_args()

    selected = list(range(17, 24)) if args.all else (args.soal or [])
    if not selected:
        ap.error("Specify --soal <nums...> or --all")
    if not args.qa_only and not args.render:
        ap.error("Specify --qa-only and/or --render")

    for n in selected:
        if args.qa_only:
            check_and_qa(n)
        if args.render:
            render_and_verify(n)


if __name__ == "__main__":
    main()
