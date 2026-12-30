# Math Motionmaxxing Studio

Project portable untuk produksi video pembelajaran matematika berbahasa Indonesia berbasis **Motionmaxxing** (`HTML/CSS/GSAP` + Chrome headless + FFmpeg), **KaTeX offline**, dan **Edge TTS**.

Semua skrip render, TTS, runtime, KaTeX, aset presenter, aturan workspace, dan skill produksi sudah terbundel di dalam repo ini — siap dilanjutkan di laptop mana pun.

## Struktur Direktori

```text
math-motionmaxxing-studio/
├── AGENTS.md                                       # Aturan produksi workspace
├── README.md
├── requirements.txt                                # Dependensi Python untuk voiceover
├── .agents/skills/
│   ├── math-motionmaxxing-studio/SKILL.md          # SOP produksi portable
│   └── math-pedagogy-id/SKILL.md                   # Standar pedagogik & gaya teman sebaya + humor ringan
├── scripts/
│   ├── render.mjs                                  # Renderer HTML -> MP4 / PNG stills
│   ├── _cdp.mjs                                    # Helper Chrome DevTools (macOS / Linux / Windows)
│   ├── edge_vo.py                                  # Generator voiceover Edge TTS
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

# Buat virtual environment untuk skrip voiceover
python3.12 -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> Sintesis Edge TTS membutuhkan internet. Folder `out/` diabaikan Git. Simpan hasil MP4 dan thumbnail final di penyimpanan bersama bila perlu diakses antar perangkat.

Setelah setup selesai, **buka folder `math-motionmaxxing-studio` langsung di Antigravity** (lakukan `git pull` sebelum mulai dan `git push` setiap selesai menambah soal).

---

## Format Video

| Publikasi | Ukuran | Pembuka |
| --- | --- | --- |
| YouTube reguler dan kompilasi | Landscape 1920 × 1080, 30 fps | Intro — Full Materi |
| Video pendek / Shorts | Portrait 1080 × 1920, 30 fps | Langsung ke hook atau soal |

Gunakan [template intro landscape](runtime/templates/intro-full-materi.html) sebagai acuan. Salin menjadi `intro.html` di folder materi, sesuaikan path aset, isi, narasi, dan durasi. Untuk kompilasi klip portrait, tampilkan klip dengan rasio aslinya dan manfaatkan panel samping untuk konteks. Hitung timestamp bab atau soal dari hasil render final dengan intro di `00:00`. Lihat [aturan produksi](AGENTS.md) untuk pengecekan di layar HP.

## Alur Produksi Shorts (Contoh: `chapters/bab-02-bentuk-akar/contoh-soal-06`)

### 1. Generate Voiceover

Edge TTS memakai Gadis untuk `assets/presenter.png` secara default. Jika video memakai `assets/presenter-azzam.png`, gunakan `--presenter presenter-azzam.png` untuk memilih Ardi.

```bash
.venv/bin/python scripts/edge_vo.py \
  --script chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.txt \
  --out chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.mp3 \
  --presenter presenter.png --rate=+4% --pitch=+0Hz --pause 0.45
```

### 2. Normalisasi Audio (`-14 LUFS`, `48 kHz` Stereo WAV)

Ganti `<DURATION>` dengan total durasi video dalam detik (dari `vo.lines.json` + hold ~`1.0s`):

```bash
ffmpeg -y -hide_banner -loglevel error \
  -i chapters/bab-02-bentuk-akar/contoh-soal-06/audio/vo.mp3 \
  -af "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad" \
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
