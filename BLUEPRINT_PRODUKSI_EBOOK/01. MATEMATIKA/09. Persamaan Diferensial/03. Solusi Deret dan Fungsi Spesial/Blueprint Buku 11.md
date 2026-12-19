<h1>Persamaan Legendre dan Polinomial Ortogonal</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> persamaan Legendre, polinomial Legendre, bentuk Rodrigues, serta penerapannya pada masalah bersimetri; fungsi Bessel beserta ordonya menjadi milik Buku 10, fungsi ortogonal lanjutannya menjadi milik Buku 12, teori ortogonalitas umumnya menjadi milik rumpun 07.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan bentuk baku dan bentuk Sturm-Liouville persamaan Legendre $(1 - x^2)y'' - 2xy' + \ell(\ell + 1)y = 0$, asal-usulnya pada masalah bersimetri bola, serta titik singular regulernya di $x = \pm 1$.</p>

  <details>
  <summary><h3>A. Bentuk baku dan bentuk swa-adjoin Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan Legendre $(1 - x^2)y'' - 2xy' + \ell(\ell + 1)y = 0$ dan mengubahnya ke bentuk Sturm-Liouville $\frac{d}{dx}[(1 - x^2)y'] + \ell(\ell + 1)y = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter derajat $\ell$ (umumnya bilangan bulat tak negatif $n = 0, 1, 2, \dots$).</li>
    <li>Selang baku $x \in [-1, 1]$ terkait substitusi $x = \cos\theta$.</li>
    <li>Bentuk swa-adjoin (Sturm-Liouville) dengan bobot $w(x) = 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Legendre berparameter $\ell$ berbentuk $(1 - x^2)y'' - 2xy' + \ell(\ell + 1)y = 0$, setara dengan $\frac{d}{dx}[(1 - x^2)y'] + \ell(\ell + 1)y = 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengubah bentuk baku ke Sturm-Liouville:</p>
  <ol>
    <li>Amati bahwa turunan dari $(1 - x^2)$ adalah tepat $-2x$.</li>
    <li>Gabungkan $(1 - x^2)y'' - 2xy'$ memakai aturan hasil kali menjadi $[(1 - x^2)y']'$.</li>
    <li>Catat nilai eigen $\lambda = \ell(\ell + 1)$ dan fungsi bobot $w(x) = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 2$, persamaan menjadi $(1 - x^2)y'' - 2xy' + 6y = 0$ atau $[(1 - x^2)y']' + 6y = 0$. Uji $y = \frac{1}{2}(3x^2 - 1)$: $y' = 3x$, $(1-x^2)y' = 3x - 3x^3$, turunannya $3 - 9x^2$, dan $(3 - 9x^2) + 6(\frac{3}{2}x^2 - \frac{1}{2}) = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis bentuk swa-adjoin untuk $\ell = 0, 1, 3$.</li>
    <li>Tunjukkan $y = x$ memenuhi persamaan Legendre $\ell = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan bentuk persamaan; penurunan solusi deret dikerjakan pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi munculnya persamaan ini dalam koordinat bola (subbab B) dan bukti ortogonalitas (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menuliskan $\ell^2$ alih-alih $\ell(\ell + 1)$ pada koefisien $y$.</p>

  </details>

  <details>
  <summary><h3>B. Munculnya persamaan Legendre pada simetri bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan Legendre dari bagian sudut $\theta$ persamaan Laplace dalam koordinat bola untuk kasus simetri sumbu (independen $\phi$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Laplace $\nabla^2 u = 0$ bersimetri azimutal.</li>
    <li>Pemisahan variabel $u(r, \theta) = R(r)\Theta(\theta)$.</li>
    <li>Substitusi $x = \cos\theta$ yang mengubah $\theta \in [0, \pi]$ menjadi $x \in [-1, 1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagian polar persamaan Laplace bersimetri sumbu $\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \ell(\ell + 1)\Theta = 0$ berubah menjadi persamaan Legendre lewat $x = \cos\theta$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga langkah transformasi:</p>
  <ol>
    <li>Tetapkan $x = \cos\theta$ sehingga $dx = -\sin\theta\,d\theta$ dan $\sin^2\theta = 1 - x^2$.</li>
    <li>Gunakan aturan rantai $\frac{d}{d\theta} = -\sin\theta\frac{d}{dx}$.</li>
    <li>Substitusikan ke persamaan polar hingga diperoleh $\frac{d}{dx}[(1 - x^2)\frac{d\Theta}{dx}] + \ell(\ell + 1)\Theta = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $\theta = 0$ (kutub utara) dan $\theta = \pi$ (kutub selatan), diperoleh $x = 1$ dan $x = -1$. Keterbatasan fisis potensial $u(r, \theta)$ di kedua kutub inilah yang memaksa $\ell$ menjadi bilangan bulat tak negatif $n$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $\frac{1}{\sin\theta}\frac{d}{d\theta}(\sin\theta\frac{d\Theta}{d\theta}) = (1 - x^2)\frac{d^2\Theta}{dx^2} - 2x\frac{d\Theta}{dx}$.</li>
    <li>Tentukan nilai $x$ pada ekuator $\theta = \pi/2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ketergantungan azimutal $e^{im\phi}$ menghasilkan persamaan terasosiasi (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan persamaan abstrak subbab A dengan aplikasi potensial bola pada Bab 15 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa selang sudut $\theta \in [0, \pi]$ terpetakan ke $x \in [-1, 1]$, bukan $[0, 1]$.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali titik biasa dan titik singular reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $x = 0$ adalah titik biasa dengan jari-jari konvergensi $R = 1$, sedangkan $x = \pm 1$ adalah titik singular reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan $(1 - x^2)$ menghasilkan $p(x) = \frac{-2x}{1 - x^2}$ dan $q(x) = \frac{\ell(\ell+1)}{1 - x^2}$.</li>
    <li>Jarak dari $x = 0$ ke singularitas terdekat $x = \pm 1$ adalah $1$.</li>
    <li>Keterbatasan solusi deret di $x = \pm 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bentuk baku $y'' + p(x)y' + q(x)y = 0$, $p(x) = \frac{-2x}{1 - x^2}$ dan $q(x) = \frac{\ell(\ell+1)}{1 - x^2}$ analitik di $|x| < 1$ namun singular di $x = \pm 1$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji titik singular:</p>
  <ol>
    <li>Bagi seluruh suku dengan $(1 - x^2)$.</li>
    <li>Cek analitisitas di $x = 0$: penyebut $1 \neq 0$, jadi titik biasa.</li>
    <li>Kalikan $p(x)$ dengan $(x - 1)$ dan $q(x)$ dengan $(x - 1)^2$: keduanya tetap analitik di $x = 1$, sehingga $x = 1$ titik singular reguler.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di $x = 1$: $(x - 1)p(x) = \frac{2x}{x + 1} \to 1$ dan $(x - 1)^2 q(x) = \frac{-\ell(\ell+1)(x-1)}{x + 1} \to 0$. Keduanya berhingga, sehingga $x = \pm 1$ titik singular reguler.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan uji yang sama di titik $x = -1$.</li>
    <li>Jelaskan mengapa deret pangkat di sekitar $x = 0$ umumnya hanya konvergen pada $(-1, 1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis metode Frobenius umum dipelajari di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa di Bab 2 deret dipotong menjadi polinom agar konvergen di $x = \pm 1$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $x = \pm 1$ titik biasa karena tidak ada fungsi logaritma pada persamaan awalnya.</p>

  </details>

  <details>
  <summary><h3>D. Menguji derajat dan paritas solusi awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi bahwa persamaan Legendre invarian terhadap refleksi $x \to -x$, sehingga memiliki satu solusi genap dan satu solusi ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat simetri operator $L[y(-x)] = L[y](-x)$.</li>
    <li>Polinomial $P_n(x)$ memenuhi $P_n(-x) = (-1)^n P_n(x)$.</li>
    <li>Normalisasi baku $P_n(1) = 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $(1 - x^2)$ genap dan $-2xy'$ juga mempertahankan paritas fungsi, solusi dasar terpecah bersih menjadi satu deret genap dan satu deret ganjil. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji paritas:</p>
  <ol>
    <li>Substitusi $u(x) = y(-x)$, sehingga $u'(x) = -y'(-x)$ dan $u''(x) = y''(-x)$.</li>
    <li>Periksa apakah persamaan kembali persis sama.</li>
    <li>Tentukan apakah $P_n$ genap ($n$ genap) atau ganjil ($n$ ganjil).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 2$, $P_2(x) = \frac{1}{2}(3x^2 - 1)$ genap ($P_2(-x) = P_2(x)$) dan $P_2(1) = 1$. Untuk $n = 3$, $P_3(x) = \frac{1}{2}(5x^3 - 3x)$ ganjil ($P_3(-x) = -P_3(x)$) dan $P_3(1) = 1$, sehingga $P_3(-1) = -1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Periksa nilai $P_n(1)$ dan $P_n(-1)$ untuk $n = 0, 1, 2, 3$.</li>
    <li>Buktikan bahwa jika $y(x)$ solusi $\ell = 3$, maka $y(-x)$ juga solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat paritas ini akan mempercepat integrasi ortogonalitas di Bab 6 dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri persamaan ke paritas polinom tingkat rendah di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $P_3(-1) = +1$ padahal $n = 3$ ganjil sehingga harus $-1$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memeriksa solusi polinom derajat kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi dengan substitusi langsung bahwa suatu polinom memenuhi persamaan Legendre dan menetapkan parameter $\ell$-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencocokkan koefisien pangkat tertinggi $x^n$.</li>
    <li>Menguji seluruh suku derajat rendah.</li>
    <li>Memastikan faktor normalisasi $P_n(1) = 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y(x) = a_n x^n + \dots + a_0$ memenuhi $(1 - x^2)y'' - 2xy' + \lambda y = 0$ dengan $a_n \neq 0$, koefisien $x^n$ wajib memberi $\lambda = n(n + 1)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi:</p>
  <ol>
    <li>Hitung $y'$ dan $y''$.</li>
    <li>Substitusi ke $(1 - x^2)y'' - 2xy' + \lambda y$.</li>
    <li>Samakan koefisien $x^n$ dengan nol untuk memperoleh $\lambda$, lalu pastikan sisa koefisien juga nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Diberikan $y = 5x^3 - 3x$. Maka $y' = 15x^2 - 3$, $y'' = 30x$. Substitusi: $(1-x^2)(30x) - 2x(15x^2 - 3) + \lambda(5x^3 - 3x) = (-60 + 5\lambda)x^3 + (36 - 3\lambda)x = 0 \implies \lambda = 12 = 3(4)$, jadi $n = 3$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai $\lambda$ dan $n$ sehingga $y = 35x^4 - 30x^2 + 3$ memenuhi persamaan Legendre.</li>
    <li>Normalisasi polinom tersebut agar $y(1) = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi sistematis lewat rumus Rodrigues dilakukan pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun intuisi koefisien sebelum menurunkan relasi rekursi Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan tanda minus pada $-x^2 y''$ saat mengumpulkan suku $x^n$.</p>

  </details>

  <details>
  <summary><h3>F. Uji batas derajat solusi terbatas pada kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kualitatif mengapa hanya nilai eigen $\lambda = n(n + 1)$ ($n \in \mathbb{Z}_{\geq 0}$) yang menghasilkan solusi terbatas di $x = \pm 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah nilai batas singular di $x = \pm 1$.</li>
    <li>Deret tak hingga divergen logaritmik di $x = \pm 1$.</li>
    <li>Pemotongan deret menjadi polinom derajat $n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Legendre memiliki solusi tak nol yang terbatas di kedua ujung $x = \pm 1$ jika dan hanya jika parameter $\ell$ merupakan bilangan bulat tak negatif $n$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memeriksa syarat nilai eigen:</p>
  <ol>
    <li>Cek apakah $\lambda = \ell(\ell + 1)$ dapat ditulis sebagai $n(n + 1)$ dengan $n \in \{0, 1, 2, \dots\}$.</li>
    <li>Selesaikan $n^2 + n - \lambda = 0$ dan periksa apakah akar positifnya bulat.</li>
    <li>Jika tidak bulat, tidak ada solusi polinom; kedua solusi bebas linier meledak di $x = \pm 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\lambda = 20$, $n(n+1) = 20 \implies n = 4$ (bilangan bulat, ada solusi terbatas $P_4(x)$). Untuk $\lambda = 10$, $n = \frac{-1 + \sqrt{41}}{2} \approx 2{,}70$ (bukan bulat, solusi deret tak terbatas di $x = \pm 1$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji apakah $\lambda = 6, 15, 30, 42$ menghasilkan solusi terbatas di $[-1, 1]$.</li>
    <li>Tentukan derajat polinom untuk setiap $\lambda$ yang lolos.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti divergensi fungsi $Q_n(x)$ dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan memotivasi penurunan deret pangkat di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bilangan positif $\lambda > 0$ selalu punya solusi polinom Legendre.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Solusi deret Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan relasi rekursi dua-langkah $a_{k+2} = -\frac{(\ell - k)(\ell + k + 1)}{(k + 2)(k + 1)} a_k$ dari substitusi deret pangkat di sekitar $x = 0$ dan menunjukkan syarat pemotongan deret menjadi polinom.</p>

  <details>
  <summary><h3>A. Substitusi deret pangkat di sekitar titik biasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekursi $a_{k+2} = -\frac{(\ell - k)(\ell + k + 1)}{(k + 2)(k + 1)} a_k$ dari ansatz $y = \sum_{k=0}^\infty a_k x^k$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $y' = \sum k a_k x^{k-1}$ dan $y'' = \sum k(k-1) a_k x^{k-2}$.</li>
    <li>Pergeseran indeks agar semua suku memuat $x^k$.</li>
    <li>Penyelarasan koefisien $x^k$ menjadi nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi deret pangkat $y(x) = \sum_{k=0}^\infty a_k x^k$ ke persamaan Legendre menghasilkan relasi rekursi $a_{k+2} = -\frac{(\ell - k)(\ell + k + 1)}{(k + 2)(k + 1)} a_k$ untuk setiap $k \geq 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan:</p>
  <ol>
    <li>Tulis $y'' - x^2 y'' - 2xy' + \ell(\ell + 1)y = 0$.</li>
    <li>Geser indeks $y''$ dengan $k \to k + 2$ sehingga koefisien $x^k$ adalah $(k+2)(k+1)a_{k+2}$.</li>
    <li>Gabungkan suku lain pada $x^k$: $[\ell(\ell+1) - k(k+1)]a_k = (\ell - k)(\ell + k + 1)a_k$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $k = 0$: $a_2 = -\frac{\ell(\ell+1)}{2} a_0$. Untuk $k = 1$: $a_3 = -\frac{(\ell-1)(\ell+2)}{6} a_1$. Perhatikan bahwa $a_k$ melompat 2 indeks sehingga memisahkan suku genap dan ganjil.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung ekspresi $a_4$ dalam $a_0$ dan $a_5$ dalam $a_1$.</li>
    <li>Faktorkan $\ell(\ell+1) - k(k+1)$ untuk memastikan sama dengan $(\ell-k)(\ell+k+1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi di sekitar titik singular $x = \pm 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan sifat titik biasa Bab 1.C menjadi rumus koefisien eksplisit.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda minus pada suku $-k(k-1) - 2k = -k(k+1)$.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan solusi deret genap dan deret ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis solusi umum pada $(-1, 1)$ sebagai $y(x) = a_0 y_1(x) + a_1 y_2(x)$ dengan $y_1$ deret genap dan $y_2$ deret ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien genap hanya bergantung pada $a_0$.</li>
    <li>Koefisien ganjil hanya bergantung pada $a_1$.</li>
    <li>Kebebasan linier $y_1$ dan $y_2$ dari Wronskian $W(0) = 1 \neq 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum persamaan Legendre di $(-1, 1)$ adalah $y(x) = a_0 y_1(x) + a_1 y_2(x)$ dengan $y_1(x) = 1 - \frac{\ell(\ell+1)}{2!}x^2 + \frac{(\ell-2)\ell(\ell+1)(\ell+3)}{4!}x^4 - \dots$ dan $y_2(x) = x - \frac{(\ell-1)(\ell+2)}{3!}x^3 + \dots$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan:</p>
  <ol>
    <li>Tetapkan $a_0 = 1, a_1 = 0$ untuk memperoleh $y_1(x)$.</li>
    <li>Tetapkan $a_0 = 0, a_1 = 1$ untuk memperoleh $y_2(x)$.</li>
    <li>Pastikan kedua deret berjari-jari konvergensi $R = 1$ memakai uji rasio.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji rasio pada $y_1$: $\lim_{k\to\infty} \left|\frac{a_{k+2} x^{k+2}}{a_k x^k}\right| = \lim_{k\to\infty} \left|\frac{(k-\ell)(k+\ell+1)}{(k+2)(k+1)}\right| |x|^2 = |x|^2 < 1 \iff |x| < 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tuliskan tiga suku pertama $y_1(x)$ dan $y_2(x)$ untuk $\ell = 1/2$.</li>
    <li>Buktikan $W(y_1, y_2)(0) = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi tepat di ujung $x = \pm 1$ dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan pasangan solusi bebas linier yang mendasari $P_n$ dan $Q_n$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan koefisien $a_0$ ke suku $x^3$.</p>

  </details>

  <details>
  <summary><h3>C. Syarat pemotongan deret menjadi polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa jika $\ell = n \in \mathbb{Z}_{\geq 0}$, tepat satu dari $y_1$ atau $y_2$ berhenti di derajat $n$ sementara yang lain tetap deret tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembilang $(\ell - k) = 0$ ketika $k = n$ menyebabkan $a_{n+2} = a_{n+4} = \dots = 0$.</li>
    <li>Jika $n$ genap, $y_1$ menjadi polinom dan $y_2$ tetap tak hingga.</li>
    <li>Jika $n$ ganjil, $y_2$ menjadi polinom dan $y_1$ tetap tak hingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\ell = n \in \mathbb{Z}_{\geq 0}$, faktor $(n - k)$ lenyap saat $k = n$, sehingga deret dengan paritas sama dengan $n$ terpotong menjadi polinom derajat tepat $n$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemotongan:</p>
  <ol>
    <li>Substitusi $\ell = n$ ke relasi rekursi.</li>
    <li>Hitung koefisien hingga $k = n$ untuk deret berparitas sama.</li>
    <li>Verifikasi $a_{n+2} = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 3$ (ganjil), $y_2$ memiliki $a_1 = 1$, $a_3 = -\frac{(2)(5)}{6} = -\frac{5}{3}$, dan $a_5 = -\frac{(3-3)(3+4)}{20} a_3 = 0$. Maka $y_2(x) = x - \frac{5}{3}x^3$, yang bila dinormalkan menjadi $P_3(x) = \frac{1}{2}(5x^3 - 3x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Potong deret yang sesuai untuk $n = 2$ dan normalkan hingga $P_2(1) = 1$.</li>
    <li>Tunjukkan $a_4, a_6$ tidak nol pada $y_1$ saat $n = 3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Deret yang tidak berhenti akan diidentifikasi sebagai fungsi jenis kedua $Q_n$ di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari solusi deret umum ke tabel polinomial Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kedua deret $y_1$ dan $y_2$ berhenti ketika $\ell = n$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung koefisien ekspansi eksplisit dari bawah ke atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien eksplisit $a_k$ dan menormalisasi $P_n(x)$ sehingga $P_n(1) = 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih $a_0$ atau $a_1$ agar koefisien akhir sederhana.</li>
    <li>Membagi seluruh polinom dengan nilainya di $x = 1$.</li>
    <li>Memeriksa nilai di $x = 0$ untuk $n$ genap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Legendre $P_n(x)$ adalah kelipatan unik dari solusi polinom derajat $n$ yang memenuhi syarat normalisasi $P_n(1) = 1$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah normalisasi:</p>
  <ol>
    <li>Bangun polinom sementara $p(x)$ dengan menetapkan $a_0 = 1$ (genap) atau $a_1 = 1$ (ganjil).</li>
    <li>Evaluasi $p(1)$ sebagai jumlah semua koefisien.</li>
    <li>Definisikan $P_n(x) = p(x) / p(1)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 2$, $y_1(x) = 1 - 3x^2$. Evaluasi $y_1(1) = 1 - 3 = -2$. Maka $P_2(x) = \frac{1 - 3x^2}{-2} = \frac{1}{2}(3x^2 - 1)$. Nilai $P_2(0) = -\frac{1}{2}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan prosedur yang sama untuk $n = 4$ mulai dari $a_0 = 1$ hingga diperoleh $P_4(x) = \frac{1}{8}(35x^4 - 30x^2 + 3)$.</li>
    <li>Verifikasi $P_4(1) = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup Rodrigues yang lebih cepat disajikan di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan rumus eksak yang dicatat pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan tanda negatif $y_1(1) = -2$, sehingga memperoleh $P_2(1) = -1$.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa konvergensi dan laju perubahan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa suku terakhir polinom dan memastikan tanda koefisien selalu bergantian ($+, -, +, -$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebab tanda bergantian: faktor $-(\ell - k)(\ell + k + 1) < 0$ untuk $k < \ell$.</li>
    <li>Sifat bahwa $P_n(x)$ hanya memuat pangkat se-paritas $n$.</li>
    <li>Uji jumlah koefisien $= 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $k < n$, faktor $-(n - k)(n + k + 1)$ selalu negatif, sehingga koefisien berurutan dalam $P_n(x)$ selalu berganti tanda. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat 3 detik:</p>
  <ol>
    <li>Pastikan semua pangkat $x$ memiliki paritas sama dengan $n$.</li>
    <li>Pastikan tanda koefisien selalu selang-seling.</li>
    <li>Pastikan jumlah seluruh koefisien sama dengan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $P_4(x) = \frac{35}{8}x^4 - \frac{30}{8}x^2 + \frac{3}{8}$: semua pangkat genap (lolos), tanda $+, -, +$ (lolos), dan $\frac{35 - 30 + 3}{8} = \frac{8}{8} = 1$ (lolos).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Audit $P_5(x) = \frac{63}{8}x^5 - \frac{70}{8}x^3 + \frac{15}{8}x$ dengan 3 cek di atas.</li>
    <li>Temukan salah tanda pada klaim $\frac{1}{2}(5x^3 + 3x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 sebelum katalog polinom tingkat rendah Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi sebelum memakai $P_0..P_4$ secara berulang di seluruh bab.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membulatkan pecahan rasional koefisien sehingga jumlahnya tidak tepat $1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Polinomial Legendre tingkat rendah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengeksplorasi secara rinci bentuk eksplisit, grafik, akar, dan nilai khusus polinomial Legendre $P_0(x)$ hingga $P_4(x)$.</p>

  <details>
  <summary><h3>A. Bentuk eksplisit tingkat nol sampai empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menggunakan secara tepat $P_0, P_1, P_2, P_3, P_4$ beserta ekspresi monom kebalikannya ($1, x, x^2, x^3, x^4$ dalam $P_n$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$P_0(x) = 1$, $P_1(x) = x$, $P_2(x) = \frac{1}{2}(3x^2 - 1)$.</li>
    <li>$P_3(x) = \frac{1}{2}(5x^3 - 3x)$, $P_4(x) = \frac{1}{8}(35x^4 - 30x^2 + 3)$.</li>
    <li>Inversi cepat: $x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2$ dan $x^3 = \frac{3}{5}P_1 + \frac{2}{5}P_3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima polinomial Legendre pertama adalah $P_0 = 1$, $P_1 = x$, $P_2 = \frac{1}{2}(3x^2 - 1)$, $P_3 = \frac{1}{2}(5x^3 - 3x)$, dan $P_4 = \frac{1}{8}(35x^4 - 30x^2 + 3)$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membalik monom ke basis Legendre:</p>
  <ol>
    <li>Tulis $x^n$ sebagai kombinasi linier $P_n$ dan polinom berderajat lebih rendah se-paritas.</li>
    <li>Samakan koefisien $x^n$ terlebih dahulu.</li>
    <li>Kurangkan dan cocokkan sisa suku hingga derajat nol atau satu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $x^2$: koefisien $P_2$ adalah $\frac{2}{3}$ karena $\frac{2}{3}(\frac{3}{2}x^2 - \frac{1}{2}) = x^2 - \frac{1}{3}$. Sisanya $+\frac{1}{3} = \frac{1}{3}P_0$, sehingga $x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $x^3 = \frac{3}{5}P_1 + \frac{2}{5}P_3$.</li>
    <li>Nyatakan $f(x) = 6x^2 + 4x - 1$ sebagai kombinasi linier $P_0, P_1, P_2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Derajat 5 ke atas dirangkum pada tabel Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Modal aljabar tercepat untuk perluasan fungsi Bab 8 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membalik $x^2$ menjadi $\frac{2}{3}P_2 - \frac{1}{3}P_0$ (tanda konstanta harus $+$).</p>

  </details>

  <details>
  <summary><h3>B. Akar real sederhana pada selang (-1, 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akar eksak $P_1, P_2, P_3$ dan menjelaskan mengapa semua akar $P_n$ real, berbeda, dan terletak di dalam $(-1, 1)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $P_1$: $x = 0$.</li>
    <li>Akar $P_2$: $x = \pm 1/\sqrt{3} \approx \pm 0{,}5774$.</li>
    <li>Akar $P_3$: $x = 0, \pm \sqrt{3/5} \approx \pm 0{,}7746$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinomial Legendre $P_n(x)$ memiliki tepat $n$ akar real berbeda yang semuanya terletak di selang terbuka $(-1, 1)$ dan saling berselingan (interlacing) dengan akar $P_{n+1}(x)$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari akar eksak $n \leq 4$:</p>
  <ol>
    <li>Faktorkan $x$ bila $n$ ganjil.</li>
    <li>Ubah persamaan derajat 4 genap menjadi kuadrat dalam $u = x^2$.</li>
    <li>Periksa seluruh akar berada di $(-1, 1)$ dan simetris terhadap $0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $P_4(x) = 0$: $35u^2 - 30u + 3 = 0 \implies u = \frac{15 \pm \sqrt{120}}{35} = \frac{15 \pm 2\sqrt{30}}{35}$. Jadi keempat akarnya adalah $\pm\sqrt{\frac{15 - 2\sqrt{30}}{35}} \approx \pm 0{,}3400$ dan $\pm\sqrt{\frac{15 + 2\sqrt{30}}{35}} \approx \pm 0{,}8611$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung akar eksak $P_2$ dan $P_3$.</li>
    <li>Periksa apakah akar $P_2$ ($\pm 0{,}5774$) benar-benar terletak di antara akar $P_3$ ($0, \pm 0{,}7746$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori kuadratur Gauss-Legendre hanya disinggung sepintas.</p>

  <h4>Keterkaitan</h4>
  <p>Memahami garis nodal (titik nol) pada potensial bola Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $x = \pm 1$ adalah akar $P_n$; sebenarnya $P_n(1) = 1$ dan $P_n(-1) = (-1)^n$.</p>

  </details>

  <details>
  <summary><h3>C. Nilai khusus di x = 1, x = -1, dan x = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $P_n(1)$, $P_n(-1)$, dan $P_n(0)$ tanpa membangun polinom lengkapnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$P_n(1) = 1$ untuk semua $n$.</li>
    <li>$P_n(-1) = (-1)^n$.</li>
    <li>$P_{2m+1}(0) = 0$ dan $P_{2m}(0) = (-1)^m \frac{(2m)!}{2^{2m}(m!)^2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai di tiga titik istimewa: $P_n(1) = 1$, $P_n(-1) = (-1)^n$, $P_{2m+1}(0) = 0$, dan $P_{2m}(0) = \frac{(-1)^m (2m-1)!!}{(2m)!!}$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi cepat:</p>
  <ol>
    <li>Gunakan paritas untuk $P_n(0)$ saat $n$ ganjil.</li>
    <li>Untuk $n = 2m$, kalikan rasio ganjil per genap $(-1)^m \frac{1 \cdot 3 \cdots (2m-1)}{2 \cdot 4 \cdots (2m)}$.</li>
    <li>Cocokkan dengan suku konstanta polinom bila diketahui.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 4$ ($m = 2$): $P_4(0) = (-1)^2 \frac{1 \cdot 3}{2 \cdot 4} = +\frac{3}{8}$. Cocok persis dengan suku konstanta $P_4(x) = \frac{1}{8}(35x^4 - 30x^2 + 3)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $P_6(0)$ tanpa mengekspansikan $P_6(x)$.</li>
    <li>Cocokkan dengan suku konstanta $-\frac{5}{16}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi di titik arbitrer dilakukan dengan rekursi Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat cek cepat bagi rumus Rodrigues dan perluasan fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor tanda $(-1)^m$ pada $P_2(0) = -\frac{1}{2}$ dan $P_6(0) = -\frac{5}{16}$.</p>

  </details>

  <details>
  <summary><h3>D. Batas amplitudo |P_n(x)| <= 1 pada [-1, 1]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ketaksamaan $|P_n(x)| \leq 1$ untuk menaksir batas atas galat pemotongan deret di $[-1, 1]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai maksimum $|P_n(x)|$ pada $[-1, 1]$ tepat $1$, dicapai di ujung $x = \pm 1$.</li>
    <li>Di luar $[-1, 1]$, $|P_n(x)|$ tumbuh sangat cepat sebagai $O(|x|^n)$.</li>
    <li>Kegunaan untuk mengestimasi batas atas deret $\sum |c_n|$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $n \geq 0$ dan setiap $x \in [-1, 1]$, berlaku $|P_n(x)| \leq 1$, dengan kesamaan hanya di $x = \pm 1$ (untuk $n \geq 1$). <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir batas atas:</p>
  <ol>
    <li>Pastikan argumen $x$ berada di dalam $[-1, 1]$.</li>
    <li>Ganti tiap $|P_n(x)|$ dengan $1$.</li>
    <li>Jumlahkan nilai mutlak koefisien $|c_n|$ untuk batas atas seragam.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $P_2(x) = \frac{1}{2}(3x^2 - 1)$: nilai minimum di $x = 0$ adalah $-\frac{1}{2}$, nilai maksimum di $x = \pm 1$ adalah $+1$, sehingga $|P_2(x)| \leq 1$. Namun di $x = 2$, $P_2(2) = \frac{11}{2} = 5{,}5 > 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Cari nilai maksimum dan minimum $P_3(x)$ pada $[-1, 1]$ dengan turunan $P_3'(x) = 0$.</li>
    <li>Tentukan batas $|P_3(x)|$ untuk $x \in [-1, 1]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asimtotik Laplace-Heine di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan penaksiran galat pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan $|P_n(x)| \leq 1$ di luar $[-1, 1]$, misalnya untuk $x = 2$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengubah polinom ke basis Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah sembarang polinom derajat $\leq 3$ menjadi kombinasi linier $P_0, P_1, P_2, P_3$ tanpa integrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik tabel monom $1, x, x^2, x^3$.</li>
    <li>Pengelompokan koefisien tiap $P_k$.</li>
    <li>Verifikasi pada dua titik uji ($x = 0$ dan $x = 1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\{P_0, P_1, \dots, P_n\}$ membentuk basis ruang polinom berderajat $\leq n$, setiap polinom memiliki representasi unik $f(x) = \sum_{k=0}^n c_k P_k(x)$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi aljabar:</p>
  <ol>
    <li>Ganti $x^2 \to \frac{1}{3}P_0 + \frac{2}{3}P_2$ dan $x^3 \to \frac{3}{5}P_1 + \frac{2}{5}P_3$.</li>
    <li>Gabungkan seluruh koefisien yang mengalikan $P_k$ sama.</li>
    <li>Uji hasil pada $x = 1$ (jumlah $c_k$ harus sama dengan $f(1)$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = 5x^3 + 3x^2 - 2x + 1$: substitusi memberi $5(\frac{3}{5}P_1 + \frac{2}{5}P_3) + 3(\frac{1}{3}P_0 + \frac{2}{3}P_2) - 2P_1 + P_0 = 2P_0 + P_1 + 2P_2 + 2P_3$. Uji $x = 1$: $2+1+2+2 = 7 = 5+3-2+1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Ubah $f(x) = 10x^3 - 6x^2 + 4$ ke basis Legendre.</li>
    <li>Uji kembali hasil pada $x = -1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode integral ortogonal untuk fungsi non-polinom dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mempercepat pengerjaan Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek $x = 1$ yang langsung menangkap kesalahan penjumlahan koefisien.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Rumus Rodrigues</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan rumus tertutup Rodrigues $P_n(x) = \frac{1}{2^n n!} \frac{d^n}{dx^n}[(x^2 - 1)^n]$ untuk membangun polinomial Legendre berderajat berapa pun sekaligus membuktikan sifat ortogonalitasnya.</p>

  <details>
  <summary><h3>A. Pernyataan dan penurunan rumus Rodrigues</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus Rodrigues $P_n(x) = \frac{1}{2^n n!} \frac{d^n}{dx^n}[(x^2 - 1)^n]$ dan membuktikan bahwa hasilnya memenuhi persamaan Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pembangkit turunan $v(x) = (x^2 - 1)^n$ memenuhi $(x^2 - 1)v' = 2nxv$.</li>
    <li>Aturan Leibniz untuk turunan ke-$(n+1)$.</li>
    <li>Faktor normalisasi $\frac{1}{2^n n!}$ memastikan $P_n(1) = 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Rodrigues menyatakan $P_n(x) = \frac{1}{2^n n!} \frac{d^n}{dx^n}\left[(x^2 - 1)^n\right]$ untuk setiap bilangan bulat $n \geq 0$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi dengan teorema Leibniz:</p>
  <ol>
    <li>Tetapkan $v = (x^2 - 1)^n$ sehingga $(x^2 - 1)v' - 2nxv = 0$.</li>
    <li>Turunkan persamaan tersebut sebanyak $n + 1$ kali memakai aturan Leibniz.</li>
    <li>Tulis $y = v^{(n)}$ hingga diperoleh $(1 - x^2)y'' - 2xy' + n(n + 1)y = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 2$: $v = (x^2 - 1)^2 = x^4 - 2x^2 + 1$. Turunan pertama $v' = 4x^3 - 4x$; turunan kedua $v'' = 12x^2 - 4$. Bagi dengan $2^2 \cdot 2! = 8$: $P_2(x) = \frac{12x^2 - 4}{8} = \frac{1}{2}(3x^2 - 1)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan rumus Rodrigues untuk menurunkan $P_3(x)$ dari $(x^2 - 1)^3$.</li>
    <li>Hitung faktor normalisasi $\frac{1}{2^n n!}$ untuk $n = 4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus Rodrigues untuk Hermite dan Laguerre dibahas di Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan rumus tertutup untuk koefisien Bab 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $(1 - x^2)^n$ alih-alih $(x^2 - 1)^n$ sehingga salah tanda $(-1)^n$.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung koefisien tertinggi dan derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien suku tertinggi $x^n$ pada $P_n(x)$ langsung dari turunan ke-$n$ monom $x^{2n}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tertinggi $(x^2 - 1)^n$ adalah $x^{2n}$.</li>
    <li>Turunan ke-$n$ dari $x^{2n}$ adalah $\frac{(2n)!}{n!} x^n$.</li>
    <li>Koefisien tertinggi $P_n(x)$ adalah $\frac{(2n)!}{2^n (n!)^2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari rumus Rodrigues, koefisien pangkat tertinggi $x^n$ dalam $P_n(x)$ adalah $k_n = \frac{(2n)!}{2^n (n!)^2}$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat mencari koefisien tertinggi:</p>
  <ol>
    <li>Turunkan $x^{2n}$ sebanyak $n$ kali: $2n(2n-1)\cdots(n+1) x^n$.</li>
    <li>Bagi dengan $2^n n!$.</li>
    <li>Sederhanakan faktorial untuk mendapatkan pecahan terkecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 3$: $k_3 = \frac{6!}{2^3 (3!)^2} = \frac{720}{8 \times 36} = \frac{5}{2}$, sesuai suku $\frac{5}{2}x^3$ pada $P_3(x)$. Untuk $n = 4$: $k_4 = \frac{8!}{16 \times 576} = \frac{35}{8}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $k_5$ dan cocokkan dengan $P_5(x) = \frac{63}{8}x^5 - \frac{35}{4}x^3 + \frac{15}{8}x$.</li>
    <li>Tunjukkan rasio $k_{n+1}/k_n = \frac{2n+1}{n+1}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ekspansi binomial penuh untuk derajat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam pembuktian relasi rekursi Bab 5 dan norma Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa kuadrat pada $(n!)^2$ di penyebut $k_n$.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan P_n(1) = 1 langsung dari Rodrigues</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $P_n(1) = 1$ dengan memfaktorkan $(x^2 - 1)^n = (x - 1)^n(x + 1)^n$ dan menerapkan aturan Leibniz di $x = 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap suku yang masih menyisakan faktor $(x - 1)$ bernilai nol saat $x = 1$.</li>
    <li>Hanya satu suku bertahan: $n! (x + 1)^n$.</li>
    <li>Substitusi $x = 1$ memberi $n! \cdot 2^n$, tepat membatalkan penyebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi Rodrigues di $x = 1$ hanya menyisakan suku $j = n$ pada aturan Leibniz: $\left.\frac{d^n}{dx^n}[(x-1)^n (x+1)^n]\right|_{x=1} = n! \cdot 2^n$, sehingga $P_n(1) = 1$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian:</p>
  <ol>
    <li>Tulis $(x^2 - 1)^n = (x - 1)^n (x + 1)^n$.</li>
    <li>Terapkan aturan Leibniz untuk turunan ke-$n$.</li>
    <li>Substitusi $x = 1$; semua suku dengan turunan $(x - 1)^n$ berorde $< n$ otomatis nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 2$: $\frac{d^2}{dx^2}[(x-1)^2 (x+1)^2] = 2(x+1)^2 + 4(x-1)(x+1) + 2(x-1)^2$. Di $x = 1$, hanya suku pertama tersisa: $2(2)^2 = 8$. Bagi dengan $2^2 \cdot 2! = 8 \implies P_2(1) = 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan argumen serupa di $x = -1$ untuk membuktikan $P_n(-1) = (-1)^n$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian analitik sifat ujung.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan bukti eksak atas klaim normalisasi Bab 1.D dan 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa turunan ke-$n$ dari $(x - 1)^n$ bernilai $n!$, bukan $1$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung integral dengan integrasi parsial berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $\int_{-1}^1 f(x) P_n(x)\,dx = \frac{(-1)^n}{2^n n!} \int_{-1}^1 f^{(n)}(x) (x^2 - 1)^n\,dx$ memakai Rodrigues.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh suku batas $[(x^2 - 1)^k]$ lenyap di $x = \pm 1$ untuk $k \geq 1$.</li>
    <li>Tanda $(-1)^n$ muncul dari $n$ kali integrasi parsial.</li>
    <li>Mempermudah bukti $\int_{-1}^1 x^m P_n(x)\,dx = 0$ untuk $m < n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi $f$ terdiferensialkan $n$ kali pada $[-1, 1]$, integrasi parsial $n$ kali atas rumus Rodrigues memberikan $\int_{-1}^1 f(x) P_n(x)\,dx = \frac{(-1)^n}{2^n n!} \int_{-1}^1 f^{(n)}(x)(x^2 - 1)^n\,dx$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi integral:</p>
  <ol>
    <li>Ganti $P_n(x)$ dengan bentuk Rodrigues.</li>
    <li>Lakukan integrasi parsial $n$ kali dengan menurunkan $f$ dan mengintegralkan faktor Rodrigues.</li>
    <li>Catat seluruh suku batas nol di $x = \pm 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hitung $\int_{-1}^1 x^2 P_2(x)\,dx$: $f''(x) = 2$, sehingga $\frac{(-1)^2}{8}\int_{-1}^1 2(x^2 - 1)^2\,dx = \frac{1}{4}\int_{-1}^1 (x^4 - 2x^2 + 1)\,dx = \frac{1}{4}\cdot\frac{16}{15} = \frac{4}{15}$. (Cek: $x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2 \implies \frac{2}{3}\cdot\frac{2}{5} = \frac{4}{15}$!)</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $\int_{-1}^1 x P_3(x)\,dx = 0$ langsung dari rumus Rodrigues.</li>
    <li>Hitung $\int_{-1}^1 x^3 P_3(x)\,dx$ dengan cara yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti umum ortogonalitas dikonsolidasikan di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama untuk menghitung norma $\frac{2}{2n+1}$ pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghilangkan tanda $(-1)^n$ saat $n$ ganjil (ingat $(x^2 - 1)^n = (-1)^n (1 - x^2)^n$).</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun P_4 dan P_5 dari bentuk Rodrigues</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema binomial pada $(x^2 - 1)^n$ sebelum menurunkannya $n$ kali agar terhindar dari aturan hasil kali panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $(x^2 - 1)^n = \sum_{k=0}^n (-1)^k \binom{n}{k} x^{2n - 2k}$.</li>
    <li>Hanya suku $2n - 2k \geq n$ (yaitu $k \leq \lfloor n/2 \rfloor$) yang bertahan.</li>
    <li>Menulis hasil akhir sebagai pecahan berpenyebut tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi binomial terhadap rumus Rodrigues menghasilkan rumus jumlah eksplisit $P_n(x) = \frac{1}{2^n} \sum_{k=0}^{\lfloor n/2 \rfloor} (-1)^k \frac{(2n - 2k)!}{k!(n - k)!(n - 2k)!} x^{n - 2k}$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat:</p>
  <ol>
    <li>Tulis ekspansi binomial $(x^2 - 1)^n$ hanya sampai pangkat $x^n$.</li>
    <li>Turunkan tiap suku $n$ kali secara terpisah.</li>
    <li>Bagi seluruh koefisien dengan $2^n n!$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 4$, suku relevan $(x^2 - 1)^4 = x^8 - 4x^6 + 6x^4 - \dots$. Turunan ke-4: $1680x^4 - 1440x^2 + 144$. Bagi dengan $2^4 \cdot 4! = 384$: $P_4(x) = \frac{35}{8}x^4 - \frac{15}{4}x^2 + \frac{3}{8}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Susun $P_5(x)$ dengan langkah binomial di atas.</li>
    <li>Verifikasi $P_5(1) = 1$ dan $P_5(-1) = -1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketrampilan hitung manual hingga $n = 5$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penurunan rekursi Bab 2 dengan rumus eksplisit independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan suku $x^2$ pada $(x^2 - 1)^4$ padahal turunan ke-4 dari $x^2$ sudah nol.</p>

  </details>

  <details>
  <summary><h3>F. Uji konsistensi rumus Rodrigues terhadap persamaan asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek kebenaran hasil Rodrigues memakai 3 uji wajib: paritas, $P_n(1) = 1$, dan substitusi ke persamaan Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda koefisien selang-seling.</li>
    <li>Evaluasi di $x = 1$ dan $x = 0$.</li>
    <li>Verifikasi nilai eigen $n(n + 1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinom yang dihasilkan dari rumus Rodrigues harus lolos ketiga uji: paritas $(-1)^n$, normalisasi $P_n(1) = 1$, dan persamaan $(1 - x^2)P_n'' - 2xP_n' + n(n+1)P_n = 0$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa verifikasi:</p>
  <ol>
    <li>Periksa pangkat tertinggi adalah $n$ dan seluruh pangkat se-paritas $n$.</li>
    <li>Jumlahkan semua koefisien; harus tepat $1$.</li>
    <li>Uji substitusi di satu titik interior seperti $x = 0$ atau $x = \frac{1}{2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $P_3(x) = \frac{1}{2}(5x^3 - 3x)$ di $x = 0$: $P_3(0) = 0, P_3'(0) = -\frac{3}{2}, P_3''(0) = 0 \implies 0 = 0$. Di $x = 1$: $P_3(1) = 1, P_3'(1) = 6 \implies 0 - 2(1)(6) + 12(1) = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan uji di $x = 1$ untuk $P_4(x)$ (harus memenuhi $P_4'(1) = \frac{n(n+1)}{2} = 10$).</li>
    <li>Buktikan identitas umum $P_n'(1) = \frac{n(n+1)}{2}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 sebelum masuk hubungan rekursi Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan cek identitas turunan ujung $P_n'(1) = n(n+1)/2$.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $P_n(1) = 1$ tanpa memeriksa apakah koefisien internalnya sudah tepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Hubungan rekursi polinomial Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan fungsi pembangkit $G(x, t) = (1 - 2xt + t^2)^{-1/2}$ dan menurunkan hubungan rekursi Bonnet tiga-suku beserta identitas turunan untuk perhitungan efisien.</p>

  <details>
  <summary><h3>A. Fungsi pembangkit polinomial Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan $G(x, t) = (1 - 2xt + t^2)^{-1/2} = \sum_{n=0}^\infty P_n(x) t^n$ ($|t| < 1$) dan menggunakannya untuk menurunkan nilai ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan fisik dengan jarak $1 / |\mathbf{r} - \mathbf{r}'|$ dalam elektrostatika dan gravitasi.</li>
    <li>Substitusi $x = 1$ memberi $\frac{1}{1 - t} = \sum t^n \implies P_n(1) = 1$.</li>
    <li>Substitusi $x = -1$ memberi $\frac{1}{1 + t} = \sum (-1)^n t^n \implies P_n(-1) = (-1)^n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembangkit polinomial Legendre adalah $G(x, t) = (1 - 2xt + t^2)^{-1/2} = \sum_{n=0}^\infty P_n(x) t^n$, yang konvergen mutlak untuk $|x| \leq 1$ dan $|t| < 1$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memanfaatkan fungsi pembangkit:</p>
  <ol>
    <li>Pilih nilai $x$ khusus ($1, -1,$ atau $0$).</li>
    <li>Ekspansi fungsi rasional atau binomial hasilnya menjadi deret pangkat $t$.</li>
    <li>Baca $P_n(x)$ langsung sebagai koefisien $t^n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Substitusi $x = 0$: $(1 + t^2)^{-1/2} = 1 - \frac{1}{2}t^2 + \frac{3}{8}t^4 - \frac{5}{16}t^6 + \dots$. Langsung terbaca: $P_0(0) = 1, P_1(0) = 0, P_2(0) = -\frac{1}{2}, P_3(0) = 0, P_4(0) = \frac{3}{8}, P_6(0) = -\frac{5}{16}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan ekspansi multipol $1/\sqrt{r^2 - 2rr'\cos\theta + r'^2}$ untuk kasus $r' < r$ dan identifikasi $t = r'/r$.</li>
    <li>Hitung koefisien $t^3$ dari $(1 - 2xt + t^2)^{-1/2}$ untuk memperoleh $P_3(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi multipol medan penuh dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan identitas rekursi Bonnet pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $t = r/r'$ ketika $r > r'$, sehingga deret divergen; harus selalu pilih rasio yang $< 1$.</p>

  </details>

  <details>
  <summary><h3>B. Relasi rekursi tiga-suku Bonnet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus Bonnet $(n + 1)P_{n+1}(x) = (2n + 1)x P_n(x) - n P_{n-1}(x)$ untuk menghitung $P_n(x)$ secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari turunan parsial $(1 - 2xt + t^2)\frac{\partial G}{\partial t} = (x - t)G$.</li>
    <li>Menghitung $P_{n+1}$ hanya dari $P_n$ dan $P_{n-1}$.</li>
    <li>Penghematan hitungan drastis dibanding Rodrigues untuk $n \geq 4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekursi Bonnet menyatakan $(n + 1)P_{n+1}(x) = (2n + 1)x P_n(x) - n P_{n-1}(x)$ untuk setiap $n \geq 1$, dimulai dari $P_0(x) = 1$ dan $P_1(x) = x$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rekursi:</p>
  <ol>
    <li>Siapkan $P_{n-1}$ dan $P_n$ (baik sebagai ekspresi maupun nilai numerik di titik $x$).</li>
    <li>Hitung $(2n + 1)x P_n - n P_{n-1}$.</li>
    <li>Bagi seluruh hasil dengan $(n + 1)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menghitung $P_3(x)$ dari $P_1 = x$ dan $P_2 = \frac{1}{2}(3x^2 - 1)$ ($n = 2$): $3P_3(x) = 5x \cdot \frac{1}{2}(3x^2 - 1) - 2x = \frac{15x^3 - 9x}{2} \implies P_3(x) = \frac{1}{2}(5x^3 - 3x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $P_4(\frac{1}{2})$ secara numerik memakai rekursi Bonnet tanpa menulis polinom $P_4$.</li>
    <li>Gunakan Bonnet untuk membangun $P_4(x)$ simbolik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pemrograman numerik tidak menjadi fokus.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang dalam membuktikan integral norma Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar indeks menjadi $n P_{n+1} = (2n+1)xP_n - (n+1)P_{n-1}$.</p>

  </details>

  <details>
  <summary><h3>C. Identitas turunan dan integral langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan identitas $(2n + 1)P_n(x) = P'_{n+1}(x) - P'_{n-1}(x)$ untuk mengevaluasi integral $\int_a^b P_n(x)\,dx$ secara instan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $P'_{n+1} - P'_{n-1} = (2n + 1)P_n$.</li>
    <li>Evaluasi langsung $\int_0^1 P_n(x)\,dx = \frac{P_{n-1}(0) - P_{n+1}(0)}{2n + 1}$.</li>
    <li>Identitas $x P'_n - P'_{n-1} = n P_n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $(2n + 1)P_n(x) = P'_{n+1}(x) - P'_{n-1}(x)$, integral tentu $P_n$ pada $[a, b]$ langsung menjadi $\frac{1}{2n+1}[P_{n+1}(x) - P_{n-1}(x)]_a^b$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah integrasi cepat:</p>
  <ol>
    <li>Pastikan $n \geq 1$.</li>
    <li>Terapkan antiturunan $\frac{P_{n+1}(x) - P_{n-1}(x)}{2n + 1}$.</li>
    <li>Evaluasi di batas atas dan bawah; ingat di $x = 1$ selisih $P_{n+1}(1) - P_{n-1}(1) = 1 - 1 = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hitung $\int_0^1 P_3(x)\,dx = \frac{1}{7}[P_4(x) - P_2(x)]_0^1 = \frac{1}{7}[(1 - 1) - (\frac{3}{8} - (-\frac{1}{2}))] = \frac{1}{7}(-\frac{7}{8}) = -\frac{1}{8}$. (Verifikasi: $c_3 = \frac{7}{2}(-\frac{1}{8}) = -\frac{7}{16}$, cocok dengan perhitungan fungsi tangga!)</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $\int_0^1 P_1(x)\,dx$ dan $\int_0^1 P_2(x)\,dx$ memakai identitas di atas.</li>
    <li>Buktikan $\int_{-1}^1 P_n(x)\,dx = 0$ untuk semua $n \geq 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti ortogonalitas umum Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat ampuh untuk koefisien fungsi tangga di Bab 8 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda batas bawah sehingga menulis $\frac{P_{n+1}(0) - P_{n-1}(0)}{2n+1}$ alih-alih kebalikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung P_n(x) numerik secara stabil pada titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi deretan nilai $P_0(x), P_1(x), \dots, P_5(x)$ di suatu titik seperti $x = 0{,}5$ memakai tabel Bonnet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi maju $P_0 \to P_1 \to P_2 \to \dots$ bebas dari pembatalan besar.</li>
    <li>Setiap nilai selalu memenuhi $|P_n(x)| \leq 1$.</li>
    <li>Uji silang paritas pada titik $-x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan maju memakai relasi Bonnet hanya memerlukan nilai dua suku sebelumnya dan tidak menuntut ekspansi polinomial. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuat tabel nilai:</p>
  <ol>
    <li>Isi baris $n = 0$ dengan $1$ dan baris $n = 1$ dengan $x$.</li>
    <li>Hitung baris berikutnya $P_{n+1} = [(2n+1)x P_n - n P_{n-1}] / (n+1)$.</li>
    <li>Pastikan seluruh angka berada di $[-1, 1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di $x = 0{,}5$: $P_0 = 1$, $P_1 = 0{,}5$, $P_2 = \frac{3(0{,}5)(0{,}5) - 1(1)}{2} = -0{,}125$, $P_3 = \frac{5(0{,}5)(-0{,}125) - 2(0{,}5)}{3} = -0{,}4375$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lanjutkan tabel di $x = 0{,}5$ hingga $P_4(0{,}5)$ dan $P_5(0{,}5)$.</li>
    <li>Verifikasi nilai $P_3(0{,}5)$ langsung dari rumus eksplisit $\frac{1}{2}(5x^3 - 3x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk $|x| \leq 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu evaluasi cepat potensial bola pada Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan terlalu dini di $n = 2$ sehingga galat merambat ke $n = 5$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih identitas rekursi yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara tepat kapan memakai Bonnet, kapan memakai identitas turunan, dan kapan memakai fungsi pembangkit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari $P_{n+1}$ $\to$ Bonnet.</li>
    <li>Mencari $\int P_n$ $\to$ identitas turunan.</li>
    <li>Mencari $P_n(0), P_n(\pm 1)$ $\to$ fungsi pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan identitas yang tepat memangkas langkah hitung hingga lebih dari separuh dibandingkan kembali ke definisi deret pangkat. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan keputusan:</p>
  <ol>
    <li>Periksa apakah yang ditanyakan adalah nilai titik, polinom baru, atau integral.</li>
    <li>Cocokkan dengan salah satu dari 3 identitas inti Bab 5.</li>
    <li>Uji hasil pada $n = 1$ atau $n = 2$ untuk memastikan tidak salah indeks.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika diminta menghitung $\int_{-1}^1 x P_n(x)\,dx$, gunakan Bonnet $x P_n = \frac{(n+1)P_{n+1} + n P_{n-1}}{2n+1}$ langsung tanpa perlu mencari $P_n$ secara eksplisit. Untuk $n = 1$: $\int x^2 dx = \frac{2}{3}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan Bonnet untuk menulis $x P_3(x)$ dalam $P_2$ dan $P_4$.</li>
    <li>Hitung $\int_{-1}^1 x P_2(x) P_3(x)\,dx$ dalam 3 baris.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5 sebelum masuk ke sifat ortogonalitas Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Langkah kunci untuk perhitungan norma pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan kembali dari nol setiap kali menemukan $x P_n(x)$ di dalam integral.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ortogonalitas polinomial Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat sifat ortogonalitas $\int_{-1}^1 P_m(x) P_n(x)\,dx = 0$ ($m \neq n$) menggunakan bentuk swa-adjoin Sturm-Liouville dan menjelaskan implikasi bebas liniernya.</p>

  <details>
  <summary><h3>A. Bukti ortogonalitas dari bentuk Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\int_{-1}^1 P_m(x) P_n(x)\,dx = 0$ untuk $m \neq n$ menggunakan identitas Green pada persamaan swa-adjoin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan untuk $P_m$ dikali $P_n$ dikurangi persamaan $P_n$ dikali $P_m$.</li>
    <li>Suku batas $[(1 - x^2)(P_n P_m' - P_m P_n')]_{-1}^1 = 0$ karena faktor $(1 - x^2)$ nol di kedua ujung.</li>
    <li>Karena $m \neq n$, nilai eigen $m(m+1) \neq n(n+1)$ sehingga integral harus nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua polinomial Legendre berbeda derajat bersifat ortogonal pada $[-1, 1]$ dengan bobot $w(x) = 1$: $\int_{-1}^1 P_m(x) P_n(x)\,dx = 0$ bila $m \neq n$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat langkah bukti:</p>
  <ol>
    <li>Tulis $[(1-x^2)P_m']' + m(m+1)P_m = 0$ dan $[(1-x^2)P_n']' + n(n+1)P_n = 0$.</li>
    <li>Kalikan pertama dengan $P_n$, kedua dengan $P_m$, lalu kurangkan.</li>
    <li>Integralkan dari $-1$ ke $1$: ruas kiri menjadi $[(1-x^2)(P_n P_m' - P_m P_n')]_{-1}^1 = 0$.</li>
    <li>Simpulkan $[m(m+1) - n(n+1)]\int_{-1}^1 P_m P_n\,dx = 0 \implies \int_{-1}^1 P_m P_n\,dx = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji langsung $m = 0, n = 2$: $\int_{-1}^1 1 \cdot \frac{1}{2}(3x^2 - 1)\,dx = \frac{1}{2}[x^3 - x]_{-1}^1 = 0$. Uji $m = 2, n = 3$: integran ganjil pada selang simetris $[-1, 1]$, sehingga langsung $0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi langsung $\int_{-1}^1 P_1(x) P_3(x)\,dx = 0$.</li>
    <li>Verifikasi langsung $\int_{-1}^1 P_0(x) P_4(x)\,dx = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori umum Sturm-Liouville dibahas pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar matematis rumus koefisien Fourier-Legendre di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai ortogonalitas Legendre pada selang $[0, 1]$ (pada $[0, 1]$ integral $P_m P_n$ umumnya tidak nol!).</p>

  </details>

  <details>
  <summary><h3>B. Ortogonalitas terhadap polinom berderajat lebih rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\int_{-1}^1 q(x) P_n(x)\,dx = 0$ untuk sembarang polinom $q(x)$ dengan $\deg(q) < n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap $q(x)$ berderajat $k < n$ dapat ditulis sebagai kombinasi linier $P_0, \dots, P_k$.</li>
    <li>Kelinieran integral membuat seluruh suku lenyap.</li>
    <li>Kegunaan untuk menyederhanakan integral majemuk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\{P_0, \dots, P_{n-1}\}$ merentang seluruh ruang polinom berderajat kurang dari $n$, setiap polinom $q$ dengan $\deg(q) < n$ memenuhi $\int_{-1}^1 q(x) P_n(x)\,dx = 0$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat:</p>
  <ol>
    <li>Bandingkan derajat $q(x)$ terhadap $n$.</li>
    <li>Jika $\deg(q) < n$ dan selang integral $[-1, 1]$, langsung nyatakan hasil integral $= 0$.</li>
    <li>Jika $\deg(q) \geq n$, pecah atau gunakan rumus Rodrigues Bab 4.D.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Integral $\int_{-1}^1 (7x^3 - 4x^2 + 9) P_4(x)\,dx = 0$ seketika tanpa menghitung satu pun antiturunan, karena $\deg(7x^3 - 4x^2 + 9) = 3 < 4$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai $\int_{-1}^1 (x^2 + 5x) P_3(x)\,dx$.</li>
    <li>Tentukan nilai $\int_{-1}^1 (x^4 + 2x) P_4(x)\,dx$ (jangan langsung jawab nol!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada selang $[-1, 1]$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat evaluasi syarat ortogonalitas dan aproksimasi kuadrat terkecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\int_{-1}^1 x^4 P_4(x)\,dx = 0$ padahal derajatnya sama ($4 = 4$), bukan lebih kecil.</p>

  </details>

  <details>
  <summary><h3>C. Konsekuensi paritas pada integral simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan sifat paritas $P_n$ dengan simetri $[-1, 1]$ untuk langsung mengenolkan setengah dari seluruh kasus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $m + n$ ganjil, hasil kali $P_m P_n$ ganjil $\implies$ integral $= 0$.</li>
    <li>Jika $m + n$ genap, integral $= 2\int_0^1 P_m(x) P_n(x)\,dx$.</li>
    <li>Mengapa pada $[0, 1]$ hanya $m, n$ se-paritas yang tetap ortogonal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang $[0, 1]$, dua polinomial berbeda derajat yang memiliki paritas sama ($m + n$ genap) tetap ortogonal karena $\int_0^1 P_m P_n\,dx = \frac{1}{2}\int_{-1}^1 P_m P_n\,dx = 0$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji paritas integral:</p>
  <ol>
    <li>Periksa apakah selang integral simetris $[-1, 1]$ atau setengah $[0, 1]$.</li>
    <li>Jika $m + n$ ganjil dan selang $[-1, 1]$, hasilnya $0$.</li>
    <li>Jika $m + n$ genap dan $m \neq n$, hasilnya $0$ baik di $[-1, 1]$ maupun $[0, 1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, 1]$: $\int_0^1 P_1 P_3\,dx = 0$ (sama-sama ganjil), tetapi $\int_0^1 P_1 P_2\,dx = \int_0^1 \frac{1}{2}(3x^3 - x)\,dx = \frac{1}{2}(\frac{3}{4} - \frac{1}{2}) = \frac{1}{8} \neq 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan apakah $\int_0^1 P_0(x) P_2(x)\,dx$ nol atau tidak.</li>
    <li>Tentukan apakah $\int_0^1 P_0(x) P_1(x)\,dx$ nol atau tidak.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Basis ortogonal khusus setengah selang tidak diperlukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa perluasan fungsi ganjil/genap di Bab 8 sangat ringkas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $P_1$ dan $P_2$ ortogonal di $[0, 1]$ padahal paritasnya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Kebebasan linier dan sifat unik akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa himpunan $\{P_0, P_1, \dots, P_N\}$ bebas linier serta mengapa seluruh akar $P_n$ terletak di $(-1, 1)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi dalam hasil kali dalam membuktikan $c_k = 0$ untuk semua $k$.</li>
    <li>Jika $P_n$ punya $< n$ akar berubah tanda di $(-1, 1)$, dapat dibangun $q(x)$ berderajat $< n$ sehingga $q P_n$ bertanda tetap.</li>
    <li>Kontradiksi dengan $\int_{-1}^1 q P_n\,dx = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ortogonalitas terhadap semua polinom berderajat $< n$ memaksa $P_n(x)$ memiliki tepat $n$ perubahan tanda (akar real sederhana) di dalam selang terbuka $(-1, 1)$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti akar dengan kontradiksi:</p>
  <ol>
    <li>Misalkan $P_n$ hanya berganti tanda di $k < n$ titik $x_1, \dots, x_k \in (-1, 1)$.</li>
    <li>Bentuk $q(x) = (x - x_1)\cdots(x - x_k)$ berderajat $k < n$.</li>
    <li>Hasil kali $q(x) P_n(x)$ tidak pernah berganti tanda di $(-1, 1)$, sehingga integralnya tak nol — kontradiksi!</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 2$, andaikan $P_2$ tidak punya akar di $(-1, 1)$; pilih $q(x) = 1$. Maka $\int_{-1}^1 P_2(x)\,dx \neq 0$, bertentangan dengan ortogonalitas terhadap $P_0 = 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan bahwa $P_n(x)$ ($n \geq 1$) wajib punya minimal satu akar di $(-1, 1)$ memakai $q(x) = 1$.</li>
    <li>Tunjukkan bahwa jika $\sum c_k P_k(x) \equiv 0$, maka setiap $c_k = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada argumen konseptual ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan fakta akar yang telah diamati di Bab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa akar dengan multiplisitas genap tidak mengganti tanda sehingga juga terlarang oleh argumen yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit ortogonalitas dan pemilihan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dengan cepat 5 integral campuran polinomial Legendre tanpa menghitung panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilah integral yang otomatis nol karena derajat/paritas.</li>
    <li>Memilah integral yang tak nol karena selang bukan $[-1, 1]$.</li>
    <li>Menghitung sisa integral dengan inversi monom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mengintegralkan, selalu periksa tiga syarat: selang $[-1, 1]$, bobot $w(x) = 1$, dan derajat/paritas kedua faktor. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyaringan cepat:</p>
  <ol>
    <li>Cek selang: apakah tepat $[-1, 1]$?</li>
    <li>Cek derajat: apakah satu faktor polinom berderajat lebih kecil?</li>
    <li>Hanya hitung integral jika tidak ada aturan nol yang berlaku.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Integral $\int_{-1}^1 P_2(x) P_5(x)\,dx = 0$ (ortogonal), $\int_{-1}^1 x P_2(x)\,dx = 0$ (derajat $1 < 2$), $\int_0^1 P_0 P_1\,dx = \frac{1}{2}$ (selang $[0,1]$, paritas beda).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Nilai $\int_{-1}^1 (3x^2 - 1) P_3(x)\,dx$, $\int_{-1}^1 P_3(x) P_4(x)\,dx$, dan $\int_{-1}^1 \cos(\pi x) P_1(x)\,dx$.</li>
    <li>Jelaskan alasan tiap jawaban dalam satu kalimat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 sebelum menghitung nilai norma tak nol di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penyebut $\int P_n^2\,dx$ pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari $\int_{-1}^1 P_n^2\,dx$ dan mengira hasilnya $1$ (polinomial Legendre bersifat ortogonal, bukan ortonormal).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Norma polinomial Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan nilai norma kuadrat $\|P_n\|^2 = \int_{-1}^1 [P_n(x)]^2\,dx = \frac{2}{2n + 1}$, membentuk basis ortonormal $\hat{P}_n$, dan membahas ketidaksamaan Bessel.</p>

  <details>
  <summary><h3>A. Penurunan norma kuadrat 2 / (2n + 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\int_{-1}^1 [P_n(x)]^2\,dx = \frac{2}{2n + 1}$ menggunakan rumus Rodrigues maupun relasi Bonnet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti via Rodrigues dan integral Wallis $\int_{-1}^1 (1 - x^2)^n\,dx$.</li>
    <li>Bukti ringkas via relasi Bonnet.</li>
    <li>Nilai eksplisit untuk $n = 0..4$: $2, \frac{2}{3}, \frac{2}{5}, \frac{2}{7}, \frac{2}{9}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma kuadrat (kuadrat panjang $L^2$) polinomial Legendre pada $[-1, 1]$ adalah $\|P_n\|^2 = \int_{-1}^1 [P_n(x)]^2\,dx = \frac{2}{2n + 1}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ringkas via Bonnet:</p>
  <ol>
    <li>Ganti $x P_n$ pada $\int_{-1}^1 x P_n P_{n-1}\,dx$ memakai Bonnet untuk $x P_n$ dan juga untuk $x P_{n-1}$.</li>
    <li>Dengan ortogonalitas, diperoleh $\frac{n}{2n+1}\|P_{n-1}\|^2 = \frac{n}{2n-1}\|P_n\|^2$.</li>
    <li>Teleskopkan dari $\|P_0\|^2 = \int_{-1}^1 1\,dx = 2$ hingga didapat $\|P_n\|^2 = \frac{2}{2n+1}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji langsung $n = 2$: $\int_{-1}^1 \frac{1}{4}(9x^4 - 6x^2 + 1)\,dx = \frac{1}{4}\left[2(\frac{9}{5} - 2 + 1)\right] = \frac{1}{2}\cdot\frac{4}{5} = \frac{2}{5} = \frac{2}{2(2)+1}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji langsung $\int_{-1}^1 [P_1(x)]^2\,dx = \frac{2}{3}$.</li>
    <li>Hitung rasio $\|P_4\|^2 / \|P_0\|^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas normalisasi polinomial Legendre terasosiasi (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penyebut langsung pada rumus koefisien Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa angka $2$ di pembilang sehingga menulis $\frac{1}{2n+1}$ (nilai $\frac{1}{2n+1}$ hanya berlaku di selang $[0, 1]$).</p>

  </details>

  <details>
  <summary><h3>B. Membentuk basis ortonormal Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun polinomial Legendre ternormalisasi $\hat{P}_n(x) = \sqrt{\frac{2n+1}{2}} P_n(x)$ sehingga $\langle \hat{P}_m, \hat{P}_n \rangle = \delta_{mn}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\hat{P}_n(x) = P_n(x) / \|P_n\|$.</li>
    <li>Nilai di ujung berubah menjadi $\hat{P}_n(1) = \sqrt{\frac{2n+1}{2}}$.</li>
    <li>Penyederhanaan rumus koefisien ekspansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis ortonormal Legendre pada $L^2([-1, 1])$ didefinisikan oleh $\hat{P}_n(x) = \sqrt{\frac{2n + 1}{2}} P_n(x)$, memenuhi $\int_{-1}^1 \hat{P}_m(x) \hat{P}_n(x)\,dx = \delta_{mn}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah normalisasi:</p>
  <ol>
    <li>Hitung norma $\|P_n\| = \sqrt{\frac{2}{2n+1}}$.</li>
    <li>Bagi $P_n(x)$ dengan $\|P_n\|$ (atau kalikan dengan $\sqrt{\frac{2n+1}{2}}$).</li>
    <li>Verifikasi $\int_{-1}^1 \hat{P}_n^2\,dx = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tiga basis ortonormal pertama: $\hat{P}_0 = \frac{1}{\sqrt{2}}$, $\hat{P}_1 = \sqrt{\frac{3}{2}}\,x$, $\hat{P}_2 = \sqrt{\frac{5}{8}}(3x^2 - 1)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tuliskan $\hat{P}_3(x)$ dan hitung nilainya di $x = 1$.</li>
    <li>Buktikan $\int_{-1}^1 \hat{P}_2^2\,dx = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dalam konvensi fisika standar, $P_n$ baku lebih sering dipakai daripada $\hat{P}_n$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan norma subbab A dengan proyeksi Hilbert.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan $\hat{P}_n(1) = 1$; normalisasi $L^2$ mengorbankan nilai ujung $1$.</p>

  </details>

  <details>
  <summary><h3>C. Identitas Parseval untuk ekspansi fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi $L^2$ suatu fungsi $\int_{-1}^1 [f(x)]^2\,dx$ langsung dari koefisiennya $\sum_{n=0}^\infty \frac{2}{2n+1} c_n^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Parseval: $\|f\|^2 = \sum_{n=0}^\infty \frac{2}{2n+1} c_n^2$.</li>
    <li>Ketidaksamaan Bessel untuk jumlah parsial: $\sum_{n=0}^N \frac{2}{2n+1} c_n^2 \leq \|f\|^2$.</li>
    <li>Menghitung galat kuadrat terkecil $E_N = \|f\|^2 - \sum_{n=0}^N \frac{2}{2n+1} c_n^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f \in L^2([-1, 1])$ dengan $f \sim \sum_{n=0}^\infty c_n P_n(x)$, berlaku identitas Parseval $\int_{-1}^1 [f(x)]^2\,dx = \sum_{n=0}^\infty \frac{2}{2n + 1} c_n^2$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung galat energi:</p>
  <ol>
    <li>Hitung $\|f\|^2 = \int_{-1}^1 f(x)^2\,dx$.</li>
    <li>Hitung jumlah parsial $S_N = \sum_{n=0}^N \frac{2}{2n+1} c_n^2$.</li>
    <li>Galat kuadrat rata-rata total adalah $E_N = \|f\|^2 - S_N \geq 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2$: $\|f\|^2 = \int_{-1}^1 x^4\,dx = \frac{2}{5}$. Cek Parseval: $2(\frac{1}{3})^2 + \frac{2}{5}(\frac{2}{3})^2 = \frac{2}{9} + \frac{8}{45} = \frac{18}{45} = \frac{2}{5}$ (tepat sama!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi Parseval untuk $f(x) = x^3 = \frac{3}{5}P_1 + \frac{2}{5}P_3$.</li>
    <li>Hitung galat $E_2$ saat $f(x) = |x|$ diaproksimasi oleh $\frac{1}{2}P_0 + \frac{5}{8}P_2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti kelengkapan (Weierstrass) cukup dirujuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat ukur mutu pemotongan deret di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $c_n^2$ dengan bobot norma $\frac{2}{2n+1}$ dalam Parseval.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung norma pada selang setengah [0, 1]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan paritas untuk memperoleh $\int_0^1 [P_n(x)]^2\,dx = \frac{1}{2n + 1}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi $[P_n(x)]^2$ selalu genap untuk setiap $n$.</li>
    <li>Integral pada $[0, 1]$ tepat setengah dari integral pada $[-1, 1]$.</li>
    <li>Aplikasi untuk koefisien ekspansi fungsi ganjil/genap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $[P_n(x)]^2$ selalu fungsi genap, berlaku $\int_0^1 [P_n(x)]^2\,dx = \frac{1}{2}\int_{-1}^1 [P_n(x)]^2\,dx = \frac{1}{2n + 1}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah singkat:</p>
  <ol>
    <li>Cek batas integral $[0, 1]$ atau $[-1, 0]$.</li>
    <li>Bagi dua hasil norma penuh $\frac{2}{2n+1}$.</li>
    <li>Dapatkan $\frac{1}{2n+1}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 3$: $\int_0^1 [P_3(x)]^2\,dx = \frac{1}{2(3) + 1} = \frac{1}{7}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $\int_{-1}^0 [P_4(x)]^2\,dx$.</li>
    <li>Cocokkan $\int_0^1 P_2^2\,dx = \frac{1}{5}$ dengan integrasi langsung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila $m = n$ atau paritas sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat langkah pada soal cerita setengah bola (hemisfer).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dua pula untuk integral fungsi ganjil yang sebenarnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menghitung norma dan koefisien c_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menghitung faktor pengali $\frac{2n+1}{2}$ dan menyusun tabel norma untuk $n = 0..6$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kebalikan norma $\frac{1}{\|P_n\|^2} = \frac{2n + 1}{2}$.</li>
    <li>Pengecekan bahwa $\|P_n\|^2$ menurun monoton menuju $0$.</li>
    <li>Kaitan dengan lonjakan resolusi sudut pada harmonik bola tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma kuadrat $\|P_n\|^2 = \frac{2}{2n+1}$ mengecil seiring naiknya $n$, sehingga faktor pembalik $\frac{2n+1}{2}$ membesar linier terhadap $n$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan cepat:</p>
  <ol>
    <li>Tentukan derajat $n$.</li>
    <li>Tulis $\|P_n\|^2 = \frac{2}{2n+1}$ dan faktor koefisien $\frac{2n+1}{2}$.</li>
    <li>Kalikan faktor tersebut dengan $\int_{-1}^1 f(x) P_n(x)\,dx$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 5$: $\|P_5\|^2 = \frac{2}{11}$, sehingga faktor koefisiennya $\frac{11}{2} = 5{,}5$. Bila $\int_{-1}^1 f P_5\,dx = 0{,}04$, maka $c_5 = 5{,}5 \times 0{,}04 = 0{,}22$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lengkapi tabel $(n, \|P_n\|^2, 1/\|P_n\|^2)$ untuk $n = 0..6$.</li>
    <li>Hitung $c_2$ bila $\int_{-1}^1 f P_2\,dx = \frac{1}{4}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bobot non-seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan massal pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik pecahan sehingga mengalikan integral dengan $\frac{2}{2n+1}$ alih-alih $\frac{2n+1}{2}$.</p>

  </details>

  <details>
  <summary><h3>F. Uji galat kuadrat terkecil dari pemotongan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat minimalitas: di antara semua polinom derajat $\leq N$, jumlah parsial Legendre $S_N$ meminimalkan $\int_{-1}^1 [f(x) - q(x)]^2\,dx$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $\|f - \sum a_k P_k\|^2 = \|f\|^2 - \sum \frac{2}{2k+1} c_k^2 + \sum \frac{2}{2k+1}(a_k - c_k)^2$.</li>
    <li>Minimum dicapai tepat saat $a_k = c_k$ untuk semua $k$.</li>
    <li>Makna fisis: aproksimasi energi terbaik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien Fourier-Legendre $c_k = \frac{2k+1}{2}\int_{-1}^1 f(x) P_k(x)\,dx$ meminimalkan galat kuadrat $L^2$ di antara seluruh polinomial berderajat $\leq N$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji:</p>
  <ol>
    <li>Hitung galat $E_N$ untuk koefisien Legendre $c_k$.</li>
    <li>Ubah satu koefisien $c_k$ menjadi $c_k + \epsilon$ dan amati galat bertambah sebesar $\frac{2}{2k+1}\epsilon^2 > 0$.</li>
    <li>Simpulkan keunikan solusi optimal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = x^2$ diaproksimasi konstanta ($N = 0$): nilai optimalnya adalah $c_0 = \frac{1}{3}$ (rata-rata $x^2$ di $[-1, 1]$) dengan galat $E_0 = \frac{2}{5} - \frac{2}{9} = \frac{8}{45}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan bahwa memilih konstanta $a_0 = 0$ memberi galat lebih besar ($\frac{2}{5} > \frac{8}{45}$).</li>
    <li>Hitung $E_1$ untuk $f(x) = x^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum masuk ke teknik ekspansi Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi teoritis perluasan fungsi Bab 8 dan aproksimasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aproksimasi $L^2$ sama dengan deret Taylor di $x = 0$ (deret Taylor akurat di sekitar $0$, bukan rata-rata terbaik di $[-1, 1]$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perluasan fungsi dengan polinomial Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menguraikan fungsi kontinu maupun sepotong-sepotong mulus $f(x)$ pada $[-1, 1]$ menjadi deret Fourier-Legendre $f(x) = \sum_{n=0}^\infty c_n P_n(x)$.</p>

  <details>
  <summary><h3>A. Rumus koefisien perluasan Fourier-Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $c_n = \frac{2n+1}{2} \int_{-1}^1 f(x) P_n(x)\,dx$ untuk memperoleh suku-suku awal deret fungsi kontinu maupun diskontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $c_n$ dari hasil kali dalam dengan $P_n$.</li>
    <li>Penerapan paritas untuk memangkas koefisien genap atau ganjil.</li>
    <li>Syarat konvergensi titik: $f$ sepotong-sepotong mulus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f(x)$ sepotong-sepotong mulus pada $[-1, 1]$, ekspansi Fourier-Legendre-nya adalah $f(x) \sim \sum_{n=0}^\infty c_n P_n(x)$ dengan $c_n = \frac{2n+1}{2}\int_{-1}^1 f(x) P_n(x)\,dx$. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan:</p>
  <ol>
    <li>Periksa paritas $f(x)$: jika genap, semua $c_{2k+1} = 0$; jika ganjil, semua $c_{2k} = 0$.</li>
    <li>Hitung $c_n$ secara berurutan mulai dari $n = 0$.</li>
    <li>Di titik diskontinuitas lompat $x_0$, deret konvergen ke nilai rata-rata $\frac{1}{2}[f(x_0^-) + f(x_0^+)]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk fungsi tangga $f(x) = 0$ ($-1 \leq x < 0$) dan $f(x) = 1$ ($0 < x \leq 1$): $c_0 = \frac{1}{2}$, $c_1 = \frac{3}{4}$, $c_2 = 0$, $c_3 = -\frac{7}{16}$. Jadi $f(x) \approx \frac{1}{2}P_0 + \frac{3}{4}P_1 - \frac{7}{16}P_3$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Evaluasi jumlah parsial di $x = 0$: tepat $\frac{1}{2}$ (rata-rata $0$ dan $1$!).</li>
    <li>Hitung koefisien $c_4$ untuk fungsi tangga di atas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti konvergensi seragam penuh tidak disajikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan ortogonalitas Bab 6 dan norma Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $c_n$ tanpa memeriksa paritas terlebih dahulu sehingga membuang waktu pada koefisien bernilai nol.</p>

  </details>

  <details>
  <summary><h3>B. Ekspansi fungsi nilai mutlak |x| pada [-1, 1]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung empat koefisien pertama ekspansi $f(x) = |x|$ menggunakan sifat genap dan integrasi langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$|x|$ fungsi genap sehingga semua $c_{2k+1} = 0$.</li>
    <li>Ubah $\int_{-1}^1 |x| P_{2k}(x)\,dx = 2\int_0^1 x P_{2k}(x)\,dx$.</li>
    <li>Hasil: $|x| = \frac{1}{2}P_0 + \frac{5}{8}P_2 - \frac{3}{16}P_4 + \dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi genap $f(x) = |x|$, seluruh koefisien ganjil bernilai nol dan $c_{2k} = (4k + 1)\int_0^1 x P_{2k}(x)\,dx$. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan:</p>
  <ol>
    <li>Manfaatkan kesimetrian untuk menulis $c_{2k} = (4k + 1)\int_0^1 x P_{2k}(x)\,dx$.</li>
    <li>Hitung $c_0 = 1\int_0^1 x\,dx = \frac{1}{2}$.</li>
    <li>Hitung $c_2 = 5\int_0^1 \frac{1}{2}(3x^3 - x)\,dx = 5(\frac{1}{8}) = \frac{5}{8}$ dan $c_4 = 9\int_0^1 x P_4(x)\,dx = -\frac{3}{16}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Periksa di $x = 1$: $\frac{1}{2} + \frac{5}{8} - \frac{3}{16} = \frac{15}{16} = 0{,}9375$ (mendekati $1$). Di $x = 0$: $\frac{1}{2} + \frac{5}{8}(-\frac{1}{2}) - \frac{3}{16}(\frac{3}{8}) = \frac{15}{128} \approx 0{,}117$ (mendekati $0$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $c_4 = -\frac{3}{16}$ dengan mengintegralkan $\frac{1}{8}(35x^5 - 30x^3 + 3x)$ dari $0$ ke $1$.</li>
    <li>Hitung galat kuadrat $E_2$ memakai Parseval.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi kontinu sepotong-sepotong klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung antara deret Taylor (gagal di $x = 0$) dan deret Legendre.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa fungsi $|x|$ kontinu namun tidak terdiferensialkan di $x = 0$; tetap bisa diekspansi dalam Legendre.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan identitas Rodrigues untuk ekspansi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suku awal ekspansi fungsi mulus seperti $e^{ax}$ atau $\cos(\pi x/2)$ tanpa mengintegralkan manual terlalu panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan Rodrigues dan integrasi parsial.</li>
    <li>Untuk $f(x) = e^{ax}$, $c_0 = \frac{\sinh a}{a}$.</li>
    <li>Percepatan konvergensi untuk fungsi analitik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin mulus $f(x)$ pada $[-1, 1]$, semakin cepat peluruhan $|c_n|$ menuju nol. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat:</p>
  <ol>
    <li>Hitung $c_0 = \frac{1}{2}\int_{-1}^1 f(x)\,dx$.</li>
    <li>Hitung $c_1 = \frac{3}{2}\int_{-1}^1 x f(x)\,dx$.</li>
    <li>Bila $f$ polinomial atau mendekati linear, $S_2$ sering sudah sangat akurat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = e^x$: $c_0 = \frac{1}{2}(e - e^{-1}) = \sinh 1 \approx 1{,}1752$, $c_1 = \frac{3}{2}\int_{-1}^1 x e^x\,dx = \frac{3}{2}(2e^{-1}) = 3e^{-1} \approx 1{,}1036$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $c_2$ untuk $f(x) = e^x$ dengan integrasi parsial.</li>
    <li>Bandingkan nilai $c_0 P_0(1) + c_1 P_1(1)$ dengan $e \approx 2{,}7183$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fungsi Bessel bola yang muncul pada ekspansi $e^{ikr\cos\theta}$ dibahas di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kecepatan konvergensi fungsi mulus vs fungsi tangga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $c_0$ dengan $f(0)$ alih-alih nilai rata-rata $\frac{1}{2}\int_{-1}^1 f(x)\,dx$.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir perilaku konvergensi di titik lompatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan nilai limit jumlah parsial $S_N(x_0)$ pada titik lompatan dan mengamati gejala osilasi kecil (Gibbs) di sekitarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit di titik diskontinuitas: $\frac{1}{2}[f(x_0^-) + f(x_0^+)]$.</li>
    <li>Peluruhan lambat $c_n = O(n^{-1/2})$ pada fungsi lompat.</li>
    <li>Perbandingan dengan peluruhan fungsi $|x|$ yang $O(n^{-3/2})$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sama seperti deret Fourier trigonometri, deret Fourier-Legendre fungsi sepotong-sepotong mulus konvergen ke $f(x)$ di titik kontinu dan ke rata-rata limit kiri-kanan di titik lompat. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan titik lompat:</p>
  <ol>
    <li>Tentukan titik lompatan $x_0$ beserta $f(x_0^-)$ dan $f(x_0^+)$.</li>
    <li>Hitung $\bar{f}(x_0) = \frac{1}{2}[f(x_0^-) + f(x_0^+)]$.</li>
    <li>Evaluasi $S_N(x_0)$ dan bandingkan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada fungsi tanda $\text{sgn}(x)$ ($-1$ di $x < 0$, $+1$ di $x > 0$): $c_0 = 0, c_1 = \frac{3}{2}, c_3 = -\frac{7}{8}$. Di $x = 0$, semua $P_{2k+1}(0) = 0$, sehingga $S_N(0) = 0 = \frac{-1 + 1}{2}$ tepat untuk setiap $N$!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tunjukkan bahwa ekspansi $\text{sgn}(x)$ berhubungan langsung dengan fungsi tangga $H(x) = \frac{1}{2} + \frac{1}{2}\text{sgn}(x)$.</li>
    <li>Hitung $S_3(0{,}5)$ untuk $\text{sgn}(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis formal konstanta Gibbs di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Penting ketika syarat batas permukaan bola memiliki lompatan (mis. dua belahan suhu berbeda).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $S_N(x)$ konvergen seragam di seluruh $[-1, 1]$ meski $f$ tidak kontinu.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyusun deret fungsi sepotong-sepotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien awal $c_0, c_1, c_2$ untuk fungsi sepotong-sepotong tanpa salah batas integral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah integral $[-1, 1]$ menjadi $[-1, 0]$ dan $[0, 1]$.</li>
    <li>Menghilangkan suku yang nol karena paritas.</li>
    <li>Uji kewajaran Parseval.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi yang didefinisikan sepotong-sepotong pada $[-1, 0)$ dan $(0, 1]$, setiap koefisien dihitung dari $c_n = \frac{2n+1}{2}\left[\int_{-1}^0 f_1(x)P_n(x)\,dx + \int_0^1 f_2(x)P_n(x)\,dx\right]$. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja rapi:</p>
  <ol>
    <li>Pecah integral sesuai batas definisi fungsi.</li>
    <li>Sederhanakan bila salah satu potongan bernilai nol.</li>
    <li>Periksa jumlah energi Parsveal tidak melebihi $\int_{-1}^1 f^2\,dx$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $f(x) = 0$ pada $[-1, 0)$ dan $f(x) = x$ pada $[0, 1]$: $c_0 = \frac{1}{2}\int_0^1 x\,dx = \frac{1}{4}$, $c_1 = \frac{3}{2}\int_0^1 x^2\,dx = \frac{1}{2}$, $c_2 = \frac{5}{2}\int_0^1 \frac{1}{2}(3x^3 - x)\,dx = \frac{5}{16}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $c_3$ untuk fungsi di atas (harus $0$ karena $f(x) = \frac{1}{2}(x + |x|)$!).</li>
    <li>Verifikasi mengapa $c_3 = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 sebelum membahas fungsi jenis kedua $Q_n$ di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal langsung bagi latihan perluasan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan identitas $P_n$ ganjil/genap sebelum memeriksa apakah $f(x)$ benar-benar simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Legendre jenis kedua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas solusi kedua bebas linier $Q_n(x)$ dari persamaan Legendre yang bersifat singular (divergen logaritmik) di $x = \pm 1$.</p>

  <details>
  <summary><h3>A. Bentuk eksplisit Q_0(x) dan Q_1(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memverifikasi $Q_0(x) = \frac{1}{2}\ln\frac{1 + x}{1 - x}$ dan $Q_1(x) = \frac{x}{2}\ln\frac{1 + x}{1 - x} - 1$ memakai reduksi orde.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $n = 0$, $(1 - x^2)y' = C \implies y = \frac{C}{2}\ln\frac{1+x}{1-x} + D$.</li>
    <li>Syarat $Q_0(0) = 0$ dan $Q_0(x) = \operatorname{arctanh} x$.</li>
    <li>Reduksi orde untuk $Q_1$ dari $P_1 = x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi bebas linier kedua persamaan Legendre orde $n = 0, 1$ pada $(-1, 1)$ adalah $Q_0(x) = \frac{1}{2}\ln\frac{1+x}{1-x}$ dan $Q_1(x) = x Q_0(x) - 1$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi langsung:</p>
  <ol>
    <li>Turunkan $Q_0(x)$: $Q_0'(x) = \frac{1}{1 - x^2}$.</li>
    <li>Kalikan dengan $(1 - x^2)$: diperoleh konstanta $1$, sehingga $[(1-x^2)Q_0']' = 0$.</li>
    <li>Untuk $Q_1 = x Q_0 - 1$, hitung $Q_1' = Q_0 + \frac{x}{1-x^2}$ dan substitusikan ke persamaan $n = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $Q_1$ pada $n = 1$: $(1-x^2)Q_1' = (1-x^2)Q_0 + x$. Turunannya adalah $-2x Q_0 + 1 + 1 = -2x Q_0 + 2 = -2(x Q_0 - 1) = -2Q_1$. Jadi $[(1-x^2)Q_1']' + 2Q_1 = 0$ (lolos!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tunjukkan bahwa $Q_0(x)$ adalah fungsi ganjil dan $Q_1(x)$ adalah fungsi genap.</li>
    <li>Bandingkan paritas $Q_n$ terhadap $P_n$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk $|x| > 1$, logaritma diganti menjadi $\frac{1}{2}\ln\frac{x+1}{x-1}$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan solusi umum $y = c_1 P_n(x) + c_2 Q_n(x)$ dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $Q_0(x) = \ln\frac{1-x}{1+x}$ sehingga tanda terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Singularitas logaritmik di x = ±1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa setiap $Q_n(x)$ meledak menuju $\pm\infty$ saat $x \to \pm 1^{\mp}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $x \to 1^-$, $1 - x \to 0^+ \implies \ln\frac{1+x}{1-x} \to +\infty$.</li>
    <li>Di dalam $Q_n = P_n Q_0 - W_{n-1}$, koefisien $P_n(1) = 1 \neq 0$ menjamin divergensi.</li>
    <li>Alasan mengapa koefisien $c_2 = 0$ pada masalah bola penuh yang mencakup sumbu $\theta = 0, \pi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh fungsi Legendre jenis kedua $Q_n(x)$ memiliki singularitas logaritmik di $x = \pm 1$ karena suku $P_n(x) Q_0(x)$ tak terbatas saat $x \to \pm 1$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis batas ujung:</p>
  <ol>
    <li>Tulis $Q_n(x) = P_n(x) Q_0(x) - W_{n-1}(x)$ dengan $W_{n-1}$ polinom.</li>
    <li>Ambil limit $x \to 1^-$: $P_n(1) = 1$ sedangkan $W_{n-1}(1)$ berhingga.</li>
    <li>Simpulkan $|Q_n(x)| \to \infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada domain yang mencakup sumbu simetri ($0 \leq \theta \leq \pi$), potensial harus berhingga di kutub ($x = \pm 1$). Oleh sebab itu, suku $c_2 Q_n(x)$ wajib dibuang ($c_2 = 0$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung nilai $Q_0(0{,}9)$, $Q_0(0{,}99)$, dan $Q_0(0{,}999)$ untuk melihat pertumbuhan logaritmiknya.</li>
    <li>Tentukan domain sudut $\theta$ tempat $Q_n(\cos\theta)$ boleh dipertahankan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah domain kerucut yang mengecualikan sumbu polar tidak diperdalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara eksplisit syarat keterbatasan dari Bab 1.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang $Q_n$ bahkan pada masalah di mana sumbu $\theta = 0, \pi$ sebenarnya dihilangkan.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan rekursi Bonnet untuk Q_n(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $Q_2(x)$ dari $Q_0$ dan $Q_1$ memakai relasi Bonnet yang sama persis dengan $P_n(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$(n + 1)Q_{n+1}(x) = (2n + 1)x Q_n(x) - n Q_{n-1}(x)$.</li>
    <li>Polinom koreksi $W_{n-1}$ juga memenuhi rekursi yang sama.</li>
    <li>Menghasilkan $Q_2(x) = \frac{1}{2}(3x^2 - 1)Q_0(x) - \frac{3}{2}x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Legendre jenis kedua $Q_n(x)$ memenuhi relasi rekursi Bonnet yang identik dengan $P_n(x)$: $(n + 1)Q_{n+1}(x) = (2n + 1)x Q_n(x) - n Q_{n-1}(x)$ untuk $n \geq 1$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membangun $Q_2(x)$:</p>
  <ol>
    <li>Substitusi $n = 1$ ke rumus Bonnet: $2Q_2 = 3x Q_1 - Q_0$.</li>
    <li>Masukkan $Q_1 = x Q_0 - 1$.</li>
    <li>Kelompokkan suku $Q_0$ dan suku polinom: $Q_2 = \frac{1}{2}(3x^2 - 1)Q_0 - \frac{3}{2}x$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari langkah di atas: $2Q_2(x) = 3x(x Q_0 - 1) - Q_0 = (3x^2 - 1)Q_0 - 3x \implies Q_2(x) = P_2(x) Q_0(x) - \frac{3}{2}x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan Bonnet untuk mencari $Q_3(x)$ dalam bentuk $P_3(x) Q_0(x) - W_2(x)$.</li>
    <li>Periksa paritas $Q_2$ dan $Q_3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi integral Neumann.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan efisiensi Bonnet Bab 5 ke keluarga solusi kedua.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $Q_1$ memiliki suku $-1$, sehingga suku polinom $W_{n-1}$ hilang.</p>

  </details>

  <details>
  <summary><h3>D. Wronskian P_n dan Q_n sebagai bukti kebebasan linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $W(P_n, Q_n)(x) = \frac{1}{1 - x^2}$ menggunakan identitas Abel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari persamaan baku $p(x) = \frac{-2x}{1-x^2}$, diperoleh $W(x) = \frac{C}{1 - x^2}$.</li>
    <li>Evaluasi di $n = 0$: $W(1, Q_0) = Q_0'(x) = \frac{1}{1 - x^2} \implies C = 1$.</li>
    <li>Wronskian tak pernah nol di $(-1, 1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wronskian antara polinomial Legendre dan fungsi Legendre jenis kedua pada $(-1, 1)$ diberikan oleh $W(P_n, Q_n)(x) = \frac{1}{1 - x^2} \neq 0$, membuktikan keduanya bebas linier. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji Abel:</p>
  <ol>
    <li>Hitung $\exp(-\int \frac{-2x}{1-x^2}\,dx) = \exp(-\ln|1-x^2|) = \frac{1}{1-x^2}$.</li>
    <li>Verifikasi untuk $n = 1$: $P_1 Q_1' - P_1' Q_1 = x(Q_0 + \frac{x}{1-x^2}) - (x Q_0 - 1) = \frac{x^2}{1-x^2} + 1 = \frac{1}{1-x^2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di $x = 0$, $W(P_n, Q_n)(0) = 1$. Karena tidak pernah nol di seluruh $(-1, 1)$, solusi umum persamaan Legendre pada $(-1, 1)$ selalu dapat ditulis $y(x) = c_1 P_n(x) + c_2 Q_n(x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $W(P_0, Q_0)(0) = 1$.</li>
    <li>Gunakan Wronskian untuk menjelaskan mengapa $Q_n$ tidak mungkin kelipatan $P_n$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Variasi parameter tak homogen di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci teori struktur solusi umum Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda minus pada eksponen identitas Abel sehingga menulis $W(x) = 1 - x^2$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan penggunaan P_n dan Q_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan secara tepat kapan solusi harus memakai $c_1 P_n$ saja dan kapan wajib mempertahankan $c_1 P_n + c_2 Q_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain mencakup $\theta = 0$ atau $\pi$ $\implies c_2 = 0$.</li>
    <li>Domain cincin sudut $\theta \in [\pi/4, 3\pi/4]$ $\implies c_2$ tetap ada.</li>
    <li>Menulis deret $Q_0 = x + \frac{x^3}{3} + \frac{x^5}{5} + \dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan mempertahankan $Q_n(\cos\theta)$ bergantung sepenuhnya pada apakah kutub $\theta = 0, \pi$ ($x = \pm 1$) termasuk dalam domain fisis masalah. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan cepat:</p>
  <ol>
    <li>Ubah batas sudut $\theta$ ke batas $x = \cos\theta$.</li>
    <li>Jika $-1$ atau $+1$ berada di dalam domain dan solusi diminta terbatas, tetapkan $c_2 = 0$.</li>
    <li>Jika domain tertutup $[a, b] \subset (-1, 1)$, pertahankan kedua suku $c_1 P_n + c_2 Q_n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada masalah suhu bola penuh ($0 \leq \theta \leq \pi$), $x \in [-1, 1]$ sehingga wajib $c_2 = 0$. Pada bidang di antara dua kerucut $\frac{\pi}{6} \leq \theta \leq \frac{\pi}{3}$, $x \in [\frac{1}{2}, \frac{\sqrt{3}}{2}] \subset (-1, 1)$ sehingga kedua suku $P_n$ dan $Q_n$ terdefinisi baik dan harus dipertahankan.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Putuskan apakah $Q_n$ dibuang atau dipertahankan untuk domain $0 \leq \theta \leq \pi/2$ (belahan bola).</li>
    <li>Ekspansi 3 suku pertama $Q_0(x)$ di sekitar $x = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum beralih ke Legendre terasosiasi Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan penting bagi daftar kesalahan umum Bab 12.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap belahan bola ($0 \leq \theta \leq \pi/2$) tidak memuat kutub; padahal $\theta = 0$ ($x = 1$) tetap ada!</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Legendre terasosiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas persamaan Legendre ke kasus non-simetri sumbu (melibatkan sudut azimutal $\phi$), menghasilkan persamaan dan fungsi Legendre terasosiasi $P_\ell^m(x)$ dengan $0 \leq m \leq \ell$.</p>

  <details>
  <summary><h3>A. Persamaan Legendre terasosiasi dari Laplace bola penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali suku $-\frac{m^2}{1 - x^2}y$ pada persamaan Legendre terasosiasi $(1 - x^2)y'' - 2xy' + [\ell(\ell+1) - \frac{m^2}{1-x^2}]y = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan variabel penuh $u(r,\theta,\phi) = R(r)\Theta(\theta)\Phi(\phi)$.</li>
    <li>Syarat periodisitas $\Phi(\phi + 2\pi) = \Phi(\phi)$ memaksa $m \in \mathbb{Z}$.</li>
    <li>Saat $m = 0$, persamaan kembali ke Legendre biasa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Legendre terasosiasi berderajat $\ell$ dan orde $m$ berbentuk $\frac{d}{dx}[(1-x^2)y'] + \left[\ell(\ell+1) - \frac{m^2}{1-x^2}\right]y = 0$ pada $[-1, 1]$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi parameter:</p>
  <ol>
    <li>Cocokkan suku konstanta dengan $\ell(\ell + 1)$ untuk memperoleh derajat $\ell$.</li>
    <li>Cocokkan pembilang suku $\frac{-m^2}{1-x^2}$ untuk memperoleh $|m|$.</li>
    <li>Pastikan $|m| \leq \ell$ agar solusi terbatas di $x = \pm 1$ ada.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 2, m = 1$, persamaan menjadi $(1 - x^2)y'' - 2xy' + (6 - \frac{1}{1-x^2})y = 0$. Solusi terasosiasinya melibatkan faktor $\sqrt{1 - x^2} = \sin\theta$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan $\ell$ dan $|m|$ pada $\frac{d}{dx}[(1-x^2)y'] + (12 - \frac{4}{1-x^2})y = 0$.</li>
    <li>Periksa apakah $m = 5$ diizinkan bila $\ell = 3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Harmonisa bola penuh $Y_\ell^m(\theta, \phi)$ hanya disinggung sekilas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan Bab 1.B dari simetri sumbu ke bola penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira indeks $m$ boleh lebih besar daripada derajat $\ell$.</p>

  </details>

  <details>
  <summary><h3>B. Definisi fungsi Legendre terasosiasi melalui turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_\ell^m(x) = (1 - x^2)^{m/2} \frac{d^m}{dx^m} P_\ell(x)$ untuk $0 \leq m \leq \ell$ (tanpa atau dengan fase Condon-Shortley).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi buku teks matematika (tanpa $(-1)^m$) vs fisika kuantum (dengan $(-1)^m$).</li>
    <li>Mengapa $P_\ell^m(x) \equiv 0$ jika $m > \ell$ (turunan melebihi derajat polinom).</li>
    <li>Saat $m$ ganjil, $P_\ell^m$ bukan polinom murni karena memuat $\sqrt{1 - x^2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konvensi baku tanpa fase Condon-Shortley, fungsi Legendre terasosiasi didefinisikan oleh $P_\ell^m(x) = (1 - x^2)^{m/2} \frac{d^m}{dx^m} P_\ell(x)$ untuk $0 \leq m \leq \ell$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan eksplisit:</p>
  <ol>
    <li>Ambil polinomial Legendre $P_\ell(x)$ dari Bab 3.</li>
    <li>Turunkan sebanyak $m$ kali terhadap $x$.</li>
    <li>Kalikan hasil turunan dengan $(1 - x^2)^{m/2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 2$: $P_2^0(x) = P_2(x) = \frac{1}{2}(3x^2 - 1)$; $P_2^1(x) = (1-x^2)^{1/2}(3x) = 3x\sqrt{1-x^2}$; $P_2^2(x) = (1-x^2)(3) = 3(1-x^2)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $P_3^1(x)$, $P_3^2(x)$, dan $P_3^3(x)$ dari $P_3(x) = \frac{1}{2}(5x^3 - 3x)$.</li>
    <li>Catat perbedaan tanda bila konvensi $(-1)^m$ dipakai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvensi tanda harus selalu dinyatakan eksplisit sebelum memakai tabel eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung turunan $P_\ell$ dengan fungsi sudut $\sin^m\theta$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus bertanda $(-1)^m$ dan tanpa tanda dalam satu perhitungan.</p>

  </details>

  <details>
  <summary><h3>C. Ortogonalitas Legendre terasosiasi pada orde m tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $\int_{-1}^1 P_\ell^m(x) P_k^m(x)\,dx = \frac{2}{2\ell + 1}\frac{(\ell + m)!}{(\ell - m)!} \delta_{\ell k}$ saat $m$ tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde atas $m$ harus sama agar sifat ortogonalitas berlaku.</li>
    <li>Faktor norma bertambah sebesar $\frac{(\ell + m)!}{(\ell - m)!}$.</li>
    <li>Saat $m = 0$, rumus kembali ke $\frac{2}{2\ell + 1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk orde $m$ tetap, fungsi Legendre terasosiasi $\{P_\ell^m(x)\}_{\ell=m}^\infty$ ortogonal pada $[-1, 1]$ dengan norma kuadrat $\|P_\ell^m\|^2 = \frac{2}{2\ell + 1}\frac{(\ell + m)!}{(\ell - m)!}$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi norma:</p>
  <ol>
    <li>Pastikan kedua fungsi memiliki indeks atas $m$ yang sama.</li>
    <li>Bila $\ell \neq k$, langsung simpulkan integral $= 0$.</li>
    <li>Bila $\ell = k$, evaluasi $\frac{2}{2\ell+1}\frac{(\ell+m)!}{(\ell-m)!}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 2, m = 1$: $\|P_2^1\|^2 = \frac{2}{5} \cdot \frac{3!}{1!} = \frac{12}{5}$. Verifikasi langsung: $\int_{-1}^1 9x^2(1 - x^2)\,dx = 18(\frac{1}{3} - \frac{1}{5}) = 18(\frac{2}{15}) = \frac{12}{5}$ (cocok!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $\|P_2^2\|^2$ dan verifikasi langsung lewat $\int_{-1}^1 9(1 - x^2)^2\,dx$.</li>
    <li>Tentukan $\int_{-1}^1 P_2^1(x) P_3^1(x)\,dx$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ortogonalitas pada $\ell$ tetap dan $m$ berbeda melibatkan bobot $\frac{1}{1 - x^2}$.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan langsung norma Bab 7.A ke kasus $m > 0$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan $P_2^1$ dan $P_3^2$ ortogonal padahal indeks atas $m$-nya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Menulis bentuk sudut dalam cos theta dan sin theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan $P_\ell^m(\cos\theta)$ ke ekspresi trigonometri menggunakan $\sqrt{1 - \cos^2\theta} = \sin\theta$ (karena $\sin\theta \geq 0$ di $[0, \pi]$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $\theta \in [0, \pi]$, $\sin\theta \geq 0$ sehingga $\sqrt{1 - \cos^2\theta} = \sin\theta$ tanpa nilai mutlak.</li>
    <li>Pola umum $P_\ell^m(\cos\theta) = \sin^m\theta \cdot (\text{polinom dalam }\cos\theta)$.</li>
    <li>Menentukan garis nodal lintang di permukaan bola.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam koordinat sudut polar $\theta \in [0, \pi]$, substitusi $x = \cos\theta$ langsung mengubah faktor $(1 - x^2)^{m/2}$ menjadi $\sin^m\theta$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi ke sudut:</p>
  <ol>
    <li>Ganti $(1 - x^2)^{m/2}$ menjadi $\sin^m\theta$.</li>
    <li>Ganti setiap $x$ tersisa menjadi $\cos\theta$.</li>
    <li>Cek bahwa untuk $m > 0$, fungsi otomatis nol di kutub utara ($\theta = 0$) dan kutub selatan ($\theta = \pi$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 2$: $P_2^1(\cos\theta) = 3\sin\theta\cos\theta = \frac{3}{2}\sin 2\theta$, dan $P_2^2(\cos\theta) = 3\sin^2\theta$. Keduanya tepat nol di $\theta = 0$ dan $\theta = \pi$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis $P_3^1(\cos\theta)$ dan $P_3^3(\cos\theta)$ dalam $\sin\theta$ dan $\cos\theta$.</li>
    <li>Tentukan seluruh sudut $\theta \in [0, \pi]$ tempat $P_2^1(\cos\theta) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi 3D orbital atom dibahas pada fisika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Format standar saat membaca solusi bola penuh di Bab 15 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghilangkan tanda positif pada $\sin\theta$ di $\theta \in [0, \pi]$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun katalog kecil P_l^m untuk l <= 3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi matriks segitiga $P_\ell^m(x)$ untuk $\ell = 1, 2, 3$ dan $0 \leq m \leq \ell$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai batas $P_\ell^\ell(x) = (2\ell - 1)!! (1 - x^2)^{\ell/2}$.</li>
    <li>Paritas terhadap $x$: $P_\ell^m(-x) = (-1)^{\ell + m} P_\ell^m(x)$.</li>
    <li>Verifikasi jumlah nol di $(-1, 1)$ adalah $\ell - m$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya akar interior dari $P_\ell^m(x)$ pada $(-1, 1)$ tepat sama dengan $\ell - m$, dan paritasnya terhadap $x \to -x$ adalah $(-1)^{\ell + m}$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat:</p>
  <ol>
    <li>Hitung $P_\ell^0 = P_\ell$.</li>
    <li>Turunkan berulang sambil menambah pangkat $(1 - x^2)^{1/2}$.</li>
    <li>Cek jumlah akar interior $= \ell - m$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\ell = 3$: $P_3^0 = \frac{1}{2}(5x^3 - 3x)$ (3 akar), $P_3^1 = \frac{3}{2}(5x^2 - 1)\sqrt{1-x^2}$ (2 akar), $P_3^2 = 15x(1-x^2)$ (1 akar di $0$), $P_3^3 = 15(1-x^2)^{3/2}$ (0 akar interior).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $P_3^3(x) = (2(3)-1)!! (1 - x^2)^{3/2} = 15(1 - x^2)^{3/2}$.</li>
    <li>Hitung paritas $P_3^1(-x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Nilai $m$ negatif terkait dengan $m$ positif oleh faktor $(-1)^m \frac{(\ell - m)!}{(\ell + m)!}$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel referensi lengkap di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $15$ pada $P_3^2(x)$ saat menurunkan $\frac{1}{2}(5x^3 - 3x)$ dua kali.</p>

  </details>

  <details>
  <summary><h3>F. Uji perbedaan sifat Legendre biasa vs terasosiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan $P_\ell$ biasa cukup dan kapan wajib memakai $P_\ell^m$ berdasarkan simetri azimutal $\phi$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas tak bergantung $\phi$ $\implies m = 0$ (cukup $P_\ell$).</li>
    <li>Syarat batas memuat $\cos m\phi$ atau $\sin m\phi$ $\implies$ butuh $P_\ell^m$.</li>
    <li>Perbandingan nilai di kutub ($P_\ell(1) = 1$ vs $P_\ell^m(1) = 0$ untuk $m > 0$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri pembeda utama $m = 0$ vs $m > 0$ di kutub adalah: $P_\ell(1) = 1 \neq 0$, sedangkan $P_\ell^m(1) = 0$ untuk semua $m \geq 1$. <em>Rujukan: (Arfken, Weber, &amp; Harris, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat pemilihan basis:</p>
  <ol>
    <li>Periksa apakah syarat batas permukaan bola memuat sudut $\phi$.</li>
    <li>Jika tidak memuat $\phi$, cukup gunakan $P_\ell(\cos\theta)$.</li>
    <li>Jika memuat $\cos m\phi$ atau $\sin m\phi$, pasangkan dengan $P_\ell^m(\cos\theta)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Suhu permukaan bola $T(\theta, \phi) = T_0 \sin\theta\cos\phi$ memuat $\cos 1\phi$, sehingga membutuhkan $P_1^1(\cos\theta) = \sin\theta$ ($\ell = 1, m = 1$), bukan $P_1(\cos\theta) = \cos\theta$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan pasangan $(\ell, m)$ untuk $T(\theta, \phi) = 10\sin^2\theta\cos 2\phi$.</li>
    <li>Jelaskan mengapa $T$ di atas wajib bernilai $0$ di kedua kutub.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum menyusun tabel induk Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan terhadap Buku 12 (polinomial ortogonal lanjutan).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan deret $P_\ell(\cos\theta)$ murni untuk syarat batas yang berubah terhadap bujur $\phi$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel polinomial Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun tabel referensi terpadu $P_0(x)$ hingga $P_6(x)$, nilai khusus, norma, dan inversi monom untuk kerja cepat.</p>

  <details>
  <summary><h3>A. Kolom tingkat dan koefisien norma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca hubungan langsung antara indeks derajat $n$, nilai eigen $n(n+1)$, norma $\|P_n\|^2$, dan faktor normalisasi $c_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eigenvalue $\lambda_n = n(n + 1)$.</li>
    <li>Norma kuadrat $\|P_n\|^2 = \frac{2}{2n + 1}$.</li>
    <li>Faktor ekspansi $\frac{2n + 1}{2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris derajat $n$ pada tabel induk mengikat tiga bilangan kunci: $\lambda_n = n(n+1)$, $\|P_n\|^2 = \frac{2}{2n+1}$, dan $P_n(-1) = (-1)^n$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan tabel:</p>
  <ol>
    <li>Cari baris sesuai derajat $n$ (atau hitung $n$ dari $\lambda_n = n(n+1)$).</li>
    <li>Catat faktor $\frac{2n+1}{2}$ sebelum mulai mengintegralkan.</li>
    <li>Periksa paritas $(-1)^n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Baris $n = 4$: $\lambda_4 = 20$, $\|P_4\|^2 = \frac{2}{9}$, faktor koefisien $= \frac{9}{2}$, $P_4(0) = \frac{3}{8}$, $P_4(1) = 1$, $P_4(-1) = 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lengkapi baris $n = 5$ dan $n = 6$ untuk keenam besaran di atas.</li>
    <li>Tentukan derajat $n$ jika diketahui $\lambda_n = 56$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Polinom berderajat $n > 6$ sebaiknya dihitung dengan rekursi Bonnet (Bab 5.B).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, Bab 5, dan Bab 7 dalam satu referensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara nilai eigen $n(n+1)$ dengan penyebut norma $(2n+1)$.</p>

  </details>

  <details>
  <summary><h3>B. Kolom bentuk eksplisit P_0 sampai P_6</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan tabel bentuk eksplisit $P_0(x)$ hingga $P_6(x)$ secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$P_0 = 1$, $P_1 = x$, $P_2 = \frac{1}{2}(3x^2 - 1)$.</li>
    <li>$P_3 = \frac{1}{2}(5x^3 - 3x)$, $P_4 = \frac{1}{8}(35x^4 - 30x^2 + 3)$.</li>
    <li>$P_5 = \frac{1}{8}(63x^5 - 70x^3 + 15x)$, $P_6 = \frac{1}{16}(231x^6 - 315x^4 + 105x^2 - 5)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketujuh polinomial Legendre pertama memiliki penyebut pangkat dua yang selalu berasal dari faktor $2^n n!$ Rodrigues setelah disederhanakan: $1, 1, 2, 2, 8, 8, 16$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara verifikasi cepat setiap entri:</p>
  <ol>
    <li>Jumlahkan semua koefisien di dalam tanda kurung dan bagi dengan penyebutnya: harus tepat $1$.</li>
    <li>Cek koefisien konstanta (untuk $n$ genap) cocok dengan $P_{2m}(0)$.</li>
    <li>Cek pangkat tertinggi sama dengan $n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji cepat $P_6(x) = \frac{1}{16}(231x^6 - 315x^4 + 105x^2 - 5)$: jumlah pembilang $231 - 315 + 105 - 5 = 16$, dibagi $16$ tepat $1$! Suku konstanta $-\frac{5}{16}$ cocok dengan Bab 5.A.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan uji cepat serupa untuk $P_5(x)$.</li>
    <li>Hitung $P_5(0{,}5)$ memakai rumus tabel.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan $Q_n$ atau $P_\ell^m$ pada tabel utama ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan acuan pasti untuk latihan Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin tanda suku tengah pada $P_4, P_5, P_6$ (tanda harus selalu bergantian).</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian tabel inversi monom x^n ke P_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi dan memakai tabel kebalikan $1, x, x^2, x^3, x^4$ dalam basis $P_k$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$1 = P_0$, $x = P_1$.</li>
    <li>$x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2$.</li>
    <li>$x^3 = \frac{3}{5}P_1 + \frac{2}{5}P_3$, $x^4 = \frac{1}{5}P_0 + \frac{4}{7}P_2 + \frac{8}{35}P_4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inversi monom $x^n = \sum c_{nk} P_k(x)$ selalu memiliki koefisien tak negatif yang jumlah totalnya tepat sama dengan $1$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengisi baris baru $x^4$:</p>
  <ol>
    <li>Ambil koefisien $P_4$: $1 / (\frac{35}{8}) = \frac{8}{35}$.</li>
    <li>Kurangkan $\frac{8}{35} P_4 = x^4 - \frac{6}{7}x^2 + \frac{3}{35}$, sehingga sisa $\frac{6}{7}x^2 - \frac{3}{35}$.</li>
    <li>Ganti $x^2 = \frac{1}{3}P_0 + \frac{2}{3}P_2$: diperoleh $\frac{4}{7}P_2 + (\frac{2}{7} - \frac{3}{35})P_0 = \frac{4}{7}P_2 + \frac{1}{5}P_0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $x = 1$ pada $x^4 = \frac{1}{5}P_0 + \frac{4}{7}P_2 + \frac{8}{35}P_4$: $\frac{7 + 20 + 8}{35} = \frac{35}{35} = 1$. Uji $x = 0$: $\frac{1}{5}(1) + \frac{4}{7}(-\frac{1}{2}) + \frac{8}{35}(\frac{3}{8}) = \frac{7 - 10 + 3}{35} = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan bahwa $\int_{-1}^1 x^4\,dx = 2 \times \frac{1}{5} = \frac{2}{5}$ langsung dari koefisien $P_0$!</li>
    <li>Ubah $f(x) = 35x^4 - 1$ ke basis Legendre.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinom derajat $\leq 4$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat konversi fungsi polinom tanpa satu pun integral.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan sisa konstanta saat mengurangi kelipatan $P_4$.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi tabel dengan evaluasi titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada salah tulis dalam tabel menggunakan dua titik uji independen $x = 1$ dan $x = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek $P_n(1) = 1$ mendeteksi jumlah koefisien salah.</li>
    <li>Cek $P_n(0)$ memeriksa suku konstanta.</li>
    <li>Cek $P_n'(1) = n(n+1)/2$ mendeteksi kesalahan tersembunyi antar-suku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi tiga uji titik $P_n(1) = 1$, $P_n(0)$, dan $P_n'(1) = \frac{n(n+1)}{2}$ menangkap hampir seluruh kemungkinan salah ketik koefisien. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit tabel:</p>
  <ol>
    <li>Hitung jumlah koefisien ($P_n(1)$).</li>
    <li>Turunkan dan evaluasi jumlah $(k \cdot a_k)$ ($P_n'(1)$).</li>
    <li>Bandingkan dengan $\frac{n(n+1)}{2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $P_4(x) = \frac{1}{8}(35x^4 - 30x^2 + 3)$: $P_4'(1) = \frac{1}{8}(140 - 60) = \frac{80}{8} = 10 = \frac{4(5)}{2}$ (cocok!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji $P_5'(1) = 15$ dan $P_6'(1) = 21$ dari rumus tabel subbab B.</li>
    <li>Temukan kesalahan pada klaim palsu $P_4 = \frac{1}{8}(35x^4 - 28x^2 + 1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti analitik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan seluruh perhitungan yang merujuk tabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $P_n(1) = 1$ (klaim palsu di atas masih memenuhi $P_4(1) = 1$ tetapi gagal di $P_4'(1)$!).</p>

  </details>

  <details>
  <summary><h3>E. Lembar acuan ringkas untuk pengerjaan soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadatkan rumus-rumus inti Buku 11 (ODE, Rodrigues, Bonnet, ortogonalitas, norma, $c_n$, dan $P_0..P_4$) ke satu peta hafalan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu daftar 6 rumus wajib.</li>
    <li>Pengingat syarat selang $[-1, 1]$ dan normalisasi $P_n(1) = 1$.</li>
    <li>Penunjuk cepat ke $Q_n$ jika kutub tidak ada.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam rumus inti Buku 11 adalah: ODE Sturm-Liouville, Rodrigues, Bonnet, ortogonalitas $\delta_{mn}$, norma $\frac{2}{2n+1}$, dan koefisien $c_n = \frac{2n+1}{2}\int_{-1}^1 f P_n\,dx$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja 4 langkah soal Legendre:</p>
  <ol>
    <li>Identifikasi domain: apakah mencakup $x = \pm 1$?</li>
    <li>Tentukan derajat $n$ (atau $m, \ell$) dari syarat batas.</li>
    <li>Gunakan tabel monom bila $f$ polinom, atau integral paritas bila non-polinom.</li>
    <li>Uji akhir di $x = 1$ dan cek Parseval.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Contoh pemakaian cepat pada $T(\theta) = 3\cos^2\theta$: ganti $x = \cos\theta \implies 3x^2 = 3(\frac{1}{3}P_0 + \frac{2}{3}P_2) = P_0 + 2P_2$. Selesai dalam dua baris tanpa integral!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Terapkan alur 4 langkah pada $T(\theta) = 5\cos^3\theta - \cos\theta$.</li>
    <li>Tentukan koefisien $c_0, c_1, c_2, c_3$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kelompok referensi menuju analisis kesalahan Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai standar audit di Bab 12–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengerjakan integral panjang untuk $f(\theta) = 3\cos^2\theta$ padahal inversi monom langsung selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga kesalahan klasik saat menggunakan polinomial dan fungsi Legendre beserta cara mendiagnosis dan memperbaikinya secara tuntas.</p>

  <details>
  <summary><h3>A. Tertukar fungsi jenis pertama P_n dan kedua Q_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda divergensi $Q_n$ di $x = \pm 1$ dan memastikan pilihan solusi sesuai domain fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempertahankan $Q_n$ pada bola penuh menghasilkan potensial tak hingga di kutub.</li>
    <li>Membuang $Q_n$ secara otomatis pada ruang antar-kerucut menghilangkan derajat kebebasan.</li>
    <li>Uji evaluasi di $x = \pm 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling fatal pada masalah nilai batas bola adalah membiarkan $Q_n(\cos\theta)$ bertahan pada domain yang menyentuh sumbu polar ($\theta = 0$ atau $\pi$). <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbaikan:</p>
  <ol>
    <li>Periksa nilai $x = \cos\theta$ pada kedua batas sudut domain.</li>
    <li>Bila $x = 1$ atau $x = -1$ termasuk, wajib tetapkan $c_2 = 0$.</li>
    <li>Bila tidak termasuk, pertahankan $c_1 P_n + c_2 Q_n$ untuk memenuhi dua syarat batas sudut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada bola penuh, $y = c_1 P_2 + c_2 Q_2$ gagal terbatas di $\theta = 0$ bila $c_2 \neq 0$ karena $Q_2(1^-) = +\infty$. Koreksi: tetapkan $c_2 = 0$ sehingga hanya $c_1 P_2(\cos\theta)$ yang tersisa.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Audit solusi $u(r,\theta) = r[A P_1(\cos\theta) + B Q_1(\cos\theta)]$ di dalam bola penuh $r \leq R$.</li>
    <li>Tentukan konstanta yang wajib nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah singularitas di $r = 0$ (suku $r^{-(n+1)}$) dibahas di Bab 15 dan 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 9.B dan 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $Q_1(x)$ terbatas karena $P_1(0) = 0$; di $x = \pm 1$ tetap meledak.</p>

  </details>

  <details>
  <summary><h3>B. Salah menormalkan koefisien ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi tiga sumber galat normalisasi: lupa faktor $2$, terbalik $\frac{2}{2n+1}$, dan salah tanda selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengalikan integral dengan $\frac{2}{2n+1}$ alih-alih $\frac{2n+1}{2}$.</li>
    <li>Memakai faktor $\frac{2n+1}{2}$ pada integral $\int_0^1$ tanpa mengali $2$ dulu.</li>
    <li>Tertukar antara konvensi $P_n$ baku ($P_n(1)=1$) dan $\hat{P}_n$ ortonormal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus benar koefisien ekspansi $P_n$ baku pada $[-1, 1]$ adalah $c_n = \frac{2n+1}{2}\int_{-1}^1 f(x) P_n(x)\,dx$, bukan $\frac{2}{2n+1}$ atau $2n + 1$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran instan:</p>
  <ol>
    <li>Terapkan rumus koefisien Anda ke $f(x) = P_n(x)$ sendiri.</li>
    <li>Hasil wajib tepat $c_n = 1$ (bukan $\frac{4}{(2n+1)^2}$ atau $2$).</li>
    <li>Jika tidak $1$, segera koreksi faktor pengali di depan integral.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji pada $f = P_2$: jika keliru memakai $\frac{2}{2n+1} = \frac{2}{5}$, didapat $c_2 = \frac{2}{5} \cdot \frac{2}{5} = \frac{4}{25} \neq 1$. Dengan faktor benar $\frac{5}{2}$, didapat $c_2 = \frac{5}{2} \cdot \frac{2}{5} = 1$ (lolos!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji rumus koefisien Anda terhadap $f(x) = P_0(x) = 1$ pada $[-1, 1]$.</li>
    <li>Temukan faktor salah jika seseorang menghitung $c_0 = \int_{-1}^1 f(x)\,dx$ tanpa $\frac{1}{2}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus normalisasi $P_n$ baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi norma Bab 7 dengan ekspansi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menguji rumus sendiri pada kasus uji trivial $f(x) = 1$.</p>

  </details>

  <details>
  <summary><h3>C. Lupa derajat polinom dan paritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali salah indeks ketika nilai eigen $\lambda = n(n+1)$ tidak cocok dengan derajat $P_n$ atau paritasnya terbalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelesaikan $\lambda = 6$ sebagai $n = 6$ (padahal $n = 2$ karena $2 \cdot 3 = 6$).</li>
    <li>Menghilangkan suku $P_0$ dalam perluasan fungsi genap yang nilai rata-ratanya tak nol.</li>
    <li>Mengasumsikan $P_n(x)$ memuat semua pangkat $x^k$ di bawah $n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat $n$ terkait dengan nilai eigen melalui persamaan kuadrat $n(n + 1) = \lambda$, bukan $n = \lambda$ atau $n = \sqrt{\lambda}$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi:</p>
  <ol>
    <li>Selesaikan $n = \frac{-1 + \sqrt{1 + 4\lambda}}{2}$ untuk setiap $\lambda$ yang diberikan.</li>
    <li>Pastikan nilai $n$ bulat tak negatif.</li>
    <li>Pastikan seluruh pangkat dalam $P_n(x)$ berjarak dua ($n, n-2, n-4, \dots$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $(1-x^2)y'' - 2xy' + 12y = 0$: $\lambda = 12$, maka $n = \frac{-1 + \sqrt{49}}{2} = \frac{-1 + 7}{2} = 3$ (bukan $12$!). Solusi polinomialnya adalah $P_3(x) = \frac{1}{2}(5x^3 - 3x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Temukan kesalahan pada klaim bahwa $\lambda = 20$ menghasilkan $P_5(x)$.</li>
    <li>Tentukan derajat tepat untuk $\lambda = 2, 6, 20, 30$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nilai eigen non-bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah indeks sebelum masuk ke latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $P_2(x)$ harus punya suku $bx$ karena berderajat dua.</p>

  </details>

  <details>
  <summary><h3>D. Protokol audit perbaikan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai prosedur 4 tahap untuk melacak baris pertama penyebab galat pada perhitungan ekspansi Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: cek domain $[-1, 1]$ dan konvensi $P_n(1) = 1$.</li>
    <li>Tahap 2: cek derajat $n$ dan paritas fungsi $f$.</li>
    <li>Tahap 3: cek faktor $\frac{2n+1}{2}$ dan batas integral.</li>
    <li>Tahap 4: cek Parseval dan evaluasi titik uji $x = 0, 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesalahan numerik dalam ekspansi Fourier-Legendre terdeteksi tuntas oleh kombinasi uji $c_0$ (rata-rata), uji paritas, dan ketidaksamaan Bessel. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis:</p>
  <ol>
    <li>Bandingkan $c_0$ dengan rata-rata grafis $f(x)$ pada $[-1, 1]$.</li>
    <li>Pastikan $S_N(1) \approx f(1)$ dan $S_N(-1) \approx f(-1)$.</li>
    <li>Pastikan $\sum \frac{2}{2n+1} c_n^2 \leq \int_{-1}^1 f^2\,dx$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika seseorang memperoleh $c_0 = 2, c_2 = 1$ untuk $f(x) = x^2$, uji rata-rata langsung gagal ($c_0 = 2 > \max(x^2) = 1$!) dan uji $x = 1$ gagal ($2 + 1 = 3 \neq 1$). Kesalahan langsung tertangkap.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Audit klaim $f(x) = |x| \approx \frac{1}{2}P_0 + \frac{1}{2}P_1 + \frac{5}{8}P_2$ dan sebutkan minimal 2 pelanggarannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh perhitungan manual Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh cek Bab 1–11 ke satu daftar kerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke evaluasi potensial bola $u(r,\theta)$ padahal koefisien $c_n$ sudah gagal uji Parseval.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pra-kumpul koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit mandiri 4 butir untuk setiap deret perluasan Legendre sebelum beralih ke penafsiran fisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $P_n$ baku dinyatakan jelas.</li>
    <li>Seluruh koefisien yang nol karena paritas sudah dicoret.</li>
    <li>Tanda dan pecahan disederhanakan penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret perluasan siap pakai wajib lolos: bentuk sederhana, uji titik $x = 1$, uji paritas, dan batas Parseval. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan audit:</p>
  <ol>
    <li>Evaluasi $S_N(0)$ dan $S_N(1)$.</li>
    <li>Cek konsistensi paritas tiap suku terhadap $f$.</li>
    <li>Cek jumlah energi parsial tidak melampaui $\|f\|^2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $x^3 = \frac{3}{5}P_1 + \frac{2}{5}P_3$: (1) semua indeks ganjil; (2) $S(1) = \frac{3+2}{5} = 1 = 1^3$; (3) $S(0) = 0$; (4) Parseval $\frac{2}{3}(\frac{9}{25}) + \frac{2}{7}(\frac{4}{25}) = \frac{2}{7} = \int_{-1}^1 x^6\,dx$ (lolos penuh!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Jalankan audit 4 butir pada $f(x) = 3x^2 - 1 = 2P_2(x)$.</li>
    <li>Tulis satu catatan pencegahan kesalahan pribadi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kelompok teori/audit; Bab 13–14 murni latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk bank latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus koefisien tanpa menuliskan syarat domain $[-1, 1]$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan polinomial tingkat rendah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan terpandu membangun, menguji, dan memanipulasi polinomial Legendre $P_0(x)$ hingga $P_4(x)$ beserta bentuk inversinya.</p>

  <details>
  <summary><h3>A. Latihan tingkat dua: substitusi, akar, dan norma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan seluruh aspek $P_2(x)$ (verifikasi ODE, Rodrigues, akar, dan norma) tanpa melihat tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membangun $P_2$ dari deret pangkat dan dari Rodrigues.</li>
    <li>Menghitung akar $\pm 1/\sqrt{3}$.</li>
    <li>Menghitung norma kuadrat $\frac{2}{5}$ dan $P_2(0) = -\frac{1}{2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial $P_2(x) = \frac{1}{2}(3x^2 - 1)$ adalah kasus non-trivial pertama yang menampilkan akar irasional, nilai minimum negatif $-\frac{1}{2}$, dan aplikasi kuadrupol. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pengerjaan:</p>
  <ol>
    <li>Turunkan $P_2$ dari $(x^2 - 1)^2$ memakai Rodrigues.</li>
    <li>Uji substitusi ke $(1 - x^2)y'' - 2xy' + 6y = 0$.</li>
    <li>Hitung $\int_{-1}^1 P_2^2\,dx$ dan bandingkan dengan $\frac{2}{5}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Contoh terpandu: cari nilai $c$ agar $y(x) = cx^2 - 1$ merupakan kelipatan $P_2(x)$. Karena rasio koefisien $x^2$ terhadap konstanta di $P_2$ adalah $3 : (-1) = -3$, maka $c / (-1) = -3 \implies c = 3$, sehingga $y = 3x^2 - 1 = 2P_2(x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan seluruh nilai $x \in [-1, 1]$ tempat $P_2(x) = -\frac{1}{8}$.</li>
    <li>Hitung $\int_{-1}^1 (x^2 + 1) P_2(x)\,dx$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus derajat tiga dibahas di subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan inti Bab 2–7 pada $n = 2$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $P_2(x) = 3x^2 - 1$ lupa membagi faktor $2$.</p>

  </details>

  <details>
  <summary><h3>B. Latihan tingkat tiga: ganjil, akar, dan rekursi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $P_3(x) = \frac{1}{2}(5x^3 - 3x)$ dari Bonnet maupun Rodrigues serta menghitung akarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membangun $P_3$ dari $P_1, P_2$ lewat Bonnet.</li>
    <li>Mencari tiga akar $0, \pm\sqrt{3/5}$.</li>
    <li>Menghitung nilai ekstrem lokal di $x = \pm 1/\sqrt{5}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial $P_3(x) = \frac{1}{2}(5x^3 - 3x)$ memiliki sifat ganjil, tiga akar real di $(-1, 1)$, dan dua titik ekstrem lokal di $P_3'(x) = 0$. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan:</p>
  <ol>
    <li>Gunakan Bonnet $3P_3 = 5x P_2 - 2P_1$.</li>
    <li>Selesaikan $P_3'(x) = \frac{1}{2}(15x^2 - 3) = 0 \implies x = \pm 1/\sqrt{5}$.</li>
    <li>Evaluasi nilai ekstrem: $|P_3(\pm 1/\sqrt{5})| = \frac{1}{\sqrt{5}} \approx 0{,}4472 < 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji di $x = \frac{1}{\sqrt{5}}$: $P_3(\frac{1}{\sqrt{5}}) = \frac{1}{2}(\frac{5}{5\sqrt{5}} - \frac{3}{\sqrt{5}}) = \frac{1}{2}(-\frac{2}{\sqrt{5}}) = -\frac{1}{\sqrt{5}} \approx -0{,}4472$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan bahwa $\int_{-1}^1 x^3 P_3(x)\,dx = \frac{4}{35}$.</li>
    <li>Bandingkan dengan $\frac{2}{5} \cdot \|P_3\|^2 = \frac{2}{5}\cdot\frac{2}{7}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derajat 7+.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan pemahaman polinom ganjil sebelum soal campuran subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa akar $x = 0$ selalu muncul pada $P_n$ berderajat ganjil.</p>

  </details>

  <details>
  <summary><h3>C. Latihan campuran manipulasi dan inversi monom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan polinom campuran derajat $\leq 4$ ke basis $\{P_0, P_1, P_2, P_3, P_4\}$ secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi suku genap dan ganjil.</li>
    <li>Mengecek hasil dengan $x = 1, -1, 0$.</li>
    <li>Mengambil koefisien $P_0$ sebagai nilai rata-rata polinom di $[-1, 1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinom $f(x) = \sum_{k=0}^n a_k x^k$ memiliki representasi unik dalam basis Legendre yang langsung mengungkapkan nilai rata-ratanya ($\bar{f} = c_0$). <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat:</p>
  <ol>
    <li>Pecah $f$ menjadi bagian genap dan ganjil.</li>
    <li>Terapkan tabel inversi Bab 11.C.</li>
    <li>Jumlahkan suku sejenis dan uji di $x = 1$ dan $x = -1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = 2x^3 + 3x^2 - x + 4$: $2(\frac{3}{5}P_1 + \frac{2}{5}P_3) + 3(\frac{1}{3}P_0 + \frac{2}{3}P_2) - P_1 + 4P_0 = 5P_0 + \frac{1}{5}P_1 + 2P_2 + \frac{4}{5}P_3$. Cek $x = 1$: $5 + 0{,}2 + 2 + 0{,}8 = 8 = 2+3-1+4$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Nyatakan $f(x) = 5x^3 - 3x + 6x^2$ ke basis Legendre.</li>
    <li>Hitung $\int_{-1}^1 f(x)\,dx$ langsung dari koefisien $P_0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinom derajat $\leq 4$.</p>

  <h4>Keterkaitan</h4>
  <p>Mengasah kelancaran aljabar sebelum latihan integral Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan pecahan koefisien $P_1$ saat $x$ muncul dari dua suku berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan kunci beranotasi latihan tingkat rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan alur kerjanya dengan pembahasan langkah demi langkah yang dilengkapi uji balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $x = 1, -1, 0$.</li>
    <li>Penjelasan alasan pemilihan metode (Bonnet vs Rodrigues).</li>
    <li>Menandai titik jebakan tanda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan beranotasi menegaskan mengapa dua metode berbeda (Bonnet dan Rodrigues) wajib menghasilkan pecahan identik. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara memakai pembahasan:</p>
  <ol>
    <li>Kerjakan mandiri sebelum membaca kunci.</li>
    <li>Jika berbeda tanda, periksa kembali apakah $(x^2 - 1)^n$ atau $(1 - x^2)^n$ yang dipakai.</li>
    <li>Cek hasil akhir di $x = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kunci cek untuk latihan subbab A: $\int_{-1}^1 (x^2 + 1) P_2(x)\,dx = \int_{-1}^1 x^2 P_2(x)\,dx + 0 = \frac{2}{3}\cdot\frac{2}{5} = \frac{4}{15}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi jawaban subbab B dan C Anda terhadap uji titik $x = 1$ dan $x = -1$.</li>
    <li>Tulis satu langkah perbaikan jika sempat salah hitung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kemandirian latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Umpan balik langsung atas subbab A–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal kunci tanpa memahami alur inversi monom.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menebak paritas dan nilai di x = 0, ±1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $P_n(0), P_n(1), P_n(-1)$, dan nilai eigen $n(n+1)$ secara kilat untuk $n = 0..6$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa membuka tabel.</li>
    <li>Menggunakan pola selang-seling $P_{2m}(0)$.</li>
    <li>Menghitung $\lambda_n = n(n+1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan nilai istimewa membuat pemeriksaan cepat menjadi refleks dalam setiap perhitungan lanjutan. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan latihan cepat:</p>
  <ol>
    <li>Tutup tabel, jawab dalam 10 detik per nilai.</li>
    <li>Tulis $P_n(1), P_n(-1), P_n(0),$ dan $\lambda_n$.</li>
    <li>Cocokkan kembali dengan Bab 11.A.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n = 4$: $P_4(1) = 1$, $P_4(-1) = 1$, $P_4(0) = \frac{3}{8}$, $\lambda_4 = 20$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan keempat besaran tersebut untuk $n = 3, 5, 6$.</li>
    <li>Hitung selisih $P_4(1) - P_2(0)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus titik istimewa $0, 1, -1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih refleks identitas integral Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $P_2(0) = -\frac{1}{2}$ dan $P_6(0) = -\frac{5}{16}$ bertanda negatif.</p>

  </details>

  <details>
  <summary><h3>F. Uji keunikan derajat dan jumlah akar di (-1, 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa setiap $P_n$ buatan sendiri memiliki tepat $n$ akar real berbeda di $(-1, 1)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan uji perubahan tanda (teorema nilai antara).</li>
    <li>Memeriksa simetri akar $\pm x_i$.</li>
    <li>Tidak boleh ada akar di $|x| \geq 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji perubahan tanda di beberapa titik sampel pada $[-1, 1]$ memastikan secara cepat bahwa polinom hasil hitungan tidak kehilangan akar interior. <em>Rujukan: (Simmons, 2016).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji:</p>
  <ol>
    <li>Evaluasi $P_n$ di $x = -1, -0{,}5, 0, 0{,}5, 1$.</li>
    <li>Hitung banyak pergantian tanda berturut-turut.</li>
    <li>Jika paritas dan jumlah akar konsisten, polinom layak diuji lebih lanjut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $P_3(x)$: di $x = -1$ bernilai $-1$; di $-0{,}5$ bernilai $+0{,}4375$; di $0$ bernilai $0$; di $0{,}5$ bernilai $-0{,}4375$; di $1$ bernilai $+1$. Tampak jelas 3 akar: satu di $(-1, -0{,}5)$, satu tepat di $0$, dan satu di $(0{,}5, 1)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan uji titik sampel serupa pada $P_4(x)$ di $x = 0, 0{,}5, 1$ untuk menemukan letak 2 akar positifnya.</li>
    <li>Cocokkan dengan akar eksak Bab 3.B ($\approx 0{,}34$ dan $0{,}86$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 sebelum latihan perluasan ortogonal Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan visual atas sifat akar Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $x = 0$ dan $1$, sehingga melewatkan akar antara $0$ dan $0{,}5$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan perluasan ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan koefisien perluasan Fourier-Legendre $c_n = \frac{2n+1}{2}\int_{-1}^1 f(x) P_n(x)\,dx$ untuk fungsi sederhana, fungsi bersuku dua, dan fungsi sepotong-sepotong.</p>

  <details>
  <summary><h3>A. Latihan perluasan fungsi sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $c_0, c_1, c_2, c_3$ untuk fungsi dasar seperti $f(x) = x^2$, $|x|$, dan $\text{sgn}(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan paritas sebelum mengintegralkan.</li>
    <li>Menyandingkan metode inversi monom vs integral.</li>
    <li>Uji Parseval pada akhir hitungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dasar $x^2$, $|x|$, dan $\text{sgn}(x)$ membentuk pola acuan untuk hampir seluruh syarat batas permukaan bola. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan:</p>
  <ol>
    <li>Tentukan paritas $f(x)$.</li>
    <li>Hitung 3 koefisien tak nol pertama.</li>
    <li>Uji nilai jumlah parsial di $x = 0$ dan $x = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = \text{sgn}(x)$ ($-1$ di $x < 0$, $+1$ di $x > 0$): ganjil sehingga $c_{2k} = 0$. $c_1 = 3\int_0^1 x\,dx = \frac{3}{2}$; $c_3 = 7\int_0^1 \frac{1}{2}(5x^3 - 3x)\,dx = \frac{7}{2}(\frac{5}{4} - \frac{3}{2}) = -\frac{7}{8}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $c_5$ untuk $\text{sgn}(x)$.</li>
    <li>Verifikasi jumlah parsial $S_3(0{,}5)$ terhadap nilai eksak $1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi variabel selain $[-1, 1]$.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 pada latihan mandiri.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\int_{-1}^1 \text{sgn}(x) P_1\,dx = 2\int_0^1 P_1\,dx$, sehingga meleset faktor $2$.</p>

  </details>

  <details>
  <summary><h3>B. Latihan perluasan fungsi bersuku dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah fungsi jumlah $f(x) = f_1(x) + f_2(x)$ dan menjumlahkan koefisien masing-masing secara linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelinieran koefisien $c_n(af_1 + bf_2) = a c_n(f_1) + b c_n(f_2)$.</li>
    <li>Memisahkan bagian genap dan ganjil dari $f$.</li>
    <li>Menggabungkan inversi monom dengan fungsi tangga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat kelinieran membolehkan setiap fungsi bersuku dua dipecah menjadi bagian genap dan ganjil agar setiap koefisien dihitung dari separuh selang. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah efisien:</p>
  <ol>
    <li>Pecah $f(x)$ menjadi $f_1 + f_2$.</li>
    <li>Hitung koefisien masing-masing bagian secara terpisah.</li>
    <li>Jumlahkan kembali dan uji di $x = 0, 1, -1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = 1 + 2x^2$ pada $[-1, 1]$: $c_0 = 1 + 2(\frac{1}{3}) = \frac{5}{3}$, $c_2 = 2(\frac{2}{3}) = \frac{4}{3}$, dan semua $c_n$ lain nol. Cek $x = 1$: $\frac{5}{3} + \frac{4}{3} = 3 = 1 + 2$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan ekspansi $f(x) = 3x + |x|$ hingga $P_4$ dengan memanfaatkan hasil Bab 8.B.</li>
    <li>Cek hasil di $x = 1$ dan $x = -1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kombinasi dua suku elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dekomposisi syarat batas kompleks pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang dari awal padahal koefisien $|x|$ sudah diketahui.</p>

  </details>

  <details>
  <summary><h3>C. Latihan campuran dengan syarat batas setengah bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi fungsi yang bernilai nol di belahan selatan ($-1 \leq x < 0$) dan $f_+(x)$ di belahan utara ($0 < x \leq 1$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah batas $\theta \in [0, \pi/2]$ menjadi $x \in [0, 1]$.</li>
    <li>Menghitung $c_n = \frac{2n+1}{2}\int_0^1 f_+(x) P_n(x)\,dx$.</li>
    <li>Memperhatikan baik $n$ genap maupun ganjil umumnya tak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang aktif hanya di satu belahan bola tidak lagi genap maupun ganjil, sehingga suku $c_n$ genap dan ganjil sama-sama muncul. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja:</p>
  <ol>
    <li>Tulis ulang batas integral menjadi $[0, 1]$.</li>
    <li>Gunakan identitas turunan Bab 5.C bila $f_+(x)$ konstan.</li>
    <li>Uji nilai $S_N(0)$ harus mendekati $\frac{1}{2}f_+(0^+)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk belahan utara bersuhu $100$ dan selatan $0$: $f(x) = 100 H(x)$. Langsung dari Bab 8.A: $c_0 = 50$, $c_1 = 75$, $c_2 = 0$, $c_3 = -43{,}75$. Jadi $f(x) \approx 50P_0 + 75P_1 - 43{,}75P_3$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $S_3(0)$ (harus tepat $50$).</li>
    <li>Hitung $c_0, c_1, c_2$ bila belahan utara bersuhu $100\cos\theta = 100x$ dan selatan $0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ekstensi ke potensial ruang $u(r,\theta)$ dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Model dasar syarat batas belahan bola yang sering muncul di fisika.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $c_2 = 0$ selalu terjadi pada semua fungsi setengah bola (sebenarnya hanya kebetulan pada fungsi tangga konstan!).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan uji Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil latihan subbab A–C memakai uji energi Parseval $S_N = \sum_{n=0}^N \frac{2}{2n+1}c_n^2 \leq \|f\|^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung $\|f\|^2$ eksak.</li>
    <li>Menghitung porsi energi yang sudah tertangkap oleh $S_N$.</li>
    <li>Menafsirkan persentase akurasi aproksimasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio energi $S_N / \|f\|^2 \in [0, 1]$ memberikan ukuran kuantitatif langsung seberapa baik pemotongan $N$ mewakili fungsi asli. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji energi:</p>
  <ol>
    <li>Hitung $\|f\|^2 = \int_{-1}^1 f(x)^2\,dx$.</li>
    <li>Jumlahkan $\frac{2}{2n+1}c_n^2$ sampai $n = N$.</li>
    <li>Hitung persentase $100\% \times S_N / \|f\|^2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk fungsi tangga $H(x)$ ($0$ di $[-1,0)$, $1$ di $(0,1]$): $\|H\|^2 = 1$. Dari $c_0 = \frac{1}{2}, c_1 = \frac{3}{4}, c_3 = -\frac{7}{16}$: $S_3 = 2(\frac{1}{4}) + \frac{2}{3}(\frac{9}{16}) + \frac{2}{7}(\frac{49}{256}) = \frac{1}{2} + \frac{3}{8} + \frac{7}{128} = \frac{119}{128} \approx 93{,}0\%$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung persentase energi yang tertangkap oleh $S_2$ untuk $f(x) = |x|$ ($\|f\|^2 = \frac{2}{3}$).</li>
    <li>Jelaskan mengapa $|x|$ mencapai $> 99\%$ jauh lebih cepat daripada fungsi tangga.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis konvergensi titik demi titik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke teori energi Bab 7.C dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperoleh $S_N > \|f\|^2$ (bukti pasti ada salah hitung pada salah satu $c_n$!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat memeriksa derajat sisa galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah suku $N$ minimum agar galat energi $1 - S_N / \|f\|^2$ berada di bawah ambang tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi polinom derajat $d$: galat nol tepat di $N = d$.</li>
    <li>Fungsi kontinu berkuspa ($|x|$): $N = 2$ atau $4$ sudah sangat rapat.</li>
    <li>Fungsi lompat: membutuhkan lebih banyak suku ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelicinan fungsi menentukan orde pemotongan $N$: fungsi analitik konvergen sangat cepat, sedangkan fungsi diskontinu meluruh jauh lebih lambat. <em>Rujukan: (Szegő, 1975).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan $N$:</p>
  <ol>
    <li>Klasifikasikan $f$ sebagai polinom, kontinu tak mulus, atau lompat.</li>
    <li>Hitung rasio energi $S_N / \|f\|^2$ secara bertahap.</li>
    <li>Berhenti ketika sisa galat di bawah target (mis. $5\%$ atau $1\%$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $f(x) = |x|$ ($\|f\|^2 = \frac{2}{3}$): $S_0 = 2(\frac{1}{4}) = 0{,}5$ ($75{,}0\%$), $S_2 = 0{,}5 + \frac{2}{5}(\frac{25}{64}) = 0{,}65625$ ($98{,}4\%$), $S_4 = 0{,}65625 + \frac{2}{9}(\frac{9}{256}) = 0{,}66406$ ($99{,}6\%$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan $N$ minimum untuk $|x|$ agar galat energi $< 1\%$.</li>
    <li>Bandingkan dengan $H(x)$ yang pada $N = 3$ masih menyisakan galat $7{,}0\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum masuk ke aplikasi potensial bola Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal langsung bagi Bab 16 (Menaksir koefisien perluasan).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memakai $N = 2$ untuk semua jenis fungsi tanpa memeriksa ada tidaknya lompatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita potensial pada bola</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisis elektrostatika dan distribusi suhu tunak pada bola berjari-jari $R$ bersimetri sumbu menjadi deret harmonik bola $u(r, \theta) = \sum_{n=0}^\infty A_n r^n P_n(\cos\theta)$ (interior) atau $B_n r^{-(n+1)} P_n(\cos\theta)$ (eksterior).</p>

  <details>
  <summary><h3>A. Membaca model Laplace interior dan eksterior bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk radial $r^n$ (interior $r < R$) vs $r^{-(n+1)}$ (eksterior $r > R$) dari syarat keterbatasan di $r = 0$ atau $r \to \infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi radial persamaan Euler: $R_n(r) = A_n r^n + B_n r^{-(n+1)}$.</li>
    <li>Di dalam bola ($0 \leq r \leq R$): wajib $B_n = 0$ agar terbatas di pusat.</li>
    <li>Di luar bola ($r \geq R$): wajib $A_n = 0$ agar menuju $0$ saat $r \to \infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah potensial bersimetri sumbu $\nabla^2 u = 0$, solusi terbatas interior adalah $u_{\text{in}}(r,\theta) = \sum_{n=0}^\infty C_n \left(\frac{r}{R}\right)^n P_n(\cos\theta)$ dan eksterior adalah $u_{\text{out}}(r,\theta) = \sum_{n=0}^\infty C_n \left(\frac{R}{r}\right)^{n+1} P_n(\cos\theta)$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan:</p>
  <ol>
    <li>Tentukan domain radial: interior ($r \leq R$) atau eksterior ($r \geq R$).</li>
    <li>Buang suku radial yang divergen di $r = 0$ atau $r \to \infty$.</li>
    <li>Buang $Q_n(\cos\theta)$ karena bola mencakup sumbu $\theta = 0, \pi$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bola berjari-jari $R$ dengan potensial permukaan $V(\theta)$ menghasilkan faktor radial $(r/R)^n$ di dalam dan $(R/r)^{n+1}$ di luar. Kedua bentuk bernilai sama persis $1$ pada permukaan $r = R$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tuliskan bentuk umum potensial di dalam bola $r \leq 2$ dengan suhu permukaan $T(\theta)$.</li>
    <li>Tuliskan bentuk umum di luar bola $r \geq 2$ bila $T \to 0$ saat $r \to \infty$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kulit bola berongga ($R_1 < r < R_2$) dibahas di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 1.B dan Bab 8 dalam satu rumus terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memakai pangkat $r^{-n}$ untuk solusi eksterior alih-alih $r^{-(n+1)}$.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun perluasan syarat batas permukaan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan $u(R, \theta) = f(\cos\theta)$ untuk langsung menentukan koefisien $C_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $r = R$ membuat $(r/R)^n = 1$ dan $(R/r)^{n+1} = 1$.</li>
    <li>Gunakan inversi monom (Bab 11.C) bila $f(\cos\theta)$ berupa polinom $\cos\theta$.</li>
    <li>Gunakan integral Fourier-Legendre (Bab 8.A) bila $f$ sepotong-sepotong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien $C_n$ pada solusi potensial bola tepat sama dengan koefisien ekspansi Fourier-Legendre dari syarat batas permukaan $f(x) = u(R, \arccos x)$ pada $[-1, 1]$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan koefisien:</p>
  <ol>
    <li>Ubah syarat batas $u(R, \theta)$ menjadi fungsi $f(x)$ dengan $x = \cos\theta$.</li>
    <li>Uraikan $f(x) = \sum C_n P_n(x)$.</li>
    <li>Kalikan tiap suku $C_n P_n(\cos\theta)$ dengan $(r/R)^n$ (interior) atau $(R/r)^{n+1}$ (eksterior).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $u(R, \theta) = V_0 \cos^2\theta$, maka $f(x) = V_0 x^2 = V_0(\frac{1}{3}P_0 + \frac{2}{3}P_2)$. Solusi interior: $u_{\text{in}}(r,\theta) = V_0\left[\frac{1}{3} + \frac{2}{3}\left(\frac{r}{R}\right)^2 P_2(\cos\theta)\right]$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis solusi eksterior $u_{\text{out}}(r,\theta)$ untuk syarat batas $V_0\cos^2\theta$ yang sama.</li>
    <li>Tentukan $u_{\text{in}}(0, \theta)$ (nilai di pusat bola).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Syarat batas dengan ketergantungan $\phi$ membutuhkan $P_\ell^m$ (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 3.A/8.A dengan fisika potensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $P_2$ dengan $r^2$ tetapi lupa membagi $R^2$, sehingga dimensi menjadi salah.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung nilai potensial di sumbu polar dan pusat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $u(r, \theta)$ secara instan di pusat ($r = 0$), di kutub ($\theta = 0, \pi$), dan di ekuator ($\theta = \pi/2$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di pusat $r = 0$: hanya suku $n = 0$ bertahan ($u(0) = C_0$, rata-rata permukaan!).</li>
    <li>Di kutub utara $\theta = 0$: $P_n(1) = 1$.</li>
    <li>Di ekuator $\theta = \pi/2$: gunakan $P_n(0)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip nilai rata-rata harmonik tampak langsung dari ekspansi interior: pada pusat bola ($r = 0$), semua suku $n \geq 1$ lenyap sehingga $u(0) = C_0 = \frac{1}{2}\int_{-1}^1 f(x)\,dx$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi cepat:</p>
  <ol>
    <li>Untuk $r = 0$, ambil langsung $C_0$.</li>
    <li>Untuk $\theta = 0$, ganti $P_n$ dengan $1$.</li>
    <li>Untuk $\theta = \pi/2$, ganti $P_n$ dengan $P_n(0)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada solusi subbab B ($u(R,\theta) = V_0\cos^2\theta$): di pusat $u(0) = \frac{1}{3}V_0$. Di setengah jari-jari ($r = R/2$) pada sumbu polar ($\theta = 0$): $u(\frac{R}{2}, 0) = V_0(\frac{1}{3} + \frac{2}{3}\cdot\frac{1}{4}\cdot 1) = \frac{1}{2}V_0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $u(\frac{R}{2}, \frac{\pi}{2})$ (di ekuator pada $r = R/2$).</li>
    <li>Hitung potensial eksterior $u_{\text{out}}(2R, 0)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas medan listrik vektor $-\nabla u$ secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menafsirkan hasil aljabar sebagai informasi fisis konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira di pusat bola $u(0) = 0$ secara otomatis.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa peluruhan radial dan prinsip maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi jawaban potensial bola memakai prinsip maksimum: $\min f \leq u_{\text{in}}(r,\theta) \leq \max f$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial harmonik interior tidak punya ekstrem lokal di dalam bola.</li>
    <li>Suku orde tinggi $(r/R)^n$ meluruh eksponensial menuju pusat bola.</li>
    <li>Uji kesamaan dimensi dan nilai pada $r = R$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip maksimum menjamin bahwa pada setiap titik interior $r < R$, nilai $u_{\text{in}}(r, \theta)$ harus berada di antara nilai minimum dan maksimum syarat batas permukaan $f$. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit fisis:</p>
  <ol>
    <li>Tentukan $\min f$ dan $\max f$ di permukaan bola.</li>
    <li>Cek $u(0) = C_0$ dan beberapa titik interior berada dalam rentang tersebut.</li>
    <li>Cek $u_{\text{out}}(r,\theta)$ meluruh menuju $0$ saat $r \to \infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $V(\theta) = V_0\cos^2\theta$, rentang permukaan adalah $[0, V_0]$. Cek hasil subbab C: $u(0) = \frac{1}{3}V_0 \in [0, V_0]$, $u(R/2, 0) = \frac{1}{2}V_0 \in [0, V_0]$, dan $u(R/2, \pi/2) = \frac{1}{4}V_0 \in [0, V_0]$ (semua lolos!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Periksa konsistensi dimensi seluruh suku $u_{\text{in}}$ dan $u_{\text{out}}$.</li>
    <li>Jelaskan mengapa di $r \gg R$, suku monopol $C_0 (R/r)$ mendominasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis multipol tinggi (kuadrupol/oktupol) dibahas singkat di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi filter keamanan hasil sebelum menaksir koefisien di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda sehingga memperoleh $u(0) < 0$ untuk batas permukaan yang selalu positif.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan 4 blok pemodelan potensial bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis laporan ringkas masalah bola bersimetri sumbu dalam 4 blok: Domain, Ekspansi, Evaluasi, dan Uji Batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan syarat batas dalam $x = \cos\theta$.</li>
    <li>Memilih $(r/R)^n$ atau $(R/r)^{n+1}$ dengan alasan fisis jelas.</li>
    <li>Mencantumkan uji $r = R$ dan prinsip maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan 4 blok memastikan setiap keputusan membuang $Q_n$ atau membuang salah satu suku radial tercatat secara transparan. <em>Rujukan: (Boas, 2006).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penulisan:</p>
  <ol>
    <li>Domain: sebutkan interior/eksterior, jari-jari $R$, dan simetri sumbu.</li>
    <li>Ekspansi: tulis deret $u$ dan nilai $C_n$.</li>
    <li>Evaluasi: sajikan nilai di pusat/kutub/ekuator.</li>
    <li>Uji Batas: verifikasi $u(R,\theta) = f(\theta)$ dan batas prinsip maksimum.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Contoh simpulan: 'Untuk bola konduktor bersuhu belahan utara $100^\circ\text{C}$ dan selatan $0^\circ\text{C}$, suhu pusat bola adalah tepat $50^\circ\text{C}$ ($C_0 = 50$), dan pada $r = R/2$ suhu kutub utara sekitar $82{,}0^\circ\text{C}$ ($50 + 37{,}5 - 5{,}47$).'</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Susun laporan 4 blok untuk $u(R, \theta) = 60\cos\theta$ di dalam dan luar bola.</li>
    <li>Bandingkan nilai $u_{\text{in}}(R/2, 0)$ dan $u_{\text{out}}(2R, 0)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum analisis penaksiran koefisien Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka kerja langsung untuk kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengevaluasi suhu/potensial pada satuan aslinya (°C atau Volt).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir koefisien perluasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menaksir orde besaran dan laju peluruhan koefisien $C_n$, serta berapa banyak suku yang diperlukan agar deret potensial bola akurat pada jari-jari tertentu.</p>

  <details>
  <summary><h3>A. Contoh perbandingan dua tingkat pertama vs deret lebih panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan akurasi jumlah parsial 2 suku ($S_1$) terhadap 4 suku ($S_3$) pada jari-jari interior $r < R$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor peredam radial $(r/R)^n$ menekan suku tinggi sangat cepat di dekat pusat.</li>
    <li>Pada $r = 0{,}5R$, faktor $(0{,}5)^3 = 0{,}125$ dan $(0{,}5)^5 = 0{,}03125$.</li>
    <li>Konvergensi makin lambat saat $r \to R$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam bola ($r < R$), faktor radial $(r/R)^n$ bertindak sebagai peredam eksponensial sehingga deret dua atau tiga suku pertama sering sudah sangat akurat di $r \leq R/2$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan:</p>
  <ol>
    <li>Hitung rasio $\rho = r / R < 1$.</li>
    <li>Evaluasi suku $C_n \rho^n P_n(\cos\theta)$ untuk $n = 0, 1, 2, 3$.</li>
    <li>Bandingkan magnitudo suku terakhir terhadap $C_0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada bola tangga suhu $0/100^\circ\text{C}$ ($C_0 = 50, C_1 = 75, C_3 = -43{,}75$) di kutub utara ($\theta = 0$) pada $r = 0{,}5R$: $S_1 = 50 + 37{,}5 = 87{,}5^\circ\text{C}$; suku $n = 3$ hanya $-43{,}75(0{,}125) = -5{,}47^\circ\text{C}$, sehingga $S_3 = 82{,}03^\circ\text{C}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Ulangi perbandingan di $r = 0{,}2R$ dan di $r = 0{,}9R$.</li>
    <li>Jelaskan mengapa di $r = 0{,}9R$ dua suku pertama jauh tidak memadai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup akselerasi konvergensi Shanks/Aitken.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan analisis Bab 15.C dengan sudut pandang akurasi numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah suku yang sama untuk $r = 0{,}2R$ dan $r = 0{,}95R$.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran tanda dan besar koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah $|C_n|$ harus meluruh dan memvalidasi bahwa $|C_n| \leq \frac{2n+1}{2} \|f\|_\infty \cdot 2$ (atau Cauchy-Schwarz).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksamaan Cauchy-Schwarz: $|C_n| \leq \sqrt{\frac{2n+1}{2}} \|f\|_2$.</li>
    <li>Uji cepat $|C_0| \leq \max|f(x)|$.</li>
    <li>Konsistensi tanda $C_1$ dengan apakah belahan utara lebih tinggi dari selatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksamaan Cauchy-Schwarz memberi batas atas mutlak $|C_n| \leq \sqrt{\frac{2n+1}{2}} \|f\|_2$, sedangkan $C_0$ wajib selalu berada di dalam $[\min f, \max f]$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji kewajaran:</p>
  <ol>
    <li>Cek $\min f \leq C_0 \leq \max f$.</li>
    <li>Jika $f$ cenderung besar di kutub utara ($x > 0$), $C_1$ harus positif.</li>
    <li>Cek setiap $|C_n|$ tidak melanggar batas Cauchy-Schwarz.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk fungsi tangga $H(x)$ ($\|H\|_2 = 1$): batas untuk $n = 3$ adalah $|C_3| \leq \sqrt{7/2} \approx 1{,}871$. Nilai eksak $|C_3| = \frac{7}{16} = 0{,}4375 \ll 1{,}871$ (sangat wajar!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Cek batas Cauchy-Schwarz untuk $C_2$ pada $f(x) = |x|$.</li>
    <li>Tentukan tanda $C_1$ bila belahan selatan bersuhu $100$ dan utara $0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas tajam untuk fungsi analitik dibahas sepintas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas $|P_n(x)| \leq 1$ (Bab 3.D) dengan verifikasi koefisien.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima nilai $C_0$ yang melebihi nilai maksimum fungsi $f$.</p>

  </details>

  <details>
  <summary><h3>C. Batas atas galat pemotongan di interior bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas atas galat $|u - S_N| \leq \sum_{n=N+1}^\infty |C_n| \rho^n$ untuk titik $r = \rho R < R$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan $|P_n(\cos\theta)| \leq 1$ pada seluruh $[-1, 1]$.</li>
    <li>Jika $|C_n| \leq M$ seragam, ekor deret dibatasi oleh deret geometri $\frac{M \rho^{N+1}}{1 - \rho}$.</li>
    <li>Berlaku seragam untuk semua sudut $\theta$ sekaligus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $|C_n| \leq M$ untuk seluruh $n > N$, galat pemotongan potensial pada jari-jari $\rho = r/R < 1$ dibatasi secara seragam oleh $|u(r,\theta) - S_N(r,\theta)| \leq M \frac{\rho^{N+1}}{1 - \rho}$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir galat:</p>
  <ol>
    <li>Tentukan batas atas $M$ bagi $|C_n|$ (misalnya dari Cauchy-Schwarz atau pola $C_n$).</li>
    <li>Substitusikan $\rho = r/R$ ke rumus deret geometri $\frac{M \rho^{N+1}}{1 - \rho}$.</li>
    <li>Pilih $N$ sehingga batas galat lebih kecil dari toleransi desain.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada bola tangga $0/100$ ($M = 100$ sebagai batas kasar aman) di $\rho = 0{,}5$, memilih $N = 9$ memberi ekor $\leq 100 \cdot \frac{0{,}5^{10}}{0{,}5} = 100 \cdot 0{,}00195 = 0{,}195^\circ\text{C}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $N$ yang diperlukan bila toleransi galat $\leq 0{,}1^\circ\text{C}$ pada $\rho = 0{,}5$.</li>
    <li>Bandingkan dengan kasus $\rho = 0{,}25$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sama persis berlaku untuk eksterior dengan mengganti $\rho = R/r < 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi potensial Bab 15 dengan jaminan batas galat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai batas deret geometri di $\rho = 1$ (penyebut $1 - \rho$ menjadi nol).</p>

  </details>

  <details>
  <summary><h3>D. Menaksir orde dominan pada jarak jauh (multipol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa di luar bola ($r \gg R$), suku monopol ($n = 0$), dipol ($n = 1$), atau kuadrupol ($n = 2$) pertama yang tak nol mendominasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku monopol meluruh sebagai $1/r$.</li>
    <li>Suku dipol meluruh sebagai $1/r^2$.</li>
    <li>Suku kuadrupol meluruh sebagai $1/r^3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan eksterior $u_{\text{out}}(r,\theta) = \sum C_n (R/r)^{n+1} P_n(\cos\theta)$, suku dengan indeks terkecil $n$ yang memenuhi $C_n \neq 0$ mendominasi perilaku asimtotik saat $r \to \infty$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis jarak jauh:</p>
  <ol>
    <li>Daftar $C_0, C_1, C_2$ dari syarat batas permukaan.</li>
    <li>Tentukan indeks pertama $n^*$ yang koefisiennya tak nol.</li>
    <li>Aproksimasi medan jauh dengan $C_{n^*} (R/r)^{n^*+1} P_{n^*}(\cos\theta)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada bola dengan potensial permukaan $V(\theta) = V_0 \cos\theta$ (dipol murni), $C_0 = 0, C_1 = V_0$, sehingga seluruh medan eksterior adalah $V_0 (R/r)^2 \cos\theta$ yang meluruh sebagai $1/r^2$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan suku dominan jarak jauh untuk $V(\theta) = V_0(3\cos^2\theta - 1)$.</li>
    <li>Tentukan laju peluruhannya terhadap $r$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi multipol muatan diskret 3D dibahas di buku elektrodinamika.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan tafsiran fisis langsung bagi indeks $n$ pada $u_{\text{out}}$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua medan luar bola selalu meluruh sebagai $1/r$ meski $C_0 = 0$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menaksir energi vs orde pemotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan seberapa cepat jumlah suku $N$ menangkap $95\%$ energi syarat batas untuk fungsi mulus vs fungsi diskontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinom berderajat $d$: selesai eksak di $N = d$.</li>
    <li>Fungsi $|x|$: $98{,}4\%$ di $N = 2$.</li>
    <li>Fungsi tangga: $93{,}0\%$ di $N = 3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan $N$ yang ekonomis bergantung baik pada kelicinan fungsi permukaan maupun pada rasio jarak $\rho = r/R$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Periksa apakah $f$ polinom, kontinu berkuspa, atau lompat.</li>
    <li>Hitung $S_N / \|f\|^2$ hingga mencapai target.</li>
    <li>Jika mengevaluasi jauh dari permukaan ($\rho \leq 0{,}5$), cukup kurangi $N$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f(x) = x^2$, pada $N = 2$ energi sudah tepat $100\%$. Menambah $N = 4, 6$ hanya menghasilkan koefisien nol.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan $N$ minimum untuk mencapai $> 99\%$ energi pada $f(x) = |x|$.</li>
    <li>Taksir apakah $N = 2$ cukup untuk $f(x) = 1 + 0{,}1\cos^3\theta$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada taksiran tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Parseval Bab 7.C dan analisis galat subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan terlalu banyak suku ketika galat sudah jauh di bawah kebutuhan.</p>

  </details>

  <details>
  <summary><h3>F. Uji perbandingan koefisien analitik vs taksiran kasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah koefisien yang diperoleh dari integral numerik/trapezoid sederhana konsisten dengan hasil analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 3 titik Simpson pada $\int_{-1}^1 f(x) P_n(x)\,dx$.</li>
    <li>Deteksi kesalahan tanda dan faktor pengali 2.</li>
    <li>Validasi sebelum menyusun laporan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson 3 titik $\int_{-1}^1 h(x)\,dx \approx \frac{1}{3}[h(-1) + 4h(0) + h(1)]$ tepat untuk seluruh polinom hingga derajat $3$, sehingga sangat ideal sebagai alat cek cepat. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji Simpson:</p>
  <ol>
    <li>Tetapkan $h(x) = f(x) P_n(x)$.</li>
    <li>Evaluasi $h(-1), h(0), h(1)$.</li>
    <li>Hitung $I \approx \frac{1}{3}[h(-1) + 4h(0) + h(1)]$ lalu kalikan $\frac{2n+1}{2}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $c_0$ pada $f(x) = |x|$: $h(-1) = 1, h(0) = 0, h(1) = 1 \implies I \approx \frac{2}{3} = 0{,}667$ (taksiran kasar, eksaknya $1$) karena $|x|$ tidak terdiferensialkan di $0$. Uji $c_2$ pada $f(x) = x^2$: $h(-1) = 1, h(0) = 0, h(1) = 1$ (tepat $4/3$ untuk derajat 4? Tidak, $x^2 P_2$ derajat 4 sehingga Simpson sedikit meleset: $\frac{2}{3}$ vs $\frac{4}{15}$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan Simpson untuk menghitung eksak $c_1$ pada $f(x) = x^2 + x$ (derajat $h$ adalah $3$, jadi wajib eksak!).</li>
    <li>Bandingkan dengan $c_1 = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum syarat batas kulit bola Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi cek silang cepat saat mengerjakan soal lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Simpson 3 titik selalu eksak untuk integran berderajat $4$ atau tak mulus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Legendre dan syarat batas bola</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas pemodelan bola penuh menjadi kulit bola berongga ($R_1 < r < R_2$) dan dua jenis syarat batas: Dirichlet (nilai diketahui) serta Neumann (fluks/turunan radial diketahui).</p>

  <details>
  <summary><h3>A. Syarat batas kulit bola berongga R_1 < r < R_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan kedua suku radial $A_n r^n + B_n r^{-(n+1)}$ pada domain kulit bola yang tidak memuat $r = 0$ maupun $r = \infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedua koefisien $A_n, B_n$ bertahan dan ditentukan dari sistem linier $2\times 2$.</li>
    <li>Persamaan pada $r = R_1$ dan $r = R_2$.</li>
    <li>Kasus khusus bila $R_1 \to 0$ mengembalikan solusi interior.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kulit bola berongga $R_1 \leq r \leq R_2$, solusi umum bersimetri sumbu adalah $u(r,\theta) = \sum_{n=0}^\infty \left(A_n r^n + \frac{B_n}{r^{n+1}}\right) P_n(\cos\theta)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan sistem $2 \times 2$ tiap mode $n$:</p>
  <ol>
    <li>Ekspansi syarat batas dalam $f_1(x)$ dan luar $f_2(x)$ menjadi koefisien $c_{1,n}$ dan $c_{2,n}$.</li>
    <li>Susun $A_n R_1^n + B_n R_1^{-(n+1)} = c_{1,n}$ dan $A_n R_2^n + B_n R_2^{-(n+1)} = c_{2,n}$.</li>
    <li>Selesaikan untuk $A_n$ dan $B_n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk mode $n = 0$ (simetri penuh bola) dengan $u(R_1) = T_1$ dan $u(R_2) = T_2$: diperoleh $A_0 + B_0/R_1 = T_1$ dan $A_0 + B_0/R_2 = T_2$. Bila $R_1 = 1, R_2 = 2, T_1 = 100, T_2 = 0$: didapat $B_0 = 200, A_0 = -100$, sehingga $u(r) = \frac{200}{r} - 100$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan sistem $2\times 2$ untuk mode $n = 1$ dengan $R_1 = 1, R_2 = 2, c_{1,1} = 0, c_{2,1} = 7$.</li>
    <li>Verifikasi jawaban Anda di $r = 1$ dan $r = 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinat bola pipih atau lonjong.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan domain radial Bab 15.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang suku $B_n / r^{n+1}$ pada kulit bola padahal titik $r = 0$ tidak ada di dalam domain.</p>

  </details>

  <details>
  <summary><h3>B. Syarat batas Neumann (turunan radial) pada permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat kompatibilitas fluks nol $\int_{-1}^1 g(x)\,dx = 0$ untuk masalah Neumann interior serta mencari koefisien $C_n$ untuk $n \geq 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan radial $\frac{\partial u}{\partial r}(R, \theta) = \sum_{n=1}^\infty n C_n \frac{1}{R} P_n(\cos\theta)$.</li>
    <li>Suku $n = 0$ lenyap saat diturunkan, sehingga $C_0$ bebas (unik hingga konstanta).</li>
    <li>Syarat eksistensi interior: koefisien $n = 0$ dari $g(x)$ harus nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah Neumann interior $\frac{\partial u}{\partial r}(R, \theta) = g(\cos\theta)$, solusi ada hanya jika $\int_{-1}^1 g(x)\,dx = 0$, dan koefisiennya diberikan oleh $C_n = \frac{R}{n} g_n$ untuk $n \geq 1$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian:</p>
  <ol>
    <li>Ekspansi fungsi fluks $g(x) = \sum g_n P_n(x)$.</li>
    <li>Periksa syarat kompatibilitas $g_0 = 0$.</li>
    <li>Hitung $C_n = (R/n) g_n$ untuk $n \geq 1$ dan biarkan $C_0$ sebagai konstanta sembarang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika fluks panas permukaan bola adalah $\frac{\partial u}{\partial r}(R, \theta) = q_0 \cos\theta = q_0 P_1(\cos\theta)$, maka $g_0 = 0$ (lolos!) dan $g_1 = q_0$. Solusinya $u(r,\theta) = C_0 + q_0 r \cos\theta$ (gradien linier seragam!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji apakah $\frac{\partial u}{\partial r}(R, \theta) = 5 + 3\cos\theta$ memiliki solusi tunak interior.</li>
    <li>Selesaikan untuk $g(\cos\theta) = q_0 P_2(\cos\theta)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus fluks eksterior tidak menuntut $g_0 = 0$ karena $-(n+1)$ tidak pernah nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran penting pangkat $r^n$ saat diturunkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $n = 0$ pada rumus Neumann alih-alih mengecek $g_0 = 0$.</p>

  </details>

  <details>
  <summary><h3>C. Bola dalam medan listrik luar seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan potensial di luar bola konduktor ditanahkan ($u(R, \theta) = 0$) yang berada dalam medan seragam $u \to -E_0 r\cos\theta$ saat $r \to \infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtotik jauh memaksa $A_1 = -E_0$ dan semua $A_n = 0$ ($n \geq 2$).</li>
    <li>Syarat batas $u(R, \theta) = 0$ menentukan $B_1 = E_0 R^3$.</li>
    <li>Hasil klasik: $u(r,\theta) = -E_0 r(1 - \frac{R^3}{r^3})\cos\theta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola konduktor ditanahkan berjari-jari $R$ dalam medan seragam $E_0 \hat{z}$, superposisi mode $n = 1$ menghasilkan $u(r,\theta) = -E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta$ untuk $r \geq R$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan:</p>
  <ol>
    <li>Tulis $u(r,\theta) = -E_0 r P_1(\cos\theta) + \sum B_n r^{-(n+1)} P_n(\cos\theta)$.</li>
    <li>Terapkan syarat $u(R, \theta) = 0$: untuk $n = 1$ diperoleh $-E_0 R + B_1 / R^2 = 0 \implies B_1 = E_0 R^3$.</li>
    <li>Semua $B_n$ untuk $n \neq 1$ bernilai nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di permukaan $r = R$, medan radial adalah $E_r(R, \theta) = -\frac{\partial u}{\partial r}(R, \theta) = 3E_0\cos\theta$. Puncak medan listrik di kutub adalah tepat $3$ kali medan seragam luar!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $u(R, \theta) = 0$ dan $\lim_{r\to\infty} u / (-E_0 r\cos\theta) = 1$.</li>
    <li>Hitung $E_r(R, \theta)$ untuk bola konduktor terisolasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bola dielektrik dibahas singkat sebagai catatan pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi paling ikonik dari mode $n = 1$ Legendre.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam kasus medan seragam luar, suku $A_1 r$ wajib dipertahankan di luar bola.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung potensial dengan syarat batas kontinu di r = R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyambung solusi interior dan eksterior pada permukaan $r = R$ dengan syarat kontinuitas $u_{\text{in}}(R,\theta) = u_{\text{out}}(R,\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas nilai $u$ menyamakan koefisien $P_n$ dari kedua sisi.</li>
    <li>Lompatan turunan radial $-\frac{\partial u}{\partial r}$ sebanding dengan rapat muatan permukaan $\sigma(\theta)$.</li>
    <li>Aplikasi langsung hukum Gauss permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kulit bola bermuatan $\sigma(\theta) = \sum \sigma_n P_n(\cos\theta)$, kontinuitas potensial bersama lompatan fluks $\epsilon_0\left(\left.\frac{\partial u_{\text{in}}}{\partial r}\right|_R - \left.\frac{\partial u_{\text{out}}}{\partial r}\right|_R\right) = \sigma$ memberi $C_n = \frac{R \sigma_n}{\epsilon_0 (2n + 1)}$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyambungan:</p>
  <ol>
    <li>Tulis $u_{\text{in}}$ dan $u_{\text{out}}$ dengan koefisien $C_n$ sama (otomatis kontinu).</li>
    <li>Hitung selisih turunan radial di $r = R$: $\frac{n}{R}C_n - \frac{-(n+1)}{R}C_n = \frac{2n+1}{R}C_n$.</li>
    <li>Samakan dengan $\sigma_n / \epsilon_0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila rapat muatan seragam $\sigma_0$ ($\sigma_n = 0$ untuk $n \geq 1$), diperoleh $C_0 = \frac{R\sigma_0}{\epsilon_0}$, sehingga $u_{\text{in}} = \frac{R\sigma_0}{\epsilon_0}$ (konstan) dan $u_{\text{out}} = \frac{R^2\sigma_0}{\epsilon_0 r}$ (muatan titik $Q = 4\pi R^2\sigma_0$!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung $u_{\text{in}}$ dan $u_{\text{out}}$ bila $\sigma(\theta) = \sigma_1 \cos\theta$.</li>
    <li>Periksa apakah $u_{\text{in}}(R,\theta) = u_{\text{out}}(R,\theta)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas cakupan tetap pada simetri sumbu ($m = 0$).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dari mana muncul faktor $(2n+1)$ secara fisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengurangkan turunan radial luar dari dalam sehingga memperoleh $1$ alih-alih $2n + 1$.</p>

  </details>

  <details>
  <summary><h3>E. Audit pemilihan suku radial dan sudut pada batas bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa 4 pertanyaan sebelum menyusun solusi akhir masalah syarat batas bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah ada $r = 0$?</li>
    <li>Apakah ada $r = \infty$?</li>
    <li>Apakah ada sumbu kutub $\theta = 0, \pi$?</li>
    <li>Apakah syarat batas berupa nilai (Dirichlet) atau fluks (Neumann)?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat pertanyaan struktur domain secara unik menentukan basis fungsi mana saja yang sah masuk ke dalam ekspansi solusi. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan:</p>
  <ol>
    <li>Ada $r = 0$ $\to$ buang $r^{-(n+1)}$.</li>
    <li>Ada $r = \infty$ dengan $u \to 0$ $\to$ buang $r^n$.</li>
    <li>Ada kutub $\theta = 0, \pi$ $\to$ buang $Q_n(\cos\theta)$.</li>
    <li>Syarat Neumann interior $\to$ cek $g_0 = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kulit bola berongga dengan $\theta \in [0, \pi]$ dan syarat Dirichlet: $r = 0$ tidak ada (simpan $r^{-(n+1)}$), $r = \infty$ tidak ada (simpan $r^n$), kutub ada (buang $Q_n$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan basis sah untuk bagian luar bola di antara dua kerucut $\frac{\pi}{4} \leq \theta \leq \frac{3\pi}{4}$ dengan $u \to 0$ di $\infty$.</li>
    <li>Catat apakah $Q_n$ dipertahankan atau dibuang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 menuju kajian kasus terpadu Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk memodelkan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus interior bola penuh secara mekanis ke soal kulit bola berongga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus medan potensial berbatas</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan buku—persamaan Legendre, koefisien ekspansi, batas galat, evaluasi titik strategis, dan penyusunan laporan—dalam satu kajian kasus potensial listrik bola dua belahan.</p>

  <details>
  <summary><h3>A. Membaca data bola konduktor dua belahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan bola berjari-jari $R = 1\,\text{m}$ dengan belahan utara dijaga pada $+100\,\text{V}$ dan belahan selatan pada $-100\,\text{V}$ (dipisahkan celah isolator tipis di ekuator).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas permukaan: $V(\theta) = +100$ ($0 \leq \theta < \pi/2$), $-100$ ($\pi/2 < \theta \leq \pi$).</li>
    <li>Identifikasi fungsi $f(x) = 100\,\text{sgn}(x)$ yang bersifat ganjil.</li>
    <li>Tentukan domain interior ($r \leq 1$) dan eksterior ($r \geq 1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model matematika kajian kasus ini adalah $\nabla^2 u = 0$ bersimetri sumbu dengan $u(1, \theta) = 100\,\text{sgn}(\cos\theta)$, terbatas di $r = 0$ dan $u \to 0$ saat $r \to \infty$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyiapkan data:</p>
  <ol>
    <li>Tulis ulang $V(\theta)$ menjadi $f(x) = 100\,\text{sgn}(x)$ pada $x \in [-1, 1]$.</li>
    <li>Catat paritas ganjil: semua koefisien $C_{2k} = 0$ (termasuk $C_0 = 0$).</li>
    <li>Pilih bentuk radial $r^n$ (interior) dan $r^{-(n+1)}$ (eksterior) karena $R = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Karena $C_0 = 0$ (potensial permukaan rata-rata nol), tidak ada suku monopol $1/r$ di luar bola dan potensial tepat di pusat bola adalah $0\,\text{V}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung rentang nilai potensial yang diizinkan oleh prinsip maksimum ($[-100, 100]\,\text{V}$).</li>
    <li>Jelaskan apa nilai potensial pada cincin isolator ekuator ($x = 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Efek lebar celah ekuator non-nol diabaikan dalam model ideal ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 14.A dan Bab 15.A dalam satu kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa celah ekuator memisahkan dua kutub simetris sehingga $C_0 = 0$.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan ekspansi interior dan eksterior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan tiga koefisien tak nol pertama ($C_1, C_3, C_5$) dan menyusun rumus $u_{\text{in}}(r,\theta)$ serta $u_{\text{out}}(r,\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>$C_1 = 150$, $C_3 = -87{,}5$, $C_5 = +68{,}75$ (dari $C_n = 100 \times (2n+1)\int_0^1 P_n\,dx$).</li>
    <li>Rumus $u_{\text{in}} = 150 r P_1 - 87{,}5 r^3 P_3 + 68{,}75 r^5 P_5 - \dots$.</li>
    <li>Rumus $u_{\text{out}} = 150 r^{-2} P_1 - 87{,}5 r^{-4} P_3 + 68{,}75 r^{-6} P_5 - \dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f(x) = 100\,\text{sgn}(x)$, seluruh koefisien genap bernilai nol dan koefisien ganjil dihitung oleh $C_{2k+1} = 100 \cdot (4k + 3)\int_0^1 P_{2k+1}(x)\,dx$. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan:</p>
  <ol>
    <li>$C_1 = 100(3)(\frac{1}{2}) = 150$.</li>
    <li>$C_3 = 100(7)(-\frac{1}{8}) = -87{,}5$ (identitas Bab 5.C).</li>
    <li>$C_5 = 100(11)(\frac{P_4(0) - P_6(0)}{11}) = 100(\frac{3}{8} - (-\frac{5}{16})) = 100(\frac{11}{16}) = 68{,}75$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji energi Parseval di $r = 1$: $\|f\|^2 = 2 \times 100^2 = 20.000$. Jumlah 3 suku pertama: $\frac{2}{3}(150)^2 + \frac{2}{7}(87{,}5)^2 + \frac{2}{11}(68{,}75)^2 = 15.000 + 2.187{,}5 + 859{,}38 = 18.046{,}88$ ($90{,}2\%$ energi!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung koefisien $C_7$ memakai identitas $\int_0^1 P_7\,dx = \frac{P_6(0) - P_8(0)}{15}$.</li>
    <li>Verifikasi tanda $C_n$ selalu selang-seling $+, -, +, -$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada 3–4 suku dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan identitas Bab 5.C untuk menghitung $C_5$ dalam satu baris.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda $P_6(0) = -\frac{5}{16}$ sehingga gagal memperoleh $C_5 = +68{,}75$.</p>

  </details>

  <details>
  <summary><h3>C. Mengevaluasi nilai potensial dan memeriksa galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensial pada titik-titik representatif di dalam ($r = 0{,}5$) dan di luar ($r = 2$) beserta batas galat pemotongannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di $r = 0{,}5, \theta = 0$: suku $n = 1, 3, 5$ memberi $75 - 10{,}94 + 2{,}15 = 66{,}21\,\text{V}$.</li>
    <li>Di $r = 2, \theta = 0$: suku $n = 1, 3, 5$ memberi $37{,}5 - 5{,}47 + 1{,}07 = 33{,}10\,\text{V}$.</li>
    <li>Di seluruh bidang ekuator ($\theta = \pi/2$): tepat $0\,\text{V}$ karena semua $P_{2k+1}(0) = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena faktor radial di $r = 0{,}5$ dan $r = 2$ identik dalam kelipatan $2^{-n}$ dan $2^{-(n+1)}$, nilai $u_{\text{out}}(2, \theta)$ persis setengah dari $u_{\text{in}}(0{,}5, \theta)$! <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi:</p>
  <ol>
    <li>Substitusi $r = 0{,}5$ dan $P_n(1) = 1$ ke tiga suku $u_{\text{in}}$.</li>
    <li>Substitusi $r = 2$ ke tiga suku $u_{\text{out}}$.</li>
    <li>Taksir sisa galat dari separuh suku terakhir ($< 1\,\text{V}$ di $r = 0{,}5$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada sumbu kutub utara ($\theta = 0$): di dalam ($r = 0{,}5$), $u_{\text{in}} \approx 66{,}2\,\text{V}$ (berada rapi dalam $[0, 100]\,\text{V}$). Di luar ($r = 2$), $u_{\text{out}} \approx 33{,}1\,\text{V}$. Pada jarak jauh ($r = 10$), suku dipol mendominasi: $u_{\text{out}}(10, 0) \approx 150 / 100 = 1{,}50\,\text{V}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung taksiran $u_{\text{in}}(0{,}5, \frac{\pi}{3})$ (yaitu $x = 0{,}5$) menggunakan tabel $P_n(0{,}5)$ Bab 5.D.</li>
    <li>Verifikasi apakah nilainya tetap di dalam $[0, 100]\,\text{V}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik presisi tinggi di dekat $r = 1$ membutuhkan lebih banyak suku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Bab 5, 7, 15, dan 16 dalam angka nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah $u(r, \pi/2) = 0$ pada ekuator akibat simetri ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan kajian kasus yang dapat diaudit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ringkasan teknis satu halaman yang memuat model, koefisien, tabel evaluasi, uji Parseval, dan catatan keterbatasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas $n, C_n, u_{\text{in}}(0{,}5, 0), u_{\text{out}}(2, 0)$.</li>
    <li>Catatan persentase energi Parseval ($90{,}2\%$ di $r = 1$).</li>
    <li>Asumsi celah isolator tipis dan simetri sumbu sempurna.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan akhir yang baik menyajikan angka hasil sekaligus batas keabsahan asumsi fisik agar mudah diaudit oleh pembaca lain. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat bagian wajib laporan:</p>
  <ol>
    <li>Model: domain, $R = 1\,\text{m}$, $V(\theta) = \pm 100\,\text{V}$, simetri sumbu.</li>
    <li>Koefisien: $C_1 = 150, C_3 = -87{,}5, C_5 = 68{,}75$, semua genap nol.</li>
    <li>Evaluasi & Verifikasi: hasil di $r = 0, 0{,}5, 2, 10$, ekuator $0\,\text{V}$, uji Parseval.</li>
    <li>Keterbatasan: di dekat celah ekuator ($r \approx 1, \theta \approx \pi/2$), deret melambat akibat lonjakan $200\,\text{V}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Simpulan laporan: 'Medan jauh didominasi dipol $150 r^{-2}\cos\theta\,\text{V}$. Pada $r = 0{,}5\,\text{m}$ kutub utara, 3 suku memberi $66{,}2\,\text{V}$ dengan sisa galat taksiran $< 1\,\text{V}$; di bidang ekuator potensial tepat nol di seluruh ruang.'</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis ulang simpulan laporan bila tegangan dinaikkan menjadi $\pm 250\,\text{V}$ (cukup skalakan semua hasil $2{,}5\times$).</li>
    <li>Tambahkan evaluasi pada $r = 0{,}25\,\text{m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi isolasi tegangan tinggi fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus dengan produk tulis siap baca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka $66{,}2\,\text{V}$ tanpa menyebutkan jumlah suku yang dipakai atau sisa galatnya.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke polinomial ortogonal lanjutan dan refleksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan masalah nyata apakah termasuk ranah Legendre (Buku 11), Bessel (Buku 10), atau fungsi ortogonal lanjutan (Buku 12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri bola $\to$ Legendre (Buku 11).</li>
    <li>Simetri silinder $\to$ Bessel (Buku 10).</li>
    <li>Bobot Gaussian $e^{-x^2}$ atau $e^{-x}$ pada domain tak hingga $\to$ Hermite/Laguerre (Buku 12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan keluarga fungsi spesial ditentukan oleh geometri domain dan fungsi bobot pada persamaan Sturm-Liouville terkait. <em>Rujukan: (Kreyszig, 2011).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi cepat:</p>
  <ol>
    <li>Periksa geometri domain: bola, silinder, atau selang tak hingga.</li>
    <li>Periksa bobot ortogonalitas: $w(x) = 1$ (Legendre), $w(r) = r$ (Bessel), atau $e^{-x^2}/e^{-x}$ (Hermite/Laguerre).</li>
    <li>Arahkan ke buku yang tepat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Contoh klasifikasi konkret: (a) potensial suhu di dalam bola pejal $u(R, \theta)$ memakai <strong>Legendre (Buku 11)</strong> karena koordinat bola dan bobot $w(x) = 1$ di $[-1, 1]$; (b) getaran membran drum bundar memakai <strong>Bessel (Buku 10)</strong> karena koordinat silinder; (c) osilator harmonik kuantum pada $(-\infty, \infty)$ memakai <strong>Hermite (Buku 12)</strong> karena domain tak hingga dan bobot $e^{-x^2}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Klasifikasikan masalah konduksi panas di dalam batang silinder panjang dan di antara dua kerucut sudut.</li>
    <li>Tulis tiga rumus inti Buku 11 yang paling sering Anda gunakan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup; tidak memperkenalkan teorema baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan kembali Buku 11 ke cabang 03 (Solusi Deret dan Fungsi Spesial).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan polinomial Legendre pada masalah silinder atau domain $(-\infty, \infty)$.</p>

  </details>

</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Arfken, G. B., Weber, H. J., &amp; Harris, F. E. (2013). <em>Mathematical Methods for Physicists</em> (7th ed.). Academic Press.</li>
  <li>Boas, M. L. (2006). <em>Mathematical Methods in the Physical Sciences</em> (3rd ed.). Wiley.</li>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley.</li>
  <li>Kreyszig, E. (2011). <em>Advanced Engineering Mathematics</em> (10th ed.). Wiley.</li>
  <li>Simmons, G. F. (2016). <em>Differential Equations with Applications and Historical Notes</em> (3rd ed.). CRC Press.</li>
  <li>Szegő, G. (1975). <em>Orthogonal Polynomials</em> (4th ed.). American Mathematical Society.</li>
</ul>
