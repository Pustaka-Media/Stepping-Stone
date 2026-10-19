# Catatan riset terarah Buku 10

**Snapshot putaran riset: dicatat lalu berhenti menunggu persetujuan.** Pembangunan selanjutnya kini telah diotorisasi dan memakai bekal ini; status aktif pada `peta_pembangunan_r02.json`. Tidak ada Bab/Sub Bab final, Brief, spec produksi, atau target Blueprint yang dibangun pada putaran ini.

Setiap ID di bawah dapat dicari pada `bekal_riset_buku_10.json`. URL/bagian pembacaan/koreksi sumber ada pada `sumber_riset.json`. Contoh merupakan bekal lokal, belum fixture produksi.

## B10-T01 — Aritmetika yang memeriksa hasilnya sendiri
- **Layak:** Konjugasi menyatukan pembagian dan modulus, bukan hafalan aturan i.
- **Inti/metode:** z conj(z)=|z|²=x²+y²; 1/z=conj(z)/|z|².
- **Syarat/batas:** Penyebut z≠0; Im(x+iy)=y real.
- **Contoh:** (3+4i)/(1+2i)=11/5−(2/5)i; kalikan kembali.
- **Jebakan:** Modulus bukan x²+y²; |0|=0, bukan positif.
- **Jejak:** R02-S27.

## B10-T02 — Polar, Euler, dan pilihan argumen
- **Layak:** Satu bilangan memiliki banyak argumen tetapi nilai yang sama.
- **Inti/metode:** z=r exp(iθ), θ modulo 2π; exp(i(a+b))=exp(ia)exp(ib).
- **Syarat/batas:** Argumen hanya untuk z≠0; tetapkan interval Arg utama.
- **Contoh:** −1+i: r=√2, Arg=3π/4; arctan(y/x) tanpa kuadran memberi salah.
- **Jebakan:** Arg(z₁z₂) tidak selalu jumlah dua Arg utama tanpa penyesuaian 2π.
- **Jejak:** R02-S27.

## B10-T03 — De Moivre dan semua akar, bukan satu jawaban
- **Layak:** Memisahkan pangkat bulat dari ekstraksi akar bercabang.
- **Inti/metode:** z_k=R^(1/n) exp(i(φ+2πk)/n), k=0,…,n−1.
- **Syarat/batas:** R>0 dan n bulat positif; jika w=0 hanya satu akar berbeda yaitu 0.
- **Contoh:** Akar z⁴=−16: 2 exp(i(π/4+kπ/2)); substitusikan pangkat keempat.
- **Jebakan:** Jangan menghilangkan k atau memakai aturan akar real untuk semua kompleks.
- **Jejak:** R02-S27.

## B10-T04 — Akar persatuan sebagai penyaring jumlah
- **Layak:** Keunikan aljabar: jumlah fase saling membatalkan; cocok untuk latihan eksak.
- **Inti/metode:** ζ=exp(2πi/n); Σ(k=0..n−1)ζ^(mk)=n bila n membagi m, selain itu 0.
- **Syarat/batas:** Turunan lokal dari deret geometri hingga dan daftar akar S27; tidak membangun algoritme FFT.
- **Contoh:** n=4,ζ=i: jumlah pangkat m=1 adalah 0 dan m=4 adalah 4.
- **Jebakan:** Primitif iff gcd(k,n)=1 untuk ζ^k; bukti orde lokal, bukan menganggap setiap akar primitif.
- **Jejak:** R02-S27.

## B10-T05 — Logaritma dan pangkat yang memerlukan domain
- **Layak:** Identitas real tidak dapat dipindahkan tanpa pilihan cabang.
- **Inti/metode:** log z=ln|z|+i(arg z+2πk); cabang Log; z^a=exp(a Log z).
- **Syarat/batas:** z≠0; cabang analitik pada domain terbuka yang sesuai, misalnya C tanpa sumbu real nonpositif.
- **Contoh:** Log((-1)(-1))=0 sedangkan Log(-1)+Log(-1)=2πi jika memakai nilai utama pada bilangan itu.
- **Jebakan:** Nilai utama pada cut tidak berarti fungsi holomorf melintasi cut; log 0 tak terdefinisi.
- **Jejak:** R02-S27, R02-S28.

## B10-T06 — Turunan kompleks bukan sekadar dua turunan real
- **Layak:** Konjugasi menjadi jembatan dari Buku 09 real-linear ke kegagalan holomorfi.
- **Inti/metode:** f′(z₀)=lim(h→0)(f(z₀+h)−f(z₀))/h harus sama untuk semua lintasan.
- **Syarat/batas:** Bedakan terdiferensial pada titik dari holomorf di lingkungan terbuka.
- **Contoh:** conj(h)/h memberi 1 pada h real dan −1 pada h imajiner.
- **Jebakan:** Dua lintasan berbeda menolak limit; dua lintasan sama belum membuktikan limit.
- **Jejak:** R02-S28.

