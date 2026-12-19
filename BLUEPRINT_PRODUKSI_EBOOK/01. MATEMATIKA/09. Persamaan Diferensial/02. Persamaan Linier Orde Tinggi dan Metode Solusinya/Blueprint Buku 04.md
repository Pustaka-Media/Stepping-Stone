<h1>Teori Ruang Solusi Linier: Superposisi, Kemandirian, dan Wronskian</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas struktur aljabar dan analitik ruang solusi persamaan diferensial biasa linier orde tinggi pada interval terbuka $I$, meliputi bentuk baku, teorema keberadaan dan ketunggalan, operator diferensial linier, prinsip superposisi homogen dan tak homogen, kebebasan linier fungsi, determinan Wronski, identitas Abel, himpunan dasar solusi, syarat awal orde $n$, reduksi orde, perubahan basis, pengantar struktur ruang solusi Cauchy-Euler, serta pengaruh titik singular pada domain maksimal. Dasar matriks umum dan operasi ruang vektor abstrak diserahkan ke cabang Aljabar; metode koefisien konstan mendalam, koefisien tak tentu, dan variasi parameter penuh diserahkan ke buku lanjutan pada rumpun 02; sistem persamaan linier orde satu dibahas pada rumpun 05.</p>

<p><strong>Rujukan Utama:</strong> [S1] Boyce, DiPrima, &amp; Meade (2021); [S2] Zill (2018); [S3] Coddington &amp; Levinson (1984). Daftar pustaka lengkap disajikan pada bagian akhir berkas.</p>

