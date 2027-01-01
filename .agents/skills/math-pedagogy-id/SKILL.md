---
name: math-pedagogy-id
description: >-
  Standar pedagogik matematika SMA Indonesia untuk menyusun pembahasan materi
  dan soal singkat (~60 detik) yang paling mudah dipahami, anti-brute-force,
  bebas jebakan, terverifikasi secara aljabar, dan memakai gaya bahasa teman
  sebaya (santai, kekinian, bukan guru-murid) di proyek Math Motionmaxxing
  Studio. Gunakan setiap kali menyusun script, langkah penyelesaian, callout,
  dan narasi video pembelajaran matematika.
---

# Math Pedagogy ID — Standar Pembahasan Matematika Gaya Teman Sebaya

Gunakan panduan ini setiap kali membedah materi atau soal matematika untuk video pendek (`9:16`, ~55–65 detik) agar setiap penjelasan terasa seperti **teman sekelas/teman belajar yang lagi ngasih tahu temannya** — santai, nyambung, anti-kaku, nggak menggurui, tapi tetap tajam dan 100% akurat secara aljabar.

## 1. Verifikasi Aljabar & Deteksi Typo Soal
1. Selalu kerjakan dan buktikan soal secara aljabar sebelum menulis JSON atau narasi.
2. Cocokkan hasil dengan kunci jawaban dan seluruh opsi A–E.
3. Jika ditemukan salah cetak yang jelas (misalnya digit hilang, tanda pangkat terpotong, atau kunci tidak cocok):
   - Buktikan apakah ada perbaikan minimal 1 karakter yang menghasilkan solusi unik di antara opsi A–E.
   - Laporkan temuan typo tersebut secara transparan kepada pengguna.
   - Gunakan bentuk yang valid secara matematis di video, thumbnail, dan copywriting agar penonton tidak bingung.

## 2. Jalur Solusi Termudah & Anti-Brute-Force
Pilih metode dengan beban hitung paling ringan bagi siswa SMA:
- **Pecah secukupnya, jangan selalu ke prima terkecil**: mis. jika muncul $2, 6, 12$, pecah $12 = 2 \cdot 6$ lalu kurangkan pangkat sejenis daripada memecah semuanya ke $2$ dan $3$.
- **Gabungkan pangkat yang sama sebelum menghitung**: mis. $\dfrac{2^3}{6^3} = \left(\dfrac{2}{6}\right)^3 = \left(\dfrac{1}{3}\right)^3 = \dfrac{1}{27}$ daripada menghitung $6^3 = 216$.
- **Substitusi langsung tanpa ekspansi berlebihan**: mis. jika sudah dapat $n = 6$, langsung hitung $(6-3)(6+2) = 3 \times 8 = 24$ tanpa membongkar menjadi $n^2 - n - 6$.
- **Manipulasi simetris daripada mencari variabel satu per satu**: mis. untuk $\sqrt{x} + \frac{1}{\sqrt{x}}$ dari $x + x^{-1} = 7$, langsung kuadratkan yang ditanya daripada mencari nilai $x$.
- Jika ada **trik kilat pilihan ganda** (mis. uji $n = 1$), selipkan di `quickTip` Scene 5 Outro sebagai bonus wawasan setelah konsep utamanya jelas.

## 3. Bahasa Indonesia Gaya Teman Sebaya (Voiceover)
- **Persona & sudut pandang:** Bicara seperti teman yang lagi nunjukin trik cepat ke teman sebelah bangku — **bukan** guru ke murid. Hindari sapaan seperti *"adik-adik"*, *"anak-anak"*, atau frasa kaku buku paket seperti *"marilah kita perhatikan"*, *"diperoleh"*, *"berdasarkan sifat tersebut maka"*.
- **Pilihan kata santai & kekinian (natural, tidak lebay/cringe):**
  - Gunakan sapaan inklusif seperti *"kamu"*, *"kita"*, *"guys"*.
  - Gunakan transisi & frasa santai seperti *"nih liat"*, *"aslinya simpel banget"*, *"tinggal gabungin aja"*, *"jangan sampai ketipu ya"*, *"nah, langsung beres!"*, *"auto paham"*, *"gampang parah"*.
  - Gunakan kalimat pendek, aktif, dan ritme ngobrol yang enak didengar.
  - Selipkan **humor ringan & relate** kalau pas (mis. *"ini bukan ujian kesabaran kok"*, *"masih gendut, kita dietin dulu"*, *"rame kayak grup chat kelas"*) supaya suasana belajar tetap cair, asyik, dan nggak cringe.
- **Ramah TTS:** Tulis kata secara utuh dan gunakan kalimat pendek agar narasi terdengar seperti teman yang sedang menjelaskan. Eja variabel dan angka sesuai cara bacanya bila perlu (mis. `eks` untuk `x`, `en` untuk `n`, dan `dua en` untuk `2n`).
- **Tetap akurat secara konsep:** Gaya bahasa boleh santai dan cair, tapi definisi, syarat, tanda, dan langkah aljabar wajib 100% benar.

## 4. Anti-Jebakan & `TRIK KILAT`
- Identifikasi **1 kesalahan paling sering** dilakukan siswa di tiap materi/soal (contoh: salah tanda pada $-(n-1)$, lupa syarat $a \ge 0$, lupa menarik akar positif dari $A^2 = 9$, berhenti di $9^m$ padahal yang ditanya $27^m$).
- Sorot jebakan itu dengan **tip/warning pill** atau **callout singkat** di glass card langkah terkait.
- Tulis 1 kalimat ringkas yang gampang dihafal sebagai intisari di beat penutup (`TRIK KILAT` / rangkuman akhir).

## 5. Visual & Keterbacaan KaTeX (HyperFrames + M.*)
- Tampilkan satu perubahan rumus per beat. Saat siswa perlu membandingkan, tampilkan bentuk sebelum dan sesudah secara berdekatan. Pecah persamaan panjang di batas operasi yang masuk akal dan lanjutkan ke beat berikutnya jika perlu.
- Selaraskan sorotan dengan narasi dan beri waktu untuk membaca setelah perubahan penting. Pastikan simbol yang menjadi inti penjelasan, seperti pangkat, basis, atau tanda minus, mudah dibedakan pada preview selebar 360 px tanpa zoom.
- Jaga teks badge/pill penekanan tetap pendek dan kontras, dengan font size yang nyaman dibaca di layar HP (`9:16`).
- Pastikan formula KaTeX offline tidak overflow/clipping dan tidak bertabrakan dengan maskot maupun subtitle bar di bagian bawah.
