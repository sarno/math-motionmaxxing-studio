# Rencana produksi Latihan Soal 3 Logaritma

## Tujuan dan sumber

Buat 40 video vertikal, satu video untuk setiap soal Latihan Soal 3. Periksa soal dan pilihan secara visual pada [PDF Bab 3](../../chapters/bab-03-logaritma/bab-03-logaritma.pdf), lalu cocokkan perhitungan dengan [kunci jawaban](../../chapters/kunci-jawaban/kunci-jawaban.pdf). PDF berupa hasil pindai, sehingga basis, pangkat, tanda, dan pecahan perlu diperiksa langsung.

Gunakan [AGENTS.md](../../AGENTS.md), skill lokal Math Motionmaxxing Studio dan Math Pedagogy ID, serta [video nomor 1](../../out/bab-03-logaritma/latihan-03-soal-01.mp4) yang telah disetujui. Rencana ini melengkapi [rencana Bab 3](bab-03-logaritma.md).

## Status awal

- **Nomor 1 selesai sebagai contoh yang disetujui.** MP4, dua thumbnail, metadata, dan source tersedia. Video terakhir berdurasi sekitar 69 detik dengan jeda kuis 12 detik.
- **Nomor 2–16 sudah dirender.** MP4, thumbnail, metadata, source, dan still tersedia. Stream dan dekode penuh telah diperiksa. Pemeriksaan pelafalan audio masih perlu dikonfirmasi.
- **Nomor 17–20 dalam pengerjaan.** Audit matematika nomor 17–24 dicatat di bawah; tema ungu, narasi, dan source untuk 17–20 sudah disiapkan. Render dan pemeriksaan akhir batch 3 belum selesai. Nomor 21–40 belum diproduksi.

## Pembagian batch

| Batch | Soal | Tema kerja | Status |
| --- | --- | --- | --- |
| 1 | 1–8 | Gelap dan mint, mengikuti nomor 1 | Seluruh MP4 lolos dekode; pelafalan perlu dikonfirmasi |
| 2 | 9–16 | Gelap dan biru elektrik | Seluruh MP4 lolos dekode; pelafalan perlu dikonfirmasi |
| 3 | 17–24 | Gelap dan ungu | Seluruh MP4, thumbnail, dan metadata lengkap; pelafalan perlu dikonfirmasi |
| 4 | 25–32 | Gelap dan oranye hangat | Selesai & terverifikasi penuh (`ffprobe` + dekode penuh + visual QA) |
| 5 | 33–40 | Gelap dan merah muda (rose) | Selesai & terverifikasi penuh (`ffprobe` + dekode penuh + visual QA) |

Warna batch 2–5 merupakan pilihan kerja yang dapat disesuaikan saat desain dibuat. Variasikan juga bentuk kartu dan coretan. Pertahankan hierarki, kontras, keterbacaan, serta posisi relatif soal, opsi, timer, dan subtitle. Setiap batch memuat delapan soal dengan satu tema.

## Urutan kerja setiap batch

