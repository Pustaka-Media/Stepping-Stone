<h1>Distribusi Bilangan Prima: Bertrand, Sebaran, dan Batas Pencacah Prima</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 12. Teori Bilangan / 01. Keterbagian, Keprimaan, dan Faktorisasi / Buku 04</p>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Buku 04 mengkaji distribusi bilangan prima secara elementer: fungsi pencacah $\pi(x)$, bukti klasik ketakterhinggaan prima, fungsi Chebyshev $\theta(x)$ dan $\psi(x)$, batas atas dan bawah Chebyshev, pembuktian Erdős atas Postulat Bertrand, taksiran jumlah resiprokal prima (Mertens), celah prima, dan pengantar Teorema Bilangan Prima (PNT). Teorema Dasar Aritmatika dibahas pada Buku 02, konjektur prima terbuka (kembar, Goldbach) pada Buku 38, serta konvergensi deret dan analisis batas kompleksnya pada cabang Calculus.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed.). Oxford University Press (Ch. 1–2, Primes &amp; Infinitude; Ch. 22, The Series of Primes, Chebyshev, Bertrand, &amp; Mertens).</li>
  <li><strong>[S2]</strong> Apostol, T. M. (1976). <em>Introduction to Analytic Number Theory</em>. Springer (Ch. 4, Some Elementary Theorems on the Distribution of Prime Numbers).</li>
  <li><strong>[S3]</strong> Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill (Ch. 3.2–3.3, Infinitude of Primes &amp; Sieve of Eratosthenes).</li>
  <li><strong>[S4]</strong> Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). Wiley (Ch. 8.1–8.2, Chebyshev's Estimates &amp; Bertrand's Postulate).</li>
</ul>

<details>
<summary><h2>Bab 1: Ketakterhinggaan Bilangan Prima</h2></summary>
<p><strong>Catatan:</strong> Meninjau ragam pembuktian bahwa himpunan prima $\mathbb{P}$ tidak berhingga.</p>

  <details>
  <summary><h3>A. Bukti klasik Euclid dengan $N = p_1\cdots p_k + 1$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan himpunan prima tak berhingga memakai kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti Euclid lengkap tanpa salah mengira $N$ sendiri pasti prima.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap bilangan bulat $\gt 1$ punya faktor prima; $N$ tak terbagi oleh satu pun $p_i$ dalam daftar berhingga. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N = \left(\prod_{i=1}^k p_i\right) + 1 \implies \exists p \mid N,\; p \notin \{p_1,\dots,p_k\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan hanya ada berhingga prima $p_1,\dots,p_k$. 2) Bentuk $N = p_1\cdots p_k + 1$. 3) Ambil pembagi prima $q \mid N$. 4) Tunjukkan $q$ membagi $N - p_1\cdots p_k = 1$ jika $q$ ada di daftar, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kritis: $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 30.031 = 59 \cdot 509$ (komposit, bukan prima!). Latihan: Temukan faktor prima baru dari $2\cdot 3\cdot 5\cdot 7 + 1 = 211$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim bilangan Euclid $p_k\#+1$ selalu prima.</p>
  <h4>Keterkaitan</h4>
  <p>Titik awal seluruh teori sebaran prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan $p_1\cdots p_k + 1$ selalu merupakan bilangan prima.</p>
  </details>

  <details>
  <summary><h3>B. Prima dalam barisan aritmatika $4k+3$ dan $6k+5$</h3></summary>
  <p><strong>Catatan:</strong> Adaptasi bukti Euclid untuk membuktikan tak hingga prima berpola khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan tak hingga prima berbentuk $4k+3$ dan $6k+5$.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil kali bilangan berbentuk $4k+1$ selalu berbentuk $4k+1$, sehingga $N = 4p_1\cdots p_k - 1$ wajib memuat faktor prima $4k+3$. Rujukan: [S1] Ch. 2.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N = 4(p_1\cdots p_k) - 1 \equiv 3 \pmod 4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar berhingga prima $4k+3$. 2) Bentuk $N = 4P - 1$. 3) Catat tak semua faktor prima $N$ bisa berbentuk $4k+1$. 4) Simpulkan ada faktor prima $4k+3$ di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk daftar $\{3, 7\}$: $N = 4(21)-1 = 83$ (prima $4k+3$). Untuk $\{3,7,11\}$: $N = 923 = 13 \cdot 71$ (memuat $71 \equiv 3 \pmod 4$). Latihan: Buktikan ada tak hingga prima berbentuk $6k+5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti serupa tidak bekerja untuk $4k+1$ tanpa residu kuadratik.</p>
  <h4>Keterkaitan</h4>
  <p>Pratinjau elementer Teorema Dirichlet.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $4P+1$ membuktikan ketakterhinggaan prima $4k+3$.</p>
  </details>

  <details>
  <summary><h3>C. Bukti Fermat menggunakan bilangan Fermat $F_n$</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa bilangan Fermat $F_n = 2^{2^n}+1$ saling koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketakterhinggaan prima dari barisan tak berhingga yang saling koprima berpasangan.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $F_n - 2 = F_0 F_1 \cdots F_{n-1}$ menjamin $\gcd(F_m, F_n) = 1$ untuk $m \ne n$. Rujukan: [S1] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(F_m, F_n) = 1 \quad (m \ne n), \quad F_n = 2^{2^n} + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan identitas rekursif $F_n - 2 = \prod_{k=0}^{n-1} F_k$. 2) Ambil $d = \gcd(F_m, F_n)$ ($m \lt  n$). 3) Karena $d \mid 2$ dan $F_n$ ganjil, maka $d=1$. 4) Pilih satu prima dari tiap $F_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$F_0=3, F_1=5, F_2=17, F_3=257, F_4=65537$, semuanya saling koprima. Latihan: Tunjukkan bahwa $F_2 = 17$ memenuhi $F_2 - 2 = F_0 F_1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim semua $F_n$ prima ($F_5 = 641 \cdot 6700417$).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh indah bukti konstruktif via barisan koprima.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan Fermat selalu prima untuk semua $n$.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Saidak (2006) yang ultra-singkat</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi rekursif $N_2 = n(n+1)$ yang melipatgandakan faktor prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bukti modern bahwa selalu ada bilangan dengan minimal $k$ faktor prima berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $N$ dan $N+1$ saling koprima, $N(N+1)$ pasti memiliki setidaknya satu faktor prima baru lebih banyak daripada $N$. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\omega(N(N+1)) \ge \omega(N) + 1 \quad (N \ge 2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari sembarang $n \gt  1$ (punya minimal 1 faktor prima). 2) Bentuk $N_1 = n(n+1)$ (minimal 2 faktor prima berbeda). 3) Ulangi $N_{k+1} = N_k(N_k+1)$ tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mulai $n=2$: $N_1 = 2\cdot 3 = 6$ (2 prima), $N_2 = 6\cdot 7 = 42$ (3 prima), $N_3 = 42\cdot 43 = 1806$ (4 prima: 2,3,7,43). Latihan: Lanjutkan sampai $N_4$ dan hitung jumlah faktor primanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat ringkas tetapi tidak langsung memberi batas bawah ketat $\pi(x)$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi galeri bukti Euclid dan Fermat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $N_k+1$ selalu prima di setiap tahap.</p>
  </details>

  <details>
  <summary><h3>E. Bukti Erdős dari jumlah resiprokal $\sum 1/p = \infty$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ketakterhinggaan prima juga otomatis tersirat dari divergensi $\sum_{p \le x} 1/p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan batas atas bilangan yang hanya memakai prima kecil dengan ketakterhinggaan $\mathbb{P}$.</p>
  <h4>Poin bahasan</h4>
  <p>Jika prima hanya ada $k$, jumlah bilangan $\le x$ berbentuk $m^2 s$ ($s$ bebas kuadrat) dibatasi $2^k \sqrt{x} \lt  x$ untuk $x \gt  4^k$. Rujukan: [S1] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N(x) \le 2^k \sqrt{x} \lt  x \quad (x \gt  4^k)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis setiap $n \le x$ sebagai $m^2 s$ dengan $s$ bebas kuadrat. 2) Hitung kemungkinan $s \le 2^k$ dan $m \le \sqrt{x}$. 3) Bandingkan $2^k\sqrt{x}$ terhadap $x$ untuk kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan teknik ini, untuk $x = 100$ kita peroleh batas $\pi(x) \gt  \frac{1}{2}\log_2 x$ secara gratis! Latihan: Buktikan $\pi(x) \ge \log_2\log_2 x$ dari metode Fermat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah $\log x$ masih jauh dari kebenaran $x/\ln x$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami ke fungsi pencacah $\pi(x)$ di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $s$ hanya memilih eksponen $0$ atau $1$ untuk tiap prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi Pencacah Prima $\pi(x)$ dan Data Empiris</h2></summary>
<p><strong>Catatan:</strong> Mengenal sifat tangga, perilaku lokal, dan aproksimasi Gauss–Legendre untuk $\pi(x)$.</p>

  <details>
  <summary><h3>A. Definisi formal dan sifat tangga $\pi(x)$</h3></summary>
  <p><strong>Catatan:</strong> Fungsi tak turun kanan-kontinu yang melompat tepat 1 di setiap bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan grafik $\pi(x)$ untuk nilai riil $x \gt  0$.</p>
  <h4>Poin bahasan</h4>
  <p>$\pi(x) = |\{p \in \mathbb{P} : p \le x\}|$; nilai $\pi(10)=4$, $\pi(100)=25$, $\pi(1000)=168$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) = \sum_{p \le x} 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh prima $p \le \lfloor x \rfloor$. 2) Hitung banyaknya elemen. 3) Verifikasi fungsi bernilai sama untuk seluruh $x \in [p_k, p_{k+1})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=10$, prima adalah $\{2,3,5,7\} \implies \pi(10)=4$. Untuk $x=10{,}9$, nilainya tetap $4$. Latihan: Hitung $\pi(30)$ dan $\pi(50)$ menggunakan saringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi diskret; batas integral dipelajari di Calculus.</p>
  <h4>Keterkaitan</h4>
  <p>Besaran utama yang ditaksir sepanjang buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketaksamaan tegas $p \lt  x$ padahal konvensi baku adalah $p \le x$.</p>
  </details>

  <details>
  <summary><h3>B. Kepadatan prima lokal $\pi(x)/x$</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bahwa proporsi bilangan prima meluruh lambat mendekati $0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa prima makin jarang tetapi tetap muncul tak berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $\pi(100)/100 = 0{,}25$, $\pi(1000)/1000 = 0{,}168$, turun seiring $1/\ln x$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{x \to \infty} \frac{\pi(x)}{x} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\pi(x)/x$ pada perpangkatan sepuluh. 2) Bandingkan dengan $1/\ln x$. 3) Catat laju peluruhan logaritmik yang sangat lambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $x=10^3$, $1/\ln(1000) \approx 0{,}145$ dibanding aktual $0{,}168$. Latihan: Hitung rasio $x/\ln x$ terhadap $\pi(x)=168$ pada $x=1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim rasio sama persis untuk $x$ kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi pencarian fungsi asimtotik yang tepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\pi(x)/x \to 0$ berarti jumlah prima berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Dugaan Legendre dan Gauss ($x/\ln x$ vs $\operatorname{Li}(x)$)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan antara aproksimasi aljabar $x/\ln x$ dan integral logaritmik $\operatorname{Li}(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan galat relatif kedua taksiran klasik pada data nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Gauss mengamati peluang sebuah bilangan dekat $x$ bersifat prima kira-kira $1/\ln x$, menghasilkan $\operatorname{Li}(x) = \int_2^x \frac{dt}{\ln t}$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) \sim \frac{x}{\ln x} \sim \operatorname{Li}(x) = \int_2^x \frac{dt}{\ln t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $x/\ln x$ dan $x/(\ln x - 1{,}08366)$ (Legendre). 2) Bandingkan keduanya terhadap nilai aktual $\pi(x)$. 3) Amati bahwa $\operatorname{Li}(x)$ jauh lebih akurat untuk $x$ besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=10^6$: $\pi(x)=78.498$, sedangkan $x/\ln x \approx 72.382$ (galat $-7{,}8\%$) dan $\operatorname{Li}(x) \approx 78.628$ (galat hanya $+0{,}17\%$). Latihan: Hitung galat relatif $x/\ln x$ pada $x=100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perselisihan tanda $\operatorname{Li}(x) - \pi(x)$ (angka Skewes) melampaui cakupan elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi historis lahirnya Teorema Bilangan Prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $x/\ln x$ selalu lebih besar dari $\pi(x)$ padahal ia terlalu kecil untuk $x$ moderat.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan $\pi(x)$ dengan prima ke-$n$ ($p_n$)</h3></summary>
  <p><strong>Catatan:</strong> Ekuivalensi asimtotik antara $\pi(x) \sim x/\ln x$ dan $p_n \sim n \ln n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir ukuran bilangan prima ke-$n$ dari pengetahuan perilaku $\pi(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan mensubstitusikan $x = p_n$, diperoleh $n = \pi(p_n) \sim p_n / \ln p_n$, yang terbalik menjadi $p_n \sim n \ln n$. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_n \sim n \ln n \quad (n \to \infty)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi $x = p_n$ ke rumus $\pi(x)$. 2) Ambil logaritma untuk menunjukkan $\ln p_n \sim \ln n$. 3) Kalikan silang untuk memperoleh $p_n \sim n \ln n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=100$, $n\ln n \approx 461$, sementara prima ke-100 aktual adalah $p_{100} = 541$. Latihan: Taksir $p_{1000}$ dengan $n\ln n$ dan bandingkan dengan nilai aktual $7919$.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran lebih tajam memakai $n(\ln n + \ln\ln n - 1)$ (Rosser–Schoenfeld).</p>
  <h4>Keterkaitan</h4>
  <p>Berguna pada analisis algoritma dan pencarian prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p_n \approx n \ln n$ selalu tepat untuk $n \lt  20$.</p>
  </details>

  <details>
  <summary><h3>E. Saringan Eratosthenes sebagai alat ukur pencacahan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan proses pencoretan kelipatan prima $\le \sqrt{x}$ dengan inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan rumus Legendre eksak untuk $\pi(x) - \pi(\sqrt{x}) + 1$ pada nilai kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap bilangan komposit $\le x$ memiliki minimal satu faktor prima $\le \sqrt{x}$. Rujukan: [S3] Ch. 3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) = \pi(\sqrt{x}) - 1 + \phi(x, \pi(\sqrt{x}))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan prima $p_1,\dots,p_r \le \sqrt{x}$. 2) Hitung bilangan $\le x$ yang tak terbagi oleh satu pun $p_i$ via inklusi-eksklusi. 3) Kurangkan 1 (untuk angka 1) dan tambahkan $r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=30$ ($p \le 5$: 2,3,5): tersisa $30 - (15+10+6) + (5+3+2) - 1 = 8$ bilangan ($1,7,11,13,17,19,23,29$), jadi $\pi(30) = 3 - 1 + 8 = 10$. Latihan: Gunakan metode Legendre untuk menghitung $\pi(50)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $x$ besar, galat pembulatan inklusi-eksklusi meledak (masalah paritas).</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar menuju teori saringan (<em>sieve theory</em>) modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan angka $1$ atau menambahkan kembali prima $\le \sqrt{x}$.</p>
  </details>

  <details>
  <summary><h3>F. Tabel ringkas nilai batas dan benchmark $\pi(10^k)$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan titik acuan numerik untuk memverifikasi semua batas Chebyshev dan PNT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai data tabel eksak untuk mengecek ketajaman pertidaksamaan teoretis.</p>
  <h4>Poin bahasan</h4>
  <p>Titik acuan: $\pi(10^1)=4$, $\pi(10^2)=25$, $\pi(10^3)=168$, $\pi(10^4)=1229$, $\pi(10^5)=9592$, $\pi(10^6)=78498$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\pi(x)}{x/\ln x}: \; 1{,}16 \text{ di } 10^3 \to 1{,}08 \text{ di } 10^6$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih beberapa nilai $x=10^k$. 2) Hitung rasio $\pi(x)/(x/\ln x)$. 3) Amati konvergensi monoton lambat menuju angka $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=10^4$: $10000/\ln(10000) \approx 1085{,}7$, rasio $1229/1085{,}7 \approx 1{,}132$. Latihan: Periksa rasio pada $x=10^5$ terhadap nilai $9592$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai eksak di atas $10^6$ dihitung lewat metode Meissel–Lehmer di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur empiris sepanjang Bab 3–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio $1{,}08$ di $10^6$ berarti limitnya bukan $1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Faktorial dan Teorema Legendre</h2></summary>
