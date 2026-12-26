# Math Motionmaxxing Studio

Project **self-contained & portable** untuk produksi video pembelajaran matematika berbahasa Indonesia berbasis **Motionmaxxing** (`HTML/CSS/GSAP` + Chrome headless + FFmpeg), **offline KaTeX**, dan **`arboTTS`** lokal (`nina`).

Semua skrip render, TTS, runtime, KaTeX, aset presenter, aturan workspace, dan skill produksi sudah terbundel di dalam repo ini — siap dilanjutkan di laptop mana pun.

## Struktur Direktori

```text
math-motionmaxxing-studio/
├── AGENTS.md                                       # Aturan produksi workspace
├── README.md
├── requirements.txt                                # Dependensi Python ringan arboTTS (ONNX, tanpa PyTorch)
├── .agents/skills/
│   ├── math-motionmaxxing-studio/SKILL.md          # SOP produksi portable
│   └── math-pedagogy-id/SKILL.md                   # Standar pedagogik & gaya teman sebaya + humor ringan
├── scripts/
│   ├── render.mjs                                  # Renderer HTML -> MP4 / PNG stills
│   ├── _cdp.mjs                                    # Helper Chrome DevTools (macOS / Linux / Windows)
│   └── arbotts_vo.py                               # Generator voiceover arboTTS lokal
├── runtime/                                        # Runtime animasi (motion.js, fonts.css, gsap)
├── katex/                                          # Aset KaTeX offline (css, js, fonts/)
├── assets/
│   └── presenter.png                               # Foto presenter transparan
├── chapters/
│   └── bab-02-bentuk-akar/
│       ├── contoh-soal-01/                         # index.html, thumb-*.html, audio/
│       ├── contoh-soal-02/
│       ├── contoh-soal-03/
│       ├── contoh-soal-04/
│       └── contoh-soal-05/
└── out/                                            # Diabaikan Git (hasil MP4, thumbnail, .txt)
    └── bab-02-bentuk-akar/
```

## Setup di Laptop Baru (macOS / Linux / Windows)

### Prasyarat Sistem
- **Git**
- **Node.js** `v18+`
- **Python** `3.12`
- **FFmpeg** (`ffmpeg` & `ffprobe` tersedia di `PATH`)
- **Google Chrome** atau **Chromium** *(opsional: set env var `CHROME_PATH` jika dipasang di lokasi khusus)*

### Langkah Install (Sekali Saja)

```bash
git clone https://github.com/sarno/math-motionmaxxing-studio.git
cd math-motionmaxxing-studio

# Buat virtual environment lokal untuk arboTTS
python3.12 -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **Catatan:** Model suara `nina` akan otomatis terunduh saat pertama kali menjalankan `scripts/arbotts_vo.py`, setelah itu berjalan offline. Folder `out/` diabaikan Git supaya ukuran repo tetap ringan; simpan hasil MP4/thumbnail final di Google Drive atau cloud storage bila perlu diakses antar perangkat.

Setelah setup selesai, **buka folder `math-motionmaxxing-studio` langsung di Antigravity** (lakukan `git pull` sebelum mulai dan `git push` setiap selesai menambah soal).

---

## Alur Produksi (Contoh: `chapters/bab-02-bentuk-akar/contoh-soal-06`)

### 1. Generate Voiceover (`arboTTS`, default `nina`)

```bash
.venv/bin/python scripts/arbotts_vo.py \
  --script chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.txt \
  --out chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.mp3 \
  --voice nina --speed 1.04 --pause 0.45
```

### 2. Normalisasi Audio (`-14 LUFS`, `48 kHz` Stereo WAV)

Ganti `<DURATION>` dengan total durasi video dalam detik (dari `vo.lines.json` + hold ~`1.0s`):

```bash
ffmpeg -y -hide_banner -loglevel error \
  -i chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.mp3 \
  -af "apad=whole_dur=<DURATION>,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=channel_layouts=stereo:sample_rates=48000" \
  -t <DURATION> chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo_norm.wav
```

### 3. Render Preview Stills (QA Visual)

```bash
node scripts/render.mjs \
  chapters/bab-02-bentuk-akar/contoh-soal-06/index.html \
  --still 10,25,40,55,70 chapters/bab-02-bentuk-akar/contoh-soal-06/stills
```

### 4. Render Full MP4 dengan Audio

```bash
node scripts/render.mjs \
  chapters/bab-02-bentuk-akar/contoh-soal-06/index.html \
  out/bab-02-bentuk-akar/contoh-soal-06-bentuk-akar.mp4 \
  --audio chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo_norm.wav \
  --grain 0.025 --crf 18 --preset medium
```

### 5. Verifikasi MP4 Final

```bash
ffprobe -v error \
  -show_entries format=duration,size,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels \
  -of compact out/bab-02-bentuk-akar/contoh-soal-06-bentuk-akar.mp4 \
  && ffmpeg -v error -i out/bab-02-bentuk-akar/contoh-soal-06-bentuk-akar.mp4 -f null - \
  && echo "MP4_OK"
```
