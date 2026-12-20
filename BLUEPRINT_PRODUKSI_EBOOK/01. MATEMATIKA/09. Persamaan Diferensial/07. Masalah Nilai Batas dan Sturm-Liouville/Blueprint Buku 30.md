<h1>Teori Sturm-Liouville: Bentuk Standar dan Kriteria Eigen</h1>

<p><strong>Bidang:</strong> 01. Matematika &nbsp;|&nbsp; <strong>Cabang:</strong> 09. Persamaan Diferensial &nbsp;|&nbsp; <strong>Rumpun:</strong> 07. Masalah Nilai Batas dan Sturm-Liouville &nbsp;|&nbsp; <strong>Buku:</strong> 30</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas secara mendalam bentuk standar Sturm-Liouville, persamaan adjoin dan faktor pengintegrasi, kriteria nilai eigen (kenyataan, ketunggalan, kesederhanaan, ketaknegatifan, osilasi, dan asimtotika), serta peran fungsi berat dalam ruang Hilbert berbobot $L_w^2(a,b)$. Masalah nilai eigen dasar (contoh awal dan separasi variabel) menjadi milik Buku 29; aplikasi ortogonalitas fungsi spesial (Legendre, Bessel, Hermite, Laguerre) menjadi milik rumpun 03; sedangkan penerapan pada persamaan Laplace menjadi milik rumpun 08.</p>

<h2>Daftar Bab Buku 30</h2>

