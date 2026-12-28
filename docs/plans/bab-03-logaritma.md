# Rencana produksi Bab 3 · Logaritma

Mulai dengan satu video vertikal sekitar 45 detik tentang makna logaritma. Setelah bentuk pangkat dan log terasa akrab, lanjutkan ke sifat, persamaan, grafik, dan pertidaksamaan. Referensi halaman di bawah memakai nomor cetak pada [PDF Bab 3](../../chapters/bab-03-logaritma/bab-03-logaritma.pdf).

| Episode | Materi | Yang dilakukan penonton | Visual utama |
| --- | --- | --- | --- |
| 1. Dua pangkat berapa? | Definisi dan syarat, hlm. 43 | Tebak pangkat untuk 8, lalu coba untuk ¼ | Angka berpindah dari bentuk pangkat ke bentuk log dengan warna per peran |
| 2. Kapan log boleh digabung? | Sifat hasil kali dan hasil bagi, hlm. 43–47 | Prediksi hasil penjumlahan dua log berbasis sama | Dua ekspresi bergabung, lalu bandingkan dengan kesalahan memasukkan tanda tambah ke dalam log |
| 3. Kenapa pindah basis? | Perubahan basis, hlm. 43–47 | Temukan basis yang sama untuk pembilang dan penyebut | Dua log ditulis dengan basis yang sama, lalu rasio disederhanakan |
| 4. Kok satu akar gugur? | Persamaan, contoh 10 hlm. 49 | Pilih kandidat yang lolos syarat log | Garis bilangan menunjukkan domain x > √3. Dari kandidat −1 dan 3, hanya 3 yang lolos |
| 5. Kapan grafik log turun? | Fungsi logaritma, hlm. 53–54 | Prediksi posisi kurva dari basis 2 dan ½ | Dua kurva muncul melalui (1, 0), dengan x = 0 sebagai asimtot |
| 6. Kapan tanda pertidaksamaan dibalik? | Pertidaksamaan, contoh 19 hlm. 55 | Tentukan arah tanda dan ambil irisan dengan domain | Sorot perilaku basis ½, lalu tampilkan irisan (−2, −√3) ∪ (√3, 2) pada garis bilangan |

Gunakan soal latihan hlm. 60–68 sebagai bahan episode kuis. Cek angka, basis kecil, dan opsi langsung dari scan, lalu kerjakan soalnya sebelum menyusun narasi.

## Storyboard episode pertama

| Perkiraan | Narasi | Visual |
| --- | --- | --- |
| 0–5 dtk | “Dua pangkat berapa supaya hasilnya delapan?” | Angka 2, tempat kosong di pangkat, dan angka 8. Jawaban tertahan sekitar dua detik setelah pertanyaan. |
| 5–14 dtk | “Tiga. Kalau ditulis sebagai logaritma, yang kita cari tetap angka tiga.” | Isi tempat kosong menjadi 3. Animasikan 2 sebagai basis, 8 sebagai argumen, dan 3 sebagai hasil pada log₂ 8 = 3. |
| 14–24 dtk | “Di bilangan real, basisnya harus positif dan beda dari satu. Angka yang dilogaritmakan juga harus positif.” | Garis bawah mengikuti urutan narasi. Sorot basis saat menyebut syarat basis dan argumen saat menyebut syarat argumen. |
| 24–36 dtk | “Sekarang coba. Dua pangkat berapa supaya hasilnya seperempat? Minus dua, karena seperempat itu satu per dua kuadrat.” | Beri jeda tebak sekitar tiga detik. Tampilkan 2⁻² = ¼ sebelum membuka jawaban log₂ ¼ = −2. |
| 36–45 dtk | “Kebayang, kan? Kalau lihat log, tanya aja, basisnya harus dipangkatkan berapa?” | Tahan bentuk pangkat dan bentuk log berdampingan agar penonton bisa membacanya lagi. |

Gunakan 1080 × 1920 pada 30 fps, presenter dan CaptionBar yang sudah ada, serta coretan SVG yang mengikuti penjelasan. Jadikan waktu di tabel sebagai target awal. Tetapkan waktu potong, jeda tebak, dan sorotan akhir berdasarkan audio yang sudah didengar.

## Optimasi pipeline yang diprioritaskan

1. **Uji bentuk adegan di episode pertama.** Pertahankan kartu untuk demonstrasi aljabar. Gunakan perpindahan angka untuk definisi, kurva untuk fungsi, dan garis bilangan untuk domain dan irisan. Pakai HTML dengan timeline `M.*` agar setiap bagian bisa diperiksa lewat seek.
2. **Ambil ulang komponen produksi dari builder latihan.** [Builder Latihan 2](../../scripts/build_latihan2.py) sudah membangun dari JSON, menyisipkan jeda, dan menyimpan timing. Saat beberapa episode sudah teruji, ekstrak caption, timing, dan penyiapan thumbnail ke bagian bersama. Biarkan data episode menentukan jenis adegan, posisi reveal, dan jeda tebak. Pakai kembali audio ketika yang berubah hanya visual.
3. **Cek frame yang penting sebelum render penuh.** Preview awal pertanyaan, ujung jeda sebelum jawaban, sesaat setelah jawaban muncul, dan tiap beat lain. Periksa thumbnail vertikal dan YouTube, keterbacaan di layar HP, serta kecocokan highlight dengan audio. Timing kata dari arboTTS adalah estimasi, jadi cek langsung pelafalan basis, pecahan, dan pangkat negatif.
4. **Evaluasi setelah tayang.** Lihat retensi tiga detik pertama dan perubahan retensi di sekitar jeda tebak dan reveal. Gunakan titik penurunan untuk memilih hook, durasi jeda, atau kecepatan penjelasan yang perlu diuji pada episode berikutnya.

## Koreksi sumber sebelum produksi

- **Hlm. 54.** Label kurva menurun tercetak dengan syarat a > 1. Gunakan 0 < a < 1, sesuai penjelasan fungsi di halaman yang sama.
- **Contoh 18, hlm. 54–55.** Syarat untuk log₂(x + 3) adalah x + 3 > 0, sehingga x > −3. Gabungkan dengan x > 3 dari log₂(x − 3). Dari x² − 9 ≥ 16 diperoleh x ≤ −5 atau x ≥ 5, lalu irisan dengan x > 3 memberi x ≥ 5, sesuai opsi A.
