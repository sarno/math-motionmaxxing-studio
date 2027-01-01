---
name: math-motionmaxxing-studio
description: >-
  Workflow produksi default (self-contained & portable) untuk membuat video
  matematika landscape untuk YouTube reguler dan portrait untuk Shorts berbahasa
  Indonesia menggunakan HyperFrames (HTML/CSS/GSAP + Chrome headless + FFmpeg),
  Edge TTS dengan suara sesuai aset presenter, dan offline KaTeX.
---

# Math Motionmaxxing Studio — Portable Production SOP

Gunakan workflow ini dari root repo `math-motionmaxxing-studio` agar tetap **100% portable** di laptop mana pun (macOS / Linux / Windows).

## Aset & Skrip Lokal Repo
- **Renderer default:** HyperFrames, versi terkunci di `tools/hyperframes/package-lock.json`. Semua video baru menggunakan HyperFrames; Remotion hanya jika diminta eksplisit.
- **Setup:** Node.js >=22.19; `npm ci --prefix tools/hyperframes`. CLI: `node scripts/hyperframes.mjs <command>`. Jalankan `doctor --json` sebelum produksi.
- **Renderer lama:** `scripts/render.mjs` / `_cdp.mjs` untuk kompatibilitas materi lama dan thumbnail statis.
- **TTS:** `scripts/edge_vo.py`, laju `+4%`, dan pitch `+0Hz`. Pilih `--presenter presenter.png` untuk Gadis atau `--presenter presenter-azzam.png` untuk Ardi. Sintesis membutuhkan internet.
- **Python runtime:** `.venv/bin/python` (macOS/Linux) atau `.venv\Scripts\python.exe` (Windows), dengan dependensi dari `requirements.txt`.
- **Runtime animasi:** `runtime/` (`fonts.css`, `motion.js`, `vendor/gsap.min.js`).
- **Offline KaTeX:** `katex/` (`katex.min.css`, `katex.min.js`, `fonts/`).
- **Avatar presenter:** `assets/presenter.png` sebagai default, atau `assets/presenter-azzam.png` untuk Azzam. Sinkronkan gerak dengan suara yang sesuai.
- **Pedagogik & gaya bahasa:** `.agents/skills/math-pedagogy-id/SKILL.md`.

## Step 1: Verifikasi Matematika Terlebih Dahulu
1. Transkripsi soal, informasi yang diketahui, ekspresi, dan opsi A–E secara akurat.
2. Selesaikan langkah demi langkah dan cocokkan dengan kunci jawaban.
3. Jika ada typo pada kunci/solusi buku, ajarkan langkah yang benar secara matematis dan catat koreksi singkatnya.

## Step 2: Siapkan Folder Pelajaran
- Source: `chapters/<bab>/<nn-topik>/` (`audio/`, `stills/`, `index.html`, `thumb-vertical.html`, `thumb-youtube.html`)
- Output: `out/<bab>/` (`<nn-topik>.mp4`, `thumbnail-<nn-topik>-vertical.png`, `thumbnail-<nn-topik>-youtube.png`, `<nn-topik>.txt`)
- Build script menyalin aset bersama `runtime/`, `katex/`, dan presenter ke `assets/` lokal project HyperFrames, termasuk seluruh font. Gunakan path lokal `assets/...` tanpa CDN atau path absolut mesin.
- Satu root `index.html` dengan `data-composition-id`, `data-width`, `data-height`, `data-fps="30"`, dan `data-duration`. Thumbnail statis tidak menjadi root komposisi tambahan.
- Timed clip memakai `.clip`, `data-start`, dan `data-duration`; setiap audio memiliki `id`. Audio narasi mengacu ke `audio/vo_norm.wav`.

## Step 3: Generate Voiceover Indonesia
1. Tulis `audio/vo.txt` dengan satu baris per beat. Gunakan kalimat pendek bergaya teman sebaya, humor ringan, kata utuh, dan ejaan fonetik variabel bila perlu (`"aa"` untuk `a`, `"be"` untuk `b`, `"eks"` untuk `x`).
2. Jalankan TTS:
   ```bash
   .venv/bin/python scripts/edge_vo.py \
     --script chapters/<bab>/<nn-topik>/audio/vo.txt \
     --out chapters/<bab>/<nn-topik>/audio/vo.mp3 \
     --presenter presenter.png --rate=+4% --pitch=+0Hz --pause 0.45
   ```