<ol>
  <li>Bab 1: Gagasan bentuk Sturm-Liouville</li>
  <li>Bab 2: Operator linear orde dua dan bentuk swaadjoin</li>
  <li>Bab 3: Persamaan adjoin formal dan faktor pengintegralan</li>
  <li>Bab 4: Identitas Lagrange dan rumus batas Green</li>
  <li>Bab 5: Transformasi ke bentuk standar dan fungsi berat</li>
  <li>Bab 6: Klasifikasi masalah: reguler, periodik, dan singular</li>
  <li>Bab 7: Syarat batas swaadjoin terpisah</li>
  <li>Bab 8: Syarat batas periodik dan kopel</li>
  <li>Bab 9: Ruang fungsi berbobot dan hasil kali dalam</li>
  <li>Bab 10: Kriteria realitas dan keterbatasan nilai eigen</li>
  <li>Bab 11: Ortogonalitas fungsi eigen terhadap fungsi berat</li>
  <li>Bab 12: Kesederhanaan dan multiplisitas nilai eigen</li>
  <li>Bab 13: Hasil bagi Rayleigh dan batas nilai eigen</li>
  <li>Bab 14: Sifat osilasi, pemisahan, dan jumlah akar</li>
  <li>Bab 15: Ekspansi deret eigen dan alternatif Fredholm</li>
  <li>Bab 16: Pengantar masalah Sturm-Liouville singular</li>
  <li>Bab 17: Transformasi Liouville dan studi kasus terpadu</li>
  <li>Bab 18: Sintesis alur kerja audit dan laporan verifikasi</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan bentuk Sturm-Liouville</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka buku Teori Sturm-Liouville: Bentuk Standar dan Kriteria Eigen (Bidang Matematika, cabang Persamaan Diferensial, rumpun 07. Masalah Nilai Batas dan Sturm-Liouville). Bab ini memotivasi bentuk standar dari masalah fisis tak seragam, merinci anatomi koefisien dan syarat keteraturan, serta memetakan keseluruhan alur buku.</p>

  <details>
  <summary><h3>A. Mengapa batang tak seragam memerlukan bentuk Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami motivasi fisis di balik operator Sturm-Liouville dengan menurunkan persamaan spasial difusi panas pada batang satu dimensi berkonduktivitas dan massa jenis tak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas termal $K_0(x)$ dan kapasitas kalor $c(x)\rho(x)$ yang berubah terhadap posisi</li>
    <li>Pemisahan variabel dari persamaan panas tak seragam menuju masalah nilai eigen ruang</li>
    <li>Identifikasi alami koefisien $p(x)=K_0(x)$, $q(x)$, dan fungsi berat $w(x)=c(x)\rho(x)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan panas satu dimensi tak seragam berbentuk $c(x)\rho(x)\,\frac{\partial u}{\partial t} = \frac{\partial}{\partial x}\!\left(K_0(x)\frac{\partial u}{\partial x}\right) - h(x)u$, dengan $K_0(x)&gt;0$ sebagai konduktivitas termal, $c(x)\rho(x)&gt;0$ kapasitas kalor volumetrik, dan $h(x)\ge 0$ koefisien rugi panas lateral. Setelah substitusi $u(x,t)=y(x)T(t)$ diperoleh persamaan spasial Sturm-Liouville standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $u(x,t)=y(x)T(t)$ sehingga $\frac{T'(t)}{T(t)} = \frac{(K_0 y')' - hy}{c\rho\,y} = -\lambda$.</li>
    <li>Langkah 2: susun ulang menjadi $-\frac{d}{dx}\!\left(p(x)\frac{dy}{dx}\right) + q(x)y = \lambda w(x)y$, dengan $p(x)=K_0(x)$, $q(x)=h(x)$, dan $w(x)=c(x)\rho(x)$.</li>
    <li>Langkah 3: periksa syarat fisis kepositifan $p(x)&gt;0$, $w(x)&gt;0$, dan $q(x)\ge 0$ pada selang tertutup $[a,b]$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk batang dengan $K_0(x)=1+x$, $h(x)=0$, dan $c(x)\rho(x)=2$ pada $[0,1]$, persamaan spasialnya adalah $-((1+x)y')' = 2\lambda y$. Uji substitusi pada $y(x)=\ln(1+x)$ memberi $(1+x)y'=1$ sehingga $((1+x)y')'=0$ (nilai eigen $\lambda=0$ bila syarat batas cocok).</li>
    <li>Latihan: turunkan persamaan spasial untuk $K_0(x)=e^x$, $h(x)=3$, dan $c(x)\rho(x)=e^{2x}$ pada $[0,2]$, lalu identifikasi $p(x)$, $q(x)$, dan $w(x)$ secara eksplisit.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menurunkan bentuk spasial Sturm-Liouville dari motivasi fisis; penyelesaian deret waktu lengkap dan penerapan persamaan panas atau Laplace menjadi milik rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk utama Buku 30 yang memperluas masalah eigen konstan pada Buku 29 ke koefisien variabel $p(x), q(x), w(x)$, dan menjadi fondasi untuk bentuk swaadjoin di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca sering mengeluarkan $K_0(x)$ dari dalam turunan sehingga menulis $K_0(x)y''$, padahal aturan rantai menghasilkan $K_0(x)y'' + K_0'(x)y'$ yang merusak simetri fisik fluks kalor.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Anatomi bentuk standar Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali secara tepat struktur, tanda, dan peran setiap komponen pada persamaan diferensial Sturm-Liouville bentuk standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baku $-[p(x)y']' + q(x)y = \lambda w(x)y$ serta padanan konvensi $[p(x)y']' + [q(x) + \lambda w(x)]y = 0$</li>
    <li>Peran koefisien utama $p(x)$, potensial $q(x)$, parameter spektral $\lambda$, dan fungsi berat $w(x)$</li>
    <li>Konversi tanda antara konvensi buku teks agar tanda nilai eigen $\lambda$ konsisten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk standar Sturm-Liouville (konvensi positif) dinyatakan sebagai $L[y] := -\frac{d}{dx}\!\left[p(x)\frac{dy}{dx}\right] + q(x)y = \lambda w(x)y$ pada selang $[a,b]$. Pada konvensi alternatif Zettl maupun Boyce-DiPrima, tanda negatif pada turunan dapat diletakkan bersama $\lambda w(x)$ sehingga $[p(x)y']' + [\lambda w(x) - q(x)]y = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kelompokkan seluruh suku yang memuat $\lambda$ ke ruas kanan sebagai $\lambda w(x)y$.</li>
    <li>Langkah 2: pastikan turunan kedua dan pertama tergabung menjadi $-\frac{d}{dx}[p(x)y']$ dengan $p(x)&gt;0$ pada $(a,b)$.</li>
    <li>Langkah 3: verifikasi konvensi tanda: bila ditulis $[py']' + (q_{alt}+\lambda w)y=0$, maka $q(x) = -q_{alt}(x)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: persamaan $2y'' + 2x^{-1}y' + (\lambda x^{-1} - 4)y = 0$ dikalikan $\frac{x}{2}$ memberi $xy'' + y' + (\frac{\lambda}{2} - 2x)y = 0$, atau $-[xy']' + 2xy = \frac{\lambda}{2}y$. Maka $p(x)=x$, $q(x)=2x$, dan $w(x)=\frac{1}{2}$.</li>
    <li>Latihan: ubah persamaan $[e^{-x}y']' + [3e^{-x} + \lambda e^{x}]y = 0$ ke konvensi $-[py']' + qy = \lambda wy$ dan catat tanda $q(x)$ secara tepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas proses umum penemuan faktor pengintegralan bagi persamaan sembarang $a_0(x)y''+a_1(x)y'+a_2(x)y+\lambda a_3(x)y=0$, yang dibahas tuntas pada Bab 3 dan Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai motivasi fisik dari Subbab 1A dan menjadi acuan notasi baku bagi seluruh bab Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik tanda $q(x)$ saat memindahkan suku dari ruas kiri ke ruas kanan, yang menyebabkan batas bawah nilai eigen bergeser berlawanan arah.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan masalah eigen dasar dan masalah Sturm-Liouville umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara jernih kasus koefisien konstan pada Buku 29 dari masalah Sturm-Liouville umum yang melibatkan fungsi $p(x)$, $q(x)$, dan $w(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi $p(x)=1$, $q(x)=0$, $w(x)=1$ kembali ke persamaan $y''+\lambda y=0$</li>
    <li>Bagaimana bobot $w(x)\ne 1$ mengubah definisi ortogonalitas fungsi eigen</li>
    <li>Dampak koefisien variabel terhadap bentuk eksplisit solusi dan analisis kualitatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah eigen dasar $y''+\lambda y=0$ merupakan kasus khusus Sturm-Liouville dengan $p(x)\equiv 1$, $q(x)\equiv 0$, dan $w(x)\equiv 1$. Pada kasus umum, solusi jarang berupa sinus-kosinus sederhana, sehingga sifat spektral diturunkan dari struktur operator, bukan dari rumus solusi tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: bandingkan tabel koefisien $(p,q,w)$ antara masalah dasar dan masalah umum.</li>
    <li>Langkah 2: ganti hasil kali dalam standar $\int_a^b f(x)g(x)\,dx$ menjadi hasil kali dalam berbobot $\int_a^b f(x)g(x)w(x)\,dx$.</li>
    <li>Langkah 3: terapkan uji teori (realitas, ortogonalitas, osilasi) tanpa mengharuskan solusi tertutup.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $-y''=\lambda y$ pada $[0,\pi]$ dengan $y(0)=y(\pi)=0$, fungsi eigen $\sin(nx)$ ortogonal terhadap $w(x)=1$. Pada $-(xy')'=\lambda x^{-1}y$ di $[1,e]$ dengan $y(1)=y(e)=0$, fungsi eigen $y_n(x)=\sin(n\pi\ln x)$ ortogonal terhadap $w(x)=x^{-1}$, bukan terhadap $w(x)=1$.</li>
    <li>Latihan: periksa secara numerik bahwa $\int_1^e \sin(\pi\ln x)\sin(2\pi\ln x)\,dx \ne 0$, tetapi $\int_1^e \sin(\pi\ln x)\sin(2\pi\ln x)\,x^{-1}\,dx = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penyelesaian dasar $y''+\lambda y=0$ secara rinci karena teknik tersebut menjadi cakupan Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 29 sebagai batu loncatan langsung ke kerangka umum Bab 1D–1F dan ruang berbobot pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Banyak pembaca tetap menguji $\int_a^b y_m(x)y_n(x)\,dx=0$ tanpa mengalikan dengan $w(x)$, lalu keliru menyimpulkan fungsi eigen gagal ortogonal.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Peran parameter spektral dan syarat batas dalam seleksi solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pasangan operator diferensial dan syarat batas bersama-sama menentukan himpunan nilai eigen $\{\lambda_n\}$ dan fungsi eigen $\{y_n\}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan solusi trivial $y(x)\equiv 0$ dari fungsi eigen nontrivial</li>
    <li>Interaksi linearitas operator dan homogenitas syarat batas</li>
    <li>Konsep spektrum diskret untuk masalah reguler pada selang terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $\lambda \in \mathbb{C}$ disebut nilai eigen masalah Sturm-Liouville bila terdapat fungsi nontrivial $y(x)\not\equiv 0$ yang memenuhi persamaan diferensial sekaligus seluruh syarat batas homogen yang diberikan. Fungsi $y$ tersebut disebut fungsi eigen yang bersesuaian dengan $\lambda$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pastikan syarat batas bersifat homogen; syarat batas tak homogen menghasilkan masalah nilai batas biasa, bukan masalah eigen.</li>
    <li>Langkah 2: cari solusi umum $y(x;\lambda)=c_1\phi_1(x;\lambda)+c_2\phi_2(x;\lambda)$ atau uji bentuk kuadrat.</li>
    <li>Langkah 3: bentuk determinan sistem batas $\Delta(\lambda)=0$ untuk memperoleh persamaan karakteristik nilai eigen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0$ dan $y'(1)=0$, solusi nontrivial hanya ada jika $\cos\sqrt{\lambda}=0$, sehingga $\lambda_n = \left(n-\frac{1}{2}\right)^2\pi^2$ untuk $n=1,2,3,\dots$ (misalnya $\lambda_1 = \frac{\pi^2}{4} \approx 2{,}4674$).</li>
    <li>Latihan: tunjukkan bahwa mengganti syarat batas menjadi $y(0)=1, y'(1)=0$ mengubah masalah menjadi tak homogen sehingga kelipatan skalar solusi tidak lagi menjadi solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci klasifikasi syarat batas terpisah, periodik, dan kopel disimpan pada Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi anatomi operator di Subbab 1B dan menyiapkan konsep himpunan nilai eigen untuk kriteria realitas di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan $\lambda$ yang hanya menghasilkan $c_1=c_2=0$ sebagai nilai eigen karena lupa menguji keberadaan solusi nontrivial.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Domain operator, keteraturan koefisien, dan keterdiferensialan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat kehalusan minimal bagi koefisien $p(x), q(x), w(x)$ dan fungsi kandidat $y(x)$ agar ekspresi Sturm-Liouville bermakna secara klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $p \in C^1([a,b])$, $q, w \in C([a,b])$, serta $p(x)&gt;0, w(x)&gt;0$</li>
    <li>Pengertian kuasi-turunan $p(x)y'(x)$ dalam teori modern Zettl</li>
    <li>Domain klasik $D(L) = \{y \in C^2([a,b]) \mid B_1(y)=B_2(y)=0\}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rumusan klasik, koefisien disyaratkan $p \in C^1([a,b])$, $p(x)&gt;0$, $q \in C([a,b])$, $w \in C([a,b])$, dan $w(x)&gt;0$ untuk semua $x\in[a,b]$. Dalam rumusan modern yang lebih lemah (Zettl), cukup $1/p, q, w \in L^1(a,b)$ asalkan kuasi-turunan $py'$ kontinu absolut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa apakah $p(x)$ pernah bernilai nol pada $[a,b]$ atau di titik ujung $a, b$.</li>
    <li>Langkah 2: periksa apakah $w(x)$ bernilai positif tegas di seluruh interior $(a,b)$.</li>
    <li>Langkah 3: verifikasi bahwa fungsi $y(x)$ memiliki turunan kedua kontinu (klasik) atau $y, py' \in AC([a,b])$ (umum).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada persamaan Legendre $-[(1-x^2)y']'=\lambda y$ di $[-1,1]$, $p(x)=1-x^2$ bernilai $0$ di ujung $x=\pm 1$, sehingga masalah ini bukan reguler klasik melainkan singular di kedua ujung.</li>
    <li>Latihan: periksa apakah $p(x)=1+x^2$, $q(x)=|x|$, $w(x)=e^{-x}$ pada $[-1,1]$ memenuhi syarat klasik penuh atau membutuhkan rumusan kuasi-turunan lemah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori titik-limit dan lingkaran-limit (Weyl) pada domain maksimal Hilbert $L^2_w$ dibahas hanya pada tataran pengantar di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat teknis wajib sebelum menurunkan identitas Lagrange di Bab 4 dan klasifikasi reguler/singular di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik nol $p(x)$ di ujung selang membuat seseorang salah menerapkan teorema masalah reguler pada persamaan Legendre atau Bessel.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>F. Peta jalan teori Sturm-Liouville pada Buku 30</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur berpikir menyeluruh dari persamaan orde dua umum menuju kriteria nilai eigen, ortogonalitas berbobot, dan batas osilasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur: bentuk umum $\to$ faktor pengintegralan $\to$ bentuk standar $\to$ syarat batas swaadjoin</li>
    <li>Alur spektral: realitas $\lambda$, ortogonalitas berbobot, kesederhanaan, hasil bagi Rayleigh, dan osilasi</li>
    <li>Batas tegas cakupan buku terhadap Buku 29, rumpun 03, dan rumpun 08</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kerja buku ini terdiri atas tiga pilar: (1) transformasi dan struktur operator swaadjoin (Bab 2–8), (2) geometri ruang berbobot dan kriteria nilai eigen (Bab 9–14), serta (3) ekspansi eigen, pengantar singular, dan sintesis studi kasus (Bab 15–18).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kenali jenis persamaan dan pastikan ia dapat ditulis sebagai bentuk standar Sturm-Liouville.</li>
    <li>Langkah 2: periksa kelas syarat batas (terpisah, periodik, atau kopel) dan status reguler/singular.</li>
    <li>Langkah 3: terapkan teorema kriteria eigen secara berurutan sebelum menghitung hampiran atau ekspansi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk masalah $x^2y'' + 3xy' + (\lambda - 1)y = 0$ pada $[1,2]$ dengan $y(1)=y(2)=0$, alur buku langsung membawa pembaca ke faktor pengintegralan $\mu(x)=x$, bentuk standar $-[x^3y']' + xy = \lambda xy$, kesimpulan reguler, $\lambda_n$ real-sederhana-positif, dan ortogonalitas berbobot $w(x)=x$.</li>
    <li>Latihan: susun diagram alir lima langkah untuk mengklasifikasi sebuah masalah nilai batas orde dua yang baru ditemui.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti analitik lengkap untuk teori operator tak terbatas atau aplikasi persamaan Laplace pada domain dua dimensi (rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi kompas navigasi yang dirujuk kembali pada bab sintesis akhir (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah langsung mencoba menyelesaikan persamaan secara simbolik tanpa terlebih dulu memverifikasi bentuk standar dan status syarat batasnya.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Operator linear orde dua dan bentuk swaadjoin</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengunci definisi operator diferensial linear orde dua, syarat perlu dan cukup keswaadjoinan formal a_0'(x)=a_1(x), uji cepat pada persamaan klasik, serta sifat keunikan faktor pengali.</p>

  <details>
  <summary><h3>A. Operator diferensial linear orde dua umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan operator diferensial linear orde dua beserta sifat superposisi dan ruang fungsinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum $L[y] = a_0(x)y'' + a_1(x)y' + a_2(x)y$</li>
    <li>Bukti linearitas $L[c_1y_1 + c_2y_2] = c_1L[y_1] + c_2L[y_2]$</li>
    <li>Perbedaan operator diferensial formal dan operator yang dilengkapi syarat batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator diferensial linear orde dua formal didefinisikan pada $C^2(I)$ oleh $L[y](x) = a_0(x)y''(x) + a_1(x)y'(x) + a_2(x)y(x)$ dengan $a_0(x)\ne 0$ pada selang terbuka $I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pisahkan koefisien turunan kedua $a_0(x)$, pertama $a_1(x)$, dan orde nol $a_2(x)$.</li>
    <li>Langkah 2: uji linearitas dengan memasukkan kombinasi linear $c_1y_1+c_2y_2$ dan memanfaatkan kelinearan turunan.</li>
    <li>Langkah 3: pasangkan $L$ dengan domain syarat batas $D(L)$ agar operator menjadi terdefinisi penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $L[y] = (1+x^2)y'' - 2xy' + 6y$ adalah operator linear orde dua dengan $a_0=1+x^2$, $a_1=-2x$, $a_2=6$. Uji $L[x^2] = (1+x^2)(2) - 2x(2x) + 6x^2 = 2 + 4x^2$.</li>
    <li>Latihan: tunjukkan bahwa $N[y] = y'' + yy'$ bukan operator linear karena melanggar sifat aditivitas pada $y_1+y_2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operator diferensial biasa orde dua skalar; operator sistem vektor atau orde tinggi dibahas hanya sebagai perbandingan konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi syarat swaadjoin (Subbab 2B) dan konstruksi operator adjoin formal (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Sering kali pembaca menyamakan operator formal $L$ dengan operator swaadjoin tanpa menyertakan syarat batas yang menentukan domain $D(L)$.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Syarat perlu dan cukup bentuk swaadjoin formal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan syarat aljabar $a_1(x) = a_0'(x)$ agar operator diferensial linear orde dua berbentuk swaadjoin formal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi bentuk turunan $[p(x)y']' = p(x)y'' + p'(x)y'$</li>
    <li>Pencocokan koefisien $a_0(x)=p(x)$ dan $a_1(x)=p'(x)$</li>
    <li>Keunggulan komputasi memeriksa $a_0'(x)=a_1(x)$ sebelum memanipulasi persamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator $L[y] = a_0(x)y'' + a_1(x)y' + a_2(x)y$ disebut swaadjoin formal (<em>formally self-adjoint</em>) jika dan hanya jika $a_1(x) = a_0'(x)$ untuk seluruh $x$ pada selang $I$, sehingga $L[y] = [a_0(x)y']' + a_2(x)y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: hitung turunan pertama koefisien tertinggi, yakni $a_0'(x)$.</li>
    <li>Langkah 2: bandingkan dengan $a_1(x)$. Jika $a_1(x)=a_0'(x)$, maka $L$ sudah berbentuk swaadjoin formal.</li>
    <li>Langkah 3: jika $a_1(x)\ne a_0'(x)$, tandai $L$ tidak swaadjoin formal dan lanjutkan ke Bab 3 untuk mencari faktor pengintegralan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: periksa $L[y] = x^2 y'' + 2x y' - 6y$. Karena $a_0(x)=x^2 \Rightarrow a_0'(x)=2x=a_1(x)$, operator sudah swaadjoin formal dan dapat ditulis $L[y]=[x^2y']' - 6y$.</li>
    <li>Latihan: periksa apakah $L[y] = (1-x^2)y'' - xy' + \lambda y$ (Chebyshev) sudah swaadjoin formal. (Jawaban: belum, karena $a_0'=-2x \ne -x=a_1$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas keswaadjoinan formal ekspresi diferensial; keswaadjoinan penuh pada ruang Hilbert mensyaratkan kondisi batas simetris (Bab 7–8).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi Subbab 2A dan menjadi kriteria pemicu transformasi adjoin di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira $a_2(x)$ memengaruhi syarat swaadjoin formal; pada kenyataannya koefisien real $a_2(x)$ bebas terhadap syarat $a_0'=a_1$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Mengenali persamaan klasik yang sudah dan belum swaadjoin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi secara cepat bentuk swaadjoin pada persamaan diferensial terkenal seperti Legendre, Airy, Bessel, Hermite, dan Laguerre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $a_0'=a_1$ pada persamaan Legendre dan Airy</li>
    <li>Identifikasi ketidaksesuaian pada persamaan Bessel, Hermite, dan Laguerre</li>
    <li>Interpretasi koefisien awal terhadap domain selang alami masing-masing persamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah persamaan klasik dikatakan dalam bentuk swaadjoin alami jika turunan koefisien $y''$ sama persis dengan koefisien $y'$. Pengenalan cepat ini menghemat waktu sebelum memasuki normalisasi penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis persamaan dalam bentuk $a_0 y'' + a_1 y' + a_2 y = 0$ (abaikan tanda $\lambda$).</li>
    <li>Langkah 2: hitung $a_0'(x)-a_1(x)$ sebagai indikator penyimpangan dari keswaadjoinan.</li>
    <li>Langkah 3: kelompokkan persamaan ke dalam tabel 'sudah swaadjoin' dan 'perlu faktor pengintegralan'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: Legendre $(1-x^2)y'' - 2xy' + \lambda y = 0$ sudah swaadjoin ($a_0'=-2x=a_1$). Airy $y'' - xy = 0$ juga sudah swaadjoin ($a_0'=0=a_1$). Sebaliknya, Hermite $y'' - 2xy' + 2\lambda y = 0$ belum ($a_0'=0\ne -2x$).</li>
    <li>Latihan: uji persamaan Laguerre $xy'' + (1-x)y' + \lambda y = 0$ dan tentukan selisih $a_0'(x)-a_1(x)$ (hasilnya $x$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat polinomial atau ortogonalitas khusus fungsi spesial tersebut karena menjadi cakupan rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas uji Subbab 2B ke himpunan contoh standar yang akan dinormalisasi pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Pembaca kadang terkecoh oleh tanda pada persamaan Bessel $x^2y''+xy'+(x^2-\nu^2)y=0$: karena $a_0'=2x\ne x$, bentuk ini belum swaadjoin sebelum dibagi $x$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Konvensi tanda operator positif dan negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi tanda antara operator $L[y]=-[py']'+qy$ dan $M[y]=[py']'+q_My$ agar nilai eigen memiliki tanda fisis yang diharapkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $L[y]=-M[y]$ ketika $q(x)=-q_M(x)$</li>
    <li>Mengapa tanda negatif di depan $[py']'$ menghasilkan spektrum menuju $+\infty$</li>
    <li>Dampak konvensi tanda terhadap hasil bagi Rayleigh dan uji kepositifan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam fisika matematika, konvensi $L[y] = -[p(x)y']' + q(x)y = \lambda w(x)y$ lebih disukai karena untuk $p&gt;0, w&gt;0, q\ge 0$, barisan nilai eigen tumbuh ke $+\infty$ ($\lambda_1 &lt; \lambda_2 &lt; \cdots \to +\infty$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: identifikasi tanda di depan suku $p(x)y''$.</li>
    <li>Langkah 2: jika negatif, maka bentuk sudah sesuai konvensi positif dan $\lambda$ berkaitan dengan energi/frekuensi kuadrat.</li>
    <li>Langkah 3: jika positif, kalikan seluruh persamaan dengan $-1$ sebelum mengutip teorema batas bawah $\lambda_n$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: persamaan $y'' + \lambda y = 0$ setara dengan $-y'' = \lambda y$ sehingga $\lambda_n = n^2 \to +\infty$ pada $[0,\pi]$. Bila ditulis $-y'' + \lambda y = 0$, nilai eigennya menjadi $\lambda_n = -n^2 \to -\infty$.</li>
    <li>Latihan: ubah $[x^2y']' - 3y + \lambda x^2 y = 0$ ke konvensi positif $-[py']'+qy=\lambda wy$ dan catat tanda $q(x)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menstandarkan konvensi tanda untuk menghindari salah tafsir antara Bab 2 sampai Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 1B dan menjadi prasyarat penulisan hasil bagi Rayleigh bertanda positif di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur dua konvensi tanda dalam satu pembuktian menyebabkan kesimpulan $\lambda_n \ge 0$ terbalik menjadi $\lambda_n \le 0$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas bentuk swaadjoin terhadap perkalian fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa perkalian operator swaadjoin dengan fungsi tak konstan menghancurkan sifat swaadjoin formal kecuali dikompensasi oleh transformasi variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa $g(x)L[y]$ tidak swaadjoin formal jika $g'(x)\ne 0$ dan $a_0(x)\ne 0$</li>
    <li>Keunikan faktor pengintegralan hingga perkalian konstanta tak nol</li>
    <li>Konsekuensi terhadap penyederhanaan koefisien pecahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $L[y] = [p(x)y']' + q(x)y$ sudah swaadjoin formal dengan $p(x)\ne 0$, maka operator baru $\tilde{L}[y] = g(x)L[y]$ mempunyai $\tilde{a}_0 = gp$ dan $\tilde{a}_1 = gp'$. Syarat $\tilde{a}_0'=\tilde{a}_1$ menuntut $g'p + gp' = gp' \iff g'(x)=0$, yakni $g$ konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: jangan pernah membagi persamaan yang sudah swaadjoin dengan $p(x)$ untuk membuat koefisien $y''$ menjadi $1$.</li>
    <li>Langkah 2: jika terpaksa mengalikan untuk menghilangkan penyebut, segera cek kembali apakah $a_0'=a_1$ masih berlaku.</li>
    <li>Langkah 3: gunakan hasil keunikan ini untuk memverifikasi bahwa faktor pengintegralan pada Bab 3 bersifat unik hingga skala konstan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: persamaan Bessel bentuk swaadjoin $[xy']' + (x - \nu^2 x^{-1})y = 0$ jika dikalikan $x$ berubah menjadi $x^2y''+xy'+(x^2-\nu^2)y=0$, yang tidak lagi swaadjoin karena $a_0'=2x\ne x$.</li>
    <li>Latihan: buktikan bahwa jika $\mu_1(x)$ dan $\mu_2(x)$ keduanya membuat $L$ swaadjoin formal pada $I$, maka rasio $\mu_1/\mu_2$ harus konstan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Transformasi variabel bebas (Liouville-Green) yang mempertahankan keswaadjoinan sambil menormalisasi $p$ dibahas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan logis dari pengenalan bentuk swaadjoin di Bab 2 menuju konstruksi persamaan adjoin formal di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Refleks aljabar membagi seluruh persamaan dengan koefisien $y''$ justru merusak struktur Sturm-Liouville yang sedang dicari.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Persamaan adjoin formal dan faktor pengintegralan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan operator adjoin formal Lagrange L^+, membuktikan ekuivalensi L=L^+ dengan syarat swaadjoin, serta menurunkan faktor pengintegralan untuk mengubah persamaan umum ke bentuk Sturm-Liouville.</p>

  <details>
  <summary><h3>A. Definisi operator adjoin formal Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi operator adjoin formal $L^+$ melalui pengintegralan parsial berturut-turut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $L^+[v] = (a_0 v)'' - (a_1 v)' + a_2 v$</li>
    <li>Ekspansi penuh koefisien $L^+[v]$ dalam bentuk $b_0 v'' + b_1 v' + b_2 v$</li>
    <li>Uji kesetaraan $L^+ = L$ sebagai makna lain bentuk swaadjoin formal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan operator $L[y] = a_0 y'' + a_1 y' + a_2 y$ dengan $a_0\in C^2, a_1\in C^1, a_2\in C$, operator adjoin formal Lagrange didefinisikan oleh $L^+[v] = (a_0 v)'' - (a_1 v)' + a_2 v$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: jabarkan $(a_0 v)'' = a_0 v'' + 2a_0' v' + a_0'' v$.</li>
    <li>Langkah 2: jabarkan $-(a_1 v)' = -a_1 v' - a_1' v$.</li>
    <li>Langkah 3: kumpulkan koefisien: $L^+[v] = a_0 v'' + (2a_0' - a_1)v' + (a_0'' - a_1' + a_2)v$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $L[y] = x^2 y'' + 3x y' + y$, kita punya $a_0'=2x, a_0''=2, a_1'=3$. Maka $L^+[v] = x^2 v'' + (4x - 3x)v' + (2 - 3 + 1)v = x^2 v'' + x v'$.</li>
    <li>Latihan: hitung $L^+[v]$ untuk $L[y] = y'' + 2y' + 5y$ dan tunjukkan $L^+[v] = v'' - 2v' + 5v$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada adjoin formal diferensial tanpa memasukkan penentuan domain Hilbert $D(L^*)$ yang lebih teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 2B dan menjadi landasan utama pembuktian identitas Lagrange di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering ialah lupa tanda negatif pada suku $-(a_1 v)'$ sehingga mendapatkan $2a_0'+a_1$ pada koefisien $v'$.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan ekuivalensi $L = L^+$ dengan syarat $a_0' = a_1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara aljabar ketat bahwa persamaan diferensial sama dengan adjoin formalnya tepat ketika $a_1(x)=a_0'(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan koefisien $v''$, $v'$, dan $v$ antara $L$ dan $L^+$</li>
    <li>Implikasi $a_1 = 2a_0' - a_1 \iff a_1 = a_0'$</li>
    <li>Hilangnya syarat tambahan pada koefisien orde nol $a_2(x)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua operator diferensial formal identik jika dan hanya jika ketiga koefisien $v''$, $v'$, dan $v$ identik pada seluruh selang $I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: samakan koefisien $v'$: $a_1 = 2a_0' - a_1 \Rightarrow 2a_1 = 2a_0' \Rightarrow a_1 = a_0'$.</li>
    <li>Langkah 2: turunkan persamaan $a_1 = a_0'$ sehingga $a_1' = a_0''$.</li>
    <li>Langkah 3: substitusikan ke koefisien $v$: $a_0'' - a_1' + a_2 = 0 + a_2 = a_2$ (otomatis terpenuhi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $L[y] = e^x y'' + e^x y' + x^3 y$, diperoleh $L^+[v] = e^x v'' + (2e^x - e^x)v' + (e^x - e^x + x^3)v = L[v]$, memverifikasi keswaadjoinan formal.</li>
    <li>Latihan: buktikan pula sifat involusi $(L^+)^+ = L$ untuk sembarang koefisien halus $a_0, a_1, a_2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk operator real; untuk koefisien kompleks diperlukan konjugasi kompleks pada definisi adjoin formal.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 2B dan Subbab 3A dalam satu pembuktian ekuivalensi dua arah.</p>

  <h4>Kesalahan umum</h4>
  <p>Sebagian pembaca mengira perlu memeriksa $a_0'' - a_1' = 0$ secara terpisah padahal ia adalah konsekuensi langsung dari $a_0' = a_1$.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi faktor pengintegralan $\mu(x)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus faktor pengintegralan $\mu(x)$ yang mengubah operator orde dua non-swaadjoin menjadi swaadjoin formal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial orde satu bagi $\mu(x)$ dari $(\mu a_0)' = \mu a_1$</li>
    <li>Solusi tertutup $\mu(x) = \frac{1}{a_0(x)}\exp\!\left(\int \frac{a_1(x)}{a_0(x)}\,dx\right)$</li>
    <li>Identifikasi langsung $p(x) = \mu(x)a_0(x) = \exp\!\left(\int \frac{a_1(x)}{a_0(x)}\,dx\right)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengubah $a_0(x)y'' + a_1(x)y' + a_2(x)y + \lambda a_3(x)y = 0$ menjadi bentuk swaadjoin, kalikan seluruh persamaan dengan faktor pengintegralan positif $\mu(x) = \frac{1}{a_0(x)}\exp\!\left(\int^x \frac{a_1(t)}{a_0(t)}\,dt\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: bagi koefisien $y'$ dengan koefisien $y''$ untuk memperoleh $a_1(x)/a_0(x)$.</li>
    <li>Langkah 2: hitung $p(x) = \exp\!\left(\int \frac{a_1(x)}{a_0(x)}\,dx\right)$ dan pastikan $p(x)&gt;0$ pada $(a,b)$.</li>
    <li>Langkah 3: tentukan $\mu(x) = p(x)/a_0(x)$, lalu kalikan koefisien sisa sehingga $q(x) = -\mu(x)a_2(x)$ dan $w(x) = \mu(x)a_3(x)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Hermite $y'' - 2xy' + 2\lambda y = 0$, $a_1/a_0 = -2x$, sehingga $p(x)=e^{-x^2}$ dan $\mu(x)=e^{-x^2}$. Bentuk standarnya: $-[e^{-x^2}y']' = 2\lambda e^{-x^2}y$ (dengan $w(x)=e^{-x^2}$).</li>
    <li>Latihan: hitung $\mu(x)$ dan $p(x)$ untuk persamaan Chebyshev $(1-x^2)y'' - xy' + \lambda y = 0$ pada $(-1,1)$ dan pastikan diperoleh $p(x)=\sqrt{1-x^2}$ serta $w(x)=(1-x^2)^{-1/2}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus hanya sah pada selang yang bebas dari titik nol $a_0(x)=0$; perlakuan di sekitar titik singular diulas di Bab 6 dan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan alat komputasi sentral yang digunakan terus-menerus pada Bab 5, Bab 16, dan studi kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik ialah lupa membagi dengan $a_0(x)$ saat menulis $\mu(x)$, sehingga salah mengalikan suku $a_2(x)y$ dan $\lambda a_3(x)y$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>D. Invariansi struktur ketika $a_0(x)$ berubah tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus saat koefisien $a_0(x)$ negatif pada suatu selang agar $p(x)$ dan $w(x)$ tetap positif tegas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentingnya nilai mutlak dalam integral $\int \frac{dt}{t} = \ln|t|$</li>
    <li>Normalisasi tanda global $-1$ ketika $a_0(x)&lt;0$ pada $(a,b)$</li>
    <li>Peringatan terhadap titik nol $a_0(x_0)=0$ di interior selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi faktor pengintegralan hanya berlaku pada selang di mana $a_0(x)$ tidak berganti tanda. Jika $a_0(x)&lt;0$ pada seluruh $(a,b)$, kalikan persamaan awal dengan $-1$ terlebih dahulu agar $a_0(x)&gt;0$ dan $\mu(x)&gt;0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cari semua akar real dari $a_0(x)=0$ untuk membagi domain menjadi sub-selang terpisah.</li>
    <li>Langkah 2: pada sub-selang terpilih, periksa tanda $a_0(x)$; kalikan persamaan dengan $-1$ jika negatif.</li>
    <li>Langkah 3: gunakan $\ln|x|$ secara konsisten saat mengintegralkan pecahan rasional agar $p(x)&gt;0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $xy'' + 2y' + \lambda xy = 0$ pada $[-2,-1]$, $a_0(x)=x&lt;0$. Kalikan $-1$ menjadi $(-x)y'' - 2y' - \lambda xy = 0$. Karena $a_1/a_0 = 2/x$, diperoleh $p(x)=x^2&gt;0$ dan $\mu(x)=-x&gt;0$, menghasilkan $-[x^2y']' = \lambda x^2 y$.</li>
    <li>Latihan: tentukan $p(x)$ dan $w(x)$ untuk $(x^2-4)y'' + 2xy' + \lambda y = 0$ pada selang $(-1,1)$ di mana $x^2-4 &lt; 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah Sturm-Liouville tak tentu (indefinite) di mana $w(x)$ berubah tanda di dalam selang berada di luar cakupan inti buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rumus Subbab 3C dan menyiapkan uji klasifikasi selang di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\exp(\ln x) = x$ pada selang negatif menyebabkan $p(x)&lt;0$ dan merusak seluruh batas nilai eigen positif.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Contoh komprehensif konversi persamaan non-swaadjoin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan konversi penuh tiga persamaan diferensial non-swaadjoin berbeda ke bentuk standar lengkap dengan verifikasi balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur verifikasi balik dengan mengekspansi $-[p(x)y']' + q(x)y$</li>
    <li>Contoh polinomial (Cauchy-Euler), eksponensial, dan trigonometri</li>
    <li>Pengecekan konsistensi faktor konstanta pengali antara ruas kiri dan kanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah konversi dinyatakan terverifikasi jika penjabaran kembali $-[p(x)y']' + q(x)y - \lambda w(x)y = 0$ tepat sama dengan $-\mu(x)$ kali persamaan awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: terapkan rumus $p(x)$ dan $\mu(x)$ dari Subbab 3C.</li>
    <li>Langkah 2: tulis bentuk standar lengkap beserta selang $[a,b]$ tempat $p,w&gt;0$.</li>
    <li>Langkah 3: jabarkan kembali $-[p(x)y']'$ dengan aturan hasil kali dan cocokkan rasio seluruh koefisien.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: persamaan Cauchy-Euler $x^2y'' + 5xy' + (3+\lambda)y = 0$ pada $[1,e]$ memberi $a_1/a_0 = 5/x$, $p(x)=x^5$, $\mu(x)=x^3$. Bentuk standar: $-[x^5y']' - 3x^3y = \lambda x^3y$. Verifikasi balik: $-(x^5y''+5x^4y')-3x^3y-\lambda x^3y = -x^3[x^2y''+5xy'+(3+\lambda)y]=0$.</li>
    <li>Latihan: konversi dan verifikasi balik $y'' + (\tan x)y' + (\lambda - 1)y = 0$ pada $[-\pi/4,\pi/4]$. (Petunjuk: $p(x)=\sec x$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian nilai eigen numerik dari persamaan hasil konversi tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman praktis Bab 3 sekaligus prasyarat Bab 4 (Identitas Lagrange) dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati langkah verifikasi balik sering menyembunyikan kesalahan tanda pada $q(x)$ atau faktor pangkat yang hilang pada $w(x)$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Identitas Lagrange dan rumus batas Green</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan identitas Lagrange pointwise, rumus batas Green, kaitan konkomitan dengan Wronskian, bentuk kompleks, bentuk kuadrat energi, dan syarat simetri operator melalui lenyapnya suku batas.</p>

  <details>
  <summary><h3>A. Penurunan identitas Lagrange pointwise</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas Lagrange titik-demi-titik antara operator $L$ dan adjoin formalnya $L^+$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas diferensial $vL[y] - yL^+[v] = \frac{d}{dx}B(y,v)$</li>
    <li>Bentuk eksplisit bentuk bilinear konkomitan $B(y,v) = a_0(y'v - yv') + (a_1 - a_0')yv$</li>
    <li>Reduksi dramatis menjadi $B(y,v) = p(x)(y'v - yv')$ saat $L$ swaadjoin formal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $y, v \in C^2([a,b])$, identitas Lagrange menyatakan bahwa $vL[y] - yL^+[v] = \frac{d}{dx}\!\left[a_0(x)(y'v - yv') + (a_1(x)-a_0'(x))yv\right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: gunakan aturan produk pada $a_0(y'v - yv')$ untuk mendapatkan $a_0(y''v - yv'')$.</li>
    <li>Langkah 2: tambahkan $(a_0'y'v - a_0'yv')$ dan $[(a_1-a_0')yv]'$ sehingga suku silang saling meniadakan.</li>
    <li>Langkah 3: kelompokkan kembali menjadi $v(a_0y''+a_1y'+a_2y) - y[(a_0v)''-(a_1v)'+a_2v]$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $L[y] = -[p(x)y']' + q(x)y$, substitusi langsung memberi $vL[y] - yL[v] = -v(py')' + y(pv')' = -\frac{d}{dx}[p(x)(y'v - yv')] = \frac{d}{dx}[p(x)(yv' - y'v)]$.</li>
    <li>Latihan: verifikasi identitas Lagrange titik-demi-titik untuk $L[y]=y''+2y'+y$ dengan $y(x)=e^x$ dan $v(x)=x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Identitas diturunkan untuk fungsi real terlebih dahulu; versi konjugat kompleks digunakan saat membuktikan realitas nilai eigen di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi $L^+$ dari Bab 3 secara langsung ke bentuk integral rumus batas Green di Subbab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan suku $(a_1-a_0')yv$ ketika $L$ belum berbentuk swaadjoin formal.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Rumus batas Green pada selang tertutup $[a,b]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegralkan identitas Lagrange untuk memperoleh rumus batas Green yang mengontrol simetri operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk integral $\int_a^b (vL[y] - yL[v])\,dx = \left[p(x)(y(x)v'(x) - y'(x)v(x))\right]_a^b$</li>
    <li>Tanda batas ketika $L[y] = -(py')'+qy$ dibanding $L[y] = (py')'+qy$</li>
    <li>Kaitan langsung antara lenyapnya suku batas dan simetri operator terhadap hasil kali dalam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operator Sturm-Liouville swaadjoin formal $L[y] = -[p(x)y']' + q(x)y$, rumus batas Green berbunyi $\int_a^b \big(vL[y] - yL[v]\big)\,dx = \big[p(x)\big(y(x)v'(x) - y'(x)v(x)\big)\big]_{x=a}^{x=b}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: integralkan identitas Lagrange dari $a$ ke $b$ menggunakan Teorema Dasar Kalkulus.</li>
    <li>Langkah 2: periksa apakah $y$ dan $v$ cukup halus sehingga $p(yv'-y'v)$ kontinu hingga titik ujung.</li>
    <li>Langkah 3: evaluasi suku batas $[p(yv'-y'v)]_a^b = p(b)W(y,v)(b) - p(a)W(y,v)(a)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $[0,\pi]$ dengan $p(x)=1$, $q(x)=0$, $y(x)=\sin x$, $v(x)=\cos x$: $y(0)=0, v(0)=1, y'(0)=1, v'(0)=0 \Rightarrow W(y,v)(0)=-1$; di $\pi$: $W(y,v)(\pi)=-1$. Maka selisih batas $= (-1)-(-1)=0$.</li>
    <li>Latihan: hitung kedua ruas rumus batas Green untuk $L[y]=-[xy']'$ pada $[1,2]$ dengan $y(x)=x$ dan $v(x)=x^2$. (Jawaban kedua ruas: $-3$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk masalah singular di ujung selang, batas dievaluasi melalui limit $a^+$ dan $b^-$ seperti dirinci pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan teorema mesin utama yang dipakai ulang pada Bab 7, Bab 8, Bab 10, Bab 11, dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukarnya urutan $yv' - y'v$ dengan $y'v - yv'$ menyebabkan tanda batas terbalik dan menimbulkan ketidaksesuaian dengan hasil integral kiri.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>C. Konkomitan bilinear dan hubungannya dengan Wronskian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk determinan Wronskian $W(y,v) = yv' - y'v$ di dalam rumus batas Green dan memanfaatkan identitas Abel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan $p(x)(yv'-y'v) = p(x)W(y,v)$</li>
    <li>Identitas Abel untuk bentuk Sturm-Liouville: $p(x)W(y_1,y_2)(x) = C$ konstan jika $L[y_1]=L[y_2]=0$</li>
    <li>Akibat langsung terhadap ketunggalan solusi dan kebergantungan linear fungsi eigen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wronskian dua fungsi $y, v$ didefinisikan sebagai $W(y,v)(x) = y(x)v'(x) - y'(x)v(x)$. Pada persamaan Sturm-Liouville homogen $L[y]=0$, hasil kali $p(x)W(y_1,y_2)(x)$ bernilai konstan di seluruh selang $[a,b]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $L[y_1]=L[y_2]=0$ ke dalam identitas Lagrange sehingga $\frac{d}{dx}[p(x)W(y_1,y_2)]=0$.</li>
    <li>Langkah 2: simpulkan $p(x)W(y_1,y_2)(x) = C$ (konstan).</li>
    <li>Langkah 3: gunakan nilai di satu titik (misalnya $x=a$) untuk menyimpulkan nilai $pW$ di seluruh selang termasuk $x=b$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[xy']' = 0$ di $[1,e]$, solusi bebas linearnya $y_1=1$ dan $y_2=\ln x$. Hitung $W(y_1,y_2) = 1\cdot(1/x) - 0 = 1/x$, sehingga $p(x)W(y_1,y_2) = x\cdot(1/x) = 1$ (konstan).</li>
    <li>Latihan: tunjukkan bahwa jika $y_1$ dan $y_2$ adalah dua fungsi eigen dari $\lambda$ yang sama dan keduanya memenuhi syarat batas Dirichlet $y(a)=0$, maka $W(y_1,y_2)(a)=0$ sehingga keduanya bergantung linear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Identitas Abel hanya berlaku saat kedua fungsi memenuhi persamaan dengan $\lambda$ yang sama; untuk $\lambda_1\ne\lambda_2$ berlaku rumus ortogonalitas (Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 4B secara langsung ke pembuktian kesederhanaan nilai eigen di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $p(x)$ saat menerapkan kekonstanan Wronskian hanya benar ketika $p(x)$ konstan.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>D. Bentuk sesquilinear identitas Green untuk fungsi bernilai kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas rumus batas Green dengan konjugasi kompleks agar siap membuktikan realitas nilai eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konjugat kompleks $\bar{v}$ dan sifat $\overline{L[y]} = L[\bar{y}]$ untuk koefisien real</li>
    <li>Bentuk integral $\int_a^b (\bar{v}L[y] - yL[\bar{v}])\,dx = [p(y\bar{v}' - y'\bar{v})]_a^b$</li>
    <li>Substitusi kunci $v=y$ yang mereduksi ruas kiri menjadi $(\lambda - \bar{\lambda})\int_a^b |y|^2 w\,dx$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $p, q, w$ bernilai real dan $y, v$ fungsi kompleks dalam $C^2([a,b])$, maka $\int_a^b (\bar{v}L[y] - y\overline{L[v]})\,dx = \left[p(x)\big(y(x)\bar{v}'(x) - y'(x)\bar{v}(x)\big)\right]_a^b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: ganti $v$ dengan $\bar{v}$ pada rumus batas Green real.</li>
    <li>Langkah 2: gunakan sifat koefisien real $L[\bar{v}] = \overline{L[v]}$.</li>
    <li>Langkah 3: perhatikan bahwa untuk syarat batas real homogen, $y$ dan $\bar{y}$ memenuhi syarat batas yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: substitusi $L[y]=\lambda wy$, $L[\bar{y}]=\bar{\lambda}w\bar{y}$, dan $v=y$ menghasilkan $(\lambda-\bar{\lambda})\int_a^b |y(x)|^2 w(x)\,dx = [p(x)(y\bar{y}' - y'\bar{y})]_a^b$. Jika ruas kanan nol dan $w&gt;0$, maka $\lambda=\bar{\lambda}$ (real).</li>
    <li>Latihan: verifikasi bahwa jika syarat batas memuat koefisien kompleks tak simetris (misalnya $y'(0)=iy(0)$), suku batas tidak lagi otomatis lenyap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap teorema realitas beserta pengecualian kasus koefisien kompleks disajikan di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat aljabar langsung bagi pembuktian teorema realitas nilai eigen (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menulis $y^2$ alih-alih $|y|^2 = y\bar{y}$ sehingga tidak bisa menjamin integral bernilai positif tegas bagi fungsi kompleks nontrivial.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Bentuk kuadrat energi dari pengintegralan parsial tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk integral energi $\int_a^b (p|y'|^2 + q|y|^2)\,dx$ melalui satu kali pengintegralan parsial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $\int_a^b \bar{y}L[y]\,dx = \left[-p(x)y'(x)\bar{y}(x)\right]_a^b + \int_a^b \left(p(x)|y'(x)|^2 + q(x)|y(x)|^2\right)dx$</li>
    <li>Interpretasi fisis suku energi kinetik/gradien $p|y'|^2$ dan energi potensial $q|y|^2$</li>
    <li>Hubungan langsung dengan pembilang hasil bagi Rayleigh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengintegralan parsial satu kali terhadap $\int_a^b -[py']'\bar{y}\,dx$ menghasilkan $\int_a^b \bar{y}L[y]\,dx = [-p(x)y'(x)\bar{y}(x)]_a^b + \int_a^b [p(x)|y'(x)|^2 + q(x)|y(x)|^2]\,dx$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pilih $u = \bar{y}$ dan $dv = -(py')'\,dx$, sehingga $du = \bar{y}'\,dx$ dan $v = -py'$.</li>
    <li>Langkah 2: terapkan $\int_a^b u\,dv = [uv]_a^b - \int_a^b v\,du$.</li>
    <li>Langkah 3: tambahkan $\int_a^b q|y|^2\,dx$ pada kedua ruas untuk mendapatkan ekspresi energi total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $y(0)=y(\pi)=0$, $p=1$, $q=0$, suku batas lenyap sehingga $\lambda\int_0^\pi |y|^2\,dx = \int_0^\pi |y'|^2\,dx &gt; 0$. Maka seluruh nilai eigen pasti positif tegas ($\lambda_n &gt; 0$).</li>
    <li>Latihan: evaluasi suku batas $[-py'\bar{y}]_0^1$ untuk syarat batas Robin $y'(0)=h_1 y(0)$ dan $y'(1)=-h_2 y(1)$ dengan $h_1,h_2\ge 0$, lalu buktikan suku batas bernilai tak negatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat minimalitas nilai eigen pertama (prinsip variasi Rayleigh-Ritz) diperdalam pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus batas Green dua kali (Subbab 4B) dengan versi energi satu kali yang mengendalikan tanda $\lambda$.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda pada suku batas $[-py'\bar{y}]_a^b$ membuat tanda parameter Robin $h_1, h_2$ tampak terbalik.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>F. Kondisi lenyapnya suku batas sebagai definisi simetri operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kondisi $[p(yv'-y'v)]_a^b = 0$ sebagai jembatan ke klasifikasi syarat batas pada Bab 7 dan Bab 8.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku batas nol untuk semua pasangan $y,v \in D(L)$ sebagai definisi operator simetris</li>
    <li>Pemisahan kasus lenyap per ujung (terpisah) vs saling meniadakan antarujung (periodik/kopel)</li>
    <li>Uji praktis dengan dua fungsi uji polinomial sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Sturm-Liouville $(L, D(L))$ dikatakan simetris terhadap hasil kali dalam berbobot $w$ apabila $\langle Ly, v \rangle_w = \langle y, Lv \rangle_w$ untuk semua $y, v \in D(L)$, yang ekuivalen dengan $[p(x)(y(x)v'(x)-y'(x)v(x))]_a^b = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis syarat batas yang diberikan sebagai matriks atau pasangan persamaan linear di $a$ dan $b$.</li>
    <li>Langkah 2: substitusikan hubungan antara $y, y'$ dan $v, v'$ ke dalam ekspresi $p(b)W(y,v)(b) - p(a)W(y,v)(a)$.</li>
    <li>Langkah 3: pastikan hasil selalu identik $0$ untuk sembarang fungsi dalam domain.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada syarat batas periodik $y(a)=y(b), y'(a)=y'(b)$ dengan $p(a)=p(b)$, kita peroleh $p(b)[y(b)v'(b)-y'(b)v(b)] - p(a)[y(a)v'(a)-y'(a)v(a)] = 0$, sehingga operator simetris.</li>
    <li>Latihan: periksa apakah syarat $y(0)=y(1)$ dan $y'(0)=2y'(1)$ dengan $p(x)=1$ membuat suku batas lenyap. (Jawaban: tidak.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan halus operator simetris vs swaadjoin-esensial pada ruang Hilbert tak terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi gerbang langsung ke Bab 7 (syarat batas terpisah) serta Bab 8 (periodik dan kopel).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y(a)=y(b)$ saja cukup untuk menjamin simetri tanpa memverifikasi $p(a)=p(b)$ dan kesamaan turunan.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Transformasi ke bentuk standar dan fungsi berat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengunci konsep fungsi berat w(x) dan mempraktikkan normalisasi penuh persamaan Legendre, Chebyshev, Hermite, Bessel, serta Cauchy-Euler menjadi empat serangkai (p, q, w, I).</p>

  <details>
  <summary><h3>A. Pengertian dan peran fungsi berat $w(x)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisis dan analitik mengapa fungsi berat $w(x)&gt;0$ muncul secara alami pada masalah Sturm-Liouville.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisis $w(x)$: rapat massa tali tak seragam $\rho(x)$ atau kapasitas kalor $c(x)\rho(x)$</li>
    <li>Asal matematis $w(x)$: perkalian faktor pengintegralan $\mu(x)$ dengan koefisien $\lambda$, yakni $w(x)=\mu(x)a_3(x)$</li>
    <li>Syarat kepositifan $w(x)&gt;0$ pada $(a,b)$ agar hasil kali dalam berbobot definit positif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi berat (<em>weight function</em>) adalah koefisien $w(x)$ yang mengalikan $\lambda y$ pada bentuk standar $-[p(x)y']' + q(x)y = \lambda w(x)y$. Ia harus memenuhi $w(x)&gt;0$ hampir di mana-mana pada $(a,b)$ (dan positif tegas di $[a,b]$ untuk masalah reguler).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: isolasi seluruh suku yang mengandung $\lambda y$ setelah konversi swaadjoin.</li>
    <li>Langkah 2: baca fungsi pengali $\lambda y$ sebagai $w(x)$.</li>
    <li>Langkah 3: verifikasi tanda $w(x)&gt;0$ pada seluruh interior selang $(a,b)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada tali bergetar tak seragam $\rho(x)u_{tt} = (T_0 u_x)_x$, pemisahan variabel $u=y(x)T(t)$ memberi $-(T_0 y')' = \lambda \rho(x)y$, sehingga fungsi beratnya adalah rapat massa $\rho(x)$.</li>
    <li>Latihan: identifikasi fungsi berat $w(x)$ pada persamaan Bessel $x^2y''+xy'+(\lambda x^2-\nu^2)y=0$ setelah dibagi $x$ menjadi $-[xy']'+\nu^2 x^{-1}y = \lambda xy$. (Jawaban: $w(x)=x$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus fungsi berat yang boleh bernilai nol di satu titik terisolasi atau berubah tanda (masalah tak tentu) tidak dibahas mendalam di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 3C dan menjadi komponen utama ruang $L^2_w(a,b)$ di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membaca koefisien $\lambda y$ dari persamaan awal yang belum dikalikan $\mu(x)$, sehingga salah mencatat $w(x)$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Normalisasi penuh persamaan Legendre, Chebyshev, dan Hermite</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi tiga persamaan klasik terkenal ke bentuk standar Sturm-Liouville lengkap dengan identifikasi $p(x), q(x), w(x)$, dan selang alaminya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Legendre: sudah swaadjoin dengan $p(x)=1-x^2$, $q(x)=0$, $w(x)=1$ pada $(-1,1)$</li>
    <li>Chebyshev jenis I: faktor $\mu(x)=(1-x^2)^{-1/2}$ memberi $p(x)=\sqrt{1-x^2}$, $w(x)=(1-x^2)^{-1/2}$</li>
    <li>Hermite: faktor $\mu(x)=e^{-x^2}$ memberi $p(x)=e^{-x^2}$, $w(x)=e^{-x^2}$ pada $(-\infty,\infty)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap persamaan diferensial linear orde dua dengan parameter eigen dapat ditulis secara standar sebagai pasangan empat serangkai $(p(x), q(x), w(x), I)$ dengan $I=(a,b)$ selang alami tempat $p&gt;0$ dan $w&gt;0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek syarat $a_0'=a_1$; jika sudah terpenuhi, langsung baca $(p,q,w)$.</li>
    <li>Langkah 2: jika belum, hitung $\mu(x)$ dari Subbab 3C.</li>
    <li>Langkah 3: laporkan $(p, q, w)$ dan selang alami tempat persamaan terdefinisi reguler/singular.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk Chebyshev $(1-x^2)y'' - xy' + \lambda y = 0$, $a_1/a_0 = -x/(1-x^2)$, $\int a_1/a_0\,dx = \frac{1}{2}\ln(1-x^2)$, sehingga $p(x)=(1-x^2)^{1/2}$ dan $\mu(x)=(1-x^2)^{-1/2}$. Bentuk standar: $-[\sqrt{1-x^2}\,y']' = \lambda (1-x^2)^{-1/2}y$.</li>
    <li>Latihan: normalisasi persamaan Laguerre $xy'' + (1-x)y' + \lambda y = 0$ pada $(0,\infty)$ dan tunjukkan $p(x)=xe^{-x}$, $q(x)=0$, $w(x)=e^{-x}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit, rumus Rodrigues, maupun bukti lengkap ortogonalitas polinomial (cakupan rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teknik Bab 3C pada persamaan nyata dan menyiapkan contoh bagi Bab 6 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $w(x)=1$ untuk Chebyshev atau Hermite mengabaikan faktor pengintegralan $\mu(x)$ yang wajib masuk ke ruas kanan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>C. Normalisasi persamaan Bessel berparameter $\lambda$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan Bessel berparameter skala $\lambda$ ke bentuk standar Sturm-Liouville dengan teliti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $x^2y'' + xy' + (\lambda x^2 - \nu^2)y = 0$ pada $(0,R)$</li>
    <li>Pembagian dengan $x$ untuk memperoleh $-[xy']' + \frac{\nu^2}{x}y = \lambda x y$</li>
    <li>Perbedaan kasus parameter $\lambda$ mengalikan $x^2$ vs parameter $\nu^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Bessel parametrik $x^2 y'' + x y' + (\lambda x^2 - \nu^2)y = 0$ berubah menjadi bentuk standar Sturm-Liouville $-[xy']' + \frac{\nu^2}{x}y = \lambda x y$ dengan $p(x)=x$, $q(x)=\nu^2/x$, dan $w(x)=x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: identifikasi parameter mana yang berperan sebagai nilai eigen $\lambda$ (di sini pengali $x^2$).</li>
    <li>Langkah 2: kalikan dengan $\mu(x) = 1/x$ sehingga $a_0(x)=x$, $a_1(x)=1=a_0'(x)$.</li>
    <li>Langkah 3: pindahkan suku $-\nu^2/x\,y$ menjadi $+\frac{\nu^2}{x}y$ di ruas kiri.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada silinder berjari-jari $R=2$ dengan $\nu=0$, bentuk standarnya $-[xy']' = \lambda xy$ pada $(0,2)$. Perhatikan bahwa $p(0)=0$ dan $w(0)=0$ menandakan titik singular di $x=0$.</li>
    <li>Latihan: tulis bentuk standar untuk $x^2y'' + xy' + (\lambda x^2 - 4)y = 0$ pada $[1,3]$ dan tentukan apakah masalah pada $[1,3]$ reguler atau singular. (Jawaban: reguler karena $x=0$ di luar $[1,3]$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan akar fungsi Bessel $J_\nu(z)$ dan ekspansi deret Fourier-Bessel menjadi cakupan rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran penting pemilihan selang $[a,b]$ terhadap sifat reguler/singular yang dikaji di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan $\nu^2$ sebagai nilai eigen dan $\lambda$ sebagai koefisien tetap menghasilkan fungsi berat yang salah ($x^{-1}$ alih-alih $x$).</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Normalisasi persamaan Cauchy-Euler ke bentuk standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi masalah nilai batas Cauchy-Euler menjadi bentuk Sturm-Liouville dan mengecek solusi tertutupnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $x^2y'' + \alpha xy' + (\beta + \lambda)y = 0$ pada selang $[a,b]$ dengan $a&gt;0$</li>
    <li>Rumus umum $p(x)=x^\alpha$, $q(x)=-\beta x^{\alpha-2}$, dan $w(x)=x^{\alpha-2}$</li>
    <li>Solusi eksak memakai substitusi $t=\ln x$ sebagai verifikasi teori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang $[a,b]$ dengan $0&lt;a&lt;b$, persamaan Cauchy-Euler $x^2y'' + \alpha xy' + (\beta + \lambda)y = 0$ memiliki faktor pengintegralan $\mu(x)=x^{\alpha-2}$ yang menghasilkan $-[x^\alpha y']' - \beta x^{\alpha-2}y = \lambda x^{\alpha-2}y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: hitung $a_1/a_0 = \alpha/x$, lalu integralkan menjadi $\alpha\ln x$ sehingga $p(x)=x^\alpha$.</li>
    <li>Langkah 2: hitung $\mu(x)=p(x)/a_0(x)=x^{\alpha-2}$.</li>
    <li>Langkah 3: verifikasi dengan $y(x)=x^r$ atau substitusi $t=\ln x$ untuk mendapatkan nilai eigen eksak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $x^2y'' + xy' + \lambda y = 0$ pada $[1,e]$ dengan $y(1)=y(e)=0$, diperoleh $\alpha=1, \beta=0$, $-[xy']'=\lambda x^{-1}y$. Dengan $t=\ln x$, persamaan menjadi $-y''(t)=\lambda y(t)$ pada $[0,1]$, memberi $\lambda_n = n^2\pi^2$ dan $y_n(x)=\sin(n\pi\ln x)$.</li>
    <li>Latihan: selesaikan $x^2y'' + 3xy' + (1+\lambda)y = 0$ pada $[1,e^2]$ dengan $y(1)=y(e^2)=0$ dan periksa bahwa $w(x)=x$ serta $\lambda_n = (n\pi/2)^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cauchy-Euler dipakai di sini sebagai laboratorium analitik karena nilai eigen dan fungsi eigennya eksak dan mudah diuji.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber contoh utama pada Bab 9 (ortogonalitas berbobot) dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat $a&gt;0$ menyebabkan titik singular $x=0$ masuk ke dalam selang dan merusak keteraturan masalah.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>E. Tabel ringkas normalisasi $(p, q, w)$ dan verifikasi dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kebiasaan mendokumentasikan empat serangkai $(p,q,w,I)$ sekaligus memeriksa konsistensi satuan fisisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format dokumentasi standar $(p(x), q(x), w(x), [a,b])$</li>
    <li>Uji satuan fisis $[p]/[x]^2 = [q] = [\lambda][w]$</li>
    <li>Daftar periksa pra-analisis sebelum menerapkan teorema spektral</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap model fisis Sturm-Liouville, dimensi (satuan) dari setiap suku harus konsisten: $[p(x)]/L^2 = [q(x)] = [\lambda][w(x)]$, dengan $L$ satuan panjang variabel $x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: catat $p, q, w$, dan selang $I$ dalam satu baris ringkas.</li>
    <li>Langkah 2: periksa apakah $p(x)&gt;0$ dan $w(x)&gt;0$ di seluruh $(a,b)$.</li>
    <li>Langkah 3: cocokkan satuan tiap suku untuk mendeteksi kesalahan faktor $x$ atau konstanta yang hilang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada batang termal, $[K_0]=\text{W/(m}\cdot\text{K)}$, sehingga $[K_0]/\text{m}^2 = \text{W/(m}^3\cdot\text{K)}$. Untuk $w=c\rho$, $[w]=\text{J/(m}^3\cdot\text{K)}$. Maka satuan $[\lambda] = [K_0/(wL^2)] = \text{s}^{-1}$, tepat sesuai laju peluruhan eksponensial $e^{-\lambda t}$.</li>
    <li>Latihan: verifikasi satuan $\lambda$ pada tali bergetar $-(T_0 y')' = \lambda\rho(x)y$ dan tunjukkan $\sqrt{\lambda}$ bersatuan $\text{rad/s}$ (frekuensi sudut).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsistensi dimensional sebagai alat audit cepat, bukan analisis dimensional Buckingham-Pi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan klasifikasi formal reguler, periodik, dan singular pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan aljabar faktor $L$ atau massa jenis langsung terbongkar oleh uji satuan tetapi sering lolos bila hanya dilihat secara simbolik.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Klasifikasi masalah: reguler, periodik, dan singular</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan definisi tegas dan perbedaan sifat spektral antara masalah Sturm-Liouville reguler, periodik, dan singular beserta diagnosis singularitas semu.</p>

  <details>
  <summary><h3>A. Definisi masalah Sturm-Liouville reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kriteria lengkap yang menjadikan sebuah masalah Sturm-Liouville berstatus reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang terbatas tertutup $[a,b]$ dengan $-\infty &lt; a &lt; b &lt; \infty$</li>
    <li>Syarat $p(x)&gt;0, w(x)&gt;0$ tegas di seluruh $[a,b]$ termasuk di titik ujung $a$ dan $b$</li>
    <li>Syarat batas homogen terpisah swaadjoin pada kedua titik ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Sturm-Liouville disebut <strong>reguler</strong> jika: (1) selang $[a,b]$ terbatas dan tertutup; (2) $p, p', q, w$ kontinu bernilai real pada $[a,b]$; (3) $p(x)&gt;0$ dan $w(x)&gt;0$ untuk semua $x\in[a,b]$; serta (4) syarat batas berupa syarat terpisah homogen real $\alpha_1 y(a)+\alpha_2 y'(a)=0$ dan $\beta_1 y(b)+\beta_2 y'(b)=0$ dengan $\alpha_1^2+\alpha_2^2&gt;0$ dan $\beta_1^2+\beta_2^2&gt;0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek keterbatasan kedua ujung $a$ dan $b$.</li>
    <li>Langkah 2: cek apakah $p(a), p(b), w(a), w(b)$ seluruhnya positif tegas dan berhingga.</li>
    <li>Langkah 3: cek apakah $q(x)$ kontinu dan berhingga di seluruh $[a,b]$ serta syarat batas berbentuk terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $-[(1+x^2)y']' + xy = \lambda e^x y$ pada $[0,1]$ dengan $y(0)=0, y'(1)+2y(1)=0$ berstatus reguler karena $p(x)=1+x^2\ge 1&gt;0$, $w(x)=e^x\ge 1&gt;0$, dan $q(x)=x$ kontinu di $[0,1]$.</li>
    <li>Latihan: tentukan apakah masalah $-[xy']' = \lambda xy$ dengan $y(1)=y(2)=0$ reguler, lalu bandingkan jika selangnya diubah menjadi $[0,2]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah dengan syarat batas terpisah dan keteraturan di ujung menikmati seluruh sifat spektral terkuat (Bab 10–14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar emas pembanding terhadap kasus periodik (Subbab 6B) dan singular (Subbab 6C).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah hanya memeriksa $p(x)&gt;0$ di interior $(a,b)$ tanpa memeriksa nilai di titik ujung $x=a$ dan $x=b$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Definisi masalah Sturm-Liouville periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan masalah periodik dari reguler akibat terkopelnya syarat batas kedua ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $p(a)=p(b)&gt;0$ pada selang terbatas $[a,b]$</li>
    <li>Syarat batas periodik $y(a)=y(b)$ dan $y'(a)=y'(b)$</li>
    <li>Konsekuensi utama: nilai eigen dapat memiliki multiplisitas geometri dua</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Sturm-Liouville disebut <strong>periodik</strong> jika $p, p', q, w$ kontinu real pada selang terbatas $[a,b]$ dengan $p(x)&gt;0$, $w(x)&gt;0$, dipenuhi kesamaan ujung $p(a)=p(b)$, dan syarat batasnya adalah $y(a)=y(b)$ serta $y'(a)=y'(b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek keterbatasan selang dan kepositifan $p, w$ di seluruh $[a,b]$.</li>
    <li>Langkah 2: periksa apakah $p(a)=p(b)$ (wajib agar suku batas Green lenyap!).</li>
    <li>Langkah 3: perhatikan kemungkinan munculnya dua fungsi eigen bebas linear pada satu nilai eigen $\lambda_n$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $-y''=\lambda y$ pada $[-\pi,\pi]$ dengan $y(-\pi)=y(\pi)$ dan $y'(-\pi)=y'(\pi)$ memiliki nilai eigen $\lambda_0=0$ (sederhana, $y_0=1$) dan $\lambda_n=n^2$ ($n\ge 1$) bermultiplisitas dua ($\cos nx$ dan $\sin nx$).</li>
    <li>Latihan: periksa apakah $-[(1+x)y']'=\lambda y$ pada $[0,1]$ dengan $y(0)=y(1), y'(0)=y'(1)$ merupakan masalah periodik swaadjoin. (Jawaban: tidak, karena $p(0)=1\ne 2=p(1)$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Syarat batas anti-periodik dan kopel umum diulas lebih jauh pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat simetri Bab 4F ke sifat multiplisitas nilai eigen di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai eigen masalah periodik selalu sederhana seperti masalah reguler akan menghilangkan separuh basis eigen (misalnya suku sinus).</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>C. Definisi masalah Sturm-Liouville singular dan tiga pemicunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi seluruh penyebab suatu masalah Sturm-Liouville gagal berstatus reguler dan masuk ke kelas singular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu 1: selang tak terbatas ($a=-\infty$ atau $b=+\infty$)</li>
    <li>Pemicu 2: lenyapnya $p(x)$ atau $w(x)$ di titik ujung ($p(a)=0$, $p(b)=0$, atau $w(a)=0$)</li>
    <li>Pemicu 3: koefisien $p, q,$ atau $w$ tak terbatas/singular di salah satu titik ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Sturm-Liouville disebut <strong>singular</strong> apabila minimal satu syarat reguler gagal terpenuhi: (i) selang $(a,b)$ tak terbatas, (ii) $p(x)$ atau $w(x)$ bernilai nol di salah satu atau kedua titik ujung, atau (iii) salah satu koefisien $p(x), q(x), w(x)$ tidak kontinu atau tak hingga di titik ujung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa apakah $a=-\infty$ atau $b=+\infty$.</li>
    <li>Langkah 2: hitung $p(a), p(b), w(a), w(b)$ dan periksa apakah ada yang sama dengan $0$ atau tak terdefinisi.</li>
    <li>Langkah 3: periksa apakah $q(x)$ meledak (misalnya $1/x$) di ujung selang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: Legendre di $[-1,1]$ singular karena $p(\pm 1)=0$. Bessel $-[xy']'+(\nu^2/x)y=\lambda xy$ di $(0,R)$ singular karena $p(0)=0, w(0)=0$, dan (jika $\nu\ne 0$) $q(0)\to\infty$. Hermite di $(-\infty,\infty)$ singular karena selang tak terbatas.</li>
    <li>Latihan: identifikasi seluruh pemicu singularitas pada persamaan Laguerre $-[xe^{-x}y']'=\lambda e^{-x}y$ pada $(0,\infty)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah singular dapat tetap memiliki spektrum diskret jika diberi syarat keterbatasan di ujung; ulasan pengantar ada di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi taksonomi Bab 6A–6B dan menjelaskan mengapa buku-buku fungsi spesial (rumpun 03) memerlukan syarat batas keterbatasan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut masalah Bessel di $[0,R]$ sebagai reguler hanya karena selangnya terbatas adalah kekeliruan klasik karena mengabaikan $p(0)=0$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan sifat spektral: reguler vs periodik vs singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan utama mengenai realitas, multiplisitas, keterbilangan, dan keutuhan spektrum di ketiga kelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum tak hingga terbilang dan sederhana pada masalah reguler</li>
    <li>Potensi multiplisitas dua pada masalah periodik</li>
    <li>Kemungkinan spektrum kontinu atau terbatas bawah gagal pada masalah singular tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas masalah menentukan teorema mana yang berlaku tanpa syarat tambahan. Tabel perbandingan tiga kelas menjadi alat diagnosis wajib sebelum mengutip teorema spektral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: klasifikasi masalah menjadi reguler, periodik, atau singular.</li>
    <li>Langkah 2: pada reguler, langsung terapkan seluruh teorema Bab 10–14.</li>
    <li>Langkah 3: pada periodik, longgarkan sifat 'sederhana' menjadi 'multiplisitas maksimal 2'; pada singular, verifikasi syarat batas keterbatasan/integrabilitas kuadrat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $(0,\infty)$ dengan $y(0)=0$ dan $y$ terbatas di $\infty$, seluruh $\lambda &gt; 0$ adalah nilai spektrum kontinu (tidak diskret seperti masalah reguler di $[0,L]$).</li>
    <li>Latihan: susun tabel tiga kolom yang membandingkan reguler, periodik, dan singular pada lima aspek: keterbatasan selang, $p(a), p(b)$, realitas $\lambda$, multiplisitas maks, dan keterbatasan bawah $\lambda_1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan perbandingan kualitatif tanpa masuk ke analisis spektrum kontinu teori Weyl penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman klasifikasi Bab 6 dan acuan cepat saat memasuki Bab 10–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip batas bawah $\lambda_1 &gt; -\infty$ atau ortogonalitas tanpa memeriksa apakah integral konvergen pada selang singular.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Diagnosis kasus batas campuran dan selang setengah-terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi perbatasan seperti $q(x)$ kontinu sepotong-sepotong atau selang $(0,1]$ dengan koefisien dapat diperluas kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan singularitas semu (removable) vs singularitas esensial di titik ujung</li>
    <li>Perlakuan koefisien kontinu sepotong-sepotong dalam teori kuasi-turunan</li>
    <li>Pentingnya menyertakan kondisi batas alami saat memotong selang $(a+\varepsilon, b]$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah singularitas disebut semu jika limit koefisien ada dan positif tegas sehingga masalah dapat diperluas menjadi reguler pada $[a,b]$; selain itu ia singular sejati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: evaluasi limit satu sisi $p(a^+), w(a^+), q(a^+)$ dan di $b^-$.</li>
    <li>Langkah 2: jika semua limit berhingga dan $p,w&gt;0$, perluas definisi ke titik ujung.</li>
    <li>Langkah 3: jika tidak, perlakukan dengan teori singular dan syarat keterbatasan/kuadrat terintegralkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $p(x) = \frac{\sin x}{x}$ pada $(0,1]$, $\lim_{x\to 0^+} p(x) = 1 &gt; 0$ sehingga singularitas di $x=0$ semu dan masalah dapat diperluas menjadi reguler pada $[0,1]$.</li>
    <li>Latihan: periksa apakah $p(x) = x\ln x$ pada $(0,1]$ memiliki singularitas semu atau sejati di $x=0$. (Petunjuk: limitnya $0$, bukan positif tegas.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perpanjangan Friedrichs dalam ruang operator Hilbert (Zettl bab lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan menyiapkan dasar bagi klasifikasi syarat batas terpisah di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat bentuk pecahan di $x=0$ lalu langsung melabeli masalah singular tanpa menghitung limitnya terlebih dahulu.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Syarat batas swaadjoin terpisah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bentuk umum syarat batas terpisah swaadjoin, Dirichlet, Neumann, Robin (termasuk kriteria munculnya nilai eigen negatif), batas campuran, dan uji rasio realitas.</p>

  <details>
  <summary><h3>A. Struktur umum syarat batas terpisah swaadjoin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformulasikan syarat batas terpisah homogen pada kedua ujung selang $[a,b]$ dan membuktikan bahwa suku batas Green lenyap di masing-masing ujung secara independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku $\alpha_1 y(a) + \alpha_2 y'(a) = 0$ dan $\beta_1 y(b) + \beta_2 y'(b) = 0$</li>
    <li>Syarat koefisien real tak trivial: $\alpha_1^2 + \alpha_2^2 &gt; 0$ dan $\beta_1^2 + \beta_2^2 &gt; 0$</li>
    <li>Bukti Wronskian $W(y,v)(a)=0$ dan $W(y,v)(b)=0$ secara terpisah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas terpisah homogen berbentuk $\alpha_1 y(a)+\alpha_2 y'(a)=0$ dan $\beta_1 y(b)+\beta_2 y'(b)=0$ dengan $\alpha_i, \beta_i \in \mathbb{R}$, $\alpha_1^2+\alpha_2^2&gt;0$, serta $\beta_1^2+\beta_2^2&gt;0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis dua persamaan di $x=a$ untuk $y$ dan $v$ sebagai sistem linear homogen $2\times 2$ pada $(\alpha_1, \alpha_2)$.</li>
    <li>Langkah 2: karena $(\alpha_1, \alpha_2) \ne (0,0)$, determinan koefisien $y(a)v'(a) - y'(a)v(a) = W(y,v)(a)$ harus bernilai $0$.</li>
    <li>Langkah 3: ulangi argumen sama di $x=b$ untuk memperoleh $W(y,v)(b)=0$, sehingga $[pW(y,v)]_a^b = 0 - 0 = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $y(0)-2y'(0)=0$ dan $3y(1)+y'(1)=0$, untuk sembarang $y,v$ yang memenuhi, $y(0)=2y'(0)$ dan $v(0)=2v'(0)$ sehingga $W(y,v)(0) = 2y'(0)v'(0) - y'(0)(2v'(0)) = 0$.</li>
    <li>Latihan: buktikan bahwa jika $(\alpha_1,\alpha_2)$ diganti oleh kelipatan tak nol $(c\alpha_1, c\alpha_2)$, ruang domain $D(L)$ dan nilai eigen tidak berubah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat batas terpisah linear homogen real; syarat batas yang bergantung pada parameter $\lambda$ tidak dibahas pada bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi implementasi langsung kondisi simetri Bab 4F dan fondasi pembuktian kesederhanaan nilai eigen di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membolehkan $\alpha_1=\alpha_2=0$ yang menghilangkan satu syarat batas dan menghancurkan diskretisasi spektrum.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Syarat batas Dirichlet dan kasus $\alpha_2=\beta_2=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis syarat batas Dirichlet $y(a)=0, y(b)=0$ dan pengaruhnya terhadap tanda nilai eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi $\alpha_2=0, \beta_2=0$ sehingga $y(a)=0$ dan $y(b)=0$</li>
    <li>Lenyapnya suku batas energi $[-py'\bar{y}]_a^b = 0$ tanpa syarat tanda tambahan</li>
    <li>Interpretasi fisis: suhu tetap nol atau ujung tali terikat diam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Dirichlet homogen menetapkan nilai fungsi sama dengan nol di kedua ujung: $y(a)=0$ dan $y(b)=0$. Pada bentuk kuadrat energi (Subbab 4E), suku batas otomatis nol karena $\bar{y}(a)=\bar{y}(b)=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $y(a)=y(b)=0$ ke dalam bentuk energi $\lambda\int_a^b |y|^2 w\,dx = \int_a^b (p|y'|^2 + q|y|^2)\,dx$.</li>
    <li>Langkah 2: jika $q(x)\ge 0$, simpulkan seluruh $\lambda_n &gt; 0$ (tidak mungkin $\lambda=0$ karena $y'=0$ dan $y(a)=0 \Rightarrow y\equiv 0$).</li>
    <li>Langkah 3: terapkan perbandingan dengan masalah koefisien konstan untuk menaksir rentang awal $\lambda_1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[(1+x)y']' = \lambda y$ di $[0,1]$ dengan $y(0)=y(1)=0$, karena $q=0$ dan syarat Dirichlet, pasti $\lambda_1 &gt; 0$ dan tidak ada nilai eigen nol.</li>
    <li>Latihan: buktikan bahwa dengan syarat Dirichlet dan $q(x) \ge -c$ ($c&gt;0$), seluruh nilai eigen memenuhi $\lambda_n &gt; -c/w_{\min}$ jika $w_{\min}=\min w(x)&gt;0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan rumus $\sin(n\pi x/L)$ dari Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 7A dan menyiapkan pembanding langsung untuk syarat Neumann (7C) dan Robin (7D).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menduga $\lambda=0$ adalah nilai eigen ketika $q(x)=0$ pada syarat Dirichlet, padahal solusi konstan $y=C$ hanya memenuhi $y(a)=0$ jika $C=0$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Syarat batas Neumann dan keberadaan mode nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis syarat batas Neumann $y'(a)=0, y'(b)=0$ beserta munculnya nilai eigen $\lambda_0 = 0$ ketika $q(x)\equiv 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi $\alpha_1=0, \beta_1=0$ sehingga $y'(a)=0$ dan $y'(b)=0$</li>
    <li>Suku batas energi $[-py'\bar{y}]_a^b = 0$ karena $y'(a)=y'(b)=0$</li>
    <li>Munculnya nilai eigen $\lambda_0=0$ dengan fungsi eigen konstan $y_0(x)=1$ saat $q(x)\equiv 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Neumann homogen menetapkan turunan fungsi bernilai nol di kedua ujung: $y'(a)=0$ dan $y'(b)=0$ (ekuivalen $p(a)y'(a)=p(b)y'(b)=0$ untuk masalah reguler).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $y'(a)=y'(b)=0$ ke dalam bentuk energi sehingga suku batas lenyap.</li>
    <li>Langkah 2: uji secara khusus kandidat $\lambda=0$: jika $q(x)\equiv 0$, maka $y_0(x)=1$ memenuhi persamaan dan syarat batas, sehingga $\lambda_0=0$ adalah nilai eigen.</li>
    <li>Langkah 3: jika $q(x)\ge 0$ dan tidak identik nol, maka $\lambda_1 &gt; 0$ (mode nol hilang).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[(1+x^2)y']' = \lambda (1+x)y$ di $[0,1]$ dengan $y'(0)=y'(1)=0$, mode nol $y_0(x)=1$ memberi $\lambda_0=0$. Fungsi eigen berikutnya $y_n(x)$ ($n\ge 1$) wajib memenuhi $\int_0^1 y_n(x)(1+x)\,dx = 0$ (ortogonal terhadap $y_0$ dengan bobot $w(x)=1+x$).</li>
    <li>Latihan: buktikan bahwa penambahan $q(x)=2$ pada masalah di atas menggeser nilai eigen terkecil menjadi strictly positive ($\lambda_1 &gt; 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi fisis batang terisolasi termal digunakan sebatas pengingat, bukan penurunan PDP lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 7B dan menjadi sumber contoh utama syarat ortogonalitas terhadap konstanta di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan mode nol $\lambda_0=0$ membuat ekspansi deret eigen kehilangan suku rata-rata berbobot.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Syarat batas Robin dan uji tanda parameter $h_1, h_2$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pengaruh syarat batas Robin terhadap kepositifan suku batas energi dan kemungkinan munculnya nilai eigen negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar Robin: $y'(a) - h_1 y(a) = 0$ dan $y'(b) + h_2 y(b) = 0$</li>
    <li>Evaluasi suku batas energi: $p(b)h_2|y(b)|^2 + p(a)h_1|y(a)|^2$</li>
    <li>Kriteria kepositifan tegas $\lambda_n &gt; 0$ ketika $q\ge 0$ dan $h_1, h_2 \ge 0$ (tidak keduanya nol)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Robin (konveksi/elastis) dalam konvensi standar ditulis $y'(a) - h_1 y(a) = 0$ dan $y'(b) + h_2 y(b) = 0$. Substitusi ke suku batas energi menghasilkan $[-p(x)y'\bar{y}]_a^b = p(b)h_2|y(b)|^2 + p(a)h_1|y(a)|^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: susun ulang syarat batas agar berpola $y'(a) = h_1 y(a)$ dan $y'(b) = -h_2 y(b)$.</li>
    <li>Langkah 2: baca tanda $h_1$ dan $h_2$ secara teliti (ingat tanda minus di $x=a$ dan plus di $x=b$).</li>
    <li>Langkah 3: jika $h_1\ge 0, h_2\ge 0$ (dan $q\ge 0$), maka $\lambda_n\ge 0$; jika salah satu $h_i&lt;0$, uji kemungkinan nilai eigen negatif $\lambda&lt;0$ secara eksplisit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0$ dan $y'(1) + h y(1) = 0$, untuk $h=-2 &lt; -1$ muncul satu nilai eigen negatif $\lambda = -\kappa^2$ yang memenuhi $\tanh\kappa = \kappa/2$ (secara numerik $\kappa \approx 1{,}9150 \Rightarrow \lambda_1 \approx -3{,}6672$).</li>
    <li>Latihan: verifikasi secara numerik bahwa untuk $h=-0{,}5$ (yakni $-1 &lt; h &lt; 0$), persamaan $\tanh\kappa = \kappa/0{,}5 = 2\kappa$ tidak memiliki akar $\kappa&gt;0$ sehingga tidak ada nilai eigen negatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan grafik akar transenden $\tan\mu = -\mu/h$ hanya sebagai uji keberadaan nilai eigen negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa tanda koefisien batas Robin sangat menentukan pada uji kepositifan Rayleigh di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling umum ialah mengira semua masalah Sturm-Liouville dengan $q\ge 0$ memiliki $\lambda_n \ge 0$ tanpa mengecek tanda $h_1$ dan $h_2$ pada syarat batas Robin.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Syarat batas campuran Dirichlet-Neumann dan variasi ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kombinasi berbeda di ujung kiri dan kanan seperti Dirichlet di $a$ dan Neumann/Robin di $b$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi $y(a)=0, y'(b)=0$ dan sebaliknya $y'(a)=0, y(b)=0$</li>
    <li>Bukti hilangnya mode nol ketika minimal satu ujung berjenis Dirichlet</li>
    <li>Konsistensi tanda energi untuk ujung campuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas campuran memasangkan tipe batas berbeda pada $x=a$ dan $x=b$ namun tetap terpisah. Suku batas Green lenyap per ujung secara independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: evaluasi kontribusi suku batas energi di $x=a$ dan $x=b$ secara terpisah.</li>
    <li>Langkah 2: periksa apakah fungsi konstan nontrivial memenuhi kedua syarat batas (jika ada Dirichlet atau Robin dengan $h&gt;0$, jawabannya tidak).</li>
    <li>Langkah 3: rangkum batas bawah tanda nilai eigen dari jumlah suku energi dan batas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi/2]$ dengan $y(0)=0, y'(\pi/2)=0$, kontribusi energi di $0$ dan $\pi/2$ sama-sama nol, sehingga $\lambda_n = (2n-1)^2$ ($n=1,2,\dots$) dengan $\lambda_1=1$ dan fungsi eigen $\sin((2n-1)x)$.</li>
    <li>Latihan: periksa apakah masalah $-[(1+x)y']'=\lambda y$ di $[0,1]$ dengan $y'(0)=0$ dan $y(1)=0$ memiliki nilai eigen nol atau negatif. (Jawaban: tidak, seluruh $\lambda_n &gt; 0$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kasus terpisah homogen; batas campuran terkopel masuk ke Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 7B–7D dalam pola uji per ujung yang praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa syarat Dirichlet di satu ujung saja sudah cukup untuk mematikan mode konstan $\lambda=0$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi simetri syarat batas terpisah dengan pasangan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa aljabar untuk menguji apakah dua syarat batas terpisah benar-benar real, homogen, dan swaadjoin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan homogenitas (tidak ada konstanta bebas non-nol)</li>
    <li>Pengecekan realitas rasio koefisien $\alpha_1/\alpha_2 \in \mathbb{R}\cup\{\infty\}$</li>
    <li>Uji kasus khusus syarat batas kompleks tak simetris sebagai contoh tandingan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas terpisah swaadjoin harus memiliki rasio koefisien $\alpha_1/\alpha_2$ dan $\beta_1/\beta_2$ bernilai real (atau $\infty$ bila $\alpha_2=0$ atau $\beta_2=0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa apakah ruas kanan kedua syarat batas sama dengan $0$.</li>
    <li>Langkah 2: jika ada bilangan kompleks, bagi seluruh syarat dengan koefisien tak nol dan periksa apakah rasio bernilai real.</li>
    <li>Langkah 3: uji ekspresi $y(a)\bar{v}'(a) - y'(a)\bar{v}(a)$ untuk memastikan tepat sama dengan $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: syarat $i\,y(0) + 2i\,y'(0) = 0$ tampak kompleks, tetapi dibagi $i$ menjadi $y(0) + 2y'(0) = 0$ (rasio real $1/2$), sehingga tetap swaadjoin! Sebaliknya, $y(0) + i\,y'(0) = 0$ memberi $y(0)\bar{v}'(0)-y'(0)\bar{v}(0) = -2i\,y'(0)\bar{v}'(0)\ne 0$, gagal swaadjoin.</li>
    <li>Latihan: uji apakah syarat $y(0)=0$ dan $y'(1)+i\,y(1)=0$ menghasilkan nilai eigen yang dijamin real.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat batas non-swaadjoin (teori spektral non-Hermitian).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi transisi ke syarat batas tak terpisah pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak syarat batas hanya karena terlihat memuat faktor $i$, tanpa memeriksa apakah rasionya tetap real.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Syarat batas periodik dan kopel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji syarat batas tak terpisah (periodik, anti-periodik, dan kopel matriks K dengan det(K)=1), syarat p(a)=p(b), serta perbandingannya terhadap syarat batas terpisah.</p>

  <details>
  <summary><h3>A. Syarat batas periodik dan syarat $p(a) = p(b)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kapan syarat batas periodik $y(a)=y(b), y'(a)=y'(b)$ menjamin kesimetrian operator Sturm-Liouville.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y(a)=y(b), y'(a)=y'(b)$ ke rumus batas Green</li>
    <li>Munculnya syarat mutlak $[p(b)-p(a)]W(y,v)(b) = 0 \iff p(a)=p(b)$</li>
    <li>Makna fisis kontinuitas suhu dan fluks pada cincin tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk syarat batas periodik $y(a)=y(b)$ dan $y'(a)=y'(b)$, suku batas Green menjadi $[p(b)-p(a)](y(b)v'(b)-y'(b)v(b))$. Suku ini lenyap untuk semua fungsi uji jika dan hanya jika $p(a)=p(b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek syarat $p(a)=p(b)&gt;0$ pada selang terbatas $[a,b]$.</li>
    <li>Langkah 2: jika $p(a)\ne p(b)$, syarat periodik $y'(a)=y'(b)$ tidak swaadjoin; ganti dengan kontinuitas fluks $p(a)y'(a)=p(b)y'(b)$.</li>
    <li>Langkah 3: verifikasi kembali $[p(x)W(y,v)]_a^b = 0$ secara langsung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[(2+\cos x)y']' = \lambda y$ di $[-\pi,\pi]$, $p(-\pi)=p(\pi)=1$, sehingga syarat $y(-\pi)=y(\pi), y'(-\pi)=y'(\pi)$ benar-benar swaadjoin.</li>
    <li>Latihan: tunjukkan bahwa pada $-[(1+x)y']'=\lambda y$ di $[0,1]$, syarat batas periodik terkopel swaadjoin yang benar adalah $y(0)=y(1)$ dan $y'(0)=2y'(1)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori Floquet untuk persamaan Hill/Mathieu pada seluruh garis real berada di luar cakupan inti bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 6B dan menyiapkan contoh utama multiplisitas dua di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $y'(a)=y'(b)$ secara otomatis padahal $p(a)\ne p(b)$ merusak simetri operator dan dapat memunculkan nilai eigen kompleks.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Syarat batas anti-periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sifat swaadjoin dan struktur spektral syarat batas anti-periodik $y(a)=-y(b), y'(a)=-y'(b)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda negatif yang saling meniadakan dalam hasil kali $y(b)v'(b)-y'(b)v(b)$</li>
    <li>Syarat $p(a)=p(b)$ tetap wajib untuk simetri</li>
    <li>Hilangnya mode nol $\lambda_0=0$ dibanding kasus periodik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas anti-periodik didefinisikan oleh $y(b)=-y(a)$ dan $y'(b)=-y'(a)$ (atau $p(b)y'(b)=-p(a)y'(a)$). Karena $(-1)(-1)=+1$, nilai $p(b)W(y,v)(b)$ sama dengan $p(a)W(y,v)(a)$ ketika $p(a)=p(b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $y(b)=-y(a)$ dan $v'(b)=-v'(a)$ ke $W(y,v)(b)$.</li>
    <li>Langkah 2: perhatikan tanda minus saling menghilangkan sehingga $W(y,v)(b)=W(y,v)(a)$.</li>
    <li>Langkah 3: cari nilai eigen dengan uji fungsi trigonometri berfrekuensi setengah-ganjil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi]$ dengan $y(\pi)=-y(0)$ dan $y'(\pi)=-y'(0)$, solusi nontrivial terjadi pada $\lambda_n = (2n-1)^2$ ($n=1,2,\dots$) dengan dua fungsi eigen bebas linear $\cos((2n-1)x)$ dan $\sin((2n-1)x)$ untuk setiap $n$.</li>
    <li>Latihan: buktikan bahwa untuk $-y''=\lambda y$ pada $[0,\pi]$ dengan syarat anti-periodik, $\lambda=0$ bukan nilai eigen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji anti-periodik sebagai ilustrasi syarat batas kopel paling sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8A dan memperluas variasi syarat batas untuk Bab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira tanda minus pada $y(b)=-y(a)$ membuat operator tidak simetris.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Syarat batas kopel umum berbasis matriks $K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan seluruh syarat batas kopel swaadjoin dalam bentuk matriks $K \in \mathbb{R}^{2\times 2}$ menurut formulasi Zettl.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi $\begin{pmatrix} y(b) \\ p(b)y'(b) \end{pmatrix} = e^{i\gamma} K \begin{pmatrix} y(a) \\ p(a)y'(a) \end{pmatrix}$</li>
    <li>Syarat determinan $\det(K) = 1$ untuk keswaadjoinan real</li>
    <li>Pengecekan periodik ($K=I$) dan anti-periodik ($K=-I$) sebagai kasus khusus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam formulasi kuasi-turunan Zettl, syarat batas kopel real homogen berbentuk $\mathbf{Y}(b) = K\mathbf{Y}(a)$ dengan $\mathbf{Y} = (y, py')^T$ dan $K\in\mathbb{R}^{2\times 2}$. Syarat ini swaadjoin jika dan hanya jika $\det(K)=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis vektor keadaan kuasi-turunan $\mathbf{Y}(x) = [y(x),\, p(x)y'(x)]^T$.</li>
    <li>Langkah 2: perhatikan bahwa konkomitan Green dapat ditulis sebagai $\det[\mathbf{Y}(x), \mathbf{V}(x)]$.</li>
    <li>Langkah 3: gunakan sifat determinan $\det[K\mathbf{Y}(a), K\mathbf{V}(a)] = \det(K)\det[\mathbf{Y}(a), \mathbf{V}(a)]$, sehingga suku batas lenyap tepat ketika $\det(K)=1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk syarat kopel $y(b)=2y(a)$ dan $p(b)y'(b)=\frac{1}{2}p(a)y'(a)$, matriksnya $K=\mathrm{diag}(2, 1/2)$ dengan $\det(K)=1$, sehingga operator tetap swaadjoin!</li>
    <li>Latihan: uji matriks $K=\begin{pmatrix}1 &amp; 1 \\ 0 &amp; 1\end{pmatrix}$ (artinya $y(b)=y(a)+p(a)y'(a), p(b)y'(b)=p(a)y'(a)$) dan verifikasi bahwa $\det(K)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus kopel kompleks dengan faktor fase $e^{i\gamma}$ ($\gamma\in(-\pi,\pi]$) cukup disebutkan sebagai perluasan umum tanpa analisis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 8A dan 8B ke dalam satu uji determinan yang ringkas dan umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan vektor $(y, y')^T$ tanpa faktor $p(x)$ menyebabkan syarat $\det(K)=1$ salah saat $p(a)\ne p(b)$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>D. Kriteria batas energi pada masalah periodik dan kopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suku batas energi $[-p(x)y'\bar{y}]_a^b$ bernilai nol atau tak negatif pada syarat batas terkopel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lenyapnya suku batas energi pada periodik dan anti-periodik dengan $p(a)=p(b)$</li>
    <li>Kasus matriks $K$ umum di mana suku batas energi tidak otomatis nol</li>
    <li>Cara mengevaluasi bentuk kuadrat batas dari entri matriks $K$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada syarat batas periodik ($K=I$) maupun anti-periodik ($K=-I$) dengan $p(a)=p(b)$, suku batas energi $[-p(x)y'(x)\bar{y}(x)]_a^b$ identik nol. Untuk $K$ segitiga atas seperti $\begin{pmatrix}1 &amp; c\\0 &amp; 1\end{pmatrix}$, suku batas energi bernilai $-c|p(a)y'(a)|^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $\mathbf{Y}(b)=K\mathbf{Y}(a)$ ke dalam $-p(b)y'(b)\bar{y}(b) + p(a)y'(a)\bar{y}(a)$.</li>
    <li>Langkah 2: sederhanakan menjadi bentuk kuadrat dalam $y(a)$ dan $p(a)y'(a)$.</li>
    <li>Langkah 3: periksa tanda bentuk kuadrat tersebut untuk menentukan apakah $\lambda_1 \ge \min(q/w)$ tetap berlaku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $K=\begin{pmatrix}1 &amp; c\\0 &amp; 1\end{pmatrix}$, $-p(b)y'(b)\bar{y}(b)+p(a)y'(a)\bar{y}(a) = -p(a)y'(a)(\bar{y}(a)+c\,p(a)\bar{y}'(a))+p(a)y'(a)\bar{y}(a) = -c|p(a)y'(a)|^2$. Bila $c\le 0$, suku batas tak negatif!</li>
    <li>Latihan: hitung suku batas energi untuk $K=\begin{pmatrix}1 &amp; 0\\k &amp; 1\end{pmatrix}$ dan tentukan syarat tanda $k$ agar suku batas tak negatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji tanda praktis; klasifikasi lengkap masalah left-definite ada di literatur riset Zettl.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat batas kopel Bab 8C ke bentuk energi Bab 4E dan hasil bagi Rayleigh Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\det(K)=1$ otomatis membuat suku batas energi bernilai nol seperti pada kasus periodik.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan perilaku batas terpisah vs terkopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dampak struktural syarat batas terpisah dan terkopel terhadap kesederhanaan nilai eigen, osilasi, dan ekspansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terpisah: seluruh $\lambda_n$ sederhana, tepat $n-1$ akar interior</li>
    <li>Terkopel: $\lambda_n$ boleh bermultiplisitas $2$, jumlah akar pada selang berpasangan</li>
    <li>Realitas nilai eigen dan ortogonalitas berbobot tetap berlaku di kedua kelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baik syarat batas terpisah maupun kopel swaadjoin sama-sama menjamin nilai eigen real dan ortogonalitas berbobot $w(x)$ antar nilai eigen berbeda. Perbedaan utamanya terletak pada batas atas multiplisitas ($1$ untuk terpisah, $2$ untuk kopel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kenali apakah syarat batas hanya melibatkan satu ujung per persamaan (terpisah) atau mencampur kedua ujung (kopel).</li>
    <li>Langkah 2: pada kasus terkopel, siapkan diri menemukan dua fungsi eigen bebas linear pada nilai eigen yang sama.</li>
    <li>Langkah 3: terapkan proses Gram-Schmidt berbobot bila perlu mengortogonalisasi dua fungsi eigen dengan $\lambda$ yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada masalah periodik $-y''=\lambda y$ di $[-\pi,\pi]$, fungsi $y_{n,1}=\cos nx$ dan $y_{n,2}=\sin nx$ berbagi $\lambda_n=n^2$ dan kebetulan sudah ortogonal. Pada koefisien tak konstan, kombinasi linear umumnya perlu diortogonalisasi terhadap $w(x)$.</li>
    <li>Latihan: jelaskan mengapa syarat batas Dirichlet tidak pernah dapat menghasilkan dua fungsi eigen bebas linear untuk satu $\lambda$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal teorema multiplisitas disediakan lengkap pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan fondasi ruang Hilbert berbobot $L^2_w(a,b)$ pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus ekspansi fungsi eigen satu-fungsi per $\lambda_n$ pada masalah periodik tanpa memeriksa kemungkinan multiplisitas dua.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Ruang fungsi berbobot dan hasil kali dalam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun wadah geometris L^2_w(a,b), hasil kali dalam dan norma berbobot, ketidaksamaan Cauchy-Schwarz, penulisan operator Ty=lambda y yang simetris, serta normalisasi himpunan ortonormal.</p>

  <details>
  <summary><h3>A. Definisi ruang fungsi berbobot $L^2_w(a,b)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang fungsi terintegralkan kuadrat terhadap fungsi berat $w(x)&gt;0$ sebagai wadah alami teori Sturm-Liouville.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keanggotaan $\int_a^b |f(x)|^2 w(x)\,dx &lt; \infty$</li>
    <li>Sifat ruang vektor dan penutupan terhadap kombinasi linear</li>
    <li>Peran $L^2_w(a,b)$ pada selang terbatas maupun tak terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi berat terukur $w(x)&gt;0$ pada $(a,b)$, ruang berbobot $L^2_w(a,b)$ adalah himpunan fungsi bernilai kompleks (modulo kesamaan hampir di mana-mana) sehingga $\int_a^b |f(x)|^2 w(x)\,dx &lt; \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis integral energi bobot $\int_a^b |f(x)|^2 w(x)\,dx$.</li>
    <li>Langkah 2: periksa konvergensi integral di seluruh interior dan khususnya di sekitar titik singular/ujung tak terbatas.</li>
    <li>Langkah 3: simpulkan $f\in L^2_w(a,b)$ hanya jika integral bernilai berhingga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $(0,1)$ dengan bobot $w(x)=x$, fungsi $f(x)=x^{-1/2}$ memiliki $|f(x)|^2 w(x) = x^{-1}\cdot x = 1$, sehingga $\int_0^1 1\,dx = 1 &lt; \infty$. Jadi $f\in L^2_x(0,1)$ walau $f\notin L^2(0,1)$!</li>
    <li>Latihan: uji apakah $f(x)=x$ termasuk dalam ruang Hermite $L^2_{e^{-x^2}}(-\infty,\infty)$ dan hitung normanya ($\int_{-\infty}^\infty x^2 e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2} \approx 0{,}8862$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi ukuran Lebesgue dan bukti kelengkapan (completeness) Riesz-Fischer cukup dikutip sebagai landasan ruang Hilbert.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fungsi berat Bab 5A ke geometri hasil kali dalam pada Subbab 9B–9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi yang tak terbatas di ujung selang otomatis keluar dari $L^2_w(a,b)$ tanpa mengalikan $|f|^2$ dengan $w(x)$ terlebih dahulu.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>B. Hasil kali dalam berbobot dan norma terinduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan hasil kali dalam $\langle f,g\rangle_w$ serta norma $\|f\|_w$ beserta seluruh aksiomanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\langle f,g\rangle_w = \int_a^b f(x)\overline{g(x)}\,w(x)\,dx$</li>
    <li>Aksioma sesquilinearitas, simetri konjugat, dan definit positif (berkat $w(x)&gt;0$)</li>
    <li>Norma berbobot $\|f\|_w = \sqrt{\langle f,f\rangle_w}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali dalam berbobot pada $L^2_w(a,b)$ didefinisikan sebagai $\langle f,g\rangle_w = \int_a^b f(x)\overline{g(x)}\,w(x)\,dx$. Karena $w(x)&gt;0$ pada $(a,b)$, maka $\|f\|_w^2 = \int_a^b |f(x)|^2 w(x)\,dx = 0 \iff f = 0$ hampir di mana-mana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pastikan faktor konjugat kompleks konsisten (linear pada argumen pertama, konjugat-linear pada kedua).</li>
    <li>Langkah 2: selalu sertakan $w(x)$ di dalam integrand sebelum mengintegralkan.</li>
    <li>Langkah 3: hitung norma dengan mengambil akar kuadrat dari $\langle f,f\rangle_w$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $[1,e]$ dengan $w(x)=x^{-1}$, norma $y_1(x)=\sin(\pi\ln x)$ adalah $\|y_1\|_w^2 = \int_1^e \sin^2(\pi\ln x)\,x^{-1}\,dx = \int_0^1 \sin^2(\pi t)\,dt = \frac{1}{2}$, sehingga $\|y_1\|_w = 1/\sqrt{2} \approx 0{,}7071$.</li>
    <li>Latihan: hitung $\|x\|_w$ pada $[0,2]$ dengan $w(x)=x$ (hasil: $\sqrt{\int_0^2 x^3\,dx} = \sqrt{4} = 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Sobolev berbobot orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa geometris utama pada Bab 10 (realitas) dan Bab 11 (ortogonalitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah melupakan konjugasi kompleks $\overline{g(x)}$ saat bekerja dengan fungsi eigen kompleks pada masalah periodik bentuk eksponensial $e^{inx}$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>C. Ketidaksamaan Cauchy-Schwarz dan segitiga berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketidaksamaan Cauchy-Schwarz dalam $L^2_w(a,b)$ untuk memastikan konvergensi hasil kali dalam dan stabilitas estimasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $|\langle f,g\rangle_w| \le \|f\|_w \|g\|_w$</li>
    <li>Akibat langsung ketidaksamaan segitiga $\|f+g\|_w \le \|f\|_w + \|g\|_w$</li>
    <li>Aplikasi pada keterhinggaan koefisien Fourier-umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $f, g \in L^2_w(a,b)$, berlaku ketidaksamaan Cauchy-Schwarz berbobot $|\langle f,g\rangle_w| \le \|f\|_w \|g\|_w$, dengan kesamaan jika dan hanya jika $f$ dan $g$ bergantung linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi bahwa $f\in L^2_w$ dan $g\in L^2_w$ keduanya berhingga.</li>
    <li>Langkah 2: terapkan batas atas $|\langle f,g\rangle_w| \le \|f\|_w \|g\|_w$ untuk menjamin integral $\langle f,g\rangle_w$ absolut konvergen.</li>
    <li>Langkah 3: gunakan untuk membatasi koefisien ekspansi $|c_n| = |\langle f,\phi_n\rangle_w| \le \|f\|_w$ bila $\|\phi_n\|_w=1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $[0,1]$ dengan $w(x)=x$, ambil $f(x)=1$ ($\|f\|_w=1/\sqrt{2}$) dan $g(x)=x$ ($\|g\|_w=1/2$). Hitung $\langle f,g\rangle_w = \int_0^1 x^2\,dx = 1/3 \approx 0{,}3333$, sedangkan $\|f\|_w\|g\|_w = 1/(2\sqrt{2}) \approx 0{,}3536$. Jelas $0{,}3333 \le 0{,}3536$.</li>
    <li>Latihan: buktikan bahwa pada kasus kesamaan $\langle f,g\rangle_w = \|f\|_w\|g\|_w$, berlaku $f=cg$ dengan $c\ge 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti cukup menggunakan diskriminan kuadratik $\|f+tg\|_w^2 \ge 0$ tanpa teori ruang Banach abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung ketunggalan dan keterbatasan koefisien ekspansi eigen di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Cauchy-Schwarz tanpa memeriksa apakah salah satu fungsi memiliki norma berbobot tak hingga.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>D. Menulis ulang masalah Sturm-Liouville sebagai $T y = \lambda y$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformulasikan ulang $L[y]=\lambda wy$ ke bentuk operator eigen murni $T[y] := \frac{1}{w(x)}L[y] = \lambda y$ di $L^2_w(a,b)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $T[y] = \frac{1}{w(x)}\left(-[p(x)y']' + q(x)y\right)$</li>
    <li>Kesetaraan $\langle Ty, v\rangle_w = \int_a^b L[y]\bar{v}\,dx$ (faktor $w$ saling meniadakan)</li>
    <li>Bukti simetri $\langle Ty, v\rangle_w = \langle y, Tv\rangle_w$ dari rumus batas Green</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mendefinisikan $T[y] = w(x)^{-1}L[y]$, masalah Sturm-Liouville berubah menjadi persamaan nilai eigen standar $Ty = \lambda y$ pada ruang Hilbert $L^2_w(a,b)$, dan operator $T$ simetris tepat ketika $[p(y\bar{v}'-y'\bar{v})]_a^b = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: bagi kedua ruas $L[y]=\lambda w(x)y$ dengan $w(x)&gt;0$.</li>
    <li>Langkah 2: periksa $\langle Ty, v\rangle_w - \langle y, Tv\rangle_w = \int_a^b (L[y]\bar{v} - y\overline{L[v]})\,dx$.</li>
    <li>Langkah 3: terapkan rumus batas Green Bab 4D untuk mereduksi selisih menjadi suku batas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[xy']' = \lambda xy$ di $[1,2]$, $T[y] = -\frac{1}{x}(xy')' = -y'' - \frac{1}{x}y'$. Meski $T$ tampak tidak swaadjoin formal dalam $L^2(1,2)$, ia tetap simetris penuh dalam ruang berbobot $L^2_x(1,2)$!</li>
    <li>Latihan: buktikan bahwa jika $w(x)=x$ pada $[1,2]$ dengan $y(1)=y(2)=0$, maka $\langle Ty, v\rangle_x = \langle y, Tv\rangle_x$ untuk $y(x)=(x-1)(x-2)$ dan $v(x)=\sin(\pi(x-1))$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori spektral operator swaadjoin tak terbatas secara abstrak (teorema resolven/spektral Hilbert).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani aljabar matriks simetris ($A=A^T$) ke operator Sturm-Liouville sehingga teorema realitas (Bab 10) dan ortogonalitas (Bab 11) menjadi sangat transparan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesimetrian $T$ memakai hasil kali dalam tanpa bobot $w(x)$ menghasilkan kesimpulan keliru bahwa $T$ tidak simetris.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Normalisasi fungsi eigen dan himpunan ortonormal berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk himpunan fungsi eigen ortonormal $\{\phi_n\}$ dengan $\|\phi_n\|_w = 1$ sebagai basis ekspansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala normalisasi $\phi_n(x) = y_n(x)/\|y_n\|_w$</li>
    <li>Notasi delta Kronecker $\langle \phi_m, \phi_n\rangle_w = \delta_{mn}$</li>
    <li>Ketidaksamaan Bessel $\sum_{n=1}^N |\langle f,\phi_n\rangle_w|^2 \le \|f\|_w^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah barisan fungsi eigen $\{\phi_n\}$ disebut <strong>ortonormal terhadap bobot $w$</strong> bila $\langle \phi_m, \phi_n\rangle_w = \delta_{mn}$ ($1$ jika $m=n$, $0$ jika $m\ne n$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: hitung konstanta normalisasi $c_n = \left(\int_a^b |y_n(x)|^2 w(x)\,dx\right)^{1/2}$.</li>
    <li>Langkah 2: definisikan $\phi_n(x) = y_n(x)/c_n$.</li>
    <li>Langkah 3: verifikasi kembali $\int_a^b |\phi_n(x)|^2 w(x)\,dx = 1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,L]$ dengan Dirichlet, $y_n(x)=\sin(n\pi x/L)$ memiliki $\|y_n\|_1 = \sqrt{L/2}$, sehingga basis ortonormalnya $\phi_n(x) = \sqrt{2/L}\sin(n\pi x/L)$.</li>
    <li>Latihan: normalisasi $y_n(x) = \sin(n\pi \ln x)$ pada $[1,e]$ terhadap fungsi berat $w(x)=x^{-1}$. (Jawaban: $\phi_n(x) = \sqrt{2}\sin(n\pi\ln x)$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kesamaan Parseval (kelengkapan basis) diuraikan secara operasional di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan seluruh kerangka ruang Hilbert bagi Bab 10–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan akar integral ($\sqrt{\|y_n\|_w^2}$) dan malah membagi dengan $\|y_n\|_w^2$ saat menormalisasi fungsi eigen.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Kriteria realitas dan keterbatasan nilai eigen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema realitas nilai eigen, keberadaan basis eigen real, contoh tandingan ketika hipotesis dilanggar, uji tanda berbasis energi, serta sifat barisan spektrum menuju tak hingga.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti teorema realitas nilai eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara ketat bahwa seluruh nilai eigen masalah Sturm-Liouville reguler maupun periodik swaadjoin wajib bernilai real.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis wajib: koefisien $p, q, w$ real, $w(x)&gt;0$, syarat batas swaadjoin</li>
    <li>Langkah bukti: $(\lambda - \bar{\lambda})\|y\|_w^2 = \langle Ty, y\rangle_w - \langle y, Ty\rangle_w = 0$</li>
    <li>Penarikan kesimpulan $\lambda = \bar{\lambda} \implies \lambda \in \mathbb{R}$ karena $\|y\|_w^2 &gt; 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Realitas Sturm-Liouville:</strong> Apabila $p, q, w$ bernilai real dengan $w(x)&gt;0$ pada $(a,b)$ dan syarat batas homogen membuat suku batas Green lenyap, maka setiap nilai eigen $\lambda$ dari masalah Sturm-Liouville bersifat real ($\lambda \in \mathbb{R}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: andaikan $\lambda\in\mathbb{C}$ nilai eigen dengan fungsi eigen nontrivial $y$.</li>
    <li>Langkah 2: konjugasikan seluruh persamaan dan syarat batas untuk memperoleh $T\bar{y} = \bar{\lambda}\bar{y}$.</li>
    <li>Langkah 3: terapkan kesimetrian $\langle Ty, y\rangle_w = \langle y, Ty\rangle_w$ sehingga $(\lambda-\bar{\lambda})\int_a^b |y|^2 w\,dx = 0$. Karena $y\not\equiv 0$ dan $w&gt;0$, integral positif tegas sehingga $\lambda=\bar{\lambda}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''+2y=\lambda y$ di $[0,1]$ dengan $y(0)=y(1)=0$, nilai eigen tidak mungkin berupa $2+i$ atau $-i$ karena operator simetris dalam $L^2_1(0,1)$.</li>
    <li>Latihan: jelaskan di langkah mana pembuktian gagal apabila $w(x)$ diperbolehkan berubah tanda di dalam $(a,b)$ (indefinite Sturm-Liouville).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pula untuk masalah singular asalkan suku batas limit lenyap dan $y\in L^2_w(a,b)$.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan teorema kriteria nilai eigen pertama dalam Buku 30, memakai langsung Bab 4D dan Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\int_a^b |y|^2 w\,dx &gt; 0$ tetap berlaku bila $w(x)$ memiliki tanda positif dan negatif di dalam selang.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Eksistensi fungsi eigen bernilai real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa karena $\lambda$ real, setiap fungsi eigen kompleks selalu dapat dipilih bernilai real.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan $y(x) = u(x) + i\,v(x)$ menjadi bagian real dan imajiner</li>
    <li>Pembuktian bahwa $u$ dan $v$ masing-masing memenuhi persamaan dan syarat batas</li>
    <li>Minimal satu dari $u$ atau $v$ nontrivial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap nilai eigen real $\lambda$ dari operator real dengan syarat batas real, jika $y=u+iv$ adalah fungsi eigen nontrivial, maka $u=\mathrm{Re}(y)$ dan $v=\mathrm{Im}(y)$ keduanya memenuhi persamaan diferensial dan syarat batas yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $y=u+iv$ ke $L[y]=\lambda wy$ dan pisahkan bagian real dan imajiner.</li>
    <li>Langkah 2: substitusikan pula ke syarat batas homogen real; karena koefisien real, $u$ dan $v$ memenuhi syarat batas masing-masing.</li>
    <li>Langkah 3: pilih salah satu yang tidak identik nol (atau keduanya pada kasus periodik bermultiplisitas dua) sebagai basis real.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada masalah periodik $-y''=\lambda y$ di $[-\pi,\pi]$ dengan $\lambda_n=n^2$, fungsi eigen kompleks $e^{inx} = \cos nx + i\sin nx$ langsung terpisah menjadi dua fungsi eigen real $\cos nx$ dan $\sin nx$.</li>
    <li>Latihan: tunjukkan bahwa pada masalah reguler (multiplisitas $1$), bagian real $u$ dan imajiner $v$ selalu merupakan kelipatan real satu sama lain.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus syarat batas kopel kompleks $e^{i\gamma}K$ ($\gamma\notin\{0,\pi\}$) dapat memiliki fungsi eigen intrinsik kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Membenarkan penggunaan fungsi eigen real sepanjang pembahasan osilasi dan nol fungsi eigen pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira tidak boleh memakai $e^{inx}$ saat menghitung; boleh saja, tetapi basis realnya selalu dapat dipulihkan dari bagian real dan imajiner.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa nilai eigen tak bisa kompleks pada sistem fisik konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan realitas nilai eigen dengan ketiadaan osilasi teredam atau ledakan eksponensial tak terkendali pada masalah batas swaadjoin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi $\lambda$ real terhadap mode waktu $e^{-\lambda t}$ (difusi) atau $e^{\pm i\sqrt{\lambda}t}$ (gelombang)</li>
    <li>Makna hilangnya bagian imajiner $\mathrm{Im}(\lambda)=0$ sebagai ketiadaan disipasi fasa buatan</li>
    <li>Peran tanda $\mathrm{Re}(\lambda)$ dalam kestabilan solusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemisahan variabel, $\lambda \in \mathbb{R}$ memastikan persamaan difusi murni menghasilkan peluruhan/pertumbuhan monoton $e^{-\lambda t}$ tanpa osilasi spurious, sedangkan persamaan gelombang murni dengan $\lambda&gt;0$ menghasilkan osilasi harmonik stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: setelah menemukan $\lambda_n \in \mathbb{R}$, periksa tanda $\lambda_n$.</li>
    <li>Langkah 2: pada model difusi $T'=-\lambda T$, pastikan $\lambda_n\ge 0$ agar solusi tidak meledak saat $t\to\infty$.</li>
    <li>Langkah 3: jika muncul $\lambda_1 &lt; 0$ (misalnya akibat Robin $h&lt;0$), tafsirkan sebagai instabilitas fisis sumber panas batas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada masalah Robin Subbab 7D dengan $h=-2$, nilai eigen $\lambda_1 \approx -3{,}6672$ tetap <em>real</em> tetapi negatif, sehingga mode panas $e^{+3{,}6672 t}$ tumbuh tanpa batas secara fisis (umpan balik panas di ujung kanan).</li>
    <li>Latihan: jelaskan mengapa sistem difusi dengan koefisien konveksi $h_1, h_2 &gt; 0$ di kedua ujung tidak pernah memiliki mode tumbuh eksponensial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan stabilitas PDP lengkap tetap menjadi cakupan rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi fisis langsung di balik teorema abstrak Subbab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan 'realitas nilai eigen' ($\lambda\in\mathbb{R}$) dengan 'kepositifan nilai eigen' ($\lambda&gt;0$); keduanya adalah klaim yang berbeda.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Analisis contoh tandingan: gagalnya realitas saat hipotesis dilanggar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara konkret bagaimana pelanggaran satu hipotesis (koefisien tak real, syarat batas tak simetris, atau $w$ berubah tanda) dapat memicu nilai eigen kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan 1: syarat batas tak simetris $y(0)=0, y'(1)=i\,y(1)$</li>
    <li>Contoh tandingan 2: operator non-swaadjoin $y''+2y'+\lambda y=0$ tanpa bobot tepat</li>
    <li>Contoh tandingan 3: masalah tak tentu dengan $w(x)=\mathrm{sgn}(x)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hipotesis pada Teorema Realitas Sturm-Liouville bersifat esensial. Contoh tandingan membantu pembaca mendeteksi sejak dini mengapa suatu sistem mungkin memiliki spektrum kompleks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek satu per satu keempat hipotesis: $p,q,w$ real; $w&gt;0$; syarat batas swaadjoin; dan keterintegralan norma.</li>
    <li>Langkah 2: apabila salah satu gagal, jangan lagi mengasumsikan $\lambda\in\mathbb{R}$.</li>
    <li>Langkah 3: selesaikan persamaan karakteristik langsung pada bidang kompleks $\mathbb{C}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0$ dan $y'(1)=iy(1)$, substitusi $y(x)=\sin(\sqrt{\lambda}x)$ memberi persamaan karakteristik $\sqrt{\lambda}\cos\sqrt{\lambda} = i\sin\sqrt{\lambda}$, yang tidak memiliki akar real positif tak nol karena $\cot\sqrt{\lambda} = i/\sqrt{\lambda}$ ruas kiri real dan ruas kanan imajiner murni!</li>
    <li>Latihan: tunjukkan bahwa untuk masalah di atas juga tidak ada akar negatif $\lambda=-\kappa^2$ ($\kappa&gt;0$) sehingga seluruh nilai eigennya wajib kompleks sejati.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperdalam teori spektral operator non-self-adjoint atau ruang Krein.</p>

  <h4>Keterkaitan</h4>
  <p>Menajamkan pemahaman batas keberlakuan Subbab 10A sebelum beralih ke uji tanda.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kegagalan satu contoh kecil sebagai 'kesalahan pembulatan' padahal secara struktural syarat batasnya memang tak swaadjoin.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Kriteria tanda nilai eigen melalui bentuk kuadrat energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara cepat apakah seluruh nilai eigen positif, tak negatif, atau mungkin negatif dari $p, q, h_1, h_2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\lambda = \frac{\int_a^b (p|y'|^2 + q|y|^2)\,dx + [p(a)h_1|y(a)|^2 + p(b)h_2|y(b)|^2]}{\int_a^b w|y|^2\,dx}$</li>
    <li>Kasus 1: $q\ge 0, h_1\ge 0, h_2\ge 0 \implies \lambda_n \ge 0$</li>
    <li>Kasus 2: syarat cukup $\lambda_n &gt; 0$ tegas (minimal satu di antara $q$, Dirichlet, atau $h_i&gt;0$ aktif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari bentuk kuadrat energi (Subbab 4E), tanda nilai eigen $\lambda$ dikontrol oleh tanda $q(x)$ pada $[a,b]$ serta tanda parameter Robin $h_1, h_2$ di titik ujung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis masalah dalam konvensi positif $-[py']'+qy=\lambda wy$ dengan $p&gt;0, w&gt;0$.</li>
    <li>Langkah 2: periksa apakah $q(x)\ge 0$ pada $[a,b]$ dan suku batas energi tak negatif.</li>
    <li>Langkah 3: uji secara terpisah apakah $\lambda=0$ mungkin (hanya bila $q\equiv 0$ dan seluruh suku batas lenyap untuk fungsi konstan).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $-[(1+x)y']' + (2+x^2)y = \lambda e^x y$ pada $[0,1]$ dengan $y'(0)=0, y'(1)=0$, karena $q(x)=2+x^2\ge 2&gt;0$, diperoleh batas bawah langsung $\lambda_1 \ge \min\frac{2+x^2}{e^x} \ge \frac{2}{e} \approx 0{,}7358 &gt; 0$.</li>
    <li>Latihan: tentukan batas bawah sederhana bagi $\lambda_1$ untuk $-y'' + (4+\sin x)y = \lambda (1+x)y$ pada $[0,\pi]$ dengan syarat Dirichlet. (Petunjuk: $q\ge 3$ dan $w\le 1+\pi$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah yang jauh lebih tajam dengan hasil bagi Rayleigh dibahas lengkap pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi realitas (10A) dengan kepositifan yang sering diperlukan pada pemisahan variabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil $\min q(x) / \min w(x)$ alih-alih $\min (q(x)/w(x))$ atau $\min q(x)/\max w(x)$ saat menaksir batas bawah positif.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan urutan tak terhingga nilai eigen menuju $+\infty$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan teorema eksistensi spektrum diskret yang terurut dan tak terbatas di atas untuk masalah reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan $\lambda_1 &lt; \lambda_2 &lt; \lambda_3 &lt; \cdots$ dengan $\lim_{n\to\infty} \lambda_n = +\infty$</li>
    <li>Keberadaan nilai eigen terkecil $\lambda_1 &gt; -\infty$ (tidak ada titik kumpul berhingga)</li>
    <li>Asimtotik kasar orde besar $\lambda_n \sim \left(\frac{n\pi}{\int_a^b \sqrt{w/p}\,dx}\right)^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Spektral Reguler Sturm-Liouville:</strong> Masalah reguler memiliki tak hingga terbilang nilai eigen real sederhana yang dapat diurutkan $\lambda_1 &lt; \lambda_2 &lt; \cdots &lt; \lambda_n &lt; \cdots$ dengan $\lambda_n \to +\infty$ saat $n\to\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi status reguler masalah (Bab 6A).</li>
    <li>Langkah 2: gunakan batas bawah dari Subbab 10E untuk menaksir lokasi $\lambda_1$.</li>
    <li>Langkah 3: gunakan integral Weyl $\int_a^b \sqrt{w(x)/p(x)}\,dx$ untuk memperkirakan jarak asimtotik antar $\sqrt{\lambda_n}$ untuk $n$ besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Cauchy-Euler $-[xy']'=\lambda x^{-1}y$ di $[1,e]$ dengan Dirichlet, $\int_1^e \sqrt{w/p}\,dx = \int_1^e x^{-1}\,dx = 1$. Rumus asimtotik memberi $\lambda_n \sim (n\pi/1)^2 = n^2\pi^2$, yang dalam kasus ini ternyata <em>tepat</em> sama dengan nilai eigen eksaknya!</li>
    <li>Latihan: hitung taksiran asimtotik $\lambda_n$ untuk $-[e^{2x}y']' = \lambda y$ pada $[0,1]$. (Petunjuk: $\int_0^1 e^{-x}\,dx = 1-e^{-1} \approx 0{,}6321$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti eksistensi menggunakan teori operator kompak atau transformasi Prüfer berada pada Bab 14 (pengantar) dan literatur Zettl.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari realitas (Bab 10) ke ortogonalitas (Bab 11) dan kesederhanaan (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai rumus asimtotik $\lambda_n \sim n^2\pi^2/(b-a)^2$ tanpa memasukkan faktor $\sqrt{w(x)/p(x)}$ ke dalam integral panjang optik.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Ortogonalitas fungsi eigen terhadap fungsi berat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema ortogonalitas berbobot, memverifikasinya pada Cauchy-Euler, menerapkan Gram-Schmidt untuk nilai eigen kembar, menurunkan ortogonalitas energi, serta menunjukkan contoh tandingan.</p>

  <details>
  <summary><h3>A. Pembuktian teorema ortogonalitas berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua fungsi eigen yang bersesuaian dengan nilai eigen berbeda selalu ortogonal terhadap fungsi berat $w(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y_m, y_n$ ke rumus batas Green</li>
    <li>Langkah aljabar $(\lambda_m - \lambda_n)\int_a^b y_m(x)y_n(x)w(x)\,dx = 0$</li>
    <li>Kesimpulan $\langle y_m, y_n\rangle_w = 0$ setiap kali $\lambda_m \ne \lambda_n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Ortogonalitas Berbobot:</strong> Apabila $y_m$ dan $y_n$ adalah fungsi eigen dari masalah Sturm-Liouville swaadjoin yang bersesuaian dengan nilai eigen berbeda ($\lambda_m \ne \lambda_n$), maka $\int_a^b y_m(x)\overline{y_n(x)}\,w(x)\,dx = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis $L[y_m] = \lambda_m w y_m$ dan $L[\bar{y}_n] = \lambda_n w \bar{y}_n$ (karena $\lambda_n$ real).</li>
    <li>Langkah 2: kalikan persamaan pertama dengan $\bar{y}_n$, kedua dengan $y_m$, kurangkan, lalu integralkan dari $a$ ke $b$.</li>
    <li>Langkah 3: ruas kanan bernilai $0$ karena syarat batas swaadjoin; karena $\lambda_m - \lambda_n \ne 0$, maka $\langle y_m, y_n\rangle_w = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada masalah Neumann Bab 7C, $y_0=1$ ($\lambda_0=0$) dan setiap $y_n$ ($n\ge 1, \lambda_n&gt;0$) memenuhi $\int_0^1 y_n(x)(1+x)\,dx = 0$.</li>
    <li>Latihan: verifikasi secara langsung bahwa untuk $-[xy']'=\lambda x^{-1}y$ di $[1,e]$ dengan Dirichlet, $\int_1^e \sin(\pi\ln x)\sin(2\pi\ln x)\,x^{-1}\,dx = 0$ lewat substitusi $t=\ln x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada masalah reguler, periodik, maupun singular (selama suku batas limit lenyap dan $y_m, y_n \in L^2_w$).</p>

  <h4>Keterkaitan</h4>
  <p>Memakai langsung rumus batas Green (Bab 4B) dan realitas nilai eigen (Bab 10A).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling fatal ialah mengabaikan fungsi berat $w(x)$ di dalam integral ortogonalitas.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi ortogonalitas pada masalah Cauchy-Euler berbobot $w(x)=x^{\alpha-2}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih uji ortogonalitas berbobot pada fungsi eigen eksplisit dari persamaan Cauchy-Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan fungsi eigen $y_n(x) = x^{(1-\alpha)/2}\sin\!\left(\frac{n\pi\ln(x/a)}{\ln(b/a)}\right)$</li>
    <li>Saling meniadakannya faktor $x^{1-\alpha}$ dengan bobot $w(x)=x^{\alpha-2}$ menjadi $x^{-1}$</li>
    <li>Pengurangan kembali ke integral ortogonalitas sinus pada $[0,\pi]$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah Cauchy-Euler $-[x^\alpha y']' - \beta x^{\alpha-2}y = \lambda x^{\alpha-2}y$ di $[a,b]$ ($a&gt;0$), pangkat amplitudo $x^{(1-\alpha)/2}$ tepat dikompensasi oleh fungsi berat $w(x)=x^{\alpha-2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis hasil kali $y_m(x)y_n(x)w(x)$ secara eksplisit.</li>
    <li>Langkah 2: gabungkan pangkat $x$: $x^{1-\alpha}\cdot x^{\alpha-2} = x^{-1}$.</li>
    <li>Langkah 3: lakukan substitusi $t = \ln(x/a)$, $dt = x^{-1}\,dx$, lalu gunakan identitas trigonometri hasil kali sinus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $\alpha=3$, $y_n(x) = x^{-1}\sin(n\pi\ln x)$ pada $[1,e]$ dan $w(x)=x$. Maka $y_m(x)y_n(x)w(x) = x^{-2}\cdot x\cdot \sin(m\pi\ln x)\sin(n\pi\ln x) = x^{-1}\sin(m\pi\ln x)\sin(n\pi\ln x)$. Integralnya tepat $0$ untuk $m\ne n$ dan $1/2$ untuk $m=n$.</li>
    <li>Latihan: hitung norma berbobot $\|y_n\|_w$ untuk $\alpha=3$ pada $[1,e^2]$. (Jawaban: $\sqrt{1} = 1$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti teorema umum Bab 11A; dipakai sebagai latihan konkret dengan jawaban tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 5D dan Subbab 11A dengan perhitungan eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan pangkat $x^{(1-\alpha)/2}$ tanpa mengkuadratkannya saat menghitung $y_m y_n w$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>C. Ortogonalitas pada ruang eigen bermultiplisitas dua (Gram-Schmidt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus dua fungsi eigen bebas linear $u, v$ yang berbagi satu nilai eigen $\lambda$ yang sama pada masalah periodik/kopel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa teorema 11A tidak otomatis menjamin $\langle u, v\rangle_w = 0$ bila $\lambda_m = \lambda_n$</li>
    <li>Rumus proyeksi Gram-Schmidt berbobot: $\tilde{v} = v - \frac{\langle v, u\rangle_w}{\langle u, u\rangle_w} u$</li>
    <li>Bukti $\tilde{v}$ tetap merupakan fungsi eigen untuk $\lambda$ yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $u$ dan $v$ adalah dua fungsi eigen bebas linear dengan nilai eigen sama $\lambda$, maka kombinasi linear $\tilde{v} = v - \frac{\langle v, u\rangle_w}{\|u\|_w^2} u$ tetap memenuhi $L[\tilde{v}]=\lambda w\tilde{v}$ sekaligus ortogonal terhadap $u$ dalam $L^2_w(a,b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi bahwa $u$ dan $v$ keduanya berada dalam ruang eigen $E_\lambda$.</li>
    <li>Langkah 2: hitung proyeksi berbobot $\frac{\langle v, u\rangle_w}{\langle u, u\rangle_w}$.</li>
    <li>Langkah 3: kurangkan proyeksi dari $v$, lalu normalisasi keduanya bila dibutuhkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $[0,1]$ dengan $w(x)=1$, jika ruang eigen $E_\lambda$ direntang oleh $u(x)=1$ dan $v(x)=x$ (ilustrasi prosedur), maka $\langle v,u\rangle_1 = 1/2$, $\|u\|_1^2=1$, sehingga $\tilde{v}(x)=x-1/2$ dan $\langle \tilde{v},u\rangle_1 = 0$.</li>
    <li>Latihan: terapkan Gram-Schmidt berbobot $w(x)=x$ pada $[0,1]$ untuk pasangan $u(x)=1$ dan $v(x)=x$. (Jawaban: $\tilde{v}(x) = x - 2/3$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk ruang eigen berdimensi hingga (maksimal $2$ untuk operator orde dua).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 (periodik/kopel) dan Bab 12 (multiplisitas) ke basis ortonormal Bab 9E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan dua fungsi eigen sembarang dari nilai eigen kembar otomatis ortogonal tanpa proyeksi Gram-Schmidt.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>D. Ortogonalitas fungsi eigen vs ortogonalitas turunan (energi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat ortogonalitas kedua yang berlaku terhadap bentuk bilinear energi $\int_a^b (py_m'y_n' + qy_my_n)\,dx$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa $\int_a^b (p y_m'\bar{y}_n' + q y_m\bar{y}_n)\,dx + \text{suku batas} = \lambda_m\langle y_m, y_n\rangle_w = 0$ untuk $m\ne n$</li>
    <li>Makna fisis independensi energi antar mode getar berbeda</li>
    <li>Aplikasi pada penurunan prinsip Rayleigh-Ritz di Bab 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila syarat batas membuat suku batas energi lenyap (misalnya Dirichlet, Neumann, atau periodik), maka untuk $\lambda_m \ne \lambda_n$, fungsi eigen tidak hanya ortogonal terhadap $w(x)$ tetapi juga ortogonal terhadap bentuk energi: $\int_a^b (p y_m'\bar{y}_n' + q y_m\bar{y}_n)\,dx = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: integralkan parsial $\langle Ly_m, y_n\rangle_1 = \lambda_m\langle y_m, y_n\rangle_w$.</li>
    <li>Langkah 2: periksa apakah suku batas $[-py_m'\bar{y}_n]_a^b$ bernilai $0$.</li>
    <li>Langkah 3: untuk $m\ne n$, gunakan $\langle y_m, y_n\rangle_w=0$ untuk menyimpulkan integral energi sama dengan $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi]$ dengan Dirichlet, turunan fungsi eigen adalah $n\cos(nx)$ dan $m\cos(mx)$, dan memang $\int_0^\pi mn\cos(mx)\cos(nx)\,dx = 0$ untuk $m\ne n$!</li>
    <li>Latihan: periksa apakah ortogonalitas turunan $\int_0^\pi y_m' y_n'\,dx=0$ tetap berlaku untuk syarat batas Robin $y'(0)=h_1 y(0), y'(\pi)=-h_2 y(\pi)$ dengan $h_1,h_2&gt;0$ (petunjuk: sertakan suku batas $p(b)h_2y_m(b)y_n(b)+p(a)h_1y_m(a)y_n(a)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku penuh dengan suku batas yang cocok pada kasus Robin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci aljabar dalam membuktikan sifat minimum hasil bagi Rayleigh di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku batas Robin saat menulis energi silang dua fungsi eigen berbeda.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>E. Contoh tandingan: ketika bobot salah atau operator tak simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan perlunya bobot $w(x)$ dan syarat batas swaadjoin melalui perhitungan numerik sederhana yang gagal ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan ortogonalitas tanpa bobot pada masalah $-[xy']'=\lambda x^{-1}y$ di $[1,e]$</li>
    <li>Kegagalan ortogonalitas ketika dua ujung diberi syarat batas berbeda untuk $y_m$ dan $y_n$</li>
    <li>Cek diagnostik cepat bila integral ortogonalitas tidak menghasilkan nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila hasil kali dalam $\int_a^b y_m y_n w\,dx$ bernilai tak nol untuk $\lambda_m\ne\lambda_n$, salah satu dari tiga hal pasti terjadi: (1) bobot $w(x)$ salah, (2) $y_m$ dan $y_n$ tidak memenuhi syarat batas yang sama, atau (3) operator tidak swaadjoin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa kembali konversi swaadjoin dan ekspresi $w(x)$.</li>
    <li>Langkah 2: periksa apakah $y_m$ dan $y_n$ keduanya memenuhi syarat batas homogen identik.</li>
    <li>Langkah 3: cek apakah suku batas Green $[pW(y_m,y_n)]_a^b$ benar-benar $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $[0,\pi]$ untuk $-y''=\lambda y$, $y_1(x)=\sin x$ ($y_1(\pi)=0$) dan $v_1(x)=\sin(x/2)$ ($v_1'(\pi)=0$) memiliki $\lambda$ berbeda, namun $\int_0^\pi \sin x\sin(x/2)\,dx = \frac{4}{3} \approx 1{,}3333 \ne 0$ karena syarat batas keduanya tidak sama!</li>
    <li>Latihan: hitung $\int_0^\pi \sin x\sin(2x)\,x\,dx$ dan tunjukkan nilainya $-\frac{16\pi}{9}$ (tak nol) akibat pemakaian bobot keliru $w(x)=x$ alih-alih $w(x)=1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem biortogonal untuk operator non-swaadjoin.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan prosedur debugging yang berguna sebelum melangkah ke Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil integral tak nol sebagai kesalahan numerik padahal penyebabnya adalah salah bobot atau syarat batas campuran tak konsisten.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Kesederhanaan dan multiplisitas nilai eigen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kesederhanaan nilai eigen reguler, batas multiplisitas dua untuk masalah periodik/kopel, ketiadaan rantai Jordan, analisis determinan karakteristik, dan monotonitas terhadap syarat Robin.</p>

  <details>
  <summary><h3>A. Bukti kesederhanaan nilai eigen pada masalah reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan menggunakan Wronskian dan identitas Abel bahwa setiap nilai eigen masalah Sturm-Liouville reguler memiliki multiplisitas geometri satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengandaian dua fungsi eigen $y_1, y_2$ untuk nilai eigen $\lambda$ yang sama</li>
    <li>Bukti $W(y_1, y_2)(a) = 0$ dari syarat batas terpisah homogen di ujung $x=a$</li>
    <li>Penarikan kesimpulan $y_1$ dan $y_2$ bergantung linear di seluruh $[a,b]$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Kesederhanaan Reguler:</strong> Pada masalah Sturm-Liouville reguler (syarat batas terpisah homogen), setiap nilai eigen $\lambda_n$ bersifat <em>sederhana</em> (multiplisitas geometri $= 1$): setiap dua fungsi eigen yang bersesuaian dengan $\lambda_n$ adalah kelipatan konstan satu sama lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis syarat batas di $x=a$: $\alpha_1 y_1(a)+\alpha_2 y_1'(a)=0$ dan $\alpha_1 y_2(a)+\alpha_2 y_2'(a)=0$.</li>
    <li>Langkah 2: karena $(\alpha_1,\alpha_2)\ne (0,0)$, determinan sistem memberi $W(y_1,y_2)(a)=0$.</li>
    <li>Langkah 3: oleh ketunggalan solusi masalah nilai awal untuk persamaan linear orde dua (atau kekonstanan $p(x)W(y_1,y_2)$), diperoleh $W(y_1,y_2)(x)\equiv 0$ sehingga $y_1$ dan $y_2$ bergantung linear.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi]$ dengan $y(0)=y(\pi)=0$, setiap $\lambda_n=n^2$ hanya mempunyai satu fungsi eigen independen $\sin(nx)$ (kelipatan $c\sin(nx)$ tidak menambah dimensi).</li>
    <li>Latihan: jelaskan mengapa bukti di atas tidak lagi memerlukan ujung $x=b$ setelah $W(y_1,y_2)(a)=0$ terbukti.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Multiplisitas aljabar juga sama dengan $1$ untuk operator swaadjoin (dibahas ringkas di Subbab 12C).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung kekonstanan $pW$ dari Bab 4C dan syarat batas terpisah Bab 7A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat $y_1(a)=y_2(a)=0$ hanya membuktikan $y_1, y_2$ sebanding di $a$, padahal persamaan linear orde dua memaksa mereka sebanding di seluruh selang.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Batas atas multiplisitas dua pada masalah periodik dan kopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa masalah Sturm-Liouville periodik atau kopel dapat memiliki multiplisitas paling banyak dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi ruang solusi umum persamaan diferensial linear orde dua adalah $2$</li>
    <li>Contoh konkret nilai eigen bermultiplisitas dua: $-y''=\lambda y$ periodik</li>
    <li>Contoh nilai eigen sederhana pada masalah periodik: $\lambda_0=0$ dengan $y_0(x)=1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ruang solusi umum persamaan linear orde dua $L[y]=\lambda wy$ berdimensi tepat $2$, multiplisitas geometri setiap nilai eigen pada masalah apa pun tidak pernah melebihi $2$. Pada masalah periodik, kedua nilai $1$ maupun $2$ dapat terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: nyatakan solusi umum $y(x) = c_1\phi_1(x;\lambda) + c_2\phi_2(x;\lambda)$.</li>
    <li>Langkah 2: terapkan syarat batas kopel untuk membentuk sistem homogen $M(\lambda)\mathbf{c}=\mathbf{0}$ berukuran $2\times 2$.</li>
    <li>Langkah 3: multiplisitas geometri sama dengan $2 - \mathrm{rank}(M(\lambda))$: bernilai $1$ jika $\mathrm{rank}=1$, dan bernilai $2$ jika $M(\lambda)=0$ (matriks nol).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[-\pi,\pi]$ periodik, untuk $\lambda_0=0$ solusi umum $c_1+c_2x$; syarat periodik memaksa $c_2=0$ ($\mathrm{rank}=1$, sederhana). Untuk $\lambda_n=n^2$ ($n\ge 1$), $\cos nx$ dan $\sin nx$ keduanya memenuhi ($M=0$, multiplisitas $2$).</li>
    <li>Latihan: pada $-y'' + q(x)y = \lambda y$ periodik, tunjukkan bahwa nilai eigen terkecil $\lambda_0$ selalu sederhana (tidak pernah kembar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uraian mendalam celah spektral (instability intervals) persamaan Hill/Mathieu berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 12A dan menjelaskan alasan keberadaan prosedur Gram-Schmidt di Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh nilai eigen masalah periodik selalu kembar dua, padahal mode terendah $\lambda_0$ selalu sederhana.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Kesederhanaan aljabar vs geometri dan ketiadaan rantai Jordan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa nilai eigen operator swaadjoin tidak pernah cacat (defective), yakni tidak memunculkan fungsi eigen umum (generalized eigenfunction).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengandaian fungsi eigen umum $z$ dengan $(T-\lambda I)z = y$ dan $(T-\lambda I)y = 0$</li>
    <li>Bukti $\|y\|_w^2 = \langle (T-\lambda I)z, y\rangle_w = \langle z, (T-\lambda I)y\rangle_w = 0$</li>
    <li>Implikasi terhadap kelengkapan basis eigen tanpa blok Jordan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Sturm-Liouville swaadjoin tidak mempunyai rantai Jordan: bila $(T-\lambda I)y=0$ dan terdapat $z\in D(L)$ dengan $(T-\lambda I)z=y$, maka kesimetrian $T$ memaksa $\|y\|_w^2=0$ sehingga $y\equiv 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: ambil hasil kali dalam $\langle (T-\lambda I)z, y\rangle_w = \langle y, y\rangle_w = \|y\|_w^2$.</li>
    <li>Langkah 2: pindahkan $(T-\lambda I)$ ke sisi kanan menggunakan kesimetrian $T$ dan realitas $\lambda$.</li>
    <li>Langkah 3: karena $(T-\lambda I)y=0$, ruas kanan bernilai $0$, memaksa $y\equiv 0$ (kontradiksi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: hal ini menjamin bahwa jika persamaan karakteristik $\Delta(\lambda)=0$ pada masalah reguler memiliki akar real, maka $\Delta'(\lambda_n) \ne 0$ (seluruh akar persamaan karakteristik nilai eigen reguler bersifat sederhana!).</li>
    <li>Latihan: verifikasi bahwa untuk $-y''=\lambda y$ di $[0,\pi]$ dengan Dirichlet, fungsi karakteristik $\Delta(\lambda) = \frac{\sin(\sqrt{\lambda}\pi)}{\sqrt{\lambda}}$ memiliki turunan tak nol di setiap $\lambda_n = n^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Argumen aljabar langsung ini merupakan padanan kontinu dari diagonalisasi ortogonal matriks simetris real.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kepastian teorema Bab 12A dan menjadi jaminan struktur akar $\Delta(\lambda)=0$ saat menyelesaikan masalah nilai batas numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira akar ganda $\Delta(\lambda)=0$ dapat muncul pada masalah reguler; bila terjadi, biasanya ada kesalahan aljabar dalam merakit determinan batas.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>D. Analisis determinan karakteristik $\Delta(\lambda)=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan solusi fundamental bernilai awal untuk membangun fungsi karakteristik $\Delta(\lambda)$ dan memantau letak akar-akarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi solusi fundamental $\phi(x;\lambda)$ dengan $\phi(a)=\alpha_2, \phi'(a)=-\alpha_1$</li>
    <li>Fungsi karakteristik $\Delta(\lambda) = \beta_1\phi(b;\lambda) + \beta_2\phi'(b;\lambda)$</li>
    <li>Kesederhanaan akar dan perubahan tanda $\Delta(\lambda)$ saat melewati $\lambda_n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah reguler, pilih solusi unik $\phi(x;\lambda)$ yang memenuhi syarat batas di $x=a$ melalui nilai awal $\phi(a;\lambda)=\alpha_2, \phi'(a;\lambda)=-\alpha_1$. Maka $\lambda$ adalah nilai eigen jika dan hanya jika $\Delta(\lambda) := \beta_1\phi(b;\lambda) + \beta_2\phi'(b;\lambda) = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tetapkan kondisi awal di $x=a$ yang otomatis memenuhi syarat batas kiri.</li>
    <li>Langkah 2: integralkan (secara analitik atau numerik/shooting) hingga $x=b$.</li>
    <li>Langkah 3: cari akar-akar $\Delta(\lambda)=0$; setiap perubahan tanda mengurung satu nilai eigen sederhana.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0$ dan $y'(1)+y(1)=0$, ambil $\phi(x;\lambda)=\frac{\sin(\sqrt{\lambda}x)}{\sqrt{\lambda}}$ ($\phi(0)=0, \phi'(0)=1$). Maka $\Delta(\lambda) = \cos\sqrt{\lambda} + \frac{\sin\sqrt{\lambda}}{\sqrt{\lambda}}$. Uji: $\Delta(0)=2 &gt; 0$, $\Delta(\pi^2)=-1 &lt; 0$, sehingga $\lambda_1 \in (0, \pi^2)$ (nilai tepat $\approx 4{,}1159$).</li>
    <li>Latihan: bentuk $\Delta(\lambda)$ untuk $-y''=\lambda y$ di $[0,\pi]$ dengan $y'(0)=0, y(\pi)=0$ dan tunjukkan akar terkecilnya $\lambda_1 = 0{,}25$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode shooting numerik rinci (Runge-Kutta + bisection) merupakan topik komputasi numerik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kesederhanaan (12A–12C) ke metode praktis melokalisasi nilai eigen.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menetapkan kondisi awal sehingga $\alpha_1\phi(a)+\alpha_2\phi'(a)\ne 0$ membuat akar $\Delta(\lambda)$ tidak bersesuaian dengan nilai eigen.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Monotonitas nilai eigen terhadap parameter batas Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara kualitatif bagaimana pergeseran koefisien batas $h_1, h_2$ menggeser seluruh nilai eigen $\lambda_n$ secara monoton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $y'(a)-h_1 y(a)=0$ dan $y'(b)+h_2 y(b)=0$</li>
    <li>Naiknya $\lambda_n$ saat $h_1$ atau $h_2$ meningkat</li>
    <li>Batas tak hingga $h_1, h_2 \to +\infty$ yang menuju masalah Dirichlet ($y=0$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah Sturm-Liouville reguler dengan syarat Robin $y'(a)-h_1 y(a)=0$ dan $y'(b)+h_2 y(b)=0$, setiap nilai eigen $\lambda_n(h_1,h_2)$ merupakan fungsi naik tegas terhadap $h_1$ dan $h_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: gunakan bentuk kuadrat energi Subbab 10E untuk melihat pengaruh langsung $+p(a)h_1|y(a)|^2 + p(b)h_2|y(b)|^2$.</li>
    <li>Langkah 2: bandingkan masalah Neumann ($h_1=h_2=0$) sebagai batas bawah dengan masalah Dirichlet ($h_1=h_2\to +\infty$) sebagai batas atas.</li>
    <li>Langkah 3: susun rantai ketidaksamaan $\lambda_n^N \le \lambda_n(h_1,h_2) \le \lambda_n^D$ untuk $h_1,h_2\ge 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0, y'(1)+h_2 y(1)=0$, nilai eigen pertama naik monoton dari $\lambda_1^N = \frac{\pi^2}{4} \approx 2{,}4674$ ($h_2=0$), melewati $\lambda_1(1) \approx 4{,}1159$ ($h_2=1$), menuju $\lambda_1^D = \pi^2 \approx 9{,}8696$ ($h_2\to\infty$).</li>
    <li>Latihan: jelaskan secara fisis mengapa peningkatan koefisien konveksi panas $h_2$ di ujung batang mempercepat laju peluruhan suhu mode pertama ($\lambda_1$ naik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti ketat menggunakan prinsip min-maks Courant-Fischer dibahas di literatur Zettl.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi transisi mulus menuju perhitungan batas atas/bawah dengan hasil bagi Rayleigh di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda pada $h_2$ membuat prediksi pergeseran nilai eigen terbalik arah.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Hasil bagi Rayleigh dan batas nilai eigen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hasil bagi Rayleigh, prinsip minimalitas nilai eigen pertama, taksiran mode lebih tinggi, teorema perbandingan/monotonitas koefisien, galat kuadratis, dan pengantar Rayleigh-Ritz.</p>

  <details>
  <summary><h3>A. Definisi hasil bagi Rayleigh untuk operator Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus hasil bagi Rayleigh $R[u]$ langsung dari bentuk kuadrat energi dan mengidentifikasi makna nilainya pada fungsi eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum $R[u] = \frac{[-p(x)u(x)u'(x)]_a^b + \int_a^b \big(p(x)[u'(x)]^2 + q(x)[u(x)]^2\big)\,dx}{\int_a^b w(x)[u(x)]^2\,dx}$</li>
    <li>Sifat homogenitas skala: $R[cu] = R[u]$ untuk setiap $c\ne 0$</li>
    <li>Identitas eksak $R[y_n] = \lambda_n$ untuk setiap fungsi eigen $y_n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi uji real nontrivial $u$ yang memenuhi syarat batas swaadjoin, hasil bagi Rayleigh didefinisikan sebagai $R[u] = \frac{[-p u u']_a^b + \int_a^b (p(u')^2 + qu^2)\,dx}{\int_a^b w u^2\,dx}$. Untuk syarat batas Dirichlet, Neumann, atau periodik dengan $p(a)=p(b)$, suku batas lenyap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi bahwa $u$ memenuhi syarat batas esensial (Dirichlet) dan bernilai tak nol dalam $L^2_w$.</li>
    <li>Langkah 2: hitung pembilang energi (termasuk suku batas Robin $p(a)h_1u(a)^2 + p(b)h_2u(b)^2$ jika relevan).</li>
    <li>Langkah 3: bagi dengan penyebut $\int_a^b w(x)u(x)^2\,dx$ untuk memperoleh taksiran nilai eigen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=y(1)=0$, uji polinomial $u(x)=x(1-x)$. Diperoleh $\int_0^1 (1-2x)^2\,dx = \frac{1}{3}$ dan $\int_0^1 x^2(1-x)^2\,dx = \frac{1}{30}$. Maka $R[u] = \frac{1/3}{1/30} = 10{,}0000$, dekat dengan $\lambda_1 = \pi^2 \approx 9{,}8696$ (galat $1{,}32\%$).</li>
    <li>Latihan: hitung $R[u]$ untuk $u(x)=x(1-x)$ pada $-[(1+x)y']' = \lambda y$ di $[0,1]$ dengan Dirichlet.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Turunan fungsional variasi pertama Euler-Lagrange dibahas secara intuitif tanpa kalkulus variasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas bentuk energi Bab 4E dan Bab 10E menjadi alat taksiran batas atas $\lambda_1$ yang sangat tajam.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku batas Robin $p(a)h_1u(a)^2 + p(b)h_2u(b)^2$ saat memakai fungsi uji yang tak nol di titik ujung.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Prinsip minimalitas nilai eigen pertama $\lambda_1 \le R[u]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa nilai eigen terkecil $\lambda_1$ merupakan nilai minimum global hasil bagi Rayleigh pada kelas fungsi uji yang layak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi fungsi uji $u = \sum_{n=1}^\infty c_n \phi_n$ dalam basis eigen ortonormal berbobot</li>
    <li>Bukti $R[u] = \frac{\sum c_n^2 \lambda_n}{\sum c_n^2} \ge \lambda_1$</li>
    <li>Keadaan kesamaan $R[u]=\lambda_1$ jika dan hanya jika $u$ kelipatan $\phi_1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Prinsip Variasi Rayleigh:</strong> Untuk setiap fungsi uji $u \not\equiv 0$ yang halus sepotong-sepotong dan memenuhi syarat batas esensial masalah reguler, berlaku ketidaksamaan $\lambda_1 \le R[u]$, dengan kesamaan tepat saat $u = c y_1$ ($c\ne 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: ekspansikan $u = \sum_{n=1}^\infty c_n \phi_n$ dan gunakan ortogonalitas berbobot $\|u\|_w^2 = \sum_{n=1}^\infty c_n^2$.</li>
    <li>Langkah 2: gunakan ortogonalitas energi (Subbab 11D) sehingga pembilang sama dengan $\sum_{n=1}^\infty \lambda_n c_n^2$.</li>
    <li>Langkah 3: karena $\lambda_n \ge \lambda_1$ untuk semua $n$, maka $\sum \lambda_n c_n^2 \ge \lambda_1 \sum c_n^2 \implies R[u] \ge \lambda_1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Subbab 13A, $R[x(1-x)]=10$ langsung membuktikan tanpa menghitung akar transenden bahwa $\lambda_1 \le 10$ (sebenarnya $\pi^2 \approx 9{,}8696$).</li>
    <li>Latihan: coba fungsi uji segitiga kontinu sepotong-sepotong pada $-y''=\lambda y$ di $[0,1]$ Dirichlet dan tunjukkan $R[u] = 12 &gt; 10 &gt; \pi^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prinsip min-maks Courant-Fischer untuk $\lambda_k$ umum ($k\ge 2$) diperkenalkan ringkas pada Subbab 13C.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung ortogonalitas ganda (Bab 11A dan 11D) untuk menaksir $\lambda_1$ dari atas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi uji yang lebih dekat di satu titik otomatis memberi $R[u]$ lebih kecil tanpa memeriksa besarnya turunan $u'(x)$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>C. Taksiran nilai eigen lebih tinggi dengan syarat ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir batas atas $\lambda_2$ dengan membatasi fungsi uji agar ortogonal terhadap $y_1$ dalam $L^2_w(a,b)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\lambda_2 = \min_{\langle u, y_1\rangle_w = 0} R[u]$</li>
    <li>Pemanfaatan simetri genap/ganjil pada masalah simetris untuk otomatis memenuhi $\langle u, y_1\rangle_w=0$</li>
    <li>Akurasi taksiran $\lambda_2$ pada contoh kubik sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $u \not\equiv 0$ memenuhi syarat batas esensial sekaligus ortogonal terhadap fungsi eigen pertama ($\langle u, y_1\rangle_w = 0$), maka koefisien $c_1=0$ sehingga $R[u] \ge \lambda_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kenali simetri masalah; bila $p, q, w$ genap terhadap titik tengah dan syarat batas simetris, maka $y_1$ genap sehingga sembarang $u$ ganjil otomatis ortogonal terhadap $y_1$.</li>
    <li>Langkah 2: hitung $R[u]$ untuk fungsi uji ganjil sederhana yang memenuhi syarat batas.</li>
    <li>Langkah 3: laporkan nilai $R[u]$ sebagai batas atas ketat bagi $\lambda_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=y(1)=0$, ambil $u(x)=x(1-x)(1-2x)$. Integral memberi $\int_0^1 (u')^2\,dx = \frac{1}{10}$ dan $\int_0^1 u^2\,dx = \frac{1}{420}$. Maka $R[u] = \frac{1/10}{1/420} = 42{,}0000$ (eksak $\lambda_2 = 4\pi^2 \approx 39{,}4784$, galat $6{,}39\%$).</li>
    <li>Latihan: jelaskan mengapa mengganti $\langle u, y_1\rangle_w=0$ dengan $\langle u, \tilde{y}_1\rangle_w=0$ tidak menjamin batas atas murni.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode Rayleigh-Ritz matriks berdimensi $N$ untuk banyak nilai eigen dijelaskan secara konseptual di Subbab 13F.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 13B ke mode getar/difusi kedua dan lebih tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan fungsi uji tanpa mengecek syarat $\langle u, y_1\rangle_w=0$ dapat membuat $R[u]$ jatuh di bawah $\lambda_2$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>D. Batas bawah nilai eigen melalui teorema perbandingan Sturm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurung nilai eigen masalah berkoefisien variabel di antara dua masalah koefisien konstan yang lebih mudah diselesaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Monotonitas: menaikkan $p(x)$ atau $q(x)$ menaikkan $\lambda_n$; menaikkan $w(x)$ menurunkan $\lambda_n$</li>
    <li>Konstruksi masalah pembanding bawah $(p_{\min}, q_{\min}, w_{\max})$ dan atas $(p_{\max}, q_{\max}, w_{\min})$</li>
    <li>Pengurungan dua sisi $\lambda_n^- \le \lambda_n \le \lambda_n^+$ untuk seluruh $n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Monotonitas Koefisien:</strong> Apabila dua masalah reguler pada $[a,b]$ dengan syarat batas identik memenuhi $p_1 \le p_2$, $q_1 \le q_2$, dan $w_1 \ge w_2$ di seluruh $[a,b]$, maka setiap nilai eigen memenuhi $\lambda_n^{(1)} \le \lambda_n^{(2)}$ untuk semua $n\ge 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tentukan ekstrem global $p, q, w$ pada $[a,b]$.</li>
    <li>Langkah 2: bentuk batas bawah $\lambda_n^- = \frac{p_{\min}\mu_n + q_{\min}}{w_{\max}}$ (untuk kasus $q\ge 0$).</li>
    <li>Langkah 3: bentuk batas atas $\lambda_n^+ = \frac{p_{\max}\mu_n + q_{\max}}{w_{\min}}$ sehingga $\lambda_n^- \le \lambda_n \le \lambda_n^+$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-[(1+x)y']' + x y = \lambda (1+x^2)y$ di $[0,1]$ dengan Dirichlet, $\mu_1 = \pi^2 \approx 9{,}8696$. Di $[0,1]$: $p\in[1,2]$, $q\in[0,1]$, $w\in[1,2]$. Maka $\lambda_1^- = \frac{\pi^2}{2} \approx 4{,}9348$ dan $\lambda_1^+ = 2\pi^2 + 1 \approx 20{,}7392$.</li>
    <li>Latihan: hitung kurungan dua sisi $[\lambda_1^-, \lambda_1^+]$ untuk $-[(2+\cos x)y']' + (1+\sin^2 x)y = \lambda y$ pada $[0,\pi]$ dengan Dirichlet.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada syarat batas identik; bila syarat batas ikut berubah, gunakan monotonitas Bab 12E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas atas Rayleigh (13B) dengan batas bawah pasti dari koefisien ekstrem.</p>

  <h4>Kesalahan umum</h4>
  <p>Karena $w$ berada di penyebut hasil bagi Rayleigh, $w_{\max}$ justru menghasilkan batas <em>bawah</em> $\lambda_n^-$, bukan batas atas!</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Ketajaman galat kuadratis pada taksiran nilai eigen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa galat fungsi uji sebesar $\varepsilon$ menghasilkan galat nilai eigen hanya sebesar $O(\varepsilon^2)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti singkat dari ekspansi $u = \phi_1 + \varepsilon v$ dengan $\langle v, \phi_1\rangle_w = 0$</li>
    <li>Hilangnya suku orde pertama $\varepsilon$ pada $R[\phi_1 + \varepsilon v]$</li>
    <li>Alasan fungsi uji sederhana (parabola, kubik) sudah sangat akurat untuk $\lambda_1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $R[u]$ stasioner di sekitar $u=\phi_1$, bila $u = \phi_1 + \varepsilon v$ (dengan $\langle v, \phi_1\rangle_w=0$), maka $R[u] = \lambda_1 + \varepsilon^2\frac{\langle Tv, v\rangle_w - \lambda_1\|v\|_w^2}{1 + \varepsilon^2\|v\|_w^2} = \lambda_1 + O(\varepsilon^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: substitusikan $u = \phi_1 + \varepsilon v$ ke pembilang dan penyebut $R[u]$.</li>
    <li>Langkah 2: perhatikan bahwa suku silang linear $\varepsilon$ bernilai $2\varepsilon\lambda_1\langle v,\phi_1\rangle_w = 0$.</li>
    <li>Langkah 3: simpulkan bahwa galat $10\%$ pada bentuk fungsi eigen hanya memicu galat sekitar $1\%$ pada nilai eigen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Subbab 13A, $u(x)=x(1-x)$ menghasilkan galat nilai eigen $R[u]/\lambda_1 - 1 = 0{,}0132$ ($1{,}32\%$).</li>
    <li>Latihan: hitung galat relatif $R[u]$ untuk $u(x)=x^2(1-x)^2$ pada $-y''=\lambda y$ di $[0,1]$ Dirichlet.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis galat metode elemen hingga (FEM) penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan justifikasi teoretis atas keberhasilan praktis Subbab 13A dan 13C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira akurasi tinggi pada $R[u]$ menjamin bentuk fungsi uji $u$ sama akuratnya dengan fungsi eigen asli $\phi_1$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>F. Pengantar ringkas metode Rayleigh-Ritz dua fungsi uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara meningkatkan ketajaman batas atas $\lambda_1$ dan menaksir $\lambda_2$ secara serentak menggunakan kombinasi linear dua fungsi uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $u(x) = c_1\psi_1(x) + c_2\psi_2(x)$ dengan $\psi_1, \psi_2$ memenuhi syarat batas esensial</li>
    <li>Masalah eigen matriks umum $A\mathbf{c} = \Lambda B\mathbf{c}$ berukuran $2\times 2$</li>
    <li>Sifat pemisahan: $\lambda_1 \le \Lambda_1$ dan $\lambda_2 \le \Lambda_2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam metode Rayleigh-Ritz berdimensi $2$, kita menyusun matriks energi simetris $A_{ij} = \int_a^b (p\psi_i'\psi_j' + q\psi_i\psi_j)\,dx + \text{batas}$ dan matriks massa bobot $B_{ij} = \int_a^b w\psi_i\psi_j\,dx$, lalu menyelesaikan $\det(A - \Lambda B) = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pilih dua fungsi uji bebas linear $\psi_1, \psi_2$ yang memenuhi syarat batas esensial.</li>
    <li>Langkah 2: hitung entri matriks $A$ dan $B$ berukuran $2\times 2$.</li>
    <li>Langkah 3: selesaikan $\det(A-\Lambda B)=0$ untuk memperoleh dua akar real $\Lambda_1 \le \Lambda_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,1]$ dengan Dirichlet, memakai $\psi_1(x)=x(1-x)$ dan $\psi_2(x)=x^2(1-x)^2$ menurunkan taksiran $\lambda_1$ dari $10{,}0000$ menjadi $\Lambda_1 \approx 9{,}8697$ (eksak $\pi^2 \approx 9{,}8696$, galat $0{,}001\%$).</li>
    <li>Latihan: bentuk matriks $A$ dan $B$ untuk $\psi_1(x)=x(1-x)$ dan $\psi_2(x)=x(1-x)(1-2x)$ (keduanya langsung diagonal!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perluasan ke $N$ fungsi uji besar masuk ke ranah metode elemen hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka pembahasan kualitatif sifat osilasi akar pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $\psi_1, \psi_2$ yang hampir bergantung linear menyebabkan matriks $B$ hampir singular.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Sifat osilasi, pemisahan, dan jumlah akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kesederhanaan akar, teorema pemisahan dan perbandingan Sturm, teorema osilasi tepat n-1 akar interior, serta pengantar geometris transformasi sudut fase Prüfer.</p>

  <details>
  <summary><h3>A. Sifat kesederhanaan akar (zero) solusi nontrivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa solusi nontrivial persamaan Sturm-Liouville tidak pernah bersinggungan dengan sumbu-$x$ ($y(x_0)=y'(x_0)=0$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akibat ketunggalan masalah nilai awal bagi persamaan linear orde dua</li>
    <li>Setiap akar $x_0$ fungsi eigen $y_n(x)$ bersifat sederhana ($y_n'(x_0)\ne 0$)</li>
    <li>Berubahnya tanda $y_n(x)$ setiap kali melewati sebuah akar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y$ adalah solusi nontrivial dari $-[p(x)y']' + q(x)y = \lambda w(x)y$ pada selang reguler $[a,b]$, maka $y(x)$ dan $y'(x)$ tidak pernah sama dengan nol secara bersamaan di titik $x_0\in[a,b]$ mana pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: andaikan $y(x_0)=0$ dan $y'(x_0)=0$.</li>
    <li>Langkah 2: bandingkan dengan solusi trivial $z(x)\equiv 0$ yang memenuhi kondisi awal sama.</li>
    <li>Langkah 3: menurut teorema ketunggalan Picard-Lindelöf untuk persamaan linear reguler, haruslah $y(x)\equiv 0$ (kontradiksi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $\sin(nx)$, di setiap akar $x_k = k\pi/n$, turunannya adalah $n\cos(k\pi) = \pm n \ne 0$, sehingga grafik selalu memotong sumbu-$x$ secara melintang.</li>
    <li>Latihan: jelaskan mengapa di titik singular $x=0$ pada persamaan Bessel $J_0(x)$, teorema ketunggalan reguler tidak berlaku langsung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada selang reguler di mana $p(x)&gt;0$ dan koefisien kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama pembuktian teorema pemisahan Sturm (14B) dan hitungan akar fungsi eigen (14D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar sketsa fungsi eigen yang 'memantul' dari sumbu-$x$ di interior selang reguler selalu salah secara matematis.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Teorema pemisahan Sturm (Sturm separation theorem)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa di antara dua akar berurutan dari satu solusi bebas linear selalu terdapat tepat satu akar dari solusi bebas linear kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran tanda konstan Wronskian $p(x)W(y_1, y_2)(x) = C \ne 0$</li>
    <li>Evaluasi $W(y_1,y_2)$ pada dua akar berurutan $x_1 &lt; x_2$ dari $y_1$</li>
    <li>Kesimpulan perubahan tanda $y_2(x_1)$ dan $y_2(x_2)$ sehingga $y_2$ memiliki akar di $(x_1, x_2)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Pemisahan Sturm:</strong> Apabila $y_1$ dan $y_2$ adalah dua solusi real bebas linear dari persamaan Sturm-Liouville yang sama pada selang reguler, maka akar-akar $y_1$ dan $y_2$ saling berselang-seling: di antara dua akar berurutan $y_1$ terdapat tepat satu akar $y_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: gunakan identitas Abel sehingga $p(x)W(y_1, y_2) = C \ne 0$ (tidak berubah tanda).</li>
    <li>Langkah 2: pada dua akar berurutan $x_1 &lt; x_2$ dari $y_1$, tanda $y_1'(x_1)$ dan $y_1'(x_2)$ berlawanan.</li>
    <li>Langkah 3: karena $C = -p(x_k)y_1'(x_k)y_2(x_k)$ tetap bertanda sama dan $p&gt;0$, tanda $y_2(x_1)$ dan $y_2(x_2)$ wajib berlawanan; oleh teorema nilai antara, $y_2$ memiliki tepat satu akar di $(x_1,x_2)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: solusi bebas linear $\sin x$ dan $\cos x$ dari $y''+y=0$: di antara akar berurutan $\sin x$ ($0$ dan $\pi$) terdapat tepat satu akar $\cos x$ ($\pi/2$).</li>
    <li>Latihan: periksa sifat selang-seling akar pada pasangan solusi $J_0(x)$ dan $Y_0(x)$ pada selang $[1, 10]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian menggunakan Wronskian hanya berlaku untuk dua solusi dari $\lambda$ yang <em>sama</em>; untuk $\lambda$ berbeda digunakan teorema perbandingan (14C).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung Subbab 4C (identitas Abel) dan Subbab 14A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan dua solusi dari nilai eigen berbeda juga wajib berselang-seling tepat satu-satu.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Teorema perbandingan Sturm untuk dua nilai eigen berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menaikkan nilai eigen $\lambda$ atau menurunkan $q(x)$ membuat solusi berosilasi lebih cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua persamaan $-(py_1')'+q_1 y_1=0$ dan $-(py_2')'+q_2 y_2=0$ dengan $q_1 \ge q_2$</li>
    <li>Aplikasi langsung pada $q_1 = q - \lambda_1 w$ dan $q_2 = q - \lambda_2 w$ untuk $\lambda_2 &gt; \lambda_1$</li>
    <li>Bukti singkat dengan mengintegralkan $(y_2(py_1')' - y_1(py_2')')$ di antara dua akar $y_1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Perbandingan Sturm:</strong> Jika $y_1, y_2$ masing-masing memenuhi $-(p y_k')' + (q - \lambda_k w)y_k = 0$ pada $[a,b]$ dengan $p&gt;0, w&gt;0$ dan $\lambda_2 &gt; \lambda_1$, maka di antara dua akar berurutan dari $y_1$ selalu terdapat minimal satu akar dari $y_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: andaikan $y_1 &gt; 0$ dan $y_2 &gt; 0$ pada $(x_1, x_2)$ dengan $y_1(x_1)=y_1(x_2)=0$.</li>
    <li>Langkah 2: integralkan identitas $\frac{d}{dx}[p(y_1'y_2 - y_1y_2')] = (\lambda_2 - \lambda_1)w y_1 y_2$ pada $[x_1, x_2]$.</li>
    <li>Langkah 3: ruas kanan positif tegas, tetapi ruas kiri $p(x_2)y_1'(x_2)y_2(x_2) - p(x_1)y_1'(x_1)y_2(x_1) \le 0$ — kontradiksi!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi]$, antara akar $\sin x$ ($\lambda_1=1$) yakni $0$ dan $\pi$, solusi $\sin(2x)$ ($\lambda_2=4$) mempunyai akar di $\pi/2$ dan $\sin(3x)$ ($\lambda_3=9$) mempunyai dua akar di $\pi/3, 2\pi/3$.</li>
    <li>Latihan: jelaskan bagaimana menaikkan potensial $q(x)$ memperlambat osilasi spasial solusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Versi penuh Picone/Sturm-Picone ketika $p_1(x) \ge p_2(x)$ turut bervariasi dikutip sebagai perluasan standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin pembuktian langsung teorema jumlah akar (nodal theorem) di Subbab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda pada $y_1'(x_2)&lt;0$ vs $y_1'(x_1)&gt;0$ saat menuliskan bukti kontradiksi.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>D. Teorema osilasi Sturm: tepat $n-1$ akar interior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan aturan jumlah titik nol interior fungsi eigen ke-$n$ pada masalah Sturm-Liouville reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi eigen ke-$1$ ($y_1$) tidak pernah bernilai nol di $(a,b)$ (bertanda tetap)</li>
    <li>Fungsi eigen ke-$n$ ($y_n$) memiliki tepat $n-1$ akar sederhana di interior $(a,b)$</li>
    <li>Peran penting indeks dimulai dari $n=1$ (atau $n=0$ untuk Neumann dengan $0$ akar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Osilasi Sturm:</strong> Pada masalah Sturm-Liouville reguler dengan nilai eigen terurut $\lambda_1 &lt; \lambda_2 &lt; \cdots &lt; \lambda_n &lt; \cdots$, fungsi eigen ke-$n$ ($y_n$) mempunyai <strong>tepat $n-1$ akar</strong> di dalam selang terbuka $(a,b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi apakah masalah berstatus reguler dengan syarat batas terpisah.</li>
    <li>Langkah 2: identifikasi indeks pertama ($n=1 \implies n-1$ akar interior; $k=0 \implies k$ akar interior).</li>
    <li>Langkah 3: gunakan jumlah akar sebagai alat audit numerik untuk memastikan tidak ada nilai eigen yang terlewat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ di $[0,\pi]$ Dirichlet, $y_1=\sin x$ ($0$ akar interior), $y_2=\sin 2x$ ($1$ akar di $\pi/2$), $y_3=\sin 3x$ ($2$ akar di $\pi/3, 2\pi/3$).</li>
    <li>Latihan: jika sebuah solver numerik menghasilkan fungsi eigen yang memiliki $4$ akar di interior $(a,b)$ pada masalah reguler Dirichlet, tentukan nomor urut indeks $n$ nilai eigen tersebut. (Jawaban: $n=5$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pada masalah periodik, jumlah akar selalu genap berpasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Bab 12 dan Bab 14C ke validasi praktis spektrum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung titik ujung Dirichlet $y(a)=0$ atau $y(b)=0$ sebagai 'akar interior'.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Pengantar sudut fase Prüfer untuk pelacakan akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan transformasi koordinat polar Prüfer sebagai cara geometris modern untuk memahami kenaikan monoton jumlah akar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $y(x) = r(x)\sin\theta(x)$ dan $p(x)y'(x) = r(x)\cos\theta(x)$</li>
    <li>Persamaan fase orde satu: $\theta'(x) = \frac{1}{p(x)}\cos^2\theta + (\lambda w(x) - q(x))\sin^2\theta$</li>
    <li>Makna akar $y(x_k)=0$ sebagai titik di mana sudut $\theta(x_k) = k\pi$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Prüfer menuliskan vektor keadaan $(p y', y)$ dalam koordinat polar: $p(x)y'(x) = r(x)\cos\theta(x)$ dan $y(x) = r(x)\sin\theta(x)$, dengan $r(x)&gt;0$ dan sudut $\theta(x)$ kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: turunkan $\theta = \arctan(y/(py'))$ untuk memperoleh persamaan $\theta' = \frac{1}{p}\cos^2\theta + (\lambda w - q)\sin^2\theta$.</li>
    <li>Langkah 2: perhatikan bahwa setiap kali $\theta(x)=k\pi$, berlaku $\theta' = 1/p(x) &gt; 0$ sehingga sudut hanya melintas dari bawah ke atas.</li>
    <li>Langkah 3: terapkan syarat batas kiri $\theta(a;\lambda)=\gamma\in[0,\pi)$ dan cari $\lambda_n$ yang membuat $\theta(b;\lambda_n) = \delta + (n-1)\pi$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=\lambda y$ ($p=1, q=0, w=1$) dengan Dirichlet ($\theta(0)=0$), untuk $\lambda=1$, $\theta'=1 \implies \theta(x)=x$. Nilai eigen terjadi saat $\theta(L)=\sqrt{\lambda}L = n\pi$.</li>
    <li>Latihan: tunjukkan bahwa pada titik $\theta(x_0) = k\pi$, nilai $\theta'(x_0)=1/p(x_0)&gt;0$ berlaku terlepas dari tanda $q(x_0)$ maupun nilai $\lambda$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Transformasi Prüfer termodifikasi untuk perhitungan numerik presisi tinggi ada pada monograf Zettl.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan perspektif geometris modern yang memadukan seluruh sifat osilasi Sturm.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukarnya penempatan $\sin\theta$ dan $\cos\theta$ antara $y$ dan $py'$, yang membalik tanda suku $\theta'$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Ekspansi deret eigen dan alternatif Fredholm</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan ekspansi fungsi dalam basis eigen berbobot, identitas Parseval, konvergensi titik-demi-titik dan seragam, serta penyelesaian tak homogen melalui alternatif Fredholm.</p>

  <details>
  <summary><h3>A. Konstruksi deret eigen umum dan koefisien Fourier-umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus koefisien ekspansi fungsi sembarang $f(x)$ dalam basis fungsi eigen ortonormal berbobot $w(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi formal $f(x) \sim \sum_{n=1}^\infty c_n \phi_n(x)$</li>
    <li>Rumus koefisien $c_n = \langle f, \phi_n\rangle_w = \int_a^b f(x)\overline{\phi_n(x)}\,w(x)\,dx$</li>
    <li>Penulisan menggunakan fungsi eigen tak ternormalisasi $y_n$: $c_n = \frac{\int_a^b f y_n w\,dx}{\int_a^b y_n^2 w\,dx}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan himpunan lengkap fungsi eigen ortogonal $\{y_n\}$ terhadap bobot $w(x)$, deret Fourier-umum bagi $f \in L^2_w(a,b)$ adalah $f(x) \sim \sum_{n=1}^\infty c_n y_n(x)$ dengan $c_n = \frac{\langle f, y_n\rangle_w}{\langle y_n, y_n\rangle_w}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pastikan fungsi $f$ berada dalam $L^2_w(a,b)$ agar seluruh integral koefisien berhingga.</li>
    <li>Langkah 2: kalikan kedua ruas dengan $\overline{y_m(x)}w(x)$, lalu integralkan dari $a$ ke $b$.</li>
    <li>Langkah 3: gunakan ortogonalitas berbobot sehingga seluruh suku $n\ne m$ lenyap dan isolasi $c_m$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Cauchy-Euler $-[xy']'=\lambda x^{-1}y$ di $[1,e]$ dengan Dirichlet ($y_n=\sin(n\pi\ln x), \|y_n\|_w^2=1/2$), koefisien ekspansi $f(x)=\ln x$ adalah $c_n = 2\int_0^1 t\sin(n\pi t)\,dt = \frac{2(-1)^{n+1}}{n\pi}$.</li>
    <li>Latihan: hitung $c_1, c_2$ untuk $f(x)=1$ pada masalah Cauchy-Euler yang sama di $[1,e]$. (Jawaban: $c_1 = 4/\pi \approx 1{,}2732$, $c_2 = 0$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan aplikasi penyelesaian persamaan panas/gelombang penuh pada rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ortogonalitas (Bab 11) dan normalisasi (Bab 9E) ke representasi fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor bobot $w(x)$ di pembilang maupun penyebut saat menghitung koefisien $c_n$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi dalam norma $L^2_w$ dan identitas Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan sifat kelengkapan basis fungsi eigen reguler melalui konvergensi rata-rata kuadrat berbobot dan identitas energi Parseval.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti konvergensi $\lim_{N\to\infty} \left\|f - \sum_{n=1}^N c_n\phi_n\right\|_w = 0$</li>
    <li>Identitas Parseval: $\sum_{n=1}^\infty |c_n|^2 = \|f\|_w^2 = \int_a^b |f(x)|^2 w(x)\,dx$</li>
    <li>Alat audit numerik untuk mengecek ketepatan koefisien ekspansi yang telah dihitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Identitas Parseval Berbobot:</strong> Untuk setiap $f\in L^2_w(a,b)$ pada masalah Sturm-Liouville reguler dengan basis eigen ortonormal $\{\phi_n\}$, berlaku $\sum_{n=1}^\infty |\langle f,\phi_n\rangle_w|^2 = \int_a^b |f(x)|^2 w(x)\,dx$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: hitung jumlah kuadrat koefisien parsial $S_N = \sum_{n=1}^N |c_n|^2$ (dengan $\phi_n$ ternormalisasi).</li>
    <li>Langkah 2: bandingkan $S_N$ dengan energi total $\|f\|_w^2$.</li>
    <li>Langkah 3: pastikan $S_N \le \|f\|_w^2$ dan selisihnya menyusut ke $0$ saat $N$ bertambah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Subbab 15A ($f(x)=\ln x$, $w=x^{-1}$, $\phi_n=\sqrt{2}\sin(n\pi\ln x)$), $\tilde{c}_n = \frac{\sqrt{2}(-1)^{n+1}}{n\pi}$. Energi total $\|f\|_w^2 = 1/3 \approx 0{,}3333$, dan Parseval memberi $\sum_{n=1}^\infty \frac{2}{n^2\pi^2} = \frac{1}{3}$.</li>
    <li>Latihan: hitung sisa galat energi $\|f\|_w^2 - S_2$ untuk contoh di atas ($\approx 0{,}0800$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti kelengkapan penuh menggunakan teori operator kompak Hilbert-Schmidt hanya dirujuk ke literatur.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan jaminan konvergensi global $L^2_w$ sebelum membahas konvergensi titik-demi-titik (15C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi eigen tak ternormalisasi $y_n$ di dalam $\sum |c_n|^2 = \|f\|_w^2$ tanpa menyertakan faktor $\|y_n\|_w^2$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi titik-demi-titik dan fenomena Gibbs di lompatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum syarat keteraturan bagi $f(x)$ agar deret eigen konvergen menuju nilai tengah $\frac{1}{2}[f(x^+)+f(x^-)]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $f$ kontinu sepotong-sepotong dengan turunan kiri/kanan ada di interior</li>
    <li>Konvergensi ke $\frac{1}{2}[f(x^+)+f(x^-)]$ pada titik lompatan</li>
    <li>Perilaku di titik ujung Dirichlet $y_n(a)=y_n(b)=0$ ketika $f(a)\ne 0$ atau $f(b)\ne 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang terbuka $(a,b)$, deret eigen reguler dari fungsi kontinu sepotong-sepotong dan terdiferensialkan sepotong-sepotong konvergen titik-demi-titik ke nilai rata-rata $\frac{1}{2}[f(x^+)+f(x^-)]$, persis seperti deret Fourier klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: identifikasi semua titik diskontinuitas lompatan $f$ pada $(a,b)$.</li>
    <li>Langkah 2: pada titik kontinu, deret konvergen ke $f(x)$; pada lompatan, ke $\frac{1}{2}[f(x^+)+f(x^-)]$.</li>
    <li>Langkah 3: pada titik ujung Dirichlet, jumlah deret selalu bernilai $0$ meskipun $f(a)\ne 0$ atau $f(b)\ne 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada ekspansi $f(x)=1$ memakai $\sin(n\pi\ln x)$ di $[1,e]$, untuk setiap $x\in(1,e)$ deret konvergen ke $1$, tetapi di ujung $x=1$ dan $x=e$ jumlah deret tepat $0$.</li>
    <li>Latihan: jelaskan mengapa ekspansi $f(x)=1$ menggunakan fungsi eigen Neumann tidak memicu fenomena Gibbs di kedua titik ujung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti rinci fenomena Gibbs dan konstanta Wilbraham-Gibbs tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 15B untuk membedakan konvergensi energi vs titik-demi-titik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan deret eigen Dirichlet konvergen ke $f(a)$ di ujung selang padahal setiap suku bernilai nol di $x=a$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Konvergensi seragam dan penurunan suku demi suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan syarat agar deret eigen konvergen seragam pada $[a,b]$ sehingga operasi limit dan integral/turunan dapat dipertukarkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $f\in C^1([a,b])$ (atau kontinu dengan $f'$ kontinu sepotong-sepotong) dan memenuhi syarat batas esensial</li>
    <li>Laju peluruhan koefisien $|c_n| = O(n^{-2})$ ketika $f$ juga memenuhi syarat batas alami</li>
    <li>Keabsahan pengintegralan suku-demi-suku dalam $L^2_w(a,b)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f$ kontinu, $f'$ kontinu sepotong-sepotong pada $[a,b]$, dan $f$ memenuhi seluruh syarat batas homogen esensial, maka deret eigen reguler konvergen secara <strong>mutlak dan seragam</strong> ke $f(x)$ pada seluruh $[a,b]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek kontinuitas $f$ pada $[a,b]$.</li>
    <li>Langkah 2: cek kecocokan syarat batas homogen esensial pada kedua ujung.</li>
    <li>Langkah 3: gunakan laju peluruhan $O(n^{-2})$ untuk menjamin kekonvergenan uji-M Weierstrass.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $f(x)=x(1-x)$ pada $[0,1]$ Dirichlet, $f$ kontinu halus dan $f(0)=f(1)=0$, sehingga deret sinusnya konvergen seragam (koefisien meluruh seperti $1/n^3$).</li>
    <li>Latihan: bandingkan laju peluruhan koefisien ekspansi $f(x)=1$ vs $g(x)=x(1-x)$ pada basis $\sin(n\pi x)$ di $[0,1]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk basis reguler; konvergensi pada selang tak terbatas mensyaratkan syarat peluruhan di tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hierarki konvergensi pada Bab 15B–15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan deret eigen suku-demi-suku saat $f$ tidak memenuhi syarat batas Dirichlet dapat menghasilkan deret yang divergen.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Prinsip ekspansi operator tak homogen $L[y] - \mu wy = f$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kegunaan langsung ekspansi eigen dalam memecahkan masalah nilai batas tak homogen dan mengenali alternatif Fredholm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $y = \sum c_n y_n$ dan $f/w = \sum d_n y_n$</li>
    <li>Rumus solusi $c_n = \frac{d_n}{\lambda_n - \mu}$ ketika $\mu \notin \{\lambda_n\}$</li>
    <li>Kasus resonansi $\mu = \lambda_k$ dan syarat ortogonalitas $\langle f, y_k\rangle_1 = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah tak homogen $L[y] - \mu w(x)y = f(x)$ dengan syarat batas swaadjoin yang sama, jika $\mu$ bukan nilai eigen maka solusi uniknya diberikan oleh $y(x) = \sum_{n=1}^\infty \frac{d_n}{\lambda_n - \mu} y_n(x)$, dengan $d_n = \frac{\langle f, y_n\rangle_1}{\|y_n\|_w^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa apakah parameter $\mu$ berimpit dengan salah satu nilai eigen $\lambda_k$.</li>
    <li>Langkah 2: jika tidak, hitung $d_n$ dan bagi setiap $d_n$ dengan $(\lambda_n - \mu)$.</li>
    <li>Langkah 3: jika $\mu = \lambda_k$, periksa syarat solvabilitas Fredholm $\int_a^b f(x)y_k(x)\,dx = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y'' - y = f(x)$ di $[0,\pi]$ dengan $y(0)=y(\pi)=0$, karena $\mu=1=\lambda_1$ dan $y_1=\sin x$, solusi ada jika dan hanya jika $\int_0^\pi f(x)\sin x\,dx = 0$.</li>
    <li>Latihan: selesaikan $-y'' - 2y = \sin x + 3\sin(2x)$ pada $[0,\pi]$ dengan Dirichlet. (Jawaban: $y(x) = -\sin x + \frac{3}{2}\sin(2x)$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi fungsi Green sebagai invers integral $(L-\mu w)^{-1}$ menjadi topik terpisah di luar cakupan inti buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi aljabar paling langsung dari seluruh teori spektral Buku 30.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $f(x)$ dengan $w(x)$ secara konsisten saat mendefinisikan $d_n$, atau membagi dengan $\lambda_n - \mu = 0$ saat resonansi.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Pengantar masalah Sturm-Liouville singular</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan limit Green pada ujung singular, ilustrasi struktur Legendre dan Bessel, dikotomi titik-limit/lingkaran-limit Weyl, pemotongan domain reguler, dan kriteria spektrum diskret vs kontinu.</p>

  <details>
  <summary><h3>A. Mengapa masalah singular tetap memerlukan suku batas limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis syarat lenyapnya suku batas Green pada ujung singular menggunakan limit satu sisi $a^+$ dan $b^-$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $\lim_{x\to a^+} p(x)[y(x)v'(x)-y'(x)v(x)]$</li>
    <li>Peran $p(a)=0$ dalam melenyapkan suku batas secara otomatis untuk fungsi terbatas</li>
    <li>Perbandingan antara syarat batas titik vs syarat keterbatasan/integrabilitas kuadrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang singular $(a,b)$, rumus batas Green tetap sah dalam bentuk limit: $\int_a^b (vL[y] - yL[v])\,dx = \lim_{x\to b^-} p(x)W(y,v)(x) - \lim_{x\to a^+} p(x)W(y,v)(x)$, selama kedua limit berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: identifikasi titik ujung singular ($a, b$ di mana $p=0$, $w=0$, koefisien tak hingga, atau ujung $\pm\infty$).</li>
    <li>Langkah 2: periksa apakah syarat keterbatasan $y, y'$ (atau $y\in L^2_w$) membuat $\lim p(x)W(y,v)(x) = 0$.</li>
    <li>Langkah 3: jika limit bernilai $0$, maka realitas nilai eigen dan ortogonalitas berbobot tetap berlaku penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada persamaan Legendre $-[(1-x^2)y']'=\lambda y$ di $(-1,1)$, $p(\pm 1)=0$. Solusi yang terbatas bersama turunannya di $x=\pm 1$ memenuhi $\lim_{x\to\pm 1}(1-x^2)W(y,v)(x) = 0$.</li>
    <li>Latihan: verifikasi bahwa pada persamaan Hermite $-[e^{-x^2}y']'=2\lambda e^{-x^2}y$ di $(-\infty,\infty)$, berlaku $\lim_{x\to\pm\infty} e^{-x^2}W(P,Q)(x) = 0$ untuk sembarang polinomial $P, Q$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sifat khusus polinomial Legendre, Hermite, dan fungsi Bessel dibatasi hanya sebagai ilustrasi syarat batas singular (bukan cakupan rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4B dan Bab 6C ke mekanisme pembuktian pada domain singular.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan seluruh solusi persamaan singular memenuhi $\lim pW = 0$; solusi kedua yang meledak justru dibuang agar suku batas lenyap.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Ilustrasi singular I: masalah Legendre dan syarat keterbatasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa struktur Sturm-Liouville Legendre sebagai contoh prototipe singular dengan $p(a)=p(b)=0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar $-[(1-x^2)y']' = \lambda y$ pada $(-1,1)$</li>
    <li>Bobot $w(x)=1$ dan penyebab singularitas $p(-1)=p(1)=0$</li>
    <li>Bagaimana syarat keterbatasan di $\pm 1$ memilih spektrum diskret $\lambda_n = n(n+1)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Sturm-Liouville Legendre $-[(1-x^2)y']' = \lambda y$ pada $(-1,1)$ bersifat singular di kedua ujung karena $p(\pm 1)=0$. Menuntut solusi terbatas di $[-1,1]$ memaksa deret pangkat terhenti dan menghasilkan $\lambda_n = n(n+1)$ ($n=0,1,2,\dots$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kenali $p(x)=1-x^2, q(x)=0, w(x)=1$.</li>
    <li>Langkah 2: periksa syarat batas alami: $y$ terbatas di $x=\pm 1$.</li>
    <li>Langkah 3: terapkan uji limit Green dari Subbab 16A untuk menjamin $\lambda_n\in\mathbb{R}$ dan ortogonalitas terhadap $w(x)=1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n=0$ ($\lambda_0=0, y_0=1$) dan $n=1$ ($\lambda_1=2, y_1=x$), keduanya terbatas di $[-1,1]$ dan memenuhi $\int_{-1}^1 1\cdot x\,dx = 0$.</li>
    <li>Latihan: periksa apakah solusi kedua Legendre $Q_0(x) = \frac{1}{2}\ln\frac{1+x}{1-x}$ memenuhi $\lim_{x\to 1^-}(1-x^2)W(1, Q_0)(x) = 0$. (Limitnya $= 1 \ne 0$!)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus Rodrigues maupun pembangkit Legendre (milik rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 5B dan 16A dengan contoh singular terbatas.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa $p(1)W(1,Q_0)(1) = 1 \ne 0$ justru menjadi alasan mengapa $Q_0$ bukan fungsi eigen masalah Legendre.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Ilustrasi singular II: masalah Bessel pada $(0, R)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa singularitas titik $x=0$ pada persamaan Bessel $-[xy']'+(\nu^2/x)y=\lambda xy$ beserta syarat batas di $x=R$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga gejala singularitas di $x=0$: $p(0)=0$, $w(0)=0$, dan $q(x)=\nu^2/x\to\infty$ (bila $\nu\ne 0$)</li>
    <li>Syarat keterbatasan di $x=0$ yang menyingkirkan fungsi $Y_\nu$</li>
    <li>Syarat batas reguler (Dirichlet/Neumann/Robin) di ujung kanan $x=R$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Bessel $-[xy']' + \frac{\nu^2}{x}y = \lambda xy$ pada $(0,R)$ adalah masalah setengah-singular: singular di $x=0$ dan reguler di $x=R$. Pemilihan solusi terbatas di $x=0$ ($J_\nu(\sqrt{\lambda}x)$) digabung dengan syarat batas homogen di $x=R$ menghasilkan spektrum diskret positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: identifikasi $(p,q,w)=(x, \nu^2/x, x)$ dan selang $(0,R)$.</li>
    <li>Langkah 2: terapkan syarat keterbatasan di $x=0^+$ dan syarat homogen di $x=R$.</li>
    <li>Langkah 3: terapkan ortogonalitas berbobot dengan $w(x)=x$: $\int_0^R J_\nu(\alpha_{m}x/R)J_\nu(\alpha_{n}x/R)\,x\,dx = 0$ untuk $m\ne n$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dengan $\nu=0$ dan $y(R)=0$, nilai eigennya adalah $\lambda_n = (z_{0,n}/R)^2$, dengan $z_{0,1}\approx 2{,}4048$ (untuk $R=1$, $\lambda_1 \approx 5{,}7832$).</li>
    <li>Latihan: periksa apakah masalah Bessel pada $[1,2]$ dengan $y(1)=y(2)=0$ masih memerlukan syarat keterbatasan. (Jawaban: tidak, karena masalahnya reguler!)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan deret Fourier-Bessel dan aplikasi silinder menjadi cakupan rumpun 03 dan rumpun 08.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 5C dalam kerangka teorema limit Green Bab 16A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan bobot $w(x)=x$ pada integral ortogonalitas maupun pada perhitungan hasil bagi Rayleigh Bessel.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Pengantar dikotomi titik-limit dan lingkaran-limit (Weyl)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep klasik Weyl tentang banyaknya solusi $L^2_w$ di dekat titik ujung singular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik lingkaran-limit (<em>limit-circle</em>): semua solusi termasuk $L^2_w$ di dekat ujung singular</li>
    <li>Definisi titik-limit (<em>limit-point</em>): paling banyak satu solusi bebas linear termasuk $L^2_w$</li>
    <li>Kebutuhan syarat batas di ujung: wajib bila <em>limit-circle</em>, otomatis tertutup bila <em>limit-point</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik ujung singular $b$, persamaan dikatakan bertipe <strong>lingkaran-limit</strong> (LC) bila untuk suatu $\lambda\in\mathbb{C}$ seluruh solusi masuk ke $L^2_w(c,b)$, dan bertipe <strong>titik-limit</strong> (LP) bila hanya paling banyak satu solusi bebas linear yang masuk ke $L^2_w(c,b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: uji keanggotaan $L^2_w$ pada dua solusi bebas linear persamaan di dekat titik ujung singular.</li>
    <li>Langkah 2: jika hanya satu yang masuk $L^2_w$ (LP), tidak perlu syarat batas eksplisit di ujung tersebut.</li>
    <li>Langkah 3: jika kedua solusi masuk $L^2_w$ (LC), wajib ditambahkan satu syarat batas swaadjoin agar operator swaadjoin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $-y''=0$ di $(0,\infty)$ dengan $w=1$, solusi $y_1=1$ dan $y_2=x$ keduanya tidak berada dalam $L^2(1,\infty)$, sehingga $x=\infty$ bertipe <em>limit-point</em>.</li>
    <li>Latihan: pada Bessel $-[xy']'+\frac{\nu^2}{x}y=0$ di $(0,1)$ dengan $w=x$, uji $x^\nu$ dan $x^{-\nu}$ ($\nu&gt;0$) dalam $\int_0^1 |y|^2 x\,dx$ untuk menunjukkan LC bila $0\le \nu &lt; 1$ dan LP bila $\nu \ge 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan definisi dan contoh kunci tanpa bukti lingkaran Weyl lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 30 ke literatur lanjutan Zettl dan Coddington-Levinson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik ujung singular selalu memerlukan satu syarat batas tambahan seperti halnya ujung reguler.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan masalah singular melalui pemotongan selang reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gagasan praktis memotong selang singular $(a,b)$ menjadi selang reguler $[a+\varepsilon, b-\varepsilon]$ untuk analisis awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah terpotong $-[py']'+qy=\lambda wy$ pada $[a+\varepsilon, b-\varepsilon]$</li>
    <li>Penerapan seluruh teorema reguler pada masalah terpotong</li>
    <li>Perilaku konvergensi $\lambda_n(\varepsilon)$ saat $\varepsilon \to 0^+$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak masalah singular berujung <em>limit-circle</em> maupun <em>limit-point</em> dapat didekati secara numerik dengan mengganti ujung singular $a$ oleh $a+\varepsilon$ ($\varepsilon&gt;0$ kecil) disertai syarat batas reguler yang sesuai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: potong ujung singular dengan parameter kecil $\varepsilon&gt;0$.</li>
    <li>Langkah 2: jalankan perhitungan nilai eigen reguler untuk nilai $\varepsilon$ yang mengecil ($0{,}1; 0{,}01; 0{,}001$).</li>
    <li>Langkah 3: pantau kestabilan $\lambda_1(\varepsilon)$ dan $\lambda_2(\varepsilon)$ menuju nilai batas berhingga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Bessel $\nu=0$ di $(0,1)$ dengan $y(\varepsilon)=y(1)=0$, saat $\varepsilon\to 0^+$ nilai eigen pertama turun monoton menuju $\lambda_1 = z_{0,1}^2 \approx 5{,}7832$.</li>
    <li>Latihan: jelaskan mengapa masalah $-y''=\lambda y$ di $(0,L)$ memiliki $\lambda_1 = \pi^2/L^2 \to 0$ saat $L\to\infty$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema konvergensi spektral ketat untuk pemotongan domain ada di monograf Zettl bab akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori singular (Bab 16) dengan perhitungan praktis masalah reguler (Bab 6–14).</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong ujung singular tanpa mengecek keselarasan syarat batas di $a+\varepsilon$ terhadap sifat solusi di $a$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>F. Kapan spektrum singular tetap diskret vs menjadi kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan kriteria kualitatif sederhana untuk membedakan masalah singular berspektrum diskret dari berspektrum kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum diskret: potensial $q(x)/w(x) \to +\infty$ di ujung tak terbatas (misal osilator harmonik)</li>
    <li>Spektrum kontinu: $q(x)/w(x)$ menuju konstanta berhingga saat $x\to\infty$ (misal $-y''=\lambda y$ di $(0,\infty)$)</li>
    <li>Peran keterbatasan selang pada Legendre dan Bessel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang tak terbatas dengan $p=w=1$, jika $q(x)\to +\infty$ saat $|x|\to\infty$, spektrum tetap diskret murni menuju $+\infty$; jika $q(x)\to 0$, muncul spektrum kontinu pada $[0,\infty)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cek apakah selang terbatas atau tak terbatas.</li>
    <li>Langkah 2: pada selang tak terbatas, periksa perilaku $q(x)/w(x)$ saat $|x|\to\infty$.</li>
    <li>Langkah 3: laporkan apakah solusi mengharuskan deret diskret atau transformasi integral.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada osilator harmonik $-y'' + x^2 y = \lambda y$ di $(-\infty,\infty)$, $q(x)=x^2\to+\infty$, spektrumnya diskret murni $\lambda_n = 2n+1$ ($n=0,1,2,\dots$).</li>
    <li>Latihan: prediksi jenis spektrum (diskret atau kontinu) untuk $-y'' + |x|y = \lambda y$ di $(-\infty,\infty)$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis transformasi integral (Fourier/Hankel) untuk spektrum kontinu berada di luar cakupan Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan transformasi Liouville-Green di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua masalah pada selang tak terbatas otomatis tidak mempunyai nilai eigen diskret.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S2] (Haberman, 2019).</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Transformasi Liouville dan studi kasus terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi Liouville-Green menuju bentuk normal Schrödinger dan mempraktikkan tiga studi kasus terpadu: batang tak seragam, konversi non-swaadjoin, dan transisi ambang Robin.</p>

  <details>
  <summary><h3>A. Transformasi Liouville: menyederhanakan $(p, w)$ menjadi $(1, 1)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan substitusi variabel bebas dan tak bebas Liouville yang mengubah bentuk Sturm-Liouville umum menjadi bentuk normal Schrödinger $-u'' + Q(t)u = \lambda u$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel bebas baru (jarak optik): $t(x) = \int_a^x \sqrt{\frac{w(s)}{p(s)}}\,ds$</li>
    <li>Variabel tak bebas baru: $u(t) = [p(x)w(x)]^{1/4} y(x)$</li>
    <li>Konsekuensi: hasil kali dalam $\int_a^b y^2 w\,dx$ berubah tepat menjadi $\int_0^L u^2\,dt$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Liouville memetakan $-[p(x)y']' + q(x)y = \lambda w(x)y$ pada $[a,b]$ menjadi bentuk normal $-u''(t) + Q(t)u(t) = \lambda u(t)$ pada $[0,L]$ dengan $L = \int_a^b \sqrt{w/p}\,dx$, menggunakan $t'(x)=\sqrt{w/p}$ dan $u=[pw]^{1/4}y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: pastikan $p, w \in C^2([a,b])$ dan positif tegas pada $[a,b]$.</li>
    <li>Langkah 2: hitung variabel baru $t(x) = \int_a^x \sqrt{w(s)/p(s)}\,ds$ dan panjang total $L=t(b)$.</li>
    <li>Langkah 3: substitusikan $y = [pw]^{-1/4}u$ dan kumpulkan seluruh suku tak memuat $\lambda$ ke dalam potensial efektif $Q(t)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Cauchy-Euler $-[xy']'=\lambda x^{-1}y$ di $[1,e]$, $t = \ln x \in [0,1]$ dan $[pw]^{1/4}=1 \Rightarrow u=y$, menghasilkan $-u''(t)=\lambda u(t)$.</li>
    <li>Latihan: hitung $t(x)$ dan $L$ untuk $-[e^{2x}y']' = \lambda y$ pada $[0,1]$. (Jawaban: $t = 1 - e^{-x}$, $L = 1 - e^{-1} \approx 0{,}6321$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membutuhkan $p, w \in C^2$ agar $Q(t)$ terdefinisi kontinu klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara eksak rumus asimtotik Weyl di Bab 10F dengan bentuk normal $-u''+Qu=\lambda u$.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering ialah lupa pangkat seperempat $[pw]^{1/4}$ dan menulis $[pw]^{1/2}$ sehingga suku $u'(t)$ gagal hilang.</p>

  <p><em>Rujukan subbab:</em> [S4] (Coddington &amp; Levinson, 1955) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi normatif dan perubahan syarat batas di bawah Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa bahwa transformasi Liouville melestarikan nilai eigen, ortogonalitas, dan sifat swaadjoin syarat batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $\int_0^L u_m(t)u_n(t)\,dt = \int_a^b y_m(x)y_n(x)w(x)\,dx$</li>
    <li>Invariansi syarat batas Dirichlet ($y=0 \iff u=0$)</li>
    <li>Perubahan konstanta pada syarat batas Neumann/Robin akibat turunan $[pw]^{1/4}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Liouville bersifat uniter antara $L^2_w(a,b)$ dan $L^2(0,L)$: seluruh nilai eigen $\lambda_n$ tetap persis sama, dan syarat Dirichlet tetap Dirichlet, sedangkan syarat Neumann murni $y'=0$ umumnya berubah menjadi syarat Robin pada $u$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: gunakan $u^2\,dt = (pw)^{1/2}y^2 \cdot (w/p)^{1/2}\,dx = w y^2\,dx$ untuk membuktikan sifat uniter.</li>
    <li>Langkah 2: substitusikan $y = \psi(x)u$ ($\psi=(pw)^{-1/4}$) ke syarat batas $y'(a)-h_1 y(a)=0$.</li>
    <li>Langkah 3: terapkan aturan rantai $y' = \psi' u + \psi t' u'$ untuk membaca koefisien syarat batas Robin baru bagi $u$ di $t=0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $y'(a)=0$, jika $\psi'(a)\ne 0$, diperoleh $u'(0) + \frac{\psi'(a)}{\psi(a)t'(a)}u(0)=0$ (berubah menjadi syarat Robin!).</li>
    <li>Latihan: buktikan bahwa jika $p(x)w(x)$ konstan di seluruh selang, maka syarat batas Neumann tetap Neumann setelah transformasi Liouville.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian transformasi spektral tak uniter.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 17A agar tidak salah menerjemahkan syarat batas saat memakai bentuk normal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $y'(a)=0$ selalu berubah menjadi $u'(0)=0$ padahal turunan faktor $[pw]^{-1/4}$ menghasilkan suku $u(0)$.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus I: batang tak seragam berkonduktivitas linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan analisis lengkap dari model fisis hingga batas nilai eigen dan ortogonalitas pada $-[(1+x)y']' = \lambda y$ di $[0,1]$ dengan $y(0)=y(1)=0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi $(p, q, w, I) = (1+x, 0, 1, [0,1])$ dan status reguler</li>
    <li>Uji teorema spektral: real, sederhana, positif tegas, tepat $n-1$ akar interior</li>
    <li>Taksiran Rayleigh $R[x(1-x)]$ dibanding batas perbandingan konstan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus batang tak seragam $-[(1+x)y']' = \lambda y$ pada $[0,1]$ dengan $y(0)=y(1)=0$ menggabungkan seluruh tahapan Buku 30 tanpa mengandalkan fungsi spesial Bessel secara langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: verifikasi $p(x)=1+x\ge 1&gt;0$, $q=0$, $w=1$ pada $[0,1]$, syarat Dirichlet $\implies$ reguler dan $\lambda_n&gt;0$.</li>
    <li>Langkah 2: batas perbandingan konstan dengan $p\in[1,2]$: $\pi^2 \approx 9{,}8696 \le \lambda_1 \le 2\pi^2 \approx 19{,}7392$.</li>
    <li>Langkah 3: hasil bagi Rayleigh untuk $u(x)=x(1-x)$: $\int_0^1 (1+x)(1-2x)^2\,dx = \frac{1}{2}$, $\int_0^1 x^2(1-x)^2\,dx = \frac{1}{30}$, sehingga $R[u] = \frac{1/2}{1/30} = 15{,}0000$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: hasil bagi Rayleigh $R[u]=15{,}0000$ langsung menyempitkan kurungan nilai eigen pertama menjadi $9{,}8696 \le \lambda_1 \le 15{,}0000$.</li>
    <li>Latihan: hitung integral Weyl $\int_0^1 (1+x)^{-1/2}\,dx = 2(\sqrt{2}-1) \approx 0{,}8284$ dan peroleh asimtotik $\lambda_n \sim 14{,}38 n^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian eksak memakai fungsi Bessel $J_0, Y_0$ dapat dilakukan sebagai verifikasi tambahan di luar bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, 5, 6, 7, 10, 11, 12, 13, dan 14 pada satu contoh utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengikutsertakan faktor $(1+x)$ di dalam integral $\int_0^1 (1+x)(u')^2\,dx$ sehingga salah mendapat $R[u]=10$ bukannya $15$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus II: masalah non-swaadjoin menjadi bentuk standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan analisis menyeluruh persamaan awal yang belum swaadjoin: $y'' + 2y' + \lambda e^x y = 0$ pada $[0,1]$ dengan $y(0)=0, y'(1)=0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penemuan faktor pengintegralan $\mu(x)=e^{2x}$ dan identifikasi $(p,q,w)=(e^{2x}, 0, e^{3x})$</li>
    <li>Uji reguler, realitas, kesederhanaan, kepositifan, dan pernyataan ortogonalitas berbobot $w(x)=e^{3x}$</li>
    <li>Perhitungan panjang optik Weyl dan taksiran asimtotik $\lambda_n$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah $y'' + 2y' + \lambda e^x y = 0$, $a_1/a_0 = 2$ memberi $p(x)=e^{2x}$ dan $\mu(x)=e^{2x}$. Bentuk standarnya adalah $-[e^{2x}y']' = \lambda e^{3x}y$, sehingga fungsi beratnya adalah $w(x)=e^{3x}$ (bukan $e^x$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: konversi ke bentuk swaadjoin dan verifikasi balik $-(e^{2x}y')' - \lambda e^{3x}y = -e^{2x}(y''+2y'+\lambda e^x y)=0$.</li>
    <li>Langkah 2: konfirmasi status reguler pada $[0,1]$ dengan batas campuran Dirichlet-Neumann $\implies \lambda_n &gt; 0$ sederhana dan ortogonal terhadap $w(x)=e^{3x}$.</li>
    <li>Langkah 3: hitung integral panjang optik Weyl $L = \int_0^1 \sqrt{e^{3x}/e^{2x}}\,dx = 2(e^{1/2}-1) \approx 1{,}2974$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dengan $L \approx 1{,}2974$, asimtotik nilai eigen untuk batas campuran Dirichlet-Neumann adalah $\lambda_n \sim \left(\frac{(n-1/2)\pi}{1{,}2974}\right)^2 \approx 5{,}863(n-1/2)^2$.</li>
    <li>Latihan: jelaskan mengapa mahasiswa yang lupa mengalikan ruas kanan dengan $\mu(x)=e^{2x}$ akan salah mencatat $w(x)=e^x$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel numerik akar fungsi Bessel modifikasi dari persamaan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Studi Kasus I dengan kasus yang membutuhkan faktor pengintegralan terlebih dahulu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perkalian $\mu(x)$ pada koefisien $\lambda$ adalah jebakan paling sering dalam ujian teori Sturm-Liouville.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019).</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus III: analisis syarat batas Robin dengan parameter kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan transisi tanda nilai eigen pertama $\lambda_1$ pada masalah $-y'' = \lambda y$ di $[0,1]$ dengan $y(0)=0, y'(1)+h y(1)=0$ saat $h$ bervariasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi ambang kritis $h = -1$ tempat $\lambda_1 = 0$ muncul ($y_1(x)=x$)</li>
    <li>Rezim $h &gt; -1$: seluruh nilai eigen positif tegas ($\lambda_n &gt; 0$)</li>
    <li>Rezim $h &lt; -1$: tepat satu nilai eigen negatif $\lambda_1 &lt; 0$ dan seluruh $\lambda_n &gt; 0$ ($n\ge 2$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $-y''=\lambda y$ di $[0,1]$ dengan $y(0)=0, y'(1)+h y(1)=0$, pengujian kandidat $\lambda=0$ memberi $y(x)=c x$ sehingga $y'(1)+hy(1)=c(1+h)=0$, yang mengunci ambang kritis tepat di $h=-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: uji apakah $\lambda=0$ dapat menjadi nilai eigen dengan memasukkan solusi homogen $y=c_1+c_2x$.</li>
    <li>Langkah 2: untuk $h &lt; -1$, uji kandidat negatif $\lambda=-\kappa^2$ ($\kappa&gt;0$) sehingga $y=\sinh(\kappa x)$ dan $\tanh\kappa = -\kappa/h$.</li>
    <li>Langkah 3: perhatikan sifat kecekungan $\tanh\kappa$ menjamin paling banyak satu akar $\kappa&gt;0$, sehingga hanya $\lambda_1$ yang bisa negatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $h=-2$, $\tanh\kappa = \kappa/2$ memberi $\kappa\approx 1{,}9150$ dan $\lambda_1 \approx -3{,}6672$, sementara $\lambda_2$ tetap positif.</li>
    <li>Latihan: tentukan nilai kritis $h$ untuk $-y''=\lambda y$ pada selang $[0, L]$ dengan $y(0)=0, y'(L)+hy(L)=0$. (Jawaban: $h = -1/L$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rezim nilai eigen negatif tunggal ini menjadi peringatan penting agar selalu memeriksa tanda $h$ pada Bab 7D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 7D, Bab 10E, dan Bab 12E dalam satu kajian transisi parameter utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan uji khusus $\lambda=0$ sehingga gagal menemukan titik transisi eksak $h=-1/L$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Sintesis alur kerja audit dan laporan verifikasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup yang merangkum daftar periksa bentuk standar, audit kriteria nilai eigen dan simetri batas, uji silang tiga lapis, jembatan lintas-rumpun, serta format laporan akhir analisis Sturm-Liouville.</p>

  <details>
  <summary><h3>A. Daftar periksa audit bentuk standar Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa baku delapan poin untuk mengaudit apakah sebuah persamaan diferensial sudah dinormalisasi dengan benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poin 1–4: keswaadjoinan $a_0'=a_1$, konvensi tanda, kepositifan $p&gt;0$ dan $w&gt;0$, serta selang $I$</li>
    <li>Poin 5–8: verifikasi balik ekspansi, klasifikasi reguler/periodik/singular, tipe syarat batas, dan satuan fisis</li>
    <li>Dokumentasi standar dalam format ringkas empat serangkai $(p,q,w,I)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit bentuk standar adalah prosedur verifikasi wajib sebelum mengutip teorema spektral mana pun, memastikan tidak ada kesalahan tanda, faktor pengintegralan, atau klasifikasi ujung selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: periksa $a_0'(x)=a_1(x)$ dan pastikan konvensi $-[py']'+qy=\lambda wy$ konsisten.</li>
    <li>Langkah 2: verifikasi $p(x)&gt;0$ dan $w(x)&gt;0$ pada $(a,b)$ serta periksa nilainya di kedua ujung $a, b$.</li>
    <li>Langkah 3: lakukan ekspansi balik dan catat empat serangkai $(p,q,w,I)$ secara eksplisit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $x^2y'' + 3xy' + (\lambda x^2 - 1)y = 0$ di $[1,2]$, faktor pengintegralan $\mu(x)=x$ memberi $-[x^3y']' + xy = \lambda x^3 y$. Verifikasi: $-(x^3y''+3x^2y')+xy-\lambda x^3y = -x[x^2y''+3xy'+(\lambda x^2-1)y]=0$.</li>
    <li>Latihan: jalankan daftar periksa 8 poin pada $e^{-x}y'' - e^{-x}y' + (\lambda - 2)y = 0$ di $[0,1]$ dengan $y(0)=y(1)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit persamaan diferensial dan syarat batas; bukan verifikasi numerik kode komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–8 ke dalam satu daftar periksa operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati uji nilai $p(a), p(b), w(a), w(b)$ sehingga masalah singular salah dicatat sebagai reguler.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>B. Daftar periksa audit kriteria nilai eigen dan simetri batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan verifikasi yang memastikan klaim realitas, kepositifan, kesederhanaan, dan ortogonalitas berbobot benar-benar sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit realitas: $p, q, w$ real, $w&gt;0$, syarat batas swaadjoin</li>
    <li>Audit kepositifan: tanda $q(x)$ dan tanda parameter Robin $h_1, h_2$ (atau bentuk kuadrat matriks $K$)</li>
    <li>Audit kesederhanaan/multiplisitas: terpisah (maks 1) vs kopel/periodik (maks 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klaim tentang spektrum $\{\lambda_n\}$ harus ditautkan ke hipotesis spesifiknya. Klaim '$\lambda_n$ real' menuntut simetri Green; klaim '$\lambda_n &gt; 0$' menuntut energi positif tegas; klaim '$\lambda_n$ sederhana' menuntut syarat batas terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: cocokkan tipe syarat batas (terpisah, periodik, anti-periodik, kopel $\det K=1$).</li>
    <li>Langkah 2: periksa apakah mode nol $\lambda=0$ atau mode negatif $\lambda&lt;0$ mungkin muncul.</li>
    <li>Langkah 3: tuliskan kesimpulan spektral hanya sepanjang hipotesis yang benar-benar terverifikasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada masalah periodik dengan $p(a)=p(b)$ dan $q(x)\equiv 0$, audit yang benar menyatakan '$\lambda_n$ real, $\lambda_0=0$ sederhana, $\lambda_n&gt;0$ bermultiplisitas paling banyak 2, dan fungsi eigen dari nilai eigen berbeda ortogonal terhadap $w(x)$.'</li>
    <li>Latihan: identifikasi klaim berlebih dari pernyataan: 'Semua masalah Sturm-Liouville pada selang terbatas memiliki nilai eigen positif, sederhana, dan ortogonal terhadap $1$.'</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema operator non-swaadjoin.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7–12 menjadi satu prosedur keputusan cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan syarat realitas, kepositifan, dan kesederhanaan seolah-olah semuanya otomatis berlaku tanpa syarat batas yang cocok.</p>

  <p><em>Rujukan subbab:</em> [S3] (Zettl, 2005) [S4] (Coddington &amp; Levinson, 1955).</p>

  </details>

  <details>
  <summary><h3>C. Prosedur verifikasi contoh terhitung dan batas Rayleigh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap perhitungan nilai eigen eksak maupun hampiran melewati uji konsistensi silang (identitas, batas perbandingan, dan jumlah akar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang 1: $\lambda_n^- \le \lambda_n \le \lambda_n^+$ (batas koefisien ekstrem)</li>
    <li>Uji silang 2: $\lambda_1 \le R[u]$ untuk fungsi uji $u$ yang sah</li>
    <li>Uji silang 3: jumlah akar interior fungsi eigen ke-$n$ tepat $n-1$ (kasus reguler)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi numerik tiga lapis—kurungan perbandingan, batas atas Rayleigh, dan hitungan akar Sturm—mampu menangkap hampir seluruh kesalahan aljabar maupun kekeliruan program saat mengerjakan masalah Sturm-Liouville.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: hitung kurungan kasar $\lambda_1^- \le \lambda_1 \le \lambda_1^+$ dari ekstrem $(p,q,w)$.</li>
    <li>Langkah 2: hitung $R[u]$ untuk satu fungsi uji sederhana; pastikan $\lambda_1^- \le R[u]$ dan nilai eksak/numerik $\lambda_1 \le R[u]$.</li>
    <li>Langkah 3: cek jumlah akar interior fungsi eigen dan uji ortogonalitas berbobot untuk pasangan $(y_1, y_2)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada studi kasus Bab 17C ($-[(1+x)y']'=\lambda y$ di $[0,1]$ Dirichlet), setiap jawaban $\lambda_1$ di luar selang $[9{,}8696;\; 15{,}0000]$ langsung ditolak oleh uji silang.</li>
    <li>Latihan: rancang uji silang tiga lapis untuk masalah Bessel $-[xy']'=\lambda xy$ pada $(0,1)$ dengan $y(1)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit matematis mandiri untuk penulis naskah, mahasiswa, maupun analis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11, 13, 14, dan 17 ke dalam protokol mutu akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka nilai eigen dari kalkulator atau pustaka komputasi tanpa membandingkannya terhadap batas bawah dan atas analitik.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

  <details>
  <summary><h3>D. Pemetaan jembatan menuju fungsi spesial dan PDP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara jelas bagaimana seluruh struktur Buku 30 menjadi fondasi langsung bagi rumpun 03 (fungsi spesial) dan rumpun 08 (PDP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan ke rumpun 03: mengapa ortogonalitas Legendre, Chebyshev, Hermite, Laguerre, dan Bessel berasal dari bobot $w(x)$ Buku 30</li>
    <li>Kaitan ke rumpun 08: bagaimana pemisahan variabel pada batang/membran/silinder selalu bermuara pada masalah Sturm-Liouville</li>
    <li>Kaitan ke Buku 31: pelengkapan teori masalah nilai batas lanjutan dalam rumpun 07</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teori Sturm-Liouville adalah bahasa pemersatu yang menjelaskan mengapa berbagai deret fungsi spesial yang tampak berbeda sebenarnya tunduk pada satu teorema realitas, ortogonalitas, dan kelengkapan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: kenali setiap masalah fungsi spesial baru sebagai pasangan $(p,q,w,I)$ dari Buku 30.</li>
    <li>Langkah 2: langsung baca bobot ortogonalitasnya dari $w(x)$ tanpa menghafal tabel terpisah.</li>
    <li>Langkah 3: gunakan hasil ekspansi Bab 15 saat menyelesaikan PDP linear tak homogen di rumpun 08.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: peralihan dari $y''+\lambda y=0$ (Buku 29) $\to$ $-[py']'+qy=\lambda wy$ (Buku 30) $\to$ deret Legendre/Bessel (rumpun 03) $\to$ solusi panas silinder (rumpun 08).</li>
    <li>Latihan: petakan tiga persamaan fungsi spesial pilihan Anda ke dalam empat serangkai $(p,q,w,I)$ masing-masing.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menduplikasi pembahasan rinci polinomial ortogonal (rumpun 03) atau persamaan panas/gelombang/Laplace (rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan Buku 30 sekaligus menyatukan peta kurikulum cabang Persamaan Diferensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan setiap fungsi spesial sebagai bab terpisah yang harus dihafal dari nol alih-alih sebagai contoh khusus bentuk Sturm-Liouville.</p>

  <p><em>Rujukan subbab:</em> [S2] (Haberman, 2019) [S1] (Boyce, DiPrima, &amp; Meade, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Format laporan akhir analisis masalah Sturm-Liouville</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun templat pelaporan ringkas yang merangkum bentuk standar, klasifikasi, sifat spektral, batas nilai eigen, dan bukti verifikasi dalam satu lembar kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib: bentuk standar $(p,q,w,I)$, tipe syarat batas, status reguler/periodik/singular</li>
    <li>Ringkasan sifat spektral: realitas, tanda $\lambda_1$, batas multiplisitas, bobot ortogonalitas</li>
    <li>Hasil terverifikasi: taksiran/nilai eksak $\lambda_n$, kurungan pembanding, dan catatan audit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah laporan analisis Sturm-Liouville dinyatakan lengkap bila memuat: (1) persamaan awal dan faktor pengintegralan, (2) empat serangkai bentuk standar beserta verifikasi balik, (3) klasifikasi dan audit syarat batas, (4) kriteria spektral, serta (5) hasil perhitungan atau kurungan yang tervalidasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Langkah 1: tulis bagian identifikasi $(p,q,w,I)$ dan bukti konversi.</li>
    <li>Langkah 2: cantumkan kesimpulan teorema (realitas, kepositifan, kesederhanaan, ortogonalitas berbobot).</li>
    <li>Langkah 3: lampirkan uji silang Rayleigh/perbandingan/akar dan rujukan sumber yang dipakai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ringkasan akhir untuk Bab 17C: 'Bentuk standar $-[(1+x)y']'=\lambda y$, $I=[0,1]$, Dirichlet, reguler; $\lambda_n$ real, sederhana, positif tegas; $w(x)=1$; kurungan $9{,}8696 \le \lambda_1 \le 15{,}0000$; asimtotik $\lambda_n \sim 14{,}38 n^2$; seluruh 8 poin audit terpenuhi.'</li>
    <li>Latihan: susun laporan akhir satu paragraf untuk masalah Cauchy-Euler $x^2y''+3xy'+(1+\lambda)y=0$ pada $[1,e]$ dengan $y(1)=y(e)=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Merupakan subbab penutup resmi Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh daftar periksa Bab 18A–18C dan menjadi standar keluaran buku <em>Teori Sturm-Liouville: Bentuk Standar dan Kriteria Eigen</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan hasil nilai eigen akhir tanpa menyertakan fungsi berat $w(x)$ dan status syarat batas sehingga pembaca tidak bisa memverifikasi ortogonalitas.</p>

  <p><em>Rujukan subbab:</em> [S1] (Boyce, DiPrima, &amp; Meade, 2017) [S2] (Haberman, 2019) [S3] (Zettl, 2005).</p>

  </details>

</details>


<h2>Daftar Pustaka &amp; Catatan Verifikasi Sumber</h2>

<p>Seluruh definisi, teorema, bukti, dan kriteria nilai eigen pada blueprint ini merujuk pada sumber akademik otoritatif yang telah diverifikasi metadata dan edisinya pada 2026-12-20:</p>

<ul>
  <li><strong>(Boyce, DiPrima, &amp; Meade, 2017)</strong> — Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). John Wiley &amp; Sons. ePub ISBN 978-1-119-37792-4 (BRV ISBN 978-1-119-25600-7). URL: https://www.wiley.com/en-us/shop/general-introductory-mathematics/elementary-differential-equations-enhanced-etext-11th-edition-p-9781119320630</li>
  <li><strong>(Haberman, 2019)</strong> — Haberman, R. (2019). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (5th ed., Pearson Modern Classic / Global ed.). Pearson Education. ISBN 978-0-321-79705-6 (eText ISBN 978-1-4886-5954-6). URL: https://www.pearson.com/en-nz/subject-catalog/p/applied-partial-differential-equations-with-fourier-series-and-boundary-value-problems/P200000008097/9781488659546</li>
  <li><strong>(Zettl, 2005)</strong> — Zettl, A. (2005). <em>Sturm-Liouville Theory</em> (Mathematical Surveys and Monographs, Vol. 121). American Mathematical Society. ISBN 978-0-8218-3905-8 (reprint ISBN 978-0-8218-5267-5). URL: https://books.google.mn/books/about/Sturm_Liouville_Theory.html?id=NhlavdENDNkC&amp;hl=mn</li>
  <li><strong>(Coddington &amp; Levinson, 1955)</strong> — Coddington, E. A., &amp; Levinson, N. (1955). <em>Theory of Ordinary Differential Equations</em>. McGraw-Hill (reprint Krieger Publishing, 1984). ISBN 978-0-89874-755-3. URL rujukan sitasi: https://www.mdpi.com/2073-4352/12/7/904</li>
</ul>

<p><strong>Catatan Verifikasi:</strong> Rujukan di atas diverifikasi untuk kesesuaian penulis, tahun edisi, penerbit, dan ISBN. Notasi dan konvensi tanda pada buku ini memakai bentuk baku $-\frac{d}{dx}\bigl[p(x)\frac{dy}{dx}\bigr] + q(x)y = \lambda w(x)y$ dengan $p(x)&gt;0$, $w(x)&gt;0$, sehingga nilai eigen terurut menaik $\lambda_1 &lt; \lambda_2 &lt; \dots \to +\infty$.</p>
