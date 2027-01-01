"""Required delivery gate: MP4 streams, exact frame count, chapters, full decode."""
import json
import argparse
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--topic',default='01-bentuk-umum-dan-akar')
SLUG=parser.parse_args().topic
assert SLUG in ['01-bentuk-umum-dan-akar','02-persamaan-kuadrat-a-b-c','03-jenis-akar-persamaan-kuadrat','04-persamaan-kuadrat-baru']
TOPIC=ROOT/'chapters/bab-05-persamaan-kuadrat'/SLUG
OUT=ROOT/'out/bab-05-persamaan-kuadrat'
video=OUT/f'{SLUG}.mp4'
timeline=json.loads((TOPIC/'timeline.json').read_text(encoding='utf-8'))
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams',
    '-show_format','-show_chapters','-of','json',str(video)],text=True,encoding='utf-8'))
v=next(s for s in info['streams'] if s['codec_type']=='video')
a=next(s for s in info['streams'] if s['codec_type']=='audio')
assert (v['codec_name'],v['pix_fmt'],v['width'],v['height'],v['r_frame_rate'])==('h264','yuv420p',1920,1080,'30/1'),v
assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2),a
assert int(v['nb_frames'])==round(timeline['duration']*30),v
assert abs(float(info['format']['duration'])-timeline['duration'])<.05,info['format']
packet_text=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
    '-show_packets','-show_entries','packet=pts_time','-of','csv=p=0',str(video)],text=True)
pts=sorted(float(line.strip()) for line in packet_text.splitlines() if line.strip())
assert len(pts)==int(v['nb_frames'])
assert all(abs(t-i/30)<.0001 for i,t in enumerate(pts)), 'Non-uniform video frame timestamps'
assert len(info['chapters'])==len(timeline['chapters'])
for actual,expected in zip(info['chapters'],timeline['chapters']):
    assert actual['tags']['title']==expected['title'],(actual,expected)
    assert abs(float(actual['start_time'])-expected['frame']/30)<.002,(actual,expected)
words=json.loads((TOPIC/'audio/vo.words.json').read_text(encoding='utf-8'))
assert words and not any(w['est'] for w in words)
assert words[-1]['end']<=timeline['duration']
lines=json.loads((TOPIC/'audio/vo.lines.json').read_text(encoding='utf-8'))
assert len(lines)==len(timeline['beats'])
assert all(a['end']<=b['start']+.02 for a,b in zip(lines,lines[1:]))
thumbnails=[]
for name in ['youtube','vertical']:
    p=OUT/f'thumbnail-{SLUG}-{name}.png'
    assert p.stat().st_size<2_000_000
    thumbnails.append({'file':p.name,'bytes':p.stat().st_size})
print('Stream, duration, frame-count, chapter, caption, and thumbnail checks passed.',flush=True)
result=subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],capture_output=True,text=True)
assert result.returncode==0 and not result.stderr.strip(),result.stderr
report={'video':video.name,'renderer':'HyperFrames 0.10.85','width':v['width'],'height':v['height'],
    'fps':v['r_frame_rate'],'frames':int(v['nb_frames']),'videoCodec':v['codec_name'],
    'pixelFormat':v['pix_fmt'],'audioCodec':a['codec_name'],'sampleRate':int(a['sample_rate']),
    'channels':a['channels'],'duration':float(info['format']['duration']),
    'fullDecode':'passed','constantFrameTimestamps':'passed','chapters':info['chapters'],'exactWordBoundaries':len(words),
    'thumbnails':thumbnails,'bytes':int(info['format']['size'])}
(OUT/f'{SLUG}.verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('MP4_OK: full FFmpeg decode passed.',flush=True)
