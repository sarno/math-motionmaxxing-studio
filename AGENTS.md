# Math Motionmaxxing Studio — Workspace Rules (`always-on`)

Aturan wajib untuk setiap pembuatan atau pembaruan video edukasi matematika di repo `math-motionmaxxing-studio`. Repo ini dirancang **self-contained & portable** lintas laptop (macOS / Linux / Windows).

## 1. Arsitektur & Stack (Portable / Repo-Relative)
- **Video Engine default:** **HyperFrames** (`HTML/CSS/GSAP` + Chrome headless + FFmpeg), versi terkunci di `tools/hyperframes/package-lock.json`. Gunakan HyperFrames untuk semua video baru tanpa perlu diminta lagi. Remotion hanya digunakan jika pengguna secara eksplisit memintanya.
- **CLI repo:** `node scripts/hyperframes.mjs <command>`. Setup: `npm ci --prefix tools/hyperframes`; cek kesiapan: `node scripts/hyperframes.mjs doctor --json`. Butuh Node.js `>=22.19`.
- **Komposisi HyperFrames:** `index.html` sebagai root tunggal dengan `data-composition-id`, `data-width`, `data-height`, `data-fps="30"`, dan `data-duration`. Elemen bertiming memakai `.clip`, `data-start`, dan `data-duration`; audio memiliki `id`. Daftarkan paused timeline pada `window.__timelines` dan hubungkan `hf-seek` ke `M.seek(...)` untuk renderer track `M.*`.
- **Aset offline:** untuk project HyperFrames, salin aset bersama ke `assets/` lokal project melalui build script (KaTeX beserta fonts, GSAP, `motion.js`, Inter, dan presenter). Aset tetap lokal dan repo-relative; hindari CDN dan path absolut mesin.
- **Renderer lama:** `scripts/render.mjs` / `scripts/_cdp.mjs` tetap tersedia untuk materi lama dan thumbnail statis; bukan renderer default video baru. Materi lama tidak wajib dimigrasikan untuk pekerjaan yang tidak menyentuhnya.
- **Math Rendering:** **Offline KaTeX** lokal (nol CDN). Sumber bersama ada di `katex/`; build project HyperFrames menyalinnya beserta fonts ke `assets/katex/`. Path relatif lama ke folder bersama tetap didukung untuk materi lama.
- **Narasi & Audio:** Gunakan **Edge TTS** dengan `--rate=+4%` dan `--pitch=+0Hz`. Pilih suara sesuai aset yang benar-benar tampil, termasuk di intro. Sintesis membutuhkan internet.
  - `assets/presenter.png` (default) → suara perempuan **Gadis** (`id-ID-GadisNeural`), `--presenter presenter.png`.
  - `assets/presenter-azzam.png` → suara laki-laki **Ardi** (`id-ID-ArdiNeural`), `--presenter presenter-azzam.png`.
  - Python runtime: `./.venv/bin/python` (macOS/Linux) atau `.\.venv\Scripts\python.exe` (Windows), dengan dependensi dari `requirements.txt`.
  - Skrip TTS: `scripts/edge_vo.py`. Gunakan timestamp `WordBoundary` di `vo.words.json` untuk caption dan cek pelafalan bagian yang padat rumus.
- **Skill lokal repo:** `.agents/skills/math-motionmaxxing-studio/SKILL.md` dan `.agents/skills/math-pedagogy-id/SKILL.md`.
- **Seek Contract:** Semua animasi wajib menggunakan API `M.*` dari `runtime/motion.js`; dilarang memakai `setTimeout`, `Math.random`, atau CSS animations.

## 2. Isolasi Multi-Bab & Multi-Materi (Wajib)
- Setiap bab dan topik memiliki folder terpisah:
  - Source materi: `chapters/<bab>/<nn-topik>/` (`index.html`, `thumb-vertical.html`, `thumb-youtube.html`, `audio/`, `stills/`)
  - Output final: `out/<bab>/` (MP4 final, thumbnail `9:16` & `16:9`, dan metadata `.txt` siap copy-paste)