<p><strong>Catatan:</strong> Alat hitung eksponen prima $v_p(n!)$ yang menjadi mesin utama batas Chebyshev dan Bertrand.</p>

  <details>
  <summary><h3>A. Rumus Legendre untuk $v_p(n!)$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pangkat tertinggi prima $p$ yang membagi $n!$ secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan valuasi $p$-adik faktorial dan koefisien binomial tanpa menguraikan $n!$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kelipatan $p^k$ menyumbang satu faktor $p$ tambahan di dalam perkalian $1\cdot 2\cdots n$. Rujukan: [S4] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p(n!) = \sum_{k=1}^{\infty} \left\lfloor \frac{n}{p^k} \right\rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi $n$ dengan $p, p^2, p^3, \dots$ sambil mengambil nilai lantai. 2) Berhenti saat $p^k \gt  n$. 3) Jumlahkan seluruh hasil bagi lantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $100!$ dan $p=5$: $\lfloor 100/5 \rfloor + \lfloor 100/25 \rfloor = 20 + 4 = 24$ (jumlah nol di akhir $100!$). Latihan: Hitung $v_2(100!)$ dan $v_3(50!)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk basis $p$ <strong>prima</strong>, bukan bilangan komposit.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci analisis faktorisasi koefisien binomial $\binom{2n}{n}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Legendre langsung untuk basis komposit seperti $6$ atau $10$.</p>
  </details>

  <details>
  <summary><h3>B. Representasi digit basis-$p$ untuk $v_p(n!)$</h3></summary>
  <p><strong>Catatan:</strong> Identitas elegan $v_p(n!) = \frac{n - s_p(n)}{p-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung eksponen prima faktorial langsung dari jumlah digit $n$ dalam basis $p$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjumlahkan deret geometri pada koefisien digit basis-$p$ menghasilkan rumus tertutup bersih. Rujukan: [S4] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p(n!) = \frac{n - s_p(n)}{p - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah $n$ ke dalam representasi basis $p$. 2) Hitung jumlah semua digitnya $s_p(n)$. 3) Evaluasi $(n - s_p(n))/(p-1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=100$ dalam basis $5$ ($400_5$): $s_5(100)=4$, maka $v_5(100!) = (100-4)/4 = 24$, tepat sama dengan subbab A! Latihan: Hitung $v_2(2^k!)$ menggunakan rumus ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk membuktikan sifat keterbagian koefisien binomial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan dengan aritmatika basis.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menggunakan jumlah digit basis 10 untuk $p \ne 10$.</p>
  </details>

  <details>
  <summary><h3>C. Valuasi $p$-adik koefisien binomial sentral $\binom{2n}{n}$</h3></summary>
  <p><strong>Catatan:</strong> Setiap suku $\lfloor 2n/p^k \rfloor - 2\lfloor n/p^k \rfloor$ hanya bernilai $0$ atau $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membatasi ukuran pangkat prima tertinggi yang membagi $\binom{2n}{n}$.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $\lfloor 2x \rfloor - 2\lfloor x \rfloor \in \{0, 1\}$, setiap pangkat prima $p^{v_p}$ memenuhi $p^{v_p} \le 2n$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p^{v_p\left(\binom{2n}{n}\right)} \le 2n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $v_p(\binom{2n}{n}) = \sum (\lfloor 2n/p^k\rfloor - 2\lfloor n/p^k\rfloor)$. 2) Catat tiap suku bernilai 0 atau 1. 3) Jumlah suku tak nol maksimal $\lfloor \log_p(2n) \rfloor$, sehingga $p^v \le 2n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\binom{10}{5} = 252 = 2^2\cdot 3^2\cdot 7$: $2^2=4 \le 10$, $3^2=9 \le 10$, $7^1=7 \le 10$. Latihan: Verifikasi batas $p^v \le 20$ untuk $\binom{20}{10}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ini menjadi kunci tunggal di bukti Erdős untuk Postulat Bertrand.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa $\binom{2n}{n}$ penuh oleh prima berukuran sedang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pangkat prima di $\binom{2n}{n}$ bisa sebesar $p^2 \gt  2n$.</p>
  </details>

  <details>
  <summary><h3>D. Ketidaksamaan dasar untuk $\binom{2n}{n}$</h3></summary>
  <p><strong>Catatan:</strong> Batas eksponensial $\frac{4^n}{2n} \le \binom{2n}{n} \le 4^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas bawah dan atas sederhana tanpa menggunakan rumus Stirling.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi $(1+1)^{2n} = \sum_{k=0}^{2n} \binom{2n}{k}$ memiliki suku tengah terbesar dan $2n+1$ suku. Rujukan: [S4] Ch. 8.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{4^n}{2n+1} \le \binom{2n}{n} \le 4^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perhatikan $\binom{2n}{n}$ adalah suku tunggal terbesar pada ekspansi binomial $(1+1)^{2n} = 4^n$. 2) Batas atas langsung $\binom{2n}{n} \lt  4^n$. 3) Batas bawah dengan membagi $4^n$ oleh banyaknya suku ($2n+1$, atau $2n$ untuk $n\ge 1$ setelah membuang dua suku ujung).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$: $4^5/10 = 102{,}4 \le 252 \le 1024$. Latihan: Buktikan bahwa $\binom{2n}{n} \ge \frac{4^n}{2n}$ untuk semua $n \ge 1$ lewat induksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas Stirling $\sim 4^n/\sqrt{\pi n}$ lebih tajam tetapi tidak diperlukan di bukti elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Alat utama pada bukti Chebyshev dan Bertrand.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\binom{2n}{n} \approx 2^n$ alih-alih $4^n$.</p>
  </details>

  <details>
  <summary><h3>E. Sifat prima besar $p \in (2n/3, n]$ pada $\binom{2n}{n}$</h3></summary>
  <p><strong>Catatan:</strong> Lembar ajaib Erdős: tidak ada prima di selang $(2n/3, n]$ yang membagi $\binom{2n}{n}$!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan lenyapnya seluruh prima besar di rentang $(2n/3, n]$ dalam faktorisasi $\binom{2n}{n}$.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $2n/3 \lt  p \le n$, maka $2p \le 2n \lt  3p$, sehingga $p$ muncul tepat 2 kali di $(2n)!$ dan 1 kali masing-masing di dua $n!$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{2n}{3} \lt  p \le n \implies p \nmid \binom{2n}{n} \quad (n \ge 3)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\lfloor 2n/p \rfloor = 2$ dan $\lfloor n/p \rfloor = 1$. 2) Cek $p^2 \gt  2n$ untuk $n \ge 3$ sehingga suku $k \ge 2$ nol semua. 3) Simpulkan $v_p(\binom{2n}{n}) = 2 - 2(1) = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$ ($2n/3 \approx 6{,}67$): prima $7$ tidak membagi $\binom{20}{10} = 184.756$. Latihan: Cek seluruh prima $p \in (8, 12]$ apakah membagi $\binom{24}{12}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku tegas saat $n \ge 3$ (untuk $n=2$, $p=2$ tidak di rentang).</p>
  <h4>Keterkaitan</h4>
  <p>Langkah penentu pembuktian Postulat Bertrand di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek syarat $p^2 \gt  2n$ saat $n \lt  3$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Fungsi Chebyshev $\theta(x)$ dan $\psi(x)$</h2></summary>
<p><strong>Catatan:</strong> Mengganti penghitungan diskret $\pi(x)$ dengan bobot logaritmik $\ln p$ yang lebih halus.</p>

  <details>
  <summary><h3>A. Definisi fungsi Chebyshev pertama $\theta(x)$</h3></summary>
  <p><strong>Catatan:</strong> Jumlah logaritma semua bilangan prima yang tidak melebihi $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai $\theta(x)$ dan menghubungkannya dengan primorial $x\#$.</p>
  <h4>Poin bahasan</h4>
  <p>$\theta(x) = \sum_{p \le x} \ln p = \ln\Bigl(\prod_{p \le x} p\Bigr)$. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta(x) = \sum_{p \le x} \ln p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh prima $p \le x$. 2) Kalikan menjadi primorial $x\# = \prod_{p\le x} p$. 3) Ambil logaritma natural untuk memperoleh $\theta(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=10$: $\theta(10) = \ln(2\cdot 3\cdot 5\cdot 7) = \ln(210) \approx 5{,}347$. Latihan: Hitung $\theta(13)$ dan bandingkan dengan nilai $x=13$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mulus secara analitik karena bertaut langsung dengan faktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Menggantikan $\pi(x)$ dalam pembuktian Chebyshev.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $\ln n$ untuk semua bilangan bulat alih-alih prima saja.</p>
  </details>

  <details>
  <summary><h3>B. Definisi fungsi Chebyshev kedua $\psi(x)$</h3></summary>
  <p><strong>Catatan:</strong> Jumlah bobot von Mangoldt $\Lambda(n)$ atas semua pangkat prima $p^k \le x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan $\psi(x)$ dalam bentuk $\sum_{p^k \le x} \ln p$ dan sebagai $\ln(\operatorname{lcm}(1,\dots,\lfloor x\rfloor))$.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi $\psi(x) = \theta(x) + \theta(x^{1/2}) + \theta(x^{1/3}) + \dots$. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\psi(x) = \sum_{n \le x} \Lambda(n) = \sum_{p^k \le x} \ln p = \ln\operatorname{lcm}(1, 2, \dots, \lfloor x\rfloor)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari pangkat prima terbesar $p^k \le x$ untuk tiap prima $p \le x$. 2) Jumlahkan $k \ln p$. 3) Verifikasi eksponensialnya sama persis dengan $\operatorname{lcm}(1,\dots,\lfloor x\rfloor)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=10$: $\operatorname{lcm}(1,\dots,10) = 2520$, sehingga $\psi(10) = \ln(2520) \approx 7{,}832$. Latihan: Hitung $\psi(10) - \theta(10)$ dan cocokkan dengan $\theta(\sqrt{10}) + \theta(10^{1/3})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sumbangan pangkat prima tinggi ($k \ge 2$) berorde $O(\sqrt{x}\ln x)$.</p>
  <h4>Keterkaitan</h4>
  <p>Fungsi utama pada teori bilangan analitik modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku $p^2, p^3 \le x$ saat menghitung $\psi(x)$.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan $\psi(x) - \theta(x) = O(\sqrt{x}\ln x)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kontribusi pangkat prima $k \ge 2$ dapat diabaikan secara asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa $\theta(x)/x$ dan $\psi(x)/x$ selalu memiliki limit yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap $p^k \le x$ ($k \ge 2$), $p \le \sqrt{x}$ dan $k \le \log_2 x$. Rujukan: [S2] Ch. 4.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$0 \le \psi(x) - \theta(x) \le 2\sqrt{x}\ln x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $\psi(x)-\theta(x) = \sum_{k=2}^{\lfloor \log_2 x\rfloor} \theta(x^{1/k})$. 2) Gunakan batas trivial $\theta(y) \le y \ln y$. 3) Kumpulkan suku terbesar pada $k=2$ dan sisa logaritmik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=100$, $\psi(100)-\theta(100) \approx 10{,}3$, jauh di bawah batas kasar $2\cdot 10\cdot \ln 100 \approx 92{,}1$. Latihan: Evaluasi $\psi(16)-\theta(16)$ secara eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Membuktikan ekuivalensi $\theta(x) \sim x \iff \psi(x) \sim x$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kedua fungsi Chebyshev dengan sangat rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih $\psi(x)-\theta(x)$ sebanding dengan $x$.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi $\pi(x) \sim x/\ln x \iff \theta(x) \sim x$</h3></summary>
  <p><strong>Catatan:</strong> Transformasi penjumlahan parsial Abel yang mengaitkan $\pi(x)$ dan $\theta(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mentransfer batas atas atau batas bawah dari $\theta(x)$ ke $\pi(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Secara kasar, $\theta(x) \le \pi(x)\ln x$, sedangkan ke arah sebaliknya kita pisahkan prima $\le x^\alpha$ dan prima $\gt  x^\alpha$. Rujukan: [S2] Ch. 4.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\theta(x)}{\ln x} \le \pi(x) \le \frac{\theta(x)}{\alpha \ln x} + x^{\alpha}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batas bawah langsung dari $\ln p \le \ln x$ untuk semua $p \le x$. 2) Batas atas dengan memecah jumlah di $x^\alpha$ ($0 \lt  \alpha \lt  1$): suku kecil $\le x^\alpha$, suku besar $\le \theta(x)/(\alpha\ln x)$. 3) Ambil $\alpha \to 1^-$ saat $x \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=1000$, $\theta(1000)/\ln(1000) \approx 138{,}5 \le 168$. Latihan: Buktikan bahwa $\theta(x) \le c_2 x$ langsung menyiratkan $\pi(x) \le c_2' x/\ln x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ini murni aljabar/elementer tanpa analisis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Alat terjemah utama antara fungsi Chebyshev dan $\pi(x)$.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\theta(x)$ dengan $\ln x$ tanpa memisahkan prima kecil di batas atas.</p>
  </details>

  <details>
  <summary><h3>E. Rumus Stirling ringkas dan $\ln(n!)$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan $\ln(n!) = n\ln n - n + O(\ln n)$ menggunakan jumlah Riemann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan logaritma koefisien binomial dalam batas Chebyshev.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan $\sum_{k=1}^n \ln k$ dengan integral $\int_1^n \ln t\,dt = n\ln n - n + 1$. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n\ln n - n + 1 \le \ln(n!) \le (n+1)\ln(n+1) - n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Manfaatkan sifat naik tegas fungsi $\ln t$. 2) Batasi tiap suku $\ln k$ di antara integral $[k-1, k]$ dan $[k, k+1]$. 3) Jumlahkan secara teleskopik untuk memperoleh batas atas dan bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$: $\ln(10!) \approx 15{,}104$, berada di antara $14{,}026$ dan $16{,}377$. Latihan: Gunakan batas ini untuk menunjukkan $\ln\binom{2n}{n} = 2n\ln 2 + O(\ln n)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membutuhkan konstanta $\sqrt{2\pi n}$ dari Stirling penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penaksiran $\psi(x)$ lewat rumus Chebyshev.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan suku $-n$ dalam aproksimasi $\ln(n!)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Batas Atas dan Bawah Chebyshev</h2></summary>