<details>
<summary><h2>Bab 1: Bentuk Umum dan Klasifikasi Persamaan Linier Orde Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan definisi formal persamaan diferensial biasa linier orde n, bentuk baku, serta kriteria kekontinuan koefisien pada interval terbuka I sebagai fondasi seluruh teori ruang solusi.</p>
  <details>
  <summary><h3>A. Bentuk Implisit dan Eksplisit Persamaan Linier Orde n</h3></summary>
  <p><strong>Catatan:</strong> Membedakan persamaan linier orde n dari persamaan nonlinier berdasarkan kelinearan terhadap variabel terikat beserta seluruh turunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali, menyusun, dan mengklasifikasikan persamaan diferensial biasa linier orde $n$ dari bentuk implisit ke bentuk eksplisit berkoefisien fungsi $x$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi persamaan diferensial biasa linier orde $n$; ciri kelinearan pada $y, y', \dots, y^{(n)}$; pembedaan koefisien variabel $a_k(x)$ terhadap koefisien konstan; identifikasi suku pemaksa $g(x)$; pemeriksaan derajat dan perkalian antarturunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk umum linier orde $n$: $a_n(x)y^{(n)} + a_{n-1}(x)y^{(n-1)} + \dots + a_1(x)y' + a_0(x)y = g(x)$ dengan $a_n(x) \neq 0$ pada interval $I \subseteq \mathbb{R}$. Variabel bebas adalah $x$, fungsi tak diketahui adalah $y(x) \in C^n(I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi turunan tertinggi $y^{(n)}$. 2. Pastikan setiap suku mengandung paling banyak satu faktor dari $\{y, y', \dots, y^{(n)}\}$ berpangkat satu. 3. Pastikan tidak ada fungsi transenden yang bekerja pada $y$ atau turunannya (misalnya $\sin y$ atau $e^{y'}$). 4. Pisahkan suku yang hanya memuat $x$ ke ruas kanan sebagai $g(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x^2 y''' - 3\sin(x)y' + 4y = e^x$ linier orde tiga dengan $a_3(x)=x^2, a_2(x)=0, a_1(x)=-3\sin x, a_0(x)=4, g(x)=e^x$; sedangkan $y'' + y y' = 0$ nonlinier karena suku $yy'$. Latihan: klasifikasikan (a) $(x-1)y^{(4)} + y'' = \ln x$, (b) $y''' + (y')^2 = 0$, dan (c) $y'' + \cos(x^2)y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya persamaan diferensial biasa skalar satu variabel bebas $x$ yang dibahas; persamaan diferensial parsial dan sistem vektor dibahas pada cabang terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung untuk normalisasi bentuk baku (Subbab 1B) serta teori keberadaan solusi (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien nonlinier terhadap $x$ (seperti $x^3$ atau $\sin x$) membuat persamaan menjadi nonlinier; kelinearan hanya dinilai terhadap $y$ dan turunannya.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Baku dan Normalisasi Koefisien Utama</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan persamaan dengan membagi koefisien utama $a_n(x)$ untuk menampilkan fungsi koefisien $p_k(x)$ dan suku pemaksa $f(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan linier orde $n$ ke bentuk baku dan menentukan himpunan titik tempat normalisasi sah berlaku [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembagian seluruh ruas dengan $a_n(x)$; pemetaan $p_k(x) = a_k(x)/a_n(x)$; pemetaan $f(x) = g(x)/a_n(x)$; identifikasi titik pembuat nol $a_n(x)=0$; pemilihan interval terbuka bebas pembagian nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku: $y^{(n)} + p_{n-1}(x)y^{(n-1)} + \dots + p_1(x)y' + p_0(x)y = f(x)$, dengan $p_k(x) = \frac{a_k(x)}{a_n(x)}$ untuk $k=0,\dots,n-1$ dan $f(x) = \frac{g(x)}{a_n(x)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari akar real dari $a_n(x)=0$. 2. Partisi garis bilangan real oleh akar-akar tersebut menjadi interval terbuka. 3. Pada setiap interval tanpa akar $a_n$, bagi kedua ruas dengan $a_n(x)$ untuk memperoleh $p_k(x)$ dan $f(x)$. 4. Catat domain masing-masing $p_k$ dan $f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(x^2 - 4)y'' + 2xy' - 6y = 1$ memiliki akar $a_2(x)=0$ di $x = -2$ dan $x = 2$. Bentuk baku $y'' + \frac{2x}{x^2-4}y' - \frac{6}{x^2-4}y = \frac{1}{x^2-4}$ sah pada $(-\infty, -2)$, $(-2, 2)$, atau $(2, \infty)$. Latihan: normalkan $(x^2+x)y''' - y' + 2y = x$ dan tentukan tiga interval terbukanya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan titik singular reguler dan ireguler secara mendalam diserahkan ke Bab 18 dan seri solusi deret pada rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi dari Subbab 1A dan menjadi masukan langsung bagi pengecekan syarat kekontinuan di Subbab 1D dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $a_n(x)$ tanpa menyingkirkan akar $a_n(x)=0$ dari domain solusi.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Homogen versus Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan persamaan homogen ($f(x) \equiv 0$) dari tak homogen ($f(x) \not\equiv 0$) beserta implikasinya pada struktur himpunan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan persamaan homogen dan tak homogen serta mengaitkannya dengan keberadaan solusi trivial $y(x) \equiv 0$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian suku pemaksa nol identik pada interval $I$; solusi trivial; persamaan homogen pendamping (associated homogeneous equation); perbedaan struktur ruang vektor versus ruang afin.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan disebut homogen pada $I$ jika $f(x) = 0$ untuk semua $x \in I$; disebut tak homogen jika terdapat setidaknya satu $x \in I$ dengan $f(x) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun persamaan dalam bentuk baku. 2. Pindahkan seluruh suku memuat $y$ dan turunannya ke ruas kiri. 3. Periksa apakah ruas kanan identik nol pada $I$. 4. Untuk persamaan tak homogen, bentuk persamaan homogen pendamping dengan mengganti $f(x)$ menjadi $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' - 4y' = 0$ homogen dan menerima $y \equiv 0$, sedangkan $y''' - 4y' = 8$ tak homogen dan $y \equiv 0$ bukan solusi karena $0 \neq 8$. Latihan: ubah $x y'' + y' - 2x^2 = 3y$ menjadi bentuk baku, klasifikasikan, dan tulis persamaan homogen pendampingnya.</p>
  <h4>Batas Cakupan</h4><p>Penentuan solusi khusus $y_p$ dibahas pada tataran struktur di Bab 14 dan 15; teknik pencariannya dibahas pada buku metode khusus berikutnya.</p>
  <h4>Keterkaitan</h4><p>Mendasari Bab 4 (superposisi homogen) dan Bab 14 (struktur solusi tak homogen).</p>
  <h4>Kesalahan umum</h4><p>Menyebut persamaan homogen hanya karena konstanta di ruas kanan bernilai nol ketika masih ada suku $x$ atau $\sin x$ yang tersisa di ruas kiri.</p>
  </details>
  <details>
  <summary><h3>D. Kekontinuan Koefisien dan Pemilihan Interval Solusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana diskontinuitas $p_k(x)$ atau $f(x)$ membatasi interval terbesar berlakunya solusi klasik $C^n(I)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan interval terbuka maksimum $I$ tempat seluruh $p_k$ dan $f$ kontinu dan memuat titik awal $x_0$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi kontinu pada interval terbuka; irisan domain kekontinuan $p_0, \dots, p_{n-1}, f$; pengaruh lompatan, asimtot vertikal, dan titik tak terdefinisi; pemilihan cabang interval yang memuat $x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval kekontinuan maksimal terhadap titik awal $x_0$ adalah interval terbuka terbesar $I \subseteq \mathbb{R}$ dengan $x_0 \in I$ sehingga setiap $p_k \in C(I)$ dan $f \in C(I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis persamaan dalam bentuk baku. 2. Daftar semua titik diskontinuitas dari masing-masing $p_0, \dots, p_{n-1}$ dan $f$. 3. Urutkan titik-titik tersebut sebagai $d_1 \lt d_2 \lt \dots \lt d_m$. 4. Pilih interval terbuka $(d_j, d_{j+1})$ yang memuat $x_0$ (gunakan $-\infty$ atau $+\infty$ di ujung).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + \tan(x)y' + \frac{1}{x}y = \ln(x+2)$ dengan $x_0 = 1$. Diskontinuitas: $x = \pm\frac{\pi}{2}, \dots$, $x=0$, dan syarat $x \gt -2$. Interval terbuka terbesar yang memuat $x_0=1$ adalah $(0, \frac{\pi}{2})$. Latihan: tentukan interval terbesar untuk $y''' + \frac{1}{x-3}y' + \sqrt{x+1}\,y = \sec x$ di $x_0 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Solusi lemah atau solusi distribusi untuk koefisien tak kontinu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat langsung hipotesis teorema Picard-Lindelof versi linier di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua interval terpisah melintasi titik diskontinuitas $x=0$ menjadi satu interval solusi tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Koefisien Konstan versus Koefisien Variabel</h3></summary>
  <p><strong>Catatan:</strong> Memetakan konsekuensi aljabar dan analitik saat $p_k$ konstan dibanding bergantung pada $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat struktural persamaan berkoefisien konstan dan berkoefisien variabel serta memilih strategi teori yang sesuai [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Invariansi translasi pada koefisien konstan; persamaan Cauchy-Euler sebagai kasus koefisien variabel istimewa; keterbatasan formula tertutup untuk koefisien variabel umum; pentingnya teori kualitatif Wronskian untuk kedua kelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan disebut berkoefisien konstan jika semua $a_k(x) = a_k \in \mathbb{R}$ (setelah normalisasi $p_k$ konstan), dan berkoefisien variabel jika minimal satu $p_k(x)$ bergantung non-konstan pada $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan koefisien utama bukan fungsi $x$ yang tak dapat diserap ke koefisien lain. 2. Normalisasi ke bentuk baku. 3. Periksa apakah semua turunan $p_k'(x) \equiv 0$. 4. Catat apakah teori ruang solusi umum (Bab 2 sampai 12) tetap berlaku penuh tanpa bergantung pada kekonstanan koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $2y''' - 6y'' + 4y' = 0$ berkoefisien konstan (bentuk baku $y'''-3y''+2y'=0$); sedangkan $xy'' + xy' + xy = 0$ tampak berkoefisien variabel namun pada $x \neq 0$ tereduksi menjadi $y''+y'+y=0$ berkoefisien konstan! Latihan: uji apakah $e^x y'' + 2e^x y' - 3e^x y = 0$ berkoefisien konstan setelah normalisasi.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian polinomial karakteristik untuk koefisien konstan hanya dibahas seperlunya sebagai contoh dan dibahas penuh pada buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjembatani klasifikasi Bab 1 dengan kerangka operator linier (Bab 3) dan kasus Cauchy-Euler (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menilai kekonstanan koefisien sebelum membagi habis faktor bersama fungsi $x$ yang tak nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teorema Keberadaan dan Ketunggalan untuk Masalah Nilai Awal Orde n</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan dan menerapkan teorema keberadaan dan ketunggalan global bagi persamaan linier orde n, yang menjamin tepat satu solusi pada seluruh interval kekontinuan koefisien.</p>
  <details>
  <summary><h3>A. Perumusan Masalah Nilai Awal Orde n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun $n$ syarat awal pada satu titik $x_0$ yang sama untuk persamaan orde $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan masalah nilai awal (MNA) orde $n$ secara tepat dan membedakannya dari masalah nilai batas (MNB) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pasangan persamaan baku dan vektor data awal $(y_0, y_1, \dots, y_{n-1})$; makna geometris syarat awal pada titik tunggal $x_0$; perbedaan jumlah syarat untuk orde $n$; pembedaan MNA dan MNB.</p>
  <h4>Definisi &amp; notasi</h4><p>MNA orde $n$: $L[y]=f(x)$ pada $I$ dengan $y(x_0)=y_0, y'(x_0)=y_1, \dots, y^{(n-1)}(x_0)=y_{n-1}$, di mana $x_0 \in I$ dan $y_k \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan orde persamaan $n$ sama dengan jumlah syarat yang diberikan. 2. Pastikan seluruh syarat dievaluasi di titik yang sama $x_0$. 3. Pastikan turunan tertinggi dalam syarat adalah orde $n-1$, bukan $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' - y' = x$ dengan $y(0)=1, y'(0)=-2, y''(0)=0$ adalah MNA orde tiga. Sebaliknya, $y'' + y = 0$ dengan $y(0)=0, y(\pi)=1$ adalah MNB karena titik evaluasi berbeda. Latihan: tuliskan vektor data awal untuk MNA orde empat $y^{(4)}+y=\cos x$ dengan $y(1)=0, y'(1)=3, y''(1)=-1, y'''(1)=2$.</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai batas dan teori Sturm-Liouville dibahas khusus pada rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1 dan mempersiapkan pernyataan teorema ketunggalan pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan syarat pada $y^{(n)}(x_0)$ alih-alih $y^{(n-1)}(x_0)$, atau mencampur dua titik berbeda lalu mengira teorema MNA berlaku.</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan Teorema Keberadaan dan Ketunggalan Global</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kekuatan hasil global persamaan linier dibanding hasil lokal persamaan nonlinier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat cukup dan akibat teorema keberadaan dan ketunggalan global untuk MNA linier orde $n$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Hipotesis kekontinuan $p_0, \dots, p_{n-1}, f$ pada interval terbuka $I$; kesimpulan keberadaan solusi klasik $y \in C^n(I)$; kesimpulan ketunggalan pada seluruh $I$; jaminan tidak adanya ledakan waktu hingga di dalam $I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Jika $p_0, p_1, \dots, p_{n-1}$ dan $f$ kontinu pada interval terbuka $I$ yang memuat $x_0$, maka MNA linier orde $n$ memiliki tepat satu solusi $y(x)$ yang terdefinisi di seluruh interval $I$ dan memenuhi $y \in C^n(I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah ke bentuk baku. 2. Cari domain kekontinuan bersama $I$ untuk semua $p_k$ dan $f$. 3. Verifikasi $x_0 \in I$. 4. Simpulkan keberadaan dan ketunggalan pada seluruh $I$ tanpa perlu menyelesaikan persamaan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' + e^x y'' - \frac{1}{x-5}y = \cos x$ dengan $y(0)=1, y'(0)=0, y''(0)=-1$. Diskontinuitas hanya di $x=5$, sehingga terdapat solusi unik pada $(-\infty, 5)$. Latihan: tentukan interval terbesar berlakunya teorema untuk $(t^2-9)y'' + ty' + y = \frac{1}{t+1}$ dengan $y(0)=2, y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap melalui iterasi Picard pada sistem linier orde satu diberikan ringkas di Subbab 2E dan diperluas pada rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung pembuktian dimensi ruang solusi (Bab 5) dan teorema Wronskian (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengira interval solusi hanya berlaku lokal di dekat $x_0$ seperti pada persamaan nonlinier $y' = y^2$.</p>
  </details>
  <details>
  <summary><h3>C. Implikasi Solusi Trivial untuk Data Awal Nol</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fakta fundamental bahwa satu-satunya solusi homogen dengan seluruh data awal nol adalah fungsi nol identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan ketunggalan MNA homogen berdata awal nol untuk membuktikan identitas solusi dan menguji sifat fungsi [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa $y_0(x) \equiv 0$ memenuhi $L[y_0]=0$ dan $y_0^{(k)}(x_0)=0$; penerapan ketunggalan; penyingkiran kemungkinan solusi tak nol menyinggung sumbu $x$ beserta seluruh turunannya hingga orde $n-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Akibat Ketunggalan Trivial: Jika $L[y]=0$ pada $I$ dan $y(x_0)=y'(x_0)=\dots=y^{(n-1)}(x_0)=0$ untuk suatu $x_0 \in I$, maka $y(x)=0$ untuk setiap $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan homogen dan seluruh $p_k \in C(I)$. 2. Verifikasi bahwa $y$ memenuhi $L[y]=0$. 3. Verifikasi semua nilai $y^{(k)}(x_0)=0$ untuk $k=0,\dots,n-1$. 4. Simpulkan $y \equiv 0$ pada $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y$ memenuhi $y'' + 4y = 0$ dengan $y(0)=0, y'(0)=0$, maka $y(x) \equiv 0$ di seluruh $\mathbb{R}$; tidak ada solusi osilasi lain yang juga mulai dari posisi nol dengan kecepatan nol. Latihan: buktikan bahwa jika $y_1, y_2$ sama-sama solusi $y'''+y=0$ dan $y_1^{(k)}(2)=y_2^{(k)}(2)$ untuk $k=0,1,2$, maka $y_1 \equiv y_2$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila ada koefisien $p_k$ yang tidak kontinu di $x_0$; contoh tandingan $x y' - 2y = 0$ di $x_0 = 0$ dibahas di Subbab 2D.</p>
  <h4>Keterkaitan</h4><p>Melandas pembuktian kemandirian linier dari Wronskian tak nol (Bab 8) dan dimensi ruang solusi (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $y \equiv 0$ pada persamaan orde dua hanya karena $y(x_0)=0$ tanpa memeriksa $y'(x_0)=0$.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan Ketunggalan pada Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis contoh eksplisit saat hipotesis kekontinuan koefisien gagal di titik awal $x_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendemonstrasikan mengapa hipotesis $a_n(x_0) \neq 0$ dan kekontinuan $p_k, f$ di $x_0$ bersifat esensial [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Analisis $x y' - 2y = 0$ dengan $y(0)=0$; ketakterhinggaan solusi $y(x)=cx^2$; kasus tak ada solusi sama sekali pada $x y' - 2y = 1$ dengan $y(0)=0$; interpretasi cabang kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $x_0$ disebut titik singular bila $a_n(x_0)=0$ atau salah satu dari $p_k, f$ tidak kontinu (atau tidak dapat diperluas kontinu) di $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan $x=x_0$ langsung ke bentuk implisit untuk mengecek kontradiksi awal. 2. Selesaikan persamaan pada $x \lt x_0$ dan $x \gt x_0$ secara terpisah. 3. Uji apakah limit solusi dan turunannya cocok dari kiri dan kanan di $x_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x^2 y'' - 2xy' + 2y = 0$ memiliki solusi $y_1=x$ dan $y_2=x^2$. Di $x_0=0$, kedua solusi memenuhi $y(0)=0$, bahkan $y_2(0)=y_2'(0)=0$ meski $y_2 \not\equiv 0$! Ini tidak melanggar teorema karena $p_1=-2/x$ dan $p_0=2/x^2$ singular di $x=0$. Latihan: selidiki MNA $xy'' - y' = 0$ dengan $y(0)=0, y'(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Teori klasifikasi titik singular reguler melalui metode Frobenius dibahas pada rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi Bab 9 (contoh tandingan Peano) dan Bab 18 (domain maksimal).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil $y(0)=y'(0)=0$ untuk $y=x^2$ membantah teorema ketunggalan tanpa mengecek kekontinuan koefisien di $x=0$.</p>
  </details>
  <details>
  <summary><h3>E. Garis Besar Bukti melalui Reduksi ke Sistem Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara MNA linier orde $n$ dan sistem linier orde satu berdimensi $n$ untuk mendasari bukti global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan linier orde $n$ menjadi sistem linier orde satu dan menghubungkannya dengan sifat Lipschitz global [S3].</p>
  <h4>Poin bahasan</h4><p>Variabel keadaan $u_1=y, u_2=y', \dots, u_n=y^{(n-1)}$; matriks pendamping (companion matrix) $A(x)$; kondisi Lipschitz seragam pada subinterval kompak $[a,b] \subset I$; argumen perpanjangan solusi ke seluruh $I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi: $\mathbf{u}(x) = [y, y', \dots, y^{(n-1)}]^T$ memenuhi $\mathbf{u}' = A(x)\mathbf{u} + \mathbf{b}(x)$ dengan $\mathbf{b}(x) = [0, \dots, 0, f(x)]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan $u_k = y^{(k-1)}$ untuk $k=1,\dots,n$. 2. Tulis $u_k' = u_{k+1}$ untuk $k \lt n$. 3. Tulis $u_n' = -p_0 u_1 - \dots - p_{n-1} u_n + f(x)$. 4. Karena $p_k, f$ kontinu pada tiap $[a,b] \subset I$, norma $\|A(x)\|$ terbatas sehingga iterasi Picard konvergen pada seluruh $[a,b]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y''' - 2y'' + 5y' - y = e^x$ menjadi $u_1'=u_2$, $u_2'=u_3$, $u_3'=u_1 - 5u_2 + 2u_3 + e^x$. Latihan: tuliskan matriks $A(x)$ dan vektor $\mathbf{b}(x)$ untuk $y'' + x y' + (1+x^2)y = \sin x$.</p>
  <h4>Batas Cakupan</h4><p>Bukti konvergensi penuh iterasi Picard dan lema Gronwall diserahkan ke rumpun 01 dan rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan landasan teoretis dan membuka jalan ke sudut pandang operator di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif ketika memindahkan suku $p_k(x) y^{(k)}$ ke ruas kanan pada baris terakhir matriks pendamping.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Operator Diferensial Linier dan Sifat Kelinearannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan notasi operator diferensial $L$ pada ruang fungsi $C^n(I)$ sebagai bahasa yang ringkas dan presisi untuk menganalisis superposisi serta ruang nol.</p>
  <details>
  <summary><h3>A. Definisi Operator Diferensial Linier L</h3></summary>
  <p><strong>Catatan:</strong> Memandang sisi kiri persamaan linier orde n sebagai pemetaan antar-ruang fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan linier orde $n$ dalam bentuk operator $L[y]=f$ dan menentukan domain serta kodomainnya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Operator diferensiasi $D = \frac{d}{dx}$; bentuk polinomial operator $L = D^n + p_{n-1}(x)D^{n-1} + \dots + p_0(x)$; domain $C^n(I)$ dan kodomain $C(I)$; evaluasi $L[y](x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator diferensial linier orde $n$: $L : C^n(I) \to C(I)$ yang didefinisikan oleh $L[y] = y^{(n)} + \sum_{k=0}^{n-1} p_k(x) y^{(k)}$, dengan $p_k \in C(I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi operator $D^k$ untuk tiap turunan orde $k$. 2. Tulis $L$ dengan koefisien $p_k(x)$ di sebelah kiri $D^k$ (urutan penting karena $D$ dan perkalian $x$ tidak komutatif). 3. Nyatakan persamaan sebagai $L[y]=f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + x y' + 3y = e^x$ ditulis $L[y] = (D^2 + xD + 3)[y] = e^x$. Uji pada $y = x^2$: $L[x^2] = 2 + x(2x) + 3x^2 = 5x^2 + 2$. Latihan: definisikan $L$ untuk $y''' - 2y' + \sin(x)y = 0$ lalu hitung $L[\cos x]$ dan $L[x^3]$.</p>
  <h4>Batas Cakupan</h4><p>Teori operator tak terbatas pada ruang Hilbert dan teori spektral dibahas di rumpun 07 dan Analisis Fungsional.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penulisan teorema di Bab 4, 5, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $x$ dan $D$: $D(xy) = y + xy'$, berbeda dari $xDy = xy'$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Aditivitas dan Homogenitas Operator L</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung dua aksioma kelinearan bagi operator diferensial orde n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2]$ dan menguji apakah suatu operator tak linier [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kelinearan turunan biasa $(c_1 u + c_2 v)^{(k)} = c_1 u^{(k)} + c_2 v^{(k)}$; distributivitas perkalian koefisien $p_k(x)$; perluasan dengan induksi ke kombinasi linier $m$ fungsi; uji tandingan bagi operator nonlinier.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator $T : C^n(I) \to C(I)$ linier jika untuk semua $y_1, y_2 \in C^n(I)$ dan semua skalar $c_1, c_2 \in \mathbb{R}$ berlaku $T[c_1 y_1 + c_2 y_2] = c_1 T[y_1] + c_2 T[y_2]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan $y = c_1 y_1 + c_2 y_2$ ke $T[y]$. 2. Terapkan kelinearan operator turunan pada setiap orde. 3. Kelompokkan seluruh suku yang memuat $c_1$ dan seluruh suku yang memuat $c_2$. 4. Untuk membuktikan tidak linier, cukup berikan satu contoh tandingan (misalnya $T[2y] \neq 2T[y]$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $T[y] = y'' + y^2$ tidak linier karena $T[2y] = 2y'' + 4y^2 \neq 2(y''+y^2)$. Sebaliknya, $L[y] = y'' + x^2 y' - y$ memenuhi $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2]$. Latihan: uji kelinearan $T_1[y] = y'' + 1$ dan $T_2[y] = e^x y''' - y'$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan skalar kompleks $c_k \in \mathbb{C}$ disinggung seperlunya pada kasus akar kompleks dan dibahas lengkap pada buku koefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti langsung bagi Prinsip Superposisi di Bab 4 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator afin $T[y] = y' + 1$ adalah linier; padahal $T[0] = 1 \neq 0$.</p>
  </details>
  <details>
  <summary><h3>C. Kernel (Ruang Nol) dan Citra Operator</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan solusi homogen dengan kernel $\ker(L)$ dan keberadaan solusi tak homogen dengan citra $\operatorname{im}(L)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan himpunan solusi homogen sebagai kernel $\ker(L)$ dan himpunan solusi tak homogen sebagai serat prapeta $L^{-1}(f)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $\ker(L) = \{y \in C^n(I) : L[y] = 0\}$; definisi $\operatorname{im}(L)$; sifat $\ker(L)$ sebagai subruang vektor $C^n(I)$; hubungan $L[y] = f \iff y - y_p \in \ker(L)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel (ruang nol) operator $L$: $\ker(L) = \{y \in C^n(I) : L[y](x) = 0 \; \forall x \in I\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan $0 \in \ker(L)$. 2. Tunjukkan penutupan terhadap penjumlahan dan perkalian skalar melalui kelinearan $L$. 3. Untuk persamaan $L[y]=f$ dengan solusi khusus $y_p$, tulis $L[y-y_p] = L[y]-L[y_p] = f-f = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L[y] = y'' + y$ pada $\mathbb{R}$, $\ker(L) = \operatorname{span}\{\cos x, \sin x\}$. Untuk $f(x) = 1$, satu solusi khusus $y_p=1$, sehingga $L^{-1}(1) = \{1 + c_1\cos x + c_2\sin x : c_1, c_2 \in \mathbb{R}\}$. Latihan: tentukan $\ker(D^3)$ dan $L^{-1}(6)$ untuk $L = D^3$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian bahwa $L : C^n(I) \to C(I)$ surjektif mengikuti langsung dari teorema keberadaan global di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjembatani bahasa aljabar linier dengan Bab 5 (dimensi ruang solusi) dan Bab 14 (struktur solusi tak homogen).</p>
  <h4>Kesalahan umum</h4><p>Mengatakan himpunan solusi persamaan tak homogen $L^{-1}(f)$ adalah subruang vektor; padahal ia tidak memuat $0$ saat $f \not\equiv 0$.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi Operator dan Ketidakkomutatifan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komposisi operator koefisien konstan (komutatif) dengan koefisien variabel (umumnya tak komutatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komposisi dua operator diferensial linier dan memverifikasi kapan faktorisasi operator bersifat komutatif [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Aturan perkalian operator $(L_1 L_2)[y] = L_1[L_2[y]]$; pemakaian aturan hasil kali Leibniz; komutativitas operator koefisien konstan; contoh kegagalan komutativitas untuk koefisien variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposisi dua operator $L_1, L_2$ didefinisikan oleh $(L_1 L_2)[y] = L_1\bigl(L_2[y]\bigr)$. Komutatornya adalah $[L_1, L_2] = L_1 L_2 - L_2 L_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan $L_2$ pada fungsi uji umum $y(x)$. 2. Terapkan $L_1$ pada hasil $L_2[y]$ dengan menerapkan aturan hasil kali bila koefisien bergantung pada $x$. 3. Sederhanakan dan bandingkan koefisien dengan $L_2 L_1[y]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misal $L_1 = D + x$ dan $L_2 = D - 1$. Maka $L_1 L_2[y] = (D+x)(y'-y) = y'' + (x-1)y' - xy$, sedangkan $L_2 L_1[y] = (D-1)(y'+xy) = y'' + (x-1)y' + (1-x)y$. Keduanya berbeda karena $[D, x] = 1 \neq 0$. Latihan: hitung $(D+2x)(D-x)[y]$ dan bandingkan dengan $(D-x)(D+2x)[y]$.</p>
  <h4>Batas Cakupan</h4><p>Metode pemfaktoran umum operator diferensial (D-operator untuk solusi khusus) dibahas penuh pada buku koefisien konstan berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa metode koefisien konstan tidak dapat langsung disalin ke persamaan koefisien variabel di bab-bab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Memfaktorkan $x D^2 + (1+x)D + 1$ seperti polinomial aljabar biasa tanpa memeriksa urutan perkalian operator terhadap $x$.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan Bahasa Operator untuk Bukti Struktural</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana notasi $L[y]=f$ menyederhanakan penulisan bukti superposisi dan variasi parameter konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ulang pernyataan teoretis orde tinggi secara ringkas dalam notasi operator tanpa kehilangan presisi [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pemadatan ekspresi panjang $n+1$ suku menjadi $L[y]$; konsistensi notasi pada kombinasi linier $\sum c_k y_k$; penerapan operator pada deret atau transformasi; keterkaitan dengan matriks pendamping.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk operator linier $L$ dan kombinasi linier $y = \sum_{j=1}^m c_j y_j$, berlaku identitas kompak $L\bigl[\sum_{j=1}^m c_j y_j\bigr] = \sum_{j=1}^m c_j L[y_j]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan $L$ secara eksplisit di awal argumen beserta domain $I$. 2. Nyatakan persamaan homogen sebagai $L[y]=0$ dan tak homogen sebagai $L[y]=f$. 3. Jalankan manipulasi aljabar pada tingkat $L$, lalu jabarkan kembali saat menghitung fungsi konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuktikan bahwa jika $L[y_1]=0$ dan $L[y_2]=0$ maka $L[c_1 y_1 + c_2 y_2]=0$ hanya memerlukan satu baris: $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2] = c_1(0) + c_2(0) = 0$. Latihan: buktikan dalam notasi operator bahwa jika $L[y_p]=f$ dan $L[y_h]=0$, maka $L[y_p + c y_h]=f$ untuk setiap $c \in \mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Notasi operator tidak menggantikan kewajiban memeriksa kekontinuan koefisien $p_k$ dan $f$ pada interval $I$.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa baku yang digunakan sepanjang Bab 4 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan penyebutan interval $I$ dan regularitas $C^n(I)$ ketika memakai notasi singkat $L[y]=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prinsip Superposisi untuk Persamaan Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan prinsip superposisi homogen, membahas konsekuensinya bagi solusi bernilai kompleks, serta menandai batas berlakunya terhadap persamaan nonlinier dan tak homogen.</p>
  <details>
  <summary><h3>A. Pernyataan dan Bukti Prinsip Superposisi Homogen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap kombinasi linier solusi homogen tetap merupakan solusi homogen pada interval yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan membuktikan prinsip superposisi homogen untuk $m$ buah solusi pada interval $I$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kombinasi linier berhingga $y = c_1 y_1 + \dots + c_m y_m$; pembuktian langsung lewat kelinearan $L$; sifat penutupan himpunan solusi; perbedaan antara jumlah solusi $m$ dan orde persamaan $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Superposisi Homogen: Jika $y_1, y_2, \dots, y_m$ adalah solusi $L[y]=0$ pada interval $I$, maka untuk setiap konstanta $c_1, \dots, c_m \in \mathbb{R}$, fungsi $y(x) = \sum_{j=1}^m c_j y_j(x)$ juga solusi $L[y]=0$ pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi $L[y_j]=0$ pada $I$ untuk tiap $j=1,\dots,m$. 2. Verifikasi bahwa $c_1,\dots,c_m$ adalah konstanta (bukan fungsi $x$). 3. Hitung $L[\sum c_j y_j] = \sum c_j L[y_j] = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y_1=e^x$ dan $y_2=e^{-x}$ memenuhi $y''-y=0$ pada $\mathbb{R}$. Maka $\cosh x = \frac{1}{2}e^x + \frac{1}{2}e^{-x}$ dan $\sinh x = \frac{1}{2}e^x - \frac{1}{2}e^{-x}$ juga solusi. Latihan: buktikan bahwa jika $y_1=1, y_2=x, y_3=x^2$ solusi $y'''=0$, maka $y = 4 - 2x + 7x^2$ juga solusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila koefisien $c_j$ diganti fungsi tak konstan $u_j(x)$, karena memunculkan turunan $u_j'(x)$.</p>
  <h4>Keterkaitan</h4><p>Berangkat langsung dari Bab 3 dan menjadi langkah pertama menuju struktur ruang vektor di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira kombinasi linier solusi homogen sudah otomatis memuat semua solusi (itu baru terjamin bila $m=n$ dan bebas linier).</p>
  </details>
  <details>
  <summary><h3>B. Kelipatan Skalar dan Penambahan Solusi Nol</h3></summary>
  <p><strong>Catatan:</strong> Membedah dua kasus khusus paling mendasar dari prinsip superposisi: penskalaan dan pergeseran nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan sifat penskalaan amplitudo dan peran solusi trivial dalam membangun keluarga solusi homogen [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penskalaan solusi $c y_1$; invariansi terhadap pergantian tanda $-y_1$; ketiadaan batas amplitudo linier; perbedaan mencolok terhadap model nonlinier seperti logistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sub-sifat: (i) $y \in \ker(L) \implies cy \in \ker(L)$ untuk setiap $c \in \mathbb{R}$; (ii) $0 \in \ker(L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y = c y_1$ ke $L[y]=0$. 2. Tarik konstanta $c$ ke luar operator. 3. Pastikan jika $y_1$ memenuhi syarat awal $(y_0, \dots, y_{n-1})$, maka $cy_1$ memenuhi $(cy_0, \dots, cy_{n-1})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y_1(x)=\cos(3x)$ solusi $y''+9y=0$ dengan $y(0)=1, y'(0)=0$, maka $y(x)=5\cos(3x)$ adalah solusi unik dengan $y(0)=5, y'(0)=0$. Latihan: tentukan solusi $y''+9y=0$ dengan $y(0)=-\sqrt{2}, y'(0)=0$ hanya dengan penskalaan.</p>
  <h4>Batas Cakupan</h4><p>Penskalaan syarat awal hanya berlaku untuk persamaan homogen; pada persamaan tak homogen, $cy_p$ umumnya memenuhi $L[cy_p] = cf \neq f$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bagaimana konstanta bebas muncul dalam solusi umum pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melipatgandakan solusi persamaan tak homogen lalu berharap suku pemaksa ruas kanan tetap sama.</p>
  </details>
  <details>
  <summary><h3>C. Superposisi untuk Solusi Bernilai Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bagian real dan bagian imajiner suatu solusi kompleks dari persamaan berkoefisien real masing-masing adalah solusi real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan bagian real dan bagian imajiner solusi kompleks menjadi dua solusi real dari $L[y]=0$ berkoefisien real [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Diferensiasi fungsi bernilai kompleks $y(x) = u(x) + i v(x)$; aturan $L[u+iv] = L[u] + i L[v]$ bila $p_k$ real; penerapan identitas Euler $e^{(a+ib)x}$; contoh ekstraksi $\cos$ dan $\sin$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika semua $p_k : I \to \mathbb{R}$ real dan $y(x) = u(x) + i v(x)$ memenuhi $L[y]=0$, maka $u = \operatorname{Re}(y)$ dan $v = \operatorname{Im}(y)$ masing-masing memenuhi $L[u]=0$ dan $L[v]=0$ pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh koefisien $p_k(x)$ bernilai real. 2. Uraikan solusi kompleks menjadi $u(x) + i v(x)$ dengan $u, v$ bernilai real. 3. Hitung $0 = L[u+iv] = L[u] + i L[v]$. 4. Samakan bagian real dan bagian imajiner ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y(x) = e^{(2+3i)x} = e^{2x}\cos(3x) + i e^{2x}\sin(3x)$ memenuhi $y''-4y'+13y=0$. Karena koefisien real, $u=e^{2x}\cos(3x)$ dan $v=e^{2x}\sin(3x)$ keduanya solusi real. Latihan: pisahkan solusi real dari $y(x)=x^{1+2i}$ untuk $x^2 y'' - xy' + 5y = 0$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila salah satu koefisien $p_k(x)$ bernilai kompleks (misalnya $y'' + i y = 0$).</p>
  <h4>Keterkaitan</h4><p>Menyediakan cara elegan memperoleh basis real pada studi kasus orde tiga dan empat (Bab 19) dan Cauchy-Euler (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memisahkan bagian real dan imajiner tanpa mengecek apakah koefisien persamaan seluruhnya real.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa Superposisi Gagal pada Persamaan Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan contoh tandingan klasik untuk menegaskan mengapa kelinearan mutlak dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi contoh tandingan yang memperlihatkan kegagalan superposisi pada persamaan nonlinier dan tak homogen [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Analisis $y'' = -y^2$ atau $(y')^2 = y$; pengujian jumlah dua solusi; pengujian kelipatan skalar; dampak suku silang $2y_1 y_2$; kegagalan serupa pada $L[y]=f$ dengan $f \not\equiv 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan superposisi terjadi bila terdapat $y_1, y_2$ solusi dan skalar $c_1, c_2$ sehingga $c_1 y_1 + c_2 y_2$ bukan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari dua solusi eksplisit $y_1, y_2$ yang sederhana. 2. Substitusikan $y_1 + y_2$ atau $2y_1$ ke persamaan. 3. Bandingkan ruas kiri dan ruas kanan untuk menunjukkan ketidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y_1(x)=1$ dan $y_2(x)=x^{-2}$? Cek $y'' = 6y^2$: untuk $y_1 = x^{-2}$, $y_1'=-2x^{-3}, y_1''=6x^{-4}=6y_1^2$. Namun $2y_1 = 2x^{-2}$ memberi $(2y_1)'' = 12x^{-4} \neq 6(2x^{-2})^2 = 24x^{-4}$. Latihan: tunjukkan bahwa $y_1=x$ dan $y_2=1$? Uji pada $(y')^2 - y' = 0$: $y_1=0, y_2=x$ solusi, uji apakah $y_1+2y_2 = 2x$ solusi.</p>
  <h4>Batas Cakupan</h4><p>Superposisi gelombang tertentu pada PDE nonlinier khusus (soliton) berada di luar lingkup persamaan biasa linier.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan sifat persamaan homogen (Bab 4) dengan aturan berbeda pada persamaan tak homogen (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua solusi persamaan nonlinier lalu mengklaim hasilnya mendekati solusi sebenarnya tanpa analisis linearisasi.</p>
  </details>
  <details>
  <summary><h3>E. Superposisi Tak Berhingga dan Syarat Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kombinasi linier berhingga dengan deret fungsi tak berhingga yang memerlukan syarat diferensiasi suku demi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan syarat tambahan yang diperlukan agar superposisi tak berhingga $\sum_{k=1}^{\infty} c_k y_k$ tetap menjadi solusi [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan aljabar (berhingga) dan analitik (tak berhingga); konvergensi seragam deret dan $n$ turunan pertamanya; contoh sekilas deret pangkat dan deret Fourier; peringatan penukaran limit dan operator $D^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk superposisi tak berhingga $y(x) = \sum_{k=1}^\infty c_k y_k(x)$, diperlukan agar deret fungsi dan deret turunan ke-$1$ hingga ke-$n$ konvergen seragam pada setiap subinterval kompak dari $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tiap $y_k$ memenuhi $L[y_k]=0$ pada $I$. 2. Uji konvergensi titik deret $\sum c_k y_k(x)$. 3. Uji konvergensi seragam deret turunan $\sum c_k y_k^{(j)}(x)$ untuk $j=1,\dots,n$ pada tiap $[a,b] \subset I$. 4. Baru kemudian tukar urutan $L$ dan $\sum$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = 0$ tidak ada masalah untuk kombinasi berhingga $c_1\cos x + c_2\sin x$. Sebaliknya, bila suatu deret $S(x) = \sum_{k=1}^\infty \frac{\sin(kx)}{k^2}$ diturunkan dua kali suku demi suku, hasilnya $\sum -\sin(kx)$ divergen! Latihan: jelaskan mengapa deret $S(x) = \sum_{k=1}^\infty \frac{\cos(kx)}{k^4}$ dapat diturunkan dua kali suku demi suku pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Uji konvergensi seragam Weierstrass-M dan solusi deret kuasa dibahas tuntas pada rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar definisi ruang vektor berdimensi berhingga di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan deret tak berhingga suku demi suku tanpa memastikan konvergensi seragam deret turunannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ruang Vektor Solusi Homogen dan Dimensinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat bahwa ruang solusi persamaan linier homogen orde n adalah ruang vektor real berdimensi tepat n, menghubungkan analisis diferensial dengan aljabar linier.</p>
  <details>
  <summary><h3>A. Struktur Subruang Vektor dari Ruang Solusi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa himpunan seluruh solusi $L[y]=0$ pada $I$ membentuk subruang vektor dari $C^n(I)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa $S_H = \{y \in C^n(I) : L[y]=0\}$ adalah ruang vektor real [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Ruang induk $C^n(I)$; kriteria subruang tiga syarat (tak kosong, tertutup penjumlahan, tertutup perkalian skalar); verifikasi otomatis kedelapan aksioma ruang vektor lain; peranan $y \equiv 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang solusi homogen $S_H = \ker(L) = \{y \in C^n(I) : L[y]=0 \text{ pada } I\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan $0 \in S_H$ sehingga $S_H \neq \emptyset$. 2. Ambil $y_1, y_2 \in S_H$, tunjukkan $L[y_1+y_2]=L[y_1]+L[y_2]=0$. 3. Ambil $c \in \mathbb{R}, y \in S_H$, tunjukkan $L[cy]=cL[y]=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan solusi $y'' - 9y = 0$ pada $\mathbb{R}$ adalah subruang $C^2(\mathbb{R})$ yang memuat $0, e^{3x}, e^{-3x}, \cosh(3x)$. Sebaliknya, himpunan solusi $y''-9y=1$ bukan subruang karena $0$ tidak termuat. Latihan: periksa apakah himpunan solusi $y'''+y'=0$ yang memenuhi syarat tambahan $y(0)=0$ membentuk subruang vektor.</p>
  <h4>Batas Cakupan</h4><p>Aksioma ruang vektor umum diasumsikan dari cabang Aljabar dan tidak dibuktikan ulang dari dasar.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip superposisi (Bab 4) dengan konstruksi isomorfisme pada Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat tambahan tak homogen seperti $y(0)=1$ tetap mempertahankan sifat subruang vektor.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Evaluasi Data Awal sebagai Isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Membangun jembatan linier bijektif antara ruang solusi $S_H$ dan $\mathbb{R}^n$ melalui data awal di satu titik $x_0 \in I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan peta evaluasi $\Phi_{x_0} : S_H \to \mathbb{R}^n$ dan membuktikan sifat linier serta bijektifnya [S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $\Phi_{x_0}(y) = (y(x_0), y'(x_0), \dots, y^{(n-1)}(x_0))$; bukti kelinearan $\Phi_{x_0}$; bukti injektivitas dari ketunggalan trivial; bukti surjektivitas dari keberadaan MNA global.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta evaluasi di titik $x_0 \in I$: $\Phi_{x_0} : S_H \to \mathbb{R}^n$ dengan $\Phi_{x_0}(y) = \bigl(y(x_0), y'(x_0), \dots, y^{(n-1)}(x_0)\bigr)^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan $\Phi_{x_0}(c_1 y_1 + c_2 y_2) = c_1 \Phi_{x_0}(y_1) + c_2 \Phi_{x_0}(y_2)$. 2. Jika $\Phi_{x_0}(y)=\mathbf{0}$, maka akibat ketunggalan Bab 2C memberi $y \equiv 0$ (injektif). 3. Untuk sembarang $\mathbf{v} \in \mathbb{R}^n$, teorema keberadaan Bab 2B memberi $y \in S_H$ dengan $\Phi_{x_0}(y)=\mathbf{v}$ (surjektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + y = 0$ di $x_0 = 0$, $\Phi_0(\cos x) = (1, 0)^T$ dan $\Phi_0(\sin x) = (0, 1)^T$. Setiap pasangan $(a,b)^T \in \mathbb{R}^2$ berkorespondensi unik dengan $a\cos x + b\sin x$. Latihan: hitung $\Phi_0(e^{2x}), \Phi_0(e^{-x}), \Phi_0(x e^{2x})$ untuk persamaan orde tiga dan tunjukkan ketiganya membentuk basis $\mathbb{R}^3$.</p>
  <h4>Batas Cakupan</h4><p>Isomorfisme $\Phi_{x_0}$ bergantung pada pilihan titik $x_0$ yang bukan titik singular koefisien.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti langsung teorema dimensi $\dim(S_H) = n$ pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\Phi_{x_0}$ tetap bijektif saat $x_0$ adalah akar $a_n(x_0)=0$.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Dimensi: dim(S_H) = n</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara singkat dan tuntas bahwa ruang solusi homogen orde $n$ memiliki tepat $n$ derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\dim(S_H) = n$ dan menarik konsekuensi langsung tentang jumlah maksimal solusi bebas linier [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pengawetan dimensi oleh isomorfisme; konstruksi basis kanonik solusi dari basis standar $\mathbf{e}_1, \dots, \mathbf{e}_n$ di $\mathbb{R}^n$; arti fisis $n$ konstanta sembarang; kemustahilan memiliki $n+1$ solusi bebas linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dimensi: Jika $p_0, \dots, p_{n-1} \in C(I)$, maka $\dim(S_H) = \dim(\mathbb{R}^n) = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan isomorfisme $\Phi_{x_0} : S_H \to \mathbb{R}^n$ dari Subbab 5B. 2. Definisikan $y_j = \Phi_{x_0}^{-1}(\mathbf{e}_j)$ untuk $j=1,\dots,n$. 3. Karena $\mathbf{e}_1, \dots, \mathbf{e}_n$ basis $\mathbb{R}^n$, maka $\{y_1, \dots, y_n\}$ basis $S_H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''' - y' = 0$ pada $\mathbb{R}$, tiga solusi bebas linier adalah $1, e^x, e^{-x}$, dan setiap solusi lain (misalnya $\cosh x$ atau $3\sinh x - 2$) pasti kombinasi linier dari ketiganya. Tidak mungkin ada solusi keempat yang bebas linier. Latihan: nyatakan basis kanonik $y_1, y_2$ di $x_0=0$ untuk $y'' - 4y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila koefisien utama menghilang di dalam $I$ sehingga solusi terputus menjadi dua cabang terpisah.</p>
  <h4>Keterkaitan</h4><p>Mendasari Bab 6 (kebebasan linier), Bab 8 (Wronskian), dan Bab 11 (himpunan dasar solusi).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menambahkan konstanta bebas ke-$n+1$ untuk persamaan orde $n$, atau mengira $y_1, \dots, y_{n-1}$ sudah cukup membangun solusi umum.</p>
  </details>
  <details>
  <summary><h3>D. Basis Kanonik Berpusat di x_0</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari solusi dasar yang memenuhi syarat awal matriks identitas $\delta_{jk}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun dan menafsirkan basis kanonik solusi $\{y_1, \dots, y_n\}$ yang memenuhi $y_j^{(k-1)}(x_0) = \delta_{jk}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Notasi delta Kronecker $\delta_{jk}$; kemudahan pemasangan data awal $y = \sum_{j=1}^n y_0^{(j-1)} y_j$; contoh pasangan $(\cos x, \sin x)$ di $x_0=0$ dan $(\cosh x, \sinh x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis kanonik (fundamental principal basis) di $x_0$ memenuhi $y_j^{(k-1)}(x_0) = \delta_{jk}$ untuk $j,k \in \{1,\dots,n\}$, di mana $\delta_{jk}=1$ jika $j=k$ dan $0$ jika $j \neq k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan $n$ MNA homogen terpisah dengan vektor data awal masing-masing $\mathbf{e}_1, \dots, \mathbf{e}_n$. 2. Untuk MNA dengan data awal sembarang $(a_0, a_1, \dots, a_{n-1})$, solusi langsung ditulis $y(x) = a_0 y_1(x) + a_1 y_2(x) + \dots + a_{n-1} y_n(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + k^2 y = 0$ di $x_0 = 0$, $y_1(x) = \cos(kx)$ memenuhi $(1,0)$ dan $y_2(x) = \frac{1}{k}\sin(kx)$ memenuhi $(0,1)$. Maka MNA $y(0)=3, y'(0)=10$ dengan $k=2$ langsung memberi $y(x) = 3\cos(2x) + 5\sin(2x)$. Latihan: cari basis kanonik di $x_0 = 0$ untuk $y''' = 0$ dan $y'' - y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pada praktiknya, basis non-kanonik (seperti $e^x, e^{-x}$) sering lebih ringkas dihitung daripada basis kanonik.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penyelesaian MNA di Bab 12 dan perubahan basis di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $\frac{1}{k}$ pada $y_2(x)=\frac{1}{k}\sin(kx)$ sehingga $y_2'(0) = k \neq 1$.</p>
  </details>
  <details>
  <summary><h3>E. Menguji Apakah n Solusi Membangun Seluruh Ruang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip aljabar dimensi berhingga: pada ruang berdimensi $n$, $n$ vektor bebas linier otomatis merentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan bahwa setiap koleksi tepat $n$ solusi bebas linier membentuk basis $S_H$ tanpa perlu mengecek sifat merentang secara terpisah [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Teorema basis untuk ruang berdimensi $n$; kesetaraan antara (i) bebas linier, (ii) merentang $S_H$, dan (iii) basis $S_H$ bagi tepat $n$ solusi; akibat bagi himpunan kurang dari $n$ atau lebih dari $n$ solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\dim(S_H) = n$, himpunan $\{y_1, \dots, y_n\} \subset S_H$ adalah basis $S_H$ jika dan hanya jika bebas linier pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah solusi $m$ dan bandingkan dengan orde $n$. 2. Jika $m \lt n$, pasti tidak merentang. 3. Jika $m \gt n$, pasti bergantung linier. 4. Jika $m = n$, cukup buktikan bebas linier untuk menyimpulkan bahwa himpunan tersebut basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''' - 6y'' + 11y' - 6y = 0$, karena $e^x, e^{2x}, e^{3x}$ berjumlah $3=n$ solusi dan bebas linier pada $\mathbb{R}$, maka ketiganya otomatis merentang seluruh ruang solusi. Latihan: tanpa menyelesaikan persamaan, jelaskan mengapa empat fungsi mana pun yang memenuhi $y''' + x y' + y = 0$ pasti bergantung linier.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini hanya berlaku bila seluruh $m$ fungsi memang solusi dari persamaan homogen yang sama pada interval $I$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 5 ke uji kebebasan linier (Bab 6) dan determinan Wronski (Bab 7 sampai 8).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $n$ fungsi sebarang yang bebas linier adalah basis $S_H$ tanpa terlebih dulu mengecek bahwa masing-masing benar solusi $L[y]=0$.</p>
  </details>
  <details>
  <summary><h3>F. Dimensi pada Gabungan Interval dan Pergantian Cabang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis apa yang terjadi pada hitungan derajat kebebasan saat persamaan dipecah oleh satu titik singular di tengah domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa ruang solusi pada domain terputus $I_1 \cup I_2$ memiliki dimensi lebih besar dari $n$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Domain tak terhubung $I_1 = (-\infty, 0)$ dan $I_2 = (0, \infty)$; kebebasan memilih konstanta terpisah pada tiap cabang; contoh $x^2 y'' - 2xy' + 2y = 0$; keterkaitan dengan persyaratan keterdiferensialan di $x=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain terputus $I_1 \cup I_2$ dengan $I_1 \cap I_2 = \emptyset$, solusi piecewise dapat memiliki hingga $2n$ parameter bebas bila tidak diikat syarat kehalusan lintas titik pemisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari solusi umum di $I_1$ dengan konstanta $c_1, \dots, c_n$. 2. Cari solusi umum di $I_2$ dengan konstanta $d_1, \dots, d_n$. 3. Jika hanya dituntut terdefinisi pada $I_1 \cup I_2$, dimensinya $2n$. 4. Jika dituntut $C^n(\mathbb{R})$, kenakan syarat kecocokan nilai dan turunan di titik pemisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = 0$, fungsi $y(x) = x^2$ untuk $x \ge 0$ dan $y(x) = 0$ untuk $x \lt 0$ adalah solusi $C^1(\mathbb{R})$, namun bukan kelipatan satu fungsi $x^2$ global! Latihan: periksa apakah $y(x) = x|x|$ memenuhi $x^2 y'' - 2xy' + 2y = 0$ di semua $x \neq 0$ dan apakah $y \in C^2(\mathbb{R})$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam titik singular dilakukan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman mengenai syarat ketunggalan global Bab 2 dan mempersiapkan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan konstanta integrasi di sisi kiri dan sisi kanan titik singular wajib bernilai sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kebebasan dan Ketergantungan Linier Fungsi pada Interval</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan kebebasan linier fungsi secara umum pada interval $I$ tanpa bergantung terlebih dulu pada apakah fungsi tersebut solusi persamaan diferensial.</p>
  <details>
  <summary><h3>A. Definisi Formal Kebebasan Linier pada Interval I</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa kombinasi linier harus nol identik untuk setiap $x \in I$, bukan hanya di beberapa titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi kebebasan dan ketergantungan linier untuk $m$ fungsi pada interval $I$ serta menggunakannya secara tepat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Persamaan identitas $c_1 f_1(x) + \dots + c_m f_m(x) = 0$ untuk semua $x \in I$; implikasi tunggal $c_1=\dots=c_m=0$; arti negasi (ketergantungan linier); peran interval $I$ pada definisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $f_1, \dots, f_m$ disebut bebas linier pada interval $I$ jika $c_1 f_1(x) + \dots + c_m f_m(x) = 0$ untuk semua $x \in I$ berakibat $c_1 = c_2 = \dots = c_m = 0$. Jika ada konstanta tak semuanya nol yang memenuhi identitas tersebut pada $I$, maka disebut bergantung linier pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $c_1 f_1(x) + \dots + c_m f_m(x) = 0$ untuk semua $x \in I$. 2. Substitusi titik-titik pilihan $x_1, \dots, x_m \in I$ atau turunkan persamaan untuk membentuk sistem linier homogen bagi $(c_1, \dots, c_m)$. 3. Bila satu-satunya solusi adalah $c_j=0$, fungsi bebas linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1(x)=1, f_2(x)=x, f_3(x)=x^2$ bebas linier pada $(a,b)$ mana pun karena polinomial kuadrat tak nol memiliki paling banyak dua akar. Sebaliknya, $f_1=\sin^2 x, f_2=\cos^2 x, f_3=1$ bergantung linier karena $1\cdot f_1 + 1\cdot f_2 - 1\cdot f_3 = 0$. Latihan: uji kebebasan linier $e^x, e^{2x}, e^{3x}$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut fungsi harus dapat diturunkan; sifat diferensiabilitas baru diperlukan saat masuk ke Wronskian di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi uji titik (Subbab 6C) dan determinan Wronski (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menentukan kebebasan linier hanya dengan mengecek apakah $f_1(x_0) + f_2(x_0) = 0$ di satu titik tunggal $x_0$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Dua Fungsi: Uji Proporsionalitas</h3></summary>
  <p><strong>Catatan:</strong> Untuk dua fungsi, ketergantungan linier setara dengan salah satunya merupakan kelipatan konstan dari fungsi lainnya pada $I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kebebasan linier dua fungsi secara cepat melalui rasio konstan atau pemeriksaan titik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kesetaraan ketergantungan linier dengan $f_2(x) = k f_1(x)$ (bila $f_1 \not\equiv 0$); pemakaian rasio $f_2(x)/f_1(x)$ pada titik tempat $f_1(x) \neq 0$; penanganan aman jika $f_1(x)$ memiliki nol terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi $f_1, f_2$ bergantung linier pada $I$ jika dan hanya jika salah satunya adalah kelipatan konstan dari yang lain pada seluruh $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika salah satu fungsi identik nol pada $I$, langsung bergantung linier. 2. Pilih dua titik $x_1, x_2 \in I$ tempat $f_1 \neq 0$. 3. Jika $f_2(x_1)/f_1(x_1) \neq f_2(x_2)/f_1(x_2)$, pasti bebas linier. 4. Jika sama, uji apakah konstanta $k$ itu berlaku untuk semua $x \in I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1(x) = x$ dan $f_2(x) = |x|$ bebas linier pada $(-1, 1)$ karena di $x=1$ rasionya $1$, sedangkan di $x=-1$ rasionya $-1$. Namun keduanya bergantung linier pada $(0, 1)$ karena $|x| = 1\cdot x$. Latihan: uji kebebasan $f_1(x)=\cos(2x)$ dan $f_2(x)=\cos^2 x - \sin^2 x$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan proporsionalitas ini tidak berlaku untuk tiga fungsi atau lebih; misalnya $x, x^2, x+x^2$ saling tak proporsional tetapi bergantung linier.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi contoh tandingan Peano ($x^2$ dan $x|x|$) di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira tiga fungsi bebas linier cukup dibuktikan dengan memeriksa bahwa tidak ada pasangan yang saling berkelipatan.</p>
  </details>
  <details>
  <summary><h3>C. Metode Evaluasi Titik dan Sistem Aljabar Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sampel $m$ titik pada interval $I$ untuk memaksa koefisien kombinasi linier bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks evaluasi titik $[f_j(x_i)]$ dan memakai determinannya sebagai syarat cukup kebebasan linier [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pembentukan sistem linier homogen $m \times m$ dari substitusi $x_1, \dots, x_m \in I$; determinan tak nol berarti bebas linier; arti bila determinan nol (belum tentu bergantung linier).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks evaluasi di titik-titik $x_1, \dots, x_m \in I$ adalah $M$ dengan entri $M_{ij} = f_j(x_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih $m$ titik berbeda $x_1, \dots, x_m \in I$. 2. Susun sistem $\sum_j c_j f_j(x_i) = 0$. 3. Hitung $\det(M)$. 4. Jika $\det(M) \neq 0$, maka $c_1=\dots=c_m=0$ sehingga bebas linier. 5. Jika $\det(M)=0$, ganti pilihan titik sebelum menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f_1=1, f_2=\cos x, f_3=\cos(2x)$ pada $\mathbb{R}$, pilih $x_1=0, x_2=\frac{\pi}{2}, x_3=\pi$. Baris matriks: $[1, 1, 1], [1, 0, -1], [1, -1, 1]$. Determinannya $-4 \neq 0$ (cek: $1(0-1)-1(1+1)+1(-1-0)=-4$), maka bebas linier! Latihan: gunakan metode evaluasi titik untuk menguji $e^x, xe^x, x^2 e^x$ di $x=0, 1, -1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi syarat cukup untuk kebebasan linier; determinan nol di pilihan titik tertentu tidak membuktikan ketergantungan linier.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif praktis terhadap Wronskian untuk fungsi yang rumit diturunkan tetapi mudah dievaluasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan fungsi bergantung linier hanya karena satu pilihan titik kebetulan menghasilkan determinan nol.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan Kebebasan Linier pada Domain Interval</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana perubahan interval $I$ dapat mengubah status fungsi dari bergantung linier menjadi bebas linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pada interval mana suatu himpunan fungsi berubah status dari bebas menjadi bergantung linier [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembatasan fungsi dari interval besar ke subinterval; kaidah searah: bebas pada subinterval $J \subset I \implies$ bebas pada $I$; kaidah kebalikan: bergantung pada $I \implies$ bergantung pada $J \subset I$; kasus nilai mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $J \subseteq I$: (i) bebas linier pada $J$ mengimplikasikan bebas linier pada $I$; (ii) bergantung linier pada $I$ mengimplikasikan bergantung linier pada $J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi titik patah fungsi piecewise atau nilai mutlak. 2. Evaluasi relasi linier pada masing-masing subinterval halus. 3. Periksa apakah konstanta relasinya sama di seluruh subinterval atau berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1(x)=x^2, f_2(x)=x|x|$. Pada $(0, \infty)$, $f_2=f_1$ sehingga bergantung linier. Pada $(-\infty, 0)$, $f_2=-f_1$ sehingga juga bergantung linier. Namun pada $(-1, 1)$, tidak ada satu $c$ tunggal dengan $x|x| = c x^2$, sehingga bebas linier! Latihan: selidiki status $f_1(x)=x-1$ dan $f_2(x)=|x-1|$ pada $(1,5)$, $(-5,1)$, dan $(-5,5)$.</p>
  <h4>Batas Cakupan</h4><p>Pada konteks persamaan linier homogen berkoefisien kontinu, kasus seperti $x^2$ dan $x|x|$ tidak dapat terjadi bersamaan sebagai solusi (lihat Bab 8 dan 9).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan landasan konseptual langsung bagi paradoks Wronski nol di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua fungsi yang bergantung linier di masing-masing $(a,0)$ dan $(0,b)$ otomatis bergantung linier di $(a,b)$.</p>
  </details>
  <details>
  <summary><h3>E. Identitas Trigonometri, Hiperbolik, dan Logaritmik sebagai Uji Ketergantungan</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan pola identitas klasik yang sering menyembunyikan ketergantungan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ketergantungan linier tersembunyi akibat identitas baku trigonometri, hiperbolik, eksponensial, dan logaritma [S2].</p>
  <h4>Poin bahasan</h4><p>Identitas Pythagoras $\sin^2 x + \cos^2 x = 1$; identitas sudut ganda $\cos(2x)=2\cos^2 x - 1$; hubungan $\cosh x, \sinh x, e^x, e^{-x}$; aturan $\ln(cx)=\ln c + \ln x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas linier tersembunyi adalah relasi aljabar tak trivial $\sum c_j f_j(x) \equiv 0$ yang muncul dari sifat fungsi khusus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sederhanakan semua fungsi ke satu basis dasar (misalnya $e^x, e^{-x}$ atau $1, \cos(2x)$). 2. Periksa apakah vektor koefisiennya bergantung linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\{1, \ln x, \ln(x^3)\}$ bergantung linier pada $(0,\infty)$ karena $\ln(x^3) - 3\ln x = 0$. Demikian pula $\{\cosh(2x), e^{2x}, e^{-2x}\}$ bergantung linier karena $\cosh(2x) = \frac{1}{2}e^{2x} + \frac{1}{2}e^{-2x}$. Latihan: uji kebebasan linier $\{\sin^2 x, \cos^2 x, \cos(2x)\}$ dan $\{1, \ln(2x), \ln x\}$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat fungsi elementer yang lazim dijumpai pada solusi persamaan orde rendah dan menengah.</p>
  <h4>Keterkaitan</h4><p>Menyediakan katalog pola untuk latihan Wronskian (Bab 7) dan pencegahan kesalahan umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\ln(2x)$ dan $\ln x$ bebas linier bersama konstanta $1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Determinan Wronski dan Prosedur Perhitungannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan determinan Wronski secara formal untuk $n$ fungsi terdiferensialkan $n-1$ kali serta melatih teknik perhitungan eksak dan sifat aljabarnya.</p>
  <details>
  <summary><h3>A. Definisi Formal Determinan Wronski Orde n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan matriks Wronski berukuran $n \times n$ beserta determinannya sebagai alat uji diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks Wronski dan mendefinisikan determinan Wronski $W(f_1, \dots, f_n)(x)$ pada interval $I$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Syarat regularitas $f_1, \dots, f_n \in C^{n-1}(I)$; struktur baris sebagai orde turunan $0$ hingga $n-1$; struktur kolom sebagai fungsi $f_1, \dots, f_n$; pengaruh penukaran kolom terhadap tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $f_1, \dots, f_n \in C^{n-1}(I)$, determinan Wronski didefinisikan oleh $W(f_1, \dots, f_n)(x) = \det \begin{bmatrix} f_1(x) & \dots & f_n(x) \\ f_1'(x) & \dots & f_n'(x) \\ \vdots & \ddots & \vdots \\ f_1^{(n-1)}(x) & \dots & f_n^{(n-1)}(x) \end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $m$ fungsi memiliki turunan hingga orde $m-1$ pada $I$. 2. Tulis fungsi asli di baris pertama. 3. Turunkan tiap kolom ke bawah hingga orde $m-1$. 4. Hitung determinan sebagai fungsi dari $x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f_1=e^{ax}, f_2=e^{bx}$: $W = e^{ax}(b e^{bx}) - e^{bx}(a e^{ax}) = (b-a)e^{(a+b)x}$. Latihan: susun matriks Wronski $3 \times 3$ untuk $\{e^x, xe^x, x^2 e^x\}$ dan hitung $W(0)$.</p>
  <h4>Batas Cakupan</h4><p>Pada tahap definisi ini, $f_1, \dots, f_n$ adalah fungsi umum di $C^{n-1}(I)$, belum diwajibkan sebagai solusi persamaan diferensial.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 dengan teorema uji Wronskian di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan turunan orde ke-$n$ sehingga matriks menjadi $(n+1)\times n$ atau salah mengurutkan baris.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Wronskian Orde Dua dan Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksak menggunakan ekspansi kofaktor dan aturan Sarrus untuk kasus orde dua dan tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara akurat $W(f_1, f_2)(x)$ dan $W(f_1, f_2, f_3)(x)$ beserta penyederhanaan trigonometri atau eksponensialnya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rumus cepat $W(f_1, f_2) = f_1 f_2' - f_1' f_2$; ekspansi kofaktor pada kolom paling sederhana untuk orde tiga; evaluasi cepat di titik $x_0$ sebelum menurunkan ekspresi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n=2$, $W(f_1, f_2) = f_1 f_2' - f_1' f_2$. Untuk $n=3$, $W$ dihitung dengan ekspansi kofaktor terhadap baris atau kolom dengan entri nol terbanyak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung turunan kolom hingga orde $n-1$. 2. Jika fungsi berfaktor bersama $u(x)$, gunakan sifat pada Subbab 7C terlebih dulu untuk menghemat aljabar. 3. Sederhanakan determinan akhir dan verifikasi dengan uji substitusi angka $x=0$ atau $x=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f_1=1, f_2=\cos x, f_3=\sin x$, kolom pertama adalah $[1, 0, 0]^T$. Ekspansi kolom pertama memberi $W = 1 \cdot \det\begin{bmatrix} -\sin x & \cos x \\ -\cos x & -\sin x \end{bmatrix} = \sin^2 x + \cos^2 x = 1$. Latihan: hitung $W(x, x^2, x^{-1})$ untuk $x \neq 0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n \ge 4$ yang rumit, dianjurkan memakai reduksi baris atau perangkat lunak aljabar komputer setelah memahami dasar manualnya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterampilan komputasi yang dibutuhkan pada identitas Abel (Bab 10) dan studi kasus (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Melakukan kesalahan tanda negatif pada ekspansi kofaktor entri $(1,2)$ dan $(2,1)$.</p>
  </details>
  <details>
  <summary><h3>C. Sifat Faktor Bersama dan Penskalaan Wronskian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $W(u f_1, \dots, u f_n) = u^n W(f_1, \dots, f_n)$ yang sangat mempercepat perhitungan eksponensial dan pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat faktor bersama dan penskalaan kolom untuk menyederhanakan perhitungan Wronskian [S3].</p>
  <h4>Poin bahasan</h4><p>Bukti $W(u f_1, \dots, u f_n) = u^n W(f_1, \dots, f_n)$ melalui operasi baris elementer dan aturan Leibniz; penskalaan kolom $W(c_1 f_1, \dots, c_n f_n) = (\prod c_j) W(f_1, \dots, f_n)$; permutasi kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u \in C^{n-1}(I)$ dan $f_j \in C^{n-1}(I)$, berlaku identitas faktor bersama $W(u f_1, \dots, u f_n) = u(x)^n W(f_1, \dots, f_n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan fungsi bersama $u(x)$ dari setiap elemen di himpunan fungsi. 2. Hitung Wronskian sederhana $W(f_1, \dots, f_n)$ dari sisa fungsinya. 3. Kalikan hasilnya dengan $[u(x)]^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\{e^{ax}, x e^{ax}, x^2 e^{ax}\}$, ambil $u(x) = e^{ax}$. Karena $W(1, x, x^2) = \det\begin{bmatrix}1&x&x^2\\0&1&2x\\0&0&2\end{bmatrix} = 2$, maka $W(e^{ax}, xe^{ax}, x^2e^{ax}) = 2 e^{3ax}$. Latihan: hitung $W(x^3, x^3\ln x)$ pada $(0,\infty)$ memakai sifat faktor bersama.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila faktor pengali berbeda-beda untuk tiap fungsi (misalnya $e^{ax}$ dan $e^{bx}$ dengan $a \neq b$).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perhitungan Wronskian pada kasus akar berulang dan persamaan Cauchy-Euler (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan faktor bersama sebagai $u(x)$ alih-alih $u(x)^n$.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan Wronskian dengan Determinan Vandermonde</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Wronskian keluarga eksponensial $e^{r_1 x}, \dots, e^{r_n x}$ secara tertutup lewat matriks Vandermonde.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $W(e^{r_1 x}, \dots, e^{r_n x})$ secara langsung memakai rumus determinan Vandermonde [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pengeluaran faktor $e^{r_j x}$ dari kolom ke-$j$; kemunculan matriks Vandermonde $[r_j^{k-1}]$; rumus produk $\prod_{i \lt j} (r_j - r_i)$; kriteria tak nol jika dan hanya jika seluruh $r_j$ berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan $r_1, \dots, r_n$, $W(e^{r_1 x}, \dots, e^{r_n x}) = e^{(r_1+\dots+r_n)x} \prod_{1 \le i \lt j \le n} (r_j - r_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh $r_j$ konstanta. 2. Jumlahkan $r_1+\dots+r_n$ untuk faktor eksponensial. 3. Hitung produk selisih $(r_j - r_i)$ untuk semua pasangan $i \lt j$. 4. Simpulkan bebas linier jika seluruh $r_j$ saling berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $e^{-x}, e^{2x}, e^{4x}$, $r_1=-1, r_2=2, r_3=4$. Hasilnya $e^{(-1+2+4)x}(2-(-1))(4-(-1))(4-2) = 30 e^{5x} \neq 0$. Latihan: hitung $W(e^x, e^{-x}, e^{3x}, e^{-2x})$ menggunakan rumus Vandermonde.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini juga berlaku untuk $r_j$ kompleks; untuk akar berulang harus dikombinasikan dengan faktor $x^k$.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan secara langsung kecocokan $W$ terhadap identitas Abel pada persamaan berkoefisien konstan (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan $(r_j - r_i)$ pada sebagian pasangan sehingga tanda akhir Wronskian terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Turunan Wronskian Menggunakan Aturan Determinan</h3></summary>
  <p><strong>Catatan:</strong> Mempersiapkan bukti Identitas Abel dengan aturan penurunan determinan baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan determinan Wronski orde $n$ dan membuktikan bahwa hanya turunan baris terakhir yang tersisa [S3].</p>
  <h4>Poin bahasan</h4><p>Aturan turunan determinan $n \times n$ sebagai jumlah $n$ determinan; sifat dua baris kembar menghasilkan determinan nol; hilangnya $n-1$ suku pertama; penyisaan baris ke-$n$ yang berisi $f_j^{(n)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi $f_1, \dots, f_n \in C^n(I)$, turunan Wronskian adalah $W'(x) = \det \begin{bmatrix} f_1 & \dots & f_n \\ \vdots & \ddots & \vdots \\ f_1^{(n-2)} & \dots & f_n^{(n-2)} \\ f_1^{(n)} & \dots & f_n^{(n)} \end{bmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan determinan satu baris demi satu baris untuk membentuk jumlah $n$ determinan. 2. Untuk $k=1,\dots,n-1$, penurunan baris ke-$k$ menghasilkan baris yang identik dengan baris ke-$(k+1)$, sehingga determinannya nol. 3. Sisakan suku ke-$n$ di mana baris terakhir diturunkan menjadi orde $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n=2$, $W' = \det\begin{bmatrix}f_1'&f_2'\\f_1'&f_2'\end{bmatrix} + \det\begin{bmatrix}f_1&f_2\\f_1''&f_2''\end{bmatrix} = 0 + (f_1 f_2'' - f_1'' f_2)$. Latihan: buktikan rumus $W'$ untuk $n=3$ secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Menuntut keterdiferensialan satu tingkat lebih tinggi, yaitu $f_j \in C^n(I)$.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pembuka langsung bagi pembuktian Identitas Abel di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira turunan determinan adalah determinan dari turunan setiap entri sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teorema Wronskian sebagai Uji Kemandirian Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan dengan tegas antara dua pernyataan logis: syarat cukup bagi fungsi umum dan syarat perlu-cukup bagi solusi persamaan diferensial linier homogen.</p>
  <details>
  <summary><h3>A. Syarat Cukup bagi Fungsi Umum di C^{n-1}(I)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa keberadaan satu titik $x_0 \in I$ dengan $W(x_0) \neq 0$ selalu cukup menjamin kebebasan linier fungsi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menggunakan teorema syarat cukup Wronskian bagi $n$ fungsi sebarang di $C^{n-1}(I)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi identitas $\sum c_j f_j(x) = 0$ pada $I$; diferensiasi berturut-turut hingga orde $n-1$; evaluasi pada titik $x_0$; pemakaian $\det(W(x_0)) \neq 0$ untuk memaksa $c_j=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema A: Jika $f_1, \dots, f_n \in C^{n-1}(I)$ dan terdapat $x_0 \in I$ dengan $W(f_1, \dots, f_n)(x_0) \neq 0$, maka $f_1, \dots, f_n$ bebas linier pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan $c_1 f_1(x) + \dots + c_n f_n(x) = 0$ untuk semua $x \in I$. 2. Turunkan $n-1$ kali untuk membentuk sistem homogen $W_{\text{mat}}(x) \mathbf{c} = \mathbf{0}$. 3. Evaluasi di $x_0$. 4. Karena $\det W_{\text{mat}}(x_0) \neq 0$, matriks dapat dibalik sehingga $\mathbf{c} = \mathbf{0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1=x, f_2=e^x$ pada $\mathbb{R}$. $W(x) = xe^x - e^x = (x-1)e^x$. Di $x_0=0$, $W(0)=-1 \neq 0$, maka bebas linier pada $\mathbb{R}$ meskipun $W(1)=0$! Latihan: gunakan Teorema A untuk membuktikan $\{1, \sin x, \cos(2x)\}$ bebas linier dengan mengevaluasi $W$ di $x_0=0$.</p>
  <h4>Batas Cakupan</h4><p>Teorema A tidak menyatakan kebalikannya; $W(x) \equiv 0$ tidak otomatis berarti fungsi umum bergantung linier (lihat Bab 9).</p>
  <h4>Keterkaitan</h4><p>Berangkat dari definisi Bab 7 dan diperkuat khusus untuk solusi $L[y]=0$ pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menolak kebebasan linier hanya karena $W(x)$ bernilai nol di satu titik tertentu seperti $x=1$ pada $(x-1)e^x$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Perlu bagi Fungsi Umum yang Bergantung Linier</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontraposisi Teorema A: jika fungsi umum bergantung linier pada $I$, maka Wronskiannya nol identik di seluruh $I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan kontraposisi Teorema A untuk membuktikan kebebasan linier atau memverifikasi ketergantungan linier [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pernyataan kontraposisi; ketergantungan kolom matriks Wronski untuk setiap $x \in I$; akibat $W(x) \equiv 0$ pada seluruh $I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Akibat: Jika $f_1, \dots, f_n \in C^{n-1}(I)$ bergantung linier pada $I$, maka $W(f_1, \dots, f_n)(x) = 0$ untuk setiap $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Karena ada vektor $\mathbf{c} \neq \mathbf{0}$ sehingga $\sum c_j f_j(x) \equiv 0$, maka setelah diturunkan $n-1$ kali didapat $W_{\text{mat}}(x)\mathbf{c} = \mathbf{0}$ untuk tiap $x \in I$. 2. Sistem homogen memiliki solusi tak trivial sehingga determinannya wajib nol di semua $x \in I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena $\cos(2x) = \cos^2 x - \sin^2 x$, maka $W(\cos(2x), \cos^2 x, \sin^2 x) \equiv 0$ pada $\mathbb{R}$ tanpa perlu menghitung determinan $3\times 3$. Latihan: jelaskan tanpa ekspansi determinan mengapa $W(1, \sinh^2 x, \cosh^2 x) \equiv 0$.</p>
  <h4>Batas Cakupan</h4><p>Implikasi ini hanya satu arah: $W(x) \equiv 0$ tidak selalu kembali ke ketergantungan linier bila fungsi bukan solusi $L[y]=0$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan apa yang gagal di contoh tandingan Peano (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira pernyataan 'jika bergantung linier maka $W \equiv 0$' boleh dibalik secara bebas tanpa hipotesis solusi ODE.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Wronskian Penuh untuk Solusi L[y] = 0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ekuivalensi penuh (jika dan hanya jika) antara kebebasan linier solusi dan Wronskian yang tidak pernah nol pada $I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan teorema dikotomi Wronskian bagi $n$ solusi persamaan linier homogen orde $n$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Bukti arah kebebasan linier $\implies W(x) \neq 0$ untuk semua $x \in I$ menggunakan ketunggalan trivial; dikotomi mutlak ($W \equiv 0$ atau $W(x) \neq 0$ di semua $x \in I$); konsekuensi praktis cukup mengecek satu titik $x_0 \in I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema B: Jika $y_1, \dots, y_n$ adalah solusi $L[y]=0$ pada $I$ dengan $p_k \in C(I)$, maka keduanya ekuivalen: (i) $y_1, \dots, y_n$ bebas linier pada $I$; (ii) $W(y_1, \dots, y_n)(x_0) \neq 0$ untuk suatu $x_0 \in I$; (iii) $W(y_1, \dots, y_n)(x) \neq 0$ untuk setiap $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan semua $p_k \in C(I)$ dan semua $y_j$ solusi $L[y]=0$. 2. Misalkan $W(x_0)=0$; maka ada $\mathbf{c} \neq \mathbf{0}$ dengan $W_{\text{mat}}(x_0)\mathbf{c}=\mathbf{0}$. 3. Definisikan $y = \sum c_j y_j$; maka $y$ solusi $L[y]=0$ dengan $y^{(k)}(x_0)=0$ untuk $k=0,\dots,n-1$. 4. Akibat ketunggalan (Bab 2C), $y \equiv 0$ sehingga bergantung linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y_1, y_2$ solusi $y'' + p(x)y' + q(x)y = 0$ dengan $p, q$ kontinu pada $(-1, 1)$ dan diketahui $W(y_1, y_2)(0) = 5$, maka pasti $W(y_1, y_2)(x) \neq 0$ untuk seluruh $x \in (-1, 1)$. Latihan: buktikan bahwa jika dua solusi $y_1, y_2$ memiliki nol bersama di titik biasa $x_0$, maka keduanya pasti bergantung linier.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila $y_1, \dots, y_n$ merupakan solusi dari persamaan homogen yang sama pada interval bebas singularitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak teori Bab 5 sampai 8 dan akan diperkuat secara kuantitatif oleh Identitas Abel (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan dikotomi Teorema B pada fungsi yang bukan solusi persamaan diferensial yang sama (seperti $x$ dan $e^x$ yang memiliki $W(1)=0$ tetapi $W(0)=-1$).</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Titik Nol Solusi (Akibat Langsung)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fakta geometris bahwa dua solusi bebas linier persamaan orde dua tidak dapat memiliki nol yang sama ataupun titik ekstrim bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Teorema B untuk menganalisis letak titik nol dan titik kritis dua solusi bebas linier [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pembuktian dua solusi bebas linier tidak mungkin sama-sama nol di titik biasa $x_0$; tidak mungkin sama-sama memiliki $y'(x_0)=0$; tidak mungkin bersinggungan di $x_0$; sketsa awal menuju teorema pemisahan Sturm.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n=2$, $W(y_1, y_2)(x_0) = y_1(x_0)y_2'(x_0) - y_1'(x_0)y_2(x_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi kondisi $y_1(x_0)=y_2(x_0)=0$ ke rumus $W(x_0)$; diperoleh $W(x_0)=0$. 2. Terapkan Teorema B untuk menyimpulkan ketergantungan linier. 3. Lakukan hal serupa untuk kondisi $y_1'(x_0)=y_2'(x_0)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua solusi bebas linier $y'' + y = 0$ adalah $\cos x$ dan $\sin x$. Keduanya tidak pernah nol pada $x$ yang sama dan puncak $\cos x$ ($x=0$) terjadi saat $\sin x=0$, sehingga $W(0)=1$. Latihan: buktikan bahwa jika dua solusi persamaan orde dua sama-sama memiliki titik maksimum lokal di $x_0 \in I$, keduanya pasti saling berkelipatan.</p>
  <h4>Batas Cakupan</h4><p>Teorema pemisahan Sturm penuh (bahwa di antara dua nol berurutan $y_1$ terdapat tepat satu nol $y_2$) dibahas singkat dan dirujuk ke rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan arti geometris Wronskian terhadap grafik solusi.</p>
  <h4>Kesalahan umum</h4><p>Mengira grafik dua solusi bebas linier tidak boleh berpotongan; yang dilarang adalah bersinggungan (memiliki $y_1=y_2$ dan $y_1'=y_2'$ di titik yang sama) atau nol bersama.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Kesalahan Logika antara Fungsi Umum dan Solusi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum matriks keputusan logis empat kuadran agar pembaca tidak mencampur Teorema A dan Teorema B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dengan tepat kesimpulan yang sah dari hasil uji Wronskian berdasarkan status fungsi (umum versus solusi ODE) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tabel logis $W(x_0) \neq 0$, $W(x_0)=0$ tapi $W \not\equiv 0$, dan $W \equiv 0$ pada fungsi umum versus solusi $L[y]=0$; prosedur pengecekan prasyarat sebelum menyimpulkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Status uji Wronskian ditentukan oleh kombinasi dua hal: (1) apakah fungsi diketahui solusi $L[y]=0$ dengan $p_k \in C(I)$, dan (2) perilaku $W(x)$ di $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika $W(x_0) \neq 0$ di suatu $x_0 \in I$: bebas linier (baik umum maupun solusi). 2. Jika $W(x_0)=0$ tetapi $W(x_1) \neq 0$: bebas linier, dan pasti BUKAN solusi ODE linier orde $n$ berkoefisien kontinu di $I$. 3. Jika $W \equiv 0$: bergantung linier bila solusi $L[y]=0$; belum tentu bila fungsi umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f_1=x^2, f_2=x^3$ pada $(-1,1)$, $W(x) = x^4$. Karena $W(1)=1 \neq 0$, bebas linier; namun karena $W(0)=0$, tidak ada ODE $y''+p(x)y'+q(x)y=0$ berkoefisien kontinu di $(-1,1)$ yang memiliki $x^2$ dan $x^3$ sekaligus sebagai solusi! Latihan: tentukan apakah $f_1=e^x$ dan $f_2=\sin x$ dapat keduanya menjadi solusi ODE orde dua berkoefisien kontinu pada $(0, 2\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan ke persamaan berkoefisien singular di mana $W(0)=0$ memang mungkin terjadi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan aturan keputusan praktis dan langsung membuka Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji $W(0)=0$ lalu menyatakan $x^2$ dan $x^3$ bergantung linier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Paradoks Wronski Nol dan Contoh Tandingan Peano</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh mengapa fungsi yang bebas linier di $C^{n-1}(I)$ masih bisa memiliki Wronskian nol identik di seluruh interval $I$, beserta syarat tambahan (analitisitas) yang menutup celah tersebut.</p>
  <details>
  <summary><h3>A. Konstruksi Contoh Tandingan Peano: x^2 dan x|x|</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pasangan fungsi $C^1(\mathbb{R})$ paling terkenal yang bebas linier tetapi memiliki $W(x) \equiv 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa $f_1(x)=x^2$ dan $f_2(x)=x|x|$ termasuk $C^1(\mathbb{R})$, bebas linier pada $\mathbb{R}$, namun memenuhi $W(f_1, f_2)(x) = 0$ untuk setiap $x \in \mathbb{R}$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan keterdiferensialan kontinu $f_2'(x) = 2|x|$; ketiadaan turunan kedua $f_2''(0)$; perhitungan $W(x)=0$ di $x \gt 0$, $x \lt 0$, dan $x = 0$; bukti kebebasan linier pada $\mathbb{R}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan Peano: $f_1(x) = x^2$ dan $f_2(x) = x|x|$ pada $I = (-\infty, \infty)$. Keduanya berada di $C^1(\mathbb{R})$ tetapi $f_2 \notin C^2(\mathbb{R})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $f_2'(x) = 2x$ untuk $x \ge 0$ dan $-2x$ untuk $x \lt 0$, sehingga $f_2'(x)=2|x|$ kontinu di $0$. 2. Untuk $x \ge 0$, $W(x) = x^2(2x) - (2x)(x^2) = 0$. 3. Untuk $x \lt 0$, $W(x) = x^2(-2x) - (2x)(-x^2) = 0$. 4. Uji $c_1 x^2 + c_2 x|x| = 0$ di $x=1$ dan $x=-1$: didapat $c_1+c_2=0$ dan $c_1-c_2=0$, maka $c_1=c_2=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $I=(-1,1)$, pasangan Peano memenuhi $W(x) \equiv 0$ sekaligus bebas linier. Hal ini memperlihatkan batas pasti dari Teorema A di Bab 8. Latihan: tunjukkan bahwa $g_1(x)=x^3$ dan $g_2(x)=x^2|x|$ adalah contoh tandingan serupa yang bahkan lebih mulus, yakni di $C^2(\mathbb{R})$.</p>
  <h4>Batas Cakupan</h4><p>Contoh tandingan ini tidak berlaku untuk $f_1, f_2$ yang keduanya merupakan solusi satu persamaan homogen berkoefisien kontinu di $\mathbb{R}$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung alasan mengapa Subbab 8B memerlukan hipotesis $y_1, y_2$ sebagai solusi ODE.</p>
  <h4>Kesalahan umum</h4><p>Mengira $f_2(x)=x|x|$ tidak terdiferensialkan di $x=0$ (yang tidak ada adalah $f_2''(0)$).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Pasangan Peano Gagal Menjadi Solusi ODE Berkoefisien Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontradiksi yang muncul bila mencoba memaksa $x^2$ dan $x|x|$ memenuhi $y'' + p(x)y' + q(x)y = 0$ dengan $p, q$ kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara langsung bahwa pasangan Peano bukan solusi persamaan linier orde dua berkoefisien kontinu pada $(-1, 1)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pembentukan persamaan Cauchy-Euler $x^2 y'' - 2xy' + 2y = 0$; singularitas $p(x)=-2/x, q(x)=2/x^2$ di $x=0$; ketiadaan $f_2''(0)$; rekonsiliasi dengan Teorema B.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan yang dipenuhi $f_1$ dan $f_2$ di $\mathbb{R} \setminus \{0\}$ adalah $y'' - \frac{2}{x}y' + \frac{2}{x^2}y = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y_1=x^2$ ke $y''+py'+qy=0$ memberi $2 + 2xp + x^2 q = 0$. 2. Substitusi $y_2=x|x|$ untuk $x \lt 0$ memberi $-2 - 2xp - x^2 q = 0$ (identik untuk $x \neq 0$). 3. Di $x=0$, $f_2''(0)$ tidak ada sehingga tidak dapat memenuhi bentuk baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika terdapat $p, q$ kontinu di $(-1,1)$ sehingga $f_1, f_2$ keduanya solusi, maka karena $W(0)=0$, Teorema B memaksa keduanya bergantung linier; kontradiksi dengan bukti Subbab 9A! Latihan: cari ODE orde dua yang dipenuhi $x^3$ dan $x^2|x|$ untuk $x \neq 0$ dan periksa singularitasnya di $x=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori persamaan diferensial dengan solusi distribusi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dengan analisis singularitas di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap contoh tandingan Peano meruntuhkan Teorema Wronskian untuk solusi persamaan linier.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Tandingan Tak Terbatas Halus di C^infty</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa menaikkan kehalusan ke $C^\infty(I)$ pun belum cukup untuk membuat $W \equiv 0 \implies$ bergantung linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun pasangan fungsi $C^\infty(\mathbb{R})$ dengan penyangga terpisah yang bebas linier namun memenuhi $W(x) \equiv 0$ [S3].</p>
  <h4>Poin bahasan</h4><p>Fungsi benjol klasik $e^{-1/x^2}$ untuk $x \gt 0$; pemisahan penyangga pada $(-\infty, 0)$ dan $(0, \infty)$; produk $f_1(x) f_2'(x) \equiv 0$; pembuktian $W(f_1, f_2) \equiv 0$ dan kebebasan linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan $f_1(x) = e^{-1/x^2}$ untuk $x \gt 0$ (dan $0$ untuk $x \le 0$) serta $f_2(x) = e^{-1/x^2}$ untuk $x \lt 0$ (dan $0$ untuk $x \ge 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada setiap titik $x \in \mathbb{R}$, setidaknya satu dari $f_1(x), f_2(x)$ dan turunannya bernilai nol. 2. Karena itu salah satu kolom matriks Wronski selalu vektor nol di setiap $x$, sehingga $W(x) \equiv 0$. 3. Uji $c_1 f_1 + c_2 f_2 \equiv 0$ di $x=1$ dan $x=-1$ memberi $c_1=c_2=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $I=\mathbb{R}$, kedua fungsi ini anggota $C^\infty(\mathbb{R})$, bebas linier, tetapi $W(x)=0$ di semua titik real. Latihan: konstruksikan tiga fungsi $C^\infty(\mathbb{R})$ yang bebas linier namun memiliki $W(f_1, f_2, f_3) \equiv 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rinci bahwa semua turunan $e^{-1/x^2}$ menuju $0$ saat $x \to 0^+$ dirujuk ke cabang Kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas paling tajam dari Teorema A dan memotivasi syarat analitisitas di Subbab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengganti syarat $C^{n-1}(I)$ dengan $C^\infty(I)$ sudah cukup untuk membalik Teorema A.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Bocher untuk Fungsi Analitik Real</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan syarat paling terkenal di luar konteks ODE yang memulihkan ekuivalensi Wronskian nol identik dengan ketergantungan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat analitisitas real (teorema Bocher) yang menjamin $W(f_1, \dots, f_n) \equiv 0 \implies$ bergantung linier [S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan $C^\infty(I)$ dan analitik real $C^\omega(I)$; pernyataan teorema Bocher; peran ekspansi deret Taylor lokal; mengapa contoh $e^{-1/x^2}$ bukan analitik di $x=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Bocher: Jika $f_1, \dots, f_n$ adalah fungsi analitik real pada interval terbuka $I$, maka $W(f_1, \dots, f_n)(x) \equiv 0$ pada $I$ jika dan hanya jika $f_1, \dots, f_n$ bergantung linier pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh $f_j$ memiliki deret Taylor yang konvergen ke fungsi di sekitar setiap titik $I$ (misalnya polinomial, eksponensial, $\sin, \cos$). 2. Hitung $W(f_1, \dots, f_n)(x)$. 3. Jika $W \equiv 0$ di seluruh $I$, barulah boleh menyimpulkan ketergantungan linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial $p_1(x), p_2(x), p_3(x)$ bersifat analitik di $\mathbb{R}$, sehingga $W(p_1, p_2, p_3) \equiv 0$ pasti berarti ketiganya bergantung linier. Latihan: jelaskan mengapa teorema Bocher tidak dapat diterapkan pada fungsi benjol Subbab 9C.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap teorema Bocher menggunakan teori fungsi kompleks / identitas deret diposisikan sebagai bacaan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan gambaran penuh tentang kapan $W \equiv 0$ setara dengan ketergantungan linier.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua fungsi di $C^\infty(I)$ otomatis analitik real.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Praktis: Kapan W = 0 Boleh Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa verifikasi singkat untuk menghindari klaim keliru dalam soal pembuktian dan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit argumen yang menggunakan $W \equiv 0$ dan memperbaiki kesimpulan yang tidak sah [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan apakah fungsi adalah solusi $L[y]=0$ dengan $p_k \in C(I)$; pengecekan apakah fungsi bersifat analitik pada $I$; langkah alternatif melalui substitusi titik ketika keduanya tidak terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan aman uji $W \equiv 0$: kesimpulan 'bergantung linier' sah bila dipenuhi minimal satu dari (a) semua fungsi solusi $L[y]=0$ berkoefisien kontinu pada $I$, atau (b) semua fungsi analitik real pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $W(x)$. 2. Bila $W(x_0) \neq 0$ di suatu titik, berhenti: pasti bebas linier. 3. Bila $W(x) \equiv 0$, periksa kondisi (a) atau (b). 4. Bila gagal keduanya, uji langsung $c_1 f_1 + \dots + c_n f_n = 0$ di titik-titik uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberi fungsi $f_1=1, f_2=x, f_3=|x|$ pada $(-1,1)$ yang tidak memenuhi (a) maupun (b). Uji langsung $c_1 + c_2 x + c_3|x| = 0$ di $x=0, 1, -1$ langsung membuktikan $c_1=c_2=c_3=0$ (bebas linier), walau $W$ tak terdefinisi di $x=0$. Latihan: audit klaim 'karena $W(x^2, x|x|) \equiv 0$ pada $\mathbb{R}$, maka keduanya bergantung linier'.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini dikhususkan untuk analisis ruang solusi klasik di domain real $I$.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan kualitatif Wronskian dan membuka bahasan kuantitatif Identitas Abel di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan domain saat menerapkan uji cepat Wronskian pada soal fungsi sepotong-sepotong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Identitas Abel untuk Persamaan Orde Dua dan Orde Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan Identitas Abel (rumus Liouville-Ostrogradsky) yang menghitung bentuk eksak Wronskian langsung dari koefisien $p_{n-1}(x)$ tanpa perlu mengetahui satu pun solusinya.</p>
  <details>
  <summary><h3>A. Penurunan Identitas Abel untuk Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial orde satu $W' + p(x)W = 0$ untuk Wronskian dua solusi persamaan orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan membuktikan Identitas Abel $W(x) = C \exp(-\int p(x)\,dx)$ untuk persamaan linier orde dua [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Persamaan baku $y'' + p(x)y' + q(x)y = 0$; substitusi $y_1'', y_2''$ ke $W' = y_1 y_2'' - y_1'' y_2$; penghapusan suku $q(x)y_1 y_2$; integrasi persamaan terpisah orde satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Abel (orde dua): Jika $y_1, y_2$ solusi $y'' + p(x)y' + q(x)y = 0$ dengan $p, q \in C(I)$, maka $W(y_1, y_2)(x) = W(x_0) \exp\!\left(-\int_{x_0}^{x} p(t)\,dt\right)$ untuk setiap $x, x_0 \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $W' = y_1 y_2'' - y_1'' y_2$. 2. Substitusi $y_j'' = -p y_j' - q y_j$. 3. Sederhanakan: suku $q(x)(y_1 y_2 - y_1 y_2)=0$, tersisa $W' = -p(x)(y_1 y_2' - y_1' y_2) = -p(x)W$. 4. Integrasikan dari $x_0$ ke $x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + \frac{2}{x}y' + y = 0$ untuk $x \gt 0$, $p(x)=2/x$. Tanpa menyelesaikan persamaan, $W(x) = C \exp(-2\ln x) = C x^{-2}$. Jika $W(1)=3$, maka $W(x)=3/x^2$. Latihan: tentukan $W(x)$ (hingga konstanta pengali) untuk persamaan Bessel orde $\nu$: $x^2 y'' + xy' + (x^2 - \nu^2)y = 0$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya sah setelah persamaan dinormalisasi sehingga koefisien $y''$ bernilai tepat $1$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif dikotomi Teorema B (Bab 8) karena fungsi eksponensial tidak pernah bernilai nol.</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien $a_1(x)$ sebelum membagi dengan $a_2(x)$, atau melupakan tanda minus pada $-\int p(t)\,dt$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Kuantitatif Dikotomi Wronskian via Abel</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana faktor $\exp(-\int p)$ membuat Wronskian tidak mungkin berubah tanda atau menyentuh nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Identitas Abel untuk menyimpulkan tanda dan kekontinuan $W(x)$ di seluruh interval $I$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Positivitas ketat eksponensial real $e^u \gt 0$; implikasi $W(x_0)=0 \implies W(x) \equiv 0$; implikasi $W(x_0) \gt 0 \implies W(x) \gt 0$ untuk semua $x \in I$; ketergantungan tanda hanya pada $W(x_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\exp\bigl(-\int_{x_0}^x p(t)\,dt\bigr) \gt 0$ untuk semua $x \in I$, maka $\operatorname{sgn}(W(x)) = \operatorname{sgn}(W(x_0))$ untuk setiap $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $p \in C(I)$ agar integral tentu terdefinisi di seluruh $I$. 2. Evaluasi $W(x_0)$. 3. Simpulkan apakah $W(x)$ positif di seluruh $I$, negatif di seluruh $I$, atau nol identik di seluruh $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y_1, y_2$ solusi $y'' + e^x y' - x^2 y = 0$ pada $\mathbb{R}$ dan $W(0) = -2$, maka $W(x) \lt 0$ untuk semua $x \in \mathbb{R}$, bahkan menuju $0^-$ saat $x \to +\infty$ namun tidak pernah mencapai $0$. Latihan: jelaskan mengapa dua solusi $y'' + \sin(x)y' + y = 0$ tidak dapat memiliki $W(0)=1$ dan $W(\pi)=-1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin $W(x)$ menjauhi nol secara seragam di batas interval terbuka (misalnya $C x^{-2} \to 0$ saat $x \to \infty$).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Subbab 10C untuk kasus orde tinggi $n$.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari $W(x) \to 0$ saat $x \to \infty$ bahwa solusi menjadi bergantung linier pada interval terhingga.</p>
  </details>
  <details>
  <summary><h3>C. Perluasan ke Orde Tinggi (Rumus Abel-Liouville-Ostrogradsky)</h3></summary>
  <p><strong>Catatan:</strong> Memperumum Identitas Abel ke persamaan diferensial linier homogen orde $n$ sebarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menghitung Wronskian persamaan linier homogen orde $n$ hanya dari koefisien $p_{n-1}(x)$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Penggunaan turunan determinan dari Subbab 7E; substitusi $y_j^{(n)} = -\sum_{k=0}^{n-1} p_k y_j^{(k)}$ ke baris terakhir; penghapusan semua suku $k \le n-2$ karena kembar dengan baris atas; penyisaan $W' = -p_{n-1}(x) W$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Abel-Liouville-Ostrogradsky: Untuk $n$ solusi persamaan baku $y^{(n)} + p_{n-1}(x)y^{(n-1)} + \dots + p_0(x)y = 0$ pada $I$, berlaku $W(x) = W(x_0) \exp\!\left(-\int_{x_0}^{x} p_{n-1}(t)\,dt\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Normalisasi persamaan ke bentuk baku agar koefisien $y^{(n)}$ tepat $1$. 2. Identifikasi koefisien $p_{n-1}(x)$ dari turunan kedua tertinggi $y^{(n-1)}$. 3. Abaikan seluruh koefisien lain $p_{n-2}, \dots, p_0$. 4. Hitung $W(x) = W(x_0) \exp(-\int_{x_0}^x p_{n-1}(t)\,dt)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x y^{(4)} - 3 y''' + x^2 y' - 5y = 0$ ($x \gt 0$), bentuk baku memberi $p_3(x) = -3/x$. Maka $W(x) = C \exp(\int \frac{3}{x}\,dx) = C x^3$. Latihan: cari bentuk $W(x)$ untuk $y''' - 4y'' + 7y' - 2y = 0$ dan cocokkan dengan hasil Vandermonde $e^{(r_1+r_2+r_3)x}$ (Bab 7D).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk solusi homogen dari persamaan berkoefisien kontinu di $I$.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat jumlah akar Vieta ($r_1+\dots+r_n = -p_{n-1}$) dengan koefisien konstan dan menyiapkan Bab 13 (reduksi orde).</p>
  <h4>Kesalahan umum</h4><p>Mengambil koefisien $p_0(x)$ alih-alih $p_{n-1}(x)$ pada persamaan orde tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menemukan Solusi Kedua Melalui Identitas Abel</h3></summary>
  <p><strong>Catatan:</strong> Memakai persamaan $y_1 y_2' - y_1' y_2 = W(x)$ sebagai metode langsung membangun solusi kedua dari satu solusi diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Identitas Abel untuk menurunkan rumus solusi kedua $y_2(x)$ dari satu solusi tak nol $y_1(x)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembagian $y_1 y_2' - y_1' y_2 = W(x)$ dengan $y_1^2$; pengenalan turunan hasil bagi $(y_2/y_1)' = W(x)/y_1^2$; integrasi satu kali untuk memperoleh $y_2(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Abel untuk solusi kedua: $y_2(x) = y_1(x) \int \frac{e^{-\int p(t)\,dt}}{[y_1(x)]^2}\,dx$ pada subinterval tempat $y_1(x) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $y_1(x)$ solusi homogen tak nol pada subinterval $J \subseteq I$. 2. Hitung $W(x) = e^{-\int p(x)\,dx}$ (konstanta diambil $1$). 3. Tulis $(y_2/y_1)' = W(x)/y_1(x)^2$. 4. Integrasikan dan kalikan dengan $y_1(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 2y' + y = 0$ dengan $y_1 = e^x$ dan $p(x)=-2$, didapat $W(x)=e^{2x}$. Maka $(y_2/y_1)' = e^{2x}/e^{2x} = 1$, sehingga $y_2/y_1 = x$ dan $y_2 = x e^x$. Latihan: gunakan rumus ini untuk mencari solusi kedua $x^2 y'' - 3xy' + 4y = 0$ ($x \gt 0$) dari $y_1 = x^2$.</p>
  <h4>Batas Cakupan</h4><p>Rumus tertutup integral tunggal ini khusus untuk orde dua; untuk orde $n \ge 3$ digunakan teknik reduksi orde umum di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi versi ringkas dan langsung bagi Bab 13 (reduksi orde).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $y_1^2$ sebelum mengintegrasikan atau tetap memakai interval yang melewati titik nol $y_1(x)=0$.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Khusus Bentuk Self-Adjoint dan Wronskian Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi $p_{n-1}(x) \equiv 0$ yang menghasilkan Wronskian konstan serta hubungannya dengan bentuk normal persamaan orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali persamaan dengan Wronskian konstan dan memeriksa keakuratan solusi melalui nilai konstan $W(x)$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Kondisi $p_{n-1}(x) \equiv 0 \implies W(x) = \text{konstan}$; contoh persamaan getaran harmonik $y''+q(x)y=0$; bentuk normal (penghilangan suku $y'$); bentuk Sturm-Liouville $(r(x)y')' + q(x)y = 0$ dengan $r(x)W(x) = \text{konstan}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada persamaan bentuk Sturm-Liouville $(r(x)y')' + q(x)y = 0$ dengan $r \in C^1(I), r(x) \neq 0$, kuantitas $r(x) W(y_1, y_2)(x)$ bernilai konstan pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk $y'' + q(x)y = 0$, periksa $p_1(x)=0$, sehingga $W(x)$ wajib konstan. 2. Untuk $(ry')' + qy = 0$, tulis $p_1(x) = r'(x)/r(x)$, maka $W(x) = C / r(x)$ atau $r(x)W(x) = C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan Legendre $(1-x^2)y'' - 2xy' + \ell(\ell+1)y = 0$ pada $(-1,1)$, bentuk Sturm-Liouville-nya adalah $((1-x^2)y')' + \ell(\ell+1)y = 0$, sehingga $W(x) = C/(1-x^2)$. Latihan: verifikasi bahwa $W(\cos(x^2), \sin(x^2)) = 2x$ konsisten dengan identitas Abel persamaan $y'' - \frac{1}{x}y' + 4x^2 y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan nilai eigen dan keortogonalan Sturm-Liouville diserahkan ke rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menyediakan pemeriksaan silang cepat bagi perhitungan manual Wronskian pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan $W(x)$ konstan pada persamaan $y'' + \alpha y' + \beta y = 0$ padahal $\alpha \neq 0$.</p>
  </details>
  <details>
  <summary><h3>F. Rekonstruksi Koefisien Persamaan dari Himpunan Dasar Solusi</h3></summary>
  <p><strong>Catatan:</strong> Membalik masalah: menggunakan determinan Wronski orde $(n+1)$ untuk menemukan persamaan linier homogen unik yang dimiliki oleh $n$ fungsi bebas linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi persamaan diferensial linier homogen orde $n$ dari $n$ fungsi bebas linier $y_1, \dots, y_n$ melalui determinan Wronski diperluas [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Penyusunan $W(y_1, \dots, y_n, y)(x) = 0$; ekspansi sepanjang kolom terakhir yang memuat $y, y', \dots, y^{(n)}$; normalisasi agar koefisien $y^{(n)}$ adalah $1$; syarat $W(y_1, \dots, y_n)(x) \neq 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan rekonstruksi: $W(y_1, \dots, y_n, y)(x) = 0$, yang setelah dibagi dengan koefisien $y^{(n)}$ yaitu $W(y_1, \dots, y_n)(x)$ menghasilkan bentuk baku unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $W(y_1, \dots, y_n)(x) \neq 0$ pada $I$. 2. Tulis matriks $(n+1) \times (n+1)$ dengan kolom $y_1, \dots, y_n, y$. 3. Set determinannya sama dengan $0$. 4. Bagi dengan $W(y_1, \dots, y_n)(x)$ untuk memperoleh bentuk baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $y_1=x, y_2=x^2$ ($x \neq 0$), $W(x, x^2, y) = \det\begin{bmatrix}x&x^2&y\\1&2x&y'\\0&2&y''\end{bmatrix} = x^2 y'' - 2xy' + 2y = 0$. Latihan: rekonstruksi persamaan orde dua yang memiliki himpunan dasar solusi $\{e^x, x\}$ dan identifikasi titik singular bentuk bakunya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rekonstruksi persamaan homogen; titik nol $W(y_1, \dots, y_n)$ akan menjadi titik singular persamaan hasil rekonstruksi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan tautan balik ke konstruksi ruang solusi umum di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan fungsi $y_1, y_2$ yang memiliki $W(x_0)=0$ lalu mengira persamaan hasil rekonstruksi bebas singularitas di $x_0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Himpunan Dasar Solusi dan Konstruksi Solusi Umum Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan teori dimensi dan Wronskian menjadi konsep operasional Himpunan Dasar Solusi (HDS) untuk menuliskan solusi umum homogen secara sah.</p>
  <details>
  <summary><h3>A. Definisi Himpunan Dasar Solusi (HDS)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat tepat yang harus dipenuhi sekumpulan fungsi agar sah disebut Himpunan Dasar Solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketiga syarat agar $\{y_1, \dots, y_n\}$ menjadi HDS bagi persamaan linier homogen orde $n$ pada interval $I$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Syarat 1: setiap $y_j$ memenuhi $L[y_j]=0$ pada $I$; Syarat 2: jumlah fungsi tepat $n$ (sama dengan orde ODE); Syarat 3: $W(y_1, \dots, y_n)(x_0) \neq 0$ pada satu titik $x_0 \in I$; keberadaan HDS dijamin oleh Bab 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan $\{y_1, \dots, y_n\}$ disebut Himpunan Dasar Solusi (fundamental set of solutions) dari $L[y]=0$ pada $I$ jika setiap $y_j$ adalah solusi $L[y]=0$ pada $I$ dan himpunan tersebut bebas linier pada $I$ (setara dengan $W(x_0) \neq 0$ untuk suatu $x_0 \in I$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi setiap $y_j$ ke $L[y]=0$ dan pastikan identik nol pada $I$. 2. Pastikan cacah fungsi $n$ sama dengan orde tertinggi persamaan. 3. Pilih satu titik mudah $x_0 \in I$ dan hitung $W(y_1, \dots, y_n)(x_0)$. 4. Jika tak nol, sah disebut HDS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''' - y' = 0$ pada $\mathbb{R}$, cek $\{1, e^x, e^{-x}\}$. Semua memenuhi $y''' - y' = 0$, jumlahnya $3$, dan $W(0) = \det\begin{bmatrix}1&1&1\\0&1&-1\\0&1&1\end{bmatrix} = 2 \neq 0$. Maka ini HDS. Latihan: verifikasi apakah $\{e^{2x}, e^{-2x}, \cosh(2x)\}$ adalah HDS untuk $y''' - 4y' = 0$.</p>
  <h4>Batas Cakupan</h4><p>HDS tidak unik; ada tak berhingga banyaknya HDS berbeda untuk persamaan yang sama (lihat Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak dari Bab 5 sampai 10 dan dipakai langsung di Bab 12 sampai 19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah substitusi ke $L[y]=0$ dan hanya menguji $W(x_0) \neq 0$.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Solusi Umum Homogen dari HDS</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa setiap solusi persamaan homogen pada $I$ dapat dinyatakan secara tunggal sebagai kombinasi linier HDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan solusi umum homogen $y_h(x) = \sum_{j=1}^n c_j y_j(x)$ dan membuktikan kelengkapan serta ketunggalan koefisiennya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian solusi umum (memuat seluruh solusi pada $I$); ketunggalan konstanta $(c_1, \dots, c_n)$ untuk tiap solusi spesifik; pembedaan solusi umum versus satu solusi khusus homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\{y_1, \dots, y_n\}$ HDS pada $I$, maka solusi umum homogen adalah $y_h(x) = c_1 y_1(x) + c_2 y_2(x) + \dots + c_n y_n(x)$ dengan $c_1, \dots, c_n \in \mathbb{R}$ konstanta sembarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan HDS terverifikasi pada $I$. 2. Ambil sembarang solusi $\phi$ dan titik $x_0 \in I$. 3. Selesaikan sistem linier $W_{\text{mat}}(x_0)\mathbf{c} = \Phi_{x_0}(\phi)$ yang memiliki solusi unik karena $W(x_0) \neq 0$. 4. Oleh ketunggalan MNA (Bab 2), $\phi(x) \equiv \sum c_j y_j(x)$ di seluruh $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + 4y = 0$, HDS $\{\cos(2x), \sin(2x)\}$ menghasilkan $y_h(x) = c_1\cos(2x) + c_2\sin(2x)$. Solusi $\phi(x) = 5\cos(2x - \pi/3)$ termuat dengan koefisien unik $c_1 = \frac{5}{2}, c_2 = \frac{5\sqrt{3}}{2}$. Latihan: nyatakan $y(x) = \sinh(x+1)$ sebagai kombinasi linier HDS $\{e^x, e^{-x}\}$ dari $y''-y=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh menghilangkan domain $I$ ketika menyatakan suatu bentuk sebagai solusi umum.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kerangka kerja bagi pemasangan syarat awal (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyebut $c_1 \cosh x + c_2 e^x + c_3 e^{-x}$ sebagai solusi umum $y''-y=0$ padahal terdapat kelebihan satu konstanta yang redundan.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Himpunan Solusi Redundan atau Tidak Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan akibat terlalu sedikit solusi ($m \lt n$) dari redundansi akibat ketergantungan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dan memperbaiki kandidat solusi umum yang kurang lengkap atau mengandung fungsi redundan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Gejala $m \lt n$ (tidak bisa memenuhi seluruh syarat awal); gejala $m = n$ tapi $W \equiv 0$ (kehilangan minimal satu arah solusi); prosedur memangkas fungsi redundan dan menggantinya dengan solusi bebas linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan solusi disebut tidak lengkap jika $\operatorname{span}\{y_1, \dots, y_m\} \subsetneq S_H$, dan redundan jika salah satu elemennya merupakan kombinasi linier elemen lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung peringkat (rank) matriks Wronski di titik biasa $x_0$. 2. Bila $\operatorname{rank} \lt n$, identifikasi kolom bebas linier sebagai inti HDS. 3. Bangun $n - \operatorname{rank}$ solusi tambahan yang bebas linier (misalnya lewat reduksi orde di Bab 13).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kandidat $\{1, \sin^2 x, \cos^2 x\}$ untuk $y''' + 4y' = 0$ memiliki $n=3$ fungsi tetapi $\cos^2 x = 1 - \sin^2 x$, sehingga peringkatnya hanya $2$. Solusi $\sin(2x)$ hilang! Latihan: periksa apakah $\{e^x, e^{-x}, \sinh x\}$ lengkap untuk $y''' - y' = 0$; jika tidak, perbaiki menjadi HDS.</p>
  <h4>Batas Cakupan</h4><p>Analisis peringkat numerik matriks Wronski berskala besar dibahas di luar cakupan buku teori dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan metode reduksi orde (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira mengganti satu fungsi dengan penjumlahan dua fungsi sebelumnya memperbesar dimensi rentang.</p>
  </details>
  <details>
  <summary><h3>D. Representasi Kompleks versus Representasi Real</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengubah HDS bernilai kompleks menjadi HDS bernilai real tanpa mengubah dimensi ruang solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi pasangan konjugat kompleks $\{e^{(\alpha+i\beta)x}, e^{(\alpha-i\beta)x}\}$ menjadi pasangan real $\{e^{\alpha x}\cos(\beta x), e^{\alpha x}\sin(\beta x)\}$ dengan verifikasi Wronskian [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pasangan konjugat kompleks pada persamaan berkoefisien real; matriks transisi $\begin{bmatrix}1/2 & 1/2 \\ 1/(2i) & -1/(2i)\end{bmatrix}$; bukti kebebasan linier pasangan real dari $W = \beta e^{2\alpha x} \neq 0$ untuk $\beta \neq 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\beta \neq 0$, pasangan real $u(x) = e^{\alpha x}\cos(\beta x)$ dan $v(x) = e^{\alpha x}\sin(\beta x)$ memiliki Wronskian $W(u,v)(x) = \beta e^{2\alpha x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan koefisien ODE seluruhnya real. 2. Gunakan sifat faktor bersama (Bab 7C) dengan faktor $e^{\alpha x}$. 3. Hitung $W(\cos(\beta x), \sin(\beta x)) = \beta$. 4. Simpulkan $W(u,v) = \beta e^{2\alpha x} \neq 0$ selama $\beta \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' - 2y' + 10y = 0$, akar kompleks $1 \pm 3i$ memberi solusi real $e^x\cos(3x)$ dan $e^x\sin(3x)$ dengan $W = 3e^{2x} \neq 0$. Latihan: hitung $W(x^2\cos(\ln x), x^2\sin(\ln x))$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila $\beta = 0$ (karena $\sin 0 = 0$ yang membuat Wronskian nol; perlu faktor pengali $x$).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 4C (superposisi kompleks) dengan studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $e^{\alpha x}\cos(\beta x)$, $e^{\alpha x}\sin(\beta x)$, dan $e^{(\alpha+i\beta)x}$ sekaligus sebagai tiga elemen HDS.</p>
  </details>
  <details>
  <summary><h3>E. Katalog Ringkas HDS Dasar yang Sering Muncul</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan referensi cepat HDS baku untuk kelas persamaan orde dua dan tiga beserta nilai Wronskiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali langsung HDS baku dan rumus Wronskian pasangannya untuk pengecekan cepat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pasangan eksponensial berbeda $\{e^{r_1 x}, e^{r_2 x}\}$; akar kembar $\{e^{rx}, xe^{rx}\}$; akar kompleks $\{e^{\alpha x}\cos(\beta x), e^{\alpha x}\sin(\beta x)\}$; polinomial $\{1, x, \dots, x^{n-1}\}$; Cauchy-Euler $\{x^{r_1}, x^{r_2}\}$ dan $\{x^r, x^r\ln x\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel rujukan cepat pasangan HDS dan Wronskiannya pada interval $I$ yang sesuai (seluruh $\mathbb{R}$ untuk konstan, $(0,\infty)$ untuk Cauchy-Euler).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. $W(e^{r_1 x}, e^{r_2 x}) = (r_2 - r_1)e^{(r_1+r_2)x}$. 2. $W(e^{rx}, xe^{rx}) = e^{2rx}$. 3. $W(e^{\alpha x}\cos(\beta x), e^{\alpha x}\sin(\beta x)) = \beta e^{2\alpha x}$. 4. $W(x^r, x^r\ln x) = x^{2r-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''' = 0$, HDS $\{1, x, x^2\}$ memiliki $W = 2$ (konstan, cocok dengan $p_2 = 0$). Latihan: cocokkan rumus $W(x^r, x^r\ln x) = x^{2r-1}$ terhadap Identitas Abel persamaan $x^2 y'' + (1-2r)xy' + r^2 y = 0$.</p>
  <h4>Batas Cakupan</h4><p>HDS Cauchy-Euler dalam katalog ini berlaku pada $(0,\infty)$; perluasan ke $(-\infty, 0)$ memakai $|x|$.</p>
  <h4>Keterkaitan</h4><p>Menjadi modal praktis bagi Bab 12, Bab 17, dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan faktor pengali $x$ (untuk koefisien konstan) dengan faktor pengali $\ln x$ (untuk Cauchy-Euler).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Masalah Nilai Awal Orde n dan Keterbalikan Matriks Wronski</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan pemasangan $n$ syarat awal ke dalam sistem linier $W_{\text{mat}}(x_0)\mathbf{c} = \mathbf{y}_0$ dan menunjukkan mengapa Wronskian tak nol menjamin tepat satu solusi.</p>
  <details>
  <summary><h3>A. Penyusunan Sistem Linier Syarat Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah $n$ syarat awal $y^{(k)}(x_0) = a_k$ menjadi persamaan matriks dengan koefisien matriks Wronski di $x_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan sistem linier penentuan konstanta $(c_1, \dots, c_n)$ dari solusi umum dan data awal di $x_0$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Turunan solusi umum $y^{(k)}(x) = \sum c_j y_j^{(k)}(x)$; evaluasi di titik awal $x_0$; penyusunan bentuk matriks $W_{\text{mat}}(x_0) \mathbf{c} = \mathbf{y}_0$; keunikan solusi sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem syarat awal di $x_0$: $W_{\text{mat}}(x_0) \mathbf{c} = \mathbf{y}_0$, dengan $\mathbf{c} = [c_1, \dots, c_n]^T$ dan $\mathbf{y}_0 = [a_0, a_1, \dots, a_{n-1}]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $y(x) = \sum_{j=1}^n c_j y_j(x)$. 2. Hitung $y'(x), \dots, y^{(n-1)}(x)$. 3. Evaluasi semua di $x_0$ dan samakan dengan $a_0, \dots, a_{n-1}$. 4. Susun dalam matriks $W_{\text{mat}}(x_0)\mathbf{c} = \mathbf{y}_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' - 3y' + 2y = 0$ dengan $y(0)=4, y'(0)=5$ dan HDS $\{e^x, e^{2x}\}$, didapat $c_1+c_2=4$ dan $c_1+2c_2=5$. Karena $W(0)=1 \neq 0$, solusi unik: $c_2=1, c_1=3$, jadi $y(x) = 3e^x + e^{2x}$. Latihan: susun sistem matriks untuk $y''' - y' = 0$ dengan HDS $\{1, e^x, e^{-x}\}$ dan $y(0)=2, y'(0)=1, y''(0)=3$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan syarat batas multi-titik (MNB) tidak dijamin oleh keterbalikan $W_{\text{mat}}(x_0)$ dan diserahkan ke rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi umum (Bab 11) dengan penyelesaian eksplisit lewat aturan Cramer (Subbab 12B).</p>
  <h4>Kesalahan umum</h4><p>Mengisi baris matriks dengan nilai fungsi di beberapa titik berbeda saat menyelesaikan MNA satu titik.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian Melalui Eliminasi Gauss dan Aturan Cramer</h3></summary>
  <p><strong>Catatan:</strong> Melatih dua metode aljabar untuk menemukan konstanta $(c_1, \dots, c_n)$ pada orde dua dan orde tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem syarat awal orde dua dan tiga secara tepat menggunakan eliminasi Gauss atau aturan Cramer [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rumus cepat orde dua $c_1 = (a_0 y_2'(x_0) - a_1 y_2(x_0))/W(x_0)$ dan $c_2 = (y_1(x_0)a_1 - y_1'(x_0)a_0)/W(x_0)$; efisiensi eliminasi Gauss untuk orde tiga dan empat; verifikasi ulang syarat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Cramer menyatakan $c_j = \frac{\det(W_j(x_0))}{W(x_0)}$, di mana $W_j(x_0)$ diperoleh dengan mengganti kolom ke-$j$ matriks $W_{\text{mat}}(x_0)$ oleh vektor data awal $\mathbf{y}_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $W(x_0)$ terlebih dulu; bila nol, periksa ulang apakah HDS salah atau $x_0$ singular. 2. Gunakan Cramer untuk $n=2$ atau eliminasi Gauss untuk $n \ge 3$. 3. Verifikasi setiap $y^{(k)}(x_0) = a_k$ ke solusi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + y = 0$ dengan $y(\pi/4)=2, y'(\pi/4)=0$, HDS $\{\cos x, \sin x\}$, $W(\pi/4)=1$. Maka $c_1 = 2(\sqrt{2}/2)-0 = \sqrt{2}$ dan $c_2 = (\sqrt{2}/2)(0) - (-\sqrt{2}/2)(2) = \sqrt{2}$, sehingga $y = \sqrt{2}(\cos x + \sin x)$. Latihan: selesaikan $y''' - y'' = 0$ dengan $y(0)=1, y'(0)=2, y''(0)=3$ memakai eliminasi Gauss.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem besar ($n \ge 4$), eliminasi Gauss jauh lebih efisien dan stabil secara numerik dibanding Cramer.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat verifikasi hasil pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi determinan $W_j(x_0)$ dengan $W(x_0)$ ketika $W(x_0) \neq 1$.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan Matriks Fundamental dan Penggeseran Titik Awal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana matriks invers $W_{\text{mat}}(x_0)^{-1}$ menghasilkan basis kanonik dan memindahkan data awal antar-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekspresikan solusi MNA dalam bentuk kompak $\mathbf{u}(x) = W_{\text{mat}}(x) W_{\text{mat}}(x_0)^{-1} \mathbf{y}_0$ [S3].</p>
  <h4>Poin bahasan</h4><p>Definisi propagator (matriks transisi keadaan) $\Psi(x, x_0) = W_{\text{mat}}(x) W_{\text{mat}}(x_0)^{-1}$; sifat $\Psi(x_0, x_0) = I_n$; invariansi $\Psi$ terhadap pilihan HDS.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks transisi keadaan adalah $\Psi(x, x_0) = W_{\text{mat}}(x) W_{\text{mat}}(x_0)^{-1}$ sehingga vektor keadaan solusi $\mathbf{u}(x) = \Psi(x, x_0)\mathbf{u}(x_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun $W_{\text{mat}}(x)$ dari sembarang HDS. 2. Hitung $W_{\text{mat}}(x_0)^{-1}$. 3. Kalikan $W_{\text{mat}}(x) W_{\text{mat}}(x_0)^{-1}$. 4. Cek bahwa kolom-kolom baris pertama menghasilkan basis kanonik di $x_0$ (Subbab 5D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''+y=0$ dengan HDS $\{\cos x, \sin x\}$, $W_{\text{mat}}(0) = I_2$, sehingga $\Psi(x, 0) = \begin{bmatrix}\cos x & \sin x \\ -\sin x & \cos x\end{bmatrix}$. Di titik $x_0=\pi/2$, $W_{\text{mat}}(\pi/2)=\begin{bmatrix}0&1\\-1&0\end{bmatrix}$, inversnya $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, memberi matriks transisi rotasi $\cos(x-\pi/2)$ dan $\sin(x-\pi/2)$. Latihan: hitung $\Psi(x, 1)$ untuk $y'' - y = 0$ dari HDS $\{e^x, e^{-x}\}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat grup matriks fundamental penuh dikembangkan lebih lanjut pada sistem linier di rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kembali Bab 5D (basis kanonik) dan Bab 16 (perubahan basis).</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan perkalian menjadi $W_{\text{mat}}(x_0)^{-1} W_{\text{mat}}(x)$.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan Syarat Awal pada Persamaan Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menekankan aturan penting bahwa konstanta $c_j$ harus ditentukan dari $y = y_h + y_p$, bukan dari $y_h$ saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA tak homogen dengan memodifikasi vektor kanan menjadi $\mathbf{y}_0 - \Phi_{x_0}(y_p)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $y = y_h + y_p$ ke seluruh syarat awal; pembentukan sistem $W_{\text{mat}}(x_0)\mathbf{c} = \mathbf{y}_0 - \Phi_{x_0}(y_p)$; larangan mencari $c_j$ sebelum menambahkan $y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk MNA $L[y]=f$ dengan solusi khusus $y_p$ dan HDS $\{y_1, \dots, y_n\}$, vektor konstanta memenuhi $W_{\text{mat}}(x_0)\mathbf{c} = \mathbf{y}_0 - \Phi_{x_0}(y_p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari $y_h$ dan satu solusi khusus $y_p$. 2. Gabungkan menjadi $y(x) = y_h(x) + y_p(x)$. 3. Evaluasi $y_p, y_p', \dots, y_p^{(n-1)}$ di $x_0$. 4. Kurangkan dari $\mathbf{y}_0$ lalu selesaikan untuk $\mathbf{c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = 3$ dengan $y(0)=5, y'(0)=1$, diperoleh $y_p=3$ sehingga $y = c_1\cos x + c_2\sin x + 3$. Syarat awal memberi $c_1 + 3 = 5 \implies c_1 = 2$ dan $c_2 = 1$, jadi $y = 2\cos x + \sin x + 3$. Latihan: selesaikan $y'' - 4y = 8x$ dengan $y(0)=1, y'(0)=0$ bila diketahui $y_p = -2x$.</p>
  <h4>Batas Cakupan</h4><p>Metode pencarian $y_p$ tidak dibahas di sini; $y_p$ diasumsikan diketahui atau diberikan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 12 dengan struktur solusi tak homogen di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang syarat awal $y(0)=5$ hanya ke $y_h$ lalu menambahkan $y_p=3$ di akhir sehingga $y(0)=8 \neq 5$.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Solusi dan Pengondisian Wronski di Dekat Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana $|W(x_0)|$ yang sangat kecil di dekat singularitas membuat koefisien $(c_1, \dots, c_n)$ sangat peka terhadap galat data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan dampak nilai $|W(x_0)|$ yang kecil atau berubah drastis terhadap kestabilan penentuan konstanta [S3].</p>
  <h4>Poin bahasan</h4><p>Pengaruh galat pembulatan $\delta \mathbf{y}_0$ pada $\delta \mathbf{c} = W_{\text{mat}}(x_0)^{-1} \delta \mathbf{y}_0$; kasus matriks hampir singular saat $x_0$ mendekati titik singular; pemilihan HDS terpusat di $x_0$ untuk meredam sensitivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas sistem syarat awal meningkat bila bilangan kondisi $\kappa(W_{\text{mat}}(x_0)) = \|W_{\text{mat}}(x_0)\| \cdot \|W_{\text{mat}}(x_0)^{-1}\|$ besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan skala besaran kolom-kolom $W_{\text{mat}}(x_0)$ (misalnya $e^{100}$ vs $e^{-100}$). 2. Geser pusat eksponensial ke $e^{r(x - x_0)}$ agar kolom berskala seimbang di $x_0$. 3. Hitung ulang $W_{\text{mat}}(x_0)$ dan pastikan bilangan kondisi lebih sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' - 100y = 0$ dengan syarat awal di $x_0 = 5$, memakai basis $\{e^{10x}, e^{-10x}\}$ menghasilkan entri $e^{50} \approx 5{,}18 \times 10^{21}$ dan $e^{-50}$. Memakai basis tergeser $\{e^{10(x-5)}, e^{-10(x-5)}\}$ memberi entri $1$ dan $\pm 10$ yang jauh lebih stabil! Latihan: tulis ulang basis $\{e^x, e^{3x}\}$ agar terpusat di $x_0 = 2$ dan hitung determinan Wronskinya di $x_0=2$.</p>
  <h4>Batas Cakupan</h4><p>Analisis numerik bilangan kondisi formal dan stabilitas floating-point dibahas pada cabang Matematika Komputasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan wawasan praktis dan menyiapkan transisi ke reduksi orde (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira HDS tergeser $e^{r(x-x_0)}$ menghasilkan ruang solusi yang berbeda dari $e^{rx}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Reduksi Orde dari Satu Solusi Tak Nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan metode d'Alembert (reduksi orde) untuk menurunkan persamaan linier orde $n$ menjadi persamaan orde $(n-1)$ ketika satu solusi homogen tak nol $y_1(x)$ diketahui.</p>
  <details>
  <summary><h3>A. Substitusi y = u(x) y_1(x) pada Persamaan Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana suku tanpa turunan $u$ lenyap secara otomatis bila $y_1$ adalah solusi homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan substitusi $y = u(x)y_1(x)$ untuk mereduksi persamaan linier orde dua menjadi orde satu dalam $v = u'$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Turunan produk $y' = u' y_1 + u y_1'$ dan $y'' = u'' y_1 + 2u' y_1' + u y_1''$; pengelompokan koefisien $u$ menjadi $L[y_1]=0$; pergantian variabel $v = u'$ menjadi persamaan linier orde satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi reduksi orde: $y(x) = u(x) y_1(x)$ dengan $y_1(x) \neq 0$ pada subinterval $J \subseteq I$ dan $v(x) = u'(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y = uy_1, y', y''$ ke $y'' + py' + qy = 0$. 2. Pastikan suku yang memuat $u$ hilang (sebagai uji bahwa $y_1$ benar solusi). 3. Tersisa $y_1 u'' + (2y_1' + p y_1)u' = 0$. 4. Tetapkan $v = u'$, selesaikan persamaan terpisah $v' + (2\frac{y_1'}{y_1} + p)v = 0$. 5. Integrasikan $u = \int v\,dx$ lalu tulis $y_2 = u y_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 4y' + 4y = 0$ dengan $y_1 = e^{2x}$, substitusi $y = u e^{2x}$ menghasilkan $e^{2x} u'' = 0 \implies v' = 0 \implies u = c_1 x + c_2$. Maka solusi kedua bebas linier adalah $y_2 = x e^{2x}$. Latihan: terapkan substitusi langsung pada $x^2 y'' - 3xy' + 4y = 0$ ($x \gt 0$) dengan $y_1 = x^2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah pada subinterval tempat $y_1(x) \neq 0$; titik nol $y_1$ dapat menimbulkan singularitas baru dalam persamaan untuk $v$.</p>
  <h4>Keterkaitan</h4><p>Merupakan generalisasi langsung dari rumus Abel (Bab 10D) ke metode substantif.</p>
  <h4>Kesalahan umum</h4><p>Gagal mendapatkan pembatalan suku $u$ karena salah hitung turunan kedua $y''$ atau karena $y_1$ bukan solusi homogen.</p>
  </details>
  <details>
  <summary><h3>B. Kesetaraan Reduksi Orde dengan Rumus Abel Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kedua jalur selalu menghasilkan solusi kedua yang sama hingga konstanta pengali dan suku kelipatan $y_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa integrasi $v' + (2y_1'/y_1 + p)v = 0$ menghasilkan kembali $v = C e^{-\int p} / y_1^2$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Integrasi faktor $2 y_1'/y_1$ menjadi $2\ln|y_1| = \ln(y_1^2)$; penggabungan eksponensial; bukti $W(y_1, y_2) = y_1^2 u' = C e^{-\int p} \neq 0$ (jaminan otomatis kebebasan linier).</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Wronski hasil reduksi: $W(y_1, u y_1) = y_1(u' y_1 + u y_1') - y_1'(u y_1) = y_1^2 u' = y_1^2 v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan $\frac{v'}{v} = -\frac{2y_1'}{y_1} - p(x)$. 2. Integrasikan: $\ln|v| = -\ln(y_1^2) - \int p(x)\,dx + K$. 3. Eksponensialkan: $v(x) = \frac{C e^{-\int p(x)\,dx}}{y_1(x)^2}$. 4. Cek kebebasan linier: $W(y_1, y_2) = y_1^2 v = C e^{-\int p} \neq 0$ bila $C \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = 0$ dengan $y_1 = \cos x$ dan $p(x)=0$, rumus memberi $v = \sec^2 x$, sehingga $u = \tan x$ dan $y_2 = \cos x \tan x = \sin x$ pada $(-\pi/2, \pi/2)$. Cek $W(\cos x, \sin x) = 1$. Latihan: gunakan rumus integral pada $xy'' - (x+1)y' + y = 0$ ($x \gt 0$) dengan $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Rumus tertutup integral $u$ langsung hanya untuk persamaan homogen orde dua; persamaan tak homogen memerlukan tambahan suku $f/y_1$ di ruas kanan (Subbab 13C).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 10D dan Subbab 13A secara aljabar.</p>
  <h4>Kesalahan umum</h4><p>Memilih konstanta $C = 0$ dalam $v$ sehingga hanya menghasilkan solusi nol dan gagal memperoleh $y_2$.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Orde untuk Persamaan Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa substitusi $y = u(x)y_1(x)$ juga mampu menyelesaikan persamaan tak homogen orde dua secara utuh dalam satu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan reduksi orde pada $y'' + py' + qy = f(x)$ untuk memperoleh $y_2$ sekaligus $y_p$ [S2].</p>
  <h4>Poin bahasan</h4><p>Munculnya suku pemaksa $f(x)/y_1(x)$ pada persamaan linier orde satu untuk $v = u'$; pemakaian faktor pengintegralan; pemisahan solusi akhir menjadi $c_1 y_1 + c_2 y_2 + y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y'' + py' + qy = f(x)$ dengan $y_1$ solusi homogen tak nol, $v = u'$ memenuhi $v' + \left(2\frac{y_1'}{y_1} + p\right)v = \frac{f(x)}{y_1(x)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y = u y_1$ ke persamaan tak homogen. 2. Pastikan suku $u$ hilang. 3. Selesaikan persamaan linier orde satu untuk $v = u'$ dengan faktor pengintegralan $\mu(x) = y_1^2 e^{\int p\,dx}$. 4. Integrasikan $v$ untuk memperoleh $u$ dan kalikan dengan $y_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 2y' + y = \frac{e^x}{x}$ ($x \gt 0$) dengan $y_1 = e^x$, diperoleh $e^x u'' = e^x / x \implies v' = 1/x \implies v = \ln x + c_1 \implies u = x\ln x - x + c_1 x + c_2$. Maka $y = c_1 x e^x + c_2 e^x + x e^x \ln x$ (suku $-xe^x$ diserap ke $c_1 xe^x$). Latihan: selesaikan $x^2 y'' - 2xy' + 2y = x^3$ ($x \gt 0$) memakai $y_1 = x$.</p>
  <h4>Batas Cakupan</h4><p>Pada praktiknya, variasi parameter (buku lanjutan rumpun 02) lebih sistematis bila seluruh HDS sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan reduksi orde homogen dengan struktur $y = y_h + y_p$ (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $f(x)$ tanpa membaginya dengan koefisien utama dan $y_1(x)$.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi Orde pada Persamaan Homogen Orde Tiga dan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas substitusi $y = u(x)y_1(x)$ untuk menurunkan orde $n$ menjadi $n-1$ secara umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi persamaan linier homogen orde tiga atau empat menjadi orde lebih rendah menggunakan satu solusi homogen tak nol [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Ekspansi Leibniz $y^{(k)} = \sum_{j=0}^k \binom{k}{j} u^{(j)} y_1^{(k-j)}$; hilangnya suku $u$ berkat $L[y_1]=0$; penetapan $v = u'$ untuk menurunkan orde dari $n$ ke $n-1$; reduksi berulang bila dua solusi diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $y_1$ solusi $L_n[y]=0$ tak nol pada $J$, substitusi $y = u y_1$ dan $v = u'$ menghasilkan persamaan homogen linier orde $n-1$: $\widetilde{L}_{n-1}[v] = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan aturan Leibniz untuk menghitung $y', y'', \dots, y^{(n)}$ dari $y = u y_1$. 2. Kelompokkan seluruh suku menurut $u, u', \dots, u^{(n)}$. 3. Pastikan koefisien $u$ tepat $L[y_1]=0$. 4. Ganti $u' = v, u'' = v', \dots, u^{(n)} = v^{(n-1)}$. 5. Selesaikan untuk $v_1, \dots, v_{n-1}$, integrasikan masing-masing menjadi $u_j$, lalu kalikan $y_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 3y'' + 3y' - y = 0$ dengan $y_1 = e^x$, substitusi $y = u e^x$ memberi $e^x u''' = 0 \implies v'' = 0 \implies v = c_1 + c_2 x \implies u = c_0 + c_1 x + c_2 x^2$. Diperoleh HDS $\{e^x, xe^x, x^2 e^x\}$. Latihan: reduksi $y''' - y'' - y' + y = 0$ menjadi orde dua menggunakan $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Jika persamaan orde $(n-1)$ yang dihasilkan tetap sulit diselesaikan secara analitik, diperlukan metode deret atau numerik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat konstruktif untuk melengkapi HDS kurang lengkap (Bab 11C) dan studi kasus orde tiga (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung koefisien binomial pada aturan Leibniz untuk $y''' = u''' y_1 + 3u'' y_1' + 3u' y_1'' + u y_1'''$.</p>
  </details>
  <details>
  <summary><h3>E. Menjamin Kebebasan Linier Hasil Reduksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara umum bahwa solusi baru yang diperoleh dari reduksi orde otomatis memperluas himpunan bebas linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jika $\{v_1, \dots, v_{n-1}\}$ HDS persamaan tereduksi, maka $\{y_1, y_1 \int v_1, \dots, y_1 \int v_{n-1}\}$ adalah HDS persamaan asal [S3].</p>
  <h4>Poin bahasan</h4><p>Identitas Wronskian $W(y_1, y_1 u_1, \dots, y_1 u_{n-1}) = y_1^n W(1, u_1, \dots, u_{n-1})$; reduksi kolom pertama menjadi $W(u_1', \dots, u_{n-1}') = W(v_1, \dots, v_{n-1})$; bukti ketaknolan.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Reduksi Wronskian: $W(y_1, y_1 u_1, \dots, y_1 u_{n-1})(x) = [y_1(x)]^n W(v_1, \dots, v_{n-1})(x)$ dengan $v_j = u_j'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan sifat faktor bersama (Bab 7C) untuk mengeluarkan $[y_1(x)]^n$. 2. Karena baris pertama adalah $[1, u_1, \dots, u_{n-1}]$, turunannya di kolom pertama semuanya $0$. 3. Ekspansi kofaktor kolom pertama menghasilkan $W(u_1', \dots, u_{n-1}')$. 4. Karena $y_1 \neq 0$ dan $W(v_1, \dots, v_{n-1}) \neq 0$, maka HDS terjamin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 3y'' + 3y' - y = 0$, $y_1=e^x, v_1=1, v_2=x$. Maka $W(e^x, xe^x, x^2 e^x) = (e^x)^3 W(1, x) = e^{3x} \cdot 1 = e^{3x}$ (cek faktor $\frac{1}{2}$ pada $u_2 = x^2/2$: memang $W(e^x, xe^x, \frac{1}{2}x^2 e^x) = e^{3x}$!). Latihan: buktikan identitas reduksi untuk $n=3$ secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada subinterval $J$ tempat $y_1(x) \neq 0$.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 7C (faktor bersama) dan Bab 11A (HDS) dalam satu bukti elegan.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor konstanta integrasi pada $u_2 = \int x\,dx = x^2/2$ saat membandingkan nilai eksak Wronskian.</p>
  </details>
  <details>
  <summary><h3>F. Menangani Titik Nol Solusi Pertama y_1</h3></summary>
  <p><strong>Catatan:</strong> Membahas strategi saat $y_1(x)$ memiliki nol di tengah interval $I$, seperti pada $y_1 = \cos x$ atau $y_1 = x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari pembagian nol dalam reduksi orde dan memperluas $y_2$ melintasi titik nol $y_1$ bila memungkinkan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi akar $y_1(x) = 0$; pelaksanaan integrasi pada subinterval bebas nol; penyederhanaan aljabar yang menghapus penyebut (contoh $\cos x \tan x = \sin x$); verifikasi langsung ke ODE awal pada seluruh $I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik nol $y_1(x_s) = 0$ adalah singularitas buatan bagi persamaan tereduksi untuk $v$, bukan singularitas ODE asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kerjakan reduksi orde pada satu subinterval terbuka $J \subset I$ tempat $y_1(x) \neq 0$. 2. Sederhanakan ekspresi akhir $y_2(x) = y_1(x) u(x)$ secara aljabar/trigonometri. 3. Periksa apakah hasil penyederhanaan terdefinisi halus di seluruh $I$. 4. Substitusikan kembali ke ODE asal untuk memvalidasi perluasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + y = 0$ pada $\mathbb{R}$ dengan $y_1 = \cos x$, pada $(-\pi/2, \pi/2)$ diperoleh $y_2 = \cos x \int \sec^2 x\,dx = \cos x \tan x = \sin x$. Meski $\tan x$ singular di $\pm \pi/2$, hasil akhir $\sin x$ mulus dan memenuhi $y''+y=0$ di seluruh $\mathbb{R}$! Latihan: ulangi untuk $(1-x^2)y'' - 2xy' + 2y = 0$ pada $(-1,1)$ dengan $y_1 = x$.</p>
  <h4>Batas Cakupan</h4><p>Jika titik nol $y_1$ juga berimpit dengan titik singular ODE asal, singularitas logaritmik pada $y_2$ mungkin tidak terhindarkan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan ketelitian domain dan membuka bahasan struktur persamaan tak homogen di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menolak solusi $\sin x$ di luar $(-\pi/2, \pi/2)$ hanya karena proses perantaranya memakai $\tan x$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Struktur Solusi Persamaan Tak Homogen dan Solusi Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan teorema dekomposisi fundamental $y = y_h + y_p$ untuk persamaan linier tak homogen orde $n$ dan menafsirkannya secara geometris sebagai ruang afin.</p>
  <details>
  <summary><h3>A. Teorema Struktur Solusi Umum Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa selisih dua solusi tak homogen mana pun selalu berada di dalam ruang solusi homogen $S_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan teorema $y(x) = y_h(x) + y_p(x)$ untuk persamaan $L[y]=f$ pada interval $I$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi dua solusi $y$ dan $y_p$ dari $L[y]=f$; bukti $L[y - y_p] = f - f = 0$; pengungkapan $y - y_p = \sum c_j y_j$; kesimpulan kelengkapan bentuk $y_h + y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Struktur Tak Homogen: Jika $y_p$ satu solusi khusus $L[y]=f$ pada $I$ dan $\{y_1, \dots, y_n\}$ HDS dari $L[y]=0$ pada $I$, maka setiap solusi $L[y]=f$ pada $I$ berbentuk $y(x) = c_1 y_1(x) + \dots + c_n y_n(x) + y_p(x)$ secara unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang solusi $y$ dari $L[y]=f$. 2. Hitung $L[y - y_p] = L[y] - L[y_p] = f - f = 0$. 3. Karena $y - y_p \in S_H$, tulis $y - y_p = \sum_{j=1}^n c_j y_j$. 4. Pindahkan $y_p$ ke ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = 2$ pada $\mathbb{R}$, solusi khusus konstan adalah $y_p = -2$ dan HDS adalah $\{e^x, e^{-x}\}$. Maka seluruh solusi tanpa kecuali berbentuk $c_1 e^x + c_2 e^{-x} - 2$. Latihan: buktikan bahwa jika $y_a$ dan $y_b$ adalah dua solusi $y''' + x y' = e^x$, maka $y_a - y_b$ memenuhi $y''' + x y' = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk persamaan linier; tidak ada padanan dekomposisi aditif untuk persamaan nonlinier umum.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3C (prapeta operator) dan Bab 11 (HDS homogen).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan salah satu bagian ($y_h$ atau $y_p$) ketika diminta mencari solusi umum persamaan tak homogen.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Ruang Afin Solusi Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan himpunan solusi tak homogen $S_{NH} = y_p + S_H$ sebagai pergeseran subruang vektor $S_H$ sebesar vektor $y_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat aljabar ruang vektor $S_H$ dengan ruang afin $y_p + S_H$ beserta konsekuensi kombinasi afinnya [S3].</p>
  <h4>Poin bahasan</h4><p>Pergeseran paralel subruang $S_H$; ketiadaan titik asal $0 \notin S_{NH}$ saat $f \not\equiv 0$; kombinasi afin $\sum \lambda_j y_j$ dengan $\sum \lambda_j = 1$; analogi garis/bidang yang tidak melewati titik asal di $\mathbb{R}^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan $S_{NH} = y_p + S_H = \{y_p + v : v \in S_H\}$ adalah ruang afin berdimensi $n$ yang sejajar dengan subruang $S_H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk menguji apakah kombinasi $\sum_{j=1}^m \lambda_j y^{(j)}$ dari solusi-solusi $L[y]=f$ tetap berada di $S_{NH}$, hitung $L[\sum \lambda_j y^{(j)}] = (\sum \lambda_j) f$. 2. Ia tetap solusi jika dan hanya jika $\sum \lambda_j = 1$ (untuk $f \not\equiv 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y^{(1)}$ dan $y^{(2)}$ keduanya solusi $y'' + y = e^x$, maka rata-ratanya $\frac{1}{2}y^{(1)} + \frac{1}{2}y^{(2)}$ juga solusi karena $\frac{1}{2}+\frac{1}{2}=1$, sedangkan $y^{(1)}+y^{(2)}$ memenuhi $y''+y = 2e^x$. Latihan: tentukan syarat nilai $k$ agar $k y^{(1)} + (1-2k) y^{(2)} + 3 y^{(3)}$ tetap solusi $L[y]=f$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan aksioma ruang afin abstrak cukup di tingkat analogi geometris.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5A dan langsung mengantar Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata berbobot solusi tak homogen gagal bila bobotnya negatif padahal jumlah bobotnya tetap tepat $1$ (misalnya $2y^{(1)} - y^{(2)}$).</p>
  </details>
  <details>
  <summary><h3>C. Ketidakunikan Solusi Khusus y_p dan Penyerapan Suku Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua orang bisa menemukan $y_p$ yang tampak berbeda namun keduanya menghasilkan keluarga solusi umum yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah dua solusi khusus $y_{p1}$ dan $y_{p2}$ ekuivalen serta menyederhanakan $y_p$ dengan membuang suku homogen [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $y_{p1} - y_{p2} \in S_H$; penyerapan komponen homogen ke dalam konstanta sembarang $c_j$; penyederhanaan bentuk akhir $y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua solusi khusus $y_{p1}, y_{p2}$ untuk $L[y]=f$ bersifat ekuivalen apabila selisihnya memenuhi $L[y_{p1} - y_{p2}] = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan $y_{p1}(x)$ dan $y_{p2}(x)$. 2. Hitung selisih $d(x) = y_{p1}(x) - y_{p2}(x)$. 3. Pastikan $d(x) \in \operatorname{span}(HDS)$. 4. Buang setiap suku dari $y_p$ yang merupakan anggota $S_H$ untuk memperoleh bentuk paling ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = 2$, $y_{p1} = -2$ dan $y_{p2} = -2 + 7e^x$ keduanya solusi valid karena $7e^x \in S_H$. Saat ditambahkan ke $c_1 e^x + c_2 e^{-x}$, angka $7$ langsung diserap ke konstanta $\tilde{c}_1 = c_1 + 7$. Latihan: sederhanakan solusi umum $y = c_1\cos x + c_2\sin x + 3x - 5\sin x + 2\cos x$.</p>
  <h4>Batas Cakupan</h4><p>Pada MNA (Bab 12D), perubahan $y_p$ mengubah nilai numerik konstanta $c_j$, tetapi tidak mengubah fungsi solusi akhir $y(x)$.</p>
  <h4>Keterkaitan</h4><p>Menghindari kebingungan umum saat membandingkan kunci jawaban berbeda pada soal tak homogen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua solusi umum salah salah satunya hanya karena bentuk $y_p$ berbeda sebesar suatu suku homogen.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Duplikasi Suku pada Bentuk Kandidat y_p</h3></summary>
  <p><strong>Catatan:</strong> Memberikan intuisi struktural mengapa metode koefisien tak tentu gagal bila suku tebakan $y_p$ sudah termasuk dalam $S_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dari sudut pandang kernel operator mengapa tebakan $y_p \in S_H$ selalu gagal untuk $f \not\equiv 0$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Jika $y_p \in \ker(L)$ maka $L[y_p] = 0 \neq f$; kasus resonansi sederhana dan berganda; peran penggandaan $x^s$ untuk keluar dari kernel $\ker(L)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Duplikasi (resonansi) terjadi bila fungsi pemaksa $f(x)$ atau bentuk tebakannya berada di dalam $\ker(L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan suku pada fungsi pemaksa $f(x)$ terhadap HDS dari $L[y]=0$. 2. Jika ada kesamaan, pastikan tebakan tidak masuk ke dalam $S_H$ (jika perlu dikalikan $x^s$ terkecil agar bebas dari HDS).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 4y = e^{2x}$, HDS memuat $e^{2x}$. Tebakan $y_p = A e^{2x}$ pasti memberi $L[A e^{2x}] = 0 \neq e^{2x}$. Kalikan $x$: $y_p = A x e^{2x}$ keluar dari kernel dan memberi $4A e^{2x} = e^{2x} \implies A = 1/4$. Latihan: jelaskan secara struktural mengapa $y_p = A\cos(3x) + B\sin(3x)$ gagal pada $y'' + 9y = \cos(3x)$.</p>
  <h4>Batas Cakupan</h4><p>Aturan tabel lengkap koefisien tak tentu dan variasi parameter dibahas penuh pada buku berikutnya dalam rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori kernel (Bab 3C) dengan buku lanjutan metode solusi khusus.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $x$ pada sebagian suku tebakan saja padahal pasangan konjugatnya ($\cos, \sin$) masih berada di kernel.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Akhir Solusi Umum Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa verifikasi dua tahap sebelum menyatakan sebuah fungsi sebagai solusi umum $L[y]=f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan, kebebasan linier, dan keakuratan solusi umum tak homogen dalam empat langkah cepat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Verifikasi $L[y_p]=f$; verifikasi $L[y_j]=0$ untuk semua $j=1,\dots,n$; verifikasi $W(y_1, \dots, y_n)(x_0) \neq 0$; verifikasi bahwa jumlah konstanta bebas tepat $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum $y(x) = \sum_{j=1}^n c_j y_j(x) + y_p(x)$ sah bila keempat syarat verifikasi terpenuhi pada interval $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y_p$ ke $L[y]$ dan pastikan sama dengan $f(x)$ pada $I$. 2. Pastikan jumlah $y_j$ tepat $n$. 3. Substitusi tiap $y_j$ ke $L[y]=0$. 4. Hitung $W(y_1, \dots, y_n)(x_0) \neq 0$ di satu $x_0 \in I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klaim $y = c_1 e^x + c_2 e^{-x} + x$ untuk $y'' - y = -x$: cek $y_p=x \implies 0 - x = -x$ (benar); $e^x, e^{-x}$ solusi homogen (benar); $W(0)=-2 \neq 0$ (benar); $n=2$ konstanta (benar). Latihan: audit klaim $y = c_1\cos(2x) + c_2\sin(2x) + \frac{1}{4}x$ untuk $y''+4y=x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan syarat awal apabila soal berbentuk MNA.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka prinsip superposisi tak homogen di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa bahwa $L[y_p]=f$ tanpa memastikan $W(y_1, \dots, y_n)(x_0) \neq 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Prinsip Superposisi untuk Persamaan Tak Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan prinsip superposisi untuk memecah suku pemaksa kompleks $f(x) = f_1(x) + \dots + f_k(x)$ menjadi submasalah yang lebih sederhana.</p>
  <details>
  <summary><h3>A. Dekomposisi Suku Pemaksa Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa solusi khusus dari jumlah suku pemaksa adalah jumlah dari masing-masing solusi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan membuktikan prinsip superposisi untuk persamaan tak homogen $L[y] = \sum_{j=1}^k a_j f_j(x)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pernyataan formal untuk $k$ suku pemaksa; bukti satu baris memakai kelinearan $L$; kebolehan mencampur metode berbeda untuk masing-masing $f_j$ (misalnya koefisien tak tentu untuk $f_1$ dan variasi parameter untuk $f_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Superposisi Tak Homogen: Jika $L[y_{p,j}] = f_j$ pada $I$ untuk $j=1,\dots,k$, maka $y_p = \sum_{j=1}^k a_j y_{p,j}$ memenuhi $L[y_p] = \sum_{j=1}^k a_j f_j$ pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah $f(x)$ menjadi suku-suku $a_1 f_1 + \dots + a_k f_k$. 2. Selesaikan $L[y_{p,j}] = f_j$ secara terpisah (gunakan metode paling mudah untuk tiap suku). 3. Jumlahkan $y_p = \sum a_j y_{p,j}$. 4. Tambahkan $y_h$ satu kali saja di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + y = 3e^x - 5x^2$, selesaikan $L[y_{p1}]=e^x \implies y_{p1}=\frac{1}{2}e^x$ dan $L[y_{p2}]=x^2 \implies y_{p2}=x^2-2$. Maka $y_p = \frac{3}{2}e^x - 5x^2 + 10$. Latihan: pecah $f(x) = 4\cos(2x) + 2e^{-x} - 6$ pada $y'' - y = f(x)$ dan tulis solusi khususnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila $f_1$ dan $f_2$ dikalikan (misalnya $e^x \sin x$ tidak boleh dipecah menjadi solusi $e^x$ dikali solusi $\sin x$).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3B (kelinearan) dan Bab 14A (struktur tak homogen).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $y_h$ berulang-ulang di tiap submasalah lalu lupa menyatukan konstanta sembarangnya.</p>
  </details>
  <details>
  <summary><h3>B. Superposisi Tak Homogen dengan Penskalaan Suku Pemaksa</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana mengubah amplitudo suku pemaksa langsung menskalakan solusi khusus yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat homogenitas $L[cy_p] = c f$ untuk menyesuaikan solusi khusus tanpa menghitung ulang dari awal [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penskalaan masukan $f \mapsto cf$ berakibat $y_p \mapsto c y_p$; pembedaan jelas terhadap respon homogen $c_1 y_1 + \dots + c_n y_n$; makna sistem linier tak berubah waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk skalar $c \in \mathbb{R}$, $L[y_p] = f \implies L[c y_p] = c f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan persamaan dengan suku pemaksa ternormalisasi $f_1$ (koefisien $1$). 2. Kalikan solusi khusus yang diperoleh dengan koefisien aktual $a_1$ dari soal. 3. Pastikan syarat awal (bila ada) dihitung ulang setelah penskalaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y'' + 4y = \cos x$ mempunyai solusi khusus $\frac{1}{3}\cos x$, maka $y'' + 4y = -12\cos x$ langsung memiliki solusi khusus $-4\cos x$. Latihan: dari solusi $y''' - y = e^{2x}$ yaitu $y_p = \frac{1}{7}e^{2x}$, tentukan solusi khusus $y''' - y = 21 e^{2x} - 14 e^{2x}$ (sederhanakan dulu!).</p>
  <h4>Batas Cakupan</h4><p>Tidak berarti solusi MNA penuh ikut terskalakan jika syarat awalnya tidak ikut dikalikan $c$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman respons sistem linier yang dipakai luas pada cabang Fisika dan Kelistrikan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan penskalaan $c$ hanya pada $y_p$ namun melupakan suku $y_h$ ketika menuliskan solusi MNA.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Khusus Kompleks untuk Pemaksa Trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Memakai bagian real dan imajiner dari pemaksa $e^{i\omega x}$ untuk menemukan solusi khusus $\cos(\omega x)$ dan $\sin(\omega x)$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan superposisi kompleks untuk menyelesaikan $L[y] = \cos(\omega x)$ atau $\sin(\omega x)$ bila koefisien $L$ real [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penggantian $\cos(\omega x) = \operatorname{Re}(e^{i\omega x})$ dan $\sin(\omega x) = \operatorname{Im}(e^{i\omega x})$; penyelesaian satu persamaan eksponensial $L[z] = e^{i\omega x}$; ekstraksi bagian real atau imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk operator linier $L$ berkoefisien real, jika $L[z] = e^{i\omega x}$ maka $L[\operatorname{Re}(z)] = \cos(\omega x)$ dan $L[\operatorname{Im}(z)] = \sin(\omega x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh koefisien $p_k(x)$ real. 2. Ganti ruas kanan dengan $e^{i\omega x}$. 3. Cari solusi khusus kompleks $z_p(x)$ (misalnya $A e^{i\omega x}$). 4. Ambil $\operatorname{Re}(z_p)$ untuk $\cos$ atau $\operatorname{Im}(z_p)$ untuk $\sin$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + 2y' + 5y = \cos x$, selesaikan $L[z]=e^{ix}$ dengan $z_p = A e^{ix}$. Didapat $(-1+2i+5)A = 1 \implies A = \frac{1}{4+2i} = \frac{2-i}{10}$. Bagian realnya: $\operatorname{Re}(\frac{2-i}{10}(\cos x + i\sin x)) = \frac{1}{5}\cos x + \frac{1}{10}\sin x$. Latihan: dari hasil $z_p$ yang sama, langsung tulis solusi khusus untuk $y''+2y'+5y=\sin x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila koefisien $p_k$ memuat bilangan imajiner $i$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4C (solusi kompleks homogen) ke kasus tak homogen.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\operatorname{Re}(\frac{1}{4+2i} e^{ix})$ sama dengan $\frac{1}{4}\cos x$ (lupa perkalian silang bagian imajiner).</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Kesalahan Perkalian Pemaksa</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa superposisi hanya berlaku untuk penjumlahan, bukan perkalian dua fungsi pemaksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemaksa yang boleh dipecah (penjumlahan) dari yang wajib ditangani sebagai satu kesatuan (perkalian) [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi ekspresi perkalian seperti $x e^x$ atau $e^x \cos x$; kapan produk trigonometri boleh diubah ke penjumlahan lewat identitas prosthaphaeresis (misalnya $\sin x \cos x = \frac{1}{2}\sin(2x)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi gagal pada perkalian: jika $L[y_1]=f_1$ dan $L[y_2]=f_2$, umumnya $L[y_1 y_2] \neq f_1 f_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah ruas kanan merupakan jumlah atau produk. 2. Jika produk dua fungsi trigonometri atau dua eksponensial, ubah dahulu menjadi jumlah/eksponensial tunggal memakai identitas aljabar. 3. Jika produk campuran (misalnya $x\ln x$), jangan dipecah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f(x) = \sin^2 x = \frac{1}{2} - \frac{1}{2}\cos(2x)$ dapat dipecah menjadi $f_1=1/2$ dan $f_2=-\frac{1}{2}\cos(2x)$. Sebaliknya, $f(x) = x e^x$ tidak boleh diselesaikan dengan mengalikan solusi $x$ dan solusi $e^x$. Latihan: ubah $f(x) = \cos(x)\cos(3x) + e^x e^{2x}$ agar siap dipecah dengan superposisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Laplace untuk perkalian konvolusi (dibahas pada rumpun 04).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah satu kesalahan konseptual tersering saat menggabungkan metode solusi khusus.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan solusi khusus $f_1$ dan $f_2$ untuk menjawab pemaksa berbentuk $f_1 f_2$.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan Superposisi Tak Homogen dengan Domain Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa seluruh solusi khusus $y_{p,j}$ wajib berada pada irisan interval kekontinuan bersama $I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan domain validitas solusi superposisi ketika tiap suku pemaksa memiliki domain berbeda [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Domain tiap $f_j(x)$; irisan $I = \bigcap I_j$ yang memuat titik awal $x_0$; penanganan bila salah satu suku $f_j$ memiliki singularitas di dalam domain suku lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval validitas solusi superposisi $y_p = \sum y_{p,j}$ adalah interval terbuka bersama $I$ yang memuat $x_0$ tempat seluruh $p_k$ dan seluruh $f_j$ kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan domain kekontinuan masing-masing $p_k$ dan tiap $f_j$. 2. Ambil irisan seluruh domain tersebut. 3. Pilih satu komponen interval terbuka yang memuat $x_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \ln x + \tan x$ dengan $x_0 = 1$, $f_1=\ln x$ kontinu di $(0,\infty)$ sedangkan $f_2=\tan x$ kontinu di $(-\pi/2, \pi/2)$. Maka solusi superposisi hanya sah pada $(0, \pi/2)$. Latihan: tentukan interval terbesar solusi superposisi untuk $y'' - y = \frac{1}{x-2} + \sqrt{x+3}$ di $x_0=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyambungan analitik melintasi singularitas.</p>
  <h4>Keterkaitan</h4><p>Mengembalikan perhatian pembaca ke syarat kekontinuan di Bab 1D dan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan solusi khusus pada $(0, \infty)$ dengan solusi pada $(-\pi/2, \pi/2)$ lalu mengklaim berlaku di seluruh $\mathbb{R}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perubahan Basis Solusi dan Invariansi Ruang Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana penggantian satu HDS ke HDS lain yang setara melalui matriks konstan tak singular mengubah nilai Wronskian tetapi menjaga ruang solusi tetap sama.</p>
  <details>
  <summary><h3>A. Matriks Transisi Antar-Himpunan Dasar Solusi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan dua HDS berbeda dari persamaan yang sama menggunakan matriks perubahan basis $P \in GL_n(\mathbb{R})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks transisi $P$ antara dua HDS $\mathcal{B}_1$ dan $\mathcal{B}_2$ dari ruang solusi $S_H$ [S3].</p>
  <h4>Poin bahasan</h4><p>Relasi vektor baris $[\tilde{y}_1, \dots, \tilde{y}_n] = [y_1, \dots, y_n] P$; keterbalikan matriks $P$; pembaruan matriks Wronski $\widetilde{W}_{\text{mat}}(x) = W_{\text{mat}}(x) P$; cara mencari $P$ di satu titik $x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{B}_1 = \{y_1, \dots, y_n\}$ dan $\mathcal{B}_2 = \{\tilde{y}_1, \dots, \tilde{y}_n\}$ keduanya HDS dari $L[y]=0$, terdapat matriks konstan tak singular unik $P \in \mathbb{R}^{n \times n}$ sehingga $\widetilde{W}_{\text{mat}}(x) = W_{\text{mat}}(x) P$ untuk semua $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan setiap $\tilde{y}_k$ sebagai kombinasi linier $\sum_j p_{jk} y_j$. 2. Susun koefisien $p_{jk}$ sebagai kolom ke-$k$ matriks $P$. 3. Sebagai alternatif, hitung $P = W_{\text{mat}}(x_0)^{-1} \widetilde{W}_{\text{mat}}(x_0)$ pada satu titik mudah $x_0 \in I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' - y = 0$, $\mathcal{B}_1 = \{e^x, e^{-x}\}$ dan $\mathcal{B}_2 = \{\cosh x, \sinh x\}$. Matriks transisinya $P = \begin{bmatrix}1/2 & 1/2 \\ 1/2 & -1/2\end{bmatrix}$, dengan $\det(P) = -1/2 \neq 0$. Latihan: cari matriks transisi $P$ dari $\{\cos x, \sin x\}$ ke $\{\cos(x-\phi), \sin(x-\phi)\}$ untuk $y''+y=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila kedua himpunan berada dalam ruang solusi $S_H$ persamaan yang sama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 (HDS) dengan Bab 12C (propagator) dan hukum transformasi Wronskian (Subbab 16B).</p>
  <h4>Kesalahan umum</h4><p>Memakai matriks $P$ yang bergantung pada $x$; perubahan basis ruang solusi harus memakai skalar konstan.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Transformasi Wronskian di Bawah Perubahan Basis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa Wronskian hanya berubah sebesar faktor konstan $\det(P)$ saat basis solusi diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Wronskian basis baru secara instan menggunakan $\widetilde{W}(x) = \det(P) W(x)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Penerapan sifat multiplikatif determinan pada $\widetilde{W}_{\text{mat}}(x) = W_{\text{mat}}(x) P$; keutuhan struktur fungsi $x$ pada $W(x)$ (sejalan dengan Identitas Abel); invariansi tanda bila $\det(P) \gt 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum transformasi: $W(\tilde{y}_1, \dots, \tilde{y}_n)(x) = \det(P) \cdot W(y_1, \dots, y_n)(x)$ untuk setiap $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan matriks perubahan basis $P$. 2. Hitung $\det(P)$. 3. Kalikan Wronskian basis lama dengan $\det(P)$ untuk mendapatkan Wronskian basis baru tanpa menurunkan fungsi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Subbab 16A, $W(e^x, e^{-x}) = -2$ dan $\det(P) = -1/2$. Langsung didapat $W(\cosh x, \sinh x) = (-1/2)(-2) = 1$, cocok dengan $\cosh^2 x - \sinh^2 x = 1$! Latihan: gunakan $\det(P)$ untuk menghitung $W(1, x-2, (x-2)^2)$ dari $W(1, x, x^2) = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila transformasi juga mengubah variabel bebas $x$ atau mengalikan seluruh fungsi dengan $u(x)$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa rasio $W(x)/W(x_0)$ hanya bergantung pada persamaan (Identitas Abel Bab 10), bukan pada pilihan HDS.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai numerik Wronskian selalu sama untuk semua HDS; yang konstan dan tak bergantung basis adalah rasionya $W(x)/W(x_0)$.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Koordinat Konstanta dan Normalisasi Basis</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari bagaimana vektor konstanta solusi $\mathbf{c}$ berubah ketika kita beralih dari satu HDS ke HDS lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi koefisien solusi umum dari basis lama ke basis baru memakai $\mathbf{c} = P \tilde{\mathbf{c}}$ [S3].</p>
  <h4>Poin bahasan</h4><p>Identitas $y(x) = [y_1, \dots, y_n]\mathbf{c} = [\tilde{y}_1, \dots, \tilde{y}_n]\tilde{\mathbf{c}}$; hubungan kontravarian $\tilde{\mathbf{c}} = P^{-1}\mathbf{c}$; manfaat memilih basis untuk mempermudah interpretasi fisis (misalnya bentuk amplitudo-fase).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk solusi tunggal $y \in S_H$, vektor koordinat lama $\mathbf{c}$ dan baru $\tilde{\mathbf{c}}$ memenuhi $\mathbf{c} = P \tilde{\mathbf{c}}$ atau $\tilde{\mathbf{c}} = P^{-1}\mathbf{c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan arah matriks $P$ ($\widetilde{W} = W P$). 2. Untuk mengubah koordinat lama ke baru, kalikan $P^{-1}\mathbf{c}$. 3. Verifikasi dengan mensubstitusi kedua bentuk di satu titik uji $x_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solusi $y = 4e^x + 2e^{-x}$ ($\mathbf{c}=[4,2]^T$) dalam basis $\{\cosh x, \sinh x\}$ dengan $P^{-1}=\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ memberi $\tilde{\mathbf{c}}=[6,2]^T$, yaitu $6\cosh x + 2\sinh x$. Cek di $x=0$: $4+2=6$ dan $6(1)+0=6$. Latihan: ubah $y = 3e^{2x} - e^{-2x}$ ke dalam basis $\{\cosh(2x), \sinh(2x)\}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup perubahan basis linier pada ruang solusi homogen $S_H$.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep ruang vektor di Bab 5 dengan aspek perhitungan koordinat.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $P\mathbf{c}$ alih-alih $P^{-1}\mathbf{c}$ saat mengubah koordinat dari basis lama ke basis baru.</p>
  </details>
  <details>
  <summary><h3>D. Menguji Apakah Dua Himpunan Merentang Ruang Solusi yang Sama</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Wronskian dan uji substitusi untuk memastikan dua jawaban yang tampak berbeda sebenarnya mendeskripsikan solusi umum yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetaraan dua himpunan kandidat HDS bagi persamaan linier homogen yang sama [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa seluruh elemen $\mathcal{B}_2$ memenuhi $L[y]=0$ (atau dapat ditulis sebagai kombinasi linier $\mathcal{B}_1$); pengecekan $W(\mathcal{B}_2)(x_0) \neq 0$; akibat $\operatorname{span}(\mathcal{B}_1) = \operatorname{span}(\mathcal{B}_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua himpunan fungsi $\mathcal{B}_1, \mathcal{B}_2$ berjumlah $n$ merentang ruang solusi $S_H$ yang sama jika setiap elemen $\mathcal{B}_2$ berada di $\operatorname{span}(\mathcal{B}_1)$ dan $\mathcal{B}_2$ bebas linier pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $\mathcal{B}_1$ dan $\mathcal{B}_2$ masing-masing memiliki $n$ fungsi. 2. Nyatakan tiap elemen $\mathcal{B}_2$ sebagai kombinasi linier $\mathcal{B}_1$ untuk menyusun matriks $P$. 3. Hitung $\det(P)$. 4. Jika $\det(P) \neq 0$, keduanya merentang ruang yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 2y' + y = 0$, bandingkan $\mathcal{B}_1 = \{e^x, x e^x\}$ dan $\mathcal{B}_2 = \{(x+3)e^x, (2x-1)e^x\}$. Matriks $P = \begin{bmatrix}3 & -1 \\ 1 & 2\end{bmatrix}$ memiliki $\det(P) = 7 \neq 0$, sehingga keduanya HDS setara! Latihan: buktikan $\{1, x, x^2\}$ dan $\{1, x-1, (x-1)^2\}$ merentang ruang solusi yang sama bagi $y'''=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila jumlah elemen berbeda atau fungsi tidak terdefinisi pada interval $I$ yang sama.</p>
  <h4>Keterkaitan</h4><p>Menutup potensi kebingungan ketika memeriksa variasi jawaban antar-buku teks.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa bahwa $\det(P) \neq 0$ untuk fungsi yang belum dicek keanggotaannya dalam $S_H$.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan Basis Tergeser untuk Masalah Nilai Awal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemilihan basis praktis yang meminimalkan beban aljabar saat menyelesaikan MNA di titik $x_0 \neq 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih basis tergeser yang paling efisien untuk MNA pada titik awal $x_0 \neq 0$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penggantian $e^{rx} \to e^{r(x-x_0)}$; penggantian $\cos(\omega x), \sin(\omega x) \to \cos(\omega(x-x_0)), \sin(\omega(x-x_0))$; penggantian $x^k \to (x-x_0)^k$; penyederhanaan langsung matriks $W_{\text{mat}}(x_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis tergeser di $x_0$ memanfaatkan invariansi translasi persamaan berkoefisien konstan sehingga evaluasi di $x=x_0$ setara dengan evaluasi di $s = x - x_0 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan berkoefisien konstan. 2. Ganti setiap kemunculan $x$ pada HDS baku dengan $(x - x_0)$. 3. Pasang syarat awal di $x=x_0$ (setara $s=0$). 4. Selesaikan sistem aljabar yang jauh lebih sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + 4y = 0$ dengan $y(\pi/3) = 7, y'(\pi/3) = -10$, pakai basis $\{\cos(2(x-\pi/3)), \sin(2(x-\pi/3))\}$. Langsung terbaca $y(x) = 7\cos(2(x-\pi/3)) - 5\sin(2(x-\pi/3))$! Latihan: selesaikan $y''' = 0$ dengan $y(4)=2, y'(4)=-1, y''(4)=6$ memakai basis tergeser di $x_0=4$.</p>
  <h4>Batas Cakupan</h4><p>Trik translasi $x \mapsto x - x_0$ hanya sah untuk persamaan berkoefisien konstan (tidak sah untuk Cauchy-Euler atau koefisien variabel umum).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 12E dan mengontraskan koefisien konstan dengan Bab 17 (Cauchy-Euler).</p>
  <h4>Kesalahan umum</h4><p>Menggeser $x \mapsto x - x_0$ pada persamaan Cauchy-Euler $x^2 y'' - 2xy' + 2y = 0$ lalu berharap hasilnya tetap solusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Ruang Solusi untuk Persamaan Cauchy-Euler Orde Rendah dan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai persamaan Cauchy-Euler sebagai laboratorium utama koefisien variabel yang tetap memiliki HDS tertutup dan memperlihatkan dengan jelas peran domain $x \gt 0$ versus $x \lt 0$.</p>
  <details>
  <summary><h3>A. Struktur Persamaan Cauchy-Euler dan Penskalaan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ciri khas koefisien $a_k x^k y^{(k)}$ dan domain alami $(0,\infty)$ atau $(-\infty, 0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali persamaan Cauchy-Euler orde $n$, menormalkannya, dan menyusun persamaan indisial dari tebakan $y = x^r$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bentuk baku implisit $\sum_{k=0}^n a_k x^k y^{(k)} = 0$; titik singular di $x=0$; substitusi $y = x^r$ pada $x \gt 0$; persamaan indisial berderajat $n$; analogi dengan persamaan koefisien konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Cauchy-Euler homogen orde $n$: $a_n x^n y^{(n)} + a_{n-1} x^{n-1} y^{(n-1)} + \dots + a_1 x y' + a_0 y = 0$ dengan $a_n \neq 0$ konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan pangkat $x$ pada tiap suku tepat sama dengan orde turunan $y^{(k)}$. 2. Pisahkan domain di $x=0$ menjadi $(0,\infty)$ atau $(-\infty, 0)$. 3. Untuk $x \gt 0$, substitusi $y = x^r$, bagi dengan $x^r$, dan selesaikan polinomial indisial $a_n r(r-1)\dots(r-n+1) + \dots + a_0 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $x^2 y'' - 3xy' + 3y = 0$ ($x \gt 0$), persamaan indisial adalah $r(r-1) - 3r + 3 = r^2 - 4r + 3 = (r-1)(r-3) = 0$. Diperoleh $y_1 = x, y_2 = x^3$ dengan $W(x, x^3) = 2x^3 \neq 0$ pada $(0,\infty)$. Latihan: susun dan selesaikan persamaan indisial $x^3 y''' + 3x^2 y'' - 2xy' - 2y = 0$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci metode transformasi variabel $x = e^t$ diberikan di Subbab 17E; perluasan persamaan Cauchy-Euler dengan pemaksa dibahas pada buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1E (koefisien variabel) dan Bab 10 (Identitas Abel).</p>
  <h4>Kesalahan umum</h4><p>Memakai persamaan karakteristik $a_2 r^2 + a_1 r + a_0 = 0$ tanpa suku $r(r-1)$ dari turunan kedua $x^r$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Akar Real Berbeda dan Verifikasi Wronskian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kebebasan linier $\{x^{r_1}, \dots, x^{r_n}\}$ pada $(0,\infty)$ dan mencocokkannya dengan Identitas Abel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kebebasan linier himpunan pangkat $\{x^{r_1}, \dots, x^{r_n}\}$ dan memverifikasinya terhadap $p_{n-1}(x)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rumus Wronskian Vandermonde pangkat $W(x^{r_1}, \dots, x^{r_n}) = x^{\sum r_j - n(n-1)/2} \prod_{i \lt j}(r_j - r_i)$; perbandingan eksponen terhadap $-\int p_{n-1}(x)\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $x \gt 0$ dan $r_1, \dots, r_n$ real berbeda, $W(x^{r_1}, \dots, x^{r_n}) = x^{S - n(n-1)/2} \prod_{1 \le i \lt j \le n}(r_j - r_i)$ dengan $S = \sum r_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan seluruh akar $r_j$ saling berbeda. 2. Hitung $p_{n-1}(x) = \frac{a_{n-1}}{a_n x}$. 3. Cocokkan eksponen $x$ di $W(x)$ yaitu $-a_{n-1}/a_n$ dengan rumus $S - n(n-1)/2$ sebagai uji bebas salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 3xy' + 3y = 0$, $r_1=1, r_2=3$, $S=4$, $n(n-1)/2=1$, maka eksponen $W$ adalah $4-1=3$, cocok dengan $p_1=-3/x \implies -\int(-3/x)\,dx = 3\ln x \implies x^3$! Latihan: verifikasi eksponen $W$ untuk $x^3 y''' + 6x^2 y'' + 4xy' - 4y = 0$ dari akar-akarnya dan dari $p_2(x)=6/x$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku langsung untuk $x \gt 0$; untuk $x \lt 0$ ganti $x^{r_j}$ menjadi $|x|^{r_j}$ (Subbab 17D).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keserasian indah antara Bab 7D (Vandermonde) dan Bab 10C (Abel).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi $\frac{n(n-1)}{2}$ pada eksponen $x$ ketika menghitung Wronskian himpunan pangkat.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Akar Real Berulang dan Faktor Logaritma</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana faktor $(\ln x)^k$ muncul sebagai padanan faktor $x^k$ pada persamaan koefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun HDS Cauchy-Euler untuk akar berulang multiplisitas $m$ dan memeriksa Wronskiannya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bukti reduksi orde pada orde dua menghasilkan $x^r \ln x$; pola multiplisitas $m$: $x^r, x^r \ln x, \dots, x^r(\ln x)^{m-1}$; bukti kebebasan linier memakai sifat faktor bersama Bab 7C.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk akar $r$ bermultiplisitas $m$ pada $x \gt 0$, blok HDS yang bersesuaian adalah $\{x^r, x^r\ln x, \dots, x^r(\ln x)^{m-1}\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan multiplisitas $m$ akar indisial $r$. 2. Kalikan $x^r$ dengan $1, \ln x, \dots, (\ln x)^{m-1}$. 3. Untuk $m=2$, verifikasi Wronskian $W(x^r, x^r\ln x) = x^{2r-1} \neq 0$ pada $(0,\infty)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 5xy' + 9y = 0$, indisial $r^2 - 6r + 9 = (r-3)^2 = 0$, memberi HDS $\{x^3, x^3\ln x\}$ pada $(0,\infty)$ dengan $W = x^5$. Latihan: tulis HDS untuk $x^3 y''' + 3x^2 y'' + xy' = 0$ pada $(0,\infty)$ (akar $r=0$ berulang tiga kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak sah pada $x=0$ karena $\ln x$ tak terdefinisi di $x=0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 13 (reduksi orde) dan Subbab 17E (transformasi $x = e^t$).</p>
  <h4>Kesalahan umum</h4><p>Menulis $x^r, x^{r+1}$ untuk akar berulang alih-alih $x^r, x^r\ln x$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Akar Kompleks dan Perluasan ke Domain x < 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi real osilasi-logaritmik dan aturan penggunaan nilai mutlak $|x|$ pada interval negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan HDS real untuk akar kompleks Cauchy-Euler serta memperluas seluruh HDS Cauchy-Euler ke $(-\infty, 0)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $x^{\alpha + i\beta} = x^\alpha e^{i\beta\ln x} = x^\alpha[\cos(\beta\ln x) + i\sin(\beta\ln x)]$; ekstraksi bagian real dan imajiner; perluasan ke $x \lt 0$ melalui substitusi $x = -s$ ($s \gt 0$) yang memunculkan $|x|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk akar kompleks $\alpha \pm i\beta$ ($\beta \neq 0$), blok HDS real pada $x \neq 0$ adalah $\{|x|^\alpha \cos(\beta\ln|x|), |x|^\alpha \sin(\beta\ln|x|)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan koefisien $a_k$ real. 2. Tulis akar sebagai $\alpha \pm i\beta$. 3. Bentuk $|x|^\alpha \cos(\beta\ln|x|)$ dan $|x|^\alpha \sin(\beta\ln|x|)$. 4. Pilih cabang interval tunggal $(0,\infty)$ atau $(-\infty, 0)$ sesuai letak titik awal $x_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' + xy' + 4y = 0$, indisial $r^2 + 4 = 0 \implies r = \pm 2i$. Untuk $x_0 = -1$, solusi berada di $(-\infty, 0)$ dengan HDS $\{\cos(2\ln(-x)), \sin(2\ln(-x))\}$. Latihan: selesaikan $x^2 y'' - xy' + 5y = 0$ dengan $y(-1)=2, y'(-1)=0$.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyambungkan solusi di $(0,\infty)$ dan $(-\infty,0)$ dengan satu pasang konstanta tunggal tanpa analisis khusus.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4C (superposisi kompleks) dan Bab 18 (singularitas).</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai tanda $|x|$ di dalam $\ln|x|$ saat titik awal $x_0$ bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi t = ln|x| dan Pengawetan Kemandirian Linier</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tuntas mengapa seluruh aturan Cauchy-Euler persis cerminan persamaan koefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ekuivalensi persamaan Cauchy-Euler orde $n$ dengan persamaan berkoefisien konstan melalui substitusi $t = \ln|x|$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Aturan rantai $x\frac{d}{dx} = \frac{d}{dt}$; ekspresi operator $x^2 D_x^2 = D_t(D_t - 1)$ dan $x^3 D_x^3 = D_t(D_t-1)(D_t-2)$; pemetaan bijektif $(0,\infty) \leftrightarrow \mathbb{R}$; pengawetan kebebasan linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Euler: $t = \ln x$ (untuk $x \gt 0$, sehingga $x = e^t$) mengubah $x^k \frac{d^k y}{dx^k}$ menjadi polinomial operator $D_t(D_t-1)\dots(D_t-k+1)y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan $x = e^t$ sehingga $dy/dt = x\,dy/dx$. 2. Substitusi $xy' = D_t y$, $x^2 y'' = D_t(D_t-1)y$, dan seterusnya. 3. Selesaikan persamaan koefisien konstan dalam variabel $t$. 4. Kembalikan $t = \ln x$ (atau $\ln|x|$ untuk $x \lt 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x^2 y'' + 3xy' + y = 0$ berubah menjadi $[D_t(D_t-1) + 3D_t + 1]y = (D_t^2 + 2D_t + 1)y = 0$, yaitu $y''(t) + 2y'(t) + y(t) = 0$. HDS $\{e^{-t}, t e^{-t}\}$ langsung kembali menjadi $\{x^{-1}, x^{-1}\ln x\}$! Latihan: transformasikan $x^3 y''' + 6x^2 y'' + 7xy' + y = 0$ menjadi persamaan koefisien konstan dalam $t$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk struktur Cauchy-Euler tepat (atau geser $(x-x_0)$).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan penyatuan konseptual penuh terhadap bab-bab koefisien konstan.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $x^2 y''$ langsung dengan $d^2 y/dt^2$ tanpa mengurangkan $dy/dt$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Titik Singular, Domain Maksimal, dan Perilaku Wronskian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis apa yang terjadi pada ruang solusi dan determinan Wronski ketika persamaan mendekati atau melintasi titik singular $a_n(x_s) = 0$.</p>
  <details>
  <summary><h3>A. Titik Biasa versus Titik Singular pada Persamaan Orde n</h3></summary>
  <p><strong>Catatan:</strong> Membedakan titik biasa tempat seluruh teori klasik berlaku penuh dari titik singular yang memecah domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap titik $x_s \in \mathbb{R}$ sebagai titik biasa atau titik singular bagi persamaan linier orde $n$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi titik biasa dari bentuk baku; singularitas akibat akar $a_n(x)=0$ versus singularitas bawaan koefisien $a_k(x)$ atau $g(x)$; singularitas yang dapat dihapus (removable).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $x_0$ disebut titik biasa jika semua $p_k(x) = a_k(x)/a_n(x)$ dan $f(x)$ kontinu (lebih lanjut analitik untuk teori deret) di sekitar $x_0$; jika tidak, disebut titik singular.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis dalam bentuk baku. 2. Sederhanakan faktor bersama antara pembilang dan penyebut bila ada. 3. Daftarkan semua titik tempat salah satu $p_k$ atau $f$ tidak terdefinisi/tidak kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $(x^2 - 1)y'' + (x-1)y' + y = 0$, setelah dibagi $x^2-1$: $p_1 = \frac{1}{x+1}$ dan $p_0 = \frac{1}{x^2-1}$. Baik $x=1$ maupun $x=-1$ adalah titik singular karena $p_0$ meledak di keduanya. Latihan: tentukan semua titik singular dari $x(x-2)^2 y''' + (x-2)y' + \sin(x)y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pemilahan titik singular reguler versus ireguler untuk metode Frobenius dibahas khusus pada rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1B dan Bab 2D menuju analisis perilaku Wronskian di dekat singularitas.</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik singular $x=1$ hanya karena $p_1$ bisa disederhanakan padahal $p_0$ masih meledak di $x=1$.</p>
  </details>
  <details>
  <summary><h3>B. Ledakan dan Kelenyapan Wronskian di Dekat Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Memakai Identitas Abel untuk memprediksi apakah $W(x) \to 0$ atau $|W(x)| \to \infty$ saat $x \to x_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Identitas Abel untuk menganalisis perilaku asimtotik $W(x)$ ketika $x$ mendekati titik singular $x_s$ [S3].</p>
  <h4>Poin bahasan</h4><p>Analisis integral tak wajar $\int_{x_0}^x p_{n-1}(t)\,dt$ saat $x \to x_s$; tiga kemungkinan: menuju nol, menuju tak hingga, atau menuju konstanta tak nol; ilustrasi dengan Cauchy-Euler $W(x) = C x^\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $x \to x_s$, jika $-\int_{x_0}^x p_{n-1}(t)\,dt \to -\infty$ maka $W(x) \to 0$; jika $\to +\infty$ maka $|W(x)| \to \infty$; jika konvergen maka $W(x)$ mendekati limit tak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $p_{n-1}(x)$ dalam bentuk baku. 2. Tentukan perilaku utama $p_{n-1}(x)$ dekat $x_s$ (misalnya $\frac{c}{x - x_s}$). 3. Periksa tanda dan keterintegralan $-p_{n-1}(x)$ di sekitar $x_s$. 4. Tarik kesimpulan untuk limit $W(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = 0$, $p_1(x) = -2/x$, sehingga $W(x) = C x^2 \to 0$ saat $x \to 0$. Sebaliknya pada $x^2 y'' + 3xy' + y = 0$, $p_1(x) = 3/x$, sehingga $W(x) = C x^{-3}$ meledak saat $x \to 0^+$! Latihan: selidiki limit $W(x)$ saat $x \to 1^-$ untuk persamaan Legendre $(1-x^2)y'' - 2xy' + \ell(\ell+1)y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perilaku masing-masing solusi individual $y_j(x)$ memerlukan analisis titik singular reguler (rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10 dengan analisis domain maksimal di Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $W(x) \to 0$ di batas interval terbuka $x_s$ berarti kedua solusi bergantung linier di dalam interval terbuka tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan Domain Maksimal Solusi Klasik C^n(I)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan domain terjamin teorema (hingga titik singular terdekat) dari kemungkinan perluasan kebetulan beberapa solusi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan domain maksimal yang dijamin teorema umum dan domain khusus tempat solusi tertentu kebetulan tetap halus [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Domain solusi umum versus domain solusi individual; contoh solusi polinomial (seperti $y_1 = x, y_2 = x^2$ pada $x^2 y'' - 2xy' + 2y = 0$) yang mulus di $x=0$ meski titiknya singular; kehati-hatian pada klaim global.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval maksimal yang dijamin teorema adalah interval terbuka terbesar bebas titik singular yang memuat $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan seluruh titik singular persamaan baku. 2. Pilih interval terbuka terbesar $I$ yang memuat $x_0$ tanpa satu pun titik singular. 3. Untuk solusi khusus yang ditemukan secara eksplisit, periksa secara terpisah apakah fungsinya dan turunannya hingga orde $n$ mulus di titik batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = 0$, solusi $y_1=x$ dan $y_2=x^2$ ternyata keduanya di $C^\infty(\mathbb{R})$. Namun untuk $x^2 y'' + 3xy' + y = 0$, solusi $\{x^{-1}, x^{-1}\ln x\}$ benar-benar meledak di $x=0$, sehingga domain maksimalnya strictly $(0,\infty)$ atau $(-\infty,0)$. Latihan: bandingkan domain maksimal solusi $y_1=x$ dan $y_2=x\ln|x| + \dots$ pada persamaan Legendre orde $\ell=1$: $(1-x^2)y'' - 2xy' + 2y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan domain melalui solusi umum lemah.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1D dan Bab 2D dengan pemahaman penuh mengenai batas domain.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kewajiban membatasi domain $I$ hanya karena salah satu solusi khusus kebetulan berupa polinomial.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Solusi Bercabang di Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kasus penyambungan piecewise di $x=0$ yang melahirkan solusi $C^1$ atau $C^2$ palsu lintas titik singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan dua solusi di kiri dan kanan titik singular dapat disambung secara halus dan mengapa hal itu tidak melanggar teorema ketunggalan [S3].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan limit kiri dan limit kanan untuk $y, y', \dots, y^{(n-1)}$ di $x_s$; kasus $y(x) = x^2$ untuk $x \ge 0$ dan $0$ untuk $x \lt 0$; pelanggaran regularitas di $y^{(n)}(x_s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi tersambung (pieced solution) pada $I_1 \cup \{x_s\} \cup I_2$ adalah fungsi yang memenuhi ODE di $I_1$ dan $I_2$ secara terpisah serta cocok nilai/turunannya sampai orde tertentu di $x_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis solusi umum di $I_1$ (konstanta $c_k$) dan di $I_2$ (konstanta $d_k$). 2. Uji persamaan limit $y^{(j)}(x_s^-) = y^{(j)}(x_s^+)$ untuk $j=0,\dots,n$. 3. Tunjukkan bahwa bila $y^{(n)}$ melompat atau tak ada di $x_s$, fungsi bukan solusi klasik penuh di $C^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = 0$, ambil $y(x) = 3x^2$ ($x \ge 0$) dan $y(x) = -x^2$ ($x \lt 0$). Nilai $y(0)=0$ dan $y'(0)=0$ cocok, tetapi $y''(0^+)=6 \neq -2=y''(0^-)$, sehingga $y \in C^1(\mathbb{R})$ namun $y \notin C^2(\mathbb{R})$. Latihan: periksa orde kehalusan maksimum $C^k$ di $x=0$ untuk $y(x)=x^3$ ($x \ge 0$) dan $0$ ($x \lt 0$) pada persamaan $x^2 y'' - 4xy' + 6y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori solusi Caratheodory atau distribusi.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kembali Bab 5F dan Bab 9A sampai 9B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecocokan $y$ dan $y'$ di titik singular sudah cukup menjamin bahwa fungsi adalah solusi $C^2$ tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi Pengaruh Titik Singular terhadap Teorema Bab 2 sampai 16</h3></summary>
  <p><strong>Catatan:</strong> Memetakan mana teorema yang langsung gugur di titik singular dan mana yang tetap bertahan pada tiap subinterval terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit satu per satu teorema ruang solusi ketika terdapat titik singular di dalam domain awal [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Status superposisi homogen (tetap sah di tiap cabang); ketunggalan MNA (gugur di $x_s$); dimensi $\dim(S_H)=n$ (tetap sah di tiap subinterval terbuka, bisa berlipat di gabungan cabang); Wronskian (bisa nol atau meledak di $x_s$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan aman di keberadaan titik singular: pecah domain menjadi komponen-komponen terbuka terhubung bebas singularitas, lalu terapkan seluruh teorema Bab 2 sampai 16 secara independen pada tiap komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Partisi $\mathbb{R} \setminus \{\text{titik singular}\}$ menjadi interval terbuka lepas $I_1, I_2, \dots$. 2. Terapkan keberadaan, ketunggalan, dimensi $n$, Wronskian, dan Identitas Abel pada tiap $I_m$ sendiri-sendiri. 3. Jangan campurkan dua komponen tanpa pemeriksaan sambungan eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' + xy' + y = 0$, titik singularnya $x=0$. Teorema ketunggalan dan $\dim(S_H)=2$ berlaku penuh di $(-\infty,0)$ dan penuh di $(0,\infty)$, tetapi tidak lintas $x=0$. Latihan: susun daftar periksa tiga baris untuk mengaudit soal MNA $x y''' - y' = 0$ dengan $y(0)=1, y'(0)=0, y''(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perilaku kualitatif lebih lanjut untuk singularitas non-linier berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh kerangka teoretis dan menyiapkan integrasi penuh di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan larangan Wronskian nol atau teorema dimensi global secara langsung pada interval yang memuat titik singular.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu Basis Solusi Orde Tiga dan Empat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep buku, yakni klasifikasi, domain, HDS, Wronskian, Identitas Abel, reduksi orde, perubahan basis, dan syarat awal, dalam studi kasus menyeluruh orde tiga dan empat.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Persamaan Orde Tiga dengan Akar Real Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membedah lengkap persamaan $y''' - 6y'' + 11y' - 6y = 0$ dari bentuk baku hingga verifikasi Abel dan MNA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur penuh analisis ruang solusi pada persamaan linier homogen orde tiga berakar real berbeda [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi bentuk baku dan domain $\mathbb{R}$; verifikasi HDS $\{e^x, e^{2x}, e^{3x}\}$; perhitungan Wronskian dengan ekspansi kofaktor dan Vandermonde; uji silang Identitas Abel; penyelesaian MNA.</p>
  <h4>Definisi &amp; notasi</h4><p>Model uji: $y''' - 6y'' + 11y' - 6y = 0$ dengan $p_2(x)=-6, p_1(x)=11, p_0(x)=-6$ kontinu pada $\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $L[e^{rx}]=0$ untuk $r=1,2,3$. 2. Hitung $W(e^x, e^{2x}, e^{3x}) = e^{(1+2+3)x}(2-1)(3-1)(3-2) = 2e^{6x}$. 3. Cocokkan Identitas Abel: $W(0)\exp(-\int_0^x (-6)\,dt) = 2e^{6x}$. 4. Pasang syarat awal di $x_0=0$ dan selesaikan sistem $3 \times 3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan syarat awal $y(0)=1, y'(0)=0, y''(0)=-1$, sistemnya adalah $c_1+c_2+c_3=1$, $c_1+2c_2+3c_3=0$, $c_1+4c_2+9c_3=-1$. Eliminasi: $c_2+2c_3=-1$ dan $3c_2+8c_3=-2 \implies 2c_3=1 \implies c_3=\frac{1}{2}, c_2=-2, c_1=\frac{5}{2}$. Cek: $y(0)=\frac{5}{2}-2+\frac{1}{2}=1$, $y'(0)=\frac{5}{2}-4+\frac{3}{2}=0$, $y''(0)=\frac{5}{2}-8+\frac{9}{2}=-1$! Latihan: ulangi untuk syarat awal $y(0)=0, y'(0)=1, y''(0)=5$.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini berkoefisien konstan sehingga tidak ada titik singular; bandingkan dengan Studi Kasus 4.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1, 2, 7D, 10C, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap verifikasi balik $y(0), y'(0), y''(0)$ pada solusi akhir orde tiga.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Persamaan Orde Tiga dengan Akar Berulang via Reduksi Orde</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan alur penurunan dari satu solusi diketahui $y_1 = e^{-x}$ menuju HDS lengkap untuk $y''' + 3y'' + 3y' + y = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun HDS berakar kembar tiga melalui reduksi orde, memverifikasi Wronskian, dan mengonversi basis [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $y = u e^{-x}$; penyederhanaan ke $u''' = 0$; konstruksi HDS $\{e^{-x}, xe^{-x}, x^2 e^{-x}\}$; verifikasi $W = 2e^{-3x}$ lewat sifat faktor bersama dan Abel; perubahan basis ke pusat $x_0=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model uji: $y''' + 3y'' + 3y' + y = 0$ ($p_2 = 3$) dengan HDS $\{e^{-x}, x e^{-x}, x^2 e^{-x}\}$ pada $\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y=ue^{-x}$: gunakan Leibniz sehingga tersisa $e^{-x}u'''=0$. 2. Integrasikan tiga kali: $u = c_0 + c_1 x + c_2 x^2$. 3. Hitung $W = (e^{-x})^3 W(1, x, x^2) = 2e^{-3x}$. 4. Cek Abel: $W(0)e^{-3x} = 2e^{-3x}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk MNA di $x_0=1$ dengan $y(1)=2, y'(1)=0, y''(1)=4$, gunakan basis tergeser $\{e^{-(x-1)}, (x-1)e^{-(x-1)}, (x-1)^2 e^{-(x-1)}\}$. Letakkan $s=x-1$: $y = e^{-s}(a_0 + a_1 s + a_2 s^2)$. Didapat $a_0=2$, $a_1-a_0=0 \implies a_1=2$, $2a_2 - 2a_1 + a_0 = 4 \implies 2a_2 - 2 = 4 \implies a_2=3$. Cek di $s=0$: $y=2, y'=0, y''=4$! Latihan: nyatakan solusi tersebut dalam basis awal $\{e^{-x}, xe^{-x}, x^2 e^{-x}\}$.</p>
  <h4>Batas Cakupan</h4><p>Reduksi orde tiga langkah langsung menghasilkan $u'''=0$ hanya karena multiplisitas akar tepat $3$.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7C, 10C, 13D sampai 13E, dan 16E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $2$ saat menghitung $y''(0)$ dari suku $a_2 s^2$ pada basis tergeser.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Persamaan Orde Tiga dengan Pasangan Akar Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Membangun HDS real untuk $y''' - y'' + y' - y = 0$ dan mengujinya terhadap Identitas Abel dan superposisi kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak HDS real dari campuran akar real dan kompleks pada persamaan orde tiga serta memverifikasi Wronskiannya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi solusi $e^x$ dan $e^{\pm ix}$; ekstraksi real $\{e^x, \cos x, \sin x\}$; perhitungan Wronskian orde tiga ($W = 2e^x$); uji silang Abel ($p_2=-1 \implies e^x$); pemecahan MNA.</p>
  <h4>Definisi &amp; notasi</h4><p>Model uji: $y''' - y'' + y' - y = 0$ pada $\mathbb{R}$, dengan HDS real $\{e^x, \cos x, \sin x\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ketiga fungsi memenuhi $L[y]=0$. 2. Susun matriks Wronski $3 \times 3$: baris 1 $[e^x, \cos x, \sin x]$, baris 2 $[e^x, -\sin x, \cos x]$, baris 3 $[e^x, -\cos x, -\sin x]$. 3. Hitung determinan (tambahkan baris 1 ke baris 3!): baris 3 menjadi $[2e^x, 0, 0]$, ekspansi langsung memberi $W = 2e^x(\cos^2 x + \sin^2 x) = 2e^x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $y(0)=2, y'(0)=1, y''(0)=0$, sistemnya: $c_1+c_2=2$, $c_1+c_3=1$, $c_1-c_2=0$. Langsung didapat $c_1=1, c_2=1, c_3=0$, sehingga $y(x) = e^x + \cos x$. Cek: $y(0)=2, y'(0)=1, y''(0)=1-1=0$! Latihan: selesaikan MNA $y''' - y'' + y' - y = 2e^{2x}$ dengan $y(0)=y'(0)=y''(0)=0$ bila diketahui $y_p = \frac{2}{5}e^{2x}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan ke persamaan dengan koefisien kompleks.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4C, 11D, 12D, dan 14A.</p>
  <h4>Kesalahan umum</h4><p>Gagal memanfaatkan operasi baris elementer (baris 3 + baris 1) yang menyederhanakan determinan dalam satu langkah.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Persamaan Cauchy-Euler Orde Tiga dengan Domain Terputus</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis $x^3 y''' - 3x^2 y'' + 6xy' - 6y = 0$ yang berakar indisial $1, 2, 3$ beserta singularitas di $x=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit domain, HDS, Wronskian, dan Identitas Abel pada persamaan koefisien variabel orde tiga [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Normalisasi ke bentuk baku $y''' - \frac{3}{x}y'' + \frac{6}{x^2}y' - \frac{6}{x^3}y = 0$; titik singular $x=0$; HDS $\{x, x^2, x^3\}$; perhitungan $W = 2x^3$; kecocokan Abel; perbedaan domain $(0,\infty)$ dan $(-\infty,0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model uji: $x^3 y''' - 3x^2 y'' + 6xy' - 6y = 0$ dengan $p_2(x) = -3/x$ pada masing-masing cabang $(0,\infty)$ atau $(-\infty, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y=x^r$: $r(r-1)(r-2) - 3r(r-1) + 6r - 6 = (r-1)(r-2)(r-3) = 0$. 2. HDS: $\{x, x^2, x^3\}$. 3. Wronskian: $W = \det\begin{bmatrix}x&x^2&x^3\\1&2x&3x^2\\0&2&6x\end{bmatrix} = 2x^3$. 4. Cek Abel: $W(1)\exp(\int_1^x \frac{3}{t}\,dt) = 2x^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk MNA di $x_0 = 1$ dengan $y(1)=0, y'(1)=1, y''(1)=2$, sistemnya $c_1+c_2+c_3=0$, $c_1+2c_2+3c_3=1$, $2c_2+6c_3=2$. Dari persamaan ketiga $c_2+3c_3=1$; kurangkan dari kedua memberi $c_1+c_2=0 \implies c_3=0, c_2=1, c_1=-1$, jadi $y(x) = x^2 - x$ pada $(0,\infty)$. Cek: $y(1)=0, y'(1)=2-1=1, y''(1)=2$! Latihan: selidiki apa yang terjadi pada $W(x)$ saat $x \to 0^+$ dan mengapa syarat awal tidak dapat dipasang di $x_0 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Meski solusi polinomial $x, x^2, x^3$ terdefinisi di seluruh $\mathbb{R}$, teorema ketunggalan hanya menjamin di cabang $(0,\infty)$ atau $(-\infty,0)$.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 17 dan Bab 18 secara lengkap.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor $p_2 = -3x^2$ (sebelum normalisasi) dalam perhitungan Identitas Abel.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Persamaan Orde Empat y^{(4)} - y = 0</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan akar real dan kompleks sekaligus pada persamaan orde empat beserta pembandingan dua HDS ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun HDS orde empat $\{e^x, e^{-x}, \cos x, \sin x\}$, mengonversinya ke $\{\cosh x, \sinh x, \cos x, \sin x\}$, dan menghitung Wronskiannya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Empat akar kompleks $r = 1, -1, i, -i$; pembandingan dua HDS real; matriks perubahan basis blok diagonal $P$; perhitungan Wronskian konstan ($p_3 = 0$); pemasangan empat syarat awal di $x_0=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model uji: $y^{(4)} - y = 0$ pada $\mathbb{R}$ dengan $p_3 = 0$, sehingga Wronskian setiap HDS wajib bernilai konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan basis $\{\cosh x, \sinh x, \cos x, \sin x\}$ karena di $x=0$ nilai turunannya membentuk matriks sederhana. 2. Evaluasi matriks Wronski di $x=0$: baris 1 $[1,0,1,0]$, baris 2 $[0,1,0,1]$, baris 3 $[1,0,-1,0]$, baris 4 $[0,1,0,-1]$. 3. Hitung determinan ($W = -4$ konstan: cek dengan tukar baris 2 dan 3 memberi tanda minus, blok $\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ berdeterminan $-2$, dua blok memberi $(-2)(-2)=4$, dikali $-1$ dari tukar baris menjadi $-4$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk MNA $y(0)=2, y'(0)=0, y''(0)=0, y'''(0)=0$, didapat $c_1+c_3=2, c_1-c_3=0 \implies c_1=c_3=1$ dan $c_2=c_4=0$, sehingga $y(x) = \cosh x + \cos x$! Cek: $y(0)=2, y'(0)=0, y''(0)=1-1=0, y'''(0)=0$. Latihan: hitung $W(e^x, e^{-x}, \cos x, \sin x)$ menggunakan hukum transformasi $\det(P)$ dari Bab 16B.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan model balok Euler-Bernoulli (yang memuat $y^{(4)} = q(x)/EI$) dibahas pada rumpun terapan dan cabang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menutup seri studi kasus dengan contoh orde empat lengkap yang menggunakan Bab 10E, 11D, 12, dan 16B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda negatif akibat pertukaran baris ketika menghitung determinan blok matriks Wronski $4 \times 4$.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Induk dan Jembatan ke Buku Metode Solusi Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh alur kerja ruang solusi linier orde tinggi menjadi satu daftar periksa standar sebelum melangkah ke buku koefisien konstan dan variasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan daftar periksa 7 langkah untuk memvalidasi setiap analisis ruang solusi orde $n$ dan memetakan kesiapannya menuju buku berikutnya [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Tujuh langkah audit lengkap (klasifikasi, bentuk baku, domain, HDS, Wronskian/Abel, $y_h+y_p$, verifikasi MNA); peta kelanjutan ke metode koefisien konstan, koefisien tak tentu, dan variasi parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar Periksa Induk Buku 04 adalah urutan wajib validasi teoretis sebelum menganggap suatu jawaban persamaan diferensial linier orde $n$ sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan kelinearan dan identifikasi orde $n$. 2. Ubah ke bentuk baku dan daftar titik singular. 3. Pilih interval terbuka terbesar $I$ memuat $x_0$. 4. Tentukan $n$ solusi homogen dan cek $L[y_j]=0$. 5. Pastikan $W(x_0) \neq 0$ dan uji silang terhadap Identitas Abel. 6. Tambahkan $y_p$ (bila tak homogen) serta uji $L[y_p]=f$. 7. Selesaikan MNA di $x_0$ dari $y_h+y_p$ dan verifikasi seluruh $n$ syarat awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terapkan tujuh langkah tersebut pada $x^2 y'' - 2xy' + 2y = 6$ dengan $y(1)=0, y'(1)=3$. Bentuk baku: $y''-\frac{2}{x}y'+\frac{2}{x^2}y=\frac{6}{x^2}$, $I=(0,\infty)$. HDS $\{x, x^2\}$, $W=x^2$ (cocok Abel), $y_p=3$ (cek $2(3)=6$). Syarat awal: $c_1+c_2+3=0$ dan $c_1+2c_2=3 \implies c_2=6, c_1=-9$, sehingga $y = -9x + 6x^2 + 3$. Cek di $x=1$: $-9+6+3=0$ dan $-9+12=3$! Latihan: jalankan ketujuh langkah pada $y''' - y' = 2$ dengan $y(0)=1, y'(0)=0, y''(0)=1$ (petunjuk: cari $y_p = -2x$).</p>
  <h4>Batas Cakupan</h4><p>Tahap berikutnya dalam rumpun 02 akan mengupas secara mendalam teknik sistematis mencari HDS koefisien konstan, koefisien tak tentu, serta variasi parameter.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 04 secara tuntas dan menyambung langsung ke Blueprint Buku 05 pada rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Melompati langkah pengecekan titik singular dan Identitas Abel pada soal ujian maupun pemodelan nyata.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>[S1] Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-12). Wiley. ISBN 978-1-119-77767-0. <a href="https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150">https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150</a></li>
<li>[S2] Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. ISBN 978-1-337-63251-5. <a href="https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061">https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061</a></li>
<li>[S3] Coddington, E. A., &amp; Levinson, N. (1984). <em>Theory of Ordinary Differential Equations</em> (cetak ulang; asli 1955, McGraw-Hill). R. E. Krieger. ISBN 0-89874-755-4. <a href="https://catalog.princeton.edu/catalog/993494213506421">https://catalog.princeton.edu/catalog/993494213506421</a></li>
</ul>
