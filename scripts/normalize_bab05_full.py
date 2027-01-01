"""Normalize existing voiceover, then pad to the exact 30 fps sample count."""
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
TOPIC=ROOT/'chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar'
timeline=json.loads((TOPIC/'timeline.json').read_text(encoding='utf-8'))
frames=round(timeline['duration']*timeline['fps'])
samples=frames*48000//timeline['fps']
audio=TOPIC/'audio'
temp=audio/'vo_loudness.tmp.wav'
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',str(audio/'vo_paced.wav'),
    '-af','pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad',
    '-t',str(timeline['duration']),'-ar','48000','-ac','2',str(temp)],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(temp),
    '-af',f'apad=whole_len={samples},atrim=end_sample={samples}',
    '-ar','48000','-ac','2',str(audio/'vo_norm.wav')],check=True)
temp.unlink()
print(f'Normalized narration: {samples} samples/channel, 48000 Hz stereo, {frames} video frames')