- Contoh bab aktif: `chapters/bab-02-bentuk-akar/contoh-soal-01..05/`
- **Dilarang** menimpa atau menghapus aset bab/materi sebelumnya.

## 3. Gaya Visual & Konten
- **YouTube reguler:** video materi panjang dan kompilasi menggunakan landscape `1920×1080` (`16:9`), `30 fps`. Gunakan lebar layar untuk materi. Untuk kompilasi klip portrait, pertahankan rasio klip dan gunakan panel samping untuk nomor soal, topik, atau progres. Tampilkan jawaban dan petunjuk setelah waktu berpikir selesai.
- **Video pendek / Shorts:** gunakan portrait `1080×1920` (`9:16`), `30 fps`. Buka langsung dengan hook atau soal.
- **Intro video panjang dan kompilasi:** buka dengan **Intro — Full Materi** landscape, memakai [template lokal](runtime/templates/intro-full-materi.html) yang diadaptasi dari project Ahsan. Sesuaikan judul, ringkasan, kartu topik, presenter, dan narasi dengan video. Untuk kompilasi, letakkan intro sekali di awal dan hitung ulang timestamp bab/soal dari durasi hasil render, termasuk intro dan transisi. Gunakan timestamp yang sama di metadata video dan deskripsi.
- **Tema:** dark-mode UI SaaS yang bersih, kontras tinggi, hierarki jelas, dengan **kartu opaque** (`#1C1F28`/`#12141A`, `z-index: 10`) berisi KaTeX offline dan badge warna per langkah.
- **Subtitle bar:** word-synced bottom subtitle bar (`CaptionBar` style) yang sinkron dari `vo.words.json`, dengan highlight kata kunci matematika.
- **Avatar presenter:** gunakan `assets/presenter.png` sebagai default. Jika memakai `assets/presenter-azzam.png`, pilih suara Ardi. Letakkan foto transparan (`z-index: 5`) di tepi atas kartu dan sinkronkan indikator bicara dengan narasi.
- **Coret-coret papan tulis:** sertakan animasi SVG *hand-drawn* (lingkaran, garis bawah, coret silang, panah, sparkle via `strokeDashoffset` + `M.kf`) yang sinkron dengan voiceover untuk mengarahkan fokus siswa ke bagian rumus yang sedang dibahas.
- **Larangan visual:** **Jangan** menampilkan AI chat prompt box / slash-command dock, atau label stack internal (`KaTeX`, `Edge TTS`, `HyperFrames`, `Motionmaxxing`, `Remotion`) di dalam video edukasi.

### Keterbacaan di HP (wajib untuk video baru dan revisi visual)

- Jadikan soal, rumus, atau diagram yang sedang dibahas sebagai fokus terbesar. Manfaatkan lebar kartu, ringkas judul dan badge, serta kecilkan presenter setelah pembuka agar materi mendapat ruang.
- Untuk kanvas `1080×1920`, gunakan ukuran awal **72–90 px untuk rumus utama** dan **48–60 px untuk teks soal, opsi, dan caption**. Ukur rumus dari hasil render KaTeX. Sesuaikan ukuran berdasarkan keterbacaan di HP, terutama untuk basis logaritma, pangkat, tanda minus, dan penyebut.
- Tampilkan satu perubahan rumus per beat. Usahakan hanya satu atau dua baris rumus aktif dalam satu tampilan. Pecah rumus panjang di titik yang masuk akal atau lanjutkan di beat berikutnya agar ukuran tetap nyaman. Sorot bagian yang berubah saat disebut dan beri waktu untuk membacanya.
- Untuk kuis, pertahankan soal lengkap dan semua opsi selama hitung mundur. Setelah timer selesai, pakai ruang opsi untuk memperbesar langkah penyelesaian. Pertahankan posisi caption yang konsisten dan jauhkan materi penting dari area overlay aplikasi.

