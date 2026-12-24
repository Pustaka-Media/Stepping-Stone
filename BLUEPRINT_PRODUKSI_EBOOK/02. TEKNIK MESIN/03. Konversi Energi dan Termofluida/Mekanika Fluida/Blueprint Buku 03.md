<h1>Kinematika Aliran: Garis Arus dan Konservasi Massa</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN &rsaquo; Cabang 03. Konversi Energi dan Termofluida &rsaquo; Rumpun Mekanika Fluida &rsaquo; Buku 03. Cetak biru struktur buku ini merancang 19 bab dan 96 subbab bertingkat yang membahas deskripsi kinematika fluida (Lagrangian dan Eulerian), medan kecepatan dan percepatan, visualisasi garis aliran (<em>streamline</em>, <em>pathline</em>, <em>streakline</em>, <em>timeline</em>), deformasi dan vortisitas elemen fluida, teorema transpor Reynolds, konservasi massa bentuk integral maupun diferensial (persamaan kontinuitas), serta pengantar fungsi arus dan potensial kecepatan untuk aliran inkompresibel dua dimensi.</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
<li><strong>[S1]</strong> &Ccedil;engel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (4th ed.). McGraw-Hill Education. ISBN 978-1-259-69653-4.</li>
<li><strong>[S2]</strong> White, F. M. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN 978-1-260-57554-5.</li>
<li><strong>[S3]</strong> Fox, R. W., McDonald, A. T., &amp; Mitchell, J. W. (2020). <em>Fox and McDonald&rsquo;s Introduction to Fluid Mechanics</em> (10th ed.). John Wiley &amp; Sons. ISBN 978-1-119-60376-4.</li>
<li><strong>[S4]</strong> Munson, B. R., Okiishi, T. H., Huebsch, W. W., &amp; Rothmayer, A. P. (2013). <em>Fundamentals of Fluid Mechanics</em> (7th ed.). John Wiley &amp; Sons. ISBN 978-1-118-11613-5.</li>
</ul>

<p><strong>Peta Batas Cakupan Rumpun:</strong> Buku 03 berfokus eksklusif pada deskripsi gerak fluida tanpa gaya (kinematika) dan hukum kekekalan massa. Sifat dasar fluida seperti viskositas dan tegangan permukaan dibahas pada Buku 01; kesetimbangan tekanan statis dan gaya hidrostatika pada Buku 02; persamaan energi Bernoulli serta kehilangan <em>head</em> pada Buku 04; sedangkan neraca momentum dan persamaan Navier-Stokes penuh dibahas pada buku lanjutan dinamika fluida.</p>

<h2>Daftar Bab Buku 03</h2>

