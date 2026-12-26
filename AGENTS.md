# Math Motionmaxxing Studio — Workspace Rules (`always-on`)

Aturan wajib untuk setiap pembuatan atau pembaruan video edukasi matematika di `/Users/macbookpro/Documents/project/math-motionmaxxing-studio`.

## 1. Arsitektur & Stack
- **Video Engine:** **Motionmaxxing** (`HTML/CSS/GSAP` + `runtime/motion.js` + Chrome headless `/Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/render.mjs` + FFmpeg).
- **Math Rendering:** **Offline KaTeX** lokal (nol CDN) dari folder `katex/` bersama (`../../katex/` atau `../../../katex/` relatif terhadap subfolder materi `chapters/<bab>/<nn-topik>/index.html`).
- **Narasi & Audio:** **`arboTTS`** lokal/offline (`nina` default, Apache-2.0 commercial-clean; opsional `--voice omar`), dipanggil menggunakan:
  - Python runtime: `/Users/macbookpro/Documents/project/math-video-studio/.venv/bin/python`
  - Skrip TTS: `/Users/macbookpro/.gemini/config/skills/motionmaxxing/scripts/arbotts_vo.py`
- **Seek Contract:** Semua animasi wajib menggunakan API `M.*` dari `runtime/motion.js`; dilarang memakai `setTimeout`, `Math.random`, atau CSS animations.

## 2. Isolasi Multi-Bab & Multi-Materi (Wajib)
- Setiap bab dan topik memiliki folder terpisah:
  - Source materi: `chapters/<bab>/<nn-topik>/` (`index.html`, `audio/`, `stills/`)
  - Output final: `out/<bab>/` (MP4 final, thumbnail jika ada, dan metadata `.txt` siap copy-paste)
- **Dilarang** menimpa atau menghapus aset bab/materi sebelumnya.

## 3. Gaya Visual & Konten
- **Default format:** vertikal `1080×1920` (`9:16`), `30 fps` (format `16:9` / `1920×1080` opsional bila diminta pengguna).
- **Tema:** dark-mode UI SaaS yang bersih, kontras tinggi, hierarki jelas, dengan glass cards berisi KaTeX offline dan badge warna per langkah.
- **Subtitle bar:** word-synced bottom subtitle bar (`CaptionBar` style) yang sinkron dari `vo.words.json`, dengan highlight kata kunci matematika.
- **Avatar presenter:** gunakan `assets/presenter.png` (foto transparan presenter) yang diselipkan rapi di tepi atas card dengan animasi ekspresif & indikator suara sinkron voiceover (menggantikan maskot terracotta lama).
- **Coret-coret papan tulis:** sertakan animasi SVG *hand-drawn* (lingkaran, garis bawah, panah, sparkle via `strokeDashoffset` + `M.kf`) yang sinkron dengan voiceover untuk mengarahkan fokus siswa ke bagian rumus yang sedang dibahas.
- **Larangan visual:** **Jangan** menampilkan AI chat prompt box / slash-command dock, atau label stack internal (`KaTeX`, `arboTTS`, `Motionmaxxing`) di dalam video edukasi.

## 4. Pedagogik & Gaya Bahasa
- Ikuti standar pedagogik di [.agents/skills/math-pedagogy-id/SKILL.md](.agents/skills/math-pedagogy-id/SKILL.md):
  - **Gaya bahasa teman sebaya (peer-to-peer):** santai, kekinian, dan terasa seperti teman yang lagi ngasih tahu temannya — **bukan** guru ke murid. Hindari sapaan formal/menggurui (*"adik-adik"*, *"anak-anak"*) dan frasa kaku buku paket (*"marilah kita perhatikan"*, *"diperoleh"*, *"berdasarkan sifat tersebut maka"*).
  - **Ramah `arboTTS`:** tetap tulis kata secara utuh (bukan singkatan chat seperti `bgt`/`gk`/`kyk`) agar pelafalan `nina` tetap mulus dan natural.
  - Verifikasi aljabar & kunci jawaban sebelum menyusun narasi dan visual; gaya boleh santai, tapi konsep dan langkah matematika wajib 100% benar.
  - Jika ada salah cetak pada sumber/buku, ajarkan langkah yang benar secara matematis dan beri catatan singkat.

## 5. Audio & Normalisasi
- Tulis narasi di `chapters/<bab>/<nn-topik>/audio/vo.txt` dengan ejaan fonetik bahasa Indonesia yang natural agar pelafalan `arboTTS` jelas.
- Normalisasi audio ke `-14 LUFS`, `48 kHz` stereo WAV (`*_norm.wav`) sesuai durasi video sebelum render MP4 akhir.
- **Dilarang** men-generate ulang audio hanya untuk perbaikan visual, layout, font size, atau timing animasi; perbaiki HTML lalu render ulang saja.

## 6. Quality Gate Visual & Teknis (Wajib)
Sebelum menyatakan video selesai:
1. Render PNG stills untuk tiap beat ke `chapters/<bab>/<nn-topik>/stills/` terlebih dahulu dan periksa semua gambar secara visual (cek overflow/clipping KaTeX, overlap maskot/subtitle, keterbacaan font, kebenaran rumus).
2. Render MP4 final dengan audio yang sudah dinormalisasi.
3. Verifikasi stream MP4 akhir dengan:
   - `ffprobe` (`h264`, `yuv420p`, `30/1`, `aac`, `48000` Hz, stereo)
   - `ffmpeg -v error -i <file>.mp4 -f null -`

## 7. Komunikasi
- Jawab ringkas dalam bahasa Indonesia (pertahankan istilah teknis bahasa Inggris yang umum) dan sertakan tautan file `file://` yang dapat diklik.