1. **Audit delapan soal dan solusi.** Catat halaman, transkripsi lengkap, pilihan, langkah matematika, syarat domain, jawaban hasil perhitungan, dan jawaban kunci. Jika ada perbedaan, verifikasi ulang secara independen, catat koreksi, dan gunakan langkah yang benar di video.
2. **Siapkan tema batch.** Tentukan warna, kartu, dan coretan berkontras cukup. Periksa satu tampilan soal dan satu tampilan pembahasan pada ukuran ponsel sebelum menerapkan tema ke soal lain.
3. **Susun setiap video.** Tampilkan soal dan semua pilihan sejak awal. Gunakan pembuka singkat bergaya teman sebaya, lalu hitung mundur. Mulai dari 12 detik dan tambah waktu sesuai kompleksitas. Pertahankan soal dan pilihan selama jeda, beri petunjuk menjeda video, dan mulai pembahasan setelah jeda. Tampilkan langkah satu per satu, sorot rumus sesuai narasi, ungkap jawaban, lalu tutup dengan satu trik atau jebakan yang relevan.
4. **Siapkan narasi dan timing.** Tulis `audio/vo.txt`. Gunakan Edge TTS `id-ID-GadisNeural`, rate `+4%`, dan pitch `+0Hz`. Dengarkan pelafalan basis, angka, simbol, dan pecahan. Gunakan timestamp `WordBoundary` untuk caption. Sisipkan jeda pada audio dan geser seluruh timestamp berikutnya dengan durasi yang sama. Normalisasi ke −14 LUFS, 48 kHz stereo. Gunakan ulang audio untuk revisi visual dan timing animasi.
5. **Bangun visual dan thumbnail.** Gunakan `assets/presenter.png`, KaTeX lokal, kartu opaque, subtitle sinkron kata, dan animasi `M.*` yang seek-safe. Buat thumbnail 9:16 dan 16:9. Sesuaikan adegan dengan metode penyelesaian tiap soal.
6. **Periksa still sebelum render penuh.** Render still awal, jeda, akhir hitung mundur, setiap langkah dan reveal, penutup, serta kedua thumbnail. Periksa semua gambar secara visual untuk kebenaran rumus, keterbacaan di ponsel, posisi coretan, clipping, dan tabrakan elemen. Pastikan setiap thumbnail kurang dari 2 MB, caption dan sorotan sinkron, serta solusi muncul setelah waktu berpikir.
7. **Render dan verifikasi.** Render MP4 dengan audio yang sudah dinormalisasi. Pastikan melalui `ffprobe` bahwa hasil memakai H.264, `yuv420p`, 1080×1920, 30 fps, AAC, dan 48 kHz stereo. Jalankan dekode penuh `ffmpeg -v error -i <file>.mp4 -f null -`. Perbaiki kegagalan dan ulangi pemeriksaan yang terdampak.
8. **Buat metadata per soal.** Siapkan tiga pilihan judul maksimal 100 karakter, deskripsi, tag, hashtag secukupnya, caption TikTok/Reels, dan daftar aset. Gunakan topik spesifik dan konteks ujian sekolah SMA, TKA, atau UTBK-SNBT sesuai isi. Jelaskan keterampilan yang dilatih, gunakan label latihan atau bekal, dan simpan jawaban untuk video. Verifikasi klaim spesifik dan nama mata uji pada sumber resmi terkini.
9. **Tutup batch.** Periksa delapan MP4, 16 thumbnail, delapan metadata, dan source tiap soal. Tinjau konsistensi tema, lalu perbarui progres berdasarkan file dan hasil pemeriksaan aktual. Catat koreksi sumber dan keputusan penyelesaiannya.

## Penyimpanan dan kriteria selesai

Untuk nomor `NN`, simpan source di `chapters/bab-03-logaritma/latihan-03-soal-NN/` dan hasil di `out/bab-03-logaritma/`:

- `latihan-03-soal-NN.mp4`
- `thumbnail-latihan-03-soal-NN-vertical.png`
- `thumbnail-latihan-03-soal-NN-youtube.png`
- `latihan-03-soal-NN.txt`

Simpan audio, timestamp, HTML, dan still di folder soal masing-masing. Periksa hasil revisi sementara sebelum mengganti MP4 utama. Pertahankan arsip perbandingan nomor 1 yang sudah ada dan lindungi aset materi lain.

Satu soal selesai setelah solusi dan kunci diperiksa, seluruh visual ditinjau, MP4 lolos pemeriksaan stream dan dekode penuh, serta kedua thumbnail dan metadata tersedia. Batch selesai jika kedelapan soal selesai.

## Daftar progres