<p><strong>Catatan:</strong> Membuktikan eksistensi konstanta positif $c_1, c_2$ sehingga $c_1 \frac{x}{\ln x} \le \pi(x) \le c_2 \frac{x}{\ln x}$.</p>

  <details>
  <summary><h3>A. Batas atas primorial $\theta(n) \lt  n \ln 4$</h3></summary>
  <p><strong>Catatan:</strong> Bukti induksi ultra-elegan Erdős memakai koefisien binomial $\binom{2m+1}{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pertumbuhan linear $\theta(x) \le (\ln 4) x$ secara penuh elementer.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh prima $m+1 \lt  p \le 2m+1$ membagi $\binom{2m+1}{m}$, yang besarnya kurang dari $4^m$. Rujukan: [S4] Ch. 8.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta(n) \lt  n \ln 4 \quad (n \ge 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji kasus dasar $n = 1, 2$. 2) Untuk $n = 2m+1$ ganjil, pisahkan $\theta(2m+1) = \theta(m+1) + \sum_{m+1\lt p\le 2m+1} \ln p$. 3) Gunakan $\prod_{m+1\lt p\le 2m+1} p \mid \binom{2m+1}{m} \lt  4^m$ dan hipotesis induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$: $\theta(10) \approx 5{,}35 \lt  10\ln 4 \approx 13{,}86$. Latihan: Lengkapi kasus genap $n=2m$ menggunakan fakta bahwa $2m$ bukan prima untuk $m\ge 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $\ln 4 \approx 1{,}386$ masih bisa diperkecil menjadi $1{,}106$ (Chebyshev).</p>
  <h4>Keterkaitan</h4>
  <p>Salah satu bukti paling indah dalam seluruh teori bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\binom{2m+1}{m}$ muncul dua kali pada ekspansi $(1+1)^{2m+1}$ sehingga batasnya $2^{2m}=4^m$.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah $\psi(2n) \ge \frac{n \ln 4}{2}$ dari $\binom{2n}{n}$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $\binom{2n}{n} \mid \operatorname{lcm}(1,\dots,2n)$ untuk membatasi $\psi(2n)$ dari bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan $\pi(x) \ge c_1 \frac{x}{\ln x}$ secara tegas untuk seluruh $x \ge 2$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pangkat prima $p^v \mid \binom{2n}{n}$ memenuhi $p^v \le 2n$, sehingga $\ln\binom{2n}{n} \le \pi(2n)\ln(2n)$. Rujukan: [S2] Ch. 4.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(2n) \ge \frac{n \ln 4 - \ln(2n)}{\ln(2n)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari batas bawah $\binom{2n}{n} \ge \frac{4^n}{2n}$. 2) Gunakan $\binom{2n}{n} = \prod_{p\le 2n} p^{v_p} \le (2n)^{\pi(2n)}$. 3) Ambil logaritma kedua ruas dan bagi dengan $\ln(2n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=50$ ($2n=100$): batas bawah memberi $\pi(100) \ge (69{,}31 - 4{,}61)/4{,}61 \approx 14{,}0$ (aktual $25$). Latihan: Hitung batas bawah serupa untuk $2n=1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $\ln 2 \approx 0{,}693$ tidak seketat konstanta Chebyshev $0{,}921$.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung batas atas di subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $p^{v_p} \le n$ alih-alih $p^{v_p} \le 2n$.</p>
  </details>

  <details>
  <summary><h3>C. Trik kombinasi Chebyshev $\frac{x!}{\lfloor x/2\rfloor!\lfloor x/3\rfloor!\lfloor x/5\rfloor!}$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih fungsi $\psi$ dengan koefisien $1, -1, -1, -1, +1$ (identitas Chebyshev).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana Chebyshev mempersempit konstanta batas di $[0{,}921, 1{,}106]$.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi $\lfloor x\rfloor - \lfloor x/2\rfloor - \lfloor x/3\rfloor - \lfloor x/5\rfloor + \lfloor x/30\rfloor$ bernilai $0$ atau $1$ untuk semua $x$. Rujukan: [S1] Ch. 22.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$0{,}9212 \le \liminf \frac{\psi(x)}{x} \le \limsup \frac{\psi(x)}{x} \le 1{,}1056$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan fungsi tangga periodik $30$. 2) Evaluasi jumlah bobot lantai pada bilangan bulat $1\dots 30$. 3) Terapkan Stirling pada faktorial terkait untuk membaca konstanta $A = \frac{\ln 2}{2} + \frac{\ln 3}{3} + \frac{\ln 5}{5} - \frac{\ln 30}{30} \approx 0{,}92129$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai $A \approx 0{,}92129$ dan $\frac{6}{5}A \approx 1{,}10555$ langsung mengapit angka $1$ dengan selisih kurang dari $11\%$! Latihan: Verifikasi nilai fungsi periodik di $x = 1, 6, 7, 30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ini belum cukup untuk membuktikan $\psi(x)/x \to 1$ tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak ketajaman metode elementer abad ke-19.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyalin tanda plus pada suku $\lfloor x/30\rfloor$.</p>
  </details>

  <details>
  <summary><h3>D. Konsekuensi laju pertumbuhan: $\pi(x) = \Theta(x/\ln x)$</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan orde sejati jumlah bilangan prima menggunakan notasi asimtotik besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan batas dua sisi $c_1 x/\ln x \le \pi(x) \le c_2 x/\ln x$ pada soal terapan.</p>
  <h4>Poin bahasan</h4>
  <p>Batas Chebyshev otomatis memberi $p_n = \Theta(n \ln n)$. Rujukan: [S2] Ch. 4.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c_1 \frac{x}{\ln x} \le \pi(x) \le c_2 \frac{x}{\ln x} \quad (x \ge 2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kombinasikan batas bawah subbab B dan batas atas subbab A. 2) Terjemahkan dari $\psi(x)$ ke $\pi(x)$. 3) Gunakan substitusi $x=p_n$ untuk batas $p_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $x=10^9$ dan $2\cdot 10^9$, jumlah prima dijamin berorde puluhan juta (aktual sekitar 47 juta). Latihan: Buktikan bahwa $\pi(2x) \lt  2\pi(x)$ belum tentu langsung ikut dari batas Chebyshev kasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim batas eksak untuk semua $x$ kecil sebelum dicek.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi analisis algoritma probabilistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $c_1 \lt  1 \lt  c_2$ dapat langsung membuktikan limitnya sama dengan $1$.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa batas Chebyshev saja cukup untuk banyak teorema?</h3></summary>
  <p><strong>Catatan:</strong> Beragam akibat langsung tanpa perlu menunggu Teorema Bilangan Prima penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai $\pi(x) = \Theta(x/\ln x)$ untuk menaksir kepadatan bilangan prima di interval besar.</p>
  <h4>Poin bahasan</h4>
  <p>Dari $\frac{6}{5}A \lt  2A$ saja, perbandingan batas atas dan bawah sudah membuktikan celah prima $\pi(2x) - \pi(x) \gt  0$ untuk $x$ cukup besar! Rujukan: [S1] Ch. 22.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$2c_1 \gt  c_2 \implies \pi(2x) \gt  \pi(x) \text{ untuk } x \ge x_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi batas bawah $\psi(2x) \ge 2(0{,}921)x = 1{,}842x$. 2) Evaluasi batas atas $\psi(x) \le 1{,}106x$. 3) Selisih $0{,}736x \gt  0$ menjamin adanya prima baru di $(x, 2x]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konstanta Chebyshev memberi rasio $2(0{,}921)/1{,}106 \approx 1{,}665 \gt  1$ secara langsung! Latihan: Tunjukkan batas kasar $\ln 2$ vs $\ln 4$ gagal menghasilkan kesimpulan Bertrand.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu pemeriksaan manual untuk $x$ kecil di bawah ambang $x_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar alami langsung menuju Postulat Bertrand di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas $\ln 2$ dan $\ln 4$ lalu berharap membuktikan $\pi(2x) \gt  \pi(x)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Postulat Bertrand dan Bukti Erdős</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap $n \ge 1$, selalu ada minimal satu prima $p$ dengan $n \lt  p \le 2n$.</p>

  <details>
  <summary><h3>A. Pernyataan tepat Postulat Bertrand (Teorema Chebyshev)</h3></summary>
  <p><strong>Catatan:</strong> Bentuk tegas $n \lt  p \lt  2n$ untuk $n \ge 2$ dan kasus $n=1$ ($p=2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan formulasi ketaksamaan tegas dan lemah pada Postulat Bertrand.</p>
  <h4>Poin bahasan</h4>
  <p>Dirumuskan Bertrand (1845), dibuktikan pertama kali oleh Chebyshev (1852), lalu disederhanakan Erdős (1932). Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall n \ge 2,\; \exists p \in \mathbb{P} \text{ dengan } n \lt  p \lt  2n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk $n=1$, pilih $p=2$ (memenuhi $1 \lt  p \le 2$). 2) Untuk $n \ge 2$, pastikan $2n$ genap sehingga tak mungkin prima. 3) Karenanya $n \lt  p \le 2n \iff n \lt  p \lt  2n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$, interval $(10, 20)$ memuat 4 prima: $11, 13, 17, 19$. Latihan: Tunjukkan bahwa $p_{k+1} \lt  2p_k$ untuk setiap $k \ge 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan batas atas longgar bagi celah prima; bukan konjektur Legendre ($n^2, (n+1)^2$).</p>
  <h4>Keterkaitan</h4>
  <p>Teorema paling terkenal dalam distribusi prima elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $n \lt  p \lt  2n$ untuk $n = 1$ (tidak ada prima di $(1,2)$).</p>
  </details>

  <details>
  <summary><h3>B. Rantai prima kecil untuk memeriksa $n \lt  4000$</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh kasus kecil secara efisien hanya dengan satu daftar 14 prima!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Bertrand benar untuk $2 \le n \le 4000$ tanpa memeriksa 4000 bilangan satu per satu.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar $2, 3, 5, 7, 13, 23, 43, 83, 163, 317, 631, 1259, 2503, 4001$ selalu memenuhi $p_{i+1} \lt  2p_i$. Rujukan: [S4] Ch. 8.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{i+1} \lt  2p_i \implies \forall n \in [p_i, p_{i+1}-1],\; n \lt  p_{i+1} \lt  2n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sembarang $n$ di antara dua prima berurutan rantai $[p_i, p_{i+1})$. 2) Maka $n \lt  p_{i+1}$ dan $p_{i+1} \lt  2p_i \le 2n$. 3) Karenanya satu prima rantai menutup seluruh rentang sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Prima $13$ dan $23$ menutup semua $n \in [13, 22]$ karena $23 \lt  26 = 2\cdot 13$. Latihan: Perpanjang rantai dari $4001$ untuk menutup hingga $10.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengurangi verifikasi ribuan kasus menjadi 13 pengecekan prima sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan batas $n \ge 4000$ bagi ketidaksamaan analitik Erdős.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih lompatan sehingga $p_{i+1} \gt  2p_i$.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi faktor prima $\binom{2n}{n}$ oleh Erdős</h3></summary>
  <p><strong>Catatan:</strong> Membagi faktor prima menjadi tiga kelompok: kecil ($\le \sqrt{2n}$), sedang ($\le 2n/3$), dan besar ($\gt  n$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengestimasi batas atas ketiga kelompok faktor saat diasumsikan tak ada prima di $(n, 2n)$.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor kecil dikontrol oleh $(2n)^{\sqrt{2n}}$, faktor sedang oleh $\theta(2n/3) \lt  (2n/3)\ln 4 = 4^{2n/3}$, faktor $(2n/3, n]$ nol semua! Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{4^n}{2n} \le \binom{2n}{n} \lt  (2n)^{\sqrt{2n}} \cdot 4^{2n/3}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan tak ada prima di $(n, 2n)$. 2) Pisahkan faktor prima $\binom{2n}{n}$ berdasarkan ukuran terhadap $\sqrt{2n}$ dan $2n/3$. 3) Terapkan $p^{v_p} \le 2n$ pada prima kecil dan $v_p \le 1$ pada prima sedang. 4) Kalikan dengan batas $\theta(2n/3) \lt  4^{2n/3}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil kali ketiga batas langsung menghilangkan semua faktor di $(2n/3, 2n)$! Latihan: Tunjukkan jumlah prima $\le \sqrt{2n}$ paling banyak $\sqrt{2n}/2$ untuk $n \ge 8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai hasil Bab 3.C, 3.E, dan 5.A secara serempak.</p>
  <h4>Keterkaitan</h4>
  <p>Jantung pembuktian Erdős yang paling termasyhur.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan kasus prima $2$ saat menghitung batas $\sqrt{2n}/2$.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan pertidaksamaan akhir $4^{n/3} \lt  (2n)^{\frac{1}{2}\sqrt{2n}+1}$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ruas kiri mengalahkan ruas kanan untuk seluruh $n \ge 4000$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kontradiksi numerik akhir bukti Postulat Bertrand.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil logaritma basis 2 memberi $2n/3 \lt  (\frac{1}{2}\sqrt{2n}+1)\log_2(2n)$; dengan substitusi $n=2^{2t}$ menjadi sangat mudah dicek. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{2n}{3} \lt  \left(\frac{1}{2}\sqrt{2n} + 1\right)\log_2(2n) \quad \text{gagal untuk } n \ge 4000$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sederhanakan $4^n / 4^{2n/3} = 4^{n/3} = 2^{2n/3}$. 2) Ambil logaritma basis 2 kedua ruas. 3) Substitusi $n = 4000$ ($2n=8000, \sqrt{8000}\approx 89{,}4, \log_2(8000)\approx 12{,}97$). 4) Verifikasi turunan/monotonisitas untuk $n \gt  4000$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $n=4000$: ruas kiri $2666{,}7$, sedangkan ruas kanan $(44{,}7+1)\cdot 12{,}97 \approx 592{,}7$ (kontradiksi telak!). Latihan: Cari nilai ambang terkecil $n$ tempat kontradiksi mulai terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai ambang lebih tajam bahkan bisa ditekan ke $n \ge 468$ dengan kehati-hatian ekstra.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup mutlak bukti Bertrand Erdős.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai logaritma natural tanpa mengubah basis $4$.</p>
  </details>

  <details>
  <summary><h3>E. Perumuman: selang yang lebih sempit dan teorema Sylvester</h3></summary>
  <p><strong>Catatan:</strong> Meninjau hasil lanjut seperti ada prima di $(n, 6n/5]$ untuk $n \ge 25$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bahwa faktor $2$ dalam Bertrand dapat diperkecil mendekati $1$ untuk $n$ besar.</p>
  <h4>Poin bahasan</h4>
  <p>Nagura (1952) membuktikan ada prima di $(n, 6n/5)$ untuk $n \ge 25$; Schoenfeld (1976) memperketat ke $(n, n(1+1/16597))$ untuk $n \ge 2010760$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall \varepsilon \gt  0,\; \exists N(\varepsilon):\; n \ge N \implies \pi((1+\varepsilon)n) \gt  \pi(n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan PNT: $\pi((1+\varepsilon)n) - \pi(n) \sim \varepsilon \frac{n}{\ln n} \to \infty$. 2) Catat perbedaan hasil asimtotik ($N$ besar) versus hasil eksplisit ($n \ge 25$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil Nagura menjamin untuk $n=100$, selalu ada prima di antara $100$ dan $120$ (yakni $101, 103, 107, 109, 113$). Latihan: Cek keberadaan prima di $(50, 60]$ dan $(100, 120]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap hasil Nagura memakai perluasan identitas Chebyshev.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan Bertrand dengan riset celah prima modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil $(n, 6n/5)$ berlaku untuk semua $n \ge 2$ (uji $n=2$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Teorema Mertens dan Jumlah Resiprokal Prima</h2></summary>
<p><strong>Catatan:</strong> Menaksir laju divergensi $\sum_{p \le x} 1/p$ dan hasil kali $\prod_{p \le x}(1 - 1/p)$.</p>

  <details>
  <summary><h3>A. Teorema Mertens Pertama: $\sum_{p \le x} \frac{\ln p}{p} = \ln x + O(1)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jumlah berbobot $\ln p / p$ tumbuh tepat seperti $\ln x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan laju pertumbuhan $\sum_{p \le x} (\ln p)/p$ memakai rumus Legendre pada $n!$.</p>
  <h4>Poin bahasan</h4>
  <p>Dari $\ln(n!) = \sum_{p \le n} v_p(n!)\ln p = n\sum_{p \le n} \frac{\ln p}{p} + O(n)$ dibandingkan dengan Stirling $n\ln n + O(n)$. Rujukan: [S2] Ch. 4.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{p \le x} \frac{\ln p}{p} = \ln x + O(1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $v_p(n!) = n/p + O(1) + \sum_{k\ge 2} \lfloor n/p^k\rfloor$. 2) Kalikan $\ln p$ dan jumlahkan atas $p \le n$. 3) Bagi seluruh persamaan dengan $n$ untuk mengisolasi $\sum (\ln p)/p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=100$: jumlah $(\ln p)/p \approx 3{,}37$, sementara $\ln 100 \approx 4{,}61$ (selisih konstan mendekati $-1{,}33$). Latihan: Hitung eksak $\sum_{p \le 10} (\ln p)/p$ dan bandingkan dengan $\ln 10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih mudah dibuktikan daripada $\sum 1/p$ karena faktor $\ln p$ langsung muncul dari $\ln(n!)$.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan untuk menurunkan Teorema Mertens Kedua dan Ketiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sumbangan suku $k \ge 2$ tanpa menunjukkan konvergensinya.</p>
  </details>

  <details>
  <summary><h3>B. Teorema Mertens Kedua: $\sum_{p \le x} \frac{1}{p} = \ln\ln x + M + o(1)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan deret resiprokal prima divergen sangat lambat seperti $\ln\ln x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir besarnya jumlah $\sum_{p \le x} 1/p$ dengan konstanta Meissel–Mertens $M \approx 0{,}2615$.</p>
  <h4>Poin bahasan</h4>
  <p>Diperoleh melalui penjumlahan parsial Abel terhadap Teorema Mertens Pertama. Rujukan: [S1] Ch. 22.8. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{p \le x} \frac{1}{p} = \ln\ln x + M + O\left(\frac{1}{\ln x}\right), \quad M \approx 0{,}261497$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan $A(x) = \sum_{p\le x} (\ln p)/p$. 2) Terapkan penjumlahan parsial dengan bobot $f(t) = 1/\ln t$. 3) Integralkan $\int_2^x \frac{\ln t}{t\ln^2 t}\,dt = \ln\ln x - \ln\ln 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x = 10^6$: $\ln\ln(10^6) + 0{,}2615 \approx 2{,}626 + 0{,}2615 = 2{,}887$, sangat dekat dengan jumlah aktual! Latihan: Hitung berapa besar $x$ agar $\sum_{p\le x} 1/p$ menembus angka $4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Divergensi $\ln\ln x$ sedemikian lambat sehingga untuk mencapai $5$ dibutuhkan $x \gt  10^{49}$.</p>
  <h4>Keterkaitan</h4>
  <p>Salah satu fakta paling mengejutkan tentang kepadatan prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira divergensi $\sum 1/p$ secepat deret harmonik $\ln x$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Mertens Ketiga: $\prod_{p \le x} \left(1 - \frac{1}{p}\right) \sim \frac{e^{-\gamma}}{\ln x}$</h3></summary>
  <p><strong>Catatan:</strong> Menaksir proporsi bilangan bulat yang bebas dari seluruh faktor prima kecil $\le x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan konstanta Euler–Mascheroni $\gamma \approx 0{,}5772$ dengan kepadatan saringan.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil logaritma $\sum_{p\le x} \ln(1-1/p) = -\sum_{p\le x} 1/p + O(1)$ langsung menghasilkan peluruhan $1/\ln x$. Rujukan: [S1] Ch. 22.8. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\prod_{p \le x} \left(1 - \frac{1}{p}\right) \sim \frac{e^{-\gamma}}{\ln x}, \quad e^{-\gamma} \approx 0{,}56146$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil logaritma natural dari hasil kali. 2) Ekspansi Taylor $\ln(1-1/p) = -1/p - 1/(2p^2) - \dots$. 3) Terapkan Mertens Kedua pada suku utama $-\sum 1/p$. 4) Eksponensialkan kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=100$: $\frac{0{,}5615}{\ln 100} \approx 0{,}1219$, dibandingkan hasil kali eksak $\prod_{p\le 100}(1-1/p) \approx 0{,}1203$! Latihan: Hitung rasio eksak $\prod_{p\le 10}(1-1/p)$ terhadap $e^{-\gamma}/\ln 10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor $e^{-\gamma} \approx 0{,}561$ menjelaskan mengapa taksiran naif $\pi(x) \approx x/\ln x$ sangat dekat.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci analisis rata-rata fungsi Euler $\varphi(n)/n$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor koreksi $e^{-\gamma}$ pada batas saringan Eratosthenes.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Euler ketakterhinggaan prima dari divergensi $\sum 1/p$</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan singkat argumen historis Euler melalui hasil kali $\prod_p (1-1/p)^{-1} = \sum 1/n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa divergensi deret harmonik memaksa deret resiprokal prima juga divergen.</p>
  <h4>Poin bahasan</h4>
  <p>Jika prima berhingga, maka $\prod_{p}(1-1/p)^{-1}$ berhingga, bertentangan dengan $\sum_{n=1}^\infty 1/n = \infty$. Rujukan: [S1] Ch. 2.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{n=1}^N \frac{1}{n} \le \prod_{p \le N} \frac{1}{1 - 1/p}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspansi tiap faktor $(1-1/p)^{-1} = 1 + 1/p + 1/p^2 + \dots$. 2) Berdasarkan TFA, setiap $1/n$ ($n\le N$) muncul di ekspansi. 3) Gunakan $\ln(1+u) \le u$ untuk mengaitkan logaritma produk ke $\sum 1/p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\sum_{n=1}^N 1/n \gt  \ln(N+1)$, logaritma ketaksamaan langsung memberi batas bawah $\sum_{p\le N} 1/p \gt  \ln\ln(N+1) - c$. Latihan: Tunjukkan bahwa $\sum 1/p^2$ konvergen (berbatas oleh $1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola pikir Euler ini melahirkan seluruh teori bilangan analitik dan fungsi zeta Riemann.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan bukti Euclid dengan analisis Mertens.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan formal Euler sah tanpa meninjau batas parsial berhingga $N$.</p>
  </details>

  <details>
  <summary><h3>E. Implikasi bagi angka kembar (Konstanta Brun $B_2$)</h3></summary>
  <p><strong>Catatan:</strong> Kontras tajam: jumlah resiprokal prima <strong>kembar</strong> ternyata konvergen!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami secara intuitif perbedaan kepadatan prima biasa dengan prima kembar.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Brun (1919) membuktikan $\sum_{p, p+2 \text{ prima}} (1/p + 1/(p+2)) = B_2 \approx 1{,}90216 \lt  \infty$. Rujukan: [S1] Ch. 2.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_2 = \left(\frac{1}{3}+\frac{1}{5}\right) + \left(\frac{1}{5}+\frac{1}{7}\right) + \left(\frac{1}{11}+\frac{1}{13}\right) + \dots \approx 1{,}90216$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan $\sum 1/p = \infty$ terhadap $\sum_{\text{kembar}} 1/p \lt  \infty$. 2) Catat bahwa konvergensi tidak berarti prima kembar berhingga (contoh: $\sum 1/n^2 \lt  \infty$ padahal kuadrat tak hingga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena jumlah resiprokal prima kembar terbatas, saringan Brun menunjukkan $\pi_2(x) = O(x/\ln^2 x)$. Latihan: Mengapa konvergensi Brun tidak menyelesaikan Konjektur Prima Kembar?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan konjektur prima kembar lengkap ada di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas posisi kepadatan prima di garis bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret resiprokal konvergen berarti himpunannya berhingga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Celah Prima</h2></summary>
<p><strong>Catatan:</strong> Mengukur jarak $g_n = p_{n+1} - p_n$ dari celah raksasa tanpa batas hingga batas atas teoretis.</p>

  <details>
  <summary><h3>A. Definisi celah prima $g_n = p_{n+1} - p_n$</h3></summary>
  <p><strong>Catatan:</strong> Jarak antar dua bilangan prima berurutan dan sifat paritasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menganalisis pola dasar barisan celah prima.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $n \ge 2$, seluruh $g_n$ bernilai genap karena semua prima ganjil berselisih genap. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_n = p_{n+1} - p_n, \quad g_1 = 1, \; g_2 = 2, \; g_3 = 2, \; g_4 = 4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan barisan prima $p_1, p_2, \dots$. 2) Kurangkan suku berurutan. 3) Identifikasi celah rekor baru yang melampaui semua celah sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Celah prima di atas $100$ yang memecahkan rekor pertama dua digit adalah $p_{30}=113$ ke $p_{31}=127$ dengan $g_{30} = 14$. Latihan: Daftar semua celah prima untuk $p \lt  50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat elementer; konjektur Cramér/Andrica ada di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamati sisi lokal yang tidak terlihat dari fungsi rata-rata $\pi(x)$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $g_n = 1$ dapat muncul lagi setelah $p_1=2, p_2=3$.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi celah prima sepanjang sembarang $k$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $(k+1)! + 2, (k+1)! + 3, \dots, (k+1)! + (k+1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa celah antar prima tidak terbatas: $\limsup_{n \to \infty} g_n = \infty$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap suku $(k+1)! + j$ ($2 \le j \le k+1$) pasti habis dibagi $j$ sehingga komposit. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall k \ge 1,\; \exists n:\; p_{n+1} - p_n \gt  k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih panjang minimum blok komposit $k$. 2) Bentuk $M = (k+1)!$. 3) Tunjukkan seluruh $k$ bilangan $M+2, \dots, M+k+1$ komposit. 4) Simpulkan prima sebelum dan sesudah blok berjarak minimal $k+1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k=5$: $6! = 720$, maka $722, 723, 724, 725, 726$ semuanya komposit ($2\mid 722, 3\mid 723, 4\mid 724, 5\mid 725, 6\mid 726$). Latihan: Gunakan primorial $5\#=30$ untuk menemukan blok komposit lebih kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Blok faktorial jauh lebih besar daripada celah terkecil aktual (di $114\dots 126$ celah $13$ sudah muncul!).</p>
  <h4>Keterkaitan</h4>
  <p>Kontras terhadap celah kecil dan Postulat Bertrand.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $(k+1)! + 1$ selalu prima.</p>
  </details>

  <details>
  <summary><h3>C. Celah rata-rata $\sim \ln p_n$ dari PNT</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jarak rata-rata antar prima dekat $x$ tepat mendekati $\ln x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kepadatan $\pi(x)$ dengan jarak tipikal dua prima berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Karena terdapat sekitar $x/\ln x$ prima di $[1, x]$, rata-rata celah $\frac{1}{\pi(x)}\sum_{n\lt \pi(x)} g_n \approx \frac{x}{x/\ln x} = \ln x$. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{g}(x) \approx \ln x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\ln x$ pada rentang $x$ yang ditinjau. 2) Tafsirkan sebagai ekspektasi jarak dari satu prima ke prima berikutnya. 3) Gunakan untuk menaksir berapa banyak kandidat ganjil yang harus diuji saat mencari prima acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di sekitar $x = 10^{100}$ (prima RSA 332-bit), $\ln(10^{100}) \approx 230$, artinya rata-rata 1 dari tiap 115 bilangan ganjil adalah prima! Latihan: Taksir celah rata-rata prima 2048-bit ($x \approx 2^{2048}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ini adalah rata-rata; celah individual bisa jauh lebih besar atau jauh lebih kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar estimasi waktu pembangkitan kunci prima kriptografi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira celah rata-rata berarti tidak ada celah yang lebih besar dari $\ln x$.</p>
  </details>

  <details>
  <summary><h3>D. Batas atas celah prima (Bertrand vs hasil modern)</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan $g_n \lt  p_n$ (Bertrand) dengan batas $O(p_n^{0{,}525})$ Baker–Harman–Pintz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kesenjangan antara hasil elementer dan hasil teori bilangan analitik modern.</p>
  <h4>Poin bahasan</h4>
  <p>Bertrand menjamin $g_n \lt  p_n$; metode saringan modern menekan eksponen ke $0{,}525$ (tanpa syarat) dan $0{,}5$ (dengan RH). Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_n \lt  p_n \text{ (Bertrand)}, \quad g_n = O(p_n^{0{,}525}) \text{ (BHP 2001)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan eksponen $1$ (Bertrand) dengan $0{,}525$ (BHP) dan $0$ (dugaan $\ln^2 p_n$). 2) Catat besarnya ruang terbuka antara teori terbukti dan pengamatan empiris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $p_n = 10^{12}$, Bertrand hanya menjamin celah $\lt  10^{12}$, sementara $\ln^2(10^{12}) \approx 764$. Latihan: Bandingkan $p_n$ vs $p_n^{0{,}525}$ di $p_n = 10^8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim konjektur Legendre sudah terbukti.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan hasil elementer buku ini dalam peta riset dunia.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada kemajuan atas Postulat Bertrand sejak 1852.</p>
  </details>

  <details>
  <summary><h3>E. Rekor celah kecil dan bilangan prima kembar (Zhang/Maynard)</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan ringkas terobosan celah berhingga $\liminf_{n \to \infty} g_n \le 246$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui status terkini batas bawah celah prima tak terhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Zhang (2013) membuktikan batas $7\times 10^7$, lalu Maynard dan proyek Polymath8b menurunkannya ke $246$ tanpa asumsi. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\liminf_{n \to \infty} (p_{n+1} - p_n) \le 246$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bedakan $\limsup g_n = \infty$ (mudah, subbab B) dengan $\liminf g_n \le 246$ (sangat dalam). 2) Catat jarak menuju Konjektur Prima Kembar ($\liminf = 2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan prima kembar awal $(3,5), (5,7), (11,13), (17,19)$ masih diduga muncul tak terhingga kali. Latihan: Tunjukkan mengapa tidak ada triplet prima $(p, p+2, p+4)$ selain $(3,5,7)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian metode saringan GPY/Maynard berada jauh di luar cakupan elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi perspektif kontemporer yang akurat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\liminf g_n \le 246$ berarti setiap celah prima $\le 246$.</p>
  </details>

  <details>
  <summary><h3>F. Perhitungan primorial untuk memaksimalkan celah awal</h3></summary>
  <p><strong>Catatan:</strong> Memakai $p\# + j$ sebagai versi yang lebih efisien dibanding faktorial $(k+1)! + j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi blok bilangan komposit dengan ukuran awal jauh lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap $j \in [2, p]$ punya faktor prima $\le p$, ia otomatis membagi $p\#$. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p\# + j \text{ komposit untuk semua } 2 \le j \le p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung primorial $p\# = \prod_{q\le p} q$. 2) Uji seluruh $p\# + j$ untuk $j = 2, \dots, p$. 3) Catat bahwa celah yang dihasilkan bisa lebih panjang hingga ke prima berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $5\# = 30$: $32, 33, 34, 35, 36$ semua komposit (celah 6 antara $31$ dan $37$), jauh lebih kecil dari $6!+2=722$! Latihan: Tentukan blok komposit di sekitar $7\# = 210$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terkadang $p\#-1$ atau $p\#+1$ sendiri adalah prima.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konstruksi faktorial subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p\# + j$ hanya komposit bila $j$ sendiri prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Teorema Bilangan Prima (PNT): Pernyataan dan Makna</h2></summary>
<p><strong>Catatan:</strong> Gambaran menyeluruh PNT tanpa menyelam ke bukti analisis kompleks.</p>

  <details>
  <summary><h3>A. Pernyataan asimtotik $\pi(x) \sim \frac{x}{\ln x}$</h3></summary>
  <p><strong>Catatan:</strong> Arti tepat simbol asimtotik $\sim$: limit rasio sama dengan $1$, bukan selisih sama dengan $0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari salah tafsir klasik tentang notasi asimtotik PNT.</p>
  <h4>Poin bahasan</h4>
  <p>Dibuktikan mandiri oleh Hadamard dan de la Vallée Poussin (1896), serta secara elementer oleh Erdős–Selberg (1949). Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{x \to \infty} \frac{\pi(x)}{x / \ln x} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek rasio $\pi(x)/(x/\ln x)$ semakin mendekati $1$. 2) Catat bahwa selisih absolut $|\pi(x) - x/\ln x|$ tetap tumbuh menuju $\infty$ meskipun galat relatifnya menuju $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $x=10^6$, galat absolut $|78498 - 72382| = 6116$ (besar!), tetapi galat relatifnya hanya $7{,}8\%$ dan terus mengecil. Latihan: Jelaskan mengapa $f(x) \sim g(x)$ tidak menyiratkan $f(x)-g(x) \to 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap PNT analitik menggunakan fungsi $\zeta(s)$ berada di cabang Calculus/Analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak konseptual distribusi bilangan prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan $\pi(x) \sim x/\ln x$ sebagai $\pi(x) - x/\ln x \to 0$.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk-bentuk ekuivalen PNT</h3></summary>
  <p><strong>Catatan:</strong> Empat wajah berbeda dari teorema yang sama: $\pi(x)$, $\theta(x)$, $\psi(x)$, dan $p_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Berpindah dengan luwes antara empat pernyataan asimtotik PNT.</p>
  <h4>Poin bahasan</h4>
  <p>Keempatnya saling menyiratkan melalui transformasi aljabar/elementer: $\pi(x) \sim x/\ln x \iff \theta(x) \sim x \iff \psi(x) \sim x \iff p_n \sim n\ln n$. Rujukan: [S2] Ch. 4.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) \sim \frac{x}{\ln x} \iff \theta(x) \sim x \iff \psi(x) \sim x \iff p_n \sim n\ln n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih bentuk yang paling mudah dihitung (mis. $\psi(x)$ untuk bukti, $\pi(x)$ untuk aplikasi). 2) Terjemahkan lewat hubungan Bab 2.D dan Bab 4.C–D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam menghitung jumlah faktor prima rata-rata di $[1,x]$, bentuk $\theta(x) \sim x$ langsung memberi $\sum_{p\le x} \ln p \sim x$. Latihan: Tunjukkan bahwa $p_{n+1}/p_n \to 1$ adalah akibat langsung PNT.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi berlaku secara asimtotik tanpa mensyaratkan laju suku galat tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua fungsi utama buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keempat bentuk memiliki besaran galat relatif yang persis sama di $x$ kecil.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa $\operatorname{Li}(x)$ mengalahkan $x/\ln x$</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi asimtotik $\operatorname{Li}(x) = \frac{x}{\ln x}\bigl(1 + \frac{1!}{\ln x} + \frac{2!}{\ln^2 x} + \dots\bigr)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa $x/\ln x$ selalu terlalu rendah untuk $x$ moderat.</p>
  <h4>Poin bahasan</h4>
  <p>Suku koreksi kedua $\frac{x}{\ln^2 x}$ menjelaskan hampir seluruh selisih $7{,}8\%$ pada $x=10^6$. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\operatorname{Li}(x) \approx \frac{x}{\ln x} + \frac{x}{\ln^2 x} + \frac{2x}{\ln^3 x}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung suku pertama $x/\ln x$. 2) Tambahkan suku kedua $x/\ln^2 x$. 3) Bandingkan dengan $\pi(x)$ aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=10^6$ ($\ln x \approx 13{,}82$): $x/\ln x \approx 72.382$, ditambah $x/\ln^2 x \approx 5.239$ menjadi $77.621$ (jauh lebih dekat ke $78.498$!). Latihan: Tambahkan suku ketiga $2x/\ln^3 x$ di $x=10^6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Deret asimtotik tidak konvergen jika dijumlah sampai tak hingga, harus dipotong optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan Gauss atas tebakan sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjumlah ekspansi asimtotik tanpa batas untuk $x$ tetap.</p>
  </details>

  <details>
  <summary><h3>D. Bukti singkat akibat $p_{n+1}/p_n \to 1$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fakta bahwa rasio prima berurutan menuju $1$ langsung dari PNT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan PNT untuk memastikan adanya prima di $(x, (1+\varepsilon)x]$ bagi setiap $\varepsilon \gt  0$.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $p_n \sim n\ln n$, rasio $p_{n+1}/p_n \sim \frac{(n+1)\ln(n+1)}{n\ln n} \to 1$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{n \to \infty} \frac{p_{n+1}}{p_n} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $p_n = (1+o(1))n\ln n$. 2) Bentuk rasio $p_{n+1}/p_n$. 3) Ambil limit $n \to \infty$ dan catat hasilnya $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung $\pi((1+\varepsilon)x) - \pi(x)$ untuk $\varepsilon=0{,}01$ di $x=10^8$ memberi sekitar $54.000$ prima baru! Latihan: Buktikan bahwa himpunan rasio $\{p/q : p, q \in \mathbb{P}\}$ rapat (<em>dense</em>) di $\mathbb{R}_{\gt 0}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rapatnya rasio prima adalah akibat langsung yang sering diujikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan PNT dengan topologi sederhana garis bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p_{n+1}/p_n \to 1$ menyiratkan $p_{n+1} - p_n \to 0$.</p>
  </details>

  <details>
  <summary><h3>E. Gagasan bukti elementer Erdős–Selberg (tanpa analisis kompleks)</h3></summary>
  <p><strong>Catatan:</strong> Peran rumus asimtotik Selberg $\theta(x)\ln x + \sum_{p\le x} \theta(x/p)\ln p = 2x\ln x + O(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami secara konseptual bahwa PNT tidak mutlak bergantung pada fungsi zeta kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus simetri Selberg menggantikan informasi nol fungsi zeta Riemann dengan manipulasi logaritmik murni. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta(x)\ln x + \sum_{p \le x} \theta\left(\frac{x}{p}\right)\ln p = 2x\ln x + O(x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi istilah kiri sebagai jumlah bobot $\ln p\ln q$ pada pasangan $pq \le x$. 2) Catat kesetaraan dengan $2x\ln x$ melalui $\sum_{n\le x} \Lambda(n)\ln n + \sum_{mn\le x}\Lambda(m)\Lambda(n)$. 3) Gunakan untuk menekan batas atas/bawah $\theta(x)/x$ menuju $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun disebut 'elementer' (tanpa variabel kompleks), bukti Erdős–Selberg lebih rumit secara kombinatorik daripada bukti Hadamard–de la Vallée Poussin. Latihan: Mengapa kata 'elementer' di teori bilangan tidak berarti 'mudah'?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian detail lengkapnya merupakan topik kuliah lanjutan sarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan sejarah pembuktian PNT.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti elementer berarti hanya 10 baris seperti bukti Euclid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Sebaran Prima pada Kelas Residu</h2></summary>
