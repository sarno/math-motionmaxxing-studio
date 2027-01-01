"""Build the extended edition, preserving the already rendered A scenes/audio.

Run author_bab05_abc.py, synthesize additions.mp3 once, then this script.
The original edition is read only. Every cut uses integer 30fps boundaries.
"""
from pathlib import Path
import json
import math
import re
import shutil
import subprocess
import build_bab05_full as base

ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/'chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar'
TOPIC=OLD.parent/'02-persamaan-kuadrat-a-b-c'
OUT=ROOT/'out/bab-05-persamaan-kuadrat'
SLUG=TOPIC.name

def read(path):return json.loads(path.read_text(encoding='utf-8'))
def write(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
def run(args):subprocess.run(args,check=True)
def duration(path):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)],text=True))

def main():
    audio=TOPIC/'audio'
    additions=read(audio/'additions.lines.json'); aw=read(audio/'additions.words.json')
    oldt=read(OLD/'timeline.json'); oldlines=read(OLD/'audio/vo.lines.json'); oldwords=read(OLD/'audio/vo.words.json')
    assert len(additions)==36 and all(not w['est'] for w in aw)
    introframes=math.ceil(additions[1]['start']*30)
    introend=introframes/30
    oldstart=oldt['beats'][1]['start']; oldduration=oldt['duration']-oldstart
    addedstart=introend+oldduration
    shift=introend-oldstart
    # Reuse the production-normalized A wave without another synthesis pass.
    # Normalize only genuinely new speech, then join at exact sample boundaries.
    extra_duration=math.ceil((duration(audio/'additions.mp3')-additions[1]['start']+1.5)*30)/30
    finalduration=(introframes+round(oldduration*30)+round(extra_duration*30))/30
    tmp=audio/'additions_norm.wav'
    if not tmp.exists():
        run(['ffmpeg','-y','-v','error','-i',str(audio/'additions.mp3'),'-af',
            'pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1:LRA=7',
            '-ar','48000','-ac','2',str(tmp)])
    cut=round(additions[1]['start']*48000)
    ns=round(introend*48000); oldcut=round(oldstart*48000); oldend=round(oldt['duration']*48000)
    extra_samples=round(extra_duration*48000)
    filt=(f'[0:a]asplit=2[i][e];[i]atrim=end_sample={cut},asetpts=PTS-STARTPTS,apad=whole_len={ns},atrim=end_sample={ns}[intro];'
          f'[1:a]atrim=start_sample={oldcut}:end_sample={oldend},asetpts=PTS-STARTPTS[old];'
          f'[e]atrim=start_sample={cut},asetpts=PTS-STARTPTS,apad=whole_len={extra_samples},atrim=end_sample={extra_samples}[extra];'
          '[intro][old][extra]concat=n=3:v=0:a=1[out]')
    run(['ffmpeg','-y','-v','error','-i',str(tmp),'-i',str(OLD/'audio/vo_norm.wav'),
         '-filter_complex',filt,'-map','[out]','-ar','48000','-ac','2',str(audio/'vo_norm.wav')])
    # Base builder derives length from this alias. Already normalized; not reprocessed.
    paced=audio/'vo_paced.wav'
    if not paced.exists():
        try:paced.hardlink_to(audio/'vo_norm.wav')
        except OSError:shutil.copy2(audio/'vo_norm.wav',paced)
    # Preserve narration timing; the builder supplies a final 1.5-second hold.
    lines=[dict(additions[0])]
    lines += [dict(l,start=round(l['start']+shift,6),end=round(l['end']+shift,6)) for l in oldlines[1:]]
    addshift=addedstart-additions[1]['start']
    lines += [dict(l,start=round(l['start']+addshift,6),end=round(l['end']+addshift,6)) for l in additions[1:]]
    words=[w for w in aw if w['start']<additions[1]['start']]
    words += [dict(w,start=round(w['start']+shift,6),end=round(w['end']+shift,6)) for w in oldwords if w['start']>=oldlines[1]['start']-.01]
    words += [dict(w,start=round(w['start']+addshift,6),end=round(w['end']+addshift,6)) for w in aw if w['start']>=additions[1]['start']-.01]
    write(audio/'vo.lines.json',lines);write(audio/'vo.words.json',words)
    # Parameterize the established builder without changing the original edition.
    base.TOPIC=TOPIC
    scratch=ROOT/'tmp/bab05-abc-metadata';scratch.mkdir(parents=True,exist_ok=True)
    base.OUT=scratch
    base.main()
    # Its 1.5s safety tail is useful. Pad the wave to that exact frame count.
    timeline=read(TOPIC/'timeline.json');finalduration=timeline['duration']
    padded=audio/'vo_padded.tmp.wav'
    samples=round(finalduration*30)*1600
    run(['ffmpeg','-y','-v','error','-i',str(audio/'vo_norm.wav'),'-af',f'apad=whole_len={samples},atrim=end_sample={samples}',str(padded)])
    padded.replace(audio/'vo_norm.wav')
    # New intro adapts the same full-materi template to three sections.
    intro_before='<p class="intro-summary">Bentuk umum &amp; hubungan akar</p>'
    intro_after='<p class="intro-summary">Akar · Jenis akar · Persamaan baru</p>'
    grid_before='<div class="topic-grid"><div class="topic"><strong>a. Cari akarnya</strong><span>Faktor · kuadrat sempurna · abc</span></div><div class="topic"><strong>b. Olah hubungannya</strong><span>Jumlah · hasil kali · identitas</span></div></div>'
    grid_after='<div class="topic-grid"><div class="topic"><strong>A. Bentuk &amp; akar</strong><span>Cari akar · Hubungan akar</span></div><div class="topic"><strong>B. Jenis akar</strong><span>Diskriminan · Sifat akar real</span></div><div class="topic"><strong>C. Persamaan baru</strong><span>Susun akar · Transformasi</span></div></div>'
    plan=read(TOPIC/'render-plan.json')
    for p in [TOPIC/'index.html',*[ROOT/x['project']/'index.html' for x in plan]]:
        text=p.read_text(encoding='utf-8').replace(intro_before,intro_after).replace(grid_before,grid_after)
        text=text.replace('.topic{width:535px', '.topic{width:352px').replace('.topic strong{display:block;font-size:35px}', '.topic strong{display:block;font-size:29px}')
        # A retains its section-sized counter; B/C each start a new counter.
        for i in range(1,72):
            count=36 if i<=36 else (16 if i<=52 else 19)
            number=i if i<=36 else (i-36 if i<=52 else i-52)
            text=text.replace(f'{i:02d} / 71',f'{number:02d} / {count:02d}')
        p.write_text(text,encoding='utf-8')
    # Copy the exact, reviewed A scene projects and their finished H264 segments.
    # Their section progress/counters intentionally remain unchanged.
    oldplan=read(OLD/'render-plan.json')
    work=ROOT/'tmp/bab05-abc-segments';work.mkdir(parents=True,exist_ok=True)
    import render_bab05_full as renderer
    for i in range(1,37):
        source=ROOT/oldplan[i]['project'];target=ROOT/plan[i]['project']
        for name in ['index.html','lesson.js']:shutil.copy2(source/name,target/name)
        # Copying lesson.js can touch a hardlink to the new shared runtime; it is
        # byte-identical by design. Never modify this runtime during this build.
        segment=ROOT/f'tmp/bab05-segments/part-{i:02}.mp4'
        if segment.exists():
            assert renderer.probe(segment).get('nb_frames')==str(plan[i]['frames'])
            shutil.copy2(segment,work/segment.name)
            (work/f'part-{i:02}.source.sha256').write_text(renderer.source_hash(plan[i])+'\n')
    # Thumbnail labels reflect all three parts.
    for name in ['thumb-youtube.html','thumb-vertical.html']:
        p=TOPIC/name;text=p.read_text(encoding='utf-8')
        text=text.replace('AKAR &amp; HUBUNGANNYA','AKAR · JENIS · PERSAMAAN BARU').replace('font-size:.55em','font-size:.36em')
        text=text.replace('Cari akarnya. Pahami polanya.','Bagian A + B + C · Satu video lengkap.').replace('Faktor · Kuadrat sempurna · Rumus abc','Konsep · Contoh · Transformasi akar')
        p.write_text(text,encoding='utf-8')
    def srt_time(t):
        ms=round(t*1000)
        return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
    captions='\n\n'.join(f"{i+1}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n"+
        ' '.join(w['word'] for w in c['words']) for i,c in enumerate(timeline['captions']))+'\n'
    (OUT/f'{SLUG}.srt').write_text(captions,encoding='utf-8')
    stamp=lambda t:f'{int(t)//60:02}:{int(t)%60:02}'
    chapters='\n'.join(f"{stamp(c['start'])} {c['title']}" for c in timeline['chapters'])
    titles=['Persamaan Kuadrat: Akar, Jenis Akar, dan Persamaan Baru | Bekal TKA Matematika SMA',
            'Jenis Akar dan Persamaan Kuadrat Baru dari Nol | Bekal UTBK-SNBT',
            'Persamaan Kuadrat Lengkap Bagian A B C | Bekal Ujian Sekolah SMA']
    assert all(len(t)<=100 for t in titles)
    meta='PILIHAN JUDUL\n'+'\n'.join(f'{i+1}. {t}' for i,t in enumerate(titles))
    meta+='\n\nDESKRIPSI\nPelajari cara mencari akar, membaca jenis akar, dan menyusun persamaan kuadrat baru sebagai bekal TKA Matematika SMA dan ujian sekolah SMA. Latihan manipulasi aljabar dan transformasi akar ini juga menjadi bekal belajar UTBK-SNBT.\n\n'
    meta+='Bagian A membahas bentuk umum, pemfaktoran, kuadrat sempurna, rumus abc, dan pengembangan hubungan akar. Bagian B membahas diskriminan, sifat akar real, serta contoh parameter. Bagian C membahas penyusunan persamaan dari akar baru: geser, kali/bagi, kebalikan, kuadrat, perbandingan, dan transformasi gabungan.\n\n'
    meta+='Sumber: bab-05-persamaan-kuadrat.pdf, bagian A halaman cetak 89–90, B halaman 97, dan C halaman 100–101. Contoh buku: nomor 12 dan 17; contoh tambahan disusun untuk menjelaskan konsep. Ini materi latihan/bekal, bukan naskah resmi ujian. Syarat pada buku dilengkapi: akar real mencakup D = 0; akar real berkebalikan dapat kembar.\n\nTIMESTAMP\n'+chapters
    meta+='\n\nTAG\npersamaan kuadrat, jenis akar, diskriminan, persamaan kuadrat baru, transformasi akar, hubungan akar, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA\n\nHASHTAG\n#PersamaanKuadrat #MatematikaSMA #BelajarMatematika\n\n'
    meta+=f'TEKNIS\nHyperFrames 0.10.85 · 1920×1080 · 30 fps\nNarasi perempuan: id-ID-GadisNeural, rate +4%, pitch +0Hz\nDurasi: {finalduration:.3f} detik\nVersi A terdahulu dipertahankan.\n'
    (OUT/f'{SLUG}.txt').write_text(meta,encoding='utf-8')
    write(TOPIC/'assembly.json',dict(oldEdition=str(OLD.relative_to(ROOT)),introFrames=introframes,
          oldStart=oldstart,oldShift=shift,addedStart=addedstart,additionShift=addshift,
          reusedSceneIndices=list(range(1,37)),duration=finalduration,voice='id-ID-GadisNeural'))
    print(f'Extended edition ready: {finalduration:.3f}s, {len(words)} exact words; 36 A scenes reused.')

if __name__=='__main__':main()
