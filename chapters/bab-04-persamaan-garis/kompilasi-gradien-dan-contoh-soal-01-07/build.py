#!/usr/bin/env python3
"""Assemble the Bab 4 intro and portrait lessons into one landscape MP4."""
from concurrent.futures import ThreadPoolExecutor
from itertools import accumulate
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile
import wave

HOME = Path(__file__).resolve().parent
ROOT = HOME.parents[2]
OUT = ROOT / "out" / HOME.parent.name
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


def run(*args):
    subprocess.run([str(arg) for arg in args], cwd=ROOT, check=True)


def probe(path, chapters=False):
    args = ["ffprobe", "-v", "error", "-of", "json", "-show_streams"]
    if chapters:
        args.append("-show_chapters")
    return json.loads(subprocess.check_output([*args, path], text=True))


def encode_clip(source, frame, target, frames, at=None):
    seek = ("-ss", str(at)) if at is not None else ()
    run(
        *FFMPEG, "-filter_complex_threads", "2",
        *seek, "-i", source, "-framerate", FPS, "-i", frame,
        "-filter_complex", FRAMING, "-map", "[out]", "-frames:v", frames,
        "-an", "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-color_range", "tv", target,
    )


def render_plate(index, source, work):
    target = work / f"clip-{index:02d}.mp4"
    frame = HOME / "stills_frames" / f"still_{index:.2f}s.png"
    count = int(probe(source)["streams"][0]["nb_frames"])
    encode_clip(source, frame, target, count)
    if int(probe(target)["streams"][0]["nb_frames"]) != count:
        raise ValueError(f"Frame count changed for {source.name}")
    print(f"{source.name}: {count} frames", flush=True)
    return target, count


def assemble_audio(inputs, counts, work):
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
        ["ffmpeg", "-hide_banner", "-i", raw, "-af", loudness + ":print_format=json", "-f", "null", "-"],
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


def write_chapters(path, titles, boundaries):
    lines = [";FFMETADATA1", "title=Persamaan Garis — Gradien dan Contoh Soal 01–07"]
    for title, start, end in zip(titles, boundaries[:-1], boundaries[1:], strict=True):
        lines.extend(("[CHAPTER]", "TIMEBASE=1/30", f"START={start}", f"END={end}", f"title={title}"))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def timestamp(frame):
    minutes, seconds = divmod(frame // FPS, 60)
    return f"{minutes:02d}:{seconds:02d}"


def write_metadata(path, titles, boundaries):
    template = (HOME / "metadata.txt").read_text(encoding="utf-8")
    stamps = "\n".join(f"{timestamp(start)} {title}" for title, start in zip(titles, boundaries[:-1], strict=True))
    path.write_text(template.replace("{timestamps}", stamps), encoding="utf-8")


def main():
    segments = json.loads((HOME / "segments.json").read_text(encoding="utf-8"))
    sources = [OUT / f"{segment['clip']}.mp4" for segment in segments]
    intro_audio = HOME / "audio" / "vo.mp3"
    titles = [INTRO_TITLE, *(segment["title"] for segment in segments)]
    with tempfile.TemporaryDirectory(prefix=".gradien-kompilasi-", dir=OUT) as work_dir:
        work = Path(work_dir)
        intro = work / "intro.mp4"
        with ThreadPoolExecutor(max_workers=4) as pool:
            intro_task = pool.submit(run, "node", ROOT / "scripts/render.mjs", HOME / "intro.html", intro,
                                     "--crf", "18", "--preset", "veryfast")
            clips = list(pool.map(lambda pair: render_plate(*pair, work), enumerate(sources)))
            intro_task.result()
        intro_frames = int(probe(intro)["streams"][0]["nb_frames"])
        clips.insert(0, (intro, intro_frames))
        counts = [count for _, count in clips]
        boundaries = [0, *accumulate(counts)]
        manifest = work / "segments.ffconcat"
        manifest.write_text(
            "".join(f"file '{clip.name}'\nduration {count/FPS:.9f}\n" for clip, count in clips),
            encoding="utf-8",
        )
        chapters = work / "chapters.ffmeta"
        write_chapters(chapters, titles, boundaries)
        audio = assemble_audio([intro_audio, *sources], counts, work)
        final = work / f"{HOME.name}.mp4"
        run(
            *FFMPEG, "-f", "concat", "-safe", "0", "-i", manifest, "-i", audio,
            "-f", "ffmetadata", "-i", chapters, "-map", "0:v:0", "-map", "1:a:0",
            "-map_metadata", "2", "-map_chapters", "2", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final,
        )
        info = probe(final, chapters=True)
        video, sound = info["streams"][:2]
        if (
            (video["codec_name"], video["pix_fmt"], video["width"], video["height"], video["r_frame_rate"])
            != ("h264", "yuv420p", 1920, 1080, "30/1")
            or int(video["nb_frames"]) != boundaries[-1]
            or (sound["codec_name"], sound["sample_rate"], sound["channels"]) != ("aac", "48000", 2)
            or abs(float(video["duration"]) - float(sound["duration"])) > 0.005
        ):
            raise ValueError(f"Unexpected video or audio stream: {video!r} {sound!r}")
        chapter_starts = [round(float(c["start_time"]) * FPS) for c in info["chapters"]]
        chapter_titles = [c["tags"]["title"] for c in info["chapters"]]
        if chapter_starts != boundaries[:-1] or chapter_titles != titles:
            raise ValueError(f"Unexpected chapter list: {info['chapters']!r}")
        run(*FFMPEG, "-i", final, "-f", "null", "-")

        metadata = work / f"{HOME.name}.txt"
        write_metadata(metadata, titles, boundaries)
        thumb = HOME / "stills_intro" / "thumbnail-youtube.png"
        if thumb.stat().st_size >= 2_000_000:
            raise ValueError("Thumbnail exceeds the upload size limit")
        shutil.copy2(thumb, OUT / f"thumbnail-{HOME.name}-youtube.png")
        final.replace(OUT / final.name)
        metadata.replace(OUT / metadata.name)
        print(f"Verified: {boundaries[-1]} frames, {len(titles)} chapters, {timestamp(boundaries[-1])}.", flush=True)
        for start, title in zip(boundaries[:-1], titles, strict=True):
            print(timestamp(start), title)


if __name__ == "__main__":
    main()