<p><strong>Catatan:</strong> Pengenalan elementer tentang bagaimana prima terbagi ke kelas mod $m$ (seperti $4k+1$ vs $4k+3$).</p>

  <details>
  <summary><h3>A. Pengamatan awal prima modulo $4$ dan modulo $6$</h3></summary>
  <p><strong>Catatan:</strong> Semua prima $\gt 3$ terletak pada $6k \pm 1$; prima ganjil terbagi ke $4k+1$ dan $4k+3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan bilangan prima ke dalam kelas residu yang koprima dengan modulus $m$.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk modulus $m$, hanya ada $\varphi(m)$ kelas residu yang dapat memuat lebih dari satu bilangan prima. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p \gt  m \implies \gcd(p, m) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh sisa $0, 1, \dots, m-1$. 2) Coret setiap sisa yang tidak koprima dengan $m$. 3) Kelas tersisa berjumlah $\varphi(m)$ dan menampung hampir semua prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m=10$, prima $\gt 5$ hanya bisa berakhiran $1, 3, 7,$ atau $9$ ($\varphi(10)=4$). Latihan: Berapa banyak kelas residu yang menampung prima $\gt 12$?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum sifat pembagian; Teorema Dirichlet penuh ada di teori analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi pertanyaan apakah tiap kelas memuat tak hingga prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kelas residu memiliki tak hingga bilangan prima.</p>
  </details>

  <details>
  <summary><h3>B. Pernyataan Teorema Dirichlet tentang barisan aritmatika</h3></summary>
  <p><strong>Catatan:</strong> Jika $\gcd(a, m) = 1$, terdapat tak hingga prima $p \equiv a \pmod m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu barisan aritmatika $an+b$ memuat tak hingga banyak prima.</p>
  <h4>Poin bahasan</h4>
  <p>Bahkan secara kuantitatif, prima terbagi <strong>merata secara asimtotik</strong>: $\pi(x; m, a) \sim \frac{1}{\varphi(m)} \frac{x}{\ln x}$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a, m) = 1 \implies \pi(x; m, a) \sim \frac{x}{\varphi(m)\ln x}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek $\gcd(a, m)$. 2) Jika $\gt 1$, paling banyak ada 1 prima (ketika $\gcd=p$ itu sendiri). 3) Jika $=1$, taksiran jumlah prima di kelas itu adalah $\frac{1}{\varphi(m)}\frac{x}{\ln x}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $m=10$, sekitar $25\%$ prima besar berakhiran $1$, $25\%$ berakhiran $3$, $25\%$ berakhiran $7$, dan $25\%$ berakhiran $9$. Latihan: Taksir jumlah prima $\le 10^6$ yang berbentuk $4k+1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti umum memerlukan fungsi $L$ Dirichlet dan karakter grup.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi gambaran distribusi horizontal prima lintas kelas residu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira barisan $4k+2$ memuat tak hingga bilangan prima.</p>
  </details>

  <details>
  <summary><h3>C. Bias Chebyshev (<em>prime number race</em>) untuk $4k+3$ vs $4k+1$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa untuk hampir semua $x$ awal, $\pi(x; 4, 3) \ge \pi(x; 4, 1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena bahwa dua kelas yang asimtotik sama besar bisa tampak berat sebelah.</p>
  <h4>Poin bahasan</h4>
  <p>Secara analitik, suku koreksi negatif dari kuadrat prima menyebabkan $4k+3$ memimpin di sebagian besar rentang awal. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x; 4, 3) \gt  \pi(x; 4, 1) \text{ pertama kali berbalik di } x = 26.861$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\pi(x; 4, 1)$ dan $\pi(x; 4, 3)$ untuk $x=20, 50, 100$. 2) Amati $4k+3$ selalu lebih banyak di rentang kecil. 3) Catat pembalikan pertama baru terjadi di $26.861$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=100$: prima $4k+1$ ada $11$ buah, sementara prima $4k+3$ ada $13$ buah. Latihan: Cacah sendiri $\pi(50; 4, 1)$ dan $\pi(50; 4, 3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh klasik betapa menipunya data empiris kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kehati-hatian menarik kesimpulan dari sampel awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari $x \le 1000$ bahwa prima $4k+3$ selalu lebih banyak selamanya.</p>
  </details>

  <details>
  <summary><h3>D. Bukti elementer ketakterhinggaan prima $4k+1$</h3></summary>
  <p><strong>Catatan:</strong> Memakai sifat bahwa pembagi prima ganjil dari $n^2 + 1$ selalu berbentuk $4k+1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan adanya tak hingga prima $p \equiv 1 \pmod 4$ tanpa Teorema Dirichlet.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $p \mid (n^2+1)$, maka $n^2 \equiv -1 \pmod p$, sehingga ordo $n$ mod $p$ adalah $4$, memaksa $4 \mid (p-1)$. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N = (2 p_1 \cdots p_k)^2 + 1 \implies \exists p \mid N,\; p \equiv 1 \pmod 4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk $N = 4(p_1\cdots p_k)^2 + 1$. 2) Ambil sembarang pembagi prima ganjil $p \mid N$. 3) Gunakan Teorema Fermat kecil: jika $p \equiv 3 \pmod 4$, $(-1)^{(p-1)/2} = -1$ kontradiksi. 4) Pastikan $p$ tidak ada di daftar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk daftar $\{5\}$: $N = 4(25)+1 = 101$ (prima $4k+1$). Untuk $\{5, 13\}$: $N = 4(65)^2+1 = 16.901$ (tidak habis dibagi prima mana pun $\le \lfloor\sqrt{16.901}\rfloor = 130$, sehingga $16.901$ sendiri adalah prima berbentuk $4k+1 = 4 \cdot 4225 + 1$). Latihan: Buktikan ketakterhinggaan prima $6k+1$ memakai $N = 3(p_1\cdots p_k)^2 + 1$ atau polinomial siklotomik $n^2+n+1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik umum untuk $mk+1$ memakai polinomial siklotomik $\Phi_m(n)$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti $4k+3$ di Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p_1\cdots p_k + 1$ juga bisa dipakai untuk $4k+1$.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman prima khusus dan kepadatannya</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan cepat antara prima berpola linier ($an+b$) vs kuadratik/eksponensial ($n^2+1$, Mersenne).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelas prima yang terbukti tak hingga dari kelas yang masih menjadi masalah terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Prima linier (Dirichlet) terbukti tak hingga; prima $n^2+1$, Mersenne, Fermat, dan Sophie Germain masih terbuka! Rujukan: [S1] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Linier: } \infty \text{ (terbukti)}; \quad \text{Kuadratik/Mersenne: terbuka}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek derajat polinomial pembangkit prima. 2) Untuk derajat 1 dengan $\gcd(a,b)=1$, gunakan Dirichlet. 3) Untuk derajat $\ge 2$ atau eksponensial, nyatakan status riset terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Polinomial $n^2+n+41$ (Euler) menghasilkan 40 prima berurutan ($n=0\dots 39$), namun gagal di $n=40$ ($41^2$). Latihan: Tunjukkan tidak ada polinomial tak konstan berkoefisien bulat yang selalu bernilai prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian masalah terbuka dibahas khusus di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian sebaran horizontal prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pola panjang prima di awal membuktikan ketakterhinggaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Fungsi Pembantu: $\Omega(n)$, $\omega(n)$, dan Hardy–Ramanujan</h2></summary>
