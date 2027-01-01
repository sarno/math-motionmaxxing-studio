"""Render the quadratic lesson in small HyperFrames projects, then mux once.

The editable root project remains one continuous video. Segment projects use
the same HTML, M.* script, fonts, KaTeX, captions, and exact frame boundaries.
Run build_bab05_full.py first. Existing valid segments are resumed.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

ROOT=Path(__file__).resolve().parents[1]
TOPIC=ROOT/'chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar'
CLI=ROOT/'tools/hyperframes/node_modules/hyperframes/dist/cli.js'
WORK=ROOT/'tmp/bab05-segments'
OUT=ROOT/'out/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar.mp4'


def source_hash(part):
    project=ROOT/part['project']
    digest=hashlib.sha256()
    for source in [project/'index.html',project/'lesson.js',*sorted((project/'assets').rglob('*'))]:
        if source.is_file():
            digest.update(str(source.relative_to(project)).encode())
            digest.update(source.read_bytes())
    return digest.hexdigest()


def probe(path):
    try:
        return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
            '-show_entries','stream=nb_frames,width,height,codec_name,r_frame_rate,pix_fmt',
            '-of','json',str(path)],text=True,stderr=subprocess.DEVNULL))['streams'][0]
    except (subprocess.CalledProcessError,KeyError,IndexError):return {}


def render_part(part, software=False):
    idx=part['index']; target=WORK/f'part-{idx:02}.mp4'
    fingerprint=source_hash(part)
    receipt=WORK/f'part-{idx:02}.source.sha256'
    info=probe(target) if target.exists() else {}
    def valid(v):
        return (v.get('codec_name')=='h264' and v.get('width')==1920 and v.get('height')==1080
                and v.get('pix_fmt')=='yuv420p' and v.get('r_frame_rate')=='30/1'
                and int(v.get('nb_frames',0))==part['frames'])
    if valid(info) and receipt.exists() and receipt.read_text().strip()==fingerprint:
        print(f"RESUME beat {idx:02}: {part['frames']} frames",flush=True)
        return target
    started=time.monotonic()
    with (WORK/f'part-{idx:02}.log').open('w',encoding='utf-8') as log:
        render_env=dict(os.environ,HYPERFRAMES_RENDER_LOCK='off')
        # The CLI's per-account queue is for independent jobs. This bounded pool
        # owns this lesson's four local jobs and their separate output folders.
        capture_flags=['--no-browser-gpu','--experimental-fast-capture=false'] if software else []
        subprocess.run(['node',str(CLI),'render',str(ROOT/part['project']),
            '--fps','30','--quality','delivery','--crf','18','--workers','1',
            *capture_flags,'-o',str(target)],
            cwd=ROOT,env=render_env,stdout=log,stderr=subprocess.STDOUT,check=True)
    info=probe(target)
    actual=int(info.get('nb_frames',0))
    if actual==part['frames']+1:
        # Floating-point ceil in a renderer must never shift subsequent chapters.
        trimmed=target.with_name(f'part-{idx:02}-trimmed.mp4')
        subprocess.run(['ffmpeg','-y','-v','error','-i',str(target),'-frames:v',str(part['frames']),
            '-an','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',str(trimmed)],check=True)
        trimmed.replace(target)
        info=probe(target)
    if not valid(info):raise RuntimeError(f"Beat {idx}: expected {part['frames']} frames, got {info}")
    receipt.write_text(fingerprint+'\n')
    print(f"DONE beat {idx:02}: {part['frames']} frames in {time.monotonic()-started:.1f}s",flush=True)
    return target


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--jobs',type=int,default=4)
    ap.add_argument('--only',type=int,nargs='*')
    ap.add_argument('--software',action='store_true',help='Use software Chrome capture')
    args=ap.parse_args()
    WORK.mkdir(parents=True,exist_ok=True)
    plan=json.loads((TOPIC/'render-plan.json').read_text(encoding='utf-8'))
    selected=plan if args.only is None else [p for p in plan if p['index'] in args.only]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        tasks={pool.submit(render_part,p,args.software):p for p in selected}
        for done in as_completed(tasks):done.result()
    if args.only is not None:return
    concat=WORK/'concat.txt'
    concat.write_text('\n'.join(
        f"file '{(WORK/f'part-{p['index']:02}.mp4').as_posix()}'\nduration {p['frames']/30:.9f}"
        for p in plan)+'\n',encoding='utf-8')
    OUT.parent.mkdir(parents=True,exist_ok=True)
    duration=json.loads((TOPIC/'timeline.json').read_text(encoding='utf-8'))['duration']
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),
        '-i',str(TOPIC/'audio/vo_norm.wav'),'-f','ffmetadata','-i',str(TOPIC/'chapters.ffmeta'),
        '-map','0:v:0','-map','1:a:0','-map_chapters','2','-map_metadata','2',
        '-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',
        '-af','apad','-t',str(duration),'-movflags','+faststart',str(OUT)],check=True)
    info=probe(OUT)
    expected=sum(p['frames'] for p in plan)
    assert int(info['nb_frames'])==expected,(info,expected)
    print(f"FINAL {OUT}: {expected} frames, {duration:.3f}s",flush=True)


if __name__=='__main__':main()