## B10-T07 — Cauchy–Riemann dan Jacobian khusus
- **Layak:** Menghubungkan analisis kompleks dengan matriks perkalian kompleks.
- **Inti/metode:** u_x=v_y, u_y=−v_x; J=[a,−b;b,a] saat f′=a+ib.
- **Syarat/batas:** CR perlu jika turunan kompleks ada; CR cukup dengan u,v C1 di lingkungan. Bukti cukup dirancang lokal dari diferensiabilitas real.
- **Contoh:** f(z)=z²: J=[2x,−2y;2y,2x]; cocokkan 2z.
- **Jebakan:** CR di satu titik tanpa regularitas tidak cukup untuk klaim holomorf.
- **Jejak:** R02-S28.

## B10-T08 — Integral kontur dan informasi dari batas
- **Layak:** Formula Cauchy membuat nilai interior ditentukan data pada kurva.
- **Inti/metode:** ∫γ f(z)dz=∫ f(γ(t))γ′(t)dt; ∮ f(z)/(z−a) dz=2πif(a).
- **Syarat/batas:** Kurva tertutup sederhana piecewise C1 positif; f holomorf di lingkungan kurva DAN interior; a di dalam. Definisi parametrik diturunkan dari bekal Calculus.
- **Contoh:** ∮|z|=1 dz/z=2πi; orientasi balik memberi −2πi, padahal 1/z holomorf pada annulus.
- **Jebakan:** Tidak boleh menyatakan integral nol hanya karena holomorf pada lintasan tanpa interior.
- **Jejak:** R02-S30, R02-S32.

## B10-T09 — Taylor versus Laurent: domain bagian dari jawaban
- **Layak:** Satu rumus fungsi dapat menghasilkan seri berbeda di annulus berbeda.
- **Inti/metode:** Taylor a_n=f^(n)(a)/n!; Laurent mencakup pangkat negatif pada annulus holomorfi.
- **Syarat/batas:** Sebut pusat dan daerah konvergensi; klasifikasi lokal pada disk berlubang.
- **Contoh:** 1/[z(z−1)]=−1/z−1−z−… untuk 0<|z|<1; =Σ(j≥0)z^(−j−2) untuk |z|>1.
- **Jebakan:** Seri annulus luar tidak boleh dipakai membaca residu lokal di 0.
- **Jejak:** R02-S31, R02-S32.

## B10-T10 — Singularitas dan residu bukan sinonim
- **Layak:** Membedakan removable, pole dan essential dengan principal part.
- **Inti/metode:** Res(f,a)=koefisien (z−a)^−1; pole sederhana p/q memberi p(a)/q′(a).
- **Syarat/batas:** p,q holomorf, q(a)=0,q′(a)≠0; p(a)≠0 memastikan benar pole, jika nol cek pembatalan.
- **Contoh:** sin z/z removable dengan limit 1; sin z/z² pole sederhana residu 1; exp(1/z) essential.
- **Jebakan:** Residu nol tidak menyatakan fungsi holomorf: 1/z² pole beresidu nol.
- **Jejak:** R02-S31, R02-S32.

## B10-T11 — Teorema residu dengan hipotesis yang terlihat
- **Layak:** Menghitung integral melalui data singularitas lokal, bukan parameterisasi panjang.
- **Inti/metode:** ∮γ f dz=2πi ΣRes(f,a_j).
- **Syarat/batas:** Kurva sederhana positif, finitely many isolated singularities interior, tiada singularitas pada kurva, holomorf pada lingkungan sisanya.
- **Contoh:** 1/[z(z²+1)] pada |z|=2: residu 1,−1/2,−1/2 sehingga integral 0.
- **Jebakan:** Pole pada kontur tidak boleh langsung dimasukkan; integral principal value bukan topik inti.
- **Jejak:** R02-S32.

## B10-T12 — Möbius: tiga titik, satu peta, dan matriks
- **Layak:** Bagian khas Buku 10: aturan pecahan linear terhubung komposisi matriks Buku 08.
- **Inti/metode:** T(z)=(az+b)/(cz+d), ad−bc≠0; matriks dikalikan skalar tak nol memberi peta sama; komposisi sesuai produk.
- **Syarat/batas:** Tangani pole/∞ pada bidang diperluas; tiga input dan tiga output masing-masing berbeda. Bukan peta linear V→V Buku 09.
- **Contoh:** T(z)=(z−i)/(z+i) mengirim i→0,0→−1,∞→1, setengah-bidang atas ke disk; invers z=i(1+w)/(1−w).
- **Jebakan:** Conformal lokal perlu f′≠0; citra sumbu real berhingga adalah lingkaran unit tanpa 1. Teori geometri panjang dirujuk keluar.
- **Jejak:** R02-S29.
