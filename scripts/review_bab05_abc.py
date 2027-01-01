"""Capture every beat and both thumbnails before rendering the extended video."""
from pathlib import Path
import json
import subprocess
import argparse

ROOT=Path(__file__).resolve().parents[1]
TOPIC=ROOT/'chapters/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c'
OUT=ROOT/'out/bab-05-persamaan-kuadrat'
SLUG=TOPIC.name

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reuse-stills',action='store_true',help='Review already captured PNGs without taking new snapshots')
    args=parser.parse_args()
    t=json.loads((TOPIC/'timeline.json').read_text(encoding='utf-8'))
    times=[min(b['end']-1,max(b['start']+3,b['f2At']+2)) for b in t['beats']]
    report=ROOT/'tmp/bab05-abc-stills.json'
    if not args.reuse_stills:
        with report.open('w',encoding='utf-8') as log:
            subprocess.run(['node',str(ROOT/'scripts/hyperframes.mjs'),'snapshot',str(TOPIC),
                '--at',','.join(f'{v:.3f}' for v in times),'--no-end','--output',str(TOPIC/'stills'),
                '--json'],cwd=ROOT,stdout=log,check=True)
    from PIL import Image,ImageDraw
    data=json.loads(report.read_text(encoding='utf-8'))
    frames=data['frames']
    for first in range(0,len(frames),6):
        group=frames[first:first+6]
        sheet=Image.new('RGB',(844,505*len(group)),'#11151b');draw=ImageDraw.Draw(sheet)
        for j,f in enumerate(group):
            im=Image.open(f['path']).convert('RGB');im=im.resize((844,475))
            sheet.paste(im,(0,j*505+30))
            draw.text((10,j*505+8),f"Beat {first+j:02}: {t['beats'][first+j]['title']}",fill='white')
        sheet.save(TOPIC/'stills'/f'phone-review-{first//6+1:02}.jpg',quality=93)
    for vertical in [False,True]:
        name='vertical' if vertical else 'youtube';w,h=(1080,1920) if vertical else (1280,720)
        folder=TOPIC/f'stills-thumb-{name}'
        subprocess.run(['node',str(ROOT/'scripts/render.mjs'),str(TOPIC/f'thumb-{name}.html'),
            '--width',str(w),'--height',str(h),'--still','0',str(folder)],cwd=ROOT,check=True)
        import shutil
        image=next(folder.glob('*.png'))
        shutil.copy2(image,OUT/f'thumbnail-{SLUG}-{name}.png')
    print(f'{len(frames)} beat stills and both thumbnails ready for visual inspection.')

if __name__=='__main__':main()
