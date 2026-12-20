<h1>Masalah Nilai Batas: Klasifikasi, Keberadaan, dan Spektrum</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> masalah nilai batas persamaan linier — keberadaan solusi, klasifikasi kondisi batas, serta spektrum masalah eigen; teori Sturm-Liouville menjadi milik Buku 30, penyelesaian melalui fungsi Green menjadi milik Buku 31, penerapan kondisi batas persamaan parsialnya menjadi milik rumpun 08.</p>

<details>
<summary><h2>Bab 1: Gagasan masalah nilai batas</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan konsep dasar masalah nilai batas (MNB) pada persamaan diferensial biasa linier orde dua, perbedaannya terhadap masalah nilai awal (MNA), serta alasan solusi MNB dapat tunggal, tidak ada, atau tak hingga banyaknya.</p>

  <details>
  <summary><h3>A. Syarat di dua ujung selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan mendasar antara syarat di satu titik awal dan syarat yang terbagi pada dua ujung selang $[a, b]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi domain tertutup $[a, b]$ dengan $a < b$.</li>
    <li>Syarat batas terpisah di $x = a$ dan $x = b$.</li>
    <li>Bentuk umum ODE linier orde dua $y'' + p(x)y' + q(x)y = r(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai batas dua titik memasangkan ODE orde dua $y'' + p(x)y' + q(x)y = r(x)$ pada selang $[a, b]$ dengan dua syarat yang melibatkan nilai $y$ atau $y'$ di kedua ujung $a$ dan $b$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengenali MNB:</p>
  <ol>
    <li>Identifikasi orde tertinggi ODE dan pastikan tersedia tepat dua syarat tambahan.</li>
    <li>Periksa titik evaluasi syarat: bila berbeda ($a$ dan $b$), sistem adalah MNB.</li>
    <li>Tentukan apakah suku pemaksa $r(x)$ dan syarat batas bernilai nol (homogen) atau tidak.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Persamaan $y'' + 4y = 0$ dengan $y(0) = 0$ dan $y(\pi/2) = 1$ adalah MNB dua titik; dari solusi umum $y = C_1\cos(2x) + C_2\sin(2x)$, $y(0) = 0$ memberi $C_1 = 0$, lalu $y(\pi/2) = C_2\sin(\pi) = 0 \neq 1$ menunjukkan tidak ada solusi.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Klasifikasikan $y'' - y = 0$, $y(0) = 1$, $y'(0) = 0$ sebagai MNA atau MNB.</li>
    <li>Tulis satu contoh MNB homogen pada $[0, 1]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengenalan MNB linier orde dua dua titik; masalah tiga titik dan PDE berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi klasifikasi syarat batas pada Bab 2 dan perbandingan keberadaan solusi pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap ODE linier dengan dua syarat pasti memiliki solusi tunggal seperti pada MNA.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan MNA dan MNB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jaminan teorema keberadaan-ketunggalan MNA terhadap perilaku spektral MNB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Picard-Lindelöf untuk MNA linier dengan koefisien kontinu.</li>
    <li>Hilangnya jaminan ketunggalan pada MNB.</li>
    <li>Interpretasi geometris: menembak kurva dari $x = a$ agar tepat mengenai target di $x = b$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MNA linier, $y(a)$ dan $y'(a)$ mengunci tepat satu lintasan lokal/global; pada MNB, kemiringan awal $y'(a) = s$ bebas dan dipilih agar syarat di $x = b$ terpenuhi. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membandingkan MNA dan MNB:</p>
  <ol>
    <li>Tuliskan solusi umum $y(x) = C_1 y_1(x) + C_2 y_2(x) + y_p(x)$.</li>
    <li>Bentuk sistem aljabar linier $2 \times 2$ untuk $(C_1, C_2)$.</li>
    <li>Periksa determinan matriks syarat batas: tak nol berarti solusi tunggal, nol berarti tidak ada atau tak hingga solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 0$: MNA $y(0)=0, y'(0)=1$ memberi solusi tunggal $y = \sin x$, sedangkan MNB $y(0)=0, y(\pi)=0$ memiliki solusi tak hingga $y = C\sin x$ untuk sebarang $C \in \mathbb{R}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung determinan matriks syarat batas untuk $y'' + y = 0$, $y(0) = 0$, $y(\pi/2) = 1$.</li>
    <li>Jelaskan secara geometris mengapa $y'' + y = 0$, $y(0) = 0$, $y(\pi) = 1$ gagal memiliki solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ODE linier orde dua; ketunggalan MNA nonlinear tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep aljabar determinan ke syarat keberadaan pada Bab 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sifat solusi tunggal MNA dengan perilaku MNB.</p>

  </details>

  <details>
  <summary><h3>C. Contoh fisik sederhana di dua ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah fisik satu dimensi berbatas seperti suhu batang tunak dan lendutan tali sebagai MNB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi suhu tunak pada batang $T''(x) = -Q(x)/k$.</li>
    <li>Defleksi tali tegang akibat beban merata $T_0 u''(x) = -f(x)$.</li>
    <li>Makna fisis syarat tetap di ujung (suhu dijaga konstan, tali dijepit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model tunak satu dimensi pada batang panjang $L$ dengan ujung bersuhu tetap $T(0) = T_a$ dan $T(L) = T_b$ berbentuk $T''(x) = -Q(x)/k$ dengan $x \in [0, L]$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap pemodelan MNB fisik:</p>
  <ol>
    <li>Tetapkan variabel ruang $x \in [0, L]$ dan fungsi tak diketahui.</li>
    <li>Turunkan persamaan kesetimbangan tunak lokal.</li>
    <li>Terjemahkan kondisi fisik ujung kiri dan kanan menjadi persamaan batas matematis.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Batang tanpa sumber panas ($Q = 0$) dengan $T(0) = 20^\circ\text{C}$ dan $T(2) = 100^\circ\text{C}$ memenuhi $T''(x) = 0$, memberi solusi tunggal linier $T(x) = 20 + 40x$ dengan fluks seragam.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan suhu tunak batang $L = 4$ jika $T(0) = 10$, $T(4) = 50$, dan $T'' = 0$.</li>
    <li>Selesaikan $T'' = -2$ dengan $T(0) = 0$ dan $T(1) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup model ODE tunak 1D; persamaan panas bergantung waktu masuk rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju soal cerita balok tertumpu (Bab 16) dan kawat bergetar (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi tanda negatif pada sumber panas atau arah gaya beban.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk sistem matriks untuk konstanta integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat batas sebagai sistem linier $M\mathbf{c} = \mathbf{b}$ dari basis solusi fundamental.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan fundamental $\{y_1, y_2\}$ dengan Wronskian $W(y_1, y_2) \neq 0$.</li>
    <li>Fungsional batas $B_1[y] = \gamma_1$ dan $B_2[y] = \gamma_2$.</li>
    <li>Matriks karakteristik batas $M_{ij} = B_i[y_j]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y = c_1 y_1 + c_2 y_2 + y_p$ dan $B_i$ linier, maka $B_i[y] = \gamma_i$ ekivalen dengan $M\mathbf{c} = \mathbf{b}$ dengan $b_i = \gamma_i - B_i[y_p]$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membentuk matriks batas:</p>
  <ol>
    <li>Cari solusi homogen $y_1, y_2$ dan satu solusi khusus $y_p$.</li>
    <li>Evaluasi $B_1[y_1], B_1[y_2], B_2[y_1], B_2[y_2]$ untuk mengisi $M$.</li>
    <li>Hitung $\det(M)$ untuk memutuskan klasifikasi solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' - y = 0$, $y(0) = 1$, $y(1) = e$ dengan $y_1 = e^x, y_2 = e^{-x}$: $M = \begin{pmatrix} 1 & 1 \\ e & e^{-1} \end{pmatrix}$, $\det(M) = e^{-1} - e \neq 0$, memberi $c_1 = 1, c_2 = 0$, yakni $y(x) = e^x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Susun matriks $M$ untuk $y'' + y = 0$ dengan $y(0) = 0, y'(L) = 0$.</li>
    <li>Tentukan nilai $L > 0$ terkecil sehingga $\det(M) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk ODE linier dengan syarat batas terpisah maupun tak terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti uji keberadaan dan ketunggalan pada Bab 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kontribusi $B_i[y_p]$ pada ruas kanan vektor $\mathbf{b}$.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kewajaran dan verifikasi substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kandidat solusi MNB dengan substitusi ganda ke ODE dan ke kedua syarat batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji residu ODE $L[y](x) - r(x) \equiv 0$ pada $[a, b]$.</li>
    <li>Uji residu batas $B_1[y] - \gamma_1 = 0$ dan $B_2[y] - \gamma_2 = 0$.</li>
    <li>Uji simetri dan rentang ekstrem fisik (prinsip maksimum sederhana).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah fungsi $y \in C^2([a, b])$ sah disebut solusi klasik MNB hanya bila memenuhi persamaan diferensial sekaligus kedua syarat batas secara eksak. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa verifikasi:</p>
  <ol>
    <li>Hitung $y'(x)$ dan $y''(x)$ lalu substitusikan ke sisi kiri ODE.</li>
    <li>Evaluasi $y$ dan/atau $y'$ di ujung $x = a$ dan $x = b$.</li>
    <li>Bandingkan perilaku kualitatif (mis. kecekungan dan tanda) terhadap beban atau sumber.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Uji $y(x) = 1 - \cos x - \sin x$ pada $y'' + y = 1$, $y(0) = 0$, $y(\pi/2) = 0$: $y'' + y = (\cos x + \sin x) + (1 - \cos x - \sin x) = 1$, $y(0) = 0$, dan $y(\pi/2) = 1 - 0 - 1 = 0$. Valid.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $y(x) = 2x + (1 - \pi/2)\sin(2x)$ pada $y'' + 4y = 8x$, $y(0)=0$, $y(\pi/4)=1$.</li>
    <li>Temukan bagian mana yang gagal pada $y(x) = \sin x$ untuk $y'' + y = 0$, $y(0)=0$, $y(\pi/2)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup verifikasi analitik klasik; skema numerik beda hingga di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi kebiasaan wajib pada setiap bab latihan hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu syarat batas lalu langsung menyatakan solusi benar.</p>

  </details>

  <details>
  <summary><h3>F. Notasi operator linier dan ringkasan peta buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan MNB dalam notasi operator linier $Ly = r$ beserta peta posisi buku dalam rumpun 07.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator $L[y] = y'' + p(x)y' + q(x)y$.</li>
    <li>Pembedaan antara batas cakupan Buku 28, Buku 30 (Sturm-Liouville), dan Buku 31 (fungsi Green).</li>
    <li>Konvensi penandaan nilai eigen $\lambda$ dan fungsi eigen $\phi(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi ringkas $Ly = r$ pada $(a, b)$ dengan $B_1 y = \gamma_1$, $B_2 y = \gamma_2$ menyatukan analisis homogen, tak homogen, dan masalah eigen. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menstandarkan notasi MNB:</p>
  <ol>
    <li>Ubah ODE ke bentuk baku sehingga koefisien $y''$ bernilai $1$ (bila $a_2(x) \neq 0$).</li>
    <li>Kelompokkan suku bebas $x$ ke ruas kanan sebagai $r(x)$.</li>
    <li>Catat syarat batas sebagai pasangan $(B_1, B_2)$ dengan nilai $(\gamma_1, \gamma_2)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Persamaan $2y'' - 6y' + 4y = 10\sin x$ ditulis baku menjadi $y'' - 3y' + 2y = 5\sin x$, sehingga $L = D^2 - 3D + 2$ dan $r(x) = 5\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis $x^2 y'' + xy' + (x^2 - 1)y = 0$ dalam bentuk baku pada $[1, 2]$.</li>
    <li>Identifikasi operator $L$ pada $y'' + \lambda y = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori operator swa-adjoin Sturm-Liouville dibahas sistematis pada Buku 30, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan notasi seragam untuk Bab 3–9 dan Bab 16–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembagian ruas kanan saat membagi ODE dengan koefisien $y''$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Jenis syarat batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan lima jenis syarat batas utama pada MNB linier orde dua: Dirichlet, Neumann, Robin (campuran di satu ujung), campuran antar-ujung, dan periodik.</p>

  <details>
  <summary><h3>A. Syarat batas Dirichlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan dan menyelesaikan MNB sederhana dengan syarat batas nilai fungsi di kedua ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y(a) = \alpha$, $y(b) = \beta$.</li>
    <li>Homogen ($\alpha = \beta = 0$) vs tak homogen.</li>
    <li>Makna fisis: ujung tertahan, suhu atau potensial tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Dirichlet menetapkan secara langsung nilai fungsi solusi di kedua titik ujung: $y(a) = \alpha$ dan $y(b) = \beta$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan syarat Dirichlet:</p>
  <ol>
    <li>Tentukan solusi umum $y(x) = c_1 y_1(x) + c_2 y_2(x) + y_p(x)$.</li>
    <li>Substitusi $x = a$ dan $x = b$ langsung ke $y(x)$ tanpa menurunkan.</li>
    <li>Selesaikan sistem dua persamaan linier untuk $c_1, c_2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 2$, $y(0) = 1$, $y(1) = 4$: $y = x^2 + c_1 x + c_2$. Dari $y(0)=1 \Rightarrow c_2=1$, $y(1)=4 \Rightarrow 1 + c_1 + 1 = 4 \Rightarrow c_1=2$, jadi $y(x) = x^2 + 2x + 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' = 6x$ dengan $y(0) = 0, y(1) = 3$.</li>
    <li>Tentukan kondisi pada $\alpha, \beta$ agar $y'' = 0$ memberi fungsi konstan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas Dirichlet linier pada selang terbatas $[a, b]$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar latihan khusus pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai $\alpha$ dan $\beta$ saat menyusun persamaan $c_1, c_2$.</p>

  </details>

  <details>
  <summary><h3>B. Syarat batas Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat batas turunan pertama serta mengenali syarat kompatibilitas integral pada kasus homogen $y'' = r(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y'(a) = \alpha$, $y'(b) = \beta$.</li>
    <li>Makna fisis: fluks panas nol (terisolasi) atau gaya geser ujung bebas.</li>
    <li>Ketaktertunggalan solusi berupa pergeseran konstanta $y(x) + C$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Neumann menetapkan nilai turunan pertama di kedua ujung: $y'(a) = \alpha$ dan $y'(b) = \beta$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan MNB Neumann:</p>
  <ol>
    <li>Diferensialkan solusi umum untuk memperoleh $y'(x)$.</li>
    <li>Terapkan $y'(a) = \alpha$ dan $y'(b) = \beta$.</li>
    <li>Periksa syarat konsistensi $\int_a^b r(x)\,dx = \beta - \alpha$ khusus pada ODE $y'' = r(x)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 2x$, $y'(0) = 0$, $y'(1) = 1$: integral ruas kanan $\int_0^1 2x\,dx = 1 = y'(1) - y'(0)$ cocok! Diperoleh $y'(x) = x^2$, sehingga $y(x) = \frac{1}{3}x^3 + C$ (tak hingga solusi berbeda konstanta $C$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Periksa apakah $y'' = 1$, $y'(0) = 0$, $y'(1) = 0$ memiliki solusi.</li>
    <li>Selesaikan $y'' - y = 2$, $y'(0) = 0$, $y'(1) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan dan sifat dasar; latihan intensif Neumann berada di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan besar dalam contoh tanpa solusi (Bab 6) dan banyak solusi (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat $y'(a) = y'(b) = 0$ selalu menghasilkan solusi $y(x) \equiv 0$.</p>

  </details>

  <details>
  <summary><h3>C. Syarat batas Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun syarat batas kombinasi linier fungsi dan turunannya pada masing-masing ujung selang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $\alpha_1 y(a) + \alpha_2 y'(a) = \gamma_1$ dan $\beta_1 y(b) + \beta_2 y'(b) = \gamma_2$.</li>
    <li>Syarat fisik konveksi Newton $kT'(L) + h(T(L) - T_\infty) = 0$.</li>
    <li>Arah tanda normal keluar pada ujung kiri vs ujung kanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Robin (jenis ketiga) mengaitkan kombinasi linier $y$ dan $y'$ di ujung yang sama: $\alpha_1 y(a) + \alpha_2 y'(a) = \gamma_1$ dengan $(\alpha_1, \alpha_2) \neq (0, 0)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan syarat Robin:</p>
  <ol>
    <li>Hitung $y(x)$ dan $y'(x)$ dari solusi umum.</li>
    <li>Bentuk kombinasi linier sesuai koefisien $\alpha_i$ di $x=a$ dan $\beta_i$ di $x=b$.</li>
    <li>Perhatikan tanda fisis fluks keluar pada $x = a$ (negatif) dan $x = b$ (positif).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' = 0$ dengan $y(0) = 0$ dan $y'(1) + y(1) = 4$: $y = c_1 x + c_2$, $y(0)=0 \Rightarrow c_2=0$, lalu $c_1 + c_1 = 4 \Rightarrow c_1 = 2$, jadi $y(x) = 2x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' = 0$ dengan $y(0) - y'(0) = 0$ dan $y(1) = 2$.</li>
    <li>Tulis syarat konveksi panas di $x = L$ ke dalam bentuk Robin baku.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis spektral persamaan transendental Robin dibahas lanjut pada Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Dirichlet ($\alpha_2=0$) dan Neumann ($\alpha_1=0$) dalam satu kerangka.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada hukum pendinginan Newton di ujung kiri vs ujung kanan.</p>

  </details>

  <details>
  <summary><h3>D. Syarat batas campuran antar-ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menyelesaikan MNB bertipe Dirichlet di satu ujung dan Neumann di ujung lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y(a) = \alpha$, $y'(b) = \beta$ atau $y'(a) = \alpha$, $y(b) = \beta$.</li>
    <li>Model fisis: batang terjepit di satu sisi dan bebas di sisi lain.</li>
    <li>Hilangnya modus konstan $\lambda = 0$ dibanding Neumann murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas campuran (mixed) memasangkan kondisi Dirichlet pada satu ujung selang dengan kondisi Neumann atau Robin pada ujung lawannya. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan MNB campuran:</p>
  <ol>
    <li>Identifikasi ujung mana yang mengunci nilai fungsi dan ujung mana yang mengunci turunan.</li>
    <li>Substitusikan $y$ di ujung Dirichlet dan $y'$ di ujung Neumann.</li>
    <li>Selesaikan sistem aljabar untuk $(c_1, c_2)$ dan uji kembali.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 0$ dengan $y(0) = 0$ dan $y'(\pi/2) = 2$: $y = c_2\sin x$, $y'(x) = c_2\cos x$, sehingga $y'(\pi/2) = 0 \neq 2$ (tidak ada solusi). Jika $y'(0) = 2$ dan $y(\pi/2) = 0$, maka $c_2 = 2$, $c_1 = 0$, solusi $y = 2\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' = -1$ dengan $y(0) = 0, y'(1) = 0$.</li>
    <li>Tentukan apakah $y'' = 0, y(0) = 1, y'(L) = 0$ selalu punya solusi tunggal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup syarat batas integral non-lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada perbandingan spektrum Bab 10 dan perumusan kolom jepit-bebas Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menerapkan $y$ alih-alih $y'$ pada ujung Neumann.</p>

  </details>

  <details>
  <summary><h3>E. Syarat batas periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat batas periodik $y(a) = y(b)$ dan $y'(a) = y'(b)$ pada domain melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $y(-L) = y(L)$ dan $y'(-L) = y'(L)$.</li>
    <li>Geometri cincin/lingkaran tanpa ujung fisik.</li>
    <li>Munculnya nilai eigen ganda (dua fungsi eigen bebas linier: $\cos$ dan $\sin$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas periodik menuntut kesamaan nilai fungsi dan turunan pertamanya di kedua ujung selang: $y(a) = y(b)$ dan $y'(a) = y'(b)$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan syarat periodik:</p>
  <ol>
    <li>Evaluasi $y(b) - y(a) = 0$ dan $y'(b) - y'(a) = 0$.</li>
    <li>Untuk $y'' + \lambda y = 0$ pada $[-L, L]$, gunakan solusi basis $\cos(kx)$ dan $\sin(kx)$.</li>
    <li>Catat bahwa $\lambda = 0$ adalah nilai eigen dengan fungsi eigen konstan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + \lambda y = 0$ dengan $y(-\pi)=y(\pi)$ dan $y'(-\pi)=y'(\pi)$: diperoleh $\lambda_0 = 0$ ($\phi_0 = 1$) dan $\lambda_n = n^2$ untuk $n \ge 1$ dengan pasangan eigen $\cos(nx), \sin(nx)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai eigen positif terkecil untuk $y'' + \lambda y = 0$, $y(0)=y(4)$, $y'(0)=y'(4)$.</li>
    <li>Buktikan $y(x) = \cos(\pi x)$ memenuhi syarat periodik pada $[-1, 1]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Deret Fourier lengkap tidak diturunkan di sini (dibahas pada rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi lima syarat batas baku sebelum tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan hanya $y(a)=y(b)$ tanpa syarat kontinuitas kemiringan $y'(a)=y'(b)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Masalah nilai batas homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah MNB homogen ($Ly = 0$, $B_1 y = 0$, $B_2 y = 0$), keberadaan solusi trivial, dan syarat munculnya solusi nontrivial.</p>

  <details>
  <summary><h3>A. Definisi homogenitas ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan homogenitas pada persamaan diferensial dari homogenitas pada syarat batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ODE homogen: $r(x) \equiv 0$.</li>
    <li>Syarat batas homogen: $\gamma_1 = \gamma_2 = 0$.</li>
    <li>Sifat ruang vektor himpunan solusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MNB disebut homogen jika dan hanya jika baik ODE ($Ly = 0$) maupun kedua syarat batasnya ($B_1 y = 0$, $B_2 y = 0$) homogen. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memeriksa homogenitas ganda:</p>
  <ol>
    <li>Pastikan tidak ada suku pemaksa bebas $y$ pada ODE.</li>
    <li>Pastikan ruas kanan kedua syarat batas bernilai nol.</li>
    <li>Uji prinsip superposisi: jika $y_1, y_2$ solusi, maka $ay_1 + by_2$ juga solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Masalah $y'' + 2y' + y = 0$, $y(0) = 0$, $y(1) = 0$ homogen ganda. Sebaliknya, $y'' + y = 0$, $y(0) = 0$, $y(1) = 1$ bukan MNB homogen meski ODE-nya homogen.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan mana yang homogen ganda: (a) $y'' + y = 0, y(0)=y(1)=0$; (b) $y'' = x, y(0)=y(1)=0$.</li>
    <li>Buktikan $y \equiv 0$ selalu menjadi solusi MNB homogen ganda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus operator dan fungsional batas linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat dekomposisi homogen–tak homogen pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut MNB homogen hanya karena ruas kanan ODE nol padahal $\gamma_2 \neq 0$.</p>

  </details>

  <details>
  <summary><h3>B. Solusi trivial dan kapan ia tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $y \equiv 0$ adalah satu-satunya solusi ketika determinan syarat batas tak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem homogen $M\mathbf{c} = \mathbf{0}$.</li>
    <li>Hubungan $\det(M) \neq 0 \iff \mathbf{c} = \mathbf{0}$.</li>
    <li>Contoh $y'' - k^2 y = 0$ dengan Dirichlet homogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk MNB homogen $M\mathbf{c} = \mathbf{0}$, solusi trivial $y \equiv 0$ bersifat tunggal jika dan hanya jika $\det(M) \neq 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji ketunggalan trivial:</p>
  <ol>
    <li>Tulis basis fundamental $y_1, y_2$ dan bangun matriks $M$.</li>
    <li>Hitung $\det(M)$.</li>
    <li>Simpulkan: jika $\det(M) \neq 0$, tidak ada solusi nontrivial.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' - y = 0$ dengan $y(0)=0, y(L)=0$ ($L > 0$): gunakan $y = c_1\cosh x + c_2\sinh x$. Dari $y(0)=0 \Rightarrow c_1=0$, $y(L) = c_2\sinh L = 0 \Rightarrow c_2=0$ karena $\sinh L > 0$. Jadi hanya $y \equiv 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $y'' - 4y = 0$, $y(0)=0$, $y(1)=0$ hanya memiliki solusi trivial.</li>
    <li>Uji apakah $y'' + y = 0$, $y(0)=0$, $y(1)=0$ memiliki solusi nontrivial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koefisien konstan dan kasus elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras langsung terhadap solusi nontrivial pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y'' - y = 0$ dapat menghasilkan osilasi nontrivial pada batas Dirichlet nol.</p>

  </details>

  <details>
  <summary><h3>C. Solusi nontrivial dan syarat determinan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kondisi parameter sehingga MNB homogen memiliki solusi nontrivial tak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik $\det(M) = 0$.</li>
    <li>Keberadaan vektor eigen tak nol $\mathbf{c} \neq \mathbf{0}$.</li>
    <li>Kebebasan faktor skala $C \neq 0$ pada solusi nontrivial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MNB homogen memiliki solusi nontrivial jika dan hanya jika matriks syarat batas $M$ singular, yakni $\det(M) = 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari solusi nontrivial:</p>
  <ol>
    <li>Tuliskan solusi umum bergantung parameter (mis. $k$ atau $\omega$).</li>
    <li>Terapkan kedua syarat batas untuk membentuk $M\mathbf{c} = \mathbf{0}$.</li>
    <li>Selesaikan $\det(M) = 0$, lalu substitusi balik untuk memperoleh keluarga solusi $C\phi(x)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + k^2 y = 0$ ($k > 0$), $y(0)=0$, $y(L)=0$: $c_1=0$ dan $c_2\sin(kL)=0$. Solusi nontrivial ada bila $\sin(kL) = 0$, yaitu $k = n\pi/L$ ($n=1,2,3,\dots$) dengan $y_n = C\sin(n\pi x/L)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai $k > 0$ agar $y'' + k^2 y = 0$, $y'(0)=0$, $y'(L)=0$ punya solusi nontrivial.</li>
    <li>Tulis bentuk umum solusi nontrivial pada $y'' + 9y = 0$, $y(0)=0$, $y(\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penamaan formal spektrum dan eigen dibahas tuntas pada Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 4 (pengaruh ke kasus tak homogen) dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas dengan $\sin(kL)$ tanpa memeriksa kasus $\sin(kL) = 0$.</p>

  </details>

  <details>
  <summary><h3>D. Ruang solusi dan dimensi kernel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ruang solusi MNB homogen (0, 1, atau 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kernel operator batas $\ker(L_B)$.</li>
    <li>Kasus $\text{rank}(M) = 2$ (dimensi 0), $\text{rank}(M) = 1$ (dimensi 1), $\text{rank}(M) = 0$ (dimensi 2).</li>
    <li>Contoh dimensi 2 pada syarat periodik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ODE orde dua dengan dua syarat batas bebas, dimensi ruang solusi MNB homogen adalah $2 - \text{rank}(M) \in \{0, 1, 2\}$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung dimensi ruang solusi:</p>
  <ol>
    <li>Bangun matriks $2 \times 2$ bernama $M$.</li>
    <li>Hitung $\text{rank}(M)$.</li>
    <li>Tentukan basis sebanyak $2 - \text{rank}(M)$ vektor.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = 0$ dengan syarat periodik $y(0)=y(2\pi)$, $y'(0)=y'(2\pi)$: kedua $\cos x$ dan $\sin x$ memenuhi batas, sehingga $M = 0_{2\times 2}$, $\text{rank}(M) = 0$, dan dimensi ruang solusi adalah $2$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan dimensi ruang solusi $y'' + 4y = 0$, $y(0)=0$, $y(\pi)=0$.</li>
    <li>Dapatkah MNB Dirichlet pada $[0, L]$ ($L > 0$) memiliki ruang solusi berdimensi 2?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus ODE linier orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan parameter bebas pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap nilai eigen selalu hanya memiliki satu fungsi eigen bebas linier.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh faktor peredam terhadap solusi nontrivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa suku redaman $by'$ tidak mengubah karakter eksponensial pada kasus homogen Dirichlet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y'' + 2\zeta y' + k^2 y = 0$.</li>
    <li>Transformasi $y(x) = e^{-\zeta x} u(x)$.</li>
    <li>Syarat batas tetap $u(a)=u(b)=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan substitusi $y = e^{-\zeta x} u(x)$, persamaan $y'' + 2\zeta y' + k^2 y = 0$ tereduksi menjadi $u'' + (k^2 - \zeta^2)u = 0$ dengan syarat batas Dirichlet nol tetap berlaku bagi $u$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis suku peredam:</p>
  <ol>
    <li>Lakukan substitusi eksponensial $y = e^{-\zeta x} u(x)$.</li>
    <li>Periksa tanda diskriminan $\Delta = k^2 - \zeta^2$.</li>
    <li>Tentukan kondisi nontrivial: hanya mungkin bila $k^2 > \zeta^2$ dan $\sqrt{k^2 - \zeta^2} L = n\pi$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + 2y' + 5y = 0$, $y(0)=0$, $y(\pi/2)=0$: $\zeta = 1$, $k^2 - \zeta^2 = 4$, jadi $u = C\sin(2x)$, $u(\pi/2) = 0$ terpenuhi, menghasilkan $y(x) = Ce^{-x}\sin(2x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan MNB homogen $y'' - 2y' + 2y = 0$, $y(0)=0$, $y(\pi)=0$.</li>
    <li>Tunjukkan $y'' + 4y' + 4y = 0$, $y(0)=0$, $y(1)=0$ hanya punya solusi trivial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas koefisien konstan orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi menuju perubahan bentuk swa-adjoin pada Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa faktor $e^{-\zeta x}$ selalu positif sehingga tidak menambah akar nol baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Masalah nilai batas tak homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyelesaian MNB tak homogen baik akibat suku pemaksa $r(x) \neq 0$ maupun akibat syarat batas tak nol $\gamma_i \neq 0$, termasuk teknik homogenisasi syarat batas.</p>

  <details>
  <summary><h3>A. Sumber ketakhomogenan: ODE dan syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan MNB menjadi masalah dengan ODE tak homogen, batas tak homogen, atau keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga konfigurasi ketakhomogenan.</li>
    <li>Prinsip superposisi linier $y = y_r + y_B$.</li>
    <li>Keuntungan memecah submasalah agar lebih mudah diuji.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah MNB tak homogen $Ly = r$, $B_1 y = \gamma_1$, $B_2 y = \gamma_2$ dapat dipecah menjadi $y = y_r + y_B$, di mana $Ly_r = r, B_i y_r = 0$ dan $Ly_B = 0, B_i y_B = \gamma_i$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dekomposisi:</p>
  <ol>
    <li>Pisahkan masalah beban $r(x)$ dengan batas homogen.</li>
    <li>Pisahkan masalah batas $(\gamma_1, \gamma_2)$ dengan ODE homogen.</li>
    <li>Jumlahkan kedua solusi setelah masing-masing diverifikasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 2$, $y(0)=1$, $y(1)=3$: $y_r$ memenuhi $y_r''=2, y_r(0)=y_r(1)=0 \Rightarrow y_r = x^2 - x$; $y_B$ memenuhi $y_B''=0, y_B(0)=1, y_B(1)=3 \Rightarrow y_B = 1 + 2x$. Jumlahnya $y = x^2 + x + 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Pecah $y'' = -6x$, $y(0)=2$, $y(1)=5$ menjadi $y_r + y_B$.</li>
    <li>Verifikasi bahwa $y_r + y_B$ memenuhi ODE dan kedua syarat batas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid saat operator $L$ dan fungsional $B_i$ sama-sama linier.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar penting untuk homogenisasi batas pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua solusi yang keduanya memiliki syarat batas $\gamma_1, \gamma_2$ sehingga nilai ujung berlipat ganda.</p>

  </details>

  <details>
  <summary><h3>B. Homogenisasi syarat batas dengan fungsi pengangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah MNB berbatas tak homogen menjadi MNB berbatas homogen dengan menggeser variabel $u = y - w$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan fungsi pengangkat (lifting) $w(x)$ yang memenuhi $B_i w = \gamma_i$.</li>
    <li>Polinomial linier $w(x) = \alpha + \frac{\beta - \alpha}{b - a}(x - a)$ untuk Dirichlet.</li>
    <li>Suku pemaksa baru $\tilde{r}(x) = r(x) - Lw(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $w \in C^2([a, b])$ memenuhi $B_1 w = \gamma_1$ dan $B_2 w = \gamma_2$, maka $u = y - w$ memenuhi $Lu = r - Lw$ dengan syarat batas homogen $B_1 u = B_2 u = 0$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur homogenisasi batas:</p>
  <ol>
    <li>Pilih fungsi $w(x)$ sesederhana mungkin (sering linier) yang tepat memenuhi kedua batas.</li>
    <li>Hitung $Lw(x)$ lalu definisikan $\tilde{r}(x) = r(x) - Lw(x)$.</li>
    <li>Selesaikan $Lu = \tilde{r}$ berbatas nol, lalu kembalikan $y = u + w$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 0$, $y(0)=1$, $y(\pi/2)=2$: pilih $w(x) = 1 + \frac{2}{\pi}x$, sehingga $w'' = 0$ dan $Lw = w$. Maka $u = y - w$ memenuhi $u'' + u = -(1 + \frac{2}{\pi}x)$ dengan $u(0) = u(\pi/2) = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan fungsi pengangkat linier untuk $y(0)=3, y(2)=7$.</li>
    <li>Terapkan pengangkatan untuk $y'(0)=2, y'(1)=6$ menggunakan fungsi kuadrat $w(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah sifat ketunggalan atau singularitas operator $L_B$.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna ketika menyiapkan masalah untuk alternatif Fredholm (Bab 5) dan fungsi Green (Buku 31).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $Lw(x)$ dari ruas kanan $r(x)$.</p>

  </details>

  <details>
  <summary><h3>C. Metode solusi umum ditambah solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNB tak homogen secara langsung dengan $y = c_1 y_1 + c_2 y_2 + y_p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan $y_p$ (koefisien tak tentu atau variasi parameter).</li>
    <li>Penerapan syarat batas pada solusi <em>lengkap</em> $y$, bukan pada $y_h$ saja.</li>
    <li>Evaluasi sistem $M\mathbf{c} = \gamma - B[y_p]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MNB tak homogen diselesaikan dengan mencari satu solusi khusus $y_p$ dari $Ly = r$, membentuk $y = c_1 y_1 + c_2 y_2 + y_p$, lalu menentukan $c_1, c_2$ dari $B_i[y] = \gamma_i$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian langsung:</p>
  <ol>
    <li>Tentukan basis homogen $y_1, y_2$.</li>
    <li>Cari satu solusi khusus $y_p$ untuk $Ly = r$.</li>
    <li>Substitusikan $y = c_1 y_1 + c_2 y_2 + y_p$ ke kedua syarat batas untuk mencari $c_1, c_2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + 4y = 8x$, $y(0)=0$, $y(\pi/4)=1$: $y_p = 2x$, jadi $y = c_1\cos(2x) + c_2\sin(2x) + 2x$. Dari $y(0)=0 \Rightarrow c_1=0$; $y(\pi/4) = c_2 + \pi/2 = 1 \Rightarrow c_2 = 1 - \pi/2$, memberi $y = 2x + (1 - \pi/2)\sin(2x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' - y = 1$, $y(0)=0$, $y(1)=0$.</li>
    <li>Selesaikan $y'' + y = 2$, $y(0)=0$, $y(\pi/2)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada metode langsung sebelum uji alternatif Fredholm.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan berulang pada Bab 5, 6, 7, dan 14–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat batas pada $y_h$ terlebih dahulu lalu baru menambahkan $y_p$.</p>

  </details>

  <details>
  <summary><h3>D. Peran solusi khusus saat batas homogen resonan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa metode langsung tetap sah meski $M$ singular, asalkan $\gamma - B[y_p]$ berada pada ruang kolom $M$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan vektor residu batas $\mathbf{b} = \gamma - B[y_p]$ terhadap $\text{col}(M)$.</li>
    <li>Perbedaan kasus konsisten vs tak konsisten.</li>
    <li>Peluang munculnya solusi khusus sekuler seperti $x\sin x$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $\det(M) = 0$, sistem $M\mathbf{c} = \gamma - B[y_p]$ masih memiliki solusi bila dan hanya jika vektor $\mathbf{b}$ berada dalam ruang kolom matriks $M$. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnostik saat $\det(M) = 0$:</p>
  <ol>
    <li>Cari $y_p$ dengan hati-hati (gunakan variasi parameter atau tebakan resonan bila perlu).</li>
    <li>Hitung $\mathbf{b} = \gamma - B[y_p]$.</li>
    <li>Lakukan eliminasi Gauss pada matriks diperbesar $[M \mid \mathbf{b}]$ untuk cek konsistensi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = \cos x$, $y(0)=0$, $y(\pi)=0$: $y_p = \frac{1}{2}x\sin x$. Didapat $y_p(0)=0$ dan $y_p(\pi)=0$, sehingga $\mathbf{b} = (0,0)^T$, konsisten dengan $y(x) = \frac{1}{2}x\sin x + C\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Cek konsistensi $y'' + y = \sin x$, $y(0)=0$, $y(\pi)=0$ memakai $y_p = -\frac{1}{2}x\cos x$.</li>
    <li>Bandingkan nilai $y_p(\pi)$ pada kedua contoh.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti ortogonalitas umum diberikan lewat alternatif Fredholm pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung halus menuju Bab 6 (tanpa solusi) dan Bab 7 (banyak solusi).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan tidak ada solusi hanya karena $\det(M) = 0$ tanpa mengecek $\mathbf{b}$.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan algoritma MNB tak homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi tercepat (pengangkatan batas, superposisi, atau eliminasi matriks) untuk berbagai soal MNB tak homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta keputusan pemilihan strategi.</li>
    <li>Pengecekan cepat resonansi parameter.</li>
    <li>Standar verifikasi ganda pada hasil akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi optimal menyelesaikan MNB tak homogen memadukan uji homogen cepat ($\det M$) dengan pemilihan metode $y_p$ paling ringkas. <em>Rujukan: (Boyce, DiPrima, &amp; Meade, 2017).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keputusan praktis:</p>
  <ol>
    <li>Uji apakah $M$ singular pada masalah homogen padanan.</li>
    <li>Jika $\det M \neq 0$, hitung $y_p$ dan selesaikan $M\mathbf{c} = \gamma - B[y_p]$ untuk solusi tunggal.</li>
    <li>Jika $\det M = 0$, cek konsistensi $[M \mid \mathbf{b}]$ sebelum menyimpulkan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + 4y = 4$, $y(0)=0$, $y(\pi/2)=0$: $\det M = \sin(\pi) = 0$. Ambil $y_p = 1$, maka $y_p(0)=1$ dan $y_p(\pi/2)=1$. Diperlukan $c_1 + 1 = 0 \Rightarrow c_1=-1$ dan $-c_1 + 1 = 0 \Rightarrow c_1=1$, kontradiksi! Tidak ada solusi.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' + 4y = 4$, $y(0)=0$, $y(\pi/4)=0$.</li>
    <li>Jelaskan mengapa mengubah batas dari $\pi/2$ ke $\pi/4$ mengembalikan ketunggalan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan tak homogen elementer sebelum masuk teori keberadaan Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mencerminkan alur kerja audit solusi pada seluruh Bab 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengecekan konsistensi saat koefisien batas kebetulan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kapan solusi ada</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan syarat perlu dan cukup keberadaan serta ketunggalan solusi MNB linier melalui uji determinan matriks batas dan alternatif Fredholm.</p>

  <details>
  <summary><h3>A. Kriteria determinan batas tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema ekuivalensi: solusi MNB tak homogen tunggal jika dan hanya jika masalah homogen padanannya hanya punya solusi trivial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema keberadaan–ketunggalan MNB linier.</li>
    <li>Ekuivalensi $\det(M) \neq 0$ terhadap tidak adanya solusi nontrivial homogen.</li>
    <li>Independensi terhadap bentuk $r(x)$ dan $(\gamma_1, \gamma_2)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operator linier $L$ dengan koefisien kontinu pada $[a, b]$, MNB $Ly = r$, $B_i y = \gamma_i$ memiliki solusi tunggal untuk setiap $r$ dan $\gamma_i$ jika dan hanya jika masalah homogen padanannya ($r = 0, \gamma_i = 0$) hanya memiliki solusi trivial $y \equiv 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuktikan keberadaan dan ketunggalan:</p>
  <ol>
    <li>Tulis basis fundamental $y_1, y_2$ dari $Ly = 0$.</li>
    <li>Hitung $\det(M)$ dari $M_{ij} = B_i[y_j]$.</li>
    <li>Jika $\det(M) \neq 0$, pastikan solusi tunggal ada untuk seluruh ruas kanan kontinu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = r(x)$, $y(0) = \alpha$, $y(\pi/2) = \beta$: $M = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, $\det(M) = 1 \neq 0$. Maka untuk sebarang $r(x)$ kontinu dan sebarang $\alpha, \beta$, solusi tunggal dijamin ada.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $y'' - 9y = r(x)$, $y(0)=\alpha, y(1)=\beta$ selalu punya solusi tunggal.</li>
    <li>Tentukan semua $L > 0$ sehingga $y'' + y = r(x), y(0)=y(L)=0$ selalu punya solusi tunggal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup operator dengan koefisien singular di ujung selang.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan utama pembeda Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketunggalan bergantung pada seberapa rumit bentuk $r(x)$.</p>

  </details>

  <details>
  <summary><h3>B. Alternatif Fredholm versi matriks dan integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kompatibilitas Fredholm ketika masalah homogen memiliki solusi nontrivial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dikotomi alternatif Fredholm: tepat satu dari dua kasus terjadi.</li>
    <li>Syarat ortogonalitas $\int_a^b r(x)\phi(x)\,dx = 0$ untuk batas swa-adjoin homogen.</li>
    <li>Peran perkalian dalam $L^2([a, b])$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika masalah homogen swa-adjoin $Ly = 0, B_i y = 0$ memiliki solusi nontrivial $\phi(x)$, maka MNB tak homogen $Ly = r, B_i y = 0$ memiliki solusi jika dan hanya jika $\int_a^b r(x)\phi(x)\,dx = 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji alternatif Fredholm:</p>
  <ol>
    <li>Cari seluruh basis solusi nontrivial $\phi(x)$ dari masalah homogen.</li>
    <li>Hitung integral ortogonalitas $I = \int_a^b r(x)\phi(x)\,dx$.</li>
    <li>Jika $I \neq 0$: tidak ada solusi. Jika $I = 0$: ada tak hingga banyaknya solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = r(x)$, $y(0)=y(\pi)=0$: $\phi(x) = \sin x$. Jika $r(x) = \sin x$, $I = \int_0^\pi \sin^2 x\,dx = \pi/2 \neq 0$ (gagal). Jika $r(x) = \cos x$, $I = \int_0^\pi \cos x \sin x\,dx = 0$ (ada tak hingga solusi).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji keberadaan solusi $y'' + y = x - \pi/2$, $y(0)=y(\pi)=0$.</li>
    <li>Tentukan nilai $k$ agar $y'' + 4y = k + \sin(2x)$, $y(0)=y(\pi)=0$ memiliki solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bentuk operator adjoin non-swa-adjoin dibahas ringkas di subbab D dan lengkap di Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung analisis Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji ortogonalitas terhadap $y_p$ alih-alih terhadap fungsi eigen homogen $\phi(x)$.</p>

  </details>

  <details>
  <summary><h3>C. Uji keberadaan pada syarat batas tak homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas uji Fredholm untuk kasus $\gamma_1, \gamma_2 \neq 0$ memakai identitas Lagrange.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Green/Lagrange $\int_a^b (\phi Ly - y L\phi)\,dx = [\phi y' - y\phi']_a^b$.</li>
    <li>Kontribusi suku batas terhadap syarat kompatibilitas.</li>
    <li>Syarat $\int_a^b r\phi\,dx = [\phi y' - y\phi']_a^b$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $Ly = y'' + q(x)y = r(x)$ dengan $\phi$ solusi homogen berbatas nol, syarat kompatibilitas pada batas Dirichlet $y(a)=\alpha, y(b)=\beta$ menjadi $\int_a^b r(x)\phi(x)\,dx = \alpha\phi'(a) - \beta\phi'(b)$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan identitas Lagrange:</p>
  <ol>
    <li>Kalikan ODE $Ly = r$ dengan fungsi eigen homogen $\phi(x)$.</li>
    <li>Integralkan terhadap $x$ dari $a$ ke $b$ dan lakukan integrasi parsial dua kali.</li>
    <li>Substitusikan syarat batas $\alpha, \beta$ dan periksa kesamaan kedua ruas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 0$, $y(0)=\alpha$, $y(\pi)=\beta$: $\phi = \sin x$, $\phi'(0) = 1$, $\phi'(\pi) = -1$. Syarat menjadi $0 = \alpha(1) - \beta(-1) = \alpha + \beta$, sehingga solusi ada hanya bila $\beta = -\alpha$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji syarat $\alpha, \beta$ pada $y'' + 4y = 0$, $y(0)=\alpha$, $y(\pi)=\beta$.</li>
    <li>Tentukan syarat $\alpha, \beta$ pada $y'' + y = 1$, $y(0)=\alpha$, $y(\pi)=\beta$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operator swa-adjoin sederhana $y'' + q(x)y$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan homogenisasi batas Bab 4 dengan uji Fredholm langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengevaluasi batas bawah vs atas pada suku $[\phi y' - y\phi']_a^b$.</p>

  </details>

  <details>
  <summary><h3>D. Keberadaan pada koefisien tak konstan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis keberadaan solusi MNB dengan koefisien berubah memakai ketaksamaan tanda $q(x) \le 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $y'' + q(x)y = 0$ dengan $q(x) \le 0$.</li>
    <li>Argumen identitas energi $\int_a^b [(y')^2 - q(x)y^2]\,dx = 0$.</li>
    <li>Jaminan ketunggalan untuk Dirichlet homogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $q(x) \le 0$ kontinu pada $[a, b]$, maka MNB Dirichlet $y'' + q(x)y = r(x)$, $y(a)=\alpha, y(b)=\beta$ selalu memiliki solusi tunggal. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti energi:</p>
  <ol>
    <li>Tinjau masalah homogen $y'' + q(x)y = 0$, $y(a)=y(b)=0$.</li>
    <li>Kalikan dengan $y$ lalu integralkan parsial menjadi $\int_a^b (y')^2\,dx - \int_a^b q(x)y^2\,dx = 0$.</li>
    <li>Karena kedua suku tak negatif, simpulkan $y' \equiv 0$, lalu dari $y(a)=0$ simpulkan $y \equiv 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' - (1 + x^2)y = e^x$ dengan $y(0)=0, y(1)=2$: karena $q(x) = -(1 + x^2) < 0$ pada $[0, 1]$, tanpa mencari solusi eksplisit kita sudah yakin solusi tunggal eksis.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan ketunggalan solusi $y'' - e^x y = \cos x$, $y(0)=1, y(2)=-1$.</li>
    <li>Apakah argumen energi ini berlaku jika $q(x) = +1$? Jelaskan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tanda $q(x) \le 0$ dan syarat batas yang memadamkan suku batas $[yy']_a^b$.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alat kuat di luar koefisien konstan tanpa perlu rumus tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan bukti energi untuk $q(x) > 0$ padahal tanda kedua integral menjadi berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Alur klasifikasi tiga kemungkinan solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diagram keputusan lengkap untuk mengklasifikasikan setiap MNB ke dalam tepat satu dari tiga kategori: tunggal, kosong, atau tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kategori mutual eksklusif: $1$, $0$, atau $\infty$ solusi.</li>
    <li>Ringkasan uji determinan, rank matriks diperbesar, dan uji Fredholm.</li>
    <li>Strategi memilih uji tercepat per tipe soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap MNB linier $M\mathbf{c} = \mathbf{b}$ memiliki tepat satu solusi jika $\text{rank}(M)=2$, tidak ada solusi jika $\text{rank}(M) < \text{rank}([M|\mathbf{b}])$, dan tak hingga solusi jika $\text{rank}(M) = \text{rank}([M|\mathbf{b}]) < 2$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi akhir:</p>
  <ol>
    <li>Hitung $\det(M)$ terlebih dahulu.</li>
    <li>Jika $\det(M) \neq 0$, klasifikasikan sebagai solusi tunggal.</li>
    <li>Jika $\det(M) = 0$, jalankan uji konsistensi $[M \mid \mathbf{b}]$ atau integral Fredholm untuk memisahkan $0$ vs $\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Ringkasan tiga varian $y'' + y = r(x)$: (1) $y(0)=0, y(\pi/2)=0$ ($1$ solusi); (2) $y(0)=0, y(\pi)=0, r=\sin x$ ($0$ solusi); (3) $y(0)=0, y(\pi)=0, r=\cos x$ ($\infty$ solusi).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Klasifikasikan $y'' + 4y = \sin(2x)$ pada $[0, \pi/2]$ dengan batas Dirichlet nol.</li>
    <li>Klasifikasikan $y'' = 0$ dengan $y'(0)=1, y'(1)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus MNB linier; MNB nonlinear (Bab 11) dapat memiliki jumlah solusi berhingga $> 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta penghubung tepat ke Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan jika tidak tunggal maka pasti tidak ada solusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Masalah tanpa solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam anatomi MNB yang gagal memiliki solusi akibat resonansi batas, pelanggaran syarat kompatibilitas Fredholm, maupun ketidakcocokan fluks Neumann.</p>

  <details>
  <summary><h3>A. Resonansi batas pada syarat Dirichlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan membuktikan ketiadaan solusi pada MNB resonan dengan gaya pemaksa sejajar fungsi eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang selang kritis $L = n\pi/\omega$.</li>
    <li>Kegagalan memenuhi dua nilai nol sekaligus.</li>
    <li>Kontradiksi langsung pada $c_1, c_2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MNB Dirichlet $y'' + \omega^2 y = A\sin(\omega x)$, $y(0)=0$, $y(L)=0$ dengan $A \neq 0$ dan $L = n\pi/\omega$ tidak memiliki solusi karena $\int_0^L \sin^2(\omega x)\,dx = L/2 \neq 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuktikan ketiadaan solusi Dirichlet resonan:</p>
  <ol>
    <li>Identifikasi fungsi eigen $\phi(x) = \sin(\omega x)$.</li>
    <li>Substitusikan $y_p$ atau terapkan integral Fredholm $\int_0^L r(x)\phi(x)\,dx$.</li>
    <li>Tunjukkan nilai integral tak nol untuk membuktikan kontradiksi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 2\sin x$, $y(0)=0$, $y(\pi)=0$: solusi umum $y = c_1\cos x + c_2\sin x - x\cos x$. Syarat $y(0)=0 \Rightarrow c_1=0$, tetapi $y(\pi) = -\pi\cos\pi = \pi \neq 0$. Kontradiksi.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $y'' + 4y = \sin(2x)$, $y(0)=0$, $y(\pi)=0$ tidak memiliki solusi.</li>
    <li>Tunjukkan secara cepat lewat integral Fredholm mengapa $y'' + y = 1$, $y(0)=y(\pi)=0$ kosong.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada resonansi linier; fenomena batas nonlinear berada pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas kegagalan praktis dari kriteria Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi umum $y = c_2\sin x - x\cos x$ sudah memenuhi $y(\pi)=0$.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakkonsistenan fluks pada batas Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kegagalan keseimbangan energi global pada MNB Neumann yang tidak memenuhi hukum kekekalan fluks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan $\int_a^b r(x)\,dx = y'(b) - y'(a)$.</li>
    <li>Interpretasi fisik: panas terus dimasukkan ke batang terisolasi tanpa saluran keluar.</li>
    <li>Ketidakmungkinan keadaan tunak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y''(x) = r(x)$ pada $[a, b]$ dengan $y'(a) = \alpha, y'(b) = \beta$, solusi tunak tidak ada bila $\int_a^b r(x)\,dx \neq \beta - \alpha$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek keseimbangan Neumann:</p>
  <ol>
    <li>Integralkan ODE langsung dari $a$ ke $b$ menghasilkan $y'(b) - y'(a) = \int_a^b r(x)\,dx$.</li>
    <li>Bandingkan hasil integral dengan selisih $\beta - \alpha$.</li>
    <li>Jika berbeda, simpulkan masalah tidak memiliki solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Batang terisolasi $T''(x) = -5$ ($Q > 0$), $T'(0) = 0$, $T'(1) = 0$: $\int_0^1 (-5)\,dx = -5 \neq 0 - 0 = 0$. Secara fisik suhu akan terus naik tanpa mencapai keadaan tunak.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Periksa apakah $y'' = x$, $y'(0) = 1$, $y'(2) = 2$ punya solusi.</li>
    <li>Modifikasi nilai $y'(2)$ agar masalah tersebut menjadi konsisten.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk operator $y''$ tanpa suku $+q(x)y$ yang mengubah keseimbangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi fisik syarat batas Neumann Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari-cari kesalahan aljabar saat sistem $y'(a), y'(b)$ tampak kontradiktif.</p>

  </details>

  <details>
  <summary><h3>C. Batas tak homogen yang bertabrakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa bahkan ODE homogen $y'' + \omega^2 y = 0$ pun dapat tanpa solusi akibat nilai batas tak nol yang saling bertentangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara $y(0)$ dan $y(n\pi/\omega)$ pada kurva sinus/kosinus.</li>
    <li>Kontradiksi tanda $(-1)^n \alpha = \beta$.</li>
    <li>Visualisasi pergeseran fase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y'' + \omega^2 y = 0$, setiap solusi memenuhi $y(n\pi/\omega) = (-1)^n y(0)$, sehingga MNB $y(0)=\alpha, y(n\pi/\omega)=\beta$ kosong jika $\beta \neq (-1)^n \alpha$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek tabrakan batas:</p>
  <ol>
    <li>Tulis $y(x) = c_1\cos(\omega x) + c_2\sin(\omega x)$.</li>
    <li>Evaluasi di $x = 0$ untuk mengunci $c_1 = \alpha$.</li>
    <li>Evaluasi di $x = n\pi/\omega$: suku sinus lenyap sehingga memaksa $(-1)^n \alpha = \beta$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = 0$, $y(0) = 2$, $y(\pi) = 2$: $c_1 = 2$, lalu $y(\pi) = 2\cos\pi = -2 \neq 2$. Tidak ada solusi.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan $\beta$ agar $y'' + 4y = 0, y(0)=3, y(\pi/2)=\beta$ memiliki solusi.</li>
    <li>Cek keberadaan $y'' + 9y = 0, y(0)=1, y(\pi)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus pasangan titik berjarak kelipatan setengah periode $n\pi/\omega$.</p>

  <h4>Keterkaitan</h4>
  <p>Mendemonstrasikan langsung identitas Lagrange subbab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y(0)=\alpha, y(\pi)=\alpha$ selalu konsisten pada $y'' + y = 0$.</p>

  </details>

  <details>
  <summary><h3>D. Bukti singkat tanpa menghitung solusi eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai bukti ketiadaan solusi dua baris menggunakan metode pengali fungsi eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan identitas integral untuk menyingkat perhitungan.</li>
    <li>Menghindari pencarian $y_p$ panjang.</li>
    <li>Ketepatan tanda pada integrasi parsial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode pengali mengalikan $Ly = r$ dengan fungsi eigen homogen $\phi$ lalu mengintegralkan untuk langsung menampakkan kontradiksi $0 = C$ ($C \neq 0$). <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ringkas:</p>
  <ol>
    <li>Temukan $\phi$ yang memenuhi $L\phi = 0, B_i\phi = 0$.</li>
    <li>Hitung $\int_a^b r\phi\,dx$ dan bandingkan dengan suku batas $[\phi y' - y\phi']_a^b$.</li>
    <li>Tulis simpulan ketiadaan solusi secara tegas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = e^x$, $y(0)=y(\pi)=0$: kalikan $\sin x$ dan integralkan: $\int_0^\pi e^x\sin x\,dx = \frac{1}{2}(e^\pi + 1) > 0$, sedangkan sisi kiri nol. Jadi mustahil ada solusi.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan tanpa mencari $y_p$ bahwa $y'' + y = x^2 + 1$, $y(0)=y(\pi)=0$ tak punya solusi.</li>
    <li>Jelaskan keunggulan metode pengali dibanding variasi parameter.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya efektif untuk kasus $\det(M) = 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik verifikasi cepat pada soal ujian Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengali fungsi yang tidak memenuhi syarat batas homogen.</p>

  </details>

  <details>
  <summary><h3>E. Cara memodifikasi MNB kosong agar solvable</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengusulkan tiga cara fisik/matematis untuk memperbaiki MNB tanpa solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser panjang selang $L$ menjauhi titik resonansi.</li>
    <li>Menambahkan suku redaman atau pegas ($+qy$, $q < 0$).</li>
    <li>Mengoreksi proyeksi beban $r_{\perp} = r - \frac{\langle r, \phi\rangle}{\|\phi\|^2}\phi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memulihkan keberadaan solusi pada MNB yang gagal karena $\langle r, \phi \rangle \neq 0$, kita dapat menghapus komponen resonan beban dengan mengganti $r$ menjadi $r_{\perp} = r - \frac{\langle r, \phi\rangle}{\|\phi\|^2}\phi$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah modifikasi:</p>
  <ol>
    <li>Tentukan komponen resonan $c = \frac{\int_a^b r\phi\,dx}{\int_a^b \phi^2\,dx}$.</li>
    <li>Kurangkan $c\phi(x)$ dari ruas kanan $r(x)$.</li>
    <li>Selesaikan masalah baru atau ubah parameter geometri $L$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = 1$, $y(0)=y(\pi)=0$: $\phi = \sin x$, $\langle 1, \sin x\rangle = 2$, $\|\sin x\|^2 = \pi/2$, sehingga $c = 4/\pi$. Masalah $y'' + y = 1 - \frac{4}{\pi}\sin x$ menjadi solvable.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung komponen resonan yang harus dihapus dari $y'' = 3$, $y'(0)=y'(1)=0$.</li>
    <li>Mengapa penambahan suku $-y$ pada $y'' + y = \sin x$ langsung memulihkan solusi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Modifikasi model selalu harus selaras dengan konteks fisisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi konstruktif ke solusi tak hingga pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku beban sembarangan tanpa memastikan ortogonalitas terhadap $\phi$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Masalah dengan banyak solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji MNB yang memiliki keluarga solusi tak hingga banyaknya, cara menuliskan solusi umum berparameter bebas, dan memilih solusi norm-minimum.</p>

  <details>
  <summary><h3>A. Parameter bebas pada MNB homogen resonan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan seluruh keluarga solusi berdimensi satu atau dua pada MNB homogen singular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum $y(x) = C\phi(x)$ untuk eigen sederhana.</li>
    <li>Makna fisis amplitudo bebas $C$ pada getaran normal atau tekuk Euler.</li>
    <li>Normalisasi standar (mis. $\phi(x_0) = 1$ atau $\|\phi\|_{L^2} = 1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\text{rank}(M) = 1$ dan $\mathbf{b} = \mathbf{0}$, himpunan solusi membentuk garis satu dimensi $\{C\phi(x) : C \in \mathbb{R}\}$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menuliskan solusi berparameter bebas:</p>
  <ol>
    <li>Selesaikan $M\mathbf{c} = \mathbf{0}$ dengan memilih satu variabel bebas $C$.</li>
    <li>Ekspresikan fungsi solusi $y(x) = C\phi(x)$.</li>
    <li>Jika diminta, tentukan $C$ dari syarat normalisasi tambahan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + 4y = 0$, $y(0)=0$, $y(\pi)=0$: diperoleh $y(x) = C\sin(2x)$ dengan $C \in \mathbb{R}$. Jika dinormalisasi $\|y\|_{L^2} = 1$, maka $C = \pm\sqrt{2/\pi}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis keluarga solusi $y'' + 9y = 0, y'(0)=y'(\pi)=0$ dan normalisasi $\phi(0)=1$.</li>
    <li>Jelaskan mengapa $y'' + y = 0$ pada $[-\pi, \pi]$ periodik memiliki 2 parameter bebas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas normalisasi gelombang kuantum kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan fungsi eigen pada Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $C = 1$ saja lalu melupakan seluruh kelipatan $C \in \mathbb{R}$.</p>

  </details>

  <details>
  <summary><h3>B. Struktur solusi umum pada MNB tak homogen konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi lengkap $y(x) = y_p(x) + C\phi(x)$ pada masalah tak homogen yang lolos uji Fredholm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang afin solusi: satu titik khusus ditambah ruang nol homogen.</li>
    <li>Bukti bahwa selisih dua solusi sembarang adalah solusi homogen.</li>
    <li>Verifikasi bahwa parameter bebas $C$ tidak merusak ODE maupun batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y_p$ adalah satu solusi khusus MNB tak homogen dan $\phi$ merentang ruang solusi homogen padanannya, maka seluruh solusi berbentuk $y(x) = y_p(x) + C\phi(x)$ dengan $C \in \mathbb{R}$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyusun solusi umum afin:</p>
  <ol>
    <li>Verifikasi konsistensi Fredholm terlebih dahulu.</li>
    <li>Cari satu solusi khusus $y_p$ yang memenuhi ODE dan batas.</li>
    <li>Tambahkan $C\phi(x)$ untuk merepresentasikan semua solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + y = \cos x$, $y(0)=y(\pi)=0$: $y_p = \frac{1}{2}x\sin x$ dan $\phi = \sin x$. Maka seluruh solusi adalah $y(x) = \frac{1}{2}x\sin x + C\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis seluruh solusi $y'' = 2x - 1$, $y'(0)=0$, $y'(1)=0$.</li>
    <li>Buktikan selisih dua solusi $y_1 - y_2$ selalu memenuhi masalah homogen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk operator dan syarat batas linier.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan struktur ruang solusi Bab 7 dari MNB tunggal Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di satu solusi khusus $y_p$ tanpa menambahkan $+C\phi(x)$.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali ketaktertunggalan pada batas Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani konstanta aditif bebas pada $y'' = r(x)$ berbatas Neumann dan memilih patokan unik (mis. rata-rata nol).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta bebas $y(x) = y_p(x) + C$.</li>
    <li>Syarat pengunci rata-rata nol $\int_a^b y(x)\,dx = 0$.</li>
    <li>Interpretasi suhu relatif atau potensial terhadap referensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MNB Neumann $y'' = r(x)$ yang konsisten, setiap pergeseran vertikal $y(x) + C$ tetap merupakan solusi karena turunan konstanta adalah nol. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengunci satu solusi unik dengan syarat rata-rata:</p>
  <ol>
    <li>Selesaikan $y(x) = y_p(x) + C$.</li>
    <li>Terapkan $\int_a^b (y_p(x) + C)\,dx = 0$.</li>
    <li>Hitung $C = -\frac{1}{b-a}\int_a^b y_p(x)\,dx$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 2x$, $y'(0)=0$, $y'(1)=1$: $y(x) = \frac{1}{3}x^3 + C$. Dengan syarat rata-rata nol $\int_0^1 (\frac{1}{3}x^3 + C)\,dx = \frac{1}{12} + C = 0$, didapat $C = -\frac{1}{12}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Kunci konstanta pada $y'' = \cos(\pi x)$, $y'(0)=y'(1)=0$ dengan syarat $\int_0^1 y\,dx = 0$.</li>
    <li>Tentukan $C$ jika syarat pengunci adalah $y(0) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya relevan saat $\lambda = 0$ adalah nilai eigen Neumann.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan terarah Neumann di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat $\int_a^b y\,dx = 0$ diperlukan pada batas Dirichlet.</p>

  </details>

  <details>
  <summary><h3>D. Solusi norm-minimum (ortogonal terhadap kernel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih solusi unik dengan norma $L^2$ terkecil melalui syarat ortogonalitas $\langle y, \phi \rangle = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi ortogonal $y = y_{\perp} + C\phi$.</li>
    <li>Teorema Pythagoras $\|y\|_{L^2}^2 = \|y_{\perp}\|_{L^2}^2 + C^2\|\phi\|_{L^2}^2$.</li>
    <li>Keunikan proyeksi $C = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di antara semua solusi $y = y_p + C\phi$, solusi bernorma $L^2$ minimum tunggal adalah $y^* = y_p - \frac{\langle y_p, \phi\rangle}{\|\phi\|^2}\phi$, yang tepat memenuhi $\langle y^*, \phi \rangle = 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung solusi norm-minimum:</p>
  <ol>
    <li>Tulis $y(x) = y_p(x) + C\phi(x)$.</li>
    <li>Hitung $C^* = -\frac{\int_a^b y_p\phi\,dx}{\int_a^b \phi^2\,dx}$.</li>
    <li>Substitusikan $C^*$ ke $y(x)$ dan periksa $\int_a^b y^*\phi\,dx = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = \cos x$, $y(0)=y(\pi)=0$: $y_p = \frac{1}{2}x\sin x$, $\phi = \sin x$. Karena $\int_0^\pi x\sin^2 x\,dx = \pi^2/4$ dan $\int_0^\pi \sin^2 x\,dx = \pi/2$, didapat $C^* = -\pi/4$, jadi $y^* = \frac{1}{2}(x - \pi/2)\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $y^* = \frac{1}{2}(x - \pi/2)\sin x$ ortogonal terhadap $\sin x$ pada $[0, \pi]$.</li>
    <li>Tentukan solusi norm-minimum untuk $y'' = 2x$, $y'(0)=0, y'(1)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan ruang Hilbert riil $L^2([a, b])$.</p>

  <h4>Keterkaitan</h4>
  <p>Ide ini adalah pendahulu konstruksi fungsi Green termodifikasi (Buku 31).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada koefisien koreksi proyeksi $C^*$.</p>

  </details>

  <details>
  <summary><h3>E. Contoh fisik ketidakstabilan akibat banyak solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan banyak solusi homogen pada MNB dengan fenomena tekuk kritis atau resonansi struktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban tekuk Euler $P = P_n = n^2\pi^2 EI/L^2$.</li>
    <li>Ketidaktentuan amplitudo linier pada titik bifurkasi.</li>
    <li>Kebutuhan model nonlinear untuk menentukan amplitudo akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara fisis, munculnya banyak solusi pada MNB homogen menandai titik kritis (beban tekuk atau frekuensi alami) di mana teori linier hanya meramalkan bentuk ragam, bukan besarnya amplitudo. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menafsirkan solusi tak hingga secara fisik:</p>
  <ol>
    <li>Identifikasi parameter fisik yang memicu $\det(M) = 0$.</li>
    <li>Hitung bentuk ragam $\phi(x)$ (mis. setengah gelombang sinus).</li>
    <li>Catat bahwa di atas ambang kritis, asumsi lendutan kecil tidak lagi memadai.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kolom langsing sepanjang $L$ berujung sendi-sendi memiliki tekuk pertama pada $P_1 = \pi^2 EI / L^2$ dengan bentuk ragam $y(x) = C\sin(\pi x/L)$; teori linier membiarkan amplitudo $C$ tak tentu.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung beban tekuk kedua $P_2$ dan gambarkan simpulnya.</li>
    <li>Bandingkan makna $C$ bebas pada kolom tekuk vs batang panas Neumann.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perilaku pasca-tekuk nonlinear dibahas pada konteks mekanika lanjut, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi motivasi langsung untuk studi spektrum (Bab 8) dan soal cerita balok (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kolom akan langsung patah menjadi tak hingga hanya karena $C$ bebas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Spektrum masalah nilai batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep spektrum, nilai eigen, fungsi eigen, sifat diskretitas spektrum reguler, serta pengantar ortogonalitas ragam.</p>

  <details>
  <summary><h3>A. Definisi nilai eigen dan fungsi eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan nilai eigen $\lambda$ dan fungsi eigen nontrivial $\phi(x)$ dari suatu masalah nilai batas berparameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan eigen $L\phi = \lambda \phi$ dengan $B_1\phi = B_2\phi = 0$.</li>
    <li>Syarat mutlak $\phi \not\equiv 0$.</li>
    <li>Himpunan seluruh nilai eigen disebut spektrum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skalar $\lambda$ disebut nilai eigen dari MNB homogen $Ly + \lambda y = 0, B_i y = 0$ jika terdapat fungsi tak nol $\phi \in C^2([a, b])$ yang memenuhi ODE dan kedua syarat batas. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan spektrum:</p>
  <ol>
    <li>Uji secara terpisah tiga kasus nilai $\lambda$: $\lambda < 0$, $\lambda = 0$, dan $\lambda > 0$.</li>
    <li>Pada setiap kasus, tulis solusi umum dan terapkan syarat batas.</li>
    <li>Kumpulkan semua $\lambda$ yang menghasilkan solusi nontrivial beserta $\phi(x)$ terkait.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + \lambda y = 0$, $y(0)=y(L)=0$: hanya kasus $\lambda > 0$ yang menghasilkan solusi nontrivial, dengan $\lambda_n = (n\pi/L)^2$ ($n = 1, 2, 3, \dots$) dan $\phi_n(x) = \sin(n\pi x/L)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji ketiga kasus $\lambda$ untuk $y'' + \lambda y = 0$, $y'(0)=y'(L)=0$.</li>
    <li>Pastikan apakah $\lambda = 0$ termasuk dalam spektrum Neumann.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penekanan pada kasus reguler riil; teori spektral kompleks/operator tak terbatas berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka utama Bab 9, 10, 17, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji kasus $\lambda = 0$ atau $\lambda < 0$.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik spektrum diskret dan tak terbatas ke atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat terhitung dan terurut $\lambda_1 < \lambda_2 < \lambda_3 < \dots \to +\infty$ pada MNB reguler orde dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeksasi menaik $n = 1, 2, 3, \dots$.</li>
    <li>Celah antar nilai eigen $\lambda_{n+1} - \lambda_n$ yang membesar secara kuadratik.</li>
    <li>Ketakterbatasan ke atas namun terbatas ke bawah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum masalah Dirichlet/Neumann/Robin reguler membentuk barisan riil diskret yang terbatas di bawah dan menuju $+\infty$ seiring $n \to \infty$, umumnya tumbuh seperti $O(n^2)$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memverifikasi sifat spektrum:</p>
  <ol>
    <li>Tulis rumus eksplisit atau asimtotik $\lambda_n$.</li>
    <li>Periksa batas bawah (mis. $\lambda_1 > 0$ pada Dirichlet).</li>
    <li>Periksa limit $\lim_{n\to\infty} \lambda_n = +\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + \lambda y = 0$, $y(0)=y(1)=0$: $\lambda_n = n^2\pi^2$. Nilai eigen pertama $\lambda_1 = \pi^2 \approx 9{,}87$, kedua $\lambda_2 = 4\pi^2 \approx 39{,}48$, dan selisih $\lambda_{n+1} - \lambda_n = (2n+1)\pi^2 \to \infty$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung tiga nilai eigen pertama untuk $y'' + \lambda y = 0$, $y(0)=0, y(2)=0$.</li>
    <li>Bandingkan pertumbuhan $\lambda_n$ ketika panjang selang $L$ diduakalikan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asimtotik Weyl lengkap untuk domain berdimensi tinggi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu validasi numerik pada Bab 17 dan analisis nada kawat Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar panjang selang $L$ akan memperbesar nilai eigen $\lambda_n$.</p>

  </details>

  <details>
  <summary><h3>C. Uji nilai eigen negatif dan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan substitusi hiperbolik ($\lambda = -k^2$) dan polinomial ($\lambda = 0$) untuk menyaring nilai eigen tak positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi $\lambda = 0$: $y = c_1 x + c_2$.</li>
    <li>Solusi $\lambda = -k^2 < 0$: $y = c_1\cosh(kx) + c_2\sinh(kx)$.</li>
    <li>Peluang munculnya $\lambda < 0$ pada syarat batas Robin negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus $\lambda = 0$ solusi berupa garis lurus, sedangkan pada $\lambda = -k^2 < 0$ ($k > 0$) solusi berupa kombinasi fungsi hiperbolik (atau eksponensial). <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyaring $\lambda \le 0$:</p>
  <ol>
    <li>Masukkan $\lambda = 0$ dan cek apakah ada garis lurus nontrivial memenuhi batas.</li>
    <li>Masukkan $\lambda = -k^2$ ($k > 0$) dan evaluasi $\det(M(k))$.</li>
    <li>Cari akar riil positif $k > 0$ dari persamaan $\det(M(k)) = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + \lambda y = 0$, $y(0)=0$, $y'(1) - 2y(1) = 0$: uji $\lambda = -k^2$ memberi $y = c_2\sinh(kx)$, syarat kanan $k\cosh k - 2\sinh k = 0 \iff \tanh k = k/2$. Karena gradien awal $\tanh k$ adalah $1 > 1/2$, terdapat satu akar positif $k \approx 1{,}915$, sehingga $\lambda_1 \approx -3{,}667 < 0$!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji apakah $y'' + \lambda y = 0$, $y(0)=0$, $y'(1) - y(1) = 0$ memiliki $\lambda = 0$ sebagai nilai eigen.</li>
    <li>Uji keberadaan $\lambda < 0$ pada syarat $y(0)=0, y'(1)+y(1)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mencatat bahwa syarat Robin negatif memang bisa melahirkan nilai eigen negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering menjadi jebakan ujian (lihat Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak langsung kemungkinan $\lambda \le 0$ tanpa melakukan uji aljabar.</p>

  </details>

  <details>
  <summary><h3>D. Ortogonalitas fungsi eigen dan sifat realitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara singkat bahwa dua fungsi eigen dengan $\lambda_m \neq \lambda_n$ saling ortogonal pada $L^2([a, b])$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dua baris memakai integrasi parsial.</li>
    <li>Pengaitan antara $\lambda_m \neq \lambda_n$ dan $\int_a^b \phi_m\phi_n\,dx = 0$.</li>
    <li>Alasan seluruh $\lambda_n$ bernilai riil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\phi_m, \phi_n$ adalah fungsi eigen dari masalah $-y'' = \lambda y$ dengan syarat batas Dirichlet, Neumann, atau Robin homogen dan $\lambda_m \neq \lambda_n$, maka $\int_a^b \phi_m(x)\phi_n(x)\,dx = 0$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ortogonalitas:</p>
  <ol>
    <li>Tulis $-\phi_m'' = \lambda_m\phi_m$ dan $-\phi_n'' = \lambda_n\phi_n$.</li>
    <li>Kalikan persamaan pertama dengan $\phi_n$, kedua dengan $\phi_m$, lalu kurangkan.</li>
    <li>Integralkan pada $[a, b]$: suku batas $[\phi_n\phi_m' - \phi_m\phi_n']_a^b$ lenyap sehingga $(\lambda_m - \lambda_n)\int_a^b \phi_m\phi_n\,dx = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $\phi_1 = \sin x$ dan $\phi_2 = \sin(2x)$ pada $[0, \pi]$: $\lambda_1 = 1 \neq 4 = \lambda_2$. Cek langsung: $\int_0^\pi \sin x\sin(2x)\,dx = \frac{1}{2}\int_0^\pi (\cos x - \cos 3x)\,dx = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan $\cos x$ dan $\cos(3x)$ ortogonal pada $[0, \pi]$.</li>
    <li>Tunjukkan suku batas lenyap untuk syarat Robin $y'(1) + hy(1) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perumuman penuh Sturm-Liouville dengan bobot $w(x)$ menjadi milik Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan metode proyeksi eigen dan taksiran Rayleigh Bab 17 berfungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa suku batas benar-benar nol saat $\phi_m, \phi_n$ disubstitusikan.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah simpul (oscillation count) fungsi eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan banyaknya akar dalam (simpul) $\phi_n$ untuk mengurutkan dan memvalidasi indeks nilai eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema osilasi sederhana: $\phi_n$ pada Dirichlet memiliki tepat $n - 1$ simpul di $(a, b)$.</li>
    <li>Hubungan frekuensi spasial dengan kenaikan energi $\lambda_n$.</li>
    <li>Alat deteksi cepat bila ada nilai eigen yang terlewat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah Dirichlet reguler, fungsi eigen ke-$n$ (dimulai $n = 1$) memiliki tepat $n - 1$ akar sederhana di interior selang $(a, b)$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit simpul:</p>
  <ol>
    <li>Gambar atau hitung titik nol $\phi_n(x) = 0$ di $(a, b)$.</li>
    <li>Pastikan $\phi_1$ tidak berubah tanda (0 simpul dalam).</li>
    <li>Pastikan tiap kenaikan indeks menambah tepat 1 simpul.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, L]$ dengan batas Dirichlet: $\phi_1 = \sin(\pi x/L)$ (0 simpul dalam), $\phi_2 = \sin(2\pi x/L)$ (1 simpul di $L/2$), $\phi_3 = \sin(3\pi x/L)$ (2 simpul di $L/3, 2L/3$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan jumlah simpul dalam dari $\phi_4(x) = \sin(4\pi x/L)$.</li>
    <li>Cek jumlah simpul dalam dari $\cos(k_n x)$ pada batas Neumann.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti umum teorema osilasi Sturm menjadi bagian Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada verifikasi mode getar kawat Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ujung $x = a$ dan $x = b$ sebagai simpul dalam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Masalah eigen orde dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara sistematis langkah demi langkah perhitungan nilai eigen dan fungsi eigen untuk berbagai konfigurasi ODE orde dua, termasuk persamaan transendental dan persamaan Cauchy-Euler.</p>

  <details>
  <summary><h3>A. Nilai eigen pada batas Dirichlet–Dirichlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan lengkap $\lambda_n$ dan $\phi_n$ pada batas $y(a)=y(b)=0$ termasuk selang tak dimulai dari nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran koordinat $\xi = x - a$ dengan panjang $L = b - a$.</li>
    <li>Akar $\sin(kL) = 0 \Rightarrow k_n = n\pi/L$.</li>
    <li>Bentuk $\phi_n(x) = \sin\left(\frac{n\pi(x-a)}{b-a}\right)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah $y'' + \lambda y = 0$ dengan $y(a) = y(b) = 0$ memiliki nilai eigen $\lambda_n = \left(\frac{n\pi}{b-a}\right)^2$ dan fungsi eigen $\phi_n(x) = \sin\left(\frac{n\pi(x-a)}{b-a}\right)$ untuk $n = 1, 2, 3, \dots$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung pada $[a, b]$:</p>
  <ol>
    <li>Definisikan $L = b - a$ dan variabel geser $\xi = x - a$.</li>
    <li>Terapkan $y(a)=0$ untuk meniadakan suku kosinus.</li>
    <li>Terapkan $y(b)=0$ untuk memperoleh $\sin(kL) = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada selang $[1, 4]$ ($L = 3$): $\lambda_n = (n\pi/3)^2$ dan $\phi_n(x) = \sin(n\pi(x-1)/3)$. Cek: $\phi_1(1) = 0$, $\phi_1(4) = \sin\pi = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan spektrum $y'' + \lambda y = 0$, $y(-1) = y(3) = 0$.</li>
    <li>Hitung $\lambda_2$ dan $\phi_2(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk $y'' + \lambda y = 0$ reguler; variasi koefisien dibahas di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan dasar bagi perbandingan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggeser argumen sinus menjadi $x - a$ ketika $a \neq 0$.</p>

  </details>

  <details>
  <summary><h3>B. Nilai eigen pada batas Neumann–Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan lengkap $\lambda_n$ dan $\phi_n$ pada batas $y'(0)=y'(L)=0$ dengan menyertakan modus $\lambda_0 = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modus dasar $\lambda_0 = 0$, $\phi_0(x) = 1$.</li>
    <li>Akar $\sin(kL) = 0$ dari evaluasi turunan kosinus.</li>
    <li>Bentuk $\phi_n(x) = \cos(n\pi x/L)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah $y'' + \lambda y = 0$, $y'(0)=y'(L)=0$ memiliki spektrum $\lambda_n = (n\pi/L)^2$ untuk $n = 0, 1, 2, \dots$ dengan $\phi_0 = 1$ dan $\phi_n(x) = \cos(n\pi x/L)$ ($n \ge 1$). <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung Neumann–Neumann:</p>
  <ol>
    <li>Uji $\lambda = 0$: $y = c_1 x + c_2$, syarat turunan memberi $c_1=0$ dengan $c_2$ bebas.</li>
    <li>Uji $\lambda = k^2 > 0$: $y' = -c_1 k\sin(kx) + c_2 k\cos(kx)$.</li>
    <li>Syarat $y'(0)=0 \Rightarrow c_2=0$, $y'(L)=0 \Rightarrow \sin(kL)=0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, \pi]$: $\lambda_0 = 0$ ($\phi_0 = 1$), $\lambda_1 = 1$ ($\cos x$), $\lambda_2 = 4$ ($\cos 2x$), dan seterusnya.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan spektrum $y'' + \lambda y = 0$, $y'(0)=y'(\pi/2)=0$.</li>
    <li>Buktikan $\int_0^L \phi_0(x)\phi_n(x)\,dx = 0$ untuk semua $n \ge 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Selang $[a, b]$ umum memakai pergeseran $\cos(n\pi(x-a)/(b-a))$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama Dirichlet pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $\lambda_0 = 0$ atau mencoret faktor $k$ tanpa memeriksa $k = 0$.</p>

  </details>

  <details>
  <summary><h3>C. Nilai eigen pada batas campuran (D–N dan N–D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh setengah kelipatan $\left(\frac{(2n-1)\pi}{2L}\right)^2$ pada syarat batas campuran antar-ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $\cos(kL) = 0 \iff kL = (n - \frac{1}{2})\pi$.</li>
    <li>Fungsi eigen $\sin$ untuk D–N dan $\cos$ untuk N–D.</li>
    <li>Pergeseran ke bawah nilai eigen pertama dibanding D–D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk batas campuran $y(0)=0, y'(L)=0$, spektrum adalah $\lambda_n = \left(\frac{(2n-1)\pi}{2L}\right)^2$ ($n = 1, 2, \dots$) dengan $\phi_n(x) = \sin\left(\frac{(2n-1)\pi x}{2L}\right)$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung D–N:</p>
  <ol>
    <li>Uji $\lambda = 0$: $y(0)=0, y'(L)=0$ memaksa $y \equiv 0$.</li>
    <li>Uji $\lambda = k^2 > 0$: $y(0)=0 \Rightarrow y = c_2\sin(kx)$.</li>
    <li>Evaluasi $y'(L) = c_2 k\cos(kL) = 0 \Rightarrow \cos(kL) = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $L = 1$: $\lambda_1 = (\pi/2)^2 = \pi^2/4 \approx 2{,}467$, tepat seperempat dari nilai eigen pertama Dirichlet ($\pi^2 \approx 9{,}870$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan spektrum untuk kasus N–D: $y'(0)=0, y(L)=0$.</li>
    <li>Hitung $\lambda_1$ dan $\lambda_2$ untuk $L = \pi$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus batas satu ujung tetap dan ujung lain bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk membandingkan kekakuan sistem pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $(n\pi/2L)^2$ sehingga memasukkan akar genap yang tidak memenuhi $\cos(kL) = 0$.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan transendental pada batas Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan transendental $\tan(kL) = -k/h$ dan menaksir akar secara grafis serta numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $y(0)=0$, $y'(L) + hy(L) = 0$ ($h > 0$).</li>
    <li>Persamaan $\tan(kL) = -k/h$.</li>
    <li>Asimtotik akar besar $k_n L \approx (n - \frac{1}{2})\pi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Robin $y(0)=0, y'(L) + hy(L) = 0$ menghasilkan persamaan nilai eigen transendental $k\cos(kL) + h\sin(kL) = 0$, atau $\tan(kL) = -k/h$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari akar transendental:</p>
  <ol>
    <li>Substitusikan $y = c_2\sin(kx)$ ke batas kanan.</li>
    <li>Bagi dengan $h\cos(kL)$ (cek dahulu apakah $\cos(kL)=0$ bisa menjadi akar).</li>
    <li>Cari perpotongan kurva $y = \tan(u)$ dan garis $y = -u/(hL)$ pada tiap cabang kuadran.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $L = 1, h = 1$: $\tan k = -k$. Cabang pertama berada pada $(\pi/2, \pi)$, memberi akar numerik $k_1 \approx 2{,}0288$ sehingga $\lambda_1 = k_1^2 \approx 4{,}1159$, terjepit rapi di antara D–N ($2{,}467$) dan D–D ($9{,}870$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tunjukkan secara grafis bahwa tiap interval $((n - \frac{1}{2})\pi, n\pi)$ memuat tepat satu akar $k_n$ untuk $h = 1, L = 1$.</li>
    <li>Apa limit $k_n$ ketika $h \to \infty$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas akar riil grafis/iterasi sederhana; metode Newton lengkap berada di mata kuliah numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jembatan langsung menuju interpretasi fisik kekakuan pegas Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\tan(kL) = -k/h$ memiliki akar di kuadran pertama untuk $h > 0$.</p>

  </details>

  <details>
  <summary><h3>E. Masalah eigen Cauchy-Euler sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah eigen berkoefisien berubah $x^2 y'' + xy' + \lambda y = 0$ lewat substitusi logaritmik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $t = \ln x$ pada selang $x \in [1, e^L]$ ($L > 0$).</li>
    <li>Reduksi menjadi $u''(t) + \lambda u(t) = 0$.</li>
    <li>Syarat batas $u(0) = u(L) = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $t = \ln x$ mengubah $x^2 y'' + xy' + \lambda y = 0$ pada $[1, b]$ ($b > 1$) menjadi $u''(t) + \lambda u(t) = 0$ pada $[0, \ln b]$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan eigen Cauchy-Euler:</p>
  <ol>
    <li>Pastikan $x = 0$ tidak berada di dalam selang $[a, b]$.</li>
    <li>Terapkan substitusi $t = \ln x$, ubah ujung selang ke $[\ln a, \ln b]$.</li>
    <li>Selesaikan $u'' + \lambda u = 0$, lalu substitusi balik $t = \ln x$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $x^2 y'' + xy' + \lambda y = 0$, $y(1)=0$, $y(e^\pi)=0$: setelah $t = \ln x$, diperoleh $u'' + \lambda u = 0$, $u(0)=u(\pi)=0$. Jadi $\lambda_n = n^2$ dan $\phi_n(x) = \sin(n\ln x)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $x^2 y'' + xy' + \lambda y = 0$, $y(1)=0$, $y(e^2)=0$.</li>
    <li>Tentukan $\lambda_1$ bila syaratnya diganti menjadi $y(1)=0, y'(e^\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup masalah Bessel singular di $x = 0$ (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan reduksi ke masalah eigen standar.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah batas $x$ menjadi $\ln x$ saat melakukan substitusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan syarat batas berbeda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif spektrum, kekakuan, dan perilaku asimtotik antara syarat batas Dirichlet, Neumann, campuran, Robin, dan periodik pada selang $[0, L]$ yang sama.</p>

  <details>
  <summary><h3>A. Perbandingan spektrum D–D, D–N, dan N–N</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan urutan besar nilai eigen pertama hingga ke-$n$ untuk tiga batas klasik pada selang yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan monotonik $\lambda_n^{\text{NN}} \le \lambda_n^{\text{DN}} \le \lambda_n^{\text{DD}}$.</li>
    <li>Pergeseran indeks akibat keberadaan $\lambda_0^{\text{NN}} = 0$.</li>
    <li>Interpretasi energi kekangan ujung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin ketat kekangan di ujung selang (Neumann bebas $\to$ campuran $\to$ Dirichlet terjepit), semakin tinggi nilai eigen yang bersesuaian pada indeks yang sama. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membandingkan spektrum:</p>
  <ol>
    <li>Samakan panjang selang $L$ untuk semua kasus.</li>
    <li>Susun tabel $\lambda_1, \lambda_2, \lambda_3$ secara berurutan.</li>
    <li>Verifikasi ketaksamaan $\lambda_n^{\text{NN}} < \lambda_n^{\text{DN}} < \lambda_n^{\text{DD}}$ untuk $n \ge 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, 1]$: N–N mulai dari $0, \pi^2, 4\pi^2$; D–N adalah $\pi^2/4, 9\pi^2/4, 25\pi^2/4$; D–D adalah $\pi^2, 4\pi^2, 9\pi^2$. Tampak $0 < \pi^2/4 < \pi^2$ untuk mode dasar.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Susun perbandingan tiga nilai eigen pertama pada $[0, 2]$.</li>
    <li>Jelaskan secara fisis mengapa tali terikat di dua ujung berbunyi lebih tinggi dibanding ujung bebas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk operator $-y''$ dengan panjang selang tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan model batas pada Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan $\lambda_1^{\text{DD}}$ dengan $\lambda_0^{\text{NN}}$ lalu menyebut keduanya berbeda mode.</p>

  </details>

  <details>
  <summary><h3>B. Transisi kontinu parameter Robin dari Neumann ke Dirichlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa batas Robin $y'(L) + hy(L) = 0$ menjembatani Neumann ($h = 0$) dan Dirichlet ($h \to \infty$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit $h \to 0^+$: $y'(L) = 0$.</li>
    <li>Limit $h \to +\infty$: $y(L) = 0$.</li>
    <li>Kenaikan monotonik $\lambda_n(h)$ terhadap $h$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah $y'' + \lambda y = 0$, $y(0)=0$, $y'(L) + hy(L) = 0$ ($h \ge 0$), setiap nilai eigen $\lambda_n(h)$ naik monotonik dari $\left(\frac{(2n-1)\pi}{2L}\right)^2$ saat $h=0$ menuju $\left(\frac{n\pi}{L}\right)^2$ saat $h \to \infty$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memeriksa transisi parameter $h$:</p>
  <ol>
    <li>Tulis persamaan $\tan(kL) = -k/h$.</li>
    <li>Uji $h = 0$: diperoleh $\cos(kL) = 0$ (kasus D–N).</li>
    <li>Uji $h \to \infty$: ruas kanan menuju $0$ dari bawah sehingga $kL \to n\pi^-$ (kasus D–D).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $L = 1$, nilai $\lambda_1(h)$ bergerak mulus: $h = 0 \Rightarrow \lambda_1 \approx 2{,}467$; $h = 1 \Rightarrow \lambda_1 \approx 4{,}116$; $h = 10 \Rightarrow \lambda_1 \approx 8{,}20$ ($k_1 \approx 2{,}863$); $h \to \infty \Rightarrow \lambda_1 \to 9{,}870$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan limit $\lambda_2(h)$ saat $h \to 0^+$ dan $h \to \infty$ pada $[0, 1]$.</li>
    <li>Mengapa nilai $h < 0$ dapat memunculkan nilai eigen negatif?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas Robin bergantung waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil transendental Bab 9.D dengan intuisi fisik kekakuan pegas ujung.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\lambda_n(h)$ dapat melampaui $\lambda_n^{\text{DD}}$ untuk $h > 0$ berhingga.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh syarat periodik terhadap kelipatan (multiplisitas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa batas periodik menghasilkan nilai eigen berlipat dua sedangkan batas terpisah selalu sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Multiplisitas geometri 1 pada batas terpisah.</li>
    <li>Multiplisitas geometri 2 pada batas periodik untuk $\lambda_n > 0$.</li>
    <li>Simetri translasi pada lingkaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas terpisah pada ODE orde dua selalu menghasilkan nilai eigen sederhana (ruang eigen berdimensi 1), sedangkan batas periodik pada $[-L, L]$ memberikan dua fungsi eigen bebas ($\cos$ dan $\sin$) untuk setiap $\lambda_n = (n\pi/L)^2$, $n \ge 1$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membandingkan multiplisitas:</p>
  <ol>
    <li>Uji dimensi kernel $2 - \text{rank}(M)$.</li>
    <li>Periksa apakah sistem memiliki simetri translasi (lingkaran).</li>
    <li>Catat bahwa $\lambda_0 = 0$ pada periodik tetap berdimensi 1 ($\phi_0 = 1$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[-\pi, \pi]$ periodik, $\lambda_1 = 1$ memiliki dua fungsi eigen ortogonal $\cos x$ dan $\sin x$. Sebaliknya, pada $[0, \pi]$ Dirichlet, $\lambda_1 = 1$ hanya memiliki $\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung dimensi ruang eigen $\lambda_2 = 4$ pada $[-\pi, \pi]$ periodik.</li>
    <li>Buktikan tidak mungkin $\cos x$ dan $\sin x$ sama-sama memenuhi $y(0)=y(\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Multiplisitas tinggi pada PDE dimensi 2–3 tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan struktural batas periodik dalam tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap masalah eigen orde dua pasti memiliki nilai eigen sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan panjang selang dan hukum penskalaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan transformasi skala $x = L\xi$ untuk memindahkan semua hasil spektrum dari $[0, 1]$ ke $[0, L]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi tak berdimensi $\xi = x/L \in [0, 1]$.</li>
    <li>Penskalaan turunan kedua $d^2/dx^2 = L^{-2} d^2/d\xi^2$.</li>
    <li>Hukum kuadrat terbalik $\lambda_n(L) = L^{-2}\lambda_n(1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan penskalaan $\xi = x/L$, setiap nilai eigen dari $-y'' = \lambda y$ pada $[0, L]$ dengan batas homogen Dirichlet, Neumann, atau campuran berskala sebagai $\lambda_n(L) = \frac{\lambda_n(1)}{L^2}$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penskalaan selang:</p>
  <ol>
    <li>Tetapkan $\xi = x/L$ dan $u(\xi) = y(L\xi)$.</li>
    <li>Ganti $y''$ dengan $L^{-2} u''$.</li>
    <li>Pada batas Robin, perhatikan parameter berubah menjadi $\tilde{h} = hL$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika pada $[0, 1]$ nilai eigen pertama Dirichlet adalah $\pi^2$, maka pada $[0, 3]$ langsung didapat $\lambda_1 = \pi^2/9$ tanpa mengulang perhitungan. Pada batas Robin, $y'(L) + hy(L) = 0$ berubah menjadi $u'(1) + (hL)u(1) = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan penskalaan untuk mencari $\lambda_1$ dan $\lambda_2$ dari D–N pada $[0, 5]$.</li>
    <li>Tunjukkan mengapa $h$ harus dikalikan $L$ dalam bentuk tak berdimensi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat untuk $-y'' = \lambda y$; untuk $y'' + q(x)y = \lambda y$, $q(x)$ juga ikut berubah skala.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat menghemat waktu pada perhitungan taksiran Bab 17 dan balok Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan faktor $L$ saat memindah dari $[0, 1]$ ke $[0, L]$.</p>

  </details>

  <details>
  <summary><h3>E. Memilih syarat batas yang tepat dari deskripsi fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan narasi teknik/fisika ke jenis syarat batas yang benar secara fisis dan matematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terisolasi/bebas gaya geser $\to$ Neumann.</li>
    <li>Ujung terjepit/suhu tetap $\to$ Dirichlet.</li>
    <li>Ujung berpegas/konveksi udara $\to$ Robin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan syarat batas bergantung pada besaran yang dikendalikan di ujung domain: variabel keadaan (Dirichlet), fluks/kemiringan (Neumann), atau relasi proporsional antara keduanya (Robin). <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerjemahkan narasi fisik:</p>
  <ol>
    <li>Tandai kata kunci fisik pada tiap ujung domain.</li>
    <li>Tulis hukum konstitutif lokal (Fourier, Hooke, Newton).</li>
    <li>Periksa konsistensi dimensi satuan pada tiap suku syarat batas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Batang logam panjang $L$: ujung kiri dicelupkan ke es $0^\circ\text{C}$ ($T(0)=0$, Dirichlet), ujung kanan dibungkus isolator sempurna ($T'(L)=0$, Neumann).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan jenis syarat batas untuk pipa panas dengan ujung kanan terbuka ke udara $T_\infty$.</li>
    <li>Tentukan syarat batas untuk balok terjepit di $x=0$ dan berujung bebas (gaya & momen nol) di $x=L$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup syarat batas dua titik standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung konseptual menuju soal cerita Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kata 'terisolasi' menjadi $T(L) = 0$ alih-alih $T'(L) = 0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Masalah nilai batas nonlinear sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi pengantar ringkas mengenai bagaimana sifat keberadaan dan ketunggalan berubah ketika persamaan menjadi nonlinear, menggunakan contoh analitik eksak dan intuisi metode tembakan.</p>

  <details>
  <summary><h3>A. Hilangnya prinsip superposisi pada MNB nonlinear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa $c_1 y_1 + c_2 y_2$ gagal menjadi solusi pada MNB nonlinear dan konsekuensinya pada jumlah solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksamaan $N(y_1 + y_2) \neq N(y_1) + N(y_2)$.</li>
    <li>Peluang munculnya tepat 2 solusi berhingga (mustahil pada MNB linier).</li>
    <li>Contoh $y'' + y^2 = 0$ atau $y'' = 2y^3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MNB nonlinear $y'' = f(x, y, y')$, dikotomi linier ($0, 1, \infty$ solusi) tidak lagi berlaku; sistem dapat memiliki tepat dua, tiga, atau sejumlah berhingga solusi berbeda. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memeriksa nonlinearitas:</p>
  <ol>
    <li>Uji apakah $N[cy] = cN[y]$ untuk konstanta $c \neq 1$.</li>
    <li>Jika gagal, hindari menulis solusi umum sebagai kombinasi linier.</li>
    <li>Cari solusi khusus langsung atau gunakan metode kualitatif/tembakan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' = 2y^3$, $y(1) = 1$, $y(2) = 1/2$: fungsi $y(x) = 1/x$ memenuhi $y'' = 2/x^3 = 2y^3$, $y(1)=1, y(2)=1/2$. Namun $2y(x) = 2/x$ memberi $(2y)'' = 4/x^3 \neq 16/x^3 = 2(2y)^3$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi bahwa $y(x) = -1/x$ juga memenuhi $y'' = 2y^3$ tetapi gagal memenuhi $y(1) = 1$.</li>
    <li>Mengapa $y'' + \sin y = 0$ tidak dapat dipecahkan dengan superposisi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar kualitatif dan contoh eksak elementer; teori bifurkasi lanjut di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas berlakunya alternatif Fredholm Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $\det(M) \neq 0$ pada persamaan nonlinear.</p>

  </details>

  <details>
  <summary><h3>B. Contoh MNB nonlinear dengan banyak solusi berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fenomena dua solusi terpisah (cabang bawah dan cabang atas) pada model MNB nonlinear klasik seperti Bratu 1D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Bratu $y'' + \lambda e^y = 0$, $y(0)=y(1)=0$.</li>
    <li>Nilai kritis $\lambda_c \approx 3{,}5138$.</li>
    <li>Tiga rezim: 2 solusi ($0 < \lambda < \lambda_c$), 1 solusi ($\lambda = \lambda_c$), 0 solusi ($\lambda > \lambda_c$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah Bratu satu dimensi $y'' + \lambda e^y = 0$, $y(0)=y(1)=0$, terdapat parameter kritis $\lambda_c \approx 3{,}5138$ yang memisahkan rezim dua solusi, satu solusi, dan tanpa solusi. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menafsirkan rezim nonlinear:</p>
  <ol>
    <li>Amati sifat cembung/cekung solusi dari tanda $y'' = -\lambda e^y < 0$.</li>
    <li>Periksa simetri solusi terhadap titik tengah $x = 1/2$ sehingga $y'(1/2) = 0$.</li>
    <li>Identifikasi bahwa tidak ada solusi saat parameter melampaui titik balik $\lambda_c$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + \lambda e^y = 0$, $y(0)=y(1)=0$ dengan $\lambda = 1$, terdapat tepat dua solusi simetris berbentuk lengkungan positif: satu solusi landai bernilai maksimum kecil dan satu solusi tajam bernilai maksimum besar.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Jelaskan mengapa setiap solusi $y$ dari $y'' + \lambda e^y = 0$ ($\lambda > 0$), $y(0)=y(1)=0$ wajib positif di $(0, 1)$.</li>
    <li>Bandingkan jumlah solusi Bratu ($\lambda = 1$) dengan kasus linier.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut penurunan bentuk tertutup $\cosh$ Bratu secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam terhadap Bab 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi yang melengkung positif hanya bisa tunggal.</p>

  </details>

  <details>
  <summary><h3>C. Intuisi metode tembakan (shooting method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami gagasan dasar mengubah MNB menjadi rangkaian MNA berparameter kemiringan awal $s = y'(a)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tembakan $F(s) = y(b; s) - \beta$.</li>
    <li>Pencarian akar $F(s) = 0$ (biseksi/secant).</li>
    <li>Banyak akar $s$ menandakan banyak solusi MNB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode tembakan mengubah MNB $y'' = f(x, y, y')$, $y(a)=\alpha, y(b)=\beta$ menjadi pencarian akar $s$ dari persamaan $F(s) = y(b; s) - \beta = 0$, di mana $y(x; s)$ adalah solusi MNA dengan $y(a)=\alpha, y'(a)=s$. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dasar metode tembakan:</p>
  <ol>
    <li>Tebak dua nilai kemiringan awal $s_0$ dan $s_1$.</li>
    <li>Selesaikan MNA untuk masing-masing nilai dan evaluasi $F(s_0), F(s_1)$.</li>
    <li>Perbaiki $s$ hingga $F(s) \approx 0$ (gunakan perubahan tanda untuk menjepit akar).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus linier uji $y'' = 2$, $y(0)=0, y(1)=3$: $y(x; s) = x^2 + sx$, sehingga $F(s) = 1 + s - 3 = s - 2$. Hanya 1 akar tepat $s = 2$, memberi $y(x) = x^2 + 2x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis fungsi tembakan $F(s)$ untuk $y'' + y = 0$, $y(0)=0, y(\pi/2)=4$.</li>
    <li>Tentukan akar $s$ dari $F(s) = 0$ tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya konsep analitik/skematik; analisis galat numerik RK4 di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke interpretasi geometris Bab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode tembakan hanya butuh satu tebakan tetap tanpa koreksi akar.</p>

  </details>

  <details>
  <summary><h3>D. Linearisasi lokal di sekitar solusi trivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinierkan MNB nonlinear seperti $y'' + \lambda\sin y = 0$ di sekitar $y = 0$ untuk menaksir titik munculnya cabang nontrivial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi $\sin y \approx y$ untuk $|y|$ kecil.</li>
    <li>Pendeteksian titik bifurkasi dari nilai eigen linier $\lambda_n = (n\pi/L)^2$.</li>
    <li>Batas validitas linearisasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik kemunculan solusi nontrivial kecil pada $y'' + \lambda\sin y = 0$, $y(0)=y(L)=0$ terjadi tepat pada nilai eigen linearisasinya $y'' + \lambda y = 0$, yaitu $\lambda_n = (n\pi/L)^2$. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah linearisasi di sekitar $y = 0$:</p>
  <ol>
    <li>Ganti fungsi nonlinear $f(y)$ dengan deret Taylor orde satu $f(0) + f'(0)y$.</li>
    <li>Selesaikan masalah eigen linier yang dihasilkan.</li>
    <li>Catat bahwa linearisasi valid hanya untuk amplitudo $|y| \ll 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Batang elastika tertekan memenuhi $\theta'' + \lambda\sin\theta = 0$, $\theta'(0)=\theta'(L)=0$ (atau Dirichlet). Linearisasi $\theta'' + \lambda\theta = 0$ memprediksi tekuk awal pada $\lambda_1 = (\pi/L)^2$ sesuai rumus Euler.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Linierkan $y'' + \lambda\sinh y = 0$ di sekitar $y = 0$.</li>
    <li>Tentukan nilai eigen pertama dari hasil linearisasi pada $[0, 1]$ dengan batas Dirichlet.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal bifurkasi Rabinowitz berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali MNB nonlinear ke teori spektral linier Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan linearisasi $\sin y \approx y$ untuk menghitung solusi beramplitudo besar.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbedaan linier vs nonlinear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perbedaan kualitatif antara MNB linier dan nonlinear dalam aspek keberadaan, ketunggalan, dan alat uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah solusi: $\{0, 1, \infty\}$ (linier) vs sebarang (nonlinear).</li>
    <li>Alat uji: determinan/Fredholm (linier) vs tembakan/linearisasi/energi (nonlinear).</li>
    <li>Sensitivitas terhadap besarnya nilai batas $\alpha, \beta$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan MNB linier yang sifat ketunggalannya independen dari $(\alpha, \beta)$, pada MNB nonlinear perubahan nilai batas saja dapat melahirkan atau melenyapkan solusi. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar banding cepat:</p>
  <ol>
    <li>Periksa apakah ODE dan kedua batas linier terhadap $y, y', y''$.</li>
    <li>Jika linier, jalankan alur determinan dan Fredholm Bab 5.</li>
    <li>Jika nonlinear, periksa solusi eksak khusus, linearisasi sekitar titik tetap, atau metode tembakan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + \lambda\sin y = 0$ di $[0, \pi]$, batas $y(0)=y(\pi)=0$ memiliki solusi trivial di semua $\lambda$ dan bercabang di $\lambda = 1, 4, 9, \dots$, sedangkan $y'' = -1$ linier tidak pernah bergantung pada tanda amplitudo beban.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Sebutkan dua sifat MNB linier yang gugur pada MNB nonlinear.</li>
    <li>Tentukan apakah $y'' + e^x y = y^2$ linier atau nonlinear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup selingan nonlinear sebelum masuk tabel referensi Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Membekali kewaspadaan agar tidak salah menerapkan teorema Bab 5 di luar ruang lingkupnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan koefisien variabel bebas $e^x$ (tetap linier) dengan fungsi $e^y$ (nonlinear).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel jenis syarat batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan tabel dan rujukan ringkas terstruktur mengenai rumus syarat batas, persamaan karakteristik, spektrum, fungsi eigen, dan multiplisitas untuk selang $[0, L]$.</p>

  <details>
  <summary><h3>A. Tabel ringkas batas Dirichlet dan Neumann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan memverifikasi kembali seluruh entri spektral untuk batas D–D dan N–N pada selang $[0, L]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D–D: $\lambda_n = (n\pi/L)^2$, $n \ge 1$, $\phi_n = \sin(n\pi x/L)$.</li>
    <li>N–N: $\lambda_n = (n\pi/L)^2$, $n \ge 0$, $\phi_0 = 1$, $\phi_n = \cos(n\pi x/L)$.</li>
    <li>Norma $L^2$: $\|\phi_n\|^2 = L/2$ ($n\ge 1$), $\|\phi_0\|^2 = L$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $-y'' = \lambda y$ pada $[0, L]$: batas D–D memiliki norma kuadrat $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$, sedangkan N–N memiliki $\int_0^L 1^2\,dx = L$ untuk $n=0$ dan $L/2$ untuk $n\ge 1$. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara memakai tabel D–D dan N–N:</p>
  <ol>
    <li>Pastikan titik awal selang adalah $x = 0$ (atau lakukan geser $x - a$).</li>
    <li>Baca indeks mulai $n = 1$ (D–D) atau $n = 0$ (N–N).</li>
    <li>Gunakan nilai norma kuadrat saat menghitung koefisien proyeksi atau Fredholm.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, \pi]$: norma kuadrat $\sin(nx)$ adalah $\pi/2$ ($n \ge 1$), norma kuadrat $1$ adalah $\pi$, dan norma kuadrat $\cos(nx)$ adalah $\pi/2$ ($n \ge 1$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$ menggunakan identitas setengah sudut.</li>
    <li>Hitung koefisien proyeksi $f(x) = 1$ terhadap $\phi_1(x) = \sin(\pi x/L)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tabel khusus untuk operator konstan $-y'' = \lambda y$.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan cepat saat mengerjakan Bab 14 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan norma $L/2$ untuk modus konstan $\phi_0 = 1$ padahal nilainya $L$.</p>

  </details>

  <details>
  <summary><h3>B. Tabel ringkas batas campuran D–N dan N–D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan entri tabel batas campuran untuk menyelesaikan soal resonansi dan mode getar pipa terbuka-tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D–N ($y(0)=0, y'(L)=0$): $k_n = \frac{(2n-1)\pi}{2L}$, $\phi_n = \sin(k_n x)$.</li>
    <li>N–D ($y'(0)=0, y(L)=0$): $k_n = \frac{(2n-1)\pi}{2L}$, $\phi_n = \cos(k_n x)$.</li>
    <li>Norma kuadrat kedua kasus tepat $L/2$ untuk semua $n \ge 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua konfigurasi campuran D–N dan N–D berbagi spektrum identik $\lambda_n = \left(\frac{(2n-1)\pi}{2L}\right)^2$ ($n \ge 1$) dengan norma kuadrat $\int_0^L \phi_n^2(x)\,dx = L/2$. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara membaca entri campuran:</p>
  <ol>
    <li>Pilih fungsi $\sin$ bila ujung kiri bernilai nol (Dirichlet).</li>
    <li>Pilih fungsi $\cos$ bila ujung kiri berturunan nol (Neumann).</li>
    <li>Ingat hanya bilangan ganjil $2n - 1$ yang muncul pada pembilang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk pipa organa tertutup di $x=0$ dan terbuka di $x=L$: frekuensi resonansi mengikuti kelipatan ganjil $1 : 3 : 5 : \dots$, sesuai $k_n = (2n-1)\pi/(2L)$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tulis tiga fungsi eigen pertama untuk $y'(0)=0, y(2)=0$.</li>
    <li>Hitung $\int_0^1 \cos^2(\frac{3\pi}{2}x)\,dx$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup redaman akustik ujung pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel Bab 12 sebelum kasus Robin dan periodik.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasangkan $\sin$ saat ujung kiri berbatas Neumann.</p>

  </details>

  <details>
  <summary><h3>C. Tabel ringkas batas Robin dan syarat positifitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum persamaan transendental untuk tiga kombinasi tanda koefisien Robin serta memeriksa ada tidaknya $\lambda \le 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>D–R ($y(0)=0, y'(L)+hy(L)=0$): $\tan(kL) = -k/h$.</li>
    <li>N–R ($y'(0)=0, y'(L)+hy(L)=0$): $\tan(kL) = h/k$.</li>
    <li>R–R: $(k^2 - h_1 h_2)\tan(kL) = k(h_1 + h_2)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk koefisien fisik positif ($h, h_1, h_2 > 0$ pada tanda normal keluar), seluruh nilai eigen D–R, N–R, dan R–R bersifat positif tegas ($\lambda_1 > 0$). <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara membaca entri Robin:</p>
  <ol>
    <li>Pastikan tanda syarat batas cocok dengan konvensi normal keluar: $-y'(0)+h_1 y(0)=0$ dan $y'(L)+h_2 y(L)=0$.</li>
    <li>Jika $h_1, h_2 > 0$, abaikan kasus $\lambda \le 0$ (atau verifikasi singkat).</li>
    <li>Gunakan grafik perpotongan $\tan(kL)$ dengan kurva rasional $k$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada N–R dengan $y'(0)=0, y'(1)+y(1)=0$: $y = \cos(kx)$ memberi $-k\sin k + \cos k = 0 \iff \tan k = 1/k$. Akar pertama terletak di $(0, \pi/2)$, bernilai $k_1 \approx 0{,}8603$, $\lambda_1 \approx 0{,}7402$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Turunkan persamaan transendental untuk $-y'(0) + h_1 y(0) = 0$ dan $y'(L) + h_2 y(L) = 0$.</li>
    <li>Periksa bahwa saat $h_1 = h_2 = 0$, persamaan tereduksi menjadi $\tan(kL) = 0$ (kasus N–N).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perubahan tanda $h < 0$ harus selalu diuji terpisah untuk $\lambda \le 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan tepat untuk menghindari jebakan tanda di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konvensi tanda normal keluar di ujung kiri $x = 0$.</p>

  </details>

  <details>
  <summary><h3>D. Tabel ringkas batas periodik dan anti-periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat periodik ($y(a)=y(b), y'(a)=y'(b)$) dari anti-periodik ($y(a)=-y(b), y'(a)=-y'(b)$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periodik pada $[0, 2L]$: $k_n = n\pi/L$, $n \ge 0$ (ganda untuk $n\ge 1$).</li>
    <li>Anti-periodik pada $[0, 2L]$: $k_n = (2n-1)\pi/(2L)$, $n \ge 1$ (ganda).</li>
    <li>Kedua kasus memiliki pasangan ortogonal $\cos, \sin$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang sepanjang $P = b - a$, batas periodik memberi $\lambda_n = (2n\pi/P)^2$ ($n\ge 0$), sedangkan anti-periodik memberi $\lambda_n = ((2n-1)\pi/P)^2$ ($n\ge 1$), keduanya bermultiplisitas 2 untuk $\lambda > 0$. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membedakan periodik vs anti-periodik:</p>
  <ol>
    <li>Periksa tanda pada kedua persamaan batas: sama tanda (periodik) atau berlawanan tanda (anti-periodik).</li>
    <li>Tentukan panjang periode $P = b - a$.</li>
    <li>Hitung $\lambda_n$ dan tulis pasangan basis $\cos(k_n x), \sin(k_n x)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y(0) = -y(\pi)$ dan $y'(0) = -y'(\pi)$ ($P = \pi$): $k_n = 2n - 1$, jadi $\lambda_1 = 1$ dengan pasangan $\cos x, \sin x$; $\lambda_2 = 9$ dengan pasangan $\cos 3x, \sin 3x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai eigen pertama dan basis eigen anti-periodik pada $[-1, 1]$.</li>
    <li>Buktikan $\lambda = 0$ bukan nilai eigen anti-periodik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk domain 1D sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum lengkap tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan periode $L$ alih-alih $P = 2L$ saat selang ditulis $[-L, L]$.</p>

  </details>

  <details>
  <summary><h3>E. Panduan cepat memilih uji keberadaan per baris tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan setiap baris jenis syarat batas dengan uji keberadaan tercepatnya saat menyelesaikan MNB tak homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kompatibilitas untuk setiap kasus singular.</li>
    <li>Kaitan langsung $\det(M) = 0$ terhadap parameter $k$ yang diberikan.</li>
    <li>Ringkasan tanda syarat batas non-homogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel syarat batas memungkinkan deteksi resonansi secara instan hanya dengan membandingkan koefisien $\omega$ pada $y'' + \omega^2 y = r(x)$ terhadap daftar $k_n$ pada tabel. <em>Rujukan: (Coddington &amp; Levinson, 1955).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian cepat:</p>
  <ol>
    <li>Baca $\omega$ dari $y'' + \omega^2 y = r(x)$ dan panjang $L = b - a$.</li>
    <li>Cocokkan $\omega$ dengan kolom $k_n$ sesuai jenis syarat batas.</li>
    <li>Jika tidak cocok, solusi tunggal terjamin; jika cocok, langsung jalankan uji integral Fredholm.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' + \frac{9\pi^2}{4}y = x$, $y(0)=0, y'(1)=0$: $\omega = 3\pi/2$, yang tepat sama dengan $k_2$ pada tabel D–N ($L=1$). Maka langsung uji $\int_0^1 x\sin(\frac{3\pi}{2}x)\,dx = -\frac{4}{9\pi^2} \neq 0$, sehingga pasti tanpa solusi!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Gunakan tabel untuk memeriksa langsung keberadaan $y'' + \pi^2 y = \cos(\pi x)$, $y'(0)=y'(1)=0$.</li>
    <li>Periksa $y'' + \pi^2 y = 1$, $y(0)=y(1)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus operator konstan $y'' + \omega^2 y$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan diagnostik cepat pada Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa menghitung $y_p$ panjang sebelum memeriksa kecocokan $\omega$ dengan $k_n$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum nilai batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi dan mengoreksi kesalahan klasik yang paling sering terjadi saat menyelesaikan MNB dan masalah eigen, lengkap dengan perbaikan baris demi baris.</p>

  <details>
  <summary><h3>A. Menerapkan syarat batas pada solusi homogen saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki kesalahan mengunci $c_1, c_2$ sebelum menambahkan $y_p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi kesalahan: $B[y_h] = \gamma \neq B[y_h + y_p]$.</li>
    <li>Koreksi: terapkan batas pada $y = y_h + y_p$ lengkap.</li>
    <li>Uji residu untuk menangkap kesalahan secara instan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menentukan konstanta integrasi hanya dari $y_h$ lalu menambahkan $y_p$ menyebabkan syarat batas meleset sebesar $B_i[y_p]$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit dan koreksi:</p>
  <ol>
    <li>Cek apakah $y_p$ ikut dievaluasi pada $x = a$ dan $x = b$.</li>
    <li>Jika tidak, susun ulang sistem $M\mathbf{c} = \gamma - B[y_p]$.</li>
    <li>Verifikasi substitusi akhir pada $y(a)$ dan $y(b)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = 1$, $y(0)=0, y(\pi/2)=0$: pengerjaan salah mengunci $c_1=c_2=0$ dari $y_h$ lalu menulis $y = 1$ (melanggar $y(0)=0$). Pengerjaan benar: $y = c_1\cos x + c_2\sin x + 1 \Rightarrow c_1 = -1, c_2 = -1$, yaitu $y = 1 - \cos x - \sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Temukan dan perbaiki kesalahan serupa pada $y'' - y = 2$, $y(0)=0, y(1)=0$.</li>
    <li>Jelaskan mengapa kesalahan ini kebetulan tidak tampak bila $B[y_p] = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh MNB linier tak homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin verifikasi Bab 1.E dan Bab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan $c_1=c_2=0$ setiap kali syarat batas bernilai nol.</p>

  </details>

  <details>
  <summary><h3>B. Melewatkan nilai eigen nol pada Neumann dan periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pencoretan faktor $k$ yang menghilangkan akar $\lambda = 0$ pada syarat batas turunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencoretan ilegal $k\sin(kL) = 0 \to \sin(kL) = 0$.</li>
    <li>Keharusan memeriksa $k = 0$ secara terpisah.</li>
    <li>Pengaruh pada kelengkapan basis deret kosinus/Fourier.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat menyelesaikan $y'' + \lambda y = 0$ dengan syarat Neumann atau periodik, membagi persamaan dengan $k$ sebelum memeriksa $k = 0$ akan menghilangkan nilai eigen dasar $\lambda_0 = 0$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan:</p>
  <ol>
    <li>Selalu tulis tiga bagian terpisah: Kasus 1 ($\lambda < 0$), Kasus 2 ($\lambda = 0$), Kasus 3 ($\lambda > 0$).</li>
    <li>Pada Kasus 2, selalu uji polinomial linier $y = c_1 x + c_2$.</li>
    <li>Pastikan konstanta $y = C \neq 0$ lolos kedua syarat batas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'(0)=y'(L)=0$: jawaban salah menulis $\lambda_n = (n\pi/L)^2, n \ge 1$ saja. Akibatnya fungsi konstan seperti $f(x) = 5$ gagal direpresentasikan dalam deret kosinus! Jawaban benar wajib menyertakan $\lambda_0 = 0, \phi_0 = 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Periksa apakah $\lambda = 0$ muncul pada $y'' + \lambda y = 0$, $y'(0)=0, y'(1)+y(1)=0$.</li>
    <li>Tulis alasan mengapa $\lambda = 0$ lenyap bila salah satu ujung bertipe Dirichlet.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Juga berlaku pada masalah eigen dengan bobot tak konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan tabel Bab 12.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas persamaan oleh faktor parameter yang mungkin bernilai nol.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan kemungkinan nilai eigen negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi batas Robin tertentu yang secara sah menghasilkan nilai eigen $\lambda < 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala $\tanh(kL) = k/h$ untuk $h < 0$ pada $y'(L) + hy(L) = 0$.</li>
    <li>Batas ambang munculnya $\lambda = 0$ dan $\lambda < 0$ ($hL < -1$).</li>
    <li>Verifikasi kurva hiperbolik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y'' + \lambda y = 0$, $y(0)=0$, $y'(L) + hy(L) = 0$, nilai eigen negatif muncul tepat ketika $hL < -1$, dan $\lambda = 0$ muncul tepat saat $hL = -1$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit $\lambda < 0$:</p>
  <ol>
    <li>Periksa tanda parameter $h$ pada syarat Robin.</li>
    <li>Uji $\lambda = 0$: $y = c_2 x$ memberi $c_2(1 + hL) = 0$.</li>
    <li>Uji $\lambda = -k^2$: bandingkan kemiringan awal $\tanh(kL)$ terhadap $-k/h$ di $k = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $L = 1$ dan $h = -3$: syarat $y'(1) - 3y(1) = 0$. Karena $hL = -3 < -1$, terdapat akar $\lambda_1 < 0$ dari $\tanh k = k/3$, dengan $k_1 \approx 2{,}985$ ($\lambda_1 \approx -8{,}91$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan nilai $h$ kritis sehingga $\lambda = 0$ menjadi nilai eigen pada $[0, 2]$ dengan $y(0)=0, y'(2)+hy(2)=0$.</li>
    <li>Jelaskan secara grafis mengapa $\tanh k = k/0{,}5$ tidak punya akar positif $k > 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas potensi $q(x) < 0$ yang juga dapat memicu $\lambda < 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur tiga kasus Bab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh masalah eigen ODE orde dua pasti berspektrum $\lambda > 0$.</p>

  </details>

  <details>
  <summary><h3>D. Salah menulis argumen pada selang bukan $[0, L]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kesalahan menulis $\sin(n\pi x/(b-a))$ tanpa pergeseran $(x - a)$ pada selang $[a, b]$ dengan $a \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala gagal memenuhi $y(a) = 0$.</li>
    <li>Koreksi substitusi $x \mapsto x - a$.</li>
    <li>Pemeriksaan cepat di kedua titik ujung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang umum $[a, b]$, fungsi eigen Dirichlet berbentuk $\sin\left(\frac{n\pi(x-a)}{b-a}\right)$, bukan $\sin\left(\frac{n\pi x}{b-a}\right)$ kecuali saat $a$ kelipatan bulat dari $b - a$. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit ujung selang:</p>
  <ol>
    <li>Evaluasi fungsi eigen yang ditulis pada $x = a$.</li>
    <li>Pastikan nilainya tepat $0$ (untuk Dirichlet) atau turunannya $0$ (untuk Neumann).</li>
    <li>Jika gagal, ganti variabel $x$ dengan $x - a$ dan uji ulang di $x = b$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[1, 3]$ ($L = 2$): jawaban salah $\phi_1(x) = \sin(\pi x/2)$ memberi $\phi_1(1) = 1 \neq 0$! Koreksi: $\phi_1(x) = \sin(\pi(x-1)/2)$ memberi $\phi_1(1) = 0$ dan $\phi_1(3) = \sin\pi = 0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Perbaiki $\phi_n(x) = \cos(n\pi x/3)$ agar memenuhi syarat Neumann pada $[2, 5]$.</li>
    <li>Kapan $\sin(n\pi x/L)$ kebetulan tetap valid di $[a, a+L]$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada semua domain 1D tergeser.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada latihan Bab 14 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memastikan panjang $L = b - a$ benar tanpa memeriksa titik awal $a$.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan uji resonansi sebelum mengklaim ketunggalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membiasakan uji awal $\det(M) = 0$ agar tidak menyimpulkan solusi tunggal pada sistem yang sebenarnya kosong atau berparameter bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya pembagian nol tersembunyi.</li>
    <li>Pengujian sistem diperbesar $[M \mid \mathbf{b}]$.</li>
    <li>Contoh koreksi lengkap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pengerjaan MNB, setiap kali membagi persamaan oleh $\sin(\omega L)$ atau $\cos(\omega L)$, wajib diperiksa apakah faktor pembagi tersebut bernilai nol. <em>Rujukan: (Zill, 2018).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit pembagian parameter:</p>
  <ol>
    <li>Catat setiap langkah yang membagi dengan fungsi parameter.</li>
    <li>Pisahkan cabang saat pembagi bernilai nol.</li>
    <li>Pada cabang nol tersebut, lakukan uji Fredholm atau eliminasi Gauss.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + \omega^2 y = 1$, $y(0)=y(\pi)=0$: membagi $c_2\sin(\omega\pi) = \frac{\cos(\omega\pi) - 1}{\omega^2}$ secara membabi buta gagal mendeteksi bahwa $\omega = 1$ membuat ruas kiri $0$ dan ruas kanan $-2$ (tanpa solusi), sedangkan $\omega = 2$ membuat $0 = 0$ (tak hingga solusi).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Analisis lengkap cabang $\omega = 1, 2, 3$ pada $y'' + \omega^2 y = 1$, $y(0)=y(\pi)=0$.</li>
    <li>Rumuskan aturan umum untuk $\omega = n$ genap vs ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup daftar kesalahan umum sebelum masuk blok latihan intensif Bab 14–16.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh jebakan Bab 5–10 ke dalam satu daftar periksa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus faktor $\sin(\omega\pi)$ dari penyebut tanpa mengevaluasi nilai $\omega$ bulat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan syarat Dirichlet</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk masalah nilai batas bertipe Dirichlet, mulai dari koefisien konstan sederhana hingga kasus resonan, selang tergeser, dan verifikasi lengkap.</p>

  <details>
  <summary><h3>A. Dirichlet non-resonan berkoefisien konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dengan cepat dan tepat MNB Dirichlet non-resonan bertipe hiperbolik dan trigonometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus hiperbolik $y'' - k^2 y = r(x)$.</li>
    <li>Kasus trigonometrik non-resonan.</li>
    <li>Verifikasi substitusi ganda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y'' - k^2 y = r(x)$ ($k \neq 0$), solusi Dirichlet selalu tunggal karena $\sinh(kL) \neq 0$ untuk setiap $L > 0$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Tulis basis $\cosh(kx), \sinh(kx)$ atau $e^{kx}, e^{-kx}$.</li>
    <li>Cari $y_p$ sederhana.</li>
    <li>Selesaikan $c_1, c_2$ dari $y(a)=\alpha, y(b)=\beta$ dan verifikasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Selesaikan $y'' - y = 1$, $y(0) = 0$, $y(1) = 0$: $y_p = -1$, $y = c_1\cosh x + c_2\sinh x - 1$. Dari $y(0)=0 \Rightarrow c_1 = 1$. Dari $y(1)=0 \Rightarrow \cosh 1 + c_2\sinh 1 = 1 \Rightarrow c_2 = \frac{1 - \cosh 1}{\sinh 1}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' - 4y = 8$, $y(0)=0, y(1)=0$.</li>
    <li>Selesaikan $y'' + y = 2$, $y(0)=0, y(\pi/2)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus MNB Dirichlet terverifikasi non-resonan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun kelancaran aljabar sebelum soal resonan.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan tanda pada $y_p = -1$ untuk $y'' - y = 1$.</p>

  </details>

  <details>
  <summary><h3>B. Dirichlet tak homogen pada selang umum $[a, b]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani batas Dirichlet dengan $a \neq 0$ dan $\alpha, \beta \neq 0$ memakai teknik pengangkatan batas maupun langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengangkatan linier $w(x) = \alpha + \frac{\beta - \alpha}{b - a}(x - a)$.</li>
    <li>Koordinat geser $\xi = x - a$.</li>
    <li>Pemeriksaan konsistensi nilai di $a$ dan $b$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan variabel geser $\xi = x - a$ dan fungsi pengangkat $w(x)$ menyederhanakan Dirichlet pada $[a, b]$ menjadi masalah berbatas nol pada $[0, L]$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan selang umum:</p>
  <ol>
    <li>Hitung $L = b - a$ dan buat fungsi pengangkat $w(x)$.</li>
    <li>Tulis persamaan untuk $u = y - w$.</li>
    <li>Selesaikan $u$, lalu jumlahkan $y = u + w$ dan uji di $x = a$ serta $x = b$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 6x$, $y(1) = 2$, $y(2) = 9$: $y = x^3 + c_1 x + c_2$. Dari $1 + c_1 + c_2 = 2$ dan $8 + 2c_1 + c_2 = 9$, kurangkan: $7 + c_1 = 7 \Rightarrow c_1 = 0$, lalu $c_2 = 1$. Solusi: $y(x) = x^3 + 1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' = 12x^2$, $y(1) = 0, y(2) = 15$.</li>
    <li>Selesaikan $y'' + 4y = 0$, $y(1) = 2, y(1 + \pi/4) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan perubahan skala tak berdimensi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian substitusi batas bawah $a \neq 0$ (mencegah kesalahan 13.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan variabel $\xi$ ke $x - a$ pada jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosis resonansi Dirichlet (kosong vs tak hingga)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan soal Dirichlet resonan mana yang kosong dan mana yang memiliki solusi tak hingga memakai integral Fredholm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $\int_0^L r(x)\sin(n\pi x/L)\,dx$.</li>
    <li>Pencarian $y_p$ khusus saat integral nol.</li>
    <li>Penulisan lengkap $+C\sin(n\pi x/L)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Dirichlet resonan $y'' + (n\pi/L)^2 y = r(x)$, $y(0)=y(L)=0$, masalah konsisten jika dan hanya jika $\int_0^L r(x)\sin(n\pi x/L)\,dx = 0$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan resonansi:</p>
  <ol>
    <li>Identifikasi indeks resonan $n$.</li>
    <li>Hitung integral ortogonalitas $I$.</li>
    <li>Bila $I = 0$, cari $y_p$ dan tambahkan $C\sin(n\pi x/L)$; bila $I \neq 0$, nyatakan tak ada solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = \sin(2x)$, $y(0)=y(\pi)=0$: $\phi = \sin x$, $I = \int_0^\pi \sin(2x)\sin x\,dx = 0$ (konsisten!). Didapat $y_p = -\frac{1}{3}\sin(2x)$ yang sudah bernilai nol di $0$ dan $\pi$, jadi solusi umum: $y(x) = -\frac{1}{3}\sin(2x) + C\sin x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan keberadaan dan solusi (jika ada) untuk $y'' + 4y = \sin x$, $y(0)=y(\pi)=0$.</li>
    <li>Tentukan keberadaan untuk $y'' + 4y = \sin(2x)$, $y(0)=y(\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus ODE linier dengan $\det(M) = 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara praktis Bab 5.B, 6.A, dan 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap gaya sinus pada resonansi pasti gagal, padahal $\sin(2x)$ ortogonal terhadap $\sin x$.</p>

  </details>

  <details>
  <summary><h3>D. Dirichlet dengan suku peredam $by'$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNB Dirichlet $y'' + by' + cy = r(x)$ dengan diskriminan positif, nol, dan negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga tipe akar persamaan karakteristik.</li>
    <li>Akar kembar $(c_1 + c_2 x)e^{mx}$.</li>
    <li>Akar kompleks $e^{\alpha x}(c_1\cos\beta x + c_2\sin\beta x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan tipe solusi homogen pada $y'' + by' + cy = r(x)$ mengikuti tanda diskriminan $b^2 - 4c$, namun syarat batas Dirichlet tetap menghasilkan sistem linier $2 \times 2$ untuk $c_1, c_2$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Cari akar karakteristik $m_1, m_2$ dan tulis $y_h$.</li>
    <li>Tentukan $y_p$ sesuai bentuk $r(x)$.</li>
    <li>Substitusikan kedua syarat Dirichlet dan selesaikan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' - 2y' + y = 0$, $y(0)=1, y(1)=0$: akar kembar $m=1$, $y = (c_1 + c_2 x)e^x$. Dari $y(0)=1 \Rightarrow c_1 = 1$; $y(1) = (1 + c_2)e = 0 \Rightarrow c_2 = -1$. Solusi: $y(x) = (1 - x)e^x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' + 4y' + 4y = 0$, $y(0)=2, y(1)=0$.</li>
    <li>Selesaikan $y'' + 2y' + 5y = 0$, $y(0)=0, y(\pi/4)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koefisien konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kelancaran tiga kasus akar karakteristik pada konteks MNB.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $x$ pada solusi kedua ketika akar karakteristik kembar.</p>

  </details>

  <details>
  <summary><h3>E. Dirichlet pada persamaan Cauchy-Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan MNB Dirichlet berbentuk $x^2 y'' + axy' + by = r(x)$ pada selang positif $[x_1, x_2]$ ($x_1 > 0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan indikial $m(m-1) + am + b = 0$.</li>
    <li>Uji singularitas $0 \notin [x_1, x_2]$.</li>
    <li>Solusi basis $x^{m_1}, x^{m_2}$ atau $x^\alpha\cos(\beta\ln x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MNB Cauchy-Euler reguler pada $[x_1, x_2]$ dengan $0 < x_1 < x_2$ memiliki basis daya $x^m$ yang diuji langsung di ujung $x_1$ dan $x_2$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Pastikan $x = 0$ tidak termasuk dalam selang.</li>
    <li>Selesaikan persamaan indikial dan bangun $y_h$.</li>
    <li>Cari $y_p$ (mis. coba $Ax^k$) dan terapkan syarat Dirichlet.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $x^2 y'' - 2y = 0$, $y(1)=2, y(2)=5/2$: indikial $m^2 - m - 2 = 0 \Rightarrow m = 2, -1$. Jadi $y = c_1 x^2 + c_2 x^{-1}$. Dari $c_1 + c_2 = 2$ dan $4c_1 + c_2/2 = 5/2$, didapat $c_1 = 3/7, c_2 = 11/7$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $x^2 y'' - 2xy' + 2y = 0$, $y(1)=3, y(2)=6$.</li>
    <li>Cek apakah $x^2 y'' + xy' + y = 0$ memiliki solusi nontrivial untuk $y(1)=0, y(e^\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Titik singular $x = 0$ berada di luar bahasan latihan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan latihan Dirichlet lintas tipe ODE sebelum Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan persamaan indikial menjadi $m^2 + am + b = 0$ (lupa suku $-m$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan syarat Neumann</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan syarat batas turunan pertama (Neumann), mulai dari verifikasi konsistensi fluks, penyelesaian kasus tak homogen konsisten, hingga penguncian konstanta rata-rata nol.</p>

  <details>
  <summary><h3>A. Neumann murni dengan syarat kompatibilitas fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dan menyelesaikan MNB bertipe $y'' = r(x)$ dengan syarat $y'(a)=\alpha, y'(b)=\beta$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan integral $\int_a^b r(x)\,dx = \beta - \alpha$.</li>
    <li>Integrasi langsung dua kali.</li>
    <li>Konstanta bebas $+C$ pada solusi akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y'' = r(x)$ dengan $y'(a)=\alpha, y'(b)=\beta$, solusi eksis jika dan hanya jika $\int_a^b r(x)\,dx = \beta - \alpha$, dan bila eksis selalu berbentuk $y(x) = y_p(x) + C$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Hitung integral $\int_a^b r(x)\,dx$ dan bandingkan dengan $\beta - \alpha$.</li>
    <li>Jika cocok, integralkan $r$ sekali dengan konstanta awal $y'(a) = \alpha$.</li>
    <li>Integralkan sekali lagi dengan menambahkan konstanta bebas $C$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' = 3x^2 - 1$, $y'(0)=0, y'(1)=0$: $\int_0^1 (3x^2 - 1)\,dx = 1 - 1 = 0 = 0 - 0$ (konsisten). Didapat $y'(x) = x^3 - x$ dan $y(x) = \frac{1}{4}x^4 - \frac{1}{2}x^2 + C$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji dan selesaikan $y'' = \sin(\pi x)$, $y'(0)=0, y'(1)=2/\pi$.</li>
    <li>Uji apakah $y'' = x^2$, $y'(0)=0, y'(1)=0$ memiliki solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk $y'' = r(x)$; bila ada suku $q(x)y$ lihat subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung dari konsep Bab 2.B dan Bab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan tidak ada solusi hanya karena kedua syarat memakai turunan.</p>

  </details>

  <details>
  <summary><h3>B. Neumann non-resonan dengan suku $+q(x)y$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketunggalan dan menyelesaikan $y'' - k^2 y = r(x)$ berbatas Neumann.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya modus $\lambda = 0$ akibat suku $-k^2 y$.</li>
    <li>Determinan $\det(M) \propto \sinh(kL) \neq 0$.</li>
    <li>Tidak perlu syarat integral tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan suku $-k^2 y$ ($k > 0$) menghilangkan ketaktertunggalan batas Neumann sehingga $y'' - k^2 y = r(x)$, $y'(a)=\alpha, y'(b)=\beta$ selalu memiliki solusi tunggal. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Tulis $y = c_1\cosh(kx) + c_2\sinh(kx) + y_p$.</li>
    <li>Turunkan untuk mendapatkan $y'(x)$.</li>
    <li>Substitusikan $y'(a)=\alpha$ dan $y'(b)=\beta$ untuk mengunci $c_1, c_2$ secara unik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $y'' - y = 2$, $y'(0)=0, y'(1)=0$: $y_p = -2$, $y' = c_1\sinh x + c_2\cosh x$. Dari $y'(0)=0 \Rightarrow c_2=0$, $y'(1)=c_1\sinh 1=0 \Rightarrow c_1=0$. Solusi tunggal: $y(x) \equiv -2$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $y'' - y = 0$, $y'(0)=1, y'(1)=0$.</li>
    <li>Selesaikan $y'' - 4y = 4x$, $y'(0)=1, y'(1)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus tanda $q(x) = -k^2 < 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras jelas antara $y'' = r$ (singular) dan $y'' - y = r$ (tunggal).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan konstanta $y_p$ (hasilnya $0$) saat mengevaluasi $y'$.</p>

  </details>

  <details>
  <summary><h3>C. Neumann resonan pada persamaan osilator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji Fredholm terhadap fungsi eigen $\phi_n = \cos(n\pi x/L)$ pada $y'' + (n\pi/L)^2 y = r(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ortogonalitas terhadap $\cos(n\pi x/L)$.</li>
    <li>Pencarian $y_p$ resonan.</li>
    <li>Penulisan keluarga solusi $y_p + C\cos(n\pi x/L)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y'' + (n\pi/L)^2 y = r(x)$, $y'(0)=y'(L)=0$, solusi eksis jika dan hanya jika $\int_0^L r(x)\cos(n\pi x/L)\,dx = 0$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Identifikasi $n$ sehingga $\omega = n\pi/L$.</li>
    <li>Hitung integral uji terhadap $\cos(n\pi x/L)$.</li>
    <li>Selesaikan bila nol; nyatakan kosong bila tak nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $y'' + y = \sin x$, $y'(0)=y'(\pi)=0$: $\phi = \cos x$, $\int_0^\pi \sin x\cos x\,dx = 0$ (konsisten!). Dengan $y_p = -\frac{1}{2}x\cos x$, $y_p'(x) = -\frac{1}{2}\cos x + \frac{1}{2}x\sin x$. Periksa: $y_p'(0) = -1/2 \neq 0$, sehingga perlu tambah $c_2\sin x$ dengan $c_2 = 1/2$! Solusi lengkap: $y(x) = -\frac{1}{2}x\cos x + \frac{1}{2}\sin x + C\cos x$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi bahwa $y(x) = -\frac{1}{2}x\cos x + \frac{1}{2}\sin x$ memenuhi $y'(0)=0$ dan $y'(\pi)=0$.</li>
    <li>Uji keberadaan $y'' + y = \cos x$, $y'(0)=y'(\pi)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus kasus resonansi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran suku $c_2\sin x$ saat $y_p'$ tidak otomatis bernilai nol di ujung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y_p = -\frac{1}{2}x\cos x$ sudah memenuhi $y'(0)=0$ tanpa mengecek turunannya.</p>

  </details>

  <details>
  <summary><h3>D. Penguncian solusi unik Neumann dengan syarat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih konstanta bebas $C$ melalui syarat rata-rata nol $\int_a^b y(x)\,dx = 0$ atau syarat titik referensi $y(x_0) = y_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat rata-rata nol $\frac{1}{b-a}\int_a^b y(x)\,dx = 0$.</li>
    <li>Syarat potensial acuan $y(a) = 0$.</li>
    <li>Verifikasi dua-duanya menghasilkan turunan $y'$ sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat pengunci $\int_a^b y(x)\,dx = 0$ menghasilkan solusi unik bernorma $L^2$ terkecil untuk MNB Neumann $y'' = r(x)$ yang konsisten. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan:</p>
  <ol>
    <li>Dapatkan keluarga solusi $y(x) = y_p(x) + C$.</li>
    <li>Integralkan dari $a$ ke $b$ dan samakan dengan nol.</li>
    <li>Selesaikan $C$ dan evaluasi ulang syarat Neumann.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Melanjutkan subbab A: $y(x) = \frac{1}{4}x^4 - \frac{1}{2}x^2 + C$ pada $[0, 1]$. Integral $\int_0^1 y(x)\,dx = \frac{1}{20} - \frac{1}{6} + C = -\frac{7}{60} + C = 0$, jadi $C = \frac{7}{60}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan $C$ pada $y(x) = \frac{1}{3}x^3 - \frac{1}{2}x^2 + C$ di $[0, 1]$ agar rata-ratanya nol.</li>
    <li>Cek apakah syarat $y(0) = 0$ mengubah nilai $y'(1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus saat konstanta adalah elemen kernel.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali metode proyeksi norm-minimum Bab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan syarat integral dapat menyelamatkan MNB Neumann yang tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>E. Neumann fisik: batang terisolasi dengan sumber simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan distribusi suhu tunak pada batang terisolasi dengan sumber panas neto nol ($Q(x)$ positif di kiri, negatif di kanan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan panas masuk = panas keluar.</li>
    <li>Titik ekstrem suhu di lokasi $Q(x)$ berubah tanda.</li>
    <li>Interpretasi fisik pergeseran suhu acuan $T_0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batang terisolasi $T''(x) = -Q(x)/k$, $T'(0)=T'(L)=0$ mencapai keadaan tunak hanya jika daya total sumber bernilai nol: $\int_0^L Q(x)\,dx = 0$. <em>Rujukan: (Strauss, 2008).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah latihan pemodelan:</p>
  <ol>
    <li>Pastikan integral daya sumber pada $[0, L]$ tepat nol.</li>
    <li>Integralkan dua kali untuk memperoleh $T(x) + T_{\text{ref}}$.</li>
    <li>Tentukan lokasi suhu tertinggi dan terendah dari $T'(x) = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $-Q(x)/k = \cos(\pi x/L)$, integralnya pada $[0, L]$ tepat $0$. Diperoleh $T'(x) = \frac{L}{\pi}\sin(\pi x/L) \ge 0$ dan $T(x) = -\frac{L^2}{\pi^2}\cos(\pi x/L) + T_{\text{ref}}$: dingin di $x=0$, panas di $x=L$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Selesaikan $T'' = 2x - L$, $T'(0)=T'(L)=0$ dengan suhu rata-rata $T_{\text{avg}} = 25^\circ\text{C}$.</li>
    <li>Di titik manakah suhu maksimum tercapai?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model konduksi panas tunak 1D sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peralihan ke latihan teknik struktural Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus antara daya sumber $Q(x)$ dan turunan kedua $T''(x)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita balok tertumpu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori MNB dan nilai eigen ke dalam pemodelan teknik balok lentur Euler-Bernoulli dan kolom tekuk Euler pada berbagai konfigurasi tumpuan.</p>

  <details>
  <summary><h3>A. Persamaan balok Euler-Bernoulli dan tumpuan sendi-sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan MNB orde dua untuk momen lentur dan orde empat untuk lendutan balok sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi $EI y''(x) = M(x)$ dan $EI y''''(x) = q(x)$.</li>
    <li>Tumpuan sendi-sendi: $y(0)=y(L)=0$ dan $y''(0)=y''(L)=0$.</li>
    <li>Lendutan maksimum di tengah bentang $x = L/2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Balok seragam berpanjang $L$, kekakuan lentur $EI$, dan beban merata $q_0$ dengan tumpuan sendi-sendi memenuhi $EI y'''' = q_0$, $y(0)=y(L)=0$, $y''(0)=y''(L)=0$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan balok sendi-sendi:</p>
  <ol>
    <li>Integralkan $EI y'''' = q_0$ empat kali untuk mendapatkan polinomial derajat 4.</li>
    <li>Terapkan $y''(0)=y''(L)=0$ terlebih dahulu untuk mengunci dua konstanta momen.</li>
    <li>Terapkan $y(0)=y(L)=0$ untuk mengunci dua konstanta lendutan tersisa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hasil klasik balok sendi-sendi berbeban merata $q_0$: $y(x) = \frac{q_0}{24EI}(x^4 - 2Lx^3 + L^3 x)$. Di tengah bentang $x = L/2$, lendutan maksimum adalah $|y(L/2)| = \frac{5q_0 L^4}{384 EI}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi $y''(0) = y''(L) = 0$ pada rumus di atas.</li>
    <li>Tentukan momen lentur maksimum $M_{\max} = EI y''(L/2)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi lendutan kecil linier dan balok prismatik homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan MNB syarat Dirichlet pada persamaan orde tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan syarat sendi sebagai $y'(0)=0$ alih-alih momen nol $y''(0)=0$.</p>

  </details>

  <details>
  <summary><h3>B. Balok kantilever (jepit–bebas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan empat syarat batas balok kantilever dan menghitung lendutan ujung bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung jepit ($x = 0$): $y(0) = 0, y'(0) = 0$.</li>
    <li>Ujung bebas ($x = L$): momen $y''(L) = 0$, geser $y'''(L) = 0$.</li>
    <li>Lendutan ujung maksimum $\frac{q_0 L^4}{8EI}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Balok kantilever sepanjang $L$ berbeban merata $q_0$ memenuhi $EI y'''' = q_0$ dengan syarat jepit $y(0)=y'(0)=0$ dan bebas $y''(L)=y'''(L)=0$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelesaikan balok kantilever:</p>
  <ol>
    <li>Integralkan mulai dari $y'''(L)=0$ dan $y''(L)=0$.</li>
    <li>Integralkan lagi dengan syarat awal $y'(0)=0$ dan $y(0)=0$.</li>
    <li>Evaluasi lendutan dan kemiringan di ujung bebas $x = L$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Solusi eksak: $y(x) = \frac{q_0}{24EI}(x^4 - 4Lx^3 + 6L^2 x^2)$. Di ujung bebas $x = L$, lendutan adalah $\frac{q_0 L^4}{8EI}$ — tepat $9{,}6$ kali lebih lentur dibanding balok sendi-sendi!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buktikan momen jepit di $x = 0$ bernilai $M(0) = q_0 L^2 / 2$.</li>
    <li>Hitung kemiringan ujung bebas $y'(L)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup berat sendiri berubah terhadap $x$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kombinasi syarat Dirichlet–Neumann pada mekanika.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar syarat $y''(L)=0$ ke ujung jepit $x=0$.</p>

  </details>

  <details>
  <summary><h3>C. Tekuk kolom Euler pada tumpuan sendi–sendi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan beban kritis tekuk Euler $P_{\text{cr}} = \frac{\pi^2 EI}{L^2}$ sebagai masalah eigen orde dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan momen kolom $EI y'' + P y = 0$.</li>
    <li>Parameter eigen $\lambda = P/(EI)$.</li>
    <li>Beban kritis pertama $P_1 = \pi^2 EI / L^2$ dan ragam $\sin(\pi x/L)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom ideal berujung sendi-sendi mengalami tekuk linier saat beban aksial tekan $P$ mencapai nilai eigen $P_n = \frac{n^2\pi^2 EI}{L^2}$ ($n = 1, 2, \dots$). <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menurunkan beban kritis:</p>
  <ol>
    <li>Tulis kesetimbangan momen $M(x) = -P y(x)$ sehingga $y'' + \frac{P}{EI}y = 0$.</li>
    <li>Terapkan syarat sendi $y(0)=0$ dan $y(L)=0$.</li>
    <li>Ambil nilai eigen positif terkecil $n = 1$ untuk memperoleh beban kritis praktis.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk kolom baja $EI = 2\times 10^5\,\text{N}\cdot\text{m}^2$ dan $L = 4\,\text{m}$: $P_{\text{cr}} = \frac{\pi^2 \cdot 2\times 10^5}{16} \approx 1{,}234\times 10^5\,\text{N}$ ($123{,}4\,\text{kN}$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung beban tekuk $P_{\text{cr}}$ jika panjang kolom dipendekkan menjadi $2\,\text{m}$.</li>
    <li>Tentukan beban tekuk kedua bila tengah kolom $x = L/2$ diberi penopang lateral.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kolom langsing elastis di bawah batas luluh material.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung masalah eigen Bab 9.A dan tafsir Bab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa menahan titik tengah meningkatkan beban kritis sebesar faktor $4$, bukan $2$.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh kondisi tumpuan terhadap panjang efektif kolom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan faktor panjang efektif $K$ untuk membandingkan kolom sendi-sendi, jepit-bebas, dan jepit-jepit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum $P_{\text{cr}} = \frac{\pi^2 EI}{(KL)^2}$.</li>
    <li>Faktor $K$: sendi-sendi ($1$), jepit-bebas ($2$), jepit-jepit ($0{,}5$).</li>
    <li>Hubungan dengan perbandingan spektrum Bab 10.A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang efektif $KL$ merepresentasikan jarak antar titik belok kurva tekuk, sehingga kolom jepit-bebas ($K=2$) hanya menahan $1/4$ beban kolom sendi-sendi, sedangkan jepit-jepit ($K=0{,}5$) menahan $4$ kali lipatnya. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung $P_{\text{cr}}$ berbagai tumpuan:</p>
  <ol>
    <li>Identifikasi jenis tumpuan atas dan bawah kolom.</li>
    <li>Pilih faktor $K$ yang sesuai dari masalah eigen padanannya.</li>
    <li>Substitusikan ke $P_{\text{cr}} = \pi^2 EI / (KL)^2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kolom jepit–bebas memiliki persamaan momen $EI y'' + P(y - \delta) = 0$, $y(0)=y'(0)=0$, memberi $\cos(kL) = 0 \Rightarrow k_1 = \pi/(2L)$, sehingga $P_{\text{cr}} = \frac{\pi^2 EI}{4L^2}$ ($K = 2$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Verifikasi bahwa $K = 2$ pada kolom jepit-bebas setara dengan spektrum D–N Bab 9.C.</li>
    <li>Urutkan ketiga jenis kolom dari paling lemah ke paling kuat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kolom jepit-sendi ($K \approx 0{,}699$) melibatkan persamaan transendental $\tan(kL) = kL$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara fisik perbandingan spektrum Bab 10 ke rekayasa struktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kolom jepit-bebas sama kuat dengan kolom sendi-sendi.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan dimensi satuan dan batas validitas model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konsistensi satuan pada rumus lendutan dan beban tekuk serta mengidentifikasi kapan model linier mulai gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan $[EI] = \text{N}\cdot\text{m}^2$, $[q_0] = \text{N/m}$.</li>
    <li>Cek $[P_{\text{cr}}] = \text{N}$ dan $[y] = \text{m}$.</li>
    <li>Batas kelangsingan (batas luluh vs tekuk elastis).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi memverifikasi keabsahan aljabar rumus mekanika: $\frac{q_0 L^4}{EI}$ bersatuan $\frac{(\text{N/m})\cdot\text{m}^4}{\text{N}\cdot\text{m}^2} = \text{m}$, tepat satuan lendutan. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit model balok:</p>
  <ol>
    <li>Substitusikan satuan SI dasar ke setiap rumus hasil akhir.</li>
    <li>Pastikan perbandingan lendutan terhadap panjang $|y_{\max}|/L \ll 1$.</li>
    <li>Pastikan tegangan aksial $P_{\text{cr}}/A$ tidak melebihi batas luluh bahan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada rumus beban tekuk $P_{\text{cr}} = \frac{\pi^2 EI}{L^2}$, satuan menjadi $\frac{\text{N}\cdot\text{m}^2}{\text{m}^2} = \text{N}$. Jika balok sangat pendek, $P_{\text{cr}}/A$ melampaui tegangan luluh sehingga hancur oleh tekan, bukan tekuk elastis.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Lakukan uji satuan pada rumus kemiringan ujung kantilever $\frac{q_0 L^3}{6EI}$.</li>
    <li>Apakah rumus Euler berlaku untuk balok beton sangat pendek dan gemuk? Jelaskan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori tekuk inelastis Engesser.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi balok dengan standar verifikasi fisik penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pangkat $4$ pada $L$ saat mengkonversi satuan $\text{mm}$ ke $\text{m}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir nilai eigen pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara menaksir batas atas nilai eigen pertama $\lambda_1$ tanpa menyelesaikan ODE secara eksak melalui kuosien Rayleigh, uji polinomial, dan pembandingan batas.</p>

  <details>
  <summary><h3>A. Kuosien Rayleigh dan prinsip minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menafsirkan kuosien Rayleigh $R[u]$ sebagai batas atas ketat bagi nilai eigen pertama $\lambda_1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $R[u] = \frac{\int_a^b (u')^2\,dx}{\int_a^b u^2\,dx}$ untuk Dirichlet homogen.</li>
    <li>Sifat variational $\lambda_1 = \min_{u \neq 0, u(a)=u(b)=0} R[u]$.</li>
    <li>Kesamaan $R[u] = \lambda_1$ hanya bila $u = C\phi_1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap fungsi uji tak nol $u \in C^1([a, b])$ yang memenuhi syarat batas esensial $u(a)=u(b)=0$, kuosien Rayleigh selalu memberikan batas atas: $\lambda_1 \le R[u]$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung taksiran Rayleigh:</p>
  <ol>
    <li>Pilih fungsi uji sederhana $u(x)$ yang memenuhi syarat batas esensial (Dirichlet).</li>
    <li>Hitung pembilang $N = \int_a^b (u')^2\,dx$ dan penyebut $D = \int_a^b u^2\,dx$.</li>
    <li>Hitung $R[u] = N/D$ dan laporkan sebagai batas atas $\lambda_1 \le R[u]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $-y'' = \lambda y$, $y(0)=y(1)=0$, pilih fungsi uji parabola $u(x) = x(1 - x)$. Maka $u' = 1 - 2x$, $\int_0^1 (1 - 2x)^2\,dx = 1/3$, $\int_0^1 x^2(1-x)^2\,dx = 1/30$. Jadi $R[u] = (1/3)/(1/30) = 10$, hanya $1{,}32\%$ di atas nilai eksak $\pi^2 \approx 9{,}8696$!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji fungsi segitiga simetris pada $[0, 1]$: $u(x) = x$ untuk $x \le 1/2$ dan $1 - x$ untuk $x > 1/2$.</li>
    <li>Bandingkan nilai $R[u]$ segitiga terhadap parabola ($10$) dan eksak ($\pi^2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap kelengkapan basis eigen dibahas pada Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna ketika ODE tak dapat diselesaikan dalam fungsi elementer.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil Rayleigh sebagai batas bawah alih-alih batas atas $\lambda_1$.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir $\lambda_1$ untuk koefisien berubah $q(x)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kuosien Rayleigh pada $-y'' + V(x)y = \lambda y$ di mana solusi tertutup biasanya tidak tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $R[u] = \frac{\int_a^b [(u')^2 + V(x)u^2]\,dx}{\int_a^b u^2\,dx}$.</li>
    <li>Suku energi potensial $\int_a^b V(x)u^2\,dx$.</li>
    <li>Monotonisitas terhadap potensial $V(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah $-y'' + V(x)y = \lambda y$, $y(a)=y(b)=0$, nilai eigen pertama memenuhi $\lambda_1 = \min R[u]$ dengan tambahan suku potensial $\int_a^b V(x)u^2\,dx$ pada pembilang. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir kasus koefisien berubah:</p>
  <ol>
    <li>Pastikan koefisien $-y''$ bertanda positif dan $V(x)$ masuk dengan tanda yang benar.</li>
    <li>Gunakan fungsi uji seperti $\sin(\pi x/L)$ atau $x(L-x)$.</li>
    <li>Hitung kedua integral pembilang dan bagi dengan $\int_a^b u^2\,dx$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $-y'' + xy = \lambda y$, $y(0)=y(1)=0$, gunakan $u(x) = \sin(\pi x)$. Didapat $\int_0^1 (u')^2\,dx = \pi^2/2$, $\int_0^1 u^2\,dx = 1/2$, dan $\int_0^1 x\sin^2(\pi x)\,dx = 1/4$. Sehingga $R[u] = \pi^2 + 1/2 \approx 10{,}3696 \ge \lambda_1$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung taksiran $R[u]$ untuk $-y'' + x^2 y = \lambda y$, $y(0)=y(1)=0$ memakai $u(x) = x(1-x)$.</li>
    <li>Jelaskan mengapa $\lambda_1$ dari $-y'' + xy = \lambda y$ pasti lebih besar dari $\pi^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode perturbatif orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan praktis pendekatan variasional dibanding metode analitik.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada suku potensial $V(x)$ saat memindahkan dari kiri ke kanan.</p>

  </details>

  <details>
  <summary><h3>C. Batas bawah cepat dengan teorema pembandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjepit nilai eigen eksak $\lambda_1$ di antara batas bawah $m$ dan batas atas $M$ menggunakan $V_{\min} \le V(x) \le V_{\max}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pembandingan: $V_1(x) \le V_2(x) \implies \lambda_1(V_1) \le \lambda_1(V_2)$.</li>
    <li>Penjepitan $\pi^2/L^2 + V_{\min} \le \lambda_1 \le \pi^2/L^2 + V_{\max}$.</li>
    <li>Kombinasi batas bawah pembandingan dengan batas atas Rayleigh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $V_{\min} \le V(x) \le V_{\max}$ pada $[0, L]$, maka nilai eigen pertama dari $-y'' + V(x)y = \lambda y$ terjepit pada $\frac{\pi^2}{L^2} + V_{\min} \le \lambda_1 \le \min\left(\frac{\pi^2}{L^2} + V_{\max}, R[u]\right)$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menjepit $\lambda_1$:</p>
  <ol>
    <li>Cari nilai minimum dan maksimum $V(x)$ pada $[0, L]$.</li>
    <li>Tentukan batas bawah langsung $\lambda_1 \ge \pi^2/L^2 + V_{\min}$.</li>
    <li>Pertajam batas atas menggunakan kuosien Rayleigh.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $-y'' + xy = \lambda y$, $y(0)=y(1)=0$: $0 \le x \le 1$, sehingga batas bawah $\lambda_1 \ge \pi^2 \approx 9{,}8696$ dan batas atas Rayleigh $\lambda_1 \le \pi^2 + 0{,}5 \approx 10{,}3696$. Kita tahu $\lambda_1 \in [9{,}87, 10{,}37]$ tanpa komputasi rumit!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Jepit $\lambda_1$ untuk $-y'' + (2 + \sin(\pi x))y = \lambda y$, $y(0)=y(1)=0$.</li>
    <li>Hitung lebar interval taksiran tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan batas seragam sederhana atas $V(x)$.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efektif untuk validasi hasil komputasi numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas bawah dari $V_{\min}$ sama ketatnya dengan kuosien Rayleigh.</p>

  </details>

  <details>
  <summary><h3>D. Kuosien Rayleigh pada syarat batas Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan suku energi batas $h u(L)^2$ pada pembilang kuosien Rayleigh untuk syarat batas Robin $y'(L) + hy(L) = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $R[u] = \frac{\int_0^L (u')^2\,dx + h u(L)^2}{\int_0^L u^2\,dx}$ untuk $y(0)=0, y'(L)+hy(L)=0$.</li>
    <li>Fungsi uji cukup memenuhi batas esensial $u(0) = 0$.</li>
    <li>Sifat batas alami pada $x = L$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk batas Robin $y(0)=0, y'(L)+hy(L)=0$, integrasi parsial memunculkan suku batas $+h u(L)^2$ di pembilang kuosien Rayleigh, dan fungsi uji tidak wajib memenuhi syarat turunan di $x = L$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Rayleigh Robin:</p>
  <ol>
    <li>Pilih fungsi uji sederhana yang memenuhi $u(0) = 0$ (mis. $u(x) = x$).</li>
    <li>Hitung $\int_0^L (u')^2\,dx + h u(L)^2$.</li>
    <li>Bagi dengan $\int_0^L u^2\,dx$ untuk memperoleh batas atas $\lambda_1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $L = 1, h = 1$: pilih $u(x) = x$. Maka $\int_0^1 1^2\,dx = 1$, suku batas $1\cdot 1^2 = 1$, dan $\int_0^1 x^2\,dx = 1/3$. Diperoleh $R[u] = (1 + 1)/(1/3) = 6$, di atas eksak $\lambda_1 \approx 4{,}116$. Dengan $u(x) = \sin(\frac{\pi}{2}x)$, $R = \frac{\pi^2}{4} + 2 \approx 4{,}467$ (jauh lebih tajam!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Coba fungsi uji $u(x) = 2x - x^2$ untuk $L = 1, h = 1$ dan bandingkan hasilnya.</li>
    <li>Mengapa $u(x) = 2x - x^2$ juga memenuhi $u'(1)=0$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tanda positif $h \ge 0$ (menjamin kuosien terbatas di bawah).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke akar transendental Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan suku batas $h u(L)^2$ ke dalam pembilang Rayleigh.</p>

  </details>

  <details>
  <summary><h3>E. Memperbaiki taksiran dengan metode Rayleigh-Ritz 2 parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan $R[c_1 u_1 + c_2 u_2]$ terhadap rasio $c_2/c_1$ untuk menajamkan taksiran $\lambda_1$ secara dramatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi linier dua fungsi uji $u = c_1 u_1 + c_2 u_2$.</li>
    <li>Masalah eigen matriks kecil $2 \times 2$: $A\mathbf{c} = \lambda B\mathbf{c}$.</li>
    <li>Akar terkecil sebagai taksiran tajam $\lambda_1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode Rayleigh-Ritz memperluas satu fungsi uji menjadi $u = c_1 u_1 + c_2 u_2$, mereduksi minimisasi kuosien menjadi masalah eigen matriks $2 \times 2$ $\det(A - \lambda B) = 0$. <em>Rujukan: (Timoshenko &amp; Gere, 1961).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah Rayleigh-Ritz dua parameter:</p>
  <ol>
    <li>Pilih dua fungsi uji bebas linier yang memenuhi syarat batas esensial.</li>
    <li>Bentuk matriks kekakuan $A_{ij} = \int (u_i' u_j')\,dx$ dan matriks massa $B_{ij} = \int u_i u_j\,dx$.</li>
    <li>Selesaikan $\det(A - \lambda B) = 0$ dan ambil akar terkecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $[0, 1]$ Dirichlet, pakai $u_1 = x(1-x)$ dan $u_2 = x^2(1-x)^2$. Tanpa komputasi rumit, taksiran $\lambda_1$ turun dari $10$ (1 parameter) menjadi $\approx 9{,}86975$, meleset kurang dari $0{,}002\%$ dari $\pi^2 \approx 9{,}86960$!</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Jelaskan mengapa menambah fungsi uji tidak pernah memperburuk batas atas $\lambda_1$.</li>
    <li>Tuliskan integral untuk entri $A_{11}$ dan $B_{11}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ide metode elemen hingga (FEM); tidak membahas perakitan jaring elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penaksiran spektrum sebelum kajian kasus penutup Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menganggap akar kedua dari $2 \times 2$ selalu meleset jauh dari $\lambda_2$ padahal tetap batas atas $\lambda_2$!</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus spektrum kawat bergetar</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep buku — klasifikasi syarat batas, keberadaan solusi, masalah eigen, perbandingan spektrum, dan taksiran Rayleigh — dalam kajian kasus lengkap kawat bergetar tak seragam.</p>

  <details>
  <summary><h3>A. Merumuskan MNB spasial dari kawat tegang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian ruang dari persamaan gelombang 1D untuk menghasilkan masalah eigen spasial $T_0 X'' + \lambda \rho(x) X = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan $u(x, t) = X(x)T(t)$.</li>
    <li>Relasi frekuensi sudut alami $\omega_n = \sqrt{\lambda_n}$.</li>
    <li>Peran tegangan $T_0$ dan rapat massa $\rho(x)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kawat sepanjang $L$ bertegangan seragam $T_0$ dan rapat massa $\rho(x)$, mode normal getaran harmonik $u(x, t) = X(x)\cos(\omega t)$ memenuhi MNB eigen spasial $-T_0 X'' = \omega^2 \rho(x) X$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perumusan spasial:</p>
  <ol>
    <li>Tulis persamaan gerak kawat $\rho(x) u_{tt} = T_0 u_{xx}$.</li>
    <li>Substitusi $u(x, t) = X(x)T(t)$ dan pisahkan konstanta separasi $-\lambda = -\omega^2$.</li>
    <li>Tetapkan syarat batas di $x = 0$ dan $x = L$ sesuai penjangkaran kawat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kawat seragam ($\rho = \rho_0$, $T_0$ tetap) dengan kedua ujung dijepit $X(0)=X(L)=0$: $X'' + \frac{\omega^2}{c^2}X = 0$ dengan $c = \sqrt{T_0/\rho_0}$, memberi $\omega_n = \frac{n\pi c}{L}$ dan frekuensi $f_n = \frac{n}{2L}\sqrt{\frac{T_0}{\rho_0}}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung frekuensi nada dasar $f_1$ kawat dengan $L = 0{,}5\,\text{m}$, $T_0 = 100\,\text{N}$, $\rho_0 = 0{,}01\,\text{kg/m}$.</li>
    <li>Apa yang terjadi pada $f_1$ bila tegangan $T_0$ dinaikkan empat kali lipat?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian PDE bergantung waktu lengkap (rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh teori spektrum Bab 8–10 ke konteks akustik nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara frekuensi sudut $\omega_n$ (rad/s) dan frekuensi siklus $f_n = \omega_n/(2\pi)$ (Hz).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung spektrum kawat seragam dan deret harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menafsirkan deret harmonik $f_n = n f_1$ serta pola simpul pada kawat terjepit dua ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret harmonik bulat $1, 2, 3, \dots$.</li>
    <li>Posisi simpul $x_j = jL/n$ untuk $j = 1, \dots, n-1$.</li>
    <li>Posisi perut (amplitudo maksimum).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawat seragam berujung jepit-jepit menghasilkan spektrum harmonik murni $f_n = n f_1$ karena $\lambda_n = n^2\lambda_1$ dan frekuensi sebanding dengan $\sqrt{\lambda_n}$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung pola mode kawat:</p>
  <ol>
    <li>Hitung kecepatan gelombang $c = \sqrt{T_0/\rho_0}$.</li>
    <li>Hitung $f_n = nc/(2L)$ untuk $n = 1, 2, 3, 4$.</li>
    <li>Tentukan lokasi simpul dari $\sin(n\pi x/L) = 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $f_1 = 100\,\text{Hz}$, nada atas pertama adalah $f_2 = 200\,\text{Hz}$ (1 simpul di $L/2$), kedua $f_3 = 300\,\text{Hz}$ (2 simpul di $L/3, 2L/3$), dan ketiga $f_4 = 400\,\text{Hz}$ (3 simpul di $L/4, L/2, 3L/4$).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tentukan titik simpul dan perut untuk mode ke-3 pada kawat sepanjang $L = 0{,}9\,\text{m}$.</li>
    <li>Jelaskan mengapa menyentuh lembut tengah kawat membungkam harmonik ganjil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kekakuan lentur kawat (inharmonisitas piano).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teorema jumlah simpul Bab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi $f_n$ tumbuh secara kuadratik $n^2 f_1$ alih-alih linier $n f_1$.</p>

  </details>

  <details>
  <summary><h3>C. Kawat berujung berpegas (batas Robin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan satu ujung kawat yang terikat pada pegas transversal berkekakuan $k_s$ sebagai syarat batas Robin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan gaya ujung $T_0 X'(L) + k_s X(L) = 0$.</li>
    <li>Persamaan transendental $\tan(\alpha L) = -\frac{T_0}{k_s}\alpha$.</li>
    <li>Hilangnya sifat harmonik bulat (menjadi inharmonik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ujung kawat berpegas berkekakuan $k_s$ di $x = L$ menghasilkan syarat batas Robin $X'(L) + h X(L) = 0$ dengan $h = k_s / T_0 > 0$, yang menggeser frekuensi menjauh dari kelipatan bulat. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menganalisis kawat berpegas:</p>
  <ol>
    <li>Hitung parameter tak berdimensi $hL = k_s L / T_0$.</li>
    <li>Tentukan akar-akar $u_n = \alpha_n L$ dari $\tan u = -u/(hL)$.</li>
    <li>Hitung rasio frekuensi $f_2 / f_1 = u_2 / u_1$ dan bandingkan terhadap $2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $hL = 1$: $u_1 \approx 2{,}0288$ dan $u_2 \approx 4{,}9132$, sehingga rasio $f_2/f_1 \approx 2{,}422 \neq 2$. Secara akustik, nada kawat berpegas terdengar sedikit inharmonik dibanding kawat terjepit kaku.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Tunjukkan bahwa rasio $f_2 / f_1 \to 2$ ketika pegas dibuat sangat kaku ($hL \to \infty$).</li>
    <li>Berapakah limit rasio $f_2 / f_1$ saat $hL \to 0^+$ (ujung bebas)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pegas dianggap tak bermassa dan linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Robin Bab 9.D dan Bab 10.B ke fenomena musik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio $f_2 / f_1$ tetap tepat $2$ meski satu ujung bertumpu pada pegas.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir frekuensi dasar kawat tak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kuosien Rayleigh dengan bobot rapat massa $\rho(x)$ untuk menaksir frekuensi dasar kawat berpenampang tak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $R[u] = \frac{T_0 \int_0^L (u')^2\,dx}{\int_0^L \rho(x) u^2\,dx}$.</li>
    <li>Rapat massa naik di tengah menurunkan $f_1$ secara drastis.</li>
    <li>Pembandingan terhadap kawat seragam bermassa total sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kawat tak seragam dengan ujung dijepit, kuosien Rayleigh berbobot $R[u] = \frac{T_0 \int_0^L (u')^2\,dx}{\int_0^L \rho(x)u^2\,dx}$ memberikan batas atas bagi $\omega_1^2$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menaksir frekuensi dasar:</p>
  <ol>
    <li>Gunakan fungsi uji sederhana $u(x) = \sin(\pi x/L)$.</li>
    <li>Hitung integral kekakuan $T_0\int_0^L (u')^2\,dx$ dan integral inersia $\int_0^L \rho(x)u^2\,dx$.</li>
    <li>Ambil akar kuadrat $\omega_1 \le \sqrt{R[u]}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila kawat $[0, 1]$ ($T_0 = 1$) memiliki massa jenis $\rho(x) = 1 + x$ (massa total $1{,}5$), dengan $u = \sin(\pi x)$: $\int_0^1 (u')^2\,dx = \pi^2/2$ dan $\int_0^1 (1+x)\sin^2(\pi x)\,dx = 3/4$. Jadi $\omega_1^2 \le \frac{2}{3}\pi^2 \approx 6{,}580$, memberi $f_1 \le 0{,}408\,\text{Hz}$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Hitung taksiran Rayleigh $\omega_1^2$ bila $\rho(x) = 1 + 2\sin(\pi x)$ (massa terpusat di tengah).</li>
    <li>Jelaskan mengapa massa di tengah lebih menurunkan $f_1$ daripada massa di dekat ujung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan analisis energi 1D; analisis membran 2D masuk rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode Rayleigh Bab 17 pada bobot $\rho(x)$.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat dari $R[u]$ saat melaporkan $\omega_1$ atau $f_1$.</p>

  </details>

  <details>
  <summary><h3>E. Respons gaya pemaksa luar dan bahaya resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis respons tunak kawat di bawah gaya luar harmonik $F_0\sin(\omega t)\sin(\pi x/L)$ menggunakan uji Fredholm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk MNB tak homogen $T_0 X'' + \rho_0 \omega^2 X = -F_0 g(x)$.</li>
    <li>Syarat bahaya resonansi saat $\omega = \omega_n$.</li>
    <li>Kasus terhindar dari resonansi karena ortogonalitas spasial $\langle g, \phi_n \rangle = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawat bergetar akibat gaya periodik $F(x, t) = g(x)\cos(\omega t)$ mengalami resonansi tak terbatas pada mode ke-$n$ hanya bila frekuensi $\omega = \omega_n$ sekaligus komponen spasialnya tak nol: $\int_0^L g(x)\sin(n\pi x/L)\,dx \neq 0$. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit resonansi lengkap:</p>
  <ol>
    <li>Hitung seluruh frekuensi alami $\omega_n = n\pi c / L$.</li>
    <li>Bandingkan frekuensi penggerak $\omega$ terhadap daftar $\omega_n$.</li>
    <li>Jika $\omega = \omega_k$, periksa $\int_0^L g(x)\sin(k\pi x/L)\,dx$ untuk menentukan apakah amplitudo meledak (tak ada solusi tunak) atau tetap terbatas (banyak solusi).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kawat $L = \pi, c = 1$ ($\omega_n = n$) digerakkan pada $\omega = 2$: jika $g(x) = \sin(2x)$, integral $\int_0^\pi \sin^2(2x)\,dx = \pi/2 \neq 0$ (resonansi berbahaya, tanpa solusi tunak). Jika $g(x) = \sin x$ (dipetik simetris), integral $\int_0^\pi \sin x\sin(2x)\,dx = 0$ (mode ke-2 tidak terpancing!).</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Uji apakah gaya $g(x) = \cos(x)$ pada $\omega = 2$ memicu resonansi di kawat $[0, \pi]$.</li>
    <li>Rangkum mengapa pemetikan tepat di tengah kawat meniadakan semua harmonik genap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model tanpa redaman; redaman kecil menghasilkan amplitudo puncak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5 (Fredholm), Bab 6 (kosong), Bab 7 (banyak solusi), dan Bab 8 (spektrum).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap gaya luar berfrekuensi $\omega = \omega_2$ pasti meresonansikan kawat tanpa mengecek simetri $g(x)$.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan audit lengkap dan daftar periksa produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan audit tuntas satu halaman untuk sebarang masalah nilai batas: klasifikasi, keberadaan, spektrum, dan verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam langkah baku audit MNB dari identifikasi hingga uji substitusi.</li>
    <li>Integrasi hasil analitik, batas bawah/atas, dan tafsir fisis.</li>
    <li>Kesiapan transisi ke Buku 30 (Sturm-Liouville) dan Buku 31 (Fungsi Green).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan audit MNB lengkap wajib memuat: (1) bentuk baku dan jenis syarat batas, (2) klasifikasi keberadaan ($1/0/\infty$), (3) solusi eksplisit atau taksiran spektrum, dan (4) bukti verifikasi substitusi. <em>Rujukan: (Haberman, 2013).</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa penutup buku:</p>
  <ol>
    <li>Identifikasi tipe ODE dan kelima kemungkinan syarat batas.</li>
    <li>Tulis matriks $M$ dan periksa $\det(M)$ (atau ketiga kasus $\lambda$).</li>
    <li>Lakukan uji kompatibilitas Fredholm bila singular.</li>
    <li>Tampilkan solusi akhir atau taksiran Rayleigh beserta cek satuan dan substitusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Contoh mini-audit tuntas: MNB $y'' + 4y = 8\sin x$, $y(0)=y(\pi)=0$. (1) Dirichlet homogen, ODE tak homogen. (2) Homogen padanan $\omega=2$ cocok dengan $k_2 = 2$ pada $[0, \pi]$ ($\det M = 0$). (3) Uji Fredholm: $\int_0^\pi 8\sin x\sin(2x)\,dx = 0$ (konsisten, tak hingga solusi). (4) $y_p = \frac{8}{3}\sin x$, solusi lengkap $y(x) = \frac{8}{3}\sin x + C\sin(2x)$; cek: $y''+4y = (-\frac{8}{3}+\frac{32}{3})\sin x = 8\sin x$ dan $y(0)=y(\pi)=0$.</p>
  <p><strong>Latihan mandiri:</strong></p>
  <ul>
    <li>Buat laporan audit 4 langkah lengkap untuk $y'' + 9y = 1$, $y(0)=y(\pi/3)=0$.</li>
    <li>Buat laporan audit 4 langkah lengkap untuk $-y'' = \lambda y$, $y(0)=0, y'(2)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengantar langsung ke teori Sturm-Liouville umum (Buku 30) dan fungsi Green (Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 28 secara utuh dan terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan verifikasi substitusi balik pada laporan akhir.</p>

  </details>

</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley.</li>
  <li>Coddington, E. A., &amp; Levinson, N. (1955). <em>Theory of Ordinary Differential Equations</em>. McGraw-Hill.</li>
  <li>Haberman, R. (2013). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (5th ed.). Pearson.</li>
  <li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (2nd ed.). Wiley.</li>
  <li>Timoshenko, S., &amp; Gere, J. M. (1961). <em>Theory of Elastic Stability</em> (2nd ed.). McGraw-Hill.</li>
  <li>Zill, D. G. (2018). <em>A First Course in Differential Equations with Modeling Applications</em> (11th ed.). Cengage Learning.</li>
</ul>
