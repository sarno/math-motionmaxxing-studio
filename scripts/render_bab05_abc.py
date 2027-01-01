"""Render added HyperFrames scenes and assemble the A+B+C edition."""
from pathlib import Path
import render_bab05_full as render

ROOT=Path(__file__).resolve().parents[1]
render.TOPIC=ROOT/'chapters/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c'
render.WORK=ROOT/'tmp/bab05-abc-segments'
render.OUT=ROOT/'out/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c.mp4'

if __name__=='__main__':render.main()