<p><strong>Catatan:</strong> Berapa banyak faktor prima berbeda yang dimiliki 'bilangan bulat tipikal'?</p>

  <details>
  <summary><h3>A. Definisi $\omega(n)$ dan $\Omega(n)$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor prima berbeda versus faktor prima dengan kelipatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kedua fungsi aritmatika dasar pencacah faktor prima.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh $12 = 2^2 \cdot 3$: $\omega(12) = 2$ dan $\Omega(12) = 3$. Rujukan: [S1] Ch. 22.10. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\omega(n) = \sum_{p \mid n} 1, \qquad \Omega(n) = \sum_{p^k \parallel n} k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan $n$ secara prima. 2) Hitung banyak basis prima berbeda untuk $\omega(n)$. 3) Jumlahkan seluruh eksponen untuk $\Omega(n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n = 360 = 2^3\cdot 3^2\cdot 5$: $\omega(360) = 3$, $\Omega(360) = 6$. Latihan: Tentukan nilai $\omega(p^k)$ dan $\Omega(p^k)$ untuk prima $p$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat aditif: $\omega(ab) = \omega(a)+\omega(b)$ saat $\gcd(a,b)=1$.</p>
  <h4>Keterkaitan</h4>
  <p>Alat ukur kompleksitas faktorisasi bilangan tipikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara $\omega$ (berbeda) dan $\Omega$ (dengan multiplisitas).</p>
  </details>

  <details>
  <summary><h3>B. Rata-rata nilai $\omega(n)$ adalah $\ln\ln x$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\frac{1}{x}\sum_{n\le x} \omega(n) = \sum_{p\le x} \frac{1}{p} + O(1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaplikasikan Teorema Mertens Kedua untuk menemukan rata-rata jumlah faktor prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pertukaran urutan penjumlahan langsung menghasilkan $\sum_{p\le x} \lfloor x/p \rfloor$. Rujukan: [S1] Ch. 22.10. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{1}{x}\sum_{n \le x} \omega(n) = \ln\ln x + M + o(1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $\sum_{n\le x} \omega(n) = \sum_{p\le x} \lfloor x/p \rfloor$. 2) Pisahkan $\lfloor x/p \rfloor = x/p + O(1)$. 3) Bagi dengan $x$ dan pakai Teorema Mertens Kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hingga $x = 10^{100}$ ($\ln\ln x \approx 5{,}44$), rata-rata bilangan bulat hanya memiliki sekitar $5$ atau $6$ faktor prima berbeda! Latihan: Tunjukkan selisih rata-rata $\Omega(n) - \omega(n)$ berkonvergen ke konstanta $\sum_p \frac{1}{p(p-1)} \approx 0{,}773$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan mengejutkan mengapa bilangan raksasa pun umumnya hanya punya sedikit faktor prima.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Teorema Mertens.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan 100 digit biasanya memiliki puluhan faktor prima berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Hardy–Ramanujan (order normal $\ln\ln n$)</h3></summary>
  <p><strong>Catatan:</strong> Hampir semua bilangan bulat dekat $n$ memiliki tepat $\approx \ln\ln n$ faktor prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami gagasan pemusatan nilai di sekitar rata-rata (simpangan baku $\sqrt{\ln\ln n}$).</p>
  <h4>Poin bahasan</h4>
  <p>Metode Turán (1934) membuktikan varians $\omega(n)$ juga hanya $\ln\ln x$, menghasilkan ketaksamaan Chebyshev instan! Rujukan: [S1] Ch. 22.11. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{n \le x} (\omega(n) - \ln\ln x)^2 = O(x \ln\ln x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan gagasan varians statistik pada $\omega(n)$. 2) Hitung jumlah $\omega(n)^2$ lewat pasangan prima $(p,q)$. 3) Gunakan batas Markov/Chebyshev untuk menunjukkan fraksi pengecualian menuju $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di sekitar $10^{1000}$ ($\ln\ln x \approx 7{,}74$, simpangan $\approx 2{,}78$), hampir seluruh bilangan bulat hanya punya 5 hingga 11 faktor prima. Latihan: Mengapa bilangan primorial $p\#$ merupakan pengecualian ekstrem?</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Erdős–Kac penuh menyatakan distribusinya mendekati kurva normal (lonceng).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan indah antara teori bilangan dan probabilitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'rata-rata $\ln\ln n$' tidak menjamin konsentrasi di dekat nilai itu.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan bebas kuadrat (<em>square-free</em>) dan kepadatannya $6/\pi^2$</h3></summary>
  <p><strong>Catatan:</strong> Peluang bahwa sebuah bilangan bulat acak tidak habis dibagi kuadrat prima mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir jumlah bilangan bebas kuadrat $\le x$ menggunakan inklusi-eksklusi sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Produk Euler $\prod_p (1 - 1/p^2) = 1/\zeta(2) = 6/\pi^2 \approx 0{,}6079$. Rujukan: [S1] Ch. 18.6. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q(x) \sim \frac{6}{\pi^2} x \approx 0{,}6079 x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buang kelipatan $p^2$ untuk semua prima $p$. 2) Gunakan sifat independen asimtotik antar prima sehingga faktor bertahannya $(1 - 1/p^2)$. 3) Kaitkan dengan nilai $\zeta(2) = \pi^2/6$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $100$ bilangan bulat pertama, ada $61$ bilangan bebas kuadrat (tepat di dekat $60{,}79$!). Latihan: Gunakan pendekatan serupa untuk menjelaskan mengapa peluang dua bilangan acak koprima juga $6/\pi^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teliti memakai fungsi Möbius $\mu(n)$ dibahas di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan produk prima dengan konstanta $\pi$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peluang bebas kuadrat bernilai kecil karena ada tak hingga kuadrat prima.</p>
  </details>

  <details>
  <summary><h3>E. Bilangan <em>smooth</em> ($y$-halus) dan pengantar intuitif</h3></summary>
  <p><strong>Catatan:</strong> Bilangan bulat yang seluruh faktor primanya $\le y$; penting dalam faktorisasi dan kriptografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara kasar seberapa jarang bilangan $y$-halus untuk $y$ kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai fungsi Dickman $\Psi(x, y) \approx x \rho(u)$ dengan $u = \ln x / \ln y$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Psi(x, y) = |\{n \le x : P^+(n) \le y\}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas prima terbesar $y$. 2) Hitung rasio $u = \ln x / \ln y$. 3) Catat bahwa kelimpahan turun drastis kira-kira seperti $u^{-u}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x = 100$ dan $y = 5$, bilangan 5-halus (<em>Hamming numbers</em>) berjumlah $34$ (sekitar sepertiga). Latihan: Daftar seluruh bilangan 3-halus yang $\le 30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail algoritma <em>quadratic sieve</em> dan <em>NFS</em> berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan struktur faktorisasi bilangan tipikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara bilangan prima dengan bilangan $y$-halus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pertidaksamaan Prima Elementer Klasik</h2></summary>