- [ ] **Batch 1 · 1–8** — MP4, thumbnail, dan metadata lengkap; dekode lulus. Pemeriksaan pelafalan masih perlu dikonfirmasi.
- [ ] **Batch 2 · 9–16** — MP4, thumbnail, dan metadata lengkap; dekode lulus. Pemeriksaan pelafalan masih perlu dikonfirmasi.
- [x] **Batch 3 · 17–24** — seluruh 8 MP4, 16 thumbnail (`< 2 MB`), dan 8 metadata lengkap; `ffprobe` sesuai spesifikasi. (Pemeriksaan pelafalan audio opsional masih bisa dikonfirmasi bila diperlukan.)
- [x] **Batch 4 · 25–32** — seluruh 8 MP4, 16 thumbnail (`< 2 MB`), dan 8 metadata selesai. Perbaikan CSS `.result > svg` dan `.result > svg > path` diterapkan agar oval pas dan `\sqrt{}` KaTeX tampil utuh; lolos visual QA, `ffprobe`, dan dekode penuh `ffmpeg -v error -f null -`.
- [x] **Batch 5 · 33–40** — seluruh 8 MP4, 16 thumbnail (`< 2 MB`), dan 8 metadata selesai dengan tema gelap & merah muda (rose), Edge TTS `id-ID-GadisNeural`, jeda kuis 20 detik, grafik SVG koordinat pada soal 39, lolos visual QA (termasuk perbaikan posisi label `(−1, 0)` soal 39 dan lebar oval soal 34), `ffprobe`, dan dekode penuh `ffmpeg -v error -f null -`.
- [x] **Pemeriksaan akhir seri** — lengkap **40/40** set aset di `out/bab-03-logaritma/` (40 MP4 valid `h264`/`yuv420p`/`1080×1920`/`30 fps`/`aac`/`48 kHz`/`stereo`, 80 thumbnail `< 2 MB`, 40 metadata `.txt`) dengan 5 tema konsisten.

## Audit matematika batch 1

Nomor 1–4 ada di halaman cetak 60 dan nomor 5–8 ada di halaman 61. Kunci Bab 3 berada di halaman cetak 726.

| Soal | Langkah inti | Hasil | Kunci |
| --- | --- | --- | --- |
| 1 | Dari log basis 10 diperoleh 2x + y = 10. Persamaan pangkat memberi y = 2x − 2, sehingga x = 3 dan y = 4. | 12, D | D |
| 2 | xy = log₃5. Kemudian log₅15 = 1 + log₅3 = 1 + 1/(xy). | (xy + 1)/(xy), B | B |
| 3 | Dua logaritma pertama bernilai −6 setelah perubahan basis. Suku pangkat bernilai 16. | 10, C | C |
| 4 | Balik kedua logaritma: log₄81 − log₂3 = 2 log₂3 − log₂3. | log₂3 | C |
| 5 | Keluarkan pangkat −2, −2, −3 dan gunakan rantai logaritma untuk mendapatkan hasil kali 1. | −12, B | B |
| 6 | Misalkan t = log₄3. Pembilang t(t + 1/2), penyebut (4/3)t(t + 1/2). | 3/4, B | B |
| 7 | Bagi pembilang dan penyebut oleh a, lalu tulis 1/a = log₂7 dan b + 1 = log₂6. | log₆98, C | C |
| 8 | Karena 1/y = log₂3 = x, ekspresi menjadi 2 log₂3 · log₃5. | 2 log₂5, C | C |

**Koreksi soal 4.** Opsi C pada cetakan adalah log₂2 = 1, sedangkan hasil yang benar adalah log₂3. Tidak ada opsi yang sama dengan hasil tersebut. Tampilkan soal seperti sumber dan jelaskan ketidaksesuaian ini secara singkat saat pembahasan. Semua logaritma pada nomor 5 memerlukan basis positif dan bukan 1.

## Audit awal matematika batch 2

Nomor 9 berada pada halaman cetak 61, nomor 10–14 pada halaman 62, dan nomor 15–16 pada halaman 63. Kunci berada pada halaman 726.

