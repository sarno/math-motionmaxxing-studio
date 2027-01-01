#!/usr/bin/env python3
"""Build kompilasi landscape Bab 5 Contoh Soal & Pembahasan 2 (No. 12-16):
- Render intro 1920x1080 via HyperFrames
- Render static side-panel plates (frames.html) and YouTube thumbnail via render.mjs
- Composite portrait clips (contoh-soal-12..16.mp4) at 608x1080 centered at x=656
- Concat exact frame counts, normalize audio to -14 LUFS 48kHz stereo (2-pass), embed MP4 chapters
- Verify streams + chapter timestamps + ffmpeg null decode, write final metadata .txt
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
import wave
from concurrent.futures import ThreadPoolExecutor
from itertools import accumulate
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "chapters" / "bab-05-persamaan-kuadrat" / "kompilasi-contoh-soal-2-no-12-16"
OUT_DIR = ROOT / "out" / "bab-05-persamaan-kuadrat"
FPS = 30
AUDIO_RATE = 48000
SAMPLES_PER_FRAME = AUDIO_RATE // FPS
FFMPEG = ("ffmpeg", "-hide_banner", "-loglevel", "error", "-xerror", "-y")
FRAMING = (
    "[1:v]format=yuv420p,loop=loop=-1:size=1:start=0,setpts=N/(30*TB)[frame];"
    "[0:v]scale=608:1080:flags=lanczos,setsar=1[clip];"
    "[frame][clip]overlay=656:0:shortest=1,setsar=1[out]"
)
INTRO_TITLE = "Intro — Full Materi"
VIDEO_TITLE = "Jenis Akar Persamaan Kuadrat — Contoh Soal 12–16"


def run(*args) -> None:
    subprocess.run([str(arg) for arg in args], cwd=ROOT, check=True)


def probe(path: Path, chapters: bool = False) -> dict:
    args = ["ffprobe", "-v", "error", "-of", "json", "-show_streams"]
    if chapters:
        args.append("-show_chapters")
    return json.loads(subprocess.check_output([*args, str(path)], text=True))


def qa_assets() -> None:
    rel_home = HOME.relative_to(ROOT).as_posix()
    print("=== [QA] hyperframes check intro ===")
    res = subprocess.run(
        ["node", "scripts/hyperframes.mjs", "check", rel_home, "--json"],
        cwd=ROOT, text=True, capture_output=True, encoding="utf-8", errors="replace",
    )
    data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else {}
    errors = data.get("errors", [])
    warnings = data.get("warnings", [])
    print(f"  [CHECK] rc={res.returncode} errors={len(errors)} warnings={len(warnings)}")
    if res.returncode != 0 or errors:
        print("   STDERR:", res.stderr.strip()[:500])
        for e in errors[:10]:
            print("   ERR:", e)
        raise RuntimeError("hyperframes check failed for kompilasi intro")

    # Intro snapshot
    timing = json.loads((HOME / "audio" / "timing.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))
    dur = timing["duration"]
    at_arg = f"{round(dur * 0.25, 2)},{round(dur * 0.65, 2)},{round(dur * 0.90, 2)}"
    stills_intro = HOME / "stills_intro"
    if stills_intro.exists():
        shutil.rmtree(stills_intro)
    stills_intro.mkdir(parents=True, exist_ok=True)
    run("node", "scripts/hyperframes.mjs", "snapshot", rel_home, "--at", at_arg, "--no-end", "--output", f"{rel_home}/stills_intro")

    # Side-panel framing plates (0..4)
    stills_frames = HOME / "stills_frames"
    if stills_frames.exists():
        shutil.rmtree(stills_frames)
    stills_frames.mkdir(parents=True, exist_ok=True)
    segments = json.loads((HOME / "segments.json").read_text(encoding="utf-8"))
    for i in range(len(segments)):
        run("node", "scripts/render.mjs", f"{rel_home}/frames.html", "--width", "1920", "--height", "1080",
            "--still", str(i), f"{rel_home}/stills_frames")

    # YouTube 1280x720 thumbnail
    stills_thumb = HOME / "stills_thumb"
    if stills_thumb.exists():
        shutil.rmtree(stills_thumb)
    stills_thumb.mkdir(parents=True, exist_ok=True)
    run("node", "scripts/render.mjs", f"{rel_home}/thumb-youtube.html", "--width", "1280", "--height", "720",
        "--still", "0", f"{rel_home}/stills_thumb")
    thumb_png = sorted(stills_thumb.glob("*.png"))[0]
    size_mb = thumb_png.stat().st_size / (1024 * 1024)
    assert size_mb < 2.0, f"Thumbnail too large: {size_mb:.2f} MB"
    print(f"  [THUMB] thumbnail-youtube.png ({size_mb:.2f} MB)")


def encode_clip(source: Path, frame: Path, target: Path, frames: int) -> None:
    run(
        *FFMPEG, "-filter_complex_threads", "2",
        "-i", source, "-framerate", FPS, "-i", frame,
        "-filter_complex", FRAMING, "-map", "[out]", "-frames:v", frames,
        "-an", "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-color_range", "tv", target,
    )


def render_plate(index: int, source: Path, work: Path) -> tuple[Path, int]:
    target = work / f"clip-{index:02d}.mp4"
    frame = HOME / "stills_frames" / f"still_{index:.2f}s.png"
    count = int(probe(source)["streams"][0]["nb_frames"])
    encode_clip(source, frame, target, count)
    if int(probe(target)["streams"][0]["nb_frames"]) != count:
        raise ValueError(f"Frame count changed for {source.name}")
    print(f"  [PLATE] {source.name}: {count} frames", flush=True)
    return target, count


def assemble_audio(inputs: list[Path], counts: list[int], work: Path) -> Path:
    raw = work / "joined.wav"
    with wave.open(str(raw), "wb") as joined:
        joined.setparams((2, 2, AUDIO_RATE, 0, "NONE", "not compressed"))
        for i, (source, count) in enumerate(zip(inputs, counts, strict=True)):
            samples = count * SAMPLES_PER_FRAME
            part = work / f"audio-{i:02d}.wav"
            run(
                *FFMPEG, "-i", source, "-map", "0:a:0",
                "-af", f"aresample={AUDIO_RATE},apad=whole_len={samples},atrim=end_sample={samples}",
                "-ac", "2", "-c:a", "pcm_s16le", part,
            )
            with wave.open(str(part), "rb") as chunk:
                if chunk.getnframes() != samples:
                    raise ValueError(f"Audio sample count changed for {source.name}")
                while data := chunk.readframes(AUDIO_RATE * 10):
                    joined.writeframesraw(data)

    loudness = "loudnorm=I=-14:TP=-1.0:LRA=7"
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(raw), "-af", loudness + ":print_format=json", "-f", "null", "-"],
        check=True, capture_output=True, text=True,
    )
    measurements = json.loads(re.search(r"\{[^{}]+\}", result.stderr).group())
    options = {
        "measured_I": "input_i", "measured_TP": "input_tp", "measured_LRA": "input_lra",
        "measured_thresh": "input_thresh", "offset": "target_offset",
    }
    second = loudness + "".join(f":{key}={measurements[value]}" for key, value in options.items())
    samples = sum(counts) * SAMPLES_PER_FRAME
    final = work / "normalized.wav"
    run(
        *FFMPEG, "-i", raw,
        "-af", f"{second},aresample={AUDIO_RATE},apad=whole_len={samples},atrim=end_sample={samples}",
        "-c:a", "pcm_s16le", final,
    )
    with wave.open(str(final), "rb") as normalized:
        if normalized.getnframes() != samples:
            raise ValueError("Final narration does not match the video duration")
    return final


def write_chapters(path: Path, titles: list[str], boundaries: list[int]) -> None:
    lines = [";FFMETADATA1", f"title={VIDEO_TITLE}"]
    for title, start, end in zip(titles, boundaries[:-1], boundaries[1:], strict=True):
        lines.extend(("[CHAPTER]", "TIMEBASE=1/30", f"START={start}", f"END={end}", f"title={title}"))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def timestamp(frame: int) -> str:
    minutes, seconds = divmod(frame // FPS, 60)
    return f"{minutes:02d}:{seconds:02d}"


def build_final() -> None:
    rel_home = HOME.relative_to(ROOT).as_posix()
    segments = json.loads((HOME / "segments.json").read_text(encoding="utf-8"))
    sources = [OUT_DIR / f"{seg['clip']}.mp4" for seg in segments]
    titles = [INTRO_TITLE, *(seg["title"] for seg in segments)]
    intro_audio = HOME / "audio" / "vo_norm.wav"

    with tempfile.TemporaryDirectory(prefix=".kompilasi2-", dir=OUT_DIR) as work_dir:
        work = Path(work_dir)
        intro_mp4 = work / "intro.mp4"
        print("=== [RENDER] intro.mp4 via HyperFrames ===")
        run("node", "scripts/hyperframes.mjs", "render", rel_home,
            "--fps", "30", "--quality", "delivery", "--crf", "18", "-o", str(intro_mp4))
        intro_raw = probe(intro_mp4)
        intro_frames = int(intro_raw["streams"][0]["nb_frames"])
        print(f"  [INTRO] {intro_frames} frames ({intro_frames / FPS:.2f}s)")

        # Normalize intro video colorspace/profile to match composited plates for stream-copy concat
        intro_norm = work / "intro-norm.mp4"
        run(
            *FFMPEG, "-i", intro_mp4, "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-color_range", "tv", "-r", str(FPS),
            intro_norm,
        )
        intro_frames = int(probe(intro_norm)["streams"][0]["nb_frames"])

        print("=== [COMPOSITE] portrait clips onto 1920x1080 side panels ===")
        with ThreadPoolExecutor(max_workers=2) as pool:
            clips = list(pool.map(lambda pair: render_plate(*pair, work), enumerate(sources)))
        clips.insert(0, (intro_norm, intro_frames))
        counts = [count for _, count in clips]
        boundaries = [0, *accumulate(counts)]

        manifest = work / "segments.ffconcat"
        manifest.write_text(
            "".join(f"file '{clip.name}'\nduration {count / FPS:.9f}\n" for clip, count in clips),
            encoding="utf-8",
        )
        chapters = work / "chapters.ffmeta"
        write_chapters(chapters, titles, boundaries)

        print("=== [AUDIO] assembling and normalizing to -14 LUFS ===")
        audio = assemble_audio([intro_audio, *sources], counts, work)

        final = work / f"{HOME.name}.mp4"
        run(
            *FFMPEG, "-f", "concat", "-safe", "0", "-i", manifest, "-i", audio,
            "-f", "ffmetadata", "-i", chapters, "-map", "0:v:0", "-map", "1:a:0",
            "-map_metadata", "2", "-map_chapters", "2", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final,
        )

        info = probe(final, chapters=True)
        video = next(s for s in info["streams"] if s["codec_type"] == "video")
        sound = next(s for s in info["streams"] if s["codec_type"] == "audio")
        assert (video["codec_name"], video["pix_fmt"], video["width"], video["height"], video["r_frame_rate"]) == ("h264", "yuv420p", 1920, 1080, "30/1")
        assert int(video["nb_frames"]) == boundaries[-1], (video["nb_frames"], boundaries[-1])
        assert (sound["codec_name"], int(sound["sample_rate"]), int(sound["channels"])) == ("aac", 48000, 2)
        assert abs(float(video["duration"]) - float(sound["duration"])) <= 0.01

        chapter_starts = [round(float(c["start_time"]) * FPS) for c in info["chapters"]]
        chapter_titles = [c["tags"]["title"] for c in info["chapters"]]
        assert chapter_starts == boundaries[:-1], (chapter_starts, boundaries[:-1])
        assert chapter_titles == titles, (chapter_titles, titles)

        run(*FFMPEG, "-i", final, "-f", "null", "-")

        # Copy metadata & thumbnail
        stamps = "\n".join(f"{timestamp(start)} {title}" for title, start in zip(titles, boundaries[:-1], strict=True))
        template = (HOME / "metadata.txt").read_text(encoding="utf-8")
        meta_path = work / f"{HOME.name}.txt"
        meta_path.write_text(template.replace("{timestamps}", stamps), encoding="utf-8")

        thumb_src = sorted((HOME / "stills_thumb").glob("*.png"))[0]
        assert thumb_src.stat().st_size < 2_000_000
        shutil.copy2(thumb_src, OUT_DIR / f"thumbnail-{HOME.name}-youtube.png")

        final.replace(OUT_DIR / final.name)
        meta_path.replace(OUT_DIR / meta_path.name)
        size_mb = (OUT_DIR / final.name).stat().st_size / (1024 * 1024)
        print(f"=== [VERIFIED] {final.name} | {boundaries[-1]} frames | {timestamp(boundaries[-1])} | {size_mb:.2f} MB ===")
        for start, title in zip(boundaries[:-1], titles, strict=True):
            print(f"  {timestamp(start)} {title}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--qa-only", action="store_true")
    ap.add_argument("--build", action="store_true")
    args = ap.parse_args()
    if not args.qa_only and not args.build:
        ap.error("Specify --qa-only and/or --build")
    if args.qa_only:
        qa_assets()
    if args.build:
        build_final()


if __name__ == "__main__":
    main()
