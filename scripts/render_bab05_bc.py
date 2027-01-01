"""Render new bookend beats and assemble standalone Bab 5 B or C MP4."""
import argparse
from pathlib import Path

import render_bab05_full as render

ROOT = Path(__file__).resolve().parents[1]
WORK_DIRS = {
    "03-jenis-akar-persamaan-kuadrat": ROOT / "tmp/bab05-b-segments",
    "04-persamaan-kuadrat-baru": ROOT / "tmp/bab05-c-segments",
}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--topic", required=True, choices=sorted(WORK_DIRS.keys()))
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--software", action="store_true")
    args = ap.parse_args()

    render.TOPIC = ROOT / "chapters/bab-05-persamaan-kuadrat" / args.topic
    render.WORK = WORK_DIRS[args.topic]
    render.OUT = ROOT / "out/bab-05-persamaan-kuadrat" / f"{args.topic}.mp4"

    # Delegate cleanly to render_bab05_full.main via sys.argv override
    import sys
    sys.argv = [sys.argv[0], "--jobs", str(args.jobs)]
    if args.software:
        sys.argv.append("--software")
    render.main()
