<h1>Pengantar Sistem Persamaan Diferensial: Formulasi dan Model Multivariabel</h1>

<p><strong>Catatan:</strong> Batas: pengantar sistem persamaan diferensial — formulasi model, titik tetap, dan analisis kualitatif sederhana; persamaan tunggal menjadi milik Buku 35–36 dan teori sistem tingkat lanjut menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membuka cara kerja dengan sistem persamaan diferensial. Rangkaiannya meliputi notasi dan peubah keadaan, penulisan ulang orde tinggi, formulasi model terkait, penyelesaian eksak sederhana, bidang arah dan trajektori, titik keseimbangan, kestabilan menarik dan menolak, besaran konservasi, nilai karakteristik, penyelesaian sistem linear, model predasi, model SIR, model kompetisi dan kerja sama, sistem non-homogen, kesalahan umum, latihan terpadu, jembatan ke kalkulus variasi, serta studi kasus sistem interaktif.</p>

<details>
<summary><h2>Bab 1: Pengantar Sistem Persamaan Diferensial dan Notasinya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem orde satu dengan dua peubah. Sistem berpeubah banyak dan sistem orde tinggi hanya disinggung sebagai perluasan.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem persamaan diferensial sebagai beberapa persamaan yang harus dipenuhi bersama-sama, beserta notasi vektor yang dipakai sepanjang buku.</p>

  <details>
  <summary><h3>A. Mengapa satu persamaan tidak cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan suatu persoalan menuntut sistem, bukan satu persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang saling memengaruhi</li>
    <li>Dua laju sekaligus</li>
    <li>Ketergantungan dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu persoalan menuntut sistem ketika dua besaran atau lebih saling memengaruhi sehingga laju masing-masing bergantung pada nilai besaran lainnya. Satu persamaan tidak dapat memuat ketergantungan dua arah semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem persamaan diferensial biasa orde satu berpasangan memiliki bentuk $x_1'(t) = f_1(t, x_1, x_2)$ dan $x_2'(t) = f_2(t, x_1, x_2)$.</p>
<ol>
<li>Daftar seluruh besaran yang berubah terhadap waktu $t$.</li>
<li>Periksa apakah laju perubahan suatu besaran bergantung pada nilai besaran lain (kopling).</li>
<li>Jika ya, nyatakan perlunya sistem persamaan serempak alih-alih satu persamaan tunggal.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jumlah pemangsa $y(t)$ memengaruhi laju perubahan mangsa $x'(t)$ dan jumlah mangsa $x(t)$ memengaruhi $y'(t)$, sehingga diperlukan sistem dua persamaan terkait.<br/><strong>Latihan:</strong> Tentukan apakah pendinginan dua bejana berisi cairan yang saling bersentuhan secara termal memerlukan sistem persamaan diferensial.<br/><strong>Kunci:</strong> Ya, memerlukan sistem dua persamaan ($T_1'(t)$ dan $T_2'(t)$) karena laju perpindahan kalor bejana $1$ bergantung pada selisih suhu $(T_2 - T_1)$ dan sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berpersamaan banyak; dua persamaan dipakai sebagai contoh utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan tunggal Buku 35 dan Buku 36 serta membuka cara pandang sistem. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of Differential Equations</em>, istilah dan bentuk sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua persamaan terpisah padahal keduanya saling bergantung sehingga penyelesaiannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Notasi vektor dan peubah keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan sistem dalam notasi vektor dan menamai peubah keadaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor keadaan</li>
    <li>Turunan vektor</li>
    <li>Penulisan ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem ditulis ringkas dengan mengumpulkan peubahnya menjadi vektor keadaan x, sehingga sistem menjadi x' = F(x, t). Penulisan itu mempermudah pembacaan bidang fase pada bab-bab berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam notasi vektor keadaan $\mathbf{x}(t) = \begin{bmatrix} x_1(t) \\ \vdots \\ x_n(t) \end{bmatrix}$, sistem otonom/non-otonom ditulis sebagai $\mathbf{x}'(t) = \mathbf{F}(t, \mathbf{x})$.</p>
<ol>
<li>Tetapkan komponen vektor keadaan $\mathbf{x}(t)$.</li>
<li>Tuliskan vektor turunan $\mathbf{x}'(t)$ di ruas kiri.</li>
<li>Susun komponen ruas kanan ke dalam vektor fungsi $\mathbf{F}(t, \mathbf{x})$ atau perkalian matriks $A\mathbf{x}$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x_1' = x_1 + 2x_2$ dan $x_2' = 3x_1 + 2x_2$ ditulis sebagai $\mathbf{x}' = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix} \mathbf{x}$.<br/><strong>Latihan:</strong> Tuliskan sistem $x' = -y$ dan $y' = x$ dalam notasi vektor matriks $\mathbf{x}' = A\mathbf{x}$.<br/><strong>Kunci:</strong> Dengan $\mathbf{x} = \begin{bmatrix} x \\ y \end{bmatrix}$, sistemnya adalah $\mathbf{x}' = \begin{bmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{bmatrix} \mathbf{x}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi matriks secara rinci; notasi vektor sudah cukup pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan notasi bab berikutnya. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Introduction to Systems</em>, peubah keadaan dan penulisan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen vektor keadaan sehingga tanda pada sistemnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Sistem linear dan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem linear dari sistem tak linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat satu</li>
    <li>Tidak ada hasil kali peubah</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem disebut linear bila setiap peubah dan turunannya muncul berpangkat satu dan tidak ada hasil kali antarpeubah. Kehadiran hasil kali seperti xy membuat sistemnya tak linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem orde satu bersifat <em>linear</em> jika berbentuk $\mathbf{x}'(t) = A(t)\mathbf{x}(t) + \mathbf{g}(t)$, dan <em>tak linear</em> jika memuat pangkat $x_i^p$ ($p \neq 1$), hasil kali $x_i x_j$, atau fungsi transendental dari peubah keadaan.</p>
<ol>
<li>Periksa derajat setiap peubah keadaan $x_i$ pada ruas kanan.</li>
<li>Periksa ada tidaknya suku perkalian antarpeubah ($x_i x_j$) atau komposisi tak linear ($\sin x_i, e^{x_i}$).</li>
<li>Klasifikasikan sebagai sistem linear (homogen jika $\mathbf{g} = \mathbf{0}$) atau tak linear.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $x' = x + 2y$ bersifat linear homogen, sedangkan $x' = x(2 - y) = 2x - xy$ bersifat tak linear karena memuat suku perkalian $xy$.<br/><strong>Latihan:</strong> Klasifikasikan sistem $x' = xy - 1$ dan $y' = x + y$ beserta alasannya.<br/><strong>Kunci:</strong> Sistem tersebut bersifat <strong>tak linear</strong> karena persamaan pertama memuat hasil kali dua peubah keadaan $xy$ (meskipun persamaan kedua linear).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem linear berkoefisien bergantung waktu; koefisien tetap yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pembeda penting dua kelas sistem. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan sistem terkait.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem linear karena tidak memuat pangkat, padahal memuat hasil kali peubah.</p>

  </details>

  <details>
  <summary><h3>D. Solusi sistem dan tafsirannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti solusi sistem dan menafsirkannya sebagai lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan fungsi</li>
    <li>Memenuhi kedua persamaan</li>
    <li>Lintasan pada bidang fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi sistem adalah pasangan fungsi yang memenuhi kedua persamaan sekaligus. Pasangan itu dapat dibaca sebagai lintasan pada bidang yang sumbunya adalah peubah keadaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangan fungsi $\mathbf{x}(t) = (x(t), y(t))$ merupakan solusi sistem $\mathbf{x}' = \mathbf{F}(t, \mathbf{x})$ pada selang $I$ jika memenuhi seluruh persamaan sistem secara serentak untuk setiap $t \in I$.</p>