3. Cek pelafalan sampel dan pastikan `vo.words.json` berisi timestamp `WordBoundary` (`est: false`). Hitung cut beat dari `vo.lines.json`, durasi total dengan hold penutup sekitar satu detik, dan `CAPTION_CHUNKS` per baris dari timestamp kata. Jika menambah jeda tebak, geser timestamp baris dan kata setelah jeda dengan durasi yang sama.
4. Normalisasi audio ke `-14 LUFS`, `48 kHz` stereo WAV:
   ```bash
   ffmpeg -y -hide_banner -loglevel error \
     -i chapters/<bab>/<nn-topik>/audio/vo.mp3 \
     -af "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.0:LRA=7,aformat=sample_rates=48000,apad" \
     -t <DURATION> chapters/<bab>/<nn-topik>/audio/vo_norm.wav
   ```

## Step 4: Bangun HTML Video & Thumbnail
- Atur dimensi komposisi HTML `1920×1080` (YouTube reguler dan kompilasi) atau `1080×1920` (Shorts), keduanya `30 fps`. Gunakan dark-mode UI SaaS, kartu opaque, dan presenter dari `assets/presenter.png`.
- Untuk YouTube reguler dan kompilasi, salin [template Intro — Full Materi](../../../runtime/templates/intro-full-materi.html) menjadi `intro.html` di folder materi. Perbarui path aset relatif, isi kartu, narasi, dan `data-duration` sesuai audio intro. Untuk materi landscape, buat tata letak langsung dalam komposisi 16:9. Saat menggabungkan klip portrait, gunakan panel samping seperti pada kompilasi Ahsan dan cek keterbacaan klip setelah diperkecil. Buka Shorts langsung dengan hook atau soal.
- Ikuti bagian *Keterbacaan di HP* di [AGENTS.md](../../../AGENTS.md). Utamakan soal dan langkah aktif dalam hierarki visual. Saat kuis, tampilkan soal beserta semua opsi selama hitung mundur, lalu pakai ruang opsi untuk menampilkan pembahasan dengan rumus lebih besar. Ringkas judul dan kecilkan presenter saat pembahasan.
- **Coret-coret papan tulis SVG** (`strokeDashoffset` + `M.kf`), diukur via `getBoundingClientRect()` **setelah** `katex.render(...)` dan **sebelum** `M.show(...)` / `M.enter(...)`. Gunakan `displayMode: false` untuk baris rumus yang dilingkari agar oval pas membungkus teks.
- **Seek contract:** semua animasi memakai `M.*`; daftarkan paused timeline `M.tl` di `window.__timelines`, lalu teruskan event `hf-seek` ke `M.seek(e.detail.time)`. Jangan memakai timer, randomness tak berseed, atau CSS animations.
- **CaptionBar** bawah sinkron kata dengan highlight kuning (`#FACC15`) + progress bar tipis.
- Sertakan `anti-trap tip pill` (Beat 4) dan `TRIK KILAT` (Beat 5). **Jangan** menampilkan AI chat prompt box atau label stack internal (`KaTeX`, `Edge TTS`, `HyperFrames`, `Motionmaxxing`, `Remotion`).
- Buat `thumb-vertical.html` (`1080×1920`) dan `thumb-youtube.html` (`1280×720`) dengan `margin-top: 112px` pada `.card-wrap` thumbnail vertikal agar kepala presenter tidak menabrak headline.

## Step 5: Visual QA (Stills & Thumbnails Sebelum Full MP4)
```bash
node scripts/hyperframes.mjs check chapters/<bab>/<nn-topik> --json
node scripts/hyperframes.mjs snapshot chapters/<bab>/<nn-topik> --at <t1,t2,t3,t4,t5> --no-end --output chapters/<bab>/<nn-topik>/stills
node scripts/render.mjs chapters/<bab>/<nn-topik>/thumb-vertical.html --width 1080 --height 1920 --still 0 chapters/<bab>/<nn-topik>/stills_tv
node scripts/render.mjs chapters/<bab>/<nn-topik>/thumb-youtube.html --width 1280 --height 720 --still 0 chapters/<bab>/<nn-topik>/stills_ty
```
Untuk thumbnail statis tanpa root komposisi, berikan `--width 1080 --height 1920` (vertikal) atau `--width 1280 --height 720` (YouTube) pada renderer lama. Selesaikan semua error `check` dan evaluasi warning.