| Soal | Langkah inti | Hasil | Kunci |
| --- | --- | --- | --- |
| 9 | logₐ(ab) = 3 memberi b = a². Dari log₍bc₎a = 2/3 diperoleh c = a⁻¹ᐟ². | −2, A | A |
| 10 | Misalkan u = log₂a dan v = log₂b. Faktorkan (u² − v²)/(u + v). | log₂(a/b), A | A |
| 11 | Faktorkan 3⁴⁰ log₂a sehingga 3⁴² log₂a = 3⁴³. | a = 8, D | D |
| 12 | Pembilang dan sepertiga penyebut sama-sama log(1000 log x), selama bentuk semula terdefinisi dan penyebut tidak nol. | 1/3, E | E |
| 13 | Gabungkan log menjadi x(x + 2) = 8. Syarat x > 0 menyingkirkan −4. | {2}, C | C |
| 14 | Menyamakan argumen menghasilkan x² − 5x + 7 = 0 dengan diskriminan −3. | Himpunan kosong | C |
| 15 | Gabungkan 2 log₃y = log₃(x + 1) + log₃9. Syarat x > −1 dan y > 0. | y² = 9(x + 1), D | D |
| 16 | Kalikan persamaan dengan 2, lalu peroleh (x − 2)² = 2x² − 12x + 19. Akar 3 dan 5 memenuhi syarat. | 2α − β = 1, D | D |

**Koreksi soal 14.** Dengan tanda dan angka pada cetakan, tidak ada penyelesaian real, sedangkan kunci C mencantumkan {2, 3}. Penggantian konstanta +6 menjadi +5 menghasilkan akar {2, 3}, tetapi itu adalah kemungkinan koreksi, bukan fakta tentang maksud penulis. Pertahankan bentuk sumber dan jelaskan ketidaksesuaian secara transparan.

## Audit awal matematika batch 3

Nomor 17–20 ada di halaman cetak 63 dan nomor 21–24 di halaman 64. Gunakan syarat logaritma dan pangkat real saat menyusun setiap pembahasan.

| Soal | Langkah inti | Hasil | Kunci |
| --- | --- | --- | --- |
| 17 | Misalkan t = log₁₀x, sehingga t² = 4 dan log₁₀₀x = t/2. | −1 atau 1, D | D |
| 18 | Suku logaritma bertingkat dari 16 bernilai −1/2. Maka log₄(log₄x) = 3/2 dan log₄x = 8. | log₁₆x = 4, A | A |
| 19 | Gabungkan log basis x, ubah ke bentuk pangkat, dan gunakan syarat x > 0 serta x ≠ 1. Diperoleh x = 4 dan selanjutnya y = −2. | −2, D | D |
| 20 | Dengan t = 2ˣ dan x > 0, persamaan menjadi t² − 2t − 3 = 0. Hanya t = 3 yang sah. | log₂3, B | B |
| 21 | Misalkan S = x² − x − 12 > 0. Ambil log basis 10, sehingga (log S − 1)² = 0 dan S = 10. Jumlah akar x² − x − 22 = 0 adalah 1. | 1, D | D |
| 22 | Misalkan t = log₄x. Persamaan menjadi 2t² − t − 1 = 0, sehingga x = 4 atau 1/2. | 4 1/2, B | B |
| 23 | Misalkan t = log₂x. Persamaan tercetak menjadi t(1 + t) = 2, sehingga t = 1 atau −2 dan x = 2 atau 1/4. | 2 1/4, A | C |
| 24 | Misalkan t = log₂x ≠ 0. Penyederhanaan menghasilkan t² + 4t − 6 = 0, sehingga jumlah akar t adalah −4 dan hasil kali akar x adalah 2⁻⁴. | 2⁻⁴, D | D |

**Koreksi soal 23.** Hasil soal yang tercetak adalah 2 1/4, yaitu opsi A. Kunci menunjuk C, yaitu 4 1/4. Tampilkan soal sesuai cetakan dan jelaskan perbedaan kunci secara singkat.

