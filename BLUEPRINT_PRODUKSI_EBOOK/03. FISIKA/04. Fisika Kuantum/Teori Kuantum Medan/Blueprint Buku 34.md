<h1>Medan Dirac: Spinor dan Elektron Terkuantisasi</h1>

<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> Fisika Kuantum | <strong>Rumpun:</strong> Teori Kuantum Medan | <strong>Identitas:</strong> Buku 34 (ID #185)</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa fisika tingkat lanjut (semester akhir sarjana atau awal pascasarjana) serta peneliti fisika teori yang telah menguasai mekanika kuantum non-relativistik, relativitas khusus, dan kuantisasi medan skalar Klein-Gordon.</p>
<p><strong>Konvensi Satuan dan Metrik:</strong> Kecuali dinyatakan lain, buku ini memakai satuan alami &hbar; = c = 1 dan metrik Minkowski mostly-minus &eta;<sup>&mu;&nu;</sup> = diag(+1, &minus;1, &minus;1, &minus;1), selaras dengan Peskin &amp; Schroeder (1995). Konversi ke satuan SI ditampilkan eksplisit pada contoh numerik.</p>
<p><strong>Batas Cakupan:</strong> Persamaan Dirac; spinor empat komponen; solusi partikel dan antipartikel; kuantisasi medan spinor; prediksi positron; batas non-relativistik dan interaksi spin-orbit; simetri diskret P, C, T; spinor Weyl dan Majorana; propagator Feynman fermionik serta integral lintasan Grassmann. Buku ini <strong>TIDAK</strong> membahas teori elektrolemah maupun pencampuran quark-lepton (dibahas di Buku 38, Fisika Kuantum), tidak mendalami diagram loop penuh QED (ranah elektrodinamika kuantum terinteraksi), dan tidak mengulang kuantisasi medan skalar murni (Buku 33).</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Peskin, M. E., &amp; Schroeder, D. V. (1995). <em>An Introduction to Quantum Field Theory</em>. Westview Press. ISBN 978-0-201-50397-5.</li>
  <li>Schwartz, M. D. (2014). <em>Quantum Field Theory and the Standard Model</em>. Cambridge University Press. ISBN 978-1-107-03473-0.</li>
  <li>Srednicki, M. (2007). <em>Quantum Field Theory</em>. Cambridge University Press. ISBN 978-0-521-86449-7.</li>
  <li>Bjorken, J. D., &amp; Drell, S. D. (1964). <em>Relativistic Quantum Mechanics</em>. McGraw-Hill. ISBN 07-005493-2.</li>
  <li>Weinberg, S. (1995). <em>The Quantum Theory of Fields, Volume I: Foundations</em>. Cambridge University Press. ISBN 978-0-521-55001-7.</li>
</ul>

<h2>Daftar Bab Buku 34</h2>
<details>
<summary><h2>Bab 1: Aljabar Clifford, Matriks Gamma, dan Persamaan Dirac</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun struktur aljabar linearisasi persamaan energi-momentum relativistik menjadi persamaan diferensial orde satu yang kovarian Lorentz.</p>
  <details>
  <summary><h3>A. Motivasi Linearisasi Persamaan Relativistik dari Kegagalan Klein-Gordon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan interpretasi rapat probabilitas satu-partikel pada persamaan Klein-Gordon sebagai pendorong dirumuskannya persamaan Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat probabilitas Klein-Gordon yang tidak definit positif karena turunan waktu orde dua.</li>
    <li>Usaha Dirac (1928) meliniarisasi hubungan energi-momentum E = &radic;(p² + m²).</li>
    <li>Persyaratan bahwa setiap komponen spinor tetap memenuhi persamaan Klein-Gordon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H = &alpha;&middot;p + &beta;m Hamiltonian Dirac bebas; &rho;<sub>KG</sub> = i(&phi;*&#x2202;<sub>0</sub>&phi; &minus; &phi;&#x2202;<sub>0</sub>&phi;*)/2m rapat muatan Klein-Gordon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan kuadrat H² = (&alpha;<sub>i</sub>p<sub>i</sub> + &beta;m)² dengan p² + m² untuk memperoleh syarat antikomutasi {&alpha;<sub>i</sub>, &alpha;<sub>j</sub>} = 2&delta;<sub>ij</sub>, {&alpha;<sub>i</sub>, &beta;} = 0, dan &alpha;<sub>i</sub>² = &beta;² = I. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 1, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung dimensi minimum representasi matriks Hermitean yang memenuhi 4 hubungan antikomutasi tersebut; buktikan n = 2 dan n = 3 mustahil sehingga dimensi terkecil adalah n = 4. Latihan: verifikasi bahwa tr(&alpha;<sub>i</sub>) = tr(&beta;) = 0 dan nilai eigen masing-masing adalah &plusmn;1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada motivasi aljabar satu-partikel sebelum formalisme kovarian penuh; tidak membahas kuantisasi medan skalar (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: mekanika kuantum non-relativistik dan persamaan Klein-Gordon. Mengantar ke Subbab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks &alpha; dan &beta; dapat berupa skalar bilangan kompleks biasa, padahal skalar selalu komutatif.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Aljabar Clifford dan Formulasi Kovarian &gamma;&supmu;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan aljabar Clifford empat dimensi serta mengubah persamaan Dirac menjadi bentuk kovarian Lorentz kompak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi &gamma;<sup>0</sup> = &beta; dan &gamma;<sup>i</sup> = &beta;&alpha;<sub>i</sub>.</li>
    <li>Relasi antikomutasi dasar {&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>} = 2&eta;<sup>&mu;&nu;</sup>I<sub>4</sub>.</li>
    <li>Notasi slash Feynman p&#x338; = &gamma;<sup>&mu;</sup>p<sub>&mu;</sub> dan sifat kuadratnya p&#x338;² = p²I<sub>4</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&gamma;<sup>&mu;</sup> empat matriks 4&times;4 Dirac; &eta;<sup>&mu;&nu;</sup> = diag(+1,&minus;1,&minus;1,&minus;1); p&#x338; = &gamma;<sup>&mu;</sup>p<sub>&mu;</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan i&#x2202;<sub>0</sub>&psi; = (&minus;i&alpha;&middot;&nabla; + &beta;m)&psi; dari kiri dengan &beta; untuk memperoleh (i&gamma;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub> &minus; m)&psi; = 0. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara eksplisit bahwa (&gamma;<sup>0</sup>)&dagger; = &gamma;<sup>0</sup> dan (&gamma;<sup>i</sup>)&dagger; = &minus;&gamma;<sup>i</sup>, lalu satukan menjadi (&gamma;<sup>&mu;</sup>)&dagger; = &gamma;<sup>0</sup>&gamma;<sup>&mu;</sup>&gamma;<sup>0</sup>. Latihan: buktikan p&#x338;q&#x338; + q&#x338;p&#x338; = 2(p&middot;q)I<sub>4</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan metrik mostly-minus (+,&minus;,&minus;,&minus;); tanda antikomutasi akan berbalik pada konvensi mostly-plus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 1.A dengan identitas jejak pada Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis (&gamma;<sup>i</sup>)&dagger; = +&gamma;<sup>i</sup> padahal sifat kuadrat (&gamma;<sup>i</sup>)² = &minus;I mewajibkan matriks anti-Hermitean.</p>
  </details>
  <details>
  <summary><h3>C. Representasi Dirac, Weyl (Kiral), dan Majorana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tiga representasi matriks gamma utama yang setara secara uniter dan memilih representasi tepat sesuai masalah fisika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi Dirac (standar) untuk batas non-relativistik.</li>
    <li>Representasi Weyl (kiral) yang mendiagonalkan &gamma;<sup>5</sup> untuk fisika energi tinggi.</li>
    <li>Representasi Majorana di mana seluruh &gamma;<sup>&mu;</sup> bernilai imajiner murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U matriks transformasi uniter: &gamma;&prime;<sup>&mu;</sup> = U&gamma;<sup>&mu;</sup>U&dagger;; &sigma;<sub>i</sub> matriks Pauli 2&times;2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk matriks blok 2&times;2 untuk ketiga representasi dan verifikasi teorema fundamental Pauli bahwa dua set matriks 4&times;4 yang memenuhi aljabar Clifford selalu terhubung oleh transformasi kemiripan S&gamma;<sup>&mu;</sup>S<sup>&minus;1</sup>. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konstruksikan matriks uniter U = (1/&radic;2)(I + &gamma;<sup>0</sup>&gamma;<sup>5</sup>) atau padanan bloknya yang memetakan representasi Dirac ke representasi Weyl. Latihan: periksa apakah &gamma;<sup>0</sup> dalam basis Majorana memenuhi (&gamma;<sup>0</sup>)<sup>T</sup> = &minus;&gamma;<sup>0</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan konstruksi matriks blok dasar; penerapan Majorana ke fisika neutrino dibahas ringkas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.B. Dipakai di Bab 3, 7, 12, dan 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besaran fisis seperti nilai eigen energi bergantung pada pilihan representasi matriks gamma.</p>
  </details>
  <details>
  <summary><h3>D. Matriks &gamma;<sup>5</sup> dan Teorema Jejak (Trace) Matriks Gamma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks kiral &gamma;<sup>5</sup> dan daftar identitas kontraksi serta jejak yang esensial untuk perhitungan spin-sum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi &gamma;<sup>5</sup> = i&gamma;<sup>0</sup>&gamma;<sup>1</sup>&gamma;<sup>2</sup>&gamma;<sup>3</sup> dan sifat (&gamma;<sup>5</sup>)² = I, {&gamma;<sup>5</sup>, &gamma;<sup>&mu;</sup>} = 0.</li>
    <li>Identitas kontraksi &gamma;<sup>&mu;</sup>&gamma;<sub>&mu;</sub> = 4I dan &gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup>&gamma;<sub>&mu;</sub> = &minus;2&gamma;<sup>&nu;</sup>.</li>
    <li>Jejak produk ganjil dan genap matriks gamma serta tensor Levi-Civita &epsilon;<sup>&mu;&nu;&rho;&sigma;</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&gamma;<sup>5</sup> matriks kiralitas; Tr(&gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup>) = 4&eta;<sup>&mu;&nu;</sup>; &epsilon;<sup>0123</sup> = +1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat siklik jejak dan relasi antikomutasi untuk membuktikan Tr(&gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup>&gamma;<sup>&rho;</sup>&gamma;<sup>&sigma;</sup>) = 4(&eta;<sup>&mu;&nu;</sup>&eta;<sup>&rho;&sigma;</sup> &minus; &eta;<sup>&mu;&rho;</sup>&eta;<sup>&nu;&sigma;</sup> + &eta;<sup>&mu;&sigma;</sup>&eta;<sup>&nu;&rho;</sup>). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 5, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Tr(p&#x338;<sub>1</sub>p&#x338;<sub>2</sub>p&#x338;<sub>3</sub>p&#x338;<sub>4</sub>) untuk momentum elektron-muon dengan m<sub>e</sub> = 0.511 MeV dan m<sub>&mu;</sub> = 105.7 MeV pada energi pusat massa 1 GeV. Latihan: buktikan Tr(&gamma;<sup>5</sup>&gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup>) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung penampang lintang hamburan QED penuh; hanya menyediakan perangkat aljabar aljabar jejak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung utama untuk Bab 4, 5, dan 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda konvensi &epsilon;<sup>0123</sup> antara +1 dan &minus;1 saat menyalin rumus dari buku teks berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Enam Belas Basis Independen Aljabar Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa 16 matriks kovarian membentuk basis lengkap bagi ruang matriks kompleks 4&times;4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima kelas kovarian: skalar (1), vektor (4), tensor antisimetrik (6), aksial-vektor (4), pseudoskalar (1).</li>
    <li>Definisi &sigma;<sup>&mu;&nu;</sup> = (i/2)[&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>].</li>
    <li>Hubungan kelengkapan dan ortogonalitas di bawah operasi jejak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Gamma;<sub>A</sub> &isin; {I, &gamma;<sup>&mu;</sup>, &sigma;<sup>&mu;&nu;</sup>, &gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>, i&gamma;<sup>5</sup>}; A = 1..16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa setiap matriks basis memenuhi Tr(&Gamma;<sub>A</sub>&Gamma;<sub>B</sub>) = 0 untuk A &ne; B dan (&Gamma;<sub>A</sub>)² = &plusmn;I<sub>4</sub> sehingga saling bebas linear. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 5, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansikan matriks sebarang M berukuran 4&times;4 sebagai M = &Sigma;<sub>A</sub> c<sub>A</sub>&Gamma;<sub>A</sub> dan hitung koefisien c<sub>A</sub> = (1/4)Tr(M&Gamma;<sup>A</sup>). Latihan: buktikan bahwa jumlah komponen independen adalah 1 + 4 + 6 + 4 + 1 = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat ruang vektor matriks; transformasi Lorentz dari bilinear dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani aljabar Clifford Bab 1 dengan konstruksi bilinear Lorentz pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor antisimetri pada &sigma;<sup>&mu;&nu;</sup> sehingga menghitung 16 komponen tensor alih-alih 6.</p>
  </details>
  <details>
  <summary><h3>F. Bentuk Hamiltonian, Arus Dirac, dan Persamaan Kontinuitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat Hermitean Hamiltonian Dirac dan menurunkan arus probabilitas yang komponen waktunya positif definit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus empat-vektor j<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>&mu;</sup>&psi; dengan &psi;&#x304; = &psi;&dagger;&gamma;<sup>0</sup>.</li>
    <li>Bukti konservasi &#x2202;<sub>&mu;</sub>j<sup>&mu;</sup> = 0 dari persamaan Dirac dan adjoinnya.</li>
    <li>Interpretasi j<sup>0</sup> = &psi;&dagger;&psi; &ge; 0 dan operator kecepatan &alpha;<sub>i</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>j<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>&mu;</sup>&psi;; &psi;&#x304; = &psi;&dagger;&gamma;<sup>0</sup>; &rho; = &psi;&dagger;&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan persamaan Dirac dari kiri dengan &psi;&#x304; dan persamaan Dirac adjoin (i&#x2202;<sub>&mu;</sub>&psi;&#x304;&gamma;<sup>&mu;</sup> + m&psi;&#x304; = 0) dari kanan dengan &psi;, lalu jumlahkan untuk memperoleh &#x2202;<sub>&mu;</sub>(&psi;&#x304;&gamma;<sup>&mu;</sup>&psi;) = 0. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 1, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kecepatan ekspektasi d&lang;x<sub>i</sub>&rang;/dt = i&lang;[H, x<sub>i</sub>]&rang; = &lang;&alpha;<sub>i</sub>&rang; dan catat bahwa nilai eigen &alpha;<sub>i</sub> adalah &plusmn;c. Latihan: buktikan bahwa norma &int;d³x &psi;&dagger;&psi; konstan terhadap waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi probabilitas satu-partikel kelak direvisi menjadi arus muatan pada kuantisasi kedua (Bab 14–16).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1 dan fondasi untuk Bab 2 tentang kovariansi Lorentz.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan &psi;&dagger;&psi; sebagai skalar Lorentz, padahal ia adalah komponen waktu dari empat-vektor j<sup>&mu;</sup>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Representasi Grup Lorentz untuk Spinor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum transformasi spinor empat komponen di bawah grup Lorentz terbatas SO<sup>+</sup>(1,3) dan membuktikan kovariansi persamaan Dirac.</p>
  <details>
  <summary><h3>A. Aljabar Lie Grup Lorentz so(1,3) dan Generator Rotasi–Boost</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun relasi komutasi enam generator grup Lorentz kontinu sebagai fondasi representasi tak tereduksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan generator menjadi tiga rotasi J<sub>i</sub> dan tiga boost K<sub>i</sub>.</li>
    <li>Bentuk kovarian M<sup>&mu;&nu;</sup> antisimetrik dan relasi komutasi so(1,3).</li>
    <li>Dekomposisi kompleksifikasinya menjadi su(2)<sub>L</sub> &oplus; su(2)<sub>R</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M<sup>&mu;&nu;</sup> = &minus;M<sup>&nu;&mu;</sup>; J<sub>i</sub> = (1/2)&epsilon;<sub>ijk</sub>M<sup>jk</sup>; K<sub>i</sub> = M<sup>0i</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan J<sub>i</sub><sup>&plusmn;</sup> = (1/2)(J<sub>i</sub> &plusmn; iK<sub>i</sub>) untuk membuktikan bahwa [J<sub>i</sub><sup>+</sup>, J<sub>j</sub><sup>&minus;</sup>] = 0 dan masing-masing membentuk aljabar su(2). Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 33, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan label (j<sub>L</sub>, j<sub>R</sub>) untuk skalar (0,0), vektor empat (1/2,1/2), spinor kiri (1/2,0), dan spinor kanan (0,1/2). Latihan: verifikasi bahwa [K<sub>i</sub>, K<sub>j</sub>] = &minus;i&epsilon;<sub>ijk</sub>J<sub>k</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komponen identitas SO<sup>+</sup>(1,3); transformasi diskret dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: teori momentum sudut su(2). Mengantar ke Subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap generator boost K<sub>i</sub> memiliki representasi berdimensi hingga yang uniter, padahal grup Lorentz non-kompak.</p>
  </details>
  <details>
  <summary><h3>B. Generator Spinor S<sup>&mu;&nu;</sup> = (i/4)[&gamma;<sup>&mu;</sup>, &gamma;<sup>&nu;</sup>] dan Bukti Kovariansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa S<sup>&mu;&nu;</sup> memenuhi aljabar Lorentz dan bahwa persamaan Dirac tidak berubah bentuk di semua kerangka inersia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi S<sup>&mu;&nu;</sup> = (1/2)&sigma;<sup>&mu;&nu;</sup> dari matriks gamma.</li>
    <li>Verifikasi [S<sup>&mu;&nu;</sup>, S<sup>&rho;&sigma;</sup>] memenuhi relasi komutasi so(1,3).</li>
    <li>Bukti S(&Lambda;)<sup>&minus;1</sup>&gamma;<sup>&mu;</sup>S(&Lambda;) = &Lambda;<sup>&mu;</sup><sub>&nu;</sub>&gamma;<sup>&nu;</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S(&Lambda;) = exp(&minus;(i/2)&omega;<sub>&mu;&nu;</sub>S<sup>&mu;&nu;</sup>); &omega;<sub>&mu;&nu;</sub> parameter sudut dan rapiditas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ekspansi orde pertama &omega;<sub>&mu;&nu;</sub> untuk menunjukkan [S<sup>&mu;&nu;</sup>, &gamma;<sup>&rho;</sup>] = i(&eta;<sup>&nu;&rho;</sup>&gamma;<sup>&mu;</sup> &minus; &eta;<sup>&mu;&rho;</sup>&gamma;<sup>&nu;</sup>). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Substitusikan &psi;&prime;(x&prime;) = S(&Lambda;)&psi;(x) dan &#x2202;&prime;<sub>&mu;</sub> = (&Lambda;<sup>&minus;1</sup>)<sup>&nu;</sup><sub>&mu;</sub>&#x2202;<sub>&nu;</sub> ke persamaan Dirac. Latihan: hitung matriks rotasi 2&pi; S(R<sub>z</sub>(2&pi;)) = &minus;I<sub>4</sub> dan tafsirkan tanda minus spinor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutupan ganda SL(2,C) secara mendalam di luar identifikasi tanda minus rotasi 2&pi;.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.B dan 2.A. Dipakai di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S(&Lambda;) bersifat uniter untuk boost; sebenarnya S(&Lambda;)&dagger; = &gamma;<sup>0</sup>S(&Lambda;)<sup>&minus;1</sup>&gamma;<sup>0</sup>.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Eksplisit Rotasi, Boost, dan Rapiditas Spinor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung matriks eksplisit S(&Lambda;) untuk rotasi sudut &theta; dan boost kecepatan v menggunakan parameter rapiditas &eta;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi J<sub>i</sub> = (1/2)&Sigma;<sub>i</sub> dan K<sub>i</sub> = (i/2)&alpha;<sub>i</sub>.</li>
    <li>Parameter rapiditas cosh(&eta;) = &gamma;, sinh(&eta;) = &gamma;&beta;.</li>
    <li>Bentuk matriks boost eksponensial exp(&minus;(&eta;/2)&alpha;&middot;n&#x302;) dalam basis Weyl.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&eta; = arctanh(v/c) rapiditas; &gamma; = 1/&radic;(1&minus;v²/c²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan sifat (&Sigma;&middot;n&#x302;)² = I dan (&alpha;&middot;n&#x302;)² = I untuk mengevaluasi deret Taylor eksponensial menjadi bentuk trigonometri dan hiperbolik tertutup. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung faktor boost cosh(&eta;/2) dan sinh(&eta;/2) untuk elektron berenergi E = 5.11 MeV (m<sub>e</sub> = 0.511 MeV, sehingga &gamma; = 10, &eta; &asymp; 2.993). Latihan: verifikasi identitas cosh(&eta;/2) = &radic;((E+m)/2m).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi spinor bebas; aplikasi pada partikel bermomentum p ditampilkan di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.B. Langsung digunakan untuk menurunkan u(p) dan v(p) di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai &eta; alih-alih &eta;/2 pada eksponensial boost spinor.</p>
  </details>
  <details>
  <summary><h3>D. Ketidak-uniteran S(&Lambda;) dan Peran Konjugat Dirac &psi;&#x304;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa &psi;&dagger;&psi; tidak invarian Lorentz sedangkan &psi;&#x304;&psi; invarian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa &gamma;<sup>0</sup>S(&Lambda;)&dagger;&gamma;<sup>0</sup> = S(&Lambda;)<sup>&minus;1</sup>.</li>
    <li>Transformasi &psi;&#x304;&prime;(x&prime;) = &psi;&#x304;(x)S(&Lambda;)<sup>&minus;1</sup>.</li>
    <li>Konstruksi skalar Lorentz invarian &psi;&#x304;&psi; untuk suku massa Lagrangian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S(&Lambda;)<sup>&minus;1</sup> = &gamma;<sup>0</sup>S(&Lambda;)&dagger;&gamma;<sup>0</sup>; &psi;&#x304; = &psi;&dagger;&gamma;<sup>0</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sifat Hermitean dari generator rotasi (S<sup>ij</sup>)&dagger; = S<sup>ij</sup> versus anti-Hermitean dari generator boost (S<sup>0i</sup>)&dagger; = &minus;S<sup>0i</sup>, lalu periksa aksi konjugasi oleh &gamma;<sup>0</sup>. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung perubahan nilai &psi;&dagger;&psi; di bawah boost arah-z dengan rapiditas &eta; untuk spinor diam dan bandingkan dengan nilai &psi;&#x304;&psi; yang konstan. Latihan: buktikan bahwa &psi;&dagger;&psi; berubah persis seperti komponen waktu vektor empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk bilinear vektor/tensor/aksial secara menyeluruh karena menjadi pokok Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 2.C dengan konstruksi Lagrangian Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat non-uniter representasi berdimensi hingga merusak unitaritas matriks S; unitaritas berlaku pada ruang Hilbert berdimensi tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Grup Poincaré dan Klasifikasi Casimir (Massa dan Spin)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan spinor Dirac dalam klasifikasi representasi uniter tak tereduksi grup Poincaré menurut Wigner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua invarian Casimir: P<sub>&mu;</sub>P<sup>&mu;</sup> = m² dan W<sub>&mu;</sub>W<sup>&mu;</sup> = &minus;m²s(s+1).</li>
    <li>Vektor Pauli-Lubanski W<sup>&mu;</sup> = &minus;(1/2)&epsilon;<sup>&mu;&nu;&rho;&sigma;</sup>P<sub>&nu;</sub>M<sub>&rho;&sigma;</sub>.</li>
    <li>Grup kecil (little group) SO(3) untuk partikel bermassa versus ISO(2) untuk tak bermassa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W<sup>&mu;</sup> vektor Pauli-Lubanski; s = 1/2 bilangan kuantum spin fermion Dirac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi W<sup>&mu;</sup> dalam kerangka diam p<sup>&mu;</sup> = (m, 0, 0, 0) untuk mendapatkan W<sup>0</sup> = 0 dan W<sup>i</sup> = mJ<sup>i</sup>, sehingga W² = &minus;m²J² = &minus;m²(3/4). Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 2, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa [W<sup>&mu;</sup>, P<sup>&nu;</sup>] = 0 dan W<sub>&mu;</sub>P<sup>&mu;</sup> = 0. Latihan: jelaskan secara kualitatif mengapa elektron bermassa memiliki dua proyeksi spin (&plusmn;1/2) yang dapat bercampur di bawah boost.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat kerangka konsep Wigner untuk s = 1/2; kasus spin tinggi (s &ge; 1) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.A. Mengantar ke Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan spin partikel tak bermassa dengan representasi SO(3), padahal little group-nya berbeda (helisitas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Solusi Gelombang Datar dan Spinor Empat Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecahkan persamaan Dirac bebas dalam ruang momentum untuk menghasilkan spinor partikel u<sup>s</sup>(p) dan antipartikel v<sup>s</sup>(p) beserta relasi ortogonalitas dan kelengkapannya.</p>
  <details>
  <summary><h3>A. Ansatz Gelombang Datar dan Persamaan Aljabar dalam Ruang Momentum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah persamaan diferensial Dirac menjadi dua persamaan matriks 4&times;4 untuk frekuensi positif dan negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ansatz &psi;(x) = u(p)e<sup>&minus;ip&middot;x</sup> dan &psi;(x) = v(p)e<sup>+ip&middot;x</sup>.</li>
    <li>Persamaan aljabar (p&#x338; &minus; m)u(p) = 0 dan (p&#x338; + m)v(p) = 0.</li>
    <li>Syarat determinan det(p&#x338; &minus; m) = (p² &minus; m²)² = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p<sup>&mu;</sup> = (E<sub>p</sub>, p) dengan E<sub>p</sub> = +&radic;(p² + m²); u(p), v(p) spinor ruang momentum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ansatz eksponensial ke (i&#x2202;&#x338; &minus; m)&psi; = 0 dan selesaikan dalam kerangka diam p = (m,0,0,0). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa det(p&#x338; &minus; m) = (p² &minus; m²)² dengan mengevaluasi nilai eigen dalam kerangka diam lalu menggunakan invariansi Lorentz. Latihan: periksa apakah ada tepat 2 solusi bebas untuk u(p) dan 2 untuk v(p).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paket gelombang lokal; terbatas pada keadaan eigen momentum murni.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1 dan 2. Melanjut ke Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan E<sub>p</sub> bernilai negatif pada v(p) alih-alih mendefinisikan E<sub>p</sub> &gt; 0 dengan tanda eksponensial +ip&middot;x.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Eksplisit Spinor u<sup>s</sup>(p) dan v<sup>s</sup>(p) dalam Basis Weyl dan Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi eksplisit spinor bermomentum sebarang dengan metode boost Lorentz dari kerangka diam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spinor diam dalam basis Weyl u<sup>s</sup>(0) = &radic;m (&xi;<sup>s</sup>, &xi;<sup>s</sup>)<sup>T</sup>.</li>
    <li>Aksi boost pada spinor diam: u<sup>s</sup>(p) = (&radic;(p&middot;&sigma;)&xi;<sup>s</sup>, &radic;(p&middot;&sigma;&#x304;)&xi;<sup>s</sup>)<sup>T</sup>.</li>
    <li>Bentuk ekivalen dalam basis Dirac memakai &radic;(E + m) dan (&sigma;&middot;p)/(E + m).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma;<sup>&mu;</sup> = (I, &sigma;); &sigma;&#x304;<sup>&mu;</sup> = (I, &minus;&sigma;); &xi;<sup>s</sup> spinor dua komponen ternormalisasi &xi;<sup>s&dagger;</sup>&xi;<sup>r</sup> = &delta;<sup>sr</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas &radic;(p&middot;&sigma;)&radic;(p&middot;&sigma;&#x304;) = mI<sub>2</sub> untuk memverifikasi (p&#x338; &minus; m)u<sup>s</sup>(p) = 0 secara langsung. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung komponen eksplisit u<sup>1</sup>(p) dalam basis Dirac untuk elektron bermomentum p<sub>z</sub> = 1.0 MeV/c (m<sub>e</sub> = 0.511 MeV/c², E = 1.123 MeV). Latihan: lakukan hal serupa untuk v<sup>1</sup>(p) dan periksa komponen atas-bawahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi normalisasi mengikuti Peskin-Schroeder u&#x304;u = 2m; beberapa buku (Bjorken-Drell) memakai u&#x304;u = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.C dan 3.A. Dipakai di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur faktor normalisasi &radic;(2m) dan 1 antar-subbab sehingga meleset faktor 2m pada penampang lintang.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi Kovarian Lorentz dan Relasi Ortogonalitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan produk dalam spinor yang invarian Lorentz serta ortogonalitas antara solusi partikel dan antipartikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi kovarian u&#x304;<sup>r</sup>(p)u<sup>s</sup>(p) = +2m&delta;<sup>rs</sup> dan v&#x304;<sup>r</sup>(p)v<sup>s</sup>(p) = &minus;2m&delta;<sup>rs</sup>.</li>
    <li>Ortogonalitas u&#x304;<sup>r</sup>(p)v<sup>s</sup>(p) = 0.</li>
    <li>Produk Hermitean u<sup>r&dagger;</sup>(p)u<sup>s</sup>(p) = 2E<sub>p</sub>&delta;<sup>rs</sup> dan v<sup>r&dagger;</sup>(p)v<sup>s</sup>(p) = 2E<sub>p</sub>&delta;<sup>rs</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&delta;<sup>rs</sup> delta Kronecker spin (r,s = 1,2); E<sub>p</sub> energi relativistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan u<sup>r&dagger;</sup>(p)v<sup>s</sup>(&minus;p) = 0 yang sangat penting saat menyusun Hamiltonian kuantisasi kanonik. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi u&#x304;<sup>r</sup>(p)&gamma;<sup>&mu;</sup>u<sup>s</sup>(p) = 2p<sup>&mu;</sup>&delta;<sup>rs</sup> (identitas Gordon sederhana) memakai persamaan gerak u(p). Latihan: uji bahwa u<sup>r&dagger;</sup>(p)u<sup>s</sup>(p) = 2E<sub>p</sub>&delta;<sup>rs</sup> dari bentuk eksplisit basis Dirac.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada limit m &gt; 0; untuk m = 0 normalisasi u&#x304;u = 0 sehingga hanya u&dagger;u = 2E<sub>p</sub> yang terpakai.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.B. Vital untuk Bab 14 dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap u<sup>r&dagger;</sup>(p)v<sup>s</sup>(p) = 0; yang benar adalah u<sup>r&dagger;</sup>(p)v<sup>s</sup>(&minus;p) = 0 dan u&#x304;<sup>r</sup>(p)v<sup>s</sup>(p) = 0.</p>
  </details>
  <details>
  <summary><h3>D. Relasi Kelengkapan (Spin Sums) untuk u(p) dan v(p)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan identitas penjumlahan atas spin yang menjadi inti teknik evaluasi probabilitas hamburan fermion.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&Sigma;<sub>s=1,2</sub> u<sup>s</sup>(p)u&#x304;<sup>s</sup>(p) = p&#x338; + m.</li>
    <li>&Sigma;<sub>s=1,2</sub> v<sup>s</sup>(p)v&#x304;<sup>s</sup>(p) = p&#x338; &minus; m.</li>
    <li>Bukti kelengkapan &Sigma;<sub>s</sub> [u<sup>s</sup>(p)u<sup>s&dagger;</sup>(p) + v<sup>s</sup>(&minus;p)v<sup>s&dagger;</sup>(&minus;p)] = 2E<sub>p</sub>I<sub>4</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Sigma;<sub>s</sub> u<sup>s</sup>(p)u&#x304;<sup>s</sup>(p) matriks proyeksi 4&times;4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan relasi kelengkapan langsung dari ekspresi basis Weyl Subbab 3.B dan cek sifat idempoten P<sub>+</sub>² = P<sub>+</sub> dengan P<sub>+</sub> = (p&#x338; + m)/2m. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan relasi kelengkapan dan trace Bab 1.D untuk menghitung &Sigma;<sub>r,s</sub> |u&#x304;<sup>r</sup>(p&prime;)&gamma;<sup>&mu;</sup>u<sup>s</sup>(p)|². Latihan: verifikasi bahwa P<sub>+</sub> + P<sub>&minus;</sub> = I<sub>4</sub> di mana P<sub>&minus;</sub> = (m &minus; p&#x338;)/2m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung amplitudo hamburan QED penuh; berfokus pada aljabar spinor bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.D dan 3.C. Dipakai langsung di Bab 4 dan 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda massa pada spin-sum antipartikel v(p)v&#x304;(p) = p&#x338; &minus; m (bukan p&#x338; + m).</p>
  </details>
  <details>
  <summary><h3>E. Dekomposisi Gordon Arus Dirac dan Makna Momen Magnetik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan arus matriks u&#x304;(p&prime;)&gamma;<sup>&mu;</sup>u(p) menjadi bagian konveksi dan bagian spin-magnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Gordon: u&#x304;(p&prime;)&gamma;<sup>&mu;</sup>u(p) = u&#x304;(p&prime;)[(p&prime;+p)<sup>&mu;</sup>/2m + i&sigma;<sup>&mu;&nu;</sup>q<sub>&nu;</sub>/2m]u(p).</li>
    <li>Makna fisis suku konveksi (muatan bergerak) versus suku momen magnetik intrinsik.</li>
    <li>Kaitan awal dengan nilai faktor giromagnetik g = 2 pada elektron Dirac.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>q<sup>&mu;</sup> = p&prime;<sup>&mu;</sup> &minus; p<sup>&mu;</sup> transfer empat-momentum; &sigma;<sup>&mu;&nu;</sup> generator spin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis &gamma;<sup>&mu;</sup> = (1/2m)({p&#x338;, &gamma;<sup>&mu;</sup>} + [p&#x338;, &gamma;<sup>&mu;</sup>]) atau gunakan p&#x338;&prime;u&#x304; = mu&#x304; dan p&#x338;u = mu untuk menurunkan identitas Gordon secara eksak. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 6, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi suku spin i&sigma;<sup>&mu;&nu;</sup>q<sub>&nu;</sub>/2m pada limit momentum rendah untuk menunjukkan kopling ke medan magnetik B dengan rasio e/(2m). Latihan: buktikan q<sub>&mu;</sub>u&#x304;(p&prime;)&gamma;<sup>&mu;</sup>u(p) = 0 (konservasi arus on-shell).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat arus tingkat pohon (tree-level); koreksi anomali (g&minus;2)/2 &asymp; &alpha;/2&pi; dibahas di QED lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.E dan 3.B. Mengantar ke Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan identitas Gordon pada spinor off-shell tanpa menambahkan suku koreksi (p&#x338; &minus; m).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Spin, Helisitas, dan Proyektor Energi–Spin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bilangan kuantum spin relativistik, non-komutasi momentum sudut orbital dan spin secara terpisah, serta operator proyektor energi dan spin kovarian.</p>
  <details>
  <summary><h3>A. Ketidak-kekalan L dan S secara Terpisah serta Kekekalan J = L + S</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa hanya momentum sudut total J = L + S yang komut dengan Hamiltonian Dirac bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan komutator [H, L] = &minus;i(&alpha; &times; p).</li>
    <li>Perhitungan komutator [H, (1/2)&Sigma;] = +i(&alpha; &times; p).</li>
    <li>Bukti [H, L + (1/2)&Sigma;] = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L = r &times; p; S = (1/2)&Sigma; dengan &Sigma;<sub>i</sub> = diag(&sigma;<sub>i</sub>, &sigma;<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [&alpha;<sub>i</sub>, &Sigma;<sub>j</sub>] = 2i&epsilon;<sub>ijk</sub>&alpha;<sub>k</sub> untuk mengevaluasi [H, S] secara aljabar. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 2, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan [H, S<sub>z</sub>] = 0 hanya bila p<sub>x</sub> = p<sub>y</sub> = 0 (gerak sejajar sumbu-z). Latihan: verifikasi bahwa dalam kerangka diam, [H, S<sub>i</sub>] = 0 untuk seluruh komponen i = x, y, z.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada partikel bebas; potensial sentral spheris dibahas pada konteks hidrogen di Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1.A. Mengantar ke operator helisitas di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proyeksi spin S<sub>z</sub> selalu terkonservasi pada gerak relativistik ke arah sembarang.</p>
  </details>
  <details>
  <summary><h3>B. Operator Helisitas dan Perbedaannya dengan Kiralitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan helisitas sebagai besaran terkonservasi untuk partikel bebas dan membedakannya secara tegas dari kiralitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi helisitas h = (1/2)&Sigma;&middot;p&#x302; dan bukti [H, h] = 0.</li>
    <li>Ketidak-invarianan Lorentz helisitas untuk partikel bermassa (observer dapat menyalip partikel).</li>
    <li>Perbandingan dengan kiralitas &gamma;<sup>5</sup> yang invarian Lorentz tetapi tidak kekal jika m &ne; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>h = (1/2)&Sigma;&middot;(p/|p|); nilai eigen &plusmn;1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas (&Sigma;&middot;p)(&alpha;&middot;p) = p²&gamma;<sup>5</sup> untuk membuktikan hubungan eksak antara helisitas dan kiralitas pada limit E &gt;&gt; m. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung deviasi kiralitas-helisitas orde (m/E)² untuk elektron berenergi E = 50 MeV (m<sub>e</sub> = 0.511 MeV). Latihan: jelaskan secara geometris bagaimana boost sepanjang &minus;p membalik tanda helisitas partikel bermassa.</p>
  <h4>Batas Cakupan</h4>
  <p>Diskusi lebih dalam tentang medan Weyl m = 0 disediakan khusus di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.A dan 1.D. Dipakai di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan helisitas dan kiralitas untuk elektron bermassa; keduanya hanya identik pada limit tak bermassa atau E &rarr; &infin;.</p>
  </details>
  <details>
  <summary><h3>C. Operator Spin Kovarian Pauli-Lubanski dan Vektor Polarisasi s<sup>&mu;</sup></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan arah spin empat-vektor s<sup>&mu;</sup> yang terdefinisi kovarian untuk partikel bermassa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi s<sup>&mu;</sup> dalam kerangka diam (0, n&#x302;) dan transformasi Lorentz ke momentum p.</li>
    <li>Syarat ortogonalitas s&middot;p = 0 dan normalisasi s&middot;s = &minus;1.</li>
    <li>Komutator operator s&#x338;&gamma;<sup>5</sup> dengan p&#x338;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s<sup>&mu;</sup> = (p&middot;n&#x302;/m, n&#x302; + p(p&middot;n&#x302;)/[m(E+m)]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa [p&#x338;, &gamma;<sup>5</sup>s&#x338;] = 0 jika dan hanya jika p&middot;s = 0, sehingga p&#x338; dan &gamma;<sup>5</sup>s&#x338; dapat didiagonalkan serentak. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 3, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan vektor s<sup>&mu;</sup> untuk polarisasi longitudinal (n&#x302; = p&#x302;) dan polarisasi transversal (n&#x302; &perp; p&#x302;). Latihan: buktikan bahwa pada polarisasi longitudinal s<sup>&mu;</sup> &asymp; p<sup>&mu;</sup>/m saat E &gt;&gt; m.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada polarisasi murni; matriks densitas spin campuran disajikan di Subbab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.E. Dasar bagi proyektor kovarian di Subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap s<sup>&mu;</sup> memiliki panjang s² = +1; dalam metrik mostly-minus ia bersifat spacelike (s² = &minus;1).</p>
  </details>
  <details>
  <summary><h3>D. Proyektor Energi dan Proyektor Spin Kovarian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun operator proyeksi 4&times;4 yang menyeleksi satu keadaan energi dan spin tertentu tanpa memilih representasi gamma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyektor energi &Lambda;<sub>&plusmn;</sub>(p) = (&plusmn;p&#x338; + m)/2m.</li>
    <li>Proyektor spin &Sigma;(s) = (1 + &gamma;<sup>5</sup>s&#x338;)/2.</li>
    <li>Komutabilitas [&Lambda;<sub>&plusmn;</sub>, &Sigma;(s)] = 0 dan sifat u(p,s)u&#x304;(p,s) = (p&#x338; + m)(1 + &gamma;<sup>5</sup>s&#x338;)/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Lambda;<sub>&plusmn;</sub>(p) proyektor energi; &Sigma;(s) proyektor spin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi idempotensi &Sigma;(s)² = &Sigma;(s) menggunakan (s&#x338;)² = s² = &minus;I dan {&gamma;<sup>5</sup>, s&#x338;} = 0. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa u(p,s)u&#x304;(p,s) mereduksi ke penjumlahan spin p&#x338; + m bila dijumlahkan atas +s dan &minus;s. Latihan: turunkan formula serupa untuk antipartikel v(p,s)v&#x304;(p,s) = (p&#x338; &minus; m)(1 + &gamma;<sup>5</sup>s&#x338;)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung asimetri hamburan terpolarisasi penuh; berfokus pada konstruksi proyektor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.D dan 4.C. Dipakai di Subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/2 pada proyektor spin atau menghilangkan &gamma;<sup>5</sup>.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Densitas Spin dan Polarisasi Parsial Berkas Fermion</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas proyektor murni menjadi matriks densitas spin untuk berkas elektron terpolarisasi sebagian (derajat polarisasi P &lt; 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Generalisasi s<sup>&mu;</sup> &rarr; P s<sup>&mu;</sup> dengan 0 &le; P &le; 1.</li>
    <li>Hubungan Tr(&rho;) dan normalisasi kovarian berkas.</li>
    <li>Penerapan pada berkas tak terpolarisasi (P = 0) dan berkas murni (P = 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&rho;(p, s) = (p&#x338; + m)(1 + &gamma;<sup>5</sup>s&#x338;)/2 dengan &minus;1 &le; s&middot;s &le; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan &rho; pada komputasi nilai harap operator spin &lang;&gamma;<sup>5</sup>&gamma;<sup>&mu;</sup>&rang; = Tr(&rho;&gamma;<sup>5</sup>&gamma;<sup>&mu;</sup>)/2m = s<sup>&mu;</sup>. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 7, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung derajat polarisasi P jika berkas elektron terdiri dari 70% helisitas positif dan 30% helisitas negatif, lalu tentukan nilai s² = &minus;P². Latihan: buktikan bahwa Tr(&rho;²) &lt; (Tr &rho;)² untuk P &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada polarisasi berkas bebas; depolarisasi oleh medan magnetik eksternal (persamaan BMT) di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4; mengantar ke analisis bilinear Lorentz pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan rata-rata probabilitas klasik pada amplitudo M alih-alih pada |M|².</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konjugasi Dirac, Bilinear Kovarian, dan Arus Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan seluruh 16 bilinear &psi;&#x304;&Gamma;<sub>A</sub>&psi; berdasarkan transformasi Lorentz-nya, membangun identitas Fierz, dan menghubungkannya dengan arus fisis.</p>
  <details>
  <summary><h3>A. Skalar (S), Pseudoskalar (P), dan Sifat Transformasi Lorentz-nya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hukum transformasi &psi;&#x304;&psi; dan i&psi;&#x304;&gamma;<sup>5</sup>&psi; di bawah transformasi Lorentz proper dan improper.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skalar S = &psi;&#x304;&psi; invarian di bawah SO<sup>+</sup>(1,3) dan paritas.</li>
    <li>Pseudoskalar P = i&psi;&#x304;&gamma;<sup>5</sup>&psi; invarian di bawah SO<sup>+</sup>(1,3) tetapi berubah tanda di bawah paritas.</li>
    <li>Verifikasi sifat Hermitean masing-masing bilinear (faktor i pada P).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S = &psi;&#x304;&psi;; P = i&psi;&#x304;&gamma;<sup>5</sup>&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan [S<sup>&mu;&nu;</sup>, &gamma;<sup>5</sup>] = 0 untuk memastikan &gamma;<sup>5</sup> komut dengan S(&Lambda;) pada transformasi Lorentz proper. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji sifat Hermitean (i&psi;&#x304;&gamma;<sup>5</sup>&psi;)&dagger; menggunakan (&gamma;<sup>5</sup>)&dagger; = &gamma;<sup>5</sup> dan {&gamma;<sup>0</sup>, &gamma;<sup>5</sup>} = 0. Latihan: identifikasi bagaimana suku massa pseudoskalar im&psi;&#x304;&gamma;<sup>5</sup>&psi; melanggar paritas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat bilinear medan Dirac klasik (c-number); aspek antikomutasi Grassmann ditangani di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.E dan 2.D. Berlanjut ke Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i pada pseudoskalar sehingga bilinear menjadi anti-Hermitean.</p>
  </details>
  <details>
  <summary><h3>B. Arus Vektor (V), Vektor Aksial (A), dan Tensor (T)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hukum transformasi Lorentz untuk empat-vektor V<sup>&mu;</sup>, vektor aksial A<sup>&mu;</sup>, dan tensor antisimetrik T<sup>&mu;&nu;</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>V<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>&mu;</sup>&psi; dan A<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>&psi;.</li>
    <li>Tensor T<sup>&mu;&nu;</sup> = &psi;&#x304;&sigma;<sup>&mu;&nu;</sup>&psi; dengan 6 komponen independen.</li>
    <li>Kombinasi kiral V &minus; A = &psi;&#x304;&gamma;<sup>&mu;</sup>(1 &minus; &gamma;<sup>5</sup>)&psi; sebagai pengantar historis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V<sup>&mu;</sup> arus vektor; A<sup>&mu;</sup> arus aksial; T<sup>&mu;&nu;</sup> tensor medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan S<sup>&minus;1</sup>&gamma;<sup>&mu;</sup>S = &Lambda;<sup>&mu;</sup><sub>&nu;</sub>&gamma;<sup>&nu;</sup> dan S<sup>&minus;1</sup>&gamma;<sup>5</sup>S = (det &Lambda;)&gamma;<sup>5</sup> untuk menurunkan transformasi umum kelima kelas bilinear. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa komponen T<sup>0i</sup> dan T<sup>ij</sup> bertransformasi persis seperti medan listrik E<sub>i</sub> dan medan magnetik B<sub>i</sub>. Latihan: periksa Hermitisitas A<sup>&mu;</sup> dan T<sup>&mu;&nu;</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan bentuk bilinear V &minus; A secara struktural; tidak membahas interaksi elektrolemah (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A. Dipakai di Bab 10 dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis A<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>5</sup>&gamma;<sup>&mu;</sup>&psi; tanpa memperhatikan tanda minus akibat antikomutasi {&gamma;<sup>&mu;</sup>, &gamma;<sup>5</sup>} = 0.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Konservasi Arus Vektor dan Arus Aksial (PCAC Klasik)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan divergensi empat-vektor &#x2202;<sub>&mu;</sub>V<sup>&mu;</sup> dan &#x2202;<sub>&mu;</sub>A<sup>&mu;</sup> langsung dari persamaan Dirac bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&#x2202;<sub>&mu;</sub>(&psi;&#x304;&gamma;<sup>&mu;</sup>&psi;) = 0 berlaku untuk sembarang massa m.</li>
    <li>&#x2202;<sub>&mu;</sub>(&psi;&#x304;&gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>&psi;) = 2im&psi;&#x304;&gamma;<sup>5</sup>&psi;.</li>
    <li>Munculnya simetri kiral klasik pada limit m &rarr; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&#x2202;<sub>&mu;</sub>V<sup>&mu;</sup> = 0; &#x2202;<sub>&mu;</sub>A<sup>&mu;</sup> = 2im&psi;&#x304;&gamma;<sup>5</sup>&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan i&#x2202;&#x338;&psi; = m&psi; dan &minus;i&#x2202;<sub>&mu;</sub>&psi;&#x304;&gamma;<sup>&mu;</sup> = m&psi;&#x304; ke dalam ekspansi aturan rantai &#x2202;<sub>&mu;</sub>(&psi;&#x304;&gamma;<sup>&mu;</sup>&gamma;<sup>5</sup>&psi;). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi divergensi arus aksial untuk elektron bebas dan cek konsistensi dimensi satuan: [&#x2202;<sub>&mu;</sub>A<sup>&mu;</sup>] = M<sup>4</sup> = [m][&psi;&#x304;&gamma;<sup>5</sup>&psi;]. Latihan: tunjukkan bahwa bila massa m = 0, kedua arus kiri dan kanan j<sub>L</sub><sup>&mu;</sup> dan j<sub>R</sub><sup>&mu;</sup> terkonservasi terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anomali kiral kuantum Adler-Bell-Jackiw yang muncul pada tingkat satu-loop.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.F dan 5.B. Jembatan ke Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka divergensi arus aksial tetap nol untuk fermion bermassa; massa mencampur komponen kiri dan kanan.</p>
  </details>
  <details>
  <summary><h3>D. Identitas Fierz untuk Penyusunan Ulang Produk Empat Spinor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kaidah Fierz yang memungkinkan pertukaran indeks spinor pada produk dua bilinear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi kelengkapan basis 16 matriks Dirac.</li>
    <li>Bentuk matriks Fierz untuk spinor komutatif (c-number) vs antikomutatif (Grassmann).</li>
    <li>Kasus khusus V &minus; A yang invarian di bawah penyusunan ulang Fierz.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(&psi;&#x304;<sub>1</sub>&Gamma;<sub>A</sub>&psi;<sub>2</sub>)(&psi;&#x304;<sub>3</sub>&Gamma;<sub>B</sub>&psi;<sub>4</sub>) = &Sigma;<sub>C,D</sub> C<sub>AB</sub><sup>CD</sup> (&psi;&#x304;<sub>1</sub>&Gamma;<sub>C</sub>&psi;<sub>4</sub>)(&psi;&#x304;<sub>3</sub>&Gamma;<sub>D</sub>&psi;<sub>2</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi kelengkapan &delta;<sub>ij</sub>&delta;<sub>kl</sub> = (1/4)&Sigma;<sub>A</sub> (&Gamma;<sub>A</sub>)<sub>il</sub>(&Gamma;<sup>A</sup>)<sub>kj</sub> untuk memperoleh koefisien Fierz secara sistematis. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 49, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji identitas Fierz pada kombinasi V &minus; A untuk membuktikan bahwa (&psi;&#x304;<sub>1</sub>&gamma;<sup>&mu;</sup>P<sub>L</sub>&psi;<sub>2</sub>)(&psi;&#x304;<sub>3</sub>&gamma;<sub>&mu;</sub>P<sub>L</sub>&psi;<sub>4</sub>) = +(&psi;&#x304;<sub>1</sub>&gamma;<sup>&mu;</sup>P<sub>L</sub>&psi;<sub>4</sub>)(&psi;&#x304;<sub>3</sub>&gamma;<sub>&mu;</sub>P<sub>L</sub>&psi;<sub>2</sub>) untuk fermion Grassmann. Latihan: periksa tanda relatif untuk spinor c-number.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada identitas aljabar; penerapan fenomenologi peluruhan muon ada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.E dan 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembalikan tanda minus ketika menukar dua medan fermion antikomutatif (Grassmann).</p>
  </details>
  <details>
  <summary><h3>E. Arus Muatan, Energi, dan Komparasi Klein-Gordon vs Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan struktur arus konservasi, rapat energi, dan kepositifan pada medan skalar kompleks versus medan spinor Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan j<sup>0</sup><sub>KG</sub> (bisa negatif) versus j<sup>0</sup><sub>Dirac</sub> = &psi;&dagger;&psi; &ge; 0.</li>
    <li>Perbandingan rapat energi H<sub>KG</sub> &ge; 0 versus H<sub>Dirac</sub> (bisa negatif secara klasik).</li>
    <li>Petunjuk mendalam menuju kuantisasi kedua (bab 6 dan 14–15).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sup>00</sup><sub>KG</sub> &ge; 0; j<sup>0</sup><sub>Dirac</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan tanda definit positif antara medan Klein-Gordon dan Dirac sebelum kuantisasi kanonik. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 1, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara eksplisit bahwa untuk superposisi dua gelombang datar u(p) dan v(p), rapat muatan j<sup>0</sup> tetap positif sementara nilai harap H bisa bernilai negatif. Latihan: jelaskan mengapa kedua sifat itu memaksa antikomutasi pada Dirac dan komutasi pada Klein-Gordon.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat perbandingan tingkat klasik/satu-partikel; bukti kuantum penuh ada di Bab 15 dan 16.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5; penghubung langsung ke Bab 6 tentang solusi energi negatif dan prediksi positron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa masalah energi negatif Dirac telah selesai hanya karena rapat probabilitasnya positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Solusi Energi Negatif, Laut Dirac, dan Prediksi Positron</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas spektrum energi negatif persamaan Dirac, interpretasi historis laut Dirac, kelahiran konsep antipartikel positron, serta transisi menuju interpretasi teori medan kuantum.</p>
  <details>
  <summary><h3>A. Asal-Usul Spektrum E = &plusmn;&radic;(p² + m²) dan Masalah Kestabilan Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa energi tak terbatas ke bawah menimbulkan bencana radiasi bagi elektron dalam interpretasi satu-partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah energi 2mc² = 1.022 MeV antara pita positif dan pita negatif.</li>
    <li>Ketidakstabilan atom hidrogen bila elektron dapat bertransisi ke keadaan E &lt; &minus;mc².</li>
    <li>Mengapa solusi energi negatif tidak dapat dibuang begitu saja (tidak lengkapnya basis Hilbert).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>&plusmn;</sub>(p) = &plusmn;&radic;(p²c² + m²c⁴); 2m<sub>e</sub>c² = 1.022 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kelengkapan fungsi eigen H<sub>Dirac</sub> dan buktikan bahwa membuang cabang negatif menghilangkan kelengkapan sehingga paket gelombang lokal mustahil direpresentasikan. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 5, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi foton minimum untuk eksitasi lintas celah 2m<sub>e</sub>c² = 1.022 MeV beserta panjang gelombangnya &lambda; = hc/(2m<sub>e</sub>c²) &asymp; 1.213 pm (setengah panjang gelombang Compton). Latihan: verifikasi bahwa paket gelombang Gaussian awal murni energi positif mengembangkan komponen energi negatif saat berevolusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan masalah fisik; solusi medan penuh disajikan di Bab 14–15.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3.A. Mengantar ke hipotesis laut Dirac di Subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi energi negatif sekadar artefak matematis seperti solusi akar kuadrat dalam fisika klasik.</p>
  </details>
  <details>
  <summary><h3>B. Hipotesis Laut Dirac dan Prinsip Larangan Pauli</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan usulan Dirac (1930) bahwa keadaan vakum adalah kondisi seluruh tingkat energi negatif terisi penuh oleh elektron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian seluruh pita E &le; &minus;mc² mencegah jatuhnya elektron energi positif.</li>
    <li>Peran kunci prinsip larangan Pauli khusus fermion.</li>
    <li>Lubang (hole) sebagai ketiadaan elektron bermuatan &minus;e dan berenergi &minus;E.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>lubang</sub> = &minus;(&minus;e) = +e; E<sub>lubang</sub> = &minus;(&minus;E) = +E &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis neraca muatan, momentum, dan energi saat satu elektron berpindah dari keadaan negatif (E<sub>&minus;</sub>, p<sub>&minus;</sub>) ke keadaan positif (E<sub>+</sub>, p<sub>+</sub>). Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 1, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa momentum lubang adalah p<sub>lubang</sub> = &minus;p<sub>&minus;</sub> dan spinnya S<sub>lubang</sub> = &minus;S<sub>&minus;</sub>. Latihan: rumuskan hukum kekekalan energi untuk proses penciptaan pasangan &gamma; &rarr; e<sup>&minus;</sup> + e<sup>+</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi laut Dirac hanya berguna secara heuristik untuk fermion; gagal untuk boson skalar (Klein-Gordon).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.A. Berlanjut ke prediksi massa positron pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan argumen laut Dirac untuk menjelaskan antipartikel boson seperti pion bermuatan (&pi;<sup>&plusmn;</sup>).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Lubang Bukan Proton: Prediksi Positron (e<sup>+</sup>)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan revisi Dirac (1931) dari identifikasi awal lubang-proton menuju prediksi partikel baru bermassa sama dengan elektron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Argumentasi Oppenheimer dan Weyl tentang simetri massa elektron dan lubang.</li>
    <li>Ketidakstabilan atom hidrogen bila proton adalah lubang elektron.</li>
    <li>Prediksi massa m<sub>e+</sub> = m<sub>e&minus;</sub> = 0.511 MeV/c² dan muatan +e.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m<sub>e+</sub> = m<sub>e&minus;</sub> = 9.109&times;10<sup>&minus;31</sup> kg; q<sub>e+</sub> = +1.602&times;10<sup>&minus;19</sup> C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau alasan simetri muatan-massa bahwa interaksi elektromagnetik tidak membedakan massa lubang dari massa elektron. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 5, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi ambang penciptaan pasangan e<sup>&minus;</sup>e<sup>+</sup> oleh foton di medan inti berat (&asymp; 2m<sub>e</sub>c² = 1.022 MeV) dan energi foton pada anihilasi e<sup>&minus;</sup> + e<sup>+</sup> &rarr; 2&gamma; (511 keV per foton). Latihan: mengapa proses e<sup>&minus;</sup> + e<sup>+</sup> &rarr; 1&gamma; di ruang hampa dilarang oleh kekekalan energi-momentum?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian detektor kamar kabut Carl Anderson dibahas di Bab 20.A.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.B. Terhubung ke teori konjugasi muatan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan proton sebagai antipartikel elektron, padahal antipartikel proton adalah antiproton.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Feynman–Stückelberg: Antipartikel Bergerak Mundur dalam Waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan interpretasi ruang-waktu di mana amplitudo energi negatif dibaca sebagai propagasi antipartikel maju dalam waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan matematis exp(&minus;i(&minus;E)(&minus;t)) = exp(&minus;iEt).</li>
    <li>Pembalikan arah arus muatan dan empat-momentum pada simpul interaksi.</li>
    <li>Keunggulan interpretasi ini dibandingkan laut Dirac karena berlaku pula untuk boson.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>e<sup>+ip&middot;x</sup> = e<sup>&minus;i(&minus;p)&middot;x</sup>; interpretasi propagasi kausal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan diagram ruang-waktu penyerapan elektron berenergi negatif dengan emisi positron berenergi positif. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara eksplisit bahwa muatan listrik yang mengalir masuk dalam satu arah dengan muatan &minus;e setara dengan muatan +e mengalir ke arah sebaliknya. Latihan: tuliskan syarat kekekalan empat-momentum pada simpul penciptaan pasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat interpretasi kinematis dan propagasi; mekanisme operator penciptaan-pemusnahan dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.C. Mengantar ke propagator Feynman di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan frasa bergerak mundur dalam waktu secara harfiah sebagai pelanggaran kausalitas makroskopik.</p>
  </details>
  <details>
  <summary><h3>E. Kritik terhadap Laut Dirac dan Kebutuhan Formalisme Teori Medan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kelemahan konseptual laut Dirac yang mendorong peralihan menuju kuantisasi medan kanonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Muatan vakum dan rapat energi vakum yang tak hingga negatif.</li>
    <li>Ketidakmampuan menangani penciptaan-pemusnahan boson.</li>
    <li>Penyelesaian elegan oleh normal ordering operator medan fermionik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&langle;0|H|0&rang;<sub>laut</sub> = &minus;&Sigma;<sub>p,s</sub> E<sub>p</sub> &rarr; &minus;&infin;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi argumen konseptual mengapa QFT memperlakukan partikel dan antipartikel secara simetris tanpa perlu lautan partikel tak terhingga. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 1, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rapat energi vakum terpotong hingga cutoff momentum &Lambda; = m<sub>e</sub>c menggunakan integral ruang momentum &minus;2&int;d³p/(2&pi;)³ E<sub>p</sub>. Latihan: bandingkan struktur simetri vakum pada laut Dirac versus normal ordering QFT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstanta kosmologi atau energi gelap secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup transisi teoretis; langsung dijawab di Bab 14 dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi vakum laut Dirac memiliki nilai terhingga tanpa regularisasi cutoff.</p>
  </details>
  <details>
  <summary><h3>F. Penciptaan Pasangan dan Anihilasi pada Skala Energi Ambang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguantifikasi kinematika relativistik proses penciptaan pasangan dan anihilasi dua foton sebagai bukti eksistensi positron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ambang energi foton di sekitar inti diam.</li>
    <li>Energi ambang penciptaan pasangan pada tumbukan elektron-elektron e<sup>&minus;</sup> + e<sup>&minus;</sup> &rarr; 3e<sup>&minus;</sup> + e<sup>+</sup>.</li>
    <li>Sudut pancar dua foton pada anihilasi positronium parahidro (180&deg;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s = (p<sub>1</sub> + p<sub>2</sub>)² &ge; (4m<sub>e</sub>)² untuk tumbukan e<sup>&minus;</sup>e<sup>&minus;</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invarian Mandelstam s dalam kerangka laboratorium dan kerangka pusat massa untuk menurunkan energi ambang E<sub>lab</sub>. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 5, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi ambang kinetik elektron proyektil pada target elektron diam untuk memproduksi satu pasangan e<sup>&minus;</sup>e<sup>+</sup>: E<sub>tot</sub> = 7m<sub>e</sub>c² = 3.577 MeV, K = 6m<sub>e</sub>c² = 3.066 MeV. Latihan: hitung energi foton masing-masing pada anihilasi positron diam menjadi dua foton kolinear.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat kinematika dan ambang energi; perhitungan penampang lintang Klein-Nishina dan Bhabha berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 6.C ke observasi eksperimen Bab 20.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi ambang penciptaan pasangan pada target elektron diam hanya 2m<sub>e</sub>c² (mengabaikan kekekalan momentum).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Batas Non-Relativistik, Persamaan Pauli, dan Faktor g Elektron</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan mekanika kuantum non-relativistik dari persamaan Dirac menggunakan pemisahan komponen besar–kecil dan transformasi Foldy–Wouthuysen.</p>
  <details>
  <summary><h3>A. Pemisahan Komponen Besar (&phi;) dan Komponen Kecil (&chi;)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah spinor empat komponen menjadi dua spinor Pauli dalam representasi Dirac untuk mengekstrak limit v/c &lt;&lt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk matriks blok persamaan Dirac dengan potensial elektrostatik e&Phi; dan vektor A.</li>
    <li>Substitusi &psi; = e<sup>&minus;imt</sup>(&phi;, &chi;)<sup>T</sup> untuk memisahkan energi diam mc².</li>
    <li>Aproksimasi komponen kecil &chi; &asymp; (&sigma;&middot;&pi;)/(2m) &phi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&pi; = p &minus; eA momentum kinetik; &phi; komponen besar, &chi; komponen kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi &chi; dari pasangan persamaan kopel dan simpan suku orde v²/c² untuk menghasilkan persamaan Schrödinger-Pauli. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 1, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio |&chi;|&sup2;/|&phi;|&sup2; &asymp; (v/2c)² untuk elektron dalam keadaan dasar atom hidrogen (v/c &asymp; &alpha; &asymp; 1/137), yaitu sekitar 1.3&times;10<sup>&minus;5</sup>. Latihan: tuliskan syarat agar aproksimasi energi E &minus; mc² &minus; e&Phi; &lt;&lt; 2mc² tetap valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat hingga orde (v/c)²; perbaikan orde lebih tinggi membutuhkan transformasi sistematis Subbab 7.C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.C. Langsung mengantar ke Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan komponen kecil &chi; sebelum menurunkannya secara aljabar sehingga suku energi kinetik p²/2m hilang.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Pauli dan Prediksi Eksak Faktor g = 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan suku interaksi Zeeman spin-magnetik dari kuadrat operator (&sigma;&middot;&pi;)² dan membuktikan nilai g = 2 secara otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Pauli (&sigma;&middot;&pi;)² = &pi;² &minus; e&sigma;&middot;B.</li>
    <li>Ekstraksi momen magnetik intrinsik &mu;<sub>S</sub> = g (e/2m) S.</li>
    <li>Perbandingan rasio giromagnetik spin (g<sub>s</sub> = 2) versus orbital (g<sub>L</sub> = 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>Pauli</sub> = &pi;²/(2m) + e&Phi; &minus; (e/2m)&sigma;&middot;B; &mu;<sub>B</sub> = e&hbar;/(2m<sub>e</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan [&pi;<sub>i</sub>, &pi;<sub>j</sub>] = ie&epsilon;<sub>ijk</sub>B<sub>k</sub> untuk membuktikan suku silang (&sigma;&middot;&pi;)² = &pi;² &minus; e&sigma;&middot;B. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung magneton Bohr &mu;<sub>B</sub> = 9.274&times;10<sup>&minus;24</sup> J/T (atau 5.788&times;10<sup>&minus;5</sup> eV/T) dan pemisahan energi Zeeman untuk elektron dalam medan B = 1.0 T (&Delta;E = 2&mu;<sub>B</sub>B = 1.158&times;10<sup>&minus;4</sup> eV). Latihan: verifikasi bahwa konvensi muatan elektron q = &minus;e memberi tanda &mu;<sub>S</sub> berlawanan dengan S.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi anomali QED (g &minus; 2)/2 &asymp; 0.0011614 yang memerlukan perhitungan simpul satu-loop.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A dan 3.E. Diperluas di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor i pada komutator [&pi;<sub>i</sub>, &pi;<sub>j</sub>] sehingga kehilangan suku &minus;e&sigma;&middot;B.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Foldy–Wouthuysen (FW) Sistematis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun transformasi uniter orde demi orde untuk memisahkan komponen energi positif dan negatif secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan operator menjadi bagian genap (even, komut dengan &beta;) dan ganjil (odd, antikomut dengan &beta;).</li>
    <li>Generator transformasi S<sub>FW</sub> = &minus;i&beta;O/(2m).</li>
    <li>Hasil H<sub>FW</sub> hingga orde 1/m³ mencakup koreksi relativistik, spin-orbit, dan Darwin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>FW</sub> = e<sup>iS</sup>(H &minus; i&#x2202;<sub>t</sub>)e<sup>&minus;iS</sup>; O = &alpha;&middot;&pi; operator ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan ekspansi Baker-Campbell-Hausdorff (BCH) hingga orde kedua pada H = &beta;m + E + O untuk menghilangkan operator ganjil O hingga orde 1/m². Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 4, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi suku koreksi massa relativistik &minus;p⁴/(8m³) dari ekspansi &beta;&radic;(m² + p²). Latihan: verifikasi bahwa semua suku ganjil hingga orde 1/m terhapus setelah transformasi FW pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan ekspansi hingga orde 1/m²; konvergensi pada medan sangat kuat (Z&alpha; &sim; 1) terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A. Mengantar ke interpretasi Darwin di Subbab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan tanda komutator pada ekspansi BCH e<sup>iS</sup>He<sup>&minus;iS</sup> sehingga menghasilkan koefisien Darwin yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Suku Darwin dan Efek Fluktuasi Posisi Zitterbewegung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginterpretasikan suku Darwin secara fisik sebagai pengaburan posisi elektron pada skala panjang gelombang Compton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi suku Darwin H<sub>Darwin</sub> = (e&hbar;²/8m²c²)&nabla;²&Phi;.</li>
    <li>Makna fisis bahwa hanya orbital s (&ell; = 0) dengan |&psi;(0)|² &ne; 0 yang terdampak potensial Coulomb.</li>
    <li>Kaitan langsung antara skala pengaburan &delta;r &sim; &hbar;/(mc) dan osilasi cepat Zitterbewegung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>D</sub> = (1/8m²)&nabla;&middot;(&minus;eE) = (e/8m²)&rho;<sub>eksternal</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan potensial V(r + &delta;r) hingga orde kedua dan ambil rata-rata isotropik &lang;&delta;r<sub>i</sub>&delta;r<sub>j</sub>&rang; = (1/3)&delta;<sub>ij</sub>&lang;&delta;r²&rang; dengan &radic;&lang;&delta;r²&rang; &sim; &hbar;/(mc). Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 4, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pergeseran energi Darwin pada tingkat 2s atom hidrogen menggunakan |&psi;<sub>2s</sub>(0)|² = 1/(8&pi;a<sub>0</sub>³), menghasilkan &Delta;E<sub>D</sub> = +m&alpha;⁴c²/16 &asymp; +4.53&times;10<sup>&minus;5</sup> eV. Latihan: buktikan bahwa &Delta;E<sub>D</sub> = 0 untuk orbital 2p.</p>
  <h4>Batas Cakupan</h4>
  <p>Pergeseran Lamb (yang memisahkan 2s<sub>1/2</sub> dari 2p<sub>1/2</sub>) merupakan efek QED radiatif di luar suku Darwin Dirac.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.C. Terhubung ke Bab 9.B dan Bab 20.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan suku Darwin pada orbital p atau d padahal fungsi gelombangnya lenyap di titik asal.</p>
  </details>
  <details>
  <summary><h3>E. Normalisasi Ulang Fungsi Gelombang Non-Relativistik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan perlunya renormalisasi spinor besar &phi;<sub>NR</sub> = (1 + p²/8m²)&phi; agar norma non-relativistik tetap terjaga hingga orde v²/c².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat konservasi norma &int;d³x (&phi;&dagger;&phi; + &chi;&dagger;&chi;) = 1.</li>
    <li>Substitusi &chi; &asymp; (&sigma;&middot;p/2m)&phi; ke dalam integral norma.</li>
    <li>Hubungan langsung renormalisasi ini dengan kemunculan suku Darwin dalam penurunan langsung tanpa FW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&phi;<sub>NR</sub> = &radic;(1 + p²/4m²)&phi; &asymp; (1 + p²/8m²)&phi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa Hamiltonian efektif bagi &phi;<sub>NR</sub> bersifat Hermitean dengan mengevaluasi (1 &minus; p²/8m²) H<sub>eff</sub> (1 &minus; p²/8m²) hingga orde 1/m². Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa transformasi &phi; &rarr; &phi;<sub>NR</sub> memunculkan koefisien tepat 1/8 pada suku Darwin (bukan 1/4). Latihan: uji bahwa operator momen sudut total J = L + S tetap komut dengan H<sub>eff</sub> setelah renormalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku orde 1/m⁴; memadai untuk struktur halus atom hidrogen.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7; mengantar ke interaksi elektromagnetik umum di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &phi; (komponen besar mentah) sudah ternormalisasi sendiri hingga orde v²/c².</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kopling Elektromagnetik Minimal dan Interaksi Spin-Orbit</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan prinsip kopling minimal invarian gauge U(1) pada persamaan Dirac serta menurunkan suku kopling spin-orbit dan kopling ke medan magnetik seragam.</p>
  <details>
  <summary><h3>A. Invariansi Gauge Lokal U(1) dan Turunan Kovarian D<sub>&mu;</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menuntut simetri fase lokal &psi;(x) &rarr; e<sup>i&alpha;(x)</sup>&psi;(x) secara otomatis menuntut kehadiran potensial empat-vektor A<sub>&mu;</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi gauge lokal &psi;&prime; = e<sup>iq&alpha;(x)</sup>&psi; dan A&prime;<sub>&mu;</sub> = A<sub>&mu;</sub> &minus; &#x2202;<sub>&mu;</sub>&alpha;(x).</li>
    <li>Definisi turunan kovarian D<sub>&mu;</sub> = &#x2202;<sub>&mu;</sub> + iqA<sub>&mu;</sub>.</li>
    <li>Bukti bahwa persamaan Dirac terkopel (iD&#x338; &minus; m)&psi; = 0 invarian gauge.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D<sub>&mu;</sub> = &#x2202;<sub>&mu;</sub> + iqA<sub>&mu;</sub>; [D<sub>&mu;</sub>, D<sub>&nu;</sub>] = iqF<sub>&mu;&nu;</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi D<sub>&mu;</sub>(e<sup>iq&alpha;(x)</sup>&psi;) dan verifikasi pembatalan suku turunan &#x2202;<sub>&mu;</sub>&alpha; oleh pergeseran gauge A<sub>&mu;</sub>. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 4, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan identitas komutator [D<sub>&mu;</sub>, D<sub>&nu;</sub>]&psi; = iqF<sub>&mu;&nu;</sub>&psi; dengan F<sub>&mu;&nu;</sub> = &#x2202;<sub>&mu;</sub>A<sub>&nu;</sub> &minus; &#x2202;<sub>&nu;</sub>A<sub>&mu;</sub>. Latihan: tuliskan Lagrangian Dirac terkopel minimal dan verifikasi Hermitisitasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gauge Abelian U(1); gauge non-Abelian SU(2)&times;U(1) elektrolemah dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5.B dan 7.B. Mengantar ke Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda antara qA<sub>&mu;</sub> dan konvensi muatan elektron (q = &minus;e vs +e) tanpa konsistensi di seluruh persamaan.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Dirac Kuadrat (Second-Order Dirac Equation) dalam Medan Eksternal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuadratkan operator Dirac terkopel untuk menampilkan kopling langsung momen magnetik ke tensor medan F<sub>&mu;&nu;</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi operator (iD&#x338; + m)(iD&#x338; &minus; m)&psi; = 0.</li>
    <li>Identitas &gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup> = &eta;<sup>&mu;&nu;</sup> &minus; i&sigma;<sup>&mu;&nu;</sup>.</li>
    <li>Bentuk kovarian [D<sub>&mu;</sub>D<sup>&mu;</sup> + m² &minus; (q/2)&sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub>]&psi; = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub> = 2(i&alpha;&middot;E &minus; &Sigma;&middot;B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan D&#x338;D&#x338; = &gamma;<sup>&mu;</sup>&gamma;<sup>&nu;</sup>D<sub>&mu;</sub>D<sub>&nu;</sub> menggunakan bagian simetrik dan antisimetrik untuk memunculkan suku Pauli (q/2)&sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub>. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub> dalam bentuk vektor E dan B dan verifikasi kemunculan suku magnetik q&Sigma;&middot;B. Latihan: jelaskan makna suku imajiner iq&alpha;&middot;E pada persamaan orde kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur aljabar medan eksternal klasik; tidak mengkuantisasi medan foton A<sub>&mu;</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A. Dipakai langsung untuk tingkat Landau di Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/2 dalam kontraksi &sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub> sehingga menghasilkan g = 4 alih-alih g = 2.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi Spin-Orbit dan Kemunculan Otomatis Faktor Thomas 1/2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana persamaan Dirac menghasilkan suku spin-orbit dengan koefisien eksak tanpa perlu menambahkan presesi Thomas secara manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk H<sub>SO</sub> = (1/2m²r)(dV/dr) L&middot;S.</li>
    <li>Perbandingan dengan estimasi naif non-relativistik yang meleset faktor 2.</li>
    <li>Pemisahan energi struktur halus 2p<sub>3/2</sub> dan 2p<sub>1/2</sub> pada atom hidrogen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L&middot;S = (1/2)[j(j+1) &minus; &ell;(&ell;+1) &minus; 3/4]&hbar;².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak suku spin-orbit dari hasil FW Subbab 7.C pada potensial sentral spheris V(r) = e&Phi;(r) di mana E = &minus;(r&#x302;/e)dV/dr. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 4, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pemisahan struktur halus doublet 2p<sub>3/2</sub> &minus; 2p<sub>1/2</sub> hidrogen (n = 2, &ell; = 1) menggunakan rumus H<sub>SO</sub> dan bandingkan dengan nilai eksperimen sekitar 4.53&times;10<sup>&minus;5</sup> eV (10.95 GHz). Latihan: verifikasi bahwa H<sub>SO</sub> = 0 untuk keadaan s (&ell; = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aproksimasi medan Coulomb inti statis bermassa tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.C dan 8.B. Terhubung ke spektrum hidrogen eksak Bab 20.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan lagi faktor Thomas 1/2 ke hasil penurunan Dirac, padahal presesi Thomas sudah otomatis termuat di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Landau Relativistik dalam Medan Magnetik Seragam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan spektrum energi eksak elektron Dirac dalam medan magnetik konstan B = B<sub>0</sub>z&#x302;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan gauge Landau A = (0, B<sub>0</sub>x, 0).</li>
    <li>Spektrum energi E<sub>n,p<sub>z</sub>,&sigma;</sub> = &radic;(m² + p<sub>z</sub>² + |qB<sub>0</sub>|(2n + 1 &minus; &sigma;)).</li>
    <li>Keistimewaan tingkat Landau terendah (n = 0, &sigma; = +1) yang bebas dari B<sub>0</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>n</sub> = &radic;(m² + p<sub>z</sub>² + 2|eB<sub>0</sub>|&nu;), &nu; = 0, 1, 2, ...; B<sub>crit</sub> = m<sub>e</sub>²c³/(e&hbar;) &asymp; 4.41&times;10<sup>9</sup> T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan gauge Landau ke persamaan Dirac kuadrat Subbab 8.B dan petakan koordinat x menjadi osilator harmonik kuantum satu dimensi. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 1, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung medan magnetik kritis Schwinger B<sub>crit</sub> &asymp; 4.41&times;10<sup>9</sup> T di mana energi siklotron &hbar;&omega;<sub>c</sub> menyamai energi diam elektron 0.511 MeV. Latihan: tunjukkan bahwa pada B &lt;&lt; B<sub>crit</sub> dan p<sub>z</sub> = 0, selisih energi tingkat berdekatan mereduksi ke &hbar;&omega;<sub>c</sub> = eB<sub>0</sub>/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas radiasi sinkrotron kuantum ataupun fenomena magnetar secara astrofisika.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka tingkat Landau terendah memiliki energi titik nol &radic;(m² + eB<sub>0</sub>); kopling spin g = 2 tepat membatalkan energi titik nol orbital.</p>
  </details>
  <details>
  <summary><h3>E. Suku Pauli Non-Minimal dan Momen Magnetik Anomali Klasik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan suku momen magnetik anomali fenomenologis &kappa; sebagai ekstensi efektif yang tetap invarian gauge.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interaksi Pauli (&kappa;e/4m)&psi;&#x304;&sigma;<sup>&mu;&nu;</sup>F<sub>&mu;&nu;</sub>&psi;.</li>
    <li>Mengapa suku ini bersifat non-renormalizable (dimensi massa 5).</li>
    <li>Perbandingan elektron (&kappa;<sub>e</sub> &asymp; 0.00116) versus proton (&kappa;<sub>p</sub> &asymp; 1.793).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&mu; = (1 + &kappa;) (e/2m) &sigma;; [L<sub>Pauli</sub>] = M<sup>5</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa invariansi gauge dan Lorentz suku Pauli dan hitung dimensi massa kanonik medan [&psi;] = 3/2 serta [F<sub>&mu;&nu;</sub>] = 2. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 6, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan momen magnetik Dirac murni proton (1.0 &mu;<sub>N</sub>) dengan nilai eksperimen proton (2.793 &mu;<sub>N</sub>) dan neutron (&minus;1.913 &mu;<sub>N</sub>) sebagai bukti komposititas hadron. Latihan: jelaskan mengapa suku Pauli tidak dimasukkan ke Lagrangian dasar elektron QED.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan sifat efektif suku Pauli; perhitungan koreksi &alpha;/(2&pi;) untuk elektron menjadi ranah QED satu-loop.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8; mengantar ke batas validitas satu-partikel di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suku Pauli wajib untuk elektron bebas padahal melanggar renormalizabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Paradoks Klein, Zitterbewegung, dan Kebutuhan Teori Medan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji fenomena dramatis yang mengungkap keruntuhan interpretasi satu-partikel persamaan Dirac ketika berhadapan dengan potensial tajam dan pelokalan skala Compton.</p>
  <details>
  <summary><h3>A. Hamburan pada Tangga Potensial Curam dan Paradoks Klein</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan koefisien refleksi R dan transmisi T untuk elektron Dirac yang menumbuk tangga potensial V<sub>0</sub> &gt; E + mc².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kontinuitas spinor empat komponen di x = 0 (bukan turunannya).</li>
    <li>Parameter r = &radic;[(E &minus; V<sub>0</sub> &minus; m)(E + m) / ((E &minus; V<sub>0</sub> + m)(E &minus; m))].</li>
    <li>Hasil paradoksikal R &gt; 1 dan T &lt; 0 ketika V<sub>0</sub> &gt; E + mc².</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R = ((1 &minus; r)/(1 + r))²; T = 4r/(1 + r)²; memenuhi R + T = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan Dirac di daerah x &lt; 0 (potensial 0) dan x &gt; 0 (potensial V<sub>0</sub>), cocokkan komponen spinor di x = 0, lalu hitung arus probabilitas j<sub>x</sub>. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 3, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi nilai limit R dan T saat V<sub>0</sub> &rarr; &infin; untuk elektron berenergi E = 1.0 MeV (m<sub>e</sub> = 0.511 MeV): r &rarr; &radic;[(E+m)/(E&minus;m)] &asymp; 1.758, R &asymp; 13.3 (bukan 1!). Latihan: buktikan bahwa pada kasus V<sub>0</sub> &gt; E + m, arus transmisi menunjuk ke +x meski kecepatan grup menunjuk ke +x dengan momentum k&prime; negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi numerik efek Schwinger dalam pulsa laser intensitas tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3.B dan 6.A. Berlanjut ke interpretasi QFT Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan syarat kontinuitas turunan &#x2202;<sub>x</sub>&psi; pada persamaan Dirac orde satu.</p>
  </details>
  <details>
  <summary><h3>B. Zitterbewegung: Osilasi Getar Cepat Elektron Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan evolusi Heisenberg operator posisi x(t) untuk menunjukkan osilasi berfrekuensi 2mc²/&hbar; di sekitar gerak seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gerak Heisenberg d&alpha;/dt = i[H, &alpha;] = 2i(p &minus; &alpha;H).</li>
    <li>Solusi operator posisi x(t) = x(0) + (p/H)t + suku osilasi e<sup>&minus;2iHt</sup>.</li>
    <li>Amplitudo getar orde panjang gelombang Compton &lambda;&#x304;<sub>C</sub> = &hbar;/(mc).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&omega;<sub>Z</sub> = 2mc²/&hbar; &asymp; 1.55&times;10<sup>21</sup> rad/s; &lambda;&#x304;<sub>C</sub> = 3.86&times;10<sup>&minus;13</sup> m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan persamaan diferensial operator &alpha;(t) menggunakan antikomutasi {H, &alpha;} = 2p untuk mendapatkan suku eksponensial osilasi secara eksak. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 3, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi &omega;<sub>Z</sub>/(2&pi;) &asymp; 2.47&times;10<sup>20</sup> Hz dan amplitudo &hbar;/(2m<sub>e</sub>c) = 1.93&times;10<sup>&minus;13</sup> m untuk elektron bebas. Latihan: buktikan bahwa suku Zitterbewegung lenyap bila paket gelombang hanya tersusun dari keadaan energi positif murni.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada elektron bebas; analogi Zitterbewegung pada grafena (kecepatan Fermi v<sub>F</sub>) hanya disinggung sebagai catatan perbandingan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.F dan 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Zitterbewegung dapat diamati pada elektron yang dilokalkan dengan paket gelombang energi positif murni.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Paradoks Klein oleh Penciptaan Pasangan Kuantum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana interpretasi teori medan kuantum mengubah R &gt; 1 menjadi bukti penciptaan pasangan e<sup>&minus;</sup>e<sup>+</sup> di tangga potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus datang elektron merangsang emisi terinduksi pasangan di x = 0.</li>
    <li>Positron melayang ke dalam daerah V<sub>0</sub> &gt; E + mc², sementara elektron pantul menambah arus balik.</li>
    <li>Ketiadaan paradoks bila arus ditafsirkan sebagai arus muatan total, bukan probabilitas satu partikel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>j<sub>pantul</sub> = j<sub>datang</sub> + j<sub>pasangan</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan penjelasan satu-partikel versus penjelasan banyak-partikel QED untuk aliran elektron-positron melintasi batas x = 0. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa untuk potensial dengan lebar transisi halus L &gt;&gt; &lambda;&#x304;<sub>C</sub>, laju tunneling pasangan tertekan secara eksponensial seperti exp(&minus;&pi;m²/eE). Latihan: hitung medan listrik kritis Schwinger E<sub>crit</sub> = m<sub>e</sub>²c³/(e&hbar;) &asymp; 1.32&times;10<sup>18</sup> V/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan eksak formula Schwinger satu-loop berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.A dan 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa paradoks Klein menandakan ketidak-konstrusian persamaan Dirac; ia justru memprediksi penciptaan pasangan.</p>
  </details>
  <details>
  <summary><h3>D. Batas Pelokalan Heisenberg dan Kegagalan Konsep Posisi Satu-Partikel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara energetik bahwa melokalkan partikel dalam ruang lebih sempit dari panjang gelombang Compton akan memicu penciptaan pasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpastian momentum &Delta;p &sim; &hbar;/&Delta;x saat &Delta;x &lt; &hbar;/(mc).</li>
    <li>Energi lokalisasi &Delta;E &sim; c&Delta;p &gt; 2mc².</li>
    <li>Implikasi fundamental bahwa mekanika kuantum relativistik satu-partikel tidak konsisten secara umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;x<sub>min</sub> &asymp; &hbar;/(2mc) = &lambda;&#x304;<sub>C</sub>/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan prinsip ketidakpastian Heisenberg bersama hubungan energi-momentum relativistik untuk menentukan batas &Delta;x. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 1, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung panjang gelombang Compton tereduksi untuk elektron (386 fm) dan proton (0.210 fm) untuk membandingkan skala penciptaan pasangan masing-masing. Latihan: hitung energi foton pengukur yang dibutuhkan untuk melokalkan elektron dalam daerah 1 fm.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ini bersifat fisis-konseptual; konstruksi operator posisi Newton-Wigner tidak dibahas panjang lebar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.B dan 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha merumuskan teori elektron relativistik dengan jumlah partikel tetap (konstan N = 1) di bawah interaksi energi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Konseptual: Dari Fungsi Gelombang ke Operator Medan &psi;(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan pergeseran paradigma dari &psi;(x) sebagai amplitudo probabilitas menjadi operator medan kuantum yang menciptakan dan memusnahkan partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa posisi x dan waktu t harus diperlakukan setara sebagai label koordinat, bukan operator.</li>
    <li>Peta konsep: persamaan Dirac menjadi persamaan Euler-Lagrange bagi operator medan.</li>
    <li>Pratinjau struktur Bab 11 (Lagrangian) dan Bab 14 (Kuantisasi Kanonik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi;(x) &rarr; &psi;&#x302;(x) (operator medan spinor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan peran (x, t) dalam mekanika kuantum non-relativistik versus teori medan kuantum relativistik. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 1, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat matriks perbandingan 4 baris (status x, status t, status &psi;, konservasi jumlah partikel) antara persamaan Schrödinger, Dirac satu-partikel, dan QFT Dirac. Latihan: jelaskan mengapa kausalitas mikroskopik akan menggantikan syarat norma positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; perincian teknis dimulai pada Bab 10 dan 11.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9; membuka bagian lanjutan menuju simetri diskret dan teori medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kuantisasi kedua berarti mengkuantisasi dua kali; sebenarnya ia adalah kuantisasi pertama dari medan klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Simetri Diskret: Paritas (P), Konjugasi Muatan (C), dan Pembalikan Waktu (T)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan aksi operator diskret P, C, dan T pada spinor serta bilinear Dirac, dan mengulas implikasi teorema CPT.</p>
  <details>
  <summary><h3>A. Transformasi Paritas (P) pada Spinor dan Bilinear Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks paritas spasial P yang memetakan (t, x) &rarr; (t, &minus;x) dan memverifikasi invariansi persamaan Dirac bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat P<sup>&minus;1</sup>&gamma;<sup>0</sup>P = &gamma;<sup>0</sup> dan P<sup>&minus;1</sup>&gamma;<sup>i</sup>P = &minus;&gamma;<sup>i</sup>.</li>
    <li>Identifikasi solusi P = &eta;<sub>P</sub>&gamma;<sup>0</sup> dengan fase paritas intrinsik |&eta;<sub>P</sub>| = 1.</li>
    <li>Paritas intrinsik berlawanan antara fermion (u) dan antifermion (v): P<sub>e&minus;</sub>P<sub>e+</sub> = &minus;1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi;&prime;(t, &minus;x) = &eta;<sub>P</sub>&gamma;<sup>0</sup>&psi;(t, x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi paritas intrinsik berlawanan dengan mengecek aksi &gamma;<sup>0</sup> pada spinor diam u(0) versus v(0) dalam basis Dirac. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan paritas intrinsik keadaan dasar positronium (L = 0, s = 0, <sup>1</sup>S<sub>0</sub>) yaitu P = (&minus;1)<sup>L+1</sup> = &minus;1. Latihan: buktikan bahwa bilinear &psi;&#x304;&gamma;<sup>&mu;</sup>&psi; bertransformasi sebagai vektor sejati di bawah P.</p>
  <h4>Batas Cakupan</h4>
  <p>Interaksi elektrolemah yang melanggar paritas tidak dibahas (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5.B. Berlanjut ke konjugasi muatan Subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka elektron dan positron memiliki paritas intrinsik yang sama (+1), sehingga salah memprediksi mode peluruhan positronium.</p>
  </details>
  <details>
  <summary><h3>B. Konjugasi Muatan (C) dan Persamaan Dirac Berkonjugasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan matriks konjugasi muatan C yang memetakan solusi elektron bermuatan q menjadi solusi positron bermuatan &minus;q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat C<sup>&minus;1</sup>&gamma;<sup>&mu;</sup>C = &minus;(&gamma;<sup>&mu;</sup>)<sup>T</sup>.</li>
    <li>Konstruksi eksplisit dalam basis Dirac dan Weyl: C = i&gamma;<sup>2</sup>&gamma;<sup>0</sup>.</li>
    <li>Definisi &psi;<sup>c</sup> = C&psi;&#x304;<sup>T</sup> = i&gamma;<sup>2</sup>&psi;* dan sifat involusi (&psi;<sup>c</sup>)<sup>c</sup> = &psi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C = i&gamma;<sup>2</sup>&gamma;<sup>0</sup>; C<sup>T</sup> = &minus;C; C<sup>&minus;1</sup> = C&dagger; = &minus;C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil konjugat kompleks persamaan Dirac terkopel minimal (i&#x2202;<sub>&mu;</sub> &minus; qA<sub>&mu;</sub>)&gamma;<sup>&mu;</sup>&psi; = m&psi; dan kalikan dengan C&gamma;<sup>0</sup> untuk menunjukkan perubahan tanda q &rarr; &minus;q. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 5, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &psi;<sup>c</sup> secara eksplisit pada gelombang datar u(p,s)e<sup>&minus;ip&middot;x</sup> dan buktikan bahwa ia menghasilkan v(p,s)e<sup>+ip&middot;x</sup> (solusi berenergi positif setelah redefinisi). Latihan: verifikasi bahwa dalam basis Majorana C = i&gamma;<sup>0</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk matriks C bergantung pada pilihan representasi gamma, berbeda dengan sifat intrinsiknya.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.C dan 10.A. Penting untuk Majorana Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap C = i&gamma;<sup>2</sup>&gamma;<sup>0</sup> berlaku di semua representasi matriks gamma tanpa memeriksa sifat transpos.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan Waktu (T) dan Sifat Anti-Uniter Operator Wigner</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa operator pembalikan waktu harus bersifat anti-uniter (anti-linear) agar spektrum energi tetap positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan Wigner: bila T uniter, energi E &gt; 0 akan berubah menjadi &minus;E &lt; 0.</li>
    <li>Aksi pada spinor klasik &psi;<sub>T</sub>(t, x) = T<sub>mat</sub>&psi;*(&minus;t, x) dengan T<sub>mat</sub> = i&gamma;<sup>1</sup>&gamma;<sup>3</sup> (basis Dirac).</li>
    <li>Pembalikan momentum p &rarr; &minus;p dan pembalikan spin s &rarr; &minus;s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T<sup>&minus;1</sup>&gamma;<sup>0</sup>*T = &gamma;<sup>0</sup>; T<sup>&minus;1</sup>&gamma;<sup>i</sup>*T = &minus;&gamma;<sup>i</sup>; T² = &minus;I<sub>4</sub> (teorema Kramers).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &psi;<sub>T</sub>(&minus;t, x) ke persamaan Dirac konjugat kompleks dan periksa invariansi ketika A<sup>0</sup> &rarr; A<sup>0</sup> dan A &rarr; &minus;A. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan teorema degenerasi Kramers bahwa untuk setiap sistem fermion dengan jumlah ganjil yang invarian T, seluruh tingkat energi minimal terdegenerasi ganda karena T² = &minus;1. Latihan: uji bagaimana operator &sigma; berubah tanda di bawah T.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelanggaran CP/T dalam sistem kaon atau meson B.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.A dan 10.B. Dipakai di Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan T sebagai operator uniter linear yang mengomutasi dengan bilangan imajiner i.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Transformasi Bilinear Dirac di Bawah P, C, dan T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum tanda perubahan kelima kelas bilinear Lorentz (S, P, V, A, T) di bawah ketiga simetri diskret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi tanda pada indeks waktu (0) versus ruang (i) untuk V<sup>&mu;</sup>, A<sup>&mu;</sup>, dan T<sup>&mu;&nu;</sup>.</li>
    <li>Perbandingan tanda C untuk bilinear medan Grassmann antikomutatif (faktor minus tambahan).</li>
    <li>Verifikasi produk gabungan CPT untuk setiap bilinear.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CPT: S &rarr; +S; P &rarr; +P; V<sup>&mu;</sup> &rarr; &minus;V<sup>&mu;</sup>; A<sup>&mu;</sup> &rarr; &minus;A<sup>&mu;</sup>; T<sup>&mu;&nu;</sup> &rarr; +T<sup>&mu;&nu;</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks tanda lengkap 5&times;4 (kolom: P, C, T, CPT) dengan memperhatikan urutan operator Grassmann ketika menukar &psi;&#x304; dan &psi;. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa invariansi suku kopling elektromagnetik &psi;&#x304;&gamma;<sup>&mu;</sup>&psi;A<sub>&mu;</sub> di bawah P, C, T, dan CPT satu per satu. Latihan: uji mengapa suku massa pseudoskalar im&psi;&#x304;&gamma;<sup>5</sup>&psi; melanggar P dan T tetapi melestarikan C.</p>
  <h4>Batas Cakupan</h4>
  <p>Waspadai perbedaan tanda antara spinor c-number dan operator medan Grassmann pada transformasi C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.B, 10.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor tanda minus akibat antikomutasi medan Grassmann saat menghitung transformasi C pada &psi;&#x304;&gamma;<sup>&mu;</sup>&psi;.</p>
  </details>
  <details>
  <summary><h3>E. Teorema CPT dan Konsekuensinya bagi Elektron–Positron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pernyataan fundamental teorema CPT dalam teori medan lokal invarian Lorentz dan prediksi yang dapat diuji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat teorema CPT: invariansi Lorentz, lokalitas, Hermitisitas Hamiltonian.</li>
    <li>Kesamaan eksak massa, besar muatan, dan waktu hidup antara partikel dan antipartikel.</li>
    <li>Prediksi momen magnetik berlawanan tanda &mu;<sub>e+</sub> = &minus;&mu;<sub>e&minus;</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m<sub>e+</sub> = m<sub>e&minus;</sub>; |g<sub>e+</sub> &minus; g<sub>e&minus;</sub>|/g &lt; 10<sup>&minus;12</sup> (eksperimen perangkap Penning).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan bagaimana kombinasi CPT memetakan setiap suku Lagrangian berindeks Lorentz genap ke dirinya sendiri dengan konstanta kopling konjugat kompleks. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 5, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji bagaimana suku kopling skalar-pseudoskalar (S + iP) bertransformasi di bawah CPT dan simpulkan mengapa massa fermion tetap sama dengan antifermionnya. Latihan: rancang logika mengapa pelanggaran CPT otomatis menghancurkan invariansi Lorentz (teorema Greenberg).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat konsekuensi utama bagi Dirac bebas dan QED; bukti aksiomatis Wightman berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan massa e<sup>&minus;</sup> dan e<sup>+</sup> hanya dilindungi oleh simetri C saja; sebenarnya dilindungi CPT.</p>
  </details>
  <details>
  <summary><h3>F. Aturan Seleksi Peluruhan Positronium dari Simetri C dan P</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan bilangan kuantum C dan P untuk menurunkan jumlah foton yang diizinkan dalam anihilasi positronium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan kuantum C = (&minus;1)<sup>L+S</sup> untuk pasangan fermion-antifermion.</li>
    <li>Bilangan kuantum C = (&minus;1)<sup>n</sup> untuk sistem n foton.</li>
    <li>Aturan seleksi: parapositronium (<sup>1</sup>S<sub>0</sub>) &rarr; 2&gamma;; ortopositronium (<sup>3</sup>S<sub>1</sub>) &rarr; 3&gamma;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C(e<sup>&minus;</sup>e<sup>+</sup>) = (&minus;1)<sup>L+S</sup>; C(n&gamma;) = (&minus;1)<sup>n</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan C dan kekekalan momentum sudut J untuk mengecualikan mode 2&gamma; pada ortopositronium (J = 1). Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 14, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung bilangan kuantum J<sup>PC</sup> untuk <sup>1</sup>S<sub>0</sub> (0<sup>&minus;+</sup>) dan <sup>3</sup>S<sub>1</sub> (1<sup>&minus;&minus;</sup>) dan bandingkan rasio waktu hidup eksitasi keduanya (&tau;<sub>para</sub> &asymp; 125 ps vs &tau;<sub>orto</sub> &asymp; 142 ns). Latihan: verifikasi apakah peluruhan parapositronium ke 3&gamma; diizinkan atau dilarang oleh C.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan argumen simetri; tidak menghitung integral fase tiga-benda untuk laju peluruhan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10; jembatan ke formulasi medan Lagrangian Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan C = (&minus;1)<sup>L</sup> tanpa memperhitungkan faktor spin S dan sifat antikomutasi fermion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Lagrangian Dirac, Teorema Noether, dan Tensor Energi-Momentum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan medan Dirac sebagai sistem medan klasik berbasis aksi Hamilton, menurunkan momentum konjugat, arus Noether, dan tensor energi-momentum.</p>
  <details>
  <summary><h3>A. Kerapatan Lagrangian Dirac, Aksi, dan Analisis Dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun Lagrangian lokal orde pertama yang Hermitean dan invarian Lorentz serta menurunkan persamaan Dirac dari prinsip aksi stasioner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Lagrangian L = &psi;&#x304;(i&gamma;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub> &minus; m)&psi;.</li>
    <li>Variasi independen terhadap &psi;&#x304; dan &psi; (metode Euler-Lagrange).</li>
    <li>Dimensi massa kanonik medan spinor [&psi;] = 3/2 dalam satuan &hbar; = c = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S = &int;d<sup>4</sup>x &psi;&#x304;(i&#x2202;&#x338; &minus; m)&psi;; [&psi;] = M<sup>3/2</sup>; [L] = M<sup>4</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan variasi &delta;S/&delta;&psi;&#x304; = 0 untuk langsung menghasilkan (i&#x2202;&#x338; &minus; m)&psi; = 0, dan variasi &delta;S/&delta;&psi; = 0 untuk menghasilkan persamaan adjoin. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa L<sub>sym</sub> = (i/2)(&psi;&#x304;&#x2202;&#x338;&psi; &minus; (&#x2202;<sub>&mu;</sub>&psi;&#x304;)&gamma;<sup>&mu;</sup>&psi;) &minus; m&psi;&#x304;&psi; benar-benar Hermitean dan hanya berbeda suku divergensi total dari L standar. Latihan: cek dimensi satuan SI dari &int;d³x &psi;&dagger;&psi; = 1 ([&psi;]<sub>SI</sub> = m<sup>&minus;3/2</sup>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Lagrangian bebas; suku interaksi Yukawa dan QED hanya disebut sebatas analisis dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5.A dan kalkulus variasi medan. Mengantar ke Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [&psi;] = M<sup>1</sup> seperti medan skalar Klein-Gordon, akibat menyamakan turunan orde satu dan orde dua.</p>
  </details>
  <details>
  <summary><h3>B. Momentum Konjugat Kanonik dan Kepadatan Hamiltonian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung momentum konjugat &pi; dan membangun kerapatan Hamiltonian klasik untuk persiapan kuantisasi kanonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>&pi; = &#x2202;L/&#x2202;(&#x2202;<sub>0</sub>&psi;) = i&psi;&dagger;.</li>
    <li>Kendala utama (primary constraint) Dirac karena &pi; tidak mengandung kecepatan &#x2202;<sub>0</sub>&psi;.</li>
    <li>Kerapatan Hamiltonian H = &pi;&#x2202;<sub>0</sub>&psi; &minus; L = &psi;&dagger;(&minus;i&alpha;&middot;&nabla; + &beta;m)&psi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&pi;<sub>&alpha;</sub>(x) = i&psi;<sub>&alpha;</sub>&dagger;(x); H = &int;d³x &psi;&#x304;(&minus;i&gamma;&middot;&nabla; + m)&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan persamaan gerak ke dalam transformasi Legendre H = &pi;&psi;&#x307; &minus; L dan verifikasi penyederhanaan terhadap suku turunan waktu. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa momentum konjugat bagi &psi;&dagger; adalah nol dalam Lagrangian tak-simetris, dan cek konsistensi bila menggunakan L<sub>sym</sub>. Latihan: buktikan bahwa H = &psi;&dagger;(&minus;i&alpha;&middot;&nabla; + &beta;m)&psi; bernilai real.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formalisme kendala Dirac-Bergmann penuh untuk gauge non-Abelian.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.A. Dipakai langsung di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menginversi &pi; = i&psi;&dagger; untuk menulis &#x2202;<sub>0</sub>&psi; sebagai fungsi dari &pi;.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Noether untuk Simetri Fase Global U(1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan arus listrik konservasi dan operator muatan total dari invariansi fase global medan Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi infinitesimal &delta;&psi; = &minus;i&alpha;&psi;, &delta;&psi;&#x304; = +i&alpha;&psi;&#x304;.</li>
    <li>Arus Noether j<sup>&mu;</sup> = &psi;&#x304;&gamma;<sup>&mu;</sup>&psi; dan persamaan kontinuitas &#x2202;<sub>&mu;</sub>j<sup>&mu;</sup> = 0.</li>
    <li>Muatan total Q = &int;d³x &psi;&dagger;&psi; (jumlah partikel dikurangi antipartikel setelah kuantisasi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>j<sup>&mu;</sup> = (&#x2202;L/&#x2202;(&#x2202;<sub>&mu;</sub>&psi;))&delta;&psi;; Q = &int;d³x j<sup>0</sup>(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema Noether untuk variasi kontinu &delta;&psi; = &minus;i&alpha;&psi; dan verifikasi dQ/dt = 0 dengan syarat batas medan lenyap di tak hingga spasial. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji simetri kiral global &delta;&psi; = &minus;i&alpha;&gamma;<sup>5</sup>&psi; dan tunjukkan bahwa suku massa &minus;m&psi;&#x304;&psi; memberikan divergensi &minus;2im&psi;&#x304;&gamma;<sup>5</sup>&psi;. Latihan: verifikasi hasil yang sama cocok dengan Subbab 5.C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tingkat klasik; efek anomali kuantum dibahas di kursus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.A dan 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan &psi; dan &psi;&#x304; dengan tanda fase yang sama saat menghitung variasi simetri global.</p>
  </details>
  <details>
  <summary><h3>D. Tensor Energi-Momentum Kanonik dan Simetrisasi Belinfante</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tensor energi-momentum dari invariansi translasi ruang-waktu dan memperbaikinya menjadi simetrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tensor kanonik T<sup>&mu;&nu;</sup> = i&psi;&#x304;&gamma;<sup>&mu;</sup>&#x2202;<sup>&nu;</sup>&psi; &minus; &eta;<sup>&mu;&nu;</sup>L.</li>
    <li>Ketidaksimetrian T<sup>&mu;&nu;</sup> karena spin intrinsik medan Dirac.</li>
    <li>Prosedur Belinfante untuk memperoleh tensor simetrik T<sub>B</sub><sup>&mu;&nu;</sup> = (i/4)[&psi;&#x304;&gamma;<sup>&mu;</sup>&#x2202;<sup>&nu;</sup>&psi; + &psi;&#x304;&gamma;<sup>&nu;</sup>&#x2202;<sup>&mu;</sup>&psi; &minus; c.c.].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P<sup>&mu;</sup> = &int;d³x T<sup>0&mu;</sup>; T<sup>0i</sup> = i&psi;&dagger;&#x2202;<sup>i</sup>&psi; = &psi;&dagger;(&minus;i&nabla;<sub>i</sub>)&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan T<sup>&mu;&nu;</sup> dari invariansi translasi x<sup>&mu;</sup> &rarr; x<sup>&mu;</sup> + a<sup>&mu;</sup> dan tambahkan divergensi superpotensial Belinfante untuk mensimetrikannya tanpa mengubah P<sup>&mu;</sup>. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 7, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi komponen T<sup>00</sup> dan T<sup>0i</sup> untuk gelombang datar u(p)e<sup>&minus;ip&middot;x</sup> dan verifikasi bahwa T<sup>00</sup> = 2E<sub>p</sub>² dan T<sup>0i</sup> = 2E<sub>p</sub>p<sup>i</sup>. Latihan: buktikan bahwa untuk v(p)e<sup>+ip&middot;x</sup>, T<sup>00</sup> bernilai negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling medan spinor ke kelengkungan gravitasi (vielbein/tetrad).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.B. Terhubung ke operator momentum di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka tensor kanonik T<sup>&mu;&nu;</sup> otomatis simetrik seperti pada medan skalar Klein-Gordon.</p>
  </details>
  <details>
  <summary><h3>E. Arus Momentum Sudut Noether (Orbital + Spin)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pemisahan alami generator Lorentz menjadi bagian orbital dan bagian spin dari teorema Noether.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi total &delta;&psi; = &minus;(i/2)&omega;<sub>&mu;&nu;</sub>[i(x<sup>&mu;</sup>&#x2202;<sup>&nu;</sup> &minus; x<sup>&nu;</sup>&#x2202;<sup>&mu;</sup>) + S<sup>&mu;&nu;</sup>]&psi;.</li>
    <li>Arus momentum sudut J<sup>&mu;&rho;&sigma;</sup> = x<sup>&rho;</sup>T<sup>&mu;&sigma;</sup> &minus; x<sup>&sigma;</sup>T<sup>&mu;&rho;</sup> + S<sup>&mu;&rho;&sigma;</sup>.</li>
    <li>Identifikasi densitas spin S<sup>0ij</sup> = (1/2)&psi;&dagger;&Sigma;<sup>k</sup>&psi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J<sup>i</sup> = &int;d³x &psi;&dagger;[(r &times; (&minus;i&nabla;))<sub>i</sub> + (1/2)&Sigma;<sub>i</sub>]&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rapat muatan spasial J<sup>0ij</sup> dari arus Noether rotasi dan tunjukkan kesesuaian dengan generator J<sub>i</sub> = L<sub>i</sub> + S<sub>i</sub> dari Bab 4.A. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi nilai harap spin total &lang;S<sub>z</sub>&rang; untuk satu paket gelombang elektron diam ber-spin-up dan pastikan hasilnya +&hbar;/2. Latihan: tunjukkan bahwa suku spin murni tidak terkonservasi sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan struktur klasik; nilai eigen kuantum dibuktikan pada Bab 16.B.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11; jembatan ke medan kiral Weyl Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kontribusi intrinsik S<sup>&mu;&nu;</sup> dalam variasi medan spinor sehingga kehilangan spin 1/2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Spinor Weyl, Kiralitas, dan Medan Fermion Tak Bermassa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persamaan Dirac saat m = 0 menjadi dua persamaan Weyl yang terpisah, mendefinisikan proyektor kiralitas P<sub>L,R</sub>, dan menganalisis notasi titik-tanpa-titik dua komponen.</p>
  <details>
  <summary><h3>A. Proyektor Kiralitas P<sub>L</sub> dan P<sub>R</sub> serta Pemisahan Persamaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendekomposisi spinor Dirac empat komponen menjadi komponen tangan kiri (&psi;<sub>L</sub>) dan tangan kanan (&psi;<sub>R</sub>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi P<sub>L</sub> = (1 &minus; &gamma;<sup>5</sup>)/2 dan P<sub>R</sub> = (1 + &gamma;<sup>5</sup>)/2.</li>
    <li>Sifat aljabar: P<sub>L</sub>² = P<sub>L</sub>, P<sub>R</sub>² = P<sub>R</sub>, P<sub>L</sub>P<sub>R</sub> = 0, P<sub>L</sub> + P<sub>R</sub> = I.</li>
    <li>Persamaan Weyl terpisah untuk m = 0 dan pencampuran kiri-kanan oleh suku massa m(&psi;&#x304;<sub>L</sub>&psi;<sub>R</sub> + &psi;&#x304;<sub>R</sub>&psi;<sub>L</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi; = &psi;<sub>L</sub> + &psi;<sub>R</sub>; &gamma;<sup>5</sup>&psi;<sub>L</sub> = &minus;&psi;<sub>L</sub>; &gamma;<sup>5</sup>&psi;<sub>R</sub> = +&psi;<sub>R</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &psi; = &psi;<sub>L</sub> + &psi;<sub>R</sub> ke dalam Lagrangian Dirac dan gunakan &gamma;<sup>&mu;</sup>P<sub>L</sub> = P<sub>R</sub>&gamma;<sup>&mu;</sup> untuk memisahkan suku kinetik dan suku massa. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa &psi;&#x304;<sub>L</sub>&gamma;<sup>&mu;</sup>&psi;<sub>R</sub> = 0 sedangkan &psi;&#x304;<sub>L</sub>&psi;<sub>L</sub> = 0. Latihan: tuliskan persamaan gerak terkopel i&sigma;&#x304;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>L</sub> = m&psi;<sub>R</sub> dan i&sigma;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>R</sub> = m&psi;<sub>L</sub> dalam basis Weyl.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada struktur kinematik medan Weyl; penerapan model elektrolemah dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.C, 1.D, dan 11.A. Berlanjut ke Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis &psi;&#x304;<sub>L</sub> = &psi;<sub>L</sub>&dagger;&gamma;<sup>0</sup> = &psi;&dagger;P<sub>L</sub>&gamma;<sup>0</sup> dan lupa membalik P<sub>L</sub> menjadi P<sub>R</sub> saat melewati &gamma;<sup>0</sup>.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Weyl Dua Komponen dan Hubungan Helisitas–Kiralitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan Weyl murni dan membuktikan bahwa partikel bermuatan kiri tak bermassa selalu berhelisitas negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan &sigma;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>R</sub> = 0 dan &sigma;&#x304;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>L</sub> = 0.</li>
    <li>Hubungan dispersi E = |p| untuk solusi gelombang datar.</li>
    <li>Bukti h = &minus;1/2 untuk &psi;<sub>L</sub> (partikel) dan h = +1/2 untuk antipartikelnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(&sigma;&middot;p&#x302;)&psi;<sub>R</sub> = +&psi;<sub>R</sub>; (&sigma;&middot;p&#x302;)&psi;<sub>L</sub> = &minus;&psi;<sub>L</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan gelombang datar e<sup>&minus;i(Et&minus;p&middot;x)</sup> ke persamaan Weyl (i&#x2202;<sub>t</sub> + i&sigma;&middot;&nabla;)&psi;<sub>L</sub> = 0 untuk menunjukkan (&sigma;&middot;p&#x302;)&psi;<sub>L</sub> = &minus;&psi;<sub>L</sub>. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi proyeksi spin untuk gelombang antipartikel e<sup>+i(Et&minus;p&middot;x)</sup> pada &psi;<sub>L</sub> dan buktikan helisitas fisiknya adalah +1/2. Latihan: periksa invariansi skala klasik persamaan Weyl.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fermion tak bermassa ideal; mekanisme massa neutrino di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.B dan 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira antipartikel dari fermion tangan kiri juga memiliki helisitas negatif.</p>
  </details>
  <details>
  <summary><h3>C. Notasi Spinor Van der Waerden (Indeks &alpha; dan &alpha;&#x0307;)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan notasi standar dua komponen yang memisahkan representasi (1/2,0) dan (0,1/2) secara transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks tak-bertitik &psi;<sub>&alpha;</sub> untuk (1/2,0) dan bertitik &chi;&#x0304;<sup>&alpha;&#x0307;</sup> untuk (0,1/2).</li>
    <li>Tensor metrik antisimetrik &epsilon;<sup>&alpha;&beta;</sup> dan &epsilon;<sub>&alpha;&beta;</sub> untuk menaik-turunkan indeks.</li>
    <li>Kontraksi invarian Lorentz &psi;&chi; = &psi;<sup>&alpha;</sup>&chi;<sub>&alpha;</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&epsilon;<sup>12</sup> = +1, &epsilon;<sub>12</sub> = &minus;1; &psi;<sup>&alpha;</sup> = &epsilon;<sup>&alpha;&beta;</sup>&psi;<sub>&beta;</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan kesetaraan Lagrangian Dirac m = 0 dalam notasi empat komponen versus i&psi;<sub>L</sub>&dagger;&sigma;&#x304;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>L</sub> + i&psi;<sub>R</sub>&dagger;&sigma;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&psi;<sub>R</sub>. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 34, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa untuk spinor Grassmann antikomutatif, produk &psi;&chi; = &chi;&psi; bersifat simetrik karena dua tanda minus (satu dari &epsilon;<sup>&alpha;&beta;</sup>, satu dari antikomutasi). Latihan: verifikasi identitas Fierz dua komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan dasar notasi; tidak membahas formalisme spinor-helisitas amplitudo gluon/graviton.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.A dan 12.A. Berguna di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus saat menaik-turunkan indeks spinor dengan tensor antisimetrik &epsilon;<sup>&alpha;&beta;</sup>.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Kiral Global U(1)<sub>L</sub> &times; U(1)<sub>R</sub> pada Fermion Tak Bermassa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan penggandaan simetri global ketika m = 0 serta dekomposisinya menjadi U(1)<sub>V</sub> dan U(1)<sub>A</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rotasi fase independen &psi;<sub>L</sub> &rarr; e<sup>i&alpha;<sub>L</sub></sup>&psi;<sub>L</sub> dan &psi;<sub>R</sub> &rarr; e<sup>i&alpha;<sub>R</sub></sup>&psi;<sub>R</sub>.</li>
    <li>Hubungan &alpha;<sub>V</sub> = (&alpha;<sub>R</sub> + &alpha;<sub>L</sub>)/2 dan &alpha;<sub>A</sub> = (&alpha;<sub>R</sub> &minus; &alpha;<sub>L</sub>)/2.</li>
    <li>Perusakan eksplisit U(1)<sub>A</sub> oleh massa Dirac m&psi;&#x304;&psi;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>V</sub> = Q<sub>R</sub> + Q<sub>L</sub>; Q<sub>A</sub> = Q<sub>R</sub> &minus; Q<sub>L</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan transformasi U(1)<sub>L</sub> &times; U(1)<sub>R</sub> pada Lagrangian Dirac m = 0 dan identifikasi arus j<sub>L</sub><sup>&mu;</sup> dan j<sub>R</sub><sup>&mu;</sup>. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa kombinasi &alpha;<sub>L</sub> = &alpha;<sub>R</sub> menyisakan suku massa invarian (simetri vektor), sedangkan &alpha;<sub>L</sub> = &minus;&alpha;<sub>R</sub> mengubah tanda suku massa. Latihan: cek dimensi dan hukum konservasi Q<sub>L</sub> dan Q<sub>R</sub> secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perusakan spontan simetri kiral pada QCD (kondensat kuark).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.C dan 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap simetri kiral klasik bebas anomali; saat dikopel ke medan gauge, U(1)<sub>A</sub> mengalami anomali kuantum.</p>
  </details>
  <details>
  <summary><h3>E. Analog Fisika Materi Terkondensasi: Fermion Weyl dan Grafena</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menampilkan ilustrasi konseptual bagaimana persamaan Weyl dan Dirac tak bermassa muncul sebagai eksitasi kuasipartikel di padatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dispersi linear E = &plusmn;&hbar;v<sub>F</sub>|k| di sekitar titik Dirac grafena.</li>
    <li>Peran kecepatan Fermi v<sub>F</sub> &asymp; c/300 sebagai kecepatan cahaya efektif.</li>
    <li>Fenomena terowongan Klein yang teramati secara eksperimental pada grafena.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>eff</sub> = &hbar;v<sub>F</sub>(&sigma;<sub>x</sub>k<sub>x</sub> + &sigma;<sub>y</sub>k<sub>y</sub>); v<sub>F</sub> &asymp; 1&times;10<sup>6</sup> m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan struktur Hamiltonian 2&times;2 grafena di dekat titik K dengan persamaan Weyl dua dimensi. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi eksitasi kuasipartikel grafena pada vektor gelombang k = 1&times;10<sup>8</sup> m<sup>&minus;1</sup> (E = &hbar;v<sub>F</sub>k &asymp; 0.066 eV). Latihan: bandingkan kecepatan Fermi grafena dengan kecepatan cahaya vakum untuk menghitung rasio c/v<sub>F</sub> &asymp; 300.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya disajikan sebagai jembatan analogi konseptual; fisika zat padat detail berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12; mengantar ke fermion netral Majorana di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pseudospin subkisi grafena dengan spin intrinsik 1/2 elektron relativistik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Spinor Majorana dan Perbandingan Dirac–Weyl–Majorana</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan fermion yang identik dengan antipartikelnya sendiri (spinor Majorana), syarat massa Majorana, dan membandingkan secara sistematis ketiga jenis fermion relativistik.</p>
  <details>
  <summary><h3>A. Syarat Realitas Majorana &psi;<sup>c</sup> = &psi; dan Representasi Majorana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan spinor Majorana menggunakan operator konjugasi muatan dari Bab 10.B dan verifikasi konsistensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi &psi;<sup>c</sup> = C&psi;&#x304;<sup>T</sup> = &psi;.</li>
    <li>Bukti bahwa dalam basis Majorana (seluruh &gamma;<sup>&mu;</sup> imajiner murni), kondisi tersebut mereduksi menjadi &psi;* = &psi;.</li>
    <li>Konsekuensi bahwa fermion Majorana tidak dapat membawa muatan listrik U(1) yang kekal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi; = &psi;<sup>c</sup>; i&gamma;<sup>&mu;</sup>* = &minus;i&gamma;<sup>&mu;</sup> (basis Majorana).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji transformasi Lorentz pada kondisi &psi;<sup>c</sup> = &psi; untuk membuktikan bahwa sifat Majorana bersifat invarian Lorentz di semua kerangka inersia. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 48, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa jika &psi; bermuatan q &ne; 0, maka &psi;<sup>c</sup> bermuatan &minus;q sehingga syarat &psi;<sup>c</sup> = &psi; memaksa q = 0. Latihan: buktikan bahwa arus vektor &psi;&#x304;&gamma;<sup>&mu;</sup>&psi; = 0 secara identik untuk spinor Majorana Grassmann.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat teori medan dasar; eksperimen peluruhan beta ganda tanpa neutrino tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.C dan 10.B. Berlanjut ke Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka elektron dapat menjadi fermion Majorana; muatan listrik q = &minus;e melarang syarat realitas.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Spinor Majorana dari Satu Spinor Weyl Dua Komponen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jumlah derajat kebebasan satu spinor Majorana empat komponen setara dengan satu spinor Weyl dua komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan blok &psi;<sub>M</sub> = (&chi;<sub>&alpha;</sub>, &chi;&#x0304;<sup>&alpha;&#x0307;</sup>)<sup>T</sup>.</li>
    <li>Verifikasi (&psi;<sub>M</sub>)<sup>c</sup> = &psi;<sub>M</sub> secara langsung dalam basis Weyl.</li>
    <li>Perbandingan jumlah derajat kebebasan on-shell (Dirac = 4, Weyl = 2, Majorana = 2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&psi;<sub>M</sub> = &psi;<sub>L</sub> + (&psi;<sub>L</sub>)<sup>c</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan &psi;<sub>M</sub> ke dalam matriks C = i&gamma;<sup>2</sup>&gamma;<sup>0</sup> basis Weyl untuk memverifikasi kondisi Majorana secara eksplisit. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 11, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah komponen real off-shell untuk Dirac (8 real), Weyl (4 real), dan Majorana (4 real). Latihan: buktikan bahwa untuk m = 0, deskripsi satu spinor Weyl dan satu spinor Majorana sepenuhnya ekivalen secara fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling superpartner gaugino dalam supersimetri.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.C dan 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 4 keadaan on-shell untuk fermion Majorana bermassa hanya karena spinornya memiliki 4 komponen.</p>
  </details>
  <details>
  <summary><h3>C. Lagrangian dan Suku Massa Majorana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun Lagrangian bebas fermion Majorana beserta faktor 1/2 dan membuktikan bahwa suku massa memerlukan variabel Grassmann.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Lagrangian L<sub>M</sub> = (1/2)&psi;&#x304;<sub>M</sub>(i&#x2202;&#x338; &minus; m<sub>M</sub>)&psi;<sub>M</sub>.</li>
    <li>Mengapa faktor 1/2 wajib hadir (analog medan skalar real vs kompleks).</li>
    <li>Bukti bahwa massa Majorana m<sub>M</sub>&chi;<sup>&alpha;</sup>&chi;<sub>&alpha;</sub> lenyap bila &chi; adalah bilangan kompleks biasa (c-number).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L<sub>M</sub> = (1/2)&psi;&#x304;<sub>M</sub>(i&#x2202;&#x338; &minus; m)&psi;<sub>M</sub> = i&chi;&dagger;&sigma;&#x304;<sup>&mu;</sup>&#x2202;<sub>&mu;</sub>&chi; &minus; (m/2)(&chi;&chi; + &chi;&dagger;&chi;&dagger;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan &chi;<sup>&alpha;</sup>&chi;<sub>&alpha;</sub> = &epsilon;<sup>&alpha;&beta;</sup>&chi;<sub>&beta;</sub>&chi;<sub>&alpha;</sub> = &chi;<sub>2</sub>&chi;<sub>1</sub> &minus; &chi;<sub>1</sub>&chi;<sub>2</sub> untuk membuktikan ia tidak nol hanya jika &chi;<sub>1</sub> dan &chi;<sub>2</sub> antikomutatif. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 48, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan persamaan Euler-Lagrange dari L<sub>M</sub> dengan variasi terhadap &chi; dan &chi;&dagger; dan tunjukkan bahwa partikel Majorana memenuhi persamaan Dirac biasa. Latihan: periksa apakah massa Majorana melestarikan simetri fase U(1) global.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme seesaw tipe-I hanya disinggung pada tingkat matriks 2&times;2 dasar di Subbab 13.E.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.B dan 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 1/2 pada Lagrangian Majorana sehingga menggandakan suku kinetik dan propagatornya.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Komprehensif: Dirac, Weyl, dan Majorana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan sintesis perbandingan lengkap ketiga jenis fermion berdasarkan massa, muatan, jumlah keadaan, dan bilinear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dimensi komponen dan derajat kebebasan (off-shell dan on-shell).</li>
    <li>Simetri U(1) dan keterkaitan dengan antipartikel masing-masing.</li>
    <li>Contoh partikel di alam atau kandidat teoretis (elektron, neutrino potensial).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel 3 jenis fermion: Dirac, Weyl, Majorana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks perbandingan sistematis 6 atribut (massa, muatan U(1), keadaan on-shell, arus vektor, paritas, contoh fisik). Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 11, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah dua fermion Majorana bermassa sama (m<sub>1</sub> = m<sub>2</sub> = m) dapat digabungkan membentuk satu fermion Dirac bermuatan U(1) dengan definisi &psi; = (&psi;<sub>1</sub> + i&psi;<sub>2</sub>)/&radic;2. Latihan: buktikan L<sub>M</sub>(&psi;<sub>1</sub>) + L<sub>M</sub>(&psi;<sub>2</sub>) = L<sub>D</sub>(&psi;).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas cakupan: tidak membahas gravitino atau fermion berdimensi ruang-waktu d &ne; 4.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fermion Weyl dapat memiliki massa Dirac sendiri tanpa pasangan kiralitas berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Sketsa Matriks Massa Dirac–Majorana dan Gagasan Seesaw</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan bagaimana massa Dirac m<sub>D</sub> dan massa Majorana m<sub>R</sub> dapat hidup bersama dalam sistem neutrino netral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks massa simetrik 2&times;2 dengan elemen (0, m<sub>D</sub>; m<sub>D</sub>, M<sub>R</sub>).</li>
    <li>Limit M<sub>R</sub> &gt;&gt; m<sub>D</sub> menghasilkan satu keadaan ringan m<sub>&nu;</sub> &asymp; m<sub>D</sub>²/M<sub>R</sub>.</li>
    <li>Keterangan singkat batas cakupan terhadap fisika elektrolemah (Buku 38).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lambda;<sub>&plusmn;</sub> &asymp; M<sub>R</sub> dan &minus;m<sub>D</sub>²/M<sub>R</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagonalisasi matriks simetrik 2&times;2 menggunakan determinan (&lambda;² &minus; M<sub>R</sub>&lambda; &minus; m<sub>D</sub>² = 0) dan ekspansikan akar pada limit m<sub>D</sub> &lt;&lt; M<sub>R</sub>. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 26, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung estimasi skala massa berat M<sub>R</sub> bila m<sub>D</sub> = 100 GeV dan m<sub>&nu;</sub> = 0.1 eV: M<sub>R</sub> = (10<sup>11</sup> eV)²/(0.1 eV) = 10<sup>23</sup> eV = 10<sup>14</sup> GeV. Latihan: periksa apakah tanda minus nilai eigen kedua dapat diserap ke fase kiral spinor.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan aljabar matriks dasar; asal-usul elektrolemah dari m<sub>D</sub> dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13; kini memasuki inti kuantisasi medan Dirac di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap massa ringan seesaw bernilai m<sub>D</sub>/M<sub>R</sub> (kurang satu pangkat pada m<sub>D</sub>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kuantisasi Kanonik Medan Dirac dan Relasi Antikomutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjalankan kuantisasi kanonik penuh medan Dirac, membuktikan kegagalan aturan komutasi boson, dan menetapkan relasi antikomutasi waktu-sama (CAR).</p>
  <details>
  <summary><h3>A. Ekspansi Mode Operator Medan &psi;(x) dan &psi;&#x304;(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mempromosikan koefisien gelombang datar u<sup>s</sup>(p) dan v<sup>s</sup>(p) menjadi operator pemusnahan partikel (a<sub>p</sub><sup>s</sup>) dan penciptaan antipartikel (b<sub>p</sub><sup>s&dagger;</sup>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi &psi;(x) = &int;[d³p/(2&pi;)³ 1/&radic;(2E<sub>p</sub>)] &Sigma;<sub>s</sub> (a<sub>p</sub><sup>s</sup>u<sup>s</sup>(p)e<sup>&minus;ip&middot;x</sup> + b<sub>p</sub><sup>s&dagger;</sup>v<sup>s</sup>(p)e<sup>+ip&middot;x</sup>).</li>
    <li>Ekspansi &psi;&#x304;(x) sebagai konjugat Dirac-nya.</li>
    <li>Konvensi faktor normalisasi relativistik &radic;(2E<sub>p</sub>) dan konsistensi dimensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sub>p</sub><sup>s</sup> pemusnah elektron; b<sub>p</sub><sup>s&dagger;</sup> pencipta positron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan struktur ekspansi mode Dirac dengan medan skalar kompleks Klein-Gordon (Buku 33). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inversikan ekspansi Fourier menggunakan relasi ortogonalitas u<sup>r&dagger;</sup>(p)u<sup>s</sup>(p) = 2E<sub>p</sub>&delta;<sup>rs</sup> dan u<sup>r&dagger;</sup>(p)v<sup>s</sup>(&minus;p) = 0 untuk mengekspresikan a<sub>p</sub><sup>s</sup> dalam &int;d³x e<sup>+ip&middot;x</sup>u<sup>s&dagger;</sup>(p)&psi;(x). Latihan: lakukan hal serupa untuk b<sub>p</sub><sup>s&dagger;</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk medan Dirac bebas; interaksi ditambahkan melalui gambar interaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.C dan 11.B. Berlanjut ke Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menempatkan b<sub>p</sub><sup>s</sup> di depan e<sup>+ip&middot;x</sup> alih-alih b<sub>p</sub><sup>s&dagger;</sup>.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan Komutasi Boson untuk Medan Spinor (Energi Tidak Terbatas ke Bawah)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa memaksakan relasi komutasi [a, a&dagger;] = 1 pada medan Dirac membuat Hamiltonian tidak memiliki keadaan dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan H dengan komutator menghasilkan suku E<sub>p</sub>(a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> &minus; b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>).</li>
    <li>Dapat diciptakan antipartikel dalam jumlah tak hingga sehingga energi jatuh menuju &minus;&infin;.</li>
    <li>Kegagalan alternatif mendefinisikan b&#x302; = b&dagger; karena melanggar norma ruang Hilbert (keadaan bernorma negatif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H<sub>komutasi</sub> = &int;[d³p/(2&pi;)³] &Sigma;<sub>s</sub> E<sub>p</sub>(a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> &minus; b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>) + konst.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi mode ke dalam H = &int;d³x &psi;&dagger;(&minus;i&alpha;&middot;&nabla; + &beta;m)&psi; lalu bandingkan tanda relatif antara suku a&dagger;a dan bb&dagger; ketika memakai komutator versus antikomutator. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &lang;n<sub>b</sub>|H|n<sub>b</sub>&rang; = &minus;n<sub>b</sub>E<sub>p</sub> di bawah asumsi komutasi dan simpulkan instabilitas mutlak vakum. Latihan: periksa apakah tanda minus muncul akibat v&#x304;(p)v(p) = &minus;2m atau tanda eksponensial +ip&middot;x.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti khusus untuk spin 1/2 bebas; teorema spin-statistik umum diulas di Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A dan 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka aturan antikomutasi dipilih hanya untuk memuaskan prinsip Pauli tanpa alasan energi.</p>
  </details>
  <details>
  <summary><h3>C. Relasi Antikomutasi Kanonik Waktu-Sama (CAR) Ruang Posisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan antikomutasi kanonik untuk operator medan Dirac &psi;<sub>a</sub>(x) dan momentum konjugat &pi;<sub>b</sub>(y) = i&psi;<sub>b</sub>&dagger;(y).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>{&psi;<sub>a</sub>(t, x), &psi;<sub>b</sub>&dagger;(t, y)} = &delta;<sub>ab</sub>&delta;<sup>(3)</sup>(x &minus; y).</li>
    <li>{&psi;<sub>a</sub>(t, x), &psi;<sub>b</sub>(t, y)} = {&psi;<sub>a</sub>&dagger;(t, x), &psi;<sub>b</sub>&dagger;(t, y)} = 0.</li>
    <li>Konsistensi aljabar dengan persamaan gerak Heisenberg i&#x2202;<sub>t</sub>&psi; = [&psi;, H].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>{A, B} = AB + BA; &delta;<sub>ab</sub> indeks spinor (a,b = 1..4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas operator [A, BC] = {A, B}C &minus; B{A, C} untuk menghitung [&psi;(x), H] dan memulihkan persamaan Dirac i&#x2202;<sub>t</sub>&psi; = (&minus;i&alpha;&middot;&nabla; + &beta;m)&psi;. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi dimensi satuan delta Dirac tiga dimensi [&delta;<sup>(3)</sup>(x &minus; y)] = M<sup>3</sup> cocok dengan [&psi;]² = (M<sup>3/2</sup>)² = M<sup>3</sup>. Latihan: buktikan [A, BC] = {A, B}C &minus; B{A, C} dari definisi komutator dan antikomutator.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada waktu sama (t = t&prime;); antikomutator kovarian untuk pemisahan ruang-waktu umum dibahas di Subbab 14.E.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.B dan 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis {&psi;<sub>a</sub>(x), &pi;<sub>b</sub>(y)} = i&delta;<sub>ab</sub>&delta;<sup>(3)</sup>(x &minus; y) lalu lupa meniadakan faktor i dengan &pi; = i&psi;&dagger;.</p>
  </details>
  <details>
  <summary><h3>D. Relasi Antikomutasi Operator Tangga (a, b) Ruang Momentum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara CAR ruang posisi dengan relasi antikomutasi operator penciptaan-pemusnahan ruang momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>{a<sub>p</sub><sup>r</sup>, a<sub>q</sub><sup>s&dagger;</sup>} = (2&pi;)³&delta;<sup>rs</sup>&delta;<sup>(3)</sup>(p &minus; q).</li>
    <li>{b<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s&dagger;</sup>} = (2&pi;)³&delta;<sup>rs</sup>&delta;<sup>(3)</sup>(p &minus; q).</li>
    <li>Seluruh antikomutator lainnya bernilai nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>{a<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s</sup>} = {a<sub>p</sub><sup>r</sup>, b<sub>q</sub><sup>s&dagger;</sup>} = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan relasi antikomutasi momentum ke dalam {&psi;<sub>a</sub>(t, x), &psi;<sub>b</sub>&dagger;(t, y)} dan gunakan relasi kelengkapan Subbab 3.D untuk memperoleh kembali &delta;<sub>ab</sub>&delta;<sup>(3)</sup>(x &minus; y). Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa b<sub>p</sub><sup>s&dagger;</sup> dan b<sub>q</sub><sup>s&dagger;</sup> memenuhi (b<sub>p</sub><sup>s&dagger;</sup>)² = 0 sehingga melarang dua positron dalam keadaan kuantum identik. Latihan: cek faktor (2&pi;)³ konsisten dengan ukuran integral d³p/(2&pi;)³.</p>
  <h4>Batas Cakupan</h4>
  <p>Normalisasi kontinum; untuk kotak volume V, ganti (2&pi;)³&delta;<sup>(3)</sup>(p&minus;q) dengan V&delta;<sub>pq</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A dan 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor (2&pi;)³ saat menggunakan konvensi integral d³p/(2&pi;)³.</p>
  </details>
  <details>
  <summary><h3>E. Antikomutator Kovarian Ruang-Waktu {&psi;(x), &psi;&#x304;(y)} dan Kausalitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung antikomutator untuk dua titik ruang-waktu sebarang dan membuktikan bahwa ia lenyap pada pemisahan spacelike.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>{&psi;<sub>a</sub>(x), &psi;&#x304;<sub>b</sub>(y)} = (i&#x2202;&#x338;<sub>x</sub> + m)<sub>ab</sub> i&Delta;(x &minus; y).</li>
    <li>Hubungan dengan fungsi Jordan-Pauli skalar &Delta;(x &minus; y).</li>
    <li>Syarat kausalitas mikroskopik: observabel bilinear (seperti arus j<sup>&mu;</sup>(x)) saling komut di luar kerucut cahaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(x &minus; y)² &lt; 0 &rArr; {&psi;(x), &psi;&#x304;(y)} = 0 &rArr; [j<sup>&mu;</sup>(x), j<sup>&nu;</sup>(y)] = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi {&psi;<sub>a</sub>(x), &psi;&#x304;<sub>b</sub>(y)} menggunakan spin-sum u(p)u&#x304;(p) = p&#x338; + m dan v(p)v&#x304;(p) = p&#x338; &minus; m, lalu tunjukkan tanda relatif menghasilkan selisih D(x&minus;y) &minus; D(y&minus;x) = i&Delta;(x&minus;y). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan identitas komutator [AB, CD] untuk membuktikan bahwa bila {&psi;, &psi;&#x304;} = 0 pada pemisahan spacelike, maka [j<sup>&mu;</sup>(x), j<sup>&nu;</sup>(y)] = 0. Latihan: jelaskan mengapa &psi;(x) sendiri bukan observabel fisis tetapi bilinear &psi;&#x304;&Gamma;&psi; adalah observabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti analitik penuh fungsi Bessel Hankel dari D(x&minus;y).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.D dan 3.D. Jembatan ke propagator Feynman Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap {&psi;(x), &psi;&#x304;(y)} = 0 di semua titik; ia hanya lenyap di luar kerucut cahaya (spacelike).</p>
  </details>
  <details>
  <summary><h3>F. Representasi Keadaan Satu-Partikel dan Normalisasi Relativistik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan keadaan elektron dan positron berenergi positif dari aksi operator penciptaan pada keadaan vakum |0&rang;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi vakum: a<sub>p</sub><sup>s</sup>|0&rang; = b<sub>p</sub><sup>s</sup>|0&rang; = 0.</li>
    <li>Keadaan satu-partikel |p, s&rang;<sub>e&minus;</sub> = &radic;(2E<sub>p</sub>) a<sub>p</sub><sup>s&dagger;</sup>|0&rang;.</li>
    <li>Produk dalam invarian Lorentz &lang;p, r|q, s&rang; = 2E<sub>p</sub>(2&pi;)³&delta;<sup>rs</sup>&delta;<sup>(3)</sup>(p &minus; q).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;0|&psi;(x)|p, s&rang;<sub>e&minus;</sub> = u<sup>s</sup>(p)e<sup>&minus;ip&middot;x</sup>; &lang;p, s|&psi;&#x304;(x)|0&rang;<sub>e+</sub> = v&#x304;<sup>s</sup>(p)e<sup>+ip&middot;x</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung elemen matriks &lang;0|&psi;(x)|p, s&rang;<sub>e&minus;</sub> menggunakan ekspansi mode Subbab 14.A dan relasi antikomutasi Subbab 14.D. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi sifat invarian Lorentz ukuran volume d³p/(2E<sub>p</sub>) yang berpasangan dengan normalisasi 2E<sub>p</sub>&delta;<sup>(3)</sup>(p &minus; q). Latihan: buktikan norma &lang;p, s|p, s&rang; bersifat positif definit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ruang satu-partikel; ruang Fock banyak-fermion dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14; mengantar ke evaluasi Hamiltonian Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor &radic;(2E<sub>p</sub>) antara definisi |p, s&rang; dan ekspansi mode &psi;(x).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Hamiltonian Terkuantisasi, Normal Ordering, dan Statistik Fermi–Dirac</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung Hamiltonian operator medan Dirac secara eksplisit, menyelesaikan energi vakum negatif tak hingga lewat normal ordering, dan menurunkan prinsip larangan Pauli.</p>
  <details>
  <summary><h3>A. Evaluasi Eksplisit Operator Hamiltonian Dirac Terkuantisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan ekspansi mode &psi;(x) dan relasi antikomutasi ke dalam Hamiltonian dan membuktikan kepositifan eksitasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan suku diagonal a&dagger;a dan bb&dagger; serta pembatalan suku silang ab dan a&dagger;b&dagger;.</li>
    <li>Penggunaan antikomutasi b<sub>p</sub><sup>s</sup>b<sub>p</sub><sup>s&dagger;</sup> = &minus;b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup> + (2&pi;)³&delta;<sup>(3)</sup>(0).</li>
    <li>Hasil H = &int;[d³p/(2&pi;)³] &Sigma;<sub>s</sub> E<sub>p</sub> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> + b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup> &minus; (2&pi;)³&delta;<sup>(3)</sup>(0)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>0</sub><sup>fermion</sup> = &minus;2V &int;[d³p/(2&pi;)³] E<sub>p</sub> &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan aljabar penukaran b dan b&dagger; dengan teliti, lalu tunjukkan bahwa partikel (a&dagger;a) maupun antipartikel (b&dagger;b) keduanya memberi kontribusi energi +E<sub>p</sub> &gt; 0. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan energi vakum fermion (&minus;2 &times; 1/2 &hbar;&omega;<sub>p</sub> per spin &times; 2 spin) dengan energi vakum boson skalar real (+1/2 &hbar;&omega;<sub>p</sub>). Latihan: hitung rasio |E<sub>0</sub><sup>Dirac</sup>|/E<sub>0</sub><sup>SKG-kompleks</sup> = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatalan energi vakum supersimetris secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A dan 14.D. Berlanjut ke Subbab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku konstanta delta Dirac saat menukar b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup> menjadi &minus;b<sub>p</sub><sup>&dagger;</sup>b<sub>p</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Normal Ordering Fermionik (:AB:) dan Tanda Minus Permutasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan aturan pengurutan normal untuk operator fermionik agar energi vakum bernilai tepat nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan :b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup>: = &minus;b<sub>p</sub><sup>&dagger;</sup>b<sub>p</sub> (setiap pertukaran dua operator fermion menghasilkan tanda minus).</li>
    <li>Hasil :H: = &int;[d³p/(2&pi;)³] &Sigma;<sub>s</sub> E<sub>p</sub> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> + b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>) &ge; 0.</li>
    <li>Bukti bahwa vakum |0&rang; adalah keadaan energi terendah unik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>:&psi;&#x304;&psi;: = &psi;&#x304;&psi; &minus; &lang;0|&psi;&#x304;&psi;|0&rang;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda normal ordering pada bilinear :b<sub>p</sub>b<sub>q</sub><sup>&dagger;</sup>: = &minus;b<sub>q</sub><sup>&dagger;</sup>b<sub>p</sub> dan bandingkan dengan boson :bb&dagger;: = +b&dagger;b. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai harap &lang;p, s|:H:|p, s&rang; untuk keadaan satu elektron dan satu positron guna memverifikasi bahwa keduanya menghasilkan +E<sub>p</sub>. Latihan: buktikan bahwa [:H:, a<sub>p</sub><sup>s&dagger;</sup>] = +E<sub>p</sub>a<sub>p</sub><sup>s&dagger;</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Normal ordering tidak menghilangkan divergensi energi vakum pada teori medan dalam ruang-waktu melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan normal ordering boson tanpa tanda minus pada operator fermion.</p>
  </details>
  <details>
  <summary><h3>C. Operator Jumlah Partikel (N<sub>e&minus;</sub>, N<sub>e+</sub>) dan Spektrum Nilai Eigen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa N<sub>p,s</sub> = a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> hanya memiliki nilai eigen 0 dan 1 akibat antikomutasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti idempotensi N<sub>i</sub>² = N<sub>i</sub> untuk mode diskrit.</li>
    <li>Operator jumlah total elektron N<sub>&minus;</sub> = &int;d³p/(2&pi;)³ &Sigma;<sub>s</sub> a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> dan positron N<sub>+</sub>.</li>
    <li>Ketiadaan keadaan dua partikel pada bilangan kuantum identik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N<sub>i</sub>² = a<sub>i</sub>&dagger;a<sub>i</sub>a<sub>i</sub>&dagger;a<sub>i</sub> = a<sub>i</sub>&dagger;(1 &minus; a<sub>i</sub>&dagger;a<sub>i</sub>)a<sub>i</sub> = a<sub>i</sub>&dagger;a<sub>i</sub> = N<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan {a<sub>i</sub>, a<sub>i</sub>&dagger;} = 1 dan (a<sub>i</sub>)² = 0 untuk membuktikan nilai eigen N<sub>i</sub> hanya {0, 1}. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 39, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &lang;0|a<sub>i</sub>N<sub>i</sub>a<sub>i</sub>&dagger;|0&rang; = 1 dan &lang;0|a<sub>i</sub>(a<sub>i</sub>&dagger;)²|0&rang; = 0. Latihan: buktikan bahwa [N<sub>&minus;</sub>, :H:] = 0 dan [N<sub>+</sub>, :H:] = 0 untuk medan Dirac bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam interaksi QED, N<sub>&minus;</sub> dan N<sub>+</sub> tidak lagi kekal terpisah; yang kekal hanya selisih Q = e(N<sub>+</sub> &minus; N<sub>&minus;</sub>).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.D dan 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan spektrum operator jumlah fermion adalah bilangan cacah {0, 1, 2, ...} seperti osilator harmonik boson.</p>
  </details>
  <details>
  <summary><h3>D. Antisimetri Fungsi Gelombang Banyak-Fermion dan Prinsip Pauli</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa relasi antikomutasi otomatis memaksa fungsi gelombang n-fermion bersifat antisimetrik penuh terhadap pertukaran dua partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi keadaan dua elektron |p<sub>1</sub>,s<sub>1</sub>; p<sub>2</sub>,s<sub>2</sub>&rang; = a<sub>1</sub>&dagger;a<sub>2</sub>&dagger;|0&rang;.</li>
    <li>Sifat pertukaran |p<sub>2</sub>,s<sub>2</sub>; p<sub>1</sub>,s<sub>1</sub>&rang; = &minus;|p<sub>1</sub>,s<sub>1</sub>; p<sub>2</sub>,s<sub>2</sub>&rang;.</li>
    <li>Konsekuensi untuk probabilitas bersama dalam ruang posisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Psi;(x<sub>1</sub>, x<sub>2</sub>) = &lang;0|&psi;(x<sub>2</sub>)&psi;(x<sub>1</sub>)|p<sub>1</sub>,s<sub>1</sub>; p<sub>2</sub>,s<sub>2</sub>&rang; = &minus;&Psi;(x<sub>2</sub>, x<sub>1</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo ruang posisi &lang;0|&psi;(x<sub>2</sub>)&psi;(x<sub>1</sub>)a<sub>1</sub>&dagger;a<sub>2</sub>&dagger;|0&rang; menggunakan {&psi;, a&dagger;} untuk menghasilkan determinan Slater secara otomatis. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 4, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa saat x<sub>1</sub> = x<sub>2</sub> dan spin sama, rapat probabilitas bersama |&Psi;(x, x)|² = 0 (lubang Fermi). Latihan: verifikasi bahwa aturan pertukaran juga berlaku untuk satu elektron dan satu positron?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua partikel identik; generalisasi N partikel ke determinan Slater dibahas di Bab 18.B.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elektron dan positron wajib antisimetrik satu sama lain; keduanya adalah partikel berbeda sehingga dapat menempati keadaan momentum-spin sama.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Statistik Fermi–Dirac pada Kesetimbangan Termal (Kaitannya)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan spektrum bilangan pendudukan {0, 1} secara ringkas dengan distribusi energi Fermi–Dirac dalam fisika statistik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi partisi kanonik besar untuk satu mode fermion Z<sub>i</sub> = 1 + e<sup>&minus;&beta;(E<sub>i</sub>&minus;&mu;)</sup>.</li>
    <li>Rata-rata jumlah pendudukan &lang;N<sub>i</sub>&rang; = 1 / (e<sup>&beta;(E<sub>i</sub>&minus;&mu;)</sup> + 1).</li>
    <li>Batas temperatur nol T &rarr; 0 (laut Fermi terisi hingga energi Fermi E<sub>F</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>FD</sub>(E) = 1 / (exp((E &minus; &mu;)/k<sub>B</sub>T) + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi Z<sub>i</sub> = &Sigma;<sub>n=0,1</sub> exp(&minus;&beta;n(E<sub>i</sub> &minus; &mu;)) dan hitung &lang;N<sub>i</sub>&rang; = (1/&beta;)&#x2202;<sub>&mu;</sub> ln Z<sub>i</sub>. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 4, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai f<sub>FD</sub>(E) ketika E = &mu; + 2k<sub>B</sub>T (hasil: 0.1192) dan bandingkan dengan distribusi Bose-Einstein pada energi sama (0.1565). Latihan: verifikasi bahwa pada limit klasik &beta;(E &minus; &mu;) &gt;&gt; 1 keduanya mereduksi ke distribusi Maxwell-Boltzmann.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas termodinamika plasma quark-gluon atau bintang katai putih secara astrofisika.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15; mengantar ke observabel muatan, momentum, dan spin total di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda +1 menjadi &minus;1 pada penyebut distribusi Fermi–Dirac.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Operator Muatan, Momentum, Spin Total, dan Teorema Spin–Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung operator observabel terkuantisasi (muatan, momentum linear, spin) dan menguraikan bukti kausalitas teorema spin–statistik untuk fermion Dirac.</p>
  <details>
  <summary><h3>A. Operator Muatan Listrik Q dan Identifikasi Positron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi operator muatan Noether terkuantisasi untuk membuktikan bahwa eksitasi a&dagger; dan b&dagger; membawa muatan berlawanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi :Q: = &int;d³x :&psi;&dagger;&psi;: = &int;[d³p/(2&pi;)³] &Sigma;<sub>s</sub> (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> &minus; b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>).</li>
    <li>Pergeseran tanda akibat normal ordering :b<sub>p</sub>b<sub>p</sub><sup>&dagger;</sup>: = &minus;b<sub>p</sub><sup>&dagger;</sup>b<sub>p</sub>.</li>
    <li>Verifikasi muatan listrik Q<sub>el</sub> = q :Q: dengan q = &minus;e.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>el</sub> = &minus;e(N<sub>e&minus;</sub> &minus; N<sub>e+</sub>) = +e(N<sub>e+</sub> &minus; N<sub>e&minus;</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi mode ke dalam :Q: dan cek nilai eigen terhadap a<sub>p</sub><sup>s&dagger;</sup>|0&rang; dan b<sub>p</sub><sup>s&dagger;</sup>|0&rang; memakai [Q, a&dagger;] = +a&dagger; dan [Q, b&dagger;] = &minus;b&dagger;. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa [:Q:, :H:] = 0 dan [:Q:, &psi;(x)] = &minus;&psi;(x). Latihan: verifikasi bahwa keadaan satu pasangan e<sup>&minus;</sup>e<sup>+</sup> memiliki muatan total nol tetapi energi +2E<sub>p</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat muatan global U(1) elektron-positron; muatan lemah dan warna berada di luar cakupan (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.C dan 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap normal ordering mengubah nilai fisik selisih muatan Q; ia hanya membuang konstanta muatan vakum.</p>
  </details>
  <details>
  <summary><h3>B. Operator Momentum Linear P dan Spin Total S pada Keadaan Diam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung operator momentum linear tiga dimensi dan menguji nilai eigen spin z untuk elektron dan positron diam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi :P: = &int;[d³p/(2&pi;)³] &Sigma;<sub>s</sub> p (a<sub>p</sub><sup>s&dagger;</sup>a<sub>p</sub><sup>s</sup> + b<sub>p</sub><sup>s&dagger;</sup>b<sub>p</sub><sup>s</sup>).</li>
    <li>Bukti bahwa b<sub>p</sub><sup>s&dagger;</sup>|0&rang; memiliki momentum +p (bukan &minus;p).</li>
    <li>Evaluasi operator spin S<sub>z</sub> = &int;d³x :&psi;&dagger;((1/2)&Sigma;<sub>z</sub>)&psi;: pada keadaan p = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S<sub>z</sub>(a<sub>0</sub><sup>s&dagger;</sup>|0&rang;) = &plusmn;(1/2)a<sub>0</sub><sup>s&dagger;</sup>|0&rang;; S<sub>z</sub>(b<sub>0</sub><sup>s&dagger;</sup>|0&rang;) = &mp;(1/2)b<sub>0</sub><sup>s&dagger;</sup>|0&rang;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ekspansi mode ke dalam :P: dan :S<sub>z</sub>: dan perhatikan bagaimana tanda minus dari antikomutasi membalik momentum dan spin lubang v(p) menjadi momentum dan spin fisik positron. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai eigen S<sub>z</sub> bagi b<sub>0</sub><sup>1&dagger;</sup>|0&rang; dengan spinor &xi;<sup>1</sup> = (1, 0)<sup>T</sup> untuk menunjukkan bahwa ia memiliki spin &minus;1/2 jika v<sup>1</sup>(0) berasosiasi dengan spinor &minus;&sigma;<sub>z</sub>. Latihan: cek komutator [:P<sub>i</sub>:, :H:] = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Spin dihitung pada kerangka diam; untuk partikel bergerak gunakan helisitas (Subbab 4.B).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.D, 11.E, dan 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira label indeks s = 1 pada b<sub>p</sub><sup>1&dagger;</sup> selalu berarti spin +1/2 tanpa mengecek konvensi spinor v<sup>1</sup>(p).</p>
  </details>
  <details>
  <summary><h3>C. Operator Momentum Sudut Total J dan Aljabar Rotasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa generator rotasi terkuantisasi :J<sub>i</sub>: memenuhi aljabar su(2) dan merotasikan medan spinor dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk :J<sub>i</sub>: = &int;d³x :&psi;&dagger;[(&minus;ir &times; &nabla;)<sub>i</sub> + (1/2)&Sigma;<sub>i</sub>]&psi;:.</li>
    <li>Verifikasi komutator [:J<sub>i</sub>:, :J<sub>j</sub>:] = i&epsilon;<sub>ijk</sub>:J<sub>k</sub>:.</li>
    <li>Bukti [:J<sub>i</sub>:, &psi;(x)] = &minus;(L<sub>i</sub> + S<sub>i</sub>)&psi;(x).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>[J<sub>i</sub>, J<sub>j</sub>] = i&epsilon;<sub>ijk</sub>J<sub>k</sub>; e<sup>i2&pi;J<sub>z</sub></sup>&psi;e<sup>&minus;i2&pi;J<sub>z</sub></sup> = &minus;&psi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas [A&dagger;MA, B&dagger;NB] = A&dagger;[M, N]B untuk operator fermionik guna memverifikasi aljabar Lie su(2) secara langsung. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan identitas [a&dagger;Ma, a&dagger;Na] = a&dagger;[M, N]a berlaku sama persis untuk operator fermion antikomutatif maupun boson komutatif. Latihan: terapkan rotasi 2&pi; pada keadaan satu elektron dan dua elektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi spin tinggi (s = 3/2 Rarita-Schwinger).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.E dan 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aljabar [a&dagger;Ma, a&dagger;Na] berubah tanda akibat sifat antikomutasi fermion.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Kausalitas Teorema Spin–Statistik untuk Medan Dirac</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan pembuktian standar bahwa kuantisasi boson (komutator) pada medan Dirac melanggar kausalitas mikroskopik di luar kerucut cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi [&psi;<sub>a</sub>(x), &psi;&#x304;<sub>b</sub>(y)] dengan asumsi komutator: menghasilkan jumlah D(x&minus;y) + D(y&minus;x).</li>
    <li>Fakta bahwa D(x&minus;y) + D(y&minus;x) TIDAK lenyap untuk pemisahan spacelike (x &minus; y)² &lt; 0.</li>
    <li>Kontras dengan antikomutator yang menghasilkan selisih D(x&minus;y) &minus; D(y&minus;x) = 0 di luar kerucut cahaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D(x&minus;y) = D(y&minus;x) untuk (x&minus;y)² &lt; 0 &rArr; penjumlahan tidak nol, pengurangan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ekspresi [&psi;(x), &psi;&#x304;(y)] menggunakan spin-sum p&#x338; + m dan p&#x338; &minus; m pada asumsi komutator dan buktikan pelanggaran kausalitas. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan nilai fungsi Bessel K<sub>1</sub>(mr)/(mr) yang positif non-nol di ruang spacelike pada penjumlahan D(x&minus;y) + D(y&minus;x). Latihan: rangkum dua bukti independen mengapa fermion Dirac wajib antikomutatif (energi vakum Subbab 14.B dan kausalitas Subbab 16.D).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan bukti khusus spin-1/2; bukti umum aksiomatis untuk spin sebarang (Pauli 1940, Lüders-Zumino) ada di Weinberg (1995).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.B dan 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan syarat kausalitas [O(x), O(y)] = 0 dengan keharusan {&psi;(x), &psi;(y)} = 0.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Simetri Diskret pada Operator Kuantum P, C, T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi aksi operator uniter P&#x302;, C&#x302; dan anti-uniter T&#x302; pada operator tangga a<sub>p</sub><sup>s</sup> dan b<sub>p</sub><sup>s</sup>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P&#x302;a<sub>p</sub><sup>s</sup>P&#x302;<sup>&dagger;</sup> = +a<sub>&minus;p</sub><sup>s</sup>; P&#x302;b<sub>p</sub><sup>s</sup>P&#x302;<sup>&dagger;</sup> = &minus;b<sub>&minus;p</sub><sup>s</sup>.</li>
    <li>C&#x302;a<sub>p</sub><sup>s</sup>C&#x302;<sup>&dagger;</sup> = b<sub>p</sub><sup>s</sup>; C&#x302;b<sub>p</sub><sup>s</sup>C&#x302;<sup>&dagger;</sup> = a<sub>p</sub><sup>s</sup>.</li>
    <li>T&#x302;a<sub>p</sub><sup>s</sup>T&#x302;<sup>&minus;1</sup> = (&minus;1)<sup>1/2&minus;s</sup> a<sub>&minus;p</sub><sup>&minus;s</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C&#x302;Q&#x302;C&#x302;<sup>&dagger;</sup> = &minus;Q&#x302;; C&#x302;H&#x302;C&#x302;<sup>&dagger;</sup> = H&#x302;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan aksi P&#x302;, C&#x302;, T&#x302; pada ekspansi mode &psi;(x) untuk memulihkan hukum transformasi Bab 10. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa P&#x302;<sup>2</sup> = +1 pada keadaan satu elektron tetapi P&#x302;|e<sup>&minus;</sup>e<sup>+</sup>&rang; = &minus;|e<sup>&minus;</sup>e<sup>+</sup>&rang; untuk L = 0. Latihan: uji bahwa C&#x302; memetakan elektron menjadi positron tanpa mengubah momentum maupun spinnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan kanonik; siap melangkah ke fungsi Green dan propagator di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10 dan Subbab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap T&#x302; mempertahankan tanda spin s alih-alih membaliknya menjadi &minus;s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Propagator Feynman Fermion dan Fungsi Green Dirac</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan propagator Feynman fermion S<sub>F</sub>(x &minus; y) dalam ruang posisi dan ruang momentum, memahami aturan urutan waktu fermionik, dan preskripsi i&epsilon;.</p>
  <details>
  <summary><h3>A. Definisi Urutan Waktu Fermionik (Time-Ordered Product)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan operator urutan waktu T yang menyertakan tanda minus ketika dua operator medan fermion bertukar posisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T(&psi;<sub>a</sub>(x)&psi;&#x304;<sub>b</sub>(y)) = &theta;(x<sup>0</sup> &minus; y<sup>0</sup>)&psi;<sub>a</sub>(x)&psi;&#x304;<sub>b</sub>(y) &minus; &theta;(y<sup>0</sup> &minus; x<sup>0</sup>)&psi;&#x304;<sub>b</sub>(y)&psi;<sub>a</sub>(x).</li>
    <li>Mengapa tanda minus wajib ada demi kovariansi Lorentz di luar kerucut cahaya.</li>
    <li>Kontraksi Wick untuk fermion.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S<sub>F</sub>(x &minus; y)<sub>ab</sub> = &lang;0|T(&psi;<sub>a</sub>(x)&psi;&#x304;<sub>b</sub>(y))|0&rang;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa bila (x &minus; y)² &lt; 0, maka {&psi;(x), &psi;&#x304;(y)} = 0 menjamin &psi;(x)&psi;&#x304;(y) = &minus;&psi;&#x304;(y)&psi;(x) sehingga T(&psi;(x)&psi;&#x304;(y)) invarian Lorentz meski urutan waktu x<sup>0</sup> &minus; y<sup>0</sup> berubah tanda. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi T(&psi;(x)&psi;&#x304;(y)) untuk kasus x<sup>0</sup> &gt; y<sup>0</sup> (propagasi elektron) dan x<sup>0</sup> &lt; y<sup>0</sup> (propagasi positron). Latihan: verifikasi bahwa T(&psi;<sub>1</sub>&psi;<sub>2</sub>&psi;<sub>3</sub>) = sgn(P)&psi;<sub>P(1)</sub>&psi;<sub>P(2)</sub>&psi;<sub>P(3)</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fungsi dua titik bebas; deret Dyson interaksi penuh hanya dirujuk seperlunya.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.E dan 14.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan tanda minus pada suku &theta;(y<sup>0</sup> &minus; x<sup>0</sup>) di dalam produk urutan waktu fermion.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan S<sub>F</sub>(x &minus; y) dalam Ruang Posisi dan Ruang Momentum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan representasi integral kontur Feynman propagator fermion dari ekspansi mode dan spin-sum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S<sub>F</sub>(x &minus; y) = (i&#x2202;&#x338;<sub>x</sub> + m)D<sub>F</sub>(x &minus; y).</li>
    <li>Bentuk ruang momentum S<sub>F</sub>(p) = i(p&#x338; + m) / (p² &minus; m² + i&epsilon;) = i / (p&#x338; &minus; m + i&epsilon;).</li>
    <li>Verifikasi posisi kutub di bidang kompleks p<sup>0</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S<sub>F</sub>(x &minus; y) = &int;[d<sup>4</sup>p/(2&pi;)<sup>4</sup>] [i(p&#x338; + m)/(p² &minus; m² + i&epsilon;)] e<sup>&minus;ip&middot;(x&minus;y)</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung langsung &lang;0|T(&psi;(x)&psi;&#x304;(y))|0&rang; untuk x<sup>0</sup> &gt; y<sup>0</sup> dan x<sup>0</sup> &lt; y<sup>0</sup> memakai teorema residu Cauchy pada bidang kompleks p<sup>0</sup> dengan kutub di &plusmn;(E<sub>p</sub> &minus; i&epsilon;). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 3, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa (p&#x338; &minus; m)(p&#x338; + m) = p² &minus; m² membenarkan penulisan matriks terbalik i/(p&#x338; &minus; m + i&epsilon;). Latihan: cek dimensi massa [S<sub>F</sub>(x)] = M<sup>3</sup> dan [S<sub>F</sub>(p)] = M<sup>&minus;1</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi faktor i pada S<sub>F</sub>(p) seperti Peskin-Schroeder; Srednicki kadang berbeda tanda i.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.A dan 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda i&epsilon; menjadi &minus;i&epsilon; sehingga menghasilkan propagator anti-Feynman.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Fungsi Green (i&#x2202;&#x338;<sub>x</sub> &minus; m)S<sub>F</sub>(x &minus; y) = i&delta;<sup>(4)</sup>(x &minus; y)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa propagator Feynman memenuhi persamaan Dirac tak-homogen dengan sumber fungsi delta empat dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensiasi fungsi tangga Heaviside d&theta;(t)/dt = &delta;(t).</li>
    <li>Pemakaian CAR waktu-sama {&psi;(t, x), &psi;&dagger;(t, y)} = &delta;<sup>(3)</sup>(x &minus; y).</li>
    <li>Asal-usul faktor i pada i&delta;<sup>(4)</sup>(x &minus; y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(i&#x2202;&#x338;<sub>x</sub> &minus; m)S<sub>F</sub>(x &minus; y) = i&delta;<sup>(4)</sup>(x &minus; y)I<sub>4</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan operator (i&#x2202;&#x338;<sub>x</sub> &minus; m) langsung pada definisi &lang;0|T(&psi;(x)&psi;&#x304;(y))|0&rang; dan evaluasi suku &gamma;<sup>0</sup>&delta;(x<sup>0</sup>&minus;y<sup>0</sup>){&psi;(x), &psi;&#x304;(y)}. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 10, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi ulang hasil yang sama di ruang momentum dengan mengalikan (p&#x338; &minus; m) dengan i(p&#x338; + m)/(p² &minus; m² + i&epsilon;). Latihan: bandingkan dengan persamaan fungsi Green skalar (&square; + m²)D<sub>F</sub>(x&minus;y) = &minus;i&delta;<sup>(4)</sup>(x&minus;y).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan bebas; kasus medan latar eksternal hanya disebut sebagai prinsip inversi operator.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.C dan 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mendiferensiasikan fungsi tangga &theta;(x<sup>0</sup> &minus; y<sup>0</sup>) sehingga memperoleh nol di ruas kanan.</p>
  </details>
  <details>
  <summary><h3>D. Propagator Retarded, Advanced, dan Perbandingan dengan Feynman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketiga kondisi batas integral kontur p<sup>0</sup> untuk fungsi Green Dirac dan fungsi fisiknya masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator retarded S<sub>R</sub>: kedua kutub di setengah bidang bawah (p<sup>0</sup> &rarr; p<sup>0</sup> + i&epsilon;).</li>
    <li>Propagator advanced S<sub>A</sub>: kedua kutub di setengah bidang atas (p<sup>0</sup> &rarr; p<sup>0</sup> &minus; i&epsilon;).</li>
    <li>Mengapa teori medan kuantum wajib memakai S<sub>F</sub> agar energi positif merambat maju dan negatif mundur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S<sub>R</sub>(x) = 0 untuk x<sup>0</sup> &lt; 0; S<sub>A</sub>(x) = 0 untuk x<sup>0</sup> &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot lokasi kedua kutub p<sup>0</sup> = &plusmn;E<sub>p</sub> di bidang kompleks untuk S<sub>R</sub>, S<sub>A</sub>, dan S<sub>F</sub> serta identifikasi arah penutupan kontur Cauchy untuk t positif dan t negatif. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 6, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih S<sub>R</sub>(x) &minus; S<sub>A</sub>(x) = &lang;0|{&psi;(x), &psi;&#x304;(0)}|0&rang; dan tunjukkan ia adalah solusi persamaan Dirac homogen yang lenyap di ruang spacelike. Latihan: cek bahwa ketiga propagator memiliki bagian riil (principal value) yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propagator Schwinger-Keldysh untuk sistem termal non-kesetimbangan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.B dan 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S<sub>R</sub> dapat digunakan untuk diagram Feynman vakum-ke-vakum QED.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Wick untuk Medan Fermion dan Tanda Minus Loop Tertutup</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan aturan kontraksi Wick untuk ekspansi perturbasi produk banyak medan Dirac beserta asal-usul tanda minus pada setiap loop fermion.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kontraksi &psi;<sub>a</sub>(x)&psi;&#x304;<sub>b</sub>(y) = S<sub>F</sub>(x &minus; y)<sub>ab</sub>.</li>
    <li>Aturan penandaan permutasi saat menarik dua operator fermion menjadi berdampingan.</li>
    <li>Bukti aturan Feynman: setiap loop fermion tertutup menyumbang faktor (&minus;1) dan Tr().</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;0|T(&psi;<sub>1</sub>&psi;&#x304;<sub>2</sub>&psi;<sub>3</sub>&psi;&#x304;<sub>4</sub>)|0&rang; = S<sub>F</sub>(1&minus;2)S<sub>F</sub>(3&minus;4) &minus; S<sub>F</sub>(1&minus;4)S<sub>F</sub>(3&minus;2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ekspansi Wick untuk produk empat medan Dirac dan identifikasi tanda minus pada kontraksi silang yang membentuk jejak (loop tertutup). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 4, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan aturan kontraksi untuk satu loop dua-titik &psi;&#x304;(x)&gamma;<sup>&mu;</sup>&psi;(x)&psi;&#x304;(y)&gamma;<sup>&nu;</sup>&psi;(y) dan buktikan munculnya &minus;Tr[&gamma;<sup>&mu;</sup>S<sub>F</sub>(x&minus;y)&gamma;<sup>&nu;</sup>S<sub>F</sub>(y&minus;x)]. Latihan: cek mengapa kontraksi &psi;(x)&psi;(y) = 0 pada medan Dirac.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai pada penulisan aturan kontraksi; evaluasi integral loop divergensi QED di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.B dan 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor (&minus;1) pada loop fermion tertutup sehingga tanda polarisasi vakum terbalik.</p>
  </details>
  <details>
  <summary><h3>F. Perilaku Asimtotik S<sub>F</sub>(p) pada Energi Tinggi (Power Counting)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis penurunan asimtotik propagator fermion 1/p dibandingkan propagator skalar 1/p² untuk menentukan renormalizabilitas interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku UV: S<sub>F</sub>(p) ~ 1/|p| saat |p| &rarr; &infin;.</li>
    <li>Bandingkan dengan D<sub>F</sub>(p) ~ 1/p².</li>
    <li>Konsekuensi untuk dimensi kopling Yukawa (dimensionless) dan QED (dimensionless).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>lim<sub>p&rarr;&infin;</sub> S<sub>F</sub>(p) = i/p&#x338; ~ p<sup>&minus;1</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analisis derajat divergensi superfisial D = 4 &minus; (3/2)E<sub>f</sub> &minus; E<sub>b</sub> untuk mengecek efek propagator fermion 1/p. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 15, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung dimensi massa konstanta kopling empat-fermion Fermi G<sub>F</sub>(&psi;&#x304;&psi;)² yaitu [G<sub>F</sub>] = M<sup>&minus;2</sup> (non-renormalizable), versus kopling Yukawa y&phi;&psi;&#x304;&psi; ([y] = M<sup>0</sup>). Latihan: bandingkan penurunan S<sub>F</sub>(p) untuk p² &gt;&gt; m² versus p² &lt;&lt; m².</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat analisis power counting dimensi; program renormalisasi penuh BPHZ tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17; mengantar ke reduksi LSZ Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap propagator fermion turun seperti 1/p² hanya karena penyebutnya mengandung p² &minus; m².</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Reduksi LSZ dan Ruang Fock Banyak-Fermion</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun struktur ruang Fock banyak-elektron/positron secara formal dan menurunkan formula reduksi Lehmann–Symanzik–Zimmermann (LSZ) untuk spinor Dirac.</p>
  <details>
  <summary><h3>A. Konstruksi Ruang Fock Fermionik &bigoplus;<sub>n=0</sub><sup>&infin;</sup> &Lambda;<sup>n</sup> H<sub>1</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang Hilbert total yang menampung sembarang jumlah elektron dan positron menggunakan produk baji (antisimetrik).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sektor vakum H<sub>0</sub>, sektor satu-partikel H<sub>1</sub>, sektor n-partikel antisimetrik.</li>
    <li>Operator jumlah partikel total N = N<sub>e&minus;</sub> + N<sub>e+</sub>.</li>
    <li>Basis ortonormal dan syarat kelengkapan ruang Fock.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>|p<sub>1</sub>s<sub>1</sub>, ..., p<sub>n</sub>s<sub>n</sub>; q<sub>1</sub>r<sub>1</sub>, ..., q<sub>m</sub>r<sub>m</sub>&rang; = a<sub>p1</sub><sup>s1&dagger;</sup>...b<sub>q1</sub><sup>r1&dagger;</sup>...|0&rang;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun aturan tanda ketika menghitung produk dalam dua keadaan dua-elektron &lang;p&prime;<sub>1</sub>, p&prime;<sub>2</sub>|p<sub>1</sub>, p<sub>2</sub>&rang; untuk memunculkan struktur determinan 2&times;2. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 4, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi &lang;p&prime;<sub>1</sub>, p&prime;<sub>2</sub>|p<sub>1</sub>, p<sub>2</sub>&rang; = 2E<sub>1</sub>2E<sub>2</sub>(2&pi;)<sup>6</sup>[&delta;(p&prime;<sub>1</sub>&minus;p<sub>1</sub>)&delta;(p&prime;<sub>2</sub>&minus;p<sub>2</sub>) &minus; &delta;(p&prime;<sub>1</sub>&minus;p<sub>2</sub>)&delta;(p&prime;<sub>2</sub>&minus;p<sub>1</sub>)]. Latihan: verifikasi bahwa norma menjadi nol bila p<sub>1</sub> = p<sub>2</sub> dan s<sub>1</sub> = s<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ruang Fock bebas; persoalan teorema Haag untuk teori berinteraksi hanya disebut sebagai catatan kehati-hatian.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.F dan 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konvensi urutan operator a&dagger; dan b&dagger; sehingga tanda fase keadaan banyak-partikel tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>B. Determinan Slater dan Korelasi Pertukaran (Exchange Hole)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan keadaan Fock N-elektron langsung dengan determinan Slater dalam fisika atom dan molekul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi fungsi gelombang ruang posisi &Psi;(x<sub>1</sub>,...,x<sub>N</sub>) = (1/&radic;N!)&lang;0|&psi;(x<sub>N</sub>)...&psi;(x<sub>1</sub>)|&Psi;&rang;.</li>
    <li>Bukti bentuk determinan Slater untuk N elektron bebas.</li>
    <li>Efek tolakan statistik (lubang Fermi) pada pasangan elektron ber-spin sejajar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&Psi;(x<sub>1</sub>, x<sub>2</sub>) = (1/&radic;2)[u<sub>1</sub>(x<sub>1</sub>)u<sub>2</sub>(x<sub>2</sub>) &minus; u<sub>2</sub>(x<sub>1</sub>)u<sub>1</sub>(x<sub>2</sub>)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara eksplisit bagaimana normalisasi 1/&radic;N! muncul dari penjumlahan atas N! permutasi operator antikomutatif. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 39, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rapat korelasi pasangan untuk dua elektron dengan gelombang datar momentum p<sub>1</sub> dan p<sub>2</sub> pada spin sejajar: |&Psi;(x<sub>1</sub>, x<sub>2</sub>)|² &prop; 1 &minus; cos((p<sub>1</sub>&minus;p<sub>2</sub>)&middot;(x<sub>1</sub>&minus;x<sub>2</sub>)). Latihan: tunjukkan jarak di mana korelasi mencapai maksimum pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Hartree-Fock atau DFT atom berelektron banyak.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.D dan 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor normalisasi 1/&radic;N! saat mengonversi keadaan Fock ke fungsi gelombang posisi.</p>
  </details>
  <details>
  <summary><h3>C. Hipotesis Asimtotik &psi;<sub>in</sub>, &psi;<sub>out</sub> dan Renormalisasi Z<sub>2</sub></h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan perilaku asimtotik operator medan berinteraksi pada t &rarr; &plusmn;&infin; sebagai medan bebas terskala &radic;Z<sub>2</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit lemah (weak limit) &psi;(x) &rarr; &radic;Z<sub>2</sub> &psi;<sub>in/out</sub>(x).</li>
    <li>Syarat normalisasi &lang;0|&psi;(x)|p, s&rang; = &radic;Z<sub>2</sub> u<sup>s</sup>(p)e<sup>&minus;ip&middot;x</sup>.</li>
    <li>Makna fisis Z<sub>2</sub> (0 &le; Z<sub>2</sub> &le; 1) sebagai probabilitas menemukan keadaan bare fermion dalam elektron fisik berpakaian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sub>2</sub><sup>&minus;1</sup> = 1 + &int;<sub>4m²</sub><sup>&infin;</sup> ds &rho;(s) (representasi Källén-Lehmann).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan definisi operator asimtotik elektron berpakaian (mass fisik m) dengan operator telanjang pada t = 0. Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 41, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara kualitatif bahwa pada QFT bebas Z<sub>2</sub> = 1 dan &rho;(s) = 0, sehingga semua kutub dan residu cocok dengan propagator bebas. Latihan: tuliskan representasi Källén-Lehmann untuk &lang;0|T(&psi;(x)&psi;&#x304;(y))|0&rang;.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung Z<sub>2</sub> secara eksplisit pada satu-loop QED (memerlukan regularisasi UV dan IR).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.B dan 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap limit &psi; &rarr; &radic;Z<sub>2</sub>&psi;<sub>in</sub> adalah limit operator kuat (strong limit), padahal hanya limit elemen matriks (lemah).</p>
  </details>
  <details>
  <summary><h3>D. Formula Reduksi LSZ untuk Fermion Masuk dan Keluar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus yang mengekstrak elemen matriks-S hamburan elektron dan positron dari fungsi korelasi n-titik berurutan waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan amputasi kaki eksternal elektron masuk (&minus;i)(i&#x2202;&#x338;<sub>x</sub> &minus; m)u(p)e<sup>&minus;ip&middot;x</sup>.</li>
    <li>Aturan kaki eksternal elektron keluar u&#x304;(p&prime;)e<sup>+ip&prime;&middot;x</sup>(i&#x2202;&#x338;<sub>x</sub> &minus; m).</li>
    <li>Perbedaan tanda dan spinor untuk positron masuk (v&#x304;) dan keluar (v).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;f|S|i&rang; &prop; (&minus;iZ<sub>2</sub><sup>&minus;1/2</sup>)<sup>n</sup> &int;d<sup>4</sup>x... u&#x304;(p&prime;)e<sup>ip&prime;&middot;x</sup>(i&#x2202;&#x338;<sub>x</sub>&minus;m)&lang;0|T(&psi;...&psi;&#x304;)|0&rang;(i&larr;&#x2202;&#x338;<sub>y</sub>+m)u(p)e<sup>&minus;ip&middot;y</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas a<sub>in</sub><sup>s&dagger;</sup> &minus; a<sub>out</sub><sup>s&dagger;</sup> = &minus;&int;d<sup>4</sup>x &#x2202;<sub>0</sub>(e<sup>&minus;ip&middot;x</sup>&psi;&#x304;(x)&gamma;<sup>0</sup>u<sup>s</sup>(p)) dan integrasi parsial untuk memperoleh operator Dirac (i&#x2202;&#x338; &minus; m). Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 41, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa ketika diterapkan pada propagator bebas &lang;0|T(&psi;(x)&psi;&#x304;(y))|0&rang; = S<sub>F</sub>(x&minus;y), formula LSZ menghilangkan kutub 1/(p&#x338; &minus; m) dan menyisakan elemen matriks identitas. Latihan: cek faktor u&#x304;(p&prime;)&hellip;u(p) muncul untuk garis fermion kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan skema LSZ fermion; aplikasi pada proses QED penuh (Compton, Möller, Bhabha) dirujuk ke buku QED.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.C dan 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan u(p) versus u&#x304;(p) pada elektron masuk dan keluar.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Tanda Feynman dari LSZ dan Ekspansi Operator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum aturan tanda relatif antar-diagram hamburan dua fermion identik (misalnya hamburan elektron-elektron t-channel vs u-channel).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran dua kaki eksternal elektron identik memunculkan tanda minus relatif.</li>
    <li>Konservasi arah panah aliran muatan sepanjang garis fermion.</li>
    <li>Verifikasi tanda untuk hamburan elektron-positron (t-channel vs s-channel).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M(e<sup>&minus;</sup>e<sup>&minus;</sup>) = M<sub>t</sub> &minus; M<sub>u</sub>; M(e<sup>&minus;</sup>e<sup>+</sup>) = M<sub>t</sub> &minus; M<sub>s</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan formula LSZ Bab 18.D bersama kontraksi Wick Bab 17.E pada dua elektron masuk dan dua elektron keluar untuk membaca tanda relatif M<sub>t</sub> dan M<sub>u</sub>. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 4, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan arah panah spinor dan urutan matriks dari kepala panah ke ekor panah pada diagram s-channel danihilasi e<sup>&minus;</sup>e<sup>+</sup> &rarr; &mu;<sup>&minus;</sup>&mu;<sup>+</sup>. Latihan: periksa apakah tanda relatif M<sub>t</sub> &minus; M<sub>u</sub> tetap muncul jika kedua elektron memiliki spin berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat aturan tanda kinematik dan aljabar; integrasi ruang fase penampang lintang di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 18; mengantar ke alternatif kuantisasi integral lintasan di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan M<sub>t</sub> + M<sub>u</sub> seperti boson pada hamburan dua elektron identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Integral Lintasan Fermionik dan Aljabar Grassmann</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan alternatif kuantisasi kovarian melalui integral lintasan Feynman memakai variabel antikomutatif Grassmann (integrasi Berezin) dan determinan fungsional.</p>
  <details>
  <summary><h3>A. Aljabar Bilangan Grassmann dan Diferensiasi Kiri–Kanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan variabel antikomutatif &theta;<sub>i</sub>&theta;<sub>j</sub> = &minus;&theta;<sub>j</sub>&theta;<sub>i</sub> yang menjadi bahasa klasik untuk medan fermion dalam integral lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat nilpoten &theta;<sub>i</sub>² = 0 sehingga ekspansi Taylor fungsi f(&theta;) berhenti di orde linear.</li>
    <li>Konjugasi kompleks Grassmann: (&theta;<sub>1</sub>&theta;<sub>2</sub>)* = &theta;<sub>2</sub>*&theta;<sub>1</sub>*.</li>
    <li>Perbedaan turunan kiri (&#x2202;<sub>L</sub>/&#x2202;&theta;) dan turunan kanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&theta;<sub>1</sub>&theta;<sub>2</sub> = &minus;&theta;<sub>2</sub>&theta;<sub>1</sub>; f(&theta;) = a + b&theta;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa (&theta;*&theta;)* = &theta;*&theta; bersifat real sehingga bilinear &psi;&#x304;&psi; dan L<sub>Dirac</sub> tetap real untuk medan Grassmann. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 9, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi ekspansi exp(a&theta;<sub>1</sub>&theta;<sub>2</sub>) = 1 + a&theta;<sub>1</sub>&theta;<sub>2</sub> dan uji bahwa semua suku pangkat tinggi lenyap. Latihan: verifikasi identitas {&#x2202;/&#x2202;&theta;<sub>i</sub>, &theta;<sub>j</sub>} = &delta;<sub>ij</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aturan aljabar yang dibutuhkan oleh QFT; aspek supergeometri tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Aljabar linear dan mekanika kuantum. Berlanjut ke Subbab 19.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &theta;² dapat bernilai positif kecil; kuadrat setiap variabel Grassmann tunggal selalu tepat nol.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Berezin dan Integral Gaussian Fermionik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan integral Grassmann (Berezin) dan membuktikan hasil integral Gaussian menghasilkan det(M), kebalikan dari boson 1/det(M).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Berezin: &int;d&theta; (1) = 0 dan &int;d&theta; (&theta;) = 1.</li>
    <li>Sifat invariansi translasi &int;d&theta; f(&theta; + &eta;) = &int;d&theta; f(&theta;).</li>
    <li>Integral Gaussian: &int;&Pi;d&theta;<sub>i</sub>*d&theta;<sub>i</sub> exp(&minus;&theta;<sub>i</sub>*M<sub>ij</sub>&theta;<sub>j</sub>) = det(M).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&int;d&theta;*d&theta; e<sup>&minus;&theta;*a&theta;</sup> = a; &int;d&theta;*d&theta; &theta;&theta;* e<sup>&minus;&theta;*a&theta;</sup> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kasus 2&times;2 secara eksplisit dengan mengekspansi eksponensial hingga orde kuadrat dan memverifikasi munculnya M<sub>11</sub>M<sub>22</sub> &minus; M<sub>12</sub>M<sub>21</sub> = det(M). Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 14, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio integral Gaussian fermionik dengan sumber &eta;, &eta;* untuk menunjukkan bahwa &lang;&theta;<sub>i</sub>&theta;<sub>j</sub>*&rang; = (M<sup>&minus;1</sup>)<sub>ij</sub>. Latihan: bandingkan hasil det(M) fermionik dengan [det(M)]<sup>&minus;1</sup> boson kompleks dan jelaskan mengapa loop fermion mendapat tanda minus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat kasus dimensi hingga sebelum peralihan ke medan kontinum di Subbab 19.C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira integral Berezin bernilai 1/a seperti integral Gaussian bilangan real biasa.</p>
  </details>
  <details>
  <summary><h3>C. Fungsional Pembangkit Z[&eta;, &eta;&#x304;] untuk Medan Dirac Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis integral lintasan penuh untuk medan Dirac dengan dua sumber Grassmann independen &eta; dan &eta;&#x304;.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk Z[&eta;, &eta;&#x304;] = &int;D&psi;&#x304;D&psi; exp(i&int;d<sup>4</sup>x [&psi;&#x304;(i&#x2202;&#x338;&minus;m)&psi; + &eta;&#x304;&psi; + &psi;&#x304;&eta;]).</li>
    <li>Pergeseran variabel &psi; &rarr; &psi; &minus; S<sub>F</sub>&eta; (completing the square).</li>
    <li>Hasil Z[&eta;, &eta;&#x304;] = Z[0] exp(&minus;&int;d<sup>4</sup>xd<sup>4</sup>y &eta;&#x304;(x)S<sub>F</sub>(x&minus;y)&eta;(y)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[0] = det(i&#x2202;&#x338; &minus; m + i&epsilon;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pergeseran medan Grassmann di dalam eksponensial dan tunjukkan bagaimana integrasi keluar menghasilkan eksponensial kuadratik dari propagator Feynman S<sub>F</sub>(x&minus;y). Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 9, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan propagator bebas S<sub>F</sub>(x&minus;y)<sub>ab</sub> = (&minus;i&delta;/&delta;&eta;&#x304;<sub>a</sub>(x))(+i&delta;/&delta;&eta;<sub>b</sub>(y)) (Z[&eta;, &eta;&#x304;]/Z[0])|<sub>&eta;=0</sub>. Latihan: cek tanda minus saat turunan fungsional &delta;/&delta;&eta;(y) melewati &eta;&#x304;(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran Jacobian Fujikawa pada transformasi kiral (anomali).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.B dan 19.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan turunan fungsional kiri dan kanan terhadap sumber Grassmann &eta; dan &eta;&#x304;.</p>
  </details>
  <details>
  <summary><h3>D. Determinan Fungsional dan Hubungannya dengan Energi Vakum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ln Z[0] = Tr ln(i&#x2202;&#x338; &minus; m) mereproduksi tanda negatif energi vakum dan tanda negatif loop fermion.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas ln det(M) = Tr ln(M).</li>
    <li>Perbandingan boson (Z<sub>B</sub> = det<sup>&minus;1</sup> &rArr; ln Z<sub>B</sub> = &minus;Tr ln) vs fermion (Z<sub>F</sub> = det<sup>+1</sup> &rArr; ln Z<sub>F</sub> = +Tr ln).</li>
    <li>Asal-usul otomatis faktor (&minus;1) per loop fermion tertutup dalam formalisme integral lintasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>iE<sub>0</sub>T = ln Z[0] = +Tr ln(i&#x2202;&#x338; &minus; m) (bandingkan &minus;Tr ln untuk boson).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas &gamma;<sup>5</sup>(i&#x2202;&#x338; &minus; m)&gamma;<sup>5</sup> = &minus;i&#x2202;&#x338; &minus; m untuk membuktikan det(i&#x2202;&#x338; &minus; m) = [det(&square; + m²)]<sup>1/2</sup> bagi satu fermion Dirac (2 kali lebih besar dari skalar real, dengan tanda berlawanan). Sumber: Srednicki, M. (2007, Quantum Field Theory, Cambridge University Press, Bab 44, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kontribusi energi vakum dari 4 komponen spinor Dirac dan konfirmasi kembali nilai E<sub>0</sub> = &minus;2V&int;d³p/(2&pi;)³ E<sub>p</sub> yang sama dengan hasil kuantisasi kanonik Bab 15.A. Latihan: cek kasus fermion Majorana (faktor 1/2 dari Pfaffian).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesetaraan dengan kuantisasi kanonik; tidak membahas regulasi fungsi zeta secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.A dan 19.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap det(i&#x2202;&#x338; &minus; m) sama dengan det(&square; + m²), padahal ia adalah pangkat dua dari energi satu derajat kebebasan (pangkat 1/2 pada determinan operator 4&times;4).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kesetaraan Kanonik versus Integral Lintasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kelemahan kedua metode kuantisasi medan Dirac dalam satu kerangka terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuantisasi kanonik: ruang Hilbert eksplisit, norma positif, mudah melihat prinsip Pauli.</li>
    <li>Integral lintasan: kovariansi Lorentz transparan, ideal untuk teori gauge dan simetri non-perturbasi.</li>
    <li>Kesamaan total untuk semua fungsi Green berurutan waktu (time-ordered).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&lang;0|T(&psi;(x<sub>1</sub>)...&psi;&#x304;(y<sub>n</sub>))|0&rang;<sub>kanonik</sub> = &lang;&psi;(x<sub>1</sub>)...&psi;&#x304;(y<sub>n</sub>)&rang;<sub>PI</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun perbandingan 5 aspek (variabel dasar, cara menangani spin, energi vakum, aturan loop, penggunaan modern) antara metode kanonik dan integral lintasan. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 14, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi kasus praktis ketika integral lintasan lebih unggul daripada kanonik (misalnya perhitungan anomali dan instanton) dan sebaliknya (spektrum keadaan terikat). Latihan: verifikasi bahwa kedua metode memberi propagator Feynman identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup bagian formalisme; bab terakhir menyajikan uji eksperimental dan jembatan ke QED.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua metode menghasilkan prediksi fisika berbeda; keduanya ekivalen untuk observabel fisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Korespondensi Eksperimen Positron, Atom Hidrogen Dirac, dan Jembatan ke QED</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengaitkan teori medan Dirac dengan bukti eksperimental bersejarah (penemuan positron oleh Anderson, struktur halus hidrogen), membahas keterbatasan teori bebas, dan mengantar ke QED serta elektrolemah.</p>
  <details>
  <summary><h3>A. Penemuan Eksperimental Positron oleh Carl Anderson (1932)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan prediksi teoretis Dirac (Bab 6.C) dengan analisis jejak kamar kabut sinar kosmik Carl D. Anderson.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pelat timbal 6 mm di dalam kamar kabut bermedan magnetik 1.5 T.</li>
    <li>Arah kelengkungan jejak sebelum dan sesudah melewati pelat timbal membuktikan muatan +e dan arah datang.</li>
    <li>Estimasi massa mendekati massa elektron, bukan massa proton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r = p/(qB); &Delta;p/p &gt; 0 setelah menembus pelat Pb.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis mengapa kelengkungan lebih tajam setelah melewati pelat timbal menyingkirkan kemungkinan elektron bermuatan negatif yang bergerak ke arah sebaliknya. Sumber: Weinberg, S. (1995, The Quantum Theory of Fields, Volume I, Cambridge University Press, Bab 1, ISBN 978-0-521-55001-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jari-jari kelengkungan positron berenergi kinetik 63 MeV (m<sub>e</sub>c² = 0.511 MeV) dalam medan magnetik B = 1.5 T: r &asymp; p/(eB) &asymp; 0.14 m. Latihan: hitung energi kinetik proton dengan jari-jari kelengkungan sama dan jelaskan mengapa jejaknya akan jauh lebih tebal (ionisasi tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi prinsip fisik jejak Anderson; perkembangan detektor modern LHC di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.C dan 6.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arah muatan dapat ditentukan dari kelengkungan jejak tunggal tanpa mengetahui arah gerak partikel.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Eksak Atom Hidrogen Dirac dan Struktur Halus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan rumus energi eksak Sommerfeld–Dirac untuk potensial Coulomb &minus;Z&alpha;/r dan membandingkannya dengan data spektroskopi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak E<sub>n,j</sub> = mc² [1 + (Z&alpha; / (n &minus; (j+1/2) + &radic;((j+1/2)² &minus; Z²&alpha;²)))²]<sup>&minus;1/2</sup>.</li>
    <li>Ekspansi orde &alpha;⁴ mereproduksi koreksi relativistik, spin-orbit, dan Darwin sekaligus.</li>
    <li>Degenerasi tak terduga antara 2s<sub>1/2</sub> dan 2p<sub>1/2</sub> sebelum efek QED.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E<sub>n,j</sub> &asymp; mc²[1 &minus; (Z&alpha;)²/(2n²) &minus; (Z&alpha;)⁴/(2n³)(1/(j+1/2) &minus; 3/(4n))].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan batas keberlakuan Z&alpha; kurang dari 1 (Z kurang dari 137 untuk j = 1/2) di mana akar kuadrat menjadi imajiner pada model inti titik. Sumber: Bjorken, J. D., &amp; Drell, S. D. (1964, Relativistic Quantum Mechanics, McGraw-Hill, Bab 4, ISBN 07-005493-2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih energi struktur halus E(2p<sub>3/2</sub>) &minus; E(2p<sub>1/2</sub>) untuk hidrogen (Z = 1, &alpha; = 1/137.036): &Delta;E = m<sub>e</sub>c²&alpha;⁴/32 = 4.53&times;10<sup>&minus;5</sup> eV. Latihan: cek bahwa Z = 138 membuat &radic;(1 &minus; Z²&alpha;²) menjadi bilangan imajiner dan jelaskan peran ukuran inti berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek pergeseran Lamb (QED) maupun struktur hiperhalus (spin inti).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.D dan 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan persamaan Dirac memprediksi pemisahan 2s<sub>1/2</sub> &minus; 2p<sub>1/2</sub>; justru pergeseran Lamb adalah bukti efek radiatif QED.</p>
  </details>
  <details>
  <summary><h3>C. Uji Presisi Modern: Pergeseran Lamb dan Anomali (g &minus; 2) Elektron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggarisbawahi batas ketepatan persamaan Dirac bebas melalui dua penemuan eksperimental pasca-1947 yang melahirkan QED.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran Lamb 2s<sub>1/2</sub> &minus; 2p<sub>1/2</sub> &asymp; 1057 MHz (Willis Lamb &amp; Robert Retherford, 1947).</li>
    <li>Momen magnetik anomali elektron a<sub>e</sub> = (g &minus; 2)/2 &asymp; &alpha;/(2&pi;) &asymp; 0.0011614 (Julian Schwinger, 1948).</li>
    <li>Pengertian bahwa keduanya muncul dari kuantisasi medan foton dan fluktuasi vakum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a<sub>e</sub><sup>1-loop</sup> = &alpha;/(2&pi;) &asymp; 0.00116141; &Delta;&nu;<sub>Lamb</sub> &asymp; 1057 MHz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai prediksi Dirac murni (g = 2, &Delta;&nu;<sub>Lamb</sub> = 0) dengan nilai eksperimen presisi modern sebagai batas cakupan teori elektron bebas. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 6, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan pergeseran Lamb 1057 MHz ke satuan eV (&Delta;E = h&nu; = 4.37&times;10<sup>&minus;6</sup> eV) dan bandingkan rasio terhadap pemisahan struktur halus (4.37&times;10<sup>&minus;6</sup> / 4.53&times;10<sup>&minus;5</sup> &asymp; 9.6%). Latihan: hitung selisih persentase antara g = 2.0000 dan g = 2.00232.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan diagram simpul satu-loop Schwinger atau polarisasi vakum Uehling.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.B dan 20.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kegagalan g = 2 exact berarti persamaan Dirac salah; ia benar pada orde pohon (tree-level) QED.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Dasar Interaksi QED: L<sub>QED</sub> = L<sub>Dirac</sub> + L<sub>Maxwell</sub> &minus; e&psi;&#x304;A&#x338;&psi;</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara ringkas bagaimana medan Dirac terkuantisasi digabungkan dengan medan foton untuk membentuk Elektrodinamika Kuantum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian QED lengkap invarian gauge U(1).</li>
    <li>Simpul interaksi dasar &minus;ie&gamma;<sup>&mu;</sup> (satu garis foton, dua garis fermion).</li>
    <li>Ringkasan ketiga aturan Feynman QED (propagator elektron, propagator foton, simpul).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L<sub>QED</sub> = &psi;&#x304;(iD&#x338; &minus; m)&psi; &minus; (1/4)F<sub>&mu;&nu;</sub>F<sup>&mu;&nu;</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi turunan kovarian D<sub>&mu;</sub> = &#x2202;<sub>&mu;</sub> + ieA<sub>&mu;</sub> pada Lagrangian Dirac untuk memisahkan bagian bebas dan suku interaksi &minus;e&psi;&#x304;&gamma;<sup>&mu;</sup>&psi;A<sub>&mu;</sub>. Sumber: Peskin, M. E., &amp; Schroeder, D. V. (1995, An Introduction to Quantum Field Theory, Westview Press, Bab 4, ISBN 978-0-201-50397-5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambarkan topologi dasar dua proses paling sederhana yang muncul dari satu atau dua simpul QED: hamburan Compton (e<sup>&minus;</sup>&gamma; &rarr; e<sup>&minus;</sup>&gamma;) dan hamburan Bhabha (e<sup>&minus;</sup>e<sup>+</sup> &rarr; e<sup>&minus;</sup>e<sup>+</sup>). Latihan: verifikasi dimensi massa konstanta e = &radic;(4&pi;&alpha;) tak berdimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; perhitungan penampang lintang penuh QED berada pada buku lanjutan rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A dan 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan faktor simpul QED tanpa bilangan imajiner &minus;ie&gamma;<sup>&mu;</sup>.</p>
  </details>
  <details>
  <summary><h3>E. Peta Keterbatasan dan Jembatan Menuju Teori Elektrolemah (Buku 38)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan buku terhadap fenomena pelanggaran paritas maksimum dan teori elektrolemah SU(2)<sub>L</sub> &times; U(1)<sub>Y</sub>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa QED tidak dapat menjelaskan peluruhan beta neutron (n &rarr; p + e<sup>&minus;</sup> + &nu;&#x304;<sub>e</sub>).</li>
    <li>Peran komponen tangan kiri &psi;<sub>L</sub> dari Bab 12 dalam interaksi lemah.</li>
    <li>Daftar topik yang dialihkan ke Buku 38 (elektrolemah, boson W/Z, mekanisme Higgs).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U(1)<sub>EM</sub> (Dirac/QED) &sub; SU(2)<sub>L</sub> &times; U(1)<sub>Y</sub> (Buku 38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum secara jelas perbedaan antara gauge Abelian U(1) yang hanya melestarikan paritas dan gauge kiral non-Abelian yang dibahas di Buku 38. Sumber: Schwartz, M. D. (2014, Quantum Field Theory and the Standard Model, Cambridge University Press, Bab 29, ISBN 978-1-107-03473-0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat tabel pemetaan 3 baris yang mengaitkan konsep buku ini (proyektor P<sub>L</sub>, massa Dirac, invariansi gauge U(1)) dengan perluasannya di Buku 38 (doublet lemah, kopling Yukawa Higgs, pencampuran Weinberg). Latihan: identifikasi alasan mengapa massa fermion m&psi;&#x304;<sub>L</sub>&psi;<sub>R</sub> tidak invarian gauge di bawah SU(2)<sub>L</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan awal buku: tidak membahas mekanisme Higgs maupun matriks CKM/PMNS.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12 dan 20.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembahasan elektrolemah ke dalam buku medan Dirac bebas dan QED dasar.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Akhir: Peta Konsep Terpadu dan Daftar Cek Kesiapan Lanjutan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh alur konseptual dari aljabar Clifford hingga integral lintasan Grassmann dalam satu peta sintesis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur besar: Linearisasi &rarr; Kovariansi Lorentz &rarr; Spinor u, v &rarr; Solusi Energi Negatif &rarr; Kuantisasi Kanonik &rarr; Propagator &rarr; LSZ &amp; Integral Lintasan.</li>
    <li>Checklist keterampilan hitung wajib sebelum melangkah ke QED terinteraksi dan Model Standar.</li>
    <li>Ringkasan masalah terbuka yang belum terjawab oleh teori Dirac murni (sifat Dirac vs Majorana neutrino, asal-usul hierarki massa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>8 pilar kompetensi inti: Clifford, Lorentz, Spinor, PCT, CAR, S<sub>F</sub>, LSZ, Grassmann.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit ulang ketercapaian seluruh tujuan buku dari Bab 1 sampai Bab 20 dan kaitannya dengan rujukan utama Peskin &amp; Schroeder (1995, ISBN 978-0-201-50397-5), Schwartz (2014, ISBN 978-1-107-03473-0), dan Srednicki (2007, ISBN 978-0-521-86449-7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun satu latihan integrasi akhir: mulai dari L = &psi;&#x304;(i&#x2202;&#x338; &minus; m)&psi;, turunkan persamaan gerak, arus Noether, antikomutator kanonik, energi vakum normal-ordered, dan propagator Feynman ruang momentum dalam lima langkah berurutan. Latihan: identifikasi di langkah mana sifat antikomutasi Grassmann/operator menjadi krusial.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh Blueprint Buku 34; tidak menambah konsep fisika baru di luar sintesis.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–19 dan menutup estafet ke Buku 35 serta Buku 38.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap studi medan Dirac selesai hanya setelah hafal matriks gamma tanpa menguasai kuantisasi kanonik dan integral lintasan.</p>
  </details>
</details>

