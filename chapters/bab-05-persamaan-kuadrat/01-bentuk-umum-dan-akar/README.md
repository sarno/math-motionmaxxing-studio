# Bentuk Umum dan Akar Persamaan Kuadrat

Satu video materi landscape untuk bagian A, subbagian a dan b, dari halaman
cetak 89–90 pada `../bab-05-persamaan-kuadrat.pdf`.

- Renderer: HyperFrames **0.10.85**, local, 1920×1080, 30 fps.
- Animasi: runtime Motion lokal, `M.*`, dihubungkan ke event `hf-seek`.
- KaTeX dan font: offline. `assets/` disalin dari aset bersama oleh build script.
- Presenter: `presenter.png`; narasi Edge TTS Gadis, rate +4%, pitch +0Hz.
- Source konten: `content.json`; narasi: `audio/vo.txt`.
- Timestamp: `timeline.json`; chapter MP4: `chapters.ffmeta`.
- Intro: adaptasi `runtime/templates/intro-full-materi.html` di root repo.

Jalankan dari root repo:

```powershell
npm ci --prefix tools/hyperframes
.venv/Scripts/python.exe scripts/pace_bab05_full.py
.venv/Scripts/python.exe scripts/build_bab05_full.py
.venv/Scripts/python.exe scripts/normalize_bab05_full.py
node tools/hyperframes/node_modules/hyperframes/dist/cli.js check chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar --json
node tools/hyperframes/node_modules/hyperframes/dist/cli.js preview chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar --background --no-open
.venv/Scripts/python.exe scripts/render_bab05_full.py --jobs 4
.venv/Scripts/python.exe scripts/verify_bab05_full.py
```

Build tidak membuat ulang audio. Untuk revisi visual, jalankan build dan render
kembali dengan audio yang sudah tersedia.

Renderer produksi membagi halaman besar menjadi 37 project kecil, merendernya
dengan HyperFrames, lalu menyambung pada batas frame yang tepat. Audio dipasang
sekali pada hasil gabungan agar tidak ada jeda atau pergeseran di sambungan.
Gunakan `--jobs 2` untuk laptop dengan RAM lebih sedikit. Segment yang sudah
valid di `tmp/bab05-segments/` otomatis dipakai kembali jika hash source HTML,
animasi, dan aset masih sama. Revisi visual otomatis merender ulang segment
yang berubah; jangan mengubah audio untuk revisi visual.

## Catatan matematika

Untuk koefisien real: `a != 0`. S = −b/a, P = c/a, Δ = x₁−x₂.
Pecahan yang membagi dengan akar mensyaratkan P != 0 (atau c != 0).
Selisih bertanda bergantung pada pelabelan akar. Untuk akar real,
|x₁−x₂| = √D/|a|. Rumus buku tanpa nilai mutlak dijelaskan dengan syarat urutan.
Jika D < 0, tidak ada akar real; ada akar kompleks.

Video membahas sembilan identitas pada sumber: jumlah kebalikan; jumlah dan
selisih perbandingan; jumlah dan selisih kuadrat; jumlah dan selisih pangkat
tiga; jumlah dan selisih pangkat empat. Contoh tambahan disusun untuk mengajar
polanya, bukan menyalin bagian contoh soal setelah subbagian b.
