<h1>Masalah Eigen Linier dan Kelengkapan Fungsi Eigen</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas masalah nilai eigen linier dua titik pada interval terbatas $[a, b]$, konstruksi nilai eigen dan fungsi eigen, ortogonalitas terhadap hasil kali dalam berbobot, norma dan normalisasi, perluasan fungsi dengan deret fungsi eigen, penghitungan koefisien perluasan, kelengkapan dalam ruang $L^2_w(a,b)$, konvergensi titik demi titik dan kuadrat rata-rata, masalah eigen orde empat sederhana, tafsiran fisis mode getar, serta latihan dan kajian kasus balok serta dawai. Contoh fungsi spesialnya (Bessel, Legendre) menjadi milik rumpun 03; teori Sturm-Liouville umum dan sifat asimtotik lengkapnya menjadi milik Buku 30; deret serta perluasan Fourier murni menjadi milik cabang Kalkulus Buku 34.</p>

<p><strong>Rujukan Utama:</strong> [S1] Boyce, DiPrima, &amp; Meade (2021); [S2] Zill (2018); [S3] Coddington &amp; Levinson (1984). Daftar pustaka lengkap disajikan pada bagian akhir berkas.</p>

<details>
<summary><h2>Bab 1: Gagasan Masalah Nilai Eigen Linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pergeseran konsep dari masalah nilai awal ke masalah nilai batas berparameter $\lambda$, serta mendefinisikan nilai eigen, fungsi eigen, dan solusi trivial.</p>
  <details>
  <summary><h3>A. Operator Diferensial Berparameter $\lambda$</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk $L[y] = \lambda y$ pada interval terbatas $[a, b]$ dengan syarat batas homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan masalah nilai batas homogen berparameter $\lambda$ dari masalah nilai awal biasa dan mengenali mengapa solusi tak trivial hanya muncul pada nilai $\lambda$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $L[y] = -y'' = \lambda y$; syarat batas homogen (Dirichlet, Neumann, Robin, periodik); arti solusi trivial $y(x) \equiv 0$ versus solusi tak trivial.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan $\lambda$ disebut nilai eigen dari operator $L$ beserta syarat batas homogennya jika terdapat fungsi $y \not\equiv 0$ berkelas $C^2[a,b]$ yang memenuhi $L[y] = \lambda y$ dan semua syarat batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + \lambda y = 0$ dengan $y(0) = 0$ dan $y(L) = 0$, parameter $\lambda$ bertindak sebagai kuadrat frekuensi spasial $\mu^2$ ketika $\lambda > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + \lambda y = 0$, $y(0)=0, y(\pi)=0$, nilai $\lambda = 2$ memaksa $c_1 \cos(\sqrt{2}x) + c_2 \sin(\sqrt{2}x)$ menjadi identik nol karena $\sin(\sqrt{2}\pi) \neq 0$, sedangkan $\lambda = 4$ meloloskan $y(x) = \sin 2x$. Latihan: uji apakah $\lambda = 1$ adalah nilai eigen untuk syarat $y(0)=0, y(\pi/2)=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas operator linier orde dua koefisien konstan pada interval terbatas; operator umum self-adjoint dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung pengantar masalah nilai batas Buku 28 dan membuka jalan menuju perhitungan sistematis Bab 2 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira $y(x) \equiv 0$ membuat setiap bilangan real $\lambda$ menjadi nilai eigen, padahal definisi mensyaratkan solusi tak trivial.</p>
  </details>
  <details>
  <summary><h3>B. Analogi Aljabar Linier: $Av = \lambda v$ versus $L[y] = \lambda y$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan intuisi vektor eigen matriks berdimensi hingga dengan fungsi eigen pada ruang fungsi berdimensi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan paralelisme antara ruang vektor $\mathbb{R}^n$ dengan ruang fungsi $C^2[a,b]$ dalam konteks nilai dan fungsi eigen.</p>
  <h4>Poin bahasan</h4><p>Aksi operator linier pada fungsi sebagai analogi perkalian matriks pada vektor; dimensi tak hingga menghasilkan barisan tak hingga nilai eigen diskret; peran syarat batas sebagai kendala ruang domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang eigen (eigenspace) yang berasosiasi dengan nilai eigen $\lambda_n$ adalah $\mathcal{E}_n = \mathrm{span}\{y_n\}$, atau himpunan semua solusi homogen beserta fungsi nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat kelipatan skalar: jika $y_n$ adalah fungsi eigen untuk $\lambda_n$, maka $c y_n$ untuk sembarang $c \neq 0$ juga merupakan fungsi eigen untuk $\lambda_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagaimana matriks simetris real $A$ memiliki nilai eigen real dan vektor eigen ortogonal, operator $-\frac{d^2}{dx^2}$ dengan syarat $y(0)=y(L)=0$ memiliki nilai eigen real $\lambda_n = (n\pi/L)^2$ dan fungsi eigen saling ortogonal $\sin(n\pi x/L)$. Latihan: tunjukkan bahwa jumlah dua fungsi eigen untuk nilai eigen yang berbeda umumnya bukan fungsi eigen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori spektral abstrak ruang Hilbert atau operator tak terbatas secara aksiomatis.</p>
  <h4>Keterkaitan</h4><p>Membangun intuisi untuk ortogonalitas Bab 3 dan perluasan basis Bab 5 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kombinasi linier $y_1 + y_2$ dari dua nilai eigen berbeda sebagai fungsi eigen baru.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Kasus Tanda Parameter $\lambda$</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol baku pemisahan analisis menjadi $\lambda \lt 0$, $\lambda = 0$, dan $\lambda > 0$ agar tidak ada nilai eigen yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bentuk solusi umum $y'' + \lambda y = 0$ untuk ketiga rezim tanda parameter $\lambda$ secara tuntas.</p>
  <h4>Poin bahasan</h4><p>Kasus $\lambda \lt 0$ (tulis $\lambda = -\mu^2, \mu > 0$, solusi hiperbolik/eksponensial); kasus $\lambda = 0$ (solusi linier $c_1 + c_2 x$); kasus $\lambda > 0$ (tulis $\lambda = \mu^2, \mu > 0$, solusi trigonometrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim tanda parameter memisahkan akar karakteristik $r^2 + \lambda = 0$ menjadi real berbeda, kembar nol, atau imajiner murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\lambda = -\mu^2$: $y = c_1 \cosh(\mu x) + c_2 \sinh(\mu x)$. Jika $\lambda = 0$: $y = c_1 + c_2 x$. Jika $\lambda = \mu^2$: $y = c_1 \cos(\mu x) + c_2 \sin(\mu x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada syarat batas Neumann $y'(0)=0, y'(L)=0$, kasus $\lambda = 0$ menghasilkan solusi tak trivial $y_0(x) = 1$ (jadi $\lambda_0 = 0$ adalah nilai eigen!). Pada syarat Dirichlet $y(0)=y(L)=0$, kasus $\lambda = 0$ hanya memberi $y \equiv 0$. Latihan: periksa apakah $\lambda = 0$ adalah nilai eigen pada syarat campuran $y(0)=0, y'(L)=0$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketiadaan nilai eigen kompleks untuk masalah simetris dibahas dengan hasil kali dalam di Bab 3 dan diperluas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah wajib pertama dalam seluruh prosedur Bab 2 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kasus $\lambda > 0$ dan melupakan pemeriksaan $\lambda = 0$ yang sebenarnya valid pada syarat batas Neumann dan periodik.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Syarat Batas Homogen Dua Titik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat batas Dirichlet, Neumann, Robin, dan periodik beserta interpretasi fisisnya pada ujung batang atau dawai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali empat tipe syarat batas homogen utama dan memprediksi apakah $\lambda = 0$ mungkin muncul sebagai nilai eigen.</p>
  <h4>Poin bahasan</h4><p>Dirichlet ($y(a)=0, y(b)=0$); Neumann ($y'(a)=0, y'(b)=0$); Robin ($\alpha_1 y(a) + \alpha_2 y'(a)=0$); periodik ($y(-L)=y(L), y'(-L)=y'(L)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas disebut homogen jika kombinasi linier nilai $y$ dan $y'$ di titik batas bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk umum terpisah: $\alpha_1 y(a) + \alpha_2 y'(a) = 0$ dan $\beta_1 y(b) + \beta_2 y'(b) = 0$ dengan $\alpha_1^2 + \alpha_2^2 > 0$ dan $\beta_1^2 + \beta_2^2 > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang konduksi panas: ujung bersuhu nol adalah Dirichlet; ujung terisolasi sempurna ($u_x = 0$) adalah Neumann; ujung dengan pendinginan konveksi Newton ($u_x + h u = 0$) adalah Robin. Latihan: tuliskan syarat batas untuk dawai panjang $L$ yang terikat di $x=0$ dan bebas bergerak vertikal tanpa gesekan di $x=L$.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas tak homogen ($y(a) = A \neq 0$) bukan masalah nilai eigen; harus dihomogenkan terlebih dahulu (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menentukan bentuk persamaan karakteristik pada Bab 2 dan daftar tabel Bab 12 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\sin(n\pi x/L)$ untuk syarat batas Neumann atau Robin yang seharusnya memakai kosinus atau solusi persamaan transendental.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Validitas Solusi Eigen Secara Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun uji tiga poin untuk memastikan suatu pasangan $(\lambda, y)$ benar-benar merupakan nilai eigen dan fungsi eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi lengkap terhadap kandidat $(\lambda_n, y_n)$ melalui uji PDB, uji batas, dan uji tak trivial.</p>
  <h4>Poin bahasan</h4><p>1. Substitusi $y_n$ ke $L[y_n] = \lambda_n y_n$; 2. Evaluasi seluruh syarat batas di $x=a$ dan $x=b$; 3. Pastikan $y_n$ tidak identik nol pada $[a, b]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplisitas geometrik nilai eigen $\lambda$ adalah jumlah maksimum fungsi eigen bebas linier yang berasosiasi dengan $\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk syarat batas terpisah orde dua, multiplisitas selalu $1$ (nilai eigen sederhana). Untuk syarat periodik, multiplisitas dapat bernilai $2$ (misalnya $\cos$ dan $\sin$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada syarat periodik $y(-\pi)=y(\pi), y'(-\pi)=y'(\pi)$ untuk $y'' + \lambda y = 0$, nilai eigen $\lambda_n = n^2$ ($n \ge 1$) memiliki dua fungsi eigen bebas linier: $\cos(nx)$ dan $\sin(nx)$, sedangkan $\lambda_0 = 0$ memiliki satu fungsi eigen $y_0 = 1$. Latihan: verifikasi semua tiga syarat untuk $\lambda = 9, y = \cos 3x - 2\sin 3x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema indeks osilasi Sturm mengenai jumlah titik nol fungsi eigen (dibahas di Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol verifikasi wajib sebelum menghitung koefisien di Bab 6 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi $\lambda_n = 0$ memiliki dua fungsi eigen $1$ dan $x$ pada syarat periodik, padahal $x$ tidak memenuhi $y(-\pi) = y(\pi)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menyelesaikan Masalah Nilai Eigen Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur lengkap penyelesaian masalah nilai eigen untuk syarat batas Dirichlet, Neumann, campuran, Robin, dan periodik, termasuk persamaan karakteristik transendental.</p>
  <details>
  <summary><h3>A. Kasus Dirichlet pada $[0, L]$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan barisan $\lambda_n = (n\pi/L)^2$ dan $y_n = \sin(n\pi x/L)$ secara ketat melalui ketiga rezim tanda $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara lengkap bahwa masalah $y'' + \lambda y = 0, y(0)=0, y(L)=0$ hanya memiliki nilai eigen positif $\lambda_n = (n\pi/L)^2$ untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Poin bahasan</h4><p>Eliminasi $\lambda \lt 0$ memakai $\sinh(\mu L) > 0$; eliminasi $\lambda = 0$; kondisi $\sin(\mu L) = 0$ untuk $\lambda > 0$; pengabaian $n \le 0$ karena tidak menghasilkan fungsi eigen bebas linier baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan gelombang (wavenumber) ke-$n$ didefinisikan sebagai $\mu_n = \sqrt{\lambda_n} = \frac{n\pi}{L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda_n = \left(\frac{n\pi}{L}\right)^2$, $y_n(x) = \sin\left(\frac{n\pi x}{L}\right)$, untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = 3$, tiga nilai eigen pertama adalah $\lambda_1 = \pi^2/9, \lambda_2 = 4\pi^2/9, \lambda_3 = \pi^2$ dengan fungsi eigen $\sin(\pi x/3), \sin(2\pi x/3), \sin(\pi x)$. Latihan: selesaikan masalah Dirichlet pada interval tergeser $[1, 4]$ dengan substitusi $s = x - 1$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada interval terbatas $[a, b]$ dengan $a \lt b$ dan koefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan dasar bagi kasus campuran, dawai Bab 16, dan tabel Bab 12 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $n = 0$ ke dalam daftar nilai eigen Dirichlet, padahal $\sin(0) \equiv 0$ adalah solusi trivial.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Neumann pada $[0, L]$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kemunculan nilai eigen nol $\lambda_0 = 0$ bersama barisan positif $\lambda_n = (n\pi/L)^2$ dengan fungsi eigen kosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' + \lambda y = 0, y'(0)=0, y'(L)=0$ secara teliti tanpa kehilangan mode konstan $\lambda_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Eliminasi $\lambda \lt 0$; verifikasi $\lambda_0 = 0$ memberi $y_0(x) = 1$; penentuan $\sin(\mu L) = 0$ untuk $\lambda > 0$ menghasilkan $y_n(x) = \cos(n\pi x/L)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode nol (mode konstan) adalah fungsi eigen $y_0(x) = 1$ yang berkorespondensi dengan nilai eigen $\lambda_0 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda_0 = 0, y_0(x) = 1$; dan $\lambda_n = \left(\frac{n\pi}{L}\right)^2, y_n(x) = \cos\left(\frac{n\pi x}{L}\right)$ untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + \lambda y = 0, y'(0)=y'(\pi)=0$, nilai eigennya adalah $0, 1, 4, 9, \dots$ dengan basis $\{1, \cos x, \cos 2x, \cos 3x, \dots\}$. Latihan: selesaikan $y'' + \lambda y = 0$ dengan $y'(-2) = 0, y'(2) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan deret kosinus Fourier penuh secara terpisah (milik cabang Kalkulus Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan kasus Dirichlet dan menjadi dasar norma mode nol di Bab 4 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku $\lambda_0 = 0, y_0 = 1$ sehingga perluasan fungsi kehilangan nilai rata-rata $c_0$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Syarat Batas Campuran (Dirichlet-Neumann)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis $y(0) = 0$ dan $y'(L) = 0$ yang menghasilkan indeks ganjil setengah bulat $(2n-1)\pi/(2L)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai eigen dan fungsi eigen untuk masalah ujung terikat-bebas (Dirichlet-Neumann atau Neumann-Dirichlet).</p>
  <h4>Poin bahasan</h4><p>Penerapan $y(0) = 0 \Rightarrow y = c_2 \sin(\mu x)$; turunan $y'(L) = c_2 \mu \cos(\mu L) = 0$; akar $\mu_n L = (n - \frac{1}{2})\pi$ untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum setengah gelombang ganjil muncul ketika satu ujung bernilai nol dan ujung lainnya memiliki kemiringan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda_n = \left(\frac{(2n-1)\pi}{2L}\right)^2$, $y_n(x) = \sin\left(\frac{(2n-1)\pi x}{2L}\right)$, untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $L = 1$, diperoleh $\lambda_1 = \pi^2/4, \lambda_2 = 9\pi^2/4, \lambda_3 = 25\pi^2/4$ dengan $y_1 = \sin(\pi x/2), y_2 = \sin(3\pi x/2), y_3 = \sin(5\pi x/2)$. Latihan: selesaikan kasus terbalik $y'(0) = 0, y(L) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada syarat batas homogen murni di dua titik ujung.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemodelan dawai ujung bebas Bab 16 dan tabel Bab 12 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\cos(\mu L) = 0$ sebagai $\mu L = n\pi$ alih-alih $(2n-1)\pi/2$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Syarat Batas Robin dan Persamaan Transendental</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah dengan syarat batas campuran nilai-turunan seperti $y(0)=0, y'(L)+h y(L)=0$ ($h > 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan karakteristik transendental $\tan(\mu L) = -\mu/h$, menganalisis keberadaan akar secara grafis, dan menaksir asimtotiknya.</p>
  <h4>Poin bahasan</h4><p>Uji $\lambda \lt 0$ (tidak ada akar untuk $h > 0$, bisa ada akar tunggal bila $h \lt 0$ dan $hL \lt -1$); uji $\lambda = 0$ (akar hanya jika $hL = -1$); analisis perpotongan kurva $u = \tan(\mu L)$ dan $u = -\mu/h$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan transendental adalah persamaan akar $\mu$ yang memadukan fungsi trigonometri dan aljabar sehingga tidak memiliki rumus tertutup elementer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(0)=0$ dan $y'(L) + h y(L) = 0$: $\mu \cos(\mu L) + h \sin(\mu L) = 0 \iff \tan(\mu L) = -\frac{\mu}{h}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $L = 1$ dan $h = 1$, garis $u = -\mu$ memotong cabang $\tan \mu$ pada $\mu_1 \in (\pi/2, \pi)$ (sekitar $2{,}0288$), $\mu_2 \in (3\pi/2, 2\pi)$ (sekitar $4{,}9132$), dan untuk $n$ besar $\mu_n \approx (n - \frac{1}{2})\pi$. Latihan: buktikan bahwa jika $h = -2, L = 1$, terdapat tepat satu nilai eigen negatif.</p>
  <h4>Batas Cakupan</h4><p>Penentuan akar numerik eksak memakai metode Newton-Raphson atau biseksi (bukan fokus buku ini).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan kasus campuran dan menjadi contoh kuat ketidaktersediaan rumus tertutup [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $\cos(\mu L)$ tanpa memeriksa terlebih dahulu apakah $\cos(\mu L) = 0$ dapat menjadi solusi (bila $h \neq 0$, tidak dapat).</p>
  </details>
  <details>
  <summary><h3>E. Kasus Syarat Batas Periodik pada $[-L, L]$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan spektrum periodik $\lambda_n = (n\pi/L)^2$ dengan ruang eigen berdimensi dua untuk $n \ge 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $y'' + \lambda y = 0$ dengan $y(-L)=y(L)$ dan $y'(-L)=y'(L)$ serta menjelaskan munculnya multiplisitas dua.</p>
  <h4>Poin bahasan</h4><p>Eliminasi $\lambda \lt 0$ lewat determinan sistem $2 \times 2$; verifikasi $\lambda_0 = 0$ dengan $y_0 = 1$; evaluasi kondisi $\sin(\mu L) = 0$ yang membebaskan baik $c_1$ maupun $c_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan degenersi (multiplisitas dua) terjadi ketika dua fungsi eigen bebas linier ($\cos(n\pi x/L)$ dan $\sin(n\pi x/L)$) berbagi nilai eigen $\lambda_n$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda_0 = 0, y_0 = 1$; dan $\lambda_n = \left(\frac{n\pi}{L}\right)^2$ dengan basis $\{\cos(n\pi x/L), \sin(n\pi x/L)\}$ untuk $n = 1, 2, 3, \dots$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = \pi$, nilai eigen adalah $0, 1, 4, 9, \dots$, dengan dimensi ruang eigen $1$ untuk $\lambda_0=0$ dan $2$ untuk setiap $\lambda_n = n^2$ ($n \ge 1$). Latihan: periksa bahwa $y_1 = \cos(2x)$ dan $y_2 = \sin(2x)$ keduanya saling ortogonal pada $[-\pi, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau syarat batas periodik murni; syarat anti-periodik ($y(-L)=-y(L), y'(-L)=-y'(L)$) dapat dikerjakan sebagai latihan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani struktur eigen dengan deret Fourier klasik dan ortogonalitas Bab 3 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira $\lambda_0 = 0$ juga berdimensi dua, padahal syarat $y(-L) = y(L)$ memaksa koefisien $c_2 = 0$ pada $y = c_1 + c_2 x$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ortogonalitas Fungsi Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan geometris ruang fungsi melalui hasil kali dalam, identitas Lagrange, serta bukti mengapa fungsi eigen untuk nilai eigen berbeda wajib saling ortogonal.</p>
  <details>
  <summary><h3>A. Hasil Kali Dalam pada Ruang Fungsi $C[a, b]$</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan analogi dot product vektor ke ruang fungsi menggunakan integral tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hasil kali dalam $\langle f, g \rangle = \int_a^b f(x)g(x)\,dx$ dan memeriksa sifat simetri, linearitas, serta kepositifan.</p>
  <h4>Poin bahasan</h4><p>Definisi hasil kali dalam baku dan berbobot; aksioma simetri $\langle f, g \rangle = \langle g, f \rangle$, linearitas, dan $\langle f, f \rangle \ge 0$; definisi ortogonalitas $\langle f, g \rangle = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi real kontinu $f$ dan $g$ dikatakan ortogonal pada $[a, b]$ jika $\langle f, g \rangle = \int_a^b f(x)g(x)\,dx = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\langle f, g \rangle = \int_a^b f(x) g(x)\,dx$ (bobot $w(x) = 1$). Untuk ruang fungsi kompleks, digunakan konjugat $\int_a^b f(x)\overline{g(x)}\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $[0, \pi]$, $\langle \sin x, \sin 2x \rangle = \int_0^\pi \sin x \sin 2x\,dx = \frac{1}{2}\int_0^\pi (\cos x - \cos 3x)\,dx = 0$, sehingga keduanya ortogonal. Latihan: uji apakah $f(x) = 1$ dan $g(x) = x$ ortogonal pada $[-1, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada fungsi real kontinu sepotong-sepotong; teori ukuran Lebesgue di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat hitung langsung bagi norma Bab 4 dan koefisien Bab 6 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua fungsi ortogonal pada $[0, \pi]$ otomatis ortogonal pada $[0, \pi/2]$, padahal ortogonalitas sangat bergantung pada interval $[a, b]$.</p>
  </details>
  <details>
  <summary><h3>B. Identitas Lagrange dan Bentuk Self-Adjoint</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas integrasi parsial yang menghubungkan $\langle L[u], v \rangle - \langle u, L[v] \rangle$ dengan suku batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas Lagrange untuk operator $L[y] = -(p(x)y')' + q(x)y$ dan memeriksa kapan suku batas lenyap.</p>
  <h4>Poin bahasan</h4><p>Integrasi parsial dua kali pada $\int_a^b u L[v]\,dx$; bentuk batas $[p(x)(u v' - u' v)]_a^b$; kondisi simetri (self-adjointness) terhadap syarat batas terpisah dan periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Green-Lagrange menyatakan $\int_a^b (u L[v] - v L[u])\,dx = \Big[p(x)(v(x)u'(x) - u(x)v'(x))\Big]_a^b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $L[y] = -y''$ ($p(x) = 1$): $\int_a^b (v(-u'') - u(-v''))\,dx = \Big[u v' - v u'\Big]_a^b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada syarat Dirichlet $u(a)=u(b)=v(a)=v(b)=0$, kedua ujung $[u v' - v u']_a^b$ bernilai $0 - 0 = 0$. Pada syarat periodik dengan $p(a) = p(b)$, suku batas di $b$ dan $a$ saling meniadakan. Latihan: buktikan suku batas lenyap untuk syarat Robin $y(a)=0, y'(b) + h y(b) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap keberadaan spektrum Sturm-Liouville umum berada pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung bukti ortogonalitas di subbab C dan bobot Bab 9 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus saat memindahkan batas integrasi parsial antara $u$ dan $v$.</p>
  </details>
  <details>
  <summary><h3>C. Bukti Teorema Ortogonalitas untuk $\lambda_m \neq \lambda_n$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan identitas Lagrange untuk membuktikan bahwa fungsi eigen dari nilai eigen berbeda pasti saling ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti singkat dan ketat teorema ortogonalitas bagi masalah nilai eigen simetris berparameter real.</p>
  <h4>Poin bahasan</h4><p>Substitusi $u = y_m, v = y_n$ dengan $L[y_m] = \lambda_m w y_m$ dan $L[y_n] = \lambda_n w y_n$; penarikan faktor $(\lambda_m - \lambda_n)$ keluar dari integral; kesimpulan $\langle y_m, y_n \rangle_w = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Ortogonalitas: jika $\lambda_m \neq \lambda_n$ dan suku batas identitas Lagrange lenyap, maka $\int_a^b w(x) y_m(x) y_n(x)\,dx = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$(\lambda_m - \lambda_n) \int_a^b w(x) y_m(x) y_n(x)\,dx = 0$. Karena $\lambda_m \neq \lambda_n$, integral wajib bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada masalah Robin $y'' + \lambda y = 0, y(0)=0, y'(1)+y(1)=0$, dua fungsi eigen $\sin(\mu_1 x)$ dan $\sin(\mu_2 x)$ dengan $\mu_1 \neq \mu_2$ pasti memenuhi $\int_0^1 \sin(\mu_1 x)\sin(\mu_2 x)\,dx = 0$ meskipun nilai eksak $\mu_1, \mu_2$ tidak rasional! Latihan: verifikasi secara aljabar bahwa integral tersebut memang nol memakai $\tan \mu_i = -\mu_i$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila operator tidak self-adjoint atau syarat batas tidak homogen.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar teoritis penuh bagi penghitungan koefisien Fourier tergeneralisasi Bab 6 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ortogonalitas hanya berlaku untuk $\sin$ dan $\cos$ sederhana, padahal berlaku juga untuk akar transendental Robin.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Semua Nilai Eigen Bersifat Real</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan konjugat kompleks bahwa operator self-adjoint dengan bobot positif $w(x) > 0$ tidak memiliki nilai eigen tak real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $\lambda = \overline{\lambda}$ menggunakan identitas Lagrange pada pasangan $u = y$ dan $v = \overline{y}$.</p>
  <h4>Poin bahasan</h4><p>Pengandaian $\lambda \in \mathbb{C}$ dengan fungsi eigen kompleks $y$; pengambilan konjugat kompleks persamaan karena koefisien real; penyimpulan $(\lambda - \overline{\lambda})\int_a^b w(x)|y(x)|^2\,dx = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat modulus $|y(x)|^2 = y(x)\overline{y(x)} \ge 0$ hanya identik nol jika $y(x) \equiv 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $w(x) > 0$ dan $y \not\equiv 0$, maka $\int_a^b w(x)|y(x)|^2\,dx > 0$, sehingga $\lambda - \overline{\lambda} = 0 \implies \mathrm{Im}(\lambda) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + \lambda y = 0$ dengan syarat batas Dirichlet, tidak mungkin ada nilai eigen berupa $1 + i$. Semua nilai eigennya terkunci di garis real positif. Latihan: adaptasi bukti ini untuk menunjukkan bahwa semua nilai eigen Dirichlet memenuhi $\lambda > 0$ dengan integrasi parsial $\int_0^L (y')^2\,dx = \lambda \int_0^L y^2\,dx$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk operator simetris dengan koefisien real dan bobot positif $w(x) > 0$.</p>
  <h4>Keterkaitan</h4><p>Menutup celah teoritis di Bab 1.C yang hanya memeriksa tiga rezim parameter real $\lambda$ [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $\int_a^b w(x) y(x)^2\,dx$ tanpa tanda nilai mutlak; untuk fungsi kompleks, $\int y^2\,dx$ bisa bernilai nol meskipun $y \not\equiv 0$.</p>
  </details>
  <details>
  <summary><h3>E. Ortogonalisasi Gram-Schmidt pada Ruang Eigen Degenersi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus nilai eigen bermultiplisitas dua (seperti syarat periodik) agar basis yang dipilih tetap saling ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan proses Gram-Schmidt pada dua fungsi eigen bebas linier yang berbagi nilai eigen sama untuk membentuk basis ortogonal.</p>
  <h4>Poin bahasan</h4><p>Mengapa teorema ortogonalitas tidak otomatis mengortogonalkan dua vektor dari nilai eigen yang sama; proyeksi $v_2 = u_2 - \frac{\langle u_2, v_1 \rangle}{\langle v_1, v_1 \rangle}v_1$; contoh pada $\{\cos nx, \sin nx\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis eigen ortogonal adalah himpunan fungsi eigen yang memenuhi $\langle y_m, y_n \rangle_w = 0$ untuk seluruh indeks $m \neq n$, termasuk pasangan dalam satu ruang eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_1 = u_1$, $v_2 = u_2 - \frac{\langle u_2, v_1 \rangle_w}{\langle v_1, v_1 \rangle_w} v_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada $\lambda_1 = 1$ (periodik pada $[-\pi, \pi]$) diberikan basis tak ortogonal $u_1 = \cos x$ dan $u_2 = \cos x + \sin x$, Gram-Schmidt memberi $v_1 = \cos x$ dan $v_2 = u_2 - \frac{\pi}{\pi}\cos x = \sin x$. Latihan: ortogonalkan $u_1 = \cos x + \sin x$ dan $u_2 = 2\cos x - \sin x$ pada $[-\pi, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada ruang eigen berdimensi dua; generalisasi dimensi tinggi mengikuti pola Gram-Schmidt standar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan syarat periodik Bab 2.E menuju perhitungan norma Bab 4 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap dua fungsi eigen bebas linier dari $\lambda_n$ yang sama otomatis saling tegak lurus tanpa diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Norma Fungsi Eigen dan Normalisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran panjang fungsi di ruang $L^2_w(a,b)$, normalisasi fungsi eigen menjadi himpunan ortonormal, dan pertidaksamaan Cauchy-Schwarz.</p>
  <details>
  <summary><h3>A. Definisi Norma $L^2$ dan Norma Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil kali dalam dengan konsep panjang (norma) sebuah fungsi eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung norma $\|y_n\|_w$ untuk berbagai fungsi eigen klasik dan memahami maknanya secara geometris.</p>
  <h4>Poin bahasan</h4><p>Norma baku $\|f\| = \sqrt{\int_a^b f(x)^2\,dx}$; norma berbobot $\|f\|_w = \sqrt{\int_a^b w(x) f(x)^2\,dx}$; sifat kepositifan, homogenitas absolut, dan ketidaksamaan segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma $L^2_w(a, b)$ dari fungsi real $f$ adalah $\|f\|_w = \langle f, f \rangle_w^{1/2}$. Kuadrat norma $\|y_n\|_w^2$ menjadi penyebut rumus koefisien perluasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y_n = \sin(n\pi x/L)$ pada $[0, L]$: $\|y_n\|^2 = \int_0^L \sin^2(n\pi x/L)\,dx = \frac{L}{2}$, sehingga $\|y_n\| = \sqrt{L/2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $[0, L]$ dengan syarat Neumann: $\|y_0\|^2 = \int_0^L 1^2\,dx = L$, sedangkan untuk $n \ge 1$, $\|\cos(n\pi x/L)\|^2 = L/2$. Latihan: hitung norma kuadrat fungsi eigen $\sin((2n-1)\pi x/(2L))$ pada $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas norma $L^p$ untuk $p \neq 2$ atau norma supremum secara mendalam kecuali saat membandingkan konvergensi di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari hasil kali dalam Bab 3 menuju rumus koefisien Bab 6 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\|y_0\|^2 = L/2$ sama seperti $\|y_n\|^2$ ($n \ge 1$), padahal $\int_0^L 1\,dx = L$ (dua kali lebih besar!).</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi dan Himpunan Ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Membagi setiap fungsi eigen dengan normanya agar diperoleh $\phi_n = y_n / \|y_n\|_w$ yang memenuhi delta Kronecker $\langle \phi_m, \phi_n \rangle_w = \delta_{mn}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah basis eigen ortogonal menjadi basis ortonormal sehingga rumus koefisien perluasan bebas dari faktor pembagi.</p>
  <h4>Poin bahasan</h4><p>Pengertian delta Kronecker $\delta_{mn}$; konstruksi $\phi_n(x) = y_n(x)/\|y_n\|_w$; penyederhanaan rumus perluasan menjadi $f(x) \sim \sum \langle f, \phi_n \rangle_w \phi_n(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan $\{\phi_n\}$ disebut ortonormal terhadap bobot $w$ jika $\langle \phi_m, \phi_n \rangle_w = 1$ untuk $m = n$ dan $0$ untuk $m \neq n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\phi_n(x) = \frac{y_n(x)}{\|y_n\|_w}$, sehingga untuk kasus Dirichlet di $[0, L]$: $\phi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk syarat periodik pada $[-\pi, \pi]$: $\phi_0(x) = \frac{1}{\sqrt{2\pi}}$, serta $\phi_n^{(c)}(x) = \frac{1}{\sqrt{\pi}}\cos(nx)$ dan $\phi_n^{(s)}(x) = \frac{1}{\sqrt{\pi}}\sin(nx)$. Latihan: bentuk himpunan ortonormal untuk kasus Neumann pada $[0, 2]$.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi tidak mengubah nilai eigen $\lambda_n$ maupun jumlah parsial deret perluasan.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan notasi kelengkapan dan Parseval pada Bab 7 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa mengalikan $\phi_n$ dengan konstanta juga harus diikuti penyesuaian koefisien perluasan agar $\phi_n$ tetap memiliki norma $1$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Norma Fungsi Eigen Robin Secara Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi tertutup $\int_0^L \sin^2(\mu_n x)\,dx$ dengan menyubstitusikan persamaan transendental $\tan(\mu_n L) = -\mu_n/h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan norma kuadrat fungsi eigen Robin ke dalam bentuk aljabar bebas fungsi trigonometri.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\int_0^L \sin^2(\mu x)\,dx = \frac{L}{2} - \frac{\sin(2\mu L)}{4\mu}$; penggunaan identitas $\sin(2\theta) = \frac{2\tan\theta}{1+\tan^2\theta}$; substitusi $\tan(\mu L) = -\mu/h$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk tertutup norma Robin menyatakan $\|y_n\|^2$ hanya dalam parameter batas $L, h$, dan nilai eigen $\mu_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(0)=0, y'(L)+h y(L)=0$: $\|\sin(\mu_n x)\|^2 = \frac{1}{2}\left(L + \frac{h}{h^2 + \mu_n^2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = 1, h = 1$ dengan $\mu_1 \approx 2{,}0288$, diperoleh $\|y_1\|^2 \approx \frac{1}{2}(1 + \frac{1}{1 + 4{,}116}) \approx 0{,}5978$. Perhatikan bahwa untuk $n \to \infty$, $\|y_n\|^2 \to L/2 = 0{,}5$. Latihan: turunkan rumus serupa bila syarat batasnya adalah $y'(0)=0, y'(L) + h y(L) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Rumus spesifik bergantung pada bentuk syarat batas Robin; tidak dapat dipindah langsung ke syarat dengan $h \neq 0$ di kedua ujung tanpa penurunan ulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan nilai eigen Robin Bab 2.D agar siap dipakai untuk perluasan di Bab 6 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan norma fungsi eigen Robin bernilai $L/2$ secara eksak padahal ada koreksi suku batas $\frac{h}{2(h^2 + \mu_n^2)}$.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaksamaan Cauchy-Schwarz dan Ketidaksamaan Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batas fundamental hasil kali dalam yang membatasi besar koefisien perluasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketidaksamaan Cauchy-Schwarz untuk menaksir batas atas $|\langle f, y_n \rangle_w|$ dan membuktikan kontinuitas hasil kali dalam.</p>
  <h4>Poin bahasan</h4><p>Pernyataan $|\langle f, g \rangle_w| \le \|f\|_w \|g\|_w$; kondisi kesamaan ketika $f$ dan $g$ bergantung linier; implikasi $\|f + g\|_w \le \|f\|_w + \|g\|_w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksamaan Cauchy-Schwarz menyatakan $|\int_a^b w f g\,dx| \le (\int_a^b w f^2\,dx)^{1/2}(\int_a^b w g^2\,dx)^{1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk basis ortonormal $\{\phi_n\}$, besar setiap koefisien selalu memenuhi $|c_n| = |\langle f, \phi_n \rangle_w| \le \|f\|_w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = x$ pada $[0, 1]$, $\|f\| = 1/\sqrt{3} \approx 0{,}5774$, sehingga setiap koefisien ortonormal $|c_n| \le 0{,}5774$ tanpa perlu menghitung integralnya. Latihan: buktikan ketidaksamaan Cauchy-Schwarz dari diskriminan kuadrat $\|f + t g\|_w^2 \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan ketidaksamaan Holder umum di luar $p = q = 2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pembuktian ketidaksamaan Bessel dan proyeksi terbaik Bab 7 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira kesamaan Cauchy-Schwarz dapat terjadi bila $f$ dan $g$ hanya bernilai sebanding di satu titik, padahal harus sebanding hampir di mana-mana.</p>
  </details>
  <details>
  <summary><h3>E. Jarak Kuadrat Rata-Rata (Error $L^2$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan norma untuk mengukur seberapa dekat jumlah parsial $S_N(x)$ mendekati fungsi target $f(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat kuadrat rata-rata $\|f - S_N\|_w$ dan menafsirkannya sebagai jarak di ruang fungsi.</p>
  <h4>Poin bahasan</h4><p>Definisi $E_N = \|f - S_N\|_w^2 = \int_a^b w(x)(f(x) - S_N(x))^2\,dx$; ekspansi kuadrat memakai ortogonalitas; hubungan dengan energi sisa sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi kuadrat rata-rata terbaik $f$ oleh kombinasi linier $\{\phi_1, \dots, \phi_N\}$ adalah $S_N$ yang meminimalkan $E_N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sembarang kombinasi $\sum_{n=1}^N a_n \phi_n$: $\|f - \sum a_n \phi_n\|_w^2 = \|f\|_w^2 - \sum |c_n|^2 + \sum |a_n - c_n|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari identitas di atas, galat $E_N$ mencapai nilai minimum mutlak saat $a_n = c_n = \langle f, \phi_n \rangle_w$, dengan galat minimum $E_N^* = \|f\|_w^2 - \sum_{n=1}^N c_n^2$. Latihan: hitung $E_1^*$ dan $E_2^*$ untuk $f(x) = 1$ yang diperluas dengan $\sin(n\pi x)$ pada $[0, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Galat $L^2$ kecil tidak menjamin galat titik demi titik kecil di dekat lompatan diskontinuitas (fenomena Gibbs).</p>
  <h4>Keterkaitan</h4><p>Menjembatani norma Bab 4 menuju sifat kelengkapan Parseval Bab 7 dan taksiran Bab 17 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai galat $L^2$ nol dengan kesamaan fungsi di setiap titik terisolasi; dua fungsi yang berbeda di satu titik tetap memiliki jarak $L^2$ nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perluasan Fungsi dengan Fungsi Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan cara menguraikan fungsi sembarang $f(x)$ menjadi deret tak hingga fungsi eigen $\sum c_n y_n(x)$ sebagai generalisasi deret Fourier.</p>
  <details>
  <summary><h3>A. Analogi Penguraian Vektor pada Basis Ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa mencari koefisien deret fungsi eigen sama persis dengan memproyeksikan vektor ke sumbu-sumbu ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi formal $c_n = \langle f, y_n \rangle_w / \|y_n\|_w^2$ dari asumsi deret $f(x) = \sum c_n y_n(x)$.</p>
  <h4>Poin bahasan</h4><p>Pengalian kedua ruas dengan $w(x) y_m(x)$; integrasi suku demi suku pada $[a, b]$; penghilangan semua suku $n \neq m$ karena ortogonalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret perluasan fungsi eigen formal (generalized Fourier series) ditulis $f(x) \sim \sum_{n=1}^\infty c_n y_n(x)$ dengan tanda $\sim$ sebelum konvergensi dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$c_n = \frac{\langle f, y_n \rangle_w}{\langle y_n, y_n \rangle_w} = \frac{\int_a^b w(x) f(x) y_n(x)\,dx}{\int_a^b w(x) y_n(x)^2\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathbb{R}^3$, vektor $v = (3, 4, 5)$ diproyeksikan ke basis ortogonal $e_i$ dengan $c_i = v\cdot e_i / \|e_i\|^2$. Prinsip yang sama diterapkan pada $f(x) = x$ dengan basis $\sin(n\pi x/L)$ di $[0, L]$. Latihan: tulis proyeksi $f(x)$ pada ruang eigen dua dimensi pertama masalah Dirichlet $[0, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Pengintegralan suku demi suku bersifat formal pada tahap ini; syarat pembenaran konvergensi dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi Bab 6 (teknik hitung) dan Bab 7 (kelengkapan) [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengganti tanda $\sim$ dengan $=$ sebelum memastikan syarat kontinuitas dan batas fungsi $f(x)$.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Masalah Pemisahan Variabel yang Membutuhkan Perluasan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana masalah syarat awal pada persamaan panas dan gelombang memunculkan kebutuhan perluasan fungsi eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi awal $u(x, 0) = f(x)$ sebagai sumber masalah perluasan deret fungsi eigen pada PDB/PDP terpisah.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $u(x, t) = X(x) T(t)$; superposisi $u(x, t) = \sum c_n X_n(x) T_n(t)$; evaluasi di $t = 0$ menghasilkan $f(x) = \sum c_n X_n(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi linier menggabungkan seluruh mode eigen untuk memenuhi syarat awal spasial $f(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk persamaan panas $u_t = k u_{xx}$ dengan $u(0,t)=u(L,t)=0$: $u(x,t) = \sum_{n=1}^\infty c_n e^{-k(n\pi/L)^2 t}\sin(n\pi x/L)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batang sepanjang $L = \pi$ diberi distribusi suhu awal $u(x, 0) = 2\sin x - 5\sin 3x$, hanya dua koefisien tak nol yang muncul ($c_1 = 2, c_3 = -5$). Latihan: tuliskan syarat awal $u(x, 0) = x(\pi - x)$ dalam bentuk masalah perluasan eigen Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh PDP (persamaan panas, gelombang, Laplace) berada di rumpun 08 (Buku 32-37).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konteks aplikasi langsung mengapa Buku 29 penting sebelum masuk rumpun PDP [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah suhu awal dengan satu mode tunggal $c_1 X_1(x)$ alih-alih deret superposisi.</p>
  </details>
  <details>
  <summary><h3>C. Sifat Proyeksi Optimal (Best Approximation)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah parsial deret fungsi eigen meminimalkan galat kuadrat rata-rata dibanding kombinasi lain dari basis yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat keoptimalan koefisien Fourier tergeneralisasi dalam ruang $L^2_w(a, b)$.</p>
  <h4>Poin bahasan</h4><p>Teorema proyeksi ortogonal; alasan tidak perlu mengubah koefisien $c_1, c_2$ saat menambah suku baru $c_3 y_3$ (sifat hierarkis); perbandingan dengan interpolasi polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien bersifat stabil/independen ketika $c_k$ tidak bergantung pada jumlah total suku $N$ yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $S_N = \sum_{n=1}^N c_n \phi_n$, maka $\langle f - S_N, \phi_k \rangle_w = 0$ untuk seluruh $k = 1, \dots, N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisa $r_N = f - S_N$ selalu ortogonal terhadap seluruh subruang $\mathrm{span}\{\phi_1, \dots, \phi_N\}$, tepat seperti garis terpendek dari sebuah titik ke bidang di $\mathbb{R}^3$. Latihan: tunjukkan bahwa bila $\phi_n$ tidak saling ortogonal, menambah suku baru akan memaksa perhitungan ulang semua koefisien lama.</p>
  <h4>Batas Cakupan</h4><p>Sifat optimal berlaku khusus untuk norma $L^2_w$, bukan norma maksimum (Chebyshev).</p>
  <h4>Keterkaitan</h4><p>Memperkuat makna rumus jarak kuadrat rata-rata Bab 4.E [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien $c_1$ berubah nilainya ketika pemotongan deret dinaikkan dari $N = 3$ menjadi $N = 10$.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan Fungsi Genap, Ganjil, dan Perluasan Setengah Rentang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara pilihan syarat batas (Dirichlet vs Neumann) dengan jenis perpanjangan fungsi $f(x)$ dari $[0, L]$ ke $[-L, L]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan deret fungsi eigen Dirichlet di $[0, L]$ dengan perluasan ganjil dan Neumann dengan perluasan genap.</p>
  <h4>Poin bahasan</h4><p>Perluasan ganjil untuk basis $\sin(n\pi x/L)$; perluasan genap untuk basis $\cos(n\pi x/L)$; dampak kontinuitas di titik batas $x = 0$ dan $x = L$ terhadap laju konvergensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan ganjil periodik $f_{\text{odd}}$ memenuhi $f_{\text{odd}}(-x) = -f_{\text{odd}}(x)$; perluasan genap memenuhi $f_{\text{even}}(-x) = f_{\text{even}}(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 1$ pada $(0, L)$, perluasan ganjil melompat di $x = 0$ (laju koefisien $O(1/n)$), sedangkan perluasan genap tetap kontinu bernilai $1$ (konvergen seketika pada $c_0 = 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fungsi $f(x) = x$ pada $[0, L]$, perluasan genapnya berbentuk gelombang segitiga kontinu (koefisien meluruh $O(1/n^2)$), sedangkan perluasan ganjilnya berbentuk gigi gergaji yang lompat di $x = \pm L$ (koefisien meluruh $O(1/n)$). Latihan: bandingkan laju peluruhan $c_n$ untuk $f(x) = x(L-x)$ pada basis Dirichlet dan Neumann.</p>
  <h4>Batas Cakupan</h4><p>Teori penuh deret Fourier klasik berada pada cabang Kalkulus Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pilihan syarat batas Bab 2 dengan taksiran konvergensi Bab 8 dan Bab 17 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perluasan genap ketika syarat batas fisiknya adalah Dirichlet $u(0) = u(L) = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Menafsirkan Deret Berhingga versus Deret Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi yang sudah berada di dalam $\mathrm{span}$ berhingga dari fungsi umum yang memerlukan suku tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan deret perluasan fungsi eigen berhenti tepat pada beberapa suku saja versus deret tak hingga.</p>
  <h4>Poin bahasan</h4><p>Identitas trigonometri untuk mengubah $\sin^3 x$ atau $\cos^2 x$ menjadi kombinasi linier berhingga; sifat unik koefisien; alasan polinomial tak selalu berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $f$ memiliki spektrum berhingga terhadap basis $\{y_n\}$ jika hanya sejumlah berhingga koefisien $c_n$ yang tak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh identitas: $\sin^3 x = \frac{3}{4}\sin x - \frac{1}{4}\sin 3x$ (hanya $c_1 = 3/4$ dan $c_3 = -1/4$ yang tak nol pada basis Dirichlet $[0, \pi]$).</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $f(x) = \cos^2 x$ pada $[0, \pi]$ dengan basis Neumann langsung terurai tepat menjadi $\frac{1}{2} + \frac{1}{2}\cos 2x$ tanpa integrasi parsial! Sebaliknya, pada basis Dirichlet, $\cos^2 x$ menghasilkan deret sinus tak hingga. Latihan: uraikan $f(x) = \sin x \cos 2x$ pada basis Dirichlet $[0, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan identitas trigonometri baku untuk penyederhanaan spektrum.</p>
  <h4>Keterkaitan</h4><p>Membantu percepatan hitung sebelum masuk ke teknik integrasi penuh Bab 6 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Melakukan integrasi parsial panjang pada $f(x) = \sin^3 x$ untuk basis Dirichlet padahal identitas sudut rangkap menyelesaikannya dalam dua baris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menghitung Koefisien Perluasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik operasional menghitung koefisien Fourier tergeneralisasi $c_n$ dengan efisien, termasuk integrasi parsial berulang, fungsi sepotong-sepotong, serta pemeriksaan simetri.</p>
  <details>
  <summary><h3>A. Rumus Umum Koefisien $c_n$ dan Integrasi Tabular</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perhitungan integral $\int_a^b p_k(x)\sin(\mu_n x)\,dx$ memakai metode tabular (DI method).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien perluasan fungsi polinomial terhadap basis sinus dan kosinus secara cepat dan minim salah tanda.</p>
  <h4>Poin bahasan</h4><p>Penyusunan kolom turunan $D$ untuk polinomial dan kolom integral $I$ untuk $\sin(\mu_n x)$ atau $\cos(\mu_n x)$; penerapan tanda selang-seling $(+,-,+,-)$; evaluasi batas $x = 0$ dan $x = L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien perluasan ortogonal tak ternormalisasi adalah $c_n = \frac{\int_a^b w(x) f(x) y_n(x)\,dx}{\int_a^b w(x) y_n(x)^2\,dx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = x$ pada $[0, L]$ dengan basis $\sin(n\pi x/L)$: $c_n = \frac{2}{L}\left[-\frac{xL}{n\pi}\cos\frac{n\pi x}{L} + \frac{L^2}{n^2\pi^2}\sin\frac{n\pi x}{L}\right]_0^L = \frac{2L(-1)^{n+1}}{n\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = \pi$, $f(x) = x$ menghasilkan $c_n = \frac{2(-1)^{n+1}}{n}$, sehingga $x \sim 2(\sin x - \frac{1}{2}\sin 2x + \frac{1}{3}\sin 3x - \dots)$ di $(0, \pi)$. Latihan: hitung $c_n$ untuk $f(x) = x^2$ pada $[0, \pi]$ dengan basis Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Integrasi tabular praktis untuk polinomial dan eksponensial; fungsi transendental rumit dapat memakai bentuk integral tertutup.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 5.A pada latihan intensif Bab 15 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\cos(n\pi) = (-1)^n$ dan $\sin(n\pi) = 0$ saat mengevaluasi batas atas $x = L$.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Fungsi Sepotong-Sepotong (Piecewise)</h3></summary>
  <p><strong>Catatan:</strong> Memecah integral koefisien $c_n$ di titik sambung $x_c$ untuk fungsi tangga, pulsa segitiga, dan beban terpusat sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien $c_n$ untuk fungsi kontinu atau tak kontinu sepotong-sepotong pada $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Pemecahan $\int_0^L = \int_0^{c} + \int_{c}^L$; pemanfaatan sifat aditif integral; penyederhanaan nilai $\cos(n\pi c/L)$ dan $\sin(n\pi c/L)$ pada pecahan khusus ($c = L/2, L/3$).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kontinu sepotong-sepotong (piecewise continuous) memiliki paling banyak sejumlah berhingga lompatan berhingga pada $[a, b]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 1$ pada $(0, L/2)$ dan $0$ pada $(L/2, L)$: $c_n = \frac{2}{L}\int_0^{L/2} \sin\frac{n\pi x}{L}\,dx = \frac{2}{n\pi}\left(1 - \cos\frac{n\pi}{2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh di atas, $c_1 = 2/\pi$, $c_2 = 4/(2\pi) = 2/\pi$, $c_3 = 2/(3\pi)$, $c_4 = 0$. Pola berulang mod $4$. Latihan: hitung $c_n$ untuk gelombang tenda (segitiga simetris) setinggi $h$ di $x = L/2$ pada $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan fungsi tak terintegralkan di sekitar asimtot vertikal.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemodelan getaran dawai yang dipetik (Bab 16) [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan panjang subinterval $c$ alih-alih panjang domain penuh $L$ saat menghitung norma $\|y_n\|^2 = L/2$.</p>
  </details>
  <details>
  <summary><h3>C. Pemanfaatan Simetri untuk Mengeliminasi Suku</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simetri terhadap titik tengah $x = L/2$ atau $x = 0$ untuk memprediksi koefisien mana yang bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas setengah pekerjaan hitung dengan mengenali apakah $f(x)$ simetris genap atau ganjil terhadap pusat interval.</p>
  <h4>Poin bahasan</h4><p>Pada $[0, L]$: $\sin(n\pi x/L)$ simetris terhadap $L/2$ untuk $n$ ganjil dan antisimetris untuk $n$ genap; konsekuensi $c_{2k} = 0$ bila $f(L-x) = f(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $f$ dikatakan simetris terhadap titik tengah $L/2$ jika $f(L - x) = f(x)$, dan antisimetris jika $f(L - x) = -f(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $f(L - x) = f(x)$, maka pada basis Dirichlet $[0, L]$: $c_{2k} = 0$ dan $c_{2k-1} = \frac{4}{L}\int_0^{L/2} f(x)\sin\frac{(2k-1)\pi x}{L}\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = x(L - x)$ di $[0, L]$, karena $f(L-x) = f(x)$, semua koefisien genap otomatis nol: $c_{2k} = 0$. Hanya $c_{2k-1} = \frac{8L^2}{(2k-1)^3\pi^3}$ yang tak nol. Latihan: periksa apakah $c_{2k-1} = 0$ untuk $f(x) = x - L/2$ pada basis Dirichlet $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Aturan simetri titik tengah berlaku bila bobot $w(x)$ dan syarat batas juga simetris terhadap $L/2$.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perhitungan pada Bab 15 dan soal cerita Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $c_{2k} = 0$ pada fungsi $f(x) = x^2$ di $[0, L]$ padahal $x^2$ tidak simetris terhadap $L/2$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Koefisien untuk Basis Robin</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan alur perhitungan koefisien $c_n$ ketika norma penyebutnya mengandung suku koreksi batas Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien perluasan fungsi sederhana terhadap basis $\sin(\mu_n x)$ hasil syarat batas Robin $y(0)=0, y'(L)+h y(L)=0$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi pembilang $\int_0^L f(x)\sin(\mu_n x)\,dx$; pembagian oleh norma tertutup $\frac{1}{2}(L + \frac{h}{h^2 + \mu_n^2})$ dari Bab 4.C; penyederhanaan memakai $\cos(\mu_n L) = -\frac{h}{\mu_n}\sin(\mu_n L)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Robin membutuhkan pasangan $(\mu_n, \|y_n\|^2)$ yang konsisten dengan akar persamaan transendental terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>$c_n = \frac{2(h^2 + \mu_n^2)}{L(h^2 + \mu_n^2) + h} \int_0^L f(x)\sin(\mu_n x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 1$ pada $[0, L]$, pembilangnya adalah $\frac{1 - \cos(\mu_n L)}{\mu_n}$. Pada $L = 1, h = 1$ dan $\mu_1 \approx 2{,}0288$, $\cos(\mu_1) \approx -0{,}4422$, sehingga $c_1 \approx \frac{1 - (-0{,}4422)}{2{,}0288 \times 0{,}5978} \approx 1{,}189$. Latihan: hitung $c_1$ dan $c_2$ untuk $f(x) = x$ pada $L=1, h=1$.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik $\mu_n$ diperlakukan sebagai masukan diketahui atau ditaksir secara grafis.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung Bab 2.D dan Bab 4.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengganti $\sin(\mu_n L)$ dengan $0$ saat mengevaluasi integral parsial, padahal $\mu_n L$ bukan kelipatan bulat $\pi$ pada syarat Robin.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Khusus Koefisien Nol dan Mode Konstan $c_0$</h3></summary>
  <p><strong>Catatan:</strong> Menekankan perbedaan rumus faktor $1/L$ (atau $1/(2L)$) pada suku $c_0$ dibandingkan $2/L$ pada $c_n$ ($n \ge 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kekeliruan faktor dua yang paling umum saat menghitung koefisien mode konstan pada basis Neumann dan periodik.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $c_0 = \frac{1}{L}\int_0^L f(x)\,dx$ untuk Neumann (nilai rata-rata $f$ di $[0, L]$); evaluasi $c_0 = \frac{1}{2L}\int_{-L}^L f(x)\,dx$ untuk periodik; konvensi alternatif $a_0/2$ pada deret Fourier.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai rata-rata fungsi $f$ pada $[a, b]$ adalah $\bar{f} = \frac{1}{b-a}\int_a^b f(x)\,dx$, tepat sama dengan koefisien $c_0$ ketika $y_0(x) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Neumann $[0, L]$: $f(x) \sim c_0 + \sum_{n=1}^\infty c_n \cos\frac{n\pi x}{L}$ dengan $c_0 = \frac{1}{L}\int_0^L f(x)\,dx$ dan $c_n = \frac{2}{L}\int_0^L f(x)\cos\frac{n\pi x}{L}\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = x$ di $[0, L]$ dengan basis Neumann: $c_0 = \frac{1}{L}\int_0^L x\,dx = \frac{L}{2}$, dan untuk $n \ge 1$, $c_n = \frac{2L((-1)^n - 1)}{n^2\pi^2}$. Latihan: verifikasi bahwa pada $n = 0$, limit ekspresi integral Neumann tidak menghasilkan pembagian nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan deret Fourier kompleks $c_n e^{in\pi x/L}$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4.A dan mencegah galat klasik yang dirangkum di Bab 13 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi $a_0/2$ (di mana $a_0 = \frac{2}{L}\int f$) dengan konvensi $c_0$ (di mana $c_0 = \frac{1}{L}\int f$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kelengkapan Himpunan Fungsi Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mengapa basis fungsi eigen cukup untuk merepresentasikan seluruh fungsi di ruang $L^2_w(a,b)$ tanpa ada komponen yang tertinggal, melalui pertidaksamaan Bessel dan identitas Parseval.</p>
  <details>
  <summary><h3>A. Arti Geometris Kelengkapan dalam Ruang Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa himpunan ortonormal yang belum lengkap ibarat sumbu $(x, y)$ yang gagal menyatakan vektor berarah $z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat antara himpunan ortonormal saja dengan himpunan ortonormal yang lengkap (complete).</p>
  <h4>Poin bahasan</h4><p>Definisi kelengkapan: $\langle f, \phi_n \rangle_w = 0$ untuk semua $n \implies f = 0$ hampir di mana-mana; contoh himpunan tak lengkap (membuang $\sin x$ dari basis Dirichlet); pernyataan teorema kelengkapan untuk masalah nilai eigen reguler.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan ortonormal $\{\phi_n\}_{n=1}^\infty$ disebut lengkap di $L^2_w(a, b)$ jika setiap fungsi $f \in L^2_w(a, b)$ memenuhi $\lim_{N\to\infty} \|f - \sum_{n=1}^N \langle f, \phi_n \rangle_w \phi_n\|_w = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri himpunan tak lengkap: terdapat fungsi tak nol $g \in L^2_w(a,b)$ yang ortogonal terhadap seluruh anggota himpunan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan $\{\sin(2x), \sin(3x), \sin(4x), \dots\}$ tetap ortogonal di $[0, \pi]$, tetapi tidak lengkap karena $\sin x$ ortogonal terhadap semuanya. Latihan: berikan contoh fungsi tak nol yang ortogonal terhadap seluruh $\{\cos(nx)\}_{n=1}^\infty$ pada $[0, \pi]$ (jawab: $g(x) = 1$).</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh teorema kelengkapan untuk operator Sturm-Liouville umum berada pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 ke pembuktian Parseval dan konvergensi Bab 8 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira ortogonalitas otomatis menjamin kelengkapan tanpa memeriksa apakah ada mode (seperti $\lambda_0 = 0$) yang terlewat.</p>
  </details>
  <details>
  <summary><h3>B. Pertidaksamaan Bessel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas jumlah kuadrat koefisien perluasan $\sum_{n=1}^N c_n^2 \le \|f\|_w^2$ dari kepositifan norma sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pertidaksamaan Bessel dan menarik kesimpulan wajib $\lim_{n\to\infty} c_n = 0$ untuk setiap fungsi berenergi hingga.</p>
  <h4>Poin bahasan</h4><p>Penguraian $0 \le \|f - S_N\|_w^2 = \|f\|_w^2 - \sum_{n=1}^N |c_n|^2$; penarikan limit $N \to \infty$; implikasi lema Riemann-Lebesgue $c_n \to 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertidaksamaan Bessel untuk basis ortonormal $\{\phi_n\}$ menyatakan $\sum_{n=1}^\infty |\langle f, \phi_n \rangle_w|^2 \le \|f\|_w^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk basis ortogonal tak ternormalisasi $\{y_n\}$: $\sum_{n=1}^\infty |c_n|^2 \|y_n\|_w^2 \le \|f\|_w^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 1$ pada $[0, \pi]$ dengan basis Dirichlet: $\|f\|^2 = \pi$, sedangkan $c_{2k-1} = \frac{4}{(2k-1)\pi}$ dan $\|y_n\|^2 = \pi/2$. Dua suku pertama memberi $\frac{\pi}{2}(c_1^2 + c_3^2) = \frac{8}{\pi}(1 + \frac{1}{9}) \approx 2{,}829 \le \pi \approx 3{,}142$. Latihan: tambahkan suku $c_5$ dan periksa jaraknya ke $\pi$.</p>
  <h4>Batas Cakupan</h4><p>Bessel hanya menyatakan ketidaksamaan $\le$; kesamaan mutlak membutuhkan syarat kelengkapan.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah penengah langsung menuju identitas Parseval pada subbab C [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $|c_n|^2$ dengan $\|y_n\|_w^2$ ketika memakai basis ortogonal yang belum dinormalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Identitas Parseval dan Kekekalan Energi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bahwa pada himpunan lengkap, energi total sinyal $\|f\|_w^2$ tepat sama dengan jumlah energi tiap mode eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas Parseval untuk menghitung jumlah deret numerik tak hingga dan menilai persentase energi suku awal.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi antara $\|f - S_N\|_w \to 0$ dan $\sum |c_n|^2 = \|f\|_w^2$; tafsiran energi mekanik/termal; aplikasi klasik menghitung $\sum 1/n^2 = \pi^2/6$ dan $\sum 1/(2k-1)^2 = \pi^2/8$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Parseval menyatakan $\|f\|_w^2 = \sum_{n=1}^\infty |\langle f, \phi_n \rangle_w|^2$ untuk setiap basis ortonormal lengkap $\{\phi_n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk basis Dirichlet di $[0, L]$: $\int_0^L f(x)^2\,dx = \frac{L}{2}\sum_{n=1}^\infty c_n^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari perluasan $f(x) = 1$ di $[0, \pi]$ ($c_{2k-1} = \frac{4}{(2k-1)\pi}$), Parseval memberi $\pi = \frac{\pi}{2}\sum_{k=1}^\infty \frac{16}{(2k-1)^2\pi^2} \implies \sum_{k=1}^\infty \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$. Latihan: gunakan Parseval pada $f(x) = x$ di $[0, \pi]$ untuk membuktikan $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk ruang $L^2_w$ dengan fungsi berenergi hingga ($\int w f^2\,dx \lt \infty$).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat ukur presisi pemotongan deret pada Bab 17 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Parseval pada fungsi seperti $f(x) = x^{-1/2}$ di $(0, 1)$ yang integral kuadratnya divergen.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Sisa Energi Setelah Pemotongan $N$ Suku</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas Parseval untuk menghitung fraksi energi yang tertangkap oleh $N$ suku pertama tanpa menghitung ekor tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif kuadrat rata-rata $\eta_N = \frac{\|f - S_N\|_w^2}{\|f\|_w^2}$ secara eksak.</p>
  <h4>Poin bahasan</h4><p>Definisi fraksi energi tertangkap $R_N = \frac{\sum_{n=1}^N |c_n|^2 \|y_n\|_w^2}{\|f\|_w^2}$; galat relatif $\eta_N = 1 - R_N$; kriteria memilih $N$ minimal untuk menangkap $99\%$ energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi energi mode ke-$n$ adalah $p_n = \frac{|c_n|^2 \|y_n\|_w^2}{\|f\|_w^2}$, memenuhi $\sum_{n=1}^\infty p_n = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\eta_N = 1 - \frac{\sum_{n=1}^N |c_n|^2 \|y_n\|_w^2}{\|f\|_w^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang segitiga simetris $f(x) = x$ ($0 \le x \le 1/2$), $1-x$ ($1/2 \le x \le 1$), diketahui $\|f\|^2 = 1/12 \approx 0{,}08333$ dan $c_1 = 4/\pi^2$. Mode pertama saja menangkap $p_1 = \frac{(1/2)(16/\pi^4)}{1/12} = \frac{96}{\pi^4} \approx 0{,}9855$ ($98{,}55\%$ energi!). Latihan: hitung fraksi energi mode pertama untuk fungsi tangga $f(x) = 1$ di $[0, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Ukuran energi tinggi tidak selalu berarti simpangan maksimum titik demi titik sudah kecil jika ada lompatan tajam.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif utama pada Bab 17 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio amplitudo $\sum |c_n|$ alih-alih rasio kuadrat energi $\sum |c_n|^2 \|y_n\|^2$.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Kelengkapan terhadap Keunikan Koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika dua fungsi kontinu memiliki koefisien perluasan identik pada basis lengkap, maka kedua fungsi tersebut sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat keunikan representasi deret fungsi eigen untuk fungsi kontinu.</p>
  <h4>Poin bahasan</h4><p>Pembentukan selisih $h = f - g$; pembuktian $\langle h, \phi_n \rangle_w = 0$ untuk seluruh $n$; penggunaan Parseval $\|h\|_w^2 = 0$; kesimpulan $f(x) = g(x)$ untuk setiap $x$ bila keduanya kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kontinu yang memenuhi $\int_a^b w(x) h(x)^2\,dx = 0$ dengan $w(x) > 0$ wajib bernilai $h(x) \equiv 0$ di seluruh $[a, b]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\langle f, \phi_n \rangle_w = \langle g, \phi_n \rangle_w$ untuk semua $n$, maka $\|f - g\|_w = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua profil suhu kontinu awal pada batang memiliki koefisien Dirichlet $c_n$ identik, keduanya tidak mungkin berbeda di titik mana pun. Sebaliknya, jika $f$ dan $g$ hanya berbeda di satu titik diskret $x = L/2$, seluruh koefisien $c_n$-nya tetap sama! Latihan: jelaskan mengapa perubahan nilai $f(L/2)$ tidak mengubah nilai integral $\langle f, y_n \rangle$.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan kesamaan di setiap titik memerlukan kontinuitas; secara umum di $L^2_w$ kesamaan hanya berlaku hampir di mana-mana.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan konvergensi titik demi titik di Bab 8 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $f(x_0) = g(x_0)$ pada titik lompatan hanya karena koefisien perluasan keduanya sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Konvergensi Perluasan Fungsi Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan tiga jenis konvergensi deret fungsi eigen (kuadrat rata-rata, titik demi titik, dan seragam), menganalisis fenomena Gibbs, serta menjelaskan syarat diferensiasi suku demi suku.</p>
  <details>
  <summary><h3>A. Perbandingan Konvergensi $L^2$, Titik demi Titik, dan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hierarki kekuatan ketiga mode konvergensi beserta contoh pembedanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tepat antara konvergensi rata-rata kuadrat, titik demi titik, dan seragam pada deret fungsi eigen.</p>
  <h4>Poin bahasan</h4><p>Konvergensi seragam $\implies$ titik demi titik dan $L^2$ (pada interval terbatas); konvergensi $L^2$ tidak menjamin konvergensi titik demi titik; contoh $S_N$ yang melampaui nilai batas (overshoot).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam berarti $\sup_{x\in[a,b]} |f(x) - S_N(x)| \to 0$ saat $N \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada interval terbatas $[a, b]$ dengan $w(x) \le M$: $\|f - S_N\|_w \le \sqrt{M(b-a)}\,\sup_{[a,b]} |f - S_N|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = 1$ di $(0, \pi)$ dengan basis Dirichlet, deret konvergen $L^2$ dan titik demi titik di dalam $(0, \pi)$, tetapi gagal konvergen seragam di dekat $x = 0$ dan $x = \pi$ karena $S_N(0) = S_N(\pi) = 0 \neq 1$. Latihan: tentukan apakah perluasan Dirichlet untuk $f(x) = \sin x$ konvergen seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvergensi lemah atau ruang Sobolev.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 menuju teorema titik demi titik Dirichlet pada subbab B [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi titik demi titik di seluruh titik dalam $(a, b)$ otomatis berarti konvergensi seragam.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Konvergensi Titik demi Titik di Titik Kontinu dan Lompatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan nilai limit deret fungsi eigen pada titik kontinu dan nilai rata-rata batas kiri-kanan pada titik lompatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi nilai eksak jumlah deret fungsi eigen di setiap titik $x \in [a, b]$, termasuk titik diskontinuitas dan titik ujung.</p>
  <h4>Poin bahasan</h4><p>Syarat $f$ dan $f'$ kontinu sepotong-sepotong pada $[a, b]$; nilai limit $\frac{1}{2}[f(x^+) + f(x^-)]$ pada titik dalam $(a, b)$; perilaku di titik ujung $a$ dan $b$ sesuai syarat batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas satu sisi didefinisikan sebagai $f(x^+) = \lim_{t\to x^+} f(t)$ dan $f(x^-) = \lim_{t\to x^-} f(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x \in (a, b)$: $\lim_{N\to\infty} S_N(x) = \frac{f(x^+) + f(x^-)}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $f(x) = 0$ pada $[0, 1)$ dan $f(x) = 2$ pada $(1, 2]$ diperluas dengan basis Dirichlet pada $[0, 2]$: di $x = 1$ deret konvergen ke $\frac{0+2}{2} = 1$; di $x = 0$ dan $x = 2$ deret konvergen ke $0$. Latihan: tentukan nilai limit deret di $x = 0, 1, 2$ jika diperluas dengan basis Neumann.</p>
  <h4>Batas Cakupan</h4><p>Asumsi $f$ dan $f'$ kontinu sepotong-sepotong cukup praktis untuk seluruh aplikasi teknik; syarat Dini umum di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan keraguan penggunaan tanda $=$ vs $\sim$ dari Bab 5.A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung limit deret di titik lompatan memakai nilai $f(x_0)$ yang didefinisikan sewenang-wenang, alih-alih rata-rata $\frac{1}{2}(f(x_0^+) + f(x_0^-))$.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Konvergensi Seragam dan Uji M-Weierstrass</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat agar deret fungsi eigen konvergen seragam pada seluruh interval tertutup $[a, b]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah fungsi $f$ memenuhi syarat kontinuitas dan syarat batas agar deret perluasannya konvergen seragam.</p>
  <h4>Poin bahasan</h4><p>Syarat $f \in C[a, b]$, $f'$ kontinu sepotong-sepotong, dan $f$ memenuhi syarat batas homogen terkait (misalnya $f(0)=f(L)=0$ untuk Dirichlet); peluruhan koefisien $O(1/n^2)$; penerapan uji M-Weierstrass.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji M-Weierstrass menyatakan bahwa jika $|c_n y_n(x)| \le M_n$ pada $[a, b]$ dan $\sum M_n \lt \infty$, maka $\sum c_n y_n(x)$ konvergen mutlak dan seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk basis Dirichlet dengan $f(0)=f(L)=0$: $|c_n| \le K/n^2$, sehingga $\sum |c_n \sin(n\pi x/L)| \le \sum K/n^2 \lt \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $f(x) = x(\pi - x)$ pada $[0, \pi]$ kontinu dan memenuhi $f(0)=f(\pi)=0$; koefisien Dirichletnya $c_{2k-1} = \frac{8}{(2k-1)^3\pi}$ meluruh $O(1/n^3)$, sehingga deretnya konvergen mutlak dan seragam! Latihan: periksa konvergensi seragam deret Dirichlet dan Neumann untuk $f(x) = x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria konvergensi seragam untuk deret yang tidak konvergen mutlak.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat perpanjangan genap/ganjil Bab 5.D dengan laju peluruhan koefisien Bab 17 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap $f$ yang kontinu di $[0, L]$ selalu menghasilkan deret Dirichlet konvergen seragam meskipun $f(0) \neq 0$.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Gibbs di Dekat Lompatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan overshoot sekitar $9\%$ dari tinggi lompatan yang tidak hilang walaupun $N \to \infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lokasi dan besar lonjakan fenomena Gibbs pada jumlah parsial deret fungsi eigen di sekitar diskontinuitas lompatan.</p>
  <h4>Poin bahasan</h4><p>Penyempitan lebar puncak lonjakan sebesar $O(1/N)$; besar puncak tetap sekitar $0{,}0895$ kali tinggi lompatan total; penyebab analitis dari integral sinus $\mathrm{Si}(\pi)/\pi - \frac{1}{2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Wilbraham-Gibbs adalah nilai limit overshoot relatif sebesar $\frac{1}{\pi}\int_0^\pi \frac{\sin t}{t}\,dt - \frac{1}{2} \approx 0{,}08949$ ($8{,}95\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk lompatan sebesar $\Delta = f(x_0^+) - f(x_0^-)$, nilai puncak $S_N$ di sisi atas mencapai $f(x_0^+) + 0{,}0895\,|\Delta|$ saat $N \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fungsi tangga $f(x) = 1$ di $(0, \pi)$ yang diperluas ganjil (lompatan $\Delta = 2$ di $x = 0$), puncak overshoot mencapai $1 + 0{,}0895(2) \approx 1{,}179$ di dekat $x = \pi/N$. Latihan: tentukan tinggi puncak overshoot saat memperluas fungsi dengan lompatan dari $0$ ke $5$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan filter penghalusan Lanczos atau Cesaro (Fejer) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara visual perbedaan antara konvergensi $L^2$ (Bab 4.E) dan konvergensi seragam [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah $N$ dari $100$ menjadi $1000$ akan menghilangkan tinggi lonjakan Gibbs, padahal ia hanya menggeser puncak lebih dekat ke titik lompatan.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi dan Diferensiasi Suku demi Suku</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kapan deret fungsi eigen aman diintegralkan dan kapan aman diturunkan suku demi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aturan aman integrasi suku demi suku (selalu sah untuk $L^2$) dari syarat ketat diferensiasi suku demi suku.</p>
  <h4>Poin bahasan</h4><p>Integrasi suku demi suku memperbaiki laju konvergensi sebesar satu pangkat $1/n$ dan selalu sah pada $L^2$; diferensiasi memperburuk laju konvergensi sebesar satu pangkat $n$ dan menuntut syarat batas serta kontinuitas $f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diferensiasi formal $\sum c_n y_n'(x)$ hanya valid bila deret turunannya konvergen seragam atau $f$ kontinu dan memenuhi syarat batas terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $f(x) = \sum_{n=1}^\infty c_n \sin\frac{n\pi x}{L}$ kontinu dengan $f(0)=f(L)=0$ dan $f'$ kontinu sepotong-sepotong, maka $f'(x) \sim \sum_{n=1}^\infty \frac{n\pi}{L} c_n \cos\frac{n\pi x}{L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan deret gigi gergaji $x \sim 2\sum (-1)^{n+1}\frac{\sin nx}{n}$ menghasilkan $2\sum (-1)^{n+1}\cos nx$ yang divergen di semua titik karena melanggar syarat $f(\pi) = 0$! Sebaliknya, mengintegralkannya menghasilkan deret konvergen mutlak untuk $x^2/2$. Latihan: periksa apakah deret Dirichlet untuk $f(x) = x(\pi - x)$ sah diturunkan suku demi suku.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan turunan dalam arti distribusi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan penting pada analisis percepatan dawai Bab 16 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menurunkan deret fungsi eigen suku demi suku tanpa mengecek apakah suku baru $n c_n$ masih menuju nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Masalah Eigen dengan Fungsi Bobot $w(x)$</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kerangka masalah nilai eigen ke persamaan berkoefisien variabel $(p(x)y')' + q(x)y + \lambda w(x) y = 0$ yang memunculkan bobot positif $w(x)$ dalam ortogonalitas.</p>
  <details>
  <summary><h3>A. Mengubah Persamaan Orde Dua ke Bentuk Sturm-Liouville</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan faktor integrasi $\mu(x) = \frac{1}{a_2(x)}\exp(\int \frac{a_1(x)}{a_2(x)}\,dx)$ untuk memperoleh bentuk self-adjoint berbobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah PDB linier $a_2(x)y'' + a_1(x)y' + (a_0(x) + \lambda r(x))y = 0$ menjadi $(p(x)y')' + q(x)y + \lambda w(x)y = 0$ dan membaca $p, q, w$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi faktor integrasi; verifikasi $p(x) > 0$ dan $w(x) > 0$ pada interval terbuka $(a, b)$; contoh pada persamaan Cauchy-Euler dan Bessel sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi bobot (weight function) $w(x) > 0$ adalah pengali parameter $\lambda$ setelah persamaan ditulis dalam bentuk self-adjoint.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p(x) = \exp\left(\int \frac{a_1(x)}{a_2(x)}\,dx\right)$, $q(x) = \frac{a_0(x)}{a_2(x)}p(x)$, dan $w(x) = \frac{r(x)}{a_2(x)}p(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan Cauchy-Euler $x^2 y'' + x y' + \lambda y = 0$ ($1 \le x \le e$), bagi dengan $x$ untuk memperoleh $(x y')' + \frac{\lambda}{x}y = 0$, sehingga $p(x) = x$, $q(x) = 0$, dan $w(x) = 1/x$. Latihan: ubah $y'' + 2y' + \lambda y = 0$ pada $[0, 1]$ ke bentuk self-adjoint dan tentukan $w(x)$.</p>
  <h4>Batas Cakupan</h4><p>Teori klasifikasi reguler versus singular secara mendalam menjadi cakupan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung identitas Lagrange Bab 3.B dan prasyarat penyelesaian kasus berbobot di bawah [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Membaca $w(x) = 1$ dari persamaan $a_2(x)y'' + a_1(x)y' + \lambda y = 0$ tanpa mengalikannya dengan faktor integrasi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan Masalah Eigen Cauchy-Euler Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Contoh lengkap masalah eigen berbobot yang memiliki solusi tertutup menggunakan substitusi $x = e^t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai eigen, fungsi eigen, dan ortogonalitas berbobot $w(x) = 1/x$ pada $x^2 y'' + x y' + \lambda y = 0$ di $[1, b]$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $t = \ln x$ memetakan $[1, b]$ ke $[0, \ln b]$; reduksi menjadi $y_{tt} + \lambda y = 0$; penarikan kembali $\sin(\frac{n\pi \ln x}{\ln b})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Liouville-sederhana $t = \ln x$ menormalkan masalah Cauchy-Euler berbobot menjadi masalah koefisien konstan biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(1)=0, y(b)=0$: $\lambda_n = \left(\frac{n\pi}{\ln b}\right)^2$, $y_n(x) = \sin\left(\frac{n\pi \ln x}{\ln b}\right)$, ortogonal terhadap $w(x) = \frac{1}{x}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $b = e$ ($\ln b = 1$), $\lambda_n = n^2\pi^2$ dan $y_n(x) = \sin(n\pi \ln x)$. Norma berbobotnya adalah $\int_1^e \frac{1}{x}\sin^2(n\pi \ln x)\,dx = \int_0^1 \sin^2(n\pi t)\,dt = \frac{1}{2}$. Latihan: selesaikan kasus Neumann $y'(1)=0, y'(e)=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas titik singular $x = 0$ sebagai ujung interval.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan kajian persamaan Cauchy-Euler Buku 06 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor bobot $1/x$ ke dalam integral ortogonalitas dan norma pada $[1, e]$.</p>
  </details>
  <details>
  <summary><h3>C. Menyelesaikan Masalah Eigen Berperedam $y'' + 2a y' + \lambda y = 0$</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana suku turunan pertama konstan memunculkan bobot eksponensial $w(x) = e^{2ax}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai eigen, fungsi eigen, dan koefisien perluasan berbobot $e^{2ax}$ untuk persamaan $y'' + 2a y' + \lambda y = 0$ dengan syarat Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Faktor integrasi $e^{2ax}$ menghasilkan $(e^{2ax} y')' + \lambda e^{2ax} y = 0$; akar karakteristik $r = -a \pm i\sqrt{\lambda - a^2}$; syarat $\lambda > a^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran spektrum akibat suku redaman $2a y'$ mendorong semua nilai eigen Dirichlet ke atas $a^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(0)=0, y(L)=0$: $\lambda_n = a^2 + \left(\frac{n\pi}{L}\right)^2$ dan $y_n(x) = e^{-ax}\sin\left(\frac{n\pi x}{L}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek ortogonalitas berbobot $w(x) = e^{2ax}$: $\int_0^L e^{2ax}(e^{-ax}\sin\frac{m\pi x}{L})(e^{-ax}\sin\frac{n\pi x}{L})\,dx = \int_0^L \sin\frac{m\pi x}{L}\sin\frac{n\pi x}{L}\,dx = 0$ untuk $m \neq n$! Latihan: tulis rumus koefisien perluasan $c_n$ untuk $f(x) = 1$ pada $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk koefisien konstan $a$; kasus $a(x)$ variabel memerlukan transformasi Liouville umum di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Contoh paling transparan mengenai bagaimana faktor $e^{2ax}$ membatalkan $e^{-ax}$ dalam integral ortogonalitas [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menguji $\lambda > 0$ saja dan lupa bahwa di rentang $0 \lt \lambda \le a^2$ akarnya tetap real (tidak berosilasi).</p>
  </details>
  <details>
  <summary><h3>D. Rumus Koefisien dan Parseval Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Memastikan faktor $w(x)$ selalu hadir baik di pembilang, penyebut, maupun energi total Parseval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus perluasan dan identitas Parseval berbobot secara konsisten tanpa salah satu integral kehilangan faktor $w(x)$.</p>
  <h4>Poin bahasan</h4><p>Pembilang $\int_a^b w(x) f(x) y_n(x)\,dx$; penyebut $\int_a^b w(x) y_n(x)^2\,dx$; identitas Parseval $\int_a^b w(x) f(x)^2\,dx = \sum c_n^2 \|y_n\|_w^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang $L^2_w(a, b)$ adalah himpunan fungsi terukur yang memenuhi $\int_a^b w(x) |f(x)|^2\,dx \lt \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$c_n = \frac{\int_a^b w(x) f(x) y_n(x)\,dx}{\int_a^b w(x) y_n(x)^2\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh subbab C ($w(x) = e^{2ax}$ dan $y_n = e^{-ax}\sin(n\pi x/L)$), norma kuadratnya bernilai $\|y_n\|_w^2 = L/2$ dan koefisiennya $c_n = \frac{2}{L}\int_0^L e^{ax} f(x)\sin(n\pi x/L)\,dx$. Latihan: verifikasi pangkat $e^{ax}$ di dalam pembilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bobot yang dapat bernilai negatif atau berubah tanda (masalah Sturm-Liouville tak tentu).</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh rumus Bab 4, 6, dan 7 dalam bentuk umum berbobot [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Meletakkan $w(x)$ hanya di pembilang tetapi melupakannya di penyebut $\|y_n\|_w^2$.</p>
  </details>
  <details>
  <summary><h3>E. Makna Fisis Fungsi Bobot pada Getaran Tak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan $w(x)$ dengan kerapatan massa per satuan panjang $\rho(x)$ pada dawai atau kapasitas kalor $c(x)\rho(x)$ pada batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan secara fisis mengapa ortogonalitas dan energi Parseval selalu memuat bobot kerapatan $\rho(x)$.</p>
  <h4>Poin bahasan</h4><p>Persamaan gelombang dawai tak seragam $\rho(x) u_{tt} = (T(x) u_x)_x$; pemisahan variabel memberi $-(T(x) X')' = \lambda \rho(x) X$; energi kinetik sebanding dengan $\int_0^L \rho(x) u_t^2\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot fisis $w(x) = \rho(x) > 0$ adalah distribusi massa linier ($\text{kg/m}$) sepanjang bentang dawai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas Parseval berbobot menyatakan energi total merupakan jumlah energi masing-masing mode normal getaran tak seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dawai lebih berat di sisi kanan ($\rho(x) = 1 + x$), fungsi eigen memiliki amplitudo sedikit berbeda dari sinus murni dan dua mode berbeda ortogonal terhadap bobot $\int_0^L (1+x) X_m X_n\,dx = 0$. Latihan: jelaskan makna fisis $p(x) = T(x)$ dan $w(x) = c(x)\rho(x)$ pada batang konduksi panas tak seragam.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitis untuk $\rho(x)$ sembarang umumnya tidak elementer dan diselesaikan secara numerik atau metode Rayleigh-Ritz.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan konsep menuju tafsiran fisis mode getar Bab 11 dan teori umum Buku 30 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua mode normal dawai tak seragam tegak lurus tanpa faktor kerapatan massa $\rho(x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Masalah Eigen Orde Empat Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas masalah nilai eigen ke operator biharmonik $y^{(4)} = \lambda y$ yang memodelkan getaran lentur balok Euler-Bernoulli.</p>
  <details>
  <summary><h3>A. Operator Biharmonik $y^{(4)} = \lambda y$ dan Sifat Simetrinya</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan empat kali integrasi parsial bahwa operator $L[y] = y^{(4)}$ simetris pada syarat batas balok standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa masalah nilai eigen orde empat balok memiliki nilai eigen real positif dan fungsi eigen saling ortogonal.</p>
  <h4>Poin bahasan</h4><p>Identitas Lagrange orde empat $\int_0^L (u v^{(4)} - v u^{(4)})\,dx = [u v''' - u' v'' + u'' v' - u''' v]_0^L$; pemeriksaan lenyapnya suku batas pada tumpuan sendi-sendi, jepit-jepit, dan kantilever.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk balok seragam dengan kekakuan lentur $EI$ dan massa linier $\rho A$, parameter eigen adalah $\lambda = \mu^4 = \frac{\rho A \omega^2}{EI}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi umum untuk $\lambda = \mu^4 > 0$: $y(x) = c_1 \cos(\mu x) + c_2 \sin(\mu x) + c_3 \cosh(\mu x) + c_4 \sinh(\mu x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tumpuan sendi-sendi ($y=0, y''=0$ di $0$ dan $L$), setiap suku $u v''' - u' v'' + u'' v' - u''' v$ di kedua ujung bernilai nol. Latihan: periksa lenyapnya suku batas pada balok kantilever ($y(0)=y'(0)=0$ dan $y''(L)=y'''(L)=0$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada balok Euler-Bernoulli seragam tanpa beban aksial tekan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi kajian kasus balok Bab 18 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi $\lambda = \mu^4$ hanya berisi $\cos$ dan $\sin$, padahal suku hiperbolik $\cosh$ dan $\sinh$ wajib hadir.</p>
  </details>
  <details>
  <summary><h3>B. Balok Tumpuan Sendi-Sendi (Simply Supported)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus orde empat paling sederhana yang menghasilkan basis sinus persis seperti dawai Dirichlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai eigen $\lambda_n = (n\pi/L)^4$ dan fungsi eigen $\sin(n\pi x/L)$ untuk balok sendi-sendi.</p>
  <h4>Poin bahasan</h4><p>Penerapan $y(0) = 0$ dan $y''(0) = 0 \implies c_1 = c_3 = 0$; penerapan $y(L) = 0$ dan $y''(L) = 0$; eliminasi $c_4$ karena $\sinh(\mu L) > 0$; kesimpulan $\sin(\mu L) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpuan sendi-sendi memaksa lendutan $y = 0$ dan momen lentur $M = EI y'' = 0$ di kedua ujung balok.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda_n = \left(\frac{n\pi}{L}\right)^4$, $y_n(x) = \sin\left(\frac{n\pi x}{L}\right)$, dan frekuensi alami $\omega_n = \left(\frac{n\pi}{L}\right)^2\sqrt{\frac{EI}{\rho A}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan dawai ($\omega_n \propto n$), frekuensi nada atas balok sendi-sendi melonjak kuadratik ($\omega_n \propto n^2$: $1, 4, 9, 16, \dots$)! Latihan: hitung perbandingan $\omega_2 / \omega_1$ pada balok sendi-sendi versus dawai terentang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas beban tekan Euler (yang menggunakan $y^{(4)} + \lambda y'' = 0$).</p>
  <h4>Keterkaitan</h4><p>Menyambung kasus Dirichlet Bab 2.A dengan model balok Bab 18 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai eigen sebagai $(n\pi/L)^2$ karena terbiasa dengan persamaan orde dua.</p>
  </details>
  <details>
  <summary><h3>C. Balok Kantilever (Jepit-Bebas)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan karakteristik transendental $\cos(\mu L)\cosh(\mu L) = -1$ untuk balok terjepit satu ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk determinan $2 \times 2$ syarat batas bebas di $x = L$ untuk menurunkan persamaan frekuensi balok kantilever.</p>
  <h4>Poin bahasan</h4><p>Syarat $y(0) = y'(0) = 0$ mengeliminasi $c_3 = -c_1, c_4 = -c_2$; syarat $y''(L) = y'''(L) = 0$; penyederhanaan determinan menjadi $\cos(\mu L)\cosh(\mu L) + 1 = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ujung bebas balok memenuhi momen lentur nol ($y''(L) = 0$) dan gaya geser nol ($y'''(L) = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan karakteristik: $\cos(\mu L)\cosh(\mu L) = -1$. Akar pertama: $\mu_1 L \approx 1{,}8751$, $\mu_2 L \approx 4{,}6941$, $\mu_3 L \approx 7{,}8548$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n$ besar, $\cosh(\mu_n L) \to \infty$, sehingga $\cos(\mu_n L) \to 0$ dan $\mu_n L \approx (n - \frac{1}{2})\pi$. Latihan: cek akurasi taksiran $\frac{5}{2}\pi = 7{,}8540$ terhadap akar ketiga $7{,}8548$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik akar presisi tinggi berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus mode getar balok kantilever untuk kajian kasus Bab 18 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat ujung bebas sebagai $y'(L) = 0$ padahal itu adalah syarat ujung geser tanpa rotasi, bukan ujung bebas.</p>
  </details>
  <details>
  <summary><h3>D. Balok Jepit-Jepit (Clamped-Clamped)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan karakteristik $\cos(\mu L)\cosh(\mu L) = 1$ dan membandingkan kekakuannya dengan balok sendi-sendi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan frekuensi balok jepit-jepit dan membandingkan akar pertamanya dengan balok kantilever serta sendi-sendi.</p>
  <h4>Poin bahasan</h4><p>Syarat $y(0)=y'(0)=0$ dan $y(L)=y'(L)=0$; reduksi ke determinan $2 \times 2$; persamaan $\cos(\mu L)\cosh(\mu L) = 1$; akar pertama $\mu_1 L \approx 4{,}7300$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpuan jepit memaksa lendutan $y = 0$ dan kemiringan $y' = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan karakteristik: $\cos(\mu L)\cosh(\mu L) = 1$, dengan asimtotik $\mu_n L \approx (n + \frac{1}{2})\pi$ untuk $n$ besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai eigen pertama jepit-jepit ($\mu_1 L \approx 4{,}7300$) jauh lebih tinggi dibanding sendi-sendi ($\pi \approx 3{,}1416$) dan kantilever ($1{,}8751$), menunjukkan frekuensi dasar yang lebih tinggi akibat kekakuan tumpuan. Latihan: hitung rasio frekuensi dasar $\omega_{1,\text{jepit}} / \omega_{1,\text{sendi}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas balok dengan tumpuan pegas elastis di ujung.</p>
  <h4>Keterkaitan</h4><p>Menyambung subbab C dan menjadi bahan pembandingan pada Bab 18 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $+1$ (jepit-jepit) dengan $-1$ (kantilever) pada persamaan $\cos(\mu L)\cosh(\mu L) = \pm 1$.</p>
  </details>
  <details>
  <summary><h3>E. Ortogonalitas dan Bentuk Fungsi Eigen Balok</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan bentuk eksplisit fungsi eigen $y_n(x)$ balok kantilever dan membuktikan sifat ortogonalitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi ortogonalitas $\int_0^L y_m(x) y_n(x)\,dx = 0$ ($m \neq n$) bagi seluruh mode balok standar tanpa perlu menghitung integral panjang.</p>
  <h4>Poin bahasan</h4><p>Penggunaan identitas Lagrange orde empat (subbab A); penulisan fungsi eigen kantilever dengan rasio $\sigma_n = \frac{\cos(\mu_n L) + \cosh(\mu_n L)}{\sin(\mu_n L) + \sinh(\mu_n L)}$; perluasan simpangan awal balok.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk mode balok kantilever ke-$n$ adalah $y_n(x) = [\cosh(\mu_n x) - \cos(\mu_n x)] - \sigma_n [\sinh(\mu_n x) - \sin(\mu_n x)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena operator $y^{(4)}$ self-adjoint terhadap syarat kantilever, $(\mu_m^4 - \mu_n^4)\int_0^L y_m(x) y_n(x)\,dx = 0 \implies \langle y_m, y_n \rangle = 0$ untuk $m \neq n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x = 0$, $y_n(0) = (1-1) - 0 = 0$ dan $y_n'(0) = 0$. Saat $n$ besar, $\sigma_n \to 1$ dengan cepat. Latihan: periksa apakah mode pertama kantilever memiliki titik simpul (node) di dalam $(0, L)$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi analitis norma kuadrat $\int_0^L y_n^2\,dx$ bernilai tepat $L$ untuk normalisasi khusus tersebut (pembuktian penuh pada referensi mekanika getaran).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan seluruh perangkat untuk kajian kasus perluasan eigen balok di Bab 18 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung $\int_0^L y_m y_n\,dx = 0$ dengan memperluas $16$ suku trigonometri-hiperbolik alih-alih memakai identitas Lagrange.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tafsiran Fisis Fungsi Eigen dan Mode Normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep aljabar nilai eigen dan fungsi eigen ke fenomena fisis nyata: nada dasar dan harmonik dawai, titik simpul (node), profil peluruhan suhu, serta resonansi spasial.</p>
  <details>
  <summary><h3>A. Mode Dasar dan Harmonik pada Dawai Bergetar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan $\lambda_n = (n\pi/L)^2$ dengan frekuensi sudut $\omega_n = n\pi c / L$ dan pola gelombang berdiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisis indeks $n$ sebagai nomor harmonik, mode dasar ($n=1$), dan rasio frekuensi nada atas dawai terentang.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rambat gelombang $c = \sqrt{T/\rho}$; frekuensi sudut $\omega_n = c\sqrt{\lambda_n} = n\pi c/L$; frekuensi siklik $f_n = n c / (2L)$ (Hz); superposisi timbre bunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal getaran adalah pola gerak sinkron ketika seluruh titik dawai berosilasi dengan frekuensi tunggal $\omega_n$ berbentuk $y_n(x)\cos(\omega_n t - \phi_n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_1 = \frac{1}{2L}\sqrt{\frac{T}{\rho}}$ (nada dasar) dan $f_n = n f_1$ (harmonik ke-$n$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dawai gitar panjang $L = 0{,}65\,\text{m}$ dengan tegangan $T = 70\,\text{N}$ dan kerapatan $\rho = 0{,}001\,\text{kg/m}$ memiliki $c \approx 264{,}6\,\text{m/s}$ dan nada dasar $f_1 \approx 203{,}5\,\text{Hz}$. Harmonik kedua berbunyi di $407\,\text{Hz}$ (satu oktaf di atasnya). Latihan: hitung tegangan baru agar $f_1$ naik tepat menjadi $220\,\text{Hz}$ (nada A3).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan dawai fleksibel ideal tanpa kekakuan lentur dan redaman udara.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil Bab 2.A menuju soal cerita getaran dawai Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan frekuensi sudut $\omega_n$ (rad/s) dengan frekuensi siklik $f_n$ (Hz) tanpa membagi $2\pi$.</p>
  </details>
  <details>
  <summary><h3>B. Titik Simpul (Node) dan Perut Gelombang (Antinode)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lokasi titik diam $y_n(x) = 0$ di dalam $(0, L)$ beserta kaitan jumlah titik nol dengan nomor mode $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koordinat seluruh titik simpul dan perut gelombang untuk fungsi eigen Dirichlet, Neumann, dan campuran.</p>
  <h4>Poin bahasan</h4><p>Pada mode ke-$n$ Dirichlet $\sin(n\pi x/L)$: tepat $n-1$ simpul interior di $x_k = kL/n$ ($k=1,\dots,n-1$); pada mode ke-$n$ Neumann $\cos(n\pi x/L)$: tepat $n$ simpul interior di $x_k = (2k-1)L/(2n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul (node) adalah titik di dalam $(0, L)$ tempat fungsi eigen bernilai nol sehingga amplitudo getaran selalu nol sepanjang waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat umum osilasi Sturm: mode eigen ke-$n$ (dengan indeks mulai $n=1$) pada syarat batas terpisah selalu memiliki tepat $n-1$ simpul interior.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode ke-$3$ dawai Dirichlet ($\sin(3\pi x/L)$), terdapat $2$ simpul interior di $x = L/3$ dan $x = 2L/3$. Jika jari disentuh ringan di $x = L/3$, mode ke-$1$ dan ke-$2$ teredam sementara mode ke-$3$ tetap bergetar (teknik harmonik gitar). Latihan: tentukan posisi semua simpul dan perut pada mode ke-$4$ balok sendi-sendi.</p>
  <h4>Batas Cakupan</h4><p>Teorema osilasi umum untuk operator berkoefisien variabel dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung perilaku geometris fungsi eigen dengan aplikasi eksperimen akustik [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menghitung titik ujung $x = 0$ dan $x = L$ sebagai simpul interior saat memakai rumus $n - 1$.</p>
  </details>
  <details>
  <summary><h3>C. Tafsiran Laju Peluruhan Mode pada Difusi Panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa komponen frekuensi tinggi $n$ besar padam jauh lebih cepat secara eksponensial daripada mode dasar $n = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu peluruhan $\tau_n = 1/(k \lambda_n)$ untuk setiap mode panas dan menilai dominasi mode pertama.</p>
  <h4>Poin bahasan</h4><p>Faktor waktu $e^{-k\lambda_n t} = e^{-k(n\pi/L)^2 t}$; rasio waktu peluruhan $\tau_1 / \tau_n = n^2$; penghalusan profil suhu awal tajam oleh difusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu peluruhan mode ke-$n$ adalah $\tau_n = \frac{1}{k\lambda_n}$ (detik), yakni waktu agar amplitudo mode ke-$n$ turun menjadi $e^{-1} \approx 36{,}8\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $L$ tetap, $\frac{\text{amplitudo mode } n}{\text{amplitudo mode } 1} \propto e^{-k\pi^2(n^2-1)t/L^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang Dirichlet, mode ke-$3$ ($\lambda_3 = 9\lambda_1$) meluruh $9$ kali lebih cepat dibandingkan mode dasar ($n=1$). Saat $t = \tau_1$, mode ke-$1$ masih tersisa $36{,}8\%$, sedangkan mode ke-$3$ tinggal $e^{-9} \approx 0{,}012\%$. Latihan: bandingkan waktu peluruhan mode pertama pada batang Dirichlet ($L$) dan batang Neumann ($L$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada difusi linier dengan difusivitas termal $k$ konstan.</p>
  <h4>Keterkaitan</h4><p>Memberikan landasan fisis mengapa pemotongan suku awal di Bab 17 sangat akurat untuk $t > 0$ [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap mode ke-$n$ pada difusi panas meluruh sebanding $n$ bukan $n^2$.</p>
  </details>
  <details>
  <summary><h3>D. Energi Tiap Mode dan Prinsip Superposisi Spektral</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan identitas Parseval dengan jumlah energi kinetik dan potensial sistem getar yang terdistribusi pada mode-mode normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa tidak ada pertukaran energi antar-mode normal dalam sistem linier tak teredam.</p>
  <h4>Poin bahasan</h4><p>Energi total $E = \sum_{n=1}^\infty E_n$; peran koefisien $c_n$ dalam menentukan spektrum amplitudo; penekanan mode yang simpulnya berada tepat di titik petikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum energi modal adalah barisan $\{E_n\}$ yang menyatakan sumbangan energi setiap frekuensi alami pada gerak total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dawai terpetik diam di awal ($u_t(x,0)=0$): $E_n = \frac{T}{4L}(n\pi)^2 c_n^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dawai dipetik tepat di tengah ($x = L/2$), seluruh mode genap $n = 2, 4, 6, \dots$ memiliki simpul di $L/2$ sehingga koefisien $c_{2k} = 0$ dan energi mode genapnya tepat nol. Latihan: prediksi mode mana saja yang hilang jika dawai dipetik tepat di $x = L/3$.</p>
  <h4>Batas Cakupan</h4><p>Dalam sistem tak linier, terjadi kopling energi antar-mode yang tidak dicakup di sini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Parseval Bab 7.C dengan soal cerita Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira memetik dawai tepat di tengah hanya memperbesar mode ke-$1$ tanpa menghilangkan mode ke-$2$.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Nilai Eigen terhadap Panjang Domain dan Syarat Batas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek mengubah panjang $L$ atau mengubah kekakuan tumpuan terhadap spektrum $\lambda_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi secara kualitatif arah perubahan nilai eigen $\lambda_n$ ketika panjang domain diperpendek atau syarat batas diperketat.</p>
  <h4>Poin bahasan</h4><p>Penskalaan $\lambda_n \propto 1/L^2$ untuk orde dua dan $\lambda_n \propto 1/L^4$ untuk balok orde empat; pengurutan monoton $\lambda_n^{\text{Neumann}} \le \lambda_n^{\text{Robin}} \le \lambda_n^{\text{Dirichlet}}$ ($h > 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip monotonisitas domain menyatakan memperpendek interval $[a, b]$ selalu menaikkan seluruh nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(0)=0, y'(L) + h y(L) = 0$ ($h > 0$): $\left(\frac{(2n-1)\pi}{2L}\right)^2 \lt \lambda_n(h) \lt \left(\frac{n\pi}{L}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $h = 0$ batasnya menjadi Neumann di kanan ($\mu_n L = (n-\frac{1}{2})\pi$); saat $h \to \infty$ batasnya menjadi Dirichlet di kanan ($\mu_n L \to n\pi$). Latihan: urutkan nilai eigen pertama pada $[0, L]$ untuk syarat Neumann-Neumann, Dirichlet-Neumann, Robin-Dirichlet ($h > 0$), dan Dirichlet-Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Prinsip perbandingan kurva penuh memakai kuosien Rayleigh pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung spektrum Robin Bab 2.D dan balok Bab 10.D [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira memperpanjang dawai atau batang akan menaikkan frekuensi dasarnya, padahal frekuensi turun sebanding $1/L$ (dawai) atau $1/L^2$ (balok).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Ringkas Nilai Eigen, Fungsi Eigen, dan Norma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun referensi cepat terpadu yang merangkum spektrum, basis eigen, norma kuadrat, dan sifat batas untuk lima masalah orde dua standar serta tiga masalah balok orde empat.</p>
  <details>
  <summary><h3>A. Tabel Masalah Orde Dua Koefisien Konstan Standar</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan satu halaman untuk syarat Dirichlet, Neumann, campuran, dan periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan membaca dengan tepat pasangan $(\lambda_n, y_n, \|y_n\|^2)$ sesuai syarat batas yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dirichlet $[0, L]$: $\lambda_n = (n\pi/L)^2, y_n = \sin(n\pi x/L), \|y_n\|^2 = L/2$ ($n\ge 1$); Neumann $[0, L]$: tambah $\lambda_0=0, y_0=1, \|y_0\|^2 = L$; Campuran $y(0)=y'(L)=0$: $\mu_n = (2n-1)\pi/(2L), \|y_n\|^2 = L/2$; Periodik $[-L, L]$: $\lambda_0=0$ dan $\lambda_n = (n\pi/L)^2$ ($\cos, \sin$, norma $L$).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel spektral baku adalah panduan rujukan cepat sebelum memulai perhitungan koefisien perluasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat dimensi ruang eigen: terpisah selalu $1$; periodik bernilai $1$ pada $\lambda_0=0$ dan $2$ pada $\lambda_n > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk soal pada $[-2, 2]$ dengan syarat periodik, $L = 2$, sehingga $\lambda_n = (n\pi/2)^2$, $\|y_0\|^2 = 4$, dan $\|\cos(n\pi x/2)\|^2 = \|\sin(n\pi x/2)\|^2 = 2$. Latihan: sesuaikan rumus tabel untuk interval tergeser $[a, b]$ dengan $L = b - a$ dan $x \mapsto x - a$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk operator $-y'' = \lambda y$ dengan bobot $w(x) = 1$.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 2 dan Bab 4 untuk digunakan langsung pada Bab 14-16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memakai norma $L/2$ untuk syarat periodik pada $[-L, L]$ (seharusnya $L$, karena panjang intervalnya adalah $2L$).</p>
  </details>
  <details>
  <summary><h3>B. Tabel Masalah Robin dan Bentuk Akar Transendental</h3></summary>
  <p><strong>Catatan:</strong> Merangkum persamaan karakteristik, rentang akar, dan norma tertutup untuk variasi syarat batas Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bentuk baku persamaan transendental Robin tanpa menurunkan ulang dari awal pada kasus rutin.</p>
  <h4>Poin bahasan</h4><p>Kasus $y(0)=0, y'(L)+hy(L)=0$: $\tan(\mu L) = -\mu/h$, norma $\frac{1}{2}(L + \frac{h}{h^2+\mu_n^2})$; Kasus $y'(0)=0, y'(L)+hy(L)=0$: $\tan(\mu L) = h/\mu$, $y_n = \cos(\mu_n x)$, norma $\frac{1}{2}(L + \frac{h}{h^2+\mu_n^2})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter konveksi Robin $h > 0$ mewakili rasio koefisien perpindahan panas terhadap konduktivitas termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $h > 0$, seluruh nilai eigen positif dan $\mu_n L$ berada pada selang terbuka $((n-1)\pi, (n-\frac{1}{2})\pi)$ (Neumann-Robin) atau $((n-\frac{1}{2})\pi, n\pi)$ (Dirichlet-Robin).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'(0)=0, y'(1)+y(1)=0$ ($L=1, h=1$), persamaan $\tan \mu = 1/\mu$ memberi akar pertama $\mu_1 \approx 0{,}8603 \in (0, \pi/2)$ dan norma $\frac{1}{2}(1 + \frac{1}{1+0{,}740}) \approx 0{,}787$. Latihan: tentukan batas selang untuk akar kedua $\mu_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup syarat Robin tak homogen di kedua ujung secara simultan (dapat diturunkan dari determinan $2 \times 2$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.D, Bab 4.C, dan Bab 6.D [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda di ruas kanan $\tan(\mu L)$ sama untuk Dirichlet-Robin ($-\mu/h$) dan Neumann-Robin ($+h/\mu$).</p>
  </details>
  <details>
  <summary><h3>C. Tabel Masalah Eigen Berbobot Klasik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bentuk self-adjoint, fungsi bobot $w(x)$, nilai eigen, dan fungsi eigen untuk kasus Cauchy-Euler serta redaman konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan faktor bobot $w(x)$ selalu terpasang tepat saat membaca tabel masalah berkoefisien variabel.</p>
  <h4>Poin bahasan</h4><p>Cauchy-Euler $x^2 y'' + xy' + \lambda y = 0$ pada $[1, b]$ ($y(1)=y(b)=0$): $w(x) = 1/x, \lambda_n = (n\pi/\ln b)^2, y_n = \sin(n\pi \ln x/\ln b), \|y_n\|_w^2 = \frac{1}{2}\ln b$; Redaman $y'' + 2ay' + \lambda y = 0$ pada $[0, L]$: $w(x) = e^{2ax}, \lambda_n = a^2 + (n\pi/L)^2, y_n = e^{-ax}\sin(n\pi x/L), \|y_n\|_w^2 = L/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $(w(x), \|y_n\|_w^2)$ adalah syarat mutlak agar koefisien perluasan bebas dari bias skala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat rumus umum: $c_n = \frac{\int_a^b w(x) f(x) y_n(x)\,dx}{\|y_n\|_w^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Cauchy-Euler di $[1, e^2]$ ($\ln b = 2$), diperoleh $\lambda_n = (n\pi/2)^2$ dan $\|y_n\|_w^2 = 1$. Latihan: susun tabel serupa untuk $x^2 y'' + 3xy' + \lambda y = 0$ pada $[1, b]$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi eigen spesial seperti Bessel dan Legendre dirangkum pada rumpun 03 dan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh isi Bab 9 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan norma $\int_1^b y_n^2\,dx$ tanpa bobot $1/x$ pada persamaan Cauchy-Euler.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Masalah Balok Orde Empat $y^{(4)} = \mu^4 y$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tiga konfigurasi tumpuan balok utama beserta persamaan karakteristik dan tiga nilai akar pertama $\mu_n L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan frekuensi alami dan persamaan karakteristik balok sendi-sendi, kantilever, serta jepit-jepit secara instan.</p>
  <h4>Poin bahasan</h4><p>Sendi-sendi: $\sin(\mu L)=0$, $\mu_n L = n\pi$ ($3{,}1416; 6{,}2832; 9{,}4248$); Kantilever: $\cos(\mu L)\cosh(\mu L)=-1$, $\mu_n L \approx 1{,}8751; 4{,}6941; 7{,}8548$; Jepit-jepit: $\cos(\mu L)\cosh(\mu L)=1$, $\mu_n L \approx 4{,}7300; 7{,}8532; 10{,}9956$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta akar tak berdimensi $\beta_n = \mu_n L$ tidak bergantung pada material $EI$, massa $\rho A$, maupun panjang $L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi alami: $\omega_n = \frac{\beta_n^2}{L^2}\sqrt{\frac{EI}{\rho A}}$ (rad/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti tumpuan sendi-sendi menjadi jepit-jepit menaikkan frekuensi dasar sebesar $(4{,}7300 / \pi)^2 \approx 2{,}267$ kali lipat! Latihan: hitung rasio frekuensi nada kedua terhadap nada pertama pada balok kantilever.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk balok seragam ramping (Euler-Bernoulli).</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 10 untuk digunakan pada kajian kasus Bab 18 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan $\beta_n / L$ saat menghitung frekuensi alami $\omega_n$.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Konversi Interval $[a, b]$ ke $[0, L]$</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah pemakaian tabel baku saat masalah eigen tidak dimulai dari $x = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan substitusi pergeseran $s = x - a$ dengan $L = b - a$ secara konsisten untuk memperoleh nilai eigen dan fungsi eigen pada $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Turunan terhadap $s$ identik dengan turunan terhadap $x$ ($dy/ds = dy/dx$); nilai eigen $\lambda_n$ bersifat invarian terhadap pergeseran; fungsi eigen bergeser menjadi $y_n(x - a)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi translasi menyatakan bahwa menggeser interval $[0, L]$ ke $[a, a+L]$ tidak mengubah nilai eigen operator berkoefisien konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dirichlet pada $[a, b]$: $\lambda_n = \left(\frac{n\pi}{b-a}\right)^2$, $y_n(x) = \sin\left(\frac{n\pi(x-a)}{b-a}\right)$, $\|y_n\|^2 = \frac{b-a}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + \lambda y = 0$ pada $[1, 5]$ ($L = 4$) dengan $y(1)=y(5)=0$: $\lambda_n = (n\pi/4)^2$ dan $y_n(x) = \sin(\frac{n\pi(x-1)}{4})$. Latihan: periksa apakah $y_n(1)=0$ dan $y_n(5)=0$ terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Invariansi translasi berlaku untuk koefisien konstan; tidak berlaku untuk koefisien variabel seperti $x^2 y''$ tanpa mengubah bentuk koefisien.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian tabel referensi sebelum audit kesalahan umum Bab 13 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sin(n\pi x / (b-a))$ tanpa menggeser $x$ menjadi $(x - a)$, sehingga gagal memenuhi $y(a) = 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Masalah Nilai Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menginventarisasi lima kekeliruan tersering dalam menentukan nilai eigen, ortogonalitas, dan perluasan fungsi agar dapat dihindari sejak awal.</p>
  <details>
  <summary><h3>A. Melewatkan Nilai Eigen $\lambda = 0$ atau $\lambda \lt 0$</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti akibat langsung dari tidak memeriksa ketiga rezim tanda parameter $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memperbaiki jawaban masalah nilai eigen yang kehilangan mode konstan $\lambda_0 = 0$ atau nilai eigen negatif pada syarat Robin tertentu.</p>
  <h4>Poin bahasan</h4><p>Kasus klasik hilangnya $\lambda_0 = 0$ pada syarat Neumann dan periodik; kasus munculnya satu $\lambda \lt 0$ pada syarat Robin $y(0)=0, y'(L) + h y(L) = 0$ ketika $h L \lt -1$; dampak pada kelengkapan basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum lengkap adalah himpunan seluruh nilai eigen tanpa terkecuali pada garis real (dan kompleks bila tak simetris).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat $\lambda = 0$: substitusi $y = c_1 + c_2 x$ ke syarat batas. Cek cepat $\lambda \lt 0$: substitusi $y = c_1 \cosh(\mu x) + c_2 \sinh(\mu x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y(0)=0, y'(1) - 2 y(1) = 0$ ($h = -2, L = 1, hL = -2 \lt -1$), persamaan $\tanh(\mu) = \mu/2$ memiliki tepat satu akar positif $\mu_0 \approx 1{,}9150$, memberi nilai eigen negatif $\lambda_0 \approx -3{,}667$! Latihan: tunjukkan bahwa untuk $h = -1, L = 1$, yang muncul adalah $\lambda_0 = 0$ dengan $y_0 = x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah dengan bobot yang berubah tanda.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1.C dan Bab 2.D [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung berasumsi semua nilai eigen harus positif karena persamaan berbentuk $y'' + \lambda y = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Dua pada Koefisien $c_0$ dan Panjang Interval Periodik</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan aritmatika yang merusak nilai rata-rata deret perluasan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas faktor pembagi $1/L$, $2/L$, dan $1/(2L)$ pada rumus koefisien.</p>
  <h4>Poin bahasan</h4><p>Neumann $[0, L]$: $c_0 = \frac{1}{L}\int_0^L f\,dx$, $c_n = \frac{2}{L}\int_0^L f\cos\frac{n\pi x}{L}\,dx$; Periodik $[-L, L]$: $c_0 = \frac{1}{2L}\int_{-L}^L f\,dx$, $a_n, b_n = \frac{1}{L}\int_{-L}^L f\{\cos,\sin\}\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor normalisasi selalu tepat sama dengan kebalikan norma kuadrat $1 / \|y_n\|_w^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan anti-salah: jangan hafalkan angka $1/L$ atau $2/L$; selalu hitung $\int_a^b w y_n^2\,dx$ terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = 3$ di $[0, 4]$ (Neumann), jika salah memakai $2/4$, didapat $c_0 = 6$ (dua kali lebih besar dari $3$!). Memakai $1/4$ memberi $c_0 = 3$ tepat. Latihan: uji rumus pada $f(x) = 5$ di $[-3, 3]$ untuk basis periodik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh konvensi penulisan deret perluasan.</p>
  <h4>Keterkaitan</h4><p>Mengaudit kembali materi Bab 4.A dan Bab 6.E [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mencampur notasi $a_0/2 + \sum a_n \cos$ dengan $c_0 + \sum c_n \cos$ dalam satu jawaban yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Bobot $w(x)$ pada Masalah Non-Standar</h3></summary>
  <p><strong>Catatan:</strong> Dampak membuang faktor bobot $w(x)$ saat menghitung ortogonalitas, koefisien $c_n$, atau energi Parseval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh perhitungan hasil kali dalam pada masalah berkoefisien variabel selalu menyertakan $w(x)$.</p>
  <h4>Poin bahasan</h4><p>Uji kembali bentuk $(p(x)y')' + q(x)y + \lambda w(x)y = 0$; identifikasi kesalahan umum pada Cauchy-Euler ($w=1/x$) dan redaman ($w=e^{2ax}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ortogonalitas tanpa bobot ($\int y_m y_n\,dx$) tidak berlaku jika $w(x)$ bukan konstanta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran: jika $f(x) = y_1(x)$, rumus koefisien harus memberi $c_1 = 1$ dan $c_n = 0$ ($n \neq 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + 2y' + \lambda y = 0$ di $[0, \pi]$, jika lupa bobot $e^{2x}$ saat menguji ortogonalitas $e^{-x}\sin x$ dan $e^{-x}\sin 2x$, integral $\int_0^\pi e^{-2x}\sin x\sin 2x\,dx \neq 0$! Latihan: hitung ulang dengan bobot $w(x) = e^{2x}$ untuk membuktikan nilainya tepat $0$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada bobot kontinu positif $w(x) > 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9 dan tabel Bab 12.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memakai bobot $w(x)$ pada pembilang $c_n$ tetapi memakai $L/2$ tanpa bobot pada penyebutnya.</p>
  </details>
  <details>
  <summary><h3>D. Salah Memasukkan Syarat Batas ke Basis yang Tidak Cocok</h3></summary>
  <p><strong>Catatan:</strong> Bahaya menggunakan perluasan sinus pada soal yang memiliki syarat Neumann atau Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kesesuaian syarat batas yang dipenuhi fungsi basis terhadap syarat batas fisik masalah.</p>
  <h4>Poin bahasan</h4><p>Setiap fungsi eigen $y_n$ wajib memenuhi seluruh syarat batas homogen masalah; perbedaan perilaku konvergensi bila syarat batas tidak cocok.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis eigen terikat (admissible basis) adalah basis yang seluruh anggotanya memenuhi syarat batas homogen permasalahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menulis $f(x) \sim \sum c_n y_n(x)$, uji apakah $B_1[y_n] = 0$ dan $B_2[y_n] = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan basis $\sin(n\pi x/L)$ untuk memodelkan batang panas berujung terisolasi ($u_x(0)=u_x(L)=0$) melanggar syarat batas turunan nol karena $\frac{n\pi}{L}\cos(0) \neq 0$. Latihan: identifikasi basis yang tepat untuk batang bersuhu nol di $x=0$ dan terisolasi di $x=L$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode elemen hingga atau fungsi basis polinomial umum.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan pemodelan sebelum masuk ke Bab 15 dan Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret sinus selalu bisa dipakai untuk semua masalah di $[0, L]$ hanya karena konvergen di interior $(0, L)$.</p>
  </details>
  <details>
  <summary><h3>E. Menurunkan Deret Diskontinu atau Memaksa Konvergensi Seragam</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan dua larangan utama analisis konvergensi: diferensiasi suku demi suku tanpa syarat dan pengabaian fenomena Gibbs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan deret tidak boleh diturunkan langsung dan kapan batas overshoot harus dilaporkan.</p>
  <h4>Poin bahasan</h4><p>Cek syarat kontinuitas $f$ dan kecocokan nilai batas sebelum diferensiasi; deteksi lompatan pada perpanjangan periodik; pelaporan limit rata-rata di titik lompatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Divergensi formal terjadi ketika pangkat $n$ pada koefisien setelah diturunkan gagal menuju nol ($\lim_{n\to\infty} n c_n \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat minimum diferensiasi deret Dirichlet: $f(0) = f(L) = 0$ dan $f$ kontinu pada $[0, L]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 1$ di $(0, \pi)$, deret Dirichletnya $c_{2k-1} = \frac{4}{(2k-1)\pi}$. Jika diturunkan langsung, suku barunya $\frac{4}{\pi}\cos((2k-1)x)$ tidak menuju nol (divergen!). Latihan: buktikan mengapa deret Neumann untuk $f(x) = x$ di $[0, \pi]$ (dengan $c_n = O(1/n^2)$) konvergen seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvergensi dalam arti distribusi.</p>
  <h4>Keterkaitan</h4><p>Merangkum kehati-hatian Bab 8 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda $\sim$ dan menulis persamaan $f'(x) = \sum c_n y_n'(x)$ tanpa memeriksa syarat batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Masalah Nilai Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank soal bertingkat mulai dari masalah Dirichlet/Neumann sederhana hingga pergeseran interval, syarat Robin, dan masalah berbobot.</p>
  <details>
  <summary><h3>A. Latihan Dasar: Dirichlet, Neumann, dan Campuran</h3></summary>
  <p><strong>Catatan:</strong> Lima soal inti untuk memantapkan pemeriksaan tiga rezim tanda $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan secara lengkap masalah nilai eigen koefisien konstan pada interval $[0, L]$ dan $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Soal 1: $y'' + \lambda y = 0, y(0)=y(2)=0$; Soal 2: $y'(0)=y'(\pi)=0$; Soal 3: $y'(0)=y(3)=0$; Soal 4: $y(1)=y(5)=0$; Soal 5: $y'' + 4\lambda y = 0, y(0)=y(\pi)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi lengkap wajib mencantumkan bukti eliminasi $\lambda \lt 0$, pemeriksaan $\lambda = 0$, rumus $\lambda_n$, dan basis $y_n(x)$ beserta rentang indeks $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + k\lambda y = 0$ ($k > 0$), gantilah $\lambda$ dengan $k\lambda$ sehingga $\lambda_n = \frac{1}{k}\left(\frac{n\pi}{L}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Soal 3 ($y'(0)=y(3)=0$): $y = c_1 \cos(\mu x)$, syarat $y(3)=0$ memberi $\mu_n = \frac{(2n-1)\pi}{6}$, sehingga $\lambda_n = \left(\frac{(2n-1)\pi}{6}\right)^2$ dan $y_n = \cos\frac{(2n-1)\pi x}{6}$. Latihan: selesaikan Soal 5 dan verifikasi nilai $\lambda_1 = 1/4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup operator orde dua dengan bobot konstan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan tabel Bab 12.A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $\lambda_n$ dengan $k = 4$ pada Soal 5.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Syarat Batas Periodik dan Anti-Periodik</h3></summary>
  <p><strong>Catatan:</strong> Soal perbandingan spektrum periodik ($y(-L)=y(L)$) dan anti-periodik ($y(-L)=-y(L)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai eigen dan seluruh fungsi eigen bebas linier pada masalah periodik serta anti-periodik.</p>
  <h4>Poin bahasan</h4><p>Soal $y'' + \lambda y = 0, y(-1)=y(1), y'(-1)=y'(1)$; soal anti-periodik $y(0) = -y(\pi), y'(0) = -y'(\pi)$; uji ortogonalitas pasangan eigen bermultiplisitas dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat anti-periodik memaksa nilai dan turunan di ujung berbalik tanda: $y(a) = -y(b), y'(a) = -y'(b)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk anti-periodik pada $[0, \pi]$: $\lambda_n = (n - \frac{1}{2})^2$ ($n = 1, 2, 3, \dots$) dengan dua fungsi eigen bebas linier $\cos((n-\frac{1}{2})x)$ dan $\sin((n-\frac{1}{2})x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada anti-periodik $[0, \pi]$, periksa $\lambda_0 = 0$: $y(0) = -y(\pi) \implies c_1 = -c_1 - c_2\pi$ dan $y'(0)=-y'(\pi) \implies c_2 = -c_2 \implies c_2 = 0, c_1 = 0$ (tidak ada nilai eigen nol!). Latihan: buktikan bahwa $\cos(x/2)$ dan $\sin(x/2)$ ortogonal pada $[0, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada interval simetris atau $[0, L]$ berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 2.E dan Gram-Schmidt Bab 3.E [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\lambda_0 = 0$ ke dalam spektrum masalah anti-periodik.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Syarat Batas Robin dan Analisis Grafis</h3></summary>
  <p><strong>Catatan:</strong> Soal penurunan persamaan karakteristik transendental dan penentuan selang akar $\mu_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan akar $\tan(\mu L)$, menentukan ada tidaknya $\lambda \le 0$, dan mengurung tiga akar positif pertama.</p>
  <h4>Poin bahasan</h4><p>Kasus $y(0)=0, y'(1)+2y(1)=0$; kasus $y'(0)=0, y'(\pi)+y(\pi)=0$; kasus batas kritis $y(0)=0, y'(1) - y(1) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurungan akar (bracketing) adalah interval terbuka $(a_n, b_n)$ tempat fungsi karakteristik berubah tanda tepat sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(0)=0, y'(1)+2y(1)=0$: $\tan \mu = -\mu/2$, dengan akar pertama di $(\pi/2, \pi)$ dan akar ke-$n$ di $((n-\frac{1}{2})\pi, n\pi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y(0)=0, y'(1)-y(1)=0$ ($h=-1, L=1$), persamaan $\tan \mu = \mu$ untuk $\mu > 0$ dan $\lambda_0 = 0$ memberi $y_0 = x$ sebagai fungsi eigen pertama! Latihan: periksa apakah terdapat nilai eigen negatif pada $y'(0)=0, y'(1) + 2y(1) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut iterasi numerik Newton lebih dari satu taksiran awal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.D dan tabel Bab 12.B [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nilai eigen $\lambda_0 = 0$ saat tepat berada di ambang kritis $hL = -1$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Masalah Eigen Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah Cauchy-Euler dan persamaan berperedam ke dalam bentuk self-adjoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan ke bentuk $(p y')' + q y + \lambda w y = 0$, menemukan spektrum, dan memeriksa ortogonalitas berbobot.</p>
  <h4>Poin bahasan</h4><p>Soal $x^2 y'' + x y' + \lambda y = 0$ ($y(1)=y(e^2)=0$); soal $y'' - 4y' + \lambda y = 0$ ($y(0)=y(\pi)=0$); verifikasi $\int w y_1 y_2\,dx = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jawaban wajib menuliskan secara eksplisit $p(x)$, $q(x)$, dan $w(x)$ beserta domain berlakunya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $y'' - 4y' + \lambda y = 0$: $w(x) = e^{-4x}$, $\lambda_n = 4 + n^2$, dan $y_n(x) = e^{2x}\sin(nx)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji substitusi $y_1 = e^{2x}\sin x$ ke $y'' - 4y' + 5y$: $y_1' = e^{2x}(2\sin x + \cos x)$, $y_1'' = e^{2x}(3\sin x + 4\cos x)$. Jumlahnya $e^{2x}((3-8+5)\sin x + (4-4)\cos x) = 0$, tepat! Latihan: hitung norma berbobot $\|y_n\|_w^2$ untuk soal tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan singular di $x = 0$ (Bessel/Legendre).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9 dan tabel Bab 12.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Tanda salah pada eksponensial bobot $e^{+4x}$ alih-alih $e^{-4x}$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Konseptual dan Pembuktian Singkat</h3></summary>
  <p><strong>Catatan:</strong> Soal pembuktian kecil menggunakan identitas Lagrange dan integrasi parsial untuk menguji pemahaman teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kepositifan nilai eigen, ortogonalitas, atau ketiadaan nilai eigen negatif secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Bukti $\lambda > 0$ pada syarat Dirichlet $-(p y')' + q y = \lambda w y$ jika $p > 0, q \ge 0, w > 0$; bukti $\lambda \ge 0$ pada Neumann; contoh tandingan bila $q(x) \lt 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuosien Rayleigh (bentuk integral) adalah $R[y] = \frac{\int_a^b (p(y')^2 + q y^2)\,dx}{\int_a^b w y^2\,dx}$ ketika suku batas lenyap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\int_a^b y(-(p y')' + q y)\,dx = \lambda \int_a^b w y^2\,dx$, integrasi parsial memberi $\lambda = \frac{-[p y y']_a^b + \int_a^b (p(y')^2 + q y^2)\,dx}{\int_a^b w y^2\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada syarat Dirichlet ($y(a)=y(b)=0$) dengan $p>0, q \ge 0$, suku batas lenyap dan pembilang $\int (p(y')^2 + q y^2)\,dx > 0$ karena $y$ tak konstan nol, sehingga $\lambda > 0$. Latihan: beri contoh nilai $q$ negatif konstan yang menghasilkan $\lambda_1 \lt 0$ pada $y'' + (\lambda - q)y = 0, y(0)=y(\pi)=0$.</p>
  <h4>Batas Cakupan</h4><p>Teorema variational penuh kuosien Rayleigh berada pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyintesis bukti Bab 3.C-D menuju teori umum Buku 30 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku batas $-[p y y']_a^b$ saat menerapkan kuosien Rayleigh pada syarat batas Robin negatif ($h \lt 0$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Perluasan Fungsi Eigen dan Parseval</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan latihan pada penghitungan koefisien $c_n$, penulisan deret, pengujian nilai limit di titik lompatan, dan evaluasi jumlah deret memakai identitas Parseval.</p>
  <details>
  <summary><h3>A. Latihan Perluasan Fungsi Polinomial pada Basis Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien sinus untuk fungsi linear dan kuadrat serta memeriksa laju peluruhan $c_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perluasan Dirichlet lengkap untuk $f(x) = x, x^2, x(L-x)$ dan mengaitkan laju peluruhan dengan syarat batas.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $c_n$ memakai integrasi tabular; verifikasi simetri $x(L-x)$ ($c_{2k} = 0$); perbandingan peluruhan $O(1/n)$ vs $O(1/n^3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju peluruhan koefisien mencerminkan kehalusan fungsi setelah diperpanjang secara ganjil periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = x(L-x)$ pada $[0, L]$: $c_{2k-1} = \frac{8L^2}{(2k-1)^3\pi^3}$ dan $c_{2k} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = 1$, $x(1-x) = \frac{8}{\pi^3}\sum_{k=1}^\infty \frac{\sin((2k-1)\pi x)}{(2k-1)^3}$. Evaluasi di $x = 1/2$ memberi $\frac{1}{4} = \frac{8}{\pi^3}(1 - \frac{1}{27} + \frac{1}{125} - \dots)$, sehingga $\sum_{k=1}^\infty \frac{(-1)^{k-1}}{(2k-1)^3} = \frac{\pi^3}{32}$. Latihan: hitung $c_n$ untuk $f(x) = L - x$ pada $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fungsi polinomial di atas derajat tiga (langkahnya identik namun panjang).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.A dan Bab 6.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku $n$ genap pada perluasan $x(L-x)$ atau salah tanda pada $(-1)^k$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Perluasan pada Basis Neumann dan Campuran</h3></summary>
  <p><strong>Catatan:</strong> Soal perluasan kosinus (lengkap dengan $c_0$) dan basis setengah gelombang ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perluasan $f(x) = x$ pada basis Neumann $[0, L]$ serta $f(x) = 1$ pada basis campuran $y(0)=0, y'(L)=0$.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $c_0 = L/2$ dan $c_n$ untuk $f(x)=x$ (Neumann); perhitungan $c_n$ untuk $f(x)=1$ pada $\sin((2n-1)\pi x/(2L))$; evaluasi nilai limit di $x = 0$ dan $x = L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis campuran $y_n = \sin\frac{(2n-1)\pi x}{2L}$ memenuhi norma $\|y_n\|^2 = L/2$ pada $[0, L]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 1$ pada basis campuran $[0, L]$: $c_n = \frac{2}{L}\int_0^L \sin\frac{(2n-1)\pi x}{2L}\,dx = \frac{4}{(2n-1)\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = x$ pada basis Neumann $[0, \pi]$, diperoleh $x = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{\cos((2k-1)x)}{(2k-1)^2}$. Evaluasi di $x = 0$ memberi $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum \frac{1}{(2k-1)^2}$, kembali membuktikan $\sum \frac{1}{(2k-1)^2} = \frac{\pi^2}{8}$! Latihan: perluas $f(x) = x$ pada basis campuran $y(0)=0, y'(\pi)=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan Fourier penuh di $[-L, L]$ yang memuat kedua suku $\sin$ dan $\cos$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.E dan tabel Bab 12.A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\cos\left((2n-1)\frac{\pi}{2}\right) = 0$ ketika mengevaluasi batas atas basis campuran.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Perluasan Fungsi Sepotong-Sepotong</h3></summary>
  <p><strong>Catatan:</strong> Soal fungsi pulsa segi empat dan fungsi tenda (segitiga) yang umum sebagai kondisi awal difusi dan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien perluasan fungsi piecewise dan menentukan nilai konvergensi di titik lompatan dan ujung.</p>
  <h4>Poin bahasan</h4><p>Fungsi tangga $f(x) = 0$ di $[0, 1)$, $1$ di $(1, 2]$; fungsi tenda simetris puncak $h$ di $L/2$; pembacaan nilai rata-rata batas kiri-kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontinuitas fungsi tenda membuat koefisiennya meluruh $O(1/n^2)$, jauh lebih cepat dari fungsi tangga $O(1/n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi tenda setinggi $h$ di $x=L/2$ pada basis Dirichlet $[0, L]$: $c_n = \frac{8h}{n^2\pi^2}\sin\left(\frac{n\pi}{2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fungsi tenda $h=1$, suku-suku pertamanya adalah $c_1 = 8/\pi^2, c_2 = 0, c_3 = -8/(9\pi^2), c_4 = 0, c_5 = 8/(25\pi^2)$. Latihan: hitung $c_n$ untuk fungsi tangga $f(x) = 1$ pada $(L/4, 3L/4)$ dan $0$ di luarnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada maksimal dua atau tiga subinterval.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6.B dan persiapan langsung soal dawai dipetik Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai $f(1)$ (saat lompatan terjadi di $x=1$) memengaruhi integral $c_n$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Identitas Parseval untuk Jumlah Deret Numerik</h3></summary>
  <p><strong>Catatan:</strong> Memakai perluasan yang sudah diketahui untuk membuktikan rumus jumlah deret $\sum 1/n^4$ dan $\sum 1/(2k-1)^6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas Parseval guna mengevaluasi jumlah deret tak hingga berpangkat genap dengan presisi eksak.</p>
  <h4>Poin bahasan</h4><p>Penggunaan $f(x) = x(\pi - x)$ untuk memperoleh $\sum 1/(2k-1)^6 = \pi^6/960$; penggunaan $f(x) = x$ (Neumann) untuk $\sum 1/(2k-1)^4 = \pi^4/96$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan Parseval memetakan integral polinomial $\int_0^L x^{2m}\,dx$ ke jumlah deret kebalikan pangkat $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = x$ (Neumann $[0, \pi]$): $\int_0^\pi x^2\,dx = \pi c_0^2 + \frac{\pi}{2}\sum_{k=1}^\infty c_{2k-1}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi $\frac{\pi^3}{3} = \pi(\frac{\pi^2}{4}) + \frac{\pi}{2}\sum_{k=1}^\infty \frac{16}{\pi^2(2k-1)^4}$ menghasilkan $\frac{\pi^3}{12} = \frac{8}{\pi}\sum \frac{1}{(2k-1)^4}$, sehingga $\sum_{k=1}^\infty \frac{1}{(2k-1)^4} = \frac{\pi^4}{96}$! Latihan: gunakan Parseval pada $f(x) = x(\pi - x)$ (Dirichlet) untuk membuktikan $\sum_{k=1}^\infty \frac{1}{(2k-1)^6} = \frac{\pi^6}{960}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan rumus tertutup untuk jumlah deret berpangkat genap ($2, 4, 6, \dots$), bukan pangkat ganjil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Parseval Bab 7.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku mode nol $\pi c_0^2$ pada sisi kanan identitas Parseval untuk basis Neumann.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Perluasan Berbobot Cauchy-Euler dan Redaman</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien perluasan dengan faktor bobot $w(x) = 1/x$ dan $w(x) = e^{2ax}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penggunaan bobot $w(x)$ secara akurat dalam perhitungan koefisien $c_n$ dan pemeriksaan energi Parseval berbobot.</p>
  <h4>Poin bahasan</h4><p>Perluasan $f(x) = 1$ pada basis $\sin(n\pi \ln x)$ di $[1, e]$ ($w = 1/x$); perluasan $f(x) = e^{-x}$ pada basis $e^{-x}\sin(nx)$ di $[0, \pi]$ ($w = e^{2x}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi $t = \ln x$ menyederhanakan perhitungan integral perluasan Cauchy-Euler menjadi integral trigonometrik standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 1$ pada $[1, e]$ dengan $y_n = \sin(n\pi \ln x)$: $c_n = 2\int_1^e \frac{1}{x}\sin(n\pi \ln x)\,dx = 2\int_0^1 \sin(n\pi t)\,dt = \frac{2(1 - (-1)^n)}{n\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh kedua ($f(x) = e^{-x}$, $w = e^{2x}$, $y_n = e^{-x}\sin(nx)$): $c_n = \frac{2}{\pi}\int_0^\pi e^{2x} e^{-x} e^{-x}\sin(nx)\,dx = \frac{2}{\pi}\int_0^\pi \sin(nx)\,dx = \frac{2(1-(-1)^n)}{n\pi}$. Latihan: verifikasi energi Parseval berbobot untuk $f(x) = e^{-x}$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada contoh bobot yang dapat direduksi ke integral elementer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9.D secara langsung [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $1/x$ atau $e^{2x}$ saat mengevaluasi integral koefisien $c_n$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita Getaran Dawai Berujung Tetap dan Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan persoalan getaran dawai nyata dari pemetikan, pukulan kecepatan awal, hingga analisis nada yang hilang dan energi mode.</p>
  <details>
  <summary><h3>A. Dawai yang Dipetik dari Tengah ($x = L/2$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan simpangan awal segitiga simetris setinggi $h$ dengan kecepatan awal nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi deret gelombang $u(x, t)$ untuk dawai yang dipetik tepat di tengah dan mengidentifikasi harmonik yang muncul.</p>
  <h4>Poin bahasan</h4><p>Persamaan gelombang $u_{tt} = c^2 u_{xx}$; syarat batas $u(0,t)=u(L,t)=0$; syarat awal $u(x,0) = f(x)$ (tenda) dan $u_t(x,0) = 0$; hilangnya seluruh harmonik genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Dawai terpetik diam (plucked string) memiliki energi potensial awal tanpa energi kinetik awal ($u_t(x,0)=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$u(x, t) = \frac{8h}{\pi^2}\sum_{k=1}^\infty \frac{(-1)^{k-1}}{(2k-1)^2}\sin\left(\frac{(2k-1)\pi x}{L}\right)\cos\left(\frac{(2k-1)\pi c t}{L}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t = 0$, deret tepat mereproduksi profil segitiga setinggi $h$ di $x = L/2$. Mode pertama menyumbang $98{,}55\%$ dari energi total getaran (cocok dengan Bab 7.D). Latihan: hitung posisi titik tengah $u(L/2, t)$ saat $t = L/(2c)$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan redaman udara dan kekakuan lentur dawai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan koefisien fungsi tenda Bab 15.C dan tafsiran fisis Bab 11 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor $\sin(n\pi c t/L)$ alih-alih $\cos(n\pi c t/L)$ padahal kecepatan awal $u_t(x,0) = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Dawai yang Dipetik Asimetris di $x = d$</h3></summary>
  <p><strong>Catatan:</strong> Menyelidiki pengaruh lokasi pemetikan $d$ terhadap timbre (spektrum amplitudo) dan mode yang lenyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan koefisien $c_n$ untuk titik petik sembarang $d \in (0, L)$ dan menentukan harmonik mana yang hilang.</p>
  <h4>Poin bahasan</h4><p>Fungsi tenda asimetris puncak $h$ di $x = d$; evaluasi $c_n = \frac{2h L^2}{n^2\pi^2 d(L-d)}\sin\left(\frac{n\pi d}{L}\right)$; syarat mode hilang $\sin(n\pi d/L) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi petik relatif adalah rasio $\alpha = d/L \in (0, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Harmonik ke-$n$ tepat bernilai nol bila dan hanya bila $n \alpha \in \mathbb{Z}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada piano klasik, palu memukul sekitar $d = L/7$ (atau $L/8$) untuk meredam harmonik ke-$7$ yang terdengar disonan. Jika dipetik di $d = L/3$, maka mode $n = 3, 6, 9, \dots$ lenyap. Latihan: hitung rasio amplitudo $|c_2/c_1|$ ketika $d = L/4$.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap titik petik berupa sudut tajam ideal; jari atau plektrum nyata memiliki lebar berhingga.</p>
  <h4>Keterkaitan</h4><p>Memperluas subbab A dengan analisis spektral Bab 11.D [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira mode ke-$1$ juga bisa hilang karena lokasi pemetikan di dalam $(0, L)$, padahal $\sin(\pi d/L) > 0$ untuk seluruh $d \in (0, L)$.</p>
  </details>
  <details>
  <summary><h3>C. Dawai yang Dipukul (Kecepatan Awal $u_t(x,0) = g(x)$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dawai yang awalnya lurus diam ($u(x,0)=0$) lalu diberi distribusi kecepatan awal $g(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan koefisien $b_n$ pada suku $\sin(n\pi x/L)\sin(n\pi c t/L)$ dan memahami peluruhan $O(1/n^2)$ dari integrasi waktu.</p>
  <h4>Poin bahasan</h4><p>Turunan terhadap $t$: $u_t(x,0) = \sum b_n \frac{n\pi c}{L}\sin\frac{n\pi x}{L} = g(x)$; pembagian oleh frekuensi sudut $\omega_n = n\pi c/L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dawai terpukul (struck string) menyimpan energi awal sepenuhnya dalam bentuk energi kinetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>$b_n = \frac{2}{n\pi c}\int_0^L g(x)\sin\left(\frac{n\pi x}{L}\right)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan awal seragam $g(x) = v_0$ pada $(0, L)$, maka $b_{2k-1} = \frac{4L v_0}{(2k-1)^2\pi^2 c}$ (meluruh $O(1/n^2)$). Latihan: tentukan simpangan maksimum di tengah dawai untuk mode pertama.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan awal harus berenergi hingga ($g \in L^2(0, L)$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus $u_t(x,0)=0$ pada subbab A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil integral $\frac{2}{L}\int g(x)\sin\frac{n\pi x}{L}\,dx$ dengan $\omega_n = \frac{n\pi c}{L}$.</p>
  </details>
  <details>
  <summary><h3>D. Dawai dengan Satu Ujung Bebas (Syarat Campuran)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan basis setengah gelombang ganjil $\sin((2n-1)\pi x/(2L))$ pada getaran dawai yang ujung kanannya bebas bergerak vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi deret getaran dan perbandingan frekuensi nada atas untuk syarat $u(0,t)=0, u_x(L,t)=0$.</p>
  <h4>Poin bahasan</h4><p>Nilai eigen $\lambda_n = ((2n-1)\pi/(2L))^2$; frekuensi $f_n = (2n-1)f_1$ (hanya harmonik ganjil: $1, 3, 5, \dots$); analogi pipa organa tertutup satu ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Ujung bebas ideal memiliki gaya geser vertikal nol, yang secara matematis dinyatakan sebagai $u_x(L, t) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u(x, t) = \sum_{n=1}^\infty c_n \sin\left(\frac{(2n-1)\pi x}{2L}\right)\cos\left(\frac{(2n-1)\pi c t}{2L}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = 1\,\text{m}$ dan $c = 100\,\text{m/s}$, nada dasar ujung bebas-tetap adalah $f_1 = c/(4L) = 25\,\text{Hz}$, setengah dari nada dasar ujung tetap-tetap ($50\,\text{Hz}$). Nada berikutnya adalah $75\,\text{Hz}, 125\,\text{Hz}$. Latihan: hitung $c_n$ untuk simpangan awal $u(x,0) = x$.</p>
  <h4>Batas Cakupan</h4><p>Pada praktiknya, ujung bebas dawai sulit diwujudkan sempurna tanpa beban cincin; analogi akustik lebih tepat pada kolom udara.</p>
  <h4>Keterkaitan</h4><p>Menerapkan basis campuran Bab 2.C dan Bab 15.B [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira nada kedua pada syarat ujung bebas-tetap adalah $2 f_1$ padahal bernilai $3 f_1$.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Energi Total Dawai dari Koefisien Modal</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kekekalan energi mekanik dawai menggunakan identitas Parseval pada $t = 0$ dan $t > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara analitis bahwa energi total $E(t)$ konstan sepanjang waktu dan sama dengan jumlah energi tiap mode.</p>
  <h4>Poin bahasan</h4><p>Energi $E(t) = \frac{1}{2}\int_0^L (\rho u_t^2 + T u_x^2)\,dx$; substitusi deret $u_t$ dan $u_x$; pemakaian sifat $\sin^2(\omega_n t) + \cos^2(\omega_n t) = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta energi mode ke-$n$ adalah $E_n = \frac{L\rho}{4}\omega_n^2 (c_n^2 + b_n^2) = \frac{T}{4L}(n\pi)^2 (c_n^2 + b_n^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E(t) = \sum_{n=1}^\infty E_n = E(0)$ untuk setiap $t \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dawai dipetik tengah (subbab A), $E_n = \frac{T}{4L}(n\pi)^2 \left(\frac{8h}{n^2\pi^2}\right)^2 = \frac{16 T h^2}{L \pi^2 n^2}$ ($n$ ganjil). Jumlahnya $\frac{16 T h^2}{L\pi^2}\cdot\frac{\pi^2}{8} = \frac{2 T h^2}{L}$, tepat sama dengan energi potensial segitiga awal $\frac{T}{2}\int_0^L (2h/L)^2\,dx$! Latihan: verifikasi hal yang sama untuk $d = L/3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila ada redaman viskos atau gaya paksa luar.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Parseval Bab 7.C dan energi fisis Bab 11.D [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $\frac{1}{2}$ dari norma $\int_0^L \sin^2 = L/2$ saat menjumlahkan energi kinetik dan potensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Sumbangan Suku Awal dan Galat Pemotongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara praktis menentukan berapa banyak suku $N$ yang cukup dalam perhitungan rekayasa menggunakan laju peluruhan $c_n$, Parseval, dan faktor redaman waktu.</p>
  <details>
  <summary><h3>A. Menaksir Laju Peluruhan Koefisien dari Kehalusan Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Aturan praktis pangkat $1/n^k$ berdasarkan derajat kontinuitas perpanjangan periodik fungsi $f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi orde peluruhan $|c_n| = O(1/n^k)$ tanpa menghitung integral koefisien terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Lompatan pada $f$: $O(1/n)$; $f$ kontinu tetapi lompatan pada $f'$: $O(1/n^2)$; $f, f'$ kontinu tetapi lompatan pada $f''$: $O(1/n^3)$; contoh konkret dari Bab 15.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde peluruhan aljabar $O(1/n^k)$ berarti terdapat konstanta $C > 0$ sehingga $|c_n| \le C/n^k$ untuk seluruh $n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan batas Dirichlet: $f(0) \neq 0$ atau $f(L) \neq 0 \implies$ perpanjangan ganjil melompat $\implies |c_n| = O(1/n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $[0, L]$, $f(x) = x$ (melompat di $L$) memiliki $|c_n| = O(1/n)$; $f(x) = $ tenda (kontinu, sudut tajam) memiliki $|c_n| = O(1/n^2)$; $f(x) = x(L-x)$ ($f(0)=f(L)=0$, turunan pertama kontinu di ujung ganjil) memiliki $|c_n| = O(1/n^3)$. Latihan: prediksi orde peluruhan koefisien Dirichlet untuk $f(x) = \sin^2(\pi x/L)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk fungsi kontinu sepotong-sepotong; fungsi analitik periodik meluruh lebih cepat (eksponensial).</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat perpanjangan Bab 5.D dan uji M-Weierstrass Bab 8.C [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi polinomial mulus $f(x) = x^2$ selalu memiliki koefisien Dirichlet cepat meluruh, padahal nilainya tak nol di $x = L$.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir Ekor Deret untuk Deret Berganti Tanda</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kriteria Leibniz untuk membatasi galat titik demi titik $|S - S_N| \le |a_{N+1}|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas atas galat pemotongan titik demi titik secara cepat ketika deret berbentuk berganti tanda dan monoton turun.</p>
  <h4>Poin bahasan</h4><p>Penerapan uji deret bolak-balik di titik pusat $x = L/2$ untuk fungsi simetris; perbandingan efisiensi $N$ untuk $O(1/n)$ vs $O(1/n^3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas galat Leibniz menyatakan $|\sum_{n=N+1}^\infty (-1)^n a_n| \le a_{N+1}$ bila $a_n > 0$ monoton turun menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 1$ di $x = L/2$: $|1 - S_N(L/2)| \le \frac{4}{(2N+1)\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai galat titik demi titik $\lt 0{,}01$ di $x = L/2$ pada $f(x) = 1$, dibutuhkan $2N+1 > 400/\pi \approx 127{,}3$, yakni $N = 64$ suku! Sebaliknya, pada $f(x) = x(1-x)$ ($O(1/n^3)$), hanya $N = 2$ suku sudah cukup untuk galat $\lt 0{,}002$. Latihan: hitung $N$ minimal agar galat di $x = 1/2$ untuk fungsi tenda kurang dari $0{,}005$.</p>
  <h4>Batas Cakupan</h4><p>Uji Leibniz hanya berlaku di titik $x$ tempat tanda suku benar-benar bergantian dan amplitudonya monoton turun.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 15.A-C dengan analisis ketelitian numerik praktis [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan batas Leibniz $|a_{N+1}|$ di titik $x$ sembarang tempat tanda $\sin(n\pi x/L)$ tidak bergantian teratur.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir Sisa Energi $L^2$ dengan Uji Integral</h3></summary>
  <p><strong>Catatan:</strong> Membatasi jumlah ekor $\sum_{n=N+1}^\infty c_n^2$ menggunakan integral $\int_N^\infty C^2 x^{-2k}\,dx$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh batas atas analitis untuk sisa energi kuadrat rata-rata $\|f - S_N\|^2$ sebagai fungsi dari $N$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan $|c_n| \le C/n^k$; integral $\int_N^\infty x^{-2k}\,dx = \frac{1}{(2k-1)N^{2k-1}}$; penarikan akar untuk galat norma $L^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat RMS (root-mean-square) adalah $\sqrt{\frac{1}{L}\int_0^L (f - S_N)^2\,dx} = \frac{1}{\sqrt{L}}\|f - S_N\|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $|c_n| \le C/n^k$ ($k \ge 1$), maka $\sum_{n=N+1}^\infty c_n^2 \le \frac{C^2}{(2k-1)N^{2k-1}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = x$ pada $[0, \pi]$ ($c_n = \pm 2/n$, jadi $C=2, k=1$), ekor $\sum_{n=N+1}^\infty \frac{4}{n^2} \le \frac{4}{N}$. Untuk $N = 20$, sisa energi kurang dari $\frac{\pi}{2}\cdot\frac{4}{20} \approx 0{,}314$, dibandingkan total $\|f\|^2 = \pi^3/3 \approx 10{,}335$ (sekitar $3\%$!). Latihan: cari $N$ agar sisa energi kurang dari $0{,}5\%$.</p>
  <h4>Batas Cakupan</h4><p>Batas integral bersifat konservatif (selalu lebih besar dari galat aktual).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan sisa energi eksak Parseval Bab 7.D [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai pangkat $k$ alih-alih $2k$ saat menaksir jumlah kuadrat energi $\sum c_n^2$.</p>
  </details>
  <details>
  <summary><h3>D. Dominasi Mode Pertama pada Masalah Difusi ($t > 0$)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan faktor eksponensial $e^{-k\lambda_n t}$ untuk membuktikan bahwa $1$-$2$ suku sudah akurat untuk $t$ sedang hingga besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan waktu ambang $t^*$ agar aproksimasi satu suku $u_1(x,t)$ memiliki galat relatif kurang dari $1\%$ terhadap solusi penuh.</p>
  <h4>Poin bahasan</h4><p>Perbandingan suku ke-$2$ (atau ke-$3$ bila simetris) terhadap suku ke-$1$; penarikan logaritma dari rasio $e^{-k(\lambda_2 - \lambda_1)t}$; dampak pada prediksi pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim asimtotik jangka panjang dimulai ketika kontribusi seluruh mode $n \ge 2$ dapat diabaikan dibandingkan mode dasar $n = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk galat relatif mode kedua dibanding mode pertama $\lt \varepsilon$: $t > \frac{L^2}{3 k \pi^2}\ln\left|\frac{c_2}{\varepsilon c_1}\right|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batang Dirichlet $L = 1, k = 1$ dengan $f(x) = 1$ ($c_1 = 4/\pi, c_2 = 0, c_3 = 4/(3\pi)$), rasio mode ke-$3$ terhadap ke-$1$ adalah $\frac{1}{3}e^{-8\pi^2 t}$. Untuk rasio $\lt 0{,}01$, cukup $t > \frac{1}{8\pi^2}\ln(33{,}3) \approx 0{,}0444\,\text{s}$! Latihan: hitung $t^*$ jika galat yang ditoleransi adalah $0{,}1\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada $t$ sangat dekat ke $0$ ($t \to 0^+$), saat banyak mode masih aktif.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan laju peluruhan Bab 11.C secara kuantitatif [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio $|c_2/c_1|$ ketika mode pertama memiliki koefisien jauh lebih kecil dari mode kedua.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Kapan Suku Awal Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kasus-kasus khusus yang menuntut banyak suku: pulsa sempit, lonjakan curam, dan waktu awal $t \approx 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi sinyal awal yang menyebabkan energi tersebar luas ke frekuensi tinggi sehingga pemotongan $N = 1$ atau $2$ menyesatkan.</p>
  <h4>Poin bahasan</h4><p>Pulsa kotak sangat sempit lebar $\delta \ll L$; sinyal berosilasi tinggi; dekat lompatan diskontinuitas (fenomena Gibbs); evaluasi $u_x$ atau $u_{xx}$ yang memperbesar mode tinggi sebesar faktor $n$ atau $n^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita spektral efektif adalah jumlah mode awal $N_{\text{eff}}$ yang dibutuhkan untuk menangkap $95\%$ energi sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa kotak lebar $\delta$, koefisien tetap signifikan hingga sekitar mode ke-$n \approx L/\delta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pulsa selebar $\delta = L/20$ membutuhkan sekitar $20$ hingga $40$ suku pertama agar bentuk puncaknya tidak melebar drastis. Jika yang dicari adalah gradien suhu $u_x(x, 0)$, jumlah suku yang diperlukan bahkan lebih besar lagi. Latihan: jelaskan mengapa mode ke-$1$ saja buruk untuk menaksir gaya geser sesaat pada dawai terpetik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi wavelet yang lebih hemat untuk pulsa lokal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis energi ke kajian kasus balok Bab 18 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung kemiringan $u_x$ hanya dari $N = 2$ suku pada fungsi tenda dan mengira nilainya akurat di sekitar sudut puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Perluasan Eigen pada Balok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh satu studi kasus getaran bebas balok Euler-Bernoulli seragam dari perumusan masalah nilai eigen orde empat hingga perhitungan koefisien awal dan analisis energi modal.</p>
  <details>
  <summary><h3>A. Pemodelan Getaran Balok Sendi-Sendi dan Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter fisik balok baja panjang $L$, kekakuan $EI$, massa $\rho A$, dan bentuk lendutan awal $f(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah nilai awal-batas $EI u_{xxxx} + \rho A u_{tt} = 0$ lengkap dengan syarat batas dan pemisahan variabelnya.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $u(x, t) = X(x) T(t)$; persamaan spasial $X^{(4)} = \mu^4 X$; persamaan waktu $T'' + \omega^2 T = 0$ dengan $\omega = \mu^2\sqrt{EI/(\rho A)}$; syarat awal diam $u_t(x,0) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta kecepatan lentur balok didefinisikan sebagai $a = \sqrt{EI/(\rho A)}$ ($\text{m}^2/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$u(x, t) = \sum_{n=1}^\infty c_n X_n(x)\cos(\omega_n t)$, di mana $\omega_n = a \mu_n^2$ dan $f(x) = \sum_{n=1}^\infty c_n X_n(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah balok uji sendi-sendi memiliki $L = 2\,\text{m}$ dan $a = 10\,\text{m}^2/\text{s}$. Tiga frekuensi alami pertamanya adalah $\omega_1 = 10(\pi/2)^2 \approx 24{,}67\,\text{rad/s}$, $\omega_2 \approx 98{,}70\,\text{rad/s}$, dan $\omega_3 \approx 222{,}07\,\text{rad/s}$. Latihan: hitung frekuensi siklik $f_1$ dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan redaman struktural dan deformasi geser penampang.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Bab 10.B dan tabel Bab 12.D [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis dimensi $a = \sqrt{EI/(\rho A)}$ sebagai m/s (kecepatan gelombang dawai), padahal satuannya $\text{m}^2/\text{s}$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Koefisien Perluasan Lendutan Statis Parabolik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas bentuk lendutan awal $f(x) = \frac{16 h}{L^4}(x^4 - 2Lx^3 + L^3 x)$ (lendutan beban merata balok sendi-sendi) ke basis sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien modal $c_n$ lendutan balok akibat beban merata yang dilepas tiba-tiba.</p>
  <h4>Poin bahasan</h4><p>Pengecekan syarat batas $f(0)=f(L)=0$ dan $f''(0)=f''(L)=0$; integrasi tabular berulang untuk $\int_0^L f(x)\sin(n\pi x/L)\,dx$; pemanfaatan simetri ($c_{2k} = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Lendutan statis maksimum beban merata di tengah bentang $x = L/2$ adalah $f(L/2) = h$ (cek: $\frac{16}{16}(\frac{1}{16} - \frac{2}{8} + \frac{1}{2}) = \frac{5}{16}$, maka konstanta tepat $\frac{16h}{5L^4}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = \frac{16h}{5L^4}(x^4 - 2Lx^3 + L^3 x)$: karena $f^{(4)} = \frac{384h}{5L^4}$, integrasi parsial 4 kali memberi $c_n = \frac{2}{L}\left(\frac{L}{n\pi}\right)^4\int_0^L f^{(4)}\sin\frac{n\pi x}{L}\,dx = \frac{1536 h}{5 n^5 \pi^5}$ ($n$ ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n = 1$: $c_1 = \frac{1536 h}{5\pi^5} \approx 1{,}0039 h$! Pada $n = 3$: $c_3 = \frac{c_1}{243} \approx 0{,}00413 h$. Jadi satu mode saja sudah menangkap bentuk lendutan statis balok dengan galat di bawah $0{,}4\%$! Latihan: verifikasi bahwa nilai $c_1 - c_3 + c_5$ mendekati $h$ di $x = L/2$.</p>
  <h4>Batas Cakupan</h4><p>Trik integrasi parsial 4 kali bekerja bersih hanya karena $f$ memenuhi keempat syarat batas $f=f''=0$ di ujung.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6.A-C dan laju peluruhan $O(1/n^5)$ Bab 17.A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa konstanta normalisasi lendutan tengah sehingga nilai $f(L/2)$ tidak sama dengan $h$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Perbandingan Energi Mode dan Momen Lentur</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mode tinggi yang sangat kecil dalam lendutan masih dapat muncul lebih besar pada momen lentur ($u_{xx}$) dan gaya geser ($u_{xxx}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio sumbangan mode ke-$3$ terhadap mode ke-$1$ pada lendutan $u$, momen $M = EI u_{xx}$, dan gaya geser $V = EI u_{xxx}$.</p>
  <h4>Poin bahasan</h4><p>Lendutan proporsional terhadap $c_n$; momen lentur proporsional terhadap $n^2 c_n$; gaya geser proporsional terhadap $n^3 c_n$; energi regangan lentur proporsional terhadap $n^4 c_n^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi regangan lentur balok adalah $U = \frac{EI}{2}\int_0^L (u_{xx})^2\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $c_3/c_1 = 1/243$: rasio lendutan $= 1/243$ ($0{,}41\%$); rasio momen $= 9/243 = 1/27$ ($3{,}7\%$); rasio geser $= 27/243 = 1/9$ ($11{,}1\%$); rasio energi $= 81/243^2 = 1/729$ ($0{,}14\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Walau mode ke-$3$ hanya menyumbang $0{,}14\%$ energi total dan $0{,}41\%$ lendutan, sumbangannya pada gaya geser ujung balok mencapai $11{,}1\%$! Latihan: hitung rasio sumbangan mode ke-$5$ terhadap mode ke-$1$ pada momen dan gaya geser.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada respon bebas tanpa beban luar dinamis.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringatan Bab 17.E dan aturan diferensiasi Bab 8.E [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa karena mode ke-$3$ sangat kecil pada grafik lendutan, pengaruhnya pada gaya geser ujung juga dapat diabaikan.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Mode Pertama pada Balok Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan fungsi eigen kantilever dari Bab 10.E pada profil lendutan awal ujung $f(x) = \frac{h}{2L^3}(3Lx^2 - x^3)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan proyeksi lendutan awal balok kantilever ke mode pertama $y_1(x)$ dan memeriksa ketepatan frekuensi dasarnya.</p>
  <h4>Poin bahasan</h4><p>Verifikasi syarat batas $f(0)=f'(0)=0$ dan $f''(L)=0$ (momen ujung nol); perhitungan $c_1 = \langle f, y_1 \rangle / \langle y_1, y_1 \rangle$; perbandingan frekuensi dengan balok sendi-sendi.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil lendutan ujung terbebani gaya titik statis pada kantilever adalah $f(x) = \frac{h}{2L^3}(3Lx^2 - x^3)$ dengan $f(L) = h$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode pertama kantilever ($\mu_1 L \approx 1{,}8751, \sigma_1 \approx 0{,}7341$): $c_1 = \frac{1}{L}\int_0^L f(x) y_1(x)\,dx$ (dengan norma $\int_0^L y_1^2\,dx = L$).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena bentuk lendutan statis kantilever sangat halus dan menyerupai kurva mode pertama, hampir seluruh energi awal ($> 99\%$) terkonsentrasi di mode ke-$1$, sehingga pendekatan satu derajat kebebasan $u(x,t) \approx c_1 y_1(x)\cos(\omega_1 t)$ sangat akurat. Latihan: cek bahwa $f(x)$ memenuhi $f(0)=f'(0)=f''(L)=0$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi analitis integral $c_1$ melibatkan banyak suku perkalian; nilai numerik dapat diverifikasi dengan kuadratur.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10.C dan 10.E secara nyata [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi sinus $\sin(\pi x/(2L))$ sebagai mode eigen eksak balok kantilever, padahal itu hanya fungsi uji aproksimasi Rayleigh.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Respon Balok Terhadap Gaya Paksa Periodik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana perluasan eigen memisahkan persamaan balok tak homogen menjadi deret PDB orde dua independen untuk $T_n(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $EI u_{xxxx} + \rho A u_{tt} = F(x)\cos(\Omega t)$ menjadi sistem modal terlepas $T_n'' + \omega_n^2 T_n = \frac{f_n}{\rho A}\cos(\Omega t)$.</p>
  <h4>Poin bahasan</h4><p>Perluasan distribusi gaya spasial $F(x) = \sum f_n y_n(x)$; substitusi $u(x,t) = \sum T_n(t) y_n(x)$; solusi respon tunak $T_n(t) = \frac{f_n / (\rho A)}{\omega_n^2 - \Omega^2}\cos(\Omega t)$; deteksi resonansi $\Omega = \omega_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor amplifikasi dinamis mode ke-$n$ adalah $D_n = \frac{1}{|1 - (\Omega/\omega_n)^2|}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_p(x, t) = \frac{1}{\rho A}\sum_{n=1}^\infty \frac{f_n}{\omega_n^2 - \Omega^2} y_n(x)\cos(\Omega t)$ (bila $\Omega \neq \omega_n$ untuk semua $n$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban merata $F(x) = q_0$ bergetar dengan frekuensi $\Omega$ pada balok sendi-sendi, maka $f_{2k-1} = \frac{4 q_0}{(2k-1)\pi}$. Jika $\Omega$ tepat sama dengan $\omega_1$, terjadi resonansi mode pertama yang membuat amplitudo membesar linier terhadap waktu. Latihan: tentukan nilai $\Omega$ yang memicu resonansi mode ke-$3$ pada balok uji subbab A.</p>
  <h4>Batas Cakupan</h4><p>Pada kondisi resonansi sejati tanpa redaman, model linier tidak lagi valid untuk waktu lama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 29 dengan teori resonansi dan sistem linier [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien gaya modal $f_n$ dengan massa linier $\rho A$ sebelum membagi dengan $(\omega_n^2 - \Omega^2)$.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Pelajaran Kajian Kasus Balok</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbedaan utama spektrum orde dua versus orde empat dan peran kelengkapan basis eigen dalam analisis struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku spektral, laju konvergensi, dan sensitivitas turunan tinggi antara model dawai dan balok.</p>
  <h4>Poin bahasan</h4><p>Laju pertumbuhan nilai eigen ($n^2$ vs $n^4$); frekuensi nada atas ($n$ vs $n^2$); implikasi penguatan mode tinggi saat menghitung momen lentur dan gaya geser; pentingnya ortogonalitas dari identitas Lagrange.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi spektral balok lebih cepat secara drastis untuk lendutan karena faktor $1/n^4$ pada persamaan diferensial statisnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kunci: dawai ($\lambda_n \propto n^2, f_n \propto n$) versus balok sendi-sendi ($\lambda_n \propto n^4, f_n \propto n^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban merata, koefisien lendutan balok meluruh $O(1/n^5)$, sedangkan koefisien simpangan dawai hanya $O(1/n^3)$ (dua pangkat lebih cepat!). Latihan: susun tabel ringkas perbandingan tiga sifat utama antara dawai Dirichlet dan balok sendi-sendi.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum model linier seragam satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh kajian kasus terapan sebelum daftar periksa induk Bab 19 [S1, S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan strategi pemotongan $N$ suku untuk lendutan dengan strategi pemotongan untuk gaya geser atau percepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Daftar Periksa Induk dan Jembatan ke Buku 30</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum protokol audit lengkap masalah nilai eigen dan perluasan fungsi, lalu memetakan langkah berikutnya menuju teori Sturm-Liouville umum pada Buku 30.</p>
  <details>
  <summary><h3>A. Daftar Periksa Menentukan Nilai Eigen dan Fungsi Eigen</h3></summary>
  <p><strong>Catatan:</strong> Enam langkah wajib agar tidak ada nilai eigen $\lambda \le 0$, faktor konstanta, atau akar transendental yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi setiap jawaban masalah nilai eigen secara menyeluruh sebelum dipakai pada perluasan fungsi.</p>
  <h4>Poin bahasan</h4><p>1. Pastikan persamaan dan syarat batas homogen; 2. Ubah ke bentuk self-adjoint untuk membaca $p, q, w$; 3. Periksa ketiga rezim $\lambda \lt 0, \lambda = 0, \lambda > 0$; 4. Periksa potensi multiplisitas dua (periodik); 5. Uji substitusi ke PDB dan kedua syarat batas; 6. Pastikan indeks $n$ tidak menghasilkan solusi trivial.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan spektrum tuntas menjamin tidak ada fungsi eigen yang hilang sehingga basis tetap lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat syarat khusus Robin: cek tanda $hL$ terhadap $-1$ untuk mendeteksi keberadaan $\lambda \le 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menerapkan enam poin pada $y'' + \lambda y = 0, y'(0)=y'(L)=0$ langsung menangkap $\lambda_0 = 0, y_0 = 1$ yang sering hilang. Latihan: audit salah satu soal Robin dari Bab 14.C memakai enam poin ini.</p>
  <h4>Batas Cakupan</h4><p>Merangkum disiplin kerja Buku 29; tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1, Bab 2, dan Bab 13 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan apakah syarat batas homogen atau tidak sebelum menyebut parameter $\lambda$ sebagai nilai eigen.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Perluasan Fungsi dan Uji Parseval</h3></summary>
  <p><strong>Catatan:</strong> Lima poin verifikasi untuk memastikan koefisien $c_n$, bobot $w(x)$, dan konvergensi perluasan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit hasil deret perluasan fungsi eigen menggunakan simetri, uji nilai titik ujung, dan pertidaksamaan Bessel/Parseval.</p>
  <h4>Poin bahasan</h4><p>1. Pastikan faktor bobot $w(x)$ hadir di pembilang dan penyebut; 2. Verifikasi faktor $c_0$ terpisah ($1/L$ vs $2/L$); 3. Cek koefisien nol lewat simetri; 4. Cek limit deret di titik lompatan dan ujung; 5. Uji Parseval untuk 3 suku pertama ($\sum_{n=1}^3 |c_n|^2\|y_n\|_w^2 \le \|f\|_w^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji numerik Bessel tiga suku adalah detektor cepat salah faktor $2$ atau salah tanda pangkat $L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\sum_{n=1}^3 |c_n|^2 \|y_n\|_w^2 > \|f\|_w^2$, pasti terdapat kesalahan hitung pada $c_n$ atau $\|y_n\|_w^2$!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = 1$ di $[0, \pi]$, jika salah menghitung $c_1 = 8/\pi$ (faktor 2 keliru), maka $\frac{\pi}{2}c_1^2 = 32/\pi \approx 10{,}19 > \|f\|^2 = \pi \approx 3{,}14$, langsung terdeteksi salah! Latihan: jalankan uji Bessel 3 suku pada salah satu hasil latihan Bab 15.</p>
  <h4>Batas Cakupan</h4><p>Lolos uji Bessel tidak menjamin tidak ada kesalahan tanda pada koefisien; tanda dicek lewat evaluasi di satu titik interior.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 6, Bab 7, dan Bab 8 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji Parseval padahal ia hanya butuh satu menit untuk menangkap kesalahan faktor normalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Peta Perbandingan Syarat Batas dan Mode Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan implikasi Dirichlet, Neumann, campuran, Robin, dan periodik terhadap indeks, nilai eigen nol, dan konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara instan karakteristik utama kelima tipe syarat batas orde dua.</p>
  <h4>Poin bahasan</h4><p>Dirichlet ($\lambda_n > 0$, basis sinus, perluasan ganjil); Neumann ($\lambda_0 = 0$, basis kosinus, perluasan genap); Campuran ($\lambda_n > 0$, indeks setengah ganjil); Robin ($\lambda_n$ akar transendental); Periodik ($\lambda_0 = 0$, multiplisitas $2$ untuk $n \ge 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi spektral komparatif memudahkan pemilihan model fisis yang tepat saat merumuskan PDP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan selalu urutan $\lambda_1^{\text{Neumann}} = 0 \lt \lambda_1^{\text{Campuran}} \lt \lambda_1^{\text{Dirichlet}}$ pada $[0, L]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemodelan pendinginan batang, syarat Neumann memiliki nilai eigen nol yang membuat suhu rata-rata awal kekal selamanya ($c_0$ tidak meluruh), sedangkan syarat Dirichlet meluruhkan seluruh suhu menuju nol. Latihan: jelaskan arti fisis mengapa suhu rata-rata tidak kekal pada syarat batas Robin ($h > 0$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada operator orde dua koefisien konstan pada interval terbatas.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan seluruh Bab 2, 5, 8, dan 12 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira mode konstan $y_0 = 1$ tidak relevan pada masalah konduksi panas berujung terisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Rumus Inti Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Lembar referensi rumus utama dari identitas Lagrange hingga Bessel, Parseval, dan balok Euler-Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan satu rujukan rumus terpadat yang konsisten notasi untuk dipakai pada buku-buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Identitas Lagrange; ortogonalitas $\langle y_m, y_n \rangle_w = 0$; rumus $c_n = \langle f, y_n \rangle_w / \|y_n\|_w^2$; Bessel dan Parseval; limit lompatan $\frac{1}{2}(f(x^+)+f(x^-))$; konstanta Gibbs $0{,}0895$; tabel balok $\beta_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\langle f, g \rangle_w = \int_a^b w(x)f(x)g(x)\,dx$ dipakai seragam untuk seluruh masalah reguler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parseval: $\|f\|_w^2 = \sum |c_n|^2 \|y_n\|_w^2$. Gibbs: overshoot $= 0{,}0895\,|\Delta|$. Balok: $\omega_n = (\beta_n/L)^2\sqrt{EI/(\rho A)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan lembar referensi untuk memverifikasi koefisien, norma, dan nilai limit suatu soal campuran tanpa membuka ulang banyak bab. Latihan: periksa kesesuaian notasi bobot $w(x)$ terhadap persamaan $(p y')' + q y + \lambda w y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini bukan pengganti syarat hipotesis masing-masing teorema.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus menuju Buku 30 [S1, S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus dari ringkasan tanpa memeriksa asumsi syarat batas dan kontinuitas.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 30: Teori Sturm-Liouville Umum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pertanyaan teoritis yang sengaja ditunda dari Buku 29 ke Buku 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali topik lanjutan teori Sturm-Liouville reguler dan singular yang melampaui contoh koefisien konstan Buku 29.</p>
  <h4>Poin bahasan</h4><p>Bukti umum keberadaan barisan tak hingga nilai eigen $\lambda_1 \lt \lambda_2 \lt \dots \to \infty$; sifat asimtotik $\lambda_n \sim n^2\pi^2/K^2$; teorema osilasi dan pemisahan Sturm; transformasi Liouville penuh; kasus singular (Bessel, Legendre, Hermite, Laguerre).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Sturm-Liouville reguler memiliki $p(x) > 0, w(x) > 0$ kontinu pada $[a, b]$ tertutup dan syarat batas terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi Liouville memetakan $(p y')' + q y + \lambda w y = 0$ ke bentuk normal $-u'' + Q(z)u = \lambda u$ melalui $z = \int_a^x \sqrt{w/p}\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus reguler dengan $p(x), q(x), w(x)$ umum, tidak ada rumus trigonometri tertutup, namun teorema Sturm menjamin $\lambda_n$ tetap real, sederhana, terurut naik menuju $+\infty$, dan fungsi eigen ke-$n$ memiliki tepat $n-1$ simpul interior. Latihan: hitung $K = \int_1^e \sqrt{w/p}\,dx$ pada persamaan Cauchy-Euler Bab 9.B untuk memverifikasi $\lambda_n \sim (n\pi/K)^2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi peta transisi; pembuktian lengkap menjadi isi utama Buku 30.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca langsung ke Buku 30 pada rumpun 07 Masalah Nilai Batas dan Sturm-Liouville [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh masalah Sturm-Liouville singular juga memiliki nilai eigen diskret murni tanpa spektrum kontinu.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Akhir Mandiri Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Lima soal evaluasi terpadu lintas bab untuk mengukur kesiapan melangkah ke Buku 30 dan rumpun PDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji penguasaan penuh penentuan nilai eigen, ortogonalitas berbobot, perluasan fungsi, Parseval, dan pemodelan balok/dawai.</p>
  <h4>Poin bahasan</h4><p>Soal 1: masalah Robin $y(0)=0, y'(1)+h y(1)=0$; Soal 2: masalah berbobot $x^2 y'' + x y' + \lambda y = 0$; Soal 3: perluasan fungsi tenda dan fraksi energi mode pertama; Soal 4: uji Parseval $\sum 1/n^4$; Soal 5: audit galat solusi dawai/balok.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria tuntas Buku 29 adalah ketepatan identifikasi $\lambda \le 0$, bobot $w(x)$, laju konvergensi, dan lolos uji Parseval.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa subbab A dan B untuk setiap jawaban evaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh Soal 5: seorang mahasiswa menulis $u(x,t) = \sum c_n \sin(n\pi x/L)\cos(n^2\pi^2 c t/L^2)$ untuk dawai terentang ideal. Jelaskan kesalahan eksponen frekuensi waktu dan koreksi ke bentuk benar $\cos(n\pi c t/L)$ (bentuk $n^2$ milik balok!). Latihan: selesaikan keempat soal evaluasi mandiri lainnya.</p>
  <h4>Batas Cakupan</h4><p>Bersifat evaluasi mandiri analitis tanpa rubrik skor institusi.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 29 dan membuka jalan ke Buku 30 (Sturm-Liouville) serta rumpun 08 (Pengantar PDP) [S1, S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pembuktian mengapa $\lambda \lt 0$ tidak ada saat mengerjakan Soal 1.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>[S1] Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-12). Wiley. ISBN 978-1-119-77767-0. <a href="https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150">https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150</a></li>
<li>[S2] Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. ISBN 978-1-337-63251-5. <a href="https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061">https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061</a></li>
<li>[S3] Coddington, E. A., &amp; Levinson, N. (1984). <em>Theory of Ordinary Differential Equations</em> (cetak ulang; asli 1955, McGraw-Hill). R. E. Krieger. ISBN 0-89874-755-4. <a href="https://catalog.princeton.edu/catalog/993494213506421">https://catalog.princeton.edu/catalog/993494213506421</a></li>
</ul>