## 4. Pedagogik & Gaya Bahasa
- Ikuti standar pedagogik di [.agents/skills/math-pedagogy-id/SKILL.md](.agents/skills/math-pedagogy-id/SKILL.md):
  - **Gaya bahasa teman sebaya (peer-to-peer):** santai, kekinian, dan terasa seperti teman yang lagi ngasih tahu temannya — **bukan** guru ke murid. Hindari sapaan formal/menggurui (*"adik-adik"*, *"anak-anak"*) dan frasa kaku buku paket (*"marilah kita perhatikan"*, *"diperoleh"*, *"berdasarkan sifat tersebut maka"*).
  - **Sisipkan humor ringan:** tambahkan celetukan lucu yang natural dan relate dengan anak sekolah (mis. analogi santai, bukan lebay/cringe) agar pembahasan terasa cair dan nggak ngebosenin.
  - **Ramah TTS:** tulis kata secara utuh dan gunakan kalimat pendek agar pelafalan jelas.
  - Verifikasi aljabar & kunci jawaban sebelum menyusun narasi dan visual; gaya boleh santai, tapi konsep dan langkah matematika wajib 100% benar.
  - Jika ada salah cetak pada sumber/buku, ajarkan langkah yang benar secara matematis dan beri catatan singkat.

### Format video kuis pembahasan

- **Buka segmen kuis langsung dengan soal.** Tampilkan soal dan semua opsi sejak frame pertama segmen. Ajukan satu pertanyaan singkat dengan gaya teman sebaya dan mulai hitung mundur segera setelah ajakan. Contoh narasi untuk nomor 1: “Dua persamaan, satu jawaban. Bisa cari nilai eks kali ye dalam dua belas detik?”
- **Beri waktu berpikir sesuai tingkat soal.** Pakai 12 detik sebagai titik awal dan tambah jeda untuk soal yang perlu beberapa langkah. Pertahankan soal dan opsi di layar selama hitung mundur. Untuk soal yang lebih panjang, tampilkan “Butuh waktu lagi? Pause dulu.” Mulai narasi pembahasan setelah hitung mundur selesai.
- **Tunjukkan perubahan rumus saat dijelaskan.** Munculkan satu perubahan per langkah dan sinkronkan anotasi SVG dengan narasi. Pada nomor 1, sorot 4 saat ditulis sebagai \(2^2\), lalu sorot eksponen yang dikurangkan saat \(2x-2\) muncul.
- **Akhiri dengan satu trik yang bisa dipakai lagi.** Berikan jawaban setelah langkah penyelesaiannya, lalu rangkum konsep dalam satu kalimat. Sebutkan satu jebakan khas soal bila relevan.
- **Buat tema berbeda dengan tata letak yang konsisten.** Variasikan warna aksen, bentuk kartu, dan gaya coretan. Pertahankan posisi soal, opsi, timer, dan subtitle agar siswa mudah mengikuti video berikutnya.

Untuk seri **Latihan Soal 3 Logaritma**, buat satu video per soal. Gunakan presenter `assets/presenter.png` dan Edge TTS perempuan **Gadis** (`id-ID-GadisNeural`). Gunakan lima tema untuk kelompok nomor 1–8, 9–16, 17–24, 25–32, dan 33–40. Tema gelap dengan aksen mint di `chapters/bab-03-logaritma/latihan-03-soal-01/` menjadi acuan visual kelompok pertama.

## 5. Audio & Normalisasi
- Tulis narasi di `chapters/<bab>/<nn-topik>/audio/vo.txt` dengan ejaan bahasa Indonesia yang natural. Eja variabel dan simbol sesuai cara bacanya bila perlu.
- Normalisasi audio ke `-14 LUFS`, `48 kHz` stereo WAV (`*_norm.wav`) sesuai durasi video sebelum render MP4 akhir.
- **Dilarang** men-generate ulang audio hanya untuk perbaikan visual, layout, font size, atau timing animasi; perbaiki HTML lalu render ulang saja.

