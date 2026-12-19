<h1>Fungsi Bessel: Deret, Ordo, dan Aplikasi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> persamaan Bessel, ordo bilangan serta bulat, fungsi Bessel beserta sifat ortogonalitas dan penerapan modelnya; solusi deret sekitar titik biasa-singularnya menjadi milik Buku 08–09, teori Sturm-Liouville serta kelengkapan fungsi menjadi milik rumpun 07, fungsi Legendre beserta polinomialnya menjadi milik Buku 11.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial Bessel dari bentuk baku hingga kemunculannya pada masalah bersimetri silinder, sekaligus memverifikasi titik singular reguler dan pembedaan ordo.</p>

  <details>
  <summary><h3>A. Bentuk baku persamaan Bessel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali, menulis ulang, dan mengidentifikasi parameter ordo &nu; pada persamaan Bessel bentuk baku (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; &nu;<sup>2</sup>)y = 0</li>
    <li>Arti parameter tak negatif &nu; dan simetri terhadap tanda &nu;</li>
    <li>Bentuk pembagian baku dengan P(x) = 1/x dan Q(x) = 1 &minus; &nu;<sup>2</sup>/x<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Bessel ordo &nu; adalah persamaan diferensial biasa linier homogen orde dua berkoefisien variabel: x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; &nu;<sup>2</sup>)y = 0 untuk x &gt; 0, dengan parameter riil &nu; &ge; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi seluruh suku dengan x<sup>2</sup> untuk memperoleh bentuk normal y&Prime; + (1/x)y&prime; + (1 &minus; &nu;<sup>2</sup>/x<sup>2</sup>)y = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &nu; = 2, persamaan menjadi x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; 4)y = 0. Latihan: tentukan &nu; dari x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; 9/4)y = 0. (Kunci: &nu;<sup>2</sup> = 9/4, sehingga &nu; = 3/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi bentuk baku tanpa menurunkan deret lengkap yang dimulai pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Bab 2 sampai Bab 18 serta terhubung ke bentuk persamaan parametrik pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konstanta di samping &minus;&nu;<sup>2</sup> adalah &nu;, bukan &nu;<sup>2</sup>, sehingga pada (x<sup>2</sup> &minus; 4) salah membaca &nu; = 4 alih-alih &nu; = 2.</p>
  </details>

  <details>
  <summary><h3>B. Muncul pada masalah bersimetri silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan Bessel dari pemisahan variabel persamaan Laplace atau Helmholtz pada koordinat silinder (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Helmholtz &nabla;<sup>2</sup>u + k<sup>2</sup>u = 0 dalam (r, &theta;)</li>
    <li>Substitusi u(r, &theta;) = R(r)&Theta;(&theta;) menghasilkan bagian radial</li>
    <li>Reskalasi variabel x = kr agar bentuk baku tercapai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laplacian polar (r, &theta;) berbunyi u<sub>rr</sub> + (1/r)u<sub>r</sub> + (1/r<sup>2</sup>)u<sub>&theta;&theta;</sub>. Bila &Theta;&Prime; + n<sup>2</sup>&Theta; = 0 dengan n bilangan bulat akibat periodisitas 2&pi;, diperoleh persamaan radial r<sup>2</sup>R&Prime; + rR&prime; + (k<sup>2</sup>r<sup>2</sup> &minus; n<sup>2</sup>)R = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan x = kr sehingga d/dr = k d/dx dan d<sup>2</sup>/dr<sup>2</sup> = k<sup>2</sup> d<sup>2</sup>/dx<sup>2</sup>, mengubah persamaan radial menjadi bentuk baku Bessel ordo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gelombang berfrekuensi &omega; pada membran berkecepatan c, k = &omega;/c. Jika c = 20 m/s dan &omega; = 48,1 rad/s, maka k = 2,405 m<sup>&minus;1</sup> sehingga pada r = 1 m diperoleh x = 2,405. Latihan: tentukan x pada r = 0,5 m bila k = 6 m<sup>&minus;1</sup>. (Kunci: x = 3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan PDE 3D penuh; pembahasan fokus pada reduksi radial menjadi ODE Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang langsung pada Bab 15 (getaran membran bulat) dan Bab 18 (rambatan panas silinder).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan r<sup>2</sup> dengan k<sup>2</sup> saat mengubah variabel r ke x = kr, sehingga koefisien x<sup>2</sup> tertinggal.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi titik singular reguler di x = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa x = 0 adalah titik singular reguler dan seluruh x &gt; 0 adalah titik biasa persamaan Bessel (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi limit p<sub>0</sub> = lim<sub>x&rarr;0</sub> xP(x) = 1</li>
    <li>Evaluasi limit q<sub>0</sub> = lim<sub>x&rarr;0</sub> x<sup>2</sup>Q(x) = &minus;&nu;<sup>2</sup></li>
    <li>Syarat analitis xP(x) dan x<sup>2</sup>Q(x) di sekitar x = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk normal, P(x) = 1/x dan Q(x) = 1 &minus; &nu;<sup>2</sup>/x<sup>2</sup> tidak terdefinisi di x = 0, tetapi xP(x) = 1 dan x<sup>2</sup>Q(x) = x<sup>2</sup> &minus; &nu;<sup>2</sup> analitik di seluruh bidang kompleks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria Frobenius: hitung p<sub>0</sub> = 1 dan q<sub>0</sub> = &minus;&nu;<sup>2</sup>; keduanya berhingga dan polinomial, sehingga x = 0 singular reguler.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1, p<sub>0</sub> = 1 dan q<sub>0</sub> = &minus;1. Latihan: periksa apakah x = 2 merupakan titik biasa atau singular untuk Bessel ordo 3. (Kunci: titik biasa karena P(2) = 1/2 dan Q(2) = 1 &minus; 9/4 = &minus;5/4 berhingga dan analitik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teori umum klasifikasi titik singular reguler dan tak reguler dibahas tuntas pada Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Membenarkan pemakaian ansatz Frobenius y = x<sup>r</sup>&sum;a<sub>m</sub>x<sup>m</sup> pada Bab 2 dan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x = 0 sebagai titik biasa hanya karena koefisien polinomial awal x<sup>2</sup>y&Prime; + xy&prime; tidak tampak memiliki penyebut.</p>
  </details>

  <details>
  <summary><h3>D. Persamaan indeks dan akar Frobenius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persamaan indeks dan menafsirkan selisih kedua akarnya untuk menentukan jenis solusi kedua (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan indeks r(r &minus; 1) + p<sub>0</sub>r + q<sub>0</sub> = 0</li>
    <li>Akar r<sub>1</sub> = +&nu; dan r<sub>2</sub> = &minus;&nu;</li>
    <li>Selisih akar r<sub>1</sub> &minus; r<sub>2</sub> = 2&nu;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan p<sub>0</sub> = 1 dan q<sub>0</sub> = &minus;&nu;<sup>2</sup>, persamaan indeks menyederhana menjadi r<sup>2</sup> &minus; &nu;<sup>2</sup> = 0 dengan akar r<sub>1</sub> = &nu; dan r<sub>2</sub> = &minus;&nu;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan 2&nu;: bila 2&nu; bukan bilangan bulat, kedua seri Frobenius bebas linier; bila 2&nu; bulat genap (&nu; bulat), solusi kedua mengandung suku ln x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &nu; = 0, r<sub>1</sub> = r<sub>2</sub> = 0 (akar kembar). Pada &nu; = 1/2, r<sub>1</sub> = 1/2, r<sub>2</sub> = &minus;1/2, selisih 2&nu; = 1 (bulat ganjil, tetapi tanpa suku logaritma). Latihan: tentukan akar indeks untuk &nu; = 1/3. (Kunci: r<sub>1</sub> = 1/3, r<sub>2</sub> = &minus;1/3, selisih 2/3 bukan bulat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap mengapa &nu; setengah-bulat tidak memerlukan ln x dituntaskan di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari Buku 09 menuju klasifikasi solusi Bab 2, 3, dan 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua selisih akar bulat 2&nu; selalu memunculkan suku ln x, padahal untuk &nu; = n + 1/2 koefisien ln x hilang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan reskalasi persamaan Bessel termodifikasi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan x<sup>2</sup>y&Prime; + xy&prime; + (&lambda;<sup>2</sup>x<sup>2</sup> &minus; &nu;<sup>2</sup>)y = 0 menjadi bentuk baku melalui substitusi t = &lambda;x (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter skalar &lambda; &gt; 0 pada suku &lambda;<sup>2</sup>x<sup>2</sup></li>
    <li>Transformasi turunan terhadap t = &lambda;x</li>
    <li>Pengenalan solusi J<sub>&nu;</sub>(&lambda;x) dan Y<sub>&nu;</sub>(&lambda;x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Versi parametrik persamaan Bessel muncul pada masalah syarat batas berjari-jari R, dengan parameter nilai eigen &lambda;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan t = &lambda;x; maka x y&prime; = t dy/dt dan x<sup>2</sup>y&Prime; = t<sup>2</sup> d<sup>2</sup>y/dt<sup>2</sup>, sehingga diperoleh t<sup>2</sup>y<sub>tt</sub> + ty<sub>t</sub> + (t<sup>2</sup> &minus; &nu;<sup>2</sup>)y = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x<sup>2</sup>y&Prime; + xy&prime; + (9x<sup>2</sup> &minus; 4)y = 0, &lambda; = 3 dan &nu; = 2 sehingga solusi umumnya y = c<sub>1</sub>J<sub>2</sub>(3x) + c<sub>2</sub>Y<sub>2</sub>(3x). Latihan: tentukan solusi umum x<sup>2</sup>y&Prime; + xy&prime; + (4x<sup>2</sup> &minus; 1)y = 0. (Kunci: y = c<sub>1</sub>J<sub>1</sub>(2x) + c<sub>2</sub>Y<sub>1</sub>(2x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Bessel termodifikasi (tanda + menjadi &minus; di depan &lambda;<sup>2</sup>x<sup>2</sup>) hanya dicatat sebagai varian tanpa dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada syarat batas radial Bab 8, 9, 15, 17, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi sebagai J<sub>2</sub>(9x) alih-alih J<sub>2</sub>(3x) karena lupa menarik akar kuadrat dari koefisien x<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan ordo dan variasi parameter bentuk setara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan Bessel terselubung melalui bentuk turunan terkompresi (xy&prime;)&prime; + (x &minus; &nu;<sup>2</sup>/x)y = 0 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan (xy&prime;)&prime; = xy&Prime; + y&prime;</li>
    <li>Identifikasi cepat bentuk Sturm-Liouville radial</li>
    <li>Verifikasi ordo &nu; dari suku penyebut &minus;&nu;<sup>2</sup>/x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan bentuk normal dengan x memberikan bentuk swaadjoin (xy&prime;)&prime; + (x &minus; &nu;<sup>2</sup>/x)y = 0 dengan fungsi bobot w(x) = x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan (xy&prime;)&prime; menggunakan aturan perkalian untuk memastikan kembali ke x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; &nu;<sup>2</sup>)y = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan (xy&prime;)&prime; + (x &minus; 1/x)y = 0 setara dengan Bessel ordo &nu; = 1. Latihan: tentukan &nu; pada (xy&prime;)&prime; + (4x &minus; 9/(4x))y = 0. (Kunci: &lambda; = 2 dan &nu; = 3/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teori umum operator Sturm-Liouville menjadi milik rumpun 07 sesuai Batas Cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pembuktian ortogonalitas fungsi Bessel dengan bobot x pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan suku &minus;&nu;<sup>2</sup>/x dengan x saat kembali ke bentuk baku sehingga keliru membaca orde.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Solusi deret orde nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara lengkap solusi deret pangkat untuk persamaan Bessel orde nol (nu = 0), mulai dari relasi rekurensi koefisien hingga verifikasi suku awal J0(x).</p>

  <details>
  <summary><h3>A. Persamaan Bessel orde nol dan ansatz Frobenius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret uji dan menurunkan ekspresi y&prime; serta y&Prime; untuk x<sup>2</sup>y&Prime; + xy&prime; + x<sup>2</sup>y = 0 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi persamaan menjadi xy&Prime; + y&prime; + xy = 0</li>
    <li>Akar kembar r<sub>1</sub> = r<sub>2</sub> = 0</li>
    <li>Penulisan deret y = &sum;<sub>m=0</sub><sup>&infin;</sup> a<sub>m</sub>x<sup>m</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk &nu; = 0, persamaan menyederhana menjadi xy&Prime; + y&prime; + xy = 0 dengan akar indeks kembar r = 0, sehingga solusi pertama berupa deret pangkat biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi y = &sum;a<sub>m</sub>x<sup>m</sup>, y&prime; = &sum;ma<sub>m</sub>x<sup>m&minus;1</sup>, dan y&Prime; = &sum;m(m&minus;1)a<sub>m</sub>x<sup>m&minus;2</sup> lalu geser indeks agar seluruh pangkat menjadi x<sup>k</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk suku x<sup>0</sup> diperoleh 1&middot;a<sub>1</sub> = 0 sehingga a<sub>1</sub> = 0. Latihan: tuliskan koefisien x<sup>1</sup> pada persamaan tersebut. (Kunci: 4a<sub>2</sub> + a<sub>0</sub> = 0, sehingga a<sub>2</sub> = &minus;a<sub>0</sub>/4.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menangani solusi pertama berhingga di x = 0; solusi kedua Y<sub>0</sub>(x) dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dasar paling sederhana sebelum generalisasi ordo &nu; pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi x pada x<sup>2</sup>y&Prime; + xy&prime; + x<sup>2</sup>y = 0 atau salah menggeser indeks penjumlahan suku xy.</p>
  </details>

  <details>
  <summary><h3>B. Relasi rekurensi koefisien genap dan ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh relasi rekurensi a<sub>m</sub> = &minus;a<sub>m&minus;2</sub>/m<sup>2</sup> dan membuktikan seluruh koefisien ganjil bernilai nol (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan indeks m = 1 memberi a<sub>1</sub> = 0</li>
    <li>Relasi umum m<sup>2</sup>a<sub>m</sub> + a<sub>m&minus;2</sub> = 0 untuk m &ge; 2</li>
    <li>Induksi sederhana a<sub>2k+1</sub> = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyamakan koefisien x<sup>m&minus;1</sup> ke nol, diperoleh [m(m&minus;1) + m]a<sub>m</sub> + a<sub>m&minus;2</sub> = 0 atau m<sup>2</sup>a<sub>m</sub> = &minus;a<sub>m&minus;2</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan indeks menjadi ganjil (m = 2k+1) dan genap (m = 2k), lalu kalikan beruntun dari a<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan a<sub>0</sub> = 1: a<sub>2</sub> = &minus;1/4, a<sub>4</sub> = +1/64, a<sub>6</sub> = &minus;1/2304. Latihan: hitung a<sub>8</sub> jika a<sub>0</sub> = 1. (Kunci: a<sub>8</sub> = &minus;a<sub>6</sub>/64 = +1/147.456.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi seragam deret daya dibahas sebagai verifikasi rasio pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung membentuk definisi baku J<sub>0</sub>(x) pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis m(m&minus;1) saja tanpa menambahkan +m dari suku y&prime;, sehingga penyebut menjadi m(m&minus;1) bukan m<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk tertutup suku umum J0(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit koefisien genap menjadi deret sigma J<sub>0</sub>(x) = &sum;<sub>k=0</sub><sup>&infin;</sup> (&minus;1)<sup>k</sup> x<sup>2k</sup> / (2<sup>2k</sup> (k!)<sup>2</sup>) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi baku a<sub>0</sub> = 1</li>
    <li>Faktorisasi (2&middot;4&middot;&hellip;&middot;2k)<sup>2</sup> = 2<sup>2k</sup>(k!)<sup>2</sup></li>
    <li>Sifat fungsi genap J<sub>0</sub>(&minus;x) = J<sub>0</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Bessel jenis pertama ordo nol dinormalisasi dengan a<sub>0</sub> = 1 sehingga J<sub>0</sub>(0) = 1 dan ditulis sebagai &sum;<sub>k=0</sub><sup>&infin;</sup> (&minus;1)<sup>k</sup> (x/2)<sup>2k</sup> / (k!)<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi m = 2k pada rekurensi menghasilkan a<sub>2k</sub> = (&minus;1)<sup>k</sup> / (2<sup>2</sup>&middot;4<sup>2</sup>&middot;&hellip;&middot;(2k)<sup>2</sup>) = (&minus;1)<sup>k</sup> / (2<sup>2k</sup>(k!)<sup>2</sup>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga suku pertama: J<sub>0</sub>(x) = 1 &minus; x<sup>2</sup>/4 + x<sup>4</sup>/64 &minus; &hellip;. Pada x = 1, jumlah 3 suku memberi 1 &minus; 0,25 + 0,015625 = 0,765625 (nilai eksak 0,765198). Latihan: tambahkan suku keempat &minus;x<sup>6</sup>/2304 di x = 1. (Kunci: 0,765625 &minus; 0,000434 = 0,765191.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai numerik untuk x besar yang memerlukan ekspansi asimtotik pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai pembanding numerik utama di Bab 4, 11, dan 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kuadrat pada k! sehingga keliru menulis (k!) bukan (k!)<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>D. Uji rasio jari-jari konvergensi tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan deret J<sub>0</sub>(x) konvergen mutlak untuk seluruh x &isin; &Ropf; menggunakan uji rasio (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio dua suku berurutan |u<sub>k+1</sub>/u<sub>k</sub>|</li>
    <li>Limit saat k &rarr; &infin; bernilai 0 untuk setiap x tetap</li>
    <li>Kesimpulan J<sub>0</sub>(x) merupakan fungsi menyeluruh (entire)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena J<sub>0</sub>(x) tersusun dari suku u<sub>k</sub> = (&minus;1)<sup>k</sup>(x/2)<sup>2k</sup>/(k!)<sup>2</sup>, uji rasio mengukur perbandingan suku k+1 terhadap suku k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |u<sub>k+1</sub>/u<sub>k</sub>| = |x<sup>2</sup>| / [4(k+1)<sup>2</sup>], lalu ambil limit k &rarr; &infin; yang selalu nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 4, rasio suku ke-4 terhadap ke-3 (k = 3) adalah 16 / (4&middot;16) = 0,25. Latihan: hitung rasio untuk k = 4 pada x = 4. (Kunci: 16 / (4&middot;25) = 0,16.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teori konvergensi deret pangkat umum berada pada cabang Calculus Buku 30 sampai 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keamanan diferensiasi suku demi suku pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan jari-jari konvergensi terbatas karena bingung membedakan titik singular persamaan x = 0 dengan analitisitas J<sub>0</sub>(x).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi substitusi kembali ke persamaan orde nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan J<sub>0</sub>&prime;(x) dan J<sub>0</sub>&Prime;(x) suku demi suku lalu membuktikan residu xy&Prime; + y&prime; + xy = 0 (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama J<sub>0</sub>&prime;(x) = &minus;x/2 + x<sup>3</sup>/16 &minus; x<sup>5</sup>/384 + &hellip;</li>
    <li>Turunan kedua J<sub>0</sub>&Prime;(x) = &minus;1/2 + 3x<sup>2</sup>/16 &minus; 5x<sup>4</sup>/384 + &hellip;</li>
    <li>Pencocokan pangkat x<sup>1</sup> dan x<sup>3</sup> menuju nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi substitusi merupakan uji langsung keabsahan deret hingga orde pangkat tertentu tanpa bergantung pada hafalan rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien pangkat x<sup>1</sup> dan x<sup>3</sup> pada masing-masing suku xy&Prime;, y&prime;, dan xy, lalu jumlahkan per pangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koefisien x<sup>1</sup>: xy&Prime; memberi &minus;1/2, y&prime; memberi &minus;1/2, xy memberi +1; jumlah = &minus;1/2 &minus; 1/2 + 1 = 0. Latihan: periksa koefisien x<sup>3</sup>. (Kunci: 3/16 + 1/16 &minus; 1/4 = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa derajat awal sebagai verifikasi praktis; bukti identitas umum diberikan di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkenalkan secara dini fakta bahwa J<sub>0</sub>&prime;(x) = &minus;J<sub>1</sub>(x) untuk Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengalikan suku deret dengan +x pada istilah xy sehingga gagal memperoleh pembatalan nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Solusi deret ordo umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeneralisasi penurunan deret Frobenius untuk ordo sebarang nu >= 0, memperkenalkan fungsi Gamma sebagai perluasan faktorial, serta membedakan kasus ordo bulat dan tak bulat.</p>

  <details>
  <summary><h3>A. Ansatz Frobenius untuk ordo sebarang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun relasi koefisien persamaan Bessel ordo &nu; dengan ansatz y = x<sup>r</sup>&sum;a<sub>m</sub>x<sup>m</sup> (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = &sum;a<sub>m</sub>x<sup>m+r</sup> dengan a<sub>0</sub> &ne; 0</li>
    <li>Suku terendah (r<sup>2</sup> &minus; &nu;<sup>2</sup>)a<sub>0</sub> = 0</li>
    <li>Relasi untuk m = 1: [(r+1)<sup>2</sup> &minus; &nu;<sup>2</sup>]a<sub>1</sub> = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memisalkan r = +&nu; sebagai akar indeks lebih besar, setiap suku x<sup>m+&nu;</sup> harus memenuhi m(m + 2&nu;)a<sub>m</sub> + a<sub>m&minus;2</sub> = 0 untuk m &ge; 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk m = 1 diperoleh (2&nu; + 1)a<sub>1</sub> = 0; karena &nu; &ge; 0, maka 2&nu; + 1 &ne; 0 sehingga a<sub>1</sub> = 0 dan seluruh koefisien ganjil nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &nu; = 1, relasi menjadi m(m+2)a<sub>m</sub> = &minus;a<sub>m&minus;2</sub>. Untuk m = 2, a<sub>2</sub> = &minus;a<sub>0</sub>/8. Latihan: hitung a<sub>4</sub> dalam bentuk a<sub>0</sub> untuk &nu; = 1. (Kunci: a<sub>4</sub> = &minus;a<sub>2</sub>/24 = +a<sub>0</sub>/192.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi akar r<sub>2</sub> = &minus;&nu; untuk &nu; bulat yang dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas prosedur Bab 2 menjadi rumus umum semua ordo.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat a<sub>0</sub> &ne; 0 saat menurunkan persamaan indeks.</p>
  </details>

  <details>
  <summary><h3>B. Rekurensi koefisien untuk indeks genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan koefisien a<sub>2k</sub> menjadi produk beruntun dengan faktor 2<sup>2k</sup>k!(&nu;+1)&hellip;(&nu;+k) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi m = 2k ke m(m+2&nu;)</li>
    <li>Penyederhanaan 2k(2k+2&nu;) = 4k(k+&nu;)</li>
    <li>Iterasi dari k = 1 hingga k umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasukkan m = 2k menghasilkan a<sub>2k</sub> = &minus;a<sub>2k&minus;2</sub> / [4k(k+&nu;)], yang dapat direntangkan hingga a<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan faktor penyebut berturut-turut untuk k = 1, 2, &hellip;, k sehingga muncul 2<sup>2k</sup>k!(&nu;+1)(&nu;+2)&hellip;(&nu;+k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2 dan k = 2: 2<sup>4</sup>&middot;2!&middot;(3/2)(5/2) = 16&middot;2&middot;15/4 = 120, sehingga a<sub>4</sub> = +a<sub>0</sub>/120. Latihan: hitung penyebut untuk &nu; = 1/2 dan k = 1. (Kunci: 2<sup>2</sup>&middot;1!&middot;(3/2) = 6, sehingga a<sub>2</sub> = &minus;a<sub>0</sub>/6.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan bentuk produk sebelum dikonversi ke notasi fungsi Gamma pada Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melahirkan rumus baku J<sub>&nu;</sub>(x) pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor 2 dari 2k dan 2(k+&nu;) menjadi 4, sehingga menulis 2<sup>k</sup> bukan 2<sup>2k</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Peran fungsi Gamma sebagai normalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat &Gamma;(z+1) = z&Gamma;(z) untuk memilih normalisasi baku a<sub>0</sub> = 1/[2<sup>&nu;</sup>&Gamma;(&nu;+1)] (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi &Gamma;(z) = &int;<sub>0</sub><sup>&infin;</sup> t<sup>z&minus;1</sup>e<sup>&minus;t</sup> dt untuk z &gt; 0</li>
    <li>Sifat rekursi &Gamma;(z+1) = z&Gamma;(z) dan &Gamma;(1/2) = &radic;&pi;</li>
    <li>Nilai &Gamma;(3/2) = &radic;&pi;/2 &approx; 0,886227</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan a<sub>0</sub> = 1/[2<sup>&nu;</sup>&Gamma;(&nu;+1)] menyatukan produk (&nu;+1)&hellip;(&nu;+k) dengan &Gamma;(&nu;+1) menjadi &Gamma;(k+&nu;+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat &Gamma;(&nu;+1)(&nu;+1)&hellip;(&nu;+k) = &Gamma;(k+&nu;+1) sehingga deret menjadi &sum;<sub>k=0</sub><sup>&infin;</sup> (&minus;1)<sup>k</sup> (x/2)<sup>2k+&nu;</sup> / [k!&Gamma;(k+&nu;+1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2, &Gamma;(3/2) = &radic;&pi;/2 &approx; 0,886227 sehingga a<sub>0</sub> = 1/(&radic;2&middot;&radic;&pi;/2) = &radic;(2/&pi;). Latihan: hitung a<sub>0</sub> untuk &nu; = 2. (Kunci: 1/[2<sup>2</sup>&Gamma;(3)] = 1/(4&middot;2!) = 1/8.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian integral Euler dan sifat refleksi Gamma hanya dikutip seperlunya.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai intensif pada Bab 10 (ordo setengah bulat) dan Bab 14 (ordo sepertiga).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara &Gamma;(n+1) = n! dan &Gamma;(n) = n!, yang menyebabkan pergeseran koefisien sebesar faktor n.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku akar indeks kedua r = -nu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan akar r<sub>2</sub> = &minus;&nu; menghasilkan solusi bebas linier J<sub>&minus;&nu;</sub>(x) dan kapan ia bergantung linier pada J<sub>&nu;</sub>(x) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi r<sub>2</sub> = &minus;&nu; untuk &nu; bukan bilangan bulat</li>
    <li>Pole fungsi Gamma pada bilangan bulat nol dan negatif</li>
    <li>Hubungan J<sub>&minus;n</sub>(x) = (&minus;1)<sup>n</sup>J<sub>n</sub>(x) untuk n &isin; &Zopf;<sub>&ge;0</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk &nu; tak bulat, J<sub>&minus;&nu;</sub>(x) tidak pernah sebanding dengan J<sub>&nu;</sub>(x), sehingga {J<sub>&nu;</sub>, J<sub>&minus;&nu;</sub>} membentuk basis solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila &nu; = n bulat positif, suku 1/&Gamma;(k&minus;n+1) bernilai nol untuk k = 0, 1, &hellip;, n&minus;1; geser indeks j = k&minus;n untuk membuktikan J<sub>&minus;n</sub>(x) = (&minus;1)<sup>n</sup>J<sub>n</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 1, J<sub>&minus;1</sub>(x) = &minus;J<sub>1</sub>(x), sehingga J<sub>&minus;1</sub>(2) = &minus;0,576725. Latihan: tentukan J<sub>&minus;2</sub>(2) jika J<sub>2</sub>(2) = 0,352834. (Kunci: (&minus;1)<sup>2</sup>J<sub>2</sub>(2) = +0,352834.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi solusi kedua pengganti untuk ordo bulat dibahas di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama mengapa fungsi Bessel jenis kedua Y<sub>&nu;</sub>(x) wajib didefinisikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap J<sub>&minus;n</sub>(x) dan J<sub>n</sub>(x) selalu bebas linier untuk semua nilai &nu;, termasuk bilangan bulat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret Bessel ordo satu dan dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis tiga suku pertama deret J<sub>1</sub>(x) dan J<sub>2</sub>(x) lalu menaksir nilainya di x = 1 (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret J<sub>1</sub>(x) = x/2 &minus; x<sup>3</sup>/16 + x<sup>5</sup>/384 &minus; &hellip;</li>
    <li>Deret J<sub>2</sub>(x) = x<sup>2</sup>/8 &minus; x<sup>4</sup>/96 + x<sup>6</sup>/3072 &minus; &hellip;</li>
    <li>Perbandingan akurasi pemotongan suku di x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku pertama J<sub>n</sub>(x) berperilaku seperti x<sup>n</sup>/(2<sup>n</sup>n!), sehingga fungsi ordo lebih tinggi makin datar di sekitar titik asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku k = 0, 1, 2 dari definisi umum untuk &nu; = 1 dan &nu; = 2, lalu evaluasi di x = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 1: J<sub>1</sub>(1) &approx; 0,5 &minus; 0,0625 + 0,002604 = 0,440104 (eksak 0,440051); J<sub>2</sub>(1) &approx; 0,125 &minus; 0,010417 + 0,000326 = 0,114909 (eksak 0,114903). Latihan: hitung J<sub>2</sub>(0,5) dari dua suku pertama. (Kunci: 0,25/8 &minus; 0,0625/96 = 0,03125 &minus; 0,000651 = 0,030599.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke komputasi x besar yang membutuhkan deret asimtotik Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi data tabel nilai Bab 11 dan latihan orde bulat Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai awal J<sub>1</sub>(0) = 1 karena tertukar dengan J<sub>0</sub>(0) = 1, padahal J<sub>n</sub>(0) = 0 untuk semua n &ge; 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Fungsi Bessel jenis pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum sifat analitik, simetri, batas nilai awal, serta hubungan tanda fungsi Bessel jenis pertama J_nu(x) sebagai solusi berhingga di titik asal.</p>

  <details>
  <summary><h3>A. Sifat dasar keterbatasan dan nilai di nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan nilai J<sub>&nu;</sub> di x = 0 untuk kelompok ordo positif, nol, dan negatif tak bulat (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>0</sub>(0) = 1</li>
    <li>J<sub>n</sub>(0) = 0 untuk n bilangan bulat positif</li>
    <li>Perilaku divergen J<sub>&minus;&nu;</sub>(x) ~ x<sup>&minus;&nu;</sup> untuk &nu; &gt; 0 tak bulat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai fungsi Bessel jenis pertama di titik asal ditentukan sepenuhnya oleh pangkat terdepan (x/2)<sup>&nu;</sup>/&Gamma;(&nu;+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi suku k = 0 pada x &rarr; 0<sup>+</sup>: jika &nu; = 0 bernilai 1; jika &nu; &gt; 0 bernilai 0; jika &nu; &lt; 0 tak bulat membesar tak terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 0, J<sub>0</sub>(0) = 1, J<sub>1</sub>(0) = 0, J<sub>2</sub>(0) = 0, sedangkan J<sub>&minus;1/2</sub>(x) = &radic;(2/(&pi;x)) cos x &rarr; +&infin; saat x &rarr; 0<sup>+</sup>. Latihan: tentukan limit x &rarr; 0<sup>+</sup> untuk J<sub>1/3</sub>(x). (Kunci: 0 karena 1/3 &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan asimtotik lengkap untuk x &rarr; 0<sup>+</sup> dan x &rarr; &infin; dirinci di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seleksi syarat fisis hingga pada Bab 12, 15, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan seluruh J<sub>&nu;</sub>(x) berhingga di nol, padahal J<sub>&minus;&nu;</sub>(x) untuk &nu; &gt; 0 tak bulat bersifat singular di x = 0.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi nilai numerik terpandu J0, J1, J2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kurva dan nilai J<sub>0</sub>, J<sub>1</sub>, J<sub>2</sub> pada selang [0, 4] (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>0</sub> turun dari 1 menuju nol pertama di sekitar 2,405</li>
    <li>J<sub>1</sub> memuncak dekat x = 1,841 sebelum nol di 3,832</li>
    <li>J<sub>2</sub> meningkat perlahan dan positif di seluruh [0, 4]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel titik sampel memperlihatkan pergeseran fase antar ordo serta peluruhan amplitudo secara bertahap seiring bertambahnya x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tanda fungsi dengan letak nol pertamanya untuk memvalidasi kewajaran setiap perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai eksak di x = 2: J<sub>0</sub>(2) = 0,223891, J<sub>1</sub>(2) = 0,576725, J<sub>2</sub>(2) = 0,352834. Di x = 4: J<sub>0</sub>(4) = &minus;0,397150, J<sub>1</sub>(4) = &minus;0,066043, J<sub>2</sub>(4) = 0,364128. Latihan: jelaskan mengapa J<sub>1</sub>(4) negatif. (Kunci: karena x = 4 berada sedikit di atas nol pertama J<sub>1</sub> di 3,83171.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel lengkap lintas titik dan ordo disajikan terstruktur pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi numerik relasi rekurensi Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai |J<sub>n</sub>(x)| boleh melebihi 1 untuk x &ge; 0, padahal |J<sub>n</sub>(x)| &le; 1 untuk seluruh n bulat dan x riil.</p>
  </details>

  <details>
  <summary><h3>C. Simetri paritas untuk ordo bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat paritas J<sub>n</sub>(&minus;x) = (&minus;1)<sup>n</sup>J<sub>n</sub>(x) untuk n &isin; &Zopf; (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>n</sub> genap bila n genap</li>
    <li>J<sub>n</sub> ganjil bila n ganjil</li>
    <li>Keselarasan dengan kombinasi tanda J<sub>&minus;n</sub>(x) = (&minus;1)<sup>n</sup>J<sub>n</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena eksponen x dalam deret J<sub>n</sub>(x) adalah 2k + n, paritas fungsi mengikuti paritas bilangan bulat n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti x dengan &minus;x dalam deret: (&minus;x)<sup>2k+n</sup> = (&minus;1)<sup>2k</sup>(&minus;1)<sup>n</sup>x<sup>2k+n</sup> = (&minus;1)<sup>n</sup>x<sup>2k+n</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena J<sub>1</sub>(2) = 0,576725, maka J<sub>1</sub>(&minus;2) = &minus;0,576725; sedangkan J<sub>2</sub>(&minus;2) = +0,352834. Latihan: tentukan J<sub>0</sub>(&minus;3) jika J<sub>0</sub>(3) = &minus;0,260052. (Kunci: &minus;0,260052 karena J<sub>0</sub> fungsi genap.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke cabang potong bidang kompleks untuk argumen x negatif pada ordo tak bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam penyederhanaan integral simetris serta Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan paritas riil (&minus;1)<sup>n</sup> pada ordo tak bulat yang sebenarnya menghasilkan faktor kompleks e<sup>i&pi;&nu;</sup>.</p>
  </details>

  <details>
  <summary><h3>D. Batas amplitudo dan sifat osilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas |J<sub>0</sub>(x)| &le; 1 dan |J<sub>n</sub>(x)| &le; 1/&radic;2 (n &ge; 1) sebagai uji kewajaran jawaban (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi integral Bessel J<sub>n</sub>(x) = (1/&pi;)&int;<sub>0</sub><sup>&pi;</sup> cos(n&theta; &minus; x sin &theta;) d&theta;</li>
    <li>Batas ketaksamaan |J<sub>n</sub>(x)| &le; 1</li>
    <li>Pola osilasi teredam mirip kosinus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari representasi integral untuk ordo bulat, integrannya dibatasi oleh 1 sehingga rata-ratanya pada [0, &pi;] tidak pernah melampaui 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketaksamaan |&int; f| &le; &int; |f| untuk menguji setiap klaim nilai numerik yang muncul pada latihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu hitungan menghasilkan J<sub>1</sub>(3) = 1,24, hasil tersebut pasti salah karena melampaui batas 1 (nilai benar 0,339059). Latihan: uji kewajaran J<sub>2</sub>(3) = 0,486091. (Kunci: wajar karena berada dalam [&minus;1, 1] dan bernilai positif sebelum nol pertama j<sub>2,1</sub> = 5,13562.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan lengkap representasi integral tidak diuji di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penyaringan galat aritmatika pada Bab 11 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira osilasi J<sub>n</sub>(x) bersifat periodik sempurna seperti sin x, padahal jarak antar nol berubah mendekati &pi; hanya saat x membesar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penulisan solusi ordo tak bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi umum y = c<sub>1</sub>J<sub>&nu;</sub>(x) + c<sub>2</sub>J<sub>&minus;&nu;</sub>(x) untuk &nu; &notin; &Zopf; (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat &nu; bukan bilangan bulat</li>
    <li>Evaluasi contoh &nu; = 1/3 dan &nu; = 1/2</li>
    <li>Kelebihan bebas linier dari Wronskian tak nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap &nu; bukan bilangan bulat, J<sub>&nu;</sub>(x) dan J<sub>&minus;&nu;</sub>(x) membentuk sistem fundamental solusi pada x &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi &nu; &notin; &Zopf;, tuliskan kombinasi linier c<sub>1</sub>J<sub>&nu;</sub> + c<sub>2</sub>J<sub>&minus;&nu;</sub>, lalu terapkan syarat awal atau batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; 1/9)y = 0, &nu; = 1/3 &notin; &Zopf;, sehingga y = c<sub>1</sub>J<sub>1/3</sub>(x) + c<sub>2</sub>J<sub>&minus;1/3</sub>(x). Latihan: tentukan nilai J<sub>1/3</sub>(1) &minus; J<sub>&minus;1/3</sub>(1) dari data 0,730876 dan 0,606888. (Kunci: 0,123988.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian mendalam kasus &nu; = n + 1/2 dilakukan pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 14 (latihan orde tak bulat).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi umum ordo bulat &nu; = 2 sebagai c<sub>1</sub>J<sub>2</sub> + c<sub>2</sub>J<sub>&minus;2</sub> padahal keduanya bergantung linier.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi Wronskian untuk ordo tak bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Wronskian W(J<sub>&nu;</sub>, J<sub>&minus;&nu;</sub>)(x) = &minus;2 sin(&nu;&pi;)/(&pi;x) untuk memastikan kebebasan linier (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Abel memberi W(x) = C/x</li>
    <li>Penentuan konstanta C = &minus;2 sin(&nu;&pi;)/&pi;</li>
    <li>Pembuktian W = 0 tepat saat &nu; bulat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wronskian mengukur kebebasan linier dua solusi; faktor sin(&nu;&pi;) menjadi penentu tepat kapan pasangan {J<sub>&nu;</sub>, J<sub>&minus;&nu;</sub>} runtuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi C = lim<sub>x&rarr;0</sub> x W(J<sub>&nu;</sub>, J<sub>&minus;&nu;</sub>)(x) memakai suku terdepan dan rumus refleksi Euler &Gamma;(&nu;)&Gamma;(1&minus;&nu;) = &pi;/sin(&nu;&pi;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2 di x = 1, W(J<sub>1/2</sub>, J<sub>&minus;1/2</sub>)(1) = &minus;2 sin(&pi;/2)/&pi; = &minus;2/&pi; &approx; &minus;0,636620. Latihan: hitung W(J<sub>1/2</sub>, J<sub>&minus;1/2</sub>)(2). (Kunci: &minus;2/(2&pi;) = &minus;1/&pi; &approx; &minus;0,318310.)</p>

  <h4>Batas Cakupan</h4>
  <p>Wronskian untuk pasangan (J<sub>&nu;</sub>, Y<sub>&nu;</sub>) dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan alasan matematis keberadaan Y<sub>&nu;</sub>(x) pada Bab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif atau faktor 1/x dari identitas Abel W(x) = C/x.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi Bessel jenis kedua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fungsi Bessel jenis kedua (fungsi Neumann/Weber) Y_nu(x) sebagai solusi bebas linier pendamping J_nu(x) untuk seluruh ordo, termasuk ordo bulat.</p>

  <details>
  <summary><h3>A. Alasan diperlukannya solusi kedua Y_nu(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keruntuhan basis {J<sub>n</sub>, J<sub>&minus;n</sub>} untuk ordo bulat dan definisi limit Y<sub>&nu;</sub>(x) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan linier J<sub>&minus;n</sub> = (&minus;1)<sup>n</sup>J<sub>n</sub></li>
    <li>Definisi Weber Y<sub>&nu;</sub>(x) = [J<sub>&nu;</sub>(x) cos(&nu;&pi;) &minus; J<sub>&minus;&nu;</sub>(x)] / sin(&nu;&pi;)</li>
    <li>Limit tak tentu 0/0 saat &nu; &rarr; n melalui aturan L'Hopital</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk &nu; bukan bulat, Y<sub>&nu;</sub>(x) adalah kombinasi linier sah J<sub>&nu;</sub> dan J<sub>&minus;&nu;</sub>. Saat &nu; menuju bilangan bulat n, pembilang dan penyebut menuju nol sehingga limitnya tetap menghasilkan solusi kedua bebas linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi &nu; = n ke pembilang memberi J<sub>n</sub>(&minus;1)<sup>n</sup> &minus; J<sub>&minus;n</sub> = 0; gunakan aturan L'Hopital terhadap &nu; untuk memperoleh Y<sub>n</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2, cos(&pi;/2) = 0 dan sin(&pi;/2) = 1 sehingga Y<sub>1/2</sub>(x) = &minus;J<sub>&minus;1/2</sub>(x). Latihan: sederhanakan Y<sub>&minus;1/2</sub>(x). (Kunci: &minus;J<sub>1/2</sub>(x)/(&minus;1) = +J<sub>1/2</sub>(x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan eksplisit suku deret lengkap Y<sub>n</sub>(x) diringkas pada Subbab B tanpa menurunkan konstanta Euler secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan solusi umum persamaan Bessel untuk semua &nu; &ge; 0.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Y<sub>&nu;</sub>(x) tidak terdefinisi untuk &nu; setengah bulat; sebenarnya rumusnya tetap berlaku dan menyederhana langsung.</p>
  </details>

  <details>
  <summary><h3>B. Struktur suku logaritma pada Y0(x) dan Yn(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali suku (2/&pi;)J<sub>0</sub>(x) ln(x/2) pada Y<sub>0</sub>(x) dan kutub x<sup>&minus;n</sup> pada Y<sub>n</sub>(x) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk awal Y<sub>0</sub>(x) = (2/&pi;)[ln(x/2) + &gamma;]J<sub>0</sub>(x) + deret pangkat</li>
    <li>Konstanta Euler-Mascheroni &gamma; &approx; 0,577216</li>
    <li>Perilaku Y<sub>n</sub>(x) yang didominasi &minus;(n&minus;1)!/&pi; (2/x)<sup>n</sup> di dekat nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku logaritma ln(x/2) memastikan Y<sub>0</sub>(x) menuju &minus;&infin; saat x &rarr; 0<sup>+</sup>, sedangkan untuk n &ge; 1 suku pangkat negatif (2/x)<sup>n</sup> mendominasi singularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tanda Y<sub>0</sub>(x) pada x kecil: ln(x/2) sangat negatif sehingga Y<sub>0</sub>(x) negatif besar di dekat 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 0,1: Y<sub>0</sub>(0,1) = &minus;1,53424 dan Y<sub>1</sub>(0,1) = &minus;6,45895; sementara di x = 1: Y<sub>0</sub>(1) = 0,08826 dan Y<sub>1</sub>(1) = &minus;0,78121. Latihan: bandingkan laju divergensi Y<sub>0</sub> dan Y<sub>1</sub> saat x &rarr; 0<sup>+</sup>. (Kunci: Y<sub>1</sub> divergen lebih cepat seperti &minus;2/(&pi;x), jauh lebih curam daripada ln(x/2) pada Y<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan polinomial terbatas pada suku awal Y<sub>n</sub>(x) untuk n besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan penghapusan koefisien c<sub>2</sub> pada Bab 12, 15, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Y<sub>0</sub>(x) bernilai nol atau berhingga di x = 0 karena lupa suku logaritma.</p>
  </details>

  <details>
  <summary><h3>C. Solusi umum dan Wronskian (J_nu, Y_nu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis solusi umum y = c<sub>1</sub>J<sub>&nu;</sub>(x) + c<sub>2</sub>Y<sub>&nu;</sub>(x) dan memverifikasi W(J<sub>&nu;</sub>, Y<sub>&nu;</sub>)(x) = 2/(&pi;x) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas W(J<sub>&nu;</sub>, Y<sub>&nu;</sub>)(x) = 2/(&pi;x) untuk semua &nu;</li>
    <li>Bebas linier sepanjang x &gt; 0</li>
    <li>Bentuk solusi umum parametrik c<sub>1</sub>J<sub>&nu;</sub>(&lambda;x) + c<sub>2</sub>Y<sub>&nu;</sub>(&lambda;x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan pasangan (J<sub>&nu;</sub>, J<sub>&minus;&nu;</sub>), Wronskian pasangan (J<sub>&nu;</sub>, Y<sub>&nu;</sub>) tidak pernah nol untuk nilai &nu; berapa pun selama x &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan J<sub>0</sub>&prime; = &minus;J<sub>1</sub> dan Y<sub>0</sub>&prime; = &minus;Y<sub>1</sub> untuk menghitung W(J<sub>0</sub>, Y<sub>0</sub>) = &minus;J<sub>0</sub>Y<sub>1</sub> + J<sub>1</sub>Y<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 1: &minus;(0,765198)(&minus;0,78121) + (0,440051)(0,08826) = 0,59778 + 0,03884 = 0,63662, tepat sama dengan 2/&pi; = 0,636620. Latihan: hitung nilai W(J<sub>0</sub>, Y<sub>0</sub>)(2) menggunakan 2/(&pi;x). (Kunci: 1/&pi; &approx; 0,318310.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk domain x &gt; 0; cabang kompleks negatif tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam metode variasi parameter dan konstruksi fungsi Green pada masalah lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira W(J<sub>0</sub>, Y<sub>0</sub>) bergantung pada ordo &nu;, padahal faktor 2/(&pi;x) bebas dari &nu;.</p>
  </details>

  <details>
  <summary><h3>D. Menyeleksi Y_nu(x) pada domain berlubang (cincin/annulus)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan suku Y<sub>&nu;</sub>(x) ketika domain fisik tidak memuat titik pusat r = 0 (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain cincin a &le; r &le; b dengan a &gt; 0</li>
    <li>Tidak ada alasan fisis membuang Y<sub>&nu;</sub>(x)</li>
    <li>Dua konstanta c<sub>1</sub>, c<sub>2</sub> ditentukan oleh dua syarat batas di r = a dan r = b</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa berongga atau membran berbentuk cincin, titik r = 0 berada di luar domain sehingga singularitas Y<sub>&nu;</sub> di nol tidak melanggar sifat fisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun sistem 2&times;2 dari y(a) dan y(b) lalu selesaikan determinan koefisien c<sub>1</sub> dan c<sub>2</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada persamaan suhu stasioner cincin 1 &le; r &le; 2 dengan solusi c<sub>1</sub>J<sub>0</sub>(r) + c<sub>2</sub>Y<sub>0</sub>(r), kedua konstanta tetap aktif karena r = 0 tidak termasuk domain. Latihan: tentukan syarat apakah Y<sub>0</sub>(r) dipertahankan pada selang 0,5 &le; r &le; 3. (Kunci: dipertahankan karena r = 0 berada di luar selang.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik penuh persamaan transendental determinan cincin diringkas pada konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan aturan Bab 12C agar pembaca tidak otomatis membuang Y<sub>&nu;</sub> tanpa memeriksa domain.</p>

  <h4>Kesalahan umum</h4>
  <p>Otomatis menyetel c<sub>2</sub> = 0 pada setiap soal Bessel termasuk geometri cincin berlubang.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ordo dan nilai sampel Y0, Y1, Y2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tanda dan magnitudo Y<sub>0</sub>, Y<sub>1</sub>, Y<sub>2</sub> pada x = 0,5 hingga 3 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Y<sub>0</sub>(x) memotong sumbu di x &approx; 0,894</li>
    <li>Y<sub>1</sub>(x) memotong sumbu di x &approx; 2,197</li>
    <li>Hubungan rekurensi identik dengan fungsi J<sub>&nu;</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Y<sub>n</sub>(x) memenuhi relasi rekurensi yang persis sama dengan J<sub>n</sub>(x), termasuk Y<sub>n+1</sub> = (2n/x)Y<sub>n</sub> &minus; Y<sub>n&minus;1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji Y<sub>2</sub>(x) = (2/x)Y<sub>1</sub>(x) &minus; Y<sub>0</sub>(x) pada nilai sampel yang tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2: (2/2)Y<sub>1</sub>(2) &minus; Y<sub>0</sub>(2) = &minus;0,10703 &minus; 0,51038 = &minus;0,61741, cocok dengan nilai Y<sub>2</sub>(2) = &minus;0,61741. Latihan: hitung Y<sub>2</sub>(1) dari Y<sub>0</sub>(1) = 0,08826 dan Y<sub>1</sub>(1) = &minus;0,78121. (Kunci: 2(&minus;0,78121) &minus; 0,08826 = &minus;1,65068.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel terpadu dirangkum terpusat pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat verifikasi rekurensi Bab 7 untuk kedua jenis fungsi Bessel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada relasi Y<sub>0</sub>&prime;(x) = &minus;Y<sub>1</sub>(x) menjadi +Y<sub>1</sub>(x).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Perilaku di titik nol dan tak hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bentuk asimtotik fungsi Bessel di dua ekstrem domain (x menuju 0+ dan x menuju tak hingga) sebagai alat penaksir cepat perilaku solusi.</p>

  <details>
  <summary><h3>A. Bentuk asimtotik di dekat x = 0+</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis suku terdepan J<sub>&nu;</sub>(x) dan Y<sub>&nu;</sub>(x) ketika x &rarr; 0<sup>+</sup> (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>&nu;</sub>(x) ~ (x/2)<sup>&nu;</sup> / &Gamma;(&nu;+1) untuk &nu; &ge; 0</li>
    <li>Y<sub>0</sub>(x) ~ (2/&pi;) ln(x/2)</li>
    <li>Y<sub>&nu;</sub>(x) ~ &minus;[&Gamma;(&nu;)/&pi;] (2/x)<sup>&nu;</sup> untuk &nu; &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan di dekat titik asal diperoleh dari suku berderajat paling rendah pada deret Frobenius dan ekspansi logaritma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai x kecil ke suku terdepan dan abaikan suku orde x<sup>2</sup> lebih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 0,1: J<sub>1</sub>(0,1) ~ 0,05 (eksak 0,049938); Y<sub>1</sub>(0,1) ~ &minus;2/(0,1&pi;) = &minus;6,3662 (eksak &minus;6,45895). Latihan: taksir J<sub>2</sub>(0,2) dengan suku terdepan. (Kunci: (0,1)<sup>2</sup>/2! = 0,005.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengambil suku pertama (leading order), bukan koreksi orde kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk mengecek syarat batas keterbatasan di r = 0 pada Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi Y<sub>0</sub> ~ &minus;1/x yang salah bentuk untuk ordo nol.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk asimtotik untuk x besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai J<sub>&nu;</sub>(x) dan Y<sub>&nu;</sub>(x) untuk x &gg; 1 dengan gelombang teredam 1/&radic;x (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>&nu;</sub>(x) ~ &radic;(2/(&pi;x)) cos(x &minus; &nu;&pi;/2 &minus; &pi;/4)</li>
    <li>Y<sub>&nu;</sub>(x) ~ &radic;(2/(&pi;x)) sin(x &minus; &nu;&pi;/2 &minus; &pi;/4)</li>
    <li>Peluruhan selubung amplitudo proporsional terhadap x<sup>&minus;1/2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk argumen jauh lebih besar dari &nu;<sup>2</sup>, suku &minus;&nu;<sup>2</sup>/x<sup>2</sup> pada bentuk normal menghilang dan substitusi u = &radic;x y menghasilkan u&Prime; + u &approx; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo A(x) = &radic;(2/(&pi;x)) dan fase &phi; = x &minus; &nu;&pi;/2 &minus; &pi;/4, lalu evaluasi kosinus atau sinusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 0 di x = 10: A = &radic;(2/(10&pi;)) = 0,25231; fase 10 &minus; &pi;/4 = 9,2146 rad; cos(9,2146) = &minus;0,9777; taksiran &minus;0,2467 (eksak &minus;0,24594). Latihan: berapa rasio amplitudo selubung x = 16 terhadap x = 4? (Kunci: &radic;(4/16) = 1/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan deret asimtotik Hankel suku tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pola jarak antar nol pada Bab 8 dan penaksiran tepi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa pergeseran fase &minus;&pi;/4 sehingga taksiran letak nol melenceng sebesar 0,785.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran fase dan jarak antar nol besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir letak nol ke-k dari J<sub>&nu;</sub>(x) menggunakan fase kosinus &pi;/2 + (k&minus;1)&pi; (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>&nu;</sub>(x) &approx; 0 saat x &minus; &nu;&pi;/2 &minus; &pi;/4 = (k &minus; 1/2)&pi;</li>
    <li>Rumus taksir j<sub>&nu;,k</sub> &approx; (k + &nu;/2 &minus; 1/4)&pi;</li>
    <li>Jarak asimtotik antar dua nol berurutan mendekati &pi;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika x membesar, jarak antar nol berturut-turut J<sub>&nu;</sub>(x) menyusut atau mendekati &pi; &approx; 3,14159.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi &nu; dan indeks k ke rumus asimtotik (k + &nu;/2 &minus; 1/4)&pi; lalu bandingkan dengan nilai tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 0, k = 3: (3 &minus; 0,25)&pi; = 2,75&pi; = 8,6394 (eksak j<sub>0,3</sub> = 8,65373, galat 0,17%). Untuk k = 4: 3,75&pi; = 11,7810 (eksak 11,79153). Latihan: taksir j<sub>1,2</sub>. (Kunci: (2 + 0,5 &minus; 0,25)&pi; = 2,25&pi; = 7,0686 vs eksak 7,01559.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai nol tepat berpresisi tinggi dikumpulkan pada Bab 8 dan 11.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu memilih tebakan awal metode numerik untuk mencari nol tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda +&nu;/2 menjadi &minus;&nu;/2 yang memperbesar galat untuk ordo tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan transformasi u = sqrt(x) y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi persamaan Bessel menjadi bentuk normal u&Prime; + [1 &minus; (4&nu;<sup>2</sup>&minus;1)/(4x<sup>2</sup>)]u = 0 (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan suku turunan pertama y&prime;</li>
    <li>Kasus khusus &nu; = 1/2 membuat 4&nu;<sup>2</sup> &minus; 1 = 0 tepat</li>
    <li>Intuisi langsung mengapa solusi ordo 1/2 eksak berupa sin dan cos</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Liouville u(x) = x<sup>1/2</sup>y(x) menghilangkan suku y&prime; sehingga menampilkan langsung perilaku gelombang pada x besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y = x<sup>&minus;1/2</sup>u, y&prime;, dan y&Prime;, lalu substitusi ke bentuk normal Bessel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2: 4(1/4) &minus; 1 = 0 sehingga u&Prime; + u = 0 tepat untuk seluruh x &gt; 0, menghasilkan y = (c<sub>1</sub>sin x + c<sub>2</sub>cos x)/&radic;x. Latihan: hitung koefisien 1/x<sup>2</sup> untuk &nu; = 3/2. (Kunci: &minus;(9&minus;1)/4 = &minus;2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai pembuktian ringkas sifat osilasi dan ordo setengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan eksplisit Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis u = x y alih-alih x<sup>1/2</sup>y sehingga suku turunan pertama gagal terhapus.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penaksiran asimtotik dan galat relatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketelitian pendekatan titik asal dan pendekatan tak hingga pada daerah transisi x = 2 sampai 10 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif |taksiran &minus; eksak| / |eksak|</li>
    <li>Wilayah x &lt; 0,5 dikuasai deret daya</li>
    <li>Wilayah x &gt; 4 dikuasai gelombang teredam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu rumus sederhana tunggal yang terbaik di seluruh garis bilangan; daerah tengah x &isin; [1, 3] memerlukan lebih banyak suku deret atau tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat relatif masing-masing pendekatan terhadap nilai referensi eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 2, taksiran asimtotik J<sub>0</sub>(2) memberi &radic;(1/&pi;)cos(2&minus;&pi;/4) = 0,56419(0,34857) = 0,1967 vs eksak 0,22389 (galat 12,1%). Latihan: mengapa galat asimtotik mengecil drastis di x = 10? (Kunci: karena suku sisa O(1/x) mengecil lima kali lipat dibanding x = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan fungsi Bessel di x besar di tepi membran dibahas terapan di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori deret (Bab 2–3) dengan penaksiran praktis (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus asimtotik x besar di x = 0,5 yang berada jauh di luar syarat x &gg; 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Hubungan rekursi fungsi Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan seluruh identitas turunan dan hubungan rekursi tiga suku fungsi Bessel sehingga pembaca dapat berpindah antar ordo serta mengintegralkan ekspresi Bessel secara aljabar.</p>

  <details>
  <summary><h3>A. Identitas turunan x^nu J_nu dan x^-nu J_nu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan d/dx[x<sup>&nu;</sup>J<sub>&nu;</sub>(x)] = x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub>(x) dan d/dx[x<sup>&minus;&nu;</sup>J<sub>&nu;</sub>(x)] = &minus;x<sup>&minus;&nu;</sup>J<sub>&nu;+1</sub>(x) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi suku demi suku deret daya</li>
    <li>Faktorisasi x<sup>2k+2&nu;&minus;1</sup> dan x<sup>2k&minus;1</sup></li>
    <li>Kasus khusus &nu; = 0 memberi J<sub>0</sub>&prime;(x) = &minus;J<sub>1</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua identitas turunan dasar menjadi sumber semua relasi rekurensi dan rumus integral dasar fungsi Bessel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan deret J<sub>&nu;</sub> dengan x<sup>&nu;</sup> atau x<sup>&minus;&nu;</sup>, turunkan terhadap x, lalu seragamkan indeks penjumlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 0: d/dx[J<sub>0</sub>(x)] = &minus;J<sub>1</sub>(x). Di x = 2, J<sub>0</sub>&prime;(2) = &minus;J<sub>1</sub>(2) = &minus;0,576725. Latihan: tuliskan d/dx[x J<sub>1</sub>(x)]. (Kunci: x J<sub>0</sub>(x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku identik bila J<sub>&nu;</sub> diganti Y<sub>&nu;</sub>; pembuktian khusus Y<sub>&nu;</sub> tidak diulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan langsung relasi penjumlahan dan pengurangan pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada d/dx[x<sup>&minus;&nu;</sup>J<sub>&nu;</sub>(x)] sehingga keliru menulis J<sub>0</sub>&prime; = +J<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Relasi rekursi tiga suku antar ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan J<sub>&nu;&minus;1</sub>(x) + J<sub>&nu;+1</sub>(x) = (2&nu;/x)J<sub>&nu;</sub>(x) dan J<sub>&nu;&minus;1</sub>(x) &minus; J<sub>&nu;+1</sub>(x) = 2J<sub>&nu;</sub>&prime;(x) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjabaran aturan perkalian pada dua identitas Subbab A</li>
    <li>Penjumlahan untuk memperoleh turunan J<sub>&nu;</sub>&prime;</li>
    <li>Pengurangan untuk mengeliminasi turunan J<sub>&nu;</sub>&prime;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi tiga suku memungkinkan perhitungan J<sub>2</sub>, J<sub>3</sub>, &hellip; hanya dari nilai J<sub>0</sub> dan J<sub>1</sub> tanpa mengevaluasi ulang deret daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan x<sup>&nu;</sup>J<sub>&nu;</sub>&prime; + &nu;x<sup>&nu;&minus;1</sup>J<sub>&nu;</sub> = x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub> dan x<sup>&minus;&nu;</sup>J<sub>&nu;</sub>&prime; &minus; &nu;x<sup>&minus;&nu;&minus;1</sup>J<sub>&nu;</sub> = &minus;x<sup>&minus;&nu;</sup>J<sub>&nu;+1</sub>, lalu jumlah dan kurangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &nu; = 1, x = 2: J<sub>2</sub>(2) = (2/2)J<sub>1</sub>(2) &minus; J<sub>0</sub>(2) = 0,576725 &minus; 0,223891 = 0,352834. Latihan: hitung J<sub>3</sub>(2) dari J<sub>1</sub>(2) = 0,576725 dan J<sub>2</sub>(2) = 0,352834. (Kunci: (4/2)(0,352834) &minus; 0,576725 = 0,128943.)</p>

  <h4>Batas Cakupan</h4>
  <p>Stabilitas numerik rekurensi maju versus mundur (algoritma Miller) hanya disinggung sebagai catatan kehati-hatian.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam evaluasi cepat tabel Bab 11 dan integrasi ortogonalitas Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis J<sub>n+1</sub> = (2(n+1)/x)J<sub>n</sub> &minus; J<sub>n&minus;1</sub> karena keliru memakai indeks n+1 alih-alih n.</p>
  </details>

  <details>
  <summary><h3>C. Aturan integrasi langsung bentuk x^p J_q(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegralkan &int; x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub>(x) dx dan &int; x<sup>&minus;&nu;</sup>J<sub>&nu;+1</sub>(x) dx secara langsung (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membalik identitas turunan Subbab A</li>
    <li>Kasus kunci &int; x J<sub>0</sub>(x) dx = x J<sub>1</sub>(x) + C</li>
    <li>Kasus &int; x<sup>3</sup>J<sub>0</sub>(x) dx dengan integrasi parsial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak integral koefisien Fourier-Bessel dapat dihitung secara eksak dengan mengenali pola x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pangkat lebih tinggi, pilih u = x<sup>p&minus;&nu;</sup> dan dv = x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub>(x) dx lalu terapkan integrasi parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung &int;<sub>0</sub><sup>2</sup> x J<sub>0</sub>(x) dx = [x J<sub>1</sub>(x)]<sub>0</sub><sup>2</sup> = 2(0,576725) = 1,153450. Latihan: hitung &int;<sub>0</sub><sup>2,40483</sup> x J<sub>0</sub>(x) dx. (Kunci: 2,40483 &middot; J<sub>1</sub>(2,40483) = 2,40483(0,51915) = 1,24847.)</p>

  <h4>Batas Cakupan</h4>
  <p>Integral tentu pada batas tak hingga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung koefisien ekspansi pada Bab 9 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan faktor pembagi &lambda; saat mengintegralkan &int; x J<sub>0</sub>(&lambda;x) dx = (x/&lambda;)J<sub>1</sub>(&lambda;x) + C.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi silang turunan J1 dan J2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung J<sub>1</sub>&prime;(x) dengan dua rumus berbeda dan memastikan konsistensinya (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>1</sub>&prime;(x) = J<sub>0</sub>(x) &minus; J<sub>1</sub>(x)/x</li>
    <li>J<sub>1</sub>&prime;(x) = [J<sub>0</sub>(x) &minus; J<sub>2</sub>(x)] / 2</li>
    <li>Uji nilai di x = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Adanya beberapa bentuk setara memungkinkan pemeriksaan silang aritmatika tanpa membuka kunci jawaban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai tabel J<sub>0</sub>, J<sub>1</sub>, J<sub>2</sub> ke kedua rumus dan bandingkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 2: rumus 1 memberi 0,223891 &minus; 0,576725/2 = &minus;0,064472; rumus 2 memberi (0,223891 &minus; 0,352834)/2 = &minus;0,064472 (identik). Latihan: hitung J<sub>1</sub>&prime;(3) jika J<sub>0</sub>(3) = &minus;0,260052 dan J<sub>1</sub>(3) = 0,339059. (Kunci: &minus;0,260052 &minus; 0,113020 = &minus;0,373072.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa satu titik sampel; sifat titik ekstrem dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca memeriksa turunan pada syarat batas Neumann Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira J<sub>1</sub>&prime;(x) = &minus;J<sub>2</sub>(x) karena menggeneralisasi J<sub>0</sub>&prime; = &minus;J<sub>1</sub> secara keliru.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penurunan rekurensi mundur dan stabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami risiko kehilangan angka penting saat menghitung rekurensi maju untuk x kecil dan &nu; besar (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian oleh x kecil memperbesar galat pembulatan</li>
    <li>Rekurensi maju J<sub>n+1</sub> = (2n/x)J<sub>n</sub> &minus; J<sub>n&minus;1</sub></li>
    <li>Uji numerik di x = 1 menuju J<sub>4</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena J<sub>n</sub>(x) meluruh cepat ketika n &gt; x, selisih dua bilangan besar yang hampir sama dalam rekurensi maju rentan mengalami pembatalan signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan rekurensi maju dari J<sub>0</sub> dan J<sub>1</sub> sambil memantau jumlah digit signifikan yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 1: J<sub>2</sub> = 2(0,440051) &minus; 0,765198 = 0,114904 (eksak 0,114903); bila J<sub>0</sub> dan J<sub>1</sub> dibulatkan 3 desimal (0,765 dan 0,440), J<sub>2</sub> = 0,115 (galat 0,08%), namun untuk J<sub>3</sub> galat relatif melompat. Latihan: hitung J<sub>3</sub>(1) dari nilai eksak 6 desimal. (Kunci: 4(0,114903) &minus; 0,440051 = 0,019561.)</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi presisi penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi kesadaran numerik ketika mengisi tabel Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan kasar di awal rekurensi lalu mengharapkan hasil akurat pada ordo lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan ordo pada persamaan diferensial terkait</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan y&Prime; + x<sup>m</sup>y = 0 ke fungsi Bessel menggunakan substitusi daya (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum persamaan Bessel terskala</li>
    <li>Contoh persamaan Airy y&Prime; + xy = 0 berordo &nu; = 1/3</li>
    <li>Identifikasi pangkat x dan koefisien</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak persamaan fisika tidak langsung berbentuk Bessel, tetapi dapat dipetakan menjadi y = x<sup>a</sup>Z<sub>&nu;</sub>(bx<sup>c</sup>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter dengan rumus standar untuk membaca nilai ordo &nu;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk y&Prime; + xy = 0, substitusi y = x<sup>1/2</sup>u dan z = (2/3)x<sup>3/2</sup> menghasilkan Bessel ordo &nu; = 1/3. Latihan: tuliskan solusi umumnya. (Kunci: y = x<sup>1/2</sup>[c<sub>1</sub>J<sub>1/3</sub>((2/3)x<sup>3/2</sup>) + c<sub>2</sub>J<sub>&minus;1/3</sub>((2/3)x<sup>3/2</sup>)].)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi Airy sebagai topik mandiri tidak dibahas panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi ordo tak bulat Bab 14 dengan aplikasi mekanika.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru memakai &nu; = 1/2 alih-alih 1/3 karena lupa menghitung rasio 1/(2c) dengan c = 3/2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Nol fungsi Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji sifat, lokasi, dan peran akar-akar positif fungsi Bessel j_{nu,k} sebagai penentu nilai eigen pada berbagai masalah syarat batas.</p>

  <details>
  <summary><h3>A. Pemakaian nol pada syarat batas Dirichlet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan nilai eigen &lambda;<sub>k</sub> = j<sub>&nu;,k</sub>/R dari syarat batas y(R) = 0 (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat y(R) = 0 memberi J<sub>&nu;</sub>(&lambda;R) = 0</li>
    <li>Hubungan &lambda;<sub>k</sub> = j<sub>&nu;,k</sub> / R</li>
    <li>Tak hingga banyaknya nol riil positif terurut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi j<sub>&nu;,k</sub> menyatakan nol positif ke-k dari J<sub>&nu;</sub>(x), dengan j<sub>&nu;,1</sub> &lt; j<sub>&nu;,2</sub> &lt; j<sub>&nu;,3</sub> &lt; &hellip; &rarr; &infin;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan argumen &lambda;R dengan j<sub>&nu;,k</sub> lalu bagi dengan jari-jari domain R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada membran berjari-jari R = 0,5 m dengan ordo n = 0: &lambda;<sub>1</sub> = 2,40483/0,5 = 4,80966 m<sup>&minus;1</sup> dan &lambda;<sub>2</sub> = 5,52008/0,5 = 11,04016 m<sup>&minus;1</sup>. Latihan: hitung &lambda;<sub>1</sub> untuk R = 0,2 m dan n = 1. (Kunci: 3,83171/0,2 = 19,15855 m<sup>&minus;1</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat batas Neumann dan Robin disinggung khusus pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung frekuensi getaran membran Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira j<sub>0,1</sub> adalah 1 karena tertukar dengan J<sub>0</sub>(0) = 1.</p>
  </details>

  <details>
  <summary><h3>B. Nol positif pertama J0, J1, dan J2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk dan membandingkan letak tiga nol pertama untuk n = 0, 1, 2 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>j<sub>0,1</sub> = 2,40483; j<sub>0,2</sub> = 5,52008; j<sub>0,3</sub> = 8,65373</li>
    <li>j<sub>1,1</sub> = 3,83171; j<sub>1,2</sub> = 7,01559; j<sub>1,3</sub> = 10,17347</li>
    <li>j<sub>2,1</sub> = 5,13562; j<sub>2,2</sub> = 8,41724; j<sub>2,3</sub> = 11,61984</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k tetap, posisi nol bergeser ke kanan seiring naiknya ordo &nu;: j<sub>0,k</sub> &lt; j<sub>1,k</sub> &lt; j<sub>2,k</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selisih antar nol berurutan untuk memvalidasi keteraturan tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih nol J<sub>0</sub>: j<sub>0,2</sub> &minus; j<sub>0,1</sub> = 3,11525 dan j<sub>0,3</sub> &minus; j<sub>0,2</sub> = 3,13365 (keduanya mendekati &pi; &approx; 3,14159). Latihan: hitung selisih j<sub>1,2</sub> &minus; j<sub>1,1</sub>. (Kunci: 7,01559 &minus; 3,83171 = 3,18388.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup nol positif; nol negatif simetris &minus;j<sub>&nu;,k</sub> dan nol di x = 0 (untuk &nu; &gt; 0) tidak dihitung dalam indeks k.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi basis data perhitungan Bab 9, 15, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung x = 0 sebagai nol pertama j<sub>1,1</sub>, padahal konvensi j<sub>&nu;,1</sub> hanya mencatat nol positif.</p>
  </details>

  <details>
  <summary><h3>C. Sifat saling berselang-seling (interlacing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema pemisahan nol bahwa di antara dua nol berurutan J<sub>&nu;</sub> terdapat tepat satu nol J<sub>&nu;+1</sub> (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan j<sub>&nu;,k</sub> &lt; j<sub>&nu;+1,k</sub> &lt; j<sub>&nu;,k+1</sub></li>
    <li>Implikasi langsung dari teorema Rolle pada x<sup>&minus;&nu;</sup>J<sub>&nu;</sub></li>
    <li>Pengecekan cepat nilai tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena turunan x<sup>&minus;&nu;</sup>J<sub>&nu;</sub> adalah &minus;x<sup>&minus;&nu;</sup>J<sub>&nu;+1</sub>, teorema Rolle menjamin satu akar J<sub>&nu;+1</sub> di antara setiap pasang akar positif berurutan J<sub>&nu;</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan nol dua ordo berturutan untuk memastikan tidak ada nol yang terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan berselang: j<sub>0,1</sub> (2,405) &lt; j<sub>1,1</sub> (3,832) &lt; j<sub>0,2</sub> (5,520) &lt; j<sub>1,2</sub> (7,016) &lt; j<sub>0,3</sub> (8,654). Latihan: letakkan j<sub>2,1</sub> = 5,136 di antara dua nol J<sub>1</sub> yang tepat. (Kunci: j<sub>1,1</sub> = 3,832 &lt; j<sub>2,1</sub> = 5,136 &lt; j<sub>1,2</sub> = 7,016.)</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap tidak menggunakan fungsi Bessel jenis kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Memeriksa kelengkapan daftar nilai eigen pada masalah getaran Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengurutkan j<sub>2,1</sub> di sebelah kanan j<sub>0,2</sub> sehingga melanggar fakta 5,136 &lt; 5,520.</p>
  </details>

  <details>
  <summary><h3>D. Kesederhanaan akar positif J_nu(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan seluruh nol positif J<sub>&nu;</sub>(x) bersifat tunggal (tidak kembar) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Andaikan J<sub>&nu;</sub>(a) = 0 dan J<sub>&nu;</sub>&prime;(a) = 0 pada a &gt; 0</li>
    <li>Teorema ketunggalan ODE linier memaksa J<sub>&nu;</sub> &equiv; 0</li>
    <li>Kontradiksi dengan ketidaknol-an J<sub>&nu;</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap a &gt; 0 adalah titik biasa persamaan Bessel, syarat awal nol ganda di a hanya memiliki solusi trivial nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa saat J<sub>0</sub>(j<sub>0,k</sub>) = 0, turunannya J<sub>0</sub>&prime;(j<sub>0,k</sub>) = &minus;J<sub>1</sub>(j<sub>0,k</sub>) tidak pernah nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada j<sub>0,1</sub> = 2,40483, J<sub>1</sub>(2,40483) = +0,51915 &ne; 0; pada j<sub>0,2</sub> = 5,52008, J<sub>1</sub>(5,52008) = &minus;0,34026 &ne; 0. Latihan: mengapa J<sub>1</sub>(j<sub>0,k</sub>) berganti tanda setiap k naik? (Kunci: karena J<sub>0</sub> memotong sumbu melintang naik lalu turun secara bergantian.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan mengapa penyebut koefisien Fourier-Bessel pada Bab 9 tidak pernah nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin pembagian oleh [J<sub>&nu;+1</sub>(j<sub>&nu;,k</sub>)]<sup>2</sup> selalu sah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira akar kembar boleh terjadi pada fungsi osilasi seperti pada polinomial (x&minus;a)<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ordo pada rasio frekuensi nada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio frekuensi harmonik terhadap frekuensi dasar menggunakan rasio nol Bessel (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio f<sub>n,k</sub>/f<sub>0,1</sub> = j<sub>n,k</sub>/j<sub>0,1</sub></li>
    <li>Ketidakbulatan rasio membuat bunyi membran tak harmonik</li>
    <li>Perbandingan dengan senar 1D (rasio 1, 2, 3, &hellip;)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak seperti senar lurus yang rasio nadanya bilangan bulat, bunyi drum melingkar memiliki nada atas yang tidak merupakan kelipatan bulat nada dasarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi setiap j<sub>n,k</sub> dengan j<sub>0,1</sub> = 2,40483.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio terendah: f<sub>1,1</sub>/f<sub>0,1</sub> = 3,83171/2,40483 = 1,5933; f<sub>2,1</sub>/f<sub>0,1</sub> = 5,13562/2,40483 = 2,1355; f<sub>0,2</sub>/f<sub>0,1</sub> = 5,52008/2,40483 = 2,2954. Latihan: hitung rasio f<sub>0,3</sub>/f<sub>0,1</sub>. (Kunci: 8,65373/2,40483 = 3,5985.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan lengkap pada membran dimodelkan terperinci pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan relevansi fisik langsung dari tabel nol Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka modus melingkar kedua f<sub>0,2</sub> tepat berfrekuensi dua kali modus dasar f<sub>0,1</sub>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Ortogonalitas fungsi Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan sifat ortogonalitas berbobot x bagi keluarga fungsi Bessel pada [0, R], rumus norma eksak, dan prosedur ekspansi deret Fourier-Bessel.</p>

  <details>
  <summary><h3>A. Pernyataan ortogonalitas berbobot x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan menerapkan sifat ortogonalitas &int;<sub>0</sub><sup>R</sup> x J<sub>&nu;</sub>(&lambda;<sub>j</sub>x) J<sub>&nu;</sub>(&lambda;<sub>k</sub>x) dx = 0 untuk j &ne; k (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi bobot radial w(x) = x</li>
    <li>Kesamaan ordo &nu; untuk kedua faktor</li>
    <li>Syarat batas homogen di x = R</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Bessel dalam bentuk swaadjoin (xy&prime;)&prime; + (&lambda;<sup>2</sup>x &minus; &nu;<sup>2</sup>/x)y = 0 menjamin ortogonalitas terhadap bobot x pada [0, R].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua fungsi memiliki ordo &nu; yang sama dan nilai eigen berasal dari syarat batas yang sama di x = R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R = 1, &nu; = 0, nilai eigen &lambda;<sub>1</sub> = 2,40483 dan &lambda;<sub>2</sub> = 5,52008 memenuhi &int;<sub>0</sub><sup>1</sup> x J<sub>0</sub>(2,40483x) J<sub>0</sub>(5,52008x) dx = 0. Latihan: apakah J<sub>0</sub>(&lambda;<sub>1</sub>x) dan J<sub>1</sub>(&lambda;<sub>2</sub>x) otomatis ortogonal? (Kunci: tidak dijamin oleh teorema ini karena ordonya berbeda.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teori Sturm-Liouville umum dan pembuktian kelengkapan deret milik rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung dekomposisi kondisi awal pada Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor bobot x di dalam integral sehingga mencoba menghitung &int; J<sub>0</sub>(&lambda;<sub>j</sub>x) J<sub>0</sub>(&lambda;<sub>k</sub>x) dx.</p>
  </details>

  <details>
  <summary><h3>B. Rumus norma kuadrat fungsi Bessel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung norma &int;<sub>0</sub><sup>R</sup> x [J<sub>&nu;</sub>(&lambda;<sub>k</sub>x)]<sup>2</sup> dx = (R<sup>2</sup>/2) [J<sub>&nu;+1</sub>(&lambda;<sub>k</sub>R)]<sup>2</sup> pada syarat batas Dirichlet (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali (xy&prime;) ke dalam bentuk Bessel</li>
    <li>Evaluasi batas di x = 0 dan x = R</li>
    <li>Penggunaan J<sub>&nu;</sub>(j<sub>&nu;,k</sub>) = 0 dan J<sub>&nu;</sub>&prime;(j<sub>&nu;,k</sub>) = &minus;J<sub>&nu;+1</sub>(j<sub>&nu;,k</sub>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika J<sub>&nu;</sub>(&lambda;<sub>k</sub>R) = 0, norma kuadrat tereduksi secara rapi menjadi (R<sup>2</sup>/2)[J<sub>&nu;+1</sub>(j<sub>&nu;,k</sub>)]<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi R dan nilai J<sub>&nu;+1</sub>(j<sub>&nu;,k</sub>) langsung ke rumus norma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R = 1, &nu; = 0, k = 1: J<sub>1</sub>(2,40483) = 0,51915, sehingga norma = 0,5(0,51915)<sup>2</sup> = 0,13476. Untuk k = 2: J<sub>1</sub>(5,52008) = &minus;0,34026, sehingga norma = 0,05789. Latihan: hitung norma untuk R = 2, &nu; = 0, k = 1. (Kunci: 4 &times; 0,13476 = 0,53904.)</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus norma berbeda untuk syarat batas Neumann/Robin disajikan khusus di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung penyebut koefisien c<sub>k</sub> pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguadratkan jari-jari R atau lupa faktor 1/2.</p>
  </details>

  <details>
  <summary><h3>C. Koefisien deret Fourier-Bessel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien c<sub>k</sub> dari perluasan f(x) = &sum;<sub>k=1</sub><sup>&infin;</sup> c<sub>k</sub> J<sub>&nu;</sub>(j<sub>&nu;,k</sub> x/R) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi dalam c<sub>k</sub> = [2 / (R<sup>2</sup>[J<sub>&nu;+1</sub>(j<sub>&nu;,k</sub>)]<sup>2</sup>)] &int;<sub>0</sub><sup>R</sup> x f(x) J<sub>&nu;</sub>(j<sub>&nu;,k</sub> x/R) dx</li>
    <li>Uji keutuhan konvergensi di x = 0</li>
    <li>Contoh fungsi konstan f(x) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k, pembagian hasil kali dalam &lang;f, J<sub>&nu;</sub>(&lambda;<sub>k</sub>x)&rang; dengan norma kuadrat menghasilkan bobot modus k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral pembilang menggunakan Bab 7C lalu bagi dengan norma Subbab B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 1, &nu; = 0, R = 1: pembilang = J<sub>1</sub>(j<sub>0,k</sub>)/j<sub>0,k</sub>, sehingga c<sub>k</sub> = 2 / [j<sub>0,k</sub> J<sub>1</sub>(j<sub>0,k</sub>)]. Empat koefisien pertama: c<sub>1</sub> = 1,60197; c<sub>2</sub> = &minus;1,06480; c<sub>3</sub> = 0,85140; c<sub>4</sub> = &minus;0,72965. Latihan: jumlahkan c<sub>1</sub> + c<sub>2</sub> + c<sub>3</sub> + c<sub>4</sub> untuk menguji nilai di x = 0. (Kunci: 0,65892; berosilasi pelan mendekati 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fenomena Gibbs di tepi x = R hanya dicatat sebagai pengamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai penuh pada soal cerita Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa c<sub>k</sub> berganti tanda karena J<sub>1</sub>(j<sub>0,k</sub>) berganti tanda positif-negatif.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi ketelitian parsial dengan parseval/sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kualitas pendekatan jumlah parsial S<sub>N</sub>(x) pada beberapa titik dalam [0, R] (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi S<sub>1</sub>(0) = 1,60197 vs target 1</li>
    <li>Evaluasi S<sub>2</sub>(0) = 0,53717 vs target 1</li>
    <li>Evaluasi norma energi L<sup>2</sup> terbobot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena J<sub>0</sub>(0) = 1, jumlah parsial di titik pusat langsung sama dengan jumlah koefisien c<sub>k</sub>, yang mudah diperiksa secara manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan |f(x) &minus; S<sub>N</sub>(x)| di titik tengah serta pada energi &int;<sub>0</sub><sup>R</sup> x[f(x)]<sup>2</sup> dx = &sum; c<sub>k</sub><sup>2</sup> ||J<sub>k</sub>||<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 1, R = 1: energi eksak = &int;<sub>0</sub><sup>1</sup> x dx = 0,5. Sumbangan modus 1 = (1,60197)<sup>2</sup>(0,13476) = 0,3458 (69,2% energi). Sumbangan modus 2 = (&minus;1,06480)<sup>2</sup>(0,05789) = 0,0656 (13,1% energi). Latihan: hitung total persen energi dua modus pertama. (Kunci: 82,3%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pembuktian ketaksamaan Bessel abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis pemotongan suku pada Bab 16 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret salah hanya karena S<sub>2</sub>(0) = 0,537 belum dekat ke 1, padahal konvergensi fungsi konstan lambat di titik lompatan batas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun ekspansi untuk f(r) parabolik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integral pembilang untuk profil parabolik f(r) = 1 &minus; (r/R)<sup>2</sup> pada disk (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi parsial berulang x<sup>3</sup>J<sub>0</sub>(x)</li>
    <li>Nilai nol di tepi f(R) = 0 mempercepat peluruhan c<sub>k</sub></li>
    <li>Perbandingan konvergensi terhadap f(r) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena f(r) = 1 &minus; (r/R)<sup>2</sup> sudah memenuhi syarat batas nol di tepi r = R, deret Fourier-Besselnya konvergen jauh lebih cepat daripada fungsi konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan u = 1 &minus; x<sup>2</sup>/j<sub>k</sub><sup>2</sup> dan dv = x J<sub>0</sub>(x) dx lalu terapkan integrasi parsial dua kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R = 1, c<sub>k</sub> = 8 / [j<sub>0,k</sub><sup>3</sup> J<sub>1</sub>(j<sub>0,k</sub>)]. Untuk k = 1: c<sub>1</sub> = 8 / [(2,40483)<sup>3</sup>(0,51915)] = 1,10802. Latihan: taksir rasio |c<sub>2</sub>/c<sub>1</sub>|. (Kunci: sekitar (2,405/5,520)<sup>3</sup>(0,519/0,340) &approx; 0,126, jauh lebih kecil dari 0,665 pada f = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Detail simulasi penuh dilakukan pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ortogonalitas menuju getaran membran nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluruhan c<sub>k</sub> selalu O(1/k) tanpa memperhatikan kehalusan syarat batas fungsi f.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Bessel orde setengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menampilkan kasus istimewa ketika ordo Bessel bernilai setengah bulat (n + 1/2), sehingga solusi tereduksi secara eksak menjadi fungsi trigonometri sederhana.</p>

  <details>
  <summary><h3>A. Bentuk eksak sinus dan kosinus J_1/2 dan J_-1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan J<sub>1/2</sub>(x) = &radic;(2/(&pi;x)) sin x dan J<sub>&minus;1/2</sub>(x) = &radic;(2/(&pi;x)) cos x (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi &nu; = &plusmn;1/2 ke deret Bessel umum</li>
    <li>Identitas &Gamma;(k+3/2) = (2k+1)! &radic;&pi; / (2<sup>2k+1</sup>k!)</li>
    <li>Pengenalan deret Maclaurin sin x dan cos x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai &Gamma;(1/2) = &radic;&pi; membuat seluruh faktor 2<sup>2k</sup> dan k! pada deret Bessel saling menghilangkan sehingga tersisa faktorial ganjil atau genap murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan faktor &radic;(2/(&pi;x)) keluar dari tanda sigma lalu cocokkan deret dalam kurung dengan sin x atau cos x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 1: J<sub>1/2</sub>(1) = &radic;(2/&pi;) sin(1) = 0,79788(0,84147) = 0,671397; J<sub>&minus;1/2</sub>(1) = 0,79788(0,54030) = 0,431099. Latihan: hitung J<sub>1/2</sub>(&pi;/2). (Kunci: &radic;(4/&pi;<sup>2</sup>)(1) = 2/&pi; &approx; 0,636620.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi Bessel bola j<sub>n</sub>(x) = &radic;(&pi;/(2x))J<sub>n+1/2</sub>(x) hanya disebutkan sebagai kaitan notasi.</p>

  <h4>Keterkaitan</h4>
  <p>Ditempel langsung pada latihan orde tak bulat Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menaruh x di bawah akar sehingga menulis &radic;(2/&pi;) sin x tanpa faktor 1/&radic;x.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan J_3/2 dan J_-3/2 via rekurensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan relasi tiga suku untuk membangun J<sub>3/2</sub>(x) dan J<sub>&minus;3/2</sub>(x) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>3/2</sub>(x) = (1/x)J<sub>1/2</sub>(x) &minus; J<sub>&minus;1/2</sub>(x)</li>
    <li>Hasil akhir J<sub>3/2</sub>(x) = &radic;(2/(&pi;x)) [(sin x)/x &minus; cos x]</li>
    <li>J<sub>&minus;3/2</sub>(x) = &radic;(2/(&pi;x)) [&minus;(cos x)/x &minus; sin x]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua fungsi Bessel ordo setengah bulat (n+1/2) merupakan fungsi elementer yang terdiri dari polinomial dalam 1/x dikalikan sin x dan cos x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan &nu; = 1/2 ke J<sub>&nu;+1</sub> = (2&nu;/x)J<sub>&nu;</sub> &minus; J<sub>&nu;&minus;1</sub> untuk memperoleh J<sub>3/2</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 1: J<sub>3/2</sub>(1) = &radic;(2/&pi;)(sin 1 &minus; cos 1) = 0,79788(0,30117) = 0,240298. Di x = 2: J<sub>3/2</sub>(2) = &radic;(1/&pi;)(sin 2 / 2 &minus; cos 2) = 0,491294. Latihan: hitung limit J<sub>3/2</sub>(x) saat x &rarr; 0<sup>+</sup>. (Kunci: 0 karena (sin x)/x &minus; cos x ~ x<sup>2</sup>/3 sehingga dikali x<sup>&minus;1/2</sup> menuju 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum Rayleigh untuk ordo n+1/2 sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar evaluasi cepat Bab 14A.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda negatif pada suku &minus;cos x sehingga gagal mendapatkan limit nol di x = 0.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa suku logaritma hilang pada ordo setengah bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara aljabar bahwa selisih akar 2&nu; = 2n+1 ganjil pada Bessel setengah bulat tidak menghasilkan suku ln x (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rekurensi melompat dua langkah m = 2, 4, &hellip;</li>
    <li>Selisih akar ganjil tidak pernah tercapai pada langkah genap</li>
    <li>Kedua seri Frobenius J<sub>n+1/2</sub> dan J<sub>&minus;(n+1/2)</sub> bebas linier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun selisih akar r<sub>1</sub> &minus; r<sub>2</sub> = 2n+1 adalah bilangan bulat, nilai tersebut ganjil sedangkan rekurensi hanya menyentuh m genap, sehingga koefisien tak pernah dibagi nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa m = 2k &ne; 2n+1 untuk seluruh bilangan bulat k dan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &nu; = 1/2, r<sub>1</sub> = 1/2 dan r<sub>2</sub> = &minus;1/2 (selisih 1 ganjil). Pada langkah Frobenius untuk r<sub>2</sub> = &minus;1/2, koefisien a<sub>1</sub> bebas (bukan nol) tetapi dipilih 0 sehingga diperoleh murni cos x. Latihan: periksa apakah &nu; = 5/2 menghasilkan suku ln x. (Kunci: tidak, karena 2&nu; = 5 ganjil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk Bessel; persamaan Frobenius umum dengan selisih ganjil tetap harus diperiksa satu per satu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan terbuka Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal aturan umum 'selisih bulat = wajib ln x' tanpa mengecek koefisien nol pada suku ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Wronskian orde setengah bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung langsung W(J<sub>1/2</sub>, J<sub>&minus;1/2</sub>)(x) = &minus;2/(&pi;x) tanpa rumus Gamma (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan J<sub>1/2</sub> dan J<sub>&minus;1/2</sub> menggunakan aturan perkalian</li>
    <li>Pembatalan suku silang sin x cos x</li>
    <li>Identitas sin<sup>2</sup>x + cos<sup>2</sup>x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian langsung trigonometri memvalidasi kebenaran rumus umum Wronskian Bab 4F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis u = sin x, v = cos x, gunakan sifat W(f u, f v) = f<sup>2</sup> W(u, v) dengan f = &radic;(2/(&pi;x)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>W(sin x, cos x) = &minus;sin<sup>2</sup>x &minus; cos<sup>2</sup>x = &minus;1, sehingga W(J<sub>1/2</sub>, J<sub>&minus;1/2</sub>) = (2/(&pi;x))(&minus;1) = &minus;2/(&pi;x). Latihan: hitung W(J<sub>1/2</sub>, Y<sub>1/2</sub>)(x) jika Y<sub>1/2</sub> = &minus;J<sub>&minus;1/2</sub>. (Kunci: +2/(&pi;x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi aljabar murni untuk n = 0; kasus n &ge; 1 mengikuti rumus umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke identitas Wronskian Bab 4F dan 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menurunkan faktor 1/&radic;x secara terpisah padahal suku itu terhapus otomatis oleh f<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari nol eksak J_1/2 dan J_-1/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nol eksak J<sub>1/2</sub>(x) dan J<sub>&minus;1/2</sub>(x) lalu membandingkannya dengan nol J<sub>0</sub> dan J<sub>1</sub> (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nol positif J<sub>1/2</sub> adalah k&pi; (k = 1, 2, 3, &hellip;)</li>
    <li>Nol positif J<sub>&minus;1/2</sub> adalah (k &minus; 1/2)&pi;</li>
    <li>Pemeriksaan posisi j<sub>0,1</sub> &lt; j<sub>1/2,1</sub> &lt; j<sub>1,1</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nol eksak orde setengah memberikan patokan jangkar presisi untuk memeriksa letak nol orde bulat tetangganya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan sin x = 0 dan cos x = 0 untuk x &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>j<sub>1/2,1</sub> = &pi; = 3,14159 terletak tepat di antara j<sub>0,1</sub> = 2,40483 dan j<sub>1,1</sub> = 3,83171. Latihan: bandingkan j<sub>1/2,2</sub> = 2&pi; terhadap j<sub>0,2</sub> dan j<sub>1,2</sub>. (Kunci: 5,52008 &lt; 6,28319 &lt; 7,01559.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nol J<sub>3/2</sub> memenuhi persamaan transendental tan x = x yang tidak berbentuk tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman keteraturan monoton j<sub>&nu;,k</sub> terhadap &nu;.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan x = 0 sebagai nol pertama j<sub>1/2,1</sub>.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan ordo pada gelombang sferis sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa persamaan radial gelombang bola r<sup>2</sup>R&Prime; + 2rR&prime; + (k<sup>2</sup>r<sup>2</sup> &minus; l(l+1))R = 0 menghasilkan fungsi Bessel orde l+1/2 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi R(r) = r<sup>&minus;1/2</sup> y(kr)</li>
    <li>Konversi koefisien l(l+1) + 1/4 = (l + 1/2)<sup>2</sup></li>
    <li>Hubungan ke fungsi Bessel bola j<sub>l</sub>(kr)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk radial Helmholtz 3D selalu bergeser setengah satuan pada ordo Bessel sehingga solusinya selalu berbentuk elementer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan R = r<sup>&minus;1/2</sup>y ke persamaan bola lalu samakan konstanta bebas dengan &minus;&nu;<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk l = 0: &nu; = 1/2 memberi R = sin(kr)/(kr). Untuk l = 1: &nu; = 3/2. Latihan: tentukan &nu; untuk l = 2. (Kunci: &nu; = 5/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan harmonik bola yang menjadi wilayah Buku 11 (Legendre).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi pembaca yang melanjutkan ke Buku 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ordo persamaan bola adalah bilangan bulat l seperti pada kasus silinder.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel nilai fungsi Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengorganisasi nilai numerik rujukan J_n(x), Y_n(x), dan nol j_{n,k} dalam format tabel terverifikasi lengkap dengan prosedur interpolasi linier sederhana.</p>

  <details>
  <summary><h3>A. Kolom ordo dan struktur indeks tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang struktur kolom tabel fungsi Bessel agar rapi dan mudah dicari berdasarkan pasangan (x, &nu;) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan blok J<sub>n</sub>(x) dan Y<sub>n</sub>(x)</li>
    <li>Indeks ordo n = 0, 1, 2</li>
    <li>Ketelitian seragam lima hingga enam angka desimal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel rujukan mencegah kesalahan tanda dan membantu pembaca memverifikasi perhitungan manual maupun ekspansi deret.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris berdasarkan nilai x menaik dengan kolom tetap untuk tiap ordo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris kepala: x | J<sub>0</sub>(x) | J<sub>1</sub>(x) | J<sub>2</sub>(x) | Y<sub>0</sub>(x) | Y<sub>1</sub>(x). Latihan: mengapa baris x = 0 pada kolom Y<sub>0</sub> dan Y<sub>1</sub> tidak boleh diisi angka? (Kunci: karena kedua fungsi divergen ke &minus;&infin; di x = 0<sup>+</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat ordo bulat rendah; ordo tak bulat dicatat terpisah bila diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi utama bagi Bab 13, 15, 16, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur kolom nilai fungsi J<sub>n</sub>(x) dengan kolom letak akar j<sub>n,k</sub> dalam satu tabel tanpa keterangan jelas.</p>
  </details>

  <details>
  <summary><h3>B. Kolom nilai terverifikasi J0, J1, J2, Y0, Y1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca langsung nilai rujukan pada titik x = 0,5; 1; 2; 3; 4 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x = 0,5: J<sub>0</sub>=0,93847; J<sub>1</sub>=0,24227; J<sub>2</sub>=0,03060; Y<sub>0</sub>=&minus;0,44452; Y<sub>1</sub>=&minus;1,47147</li>
    <li>x = 1: J<sub>0</sub>=0,76520; J<sub>1</sub>=0,44005; J<sub>2</sub>=0,11490; Y<sub>0</sub>=0,08826; Y<sub>1</sub>=&minus;0,78121</li>
    <li>x = 2: J<sub>0</sub>=0,22389; J<sub>1</sub>=0,57673; J<sub>2</sub>=0,35283; Y<sub>0</sub>=0,51038; Y<sub>1</sub>=&minus;0,10703</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan angka acuan ini telah dihitung dari deret baku sehingga konsisten antar seluruh bab buku ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan baris x terdekat untuk pembacaan cepat atau interpolasi di antara dua titik bertetangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai lanjutan: x = 3: J<sub>0</sub>=&minus;0,26005, J<sub>1</sub>=0,33906, J<sub>2</sub>=0,48609, Y<sub>0</sub>=0,37685, Y<sub>1</sub>=0,32467. x = 4: J<sub>0</sub>=&minus;0,39715, J<sub>1</sub>=&minus;0,06604, J<sub>2</sub>=0,36413, Y<sub>0</sub>=&minus;0,01694, Y<sub>1</sub>=0,39793. Latihan: pada selang integer mana J<sub>0</sub> berganti tanda? (Kunci: antara x = 2 dan x = 3, tepat di j<sub>0,1</sub> = 2,40483.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai untuk x &gt; 4 dapat ditaksir dengan bentuk asimtotik Bab 6B.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam latihan Bab 13 dan penaksiran Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kolom Y<sub>1</sub> sebagai J<sub>1</sub> atau membalik tanda minus pada nilai negatif.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian dan interpolasi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan interpolasi linier untuk menaksir J<sub>0</sub>(1,5) dari nilai di x = 1 dan x = 2 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus interpolasi f(x<sub>0</sub>+h) &approx; f(x<sub>0</sub>) + [h/(x<sub>1</sub>&minus;x<sub>0</sub>)](f(x<sub>1</sub>)&minus;f(x<sub>0</sub>))</li>
    <li>Pengecekan kelengkungan kurva</li>
    <li>Pembandingan dengan deret pangkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linier cepat untuk taksiran kasar, tetapi pada daerah yang melengkung tajam akurasinya lebih rendah dibanding deret daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi titik x = 1 (0,76520) dan x = 2 (0,22389) dengan titik tengah x = 1,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Interpolasi memberi J<sub>0</sub>(1,5) &approx; (0,76520 + 0,22389)/2 = 0,49455. Deret 4 suku di x = 1,5 memberi 1 &minus; 0,5625 + 0,07910 &minus; 0,00494 = 0,51166 (eksak 0,51183; galat interpolasi 3,4%). Latihan: taksir J<sub>1</sub>(1,5) dengan interpolasi dari x = 1 dan 2. (Kunci: (0,44005 + 0,57673)/2 = 0,50839.)</p>

  <h4>Batas Cakupan</h4>
  <p>Metode interpolasi kubik atau spline tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemrosesan angka antara pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi jauh di luar selang tabel, misalnya memakai x = 1 dan 2 untuk menaksir x = 5.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi konsistensi tabel dengan rekurensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keutuhan satu baris tabel menggunakan relasi J<sub>2</sub>(x) = (2/x)J<sub>1</sub>(x) &minus; J<sub>0</sub>(x) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek baris x = 1, x = 2, dan x = 3</li>
    <li>Batas toleransi pembulatan &le; 0,00002</li>
    <li>Pendeteksian salah salin angka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas rekurensi bertindak sebagai checksum otomatis untuk mendeteksi kesalahan cetak atau salin di dalam tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (2/x)J<sub>1</sub>(x) &minus; J<sub>0</sub>(x) lalu bandingkan dengan kolom J<sub>2</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 3: (2/3)(0,33906) &minus; (&minus;0,26005) = 0,22604 + 0,26005 = 0,48609, tepat sama dengan tabel J<sub>2</sub>(3) = 0,48609. Latihan: cek baris x = 4. (Kunci: (2/4)(&minus;0,06604) &minus; (&minus;0,39715) = 0,36413, tepat cocok.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti analitik rekurensi pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan kualitas data sebelum dipakai di Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda kurang ganda saat J<sub>0</sub>(x) bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ordo dan tabel ringkas nol positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyalin dan memvalidasi tabel nol pertama j<sub>n,k</sub> serta nilai turunannya J<sub>n+1</sub>(j<sub>n,k</sub>) untuk perhitungan norma (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan (j<sub>0,k</sub>, J<sub>1</sub>(j<sub>0,k</sub>)) untuk k = 1..4</li>
    <li>k=1: (2,40483, 0,51915); k=2: (5,52008, &minus;0,34026)</li>
    <li>k=3: (8,65373, 0,27145); k=4: (11,79153, &minus;0,23246)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyediakan nilai J<sub>1</sub>(j<sub>0,k</sub>) berdampingan dengan j<sub>0,k</sub> mempercepat penghitungan koefisien Fourier-Bessel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai kolom kedua langsung ke dalam rumus c<sub>k</sub> dan norma Bab 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 2, norma pada R = 1 langsung diperoleh: 0,5(&minus;0,34026)<sup>2</sup> = 0,05789. Latihan: hitung norma pada R = 1 untuk k = 3. (Kunci: 0,5(0,27145)<sup>2</sup> = 0,03684.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ordo n &ge; 2 hanya dicantumkan nol pertamanya di Bab 8B.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam simulasi pendinginan silinder Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai J<sub>0</sub>(j<sub>0,k</sub>) (yang tentu saja 0) ke rumus norma sehingga menghasilkan pembagian dengan nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum fungsi Bessel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering muncul dalam penyelesaian soal fungsi Bessel beserta cara diagnosis cepat dan perbaikan sistematisnya.</p>

  <details>
  <summary><h3>A. Tertukar fungsi jenis pertama dan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tertukar antara J<sub>&nu;</sub> dan Y<sub>&nu;</sub> pada solusi umum maupun syarat batas (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri pembeda di x &rarr; 0<sup>+</sup></li>
    <li>Ciri pembeda Wronskian</li>
    <li>Gejala kesalahan saat menyusun konstanta syarat batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun kedua fungsi sama-sama osilasi teredam di x besar, perilakunya bertolak belakang di dekat titik nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji limit x &rarr; 0<sup>+</sup>: fungsi yang berhingga adalah J<sub>&nu;</sub> (&nu; &ge; 0), sedangkan yang divergen adalah Y<sub>&nu;</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika solusi ditulis y = c<sub>1</sub>J<sub>0</sub>(x) + c<sub>2</sub>Y<sub>0</sub>(x) dan diketahui y(0) = 5, memilih c<sub>1</sub> = 0 dan c<sub>2</sub> = 5 akan meledak ke &minus;&infin;. Perbaikan: c<sub>2</sub> = 0, c<sub>1</sub> = 5. Latihan: periksa apakah c<sub>2</sub> = 0 bila y(0) = 0 pada ordo &nu; = 1. (Kunci: ya, karena Y<sub>1</sub> divergen ke &minus;&infin;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan konseptual, bukan pengulangan teori Bab 4 dan 5.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi akurasi penyelesaian soal cerita Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Y<sub>0</sub>(0) = 1 karena menganggapnya sama seperti fungsi kosinus.</p>
  </details>

  <details>
  <summary><h3>B. Salah membaca ordo atau skala argumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kekeliruan membaca &nu;<sup>2</sup> sebagai &nu; serta &lambda;<sup>2</sup> sebagai &lambda; (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x<sup>2</sup>y&Prime; + xy&prime; + (16x<sup>2</sup> &minus; 9)y = 0</li>
    <li>Menarik akar &lambda; = &radic;16 = 4 dan &nu; = &radic;9 = 3</li>
    <li>Pemeriksaan dengan substitusi kembali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering pada tahap identifikasi adalah menyalin angka di persamaan langsung sebagai &lambda; atau &nu; tanpa menarik akar kuadrat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selalu bentuk (&lambda;x)<sup>2</sup> &minus; &nu;<sup>2</sup> sebelum memilih fungsi Bessel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah: J<sub>9</sub>(16x). Benar: J<sub>3</sub>(4x). Latihan: perbaiki solusi y = c<sub>1</sub>J<sub>4</sub>(25x) + c<sub>2</sub>Y<sub>4</sub>(25x) untuk x<sup>2</sup>y&Prime; + xy&prime; + (25x<sup>2</sup> &minus; 4)y = 0. (Kunci: &lambda; = 5 dan &nu; = 2, sehingga c<sub>1</sub>J<sub>2</sub>(5x) + c<sub>2</sub>Y<sub>2</sub>(5x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk bentuk baku Bessel parametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan Bab 1E dan 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai angka konstanta tanpa memeriksa pangkat dua pada definisi baku.</p>
  </details>

  <details>
  <summary><h3>C. Lupa syarat hingga di titik nol atau salah membuang Y_nu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan syarat batas r = 0 memaksa c<sub>2</sub> = 0 dan kapan geometri berlubang mewajibkan c<sub>2</sub> tetap ada (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain penuh 0 &le; r &le; R: buang Y<sub>&nu;</sub></li>
    <li>Domain cincin a &le; r &le; b (a &gt; 0): pertahankan Y<sub>&nu;</sub></li>
    <li>Menulis alasan fisik secara eksplisit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penghapusan suku dalam solusi umum harus disertai justifikasi domain dan keterbatasan fisis, bukan sekadar kebiasaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal: apakah r = 0 masuk domain, dan apakah besaran fisis harus berhingga di sana?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kawat silinder pejal suhu berhingga: buang Y<sub>0</sub>. Pada isolasi pipa berongga r<sub>in</sub> = 2 cm, r<sub>out</sub> = 5 cm: pertahankan keduanya. Latihan: bagaimana status Y<sub>1</sub> pada membran bundar penuh berjari-jari 1 m? (Kunci: dibuang karena r = 0 berada di dalam membran.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan disiplin batas domain sebelum masuk ke soal terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 5D, 15, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang Y<sub>&nu;</sub> pada masalah cincin sehingga hanya tersisa satu konstanta untuk dua syarat batas.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur pemeriksaan perbaikan empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar cek audit mandiri untuk mendeteksi kesalahan tanda, ordo, bobot, dan domain (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek &lambda; dan &nu; lewat bentuk (&lambda;x)<sup>2</sup> &minus; &nu;<sup>2</sup></li>
    <li>Langkah 2: cek apakah r = 0 ada di domain</li>
    <li>Langkah 3: cek bobot x pada integral ortogonalitas</li>
    <li>Langkah 4: cek satuan dan batas nilai |J<sub>n</sub>| &le; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cek singkat memangkas sebagian besar galat mekanis sebelum perhitungan panjang diselesaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat langkah secara berurutan pada setiap jawaban akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika integral energi menghasilkan angka negatif atau koefisien |J<sub>1</sub>| &gt; 1, hentikan dan telusuri kembali ke langkah 1 sampai 3. Latihan: dari keempat langkah, mana yang menangkap kesalahan &int;<sub>0</sub><sup>1</sup> J<sub>0</sub>(&lambda;<sub>1</sub>x) J<sub>0</sub>(&lambda;<sub>2</sub>x) dx = 0? (Kunci: langkah 3 karena bobot x hilang.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk audit hasil perhitungan Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai rubrik pemeriksaan di Bab 13 sampai 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan seluruh soal cerita hingga akhir tanpa satu pun verifikasi antara.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda bahaya pada turunan dan rekurensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi tiga miskonsepsi turunan paling umum: J<sub>0</sub>&prime;, J<sub>1</sub>&prime;, dan faktor skala &lambda; (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>0</sub>&prime;(&lambda;x) = &minus;&lambda;J<sub>1</sub>(&lambda;x), bukan &minus;J<sub>1</sub>(&lambda;x)</li>
    <li>J<sub>1</sub>&prime;(x) = J<sub>0</sub>(x) &minus; J<sub>1</sub>(x)/x, bukan &minus;J<sub>2</sub>(x)</li>
    <li>d/dx[x J<sub>1</sub>(x)] = x J<sub>0</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rantai untuk argumen &lambda;x sering terlupakan saat memakai tabel identitas untuk argumen x tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan selalu faktor turunan dalam d(&lambda;x)/dx = &lambda; secara terpisah di depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah: d/dx[J<sub>0</sub>(3x)] = &minus;J<sub>1</sub>(3x). Benar: &minus;3J<sub>1</sub>(3x). Latihan: perbaiki &int;<sub>0</sub><sup>1</sup> x J<sub>0</sub>(2x) dx = J<sub>1</sub>(2). (Kunci: (1/2) J<sub>1</sub>(2) = 0,288363.)</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk kembali penurunan formal di Bab 7A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah hitung pada syarat batas Neumann Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan aturan rantai ketika menyalin identitas turunan dari buku pegangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan orde bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal terpandu lengkap dengan pembahasan langkah demi langkah untuk fungsi Bessel berordo bulat (0, 1, dan 2).</p>

  <details>
  <summary><h3>A. Soal orde nol dan verifikasi syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah nilai batas Bessel orde nol secara utuh hingga bentuk konstanta (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi persamaan x<sup>2</sup>y&Prime; + xy&prime; + 4x<sup>2</sup>y = 0</li>
    <li>Syarat berhingga di x = 0 dan y(1) = 0,5</li>
    <li>Penentuan nilai c<sub>1</sub> dari tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan orde nol melatih alur lengkap: pilih bentuk solusi, hapus bagian singular, lalu substitusikan nilai tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan J<sub>0</sub>(2) = 0,223891 untuk menentukan c<sub>1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena y berhingga di 0, c<sub>2</sub> = 0 sehingga y(x) = c<sub>1</sub>J<sub>0</sub>(2x). Dari y(1) = c<sub>1</sub>J<sub>0</sub>(2) = 0,5 diperoleh c<sub>1</sub> = 0,5/0,223891 = 2,23323. Latihan: hitung y(0,5). (Kunci: 2,23323 &middot; J<sub>0</sub>(1) = 2,23323(0,765198) = 1,70886.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menangani ordo nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 1, 2, 4, dan 11 secara terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan J<sub>0</sub>(1) alih-alih J<sub>0</sub>(2) saat memasukkan syarat y(1) = 0,5.</p>
  </details>

  <details>
  <summary><h3>B. Soal orde satu dan sifat turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal orde satu dengan syarat nilai dan syarat turunan di titik x = 2 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; 1)y = 0</li>
    <li>Syarat y berhingga di 0 dan y(2) = 1,15345</li>
    <li>Perhitungan y&prime;(2) menggunakan Bab 7D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah konstanta ditemukan, nilai turunan dihitung lewat identitas tanpa menurunkan ulang deret pangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari c<sub>1</sub> dari J<sub>1</sub>(2) = 0,576725 lalu kalikan dengan J<sub>1</sub>&prime;(2) = &minus;0,064472.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh c<sub>1</sub> = 1,15345/0,576725 = 2,00000, sehingga y(x) = 2J<sub>1</sub>(x) dan y&prime;(2) = 2(&minus;0,064472) = &minus;0,128944. Latihan: hitung y(1). (Kunci: 2(0,440051) = 0,880102.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan suku Y<sub>1</sub> karena syarat keterbatasan di nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7D dan 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus J<sub>0</sub>&prime; = &minus;J<sub>1</sub> untuk menghitung turunan J<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran domain cincin (J dan Y)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem linier dua persamaan untuk menentukan c<sub>1</sub> dan c<sub>2</sub> pada selang [1, 2] (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan orde nol pada 1 &le; x &le; 2</li>
    <li>Syarat y(1) = 1 dan y(2) = 0</li>
    <li>Penyelesaian eliminasi 2&times;2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain yang tidak mencakup nol mempertahankan kedua fungsi J<sub>0</sub> dan Y<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis matriks koefisien dari J<sub>0</sub>(1)=0,76520, Y<sub>0</sub>(1)=0,08826, J<sub>0</sub>(2)=0,22389, Y<sub>0</sub>(2)=0,51038.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Determinan D = (0,76520)(0,51038) &minus; (0,08826)(0,22389) = 0,39054 &minus; 0,01976 = 0,37078. Dengan aturan Cramer: c<sub>1</sub> = 0,51038/0,37078 = 1,37650 dan c<sub>2</sub> = &minus;0,22389/0,37078 = &minus;0,60384. Latihan: uji nilai y(1) dari kedua konstanta. (Kunci: 1,37650(0,76520) &minus; 0,60384(0,08826) = 1,05330 &minus; 0,05330 = 1,00000.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem hanya berdimensi 2&times;2.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan teori Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus c<sub>2</sub> secara keliru sehingga tidak mungkin memenuhi kedua syarat batas sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan audit residu numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kembali solusi C pada syarat batas kedua y(2) = 0 dan memverifikasi Wronskian (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y(2) = 1,37650(0,22389) &minus; 0,60384(0,51038)</li>
    <li>Galat pembulatan kecil (&le; 10<sup>&minus;5</sup>)</li>
    <li>Pengecekan determinan tak nol karena W &ne; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit balik memastikan tidak ada kesalahan tanda pada aturan Cramer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil evaluasi ulang dengan nilai syarat batas target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>y(2) = 0,30818 &minus; 0,30819 = &minus;0,00001 (&approx; 0, hanya efek pembulatan 5 desimal). Latihan: mengapa determinan D pasti tidak nol jika titik batas cukup dekat? (Kunci: karena J<sub>0</sub> dan Y<sub>0</sub> bebas linier dan tidak saling sebanding.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan difokuskan pada metode eliminasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti prosedur audit mandiri Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutuskan pembulatan terlalu dini (misalnya 2 desimal) yang merusak keakuratan sistem 2&times;2.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret Bessel orde dua dari awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan koefisien a<sub>2</sub> dan a<sub>4</sub> dari persamaan Bessel orde 2 tanpa membuka rumus umum (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi rekurensi m(m+4)a<sub>m</sub> = &minus;a<sub>m&minus;2</sub></li>
    <li>Normalisasi a<sub>0</sub> = 1/8</li>
    <li>Pencocokan terhadap J<sub>2</sub>(1) = 0,114903</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memverifikasi pemahaman mekanisme rekurensi m(m + 2&nu;) secara mandiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung m = 2 dan m = 4 secara bertahap dari a<sub>0</sub> = 1/8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>m = 2: 12a<sub>2</sub> = &minus;a<sub>0</sub> &rarr; a<sub>2</sub> = &minus;1/96. m = 4: 32a<sub>4</sub> = &minus;a<sub>2</sub> &rarr; a<sub>4</sub> = +1/3072. Jadi J<sub>2</sub>(x) = x<sup>2</sup>/8 &minus; x<sup>4</sup>/96 + x<sup>6</sup>/3072 &minus; &hellip;. Latihan: hitung a<sub>6</sub>. (Kunci: m = 6 memberi 60a<sub>6</sub> = &minus;a<sub>4</sub> &rarr; a<sub>6</sub> = &minus;1/184.320.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada 4 suku pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan penguasaan Bab 3E sebelum masuk aplikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan faktor 2&nu; = 2 alih-alih 2&nu; = 4 ke dalam m(m + 2&nu;).</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan ordo dan integral tentu orde satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral &int;<sub>0</sub><sup>2</sup> x<sup>2</sup> J<sub>1</sub>(x) dx dengan identitas Bab 7A (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi &nu; = 2 pada rumus d/dx[x<sup>&nu;</sup>J<sub>&nu;</sub>] = x<sup>&nu;</sup>J<sub>&nu;&minus;1</sub></li>
    <li>Evaluasi batas atas x = 2 dan batas bawah x = 0</li>
    <li>Kesesuaian dengan J<sub>2</sub>(2) = 0,352834</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memadukan pangkat x<sup>&nu;</sup> dan indeks J<sub>&nu;&minus;1</sub> memungkinkan integrasi satu langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan &nu; = 2 sehingga antiturunan x<sup>2</sup>J<sub>1</sub>(x) adalah x<sup>2</sup>J<sub>2</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: [x<sup>2</sup>J<sub>2</sub>(x)]<sub>0</sub><sup>2</sup> = 4(0,352834) &minus; 0 = 1,411336. Latihan: hitung &int;<sub>0</sub><sup>1</sup> x<sup>2</sup>J<sub>1</sub>(x) dx. (Kunci: 1<sup>2</sup> &middot; J<sub>2</sub>(1) = 0,114903.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai identitas dasar tanpa integrasi parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi praktik integrasi Bab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan pangkat x menjadi x<sup>1</sup>J<sub>2</sub>(x) padahal eksponen harus sama dengan ordo hasil integrasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan orde tak bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterampilan pada fungsi Bessel berordo pecahan, baik kasus setengah bulat yang elementer maupun kasus ordo sepertiga yang memakai deret Gamma.</p>

  <details>
  <summary><h3>A. Soal orde setengah bulat elementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan x<sup>2</sup>y&Prime; + xy&prime; + (x<sup>2</sup> &minus; 1/4)y = 0 dengan syarat batas di x = &pi;/2 dan x = &pi; (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum y = [c<sub>1</sub> sin x + c<sub>2</sub> cos x]/&radic;x</li>
    <li>Substitusi x = &pi;/2 dan x = &pi;</li>
    <li>Penentuan c<sub>1</sub> dan c<sub>2</sub> secara eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ordo setengah menghasilkan perhitungan eksak dalam &pi; tanpa ketergantungan pada tabel numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan 1/&radic;x keluar lalu selesaikan sistem trigonometri sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika y(&pi;/2) = 2/&radic;&pi; dan y(&pi;) = 1/&radic;&pi;: dari x = &pi;/2 diperoleh c<sub>1</sub> = &radic;2; dari x = &pi; diperoleh &minus;c<sub>2</sub> = 1 sehingga c<sub>2</sub> = &minus;1. Latihan: tentukan nilai y(2&pi;). (Kunci: c<sub>2</sub>/&radic;(2&pi;) = &minus;1/&radic;(2&pi;).)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada &nu; = 1/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 10A dalam masalah nilai batas nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan nilai syarat batas dengan &radic;x saat menyelesaikan untuk c<sub>1</sub> dan c<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Soal orde sepertiga dengan deret Gamma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dua suku pertama deret J<sub>1/3</sub>(x) dan J<sub>&minus;1/3</sub>(x) lalu menafsirkan perilakunya di x = 0 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio suku k=1 terhadap k=0 adalah &minus;x<sup>2</sup> / [4(1 + &nu;)]</li>
    <li>Untuk &nu; = 1/3: faktor &minus;x<sup>2</sup>/(16/3) = &minus;3x<sup>2</sup>/16</li>
    <li>Untuk &nu; = &minus;1/3: faktor &minus;x<sup>2</sup>/(8/3) = &minus;3x<sup>2</sup>/8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung suku berturut-turut via rasio jauh lebih cepat dibanding mengevaluasi fungsi Gamma berulang kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan suku terdepan (x/2)<sup>&nu;</sup>/&Gamma;(&nu;+1) lalu tuliskan faktor [1 &minus; x<sup>2</sup>/(4(&nu;+1)) + &hellip;].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J<sub>1/3</sub>(x) = [(x/2)<sup>1/3</sup>/&Gamma;(4/3)][1 &minus; 3x<sup>2</sup>/16 + &hellip;]. Nilai referensi di x = 1: J<sub>1/3</sub>(1) = 0,730876 dan J<sub>&minus;1/3</sub>(1) = 0,606888. Latihan: tuliskan koefisien suku x<sup>2</sup> pada faktor kurung J<sub>&minus;1/3</sub>(x). (Kunci: &minus;3x<sup>2</sup>/8.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai &Gamma;(4/3) &approx; 0,89298 hanya dirujuk bila perlu nilai numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkonsolidasikan materi Bab 3C dan 4E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 1 + (&minus;1/3) menjadi 4/3 alih-alih 2/3.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran ordo 3/2 dan transformasi variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan x<sup>2</sup>y&Prime; + xy&prime; + (4x<sup>2</sup> &minus; 9/4)y = 0 dengan substitusi argumen 2x (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi &lambda; = 2 dan &nu; = 3/2</li>
    <li>Solusi umum c<sub>1</sub>J<sub>3/2</sub>(2x) + c<sub>2</sub>J<sub>&minus;3/2</sub>(2x)</li>
    <li>Evaluasi pada x = 1 menggunakan nilai Bab 10B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan reskalasi argumen &lambda;x dengan rumus tertutup ordo 3/2 memperlihatkan daya guna kedua konsep secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti x pada rumus J<sub>3/2</sub>(x) menjadi 2x, lalu evaluasi di x = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>J<sub>3/2</sub>(2&middot;1) = J<sub>3/2</sub>(2) = &radic;(1/&pi;)(sin 2 / 2 &minus; cos 2) = 0,491294. Latihan: jika syarat y(1) = 0,982588 dan c<sub>2</sub> = 0, tentukan c<sub>1</sub>. (Kunci: 0,982588 / 0,491294 = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke ordo 5/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1E dan Bab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti x menjadi 2x di bagian trigonometri tetapi lupa menggantinya di penyebut &radic;(&pi;x).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan perbandingan sifat di titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keterbatasan J<sub>&nu;</sub> dan J<sub>&minus;&nu;</sub> di x = 0 untuk &nu; = 1/3, 1/2, dan 3/2 (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua J<sub>&nu;</sub> (&nu; &gt; 0) bernilai 0 di x = 0</li>
    <li>Semua J<sub>&minus;&nu;</sub> (&nu; &gt; 0) divergen di x = 0</li>
    <li>Kecepatan divergensi meningkat seiring besarnya &nu;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku di titik asal menentukan suku mana yang harus dibuang bila masalah fisik menuntut solusi berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji eksponen terdepan x<sup>&minus;&nu;</sup> untuk membandingkan laju pertumbuhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 0,01: x<sup>&minus;1/3</sup> = 4,64; x<sup>&minus;1/2</sup> = 10; x<sup>&minus;3/2</sup> = 1000. Latihan: suku mana yang wajib dibuang bila y(0) berhingga pada ordo &nu; = 3/2? (Kunci: J<sub>&minus;3/2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis murni kualitatif-kuantitatif di dekat 0<sup>+</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas disiplin domain Bab 12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap J<sub>&minus;1/3</sub> berhingga di nol karena besarnya pecahan lebih kecil daripada 1.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ordo dari persamaan terskala Airy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ulang bahwa y = x<sup>1/2</sup>J<sub>1/3</sub>((2/3)x<sup>3/2</sup>) memiliki eksponen z = (2/3)x<sup>3/2</sup> yang konsisten (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi z = (2/3)x<sup>3/2</sup> memberi dz/dx = x<sup>1/2</sup></li>
    <li>Pola umum z = (2/(m+2))x<sup>(m+2)/2</sup> untuk y&Prime; + x<sup>m</sup>y = 0</li>
    <li>Uji m = 1 memberi &nu; = 1/3 dan m = 0 memberi &nu; = 1/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji khusus m = 0 (y&Prime; + y = 0) menjadi cara cepat untuk memverifikasi rumus pemetaan umum tanpa menghafal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi m = 0 ke rumus umum: z = x dan &nu; = 1/2, menghasilkan y = x<sup>1/2</sup>[c<sub>1</sub>J<sub>1/2</sub>(x) + c<sub>2</sub>J<sub>&minus;1/2</sub>(x)] = A sin x + B cos x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 2 (y&Prime; + x<sup>2</sup>y = 0): z = (2/4)x<sup>2</sup> = x<sup>2</sup>/2 dan &nu; = 1/(2+2) = 1/4. Latihan: tentukan z dan &nu; untuk y&Prime; + x<sup>4</sup>y = 0. (Kunci: z = x<sup>3</sup>/3 dan &nu; = 1/6.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji pemetaan rumus; tidak membahas sifat integral Airy.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7F dan memperluas jangkauan aplikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menaruh konstanta 2/3 di luar atau lupa membagi pangkat z dengan (m+2)/2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita getaran membran bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan getaran bebas membran drum bundar bertepi jepit menggunakan pemisahan variabel dan fungsi Bessel, lengkap dengan tafsir modus simetri radial.</p>

  <details>
  <summary><h3>A. Membaca model dan syarat batas membran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan deskripsi fisik membran bundar berjari-jari R dan kecepatan gelombang c menjadi masalah syarat batas (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gelombang radial u<sub>tt</sub> = c<sup>2</sup>(u<sub>rr</sub> + (1/r)u<sub>r</sub>)</li>
    <li>Syarat tepi jepit u(R, t) = 0</li>
    <li>Syarat keterbatasan di pusat r = 0 dan kondisi awal u(r,0) = f(r), u<sub>t</sub>(r,0) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk simpangan awal yang hanya bergantung pada jari-jari r (simetri aksial), bagian sudut bernilai konstan sehingga ordo Bessel adalah n = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh parameter fisik (R, c, f(r)) dan pastikan satuannya konsisten dalam SI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan R = 0,5 m, c = 20 m/s, dilepas dari diam dengan simpangan awal f(r). Latihan: mengapa kecepatan awal nol menghilangkan suku sin(&omega;<sub>k</sub>t)? (Kunci: karena turunan waktu di t = 0 memberi &omega;<sub>k</sub>B<sub>k</sub> = 0 sehingga B<sub>k</sub> = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan redaman udara dan gaya gravitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan penurunan Bab 1B secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan gelombang 1D u<sub>tt</sub> = c<sup>2</sup>u<sub>xx</sub> untuk membran silinder.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun solusi deret modus getaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi umum u(r, t) = &sum;<sub>k=1</sub><sup>&infin;</sup> A<sub>k</sub> J<sub>0</sub>(j<sub>0,k</sub> r/R) cos(c j<sub>0,k</sub> t / R) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan variabel u(r,t) = F(r)G(t)</li>
    <li>Penghapusan Y<sub>0</sub> karena keterbatasan di pusat</li>
    <li>Penentuan frekuensi sudut &omega;<sub>k</sub> = c j<sub>0,k</sub> / R</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap suku deret adalah modus getaran normal dengan lingkaran simpul (nodal circle) sebanyak k&minus;1 di dalam membran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan &lambda;<sub>k</sub> = j<sub>0,k</sub>/R lalu hitung &omega;<sub>k</sub> = c&lambda;<sub>k</sub> dan frekuensi f<sub>k</sub> = &omega;<sub>k</sub>/(2&pi;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modus dasar (k = 1) tidak memiliki lingkaran simpul dalam; modus kedua (k = 2) memiliki satu lingkaran simpul di r/R = j<sub>0,1</sub>/j<sub>0,2</sub> = 2,40483/5,52008 = 0,43565. Latihan: tentukan jari-jari lingkaran simpul modus kedua pada R = 0,5 m. (Kunci: 0,21783 m.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas modus simetri radial n = 0; modus bersudut n &ge; 1 hanya dirujuk rasio nadanya di Bab 8E.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 8A dan Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi &omega;<sub>k</sub> dengan 2&pi; saat diminta frekuensi dalam Hertz (Hz).</p>
  </details>

  <details>
  <summary><h3>C. Menghitung frekuensi dasar dan koefisien amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi f<sub>1</sub>, f<sub>2</sub> dan dua koefisien awal A<sub>1</sub>, A<sub>2</sub> untuk simpangan awal seragam f(r) = 0,01 m (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&omega;<sub>1</sub> = 20(2,40483)/0,5 = 96,193 rad/s</li>
    <li>f<sub>1</sub> = 96,193/(2&pi;) = 15,310 Hz</li>
    <li>A<sub>k</sub> = 0,01 &middot; 2 / [j<sub>0,k</sub> J<sub>1</sub>(j<sub>0,k</sub>)]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan meminjam koefisien Fourier-Bessel f(r) = 1 dari Bab 9C, setiap amplitudo hanya perlu dikalikan simpangan awal 0,01 m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f<sub>1</sub>, f<sub>2</sub> lalu evaluasi A<sub>1</sub> dan A<sub>2</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A<sub>1</sub> = 0,01602 m dan A<sub>2</sub> = &minus;0,01065 m; f<sub>2</sub> = 2,2954 &middot; 15,310 = 35,142 Hz. Latihan: hitung posisi pusat u(0, 0,02) memakai modus pertama saja. (Kunci: 0,01602 cos(96,193 &middot; 0,02) = 0,01602 cos(1,9239) = &minus;0,00554 m.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemotongan dua modus dipakai sebagai contoh analitik manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung tabel Bab 9C dan 11E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur cos(1,9239) dalam mode derajat alih-alih radian.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa syarat batas, energi, dan satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konsistensi dimensi satuan c j<sub>0,k</sub> t / R dan keabsahan tepi u(R, t) = 0 (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi [c&middot;t/R] = (m/s)(s)/m = tak berdimensi</li>
    <li>Evaluasi tepi J<sub>0</sub>(j<sub>0,k</sub>) = 0</li>
    <li>Batas amplitudo |u(r,t)| &le; &sum;|A<sub>k</sub>|</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi argumen kosinus dan fungsi Bessel mendeteksi hampir seluruh kekeliruan penempatan faktor R atau c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan baik argumen J<sub>0</sub> maupun cos keduanya murni tanpa satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada modus 1 di t = 0: u(0,5; 0) = 0,01602 J<sub>0</sub>(2,40483) = 0. Latihan: apakah satuan A<sub>k</sub> sama dengan satuan f(r)? (Kunci: ya, sama-sama meter karena J<sub>0</sub> dan cos tak berdimensi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung integral energi potensial regangan membran.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan standar verifikasi Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi R dan c dalam &omega;<sub>k</sub> sehingga menghasilkan argumen berdimensi salah.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan laporan getaran membran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkuman teknis getaran membran dalam satu paragraf padat berangka (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dasar f<sub>1</sub> = 15,31 Hz dan nada atas radial pertama f<sub>2</sub> = 35,14 Hz</li>
    <li>Proporsi energi modus 1 sebesar 69,2%</li>
    <li>Letak lingkaran simpul di r = 0,218 m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil pemodelan fisika selalu menerjemahkan koefisien deret menjadi besaran terukur: frekuensi, posisi simpul, dan simpangan maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan hasil numerik disertai asumsi model (tanpa redaman, simetri radial).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpangan awal 1 cm pada drum R = 0,5 m, c = 20 m/s didominasi modus dasar 15,31 Hz (amplitudo 1,60 cm), sedangkan modus kedua 35,14 Hz memunculkan simpul melingkar di r = 21,8 cm. Latihan: apa yang terjadi pada f<sub>1</sub> bila jari-jari R digandakan menjadi 1 m? (Kunci: f<sub>1</sub> turun setengahnya menjadi 7,655 Hz.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai templat penutup masalah gelombang radial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh persiapan laporan akhir kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan rumus akhir tanpa menafsirkan frekuensi atau posisi simpul.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir nilai di tepi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada perilaku dan penaksiran fungsi Bessel maupun jumlah parsial Fourier-Bessel di dekat tepi domain r = R.</p>

  <details>
  <summary><h3>A. Contoh pembanding di tepi r = 0,9R dan r = R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi nilai S<sub>1</sub>(r) dan S<sub>2</sub>(r) di dekat tepi untuk profil seragam f(r) = 1 pada R = 1 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di r = 0,9: j<sub>0,1</sub>r = 2,16435 dan j<sub>0,2</sub>r = 4,96807</li>
    <li>J<sub>0</sub>(2,16435) &approx; 0,127 dan J<sub>0</sub>(4,96807) &approx; &minus;0,190</li>
    <li>Perbandingan terhadap nilai target 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas memaksa setiap suku deret bernilai nol di r = R, sehingga jumlah parsial selalu turun curam mendekati tepi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung posisi argumen di r = 0,9R lalu evaluasi dua suku awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>S<sub>1</sub>(0,9) = 1,602(0,127) = 0,203; S<sub>2</sub>(0,9) = 0,203 + (&minus;1,065)(&minus;0,190) = 0,406. Keduanya masih jauh dari 1 karena konvergensi lambat di dekat diskontinuitas tepi. Latihan: mengapa S<sub>N</sub>(1) selalu tepat 0 untuk semua N berhingga? (Kunci: karena J<sub>0</sub>(j<sub>0,k</sub>) = 0 untuk setiap suku.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung jumlah ribuan suku untuk melukis lonjakan Gibbs penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis pemotongan suku Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan 2 suku sudah cukup akurat di tepi domain pada kondisi awal diskontinu.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran gradien di tepi melalui J1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kemiringan &part;u/&part;r di tepi r = R menggunakan turunan J<sub>0</sub>&prime; = &minus;J<sub>1</sub> (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien modus k di tepi: &minus;(A<sub>k</sub> j<sub>0,k</sub>/R) J<sub>1</sub>(j<sub>0,k</sub>)</li>
    <li>Untuk f(r) = 1 tiap suku memberi kontribusi tepat &minus;2/R</li>
    <li>Penjumlahan gradien pada modus 1 dan 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan di tepi sangat penting pada perpindahan panas karena menentukan fluks kalor yang keluar melalui dinding silinder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan koefisien c<sub>k</sub> dengan &minus;(j<sub>0,k</sub>/R)J<sub>1</sub>(j<sub>0,k</sub>) dan amati penyederhanaannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f = 1, c<sub>k</sub> = 2/[j<sub>0,k</sub>J<sub>1</sub>(j<sub>0,k</sub>)] sehingga j<sub>0,k</sub> dan J<sub>1</sub>(j<sub>0,k</sub>) saling coret, meninggalkan kemiringan &minus;2/R per modus. Pada R = 1, S<sub>1</sub>&prime;(1) = &minus;2 dan S<sub>2</sub>&prime;(1) = &minus;4. Latihan: mengapa deret gradien divergen di t = 0 pada r = R? (Kunci: karena lompatan suhu instan di dinding pada t = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk t &gt; 0 faktor peluruhan eksponensial menjamin konvergensi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke perhitungan fluks dinding Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fluks panas di tepi selalu nol hanya karena suhunya nol.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh faktor peluruhan waktu pada akurasi tepi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pada masalah difusi panas, penambahan waktu t lebih dari 0 meredam suku tinggi secara eksponensial sehingga jumlah 1 sampai 2 suku sudah sangat akurat di seluruh domain (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio waktu relaksasi &tau;<sub>1</sub>/&tau;<sub>2</sub> = (j<sub>0,2</sub>/j<sub>0,1</sub>)<sup>2</sup> = 5,269</li>
    <li>Modus kedua meluruh 5,27 kali lebih cepat dari modus pertama</li>
    <li>Batas galat di tepi mengecil tajam seiring t</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan persamaan gelombang (cos yang tak meluruh), persamaan panas meredam modus tinggi melalui e<sup>&minus;&alpha;&lambda;<sub>k</sub><sup>2</sup>t</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio peluruhan exp(&minus;t/&tau;<sub>2</sub>) terhadap exp(&minus;t/&tau;<sub>1</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus silinder R = 0,05 m, &alpha; = 10<sup>&minus;5</sup> m<sup>2</sup>/s di t = 30 s: modus 1 memiliki exp(&minus;30/43,23) = 0,4996, sedangkan modus 2 hanya exp(&minus;30/8,20) = 0,0258. Latihan: hitung rasio galat modus 2 terhadap modus 1 di t = 30 s. (Kunci: |c<sub>2</sub>e<sup>&minus;30/&tau;2</sup>| / |c<sub>1</sub>e<sup>&minus;30/&tau;1</sup>| = 0,0275 / 0,8003 = 3,4%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Angka lengkap transien suhu silinder diolah penuh di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa pendekatan satu modus di rekayasa termal sah setelah t cukup besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio j<sub>0,2</sub>/j<sub>0,1</sub> (2,30) alih-alih kuadratnya (5,27) untuk kecepatan peluruhan difusi.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir nilai Bessel di luar tabel dengan asimtotik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai J<sub>0</sub>(j<sub>0,3</sub> r/R) di dekat tepi memakai rumus asimtotik x besar (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada x &ge; 6 rumus &radic;(2/(&pi;x)) cos(x &minus; &pi;/4) akurat tinggi</li>
    <li>Contoh r/R = 0,9 untuk modus k = 3 memberi x = 7,788</li>
    <li>Perbandingan dengan posisi nol j<sub>0,3</sub> = 8,654</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modus tinggi k &ge; 3, argumen di dekat tepi r &approx; R sudah besar sehingga ekspansi asimtotik sangat akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi x ke rumus asimtotik Bab 6B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 7,788: &radic;(2/(7,788&pi;)) = 0,2859; cos(7,788 &minus; 0,7854) = cos(7,003) = 0,7520; taksiran 0,2150. Latihan: berapa jarak sudut 7,788 terhadap j<sub>0,3</sub> = 8,654? (Kunci: 0,866 rad, hampir &pi;/4 sehingga nilai J<sub>0</sub> masih positif kuat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak untuk titik dekat pusat r &lt; 0,2R.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6B ke evaluasi modus tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar derajat dan radian pada fungsi cos(7,003).</p>
  </details>

  <details>
  <summary><h3>E. Latihan estimasi nilai di tepi menggunakan linearisasi nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir J<sub>0</sub>(x) di sekitar nol j<sub>0,1</sub> = 2,40483 menggunakan deret Taylor orde satu (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J<sub>0</sub>(x) &approx; J<sub>0</sub>&prime;(j<sub>0,1</sub>)(x &minus; j<sub>0,1</sub>)</li>
    <li>J<sub>0</sub>&prime;(j<sub>0,1</sub>) = &minus;J<sub>1</sub>(j<sub>0,1</sub>) = &minus;0,51915</li>
    <li>Uji pada x = 2,3 dan x = 2,5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi lokal di sekitar akar memberikan taksiran instan tanpa tabel halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih &Delta;x = x &minus; 2,40483 lalu kalikan dengan &minus;0,51915.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2,5: &Delta;x = +0,09517, sehingga J<sub>0</sub>(2,5) &approx; &minus;0,51915(0,09517) = &minus;0,04941 (nilai eksak &minus;0,04838; galat 2,1%). Latihan: taksir J<sub>0</sub>(2,3). (Kunci: &minus;0,51915(&minus;0,10483) = +0,05442.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk |&Delta;x| &le; 0,2 di sekitar akar.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kemiringan J<sub>1</sub>(j<sub>0,1</sub>) dari tabel Bab 11E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada J<sub>0</sub>&prime;(j<sub>0,1</sub>) = &minus;J<sub>1</sub>(j<sub>0,1</sub>) sehingga tanda taksiran terbalik.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan ordo batas tepi pada modus n = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan linearisasi serupa pada tepi j<sub>1,1</sub> = 3,83171 menggunakan J<sub>1</sub>&prime;(j<sub>1,1</sub>) = J<sub>0</sub>(j<sub>1,1</sub>) (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena J<sub>1</sub>(j<sub>1,1</sub>) = 0, rumus J<sub>1</sub>&prime; menyederhana menjadi J<sub>0</sub>(x)</li>
    <li>Nilai J<sub>0</sub>(3,83171) &approx; &minus;0,40276</li>
    <li>Linearisasi J<sub>1</sub>(3,8) &approx; +0,01277</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap nol J<sub>1</sub>, kemiringannya langsung sama dengan nilai J<sub>0</sub> pada titik tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi J<sub>1</sub>(j<sub>1,1</sub>) = 0 ke rumus Bab 7D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 3,8: &Delta;x = &minus;0,03171; J<sub>1</sub>(3,8) &approx; (&minus;0,40276)(&minus;0,03171) = +0,01277 (positif sebelum memotong nol ke negatif). Latihan: mengapa J<sub>1</sub>(4) = &minus;0,06604 bernilai negatif? (Kunci: karena 4 &gt; 3,83171 dan kemiringan di akar negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus ini juga berlaku untuk semua nol positif J<sub>1</sub> lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab E untuk ordo lebih tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda negatif dari J<sub>0</sub>(3,83171).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Bessel dan syarat batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga tipe syarat batas klasik (Dirichlet, Neumann, dan Robin/konveksi) pada batas silinder r = R beserta perubahan persamaan nilai eigennya.</p>

  <details>
  <summary><h3>A. Syarat batas Dirichlet versus Neumann pada r = R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persamaan nilai eigen untuk y(R) = 0 dan y&prime;(R) = 0 (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dirichlet: J<sub>0</sub>(&lambda;R) = 0 memberi &lambda;<sub>k</sub> = j<sub>0,k</sub>/R</li>
    <li>Neumann: J<sub>0</sub>&prime;(&lambda;R) = &minus;J<sub>1</sub>(&lambda;R) = 0 memberi &lambda;<sub>k</sub> = j<sub>1,k</sub>/R</li>
    <li>Keberadaan nilai eigen nol (&lambda;<sub>0</sub> = 0) pada Neumann</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dinding terisolasi sempurna (fluks panas nol), syarat Neumann ordo 0 menghasilkan akar-akar J<sub>1</sub> sekaligus memasukkan modus konstan &lambda;<sub>0</sub> = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan J<sub>0</sub>(&lambda;r) terhadap r di r = R lalu samakan dengan 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R = 1, nilai eigen Neumann ordo 0 adalah &lambda;<sub>0</sub> = 0, &lambda;<sub>1</sub> = 3,83171, &lambda;<sub>2</sub> = 7,01559. Latihan: mengapa &lambda;<sub>0</sub> = 0 tidak muncul pada Dirichlet? (Kunci: karena fungsi konstan u = c hanya memenuhi u(R) = 0 jika c = 0 (solusi trivial).)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menangani ordo 0 untuk kejelasan kontras.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi varian lanjutan dari Bab 8A dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan modus rata-rata konstan &lambda;<sub>0</sub> = 0 pada masalah dinding terisolasi.</p>
  </details>

  <details>
  <summary><h3>B. Syarat batas Robin (pendinginan konveksi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan transendental Robin &lambda;R J<sub>1</sub>(&lambda;R) = Bi J<sub>0</sub>(&lambda;R) dengan bilangan Biot Bi = hR/k (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum konveksi &minus;k u<sub>r</sub>(R) = h [u(R) &minus; u<sub>&infin;</sub>]</li>
    <li>Definisi bilangan Biot tak berdimensi Bi = hR/k</li>
    <li>Bentuk transendental Bi J<sub>0</sub>(&mu;) &minus; &mu; J<sub>1</sub>(&mu;) = 0 dengan &mu; = &lambda;R</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas Robin menjembatani Neumann (Bi &rarr; 0) dan Dirichlet (Bi &rarr; &infin;) melalui satu parameter fisik Bi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi u = J<sub>0</sub>(&lambda;r) ke kondisi batas lalu kalikan kedua ruas dengan R/k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Bi = 1, akar pertama memenuhi J<sub>0</sub>(&mu;<sub>1</sub>) = &mu;<sub>1</sub> J<sub>1</sub>(&mu;<sub>1</sub>), yang terletak di antara 0 dan j<sub>0,1</sub> = 2,40483 (sekitar &mu;<sub>1</sub> &approx; 1,2558). Latihan: uji tanda Bi J<sub>0</sub>(&mu;) &minus; &mu; J<sub>1</sub>(&mu;) di &mu; = 1 dan &mu; = 2 untuk Bi = 1. (Kunci: di &mu;=1 bernilai 0,7652&minus;0,4401 = +0,3251; di &mu;=2 bernilai 0,2239&minus;1,1535 = &minus;0,9296, memastikan akar berada di (1, 2).)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian teoretis monotonisitas akar terhadap Bi tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan konteks fisika nyata bagi syarat dinding konveksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor R ke dalam bilangan Biot sehingga menyamakan Bi = h/k yang masih berdimensi m<sup>&minus;1</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Uji nilai eigen Robin pada batas ekstrem Bi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek bahwa akar &mu;<sub>k</sub>(Bi) bergerak monoton dari nol J<sub>1</sub> menuju nol J<sub>0</sub> saat Bi naik dari 0 ke &infin; (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat Bi = 0: &mu;<sub>1</sub> = 0, &mu;<sub>2</sub> = 3,83171</li>
    <li>Saat Bi = 1: &mu;<sub>1</sub> &approx; 1,2558</li>
    <li>Saat Bi &rarr; &infin;: &mu;<sub>1</sub> &rarr; 2,40483, &mu;<sub>2</sub> &rarr; 5,52008</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa batas ekstrem selalu menjadi uji validitas yang sangat efektif bagi rumus transendental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi persamaan Bi J<sub>0</sub>(&mu;) = &mu; J<sub>1</sub>(&mu;) dengan Bi lalu ambil limit Bi &rarr; &infin;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat Bi sangat besar, suhu dinding cepat menyamai suhu lingkungan sehingga model kembali ke Dirichlet Bab 18. Latihan: bila Bi = 100, apakah &mu;<sub>1</sub> lebih dekat ke 1,26 atau ke 2,40? (Kunci: jauh lebih dekat ke 2,40483.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu atau dua akar pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kedua kasus ekstrem Subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka akar pertama Robin boleh melebihi j<sub>0,1</sub> = 2,40483.</p>
  </details>

  <details>
  <summary><h3>D. Rumus norma untuk syarat batas Neumann dan Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis perubahan rumus norma kuadrat pada syarat batas Robin dibanding Dirichlet (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum ||J<sub>&nu;</sub>(&lambda;<sub>k</sub>x)||<sup>2</sup> = (R<sup>2</sup>/2)[J<sub>&nu;</sub>&prime;(&mu;<sub>k</sub>)<sup>2</sup> + (1 &minus; &nu;<sup>2</sup>/&mu;<sub>k</sub><sup>2</sup>)J<sub>&nu;</sub>(&mu;<sub>k</sub>)<sup>2</sup>]</li>
    <li>Reduksi ke Dirichlet bila J<sub>&nu;</sub>(&mu;<sub>k</sub>) = 0</li>
    <li>Reduksi ke Neumann bila J<sub>&nu;</sub>&prime;(&mu;<sub>k</sub>) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus norma umum merangkum ketiga jenis syarat batas dalam satu identitas rapi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta J<sub>0</sub>&prime;(&mu;) = &minus;J<sub>1</sub>(&mu;) dan substitusi nilai batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Neumann ordo 0 (k &ge; 1): norma = (R<sup>2</sup>/2)[J<sub>0</sub>(j<sub>1,k</sub>)]<sup>2</sup>. Untuk modus konstan &lambda;<sub>0</sub> = 0 pada Neumann: &int;<sub>0</sub><sup>R</sup> x&middot;1<sup>2</sup> dx = R<sup>2</sup>/2. Latihan: cek rumus umum untuk Dirichlet &nu; = 0. (Kunci: J<sub>0</sub>(&mu;<sub>k</sub>) = 0 menyisakan (R<sup>2</sup>/2)[J<sub>1</sub>(j<sub>0,k</sub>)]<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan numerik penuh untuk Robin hanya disajikan konsepnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rumus norma Dirichlet pada soal bersyarat batas Neumann.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ordo dan interpretasi fisik konstanta Robin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah asumsi suhu seragam atau kapasitansi terpusat memadai berdasarkan syarat Bi kurang dari 0,1 (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bi &lt; 0,1: suhu radial hampir seragam, tahanan internal kecil</li>
    <li>Bi &gt; 1: profil radial Bessel mutlak diperlukan</li>
    <li>Kaitan antara parameter fisik h, R, k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Biot mengukur perbandingan hambatan konduksi di dalam silinder terhadap hambatan konveksi di permukaan luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Bi = hR/k sebelum memilih antara model ODE sederhana dan model Bessel penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk batang baja (k = 50 W/mK, R = 0,02 m) dalam udara tenang (h = 10 W/m<sup>2</sup>K): Bi = 0,004 &ll; 0,1 (pendekatan seragam cukup). Untuk silinder karet (k = 0,2 W/mK) dalam air (h = 500 W/m<sup>2</sup>K): Bi = 50 &gg; 1 (model Dirichlet Bessel sangat akurat). Latihan: hitung Bi jika k = 2 W/mK, R = 0,05 m, h = 40 W/m<sup>2</sup>K. (Kunci: Bi = 1,0; perlu solusi Robin penuh.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel Heisler atau korelasi konveksi empiris.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi konteks rekayasa bagi Bab 17 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai k padat dengan k fluida saat menghitung bilangan Biot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rambatan panas silinder</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep buku dalam satu kajian kasus lengkap pendinginan silinder pejal panjang dengan syarat batas suhu dinding tetap.</p>

  <details>
  <summary><h3>A. Membaca data fisik dan merumuskan masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan persamaan difusi panas radial tak tunak beserta variabel suhu lebih v(r, t) = T(r, t) &minus; T<sub>w</sub> (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data: R = 0,05 m, &alpha; = 10<sup>&minus;5</sup> m<sup>2</sup>/s</li>
    <li>Suhu awal T<sub>0</sub> = 100 &deg;C, suhu dinding T<sub>w</sub> = 20 &deg;C</li>
    <li>Pergeseran v(r,t) membuat syarat batas tepi homogen v(R,t) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser acuan suhu terhadap T<sub>w</sub> menghasilkan masalah nilai batas homogen dengan suhu awal seragam v(r, 0) = 80 &deg;C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis v<sub>t</sub> = &alpha;(v<sub>rr</sub> + (1/r)v<sub>r</sub>), v(R,t) = 0, v(r,0) = 80, dan v berhingga di r = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jari-jari silinder R = 5 cm dan difusivitas &alpha; = 10<sup>&minus;5</sup> m<sup>2</sup>/s menghasilkan skala waktu difusi R<sup>2</sup>/&alpha; = 250 s. Latihan: berapa suhu lebih awal v(r, 0) bila T<sub>0</sub> = 85 &deg;C dan T<sub>w</sub> = 25 &deg;C? (Kunci: 60 &deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Silinder diasumsikan sangat panjang sehingga aliran panas aksial diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak integrasi Bab 1, 8, 9, 11, dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggeser T ke v = T &minus; T<sub>w</sub> sehingga mencoba mengekspansikan kondisi batas tak homogen secara langsung.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan deret suhu transien v(r, t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit solusi lengkap v(r, t) = 80 &sum;<sub>k=1</sub><sup>&infin;</sup> [2/(j<sub>0,k</sub>J<sub>1</sub>(j<sub>0,k</sub>))] J<sub>0</sub>(j<sub>0,k</sub> r/R) exp(&minus;&alpha;j<sub>0,k</sub><sup>2</sup>t/R<sup>2</sup>) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&lambda;<sub>1</sub> = 2,40483/0,05 = 48,097 m<sup>&minus;1</sup>; &tau;<sub>1</sub> = 1/(&alpha;&lambda;<sub>1</sub><sup>2</sup>) = 43,23 s</li>
    <li>&lambda;<sub>2</sub> = 5,52008/0,05 = 110,402 m<sup>&minus;1</sup>; &tau;<sub>2</sub> = 8,20 s</li>
    <li>Koefisien suhu: B<sub>1</sub> = 128,16 &deg;C; B<sub>2</sub> = &minus;85,18 &deg;C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap modus memiliki konstanta waktu peluruhan &tau;<sub>k</sub> sendiri; makin tinggi modus, makin singkat waktu hidupnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung &tau;<sub>1</sub>, &tau;<sub>2</sub> dan konstanta B<sub>k</sub> = 80 c<sub>k</sub> menggunakan c<sub>k</sub> dari Bab 9C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 30 s: faktor modus 1 adalah exp(&minus;30/43,23) = 0,49958; faktor modus 2 adalah exp(&minus;30/8,20) = 0,02576. Sumbangan pusat r = 0 dari modus 1: 128,16(0,49958) = +64,03 &deg;C; modus 2: &minus;85,18(0,02576) = &minus;2,19 &deg;C. Latihan: hitung T(0, 30) memakai dua modus. (Kunci: 20 + 64,03 &minus; 2,19 = 81,84 &deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada dua modus karena modus 3 meluruh dengan &tau;<sub>3</sub> = 3,34 s (faktor di t = 30 s sebesar 0,00013).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai exact c<sub>1</sub> dan c<sub>2</sub> dari Bab 9C serta Bab 11E.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira B<sub>1</sub> = 80 &deg;C langsung; nilai awalnya 128,16 &deg;C karena modus 2 dan seterusnya saling mengoreksi di t = 0.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan profil suhu radial dan waktu pendinginan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan suhu pusat terhadap suhu tengah (r = R/2) serta menaksir waktu saat suhu pusat mencapai 40 &deg;C (Boyce et al., 2017, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di t = 30 s: T(0) &approx; 81,84 &deg;C dan T(R/2) &approx; 69,4 &deg;C (J<sub>0</sub>(1,202) &approx; 0,670)</li>
    <li>Untuk T(0) = 40 &deg;C: v(0) = 20 &deg;C (pendekatan modus 1)</li>
    <li>Penyelesaian eksponensial t = &tau;<sub>1</sub> ln(128,16/20)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat t &gt; &tau;<sub>1</sub>, modus kedua telah padam sehingga suhu pusat dapat dipecahkan secara aljabar sederhana dengan logaritma natural.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan 128,16 exp(&minus;t/43,23) = 20 untuk t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t = 43,23 &middot; ln(6,408) = 43,23(1,8575) = 80,3 s. Di t = 80,3 s, faktor modus 2 hanya exp(&minus;80,3/8,20) = 0,000056, sehingga galat satu modus kurang dari 0,01 &deg;C. Latihan: berapa suhu pusat kira-kira di t = 120 s? (Kunci: 20 + 128,16 exp(&minus;120/43,23) = 20 + 7,98 = 27,98 &deg;C.)</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu pendinginan diasumsikan sifat termal bahan tetap konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kelayakan pendekatan satu modus dari Bab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ln(80/20) alih-alih ln(128,16/20), yang menyebabkan perkiraan waktu terlalu cepat sekitar 20 detik.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan teknis hasil simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai model, asumsi, hasil numerik, dan verifikasi ke dalam format laporan teknis ringkas (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan parameter dan asumsi</li>
    <li>Persamaan utama dan dua konstanta waktu terdepan</li>
    <li>Hasil angka kunci: T(0, 30 s) dan t saat T(0) = 40 &deg;C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan ringkas memastikan insinyur atau pembaca dapat langsung memakai hasil tanpa mengulang seluruh aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan angka bersama satuan dan rentang validitas pendekatan satu modus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk silinder pejal R = 5 cm (&alpha; = 10<sup>&minus;5</sup> m<sup>2</sup>/s) yang didinginkan dari 100 &deg;C ke dinding 20 &deg;C, konstanta waktu utama adalah 43,2 s. Suhu sumbu turun menjadi 81,8 &deg;C pada t = 30 s dan mencapai 40 &deg;C sekitar t = 80,3 s. Latihan: berapa kali lipat waktu pendinginan jika jari-jari digandakan menjadi 10 cm? (Kunci: 4 kali lipat karena &tau;<sub>1</sub> sebanding R<sup>2</sup>, yaitu 321 s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format laporan untuk kasus satu dimensi radial.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan struktur laporan Bab 15E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengaruh kuadratik jari-jari R<sup>2</sup> pada waktu pendinginan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar cek akhir kelengkapan kajian kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa seluruh komponen penyelesaian kajian kasus dengan enam butir audit akhir (DLMF, 2024, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas homogen telah dibuat lewat pergeseran v = T &minus; T<sub>w</sub></li>
    <li>Suku Y<sub>0</sub> dibuang dengan alasan r = 0 masuk domain</li>
    <li>Nilai eigen berasal dari nol J<sub>0</sub> (Dirichlet)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga butir lanjutan mencakup: koefisien B<sub>k</sub> telah dikalikan suhu lebih awal 80 &deg;C, argumen eksponensial tak berdimensi, dan pengaruh modus 2 telah dinilai secara kuantitatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang keenam butir sebelum menerbitkan atau menyerahkan laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kajian kasus ini, pengaruh modus 2 di t = 30 s sebesar &minus;2,19 &deg;C telah dihitung eksplisit sehingga hasil 81,84 &deg;C terverifikasi. Latihan: sebutkan satu perubahan fisik yang mengubah syarat batas menjadi Neumann. (Kunci: membungkus permukaan luar silinder dengan isolator termal sempurna.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup keseluruhan buku Fungsi Bessel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi menuju Buku 11 (Persamaan Legendre dan Polinomial Ortogonal).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri perhitungan tanpa memeriksa apakah modus kedua benar-benar sudah boleh diabaikan pada waktu t yang ditanyakan.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). John Wiley &amp; Sons. Bab 5 (<em>Series Solutions of Second-Order Linear Equations</em>) dan Bab 10 (<em>Partial Differential Equations and Fourier Series</em>). Tautan penerbit: <a href="https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807">https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807</a></li>
  <li>Kreyszig, E. (2011). <em>Advanced Engineering Mathematics</em> (ed. ke-10). John Wiley &amp; Sons. Bab 5 (<em>Series Solutions of ODEs. Special Functions</em>: subbab 5.4 dan 5.5). Tautan daftar isi: <a href="https://www.oreilly.com/library/view/advanced-engineering-mathematics/9780470458365/Chapter005.html">https://www.oreilly.com/library/view/advanced-engineering-mathematics/9780470458365/Chapter005.html</a></li>
  <li>Olver, F. W. J., Lozier, D. W., Boisvert, R. F., &amp; Clark, C. W. (Ed.). (2010&ndash;2024). <em>NIST Digital Library of Mathematical Functions (DLMF)</em>, Chapter 10: <em>Bessel Functions</em>. National Institute of Standards and Technology. Tautan resmi: <a href="https://dlmf.nist.gov/10">https://dlmf.nist.gov/10</a></li>
  <li>Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. Bab <em>Series Solutions of Linear Equations</em> (bagian fungsi Bessel). (Buku teks rujukan standar; tanpa tautan PDF tak resmi.)</li>
</ul>
</details>
