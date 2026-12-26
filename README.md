# Math Motionmaxxing Studio

Project terpisah untuk produksi video pembelajaran matematika berbahasa Indonesia berbasis **Motionmaxxing** (`HTML/CSS/GSAP` + Chrome headless + FFmpeg), **offline KaTeX**, dan **`arboTTS`** lokal (`nina`).

## Struktur Direktori

```text
math-motionmaxxing-studio/
├── AGENTS.md                                   # Aturan produksi workspace
├── README.md
├── .agents/skills/math-pedagogy-id/SKILL.md    # Standar pedagogik matematika SMA Indonesia
├── runtime/                                    # Runtime Motionmaxxing (motion.js, fonts.css, gsap)
├── katex/                                      # Aset KaTeX offline (css, js, fonts/)
├── chapters/
│   └── bentuk-akar/
│       └── 01-pengertian-dan-sifat-akar/
│           ├── audio/                          # vo.txt, vo.mp3, vo.lines.json, vo.words.json
│           └── stills/                         # Preview PNG QA (diabaikan git)
└── out/
    └── bentuk-akar/                            # Output MP4 final & metadata
```

## Prasyarat Bersama

Project ini memakai langsung runtime yang sudah terpasang tanpa duplikasi environment besar:
- **Python `arboTTS`:** `/Users/macbookpro/Documents/project/math-video-studio/.venv/bin/python`
- **Motionmaxxing TTS script:** `/Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/arbotts_vo.py`
- **Motionmaxxing renderer:** `/Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/render.mjs`

## Alur Produksi (Contoh: `chapters/bentuk-akar/01-pengertian-dan-sifat-akar`)

### 1. Generate Voiceover (`arboTTS`, default `nina`)

```bash
/Users/macbookpro/Documents/project/math-video-studio/.venv/bin/python \
  /Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/arbotts_vo.py \
  --script chapters/bentuk-akar/01-pengertian-dan-sifat-akar/audio/vo.txt \
  --out chapters/bentuk-akar/01-pengertian-dan-sifat-akar/audio/vo.mp3 \
  --voice nina --speed 1.04 --pause 0.45
```

### 2. Normalisasi Audio (`-14 LUFS`, `48 kHz` Stereo WAV)

Ganti `<DURATION>` dengan total durasi video dalam detik (dari `vo.lines.json` + hold ~`1.0s`):

```bash
ffmpeg -y -hide_banner -loglevel error \
  -i chapters/bentuk-akar/01-pengertian-dan-sifat-akar/audio/vo.mp3 \
  -af "apad=whole_dur=<DURATION>,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=channel_layouts=stereo:sample_rates=48000" \
  -t <DURATION> chapters/bentuk-akar/01-pengertian-dan-sifat-akar/audio/vo_norm.wav
```

### 3. Render Preview Stills (QA Visual)

```bash
node /Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/render.mjs \
  chapters/bentuk-akar/01-pengertian-dan-sifat-akar/index.html \
  --still 2,8,16,24,32 chapters/bentuk-akar/01-pengertian-dan-sifat-akar/stills
```

### 4. Render Full MP4 dengan Audio

```bash
node /Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/render.mjs \
  chapters/bentuk-akar/01-pengertian-dan-sifat-akar/index.html \
  out/bentuk-akar/01-pengertian-dan-sifat-akar.mp4 \
  --audio chapters/bentuk-akar/01-pengertian-dan-sifat-akar/audio/vo_norm.wav \
  --grain 0.025 --crf 18 --preset medium
```

### 5. Verifikasi MP4 Final

```bash
ffprobe -v error \
  -show_entries format=duration,size,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels \
  -of compact out/bentuk-akar/01-pengertian-dan-sifat-akar.mp4 \
  && ffmpeg -v error -i out/bentuk-akar/01-pengertian-dan-sifat-akar.mp4 -f null - \
  && echo "MP4_OK"
```
