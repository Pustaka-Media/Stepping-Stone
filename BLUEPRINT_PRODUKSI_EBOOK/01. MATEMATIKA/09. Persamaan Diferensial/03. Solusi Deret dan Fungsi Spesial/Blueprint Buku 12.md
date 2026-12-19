<h1>Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> keluarga polinomial ortogonal klasik Laguerre, Hermite fisikawan, dan Chebyshev jenis pertama beserta bobot, norma, rekurensi, sifat minimaks, dan aplikasi hampiran maupun getaran kuantum; persamaan dan polinomial Legendre menjadi milik Buku 11, teori Sturm-Liouville umum menjadi milik rumpun 07, dan transformasi Laplace menjadi milik Buku 13.</p>

<details>
<summary><h2>Bab 1: Gagasan keluarga polinomial ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan kerangka umum ortogonalitas berbobot untuk polinomial klasik di berbagai selang baku, sebagai jembatan dari fungsi Legendre menuju Laguerre, Hermite, dan Chebyshev.</p>

  <details>
  <summary><h3>A. Bobot dan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pasangan fungsi bobot w(x) dan selang ortogonalitas [a, b] bagi keluarga Laguerre, Hermite, dan Chebyshev (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hasil kali dalam berbobot &lang;f, g&rang;<sub>w</sub> = &int;<sub>a</sub><sup>b</sup> f(x)g(x)w(x) dx</li>
    <li>Selang [0, &infin;) dengan w(x) = e<sup>&minus;x</sup> untuk Laguerre</li>
    <li>Selang (&minus;&infin;, &infin;) dengan w(x) = e<sup>&minus;x&sup2;</sup> untuk Hermite serta [&minus;1, 1] dengan w(x) = (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> untuk Chebyshev</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua polinomial p<sub>m</sub>(x) dan p<sub>n</sub>(x) disebut ortogonal terhadap bobot w(x) &gt; 0 pada selang (a, b) bila &int;<sub>a</sub><sup>b</sup> p<sub>m</sub>(x)p<sub>n</sub>(x)w(x) dx = 0 untuk setiap m &ne; n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pasangan (a, b, w) terlebih dahulu sebelum mengevaluasi integral atau menurunkan bentuk Sturm-Liouville.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p<sub>0</sub>(x) = 1 dan p<sub>1</sub>(x) = 1 &minus; x pada selang [0, &infin;) dengan w(x) = e<sup>&minus;x</sup>: &int;<sub>0</sub><sup>&infin;</sup> (1 &minus; x)e<sup>&minus;x</sup> dx = 1 &minus; 1 = 0, sehingga keduanya ortogonal. Latihan: sebutkan fungsi bobot dan selang ortogonalitas polinomial Hermite fisikawan. (Kunci: w(x) = e<sup>&minus;x&sup2;</sup> pada selang (&minus;&infin;, &infin;).)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas ortogonalitas polinomial klasik satu peubah bernilai real.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembandingan seluruh keluarga pada Bab 2 sampai Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung integral hasil kali polinomial tanpa menyertakan fungsi bobot w(x) sehingga syarat ortogonalitas gagal dipenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan bentuk Sturm-Liouville teratur pada persamaan diferensial orde dua untuk mengenali fungsi bobot w(x) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi p(x)y&Prime; + p&prime;(x)y&prime; + q(x)y + &lambda;w(x)y = 0</li>
    <li>Contoh persamaan Laguerre, Hermite, dan Chebyshev jenis pertama</li>
    <li>Peran faktor pengali integrasi dalam memunculkan w(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi bobot muncul secara alami saat persamaan diferensial linier orde dua diubah ke bentuk swadamping (self-adjoint).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan koefisien p(x) dan q(x) dengan bentuk umum Sturm-Liouville untuk membaca w(x) secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan Chebyshev (1 &minus; x<sup>2</sup>)y&Prime; &minus; xy&prime; + n<sup>2</sup>y = 0 menjadi d/dx[(1 &minus; x<sup>2</sup>)<sup>1/2</sup> y&prime;] + n<sup>2</sup>(1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> y = 0 setelah dibagi (1 &minus; x<sup>2</sup>)<sup>1/2</sup>, sehingga w(x) = (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup>. Latihan: tentukan nilai p(x) pada bentuk swadamping Chebyshev tersebut. (Kunci: p(x) = (1 &minus; x<sup>2</sup>)<sup>1/2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema kelengkapan umum Sturm-Liouville yang menjadi bahasan rumpun tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur persamaan diferensial Bab 2, 5, dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca w(x) langsung dari koefisien asli tanpa membagi persamaan dengan faktor pengintegrasi.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kekonvergenan integral bobot w(x) pada batas selang tak hingga atau titik singular tepi (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji konvergensi &int;<sub>0</sub><sup>&infin;</sup> x<sup>k</sup>e<sup>&minus;x</sup> dx = k! untuk setiap k bulat nonnegatif</li>
    <li>Uji konvergensi &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> x<sup>2k</sup>e<sup>&minus;x&sup2;</sup> dx via integral Gauss</li>
    <li>Uji konvergensi singularitas terintegralkan (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> di x = &plusmn;1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar setiap polinomial memiliki norma berhingga, seluruh momen &int;<sub>a</sub><sup>b</sup> x<sup>k</sup>w(x) dx harus konvergen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi integral momen dasar: &Gamma;(k+1) untuk Laguerre, substitusi t = x<sup>2</sup> untuk Hermite, dan substitusi x = cos &theta; untuk Chebyshev.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Chebyshev, substitusi x = cos &theta; mengubah &int;<sub>&minus;1</sub><sup>1</sup> (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> dx menjadi &int;<sub>0</sub><sup>&pi;</sup> d&theta; = &pi; (berhingga meski penyebut nol di tepi). Latihan: hitung momen ke-2 Laguerre &int;<sub>0</sub><sup>&infin;</sup> x<sup>2</sup>e<sup>&minus;x</sup> dx. (Kunci: 2! = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa momen tingkat rendah yang dibutuhkan pada penurunan bab awal.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan keabsahan seluruh hasil kali dalam pada Bab 4, 7, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira integral Chebyshev divergen hanya karena penyebut (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> bernilai tak terdefinisi di x = &plusmn;1.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum sifat bersama tiga keluarga polinomial ortogonal klasik: relasi rekurensi tiga suku, akar real sederhana di dalam selang, dan rumus Rodrigues (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur rekurensi tiga suku p<sub>n+1</sub> = (A<sub>n</sub>x + B<sub>n</sub>)p<sub>n</sub> &minus; C<sub>n</sub>p<sub>n&minus;1</sub></li>
    <li>Seluruh n akar p<sub>n</sub>(x) real, berbeda, dan terletak di dalam (a, b)</li>
    <li>Bentuk umum rumus Rodrigues p<sub>n</sub>(x) = [1/(c<sub>n</sub>w(x))] d<sup>n</sup>/dx<sup>n</sup>[w(x)s(x)<sup>n</sup>]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga sifat struktural ini berlaku universal bagi keluarga ortogonal klasik (Legendre, Laguerre, Hermite, dan Chebyshev).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keberadaan sifat universal tersebut sebagai daftar periksa saat menurunkan suku baru di bab selanjutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L<sub>2</sub>(x) memiliki dua akar real di (0, &infin;), yaitu 2 &minus; &radic;2 &approx; 0,58579 dan 2 + &radic;2 &approx; 3,41421. Latihan: berapa banyak akar real berbeda yang dimiliki H<sub>3</sub>(x) di (&minus;&infin;, &infin;)? (Kunci: 3 akar real berbeda, yaitu &minus;&radic;(3/2), 0, dan +&radic;(3/2).)</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan disajikan tanpa pembuktian penuh teorema Favard.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi peta konseptual sebelum studi mendalam tiap keluarga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap akar polinomial ortogonal boleh berada di luar selang ortogonalitas atau kembar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun polinomial ortogonal derajat 0 dan 1 menggunakan proses Gram-Schmidt terhadap bobot w(x) tertentu (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis awal {1, x, x<sup>2</sup>, &hellip;}</li>
    <li>Proyeksi p<sub>1</sub>(x) = x &minus; (&lang;x, 1&rang;<sub>w</sub> / &lang;1, 1&rang;<sub>w</sub>) &middot; 1</li>
    <li>Penyesuaian konstanta pengali ke normalisasi baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses Gram-Schmidt menghasilkan polinomial ortogonal yang unik hingga faktor pengali skalar tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung momen &mu;<sub>0</sub> = &lang;1, 1&rang;<sub>w</sub> dan &mu;<sub>1</sub> = &lang;x, 1&rang;<sub>w</sub>, lalu kurangkan komponen sejajar dari x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk w(x) = e<sup>&minus;x</sup> pada [0, &infin;): &mu;<sub>0</sub> = 1 dan &mu;<sub>1</sub> = 1, sehingga p<sub>1</sub>(x) = x &minus; 1. Dengan pengali &minus;1 diperoleh bentuk baku Laguerre L<sub>1</sub>(x) = 1 &minus; x. Latihan: terapkan Gram-Schmidt pada basis {1, x} dengan w(x) = e<sup>&minus;x&sup2;</sup> pada (&minus;&infin;, &infin;). (Kunci: karena &mu;<sub>1</sub> = 0 oleh simetri ganjil, p<sub>1</sub>(x) = x, atau H<sub>1</sub>(x) = 2x setelah normalisasi fisikawan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga derajat 1 untuk fokus pada alur Gram-Schmidt.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi konstruktif sebelum rumus Rodrigues Bab 3, 6, dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagian dengan &mu;<sub>0</sub> = &lang;1, 1&rang;<sub>w</sub> saat menghitung proyeksi skalar.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keabsahan pasangan bobot dan syarat batas dengan memastikan suku tepi [p(x)(u v&prime; &minus; v u&prime;)]<sub>a</sub><sup>b</sup> = 0 (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku batas Sturm-Liouville pada selang hingga dan tak hingga</li>
    <li>Peluruhan eksponensial e<sup>&minus;x</sup> dan e<sup>&minus;x&sup2;</sup> mengalahkan setiap pangkat x<sup>k</sup></li>
    <li>Faktor p(x) = (1 &minus; x<sup>2</sup>)<sup>1/2</sup> lenyap di x = &plusmn;1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ortogonalitas dua fungsi eigen berbeda hanya terjamin bila suku tepi hasil integrasi parsial bernilai nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji limit p(x)x<sup>k</sup> di kedua ujung selang a dan b untuk memastikan nilainya tepat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Hermite, p(x) = e<sup>&minus;x&sup2;</sup> sehingga lim<sub>x&rarr;&plusmn;&infin;</sub> e<sup>&minus;x&sup2;</sup>x<sup>k</sup> = 0 untuk setiap k berhingga. Latihan: apa yang terjadi pada suku tepi Chebyshev p(x) = (1 &minus; x<sup>2</sup>)<sup>1/2</sup> di x = 1 dan x = &minus;1? (Kunci: bernilai 0 di kedua ujung karena (1 &minus; 1)<sup>1/2</sup> = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa suku tepi bagi solusi polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan verifikasi menuju Bab 4F, 7F, dan 11E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan suku tepi otomatis nol pada setiap masalah diferensial tanpa memeriksa peluruhan bobot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan dan sifat Laguerre</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial Laguerre baku, penggolongan titik singularnya, serta perilaku solusi deret yang terputus menjadi polinomial.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan diferensial Laguerre xy&Prime; + (1 &minus; x)y&prime; + ny = 0 dan mengidentifikasi parameternya (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku xy&Prime; + (1 &minus; x)y&prime; + ny = 0 untuk n = 0, 1, 2, &hellip;</li>
    <li>Domain alami x &ge; 0</li>
    <li>Bentuk swadamping d/dx(xe<sup>&minus;x</sup>y&prime;) + ne<sup>&minus;x</sup>y = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Laguerre adalah ODE linier orde dua dengan parameter nilai eigen n dan bobot eksponensial e<sup>&minus;x</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan baku dengan faktor integrasi e<sup>&minus;x</sup> untuk memperoleh bentuk swadamping langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi n = 1 dengan y = 1 &minus; x: y&prime; = &minus;1, y&Prime; = 0, sehingga x(0) + (1 &minus; x)(&minus;1) + 1(1 &minus; x) = &minus;(1 &minus; x) + (1 &minus; x) = 0. Latihan: periksa apakah y = 1 memenuhi persamaan untuk n = 0. (Kunci: x(0) + (1 &minus; x)(0) + 0(1) = 0, terpenuhi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinomial Laguerre biasa (&alpha; = 0); Laguerre terasosiasi L<sub>n</sub><sup>&alpha;</sup> hanya disebut singkat pada konteks kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka umum Bab 1B ke keluarga spesifik pertama.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada koefisien y&prime; menjadi (1 + x) alih-alih (1 &minus; x).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekurensi koefisien deret pangkat a<sub>k+1</sub> = [(k &minus; n)/(k + 1)<sup>2</sup>] a<sub>k</sub> untuk persamaan Laguerre (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = &sum;<sub>k=0</sub><sup>&infin;</sup> a<sub>k</sub>x<sup>k</sup> di sekitar titik singular reguler x = 0</li>
    <li>Akar persamaan indiks ganda r = 0</li>
    <li>Kondisi pemotongan deret bila n bilangan bulat nonnegatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat parameter n adalah bilangan bulat nonnegatif, pembilang (k &minus; n) bernilai nol pada k = n sehingga semua koefisien untuk k lebih besar dari n otomatis nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan koefisien x<sup>k</sup> pada hasil substitusi deret dengan nol lalu isolasi a<sub>k+1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2 dan a<sub>0</sub> = 1: a<sub>1</sub> = (&minus;2/1<sup>2</sup>)(1) = &minus;2; a<sub>2</sub> = (&minus;1/2<sup>2</sup>)(&minus;2) = +1/2; a<sub>3</sub> = (0/3<sup>2</sup>)(1/2) = 0. Hasilnya L<sub>2</sub>(x) = 1 &minus; 2x + x<sup>2</sup>/2. Latihan: hitung a<sub>1</sub> dan a<sub>2</sub> untuk n = 1 dengan a<sub>0</sub> = 1. (Kunci: a<sub>1</sub> = &minus;1 dan a<sub>2</sub> = 0, sehingga L<sub>1</sub>(x) = 1 &minus; x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengambil solusi pertama yang berhingga di x = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan metode Frobenius tanpa mengulang teori dasar dari buku sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan (k + 1) di penyebut rekurensi sehingga memperoleh faktorial biasa yang salah.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sifat normalisasi standar Laguerre L<sub>n</sub>(0) = 1 dan tanda koefisien terdepan (&minus;1)<sup>n</sup>/n! (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai baku di titik asal: L<sub>n</sub>(0) = 1 untuk seluruh n</li>
    <li>Koefisien x<sup>n</sup> tepat sama dengan (&minus;1)<sup>n</sup>/n!</li>
    <li>Pola selang-seling tanda antarsuku polinomial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi normalisasi L<sub>n</sub>(0) = 1 memudahkan evaluasi syarat batas di x = 0 dan menyederhanakan rumus fungsi pembangkit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan x = 0 ke deret untuk mengecek suku konstan a<sub>0</sub> = 1, lalu kalikan rasio rekurensi hingga k = n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk L<sub>3</sub>(x) = (1/6)(&minus;x<sup>3</sup> + 9x<sup>2</sup> &minus; 18x + 6): di x = 0 bernilai 6/6 = 1, dan koefisien x<sup>3</sup> adalah &minus;1/6 = (&minus;1)<sup>3</sup>/3!. Latihan: berapa koefisien x<sup>4</sup> pada L<sub>4</sub>(x)? (Kunci: (&minus;1)<sup>4</sup>/4! = +1/24.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada definisi standar Laguerre L<sub>n</sub>(x) tanpa faktor n! di luar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi notasi pada tabel Bab 12 dan latihan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara konvensi normalisasi L<sub>n</sub>(0) = 1 dengan konvensi buku lama yang mengalikan seluruh L<sub>n</sub> dengan n!.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan fungsi pembangkit Laguerre &sum;<sub>n=0</sub><sup>&infin;</sup> L<sub>n</sub>(x)t<sup>n</sup> = [1/(1 &minus; t)] exp(&minus;xt/(1 &minus; t)) dan syarat berlakunya |t| kurang dari 1 (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fungsi pembangkit eksponensial rasional</li>
    <li>Syarat konvergensi |t| &lt; 1</li>
    <li>Uji khusus pada x = 0 menghasilkan deret geometri 1/(1 &minus; t)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembangkit mengemas seluruh keluarga {L<sub>n</sub>(x)} dalam satu ekspresi ringkas dua peubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x = 0 atau turunkan terhadap t untuk menurunkan relasi rekurensi tiga suku dengan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 0: ruas kanan menjadi 1/(1 &minus; t) = &sum;<sub>n=0</sub><sup>&infin;</sup> t<sup>n</sup>, cocok tepat dengan L<sub>n</sub>(0) = 1. Latihan: turunkan kedua ruas terhadap x pada t kecil untuk melihat kemunculan L<sub>n</sub>&prime;(x). (Kunci: muncul faktor &minus;t/(1 &minus; t) di ruas kanan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan fungsi pembangkit dibatasi untuk validasi sifat dan rekurensi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke tabel ringkasan sifat Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti tanda minus pada eksponen &minus;xt/(1 &minus; t) menjadi plus sehingga menghasilkan tanda L<sub>1</sub> yang terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa solusi kedua yang tak berbentuk polinomial tidak dapat dinormalkan terhadap bobot e<sup>&minus;x</sup> di selang [0, &infin;) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku singular logaritmik solusi kedua di dekat x = 0</li>
    <li>Pertumbuhan eksponensial cepat e<sup>x</sup> pada solusi non-polinomial saat x besar</li>
    <li>Integrabilitas kuadrat terhadap bobot e<sup>&minus;x</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya untuk nilai eigen bulat n &ge; 0 persamaan Laguerre memiliki solusi berhingga yang bernorma terbatas di seluruh [0, &infin;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan e<sup>&minus;x</sup> &middot; (e<sup>x</sup>)<sup>2</sup> = e<sup>x</sup> saat x &rarr; &infin; untuk menunjukkan divergensi integral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi non-polinomial yang tumbuh seorde e<sup>x</sup> memiliki integran kuadrat berbobot e<sup>x</sup> &rarr; &infin;, gagal syarat norma. Latihan: mengapa polinomial L<sub>n</sub>(x) tetap memiliki norma berhingga terhadap e<sup>&minus;x</sup>? (Kunci: karena e<sup>&minus;x</sup> meluruh jauh lebih cepat daripada pertumbuhan x<sup>2n</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen bersifat asimtotik kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan pemilihan polinomial dalam fisika kuantum (atom hidrogen) dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi batas di x &rarr; &infin; sehingga meloloskan solusi non-polinomial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Polinomial Laguerre tingkat rendah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun polinomial Laguerre L<sub>0</sub> sampai L<sub>4</sub> secara eksplisit lewat rumus Rodrigues dan relasi rekurensi, lengkap dengan nilai uji numerik.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan L<sub>0</sub>, L<sub>1</sub>, L<sub>2</sub>, dan L<sub>3</sub> menggunakan rumus Rodrigues L<sub>n</sub>(x) = (e<sup>x</sup>/n!) d<sup>n</sup>/dx<sup>n</sup>(x<sup>n</sup>e<sup>&minus;x</sup>) (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L<sub>0</sub>(x) = 1 dan L<sub>1</sub>(x) = 1 &minus; x</li>
    <li>L<sub>2</sub>(x) = (1/2)(x<sup>2</sup> &minus; 4x + 2)</li>
    <li>L<sub>3</sub>(x) = (1/6)(&minus;x<sup>3</sup> + 9x<sup>2</sup> &minus; 18x + 6)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Rodrigues memanfaatkan aturan Leibniz pada turunan ke-n dari hasil kali x<sup>n</sup> dan e<sup>&minus;x</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan berulang dari x<sup>n</sup>e<sup>&minus;x</sup>, faktorkan e<sup>&minus;x</sup> untuk saling menghilangkan e<sup>x</sup>, lalu bagi dengan n!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2: (x<sup>2</sup>e<sup>&minus;x</sup>)&prime; = (2x &minus; x<sup>2</sup>)e<sup>&minus;x</sup>; (x<sup>2</sup>e<sup>&minus;x</sup>)&Prime; = (2 &minus; 4x + x<sup>2</sup>)e<sup>&minus;x</sup>; bagi 2! = 2 memberi L<sub>2</sub>(x) = 1 &minus; 2x + x<sup>2</sup>/2. Latihan: evaluasi L<sub>2</sub>(2) dan L<sub>3</sub>(3). (Kunci: L<sub>2</sub>(2) = 1 &minus; 4 + 2 = &minus;1; L<sub>3</sub>(3) = (1/6)(&minus;27 + 81 &minus; 54 + 6) = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga derajat 3 pada penurunan langsung Rodrigues.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi Bab 4 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil turunan dengan n! sehingga nilai L<sub>n</sub>(0) menjadi n! alih-alih 1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung L<sub>4</sub>(x) dan memverifikasi kembali L<sub>2</sub>, L<sub>3</sub> menggunakan relasi rekurensi tiga suku (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi: (n + 1)L<sub>n+1</sub>(x) = (2n + 1 &minus; x)L<sub>n</sub>(x) &minus; nL<sub>n&minus;1</sub>(x)</li>
    <li>Penurunan L<sub>4</sub>(x) = (1/24)(x<sup>4</sup> &minus; 16x<sup>3</sup> + 72x<sup>2</sup> &minus; 96x + 24)</li>
    <li>Uji silang nilai numerik pada x = 0, 1, 2, 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi tiga suku jauh lebih cepat daripada menurunkan turunan orde tinggi secara berulang lewat Rodrigues.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan n = 3 ke relasi rekurensi: 4L<sub>4</sub>(x) = (7 &minus; x)L<sub>3</sub>(x) &minus; 3L<sub>2</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 1: L<sub>2</sub>(1) = &minus;0,5 dan L<sub>3</sub>(1) = &minus;0,66667, sehingga L<sub>4</sub>(1) = [6(&minus;0,66667) &minus; 3(&minus;0,5)]/4 = (&minus;4 + 1,5)/4 = &minus;0,625. Latihan: gunakan rekurensi untuk menghitung L<sub>4</sub>(2). (Kunci: L<sub>2</sub>(2) = &minus;1, L<sub>3</sub>(2) = &minus;0,33333, sehingga L<sub>4</sub>(2) = [5(&minus;0,33333) &minus; 3(&minus;1)]/4 = 1,33333/4 = +0,33333.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan berfokus pada derajat 0 sampai 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data tepat untuk tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda negatif di depan nL<sub>n&minus;1</sub>(x) menjadi plus.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola akar, nilai ekstrem lokal, dan perilaku asimtotik L<sub>n</sub>(x) saat x membesar (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar L<sub>1</sub>: x = 1</li>
    <li>Akar L<sub>2</sub>: x = 2 &plusmn; &radic;2 &approx; 0,58579 dan 3,41421</li>
    <li>Perilaku dominan x besar: L<sub>n</sub>(x) &sim; (&minus;1)<sup>n</sup>x<sup>n</sup>/n!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar L<sub>n+1</sub> saling berselang-seling (interlacing) dengan akar-akar L<sub>n</sub> di dalam selang (0, &infin;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus kuadrat untuk menemukan akar eksak L<sub>2</sub> dan periksa perubahan tanda L<sub>3</sub> di antara keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L<sub>3</sub>: L<sub>3</sub>(0) = +1, L<sub>3</sub>(1) = &minus;0,66667, L<sub>3</sub>(3) = +1, dan saat x sangat besar bernilai negatif, memastikan adanya tepat tiga akar positif. Latihan: berapa tanda lim<sub>x&rarr;&infin;</sub> L<sub>4</sub>(x)? (Kunci: positif, karena (&minus;1)<sup>4</sup> = +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung akar numerik L<sub>4</sub> secara eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan sifat umum akar dari Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh akar L<sub>n</sub> terletak simetris terhadap x = 0 seperti Hermite atau Chebyshev.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan tabel nilai L<sub>0</sub>(x) sampai L<sub>4</sub>(x) pada titik uji x = 0, 1, 2, dan 3 secara akurat (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris L<sub>0</sub>: 1; 1; 1; 1</li>
    <li>Baris L<sub>1</sub>: 1; 0; &minus;1; &minus;2</li>
    <li>Baris L<sub>2</sub>–L<sub>4</sub>: L<sub>2</sub>(3) = &minus;0,5; L<sub>3</sub>(3) = 1; L<sub>4</sub>(3) = 1,375</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel titik uji cepat mempermudah pemeriksaan saat melakukan ekspansi deret Laguerre secara manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 5&times;4 dengan kolom x = 0, 1, 2, 3 dan periksa kolom x = 0 selalu bernilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 3: L<sub>0</sub>(3)=1, L<sub>1</sub>(3)=&minus;2, L<sub>2</sub>(3)=&minus;0,5, L<sub>3</sub>(3)=1, L<sub>4</sub>(3)=1,375. Latihan: verifikasi L<sub>4</sub>(3) memakai rekurensi n = 3. (Kunci: [(7 &minus; 3)(1) &minus; 3(&minus;0,5)]/4 = (4 + 1,5)/4 = 5,5/4 = 1,375.)</p>

  <h4>Batas Cakupan</h4>
  <p>Semua nilai pecahan desimal dibulatkan hingga maksimal 5 angka di belakang koma.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti baris Laguerre pada tabel induk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat tanda positif pada L<sub>2</sub>(3) akibat salah tanda di suku &minus;2x.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup koefisien binomial L<sub>n</sub>(x) = &sum;<sub>k=0</sub><sup>n</sup> C(n, k) (&minus;1)<sup>k</sup> x<sup>k</sup> / k! dari aturan Leibniz (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Leibniz pada (x<sup>n</sup> &middot; e<sup>&minus;x</sup>)<sup>(n)</sup></li>
    <li>Penyederhanaan faktor n!/[(n&minus;k)!k!]</li>
    <li>Uji kesesuaian rumus tertutup terhadap L<sub>3</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus eksplisit jumlah berhingga memberikan cara ketiga untuk menuliskan L<sub>n</sub>(x) tanpa iterasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi suku untuk k = 0, 1, 2, &hellip;, n menggunakan koefisien binomial C(n, k) = n!/[k!(n&minus;k)!].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: k=0 memberi 1; k=1 memberi &minus;3x; k=2 memberi 3x<sup>2</sup>/2; k=3 memberi &minus;x<sup>3</sup>/6. Latihan: tulis suku k = 2 pada ekspansi L<sub>4</sub>(x). (Kunci: C(4, 2)(&minus;1)<sup>2</sup>x<sup>2</sup>/2! = 6x<sup>2</sup>/2 = 3x<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinomial Laguerre biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B dan Bab 3A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi tambahan k! di bawah koefisien binomial C(n, k).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Ortogonalitas Laguerre</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan sifat ortogonalitas serta norma satuan polinomial Laguerre terhadap bobot e<sup>&minus;x</sup> pada [0, &infin;), lalu menerapkannya pada ekspansi fungsi.</p>

  <details>
  <summary><h3>A. Bobot eksponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan ortogonalitas &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> L<sub>m</sub>(x) L<sub>n</sub>(x) dx = &delta;<sub>mn</sub> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi delta Kronecker &delta;<sub>mn</sub> (1 jika m = n, 0 jika m &ne; n)</li>
    <li>Keunikan Laguerre: sudah otomatis ternormalisasi (orthonormal)</li>
    <li>Bandingkan dengan Legendre yang normanya 2/(2n+1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di antara keluarga klasik pada bab ini, polinomial Laguerre biasa adalah satu-satunya yang langsung memiliki norma kuadrat tepat sama dengan 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas bawah tepat 0, batas atas &infin;, dan fungsi bobot tepat e<sup>&minus;x</sup> sebelum menghapus suku silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> [L<sub>n</sub>(x)]<sup>2</sup> dx = 1 berlaku untuk n = 0, 1, 2, dan seterusnya tanpa bergantung pada n. Latihan: berapakah hasil &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> L<sub>1</sub>(x) L<sub>4</sub>(x) dx? (Kunci: 0 karena 1 &ne; 4.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup Laguerre terasosiasi L<sub>n</sub><sup>&alpha;</sup> yang normanya &Gamma;(n+&alpha;+1)/n!.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus koefisien deret Fourier-Laguerre.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap membagi koefisien ekspansi dengan n! padahal norma kuadrat L<sub>n</sub> sudah bernilai 1.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi secara langsung bahwa &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> L<sub>1</sub>(x) L<sub>2</sub>(x) dx = 0 dan &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> [L<sub>2</sub>(x)]<sup>2</sup> dx = 1 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi L<sub>1</sub>(x)L<sub>2</sub>(x) = (1 &minus; x)(1 &minus; 2x + x<sup>2</sup>/2) = 1 &minus; 3x + (5/2)x<sup>2</sup> &minus; (1/2)x<sup>3</sup></li>
    <li>Substitusi momen &int;<sub>0</sub><sup>&infin;</sup> x<sup>k</sup>e<sup>&minus;x</sup> dx = k!</li>
    <li>Penjumlahan faktorial menghasilkan tepat 0 dan 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan langsung memakai identitas Gamma k! membuktikan kebenaran rumus ortogonalitas tanpa melompati langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan koefisien x<sup>k</sup> dengan k! lalu jumlahkan seluruh suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L<sub>1</sub>L<sub>2</sub>: 1(0!) &minus; 3(1!) + (5/2)(2!) &minus; (1/2)(3!) = 1 &minus; 3 + 5 &minus; 3 = 0. Latihan: hitung &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> [L<sub>1</sub>(x)]<sup>2</sup> dx memakai ekspansi (1 &minus; x)<sup>2</sup>. (Kunci: 1(0!) &minus; 2(1!) + 1(2!) = 1 &minus; 2 + 2 = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada derajat rendah agar aljabar ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil momen Bab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira &int;<sub>0</sub><sup>&infin;</sup> x<sup>3</sup>e<sup>&minus;x</sup> dx = 3 alih-alih 3! = 6.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi fungsi polinomial sederhana f(x) = x<sup>2</sup> ke dalam deret Fourier-Laguerre c<sub>n</sub> = &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> f(x) L<sub>n</sub>(x) dx (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi x<sup>2</sup> = c<sub>0</sub>L<sub>0</sub> + c<sub>1</sub>L<sub>1</sub> + c<sub>2</sub>L<sub>2</sub></li>
    <li>Perhitungan c<sub>0</sub> = 2, c<sub>1</sub> = &minus;4, c<sub>2</sub> = 2</li>
    <li>Uji balik penjumlahan aljabar ke bentuk x<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena norma kuadrat L<sub>n</sub> sama dengan 1, setiap koefisien ekspansi langsung berupa integral hasil kali dalam tanpa penyebut tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung c<sub>k</sub> = &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> x<sup>2</sup> L<sub>k</sub>(x) dx menggunakan faktorial momen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>c<sub>0</sub> = 2! = 2; c<sub>1</sub> = 2! &minus; 3! = 2 &minus; 6 = &minus;4; c<sub>2</sub> = 2! &minus; 2(3!) + (1/2)(4!) = 2 &minus; 12 + 12 = 2. Uji balik: 2(1) &minus; 4(1 &minus; x) + 2(1 &minus; 2x + x<sup>2</sup>/2) = x<sup>2</sup>. Latihan: ekspansikan f(x) = x dalam L<sub>0</sub> dan L<sub>1</sub>. (Kunci: x = L<sub>0</sub>(x) &minus; L<sub>1</sub>(x).)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi target yang berupa polinomial berderajat m selalu berhenti pada n = m.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan ortogonalitas dalam perhitungan deret.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor e<sup>&minus;x</sup> dalam integral koefisien c<sub>n</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat konvergensi deret Fourier-Laguerre untuk fungsi f pada [0, &infin;) melalui ruang berbobot L<sup>2</sup><sub>w</sub> (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat norma berhingga: &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> [f(x)]<sup>2</sup> dx kurang dari &infin;</li>
    <li>Identitas Parseval: &sum;<sub>n=0</sub><sup>&infin;</sup> c<sub>n</sub><sup>2</sup> = &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> [f(x)]<sup>2</sup> dx</li>
    <li>Konvergensi rata-rata kuadrat berbobot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Parseval mengaitkan jumlah kuadrat koefisien ekspansi dengan energi berbobot fungsi f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi integral energi berbobot lalu bandingkan terhadap jumlah kuadrat c<sub>n</sub><sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x<sup>2</sup>: energi berbobot adalah &int;<sub>0</sub><sup>&infin;</sup> x<sup>4</sup>e<sup>&minus;x</sup> dx = 4! = 24; jumlah kuadrat koefisien adalah 2<sup>2</sup> + (&minus;4)<sup>2</sup> + 2<sup>2</sup> = 4 + 16 + 4 = 24 (tepat sama). Latihan: uji Parseval pada f(x) = x = L<sub>0</sub> &minus; L<sub>1</sub>. (Kunci: energi 2! = 2, jumlah kuadrat 1<sup>2</sup> + (&minus;1)<sup>2</sup> = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kelengkapan ruang fungsi tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis galat kuadrat pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji Parseval pada integral tanpa bobot e<sup>&minus;x</sup> sehingga sisi kiri dan kanan tidak sama.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien ekspansi fungsi eksponensial e<sup>&minus;ax</sup> (a lebih dari &minus;1/2) dalam deret Laguerre (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi fungsi pembangkit terhadap e<sup>&minus;x</sup></li>
    <li>Hasil tertutup c<sub>n</sub> = a<sup>n</sup> / (a + 1)<sup>n+1</sup></li>
    <li>Verifikasi untuk kasus a = 0 (f(x) = 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memanfaatkan fungsi pembangkit memungkinkan perhitungan seluruh koefisien tak hingga sekaligus dalam satu integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rumus tertutup untuk a = 0 dan a = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 1 (f(x) = e<sup>&minus;x</sup>): c<sub>n</sub> = 1/2<sup>n+1</sup>, sehingga c<sub>0</sub> = 1/2, c<sub>1</sub> = 1/4, c<sub>2</sub> = 1/8. Uji Parseval: &sum; 1/4<sup>n+1</sup> = (1/4)/(3/4) = 1/3, tepat sama dengan &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;3x</sup> dx = 1/3. Latihan: berapa nilai c<sub>0</sub> untuk f(x) = e<sup>&minus;2x</sup>? (Kunci: 2<sup>0</sup>/3<sup>1</sup> = 1/3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat a &gt; &minus;1/2 menjamin integral kuadrat berbobot konvergen.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan fungsi pembangkit Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar penyebut (a + 1)<sup>n+1</sup> menjadi a<sup>n+1</sup> sehingga deret divergen.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat ortogonalitas umum &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> L<sub>m</sub>(x) L<sub>n</sub>(x) dx = 0 (m kurang dari n) dengan integrasi parsial berulang pada rumus Rodrigues (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi L<sub>n</sub>(x) = (e<sup>x</sup>/n!) d<sup>n</sup>/dx<sup>n</sup>(x<sup>n</sup>e<sup>&minus;x</sup>)</li>
    <li>Saling hapus faktor e<sup>&minus;x</sup> dan e<sup>x</sup></li>
    <li>Integrasi parsial n kali melenyapkan L<sub>m</sub>(x) karena m &lt; n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah integrasi parsial menurunkan derajat polinomial L<sub>m</sub> sebesar satu dan memunculkan faktor tepi yang bernilai nol di 0 maupun &infin;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah n kali integrasi parsial, turunan ke-n dari L<sub>m</sub>(x) tepat 0 bila m &lt; n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat m = n, turunan ke-n dari L<sub>n</sub>(x) adalah n! &middot; (&minus;1)<sup>n</sup>/n! = (&minus;1)<sup>n</sup>; dikalikan tanda (&minus;1)<sup>n</sup> dari integrasi parsial memberi (1/n!) &int;<sub>0</sub><sup>&infin;</sup> x<sup>n</sup>e<sup>&minus;x</sup> dx = n!/n! = 1. Latihan: mengapa suku tepi selalu nol di x = 0? (Kunci: karena turunan ke-k dari x<sup>n</sup>e<sup>&minus;x</sup> untuk k &lt; n masih mengandung faktor pangkat x yang bernilai nol di x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap berlaku untuk seluruh bilangan bulat nonnegatif m dan n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model pembuktian Rodrigues bagi Hermite pada Bab 7F.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda (&minus;1)<sup>n</sup> yang muncul dari n kali integrasi parsial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Persamaan Hermite</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial Hermite versi fisikawan pada seluruh garis real, beserta penurunan deret pangkatnya dan keterkaitan dengan osilator harmonik kuantum.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan diferensial Hermite y&Prime; &minus; 2xy&prime; + 2ny = 0 serta bentuk swadampingnya (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Hermite fisikawan: y&Prime; &minus; 2xy&prime; + 2ny = 0 pada (&minus;&infin;, &infin;)</li>
    <li>Faktor pengintegrasi dan bobot w(x) = e<sup>&minus;x&sup2;</sup></li>
    <li>Bentuk swadamping d/dx(e<sup>&minus;x&sup2;</sup>y&prime;) + 2ne<sup>&minus;x&sup2;</sup>y = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Hermite fisikawan muncul dari persamaan Schrödinger osilator harmonik kuantum setelah memfaktorkan peluruhan Gauss e<sup>&minus;x&sup2;/2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan baku dengan e<sup>&minus;x&sup2;</sup> untuk memeriksa bentuk swadamping secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji y = 2x untuk n = 1: y&prime; = 2, y&Prime; = 0, sehingga 0 &minus; 2x(2) + 2(1)(2x) = &minus;4x + 4x = 0. Latihan: periksa y = 4x<sup>2</sup> &minus; 2 untuk n = 2. (Kunci: y&prime; = 8x, y&Prime; = 8, memberi 8 &minus; 16x<sup>2</sup> + 4(4x<sup>2</sup> &minus; 2) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi fisikawan H<sub>n</sub>(x); versi probabilis He<sub>n</sub>(x) hanya dicatat hubungannya di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memulai bagian kedua buku setelah keluarga Laguerre.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara persamaan fisikawan (y&Prime; &minus; 2xy&prime; + 2ny = 0) dengan versi probabilis (y&Prime; &minus; xy&prime; + ny = 0).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan relasi rekurensi deret pangkat a<sub>k+2</sub> = [2(k &minus; n)/((k + 2)(k + 1))] a<sub>k</sub> di titik biasa x = 0 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik x = 0 adalah titik biasa sehingga ada dua solusi bebas: deret genap dan deret ganjil</li>
    <li>Pemotongan deret genap untuk n genap dan deret ganjil untuk n ganjil</li>
    <li>Solusi komplementer berupa deret tak hingga yang divergen lebih cepat dari e<sup>x&sup2;/2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah indeks sebesar 2 memisahkan solusi persamaan Hermite menjadi murni genap (simetris) dan murni ganjil (antisimetris).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan y = &sum; a<sub>k</sub>x<sup>k</sup> lalu samakan koefisien x<sup>k</sup> dengan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 (ganjil), pilih deret ganjil a<sub>0</sub> = 0: a<sub>3</sub> = [2(1 &minus; 3)/(3&middot;2)]a<sub>1</sub> = (&minus;2/3)a<sub>1</sub>, a<sub>5</sub> = 0. Dengan pilihan normalisasi a<sub>1</sub> = &minus;12 diperoleh H<sub>3</sub>(x) = 8x<sup>3</sup> &minus; 12x. Latihan: hitung rasio a<sub>2</sub>/a<sub>0</sub> untuk n = 2. (Kunci: 2(0 &minus; 2)/(2&middot;1) = &minus;2, memberi 1 &minus; 2x<sup>2</sup> yang bila dikali &minus;2 menjadi 4x<sup>2</sup> &minus; 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada solusi polinomial H<sub>n</sub>(x).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan paritas fungsi yang dipakai pada Bab 7 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan penyebut sebagai (k + 1)<sup>2</sup> alih-alih (k + 2)(k + 1).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi konvensi normalisasi Hermite fisikawan bahwa koefisien x<sup>n</sup> selalu tepat sama dengan 2<sup>n</sup> (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien terdepan: 2<sup>n</sup> x<sup>n</sup></li>
    <li>Sifat paritas: H<sub>n</sub>(&minus;x) = (&minus;1)<sup>n</sup> H<sub>n</sub>(x)</li>
    <li>Nilai di titik asal H<sub>2m+1</sub>(0) = 0 dan H<sub>2m</sub>(0) = (&minus;1)<sup>m</sup> (2m)!/m!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan Laguerre yang menormalkan di x = 0, Hermite fisikawan menormalkan koefisien pangkat tertinggi menjadi 2<sup>n</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda di titik nol dan koefisien x<sup>n</sup> setiap kali menyusun polinomial baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada H<sub>4</sub>(x) = 16x<sup>4</sup> &minus; 48x<sup>2</sup> + 12: koefisien x<sup>4</sup> adalah 2<sup>4</sup> = 16, dan H<sub>4</sub>(0) = (&minus;1)<sup>2</sup> 4!/2! = 24/2 = 12. Latihan: berapa koefisien x<sup>5</sup> pada H<sub>5</sub>(x) dan nilai H<sub>5</sub>(0)? (Kunci: koefisien x<sup>5</sup> adalah 2<sup>5</sup> = 32 dan H<sub>5</sub>(0) = 0 karena 5 ganjil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada definisi Hermite fisikawan.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan keseragaman normalisasi pada Bab 6 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira H<sub>n</sub>(0) selalu bernilai 1 seperti L<sub>n</sub>(0).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi pembangkit Hermite &sum;<sub>n=0</sub><sup>&infin;</sup> [H<sub>n</sub>(x)/n!] t<sup>n</sup> = exp(2xt &minus; t<sup>2</sup>) (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk fungsi pembangkit eksponensial exp(2xt &minus; t<sup>2</sup>)</li>
    <li>Hubungan cepat dengan kuadrat sempurna exp(x<sup>2</sup>)exp(&minus;(x &minus; t)<sup>2</sup>)</li>
    <li>Berlaku untuk seluruh x dan t real</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk eksponensial kuadrat sempurna exp(x<sup>2</sup> &minus; (x &minus; t)<sup>2</sup>) secara langsung mengaitkan fungsi pembangkit dengan rumus Rodrigues.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan exp(2xt &minus; t<sup>2</sup>) dalam deret Taylor terhadap t sampai orde yang diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansi orde 2: 1 + (2xt &minus; t<sup>2</sup>) + (1/2)(2xt)<sup>2</sup> + &hellip; = 1 + (2x)t + (4x<sup>2</sup> &minus; 2)(t<sup>2</sup>/2!) + &hellip;, cocok langsung dengan H<sub>0</sub>, H<sub>1</sub>, dan H<sub>2</sub>. Latihan: berapa koefisien t<sup>0</sup> di ruas kanan? (Kunci: 1 = H<sub>0</sub>(x)/0!.)</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk penurunan identitas rekurensi Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan lintas bab pada Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi n! di bawah H<sub>n</sub>(x) dalam deret fungsi pembangkit.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keterbatasan fungsi gelombang osilator harmonik &psi;<sub>n</sub>(x) = N<sub>n</sub> H<sub>n</sub>(x) e<sup>&minus;x&sup2;/2</sup> pada (&minus;&infin;, &infin;) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi y = e<sup>x&sup2;/2</sup> &psi; mengubah persamaan Schrödinger &psi;&Prime; + (2n + 1 &minus; x<sup>2</sup>)&psi; = 0 menjadi persamaan Hermite</li>
    <li>Kuadrat fungsi gelombang |&psi;<sub>n</sub>|<sup>2</sup> memunculkan bobot e<sup>&minus;x&sup2;</sup> secara alami</li>
    <li>Solusi non-polinomial gagal konvergen karena tumbuh seperti e<sup>x&sup2;</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot e<sup>&minus;x&sup2;</sup> dalam integral ortogonalitas Hermite tepat merupakan kuadrat dari faktor peluruhan Gauss e<sup>&minus;x&sup2;/2</sup> pada fungsi gelombang kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa e<sup>&minus;x&sup2;</sup> [H<sub>n</sub>(x)]<sup>2</sup> = [&psi;<sub>n</sub>(x)/N<sub>n</sub>]<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 0: persamaan menjadi &psi;&Prime; + (1 &minus; x<sup>2</sup>)&psi; = 0 dengan solusi &psi;<sub>0</sub>(x) = &pi;<sup>&minus;1/4</sup>e<sup>&minus;x&sup2;/2</sup>. Latihan: uji bahwa &psi;<sub>0</sub>&Prime; = (x<sup>2</sup> &minus; 1)&psi;<sub>0</sub>. (Kunci: &psi;<sub>0</sub>&prime; = &minus;x&psi;<sub>0</sub>; turunkan lagi memberi &minus;&psi;<sub>0</sub> + x<sup>2</sup>&psi;<sub>0</sub> = (x<sup>2</sup> &minus; 1)&psi;<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Skala dimensi fisik (&hbar;, m, &omega;) diserap ke variabel tak berdimensi x dan diolah penuh pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi kajian kasus kuantum Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira faktor peluruhan fungsi gelombang &psi;<sub>n</sub> adalah e<sup>&minus;x&sup2;</sup> alih-alih e<sup>&minus;x&sup2;/2</sup>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Polinomial Hermite tingkat rendah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun polinomial Hermite H<sub>0</sub> sampai H<sub>4</sub> dari rumus Rodrigues dan rekurensi, lengkap dengan tabel uji numerik dan sifat simetrinya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan H<sub>0</sub>, H<sub>1</sub>, H<sub>2</sub>, dan H<sub>3</sub> menggunakan rumus Rodrigues H<sub>n</sub>(x) = (&minus;1)<sup>n</sup> e<sup>x&sup2;</sup> d<sup>n</sup>/dx<sup>n</sup>(e<sup>&minus;x&sup2;</sup>) (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H<sub>0</sub>(x) = 1 dan H<sub>1</sub>(x) = 2x</li>
    <li>H<sub>2</sub>(x) = 4x<sup>2</sup> &minus; 2</li>
    <li>H<sub>3</sub>(x) = 8x<sup>3</sup> &minus; 12x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan bahwa rumus Rodrigues Hermite tidak memiliki pembagi n! di depan, sehingga tanda (&minus;1)<sup>n</sup> langsung menghasilkan koefisien terdepan +2<sup>n</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan e<sup>&minus;x&sup2;</sup> berulang kali, lalu kalikan dengan (&minus;1)<sup>n</sup> e<sup>x&sup2;</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n = 2: (e<sup>&minus;x&sup2;</sup>)&prime; = &minus;2xe<sup>&minus;x&sup2;</sup>; turunan kedua = (&minus;2 + 4x<sup>2</sup>)e<sup>&minus;x&sup2;</sup>; kalikan (&minus;1)<sup>2</sup>e<sup>x&sup2;</sup> memberi H<sub>2</sub>(x) = 4x<sup>2</sup> &minus; 2. Latihan: turunkan sekali lagi untuk mendapatkan H<sub>3</sub>(x). (Kunci: turunan ketiga = (&minus;8x<sup>3</sup> + 12x)e<sup>&minus;x&sup2;</sup>; kalikan &minus;e<sup>x&sup2;</sup> memberi 8x<sup>3</sup> &minus; 12x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada derajat 3 untuk perhitungan manual langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pola koefisien Bab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus faktor (&minus;1)<sup>n</sup> sehingga semua polinomial berderajat ganjil terbalik tandanya.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung H<sub>4</sub>(x) = 16x<sup>4</sup> &minus; 48x<sup>2</sup> + 12 menggunakan relasi rekurensi tiga suku (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi: H<sub>n+1</sub>(x) = 2xH<sub>n</sub>(x) &minus; 2nH<sub>n&minus;1</sub>(x)</li>
    <li>H<sub>4</sub>(x) = 2x(8x<sup>3</sup> &minus; 12x) &minus; 6(4x<sup>2</sup> &minus; 2) = 16x<sup>4</sup> &minus; 48x<sup>2</sup> + 12</li>
    <li>Uji nilai di x = 0 dan x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekurensi Hermite tidak memerlukan pembagian sehingga seluruh koefisien selalu berupa bilangan bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan n = 3 ke H<sub>n+1</sub>(x) = 2xH<sub>n</sub>(x) &minus; 2nH<sub>n&minus;1</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 1: H<sub>2</sub>(1) = 2, H<sub>3</sub>(1) = &minus;4, maka H<sub>4</sub>(1) = 2(1)(&minus;4) &minus; 6(2) = &minus;8 &minus; 12 = &minus;20. Cek langsung: 16 &minus; 48 + 12 = &minus;20. Latihan: hitung H<sub>4</sub>(2) memakai rekurensi. (Kunci: H<sub>2</sub>(2) = 14, H<sub>3</sub>(2) = 40, maka H<sub>4</sub>(2) = 4(40) &minus; 6(14) = 160 &minus; 84 = 76.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada derajat 0 sampai 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pembuka sebelum pendalaman rekurensi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis &minus;nH<sub>n&minus;1</sub> alih-alih &minus;2nH<sub>n&minus;1</sub> dalam rekurensi fisikawan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan akar eksak H<sub>1</sub>, H<sub>2</sub>, dan H<sub>3</sub> serta memverifikasi kesimetrian terhadap x = 0 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar H<sub>1</sub>: x = 0</li>
    <li>Akar H<sub>2</sub>: x = &plusmn;1/&radic;2 &approx; &plusmn;0,70711</li>
    <li>Akar H<sub>3</sub>: x = 0 dan &plusmn;&radic;(3/2) &approx; &plusmn;1,22474</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena paritasnya tepat genap atau ganjil, setiap akar positif x<sub>0</sub> selalu berpasangan dengan &minus;x<sub>0</sub>, dan setiap polinomial berderajat ganjil selalu memiliki akar di x = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan x dari H<sub>n</sub>(x) untuk n ganjil lalu selesaikan persamaan kuadrat sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>H<sub>3</sub>(x) = 4x(2x<sup>2</sup> &minus; 3) = 0 memberi x = 0 dan x = &plusmn;&radic;(3/2). Perhatikan akar H<sub>2</sub> (&plusmn;0,707) terselip rapi di antara akar H<sub>3</sub> (&minus;1,225; 0; +1,225). Latihan: berapa banyak akar positif yang dimiliki H<sub>4</sub>(x)? (Kunci: 2 akar positif, dan 2 akar negatif simetris.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung akar desimal H<sub>4</sub> secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan sifat selang-seling Bab 1D dan 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan akar x = 0 saat memfaktorkan polinomial Hermite berderajat ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel nilai H<sub>0</sub>(x) sampai H<sub>4</sub>(x) pada titik uji x = &minus;1, 0, 1, dan 2 (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H<sub>0</sub>: 1; 1; 1; 1 dan H<sub>1</sub>: &minus;2; 0; 2; 4</li>
    <li>H<sub>2</sub>: 2; &minus;2; 2; 14 dan H<sub>3</sub>: 4; 0; &minus;4; 40</li>
    <li>H<sub>4</sub>: &minus;20; 12; &minus;20; 76</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom x = &minus;1 dan x = 1 memperlihatkan paritas secara visual: bernilai sama untuk n genap dan berlawanan tanda untuk n ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom x = 0 terlebih dahulu (nol untuk semua n ganjil), lalu gunakan simetri untuk mengisi kolom x = &minus;1 dari x = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2, semua H<sub>0</sub> sampai H<sub>4</sub> bernilai positif (1, 4, 14, 40, 76) karena 2 terletak di sebelah kanan seluruh akar terbesar derajat 4. Latihan: tanpa menghitung ulang, sebutkan nilai H<sub>3</sub>(&minus;2). (Kunci: &minus;40 karena H<sub>3</sub> fungsi ganjil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Titik uji dibatasi pada bilangan bulat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi isi baris Hermite pada tabel induk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda H<sub>2</sub>(&minus;1) menjadi negatif karena keliru menerapkan paritas ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua suku terdepan polinomial Hermite memakai rumus tertutup koefisien binomial-faktorial (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: H<sub>n</sub>(x) = n! &sum;<sub>m=0</sub><sup>&lfloor;n/2&rfloor;</sup> [(&minus;1)<sup>m</sup> / (m!(n &minus; 2m)!)] (2x)<sup>n&minus;2m</sup></li>
    <li>Suku m = 0 memberi (2x)<sup>n</sup></li>
    <li>Suku m = 1 memberi &minus;n(n &minus; 1)(2x)<sup>n&minus;2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tertutup langsung menghasilkan setiap koefisien tanpa menghitung derajat sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan m = 0 dan m = 1 untuk memeriksa dua suku pangkat tertinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: m = 0 memberi 16x<sup>4</sup>; m = 1 memberi &minus;4(3)(4x<sup>2</sup>) = &minus;48x<sup>2</sup>; m = 2 memberi (24/2)(1) = +12. Latihan: hitung suku m = 1 untuk H<sub>5</sub>(x). (Kunci: &minus;5(4)(2x)<sup>3</sup> = &minus;160x<sup>3</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada derajat 5 ke bawah untuk latihan tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus Rodrigues Bab 6A dan rekurensi Bab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memangkatkan angka 2 bersama x pada (2x)<sup>n&minus;2m</sup>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Ortogonalitas Hermite</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan sifat ortogonalitas serta rumus norma polinomial Hermite fisikawan terhadap bobot Gauss e<sup>&minus;x&sup2;</sup> pada seluruh garis real.</p>

  <details>
  <summary><h3>A. Bobot lonceng</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan ortogonalitas &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> H<sub>m</sub>(x) H<sub>n</sub>(x) dx = 2<sup>n</sup> n! &radic;&pi; &delta;<sub>mn</sub> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma kuadrat: ||H<sub>n</sub>||<sup>2</sup> = 2<sup>n</sup> n! &radic;&pi;</li>
    <li>Nilai awal: n = 0 memberi &radic;&pi; &approx; 1,77245; n = 1 memberi 2&radic;&pi; &approx; 3,54491</li>
    <li>Nilai n = 2..4: 8&radic;&pi; &approx; 14,17963; 48&radic;&pi; &approx; 85,07778; 384&radic;&pi; &approx; 680,62228</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor norma 2<sup>n</sup> n! &radic;&pi; tumbuh sangat cepat terhadap n, sehingga penormalan menjadi wajib sebelum menafsirkan ukuran koefisien ekspansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah dua indeks m dan n berbeda; bila sama, substitusi n ke 2<sup>n</sup> n! &radic;&pi;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: ||H<sub>3</sub>||<sup>2</sup> = 2<sup>3</sup> &middot; 3! &middot; &radic;&pi; = 8 &middot; 6 &middot; 1,77245 = 48&radic;&pi; &approx; 85,07778. Latihan: hitung norma kuadrat H<sub>4</sub>(x). (Kunci: 2<sup>4</sup> &middot; 4! &middot; &radic;&pi; = 16 &middot; 24 &middot; &radic;&pi; = 384&radic;&pi; &approx; 680,62228.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada definisi Hermite fisikawan; versi probabilis memiliki norma n! &radic;(2&pi;) terhadap e<sup>&minus;x&sup2;/2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menormalkan fungsi gelombang Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 2<sup>n</sup> dari norma sehingga hasilnya terlalu kecil sebesar faktor 2<sup>n</sup>.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung langsung &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> H<sub>1</sub>(x) H<sub>2</sub>(x) dx = 0 dan &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> [H<sub>2</sub>(x)]<sup>2</sup> dx = 8&radic;&pi; (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Argumen paritas: integran ganjil pada (&minus;&infin;, &infin;) langsung bernilai 0</li>
    <li>Momen Gauss: &int; e<sup>&minus;x&sup2;</sup> dx = &radic;&pi;, &int; x<sup>2</sup>e<sup>&minus;x&sup2;</sup> dx = (1/2)&radic;&pi;, &int; x<sup>4</sup>e<sup>&minus;x&sup2;</sup> dx = (3/4)&radic;&pi;</li>
    <li>Substitusi momen pada [H<sub>2</sub>(x)]<sup>2</sup> = 16x<sup>4</sup> &minus; 16x<sup>2</sup> + 4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat simetri genap-ganjil langsung melenyapkan setengah dari seluruh integral silang tanpa perhitungan aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan kuadrat polinomial lalu ganti setiap x<sup>2k</sup> dengan momen Gauss yang bersesuaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [H<sub>2</sub>(x)]<sup>2</sup>: [16(3/4) &minus; 16(1/2) + 4(1)]&radic;&pi; = (12 &minus; 8 + 4)&radic;&pi; = 8&radic;&pi; &approx; 14,17963. Latihan: mengapa &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> H<sub>0</sub>(x) H<sub>3</sub>(x) dx otomatis nol? (Kunci: karena H<sub>0</sub> genap, H<sub>3</sub> ganjil, e<sup>&minus;x&sup2;</sup> genap, sehingga integran ganjil pada selang simetris.)</p>

  <h4>Batas Cakupan</h4>
  <p>Momen Gauss tinggi diperoleh dari relasi &Gamma;(k + 1/2).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan verifikasi momen dari Bab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan momen x<sup>4</sup> menjadi (1/4)&radic;&pi; alih-alih (3/4)&radic;&pi;.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan fungsi f(x) = x<sup>2</sup> dan f(x) = x<sup>3</sup> ke dalam kombinasi linier polinomial Hermite (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus koefisien: c<sub>n</sub> = [1/(2<sup>n</sup> n! &radic;&pi;)] &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> f(x) H<sub>n</sub>(x) dx</li>
    <li>x<sup>2</sup> = (1/4)H<sub>2</sub>(x) + (1/2)H<sub>0</sub>(x)</li>
    <li>x<sup>3</sup> = (1/8)H<sub>3</sub>(x) + (3/4)H<sub>1</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi polinomial berparitas murni hanya memuat suku Hermite berparitas sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan koefisien pangkat tertinggi terlebih dahulu, lalu sesuaikan sisa derajat rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x<sup>2</sup>: H<sub>2</sub> = 4x<sup>2</sup> &minus; 2 memberi x<sup>2</sup> = (1/4)(H<sub>2</sub> + 2) = (1/4)H<sub>2</sub> + (1/2)H<sub>0</sub>. Cek dengan rumus integral: c<sub>0</sub> = [(1/2)&radic;&pi;]/&radic;&pi; = 1/2. Latihan: periksa x<sup>3</sup> = (1/8)H<sub>3</sub>(x) + (3/4)H<sub>1</sub>(x) di x = 1. (Kunci: (1/8)(&minus;4) + (3/4)(2) = &minus;0,5 + 1,5 = 1,0 = 1<sup>3</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fungsi polinomial untuk verifikasi eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi penerapan Parseval pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil integral dengan norma kuadrat 2<sup>n</sup> n! &radic;&pi;.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan identitas Parseval berbobot untuk deret Fourier-Hermite &sum;<sub>n=0</sub><sup>&infin;</sup> 2<sup>n</sup> n! &radic;&pi; c<sub>n</sub><sup>2</sup> = &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> [f(x)]<sup>2</sup> dx (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontribusi energi tiap mode: c<sub>n</sub><sup>2</sup> ||H<sub>n</sub>||<sup>2</sup></li>
    <li>Syarat konvergensi L<sup>2</sup>: &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> [f(x)]<sup>2</sup> dx kurang dari &infin;</li>
    <li>Kesetaraan dengan normalisasi probabilitas mekanika kuantum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat fungsi basis tidak bernorma satu, setiap suku c<sub>n</sub><sup>2</sup> wajib dikalikan norma kuadrat basisnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan c<sub>n</sub><sup>2</sup> (2<sup>n</sup> n! &radic;&pi;) untuk seluruh n aktif lalu bandingkan terhadap integral kuadrat berbobot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f(x) = x<sup>2</sup> = (1/2)H<sub>0</sub> + (1/4)H<sub>2</sub>: jumlah berbobot = (1/4)(&radic;&pi;) + (1/16)(8&radic;&pi;) = (3/4)&radic;&pi;, tepat sama dengan &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> x<sup>4</sup>e<sup>&minus;x&sup2;</sup> dx = (3/4)&radic;&pi;. Latihan: uji Parseval pada f(x) = x = (1/2)H<sub>1</sub>(x). (Kunci: (1/4)(2&radic;&pi;) = (1/2)&radic;&pi;, sama dengan momen x<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji dilakukan pada ekspansi berhingga agar eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis energi dan galat di Bab 17 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan c<sub>n</sub><sup>2</sup> langsung tanpa mengalikan norma 2<sup>n</sup> n! &radic;&pi;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan koefisien ekspansi fungsi eksponensial e<sup>2ax</sup> dalam deret Hermite melalui fungsi pembangkit (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan &sum; [H<sub>n</sub>(x)/n!] a<sup>n</sup> = exp(2ax &minus; a<sup>2</sup>)</li>
    <li>Kalikan kedua ruas dengan exp(a<sup>2</sup>)</li>
    <li>Diperoleh e<sup>2ax</sup> = e<sup>a&sup2;</sup> &sum;<sub>n=0</sub><sup>&infin;</sup> (a<sup>n</sup>/n!) H<sub>n</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memanfaatkan fungsi pembangkit secara langsung memberi ekspansi deret tak hingga tanpa menghitung satu pun integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis exp(2ax) = exp(a<sup>2</sup>) &middot; exp(2ax &minus; a<sup>2</sup>) lalu baca koefisien H<sub>n</sub>(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 1: c<sub>n</sub> = e/n!, sehingga e<sup>2x</sup> = e[1 + 2x + (1/2)(4x<sup>2</sup> &minus; 2) + &hellip;]. Pada x = 0: e[1 + 0 &minus; 1 + &hellip;] mendekati 1. Latihan: tentukan c<sub>0</sub> dan c<sub>1</sub> untuk f(x) = e<sup>x</sup> (a = 1/2). (Kunci: c<sub>0</sub> = e<sup>1/4</sup> dan c<sub>1</sub> = (1/2)e<sup>1/4</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Deret konvergen untuk setiap a dan x real.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan lintas bab dari Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis exp(&minus;a<sup>2</sup>) alih-alih exp(+a<sup>2</sup>) saat memindahkan faktor e<sup>&minus;a&sup2;</sup> ke ruas kiri.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat ortogonalitas dan norma Hermite lewat integrasi parsial n kali pada rumus Rodrigues (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi H<sub>n</sub>(x) = (&minus;1)<sup>n</sup> e<sup>x&sup2;</sup> d<sup>n</sup>/dx<sup>n</sup>(e<sup>&minus;x&sup2;</sup>)</li>
    <li>Saling hapus faktor e<sup>&minus;x&sup2;</sup> dan e<sup>x&sup2;</sup></li>
    <li>Tanda (&minus;1)<sup>n</sup> dari Rodrigues dan (&minus;1)<sup>n</sup> dari integrasi parsial menjadi +1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = n, turunan ke-n dari H<sub>n</sub>(x) tepat sama dengan 2<sup>n</sup> n!, yang langsung melahirkan faktor norma saat dikalikan integral Gauss &radic;&pi;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan integrasi parsial n kali dan pastikan seluruh suku tepi di &plusmn;&infin; lenyap oleh peluruhan e<sup>&minus;x&sup2;</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil m = n: &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> (2<sup>n</sup> n!) e<sup>&minus;x&sup2;</sup> dx = 2<sup>n</sup> n! &radic;&pi;. Untuk m &lt; n, turunan ke-n dari H<sub>m</sub>(x) tepat 0. Latihan: mengapa suku tepi e<sup>&minus;x&sup2;</sup>P(x) selalu nol di x &rarr; &plusmn;&infin; untuk polinomial P apa pun? (Kunci: karena laju peluruhan eksponensial kuadratik mengalahkan setiap pertumbuhan polinomial.)</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti berlaku untuk semua bilangan bulat nonnegatif m dan n.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan metode pembuktian Laguerre Bab 4F.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung turunan ke-n dari koefisien 2<sup>n</sup>x<sup>n</sup> sehingga faktor 2<sup>n</sup> terlewat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Hubungan rekursi Hermite</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun identitas rekurensi tiga suku, rumus turunan, serta operator naik-turun pada polinomial Hermite yang sangat penting bagi mekanika kuantum.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan dua identitas inti Hermite: H<sub>n</sub>&prime;(x) = 2n H<sub>n&minus;1</sub>(x) dan H<sub>n+1</sub>(x) = 2xH<sub>n</sub>(x) &minus; 2nH<sub>n&minus;1</sub>(x) (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunkan fungsi pembangkit terhadap x untuk mendapat H<sub>n</sub>&prime; = 2n H<sub>n&minus;1</sub></li>
    <li>Turunkan fungsi pembangkit terhadap t untuk mendapat H<sub>n+1</sub> = 2xH<sub>n</sub> &minus; 2nH<sub>n&minus;1</sub></li>
    <li>Gabungkan keduanya: H<sub>n+1</sub> = 2xH<sub>n</sub> &minus; H<sub>n</sub>&prime;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan kedua identitas menghasilkan operator tangga (raising operator) (2x &minus; d/dx)H<sub>n</sub> = H<sub>n+1</sub> yang menjadi tulang punggung osilator harmonik kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan turunan parsial fungsi pembangkit G(x, t) = exp(2xt &minus; t<sup>2</sup>) lalu samakan koefisien t<sup>n</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji n = 2: H<sub>2</sub>&prime;(x) = 8x = 4(2x) = 2(2)H<sub>1</sub>(x). Uji operator naik pada H<sub>2</sub>: (2x &minus; d/dx)(4x<sup>2</sup> &minus; 2) = 8x<sup>3</sup> &minus; 4x &minus; 8x = 8x<sup>3</sup> &minus; 12x = H<sub>3</sub>(x). Latihan: gunakan operator (2x &minus; d/dx) pada H<sub>1</sub>(x) = 2x untuk menghasilkan H<sub>2</sub>(x). (Kunci: 2x(2x) &minus; 2 = 4x<sup>2</sup> &minus; 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada identitas diferensial dan aljabar tingkat satu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat hitung matriks kuantum Bab 15 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada operator naik menjadi (2x + d/dx) alih-alih (2x &minus; d/dx).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas turunan kedua dan mengecek konsistensi terhadap persamaan diferensial Hermite (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi H<sub>n</sub>&prime; = 2nH<sub>n&minus;1</sub> ke dalam H<sub>n</sub>&Prime; = 4n(n &minus; 1)H<sub>n&minus;2</sub></li>
    <li>Pengujian silang ke persamaan y&Prime; &minus; 2xy&prime; + 2ny = 0</li>
    <li>Validasi numerik pada n = 3 di x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan rumus turunan dan rekurensi tiga suku membuktikan kembali persamaan diferensial aslinya secara aljabar murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan ekspresi H<sub>n</sub>&prime; dan H<sub>n</sub>&Prime; ke ruas kiri ODE lalu sederhanakan memakai rekurensi tiga suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 3, x = 1: H<sub>3</sub>(1) = &minus;4, H<sub>2</sub>(1) = 2, H<sub>1</sub>(1) = 2. Maka H<sub>3</sub>&prime;(1) = 6(2) = 12 dan H<sub>3</sub>&Prime;(1) = 24(2) = 48. Cek ODE: 48 &minus; 2(1)(12) + 6(&minus;4) = 48 &minus; 24 &minus; 24 = 0. Latihan: hitung H<sub>4</sub>&prime;(0) menggunakan rumus turunan. (Kunci: 8 H<sub>3</sub>(0) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji silang dilakukan untuk memastikan nol salah tanda pada identitas Bab 8A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 5A dengan Bab 8A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien n dengan (n &minus; 1) saat menurunkan dua kali berturut-turut.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral matriks transisi &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> x e<sup>&minus;x&sup2;</sup> H<sub>m</sub>(x) H<sub>n</sub>(x) dx dengan aturan seleksi m = n &plusmn; 1 (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah xH<sub>n</sub>(x) = (1/2)H<sub>n+1</sub>(x) + nH<sub>n&minus;1</sub>(x)</li>
    <li>Terapkan sifat ortogonalitas Bab 7A</li>
    <li>Nilai tak nol hanya saat m = n + 1 atau m = n &minus; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi tiga suku langsung menghasilkan aturan seleksi dipol pada fisika kuantum tanpa menghitung satu pun integral eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti xH<sub>n</sub>(x) dengan kombinasi linier H<sub>n+1</sub> dan H<sub>n&minus;1</sub> lalu gunakan hasil kali dalam &delta;<sub>m,n&plusmn;1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = n + 1: integral = (1/2) ||H<sub>n+1</sub>||<sup>2</sup> = 2<sup>n</sup> (n + 1)! &radic;&pi;. Untuk m = n &minus; 1: integral = n ||H<sub>n&minus;1</sub>||<sup>2</sup> = 2<sup>n&minus;1</sup> n! &radic;&pi;. Latihan: berapa nilai integral untuk m = 3 dan n = 1? (Kunci: 0 karena |3 &minus; 1| = 2 &ne; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menangani perkalian satu faktor x; faktor x<sup>2</sup> diuji sebagai perluasan di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk menghitung nilai harap &lang;x&rang; dan &lang;x<sup>2</sup>&rang; di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/2 di depan H<sub>n+1</sub> saat menyelesaikan xH<sub>n</sub> dari rekurensi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tabel empat identitas utama Hermite (rekurensi, turunan, operator naik, dan perkalian x) beserta syarat indeksnya (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H<sub>n+1</sub> = 2xH<sub>n</sub> &minus; 2nH<sub>n&minus;1</sub> (n &ge; 1)</li>
    <li>H<sub>n</sub>&prime; = 2nH<sub>n&minus;1</sub> (n &ge; 1)</li>
    <li>xH<sub>n</sub> = (1/2)H<sub>n+1</sub> + nH<sub>n&minus;1</sub> (n &ge; 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kotak referensi ringkas mencegah kesalahan faktor 2 ketika berpindah antara rumus turunan dan rekurensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan kasus batas n = 0 (misalnya H<sub>0</sub>&prime; = 0 dan H<sub>1</sub> = 2xH<sub>0</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh identitas konsisten untuk n = 0 bila ditetapkan H<sub>&minus;1</sub>(x) = 0. Latihan: cek rumus xH<sub>n</sub> untuk n = 0 dengan H<sub>&minus;1</sub> = 0. (Kunci: xH<sub>0</sub> = (1/2)H<sub>1</sub> = (1/2)(2x) = x, benar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada identitas yang digunakan dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan bagi Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan n = 0 pada rumus yang melibatkan H<sub>n&minus;1</sub> tanpa konvensi H<sub>&minus;1</sub> = 0.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hubungan operator tangga terboboti &minus;(d/dx &minus; 2x) = e<sup>x&sup2;</sup>(&minus;d/dx)e<sup>&minus;x&sup2;</sup> dengan faktor bobot Gauss (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas turunan hasil kali: d/dx(e<sup>&minus;x&sup2;</sup> f) = e<sup>&minus;x&sup2;</sup>(f&prime; &minus; 2xf)</li>
    <li>Bukti cepat bahwa operator naik memetakan H<sub>n</sub> ke H<sub>n+1</sub></li>
    <li>Konsistensi terhadap rumus Rodrigues Bab 6A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menulis ulang operator naik dengan faktor bobot menjelaskan secara langsung mengapa rumus Rodrigues Hermite tidak memiliki pembagi faktorial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan hasil kali pada d/dx(e<sup>&minus;x&sup2;</sup> H<sub>n</sub>) lalu bandingkan dengan rumus Rodrigues.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>e<sup>x&sup2;</sup>(&minus;d/dx)[e<sup>&minus;x&sup2;</sup> H<sub>n</sub>] = 2xH<sub>n</sub> &minus; H<sub>n</sub>&prime; = H<sub>n+1</sub>. Latihan: terapkan operator tersebut dua kali pada H<sub>0</sub> = 1. (Kunci: menghasilkan H<sub>2</sub>(x) = 4x<sup>2</sup> &minus; 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjembatani aljabar rekurensi dan struktur diferensial swadamping.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan Hermite sebelum masuk ke keluarga Chebyshev.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan kali faktor e<sup>x&sup2;</sup> dan e<sup>&minus;x&sup2;</sup> sehingga turunan mengenai fungsi yang salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Persamaan Chebyshev</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial Chebyshev jenis pertama pada selang [&minus;1, 1], transformasi trigonometrinya, serta solusi tertutup berbentuk kosinus.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan diferensial Chebyshev jenis pertama (1 &minus; x<sup>2</sup>)y&Prime; &minus; xy&prime; + n<sup>2</sup>y = 0 pada selang [&minus;1, 1] (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku: (1 &minus; x<sup>2</sup>)y&Prime; &minus; xy&prime; + n<sup>2</sup>y = 0</li>
    <li>Perbedaan utama dari Legendre: koefisien y&prime; adalah &minus;x (bukan &minus;2x) dan nilai eigen n<sup>2</sup> (bukan n(n+1))</li>
    <li>Bentuk swadamping d/dx[(1 &minus; x<sup>2</sup>)<sup>1/2</sup>y&prime;] + n<sup>2</sup>(1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup>y = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan kecil koefisien dari persamaan Legendre mengubah fungsi bobot dari 1 menjadi (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> yang memuncak di dekat tepi x = &plusmn;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi seluruh suku dengan (1 &minus; x<sup>2</sup>)<sup>1/2</sup> untuk memastikan bentuk swadampingnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji y = x untuk n = 1: y&prime; = 1, y&Prime; = 0, memberi (1 &minus; x<sup>2</sup>)(0) &minus; x(1) + 1<sup>2</sup>(x) = 0. Latihan: uji y = 2x<sup>2</sup> &minus; 1 untuk n = 2. (Kunci: y&prime; = 4x, y&Prime; = 4, memberi 4(1 &minus; x<sup>2</sup>) &minus; 4x<sup>2</sup> + 4(2x<sup>2</sup> &minus; 1) = 4 &minus; 8x<sup>2</sup> + 8x<sup>2</sup> &minus; 4 = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada Chebyshev jenis pertama T<sub>n</sub>(x); jenis kedua U<sub>n</sub>(x) hanya disinggung sebagai solusi kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Memulai bagian ketiga buku setelah Laguerre dan Hermite.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara persamaan Chebyshev ((1 &minus; x<sup>2</sup>)y&Prime; &minus; xy&prime; + n<sup>2</sup>y = 0) dan Legendre ((1 &minus; x<sup>2</sup>)y&Prime; &minus; 2xy&prime; + n(n+1)y = 0).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan Chebyshev menjadi osilator harmonik sederhana d<sup>2</sup>y/d&theta;<sup>2</sup> + n<sup>2</sup>y = 0 lewat substitusi x = cos &theta; (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x = cos &theta;, &theta; &isin; [0, &pi;]</li>
    <li>Aturan rantai: dy/d&theta; = &minus;sin &theta; &middot; dy/dx</li>
    <li>Solusi umum y(&theta;) = c<sub>1</sub> cos(n&theta;) + c<sub>2</sub> sin(n&theta;)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi sudut x = cos &theta; langsung memperlihatkan bahwa seluruh sifat Chebyshev berasal dari identitas trigonometri biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan turunan kedua d<sup>2</sup>y/d&theta;<sup>2</sup> = sin<sup>2</sup>&theta; &middot; y&Prime; &minus; cos &theta; &middot; y&prime; = (1 &minus; x<sup>2</sup>)y&Prime; &minus; xy&prime;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari solusi umum y(&theta;) = c<sub>1</sub> cos(n&theta;) + c<sub>2</sub> sin(n&theta;), bagian pertama memberi polinomial T<sub>n</sub>(x) = cos(n arccos x) yang berhingga dan halus di [&minus;1, 1]. Latihan: berapa nilai T<sub>n</sub>(1) untuk setiap bilangan bulat n? (Kunci: cos(n &middot; 0) = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Selang &theta; &isin; [0, &pi;] memetakan satu-satu ke x &isin; [&minus;1, 1].</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembuktian mudah pada Bab 10 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif pada dx/d&theta; = &minus;sin &theta; saat menerapkan aturan rantai.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai tepi dan paritas Chebyshev: T<sub>n</sub>(1) = 1, T<sub>n</sub>(&minus;1) = (&minus;1)<sup>n</sup>, dan |T<sub>n</sub>(x)| &le; 1 pada [&minus;1, 1] (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh T<sub>n</sub>(x) berosilasi seragam antara &minus;1 dan +1 di [&minus;1, 1]</li>
    <li>Paritas: T<sub>n</sub>(&minus;x) = (&minus;1)<sup>n</sup> T<sub>n</sub>(x)</li>
    <li>Nilai di x = 0: T<sub>2m+1</sub>(0) = 0, T<sub>2m</sub>(0) = (&minus;1)<sup>m</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat osilasi beramplitudo sama (equioscillation) antara &minus;1 dan +1 inilah yang mendasari sifat minimaks Chebyshev di Bab 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cos(n&theta;) pada &theta; = 0 (x = 1), &theta; = &pi;/2 (x = 0), dan &theta; = &pi; (x = &minus;1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada &theta; = &pi;/2 (x = 0): cos(n&pi;/2) bernilai 0 bila n ganjil, +1 bila n = 0, 4, 8, &hellip;, dan &minus;1 bila n = 2, 6, 10, &hellip;. Latihan: tentukan nilai T<sub>5</sub>(&minus;1) dan T<sub>6</sub>(0). (Kunci: T<sub>5</sub>(&minus;1) = &minus;1 dan T<sub>6</sub>(0) = cos(3&pi;) = &minus;1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada selang [&minus;1, 1]; di luar selang itu T<sub>n</sub>(x) tumbuh cepat seperti cosh(n arccosh |x|).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan uji cepat tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap batas |T<sub>n</sub>(x)| &le; 1 tetap berlaku untuk |x| &gt; 1.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali solusi kedua sin(n arccos x) = &radic;(1 &minus; x<sup>2</sup>) U<sub>n&minus;1</sub>(x) serta kaitannya dengan fungsi pembangkit (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis kedua U<sub>n&minus;1</sub>(x) = sin(n&theta;)/sin &theta; adalah polinomial, tetapi faktor &radic;(1 &minus; x<sup>2</sup>) membuat turunannya tak hingga di &plusmn;1</li>
    <li>Fungsi pembangkit T<sub>n</sub>: (1 &minus; xt)/(1 &minus; 2xt + t<sup>2</sup>) = &sum;<sub>n=0</sub><sup>&infin;</sup> T<sub>n</sub>(x)t<sup>n</sup></li>
    <li>Uji x = 1 memberi (1 &minus; t)/(1 &minus; t)<sup>2</sup> = 1/(1 &minus; t) = &sum; t<sup>n</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun solusi kedua bukan polinomial, bentuknya sangat berguna untuk mengecek kemandirian linier (Wronskian tak nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan x = 1 dan x = 0 ke fungsi pembangkit untuk memvalidasi koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 0: 1/(1 + t<sup>2</sup>) = 1 &minus; t<sup>2</sup> + t<sup>4</sup> &minus; &hellip;, cocok tepat dengan nilai T<sub>0</sub>(0)=1, T<sub>1</sub>(0)=0, T<sub>2</sub>(0)=&minus;1, T<sub>3</sub>(0)=0, T<sub>4</sub>(0)=1. Latihan: berapa nilai U<sub>0</sub>(x) dan U<sub>1</sub>(x)? (Kunci: U<sub>0</sub>(x) = sin &theta;/sin &theta; = 1; U<sub>1</sub>(x) = sin(2&theta;)/sin &theta; = 2 cos &theta; = 2x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada Chebyshev jenis pertama untuk seluruh bab aplikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar fungsi pembangkit tiga keluarga di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara fungsi pembangkit T<sub>n</sub> (pembilang 1 &minus; xt) dan U<sub>n</sub> (pembilang 1).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan fitur inti persamaan Chebyshev terhadap Laguerre dan Hermite dalam daftar ringkas (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain terbatas [&minus;1, 1] dengan titik singular tepi di x = &plusmn;1</li>
    <li>Solusi berupa fungsi kosinus sederhana tanpa deret tak hingga</li>
    <li>Bobot (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> memuncak di kedua ujung selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan Laguerre dan Hermite yang hidup di selang tak hingga, Chebyshev bekerja pada selang kompak [&minus;1, 1] sehingga ideal bagi hampiran fungsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tiga pembeda utama: selang, bobot, dan keberadaan rumus trigonometri tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumus T<sub>n</sub>(x) = cos(n arccos x) memungkinkan evaluasi langsung tanpa rekurensi pada titik mana pun di [&minus;1, 1]. Latihan: mengapa Chebyshev sering lebih dipilih untuk hampiran numerik pada [&minus;1, 1] dibanding deret Taylor di x = 0? (Kunci: karena galat Chebyshev tersebar merata di seluruh selang, bukan hanya akurat di sekitar x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan kualitatif pengantar sebelum pembahasan minimaks Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi Bab 10 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bobot Chebyshev mengecil di tepi padahal justru menuju +&infin; di x = &plusmn;1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Polinomial Chebyshev dan sifat minimaks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun T<sub>0</sub> sampai T<sub>5</sub> melalui identitas kosinus sudut ganda dan rekurensi, lalu membahas sifat minimaks (teorema Chebyshev) untuk optimasi galat maksimum.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan T<sub>0</sub>(x) sampai T<sub>5</sub>(x) dari rekurensi T<sub>n+1</sub>(x) = 2xT<sub>n</sub>(x) &minus; T<sub>n&minus;1</sub>(x) (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>T<sub>0</sub>(x) = 1; T<sub>1</sub>(x) = x; T<sub>2</sub>(x) = 2x<sup>2</sup> &minus; 1</li>
    <li>T<sub>3</sub>(x) = 4x<sup>3</sup> &minus; 3x; T<sub>4</sub>(x) = 8x<sup>4</sup> &minus; 8x<sup>2</sup> + 1</li>
    <li>T<sub>5</sub>(x) = 16x<sup>5</sup> &minus; 20x<sup>3</sup> + 5x</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi Chebyshev berasal langsung dari identitas trigonometri cos((n+1)&theta;) + cos((n&minus;1)&theta;) = 2 cos &theta; cos(n&theta;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari T<sub>0</sub> = 1 dan T<sub>1</sub> = x, lalu hitung setiap suku baru sebagai 2xT<sub>n</sub> &minus; T<sub>n&minus;1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: T<sub>5</sub>(x) = 2x(8x<sup>4</sup> &minus; 8x<sup>2</sup> + 1) &minus; (4x<sup>3</sup> &minus; 3x) = 16x<sup>5</sup> &minus; 20x<sup>3</sup> + 5x. Uji di x = 1: 16 &minus; 20 + 5 = 1. Latihan: evaluasi T<sub>4</sub>(0,5) menggunakan bentuk polinomial maupun cos(4&pi;/3). (Kunci: 8(0,0625) &minus; 8(0,25) + 1 = &minus;0,5; cos(4&pi;/3) = &minus;0,5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada derajat 5 untuk rujukan tabel lengkap Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil T<sub>n</sub> = cos(n&theta;) dari Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada &minus;T<sub>n&minus;1</sub> atau lupa mengalikan T<sub>n</sub> dengan 2x.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien terdepan 2<sup>n&minus;1</sup> (n &ge; 1) serta rumus eksak akar dan titik ekstrem T<sub>n</sub>(x) di [&minus;1, 1] (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien x<sup>n</sup>: 2<sup>n&minus;1</sup> untuk setiap n &ge; 1</li>
    <li>Akar (simpul Chebyshev): x<sub>k</sub> = cos([(2k &minus; 1)&pi;]/(2n)), k = 1, &hellip;, n</li>
    <li>Titik ekstrem (nilai &plusmn;1): x<sub>j</sub>* = cos(j&pi;/n), j = 0, &hellip;, n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan bahwa simpul-simpul Chebyshev mengumpul lebih rapat di dekat tepi x = &plusmn;1, yang secara efektif menekan lonjakan galat (fenomena Runge).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan cos(n&theta;) = 0 untuk mencari akar dan cos(n&theta;) = &plusmn;1 untuk mencari titik ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T<sub>3</sub>(x): akar terletak di cos(&pi;/6) = &radic;3/2 &approx; 0,86603, cos(&pi;/2) = 0, dan cos(5&pi;/6) = &minus;&radic;3/2 &approx; &minus;0,86603. Titik ekstremnya di x = 1 (+1), 0,5 (&minus;1), &minus;0,5 (+1), dan &minus;1 (&minus;1). Latihan: sebutkan keempat akar T<sub>4</sub>(x) dalam bentuk kosinus. (Kunci: cos(&pi;/8), cos(3&pi;/8), cos(5&pi;/8), dan cos(7&pi;/8).)</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh n akar dan n + 1 titik ekstrem selalu berada di dalam [&minus;1, 1].</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar ekonomi deret dan interpolasi minimaks Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien terdepan T<sub>n</sub>(x) adalah 2<sup>n</sup> seperti Hermite alih-alih 2<sup>n&minus;1</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan menerapkan sifat minimaks Chebyshev: polinomial monik T&#771;<sub>n</sub>(x) = T<sub>n</sub>(x)/2<sup>n&minus;1</sup> meminimalkan nilai maksimum |p<sub>n</sub>(x)| pada [&minus;1, 1] (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi polinomial monik (koefisien x<sup>n</sup> sama dengan 1)</li>
    <li>Nilai maksimum terkecil yang mungkin pada [&minus;1, 1] adalah tepat 1/2<sup>n&minus;1</sup></li>
    <li>Mekanisme ekonomi deret (telescoping power series)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di antara semua polinomial monik berderajat n, hanya T&#771;<sub>n</sub>(x) yang memiliki amplitudo maksimum paling kecil di [&minus;1, 1], yakni 1/2<sup>n&minus;1</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memotong suku pangkat tinggi x<sup>n</sup> dengan galat maksimum minimum, nyatakan x<sup>n</sup> dalam T<sub>n</sub> lalu buang suku T<sub>n</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari T<sub>3</sub>(x) = 4x<sup>3</sup> &minus; 3x diperoleh x<sup>3</sup> = (1/4)T<sub>3</sub>(x) + (3/4)x. Dengan membuang (1/4)T<sub>3</sub>(x), x<sup>3</sup> dihampiri oleh (3/4)x pada [&minus;1, 1] dengan galat maksimum tepat 1/4 = 0,25 (jauh lebih baik daripada 0 yang galatnya 1). Latihan: berapakah galat maksimum penghematan derajat x<sup>4</sup> menggunakan T<sub>4</sub>(x)? (Kunci: 1/2<sup>3</sup> = 1/8 = 0,125.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kontradiksi minimaks memakai sifat bergantian tanda pada n + 1 titik ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada hampiran fungsi e<sup>x</sup> di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat pemangkasan x<sup>3</sup> &approx; 0,75x terbesar hanya di x = 1, padahal juga mencapai &plusmn;0,25 di x = &plusmn;0,5.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan tabel nilai T<sub>0</sub>(x) sampai T<sub>5</sub>(x) pada lima titik uji x = &minus;1, &minus;0,5, 0, 0,5, dan 1 (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>T<sub>0</sub>: 1; 1; 1; 1; 1 dan T<sub>1</sub>: &minus;1; &minus;0,5; 0; 0,5; 1</li>
    <li>T<sub>2</sub>: 1; &minus;0,5; &minus;1; &minus;0,5; 1 dan T<sub>3</sub>: &minus;1; 1; 0; &minus;1; 1</li>
    <li>T<sub>4</sub>: 1; &minus;0,5; 1; &minus;0,5; 1 dan T<sub>5</sub>: &minus;1; &minus;0,5; 0; 0,5; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik x = 0,5 (&theta; = &pi;/3), seluruh nilai T<sub>n</sub>(0,5) berulang periodik dengan periode 6 (1; 0,5; &minus;0,5; &minus;1; &minus;0,5; 0,5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai sudut istimewa &theta; = &pi;, 2&pi;/3, &pi;/2, &pi;/3, 0 untuk memeriksa setiap baris dengan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa baris T<sub>5</sub>(x) pada kelima titik uji tersebut tepat sama nilainya dengan T<sub>1</sub>(x) karena 5(&pi;/3) = 2&pi; &minus; &pi;/3 memiliki kosinus sama dengan cos(&pi;/3). Latihan: tentukan nilai T<sub>6</sub>(0,5) tanpa menghitung pangkat enam. (Kunci: cos(6&pi;/3) = cos(2&pi;) = +1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Titik uji dipilih agar seluruh nilainya rasional eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi isi baris Chebyshev pada tabel induk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira nilai T<sub>3</sub>(0,5) positif padahal cos(3&pi;/3) = cos(&pi;) = &minus;1.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan monomial x<sup>2</sup>, x<sup>3</sup>, dan x<sup>4</sup> ke dalam kombinasi linier T<sub>k</sub>(x) untuk menghemat derajat deret (Zill, 2018, Bab Series Solutions).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x<sup>2</sup> = (1/2)(T<sub>0</sub> + T<sub>2</sub>)</li>
    <li>x<sup>3</sup> = (1/4)(3T<sub>1</sub> + T<sub>3</sub>)</li>
    <li>x<sup>4</sup> = (1/8)(3T<sub>0</sub> + 4T<sub>2</sub> + T<sub>4</sub>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengonversi pangkat x ke basis T<sub>k</sub> merupakan langkah wajib sebelum melakukan penghematan deret (Chebyshev economization).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isolasi pangkat tertinggi dari polinomial T<sub>n</sub> secara bertahap dari derajat kecil ke besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji x<sup>4</sup> di x = 1: (1/8)(3 + 4 + 1) = 1. Uji di x = 0: (1/8)(3 &minus; 4 + 1) = 0. Latihan: gunakan rumus di atas untuk menghemat f(x) = x + x<sup>3</sup> menjadi polinomial linear pada [&minus;1, 1]. (Kunci: x + 0,75x = 1,75x dengan galat maksimum 0,25.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi sampai derajat 4 untuk pengerjaan aljabar ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang langsung pada soal cerita hampiran Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan koefisien pecahan tanpa menyamakan penyebut saat menggabungkan T<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kaitan antara bentuk bobot (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> dan kerapatan simpul Chebyshev di tepi [&minus;1, 1] (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian variabel d&theta; = &minus;dx / &radic;(1 &minus; x<sup>2</sup>)</li>
    <li>Jarak sudut seragam &Delta;&theta; = &pi;/n menjadi rapat di dekat x = &plusmn;1</li>
    <li>Menjelaskan penekanan galat di dekat tepi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan akar Chebyshev di x = &plusmn;1 tepat mengikuti bentuk fungsi bobot (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> karena keduanya berasal dari faktor Jacobian transformasi x = cos &theta;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sebaran titik x<sub>k</sub> = cos((2k &minus; 1)&pi;/(2n)) terhadap grafik 1/&radic;(1 &minus; x<sup>2</sup>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4, jarak dua akar tengah (0,3827 ke &minus;0,3827) adalah 0,765, sedangkan jarak akar terluar ke tepi (0,9239 ke 1) hanya 0,076 (sepuluh kali lebih rapat). Latihan: pada selang mana bobot Chebyshev bernilai lebih besar, di x = 0 atau di x = 0,9? (Kunci: di x = 0,9, nilainya 1/&radic;0,19 &approx; 2,294 dibanding 1 di x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis bersifat geometris dan komparatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar integral ortogonalitas Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka titik-titik simpul Chebyshev berjarak sama (uniform) di selang [&minus;1, 1].</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Ortogonalitas Chebyshev</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan sifat ortogonalitas serta norma polinomial Chebyshev jenis pertama terhadap bobot (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> pada [&minus;1, 1] lewat substitusi sudut.</p>

  <details>
  <summary><h3>A. Bobot akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan ortogonalitas Chebyshev &int;<sub>&minus;1</sub><sup>1</sup> [T<sub>m</sub>(x)T<sub>n</sub>(x) / &radic;(1 &minus; x<sup>2</sup>)] dx dengan norma &pi; untuk n = 0 dan &pi;/2 untuk n &ge; 1 (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil 0 untuk setiap m &ne; n</li>
    <li>Hasil &pi; (&approx; 3,14159) bila m = n = 0</li>
    <li>Hasil &pi;/2 (&approx; 1,57080) bila m = n &ge; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan faktor 2 antara norma n = 0 (&pi;) dan n &ge; 1 (&pi;/2) sangat penting diingat karena memunculkan konvensi suku pertama c<sub>0</sub>/2 atau pembagi &pi;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah indeks n bernilai nol sebelum menentukan pembagi norma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = n = 3: &int;<sub>&minus;1</sub><sup>1</sup> [T<sub>3</sub>(x)]<sup>2</sup>(1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> dx = &pi;/2 &approx; 1,57080. Latihan: berapa nilai &int;<sub>&minus;1</sub><sup>1</sup> [T<sub>0</sub>(x)]<sup>2</sup>(1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> dx? (Kunci: &pi;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk jenis pertama T<sub>n</sub>; jenis kedua U<sub>n</sub> memiliki norma &pi;/2 terhadap bobot &radic;(1 &minus; x<sup>2</sup>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rumus koefisien Fourier-Chebyshev di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi koefisien c<sub>0</sub> dengan &pi;/2 alih-alih &pi;, sehingga konstanta awal meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ortogonalitas Chebyshev secara utuh lewat substitusi x = cos &theta; menjadi integral ortogonalitas deret kosinus Fourier (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah dx/&radic;(1 &minus; x<sup>2</sup>) menjadi &minus;d&theta; lalu tukar batas [&pi;, 0] menjadi [0, &pi;]</li>
    <li>Integran berubah menjadi cos(m&theta;) cos(n&theta;)</li>
    <li>Gunakan identitas 2 cos A cos B = cos(A &minus; B) + cos(A + B)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi sudut mengubah seluruh bukti ortogonalitas Chebyshev menjadi soal trigonometri satu baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi &int;<sub>0</sub><sup>&pi;</sup> cos(m&theta;) cos(n&theta;) d&theta; untuk tiga kasus: m &ne; n, m = n = 0, dan m = n &ge; 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = n &ge; 1: (1/2) &int;<sub>0</sub><sup>&pi;</sup> [1 + cos(2n&theta;)] d&theta; = (1/2)[&pi; + 0] = &pi;/2. Untuk m = n = 0: &int;<sub>0</sub><sup>&pi;</sup> 1 d&theta; = &pi;. Latihan: selesaikan kasus m = 1, n = 2 secara eksplisit. (Kunci: (1/2)&int;<sub>0</sub><sup>&pi;</sup> [cos &theta; + cos(3&theta;)] d&theta; = (1/2)[sin &theta; + (1/3)sin(3&theta;)]<sub>0</sub><sup>&pi;</sup> = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan rumus Rodrigues atau integrasi parsial berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat kontras dengan bukti Rodrigues di Bab 4F dan 7F.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menukar arah batas [&pi;, 0] menjadi [0, &pi;] sehingga mendapat tanda negatif.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret Fourier-Chebyshev f(x) = &sum;<sub>n=0</sub><sup>&infin;</sup> c<sub>n</sub> T<sub>n</sub>(x) menggunakan c<sub>0</sub> = (1/&pi;)&int;<sub>0</sub><sup>&pi;</sup> f(cos &theta;) d&theta; dan c<sub>n</sub> = (2/&pi;)&int;<sub>0</sub><sup>&pi;</sup> f(cos &theta;) cos(n&theta;) d&theta; (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan persis dengan deret kosinus Fourier pada peubah &theta;</li>
    <li>Contoh f(x) = |x| memberi c<sub>0</sub> = 2/&pi; dan c<sub>2</sub> = 4/(3&pi;)</li>
    <li>Pengujian balik kesesuaian di x = 1 dan x = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi kontinu di [&minus;1, 1] otomatis berubah menjadi fungsi genap 2&pi;-periodik f(cos &theta;) sehingga deret Chebyshevnya mewarisi seluruh sifat konvergensi deret Fourier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti x dengan cos &theta; lalu hitung integral kosinus seperti biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = |x|, f(cos &theta;) = |cos &theta;|. Maka c<sub>0</sub> = (2/&pi;)&int;<sub>0</sub><sup>&pi;/2</sup> cos &theta; d&theta; = 2/&pi; &approx; 0,63662. Untuk n = 2: c<sub>2</sub> = (4/&pi;)&int;<sub>0</sub><sup>&pi;/2</sup> cos &theta; cos(2&theta;) d&theta; = (2/&pi;)&int;<sub>0</sub><sup>&pi;/2</sup> [cos(3&theta;) + cos &theta;] d&theta; = (2/&pi;)(&minus;1/3 + 1) = 4/(3&pi;) &approx; 0,42441. Latihan: berapa nilai seluruh koefisien c<sub>n</sub> ganjil untuk f(x) = |x|? (Kunci: 0 karena |x| adalah fungsi genap.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua suku awal sebagai pembanding hampiran.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penerapan langsung pada Bab 16 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 2/&pi; untuk c<sub>0</sub> sehingga nilai rata-rata menjadi dua kali lebih besar.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan identitas Parseval Chebyshev: &pi; c<sub>0</sub><sup>2</sup> + (&pi;/2) &sum;<sub>n=1</sub><sup>&infin;</sup> c<sub>n</sub><sup>2</sup> = &int;<sub>&minus;1</sub><sup>1</sup> [f(x)]<sup>2</sup>(1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> dx (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot norma c<sub>0</sub><sup>2</sup> adalah &pi;, sedangkan c<sub>n</sub><sup>2</sup> (n &ge; 1) adalah &pi;/2</li>
    <li>Sisa galat kuadrat berbobot sama dengan (&pi;/2) &sum;<sub>n=N+1</sub><sup>&infin;</sup> c<sub>n</sub><sup>2</sup></li>
    <li>Hubungan langsung dengan peluruhan koefisien Chebyshev</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena |T<sub>n</sub>(x)| &le; 1 di seluruh [&minus;1, 1], jumlah nilai mutlak koefisien ekor &sum;<sub>n=N+1</sub><sup>&infin;</sup> |c<sub>n</sub>| juga menjadi batas atas ketat bagi galat maksimum (uniform error).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kedua ukuran galat: Parseval untuk energi rata-rata dan &sum;|c<sub>k</sub>| untuk batas atas galat mutlak maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x<sup>2</sup> = (1/2)T<sub>0</sub> + (1/2)T<sub>2</sub>: ruas kiri Parseval = &pi;(1/4) + (&pi;/2)(1/4) = 3&pi;/8, tepat sama dengan &int;<sub>0</sub><sup>&pi;</sup> cos<sup>4</sup>&theta; d&theta; = 3&pi;/8. Latihan: uji Parseval pada f(x) = x = T<sub>1</sub>(x). (Kunci: (&pi;/2)(1<sup>2</sup>) = &pi;/2, sama dengan &int;<sub>0</sub><sup>&pi;</sup> cos<sup>2</sup>&theta; d&theta; = &pi;/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan dasar teori galat Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 4D dan 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas atas galat maksimum dengan akar jumlah kuadrat tanpa menyertakan perbedaan norma L<sup>2</sup> dan L<sup>&infin;</sup>.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi mengapa galat pada pendekatan Chebyshev jauh lebih kecil daripada deret pangkat biasa di dekat tepi x = &plusmn;1 (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup> memberi penalti lebih besar pada galat di dekat x = &plusmn;1</li>
    <li>Deret Taylor memusatkan ketelitian di x = 0 dan membiarkan galat membesar di tepi</li>
    <li>Keseimbangan galat maksimum di seluruh [&minus;1, 1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optimalitas berbobot L<sup>2</sup> Chebyshev secara alami mendekati optimalitas minimaks (L<sup>&infin;</sup>) di selang [&minus;1, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai bobot di x = 0 (1), x = 0,8 (1,67), dan x = 0,98 (5,03).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Galat sebesar &epsilon; di x = 0,98 berkontribusi sekitar 5 kali lebih besar ke integran berbobot dibanding galat yang sama di pusat x = 0. Latihan: hitung bobot w(x) pada x = 0,6. (Kunci: 1/&radic;(1 &minus; 0,36) = 1/0,8 = 1,25.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji dilakukan secara perbandingan kuantitatif titik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori tiga keluarga polinomial sebelum tabel induk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bobot Chebyshev mengecilkan peran tepi domain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel tiga keluarga polinomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun seluruh persamaan diferensial, domain, bobot, norma, normalisasi, fungsi pembangkit, dan nilai uji Laguerre, Hermite, serta Chebyshev ke dalam satu tabel acuan terpadu.</p>

  <details>
  <summary><h3>A. Kolom keluarga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kolom identifikasi untuk Laguerre L<sub>n</sub>(x), Hermite fisikawan H<sub>n</sub>(x), dan Chebyshev jenis pertama T<sub>n</sub>(x) (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan ODE masing-masing keluarga</li>
    <li>Notasi standar dan catatan versi pembanding (L<sub>n</sub><sup>&alpha;</sup>, He<sub>n</sub>, U<sub>n</sub>)</li>
    <li>Konvensi normalisasi baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyandingkan ketiga keluarga dalam satu tabel mencegah tercampurnya konvensi antarbab saat mengerjakan soal campuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi kolom nama, ODE, serta konvensi normalisasi terlebih dahulu sebelum mengisi nilai integral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laguerre memakai L<sub>n</sub>(0) = 1; Hermite fisikawan memakai koefisien terdepan 2<sup>n</sup>; Chebyshev T<sub>n</sub> memakai T<sub>n</sub>(1) = 1. Latihan: mana di antara ketiga keluarga yang mempunyai versi probabilis He<sub>n</sub>(x) = 2<sup>&minus;n/2</sup> H<sub>n</sub>(x/&radic;2)? (Kunci: Hermite.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup tiga keluarga utama buku ini beserta rujukan singkat Legendre sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2, 5, dan 9 dalam format matriks.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan rumus rekurensi Hermite probabilis dengan normalisasi Hermite fisikawan.</p>
  </details>

  <details>
  <summary><h3>B. Kolom bobot dan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi kolom selang ortogonalitas, fungsi bobot w(x), dan norma kuadrat ||p<sub>n</sub>||<sup>2</sup> tanpa tertukar (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laguerre: [0, &infin;), w = e<sup>&minus;x</sup>, ||L<sub>n</sub>||<sup>2</sup> = 1</li>
    <li>Hermite: (&minus;&infin;, &infin;), w = e<sup>&minus;x&sup2;</sup>, ||H<sub>n</sub>||<sup>2</sup> = 2<sup>n</sup> n! &radic;&pi;</li>
    <li>Chebyshev: [&minus;1, 1], w = (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup>, ||T<sub>0</sub>||<sup>2</sup> = &pi; dan ||T<sub>n</sub>||<sup>2</sup> = &pi;/2 (n &ge; 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga parameter ini (selang, bobot, norma) menentukan secara tunggal rumus koefisien ekspansi deret bagi masing-masing keluarga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan bentuk bobot dengan batas selang: eksponen linier untuk setengah garis, Gauss untuk garis penuh, akar kebalikan untuk [&minus;1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel pembeda ini menegaskan bahwa tidak ada dua keluarga pun yang berbagi selang sekaligus fungsi bobot yang sama. Latihan: keluarga mana yang memiliki norma kuadrat konstan terhadap n selain Laguerre? (Kunci: Chebyshev untuk seluruh n &ge; 1 memiliki norma konstan &pi;/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh nilai norma mengasumsikan normalisasi baku Subbab A.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4, 7, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menaruh selang [&minus;1, 1] pada Laguerre atau e<sup>&minus;x</sup> pada Hermite.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi baris fungsi pembangkit, rumus Rodrigues, dan relasi rekurensi tiga suku untuk ketiga keluarga (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laguerre: (n+1)L<sub>n+1</sub> = (2n+1&minus;x)L<sub>n</sub> &minus; nL<sub>n&minus;1</sub></li>
    <li>Hermite: H<sub>n+1</sub> = 2xH<sub>n</sub> &minus; 2nH<sub>n&minus;1</sub></li>
    <li>Chebyshev: T<sub>n+1</sub> = 2xT<sub>n</sub> &minus; T<sub>n&minus;1</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan bahwa hanya Chebyshev yang memiliki koefisien rekurensi konstan (tidak bergantung pada n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin ketiga rumus rekurensi bersama pasangan suku awal (p<sub>0</sub>, p<sub>1</sub>) masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan awal (p<sub>0</sub>, p<sub>1</sub>): Laguerre (1, 1 &minus; x); Hermite (1, 2x); Chebyshev (1, x). Latihan: uji nilai n = 1 pada ketiga rumus rekurensi di x = 0. (Kunci: L<sub>2</sub>(0) = 3(1) &minus; 1 = 2 dibagi 2 menjadi 1; H<sub>2</sub>(0) = 0 &minus; 2(1) = &minus;2; T<sub>2</sub>(0) = 0 &minus; 1 = &minus;1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi pembangkit dipakai sesuai definisi Bab 2D, 5D, dan 9D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh rumus hitung cepat untuk Bab 14 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil rekurensi Laguerre dengan (n + 1).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur audit tiga titik (x = 0, x = 1, dan paritas) terhadap seluruh entri tabel yang telah dibuat (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Laguerre: L<sub>n</sub>(0) = 1</li>
    <li>Uji Hermite: H<sub>n</sub>(&minus;x) = (&minus;1)<sup>n</sup>H<sub>n</sub>(x) dan suku terdepan 2<sup>n</sup>x<sup>n</sup></li>
    <li>Uji Chebyshev: T<sub>n</sub>(1) = 1 dan |T<sub>n</sub>(x)| &le; 1 di [&minus;1, 1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang tiga titik mendeteksi hampir semua salah salin tanda atau koefisien dalam waktu kurang dari satu menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang setiap uji normalisasi sebelum mengunci tabel sebagai pegangan latihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: L<sub>3</sub>(0) = 1 (lolos); H<sub>3</sub>(x) = 8x<sup>3</sup> &minus; 12x ganjil dengan koefisien 2<sup>3</sup> = 8 (lolos); T<sub>3</sub>(1) = 4 &minus; 3 = 1 (lolos). Latihan: apakah p(x) = x<sup>2</sup> &minus; 0,5 lolos uji normalisasi T<sub>2</sub>(1) = 1? (Kunci: tidak, karena p(1) = 0,5 &ne; 1; harus dikalikan 2 menjadi 2x<sup>2</sup> &minus; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai protokol audit mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pencegahan kesalahan di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hafalan tanpa melakukan uji titik batas x = 0 atau x = 1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan kolom perbandingan aplikasi fisika dan komputasi bagi ketiga keluarga polinomial (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laguerre: fungsi radial atom hidrogen dan antrian/keandalan eksponensial</li>
    <li>Hermite: osilator harmonik kuantum dan deret Edgeworth/Gauss</li>
    <li>Chebyshev: hampiran fungsi minimaks, metode spektral, dan filter digital</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui domain fisik tiap keluarga membantu memilih basis ortogonal yang paling tepat begitu menghadapi soal terapan baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan sifat selang dengan geometri masalah fisik yang dimodelkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak radial atom r &isin; [0, &infin;) cocok dengan Laguerre; koordinat getaran kuantum x &isin; (&minus;&infin;, &infin;) cocok dengan Hermite; hampiran kurva pada selang berhingga [a, b] yang diskala ke [&minus;1, 1] cocok dengan Chebyshev. Latihan: keluarga mana yang paling cocok untuk memodelkan distribusi peluang pada seluruh garis real dengan ekor Gauss? (Kunci: Hermite.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan aplikasi bersifat konseptual untuk panduan pemodelan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari teori Bab 1–12 menuju latihan Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan basis Chebyshev pada domain tak hingga tanpa pemetaan variabel terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum polinomial ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendiagnosis kekeliruan paling sering saat bekerja dengan Laguerre, Hermite, dan Chebyshev, sekaligus memberikan prosedur koreksi cepat berbasis uji batas dan bobot.</p>

  <details>
  <summary><h3>A. Salah bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki kesalahan penggunaan fungsi bobot w(x) pada perhitungan koefisien ekspansi maupun uji ortogonalitas (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung &int; L<sub>m</sub>L<sub>n</sub> dx tanpa faktor e<sup>&minus;x</sup></li>
    <li>Memakai e<sup>&minus;x</sup> pada Hermite atau e<sup>&minus;x&sup2;</sup> pada Laguerre</li>
    <li>Melupakan penyebut &radic;(1 &minus; x<sup>2</sup>) pada Chebyshev</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir semua kegagalan pembuktian ortogonalitas berasal dari hilangnya atau tertukarnya fungsi bobot w(x) di dalam integran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pasangan (keluarga, w(x)) di baris paling atas lembar kerja sebelum mulai mengintegralkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat: &int;<sub>&minus;1</sub><sup>1</sup> T<sub>0</sub>(x)T<sub>2</sub>(x) dx = &int;<sub>&minus;1</sub><sup>1</sup> (2x<sup>2</sup> &minus; 1) dx = &minus;2/3 &ne; 0, tetapi setelah dibagi &radic;(1 &minus; x<sup>2</sup>) nilainya tepat 0. Latihan: bobot mana yang tepat untuk menghitung ortogonalitas H<sub>1</sub> dan H<sub>3</sub>? (Kunci: w(x) = e<sup>&minus;x&sup2;</sup> pada (&minus;&infin;, &infin;).)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan bobot ketiga keluarga utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung ke kolom bobot tabel Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap polinomial ortogonal selalu tegak lurus terhadap bobot konstan w(x) = 1 seperti Legendre.</p>
  </details>

  <details>
  <summary><h3>B. Tertukar selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi akibat penggunaan batas integrasi yang keliru pada Laguerre, Hermite, dan Chebyshev (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi Laguerre pada (&minus;&infin;, &infin;) yang divergen karena e<sup>&minus;x</sup> meledak di x &rarr; &minus;&infin;</li>
    <li>Integrasi Hermite hanya pada [0, &infin;) yang merusak paritas</li>
    <li>Integrasi Chebyshev pada [0, 1] alih-alih [&minus;1, 1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang ortogonalitas adalah pasangan tak terpisahkan dari fungsi bobot; mengubah satu batas saja menghancurkan sifat &delta;<sub>mn</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas atas dan batas bawah integral terhadap tabel Bab 12B sebelum melakukan evaluasi numerik atau substitusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Hermite, &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x&sup2;</sup> H<sub>0</sub>(x)H<sub>1</sub>(x) dx = &int;<sub>0</sub><sup>&infin;</sup> 2xe<sup>&minus;x&sup2;</sup> dx = 1 &ne; 0, berbeda dengan selang penuh (&minus;&infin;, &infin;) yang bernilai 0. Latihan: mengapa Laguerre tidak terdefinisi pada selang (&minus;&infin;, &infin;) dengan bobot e<sup>&minus;x</sup>? (Kunci: karena e<sup>&minus;x</sup> &rarr; +&infin; saat x &rarr; &minus;&infin; sehingga integral divergen.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup ketiga kasus kesalahan batas yang paling sering ditemui.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan pemeriksaan konvergensi Bab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong selang simetris (&minus;&infin;, &infin;) menjadi [0, &infin;) tanpa alasan paritas genap.</p>
  </details>

  <details>
  <summary><h3>C. Lupa menormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi kesalahan koefisien deret yang timbul akibat mengabaikan faktor norma kuadrat ||p<sub>n</sub>||<sup>2</sup> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Laguerre: ||L<sub>n</sub>||<sup>2</sup> = 1 sehingga tidak ada pembagi tambahan</li>
    <li>Pada Hermite: lupa membagi dengan 2<sup>n</sup> n! &radic;&pi;</li>
    <li>Pada Chebyshev: memakai pembagi &pi;/2 pada suku n = 0 yang seharusnya &pi;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan norma kuadrat menghasilkan deret yang berbeda sebesar faktor skala pada setiap suku sehingga uji balik gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan rumus c<sub>n</sub> = &lang;f, p<sub>n</sub>&rang;<sub>w</sub> / &lang;p<sub>n</sub>, p<sub>n</sub>&rang;<sub>w</sub> lengkap dengan penyebutnya di setiap awal soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada f(x) = 1 dalam deret Chebyshev, jika c<sub>0</sub> keliru dibagi &pi;/2 maka diperoleh c<sub>0</sub> = 2 sehingga deret menyatakan 1 = 2 (kontradiksi). Dengan pembagi benar &pi;, c<sub>0</sub> = 1. Latihan: berapa faktor koreksi bila koefisien Hermite c<sub>2</sub> lupa dibagi norma kuadratnya? (Kunci: dibagi 2<sup>2</sup> &middot; 2! &middot; &radic;&pi; = 8&radic;&pi; &approx; 14,17963.)</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk normalisasi standar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4A, 7A, dan 11A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus koefisien dari keluarga satu ke keluarga lain tanpa menyesuaikan pembaginya.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan protokol perbaikan empat langkah setiap kali menemui hasil ekspansi atau integral yang janggal (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek kesesuaian (keluarga, selang, bobot)</li>
    <li>Langkah 2: cek normalisasi polinomial di x = 0 atau x = 1</li>
    <li>Langkah 3: cek pembagi norma kuadrat; Langkah 4: uji balik numerik di dua titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji balik numerik dengan memasukkan x = 0 dan x = 1 ke jumlah parsial langsung mengungkap salah tanda atau salah faktor 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat langkah secara berurutan tanpa melompati langkah uji titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ekspansi x<sup>2</sup> dalam basis T<sub>k</sub> tertulis T<sub>0</sub> + (1/2)T<sub>2</sub>, uji di x = 0 memberi 1 &minus; 0,5 = 0,5 &ne; 0; perbaikan c<sub>0</sub> menjadi 1/2 langsung memberi 0,5 &minus; 0,5 = 0 dan di x = 1 memberi 0,5 + 0,5 = 1. Latihan: uji balik apakah x = (1/2)H<sub>1</sub>(x) tepat di x = 2. (Kunci: (1/2)(4) = 2, tepat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol berlaku untuk perhitungan manual maupun verifikasi jawaban latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa wajib sebelum masuk Bab 14–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengulang seluruh integral dari awal tanpa mendiagnosis langkah mana yang keliru.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan konversi antara Hermite fisikawan H<sub>n</sub>(x) dan Hermite probabilis He<sub>n</sub>(x) (DLMF, 2024, Bab 18.7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan tepat: H<sub>n</sub>(x) = 2<sup>n/2</sup> He<sub>n</sub>(x&radic;2)</li>
    <li>Perbedaan ODE: y&Prime; &minus; 2xy&prime; + 2ny = 0 vs y&Prime; &minus; xy&prime; + ny = 0</li>
    <li>Perbedaan He<sub>2</sub>(x) = x<sup>2</sup> &minus; 1 terhadap H<sub>2</sub>(x) = 4x<sup>2</sup> &minus; 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak pustaka statistika memakai He<sub>n</sub>(x) sedangkan pustaka fisika memakai H<sub>n</sub>(x); mencampur keduanya menimbulkan salah faktor pangkat dua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa koefisien y&prime; pada ODE soal dan koefisien x<sup>n</sup> pada polinomial yang digunakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2: He<sub>2</sub>(x&radic;2) = 2x<sup>2</sup> &minus; 1; dikalikan 2<sup>2/2</sup> = 2 menjadi 4x<sup>2</sup> &minus; 2 = H<sub>2</sub>(x). Latihan: ubah He<sub>3</sub>(x) = x<sup>3</sup> &minus; 3x menjadi H<sub>3</sub>(x). (Kunci: 2<sup>3/2</sup>[(x&radic;2)<sup>3</sup> &minus; 3x&radic;2] = 2&radic;2(2&radic;2 x<sup>3</sup> &minus; 3&radic;2 x) = 8x<sup>3</sup> &minus; 12x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konversi dua versi Hermite.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab potensi kebingungan rujukan silang dari Bab 5A dan 12A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan variabel x di dalam He<sub>n</sub> dengan &radic;2 saat mengonversi ke H<sub>n</sub>.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan konsistensi transformasi linier selang [a, b] ke [&minus;1, 1] beserta faktor Jacobiannya saat memakai Chebyshev (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan: t = [2x &minus; (a + b)] / (b &minus; a)</li>
    <li>Invers: x = [(b &minus; a)t + (a + b)] / 2</li>
    <li>Uji titik ujung: x = a memberi t = &minus;1 dan x = b memberi t = +1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kecil pada pemetaan linier [a, b] &rarr; [&minus;1, 1] menggeser seluruh domain hampiran dan menggagalkan sifat minimaks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji dua titik ujung (x = a dan x = b) serta titik tengah x = (a + b)/2 (harus memberi t = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk selang [0, 4]: t = (2x &minus; 4)/4 = (x &minus; 2)/2; uji x = 0 &rarr; &minus;1, x = 2 &rarr; 0, x = 4 &rarr; +1. Latihan: tuliskan pemetaan linier dari selang [1, 5] ke [&minus;1, 1]. (Kunci: t = (x &minus; 3)/2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas transformasi linier untuk selang terbatas [a, b].</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada hampiran fungsi domain umum di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah arah tanda sehingga x = a malah dipetakan ke t = +1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Laguerre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal terpandu lengkap dengan pembahasan untuk polinomial Laguerre, mulai dari evaluasi tingkat dua hingga ekspansi deret dan uji Parseval.</p>

  <details>
  <summary><h3>A. Soal tingkat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi L<sub>2</sub>(x) pada persamaan diferensial Laguerre dan menghitung nilainya di x = 2 dan x = 4 (DLMF, 2024, Bab 18.5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan xy&Prime; + (1 &minus; x)y&prime; + 2y = 0</li>
    <li>Turunan L<sub>2</sub>(x) = 1 &minus; 2x + x<sup>2</sup>/2</li>
    <li>Evaluasi titik uji dan akar eksak 2 &plusmn; &radic;2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memadukan verifikasi ODE dengan evaluasi aljabar langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y&prime; = &minus;2 + x dan y&Prime; = 1, lalu substitusikan ke ruas kiri ODE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x(1) + (1 &minus; x)(&minus;2 + x) + 2(1 &minus; 2x + x<sup>2</sup>/2) = x + (&minus;2 + 3x &minus; x<sup>2</sup>) + (2 &minus; 4x + x<sup>2</sup>) = 0. Latihan: hitung L<sub>2</sub>(4). (Kunci: 1 &minus; 8 + 8 = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada derajat n = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2A dan 3A.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menggabungkan suku linier x dan &minus;2x pada hasil kali (1 &minus; x)(&minus;2 + x).</p>
  </details>

  <details>
  <summary><h3>B. Soal perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan f(x) = 1 + 2x + x<sup>2</sup> menjadi kombinasi linier L<sub>0</sub>, L<sub>1</sub>, dan L<sub>2</sub> (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan hasil dasar: 1 = L<sub>0</sub>, x = L<sub>0</sub> &minus; L<sub>1</sub>, x<sup>2</sup> = 2L<sub>0</sub> &minus; 4L<sub>1</sub> + 2L<sub>2</sub></li>
    <li>Jumlahkan koefisien tiap L<sub>k</sub></li>
    <li>Verifikasi hasil di x = 0 dan x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguraikan polinomial memakai basis monomial yang telah dihitung menghemat waktu dibandingkan mengevaluasi ulang tiga integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi ketiga bentuk monomial lalu kumpulkan koefisien L<sub>0</sub>, L<sub>1</sub>, dan L<sub>2</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(x) = L<sub>0</sub> + 2(L<sub>0</sub> &minus; L<sub>1</sub>) + (2L<sub>0</sub> &minus; 4L<sub>1</sub> + 2L<sub>2</sub>) = 5L<sub>0</sub> &minus; 6L<sub>1</sub> + 2L<sub>2</sub>. Uji di x = 0: 5 &minus; 6 + 2 = 1 = f(0). Latihan: uji hasil tersebut di x = 1. (Kunci: 5(1) &minus; 6(0) + 2(&minus;0,5) = 5 &minus; 1 = 4 = 1 + 2 + 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi berhenti tepat di n = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil Bab 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif di depan L<sub>1</sub> saat mengganti x = L<sub>0</sub> &minus; L<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> (x<sup>2</sup> &minus; 1) L<sub>2</sub>(x) dx dengan cepat memakai sifat ortogonalitas (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah (x<sup>2</sup> &minus; 1) ke basis L<sub>0</sub>, L<sub>1</sub>, L<sub>2</sub></li>
    <li>Koefisien L<sub>2</sub> langsung menjadi nilai integral</li>
    <li>Tanpa menghitung integral faktorial satu per satu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ||L<sub>2</sub>||<sup>2</sup> = 1 dan &lang;L<sub>0</sub>, L<sub>2</sub>&rang; = &lang;L<sub>1</sub>, L<sub>2</sub>&rang; = 0, integral tersebut tepat sama dengan koefisien c<sub>2</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan x<sup>2</sup> &minus; 1 = L<sub>0</sub> &minus; 4L<sub>1</sub> + 2L<sub>2</sub> lalu terapkan ortogonalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil langsung = 2 &middot; ||L<sub>2</sub>||<sup>2</sup> = 2 &middot; 1 = 2. Cek manual: 2! &minus; 2(3!) + (1/2)(4!) &minus; (0! &minus; 2(1!) + (1/2)(2!)) = (2 &minus; 12 + 12) &minus; (1 &minus; 2 + 1) = 2 &minus; 0 = 2. Latihan: berapakah nilai &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup> (3x &minus; 5) L<sub>2</sub>(x) dx? (Kunci: 0 karena derajat (3x &minus; 5) lebih kecil dari 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menguji efisiensi sifat ortogonalitas dibanding integrasi mentah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4A dan 4C.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengintegralkan suku-suku berderajat rendah yang pasti ortogonal terhadap L<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi identitas Parseval pada ekspansi Subbab B dan mengevaluasi galat bila deret dipotong pada suku L<sub>1</sub> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi total: c<sub>0</sub><sup>2</sup> + c<sub>1</sub><sup>2</sup> + c<sub>2</sub><sup>2</sup> = 25 + 36 + 4 = 65</li>
    <li>Integral langsung &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;x</sup>(1 + 2x + x<sup>2</sup>)<sup>2</sup> dx</li>
    <li>Sisa galat kuadrat berbobot saat dipotong pada n = 1 adalah c<sub>2</sub><sup>2</sup> = 4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji Parseval mengonfirmasi kebenaran seluruh koefisien sekaligus dalam satu angka skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan (1 + 2x + x<sup>2</sup>)<sup>2</sup> = 1 + 4x + 6x<sup>2</sup> + 4x<sup>3</sup> + x<sup>4</sup> lalu kalikan koefisien x<sup>k</sup> dengan k!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1(0!) + 4(1!) + 6(2!) + 4(3!) + 1(4!) = 1 + 4 + 12 + 24 + 24 = 65 (tepat sama dengan 25 + 36 + 4). Latihan: berapakah galat kuadrat berbobot bila deret dipotong pada n = 0 saja? (Kunci: c<sub>1</sub><sup>2</sup> + c<sub>2</sub><sup>2</sup> = 36 + 4 = 40.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis galat umum Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan |c<sub>k</sub>| alih-alih c<sub>k</sub><sup>2</sup> pada rumus Parseval.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek ortogonalitas Laguerre untuk fungsi f(x) = e<sup>&minus;x</sup> menggunakan koefisien c<sub>n</sub> = 1/2<sup>n+1</sup> (DLMF, 2024, Bab 18.12).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku awal: c<sub>0</sub> = 1/2, c<sub>1</sub> = 1/4, c<sub>2</sub> = 1/8</li>
    <li>Energi total eksak: &int;<sub>0</sub><sup>&infin;</sup> e<sup>&minus;3x</sup> dx = 1/3</li>
    <li>Proporsi energi pada dua suku awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi yang meluruh secepat bobotnya, hanya sedikit suku awal sudah menangkap hampir seluruh energi berbobot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan c<sub>0</sub><sup>2</sup> + c<sub>1</sub><sup>2</sup> terhadap energi total 1/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>c<sub>0</sub><sup>2</sup> + c<sub>1</sub><sup>2</sup> = 1/4 + 1/16 = 5/16 = 0,3125 dibanding energi total 1/3 &approx; 0,33333 (sudah mencapai 93,75%). Latihan: tambahkan c<sub>2</sub><sup>2</sup> = 1/64 dan hitung proporsi energi barunya. (Kunci: 21/64 = 0,32813, atau 98,44%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi kasus eksponensial dari Bab 4E.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan laju konvergensi cepat untuk fungsi meluruh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis integral energi sebagai &int; e<sup>&minus;2x</sup> dx (melupakan bobot e<sup>&minus;x</sup> yang membuat eksponen menjadi &minus;3x).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Hermite</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterampilan aljabar dan integral pada polinomial Hermite fisikawan, termasuk perhitungan nilai harap posisi kuadrat untuk kajian kuantum.</p>

  <details>
  <summary><h3>A. Soal tingkat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi H<sub>2</sub>(x) pada ODE Hermite serta menghitung turunan pertama dan keduanya lewat identitas rekursi (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ODE: y&Prime; &minus; 2xy&prime; + 4y = 0</li>
    <li>Identitas H<sub>2</sub>&prime; = 4H<sub>1</sub> dan H<sub>2</sub>&Prime; = 8H<sub>0</sub></li>
    <li>Evaluasi di x = &minus;1 dan x = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan identitas rekursi membuat perhitungan turunan orde berapa pun berlangsung instan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung nilai H<sub>2</sub>&prime; = 8x dan H<sub>2</sub>&Prime; = 8 ke ODE lalu cek dengan nilai titik uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = 2: H<sub>2</sub>(2) = 14, H<sub>2</sub>&prime;(2) = 4(4) = 16, H<sub>2</sub>&Prime;(2) = 8(1) = 8. Cek ODE: 8 &minus; 2(2)(16) + 4(14) = 8 &minus; 64 + 56 = 0. Latihan: hitung nilai H<sub>2</sub>(&minus;2). (Kunci: 14 karena H<sub>2</sub> fungsi genap.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada derajat n = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 5A, 6A, dan 8A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif pada &minus;2xy&prime; saat menguji ODE.</p>
  </details>

  <details>
  <summary><h3>B. Soal perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan f(x) = 4x<sup>3</sup> + 2x<sup>2</sup> &minus; x ke dalam basis Hermite H<sub>0</sub>, H<sub>1</sub>, H<sub>2</sub>, dan H<sub>3</sub> (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan x<sup>3</sup> = (1/8)H<sub>3</sub> + (3/4)H<sub>1</sub>, x<sup>2</sup> = (1/4)H<sub>2</sub> + (1/2)H<sub>0</sub>, x = (1/2)H<sub>1</sub></li>
    <li>Gabungkan suku-suku sejenis H<sub>k</sub></li>
    <li>Uji balik di x = 0 dan x = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah masing-masing pangkat ke basis Hermite mempermudah pengolahan fungsi berparitas campuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan setiap monomial lalu sederhanakan koefisien H<sub>1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(x) = (1/2)H<sub>3</sub> + 3H<sub>1</sub> + (1/2)H<sub>2</sub> + H<sub>0</sub> &minus; (1/2)H<sub>1</sub> = H<sub>0</sub> + (5/2)H<sub>1</sub> + (1/2)H<sub>2</sub> + (1/2)H<sub>3</sub>. Uji di x = 0: 1 + 0 + (1/2)(&minus;2) + 0 = 0 = f(0). Latihan: uji hasil di x = 1. (Kunci: 1 + 5 + 1 &minus; 2 = 5 = 4 + 2 &minus; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berhenti tepat di derajat 3.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung ekspansi Bab 7C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggabungkan suku 3H<sub>1</sub> dari 4x<sup>3</sup> dan &minus;(1/2)H<sub>1</sub> dari &minus;x.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral &int;<sub>&minus;&infin;</sub><sup>&infin;</sup> x<sup>2</sup> e<sup>&minus;x&sup2;</sup> [H<sub>n</sub>(x)]<sup>2</sup> dx untuk menentukan posisi kuadrat rata-rata kuantum (DLMF, 2024, Bab 18.9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan xH<sub>n</sub> = (1/2)H<sub>n+1</sub> + nH<sub>n&minus;1</sub></li>
    <li>Kuadratkan dan gunakan ortogonalitas antara H<sub>n+1</sub> dan H<sub>n&minus;1</sub></li>
    <li>Sederhanakan menjadi (n + 1/2) ||H<sub>n</sub>||<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan identitas xH<sub>n</sub> menjadikan integral x<sup>2</sup>[H<sub>n</sub>]<sup>2</sup> sebagai jumlah dua norma kuadrat sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis &lang;xH<sub>n</sub>, xH<sub>n</sub>&rang;<sub>w</sub> = (1/4)||H<sub>n+1</sub>||<sup>2</sup> + n<sup>2</sup>||H<sub>n&minus;1</sub>||<sup>2</sup> lalu bagi dengan ||H<sub>n</sub>||<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio terhadap ||H<sub>n</sub>||<sup>2</sup> adalah (1/4)(2(n + 1)) + n<sup>2</sup>/(2n) = (n + 1)/2 + n/2 = n + 1/2. Latihan: berapa nilai rasio &lang;x<sup>2</sup>&rang; untuk keadaan dasar n = 0 dan keadaan n = 1? (Kunci: untuk n = 0 adalah 0,5; untuk n = 1 adalah 1,5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil tak berdimensi ini menjadi inti perhitungan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 8C ke pangkat x<sup>2</sup>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisakan suku silang H<sub>n+1</sub>H<sub>n&minus;1</sub> padahal keduanya ortogonal (beda indeks 2).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji konsistensi rasio &lang;x<sup>2</sup>&rang; = n + 1/2 untuk n = 0 dan n = 1 menggunakan integral momen Gauss secara langsung (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n = 0: &int; x<sup>2</sup>e<sup>&minus;x&sup2;</sup> dx / &int; e<sup>&minus;x&sup2;</sup> dx = (1/2)&radic;&pi; / &radic;&pi; = 1/2</li>
    <li>Untuk n = 1: &int; 4x<sup>4</sup>e<sup>&minus;x&sup2;</sup> dx / &int; 4x<sup>2</sup>e<sup>&minus;x&sup2;</sup> dx = (3/4)/(1/2) = 3/2</li>
    <li>Kesesuaian penuh dengan rumus n + 1/2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang manual pada dua tingkat terbawah memastikan seluruh koefisien operator tangga sudah benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi momen Gauss lebih tinggi dengan momen normalisasi yang bersesuaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 1, faktor 4 saling coret menyisakan (3/4)/(1/2) = 1,5, tepat cocok dengan 1 + 1/2. Latihan: hitung rasio untuk n = 2 menggunakan rumus n + 1/2. (Kunci: 2,5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada n = 0 dan n = 1 untuk verifikasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7B dan menyiapkan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar pembilang dan penyebut sehingga memperoleh 1/1,5 = 2/3.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tabel norma kuadrat dan rasio nilai harap &lang;x<sup>2</sup>&rang; untuk tingkat n = 0, 1, 2, dan 3 (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>||H<sub>n</sub>||<sup>2</sup>: &radic;&pi;; 2&radic;&pi;; 8&radic;&pi;; 48&radic;&pi;</li>
    <li>Faktor normalisasi N<sub>n</sub> = (2<sup>n</sup> n! &radic;&pi;)<sup>&minus;1/2</sup></li>
    <li>Nilai harap &lang;x<sup>2</sup>&rang;<sub>n</sub>: 0,5; 1,5; 2,5; 3,5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyiapkan N<sub>n</sub> sejak awal langsung mempercepat seluruh perhitungan densitas peluang |&psi;<sub>n</sub>(x)|<sup>2</sup> di kajian kasus Bab 18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pula bahwa &lang;x&rang;<sub>n</sub> = 0 untuk setiap n akibat simetri paritas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 0, N<sub>0</sub><sup>2</sup> = 1/&radic;&pi; &approx; 0,56419; untuk n = 1, N<sub>1</sub><sup>2</sup> = 1/(2&radic;&pi;) &approx; 0,28209. Latihan: berapa nilai N<sub>2</sub><sup>2</sup> secara numerik? (Kunci: 1/(8&radic;&pi;) = 1/14,17963 &approx; 0,07052.)</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai numerik dibulatkan 5 angka di belakang koma.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tabel referensi langsung bagi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat saat berpindah dari N<sub>n</sub><sup>2</sup> ke N<sub>n</sub>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita hampiran dengan Chebyshev</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan ekspansi dan penghematan deret Chebyshev untuk menghampiri fungsi eksponensial e<sup>x</sup> pada selang [&minus;1, 1] dengan galat maksimum minimal.</p>

  <details>
  <summary><h3>A. Membaca fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan target hampiran f(x) = e<sup>x</sup> pada [&minus;1, 1] dengan anggaran derajat polinomial paling tinggi n = 2 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target fungsi: f(x) = e<sup>x</sup> pada [&minus;1, 1]</li>
    <li>Pembanding awal: deret Maclaurin orde 2, P<sub>2</sub>(x) = 1 + x + x<sup>2</sup>/2</li>
    <li>Evaluasi galat tepi Maclaurin di x = 1 dan x = &minus;1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum membangun hampiran Chebyshev, ukur dulu seberapa besar galat metode standar (Maclaurin) di kedua ujung selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |e<sup>x</sup> &minus; P<sub>2</sub>(x)| pada x = 1 dan x = &minus;1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 1: e<sup>1</sup> &approx; 2,71828 dan P<sub>2</sub>(1) = 2,5, sehingga galat +0,21828. Di x = &minus;1: e<sup>&minus;1</sup> &approx; 0,36788 dan P<sub>2</sub>(&minus;1) = 0,5, sehingga galat &minus;0,13212. Latihan: mengapa galat Maclaurin jauh lebih kecil di sekitar x = 0? (Kunci: karena seluruh turunannya dicocokkan tepat di x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan nilai e = 2,71828 sebagai rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi tolok ukur perbaikan untuk dibandingkan di Subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan galat Maclaurin di x = &minus;1 sama besar dengan di x = 1.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hampiran Chebyshev derajat 2 untuk e<sup>x</sup> melalui penghematan deret dari Maclaurin orde 3 (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Maclaurin orde 3: 1 + x + (1/2)x<sup>2</sup> + (1/6)x<sup>3</sup></li>
    <li>Ganti x<sup>3</sup> dengan (3/4)x + (1/4)T<sub>3</sub>(x) lalu buang (1/24)T<sub>3</sub>(x)</li>
    <li>Hasil hampiran hemat derajat: Q<sub>2</sub>(x) = 1 + (9/8)x + (1/2)x<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan deret membuang satu suku T<sub>3</sub> beramplitudo kecil sehingga langsung menurunkan derajat dari 3 ke 2 tanpa mengorbankan ketelitian secara berarti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah (1/6)x<sup>3</sup> = (1/6)[(3/4)x + (1/4)T<sub>3</sub>] = (1/8)x + (1/24)T<sub>3</sub>, lalu gabungkan (1/8)x ke x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh Q<sub>2</sub>(x) = 1 + 1,125x + 0,5x<sup>2</sup>. Bandingkan dengan hampiran deret Fourier-Chebyshev penuh c<sub>0</sub>T<sub>0</sub> + c<sub>1</sub>T<sub>1</sub> + c<sub>2</sub>T<sub>2</sub> yang koefisiennya c<sub>0</sub> = 1,266066, c<sub>1</sub> = 1,130318, c<sub>2</sub> = 0,271495, c<sub>3</sub> = 0,044337. Latihan: ubah c<sub>0</sub>T<sub>0</sub> + c<sub>1</sub>T<sub>1</sub> + c<sub>2</sub>T<sub>2</sub> ke bentuk polinomial pangkat x. (Kunci: (1,266066 &minus; 0,271495) + 1,130318x + 0,542990x<sup>2</sup> = 0,994571 + 1,130318x + 0,542990x<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dua jalur (ekonomi deret dan Fourier-Chebyshev) disajikan berdampingan agar saling memvalidasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung Bab 10C dan 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin c<sub>2</sub> sebagai koefisien x<sup>2</sup> tanpa mengalikannya dengan angka 2 dari T<sub>2</sub>(x) = 2x<sup>2</sup> &minus; 1.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai hampiran Q<sub>2</sub>(x) dan deret Fourier-Chebyshev C<sub>2</sub>(x) pada x = &minus;1, 0, dan 1 (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi Q<sub>2</sub>(x) = 1 + 1,125x + 0,5x<sup>2</sup> di x = &minus;1, 0, 1</li>
    <li>Evaluasi C<sub>2</sub>(x) = 0,99457 + 1,13032x + 0,54299x<sup>2</sup> di x = &minus;1, 0, 1</li>
    <li>Perhitungan selisih terhadap e<sup>x</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung kedua tepi dan titik pusat langsung memperlihatkan bagaimana galat Chebyshev tersebar merata dibanding Maclaurin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi x = &minus;1, 0, 1 secara berurutan lalu kurangkan dari nilai eksak e<sup>x</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk C<sub>2</sub>(x): di x = &minus;1 memberi 0,40724 (galat &minus;0,03936); di x = 0 memberi 0,99457 (galat +0,00543); di x = 1 memberi 2,66788 (galat +0,05040). Latihan: hitung Q<sub>2</sub>(1) dan galatnya terhadap e = 2,71828. (Kunci: Q<sub>2</sub>(1) = 1 + 1,125 + 0,5 = 2,625; galat = 2,71828 &minus; 2,625 = +0,09328.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembulatan 5 angka desimal digunakan untuk konsistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung terhadap Bab 16A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hampiran Chebyshev harus tepat bernilai 1 di x = 0 seperti Maclaurin.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan galat maksimum ketiga metode derajat 2 pada [&minus;1, 1]: Maclaurin, ekonomi deret Q<sub>2</sub>, dan proyeksi Fourier-Chebyshev C<sub>2</sub> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat maksimum Maclaurin P<sub>2</sub>: 0,21828 (di x = 1)</li>
    <li>Galat maksimum ekonomi deret Q<sub>2</sub>: sekitar 0,093 (lebih dari separuh lebih kecil)</li>
    <li>Galat maksimum proyeksi C<sub>2</sub>: sekitar 0,050 (lebih dari 4 kali lebih kecil dari Maclaurin)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa menambah satu pun suku polinomial, mengganti basis dari Taylor ke Chebyshev memangkas galat terburuk menjadi hampir seperempatnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga nilai galat maksimum serta perhatikan apakah tanda galat bergantian di sepanjang selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada C<sub>2</sub>, tanda galat berubah dari negatif (x = &minus;1) ke positif (x = 0) lalu kembali ke batas atas &approx; 0,05 di x = 1, mendekati ciri equioscillation. Latihan: mengapa C<sub>2</sub> lebih akurat daripada Q<sub>2</sub> untuk derajat 2 yang sama? (Kunci: karena Q<sub>2</sub> hanya memotong suku orde 3, sedangkan C<sub>2</sub> juga mengoptimalkan kontribusi suku-suku lebih tinggi seperti x<sup>4</sup>, x<sup>5</sup> terhadap [&minus;1, 1].)</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh perbandingan dilakukan pada derajat sama n = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan nilai praktis sifat minimaks Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai mutu hampiran hanya dari galat di titik x = 0.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi anggaran hampiran e<sup>x</sup> dari [&minus;1, 1] menjadi selang [0, 2] dengan transformasi linier (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan u = x &minus; 1 sehingga x = u + 1 (u &isin; [&minus;1, 1])</li>
    <li>Faktorisasi e<sup>x</sup> = e<sup>u+1</sup> = e &middot; e<sup>u</sup></li>
    <li>Gunakan kembali C<sub>2</sub>(u) dari Subbab B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat eksponensial memungkinkan hampiran e<sup>x</sup> pada sembarang selang [a, a + 2] langsung diturunkan dengan menggeser variabel dan mengalikan e<sup>a+1</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti u = x &minus; 1 di C<sub>2</sub>(u) lalu kalikan dengan konstanta e &approx; 2,71828.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di x = 2 (u = 1): e &middot; C<sub>2</sub>(1) = 2,71828(2,66788) = 7,25205 dibanding e<sup>2</sup> = 7,38906 (galat relatif 1,85%). Latihan: tentukan nilai hampiran di x = 1 (u = 0) menggunakan cara yang sama. (Kunci: 2,71828(0,99457) = 2,70352 dibanding e = 2,71828.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pergeseran selang selebar 2 satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pemetaan Bab 13F pada fungsi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor e di luar saat menggeser x menjadi u + 1.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas atas galat ekor Chebyshev &sum;<sub>n=3</sub><sup>&infin;</sup> |c<sub>n</sub>| terhadap galat aktual C<sub>2</sub>(x) pada e<sup>x</sup> (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien ekor pertama c<sub>3</sub> = 0,044337</li>
    <li>Suku berikutnya c<sub>4</sub> &approx; 0,005474 dan c<sub>5</sub> &approx; 0,000543</li>
    <li>Jumlah ekor &approx; 0,05040</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh koefisien Chebyshev e<sup>x</sup> bernilai positif dan T<sub>n</sub>(1) = 1, jumlah ekor tepat sama dengan galat di ujung kanan x = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan tiga suku ekor pertama untuk memperkirakan galat maksimum tanpa menghitung kurva selisih penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>0,044337 + 0,005474 + 0,000543 = 0,050354, sangat dekat dengan galat aktual di x = 1 sebesar 0,05040. Latihan: berapa orde hampiran yang cukup agar galat maksimum e<sup>x</sup> di [&minus;1, 1] kurang dari 0,006? (Kunci: derajat n = 3 karena sisa ekor mulai c<sub>4</sub> hanya sekitar 0,00606, atau derajat n = 4 untuk aman di bawah 0,0006.)</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran ekor berlaku praktis bila koefisien meluruh cepat (konvergensi geometrik atau super-geometrik).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode taksir galat umum Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat ekor selalu sama dengan |c<sub>N+1</sub>| saja padahal suku berikutnya juga ikut menyumbang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir galat hampiran ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan ukuran galat rata-rata berbobot (L<sup>2</sup><sub>w</sub>) terhadap galat maksimum (L<sup>&infin;</sup>) serta cara menaksir derajat pemotongan yang efisien.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat kuadrat rata-rata berbobot dari identitas Parseval untuk hampiran dua suku pada fungsi halus dan fungsi berujung lancip (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus galat kuadrat: E<sub>N</sub><sup>2</sup> = &sum;<sub>n=N+1</sub><sup>&infin;</sup> c<sub>n</sub><sup>2</sup> ||p<sub>n</sub>||<sup>2</sup></li>
    <li>Kasus halus: e<sup>x</sup> dalam Chebyshev (peluruhan sangat cepat)</li>
    <li>Kasus tidak halus: |x| dalam Chebyshev (c<sub>2k</sub> meluruh seorde 1/(4k<sup>2</sup> &minus; 1))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kehalusan fungsi menentukan laju peluruhan koefisien deret ortogonal: fungsi analitik meluruh eksponensial, sedangkan fungsi bersudut tajam meluruh aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai |c<sub>4</sub>|/|c<sub>2</sub>| antara fungsi e<sup>x</sup> dan |x|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada e<sup>x</sup>, |c<sub>4</sub>|/|c<sub>2</sub>| = 0,00547/0,27150 &approx; 0,020 (turun 50 kali lipat!). Pada |x|, |c<sub>2</sub>| = 4/(3&pi;) &approx; 0,42441 dan |c<sub>4</sub>| = 4/(15&pi;) &approx; 0,08488, rasionya 0,20 (hanya turun 5 kali lipat). Latihan: taksir berapa kecil galat bila n dinaikkan pada fungsi mulus dibanding |x|. (Kunci: tiap kenaikan 2 derajat memangkas galat e<sup>x</sup> puluhan hingga ratusan kali lipat, jauh lebih cepat daripada |x|.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan laju konvergensi kualitatif-kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11C, 11D, dan 16F.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan fungsi tak terdiferensialkan seperti |x| mencapai ketelitian mesin hanya dengan 3 atau 4 suku polinomial.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kewajaran batas atas galat maksimum dari suku pertama yang dibuang pada deret bergantian atau meluruh cepat (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis: bila |c<sub>N+2</sub>| jauh lebih kecil dari |c<sub>N+1</sub>|, galat maksimum &approx; |c<sub>N+1</sub>| &middot; maks|p<sub>N+1</sub>|</li>
    <li>Untuk Chebyshev: maks|T<sub>n</sub>| = 1</li>
    <li>Bandingkan batas taksiran dengan galat aktual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku pertama yang dibuang berfungsi sebagai indikator order-of-magnitude yang sangat cepat saat menentukan derajat pemotongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah rasio |c<sub>N+2</sub>/c<sub>N+1</sub>| kurang dari 0,2 sebelum mempercayai taksiran satu suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada e<sup>x</sup> dengan N = 2: rasio c<sub>4</sub>/c<sub>3</sub> = 0,00547/0,04434 = 0,123 (&lt; 0,2), sehingga taksiran satu suku c<sub>3</sub> = 0,0443 cukup dekat dengan galat aktual 0,0504. Latihan: apakah taksiran satu suku akurat untuk f(x) = |x| bila N = 2? (Kunci: kurang ketat karena c<sub>4</sub>/c<sub>2</sub> = 0,20 dan masih ada banyak suku ekor 1/(4k<sup>2</sup> &minus; 1) yang ikut menjumlah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada deret yang meluruh sangat lambat tanpa evaluasi ekor.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan aturan pemilihan N di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan ini pada Laguerre dan Hermite di selang tak hingga tanpa membatasi domain evaluasi x.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan fundamental antara galat L<sup>2</sup><sub>w</sub> (Parseval) dan galat L<sup>&infin;</sup> (maksimum titik) (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat L<sup>2</sup><sub>w</sub> kecil berarti rata-rata berbobot kecil di seluruh selang</li>
    <li>Galat L<sup>&infin;</sup> kecil menjamin setiap titik x memiliki galat di bawah ambang</li>
    <li>Konsekuensi praktis bagi fungsi diskontinu atau melonjak tajam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah deret dapat memiliki galat L<sup>2</sup><sub>w</sub> yang terus menuju nol tetapi tetap menyisakan lonjakan lokal di sekitar titik lompatan (fenomena Gibbs).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan jenis norma galat saat melaporkan ketelitian suatu hampiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk |x| di x = 0, hampiran dua suku Chebyshev C<sub>0</sub> = 2/&pi; + (4/(3&pi;))T<sub>2</sub>(x) memiliki nilai 2/&pi; &minus; 4/(3&pi;) = 2/(3&pi;) &approx; 0,21221 (galat titik 0,212), meski galat energi kuadratnya sudah sangat kecil. Latihan: jenis galat mana yang lebih tepat bila Anda wajib menjamin ketelitian sensor tidak pernah meleset lebih dari 1% di titik mana pun? (Kunci: galat maksimum L<sup>&infin;</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan perbandingan konseptual antarukuran galat.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan analisis tepi pada buku fungsi Bessel sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap galat L<sup>2</sup> yang kecil otomatis menjamin tidak ada lonjakan galat lokal.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar ringkasan kriteria memilih derajat pemotongan N pada tiga skenario umum (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: hampiran fungsi analitik di [a, b] memakai Chebyshev</li>
    <li>Skenario 2: proyeksi energi berbobot memakai Parseval Laguerre/Hermite</li>
    <li>Skenario 3: pencocokan momen awal terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mendokumentasikan kriteria penghentian (stopping rule) membuat hasil hampiran dapat diaudit ulang oleh pihak lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tiga angka sekaligus: derajat N, batas atas galat, dan titik uji verifikasi terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada hampiran e<sup>x</sup> derajat 2 di [&minus;1, 1]: N = 2, batas galat ekor &approx; 0,0504, titik terburuk x = 1 dengan nilai 2,66788 dibanding eksak 2,71828. Latihan: sebutkan satu angka tambahan yang wajib dicatat bila hampiran dilakukan di selang [0, 2]. (Kunci: rumus transformasi variabel u = x &minus; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai format catatan teknis ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman laporan akhir kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan hampiran cukup akurat tanpa menyebutkan derajat N maupun batas galatnya.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi pengaruh besarnya bobot terhadap makna galat kecil pada selang tak hingga Laguerre dan Hermite (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Laguerre, e<sup>&minus;x</sup> bernilai 0,000045 di x = 10</li>
    <li>Pada Hermite, e<sup>&minus;x&sup2;</sup> bernilai 0,000000015 di x = 4,2</li>
    <li>Galat titik besar di ekor jauh tetap terlihat kecil dalam L<sup>2</sup><sub>w</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot eksponensial yang meluruh sangat cepat hampir mengabaikan galat titik pada x besar, sehingga hampiran Laguerre atau Hermite sebaiknya dievaluasi hanya pada daerah inti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai w(x) di titik terjauh tempat hampiran akan dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Hermite di x = 3, bobot e<sup>&minus;9</sup> &approx; 0,000123; galat absolut 1 di x = 3 hanya menyumbang 0,000123 ke integran kuadrat berbobot. Latihan: pada x = 0 sampai x = berapa bobot Laguerre e<sup>&minus;x</sup> masih di atas 0,01? (Kunci: x &le; ln(100) &approx; 4,605.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis bersifat praktis untuk interpretasi pemodelan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar ke analisis densitas kuantum terpusat pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hampiran polinomial Hermite berderajat rendah pada |x| sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus hampiran getaran kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan polinomial Hermite, normalisasi berbobot, dan nilai harap kuantum dalam satu kajian kasus lengkap osilator harmonik kuantum satu dimensi.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan persamaan Schrödinger tak berdimensi untuk osilator harmonik kuantum dan memetakan tingkat energi E<sub>n</sub> = (n + 1/2)&hbar;&omega; (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tak berdimensi &xi; = &radic;(m&omega;/&hbar;) x</li>
    <li>Persamaan eigen: &psi;&Prime;(&xi;) + (2n + 1 &minus; &xi;<sup>2</sup>)&psi;(&xi;) = 0</li>
    <li>Solusi ternormalisasi: &psi;<sub>n</sub>(&xi;) = (2<sup>n</sup> n! &radic;&pi;)<sup>&minus;1/2</sup> H<sub>n</sub>(&xi;) e<sup>&minus;&xi;&sup2;/2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyerap parameter fisik m, &omega;, dan &hbar; ke satu variabel panjang tak berdimensi &xi; membuat seluruh perhitungan matematis identik dengan Bab 5 sampai Bab 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi bilangan kuantum n = 0 (keadaan dasar) dan n = 1 (keadaan tereksitasi pertama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 0: E<sub>0</sub> = (1/2)&hbar;&omega; (energi titik nol) dan &psi;<sub>0</sub>(&xi;) = &pi;<sup>&minus;1/4</sup> e<sup>&minus;&xi;&sup2;/2</sup>. Untuk n = 1: E<sub>1</sub> = (3/2)&hbar;&omega; dan &psi;<sub>1</sub>(&xi;) = (2&radic;&pi;)<sup>&minus;1/2</sup> (2&xi;) e<sup>&minus;&xi;&sup2;/2</sup>. Latihan: mengapa n tidak boleh bernilai negatif dalam osilator harmonik? (Kunci: karena solusi hanya berupa polinomial ternormalisasi untuk n = 0, 1, 2, &hellip;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua tingkat energi terendah (n = 0 dan n = 1) serta satu perbandingan dengan n = 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak integrasi Bab 5, 6, 7, 8, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan faktor 1/2 energi titik nol pada E<sub>0</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rapat peluang posisi |&psi;<sub>0</sub>(&xi;)|<sup>2</sup> dan |&psi;<sub>1</sub>(&xi;)|<sup>2</sup> pada titik pusat &xi; = 0 serta &xi; = 1 (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>|&psi;<sub>0</sub>(0)|<sup>2</sup> = 1/&radic;&pi; &approx; 0,56419</li>
    <li>|&psi;<sub>1</sub>(0)|<sup>2</sup> = 0 (titik simpul di pusat)</li>
    <li>|&psi;<sub>1</sub>(1)|<sup>2</sup> = [4(1)<sup>2</sup>/(2&radic;&pi;)] e<sup>&minus;1</sup> = 2e<sup>&minus;1</sup>/&radic;&pi; &approx; 0,41511</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan utama fisika kuantum dan klasik terlihat jelas: keadaan dasar memuncak di pusat &xi; = 0, sedangkan keadaan n = 1 nol di pusat dan memuncak di &xi; = &plusmn;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &xi; = 0 dan &xi; = 1 ke rumus kuadrat fungsi gelombang ternormalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &psi;<sub>1</sub>(&xi;), turunan |&psi;<sub>1</sub>|<sup>2</sup> terhadap &xi; bernilai nol tepat pada &xi; = &plusmn;1 (maksimum peluang) dengan nilai 0,41511. Latihan: berapa nilai |&psi;<sub>0</sub>(1)|<sup>2</sup>? (Kunci: e<sup>&minus;1</sup>/&radic;&pi; = 0,36788/1,77245 &approx; 0,20755.)</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh nilai numerik dihitung dalam koordinat tak berdimensi &xi;.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan konstanta normalisasi N<sub>n</sub> dari tabel Bab 15E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan faktor 2 pada H<sub>1</sub>(&xi;) = 2&xi; saat menghitung |&psi;<sub>1</sub>|<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan simpangan kuadrat rata-rata &lang;&xi;<sup>2</sup>&rang; = n + 1/2 dan lokasi batas klasik (classical turning point) &xi;<sub>c</sub> = &radic;(2n + 1) (Kreyszig, 2011, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas klasik diperoleh saat energi potensial (1/2)&xi;<sup>2</sup> menyamai energi total (n + 1/2)</li>
    <li>Untuk n = 0: &xi;<sub>c</sub> = 1 dan &radic;&lang;&xi;<sup>2</sup>&rang; = 0,707</li>
    <li>Untuk n = 1: &xi;<sub>c</sub> = &radic;3 &approx; 1,732 dan &radic;&lang;&xi;<sup>2</sup>&rang; = 1,225</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun peluang terbesar menurun cepat di luar batas klasik, ekor Gauss e<sup>&minus;&xi;&sup2;</sup> tetap memberi peluang tak nol (efek terowongan kuantum) di daerah terlarang klasik |&xi;| lebih dari &xi;<sub>c</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan &xi;<sub>rms</sub> = &radic;(n + 1/2) terhadap batas klasik &xi;<sub>c</sub> = &radic;(2n + 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada semua tingkat n, &xi;<sub>rms</sub> = &xi;<sub>c</sub>/&radic;2 (tepat sama dengan simpangan akar kuadrat rata-rata osilator klasik). Latihan: tentukan batas klasik &xi;<sub>c</sub> untuk tingkat energi n = 2. (Kunci: &radic;(2&middot;2 + 1) = &radic;5 &approx; 2,23607.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada hubungan geometri batas klasik dan lebar distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil Bab 15C secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas klasik dengan n + 1/2 alih-alih &radic;(2n + 1).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai model, normalisasi, nilai rapat peluang, dan tafsir batas klasik ke dalam satu laporan ringkas terverifikasi (Boyce et al., 2017, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan tingkat n = 0 dan n = 1</li>
    <li>Angka kunci: |&psi;<sub>0</sub>(0)|<sup>2</sup> = 0,56419; |&psi;<sub>1</sub>(1)|<sup>2</sup> = 0,41511</li>
    <li>Interpretasi efek simpul pusat dan terowongan di luar |&xi;| &gt; &xi;<sub>c</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil pemodelan fisika kuantum selalu menggabungkan angka normalisasi yang eksak dengan tafsir fisis yang dapat dibaca langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan seluruh angka bersama asumsi satuan tak berdimensi &xi;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator harmonik kuantum, keadaan dasar n = 0 terpusat di &xi; = 0 (rapat peluang 0,564) dengan &xi;<sub>rms</sub> = 0,707, sedangkan keadaan n = 1 memiliki simpul di pusat dan dua puncak simetris di &xi; = &plusmn;1 (rapat peluang 0,415) dengan &xi;<sub>rms</sub> = 1,225. Latihan: berapa banyak titik simpul dalam yang dimiliki tingkat n = 2? (Kunci: 2 titik simpul, tepat di akar H<sub>2</sub> yakni &xi; = &plusmn;1/&radic;2 &approx; &plusmn;0,707.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai templat penutup seluruh buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Hermite dan kajian galat sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai rapat peluang tanpa memastikan integral totalnya sama dengan 1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan daftar periksa akhir enam butir untuk keseluruhan buku polinomial ortogonal lanjutan (DLMF, 2024, Bab 18.3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan (selang, bobot, normalisasi) cocok untuk Laguerre, Hermite, dan Chebyshev</li>
    <li>Norma kuadrat telah diterapkan pada setiap rumus koefisien</li>
    <li>Uji titik batas dan Parseval lolos tanpa kontradiksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga butir penutup mencakup: konversi Hermite fisikawan vs probabilis jelas, pemetaan linier [a, b] &rarr; [&minus;1, 1] terverifikasi di kedua ujung, dan jenis norma galat (L<sup>2</sup><sub>w</sub> vs L<sup>&infin;</sup>) dinyatakan tegas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai keenam butir sebagai lengkap sebelum menutup kajian kasus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan selesainya daftar periksa ini, seluruh perangkat analitik tiga keluarga polinomial ortogonal lanjutan siap dipakai sebagai fondasi menuju rumpun berikutnya (Transformasi Laplace). Latihan: sebutkan satu perbedaan paling mencolok antara basis Fourier-Laguerre, Fourier-Hermite, dan Fourier-Chebyshev. (Kunci: domainnya masing-masing [0, &infin;), (&minus;&infin;, &infin;), dan [&minus;1, 1] dengan bobot e<sup>&minus;x</sup>, e<sup>&minus;x&sup2;</sup>, dan (1 &minus; x<sup>2</sup>)<sup>&minus;1/2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup resmi Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi menuju subtopik 04 (Transformasi Laplace, Buku 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup analisis tanpa meninjau kesesuaian domain dan bobot.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). John Wiley &amp; Sons. Bab 5 (<em>Series Solutions of Second-Order Linear Equations</em>). Tautan penerbit: <a href="https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807">https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807</a></li>
  <li>Kreyszig, E. (2011). <em>Advanced Engineering Mathematics</em> (ed. ke-10). John Wiley &amp; Sons. Bab 5 (<em>Series Solutions of ODEs. Special Functions</em>). Tautan daftar isi: <a href="https://www.oreilly.com/library/view/advanced-engineering-mathematics/9780470458365/Chapter005.html">https://www.oreilly.com/library/view/advanced-engineering-mathematics/9780470458365/Chapter005.html</a></li>
  <li>Olver, F. W. J., Lozier, D. W., Boisvert, R. F., &amp; Clark, C. W. (Ed.). (2010&ndash;2024). <em>NIST Digital Library of Mathematical Functions (DLMF)</em>, Chapter 18: <em>Orthogonal Polynomials</em> (subbab 18.3, 18.5, 18.7, 18.9, dan 18.12). National Institute of Standards and Technology. Tautan resmi: <a href="https://dlmf.nist.gov/18.3">https://dlmf.nist.gov/18.3</a></li>
  <li>Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. Bab <em>Series Solutions of Linear Equations</em>. (Buku teks rujukan standar; tanpa tautan PDF tak resmi.)</li>
</ul>
</details>