<p><strong>Catatan:</strong> Batas eksplisit dan perbandingan fungsi prima yang sering digunakan dalam soal olimpiade dan riset.</p>

  <details>
  <summary><h3>A. Pertidaksamaan Bonse untuk primorial $p_{n+1}^2 \lt  p_1 p_2 \cdots p_n$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kuadrat prima berikutnya dengan hasil kali prima sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa primorial $p_n\#$ cepat melampaui $p_{n+1}^2$ mulai $n \ge 4$.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $n=4$: $p_5^2 = 11^2 = 121 \lt  2\cdot 3\cdot 5\cdot 7 = 210$. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_{n+1}^2 \lt  p_1 p_2 \cdots p_n \quad (n \ge 4)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kasus dasar $n=4$ ($121 \lt  210$). 2) Untuk $n \ge 4$, manfaatkan sifat saringan atau Postulat Bertrand yang dikombinasikan dengan induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$: $p_6^2 = 13^2 = 169 \lt  2310$. Untuk $n=3$: $p_4^2 = 49 \gt  30$ (gagal!). Latihan: Buktikan bahwa $p_{n+1}^3 \lt  p_1\cdots p_n$ berlaku mulai $n \ge 5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting untuk menunjukkan banyak bilangan kecil di sekitar primorial pasti prima atau semikoprima.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi klasik kombinasi Euclid dan Bertrand.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pertidaksamaan Bonse sudah benar untuk $n = 3$.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah $\pi(x) \ge \log_2\log_2 x$ dan variasinya</h3></summary>
  <p><strong>Catatan:</strong> Batas paling sederhana yang diperoleh tanpa teorema Chebyshev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas bawah $\pi(x)$ murni dari sifat saling koprima bilangan Fermat.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $F_k = 2^{2^k}+1$ menghasilkan sedikitnya satu prima baru $\le F_k$, maka $\pi(F_k) \ge k+1$. Rujukan: [S1] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) \ge \lfloor \log_2\log_2 x \rfloor + 1 \quad (x \ge 2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $k$ terbesar dengan $F_k \le x$. 2) Setiap $F_0, \dots, F_k$ menyumbang minimal 1 prima berbeda. 3) Balikkan hubungan $2^{2^k} \le x$ menjadi logaritma ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x = 65.537 = F_4$, batas memberi $\pi(65537) \ge 5$ (sangat lemah dibanding aktual $6542$). Latihan: Bandingkan batas Fermat ini dengan batas Erdős $\frac{1}{2}\log_2 x$ (Bab 1.E).</p>
  <h4>Batas Cakupan</h4>
  <p>Diperkenalkan sebagai latihan historis dan bukti cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan evolusi kekuatan batas dari Fermat hingga Chebyshev.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $+1$ untuk mengikutsertakan indeks $F_0 = 3$.</p>
  </details>

  <details>
  <summary><h3>C. Ketidaksamaan $\pi(x) \lt  \frac{x}{2}$ dan batas perbaikan saringan</h3></summary>
  <p><strong>Catatan:</strong> Memangkas setengah bilangan genap, dua pertiga kelipatan 3, dan seterusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas atas linear tajam $\pi(x) \le \frac{8}{30}x + O(1)$ secara instan dengan saringan mod 30.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam setiap blok 30 bilangan berurutan, hanya $\varphi(30)=8$ yang koprima dengan $2,3,5$. Rujukan: [S3] Ch. 3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) \le \frac{\varphi(P)}{P} x + \pi(P) \quad (P = p_k\#)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih primorial $P = p_k\#$. 2) Bagi $[1, x]$ menjadi $\lfloor x/P \rfloor$ blok utuh. 3) Di tiap blok, paling banyak $\varphi(P)$ bilangan berpeluang prima. 4) Tambahkan prima kecil $\le p_k$ dan sisa blok terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $P=30$ ($\varphi=8$): $\pi(1000) \le \frac{8}{30}(1000) + 3 + 8 = 278$ (aktual $168$). Latihan: Perbaiki batas $\pi(1000)$ menggunakan $P = 210$ ($\varphi(210) = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar filosofis saringan Eratosthenes–Legendre.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana konstanta $c$ terus mengecil menuju $0$ seiring $k \to \infty$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali prima kecil pembentuk $P$.</p>
  </details>

  <details>
  <summary><h3>D. Batas rasio primorial $\frac{p_{n+1}}{p_n} \le 2$ dan $p_n \le 2^n$</h3></summary>
  <p><strong>Catatan:</strong> Akibat induksi langsung dari Postulat Bertrand.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas atas eksponensial sederhana bagi prima ke-$n$.</p>
  <h4>Poin bahasan</h4>
  <p>Dimulai dari $p_1 = 2 \le 2^1$, setiap langkah Bertrand memberi $p_{n+1} \lt  2p_n \le 2^{n+1}$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$p_n \le 2^n \quad (n \ge 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kasus dasar $n=1$: $p_1=2 \le 2$. 2) Terapkan Bertrand $p_{n+1} \lt  2p_n$. 3) Gabungkan dengan hipotesis induksi $p_n \le 2^n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$: $p_{10} = 29 \lt  1024 = 2^{10}$. Latihan: Buktikan bahwa untuk $n \ge 2$, bahkan berlaku $p_n \lt  2^n - 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jauh lebih lemah daripada batas PNT $n\ln n$, namun amat mudah digunakan.</p>
  <h4>Keterkaitan</h4>
  <p>Sering muncul sebagai langkah pembuka bukti kompetisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira $p_n \lt  2^n$ juga tajam untuk $n=1$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas Rosser–Schoenfeld eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Mengenal batas eksplisit modern yang sah untuk seluruh $x$ di atas ambang kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pertidaksamaan eksplisit yang valid untuk pembuktian numerik presisi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Rosser & Schoenfeld (1962) membuktikan $\frac{x}{\ln x} \lt  \pi(x) \lt  1{,}25506 \frac{x}{\ln x}$ untuk semua $x \ge 17$ ($x \gt  1$). Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{x}{\ln x} \lt  \pi(x) \lt  1{,}25506\frac{x}{\ln x} \quad (x \ge 17)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek syarat domain $x \ge 17$. 2) Evaluasi batas bawah $x/\ln x$ dan batas atas $1{,}25506 x/\ln x$. 3) Gunakan untuk verifikasi eksak tanpa ambang asimtotik 'cukup besar'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $x=100$: $21{,}7 \lt  25 \lt  27{,}3$ (tepat!). Di $x=1000$: $144{,}8 \lt  168 \lt  181{,}7$. Latihan: Verifikasi batas Rosser–Schoenfeld pada $x=17$ dan $x=10^4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan dipakai tanpa memeriksa syarat $x \ge 17$ (di $x=11$, $11/\ln 11 \approx 4{,}59 \lt  5$, masih sah; cek $x=10$).</p>
  <h4>Keterkaitan</h4>
  <p>Standar emas pada buku kriptografi dan analisis algoritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas atas $1{,}25506$ tanpa mencantumkan rujukan dan domain berlakunya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Sebaran Prima dalam Interval Pendek dan Studi Kasus</h2></summary>
<p><strong>Catatan:</strong> Mengkaji apakah setiap interval $[x, x+h]$ memuat bilangan prima.</p>

  <details>
  <summary><h3>A. Interval $[x, 2x]$ versus $[x, x + x^\theta]$</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan interval proporsional (Bertrand) dengan interval sublinear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran ukuran jendela $h$ terhadap keberadaan prima di $[x, x+h]$.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk interval proporsional $h = c x$, PNT menjamin $\pi(x+h)-\pi(x) \sim \frac{h}{\ln x}$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x+h) - \pi(x) \sim \frac{h}{\ln x} \quad (h = c x, c \gt  0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio $h/x$. 2) Gunakan PNT untuk menaksir jumlah prima di jendela $[x, x+h]$. 3) Pastikan $h$ jauh lebih besar daripada celah rata-rata $\ln x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $x=10^9$ dengan jendela $h=10^6$, ekspektasi jumlah prima sekitar $10^6 / \ln(10^9) \approx 48.255$! Latihan: Taksir banyaknya prima 10-digit di rentang $[10^9, 10^9 + 1000]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $h$ sangat kecil (mis. $h = \sqrt{x}$), PNT biasa tak cukup kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori asimtotik dengan pencarian prima acak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\pi(x+h)-\pi(x) \approx h/\ln x$ selalu akurat saat $h = 10$.</p>
  </details>

  <details>
  <summary><h3>B. Dugaan Legendre: selalu ada prima di antara $n^2$ dan $(n+1)^2$</h3></summary>
  <p><strong>Catatan:</strong> Status masalah terbuka klasik dengan jendela $h = 2n+1 \approx 2\sqrt{x}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dugaan Legendre masih jauh melampaui jangkauan metode elementer.</p>
  <h4>Poin bahasan</h4>
  <p>Lebar interval $(n+1)^2 - n^2 = 2n+1$ hanya setara $2\sqrt{x}$, lebih kecil dari batas Baker–Harman–Pintz $x^{0{,}525}$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall n \ge 1,\; \exists p \in \mathbb{P}:\; n^2 \lt  p \lt  (n+1)^2 \text{ (terbuka)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi posisi $x=n^2$ dan $h=2n+1$. 2) Bandingkan eksponen $0{,}5$ terhadap batas tanpa syarat $0{,}525$. 3) Catat bahwa bahkan RH penuh baru mendekati $O(\sqrt{x}\ln x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$, antara $100$ dan $121$ terdapat 5 prima ($101,103,107,109,113$). Latihan: Verifikasi Legendre untuk $n=1$ hingga $n=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan konjektur terbuka rinci ada di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan betapa tipisnya batas antara diketahui dan terbuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim Dugaan Legendre sudah terbukti lewat Postulat Bertrand.</p>
  </details>

  <details>
  <summary><h3>C. Uji numerik rasio $\pi(2x)/\pi(x)$</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bahwa untuk $x$ cukup besar, $\pi(2x)$ hampir tepat dua kali $\pi(x)$ (bahkan sedikit kurang!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa secara asimtotik $\pi(2x)/\pi(x) \to 2$ dari arah bawah.</p>
  <h4>Poin bahasan</h4>
  <p>Dari PNT: $\frac{\pi(2x)}{\pi(x)} \sim \frac{2x/\ln(2x)}{x/\ln x} = \frac{2}{1 + \ln 2 / \ln x} \lt  2$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{x \to \infty} \frac{\pi(2x)}{\pi(x)} = 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi rasio $\pi(2x)/\pi(x)$ pada tabel data. 2) Substitusi bentuk PNT. 3) Amati suku penyebut $1 + \ln 2/\ln x \gt  1$ menyebabkan $\pi(2x) \lt  2\pi(x)$ untuk $x$ besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=500$: $\pi(1000)=168, \pi(500)=95$, rasio $168/95 \approx 1{,}768 \lt  2$. Latihan: Hitung rasio $\pi(100)/\pi(50)$ dan bandingkan dengan $2/(1+\ln 2/\ln 50)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait erat dengan masalah Hardy–Littlewood $\pi(x+y) \le \pi(x) + \pi(y)$.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh menarik di mana konvergensi monoton bisa dibaca langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\pi(2x) = 2\pi(x)$ selalu benar.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan saringan dan galat statistik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan model probabilistik Cramér (peluang $1/\ln n$) dengan fluktuasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan aproksimasi Poisson berlaku untuk cacah prima dalam blok acak.</p>
  <h4>Poin bahasan</h4>
  <p>Pada blok panjang $h$ di sekitar $x$, varians cacah prima mendekati rata-rata $\lambda = h/\ln x$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda = \frac{h}{\ln x}, \quad \sigma \approx \sqrt{\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\lambda = h/\ln x$. 2) Gunakan heuristik Poisson untuk menaksir peluang blok kosong $e^{-\lambda}$. 3) Bandingkan dengan data aktual melalui skrip Python.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dicari prima dalam jendela $h = 5\ln x$ di sekitar $x$, peluang tidak menemukan prima sekitar $e^{-5} \approx 0{,}67\%$. Latihan: Berapa lebar $h$ agar peluang menemukan minimal 1 prima $\gt  99\%$?</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan model heuristik, bukan teorema deterministik.</p>
  <h4>Keterkaitan</h4>
  <p>Alat berpikir praktis dalam kriptografi dan eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap model Cramér dapat dijadikan bukti formal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas distribusi dan keterkaitannya</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan Bertrand, Chebyshev, Mertens, dan PNT dalam satu diagram tangga kekuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu klaim sebaran prima memerlukan PNT atau cukup Chebyshev/Bertrand.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki kekuatan: Euclid $\subset$ Fermat/Erdős $\subset$ Chebyshev/Bertrand $\subset$ Mertens $\subset$ PNT $\subset$ RH. Rujukan: [S1] Ch. 22. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Euclid} \implies \text{Chebyshev} \implies \text{Bertrand} \subset \text{PNT}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan setiap hasil ke tingkat teori terlemah yang cukup membuktikannya. 2) Hindari memakai PNT jika batas Chebyshev sudah menyelesaikan soal. 3) Verifikasi seluruh syarat ambang $x_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan $p_n \le 2^n$, Bertrand sudah lebih dari cukup tanpa perlu PNT atau RH. Latihan: Tentukan tingkat terlemah yang cukup untuk membuktikan $\sum 1/p = \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga efisiensi argumentasi dalam penulisan ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh hasil Bab 1–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'meriam' PNT atau RH pada soal yang selesai dengan Bertrand.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Verifikasi Komputasional dengan Python</h2></summary>
