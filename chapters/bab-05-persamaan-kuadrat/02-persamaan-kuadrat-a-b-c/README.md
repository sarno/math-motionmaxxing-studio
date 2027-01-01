# Persamaan kuadrat — edisi A, B, dan C

Satu video landscape HyperFrames yang memperluas edisi
`../01-bentuk-umum-dan-akar/`. Edisi A terdahulu tetap utuh.

- A: bentuk umum, cara mencari akar, dan pengembangan hubungan akar.
- B: diskriminan; akar real berbeda, kembar, dan tidak real; akar rasional;
  sifat akar positif, negatif, berlainan tanda, berlawanan, dan berkebalikan;
  contoh parameter dari syarat akar kembar dan real.
- C: menyusun persamaan dari akar; transformasi tambah/kurang, kali/bagi,
  kebalikan, kuadrat, perbandingan, serta transformasi gabungan.

Sumber lokal: PDF Bab 5, halaman cetak 89–90, 97, dan 100–101.
Contoh tambahan menjelaskan konsep, bukan salinan seluruh latihan buku.
Catatan buku: syarat akar real adalah D ≥ 0; akar real saling berkebalikan
boleh kembar. D > 0 diperlukan bila diminta akar berbeda. Untuk D < 0,
gunakan istilah kompleks tidak real, bukan selalu imajiner murni.

## Produksi

Jalankan dari root repo; di macOS/Linux gunakan `.venv/bin/python`.

```powershell
.venv/Scripts/python.exe scripts/author_bab05_abc.py
# Hanya untuk narasi baru atau perubahan isi, jangan ulangi untuk revisi visual:
.venv/Scripts/python.exe scripts/edge_vo.py --script chapters/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c/audio/additions.txt --out chapters/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c/audio/additions.mp3 --presenter presenter.png --rate=+4% --pitch=+0Hz --pause 0.65
.venv/Scripts/python.exe scripts/build_bab05_abc.py
node scripts/hyperframes.mjs check chapters/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c --json
.venv/Scripts/python.exe scripts/review_bab05_abc.py
# Periksa semua PNG dan phone-review terlebih dahulu.
.venv/Scripts/python.exe scripts/render_bab05_abc.py --jobs 4
.venv/Scripts/python.exe scripts/verify_bab05_full.py --topic 02-persamaan-kuadrat-a-b-c
```

`content.json` adalah naskah dan formula; `timeline.json` berisi waktu beat,
chapter, dan caption WordBoundary. `assembly.json` mencatat sambungan edisi.
TTS tambahan memakai Gadis perempuan. Audio A yang telah dinormalisasi tetap
dipakai; audio baru dinormalisasi ke target −14 LUFS, 48 kHz stereo.
36 klip pembahasan A yang telah dirender HyperFrames dipakai kembali tanpa
encoding ulang. Penghitung langkah/progres A berlaku untuk bagian A;
penghitung B dan C dimulai kembali per bagian. Intro muncul sekali di awal.

Final disimpan di `out/bab-05-persamaan-kuadrat/02-persamaan-kuadrat-a-b-c.mp4`,
beserta SRT, metadata, dua thumbnail, dan laporan verifikasi.
`math-review.json` merekam pemeriksaan identitas transformasi pada pasangan
akar rasional eksak, termasuk negatif, pecahan, dan kembar.

Pemeriksaan stream tidak menggantikan penilaian pelafalan dengan mendengarkan.