Periksa **semua** PNG: tidak ada KaTeX overflow/clipping, coret-coret tidak memotong angka/operator, tidak ada overlap presenter/caption, ukuran thumbnail `< 2 MB`. Pakai kembali audio untuk revisi visual.

Untuk video vertikal, lihat juga still tiap beat pada lebar **360 px** tanpa zoom. Periksa keterbacaan soal, opsi, caption, basis logaritma, pangkat, tanda minus, dan penyebut. Jika ada yang sulit dibaca, sesuaikan tata letak atau pecah rumus ke beat berikutnya, lalu render ulang still sebelum membuat MP4.

Untuk video landscape, cek intro dan pembahasan dalam preview HP yang diputar landscape. Periksa klip portrait di dalam layout kompilasi, termasuk caption, pangkat, basis, serta waktu tampilnya jawaban.

## Step 6: Render Full MP4, Verifikasi & Metadata
```bash
node scripts/hyperframes.mjs render chapters/<bab>/<nn-topik> \
  --fps 30 --quality delivery --crf 18 \
  -o out/<bab>/<nn-topik>.mp4

ffprobe -v error \
  -show_entries format=duration,size,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels \
  -of compact out/<bab>/<nn-topik>.mp4 \
  && ffmpeg -v error -i out/<bab>/<nn-topik>.mp4 -f null - \
  && echo "MP4_OK"
```
Untuk video panjang, HyperFrames boleh merender per beat/segmen, lalu FFmpeg menggabungkannya pada batas frame tepat. Gunakan durasi `jumlah_frame / fps` eksplisit saat concat, pasang audio normalisasi sekali, dan cocokkan chapter dengan hasil akhir. Acuan produksi: `scripts/build_bab05_full.py`, `scripts/render_bab05_full.py`, dan `scripts/verify_bab05_full.py`. Revisi visual menggunakan audio yang sudah tersedia.

Tulis `out/<bab>/<nn-topik>.txt` berisi: 3 opsi judul YouTube/Shorts (`≤ 100` karakter, tanpa `<`/`>`), deskripsi lengkap YouTube, tag/keyword, caption TikTok/Reels, dan daftar file aset.

- Untuk kompilasi, buka dengan `00:00 Intro — Full Materi`. Hitung posisi segmen berikutnya dari jumlah frame hasil render, termasuk intro dan seluruh transisi. Verifikasi timestamp bab/soal di deskripsi dan chapter MP4 terhadap awal segmen pada MP4 final.
- Ikuti bagian *SEO YouTube untuk Persiapan Ujian* di [AGENTS.md](../../../AGENTS.md#8-seo-youtube-untuk-persiapan-ujian). Untuk contoh soal SMA, tulis tiga opsi judul dengan topik atau tindakan spesifik di awal. Urutkan opsi untuk TKA Matematika SMA, UTBK-SNBT, lalu ujian sekolah SMA. Contoh judul “Gradien Garis Lurus dari Sudut | Latihan TKA Matematika SMA”. [Panduan deskripsi YouTube](https://support.google.com/youtube/answer/12948449?hl=id)
- Buat dua kalimat pembuka yang sesuai isi tiap video. Gunakan kalimat pertama untuk keterampilan yang dilatih, TKA Matematika SMA, dan ujian sekolah SMA. Gunakan kalimat kedua untuk kaitannya dengan UTBK-SNBT, misalnya membaca grafik untuk Penalaran Matematika. [Kerangka TKA](https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/) · [Informasi UTBK-SNBT](https://www.snpmb.id/utbk-snbt/informasi-umum)
- Sebutkan sumber dan nomor soal setelah ringkasan. Labeli soal buku sebagai latihan atau bekal. Jika mencatat salah cetak, arahkan penonton ke pembahasan untuk melihat hasilnya. Sebelum menyimpan metadata, cek panjang judul, kecocokan dengan isi video, pembuka yang berbeda antarsoal, dan apakah ada jawaban yang terungkap.