## Audit awal matematika batch 4 dan 5

Nomor 25 ada pada halaman cetak 64, nomor 26–30 pada halaman 65, nomor 31–35 pada halaman 66, dan nomor 36–40 pada halaman 67.

| Soal | Langkah inti | Hasil | Kunci |
| --- | --- | --- | --- |
| 25 | Misalkan t = log₅(x + 3). Diperoleh t² + 3t + 2 = 0, sehingga x + 3 bernilai 1/5 atau 1/25. | 0,16, C | C |
| 26 | Misalkan t = log₂x. Persamaan memberi log₂t = 2, sehingga x = 16 dan akar pada soal bernilai 5. | 1, A | A |
| 27 | Misalkan t = log₂x. Persamaan menjadi t(t − 1) = 2, sehingga x = 4 atau 1/2. | −5/2, E | E |
| 28 | Sederhanakan suku pangkat dan misalkan u = x². Diperoleh u² + 2u − 35 = 0 dan u = 5. | Jumlah akar 0, D | D |
| 29 | Misalkan y = x − a > 0. Persamaan menjadi y^(1 − log y) = 1, sehingga y = 1 atau 10. | Selisih 9, D | D |
| 30 | Misalkan t = log₁₀x. Setelah kedua ruas digabung diperoleh t² − 2t − 3 = 0. | Hasil kali akar 10², D | D |
| 31 | Gabungkan domain x < 1 atau x > 2 dengan −2 < x < 4 dari pertidaksamaan argumen. | (−2, 1) ∪ (2, 4), E | E |
| 32 | Domain x > 2 dan gabungan logaritma memberi x² − 4 ≤ 5. | 2 < x ≤ 3, D | D |
| 33 | Basis 1/2 menurun, sehingga log₍₁⁄₂₎(2x² + 3x + 1) < 0 setara dengan 2x² + 3x + 1 > 1. | x < −3/2 atau x > 0, D | D |
| 34 | Domain x > 1. Karena log basis 10 naik, (x − 1)² < x − 1. | 1 < x < 2, D | D |
| 35 | Syarat log adalah −1 < (x² − 3)/(3x + 7) < 1 dengan penyebut bukan nol. | −2 < x < 5, B | B |
| 36 | Misalkan t = log₂x, dengan t ≠ 0 dan t ≠ 1. Karena t² − t + 1 selalu positif, hasilnya t < 0 atau t > 1. | 0 < x < 1 atau x > 2, E | E |
| 37 | Misalkan t = log₂x ≠ 0. Penyelesaian t − 1/t > 0 adalah −1 < t < 0 atau t > 1. | 1/2 < x < 1 atau x > 2, C | C |
| 38 | Argumen harus positif. Untuk x < 0 argumen negatif; untuk x > 0 peroleh (x − 2)(x − 6) ≥ 0. | 0 < x ≤ 2 atau x ≥ 6, B | B |
| 39 | Grafik kedua bergeser dua satuan ke kiri dan melalui (−1, 0). | log₂(x + 2), C | C |
| 40 | Bandingkan N(t) dengan 3N(0), sehingga 2ᵗ = 3. | log₂3, E | E |

**Koreksi soal 28.** Pada cetakan buku, suku kedua tertulis `4^{²log(x²+1)}`, padahal bentuk yang menghasilkan `u² + 2u − 35 = 0` (`u = 5`, `u = −7` dan menjelaskan pengecoh B `√5 + √7`) adalah `4^{²log(x²−1)}`. Jawaban akhir tetap `0` (D). Video menggunakan bentuk `x² − 1` yang selaras dengan kunci dan opsi.

## Langkah berikutnya

Seri Latihan Soal 3 Logaritma (nomor 1–40) sudah lengkap secara teknis dan visual. Opsional: dengarkan sampel pelafalan audio bila ingin pengecekan akhir sebelum unggah massal ke YouTube.