<p><strong>Catatan:</strong> Menguji dan memvisualisasikan seluruh teorema distribusi prima menggunakan skrip sederhana.</p>

  <details>
  <summary><h3>A. Saringan Eratosthenes cepat untuk menghitung $\pi(x)$</h3></summary>
  <p><strong>Catatan:</strong> Implementasi efisien berbasis array boolean hingga $x = 10^7$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis saringan Eratosthenes bebas bug untuk mengumpulkan data $\pi(x)$ dan $g_n$.</p>
  <h4>Poin bahasan</h4>
  <p>Mulai pencoretan kelipatan $p$ dari $p^2$ dan hentikan loop luar saat $p^2 \gt  x$. Rujukan: [S3] Ch. 3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas waktu: $O(x \log\log x)$ (sesuai Teorema Mertens Kedua!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Alokasi array boolean ukuran $x+1$ bernilai <code>True</code>. 2) Tandai indeks 0 dan 1 sebagai <code>False</code>. 3) Untuk $p \le \sqrt{x}$ jika <code>is_prime[p]</code>, coret <code>range(p*p, x+1, p)</code>. 4) Jumlahkan seluruh entri <code>True</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan saringan hingga $x=10^6$ selesai di bawah 0,1 detik dan tepat mengembalikan $\pi(10^6) = 78.498$. Latihan: Verifikasi $\pi(10^5) = 9592$ dan cari celah prima terbesar di bawah $10^5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $x \gt  10^9$ diperlukan saringan tersegmentasi agar tidak kehabisan RAM.</p>
  <h4>Keterkaitan</h4>
  <p>Alat eksperimen utama untuk seluruh buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pencoretan dari $2p$ alih-alih $p^2$ sehingga membuang waktu.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung dan membandingkan $\theta(x)$, $\psi(x)$, dan $x$</h3></summary>
  <p><strong>Catatan:</strong> Skrip diagnostik untuk memeriksa rasio $\theta(x)/x$ dan $\psi(x)/x$ secara empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi batas Chebyshev $[0{,}921, 1{,}106]$ dan konvergensi menuju $1$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjumlahkan $\ln p$ dan $k\ln p$ langsung dari keluaran saringan. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\psi(x) - \theta(x)}{x} \to 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari daftar prima $\le x$, hitung <code>theta += log(p)</code>. 2) Hitung <code>k = floor(log(x, p))</code> lalu <code>psi += k * log(p)</code>. 3) Cetak rasio <code>theta/x</code> dan <code>psi/x</code> untuk $x = 10^2, 10^3, 10^4, 10^5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=1000$, $\theta(1000) \approx 956{,}25$ (rasio $0{,}956$) dan $\psi(1000) \approx 996{,}68$ (rasio $0{,}997$). Latihan: Amati di titik mana $\psi(x)/x$ pertama kali berada di dalam $[0{,}98, 1{,}02]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati dengan galat pembulatan titik-ambang <code>log(x, p)</code> di Python (<code>int(log(125,5))</code> bisa menjadi 2!).</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi teorema Bab 4 dan 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <code>math.floor(math.log(x, p))</code> tanpa menguji <code>p**(k+1) <= x</code>.</p>
  </details>

  <details>
  <summary><h3>C. Menguji konstanta Mertens $M$ dan $e^{-\gamma}$</h3></summary>
  <p><strong>Catatan:</strong> Mengamati konvergensi lambat $\sum_{p\le x} 1/p - \ln\ln x$ menuju $0{,}261497$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur secara langsung laju error $O(1/\ln x)$ Teorema Mertens Kedua dan Ketiga.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih terhadap konstanta $M$ dan $e^{-\gamma}$ mengecil seiring bertambahnya digit $x$. Rujukan: [S1] Ch. 22.8. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$M_x = \sum_{p \le x} \frac{1}{p} - \ln\ln x \to 0{,}261497$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan <code>1.0 / p</code> selama loop prima. 2) Kurangkan <code>math.log(math.log(x))</code>. 3) Cetak selisih terhadap <code>0.2614972128</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $x=10^4$, $M_x \approx 0{,}264$; di $x=10^6$, $M_x \approx 0{,}2618$ (galat hanya $0{,}0003$). Latihan: Lakukan eksperimen serupa untuk $\ln x \cdot \prod_{p\le x}(1-1/p)$ menuju $0{,}56146$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan berharap melihat konvergensi penuh hingga 10 desimal hanya dari $x=10^6$.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti nyata ketepatan Teorema Mertens.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lonjakan di tiap prima menyebabkan deret tidak pernah stabil.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi empiris Postulat Bertrand dan rantai prima</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa $p_{k+1}/p_k \lt  2$ dan memetakan seluruh celah rekor di bawah $10^6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun skrip pencari celah rekor prima (<em>maximal prime gaps</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali $p_{k+1}-p_k \gt  g_{\max}$, catat pasangan dan rasio $g_n / \ln^2 p_n$. Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_n = \frac{p_{n+1} - p_n}{\ln^2 p_n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan <code>prev_p = 2</code> dan <code>max_gap = 0</code>. 2) Iterasi prima berikutnya <code>p</code>. 3) Cek <code>gap = p - prev_p</code>; perbarui jika melampaui <code>max_gap</code>. 4) Verifikasi <code>p &lt; 2 * prev_p</code> selalu bernilai <code>True</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di bawah $10^6$, celah rekor terbesar adalah $114$ (antara $492.113$ dan $492.227$). Latihan: Hitung rasio $114 / \ln^2(492113)$ untuk mengecek konjektur Cramér.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekor celah prima terbesar di atas $10^{18}$ ditemukan proyek komputasi terdistribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 dan Bab 8 dalam satu alat uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pencarian linear setiap $n$ untuk Bertrand alih-alih mengecek <code>p < 2 * prev_p</code>.</p>
  </details>

  <details>
  <summary><h3>E. Validasi rumus Legendre $v_p(n!)$ terhadap <code>math.factorial</code></h3></summary>
  <p><strong>Catatan:</strong> Uji silang independen untuk mencegah kesalahan implementasi pada bilangan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan dua metode hitung valuasi $p$-adik faktorial.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan antara rumus lantai $\sum \lfloor n/p^k \rfloor$ dan rumus digit basis-$p$ $(n - s_p(n))/(p-1)$. Rujukan: [S4] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p(n!) = \sum_{k\ge 1} \lfloor n/p^k \rfloor = \frac{n - s_p(n)}{p-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Implementasikan fungsi <code>vp_floor(n, p)</code> dan <code>vp_digits(n, p)</code>. 2) Uji pada 100 pasangan acak $(n, p)$. 3) Verifikasi pada $n \le 500$ dengan membagi <code>math.factorial(n)</code> berulang kali oleh $p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=100, p=5$, ketiga metode tepat mengembalikan <code>24</code>. Latihan: Perluas uji otomatis untuk memeriksa $p^{v_p(\binom{2n}{n})} \le 2n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membangun kebiasaan audit kode ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji dengan angka terlalu besar menggunakan pembagian faktorial langsung sehingga melambat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Sebaran Prima pada Kriptografi dan Algoritma</h2></summary>
<p><strong>Catatan:</strong> Mengapa keberadaan dan kepadatan prima menjamin keandalan protokol modern.</p>

  <details>
  <summary><h3>A. Berapa banyak percobaan acak untuk menemukan prima $b$-bit?</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kepadatan $1/\ln(2^b) \approx 1/(0{,}693 b)$ untuk menaksir biaya pembangkitan kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ekspektasi jumlah kandidat ganjil yang harus diuji saat membuat prima RSA.</p>
  <h4>Poin bahasan</h4>
  <p>Karena kandidat genap langsung dibuang, rata-rata hanya dibutuhkan $\frac{b \ln 2}{2} \approx 0{,}347 b$ pengujian. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[\text{kandidat ganjil}] \approx \frac{b \ln 2}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan panjang bit prima $b$. 2) Hitung $\ln(2^b) = b \ln 2$. 3) Bagi 2 karena kita hanya menguji bilangan ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk prima 1024-bit (kunci RSA 2048-bit), rata-rata hanya perlu menguji $1024 \cdot 0{,}347 \approx 355$ bilangan ganjil acak! Latihan: Taksir rata-rata kandidat ganjil untuk prima 2048-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji primasitas Miller–Rabin dibahas pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi industri paling nyata dari PNT.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 saat mengklaim jumlah kandidat ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Jaminan eksistensi prima $b$-bit dari Postulat Bertrand</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan selalu ada sangat banyak prima di rentang $[2^{b-1}, 2^b]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan Postulat Bertrand dan PNT dengan jaminan ketersediaan kunci kriptografi.</p>
  <h4>Poin bahasan</h4>
  <p>Selang $[2^{b-1}, 2^b]$ adalah tepat selang $(n, 2n]$ dengan $n = 2^{b-1}$. Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(2^b) - \pi(2^{b-1}) \approx \frac{2^{b-1}}{b \ln 2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan Bertrand untuk jaminan minimal 1 prima. 2) Gunakan PNT untuk menaksir jumlah eksponensialnya. 3) Verifikasi keamanan terhadap serangan <em>brute-force</em> daftar prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $b=1024$, terdapat sekitar $2^{1023} / 710 \approx 10^{305}$ prima 1024-bit (jauh melampaui jumlah atom di alam semesta!). Latihan: Taksir orde banyaknya prima 256-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah kekhawatiran keliru bahwa prima besar akan 'habis'.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran teori ke keamanan siber.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira prima besar berjumlah sedikit karena rasio $\pi(x)/x \to 0$.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan modulus prima dalam tabel hash dan CRC</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi tabrakan (<em>collision</em>) hash dengan memilih ukuran tabel berupa prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan ukuran tabel hash prima tepat di atas $2\times$ jumlah data memakai Bertrand.</p>
  <h4>Poin bahasan</h4>
  <p>Bila kapasitas yang dibutuhkan $N$, Bertrand menjamin selalu ada prima di $[N, 2N]$. Rujukan: [S3] Ch. 3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exists p \in \mathbb{P}:\; N \lt  p \lt  2N$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung target kapasitas minimal $N$. 2) Cari bilangan prima terkecil di $[N, 2N]$. 3) Manfaatkan sifat koprima terhadap pola langkah <em>hash</em> periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menampung 1000 kunci dengan faktor beban $\lt  0{,}5$, ukuran prima $p=2003$ pasti berada di $(2000, 4000)$. Latihan: Pilih ukuran prima ideal untuk menggandakan tabel berukuran $509$.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur data modern juga memakai ukuran $2^k$ dengan fungsi <em>hash</em> acak kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi rekayasa perangkat lunak harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ukuran komposit genap dengan fungsi hash <code>key % size</code> sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Sidik jari (<em>fingerprinting</em>) probabilistik dengan prima acak</h3></summary>
  <p><strong>Catatan:</strong> Protokol Freivalds/Rabin–Karp untuk membandingkan dua berkas besar menggunakan satu prima kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas peluang tabrakan salah (<em>false positive</em>) memakai batas bawah $\pi(M)$.</p>
  <h4>Poin bahasan</h4>
  <p>Dua bilangan $A \ne B \lt  2^N$ punya paling banyak $N$ faktor prima bersama; memilih prima acak $p \le M$ memberi peluang salah $\le N / \pi(M)$. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(\text{tabrakan}) \le \frac{N}{\pi(M)} \approx \frac{N \ln M}{M}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan panjang bit berkas $N$. 2) Pilih ambang prima $M \gg N \ln N / \varepsilon$. 3) Pilih satu prima acak $p \le M$ dan kirim $A \bmod p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membandingkan berkas 1 Mbit ($N=10^6$) dengan galat $\lt  10^{-6}$, cukup pilih prima di sekitar $M = 10^{14}$ (hanya 47 bit!). Latihan: Hitung ukuran prima $M$ untuk berkas $N=10^4$ bit dengan batas galat $10^{-3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan luar biasa dari batas bawah $\pi(M)$ Chebyshev.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan guna praktis estimasi kepadatan prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memilih satu prima tetap (bukan acak) juga menjamin batas galat kecil.</p>
  </details>

  <details>
  <summary><h3>E. Saringan tersegmentasi dan batas memori</h3></summary>
  <p><strong>Catatan:</strong> Cara menghitung prima pada rentang $[L, R]$ raksasa tanpa mengalokasikan array sebesar $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang saringan hemat memori menggunakan prinsip bahwa pembagi prima hanya perlu $\le \sqrt{R}$.</p>
  <h4>Poin bahasan</h4>
  <p>Memori yang diperlukan hanya $O(\sqrt{R} + (R-L))$. Rujukan: [S3] Ch. 3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Basis prima: } p \le \sqrt{R}.$</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hasilkan semua prima $\le \sqrt{R}$ dengan saringan biasa. 2) Alokasi array boolean ukuran $R - L + 1$. 3) Untuk tiap prima dasar $p$, temukan kelipatan pertamanya $\ge L$ lalu coret lompatan $p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari seluruh prima di antara $10^{12}$ dan $10^{12} + 10^6$, basis prima hanya sampai $10^6$ (78.498 prima) dan array segmen hanya 1 MB! Latihan: Hitung indeks awal pencoretan untuk $p=7$ pada segmen $[100, 150]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk verifikasi Bertrand dan celah prima besar.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik komputasi modern berbasis teori elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan $p$ itu sendiri ketika $L \le p$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Sejarah Singkat dan Tokoh Distribusi Prima</h2></summary>
<p><strong>Catatan:</strong> Menempatkan teorema-teorema utama buku ini dalam garis waktu perkembangan matematika.</p>

  <details>
  <summary><h3>A. Euclid (~300 SM) hingga Eratosthenes (~240 SM)</h3></summary>
  <p><strong>Catatan:</strong> Lahirnya bukti tak terhingga prima dan saringan sistematis pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan lompatan logika Yunani kuno dari perhitungan menuju pembuktian deduktif.</p>
  <h4>Poin bahasan</h4>
  <p>Euclid membuktikan $\mathbb{P}$ tak hingga; Eratosthenes merancang algoritma pencacahan mekanis pertama. Rujukan: [S3] Ch. 3.2–3.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Euclid (Elemen IX.20): $\mathbb{P}$ tak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi masalah dasar: apakah prima berhenti? 2) Amati metode Euclid bebas tabel besar. 3) Pahami efisiensi saringan Eratosthenes dibanding pembagian satu per satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lebih dari dua milenium kemudian, kedua gagasan ini tetap diajarkan pada halaman pertama setiap buku teori bilangan. Latihan: Jelaskan beda pertanyaan yang dijawab Euclid dan Eratosthenes.</p>
  <h4>Batas Cakupan</h4>
  <p>Sejarah ringkas sebagai konteks konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi warna manusiawi pada teorema kering.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Euclid menghitung daftar prima besar untuk membuktikan ketakterhinggaan.</p>
  </details>

  <details>
  <summary><h3>B. Euler (1737), Legendre (1798), dan Gauss (1792–1849)</h3></summary>
  <p><strong>Catatan:</strong> Transisi dari analisis diskret menuju dugaan kepadatan asimtotik $1/\ln x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghargai bagaimana pengamatan tabel manual melahirkan fungsi $\operatorname{Li}(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Euler membuktikan $\sum 1/p = \infty$; Gauss di usia 15 tahun menebak kepadatan prima dari tabel Vega. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Gauss (1792): } \pi(x) \approx \int_2^x \frac{dt}{\ln t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan metode produk Euler dengan tabel empiris Gauss. 2) Catat bahwa Gauss belum mampu membuktikan dugaannya. 3) Tandai pentingnya merumuskan konjektur yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel manual Gauss hingga 3 juta sudah mengisyaratkan keunggulan $\operatorname{Li}(x)$ atas $x/\ln x$. Latihan: Hitung selisih nilai $\operatorname{Li}(x)$ dan $x/\ln x$ di $x=1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang biografi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani abad ke-18 ke era Chebyshev.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka Legendre dan Gauss sudah membuktikan PNT.</p>
  </details>

  <details>
  <summary><h3>C. Chebyshev (1850–1852) dan Riemann (1859)</h3></summary>
  <p><strong>Catatan:</strong> Terobosan dua jalur: batas real elementer vs fungsi zeta kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kontribusi Chebyshev ($\theta, \psi$, Bertrand) dan revolusi analitik Riemann.</p>
  <h4>Poin bahasan</h4>
  <p>Chebyshev datang paling dekat ke PNT tanpa analisis kompleks; Riemann menghubungkan sebaran prima dengan nol $\zeta(s)$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\zeta(s) = \sum_{n=1}^\infty \frac{1}{n^s} = \prod_p \frac{1}{1 - p^{-s}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat keberhasilan Chebyshev mengapit $\psi(x)/x$ di $[0{,}921, 1{,}106]$. 2) Kenali langkah lompatan Riemann dengan memperluas $s$ ke bidang kompleks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Makalah 8 halaman Riemann (1859) memicu seluruh teori bilangan analitik modern dan Masalah Milenium Hipotesis Riemann. Latihan: Tunjukkan produk Euler konvergen untuk $\operatorname{Re}(s) \gt  1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi $\zeta(s)$ kompleks dibahas di Analisis Kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh fungsi di buku ini ke peta besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Chebyshev membuktikan limit PNT tepat sama dengan $1$.</p>
  </details>

  <details>
  <summary><h3>D. Hadamard, de la Vallée Poussin (1896), dan Erdős–Selberg (1949)</h3></summary>
  <p><strong>Catatan:</strong> Dua era pembuktian PNT: melalui bebas-nol $\operatorname{Re}(s)=1$ dan bukti elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa bukti 1896 dan 1949 keduanya tetap dipelajari hingga kini.</p>
  <h4>Poin bahasan</h4>
  <p>1896 memakai analisis kompleks; 1949 membuktikan bahwa analisis kompleks tidak mutlak wajib. Rujukan: [S1] Ch. 22.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\zeta(1 + it) \ne 0 \implies \pi(x) \sim \frac{x}{\ln x}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan prasyarat teknis kedua bukti. 2) Catat bahwa bukti analitik saat ini memberi suku galat lebih kuat. 3) Hargai terobosan Erdős atas bukti ringkas Bertrand (1932).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di usia 19 tahun (1932), Paul Erdős menerbitkan bukti Postulat Bertrand yang seluruhnya muat dalam dua halaman! Latihan: Ringkas tiga bahan utama yang dipakai Erdős dalam bukti Bertrand.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga fokus pada perkembangan gagasan utama.</p>
  <h4>Keterkaitan</h4>
  <p>Inspirasi pembuktian kreatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti Erdős–Selberg adalah bukti pertama PNT.</p>
  </details>

  <details>
  <summary><h3>E. Era komputasi dan rekor $\pi(x)$ masa kini</h3></summary>
  <p><strong>Catatan:</strong> Dari tabel tangan Lehmer hingga perhitungan $\pi(10^{29})$ dengan algoritma analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan metode saringan langsung vs algoritma pencacah cepat modern.</p>
  <h4>Poin bahasan</h4>
  <p>Algoritma Lagarias–Miller–Odlyzko menghitung $\pi(x)$ dalam waktu $O(x^{2/3+\varepsilon})$, jauh lebih cepat dari mendaftar semua prima! Rujukan: [S1] Ch. 1.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{LMO}}(x) = O(x^{2/3 + \varepsilon})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pahami bahwa menghitung $\pi(x)$ jauh lebih mudah daripada mendaftar satu per satu semua prima $\le x$. 2) Bandingkan memori saringan $O(\sqrt{x})$ dengan waktu $O(x^{2/3})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat ini nilai $\pi(10^{29})$ telah diketahui persis tanpa pernah menyimpan seluruh daftar primanya! Latihan: Mengapa tidak mungkin menyimpan semua prima di bawah $10^{20}$ di komputer saat ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma analitik LMO dibahas lanjut di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup perspektif historis-komputasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu-satunya cara mengetahui $\pi(x)$ adalah menyaring semua angka sampai $x$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dan Audit Bukti Distribusi Prima</h2></summary>
