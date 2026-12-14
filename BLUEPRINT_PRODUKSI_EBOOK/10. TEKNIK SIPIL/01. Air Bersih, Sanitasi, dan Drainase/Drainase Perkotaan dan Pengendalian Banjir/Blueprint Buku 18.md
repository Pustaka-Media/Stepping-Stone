<h1>EPA SWMM hingga InfoWorks ICM</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Pemodelan (EPA SWMM hingga InfoWorks ICM; kalibrasi hingga skenario; aplikasi: banjir hingga saluran hingga masterplan), aplikasi di Indonesia (konsultan, PUPR). TIDAK membahas SWMM dasar (dibahas di Buku 22, rumpun Rekayasa Sungai dan Pengendalian Banjir (SWMM hingga Pemodelan Drainase Terpadu))</p>

<details>
<summary><h2>Bab 1: Peta Pemodelan Dinamis EPA SWMM hingga InfoWorks ICM</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan kedudukan pemodelan hidraulik dinamis 1D EPA SWMM hingga 1D-2D InfoWorks ICM dalam alur kerja konsultan dan proyek drainase Kementerian PUPR.</p>

  <details>
  <summary><h3>A. Transisi dari hidrologi statis ke pemodelan hidraulik dinamis</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan peralihan dari perhitungan debit puncak sesaat menuju simulasi hidrograf tak tunak (unsteady) dalam jaringan saluran.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kondisi ketika metode statis tidak lagi memadai dan harus digantikan oleh model hidraulik dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan asumsi aliran seragam saat terjadi luapan</li>
    <li>Pengaruh efek balik (backwater) pada pertemuan saluran</li>
    <li>Representasi volume tampungan dinamis di dalam pipa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debit puncak statis Q<sub>p</sub> (m³/s) hanya menggambarkan nilai maksimum sesaat, sedangkan model dinamis menghitung Q(t) dan tinggi muka air h(t) sebagai fungsi waktu t (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simulasi dinamis apabila rasio volume tampungan jaringan terhadap volume banjir melebihi 10% atau terdapat aliran balik; susun hidrograf inflow terlebih dahulu sebelum menjalankan routing Saint-Venant.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kawasan memiliki volume limpasan 18.000 m³ selama 1 jam dan kapasitas tampung jaringan saluran 3.600 m³; rasio tampungan sebesar 3.600 ÷ 18.000 = 20% (&gt; 10%) sehingga wajib dimodelkan secara dinamis. Latihan: hitung rasio tampungan jika volume banjir 24.000 m³ dan volume saluran 1.800 m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas kriteria transisi pemodelan dinamis dan tidak membahas pengoperasian antarmuka SWMM dasar yang dibahas di Buku 22 maupun drainase umum di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Pemetaan transisi ini melandasi pemilihan mesin simulasi pada Subbab B; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 1–2.</p>

  </details>

  <details>
  <summary><h3>B. Spektrum kapabilitas 1D EPA SWMM hingga 1D-2D InfoWorks ICM</h3></summary>

  <p><strong>Brief:</strong> Membandingkan jangkauan analisis jaringan 1D EPA SWMM terhadap kopling permukaan 2D pada InfoWorks ICM untuk banjir perkotaan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih platform pemodelan yang sesuai antara jaringan saluran 1D murni atau simulasi luapan 1D-2D terkopel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi jaringan pipa dan saluran 1D di EPA SWMM</li>
    <li>Kopling mesh permukaan 2D tak terstruktur di InfoWorks ICM</li>
    <li>Kebutuhan data DEM resolusi tinggi untuk pemodelan 2D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model 1D menghitung debit Q (m³/s) dan kedalaman y (m) sepanjang sumbu saluran, sedangkan model 2D menghitung kedalaman h (m) serta vektor kecepatan (u, v) dalam m/s pada setiap elemen segitiga seluas A<sub>sel</sub> (m²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih EPA SWMM 1D untuk desain kapasitas saluran dan analisis HGL tanpa peta sebaran banjir permukaan detail; gunakan InfoWorks ICM 1D-2D ketika luapan manhole mengalir di jalan dan permukiman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesh 2D dengan luas elemen rata-rata A<sub>sel</sub> = 25 m² untuk zona rawan banjir seluas 1,5 km² (1.500.000 m²), jumlah elemen mesh diperkirakan 1.500.000 ÷ 25 = 60.000 sel. Latihan: hitung perkiraan jumlah sel jika A<sub>sel</sub> diperhalus menjadi 16 m² pada luas 0,8 km².</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada arsitektur kapabilitas 1D dan 1D-2D, tanpa membahas instalasi perangkat lunak maupun tutorial SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan spektrum model menentukan kebutuhan data spasial pada Bab 9; Sumber: Butler, D. et al. (2018), <em>Urban Drainage</em> (4th ed.), ISBN 978-1-4987-5058-5, Ch. 10–11.</p>

  </details>

  <details>
  <summary><h3>C. Alur kerja pemodelan drainase untuk konsultan dan proyek PUPR</h3></summary>

  <p><strong>Brief:</strong> Menyusun tahapan standar pemodelan dari pengumpulan data hingga rekomendasi masterplan sesuai praktik konsultan drainase di Indonesia.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang urutan kerja proyek pemodelan yang memenuhi kerangka acuan kerja (KAK) Kementerian PUPR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konseptualisasi sistem dan pengumpulan data primer-sekunder</li>
    <li>Kalibrasi dan validasi terhadap kejadian banjir historis</li>
    <li>Simulasi skenario intervensi hingga penyusunan masterplan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja proyek mencakup model dasar (baseline), metrik kalibrasi seperti NSE (tanpa satuan), dan skenario rencana dengan kala ulang T (tahun) sesuai Permen PU No. 12/PRT/M/2014.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model baseline terlebih dahulu, lakukan kalibrasi-validasi hingga memenuhi batas error kontinuitas (&le; 2%) dan statistik kalibrasi, lalu jalankan paket skenario intervensi untuk kala ulang 2, 5, 10, dan 25 tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika KAK mensyaratkan 4 kala ulang (2, 5, 10, 25 tahun) pada 1 kondisi eksisting dan 3 skenario masterplan, total simulasi produksi yang dijalankan adalah 4 × (1 + 3) = 16 kali simulasi. Latihan: hitung total simulasi jika ditambah 2 skenario perubahan iklim untuk 3 kala ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manajemen alur kerja pemodelan konsultan dan tidak mengulas prosedur lelang maupun penyusunan RAB fisik (Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Alur kerja ini menjadi kerangka utama penyusunan Masterplan pada Bab 15; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014 Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I & II.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan skema numerik eksplisit SWMM dan implisit InfoWorks ICM</h3></summary>

  <p><strong>Brief:</strong> Mengontraskan metode integrasi waktu eksplisit pada EPA SWMM dengan skema implisit pada InfoWorks ICM dalam menjaga kestabilan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan implikasi pemilihan langkah waktu Δt terhadap stabilitas numerik pada kedua mesin simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema eksplisit berbatas syarat Courant di EPA SWMM</li>
    <li>Skema implisit Newton-Raphson pada InfoWorks ICM</li>
    <li>Pengaruh langkah waktu terhadap akurasi puncak gelombang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Courant didefinisikan sebagai Cr = (v + √(g y)) × Δt ÷ Δx, dengan v kecepatan aliran (m/s), g = 9,81 m/s², y kedalaman (m), Δt langkah waktu (s), dan Δx panjang saluran (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada skema eksplisit SWMM, pertahankan Cr &le; 1 dengan memilih Δt &le; Δx ÷ (v + √(g y)); skema implisit ICM mengizinkan Cr &gt; 1 tanpa meledak, namun tetap dibatasi untuk menjaga akurasi fase gelombang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk saluran berpanjang Δx = 50 m, kecepatan v = 2,0 m/s, dan kedalaman y = 1,0 m, kecepatan rambat gelombang √(9,81 × 1,0) = 3,132 m/s, sehingga batas Δt maks = 50 ÷ (2,0 + 3,132) = 9,74 s. Latihan: hitung Δt maks jika Δx = 30 m, v = 1,5 m/s, dan y = 0,8 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis numerik dibatasi pada perbandingan kestabilan waktu 1D dan tidak menurunkan kode sumber solver Fortran/C++ internal maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Syarat stabilitas ini dijabarkan lebih lanjut pada Bab 4C; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan cakupan dari SWMM dasar (Buku 22) dan drainase umum (Buku 16)</h3></summary>

  <p><strong>Brief:</strong> Menegaskan batas materi Buku 18 agar berfokus pada pemodelan lanjutan, kalibrasi, dan skenario masterplan tanpa mengulang teori dasar.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan topik lanjutan pada Buku 18 secara terpisah dari materi Buku 16, Buku 17, dan Buku 22.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan desain hidraulika manual (Buku 16 dan 17)</li>
    <li>Pemisahan pengenalan antarmuka dasar SWMM (Buku 22)</li>
    <li>Fokus Buku 18 pada kalibrasi, 1D-2D, RTC, dan masterplan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 16 membahas sistem drainase umum, Buku 17 membahas hidrologi Rasional hingga HSPW, Buku 22 membahas pengenalan SWMM dasar, sedangkan Buku 18 memfokuskan pemodelan dinamis lanjutan hingga InfoWorks ICM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi terlebih dahulu apakah kebutuhan proyek cukup diselesaikan dengan rumus Manning/Rasional (Buku 16–17) atau memerlukan kalibrasi NSE, kopling 1D-2D, dan otomasi skenario (Buku 18).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam evaluasi 120 ruas saluran kota, 90 ruas tersier berluas &lt; 5 ha cukup dicek dengan Rasional (Buku 17), sedangkan 30 ruas primer-sekunder (30 ÷ 120 = 25% jaringan) dimodelkan dinamis dalam SWMM/ICM karena terdampak pasang surut. Latihan: hitung persentase ruas dinamis jika 45 dari 150 ruas terdampak backwater.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfungsi sebagai pagar cakupan seluruh buku dan secara tegas mengecualikan materi SWMM dasar (Buku 22) maupun konsep umum drainase (Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Pemetaan batas ini memandu pembaca saat melakukan verifikasi silang terhadap Buku 17 pada Bab 17D; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, ISBN 979-731-137-6, Bab 5 dan Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan Pengatur Hidrologi Dinamis: Sub-DAS dan Non-Linear Reservoir</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan transformasi hujan menjadi limpasan permukaan pada setiap sub-DAS menggunakan model tampungan non-linear dalam EPA SWMM dan InfoWorks ICM.</p>

  <details>
  <summary><h3>A. Model tampungan non-linear (non-linear reservoir) pada sub-DAS perkotaan</h3></summary>

  <p><strong>Brief:</strong> Membahas neraca massa dan persamaan aliran seragam Manning yang mengubah kedalaman genangan permukaan menjadi debit limpasan sub-DAS.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju limpasan permukaan dari sub-DAS berdasarkan selisih kedalaman air dan simpanan depresi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kontinuitas perubahan kedalaman permukaan d(d)/dt</li>
    <li>Persamaan debit limpasan Manning berbentuk non-linear</li>
    <li>Peran simpanan depresi d_p sebagai ambang awal limpasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam persamaan tampungan non-linear, i adalah intensitas hujan efektif (m/s), d kedalaman air di atas permukaan (m), d<sub>p</sub> simpanan depresi (m), W lebar sub-DAS (m), A luas sub-DAS (m²), n koefisien Manning, dan S kemiringan (m/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung debit limpasan sub-DAS menggunakan Q = (1 ÷ n) × W × (d − d<sub>p</sub>)<sup>5/3</sup> × S<sup>1/2</sup> untuk d &gt; d<sub>p</sub>, serta Q = 0 jika d &le; d<sub>p</sub>; integrasikan perubahan kedalaman Δd = (i − Q ÷ A) × Δt per langkah waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sub-DAS kedap air seluas A = 20.000 m² memiliki W = 200 m, n = 0,015, S = 0,01, d<sub>p</sub> = 0,002 m, dan kedalaman sesaat d = 0,008 m; maka d − d<sub>p</sub> = 0,006 m dan Q = (1 ÷ 0,015) × 200 × (0,006)<sup>5/3</sup> × (0,01)<sup>1/2</sup> = 66,667 × 200 × 0,0001981 × 0,1 = 0,264 m³/s. Latihan: hitung Q jika d meningkat menjadi 0,010 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Model tampungan non-linear menganggap hujan dan genangan seragam di seluruh sub-DAS dan tidak membahas antarmuka input sub-DAS SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Parameter lebar W yang dipakai di sini diturunkan metodenya pada Subbab B; Sumber: Rossman, L. A. &amp; Huber, W. C. (2016), <em>SWMM Reference Manual Volume I – Hydrology</em>, EPA/600/R-15/162A, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan lebar karakteristik W dan panjang aliran permukaan ekivalen</h3></summary>

  <p><strong>Brief:</strong> Menentukan lebar karakteristik W dari geometri sub-DAS dan panjang lintasan aliran permukaan maksimum guna merepresentasikan bentuk DAS.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung nilai awal lebar karakteristik W secara konsisten dari luas dan panjang aliran permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan W = A ÷ L_overland pada sub-DAS persegi</li>
    <li>Pengaruh jalur aliran terpanjang dari peta kontur</li>
    <li>Penyesuaian W untuk sub-DAS asimetris perkotaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>W adalah lebar karakteristik sub-DAS (m), A luas sub-DAS (m²), dan L<sub>o</sub> adalah panjang rata-rata lintasan aliran permukaan (m) sebelum air masuk ke saluran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur panjang aliran permukaan representatif L<sub>o</sub> pada peta GIS (umumnya 30–150 m di kawasan perkotaan), lalu hitung nilai awal W = A ÷ L<sub>o</sub>; untuk dua sisi jalan simetris, jumlahkan lebar efektif kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sub-DAS perumahan seluas A = 4,5 ha (45.000 m²) memiliki panjang lintasan aliran permukaan rata-rata L<sub>o</sub> = 90 m menuju saluran mikro; nilai awal lebar karakteristiknya adalah W = 45.000 ÷ 90 = 500 m. Latihan: hitung W jika A = 6 ha dan L<sub>o</sub> = 120 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Penaksiran W awal berlaku sebagai titik mulai sebelum kalibrasi dan tidak membahas digitasi poligon di GUI SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Nilai W ini memengaruhi sensitivitas puncak hidrograf yang diuji pada Subbab D; Sumber: Rossman, L. A. (2015), <em>SWMM User's Manual Version 5.1</em>, EPA-600/R-14/413b, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>C. Parameter kekasaran Manning (n_imp, n_perv) dan simpanan depresi</h3></summary>

  <p><strong>Brief:</strong> Menetapkan koefisien kekasaran permukaan kedap air, lolos air, serta kapasitas simpanan depresi dan persentase area kedap tanpa depresi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tiga sub-area hidrologis dalam sub-DAS dan menghitung simpanan depresi rata-rata tertimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian sub-area kedap berdepresi, kedap nol-depresi, dan lolos air</li>
    <li>Rentang nilai n_imp aspal/beton vs n_perv rumput/tanah</li>
    <li>Pengaruh %Zero-Imperv terhadap respons awal hujan ringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam SWMM, n<sub>imp</sub> dan n<sub>perv</sub> adalah koefisien Manning permukaan kedap dan lolos air, d<sub>p,imp</sub> dan d<sub>p,perv</sub> simpanan depresi (mm), serta f<sub>0</sub> fraksi area kedap tanpa simpanan depresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan fraksi kedap f<sub>imp</sub>, lalu hitung simpanan depresi rata-rata area kedap d<sub>p,rata</sub> = (1 − f<sub>0</sub>) × d<sub>p,imp</sub>; gunakan n<sub>imp</sub> (0,011–0,015) dan n<sub>perv</sub> (0,15–0,40) sesuai tutupan lahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sub-DAS memiliki 60% area kedap dengan d<sub>p,imp</sub> = 2,0 mm, f<sub>0</sub> = 25% (0,25), serta 40% area lolos air dengan d<sub>p,perv</sub> = 5,0 mm; simpanan depresi tertimbang seluruh sub-DAS adalah 0,60 × (1 − 0,25) × 2,0 + 0,40 × 5,0 = 0,90 + 2,00 = 2,90 mm. Latihan: hitung simpanan depresi tertimbang jika f<sub>0</sub> = 40%.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter permukaan dianggap konstan selama simulasi dan tidak mengulas desain perkerasan jalan atau drainase umum (Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Simpanan depresi bekerja berurutan sebelum atau bersama infiltrasi pada Bab 3; Sumber: Butler, D. et al. (2018), <em>Urban Drainage</em> (4th ed.), ISBN 978-1-4987-5058-5, Ch. 5.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas lebar W dan kemiringan S terhadap puncak hidrograf limpasan</h3></summary>

  <p><strong>Brief:</strong> Menganalisis perubahan debit puncak dan waktu puncak akibat variasi parameter gabungan (W × S^(1/2)) ÷ (A × n) pada model non-linear.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi arah dan besar perubahan waktu respons sub-DAS saat melakukan kalibrasi lebar W dan kemiringan S.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok parameter pengali alfa = (W × S^0,5) ÷ (A × n)</li>
    <li>Dampak penggandaan lebar W terhadap kecepatan naik hidrograf</li>
    <li>Batasan fisik kalibrasi kemiringan S dari DEM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pengaliran permukaan α = (W × S<sup>1/2</sup>) ÷ (A × n) memiliki satuan m<sup>−1/3</sup> s<sup>−1</sup> dan mengendalikan laju pengosongan tampungan permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi perubahan nilai α antara skenario sebelum dan sesudah kalibrasi dengan rasio α<sub>2</sub> ÷ α<sub>1</sub> = (W<sub>2</sub> ÷ W<sub>1</sub>) × (S<sub>2</sub> ÷ S<sub>1</sub>)<sup>1/2</sup> × (n<sub>1</sub> ÷ n<sub>2</sub>); pertahankan S tetap sesuai data DEM dan kalibrasikan W secara terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika W diubah dari 400 m menjadi 600 m dengan S, A, dan n tetap, maka rasio α<sub>2</sub> ÷ α<sub>1</sub> = 600 ÷ 400 = 1,50 (laju pengosongan permukaan meningkat 50%). Sebaliknya jika W tetap namun S dikoreksi dari 0,01 menjadi 0,0064, rasionya = √(0,0064 ÷ 0,01) = 0,80 (turun 20%). Latihan: hitung rasio α jika W naik 25% dan n naik 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas lokal ini tidak mencakup interaksi penuh dengan jaringan saluran bertekanan yang dibahas pada Bab 5 maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil sensitivitas W menjadi acuan langsung saat kalibrasi otomatis pada Bab 10B; Sumber: Rossman, L. A. &amp; Huber, W. C. (2016), <em>SWMM Reference Manual Volume I – Hydrology</em>, EPA/600/R-15/162A, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi deret waktu hujan IDF dan hujan historis ke simulasi kontinu</h3></summary>

  <p><strong>Brief:</strong> Mengonversi data curah hujan berdurasi pendek maupun deret waktu multi-kejadian menjadi objek time series yang sinkron dengan langkah waktu hidrologi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan deret waktu intensitas hujan dengan interval yang tepat untuk mencegah peloncatan volume hujan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan tipe data hujan INTENSITY vs VOLUME di SWMM</li>
    <li>Sinkronisasi interval pencatatan hujan Δt_rain dan langkah waktu basah</li>
    <li>Pemisahan periode kering (dry time step) pada simulasi tahunan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam simulasi kontinu, Δt<sub>rain</sub> adalah interval data hujan (menit), Δt<sub>wet</sub> langkah waktu saat hujan/limpasan (menit), dan Δt<sub>dry</sub> langkah waktu saat kering (jam), dengan kedalaman hujan blok P = i × (Δt<sub>rain</sub> ÷ 60) mm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan Δt<sub>wet</sub> &le; Δt<sub>rain</sub> agar tidak ada blok hujan yang terlewat; ubah data kedalaman hujan tiap interval menjadi intensitas i = P ÷ (Δt<sub>rain</sub> ÷ 60) mm/jam bila memilih format INTENSITY.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penakar hujan otomatis (ARR) mencatat kedalaman 12 mm pada interval Δt<sub>rain</sub> = 15 menit (0,25 jam); jika model memakai format INTENSITY, nilai yang dimasukkan adalah i = 12 ÷ 0,25 = 48 mm/jam, dan dengan Δt<sub>wet</sub> = 5 menit terdapat 15 ÷ 5 = 3 langkah hitung per blok. Latihan: konversikan hujan 9 mm berinterval 10 menit ke mm/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas integrasi deret waktu hujan ke mesin model dan tidak mengulas penurunan kurva IDF statistik yang sudah dibahas di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Deret waktu hujan yang tersusun menjadi masukan langsung bagi proses infiltrasi di Bab 3; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Ch. 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pemodelan Infiltrasi Dinamis: Horton, Green-Ampt, dan SCS Curve Number</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas formulasi matematis tiga metode infiltrasi utama dalam EPA SWMM dan InfoWorks ICM serta kalibrasinya pada tanah perkotaan di Indonesia.</p>

  <details>
  <summary><h3>A. Persamaan infiltrasi Horton dan pemulihan kapasitas selama periode kering</h3></summary>

  <p><strong>Brief:</strong> Menguraikan peluruhan eksponensial kapasitas infiltrasi Horton saat basah serta kurva pemulihan eksponensial selama jeda kering antar-hujan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas infiltrasi sesaat f(t) dan jumlah kapasitas yang pulih selama jeda antar-badai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter f0 (maksimum), fc (minimum), dan konstanta peluruhan k</li>
    <li>Bentuk integral kumulatif untuk langkah waktu diskret</li>
    <li>Regenerasi kapasitas infiltrasi dengan konstanta pengeringan kd</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f<sub>0</sub> adalah laju infiltrasi awal (mm/jam), f<sub>c</sub> laju infiltrasi akhir jenuh (mm/jam), k konstanta peluruhan (1/jam), dan t waktu sejak hujan dimulai (jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kapasitas infiltrasi sesaat dengan f(t) = f<sub>c</sub> + (f<sub>0</sub> − f<sub>c</sub>) × e<sup>−k×t</sup>; bila intensitas hujan i &lt; f(t), laju infiltrasi aktual sama dengan i, sedangkan jika i &ge; f(t), kelebihannya menjadi limpasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanah lempung berpasir memiliki f<sub>0</sub> = 75 mm/jam, f<sub>c</sub> = 10 mm/jam, dan k = 4,0 jam<sup>−1</sup>; pada t = 0,5 jam saat hujan jenuh, kapasitas infiltrasinya adalah f(0,5) = 10 + (75 − 10) × e<sup>−4×0,5</sup> = 10 + 65 × 0,13534 = 18,80 mm/jam. Latihan: hitung f(1,0) pada t = 1,0 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Horton bersifat empiris dan tidak melacak profil kelembaban tanah bertingkat; subbab ini tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Kinerja model empiris Horton dibandingkan langsung dengan model fisik Green-Ampt pada Subbab B; Sumber: Rossman, L. A. &amp; Huber, W. C. (2016), <em>SWMM Reference Manual Volume I – Hydrology</em>, EPA/600/R-15/162A, Ch. 4.</p>

  </details>

  <details>
  <summary><h3>B. Model fisik Green-Ampt: hisapan kapiler, konduktivitas jenuh, dan ponding</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan formulasi fisik Green-Ampt yang melacak pergerakan front pembasahan (wetting front) berdasarkan sifat fisik tanah.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung waktu genangan awal (ponding) dan laju infiltrasi kumulatif dengan persamaan Green-Ampt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hisapan kapiler Ψ, konduktivitas jenuh K_sat, dan defisit kelembaban θ_d</li>
    <li>Penentuan infiltrasi kumulatif saat ponding F_p</li>
    <li>Penyelesaian iteratif F(t) pada front pembasahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ψ adalah hisapan kapiler pada front pembasahan (mm), K<sub>sat</sub> konduktivitas hidraulik jenuh (mm/jam), θ<sub>d</sub> defisit kelembaban awal tanpa satuan, dan F(t) infiltrasi kumulatif (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika intensitas hujan i &gt; K<sub>sat</sub>, hitung infiltrasi kumulatif saat awal ponding dengan F<sub>p</sub> = (Ψ × θ<sub>d</sub>) ÷ (i ÷ K<sub>sat</sub> − 1); setelah ponding terjadi (t<sub>p</sub> = F<sub>p</sub> ÷ i), evaluasi laju kapasitas f = K<sub>sat</sub> × (1 + Ψ × θ<sub>d</sub> ÷ F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanah memiliki Ψ = 110 mm, K<sub>sat</sub> = 10 mm/jam, θ<sub>d</sub> = 0,25, dan menerima hujan i = 35 mm/jam; nilai i ÷ K<sub>sat</sub> = 3,5, sehingga F<sub>p</sub> = (110 × 0,25) ÷ (3,5 − 1) = 27,5 ÷ 2,5 = 11,0 mm, dan waktu ponding t<sub>p</sub> = 11,0 ÷ 35 = 0,314 jam (18,9 menit). Latihan: hitung F<sub>p</sub> jika i meningkat menjadi 50 mm/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Model Green-Ampt mengandaikan profil tanah homogen dan tidak mencakup aliran air tanah dalam atau SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Parameter fisik Green-Ampt dikontraskan dengan indeks Curve Number pada Subbab C; Sumber: Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, ISBN 0-07-010810-2, Ch. 4.</p>

  </details>

  <details>
  <summary><h3>C. Adaptasi metode SCS Curve Number kontinu pada SWMM dan InfoWorks ICM</h3></summary>

  <p><strong>Brief:</strong> Menguraikan cara kerja metode Curve Number di dalam mesin simulasi kontinu untuk menghitung infiltrasi inkremental tiap langkah waktu.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas simpanan tanah S dan infiltrasi inkremental pada skema CN kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi CN menjadi kapasitas simpanan tanah maksimum S</li>
    <li>Pembaruan kumulatif hujan dan limpasan tiap langkah waktu</li>
    <li>Pemulihan simpanan S selama periode kering di SWMM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CN adalah Curve Number (0–100), S kapasitas simpanan tanah maksimum (mm) dengan S = 25.400 ÷ CN − 254, dan P<sub>kum</sub> hujan kumulatif (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S = 25.400 ÷ CN − 254; dalam implementasi SWMM (tanpa abstraksi awal terpisah karena sudah diwakili d<sub>p</sub>), limpasan kumulatif Q<sub>kum</sub> = P<sub>kum</sub>² ÷ (P<sub>kum</sub> + S), sehingga infiltrasi inkremental pada langkah t adalah ΔF = ΔP − (Q<sub>kum,t</sub> − Q<sub>kum,t−1</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sub-DAS dengan CN = 80, diperoleh S = 25.400 ÷ 80 − 254 = 63,5 mm. Jika hujan kumulatif P<sub>kum</sub> mencapai 40 mm, limpasan kumulatifnya adalah Q<sub>kum</sub> = 40² ÷ (40 + 63,5) = 1.600 ÷ 103,5 = 15,46 mm, sehingga total terinfiltrasi adalah 40 − 15,46 = 24,54 mm. Latihan: hitung Q<sub>kum</sub> bila P<sub>kum</sub> mencapai 60 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Adaptasi kontinu CN pada model dinamis berbeda dari rumus kejadian tunggal HSS SCS di Buku 17 dan tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan sensitivitas ketiga metode infiltrasi pada tanah perkotaan dibahas pada Subbab D; Sumber: Rossman, L. A. &amp; Huber, W. C. (2016), <em>SWMM Reference Manual Volume I – Hydrology</em>, EPA/600/R-15/162A, Ch. 4.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas parameter infiltrasi pada tanah lempung dan aluvial perkotaan</h3></summary>

  <p><strong>Brief:</strong> Mengevaluasi pengaruh ketidakpastian konduktivitas jenuh K_sat dan laju infiltrasi akhir fc terhadap volume limpasan area lolos air.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengkuantifikasi perubahan volume limpasan permukaan akibat kesalahan penaksiran K_sat pada tanah dataran rendah Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi fc dan K_sat pada hujan durasi panjang</li>
    <li>Rentang infiltrasi tanah aluvial lempung di kota pantai Jawa</li>
    <li>Pengaruh pemadatan tanah perkotaan terhadap penurunan porositas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada hujan durasi panjang T<sub>d</sub> (jam) dengan intensitas konstan i &gt; K<sub>sat</sub>, total volume infiltrasi area lolos air seluas A<sub>perv</sub> (m²) didekati sebagai V<sub>inf</sub> ≈ K<sub>sat</sub> × T<sub>d</sub> × A<sub>perv</sub> ÷ 1.000 (m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji variasi K<sub>sat</sub> (atau f<sub>c</sub>) dalam rentang ±50% dari nilai awal pada simulasi hujan rencana; hitung selisih volume limpasan ΔV<sub>runoff</sub> = (ΔK<sub>sat</sub> × T<sub>d</sub> ÷ 1.000) × A<sub>perv</sub> untuk menilai urgensi uji lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Area taman lolos air seluas A<sub>perv</sub> = 50.000 m² menerima hujan 60 mm selama T<sub>d</sub> = 2 jam; jika K<sub>sat</sub> ditaksir 8 mm/jam (infiltrasi 16 mm), volume limpasan sekitar (60 − 16) ÷ 1.000 × 50.000 = 2.200 m³. Bila pemadatan tanah menurunkan K<sub>sat</sub> menjadi 3 mm/jam (infiltrasi 6 mm), limpasan naik menjadi (60 − 6) ÷ 1.000 × 50.000 = 2.700 m³ (+22,7%). Latihan: hitung kenaikan volume limpasan jika A<sub>perv</sub> = 80.000 m² dan K<sub>sat</sub> turun dari 10 ke 4 mm/jam selama 3 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan skenario sensitivitas mengasumsikan hujan melebihi kapasitas infiltrasi dan tidak mencakup drainase umum (Buku 16) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil uji sensitivitas menentukan prioritas survei tanah pada Subbab E; Sumber: Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, ISBN 978-0-07-135471-4, Ch. 4.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan model infiltrasi berdasarkan uji permeabilitas dan peta tanah</h3></summary>

  <p><strong>Brief:</strong> Menyusun kriteria pemilihan antara Horton, Green-Ampt, atau Curve Number sesuai ketersediaan data geoteknik dan pedologi di proyek PUPR.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode infiltrasi yang tepat dan mengonversi hasil uji double-ring infiltrometer atau sondir ke parameter model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi uji double-ring infiltrometer ke parameter Horton</li>
    <li>Pemanfaatan tekstur tanah USDA dan peta tanah untuk Green-Ampt</li>
    <li>Penggunaan Curve Number saat hanya tersedia peta tutupan lahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju infiltrasi konstan hasil uji double-ring infiltrometer f<sub>uji</sub> (mm/jam) merepresentasikan f<sub>c</sub> atau pendekatan K<sub>sat</sub> lapangan (sering dikalikan faktor reduksi 0,5 karena aliran lateral tak jenuh pada cincin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Green-Ampt bila tersedia data tekstur tanah dan kedalaman muka air tanah; gunakan Horton jika tersedia kurva uji infiltrometer lapangan; gunakan SCS-CN apabila proyek hanya memiliki peta tutupan lahan dan HSG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil uji double-ring infiltrometer menunjukkan laju stabil f<sub>uji</sub> = 24 mm/jam setelah 90 menit; dengan faktor koreksi aliran lateral 0,5 untuk pendekatan K<sub>sat</sub> Green-Ampt, diperoleh K<sub>sat</sub> = 0,5 × 24 = 12 mm/jam. Latihan: tentukan nilai K<sub>sat</sub> jika f<sub>uji</sub> = 18 mm/jam dengan faktor koreksi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan model infiltrasi pada perangkat lunak dinamis dan tidak mengulas prosedur pengujian mekanika tanah laboratorium maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Keluaran limpasan bersih dari Bab 2 dan Bab 3 diteruskan ke jaringan saluran Saint-Venant pada Bab 4; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, Hydrology &amp; Infiltration Models.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Saint-Venant 1D dan Skema Routing Jaringan Saluran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah persamaan pengatur aliran tak tunak 1D Saint-Venant serta penerapan skema numerik eksplisit SWMM dan implisit InfoWorks ICM.</p>

  <details>
  <summary><h3>A. Persamaan kontinuitas dan momentum Saint-Venant 1D lengkap</h3></summary>

  <p><strong>Brief:</strong> Menjabarkan hukum kekekalan massa dan kekekalan momentum untuk aliran saluran terbuka tidak seragam dan tak tunak.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan suku-suku persamaan Saint-Venant dan mengidentifikasi peran percepatan lokal, konvektif, tekanan, gravitasi, dan gesekan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kontinuitas perubahan luas basah terhadap waktu</li>
    <li>Lima suku pada persamaan momentum dinamis penuh</li>
    <li>Konversi suku gesekan S_f dengan persamaan Manning</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A adalah luas penampang basah (m²), Q debit (m³/s), x jarak (m), t waktu (s), y kedalaman aliran (m), S<sub>0</sub> kemiringan dasar saluran, S<sub>f</sub> kemiringan garis energi, dan g = 9,81 m/s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kontinuitas 1D adalah ∂A/∂t + ∂Q/∂x = 0, sedangkan persamaan momentum adalah ∂Q/∂t + ∂(Q²/A)/∂x + gA(∂y/∂x − S<sub>0</sub> + S<sub>f</sub>) = 0, dengan S<sub>f</sub> = (n² × Q × |Q|) ÷ (A² × R<sup>4/3</sup>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk saluran dengan Q = 4,0 m³/s, A = 2,5 m², jari-jari hidraulis R = 0,60 m, dan n = 0,015, kemiringan energi gesekan S<sub>f</sub> = (0,015² × 4,0 × 4,0) ÷ (2,5² × 0,60<sup>4/3</sup>) = 0,0036 ÷ (6,25 × 0,5061) = 0,001138 m/m. Latihan: hitung S<sub>f</sub> jika debit meningkat menjadi 5,0 m³/s pada luas dan R yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan Saint-Venant 1D mengasumsikan distribusi tekanan hidrostatis dan kecepatan seragam di penampang; tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Penyederhanaan suku-suku persamaan momentum ini menghasilkan tiga tingkat routing pada Subbab B; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 2.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Steady Flow, Kinematic Wave, dan Dynamic Wave</h3></summary>

  <p><strong>Brief:</strong> Membandingkan asumsi, kemampuan menangkap efek balik, dan kebutuhan komputasi ketiga metode routing dalam EPA SWMM.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih metode routing yang tepat berdasarkan kemiringan saluran dan keberadaan kontrol hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Steady Flow: translasi tanpa peredaman gelombang</li>
    <li>Kinematic Wave: S_f = S_0 tanpa efek backwater</li>
    <li>Dynamic Wave: solusi penuh untuk saluran datar dan percabangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Kinematic Wave, seluruh suku percepatan dan tekanan diabaikan sehingga S<sub>f</sub> = S<sub>0</sub>; pada Dynamic Wave, seluruh suku Saint-Venant dipertahankan sehingga aliran balik dapat merambat ke hulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Kinematic Wave hanya pada saluran miring bebas efek balik dan tanpa tekanan (surcharge); wajib pilih Dynamic Wave pada sistem drainase perkotaan Indonesia yang landai, berpercabangan melingkar, atau bermuara ke sungai/laut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah saluran primer sepanjang 1.000 m memiliki S<sub>0</sub> = 0,0002 (20 cm/km) dan mengalami kenaikan muka air hilir sebesar Δy = 0,60 m; gradien tekanan ∂y/∂x ≈ 0,60 ÷ 1.000 = 0,0006, yaitu 3 kali lebih besar daripada S<sub>0</sub>, sehingga Kinematic Wave gagal dan wajib memakai Dynamic Wave. Latihan: hitung rasio ∂y/∂x terhadap S<sub>0</sub> jika Δy = 0,40 m pada panjang 800 m dan S<sub>0</sub> = 0,00025.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan teori routing 1D dan tidak mencakup model 2D permukaan (Bab 7) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan Dynamic Wave menuntut pengendalian langkah waktu stabil pada Subbab C; Sumber: Rossman, L. A. (2015), <em>SWMM User's Manual Version 5.1</em>, EPA-600/R-14/413b, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>C. Diskretisasi ruang-waktu dan syarat stabilitas bilangan Courant (Cr &le; 1)</h3></summary>

  <p><strong>Brief:</strong> Menentukan batas langkah waktu Δt dan panjang ruas saluran Δx agar gelombang dinamis tidak mengalami osilasi numerik.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan Courant saluran terpendek dalam jaringan dan mengatur opsi Variable Time Step.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi ruas saluran kritis dengan waktu tempuh terpendek</li>
    <li>Penggunaan faktor keamanan Courant (0,50-0,75)</li>
    <li>Teknik Conduit Lengthening Time Step di EPA SWMM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Courant adalah Cr = c<sub>w</sub> × Δt ÷ L, dengan kecepatan rambat gelombang c<sub>w</sub> = v + √(g × A ÷ T<sub>w</sub>) dalam m/s, T<sub>w</sub> lebar muka air atas (m), dan L panjang konduit (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu tempuh batas tiap konduit Δt<sub>kritis</sub> = L ÷ (v + √(g × y)); aktifkan Variable Time Step dengan faktor Courant 0,75 atau gunakan Conduit Lengthening bila ada satu pipa sangat pendek yang memperlambat seluruh simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gorong-gorong pendek memiliki L = 12 m, v = 2,5 m/s, dan kedalaman y = 0,9 m; cepat rambat c<sub>w</sub> = 2,5 + √(9,81 × 0,9) = 2,5 + 2,971 = 5,471 m/s, sehingga Δt<sub>kritis</sub> = 12 ÷ 5,471 = 2,19 s (dengan faktor 0,75 menjadi 1,64 s). Latihan: hitung Δt<sub>kritis</sub> untuk saluran L = 20 m, v = 1,8 m/s, y = 1,2 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat Cr &le; 1 berlaku untuk integrasi eksplisit dan tidak membahas optimasi grid 2D (Bab 7E) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pengendalian Δt menjamin kestabilan saat memodelkan aliran balik pada Subbab D; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan aliran balik (backwater), percabangan, dan aliran terbalik</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan mekanisme perambatan elevasi muka air dari hilir ke hulu serta pembalikan arah debit (Q &lt; 0) saat muka air hilir lebih tinggi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva HGL dan mengidentifikasi terjadinya aliran balik maupun aliran terbalik di percabangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perambatan profil muka air M1 akibat hambatan hilir</li>
    <li>Pembagian debit dinamis pada simpul percabangan (looped network)</li>
    <li>Tanda negatif debit Q saat air mengalir ke arah hulu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi tak tunak, kemiringan energi lokal S<sub>f</sub> bergantung pada beda head piezometrik (H<sub>1</sub> − H<sub>2</sub>) ÷ L, dengan H = z + y (m) sebagai elevasi muka air di simpul hulu (1) dan hilir (2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda Q(t) pada tautan muara atau pertemuan saluran; apabila H<sub>2</sub> &gt; H<sub>1</sub> akibat banjir sungai utama atau pasang surut, persamaan momentum menghasilkan Q &lt; 0 (aliran terbalik ke hulu) kecuali dipasang flap gate.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpul hulu memiliki elevasi dasar z<sub>1</sub> = 2,00 m dan kedalaman y<sub>1</sub> = 0,80 m (H<sub>1</sub> = 2,80 m), sedangkan simpul hilir pada sungai penerima memiliki z<sub>2</sub> = 1,50 m dan kedalaman banjir y<sub>2</sub> = 1,65 m (H<sub>2</sub> = 3,15 m) sejauh L = 100 m; gradien hidraulik membalik (2,80 − 3,15) ÷ 100 = −0,0035 m/m sehingga terjadi aliran terbalik ke hulu. Latihan: hitung gradien hidraulik jika H<sub>1</sub> = 3,40 m dan H<sub>2</sub> = 3,15 m pada L = 100 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis 1D mengasumsikan pertemuan saluran diwakili satu elevasi simpul tunggal dan tidak membahas kopling 2D (Bab 7) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Interaksi aliran balik terhadap kondisi batas outfall dibahas lebih mendalam di Bab 8; Sumber: Butler, D. et al. (2018), <em>Urban Drainage</em> (4th ed.), ISBN 978-1-4987-5058-5, Ch. 7.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan suku inersia dan skema numerik eksplisit SWMM</h3></summary>

  <p><strong>Brief:</strong> Menguraikan algoritma prediktor-korektor Modified Euler pada rutin Extran EPA SWMM dan opsi peredaman suku inersia.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengatur opsi Inertial Terms (KEEP, DAMPEN, IGNORE) secara tepat untuk mengatasi osilasi transisi aliran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma iterasi head dan debit pada tiap langkah waktu</li>
    <li>Opsi DAMPEN saat bilangan Froude mendekati 1,0</li>
    <li>Transisi otomatis menuju kondisi aliran kritis dan normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Froude Fr = v ÷ √(g × D<sub>h</sub>) mengukur rasio kecepatan aliran terhadap cepat rambat gelombang, dengan D<sub>h</sub> = A ÷ T<sub>w</sub> sebagai kedalaman hidraulis (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan opsi Inertial Terms = DAMPEN pada jaringan perkotaan standar agar suku percepatan konvektif diredam bertahap saat 0,5 &lt; Fr &lt; 1,0; hindari IGNORE kecuali untuk saluran sangat curam yang mengalami osilasi parah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saluran persegi lebar b = 2,0 m dengan kedalaman y = 0,40 m dan debit Q = 1,40 m³/s, kecepatannya v = 1,40 ÷ (2,0 × 0,40) = 1,75 m/s dan D<sub>h</sub> = 0,40 m, sehingga Fr = 1,75 ÷ √(9,81 × 0,40) = 1,75 ÷ 1,981 = 0,883 (mendekati kritis, memicu peredaman DAMPEN). Latihan: hitung Fr jika y = 0,80 m pada Q dan b yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan suku inersia berlaku spesifik pada solver 1D EPA SWMM dan tidak membahas skema implisit ICM (Subbab F) atau SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan langsung terhadap metode penyelesaian implisit dijelaskan pada Subbab F; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>F. Skema implisit InfoWorks ICM pada jaringan saluran kompleks</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan metode skema beda hingga implisit empat-titik Preissmann dan iterasi Newton-Raphson pada mesin simulasi 1D InfoWorks ICM.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur toleransi konvergensi dan jumlah iterasi maksimum pada simulasi jaringan kompleks di InfoWorks ICM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema implisit Preissmann dan matriks sistem linear jarang</li>
    <li>Konvergensi iterasi Newton-Raphson pada sambungan struktur</li>
    <li>Keunggulan stabilitas pada langkah waktu lebih besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam skema implisit, residu massa ΔV<sub>node</sub> (m³) dan residu momentum dievaluasi pada iterasi ke-k hingga memenuhi toleransi relatif ε<sub>tol</sub> (umumnya 10<sup>−3</sup> hingga 10<sup>−4</sup>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur langkah waktu 1D InfoWorks ICM (misal 15–60 s) dengan tetap menjaga jumlah iterasi maksimum (misal 20–50) agar matriks Newton-Raphson konvergen pada perubahan operasi pompa atau pintu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika simulasi 24 jam (86.400 s) dijalankan dengan Δt = 30 s, terdapat 86.400 ÷ 30 = 2.880 langkah waktu; dibandingkan SWMM eksplisit berlangkah Δt = 2 s (43.200 langkah), jumlah langkah waktu ICM berkurang sebesar 43.200 ÷ 2.880 = 15 kali. Latihan: hitung jumlah langkah waktu untuk simulasi 12 jam pada Δt = 15 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan difokuskan pada parameter kontrol solver 1D InfoWorks ICM dan tidak membahas algoritma 2D SWE (Bab 7) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Stabilitas skema implisit ini sangat penting saat memodelkan saluran bertekanan di Bab 5; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, 1D Hydraulic Simulation Engine.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pemodelan Tekanan Penuh (Surcharge), Preissmann Slot, dan Banjir Luapan 1D</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku saluran tertutup saat debit melampaui kapasitas penuh, mekanisme Preissmann slot, dan representasi luapan permukaan pada model 1D.</p>

  <details>
  <summary><h3>A. Transisi aliran bebas ke aliran bertekanan pada saluran tertutup</h3></summary>

  <p><strong>Brief:</strong> Mengidentifikasi ambang debit penuh (Q_full) pada pipa atau gorong-gorong kotak serta perubahan gradien energi saat penuh.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas penuh pipa dan membedakan aliran bebas bertekanan atmosfer dari kondisi surcharge.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas maksimum pada rasio kedalaman 0,938D pipa bulat</li>
    <li>Peningkatan kehilangan energi saat saluran terisi penuh</li>
    <li>Lonjakan cepat muka air di manhole akibat berkurangnya lebar atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pipa bulat berdiameter D (m), luas penuh A<sub>full</sub> = (π ÷ 4) × D² dan jari-jari hidraulis penuh R<sub>full</sub> = D ÷ 4; debit penuh Q<sub>full</sub> = (1 ÷ n) × A<sub>full</sub> × R<sub>full</sub><sup>2/3</sup> × S<sub>0</sub><sup>1/2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Q<sub>full</sub> sebagai patokan awal; saat Q &gt; Q<sub>full</sub>, garis gradien hidraulik (HGL) naik di atas puncak (crown) pipa dan kapasitas hanya bertambah jika kemiringan energi S<sub>f</sub> &gt; S<sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa beton berdiameter D = 1,0 m (n = 0,013, S<sub>0</sub> = 0,002) memiliki A<sub>full</sub> = 0,7854 m² dan R<sub>full</sub> = 0,25 m; kapasitas penuhnya adalah Q<sub>full</sub> = (1 ÷ 0,013) × 0,7854 × (0,25)<sup>2/3</sup> × (0,002)<sup>1/2</sup> = 76,923 × 0,7854 × 0,39685 × 0,04472 = 1,072 m³/s. Latihan: hitung Q<sub>full</sub> jika D = 1,2 m dengan n dan S<sub>0</sub> yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan Q<sub>full</sub> memakai asumsi aliran seragam dan tidak membahas desain struktural pipa maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Mekanisme numerik untuk menangani transisi surcharge dijelaskan pada Subbab B; Sumber: Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, ISBN 978-0-07-135471-4, Ch. 6.</p>

  </details>

  <details>
  <summary><h3>B. Konsep Preissmann open slot dan lebar celah virtual pada SWMM vs ICM</h3></summary>

  <p><strong>Brief:</strong> Menguraikan teknik celah hipotetis sempit di puncak pipa tertutup agar persamaan aliran saluran terbuka tetap berlaku saat bertekanan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan lebar celah Preissmann terhadap cepat rambat gelombang tekanan dan pemilihan metode surcharge.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan celah sempit b_slot di bagian atas penampang tertutup</li>
    <li>Hubungan lebar celah dengan kecepatan gelombang c = √(g A / b_slot)</li>
    <li>Perbandingan metode EXTRAN vs SLOT di EPA SWMM 5.1/5.2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar celah virtual b<sub>slot</sub> (m) menentukan cepat rambat gelombang tekanan c = √(g × A<sub>full</sub> ÷ b<sub>slot</sub>) dalam m/s, dengan nilai standar SWMM membatasi c agar langkah waktu tetap stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode Surcharge = SLOT (Preissmann) atau EXTRAN di SWMM; pada InfoWorks ICM, aktifkan opsi Preissmann slot standar untuk menjaga transisi halus tanpa lonjakan tekanan sesaat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pipa berluas penuh A<sub>full</sub> = 0,7854 m² dimodelkan dengan celah virtual selebar b<sub>slot</sub> = 0,01 m, maka cepat rambat gelombang c = √(9,81 × 0,7854 ÷ 0,01) = √770,48 = 27,76 m/s. Latihan: hitung cepat rambat gelombang c jika b<sub>slot</sub> diperbesar menjadi 0,04 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Model Preissmann slot mengabaikan kompresibilitas udara terperangkap (geysering) dan tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Saat tekanan di simpul melebihi elevasi permukaan tanah, air meluap melalui mekanisme Subbab C; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>C. Pemodelan genangan permukaan 1D melalui ponded area pada junction</h3></summary>

  <p><strong>Brief:</strong> Mengatasi hilangnya volume air akibat luapan manhole dengan mendefinisikan luas tampungan permukaan (ponded area) di atas simpul.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tinggi dan volume genangan sementara di atas junction serta memilih opsi Allow Ponding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsekuensi volume air hilang jika Ponded Area = 0</li>
    <li>Penaksiran luas genangan A_pond dari peta kontur lokal</li>
    <li>Pengaliran kembali air genangan ke saluran saat surut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A<sub>pond</sub> adalah luas tampungan permukaan di atas simpul (m²), H<sub>rim</sub> elevasi bibir manhole/jalan (m), dan h<sub>genang</sub> = H − H<sub>rim</sub> kedalaman genangan permukaan (m), dengan volume V<sub>genang</sub> = A<sub>pond</sub> × h<sub>genang</sub> (m³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan opsi Allow Ponding dan isikan nilai A<sub>pond</sub> berdasarkan luas cekungan jalan sekitar simpul; hindari membiarkan A<sub>pond</sub> = 0 pada model 1D apabila ingin mengevaluasi durasi genangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah simpul jalan memiliki H<sub>rim</sub> = 4,50 m dan A<sub>pond</sub> = 800 m²; saat puncak banjir H mencapai 4,75 m, tinggi genangan permukaan adalah h<sub>genang</sub> = 4,75 − 4,50 = 0,25 m dengan volume tampungan sementara V<sub>genang</sub> = 800 × 0,25 = 200 m³. Latihan: hitung h<sub>genang</sub> jika V<sub>genang</sub> = 120 m³ pada A<sub>pond</sub> = 600 m².</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan ponded area 1D hanya menampung air secara vertikal di titik simpul dan tidak memodelkan aliran permukaan antar-jalan (Bab 7) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Luapan simpul ini juga dipengaruhi kehilangan energi lokal pada Subbab D; Sumber: Rossman, L. A. (2015), <em>SWMM User's Manual Version 5.1</em>, EPA-600/R-14/413b, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>D. Kehilangan energi di manhole (entrance, exit, dan bend headloss)</h3></summary>

  <p><strong>Brief:</strong> Menghitung kehilangan energi minor di sumur periksa (manhole) akibat penyempitan masuk, pelebaran keluar, dan pembelokan sudut saluran.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaplikasikan koefisien headloss K pada tautan konduit untuk merepresentasikan kehilangan energi di manhole.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien masuk K_entry, keluar K_exit, dan rata-rata K_avg</li>
    <li>Penambahan kehilangan energi akibat sudut belokan 45°-90°</li>
    <li>Dampak akumulatif headloss terhadap elevasi HGL hulu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan energi lokal h<sub>L</sub> (m) dinyatakan sebagai h<sub>L</sub> = K × (v² ÷ 2g), dengan K koefisien kehilangan tanpa satuan, v kecepatan aliran (m/s), dan g = 9,81 m/s².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan nilai K<sub>entry</sub> (0,2–0,5), K<sub>exit</sub> (0,5–1,0), dan K<sub>avg</sub> (akibat belokan atau pertemuan) pada properti konduit yang terhubung; jumlahkan seluruh K sebelum membandingkan HGL dengan muka jalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada manhole belokan 90° dengan v = 2,2 m/s, K<sub>entry</sub> = 0,5, dan K<sub>exit</sub> = 1,0 (K<sub>total</sub> = 1,5), tinggi kecepatan adalah v² ÷ 2g = 2,2² ÷ 19,62 = 0,247 m, sehingga kehilangan energi lokal h<sub>L</sub> = 1,5 × 0,247 = 0,370 m. Latihan: hitung h<sub>L</sub> jika v = 1,8 m/s dan K<sub>total</sub> = 1,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula K × v²/(2g) mengandaikan aliran penuh atau mendekati penuh di dalam ruang manhole dan tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Akumulasi headloss langsung menentukan profil garis energi pada Subbab E; Sumber: Butler, D. et al. (2018), <em>Urban Drainage</em> (4th ed.), ISBN 978-1-4987-5058-5, Ch. 7.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi garis gradien hidraulik (HGL) terhadap elevasi permukaan jalan</h3></summary>

  <p><strong>Brief:</strong> Menilai keamanan kapasitas saluran tertutup berdasarkan jarak bebas antara elevasi HGL puncak dan elevasi perkerasan jalan atau bibir manhole.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih bebas (freeboard) HGL dan mengidentifikasi segmen kritis yang berisiko mengalami luapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan profil HGL memanjang dari hilir ke hulu</li>
    <li>Pemeriksaan ambang aman terhadap permukaan jalan (rim elevation)</li>
    <li>Identifikasi titik kemacetan hidraulik (bottleneck) jaringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis gradien hidraulik HGL (m) adalah elevasi muka air piezometrik di setiap simpul; freeboard jalan adalah F<sub>jalan</sub> = E<sub>rim</sub> − HGL<sub>maks</sub> (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot profil HGL sepanjang jalur saluran utama dari outfall ke hulu pada puncak badai; nyatakan segmen aman jika F<sub>jalan</sub> &ge; 0,30 m sesuai kriteria desain saluran tertutup dan tandai segmen dengan F<sub>jalan</sub> &le; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah manhole memiliki E<sub>rim</sub> = 5,20 m, elevasi puncak pipa (crown) = 4,10 m, dan simulasi menghasilkan HGL<sub>maks</sub> = 4,85 m; pipa mengalami surcharge setinggi 4,85 − 4,10 = 0,75 m, namun freeboard terhadap muka jalan masih tersisa F<sub>jalan</sub> = 5,20 − 4,85 = 0,35 m (&ge; 0,30 m, aman dari luapan). Latihan: hitung F<sub>jalan</sub> jika HGL<sub>maks</sub> naik menjadi 5,32 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi HGL 1D tidak menggambarkan kedalaman genangan di luar koridor jalan apabila air meluap (Bab 7) dan tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pengendalian HGL melalui pintu, pelimpah, dan pompa dibahas pada Bab 6; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Struktur Pengendali Aliran: Pintu, Pelimpah, Orifice, dan Stasiun Pompa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas formulasi hidraulika dan pemodelan struktur pengendali aktif maupun pasif dalam EPA SWMM dan InfoWorks ICM.</p>

  <details>
  <summary><h3>A. Formulasi hidraulika pelimpah (transversal, samping, dan V-notch)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan persamaan debit pelimpah ambang lebar, tajam, pelimpah samping, serta koreksi aliran tenggelam (Villemonte) dalam mesin simulasi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung debit pelimpah bebas dan terkoreksi tenggelam pada pemodelan kolam retensi atau saluran pembagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan pelimpah persegi Q = Cd × L × H^(3/2)</li>
    <li>Faktor reduksi aliran tenggelam Villemonte</li>
    <li>Pemodelan pelimpah samping (sideflow weir) pada saluran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C<sub>d</sub> adalah koefisien debit pelimpah, L panjang efektif mercu (m), H<sub>1</sub> tinggi tekan hulu di atas mercu (m), dan H<sub>2</sub> tinggi tekan hilir di atas mercu (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pelimpah persegi bebas (H<sub>2</sub> &le; 0), hitung Q<sub>bebas</sub> = C<sub>d</sub> × L × H<sub>1</sub><sup>3/2</sup>; bila muka air hilir melampaui mercu (H<sub>2</sub> &gt; 0), kalikan dengan faktor koreksi Villemonte F<sub>v</sub> = [1 − (H<sub>2</sub> ÷ H<sub>1</sub>)<sup>1,5</sup>]<sup>0,385</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelimpah persegi dengan C<sub>d</sub> = 1,70 dan L = 4,0 m memiliki H<sub>1</sub> = 0,80 m dan H<sub>2</sub> = 0,40 m; debit bebasnya Q<sub>bebas</sub> = 1,70 × 4,0 × 0,80<sup>1,5</sup> = 6,80 × 0,7155 = 4,866 m³/s, faktor Villemonte F<sub>v</sub> = [1 − (0,40 ÷ 0,80)<sup>1,5</sup>]<sup>0,385</sup> = (1 − 0,3536)<sup>0,385</sup> = 0,6464<sup>0,385</sup> = 0,845, sehingga Q<sub>aktual</sub> = 4,866 × 0,845 = 4,112 m³/s. Latihan: hitung Q<sub>aktual</sub> jika H<sub>2</sub> = 0,20 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan di atas berlaku untuk kondisi aliran melimpah stabil dan tidak membahas desain struktur beton pelimpah (Buku 16) maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pelimpah sering dipasangkan dengan pintu atau orifice pengatur dasar yang dibahas pada Subbab B; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 6.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan bukaan pintu dan orifice pada kondisi bebas dan tenggelam</h3></summary>

  <p><strong>Brief:</strong> Menguraikan perhitungan debit melalui bukaan pintu sorong bawah (underflow gate) dan orifice lingkaran atau persegi pada kolam detensi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan rezim aliran orifice penuh terhadap aliran saluran terbuka sebagian dan menghitung debit keluarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Torricelli Q = Cd × A_o × √(2 g Δh)</li>
    <li>Penentuan beda tinggi tekan Δh pada kondisi bebas vs tenggelam</li>
    <li>Pengaturan koefisien kontraksi pada pintu sorong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C<sub>d</sub> adalah koefisien debit orifice (umumnya 0,60–0,65), A<sub>o</sub> luas bukaan (m²), g = 9,81 m/s², dan Δh tinggi tekan efektif (m) diukur ke pusat bukaan (bebas) atau selisih elevasi hulu-hilir (tenggelam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah elevasi hilir berada di atas puncak bukaan orifice; jika bebas, gunakan Δh = H<sub>hulu</sub> − Z<sub>pusat</sub>, sedangkan jika tenggelam penuh, gunakan Δh = H<sub>hulu</sub> − H<sub>hilir</sub> dalam rumus Q = C<sub>d</sub> × A<sub>o</sub> × √(2 × g × Δh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah orifice persegi berukuran 0,80 m × 0,50 m (A<sub>o</sub> = 0,40 m²) dengan C<sub>d</sub> = 0,62 beroperasi dalam kondisi tenggelam dengan H<sub>hulu</sub> = 3,20 m dan H<sub>hilir</sub> = 2,40 m (Δh = 0,80 m); debit keluarannya Q = 0,62 × 0,40 × √(2 × 9,81 × 0,80) = 0,248 × 3,962 = 0,983 m³/s. Latihan: hitung Q jika Δh turun menjadi 0,45 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan mengasumsikan tinggi tekan cukup untuk mencegah pusaran udara (vortex) dan tidak membahas SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Bukaan orifice dapat dimodulasi secara dinamis melalui aturan kendali RTC pada Subbab D; Sumber: Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, ISBN 978-0-07-135471-4, Ch. 7.</p>

  </details>

  <details>
  <summary><h3>C. Pemodelan kurva pompa (Type 1-4 SWMM dan pompa ICM) serta siklus nyala-mati</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan representasi kurva kinerja pompa (head-discharge), volume kolam isap (wet well), serta ambang elevasi nyala (start-up) dan mati (shut-off).</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe kurva pompa dan menghitung volume minimum wet well untuk mencegah siklus nyala-mati berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kurva pompa Type 1-4 di EPA SWMM</li>
    <li>Penentuan elevasi nyala (H_on) dan mati (H_off) pompa</li>
    <li>Pencegahan short-cycling pada kolam isap sempit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q<sub>p</sub> adalah kapasitas pompa (m³/s), H<sub>statis</sub> beda elevasi buang terhadap kolam isap (m), V<sub>wet</sub> volume aktif antara H<sub>on</sub> dan H<sub>off</sub> (m³), dan t<sub>siklus</sub> periode siklus minimum (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva Type 3 (Head vs Discharge) untuk pemodelan pompa sentrifugal/aksial realistis; hitung volume aktif minimum wet well dengan V<sub>wet,min</sub> = (Q<sub>p</sub> × t<sub>siklus</sub>) ÷ 4 agar frekuensi start motor tidak melampaui batas pabrikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun pompa drainase memiliki kapasitas Q<sub>p</sub> = 2,0 m³/s dan batas siklus motor paling cepat setiap t<sub>siklus</sub> = 600 s (6 start/jam); volume aktif wet well minimum yang harus disediakan adalah V<sub>wet,min</sub> = (2,0 × 600) ÷ 4 = 300 m³. Jika luas kolam isap 150 m², beda elevasi H<sub>on</sub> − H<sub>off</sub> minimal = 300 ÷ 150 = 2,0 m. Latihan: hitung V<sub>wet,min</sub> jika Q<sub>p</sub> = 1,5 m³/s dan t<sub>siklus</sub> = 480 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan ini berfokus pada representasi hidraulika pompa di SWMM/ICM dan tidak membahas desain mekanikal-elektrikal atau SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Operasi bertahap multi-pompa diatur lebih fleksibel menggunakan aturan kendali pada Subbab D; Sumber: Rossman, L. A. (2015), <em>SWMM User's Manual Version 5.1</em>, EPA-600/R-14/413b, Ch. 3 &amp; 5.</p>

  </details>

  <details>
  <summary><h3>D. Aturan kendali waktu nyata (Real-Time Control / RTC) berbasis elevasi</h3></summary>

  <p><strong>Brief:</strong> Menyusun logika kontrol IF-THEN-ELSE untuk mengatur bukaan pintu, tinggi mercu pelimpah, atau status pompa secara dinamis selama simulasi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat merumuskan aturan RTC berbasis kondisi muka air hulu dan hilir serta memverifikasi dampaknya terhadap pengurangan genangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur logika kondisi IF-AND-THEN-ELSE pada SWMM/ICM</li>
    <li>Koordinasi pembukaan pintu terhadap pasang surut hilir</li>
    <li>Pengaturan pompa bertingkat (lead-lag pump staging)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel kendali u(t) bernilai 0 (tertutup/mati) hingga 1 (terbuka penuh/hidup) berdasarkan variabel sensor H<sub>hulu</sub>(t), H<sub>hilir</sub>(t), atau waktu simulasi t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan aturan berurutan dengan prioritas eksplisit (RULE 1, RULE 2); selalu sertakan zona penyangga (deadband) antara kondisi buka dan tutup agar pompa atau pintu tidak berosilasi di satu elevasi ambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kolam retensi memakai pompa 1 m³/s yang aktif saat H &ge; 2,50 m dan mati saat H &le; 1,80 m (deadband = 0,70 m); jika inflow konstan 0,60 m³/s masuk ketika pompa menyala, laju penurunan volume adalah 1,00 − 0,60 = 0,40 m³/s. Pada luas kolam 2.000 m², waktu operasi hingga pompa mati adalah (2.000 × 0,70) ÷ 0,40 = 3.500 s (58,3 menit). Latihan: hitung waktu operasi jika inflow menjadi 0,75 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan RTC di sini diasumsikan bekerja tanpa keterlambatan telemetri dan tidak membahas pemrograman PLC lapangan maupun SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Dampak operasi RTC cepat terhadap kestabilan solusi numerik diulas pada Subbab E; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, Real-Time Control (RTC).</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas numerik saat operasi pompa dan pintu berlangsung cepat</h3></summary>

  <p><strong>Brief:</strong> Mencegah ketidakstabilan langkah waktu dan lonjakan debit semu (numerical spikes) akibat perubahan mendadak status pengendali.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis osilasi pompa/pintu dan menerapkan laju perubahan bertahap (ramping) atau waktu tunda pengendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan debit akibat perubahan bukaan 0 ke 1 dalam satu langkah</li>
    <li>Pengaturan laju buka-tutup bertahap (modulated control)</li>
    <li>Pengecilan langkah waktu pelaporan dan simulasi saat transien</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan pengaturan Δu ÷ Δt (1/s) menyatakan kecepatan aktuator pintu atau pompa; perubahan seketika Δu = 1 dalam 1 langkah Δt menimbulkan gelombang kejut numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi laju bukaan pintu menggunakan kurva modulasi atau PID sederhana, perbesar volume wet well minimal, dan periksa grafik Q(t) pompa pada interval pelaporan rapat (1–5 menit) untuk memastikan tidak ada osilasi gergaji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pintu pengendali dengan waktu buka penuh 120 s (Δu ÷ Δt = 1 ÷ 120 s<sup>−1</sup>) yang disimulasikan pada langkah waktu Δt = 15 s mengalami perubahan bukaan per langkah sebesar Δu = 15 ÷ 120 = 0,125 (12,5% per langkah), jauh lebih stabil daripada bukaan instan 100%. Latihan: hitung Δu per langkah jika waktu buka pintu 180 s pada Δt = 30 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik stabilisasi numerik pengendali 1D dan tidak mengulas desain hidromekanik pintu atau SWMM dasar (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Pengendali yang stabil sangat krusial sebelum jaringan 1D dikopel dengan permukaan 2D pada Bab 7; Sumber: Rossman, L. A. (2017), <em>SWMM Reference Manual Volume II – Hydraulics</em>, EPA/600/R-17/111, Ch. 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pemodelan Permukaan 2D (Shallow Water Equations) dan Kopling 1D-2D InfoWorks ICM</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perumusan aliran permukaan 2D berbasis Shallow Water Equations, pembentukan mesh segitiga tak terstruktur, serta mekanisme pertukaran debit antara jaringan saluran 1D dan permukaan tanah 2D di InfoWorks ICM.</p>

  <details>
  <summary><h3>A. Persamaan Air Dangkal 2D (2D Shallow Water Equations) dan skema volume hingga</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan persamaan konservasi massa dan momentum dua dimensi yang dirata-ratakan terhadap kedalaman untuk mensimulasikan genangan permukaan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami asumsi hidrostatis pada persamaan SWE 2D serta perbedaan skema volume hingga dalam memodelkan aliran banjir perkotaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi distribusi tekanan hidrostatis dan kecepatan seragam arah vertikal</li>
    <li>Persamaan kontinuitas dan momentum arah x serta arah y</li>
    <li>Kemampuan skema volume hingga dalam menangani aliran transkritis dan wetting-drying</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman air permukaan dinyatakan dengan h (m), komponen kecepatan arah x dan y adalah u dan v (m/s), elevasi dasar z<sub>0</sub> (m), serta kemiringan gesek S<sub>fx</sub> dan S<sub>fy</sub> (tanpa dimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kontinuitas 2D berbentuk ∂h/∂t + ∂(hu)/∂x + ∂(hv)/∂y = q<sub>in</sub>, sedangkan momentum arah x memuat suku percepatan lokal, konveksi, kemiringan muka air g·h·∂(h+z<sub>0</sub>)/∂x, dan gesekan Manning S<sub>fx</sub> = n²·u·√(u²+v²)/h<sup>4/3</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu sel seluas A = 25 m², jika kedalaman h = 0,40 m, n = 0,030, u = 0,80 m/s, dan v = 0,60 m/s, maka magnitudo kecepatan √(0,80² + 0,60²) = 1,00 m/s dan S<sub>fx</sub> = 0,030² × 0,80 × 1,00 ÷ 0,40<sup>4/3</sup> = 0,00072 ÷ 0,2947 = 0,00244. Latihan: hitung S<sub>fx</sub> bila n = 0,025 dan u = 1,20 m/s, v = 0,50 m/s pada h = 0,50 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas persamaan 2D SWE pada mesin InfoWorks ICM dan tidak membahas pemodelan sungai 2D murni untuk bendungan jebol tanpa jaringan drainase.</p>

  <h4>Keterkaitan</h4>
  <p>Persamaan dasar 2D ini menjadi landasan diskretisasi mesh segitiga pada Subbab B; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Simulation Engine</em>.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan mesh segitiga tak terstruktur dan breaklines (jalan, tanggul, bangunan)</h3></summary>

  <p><strong>Brief:</strong> Menguraikan teknik penyusunan mesh segitiga adaptif menggunakan garis batas (breaklines) agar geometri jalan, trotoar, dan tanggul terwakili akurat.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang zona mesh 2D dengan resolusi berjenjang dan menyematkan breaklines tanpa menciptakan elemen segitiga bersudut lancip ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan luas elemen maksimum dan minimum per zona tata guna lahan</li>
    <li>Pemasangan breaklines sepanjang as jalan, tepi kanal, dan puncak tanggul</li>
    <li>Penghindaran sliver triangles yang memicu pengecilan time step</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas elemen mesh maksimum A<sub>max</sub> (m²) menentukan batas atas ukuran segitiga, sedangkan sudut minimum elemen θ<sub>min</sub> (°) mengendalikan kualitas numerik triangulasi Delaunay.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan A<sub>max</sub> = 10–25 m² pada koridor jalan atau permukiman padat dan 100–400 m² pada ruang terbuka hijau; jaga sudut segitiga θ<sub>min</sub> ≥ 20° serta pastikan jarak antar-simpul breakline konsisten dengan ukuran sel target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk zona jalan seluas 120.000 m² dengan target rata-rata luas elemen A<sub>sel</sub> = 15 m² dan taman seluas 300.000 m² dengan A<sub>sel</sub> = 150 m², jumlah elemen diperkirakan (120.000 ÷ 15) + (300.000 ÷ 150) = 8.000 + 2.000 = 10.000 sel. Latihan: hitung total sel bila zona jalan seluas 90.000 m² memakai A<sub>sel</sub> = 12 m² dan taman 240.000 m² memakai A<sub>sel</sub> = 120 m².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembentukan mesh permukaan 2D di InfoWorks ICM dan tidak membahas meshing hidrodinamika laut lepas pantai.</p>

  <h4>Keterkaitan</h4>
  <p>Kualitas mesh pada subbab ini menentukan akurasi pertukaran debit kopling 1D-2D pada Subbab C; Sumber: Butler et al. (2018), <em>Urban Drainage</em>, Ch. 20.</p>

  </details>

  <details>
  <summary><h3>C. Kopling 1D-2D pada manhole (weir/orifice coupling) dan saluran terbuka (bank coupling)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan formulasi pertukaran aliran dua arah antara jaringan 1D (manhole dan saluran terbuka) dengan elemen mesh permukaan 2D.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe sambungan manhole (Flood Type 2D) dan bank line saluran terbuka beserta koefisien debitnya secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan pelimpah (weir) saat air keluar dari bibir manhole ke permukaan 2D</li>
    <li>Persamaan orifis saat tinggi genangan permukaan melampaui ambang transisi</li>
    <li>Kopling lateral sepanjang tebing saluran terbuka (inline bank line)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debit pertukaran Q<sub>ex</sub> (m³/s) dihitung dari beda elevasi muka air 1D H<sub>1D</sub> (m) dan elevasi muka air 2D H<sub>2D</sub> (m) terhadap elevasi bibir manhole atau tanggul z<sub>crest</sub> (m) dengan keliling bukaan P<sub>m</sub> (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi aliran bebas (H<sub>2D</sub> ≤ z<sub>crest</sub>), Q<sub>ex</sub> = C<sub>d</sub>·P<sub>m</sub>·√(2g)·(H<sub>1D</sub> − z<sub>crest</sub>)<sup>3/2</sup> atau dibatasi persamaan orifis ketika kedalaman tinggi; untuk tebing saluran terbuka, diskretisasikan sepanjang segmen tanggul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah manhole berdiameter D = 0,80 m memiliki keliling P<sub>m</sub> = π × 0,80 = 2,513 m dan elevasi tutup z<sub>crest</sub> = +4,50 m. Jika H<sub>1D</sub> = +4,75 m dan H<sub>2D</sub> = +4,50 m dengan C<sub>d</sub> = 0,55, maka head h = 0,25 m dan Q<sub>ex</sub> = 0,55 × 2,513 × √(19,62) × 0,25<sup>1,5</sup> = 1,382 × 4,429 × 0,125 = 0,765 m³/s. Latihan: hitung Q<sub>ex</sub> jika D = 1,00 m dan H<sub>1D</sub> = +4,70 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kopling 1D-2D di InfoWorks ICM dan tidak membahas fitur 1D ponding sederhana di EPA SWMM yang sudah dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Akurasi kopling turut dipengaruhi oleh representasi tapak bangunan di sekitar manhole yang dibahas pada Subbab D; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, 2D &amp; 1D-2D Simulation Engine.</p>

  </details>

  <details>
  <summary><h3>D. Representasi bangunan: void (lubang mesh) vs kekasaran tinggi vs porositas</h3></summary>

  <p><strong>Brief:</strong> Membandingkan tiga pendekatan pemodelan massa bangunan di dalam domain 2D: pemotongan mesh (void), peningkatan nilai Manning n, dan zona porositas.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih representasi bangunan yang sesuai dengan skala studi dan ketelitian data tapak bangunan perkotaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode building void untuk memblokir aliran secara fisik pada koridor padat</li>
    <li>Metode high roughness (Manning n tinggi) untuk menyederhanakan aliran menembus persil</li>
    <li>Metode porous polygon untuk blok permukiman dengan celah gang sempit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porositas φ (0 &lt; φ ≤ 1) menyatakan fraksi luas area yang dapat dilalui air pada sebuah poligon blok permukiman, sedangkan kekasaran ekuivalen n<sub>b</sub> (s/m<sup>1/3</sup>) merepresentasikan hambatan gesek blok bangunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan void apabila peta tapak bangunan rinci tersedia dan ukuran sel lebih kecil dari lebar gang; gunakan poligon berporositas φ = 1 − (A<sub>bangunan</sub> / A<sub>blok</sub>) untuk studi masterplan skala kota agar jumlah sel tetap terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu blok permukiman seluas A<sub>blok</sub> = 10.000 m² ditempati tapak bangunan seluas A<sub>bangunan</sub> = 6.200 m². Porositas efektif blok tersebut adalah φ = 1 − (6.200 ÷ 10.000) = 0,38 (38% ruang terbuka bagi aliran). Latihan: hitung porositas φ jika luas bangunan 4.500 m² pada blok 7.500 m².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas representasi bangunan dalam mesh 2D dan tidak membahas pembebanan struktur bangunan terhadap gaya hidrodinamis banjir.</p>

  <h4>Keterkaitan</h4>
  <p>Pilihan metode bangunan berdampak langsung pada ukuran elemen minimum dan time step simulasi pada Subbab E; Sumber: Butler et al. (2018), Ch. 20.</p>

  </details>

  <details>
  <summary><h3>E. Pengaturan time step 2D, kondisi Courant 2D, dan percepatan GPU InfoWorks ICM</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan pengaturan time step adaptif 2D berbasis syarat stabilitas Courant–Friedrichs–Lewy (CFL) serta pemanfaatan komputasi GPU.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas time step 2D berdasarkan luas elemen minimum dan memanfaatkan GPU untuk memangkas durasi simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat stabilitas CFL dua dimensi yang menggabungkan kecepatan aliran dan celeritas gelombang</li>
    <li>Pengaturan multiplier time step dan batas minimum kedalaman wetting-drying</li>
    <li>Efisiensi komputasi GPU CUDA dibandingkan CPU multi-core pada model kota besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Courant 2D dinyatakan dengan Cr = (√(u²+v²) + √(gh))·Δt / ΔL<sub>min</sub>, dengan ΔL<sub>min</sub> (m) adalah panjang karakteristik elemen segitiga terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga Cr ≤ 1,0 untuk skema eksplisit atau ikuti ambang adaptif mesin volume hingga InfoWorks ICM; pilih Δt awal 1–5 s dan pastikan mesin membagi Δt<sub>2D</sub> otomatis saat kecepatan lokal melonjak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika elemen segitiga terkecil memiliki ΔL<sub>min</sub> = 2,0 m, kedalaman maksimum h = 1,20 m, dan kecepatan v = 1,50 m/s, maka celeritas c = √(9,81 × 1,20) = 3,43 m/s. Untuk Cr ≤ 0,80, batas Δt = 0,80 × 2,0 ÷ (1,50 + 3,43) = 1,60 ÷ 4,93 = 0,325 s. Latihan: hitung batas Δt jika ΔL<sub>min</sub> = 3,0 m, h = 0,90 m, dan v = 1,00 m/s dengan Cr = 0,80.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kontrol waktu numerik 2D di InfoWorks ICM dan tidak membahas instalasi perangkat keras driver GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Stabilitas numerik 2D pada subbab ini menjamin keandalan peta genangan yang dianalisis pada Subbab F; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, 2D &amp; 1D-2D Simulation Engine.</p>

  </details>

  <details>
  <summary><h3>F. Analisis interaksi luapan jalan-saluran dan penentuan zona genangan kritis</h3></summary>

  <p><strong>Brief:</strong> Mengintegrasikan hasil kedalaman, kecepatan, dan durasi genangan dari mesh 2D untuk memetakan jalur limpasan jalan serta titik banjir kritis.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak metrik genangan 2D (kedalaman maksimum, durasi di atas ambang, dan arah vektor aliran) untuk prioritas penanganan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi jalur aliran permukaan (overland flow paths) di sepanjang koridor jalan</li>
    <li>Pemilahan genangan lokal akibat kapasitas inlet kurang vs luapan saluran induk</li>
    <li>Rekapitulasi luas terdampak berdasarkan kelas kedalaman (&lt; 0,3 m, 0,3–0,7 m, &gt; 0,7 m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi genangan kritis T<sub>gen</sub> (jam) adalah lama waktu kedalaman air h(t) melampaui ambang batas pelayanan jalan (misalnya h<sub>ambang</sub> = 0,10 m atau 0,30 m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak envelope kedalaman maksimum h<sub>max</sub> dan vektor kecepatan puncak per elemen; klasifikasikan zona prioritas berdasarkan luas terdampak dan durasi genangan melebihi kriteria Permen PU No. 12/PRT/M/2014.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam seluas 200 ha kawasan, hasil simulasi 2D mencatat 1.200 sel berukuran 25 m² memiliki h<sub>max</sub> &gt; 0,30 m dan 400 sel memiliki h<sub>max</sub> antara 0,10–0,30 m. Luas genangan berat (&gt; 0,30 m) adalah 1.200 × 25 = 30.000 m² = 3,0 ha, sedangkan genangan ringan 400 × 25 = 10.000 m² = 1,0 ha. Latihan: hitung total luas genangan (ha) jika 950 sel berukuran 20 m² mengalami h<sub>max</sub> &gt; 0,30 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas ekstraksi zona genangan dari model 1D-2D dan tidak membahas matriks bahaya h×v secara rinci yang dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Peta genangan kritis ini sangat dipengaruhi oleh kondisi batas hilir di muara dan laut yang dibahas pada Bab 8; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kondisi Batas (Boundary Conditions), Pasang Surut, dan Outfall</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penetapan kondisi batas hulu dan hilir pada EPA SWMM dan InfoWorks ICM, termasuk pemodelan pasang surut pesisir Indonesia, efek balik sungai, dan inisialisasi hotstart.</p>

  <details>
  <summary><h3>A. Jenis outfall (FREE, NORMAL, FIXED, TIDAL, TIMESERIES) pada EPA SWMM dan ICM</h3></summary>

  <p><strong>Brief:</strong> Menguraikan lima opsi kondisi batas hilir pada node outfall beserta konsekuensi hidrauliknya terhadap profil muka air saluran.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe outfall yang mencerminkan kondisi fisik hilir di lapangan dan menghindari kesalahan batas bebas semu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan outfall FREE (kedalaman kritis/normal minimum) dan NORMAL (kedalaman seragam)</li>
    <li>Penggunaan FIXED stage untuk kolam atau badan air berpermukaan konstan</li>
    <li>Penerapan TIDAL curve dan TIMESERIES untuk muka air penerima yang berubah terhadap waktu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elevasi batas hilir H<sub>out</sub>(t) (m) menentukan kedalaman y<sub>out</sub> pada ujung pipa/saluran keluar serta mengaktifkan atau menonaktifkan katup flap (flap gate) untuk mencegah arus balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan FREE hanya jika saluran jatuh bebas ke badan air lebih rendah; gunakan TIDAL atau TIMESERIES apabila elevasi muka air sungai atau laut berfluktuasi di atas dasar saluran keluar (invert outfall).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gorong-gorong berdiameter D = 1,50 m bermuara dengan elevasi dasar (invert) +0,50 m ke sungai yang memiliki muka air tetap H<sub>out</sub> = +1,40 m (FIXED). Kedalaman batas hilir menjadi y<sub>out</sub> = 1,40 − 0,50 = 0,90 m (60% terendam). Latihan: hitung persentase terendam jika invert outfall +0,20 m dan H<sub>out</sub> = +1,10 m pada D = 1,20 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konfigurasi kondisi batas outfall pada model 1D/1D-2D dan tidak membahas desain struktur pintu klep secara mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan tipe TIDAL dan TIMESERIES memerlukan data deret waktu pasang surut yang diuraikan pada Subbab B; Sumber: Rossman (2015), <em>SWMM User's Manual v5.1</em>, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>B. Pemodelan muka air pasang surut (astronomis dan storm surge) di kota pesisir Indonesia</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan penyusunan kurva pasang surut komposit dari komponen harmonik astronomis ditambah kenaikan muka air akibat gelombang badai dan penurunan tanah.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun skenario kombinasi hujan rencana dan pasang surut purnama (spring tide) untuk drainase kota pesisir Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe pasang surut di Indonesia (diurnal, semidiurnal, dan campuran) dari data Pushidrosal/BIG</li>
    <li>Superposisi pasang astronomis (HHWL/MHWS) dengan storm surge dan land subsidence</li>
    <li>Penyelarasan fase puncak hujan terhadap puncak pasang tinggi (coincident probability)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elevasi muka air laut rencana H<sub>laut</sub>(t) (m) dirumuskan dari pasang astronomis H<sub>astro</sub>(t) ditambah kenaikan meteorologis ΔH<sub>surge</sub> (m) serta kenaikan muka air laut/penurunan muka tanah ΔH<sub>SLR+subs</sub> (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kurva H<sub>laut</sub>(t) minimal 24–48 jam menggunakan fungsi sinusoida atau data observasi stasiun pasut; uji skenario kritis ketika puncak hidrograf banjir tiba bersamaan dengan puncak HHWL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di wilayah pesisir Semarang atau Jakarta Utara, jika pasang astronomis puncak HHWL = +1,15 m LWS, storm surge ΔH<sub>surge</sub> = +0,25 m, dan proyeksi kenaikan/penurunan tanah 10 tahun ΔH = +0,30 m, maka elevasi batas hilir rencana H<sub>laut,max</sub> = 1,15 + 0,25 + 0,30 = +1,70 m. Latihan: hitung H<sub>laut,max</sub> jika HHWL = +1,35 m, ΔH<sub>surge</sub> = +0,20 m, dan ΔH = +0,15 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas input pasang surut sebagai batas hilir model drainase dan tidak membahas peramalan harmonik oseanografi mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Muka air laut tinggi di hilir berinteraksi dengan debit banjir dari hulu yang dibahas pada Subbab C dan D; Sumber: Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>.</p>

  </details>

  <details>
  <summary><h3>C. Hidrograf inflow hulu dari DAS eksternal dan batas debit dasar (baseflow)</h3></summary>

  <p><strong>Brief:</strong> Menguraikan cara memasukkan aliran masuk eksternal dari daerah tangkapan hulu di luar batas kota serta debit dasar saluran permanen.</p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memasukkan hidrograf inflow eksternal dan baseflow ke node hulu secara akurat tanpa menggandakan volume hujan lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan Direct Inflow berupa deret waktu Q(t) dari model hidrologi DAS hulu</li>
    <li>Penetapan Dry Weather Flow (DWF) dan baseflow air tanah pada saluran primer</li>
    <li>Penghindaran penghitungan ganda (double counting) antara subcatchment dan inflow eksternal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total debit masuk pada node batas hulu Q<sub>in</sub>(t) (m³/s) merupakan penjumlahan debit dasar konstan Q<sub>base</sub> (m³/s) dan hidrograf limpasan eksternal Q<sub>ext</sub>(t) (m³/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas poligon subcatchment internal tidak tumpang tindih dengan DAS eksternal penghasil Q<sub>ext</sub>(t); masukkan Q<sub>base</sub> sebagai konstanta pada tab Inflows node hulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah saluran primer menerima baseflow Q<sub>base</sub> = 0,45 m³/s dan kiriman banjir hulu Q<sub>ext</sub> puncak = 14,80 m³/s pada t = 3 jam. Total debit batas hulu pada t = 3 jam adalah Q<sub>in</sub> = 0,45 + 14,80 = 15,25 m³/s. Latihan: hitung Q<sub>in</sub> puncak bila Q<sub>base</sub> = 0,60 m³/s dan Q<sub>ext</sub> puncak = 11,40 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemasukan hidrograf batas hulu pada model hidraulik dan tidak membahas penurunan hidrograf DAS hulu (dibahas di Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Aliran hulu yang besar ketika bertemu muka air tinggi di hilir akan menimbulkan efek balik pada Subbab D; Sumber: Rossman (2015), Ch. 5.</p>

  </details>

  <details>
  <summary><h3>D. Efek balik (backwater) muara sungai dan saluran induk pada kinerja drainase kota</h3></summary>

  <p><strong>Brief:</strong> Menganalisis penjalaran kurva pembendungan (backwater curve) dari muara atau sungai utama masuk ke jaringan saluran tersier dan sekunder perkotaan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jangkauan panjang efek balik dan mendiagnosis penurunan kapasitas angkut saluran akibat terendamnya hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis profil M1 (backwater) pada saluran berdasar landai (mild slope)</li>
    <li>Penurunan kemiringan garis energi S<sub>f</sub> akibat naiknya muka air hilir</li>
    <li>Identifikasi batas zona gravitasi murni vs zona yang wajib memakai sistem polder</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang pengaruh efek balik L<sub>bw</sub> (m) diperkirakan dari selisih kedalaman hilir y<sub>2</sub> terhadap kedalaman normal y<sub>n</sub> dibagi kemiringan dasar saluran S<sub>0</sub> (m/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio kapasitas tereduksi menggunakan profil muka air bertahap atau output HGL simulasi dinamis; bila HGL hilir melampaui elevasi tanah rendah, tandai area tersebut untuk sistem pintu dan pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saluran sekunder memiliki kemiringan dasar S<sub>0</sub> = 0,0008 dan kedalaman normal y<sub>n</sub> = 1,10 m. Saat sungai meluap, kedalaman di muara naik menjadi y<sub>2</sub> = 2,30 m. Taksiran panjang pengaruh backwater adalah L<sub>bw</sub> ≈ (2,30 − 1,10) ÷ 0,0008 = 1,20 ÷ 0,0008 = 1.500 m = 1,5 km. Latihan: hitung taksiran L<sub>bw</sub> jika S<sub>0</sub> = 0,0012, y<sub>n</sub> = 0,90 m, dan y<sub>2</sub> = 1,80 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas analisis backwater dalam simulasi SWMM/ICM dan tidak membahas desain tanggul sungai besar di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Kestabilan simulasi saat terjadi backwater kuat memerlukan kondisi awal hidraulik yang matang pada Subbab E; Sumber: Chow, Maidment, &amp; Mays (1988), <em>Applied Hydrology</em>.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan kondisi awal (hotstart file / initial conditions) untuk stabilitas simulasi</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan teknik warm-up dan penggunaan hotstart file agar jaringan tidak berada dalam kondisi kering artifisial saat hujan mulai turun.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat dan menerapkan hotstart file untuk menstabilkan kedalaman awal serta debit dasar sebelum simulasi kejadian banjir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko shock numerik apabila saluran berpasang surut disimulasikan dari kondisi kering</li>
    <li>Prosedur menjalankan simulasi warm-up kering/basah untuk menghasilkan file .hsf</li>
    <li>Pengecekan kesetimbangan volume awal dalam jaringan sebelum hidrograf hujan masuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi warm-up T<sub>warm</sub> (jam) adalah waktu simulasi pendahuluan dengan inflow dasar dan pasut saja hingga perubahan volume jaringan ΔV<sub>net</sub>/Δt mendekati nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan simulasi pendahuluan selama 12–24 jam (minimal 1 siklus pasang surut penuh) tanpa hujan dan simpan sebagai hotstart file (.hsf di SWMM atau Initial State di ICM); muat file tersebut sebagai kondisi awal skenario banjir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk saluran primer sepanjang L = 6.000 m dengan kecepatan aliran dasar rata-rata v = 0,50 m/s, waktu tempuh dasar adalah 6.000 ÷ 0,50 = 12.000 s = 3,33 jam. Agar melewati 1 siklus pasang surut semidiurnal (12,42 jam) dan stabil, dipilih T<sub>warm</sub> = 25 jam (≥ 2 × 12,42 jam = 24,84 jam). Latihan: hitung waktu tempuh dasar untuk saluran 4.500 m dengan v = 0,60 m/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas inisialisasi kondisi awal hidraulik dan tidak membahas inisialisasi kelembaban tanah jangka panjang multi-tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah kondisi batas dan kondisi awal stabil, seluruh data masukan model disiapkan melalui alur GIS pada Bab 9; Sumber: Rossman (2015), Ch. 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Integrasi Data GIS, DEM Resolusi Tinggi, dan Topologi Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengolahan data geospasial meliputi DEM resolusi tinggi, pembersihan topologi jaringan saluran, delineasi subcatchment otomatis, ekstraksi tutupan lahan, dan pertukaran format GIS–SWMM–ICM.</p>

  <details>
  <summary><h3>A. Pengolahan DEM (LiDAR, foto udara UAV, DEMNAS) dan hydro-conditioning saluran</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan evaluasi resolusi DEM dan teknik hydro-conditioning (stream burning dan penghilangan sink palsu) agar aliran permukaan sesuai jalur drainase nyata.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sumber DEM yang memadai untuk pemodelan 2D serta melakukan koreksi artefak jembatan dan gorong-gorong pada DEM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan akurasi vertikal DEMNAS (8,3 m) vs foto udara UAV/LiDAR (≤ 0,5–1 m)</li>
    <li>Penghilangan cekungan palsu (pit filling) dan pemotongan penghalang jembatan (bridge burning)</li>
    <li>Validasi elevasi DEM terhadap titik ikat survei terestris (BM/topografi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi spasial Δx (m) menyatakan ukuran piksel grid DEM, sedangkan RMSE<sub>z</sub> (m) mengukur akar rata-rata kuadrat galat elevasi vertikal terhadap benchmark terestris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan LiDAR atau UAV yang telah disaring vegetasi/bangunannya (DTM, bukan DSM) untuk pemodelan banjir 2D perkotaan; pastikan RMSE<sub>z</sub> ≤ 0,15 m pada koridor genangan utama dan sinkronkan datum vertikal (MSL/EGM2008) dengan data pasut serta topografi saluran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peta survei mencatat 4 titik patok dengan selisih elevasi (Δz) masing-masing +0,08 m, −0,12 m, +0,06 m, dan −0,10 m terhadap DEM LiDAR, maka RMSE<sub>z</sub> = √((0,08² + 0,12² + 0,06² + 0,10²) ÷ 4) = √(0,0344 ÷ 4) = √0,0086 = 0,093 m (≤ 0,15 m, memenuhi syarat). Latihan: hitung RMSE<sub>z</sub> jika selisih pada 4 titik adalah +0,10 m, −0,14 m, +0,12 m, dan −0,08 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyiapan DEM untuk input model hidrologi-hidraulik dan tidak membahas teknis akuisisi penerbangan drone atau LiDAR.</p>

  <h4>Keterkaitan</h4>
  <p>DEM yang telah terkoreksi menjadi dasar pembentukan topologi jaringan pada Subbab B serta delineasi subcatchment pada Subbab C; Sumber: Maidment, D. R. &amp; Djokic, D. (2000), <em>Hydrologic and Hydraulic Modeling Support with GIS</em>.</p>

  </details>

  <details>
  <summary><h3>B. Pembersihan topologi jaringan (snapping node-link, arah aliran, invert elevation)</h3></summary>

  <p><strong>Brief:</strong> Menguraikan langkah audit dan perbaikan topologi jaringan saluran sebelum simulasi agar tidak terjadi node terputus atau kemiringan terbalik yang tidak disengaja.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan konektivitas (dangling nodes, duplikat link, dan invert elevation keliru) secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi node yatim (orphan nodes) dan gap sambungan antar-segmen (tolerance snapping)</li>
    <li>Pemeriksaan arah digitalisasi (from-node ke to-node) terhadap gradien invert</li>
    <li>Verifikasi hubungan Ground Elevation ≥ Crown Elevation ≥ Invert Elevation</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan saluran S<sub>0</sub> = (z<sub>inv,1</sub> − z<sub>inv,2</sub>) / L, dengan z<sub>inv,1</sub> dan z<sub>inv,2</sub> adalah elevasi dasar hulu dan hilir (m), sedangkan kedalaman penutup tanah (cover depth) adalah z<sub>ground</sub> − (z<sub>inv</sub> + D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan topology check sebelum ekspor ke SWMM/ICM: pastikan setiap link memiliki 2 node valid, tidak ada panjang L &lt; 1 m akibat klik ganda, dan periksa seluruh segmen yang memiliki S<sub>0</sub> &lt; 0 terhadap gambar as-built.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pipa berdiameter D = 1,00 m sepanjang L = 50 m memiliki z<sub>ground,1</sub> = +5,20 m dan z<sub>inv,1</sub> = +3,50 m di hulu, serta z<sub>inv,2</sub> = +3,40 m di hilir. Kemiringan pipa adalah S<sub>0</sub> = (3,50 − 3,40) ÷ 50 = 0,0020 (0,20%), dan cover depth di hulu adalah 5,20 − (3,50 + 1,00) = 0,70 m. Latihan: hitung S<sub>0</sub> dan cover depth hulu jika z<sub>ground,1</sub> = +6,00 m, z<sub>inv,1</sub> = +4,10 m, z<sub>inv,2</sub> = +3,95 m, D = 0,80 m, dan L = 75 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembersihan topologi GIS untuk model drainase dan tidak membahas survei terestris di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Jaringan yang terhubung bersih memungkinkan penetapan titik outlet subcatchment yang akurat pada Subbab C; Sumber: Rossman (2015), Ch. 3.</p>

  </details>

  <details>
  <summary><h3>C. Pembagian subcatchment otomatis (Thiessen, flow accumulation) dan parameter lebar W</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan metode delineasi subcatchment perkotaan berbasis poligon inlet/manhole dan ekstraksi parameter panjang aliran permukaan L<sub>0</sub> serta lebar W.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendelineasi subcatchment perkotaan dan menghitung parameter lebar karakteristik W secara konsisten dari data GIS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan flow accumulation murni pada area datar perkotaan yang didominasi jalan</li>
    <li>Kombinasi poligon Thiessen berbasis manhole dan batas blok jalan/persil</li>
    <li>Penentuan panjang aliran permukaan maksimum L<sub>0</sub> dan kemiringan rata-rata subcatchment</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada delineasi jaringan rapat GIS, lebar karakteristik berbasis panjang saluran pemisah didefinisikan sebagai W = 2 × L<sub>saluran</sub> untuk tangkapan dua sisi simetris, dengan L<sub>saluran</sub> (m) adalah panjang segmen kolektor dan A<sub>i</sub> (m²) adalah luas poligon Thiessen per inlet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun poligon Thiessen di sekitar node inlet/manhole lalu potong dengan batas blok jalan dan saluran; hitung luas tiap subcatchment A<sub>i</sub> secara spasial serta taksir lebar ekivalen W = 2 × L<sub>saluran</sub> (atau W = L<sub>saluran</sub> jika hanya satu sisi jalan) dengan merujuk pada penurunan dasar di Bab 2B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah blok permukiman seluas 3,6 ha dipotong dengan poligon Thiessen terhadap dua inlet M1 dan M2 sehingga menghasilkan porsi luas 55% (1,98 ha) untuk M1 dan 45% (1,62 ha) untuk M2; pada koridor M1 yang dialiri saluran sepanjang L<sub>saluran</sub> = 180 m secara simetris dua sisi, taksiran lebar karakteristiknya adalah W = 2 × 180 = 360 m. Latihan: hitung luas subcatchment M1 dan M2 serta nilai W jika blok 4,0 ha terbagi 60%:40% dengan L<sub>saluran</sub> M1 sepanjang 150 m dua sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penurunan geometri subcatchment dari GIS dan tidak membahas kalibrasi lanjutan nilai W yang dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Setiap subcatchment yang telah terdelineasi memerlukan persentase kedap air dari data tutupan lahan pada Subbab D; Sumber: Rossman &amp; Huber (2016), <em>SWMM Reference Manual Vol. I</em>, Ch. 3.</p>

  </details>

  <details>
  <summary><h3>D. Ekstraksi tutupan lahan (imperviousness) dari citra satelit dan peta RTRW</h3></summary>

  <p><strong>Brief:</strong> Menguraikan prosedur overlay poligon subcatchment dengan peta tutupan lahan eksisting serta rencana tata ruang wilayah (RTRW) untuk skenario masa depan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata tertimbang luas %Imperv, koefisien Manning permukaan, dan parameter infiltrasi untuk kondisi eksisting maupun proyeksi RTRW.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tutupan lahan (atap, aspal, paving, taman, badan air) dari citra resolusi tinggi</li>
    <li>Pemetaan perbedaan eksisting vs rencana pola ruang RTRW (KDB maksimum)</li>
    <li>Pembobotan luas (area-weighted average) parameter hidrologi per subcatchment</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kedap air tertimbang %Imperv = (∑ A<sub>i</sub> · Imp<sub>i</sub>) / ∑ A<sub>i</sub>, dengan A<sub>i</sub> (m²) adalah luas kelas tutupan ke-i dan Imp<sub>i</sub> (%) adalah rasio kedap air kelas tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan spatial intersect antara layer subcatchment dan layer tutupan lahan; hitung rata-rata tertimbang untuk %Imperv serta CN atau parameter Horton/Green-Ampt pada fraksi pervious.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah subcatchment seluas 10.000 m² terdiri atas atap bangunan 4.500 m² (Imp = 95%), jalan aspal 2.000 m² (Imp = 98%), paving berpori 1.500 m² (Imp = 50%), dan taman 2.000 m² (Imp = 5%). Maka %Imperv = (4.500×95 + 2.000×98 + 1.500×50 + 2.000×5) ÷ 10.000 = (427.500 + 196.000 + 75.000 + 10.000) ÷ 10.000 = 70,85%. Latihan: hitung %Imperv jika komposisi berubah menjadi atap 5.000 m² (95%), jalan 2.500 m² (98%), dan taman 2.500 m² (5%).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ekstraksi parameter tutupan lahan untuk model drainase dan tidak membahas algoritma penginderaan jauh klasifikasi citra secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh layer GIS dari Subbab A–D selanjutnya dikonversi ke format masukan mesin simulasi pada Subbab E; Sumber: Butler et al. (2018), Ch. 5.</p>

  </details>

  <details>
  <summary><h3>E. Pertukaran data GIS–SWMM–InfoWorks ICM (Shapefile, GeoPackage, file .inp)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan alur impor-ekspor data spasial antara QGIS/ArcGIS, EPA SWMM (.inp), dan InfoWorks ICM (ODIC/CSV/Shapefile/GeoPackage).</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan model jaringan antara GIS, format terbuka .inp EPA SWMM, dan InfoWorks ICM tanpa kehilangan atribut kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur teks terstruktur file .inp EPA SWMM ([SUBCATCHMENTS], [JUNCTIONS], [CONDUITS])</li>
    <li>Pemetaan atribut melalui Open Data Import Centre (ODIC) di InfoWorks ICM</li>
    <li>Keseragaman sistem koordinat proyeksi (UTM Zona 46N–54S di Indonesia)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi koordinat mengonversi pasangan geografis (λ, φ) ke koordinat metrik terproyeksi UTM (E, N) dalam meter dengan skala lokal yang menjaga akurasi panjang saluran L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu proyeksikan seluruh layer ke zona UTM lokal yang sama (misalnya WGS 84 / UTM Zone 48S untuk Jabodetabek atau 49S untuk Surabaya) sebelum mengimpor ke SWMM atau InfoWorks ICM; validasi panjang pipa hasil impor terhadap atribut panjang rencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua node dalam UTM Zone 48S memiliki koordinat (685.120,0 m; 9.312.400,0 m) dan (685.160,0 m; 9.312.430,0 m), jarak lurus Euklides antar-node adalah √((685.160 − 685.120)² + (9.312.430 − 9.312.400)²) = √(40² + 30²) = √2.500 = 50,0 m. Latihan: hitung jarak lurus dua node pada (685.200 m; 9.312.500 m) dan (685.245 m; 9.312.560 m).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pertukaran data antar-perangkat lunak pemodelan dan tidak membahas manajemen basis data geospasial tingkat perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Model yang telah tersusun lengkap dari data GIS selanjutnya masuk ke tahap kalibrasi pada Bab 10; Sumber: Rossman (2015), Appendix A; Autodesk / Innovyze (2023).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kalibrasi Model Hidrologi–Hidraulik dan Metrik Evaluasi Moriasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi kalibrasi model EPA SWMM dan InfoWorks ICM secara terukur, mulai dari analisis sensitivitas parameter hingga evaluasi kinerja statistik berbasis kriteria Moriasi et al. (2007).</p>

  <details>
  <summary><h3>A. Analisis sensitivitas parameter (N-imperv, %Imperv, W, Manning n, parameter infiltrasi)</h3></summary>

  <p><strong>Brief:</strong> Mengidentifikasi parameter yang paling berpengaruh terhadap debit puncak, volume limpasan, dan elevasi muka air melalui uji sensitivitas satu-per-satu.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung indeks sensitivitas parameter sehingga upaya kalibrasi difokuskan pada variabel paling dominan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi %Imperv dan parameter infiltrasi terhadap volume limpasan total</li>
    <li>Pengaruh lebar subcatchment W dan N-imperv terhadap debit puncak serta waktu puncak</li>
    <li>Sensitivitas koefisien Manning n saluran terhadap profil HGL dan keterlambatan puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks sensitivitas relatif S<sub>r</sub> = [(Y<sub>2</sub> − Y<sub>1</sub>) / Y<sub>0</sub>] / [(P<sub>2</sub> − P<sub>1</sub>) / P<sub>0</sub>], dengan Y adalah keluaran model (misalnya Q<sub>p</sub>) dan P adalah nilai parameter uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satu parameter sebesar ±10% hingga ±20% dari nilai dasar P<sub>0</sub> sambil menahan parameter lain tetap; urutkan parameter dari nilai |S<sub>r</sub>| terbesar untuk menentukan prioritas kalibrasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi dasar P<sub>0</sub> = 50% (%Imperv) dihasilkan Q<sub>p0</sub> = 8,00 m³/s. Saat %Imperv dinaikkan +20% menjadi P<sub>2</sub> = 60%, Q<sub>p2</sub> menjadi 9,20 m³/s; saat diturunkan −20% menjadi P<sub>1</sub> = 40%, Q<sub>p1</sub> menjadi 6,80 m³/s. Indeks sensitivitasnya S<sub>r</sub> = [(9,20 − 6,80) / 8,00] ÷ [(60 − 40) / 50] = 0,30 ÷ 0,40 = 0,75. Latihan: hitung S<sub>r</sub> jika mengubah W dari 200 m (±25%) mengubah Q<sub>p</sub> dari 7,40 m³/s menjadi 8,50 m³/s terhadap Q<sub>p0</sub> = 8,00 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas analisis sensitivitas lokal untuk kalibrasi drainase dan tidak membahas metode Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Parameter sensitif yang teridentifikasi menjadi variabel sasaran saat dievaluasi dengan metrik statistik pada Subbab B; Sumber: Rossman &amp; Huber (2016), Vol. I.</p>

  </details>

  <details>
  <summary><h3>B. Metrik kinerja statistik: NSE, R², RSR, dan PBIAS menurut kriteria Moriasi et al. (2007)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan formulasi matematis dan ambang batas penerimaan empat metrik evaluasi hidrograf terstandar dalam studi konsultan maupun akademis.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung serta menafsirkan NSE, R², RSR, dan PBIAS untuk menilai kelayakan model terkalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nash-Sutcliffe Efficiency (NSE) sebagai ukuran kecocokan bentuk dan puncak hidrograf</li>
    <li>RMSE-observations standard deviation ratio (RSR) untuk menormalkan galat akar kuadrat</li>
    <li>Percent Bias (PBIAS) untuk mendeteksi kecenderungan overestimate atau underestimate volume</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data observasi O<sub>i</sub> dan simulasi S<sub>i</sub> sebanyak N langkah dengan rata-rata observasi Ō: NSE = 1 − [∑(O<sub>i</sub> − S<sub>i</sub>)² / ∑(O<sub>i</sub> − Ō)²], RSR = √(∑(O<sub>i</sub> − S<sub>i</sub>)²) / √(∑(O<sub>i</sub> − Ō)²), dan PBIAS = [∑(O<sub>i</sub> − S<sub>i</sub>) × 100] / ∑O<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut Moriasi et al. (2007), kinerja model dinyatakan memuaskan apabila NSE &gt; 0,50, RSR ≤ 0,70, dan |PBIAS| &lt; 25% untuk aliran sungai/saluran (sangat baik jika NSE &gt; 0,75, RSR ≤ 0,50, |PBIAS| &lt; 10%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui 4 titik debit observasi O = [2,0; 6,0; 8,0; 4,0] m³/s (Ō = 5,0 m³/s) dan simulasi S = [2,2; 5,6; 7,6; 4,2] m³/s. ∑(O<sub>i</sub>−S<sub>i</sub>)² = 0,04 + 0,16 + 0,16 + 0,04 = 0,40; ∑(O<sub>i</sub>−Ō)² = 9 + 1 + 9 + 1 = 20,0. Diperoleh NSE = 1 − (0,40 ÷ 20,0) = 0,98; RSR = √(0,40 ÷ 20,0) = 0,141; ∑O<sub>i</sub> = 20,0 dan ∑(O<sub>i</sub>−S<sub>i</sub>) = +0,40 sehingga PBIAS = (0,40 × 100) ÷ 20,0 = +2,0% (kategori Sangat Baik). Latihan: hitung NSE, RSR, dan PBIAS jika S = [2,5; 5,5; 7,0; 4,5] m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik statistik evaluasi hidrograf dan tidak membahas uji korelasi spasial gambar satelit.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik Moriasi diterapkan langsung pada proses kalibrasi debit dan volume pada Subbab C serta elevasi muka air pada Subbab D; Sumber: Moriasi, D. N. et al. (2007), <em>Trans. ASABE</em>, 50(3), 885–900.</p>

  </details>

  <details>
  <summary><h3>C. Kalibrasi debit puncak, volume limpasan, dan waktu menuju puncak (time to peak)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan urutan penyesuaian parameter hidrologi secara fisik agar volume, puncak debit, dan waktu puncak selaras dengan data pengamatan AWLR.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kalibrasi volume (mass balance) dari kalibrasi bentuk hidrograf sehingga parameter tidak saling mengompensasi secara keliru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Penyelarasan volume total limpasan melalui %Imperv dan parameter infiltrasi</li>
    <li>Tahap 2: Penyelarasan debit puncak Q<sub>p</sub> dan waktu puncak t<sub>p</sub> melalui lebar W dan N-imperv</li>
    <li>Pemeriksaan rasio kesalahan relatif puncak (|ΔQ<sub>p</sub>|/Q<sub>p,obs</sub>) serta pergeseran waktu (Δt<sub>p</sub>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat debit puncak relatif E<sub>Qp</sub> = |Q<sub>p,sim</sub> − Q<sub>p,obs</sub>| / Q<sub>p,obs</sub> × 100%, dan galat volume E<sub>V</sub> = |V<sub>sim</sub> − V<sub>obs</sub>| / V<sub>obs</sub> × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi volume terlebih dahulu hingga |PBIAS| atau |E<sub>V</sub>| ≤ 10%, baru kemudian sesuaikan W, slope, atau kekasaran subcatchment hingga E<sub>Qp</sub> ≤ 10% dan |Δt<sub>p</sub>| ≤ 15 menit; jaga seluruh parameter tetap berada dalam rentang fisik pustaka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran AWLR mencatat V<sub>obs</sub> = 45.000 m³ dan Q<sub>p,obs</sub> = 6,40 m³/s pada t<sub>p</sub> = 75 menit. Simulasi awal menghasilkan V<sub>sim</sub> = 48.600 m³ dan Q<sub>p,sim</sub> = 7,36 m³/s pada t<sub>p</sub> = 60 menit. Diperoleh E<sub>V</sub> = |48.600 − 45.000| ÷ 45.000 = 8,0% dan E<sub>Qp</sub> = |7,36 − 6,40| ÷ 6,40 = 15,0%. Setelah mengecilkan W sebesar 20% dan menaikkan N-imperv, Q<sub>p,sim</sub> turun menjadi 6,60 m³/s (E<sub>Qp</sub> = 3,13%) pada t<sub>p</sub> = 70 menit. Latihan: hitung E<sub>V</sub> dan E<sub>Qp</sub> bila V<sub>obs</sub> = 32.000 m³, V<sub>sim</sub> = 30.400 m³, Q<sub>p,obs</sub> = 5,00 m³/s, dan Q<sub>p,sim</sub> = 4,60 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalibrasi komponen hidrologi pada titik ukur debit dan tidak membahas kalibrasi kualitas air.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah hidrograf inflow terkalibrasi, pemeriksaan dilanjutkan ke tinggi muka air sepanjang jaringan saluran pada Subbab D; Sumber: Butler et al. (2018), Ch. 11.</p>

  </details>

  <details>
  <summary><h3>D. Kalibrasi kedalaman dan elevasi muka air (HGL) pada node serta saluran kritis</h3></summary>

  <p><strong>Brief:</strong> Menguraikan penyesuaian parameter hidraulik jaringan (Manning n saluran, kehilangan energi minor manhole, dan sedimen dasar) terhadap data tinggi muka air.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalibrasi elevasi muka air (HGL) menggunakan sensor kedalaman atau peilschaal pada titik pertemuan saluran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian Manning n berdasarkan kondisi fisik dinding saluran (beton halus, pasangan batu, berlumut)</li>
    <li>Pemodelan penyumbatan sedimen (sediment depth) pada dasar gorong-gorong perkotaan</li>
    <li>Penambahan koefisien kehilangan energi (entry/exit loss) pada belokan tajam dan pertemuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat elevasi muka air maksimum E<sub>H</sub> = |H<sub>sim,max</sub> − H<sub>obs,max</sub>| (m) dan galat akar rata-rata kuadrat kedalaman RMSE<sub>y</sub> = √[∑(y<sub>sim,i</sub> − y<sub>obs,i</sub>)² / N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika volume dan debit sudah cocok tetapi muka air simulasi lebih rendah dari peilschaal, periksa keberadaan sedimen di dasar pipa (parameter Sediment/Offset), penyempitan lokal, atau naikkan Manning n saluran dalam rentang wajar (misalnya 0,013–0,022 untuk beton).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah saluran pasangan batu dengan kedalaman dasar terukur, elevasi muka air puncak pengamatan H<sub>obs,max</sub> = +3,82 m, sedangkan simulasi awal dengan n = 0,015 memberi H<sub>sim,max</sub> = +3,61 m (E<sub>H</sub> = 0,21 m). Setelah memasukkan endapan sedimen 0,15 m dan menaikkan n menjadi 0,020, H<sub>sim,max</sub> naik menjadi +3,79 m sehingga E<sub>H</sub> = |3,79 − 3,82| = 0,03 m. Latihan: hitung RMSE<sub>y</sub> untuk 3 titik waktu dengan selisih kedalaman (y<sub>sim</sub> − y<sub>obs</sub>) sebesar +0,04 m, −0,06 m, dan +0,02 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalibrasi hidraulik 1D pada jaringan drainase dan tidak membahas kalibrasi gerusan sedimen dinamis jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Penyesuaian parameter secara bertahap atau otomatis dibahas lebih lanjut pada Subbab E; Sumber: Rossman (2017), <em>SWMM Reference Manual Vol. II</em>.</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan kalibrasi manual bertahap vs optimasi otomatis (algoritma genetika / PEST)</h3></summary>

  <p><strong>Brief:</strong> Membandingkan kelebihan dan risiko kalibrasi manual berbasis pemahaman fisik melawan kalibrasi otomatis menggunakan algoritma optimasi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan kalibrasi manual awal dengan optimasi otomatis terbatas untuk memperoleh parameter yang akurat sekaligus realistis secara fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan kalibrasi manual dalam mencegah nilai parameter yang tidak masuk akal (equifinality)</li>
    <li>Pemanfaatan skrip eksternal (PySWMM/PEST) atau modul optimasi untuk penyetelan halus</li>
    <li>Pembatasan ruang pencarian (upper-lower bounds) berbasis karakteristik fisik lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi objektif multi-kriteria F<sub>obj</sub> = w<sub>1</sub>·(1 − NSE) + w<sub>2</sub>·|PBIAS|/100 + w<sub>3</sub>·E<sub>Qp</sub>/100 meminimalkan deviasi gabungan bentuk, volume, dan puncak hidrograf dengan bobot w<sub>1</sub> + w<sub>2</sub> + w<sub>3</sub> = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan kalibrasi manual terlebih dahulu untuk memastikan struktur jaringan benar; bila diperlukan optimasi otomatis, tetapkan batas ketat parameter (misalnya ±25% dari nilai pustaka) dan evaluasi F<sub>obj</sub> pada setiap iterasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan bobot w<sub>1</sub> = 0,50, w<sub>2</sub> = 0,25, dan w<sub>3</sub> = 0,25, Iterasi A menghasilkan NSE = 0,84, |PBIAS| = 6%, dan E<sub>Qp</sub> = 8%, sehingga F<sub>obj,A</sub> = 0,50×(1−0,84) + 0,25×0,06 + 0,25×0,08 = 0,080 + 0,015 + 0,020 = 0,115. Iterasi B menghasilkan NSE = 0,88, |PBIAS| = 4%, E<sub>Qp</sub> = 6%, sehingga F<sub>obj,B</sub> = 0,060 + 0,010 + 0,015 = 0,085 (&lt; 0,115, lebih optimal). Latihan: hitung F<sub>obj</sub> jika NSE = 0,80, |PBIAS| = 8%, dan E<sub>Qp</sub> = 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metodologi kalibrasi model SWMM/ICM dan tidak membahas penurunan matematis algoritma genetika.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh riwayat perubahan dan hasil parameter akhir harus dirangkum dalam dokumentasi resmi pada Subbab F; Sumber: Mays, L. W. (2001), <em>Stormwater Collection Systems Design Handbook</em>.</p>

  </details>

  <details>
  <summary><h3>F. Dokumentasi matriks kalibrasi dan batas ketidakpastian parameter untuk laporan konsultan</h3></summary>

  <p><strong>Brief:</strong> Menyusun format pelaporan standar proyek PUPR/konsultan yang mencatat nilai awal, nilai terkalibrasi, rentang pustaka, dan justifikasi fisik setiap perubahan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks kalibrasi yang transparan dan siap diaudit oleh tim pengawas atau direksi pekerjaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan nilai awal (default/pustaka), rentang izin, dan nilai akhir terkalibrasi</li>
    <li>Justifikasi teknis lapangan untuk setiap parameter yang diubah</li>
    <li>Pelaporan ketidakpastian data hujan maupun kurva debit AWLR sebagai catatan kehati-hatian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase pergeseran parameter ΔP% = (P<sub>kal</sub> − P<sub>awal</sub>) / P<sub>awal</sub> × 100% menunjukkan seberapa jauh nilai terkalibrasi bergeser dari estimasi awal berbasis peta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tabel matriks kalibrasi lengkap dengan nilai metrik (NSE, RSR, PBIAS) sebelum dan sesudah kalibrasi; tandai setiap parameter dengan |ΔP%| &gt; 30% untuk dilengkapi catatan penjelasan khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Manning n saluran beton awal P<sub>awal</sub> = 0,014 dikalibrasi menjadi P<sub>kal</sub> = 0,017 karena ditemukan sambungan beton kasar dan lumut, maka pergeserannya ΔP% = (0,017 − 0,014) ÷ 0,014 × 100% = +21,4% (≤ 30%, masih dalam rentang wajar 0,012–0,018). Latihan: hitung ΔP% jika lebar subcatchment W awal = 250 m dikalibrasi menjadi 190 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata cara pelaporan kalibrasi pada proyek konsultan drainase dan tidak membahas administrasi kontrak pengadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Parameter terkalibrasi selanjutnya diuji pada kejadian hujan independen untuk validasi pada Bab 11; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Validasi Kejadian Banjir Historis dan Uji Stabilitas Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pengujian model terkalibrasi terhadap kejadian banjir historis independen (split-sample), validasi spasial genangan, serta audit Continuity Error dan stabilitas numerik.</p>

  <details>
  <summary><h3>A. Pemilihan kejadian hujan-banjir independen untuk validasi split-sample</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan prinsip validasi silang temporal dengan menguji parameter terkalibrasi pada minimal dua kejadian hujan berbeda tanpa mengubah nilai parameter.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji validasi split-sample yang objektif dan menghindari overfitting pada satu kejadian hujan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan dataset observasi menjadi kejadian kalibrasi dan kejadian validasi independen</li>
    <li>Kriteria keterwakilan kejadian validasi (intensitas sedang hingga kejadian banjir ekstrem)</li>
    <li>Evaluasi konsistensi NSE, RSR, dan PBIAS antara fase kalibrasi dan fase validasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan kinerja validasi ΔNSE = NSE<sub>kal</sub> − NSE<sub>val</sub> mengukur kestabilan generalisasi model ketika menghadapi pola hujan dan kondisi awal yang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan simulasi kejadian validasi dengan parameter tetap dari hasil kalibrasi; model dinyatakan tervalidasi apabila metrik validasi tetap memenuhi ambang memuaskan Moriasi (NSE &gt; 0,50, RSR ≤ 0,70, |PBIAS| &lt; 25%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada fase kalibrasi (kejadian Januari), diperoleh NSE<sub>kal</sub> = 0,89 dan PBIAS = +3,2%. Saat diuji tanpa mengubah parameter pada kejadian banjir Maret, diperoleh NSE<sub>val</sub> = 0,78, RSR<sub>val</sub> = 0,47, dan PBIAS<sub>val</sub> = −6,8%. Penurunan ΔNSE = 0,89 − 0,78 = 0,11 dan seluruh metrik tetap berada pada kategori Baik–Sangat Baik. Latihan: hitung ΔNSE dan evaluasi status validasi jika NSE<sub>kal</sub> = 0,82 dan NSE<sub>val</sub> = 0,64, RSR<sub>val</sub> = 0,60, PBIAS<sub>val</sub> = +12%.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas validasi temporal berbasis alat ukur hidrometri dan tidak membahas validasi data tanpa stasiun ukur (dibahas di Subbab B).</p>

  <h4>Keterkaitan</h4>
  <p>Bila data debit AWLR terbatas, validasi diperkuat dengan jejak genangan spasial pada Subbab B; Sumber: Moriasi et al. (2007); Klemes (1986).</p>

  </details>

  <details>
  <summary><h3>B. Validasi spasial sebaran genangan menggunakan foto lapangan, laporan BPBD, dan citra SAR</h3></summary>

  <p><strong>Brief:</strong> Menguraikan metode verifikasi peta banjir 2D terhadap titik pengamatan warga, laporan kejadian BPBD, serta data penginderaan jauh ketika sensor debit tidak tersedia.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akurasi spasial model genangan 2D menggunakan matriks konfusi (Hit Rate dan Critical Success Index).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Survei wawancara tinggi genangan historis (flood marks) pada dinding bangunan atau tiang</li>
    <li>Pencocokan titik lokasi genangan laporan BPBD/Dinas PUPR terhadap poligon genangan 2D</li>
    <li>Penggunaan matriks konfusi (True Positive, False Positive, False Negative) untuk peta banjir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Keberhasilan Kritis (Critical Success Index) dirumuskan sebagai CSI = TP / (TP + FP + FN), sedangkan Hit Rate H = TP / (TP + FN), dengan TP adalah sel/titik cocok banjir, FP salah prediksi banjir, dan FN banjir terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ambang definisi banjir lapangan (misalnya h ≥ 0,15 m); bandingkan N titik survei lapangan atau poligon referensi terhadap hasil simulasi maksimum dan targetkan CSI ≥ 0,65 pada kawasan perkotaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 titik survei kejadian banjir historis di kota, 28 titik banjir tercatat akurat oleh model 2D (TP = 28), 4 titik diprediksi banjir oleh model namun kering di lapangan (FP = 4), dan 5 titik banjir di lapangan tidak muncul di model (FN = 5), serta 3 titik kering cocok (TN = 3). Maka CSI = 28 ÷ (28 + 4 + 5) = 28 ÷ 37 = 0,757 (75,7%) dan Hit Rate = 28 ÷ (28 + 5) = 0,848 (84,8%). Latihan: hitung CSI dan Hit Rate jika TP = 22, FP = 6, FN = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas validasi spasial genangan model 2D dan tidak membahas pemrosesan citra radar SAR tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Model yang telah lolos validasi temporal dan spasial harus diperiksa keseimbangan massanya pada Subbab C; Sumber: Bates, P. D. &amp; De Roo, A. P. J. (2000), <em>Journal of Hydrology</em>.</p>

  </details>

  <details>
  <summary><h3>C. Audit Continuity Error (Runoff &amp; Flow Routing) serta identifikasi node tidak stabil</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan cara membaca Status Report EPA SWMM dan Log InfoWorks ICM untuk memeriksa kesetimbangan massa hidrologi maupun hidraulik.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kebocoran massa numerik serta mengisolasi node atau saluran penyebab ketidakstabilan simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang batas Continuity Error untuk Surface Runoff (&lt; 1%) dan Flow Routing (&lt; 2%–5%)</li>
    <li>Pembacaan daftar Highest Continuity Errors pada Status Report EPA SWMM</li>
    <li>Pemeriksaan rasio volume awal + inflow terhadap outflow + tampungan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat kontinuitas (Continuity Error) CE (%) = [(V<sub>awal</sub> + V<sub>inflow</sub>) − (V<sub>outflow</sub> + V<sub>akhir</sub>)] / (V<sub>awal</sub> + V<sub>inflow</sub>) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa Status Report setelah setiap run: jika Flow Routing Continuity Error &gt; 2% (atau &gt; 5% pada jaringan sangat kompleks), telusuri daftar 5 node dengan error tertinggi dan periksa geometri maupun time step-nya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam suatu simulasi, V<sub>awal</sub> = 1.200 m³, total inflow V<sub>inflow</sub> = 84.800 m³, total outflow V<sub>outflow</sub> = 82.500 m³, dan tampungan akhir V<sub>akhir</sub> = 3.100 m³. Total masuk = 86.000 m³, total keluar + simpan = 85.600 m³. Maka CE = (86.000 − 85.600) ÷ 86.000 × 100% = 400 ÷ 86.000 × 100% = +0,465% (&lt; 2%, sangat baik). Latihan: hitung CE% jika total masuk = 50.000 m³ dan total keluar + simpan = 48.250 m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas audit laporan status numerik dan tidak membahas kalibrasi hidrologi terhadap data lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Apabila ditemukan CE tinggi atau osilasi pada node tertentu, terapkan teknik stabilisasi pada Subbab D; Sumber: Rossman (2015), Ch. 8.</p>

  </details>

  <details>
  <summary><h3>D. Penanganan osilasi numerik melalui adjustment time step, conduit lengthening, dan slot</h3></summary>

  <p><strong>Brief:</strong> Menguraikan langkah-langkah teknis meredam lonjakan osilasi muka air dan debit palsu pada saluran pendek atau transisi aliran.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi time step routing, conduit lengthening, serta opsi inertial damping untuk menstabilkan simulasi tanpa merusak akurasi hidraulik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecilan routing time step (1–5 s) dan pengaktifan variable time step faktor 0,75</li>
    <li>Penggunaan Conduit Lengthening Time Step untuk memperpanjang pipa pendek secara virtual</li>
    <li>Pemilihan opsi Keep atau Dampen pada suku inersia saat bilangan Froude mendekati 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tempuh minimum saluran pendek Δt<sub>min</sub> = L / (v + √(gy)) dibandingkan terhadap parameter conduit lengthening t<sub>len</sub> (s) untuk menentukan apakah kekasaran/luas penampang disesuaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan Conduit Lengthening dengan nilai kecil (misalnya 2–5 s) hanya jika jaringan memiliki banyak pipa pendek (&lt; 10 m) yang menyebabkan simulasi lambat atau berosilasi; verifikasi bahwa hidrograf puncak tidak bergeser signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pipa penghubung pendek sepanjang L = 4,0 m memiliki kecepatan aliran v = 2,0 m/s dan kedalaman y = 0,90 m, sehingga celeritas c = √(9,81 × 0,90) = 2,97 m/s dan waktu tempuh alami Δt<sub>min</sub> = 4,0 ÷ (2,0 + 2,97) = 0,80 s. Jika ditetapkan conduit lengthening t<sub>len</sub> = 3,0 s, panjang efektif virtual menjadi L<sub>eff</sub> = 4,0 × (3,0 ÷ 0,80) = 15,0 m. Latihan: hitung Δt<sub>min</sub> sebuah pipa L = 6,0 m dengan v = 1,5 m/s dan y = 1,0 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyetelan stabilitas numerik 1D pada SWMM/ICM dan tidak membahas perbaikan geometri fisik saluran.</p>

  <h4>Keterkaitan</h4>
  <p>Selain uji stabilitas 1D, domain 2D juga perlu diuji sensitivitas resolusi mesh pada Subbab E; Sumber: Rossman (2017), Ch. 3.</p>

  </details>

  <details>
  <summary><h3>E. Uji sensitivitas mesh 2D dan uji keandalan model sebelum simulasi skenario</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan uji konvergensi mesh (mesh independence test) untuk memastikan peta genangan 2D tidak berubah drastis akibat ukuran sel yang terlalu kasar.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa resolusi mesh 2D dan konfigurasi model baseline sudah konvergen sebelum digunakan untuk merancang skenario intervensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan hasil h<sub>max</sub> dan luas genangan pada tiga tingkat kehalusan mesh (kasar, sedang, halus)</li>
    <li>Keseimbangan antara akurasi spasial genangan dan waktu komputasi proyek</li>
    <li>Daftar periksa (checklist) model baseline siap skenario</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih konvergensi luas genangan ΔA<sub>gen</sub>% = |A<sub>halus</sub> − A<sub>sedang</sub>| / A<sub>halus</sub> × 100% mengukur stabilitas hasil 2D terhadap penghalusan elemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimal dua ukuran elemen pada area sampel kritis; apabila ΔA<sub>gen</sub>% &lt; 5% dan perbedaan kedalaman di titik kunci &lt; 0,03 m, maka mesh ukuran sedang sudah cukup andal dan efisien untuk seluruh skenario.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada area uji, mesh kasar (50 m²) menghasilkan luas genangan 14,20 ha, mesh sedang (25 m²) menghasilkan 12,80 ha, dan mesh halus (10 m²) menghasilkan 12,50 ha. Selisih sedang terhadap halus adalah ΔA<sub>gen</sub>% = |12,50 − 12,80| ÷ 12,50 × 100% = 2,4% (&lt; 5%), sehingga mesh sedang 25 m² dipilih karena jauh lebih cepat. Latihan: hitung ΔA<sub>gen</sub>% jika mesh sedang menghasilkan 9,45 ha dan mesh halus 9,00 ha.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas uji keandalan model baseline dan tidak membahas perancangan skenario intervensi yang dimulai pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Model baseline yang sudah tervalidasi dan stabil menjadi titik tolak perancangan skenario struktural pada Bab 12; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, 2D &amp; 1D-2D Simulation Engine.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Skenario Intervensi Struktural: Rehabilitasi Saluran, Kolam Detensi, dan Pompa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan dan simulasi skenario intervensi struktural pada model terkalibrasi, mencakup rehabilitasi saluran, kolam detensi, serta optimasi sistem pompa dan pintu air.</p>

  <details>
  <summary><h3>A. Evaluasi kapasitas saluran eksisting dan identifikasi bottleneck hidraulik</h3></summary>

  <p><strong>Brief:</strong> Menguraikan teknik diagnosis ruas saluran yang mengalami surcharge, kapasitas terlampaui (Q<sub>sim</sub> &gt; Q<sub>cap</sub>), atau kehilangan energi tinggi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan ruas bottleneck hidraulik dan membedakan penyebab banjir antara kapasitas lokal tidak cukup vs pembendungan hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan rasio pemanfaatan kapasitas (Capacity Ratio = Q<sub>max</sub> / Q<sub>full</sub>)</li>
    <li>Pemeriksaan profil HGL memanjang untuk mendeteksi titik loncatan kemiringan garis energi</li>
    <li>Pemilahan bottleneck lokal (gorong-gorong sempit/utilitas) dari defisit kapasitas sistemik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kapasitas CR = Q<sub>max</sub> / Q<sub>cap</sub>, dengan Q<sub>max</sub> (m³/s) adalah debit puncak simulasi dan Q<sub>cap</sub> (m³/s) adalah kapasitas penuh saluran menurut persamaan Manning.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan ruas saluran berdasarkan CR &gt; 1,0 dan lama durasi penuh (hours full); periksa profil HGL dari hilir ke hulu karena penyempitan di hilir sering kali menjadi pemicu luapan di beberapa manhole hulu sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gorong-gorong kotak 1,5 m × 1,5 m memiliki kapasitas penuh Q<sub>cap</sub> = 4,50 m³/s. Simulasi kala ulang 10 tahun mencatat debit masuk puncak Q<sub>max</sub> = 6,30 m³/s dan HGL meluap di 3 manhole hulunya. Rasio kapasitasnya adalah CR = 6,30 ÷ 4,50 = 1,40 (140%, terbebani berlebih). Latihan: hitung CR jika Q<sub>cap</sub> = 3,20 m³/s dan Q<sub>max</sub> = 4,16 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosis bottleneck pada model hidraulik dan tidak membahas inspeksi struktur beton saluran di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar ruas bottleneck hasil diagnosis menjadi dasar penentuan dimensi pelebaran saluran pada Subbab B; Sumber: Rossman (2015), Ch. 8; Kementerian PUPR (2014).</p>

  </details>

  <details>
  <summary><h3>B. Perancangan pelebaran/pendalaman saluran serta normalisasi trase dengan batasan lahan</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan iterasi dimensi penampang saluran (trapesium, persegi, U-ditch, box culvert) dengan mempertimbangkan ruang milik jalan (Rumija) dan elevasi dasar hilir.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang opsi rehabilitasi penampang saluran secara hidraulik tanpa memicu pemindahan masalah banjir ke ruas hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan batas lebar atas saluran terhadap ketersediaan ruang milik jalan (Rumija)</li>
    <li>Risiko penurunan muka air hulu yang mempercepat debit puncak menuju hilir</li>
    <li>Penjagaan kecepatan izin (0,6–3,0 m/s) untuk mencegah pengendapan maupun gerusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi jagaan (freeboard) f<sub>b</sub> = H<sub>tebing</sub> − H<sub>max</sub> (m) merupakan jarak vertikal dari elevasi muka air maksimum rencana hingga puncak tanggul atau bibir saluran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pelebaran dimensi bertahap dari hilir ke hulu; pastikan f<sub>b</sub> memenuhi kriteria Permen PU No. 12/PRT/M/2014 (umumnya 0,20–0,50 m tergantung debit) dan periksa apakah debit hilir bertambah sehingga butuh tampungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saluran persegi eksisting lebar B = 1,5 m dan tinggi H = 1,2 m (n = 0,015, S<sub>0</sub> = 0,0015) memiliki luas penuh A = 1,80 m², keliling basah P = 3,90 m, jari-jari R = 0,4615 m, dan Q<sub>cap</sub> = (1/0,015)×1,80×0,4615<sup>2/3</sup>×0,0015<sup>0,5</sup> = 2,77 m³/s. Jika dilebarkan menjadi B = 2,5 m dengan tinggi tetap 1,2 m (A = 3,00 m², P = 4,90 m, R = 0,6122 m), kapasitas meningkat menjadi Q<sub>cap</sub> = (1/0,015)×3,00×0,6122<sup>2/3</sup>×0,0015<sup>0,5</sup> = 5,58 m³/s (naik 101,4%). Latihan: hitung Q<sub>cap</sub> penampang B = 2,0 m, H = 1,2 m dengan n = 0,015 dan S<sub>0</sub> = 0,0015.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perancangan hidraulik penampang saluran dan tidak membahas analisis geoteknik dinding penahan tanah.</p>

  <h4>Keterkaitan</h4>
  <p>Apabila pelebaran saluran tidak memungkinkan akibat keterbatasan lahan atau memicu banjir hilir, solusinya dipadukan dengan kolam detensi pada Subbab C; Sumber: Kementerian PUPR (2014), Lampiran II.</p>

  </details>

  <details>
  <summary><h3>C. Pemodelan kolam detensi/retensi (storage unit) beserta struktur pelimpah dan outlet</h3></summary>

  <p><strong>Brief:</strong> Menguraikan pemodelan kolam tampungan banjir melalui kurva elevasi–luas (Storage Curve) serta perancangan orifis outlet dan pelimpah darurat.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan volume tampungan efektif kolam detensi dan menguji efektivitas pemangkasan debit puncak (peak shaving) di SWMM/ICM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel Storage Curve (kedalaman vs luas permukaan kolam)</li>
    <li>Penentuan elevasi outlet bawah (orifis/pompa) dan ambang pelimpah darurat (spillway)</li>
    <li>Perhitungan rasio pemangkasan puncak debit antara inflow dan outflow kolam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas pemangkasan puncak η<sub>peak</sub> = (Q<sub>in,max</sub> − Q<sub>out,max</sub>) / Q<sub>in,max</sub> × 100%, dengan V<sub>simpan</sub> (m³) adalah volume maksimum yang tertampung selama kejadian banjir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Modelkan kolam sebagai Storage Node dengan kurva elevasi–luas aktual sesuai batas lahan; atur dimensi orifis keluaran agar outflow maksimum tidak melampaui kapasitas saluran hilir, serta pasang pelimpah atas untuk pengamanan hujan ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kolam detensi seluas dasar 8.000 m² dan dinding tegak (luas konstan 8.000 m²) memiliki kedalaman efektif 2,50 m sehingga kapasitas tampung 20.000 m³. Jika inflow puncak Q<sub>in,max</sub> = 9,50 m³/s dan setelah melalui kolam + orifis terkendali menjadi Q<sub>out,max</sub> = 3,80 m³/s, maka pemangkasan puncak η<sub>peak</sub> = (9,50 − 3,80) ÷ 9,50 × 100% = 60,0%. Latihan: hitung η<sub>peak</sub> jika Q<sub>in,max</sub> = 12,0 m³/s dan Q<sub>out,max</sub> = 4,5 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemodelan hidraulik kolam detensi/retensi dan tidak membahas desain struktur beton kolam maupun pengerukan sedimen.</p>

  <h4>Keterkaitan</h4>
  <p>Pada wilayah rendah yang terhalang muka air sungai atau laut tinggi, pengosongan kolam detensi dibantu oleh pompa pada Subbab D; Sumber: Mays (2001), Ch. 8; Butler et al. (2018), Ch. 10.</p>

  </details>

  <details>
  <summary><h3>D. Optimasi kapasitas stasiun pompa banjir dan pengoperasian pintu air terpadu</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan pemodelan kurva pompa (Type 1–4), elevasi start-stop muka air sumur isap (wet well), serta aturan operasi pintu air polder.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah dan kapasitas unit pompa serta menguji aturan operasi pintu agar tidak terjadi siklus nyala-mati berulang (pump hunting).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan kapasitas total stasiun pompa polder (sizing) terhadap defisit volume tampungan kolam</li>
    <li>Pengaturan operasi bertingkat multi-pompa (lead-lag) merujuk pada pemodelan kurva pompa di Bab 6C</li>
    <li>Koordinasi aturan buka-tutup pintu air pasut terhadap beda tinggi muka air dalam dan luar polder</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas total stasiun pompa Q<sub>pompa</sub> (m³/s) harus menjaga volume tampungan kolam/sumur isap V<sub>kolam</sub> (m³) agar muka air tidak melampaui elevasi banjir kritis pada periode pasang tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan beberapa unit pompa paralel dengan ambang elevasi Start-Up bertingkat dan jarak selisih elevasi Start–Stop minimal 0,30–0,50 m guna menghindari cycling cepat; uji dengan aturan kendali (Control Rules) terhadap elevasi sungai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kolam polder menerima debit inflow rata-rata 4,20 m³/s selama 2 jam puncak saat pintu air tertutup akibat pasang tinggi. Volume air masuk total adalah 4,20 × 7.200 = 30.240 m³. Jika kapasitas tampung kolam V<sub>kolam</sub> = 12.240 m³, maka sisa volume 30.240 − 12.240 = 18.000 m³ harus dipompa selama 2 jam (7.200 s), sehingga dibutuhkan kapasitas pompa minimum Q<sub>pompa</sub> = 18.000 ÷ 7.200 = 2,50 m³/s (misalnya 3 unit pompa @ 1,0 m³/s dengan 1 cadangan). Latihan: hitung Q<sub>pompa</sub> minimum jika inflow rata-rata 5,0 m³/s selama 2 jam dan V<sub>kolam</sub> = 14.400 m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemodelan sistem pompa dan pintu dalam perangkat lunak hidraulik dan tidak membahas kelistrikan maupun desain mekanikal pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh skenario struktural pada Subbab B–D selanjutnya dibandingkan kinerjanya secara sistematis pada Subbab E; Sumber: Rossman (2017), Ch. 6.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan efektivitas reduksi genangan antar-alternatif intervensi struktural</h3></summary>

  <p><strong>Brief:</strong> Menyusun matriks evaluasi multi-skenario untuk membandingkan pengurangan luas, kedalaman, durasi genangan, serta estimasi biaya antar-alternatif.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi intervensi struktural paling efektif secara teknis dan ekonomis berdasarkan output simulasi model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator perbandingan: reduksi luas genangan (ha), volume luapan (m³), dan durasi banjir</li>
    <li>Analisis sensitivitas efektivitas skenario pada kala ulang Q5, Q10, dan Q25</li>
    <li>Penyusunan rekomendasi kombinasi optimal (misalnya normalisasi terbatas + kolam + pompa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase reduksi luas genangan R<sub>A</sub> = (A<sub>eks</sub> − A<sub>sken</sub>) / A<sub>eks</sub> × 100%, sedangkan efektivitas biaya fisik dapat ditinjau dari rasio luas tereduksi per satuan biaya investasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan setiap skenario (S1: Normalisasi, S2: Kolam Detensi, S3: Kombinasi Kolam + Pompa) pada hujan rencana yang sama; sajikan tabel perbandingan lengkap untuk membantu pengambilan keputusan instansi PUPR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kondisi eksisting Q10 mencatat luas genangan A<sub>eks</sub> = 45,0 ha dan volume luapan 135.000 m³. Skenario S1 (pelebaran saluran) menurunkan genangan menjadi 27,0 ha (R<sub>A</sub> = (45,0−27,0)÷45,0 = 40,0%), sedangkan S3 (kolam detensi + pompa + pelebaran selektif) menurunkan genangan menjadi 4,5 ha (R<sub>A</sub> = (45,0−4,5)÷45,0 = 90,0%) dengan volume luapan turun 92%. Latihan: hitung R<sub>A</sub> jika A<sub>eks</sub> = 60,0 ha dan skenario kombinasi menurunkannya menjadi 7,2 ha.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi efektivitas hidraulik antar-skenario struktural dan tidak membahas analisis kelayakan ekonomi finansial (NPV/IRR) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Selain intervensi struktural, masterplan modern juga menguji skenario non-struktural dan LID yang dibahas pada Bab 13; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I–II; Butler, D. et al. (2018), <em>Urban Drainage</em> (4th ed.), Ch. 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Skenario Low Impact Development (LID), Perubahan Iklim, dan Proyeksi Tata Guna Lahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemodelan intervensi berbasis alam (LID/SuDS), analisis dampak urbanisasi masa depan sesuai RTRW, serta skenario perubahan iklim terhadap kinerja sistem drainase.</p>

  <details>
  <summary><h3>A. Pemodelan komponen LID di EPA SWMM dan InfoWorks ICM (bioretensi, pervious pavement, sumur resapan)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan representasi lapisan fisik (surface, pavement, soil, storage, underdrain) untuk memodelkan fasilitas LID dalam subcatchment.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan unit LID seperti bioretensi, perkerasan berpori, dan sumur resapan serta menghitung pengurangan volume limpasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur lapisan vertikal modul LID pada EPA SWMM dan SuDS di InfoWorks ICM</li>
    <li>Penetapan luas unit LID, jumlah unit per subcatchment, dan lebar aliran keluar</li>
    <li>Pemodelan underdrain untuk kondisi tanah berlempung dengan permeabilitas rendah di Indonesia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi cakupan LID f<sub>LID</sub> = (N<sub>unit</sub> × A<sub>unit</sub>) / A<sub>sub</sub> menyatakan proporsi luas subcatchment yang dialirkan atau ditempati fasilitas resapan/tampungan mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan parameter konduktivitas hidrolik tanah K<sub>sat</sub> (mm/jam), porositas media penyimpanan φ, dan kapasitas simpan efektif V<sub>LID</sub> = A<sub>unit</sub> × (d<sub>surf</sub> + d<sub>soil</sub>·φ<sub>soil</sub> + d<sub>stor</sub>·φ<sub>stor</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kawasan parkir seluas A<sub>sub</sub> = 10.000 m² menerapkan perkerasan berpori (pervious pavement) seluas 3.000 m² (f<sub>LID</sub> = 30%) dengan tebal lapisan batu pecah d<sub>stor</sub> = 0,30 m berporositas φ<sub>stor</sub> = 0,40 dan genangan permukaan izin d<sub>surf</sub> = 0,02 m. Kapasitas tampung mikro perkerasan berpori tersebut adalah V<sub>LID</sub> = 3.000 × (0,02 + 0,30 × 0,40) = 3.000 × 0,14 = 420 m³. Latihan: hitung V<sub>LID</sub> jika luas perkerasan berpori 2.500 m², d<sub>stor</sub> = 0,25 m, φ<sub>stor</sub> = 0,40, dan d<sub>surf</sub> = 0,01 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemodelan hidrologi unit LID dalam SWMM/ICM dan tidak membahas detail gambar kerja arsitektur taman hujan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan LID dapat dikombinasikan dengan skenario perubahan tata guna lahan masa depan pada Subbab B; Sumber: Rossman &amp; Huber (2016), <em>SWMM Reference Manual Vol. III</em>, Ch. 5.</p>

  </details>

  <details>
  <summary><h3>B. Skenario urbanisasi masa depan sesuai proyeksi RTRW (peningkatan %Imperv)</h3></summary>

  <p><strong>Brief:</strong> Menguraikan cara menerjemahkan rencana pola ruang RTRW 20 tahun mendatang menjadi peningkatan koefisien kedap air dalam model drainase.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kerentanan saluran eksisting terhadap lonjakan debit akibat alih fungsi lahan terbuka menjadi kawasan terbangun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan Koefisien Dasar Bangunan (KDB) dan Koefisien Dasar Hijau (KDH) ke %Imperv</li>
    <li>Identifikasi zona pengembangan baru di bagian hulu DAS perkotaan</li>
    <li>Perbandingan lonjakan debit puncak dan luas genangan antara kondisi eksisting dan RTRW</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kedap air proyeksi %Imperv<sub>RTRW</sub> dihitung dari ketentuan maksimum KDB ditambah persentase prasarana jalan/parkir kedap air pada setiap zona peruntukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat skenario duplikat model baseline dengan memperbarui %Imperv, lebar W (akibat perubahan jaringan jalan), dan penyusutan luasan resapan; simulasikan pada hujan rencana yang sama untuk mengukur dampak murni urbanisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah subcatchment seluas 50 ha di pinggiran kota memiliki %Imperv eksisting 25% yang menghasilkan debit puncak 4,20 m³/s pada Q10. Berdasarkan RTRW, kawasan tersebut berubah menjadi permukiman padat dengan %Imperv<sub>RTRW</sub> = 70%. Jika kenaikan kedap air meningkatkan debit puncak menjadi 7,14 m³/s, lonjakan debit adalah (7,14 − 4,20) ÷ 4,20 × 100% = +70,0%. Latihan: hitung persentase lonjakan debit jika Q<sub>eks</sub> = 3,50 m³/s naik menjadi Q<sub>RTRW</sub> = 5,25 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemodelan dampak tata ruang pada drainase dan tidak membahas penyusunan dokumen hukum RTRW.</p>

  <h4>Keterkaitan</h4>
  <p>Lonjakan limpasan akibat urbanisasi sering kali diperparah oleh skenario perubahan iklim pada Subbab C; Sumber: Butler et al. (2018), Ch. 20.</p>

  </details>

  <details>
  <summary><h3>C. Skenario perubahan iklim: faktor eskalasi intensitas hujan dan kenaikan muka air laut</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan penerapan climate change uplift factor pada kurva IDF serta penambahan proyeksi sea level rise (SLR) di batas hilir.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun uji ketahanan (stress test) jaringan drainase terhadap proyeksi perubahan iklim jangka menengah dan panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan faktor pengali intensitas hujan ekstrem (climate uplift factor 10%–25%)</li>
    <li>Penambahan proyeksi kenaikan muka air laut IPCC pada kondisi batas pasang surut</li>
    <li>Evaluasi ketahanan infrastruktur eksisting terhadap kombinasi hujan lebih deras dan laut lebih tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas hujan tereskalasi I<sub>iklim</sub> = (1 + f<sub>cc</sub>) · I<sub>hist</sub>, dengan f<sub>cc</sub> adalah faktor eskalasi iklim tanpa dimensi, sedangkan elevasi laut rencana H<sub>laut,iklim</sub> = H<sub>laut,hist</sub> + ΔH<sub>SLR</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan deret waktu hujan rencana dengan faktor (1 + f<sub>cc</sub>) yang relevan untuk wilayah studi, dan naikkan kurva batas TIDAL sebesar ΔH<sub>SLR</sub> (misalnya +0,20 m hingga +0,50 m); bandingkan penambahan luas genangan terhadap kondisi dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Intensitas hujan rencana 1 jam kala ulang 10 tahun historis sebesar I<sub>hist</sub> = 85 mm/jam diuji dengan faktor eskalasi iklim f<sub>cc</sub> = 15% (0,15) dan kenaikan muka air laut ΔH<sub>SLR</sub> = +0,30 m. Maka intensitas baru I<sub>iklim</sub> = 1,15 × 85 = 97,75 mm/jam, dan jika HHWL awal +1,15 m, batas hilir naik menjadi 1,15 + 0,30 = +1,45 m. Latihan: hitung I<sub>iklim</sub> jika I<sub>hist</sub> = 110 mm/jam dan f<sub>cc</sub> = 20%.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aplikasi faktor perubahan iklim pada model drainase dan tidak membahas downscaling model iklim global (GCM).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan kombinasi intervensi hijau (LID) dan infrastruktur abu-abu untuk meredam skenario ini dibahas pada Subbab D; Sumber: IPCC AR6; Butler et al. (2018).</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi intervensi hijau–abu-abu (green-grey infrastructure) dalam skenario terpadu</h3></summary>

  <p><strong>Brief:</strong> Menguji sinergi antara fasilitas resapan mikro (LID) di persil/jalan dan saluran atau kolam detensi utama dalam menekan banjir perkotaan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skenario hibrida hijau–abu-abu serta memisahkan kontribusi reduksi dari masing-masing komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran LID dalam menahan hujan berintensitas kecil–menengah dan mengurangi beban awal saluran</li>
    <li>Peran infrastruktur abu-abu (saluran/kolam/pompa) dalam mengalirkan puncak hujan ekstrem</li>
    <li>Evaluasi efisiensi gabungan pada skenario hujan Q2, Q10, dan Q25</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi reduksi gabungan R<sub>gab</sub> (%) adalah pengurangan volume luapan total ketika unit LID di subcatchment dijalankan bersamaan dengan pelebaran saluran atau kolam detensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan empat skenario pembanding: Baseline, Hijau-saja (LID), Abu-abu-saja (Struktural), dan Kombinasi Hijau–Abu-abu; periksa apakah penerapan LID memungkinkan pengecilan dimensi kolam atau kapasitas pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q10, volume luapan baseline tercatat 100.000 m³. Skenario Hijau-saja (sumur resapan dan taman hujan di 25% kawasan) menurunkan luapan menjadi 78.000 m³ (reduksi 22%), sedangkan Abu-abu-saja menurunkan menjadi 18.000 m³ (reduksi 82%). Saat digabung (Hijau–Abu-abu), luapan turun menjadi 6.000 m³ (reduksi 94%) dan kebutuhan volume kolam berkurang 12.000 m³. Latihan: hitung persentase reduksi gabungan jika volume luapan turun dari 80.000 m³ menjadi 6.400 m³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi hidraulik kombinasi green-grey dan tidak membahas analisis jasa ekosistem non-hidraulik.</p>

  <h4>Keterkaitan</h4>
  <p>Skenario kombinasi yang efektif juga perlu mempertimbangkan kepatuhan prinsip zero delta Q pada Subbab E; Sumber: Kementerian PUPR (2014); Fletcher et al. (2015).</p>

  </details>

  <details>
  <summary><h3>E. Penilaian kebijakan zero delta Q runoff untuk izin pengembangan kawasan baru</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan pengujian syarat zero delta Q (debit puncak pasca-pembangunan tidak melebihi pra-pembangunan) menggunakan model SWMM/ICM pada kawasan baru.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kecukupan kolam detensi atau sumur resapan pengembang agar memenuhi prinsip zero delta Q sesuai ketentuan PUPR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan hidrograf pra-pembangunan (pre-development) dan pasca-pembangunan (post-development)</li>
    <li>Penentuan kapasitas tampungan retensi/detensi di dalam tapak proyek pengembang</li>
    <li>Pemeriksaan keberlanjutan efek pada kala ulang Q2, Q5, dan Q10 secara bersamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih debit puncak ΔQ = Q<sub>pasca+tampungan</sub> − Q<sub>pra</sub> (m³/s), dengan syarat kepatuhan kebijakan adalah ΔQ ≤ 0 pada titik buang (outfall) kawasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan lahan sebelum dibangun untuk memperoleh target Q<sub>pra</sub> pada Q2 dan Q10; modelkan jaringan internal kawasan baru beserta kolam/LID, lalu sesuaikan ukuran outlet orifis hingga Q<sub>pasca+tampungan</sub> ≤ Q<sub>pra</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lahan seluas 20 ha sebelum dibangun memiliki Q<sub>pra</sub> = 1,85 m³/s pada hujan Q10. Setelah dikembangkan menjadi kawasan komersial, debit puncak tanpa tampungan melonjak menjadi 4,10 m³/s. Setelah ditambahkan kolam detensi 7.500 m³ dengan orifis pembatas, debit keluar turun menjadi Q<sub>pasca+tampungan</sub> = 1,78 m³/s. Karena ΔQ = 1,78 − 1,85 = −0,07 m³/s (≤ 0), kawasan tersebut memenuhi syarat zero delta Q. Latihan: hitung ΔQ dan tentukan status kepatuhan jika Q<sub>pra</sub> = 2,40 m³/s dan Q<sub>pasca+tampungan</sub> = 2,52 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas verifikasi hidraulik zero delta Q dalam model dan tidak membahas prosedur perizinan bangunan (PBG/AMDAL) secara administratif.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil kedalaman dan kecepatan banjir dari berbagai skenario selanjutnya diterjemahkan menjadi peta bahaya dan risiko pada Bab 14; Sumber: Kementerian PUPR (2014), Pasal 11.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pemetaan Risiko Banjir Perkotaan dan Indeks Bahaya Hidrodinamis (h × v)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas transformasi hasil simulasi 2D InfoWorks ICM (kedalaman, kecepatan, dan durasi) menjadi klasifikasi bahaya hidrodinamis serta perhitungan risiko banjir untuk prioritas penanganan.</p>

  <details>
  <summary><h3>A. Klasifikasi bahaya hidrodinamis berdasarkan kedalaman h, kecepatan v, dan produk h × v</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan pengkelasan tingkat bahaya banjir bagi pejalan kaki, kendaraan, dan bangunan menggunakan parameter kedalaman dan momentum aliran permukaan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung indeks bahaya hidrodinamis pada setiap sel mesh 2D dan mengelompokkannya ke dalam kelas bahaya rendah hingga ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan evaluasi kedalaman h saja pada jalan miring dengan kecepatan aliran tinggi</li>
    <li>Formulasi Hazard Rating (HR) atau produk h × (v + 0,5) untuk keselamatan pejalan kaki</li>
    <li>Ambang batas stabilitas kendaraan terparkir/melintas pada genangan bergerak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks bahaya gabungan (Flood Hazard Rating) dapat dirumuskan sebagai HR = h · (v + 0,5) + DF, dengan h adalah kedalaman (m), v adalah magnitudo kecepatan (m/s), dan DF adalah faktor debris (0–1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai h × v atau HR untuk setiap elemen mesh 2D dari nilai maksimum simultan; klasifikasikan tingkat bahaya menjadi Rendah (HR &lt; 0,75), Sedang (0,75 ≤ HR &lt; 1,25), Tinggi (1,25 ≤ HR &lt; 2,0), dan Ekstrem (HR ≥ 2,0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sebuah jalan menurun yang tergenang, simulasi mencatat kedalaman h = 0,45 m, kecepatan v = 1,80 m/s, dan faktor debris DF = 0,5 (area perkotaan padat). Produk h × v = 0,45 × 1,80 = 0,81 m²/s, sedangkan nilai HR = 0,45 × (1,80 + 0,50) + 0,50 = 1,035 + 0,50 = 1,535 (kategori Bahaya Tinggi bagi pejalan kaki dan kendaraan). Latihan: hitung h × v dan HR jika h = 0,60 m, v = 1,10 m/s, dan DF = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perhitungan indeks bahaya dari output 2D dan tidak membahas mekanika keruntuhan struktur jembatan.</p>

  <h4>Keterkaitan</h4>
  <p>Peta kelas bahaya hidrodinamis selanjutnya digabungkan dengan kerentanan dan aset terpapar pada Subbab B; Sumber: Defra / Environment Agency (2006), <em>Flood Risks to People</em>; Smith et al. (2014).</p>

  </details>

  <details>
  <summary><h3>B. Integrasi peta bahaya 2D dengan data paparan penduduk, bangunan, dan fasilitas vital</h3></summary>

  <p><strong>Brief:</strong> Menguraikan teknik tumpang susun (overlay) GIS antara poligon bahaya 2D dengan data kepadatan penduduk, persil bangunan, sekolah, dan rumah sakit.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi jumlah jiwa, unit bangunan, dan panjang jalan yang terdampak oleh setiap kelas bahaya banjir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Overlay peta kedalaman/bahaya maksimum terhadap layer tapak bangunan dan jaringan jalan</li>
    <li>Penghitungan jumlah penduduk terpapar berdasarkan kepadatan per kelurahan atau blok</li>
    <li>Identifikasi fasilitas kritis (puskesmas, gardu listrik, sekolah, jalan arteri) dalam zona bahaya tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat paparan bangunan E<sub>bang</sub> (unit) dan penduduk terpapar E<sub>jiwa</sub> (jiwa) dihitung dengan menjumlahkan objek yang beririsan dengan sel bahaya di atas ambang kedalaman kritis h<sub>min</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan spatial join antara hasil poligon bahaya InfoWorks ICM dan layer aset perkotaan di QGIS/ArcGIS; tetapkan aturan bahwa bangunan dianggap terdampak jika kedalaman di sekelilingnya ≥ 0,15 m atau 0,20 m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kelurahan memiliki luas blok permukiman 40 ha dengan kepadatan rata-rata 250 jiwa/ha dan 60 bangunan/ha. Hasil overlay peta bahaya Q10 menunjukkan 8,5 ha permukiman berada pada zona bahaya sedang–tinggi (h ≥ 0,30 m). Maka estimasi paparan adalah 8,5 × 250 = 2.125 jiwa dan 8,5 × 60 = 510 bangunan terdampak. Latihan: hitung estimasi jiwa dan bangunan terdampak jika 6,0 ha zona permukiman berkepadatan 200 jiwa/ha dan 50 bangunan/ha tergenang h ≥ 0,30 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas analisis paparan spasial berbasis GIS dan tidak membahas survei sensus demografi di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Angka paparan dan kedalaman banjir digunakan untuk menaksir kurva kerusakan ekonomi pada Subbab C; Sumber: BNPB (2012), <em>Perka BNPB No. 2 Tahun 2012</em>.</p>

  </details>

  <details>
  <summary><h3>C. Estimasi kerugian ekonomi langsung menggunakan kurva kedalaman–kerusakan (depth-damage curve)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan cara menghitung Expected Annual Damage (EAD) dari beberapa kala ulang banjir menggunakan fungsi kerusakan berbasis kedalaman.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran kerugian ekonomi langsung per kejadian dan kerugian tahunan rata-rata (EAD) sebagai dasar pembenaran investasi proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kurva depth-damage untuk kelas hunian, komersial, dan infrastruktur jalan</li>
    <li>Perhitungan kerugian total kejadian banjir untuk kala ulang Q2, Q5, Q10, Q25, dan Q50</li>
    <li>Integrasi luas di bawah kurva probabilitas–kerugian untuk memperoleh EAD</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Expected Annual Damage (EAD) dihitung secara trapesium dari probabilitas terlampaui tahunan p<sub>i</sub> = 1/T<sub>i</sub> dan kerugian D<sub>i</sub> (Rp) melalui EAD = ∑ 0,5 · (p<sub>i</sub> − p<sub>i+1</sub>) · (D<sub>i</sub> + D<sub>i+1</sub>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak kedalaman banjir di tiap poligon bangunan untuk minimal 3–4 kala ulang berbeda; kalikan fraksi kerusakan dari kurva depth-damage dengan nilai aset bangunan untuk memperoleh D<sub>i</sub>, lalu integrasikan terhadap p<sub>i</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan kerugian langsung untuk Q2 (p = 0,50) adalah D<sub>2</sub> = Rp2,0 miliar, Q5 (p = 0,20) adalah D<sub>5</sub> = Rp6,0 miliar, dan Q25 (p = 0,04) adalah D<sub>25</sub> = Rp14,0 miliar (asumsi kerugian nol di bawah p = 0,50 tidak dihitung di segmen ini). Segmen Q2–Q5: 0,5×(0,50−0,20)×(2,0+6,0) = 1,20 miliar; segmen Q5–Q25: 0,5×(0,20−0,04)×(6,0+14,0) = 1,60 miliar. EAD parsial = 1,20 + 1,60 = Rp2,80 miliar/tahun. Latihan: hitung kontribusi EAD segmen antara Q10 (p = 0,10, D = Rp8,0 miliar) dan Q50 (p = 0,02, D = Rp18,0 miliar).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas taksiran kerugian langsung untuk evaluasi skenario drainase dan tidak membahas valuasi asuransi atau dampak makroekonomi tidak langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Pengurangan EAD dari skenario intervensi menjadi masukan penentu prioritas program pada Subbab D dan E; Sumber: Penning-Rowsell et al. (2013); Butler et al. (2018).</p>

  </details>

  <details>
  <summary><h3>D. Pembuatan animasi dan peta tematik genangan (kedalaman, durasi, waktu tiba banjir)</h3></summary>

  <p><strong>Brief:</strong> Menguraikan penyusunan produk visualisasi informatif dari InfoWorks ICM untuk mempermudah komunikasi risiko kepada pemerintah daerah dan masyarakat.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan peta tematik kedalaman maksimum, peta durasi genangan, dan peta waktu tiba banjir (time to inundation).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta selubung kedalaman maksimum (Max Depth) dengan palet warna standar intuitif</li>
    <li>Peta durasi genangan di atas ambang 0,30 m untuk menilai gangguan lalu lintas</li>
    <li>Peta waktu tiba gelombang banjir (Time to First Flooding) untuk perencanaan evakuasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tiba banjir T<sub>tiba</sub> (menit) adalah selisih waktu dari awal hujan hingga sel 2D pertama kali mencapai kedalaman ambang kritis (misalnya h ≥ 0,15 m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspor raster GeoTIFF atau shapefile hasil maksimum dari InfoWorks ICM ke QGIS; terapkan simbologi konsisten di seluruh skenario (misalnya 0,15–0,30 m, 0,30–0,70 m, 0,70–1,50 m, &gt; 1,50 m) agar mudah dibandingkan secara visual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suatu kejadian hujan durasi 2 jam, sebuah titik jalan rendah mencapai h = 0,15 m pada menit ke-45 dan kembali surut di bawah 0,15 m pada menit ke-195. Maka waktu tiba banjir T<sub>tiba</sub> = 45 menit dan durasi genangan kritisnya = 195 − 45 = 150 menit (2,5 jam). Latihan: hitung durasi genangan kritis jika banjir mulai mencapai 0,15 m pada menit ke-35 dan surut di bawah 0,15 m pada menit ke-215.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kartografi dan visualisasi output model dan tidak membahas pengembangan dashboard web interaktif.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh peta risiko dan indikator kerugian dirangkum menjadi urutan prioritas proyek dalam masterplan pada Subbab E dan Bab 15; Sumber: Autodesk / Innovyze (2023), <em>InfoWorks ICM Technical Reference</em>, 2D &amp; 1D-2D Simulation Engine.</p>

  </details>

  <details>
  <summary><h3>E. Penyusunan peringkat prioritas penanganan sub-DAS berbasis skor risiko</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan penyusunan sistem pembobotan multi-kriteria (MCDA) untuk menentukan urutan pendanaan penanganan sub-DAS pada anggaran daerah yang terbatas.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel peringkat prioritas sub-DAS berdasarkan bahaya fisik, jumlah penduduk terdampak, fasilitas vital, dan efektivitas reduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi skor indikator antar-sub-DAS (luas genangan, durasi, penduduk, fasilitas vital)</li>
    <li>Pembobotan kriteria teknis dan sosial bersama pemangku kepentingan pemerintah daerah</li>
    <li>Pengelompokan program menjadi Prioritas 1 (Jangka Pendek), Prioritas 2 (Menengah), dan Prioritas 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor Prioritas Total S<sub>tot</sub> = ∑ w<sub>k</sub> · X<sub>k,norm</sub>, dengan w<sub>k</sub> adalah bobot kriteria ke-k (∑w<sub>k</sub> = 1) dan X<sub>k,norm</sub> adalah nilai indikator ternormalisasi (skala 0–100).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks skor untuk seluruh sub-DAS yang dimodelkan; tetapkan ambang batas skor (misalnya S<sub>tot</sub> ≥ 75 untuk Prioritas 1 mendesak) sebagai dasar penyusunan tahapan masterplan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sub-DAS A memiliki skor ternormalisasi: Bahaya Hidrodinamis = 90 (bobot 0,40), Populasi Terdampak = 80 (bobot 0,35), dan Fasilitas Vital = 70 (bobot 0,25). Maka S<sub>tot,A</sub> = (0,40×90) + (0,35×80) + (0,25×70) = 36,0 + 28,0 + 17,5 = 81,5. Sementara Sub-DAS B dengan skor 60, 70, 50 mendapat S<sub>tot,B</sub> = 24,0 + 24,5 + 12,5 = 61,0. Sub-DAS A menempati Prioritas 1. Latihan: hitung S<sub>tot</sub> jika skor Bahaya = 75, Populasi = 85, dan Fasilitas Vital = 60 dengan bobot yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penentuan prioritas teknis berbasis model dan tidak membahas mekanisme penganggaran APBD/APBN.</p>

  <h4>Keterkaitan</h4>
  <p>Peringkat prioritas ini menjadi kerangka utama penyusunan dokumen Masterplan Drainase pada Bab 15; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Pemodelan dalam Masterplan Drainase dan Kriteria Kementerian PUPR</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas integrasi pemodelan EPA SWMM dan InfoWorks ICM ke dalam penyusunan Rencana Induk (Masterplan) Sistem Drainase Perkotaan sesuai Permen PU No. 12/PRT/M/2014 dan SNI 2415:2016.</p>

  <details>
  <summary><h3>A. Keselarasan pemodelan dinamis dengan Permen PU No. 12/PRT/M/2014 dan SNI 2415:2016</h3></summary>

  <p><strong>Brief:</strong> Memetakan ketentuan kala ulang hujan rencana, kriteria tinggi genangan izin, serta klasifikasi kota terhadap pengaturan skenario di dalam model.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kala ulang hujan dan ambang kinerja saluran yang tepat sesuai kategori kota (Metropolitan, Besar, Sedang, Kecil) dan hierarki saluran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi saluran primer, sekunder, dan tersier beserta kala ulang desain masing-masing</li>
    <li>Batasan tinggi genangan maksimal (< 30 cm) dan waktu surut (< 2 jam) dalam kriteria PUPR</li>
    <li>Penyesuaian kala ulang khusus untuk kawasan strategis, pusat niaga, dan jalan tol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kala ulang desain T<sub>desain</sub> (tahun) dalam Permen PU No. 12/PRT/M/2014 bergantung pada ukuran kota (Metropolitan/Besar/Sedang/Kecil) dan luas daerah tangkapan saluran (ha), dengan batasan genangan terizinkan H<sub>izin</sub> dan durasi D<sub>izin</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konfigurasikan hujan rencana T = 2, 5, 10, dan 25 tahun di model SWMM/ICM sesuai matriks tipologi kota; periksa kepatuhan setiap saluran terhadap kriteria bebas luapan pada kala ulang desain dan batas durasi genangan pada kala ulang lebih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kota besar (penduduk 500.000–1.000.000 jiwa), saluran sekunder dengan luas tangkapan 150 ha (100–500 ha) menggunakan kala ulang desain T = 5–10 tahun, sedangkan saluran primer (&gt; 500 ha) menggunakan T = 10–25 tahun. Bila simulasi T = 10 tahun menunjukkan genangan 0,25 m selama 45 menit, maka masih memenuhi batas (&lt; 0,30 m dan &lt; 120 menit). Latihan: jika suatu kota kecil (100.000 jiwa) mengalami genangan 0,35 m selama 150 menit pada kala ulang desain, tentukan selisihnya terhadap batas izin 0,30 m dan 120 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penerapan kriteria regulasi PUPR ke dalam parameter uji model dan tidak membahas aspek kelembagaan dinas.</p>

  <h4>Keterkaitan</h4>
  <p>Kepatuhan terhadap kriteria PUPR menentukan ruang lingkup sistem polder maupun makro-mikro pada Subbab B; Sumber: Kementerian PUPR (2014), Lampiran I; BSN (2016), SNI 2415:2016.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi sistem drainase makro, mikro, dan polder dalam satu model terpadu</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan cara memodelkan keterkaitan antara jaringan tersier/jalan (mikro), kolektor/induk (makro), dan sub-sistem polder tertutup.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun model masterplan kota secara utuh tanpa memutus interaksi aliran antara saluran mikro dan badan sungai makro.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian zona gravitasi penuh vs zona sistem polder bertanggul</li>
    <li>Pemodelan pintu pengatur (flap gate/sluice gate) di batas antara saluran mikro dan kanal makro</li>
    <li>Pengelolaan ukuran model besar melalui penyederhanaan jaringan tersier yang tepat (skeletonization)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penyederhanaan jaringan (skeletonization) dinyatakan dengan rasio panjang saluran termodelkan terhadap panjang total jaringan eksisting r<sub>skel</sub> = L<sub>model</sub> / L<sub>total</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan seluruh saluran primer, sekunder, dan ruas tersier yang berada di titik rawan banjir; untuk kawasan permukiman yang tidak bermasalah, gabungkan saluran tersier menjadi parameter subcatchment yang terhubung langsung ke kolektor sekunder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kota memiliki total panjang saluran primer 45 km, sekunder 120 km, dan tersier 335 km (L<sub>total</sub> = 500 km). Dalam model masterplan, seluruh saluran primer (45 km), seluruh sekunder (120 km), dan 35 km tersier di titik kritis dimasukkan secara eksplisit, sehingga L<sub>model</sub> = 45 + 120 + 35 = 200 km dan r<sub>skel</sub> = 200 ÷ 500 = 40%. Latihan: hitung r<sub>skel</sub> jika 30 km primer, 90 km sekunder, dan 20 km tersier dimodelkan dari total 350 km jaringan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arsitektur model masterplan skala kota dan tidak membahas desain detail saluran tersier perumahan (DED).</p>

  <h4>Keterkaitan</h4>
  <p>Model masterplan terpadu menjadi dasar penghitungan kebutuhan prasarana per tahap pada Subbab C; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

  <details>
  <summary><h3>C. Penahapan pembangunan (jangka pendek, menengah, panjang) dan pengujian bertahap di model</h3></summary>

  <p><strong>Brief:</strong> Menguraikan cara mensimulasikan skenario tahapan implementasi 5 tahunan agar urutan konstruksi tidak justru memicu banjir di ruas lain.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji skenario Tahap 1, Tahap 2, dan Tahap 3 secara berurutan untuk menjamin setiap fase pembangunan memberi manfaat langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip konstruksi dari hilir ke hulu (downstream-first) agar air tidak tertahan</li>
    <li>Uji simulasi antara (interim scenario) saat sebagian proyek baru selesai dibangun</li>
    <li>Penyesuaian jadwal konstruksi kolam detensi sebelum pelebaran saluran hulu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator manfaat antar-tahap ΔA<sub>tahap,k</sub> = A<sub>tahap,k-1</sub> − A<sub>tahap,k</sub> (ha) mengukur penurunan luas genangan bersih yang diperoleh tepat setelah selisainya paket proyek tahap ke-k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat skenario berantai di ICM/SWMM: Tahap 1 (rehabilitasi muara &amp; pompa hilir), Tahap 2 (kolam detensi tengah &amp; sekunder), Tahap 3 (pelebaran hulu &amp; LID); pastikan tidak ada tahap yang menaikkan HGL di segmen hilirnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas genangan baseline 80 ha, lalu Tahap 1 (pompa &amp; muara) menurunkannya menjadi 52 ha (ΔA<sub>1</sub> = 28 ha), Tahap 2 (kolam &amp; sekunder) menjadi 22 ha (ΔA<sub>2</sub> = 30 ha), dan Tahap 3 (hulu) menjadi 6 ha (ΔA<sub>3</sub> = 16 ha), maka kontribusi relatif Tahap 1–3 masing-masing 37,8%, 40,5%, dan 21,6% dari total reduksi 74 ha. Latihan: hitung total reduksi dan persentase kontribusi masing-masing tahap jika baseline 50 ha turun menjadi 35 ha (Tahap 1), 15 ha (Tahap 2), dan 5 ha (Tahap 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas simulasi tahapan fisik proyek masterplan dan tidak membahas penyusunan jadwal pengadaan lelang.</p>

  <h4>Keterkaitan</h4>
  <p>Rencana bertahap yang telah teruji hidraulik ini perlu diharmoniskan dengan proyeksi anggaran dan dokumen DED pada Subbab D dan E; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

  <details>
  <summary><h3>D. Transisi dari model Masterplan menuju Detail Engineering Design (DED)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan penyempurnaan model dari skala masterplan ke skala DED melalui survei topografi rinci, dimensi struktur aktual, dan pengujian kehilangan energi lokal.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan ketelitian model masterplan agar siap digunakan untuk menetapkan elevasi invert, dimensi tulangan, dan profil memanjang gambar DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan detail saluran tersier, inlet tangkapan jalan (road gully), dan utilitas bawah tanah</li>
    <li>Pembaruan elevasi invert dari hasil survei topografi skala 1:1.000 atau 1:500</li>
    <li>Verifikasi ulang profil HGL dan freeboard pada setiap ruas rencana konstruksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi selisih elevasi desain Δz<sub>DED</sub> = |z<sub>survei</sub> − z<sub>DEM</sub>| (m) menunjukkan perbedaan antara elevasi tanah model masterplan berbasis DEM dan hasil ukur topografi detail DED.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat beralih ke DED, ganti seluruh elevasi estimasi DEM dengan hasil ukur sipat datar (waterpass/total station) pada interval 25–50 m; masukkan posisi lintasan utilitas (pipa PDAM, kabel) yang memengaruhi profil gorong-gorong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam dokumen masterplan, elevasi dasar saluran di titik STA 0+200 diperkirakan +3,40 m berdasarkan selisih terhadap DEM. Hasil survei waterpass DED mencatat elevasi dasar aktual +3,18 m sehingga Δz<sub>DED</sub> = |3,18 − 3,40| = 0,22 m. Jika muka air rencana tetap +4,50 m, kedalaman aliran aktual menjadi 4,50 − 3,18 = 1,32 m (bukan 1,10 m). Latihan: hitung Δz<sub>DED</sub> dan kedalaman aktual jika z<sub>DEM</sub> = +2,85 m, z<sub>survei</sub> = +2,65 m, dan H<sub>rencana</sub> = +3,90 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembaruan data hidraulik dari masterplan ke DED dan tidak membahas perhitungan struktur beton bertulang.</p>

  <h4>Keterkaitan</h4>
  <p>Standar penyajian keluaran model untuk berita acara dan serah terima konsultan diuraikan pada Subbab E; Sumber: BSN (2016), SNI 2415:2016.</p>

  </details>

  <details>
  <summary><h3>E. Standar penyajian hasil pemodelan untuk konsultan dan instansi PUPR</h3></summary>

  <p><strong>Brief:</strong> Merumuskan isi minimum laporan pemodelan hidraulik (Model Build Report) agar mudah diperiksa oleh Pejabat Pembuat Komitmen (PPK) dan tim teknis balai.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun paket serahan pemodelan yang lengkap, mencakup file model (.inp/.icmm), laporan kalibrasi, tabel profil HGL, dan peta genangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan: metodologi, inventarisasi data, kalibrasi-validasi, skenario, dan kesimpulan</li>
    <li>Penyajian tabel profil HGL memanjang dan daftar titik kritis per sub-sistem</li>
    <li>Pengarsipan paket file model digital yang dapat dijalankan ulang (reproducible model package)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan serahan model mencakup rasio verifikasi paket R<sub>serah</sub> = N<sub>item_valid</sub> / N<sub>item_wajib</sub> × 100%, mencakup file input, deret waktu hujan, hotstart, dan shapefile hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan file .inp (atau ekspor .icmm), file hujan/pasut eksternal, log Status Report dengan Continuity Error &lt; 2%, serta peta PDF/GIS seluruh skenario dalam satu struktur folder terdokumentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paket serahan proyek terdiri atas 10 komponen wajib (model .inp, file hujan, file pasut, hotstart, matriks kalibrasi, laporan validasi, tabel HGL, peta Q5, peta Q10, dan peta skenario terpilih). Jika 9 komponen tersedia lengkap namun file hujan eksternal tertinggal sehingga model gagal dijalankan ulang, R<sub>serah</sub> = 9 ÷ 10 × 100% = 90% dan belum dapat diserahterimakan sebelum file hujan dilengkapi. Latihan: hitung R<sub>serah</sub> jika 11 dari 12 komponen wajib tersedia.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas standar dokumentasi serahan teknis pemodelan dan tidak membahas dokumen penagihan termin proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Untuk mempercepat simulasi banyak skenario masterplan dan menghasilkan tabel/grafik otomatis, otomasi dengan skrip dibahas pada Bab 16; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Otomasi Pemodelan: PySWMM, ICMExchange (Ruby), dan Analisis Batch</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemanfaatan pemrograman untuk mengotomasi ratusan skenario pemodelan, menerapkan kontrol waktu nyata (RTC) kustom, dan mengekstrak metrik massal dari EPA SWMM maupun InfoWorks ICM.</p>

  <details>
  <summary><h3>A. Otomasi simulasi batch dan ekstraksi hasil EPA SWMM menggunakan Python (PySWMM / swmm-api)</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan cara memodifikasi parameter file .inp secara terprogram, menjalankan simulasi berurutan, dan membaca output biner (.out) menggunakan Python.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat skrip Python sederhana untuk menjalankan multi-skenario hujan dan merekap debit puncak serta volume banjir otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan dan penyuntingan parameter file .inp dengan pustaka swmm-api atau manipulasi teks</li>
    <li>Eksekusi simulasi bertahap menggunakan PySWMM (Simulation, Nodes, Links)</li>
    <li>Ekspor otomatis tabel ringkasan Q<sub>max</sub>, H<sub>max</sub>, dan volume luapan ke format CSV/Excel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu eksekusi batch T<sub>batch</sub> = N<sub>sken</sub> · t<sub>run</sub> / N<sub>worker</sub>, dengan N<sub>sken</sub> adalah jumlah skenario, t<sub>run</sub> durasi 1 simulasi (s), dan N<sub>worker</sub> jumlah proses paralel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pustaka swmm-api atau PySWMM untuk mengulang daftar skenario (misalnya kombinasi 4 kala ulang × 3 skenario tata guna lahan × 3 alternatif saluran); simpan hasil langsung ke DataFrame/CSV agar bebas dari kesalahan salin-tempel manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah studi masterplan menguji 4 kala ulang (Q2, Q5, Q10, Q25) pada 3 kondisi tata guna lahan dan 5 alternatif intervensi, sehingga total N<sub>sken</sub> = 4 × 3 × 5 = 60 skenario. Jika t<sub>run</sub> = 45 detik dan dijalankan paralel pada N<sub>worker</sub> = 4 inti CPU, maka T<sub>batch</sub> = (60 × 45) ÷ 4 = 675 detik = 11,25 menit. Latihan: hitung T<sub>batch</sub> (menit) untuk 48 skenario dengan t<sub>run</sub> = 60 detik dan N<sub>worker</sub> = 6 inti CPU.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alur otomasi Python untuk EPA SWMM dan tidak membahas dasar pemrograman Python dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Selain menjalankan batch pasif, PySWMM juga mendukung kontrol langkah-demi-langkah pada Subbab B; Sumber: McDonnell et al. (2020), <em>PySWMM: The Python Interface to Stormwater Management Model</em>, JOSS.</p>

  </details>

  <details>
  <summary><h3>B. Implementasi logika kendali kustom (Custom RTC) langkah-demi-langkah melalui PySWMM</h3></summary>

  <p><strong>Brief:</strong> Menguraikan interaksi langsung di dalam loop simulasi PySWMM untuk mengatur bukaan pintu dan kecepatan pompa berdasarkan sensor muka air atau prakiraan hujan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis logika kontrol kompleks (seperti kendali prediktif atau penyeimbangan beban pompa) yang sulit ditulis pada aturan statis SWMM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi langkah waktu `for step in sim:` untuk membaca kedalaman node secara real-time</li>
    <li>Pengaturan `target_setting` pada pompa (kecepatan VFD) maupun bukaan pintu air</li>
    <li>Penerapan logika histeresis dan penjadwalan rotasi pompa untuk meratakan jam operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengaturan bukaan atau kapasitas relatif u(t) ∈ [0, 1] diperbarui pada setiap langkah simulasi Δt berdasarkan fungsi kendali u(t) = f(h<sub>sensor</sub>(t), Q<sub>hulu</sub>(t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di dalam loop `sim`, baca kedalaman node pantau; hitung `target_setting` baru dan pastikan perubahan setting per langkah dibatasi (rate limiter) agar tidak menimbulkan lonjakan osilasi numerik di saluran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah stasiun pompa berkapasitas 3,0 m³/s dikendalikan dengan VFD melalui PySWMM: jika kedalaman sumur h &lt; 1,5 m maka u = 0,0; jika 1,5 ≤ h ≤ 3,0 m maka u = (h − 1,5) ÷ 1,5; dan jika h &gt; 3,0 m maka u = 1,0. Pada saat h = 2,40 m, nilai setting adalah u = (2,40 − 1,50) ÷ 1,50 = 0,60 sehingga debit pompa Q = 0,60 × 3,0 = 1,80 m³/s. Latihan: hitung u dan debit pompa Q jika h = 2,10 m dengan kurva linear yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas simulasi RTC berbasis perangkat lunak dan tidak membahas pemrograman PLC fisik di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Otomasi serupa pada lingkungan InfoWorks ICM dijalankan menggunakan skrip Ruby ICMExchange pada Subbab C; Sumber: McDonnell et al. (2020).</p>

  </details>

  <details>
  <summary><h3>C. Otomasi InfoWorks ICM menggunakan Ruby scripting dan ICMExchange</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan konsep antarmuka Ruby di InfoWorks ICM untuk mengeksekusi validasi jaringan, menjalankan antrean simulasi, dan mengekspor hasil secara otomatis.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arsitektur skrip Ruby (UI script maupun ICMExchange headless) untuk mempercepat alur kerja konsultan pada model ICM berukuran besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan Ruby UI scripts (interaktif di jendela ICM) vs ICMExchange (eksekusi batch tanpa GUI)</li>
    <li>Kueri atribut jaringan dan pembaruan nilai parameter secara massal melalui objek WSModelObject</li>
    <li>Otomasi ekspor hasil ke CSV/Shapefile setelah antrean simulasi selesai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skrip ICMExchange bekerja pada objek basis data (WSApplication, WSOpenNetwork, WSSim) untuk mengotomatiskan alur: Buka Jaringan → Edit/Validasi → Run → Ekspor Hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skrip Ruby UI untuk tugas pembersihan data rutin dan gunakan `IExchange.exe` saat menjalankan lusinan skenario 1D-2D di malam hari atau di server kerja agar antarmuka grafis tidak membebani memori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu skenario 1D-2D InfoWorks ICM memerlukan waktu simulasi 25 menit dan proses ekspor peta manual memakan waktu 10 menit per skenario, untuk 12 skenario waktu total manual adalah 12 × (25 + 10) = 420 menit (7,0 jam) dengan pengawasan operator penuh. Dengan skrip ICMExchange yang mengekspor otomatis, waktu kerja aktif operator turun menjadi sekitar 15 menit untuk menyiapkan skrip (penghematan waktu operator 96,4%). Latihan: hitung total waktu eksekusi mesin untuk 8 skenario berdurasi 30 menit per skenario ditambah ekspor otomatis 2 menit per skenario.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengenalan alur otomasi Ruby di InfoWorks ICM dan tidak membahas referensi lengkap seluruh API kelas Ruby ICM.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ekspor massal dari Python maupun Ruby selanjutnya diolah untuk analisis ketidakpastian dan optimasi pada Subbab D dan E; Sumber: Autodesk / Innovyze (2023), <em>ICMExchange Documentation</em>.</p>

  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas multi-parameter dan simulasi Monte Carlo sederhana</h3></summary>

  <p><strong>Brief:</strong> Menguraikan teknik penarikan sampel parameter acak (Monte Carlo) menggunakan skrip untuk memetakan pita ketidakpastian (uncertainty band) hidrograf keluaran.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan simulasi Monte Carlo terbatas dan menyajikan interval kepercayaan (misalnya persentil ke-5 hingga ke-95) pada prediksi debit atau kedalaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan distribusi probabilitas parameter tak pasti (misalnya Manning n dan %Imperv ±15%)</li>
    <li>Penarikan N sampel acak (Latin Hypercube atau acak seragam) melalui skrip Python</li>
    <li>Ekstraksi batas bawah (P5), median (P50), dan batas atas (P95) hidrograf debit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pita ketidakpastian pada waktu puncak U<sub>90</sub> = Q<sub>P95</sub> − Q<sub>P5</sub> (m³/s) menunjukkan rentang sebaran prediksi model akibat ketidakpastian parameter masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan minimal 50–100 iterasi acak pada parameter paling sensitif (dari Bab 10); hitung kuantil ke-5, ke-50, dan ke-95 untuk setiap langkah waktu dan tampilkan sebagai pita berarsir di sekitar hidrograf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 simulasi Monte Carlo pada sebuah saluran sekunder, diperoleh nilai debit puncak terurut: persentil ke-5 Q<sub>P5</sub> = 5,40 m³/s, median Q<sub>P50</sub> = 6,25 m³/s, dan persentil ke-95 Q<sub>P95</sub> = 7,30 m³/s. Lebar pita ketidakpastian 90% adalah U<sub>90</sub> = 7,30 − 5,40 = 1,90 m³/s (atau ±15,2% relatif terhadap median). Latihan: hitung U<sub>90</sub> dan persentase relatif terhadap median jika Q<sub>P5</sub> = 8,20 m³/s, Q<sub>P50</sub> = 9,50 m³/s, dan Q<sub>P95</sub> = 11,05 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas analisis ketidakpastian berbasis skrip pada model drainase dan tidak membahas metode inferensi Bayesian penuh (GLUE/MCMC).</p>

  <h4>Keterkaitan</h4>
  <p>Skrip batch juga dapat dimanfaatkan untuk mengekstrak dan membandingkan data pada audit jaminan mutu model di Bab 17; Sumber: Beven, K. (2009), <em>Environmental Modelling: An Uncertain Future?</em>.</p>

  </details>

  <details>
  <summary><h3>E. Pengolahan otomatis profil HGL, tabel bottleneck, dan grafik komparatif</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan penyusunan alur pasca-pemrosesan (post-processing) untuk menghasilkan grafik profil memanjang HGL dan grafik perbandingan hidrograf secara otomatis.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun skrip pasca-pemrosesan untuk memproduksi gambar dan tabel laporan yang konsisten antar-skenario.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi elevasi dasar, mahkota pipa (crown), elevasi tanah, dan HGL maksimum sepanjang jalur kritis</li>
    <li>Pembuatan grafik profil memanjang otomatis menggunakan Matplotlib untuk laporan konsultan</li>
    <li>Penyusunan tabel perbandingan kinerja skenario (kapasitas penuh, surcharge, dan volume luapan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang bebas vertikal (freeboard atau surcharge) pada node ke-j dihitung sebagai ΔH<sub>j</sub> = z<sub>ground,j</sub> − H<sub>max,j</sub> (m), bernilai positif jika aman dan ≤ 0 jika meluap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan daftar urutan node dari hulu ke hilir pada koridor utama; gunakan skrip Python untuk menarik `max_depth` tiap node dari hasil simulasi, menjumlahkannya dengan `invert_elevation`, lalu memplotkannya bersama garis tanah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sepanjang 3 node berurutan (J1, J2, J3) dengan elevasi tanah [+5,00; +4,60; +4,20] m dan invert [+3,00; +2,70; +2,40] m, simulasi mencatat kedalaman maksimum [1,65; 1,95; 1,50] m. Elevasi HGL maksimum adalah [+4,65; +4,65; +3,90] m, sehingga ΔH pada J1 = +0,35 m (aman), J2 = −0,05 m (meluap 5 cm di atas tanah), dan J3 = +0,30 m (aman). Latihan: hitung HGL maksimum dan ΔH untuk 2 node dengan z<sub>ground</sub> [+6,00; +5,50] m, invert [+4,00; +3,60] m, dan kedalaman maksimum [1,80; 2,00] m.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas otomasi visualisasi pasca-pemrosesan dan tidak membahas desain grafis tata letak dokumen.</p>

  <h4>Keterkaitan</h4>
  <p>Keluaran tabel dan grafik otomatis ini menjadi bahan pemeriksaan silang pada prosedur Jaminan Mutu (QA/QC) Bab 17; Sumber: McDonnell et al. (2020).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Penjaminan Mutu Model (QA/QC), Kesalahan Umum, dan Cross-Check dengan Metode Statis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prosedur penjaminan mutu (Quality Assurance / Quality Control) model hidraulik dinamis, identifikasi kesalahan pemodelan yang paling sering terjadi, serta pengecekan kewajaran (sanity check) terhadap metode Rasional dan HSPW pada Buku 17.</p>

  <details>
  <summary><h3>A. Daftar periksa QA/QC masukan model (unit, datum, parameter fisik, dan topologi)</h3></summary>

  <p><strong>Brief:</strong> Menyusun protokol inspeksi pra-simulasi untuk memastikan tidak ada kesalahan satuan, datum elevasi, atau parameter di luar rentang fisik.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit QA/QC mandiri sebelum menyerahkan model untuk kalibrasi maupun penelaahan pihak ketiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi keseragaman satuan (CMS vs LPS, SI vs US) dan sistem proyeksi koordinat</li>
    <li>Audit keselarasan datum elevasi antara survei terestris, DEM, dan data pasang surut</li>
    <li>Pemeriksaan anomali kemiringan saluran, ukuran pipa nol/ekstrem, dan nilai Manning n tidak wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kelulusan pemeriksaan QA/QC Q<sub>pass</sub> = N<sub>cek_lolos</sub> / N<sub>cek_total</sub> × 100% harus mencapai 100% untuk item kritis (datum, satuan, konektivitas) sebelum simulasi skenario dijalankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa terstruktur: periksa Flow Units (CMS), Infiltration Model (konsisten), batas rentang Manning n (0,011–0,050 untuk saluran buatan), serta pastikan tidak ada manhole dengan kedalaman maksimum 0 m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jaringan berjumlah 250 saluran diperiksa melalui skrip audit topologi: ditemukan 6 saluran memiliki kemiringan negatif (S<sub>0</sub> &lt; 0) dan 4 saluran memiliki tinggi penampang lebih besar dari kedalaman manhole. Persentase segmen bermasalah adalah (6 + 4) ÷ 250 × 100% = 4,0% (10 segmen wajib diperbaiki sebelum simulasi dilanjutkan). Latihan: hitung persentase segmen bermasalah jika ditemukan 12 anomali dari total 400 saluran.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas audit teknis internal file model dan tidak membahas audit keuangan proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Item pemeriksaan pra-simulasi ini melengkapi daftar kesalahan umum pemodelan yang dibahas pada Subbab B; Sumber: Butler et al. (2018), Ch. 11.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan umum pemodelan SWMM/ICM (double counting, outfall salah, slot/ponding keliru)</h3></summary>

  <p><strong>Brief:</strong> Mengulas kesalahan konseptual yang sering terjadi di praktik konsultan sehingga menghasilkan debit terlalu besar atau genangan semu.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki kesalahan konseptual seperti penghitungan ganda area kedap air, batas outfall FREE yang tidak realistis, serta penyalahgunaan ponding 1D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Double counting luas kawasan ketika inflow eksternal dan subcatchment internal tumpang tindih</li>
    <li>Penggunaan outfall FREE pada muara sungai berpasang surut yang memicu overestimasi kapasitas</li>
    <li>Pemakaian Ponded Area terlalu besar di 1D SWMM yang menyembunyikan masalah banjir permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overestimasi debit akibat double counting ΔQ<sub>err</sub> = Q<sub>salah</sub> − Q<sub>benar</sub> (m³/s) terjadi apabila area seluas A<sub>overlap</sub> dihitung baik pada subcatchment internal maupun pada hidrograf eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas terluar poligon subcatchment terhadap batas DAS hulu yang menghasilkan Direct Inflow; ganti seluruh outfall yang bermuara ke sungai/laut menjadi FIXED/TIDAL/TIMESERIES sesuai elevasi banjir sungai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah saluran induk menerima hidrograf hulu dari DAS eksternal seluas 120 ha (debit puncak 8,40 m³/s). Akibat kesalahan delineasi GIS, 30 ha dari DAS hulu tersebut ikut dimasukkan sebagai subcatchment internal SWMM yang menghasilkan tambahan 2,10 m³/s, sehingga total debit menjadi 10,50 m³/s (galat overestimate 2,10 ÷ 8,40 = +25,0%). Latihan: hitung persentase galat overestimate jika debit benar 12,0 m³/s tetapi akibat tumpang tindih terhitung 14,4 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kesalahan konseptual dalam pemodelan dinamis dan tidak membahas kesalahan penulisan sintaks skrip.</p>

  <h4>Keterkaitan</h4>
  <p>Selain memeriksa kesalahan internal model, kewajaran debit keluaran model dinamis perlu dibandingkan dengan metode statis pada Subbab C; Sumber: Rossman (2015); Butler et al. (2018).</p>

  </details>

  <details>
  <summary><h3>C. Pengecekan kewajaran (sanity check) hasil model dinamis terhadap Metode Rasional &amp; HSPW (Buku 17)</h3></summary>

  <p><strong>Brief:</strong> Membandingkan debit puncak dan volume limpasan hasil simulasi SWMM/ICM terhadap perhitungan tangan Metode Rasional maupun hidrograf satuan (HSPW) dari Buku 17.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kewajaran hasil model dinamis serta menjelaskan penyebab fisik apabila terjadi perbedaan terukur dengan metode statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan debit puncak subcatchment tunggal SWMM terhadap rumus Rasional Q = 0,278·C·I·A</li>
    <li>Penjelasan mengapa debit puncak jaringan dinamis lebih kecil akibat efek tampungan saluran (attenuation)</li>
    <li>Pemeriksaan rasio koefisien limpasan efektif (Total Runoff / Total Rainfall) dalam Status Report</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio atenuasi jaringan R<sub>atten</sub> = Q<sub>dyn,out</sub> / Q<sub>rat,sum</sub> membandingkan debit puncak keluaran simulasi dinamis di outfall terhadap penjumlahan debit puncak metode Rasional tanpa routing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total hujan dan total limpasan per subcatchment di SWMM; pastikan rasio Total Runoff / Total Rainfall sebanding dengan koefisien limpasan C pada Buku 17, dan pastikan R<sub>atten</sub> umumnya berada pada rentang 0,65–0,95 akibat peredaman tampungan pipa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kawasan seluas A = 40 ha dengan C = 0,65 dan intensitas I = 90 mm/jam, Metode Rasional menghasilkan Q<sub>rat</sub> = 0,278 × 0,65 × 90 × 0,40 = 6,505 m³/s. Simulasi EPA SWMM dengan hujan yang sama menghasilkan debit puncak di outfall Q<sub>dyn,out</sub> = 5,46 m³/s karena adanya tampungan dalam jaringan saluran. Rasio atenuasinya R<sub>atten</sub> = 5,46 ÷ 6,505 = 0,839 (83,9%, wajar dan logis). Latihan: hitung Q<sub>rat</sub> dan R<sub>atten</sub> jika A = 25 ha, C = 0,70, I = 80 mm/jam, dan Q<sub>dyn,out</sub> = 3,30 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas cross-check hasil model dinamis terhadap rumus statis dan tidak mengulang penurunan rumus Metode Rasional/HSPW yang telah dibahas di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil sanity check yang konsisten memperkuat kredibilitas model saat ditelaah bersama oleh tim penilai pada Subbab D; Sumber: BSN (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>; Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, Ch. 15.</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan sejawat (peer review) teknis untuk proyek konsultan dan pengadaan PUPR</h3></summary>

  <p><strong>Brief:</strong> Menjelaskan mekanisme review eksternal oleh tenaga ahli independen atau tim teknis balai sebelum dokumen perencanaan disetujui.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan bahan paparan dan menjawab pertanyaan kunci dalam sidang teknis pembahasan model drainase.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan kritis reviewer: sumber data hujan/IDF, datum elevasi, kalibrasi, dan batas hilir</li>
    <li>Demonstrasi uji sensitivitas dan transparansi asumsi saat data lapangan terbatas</li>
    <li>Penyusunan catatan revisi dan pelacakan versi model (model versioning)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penutupan temuan audit model C<sub>rev</sub> = N<sub>temuan_selesai</sub> / N<sub>temuan_total</sub> × 100% menjadi syarat persetujuan teknis laporan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan setiap versi model (misalnya v1.0_Baseline, v1.1_Calibrated, v2.0_Scenario_S3) beserta log perubahan; sertakan bukti Status Report dan tabel perbandingan sebelum-sesudah revisi pada berita acara pembahasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sidang teknis tim balai, diajukan 8 catatan perbaikan model (3 temuan mayor terkait batas pasang surut dan 5 temuan minor terkait label peta). Setelah konsultan memperbaiki seluruh 3 temuan mayor dan 4 temuan minor pada revisi pertama, tingkat penutupan menjadi C<sub>rev</sub> = 7 ÷ 8 × 100% = 87,5% (masih tersisa 1 item minor untuk dilengkapi). Latihan: hitung C<sub>rev</sub> jika 11 dari 12 temuan pembahasan telah diselesaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prosedur teknis peer review model drainase dan tidak membahas aspek hukum kontrak jasa konsultansi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembelajaran dari audit QA/QC menjadi bekal penting dalam mempertahankan kualitas pemodelan pada proyek terintegrasi dan keberlanjutan operasi pada Subbab E; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan model sebagai aset digital kota (living model) pasca-proyek</h3></summary>

  <p><strong>Brief:</strong> Menguraikan tata kelola pembaruan model secara berkala oleh pemerintah daerah seiring pembangunan saluran baru, perubahan tata guna lahan, dan kejadian banjir baru.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pedoman pemeliharaan basis data model drainase agar tidak menjadi dokumen statis yang usang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan berkala jaringan as-built setelah konstruksi saluran atau kolam selesai</li>
    <li>Penambahan data hujan dan genangan kejadian ekstrem terbaru untuk re-kalibrasi</li>
    <li>Integrasi model dinamis dengan sistem peringatan dini banjir perkotaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval pembaruan model T<sub>upd</sub> (tahun) adalah siklus evaluasi berkala terhadap perubahan kumulatif jaringan ΔL% atau perubahan kawasan terbangun ΔImp%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan protokol di dinas terkait agar setiap pembangunan saluran baru atau perizinan kawasan di atas ambang luas tertentu (misalnya &gt; 5 ha) menyerahkan data as-built untuk dimasukkan ke dalam model induk kota.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kota memiliki model induk dengan total panjang jaringan 200 km. Dalam 3 tahun terakhir, dibangun 14 km saluran baru dan rehabilitasi 6 km saluran lama, sehingga proporsi jaringan yang berubah mencapai (14 + 6) ÷ 200 × 100% = 10,0%. Karena melebihi ambang batas pembaruan 5%, model induk wajib diperbarui dan dikalibrasi ulang. Latihan: hitung persentase jaringan berubah jika pada total panjang 150 km terjadi penambahan 6 km dan rehabilitasi 3 km saluran.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tata kelola pembaruan model teknis dan tidak membahas arsitektur server cloud dinas.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh rangkaian teori, kalibrasi, skenario, hingga QA/QC pada Bab 1–17 kini dirangkum dalam studi kasus menyeluruh pada Bab 18; Sumber: Butler et al. (2018), Ch. 20.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Pemodelan EPA SWMM dan InfoWorks ICM untuk Masterplan Drainase Kota Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh alur kerja pemodelan EPA SWMM hingga InfoWorks ICM dalam satu studi kasus terpadu kawasan perkotaan pesisir di Indonesia, dari penyusunan baseline hingga rekomendasi masterplan siap implementasi.</p>

  <details>
  <summary><h3>A. Profil kawasan studi, masalah banjir eksisting, dan integrasi data survei–GIS</h3></summary>

  <p><strong>Brief:</strong> Memperkenalkan skenario kawasan studi perkotaan seluas 450 ha yang menghadapi kombinasi hujan lokal lebat dan pasang surut muara.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kerangka data masukan terpadu dari survei topografi, DEM LiDAR, tutupan lahan, dan data pasang surut untuk studi kasus nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik topografi landai di hilir (+0,8 m hingga +4,5 m MSL) dengan 3 sub-sistem saluran</li>
    <li>Inventarisasi jaringan eksisting (panjang total 18,5 km), gorong-gorong jalan arteri, dan pintu muara</li>
    <li>Penyiapan peta tutupan lahan eksisting (%Imperv rata-rata 62%) dan proyeksi RTRW (76%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawasan studi seluas A<sub>studi</sub> = 450 ha (4,50 km²) dibagi menjadi 42 subcatchment, 165 node, 168 saluran/gorong-gorong 1D, serta domain mesh permukaan 2D seluas 450 ha dengan 140.000 elemen segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun basis data masukan dalam UTM lokal, integrasikan elevasi invert hasil survei sipat datar dengan DTM LiDAR, dan tetapkan kondisi batas pasang surut semidiurnal dengan puncak HHWL = +1,25 m MSL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan total luas 450 ha = 4.500.000 m² dibagi menjadi 140.000 elemen mesh 2D, rata-rata luas elemen di seluruh domain adalah 4.500.000 ÷ 140.000 = 32,14 m² per sel (halus pada jalan 10–15 m² dan lebih lebar di ruang terbuka). Luas lahan kedap air eksisting pada 62% adalah 0,62 × 450 = 279,0 ha, yang meningkat menjadi 0,76 × 450 = 342,0 ha pada skenario RTRW (bertambah 63,0 ha). Latihan: hitung rata-rata luas elemen mesh jika luas studi 360 ha dibagi menjadi 120.000 sel.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan definisi kasus studi terpadu dan tidak mengambil data rahasia proyek komersial tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Data terintegrasi pada subbab ini digunakan untuk menyusun model baseline serta kalibrasi-validasi pada Subbab B; Sumber: Kementerian PUPR (2014); Rossman (2015).</p>

  </details>

  <details>
  <summary><h3>B. Pembangunan model baseline, kalibrasi metrik Moriasi, dan validasi banjir historis</h3></summary>

  <p><strong>Brief:</strong> Mendemonstrasikan hasil pembangunan model 1D EPA SWMM dan 1D-2D InfoWorks ICM beserta pencapaian kalibrasi terhadap dua kejadian hujan historis.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri alur penyesuaian parameter kalibrasi hingga lolos metrik Moriasi dan verifikasi spasial genangan lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangunan awal jaringan 1D di EPA SWMM untuk audit kapasitas dan konversi ke InfoWorks ICM 1D-2D</li>
    <li>Penyesuaian parameter sensitif (%Imperv efektif, lebar W, dan Manning n saluran tua dari 0,015 ke 0,019)</li>
    <li>Pencapaian Continuity Error &lt; 1% dan pencocokan sebaran titik genangan historis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja baseline terkalibrasi diukur pada titik AWLR saluran induk menggunakan NSE, RSR, dan PBIAS, serta diuji pada kejadian validasi independen dengan CSI spasial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan kalibrasi pada kejadian hujan 12 Februari (durasi 3 jam, total hujan 92 mm) hingga memenuhi kriteria Sangat Baik Moriasi; kunci seluruh parameter lalu uji pada kejadian banjir 24 November (total hujan 108 mm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kejadian kalibrasi, debit puncak observasi Q<sub>p,obs</sub> = 18,40 m³/s dan volume 186.000 m³ dicocokkan oleh simulasi terkalibrasi dengan Q<sub>p,sim</sub> = 18,10 m³/s (galat 1,63%), NSE = 0,91, RSR = 0,30, dan PBIAS = +2,4%. Pada uji validasi independen (24 November), diperoleh NSE = 0,83, RSR = 0,41, PBIAS = −4,8%, dan CSI spasial genangan 2D = 0,78 (25 dari 32 indikator titik lapangan cocok akurat). Latihan: hitung persentase galat debit puncak validasi jika Q<sub>p,obs</sub> = 21,50 m³/s dan Q<sub>p,sim</sub> = 20,40 m³/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hasil kalibrasi-validasi studi kasus terpadu dan tidak mengulang teori statistik Moriasi pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Model baseline yang telah tervalidasi digunakan untuk memetakan masalah pada hujan rencana dan merancang alternatif skenario pada Subbab C; Sumber: Moriasi et al. (2007); Autodesk / Innovyze (2023).</p>

  </details>

  <details>
  <summary><h3>C. Simulasi kondisi eksisting kala ulang Q5–Q25 dan evaluasi alternatif skenario intervensi</h3></summary>

  <p><strong>Brief:</strong> Menyajikan analisis genangan kondisi eksisting tanpa proyek (do-nothing) serta pengujian tiga skenario intervensi struktural–non-struktural.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efektivitas tiga skenario alternatif terhadap reduksi luas, volume, dan durasi genangan pada kondisi Q10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baseline Q10 saat hujan bersamaan pasang tinggi: luas genangan 64,0 ha (kedalaman rata-rata 0,48 m)</li>
    <li>Alternatif 1 (Rehabilitasi saluran 4,2 km + perbaikan gorong-gorong bottleneck)</li>
    <li>Alternatif 2 (Kolam detensi 35.000 m³ + stasiun pompa 3,0 m³/s + pintu air) &amp; Alternatif 3 (Kombinasi + LID)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja tiap alternatif dirangkum melalui luas genangan tersisa A<sub>sisa</sub> (ha), persentase reduksi luas R<sub>A</sub> (%), serta kepatuhan terhadap batas genangan PUPR (&lt; 0,30 m dan &lt; 2 jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simulasikan keempat kondisi (Do-Nothing, Alt-1, Alt-2, Alt-3) pada hujan Q10 dan uji ketahanan Alt-3 pada Q25 serta skenario perubahan iklim (+15% intensitas hujan, +0,30 m SLR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi Q10 dengan pasang tinggi, Do-Nothing menghasilkan genangan 64,0 ha dan volume luapan 210.000 m³. Alt-1 menurunkan luas genangan menjadi 41,6 ha (reduksi 35,0%) karena aliran tetap tertahan di muara saat pasang tinggi. Alt-2 menurunkan genangan menjadi 12,8 ha (reduksi 80,0%). Alt-3 (kombinasi kolam + pompa + normalisasi selektif + LID 15% kawasan hulu) menurunkan genangan menjadi 3,2 ha (reduksi 95,0%) dengan kedalaman sisa &lt; 0,20 m dan surut dalam 40 menit. Latihan: hitung persentase reduksi luas genangan Alt-3 jika baseline 50,0 ha turun menjadi 4,0 ha.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi hidraulik alternatif skenario studi kasus dan tidak membahas rincian RAB harga satuan konstruksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berdasarkan hasil komparasi skenario, dampak pengurangan risiko dan prioritas tahapan disusun pada Subbab D; Sumber: Kementerian PUPR (2014), <em>Permen PU No. 12/PRT/M/2014</em>, Lampiran I &amp; II.</p>

  </details>

  <details>
  <summary><h3>D. Analisis pengurangan risiko h × v, efisiensi biaya kasar, dan penahapan masterplan</h3></summary>

  <p><strong>Brief:</strong> Mengevaluasi penurunan indeks bahaya hidrodinamis, pengurangan kerugian tahunan rata-rata (EAD), serta rencana pentahapan 15 tahun.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan keunggulan hidraulik Alternatif 3 menjadi argumen pengurangan risiko ekonomi dan jadwal tahapan masterplan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan zona bahaya tinggi–ekstrem (HR ≥ 1,25) dari 22,5 ha menjadi 0,4 ha pada Q10</li>
    <li>Perhitungan reduksi Expected Annual Damage (EAD) dari Rp18,5 miliar/tahun menjadi Rp2,1 miliar/tahun</li>
    <li>Rencana pentahapan: Tahap 1 (Pompa &amp; Kolam Hilir), Tahap 2 (Saluran Sekunder), Tahap 3 (LID &amp; Hulu)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat pengurangan kerugian tahunan ΔEAD = EAD<sub>eks</sub> − EAD<sub>Alt3</sub> (Rp/tahun) dibandingkan terhadap estimasi investasi konstruksi untuk melihat rasio manfaat tahunan kasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun jadwal tiga tahap pembangunan (masing-masing 5 tahun) dengan menguji simulasi antara agar pada akhir Tahap 1 kawasan pusat niaga dan rumah sakit sudah terlindungi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika EAD eksisting sebesar Rp18,5 miliar/tahun dan Alternatif 3 menurunkannya menjadi Rp2,1 miliar/tahun, maka penghematan kerugian banjir tahunan adalah ΔEAD = 18,5 − 2,1 = Rp16,4 miliar/tahun (turun 88,6%). Dengan estimasi total investasi fisik 3 tahap sebesar Rp120 miliar, rasio pengembalian kerugian tahunan kasar adalah 16,4 ÷ 120 = 13,7% per tahun (payback sederhana ≈ 7,3 tahun). Latihan: hitung ΔEAD dan payback sederhana jika EAD eksisting Rp12,0 miliar/tahun turun menjadi Rp1,5 miliar/tahun dengan investasi Rp84 miliar.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi risiko dan penahapan program pada studi kasus dan tidak menggantikan studi kelayakan ekonomi formal (FS).</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh temuan dari studi kasus ini dirangkum menjadi daftar rekomendasi dan kesimpulan praktis pada Subbab E; Sumber: Penning-Rowsell et al. (2013); Kementerian PUPR (2014).</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi implementasi, kesiapan DED, dan catatan praktik terbaik untuk insinyur Indonesia</h3></summary>

  <p><strong>Brief:</strong> Menyimpulkan poin-poin krusial dalam menjembatani hasil pemodelan komputer menjadi infrastruktur drainase yang berfungsi nyata di lapangan.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membawa kerangka kerja menyeluruh EPA SWMM hingga InfoWorks ICM ke dalam proyek nyata konsultan dan instansi PUPR di Indonesia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentingnya validasi datum topografi, data pasang surut lokal, dan keterlibatan operator pompa</li>
    <li>Transparansi pelaporan ketidakpastian serta pengecekan silang dengan Metode Rasional (Buku 17)</li>
    <li>Kesiapan transisi paket model ke tahap DED serta pemeliharaan living model oleh pemerintah daerah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan implementasi masterplan diukur dari tercapainya target layanan (luas genangan sisa ≤ target) setelah konstruksi dan beroperasinya sistem pemeliharaan berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup proyek pemodelan, pastikan lima pilar terpenuhi: (1) QA/QC topologi &amp; datum 100%, (2) Continuity Error &lt; 2%, (3) Metrik Moriasi kalibrasi-validasi memuaskan, (4) Skenario teruji dengan pasang surut &amp; iklim, serta (5) Paket model terdokumentasi penuh untuk tahap DED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5 pilar kelulusan proyek studi kasus, seluruh metrik terpenuhi: QA/QC 100%, Continuity Error = 0,42% (&lt; 2%), NSE validasi = 0,83 (&gt; 0,50), skenario teruji hingga Q25 + iklim, dan 12 dari 12 berkas serahan lengkap (R<sub>serah</sub> = 100%). Proyek dinyatakan siap memasuki tahap DED. Latihan: identifikasi pilar mana yang belum terpenuhi jika NSE validasi = 0,42 dan Continuity Error = 3,8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merupakan penutup sintetis seluruh Buku 18 dan tidak membahas materi pemodelan sungai besar yang menjadi cakupan Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Buku 18 ini melengkapi seri perencanaan statis pada Buku 17 dan menjadi jembatan menuju pemodelan sungai dan pengendalian banjir terpadu pada Buku 22; Sumber: Rossman (2015, 2017); Autodesk / Innovyze (2023); Kementerian PUPR (2014).</p>

  </details>

</details>
