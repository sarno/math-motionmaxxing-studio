# Math Motionmaxxing Studio

Project portable untuk produksi video pembelajaran matematika berbahasa Indonesia berbasis **HyperFrames** (`HTML/CSS/GSAP` + Chrome headless + FFmpeg), **KaTeX offline**, dan **Edge TTS**.

HyperFrames adalah stack default untuk semua video baru. Remotion digunakan hanya jika diminta eksplisit. Animasi memakai `M.*` dari runtime lokal dengan bridge `hf-seek`; narasi menggunakan Edge TTS dan matematika dirender dengan KaTeX offline.

Materi [Bentuk Umum dan Akar Persamaan Kuadrat](chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar/README.md)
memakai HyperFrames lokal versi 0.10.85. Setup renderer dan command produksi
tersedia di [tools/hyperframes](tools/hyperframes/README.md).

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
│   ├── hyperframes.mjs                             # CLI renderer default, versi terkunci
│   ├── render.mjs                                  # Kompatibilitas materi lama / thumbnail statis
│   ├── _cdp.mjs                                    # Helper Chrome DevTools (macOS / Linux / Windows)
│   ├── edge_vo.py                                  # Generator voiceover Edge TTS
│   └── arbotts_vo.py                               # Generator voiceover arboTTS lokal
├── tools/hyperframes/                              # package.json + lockfile renderer default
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
- **Node.js** `>=22.19`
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

# Renderer default
npm ci --prefix tools/hyperframes
node scripts/hyperframes.mjs doctor --json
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

## Alur Produksi HyperFrames

1. Buat source di `chapters/<bab>/<nn-topik>/` dan output di `out/<bab>/`.
2. Verifikasi matematika dan susun narasi mengikuti skill lokal. Gunakan Edge TTS
   Gadis untuk `presenter.png`, atau Ardi untuk `presenter-azzam.png`, dengan
   rate `+4%` dan pitch `+0Hz`. Simpan WordBoundary untuk caption sinkron.
3. Normalisasi narasi ke −14 LUFS, WAV 48 kHz stereo, sesuai durasi video.
4. Bangun root `index.html` HyperFrames dengan dimensi, `data-fps="30"`, dan
   `data-duration`. Setiap timed clip memakai `.clip`, `data-start`, dan
   `data-duration`; audio memiliki `id` dan mengacu ke `audio/vo_norm.wav`.
   Build script menyalin KaTeX, fonts, GSAP, runtime M.*, dan presenter dari aset
   bersama ke `assets/` lokal project. Hubungkan `hf-seek` ke `M.seek(...)`.
5. Jalankan check, render still tiap beat, dan periksa juga pada ukuran HP.

```bash
node scripts/hyperframes.mjs check chapters/<bab>/<nn-topik> --json
node scripts/hyperframes.mjs snapshot chapters/<bab>/<nn-topik> --at <t1,t2,t3> --no-end --output chapters/<bab>/<nn-topik>/stills
node scripts/hyperframes.mjs preview chapters/<bab>/<nn-topik> --background --no-open
```

Selesaikan semua error dan evaluasi warning sebelum render MP4. Kedua thumbnail
juga harus diperiksa dan berukuran <2 MB. Renderer lama `scripts/render.mjs`
tersedia untuk thumbnail statis dan materi lama; jangan membuat root komposisi
HyperFrames tambahan hanya untuk thumbnail di folder project yang sama.

```bash
node scripts/hyperframes.mjs render chapters/<bab>/<nn-topik> --fps 30 --quality delivery --crf 18 -o out/<bab>/<nn-topik>.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,pix_fmt,r_frame_rate,sample_rate,channels -of compact out/<bab>/<nn-topik>.mp4
ffmpeg -v error -i out/<bab>/<nn-topik>.mp4 -f null -
```

Verifikasi H.264, yuv420p, 30/1 fps, AAC, 48 kHz stereo, dimensi sesuai format,
dan decode tanpa error. Simpan metadata YouTube siap salin beserta timestamp.
Untuk revisi visual, pakai kembali audio yang sudah tersedia.

Untuk video panjang, render per beat/segmen dengan HyperFrames lalu gabungkan
menggunakan durasi eksplisit `jumlah_frame / fps`. Pasang audio normalisasi
sekali pada hasil gabungan dan cocokkan timestamp chapter dengan hasil final.
Contoh lengkap yang sudah diproduksi:

```powershell
.venv/Scripts/python.exe scripts/build_bab05_full.py
.venv/Scripts/python.exe scripts/render_bab05_full.py --jobs 4
.venv/Scripts/python.exe scripts/verify_bab05_full.py
```

Pada macOS/Linux, gunakan `.venv/bin/python`. Detail TTS, normalisasi, caption,
serta QA ada di [skill produksi](.agents/skills/math-motionmaxxing-studio/SKILL.md).