<details>
<summary><h2>Bab 1: Pendekatan Lagrangian dan Eulerian dalam Kinematika Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan dua kerangka acuan fundamental untuk menggambarkan gerak partikel fluida tanpa meninjau gaya penyebabnya.</p>
  <details>
  <summary><h3>A. Pengertian kinematika aliran versus dinamika fluida</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan deskripsi geometri gerak dari gaya dan tekanan penyebabnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan kinematika aliran dari hidrostatika dan dinamika fluida berdasarkan variabel utama yang dianalisis.</p>
  <h4>Poin bahasan</h4><p>Definisi kinematika fluida sebagai studi kecepatan, percepatan, rotasi, dan deformasi; kontras terhadap dinamika yang melibatkan gaya, tekanan, dan tegangan geser; relevansi kinematika pada perancangan saluran, nosel, dan pengukuran debit.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi $\mathbf{r}(t)$, kecepatan $\mathbf{V}$ ($\text{m/s}$), percepatan $\mathbf{a}$ ($\text{m/s}^2$), waktu $t$ ($\text{s}$), dan kerapatan fluida $\rho$ ($\text{kg/m}^3$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi variabel masukan apakah hanya posisi, kecepatan, dan waktu; (2) periksa apakah persamaan membutuhkan gaya eksternal $\mathbf{F}$ atau tekanan $p$; (3) klasifikasikan persoalan sebagai kinematika murni bila diselesaikan melalui geometri medan aliran dan konservasi massa [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran air melewati pipa mengecil dari $D_1 = 0{,}20\text{ m}$ ke $D_2 = 0{,}10\text{ m}$ dengan $V_1 = 1{,}5\text{ m/s}$ menghasilkan $V_2 = 6{,}00\text{ m/s}$ murni dari kinematika dan kontinuitas tanpa mengetahui tekanan. Latihan: klasifikasikan perhitungan gaya dorong jet pada dinding sebagai kinematika atau dinamika.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hukum kedua Newton atau persamaan Bernoulli; fokus hanya pada kerangka konseptual deskripsi gerak [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh bab pada Buku 03 dan memperjelas batas terhadap Buku 02 (statika) serta Buku 04 (energi).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan penurunan kecepatan akibat penyempitan pipa dengan besarnya penurunan tekanan statis.</p>
  </details>
  <details>
  <summary><h3>B. Deskripsi Lagrangian: pelacakan partikel individu</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan posisi dan kecepatan sebagai fungsi identitas awal partikel dan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan lintasan partikel fluida menggunakan koordinat awal dan waktu serta menghitung kecepatan dan percepatan material.</p>
  <h4>Poin bahasan</h4><p>Konsep partikel fluida atau titik material; penandaan identitas dengan koordinat awal $(x_0, y_0, z_0)$; fungsi lintasan $\mathbf{r}(\mathbf{r}_0, t)$; kelebihan pada pelacakan polutan atau semprotan serta kelemahan pada aliran kontinu dalam pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat awal $\mathbf{r}_0 = (x_0, y_0, z_0)$, posisi $\mathbf{r} = (x, y, z)$, kecepatan partikel $\mathbf{V}_p$, dan percepatan partikel $\mathbf{a}_p$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\mathbf{V}_p = \left(\frac{\partial \mathbf{r}}{\partial t}\right)_{\mathbf{r}_0}$ dan $\mathbf{a}_p = \left(\frac{\partial^2 \mathbf{r}}{\partial t^2}\right)_{\mathbf{r}_0}$. Langkah: (1) tetapkan label awal $\mathbf{r}_0$; (2) turunkan terhadap $t$ dengan $\mathbf{r}_0$ konstan; (3) evaluasi pada $t$ tertentu [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika partikel bergerak mengikuti $x = x_0 e^{2t}$ dan $y = y_0 e^{-2t}$, maka $u_p = 2x_0 e^{2t}$ dan $a_{px} = 4x_0 e^{2t}$; untuk $x_0 = 0{,}5\text{ m}$ pada $t = 0\text{ s}$, diperoleh $u_p = 1{,}0\text{ m/s}$ dan $a_{px} = 2{,}0\text{ m/s}^2$. Latihan: hitung $v_p$ dan $a_{py}$ pada $y_0 = 1{,}0\text{ m}$, $t = 0{,}5\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pelacakan kinematika dasar partikel titik tanpa efek tumbukan antar-tetesan atau gaya hambat Stokes [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1A dan menjadi jembatan konseptual menuju transformasi ke sudut pandang Eulerian pada Bab 1C dan 1D.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan terhadap koordinat posisi saat ini $(x,y,z)$ alih-alih menahan $(x_0,y_0,z_0)$ tetap konstan.</p>
  </details>
  <details>
  <summary><h3>C. Deskripsi Eulerian: medan aliran pada titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Meninjau sifat aliran di titik ruang tetap sebagai fungsi posisi dan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan medan kecepatan dan skalar Eulerian serta menjelaskan mengapa metode ini dominan dalam rekayasa fluida.</p>
  <h4>Poin bahasan</h4><p>Definisi medan kecepatan $\mathbf{V}(x, y, z, t)$; medan skalar tekanan $p(x, y, z, t)$ dan massa jenis $\rho(x, y, z, t)$; analogi pengukuran stasiun cuaca tetap dan probe tabung Pitot di dalam terowongan angin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kecepatan $\mathbf{V}(x, y, z, t) = u\mathbf{i} + v\mathbf{j} + w\mathbf{k}$ dengan komponen skalar $u, v, w$ ($\text{m/s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi Eulerian: (1) definisikan volume atau domain ruang $(x, y, z)$; (2) substitusikan koordinat titik pengamatan dan waktu $t$; (3) hitung besar kecepatan $|\mathbf{V}| = \sqrt{u^2 + v^2 + w^2}$ dan arah sudut $\theta = \arctan(v/u)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada medan $u = 2x$ dan $v = -2y$ ($\text{m/s}$), di titik tetap $(1, 2)\text{ m}$ diperoleh $u = 2{,}0\text{ m/s}$, $v = -4{,}0\text{ m/s}$, dan $|\mathbf{V}| = \sqrt{20} = 4{,}4721\text{ m/s}$ dengan sudut $\theta = -63{,}43^\circ$. Latihan: hitung $|\mathbf{V}|$ di titik $(2, 1)\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi instrumen sensor kecepatan (hot-wire atau LDV); hanya formulasi matematis medan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa matematis utama Bab 2 sampai Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen kecepatan $u$ hanya bergantung pada $x$, padahal secara umum bergantung pada $(x, y, z, t)$.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi antara koordinat Lagrangian dan Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lintasan partikel dengan medan kecepatan ruang melalui eliminasi label awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah deskripsi Lagrangian menjadi Eulerian dan sebaliknya untuk medan aliran satu dan dua dimensi sederhana.</p>
  <h4>Poin bahasan</h4><p>Substitusi balik identitas awal $(x_0, y_0, z_0)$; integrasi sistem persamaan diferensial biasa $\mathrm{d}x/\mathrm{d}t = u(x,y,t)$ untuk merekonstruksi lintasan Lagrangian dari medan Eulerian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat awal $x(0) = x_0$, $y(0) = y_0$; kecepatan Lagrangian $\mathbf{V}_p(\mathbf{r}_0, t) = \mathbf{V}(\mathbf{r}(\mathbf{r}_0, t), t)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lagrangian ke Eulerian: (1) turunkan $\mathbf{r}(\mathbf{r}_0, t)$ terhadap $t$; (2) selesaikan $\mathbf{r}_0$ dalam fungsi $(\mathbf{r}, t)$; (3) substitusikan ke ekspresi kecepatan. Eulerian ke Lagrangian: integrasikan $\mathrm{d}\mathbf{r}/\mathrm{d}t = \mathbf{V}(\mathbf{r}, t)$ dengan syarat awal $\mathbf{r}_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $x = x_0 e^{2t}$ dan $y = y_0 e^{-2t}$, diperoleh $u_p = 2x_0 e^{2t} = 2x$ dan $v_p = -2y_0 e^{-2t} = -2y$, sehingga medan Euleriannya adalah $\mathbf{V} = 2x\mathbf{i} - 2y\mathbf{j}$ (tunak). Latihan: transformasikan $x = x_0 + t^2$, $y = y_0 e^t$ ke bentuk Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada fungsi eksplisit yang dapat diinversi secara analitis; metode integrasi numerik dibahas ringkas pada Bab 19 [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B dan 1C secara langsung serta menjadi landasan penurunan turunan material di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran selalu tunak hanya karena percepatan awal partikel bernilai konstan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan kerangka acuan pada kasus rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan pendekatan Lagrangian, Eulerian, atau campuran paling efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kerangka acuan yang tepat untuk tiga skenario industri nyata disertai justifikasi teknis terukur.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya komputasi, ketersediaan data sensor, dan jenis pertanyaan rekayasa: dispersi aerosol di cerobong (Lagrangian), aliran dalam saluran pipa (Eulerian), dan sistem injeksi bahan bakar (Eulerian-Lagrangian) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume kendali tetap (<em>fixed CV</em>), volume kendali bergerak (<em>moving CV</em>), serta jumlah partikel terlacak $N_p$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) periksa apakah besaran target melekat pada partikel diskret atau pada batas mesin; (2) jika batas mesin tetap (katup, pompa, pipa), pilih Eulerian; (3) jika lintasan dan waktu tinggal partikel menjadi target utama, pilih Lagrangian [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung debit air $Q$ pada pipa berdiameter $0{,}20\text{ m}$, pengukuran di satu penampang tetap (Eulerian) hanya memerlukan profil kecepatan $u(r)$, bukan pelacakan $10^{25}$ molekul air per detik. Latihan: pilih kerangka acuan terbaik untuk memprediksi sebaran abu vulkanik dan aliran di dalam diffuser turbin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma CFD berbasis partikel (SPH atau DEM) secara rinci [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan konsep medan kecepatan serta klasifikasi aliran pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pelacakan Lagrangian pada analisis aliran pipa tunak berkecepatan tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Medan Kecepatan dan Klasifikasi Aliran Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ragam medan aliran berdasarkan ketergantungan waktu, ruang, dimensi, dan sifat fisis utama.</p>
  <details>
  <summary><h3>A. Aliran tunak (steady) versus tak tunak (unsteady)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketergantungan waktu di titik ruang tetap dari perubahan yang dialami partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi aliran tunak dan tak tunak secara matematis menggunakan turunan parsial terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Definisi tunak $\partial / \partial t = 0$ di semua titik tetap; contoh aliran tunak (operasi pompa pada putaran nominal) dan tak tunak (pembukaan katup cepat, gelombang pasang); konsep aliran kuasi-tunak pada pengosongan tangki lambat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan parsial waktu $\partial \mathbf{V}/\partial t$, $\partial \rho/\partial t$, dan skala waktu karakteristik $T$ ($\text{s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) nyatakan medan dalam koordinat Eulerian; (2) hitung $\partial u/\partial t$, $\partial v/\partial t$, dan $\partial w/\partial t$; (3) aliran tunak jika dan hanya jika seluruh turunan waktu tersebut bernilai nol untuk seluruh domain ruang [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Medan $u = 2x$, $v = -2y$ memiliki $\partial \mathbf{V}/\partial t = \mathbf{0}$ sehingga tunak, meskipun partikel mengalami percepatan konvektif $a_x = 4x$. Sebaliknya $V(x,t) = 2(1+x)(1+t/4)$ tak tunak karena $\partial V/\partial t = 0{,}5(1+x) \neq 0$. Latihan: uji ketunakan medan $u = 3x^2 t$, $v = -6xyt$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik aliran turbulen rata-rata waktu (RANS); fokus pada definisi deterministik [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penyederhanaan turunan material (Bab 3) dan persamaan kontinuitas (Bab 10–13).</p>
  <h4>Kesalahan umum</h4><p>Mengira percepatan partikel harus nol pada aliran tunak.</p>
  </details>
  <details>
  <summary><h3>B. Aliran seragam (uniform) versus tak seragam (non-uniform)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perubahan vektor kecepatan terhadap posisi ruang pada satu saat tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan aliran seragam dari tak seragam berdasarkan gradien ruang vektor kecepatan.</p>
  <h4>Poin bahasan</h4><p>Definisi seragam $\partial \mathbf{V}/\partial s = 0$ di sepanjang wilayah yang ditinjau; aliran dalam pipa lurus panjang berpenampang konstan versus aliran pada nosel konvergen atau belokan pipa [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien ruang $\nabla \mathbf{V}$, koordinat lintasan $s$ ($\text{m}$), dan panjang nosel $L$ ($\text{m}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) bekukan waktu $t = t_0$; (2) bandingkan magnitudo dan arah $\mathbf{V}$ di dua posisi berbeda; (3) perhatikan bahwa perubahan arah saja (misal belokan pipa berkecepatan skalar konstan) sudah membuat aliran tak seragam [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir pada kecepatan $V = 2{,}0\text{ m/s}$ konstan di pipa lurus $D = 0{,}15\text{ m}$ bersifat seragam (rata-rata penampang), namun saat melewati nosel sepanjang $L = 1{,}0\text{ m}$ di mana $V$ naik ke $4{,}5\text{ m/s}$, aliran menjadi tak seragam. Latihan: klasifikasikan aliran saat katup dibuka pada pipa lurus berdiameter tetap.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan hanya berlaku pada skala rata-rata penampang atau medan potensial sebelum efek lapisan batas penuh [S2].</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan Bab 2A untuk menghasilkan empat kombinasi aliran: tunak-seragam, tunak-tak seragam, tak tunak-seragam, dan tak tunak-tak seragam.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran pada belokan pipa dengan laju skalar konstan sebagai aliran seragam.</p>
  </details>
  <details>
  <summary><h3>C. Dimensi aliran: satu, dua, dan tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah koordinat ruang yang dibutuhkan untuk menggambarkan medan kecepatan secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan persoalan tiga dimensi nyata menjadi model satu atau dua dimensi dengan justifikasi kesalahan minimal.</p>
  <h4>Poin bahasan</h4><p>Aliran 1D (pendekatan rata-rata penampang pipa), aliran 2D planar atau aksisimetrik $(r, z)$ pada pipa bundar, dan aliran 3D kompleks (sayap berujung bebas atau impeler pompa sentrifugal) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen kecepatan $(u, v, w)$ dalam koordinat Kartesius atau $(v_r, v_\theta, v_z)$ dalam koordinat silinder [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi dimensi: (1) periksa simetri geometri; (2) periksa rasio perubahan variabel di tiap sumbu; (3) kurangi dimensi hanya jika variasi pada sumbu tertentu jauh lebih kecil dibanding sumbu utama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada profil laminar pipa bundar $u(r) = u_{\max}(1 - r^2/R^2)$ dengan $R = 0{,}05\text{ m}$ dan $u_{\max} = 2{,}0\text{ m/s}$, aliran secara eksak bersifat 1D dalam koordinat silinder karena hanya bergantung pada $r$, meski terlihat 2D di Kartesius. Latihan: tentukan dimensi aliran di sekitar pilar jembatan silinder yang sangat panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kriteria kesalahan numerik untuk pemotongan dimensi aliran turbulen 3D [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan pada pemilihan bentuk persamaan kontinuitas diferensial di Bab 12 dan fungsi arus 2D di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan aliran selalu 3D hanya karena wadahnya bervolume tiga dimensi.</p>
  </details>
  <details>
  <summary><h3>D. Aliran viskos versus tak viskos (inviscid) dan bilangan Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Mengenali peran gesekan internal fluida melalui rasio gaya inersia terhadap gaya viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Reynolds pipa dan membedakan wilayah aliran laminar, transisi, serta turbulen secara operasional.</p>
  <h4>Poin bahasan</h4><p>Konsep daerah lapisan batas di dekat dinding dan wilayah inti tak viskos di luarnya; pengaruh viskositas dinamik $\mu$ dan kinematik $\nu$; klasifikasi laminar ($Re &lt; 2300$), transisi ($2300 \le Re \le 4000$), dan turbulen ($Re &gt; 4000$) untuk aliran dalam pipa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Reynolds $Re = \rho V D / \mu = V D / \nu$ (tak berdimensi), diameter pipa $D$ ($\text{m}$), viskositas dinamik $\mu$ ($\text{Pa}\cdot\text{s}$), dan $\nu = \mu / \rho$ ($\text{m}^2/\text{s}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) ambil sifat $\rho$ dan $\mu$ sesuai suhu fluida; (2) tentukan panjang karakteristik $D$ (atau diameter hidrolik $D_h$); (3) hitung $Re$ dan bandingkan terhadap ambang batas geometri terkait [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Air pada $20^\circ\text{C}$ ($\rho = 998\text{ kg/m}^3$, $\mu = 1{,}002 \times 10^{-3}\text{ Pa}\cdot\text{s}$) mengalir di pipa $D = 0{,}20\text{ m}$ dengan $V_1 = 1{,}5\text{ m/s}$ menghasilkan $Re = 298\,802$ (turbulen). Latihan: hitung $Re$ untuk minyak ($\rho = 850\text{ kg/m}^3$, $\mu = 0{,}1\text{ Pa}\cdot\text{s}$) pada $D = 0{,}05\text{ m}$ dan $V = 1{,}0\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ketebalan lapisan batas Blasius atau faktor gesekan Moody (dibahas pada Buku 04 dan buku lapisan batas) [S1].</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan distribusi profil kecepatan di Bab 9 dan validitas aliran potensial di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ambang $Re = 2300$ pipa untuk pelat datar eksternal yang memiliki ambang transisi sekitar $5 \times 10^5$.</p>
  </details>
  <details>
  <summary><h3>E. Aliran inkompresibel versus kompresibel (bilangan Mach)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat kapan kerapatan fluida boleh dianggap konstan dalam kinematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan validitas asumsi aliran inkompresibel untuk gas berdasarkan nilai bilangan Mach.</p>
  <h4>Poin bahasan</h4><p>Perbedaan cairan (hampir selalu inkompresibel) dan gas (dapat dimodelkan inkompresibel pada kecepatan rendah); ambang praktis $Ma &lt; 0{,}3$ (perubahan densitas $&lt; 5\%$); contoh udara di terowongan angin rendah versus nosel supersonik [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Mach $Ma = V / c$ (tak berdimensi), kecepatan suara gas ideal $c = \sqrt{k R T}$ ($\text{m/s}$), rasio kalor spesifik $k$, konstanta gas $R$ ($\text{J/(kg}\cdot\text{K)}$), suhu mutlak $T$ ($\text{K}$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kompresibilitas: (1) hitung $c = \sqrt{k R T}$ dengan $T$ dalam Kelvin; (2) hitung $Ma = V/c$; (3) jika $Ma &lt; 0{,}3$, asumsi $\rho \approx \text{konstan}$ layak dipakai dalam kontinuitas volume [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara pada $T = 300\text{ K}$ ($k = 1{,}4$, $R = 287\text{ J/(kg}\cdot\text{K)}$) memiliki $c = 347{,}19\text{ m/s}$. Kecepatan $V_1 = 50\text{ m/s}$ memberi $Ma = 0{,}144 &lt; 0{,}3$ (inkompresibel), sedangkan $V_2 = 117{,}19\text{ m/s}$ memberi $Ma = 0{,}338 &gt; 0{,}3$ (mulai kompresibel). Latihan: hitung $V$ maksimum udara pada $20^\circ\text{C}$ agar $Ma \le 0{,}3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gelombang kejut normal atau aliran Fanno/Rayleigh [S3].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan konservasi massa cairan (Bab 10A) dan gas kompresibel (Bab 10B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap aliran gas otomatis harus diselesaikan dengan persamaan kompresibel tanpa memeriksa $Ma$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Medan Percepatan dan Turunan Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan aturan rantai untuk percepatan partikel fluida di dalam kerangka Eulerian.</p>
  <details>
  <summary><h3>A. Konsep turunan material (substansial)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju perubahan sifat di titik tetap dengan yang dialami partikel bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menginterpretasikan operator turunan material $\mathrm{D}/\mathrm{D}t$ untuk medan skalar maupun vektor.</p>
  <h4>Poin bahasan</h4><p>Penurunan aturan rantai pada suhu $T(x(t), y(t), z(t), t)$; suku lokal (perubahan akibat waktu) dan suku konvektif (perubahan akibat perpindahan partikel menuju wilayah bersifat lain) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Operator $\frac{\mathrm{D}}{\mathrm{D}t} = \frac{\partial}{\partial t} + (\mathbf{V} \cdot \nabla)$, dengan operator gradien $\nabla = \mathbf{i}\frac{\partial}{\partial x} + \mathbf{j}\frac{\partial}{\partial y} + \mathbf{k}\frac{\partial}{\partial z}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sembarang medan skalar $\phi(x,y,z,t)$: (1) hitung turunan parsial waktu $\partial \phi/\partial t$; (2) hitung gradien ruang $\nabla \phi$; (3) ambil hasil kali titik $\mathbf{V} \cdot \nabla \phi$; (4) jumlahkan keduanya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu air di pipa tunak meningkat sepanjang aliran $T(x) = 20 + 0{,}5x\ (^\circ\text{C})$ dan kecepatan $u = 2{,}0\text{ m/s}$, laju pemanasan yang dirasakan partikel adalah $\mathrm{D}T/\mathrm{D}t = 0 + 2{,}0(0{,}5) = 1{,}0\ ^\circ\text{C/s}$. Latihan: hitung $\mathrm{D}T/\mathrm{D}t$ jika ada pula pemanasan seragam $\partial T/\partial t = 0{,}3\ ^\circ\text{C/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup formulasi koordinat Kartesius; bentuk koordinat silinder dibahas pada Bab 3D [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi percepatan fluida (Bab 3B–3C) serta syarat batas kinetik dan konservasi massa diferensial (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathrm{D}T/\mathrm{D}t = 0$ hanya karena termometer tetap menunjukkan suhu konstan.</p>
  </details>
  <details>
  <summary><h3>B. Percepatan lokal dan percepatan konvektif</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab percepatan partikel menjadi perubahan temporal dan gradien kecepatan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komponen percepatan lokal, konvektif, dan total pada medan aliran 1D maupun 2D.</p>
  <h4>Poin bahasan</h4><p>Makna fisik percepatan lokal $\partial \mathbf{V}/\partial t$ (misal pompa dihidupkan) dan percepatan konvektif $(\mathbf{V} \cdot \nabla)\mathbf{V}$ (misal air dipercepat memasuki corong nosel tunak) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{a} = \frac{\partial \mathbf{V}}{\partial t} + u\frac{\partial \mathbf{V}}{\partial x} + v\frac{\partial \mathbf{V}}{\partial y} + w\frac{\partial \mathbf{V}}{\partial z}$ ($\text{m/s}^2$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komputasi: (1) susun komponen $u, v, w$; (2) hitung turunan terhadap $t$ untuk $\mathbf{a}_{\text{lokal}}$; (3) hitung kombinasi $u u_x + v u_y + w u_z$ untuk $a_{x,\text{konv}}$, begitu pula untuk $y$ dan $z$; (4) jumlahkan dan cari magnitudo $|\mathbf{a}|$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nosel 1D $V(x,t) = V_0(1+x/L)(1+t/T)$ dengan $V_0 = 2{,}0\text{ m/s}$, $L = 1{,}0\text{ m}$, $T = 4{,}0\text{ s}$, di titik $x = 0{,}5\text{ m}$ dan $t = 2{,}0\text{ s}$ diperoleh $V = 4{,}50\text{ m/s}$, $a_{\text{lokal}} = 0{,}750\text{ m/s}^2$, $a_{\text{konv}} = 13{,}500\text{ m/s}^2$, dan $a_{\text{total}} = 14{,}250\text{ m/s}^2$. Latihan: ulangi pada $x = 0\text{ m}$ dan $t = 4{,}0\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan gaya bersih $\rho \mathbf{a}$ atau persamaan Euler [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3A secara langsung dan menjadi dasar analisis nosel konvergen pada Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali $V$ pada suku konvektif sehingga hanya menulis $\partial V/\partial x$.</p>
  </details>
  <details>
  <summary><h3>C. Analisis percepatan dua dimensi dan medan stagnasi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi vektor percepatan lengkap pada medan aliran 2D klasik seperti aliran sudut stagnasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $a_x$, $a_y$, serta magnitudo dan arah percepatan total di titik sembarang medan aliran 2D.</p>
  <h4>Poin bahasan</h4><p>Sifat medan stagnasi $u = 2x$, $v = -2y$; keberadaan titik stagnasi $(0, 0)$ di mana kecepatan nol tetapi gradien kecepatan tak nol; orientasi vektor percepatan menjauhi titik stagnasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$a_x = u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y}$, $a_y = u\frac{\partial v}{\partial x} + v\frac{\partial v}{\partial y}$, $|\mathbf{a}| = \sqrt{a_x^2 + a_y^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan aliran tunak agar suku lokal nol; (2) hitung empat turunan parsial $u_x, u_y, v_x, v_y$; (3) substitusikan titik $(x, y)$ ke rumus $a_x$ dan $a_y$; (4) bandingkan arah $\mathbf{a}$ terhadap arah $\mathbf{V}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u = 2x$, $v = -2y$ di titik $(1, 2)\text{ m}$: $u = 2\text{ m/s}$, $v = -4\text{ m/s}$, $a_x = (2)(2) + (-4)(0) = 4{,}00\text{ m/s}^2$, $a_y = (2)(0) + (-4)(-2) = 8{,}00\text{ m/s}^2$, sehingga $|\mathbf{a}| = 8{,}9443\text{ m/s}^2$. Latihan: hitung $|\mathbf{a}|$ pada titik $(1, 1)\text{ m}$ dan $(-1, 2)\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada aliran planar tak viskos ideal; efek pemisahan lapisan batas di sudut tajam tidak dimasukkan [S2].</p>
  <h4>Keterkaitan</h4><p>Akan divisualisasikan sebagai garis arus hiperbolik di Bab 4 dan dianalisis potensial kecepatannya di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira percepatan di titik stagnasi selalu tak terhingga atau berlawanan arah dengan aliran masuk.</p>
  </details>
  <details>
  <summary><h3>D. Percepatan dalam koordinat garis arus (s, n)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan percepatan menjadi komponen tangensial (perubahan laju) dan normal (perubahan arah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung percepatan tangensial $a_s$ dan normal $a_n$ di sepanjang lintasan melengkung.</p>
  <h4>Poin bahasan</h4><p>Definisi koordinat intrinsik $(s, n)$ dengan $n$ mengarah ke pusat kelengkungan lokal $R$; kaitan percepatan normal sentripetal dengan kelengkungan lintasan; interpretasi fisik pada belokan pipa dan pusaran air [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$a_s = \frac{\partial V}{\partial t} + V\frac{\partial V}{\partial s}$ dan $a_n = \frac{V^2}{R}$, dengan $R$ jari-jari kelengkungan lokal ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi kecepatan lokal $V$ dan jari-jari kelengkungan $R$ dari geometri garis arus; (2) hitung $a_s$ untuk melihat perubahan laju; (3) hitung $a_n = V^2/R$ yang selalu mengarah ke pusat kelengkungan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Fluida berkecepatan tetap $V = 6{,}0\text{ m/s}$ melewati belokan pipa berjari-jari $R = 0{,}50\text{ m}$ memiliki $a_s = 0\text{ m/s}^2$ dan percepatan normal $a_n = 36 / 0{,}50 = 72{,}0\text{ m/s}^2$ ke arah pusat belokan. Latihan: berapa $a_n$ jika kecepatan diturunkan menjadi $3{,}0\text{ m/s}$ pada belokan yang sama?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran tunak (atau sesaat pada garis arus instan) tanpa torsi heliks 3D [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju penurunan persamaan Bernoulli dan variasi tekanan normal pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengira partikel yang bergerak dengan kelajuan konstan di lintasan melengkung tidak mengalami percepatan.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus percepatan pada nosel dan diffuser</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik percepatan positif (nosel) dan perlambatan (diffuser) pada sistem saluran industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung profil kecepatan linier serta percepatan konvektif rata-rata di sepanjang nosel dan diffuser.</p>
  <h4>Poin bahasan</h4><p>Model kecepatan aksial 1D pada saluran berpenampang lingkaran menyempit/melebar secara linier; perbedaan risiko aliran balik dan separasi saat fluida diperlambat ($a_s &lt; 0$) di dalam diffuser [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter masuk $D_1$, keluar $D_2$, panjang $L$, diameter lokal $D(x) = D_1 + (D_2 - D_1)x/L$, kecepatan $V(x) = Q / (\pi D(x)^2/4)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) tulis fungsi diameter $D(x)$; (2) substitusi ke kontinuitas $V(x) = V_1(D_1/D(x))^2$; (3) turunkan $V'(x)$ dan hitung $a_x = V(x)V'(x)$ untuk memperoleh profil percepatan aksial [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V(x)$ meningkat linier dari $1{,}5\text{ m/s}$ ke $6{,}0\text{ m/s}$ sepanjang $L = 0{,}50\text{ m}$, maka $\mathrm{d}V/\mathrm{d}x = 9{,}0\text{ s}^{-1}$. Di ujung masuk $a_x = 1{,}5 \times 9 = 13{,}5\text{ m/s}^2$, sedangkan di ujung keluar $a_x = 6{,}0 \times 9 = 54{,}0\text{ m/s}^2$. Latihan: hitung $a_x$ di tengah saluran ($V = 3{,}75\text{ m/s}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan 1D ini mengabaikan profil kecepatan non-seragam akibat lapisan batas dinding [S4].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 2B, Bab 3B, dan menjadi pengantar praktis untuk Bab 10 (kontinuitas pipa).</p>
  <h4>Kesalahan umum</h4><p>Menghitung percepatan rata-rata dengan mengira $a_x$ konstan ketika kecepatan naik linier terhadap posisi $x$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Visualisasi Aliran: Garis Arus, Lintasan, dan Garis Asap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan empat kurva visualisasi utama beserta kondisi matematis dan eksperimennya.</p>
  <details>
  <summary><h3>A. Garis arus (streamline) dan persamaan diferensialnya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kurva yang selalu menyinggung vektor kecepatan lokal pada satu saat tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menyelesaikan persamaan diferensial garis arus untuk medan aliran 2D.</p>
  <h4>Poin bahasan</h4><p>Pengertian garis arus instan; kemiringan kurva $\mathrm{d}y/\mathrm{d}x = v/u$; konstanta integrasi yang memberi label setiap garis arus; sifat bahwa dua garis arus berbeda tidak pernah berpotongan kecuali di titik stagnasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}x}{u} = \frac{\mathrm{d}y}{v} = \frac{\mathrm{d}z}{w}$ pada waktu $t = t_0$ tetap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bekukan $t = t_0$ jika aliran tak tunak; (2) tulis $\mathrm{d}y/\mathrm{d}x = v/u$; (3) pisahkan variabel dan integrasikan; (4) terapkan titik awal $(x_1, y_1)$ untuk memperoleh konstanta kurva [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk medan $u = 2x$, $v = -2y$, diperoleh $\mathrm{d}y/\mathrm{d}x = -y/x$, sehingga $\ln|y| + \ln|x| = C$ atau $xy = C$. Garis arus yang melewati titik $(1, 2)\text{ m}$ adalah hiperbola $xy = 2\text{ m}^2$. Latihan: tentukan persamaan garis arus untuk $u = 3y$, $v = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup visualisasi numerik berbasis integrasi Runge-Kutta (dijelaskan singkat pada Bab 19) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi konsep tabung arus (Bab 4E) dan fungsi arus (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan garis arus pada aliran tak tunak dengan membiarkan variabel $t$ berubah-ubah.</p>
  </details>
  <details>
  <summary><h3>B. Garis lintasan (pathline) partikel individu</h3></summary>
  <p><strong>Catatan:</strong> Melacak jejak aktual yang ditempuh satu partikel fluida dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan definisi lintasan dari garis arus dan menghitung posisi partikel pada berbagai saat.</p>
  <h4>Poin bahasan</h4><p>Deskripsi fotografi eksposur panjang terhadap partikel pelacak berpendar; persamaan diferensial posisi partikel terhadap waktu $t$; ketidaksamaan garis lintasan dan garis arus pada aliran tak tunak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}x_p}{\mathrm{d}t} = u(x_p, y_p, z_p, t)$, $\frac{\mathrm{d}y_p}{\mathrm{d}t} = v(x_p, y_p, z_p, t)$ dengan syarat awal $(x_0, y_0, z_0)$ pada $t = t_0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komputasi: (1) selesaikan persamaan diferensial kecepatan sebagai fungsi waktu $t$; (2) substitusikan posisi awal $(x_0, y_0)$ saat $t_0$; (3) eliminasi parameter $t$ jika ingin menggambar bentuk geometris lintasan di bidang $x$–$y$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $u = 1\text{ m/s}$ dan $v = 2t\text{ m/s}$, partikel yang dilepas dari $(0, 0)$ pada $t = 0\text{ s}$ menempuh $x_p = t$ dan $y_p = t^2$, sehingga lintasannya parabola $y = x^2$. Latihan: hitung posisi partikel pada $t = 2{,}0\text{ s}$ dan bandingkan kemiringannya dengan garis arus di titik tersebut pada $t = 2{,}0\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada partikel ideal bermassa jenis sama dengan fluida tanpa efek inersia slip [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1B (Lagrangian) dan akan dibandingkan terhadap garis asap di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan persamaan lintasan dengan garis arus ketika medan kecepatan bergantung pada waktu.</p>
  </details>
  <details>
  <summary><h3>C. Garis asap (streakline) dari titik injeksi tetap</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan lokasi seluruh partikel yang pernah melewati satu titik injeksi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara pembentukan garis asap di laboratorium dan menurunkannya secara matematis untuk aliran tak tunak.</p>
  <h4>Poin bahasan</h4><p>Analogi asap cerobong atau injeksi pewarna pada tangki uji; perbedaan antara parameter waktu pelepasan $\tau$ dan waktu pengamatan $t$; bentuk zig-zag asap pada angin berosilasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu injeksi $\tau$ ($t_0 \le \tau \le t$), lokasi titik injeksi $(x_i, y_i)$, posisi partikel pada saat $t$: $\mathbf{r}(t; \mathbf{r}_i, \tau)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur matematis: (1) selesaikan lintasan partikel dengan syarat awal $\mathbf{r}(\tau) = \mathbf{r}_i$; (2) tahan waktu pengamatan $t$ konstan; (3) eliminasi parameter waktu injeksi $\tau$ untuk mendapatkan persamaan kurva garis asap pada saat $t$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada medan $u = 1\text{ m/s}$ dan $v = 2t\text{ m/s}$ dengan titik injeksi $(0, 0)$, partikel yang dilepas saat $\tau$ berada di $x = t - \tau$ dan $y = t^2 - \tau^2$ pada saat $t$. Pada $t = 2\text{ s}$ dan $\tau = 1\text{ s}$, posisi partikel adalah $(1, 3)\text{ m}$. Latihan: tentukan posisi untuk $\tau = 0\text{ s}$ dan $\tau = 2\text{ s}$ pada $t = 2\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan difusi molekuler dan turbulen pewarna/asap yang melebar seiring waktu [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan kurva bersama Bab 4A dan 4B, lalu dirangkum pada Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menahan $\tau$ konstan dan memvariasikan $t$, padahal itu menghasilkan garis lintasan bukan garis asap.</p>
  </details>
  <details>
  <summary><h3>D. Garis waktu (timeline) dan kondisi kesetaraan kurva</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kurva garis waktu serta menyimpulkan kondisi saat ketiga kurva utama berimpit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan garis waktu untuk melihat profil kecepatan dan membuktikan bahwa garis arus, lintasan, dan asap identik pada aliran tunak.</p>
  <h4>Poin bahasan</h4><p>Pembentukan garis waktu dengan gelembung hidrogen dari kawat elektrolisis dalam saluran air; pengamatan langsung profil parabolik laminar versus datar turbulen; pembuktian konseptual kesetaraan pada aliran tunak [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pembentukan garis $t_0$, koordinat awal sepanjang kawat $y_0$, posisi saat pengamatan $x(y_0, t)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) periksa ketergantungan waktu medan kecepatan; (2) jika $\partial \mathbf{V}/\partial t = \mathbf{0}$, tetapkan garis arus = lintasan = garis asap; (3) jika tak tunak, gambar keempat kurva secara terpisah untuk menghindari salah tafsir visual [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada profil laminar $u(y) = u_{\max}(1 - y^2/h^2)$ dengan $u_{\max} = 0{,}20\text{ m/s}$ dan $h = 0{,}05\text{ m}$, garis waktu vertikal yang dilepas di $x = 0$ melengkung menjadi parabola dengan puncak di $x = 0{,}20\text{ m}$ setelah $t = 1{,}0\text{ s}$, sementara di dinding tetap $x = 0$. Latihan: jelaskan mengapa kawat elektrolisis tidak membentuk garis arus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter arus listrik atau ukuran gelembung hidrogen pada alat uji [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan visualisasi sebelum membahas tabung arus dan metode eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Mengira foto asap yang berbelok pada terowongan angin selalu identik dengan garis arus saat model bergetar.</p>
  </details>
  <details>
  <summary><h3>E. Tabung arus (streamtube) dan sifat kedap dinding</h3></summary>
  <p><strong>Catatan:</strong> Membentuk permukaan tertutup dari sekumpulan garis arus untuk analisis konservasi massa awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun konsep tabung arus dan menjelaskan alasan fluida tidak menembus dinding sampingnya.</p>
  <h4>Poin bahasan</h4><p>Definisi tabung arus sebagai bundel garis arus yang mengelilingi luasan penampang kecil $\mathrm{d}A$; analogi pipa tak kasatmata; ketiadaan fluks massa melintasi selubung samping karena kecepatan selalu sejajar dinding [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Luas penampang tabung arus $A_1, A_2$ ($\text{m}^2$), vektor normal permukaan samping $\mathbf{n}$ dengan syarat $\mathbf{V} \cdot \mathbf{n} = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) pilih kurva tertutup kecil di penampang 1; (2) telusuri semua garis arus dari kurva tersebut hingga penampang 2; (3) terapkan neraca massa hanya pada kedua ujung karena selubung samping bersifat kedap aliran [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran inkompresibel tunak melalui tabung arus, penyempitan luas penampang menjadi seperempatnya ($A_2 = A_1/4$) otomatis melipatgandakan kecepatan rata-rata menjadi empat kali lipat ($V_2 = 4V_1$). Latihan: gambarkan bagaimana kerapatan garis arus berubah pada wilayah berkecepatan tinggi di atas sayap.</p>
  <h4>Batas Cakupan</h4><p>Dinding tabung arus bersifat kinematik (bukan batas padat); fluida tetap dapat bertukar panas atau tegangan geser melintasi permukaan tersebut [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar intuitif penurunan debit aliran pada Bab 8 dan teorema transpor Reynolds pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis arus boleh menyilang masuk atau keluar melalui dinding samping tabung arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Translasi, Rotasi, dan Deformasi Elemen Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan empat modus gerak dasar yang dapat dialami elemen fluida saat bergerak dalam medan aliran.</p>
  <details>
  <summary><h3>A. Empat modus gerak fundamental elemen fluida</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan gerak umum elemen persegi fluida menjadi translasi, rotasi, regangan linier, dan regangan geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi masing-masing modus gerak dari perubahan posisi, orientasi, panjang sisi, dan sudut elemen fluida.</p>
  <h4>Poin bahasan</h4><p>Definisi translasi murni (perpindahan pusat massa tanpa ubah bentuk/sudut), rotasi murni (putaran sumbu kaku), dilatasi/regangan linier (pemanjangan/pemendekan sisi), dan deformasi geser (perubahan sudut siku) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi awal elemen $\Delta x, \Delta y$, selang waktu $\Delta t$, perpindahan $(\Delta u, \Delta v)\Delta t$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tinjau sudut kanan bawah elemen di $(x, y)$; (2) amati perpindahan ketiga titik sudut lainnya dalam waktu $\Delta t$; (3) pisahkan komponen translasi, perpanjangan sisi, dan perubahan sudut diagonal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen persegi yang mengalir pada aliran seragam pipa ideal hanya mengalami translasi murni; pada aliran Couette antara pelat datar diam dan bergerak, elemen mengalami translasi sekaligus rotasi dan deformasi geser. Latihan: identifikasi modus gerak pada fluida di dalam silinder yang berputar sebagai benda tegar.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kinematika deformasi kecil dalam batas $\Delta t \to 0$; teori tegangan viskos Stokes dibahas di buku dinamika fluida [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka payung untuk penurunan kuantitatif di Bab 5B sampai 5E serta vortisitas di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan deformasi geser dengan rotasi benda tegar sehingga mengira keduanya saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>B. Laju regangan linier dan divergensi kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perubahan ukuran sisi elemen dengan laju ekspansi atau kompresi volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju regangan linier dan divergensi medan kecepatan untuk menguji inkompresibilitas aliran.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\varepsilon_{xx} = \partial u/\partial x$, $\varepsilon_{yy} = \partial v/\partial y$, $\varepsilon_{zz} = \partial w/\partial z$; makna fisik divergensi $\nabla \cdot \mathbf{V}$ sebagai laju perubahan volume per satuan volume [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{\varepsilon}_{xx} = \frac{\partial u}{\partial x}$, laju dilatasi volumetrik $\frac{1}{\mathcal{V}}\frac{\mathrm{D}\mathcal{V}}{\mathrm{D}t} = \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial w}{\partial z} = \nabla \cdot \mathbf{V}$ ($\text{s}^{-1}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji inkompresibilitas: (1) hitung turunan parsial $u_x, v_y, w_z$; (2) jumlahkan ketiganya; (3) aliran bersifat inkompresibel jika dan hanya jika $\nabla \cdot \mathbf{V} = 0$ di seluruh domain [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Medan 2D $u = 2x$, $v = -2y$ memiliki $\partial u/\partial x = 2\text{ s}^{-1}$ (memanjang di $x$) dan $\partial v/\partial y = -2\text{ s}^{-1}$ (memendek di $y$), sehingga $\nabla \cdot \mathbf{V} = 0$ (volume konstan, inkompresibel). Latihan: uji apakah $u = x^2 + y$, $v = -2xy$ inkompresibel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup hubungan perubahan volume dengan modulus bulk elastisitas cairan [S1].</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke bentuk diferensial konservasi massa pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran kompresibel hanya karena salah satu suku $\partial u/\partial x \neq 0$, tanpa menjumlahkan sumbu lainnya.</p>
  </details>
  <details>
  <summary><h3>C. Laju rotasi sudut elemen fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan sudut rata-rata dari dua sisi elemen yang awalnya saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan komponen vektor kecepatan sudut $\boldsymbol{\omega}$ dan membedakan aliran rotasional dari tak rotasional.</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan sudut sisi horizontal $\dot{\alpha} = \partial v/\partial x$ dan sisi vertikal $\dot{\beta} = -\partial u/\partial y$; kecepatan sudut rata-rata terhadap sumbu $z$ berlawanan arah jarum jam sebagai konvensi positif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_z = \frac{1}{2}\left(\frac{\partial v}{\partial x} - \frac{\partial u}{\partial y}\right)$, dengan satuan $\text{rad/s}$ atau $\text{s}^{-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\partial v/\partial x$ dan $\partial u/\partial y$; (2) kurangkan sesuai urutan kanan-tangan; (3) bagi dua untuk memperoleh $\omega_z$ (tanda positif berarti berlawanan jarum jam) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran Couette dengan pelat atas bergerak $U = 2{,}0\text{ m/s}$ pada celah $h = 0{,}005\text{ m}$, $u = (U/h)y = 400y$ dan $v = 0$, sehingga $\omega_z = \frac{1}{2}(0 - 400) = -200\text{ rad/s}$ (searah jarum jam). Latihan: hitung $\omega_z$ pada medan stagnasi $u = 2x$, $v = -2y$.</p>
  <h4>Batas Cakupan</h4><p>Hanya merinci rotasi bidang 2D terhadap sumbu $z$; bentuk vektor 3D lengkap dibahas di Bab 6A [S2].</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan definisi vortisitas $\boldsymbol{\zeta} = 2\boldsymbol{\omega}$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis lintasan melengkung otomatis berarti elemen fluida berotasi (lihat kontras pusaran bebas Bab 6D).</p>
  </details>
  <details>
  <summary><h3>D. Laju regangan geser (angular deformation rate)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur laju perubahan sudut siku elemen fluida akibat perbedaan gradien kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komponen laju regangan geser $\varepsilon_{xy}$ dan menginterpretasikan perannya terhadap deformasi bentuk.</p>
  <h4>Poin bahasan</h4><p>Definisi laju penurunan sudut siku antara sisi $x$ dan $y$; hubungan dengan tegangan geser Newtonian $\tau_{xy} = 2\mu \varepsilon_{xy}$; perbandingan antara rotasi benda tegar (geser nol) dan aliran Couette (geser maksimum) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{\gamma}_{xy} = \frac{\partial v}{\partial x} + \frac{\partial u}{\partial y}$ dan $\dot{\varepsilon}_{xy} = \frac{1}{2}\dot{\gamma}_{xy} = \frac{1}{2}\left(\frac{\partial v}{\partial x} + \frac{\partial u}{\partial y}\right)$ ($\text{s}^{-1}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan apakah yang diminta laju geser teknik $\dot{\gamma}_{xy}$ atau komponen tensor $\dot{\varepsilon}_{xy}$; (2) hitung $\partial v/\partial x + \partial u/\partial y$; (3) perhatikan faktor setengah untuk tensor [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran Couette $U = 2{,}0\text{ m/s}$ dan celah $h = 0{,}005\text{ m}$ ($\mathrm{d}u/\mathrm{d}y = 400{,}0\text{ s}^{-1}$), diperoleh laju geser $\dot{\gamma}_{xy} = 400{,}0\text{ s}^{-1}$ dan komponen tensor $\dot{\varepsilon}_{xy} = 200{,}0\text{ s}^{-1}$. Latihan: hitung $\dot{\varepsilon}_{xy}$ untuk medan $u = 3y^2$, $v = 2x$ di titik $(1, 1)\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hukum konstitutif tensor tegangan viskos 3D atau fluida non-Newtonian [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5C sehingga pemisahan rotasi vs deformasi geser tuntas sebelum masuk ke tensor laju regangan di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda minus (rotasi) dan tanda plus (regangan geser) dalam menghitung $\omega_z$ dan $\dot{\varepsilon}_{xy}$.</p>
  </details>
  <details>
  <summary><h3>E. Matriks tensor laju regangan dan sifat simetrinya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh komponen deformasi linier dan geser dalam satu representasi tensor 3×3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks tensor laju regangan $\dot{\mathbf{E}}$ dari medan kecepatan 3D dan mengenali elemen simetrinya.</p>
  <h4>Poin bahasan</h4><p>Struktur tensor simetris (elemen diagonal = laju regangan linier; elemen luar diagonal = laju regangan geser); dekomposisi gradien kecepatan $\nabla \mathbf{V}$ menjadi bagian simetris (deformasi) dan antisimetris (rotasi) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{\varepsilon}_{ij} = \frac{1}{2}\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right)$, dengan indeks $i,j \in \{x, y, z\}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung seluruh 9 turunan parsial $u_i/x_j$; (2) ambil bagian simetris untuk $\dot{\varepsilon}_{ij}$; (3) verifikasi bahwa jejak (<em>trace</em>) matriks sama dengan divergensi $\nabla \cdot \mathbf{V}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran 2D Couette $u = 400y$, $v = 0$, $w = 0$, matriks tensor $2\times 2$ adalah $\begin{bmatrix} 0 & 200 \\ 200 & 0 \end{bmatrix}\text{ s}^{-1}$ dengan jejak $0$ (inkompresibel). Latihan: susun matriks tensor $2\times 2$ untuk $u = 2x$, $v = -2y$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada aljabar tensor Kartesius tingkat sarjana tanpa notasi kovarian umum [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fondasi kinematik sebelum masuk ke vortisitas dan sirkulasi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $\dot{\gamma}_{xy}$ (tanpa dibagi 2) ke elemen luar diagonal tensor simetris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Vortisitas, Sirkulasi, dan Aliran Tak Rotasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran rotasi lokal (vortisitas) dan global (sirkulasi) beserta dua jenis pusaran klasik.</p>
  <details>
  <summary><h3>A. Definisi vektor vortisitas sebagai curl kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan sudut lokal elemen dengan operator diferensial vektor curl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketiga komponen vektor vortisitas $\boldsymbol{\zeta}$ pada medan aliran 3D dalam koordinat Kartesius.</p>
  <h4>Poin bahasan</h4><p>Definisi vortisitas $\boldsymbol{\zeta} = \nabla \times \mathbf{V} = 2\boldsymbol{\omega}$; arti fisis besarnya sama dengan dua kali kecepatan sudut partikel fluida; signifikansi lapisan batas sebagai sumber vortisitas utama [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\boldsymbol{\zeta} = \left(\frac{\partial w}{\partial y} - \frac{\partial v}{\partial z}\right)\mathbf{i} + \left(\frac{\partial u}{\partial z} - \frac{\partial w}{\partial x}\right)\mathbf{j} + \left(\frac{\partial v}{\partial x} - \frac{\partial u}{\partial y}\right)\mathbf{k}$ ($\text{s}^{-1}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) susun determinan $3\times 3$ baris $(\mathbf{i}, \mathbf{j}, \mathbf{k})$, operator $(\partial_x, \partial_y, \partial_z)$, dan $(u, v, w)$; (2) ekspansi untuk masing-masing komponen; (3) perhatikan tanda negatif pada komponen $\mathbf{j}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran berotasi benda tegar dengan $u = -\omega y$, $v = \omega x$ dan $\omega = 5\text{ rad/s}$, diperoleh $\zeta_z = \omega - (-\omega) = 2\omega = 10{,}0\text{ s}^{-1}$. Latihan: hitung $\boldsymbol{\zeta}$ untuk medan $u = 2y$, $v = -2x$, $w = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan transpor vortisitas Helmholtz atau peregangan pusaran turbulen [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi sirkulasi (Bab 6B) dan definisi aliran potensial tak rotasional (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor dua saat mengonversi antara vortisitas $\zeta$ dan kecepatan sudut $\omega$.</p>
  </details>
  <details>
  <summary><h3>B. Konsep sirkulasi dan teorema Stokes</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecenderungan rotasi makroskopis di sepanjang suatu kurva tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sirkulasi $\Gamma$ baik melalui integral garis kecepatan maupun integral permukaan vortisitas.</p>
  <h4>Poin bahasan</h4><p>Definisi integral garis tertutup berlawanan arah jarum jam; hubungan Stokes $\Gamma = \iint_A \boldsymbol{\zeta} \cdot \mathbf{n}\,\mathrm{d}A$; kegunaan sirkulasi dalam teori gaya angkat Kutta-Joukowski pada sayap pesawat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Gamma = \oint_C \mathbf{V} \cdot \mathrm{d}\mathbf{s}$ ($\text{m}^2/\text{s}$), dengan orientasi lintasan $C$ mengikuti kaidah tangan kanan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih kurva tertutup $C$ berlawanan arah jarum jam; (2) bila medan sederhana dan mulus, gunakan teorema Stokes dengan mengintegralkan $\zeta_z$ pada luasan $A$ di dalam $C$; (3) bila terdapat singularitas di dalam $C$ (seperti pusaran bebas), hitung integral garis langsung [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lingkaran berjari-jari $r = 0{,}5\text{ m}$ dalam rotasi benda tegar ($\zeta_z = 10{,}0\text{ s}^{-1}$), teorema Stokes memberi $\Gamma = \zeta_z (\pi r^2) = 10{,}0 \times \pi (0{,}25) = 7{,}854\text{ m}^2/\text{s}$. Latihan: buktikan nilai $\Gamma$ yang sama dengan integral garis $v_\theta \cdot 2\pi r$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya angkat aerodinamika $L' = \rho U \Gamma$ secara penuh [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6A ke pembedaan pusaran paksa dan pusaran bebas di Bab 6C dan 6D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teorema Stokes secara langsung pada lintasan yang melingkupi titik singular ($r = 0$) pusaran bebas.</p>
  </details>
  <details>
  <summary><h3>C. Pusaran paksa (rotasi benda tegar)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi kecepatan dan vortisitas seragam akibat fluida yang diputar bersama wadahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sifat kinematika pusaran paksa dan menjelaskan mengapa aliran ini bersifat rotasional.</p>
  <h4>Poin bahasan</h4><p>Ciri kecepatan tangensial $v_\theta = \omega r$ yang naik linier terhadap jari-jari; kesamaan dengan profil air di dalam ember berputar setelah kondisi tunak; vortisitas konstan $2\omega$ di seluruh medan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$v_r = 0$, $v_\theta = \omega r$, $\zeta_z = \frac{1}{r}\frac{\partial(r v_\theta)}{\partial r} = 2\omega$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) identifikasi kecepatan sudut wadah $\omega$ ($\text{rad/s}$); (2) hitung $v_\theta(r) = \omega r$; (3) konfirmasi rotasionalitas melalui $\zeta_z = 2\omega \neq 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air dalam tangki silinder berputar $\omega = 5\text{ rad/s}$ memiliki kecepatan tangensial $v_\theta = 2{,}5\text{ m/s}$ pada $r = 0{,}5\text{ m}$ dan vortisitas seragam $\zeta_z = 10{,}0\text{ s}^{-1}$. Latihan: hitung sirkulasi di sepanjang lingkaran berjari-jari $r = 0{,}2\text{ m}$ dan $r = 0{,}4\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung bentuk parabola permukaan bebas akibat keseimbangan tekanan hidrostatik (telah dibahas di Buku 02) [S1].</p>
  <h4>Keterkaitan</h4><p>Dipertentangkan langsung dengan sifat pusaran bebas pada Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengira pusaran paksa memiliki tekanan tertinggi di pusat putaran.</p>
  </details>
  <details>
  <summary><h3>D. Pusaran bebas (free/irrotational vortex)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pusaran tak rotasional yang mempertahankan sirkulasi konstan di luar inti pusaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi kecepatan pusaran bebas dan membuktikan sifat tak rotasionalnya untuk $r &gt; 0$.</p>
  <h4>Poin bahasan</h4><p>Distribusi $v_\theta = K/r = \Gamma/(2\pi r)$; contoh pusaran lubang pembuangan bak air di luar inti dan angin tornado di luar dinding mata; paradoks partikel yang mengorbit melingkar tanpa berputar pada porosnya sendiri [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$v_r = 0$, $v_\theta = \frac{\Gamma}{2\pi r}$ ($r &gt; 0$), $\zeta_z = 0$ untuk seluruh $r &gt; 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tentukan kekuatan sirkulasi $\Gamma$; (2) hitung $v_\theta = \Gamma/(2\pi r)$ pada jari-jari yang ditinjau; (3) perhatikan bahwa model ini gagal di $r \to 0$ sehingga fluida nyata selalu membentuk inti viskos (Rankine vortex) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pusaran bebas dengan $\Gamma = 6{,}2832\text{ m}^2/\text{s}$ ($2\pi\text{ m}^2/\text{s}$) memberikan $v_\theta = 1/r$; pada $r = 0{,}5\text{ m}$, kecepatannya adalah $v_\theta = 2{,}00\text{ m/s}$, sedangkan pada $r = 1{,}0\text{ m}$ turun menjadi $1{,}00\text{ m/s}$. Latihan: hitung $v_\theta$ pada $r = 0{,}25\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kestabilan inti pusaran turbulen atau model Burgers-Rankine kompleks [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu aliran dasar terpenting dalam superposisi aliran potensial pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran berputar di lubang wastafel pasti memiliki vortisitas tinggi di seluruh area air.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria aliran tak rotasional dan kaitannya dengan viskositas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi fisis yang memungkinkan model aliran tak rotasional diterapkan secara valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah suatu aliran nyata dapat dimodelkan sebagai tak rotasional di luar lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi $\nabla \times \mathbf{V} = \mathbf{0}$; alasan fluida ideal yang dimulai dari diam tetap tak rotasional (teorema Kelvin); peran lapisan batas tipis tempat gesekan viskos membangkitkan vortisitas [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tak rotasional: $\boldsymbol{\zeta} = \nabla \times \mathbf{V} = \mathbf{0}$ sehingga $\mathbf{V} = \nabla \phi$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penilaian: (1) periksa apakah fluida berasal dari reservoir diam seragam; (2) periksa bilangan Reynolds agar ketebalan lapisan batas tipis; (3) terapkan model tak rotasional hanya di luar lapisan batas dan daerah jejak (<em>wake</em>) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran udara seragam ($Re &gt; 10^6$) di luar lapisan batas setebal beberapa milimeter di atas permukaan atas sayap pesawat komersial dapat dimodelkan tak rotasional dengan galat kecil. Latihan: jelaskan mengapa daerah jejak turbulen di belakang silinder tidak lagi tak rotasional.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup alasan kinematik dan kriteria pemakaian; pembuktian penuh teorema Kelvin ada di buku dinamika fluida [S3].</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi teori fungsi potensial kecepatan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan asumsi aliran tak rotasional di dalam celah sempit pipa laminar atau bantalan pelumas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pendekatan Sistem versus Volume Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi metodologis untuk menerapkan hukum kekekalan mekanika fluida.</p>
  <details>
  <summary><h3>A. Definisi sistem (massa kendali) dan sifat ekstensif</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi kumpulan materi tetap beserta sifat fisik total dan spesifiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan sistem fluida dan membedakan sifat ekstensif dari sifat intensif yang bersesuaian.</p>
  <h4>Poin bahasan</h4><p>Konsep sistem tertutup yang batasnya dapat berubah bentuk mengikuti gerak massa; hubungan sifat ekstensif $B$ terhadap sifat intensif $b = B/m$; contoh massa, momentum, dan energi kinetik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_{\text{sys}} = \int_{\mathcal{V}_{\text{sys}}} \rho b\,\mathrm{d}\mathcal{V}$ dengan $b = B/m$ ($\text{satuan } B/\text{kg}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) tetapkan hukum fisika yang ditinjau (misal massa: $B = m$, $b = 1$); (2) nyatakan kerapatan sifat ekstensif per satuan volume sebagai $\rho b$; (3) integrasikan di atas volume sistem [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air ($\rho = 1000\text{ kg/m}^3$) dengan volume $\mathcal{V} = 0{,}5\text{ m}^3$ dan kecepatan $V = 2{,}0\text{ m/s}$, sifat ekstensif energi kinetiknya adalah $KE = 1000\text{ J}$ dengan sifat intensif $b = V^2/2 = 2{,}0\text{ J/kg}$. Latihan: tentukan $B$ dan $b$ untuk hukum kekekalan massa dan momentum linier.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau sifat mekanis dasar; sifat termodinamika entropi dibahas di buku termodinamika [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi penurunan teorema transpor Reynolds di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyebut volume tetap sebagai sifat intensif atau lupa mengalikan $b$ dengan $\rho$ saat mengintegralkan terhadap volume.</p>
  </details>
  <details>
  <summary><h3>B. Definisi volume kendali (control volume) dan permukaan kendali</h3></summary>
  <p><strong>Catatan:</strong> Memilih wilayah ruang terbuka tempat fluida dapat mengalir masuk dan keluar melintasi batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan batas volume kendali yang tepat pada perangkat aliran industri untuk menyederhanakan perhitungan.</p>
  <h4>Poin bahasan</h4><p>Pengertian CV dan permukaan kendali (CS); tiga jenis CV: tetap (<em>fixed</em>), bergerak dengan kecepatan konstan (<em>moving</em>), dan berubah bentuk (<em>deforming</em>); pemilihan CS tegak lurus arah aliran [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume kendali $\mathcal{V}_{\text{CV}}$ ($\text{m}^3$), elemen luas permukaan kendali $\mathrm{d}A$ ($\text{m}^2$), vektor satuan normal keluar $\mathbf{n}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan CV: (1) identifikasi variabel yang ingin dicari dan besaran yang diketahui; (2) tempatkan potongan CS tegak lurus penampang masuk/keluar yang diketahui; (3) tandai seluruh arah normal luar $\mathbf{n}$ pada setiap lubang CS [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menganalisis percabangan pipa T, pilihan CV terbaik memotong tepat pada tiga penampang lurus (pipa 1, 2, dan 3) dan membungkus dinding dalam pipa sehingga profil kecepatan di CS masuk/keluar mudah diketahui. Latihan: gambar pilihan CV tetap untuk pompa sentrifugal dan CV berubah bentuk untuk ban yang sedang diisi udara.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan CV untuk menghitung gaya tumpuan baut dibahas pada buku momentum, bukan di sini [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar geometri yang diperlukan oleh Bab 8 (debit/fluks) dan Bab 9 (RTT).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan permukaan kendali miring atau tepat di tengah daerah pusaran turbulen sehingga sulit menentukan $\mathbf{V} \cdot \mathbf{n}$.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan jenis CV: tetap, bergerak, dan berubah bentuk</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga konfigurasi volume kendali beserta kecepatan relatif fluida pada batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu persoalan memerlukan CV tetap, bergerak, atau berubah bentuk serta menghitung kecepatan relatif $\mathbf{V}_r$.</p>
  <h4>Poin bahasan</h4><p>Contoh CV tetap (diffuser, percabangan pipa), CV bergerak translasi (pesawat atau perahu), dan CV berubah bentuk (silinder piston, balon, atau permukaan air naik dalam tangki) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan relatif $\mathbf{V}_r = \mathbf{V} - \mathbf{V}_{\text{CS}}$ ($\text{m/s}$), dengan $\mathbf{V}_{\text{CS}}$ adalah kecepatan lokal permukaan kendali [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan pengamat stasioner; (2) identifikasi apakah batas CS diam ($\mathbf{V}_{\text{CS}} = \mathbf{0}$), bergerak bersama benda ($\mathbf{V}_{\text{CS}} = \mathbf{V}_{\text{benda}}$), atau menyusut/mengembang; (3) hitung $\mathbf{V}_r$ pada setiap batas terbuka [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air disemprotkan ke belakang dengan $V = -2{,}0\text{ m/s}$ dari nosel kereta yang bergerak maju $V_{\text{CS}} = +5{,}0\text{ m/s}$, sehingga kecepatan relatif fluida terhadap CS adalah $V_r = -2{,}0 - 5{,}0 = -7{,}0\text{ m/s}$. Latihan: hitung $V_r$ untuk permukaan air yang naik $0{,}020\text{ m/s}$ pada tangki pengisian.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup CV berotasi non-inersia pada sudu turbomesin (dibahas pada buku mesin fluida) [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan kecepatan relatif pada teorema transpor Reynolds di Bab 9C dan pengisian tangki di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan absolut $\mathbf{V}$ pada suku fluks untuk CV yang sedang bergerak atau membesar.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi tanda fluks pada permukaan kendali</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan tanda hasil kali titik antara vektor kecepatan relatif dan normal keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tanda positif (keluar), negatif (masuk), atau nol (kedap) untuk setiap segmen permukaan kendali.</p>
  <h4>Poin bahasan</h4><p>Arti geometris $\mathbf{V}_r \cdot \mathbf{n} = |\mathbf{V}_r| \cos\theta$; kasus aliran masuk ($\theta = 180^\circ$, negatif), aliran keluar ($\theta = 0^\circ$, positif), dan dinding kedap ($\theta = 90^\circ$, nol) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks volume elemen $\mathrm{d}Q = (\mathbf{V}_r \cdot \mathbf{n})\,\mathrm{d}A$ ($\text{m}^3/\text{s}$), fluks massa elemen $\mathrm{d}\dot{m} = \rho(\mathbf{V}_r \cdot \mathbf{n})\,\mathrm{d}A$ ($\text{kg/s}$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan semua vektor $\mathbf{n}$ mengarah <em>keluar</em> dari CV; (2) periksa arah $\mathbf{V}_r$ di tiap lubang; (3) beri tanda negatif untuk semua aliran masuk dan positif untuk semua aliran keluar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran dengan kecepatan $V_1 = 1{,}5\text{ m/s}$ masuk tegak lurus penampang $A_1 = 0{,}031416\text{ m}^2$, hasil $\mathbf{V} \cdot \mathbf{n} A_1 = -0{,}047124\text{ m}^3/\text{s}$ (negatif = masuk). Latihan: tentukan tanda fluks pada dinding miring bersudut $60^\circ$ antara $\mathbf{V}$ dan $\mathbf{n}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup aspek tanda vektor permukaan tanpa memasukkan perhitungan profil kecepatan melengkung (Bab 8B) [S3].</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda saat menyusun neraca massa integral pada Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggambar vektor normal $\mathbf{n}$ mengarah ke dalam pada sisi masuk dan ke luar pada sisi keluar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kesepadanan bahasa sistem dan volume kendali</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta transisi dari hukum kekekalan Lagrangian ke bentuk Eulerian terpakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tabel konversi besaran dasar (massa, momentum, energi) untuk keperluan integrasi teorema transpor Reynolds.</p>
  <h4>Poin bahasan</h4><p>Pemetaan $B = m \Rightarrow b = 1$ (konservasi massa); pratinjau peran $B = m\mathbf{V} \Rightarrow b = \mathbf{V}$ (momentum) dan $B = E \Rightarrow b = e$ (energi) sebagai konteks lintas buku [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $(B, b)$: $(m, 1)$ untuk massa; $(m\mathbf{V}, \mathbf{V})$ untuk momentum; $(E, e)$ untuk energi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan: (1) pilih hukum kekekalan yang relevan; (2) tulis laju perubahan terhadap waktu untuk sistem ($\mathrm{d}B_{\text{sys}}/\mathrm{d}t = 0$ untuk massa); (3) terapkan jembatan RTT di Bab 9 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konservasi massa tanpa reaksi nuklir, hukum sistem menyatakan $\mathrm{d}m_{\text{sys}}/\mathrm{d}t = 0$; substitusi $b = 1$ akan menghasilkan persamaan kontinuitas integral di Bab 10. Latihan: sebutkan persamaan sistem yang sesuai untuk hukum kedua Newton.</p>
  <h4>Batas Cakupan</h4><p>Fokus buku ini tetap terbatas pada pasangan $(m, 1)$; momentum dan energi hanya dirujuk sebagai konteks [S1].</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 7 dan menjadi jembatan langsung ke perhitungan debit di Bab 8 dan RTT di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan suku gaya eksternal ke dalam hukum kekekalan massa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Debit Volume, Laju Aliran Massa, dan Kecepatan Rata-rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi profil kecepatan pada suatu penampang untuk menentukan debit volume dan laju aliran massa.</p>
  <details>
  <summary><h3>A. Debit volume (volumetric flow rate) dan satuan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fluks volume fluida yang melintasi penampang saluran per satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit volume dari kecepatan seragam dan mengonversi antar-satuan teknik yang lazim.</p>
  <h4>Poin bahasan</h4><p>Definisi $Q = \int_A (\mathbf{V} \cdot \mathbf{n})\,\mathrm{d}A$; satuan SI ($\text{m}^3/\text{s}$) dan konversi praktis ($\text{L/s}$, $\text{L/min}$, $\text{m}^3/\text{jam}$, $\text{gpm}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = V_{\text{avg}} A$ ($\text{m}^3/\text{s}$), dengan $1\text{ m}^3/\text{s} = 1000\text{ L/s} = 3600\text{ m}^3/\text{jam}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ubah semua diameter/dimensi penampang ke meter; (2) hitung luas $A = \pi D^2/4$ untuk pipa bundar; (3) kalikan dengan kecepatan rata-rata tegak lurus $V_{\text{avg}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir dengan $V_1 = 1{,}5\text{ m/s}$ di dalam pipa $D_1 = 0{,}20\text{ m}$ ($A_1 = 0{,}031416\text{ m}^2$), menghasilkan $Q = 0{,}047124\text{ m}^3/\text{s} = 47{,}12\text{ L/s}$. Latihan: konversikan debit tersebut ke $\text{m}^3/\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas koreksi profil kecepatan tidak seragam (Bab 8B) maupun ketidakpastian alat ukur orifice/venturi (Buku 04) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran dasar pada seluruh perhitungan kontinuitas Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari sebagai diameter saat menghitung $A = \pi D^2/4$ atau lupa konversi faktor $1000$ antara $\text{m}^3$ dan liter.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi profil kecepatan tak seragam pada pipa</h3></summary>
  <p><strong>Catatan:</strong> Menentukan debit eksak dan kecepatan rata-rata ketika kecepatan bervariasi sepanjang jari-jari pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung integral debit untuk profil laminar parabolik maupun profil pangkat turbulen.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kondisi tanpa slip (<em>no-slip</em>) di dinding pipa; elemen cincin diferensial $\mathrm{d}A = 2\pi r\,\mathrm{d}r$; hubungan $V_{\text{avg}} = u_{\max}/2$ untuk profil laminar Poiseuille [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = \int_0^R u(r) (2\pi r)\,\mathrm{d}r$, $V_{\text{avg}} = \frac{Q}{\pi R^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: (1) nyatakan fungsi $u(r)$ terhadap jari-jari $r$; (2) kalikan dengan $2\pi r$; (3) integrasikan dari $r = 0$ sampai $r = R$; (4) bagi dengan $\pi R^2$ untuk menemukan $V_{\text{avg}}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil laminar $u(r) = u_{\max}(1 - r^2/R^2)$ dengan $R = 0{,}05\text{ m}$ dan $u_{\max} = 2{,}0\text{ m/s}$, diperoleh $V_{\text{avg}} = 1{,}00\text{ m/s}$ dan $Q = 0{,}007854\text{ m}^3/\text{s}$ ($7{,}854\text{ L/s}$). Latihan: hitung $V_{\text{avg}}/u_{\max}$ untuk profil linier kerucut $u(r) = u_{\max}(1 - r/R)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan profil laminar dari persamaan Navier-Stokes [S2].</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa profil kecepatan nyata tetap dapat diwakili $V_{\text{avg}}$ dalam kontinuitas 1D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan elemen luas $\mathrm{d}A = \mathrm{d}r$ tanpa faktor keliling $2\pi r$.</p>
  </details>
  <details>
  <summary><h3>C. Laju aliran massa (mass flow rate) dan variasi densitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung massa fluida yang melintasi penampang per satuan waktu untuk cairan maupun gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\dot{m}$ untuk aliran inkompresibel dan kompresibel dengan memanfaatkan persamaan gas ideal bila diperlukan.</p>
  <h4>Poin bahasan</h4><p>Definisi $\dot{m} = \int_A \rho (\mathbf{V} \cdot \mathbf{n})\,\mathrm{d}A$; penyederhanaan $\dot{m} = \rho V_{\text{avg}} A = \rho Q$ untuk densitas seragam pada penampang; peran $\rho = p/(RT)$ pada gas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m} = \rho Q = \rho V_{\text{avg}} A$ ($\text{kg/s}$), dengan $\rho$ ($\text{kg/m}^3$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan apakah fluida cair atau gas kompresibel; (2) untuk gas, hitung densitas lokal $\rho = p/(RT)$ memakai tekanan dan suhu mutlak; (3) kalikan $\rho$ dengan $A$ dan $V_{\text{avg}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara dengan $\rho_1 = 2{,}4\text{ kg/m}^3$ mengalir $V_1 = 50\text{ m/s}$ di pipa $D_1 = 0{,}15\text{ m}$ memiliki $\dot{m} = 2{,}1206\text{ kg/s}$. Latihan: hitung $\dot{m}$ jika suhu udara naik sehingga $\rho_1 = 1{,}8\text{ kg/m}^3$ pada $V_1$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup fluida homogen fase tunggal; aliran dua fasa cair-gas tidak dimasukkan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran kekekalan utama yang selalu konstan pada aliran tunak (Bab 10B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan ukur (<em>gauge</em>) bukan tekanan mutlak saat menghitung densitas gas ideal.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan rata-rata penampang pada saluran non-lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas penampang dan kecepatan rata-rata pada saluran persegi, segitiga, atau celah anular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kecepatan rata-rata serta debit pada berbagai geometri saluran non-lingkaran.</p>
  <h4>Poin bahasan</h4><p>Geometri saluran udara persegi panjang ($A = ab$), ruang anular antara dua pipa konsentris ($A = \pi(D_o^2 - D_i^2)/4$), dan saluran terbuka trapesium; pengantar konsep diameter hidrolik $D_h = 4A/P$ untuk konteks aliran [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{rect}} = ab$, $A_{\text{anular}} = \frac{\pi}{4}(D_o^2 - D_i^2)$, $D_h = \frac{4A}{P_w}$ ($\text{m}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung luas penampang basah aktual $A$; (2) gunakan $V_{\text{avg}} = Q/A$ secara langsung (bukan menggunakan $D_h$ untuk menghitung luas!); (3) gunakan $D_h$ hanya jika perlu mengevaluasi $Re$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran persegi $0{,}40\text{ m} \times 0{,}25\text{ m}$ ($A = 0{,}10\text{ m}^2$) membawa udara dengan debit $Q = 0{,}50\text{ m}^3/\text{s}$, menghasilkan $V_{\text{avg}} = 5{,}0\text{ m/s}$ dan $D_h = 0{,}308\text{ m}$. Latihan: hitung $V_{\text{avg}}$ pada ruang anular $D_o = 0{,}10\text{ m}$, $D_i = 0{,}06\text{ m}$ dengan $Q = 0{,}010\text{ m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan faktor koreksi gesekan saluran non-lingkaran [S4].</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan Bab 8A ke sistem ducting HVAC dan penukar kalor.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas penampang dengan rumus $\pi D_h^2/4$ alih-alih luas aktual $A$.</p>
  </details>
  <details>
  <summary><h3>E. Profil kecepatan lapisan pelat datar dan aliran saluran terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menghitung debit per satuan lebar untuk aliran dua dimensi di antara pelat sejajar dan saluran terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung integral kecepatan per satuan lebar $q$ untuk profil linier maupun parabolik pada geometri planar.</p>
  <h4>Poin bahasan</h4><p>Definisi debit per satuan lebar $q = Q/b$ ($\text{m}^2/\text{s}$); profil Couette linier $u(y) = U y/h$; profil Poiseuille planar $u(y) = u_{\max}(1 - y^2/h^2)$; aplikasi pada celah pelumas dan limpasan bendung [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$q = \int_0^h u(y)\,\mathrm{d}y$ ($\text{m}^2/\text{s}$), $Q = q \cdot b$ ($\text{m}^3/\text{s}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: (1) tetapkan batas koordinat $y$ dari dinding bawah ke permukaan/dinding atas; (2) integrasikan $u(y)\,\mathrm{d}y$; (3) kalikan dengan lebar saluran $b$ untuk memperoleh debit total $Q$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak mengalir di antara dua pelat sejajar berjarak $h = 0{,}005\text{ m}$ dengan profil linier Couette ($U = 2{,}0\text{ m/s}$), memberi $q = \frac{1}{2} U h = 0{,}0050\text{ m}^2/\text{s}$; untuk lebar $b = 0{,}20\text{ m}$, debitnya adalah $Q = 0{,}0010\text{ m}^3/\text{s}$ ($1{,}0\text{ L/s}$). Latihan: hitung $q$ jika profilnya parabolik dengan $u_{\max} = 1{,}5\text{ m/s}$ pada celah yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek dinding samping pada ujung lebar $b$ (asumsi $b \gg h$) [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integrasi profil kecepatan Bab 8B dengan studi kasus saluran planar di bab akhir.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rata-rata pada celah planar parabolik sama dengan $u_{\max}/2$ (nilai sebenarnya $\frac{2}{3}u_{\max}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema Transpor Reynolds (RTT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menafsirkan teorema jembatan utama antara hukum sistem Lagrangian dan analisis volume kendali Eulerian.</p>
  <details>
  <summary><h3>A. Penurunan fisik teorema transpor Reynolds satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Membangun persamaan RTT secara intuitif menggunakan pipa yang dialiri sifat ekstensif $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk 1D RTT dengan meninjau pergeseran sistem antara waktu $t$ dan $t + \Delta t$.</p>
  <h4>Poin bahasan</h4><p>Posisi sistem pada saat $t$ berimpit dengan CV; pada $t + \Delta t$ bagian sistem di hilir keluar membawa sifat $B_{\text{out}}$ dan fluida baru di hulu masuk membawa $B_{\text{in}}$; limit $\Delta t \to 0$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}B_{\text{sys}}}{\mathrm{d}t} = \frac{\mathrm{d}B_{\text{CV}}}{\mathrm{d}t} + \dot{B}_{\text{out}} - \dot{B}_{\text{in}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis $B_{\text{sys}}(t) = B_{\text{CV}}(t)$; (2) tulis $B_{\text{sys}}(t+\Delta t) = B_{\text{CV}}(t+\Delta t) + B_{\text{out}} - B_{\text{in}}$; (3) kurangkan, bagi $\Delta t$, lalu ambil limit $\Delta t \to 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah tangki berluas $A = 0{,}5\text{ m}^2$ menerima aliran air masuk $Q_{\text{in}} = 0{,}010\text{ m}^3/\text{s}$ tanpa aliran keluar, dengan $\mathrm{d}m_{\text{sys}}/\mathrm{d}t = 0$, maka $\mathrm{d}m_{\text{CV}}/\mathrm{d}t = \dot{m}_{\text{in}} = 10{,}0\text{ kg/s}$ sehingga $\mathrm{d}h/\mathrm{d}t = 0{,}020\text{ m/s}$. Latihan: tafsirkan setiap suku bila tangki bocor di dasar sebesar $Q_{\text{out}} = 0{,}004\text{ m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini mengasumsikan aliran masuk/keluar satu dimensi seragam; generalisasi integral 3D dibahas di Bab 9B [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi langsung penerapan konservasi massa di Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Terbalik tanda antara $\dot{B}_{\text{out}}$ dan $\dot{B}_{\text{in}}$ ketika memindahkan suku ke ruas kanan.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk integral umum RTT untuk volume kendali tetap</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan teorema transpor Reynolds secara formal menggunakan integral volume dan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menjelaskan makna fisik setiap suku dalam bentuk integral umum RTT pada CV tetap.</p>
  <h4>Poin bahasan</h4><p>Suku pertama: laju perubahan sifat $B$ di dalam CV (laju akumulasi); suku kedua: laju fluks bersih sifat $B$ yang keluar melintasi permukaan kendali CS [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}B_{\text{sys}}}{\mathrm{d}t} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho b\,\mathrm{d}\mathcal{V} + \int_{\text{CS}} \rho b(\mathbf{V} \cdot \mathbf{n})\,\mathrm{d}A$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) tetapkan pasangan $(B, b)$ sesuai hukum fisika; (2) bila tunak, coret suku $\partial/\partial t$; (3) pecah integral CS menjadi jumlah seluruh lubang masuk dan keluar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa tunak berisi fluida inkompresibel, substitusi $(B, b) = (m, 1)$ menghasilkan suku akumulasi nol dan $\int_{\text{CS}} \rho(\mathbf{V} \cdot \mathbf{n})\,\mathrm{d}A = 0$, yakni jumlah debit keluar sama dengan jumlah debit masuk. Latihan: sebutkan besaran mana yang bernilai nol bila tangki mengosongkan air dengan laju berubah terhadap waktu.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk CV diam (tetap) tanpa perubahan batas [S2].</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 7 dan Bab 8 serta diperluas ke CV bergerak/berubah bentuk pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan integral permukaan CS pada dinding padat yang seharusnya memenuhi $\mathbf{V} \cdot \mathbf{n} = 0$.</p>
  </details>
  <details>
  <summary><h3>C. RTT untuk volume kendali bergerak dan berubah bentuk</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan suku fluks permukaan menggunakan kecepatan relatif fluida terhadap batas kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan RTT pada sistem dengan batas bergerak atau berubah bentuk seperti tangki terisi dan silinder piston.</p>
  <h4>Poin bahasan</h4><p>Penggantian $\mathbf{V}$ oleh kecepatan relatif $\mathbf{V}_r = \mathbf{V} - \mathbf{V}_{\text{CS}}$; perubahan operator $\partial/\partial t$ menjadi $\mathrm{d}/\mathrm{d}t$ di depan integral volume karena batas integrasi berubah terhadap waktu [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}B_{\text{sys}}}{\mathrm{d}t} = \frac{\mathrm{d}}{\mathrm{d}t}\int_{\text{CV}(t)} \rho b\,\mathrm{d}\mathcal{V} + \int_{\text{CS}(t)} \rho b(\mathbf{V}_r \cdot \mathbf{n})\,\mathrm{d}A$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tentukan batas $\text{CS}(t)$ yang bergerak; (2) hitung $\mathbf{V}_r = \mathbf{V} - \mathbf{V}_{\text{CS}}$ pada tiap permukaan terbuka; (3) perhatikan bahwa pada permukaan bergerak bersama fluida (misal muka air bebas), $\mathbf{V}_r \cdot \mathbf{n} = 0$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengisian tangki berluas $A = 0{,}5\text{ m}^2$ dengan $Q_{\text{in}} = 0{,}010\text{ m}^3/\text{s}$, jika batas atas CV mengikuti muka air yang naik, fluks di muka air bernilai nol sehingga $\rho A (\mathrm{d}h/\mathrm{d}t) - \rho Q_{\text{in}} = 0 \Rightarrow \mathrm{d}h/\mathrm{d}t = 0{,}020\text{ m/s}$ ($20{,}0\text{ mm/s}$). Latihan: bandingkan hasil ini jika dipakai CV tetap hingga tinggi penuh tangki.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup gerak translasi dan deformasi satu arah sederhana [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis pengosongan/pengisian tangki di Bab 11 dan silinder kompresor.</p>
  <h4>Kesalahan umum</h4><p>Mengira laju kenaikan muka air masuk ke dalam suku fluks ketika batas atas CV ikut bergerak bersama muka air.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan antara RTT dan turunan material</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa teorema transpor Reynolds adalah bentuk integral dari operator turunan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kemiripan struktur suku lokal dan konvektif antara RTT dan $\mathrm{D}/\mathrm{D}t$.</p>
  <h4>Poin bahasan</h4><p>Analogi suku $\partial/\partial t$ (akumulasi lokal CV) dengan $\partial \phi/\partial t$, dan suku fluks bersih CS dengan suku konvektif $(\mathbf{V}\cdot\nabla)\phi$; pratinjau teorema divergensi Gauss yang menyatukan keduanya [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Gauss: $\int_{\text{CS}} \rho b(\mathbf{V} \cdot \mathbf{n})\,\mathrm{d}A = \int_{\text{CV}} \nabla \cdot (\rho b \mathbf{V})\,\mathrm{d}\mathcal{V}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi: (1) terapkan teorema Gauss pada integral permukaan RTT; (2) gabungkan dua integral volume; (3) karena berlaku untuk CV sembarang, integran harus bernilai nol (menuju persamaan diferensial Bab 12) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi $(B, b) = (m, 1)$ menghasilkan $\int_{\text{CV}} \left[\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{V})\right]\mathrm{d}\mathcal{V} = 0$, sehingga bentuk diferensial konservasi massa langsung diperoleh. Latihan: sebutkan syarat kemulusan fungsi agar teorema Gauss berlaku.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal teorema divergensi Gauss tidak diulang (lihat kalkulus vektor) [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 (turunan material), Bab 9 (RTT integral), dan Bab 12 (kontinuitas diferensial).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema Gauss pada domain yang mengandung diskontinuitas gelombang kejut tanpa perlakuan batas khusus.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemodelan CV sebelum menurunkan persamaan</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin sistematis agar pemilihan CV dan asumsi tidak menimbulkan kontradiksi matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit empat asumsi kritis (tunak/tak tunak, inkompresibel/kompresibel, profil seragam, jenis CV) sebelum menyelesaikan soal kontinuitas.</p>
  <h4>Poin bahasan</h4><p>Empat pertanyaan audit: (1) apakah CV tetap/bergerak/berubah bentuk? (2) apakah aliran tunak? (3) apakah $\rho$ konstan? (4) apakah profil kecepatan di CS seragam atau perlu diintegralkan? [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan suku konservasi massa: $\frac{\mathrm{d}}{\mathrm{d}t}\int_{\text{CV}} \rho\,\mathrm{d}\mathcal{V} + \sum_{\text{out}} \dot{m} - \sum_{\text{in}} \dot{m} = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) sketsa CV dengan garis putus-putus; (2) beri nomor semua penampang masuk/keluar; (3) tandai $\mathbf{n}$ keluar dan kecepatan; (4) coret suku nol sambil menuliskan alasan eksplisitnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengisian tangki udara bertekanan (kompresibel dan tak tunak), baik suku akumulasi $\mathrm{d}(\rho \mathcal{V})/\mathrm{d}t$ maupun fluks masuk $\dot{m}_{\text{in}}$ harus dipertahankan. Latihan: lengkapi tabel audit empat asumsi untuk aliran udara melewati pengering rambut pada kondisi kerja stabil.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau audit asumsi untuk kekekalan massa tanpa melibatkan kerugian gesekan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup konseptual RTT sekaligus panduan kerja untuk Bab 10 sampai Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuliskan $A_1 V_1 = A_2 V_2$ tanpa memeriksa apakah aliran bersifat tunak dan inkompresibel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konservasi Massa Integral untuk Aliran Tunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan RTT untuk menyelesaikan persoalan perpipaan, percabangan, dan aliran gas tunak.</p>
  <details>
  <summary><h3>A. Persamaan kontinuitas aliran tunak inkompresibel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan kekekalan debit volume $Q_1 = Q_2$ pada saluran seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan, diameter, atau perubahan luas yang diperlukan pada sistem perpipaan seri inkompresibel.</p>
  <h4>Poin bahasan</h4><p>Kondisi tunak ($\partial m_{\text{CV}}/\partial t = 0$) dan inkompresibel ($\rho_1 = \rho_2$); hubungan $A_1 V_1 = A_2 V_2$ serta bentuk diameter $(D_1/D_2)^2 = V_2/V_1$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_1 = Q_2 \Rightarrow A_1 V_1 = A_2 V_2 \Rightarrow V_2 = V_1 \left(\frac{D_1}{D_2}\right)^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) konfirmasi fluida cair/gas $Ma &lt; 0{,}3$ dan aliran tunak; (2) samakan debit volume; (3) gunakan rasio kuadrat diameter saat menghitung perubahan kecepatan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa mengecil dari $D_1 = 0{,}20\text{ m}$ ke $D_2 = 0{,}10\text{ m}$ dengan $V_1 = 1{,}5\text{ m/s}$ memiliki $Q = 0{,}047124\text{ m}^3/\text{s}$ ($47{,}12\text{ L/s}$) dan $V_2 = 1{,}5 \times (0{,}20/0{,}10)^2 = 6{,}00\text{ m/s}$. Latihan: hitung diameter minimum pipa agar kecepatan tidak melebihi $3{,}0\text{ m/s}$ pada debit yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kehilangan tekanan gesekan akibat penyempitan tiba-tiba (dibahas di Buku 04) [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9B dan menjadi kasus dasar sebelum aliran kompresibel di Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $V_2 = V_1 (D_1/D_2)$ tanpa mengkuadratkan rasio diameter.</p>
  </details>
  <details>
  <summary><h3>B. Konservasi massa aliran tunak kompresibel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kekekalan laju aliran massa $\dot{m}_1 = \dot{m}_2$ ketika massa jenis gas berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan keluar pada saluran gas berdensitas berubah menggunakan hubungan massa jenis dan luas.</p>
  <h4>Poin bahasan</h4><p>Mengapa $Q_1 \neq Q_2$ pada gas yang berekspansi atau terkompresi; peran $\rho_1 A_1 V_1 = \rho_2 A_2 V_2$; penggunaan hukum gas ideal untuk mencari densitas bila tekanan dan suhu diketahui [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m} = \rho_1 A_1 V_1 = \rho_2 A_2 V_2 \Rightarrow V_2 = \frac{\dot{m}}{\rho_2 A_2}$ ($\text{m/s}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\dot{m}$ di penampang masuk yang diketahui lengkap; (2) tentukan $\rho_2$ dari data atau $\rho_2 = p_2/(RT_2)$; (3) bagi $\dot{m}$ dengan $\rho_2 A_2$ untuk menemukan $V_2$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara masuk ke saluran $D_1 = 0{,}15\text{ m}$ dengan $\rho_1 = 2{,}4\text{ kg/m}^3$ dan $V_1 = 50\text{ m/s}$ ($\dot{m} = 2{,}1206\text{ kg/s}$), lalu keluar pada $D_2 = 0{,}12\text{ m}$ dengan $\rho_2 = 1{,}6\text{ kg/m}^3$, menghasilkan $V_2 = 117{,}19\text{ m/s}$. Latihan: hitung $V_2$ jika saluran keluar diperbesar ke $D_2 = 0{,}20\text{ m}$ dengan $\rho_2 = 1{,}6\text{ kg/m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hubungan isentropik antara $p$, $\rho$, dan $T$ di dalam nosel (lihat termodinamika gas) [S2].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2E (bilangan Mach) dan Bab 8C (laju aliran massa).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $A_1 V_1 = A_2 V_2$ pada aliran udara kompresibel yang mengalami perubahan densitas $33\%$.</p>
  </details>
  <details>
  <summary><h3>C. Percabangan pipa (manifold) dan multi-inlet/outlet</h3></summary>
  <p><strong>Catatan:</strong> Menyusun neraca massa untuk jaringan percabangan dengan beberapa saluran masuk dan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit dan kecepatan pada cabang yang tidak diketahui dalam manifold berjenjang.</p>
  <h4>Poin bahasan</h4><p>Prinsip konservasi di titik simpul $\sum \dot{m}_{\text{in}} = \sum \dot{m}_{\text{out}}$; penyederhanaan $\sum Q_{\text{in}} = \sum Q_{\text{out}}$ untuk fluida inkompresibel; aplikasi pada jaringan distribusi air dan header pendingin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{\text{in}} \rho_i A_i V_i = \sum_{\text{out}} \rho_j A_j V_j$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) lingkupi seluruh persimpangan dengan satu CV; (2) tuliskan setiap aliran masuk dan keluar sesuai tanda; (3) selesaikan besaran debit cabang tersisa lalu hitung kecepatan dari luas cabang [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa utama membawa $Q_1 = 0{,}040\text{ m}^3/\text{s}$ ($40{,}0\text{ L/s}$) bercabang ke pipa 2 dengan $Q_2 = 0{,}025\text{ m}^3/\text{s}$ dan pipa 3 berdiameter $D_3 = 0{,}08\text{ m}$, sehingga $Q_3 = 0{,}0150\text{ m}^3/\text{s}$ ($15{,}0\text{ L/s}$) dan $V_3 = 2{,}984\text{ m/s}$. Latihan: jika ada cabang 4 yang mengambil $0{,}005\text{ m}^3/\text{s}$ dari cabang 3, berapa kecepatan tersisa di pipa $D_3$?</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung pembagian debit otomatis akibat hambatan gesekan masing-masing cabang (lihat metode Hardy Cross di Buku 04) [S1].</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali dalam studi kasus manifold multi-cabang pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan di cabang selalu sama dengan kecepatan di pipa utama.</p>
  </details>
  <details>
  <summary><h3>D. Pencampuran aliran tunak dua fluida berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung massa jenis campuran dan kecepatan keluar saat dua fluida homogen bercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan neraca massa total dan neraca spesies untuk aliran pencampuran tunak tanpa reaksi.</p>
  <h4>Poin bahasan</h4><p>Konsep pencampuran ideal tanpa perubahan volume (<em>ideal mixing</em>); persamaan laju massa total $\dot{m}_3 = \dot{m}_1 + \dot{m}_2$ dan neraca massa komponen terlarut (misal garam atau konsentrat) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_3 = \dot{m}_1 + \dot{m}_2$, $\rho_{\text{mix}} = \frac{\dot{m}_1 + \dot{m}_2}{Q_1 + Q_2}$, $C_3 = \frac{\dot{m}_1 C_1 + \dot{m}_2 C_2}{\dot{m}_1 + \dot{m}_2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan apakah volume bersifat aditif (cairan encer) atau perlu densitas campuran terukur; (2) tulis neraca massa total; (3) tulis neraca massa zat terlarut untuk menemukan konsentrasi keluar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air tawar ($Q_1 = 0{,}020\text{ m}^3/\text{s}$, $\rho_1 = 1000\text{ kg/m}^3$) dicampur dengan larutan garam ($Q_2 = 0{,}005\text{ m}^3/\text{s}$, $\rho_2 = 1100\text{ kg/m}^3$), menghasilkan $\dot{m}_3 = 20 + 5{,}5 = 25{,}5\text{ kg/s}$, $Q_3 = 0{,}025\text{ m}^3/\text{s}$, dan $\rho_{\text{mix}} = 1020\text{ kg/m}^3$. Latihan: hitung kecepatan keluar jika pipa keluaran memiliki $D_3 = 0{,}10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek panas pencampuran eksotermik atau reaksi kimia yang menghasilkan gas [S2].</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan Bab 10C ke sistem pencampuran industri proses.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika densitas $(1000+1100)/2$ alih-alih rata-rata berbobot debit.</p>
  </details>
  <details>
  <summary><h3>E. Aliran masuk dari celah seragam dan dinding berpori</h3></summary>
  <p><strong>Catatan:</strong> Menghitung variasi kecepatan aksial akibat penambahan atau penyedotan massa terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konservasi massa integral pada saluran berdinding berpori atau pipa irigasi tetes.</p>
  <h4>Poin bahasan</h4><p>Fluks masuk/keluar lateral seragam $v_w$ sepanjang dinding saluran; pengurangan atau penambahan debit secara linier sepanjang jarak $x$; aplikasi pada filter membran dan pipa semprot [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q(x) = Q_0 \pm \int_0^x v_w P_w\,\mathrm{d}\xi$, dengan $P_w$ keliling berpori ($\text{m}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tetapkan CV dari $x = 0$ sampai posisi $x$; (2) hitung luas permukaan lateral berpori $A_w = P_w x$; (3) kurangkan atau tambahkan debit rembesan $v_w A_w$ terhadap $Q_0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa berdiameter $D = 0{,}10\text{ m}$ membawa $Q_0 = 0{,}010\text{ m}^3/\text{s}$ dan mengeluarkan air merata melalui dinding berpori sepanjang $L = 2{,}0\text{ m}$ dengan kecepatan radial $v_w = 0{,}010\text{ m/s}$ ($A_w = 0{,}6283\text{ m}^2$), sehingga debit keluar lateral adalah $0{,}006283\text{ m}^3/\text{s}$ dan sisa debit di ujung $x = L$ sebesar $0{,}003717\text{ m}^3/\text{s}$. Latihan: pada panjang $L$ berapa seluruh debit habis keluar?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kecepatan rembesan $v_w$ konstan sepanjang saluran tanpa memperhitungkan penurunan tekanan aksial [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum memasuki persoalan akumulasi tak tunak di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas penampang pipa $\pi D^2/4$ alih-alih luas selubung silinder $\pi D L$ untuk debit rembesan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konservasi Massa Tak Tunak dan Akumulasi pada Tangki</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persoalan konservasi massa integral ketika massa di dalam volume kendali berubah terhadap waktu.</p>
  <details>
  <summary><h3>A. Persamaan neraca massa tak tunak umum</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan suku akumulasi $\mathrm{d}m_{\text{CV}}/\mathrm{d}t$ saat aliran masuk dan keluar tidak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan dan menyelesaikan persamaan diferensial biasa orde satu untuk laju perubahan massa di dalam tangki.</p>
  <h4>Poin bahasan</h4><p>Asal suku akumulasi dari RTT dengan $(B, b) = (m, 1)$; pembedaan kasus cairan (densitas tetap, volume berubah) dan gas (volume kaku, densitas berubah); integrasi terhadap waktu $t$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}m_{\text{CV}}}{\mathrm{d}t} = \sum \dot{m}_{\text{in}} - \sum \dot{m}_{\text{out}}$ ($\text{kg/s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tuliskan laju perubahan massa $\mathrm{d}(\rho \mathcal{V})/\mathrm{d}t$; (2) tetapkan besaran yang berubah ($\mathcal{V}(t)$ untuk cairan, $\rho(t)$ untuk gas); (3) integrasikan dengan syarat awal $t = 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki terbuka berisi air menerima $Q_{\text{in}} = 0{,}015\text{ m}^3/\text{s}$ dan mengeluarkan $Q_{\text{out}} = 0{,}009\text{ m}^3/\text{s}$, sehingga laju akumulasi adalah $\mathrm{d}m_{\text{CV}}/\mathrm{d}t = 6{,}0\text{ kg/s}$ ($\mathrm{d}\mathcal{V}/\mathrm{d}t = 0{,}006\text{ m}^3/\text{s}$). Latihan: hitung kenaikan tinggi air dalam $60\text{ s}$ jika luas penampang tangki $A_t = 2{,}0\text{ m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penguapan permukaan atau reaksi kimia pembangkit gas [S1].</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 10 ke kondisi transien dan menjadi pengantar bagi Bab 11B sampai 11E.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku akumulasi $\mathrm{d}m_{\text{CV}}/\mathrm{d}t$ ketika soal menyebutkan tangki sedang terisi atau terkuras.</p>
  </details>
  <details>
  <summary><h3>B. Pengisian tangki cairan berpenampang konstan dan bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju kenaikan muka air $\mathrm{d}h/\mathrm{d}t$ dan waktu pengisian penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan waktu pengisian untuk tangki silinder tegak, kerucut, maupun bola.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\mathrm{d}\mathcal{V} = A(h)\,\mathrm{d}h$; kasus khusus penampang konstan $A_t$; teknik pemisahan variabel untuk tangki berpenampang berubah terhadap ketinggian $h$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$A(h)\frac{\mathrm{d}h}{\mathrm{d}t} = Q_{\text{in}} - Q_{\text{out}}$, $t_{\text{isi}} = \int_{h_1}^{h_2} \frac{A(h)}{Q_{\text{in}} - Q_{\text{out}}}\,\mathrm{d}h$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komputasi: (1) nyatakan luas permukaan air $A(h)$ sebagai fungsi tinggi $h$; (2) substitusikan ke persamaan massa; (3) integrasikan dari tinggi awal $h_1$ ke target $h_2$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki silinder berluas $A_t = 0{,}5\text{ m}^2$ diisi air dengan $Q_{\text{in}} = 0{,}010\text{ m}^3/\text{s}$ (tanpa keluaran), menghasilkan $\mathrm{d}h/\mathrm{d}t = 0{,}020\text{ m/s}$ ($20{,}0\text{ mm/s}$); mengisi kenaikan $\Delta h = 1{,}0\text{ m}$ membutuhkan waktu $50{,}0\text{ s}$. Latihan: hitung laju $\mathrm{d}h/\mathrm{d}t$ pada tangki kerucut terbalik ketika tinggi air $h = 1{,}0\text{ m}$ dengan jari-jari $r = 0{,}5h$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup debit keluar yang konstan atau nol; debit bergantung tinggi (Torricelli) dibahas pada Bab 11C [S2].</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali CV berubah bentuk dari Bab 9C pada geometri tangki industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju kenaikan tinggi $\mathrm{d}h/\mathrm{d}t$ tetap konstan pada tangki kerucut atau bola.</p>
  </details>
  <details>
  <summary><h3>C. Pengosongan tangki dengan laju keluar berubah terhadap waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan neraca massa tak tunak dengan kecepatan keluar lubang bawah sebagai fungsi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju penurunan muka air sesaat dan waktu pengosongan tangki menggunakan integrasi analitis.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial $A_t (\mathrm{d}h/\mathrm{d}t) = -A_{\text{out}} V_{\text{out}}$; penerapan kecepatan sesaat $V_{\text{out}}$ dari soal maupun pendekatan kuasi-tunak $\sqrt{2gh}$ (diberikan sebagai relasi batas dari Buku 04) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}h}{\mathrm{d}t} = -\frac{A_{\text{out}} V_{\text{out}}}{A_t}$ ($\text{m/s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung luas lubang keluar $A_{\text{out}} = \pi d_{\text{out}}^2/4$ dan luas tangki $A_t$; (2) hitung debit keluar sesaat $Q_{\text{out}}$; (3) tentukan $\mathrm{d}h/\mathrm{d}t$ beserta tanda negatif yang berarti muka air turun [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki berluas $A_t = 2{,}0\text{ m}^2$ menguras air melalui lubang $d_{\text{out}} = 0{,}05\text{ m}$ ($A_{\text{out}} = 0{,}001963\text{ m}^2$) dengan kecepatan keluar sesaat $V_{\text{out}} = 4{,}0\text{ m/s}$, memberi $Q_{\text{out}} = 0{,}007854\text{ m}^3/\text{s}$ dan $\mathrm{d}h/\mathrm{d}t = -0{,}003927\text{ m/s}$ ($-3{,}927\text{ mm/s}$). Latihan: hitung laju penurunan jika diameter lubang digandakan ke $0{,}10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan hukum Torricelli $V = \sqrt{2gh}$ dan koefisien debit $C_d$ dibahas pada Buku 04, bukan di sini [S1].</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung neraca massa pada operasi pengurasan tangki penampungan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada $\mathrm{d}h/\mathrm{d}t$ sehingga memperoleh waktu pengosongan bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Pengisian dan pengosongan tangki gas bervolume kaku</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan massa jenis dan tekanan rata-rata gas di dalam tangki kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju perubahan kerapatan gas $\mathrm{d}\rho/\mathrm{d}t$ dan tekanan sesaat menggunakan asumsi isotermal.</p>
  <h4>Poin bahasan</h4><p>Volume tangki kaku $\mathcal{V} = \text{konstan}$ sehingga $\mathrm{d}m_{\text{CV}}/\mathrm{d}t = \mathcal{V}(\mathrm{d}\rho/\mathrm{d}t)$; hubungan tekanan dan densitas melalui gas ideal $p = \rho R T$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{V}\frac{\mathrm{d}\rho}{\mathrm{d}t} = \dot{m}_{\text{in}} - \dot{m}_{\text{out}}$, $\frac{\mathrm{d}p}{\mathrm{d}t} = \frac{RT}{\mathcal{V}}(\dot{m}_{\text{in}} - \dot{m}_{\text{out}})$ (isotermal) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan volume tangki tetap; (2) tulis $\dot{m}_{\text{in}} - \dot{m}_{\text{out}} = \mathcal{V}(\mathrm{d}\rho/\mathrm{d}t)$; (3) untuk kondisi isotermal ($T$ konstan), konversikan perubahan $\rho$ ke perubahan tekanan $p$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki udara kaku $\mathcal{V} = 1{,}0\text{ m}^3$ diisi dengan $\dot{m}_{\text{in}} = 0{,}05\text{ kg/s}$ tanpa keluaran pada suhu tetap $T = 300\text{ K}$ ($R = 287\text{ J/(kg}\cdot\text{K)}$), sehingga $\mathrm{d}\rho/\mathrm{d}t = 0{,}05\text{ kg/(m}^3\cdot\text{s)}$ dan $\mathrm{d}p/\mathrm{d}t = 4{,}305\text{ kPa/s}$. Latihan: hitung kenaikan tekanan setelah $20\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kenaikan suhu akibat kompresi adiabatik (dibahas dalam termodinamika sistem terbuka) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap kompresibel dari Bab 11B dan 11C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\mathrm{d}h/\mathrm{d}t$ cairan atau menganggap $\rho$ konstan saat memompa udara ke tabung baja.</p>
  </details>
  <details>
  <summary><h3>E. CV bergerak dan sistem silinder-piston</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis laju perubahan massa ketika volume fluida mengembang atau menyusut akibat gerak piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hubungan laju masuk/keluar gas terhadap kecepatan piston $V_p$ dan perubahan densitas.</p>
  <h4>Poin bahasan</h4><p>Penggunaan CV berubah bentuk $\mathcal{V}(t) = A_p x_p(t)$; suku gabungan $\rho \dot{\mathcal{V}} + \mathcal{V} \dot{\rho}$; aplikasi pada langkah isap/kompresi pompa torak dan kompresor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}(\rho A_p x_p)}{\mathrm{d}t} = \rho A_p V_p + A_p x_p \frac{\mathrm{d}\rho}{\mathrm{d}t} = \dot{m}_{\text{in}} - \dot{m}_{\text{out}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tetapkan batas atas CV tepat menempel di muka piston; (2) diferensiasikan hasil kali $\rho(t) \cdot \mathcal{V}(t)$ dengan aturan perkalian; (3) substitusikan kecepatan piston $V_p = \mathrm{d}x_p/\mathrm{d}t$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder piston hidrolik berluas $A_p = 0{,}010\text{ m}^2$ menarik piston keluar dengan $V_p = 0{,}20\text{ m/s}$ (oli inkompresibel $\dot{\rho} = 0$), sehingga laju aliran masuk yang wajib dipasok pompa adalah $Q_{\text{in}} = 0{,}0020\text{ m}^3/\text{s}$ ($2{,}0\text{ L/s}$). Latihan: hitung $Q_{\text{out}}$ jika fluida adalah gas yang ditekan sambil $\dot{\rho} &gt; 0$ pada katup tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinamika gaya gesek ring piston atau pegas katup [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup kajian konservasi massa integral (Bab 9–11) sebelum beralih ke persamaan diferensial titik (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mathrm{d}(\rho \mathcal{V})/\mathrm{d}t = \rho \dot{\mathcal{V}}$ saat gas di dalam silinder ikut terkompresi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Persamaan Kontinuitas Bentuk Diferensial (Kartesius)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum kekekalan massa pada elemen volume infinitesimal untuk analisis lokal medan aliran.</p>
  <details>
  <summary><h3>A. Penurunan neraca massa pada elemen diferensial dx dy dz</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fluks massa neto melalui enam sisi kubus infinitesimal fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan kontinuitas diferensial umum dalam koordinat Kartesius menggunakan ekspansi deret Taylor orde pertama.</p>
  <h4>Poin bahasan</h4><p>Fluks masuk pada sisi kiri $\rho u\,\mathrm{d}y\,\mathrm{d}z$ dan keluar pada sisi kanan $[\rho u + \frac{\partial(\rho u)}{\partial x}\mathrm{d}x]\,\mathrm{d}y\,\mathrm{d}z$; penjumlahan ketiga sumbu dan penyamaan dengan $-\frac{\partial \rho}{\partial t}\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial \rho}{\partial t} + \frac{\partial(\rho u)}{\partial x} + \frac{\partial(\rho v)}{\partial y} + \frac{\partial(\rho w)}{\partial z} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) gambar elemen $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$; (2) tulis fluks masuk dan keluar di sumbu $x, y, z$; (3) kurangkan dan samakan dengan laju perubahan massa di dalam elemen; (4) bagi seluruh suku dengan volume $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan ini konsisten dengan bentuk vektor teorema Gauss di Bab 9D; untuk aliran 1D dengan $\rho u = 2x$, suku $\partial(\rho u)/\partial x = 2\text{ kg/(m}^3\cdot\text{s)}$ mengharuskan $\partial \rho/\partial t = -2\text{ kg/(m}^3\cdot\text{s)}$. Latihan: buktikan kesetaraan bentuk ini dengan $\frac{\mathrm{D}\rho}{\mathrm{D}t} + \rho (\nabla \cdot \mathbf{V}) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup fluida kontinu tanpa sumber/lubang titik massa internal (<em>source/sink</em>) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan diferensial fundamental pertama dalam mekanika fluida di seluruh Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor densitas dari dalam turunan parsial $\partial(\rho u)/\partial x$ pada aliran kompresibel.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk vektor kompak menggunakan operator divergensi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan persamaan kontinuitas secara ringkas agar tidak terikat pada satu sistem koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kontinuitas dalam notasi divergensi dan menguraikannya menjadi bentuk turunan material densitas.</p>
  <h4>Poin bahasan</h4><p>Definisi divergensi fluks massa $\nabla \cdot (\rho \mathbf{V})$; identitas perkalian $\nabla \cdot (\rho \mathbf{V}) = \rho (\nabla \cdot \mathbf{V}) + \mathbf{V} \cdot \nabla \rho$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{V}) = 0 \iff \frac{\mathrm{D}\rho}{\mathrm{D}t} + \rho (\nabla \cdot \mathbf{V}) = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ekspansikan $\nabla \cdot (\rho \mathbf{V})$ memakai aturan perkalian; (2) gabungkan $\partial \rho/\partial t + \mathbf{V}\cdot\nabla\rho$ menjadi $\mathrm{D}\rho/\mathrm{D}t$; (3) interpretasikan bahwa kompresi partikel ($\mathrm{D}\rho/\mathrm{D}t &gt; 0$) terjadi bila $\nabla\cdot\mathbf{V} &lt; 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fluida dikompresi sehingga $\nabla \cdot \mathbf{V} = -0{,}2\text{ s}^{-1}$ pada saat $\rho = 1{,}5\text{ kg/m}^3$, maka laju kenaikan densitas partikel adalah $\mathrm{D}\rho/\mathrm{D}t = +0{,}30\text{ kg/(m}^3\cdot\text{s)}$. Latihan: jelaskan arti fisis bila $\nabla \cdot \mathbf{V} = 0$ pada aliran gas berstratifikasi panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bentuk konservasi tensor untuk relativitas atau aliran rarified Knudsen tinggi [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operator divergensi (Bab 5B) dan turunan material (Bab 3A) secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathrm{D}\rho/\mathrm{D}t = 0$ selalu menuntut $\partial \rho/\partial t = 0$ di setiap titik.</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan untuk aliran inkompresibel</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi persamaan kontinuitas menjadi syarat divergensi kecepatan nol tanpa ketergantungan waktu eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu medan kecepatan 2D atau 3D memenuhi hukum kekekalan massa untuk fluida inkompresibel.</p>
  <h4>Poin bahasan</h4><p>Mengapa suku $\partial \rho/\partial t$ hilang bahkan pada aliran inkompresibel tak tunak sekalipun; bentuk $\partial u/\partial x + \partial v/\partial y + \partial w/\partial z = 0$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla \cdot \mathbf{V} = \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial w}{\partial z} = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji validitas: (1) hitung ketiga turunan parsial $u_x, v_y, w_z$; (2) jumlahkan; (3) jika hasil sama dengan $0$ di seluruh domain, medan kecepatan secara kinematis mungkin terjadi untuk fluida inkompresibel [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Medan $u = 2x$, $v = -2y$, $w = 0$ memiliki $u_x + v_y + w_z = 2 - 2 + 0 = 0$, sehingga valid sebagai aliran inkompresibel. Sebaliknya $u = 2x$, $v = 2y$, $w = 0$ memberi divergensi $+4\text{ s}^{-1} \neq 0$, sehingga tidak mungkin terjadi untuk fluida inkompresibel. Latihan: uji medan $u = x^2 + y^2$, $v = -2xy + 3z$, $w = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kelayakan konservasi massa, belum menjamin medan tersebut memenuhi persamaan momentum (Navier-Stokes) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar rekonstruksi komponen kecepatan hilang di Bab 12D dan fungsi arus di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran valid secara fisis sepenuhnya hanya karena lolos uji $\nabla \cdot \mathbf{V} = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan komponen kecepatan yang hilang dari kontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan persamaan kontinuitas diferensial untuk menemukan komponen $v$ atau $w$ bila komponen lain diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari ekspresi komponen kecepatan yang hilang lengkap dengan fungsi integrasi dan syarat batas dinding.</p>
  <h4>Poin bahasan</h4><p>Teknik integrasi parsial terhadap $y$ atau $z$; munculnya fungsi sembarang $f(x, t)$ bukan sekadar konstanta $C$; penggunaan syarat tanpa tembus (<em>impermeability</em>) di dinding $v(x, 0) = 0$ untuk menentukan $f(x, t)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$v(x, y) = -\int \frac{\partial u}{\partial x}\,\mathrm{d}y + f(x)$ (untuk aliran 2D inkompresibel) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\partial u/\partial x$; (2) tulis $\partial v/\partial y = -\partial u/\partial x$; (3) integrasikan terhadap $y$ dan tambahkan fungsi $f(x)$; (4) masukkan syarat batas pada dinding untuk menemukan $f(x)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $u = 3x + y$ dan aliran 2D inkompresibel dengan syarat $v(x, 0) = 0$, maka $\partial v/\partial y = -3 \Rightarrow v = -3y + f(x)$; syarat di $y = 0$ memberi $f(x) = 0$, sehingga $v = -3y$. Latihan: cari $v(x, y)$ jika $u = 2x^2 y$ dengan syarat $v(x, 0) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bentuk analitis polinomial/trigonometri sederhana; masalah kompleks diselesaikan secara numerik [S2].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 12C secara operasional dan menguji pemahaman syarat batas dinding.</p>
  <h4>Kesalahan umum</h4><p>Menulis konstanta $C$ alih-alih fungsi $f(x)$ saat mengintegralkan turunan parsial terhadap $y$.</p>
  </details>
  <details>
  <summary><h3>E. Aliran kompresibel tunak dan variasi densitas spasial</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat $\nabla \cdot (\rho \mathbf{V}) = 0$ pada aliran gas tunak yang densitasnya berubah terhadap posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keseimbangan massa diferensial untuk aliran gas yang memiliki gradien massa jenis diketahui.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $\rho \nabla \cdot \mathbf{V} + \mathbf{V} \cdot \nabla \rho = 0$; contoh aliran udara berdensitas berubah $\rho(x) = \rho_0 e^{-ax}$ dalam saluran 1D [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho \left(\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y}\right) + u\frac{\partial \rho}{\partial x} + v\frac{\partial \rho}{\partial y} = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung $\rho u$ dan $\rho v$; (2) turunkan $\partial(\rho u)/\partial x$ dan $\partial(\rho v)/\partial y$; (3) periksa apakah jumlahnya nol atau selesaikan parameter kecepatan yang belum diketahui [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\rho(x) = \rho_0 e^{-0{,}2x}$ pada aliran 1D tunak, syarat $\mathrm{d}(\rho u)/\mathrm{d}x = 0$ menuntut $u(x) = u_0 e^{+0{,}2x}$ agar hasil kali $\rho u$ tetap konstan. Latihan: tentukan $\partial v/\partial y$ bila $\rho(x, y) = 2 - 0{,}1x$ dan $u = 10\text{ m/s}$ konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan gelombang kejut atau persamaan energi gas [S3].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum memperluas koordinat ke silinder dan bola di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $\mathbf{V} \cdot \nabla \rho$ dengan alasan aliran sudah tunak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Persamaan Kontinuitas dalam Koordinat Silinder dan Bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan kontinuitas diferensial ke geometri melingkar, pipa, nosel aksisimetrik, dan aliran di sekitar bola.</p>
  <details>
  <summary><h3>A. Persamaan kontinuitas koordinat silinder (r, theta, z)</h3></summary>
  <p><strong>Catatan:</strong> Memahami faktor geometri tambahan $1/r$ dan $\partial(r\rho v_r)/\partial r$ akibat pelebaran busur ke arah radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan persamaan kontinuitas silinder untuk aliran inkompresibel maupun kompresibel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan volume elemen silinder $r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z$ terhadap kubus Kartesius; mengapa aliran radial murni berkecepatan $v_r = C/r$ memenuhi kontinuitas inkompresibel [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial \rho}{\partial t} + \frac{1}{r}\frac{\partial(r\rho v_r)}{\partial r} + \frac{1}{r}\frac{\partial(\rho v_\theta)}{\partial \theta} + \frac{\partial(\rho v_z)}{\partial z} = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi inkompresibel: (1) coret $\partial \rho/\partial t$ dan keluarkan $\rho$; (2) hitung $\frac{1}{r}\frac{\partial(r v_r)}{\partial r}$ dengan aturan perkalian; (3) jumlahkan suku sudut $\frac{1}{r}\frac{\partial v_\theta}{\partial \theta}$ dan aksial $\frac{\partial v_z}{\partial z}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran sumber radial 2D inkompresibel $v_r = 2/r$, $v_\theta = 0$, $v_z = 0$ memenuhi $\frac{1}{r}\frac{\partial(r \cdot 2/r)}{\partial r} = \frac{1}{r}\frac{\partial 2}{\partial r} = 0$. Latihan: uji apakah $v_r = r$, $v_\theta = 0$, $v_z = -2z$ memenuhi kontinuitas silinder inkompresibel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bentuk kurvilinear ortogonal umum menggunakan faktor skala Lamé [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan pada aliran pipa bundar (Bab 13B), pusaran (Bab 13C), dan sumber/sink potensial (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\partial v_r / \partial r = 0$ dengan menghilangkan faktor $r$ di dalam turunan radial.</p>
  </details>
  <details>
  <summary><h3>B. Penyederhanaan aliran pipa aksisimetrik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis aliran simetri sumbu di dalam pipa, nosel, dan diffuser bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan bentuk aksisimetrik $\partial/\partial\theta = 0$ untuk mengecek profil kecepatan berkembang di daerah masuk pipa.</p>
  <h4>Poin bahasan</h4><p>Syarat aksisimetrik ($v_\theta = 0$ dan $\partial/\partial\theta = 0$); bentuk $\frac{1}{r}\frac{\partial(r v_r)}{\partial r} + \frac{\partial v_z}{\partial z} = 0$; hubungan perlambatan di dinding dengan kecepatan radial ke pusat pipa [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{r}\frac{\partial(r v_r)}{\partial r} + \frac{\partial v_z}{\partial z} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan aliran simetri terhadap sumbu $z$; (2) jika $v_z = v_z(r)$ penuh (<em>fully developed</em>), maka $\partial v_z/\partial z = 0$ sehingga $v_r = 0$ di seluruh penampang; (3) di daerah masuk, integrasikan untuk mencari $v_r(r, z)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran berkembang penuh di pipa bundar ($v_z = u_{\max}(1-r^2/R^2)$), tidak ada ketergantungan pada $z$, sehingga $\partial(r v_r)/\partial r = 0$ dan syarat $v_r(R) = 0$ membuktikan $v_r = 0$ di semua titik. Latihan: bila $v_z(r,z)$ berubah dengan $\partial v_z/\partial z = 2(1 - r^2/R^2)$, hitung $v_r(r)$ di sumbu $r = 0$ dan dinding $r = R$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada aliran laminar/rata-rata tanpa putaran <em>swirl</em> ($v_\theta = 0$) [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan profil Poiseuille (Bab 8B) dengan syarat kinematik diferensial.</p>
  <h4>Kesalahan umum</h4><p>Mengira $v_r$ tetap nol pada daerah masuk pipa tempat lapisan batas sedang menebal.</p>
  </details>
  <details>
  <summary><h3>C. Uji kontinuitas pada pusaran paksa dan pusaran bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kedua model pusaran klasik memenuhi kekekalan massa inkompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa baik $v_\theta = \omega r$ maupun $v_\theta = \Gamma/(2\pi r)$ lolos uji kontinuitas silinder.</p>
  <h4>Poin bahasan</h4><p>Ketidakbergantungan $v_\theta$ pada sudut $\theta$; nilai $v_r = v_z = 0$; kontras bahwa keduanya lolos kontinuitas tetapi berbeda pada sifat vortisitas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{r}\frac{\partial v_\theta}{\partial \theta} = 0$ untuk sembarang fungsi $v_\theta(r)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) substitusikan $v_r = 0$, $v_z = 0$, dan $v_\theta = f(r)$; (2) verifikasi bahwa semua suku divergensi bernilai nol; (3) catat perbedaan rotasionalitas keduanya [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Baik pusaran paksa ($v_\theta = 5r$) maupun pusaran bebas ($v_\theta = 1/r$) memiliki $\partial v_\theta/\partial\theta = 0$, sehingga keduanya secara eksak memenuhi $\nabla \cdot \mathbf{V} = 0$. Latihan: apakah aliran spiral $v_r = -1/r$, $v_\theta = 2/r$ memenuhi kontinuitas silinder untuk $r &gt; 0$?</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji aspek kontinuitas massa tanpa mempertimbangkan batas singularitas viskos di $r = 0$ [S1].</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan Bab 6C–6D dengan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengira aliran pusaran bebas gagal memenuhi kontinuitas di $r &gt; 0$ karena kecepatannya berubah terhadap $r$.</p>
  </details>
  <details>
  <summary><h3>D. Kontinuitas koordinat bola untuk aliran radial simetris</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk koordinat bola $(r, \theta, \phi)$ khusus pada kasus aliran sumber/sink 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi kecepatan radial 3D untuk aliran inkompresibel simetri bola.</p>
  <h4>Poin bahasan</h4><p>Geometri kulit bola dengan luas permukaan $4\pi r^2$; perbedaan laju peluruhan $1/r^2$ pada 3D dibanding $1/r$ pada 2D; aplikasi pada ledakan titik atau pancaran isotropik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{r^2}\frac{\partial(r^2 v_r)}{\partial r} = 0 \Rightarrow v_r(r) = \frac{Q}{4\pi r^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi debit sumber 3D $Q$ ($\text{m}^3/\text{s}$); (2) gunakan luas bola $4\pi r^2$ di jari-jari $r$; (3) verifikasi peluruhan kecepatan berbanding terbalik kuadrat jarak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sumber titik 3D memancarkan udara inkompresibel sebesar $Q = 0{,}10\text{ m}^3/\text{s}$. Pada $r = 0{,}50\text{ m}$, $v_r = 0{,}0318\text{ m/s}$, dan pada $r = 1{,}0\text{ m}$ turun menjadi seperempatnya yaitu $0{,}00796\text{ m/s}$. Latihan: bandingkan faktor penurunan tersebut dengan aliran sumber silinder 2D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan suku sudut $\theta, \phi$ penuh koordinat bola [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi transisi koordinat 2D ke 3D dan dipakai untuk pembandingan dengan aliran potensial planar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus peluruhan $1/r$ untuk aliran sumber tiga dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan aliran radial antar dua cakram sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung profil kecepatan rata-rata radial pada bantalan udara hidrostatik atau celah dua piringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan variasi kecepatan radial $V_r(r)$ serta percepatan konvektif radial pada celah cakram sejajar.</p>
  <h4>Poin bahasan</h4><p>Geometri dua piringan berjarak $h$ dengan suplai pusat $Q$; luas keliling $A(r) = 2\pi r h$; perlambatan fluida saat bergerak ke arah luar ($a_r = V_r \mathrm{d}V_r/\mathrm{d}r &lt; 0$) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_r(r) = \frac{Q}{2\pi r h}$, $a_r(r) = -\frac{Q^2}{4\pi^2 h^2 r^3}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung luas selubung silinder di jari-jari $r$: $A = 2\pi r h$; (2) tentukan $V_r = Q/(2\pi r h)$; (3) turunkan terhadap $r$ untuk menghitung percepatan konvektif radial [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Air $Q = 0{,}0010\text{ m}^3/\text{s}$ mengalir ke luar di antara dua cakram berjarak $h = 0{,}005\text{ m}$. Pada $r = 0{,}05\text{ m}$, diperoleh $V_r = 0{,}6366\text{ m/s}$ dan $a_r = -8{,}106\text{ m/s}^2$ (perlambatan). Latihan: hitung $V_r$ dan $a_r$ pada $r = 0{,}10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan rata-rata celah mengabaikan profil parabolik viskos di sepanjang tinggi $h$ [S4].</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep percepatan konvektif (Bab 3B) dan koordinat silinder (Bab 13A).</p>
  <h4>Kesalahan umum</h4><p>Mengira percepatan radial $a_r$ nol pada aliran tunak di antara dua cakram sejajar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Syarat Batas Kinematik pada Permukaan Padat dan Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan aturan fisis yang harus dipenuhi vektor kecepatan di batas domain aliran.</p>
  <details>
  <summary><h3>A. Syarat tanpa slip (no-slip) dan tanpa tembus (impermeability)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kecepatan fluida pada dinding padat diam maupun bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kedua syarat batas kecepatan pada dinding padat dan menjelaskan perbedaan antara fluida viskos dan model ideal.</p>
  <h4>Poin bahasan</h4><p>Syarat tanpa tembus $V_n = V_{\text{dinding}, n}$ (berlaku selalu untuk viskos maupun ideal); syarat tanpa slip $V_t = V_{\text{dinding}, t}$ (berlaku untuk fluida viskos kontinu) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{V}|_{\text{dinding}} = \mathbf{V}_{\text{dinding}}$ (viskos); $(\mathbf{V} - \mathbf{V}_{\text{dinding}}) \cdot \mathbf{n} = 0$ (ideal/inviscid) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) identifikasi kecepatan lokal dinding padat; (2) bila memodelkan fluida nyata viskos, samakan seluruh komponen kecepatan; (3) bila memodelkan aliran potensial ideal, terapkan hanya komponen normal [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dinding pipa diam, $u(r=R) = 0$ dan $v_r(r=R) = 0$. Pada aliran Couette dengan pelat atas bergerak $U = 2{,}0\text{ m/s}$, syarat batasnya $u(0) = 0$ dan $u(h) = 2{,}0\text{ m/s}$. Latihan: tuliskan syarat batas pada dinding silinder berputar jari-jari $R$ dengan kecepatan sudut $\omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek slip gas terjarangkan pada bilangan Knudsen tinggi ($Kn &gt; 0{,}01$) [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan pada penentuan fungsi integrasi Bab 12D dan syarat batas aliran potensial Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat tanpa slip ke model aliran potensial tak viskos sehingga menimbulkan kontradiksi matematis.</p>
  </details>
  <details>
  <summary><h3>B. Syarat batas kinematik permukaan bebas</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan aturan bahwa partikel fluida di permukaan air tidak boleh meninggalkan permukaan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan syarat batas kinematik permukaan bebas $z = \eta(x, y, t)$ menggunakan turunan material.</p>
  <h4>Poin bahasan</h4><p>Representasi permukaan gelombang/bebas sebagai fungsi $F(x, y, z, t) = z - \eta(x, y, t) = 0$; hubungan kecepatan vertikal $w$ terhadap laju kenaikan lokal $\partial \eta/\partial t$ dan kemiringan gelombang [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{D}(z - \eta)}{\mathrm{D}t} = 0 \Rightarrow w = \frac{\partial \eta}{\partial t} + u\frac{\partial \eta}{\partial x} + v\frac{\partial \eta}{\partial y}$ di $z = \eta$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) tulis fungsi permukaan $F = z - \eta$; (2) evaluasi $\mathrm{D}F/\mathrm{D}t = 0$; (3) pada permukaan tunak datar ($\partial\eta/\partial t = 0$, $\nabla\eta = 0$), diperoleh $w = 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk permukaan air laut yang berosilasi tanpa kecepatan horizontal ($u = v = 0$), kecepatan vertikal partikel air tepat di permukaan sama dengan laju naik-turun muka air $w = \partial\eta/\partial t$. Latihan: tuliskan bentuk linear untuk gelombang kecil di mana suku non-linier $u\,\partial\eta/\partial x$ diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas syarat batas dinamik tekanan $p = p_{\text{atm}}$ atau tegangan permukaan kapiler [S2].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali operator turunan material (Bab 3A) pada batas fluida-udara.</p>
  <h4>Kesalahan umum</h4><p>Mengira $w = 0$ selalu berlaku di permukaan bebas meskipun ada gelombang yang merambat.</p>
  </details>
  <details>
  <summary><h3>C. Syarat simetri dan garis tengah saluran</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bidang simetri geometris untuk memperkecil domain analisis menjadi setengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan syarat kecepatan normal nol dan gradien kecepatan tangensial nol pada bidang simetri.</p>
  <h4>Poin bahasan</h4><p>Mengapa tidak ada aliran menembus sumbu tengah pipa ($v_r = 0$); mengapa gradien kecepatan mencapai titik ekstrem di sumbu ($\partial v_z/\partial r = 0$); efisiensi komputasi CFD [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_n = 0$ dan $\frac{\partial V_t}{\partial n} = 0$ di sepanjang bidang simetri [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) periksa simetri geometri dan simetri beban aliran; (2) tempatkan garis simetri sebagai batas domain; (3) terapkan nol kecepatan normal dan nol gradien normal kecepatan tangensial [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada profil laminar pipa bundar $u(r) = u_{\max}(1 - r^2/R^2)$, di sumbu tengah $r = 0$ diperoleh $\mathrm{d}u/\mathrm{d}r = -2u_{\max} r/R^2|_{r=0} = 0$. Latihan: jelaskan mengapa bidang tengah di belakang silinder tidak selalu simetris saat terjadi pusaran Karman.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bila medan aliran itu sendiri juga simetris (bukan sekadar geometrinya) [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menyederhanakan analisis pipa (Bab 13B) dan domain simulasi CFD (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat $V_t = 0$ (dinding padat) pada sumbu simetri saluran terbuka atau pipa.</p>
  </details>
  <details>
  <summary><h3>D. Syarat batas jauh (far-field) pada aliran eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan perilaku kecepatan jauh dari benda seperti sayap pesawat atau pilar jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat batas aliran seragam tak terganggu ($U_\infty$) pada jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>free-stream velocity</em> $U_\infty$; syarat bahwa gangguan benda meluruh menuju nol pada $r \to \infty$; penerapannya pada silinder di aliran potensial [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lim_{r \to \infty} \mathbf{V}(r, \theta) = U_\infty \mathbf{i}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) tetapkan sumbu $x$ sejajar aliran datang; (2) nyatakan kecepatan jauh sebagai $u \to U_\infty$ dan $v \to 0$; (3) gunakan syarat ini untuk mengunci konstanta fungsi arus dan potensial kecepatan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran potensial melewati silinder berjari-jari $a$, komponen radial $v_r = U_\infty(1 - a^2/r^2)\cos\theta$ otomatis menuju $U_\infty \cos\theta$ saat $r \gg a$. Latihan: hitung galat relatif kecepatan terhadap $U_\infty$ pada jarak $r = 5a$ di sumbu $\theta = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk domain eksternal tak terbatas tanpa gangguan dinding terowongan angin dekat [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas wajib saat menyelesaikan kasus silinder di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan domain batas jauh terlalu dekat dengan benda sehingga mendistorsi kecepatan di sekitar silinder.</p>
  </details>
  <details>
  <summary><h3>E. Syarat batas antar-muka dua fluida tak bercampur</h3></summary>
  <p><strong>Catatan:</strong> Memahami kontinuitas kecepatan pada bidang batas antara dua lapisan cairan seperti minyak dan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan syarat kinematik kontinuitas kecepatan di batas antar-lapisan fluida immiscible.</p>
  <h4>Poin bahasan</h4><p>Kesamaan vektor kecepatan di kedua sisi batas ($\mathbf{V}_1 = \mathbf{V}_2$) agar tidak terjadi celah atau sobekan fluida; aplikasi pada pelapisan film tipis dan aliran stratifikasi minyak-air [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$u_1(y_i) = u_2(y_i)$ dan $v_1(y_i) = v_2(y_i)$ di posisi antar-muka $y = y_i$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan koordinat batas antar-muka $y_i$; (2) samakan kecepatan cairan 1 dan cairan 2 di $y_i$; (3) kombinasikan dengan syarat tegangan geser bila profil kecepatan penuh dicari [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika minyak (atas) dan air (bawah) mengalir berlapis di celah datar dengan antarmuka di $y = h_1$, kecepatan air tepat di $y = h_1^-$ harus sama dengan kecepatan minyak tepat di $y = h_1^+$. Latihan: mengapa kemiringan gradien $\mathrm{d}u/\mathrm{d}y$ berbeda di kedua sisi antarmuka jika viskositasnya berbeda?</p>
  <h4>Batas Cakupan</h4><p>Syarat dinamik kontinuitas tegangan geser dibahas dalam buku dinamika fluida viskos [S4].</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian syarat batas pada Bab 14 sebelum masuk ke topik lanjutan kecepatan relatif dan fungsi arus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua fluida berbeda boleh meluncur dengan kecepatan berbeda di antarmuka tanpa slip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kinematika Aliran Relatif dan Kerangka Acuan Bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu transformasi kecepatan dan garis arus ketika pengamat ikut bergerak bersama benda atau kendaraan.</p>
  <details>
  <summary><h3>A. Transformasi Galilean untuk medan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengamatan aliran tak tunak (benda melaju di fluida diam) menjadi aliran tunak (benda diam ditiup angin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan transformasi kecepatan Galilean untuk menyederhanakan analisis aliran di sekitar kendaraan dan kapal.</p>
  <h4>Poin bahasan</h4><p>Prinsip relativitas kinematik Newtonian; perbandingan pengamat di tanah (fluida diam, mobil melaju) versus pengamat di dalam mobil (mobil diam, udara mengalir $U_\infty$); transformasi pada terowongan angin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{V}_{\text{rel}} = \mathbf{V}_{\text{abs}} - \mathbf{V}_{\text{objek}}$ ($\text{m/s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: (1) tetapkan kerangka acuan absolut (tanah); (2) tentukan vektor kecepatan translasi objek konstan $\mathbf{V}_{\text{objek}}$; (3) kurangkan $\mathbf{V}_{\text{objek}}$ dari medan absolut untuk memperoleh aliran relatif yang tunak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pesawat melaju ke barat pada $V_p = 200\text{ m/s}$ di udara tenang ($V_{\text{abs}} = 0$); bagi pengamat di sayap, udara datang dari barat ke timur pada $V_{\text{rel}} = 200\text{ m/s}$. Jika ada angin haluan $20\text{ m/s}$, $V_{\text{rel}} = 220\text{ m/s}$. Latihan: hitung $V_{\text{rel}}$ jika ada angin belakang (<em>tailwind</em>) $15\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kecepatan translasi konstan (kerangka inersia) dan kecepatan jauh di bawah laju cahaya [S1].</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep pengujian terowongan angin dan analisis CV bergerak pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan kecepatan absolut dan kecepatan relatif dalam satu persamaan fluks volume kendali.</p>
  </details>
  <details>
  <summary><h3>B. Perubahan pola garis arus antar-kerangka acuan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bentuk garis arus bergantung pada kerangka acuan pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan bentuk garis arus di sekitar silinder saat diamati dari tanah versus dari silinder itu sendiri.</p>
  <h4>Poin bahasan</h4><p>Invariansi percepatan pada kerangka inersia versus non-invariansi kecepatan dan garis arus; transisi dari aliran tak tunak berpusar di tanah menjadi aliran tunak simetris pada kerangka benda [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\left(\frac{\mathrm{d}y}{\mathrm{d}x}\right)_{\text{rel}} = \frac{v - V_{0y}}{u - V_{0x}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung komponen kecepatan relatif $(u_r, v_r)$; (2) terapkan persamaan garis arus pada komponen relatif tersebut; (3) bandingkan dengan pola pada kerangka diam [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika silinder ditarik lurus melalui air tenang, bagi pengamat di tepi kolam partikel air tampak berputar membentuk lingkaran tak tunak; bagi kamera yang ikut bergerak bersama silinder, garis arus membelah simetris mengelilingi silinder secara tunak. Latihan: mengapa percepatan partikel di kedua kerangka tetap bernilai sama?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas translasi seragam tanpa rotasi kerangka acuan [S2].</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman visualisasi aliran Bab 4 dengan perspektif kerangka bergerak.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk garis arus merupakan sifat mutlak yang tidak berubah saat pengamat ikut bergerak.</p>
  </details>
  <details>
  <summary><h3>C. Kinematika kecepatan relatif pada aliran masuk saluran bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung debit efektif yang ditangkap corong udara atau sekop air kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan debit relatif dan sudut masuk aliran pada corong (<em>intake</em>) yang bergerak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara kecepatan udara di atmosfer dan kecepatan relatif memasuki mulut saluran; penjumlahan vektor kecepatan kendaraan dan angin silang (<em>crosswind</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{rel}} = (\mathbf{V}_{\text{rel}} \cdot \mathbf{n}_{\text{in}}) A_{\text{in}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung $\mathbf{V}_{\text{rel}} = \mathbf{V}_{\text{angin}} - \mathbf{V}_{\text{kendaraan}}$; (2) ambil komponen yang tegak lurus luas mulut saluran $A_{\text{in}}$; (3) kalikan dengan $A_{\text{in}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Corong udara berluas $A_{\text{in}} = 0{,}040\text{ m}^2$ pada mobil yang melaju $25\text{ m/s}$ menghadapi angin silang $5\text{ m/s}$ (tegak lurus arah gerak). Kecepatan relatif masuk tegak lurus corong tetap $25\text{ m/s}$ sehingga $Q_{\text{rel}} = 1{,}00\text{ m}^3/\text{s}$, dengan sudut serang relatif $\arctan(5/25) = 11{,}31^\circ$. Latihan: hitung $Q_{\text{rel}}$ bila corong dimiringkan $30^\circ$ dari arah maju.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek penyumbatan (<em>spillage</em>) akibat tekanan balik mesin di dalam saluran [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7C dan 15A ke perancangan saluran masuk mesin dan pendinginan radiator.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan magnitudo total kecepatan relatif $|\mathbf{V}_{\text{rel}}|$ alih-alih komponen tegak lurus mulut saluran.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar segitiga kecepatan pada sudu bergerak (1D)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penguraian vektor kecepatan absolut, relatif, dan keliling sudu untuk turbomesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan menghitung segitiga kecepatan masuk sederhana pada sudu pompa atau turbin.</p>
  <h4>Poin bahasan</h4><p>Hubungan dasar $\mathbf{V} = \mathbf{W} + \mathbf{U}$; makna masing-masing vektor (kecepatan absolut fluida $\mathbf{V}$, relatif terhadap sudu $\mathbf{W}$, dan keliling sudu $\mathbf{U} = \omega r$) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{V} = \mathbf{W} + \mathbf{U}$, dengan $U = \omega r$ ($\text{m/s}$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung kecepatan keliling sudu $U = \omega r$; (2) gambarkan vektor $\mathbf{V}$ dari nosel/inlet; (3) kurangkan $\mathbf{U}$ secara vektor untuk memperoleh sudut dan magnitudo kecepatan relatif $\mathbf{W}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jet air masuk aksial/radial dengan $V = 20\text{ m/s}$ pada sudu yang bergerak searah $U = 8\text{ m/s}$ menghasilkan kecepatan relatif $W = 12\text{ m/s}$. Jika jet miring $30^\circ$ terhadap arah gerak sudu, $W_x = 20\cos 30^\circ - 8 = 9{,}32\text{ m/s}$ dan $W_y = 10\text{ m/s}$. Latihan: hitung magnitudo $|\mathbf{W}|$ dan sudut relatifnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kinematika segitiga kecepatan dasar; perhitungan torsi dan daya Euler dibahas pada buku turbomesin [S3].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan terapan antara kinematika aliran relatif (Buku 03) dan analisis pompa/turbin.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan skalar kecepatan $V$ dan $U$ secara langsung tanpa menguraikan komponen arah.</p>
  </details>
  <details>
  <summary><h3>E. Aliran angin terhadap kapal dan layang-layang (apparent wind)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan segitiga kecepatan untuk menghitung arah dan kecepatan angin semu pada kendaraan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar serta sudut angin semu akibat gabungan kecepatan gerak kapal dan angin sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>true wind</em> versus <em>apparent wind</em>; mengapa perahu layar dapat merasakan angin lebih kencang dan lebih dari arah haluan saat melaju cepat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{V}_{\text{app}} = \mathbf{V}_{\text{true}} - \mathbf{V}_{\text{kapal}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan sumbu $+y$ searah gerak kapal; (2) nyatakan komponen $x, y$ dari angin sejati; (3) kurangkan kecepatan kapal dari komponen $y$ untuk memperoleh $\mathbf{V}_{\text{app}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal melaju ke utara $10\text{ m/s}$ sementara angin sejati bertiup dari timur ke barat sebesar $10\text{ m/s}$. Bagi kapal, angin semu datang dari arah timur laut pada sudut $45^\circ$ dengan kecepatan $|\mathbf{V}_{\text{app}}| = \sqrt{10^2 + 10^2} = 14{,}14\text{ m/s}$. Latihan: hitung angin semu jika kapal berbalik arah ke selatan pada kecepatan sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gaya hambat atau gaya angkat layar kapal [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan aplikasi keseharian transformasi Galilean sebelum masuk ke analisis dimensi kinematik (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda vektor angin (memakai arah 'asal angin' alih-alih arah 'menuju ke mana udara bergerak').</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Homogenitas Dimensi dan Parameter Kinematika Tak Berdimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan ketepatan satuan dan memperkenalkan bilangan tak berdimensi kinematika yang sering muncul dalam analisis aliran.</p>
  <details>
  <summary><h3>A. Pemeriksaan homogenitas dimensi persamaan kinematika</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa setiap suku dalam persamaan mekanika fluida memiliki dimensi dasar yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa konsistensi dimensi MLT ($M, L, T$) untuk percepatan, vortisitas, sirkulasi, debit, dan fluks massa.</p>
  <h4>Poin bahasan</h4><p>Tiga dimensi dasar mekanika fluida ($M, L, T$); metode verifikasi suku-per-suku; deteksi cepat kesalahan aljabar atau kehilangan faktor $r$ maupun $t$ dalam penurunan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi: $[V] = LT^{-1}$, $[a] = LT^{-2}$, $[\zeta] = T^{-1}$, $[\Gamma] = L^2 T^{-1}$, $[Q] = L^3 T^{-1}$, $[\dot{m}] = MT^{-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ganti setiap variabel dengan dimensi $M, L, T$; (2) sederhanakan pangkat tiap suku terpisah; (3) pastikan ruas kiri dan seluruh suku penjumlahan ruas kanan memiliki dimensi persis sama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan percepatan konvektif $a_x = u (\partial u/\partial x)$, dimensi ruas kanan adalah $(LT^{-1}) \cdot (LT^{-1}/L) = LT^{-2}$, identik dengan dimensi percepatan. Latihan: periksa homogenitas dimensi persamaan kontinuitas silinder $\frac{1}{r}\frac{\partial(r v_r)}{\partial r} + \frac{\partial v_z}{\partial z} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemeriksaan dimensi sistem MLT tanpa teorema Buckingham $\Pi$ penuh (dibahas di bab similitude lanjutan) [S1].</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai alat kendali mutu mandiri atas seluruh persamaan Bab 3 sampai Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira dimensi yang sama otomatis menjamin ketepatan konstanta numerik (misal faktor $\frac{1}{2}$ atau $2\pi$).</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Strouhal (St) pada aliran tak tunak periodik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perbandingan laju percepatan lokal terhadap percepatan konvektif pada aliran berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Strouhal untuk fenomena pelepasan pusaran Karman di belakang silinder.</p>
  <h4>Poin bahasan</h4><p>Definisi frekuensi pelepasan pusaran $f$ ($\text{Hz}$); arti $St \ll 1$ (kuasi-tunak) vs $St \sim 1$ (efek tak tunak dominan); nilai khas $St \approx 0{,}20$ untuk silinder bundar pada rentang $Re$ luas [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$St = \frac{f L}{V}$ (tak berdimensi), dengan $f$ frekuensi ($\text{s}^{-1}$), $L$ diameter/panjang karakteristik ($\text{m}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan panjang karakteristik $L$ (biasanya diameter silinder $D$); (2) masukkan kecepatan aliran datang $V$; (3) hitung $f = St \cdot V / D$ untuk memprediksi frekuensi getaran pusaran [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Angin bertiup $V = 10\text{ m/s}$ melewati kabel listrik berdiameter $D = 0{,}020\text{ m}$. Dengan $St = 0{,}20$, frekuensi pelepasan pusaran adalah $f = 0{,}20 \times 10 / 0{,}020 = 100\text{ Hz}$. Latihan: hitung frekuensi nyanyian angin pada tiang bendera $D = 0{,}10\text{ m}$ saat angin $15\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas resonansi struktural atau analisis kelelahan getaran kabel (lihat mekanika getaran) [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep aliran tak tunak (Bab 2A) dan percepatan lokal (Bab 3B) ke parameter industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari silinder alih-alih diameter saat menerapkan korelasi $St \approx 0{,}20$.</p>
  </details>
  <details>
  <summary><h3>C. Rasio laju aliran dan koefisien debit kinematik</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan debit aktual terhadap debit referensi geometris tanpa melibatkan gaya tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio kecepatan $V_2/V_1$ dan koefisien kecepatan profil rata-rata pada saluran.</p>
  <h4>Poin bahasan</h4><p>Pengertian rasio kontraksi luas $\beta = D_2/D_1$; hubungan rasio kecepatan $V_2/V_1 = 1/\beta^2$; rasio $V_{\text{avg}}/u_{\max}$ untuk berbagai profil aliran (laminar $0{,}50$, turbulen $\approx 0{,}82$–$0{,}87$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta = \frac{D_2}{D_1}$, $\frac{V_2}{V_1} = \frac{1}{\beta^2}$, $\alpha_v = \frac{V_{\text{avg}}}{u_{\max}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung rasio diameter $\beta$; (2) kuadratkan kebalikannya untuk mengetahui faktor percepatan aliran; (3) gunakan $\alpha_v$ untuk mengestimasi debit dari satu pengukuran kecepatan sumbu pipa [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor Pitot di pusat pipa bundar laminar membaca $u_{\max} = 2{,}0\text{ m/s}$, maka dengan $\alpha_v = 0{,}50$, kecepatan rata-rata langsung diperoleh $V_{\text{avg}} = 1{,}00\text{ m/s}$. Untuk $\beta = 0{,}50$, kecepatan di throat naik menjadi $1/0{,}25 = 4$ kali lipat. Latihan: hitung rasio kenaikan kecepatan jika $\beta = 0{,}40$.</p>
  <h4>Batas Cakupan</h4><p>Faktor koreksi energi kinetik ($\alpha$) dan momentum ($\beta_m$) dibahas di Buku 04 dan buku momentum [S1].</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perbandingan antar-desain nosel dan pipa yang telah dihitung di Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rasio $0{,}50$ pada pipa industri berbilangan Reynolds tinggi yang sebenarnya turbulen.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Froude dan relevansinya pada kinematika permukaan bebas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rasio kecepatan aliran terhadap cepat rambat gelombang permukaan gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Froude pada saluran terbuka dan membedakan aliran subkritis dari superkritis.</p>
  <h4>Poin bahasan</h4><p>Cepat rambat gelombang dangkal $c_w = \sqrt{gy}$; klasifikasi subkritis ($Fr &lt; 1$, gelombang dapat merambat ke hulu), kritis ($Fr = 1$), dan superkritis ($Fr &gt; 1$, aliran menyapu gelombang ke hilir) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Fr = \frac{V}{\sqrt{g y}}$ (tak berdimensi), dengan $y$ kedalaman air ($\text{m}$) dan $g = 9{,}81\text{ m/s}^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung kedalaman hidrolik $y$ (untuk saluran persegi panjang sama dengan kedalaman air); (2) hitung $c_w = \sqrt{gy}$; (3) bandingkan $V$ terhadap $c_w$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir pada saluran persegi dengan kedalaman $y = 1{,}0\text{ m}$ dan kecepatan $V = 2{,}0\text{ m/s}$, menghasilkan $c_w = 3{,}132\text{ m/s}$ dan $Fr = 0{,}639 &lt; 1$ (subkritis). Latihan: berapa kecepatan minimum agar aliran menjadi superkritis pada kedalaman yang sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan loncatan hidrolik (<em>hydraulic jump</em>) atau energi spesifik saluran terbuka [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian bilangan tak berdimensi kinematika bersama $Re$, $Ma$, dan $St$.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter saluran atau lebar saluran alih-alih kedalaman air $y$ dalam menghitung $Fr$.</p>
  </details>
  <details>
  <summary><h3>E. Penskalaan geometri model dan keserupaan kinematik</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat agar pola garis arus pada model uji skala kecil sebangun dengan prototipe penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat keserupaan geometris dan keserupaan kinematik pada pengujian terowongan angin atau saluran air.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio skala panjang $L_m/L_p$, rasio skala kecepatan $V_m/V_p$, dan rasio waktu $t_m/t_p$; mengapa sudut dan perbandingan panjang harus identik agar garis arus sebangun [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{L_m}{L_p} = \lambda_L$, $\frac{V_m}{V_p} = \lambda_V$, $\frac{t_m}{t_p} = \frac{\lambda_L}{\lambda_V}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan uji model: (1) pastikan seluruh rasio dimensi model = prototipe; (2) samakan bilangan tak berdimensi pengatur (misal $Re_m = Re_p$ untuk aliran dalam pipa/udara rendah); (3) hitung skala waktu untuk pengamatan pola aliran tak tunak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Model jembatan skala $1:20$ ($\lambda_L = 0{,}05$) diuji di terowongan angin agar memiliki bilangan Strouhal sama ($St_m = St_p$) dengan $V_m = 2V_p$; maka skala waktunya $t_m/t_p = 0{,}05/2 = 0{,}025$, artinya pusaran berosilasi $40$ kali lebih cepat pada model. Latihan: hitung kecepatan uji udara $V_m$ bila $Re_m = Re_p$ harus dipenuhi dengan fluida yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas keserupaan kinematik dasar tanpa penyesuaian gaya angkat/hambat penuh [S3].</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup dimensi kinematik sebelum masuk ke dua alat analitis utama: fungsi arus (Bab 17) dan potensial kecepatan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira keserupaan geometris saja sudah cukup menjamin keserupaan pola garis arus tanpa menyamakan bilangan $Re$, $Ma$, atau $Fr$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Fungsi Arus (Stream Function) untuk Aliran Dua Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi skalar $\psi$ yang secara otomatis memenuhi persamaan kontinuitas inkompresibel 2D.</p>
  <details>
  <summary><h3>A. Definisi fungsi arus Kartesius dan pemenuhan otomatis kontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan komponen kecepatan $(u, v)$ ke turunan parsial satu fungsi skalar $\psi(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hubungan $u, v$ dari $\psi$ serta membuktikan bahwa $\psi$ selalu memenuhi kontinuitas inkompresibel 2D.</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda standar $u = \partial\psi/\partial y$, $v = -\partial\psi/\partial x$; bukti otomatis $u_x + v_y = \psi_{xy} - \psi_{yx} = 0$ untuk fungsi mulus; sifat bahwa fungsi arus tetap berlaku pada aliran rotasional sekalipun [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$u = \frac{\partial \psi}{\partial y}$, $v = -\frac{\partial \psi}{\partial x}$ ($\psi$ bersatuan $\text{m}^2/\text{s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji apakah aliran 2D inkompresibel; (2) peroleh $u = \psi_y$ dan $v = -\psi_x$ jika $\psi$ diketahui; (3) perhatikan bahwa $\psi$ tidak mengharuskan aliran tak rotasional [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\psi = 2Axy$ dengan $A = 3\text{ s}^{-1}$, diperoleh $u = 6x$ dan $v = -6y$. Pemeriksaan kontinuitas memberikan $\partial u/\partial x + \partial v/\partial y = 6 - 6 = 0$. Latihan: tentukan $u$ dan $v$ untuk fungsi arus $\psi = U y + m\theta/(2\pi)$ (gunakan koordinat silinder di Bab 17D).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran inkompresibel 2D planar (atau aksisimetrik Stokes dalam bentuk berbeda) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap langsung persamaan garis arus (Bab 4A) dan pasangan harmonik potensial kecepatan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menulis $v = +\partial\psi/\partial x$ tanpa tanda minus sehingga gagal memenuhi kontinuitas.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta fungsi arus pada garis arus dan perhitungan debit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kurva $\psi = \text{konstan}$ adalah garis arus dan selisih $\Delta\psi$ sama dengan debit per satuan lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit aliran di antara dua garis arus secara langsung melalui selisih nilai $\psi$.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\mathrm{d}\psi = -v\,\mathrm{d}x + u\,\mathrm{d}y = 0$ di sepanjang garis arus; interpretasi fisis $\Delta\psi = \psi_2 - \psi_1 = q$ ($\text{m}^2/\text{s}$); penentuan arah aliran melalui aturan nilai $\psi$ lebih besar di sebelah kiri [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$q = \psi_2 - \psi_1$ ($\text{m}^2/\text{s}$), $Q = b(\psi_2 - \psi_1)$ ($\text{m}^3/\text{s}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) evaluasi $\psi$ di titik pada garis arus pertama dan kedua; (2) kurangkan untuk memperoleh debit per satuan lebar $q$; (3) kalikan lebar saluran $b$ bila diminta debit total $Q$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\psi = 6xy$ ($A = 3\text{ s}^{-1}$), nilai di titik $(0{,}5, 0{,}25)\text{ m}$ adalah $\psi_1 = 0{,}75\text{ m}^2/\text{s}$ dan di $(1{,}0, 0{,}5)\text{ m}$ adalah $\psi_2 = 3{,}00\text{ m}^2/\text{s}$, sehingga debit per satuan lebar di antara kedua garis arus tersebut adalah $q = 2{,}25\text{ m}^2/\text{s}$. Latihan: hitung debit total bila kedalaman saluran tegak lurus bidang adalah $b = 0{,}40\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan gaya tekanan antar-garis arus (membutuhkan persamaan Bernoulli, Buku 04) [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep debit per satuan lebar (Bab 8E) dengan garis arus (Bab 4A).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai $\psi$ sendiri memiliki arti fisik mutlak, padahal hanya selisih $\Delta\psi$ yang bermakna fisis.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan fungsi arus dari medan kecepatan yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan komponen $(u, v)$ untuk merekonstruksi ekspresi analitis $\psi(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari $\psi(x, y)$ secara sistematis dari sembarang medan kecepatan 2D inkompresibel.</p>
  <h4>Poin bahasan</h4><p>Langkah integrasi ganda parsial terhadap $y$ dan $x$; penyamaan fungsi sembarang $f(x)$ dan $g(y)$; penetapan konstanta $C = 0$ pada titik acuan/dinding padat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi(x, y) = \int u\,\mathrm{d}y + f(x) = -\int v\,\mathrm{d}x + g(y)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji dulu bahwa $u_x + v_y = 0$; (2) integrasikan $u$ terhadap $y$ dan tambahkan $f(x)$; (3) turunkan hasil terhadap $x$ lalu samakan dengan $-v$ untuk menemukan $f'(x)$; (4) integrasikan $f'(x)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $u = 2x$ dan $v = -2y$, integrasi $u$ terhadap $y$ memberi $\psi = 2xy + f(x)$. Turunan $-\partial\psi/\partial x = -2y - f'(x)$ disamakan dengan $v = -2y$ memberi $f'(x) = 0 \Rightarrow \psi = 2xy + C$. Latihan: cari $\psi(x, y)$ untuk aliran Couette $u = 400y$, $v = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup aliran tunak/instan 2D inkompresibel [S1].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode integrasi serupa Bab 12D untuk menghasilkan fungsi arus analitis.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji syarat $u_x + v_y = 0$ terlebih dahulu sehingga kedua hasil integrasi tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi arus dalam koordinat silinder (r, theta)</h3></summary>
  <p><strong>Catatan:</strong> Mengungkapkan komponen radial dan tangensial dalam turunan fungsi arus polar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kecepatan $(v_r, v_\theta)$ dari fungsi arus polar untuk aliran sumber, pusaran, dan silinder.</p>
  <h4>Poin bahasan</h4><p>Definisi $v_r = \frac{1}{r}\frac{\partial\psi}{\partial\theta}$ dan $v_\theta = -\frac{\partial\psi}{\partial r}$; kemudahan memodelkan geometri melingkar seperti pusaran bebas dan sumber titik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$v_r = \frac{1}{r}\frac{\partial \psi}{\partial \theta}$, $v_\theta = -\frac{\partial \psi}{\partial r}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan apakah aliran 2D inkompresibel dalam koordinat polar; (2) hitung turunan $\psi$ terhadap $\theta$ dan bagi $r$ untuk $v_r$; (3) hitung negatif turunan terhadap $r$ untuk $v_\theta$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pusaran bebas $\psi = -\frac{\Gamma}{2\pi}\ln r$ menghasilkan $v_r = 0$ dan $v_\theta = \frac{\Gamma}{2\pi r}$. Sumber titik 2D $\psi = \frac{q}{2\pi}\theta$ menghasilkan $v_r = \frac{q}{2\pi r}$ dan $v_\theta = 0$. Latihan: hitung $v_r$ dan $v_\theta$ untuk aliran seragam $\psi = U r \sin\theta$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fungsi arus Stokes aksisimetrik $(r, z)$ pada bola 3D [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi superposisi aliran potensial di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $1/r$ saat menghitung $v_r = \frac{1}{r}\frac{\partial\psi}{\partial\theta}$.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi arus sebagai syarat batas dan alat visualisasi teknik</h3></summary>
  <p><strong>Catatan:</strong> Memahami keuntungan menetapkan $\psi = 0$ pada permukaan benda padat atau dinding saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa permukaan benda kedap selalu dapat diwakili oleh satu kontur fungsi arus konstan.</p>
  <h4>Poin bahasan</h4><p>Interpretasi garis $\psi = 0$ sebagai dinding padat karena tidak ada aliran melintasi garis arus; pembuatan grafik kontur $\psi$ dengan selang $\Delta\psi$ seragam agar kerapatan garis mencerminkan laju aliran [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada benda padat: $\psi(x, y)|_{\text{benda}} = \text{konstan}$ (umumnya $0$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur visualisasi: (1) hitung $\psi$ pada kisi titik $(x, y)$; (2) plot kontur dengan jarak nilai $\Delta\psi$ tetap; (3) wilayah dengan garis arus paling rapat adalah lokasi kecepatan tertinggi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran sudut stagnasi $\psi = 6xy$, kedua sumbu koordinat ($x = 0$ dan $y = 0$) memiliki $\psi = 0$, sehingga keduanya sekaligus dapat berperan sebagai dua dinding siku tempat aliran menabrak dan membelok mulus. Latihan: tunjukkan bahwa lingkaran $r = a$ memiliki nilai $\psi = 0$ pada fungsi arus silinder $\psi = U(r - a^2/r)\sin\theta$.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi ini tidak menampilkan lapisan batas tipis atau pemisahan aliran di belakang benda [S1].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus menuju fungsi potensial kecepatan dan superposisi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kontur fungsi arus dengan jarak $\Delta\psi$ tidak seragam lalu menyimpulkan kecepatan tertinggi dari jarak garisnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Potensial Kecepatan dan Pengantar Aliran Potensial 2D</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi potensial kecepatan $\phi$ untuk aliran tak rotasional dan penggabungan aliran dasar.</p>
  <details>
  <summary><h3>A. Definisi potensial kecepatan dan syarat tak rotasional</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan medan kecepatan ke gradien satu fungsi skalar $\phi$ khusus untuk aliran tak rotasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan komponen kecepatan dari $\phi$ dan membuktikan syarat tak rotasional $\nabla \times \mathbf{V} = \mathbf{0}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathbf{V} = \nabla\phi$ ($u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$); bukti identitas vektor $\nabla \times (\nabla \phi) \equiv \mathbf{0}$; syarat eksistensi potensial adalah aliran tak rotasional [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$u = \frac{\partial \phi}{\partial x}$, $v = \frac{\partial \phi}{\partial y}$, atau $v_r = \frac{\partial \phi}{\partial r}$, $v_\theta = \frac{1}{r}\frac{\partial \phi}{\partial \theta}$ ($\phi$ bersatuan $\text{m}^2/\text{s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji apakah vortisitas $\nabla \times \mathbf{V} = \mathbf{0}$; (2) jika ya, integrasikan $u$ terhadap $x$ dan $v$ terhadap $y$ untuk memperoleh $\phi$; (3) ingat bahwa potensial dapat berlaku untuk aliran kompresibel sekalipun selama tak rotasional [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\phi = A(x^2 - y^2)$ dengan $A = 3\text{ s}^{-1}$, diperoleh $u = 6x$ dan $v = -6y$. Di titik $(0{,}5, 0{,}25)\text{ m}$ diperoleh $u = 3{,}00\text{ m/s}$ dan $v = -1{,}50\text{ m/s}$; beda potensial terhadap titik $(1{,}0, 0{,}5)\text{ m}$ adalah $\Delta\phi = 1{,}6875\text{ m}^2/\text{s}$. Latihan: buktikan $\zeta_z = 0$ untuk fungsi potensial tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat digunakan pada aliran rotasional (seperti aliran Couette atau pusaran paksa) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pelengkap fungsi arus (Bab 17) dalam menyusun persamaan Laplace di Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari fungsi potensial kecepatan $\phi$ untuk aliran laminar pipa Poiseuille yang bersifat rotasional.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Laplace dan ortogonalitas garis arus-ekipotensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa $\phi$ dan $\psi$ memenuhi persamaan Laplace dan garis konturnya selalu saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat harmonik $\nabla^2\phi = 0$ dan $\nabla^2\psi = 0$ serta menggambar jaring aliran (<em>flow net</em>).</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathbf{V} = \nabla\phi$ ke kontinuitas inkompresibel menghasilkan $\nabla^2\phi = 0$; substitusi $\psi$ ke syarat tak rotasional menghasilkan $\nabla^2\psi = 0$; persamaan Cauchy-Riemann dan bukti perkalian kemiringan $(m_\psi)(m_\phi) = -1$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial^2 \phi}{\partial x^2} + \frac{\partial^2 \phi}{\partial y^2} = 0$, $\frac{\partial^2 \psi}{\partial x^2} + \frac{\partial^2 \psi}{\partial y^2} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) hitung turunan kedua $\phi_{xx} + \phi_{yy}$; (2) periksa Cauchy-Riemann $\phi_x = \psi_y$ dan $\phi_y = -\psi_x$; (3) verifikasi bahwa kemiringan garis $\psi = \text{konst}$ dan $\phi = \text{konst}$ saling negatif kebalikan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan $\phi = 3(x^2 - y^2)$ dan $\psi = 6xy$ memenuhi $\phi_{xx} + \phi_{yy} = 6 - 6 = 0$ dan $\psi_{xx} + \psi_{yy} = 0$. Di $(1, 1)\text{ m}$, kemiringan garis arus adalah $-1$ dan garis ekipotensial adalah $+1$ (hasil kali $-1$, tegak lurus). Latihan: verifikasi Cauchy-Riemann untuk sumber titik 2D.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup aliran 2D inkompresibel dan tak rotasional tanpa transformasi konformal kompleks [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontinuitas diferensial (Bab 12C) dan vortisitas nol (Bab 6E) dalam satu persamaan linear.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan Laplace tetap berlaku jika fluida bersifat rotasional.</p>
  </details>
  <details>
  <summary><h3>C. Empat aliran potensial elementer (seragam, sumber, sink, pusaran)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan blok pembangun linier yang dapat dijumlahkan untuk memodelkan bentuk aliran kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan pasangan $\phi$ dan $\psi$ untuk keempat aliran elementer dan mengenali pola konturnya.</p>
  <h4>Poin bahasan</h4><p>Aliran seragam ($\phi = U r\cos\theta$, $\psi = U r\sin\theta$); sumber/sink 2D ($\phi = \pm\frac{q}{2\pi}\ln r$, $\psi = \pm\frac{q}{2\pi}\theta$); pusaran bebas ($\phi = \frac{\Gamma}{2\pi}\theta$, $\psi = -\frac{\Gamma}{2\pi}\ln r$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan sumber $q$ ($\text{m}^2/\text{s}$, positif = sumber, negatif = sink) dan sirkulasi $\Gamma$ ($\text{m}^2/\text{s}$, positif = berlawanan jarum jam) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi elemen yang sesuai bentuk batas yang diinginkan; (2) tuliskan masing-masing $\phi_i$ dan $\psi_i$; (3) jumlahkan secara aljabar berdasarkan linearitas persamaan Laplace (prinsip superposisi) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sumber 2D berkekuatan $q = 6{,}2832\text{ m}^2/\text{s}$, kecepatan radial di $r = 1{,}0\text{ m}$ adalah $v_r = 1{,}00\text{ m/s}$, dan total debit per satuan lebar yang melintasi lingkaran mana pun mengelilingi titik asal adalah tepat $6{,}2832\text{ m}^2/\text{s}$. Latihan: tuliskan fungsi arus gabungan sumber $q$ dan pusaran bebas $\Gamma$ (aliran spiral).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek singularitas kecepatan tak terhingga tepat di titik asal $r = 0$ [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi superposisi aliran di sekitar silinder pada Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan posisi $\ln r$ dan $\theta$ antara sumber titik dan pusaran bebas.</p>
  </details>
  <details>
  <summary><h3>D. Superposisi aliran: aliran seragam melewati silinder diam</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan aliran seragam dan doublet untuk menghasilkan pola aliran ideal mengelilingi silinder bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi kecepatan permukaan silinder $v_\theta(a, \theta)$ dan menemukan lokasi titik stagnasi.</p>
  <h4>Poin bahasan</h4><p>Pengertian doublet (limit sumber-sink berdekatan); fungsi arus total $\psi = U(r - a^2/r)\sin\theta$; lokasi titik stagnasi di $\theta = 0$ dan $\pi$; kecepatan maksimum $2U$ di puncak dan dasar silinder ($\theta = \pi/2, 3\pi/2$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$v_r(r,\theta) = U\left(1 - \frac{a^2}{r^2}\right)\cos\theta$, $v_\theta(r,\theta) = -U\left(1 + \frac{a^2}{r^2}\right)\sin\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) substitusikan $r = a$ untuk melihat kecepatan tepat di dinding silinder; (2) periksa $v_r(a, \theta) = 0$ (syarat tanpa tembus); (3) cari $\theta$ saat $v_\theta = 0$ (stagnasi) dan maksimum [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran udara seragam $U = 10\text{ m/s}$ melewati silinder berjari-jari $a = 0{,}20\text{ m}$ menghasilkan kecepatan puncak $2U = 20\text{ m/s}$ di $\theta = 90^\circ$ dan $270^\circ$ serta kecepatan nol di titik stagnasi $\theta = 0^\circ$ dan $180^\circ$. Latihan: hitung $v_r$ dan $v_\theta$ di titik $(r = 2a, \theta = 45^\circ)$.</p>
  <h4>Batas Cakupan</h4><p>Paradoks d'Alembert (gaya hambat nol) dan prediksi tekanan permukaan dibahas pada Buku 04 / dinamika fluida [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep syarat batas jauh (Bab 14D), fungsi arus (Bab 17D), dan aliran dasar (Bab 18C).</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan di puncak silinder sama dengan $U$ alih-alih $2U$ pada model potensial.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan model aliran potensial pada fluida nyata</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas keberlakuan fisik model ideal dibanding aliran viskos di sekitar benda tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tiga area di mana model aliran potensial tidak akurat untuk memprediksi kinematika aliran nyata.</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan menangkap syarat tanpa slip (lapisan batas tipis), kegagalan memprediksi separasi aliran dan jejak turbulen (<em>wake</em>) di sisi belakang silinder, serta tidak adanya hambatan gesek atau bentuk [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah valid: di luar lapisan batas dan sebelum titik separasi (sisi depan benda ramping/aerofoil) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi teknik: (1) periksa apakah benda ramping (sayap) atau tumpul (silinder/pelat tegak); (2) pastikan $Re$ cukup tinggi agar lapisan batas tipis; (3) batasi pemakaian aliran potensial untuk estimasi kecepatan luar dan sudut aliran depan saja [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder bundar di aliran nyata ($Re = 10^5$), pemisahan aliran terjadi di sekitar $\theta \approx 82^\circ$ dari titik stagnasi depan sehingga pola garis arus simetris potensial di sisi belakang ($90^\circ$–$180^\circ$) sama sekali gagal menggambarkan jejak pusaran turbulen. Latihan: sebutkan dua komponen mesin di mana aliran potensial sangat akurat di sisi masuknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teori lapisan batas Prandtl atau sudut separasi laminer/turbulen [S3].</p>
  <h4>Keterkaitan</h4><p>Menutup kajian teoritis Buku 03 dan menyiapkan kerangka transisi kritis menuju Buku 04 (Bernoulli &amp; gesekan).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kontur aliran potensial untuk memperkirakan ukuran daerah pusaran belakang pada bangunan atau truk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu Kinematika dan Konservasi Massa</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep kinematika, visualisasi, dan kontinuitas melalui enam kasus rekayasa nyata.</p>
  <details>
  <summary><h3>A. Audit neraca massa jaringan manifold multi-cabang</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi debit masuk dan keluar pada header distribusi pendingin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit massa lengkap dan menemukan cabang bermasalah atau kebocoran pada jaringan perpipaan.</p>
  <h4>Poin bahasan</h4><p>Penggabungan kontinuitas percabangan (Bab 10C) dengan konversi satuan teknik; identifikasi selisih debit sebagai indikator kebocoran sistem atau galat sensor aliran [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih neraca $\Delta Q = \sum Q_{\text{in}} - \sum Q_{\text{out}}$, persentase galat $\delta_Q = \frac{|\Delta Q|}{\sum Q_{\text{in}}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) konversi semua pembacaan flowmeter ke $\text{L/s}$ atau $\text{m}^3/\text{s}$; (2) jumlahkan seluruh masukan dan keluaran; (3) jika selisih melebihi ketidakpastian instrumen (misal $2\%$), tandai sebagai dugaan kebocoran [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Header pendingin menerima $Q_1 = 0{,}040\text{ m}^3/\text{s}$ ($40{,}0\text{ L/s}$), menyalurkan $Q_2 = 0{,}025\text{ m}^3/\text{s}$ ke unit A dan $Q_3 = 0{,}015\text{ m}^3/\text{s}$ ke unit B ($V_3 = 2{,}984\text{ m/s}$ pada $D_3 = 0{,}08\text{ m}$), sehingga neraca massa tertutup ($\Delta Q = 0$). Jika sensor B hanya membaca $13{,}0\text{ L/s}$, ada potensi kebocoran $2{,}0\text{ L/s}$ ($5{,}0\%$). Latihan: hitung ulang jika pipa A memiliki cabang balik $4{,}0\text{ L/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan penurunan tekanan friksi masing-masing cabang [S1].</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8A dan Bab 10C dalam konteks inspeksi pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi ketidakpastian flowmeter saat menyimpulkan kebocoran kecil di bawah $1\%$.</p>
  </details>
  <details>
  <summary><h3>B. Analisis transien pengisian dan pengurasan tangki penyangga</h3></summary>
  <p><strong>Catatan:</strong> Merancang prosedur kontrol level air pada tangki penyangga (<em>buffer tank</em>) saat pasokan dan permintaan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kritis tangki penuh atau kosong serta laju perubahan ketinggian sesaat.</p>
  <h4>Poin bahasan</h4><p>Kombinasi laju masuk $Q_{\text{in}}$ dan keluar $Q_{\text{out}}$ (Bab 11A–11C); penentuan ambang batas alarm level tinggi/rendah; waktu tanggap operator [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}h}{\mathrm{d}t} = \frac{Q_{\text{in}} - Q_{\text{out}}}{A_t}$, $t_{\text{kritis}} = \frac{\Delta h}{|\mathrm{d}h/\mathrm{d}t|}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung debit bersih $Q_{\text{net}} = Q_{\text{in}} - Q_{\text{out}}$; (2) bagi dengan luas tangki $A_t$ untuk mendapatkan $\mathrm{d}h/\mathrm{d}t$; (3) hitung sisa waktu sebelum menyentuh batas aman [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki berluas $A_t = 2{,}0\text{ m}^2$ dengan $Q_{\text{in}} = 0$ dikuras lewat lubang $d_{\text{out}} = 0{,}05\text{ m}$ pada $V_{\text{out}} = 4{,}0\text{ m/s}$ ($Q_{\text{out}} = 0{,}007854\text{ m}^3/\text{s}$), memberi laju turun $-3{,}927\text{ mm/s}$. Menurunkan level sebesar $0{,}20\text{ m}$ memerlukan waktu $50{,}93\text{ s}$ pada laju konstan sesaat ini. Latihan: berapa $Q_{\text{in}}$ yang harus dibuka agar level tetap stabil?</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pendekatan laju keluar sesaat; integrasi Torricelli penuh memerlukan materi Buku 04 [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9C dan Bab 11 pada operasi keselamatan tangki industri.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan perubahan kecepatan keluar ketika level air turun signifikan dalam waktu lama.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan percepatan dan bilangan Mach pada nosel gas kompresibel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan asumsi inkompresibel sekaligus menghitung perubahan kecepatan gas dalam nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan kontinuitas kompresibel (Bab 10B) dengan uji bilangan Mach (Bab 2E) pada saluran gas.</p>
  <h4>Poin bahasan</h4><p>Pengaruh ekspansi gas (densitas turun) terhadap lonjakan kecepatan keluar; evaluasi apakah $Ma$ melampaui ambang $0{,}3$ di sisi keluar meskipun di sisi masuk masih rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m} = \rho_1 A_1 V_1 = \rho_2 A_2 V_2$, $Ma_2 = \frac{V_2}{\sqrt{k R T_2}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\dot{m}$ di masuk; (2) periksa $Ma_1$; (3) hitung $V_2$ dengan $\rho_2$ aktual; (4) evaluasi ulang $Ma_2$ di penampang keluar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara masuk $D_1 = 0{,}15\text{ m}$, $\rho_1 = 2{,}4\text{ kg/m}^3$, $V_1 = 50\text{ m/s}$ ($\dot{m} = 2{,}1206\text{ kg/s}$, $Ma_1 = 0{,}144$) dan keluar pada $D_2 = 0{,}12\text{ m}$, $\rho_2 = 1{,}6\text{ kg/m}^3$ menghasilkan $V_2 = 117{,}19\text{ m/s}$ ($Ma_2 = 0{,}338$ pada $300\text{ K}$). Asumsi inkompresibel yang tadinya cukup di masuk menjadi tidak akurat di keluar. Latihan: jika dihitung salah memakai $A_1 V_1 = A_2 V_2$, berapa persen galat $V_2$?</p>
  <h4>Batas Cakupan</h4><p>Suhu keluar diasumsikan $300\text{ K}$ untuk ilustrasi kinematika tanpa persamaan energi isentropik [S2].</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2E, Bab 8C, dan Bab 10B dalam satu pemeriksaan konsistensi.</p>
  <h4>Kesalahan umum</h4><p>Menguji bilangan Mach hanya di sisi masuk nosel tanpa memeriksanya di penampang tersempit.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi medan kecepatan 2D untuk validasi awal CFD</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji divergensi, vortisitas, fungsi arus, dan potensial kecepatan untuk memeriksa keluaran simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol verifikasi analitis sederhana bagi medan aliran 2D hasil eksperimen PIV atau CFD.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan numerik $\nabla \cdot \mathbf{V} \approx 0$ (residu massa), evaluasi peta vortisitas $\zeta_z$, dan perbandingan terhadap solusi analitis medan stagnasi $\phi = A(x^2-y^2)$, $\psi = 2Axy$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Residu kontinuitas lokal $\epsilon_c = \left|\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y}\right|$ ($\text{s}^{-1}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) ekspor $(u, v)$ pada grid seragam; (2) hitung turunan beda hingga $u_x, v_y$; (3) periksa apakah residu $\epsilon_c$ mendekati nol dibanding skala $U/L$; (4) hitung $\zeta_z$ untuk mendeteksi zona lapisan batas [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data uji medan stagnasi $u = 2x$, $v = -2y$ di sekitar $(1, 2)\text{ m}$, beda hingga harus memberikan $\epsilon_c \approx 0\text{ s}^{-1}$, $\zeta_z \approx 0\text{ s}^{-1}$, dan magnitudo percepatan $|\mathbf{a}| \approx 8{,}9443\text{ m/s}^2$. Latihan: jelaskan arti fisik jika di satu wilayah grid muncul $\epsilon_c$ besar jauh dari dinding.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup verifikasi kinematik dasar; studi konvergensi grid (GCI) dibahas di buku CFD khusus [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C, Bab 5B, Bab 6A, Bab 12C, Bab 17, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai gambar kontur kecepatan CFD berwarna tanpa memeriksa residu konservasi massa.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi eksperimen: integrasi data profil pipa dan garis waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi data pengukuran kecepatan titik atau garis waktu laboratorium menjadi debit dan bilangan Reynolds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengolah data profil kecepatan radial terukur menjadi debit aktual menggunakan integrasi numerik trapesium.</p>
  <h4>Poin bahasan</h4><p>Aturan trapesium pada cincin silinder $\sum 2\pi r_i u_i \Delta r_i$; pembandingan hasil integrasi numerik terhadap model teoritis parabolik laminar $V_{\text{avg}} = u_{\max}/2$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q \approx \sum_{i=1}^{N} 2\pi r_i u(r_i)\,\Delta r_i$ ($\text{m}^3/\text{s}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengolahan data: (1) ukur $u_i$ pada beberapa posisi jari-jari $r_i$ dari $0$ hingga $R$ (dengan $u(R) = 0$); (2) hitung fungsi integran $f_i = 2\pi r_i u_i$; (3) integrasikan dengan aturan trapesium untuk memperoleh $Q$ dan $V_{\text{avg}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa $R = 0{,}05\text{ m}$ dengan profil laminar $u_{\max} = 2{,}0\text{ m/s}$, evaluasi $f(r) = 2\pi r u(r)$ di 5 titik ($r = 0; 0{,}0125; 0{,}025; 0{,}0375; 0{,}05\text{ m}$) memberi $V_{\text{avg}}$ numerik mendekati $1{,}00\text{ m/s}$ ($Q = 0{,}007854\text{ m}^3/\text{s}$). Latihan: hitung galat persen jika digunakan 3 titik saja ($r = 0; 0{,}025; 0{,}05\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis rambat ketidakpastian pengukuran tekanan probe Pitot (lihat buku instrumentasi) [S4].</p>
  <h4>Keterkaitan</h4><p>Menyatukan garis waktu (Bab 4D) dengan integrasi profil kecepatan (Bab 8B).</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika langsung dari pembacaan $u_i$ tanpa pembobotan faktor jari-jari $r_i$.</p>
  </details>
  <details>
  <summary><h3>F. Transisi dari kinematika ke dinamika: prasyarat menuju Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh hasil kinematik yang menjadi masukan wajib bagi persamaan Bernoulli dan kehilangan head.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan bagaimana medan kecepatan, percepatan garis arus, dan konservasi massa masuk ke hukum energi fluida.</p>
  <h4>Poin bahasan</h4><p>Ringkasan tiga pilar Buku 03: (1) kecepatan &amp; percepatan $(a_s, a_n)$, (2) kontinuitas integral &amp; diferensial, (3) aliran potensial; kaitan langsung dengan suku energi kinetik $V^2/(2g)$ pada Buku 04 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan masuk Buku 04: $V_2 = V_1(A_1/A_2)$, $a_s = V\,\partial V/\partial s$, $Re = \rho VD/\mu$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist transisi: (1) pastikan mampu menghitung $V_2$ dan $Re$ pada pipa seri/cabang; (2) pastikan paham perbedaan tekanan statis (Buku 02) dan suku kecepatan (Buku 03); (3) gunakan keduanya sebagai masukan persamaan Bernoulli di Buku 04 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa menyempit $D_1 = 0{,}20\text{ m} \to D_2 = 0{,}10\text{ m}$ ($V_1 = 1{,}5\text{ m/s}$, $V_2 = 6{,}00\text{ m/s}$), lonjakan energi kinetik spesifik $(V_2^2 - V_1^2)/2 = 16{,}875\text{ J/kg}$ (setara head kecepatan $1{,}720\text{ m}$ air) akan langsung digunakan untuk mencari penurunan tekanan statis di Buku 04. Latihan: identifikasi asumsi apa saja dari Buku 03 yang wajib diperiksa sebelum memakai Bernoulli.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Bernoulli atau rugi gesekan Darcy-Weisbach di bab ini [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Buku 03 dan menyambung mulus ke Buku 04 (<em>Persamaan Energi Fluida: Bernoulli dan Kehilangan Head</em>).</p>
  <h4>Kesalahan umum</h4><p>Menganggap konservasi massa saja sudah cukup untuk menghitung tekanan di dalam nosel tanpa persamaan energi.</p>
  </details>
</details>

