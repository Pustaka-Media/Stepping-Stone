<h1>Solusi Deret Sekitar Titik Biasa Persamaan Linier</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 Matematika | Cabang 09. Persamaan Diferensial | Rumpun 03. Solusi Deret dan Fungsi Spesial | Buku 08 | Total: 18 Bab, 91 Subbab.</p>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang pembahasan solusi deret daya sekitar titik biasa persamaan diferensial linier (orde dua dan orde tinggi) beserta teorema eksistensi Fuchs, batas bawah radius konvergensi di bidang kompleks, teknik pergeseran indeks, rekursi dua-suku dan multi-suku, metode deret Taylor berurutan, penaksiran galat pemotongan, serta studi kasus persamaan Airy. Teori umum deret tak hingga dan uji konvergensi deret bilangan menjadi milik cabang Calculus Buku 30 sampai 32. Solusi sekitar titik singular reguler dan metode Frobenius menjadi milik Buku 09. Teori fungsi Bessel, polinomial ortogonal Legendre beserta rumus Rodrigues, serta fungsi ortogonal lanjutan (Laguerre, Hermite, Chebyshev) menjadi milik Buku 10 sampai 12.</p>

<details>
<summary><h2>Bab 1: Gagasan Solusi Deret Daya pada Persamaan Linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan matematis penggunaan deret daya sebagai kandidat solusi persamaan diferensial linier berkoefisien variabel, menetapkan struktur umum deret sekitar pusat nol, dan menyusun uji konsistensi awal terhadap persamaan berkoefisien konstan yang solusinya dikenal secara eksak.</p>

  <details>
  <summary><h3>A. Motivasi fungsi tak-elementer dan peran deret daya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterbatasan metode koefisien konstan ketika koefisien ODE bergantung pada variabel bebas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi persamaan diferensial linier yang tidak memiliki solusi tertutup elementer serta merumuskan peran deret tak hingga sebagai representasi eksak lokal.</p>
  <h4>Poin bahasan</h4><p>Kontras ODE berkoefisien konstan versus berkoefisien polinomial; contoh $y'' - xy = 0$ dan $y'' + e^x y = 0$; struktur representasi fungsi analitik oleh deret daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi elementer $y_e(x)$; persamaan diferensial linier homogen orde dua $a_2(x)y'' + a_1(x)y' + a_0(x)y = 0$; deret daya $\sum_{n=0}^{\infty} a_n x^n$ dengan koefisien real $a_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $a_2, a_1, a_0$ memuat $x$. Jika tidak konstan dan tidak berbentuk Cauchy-Euler $c_k x^k$, ajukan ansatz $y(x) = \sum_{n=0}^{\infty} a_n x^n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa $y'' - y = 0$ punya solusi $e^x, e^{-x}$, sedangkan $y'' - xy = 0$ tidak dapat ditulis sebagai kombinasi hingga fungsi trigonometri atau eksponensial. Latihan: klasifikasikan tiga ODE berikut menurut ketersediaan solusi elementer: $y''+4y=0$, $x^2y''+xy'-y=0$, dan $y''+xy=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada motivasi dan penetapan kandidat deret; uji kekonvergenan deret bilangan umum dirujuk ke cabang Calculus Buku 30 sampai 32.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk Subbab 1B (hipotesis analitik) dan seluruh Bab 3 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap ODE berkoefisien variabel mustahil diselesaikan secara analitik padahal persamaan Cauchy-Euler tetap memiliki solusi aljabar $x^r$.</p>
  </details>

  <details>
  <summary><h3>B. Hipotesis analitik dan ruang lingkup deret Maclaurin</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kondisi agar sebuah fungsi dapat direpresentasikan secara lokal oleh deret daya berpusat di $x_0 = 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara keterdiferensialan tak terbatas, keanalitikan real, dan pemakaian deret Maclaurin sebagai representasi solusi.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi analitik di titik pusat $x_0$; perbedaan antara fungsi $C^\infty$ dan fungsi analitik (contoh tandingan $e^{-1/x^2}$); peran deret Maclaurin pada ODE homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $f \in C^\omega(I)$; koefisien Taylor $a_n = f^{(n)}(0)/n!$; interval keterwakilkan $|x| < R$ dengan jari-jari konvergensi $R > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi analitik memenuhi $f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!} x^n$ pada persekitaran nol. Pastikan tidak ada singularitas pada $x = 0$ sebelum menyusun deret [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi $e^x = \sum_{n=0}^\infty x^n/n!$ berlaku untuk semua $x \in \mathbb{R}$, sedangkan $f(x)=e^{-1/x^2}$ (dengan $f(0)=0$) memiliki seluruh turunan nol di $0$ sehingga deret Maclaurinnya gagal mewakili $f$. Latihan: hitung empat suku awal Maclaurin dari $\ln(1+x)$ dan tentukan batas $R$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap sisa Lagrange tidak diturunkan ulang; hanya konsekuensi lokal bagi ODE yang dipakai di sini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prasyarat dari Calculus Buku 30 serta menyiapkan struktur pusat bukan nol pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan syarat terdiferensialkan tak hingga ($C^\infty$) dengan syarat analitik ($C^\omega$).</p>
  </details>

  <details>
  <summary><h3>C. Validasi metode deret pada persamaan orde satu $y' - y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menguji prosedur ansatz deret daya pada persamaan sederhana yang solusi eksaknya sudah diketahui.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan substitusi deret daya pada $y' - y = 0$, menurunkan rekursi koefisien, dan memulihkan fungsi eksponensial $a_0 e^x$.</p>
  <h4>Poin bahasan</h4><p>Substitusi deret $y = \sum a_n x^n$ dan $y' = \sum n a_n x^{n-1}$; pencocokan pangkat $x^n$; penarikan hubungan $a_{n+1} = a_n/(n+1)$; pengenalan kembali deret $e^x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan $y' - y = 0$; indeks penjumlahan $n \in \mathbb{N}_0$; faktor faktorial $n! = \prod_{k=1}^n k$ dengan $0! = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\sum_{n=1}^{\infty} n a_n x^{n-1} - \sum_{n=0}^{\infty} a_n x^n = 0$. Geser indeks suku pertama menjadi $\sum_{n=0}^{\infty} (n+1)a_{n+1} x^n$, sehingga $a_{n+1} = a_n/(n+1)$ dan $a_n = a_0/n!$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk syarat awal $y(0) = 3$, diperoleh $a_0 = 3$, $a_1 = 3$, $a_2 = 3/2$, $a_3 = 1/2$, cocok dengan $3e^x$. Latihan: ulangi prosedur yang sama untuk $y' + 2xy = 0$ dan kenali solusinya sebagai $a_0 e^{-x^2}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai ODE orde satu berkoefisien sederhana sebagai uji kewajaran; kasus orde dua dibahas mulai Subbab 1D dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Subbab 1D (pengujian pada osilator harmonik) dan Bab 5 (pola rekursi).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $(n+1)$ ketika menurunkan $x^{n+1}$ sehingga menghasilkan deret geometris alih-alih eksponensial.</p>
  </details>

  <details>
  <summary><h3>D. Validasi metode deret pada osilator harmonik $y'' + y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menguji pemisahan dua konstanta bebas $a_0$ dan $a_1$ pada persamaan orde dua berkoefisien konstan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rekursi jarak dua $a_{n+2} = -a_n/((n+2)(n+1))$ dan mengidentifikasi solusi basis $\cos x$ serta $\sin x$.</p>
  <h4>Poin bahasan</h4><p>Substitusi turunan kedua; pemisahan suku indeks genap dan ganjil; tanda bolak-balik $(-1)^k$; pembentukan kombinasi linier $a_0 \cos x + a_1 \sin x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan $y'' + y = 0$; indeks genap $n = 2k$ dan ganjil $n = 2k+1$; koefisien $a_{2k} = (-1)^k a_0/(2k)!$ dan $a_{2k+1} = (-1)^k a_1/(2k+1)!$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\sum_{n=0}^\infty [(n+2)(n+1)a_{n+2} + a_n]x^n = 0$, peroleh $a_{n+2} = -\frac{a_n}{(n+2)(n+1)}$. Iterasi terpisah untuk $n$ genap dan ganjil menghasilkan dua deret konvergen di seluruh $\mathbb{R}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $y(0) = 2, y'(0) = -1$, diperoleh $y(x) = 2(1 - x^2/2 + x^4/24 - \cdots) - (x - x^3/6 + x^5/120 - \cdots) = 2\cos x - \sin x$. Latihan: terapkan pada $y'' - 4y = 0$ untuk memulihkan $\cosh 2x$ dan $\sinh 2x$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas fenomena fisika pegas secara mendalam; fokus pada pemisahan dua deret basis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke Bab 6 (pembentukan dua basis solusi bebas linier).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan indeks genap dan ganjil menjadi satu rumus tunggal sehingga tanda negatif dan faktorial menjadi keliru.</p>
  </details>

  <details>
  <summary><h3>E. Peta perbandingan metode deret terhadap teknik orde dua lain</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan solusi deret daya secara proporsional terhadap metode persamaan karakteristik, reduksi orde, dan variasi parameter.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan syarat keberlakuan, bentuk keluaran, dan domain validitas metode deret daya terhadap metode analitik klasik pada persamaan linier.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan pemilihan metode berdasarkan tipe koefisien; keluaran tertutup versus deret tak hingga; efisiensi komputasi lokal di sekitar $x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain validitas $I = (x_0 - R, x_0 + R)$; biaya komputasi $O(N)$ per evaluasi polinomial parsial $S_N(x)$; klasifikasi koefisien konstan, Euler, dan polinomial umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) uji apakah koefisien konstan; (2) uji struktur Cauchy-Euler $c_k(x-x_0)^k y^{(k)}$; (3) jika gagal namun $x_0$ titik biasa, pakai deret daya Buku 08; (4) jika $x_0$ titik singular reguler, rujuk Buku 09 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+x^2)y'' + 2xy' = 0$, metode karakteristik gagal tetapi integrasi langsung menghasilkan $a_0 + a_1 \arctan x$, yang deretnya cocok tepat dengan solusi deret di $x_0=0$ untuk $|x|<1$. Latihan: pilih metode terbaik bagi empat persamaan berbeda dan jelaskan alasannya [S2].</p>
  <h4>Batas Cakupan</h4><p>Metode Frobenius dan transformasi Laplace tidak dijalankan pada bab ini; masing-masing berada di Buku 09 dan Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prasyarat Rumpun 02 (Orde Tinggi) dengan alur Bab 2 (uji titik biasa).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ekspansi deret yang panjang pada ODE berkoefisien konstan yang dapat selesai dalam dua baris lewat persamaan karakteristik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Klasifikasi Titik Biasa dan Koefisien Analitik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan bentuk normal persamaan diferensial linier orde dua dan merumuskan syarat agar suatu titik real atau kompleks digolongkan sebagai titik biasa. Pembahasan dibatasi pada pemisahan titik biasa dari titik singular tanpa memasuki konstruksi metode Frobenius.</p>

  <details>
  <summary><h3>A. Bentuk standar persamaan linier dan fungsi koefisien</h3></summary>

  <p><strong>Catatan:</strong> Menormalisasi persamaan diferensial linier agar koefisien turunan tertinggi bernilai satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan $P(x)y'' + Q(x)y' + R(x)y = 0$ ke bentuk standar $y'' + p(x)y' + q(x)y = 0$ dan mencatat domain terdefinisinya.</p>
  <h4>Poin bahasan</h4><p>Pembagian oleh $P(x)$; identifikasi fungsi rasional $p(x) = Q(x)/P(x)$ dan $q(x) = R(x)/P(x)$; pemantauan pembatalan faktor persekutuan antara pembilang dan penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien utama $P(x)$; koefisien standar $p(x) = Q(x)/P(x)$ dan $q(x) = R(x)/P(x)$; syarat $P(x) \neq 0$ pada domain $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi seluruh suku oleh $P(x)$ secara formal lalu sederhanakan pecahan jika terdapat faktor persekutuan polinomial. Contoh kehati-hatian: pada $x y'' + x y' + y = 0$, $p(x)=1$ analitik tetapi $q(x)=1/x$ singular di $x=0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x^2 - 1)y'' + 3x y' + 2y = 0$, diperoleh $p(x) = \frac{3x}{x^2-1}$ dan $q(x) = \frac{2}{x^2-1}$ yang terdefinisi pada $\mathbb{R} \setminus \{-1, 1\}$. Latihan: normalisasi $(x-2)y'' + (x^2-4)y' + y = 0$ dan identifikasi $p, q$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ODE linier homogen; bentuk non-homogen dengan sisi kanan $g(x)$ ditinjau ringkas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum Subbab 2B (uji titik biasa) dan Bab 9 (jarak ke singularitas).</p>
  <h4>Kesalahan umum</h4><p>Menilai titik biasa langsung dari $Q$ dan $R$ tanpa membagi terlebih dahulu dengan koefisien utama $P(x)$.</p>
  </details>

  <details>
  <summary><h3>B. Definisi formal titik biasa real dan kompleks</h3></summary>

  <p><strong>Catatan:</strong> Memformulasikan kriteria keanalitikan $p(z)$ dan $q(z)$ sebagai syarat perlu dan cukup bagi titik biasa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu titik $x_0$ merupakan titik biasa dengan memeriksa keanalitikan $p(x)$ dan $q(x)$ pada suatu cakram terbuka di sekitar $x_0$.</p>
  <h4>Poin bahasan</h4><p>Definisi titik biasa di $\mathbb{R}$ dan perluasannya ke $\mathbb{C}$; sifat penutupan jumlah/hasil kali/pembagian fungsi analitik bila penyebut tak nol; ketahanan fungsi polinomial dan eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik biasa $x_0 \iff p$ dan $q$ keduanya analitik pada cakram $|z - x_0| < \delta$ untuk suatu $\delta > 0$; fungsi holomorfik pada $\mathbb{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua tahap: (1) apakah $p(x)$ dan $q(x)$ memiliki deret Taylor konvergen di sekitar $x_0$? (2) jika rasional, apakah penyebut tak nol di $x_0$ setelah penyederhanaan? Kedua jawaban harus ya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + (\sin x) y' + (1/(1+x^2)) y = 0$, titik $x_0 = 0$ adalah titik biasa karena $\sin x$ seluruh dan $1/(1+x^2)$ analitik pada $|x| < 1$. Latihan: uji keanalitikan di $x_0 = 0$ untuk $y'' + |x| y = 0$ (bukan analitik) dan $y'' + (\cos x) y = 0$ (titik biasa) [S3].</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema Cauchy-Riemann atau analitikan umum kompleks; teorema tersebut dirujuk ke analisis kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi Subbab 2C dan Teorema Fuchs pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi kontinu seperti $|x|$ atau $x^{4/3}$ di $x_0 = 0$ sudah cukup untuk menjamin status titik biasa.</p>
  </details>

  <details>
  <summary><h3>C. Kriteria cepat untuk koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan penentuan titik biasa ketika $P(x), Q(x), R(x)$ merupakan polinomial tanpa faktor bersama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi seluruh titik biasa dari ODE berkoefisien polinomial cukup dengan mencari komplemen himpunan akar $P(z) = 0$.</p>
  <h4>Poin bahasan</h4><p>Himpunan akar real dan kompleks $P(z)=0$; reduksi faktor bersama $\gcd(P,Q,R)$; kasus $P(x)$ definit positif seperti $x^2 + 4$ yang tidak punya akar real namun punya akar imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar polinomial $Z(P) = \{z \in \mathbb{C} : P(z) = 0\}$; himpunan titik biasa $\Omega = \mathbb{C} \setminus Z(P_{\text{red}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P(z) = 0$ di bidang kompleks $\mathbb{C}$, bukan hanya $\mathbb{R}$. Semua $x_0 \in \mathbb{R}$ dengan $P(x_0) \neq 0$ adalah titik biasa [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x^2 + 9)y'' + xy' - 2y = 0$, akar penyebut adalah $z = \pm 3i$; maka semua $x_0 \in \mathbb{R}$ merupakan titik biasa, tetapi singularitas kompleks terletak pada jarak $3$ dari nol. Latihan: tentukan semua titik biasa dan singular kompleks dari $(x^3 - x)y'' + (x-1)y' + y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Metode penyelesaian di sekitar titik akar $P(z) = 0$ diserahkan penuh ke Buku 09.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Bab 9 (batas bawah radius konvergensi $\rho$).</p>
  <h4>Kesalahan umum</h4><p>Melupakan akar imajiner $P(z) = 0$ seperti $x^2 + 1 = 0$ sehingga keliru menduga radius konvergensi tak hingga.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi faktor persekutuan dan singularitas semu</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pembatalan aljabar yang dapat dihilangkan dari singularitas sejati pada koefisien rasional.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah faktor linear $(x - x_0)$ pada $P(x)$ habis membagi $Q(x)$ dan $R(x)$ sehingga $p(x)$ dan $q(x)$ tetap analitik di $x_0$.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi polinomial pembilang dan penyebut; singularitas yang dapat dihapus (removable singularity); pemeriksaan konsistensi persamaan hasil reduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P(x)=(x-x_0)P_1(x)$, $Q(x)=(x-x_0)Q_1(x)$, $R(x)=(x-x_0)R_1(x)$ dengan $P_1(x_0)\neq 0$, maka $x_0$ menjadi titik biasa setelah reduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $P, Q, R$ seluruhnya. Hanya bila $(x-x_0)$ membatalkan setidaknya seorde penuh terhadap multiplisitas di $P(x)$ pada kedua suku $Q$ dan $R$, maka $x_0$ kembali menjadi titik biasa [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x-1)y'' + (x^2-1)y' + (x-1)^2 y = 0$, diperoleh $p(x)=x+1$ dan $q(x)=x-1$ sehingga $x_0=1$ adalah titik biasa. Sebaliknya, pada $(x-1)y'' + (x-1)y' + y = 0$, $q(x)=1/(x-1)$ tetap singular. Latihan: uji $x_0=2$ pada $(x^2-4)y'' + (x-2)y' + (x^2-4)y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi titik singular yang tidak dapat dihapus (reguler vs ireguler) dibahas pada Buku 09.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung batas radius konvergensi pada Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencoret $(x-x_0)$ dari $P(x)$ dan $Q(x)$ tetapi lupa memeriksa apakah faktor tersebut juga membagi $R(x)$.</p>
  </details>

  <details>
  <summary><h3>E. Pemetaan titik biasa pada persamaan klasik fisika matematis</h3></summary>

  <p><strong>Catatan:</strong> Mengenali posisi titik biasa pada persamaan Airy, Legendre, Hermite, dan Chebyshev tanpa membahas fungsi spesialnya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi apakah $x_0 = 0$ dan titik-titik uji lainnya merupakan titik biasa pada empat persamaan klasik.</p>
  <h4>Poin bahasan</h4><p>Tabel klasifikasi titik $x_0 = 0, \pm 1$ pada Airy ($y''-xy=0$), Legendre ($(1-x^2)y''-2xy'+\alpha(\alpha+1)y=0$), Hermite ($y''-2xy'+2\alpha y=0$), dan Bessel ($x^2y''+xy'+(x^2-\nu^2)y=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Bessel tidak analitik di $x_0=0$ (singular reguler); Legendre analitik di $x_0=0$ namun singular di $x=\pm 1$; Airy dan Hermite analitik di seluruh $\mathbb{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis masing-masing dalam bentuk standar lalu daftar akar penyebut kompleksnya. Hasil ini langsung menentukan kelayakan metode Buku 08 versus Buku 09 [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Legendre, $p(x) = -2x/(1-x^2)$ dan $q(x) = \alpha(\alpha+1)/(1-x^2)$, sehingga $x_0=0$ titik biasa dengan jarak singularitas $1$, sedangkan $x_0=1$ bukan titik biasa. Latihan: lengkapi tabel klasifikasi untuk Chebyshev $(1-x^2)y''-xy'+n^2y=0$ dan Laguerre $xy''+(1-x)y'+\alpha y=0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Sifat ortogonalitas, polinomial Rodrigues, dan fungsi Bessel ordo khusus tetap menjadi milik Buku 10 sampai 12.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke Bab 18 (studi kasus Airy) sekaligus menegaskan batas dengan Buku 09 sampai 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan persamaan Bessel atau Laguerre sekitar $x_0=0$ memakai deret daya biasa alih-alih metode Frobenius.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Diferensiasi Suku demi Suku dan Manipulasi Indeks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan aturan teknis menurunkan deret daya di dalam interval konvergensi, menghapus suku bernilai nol, mengalikan dengan pangkat variabel $x^r$, serta menggeser indeks penjumlahan agar seluruh suku memiliki pangkat $x^m$ yang seragam.</p>

  <details>
  <summary><h3>A. Aturan diferensiasi suku demi suku pada cakram konvergensi</h3></summary>

  <p><strong>Catatan:</strong> Membenarkan operasi turunan formal deret daya beserta penentuan batas bawah indeks yang baru.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $y(x) = \sum_{n=0}^{\infty} a_n x^n$ hingga orde-$k$ dengan tetap mempertahankan jari-jari konvergensi $R$.</p>
  <h4>Poin bahasan</h4><p>Teorema diferensiasi deret daya pada $|x - x_0| < R$; pelestarian jari-jari konvergensi $R$; kenaikan batas bawah indeks dari $n=0$ menjadi $n=k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y^{(k)}(x) = \sum_{n=k}^{\infty} n(n-1)\cdots(n-k+1) a_n (x - x_0)^{n-k}$; khususnya $y' = \sum_{n=1}^{\infty} n a_n x^{n-1}$ dan $y'' = \sum_{n=2}^{\infty} n(n-1) a_n x^{n-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali mendiferensialkan sekali, kurangi pangkat $(x-x_0)$ sebanyak satu dan naikkan indeks awal sebanyak satu apabila koefisien turunannya bernilai nol pada indeks lama [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $y = \sum_{n=0}^{\infty} a_n x^n$, suku $n=0$ pada $y'$ dan suku $n=0,1$ pada $y''$ bernilai nol sehingga $y''(0) = 2a_2$ dan $y'''(0) = 6a_3$. Latihan: tuliskan bentuk eksplisit $y'''$ dan $y^{(4)}$ beserta empat suku pertama masing-masing [S2].</p>
  <h4>Batas Cakupan</h4><p>Bukti kekonvergenan seragam turunan deret daya diabaikan dan dirujuk ke Calculus Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat aljabar wajib untuk Subbab 3B sampai 3E dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $y'' = \sum_{n=0}^{\infty} n(n-1)a_n x^{n-2}$ dengan membiarkan indeks $n=0$ dan $n=1$ ikut aktif sehingga muncul pangkat negatif palsu $x^{-2}$ dan $x^{-1}$.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi perkalian variabel $x^r y^{(j)}$</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan faktor pangkat $x^r$ ke dalam sigma deret tanpa mengacaukan indeks awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan suku-suku bertipe $x^r y^{(j)}$ seperti $x y'$, $x^2 y''$, dan $x^3 y$ menjadi satu deret tunggal.</p>
  <h4>Poin bahasan</h4><p>Hukum eksponen $x^r x^{n-j} = x^{n+r-j}$; pemastian tidak ada pangkat negatif; pengecekan ulang suku yang hilang saat $n$ kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $r \in \mathbb{N}_0$: $x^r y^{(j)} = \sum_{n=j}^{\infty} \frac{n!}{(n-j)!} a_n x^{n+r-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $x^r$ ke dalam sigma terlebih dahulu dengan menjumlahkan eksponen sebelum melakukan pergeseran indeks [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suku $x^2 y''$, diperoleh $\sum_{n=2}^{\infty} n(n-1) a_n x^n$; perhatikan bahwa $x^n$ sudah sejajar tanpa pergeseran indeks lagi, dan kita boleh menulis ulang batas bawah sebagai $n=0$ karena faktor $n(n-1)$ nol untuk $n=0,1$. Latihan: hitung bentuk sigma tunggal untuk $x y''$, $x^2 y'$, dan $x^3 y$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Perkalian deret dengan fungsi non-polinomial seperti $\cos x$ dibahas pada Bab 13 melalui deret Cauchy.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada penyusunan relasi rekursi Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pergeseran indeks sebelum memasukkan faktor $x^r$, mengakibatkan ketidakselarasan pangkat saat dijumlahkan.</p>
  </details>

  <details>
  <summary><h3>C. Teknik pergeseran indeks penjumlahan ($m = n - k$)</h3></summary>

  <p><strong>Catatan:</strong> Menyeragamkan eksponen menjadi $x^m$ di seluruh suku sigma sebelum penyatuan koefisien.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan substitusi indeks baru $m$ secara akurat lengkap dengan transformasi batas bawah dan seluruh kemunculan $n$.</p>
  <h4>Poin bahasan</h4><p>Penetapan variabel indeks pengganti $m$; penyelesaian aljabar $n$ dalam $m$; penyesuaian batas bawah $n = n_0 \implies m = m_0$; penggantian nama kembali indeks dummy $m \to n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pangkat adalah $x^{n+s}$, tetapkan $m = n+s \iff n = m-s$; batas bawah $n \ge n_0$ berubah menjadi $m \ge n_0 + s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah tiga baris: (1) definisikan $m = \text{eksponen}$; (2) tulis $n = m - s$; (3) substitusi $n$ dan batas bawah secara serentak ke seluruh sigma [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah $\sum_{n=2}^{\infty} n(n-1) a_n x^{n-2}$ dengan $m = n-2$ ($n = m+2$, batas $m=0$) menjadi $\sum_{m=0}^{\infty} (m+2)(m+1) a_{m+2} x^m$. Latihan: geser indeks agar berpangkat $x^m$ untuk $\sum_{n=1}^\infty n a_n x^{n+1}$ dan $\sum_{n=0}^\infty a_n x^{n+3}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup indeks negatif atau pangkat pecahan $\alpha$ khas metode Frobenius (milik Buku 09).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti teknis Bab 4 (penyelarasan pangkat) dan Bab 14 (diagnostik salah tanda).</p>
  <h4>Kesalahan umum</h4><p>Menggeser indeks pada faktor $x^{n-2}$ namun lupa mengganti $n$ menjadi $m+2$ di dalam koefisien $a_n$ atau faktor $n(n-1)$.</p>
  </details>

  <details>
  <summary><h3>D. Indeks dummy dan pencegahan bentrok simbol</h3></summary>

  <p><strong>Catatan:</strong> Menjaga kejelasan notasi ketika beberapa deret dijumlahkan dalam satu persamaan panjang.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nama indeks yang konsisten sebelum dan sesudah penyatuan sigma tanpa mencampuradukkan indeks penjumlahan dan konstanta parameter ODE.</p>
  <h4>Poin bahasan</h4><p>Sifat indeks dummy ($\sum_n = \sum_k = \sum_m$); larangan memakai huruf parameter persamaan (misal $n$ dalam Legendre $n(n+1)$) sebagai indeks sigma.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan indeks $k, m, j$ jika huruf $n$ telah terikat sebagai parameter konstanta persamaan diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap simbol dalam satu baris: pastikan indeks penjumlahan tidak muncul di luar sigma dan tidak bertabrakan dengan parameter bebas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - 2x y' + 2\alpha y = 0$, indeks $n$ bebas dipakai karena parameter persamaan bernama $\alpha$; sebaliknya bila parameter ditulis $2n y$, ganti indeks deret menjadi $k$: $\sum_{k=0}^{\infty} a_k x^k$. Latihan: perbaiki notasi bentrok pada $\sum_{n=0}^\infty (n^2 - n) a_n x^n$ bila $n$ merupakan orde persamaan [S1].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada penulisan simbolik baku di seluruh buku ini.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerancuan indeks pada Bab 8 (orde tinggi) dan Bab 12 (rekursi multi-suku).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan huruf $n$ ganda baik sebagai orde persamaan maupun indeks penjumlahan di baris yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa aljabar sebelum menyatukan sigma</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan uji cepat suku demi suku untuk memastikan hasil pergeseran indeks identik dengan deret semula.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tiga suku pertama hasil pergeseran indeks terhadap ekspansi manual deret sebelum pergeseran.</p>
  <h4>Poin bahasan</h4><p>Uji substitusi tiga nilai awal indeks; pengecekan kesamaan pangkat terkecil dan koefisiennya; pengecekan tanda positif/negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas uji: $T(m_0) = S(n_0)$, $T(m_0+1) = S(n_0+1)$, $T(m_0+2) = S(n_0+2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi manual tiga suku dari bentuk sebelum geser dan tiga suku dari bentuk sesudah geser. Jika satu saja pangkat atau koefisien berbeda, perbaiki substitusi $n(m)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x y' = \sum_{n=1}^\infty n a_n x^n$ dibandingkan $\sum_{m=2}^\infty (m-1)a_{m-1}x^m$ yang jelas salah karena pangkat awalnya melompat ke $x^2$. Uji tiga suku langsung menangkap kesalahan tersebut. Latihan: verifikasi tiga suku untuk $y'' + 2x y' + y$ setelah seluruh indeks menjadi $m$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa pemeriksaan lokal aljabar; uji keakuratan solusi ODE menyeluruh dilakukan lewat substitusi balik pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional Bab 3 dan gerbang masuk ke Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melewati uji tiga suku sehingga satu kesalahan kecil di awal terbawa ke seluruh rekursi dan basis solusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Prinsip Identitas dan Penyelarasan Pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan teorema ketunggalan deret daya untuk menurunkan persamaan aljabar antarkoefisien. Penekanan utama diberikan pada pemisahan suku berderajat rendah yang tidak tercakup oleh batas bawah sigma bersama.</p>

  <details>
  <summary><h3>A. Teorema identitas deret daya</h3></summary>

  <p><strong>Catatan:</strong> Mendasari langkah penyamaan setiap koefisien $x^m$ menjadi nol secara sah secara matematis.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teorema ketunggalan koefisien pada persamaan $\sum_{m=0}^{\infty} c_m (x-x_0)^m = 0$ pada suatu interval terbuka.</p>
  <h4>Poin bahasan</h4><p>Bunyi teorema identitas; keharusan berlaku pada seluruh interval terbuka $|x-x_0|<\delta$ bukan hanya satu titik; implikasi $c_m = 0$ untuk seluruh $m \ge 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{m=0}^{\infty} c_m x^m = 0$ untuk $|x| < \delta \implies c_m = \frac{1}{m!} \frac{d^m}{dx^m}(0)\Big|_{x=0} = 0$ bagi setiap $m \in \mathbb{N}_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah seluruh suku ODE disatukan dalam satu deret tunggal $\sum_{m=0}^\infty c_m x^m = 0$ pada cakram konvergensi, simpulkan $c_m = 0$ untuk semua $m$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + xy = 0$, kita memperoleh $2a_2 + \sum_{m=1}^{\infty} [(m+2)(m+1)a_{m+2} + a_{m-1}]x^m = 0$, sehingga $2a_2 = 0$ dan $(m+2)(m+1)a_{m+2} + a_{m-1} = 0$ untuk $m \ge 1$. Latihan: terapkan teorema pada $(1+x)y' - y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deret asimtotik yang koefisiennya belum tentu tunggal tanpa kondisi sektor.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teoretis bagi seluruh penurunan relasi rekursi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $c_m = 0$ sebelum seluruh deret disatukan dalam satu indeks dan pangkat seragam.</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan batas bawah indeks bersama</h3></summary>

  <p><strong>Catatan:</strong> Menentukan pangkat terbesar di antara batas bawah semua sigma sebagai titik mulai sigma gabungan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan suku-suku berderajat rendah hingga seluruh sigma aktif memiliki batas bawah yang persis sama $m = m_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Penentuan $m_{\max} = \max(m_1, m_2, \ldots, m_s)$; penjabaran manual suku $m < m_{\max}$; penyatuan sisa sigma ke dalam satu kurung siku.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika deret pertama mulai di $m=0$ dan kedua di $m=2$, maka $m_{\max} = 2$; suku $m=0$ dan $m=1$ dari deret pertama wajib dikeluarkan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas bawah seluruh sigma berpangkat $x^m$. Keluarkan suku-suku ekstra dari sigma yang batas bawahnya lebih kecil hingga seluruhnya dimulai di $m_{\max}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\sum_{m=0}^\infty (m+2)(m+1)a_{m+2} x^m + \sum_{m=1}^\infty a_{m-1} x^m = 0$, $m_{\max}=1$, sehingga keluar $2a_2$ dan tersisa $\sum_{m=1}^\infty [(m+2)(m+1)a_{m+2}+a_{m-1}]x^m = 0$. Latihan: selaraskan batas bawah untuk $y'' + x^2 y = 0$ ($m_{\max}=2$) [S2].</p>
  <h4>Batas Cakupan</h4><p>Bila ada suku konstan tanpa sigma (misal sisi kanan $+3$), suku tersebut masuk kelompok pangkat $m=0$.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Subbab 4C (suku pangkat awal) dan Bab 12 (rekursi multi-suku).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua sigma berbeda batas bawah tanpa memisahkan suku awalnya sehingga mengasumsikan $a_{-1}$ ada.</p>
  </details>

  <details>
  <summary><h3>C. Ekstraksi persamaan koefisien untuk pangkat rendah</h3></summary>

  <p><strong>Catatan:</strong> Menentukan hubungan awal antara $a_0, a_1, a_2, a_3$ dari suku-suku terpisah di luar sigma utama.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan skalar pada $m = 0, 1, \ldots, m_{\max}-1$ sebelum memasuki rumus rekursi umum.</p>
  <h4>Poin bahasan</h4><p>Substitusi langsung $m=0,1$; penentuan apakah $a_2 = 0$ atau bergantung pada $a_0$; pemeriksaan tidak adanya kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan suku luar: $c_0 = 0, c_1 = 0, \ldots, c_{m_{\max}-1} = 0$ menghasilkan syarat inisial koefisien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan setiap persamaan luar secara berurutan terhadap koefisien berindeks terbesar dalam persamaan tersebut, nyatakan dalam $a_0$ atau $a_1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + x^2 y = 0$: suku $m=0$ memberi $2a_2 = 0 \implies a_2 = 0$; suku $m=1$ memberi $6a_3 = 0 \implies a_3 = 0$; barulah untuk $m \ge 2$ berlaku $(m+2)(m+1)a_{m+2} + a_{m-2} = 0$. Latihan: ekstrak semua persamaan luar untuk $y'' + x^3 y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ODE homogen orde dua di sini; untuk orde tiga dengan tiga parameter awal lihat Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mencegah hilangnya suku $a_2=0$ atau $a_3=0$ saat menyusun basis pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan relasi rekursi umum mundur ke $m=0$ atau $m=1$ yang memunculkan indeks negatif $a_{-1}$ atau $a_{-2}$.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi kasus khusus suku bebas yang tidak hilang</h3></summary>

  <p><strong>Catatan:</strong> Menangani situasi ketika koefisien $a_0$ atau $a_1$ seolah-olah menghilang dari persamaan pangkat rendah.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah konstanta bebas tetap tepat sama dengan orde persamaan pada setiap titik biasa.</p>
  <h4>Poin bahasan</h4><p>Prinsip dimensi ruang solusi $\dim(V) = 2$ pada ODE orde dua di sekitar titik biasa; pemeriksaan faktor nol pada koefisien $a_0, a_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah koefisien bebas di sekitar titik biasa untuk ODE linier homogen orde-$k$ wajib tepat $k$: yaitu $a_0, a_1, \ldots, a_{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila perhitungan menghasilkan $a_0 = 0$ secara paksa pada suatu titik biasa, pasti terdapat kesalahan aljabar atau titik tersebut ternyata bukan titik biasa [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x y'' + y' = 0$ (singular di nol), substitusi deret biasa memaksa $a_1 = 0$, indikasi kuat bahwa $x_0=0$ bukan titik biasa. Sebaliknya, pada $(1-x^2)y'' - 2xy' + 6y = 0$, $a_0$ dan $a_1$ tetap bebas penuh. Latihan: cek kebebasan $a_0, a_1$ pada $y'' + 2y' + xy = 0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Penjelasan mengapa $a_0$ bisa terbatasi pada titik singular dibahas dalam Buku 09.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai alarm mutu otomatis sebelum menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil $a_0 = 0$ begitu saja pada soal titik biasa tanpa memeriksa ulang langkah pergeseran indeks.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja terstandar penyelarasan pangkat untuk ODE polinomial</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh proses dari ODE mentah hingga himpunan persamaan koefisien siap dipecahkan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar kerja sistematis kolom per kolom: suku ODE, ekspresi sigma awal, pergeseran $x^m$, batas bawah, dan persamaan koefisien.</p>
  <h4>Poin bahasan</h4><p>Format tabel penyelarasan pangkat; pemisahan jelas kolom $m=0, 1, 2$ terhadap $m \ge m_{\max}$; pencegahan salah salin tanda minus.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris tabel untuk $P(x)y'' + Q(x)y' + R(x)y = 0$ menghasilkan jumlah kolom per nilai $m$ yang langsung disamakan dengan $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan secara tabular: tulis setiap suku hasil distribusi $P, Q, R$ sebagai satu baris terpisah, geser semua ke $x^m$, lalu jumlahkan secara vertikal per pangkat [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(1+x^2)y'' - 4xy' + 6y = 0$, distribusi menghasilkan empat baris ($y'', x^2 y'', -4xy', 6y$). Penjumlahan vertikal memberi $(m+2)(m+1)a_{m+2} + [m(m-1)-4m+6]a_m = 0$ untuk semua $m \ge 0$ karena faktor pengali $a_m$ nol di indeks bawah. Latihan: buat tabel penyelarasan untuk $(2+x^2)y'' - xy' + 4y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk koefisien polinomial; untuk koefisien transenden seperti $e^x$ gunakan metode Bab 13.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang kali pada Bab 5, Bab 7, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan distribusi panjang dalam satu baris paragraf tanpa tabel sehingga tanda negatif kerap tertinggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Konstruksi Relasi Rekursi Koefisien</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada cara mengisolasi koefisien berindeks tertinggi ke ruas kiri sehingga terbentuk rumus rekursi eksplisit, serta mengklasifikasikan jarak langkah indeks rekursi pada persamaan berkoefisien polinomial.</p>

  <details>
  <summary><h3>A. Isolasi koefisien berindeks tertinggi</h3></summary>

  <p><strong>Catatan:</strong> Membentuk rumus eksplisit $a_{m+s} = F(m, a_m, \ldots)$ agar koefisien dapat dihitung berurutan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindahkan seluruh suku berindeks lebih rendah ke ruas kanan dan membagi dengan koefisien pengali $a_{m+s}$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi indeks terbesar; syarat pembagi tidak pernah nol untuk $m \ge m_{\max}$; penyederhanaan pecahan aljabar.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk standar rekursi orde-$r$: $a_{m+s} = \frac{-\sum_{j=0}^{s-1} d_j(m) a_{m+j}}{c(m)}$, dengan $c(m) \neq 0$ pada seluruh $m \ge m_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan koefisien utama di penyebut berasal dari suku $P(0) y''$ sehingga bernilai $P(0)(m+2)(m+1) \neq 0$ untuk setiap $m \ge 0$ di titik biasa [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(m+2)(m+1)a_{m+2} + (m^2 - 5m + 6)a_m = 0$, faktorkan pembilang menjadi $(m-2)(m-3)$ sehingga $a_{m+2} = -\frac{(m-2)(m-3)}{(m+2)(m+1)} a_m$. Latihan: isolasi koefisien tertinggi dari $3(m+2)(m+1)a_{m+2} - (2m+1)a_m = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan cara mencari bentuk tertutup produk faktorial dari rekursi ditangguhkan ke Bab 11.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil Bab 4 langsung menuju Subbab 5B sampai 5E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memfaktorkan pembilang ketika terdapat akar bilangan bulat yang sebenarnya menghentikan deret menjadi polinomial.</p>
  </details>

  <details>
  <summary><h3>B. Rekursi dua suku berjarak dua ($a_{n+2}$ dalam $a_n$)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kelas rekursi yang paling sering muncul pada persamaan berkoefisien genap.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan struktur pemisahan rantai koefisien genap dan ganjil pada relasi rekursi berlangkah dua.</p>
  <h4>Poin bahasan</h4><p>Dua rantai bebas: rantai genap ($a_0 \to a_2 \to a_4 \to \cdots$) dan rantai ganjil ($a_1 \to a_3 \to a_5 \to \cdots$); hubungan dengan simetri fungsi genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>$a_{n+2} = g(n) a_n$ untuk $n \ge 0$; himpunan solusi terurai menjadi $y_1(x) = \sum a_{2k} x^{2k}$ dan $y_2(x) = \sum a_{2k+1} x^{2k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan perhitungan $a_2, a_4, a_6$ dari $a_0$ dan $a_3, a_5, a_7$ dari $a_1$. Jangan mencampur kedua rantai saat mengevaluasi faktor kali [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a_{n+2} = -\frac{a_n}{n+2}$ ($n \ge 0$), diperoleh $a_2 = -a_0/2$, $a_4 = a_0/8$, $a_6 = -a_0/48$ dan $a_3 = -a_1/3$, $a_5 = a_1/15$. Latihan: hitung sampai $a_7$ untuk $a_{n+2} = \frac{n-1}{(n+2)(n+1)} a_n$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk langkah dua; langkah tiga atau empat dikaji pada Subbab 5C dan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 6 untuk mengekstraksi $y_1$ dan $y_2$.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari hubungan langsung antara $a_2$ dan $a_1$ pada rekursi berjarak dua yang sebenarnya saling lepas.</p>
  </details>

  <details>
  <summary><h3>C. Rekursi dua suku berjarak tiga dan empat</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi rantai indeks modulo 3 atau modulo 4 pada ODE seperti Airy ($y''-xy=0$) atau $y''+x^2y=0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan koefisien ke kelas kongruensi indeks mod $k$ dan menandai rantai mana yang bernilai nol seluruhnya.</p>
  <h4>Poin bahasan</h4><p>Aritmetika kongruensi indeks mod 3 dan mod 4; rantai nol yang dipicu $a_2=0$ atau $a_3=0$; struktur celah pangkat pada deret hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada langkah $k$: jika $a_{n+k} = g(n) a_n$, indeks terbagi menjadi $k$ kelas residu; hanya kelas $n \equiv 0$ dan $n \equiv 1 \pmod k$ yang umumnya tak nol pada ODE orde dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan nilai awal kelas $0, 1, \ldots, k-1$ dari persamaan luar Bab 4. Rantai yang berpangkal di koefisien bernilai nol akan tetap nol selamanya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + x^2 y = 0$ ($k=4$), persamaan luar memberi $a_2 = a_3 = 0$, sehingga kelas $n \equiv 2, 3 \pmod 4$ musnah; hanya $x^{4j}$ dan $x^{4j+1}$ yang bertahan. Latihan: petakan kelas residu dan rantai nol bagi $y'' - x^3 y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Persamaan Airy dibahas secara mendalam pada Bab 18; di sini cukup pola kongruensinya.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan kelas indeks pada Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $a_2$ dapat menjadi parameter bebas ketiga pada rekursi langkah tiga padahal ODE orde dua hanya punya dua parameter bebas.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi faktor pemutus deret menjadi solusi polinomial</h3></summary>

  <p><strong>Catatan:</strong> Menemukan kondisi parameter ODE yang memutus rantai koefisien pada indeks tertentu menjadi nol.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah pembilang rekursi $g(n)$ memiliki akar bilangan bulat tak negatif $n = N$ sehingga $a_{N+k} = 0$ dan seterusnya.</p>
  <h4>Poin bahasan</h4><p>Akar bilangan bulat pembilang; pemutusan sepihak pada satu basis ($y_1$ atau $y_2$) sementara basis lain tetap deret tak hingga; pengantar singkat polinomial solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $a_{n+2} = \frac{p(n)}{q(n)} a_n$ dan $p(N) = 0$ untuk $N$ genap, maka $a_{N+2} = a_{N+4} = \cdots = 0$, menjadikan $y_1(x)$ polinomial derajat $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari akar rasional/bulat dari pembilang rekursi sebelum memperluas banyak suku. Periksa paritas akar untuk mengetahui basis mana yang berhenti [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan $(1-x^2)y'' - 2xy' + 6y = 0$, diperoleh $a_{n+2} = \frac{(n-2)(n+3)}{(n+2)(n+1)} a_n$. Saat $n=2$ (genap), $a_4=a_6=\cdots=0$, menghasilkan polinomial $y_1(x) = a_0(1-3x^2)$, sedangkan $y_2$ tetap deret tak hingga. Latihan: cari nilai $\lambda$ agar $y'' - 2xy' + 2\lambda y = 0$ memiliki solusi polinomial derajat tiga [S3].</p>
  <h4>Batas Cakupan</h4><p>Sifat ortogonalitas polinomial Legendre dan Hermite tidak dibahas; diserahkan ke Buku 11 dan 12.</p>
  <h4>Keterkaitan</h4><p>Membantu penyederhanaan kasus uji pada Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketika $y_1$ berhenti menjadi polinomial, maka $y_2$ otomatis ikut berhenti juga.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi tak homogen dan pergeseran ke langkah berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan perbedaan bentuk rekursi ketika ODE memiliki suku pemaksa $g(x)$ analitik di ruas kanan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rekursi berujung suku konstan $b_m$ dari ekspansi deret sisi kanan $g(x) = \sum_{m=0}^{\infty} b_m x^m$.</p>
  <h4>Poin bahasan</h4><p>Suku pemaksa analitik $g(x)$; penambahan $b_m$ di pembilang rekursi; dekomposisi solusi menjadi solusi homogen plus solusi partikular $y_p$ dengan $a_0=a_1=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a_{m+2} = \frac{b_m - d_1(m)a_{m+1} - d_0(m)a_m}{c(m)}$; memilih $a_0=a_1=0$ menghasilkan satu solusi khusus $y_p(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan ruas kanan menjadi deret Maclaurin lebih dahulu, sejajarkan koefisien $b_m$ pada pangkat $x^m$, lalu masukkan ke sisi kanan persamaan rekursi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + y = x^2$, hanya $b_2 = 1$ tak nol; dengan $a_0=a_1=0$, diperoleh $a_2=a_3=0$, $a_4 = (1-a_2)/12 = 1/12$, $a_6 = -1/360$, cocok dengan $x^2 - 2 + 2\cos x$. Latihan: susun rekursi untuk $y'' - xy = 1 + x$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Metode variasi parameter non-deret berada di Rumpun 02 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke Bab 13 (masalah nilai awal dengan sisi kanan analitik).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $b_m$ dengan nol pada suku berderajat tinggi atau lupa menaikkan indeks pangkat saat menyamakan ruas kanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Menentukan Dua Basis Solusi Bebas Linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah relasi rekursi menjadi solusi umum $y(x) = a_0 y_1(x) + a_1 y_2(x)$, mengaitkan kedua konstanta bebas dengan nilai awal di $x_0$, dan membuktikan kebebasan linier keduanya menggunakan Wronskian.</p>

  <details>
  <summary><h3>A. Isolasi parameter bebas $a_0$ dan $a_1$</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan setiap koefisien $a_k$ ke dalam kombinasi linier eksplisit dari $a_0$ dan $a_1$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan suku-suku yang mengandung $a_0$ dan suku-suku yang mengandung $a_1$ dari deret total $y(x) = \sum a_k x^k$.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi pada ODE linier homogen; pemecahan $y(x) = a_0 y_1(x) + a_1 y_2(x)$; syarat baku $y_1(0)=1, y_1'(0)=0$ dan $y_2(0)=0, y_2'(0)=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1(x) = 1 + \sum_{k=2}^{\infty} \alpha_k (x-x_0)^k$ dengan $\alpha_1=0$; $y_2(x) = (x-x_0) + \sum_{k=2}^{\infty} \beta_k (x-x_0)^k$ dengan $\beta_0=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan koefisien $a_0$ dalam satu kurung dan koefisien $a_1$ dalam kurung lain setelah menghitung suku-suku rekursi. Verifikasi bahwa $y_1(x_0)=1, y_1'(x_0)=0$ dan $y_2(x_0)=0, y_2'(x_0)=1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $a_2 = -a_0/2$, $a_3 = -a_1/6$, $a_4 = a_0/24 - a_0/12 = -a_0/24$, maka $y_1 = 1 - x^2/2 - x^4/24 + \cdots$ dan $y_2 = x - x^3/6 + \cdots$. Latihan: pisahkan $y_1$ dan $y_2$ sampai $x^5$ jika $a_{n+2} = (a_{n+1} - a_n)/(n+2)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada persamaan homogen orde dua; perluasan ke tiga basis orde tiga dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi output langsung setelah Bab 5 dan prasyarat Subbab 6B sampai 6E.</p>
  <h4>Kesalahan umum</h4><p>Membuang suku $a_0 \cdot 1$ atau $a_1 \cdot x$ dari dalam deret sehingga fungsi basis kehilangan syarat awal kanoniknya.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan solusi melalui dua pemilihan syarat awal kanonik</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan alternatif komputasi lebih bersih daripada membawa huruf $a_0$ dan $a_1$ bersamaan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $y_1(x)$ dengan menetapkan $(a_0, a_1) = (1, 0)$ lalu menghitung $y_2(x)$ secara terpisah dengan $(a_0, a_1) = (0, 1)$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan pengurangan kesalahan simbolik pada rekursi tiga-suku; interpretasi basis standar; kesetaraan dengan pemfaktoran langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis 1: $a_0 = 1, a_1 = 0 \implies y_1$; Basis 2: $a_0 = 0, a_1 = 1 \implies y_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan rekursi dua kali dengan angka murni $(1,0)$ dan $(0,1)$. Pada rekursi yang mencampur $a_n$ dan $a_{n+1}$, cara ini mencegah ekspresi aljabar membengkak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - y' - xy = 0$, rekursi $a_{n+2} = \frac{(n+1)a_{n+1} + a_{n-1}}{(n+2)(n+1)}$ ($n\ge 1$, $a_2 = a_1/2$). Set $(1,0)$ memberi $a_2=0, a_3=1/6, a_4=1/24$; set $(0,1)$ memberi $a_2=1/2, a_3=1/6, a_4=1/8$. Latihan: susun $y_1, y_2$ hingga $x^5$ dengan cara sama untuk $y'' + xy' + y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Teknik numerik berderajat tinggi dibahas lebih lanjut pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu untuk rekursi multi-suku pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengatur $a_2 = 0$ untuk kasus $(1,0)$ bila persamaan luar bergantung pada $a_1$.</p>
  </details>

  <details>
  <summary><h3>C. Uji Wronskian di titik pusat $x_0$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara ketat bahwa pasangan basis $(y_1, y_2)$ selalu bebas linier pada seluruh interval konvergensi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung determinan Wronskian $W(y_1, y_2)(x_0)$ menggunakan nilai turunan pertama dan kedua basis standar.</p>
  <h4>Poin bahasan</h4><p>Definisi determinan Wronskian; teorema Abel bahwa $W(x) = W(x_0) \exp(-\int_{x_0}^x p(t)dt)$; implikasi $W(x_0) \neq 0 \implies W(x) \neq 0$ sepanjang interval analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>$W(y_1, y_2)(x_0) = \det \begin{pmatrix} y_1(x_0) & y_2(x_0) \\ y_1'(x_0) & y_2'(x_0) \end{pmatrix} = \det \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup evaluasi Wronskian di titik pusat $x_0$ tanpa perlu mengalikan dua deret tak hingga; selama $p(x)$ kontinu pada $(x_0-R, x_0+R)$, rumus Abel menjamin $W(x) \neq 0$ di seluruh interval [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' - xy = 0$, $p(x) = 0$ sehingga $W(y_1, y_2)(x) = 1$ konstan untuk semua $x \in \mathbb{R}$. Pada $y'' + xy' + y = 0$, $p(x) = x$ sehingga $W(x) = e^{-x^2/2} \neq 0$. Latihan: tentukan ekspresi tertutup $W(y_1, y_2)(x)$ pada $(1-x^2)y'' - 2xy' + 2y = 0$ lewat rumus Abel [S1].</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema Abel berada pada Rumpun 02 dan hanya dipakai hasilnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi jaminan teoretis bagi kasus Airy di Bab 18 dan orde tinggi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira kebebasan linier harus dibuktikan dengan menghitung hasil kali penuh dua deret tak hingga.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan masalah nilai awal langsung dari $a_0$ dan $a_1$</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan parameter abstrak solusi umum dengan syarat awal numerik $y(x_0) = \gamma_0$ dan $y'(x_0) = \gamma_1$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensubstitusikan nilai awal ke dalam solusi umum $y = a_0 y_1 + a_1 y_2$ untuk memperoleh solusi unik lokal.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung $a_0 = y(x_0)$ dan $a_1 = y'(x_0)$; ketunggalan solusi lokal berdasarkan Teorema Picard-Lindelof/Fuchs; contoh evaluasi di $x_0=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat awal $y(0) = \gamma_0, y'(0) = \gamma_1 \implies y(x) = \gamma_0 y_1(x) + \gamma_1 y_2(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila pusat ekspansi sama dengan titik syarat awal, tetapkan langsung $a_0 = \gamma_0$ dan $a_1 = \gamma_1$ lalu jalankan rekursi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' - xy = 0$ dengan $y(0)=2, y'(0)=-3$, substitusi langsung memberi $y(x) = 2(1 + x^3/6 + \cdots) - 3(x + x^4/12 + \cdots)$. Latihan: cari polinomial Taylor derajat lima untuk $y'' + (1+x)y = 0$ dengan $y(0)=1, y'(0)=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Jika syarat awal diberikan di titik $x_1 \neq x_0$, perlu ekspansi sekitar $x_1$ (Bab 10) atau hampiran sistem linear.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 13 (metode deret Taylor berurutan untuk masalah nilai awal).</p>
  <h4>Kesalahan umum</h4><p>Mengganti $a_1$ dengan $y'(x_0)$ saat ekspansi bukan di $x_0$ tetapi masih di $0$ tanpa translasi $t=x-x_0$.</p>
  </details>

  <details>
  <summary><h3>E. Rekonstruksi solusi umum pada interval simetris</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan hasil akhir solusi umum secara lengkap beserta pernyataan interval keberlakuannya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan jawaban akhir berbentuk $y(x) = c_1 y_1(x) + c_2 y_2(x)$ dengan minimal tiga suku tak nol tiap basis dan catatan domain konvergensi.</p>
  <h4>Poin bahasan</h4><p>Standar pelaporan jawaban blueprint; penggantian $a_0, a_1$ menjadi konstanta sebarang $c_1, c_2$; keharusan mencantumkan batas $|x - x_0| < \rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>Format keluaran lengkap: $y(x) = c_1(1 + \cdots) + c_2(x + \cdots), \quad |x - x_0| < \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan minimal tiga suku tak nol untuk masing-masing $y_1$ dan $y_2$, nyatakan rumus umum koefisien bila ada, dan tutup dengan batas interval konvergensi minimum [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+x^2)y'' + 2xy' - 2y = 0$ di $x_0=0$, tulis $y(x) = c_1 x + c_2(1 + x^2 - x^4/3 + x^6/5 - \cdots)$ dengan catatan valid setidaknya pada $|x| < 1$. Latihan: susun laporan akhir lengkap untuk $y'' + 2xy = 0$ di $x_0=0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung estimasi galat pemotongan numerik (materi Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar presentasi solusi pada Bab 7, Bab 8, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan deret solusi tanpa mencantumkan interval konvergensi minimum sehingga menyesatkan pemakai di luar cakram.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Solusi Deret untuk Persamaan Orde Dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan menyeluruh prosedur Bab 2 sampai Bab 6 pada lima keluarga persamaan linier orde dua berkoefisien polinomial. Setiap subbab menampilkan struktur rekursi yang berbeda hingga pengenalan kembali fungsi elementer.</p>

  <details>
  <summary><h3>A. Persamaan berkoefisien linear: $y'' - xy' = 0$</h3></summary>

  <p><strong>Catatan:</strong> Mengamati kemunculan satu solusi konstan dan satu solusi transenden terkait fungsi galat $\operatorname{erf}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' - xy' = 0$ dengan deret Maclaurin serta membandingkan hasilnya terhadap reduksi orde $v = y'$.</p>
  <h4>Poin bahasan</h4><p>Penurunan rekursi $a_{n+2} = \frac{n}{(n+2)(n+1)} a_n$; pemutusan instan rantai genap ($a_2=0$); hubungan $y_2$ dengan $\int_0^x e^{t^2/2} dt$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1(x) = 1$; $y_2(x) = x + \frac{x^3}{6} + \frac{x^5}{40} + \frac{x^7}{336} + \cdots = \sum_{k=0}^{\infty} \frac{x^{2k+1}}{(2k+1) 2^k k!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $y'' = \sum (m+2)(m+1)a_{m+2}x^m$ dan $-xy' = -\sum m a_m x^m$, lalu bagi untuk mendapat rekursi. Periksa kesamaan deret $y_2$ dengan integrasi suku demi suku $e^{t^2/2}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Koefisien $a_3 = 1/6$, $a_5 = 3/(5\cdot 4)\cdot(1/6) = 1/40$, $a_7 = 5/(7\cdot 6)\cdot(1/40) = 1/336$, identik dengan $\int_0^x (1 + t^2/2 + t^4/8 + t^6/48)dt$. Latihan: ulangi untuk $y'' + 2xy' = 0$ dan hubungkan dengan $\operatorname{erf}(x)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Sifat khusus fungsi galat statistika tidak dikaji lebih jauh di sini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan koneksi elegan antara deret daya dan metode reduksi orde Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan fakta bahwa $n=0$ memaksa $a_2 = 0$, sehingga memicu suku genap palsu.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan tipe Airy umum: $y'' + k x y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menguasai pola rekursi berlangkah tiga dengan variasi konstanta $k$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan deret solusi untuk $y'' + x y = 0$ dan $y'' - 2x y = 0$ serta melacak tanda bolak-balik pada pangkat $x^{3j}$.</p>
  <h4>Poin bahasan</h4><p>Rekursi $a_{n+3} = -k \frac{a_n}{(n+3)(n+2)}$; koefisien $a_2 = 0$; struktur pangkat $3j$ dan $3j+1$; perilaku osilasi untuk $kx > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1 = 1 - \frac{k x^3}{6} + \frac{k^2 x^6}{180} - \cdots$; $y_2 = x - \frac{k x^4}{12} + \frac{k^2 x^7}{504} - \cdots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis persamaan luar $2a_2 = 0$ terlebih dahulu. Hitung hingga $j=3$ sambil mempertahankan faktor $k^j$ secara simbolik agar mudah diverifikasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $k=1$ ($y''+xy=0$), $y_1 = 1 - x^3/6 + x^6/180 - x^9/12960 + \cdots$ dan $y_2 = x - x^4/12 + x^7/504 - x^{10}/45360 + \cdots$. Latihan: verifikasi koefisien $x^9$ dan $x^{10}$ untuk $y'' + 3xy = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fungsi standar $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$ dikhususkan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk analisis mendalam Airy di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus ketika menguadratkan $-k$ pada suku $j=2$ sehingga seluruh suku bertanda negatif.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan berkoefisien kuadrat: $y'' + x^2 y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rekursi berlangkah empat dan mengendalikan celah pangkat yang lebar.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan basis solusi $y_1(x)$ dan $y_2(x)$ untuk $y'' + x^2 y = 0$ hingga tiga suku tak nol masing-masing.</p>
  <h4>Poin bahasan</h4><p>Rekursi $a_{n+4} = -\frac{a_n}{(n+4)(n+3)}$ untuk $n \ge 0$; penghilangan $a_2 = a_3 = 0$; pola penyebut $(4j)(4j-1)\cdots$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1(x) = 1 - \frac{x^4}{12} + \frac{x^8}{672} - \cdots$; $y_2(x) = x - \frac{x^5}{20} + \frac{x^9}{1440} - \cdots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan batas bawah indeks pada $x^2 y = \sum_{m=2}^\infty a_{m-2} x^m$ memicu dua persamaan luar sekaligus ($m=0$ dan $m=1$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji: turunan kedua $y_1$ menghasilkan $-x^2 + \frac{56}{672} x^6 = -x^2 + \frac{1}{12} x^6$, tepat meniadakan $x^2 y_1 = x^2 - \frac{1}{12} x^6 + \cdots$. Latihan: susun $y_1, y_2$ untuk $y'' - x^2 y = 0$ hingga $x^9$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan solusi ini dengan fungsi Bessel ordo $1/4$ (yang menjadi ranah Buku 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kanonik langkah empat bagi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan penyebut $a_8$ sebagai $(8)(7)\cdot 12 = 672$ menjadi $(6)(5)\cdot 12$ akibat tertukar dengan langkah tiga.</p>
  </details>

  <details>
  <summary><h3>D. Persamaan berkoefisien rasional: $(1+x^2)y'' + xy' - y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menangani koefisien utama $(1+x^2)$ yang memunculkan singularitas kompleks $\pm i$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rekursi dari $(1+x^2)y'' + xy' - y = 0$, menemukan solusi eksak $y_2(x) = x$, dan menyatakan domain $|x|<1$.</p>
  <h4>Poin bahasan</h4><p>Distribusi $y'' + x^2 y'' + xy' - y = 0$; penyederhanaan faktor $[m(m-1)+m-1] = m^2-1$; pengenalan kembali $\sqrt{1+x^2}$ sebagai $y_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi $a_{m+2} = -\frac{m^2-1}{(m+2)(m+1)} a_m = -\frac{m-1}{m+2} a_m$ untuk $m \ge 0$; akar $m=1$ menghentikan $y_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan polinomial indeks dalam kurung siku sebelum membagi dengan $(m+2)(m+1)$; faktor $(m+1)$ saling mencoret [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(1,0)$: $a_2 = 1/2$, $a_4 = -1/8$, $a_6 = 1/16$, yakni deret binomial $\sqrt{1+x^2}$! Dari $(0,1)$: $a_3 = 0$, sehingga $y_2(x) = x$. Latihan: selesaikan $(1-x^2)y'' - xy' + y = 0$ dan kenali $\sqrt{1-x^2}$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Evaluasi deret di luar $|x|<1$ tidak berlaku meskipun $x$ real karena singularitas kompleks berada di $\pm i$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung dengan Bab 9 (radius konvergensi dari singularitas kompleks).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pencoretan $(m+1)$ sehingga ekspresi rekursi tetap rumit dan rawan salah hitung.</p>
  </details>

  <details>
  <summary><h3>E. Rekognisi bentuk tertutup elementer dari deret hasil</h3></summary>

  <p><strong>Catatan:</strong> Melatih kepekaan mengidentifikasi fungsi dasar seperti $(1-x)^{-1}$, $\arctan x$, $e^{ax}$, dan $\sqrt{1\pm x^2}$ di balik deret.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan koefisien hasil rekursi terhadap daftar baku deret Maclaurin elementer dan mengonfirmasi dengan substitusi balik.</p>
  <h4>Poin bahasan</h4><p>Tabel deret Maclaurin elementer utama; uji rasio suku berurutan; verifikasi derivasi langsung kandidat fungsi tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret kunci: $(1+x)^\alpha$, $e^{ax}$, $\sin(ax)$, $\cos(ax)$, $\arctan x = \sum (-1)^k x^{2k+1}/(2k+1)$, $\ln(1+x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika koefisien hanya mengandung pangkat tunggal dari $n$ atau faktorial sederhana, bandingkan lima suku pertama dengan tabel baku Maclaurin lalu buktikan kebenarannya di ODE [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+x^2)y'' + 2xy' = 0$, rekursi memberi $a_{n+2} = -\frac{n}{n+2} a_n$: $y_1 = 1$ dan $y_2 = x - x^3/3 + x^5/5 - x^7/7 + \cdots = \arctan x$ untuk $|x|<1$. Latihan: identifikasi bentuk tertutup $y_1, y_2$ dari $(1-x^2)y'' - 2xy' = 0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Sebagian besar persamaan berkoefisien variabel tidak memiliki bentuk tertutup; jangan memaksakan identifikasi bila tak cocok.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 7 sebelum naik tingkat ke orde tinggi pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menebak bentuk tertutup hanya dari dua suku awal padahal dua fungsi berbeda dapat berimpit hingga $x^2$ atau $x^3$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Solusi Deret untuk Persamaan Linier Orde Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas metode deret daya sekitar titik biasa dari orde dua ke persamaan linier orde tiga dan orde-$n$, dengan fokus pada isolasi tiga atau lebih konstanta awal, kelas indeks modulo, dan Wronskian berukuran $3\times 3$.</p>

  <details>
  <summary><h3>A. Bentuk normal dan definisi titik biasa untuk ODE orde-$n$</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi kriteria keanalitikan ke seluruh koefisien $p_0, \ldots, p_{n-1}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalkan ODE orde tinggi menjadi $y^{(n)} + \sum_{j=0}^{n-1} p_j(x) y^{(j)} = 0$ dan memastikan keanalitikan seluruh $p_j$ di $x_0$.</p>
  <h4>Poin bahasan</h4><p>Syarat semua $p_j$ ($j=0,\ldots,n-1$) analitik sekaligus; efek satu saja koefisien singular yang langsung menggugurkan status titik biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik biasa $x_0$ orde-$n$: $p_0, p_1, \ldots, p_{n-1}$ semuanya analitik pada $|z-x_0|<\delta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi semua suku dengan $P_n(x)$, sederhanakan masing-masing pecahan, lalu cari irisan domain analitik dari ke-$n$ fungsi koefisien tersebut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x^2+1)y''' + x y'' - 2y' + \frac{1}{x-3} y = 0$, $x_0=0$ adalah titik biasa dengan batas jarak $\min(|\pm i|, |3|) = 1$. Latihan: tentukan himpunan titik biasa dari $x y''' + (x-1)y'' + y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode Frobenius orde tinggi (ranah lanjutan di luar cakupan buku ini).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 untuk kebutuhan seluruh Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa keanalitikan koefisien $p_0$ dan mengabaikan singularitas yang tersembunyi di koefisien $p_1$ atau $p_2$.</p>
  </details>

  <details>
  <summary><h3>B. Penyelesaian persamaan orde tiga $y''' - xy = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rekursi langkah empat untuk membentuk tiga basis solusi bebas linier.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tiga solusi deret $y_1, y_2, y_3$ dengan syarat awal kanonik di $x_0 = 0$ dan memverifikasi $a_3 = 0$.</p>
  <h4>Poin bahasan</h4><p>Turunan ketiga $y''' = \sum_{m=0}^{\infty} (m+3)(m+2)(m+1) a_{m+3} x^m$; persamaan luar $6a_3 = 0$; tiga kelas indeks $n \equiv 0, 1, 2 \pmod 4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi: $a_{m+3} = \frac{a_{m-1}}{(m+3)(m+2)(m+1)}$ untuk $m \ge 1$, dengan $a_3 = 0$ dan $a_0, a_1, a_2$ bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $y'''$ dengan batas bawah $n=3$, geser $m=n-3$, lalu selaraskan dengan $xy = \sum_{m=1}^{\infty} a_{m-1} x^m$. Pisahkan $m=0$ ($a_3=0$) lalu bangun tiga rantai terpisah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga basis: $y_1 = 1 + x^4/24 + x^8/8064 + \cdots$; $y_2 = x + x^5/60 + \cdots$; $y_3 = x^2/2 + x^6/240 + \cdots$ (dengan pilihan $a_2 = 1/2$ agar $y_3''(0)=1$). Latihan: hitung suku berikutnya untuk $y_1, y_2, y_3$ dari $y''' + x^2 y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Nilai awal untuk $y_3$ memakai $y_3''(0) = 2a_2 = 1 \implies a_2 = 1/2$ untuk memperoleh matriks identitas pada Wronskian.</p>
  <h4>Keterkaitan</h4><p>Memperluas langsung konsep Airy orde dua menjadi orde tiga.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $a_2 = 1$ sambil mengira $y_3''(0) = 1$, sehingga determinan Wronskian menjadi $2$ bukannya $1$.</p>
  </details>

  <details>
  <summary><h3>C. Isolasi parameter awal dan normalisasi basis kanonik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun $n$ basis standar sedemikian rupa sehingga $y_j^{(i-1)}(x_0) = \delta_{ij}$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai awal $(a_0, a_1, \ldots, a_{n-1})$ yang tepat agar matriks keadaan awal di $x_0$ berbentuk matriks identitas $I_n$.</p>
  <h4>Poin bahasan</h4><p>Delta Kronecker $\delta_{ij}$; hubungan $a_k = y^{(k)}(x_0)/k!$; penskalaan $a_k = 1/k!$ untuk basis ke-$(k+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $k = 0, 1, \ldots, n-1$: basis $y_{k+1}$ memilih $a_k = 1/k!$ dan seluruh $a_j = 0$ bagi $j \neq k$ ($0 \le j < n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $1/k!$ terlebih dahulu sebelum menjalankan rekursi: $a_0 = 1$, $a_1 = 1$, $a_2 = 1/2$, $a_3 = 1/6$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada masalah nilai awal orde tiga dengan $y(0)=2, y'(0)=-1, y''(0)=4$, solusi langsung berbentuk $2y_1 - y_2 + 4y_3$, atau set $(a_0, a_1, a_2) = (2, -1, 2)$. Latihan: nyatakan solusi umum $y^{(4)} - xy = 0$ dalam empat basis kanonik $y_1, \ldots, y_4$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Bila pengguna hanya meminta basis tak ternormalisasi, $a_k=1$ boleh dipakai asalkan dicatat jelas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Subbab 8D (Wronskian $3\times 3$).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian faktorial $1/k!$ ketika menghubungkan $y''(0)$ dengan $a_2$ atau $y'''(0)$ dengan $a_3$.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Wronskian $3\times 3$ di titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kebebasan linier ketiga basis solusi ODE orde tiga menggunakan rumus Abel orde tinggi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $W(y_1, y_2, y_3)(x_0)$ dan mengekspresikan $W(x)$ melalui eksponensial integral koefisien $p_2(x)$.</p>
  <h4>Poin bahasan</h4><p>Determinan Wronskian $3\times 3$; rumus Abel $W(x) = W(x_0)\exp(-\int_{x_0}^x p_{n-1}(t)dt)$; peran $p_{n-1}$ (bukan $p_0$ atau $p_1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$W(y_1, y_2, y_3)(x_0) = \det \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} = 1$; $W(x) = \exp\left(-\int_{x_0}^x p_2(t)dt\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi koefisien turunan kedua $p_2(x)$ setelah persamaan dinormalisasi, integrasikan terhadap $x$, lalu terapkan rumus Abel [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y''' - xy = 0$, $p_2(x)=0 \implies W(x) = 1$. Pada $y''' + x^2 y'' - y = 0$, $p_2(x) = x^2 \implies W(x) = e^{-x^3/3} \neq 0$ untuk semua $x \in \mathbb{R}$. Latihan: hitung $W(x)$ untuk $(1-x^2)y''' - 2xy'' + y = 0$ di $x_0=0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kebebasan linier basis lokal pada interval konvergensi.</p>
  <h4>Keterkaitan</h4><p>Menggenapkan metode uji Wronskian Bab 6 ke orde tiga dan lebih tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koefisien $p_0(x)$ atau $p_1(x)$ ke dalam integral rumus Abel alih-alih $p_{n-1}(x)$.</p>
  </details>

  <details>
  <summary><h3>E. Skema umum rekursi untuk persamaan orde-$n$ berkoefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan resep ringkas bagi sembarang orde $n \ge 3$ tanpa menulis kasus terpisah satu per satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang langkah penyelarasan indeks dan isolasi koefisien $a_{m+n}$ pada persamaan $y^{(n)} + \sum p_j(x) y^{(j)} = 0$.</p>
  <h4>Poin bahasan</h4><p>Notasi faktorial turun $n$-faktor $(m+n)_n = \frac{(m+n)!}{m!}$; pemisahan $s$ persamaan awal di luar sigma; pengecekan jumlah parameter bebas tepat $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y^{(n)}(x) = \sum_{m=0}^{\infty} \frac{(m+n)!}{m!} a_{m+n} x^m$; isolasi $a_{m+n}$ membagi oleh $\frac{(m+n)!}{m!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan simbol Pochhammer/faktorial turun untuk meringkas perkalian $(m+n)(m+n-1)\cdots(m+1)$ sehingga risiko salah salin indeks menurun tajam [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y^{(4)} + x y' - 2y = 0$, peroleh $\sum_{m=0}^\infty \frac{(m+4)!}{m!} a_{m+4} x^m + \sum_{m=0}^\infty (m-2) a_m x^m = 0$, sehingga $a_{m+4} = -\frac{m-2}{(m+4)(m+3)(m+2)(m+1)} a_m$ bagi semua $m\ge 0$. Latihan: turunkan rekursi umum untuk $y^{(4)} - x^2 y'' + y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Konvergensi tetap tunduk pada jarak ke singularitas kompleks terdekat seperti Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup segmen konstruksi deret sebelum Bab 9 (teori konvergensi).</p>
  <h4>Kesalahan umum</h4><p>Menulis batas bawah turunan ke-$n$ sebagai $m=n$ padahal setelah pergeseran $m=k-n$ batas bawahnya selalu $m=0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Teorema Eksistensi dan Batas Bawah Radius Konvergensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan jaminan matematis bahwa solusi deret sekitar titik biasa benar-benar konvergen pada suatu cakram tertentu melalui Teorema Fuchs. Pembahasan memfokuskan perhitungan jarak Euclidean ke singularitas kompleks terdekat tanpa menurunkan ulang uji rasio umum dari Calculus.</p>

  <details>
  <summary><h3>A. Pernyataan Teorema Eksistensi Fuchs untuk titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Menjamin keberadaan, ketunggalan, dan jari-jari konvergensi minimum solusi deret tanpa harus menghitung koefisien satu per satu.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Fuchs pada $y'' + p(x)y' + q(x)y = 0$ untuk menetapkan batas bawah radius konvergensi $\rho$ dari setiap basis solusi.</p>
  <h4>Poin bahasan</h4><p>Cakram analitikan $p(z)$ dan $q(z)$; pernyataan ketunggalan solusi untuk $y(x_0)=a_0, y'(x_0)=a_1$; arti kalimat 'paling sedikit sebesar $\rho$'.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $p, q$ analitik pada $|z - x_0| < \rho$, maka solusi $y(x) = \sum_{n=0}^\infty a_n (x-x_0)^n$ eksis unik dan memiliki jari-jari konvergensi $R \ge \rho$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jari-jari konvergensi $R_p$ dari $p$ dan $R_q$ dari $q$ di sekitar $x_0$, lalu ambil nilai minimum $\rho = \min(R_p, R_q)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x^2 - 2x + 5)y'' + xy' - y = 0$ di $x_0=0$, akar penyebut ialah $z = 1 \pm 2i$ dengan modulus $|1 \pm 2i| = \sqrt{1^2+2^2} = \sqrt{5}$; maka $R \ge \sqrt{5}$ dijamin. Latihan: tentukan batas bawah $\rho$ di $x_0 = 2$ untuk persamaan yang sama ($\rho = 2$) [S1].</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap memakai metode mayoran Cauchy dirujuk ke literatur analisis lanjutan [S3].</p>
  <h4>Keterkaitan</h4><p>Merujuk konsep cakram konvergensi dari Calculus Buku 30 dan dipakai pada Bab 10, 16, 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\rho$ selalu merupakan radius konvergensi eksak padahal pada kasus tertentu $R$ dapat lebih besar dari $\rho$.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan jarak Euclidean di bidang kompleks $\mathbb{C}$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak antara titik pusat real $x_0$ dan seluruh titik singular kompleks $z_k = \alpha_k + i\beta_k$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus modulus kompleks untuk menemukan jarak minimum $\rho = \min_k |z_k - x_0|$ dari sekumpulan akar penyebut.</p>
  <h4>Poin bahasan</h4><p>Representasi titik real $(x_0, 0)$ dan akar kompleks $(\alpha_k, \beta_k)$ di bidang Argand; rumus Pythagoras; pembandingan beberapa kandidat singularitas.</p>
  <h4>Definisi &amp; notasi</h4><p>$d(x_0, z_k) = |z_k - x_0| = \sqrt{(x_0 - \alpha_k)^2 + \beta_k^2}$; $\rho = \min_k d(x_0, z_k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan penyebut $P(z)$ seluruhnya atas $\mathbb{C}$, plot secara sketsa pada bidang Argand bersama $x_0$, lalu hitung seluruh jarak dan ambil yang terkecil [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P(z) = (z-3)(z^2 + 4)$, singularitasnya di $3, 2i, -2i$. Di pusat $x_0 = 0$: jarak ke $3$ adalah $3$, jarak ke $\pm 2i$ adalah $2$, sehingga $\rho = 2$. Di pusat $x_0 = 1$: jarak ke $3$ adalah $2$, jarak ke $\pm 2i$ adalah $\sqrt{1^2+2^2}=\sqrt{5} \approx 2{,}236$, sehingga $\rho = 2$. Latihan: hitung $\rho$ di $x_0 = -1$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila $p, q$ rasional; bila memuat fungsi seperti $\sec x$ atau $\ln(1+x)$, gunakan kutub atau titik cabang terdekat.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan Subbab 9C dan Bab 10 (pergeseran pusat $x_0$).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan akar imajiner $z = \pm 2i$ ketika menghitung $\rho$ karena menganggap variabel $x$ hanya real.</p>
  </details>

  <details>
  <summary><h3>C. Singularitas non-polinomial: kutub dan titik cabang</h3></summary>

  <p><strong>Catatan:</strong> Memperluas penentuan $\rho$ ke koefisien transenden seperti $\tan x$, $\sec x$, $1/(e^x-1)$, atau $\ln(1-x)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik singular terdekat dari fungsi koefisien transenden di bidang kompleks untuk menetapkan batas $\rho$.</p>
  <h4>Poin bahasan</h4><p>Kutub $\tan z$ dan $\sec z$ di $z = \pm \pi/2, \pm 3\pi/2, \ldots$; kutub $1/(e^z-1)$ di $z = 2k\pi i$; titik cabang $\ln(1-z)$ di $z=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $p(x) = \tan x$ di $x_0=0$: $R_p = \pi/2$; untuk $q(x) = \frac{1}{e^x - 1}$ di $x_0=1$: jarak ke $0$ adalah $1$ sedangkan ke $\pm 2\pi i$ adalah $\sqrt{1+4\pi^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa domain kompleks setiap fungsi transenden pada $p(z)$ dan $q(z)$, kemudian ambil jarak minimum ke titik singular terdekat [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + (\sec x) y' + (x^2+1)^{-1} y = 0$ di $x_0=0$, $\sec z$ gagal analitik di $\pm \pi/2 \approx \pm 1{,}571$ dan $(z^2+1)^{-1}$ di $\pm i$ (jarak $1$), sehingga $\rho = \min(\pi/2, 1) = 1$. Latihan: cari $\rho$ di $x_0=0$ untuk $y'' + (\tan x) y = 0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Perhitungan residu dan klasifikasi kutub orde tinggi tidak diulas di sini.</p>
  <h4>Keterkaitan</h4><p>Membantu penetapan batas domain pada Bab 13 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $e^x - 1 = 0$ hanya memiliki akar $x = 0$ tanpa menghitung akar kompleks $z = 2k\pi i$.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan batas bawah teoretis $\rho$ dengan radius eksak $R$</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan solusi deret dapat konvergen lebih jauh dari jarak ke singularitas terdekat.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencontohkan kasus di mana sebuah basis solusi bernilai polinomial ($R = \infty$) atau analitik melampaui titik singular ODE.</p>
  <h4>Poin bahasan</h4><p>Batas bawah $R \ge \rho$ (bukan selalu kesamaan); contoh solusi polinomial di Legendre atau $(1+x^2)y''+xy'-y=0$ dengan $y_2(x) = x$; konvergensi $y_1$ tetap terbatasi di $\rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan baku: $R(y_1) \ge \rho$ dan $R(y_2) \ge \rho$; dimungkinkan $R(y_2) = \infty$ sementara $R(y_1) = \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Teorema Fuchs untuk jaminan cepat $R \ge \rho$, dan uji rasio pada koefisien eksplisit hanya jika ingin mengetahui apakah $R$ sungguh melebihi $\rho$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+x^2)y'' + xy' - y = 0$ di $x_0=0$, $\rho = 1$. Basis $y_2(x) = x$ memiliki $R = \infty$, sedangkan $y_1(x) = \sqrt{1+x^2}$ memiliki radius eksak tepat $R = 1 = \rho$. Latihan: selidiki radius eksak kedua basis $(1-x^2)y'' - 2xy' + 2y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Analisis titik ujung $x = x_0 \pm R$ memerlukan uji deret khusus (Calculus Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan akurasi pada Bab 16 dan keterbatasan lokal pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan secara kaku bahwa setiap solusi ODE di sekitar $x_0$ pasti divergen tepat di $|x - x_0| = \rho$.</p>
  </details>

  <details>
  <summary><h3>E. Kasus koefisien seluruh (entire) dengan jaminan $R = \infty$</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan kasus istimewa ketika $p(z)$ dan $q(z)$ tidak memiliki singularitas di seluruh bidang kompleks.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa seluruh solusi ODE berkoefisien polinomial penuh (dengan $P(x)=1$) merupakan fungsi seluruh yang konvergen untuk setiap $x \in \mathbb{R}$.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi entire ($p, q$ analitik pada semua $z \in \mathbb{C}$); contoh Airy, Hermite, dan $y'' + x^2 y = 0$; kontras konvergensi teoretis versus kestabilan numerik pada $|x|$ besar.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(x) = c \neq 0$ konstan dan $Q, R$ polinomial/entire $\implies \rho = \infty \implies R = \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila tidak ada penyebut yang dapat bernilai nol di $\mathbb{C}$ dan seluruh fungsi koefisien bersifat seluruh ($e^z, \sin z, \cos z$, polinomial), catat langsung radius konvergensi $R = \infty$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan Airy $y'' - xy = 0$, seluruh solusi $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$ bersifat entire sehingga deret Maclaurinnya konvergen di seluruh garis real, walau pada $x=10$ suku tengahnya membesar drastis sebelum mengecil. Latihan: identifikasi mana di antara empat ODE berikut yang dijamin memiliki $R = \infty$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Permasalahan kestabilan numerik pada $|x|$ besar akan dibedah tuntas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 9 sekaligus landasan untuk kasus Airy Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konvergensi matematis $R = \infty$ dengan efisiensi komputasi tinggi untuk nilai $|x|$ yang sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Ekspansi Deret Sekitar Titik Biasa Bukan Nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi translasi variabel $t = x - x_0$ agar persamaan diferensial dapat diselesaikan di sekitar sembarang titik biasa $x_0 \neq 0$, termasuk teknik penulisan ulang koefisien polinomial melalui skema Horner dan pemulihan kembali ke variabel asal $x$.</p>

  <details>
  <summary><h3>A. Substitusi translasi $t = x - x_0$ dan invariansi turunan</h3></summary>

  <p><strong>Catatan:</strong> Memindahkan pusat ekspansi dari $x_0 \neq 0$ ke $t = 0$ agar seluruh teknik Bab 3 sampai 6 dapat langsung dipakai.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan $P(x)y'' + Q(x)y' + R(x)y = 0$ menjadi bentuk dalam variabel $t$ dengan $Y(t) = y(t + x_0)$.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai $dt/dx = 1$; invariansi $dy/dx = dY/dt$ dan $d^2y/dx^2 = d^2Y/dt^2$; penggantian seluruh $x$ menjadi $t + x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $t = x - x_0$ dan $Y(t) = y(x_0 + t)$: $P(x_0+t)Y''(t) + Q(x_0+t)Y'(t) + R(x_0+t)Y(t) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap kemunculan $x$ dengan $(t + x_0)$, pertahankan operator turunan tanpa faktor skala tambahan, lalu verifikasi bahwa $P(x_0) \neq 0$ di titik $t = 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + x y = 0$ di pusat $x_0 = 1$, substitusi $x = t + 1$ menghasilkan $Y'' + (1 + t)Y = 0$, sehingga nilai awal $y(1), y'(1)$ langsung menjadi $Y(0), Y'(0)$. Latihan: translasikan $y'' + (x-2)y' + x^2 y = 0$ ke pusat $x_0 = 2$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk translasi linier murni $t = x - x_0$, bukan penskalaan $t = ax$.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ulang seluruh kerangka Bab 3 sampai 6 setelah translasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti $x$ di dalam koefisien $Q(x)$ atau $R(x)$ menjadi $t + x_0$, sehingga mencampurkan variabel $x$ dan $t$ dalam satu ODE.</p>
  </details>

  <details>
  <summary><h3>B. Penulisan ulang koefisien polinomial lewat ekspansi Horner</h3></summary>

  <p><strong>Catatan:</strong> Mengubah polinomial dalam $x$ menjadi polinomial dalam $(x - x_0)$ secara cepat dan bebas salah tanda.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembagian sintetis Horner berulang di $x_0$ untuk memperoleh koefisien $b_k$ dari $P(x) = \sum b_k (x-x_0)^k$.</p>
  <h4>Poin bahasan</h4><p>Algoritma pembagian sintetis Horner berulang; sisa pembagian sebagai koefisien Taylor $P^{(k)}(x_0)/k!$; efisiensi untuk polinomial derajat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(x) = c_0 + c_1(x-x_0) + c_2(x-x_0)^2 + \cdots$, dengan $c_k = \frac{P^{(k)}(x_0)}{k!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi berulang koefisien $P(x)$ dengan $x_0$ menggunakan tabel sintetis; daftar sisa dari bawah ke atas adalah koefisien pangkat tertinggi ke terendah dalam $t = x - x_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P(x) = x^2 - 4$ di $x_0 = 1$: $P(1) = -3$, $P'(1) = 2$, $P''(1)/2 = 1$, sehingga $P(x) = -3 + 2t + t^2$. Cek: $(1+t)^2 - 4 = -3 + 2t + t^2$. Latihan: uraikan $x^3 - 2x + 5$ dalam pangkat $(x - 2)$ memakai skema Horner [S2].</p>
  <h4>Batas Cakupan</h4><p>Untuk koefisien non-polinomial seperti $\sin x$, gunakan ekspansi Taylor baku di $x_0$.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan pra-pemrosesan pada Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan sisa pembagian sintetis sehingga konstanta tertukar dengan koefisien pangkat tertinggi.</p>
  </details>

  <details>
  <summary><h3>C. Studi contoh lengkap: $(x^2 - 4)y'' + y = 0$ di $x_0 = 1$</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan siklus penuh mulai dari translasi, rekursi tiga-suku, hingga dua basis lokal di sekitar $x_0 = 1$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rekursi koefisien untuk $(-3 + 2t + t^2)Y'' + Y = 0$ dan membangun basis $y_1, y_2$ hingga $t^4$.</p>
  <h4>Poin bahasan</h4><p>Singularitas real di $x = \pm 2$; jarak ke $x_0=1$ ialah $\min(|2-1|, |-2-1|) = 1$; penentuan syarat awal $Y(0), Y'(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $-3(m+2)(m+1)a_{m+2} + 2(m+1)m a_{m+1} + [m(m-1)+1]a_m = 0$, isolasi $a_{m+2}$ dengan membagi $3(m+2)(m+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis setiap suku hasil distribusi $-3Y'' + 2tY'' + t^2Y'' + Y = 0$ dalam satu tabel pangkat $t^m$, jalankan dua kali untuk $(1,0)$ dan $(0,1)$, lalu kembalikan $t = x - 1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(1,0)$: $a_2 = 1/6$, $a_3 = (2\cdot 2 \cdot (1/6) + 0)/(3\cdot 6) = 1/27$, sehingga $y_1 = 1 + (x-1)^2/6 + (x-1)^3/27 + \cdots$ valid pada $|x-1|<1$. Latihan: hitung $a_2, a_3, a_4$ untuk basis $(0,1)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung jumlah eksak tak hingga; fokus pada empat suku pertama terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh operasional langsung untuk Subbab 10D dan 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil radius konvergensi $2$ (jarak ke $0$) alih-alih $1$ (jarak ke titik singular terdekat $x = 2$).</p>
  </details>

  <details>
  <summary><h3>D. Konversi balik variabel dan penyelarasan interval konvergensi</h3></summary>

  <p><strong>Catatan:</strong> Mengembalikan deret dari variabel bantu $t$ ke bentuk akhir dalam $(x - x_0)$ beserta batas domain eksplisit.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan interval konvergensi dalam bentuk pertidaksamaan mutlak $|x - x_0| < \rho$ dan interval terbuka $(x_0 - \rho, x_0 + \rho)$.</p>
  <h4>Poin bahasan</h4><p>Substitusi balik $t \to x - x_0$; sifat simetri interval konvergensi terhadap $x_0$; pengecekan titik singular yang jatuh tepat di ujung batas.</p>
  <h4>Definisi &amp; notasi</h4><p>$|t| < \rho \iff |x - x_0| < \rho \iff x \in (x_0 - \rho, x_0 + \rho)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan kembali $(x - x_0)$ untuk mengganti setiap $t$, lalu tulis batas kiri $x_0 - \rho$ dan batas kanan $x_0 + \rho$ secara eksplisit [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab 10C ($x_0=1, \rho=1$), interval konvergensi minimum adalah $(0, 2)$; titik $x=2$ merupakan ujung kanan tepat di singularitas. Latihan: tuliskan interval terbuka konvergensi untuk $y'' + (x^2-9)^{-1} y = 0$ di pusat $x_0 = 1$ dan $x_0 = -2$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pengujian konvergensi titik ujung kiri yang tidak singular ($x=0$) memerlukan metode tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Subbab 10E (pemilihan pusat terbaik).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas konvergensi sebagai $|x| < \rho$ setelah translasi padahal pusatnya sudah berpindah ke $x_0 \neq 0$.</p>
  </details>

  <details>
  <summary><h3>E. Strategi memilih pusat ekspansi $x_0$ yang optimal</h3></summary>

  <p><strong>Catatan:</strong> Memilih titik biasa $x_0$ yang memaksimalkan jarak ke singularitas atau mendekatkan ke titik evaluasi target.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua pilihan pusat $x_0$ untuk mengevaluasi solusi di suatu titik $x_{\text{uji}}$ berdasarkan rasio $|x_{\text{uji}} - x_0|/\rho$.</p>
  <h4>Poin bahasan</h4><p>Rasio konvergensi lokal $r = |x_{\text{uji}} - x_0|/\rho$; trade-off antara kesederhanaan aljabar di $x_0=0$ dan kecepatan konvergensi di dekat $x_{\text{uji}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih $x_0$ sedemikian sehingga $r = \frac{|x_{\text{uji}} - x_0|}{\rho(x_0)}$ sekecil mungkin dan masih berupa titik biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila syarat awal diberikan di $x_1$, utamakan $x_0 = x_1$. Jika bebas memilih dan titik target jauh dari nol, geser $x_0$ lebih dekat ke target selama tidak mendekati kutub [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x^2+4)y'' + y = 0$, di $x_0=0$ diperoleh $\rho=2$; untuk mengevaluasi di $x=1{,}8$, rasio $r=0{,}9$ sangat lambat. Jika digeser ke $x_0=1$, $\rho = \sqrt{5} \approx 2{,}236$ dan rasio turun drastis menjadi $0{,}8/2{,}236 \approx 0{,}358$. Latihan: bandingkan rasio konvergensi untuk target $x=0{,}9$ pada $(1-x^2)y''+y=0$ bila pusatnya $0$ vs $0{,}5$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu pusat lokal; penyambungan banyak pusat dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar analisis galat sensitivitas rasio pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan ekspansi di $x_0=0$ untuk nilai target yang sudah sangat dekat atau melewati batas $\rho(0)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik Iterasi dan Reduksi Indeks pada Rekursi Dua Suku</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik mengubah relasi rekursi dua-suku menjadi rumus tertutup koefisien $a_k$ menggunakan faktorial ganda, simbol Pochhammer, serta pembuktian induksi matematika agar pola deret dapat dinyatakan dalam notasi sigma yang kompak.</p>

  <details>
  <summary><h3>A. Pola produk dan notasi faktorial ganda $(2k)!!$ serta $(2k+1)!!$</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan hasil kali faktor berjarak dua pada penyebut maupun pembilang rekursi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas $(2k)!! = 2^k k!$ dan $(2k+1)!! = \frac{(2k+1)!}{2^k k!}$ untuk memadatkan koefisien berulang.</p>
  <h4>Poin bahasan</h4><p>Definisi faktorial ganda untuk indeks genap dan ganjil; nilai konvensi $0!! = 1$ dan $(-1)!! = 1$; konversi timbal balik ke faktorial biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>$(2k)!! = 2\cdot 4\cdots(2k) = 2^k k!$; $(2k+1)!! = 1\cdot 3\cdots(2k+1) = \frac{(2k+1)!}{2^k k!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis empat iterasi rekursi tanpa mengalikan angkanya terlebih dahulu. Pisahkan faktor ganjil dan genap, lalu nyatakan memakai faktorial ganda [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a_{n+2} = -\frac{a_n}{n+2}$, iterasi genap memberi $a_{2k} = (-1)^k \frac{a_0}{2\cdot 4\cdots(2k)} = (-1)^k \frac{a_0}{2^k k!}$ (yakni $e^{-x^2/2}$). Iterasi ganjil memberi $a_{2k+1} = (-1)^k \frac{a_1}{(2k+1)!!}$. Latihan: nyatakan $a_{2k}$ dan $a_{2k+1}$ untuk $a_{n+2} = \frac{a_n}{n+1}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya berguna untuk rekursi dua-suku dengan faktor linear tunggal per langkah.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan penulisan sigma tertutup dari Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan angka pembilang dan penyebut terlalu dini sehingga pola produk $(2)(4)(6)\cdots$ tidak lagi terlihat.</p>
  </details>

  <details>
  <summary><h3>B. Simbol Pochhammer dan produk naik untuk langkah $s$</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi pemadatan produk koefisien ketika langkah rekursi bernilai $s = 3$ atau $s = 4$ seperti Airy.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan koefisien $a_{sj}$ dan $a_{sj+1}$ memakai hasil kali $\prod_{r=1}^{j}$ yang rapi.</p>
  <h4>Poin bahasan</h4><p>Pola produk langkah tiga: $2\cdot 5\cdot 8\cdots(3j-1)$ dan $3\cdot 6\cdot 9\cdots(3j) = 3^j j!$; ekspresi tertutup menggunakan notasi $\prod$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Airy $a_{n+3} = \frac{a_n}{(n+3)(n+2)}$: $a_{3j} = \frac{a_0}{\prod_{r=1}^j (3r)(3r-1)}$ dan $a_{3j+1} = \frac{a_1}{\prod_{r=1}^j (3r+1)(3r)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan dua faktor pada tiap langkah $r$ dari $1$ sampai $j$ untuk menjaga keterbacaan rumus dan mempermudah uji rasio [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $j=3$ pada Airy: $\prod_{r=1}^3 (3r)(3r-1) = (3\cdot 2)(6\cdot 5)(9\cdot 8) = 6\cdot 30\cdot 72 = 12960$, sehingga $a_9 = a_0/12960$. Latihan: susun rumus produk $\prod$ bagi $a_{4j}$ dan $a_{4j+1}$ pada $y'' + x^2 y = 0$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Kaitan produk naik dengan fungsi Gamma $\Gamma(z)$ dibahas terbatas pada konstanta Airy di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai kembali pada penurunan eksplisit $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$ di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengubah indeks akhir produk dari $3j-1$ menjadi $3j-2$ sehingga gagal mencocokkan nilai uji $j=1$.</p>
  </details>

  <details>
  <summary><h3>C. Pencoretan teleskopik pada faktor pembilang dan penyebut</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi pengurangan faktor antar-langkah iterasi yang menyederhanakan koefisien menjadi pecahan sederhana.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun faktor pembilang dan penyebut secara paralel agar faktor sama pada langkah $k$ dan $k+1$ dapat dicoret.</p>
  <h4>Poin bahasan</h4><p>Struktur teleskopik $\frac{n-1}{n+1}$; penyederhanaan menjadi $\frac{c}{2k+1}$; verifikasi langsung dari tiga nilai awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $a_{2k} = a_0 \prod_{r=0}^{k-1} \frac{2r-1}{2r+1}$, maka faktor $1, 3, 5, \ldots, 2k-3$ saling mencoret menyisakan $\frac{-1}{2k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biarkan faktor berderajat linear tetap terurai dalam satu deretan pecahan. Tandai pasangan identik yang bersilangan secara diagonal sebelum mengalikan sisanya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $a_{n+2} = -\frac{n}{n+2} a_n$ untuk ganjil: $a_3 = -\frac{1}{3}a_1$, $a_5 = (-\frac{3}{5})(-\frac{1}{3})a_1 = \frac{1}{5}a_1$, $a_7 = -\frac{1}{7}a_1$, sehingga pola teleskopik menghasilkan $(-1)^k/(2k+1)$ ($\arctan x$). Latihan: sederhanakan produk untuk $a_{n+2} = \frac{n+1}{n+3} a_n$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila akar pembilang dan penyebut berselisih kelipatan langkah rekursi $s$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat dengan Subbab 7E (rekognisi bentuk tertutup elementer).</p>
  <h4>Kesalahan umum</h4><p>Mencoret tanda negatif bersamaan dengan bilangan sehingga pola $(-1)^k$ hilang atau bergeser satu langkah.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi rumus umum koefisien dengan induksi matematika</h3></summary>

  <p><strong>Catatan:</strong> Menjamin bahwa rumus tertutup tebakan dari beberapa suku awal sungguh memenuhi relasi rekursi untuk semua $k \ge 0$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah basis ($k=0$ atau $k=1$) dan langkah induksi ($k \to k+1$) terhadap rumus umum $a_{sk}$ dan $a_{sk+1}$.</p>
  <h4>Poin bahasan</h4><p>Hipotesis induksi $P(k)$; substitusi ke ruas kanan relasi rekursi; penyamaan aljabar ke ekspresi $P(k+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Buktikan: (1) rumus benar pada $k=0$; (2) jika $a_{2k} = f(k)$ benar, maka $g(2k) f(k) = f(k+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan berhenti pada tiga atau empat suku cocok; buktikan secara simbolik bahwa langkah rekursi memetakan $f(k)$ tepat ke $f(k+1)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji rumus $a_{2k} = (-1)^k a_0 / (2^k k!)$ pada $a_{n+2} = -a_n/(n+2)$: basis $k=0$ memberi $a_0$; langkah induksi $a_{2k+2} = -\frac{1}{2k+2}\cdot\frac{(-1)^k a_0}{2^k k!} = \frac{(-1)^{k+1} a_0}{2^{k+1}(k+1)!}$. Terbukti. Latihan: buktikan rumus $a_{3j}$ Airy dengan induksi [S3].</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian konvergensi deret (lihat Bab 9).</p>
  <h4>Keterkaitan</h4><p>Memastikan keabsahan seluruh deret tertutup di Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewati langkah basis $k=0$ sehingga faktor tanda $(-1)^k$ atau pengali awal $a_0$ salah posisi.</p>
  </details>

  <details>
  <summary><h3>E. Pelacakan tanda bolak-balik dan indeks geser</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan ekspresi tanda $(-1)^k$ atau $(-1)^{k+1}$ serta kasus dua-tanda berulang $++--$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rumus tanda sebagai fungsi eksplisit indeks $k$ berdasarkan apakah pergantian terjadi tiap satu langkah atau tiap dua langkah.</p>
  <h4>Poin bahasan</h4><p>Tanda berganti tiap langkah $(-1)^k$; tanda tertunda $(-1)^{k-1}$; tanda berpasangan menggunakan $(-1)^{k(k-1)/2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji $k=0,1,2,3$: $(-1)^k \to +,-,+,-$; $(-1)^{k(k+1)/2} \to +,-,-,+$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan pola tanda empat suku pertama dengan tabel formula tanda baku lalu verifikasi di langkah induksi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $a_{n+2} = -a_n/((n+2)(n+1))$, $a_{2k}$ bertanda $(-1)^k$. Sebaliknya jika $a_2 = +a_0/2$, $a_4 = -a_0/24$, $a_6 = +a_0/720$, gunakan $(-1)^{k-1}$ untuk $k \ge 1$ dengan suku $k=0$ ditulis terpisah. Latihan: tuliskan rumus tanda bagi pola $+, -, -, +, +, -$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pola tanda periodik yang timbul dari rekursi dua-suku berkoefisien real.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda sistematis dalam evaluasi numerik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $(-1)^{2k}$ (yang selalu $+1$) saat sebenarnya bermaksud $(-1)^k$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Relasi Rekursi Multi-Suku dan Koefisien Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji persamaan yang menghasilkan relasi rekursi tiga-suku atau lebih, di mana rumus produk tertutup umumnya tidak lagi tersedia. Strategi utama berfokus pada organisasi komputasi berhingga yang sistematis, bebas bentrok indeks, dan dapat diverifikasi.</p>

  <details>
  <summary><h3>A. Karakteristik munculnya rekursi tiga-suku: $y'' + (1+x+x^2)y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Mengenali mengapa jumlah pangkat berbeda pada koefisien ODE memicu lebih dari dua koefisien dalam satu rekursi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara banyaknya suku pangkat berbeda dalam $P, Q, R$ dengan orde panjang relasi rekursi.</p>
  <h4>Poin bahasan</h4><p>Jumlah suku aktif pada $y'' + (1+x+x^2)y = 0$; pemisahan persamaan luar $m=0, 1$; alasan tidak adanya pemisahan rantai genap-ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi tiga-suku/empat-suku: $(m+2)(m+1)a_{m+2} + a_m + a_{m-1} + a_{m-2} = 0$ untuk $m \ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih antara pangkat tertinggi dan terendah pada persamaan hasil penyelarasan. Bila ada tiga atau lebih nilai indeks koefisien berbeda, siapkan perhitungan rekursif iteratif tanpa mengharapkan rumus produk tertutup [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + (1+x+x^2)y = 0$: $m=0$ memberi $2a_2+a_0=0$; $m=1$ memberi $6a_3+a_1+a_0=0$; $m \ge 2$ melibatkan $a_{m+2}, a_m, a_{m-1}, a_{m-2}$. Latihan: susun rekursi untuk $y'' + (x+x^2)y = 0$ dan tandai persamaan luarnya [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak memaksa mencari bentuk tertutup produk $\prod$ yang tidak ada.</p>
  <h4>Keterkaitan</h4><p>Memperluas materi dari Bab 5 (dua-suku) ke kasus umum.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memisahkan rantai genap dan ganjil pada persamaan yang memiliki suku $x y$ sehingga $a_3$ bergantung pada $a_0$ sekaligus $a_1$.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan koefisien rasional: kali penyebut versus ekspansi deret</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan dua strategi mengubah ODE dengan $p(x)$ atau $q(x)$ berbentuk pecahan menjadi bentuk siap rekursi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih apakah lebih efisien mengalikan seluruh ODE dengan penyebut polinomial atau menguraikan pecahan menjadi deret geometri lebih dulu.</p>
  <h4>Poin bahasan</h4><p>Metode perkalian silang penyebut (menghasilkan rekursi berhingga); metode ekspansi deret pecahan (menghasilkan jumlah konvolusi yang membesar tiap suku).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y'' + \frac{1}{1-x} y = 0$: perkalian silang menghasilkan $(1-x)y'' + y = 0$ dengan rekursi tiga-suku tetap!</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu utamakan perkalian seluruh persamaan dengan KPK penyebut polinomial untuk mempertahankan rekursi berhingga; gunakan ekspansi deret hanya bila koefisien tak bisa dirasionalkan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(1-x)y'' + y = 0$, diperoleh $a_{m+2} = \frac{m(m+1)a_{m+1} - a_m}{(m+2)(m+1)}$ untuk semua $m \ge 0$, jauh lebih bersih daripada mengonvolusikan $1+x+x^2+\cdots$ dengan $y$. Latihan: terapkan perkalian silang pada $y'' + \frac{x}{1+x^2} y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Pastikan pencatatan domain $|x|<1$ tidak hilang setelah mengalikan penyebut $(1-x)$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan efisiensi aljabar untuk Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguraikan $1/(1-x)$ menjadi deret tak hingga padahal perkalian silang cukup memberi rekursi dua-baris.</p>
  </details>

  <details>
  <summary><h3>C. Ekstraksi enam suku awal berhingga pada dua basis standar</h3></summary>

  <p><strong>Catatan:</strong> Membangun ketelitian hitungan pecahan bertahap saat setiap koefisien baru bergantung pada dua atau tiga koefisien sebelumnya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara eksplisit $a_0, a_1, \ldots, a_6$ bagi $(a_0,a_1)=(1,0)$ dan $(0,1)$ pada rekursi tiga-suku.</p>
  <h4>Poin bahasan</h4><p>Evaluasi sekuensial bertingkat; pencatatan pecahan tak tereduksi lalu penyederhanaan; pengecekan ulang silang terhadap baris ODE.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $(1-x)y'' + y = 0$: $a_2 = \frac{0 - a_0}{2}$, $a_3 = \frac{2a_2 - a_1}{6}$, $a_4 = \frac{6a_3 - a_2}{12}$, dan seterusnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan setiap indeks satu demi satu dalam kolom terpisah tanpa melompat; simpan pecahan eksak (bukan desimal pembulatan) agar galat tak menumpuk [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(1,0)$ pada $(1-x)y''+y=0$: $a_2=-1/2$, $a_3=-1/6$, $a_4=((-1)-(-1/2))/12 = -1/24$, $a_5=((-1/2)-(-1/6))/20 = -1/60$. Latihan: hitung $a_2, a_3, a_4, a_5$ bagi basis $(0,1)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hingga derajat $N$ yang lebih tinggi disarankan memakai skrip komputasi (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Melatih keterampilan dasar sebelum studi evaluasi deret parsial Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan pecahan seperti $-1/6$ menjadi $-0{,}167$ di tengah rekursi sehingga koefisien $a_5$ dan $a_6$ meleset jauh.</p>
  </details>

  <details>
  <summary><h3>D. Tabel indeks sistematis untuk rekursi empat-suku</h3></summary>

  <p><strong>Catatan:</strong> Mencegah kekeliruan pengacuan indeks ketika satu koefisien bergantung pada tiga suku sebelumnya.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel dengan kolom $m$, $a_{m-2}$, $a_{m-1}$, $a_m$, pembilang, penyebut, dan hasil $a_{m+2}$.</p>
  <h4>Poin bahasan</h4><p>Struktur grid pelacakan dependensi indeks; pewarnaan logis atau tanda strip pada indeks negatif; audit baris per baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel dependensi: kolom nilai input diambil langsung dari baris-baris sebelumnya yang sudah terisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi terlebih dahulu baris $m=0$ dan $m=1$ dari persamaan luar dengan tanda strip untuk indeks negatif, kemudian turunkan $m=2, 3, 4$ secara ketat baris demi baris [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + (1+x^2)y' + y = 0$, $a_{m+2} = -\frac{(m+1)a_{m+1} + a_m + (m-1)a_{m-1}}{(m+2)(m+1)}$. Tabel membuat koefisien $a_4$ (bergantung $a_3, a_2, a_1$) langsung terbaca tanpa salah rujuk. Latihan: bangun tabel sampai $a_6$ untuk basis $(1,0)$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai panduan penyusunan manual; tidak menggantikan verifikasi substitusi balik.</p>
  <h4>Keterkaitan</h4><p>Sangat selaras dengan algoritma matriks Bab 15 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan perhitungan rekursi tiga atau empat suku secara acak tanpa tabel sehingga indeks $a_{m-1}$ tertukar dengan $a_m$.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi terkopel pada pasangan koefisien ganjil-genap</h3></summary>

  <p><strong>Catatan:</strong> Memahami situasi di mana koefisien berjarak satu saling memicu sehingga satu basis memuat pangkat genap maupun ganjil sekaligus.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan $y_1(x)$ tidak lagi merupakan fungsi genap dan $y_2(x)$ tidak lagi fungsi ganjil.</p>
  <h4>Poin bahasan</h4><p>Perusakan paritas oleh koefisien tak simetris (seperti suku $x y''$ atau $x y$); uji cepat paritas ODE lewat substitusi $x \to -x$.</p>
  <h4>Definisi &amp; notasi</h4><p>ODE invarian terhadap $x \to -x \iff$ basis dapat dipilih satu genap dan satu ganjil; bila tidak invarian, kedua basis memuat pangkat campuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $x$ dengan $-x$ dalam ODE sebelum menghitung: bila persamaan berubah bentuk, siapkan diri bahwa $y_1$ dan $y_2$ akan memuat pangkat genap dan ganjil sekaligus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan Airy $y'' - xy = 0$ tidak invarian terhadap $x \to -x$, sehingga $y_1$ memuat $x^0, x^3, x^6, \ldots$ (campuran genap-ganjil). Sebaliknya $y'' + x^2 y = 0$ invarian, menghasilkan $y_1$ murni genap dan $y_2$ murni ganjil. Latihan: prediksi paritas basis pada $y'' + x y' + (1+x^2)y = 0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Sifat simetri khusus untuk polinomial ortogonal diserahkan ke Buku 11 dan 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 12 dan pengantar ke metode Taylor Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membuang pangkat ganjil dari $y_1(x)$ pada ODE yang sebenarnya tidak memiliki simetri genap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Masalah Nilai Awal dan Metode Deret Taylor Berurutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metode alternatif penyusunan solusi deret lokal secara langsung melalui diferensiasi implisit persamaan diferensial di titik awal $x_0$. Metode ini sangat unggul ketika persamaan memiliki koefisien non-polinomial atau sisi kanan analitik $g(x)$.</p>

  <details>
  <summary><h3>A. Prinsip diferensiasi implisit berurutan pada ODE</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan hubungan $y(x) = \sum \frac{y^{(k)}(x_0)}{k!}(x-x_0)^k$ tanpa menulis sigma tak hingga.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $y''(x_0), y'''(x_0), y^{(4)}(x_0)$ secara berurutan dengan mendiferensialkan persamaan diferensial terhadap $x$ lalu mengevaluasinya di $x_0$.</p>
  <h4>Poin bahasan</h4><p>Pengisolasian $y''(x) = -p(x)y'(x) - q(x)y(x)$; penerapan aturan hasil kali pada tiap turunan; evaluasi numerik instan di $x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y(x) = y(x_0) + y'(x_0)(x-x_0) + \frac{y''(x_0)}{2!}(x-x_0)^2 + \frac{y'''(x_0)}{3!}(x-x_0)^3 + \cdots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi turunan tertinggi $y''$, substitusikan $x_0$ untuk mendapat $y''(x_0)$, lalu turunkan persamaan tersebut sekali dan evaluasi di $x_0$ untuk $y'''(x_0)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' - xy = 0$ dengan $y(0)=1, y'(0)=0$: $y''(0)=0$; turunkan menjadi $y''' = y + xy' \implies y'''(0)=1$; turunkan lagi $y^{(4)} = 2y' + xy'' \implies y^{(4)}(0)=0$; maka $y(x) = 1 + x^3/6 + \cdots$. Latihan: hitung sampai derajat lima bagi $y'' + e^x y = 0$ dengan $y(0)=0, y'(0)=1$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk beberapa suku pertama masalah nilai awal; kurang praktis untuk mencari rumus umum suku ke-$n$.</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif langsung bagi Subbab 6D dan efisien untuk Subbab 13E.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi di $x_0$ terlalu cepat sebelum melakukan diferensiasi sehingga kehilangan suku $x y'$ saat mencari $y'''$.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan sisi kanan analitik non-homogen $g(x)$</h3></summary>

  <p><strong>Catatan:</strong> Memasukkan fungsi pemaksa seperti $e^x$, $\sin x$, atau $\cos x$ langsung ke dalam evaluasi turunan berurutan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah nilai awal $y'' - xy' + 2y = e^x$ hingga derajat empat melalui turunan berurutan di $x_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Turunan fungsi $g(x)$ di $x_0$; penyertaan $g(x_0), g'(x_0), g''(x_0)$ ke dalam setiap langkah; verifikasi konsistensi terhadap solusi homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>$y''(x) = x y'(x) - 2y(x) + e^x \implies y''(0) = -2y(0) + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan kedua ruas persamaan secara serentak tanpa mengabaikan turunan suku pemaksa $g(x)$ di ruas kanan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $y(0)=1, y'(0)=0$: $y''(0) = -2(1) + 1 = -1$; $y''' = y' + xy'' - 2y' + e^x = -y' + xy'' + e^x \implies y'''(0) = 1$; $y^{(4)} = -y'' + y'' + xy''' + e^x = xy''' + e^x \implies y^{(4)}(0) = 1$. Hasil: $y = 1 - x^2/2 + x^3/6 + x^4/24 + \cdots$. Latihan: ulangi untuk $y'' + y = \cos x$ dengan $y(0)=0, y'(0)=0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Untuk solusi partikular tertutup pada koefisien konstan, metode koefisien tak tentu Rumpun 02 lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus rekursi tak homogen Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian faktorial $k!$ (seperti $1/24$ untuk $y^{(4)}(0)$) ketika menulis polinomial Taylor akhir.</p>
  </details>

  <details>
  <summary><h3>C. Uji kesesuaian antara metode Taylor dan rekursi indeks</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kedua metode selalu menghasilkan deret lokal yang identik pada setiap masalah nilai awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lima suku awal hasil metode Taylor berurutan dengan hasil substitusi $(a_0, a_1)$ pada rekursi indeks Bab 5.</p>
  <h4>Poin bahasan</h4><p>Identitas $a_k = y^{(k)}(x_0)/k!$; pemanfaatan kedua metode secara saling silang untuk menangkap kesalahan aljabar.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_k^{\text{Taylor}} = \frac{y^{(k)}(x_0)}{k!} \equiv a_k^{\text{rekursi}}$ untuk seluruh $k \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode Taylor untuk memeriksa silang tiga sampai lima koefisien pertama yang diperoleh dari relasi rekursi panjang [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - xy = 0$ dengan $y(0)=2, y'(0)=1$: Taylor memberi $y''(0)=0, y'''(0)=2, y^{(4)}(0)=2$, menghasilkan $2 + x + x^3/3 + x^4/12$; identik tepat dengan $2y_1 + y_2$ dari rekursi Bab 7. Latihan: cek silang koefisien $x^4$ pada $(1-x^2)y'' - 2xy' + 2y = 0$ dengan $y(0)=1, y'(0)=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Metode Taylor di titik singular tidak terdefinisi karena $p(x_0)$ atau $q(x_0)$ tidak hingga.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai alat audit internal yang kuat sebelum Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode Taylor dan metode Frobenius-nol memberikan deret berbeda ketika koefisien tidak berbentuk polinomial.</p>
  </details>

  <details>
  <summary><h3>D. Aturan Leibniz untuk turunan ke-$k$ perkalian $x y^{(j)}$</h3></summary>

  <p><strong>Catatan:</strong> Mempercepat penurunan turunan orde tinggi pada persamaan berkoefisien polinomial tanpa diferensiasi berantai manual.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Leibniz $(f\cdot g)^{(k)} = \sum_{r=0}^k \binom{k}{r} f^{(r)} g^{(k-r)}$ ketika $f(x)$ polinomial berderajat rendah.</p>
  <h4>Poin bahasan</h4><p>Pemangkasan deret Leibniz karena $x'' = 0$ dan $(x^2)''' = 0$; hubungan langsung antara rumus Leibniz dan relasi rekursi koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>$(x y)^{(k)} = x y^{(k)} + k y^{(k-1)}$; $(x^2 y)^{(k)} = x^2 y^{(k)} + 2k x y^{(k-1)} + k(k-1) y^{(k-2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan Leibniz langsung pada kedua ruas ODE, lalu evaluasi di $x = 0$ agar semua suku berfaktor $x$ dan $x^2$ langsung lenyap [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + xy = 0$, turunan ke-$k$ adalah $y^{(k+2)} + x y^{(k)} + k y^{(k-1)} = 0$. Evaluasi di $x=0$ memberi $y^{(k+2)}(0) = -k y^{(k-1)}(0)$, yang setara dengan $(k+2)(k+1)a_{k+2} = -a_{k-1}$. Latihan: turunkan relasi turunan ke-$k$ bagi $(1-x^2)y'' - 2xy' + \alpha(\alpha+1)y = 0$ di $x=0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Hanya praktis jika faktor pengali $f(x)$ polinomial berderajat kecil ($1$ atau $2$).</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode Taylor dengan penurunan langsung rekursi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor binomial $k(k-1)$ (bukan $k$) pada suku turunan kedua dari $x^2$.</p>
  </details>

  <details>
  <summary><h3>E. Kasus koefisien non-polinomial: $(\cos x) y'' + y = 0$</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan keunggulan nyata metode Taylor saat berhadapan dengan koefisien trigonometri atau eksponensial.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi deret lokal hingga $x^5$ untuk $(\cos x) y'' + y = 0$ dengan syarat awal di $x_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Deret konvolusi $\cos x = 1 - x^2/2 + x^4/24 - \cdots$; perbandingan keringkasan metode Taylor terhadap perkalian deret Cauchy; penentuan batas $\rho = \pi/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $\cos z = 0$ di $z = \pm \pi/2$, titik $x_0=0$ adalah titik biasa dengan $\rho = \pi/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $x=0$ untuk $y''(0)$, lalu turunkan persamaan dengan aturan hasil kali untuk mendapatkan $y'''(0), y^{(4)}(0), y^{(5)}(0)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y(0)=1, y'(0)=0$: $y''(0)=-1$; $(-\sin x)y'' + (\cos x)y''' + y' = 0 \implies y'''(0)=0$; $(-\cos x)y'' - 2(\sin x)y''' + (\cos x)y^{(4)} + y'' = 0$; di $x=0$ diperoleh $-y''(0) + y''(0) + y^{(4)}(0) = 0 \implies y^{(4)}(0) = 0$. Jadi $y = 1 - x^2/2 + O(x^6)$. Latihan: hitung koefisien $x^5$ untuk $y(0)=0, y'(0)=1$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Untuk derajat sangat tinggi ($N>10$), ekspansi konvolusi berbasis komputer lebih efisien.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan metode konstruksi sebelum masuk ke diagnostik kesalahan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan singularitas $\cos x = 0$ di $x = \pm \pi/2$ sehingga mengira deret konvergen di seluruh $\mathbb{R}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Diagnostik Kesalahan Umum dalam Penyusunan Solusi Deret</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun lima kategori kekeliruan teknis paling sering terjadi dalam pengerjaan solusi deret sekitar titik biasa, lengkap dengan contoh salah, cara pendeteksian cepat, dan prosedur perbaikannya.</p>

  <details>
  <summary><h3>A. Salah batas bawah indeks setelah diferensiasi</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi dan memperbaiki munculnya pangkat negatif palsu $x^{-2}$ dan $x^{-1}$ akibat batas bawah tidak diperbarui.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau langkah diferensiasi deret yang membiarkan indeks $n=0$ aktif pada $y'$ atau $n=0,1$ aktif pada $y''$.</p>
  <h4>Poin bahasan</h4><p>Suku bernilai nol $0\cdot a_0 x^{-1}$ dan $0\cdot a_1 x^{-2}$; bahaya pergeseran indeks yang mewarisi angka batas salah; perbaikan otomatis melalui pemeriksaan pangkat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sah: $y' \implies n \ge 1$; $y'' \implies n \ge 2$; $y^{(k)} \implies n \ge k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa eksponen suku pertama pada setiap sigma turunan: nilainya harus selalu $\ge 0$. Jika muncul eksponen negatif, naikkan batas bawah indeks hingga eksponen awal bernilai nol [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk salah: $y'' = \sum_{n=0}^\infty n(n-1)a_n x^{n-2}$ lalu digeser $m=n-2$ menjadi $\sum_{m=-2}^\infty (m+2)(m+1)a_{m+2} x^m$. Bentuk benar wajib mulai di $m=0$. Latihan: temukan dan perbaiki tiga kesalahan batas bawah pada derivasi tertulis $y''' + xy' - 2y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas indeks non-negatif deret titik biasa, bukan pangkat Frobenius.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kontrol mutu Bab 3 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penulisan batas $m=-2$ aman karena faktor $(m+2)(m+1)$ bernilai nol padahal memicu kebingungan pembaca saat penyelarasan.</p>
  </details>

  <details>
  <summary><h3>B. Salah tanda saat pergeseran indeks ($m=n+k$ vs $m=n-k$)</h3></summary>

  <p><strong>Catatan:</strong> Menangkap kekeliruan pembalikan tanda ketika mensubstitusikan $n$ dalam fungsi $m$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga suku ekspansi sebelum dan sesudah pergeseran indeks untuk memverifikasi ketepatan tanda substitusi.</p>
  <h4>Poin bahasan</h4><p>Kekeliruan klasik mengganti $n$ dengan $m-2$ padahal $m = n-2$ seharusnya memberi $n = m+2$; deteksi seketika via uji suku pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pangkat $x^{n-s}$, maka $m = n-s \implies n = m+s$ (tanda berlawanan di $n$ terhadap eksponen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis substitusi aljabar $m = n-s$ secara eksplisit, tambahkan $+s$ di kedua ruas sehingga $n = m+s$, lalu cek kesamaan suku pertama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Salah: $\sum_{n=2}^\infty n(n-1)a_n x^{n-2} \to \sum_{m=0}^\infty (m-2)(m-3)a_{m-2} x^m$. Benar: $(m+2)(m+1)a_{m+2} x^m$. Latihan: koreksi hasil pergeseran indeks pada empat suku ODE yang sengaja disalahkan [S2].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada substitusi linear satu variabel dalam deret daya.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali daftar periksa Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggeser indeks secara mental tanpa menuliskan persamaan pembantu $n = \ldots$ pada kertas kerja.</p>
  </details>

  <details>
  <summary><h3>C. Lupa memisahkan suku awal di luar tanda sigma</h3></summary>

  <p><strong>Catatan:</strong> Mencegah hilangnya syarat penentuan $a_2 = 0$ atau $a_3 = 0$ sebelum memasuki relasi rekursi umum.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi indeks pangkat rendah yang hilang ketika dua sigma berbeda batas bawah langsung digabungkan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $m_{\max}$; contoh kasus $a_2$ yang hilang pada Airy $y''-xy=0$; dampak masuknya indeks negatif $a_{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sigma A mulai di $m=0$ dan sigma B di $m=1$, suku $m=0$ dari A wajib dikeluarkan sebelum penggabungan di $m \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lingkari batas bawah setiap sigma sebelum menggabung. Setiap angka yang lebih kecil daripada $m_{\max}$ harus dievaluasi terpisah dan ditulis di luar kurung siku [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - xy = 0$, penggabungan ceroboh memberi $(m+2)(m+1)a_{m+2} - a_{m-1} = 0$ untuk $m\ge 0$, yang memaksa pembaca menebak nilai $a_{-1}$. Dengan pemisahan benar, $2a_2 = 0$ terisolasi rapi dan rekursi berlaku untuk $m \ge 1$. Latihan: perbaiki kesalahan penggabungan pada $y'' + x^3 y = 0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Khusus pada penyelarasan batas bawah sigma berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyegarkan kembali prinsip Bab 4 Subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan konstanta $a_{-1}$ atau $a_{-2}$ muncul di pembilang tanpa menyadari bahwa $a_n$ hanya terdefinisi untuk $n \ge 0$.</p>
  </details>

  <details>
  <summary><h3>D. Mengasumsikan titik singular sebagai titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kegagalan total metode deret daya biasa ketika diterapkan di sekitar kutub koefisien.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis gejala kegagalan rekursi (seperti $a_0$ atau $a_1$ terpaksa nol atau pembagian nol) akibat mengabaikan $P(x_0) = 0$.</p>
  <h4>Poin bahasan</h4><p>Gejala matematis pada $x y'' + y' + y = 0$ di $x_0 = 0$; hilangnya satu basis solusi bebas linier; pengalihan ke metode Frobenius Buku 09.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik singular $P(x_0) = 0$ menyebabkan $a_0$ atau $a_1$ tidak bebas atau menghasilkan rekursi tanpa solusi tak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan selalu uji titik biasa (Bab 2) sebelum menurunkan deret. Bila muncul kontradiksi jumlah konstanta bebas $< n$, hentikan dan periksa akar $P(x)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x y'' + y = 0$ di $x_0=0$, substitusi deret biasa memberi $a_0 = 0$ dan hanya menghasilkan satu basis $y_2 = x - x^2/2 + x^3/12 - \cdots$, kehilangan basis logaritmik kedua. Latihan: uji tiga persamaan untuk menentukan apakah metode Buku 08 atau Buku 09 yang berlaku di $x_0 = 0$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan basis logaritmik Frobenius (materi Buku 09).</p>
  <h4>Keterkaitan</h4><p>Menjaga batas disiplin tegas antara Buku 08 dan Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu basis deret yang berhasil ditemukan pada titik singular sudah merupakan solusi umum lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Kelalaian menguji akar kompleks penyebut $P(z) = 0$</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki klaim keliru $R = \infty$ pada persamaan berkoefisien seperti $1+x^2$ atau $x^2+4$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit klaim interval konvergensi agar seluruh akar kompleks di bidang Argand ikut dihitung dalam $\rho = \min |z_k - x_0|$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan akar real versus akar kompleks; contoh $(x^2+1)y''+xy'-y=0$ yang tidak punya akar real namun memiliki $\rho=1$ di $x_0=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan kuadrat $\Delta = b^2 - 4ac < 0$ menandakan pasangan akar kompleks sekawan $z = (-b \pm i\sqrt{|\Delta|})/(2a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali koefisien utama $P(x)$ berupa polinomial kuadrat atau lebih tinggi tanpa akar real, hitung akar kompleksnya dan modulus jaraknya ke $x_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x^2 - 2x + 2)y'' + y = 0$, $\Delta = 4 - 8 = -4 < 0$; akar berada di $1 \pm i$. Di pusat $x_0=0$, $\rho = \sqrt{1^2+1^2} = \sqrt{2}$, bukan $\infty$. Latihan: koreksi klaim batas konvergensi pada $(x^2+2x+5)y''+y=0$ di $x_0=0$ dan $x_0=-1$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Penjelasan lebih lanjut mengenai geometri bidang kompleks ada pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi audit mutu langsung bagi setiap laporan akhir solusi Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa $P(x) \neq 0$ hanya untuk bilangan real $x \in \mathbb{R}$ saat menetapkan jari-jari konvergensi deret daya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Komputasi Terstruktur Solusi Deret Berhingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengorganisasikan penyusunan solusi deret ke dalam prosedur algoritmik berhingga agar dapat dihitung secara manual yang rapi maupun diimplementasikan dalam program komputer sederhana, sekaligus menekankan verifikasi substitusi balik numerik.</p>

  <details>
  <summary><h3>A. Representasi vektor koefisien dan algoritma iterasi rekursi</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan deret parsial derajat $N$ sebagai array berindeks $a[0..N]$ untuk perhitungan bebas salah indeks.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang langkah pseudokode pengisian vektor $a[0..N]$ untuk persamaan rekursi orde-$r$ dengan syarat awal $a[0], a[1]$.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi array $a = [\gamma_0, \gamma_1, 0, \ldots, 0]$; loop for m in range(m_max, N-1); pencegahan pembagian nol di penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor $a = (a_0, a_1, \ldots, a_N) \in \mathbb{R}^{N+1}$; evaluasi Horner $S_N(x) = (\cdots((a_N x + a_{N-1})x + a_{N-2})x\cdots) + a_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah relasi rekursi menjadi loop maju tunggal setelah menyelesaikan persamaan luar sebagai nilai awal vektor. Gunakan evaluasi Horner saat menghitung nilai $S_N(x)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Airy $y'' - xy = 0$, tetapkan $a[0]=\gamma_0, a[1]=\gamma_1, a[2]=0$; lalu untuk $m=1$ sampai $N-2$, hitung $a[m+2] = a[m-1]/((m+2)(m+1))$. Pada $N=10$, vektor selesai dalam $10$ langkah operasi skalar. Latihan: tuliskan pseudokode bagi $(1-x)y''+y=0$ sampai derajat $N$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi paralel atau pustaka khusus di luar algoritma dasar.</p>
  <h4>Keterkaitan</h4><p>Mengotomatiskan tabel manual Bab 12 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai formula faktorial langsung $(2k)!$ dalam loop sehingga memicu integer overflow pada derajat tinggi alih-alih mengalikan rasio rekursif.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan dan penyimpanan paralel basis genap-ganjil</h3></summary>

  <p><strong>Catatan:</strong> Menghemat separuh ruang penyimpanan saat persamaan memiliki simetri paritas.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan array koefisien untuk $y_1$ (hanya pangkat genap) dan $y_2$ (hanya pangkat ganjil) beserta aturan rekonstruksi indeksnya.</p>
  <h4>Poin bahasan</h4><p>Kompresi array $b[k] = a_{2k}$ dan $c[k] = a_{2k+1}$; evaluasi terhadap variabel baru $u = x^2$; efisiensi dua kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1(x) = \sum_{k=0}^K b_k u^k$ dan $y_2(x) = x \sum_{k=0}^K c_k u^k$ dengan $u = x^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ODE invarian terhadap $x \to -x$, hitung $u = x^2$ sekali lalu evaluasi kedua polinomial dalam $u$ memakai skema Horner [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + x^2 y = 0$, simpan hanya koefisien tak nol di pangkat $4j$ dan $4j+1$ menggunakan $u = x^4$: $y_1 = 1 - u/12 + u^2/672 - \cdots$. Latihan: terapkan kompresi variabel $u$ pada $y'' + 4xy' + 2y = 0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila ODE kehilangan simetri paritas seperti pada Bab 12 Subbab E.</p>
  <h4>Keterkaitan</h4><p>Mengurangi biaya evaluasi numerik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan hasil evaluasi polinomial $c$ dengan faktor $x$ di luar sigma untuk basis ganjil $y_2$.</p>
  </details>

  <details>
  <summary><h3>C. Pemotongan polinomial parsial $S_N(x)$ dan turunannya</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan pasangan $(S_N(x), S_N'(x), S_N''(x))$ secara konsisten untuk uji residu dan grafik lokal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung turunan pertama dan kedua dari vektor koefisien terpotong $a[0..N]$ menggunakan aturan pergeseran sederhana.</p>
  <h4>Poin bahasan</h4><p>Vektor turunan $a'[k] = (k+1)a[k+1]$ ($0 \le k \le N-1$) dan $a''[k] = (k+2)(k+1)a[k+2]$ ($0 \le k \le N-2$); penurunan derajat polinomial sebanyak satu dan dua.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_N(x) = \sum_{k=0}^N a_k x^k$; $S_N'(x) = \sum_{k=1}^N k a_k x^{k-1}$; $S_N''(x) = \sum_{k=2}^N k(k-1) a_k x^{k-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun $S_N'$ dan $S_N''$ langsung dari koefisien $a_k$ yang sama sebelum melakukan evaluasi titik uji $x_1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $S_4(x) = 1 + x + x^3/6 + x^4/12$ untuk Airy dengan $y(0)=1, y'(0)=1$, maka $S_4'(x) = 1 + x^2/2 + x^3/3$ dan $S_4''(x) = x + x^2$. Latihan: tentukan nilai $S_4(0{,}5), S_4'(0{,}5), S_4''(0{,}5)$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Perhatikan bahwa residu $S_N'' - x S_N$ hanya akan kecil bila $|x|$ berada jauh di dalam daerah konvergensi efektif.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Subbab 15E (uji residu) dan Bab 16 (estimasi galat).</p>
  <h4>Kesalahan umum</h4><p>Menambah suku baru ke $S_N''$ tanpa menambahnya ke $S_N$, menyebabkan ketidaksesuaian orde pemotongan.</p>
  </details>

  <details>
  <summary><h3>D. Analisis biaya hitung tiap kenaikan derajat $N$</h3></summary>

  <p><strong>Catatan:</strong> Mengukur berapa banyak operasi aritmetika yang diperlukan ketika derajat polinomial ditingkatkan.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompleksitas $O(N)$ untuk rekursi dua-suku berhingga terhadap $O(N^2)$ untuk konvolusi koefisien non-polinomial.</p>
  <h4>Poin bahasan</h4><p>Kompleksitas waktu dan memori; pengurangan operasi oleh rekursi berlangkah $s$; titik jenuh ketika menambah $N$ tidak lagi meningkatkan presisi IEEE-754.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi $r$-suku: $O(r N)$ operasi; konvolusi deret Cauchy (seperti $\cos x$ di Bab 13E): $O(N^2)$ operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sejak awal apakah jumlah suku $N$ yang dibutuhkan untuk ketelitian $\varepsilon$ masih ekonomis bagi tipe koefisien persamaan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+x^2)y''+y=0$, menghitung sampai $N=40$ hanya butuh kurang dari $100$ perkalian/pembagian. Sebaliknya pada $(\cos x)y''+y=0$, konvolusi sampai $N=40$ butuh sekitar $800$ operasi. Latihan: hitung perbandingan operasi eksak untuk $N=10$ dan $N=20$ antara rekursi tiga-suku dan konvolusi penuh [S2].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kompleksitas aritmetika dasar, bukan arsitektur komputer atau paralelisasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan praktis sebelum beralih ke metode numerik di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan $N$ melampaui batas pembulatan floating-point $10^{-16}$ tanpa memeriksa ukuran suku terbesar.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi residu diferensial pada titik uji $x_1$</h3></summary>

  <p><strong>Catatan:</strong> Menguji kebenaran implementasi deret parsial secara mandiri lewat substitusi balik ke ODE awal.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai residu $R_N(x_1) = S_N''(x_1) + p(x_1)S_N'(x_1) + q(x_1)S_N(x_1)$ dan membandingkannya dengan orde suku pemotongan $O(x_1^{N-1})$.</p>
  <h4>Poin bahasan</h4><p>Definisi residu titik uji; pengujian pada beberapa titik kecil seperti $x_1 = 0{,}1$ dan $x_1 = 0{,}5$; pembedaan galat implementasi dari galat pemotongan alami.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_N(x) = P(x)S_N''(x) + Q(x)S_N'(x) + R(x)S_N(x) = O((x - x_0)^{N-1})$ saat $x \to x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika koefisien benar, seluruh suku berpangkat rendah pada $R_N(x)$ harus habis terhapus. Apabila residu tetap $O(1)$ di $x_1 = 0{,}1$, pasti terdapat kesalahan pada koefisien [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Airy $y'' - xy = 0$ dengan $y(0)=1, y'(0)=1$, polinomial $S_4(x) = 1 + x + x^3/6 + x^4/12$ menghasilkan $S_4''(x) = x + x^2$, sehingga residu $S_4'' - xS_4 = -x^4/6 - x^5/12 = O(x^4)$. Bila koefisien $x^3/6$ keliru ditulis $x^3/3$, residunya langsung melonjak menjadi $O(x)$. Latihan: hitung residu di $x_1=0{,}2$ untuk $S_5$ dari $y''+x^2y=0$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Residu kecil di dekat $x_0$ belum menjamin akurasi di titik jauh dekat batas konvergensi.</p>
  <h4>Keterkaitan</h4><p>Berperan sebagai jembatan pengendali mutu menuju Bab 16 (penaksiran galat).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kecocokan syarat awal $S_N(0)$ dan $S_N'(0)$ tanpa memeriksa residu persamaan diferensial pada $x_1 \neq 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Penaksiran Ketepatan Hampiran dan Galat Pemotongan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memberi batas atas teoretis yang aman bagi galat $|y(x) - S_N(x)|$ setelah deret solusi dipotong pada derajat $N$, meliputi uji deret berganti tanda, pembanding geometris, sensitivitas rasio konvergensi, dan penentuan derajat minimum untuk toleransi target.</p>

  <details>
  <summary><h3>A. Batas galat pada deret berganti tanda (Leibniz)</h3></summary>

  <p><strong>Catatan:</strong> Menaksir galat mutlak pemotongan dengan ketat ketika koefisien deret berubah tanda secara monoton mengecil.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan suku pertama yang dibuang $|a_{N+k} x^{N+k}|$ sebagai batas atas pasti bagi galat $|y(x) - S_N(x)|$.</p>
  <h4>Poin bahasan</h4><p>Syarat Leibniz: tanda berganti, $|u_k|$ monoton turun, dan $\lim |u_k| = 0$; pemastian ketelitian pada rentang $x$ tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>$|E_N(x)| = |y(x) - S_N(x)| \le |u_{k+1}(x)|$, yakni magnitudo suku tak nol pertama yang diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa $|u_{j+1}| \le |u_j|$ untuk seluruh $j > k$ pada nilai $x$ yang dituju. Bila terpenuhi, suku pertama yang dibuang langsung menjadi batas atas galat yang sah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y_1(x) = 1 - x^3/6 + x^6/180 - x^9/12960 + \cdots$ (untuk $y''+xy=0$) di $x=1$: suku $|u_j|$ turun tajam ($1 > 1/6 > 1/180 > 1/12960$). Pemotongan di $x^6$ memberi galat $|E_6(1)| \le 1/12960 \approx 7{,}72 \times 10^{-5}$. Latihan: tentukan batas galat pemotongan di $x=0{,}5$ dan $x=1{,}5$ pada $y_2$ persamaan yang sama [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dipakai pada Airy $y''-xy=0$ untuk $x > 0$ karena seluruh sukunya bertanda positif.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teorema deret berganti tanda dari Calculus Buku 30 pada konteks solusi ODE.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suku pertama yang dibuang sebagai batas galat meskipun deret masih membesar pada beberapa suku awal.</p>
  </details>

  <details>
  <summary><h3>B. Batas atas ekor deret melalui pembanding geometris</h3></summary>

  <p><strong>Catatan:</strong> Menaksir galat pemotongan bagi deret bertanda sama (seperti Airy untuk $x > 0$) atau bertanda tidak teratur.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi rasio antar-suku berurutan $|u_{j+1}/u_j| \le r < 1$ mulai indeks $k$ lalu menjumlahkan ekor geometris pembanding.</p>
  <h4>Poin bahasan</h4><p>Penentuan rasio atas $r < 1$ dari rumus rekursi; deret pembanding $\sum_{m=0}^\infty |u_{k+1}| r^m = \frac{|u_{k+1}|}{1-r}$; pengetatan batas dengan memilih $k$ lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>$|E_k(x)| \le \sum_{m=k+1}^\infty |u_m(x)| \le \frac{|u_{k+1}(x)|}{1 - r}$, asalkan $|u_{m+1}/u_m| \le r < 1$ untuk semua $m \ge k+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi rekursi untuk membatasi rasio $|a_{m+s} x^s / a_m| \le r < 1$ bagi $m$ cukup besar, lalu terapkan rumus jumlah deret geometris [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Airy $y_1(x) = \sum x^{3j}/\prod(3r)(3r-1)$ di $x=1$, rasio langkah adalah $1/((3j+3)(3j+2))$. Untuk $j \ge 2$, rasio maksimum $r = 1/(9\cdot 8) = 1/72$. Ekor setelah $x^6$ dibatasi oleh $\frac{1/12960}{1 - 1/72} \approx 7{,}82 \times 10^{-5}$. Latihan: hitung batas atas ekor setelah $x^6$ di $x=2$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan batas atas yang lebih konservatif jika rasio $r$ mendekati $1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat utama evaluasi galat untuk Airy positif di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rasio di suku pertama alih-alih supremum rasio pada seluruh ekor $m \ge k+1$.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas galat terhadap rasio $|x - x_0| / \rho$</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan lonjakan dramatis jumlah suku yang diperlukan saat titik evaluasi bergerak mendekati batas radius $\rho$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara rasio $r = |x-x_0|/\rho$ dan laju peluruhan galat $r^N$ pada berbagai titik dalam cakram konvergensi.</p>
  <h4>Poin bahasan</h4><p>Peluruhan geometris $r^N$; tabel perbandingan $r = 0{,}2; 0{,}5; 0{,}8; 0{,}95$; implikasi praktis pemilihan titik evaluasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mencapai $r^N \le \varepsilon$, dibutuhkan $N \ge \frac{\ln(1/\varepsilon)}{\ln(1/r)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai $r = |x - x_0|/\rho$ sebelum menaksir ketepatan deret. Jika $r > 0{,}8$, pertimbangkan translasi pusat ekspansi (Bab 10) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk toleransi $\varepsilon = 10^{-4}$: bila $r = 0{,}2$, cukup $N \ge 6$; bila $r = 0{,}5$, butuh $N \ge 14$; namun bila $r = 0{,}9$, membengkak menjadi $N \ge 88$ suku! Latihan: hitung perkiraan $N$ agar $r^N \le 10^{-6}$ bagi $r=0{,}3$ dan $r=0{,}85$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai taksiran orde besar untuk kasus singularitas terdekat dominan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 9 (radius $\rho$) dan Bab 10 Subbab E (strategi pusat).</p>
  <h4>Kesalahan umum</h4><p>Menduga bahwa menambah dua suku saja selalu cukup untuk memangkas galat di dekat tepi interval konvergensi.</p>
  </details>

  <details>
  <summary><h3>D. Galat absolut versus galat relatif dekat pusat</h3></summary>

  <p><strong>Catatan:</strong> Memilih metrik galat yang tepat ketika nilai eksak $y(x)$ sangat kecil atau mendekati nol.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $|y(x) - S_N(x)|$ terhadap $|y(x) - S_N(x)|/|y(x)|$ untuk basis $y_2(x) \approx x$ di dekat $x_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Definisi galat absolut dan relatif; pembesaran galat relatif semu dekat akar fungsi $y(x) = 0$; pemakaian batas skala lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{abs}} = |y - S_N|$; $E_{\text{rel}} = \frac{|y - S_N|}{|y|}$ untuk $y(x) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan galat absolut di sekitar akar fungsi $y(x)=0$, dan gunakan galat relatif ketika solusi bertumbuh eksponensial seperti $\operatorname{Bi}(x)$ pada $x > 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y_2(x) = x + x^4/12 + \cdots$ di $x = 0{,}01$, nilai $y_2 \approx 0{,}01$. Pemotongan pada $S_1(x)=x$ memberi galat absolut amat kecil $8{,}3 \times 10^{-10}$ dan galat relatif $8{,}3 \times 10^{-8}$. Sebaliknya di dekat akar $\operatorname{Ai}(-2{,}3381) \approx 0$, galat relatif tak bermakna sehingga gunakan galat absolut. Latihan: evaluasi kedua metrik galat untuk $y_1$ Airy di $x=0{,}2$ dan $x=-2{,}3$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis ketidakpastian statistik karena ODE di sini bersifat deterministik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pelaporan akurasi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membagi galat dengan $|S_N(x)|$ di sekitar titik nol fungsi hingga menghasilkan angka galat relatif mendekati tak hingga yang menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Penentuan derajat minimum $N$ untuk toleransi $\varepsilon$</h3></summary>

  <p><strong>Catatan:</strong> Menyusun prosedur pencarian nilai $N$ terkecil yang menjamin $|E_N(x)| < \varepsilon$ di seluruh sub-interval $[-a, a]$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi batas atas galat secara kumulatif pada ujung interval $|x| = a$ sampai kriteria $|E_N(a)| < \varepsilon$ terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Prinsip monotonisitas galat $|E_N(x)| \le |E_N(a)|$ pada $|x| \le a$; penentuan $N_{\min}(\varepsilon, a)$; margin keamanan satu suku ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari $N$ terkecil sehingga $\sup_{|x| \le a} |E_N(x)| < \varepsilon$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan titik terjauh $|x| = a$ dalam domain kerja ke dalam rumus batas galat (Subbab 16A atau 16B), naikkan $N$ hingga batas berada di bawah $\varepsilon$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Agar $y_1(x) = 1 - x^3/6 + x^6/180 - \cdots$ akurat hingga $\varepsilon = 10^{-3}$ di seluruh $|x| \le 1{,}5$: suku $x^6$ bernilai $1{,}5^6/180 \approx 0{,}0633$, suku $x^9$ bernilai $1{,}5^9/12960 \approx 0{,}00297$, suku $x^{12}$ bernilai $1{,}5^{12}/1710720 \approx 7{,}58 \times 10^{-5} < 10^{-3}$. Maka $N_{\min} = 9$. Latihan: tentukan $N_{\min}$ untuk $\varepsilon = 10^{-5}$ pada $|x| \le 1$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Solusi ini menjamin galat pemotongan analitik, belum mencakup galat pembulatan mesin bila suku antara sangat besar (lihat Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Bab 17 (keterbatasan deret di titik jauh).</p>
  <h4>Kesalahan umum</h4><p>Menguji toleransi hanya di titik tengah $x=a/2$ lalu mengklaim deret valid pada seluruh interval $[-a, a]$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perilaku Solusi di Titik Jauh dan Keterbatasan Deret Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kesenjangan antara konvergensi matematis murni dan kinerja numerik praktis di titik $|x|$ yang jauh dari pusat. Fokus diletakkan pada fenomena pembatalan suku besar, penyambungan analitik bertahap antar-titik biasa, dan kriteria peralihan ke metode numerik.</p>

  <details>
  <summary><h3>A. Pelambatan konvergensi saat mendekati radius $\rho$</h3></summary>

  <p><strong>Catatan:</strong> Memahami keterbatasan komputasi polinomial Taylor ketika titik evaluasi berada dekat tepi cakram konvergensi.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan pertumbuhan lambat akurasi dan perlunya semakin banyak suku pada persamaan seperti $(1+x^2)y''+2xy'=0$ di dekat $x = 0{,}99$.</p>
  <h4>Poin bahasan</h4><p>Divergensi kecepatan konvergensi di tepi; efek singularitas kompleks $\pm i$ pada grafik real yang mulus; batas praktis $r \le 0{,}7$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $y_2(x) = \arctan x = \sum (-1)^k x^{2k+1}/(2k+1)$: di $x = 0{,}99$, galat masih $> 10^{-2}$ setelah $50$ suku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan zona kerja aman $|x - x_0| \le 0{,}7 \rho$ untuk perhitungan deret manual maupun skrip sederhana [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan nilai $S_{10}(0{,}99)$ dengan $\arctan(0{,}99) \approx 0{,}78037$: selisih masih cukup besar walau $0{,}99 < 1$. Latihan: hitung selisih parsial $S_5$ dan $S_{10}$ dari $y_1 = \sqrt{1+x^2}$ di $x=0{,}95$ terhadap nilai eksak $\sqrt{1{,}9025}$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Transformasi konformal atau akselerasi Euler berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis rasio Bab 16 Subbab C dengan keterbatasan lokal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mulusnya grafik real fungsi $\arctan x$ di $x=1$ berarti deret Maclaurinnya cepat konvergen di sana.</p>
  </details>

  <details>
  <summary><h3>B. Pembatalan katastropik pada deret fungsi seluruh untuk $|x|$ besar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa deret yang secara teoretis memiliki $R = \infty$ tetap gagal secara numerik di titik jauh.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besaran suku maksimum sementara (peak term) dibandingkan nilai akhir fungsi pada kasus seperti $\operatorname{Ai}(x)$ atau $e^{-x}$ saat $x$ besar.</p>
  <h4>Poin bahasan</h4><p>Hilangnya angka penting (catastrophic cancellation) pada aritmetika floating-point 16 digit; contoh klasik $e^{-20}$ vs suku $20^{20}/20! \approx 4{,}3 \times 10^7$; kegagalan serupa pada Airy di $x=10$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suku maksimum $|u_{\max}| \approx 10^m$ dan hasil akhir $|y(x)| \approx 10^{-p}$, maka presisi hilang sekitar $m + p$ digit desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan besaran mutlak suku terbesar di dalam jumlahan parsial terhadap nilai hasil akhir. Jika rasio $> 10^8$, aritmetika presisi ganda standar tidak lagi aman [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y_1(x)$ untuk $y'' + xy = 0$ di $x = 10$, suku $x^9/12960 \approx 7{,}7 \times 10^4$ dan suku-suku berikutnya mencapai jutaan sebelum saling meniadakan menuju nilai sekitar $O(1)$, menggerus digit presisi signifikan. Latihan: cari indeks dan besar suku maksimum deret $e^{-x}$ pada $x=15$ [S3].</p>
  <h4>Batas Cakupan</h4><p>Penggunaan deret asimtotik untuk $x \to \infty$ pada Airy dirujuk ringkas ke [S4] dan tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan krusial bagi studi kasus Airy $x$ besar pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kesalahan pemrograman atau rumus rekursi ketika hasil evaluasi floating-point di $x=20$ meleset total.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip penyambungan analitik bertahap antar-titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Memperluas jangkauan solusi deret melampaui satu cakram lokal menggunakan rantai pusat $x_0 \to x_1 \to x_2$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur memindahkan pusat ekspansi ke titik $x_1$ di dalam daerah akurat cakram pertama memakai $(S_N(x_1), S_N'(x_1))$ sebagai syarat awal baru.</p>
  <h4>Poin bahasan</h4><p>Konsep continuation step; syarat tumpang tindih $|x_1 - x_0| < 0{,}5\rho(x_0)$; akumulasi galat antar-langkah $x_0 \to x_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $y^{(0)}(x)$ di $x_0$, hitung $\gamma_0 = y^{(0)}(x_1)$ dan $\gamma_1 = (y^{(0)})'(x_1)$, lalu bangun deret baru $y^{(1)}(x)$ berpusat di $x_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil titik pindah $x_1$ di dalam separuh radius aman pertama agar nilai syarat awal baru tetap sangat akurat sebelum melakukan ekspansi ulang di $x_1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1-x^2)y'' + y = 0$ mulai dari $x_0 = 0$ ($\rho = 1$), bangun deret akurat di $|x| \le 0{,}5$, hitung $y(0{,}5)$ dan $y'(0{,}5)$, lalu translasikan ke $x_1 = 0{,}5$ ($\rho = 0{,}5$) untuk menjangkau hingga $x = 0{,}75$. Latihan: gambarkan rantai tiga pusat untuk menjangkau $x = 1{,}5$ pada $(1+x^2)y''+y=0$ [S2].</p>
  <h4>Batas Cakupan</h4><p>Hanya menguraikan konsep penyambungan pada garis real; monodromi mengelilingi titik singular kompleks berada di luar buku.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan translasi Bab 10 dengan kontrol galat Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih titik sambung $x_1$ terlalu dekat ke batas $\rho(x_0)$ sehingga galat syarat awal baru langsung mencemari seluruh rantai selanjutnya.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria beralih ke metode numerik Runge-Kutta</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui kapan solusi deret daya harus dihentikan dan diserahkan ke solver ODE numerik.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan jumlah suku, stabilitas, dan domain target untuk menentukan pilihan antara deret daya, metode Taylor, dan Runge-Kutta orde empat.</p>
  <h4>Poin bahasan</h4><p>Domain panjang $[a, b]$; koefisien tak-polinomial rumit; keberadaan titik dekat singularitas; integrasi langkah tetap atau adaptif.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: pakai deret daya bila $|x-x_0|/\rho \le 0{,}5$ dan analisis simbolik diperlukan; beralih ke RK4/RK45 untuk rentang panjang $|x-x_0| \gg \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan tiga hal: (1) apakah ekspresi analitik lokal diperlukan? (2) apakah domain cukup dekat pusat? (3) apakah presisi tinggi bebas pembatalan suku terjamin? Bila tidak, gunakan solver numerik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyelesaikan $y'' - xy = 0$ pada interval $[0, 10]$ guna membuat kurva profil, metode RK4 dengan langkah $h=0{,}05$ lebih stabil dan langsung memberi seluruh titik tanpa risiko pembatalan suku jutaan. Latihan: evaluasi tiga skenario soal ODE dan tentukan apakah deret daya lokal atau RK4 yang paling layak [S1].</p>
  <h4>Batas Cakupan</h4><p>Derivasi metode Runge-Kutta tidak diulas di sini; fokus hanya pada batas guna deret daya.</p>
  <h4>Keterkaitan</h4><p>Menempatkan keseluruhan Buku 08 secara jujur dalam ekosistem pemecahan ODE.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan ekspansi deret Maclaurin tunggal untuk menggambar kurva solusi melintasi puluhan satuan jarak.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas atas penerapan solusi deret sekitar titik biasa</h3></summary>

  <p><strong>Catatan:</strong> Menutup bahasan teoritis dengan peta jalan yang jelas menuju Buku 09 sampai 12.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum syarat mutlak keberhasilan metode Buku 08 dan mengarahkan pembaca ke buku lanjutan sesuai tipe kendala.</p>
  <h4>Poin bahasan</h4><p>Empat gerbang kelayakan Buku 08; pemetaan ke Buku 09 (titik singular reguler), Buku 10 (Bessel), Buku 11 (Legendre), dan Buku 12 (fungsi ortogonal lanjutan).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan: titik biasa $\to$ Buku 08; singular reguler $\to$ Buku 09; fungsi spesial bernama $\to$ Buku 10 sampai 12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa empat poin ini sebelum memulai setiap soal ODE baru: linearitas, keanalitikan di $x_0$, batas konvergensi $\rho$, dan kestabilan domain target [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menemui $x^2 y'' + xy' + (x^2-1)y = 0$ di $x_0=0$, peta jalan langsung mengarahkan ke Buku 09 (Frobenius) dan Buku 10 (Bessel). Saat menemui $y'' - xy = 0$ di $x_0=0$, tetap di Buku 08 (Bab 18). Latihan: petakan enam ODE klasik ke buku tujuan yang tepat dalam Rumpun 03 [S3].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode persamaan diferensial parsial maupun metode numerik elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi pembaca ke studi kasus puncak Bab 18 dan buku berikutnya dalam rumpun.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh materi Rumpun 03 selesai setelah menguasai titik biasa padahal titik singular justru mendominasi fisika matematis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Komprehensif Persamaan Airy di Sekitar Titik Biasa</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep Buku 08 dalam satu kajian kasus utuh terhadap persamaan Airy $y'' - xy = 0$ [S4]. Pembahasan mencakup asal model, uji titik biasa global, konstruksi dua basis deret, hubungannya dengan fungsi standar $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$, Wronskian konstan, serta evaluasi galat parsial.</p>

  <details>
  <summary><h3>A. Perumusan persamaan Airy dan status titik biasa global</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konteks munculnya persamaan Airy dan membuktikan bahwa seluruh bidang kompleks $\mathbb{C}$ merupakan himpunan titik biasa.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang $y'' - xy = 0$ dalam bentuk standar, mengonfirmasi $p(z)=0$ dan $q(z)=-z$ entire, serta menarik jaminan radius $R = \infty$.</p>
  <h4>Poin bahasan</h4><p>Muncul pada perambatan gelombang optik dekat kaustik dan persamaan Schrodinger berpotensi linier [S4]; domain analitik $\mathbb{C}$; sifat Entire setiap solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{d^2 w}{dz^2} = z w$ [S4]; $p(z) = 0, q(z) = -z \implies \rho = \infty \implies R = \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ketiadaan singularitas pada $p$ dan $q$, lalu tetapkan titik pusat $x_0 = 0$ karena memberikan bentuk rekursi paling ringkas tanpa translasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap solusi persamaan Airy merupakan fungsi seluruh pada $\mathbb{C}$, sehingga deret Maclaurinnya konvergen untuk semua $x \in \mathbb{R}$ [S4]. Latihan: tunjukkan bagaimana persamaan $d^2u/dt^2 = (at + b)u$ dengan $a \neq 0$ selalu dapat direduksi menjadi bentuk standar Airy lewat substitusi linear $z = a^{1/3}(t + b/a)$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Aspek fisika kuantum sumur potensial segitiga tidak diperluas di sini; fokus pada struktur ODE dan deretnya.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Teorema Fuchs Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan Airy memiliki singularitas di $x=0$ karena koefisien $x$ bernilai nol di sana, padahal koefisien utama $y''$ bernilai $1$.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan relasi rekursi dan dua basis deret kanonik $y_1, y_2$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan secara penuh persamaan luar $a_2 = 0$, rekursi langkah tiga, dan bentuk sigma tertutup bagi $y_1(x)$ serta $y_2(x)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan seluruh prosedur Bab 3 sampai Bab 6 dan Bab 11 pada $y'' - xy = 0$ hingga memverifikasi rumus produk $\prod$.</p>
  <h4>Poin bahasan</h4><p>Rekursi $a_{m+3} = a_m / ((m+3)(m+2))$; penghapusan rantai $n \equiv 2 \pmod 3$; rumus produk untuk $y_1$ dan $y_2$; pengecekan empat suku pertama masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_1(x) = 1 + \frac{x^3}{6} + \frac{x^6}{180} + \frac{x^9}{12960} + \cdots$; $y_2(x) = x + \frac{x^4}{12} + \frac{x^7}{504} + \frac{x^{10}}{45360} + \cdots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $2a_2 = 0$, peroleh $a_{m+2} = a_{m-1}/((m+2)(m+1))$ ($m \ge 1$), pisahkan $(1,0)$ dan $(0,1)$, lalu verifikasi hasil dengan induksi matematika [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek suku ke-4 dari $y_2$: $a_{10} = a_7/(10\cdot 9) = (1/504)/90 = 1/45360$. Uji substitusi balik: $y_2'' = 12 x^2/12 + 42 x^5/504 + 90 x^8/45360 + \cdots = x^2 + x^5/12 + x^8/504 + \cdots = x y_2$, tepat memenuhi persamaan. Latihan: hitung koefisien $x^{12}$ untuk $y_1$ dan $x^{13}$ untuk $y_2$ [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung transformasi integral $\operatorname{Ai}(x)$ berbasis kontur kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak sintesis teknis dari Bab 3 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur faktor penyebut $(m+3)(m+2)$ dengan $(m+3)(m+1)$ akibat lupa menggeser $n$ dari turunan kedua.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan linear dengan fungsi standar $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan basis kanonik buku $y_1, y_2$ dengan pasangan solusi baku DLMF $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan $\operatorname{Ai}(x)$ dan $\operatorname{Bi}(x)$ sebagai kombinasi linear dari $y_1(x)$ dan $y_2(x)$ memakai konstanta nilai di $x=0$ [S4].</p>
  <h4>Poin bahasan</h4><p>Nilai awal $\operatorname{Ai}(0) = 1/(3^{2/3}\Gamma(2/3)) \approx 0{,}355028$ dan $\operatorname{Ai}'(0) = -1/(3^{1/3}\Gamma(1/3)) \approx -0{,}258819$ [S4]; pasangan $\operatorname{Bi}(0) = \sqrt{3}\operatorname{Ai}(0)$ dan $\operatorname{Bi}'(0) = -\sqrt{3}\operatorname{Ai}'(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\operatorname{Ai}(x) = \operatorname{Ai}(0) y_1(x) + \operatorname{Ai}'(0) y_2(x)$; $\operatorname{Bi}(x) = \sqrt{3}[\operatorname{Ai}(0) y_1(x) - \operatorname{Ai}'(0) y_2(x)]$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai konstanta $c_1 = \operatorname{Ai}(0)$ dan $c_2 = \operatorname{Ai}'(0)$ ke dalam solusi umum $y(x) = c_1 y_1(x) + c_2 y_2(x)$ untuk mendapatkan ekspansi deret Airy standar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi nilai $\operatorname{Ai}(0) \approx 0{,}35502805$ dan $\operatorname{Ai}'(0) \approx -0{,}25881940$ [S4]. Maka $\operatorname{Bi}(0) = \sqrt{3}(0{,}35502805) \approx 0{,}61492663$ dan $\operatorname{Bi}'(0) \approx 0{,}44828836$. Latihan: hitung pendekatan $\operatorname{Ai}(0{,}5)$ memakai suku hingga derajat $4$ [S4].</p>
  <h4>Batas Cakupan</h4><p>Asal pemilihan konstanta $\Gamma(1/3)$ dan $\Gamma(2/3)$ agar $\operatorname{Ai}(x) \to 0$ saat $x \to +\infty$ dijelaskan melalui analisis asimtotik di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi deret murni Buku 08 dengan referensi standar global NIST DLMF [S4].</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda $\operatorname{Ai}'(0)$ sehingga menghasilkan kombinasi yang tidak meluruh ke nol saat $x \to +\infty$.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Wronskian konstan dan verifikasi kebebasan linier</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan baik secara aljabar (Abel) maupun nilai awal bahwa $\{\operatorname{Ai}, \operatorname{Bi}\}$ dan $\{y_1, y_2\}$ merupakan basis bebas linier.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $W\{y_1, y_2\}(x) = 1$ dan mengonfirmasi rumus DLMF $W\{\operatorname{Ai}, \operatorname{Bi}\}(x) = 1/\pi$ [S4].</p>
  <h4>Poin bahasan</h4><p>Identitas determinan $2\times 2$ untuk perubahan basis; rumus refleksi Gamma $\Gamma(1/3)\Gamma(2/3) = 2\pi/\sqrt{3}$; kekonstanan Wronskian karena $p(x)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$W\{\operatorname{Ai}, \operatorname{Bi}\} = \operatorname{Ai}(0)\operatorname{Bi}'(0) - \operatorname{Ai}'(0)\operatorname{Bi}(0) = -2\sqrt{3}\operatorname{Ai}(0)\operatorname{Ai}'(0) = \frac{1}{\pi}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\operatorname{Ai}(0)$ dan $\operatorname{Ai}'(0)$ ke dalam determinan, lalu pakai identitas refleksi Euler $\Gamma(1/3)\Gamma(2/3) = \pi/\sin(\pi/3) = 2\pi/\sqrt{3}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek numerik: $-2\sqrt{3}(0{,}35502805)(-0{,}25881940) \approx 3{,}4641016 \times 0{,}09188815 \approx 0{,}3183099 \approx 1/\pi$. Latihan: buktikan $W\{y_1, y_2\}(x) = 1$ langsung dari rumus Abel dan dari determinan perubahan basis [S4].</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan kebebasan linier pada $\mathbb{R}$; pasangan solusi numerik di sektor kompleks mengacu Tabel 9.2(iii) DLMF [S4].</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan tuntas seluruh teori Wronskian dari Bab 6 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2\sqrt{3}$ ketika memfaktorkan determinan perubahan basis dari $(y_1, y_2)$ ke $(\operatorname{Ai}, \operatorname{Bi})$.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi numerik parsial dan batas galat di $x = 1$ dan $x = 2$</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan evaluasi Horner, residu diferensial, dan batas atas ekor geometris dalam satu analisis penutup.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $y_1(1), y_2(1)$ dan $y_1(2), y_2(2)$ hingga derajat $9/10$ beserta batas galat ekor geometris dan kesesuaian terhadap fungsi Airy.</p>
  <h4>Poin bahasan</h4><p>Evaluasi di $x=1$ (sangat cepat) dan $x=2$ (lebih banyak suku); pembanding geometris pada suku positif; verifikasi nilai $y_1(1)$ dan $\operatorname{Ai}(1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $x=1$: $y_1(1) \approx 1 + 1/6 + 1/180 + 1/12960 \approx 1{,}1722994$; batas galat ekor setelah $x^9$ kurang dari $10^{-6}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap suku hingga kontribusinya berada di bawah ambang toleransi $\varepsilon = 10^{-5}$, lalu ikat sisanya dengan deret geometris pembanding (Bab 16B) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x=1$: $y_2(1) \approx 1 + 1/12 + 1/504 + 1/45360 \approx 1{,}0853395$. Dari itu, $\operatorname{Ai}(1) \approx 0{,}35502805(1{,}1722994) - 0{,}25881940(1{,}0853395) \approx 0{,}1352924$ (cocok tajam dengan nilai baku Airy!). Latihan: ulangi evaluasi $y_1(2), y_2(2)$, dan $\operatorname{Ai}(2)$ hingga derajat $12/13$ beserta batas atas galat ekor geometrisnya [S4].</p>
  <h4>Batas Cakupan</h4><p>Menegaskan sekali lagi bahwa untuk $x \ge 4$, pendekatan deret Maclaurin ini sudah rawan pembatalan digit pada $\operatorname{Ai}(x)$ dan harus beralih ke bentuk asimtotik atau solver numerik (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif seluruh Buku 08 dan mengantar pembaca menuju Buku 09 (Titik Singular dan Metode Frobenius).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai pendekatan $S_6(x)$ pada $x=2$ tanpa menghitung batas ekor geometris sehingga meleset pada digit desimal kedua.</p>
  </details>

  <details>
  <summary><h3>F. Jembatan konversi dan transisi dari persamaan Airy ke metode Frobenius</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana persamaan Airy pada peubah besar atau bentuk tertransformasi menjadi jembatan alami menuju titik singular reguler dan fungsi Bessel.</p>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas akhir pendekatan titik biasa pada persamaan Airy dan memetakan transisi menuju kajian titik singular reguler pada Buku 09 serta fungsi Bessel pada Buku 10.</p>
  <h4>Poin bahasan</h4><p>Perbandingan perilaku lokal di $x=0$ terhadap kebutuhan ekspansi di sekitar titik tak hingga; substitusi $u = \frac{2}{3} x^{3/2}$ yang mengaitkan Airy ke persamaan Bessel ordo $\pm 1/3$ tanpa menurunkan teori Bessel; daftar periksa kesiapan pembaca memasuki Buku 09.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik biasa $x_0 = 0$ versus titik singular reguler (indeks $r$ dalam ansatz $x^r \sum a_n x^n$); transformasi variabel bebas $w(z) = z^{1/2} v(\frac{2}{3} z^{3/2})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum beralih ke Buku 09, pastikan tiga keterampilan utama sudah tuntas: (1) menguji keanalitikan $p(x)$ dan $q(x)$, (2) menggeser indeks dan menurunkan relasi rekursi tanpa salah tanda, serta (3) menghitung batas bawah $\rho$ di bidang kompleks [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan persamaan Airy $y'' - xy = 0$ (tidak memiliki singularitas hingga di $\mathbb{C}$) terhadap persamaan Bessel orde $1/3$: $t^2 v'' + t v' + (t^2 - 1/9)v = 0$ yang memiliki titik singular reguler di $t = 0$. Latihan: identifikasi alasan mengapa deret daya biasa gagal di $t=0$ pada persamaan Bessel namun berhasil di $x=0$ pada persamaan Airy [S4].</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh sifat ortogonalitas, nol fungsi Bessel, dan kasus akar indeks Frobenius diserahkan sepenuhnya kepada Buku 09 dan Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 08 dan mengarahkan langsung ke Buku 09 (Titik Singular dan Metode Frobenius).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan substitusi $t = \frac{2}{3} x^{3/2}$ di sekitar $x_0 = 0$ dengan deret daya biasa padahal pangkat pecahan tersebut memicu singularitas titik cabang di $x = 0$.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. Chapter 5, Sections 5.2-5.3 (Series Solutions Near an Ordinary Point). ePub ISBN 978-1-119-37792-4; BRV ISBN 978-1-119-25600-7.</li>
  <li><strong>[S2]</strong> Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning. Chapter 6, Section 6.2 (Solutions About Ordinary Points). ISBN 978-1-305-96572-0.</li>
  <li><strong>[S3]</strong> Simmons, G. F. (2017). <em>Differential Equations with Applications and Historical Notes</em> (3rd ed.). CRC Press / Chapman &amp; Hall. Chapter 5 (Power Series Solutions and Special Functions). ISBN 978-1-4987-0259-1.</li>
  <li><strong>[S4]</strong> NIST Digital Library of Mathematical Functions (DLMF). Section 9.2: <em>Airy's Equation</em>. https://dlmf.nist.gov/9.2</li>
</ul>
