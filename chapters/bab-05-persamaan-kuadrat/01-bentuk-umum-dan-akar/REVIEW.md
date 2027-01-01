# Review produksi

## Materi

- Sumber: PDF lokal bab 5, halaman cetak 89–90, bagian A, subbagian a dan b.
- Bentuk umum, arti akar, pemfaktoran monik/nonmonik, kuadrat sempurna,
  rumus abc, diskriminan, pembuktian jumlah dan hasil kali akar.
- Sembilan pengembangan hubungan akar pada buku semuanya dibahas.
- Syarat a ≠ 0; pembagian dengan akar memerlukan P ≠ 0, setara c ≠ 0.
- Catatan buku: selisih bertanda memerlukan pelabelan. Untuk akar real,
  |x₁−x₂| = √D/|a|. Contoh bertanda menetapkan x₁=2, x₂=3, Δ=−1.
- Sepuluh identitas (termasuk kuadrat selisih) diverifikasi pada lima pasangan
  bilangan rasional, mencakup akar negatif, pecahan, dan akar kembar.

## Narasi dan sinkronisasi

- Gadis, rate +4%, pitch +0Hz, presenter.png.
- 1.318 WordBoundary asli; tidak ada timestamp estimasi.
- 37 beat, 271 kelompok caption, 23.227 frame, 774,233 detik.
- Kemunculan baris kedua mengikuti kata pemicu dari WordBoundary.
- Jeda berpikir 12 detik ditambahkan pada audio dan semua timestamp berikutnya.
- Countdown mempertahankan soal sampai jeda habis; pembahasan muncul sesudahnya.
- Pengukuran audio normalisasi: −14,03 LUFS, true peak −1,00 dBTP; 48 kHz stereo.

## Visual

- Stills semua beat dan kedua thumbnail diperiksa.
- Seluruh beat diperiksa dalam sheet preview landscape selebar 844 px/frame.
- Tidak ada formula terpotong, overlap dengan presenter, atau caption menutup materi.
- Rumus utama 68 px, baris kedua 63 px; font panjang diukur dari output KaTeX.
- Label kecil dinaikkan menjadi minimal 28 px; caption 39 px.
- Perbaikan dari QA: selector coretan dibatasi ke `.scribble path` supaya
  tidak mengubah path SVG tanda akar milik KaTeX.
- Perbaikan dari QA: interval caption diterapkan juga pada konten di dalam clip
  untuk menghindari caption lama tertinggal setelah seek ke jeda tanpa suara.
- Thumbnail 16:9 sekitar 423 KB; 9:16 sekitar 840 KB, keduanya <2 MB.

## Gate HyperFrames

Pemeriksaan project utama: lulus. Runtime, layout, kontras, dan audio tanpa
error; 186 pemeriksaan kontras lulus. KaTeX menggunakan overlay glyph yang
disengaja untuk simbol seperti ≠; pengecualian overlap hanya pada elemen KaTeX.
Peringatan struktur menyarankan subkomposisi; root utama dipertahankan sebagai
timeline yang dapat dipreview, sedangkan renderer produksi memakai project
per beat yang kecil. Audio dinormalisasi dan kemudian dipadatkan/dipadding ke
jumlah sampel tepat sesuai 23.227 frame sebelum mux final.

## Verifikasi MP4 final

- Lulus: H.264, yuv420p, 1920×1080, 30/1 fps, 23.227 frame.
- Lulus: AAC, 48.000 Hz, stereo; durasi 774,233333 detik.
- Lulus: seluruh PTS frame berjarak tepat 1/30 detik (toleransi 0,1 ms),
  tanpa akumulasi pembulatan pada sambungan segment.
- Lulus: judul dan awal semua chapter sesuai timeline dari batas frame.
- Lulus: `ffmpeg -v error -i <final>.mp4 -f null -`, tanpa error decode.
- Delapan sampel dari MP4 final diperiksa lagi pada preview landscape HP:
  intro, rumus abc, nilai mutlak selisih, pecahan, pangkat empat, countdown,
  jawaban latihan, dan rangkuman. Rumus utuh, caption tidak menutup materi,
  dan jawaban latihan muncul sesudah countdown.
- Laporan mesin: `out/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar.verification.json`.
- Ukuran MP4 final: 47.213.146 byte. Thumbnail tetap <2 MB.