## 6. Quality Gate Visual & Teknis (Wajib)
Sebelum menyatakan video selesai:
0. Jalankan `node scripts/hyperframes.mjs check chapters/<bab>/<nn-topik> --json`, selesaikan semua error, dan evaluasi warning. Gunakan `snapshot` untuk still tiap beat dan `preview` untuk memeriksa timeline. Untuk materi panjang, render per beat/segmen dengan HyperFrames bila diperlukan, lalu gabungkan berdasarkan jumlah frame aktual dan pasang audio normalisasi sekali pada hasil akhir.
1. Render PNG stills untuk tiap beat & kedua thumbnail terlebih dahulu dan periksa semua gambar secara visual (cek overflow/clipping KaTeX, posisi coret-coret SVG, overlap presenter/subtitle, keterbacaan font, kebenaran rumus, ukuran thumbnail `< 2 MB`).
   - Untuk video vertikal, periksa juga still setiap beat pada lebar **360 px**, tanpa zoom, sebelum render MP4. Soal, opsi, caption, dan simbol kecil pada rumus harus langsung terbaca saat tampil. Jika ada yang sulit dibaca, perbaiki ukuran atau tata letak dan ulangi pemeriksaan.
   - Untuk landscape, cek pada preview layar HP dalam orientasi landscape. Periksa judul dan kartu intro, keterbacaan rumus dan caption, serta panel samping jika memakai klip portrait. Cocokkan timestamp dengan awal segmen pada hasil akhir.
   - Untuk video kuis, periksa keterbacaan soal dan opsi pada ukuran layar HP, tampilnya hitung mundur sampai akhir, dan sinkronisasi sorotan rumus dengan narasi. Pastikan jawaban dan pembahasan muncul setelah waktu berpikir habis.
2. Render MP4 final dengan audio yang sudah dinormalisasi.
3. Verifikasi stream MP4 akhir dengan:
   - `ffprobe` (dimensi sesuai format, `h264`, `yuv420p`, `30/1`, `aac`, `48000` Hz, stereo)
   - `ffmpeg -v error -i <file>.mp4 -f null -`

## 7. Komunikasi
- Jawab ringkas dalam bahasa Indonesia (pertahankan istilah teknis bahasa Inggris yang umum) dan sertakan tautan file `file://` yang dapat diklik.

## 8. SEO YouTube untuk Persiapan Ujian
- Untuk setiap video baru, simpan metadata siap salin di `out/<bab>/<nn-topik>.txt`. Untuk seri pembahasan soal SMA, termasuk Bab 4 Persamaan Garis dan Latihan Soal 3 Logaritma, arahkan metadata ke pencarian **TKA Matematika SMA**, **UTBK-SNBT**, dan **ujian sekolah SMA**.
- Tulis tiga opsi judul berbeda, maksimal 100 karakter per judul. Awali dari topik, tugas, atau ciri yang dicari siswa, seperti “Gradien Garis Lurus dari Sudut” atau “Cari Koordinat dari Gradien Dua Titik”. Untuk contoh soal SMA, taruh opsi TKA Matematika SMA paling atas, lalu sediakan opsi untuk UTBK-SNBT dan ujian sekolah SMA. Pilih satu konteks ujian per judul.
- Dalam dua kalimat pembuka deskripsi, sebutkan keterampilan spesifik dan ketiga konteks ujian secara natural. Kaitkan latihan UTBK-SNBT dengan kemampuan yang benar-benar dipakai, misalnya membaca grafik untuk Penalaran Matematika atau manipulasi aljabar untuk Pengetahuan Kuantitatif. Cek nama dan cakupan ujian di sumber resmi jika membuat klaim spesifik.
- Bedakan judul dan pembuka setiap soal berdasarkan isi video. Simpan hasil akhir dan pilihan benar untuk pembahasan di video, termasuk saat mencatat salah cetak buku. Cantumkan sumber dan nomor soal setelah ringkasan, gunakan tag serta hashtag secukupnya, dan beri label latihan atau bekal. Cantumkan tahun hanya bila video membahas edisi ujian tersebut.
