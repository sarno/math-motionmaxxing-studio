"""Insert a twelve-second thinking hold without synthesizing narration again."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar/audio"
HOLD = 12.0

for name in ["vo.words.json", "vo.lines.json"]:
    original = AUDIO / name.replace("vo.", "vo.source.")
    if not original.exists():
        shutil.copy2(AUDIO / name, original)
lines = json.loads((AUDIO / "vo.source.lines.json").read_text(encoding="utf-8"))
words = json.loads((AUDIO / "vo.source.words.json").read_text(encoding="utf-8"))
cut = lines[33]["start"]
subprocess.run([
    "ffmpeg", "-y", "-v", "error", "-i", str(AUDIO / "vo.mp3"),
    "-filter_complex",
    f"[0:a]asplit=2[a][b];[a]atrim=end={cut},asetpts=PTS-STARTPTS[p];"
    f"anullsrc=r=44100:cl=mono,atrim=duration={HOLD}[s];"
    f"[b]atrim=start={cut},asetpts=PTS-STARTPTS[q];[p][s][q]concat=n=3:v=0:a=1[out]",
    "-map", "[out]", "-ar", "44100", "-ac", "1", str(AUDIO / "vo_paced.wav")
], check=True)
for item in words:
    if item["start"] >= cut:
        item["start"] = round(item["start"] + HOLD, 3)
        item["end"] = round(item["end"] + HOLD, 3)
for i,item in enumerate(lines):
    if i >= 33:
        item["start"] = round(item["start"] + HOLD, 3)
        item["end"] = round(item["end"] + HOLD, 3)
for name,data in [("vo.words.json",words),("vo.lines.json",lines)]:
    (AUDIO / name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"Added thinking hold at {cut:.3f}s; following narration shifted by {HOLD}s")