<ol>
<li>Hitung turunan $x'(t)$ dan $y'(t)$ dari pasangan fungsi kandidat.</li>
<li>Substitusikan $x(t)$ dan $y(t)$ ke ruas kanan masing-masing persamaan.</li>
<li>Verifikasi kesamaan ruas kiri dan kanan, lalu tafsirkan kurva parametrik $(x(t), y(t))$ pada bidang fase.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $x(t) = \cos t$ dan $y(t) = \sin t$ memenuhi $x' = -\sin t = -y$ dan $y' = \cos t = x$, dengan lintasan berupa lingkaran satuan pada bidang fase.<br/><strong>Latihan:</strong> Periksa apakah pasangan $x(t) = e^t$ dan $y(t) = e^t$ merupakan solusi sistem $x' = -y$ dan $y' = x$.<br/><strong>Kunci:</strong> Bukan solusi; $x'(t) = e^t$ sedangkan $-y(t) = -e^t$, sehingga $x' \neq -y$ (meskipun $y' = x$ terpenuhi).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas solusi yang hanya memenuhi satu persamaan; pemenuhan bersama yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi arti penting solusi. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa satu persamaan saja sehingga pasangan yang salah tampak benar.</p>

  </details>

  <details>
  <summary><h3>E. Masalah nilai awal pada sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun masalah nilai awal pada sistem dan menjelaskan peran syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat untuk tiap peubah</li>
    <li>Jumlah syarat</li>
    <li>Ketunggalan lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal pada sistem memerlukan satu syarat untuk setiap peubah keadaan. Syarat itu menetapkan satu titik awal sehingga lintasan yang dipilih tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masalah Nilai Awal (MNA) untuk sistem berdimensi $n$ memasangkan $\mathbf{x}' = \mathbf{F}(t, \mathbf{x})$ dengan tepat $n$ syarat awal $\mathbf{x}(t_0) = \mathbf{x}_0$.</p>
<ol>
<li>Hitung jumlah peubah keadaan $n$ pada sistem.</li>
<li>Tetapkan nilai awal $x_i(t_0)$ untuk setiap peubah keadaan pada titik waktu $t_0$ yang sama.</li>
<li>Tuliskan sistem bersama vektor syarat awal $\mathbf{x}(t_0) = \mathbf{x}_0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dua peubah dengan $x(0) = 1$ dan $y(0) = 0$ menetapkan titik awal $\mathbf{x}(0) = (1, 0)$ pada bidang fase.<br/><strong>Latihan:</strong> Susun sebuah Masalah Nilai Awal lengkap untuk sistem tiga peubah $x' = y, y' = z, z' = -x$ pada $t_0 = 0$.<br/><strong>Kunci:</strong> Sistem $x' = y,\; y' = z,\; z' = -x$ dilengkapi tepat tiga syarat awal pada $t_0 = 0$, misalnya $x(0) = 1,\; y(0) = 0,\; z(0) = -1$ (atau $\mathbf{x}(0) = (1, 0, -1)^T$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas pada sistem; syarat awal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke penulisan ulang orde tinggi Bab 2. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Introduction to Systems</em>, peubah keadaan dan penulisan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi satu syarat untuk sistem dua peubah sehingga lintasannya tidak tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Penulisan Ulang Orde Tinggi menjadi Sistem Orde Satu</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan linear dan tak linear yang dapat ditulis eksplisit terhadap turunan tertingginya.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan prosedur baku mengubah satu persamaan orde tinggi menjadi sistem orde satu melalui peubah keadaan, beserta pemindahan syarat awalnya.</p>

  <details>
  <summary><h3>A. Prosedur peubah keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur peubah keadaan pada persamaan orde dua dan tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah berturut-turut</li>
    <li>Turunan berantai</li>
    <li>Jumlah persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur peubah keadaan menetapkan peubah pertama sebagai fungsi aslinya dan peubah berikutnya sebagai turunan berturut-turut. Persamaan orde n berubah menjadi sistem n persamaan orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan orde-$n$ $y^{(n)} = F(t, y, y', \dots, y^{(n-1)})$ diubah menjadi sistem orde satu dengan peubah keadaan $x_1 = y,\; x_2 = y',\; \dots,\; x_n = y^{(n-1)}$, sehingga $x_1' = x_2,\; \dots,\; x_n' = F(t, x_1, \dots, x_n)$.</p>
<ol>
<li>Definisikan $x_1 = y$ dan $x_{k} = y^{(k-1)}$ untuk $k = 2, \dots, n$.</li>
<li>Tuliskan $n - 1$ persamaan berantai $x_1' = x_2, \dots, x_{n-1}' = x_n$.</li>
<li>Substitusikan semua peubah keadaan ke persamaan aslinya untuk menulis $x_n'$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $y'' = -y$ dengan $x_1 = y, x_2 = y'$ menjadi $x_1' = x_2$ dan $x_2' = -x_1$.<br/><strong>Latihan:</strong> Ubah persamaan $y'' + 3y' + 2y = 0$ menjadi sistem persamaan diferensial orde satu.<br/><strong>Kunci:</strong> Dengan $x_1 = y$ dan $x_2 = y'$, diperoleh sistem $x_1' = x_2$ dan $x_2' = -2x_1 - 3x_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tak eksplisit terhadap turunan tertingginya; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan jembatan sistem Buku 36 Bab 19 dan menjadi prosedur utama bab ini. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Converting to First Order Systems</em>, peubah keadaan berturut-turut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah kedua sebagai turunan kedua, sehingga turunan pertamanya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Memindahkan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan syarat awal persamaan asal ke peubah keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai awal tiap peubah</li>
    <li>Jumlah syarat</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal persamaan asal dipindahkan dengan mengevaluasi tiap peubah keadaan pada titik awalnya. Jumlah syaratnya sama dengan orde persamaan asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemindahan syarat awal dari $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$ mengikuti pemetaan $x_k(t_0) = y^{(k-1)}(t_0)$.</p>
<ol>
<li>Cocokkan setiap syarat awal $y^{(k-1)}(t_0)$ dengan peubah keadaan $x_k(t_0)$.</li>
<li>Susun ke dalam vektor awal $\mathbf{x}(t_0) = (x_1(t_0), \dots, x_n(t_0))^T$.</li>
<li>Pastikan jumlah komponen vektor sama dengan orde persamaan semula.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Syarat $y(0) = 1$ dan $y'(0) = 2$ pada persamaan orde dua menjadi $x_1(0) = 1$ dan $x_2(0) = 2$.<br/><strong>Latihan:</strong> Pindahkan syarat awal $y(3) = 6$ dan $y'(3) = -1$ ke vektor keadaan $\mathbf{x}(3)$ dengan $x_1 = y, x_2 = y'$.<br/><strong>Kunci:</strong> $x_1(3) = 6$ dan $x_2(3) = -1$, atau dalam notasi vektor $\mathbf{x}(3) = \begin{bmatrix} 6 \\ -1 \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas dua titik; syarat awal satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kelengkapan pengubahan. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of Differential Equations</em>, contoh pengubahan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan hanya syarat y tanpa syarat turunannya sehingga sistemnya kekurangan syarat.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk matriks untuk persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan sistem hasil pengubahan dalam bentuk matriks bila persamaannya linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks koefisien</li>
    <li>Suku tak homogen</li>
    <li>Orde matriks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan linear, sistem hasil pengubahan dapat ditulis x' = Ax + g(t). Matriks A memuat koefisien persamaan asal dan berorde sama dengan orde persamaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan linear $a_2 y'' + a_1 y' + a_0 y = h(t)$ ($a_2 \neq 0$) menjadi $\mathbf{x}' = \begin{bmatrix} 0 &amp; 1 \\ -a_0/a_2 &amp; -a_1/a_2 \end{bmatrix}\mathbf{x} + \begin{bmatrix} 0 \\ h(t)/a_2 \end{bmatrix}$.</p>
<ol>
<li>Nyatakan $y''$ secara eksplisit dengan membagi seluruh persamaan oleh koefisien tertinggi $a_2$.</li>
<li>Isi baris pertama matriks $A$ dengan $[0, 1]$ (dari $x_1' = x_2$) dan baris kedua dengan koefisien $x_1, x_2$.</li>
<li>Tempatkan suku bebas $h(t)/a_2$ pada komponen terakhir vektor $\mathbf{g}(t)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $2y'' - 5y' + y = 0$ memberi $y'' = -\frac{1}{2}y + \frac{5}{2}y'$, sehingga $\mathbf{x}' = \begin{bmatrix} 0 &amp; 1 \\ -1/2 &amp; 5/2 \end{bmatrix}\mathbf{x}$.<br/><strong>Latihan:</strong> Susun bentuk matriks $\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t)$ untuk $y'' + 4y = t$.<br/><strong>Kunci:</strong> Dengan $x_1 = y, x_2 = y'$, diperoleh $\mathbf{x}' = \begin{bmatrix} 0 &amp; 1 \\ -4 &amp; 0 \end{bmatrix}\mathbf{x} + \begin{bmatrix} 0 \\ t \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks berkoefisien bergantung waktu; koefisien tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan nilai karakteristik Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan bentuk sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan koefisien pada baris yang salah sehingga matriksnya bukan bentuk baku.</p>

  </details>

  <details>
  <summary><h3>D. Pengubahan persamaan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan tak linear menjadi sistem tanpa membuatnya linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien bergantung peubah</li>
    <li>Bentuk tak linear</li>
    <li>Peringatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengubahan orde tidak mengubah sifat tak linear persamaan. Sistem yang dihasilkan tetap tak linear meskipun bentuknya ordo satu, sehingga metode linear tidak langsung berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur peubah keadaan $x_1 = y, x_2 = y'$ tetap berlaku untuk persamaan tak linear $y'' = F(t, y, y')$, menghasilkan sistem tak linear $x_1' = x_2,\; x_2' = F(t, x_1, x_2)$.</p>
<ol>
<li>Ubah persamaan orde tinggi menjadi sistem orde satu dengan substitusi standar.</li>
<li>Periksa apakah suku tak linear tetap muncul pada persamaan $x_n'$.</li>
<li>Catat bahwa metode matriks linear tidak dapat langsung dipakai tanpa pelinearan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Persamaan bandul $y'' + \sin y = 0$ berubah menjadi $x_1' = x_2$ dan $x_2' = -\sin x_1$ yang tetap tak linear.<br/><strong>Latihan:</strong> Ubah persamaan tak linear $y'' = y^2$ menjadi sistem orde satu.<br/><strong>Kunci:</strong> Dengan $x_1 = y$ dan $x_2 = y'$, sistemnya adalah $x_1' = x_2$ dan $x_2' = x_1^2$ (tetap tak linear karena suku kuadrat $x_1^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan sistem tak linear secara rinci; pengubahan bentuk yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan penting. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan pengubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem orde satu selalu dapat diselesaikan dengan cara linear.</p>

  </details>

  <details>
  <summary><h3>E. Memilih peubah keadaan yang menguntungkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih peubah keadaan yang memudahkan pembacaan hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah bermakna</li>
    <li>Skala besaran</li>
    <li>Bacaan fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan peubah keadaan tidak selalu harus turunan berturut-turut. Pada model terapan, peubah yang bermakna seperti simpangan dan kecepatan lebih memudahkan pembacaan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilihan peubah keadaan $(x_1, x_2)$ tidak tunggal; transformasi linear $\mathbf{z} = P\mathbf{x}$ ($\det P \neq 0$) mempertahankan dinamika sistem sambil mempermudah interpretasi fisis.</p>
<ol>
<li>Identifikasi besaran fisis utama yang langsung terukur (misal posisi dan kecepatan, atau massa zat dan volume).</li>
<li>Pastikan himpunan peubah cukup untuk menutup laju perubahan seluruh sistem tanpa peubah luar tak terdefinisi.</li>
<li>Susun persamaan diferensial dalam peubah terpilih.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada model pegas, memilih simpangan $x$ dan kecepatan $v = x'$ menghasilkan sistem bermakna fisis $x' = v$ dan $v' = -\frac{k}{m}x - \frac{c}{m}v$.<br/><strong>Latihan:</strong> Pilih peubah keadaan yang paling bermakna untuk model dua tangki air garam yang saling terhubung.<br/><strong>Kunci:</strong> Pilih jumlah massa garam di masing-masing tangki ($Q_1(t)$ dan $Q_2(t)$ dalam kg/gram) sebagai peubah keadaan karena neraca massa langsung menghasilkan laju perubahan $Q_1'(t)$ dan $Q_2'(t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan peubah secara sistematis; pemilihan yang wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke formulasi model Bab 3. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Converting to First Order Systems</em>, peubah keadaan berturut-turut.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peubah yang tidak lengkap sehingga sistemnya tidak dapat disusun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Formulasi Sistem dari Model yang Saling Terkait</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dengan dua besaran dan laju yang sebanding. Model dengan tunda waktu dan model stokastik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menerjemahkan interaksi beberapa besaran yang berubah bersama menjadi sistem persamaan, dengan langkah yang sama seperti pemodelan satu persamaan.</p>

  <details>
  <summary><h3>A. Langkah formulasi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah formulasi sistem secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Neraca laju</li>
    <li>Penulisan hubungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi sistem dimulai dengan menetapkan besaran yang berubah, dilanjutkan neraca laju masuk dan keluar untuk masing-masing, lalu ditutup dengan menuliskan hubungan antar besaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formulasi neraca laju umum mengikuti prinsip konservasi: $\frac{dQ_i}{dt} = (\text{laju masuk}_i) - (\text{laju keluar}_i)$ untuk setiap kompartemen $i$.</p>
<ol>
<li>Tetapkan peubah keadaan $Q_i(t)$ beserta satuannya.</li>
<li>Hitung laju masuk total dan laju keluar total pada tiap kompartemen.</li>
<li>Nyatakan hubungan antar kompartemen secara matematis hingga sistem tertutup.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua tangki air garam yang saling mengalirkan cairan menuntut penulisan neraca massa garam masuk dikurangi keluar untuk masing-masing tangki.<br/><strong>Latihan:</strong> Susun langkah formulasi sistem untuk dua bejana bersuhu $T_1(t)$ dan $T_2(t)$ yang saling bersentuhan secara termal (hukum pendinginan Newton).<br/><strong>Kunci:</strong> (1) Tetapkan $T_1(t), T_2(t)$; (2) Laju kalor antar bejana sebanding $(T_2 - T_1)$; (3) Susun sistem $T_1' = k_1(T_2 - T_1)$ dan $T_2' = k_2(T_1 - T_2)$ dengan $k_1, k_2 > 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan aliran berubah bentuk; laju dianggap sebanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemodelan Buku 35 dan menjadi kerangka bab ini. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling with Systems</em>, formulasi model interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan tanpa neraca laju sehingga tanda suku masuk dan keluar tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Sistem dua tangki yang saling terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem untuk dua tangki yang saling mengalirkan zat terlarut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi keluar</li>
    <li>Laju aliran</li>
    <li>Tanda suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua tangki terhubung, laju perubahan massa di tiap tangki bergantung pada konsentrasi di tangki asal aliran. Suku yang keluar dari satu tangki masuk ke tangki lainnya dengan laju yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua tangki bervolume tetap $V_A, V_B$ dengan laju aliran $r_{AB}$ (dari A ke B) dan $r_{BA}$ (dari B ke A), neraca massa zat terlarut adalah $Q_A' = \frac{r_{BA}}{V_B}Q_B - \frac{r_{AB}}{V_A}Q_A$ dan $Q_B' = \frac{r_{AB}}{V_A}Q_A - \frac{r_{BA}}{V_B}Q_B$.</p>
<ol>
<li>Hitung konsentrasi keluar masing-masing tangki: $c_A = \frac{Q_A}{V_A}$ dan $c_B = \frac{Q_B}{V_B}$.</li>
<li>Kalikan konsentrasi keluar dengan laju aliran volume untuk mendapatkan laju aliran massa.</li>
<li>Susun $Q_A'$ dan $Q_B'$ sebagai selisih laju masuk dan keluar.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika $V_A = V_B = 100\text{ L}$, $r_{AB} = r_{BA} = 5\text{ L/jam}$, maka $Q_A' = -0,05 Q_A + 0,05 Q_B$ dan $Q_B' = 0,05 Q_A - 0,05 Q_B$.<br/><strong>Latihan:</strong> Susun sistem jika $V_A = V_B = 100\text{ L}$ konstan (dengan aliran masuk air murni $2\text{ L/jam}$ ke A dan pembuangan $2\text{ L/jam}$ dari B), $r_{AB} = 5\text{ L/jam}$, dan aliran balik $r_{BA} = 3\text{ L/jam}$.<br/><strong>Kunci:</strong> $Q_A' = -\frac{5}{100}Q_A + \frac{3}{100}Q_B = -0,05Q_A + 0,03Q_B$ dan $Q_B' = \frac{5}{100}Q_A - \frac{3+2}{100}Q_B = 0,05Q_A - 0,05Q_B$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas volume tangki yang berubah; volume dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model tangki Buku 35 dan menjadi contoh sistem pertama. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Modeling with Systems</em>, penyusunan sistem dari neraca besaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi tangki tujuan untuk suku keluar sehingga arah alirannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Interaksi dua populasi secara umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem interaksi dua populasi dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interaksi</li>
    <li>Tanda menguntungkan</li>
    <li>Tanda merugikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interaksi dua populasi, suku interaksi berbentuk hasil kali kedua populasi. Tandanya positif bila interaksi menguntungkan dan negatif bila merugikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model interaksi dua populasi umumnya berbentuk $x' = x(a_1 + b_1 x + c_1 y)$ dan $y' = y(a_2 + b_2 x + c_2 y)$, dengan tanda koefisien silang $(c_1, b_2)$ menentukan jenis interaksi: $(-, +)$ predasi, $(-, -)$ kompetisi, dan $(+, +)$ mutualisme.</p>
<ol>
<li>Tentukan laju pertumbuhan intrinsik masing-masing populasi saat sendirian.</li>
<li>Tentukan tanda suku interaksi antarpopulasi berdasarkan dampak perjumpaan $xy$.</li>
<li>Susun kedua persamaan pertumbuhan berpasangan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Interaksi pemangsa-mangsa memberi tanda negatif ($-c_1 xy$) pada mangsa $x'$ dan tanda positif ($+b_2 xy$) pada pemangsa $y'$.<br/><strong>Latihan:</strong> Susun sistem persamaan umum untuk dua spesies yang saling menguntungkan (mutualisme) dengan laju intrinsik $r_1, r_2 > 0$.<br/><strong>Kunci:</strong> $x' = x(r_1 - a_1 x + c_1 y)$ dan $y' = y(r_2 - a_2 y + c_2 x)$ dengan $c_1, c_2 > 0$ (suku interaksi positif bagi kedua spesies).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas interaksi tiga populasi; dua populasi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan model Bab 11 sampai Bab 13. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 contoh pemodelan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada kedua suku interaksi padahal interaksinya merugikan salah satu pihak.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan dimensi dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sistem hasil formulasi dari segi dimensi dan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan tiap suku</li>
    <li>Tanda wajar</li>
    <li>Kesetimbangan masuk akal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan formulasi mencakup kesesuaian satuan tiap suku, kewajaran tanda, dan kewajaran titik setimbangnya. Ketidaksesuaian satuan biasanya menandakan koefisien yang salah tempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsistensi dimensional mensyaratkan setiap suku pada ruas kanan $x_i' = \sum \text{suku}$ memiliki satuan $\frac{[x_i]}{[t]}$, dan arah tanda positif/negatif selaras dengan aliran fisis.</p>
<ol>
<li>Periksa satuan ruas kiri $[x_i]/[t]$ dan cocokkan dengan satuan setiap suku di ruas kanan.</li>
<li>Periksa tanda tiap suku (bertambah = $+$, berkurang = $-$).</li>
<li>Uji apakah titik keseimbangan berada pada domain fisis yang masuk akal (misal massa $\ge 0$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $Q_A' = -0,05 Q_A + 0,05 Q_B$, jika $Q_A$ bersatuan $\text{kg}$ dan $t$ dalam $\text{jam}$, maka koefisien $0,05 = \frac{5\text{ L/jam}}{100\text{ L}}$ bersatuan $\text{jam}^{-1}$, sehingga seluruh suku bersatuan $\text{kg/jam}$.<br/><strong>Latihan:</strong> Periksa kekonsistenan dimensi dan kekekalan total pada sistem Subbab B dengan $r_{AB}=r_{BA}=5\text{ L/jam}$ tanpa aliran luar.<br/><strong>Kunci:</strong> Satuan kedua suku adalah $(\text{jam}^{-1})(\text{kg}) = \text{kg/jam}$; selain itu $(Q_A + Q_B)' = Q_A' + Q_B' = 0$, sehingga total zat terlarut kekal sebagaimana mestinya pada sistem tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kalibrasi parameter dari data; pemeriksaan kewajaran yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan mutu formulasi. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan pemodelan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan karena semua angka ditulis tanpa satuan.</p>

  </details>

  <details>
  <summary><h3>E. Dari model ke pertanyaan yang dapat dijawab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan yang dapat dijawab oleh model sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan kualitatif</li>
    <li>Pertanyaan kuantitatif</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model sistem dapat menjawab pertanyaan kualitatif seperti kestabilan dan pertanyaan kuantitatif seperti nilai akhir. Pertanyaan yang dipilih harus berada dalam batas keberlakuan modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan tujuan analisis membagi pertanyaan model menjadi <em>kualitatif</em> (titik keseimbangan, kestabilan, koeksistensi) dan <em>kuantitatif</em> (nilai $x(t_1)$, waktu puncak, atau batas toleransi).</p>
<ol>
<li>Rumuskan pertanyaan terapan dari sistem yang dibangun.</li>
<li>Klasifikasikan pertanyaan tersebut sebagai kualitatif atau kuantitatif.</li>
<li>Cocokkan dengan alat analisis yang tersedia (bidang fase/keseimbangan vs. solusi eksak/numerik) dan catat batasan asumsi model.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pertanyaan "apakah kedua populasi dapat hidup berdampingan?" bersifat kualitatif dan dijawab melalui kestabilan titik keseimbangan positif.<br/><strong>Latihan:</strong> Rumuskan satu pertanyaan kuantitatif yang relevan untuk model dua tangki air garam pada Subbab B.<br/><strong>Kunci:</strong> "Berapa kilogram massa garam di tangki A pada $t = 10\text{ jam}$ jika mula-mula $Q_A(0) = 20\text{ kg}$ dan $Q_B(0) = 0\text{ kg}$?" (memerlukan solusi eksplisit $Q_A(t)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peramalan jangka panjang di luar batas model; pertanyaan dalam batas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke penyelesaian eksak Bab 4. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling with Systems</em>, formulasi model interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan pertanyaan yang menuntut ketelitian data melebihi model yang disusun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penyelesaian Eksak Sederhana: Substitusi dan Eliminasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem linear dua persamaan berkoefisien tetap dan sistem yang dapat direduksi menjadi satu persamaan orde dua.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan sistem kecil melalui penggantian dan penghapusan peubah, yaitu cara yang tidak menuntut nilai karakteristik.</p>

  <details>
  <summary><h3>A. Penyelesaian dengan substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua persamaan dengan substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan satu peubah</li>
    <li>Substitusi ke persamaan lain</li>
    <li>Selesaikan persamaan tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi dilakukan dengan menyatakan satu peubah dari satu persamaan, lalu memasukkannya ke persamaan lainnya. Hasil akhirnya berupa satu persamaan tunggal yang lebih mudah diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode substitusi menyelesaikan satu persamaan untuk peubah kedua, misalnya $y = g(x, x')$, lalu mensubstitusikannya ke persamaan lain untuk menghasilkan satu PDB orde lebih tinggi dalam $x(t)$.</p>
<ol>
<li>Pilih persamaan paling sederhana untuk menyatakan satu peubah (misal $y$) dalam peubah lain dan turunannya.</li>
<li>Turunkan dan substitusikan ke persamaan kedua sehingga diperoleh PDB orde dua dalam satu peubah.</li>
<li>Selesaikan PDB tersebut, lalu kembalikan ke ekspresi peubah kedua.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari $x' = y$ dan $y' = -x$, substitusi $y = x'$ ke persamaan kedua memberi $x'' = -x$, sehingga $x(t) = c_1 \cos t + c_2 \sin t$ dan $y(t) = x'(t) = -c_1 \sin t + c_2 \cos t$.<br/><strong>Latihan:</strong> Selesaikan sistem $x' = 2y$ dan $y' = 2x$ menggunakan metode substitusi.<br/><strong>Kunci:</strong> Dari $y = \frac{1}{2}x'$ diperoleh $\frac{1}{2}x'' = 2x \iff x'' - 4x = 0$, sehingga $x(t) = c_1 e^{2t} + c_2 e^{-2t}$ dan $y(t) = \frac{1}{2}x'(t) = c_1 e^{2t} - c_2 e^{-2t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan koefisien bergantung waktu; koefisien tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi cara penyelesaian pertama. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Elimination</em>, penghapusan peubah pada sistem dua persamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan hasil tanpa menurunkan kembali sehingga turunan keduanya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Penyelesaian dengan eliminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua persamaan dengan eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunkan satu persamaan</li>
    <li>Hapus peubah lain</li>
    <li>Persamaan orde dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi dilakukan dengan menurunkan satu persamaan lalu memakainya untuk menghapus peubah lainnya. Hasilnya berupa satu persamaan orde dua untuk peubah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode eliminasi menggunakan operator turunan $D = \frac{d}{dt}$ untuk mengeliminasi satu peubah: $(D - a)x - b y = 0$ dan $-c x + (D - d)y = 0$ menghasilkan $(D^2 - (a+d)D + (ad-bc))x = 0$.</p>
<ol>
<li>Turunkan salah satu persamaan terhadap $t$ dan substitusikan persamaan lainnya untuk menghapus satu peubah.</li>
<li>Selesaikan PDB orde dua berkoefisien konstan yang terbentuk melalui persamaan karakteristiknya.</li>
<li>Gunakan salah satu persamaan awal untuk menentukan peubah yang tersisa.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x + 2y$ dan $y' = 3x + 2y$ memberi $x'' - 3x' - 4x = 0$ dengan akar karakteristik $\lambda_1 = -1$ dan $\lambda_2 = 4$, sehingga $x(t) = c_1 e^{-t} + c_2 e^{4t}$.<br/><strong>Latihan:</strong> Gunakan eliminasi untuk menyelesaikan sistem $x' = y$ dan $y' = x$.<br/><strong>Kunci:</strong> Penurunan persamaan pertama memberi $x'' = y' = x \iff x'' - x = 0$, sehingga $x(t) = c_1 e^t + c_2 e^{-t}$ dan $y(t) = x'(t) = c_1 e^t - c_2 e^{-t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berpersamaan tiga; dua persamaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi cara penyelesaian kedua. Sumber: Paul's Online Math Notes, <em>Differential Equations — Solving Systems by Elimination</em>, penyelesaian lewat penghapusan peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus peubah tanpa menurunkan persamaannya sehingga orde persamaan tidak naik.</p>

  </details>

  <details>
  <summary><h3>C. Memulihkan peubah kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memulihkan peubah kedua setelah satu peubah diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan persamaan asal</li>
    <li>Konstanta bersama</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah satu peubah diperoleh, peubah kedua dipulihkan dari persamaan aslinya. Konstanta integrasi yang muncul di sini harus konsisten dengan konstanta yang sudah ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemulihan peubah kedua harus memakai persamaan diferensial asal yang belum diturunkan ulang: $y = \frac{1}{b}(x' - ax)$ ($b \neq 0$), agar jumlah konstanta sembarang tetap tepat dua.</p>
<ol>
<li>Pilih persamaan asal yang langsung menyatakan peubah kedua secara aljabar dalam $x$ dan $x'$.</li>
<li>Substitusikan solusi $x(t)$ dan turunannya $x'(t)$ ke ekspresi tersebut.</li>
<li>Pastikan tidak ada konstanta integrasi baru yang muncul.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari $x(t) = c_1 e^{-t} + c_2 e^{4t}$ dan $x' = x + 2y$, diperoleh $y = \frac{1}{2}(x' - x) = -c_1 e^{-t} + \frac{3}{2}c_2 e^{4t}$ (tetap hanya dua konstanta $c_1, c_2$).<br/><strong>Latihan:</strong> Pulihkan $y(t)$ untuk sistem $x' = x + y$ dan $y' = -2x + 4y$ jika diketahui $x(t) = c_1 e^{2t} + c_2 e^{3t}$.<br/><strong>Kunci:</strong> Dari $y = x' - x$, diperoleh $y(t) = (2c_1 e^{2t} + 3c_2 e^{3t}) - (c_1 e^{2t} + c_2 e^{3t}) = c_1 e^{2t} + 2c_2 e^{3t}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang menuntut turunan tambahan; persamaan asal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi langkah penutup. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan penyelesaian sistem sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta baru saat memulihkan peubah kedua sehingga jumlah konstanta melebihi orde sistemnya.</p>

  </details>

  <details>
  <summary><h3>D. Sistem yang mudah dipisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali sistem yang dapat diselesaikan tanpa eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terpisah</li>
    <li>Penyelesaian berurutan</li>
    <li>Substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian sistem memuat satu persamaan yang hanya bergantung pada satu peubah sehingga dapat diselesaikan lebih dahulu. Hasilnya disubstitusikan ke persamaan lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem berbentuk segitiga (<em>decoupled</em> atau semi-terpisah), seperti $x' = f(t, x)$ dan $y' = g(t, x, y)$, diselesaikan berurutan dengan mengintegralkan persamaan mandiri terlebih dahulu.</p>
<ol>
<li>Identifikasi persamaan yang hanya memuat satu peubah keadaan.</li>
<li>Selesaikan persamaan tunggal tersebut untuk memperoleh fungsi eksplisit terhadap $t$.</li>
<li>Substitusikan hasilnya ke persamaan berikutnya sebagai suku masukan dan selesaikan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = -x$ dan $y' = x - y$, selesaikan dulu $x(t) = c_1 e^{-t}$, lalu substitusikan ke $y' + y = c_1 e^{-t}$ untuk memperoleh $y(t) = (c_1 t + c_2)e^{-t}$.<br/><strong>Latihan:</strong> Selesaikan sistem terpisah sebagian $x' = 0$ dan $y' = x$ dengan $x(0) = 3$ dan $y(0) = 1$.<br/><strong>Kunci:</strong> Dari $x' = 0$ dan $x(0)=3$ didapat $x(t) = 3$; substitusi ke $y' = 3$ dengan $y(0)=1$ memberi $y(t) = 3t + 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang terpisah sebagian; satu persamaan terpisah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi jalan pintas. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan sistem kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan eliminasi pada sistem yang sebenarnya sudah terpisah sehingga langkahnya berlebihan.</p>

  </details>

  <details>
  <summary><h3>E. Batas cara substitusi dan eliminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas cara substitusi dan eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbatas pada dua persamaan</li>
    <li>Koefisien tetap</li>
    <li>Pilihan cara lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cara substitusi dan eliminasi mudah dipakai pada dua persamaan berkoefisien tetap, tetapi menjadi berbelit untuk tiga persamaan atau lebih. Untuk sistem semacam itu, pendekatan nilai karakteristik dipakai pada Bab 9 dan Bab 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi berulang pada sistem berdimensi $n \ge 3$ berpotensi menghasilkan konstanta semu dan PDB orde-$n$ yang rumit, sehingga metode matriks nilai karakteristik lebih efisien untuk $n \ge 3$.</p>
<ol>
<li>Hitung dimensi sistem $n$ serta periksa apakah koefisiennya konstan atau berubah terhadap $t$.</li>
<li>Untuk $n = 2$ koefisien konstan sederhana, substitusi/eliminasi cukup cepat; untuk $n \ge 3$, beralih ke metode matriks.</li>
<li>Untuk sistem tak linear, beralih ke analisis bidang fase atau metode numerik.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem linear tiga kompartemen lebih ringkas dan bebas konstanta semu bila diselesaikan dengan nilai karakteristik matriks $3 \times 3$ daripada eliminasi tiga tingkat.<br/><strong>Latihan:</strong> Tentukan metode penyelesaian yang paling tepat untuk sistem linear homogen koefisien konstan berdimensi $4 \times 4$ dan jelaskan alasannya.<br/><strong>Kunci:</strong> Gunakan metode nilai karakteristik dan vektor karakteristik matriks $4 \times 4$ (atau eksponensial matriks) karena eliminasi langsung memicu PDB orde $4$ serta berisiko memunculkan konstanta tambahan semu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengajarkan nilai karakteristik pada bab ini; hanya arah pemilihannya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke bidang fase Bab 5. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Elimination</em>, penghapusan peubah pada sistem dua persamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan eliminasi pada sistem besar sehingga kekeliruan aljabarnya menumpuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bidang Arah dan Trajektori Sistem Dua Peubah</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sketsa tangan dan pembacaan kualitatif. Penggambaran dengan perangkat lunak dan analisis numerik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menggambar medan arah sistem dua peubah dan membaca lintasan solusi pada bidang fase tanpa menyelesaikan persamaannya.</p>

  <details>
  <summary><h3>A. Bidang fase dan medan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti bidang fase dan medan arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu peubah keadaan</li>
    <li>Vektor laju</li>
    <li>Kemiringan lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang fase adalah bidang dengan sumbu berupa peubah keadaan. Pada setiap titik bidang itu, sistem memberi vektor laju yang menunjukkan arah gerak solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem otonom $x' = f(x, y),\; y' = g(x, y)$, medan vektor kecepatan di titik $(x, y)$ diberikan oleh $\mathbf{V}(x, y) = (f(x, y), g(x, y))$ pada bidang fase $(x, y)$.</p>
<ol>
<li>Tetapkan sumbu mendatar untuk $x$ dan sumbu tegak untuk $y$.</li>
<li>Hitung vektor laju $(x', y') = (f(x, y), g(x, y))$ pada beberapa titik wakil.</li>
<li>Gambar panah searah $\mathbf{V}(x, y)$ (atau panah satuan dengan panjang seragam agar rapi).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $x' = -y$ dan $y' = x$, di $(1, 0)$ vektornya $(0, 1)$ (ke atas) dan di $(0, 1)$ vektornya $(-1, 0)$ (ke kiri), menunjukkan putaran berlawanan arah jarum jam.<br/><strong>Latihan:</strong> Hitung vektor laju $\mathbf{V}(x, y)$ di titik $(1, 0)$, $(0, 1)$, dan $(-1, 0)$ untuk sistem $x' = y$ dan $y' = -x$.<br/><strong>Kunci:</strong> Di $(1, 0)$: $(0, -1)$ (ke bawah); di $(0, 1)$: $(1, 0)$ (ke kanan); di $(-1, 0)$: $(0, 1)$ (ke atas) — berputar searah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perangkat lunak penggambar medan; sketsa tangan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan notasi vektor Bab 1 dan menjadi dasar pembacaan. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Phase Portraits</em>, sketsa medan arah dan trajektori.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sumbu peubah sehingga arah putarannya terbalik dari seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Menggambar medan arah secara sistematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar medan arah secara sistematis pada beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi titik</li>
    <li>Kemiringan dy/dx</li>
    <li>Arah panah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan arah digambar dengan memilih kisi titik, menghitung kemiringan lintasan di tiap titik, lalu menggambar panah sesuai kemiringan itu. Kemiringan lintasan adalah y' dibagi x'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan garis singgung kurva solusi pada bidang fase ditentukan oleh $\frac{dy}{dx} = \frac{y'(t)}{x'(t)} = \frac{g(x, y)}{f(x, y)}$ ($f(x, y) \neq 0$), sedangkan garis tempat $x'=0$ atau $y'=0$ disebut isoklin nol (<em>nullcline</em>).</p>
<ol>
<li>Tentukan <em>nullcline</em> $x' = 0$ (panah vertikal) dan $y' = 0$ (panah horizontal).</li>
<li>Pilih kisi titik pada tiap kuadran dan hitung tanda $x'$ serta $y'$.</li>
<li>Gambar segmen arah dan periksa kesimetrian sistem terhadap sumbu atau titik asal.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = y$ dan $y' = -x$, sepanjang sumbu-$x$ ($y = 0$) berlaku $x' = 0$, sehingga semua panah berarah vertikal murni.<br/><strong>Latihan:</strong> Tentukan arah panah dan kemiringan $\frac{dy}{dx}$ di titik $(0, 1)$ dan $(2, 2)$ untuk sistem $x' = y$ dan $y' = -x$.<br/><strong>Kunci:</strong> Di $(0, 1)$: $x' = 1, y' = 0$ sehingga $\frac{dy}{dx} = 0$ (panah mendatar ke kanan); di $(2, 2)$: $x' = 2, y' = -2$ sehingga $\frac{dy}{dx} = -1$ (panah turun ke kanan bawah).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kisi tak seragam; kisi seragam dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan menggambar. Sumber: Paul's Online Math Notes, <em>Differential Equations — Phase Plane</em>, bidang fase dan pembacaan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kemiringan sebagai x' dibagi y' sehingga arah panahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Trajektori dan sifatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar trajektori dan menjelaskan sifat-sifatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva solusi</li>
    <li>Tidak berpotongan</li>
    <li>Arah waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trajektori adalah kurva yang dilalui satu solusi pada bidang fase. Trajektori tidak saling berpotongan, kecuali di titik keseimbangan, dan arahnya mengikuti waktu yang makin besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trajektori adalah kurva terarah $(x(t), y(t))$ yang di setiap titiknya bersinggungan dengan medan vektor $\mathbf{V}(x, y)$, dan dua trajektori berbeda pada sistem otonom halus tidak pernah berpotongan.</p>
<ol>
<li>Pilih titik awal $(x_0, y_0)$ pada bidang fase.</li>
<li>Ikuti arah panah medan secara mulus ke depan ($t > 0$) dan ke belakang ($t < 0$).</li>
<li>Beri tanda panah pada kurva untuk menunjukkan arah pertambahan waktu $t$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $x' = -y$ dan $y' = x$, trajektori dari $(1, 0)$ adalah lingkaran berjari-jari $1$ yang ditempuh berlawanan arah jarum jam.<br/><strong>Latihan:</strong> Tentukan bentuk dan arah trajektori yang dimulai dari titik $(2, 0)$ untuk sistem $x' = -y$ dan $y' = x$.<br/><strong>Kunci:</strong> Karena $(x^2 + y^2)' = 2xx' + 2yy' = 0$, trajektorinya adalah lingkaran berpusat di $(0, 0)$ dengan jari-jari $2$ ($x^2 + y^2 = 4$), bergerak berlawanan arah jarum jam dari $(2, 0)$ menuju $(0, 2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas trajektori untuk sistem tiga peubah; bidang dua peubah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti pembacaan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan kualitatif sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar trajektori yang berpotongan sehingga sistemnya tampak tidak tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Membaca perilaku jangka panjang dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku jangka panjang dari medan arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju titik</li>
    <li>Menjauhi titik</li>
    <li>Melingkar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku jangka panjang dibaca dari arah panah: trajektori dapat menuju suatu titik, menjauhi titik, atau melingkari titik tanpa mendekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perilaku asimtotik jangka panjang ($t \to \infty$) dibaca dengan menelusuri apakah trajektori mendekati titik keseimbangan, menjauh ke takhingga, atau berputar pada siklus tertutup.</p>
<ol>
<li>Telusuri aliran panah dari beberapa titik awal di berbagai kuadran.</li>
<li>Amati apakah semua lintasan di sekitar titik keseimbangan masuk, keluar, atau berputar.</li>
<li>Simpulkan kecenderungan jangka panjang sistem (menuju titik tetap, membesar tak terbatas, atau periodik).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Medan dengan panah mengarah masuk menuju $(0, 0)$ dari segala arah menandakan titik asal menarik lintasan saat $t \to \infty$.<br/><strong>Latihan:</strong> Simpulkan perilaku jangka panjang lintasan yang dimulai dari $(x_0, y_0) \neq (0, 0)$ pada sistem $x' = x$ dan $y' = y$.<br/><strong>Kunci:</strong> Karena $\mathbf{V}(x, y) = (x, y)$ selalu mengarah radial menjauhi titik asal, semua lintasan dari titik awal tak nol menjauh lurus menuju takhingga ($\|(x(t), y(t))\| \to \infty$) saat $t \to \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian kestabilan; pembacaan visual yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyiapkan klasifikasi Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan bidang fase.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan perilaku dari satu trajektori saja tanpa memeriksa beberapa titik awal.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan pembacaan visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan keterbatasan pembacaan visual medan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian sketsa</li>
    <li>Daerah yang belum digambar</li>
    <li>Perlu dukungan hitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa tangan hanya memberi gambaran kasar sehingga kesimpulan yang halus perlu didukung hitungan. Daerah yang tidak digambar juga tidak boleh disimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sketsa medan arah beresolusi terbatas tidak dapat membedakan pusat murni (<em>center</em>) dari spiral yang meluruh/tumbuh sangat lambat, maupun menentukan waktu tempuh eksak $t$.</p>
<ol>
<li>Catat daerah bidang fase yang telah dipetakan oleh sketsa.</li>
<li>Pisahkan kesimpulan kasar yang yakin (tanda arah kuadran) dari sifat halus (stabil vs. tak stabil pada spiral rapat).</li>
<li>Gunakan perhitungan analitik (nilai karakteristik/besaran konservasi) untuk memastikan sifat halusnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = -y - 0,01x$ dan $y' = x - 0,01y$ tampak seperti lingkaran tertutup pada sketsa kasar, padahal sebenarnya spiral menuju $(0, 0)$.<br/><strong>Latihan:</strong> Sebutkan dua informasi yang tidak dapat disimpulkan hanya dari sketsa medan arah tanpa perhitungan tambahan.<br/><strong>Kunci:</strong> (1) Waktu tempuh eksak $t$ atau periode persis lintasan tertutup; (2) Perbedaan antara lintasan tertutup murni (pusat) dan spiral sangat rapat (stabil atau tak stabil lemah).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat penggambaran secara kuantitatif; batas kualitatif ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, <em>Differential Equations — Phase Plane</em>, bidang fase dan pembacaan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keseluruhan bidang dari sketsa di sekitar titik asal saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Titik Keseimbangan dan Klasifikasi Kualitatifnya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah dengan koefisien tetap atau tak linear sederhana. Klasifikasi penuh melalui nilai karakteristik menjadi urusan Bab 7 dan Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini mencari titik keseimbangan sistem dua peubah dan memberi nama bentuk lintasan di sekitarnya secara kualitatif.</p>

  <details>
  <summary><h3>A. Mencari titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik keseimbangan sistem dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Sistem aljabar</li>
    <li>Titik pada bidang fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan dicari dengan menetapkan kedua turunan sama dengan nol. Hasilnya berupa sistem persamaan aljabar yang penyelesaiannya adalah titik tetap pada bidang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik keseimbangan (titik kritis) $(x^*, y^*)$ adalah solusi sistem aljabar serempak $f(x^*, y^*) = 0$ dan $g(x^*, y^*) = 0$.</p>
<ol>
<li>Tetapkan $x' = 0$ dan $y' = 0$ secara bersamaan.</li>
<li>Faktorkan atau eliminasi sistem persamaan aljabarnya untuk menemukan seluruh pasangan $(x^*, y^*)$.</li>
<li>Verifikasi setiap pasangan ke kedua persamaan dan tandai pada bidang fase.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x(2 - y)$ dan $y' = y(x - 1)$ memberi $(x=0 \text{ atau } y=2)$ dan $(y=0 \text{ atau } x=1)$, menghasilkan dua titik keseimbangan: $(0, 0)$ dan $(1, 2)$.<br/><strong>Latihan:</strong> Tentukan semua titik keseimbangan sistem $x' = x - y$ dan $y' = y - x^2$.<br/><strong>Kunci:</strong> Dari $x - y = 0 \Rightarrow y = x$; substitusi ke $y - x^2 = 0$ memberi $x - x^2 = x(1 - x) = 0$, sehingga titik keseimbangannya adalah $(0, 0)$ dan $(1, 1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan yang tak terhingga banyaknya; kasus terpisah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 dan menjadi langkah pertama klasifikasi. Sumber: Paul's Online Math Notes, <em>Differential Equations — Equilibrium Solutions</em>, titik keseimbangan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah sama dengan nol, bukan turunannya, sehingga titik yang diperoleh bukan keseimbangan.</p>

  </details>

  <details>
  <summary><h3>B. Menggolongkan bentuk sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan bentuk lintasan di sekitar titik keseimbangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul</li>
    <li>Pusat</li>
    <li>Pelana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk lintasan di sekitar titik keseimbangan digolongkan menjadi simpul, pusat, dan pelana. Simpul memusat ke satu arah, pusat melingkar, dan pelana mendekat pada satu arah tetapi menjauh pada arah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi kualitatif lokal di sekitar titik keseimbangan meliputi simpul menarik/menolak (<em>node</em>), pelana (<em>saddle</em>), spiral (<em>focus</em>), dan pusat (<em>center</em>).</p>
<ol>
<li>Amati orientasi trajektori di lingkungan kecil sekitar $(x^*, y^*)$.</li>
<li>Periksa apakah semua lintasan masuk, semua keluar, berputar, atau tercampur antara arah masuk dan keluar.</li>
<li>Berikan nama jenis titik keseimbangan yang sesuai.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x$ dan $y' = -y$ membentuk titik pelana (<em>saddle</em>) di $(0, 0)$ karena lintasan pada sumbu-$y$ masuk dan pada sumbu-$x$ keluar.<br/><strong>Latihan:</strong> Golongkan bentuk sekitar titik asal $(0, 0)$ untuk sistem $x' = -x$ dan $y' = -y$.<br/><strong>Kunci:</strong> Simpul menarik (<em>stable star node</em>) karena setiap lintasan bergerak lurus secara radial masuk menuju $(0, 0)$ saat $t \to \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan melalui nilai karakteristik; pembacaan bentuk yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penamaan kualitatif. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Critical Points</em>, pencarian dan penamaan titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut pusat untuk lintasan yang sebenarnya berbentuk spiral menuju titik.</p>

  </details>

  <details>
  <summary><h3>C. Pelinearan di sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan sistem tak linear di sekitar titik keseimbangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial</li>
    <li>Matriks Jacobi</li>
    <li>Sistem linear pendekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelinearan dilakukan dengan mengambil turunan parsial fungsi ruas kanan di titik keseimbangannya. Matriks yang diperoleh memberi sistem linear yang mendekati perilaku sistem aslinya di dekat titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelinearan sistem tak linear di sekitar $(x^*, y^*)$ memakai matriks Jacobi $J(x^*, y^*) = \begin{bmatrix} \frac{\partial f}{\partial x} &amp; \frac{\partial f}{\partial y} \\ \frac{\partial g}{\partial x} &amp; \frac{\partial g}{\partial y} \end{bmatrix}_{(x^*, y^*)}$ sehingga $\mathbf{u}' = J(x^*, y^*)\mathbf{u}$ dengan $\mathbf{u} = \mathbf{x} - \mathbf{x}^*$.</p>
<ol>
<li>Hitung keempat turunan parsial $\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial g}{\partial x}, \frac{\partial g}{\partial y}$.</li>
<li>Evaluasi seluruh entri matriks Jacobi pada titik keseimbangan $(x^*, y^*)$.</li>
<li>Tuliskan sistem linear hampiran $\mathbf{u}' = J(x^*, y^*)\mathbf{u}$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $f(x, y) = x(2 - y)$ dan $g(x, y) = y(x - 1)$, $J(x, y) = \begin{bmatrix} 2 - y &amp; -x \\ y &amp; x - 1 \end{bmatrix}$; di $(1, 2)$ diperoleh $J(1, 2) = \begin{bmatrix} 0 &amp; -1 \\ 2 &amp; 0 \end{bmatrix}$.<br/><strong>Latihan:</strong> Hitung matriks Jacobi pelinearan sistem tersebut di titik keseimbangan $(0, 0)$.<br/><strong>Kunci:</strong> $J(0, 0) = \begin{bmatrix} 2 - 0 &amp; 0 \\ 0 &amp; 0 - 1 \end{bmatrix} = \begin{bmatrix} 2 &amp; 0 \\ 0 &amp; -1 \end{bmatrix}$, yaitu sistem linear $u' = 2u,\; v' = -v$ (titik pelana).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik yang pelinearannya gagal; titik dengan matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi turunan parsial di titik asal padahal titik keseimbangannya bukan titik asal.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan titik keseimbangan pada model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan titik keseimbangan pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan populasi</li>
    <li>Kesetimbangan konsentrasi</li>
    <li>Kesetimbangan sepele</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model terapan, titik keseimbangan menyatakan keadaan yang tidak berubah terhadap waktu. Sebagian titik itu sepele, misalnya populasi nol, sedangkan yang lain bermakna bagi modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap titik keseimbangan $(x^*, y^*)$ harus ditafsirkan dalam konteks domain model (misal kepunahan total pada $(0, 0)$, koeksistensi pada $(x^*, y^*) > 0$, atau konsentrasi setimbang).</p>
<ol>
<li>Daftar seluruh titik keseimbangan yang diperoleh secara aljabar.</li>
<li>Pisahkan titik sepele/batas (nol pada satu atau kedua peubah) dari titik dalam positif.</li>
<li>Terjemahkan koordinat $(x^*, y^*)$ ke dalam arti fisis atau biologisnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada model pemangsa-mangsa, $(0, 0)$ berarti kepunahan kedua spesies, sedangkan $(1, 2)$ berarti mangsa $1$ satuan dan pemangsa $2$ satuan hidup berdampingan secara tetap.<br/><strong>Latihan:</strong> Tafsirkan titik keseimbangan $(Q_A^*, Q_B^*) = (5, 5)$ pada sistem dua tangki air garam tertutup bervolume sama ($100\text{ L}$) yang saling mengalirkan cairan.<br/><strong>Kunci:</strong> Keadaan setimbang tercapai ketika kedua tangki memiliki massa garam masing-masing $5\text{ kg}$ (konsentrasi sama $0,05\text{ kg/L}$), sehingga laju perpindahan garam antar tangki saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan titik secara rinci; tafsirannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi tafsiran model. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik keseimbangan sepele sehingga jumlah titiknya kurang.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun gambar kualitatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gambar kualitatif lengkap untuk sistem dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ditandai</li>
    <li>Arah panah</li>
    <li>Keterangan gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar kualitatif lengkap memuat semua titik keseimbangan, beberapa trajektori dengan arah panahnya, dan keterangan singkat tentang nama bentuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Potret fase kualitatif lengkap menggabungkan titik keseimbangan, <em>nullcline</em>, arah panah trajektori di tiap wilayah, serta legenda/keterangan stabilitas.</p>
<ol>
<li>Plot semua titik keseimbangan beserta jenisnya (simpul, pelana, pusat, spiral).</li>
<li>Gambar garis pemisah (<em>nullcline</em> dan separatrix bila ada) serta trajektori wakil di tiap daerah.</li>
<li>Tambahkan panah arah waktu dan keterangan singkat makna fisisnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Potret fase sistem $x' = x(2 - y),\; y' = y(x - 1)$ memuat titik pelana di $(0, 0)$ dan kurva tertutup mengelilingi pusat $(1, 2)$ pada kuadran pertama.<br/><strong>Latihan:</strong> Uraikan komponen gambar potret fase kualitatif untuk sistem $x' = y$ dan $y' = -x$.<br/><strong>Kunci:</strong> Satu titik keseimbangan tunggal di $(0, 0)$ berjenis pusat (<em>center</em>), dikelilingi keluarga lingkaran konsentris $x^2 + y^2 = C$ dengan panah berarah searah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke kestabilan Bab 7. Sumber: Paul's Online Math Notes, <em>Differential Equations — Equilibrium Solutions</em>, titik keseimbangan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar trajektori tanpa menandai arah waktunya sehingga kestabilannya tidak terbaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kestabilan Keseimbangan: Menarik, Menolak, dan Pelana</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada klasifikasi kualitatif. Perhitungan nilai karakteristik secara rinci menjadi urusan Bab 9 dan Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menilai kecenderungan solusi di sekitar titik keseimbangan dan memberi nama kestabilannya sebagai dasar membaca model.</p>

  <details>
  <summary><h3>A. Arti kestabilan pada sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti kestabilan titik keseimbangan pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan kecil</li>
    <li>Kembali atau menjauh</li>
    <li>Bukan soal besar gangguan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan disebut stabil bila solusi yang mulai dekat dengannya tetap dekat, dan stabil asimtotik bila solusi itu menuju titik tersebut. Kestabilan membahas gangguan kecil, bukan gangguan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik keseimbangan $\mathbf{x}^*$ disebut <em>stabil</em> jika lintasan dekat $\mathbf{x}^*$ tetap dekat untuk semua $t \ge 0$, dan <em>stabil asimtotik</em> jika selain stabil juga $\lim_{t \to \infty} \mathbf{x}(t) = \mathbf{x}^*$.</p>
<ol>
<li>Pilih titik awal $\mathbf{x}_0$ di dalam lingkungan kecil radius $\delta$ dari $\mathbf{x}^*$.</li>
<li>Amati apakah jarak $\|\mathbf{x}(t) - \mathbf{x}^*\|$ tetap terbatas, menuju $0$, atau membesar.</li>
<li>Klasifikasikan sebagai stabil asimtotik, stabil netral (seperti pusat), atau tak stabil.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = -x$ dan $y' = -y$ memiliki $(0, 0)$ yang stabil asimtotik karena $\|\mathbf{x}(t)\| = e^{-t}\|\mathbf{x}_0\| \to 0$ saat $t \to \infty$.<br/><strong>Latihan:</strong> Tentukan sifat kestabilan titik asal $(0, 0)$ pada sistem $x' = x$ dan $y' = y$.<br/><strong>Kunci:</strong> Tidak stabil (<em>unstable</em>), karena $\|\mathbf{x}(t)\| = e^t \|\mathbf{x}_0\|$ tumbuh tak terbatas menjauhi $(0, 0)$ untuk setiap $\mathbf{x}_0 \neq (0, 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan terhadap gangguan parameter; gangguan keadaan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan titik keseimbangan Bab 6 dan menjadi dasar istilah. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Stability of Critical Points</em>, istilah stabil, tak stabil, dan pelana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan dari satu lintasan yang kebetulan menuju titik.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan menarik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan menarik beserta bentuk lintasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju titik</li>
    <li>Simpul atau spiral</li>
    <li>Daerah tarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan menarik ditandai oleh lintasan di sekitarnya yang menuju titik itu, baik lurus menuju simpul maupun berputar menuju spiral. Daerah yang lintasannya menuju titik disebut daerah tarikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan menarik (<em>sink</em>) terjadi ketika semua nilai karakteristik matriks linearisasi memiliki bagian real negatif ($\text{Re}(\lambda_i) < 0$), berbentuk simpul stabil atau spiral stabil.</p>
<ol>
<li>Periksa apakah seluruh lintasan di lingkungan $\mathbf{x}^*$ mengarah ke dalam menuju $\mathbf{x}^*$.</li>
<li>Bedakan antara pendekatan langsung tanpa berputar (simpul) dan pendekatan berputar (spiral).</li>
<li>Tandai daerah tarikan (<em>basin of attraction</em>) di sekitar $\mathbf{x}^*$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dengan nilai karakteristik $-1 \pm 2i$ menghasilkan spiral menarik menuju titik asal.<br/><strong>Latihan:</strong> Tentukan bentuk kestabilan menarik di $(0, 0)$ untuk sistem $x' = -2x$ dan $y' = -y$.<br/><strong>Kunci:</strong> Simpul menarik (<em>stable node</em>) dengan $\lambda_1 = -2 < 0$ dan $\lambda_2 = -1 < 0$; semua lintasan $y^2 = C|x|$ menuju $(0, 0)$ tanpa berputar, menyinggung arah sumbu-$y$ yang lebih lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas daerah tarikan secara rinci; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi golongan pertama. Sumber: Paul's Online Math Notes, <em>Differential Equations — Equilibrium Solutions</em>, penamaan kestabilan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut keseimbangan menarik padahal lintasan di satu arah justru menjauh.</p>

  </details>

  <details>
  <summary><h3>C. Keseimbangan menolak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan menolak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjauhi titik</li>
    <li>Arah waktu</li>
    <li>Kebalikan keseimbangan menarik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan menolak ditandai oleh lintasan di sekitarnya yang menjauh bila waktu bertambah. Bila arah waktu dibalik, keseimbangan menolak berperilaku seperti keseimbangan menarik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan menolak (<em>source</em>) terjadi ketika semua nilai karakteristik memiliki bagian real positif ($\text{Re}(\lambda_i) > 0$), sehingga setiap gangguan kecil menjauh dari $\mathbf{x}^*$.</p>
<ol>
<li>Periksa arah panah lintasan di sekitar $\mathbf{x}^*$.</li>
<li>Pastikan tidak ada arah masuk yang tersisa menuju $\mathbf{x}^*$.</li>
<li>Golongkan sebagai simpul menolak atau spiral menolak (keduanya tidak stabil).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x,\; y' = y$ memiliki titik asal yang menolak semua lintasan radial ke luar.<br/><strong>Latihan:</strong> Tentukan sifat titik asal $(0, 0)$ untuk sistem $x' = 2x$ dan $y' = 3y$.<br/><strong>Kunci:</strong> Simpul menolak (<em>unstable node / source</em>) dengan $\lambda_1 = 2 > 0$ dan $\lambda_2 = 3 > 0$; semua lintasan menjauhi $(0, 0)$ saat $t \to \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseimbangan yang menolak pada satu arah saja; kasus pelana dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi golongan kedua. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan kestabilan kualitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keseimbangan menolak karena lintasan tampak menjauh pada gambar yang arah waktunya tidak ditandai.</p>

  </details>

  <details>
  <summary><h3>D. Keseimbangan pelana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan pelana dan menjelaskan perilaku campurannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu arah masuk</li>
    <li>Satu arah keluar</li>
    <li>Lintasan mendekat lalu menjauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada keseimbangan pelana, ada satu arah yang lintasannya menuju titik dan satu arah lain yang menjauh. Lintasan lain mendekat dahulu lalu berbelok menjauh sehingga titik itu tidak menarik maupun menolak secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik pelana (<em>saddle point</em>) muncul ketika satu nilai karakteristik positif dan satu negatif ($\lambda_1 > 0 > \lambda_2$), menghasilkan satu garis/kurva masuk dan satu garis/kurva keluar.</p>
<ol>
<li>Identifikasi arah masuk (berkaitan dengan $\lambda_2 < 0$) dan arah keluar (berkaitan dengan $\lambda_1 > 0$).</li>
<li>Gambar trajektori hiperbolik di antara kedua arah tersebut.</li>
<li>Simpulkan bahwa titik pelana selalu bersifat tidak stabil secara keseluruhan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x,\; y' = -y$ membentuk pelana dengan sumbu-$y$ sebagai arah masuk dan sumbu-$x$ sebagai arah keluar.<br/><strong>Latihan:</strong> Tentukan arah masuk, arah keluar, dan bentuk trajektori untuk sistem $x' = 2x$ dan $y' = -3y$.<br/><strong>Kunci:</strong> Arah masuk berada sepanjang sumbu-$y$ ($\lambda_2 = -3 < 0$), arah keluar sepanjang sumbu-$x$ ($\lambda_1 = 2 > 0$), dan trajektori di luar sumbu berbentuk kurva $x^3 y^2 = C$ yang melengkung mendekati sumbu-$x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelana pada sistem nonlinear yang lebih rumit; contoh linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi golongan ketiga. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan kestabilan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai pelana sebagai keseimbangan menolak karena sebagian lintasan menjauh.</p>

  </details>

  <details>
  <summary><h3>E. Membaca kestabilan pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kestabilan bagi keberlangsungan model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan bertahan</li>
    <li>Keseimbangan rapuh</li>
    <li>Keputusan tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan yang menarik menandakan keadaan yang bertahan terhadap gangguan kecil, sedangkan keseimbangan pelana menandakan keadaan rapuh. Tafsiran itu dipakai untuk menilai keberlangsungan model, bukan untuk meramalkan nilai persisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi kestabilan mengaitkan sifat menarik/menolak/pelana dengan ketahanan sistem terhadap gangguan kecil pada keadaan awal atau parameter model.</p>
<ol>
<li>Tentukan jenis kestabilan tiap titik keseimbangan bermakna pada model.</li>
<li>Terjemahkan artinya terhadap keberlanjutan populasi atau konsentrasi jangka panjang.</li>
<li>Nyatakan batas berlakunya (misalnya pelinearan hanya berlaku lokal di dekat keseimbangan).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Titik keseimbangan koeksistensi yang stabil asimtotik menjamin kedua spesies bertahan setelah gangguan kecil.<br/><strong>Latihan:</strong> Tafsirkan makna biologis jika titik keseimbangan hidup bersama $(x^*, y^*) > 0$ pada model dua spesies bersifat pelana (<em>saddle</em>).<br/><strong>Kunci:</strong> Hidup bersama bersifat rapuh (tidak stabil): hanya keadaan awal tepat pada kurva masuk menuju $(x^*, y^*)$ yang bertahan bersama, sedangkan penyimpangan sekecil apa pun mendorong lintasan menuju dominasi satu spesies.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan pengelolaan; tafsiran pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke besaran konservasi Bab 8. Sumber: Paul's Online Math Notes, <em>Differential Equations — Equilibrium Solutions</em>, penamaan kestabilan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keadaan akan bertahan hanya karena titik keseimbangannya ada, tanpa memeriksa sifatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Konservasi Besaran dalam Bidang Fase</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah yang memiliki besaran konservasi sederhana. Sistem dengan lebih dari satu besaran konservasi tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan besaran yang tetap sepanjang trajektori sebagai alat tambahan untuk membaca bidang fase tanpa menyelesaikan sistem.</p>

  <details>
  <summary><h3>A. Gagasan besaran yang tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan besaran yang tetap sepanjang trajektori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai tetap</li>
    <li>Fungsi peubah keadaan</li>
    <li>Satu besaran per lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran konservasi adalah fungsi peubah keadaan yang nilainya tetap sepanjang satu trajektori. Nilainya berbeda antar lintasan sehingga lintasan dapat dikenali dari nilai besaran itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi $H(x, y)$ merupakan besaran konservasi (integral pertama) sistem jika $H(x(t), y(t)) = C$ konstan sepanjang setiap trajektori solusi.</p>
<ol>
<li>Cari fungsi skalar $H(x, y)$ yang nilainya diduga tetap sepanjang lintasan.</li>
<li>Evaluasi $H(x, y)$ pada beberapa titik yang dilalui satu trajektori.</li>
<li>Gunakan kurva ketinggian $H(x, y) = C$ untuk memetakan bentuk lintasan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = -y,\; y' = x$, besaran $H(x, y) = x^2 + y^2$ tetap sepanjang setiap lintasan, membentuk lingkaran $x^2 + y^2 = C$.<br/><strong>Latihan:</strong> Hitung nilai $H(x, y) = x^2 + y^2$ di titik $(1, 0)$ dan $(0, 1)$, lalu jelaskan apakah keduanya dapat berada pada lintasan yang sama.<br/><strong>Kunci:</strong> $H(1, 0) = 1^2 + 0^2 = 1$ dan $H(0, 1) = 0^2 + 1^2 = 1$; nilainya sama sehingga keduanya terletak pada satu lintasan lingkaran $x^2 + y^2 = 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cara umum mencari besaran konservasi; tebakan sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 dan menjadi gagasan utama bab. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Conserved Quantities</em>, besaran tetap dan lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi peubah keadaan bernilai tetap, padahal hanya fungsi tertentu yang tetap.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa ketetapan dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketetapan suatu besaran melalui turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai</li>
    <li>Turunan nol</li>
    <li>Substitusi sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketetapan diperiksa dengan menurunkan fungsi itu terhadap waktu lalu mensubstitusikan sistemnya. Bila hasilnya nol, besarannya tetap sepanjang semua solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketetapan melalui aturan rantai menyatakan $H(x, y)$ adalah besaran konservasi jika dan hanya jika $\frac{dH}{dt} = \frac{\partial H}{\partial x}x' + \frac{\partial H}{\partial y}y' = 0$.</p>
<ol>
<li>Hitung turunan parsial $\frac{\partial H}{\partial x}$ dan $\frac{\partial H}{\partial y}$.</li>
<li>Substitusikan $x' = f(x, y)$ dan $y' = g(x, y)$ dari sistem.</li>
<li>Sederhanakan secara aljabar untuk memastikan hasilnya identik $0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $H(x, y) = x^2 + y^2$ pada $x' = -y,\; y' = x$: $\frac{dH}{dt} = 2x(-y) + 2y(x) = 0$.<br/><strong>Latihan:</strong> Periksa apakah $H(x, y) = xy$ merupakan besaran konservasi pada sistem pelana $x' = x$ dan $y' = -y$.<br/><strong>Kunci:</strong> $\frac{dH}{dt} = y x' + x y' = y(x) + x(-y) = 0$, sehingga $xy = C$ konstan dan lintasan berupa kurva hiperbola $xy = C$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan kestabilan lewat besaran konservasi; ketetapan yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi cara verifikasi. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, catatan besaran yang tetap sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan fungsi tanpa mensubstitusikan sistemnya sehingga hasilnya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan tertutup dan periodisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan besaran konservasi dengan lintasan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tertutup</li>
    <li>Solusi periodik</li>
    <li>Titik pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kurva tempat besaran konservasi bernilai tetap berupa kurva tertutup, solusinya periodik. Keadaan itu biasanya muncul di sekitar titik keseimbangan berbentuk pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurva ketinggian $H(x, y) = C$ yang tertutup dan terbatas tanpa titik keseimbangan di atasnya menjamin bahwa trajektori pada kurva tersebut bersifat periodik dengan periode $T > 0$.</p>
<ol>
<li>Sketsa himpunan level $H(x, y) = C$ di sekitar titik keseimbangan pusat.</li>
<li>Pastikan kurvanya tertutup dan tidak berhenti di titik kritis.</li>
<li>Simpulkan sifat periodisitas $x(t + T) = x(t),\; y(t + T) = y(t)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = -y,\; y' = x$, $x^2 + y^2 = C$ ($C > 0$) berupa lingkaran tertutup sehingga solusinya periodik dengan periode $T = 2\pi$.<br/><strong>Latihan:</strong> Tentukan periode solusi untuk sistem $x' = -2y$ dan $y' = 2x$.<br/><strong>Kunci:</strong> Dengan eliminasi $x'' = -2y' = -4x$, diperoleh frekuensi sudut $\omega = 2$, sehingga lintasannya tetap lingkaran $x^2 + y^2 = C$ dengan periode $T = \frac{2\pi}{2} = \pi$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian periodisitas secara formal; pembacaan kurva dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan periodisitas dari lintasan yang hanya tampak melingkar pada sketsa kasar.</p>

  </details>

  <details>
  <summary><h3>D. Besaran konservasi pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca besaran konservasi pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi mekanis</li>
    <li>Jumlah populasi</li>
    <li>Batas lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model mekanis, besaran konservasi lazimnya berupa energi. Pada model populasi tertentu, besaran lain dapat tetap sepanjang lintasan sehingga membatasi daerah yang dapat dicapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada model Lotka-Volterra $x' = x(a - by),\; y' = y(-c + dx)$, besaran konservasinya adalah $H(x, y) = dx - c\ln x + by - a\ln y = C$ ($x, y > 0$).</p>
<ol>
<li>Pisahkan variabel melalui $\frac{dy}{dx} = \frac{y(-c + dx)}{x(a - by)}$ untuk menemukan $H(x, y)$.</li>
<li>Verifikasi $\frac{dH}{dt} = 0$ sepanjang lintasan kuadran pertama.</li>
<li>Tafsirkan bahwa kurva tertutup $H(x, y) = C$ membatasi osilasi populasi agar tidak punah maupun meledak.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = x(2 - y),\; y' = y(x - 1)$, $H(x, y) = x - \ln x + y - 2\ln y$ tetap sepanjang lintasan, menghasilkan osilasi periodik di sekitar $(1, 2)$.<br/><strong>Latihan:</strong> Sebutkan besaran konservasi pada model pegas tak teredam $x' = v,\; v' = -\frac{k}{m}x$ dan tafsirkan maknanya.<br/><strong>Kunci:</strong> Energi mekanik total $E(x, v) = \frac{1}{2}mv^2 + \frac{1}{2}kx^2$ (atau $v^2 + \frac{k}{m}x^2 = C$) konstan, menghasilkan elips tertutup pada bidang fase $(x, v)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan besarannya secara panjang; bentuk sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyiapkan model Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan besaran konservasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besaran konservasi berlaku juga pada model teredam.</p>

  </details>

  <details>
  <summary><h3>E. Batas alat ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penggunaan besaran konservasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak selalu ada</li>
    <li>Sulit dicari</li>
    <li>Tidak memberi laju waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran konservasi tidak selalu ada, terutama pada sistem teredam, dan tidak selalu mudah dicari. Selain itu, besaran itu tidak memberi tahu seberapa cepat lintasan ditempuh sehingga laju waktunya tetap perlu dihitung terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem disipatif (memiliki redaman atau gesekan, seperti $\text{tr}(J) < 0$) tidak memiliki besaran konservasi tertutup tak-konstan karena energi atau fungsi Lyapunov terus menyusut menuju titik tarik.</p>
<ol>
<li>Periksa tanda $\frac{dH}{dt}$ atau divergensi medan vektor $\frac{\partial f}{\partial x} + \frac{\partial g}{\partial y}$.</li>
<li>Jika semua lintasan menuju satu titik tarik (sink), pastikan tidak ada kurva level tertutup tak-sepele.</li>
<li>Catat pula bahwa $H(x, y) = C$ hanya memberi bentuk lintasan, bukan laju waktu eksplisit $x(t)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem teredam $x' = -x - y,\; y' = x - y$ memenuhi $\frac{d}{dt}(x^2 + y^2) = -2(x^2 + y^2) < 0$, sehingga jarak ke asal menyusut menuju $0$.<br/><strong>Latihan:</strong> Tentukan apakah sistem pegas teredam $x' = v,\; v' = -x - 0,2v$ dapat memiliki lintasan periodik tertutup.<br/><strong>Kunci:</strong> Tidak dapat, karena laju energi mekanik memenuhi $\frac{d}{dt}\left(\frac{1}{2}v^2 + \frac{1}{2}x^2\right) = -0,2v^2 \le 0$ dan terus berkurang selama bergerak hingga berhenti di $(0, 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori umum sistem konservatif; batas praktis yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke nilai karakteristik Bab 9. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, catatan besaran yang tetap sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan periodisitas pada sistem teredam karena lintasannya tampak berputar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendahuluan Nilai Karakteristik untuk Sistem Linear</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap dan real. Matriks berukuran lebih besar dan matriks kompleks tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memberi algoritme kerja menghitung nilai dan vektor karakteristik matriks 2×2 sehingga sistem linear dapat diselesaikan secara sistematis.</p>

  <details>
  <summary><h3>A. Arti nilai karakteristik bagi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti nilai karakteristik bagi sistem linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tetap</li>
    <li>Faktor pengali</li>
    <li>Bentuk eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai karakteristik menyatakan faktor pengali pada arah yang tidak berubah saat matriks diterapkan, sedangkan vektor karakteristik menyatakan arah itu. Pasangan keduanya memberi solusi berbentuk eksponensial pada arah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai karakteristik $\lambda$ dan vektor karakteristik $\mathbf{v} \neq \mathbf{0}$ dari matriks $A$ memenuhi $A\mathbf{v} = \lambda\mathbf{v}$, sehingga $\mathbf{x}(t) = e^{\lambda t}\mathbf{v}$ adalah solusi garis lurus sistem $\mathbf{x}' = A\mathbf{x}$.</p>
<ol>
<li>Tulis sistem linear homogen dalam bentuk $\mathbf{x}' = A\mathbf{x}$.</li>
<li>Tafsirkan $\lambda$ sebagai laju eksponensial pertumbuhan ($\lambda > 0$) atau peluruhan ($\lambda < 0$) sepanjang arah $\mathbf{v}$.</li>
<li>Gabungkan arah-arah tetap tersebut untuk membaca dinamika sistem.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Matriks $A$ dengan $\lambda_1 = -1$ dan $\lambda_2 = 4$ meluruh sepanjang arah $\mathbf{v}_1$ dan bertumbuh sepanjang arah $\mathbf{v}_2$.<br/><strong>Latihan:</strong> Tafsirkan perilaku solusi sepanjang arah vektor karakteristik $\mathbf{v}$ jika nilai karakteristiknya $\lambda = 0$.<br/><strong>Kunci:</strong> Sepanjang garis $c\mathbf{v}$, $\mathbf{x}(t) = e^{0\cdot t}c\mathbf{v} = c\mathbf{v}$ konstan, artinya seluruh garis yang direntang oleh $\mathbf{v}$ merupakan himpunan titik keseimbangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai karakteristik berulang yang tidak diagonalisabel; kasus berbeda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk matriks Bab 2 dan menjadi gagasan utama bab. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Eigenvalues and Eigenvectors</em>, algoritme lengkap untuk matriks 2×2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai karakteristik sebagai solusi, padahal ia faktor pengali pada suatu arah.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung nilai karakteristik 2×2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai karakteristik matriks 2×2 dengan persamaan karakteristiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak dan determinan</li>
    <li>Persamaan kuadrat</li>
    <li>Rumus akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai karakteristik matriks 2×2 diperoleh dari persamaan λ² − (jejak)λ + (determinan) = 0. Akar persamaan itu dapat dihitung dengan rumus kuadrat biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk matriks $A = \begin{bmatrix} a &amp; b \\ c &amp; d \end{bmatrix}$, persamaan karakteristiknya adalah $\det(A - \lambda I) = \lambda^2 - \text{tr}(A)\lambda + \det(A) = 0$ dengan $\text{tr}(A) = a + d$ dan $\det(A) = ad - bc$.</p>
<ol>
<li>Hitung jejak $\text{tr}(A) = a + d$ dan determinan $\det(A) = ad - bc$.</li>
<li>Susun persamaan kuadrat $\lambda^2 - \text{tr}(A)\lambda + \det(A) = 0$.</li>
<li>Faktorkan atau gunakan rumus kuadrat untuk mendapatkan $\lambda_1, \lambda_2$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$, $\text{tr}(A) = 3$ dan $\det(A) = -4$, memberi $\lambda^2 - 3\lambda - 4 = 0$ dengan akar $\lambda_1 = -1, \lambda_2 = 4$.<br/><strong>Latihan:</strong> Hitung nilai karakteristik matriks $2 \times 2$ yang memiliki $\text{tr}(A) = -5$ dan $\det(A) = 6$.<br/><strong>Kunci:</strong> Persamaan karakteristiknya $\lambda^2 + 5\lambda + 6 = (\lambda + 2)(\lambda + 3) = 0$, sehingga nilai karakteristiknya adalah $\lambda_1 = -2$ dan $\lambda_2 = -3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks berukuran lebih besar; 2×2 dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi algoritme inti. Sumber: Paul's Online Math Notes, <em>Differential Equations — Review: Eigenvalues and Eigenvectors</em>, cara menghitung nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda positif pada suku jejak sehingga akarnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Mencari vektor karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari vektor karakteristik bagi setiap nilai yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi nilai</li>
    <li>Persamaan bergantung</li>
    <li>Pilihan komponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor karakteristik dicari dengan mensubstitusikan nilai karakteristik ke dalam matriks (A − λI) lalu menyelesaikan sistem yang bergantung. Satu komponen dipilih bebas dan komponen lainnya ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Vektor karakteristik $\mathbf{v} = \begin{bmatrix} v_1 \\ v_2 \end{bmatrix} \neq \mathbf{0}$ untuk $\lambda$ diperoleh dari sistem homogen $(A - \lambda I)\mathbf{v} = \mathbf{0}$.</p>
<ol>
<li>Substitusikan nilai $\lambda$ ke matriks $A - \lambda I$.</li>
<li>Tulis salah satu persamaan baris (baris kedua merupakan kelipatan baris pertama).</li>
<li>Pilih nilai tak nol sederhana untuk satu komponen lalu selesaikan komponen lainnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$ dan $\lambda = 4$, $(A - 4I)\mathbf{v} = \mathbf{0}$ memberi $-3v_1 + 2v_2 = 0$, sehingga dipilih $\mathbf{v} = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$.<br/><strong>Latihan:</strong> Cari vektor karakteristik untuk $\lambda = -1$ pada matriks $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$ yang sama.<br/><strong>Kunci:</strong> $(A - (-1)I)\mathbf{v} = \begin{bmatrix} 2 &amp; 2 \\ 3 &amp; 3 \end{bmatrix}\mathbf{v} = \mathbf{0}$ memberi $2v_1 + 2v_2 = 0 \Rightarrow v_2 = -v_1$, sehingga $\mathbf{v} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan skala vektor; vektor tak nol dipakai apa adanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pasangan yang diperlukan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan matriks sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai baris yang salah sehingga sistemnya tidak konsisten dengan nilainya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa nilai dan vektor karakteristik yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian matriks</li>
    <li>Kesebandingan</li>
    <li>Jumlah dan hasil kali akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dilakukan dengan mengalikan matriks dengan vektornya dan memastikan hasilnya sebanding dengan vektor itu. Jumlah akar harus sama dengan jejak dan hasil kalinya sama dengan determinan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validitas nilai dan vektor karakteristik diuji dengan dua pemeriksaan aljabar: $A\mathbf{v} = \lambda\mathbf{v}$ serta identitas $\lambda_1 + \lambda_2 = \text{tr}(A)$ dan $\lambda_1 \lambda_2 = \det(A)$.</p>
<ol>
<li>Kalikan matriks $A$ dengan vektor karakteristik $\mathbf{v}$ dan pastikan hasilnya tepat $\lambda\mathbf{v}$.</li>
<li>Jumlahkan $\lambda_1 + \lambda_2$ dan cocokkan dengan $\text{tr}(A) = a + d$.</li>
<li>Kalikan $\lambda_1 \lambda_2$ dan cocokkan dengan $\det(A) = ad - bc$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\lambda_1 = -1, \lambda_2 = 4$, jumlahnya $3 = \text{tr}(A)$ dan hasil kalinya $-4 = \det(A)$.<br/><strong>Latihan:</strong> Verifikasi pasangan $\lambda = -1$ dan $\mathbf{v} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ pada $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$ dengan perkalian matriks langsung.<br/><strong>Kunci:</strong> $A\mathbf{v} = \begin{bmatrix} 1(1) + 2(-1) \\ 3(1) + 2(-1) \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix} = (-1)\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \lambda\mathbf{v}$, tepat terverifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi kendali mutu. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya jumlah akar tanpa memeriksa vektornya.</p>

  </details>

  <details>
  <summary><h3>E. Tiga kemungkinan jenis akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan nilai karakteristik menjadi tiga kemungkinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Real berbeda</li>
    <li>Real berulang</li>
    <li>Kompleks konjugat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan karakteristik dapat memberi akar real berbeda, real berulang, atau kompleks konjugat. Ketiga kemungkinan itu menentukan bentuk solusi yang disusun pada Bab 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jenis akar $\lambda^2 - T\lambda + D = 0$ ($T = \text{tr}(A),\; D = \det(A)$) ditentukan oleh diskriminan $\Delta = T^2 - 4D$: $\Delta > 0$ (real berbeda), $\Delta = 0$ (real berulang), $\Delta < 0$ (kompleks konjugat).</p>
<ol>
<li>Hitung $T = \text{tr}(A)$ dan $D = \det(A)$.</li>
<li>Hitung nilai diskriminan $\Delta = T^2 - 4D$.</li>
<li>Golongkan akar berdasarkan tanda $\Delta$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika $T = 3, D = -4$, maka $\Delta = 9 - 4(-4) = 25 > 0$ sehingga akarnya real berbeda.<br/><strong>Latihan:</strong> Golongkan jenis akar karakteristik matriks dengan jejak $T = 0$ dan determinan $D = 9$, lalu tentukan nilainya.<br/><strong>Kunci:</strong> $\Delta = 0^2 - 4(9) = -36 < 0$, sehingga akarnya berupa pasangan kompleks konjugat murni imajiner $\lambda = \pm 3i$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus diskriminan nol secara panjang; penyusunan solusinya ada di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke penyelesaian sistem linear Bab 10. Sumber: Paul's Online Math Notes, <em>Differential Equations — Review: Eigenvalues and Eigenvectors</em>, cara menghitung nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap diskriminan negatif berarti tidak ada solusi real sama sekali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penyelesaian Kuantitatif Sistem Linear Homogen</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap. Sistem berukuran lebih besar dan sistem tak homogen dibahas pada Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan bentuk solusi sistem linear homogen dari pasangan nilai dan vektor karakteristiknya, untuk ketiga jenis akar.</p>

  <details>
  <summary><h3>A. Akar real berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi sistem untuk akar real berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pasangan</li>
    <li>Dua eksponensial</li>
    <li>Kombinasi linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berbeda memberi dua solusi berbentuk eksponensial pada arah vektor karakteristiknya. Solusi umumnya adalah kombinasi linear keduanya dengan dua konstanta bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua nilai karakteristik real berbeda $\lambda_1 \neq \lambda_2$ dengan vektor karakteristik $\mathbf{v}_1, \mathbf{v}_2$, solusi umumnya adalah $\mathbf{x}(t) = c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2$.</p>
<ol>
<li>Hitung nilai karakteristik $\lambda_1, \lambda_2$ dari $\det(A - \lambda I) = 0$.</li>
<li>Cari vektor karakteristik $\mathbf{v}_1$ dan $\mathbf{v}_2$ yang bersesuaian.</li>
<li>Kombinasikan secara linear $c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$ ($\lambda_1 = -1, \mathbf{v}_1 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$; $\lambda_2 = 4, \mathbf{v}_2 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$), solusi umumnya $\mathbf{x}(t) = c_1 e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix} + c_2 e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix}$.<br/><strong>Latihan:</strong> Susun solusi umum untuk matriks yang memiliki $\lambda_1 = -2, \mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ dan $\lambda_2 = -3, \mathbf{v}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$.<br/><strong>Kunci:</strong> $\mathbf{x}(t) = c_1 e^{-2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2 e^{-3t}\begin{bmatrix} 1 \\ -2 \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan vektor berskala khusus; vektor sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan nilai karakteristik Bab 9 dan menjadi kasus pertama. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Linear Systems</em>, solusi untuk akar real, berulang, dan kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan vektor karakteristik dengan eksponensial yang salah nilainya.</p>

  </details>

  <details>
  <summary><h3>B. Akar kompleks konjugat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi sistem untuk akar kompleks konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian real dan imajiner</li>
    <li>Kosinus dan sinus</li>
    <li>Arah berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kompleks memberi solusi yang memuat kosinus dan sinus dikalikan eksponensial bagian realnya. Arah putarannya ditentukan oleh tanda bagian imajinernya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pasangan kompleks konjugat $\lambda = \alpha \pm i\beta$ dengan vektor karakteristik $\mathbf{v} = \mathbf{a} + i\mathbf{b}$, dua solusi real bebas linear berasal dari $\text{Re}(e^{(\alpha + i\beta)t}(\mathbf{a} + i\mathbf{b}))$ dan $\text{Im}(\cdot)$: $e^{\alpha t}(\mathbf{a}\cos\beta t - \mathbf{b}\sin\beta t)$ dan $e^{\alpha t}(\mathbf{a}\sin\beta t + \mathbf{b}\cos\beta t)$.</p>
<ol>
<li>Hitung satu nilai karakteristik kompleks $\lambda = \alpha + i\beta$ dan vektor kompleksnya $\mathbf{v} = \mathbf{a} + i\mathbf{b}$.</li>
<li>Kalikan $e^{\alpha t}(\cos\beta t + i\sin\beta t)(\mathbf{a} + i\mathbf{b})$.</li>
<li>Ambil bagian real dan bagian imajiner sebagai dua solusi real pembangun solusi umum.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{bmatrix}$ ($\lambda = i, \mathbf{v} = \begin{bmatrix} 1 \\ -i \end{bmatrix}$), bagian real-imajiner memberi $\mathbf{x}(t) = c_1\begin{bmatrix} \cos t \\ \sin t \end{bmatrix} + c_2\begin{bmatrix} \sin t \\ -\cos t \end{bmatrix}$.<br/><strong>Latihan:</strong> Tuliskan bentuk komponen fungsi waktu (tanpa menghitung vektor spesifiknya) untuk solusi dengan $\lambda = -1 \pm 2i$.<br/><strong>Kunci:</strong> Dengan $\alpha = -1$ dan $\beta = 2$, solusi real memuat faktor peluruhan $e^{-t}$ dikalikan kombinasi $\cos(2t)$ dan $\sin(2t)$: $\mathbf{x}(t) = e^{-t}\left[c_1(\mathbf{a}\cos 2t - \mathbf{b}\sin 2t) + c_2(\mathbf{a}\sin 2t + \mathbf{b}\cos 2t)\right]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan bentuk kosinus-sinus secara panjang; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar kompleks Buku 36 Bab 3. Sumber: Paul's Online Math Notes, <em>Differential Equations — Solutions to Systems</em>, penyusunan solusi dari pasangan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian real akar sehingga solusinya tidak meluruh.</p>

  </details>

  <details>
  <summary><h3>C. Akar real berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar real berulang pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekurangan vektor</li>
    <li>Faktor t</li>
    <li>Vektor tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berulang dapat memberi hanya satu vektor karakteristik bebas. Dalam keadaan itu solusi kedua memuat faktor t bersama vektor tambahan yang diselesaikan dari sistem terkait.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika akar kembar $\lambda_1 = \lambda_2 = \lambda$ hanya memiliki satu vektor karakteristik bebas $\mathbf{v}$ (defektif), solusi kedua berbentuk $\mathbf{x}_2(t) = e^{\lambda t}(t\mathbf{v} + \mathbf{w})$, dengan vektor tergeneralisasi $\mathbf{w}$ memenuhi $(A - \lambda I)\mathbf{w} = \mathbf{v}$.</p>
<ol>
<li>Cari solusi pertama $\mathbf{x}_1(t) = e^{\lambda t}\mathbf{v}$ dari $(A - \lambda I)\mathbf{v} = \mathbf{0}$.</li>
<li>Periksa apakah dimensi ruang nol $A - \lambda I$ bernilai $1$ atau $2$ ($A = \lambda I$).</li>
<li>Jika $1$, selesaikan $(A - \lambda I)\mathbf{w} = \mathbf{v}$ lalu susun $\mathbf{x}(t) = c_1 e^{\lambda t}\mathbf{v} + c_2 e^{\lambda t}(t\mathbf{v} + \mathbf{w})$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} -1 &amp; 1 \\ 0 &amp; -1 \end{bmatrix}$ ($\lambda = -1$), $\mathbf{v} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ dan $(A + I)\mathbf{w} = \mathbf{v}$ memberi $\mathbf{w} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, sehingga $\mathbf{x}(t) = c_1 e^{-t}\begin{bmatrix} 1 \\ 0 \end{bmatrix} + c_2 e^{-t}\begin{bmatrix} t \\ 1 \end{bmatrix}$.<br/><strong>Latihan:</strong> Periksa jumlah vektor karakteristik bebas dan tentukan solusi umum untuk $A = \begin{bmatrix} 2 &amp; 0 \\ 0 &amp; 2 \end{bmatrix}$ ($\lambda = 2$ berulang).<br/><strong>Kunci:</strong> Karena $A - 2I = \begin{bmatrix} 0 &amp; 0 \\ 0 &amp; 0 \end{bmatrix}$ (matriks nol), setiap vektor tak nol adalah vektor karakteristik sehingga terdapat $2$ vektor bebas $\mathbf{e}_1, \mathbf{e}_2$; solusi umumnya $\mathbf{x}(t) = c_1 e^{2t}\begin{bmatrix} 1 \\ 0 \end{bmatrix} + c_2 e^{2t}\begin{bmatrix} 0 \\ 1 \end{bmatrix}$ (tidak perlu faktor $t$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk kanonik Jordan secara rinci; kasus dua dimensi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar berulang Buku 36 Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan bentuk solusi sistem linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan vektor yang sama dengan faktor t tanpa mencari vektor tambahannya.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat</li>
    <li>Sistem linear konstanta</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal pada sistem dua peubah memberi dua persamaan linear untuk konstantanya. Penyelesaian kedua persamaan itu menentukan satu lintasan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan syarat awal $\mathbf{x}(t_0) = \mathbf{x}_0$ pada solusi umum $\mathbf{x}(t) = c_1 \mathbf{x}_1(t) + c_2 \mathbf{x}_2(t)$ membentuk sistem aljabar linear $2 \times 2$ bagi $(c_1, c_2)$: $[\mathbf{x}_1(t_0) \mid \mathbf{x}_2(t_0)]\begin{bmatrix} c_1 \\ c_2 \end{bmatrix} = \mathbf{x}_0$.</p>
<ol>
<li>Substitusikan $t = t_0$ ke solusi umum $\mathbf{x}(t)$.</li>
<li>Samakan dengan vektor syarat awal $\mathbf{x}_0$ untuk membentuk dua persamaan dalam $c_1, c_2$.</li>
<li>Selesaikan $c_1, c_2$ lalu masukkan kembali ke $\mathbf{x}(t)$ dan uji $\mathbf{x}(t_0) = \mathbf{x}_0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $\mathbf{x}(t) = c_1\begin{bmatrix} \cos t \\ \sin t \end{bmatrix} + c_2\begin{bmatrix} \sin t \\ -\cos t \end{bmatrix}$ dengan $\mathbf{x}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, diperoleh $c_1 = 1, c_2 = 0 \Rightarrow \mathbf{x}(t) = \begin{bmatrix} \cos t \\ \sin t \end{bmatrix}$.<br/><strong>Latihan:</strong> Terapkan syarat awal $x(0) = 0$ dan $y(0) = 2$ pada solusi umum yang sama.<br/><strong>Kunci:</strong> Di $t = 0$: $\begin{bmatrix} c_1 \\ -c_2 \end{bmatrix} = \begin{bmatrix} 0 \\ 2 \end{bmatrix} \Rightarrow c_1 = 0, c_2 = -2$, sehingga solusi khususnya $\mathbf{x}(t) = \begin{bmatrix} -2\sin t \\ 2\cos t \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang saling bertentangan; syarat bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi penutup perhitungan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan solusi sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan hasil dengan bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan solusi kuantitatif dengan pembacaan bidang fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis akar dan bentuk lintasan</li>
    <li>Arah putar</li>
    <li>Pemeriksaan silang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kuantitatif harus cocok dengan pembacaan bidang fase: akar real memberi lintasan tanpa putaran, akar kompleks memberi putaran, dan tanda bagian real menentukan arah menuju atau menjauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi silang analitik-geometris mencocokkan tanda $\lambda$ (atau $\text{Re}(\lambda)$) dengan arah lintasan pada bidang fase serta memeriksa arah putar di satu titik uji (misal $(1, 0)$).</p>
<ol>
<li>Prediksi jenis potret fase dari jenis akar $\lambda$ (pelana, simpul, pusat, atau spiral).</li>
<li>Hitung vektor laju $A\mathbf{x}$ di titik $(1, 0)$ untuk memastikan arah putar (searah vs. berlawanan jarum jam).</li>
<li>Bandingkan dengan kurva solusi eksak $\mathbf{x}(t)$ dan perbaiki jika ada ketidakcocokan tanda.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Akar $\lambda = -1 \pm 2i$ ($\text{Re}(\lambda) = -1 < 0$) wajib menghasilkan spiral masuk menuju $(0, 0)$, bukan lingkaran tertutup.<br/><strong>Latihan:</strong> Untuk $\mathbf{x}' = \begin{bmatrix} -1 &amp; -2 \\ 2 &amp; -1 \end{bmatrix}\mathbf{x}$ ($\lambda = -1 \pm 2i$), tentukan arah putar spiralnya dengan menguji titik $(1, 0)$.<br/><strong>Kunci:</strong> Di $(1, 0)$, $\mathbf{x}' = \begin{bmatrix} -1 \\ 2 \end{bmatrix}$, komponen $y' = +2 > 0$ mengarah ke atas, sehingga spiral meluruh ke $(0, 0)$ sambil berputar <strong>berlawanan arah jarum jam</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan dengan data pengamatan; pencocokan dua cara analisis yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke model predasi Bab 11. Sumber: Paul's Online Math Notes, <em>Differential Equations — Solutions to Systems</em>, penyusunan solusi dari pasangan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang tidak cocok dengan bidang fase karena perhitungannya tampak rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model Predasi: Lotka-Volterra</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dua spesies tanpa batas daya dukung dan tanpa pemanenan. Model dengan pemanenan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memformulasikan interaksi pemangsa-mangsa dengan suku interaksi berbentuk hasil kali, lalu membaca titik keseimbangan dan periodisitas solusinya.</p>

  <details>
  <summary><h3>A. Menyusun model Lotka-Volterra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model Lotka-Volterra dari asumsi interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan mangsa</li>
    <li>Kematian pemangsa</li>
    <li>Suku interaksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model disusun dengan asumsi mangsa tumbuh sebanding jumlahnya dan berkurang karena interaksi, sedangkan pemangsa berkurang sebanding jumlahnya dan bertambah karena interaksi. Bentuk bakunya x' = x(a − by) dan y' = y(cx − d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model predator-mangsa Lotka-Volterra klasik berbentuk $\frac{dx}{dt} = x(\alpha - \beta y)$ dan $\frac{dy}{dt} = y(\delta x - \gamma)$ dengan $\alpha, \beta, \delta, \gamma > 0$ ($x$: mangsa, $y$: pemangsa).</p>
<ol>
<li>Tetapkan laju pertumbuhan mangsa tanpa pemangsa ($\alpha > 0$) dan laju pengurangan akibat predasi ($-\beta xy$).</li>
<li>Tetapkan laju kematian alami pemangsa ($-\gamma y$) dan perolehan reproduksi dari mangsa ($+\delta xy$).</li>
<li>Susun sistem pasangan dan nyatakan syarat $x(t), y(t) \ge 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $x' = x(2 - y)$ dan $y' = y(x - 1)$ memodelkan mangsa ber-laju tumbuh $\alpha = 2$ dan pemangsa ber-ambang mangsa $\gamma/\delta = 1$.<br/><strong>Latihan:</strong> Susun model Lotka-Volterra dengan $\alpha = 3, \beta = 1, \gamma = 2, \delta = 1$.<br/><strong>Kunci:</strong> $x' = x(3 - y)$ dan $y' = y(x - 2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas daya dukung; pertumbuhan dianggap tak terbatas tanpa pemangsa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model utama bab. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Predator-Prey</em>, model Lotka-Volterra dan titik keseimbangannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada suku interaksi mangsa sehingga pemangsaan justru menambah mangsa.</p>

  </details>

  <details>
  <summary><h3>B. Titik keseimbangan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan model Lotka-Volterra.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sepele</li>
    <li>Titik hidup bersama</li>
    <li>Bentuk titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model ini memiliki dua titik keseimbangan: titik sepele dengan kedua populasi nol dan titik hidup bersama dengan kedua populasi positif. Titik hidup bersama ditentukan oleh nisbah laju pada modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik keseimbangan Lotka-Volterra diperoleh dari $x(\alpha - \beta y) = 0$ dan $y(\delta x - \gamma) = 0$, menghasilkan dua titik: $(0, 0)$ (kepunahan) dan $\left(\frac{\gamma}{\delta}, \frac{\alpha}{\beta}\right)$ (koeksistensi).</p>
<ol>
<li>Tetapkan $x' = 0$ dan $y' = 0$.</li>
<li>Uji cabang $x = 0$ (memberi $(0, 0)$) dan cabang $y = \frac{\alpha}{\beta}$ bersama $x = \frac{\gamma}{\delta}$.</li>
<li>Verifikasi bahwa kedua koordinat titik koeksistensi bernilai positif.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Model $x' = x(2 - y),\; y' = y(x - 1)$ memiliki titik keseimbangan $(0, 0)$ dan $(1, 2)$.<br/><strong>Latihan:</strong> Tentukan semua titik keseimbangan model Lotka-Volterra pada Latihan Subbab A: $x' = x(3 - y)$ dan $y' = y(x - 2)$.<br/><strong>Kunci:</strong> Jika $x = 0$, maka $-2y = 0 \Rightarrow y = 0$ memberi $(0, 0)$. Jika $x \neq 0$ dan $y \neq 0$, maka $3 - y = 0 \Rightarrow y = 3$ dan $x - 2 = 0 \Rightarrow x = 2$, memberi titik koeksistensi $(2, 3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan di luar kuadran positif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, contoh model pemangsa-mangsa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik sepele sehingga gambarnya hanya memuat satu titik.</p>

  </details>

  <details>
  <summary><h3>C. Pelinearan di titik hidup bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan model di titik hidup bersamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Nilai karakteristik imajiner</li>
    <li>Pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelinearan di titik hidup bersama memberi matriks dengan entri yang saling meniadakan sehingga nilai karakteristiknya imajiner murni. Keadaan itu menandakan bentuk pusat pada pendekatan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks Jacobi Lotka-Volterra di titik koeksistensi $(x^*, y^*) = \left(\frac{\gamma}{\delta}, \frac{\alpha}{\beta}\right)$ adalah $J(x^*, y^*) = \begin{bmatrix} 0 &amp; -\beta x^* \\ \delta y^* &amp; 0 \end{bmatrix}$, dengan nilai karakteristik murni imajiner $\lambda = \pm i\sqrt{\alpha\gamma}$.</p>
<ol>
<li>Hitung matriks Jacobi umum $J(x, y) = \begin{bmatrix} \alpha - \beta y &amp; -\beta x \\ \delta y &amp; \delta x - \gamma \end{bmatrix}$.</li>
<li>Substitusikan $(x^*, y^*)$ sehingga elemen diagonal utama menjadi $0$.</li>
<li>Hitung nilai karakteristik dari $\lambda^2 + \alpha\gamma = 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di $(1, 2)$ untuk $x' = x(2 - y),\; y' = y(x - 1)$, $J(1, 2) = \begin{bmatrix} 0 &amp; -1 \\ 2 &amp; 0 \end{bmatrix}$ memiliki $\lambda = \pm i\sqrt{2}$ (pusat lokal).<br/><strong>Latihan:</strong> Hitung matriks Jacobi pelinearan dan nilai karakteristiknya di titik sepele $(0, 0)$ untuk model $x' = x(2 - y),\; y' = y(x - 1)$.<br/><strong>Kunci:</strong> $J(0, 0) = \begin{bmatrix} 2 &amp; 0 \\ 0 &amp; -1 \end{bmatrix}$, dengan nilai karakteristik $\lambda_1 = 2 > 0$ dan $\lambda_2 = -1 < 0$, sehingga $(0, 0)$ adalah titik pelana (<em>saddle</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dibaca sebagai petunjuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan pelinearan Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan model populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.</p>

  </details>

  <details>
  <summary><h3>D. Periodisitas dan besaran konservasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan periodisitas solusi model Lotka-Volterra.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan tertutup</li>
    <li>Besaran tetap</li>
    <li>Amplitudo bergantung awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model Lotka-Volterra memiliki besaran yang tetap sepanjang lintasan sehingga lintasannya tertutup di sekitar titik hidup bersama. Periodenya bergantung pada titik awalnya, bukan hanya pada parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di dekat titik koeksistensi $(x^*, y^*)$, periode osilasi kecil dihampiri oleh $T \approx \frac{2\pi}{\sqrt{\alpha\gamma}}$, sedangkan amplitudo dan periode penuh bergantung pada nilai besaran konservasi $H(x_0, y_0)$.</p>
<ol>
<li>Identifikasi frekuensi sudut $\omega = \sqrt{\alpha\gamma}$ dari nilai karakteristik $\pm i\omega$.</li>
<li>Hitung periode pendekatan linear $T \approx \frac{2\pi}{\omega}$.</li>
<li>Catat bahwa kurva tertutup $H(x, y) = C$ memastikan periodisitas juga berlaku pada model tak linear penuh.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\alpha = 2, \gamma = 1$, $\omega = \sqrt{2}$ memberi periode pendekatan $T \approx \frac{2\pi}{\sqrt{2}} = \pi\sqrt{2} \approx 4,4429$.<br/><strong>Latihan:</strong> Hitung periode pendekatan osilasi di sekitar $(2, 3)$ untuk model $x' = x(3 - y),\; y' = y(x - 2)$.<br/><strong>Kunci:</strong> Dengan $\alpha = 3$ dan $\gamma = 2$, $J(2, 3) = \begin{bmatrix} 0 &amp; -2 \\ 3 &amp; 0 \end{bmatrix}$ memberi $\lambda = \pm i\sqrt{6}$, sehingga periode pendekatannya $T \approx \frac{2\pi}{\sqrt{6}} \approx 2,5651$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung periode sebenarnya secara eksak; periode pendekatan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan besaran konservasi Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 contoh interaksi populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap periode model ini tetap untuk semua titik awal.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil bagi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil model Lotka-Volterra dan menyebut batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naik turun bergantian</li>
    <li>Batas model</li>
    <li>Data yang menuntut perluasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil model menunjukkan populasi yang naik turun bergantian: puncak pemangsa menyusul puncak mangsa. Tafsiran itu dibatasi oleh asumsi tanpa daya dukung dan tanpa pemanenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi dinamika Lotka-Volterra membaca pergeseran fase: puncak mangsa selalu mendahului puncak pemangsa seperempat siklus, serta mengidentifikasi keterbatasan asumsi klasik (tanpa daya dukung mangsa atau kejenuhan pemangsa).</p>
<ol>
<li>Baca arah lintasan di sekitar $(x^*, y^*)$ (berlawanan jarum jam pada $(x, y)$).</li>
<li>Tafsirkan urutan naik-turunnya mangsa lalu pemangsa.</li>
<li>Nyatakan keterbatasan model (misal tidak ada batas daya dukung lingkungan $K$, tanpa waktu tunda, populasi kontinu).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada lintasan tertutup di sekitar $(1, 2)$, mangsa $x$ mencapai puncak saat $y=2$ sebelum $y$ terus naik menuju puncaknya.<br/><strong>Latihan:</strong> Sebutkan dua keadaan ekologis nyata yang tidak tercakup oleh model Lotka-Volterra klasik.<br/><strong>Kunci:</strong> (1) Keterbatasan daya dukung lingkungan ($K$) bagi mangsa saat pemangsa sedikit; (2) Kejenuhan waktu penanganan pemangsa (respons fungsional tak linear) atau ketergantungan pada sumber makanan alternatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan model dengan daya dukung; batasnya hanya ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke model penyebaran penyakit Bab 12. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, contoh model pemangsa-mangsa.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil model untuk meramalkan jumlah populasi nyata tanpa menyebut batasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model Penyebaran Penyakit (Pendahuluan SIR)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model SIR tanpa kelahiran, kematian, dan vaksinasi. Model dengan struktur umur dan model stokastik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memformulasikan tiga kelompok populasi pada model penyebaran penyakit sederhana dan membaca titik keseimbangan serta ambang penyebarannya.</p>

  <details>
  <summary><h3>A. Tiga kelompok dan aliran antar kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tiga kelompok pada model SIR beserta aliran di antaranya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentan</li>
    <li>Terinfeksi</li>
    <li>Sembuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model SIR membagi populasi menjadi kelompok rentan, terinfeksi, dan sembuh. Aliran bergerak dari rentan ke terinfeksi melalui kontak, lalu dari terinfeksi ke sembuh melalui kesembuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model kompartemen SIR membagi populasi $N$ menjadi Rentan $S(t)$, Terinfeksi $I(t)$, dan Sembuh/Kebal $R(t)$ dengan alur aliran $S \xrightarrow{\beta S I / N} I \xrightarrow{\gamma I} R$.</p>
<ol>
<li>Definisikan ketiga kompartemen keadaan $S(t), I(t), R(t)$ beserta artinya.</li>
<li>Gambarkan diagram aliran searah $S \to I \to R$.</li>
<li>Tuliskan laju transisi per satuan waktu (infeksi $\beta S I$ atau $\frac{\beta S I}{N}$, dan kesembuhan $\gamma I$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Laju perpindahan dari $S$ ke $I$ sebanding dengan hasil kali kontak $SI$, sedangkan perpindahan dari $I$ ke $R$ sebanding dengan $I$.<br/><strong>Latihan:</strong> Gambarkan diagram aliran jika model SIR ditambah laju kelahiran konstan $\Lambda$ yang masuk ke kelompok rentan $S$.<br/><strong>Kunci:</strong> Aliran menjadi: $\xrightarrow{\Lambda} S \xrightarrow{\beta SI/N} I \xrightarrow{\gamma I} R$ (dengan tambahan panah masuk eksternal $\Lambda$ langsung menuju kompartemen $S$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelahiran dan kematian; populasi total dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi sistem Bab 3 dan menjadi kerangka model bab ini. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Epidemic Models</em>, model SIR dan ambang penyebaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalirkan kesembuhan kembali ke kelompok rentan sehingga penyakitnya tidak pernah hilang.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun persamaan SIR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ketiga persamaan model SIR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kontak</li>
    <li>Laju kesembuhan</li>
    <li>Jumlah populasi tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan SIR memuat laju kontak yang mengurangi kelompok rentan dan menambah kelompok terinfeksi, serta laju kesembuhan yang mengurangi kelompok terinfeksi dan menambah kelompok sembuh. Jumlah ketiga kelompok tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem persamaan SIR tertutup (tanpa kelahiran/kematian) adalah $S' = -\beta S I,\; I' = \beta S I - \gamma I,\; R' = \gamma I$ (atau dengan faktor $1/N$ pada $\beta$), yang memenuhi hukum kekekalan $S' + I' + R' = 0$.</p>
<ol>
<li>Tetapkan parameter laju transmisi $\beta > 0$ dan laju kesembuhan $\gamma > 0$.</li>
<li>Tuliskan ketiga persamaan diferensial $S', I', R'$ sesuai aliran masuk-keluar tiap kompartemen.</li>
<li>Jumlahkan $S' + I' + R'$ untuk memverifikasi bahwa total populasi $N = S + I + R$ konstan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan $\beta = 0,3$ dan $\gamma = 0,1$ (skala proporsi $N = 1$): $S' = -0,3 SI,\; I' = 0,3 SI - 0,1 I,\; R' = 0,1 I$, dan $S' + I' + R' = 0$.<br/><strong>Latihan:</strong> Susun sistem persamaan SIR (skala proporsi $N = 1$) jika laju kontak $\beta = 0,5$ dan laju kesembuhan $\gamma = 0,1$, lalu periksa $S' + I' + R'$.<br/><strong>Kunci:</strong> $S' = -0,5 SI,\; I' = 0,5 SI - 0,1 I,\; R' = 0,1 I$; penjumlahannya $S' + I' + R' = (-0,5 + 0,5)SI + (-0,1 + 0,1)I = 0$, sehingga $S + I + R = 1$ konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan laju kontak secara rinci; nilainya dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti formulasi. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling</em>, catatan model penyebaran tiga kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda positif pada suku kontak bagi kelompok rentan sehingga jumlahnya tidak lagi tetap.</p>

  </details>

  <details>
  <summary><h3>C. Titik keseimbangan bebas penyakit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan bebas penyakit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok terinfeksi nol</li>
    <li>Kesetimbangan</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan bebas penyakit terjadi ketika kelompok terinfeksi nol dan seluruh populasi berada pada kelompok rentan atau sembuh. Pada model tanpa kelahiran, titik itu bergantung pada keadaan awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Himpunan titik keseimbangan bebas penyakit (<em>Disease-Free Equilibrium</em>, DFE) memenuhi $I^* = 0$, yaitu setiap keadaan $(S^*, 0, R^*)$ dengan $S^* + R^* = N$.</p>
<ol>
<li>Tetapkan $S' = 0, I' = 0, R' = 0$ pada sistem SIR.</li>
<li>Dari $R' = \gamma I = 0$ ($\gamma > 0$), peroleh $I^* = 0$.</li>
<li>Simpulkan bahwa setiap nilai $S^* \ge 0$ dan $R^* = N - S^*$ merupakan titik keseimbangan bebas penyakit.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika $I(0) = 0$, maka $S'(0) = 0, I'(0) = 0, R'(0) = 0$, sehingga penyakit tidak pernah menyebar.<br/><strong>Latihan:</strong> Tentukan titik keseimbangan bebas penyakit jika dari total populasi $N = 1000$, sebanyak $300$ individu sudah kebal/sembuh di awal dan tidak ada yang terinfeksi.<br/><strong>Kunci:</strong> Titik keseimbangannya adalah $(S^*, I^*, R^*) = (700, 0, 300)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemunculan kembali penyakit dari luar; populasi dianggap tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan titik keseimbangan Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan model tiga kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik bebas penyakit selalu berarti seluruh populasi rentan.</p>

  </details>

  <details>
  <summary><h3>D. Ambang penyebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang penyebaran dan menafsirkan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah laju</li>
    <li>Ambang lebih dari satu</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang penyebaran dihitung sebagai nisbah laju kontak terhadap laju kesembuhan. Bila nisbah itu lebih dari satu, penyakit menyebar; bila kurang dari satu, penyakit mereda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $I' = I(\beta S - \gamma)$, wabah menyebar ($I'(0) > 0$) jika dan hanya jika angka reproduksi efektif awal $\frac{\beta S(0)}{\gamma} > 1$ (atau bilangan reproduksi dasar $R_0 = \frac{\beta N}{\gamma} > 1$ saat $S(0) \approx N$).</p>
<ol>
<li>Faktorkan $I' = (\beta S - \gamma)I$.</li>
<li>Hitung nisbah ambang $R_{\text{eff}}(0) = \frac{\beta S(0)}{\gamma}$ (atau $R_0 = \frac{\beta}{\gamma}$ pada skala proporsi $S(0) \approx 1$).</li>
<li>Jika nisbah $> 1$, $I$ tumbuh menuju puncak wabah; jika $\le 1$, $I$ langsung menurun menuju $0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada skala proporsi ($S(0) \approx 1$) dengan $\beta = 0,3$ dan $\gamma = 0,1$, diperoleh $R_0 = \frac{0,3}{0,1} = 3 > 1$, sehingga wabah menyebar.<br/><strong>Latihan:</strong> Hitung nisbah $R_0$ pada contoh yang sama jika laju kesembuhan ditingkatkan menjadi $\gamma = 0,4$ (misal lewat isolasi cepat), lalu simpulkan apakah wabah menyebar.<br/><strong>Kunci:</strong> $R_0 = \frac{0,3}{0,4} = 0,75 < 1$, sehingga $I'(t) < 0$ sejak awal dan wabah tidak menyebar (langsung mereda).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus ambang secara panjang; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi besaran khas model. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan model populasi terbagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik nisbahnya sehingga kesimpulan penyebarannya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Pembacaan kualitatif dan batas model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku model SIR secara kualitatif dan menyebut batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak terinfeksi</li>
    <li>Kelompok sembuh bertambah</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model SIR, kelompok terinfeksi naik sampai puncak lalu turun, sedangkan kelompok sembuh bertambah terus. Model ini mengabaikan kelahiran, kematian, vaksinasi, dan perubahan perilaku sehingga hanya memberi gambaran awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Puncak infeksi $I_{\text{maks}}$ terjadi tepat ketika $I' = 0$, yaitu saat proporsi rentan turun mencapai ambang kekebalan kelompok $S_{\text{puncak}} = \frac{\gamma}{\beta}$.</p>
<ol>
<li>Baca sifat monoton: $S(t)$ selalu turun ($S' \le 0$) dan $R(t)$ selalu naik ($R' \ge 0$).</li>
<li>Tentukan kondisi puncak infeksi dari $I' = 0 \iff S = \frac{\gamma}{\beta}$.</li>
<li>Catat batas model SIR dasar (populasi tertutup, pencampuran homogen, kekebalan permanen, tanpa masa inkubasi).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\beta = 0,3, \gamma = 0,1$, puncak infeksi terjadi saat $S = \frac{0,1}{0,3} = \frac{1}{3}$ dari total populasi, lalu $I(t)$ mulai turun.<br/><strong>Latihan:</strong> Sebutkan tiga faktor epidemiologis nyata yang tidak tercakup dalam model SIR dasar tiga persamaan ini.<br/><strong>Kunci:</strong> (1) Masa inkubasi/laten (memerlukan kompartemen $E$ pada model SEIR); (2) Heterogenitas kontak antar kelompok usia/wilayah; (3) Hilangnya kekebalan seiring waktu atau adanya vaksinasi dan kelahiran-kematian alami.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas puncak secara kuantitatif; pembacaan kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke model kompetisi Bab 13. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Epidemic Models</em>, model SIR dan ambang penyebaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah penderita dari model tanpa menyebut asumsi yang diabaikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model Kompetisi dan Kerja Sama Populasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada dua spesies dengan daya dukung tetap. Model dengan lebih dari dua spesies dan model dengan penundaan waktu tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis dua spesies yang bersaing atau saling menguntungkan melalui sistem persamaannya, dengan penekanan pada tanda suku interaksi.</p>

  <details>
  <summary><h3>A. Model kompetisi dengan daya dukung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model kompetisi dua spesies dengan daya dukung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya dukung</li>
    <li>Suku interaksi negatif</li>
    <li>Bentuk persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model kompetisi, kedua populasi tumbuh sampai batas daya dukungnya dan saling mengurangi melalui suku interaksi negatif. Bentuknya menyerupai model logistik dengan tambahan suku interaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model kompetisi dua spesies Lotka-Volterra dengan daya dukung $K_1, K_2$ berbentuk $x' = r_1 x\left(1 - \frac{x + \alpha_{12} y}{K_1}\right)$ dan $y' = r_2 y\left(1 - \frac{y + \alpha_{21} x}{K_2}\right)$ (atau bentuk terfaktor $x' = x(a_1 - b_1 x - c_1 y)$).</p>
<ol>
<li>Tetapkan daya dukung masing-masing spesies saat hidup sendirian ($K_1, K_2 > 0$).</li>
<li>Tambahkan suku pengurangan linier akibat persaingan dari spesies lawan ($-c_1 xy$ dan $-b_2 xy$).</li>
<li>Susun kedua persamaan diferensial berpasangan untuk $x, y \ge 0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $x' = x(3 - x - 2y)$ dan $y' = y(2 - y - x)$ memiliki daya dukung masing-masing $K_1 = 3$ dan $K_2 = 2$.<br/><strong>Latihan:</strong> Susun model kompetisi dua spesies berkoefisien sederhana dengan daya dukung $K_1 = 4$, $K_2 = 5$, serta koefisien persaingan silang masing-masing $1$.<br/><strong>Kunci:</strong> $x' = x(4 - x - y)$ dan $y' = y(5 - y - x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien kompetisi yang tidak seimbang secara panjang; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model pertama bab ini. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Population Models</em>, kompetisi dan kerja sama dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada suku interaksi kompetisi sehingga kedua spesies justru saling membantu.</p>

  </details>

  <details>
  <summary><h3>B. Empat titik keseimbangan kompetisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keempat titik keseimbangan model kompetisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keduanya nol</li>
    <li>Salah satu nol</li>
    <li>Keduanya positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kompetisi dua spesies umumnya memiliki empat titik keseimbangan: keduanya nol, masing-masing hidup sendiri, dan keduanya hidup bersama. Titik hidup bersama hanya bermakna bila keduanya bernilai positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat titik keseimbangan model kompetisi berasal dari perpotongan empat kombinasi faktor $x=0$ atau $a_1 - b_1 x - c_1 y = 0$ dengan $y=0$ atau $a_2 - b_2 x - c_2 y = 0$.</p>
<ol>
<li>Hitung titik kepunahan $(0, 0)$ serta dua titik dominasi satu spesies $(K_1, 0)$ dan $(0, K_2)$.</li>
<li>Selesaikan sistem linear $2 \times 2$ untuk mencari titik koeksistensi $(x^*, y^*)$.</li>
<li>Saring dan pertahankan hanya titik yang berada di kuadran non-negatif ($x^* \ge 0, y^* \ge 0$).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$ memiliki empat titik keseimbangan: $(0, 0),\; (3, 0),\; (0, 2),\; (1, 1)$.<br/><strong>Latihan:</strong> Tentukan keempat titik keseimbangan untuk model $x' = x(4 - x - y)$ dan $y' = y(5 - y - x)$ dari Latihan Subbab A.<br/><strong>Kunci:</strong> Titik-titiknya adalah $(0, 0)$, $(4, 0)$, dan $(0, 5)$; sedangkan dari $4 - x - y = 0$ dan $5 - x - y = 0$ tidak ada solusi (garis sejajar), sehingga model ini hanya memiliki $3$ titik keseimbangan tak negatif dan tidak punya titik koeksistensi positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan negatif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling</em>, catatan interaksi dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima titik keseimbangan bernilai negatif sebagai keadaan yang bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi melalui pelinearan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan keempat titik keseimbangan melalui pelinearan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Tanda nilai</li>
    <li>Pelana dan simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik keseimbangan diklasifikasikan dengan melinearkan modelnya di titik itu. Tanda nilai karakteristik matriks hasil pelinearan menentukan apakah titik itu menarik, menolak, atau pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi titik keseimbangan kompetisi menggunakan nilai karakteristik matriks Jacobi $J(x^*, y^*)$ pada setiap titik keseimbangan tak negatif.</p>
<ol>
<li>Hitung matriks Jacobi umum $J(x, y)$ dari sistem kompetisi.</li>
<li>Evaluasi $J(x^*, y^*)$ pada setiap titik $(0,0), (K_1,0), (0,K_2)$, dan $(x^*, y^*)$.</li>
<li>Hitung $\lambda_1, \lambda_2$ (atau $\text{tr}$ dan $\det$) untuk mengklasifikasikan setiap titik (menarik, menolak, atau pelana).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$, evaluasi di $(3, 0)$ memberi $J(3,0)=\begin{bmatrix}-3 &amp; -6\\0 &amp; -1\end{bmatrix}$ ($\lambda=-3, -1$, menarik) dan di $(0, 2)$ memberi $\lambda=-2, -1$ (menarik).<br/><strong>Latihan:</strong> Klasifikasikan titik koeksistensi $(1, 1)$ pada model kompetisi $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$ menggunakan matriks Jacobi.<br/><strong>Kunci:</strong> $J(1, 1) = \begin{bmatrix} -1 &amp; -2 \\ -1 &amp; -1 \end{bmatrix}$ memiliki $\text{tr} = -2$ dan $\det = 1 - 2 = -1 < 0$, dengan nilai karakteristik $\lambda = -1 \pm \sqrt{2}$ (satu positif, satu negatif). Jadi $(1, 1)$ adalah <strong>titik pelana</strong> (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelinearan yang gagal; titik dengan matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kestabilan Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan model dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan titik dari gambar saja tanpa memeriksa tanda nilainya.</p>

  </details>

  <details>
  <summary><h3>D. Model kerja sama dan akibatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model kerja sama dan menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interaksi positif</li>
    <li>Pertumbuhan bersama</li>
    <li>Batas daya dukung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model kerja sama, suku interaksi bertanda positif pada kedua persamaan sehingga kedua populasi saling menambah. Pertumbuhan itu tetap dibatasi daya dukung sehingga tidak berlangsung tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model mutualisme (kerja sama) mengganti tanda interaksi silang menjadi positif: $x' = x(a_1 - b_1 x + c_1 y)$ dan $y' = y(a_2 - b_2 y + c_2 x)$ dengan $c_1, c_2 > 0$.</p>
<ol>
<li>Tetapkan laju tumbuh logistik mandiri masing-masing spesies ($a_i - b_i x_i$).</li>
<li>Tambahkan suku interaksi positif $+c_1 xy$ dan $+c_2 xy$.</li>
<li>Cari titik keseimbangan positif dari perpotongan kedua <em>nullcline</em> tak sepele ($b_1 x - c_1 y = a_1$ dan $-c_2 x + b_2 y = a_2$), dan pastikan $b_1 b_2 > c_1 c_2$ agar tidak meledak ke takhingga.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> $x' = x(1 - x + 0,5y)$ dan $y' = y(1 - y + 0,5x)$ memodelkan dua spesies yang saling menguntungkan.<br/><strong>Latihan:</strong> Tentukan titik keseimbangan positif $(x^*, y^*)$ dari model mutualisme $x' = x(1 - x + 0,5y)$ dan $y' = y(1 - y + 0,5x)$.<br/><strong>Kunci:</strong> Menyelesaikan $1 - x + 0,5y = 0$ dan $1 - y + 0,5x = 0$ secara simetris memberi $x^* = y^* \Rightarrow 1 - 0,5x^* = 0 \Rightarrow (x^*, y^*) = (2, 2)$ (stabil menarik, lebih tinggi daripada daya dukung masing-masing yaitu $1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja sama yang berujung pada pertumbuhan tak terbatas; daya dukung dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk interaksi kedua. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 contoh kompetisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan daya dukung sehingga populasi tumbuh tanpa batas.</p>

  </details>

  <details>
  <summary><h3>E. Membaca hasil kompetisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca hasil model kompetisi bagi keberlangsungan kedua spesies.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hidup bersama</li>
    <li>Salah satu kalah</li>
    <li>Ketergantungan parameter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kompetisi bergantung pada nilai parameter: kedua spesies dapat hidup bersama, atau salah satu mendesak yang lain. Titik hidup bersama yang menarik menandakan keduanya dapat bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis hasil kompetisi membandingkan kestabilan titik batas $(K_1, 0), (0, K_2)$ dan titik dalam $(x^*, y^*)$ untuk menentukan antara koeksistensi stabil atau eksklusi kompetitif (satu spesies punah).</p>
<ol>
<li>Periksa sifat kestabilan seluruh titik keseimbangan kuadran pertama.</li>
<li>Jika $(x^*, y^*)$ berupa pelana dan kedua titik batas menarik, terjadi bistabilitas (pemenang bergantung kondisi awal).</li>
<li>Jika hanya satu titik batas yang menarik, spesies tersebut selalu menang (eksklusi kompetitif).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Karena $(1, 1)$ pada $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$ adalah pelana sedangkan $(3, 0)$ dan $(0, 2)$ menarik, hanya satu spesies yang bertahan bergantung pada posisi awal relatif terhadap separatrix.<br/><strong>Latihan:</strong> Jika pada model kompetisi koefisien persaingan spesies $y$ terhadap $x$ dinaikkan sehingga $x$ kalah bersaing di kedua <em>nullcline</em> (hanya $(0, K_2)$ yang menarik), apa hasil jangka panjangnya?<br/><strong>Kunci:</strong> Terjadi eksklusi kompetitif: untuk setiap kondisi awal positif ($x_0, y_0 > 0$), populasi $x(t) \to 0$ (punah) dan $y(t) \to K_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peramalan jumlah populasi; kesimpulan kualitatif yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke sistem tak homogen Bab 14. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling</em>, catatan interaksi dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan salah satu spesies pasti punah tanpa memeriksa nilai parameternya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sistem Non-Homogen dan Masukan Luar</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada masukan luar yang tetap atau berbentuk sederhana. Masukan berubah bentuk secara umum tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menangani sistem dengan suku bebas berupa masukan luar dan menunjukkan bagaimana keseimbangannya bergeser.</p>

  <details>
  <summary><h3>A. Bentuk sistem non-homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk sistem non-homogen dan suku bebasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku bebas g(t)</li>
    <li>Masukan luar</li>
    <li>Perbedaan dengan homogen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem non-homogen memuat suku bebas yang tidak bergantung pada peubah keadaannya, biasanya mewakili masukan luar. Sistem homogen tidak memiliki suku semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem linear non-homogen berbentuk $\mathbf{x}'(t) = A\mathbf{x}(t) + \mathbf{g}(t)$ dengan $\mathbf{g}(t) \neq \mathbf{0}$ menyatakan masukan eksternal atau gaya pemaksa dari luar sistem.</p>
<ol>
<li>Pisahkan seluruh suku yang memuat peubah keadaan $x_1, x_2$ ke dalam $A\mathbf{x}$.</li>
<li>Kelompokkan suku konstan atau fungsi waktu murni $t$ ke dalam vektor masukan $\mathbf{g}(t)$.</li>
<li>Tuliskan bentuk lengkap $\mathbf{x}' = A\mathbf{x} + \mathbf{g}(t)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem $x' = -x + 1$ dan $y' = -2y + 4$ ditulis sebagai $\mathbf{x}' = \begin{bmatrix} -1 &amp; 0 \\ 0 &amp; -2 \end{bmatrix}\mathbf{x} + \begin{bmatrix} 1 \\ 4 \end{bmatrix}$.<br/><strong>Latihan:</strong> Pisahkan matriks $A$ dan vektor masukan luar $\mathbf{g}(t)$ untuk sistem $x' = x + y + t$ dan $y' = 2x - y + 3$.<br/><strong>Kunci:</strong> $A = \begin{bmatrix} 1 &amp; 1 \\ 2 &amp; -1 \end{bmatrix}$ dan vektor masukan luar $\mathbf{g}(t) = \begin{bmatrix} t \\ 3 \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku bebas yang bergantung pada peubah; bentuk bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sistem homogen Bab 10 dan membuka sistem terdorong. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Forced Systems</em>, tanggapan tetap dan keseimbangan bergeser.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku bebas sebagai bagian matriks sehingga sistemnya tetap dianggap homogen.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan baru dan pergeserannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keseimbangan baru sistem non-homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Pergeseran titik</li>
    <li>Penyelesaian aljabar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem non-homogen memiliki keseimbangan baru yang diperoleh dengan menetapkan turunannya nol. Keseimbangan itu umumnya bergeser dari titik asal menuju titik yang ditentukan suku bebasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk masukan konstan $\mathbf{g}(t) = \mathbf{b}$, titik keseimbangan baru $\mathbf{x}^*$ memenuhi $A\mathbf{x}^* + \mathbf{b} = \mathbf{0}$, yaitu $\mathbf{x}^* = -A^{-1}\mathbf{b}$ (bila $\det A \neq 0$).</p>
<ol>
<li>Tetapkan $\mathbf{x}' = \mathbf{0}$ pada $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$.</li>
<li>Selesaikan sistem aljabar linear $A\mathbf{x}^* = -\mathbf{b}$.</li>
<li>Bandingkan letak $\mathbf{x}^*$ dengan titik asal $(0, 0)$ (keseimbangan sistem homogen).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $x' = -x + 1,\; y' = -2y + 4$, keseimbangan baru bergeser dari $(0, 0)$ ke $(1, 2)$.<br/><strong>Latihan:</strong> Tentukan titik keseimbangan baru untuk sistem $x' = -x + 2$ dan $y' = -2y + 6$.<br/><strong>Kunci:</strong> Dari $-x^* + 2 = 0$ dan $-2y^* + 6 = 0$, titik keseimbangan bergeser ke $(x^*, y^*) = (2, 3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseimbangan yang tidak tunggal; matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, <em>Differential Equations — Nonhomogeneous Systems</em>, bentuk x' = Ax + g(t) dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keseimbangan tetap di titik asal meskipun ada suku bebas.</p>

  </details>

  <details>
  <summary><h3>C. Tanggapan tetap dan tanggapan sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tanggapan tetap dari tanggapan sesaat pada sistem non-homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi homogen</li>
    <li>Solusi khusus</li>
    <li>Perilaku jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi sistem non-homogen terdiri atas solusi homogen yang meluruh dan solusi khusus yang tetap. Untuk waktu besar, solusi didominasi solusi khususnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi umum sistem non-homogen berbentuk $\mathbf{x}(t) = \mathbf{x}_h(t) + \mathbf{x}_p(t)$; jika seluruh nilai karakteristik $A$ memiliki $\text{Re}(\lambda) < 0$, maka $\mathbf{x}_h(t) \to \mathbf{0}$ (tanggapan sesaat/transien) dan $\mathbf{x}_p(t)$ menjadi tanggapan tetap (<em>steady-state</em>).</p>
<ol>
<li>Cari solusi homogen $\mathbf{x}_h(t)$ dari $\mathbf{x}' = A\mathbf{x}$.</li>
<li>Cari satu solusi khusus $\mathbf{x}_p(t)$ (untuk $\mathbf{b}$ konstan, $\mathbf{x}_p = \mathbf{x}^* = -A^{-1}\mathbf{b}$).</li>
<li>Periksa tanda $\text{Re}(\lambda)$ untuk menentukan bagian yang meluruh vs. yang bertahan saat $t \to \infty$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = -x + 1,\; y' = -2y + 4$, $\mathbf{x}(t) = \begin{bmatrix} c_1 e^{-t} + 1 \\ c_2 e^{-2t} + 2 \end{bmatrix}$; tanggapan sesaat $c_1 e^{-t}, c_2 e^{-2t}$ meluruh menuju $0$, menyisakan tanggapan tetap $(1, 2)$.<br/><strong>Latihan:</strong> Tentukan tanggapan tetap untuk $x' = -3x + 6,\; y' = x - 2y + 4$.<br/><strong>Kunci:</strong> Karena $\lambda_1 = -3 < 0$ dan $\lambda_2 = -2 < 0$, $\mathbf{x}_h(t) \to \mathbf{0}$. Dari $-3x^* + 6 = 0$ dan $x^* - 2y^* + 4 = 0$, diperoleh tanggapan tetap $(x^*, y^*) = (2, 3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang tidak stabil; sistem stabil dipakai agar tanggapan tetapnya bermakna.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan tanggapan tetap Buku 36 Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 catatan sistem dengan suku bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanggapan sesaat bertahan sehingga nilai akhirnya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Masukan luar yang berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani masukan luar berosilasi pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku sinus</li>
    <li>Tebakan berpasangan</li>
    <li>Resonansi sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan berosilasi menuntut tebakan berpasangan pada solusi khususnya. Bila frekuensi masukannya sama dengan frekuensi sistem, amplitudo tanggapannya membesar seperti pada resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk masukan berosilasi $\mathbf{g}(t) = \mathbf{p}\cos(\omega t) + \mathbf{q}\sin(\omega t)$, tebakan solusi khusus adalah $\mathbf{x}_p(t) = \mathbf{a}\cos(\omega t) + \mathbf{b}\sin(\omega t)$ (dikalikan faktor $t$ jika $\pm i\omega$ adalah nilai karakteristik $A$ — kasus resonansi).</p>
<ol>
<li>Periksa frekuensi masukan $\omega$ terhadap nilai karakteristik matriks $A$.</li>
<li>Jika $\pm i\omega$ bukan nilai karakteristik $A$, gunakan tebakan $\mathbf{a}\cos(\omega t) + \mathbf{b}\sin(\omega t)$ dan cocokkan koefisiennya.</li>
<li>Jika $\pm i\omega$ merupakan nilai karakteristik $A$, gunakan tebakan $(t\mathbf{a}_1 + \mathbf{a}_0)\cos(\omega t) + (t\mathbf{b}_1 + \mathbf{b}_0)\sin(\omega t)$ karena terjadi resonansi.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $\mathbf{x}' = \begin{bmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{bmatrix}\mathbf{x} + \begin{bmatrix} \cos t \\ 0 \end{bmatrix}$, karena $\lambda = \pm i$ berimpit dengan $\omega = 1$, tebakan wajib menyertakan faktor $t$.<br/><strong>Latihan:</strong> Tentukan bentuk tebakan koefisien tak tentu $\mathbf{x}_p(t)$ untuk sistem yang sama ($\lambda = \pm i$) jika masukannya diganti menjadi $\begin{bmatrix} \cos(2t) \\ 0 \end{bmatrix}$.<br/><strong>Kunci:</strong> Karena $\pm 2i$ bukan nilai karakteristik matriks ($\lambda = \pm i$), tidak terjadi resonansi; bentuk tebakan yang tepat adalah $\mathbf{x}_p(t) = \mathbf{a}\cos(2t) + \mathbf{b}\sin(2t)$ tanpa faktor $t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masukan dengan beberapa frekuensi; satu frekuensi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan gaya trigonometri Buku 36 Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 catatan masukan luar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak satu suku sinus saja pada solusi khusus sehingga suku kosinusnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan pengaruh masukan luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pengaruh masukan luar pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan bergeser</li>
    <li>Masukan tetap</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model terapan, masukan luar seperti penambahan populasi atau aliran masuk menggeser keseimbangan. Besarnya pergeseran bergantung pada masukan dan koefisien sistemnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran titik keseimbangan $\Delta\mathbf{x}^* = -A^{-1}\Delta\mathbf{b}$ bersifat linear terhadap besar masukan konstan $\mathbf{b}$ pada sistem linear yang stabil.</p>
<ol>
<li>Hitung titik keseimbangan awal $\mathbf{x}^*$ untuk masukan $\mathbf{b}_1$.</li>
<li>Hitung titik keseimbangan baru untuk masukan $\mathbf{b}_2 = k\mathbf{b}_1$.</li>
<li>Tafsirkan perubahan skala keseimbangan dan arah alirannya dalam konteks model terapan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem tangki stabil $Q' = AQ + \mathbf{b}$, masukan laju garam tetap $\mathbf{b}$ menggeser massa setimbang ke $-A^{-1}\mathbf{b}$.<br/><strong>Latihan:</strong> Pada sistem stabil $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$, jika laju masukan eksternal $\mathbf{b}$ digandakan menjadi $2\mathbf{b}$, bagaimana perubahan titik keseimbangan tetapnya?<br/><strong>Kunci:</strong> Karena $\mathbf{x}^* = -A^{-1}(2\mathbf{b}) = 2(-A^{-1}\mathbf{b})$, titik keseimbangan tetapnya bergeser menjadi tepat dua kali lipat dari keseimbangan semula.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masukan yang berubah karena tanggapan sistemnya sendiri; masukan bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15. Sumber: Paul's Online Math Notes, <em>Differential Equations — Nonhomogeneous Systems</em>, bentuk x' = Ax + g(t) dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pergeseran keseimbangan tanpa menyebut besarnya masukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Formulasi Sistem PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada kekeliruan formulasi dan penyelesaian. Kekeliruan aritmetika biasa tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul saat menyusun dan menyelesaikan sistem, mulai dari arah interaksi sampai kelengkapan peubah keadaan.</p>

  <details>
  <summary><h3>A. Arah interaksi yang terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghindari kekeliruan arah interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku memberi manfaat</li>
    <li>Suku merugikan</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menukar tanda suku interaksi sehingga pihak yang seharusnya dirugikan justru bertambah. Pemeriksaan tanda dilakukan dengan membaca peran tiap pihak dalam interaksinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi tanda suku interaksi memeriksa konsistensi fisis: peningkatan pihak yang dirugikan/dimangsa harus menurunkan laju korbannya ($< 0$) dan menaikkan laju pemanfaatnya ($> 0$).</p>
<ol>
<li>Identifikasi peran masing-masing peubah keadaan dalam interaksi.</li>
<li>Periksa tanda koefisien suku interaksi $xy$ pada setiap persamaan.</li>
<li>Koreksi tanda yang terbalik sebelum melakukan analisis lanjutan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada pemangsa-mangsa, menuliskan $x' = x(2 + y)$ salah karena kehadiran pemangsa $y$ justru mempercepat pertumbuhan mangsa $x$; seharusnya $x' = x(2 - y)$.<br/><strong>Latihan:</strong> Periksa kesalahan tanda pada model kerja sama (mutualisme) berikut: $x' = x(1 - x - 0,5y)$ dan $y' = y(1 - y + 0,5x)$.<br/><strong>Kunci:</strong> Pada persamaan pertama terdapat kesalahan tanda: $-0,5y$ menggambarkan kompetisi/kerugian bagi $x$, padahal pada kerja sama kedua spesies saling menguntungkan, sehingga seharusnya $+0,5y$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah interaksi yang berubah terhadap waktu; interaksi tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi kekeliruan pertama. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, peringatan pada penulisan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tanda dari satu persamaan ke persamaan lain karena keduanya tampak serupa.</p>

  </details>

  <details>
  <summary><h3>B. Peubah keadaan yang tidak lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan peubah keadaan yang dipakai lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah peubah</li>
    <li>Jumlah syarat</li>
    <li>Kelengkapan informasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan peubah keadaan harus memuat semua informasi yang menentukan perubahan-perubahan lajunya. Bila satu besaran yang diperlukan tidak dimasukkan, sistemnya tidak dapat ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem tertutup (<em>well-posed</em>) menuntut ruas kanan $\mathbf{x}' = \mathbf{F}(t, \mathbf{x})$ hanya bergantung pada $t$ dan peubah-peubah yang sudah masuk dalam vektor keadaan $\mathbf{x}$.</p>
<ol>
<li>Daftar semua besaran yang muncul di ruas kanan persamaan laju.</li>
<li>Pastikan setiap besaran yang berubah terhadap waktu memiliki persamaan diferensialnya sendiri.</li>
<li>Tambahkan peubah keadaan yang kurang (misal kecepatan $v = x'$ pada gerak orde dua) bila masih ada peubah bebas tak terdefinisi.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menulis model pegas hanya dengan satu persamaan $x' = v$ tanpa persamaan $v' = -\frac{k}{m}x$ membuat sistem tidak lengkap karena $v$ tidak diketahui.<br/><strong>Latihan:</strong> Sebuah model dua tangki menulis $Q_1' = -0,05Q_1 + 0,05Q_2$ tetapi lupa menuliskan persamaan untuk $Q_2'$. Bagaimana melengkapinya bila tangki $2$ juga bervolume $100\text{ L}$ dalam sirkulasi tertutup?<br/><strong>Kunci:</strong> Tambahkan persamaan kedua $Q_2' = 0,05Q_1 - 0,05Q_2$ agar pasangan $(Q_1, Q_2)$ membentuk sistem tertutup berdimensi $2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peubah yang berlebihan; kelengkapan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pengubahan orde Bab 2 dan menjadi kekeliruan kedua. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Common Errors with Systems</em>, daftar kekeliruan formulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan peubah baru tanpa persamaan tambahan sehingga sistemnya kekurangan persamaan.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan secara terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penyelesaian persamaan secara terpisah pada sistem terkait.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terkait</li>
    <li>Penyelesaian bersama</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem terkait, menyelesaikan satu persamaan tanpa memperhatikan persamaan lainnya memberi hasil yang tidak memenuhi sistemnya. Penyelesaiannya harus dilakukan bersama atau melalui eliminasi yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem terkopel $\mathbf{x}' = A\mathbf{x}$ dengan entri luar-diagonal tak nol, persamaan $x_1'$ dan $x_2'$ tidak boleh diintegralkan sendiri-sendiri seolah peubah lain konstan.</p>
<ol>
<li>Periksa ada tidaknya peubah lain di ruas kanan persamaan $x_i'$.</li>
<li>Jika ada kopling, gunakan substitusi, eliminasi, atau metode nilai karakteristik secara serempak.</li>
<li>Uji kandidat solusi dengan mensubstitusikannya ke seluruh persamaan sistem.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengintegralkan $x' = x + 2y$ dengan menganggap $y$ konstanta menghasilkan $x(t) = c_1 e^t - 2y$ yang keliru karena $y(t)$ berubah terhadap $t$.<br/><strong>Latihan:</strong> Tunjukkan dengan substitusi mengapa $x(t) = e^t, y(t) = 0$ tidak dapat dipakai sebagai solusi sistem terkopel $x' = x + 2y,\; y' = 3x + 2y$.<br/><strong>Kunci:</strong> Meskipun memenuhi persamaan pertama ($e^t = e^t + 0$), pada persamaan kedua $y'(t) = 0$ sedangkan $3x + 2y = 3e^t \neq 0$, sehingga gagal memenuhi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang memang terpisah; sistem terkait yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian eksak Bab 4 dan menjadi kekeliruan ketiga. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 kesalahan formulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil satu persamaan sudah memenuhi kedua persamaan karena bentuknya mirip.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan pada titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan saat mencari titik keseimbangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik negatif</li>
    <li>Titik sepele</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menetapkan peubah sama dengan nol, bukan turunannya, atau menerima titik bernilai negatif sebagai keadaan yang bermakna pada model populasi. Titik sepele yang terlewat juga mengubah gambar bidang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencarian titik keseimbangan wajib mendaftar seluruh akar sistem aljabar $f(x, y) = 0, g(x, y) = 0$, termasuk solusi batas di mana $x = 0$ atau $y = 0$, tanpa membagi dengan faktor peubah sebelum meninjau kasus nolnya.</p>
<ol>
<li>Faktorkan persamaan aljabar $f(x, y) = 0$ dan $g(x, y) = 0$ tanpa mencoret peubah $x$ atau $y$.</li>
<li>Tinjau setiap kasus $x = 0$, $y = 0$, dan $x, y \neq 0$ secara sistematis.</li>
<li>Daftar semua titik non-negatif sebelum menyaring titik positif dalam.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Membagi $x(3 - x - 2y) = 0$ langsung dengan $x$ akan menghilangkan titik batas $(0, 0)$ dan $(0, 2)$.<br/><strong>Latihan:</strong> Daftar seluruh titik keseimbangan yang sering terlewat pada $x' = x(2 - x - y),\; y' = y(3 - x - 2y)$ jika seseorang langsung mencoret faktor $x$ dan $y$.<br/><strong>Kunci:</strong> Jika mencoret $x$ dan $y$, hanya ditemukan titik koeksistensi $(1, 1)$; padahal ada tiga titik batas penting yang terlewat: $(0, 0)$, $(2, 0)$, dan $(0, 1,5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan di batas daerah; daerah positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 dan Bab 7 serta menjadi kekeliruan keempat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 kesalahan lazim sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima titik keseimbangan bernilai negatif sebagai keadaan populasi yang wajar.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan jumlah syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah syarat awal sesuai jumlah peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu syarat per peubah</li>
    <li>Lintasan tunggal</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dengan n peubah memerlukan n syarat awal agar lintasannya tunggal. Kekurangan syarat membuat jawaban masih memuat konstanta, sedangkan kelebihan syarat membuatnya bertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masalah Nilai Awal sistem berdimensi $n$ memerlukan tepat $n$ kondisi awal independen (umumnya pada titik $t_0$ yang sama) untuk menentukan tepat $n$ konstanta integrasi $c_1, \dots, c_n$.</p>
<ol>
<li>Hitung dimensi sistem $n$ dan jumlah konstanta $c_i$ dalam solusi umum.</li>
<li>Periksa kecocokan jumlah syarat awal yang diberikan.</li>
<li>Jika syarat awal kurang dari $n$, nyatakan konstanta bebas yang tersisa dan minta kelengkapan syarat; jika lebih, periksa konsistensinya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dua peubah dengan hanya satu syarat $x(0) = 1$ masih menyisakan satu konstanta bebas sehingga belum menentukan lintasan tunggal.<br/><strong>Latihan:</strong> Pada sistem $x' = -2x, y' = -3y$ dengan solusi umum $x(t) = c_1 e^{-2t}, y(t) = c_2 e^{-3t}$, apa yang terjadi jika hanya diketahui $x(0) = 4$?<br/><strong>Kunci:</strong> Hanya $c_1 = 4$ yang dapat ditentukan ($x(t) = 4e^{-2t}$), sedangkan $c_2$ tetap bebas karena $y(0)$ belum diberikan, sehingga masih ada tak hingga banyaknya lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang bergantung; syarat bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, peringatan pada penulisan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan syarat awal baru untuk memaksakan jawaban agar cocok dengan tebakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Formulasi dan Penyelesaian Sistem</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah yang dapat diselesaikan dengan tangan. Soal yang menuntut perangkat lunak tidak dipakai.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan penulisan, penyelesaian, dan pembacaan kualitatif sistem dalam satu rangkaian latihan yang saling memeriksa.</p>

  <details>
  <summary><h3>A. Alur kerja latihan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalani alur kerja latihan sistem secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis sistem</li>
    <li>Selesaikan</li>
    <li>Baca kualitatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja latihan dimulai dengan menulis sistem, dilanjutkan penyelesaian kuantitatif, dan ditutup pembacaan kualitatif berupa bidang fase. Ketiga tahap itu saling memeriksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja lengkap pemecahan masalah sistem linear $2 \times 2$ menghubungkan solusi analitik $\mathbf{x}(t)$ dengan potret bidang fase sebagai verifikasi dua arah.</p>
<ol>
<li>Tuliskan sistem dalam bentuk matriks $\mathbf{x}' = A\mathbf{x}$.</li>
<li>Hitung $\lambda_1, \lambda_2$, vektor karakteristik, dan susun solusi umum $\mathbf{x}(t)$ (atau solusi khusus dengan syarat awal).</li>
<li>Sketsa bidang fase dan pastikan arah panah serta jenis titik asal cocok dengan $\mathbf{x}(t)$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $x' = y, y' = -x$, solusi analitik $\mathbf{x}(t) = c_1(\cos t, -\sin t)^T + c_2(\sin t, \cos t)^T$ cocok dengan lingkaran searah jarum jam pada bidang fase.<br/><strong>Latihan:</strong> Jalankan alur kerja lengkap (matriks, nilai karakteristik, solusi umum, dan jenis titik asal) untuk sistem $x' = 2y$ dan $y' = 2x$.<br/><strong>Kunci:</strong> $A = \begin{bmatrix} 0 &amp; 2 \\ 2 &amp; 0 \end{bmatrix}$ memberi $\lambda^2 - 4 = 0 \Rightarrow \lambda_1 = 2, \lambda_2 = -2$. Vektor karakteristik $\mathbf{v}_1 = (1, 1)^T, \mathbf{v}_2 = (1, -1)^T$, solusi umum $\mathbf{x}(t) = c_1 e^{2t}(1, 1)^T + c_2 e^{-2t}(1, -1)^T$; bidang fase berupa titik <strong>pelana</strong> dengan garis keluar $y = x$ dan garis masuk $y = -x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berukuran lebih besar; dua peubah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab penyelesaian dan menjadi kerangka latihan. Sumber: MIT OpenCourseWare 18.03SC, <em>Problem Sets</em>, latihan sistem dengan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pembacaan bidang fase sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>B. Latihan akar real dan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dengan akar real beserta syarat awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar real</li>
    <li>Vektor karakteristik</li>
    <li>Dua syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini menuntut penentuan akar real, pencarian vektor karakteristiknya, dan penerapan dua syarat awal. Hasilnya diperiksa dengan mensubstitusikannya ke kedua persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latihan akar real berbeda menggabungkan perhitungan $(A - \lambda I)\mathbf{v} = \mathbf{0}$ dan penyelesaian sistem aljabar $c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 = \mathbf{x}(0)$.</p>
<ol>
<li>Hitung $\lambda_1 \neq \lambda_2$ dan vektor karakteristik $\mathbf{v}_1, \mathbf{v}_2$.</li>
<li>Susun $\mathbf{x}(t) = c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2$.</li>
<li>Substitusikan $\mathbf{x}(0)$ untuk mencari $c_1, c_2$ lalu verifikasi solusi di $t=0$ dan $t>0$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk $A = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}$, $\lambda_1 = -1, \lambda_2 = 4$ memberi $\mathbf{x}(t) = c_1 e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix} + c_2 e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix}$.<br/><strong>Latihan:</strong> Terapkan syarat awal $x(0) = 1$ dan $y(0) = 0$ pada solusi umum contoh di atas untuk memperoleh solusi khusus.<br/><strong>Kunci:</strong> Di $t = 0$: $c_1 + 2c_2 = 1$ dan $-c_1 + 3c_2 = 0 \Rightarrow 5c_2 = 1 \Rightarrow c_2 = \frac{1}{5},\; c_1 = \frac{3}{5}$. Jadi $\mathbf{x}(t) = \frac{3}{5}e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix} + \frac{1}{5}e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar real yang sangat berdekatan; kasus berbeda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian Bab 10 dan Subbab A. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, latihan gabungan formulasi dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Latihan akar kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dengan akar kompleks dan menafsirkan arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai imajiner</li>
    <li>Arah putar</li>
    <li>Lintasan spiral atau lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kompleks memberi lintasan berputar; tanda bagian realnya menentukan apakah lintasan menuju, menjauh, atau melingkari titik asal. Arah putarnya ditentukan tanda bagian imajinernya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus akar kompleks $\lambda = \alpha \pm i\beta$, tanda $\alpha$ menentukan kestabilan (masuk jika $\alpha < 0$, tertutup jika $\alpha = 0$, keluar jika $\alpha > 0$) dan komponen $y'$ di $(1, 0)$ menentukan arah putar.</p>
<ol>
<li>Hitung $\lambda = \alpha \pm i\beta$ dari $\text{tr}(A)$ dan $\det(A)$.</li>
<li>Evaluasi $A\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} a \\ c \end{bmatrix}$: jika $c > 0$ putar berlawanan jarum jam; jika $c < 0$ putar searah jarum jam.</li>
<li>Susun solusi real dan gambar lintasannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Matriks $\begin{bmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{bmatrix}$ memiliki $\lambda = \pm i$ dan di $(1, 0)$ memberi $(0, -1)^T$ ($c = -1 < 0$), sehingga lintasannya lingkaran searah jarum jam.<br/><strong>Latihan:</strong> Tentukan jenis lintasan dan arah putar untuk matriks $A = \begin{bmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{bmatrix}$.<br/><strong>Kunci:</strong> $\text{tr}(A) = 0,\; \det(A) = 1 \Rightarrow \lambda = \pm i$ (lintasan lingkaran tertutup / pusat). Di $(1, 0)$, $A(1, 0)^T = (0, 1)^T$ dengan $y' = +1 > 0$, sehingga arah putarnya <strong>berlawanan arah jarum jam</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah putar secara formal; pembacaan tanda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan akar kompleks Bab 10. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 latihan sistem linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arah putar dari gambar tanpa memeriksa tanda bagian imajinernya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan formulasi dari cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem dari uraian cerita dan menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Neraca laju</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan formulasi menuntut penerjemahan uraian menjadi besaran dan neraca laju sebelum penyelesaian. Kekeliruan pada tahap ini tidak dapat diperbaiki oleh penyelesaian yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerjemahan narasi terapan menjadi sistem PDB menuntut identifikasi kompartemen, konstanta laju proporsionalitas, dan persamaan neraca untuk setiap kompartemen.</p>
<ol>
<li>Tetapkan simbol peubah keadaan dan satuannya dari teks cerita.</li>
<li>Nyatakan setiap laju aliran atau interaksi sebagai suku matematis bertanda.</li>
<li>Susun sistem persamaan beserta syarat awal jika disebutkan, lalu selesaikan atau tafsirkan keseimbangannya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua tangki air garam $100\text{ L}$ yang saling memompa $5\text{ L/jam}$ diterjemahkan menjadi $Q_A' = -0,05Q_A + 0,05Q_B,\; Q_B' = 0,05Q_A - 0,05Q_B$.<br/><strong>Latihan:</strong> Dua ruangan tertutup bersuhu $T_1(t)$ dan $T_2(t)$ bertukar kalor melalui dinding penyekat sehingga laju perubahan suhu masing-masing sebanding dengan selisih suhu dengan konstanta $k_1 = 0,2\text{ jam}^{-1}$ dan $k_2 = 0,3\text{ jam}^{-1}$. Susun sistem persamaannya.<br/><strong>Kunci:</strong> $T_1' = 0,2(T_2 - T_1) = -0,2T_1 + 0,2T_2$ dan $T_2' = 0,3(T_1 - T_2) = 0,3T_1 - 0,3T_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cerita yang memuat data berlebih; data yang diperlukan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 latihan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan sebelum besarannya ditetapkan sehingga sistemnya tidak sesuai cerita.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membaca bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bidang fase sistem pada latihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik keseimbangan</li>
    <li>Arah lintasan</li>
    <li>Kesimpulan kualitatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan bidang fase menuntut penandaan titik keseimbangan, arah lintasan, dan kesimpulan tentang keberlangsungan keadaan. Pembacaan itu menjadi pemeriksaan bagi hasil kuantitatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembacaan potret fase terpadu mengidentifikasi jumlah dan jenis seluruh titik keseimbangan, daerah tarikan tiap titik menarik, serta peran kurva pemisah (<em>separatrix</em>).</p>
<ol>
<li>Tandai semua titik keseimbangan beserta kestabilannya.</li>
<li>Lacak lintasan dari tiap daerah yang dibatasi oleh <em>nullcline</em> atau <em>separatrix</em>.</li>
<li>Simpulkan kondisi akhir yang bertahan untuk setiap wilayah titik awal.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bidang fase dengan satu titik menarik $(3, 0)$ dan satu pelana $(1, 1)$ menunjukkan wilayah di atas separatrix menuju keseimbangan lain sedangkan di bawahnya menuju $(3, 0)$.<br/><strong>Latihan:</strong> Baca potret fase model kompetisi $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$ yang memiliki titik pelana $(1, 1)$ dan dua titik menarik $(3, 0)$ serta $(0, 2)$.<br/><strong>Kunci:</strong> Kedua spesies tidak dapat hidup berdampingan secara stabil karena $(1, 1)$ adalah pelana; hampir semua lintasan awal $(x_0, y_0) > 0$ berakhir pada $(3, 0)$ (spesies $x$ menang) atau $(0, 2)$ (spesies $y$ menang) tergantung sisi <em>separatrix</em> tempat titik awal berada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 sampai Bab 7 dan Subbab A. Sumber: MIT OpenCourseWare 18.03SC, <em>Problem Sets</em>, latihan sistem dengan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keadaan yang bertahan dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jawaban latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban latihan sistem secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke kedua persamaan</li>
    <li>Pemeriksaan syarat</li>
    <li>Pemeriksaan jumlah konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan sistematis mencakup substitusi ke kedua persamaan, pemenuhan syarat awal, dan jumlah konstanta yang sesuai jumlah peubah. Ketiga hal itu menangkap sebagian besar kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa validasi jawaban sistem menguji tiga syarat wajib: (1) substitusi ke seluruh persamaan sistem, (2) pemenuhan seluruh syarat awal, dan (3) kecocokan jumlah konstanta bebas dengan dimensi sistem.</p>
<ol>
<li>Hitung turunan $\mathbf{x}'(t)$ dari kandidat jawaban dan bandingkan dengan $\mathbf{F}(t, \mathbf{x}(t))$.</li>
<li>Evaluasi kandidat di $t = t_0$ dan cocokkan dengan vektor syarat awal $\mathbf{x}_0$.</li>
<li>Pastikan solusi umum berdimensi $n$ memiliki tepat $n$ konstanta, dan solusi khusus memiliki $0$ konstanta bebas.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kandidat solusi sistem $2 \times 2$ yang masih menyisakan tiga konstanta bebas $c_1, c_2, c_3$ pasti keliru (biasanya akibat memulihkan peubah kedua dengan integrasi bebas).<br/><strong>Latihan:</strong> Gunakan daftar periksa tiga langkah untuk memvalidasi jawaban Latihan Subbab B: $\mathbf{x}(t) = \frac{3}{5}e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix} + \frac{1}{5}e^{4t}\begin{bmatrix} 2 \\ 3 \end{bmatrix}$ terhadap $\mathbf{x}' = \begin{bmatrix} 1 &amp; 2 \\ 3 &amp; 2 \end{bmatrix}\mathbf{x}$ dengan $\mathbf{x}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.<br/><strong>Kunci:</strong> (1) Turunan $x'(t) = -\frac{3}{5}e^{-t} + \frac{8}{5}e^{4t}$ sama dengan $x + 2y = (\frac{3}{5} - \frac{6}{5})e^{-t} + (\frac{2}{5} + \frac{6}{5})e^{4t}$, dan $y'(t) = \frac{3}{5}e^{-t} + \frac{12}{5}e^{4t}$ sama dengan $3x + 2y$; (2) Di $t=0$: $x(0) = \frac{3}{5} + \frac{2}{5} = 1$, $y(0) = -\frac{3}{5} + \frac{3}{5} = 0$; (3) Jumlah konstanta bebas $0$ untuk MNA. Valid 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke jembatan kalkulus variasi Bab 17. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, latihan gabungan formulasi dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu persamaan sehingga kekeliruan pada persamaan lain terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Jembatan Menuju Kalkulus Variasi dan Pemodelan Lanjutan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar kaitan antar bidang. Perhitungan variasi secara rinci tidak dilakukan pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan sistem dinamis dengan pertanyaan optimalitas yang dibahas pada Buku 38 dan pemodelan lanjutan pada Buku 40.</p>

  <details>
  <summary><h3>A. Pertanyaan dinamika dan pertanyaan optimalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pertanyaan dinamika dari pertanyaan optimalitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagaimana berubah</li>
    <li>Bagaimana sebaiknya</li>
    <li>Kaitan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan dinamika menanyakan bagaimana keadaan berubah menurut waktu, sedangkan pertanyaan optimalitas menanyakan lintasan mana yang terbaik menurut suatu ukuran. Keduanya terkait karena lintasan yang dibandingkan biasanya memenuhi aturan dinamika tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masalah dinamika memprediksi lintasan $x(t)$ dari aturan laju $\mathbf{x}' = \mathbf{F}(t, \mathbf{x})$ dan syarat awal, sedangkan masalah optimalitas mencari fungsi kendali atau kurva yang meminimumkan/memaksimumkan suatu fungsional $J[x]$.</p>
<ol>
<li>Rumuskan pertanyaan masalah secara eksplisit.</li>
<li>Bedakan apakah tujuannya mendeskripsikan evolusi keadaan (dinamika) atau memilih lintasan terbaik dari banyak kemungkinan (optimalitas).</li>
<li>Pastikan setiap lintasan kandidat pada masalah optimalitas tetap memenuhi aturan dinamika sistemnya.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menanyakan populasi $x(10)$ pada model pemangsa-mangsa adalah pertanyaan dinamika; menanyakan jadwal panen $u(t)$ agar hasil panen total maksimum adalah optimalitas.<br/><strong>Latihan:</strong> Golongkan pertanyaan berikut sebagai dinamika atau optimalitas: "Tentukan bentuk lintasan luncur benda di bawah gravitasi agar waktu tempuh dari titik A ke titik B paling singkat."<br/><strong>Kunci:</strong> Termasuk masalah <strong>optimalitas</strong> (masalah brakistokron klasik dalam Kalkulus Variasi, Buku 38) karena mencari kurva yang meminimumkan fungsional waktu tempuh di antara semua kurva yang mungkin.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kendali optimal; pembedaan pertanyaan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh analisis sistem dan membuka kaitan ke Buku 38. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Dynamics and Optimization</em>, kaitan sistem dengan pertanyaan optimalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua pertanyaan itu sama sehingga lintasan terbaik dipilih tanpa memeriksa aturan dinamikanya.</p>

  </details>

  <details>
  <summary><h3>B. Ukuran yang hendak dioptimalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan ukuran yang hendak dioptimalkan pada suatu persoalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang lintasan</li>
    <li>Waktu tempuh</li>
    <li>Biaya atau hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran yang dioptimalkan dapat berupa panjang lintasan, waktu tempuh, atau gabungan biaya dan hasil. Perumusan ukuran itu menentukan bentuk soal variasi yang disusun pada Buku 38.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran kinerja (fungsional tujuan) dalam kalkulus variasi dan kendali optimal umumnya berbentuk integral sepanjang lintasan $J[y] = \int_{a}^{b} L(t, y(t), y'(t))\,dt$.</p>
<ol>
<li>Tentukan besaran total yang hendak diminimumkan atau dimaksimumkan (waktu, energi, biaya, atau panjang).</li>
<li>Nyatakan laju akumulasi per satuan waktu atau panjang sebagai integran $L$.</li>
<li>Periksa konsistensi satuan hasil integral $J$.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Waktu tempuh sepanjang lintasan $(x, y(x))$ berkecepatan $v(x, y)$ dirumuskan sebagai integral $T = \int_{x_1}^{x_2} \frac{\sqrt{1 + (y')^2}}{v(x, y)}\,dx$.<br/><strong>Latihan:</strong> Rumuskan ukuran fungsional biaya total $B[x]$ jika biaya per satuan waktu pada suatu lintasan adalah $c_1 x(t)^2 + c_2 (x'(t))^2$ selama selang waktu $[0, T]$.<br/><strong>Kunci:</strong> $B[x] = \int_{0}^{T} \left[c_1 x(t)^2 + c_2 (x'(t))^2\right]dt$, dengan integran berdimensi biaya per satuan waktu sehingga hasil integral berdimensi biaya total.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan persamaan Euler-Lagrange; perumusan ukuran yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan bahan Buku 38. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), catatan soal optimasi lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Merumuskan ukuran dengan satuan campuran sehingga hasil optimalnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Dari sistem ke kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana sistem dinamis menjadi kendala pada soal optimalitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala dinamika</li>
    <li>Kebolehan lintasan</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dinamis membatasi lintasan yang boleh dibandingkan sehingga menjadi kendala pada soal optimalitas. Lintasan yang melanggar sistemnya tidak boleh ikut dibandingkan meskipun nilainya tampak lebih baik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam optimasi dinamis (jembatan ke kendali optimal), sistem persamaan diferensial $\mathbf{x}'(t) = \mathbf{F}(t, \mathbf{x}(t), \mathbf{u}(t))$ bertindak sebagai persamaan kendala yang wajib dipenuhi setiap lintasan layak.</p>
<ol>
<li>Tuliskan sistem dinamika sebagai persamaan kendala diferensial $\mathbf{x}' = \mathbf{F}(t, \mathbf{x}, \mathbf{u})$.</li>
<li>Saring lintasan atau kebijakan kendali yang melanggar kendala dinamika atau batas fisis (misal $x \ge 0$).</li>
<li>Bandingkan nilai fungsional tujuan hanya di antara lintasan yang layak (<em>feasible</em>).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Lintasan populasi yang memprediksi $x(t)$ meningkat tanpa makanan padahal tidak memenuhi $x' = x(2 - y)$ tidak boleh dipilih sebagai solusi optimal.<br/><strong>Latihan:</strong> Pada sistem dua tangki $Q_A' = -0,05Q_A + 0,05Q_B,\; Q_B' = 0,05Q_A - 0,05Q_B$ dengan $Q_A(0)=10, Q_B(0)=0$, periksa apakah lintasan $Q_A(t) = 10, Q_B(t) = 5$ merupakan lintasan layak.<br/><strong>Kunci:</strong> Tidak layak, karena tidak memenuhi $Q_A' = 0$ sedangkan ruas kanan $-0,05(10) + 0,05(5) = -0,25 \neq 0$ (juga melanggar kekekalan massa total $10 + 0 = 10 \neq 15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas pada soal kendali; kendala dinamika yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi kaitan utama. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), catatan kaitan sistem dinamis dengan optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan lintasan yang tidak memenuhi sistem sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan lanjutan dan pilihan tingkat kerumitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kerumitan model yang sesuai dengan pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model sederhana</li>
    <li>Model rinci</li>
    <li>Biaya analisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model yang lebih rinci dapat menjawab lebih banyak pertanyaan, tetapi menuntut lebih banyak data dan analisis. Pilihan tingkat kerumitan ditentukan oleh pertanyaan yang hendak dijawab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan tingkat kerumitan model menyeimbangkan kesederhanaan analitik dengan kecukupan mekanisme untuk menjawab pertanyaan spesifik (prinsip parsimoni/pisau Occam).</p>
<ol>
<li>Nyatakan pertanyaan utama yang harus dijawab oleh model.</li>
<li>Bandingkan model sederhana (misal 2–3 persamaan otonom) dengan model yang diperkaya (lebih banyak kompartemen/parameter).</li>
<li>Pilih model paling sederhana yang masih memuat mekanisme penentu jawaban.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menjawab apakah dua spesies bisa koeksistensi secara kualitatif cukup dengan model dua persamaan otonom tanpa menambahkan struktur usia.<br/><strong>Latihan:</strong> Pilih tingkat kerumitan yang tepat jika pertanyaan riset adalah: "Kapan puncak kasus terinfeksi terjadi dan apakah $R_0 > 1$ pada wabah penyakit menular dengan kekebalan permanen?"<br/><strong>Kunci:</strong> Model SIR tiga kompartemen dasar sudah memadai dan paling hemat, karena langsung memuat $R_0 = \frac{\beta N}{\gamma}$ dan syarat puncak $S = \frac{\gamma}{\beta}$ tanpa perlu menambah kompartemen usia atau spasial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan model secara kuantitatif; pilihan wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menyiapkan Buku 40. Sumber: Paul's Online Math Notes, <em>Differential Equations — Modeling</em>, catatan pemodelan lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model paling rinci meskipun pertanyaannya sederhana sehingga datanya tidak tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Hal yang belum tercakup pada buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hal yang belum tercakup dan di mana dibahas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teori sistem lanjut</li>
    <li>Kalkulus variasi</li>
    <li>Pemodelan terapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini belum mencakup teori sistem tingkat lanjut, kalkulus variasi, dan pemodelan terapan yang lebih luas. Ketiganya dibahas pada cabang Persamaan Diferensial, Buku 38, dan Buku 40.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kelanjutan keilmuan memisahkan capaian buku ini (formulasi sistem, pelinearan, bidang fase, dan sistem linear $2\times 2$) dari topik lanjutan di Buku 38 dan cabang Persamaan Diferensial Lanjutan.</p>
<ol>
<li>Inventarisasi metode yang sudah dikuasai dari Buku 37.</li>
<li>Identifikasi batas masalah yang belum terjawab (optimasi fungsional, sistem $n \ge 3$ defektif umum, siklus batas tak linear, bifurkasi).</li>
<li>Petakan tiap topik lanjutan ke rujukan buku berikutnya (Buku 38 untuk Kalkulus Variasi; cabang Persamaan Diferensial untuk kestabilan Lyapunov dan bifurkasi).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pencarian kurva optimal lintasan tercepat dilanjutkan pada Buku 38 (<em>Kalkulus Variasi</em>), sedangkan teorema Poincare-Bendixson dan bifurkasi pada cabang Persamaan Diferensial Lanjutan.<br/><strong>Latihan:</strong> Petakan ke mana pembaca harus melangkah jika ingin mempelajari: (1) penentuan kurva minimum fungsional integral dan (2) bukti kestabilan global sistem tak linear dengan fungsi Lyapunov.<br/><strong>Kunci:</strong> (1) Ke <strong>Buku 38 (Kalkulus Variasi)</strong>; (2) Ke buku lanjutan pada cabang <strong>Persamaan Diferensial</strong> (analisis kestabilan sistem tak linear dan metode Lyapunov).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak merinci isi buku lain; kaitannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke studi kasus Bab 18. Sumber: MIT OpenCourseWare 18.03SC, <em>Notes: Dynamics and Optimization</em>, kaitan sistem dengan pertanyaan optimalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap buku ini sudah mencakup seluruh persoalan sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Menganalisis Sistem Model Interaktif</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu sistem dengan parameter yang diberikan. Perbandingan beberapa rancangan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu analisis lengkap sistem interaksi dua peubah, dari formulasi sampai simpulan kualitatif beserta verifikasinya.</p>

  <details>
  <summary><h3>A. Merumuskan sistem studi kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan sistem studi kasus dari data yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data parameter</li>
    <li>Besaran yang dicari</li>
    <li>Asumsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perumusan dimulai dengan mendaftar parameter, menetapkan besaran yang dicari, dan menuliskan asumsi. Asumsi menentukan batas keberlakuan simpulan akhirnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Studi kasus dimulai dengan merumuskan model $\mathbf{x}' = \mathbf{F}(\mathbf{x})$, menetapkan parameter positif, mendefinisikan besaran target, dan mencatat asumsi penyederhanaan secara eksplisit.</p>
<ol>
<li>Daftar seluruh parameter model beserta satuannya.</li>
<li>Tetapkan pertanyaan analisis (kualitatif/kuantitatif) dan kondisi awalnya.</li>
<li>Tuliskan asumsi penyederhanaan serta sistem persamaan diferensialnya secara lengkap.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Studi kasus pemangsa-mangsa $x' = x(2 - y),\; y' = y(x - 1)$ dirumuskan untuk menentukan apakah kedua populasi bertahan pada $(x_0, y_0) = (1,5; 1)$ dengan asumsi lingkungan homogen.<br/><strong>Latihan:</strong> Pada rumusan studi kasus di atas, tentukan besaran apa saja yang harus dicari jika tujuannya mengetahui perilaku jangka panjang dari kondisi awal $(1,5; 1)$.<br/><strong>Kunci:</strong> Perlu dicari: (1) seluruh titik keseimbangan, (2) klasifikasi kestabilan tiap titik melalui pelinearan, (3) besaran konservasi $H(x, y)$ yang melalui $(1,5; 1)$ untuk memastikan lintasan tertutup, serta (4) interpretasi biologis batas minimum-maksimum populasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian parameter; nilai tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi langkah pertama studi kasus. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, contoh analisis sistem interaktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan simpulan tanpa menyebut asumsi sehingga batasnya kabur.</p>

  </details>

  <details>
  <summary><h3>B. Mencari titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari semua titik keseimbangan sistem studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik sepele</li>
    <li>Titik hidup bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian titik keseimbangan menuntut penetapan kedua turunan sama dengan nol, lalu penyaringan titik yang bermakna. Titik sepele dan titik hidup bersama harus sama-sama didaftar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap kedua studi kasus menemukan seluruh titik keseimbangan $\mathbf{x}^*$ dari $\mathbf{F}(\mathbf{x}^*) = \mathbf{0}$ dan menyaringnya sesuai domain fisis $x, y \ge 0$.</p>
<ol>
<li>Tetapkan $x' = 0$ dan $y' = 0$.</li>
<li>Selesaikan semua cabang faktorisasi secara aljabar.</li>
<li>Plot semua titik yang berada di kuadran non-negatif pada bidang fase.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Model $x' = x(2 - y),\; y' = y(x - 1)$ menghasilkan dua titik keseimbangan di kuadran pertama: $(0, 0)$ dan $(1, 2)$.<br/><strong>Latihan:</strong> Temukan seluruh titik keseimbangan tak negatif untuk studi kasus model kompetisi $x' = x(3 - x - 2y)$ dan $y' = y(2 - y - x)$.<br/><strong>Kunci:</strong> Diperoleh tepat empat titik keseimbangan tak negatif: $(0, 0)$ (punah total), $(3, 0)$ ($x$ dominan), $(0, 2)$ ($y$ dominan), dan $(1, 1)$ (koeksistensi).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik di luar kuadran positif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: MIT OpenCourseWare 18.03SC, <em>Case Studies</em>, analisis lengkap sistem dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan titik sepele sehingga bidang fasenya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>C. Mengklasifikasikan tiap titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan tiap titik keseimbangan melalui pelinearan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Nilai karakteristik</li>
    <li>Pusat dan pelana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik diklasifikasikan dengan melinearkan sistemnya di titik itu dan menghitung nilai karakteristik matriksnya. Nilai imajiner murni menandakan pusat pada pendekatan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap ketiga studi kasus mengklasifikasikan setiap titik keseimbangan $\mathbf{x}^*$ dengan menghitung nilai karakteristik matriks Jacobi $J(\mathbf{x}^*)$.</p>
<ol>
<li>Hitung matriks Jacobi umum $J(x, y)$.</li>
<li>Evaluasi $J(\mathbf{x}^*)$ untuk setiap titik keseimbangan yang ditemukan.</li>
<li>Hitung nilai karakteristik $\lambda_1, \lambda_2$ dan golongkan masing-masing titik (pusat, pelana, simpul, atau spiral).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada $x' = x(2 - y),\; y' = y(x - 1)$, $J(1, 2) = \begin{bmatrix} 0 &amp; -1 \\ 2 &amp; 0 \end{bmatrix}$ memiliki $\lambda = \pm i\sqrt{2}$ (pusat).<br/><strong>Latihan:</strong> Klasifikasikan titik $(0, 0)$ pada model yang sama ($x' = x(2 - y),\; y' = y(x - 1)$) menggunakan matriks Jacobi.<br/><strong>Kunci:</strong> $J(0, 0) = \begin{bmatrix} 2 &amp; 0 \\ 0 &amp; -1 \end{bmatrix}$ memiliki $\lambda_1 = 2 > 0$ dan $\lambda_2 = -1 < 0$, sehingga $(0, 0)$ adalah <strong>titik pelana</strong> (tak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dipakai sebagai petunjuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kestabilan Bab 7. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §4.6 studi kasus sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.</p>

  </details>

  <details>
  <summary><h3>D. Menggambar bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar bidang fase sistem studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ditandai</li>
    <li>Arah lintasan</li>
    <li>Daerah tarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar bidang fase memuat semua titik keseimbangan, beberapa lintasan dengan arah panah, dan daerah tarikan bila ada. Gambar itu dipakai untuk memeriksa hasil klasifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap keempat studi kasus menyusun potret bidang fase lengkap dari gabungan titik keseimbangan, <em>nullcline</em>, arah vektor di sumbu/kuadran, dan kurva trajektori.</p>
<ol>
<li>Plot titik keseimbangan beserta sifatnya dan gambar garis <em>nullcline</em> ($x'=0, y'=0$).</li>
<li>Tentukan arah panah pada tiap wilayah yang terbagi oleh <em>nullcline</em>.</li>
<li>Sketsa trajektori wakil di sekitar setiap titik dan pastikan konsisten dengan hasil pelinearan.</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Bidang fase $x' = x(2 - y),\; y' = y(x - 1)$ menampilkan pelana di $(0, 0)$ (sumbu-$x$ keluar, sumbu-$y$ masuk) dan keluarga lintasan tertutup berarah berlawanan jarum jam mengelilingi pusat $(1, 2)$.<br/><strong>Latihan:</strong> Uraikan unsur utama gambar bidang fase untuk studi kasus model kompetisi $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$.<br/><strong>Kunci:</strong> Bidang fase kuadran pertama memuat dua titik simpul menarik $(3, 0)$ dan $(0, 2)$, titik pelana $(1, 1)$ di persimpangan dua <em>nullcline</em> $x + 2y = 3$ dan $x + y = 2$, serta kurva <em>separatrix</em> melalui $(0, 0)$ dan $(1, 1)$ yang membagi wilayah tarikan antara $(3, 0)$ dan $(0, 2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan bidang fase Bab 5. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §17.1 contoh terapan lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lintasan yang berpotongan sehingga gambarnya tidak sesuai sistem.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil dan menyusun simpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil studi kasus dan menyusun simpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberlangsungan keadaan</li>
    <li>Ketergantungan awal</li>
    <li>Batas simpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan studi kasus menyebutkan keadaan yang bertahan, ketergantungannya pada keadaan awal, dan batas keberlakuannya. Pada model dengan pusat, keadaan yang bertahan bergantung pada titik awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap penutup studi kasus mensintesis temuan matematis menjadi kesimpulan terapan yang menjawab pertanyaan awal, menjelaskan ketergantungan kondisi awal, dan menyatakan batas berlakunya asumsi model.</p>
<ol>
<li>Hubungkan klasifikasi kestabilan dan bidang fase dengan keberlangsungan jangka panjang sistem.</li>
<li>Jelaskan kepekaan hasil terhadap pemilihan titik awal $(x_0, y_0)$.</li>
<li>Tutup dengan batasan asumsi model (misal kestabilan pusat pada Lotka-Volterra peka terhadap gangguan kecil).</li>
</ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada model Lotka-Volterra $x' = x(2 - y),\; y' = y(x - 1)$, kedua populasi berosilasi periodik selamanya di sekitar $(1, 2)$ dengan amplitudo bergantung pada $(x_0, y_0)$, namun model mengabaikan daya dukung lingkungan.<br/><strong>Latihan:</strong> Susun simpulan terapan lengkap untuk studi kasus model kompetisi $x' = x(3 - x - 2y),\; y' = y(2 - y - x)$.<br/><strong>Kunci:</strong> Kedua spesies tidak dapat hidup berdampingan secara stabil karena titik koeksistensi $(1, 1)$ bersifat pelana; hasil jangka panjang selalu berakhir pada dominasi satu spesies saja ($(3, 0)$ atau $(0, 2)$) bergantung pada posisi awal $(x_0, y_0)$ relatif terhadap <em>separatrix</em>, dengan catatan model mengasumsikan lingkungan konstan tanpa migrasi atau gangguan acak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan pengelolaan; simpulan pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan seluruh Buku 37. Sumber: Paul's Online Math Notes, <em>Differential Equations — Systems of DEs</em>, contoh analisis sistem interaktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu keadaan selalu bertahan padahal modelnya bergantung pada keadaan awal.</p>

  </details>

</details>
<hr/>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Blanchard, P., Devaney, R. L., &amp; Hall, G. R. (2012). <em>Differential Equations</em> (4th ed.). Brooks/Cole, Cengage Learning.</li>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed., Bab 7 &amp; Bab 9). John Wiley &amp; Sons.</li>
  <li>Dawkins, P. (t.t.). <em>Differential Equations — Systems of Differential Equations &amp; Modeling</em>. Paul's Online Math Notes, Lamar University. <a href="https://tutorial.math.lamar.edu/classes/de/systemsde.aspx">https://tutorial.math.lamar.edu/classes/de/systemsde.aspx</a></li>
  <li>Mattuck, A., Miller, H., Orloff, J., &amp; Lewis, J. (2011). <em>18.03SC Differential Equations: Unit III — Linear Systems, Phase Portraits &amp; Nonlinear Systems</em>. MIT OpenCourseWare. <a href="https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/">https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/</a></li>
  <li>Stewart, J., Clegg, D. K., &amp; Watson, S. (2021). <em>Calculus: Early Transcendentals</em> (9th ed., Bab 17.1). Cengage Learning.</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em> (Bab 4: Differential Equations). OpenStax. <a href="https://assets.openstax.org/oscms-prodcms/media/documents/calculus-volume-2_-_WEB.pdf">https://assets.openstax.org/oscms-prodcms/media/documents/calculus-volume-2_-_WEB.pdf</a></li>
</ul>
