"""Author the extended A+B+C edition; preserve the original A project."""
import json
from pathlib import Path
import shutil

ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/'chapters/bab-05-persamaan-kuadrat/01-bentuk-umum-dan-akar'
TOPIC=OLD.parent/'02-persamaan-kuadrat-a-b-c'

def main():
    TOPIC.mkdir(exist_ok=True)
    (TOPIC/'audio').mkdir(exist_ok=True)
    shutil.copy2(OLD/'lesson.js',TOPIC/'lesson.js')
    old=json.loads((OLD/'content.json').read_text(encoding='utf-8'))
    intro=dict(old[0],vo='Kita bahas persamaan kuadrat dari awal sampai bisa menyusun persamaan baru. Bagian aa, bentuk umum dan hubungan akar. Bagian be, jenis dan sifat akar. Bagian ce, persamaan kuadrat baru. Ikuti contoh bertahapnya, supaya rumusnya punya cerita, bukan sekadar hafalan.')
    extra=[]
    def beat(title,label,f1,f2,note,vo,section=None,cue=None):
        b=dict(title=title,label=label,f1=f1,f2=f2,note=note,vo=vo)
        if section:b['section']=section
        if cue:b['cue']=cue
        extra.append(b)
    beat('B · Jenis akar persamaan kuadrat','BACA DISKRIMINAN',r'D=b^2-4ac',r'x_{1,2}=\frac{-b\pm\sqrt D}{2a}','Koefisien real, a ≠ 0. Tanda D menentukan jenis akar.',
         'Sekarang bagian be, jenis akar persamaan kuadrat. Kita kembali ke diskriminan, be kuadrat dikurangi empat aa ce. Mengapa ini penting? Di rumus akar, bagian yang diakarkan adalah diskriminan. Jadi tandanya menentukan jenis akar, bahkan sebelum kita menghitung akarnya.', 'B · Jenis akar', 'Di rumus akar')
    beat('D positif: dua akar real berbeda','KASUS 1',r'x^2-5x+6=0',r'D=25-24=1>0','Dua nilai berbeda: 2 dan 3.',
         'Kalau diskriminan positif, akar diskriminannya real dan tidak nol. Jalur plus dan jalur minus menghasilkan dua nilai berbeda. Contohnya eks kuadrat dikurangi lima eks ditambah enam. Diskriminannya satu, sehingga ada dua akar real berbeda, yaitu dua dan tiga.',cue='Diskriminannya satu')
    beat('D nol: akar real kembar','KASUS 2',r'x^2-4x+4=(x-2)^2=0',r'D=16-16=0,\qquad x_1=x_2=2','Kembar tetap termasuk akar real.',
         'Kalau diskriminan nol, bagian plus minus akar menghilang. Kedua akar sama. Contohnya eks kuadrat dikurangi empat eks ditambah empat. Diskriminannya nol, dan akarnya dua, dihitung dua kali. Kembar itu tetap real, jadi syarat punya akar real adalah de lebih besar atau sama dengan nol.',cue='Diskriminannya nol')
    beat('D negatif: tidak ada akar real','KASUS 3',r'x^2+2x+5=0,\qquad D=-16',r'x=-1\pm2i,\qquad i^2=-1','Akar kompleks tidak real; tidak selalu imajiner murni.',
         'Kalau diskriminan negatif, tidak ada akar real. Contohnya eks kuadrat ditambah dua eks ditambah lima, diskriminannya negatif enam belas. Dalam bilangan kompleks, akarnya negatif satu plus atau minus dua i. Sebutan yang lebih tepat adalah kompleks tidak real, karena bagian realnya belum tentu nol.',cue='Dalam bilangan kompleks')
    beat('Real belum tentu rasional','TAMBAHAN PENTING',r'x^2-2=0\quad\Rightarrow\quad D=8',r'x=\pm\sqrt2','Untuk koefisien bulat: D kuadrat sempurna → akar rasional.',
         'Akar real tidak harus rasional. Eks kuadrat dikurangi dua punya diskriminan delapan dan akar plus minus akar dua. Untuk koefisien bulat, diskriminan tak negatif yang merupakan kuadrat sempurna menghasilkan akar rasional. Kalau bukan kuadrat sempurna, akarnya irasional.',cue='akar plus minus')
    beat('Sifat akar: gabungkan D, S, dan P','ALAT UTAMANYA SAMA',r'S=x_1+x_2=-\frac ba',r'P=x_1x_2=\frac ca','Cek realitas dengan D, lalu tanda akar dengan S dan P.',
         'Untuk sifat akar, kita pakai lagi es dan pe dari bagian aa. Es adalah jumlah akar, pe adalah hasil kali akar. Cek dulu apakah akarnya real lewat diskriminan. Sesudah itu, tanda es dan pe memberi tahu tanda kedua akar. Tiga informasi ini bekerja bareng.', 'B · Sifat akar real','pe adalah hasil kali')
    beat('Dua akar positif','TIGA SYARAT SEKALIGUS',r'D\ge0,\qquad S>0,\qquad P>0',r'x^2-5x+6=0:\quad D=1,\ S=5,\ P=6','P positif: sejenis. S positif: keduanya positif.',
         'Dua akar real positif butuh tiga syarat. Diskriminan minimal nol, jumlah akar positif, dan hasil kali positif. Pe positif berarti tandanya sama. Es positif memilih keduanya positif. Contohnya persamaan dengan akar dua dan tiga ini memenuhi semuanya.',cue='Contohnya persamaan')
    beat('Dua akar negatif','GANTI TANDA JUMLAHNYA',r'D\ge0,\qquad S<0,\qquad P>0',r'x^2+5x+6=0:\quad x_1=-2,\ x_2=-3','P tetap positif; jumlah akar berubah menjadi negatif.',
         'Untuk dua akar real negatif, diskriminan tetap minimal nol dan pe tetap positif. Bedanya, es harus negatif. Contohnya eks kuadrat ditambah lima eks ditambah enam. Jumlah akarnya negatif lima, hasil kalinya enam. Akarnya negatif dua dan negatif tiga.',cue='Contohnya eks')
    beat('D saja belum cukup','JANGAN LUPA SYARAT REAL',r'x^2-2x+2=0:\quad S=2,\ P=2',r'D=4-8=-4<0','S dan P positif belum menjamin kedua akar real positif.',
         'Jangan cuma mengecek es dan pe. Pada eks kuadrat dikurangi dua eks ditambah dua, es dan pe sama sama positif. Tetapi diskriminannya negatif empat. Akarnya tidak real, sehingga tidak boleh disimpulkan keduanya positif. Diskriminan jangan ditinggal seperti tugas kelompok.',cue='Tetapi diskriminannya')
    beat('Akar berlainan tanda','HASIL KALI NEGATIF',r'P<0\quad\Rightarrow\quad D=a^2(S^2-4P)>0',r'x^2-x-6=0:\quad x_1=3,\ x_2=-2','P < 0 sudah menjamin dua akar real berlainan tanda.',
         'Kalau hasil kali akar negatif, tandanya berlawanan, satu positif dan satu negatif. Untuk koefisien real, pe negatif juga otomatis membuat diskriminan positif. Contohnya eks kuadrat dikurangi eks dikurangi enam, dengan akar tiga dan negatif dua. Istilahnya berlainan tanda.',cue='Contohnya eks')
    beat('Akar berlawanan: sama besar, beda tanda','LEBIH KHUSUS DARI BERLAINAN TANDA',r'S=0,\quad P<0\quad\Rightarrow\quad x_2=-x_1',r'x^2-9=0:\quad x_1=3,\ x_2=-3','Berlawanan berarti r dan −r, dengan r ≠ 0.',
         'Akar berlawanan lebih khusus. Bukan cuma beda tanda, tetapi juga sama besar. Jadi jumlahnya nol dan hasil kalinya negatif. Contohnya tiga dan negatif tiga dari eks kuadrat dikurangi sembilan. Tiga dan negatif dua tadi berlainan tanda, tetapi bukan pasangan berlawanan.',cue='Contohnya tiga')
    beat('Akar saling berkebalikan','HASIL KALI SAMA DENGAN SATU',r'P=1,\qquad D\ge0',r'x^2-\frac52x+1=0:\quad x_1=2,\ x_2=\frac12','Jika harus berbeda, tambahkan D > 0.',
         'Dua akar real saling berkebalikan kalau hasil kalinya satu dan diskriminannya minimal nol. Contohnya dua dan setengah. Kalau disyaratkan berbeda, baru gunakan diskriminan positif. Akar satu dan satu juga saling berkebalikan, walaupun kembar. Jadi syarat di buku perlu dilengkapi untuk kasus kembar.',cue='Contohnya dua')
    beat('Contoh parameter: minta akar kembar','CONTOH BUKU · NOMOR 12',r'x^2+(p-2)x+4=0',r'D=(p-2)^2-16=0','Kembar → D = 0. Ambil koefisien beserta tandanya.',
         'Kita coba contoh buku nomor dua belas. Eks kuadrat ditambah pe dikurangi dua, kali eks, ditambah empat sama dengan nol. Supaya akarnya kembar, diskriminan harus nol. Jadi pe dikurangi dua, semuanya kuadrat, dikurangi enam belas sama dengan nol.', 'B · Contoh parameter','Jadi pe dikurangi')
    beat('Pecah tanda ± untuk parameternya','DUA KEMUNGKINAN',r'(p-2)^2=16\quad\Rightarrow\quad p-2=\pm4',r'p=6\quad\text{atau}\quad p=-2','Cek: p = 6 → akar −2; p = −2 → akar 2.',
         'Pindahkan enam belas ke kanan. Pe dikurangi dua sama dengan plus atau minus empat. Jadi pe enam atau negatif dua. Untuk pe enam, persamaannya menjadi eks ditambah dua kuadrat. Untuk pe negatif dua, menjadi eks dikurangi dua kuadrat. Keduanya benar benar punya akar kembar.',cue='Jadi pe enam')
    beat('Contoh parameter: akar real','SYARATNYA TERMASUK KEMBAR',r'x^2+(m-2)x+9=0',r'D=(m-2)^2-36\ge0','Real → D ≥ 0. Berbeda → D > 0.',
         'Sekarang contoh akar real. Eks kuadrat ditambah em dikurangi dua, kali eks, ditambah sembilan. Syarat real adalah diskriminan minimal nol. Maka em dikurangi dua kuadrat harus minimal tiga puluh enam. Perhatikan kata real, karena kasus kembar masih termasuk.',cue='Maka em dikurangi')
    beat('Jangan memilih daerah di tengah','PERTIDAKSAMAAN KUADRAT',r'|m-2|\ge6',r'm\le-4\quad\text{atau}\quad m\ge8','Untuk real berbeda, gunakan < dan > pada batasnya.',
         'Bentuk tadi setara dengan nilai mutlak em dikurangi dua minimal enam. Jadi em maksimal negatif empat atau minimal delapan. Pilih daerah luar, bukan tengah. Pada kedua batasnya akar kembar. Kalau diminta real berbeda, tanda sama dengannya dihapus.',cue='Jadi em maksimal')
    beat('C · Bangun persamaan dari akar','MULAI DARI BENTUK FAKTOR',r'(x-r_1)(x-r_2)=0',r'x^2-(r_1+r_2)x+r_1r_2=0','Tentukan jumlah dan hasil kali akar baru.',
         'Lanjut bagian ce, persamaan kuadrat baru. Kalau dua akar yang diinginkan adalah er satu dan er dua, mulai dari eks dikurangi er satu, kali eks dikurangi er dua. Setelah dikembangkan, koefisien eks adalah negatif jumlah akar baru, dan konstantanya hasil kali akar baru.', 'C · Persamaan kuadrat baru','Setelah dikembangkan')
    beat('Contoh: akar 5 dan −2','CONTOH BUKU · NOMOR 17',r'r_1+r_2=5+(-2)=3,\quad r_1r_2=-10',r'x^2-3x-10=0','Bentuk monik cukup; kelipatan tak nol punya akar yang sama.',
         'Misalnya akar barunya lima dan negatif dua, seperti contoh buku nomor tujuh belas. Jumlahnya tiga dan hasil kalinya negatif sepuluh. Masukkan ke pola, eks kuadrat dikurangi tiga eks dikurangi sepuluh sama dengan nol. Mengalikan seluruh persamaan dengan konstanta tak nol tidak mengubah akarnya.',cue='Masukkan ke pola')
    beat('Dua cara menyusun persamaan baru','PILIH YANG PALING RINGAN',r'x^2-S_{\rm baru}x+P_{\rm baru}=0',r'f(t)=0,\qquad t=\text{akar lama}','Cara 1: jumlah–hasil kali. Cara 2: substitusi invers.',
         'Ada dua cara praktis. Pertama, hitung jumlah dan hasil kali akar baru, lalu masukkan ke pola. Kedua, gunakan substitusi invers pada persamaan lama. Kita beri nama te untuk akar lama, supaya tidak tertukar dengan eks yang menjadi akar baru. Satu nama, satu tugas.',cue='Kedua gunakan')
    beat('Akar baru ditambah n','GESER AKAR KE KANAN',r'x=t+n\quad\Rightarrow\quad t=x-n',r'a(x-n)^2+b(x-n)+c=0','Akar +n → ganti variabel lama dengan x−n.',
         'Kalau akar baru adalah akar lama ditambah en, tulis eks sama dengan te ditambah en. Balik hubungannya menjadi te sama dengan eks dikurangi en. Jadi pada persamaan lama, ganti te dengan eks dikurangi en. Tandanya terlihat terbalik karena yang dipakai adalah hubungan invers.', 'C · Transformasi akar','Jadi pada persamaan')
    beat('Contoh geser: kedua akar ditambah 2','PAKAI AKAR LAMA 2 DAN 3',r'f(t)=t^2-5t+6,\qquad f(x-2)=0',r'(x-2)^2-5(x-2)+6=0','Akar baru: 4 dan 5.',
         'Ambil persamaan lama te kuadrat dikurangi lima te ditambah enam. Akar lamanya dua dan tiga. Kita ingin keduanya ditambah dua, menjadi empat dan lima. Ganti te dengan eks dikurangi dua. Lalu kembangkan kuadrat dan distribusikan negatif lima dengan hati hati.',cue='Ganti te')
    beat('Rapikan hasil substitusinya','CEK DENGAN JUMLAH DAN HASIL KALI',r'x^2-4x+4-5x+10+6=0',r'x^2-9x+20=0','4 + 5 = 9 dan 4 × 5 = 20. Cocok.',
         'Hasil pengembangannya eks kuadrat dikurangi empat eks ditambah empat, dikurangi lima eks ditambah sepuluh, lalu ditambah enam. Gabungkan suku sejenis, menjadi eks kuadrat dikurangi sembilan eks ditambah dua puluh. Cek dengan akar empat dan lima, jumlah sembilan dan hasil kali dua puluh. Cocok.',cue='menjadi eks kuadrat')
    beat('Akar baru dikurangi n','GESER AKAR KE KIRI',r'x=t-n\quad\Rightarrow\quad t=x+n',r'a(x+n)^2+b(x+n)+c=0','Contoh akar 2 dan 3 dikurangi 1 → akar baru 1 dan 2.',
         'Kalau akar baru adalah akar lama dikurangi en, inversnya menjadi te sama dengan eks ditambah en. Jadi gunakan eks ditambah en di persamaan lama. Contohnya akar dua dan tiga dikurangi satu menjadi satu dan dua, sehingga persamaan barunya eks kuadrat dikurangi tiga eks ditambah dua.',cue='Jadi gunakan')
    beat('Akar baru dikali n','FAKTOR SKALA TIDAK BOLEH NOL',r'x=nt\quad\Rightarrow\quad t=\frac xn,\quad n\ne0',r'a\left(\frac xn\right)^2+b\left(\frac xn\right)+c=0','Bentuk tanpa pecahan: ax² + bnx + cn² = 0.',
         'Kalau akar baru en kali akar lama, dengan en tidak nol, inversnya adalah te sama dengan eks per en. Masukkan eks per en ke persamaan lama. Setelah dikalikan en kuadrat, bentuknya aa eks kuadrat ditambah be en eks ditambah ce en kuadrat sama dengan nol.',cue='Masukkan eks per')
    beat('Akar baru dibagi n','INVERSNYA DIKALI n',r'x=\frac tn\quad\Rightarrow\quad t=nx,\quad n\ne0',r'an^2x^2+bnx+c=0','Akar 2 dan 3 dibagi 2 → x² − (5/2)x + 3/2 = 0.',
         'Sebaliknya, kalau akar baru adalah akar lama dibagi en, inversnya te sama dengan en eks. Ganti te dengan en eks, sehingga muncul aa en kuadrat eks kuadrat ditambah be en eks ditambah ce. Tetap cek en tidak nol, karena pembagian dengan nol tidak terdefinisi.',cue='Ganti te dengan')
    beat('Contoh: akar dikali 2','DARI AKAR 2 DAN 3 MENJADI 4 DAN 6',r'f\left(\frac x2\right)=\frac{x^2}{4}-\frac{5x}{2}+6=0',r'x^2-10x+24=0','Kalikan seluruh persamaan dengan 4.',
         'Contohnya akar lama dua dan tiga dikali dua, menjadi empat dan enam. Masukkan eks per dua ke persamaan lama. Muncul eks kuadrat per empat dikurangi lima eks per dua ditambah enam. Kalikan semuanya dengan empat, menjadi eks kuadrat dikurangi sepuluh eks ditambah dua puluh empat.',cue='Kalikan semuanya')
    beat('Akar baru kebalikan akar lama','SYARAT: AKAR LAMA TIDAK NOL',r'x=\frac1t\quad\Rightarrow\quad t=\frac1x',r'cx^2+bx+a=0,\qquad c\ne0','Koefisien a dan c bertukar; b tetap.',
         'Untuk akar baru satu per akar lama, kedua akar lama wajib tidak nol. Pada persamaan kuadrat, ini setara dengan ce tidak nol. Ganti te dengan satu per eks, lalu kalikan eks kuadrat. Hasilnya ce eks kuadrat ditambah be eks ditambah aa. Koefisien depan dan belakang bertukar.',cue='Hasilnya ce eks')
    beat('Contoh kebalikan: 1/2 dan 1/3','JUMLAH 5/6, HASIL KALI 1/6',r't^2-5t+6=0',r'6x^2-5x+1=0','Syarat c ≠ 0 memastikan persamaan baru tetap kuadrat.',
         'Dari persamaan lama te kuadrat dikurangi lima te ditambah enam, akar kebalikannya setengah dan sepertiga. Tukar koefisien satu dan enam. Persamaan barunya enam eks kuadrat dikurangi lima eks ditambah satu. Kalau ce nol, ada akar lama nol, jadi cara kebalikan ini tidak boleh langsung dipakai.',cue='Persamaan barunya')
    beat('Akar baru berupa kuadrat akar lama','GUNAKAN IDENTITAS BAGIAN A',r'S_{\rm baru}=S^2-2P,\qquad P_{\rm baru}=P^2',r'x^2-(S^2-2P)x+P^2=0','Hindari t = √x; gunakan jumlah dan hasil kali.',
         'Kalau akar baru adalah kuadrat masing masing akar lama, gunakan jumlah dan hasil kali. Jumlah barunya es kuadrat dikurangi dua pe. Hasil kali barunya pe kuadrat. Jadi persamaannya mengikuti pola ini. Cara ini aman, karena tidak perlu memilih cabang akar kuadrat saat melakukan invers.', 'C · Kuadrat dan perbandingan akar','Jadi persamaannya')
    beat('Bentuk koefisien untuk kuadrat akar','KALIKAN DENGAN a²',r'a^2x^2-(b^2-2ac)x+c^2=0',r'S=5,\ P=6\quad\Rightarrow\quad x^2-13x+36=0','Contoh akar baru: 4 dan 9.',
         'Jika es dan pe diganti dengan koefisien, bentuknya aa kuadrat eks kuadrat dikurangi be kuadrat dikurangi dua aa ce, kali eks, ditambah ce kuadrat. Untuk akar lama dua dan tiga, akar barunya empat dan sembilan. Jumlahnya tiga belas dan hasil kalinya tiga puluh enam.',cue='Untuk akar lama')
    beat('Akar baru berupa perbandingan','KEDUA AKAR LAMA HARUS TIDAK NOL',r'r_1=\frac{x_1}{x_2},\qquad r_2=\frac{x_2}{x_1}',r'S_{\rm baru}=\frac{S^2-2P}{P},\quad P_{\rm baru}=1','Syarat P ≠ 0, setara dengan c ≠ 0.',
         'Kalau akar barunya eks satu per eks dua dan kebalikannya, syaratnya kedua akar lama tidak nol. Jumlah baru adalah es kuadrat dikurangi dua pe, semuanya dibagi pe. Hasil kali barunya satu. Ini contoh hubungan akar dari bagian aa yang langsung dipakai untuk membangun persamaan.',cue='Jumlah baru')
    beat('Rumus dan contoh perbandingan akar','DARI AKAR 2 DAN 3',r'acx^2-(b^2-2ac)x+ac=0',r'6x^2-13x+6=0','Akar baru 2/3 dan 3/2; jumlahnya 13/6.',
         'Setelah penyebut dihilangkan, persamaannya aa ce eks kuadrat dikurangi be kuadrat dikurangi dua aa ce, kali eks, ditambah aa ce. Untuk akar lama dua dan tiga, hasilnya enam eks kuadrat dikurangi tiga belas eks ditambah enam. Akar barunya dua per tiga dan tiga per dua.',cue='Untuk akar lama')
    beat('Transformasi gabungan: 2t − 1','SATU INVERS UNTUK DUA OPERASI',r'x=2t-1\quad\Rightarrow\quad t=\frac{x+1}{2}',r'f\left(\frac{x+1}{2}\right)=0','Bisa juga: S baru = 2S − 2; P baru = 4P − 2S + 1.',
         'Kalau transformasinya gabungan, jangan panik. Misalnya akar baru dua kali akar lama dikurangi satu. Balik hubungannya menjadi te sama dengan eks ditambah satu, dibagi dua. Masukkan bentuk itu ke persamaan lama. Bisa juga lewat jumlah baru dua es dikurangi dua, dan hasil kali baru empat pe dikurangi dua es ditambah satu.', 'C · Transformasi gabungan','Masukkan bentuk itu')
    beat('Contoh gabungan: akar baru 3 dan 5','DARI S = 5 DAN P = 6',r'S_{\rm baru}=2(5)-2=8,\quad P_{\rm baru}=4(6)-2(5)+1=15',r'x^2-8x+15=0','Cek: 2(2)−1 = 3 dan 2(3)−1 = 5.',
         'Pada contoh yang sama, es lima dan pe enam. Jumlah barunya delapan. Hasil kali barunya dua puluh empat dikurangi sepuluh ditambah satu, yaitu lima belas. Jadi persamaan barunya eks kuadrat dikurangi delapan eks ditambah lima belas. Cek akar baru tiga dan lima, semuanya cocok.',cue='Jadi persamaan barunya')
    beat('Tiga bagian, satu alur','RANGKUMAN A · B · C',r'D=b^2-4ac,\qquad S=-\frac ba,\qquad P=\frac ca',r'x^2-S_{\rm baru}x+P_{\rm baru}=0','Cari akar → baca sifatnya → bangun persamaan baru.',
         'Sekarang alurnya lengkap. Bagian aa untuk mencari akar dan mengolah hubungannya. Bagian be memakai diskriminan, jumlah, dan hasil kali untuk membaca sifat akar. Bagian ce menyusun persamaan dari jumlah dan hasil kali akar baru, atau substitusi invers. Selalu cek syarat pembagian dan tanda. Pahami hubungannya, rumusnya jadi lebih masuk akal.', 'Rangkuman A, B, dan C','Bagian ce')
    beats=[intro,*old[1:],*extra]
    for i,b in enumerate(beats):b['part']='Intro' if i==0 else ('A' if i<=36 else ('B' if i<53 else 'C'))
    (TOPIC/'content.json').write_text(json.dumps(beats,ensure_ascii=False,indent=2),encoding='utf-8')
    # Only changed intro + genuinely new explanations are sent to Edge TTS.
    (TOPIC/'audio/additions.txt').write_text('\n'.join(b['vo'] for b in [intro,*extra])+'\n',encoding='utf-8')
    (TOPIC/'audio/vo.txt').write_text('\n'.join(b['vo'] for b in beats)+'\n',encoding='utf-8')
    print(f'{len(beats)} beats, {len(extra)} added; existing 36 A narration beats retained')

if __name__=='__main__':main()