<p><strong>Catatan:</strong> Mengenali kekeliruan logika dan penyalahgunaan asimtotik yang sering muncul.</p>

  <details>
  <summary><h3>A. Mengira $p_1\cdots p_k + 1$ selalu prima</h3></summary>
  <p><strong>Catatan:</strong> Audit terhadap contoh tandingan $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17 + 1 = 510.511 = 19 \cdot 97 \cdot 277$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan klaim paling populer tentang bukti Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan Euclid $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17 + 1 = 510.511$ bersifat komposit. Rujukan: [S3] Ch. 3.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$510.511 = 19 \times 97 \times 277$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah klaim hanya butuh eksistensi pembagi prima baru. 2) Jangan pernah menulis 'maka $N$ adalah bilangan prima baru'. 3) Ganti menjadi 'maka $N$ memiliki faktor prima baru'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk daftar $\{2,3,5,7,11,13\}$, $N=30031$ terbagi habis oleh $59$ dan $509$, keduanya tak ada di daftar awal. Latihan: Periksa faktorisasi $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13\cdot 17 + 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan kalimat bukti.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pemotongan nilai penuh pada ujian pembuktian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $N$ prima tanpa alasan.</p>
  </details>

  <details>
  <summary><h3>B. Menyamakan $\pi(x) \sim x/\ln x$ dengan $\pi(x) - x/\ln x \to 0$</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan menafsirkan arti simbol asimtotik $\sim$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konvergensi galat relatif dari konvergensi galat absolut.</p>
  <h4>Poin bahasan</h4>
  <p>Pada $x=10^6$, $|\pi(x) - x/\ln x| = 6.116$, namun rasio keduanya mendekati $1$. Rujukan: [S2] Ch. 4.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f \sim g \iff \lim \frac{f(x)}{g(x)} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti semua klaim '$f - g \to 0$' menjadi '$f/g \to 1$'. 2) Uji dengan $f(x)=x^2+x$ dan $g(x)=x^2$: $f \sim g$ tetapi $f-g = x \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sangat mudah melihat perbedaan: $1.000.001 / 1.000.000 \approx 1$, padahal selisihnya tidak nol. Latihan: Periksa apakah $\ln(x+1) \sim \ln x$ dan apakah selisihnya menuju nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada semua cabang analisis asimtotik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat ketepatan bahasa ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $x/\ln x$ untuk menaksir $\pi(x+100)-\pi(x)$ secara mentah dengan pengurangan.</p>
  </details>

  <details>
  <summary><h3>C. Mengira Postulat Bertrand juga berlaku pada selang terlalu sempit</h3></summary>
  <p><strong>Catatan:</strong> Contoh gagal untuk $n^2$ vs $(n+1)^2$ atau $(n, 1{,}1n)$ pada $n$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi batas domain sebelum menerapkan teorema keberadaan prima.</p>
  <h4>Poin bahasan</h4>
  <p>Bertrand hanya menjamin $(n, 2n]$; di $n=24$, tidak ada prima di $(23, 29)$! Rujukan: [S1] Ch. 22.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh gagal: $(24, 28)$ tidak memuat prima ($25,26,27$ komposit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek rasio ujung atas dan bawah interval. 2) Bila rasio $\lt  2$, jangan pakai Bertrand langsung; gunakan rujukan spesifik seperti Nagura ($6/5$ untuk $n\ge 25$). 3) Uji nilai $n$ kecil secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Interval $(113, 127)$ memuat 13 bilangan komposit berurutan ($114\dots 126$), sehingga $(114, 126)$ kosong prima! Latihan: Cari nilai $n$ terkecil di mana $(n, 1{,}2n)$ tidak memuat prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga disiplin penggunaan ambang $n_0$ teorema.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan pembuktian pada soal celah prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi Bertrand menjadi $(n, 1{,}5n)$ tanpa bukti tambahan.</p>
  </details>

  <details>
  <summary><h3>D. Menerapkan rumus Legendre $v_p(n!)$ pada basis komposit</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan fatal menulis $v_6(10!) = \lfloor 10/6 \rfloor = 1$ (padahal $v_6(10!)=4$!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah basis komposit menjadi faktor prima sebelum menghitung valuasi faktorial.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $m = p_1^{e_1}\cdots p_k^{e_k}$, berlaku $v_m(n!) = \min_i \lfloor v_{p_i}(n!) / e_i \rfloor$. Rujukan: [S4] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_{10}(n!) = \min(v_2(n!), v_5(n!)) = v_5(n!)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan basis $m$ menjadi pangkat prima. 2) Hitung $v_{p_i}(n!)$ untuk tiap prima $p_i$. 3) Ambil nilai minimum $\lfloor v_{p_i}(n!)/e_i \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $10! = 3.628.800$: $v_2(10!)=8, v_3(10!)=4 \implies v_6(10!) = \min(8,4) = 4$ (bukan 1!). Latihan: Hitung eksponen terbesar $12^k$ yang membagi $50!$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sering muncul pada soal olimpiade 'jumlah nol di akhir faktorial'.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan seluruh perhitungan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $v_p(n!) = \sum \lfloor n/p^k\rfloor$ saat $p$ bukan prima.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit bukti distribusi prima</h3></summary>
  <p><strong>Catatan:</strong> Lima titik kontrol sebelum mengesahkan argumen tentang $\pi(x)$, $\theta(x)$, atau Bertrand.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai keabsahan suatu bukti batas atau keberadaan prima secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <p>Cek: basis prima di Legendre, kasus tepi $n=1,2$, ketajaman ambang $x_0$, arti $\sim$, serta batas kesalahan. Rujukan: [S1]–[S4]. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Valid} \iff \text{domain sah} \land \text{eksponen tepat} \land \text{asimtotik akurat}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa semua kasus kecil ($n \lt  x_0$) diverifikasi terpisah. 2) Pastikan setiap pemakaian rumus Legendre hanya pada prima. 3) Cek apakah ada klaim 'pasti prima' pada bilangan $N$ besar tanpa bukti. 4) Uji satu angka konkret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Validasi terhadap bukti Bertrand: kasus $n=1$ ($p=2$), $2\le n \lt  4000$ (rantai 14 prima), dan $n \ge 4000$ (kontradiksi $4^{n/3}$). Latihan: Audit klaim bahwa $\pi(x) \ge \frac{x}{\ln x}$ untuk semua $x \ge 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kualitas pembuktian di seluruh seri Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum disiplin kerja Bab 1–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan bukti induksi tanpa memeriksa kasus dasar yang sesuai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan Peta Lanjut Distribusi Prima</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh batas, fungsi Chebyshev, Bertrand, Mertens, dan PNT dalam satu referensi terpadu.</p>

  <details>
  <summary><h3>A. Tabel master lima titik acuan ($10^2$ hingga $10^6$)</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan $\pi(x)$, $x/\ln x$, $\operatorname{Li}(x)$, $\theta(x)/x$, dan $\sum 1/p$ pada satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca seluruh pola distribusi prima secara serentak dari satu kumpulan angka.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel pembanding terpadu memudahkan pengecekan ketajaman semua teorema buku ini. Rujukan: [S2] Ch. 4.1–4.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(10^6) = 78.498, \; x/\ln x \approx 72.382, \; \operatorname{Li}(x) \approx 78.628$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih titik acuan $x = 10^2, 10^3, 10^4, 10^5, 10^6$. 2) Evaluasi setiap rumus aproksimasi. 3) Hitung galat relatif masing-masing terhadap nilai eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rasio $\pi(x)/(x/\ln x)$ turun mulus: $1{,}20 \to 1{,}16 \to 1{,}13 \to 1{,}10 \to 1{,}08$. Latihan: Tambahkan baris untuk $x = 500$ dengan saringan Python.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik rujukan utama bagi seluruh penulis naskah ebook.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum data Bab 2, 4, 5, 7, dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka perkiraan tanpa mencantumkan basis logaritma natural.</p>
  </details>

  <details>
  <summary><h3>B. Diagram ketergantungan bukti utama buku ini</h3></summary>
  <p><strong>Catatan:</strong> Alur deduktif: Legendre $\to$ Binomial $\to$ Chebyshev $\to$ Bertrand & Mertens $\to$ PNT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana setiap alat teknis mendukung teorema puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Jelas terlihat bahwa hampir seluruh bab bertumpu pada satu rumus sederhana: valuasi $p$-adik $n!$. Rujukan: [S1] Ch. 22. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_p(n!) \implies \binom{2n}{n} \implies \text{Chebyshev} \implies \text{Bertrand}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Telusuri tiap mata rantai implikasi. 2) Identifikasi titik pemisah antara jalur elementer dan jalur analitik kompleks. 3) Catat kembali batas berlakunya tiap hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa batas atas $\theta(n) \lt  n\ln 4$, pembuktian Bertrand Erdős tidak dapat menutup kelompok prima sedang. Latihan: Tunjukkan dua teorema dalam buku ini yang memakai rumus Stirling.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta kognitif utama bagi pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu navigasi ulang sebelum lanjut ke buku berikut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal teorema secara terpisah tanpa memahami kaitannya.</p>
  </details>

  <details>
  <summary><h3>C. Uji sintesis penaksiran gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan satu soal multi-langkah memadukan Bertrand, Chebyshev, Mertens, dan PNT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan berbagai batas secara harmonis pada kasus parameter baru.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh sintesis: untuk $x = 10^8$, taksir $\pi(x)$, $\pi(2x)-\pi(x)$, celah rata-rata, dan $\sum_{p\le x} 1/p$. Rujukan: [S1] Ch. 22 &amp; [S2] Ch. 4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\ln(10^8) \approx 18{,}42, \quad \ln\ln(10^8) \approx 2{,}91$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan PNT untuk $\pi(10^8) \approx 5{,}43\times 10^6$. 2) Gunakan Bertrand + PNT untuk $\pi(2\cdot 10^8)-\pi(10^8) \approx 5{,}0\times 10^6$. 3) Catat celah rata-rata $\approx 18{,}4$. 4) Taksir $\sum 1/p \approx 2{,}91 + 0{,}26 = 3{,}17$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semua besaran saling konsisten dan memberi gambaran utuh tentang dunia prima di sekitar 100 juta! Latihan: Ulangi keempat taksiran tersebut untuk $x = 10^{12}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan aproksimasi standar tanpa klaim eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Ujian menyeluruh penguasaan Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara $\ln x$ dan $\log_{10} x$ saat menghitung taksiran.</p>
  </details>

  <details>
  <summary><h3>D. Batas cakupan dan transisi ke Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Dari 'berapa banyak prima' menuju 'bagaimana menguji apakah satu bilangan prima'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan Buku 04 dengan Buku 02, Buku 05, dan Buku 38.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 04 fokus pada kepadatan dan sebaran; Buku 05 fokus pada uji Fermat-Euler, pseudoprime, dan Carmichael. Rujukan: [S1] Ch. 1–2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Buku 04 (Sebaran)} \to \text{Buku 05 (Uji Primasitas Elementer)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuntaskan batas $\pi(x)$ dan celah prima. 2) Catat pentingnya kerapatan $1/\ln x$ sebagai alasan uji primasitas probabilistik efisien. 3) Arahkan konjektur terbuka ke Buku 38.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena rata-rata 1 dari $0{,}35 b$ kandidat ganjil $b$-bit adalah prima, kita butuh uji cepat seperti Buku 05 untuk menemukannya. Latihan: Sebutkan dua hasil Buku 04 yang langsung dipakai saat merancang uji primasitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batasan kurikulum tetap tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup struktural yang rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan algoritma Miller–Rabin penuh ke dalam Buku 04.</p>
  </details>

  <details>
  <summary><h3>E. Latihan komprehensif akhir</h3></summary>
  <p><strong>Catatan:</strong> Tiga masalah terpadu mencakup Bertrand, Legendre, dan Mertens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketuntasan pemahaman analitik dan komputasional pembaca.</p>
  <h4>Poin bahasan</h4>
  <p>Satu bukti induksi/elementer, satu hitungan valuasi faktorial, dan satu taksiran Mertens. Rujukan: [S1]–[S4]. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan puncak: $p_k\#, \; v_p\binom{2n}{n}, \; \sum_{p\le x} 1/p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buktikan $\binom{2n}{n}$ selalu memiliki minimal satu faktor prima $\gt  n$ untuk $n \ge 1$ langsung dari Bertrand. 2) Hitung $v_3(\binom{50}{25})$. 3) Taksir $\prod_{p\le 10^4}(1-1/p)$ dengan Mertens Ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10$, $\binom{20}{10}$ habis dibagi $11, 13, 17, 19$ (semuanya $\gt 10$). Untuk $x=10^4$, $0{,}5615/\ln(10^4) \approx 0{,}0610$. Latihan: Kerjakan ketiga soal lengkap beserta verifikasi Python.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggabungkan keterampilan manual dan komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi akhir kompetensi Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan jawaban angka tanpa argumen teorema yang melandasinya.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa validasi dan konsistensi akhir</h3></summary>
  <p><strong>Catatan:</strong> Audit terakhir notasi, batas domain, serta akurasi nilai numerik sebelum produksi naskah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh isi Buku 04 bebas kekeliruan notasi maupun salah hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Periksa konsistensi $\ln$ vs $\log_{10}$, domain $x \ge x_0$, serta ketepatan empat rujukan <code>[S1]</code>–<code>[S4]</code>. Rujukan: [S1]–[S4]. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi(x) \sim \frac{x}{\ln x}, \quad \theta(x) \sim x, \quad \psi(x) \sim x, \quad \sum_{p\le x} \frac{1}{p} \sim \ln\ln x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan semua logaritma memakai basis natural $\ln$ kecuali tertulis eksplisit $\log_2$ atau $\log_{10}$. 2) Cek seluruh nilai tabel $\pi(10^k)$ kembali dengan Python. 3) Verifikasi ketiadaan tumpang tindih dengan Buku 02, 05, dan 38.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Validasi cepat: $\pi(10)=4, \pi(100)=25, \pi(1000)=168, \theta(10)=\ln(210), \psi(10)=\ln(2520)$. Latihan: Pastikan tidak ada contoh yang mencampur $\log_{10}$ dan $\ln$ tanpa konversi faktor $\ln 10 \approx 2{,}3026$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar mutu akhir sebelum produksi ebook.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian verifikasi Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai simbol $\log x$ secara ambigu tanpa menyatakan basisnya.</p>
  </details>

</details>
