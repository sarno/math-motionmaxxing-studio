# HyperFrames lokal

Renderer default untuk semua video baru di repo ini.
Versi dikunci pada `0.10.85` melalui package.json dan package-lock.json.
Remotion hanya digunakan jika pengguna meminta secara eksplisit.

```powershell
npm ci --prefix tools/hyperframes
node scripts/hyperframes.mjs doctor --json
node scripts/hyperframes.mjs preview chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar --background --no-open
.venv/Scripts/python.exe scripts/render_bab05_full.py --jobs 4
```

Butuh Node.js >=22.19, Chrome, FFmpeg, dan FFprobe. Jalankan dari root repo.
Semua aset video lokal. Tidak perlu login atau cloud rendering.

CLI `scripts/hyperframes.mjs` meneruskan argumen ke instalasi lokal yang terkunci.
Animasi tetap menggunakan `M.*` dengan bridge `hf-seek`; `scripts/render.mjs`
tersedia untuk kompatibilitas materi lama dan thumbnail statis.
