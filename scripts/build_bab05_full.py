"""Build the chapter-5 HyperFrames lesson from reviewed content and Edge timings.

Run from any working directory: .venv/Scripts/python.exe scripts/build_bab05_full.py
Never synthesizes audio. All visible motion is authored with the local M.* API.
"""
from pathlib import Path
import html
import json
import math
import os
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TOPIC = ROOT / "chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar"
OUT = ROOT / "out/bab-05-persamaan-kuadrat"
FPS = 30


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    beats = json.loads((TOPIC / "content.json").read_text(encoding="utf-8"))
    lines = json.loads((TOPIC / "audio/vo.lines.json").read_text(encoding="utf-8"))
    words = json.loads((TOPIC / "audio/vo.words.json").read_text(encoding="utf-8"))
    assert len(beats) == len(lines)
    assert words and not any(w.get("est", True) for w in words), "Exact WordBoundary required"
    audio_duration = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
        str(TOPIC / "audio/vo_paced.wav")], text=True).strip())
    duration = math.ceil((audio_duration + 1.5) * FPS) / FPS
    OUT.mkdir(parents=True, exist_ok=True)
    assets = TOPIC / "assets"
    assets.mkdir(exist_ok=True)
    # The HyperFrames project serves its own root. Mirror the shared offline assets;
    # keep this mapping explicit and reproducible rather than depending on symlinks.
    for source, target in [(ROOT / "katex", assets / "katex"),
                           (ROOT / "runtime/fonts", assets / "fonts")]:
        shutil.copytree(source, target, dirs_exist_ok=True)
    for source, target in [(ROOT / "runtime/motion.js", assets / "motion.js"),
                           (ROOT / "runtime/vendor/gsap.min.js", assets / "gsap.min.js"),
                           (ROOT / "assets/presenter.png", assets / "presenter.png")]:
        shutil.copy2(source, target)
    sections = []
    # Each second line lands on the actual WordBoundary cue that introduces it.
    cues = {
        1:"Koefisien aa",2:"menjadi dua",3:"Contohnya",4:"jumlahnya negatif",5:"Maka eks",
        6:"Akarnya",7:"Pindahkan",8:"Ruas kiri",9:"Jadi eks",10:"Setelah dirapikan",
        11:"Diskriminannya",12:"Diskriminannya",13:"Jalur plus",14:"Jika nol",
        15:"Hasil kali",16:"Kembangkan",17:"jumlah akarnya",18:"nilai mutlak selisih",
        19:"Es lima",20:"Jadi untuk",21:"tiga belas",22:"Jadi es",23:"Kita sudah",
        24:"Maka selisih",25:"Jadi ada",26:"Pindahkan",27:"sama dengan",28:"Bentuk setaranya",
        29:"Hasil kali",30:"sama dengan",31:"Polanya",32:"Tentukan jumlah",33:"Hasil kali",
        34:"Jumlah kebalikan",35:"Kalau tidak",36:"lalu gunakan"
    }
    norm = lambda token: re.sub(r"[^a-z0-9]", "", token.lower())
    for i, (b, line) in enumerate(zip(beats, lines)):
        b["start"] = round(math.floor(line["start"] * FPS + 1e-4) / FPS, 6)
        if b.get("section"):
            sections.append({"title": b["section"], "start": b["start"], "frame": round(b["start"] * FPS)})
        b["end"] = duration if i == len(beats)-1 else round(math.floor(lines[i+1]["start"] * FPS + 1e-4) / FPS, 6)
        b["duration"] = round(b["end"]-b["start"], 6)
        b["index"] = i
        b["f2At"] = min(b["end"]-3, b["start"]+max(3, (line["end"]-line["start"])*.43))
        cue = b.get('cue', cues.get(i))
        if cue:
            ww = [w for w in words if line["start"]-.01 <= w["start"] <= line["end"]+.01]
            needle = [norm(s) for s in cue.split()]
            hits = [j for j in range(len(ww)-len(needle)+1)
                    if [norm(w["word"]) for w in ww[j:j+len(needle)]] == needle]
            if hits:
                b["f2At"] = max(b["start"]+.4, ww[hits[0]]["start"]-.15)
            else:
                print(f"Timing cue not found in beat {i}: {cue}")
        b["speechEnd"] = line["end"]
        b["wordStart"] = next(w["start"] for w in words if w["start"] >= line["start"]-.01)
    captions = []
    # Exact timestamps, short phrase groups, at most 6 words. Punctuation also
    # closes a phrase once it contains at least three words.
    for line in lines:
        line_words = [w for w in words if line["start"]-.01 <= w["start"] <= line["end"]+.01]
        group = []
        for j,w in enumerate(line_words):
            group.append(w)
            if len(group) >= 6 or (len(group) >= 3 and w["word"].endswith((".","?","!",","))) or j == len(line_words)-1:
                captions.append({"start":group[0]["start"],"end":group[-1]["end"]+.08,"words":group})
                group = []
    for i,c in enumerate(captions[:-1]):
        c["end"] = min(c["end"],captions[i+1]["start"])
    dump(TOPIC / "timeline.json", {"fps":FPS,"duration":duration,"beats":beats,"chapters":sections,"captions":captions})
    (TOPIC / "timeline.js").write_text("window.LESSON="+json.dumps({"duration":duration,"beats":beats,"captions":captions},ensure_ascii=False)+";",encoding="utf-8")
    h = html.escape
    scene_html = []
    current = ""
    for i,b in enumerate(beats):
        if b.get("section"): current=b["section"]
        if i == 0:
            markup = f'''<section id="beat-{i}" class="clip scene intro" data-start="0" data-duration="{b['duration']}" data-track-index="1" data-track-kind="graphics">
              <div class="intro-copy"><div class="eyebrow">{h(b['label'])}</div>
              <h1>Persamaan<br><em>kuadrat</em></h1><p class="intro-summary">Bentuk umum &amp; hubungan akar</p>
              <div class="topic-grid"><div class="topic"><strong>a. Cari akarnya</strong><span>Faktor · kuadrat sempurna · abc</span></div><div class="topic"><strong>b. Olah hubungannya</strong><span>Jumlah · hasil kali · identitas</span></div></div>
              <p class="intro-hint">Satu alur lengkap. Ikuti polanya, pahami rumusnya.</p></div>
              <img class="intro-presenter" src="assets/presenter.png" alt="Presenter">
              <div class="intro-formula math" data-tex="ax^2+bx+c=0"></div>
            </section>'''
        else:
            timer = '<div id="think-timer">Waktu berpikir · <span id="think-count">12</span> detik</div>' if i == 32 else ''
            markup = f'''<section id="beat-{i}" class="clip scene lesson-scene" data-start="{b['start']}" data-duration="{b['duration']}" data-track-index="1" data-track-kind="graphics">
              <div class="topline"><span>BAB 05 / PERSAMAAN KUADRAT</span><span>{h(current)}</span></div>
              <h2>{h(b['title'])}</h2><img class="small-presenter" src="assets/presenter.png" alt="Presenter">
              <div class="card"><div class="card-label"><i></i>{h(b['label'])}<span class="step">{i:02d} / {len(beats)-1:02d}</span></div>
                <div id="eq-{i}-1" class="equation primary math" data-tex="{h(b['f1'],quote=True)}"></div>
                <div id="eq-{i}-2" class="equation secondary math" data-tex="{h(b.get('f2',''),quote=True)}"></div>
                <svg class="scribble" viewBox="0 0 1728 580" aria-hidden="true"><path id="ink-{i}" pathLength="100" d="M 420 260 Q 850 272 1320 257" /></svg>
                <div class="note">{h(b['note'])}</div>
              </div>{timer}
            </section>'''
        scene_html.append(markup)
    cap_html=[]
    for i,c in enumerate(captions):
        spans=" ".join(f'<span id="word-{i}-{j}">{h(w["word"])}</span>' for j,w in enumerate(c["words"]))
        cap_html.append(f'<div id="caption-{i}" class="clip caption" data-start="{c["start"]}" data-duration="{c["end"]-c["start"]:.6f}" data-track-index="3" data-track-kind="captions"><div>{spans}</div></div>')
    css = '''
    @font-face{font-family:Inter;src:url('assets/fonts/InterVariable.woff2') format('woff2');font-weight:100 900;font-display:block}
    *{box-sizing:border-box}html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#0b0f18;color:#f6f8fc;font-family:Inter,sans-serif}
    #main{width:1920px;height:1080px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 90% 10%,#163e43 0%,transparent 48%),radial-gradient(ellipse at 12% 100%,#28213d 0%,transparent 50%),#0b0f18}
    .grid{position:absolute;inset:0;background-image:linear-gradient(#78e5cf09 1px,transparent 1px),linear-gradient(90deg,#78e5cf09 1px,transparent 1px);background-size:64px 64px;pointer-events:none}
    .scene{position:absolute;inset:0}.topline{position:absolute;left:104px;right:104px;top:54px;display:flex;justify-content:space-between;font-size:25px;letter-spacing:1.8px;color:#b2c4d7;font-weight:650}
    h2{position:absolute;left:104px;top:116px;margin:0;width:1460px;font-size:57px;line-height:1.13;letter-spacing:-1.8px;z-index:8;font-weight:800}
    .small-presenter{position:absolute;right:119px;top:97px;width:209px;height:281px;object-fit:contain;object-position:center bottom;z-index:5}
    .card{position:absolute;left:96px;top:260px;width:1728px;height:580px;border:2px solid #394353;border-radius:32px;background:#1c1f28;z-index:10;box-shadow:0 20px 50px #0005;overflow:hidden}
    .card-label{position:absolute;left:44px;right:44px;top:28px;font-size:25px;font-weight:750;letter-spacing:1px;color:#8de9d2;display:flex;align-items:center;gap:14px}
    .card-label i{width:12px;height:12px;background:#8de9d2;border-radius:50%}.step{margin-left:auto;color:#b2c4d7;font-size:23px;font-variant-numeric:tabular-nums}
    .equation{position:absolute;left:42px;right:42px;display:flex;align-items:center;justify-content:center;text-align:center;height:156px;font-size:68px;white-space:nowrap}
    .primary{top:100px}.secondary{top:286px;color:#ffdf8b;font-size:63px}
    .katex{font-size:1em}.note{position:absolute;left:44px;right:44px;bottom:26px;border-left:5px solid #8de9d2;padding:12px 22px;font-size:30px;line-height:1.3;color:#e0e8f1;background:#12141a;border-radius:0 12px 12px 0}
    .scribble{position:absolute;inset:0;pointer-events:none;width:100%;height:100%}.scribble path{fill:none;stroke:#84e8cf;stroke-width:6;stroke-linecap:round;stroke-dasharray:100 120;stroke-dashoffset:110}
    .caption{position:absolute;left:166px;right:166px;top:926px;height:100px;z-index:30;display:flex;align-items:center;justify-content:center;text-align:center}
    .caption>div{background:#12141a;border:1px solid #394353;border-radius:20px;padding:17px 29px;font-size:39px;line-height:1.25;font-weight:650;color:#e0e8f1;box-shadow:0 8px 24px #0004}
    .caption span{display:inline-block}.progress{position:absolute;left:104px;right:104px;top:1038px;height:5px;background:#394353;border-radius:4px;z-index:35;overflow:hidden}.progress-fill{height:100%;width:100%;background:#8de9d2;transform-origin:left center}
    .voice-indicator{position:absolute;right:103px;top:876px;display:flex;align-items:center;gap:10px;font-size:22px;color:#b2c4d7;z-index:20}.voice-dot{height:10px;width:10px;background:#8de9d2;border-radius:50%}
    #think-timer{position:absolute;left:104px;top:864px;font-size:32px;font-weight:700;color:#ffdf8b}#think-count{font-variant-numeric:tabular-nums;display:inline-block;min-width:45px}
    .intro-copy{position:absolute;left:108px;top:115px;width:1180px;z-index:10}.eyebrow{display:inline-block;padding:12px 22px;border:2px solid #4e9d93;border-radius:99px;background:#163135;color:#8de9d2;font-size:31px;font-weight:750;letter-spacing:1px}
    h1{font-size:116px;line-height:1.02;letter-spacing:-4px;margin:33px 0 20px;font-weight:850}h1 em{font-style:normal;color:#8de9d2}.intro-summary{font-size:45px;color:#ffdf8b;font-weight:700;margin:0 0 34px;letter-spacing:-1px}
    .topic-grid{display:flex;gap:18px}.topic{width:535px;background:#1c1f28;border:2px solid #394353;border-radius:24px;padding:24px}.topic strong{display:block;font-size:35px}.topic span{display:block;color:#b2c4d7;margin-top:14px;font-size:26px;line-height:1.4}.intro-hint{font-size:28px;color:#e0e8f1;margin-top:32px}
    .intro-presenter{position:absolute;right:36px;top:128px;width:620px;height:700px;object-fit:contain;object-position:center bottom;z-index:5}.intro-formula{position:absolute;left:1354px;top:798px;font-size:43px;color:#ffdf8b;z-index:10}
    '''
    # Small labels remain readable in the landscape phone preview.
    css = css.replace('font-size:22px', 'font-size:28px').replace('font-size:23px', 'font-size:28px')
    css = css.replace('font-size:25px', 'font-size:28px').replace('font-size:26px', 'font-size:28px')
    html_text = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Bentuk Umum dan Akar Persamaan Kuadrat</title><link rel="stylesheet" href="assets/katex/katex.min.css"><style>{css}</style></head>
    <body><main id="main" data-composition-id="main" data-width="1920" data-height="1080" data-fps="30" data-duration="{duration}" data-start="0">
    <div class="grid" data-layout-ignore></div>{''.join(scene_html)}
    <div class="voice-indicator"><i class="voice-dot"></i>Teman belajar matematika</div>{''.join(cap_html)}<div class="progress"><div class="progress-fill"></div></div>
    <audio id="voiceover" class="clip" src="audio/vo_norm.wav" data-start="0" data-duration="{duration}" data-track-index="4" data-volume="1"></audio></main>
    <script src="assets/gsap.min.js"></script><script src="assets/katex/katex.min.js"></script><script src="assets/motion.js"></script><script src="timeline.js"></script><script src="lesson.js"></script></body></html>'''
    (TOPIC / "index.html").write_text(html_text,encoding="utf-8")
    # Render the same authored scenes in small projects. This avoids evaluating
    # all 37 scenes and 1,318 word tweens on every output frame on older laptops.
    plan = []
    for i,b in enumerate(beats):
        part_dir = TOPIC / ".hyperframes/render-scenes" / f"{i:02}"
        part_dir.mkdir(parents=True,exist_ok=True)
        start_frame,end_frame=round(b["start"]*FPS),round(b["end"]*FPS)
        part_duration=(end_frame-start_frame)/FPS
        offset=start_frame/FPS
        local_beat=dict(b,start=0,end=part_duration,duration=part_duration,
                        f2At=b["f2At"]-offset,speechEnd=b["speechEnd"]-offset)
        local_caps=[]
        local_cap_html=[]
        for ci,c in enumerate(captions):
            if offset <= c["start"] < end_frame/FPS:
                cap=dict(c,id=ci,start=c["start"]-offset,end=c["end"]-offset,
                         words=[dict(w,start=w["start"]-offset,end=w["end"]-offset) for w in c["words"]])
                local_caps.append(cap)
                cap_markup=cap_html[ci]
                cap_markup=re.sub(r'data-start="[^"]+"',f'data-start="{cap["start"]}"',cap_markup,count=1)
                local_cap_html.append(cap_markup)
        local_data={"duration":part_duration,"beats":[local_beat],"captions":local_caps,
                    "progressFrom":offset/duration,"progressTo":(end_frame/FPS)/duration}
        if i == 32:local_data["timerAt"]=beats[33]["start"]-12-offset
        scene=re.sub(r'data-start="[^"]+"','data-start="0"',scene_html[i],count=1)
        scene=re.sub(r'data-duration="[^"]+"',f'data-duration="{part_duration}"',scene,count=1)
        part_html=f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Beat {i}</title><link rel="stylesheet" href="assets/katex/katex.min.css"><style>{css}</style></head><body>
        <main id="main" data-composition-id="main" data-start="0" data-duration="{part_duration}" data-width="1920" data-height="1080" data-fps="30"><div class="grid" data-layout-ignore></div>{scene}<div class="voice-indicator"><i class="voice-dot"></i>Teman belajar matematika</div>{''.join(local_cap_html)}<div class="progress"><div class="progress-fill"></div></div></main>
        <script src="assets/gsap.min.js"></script><script src="assets/katex/katex.min.js"></script><script src="assets/motion.js"></script><script>window.LESSON={json.dumps(local_data,ensure_ascii=False)};</script><script src="lesson.js"></script></body></html>'''
        (part_dir/"index.html").write_text(part_html,encoding="utf-8")
        for source in list(assets.rglob('*'))+[TOPIC/'lesson.js']:
            if not source.is_file():continue
            rel=Path('lesson.js') if source.name=='lesson.js' else Path('assets')/source.relative_to(assets)
            target=part_dir/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            if not target.exists():
                try:os.link(source,target)
                except OSError:shutil.copy2(source,target)
            elif not os.path.samefile(source,target):shutil.copy2(source,target)
        plan.append({"index":i,"project":str(part_dir.relative_to(ROOT)).replace('\\','/'),
                     "frames":end_frame-start_frame,"startFrame":start_frame,"endFrame":end_frame,
                     "duration":part_duration})
    dump(TOPIC/'render-plan.json',plan)
    # First scene adapts runtime/templates/intro-full-materi.html (topic cards,
    # presenter placement, typography, palette), without an extra intro clip.
    for vertical in [False,True]:
        w,hh=(1080,1920) if vertical else (1280,720)
        thumb=f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link rel="stylesheet" href="assets/katex/katex.min.css"><style>
        @font-face{{font-family:Inter;src:url('assets/fonts/InterVariable.woff2');font-weight:100 900}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter;color:#f6f8fc;background:#0b0f18}}#main{{width:{w}px;height:{hh}px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 85% 20%,#21545a,transparent 65%),#0b0f18}}.tag{{position:absolute;left:6%;top:7%;font-size:{34 if vertical else 24}px;color:#8de9d2;font-weight:800;letter-spacing:3px}}h1{{position:absolute;left:6%;top:{'12%' if vertical else '16%'};font-size:{103 if vertical else 78}px;line-height:1.04;letter-spacing:-3px;margin:0;z-index:10}}h1 span{{color:#8de9d2}}.person{{position:absolute;right:{'-10%' if vertical else '0'};top:{'31%' if vertical else '11%'};width:{'95%' if vertical else '46%'};height:{'48%' if vertical else '89%'};object-fit:contain;object-position:center bottom;z-index:5}}.card{{position:absolute;left:6%;right:6%;top:{'67%' if vertical else '65%'};background:#1c1f28;border:2px solid #4e9d93;border-radius:26px;padding:{40 if vertical else 24}px;z-index:10;text-align:center}}.math{{font-size:{67 if vertical else 50}px;color:#ffdf8b}}.katex{{font-size:1em}}p{{font-size:{38 if vertical else 29}px;line-height:1.3;font-weight:650;margin:22px 0 0}}.foot{{position:absolute;left:6%;bottom:6%;font-size:{31 if vertical else 22}px;color:#b2c4d7;z-index:12}}
        </style></head><body><main id="main" data-composition-id="main" data-width="{w}" data-height="{hh}" data-duration="1" data-no-timeline="true"><div class="tag">BAB 05 · FULL MATERI</div><h1>PERSAMAAN<br><span>KUADRAT</span><br><small style="font-size:.55em;letter-spacing:-1px">AKAR &amp; HUBUNGANNYA</small></h1><img class="person" src="assets/presenter.png" alt=""><div class="card"><div class="math" id="formula"></div><p>Cari akarnya. Pahami polanya.</p></div><div class="foot">Faktor · Kuadrat sempurna · Rumus abc</div></main><script src="assets/katex/katex.min.js"></script><script>katex.render('S=-\\\\frac ba,\\\\quad P=\\\\frac ca',document.getElementById('formula'),{{throwOnError:true}});window.__ready=document.fonts.ready;</script></body></html>'''
        # Thumbnails are static pages, not additional HyperFrames root projects.
        thumb = thumb.replace(' data-composition-id="main"', '')
        (TOPIC / ("thumb-vertical.html" if vertical else "thumb-youtube.html")).write_text(thumb,encoding="utf-8")
    def stamp(sec):
        n=int(sec)
        return f"{n//60:02}:{n%60:02}"
    chapters="\n".join(f"{stamp(s['start'])} {s['title']}" for s in sections)
    titles=["Akar Persamaan Kuadrat dan Hubungannya | Bekal TKA Matematika SMA",
            "Persamaan Kuadrat: Faktor, Rumus abc, dan Hubungan Akar | Bekal UTBK-SNBT",
            "Bentuk Umum dan Hubungan Akar Persamaan Kuadrat | Bekal Ujian Sekolah SMA"]
    assert all(len(t)<=100 for t in titles)
    metadata=f'''PILIHAN JUDUL\n1. {titles[0]}\n2. {titles[1]}\n3. {titles[2]}\n\nDESKRIPSI\nPelajari bentuk umum persamaan kuadrat, tiga cara mencari akar, dan pengembangan hubungan akar sebagai bekal TKA Matematika SMA dan ujian sekolah SMA. Latihan manipulasi aljabar ini juga menjadi bekal belajar UTBK-SNBT.\n\nKita membahas pemfaktoran, melengkapkan kuadrat sempurna, rumus abc, diskriminan, serta jumlah dan hasil kali akar. Lanjutkan dengan sembilan identitas: kebalikan, perbandingan, serta jumlah dan selisih pangkat dua, tiga, dan empat. Ada contoh bertahap, latihan terpadu, syarat penyebut tidak nol, dan catatan urutan pada selisih akar.\n\nSumber: bab-05-persamaan-kuadrat.pdf, bagian A, halaman cetak 89–90. Video mencakup a. Akar Persamaan Kuadrat dan b. Pengembangan Hubungan Akar-akar Persamaan Kuadrat. Contoh latihan tambahan disusun untuk menjelaskan konsep. Ini materi latihan/bekal, bukan pembahasan naskah resmi ujian.\n\nTIMESTAMP\n{chapters}\n\nTAG\npersamaan kuadrat, akar persamaan kuadrat, hubungan akar, jumlah dan hasil kali akar, rumus abc, melengkapkan kuadrat sempurna, TKA Matematika SMA, UTBK SNBT, ujian sekolah SMA\n\nHASHTAG\n#PersamaanKuadrat #MatematikaSMA #BelajarMatematika\n\nCAPTION REELS/TIKTOK\nDari mencari akar sampai mengolah hubungannya. Pahami pola aljabarnya dalam pembahasan lengkap persamaan kuadrat.\n\nASET\n01-bentuk-umum-dan-akar.mp4\nthumbnail-01-bentuk-umum-dan-akar-youtube.png\nthumbnail-01-bentuk-umum-dan-akar-vertical.png\n\nTEKNIS\nHyperFrames 0.10.85 · 1920×1080 · 30 fps\nNarasi: id-ID-GadisNeural, rate +4%, pitch +0Hz\nDurasi: {duration:.3f} detik ({round(duration*FPS)} frame)\n'''
    (OUT / "01-bentuk-umum-dan-akar.txt").write_text(metadata,encoding="utf-8")
    # MP4 chapters use exact authored frame boundaries, not rounded display stamps.
    ffmeta=";FFMETADATA1\n"
    for i,s in enumerate(sections):
        end=sections[i+1]["frame"] if i+1<len(sections) else round(duration*FPS)
        ffmeta+=f"[CHAPTER]\nTIMEBASE=1/30\nSTART={s['frame']}\nEND={end}\ntitle={s['title']}\n"
    (TOPIC / "chapters.ffmeta").write_text(ffmeta,encoding="utf-8")
    print(f"Built {len(beats)} beats, {len(captions)} caption groups, {duration:.3f}s, {round(duration*FPS)} frames")


if __name__ == "__main__":
    main()
