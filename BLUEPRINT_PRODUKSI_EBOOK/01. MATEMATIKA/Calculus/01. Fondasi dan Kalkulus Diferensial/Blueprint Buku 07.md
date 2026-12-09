<h1>Diferensiasi Implisit dan Fungsi Invers: Notasi, Cabang, dan Turunan Invers</h1>

<p><strong>Catatan:</strong> Batas: buku ini menuntaskan teknik diferensiasi lanjutan satu peubah, yaitu penurunan persamaan yang mengikat dua peubah dan penurunan fungsi invers beserta pemilihan cabangnya. Aturan diferensiasi dasar beserta notasinya menjadi milik Buku 04, analisis bentuk kurva dan kemonotonan menjadi milik Buku 06, hampiran linear serta teorema nilai rata-rata menjadi milik Buku 08, dan turunan parsial beserta pembuktian penuh rumus Fx dan Fy menjadi milik Buku 16 serta Buku 17.</p>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Buku “Diferensiasi Implisit dan Fungsi Invers” menguraikan 21 bab berikut: Bab 1 Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx; Bab 2 Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers; Bab 3 Garis Singgung Tegak dan Uji Garis Vertikal; Bab 4 Turunan Orde Tinggi secara Implisit; Bab 5 Turunan Implisit pada Ekspresi Majemuk dan Campuran; Bab 6 Titik Singular dan Geometri Kurva Implisit; Bab 7 Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru; Bab 8 Cabang Utama Invers Trigonometri dan Pemilihannya; Bab 9 Turunan Fungsi Invers melalui Aturan Rantai; Bab 10 Turunan Invers Trigonometri Dasar; Bab 11 Turunan arccot, arcsec, dan arccsc; Bab 12 Komposisi Berlapis dengan Fungsi Invers; Bab 13 Aplikasi Turunan Invers dalam Persamaan Transenden; Bab 14 Aplikasi Implisit dalam Model Fisika dan Ekonomi; Bab 15 Kekonkavan dan Titik Belok pada Kurva Implisit; Bab 16 Turunan Implisit melalui Turunan Parsial; Bab 17 Identitas Implisit dan Pembuktian Sifat Fungsi Invers; Bab 18 Kesalahan Umum Diferensiasi Implisit dan Turunan Invers; Bab 19 Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot; Bab 20 Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika; Bab 21 Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik. Kedua puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, dan kekontinuan.</p>

<details>
<summary><h2>Bab 1: Diferensiasi Implisit: Dasar Aturan dan Notasi dy/dx</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan cara menurunkan persamaan yang mengikat x dan y tanpa memisalkan y lebih dahulu, beserta notasi turunan hasil implisit. Aturan turunan yang dipakai sudah dibangun pada Buku 04, sehingga bab ini memusatkan perhatian pada penandaan peubah terikat dan pembacaan hasil.</p>

  <details>
  <summary><h3>A. Membedakan peubah bebas dan peubah terikat pada persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai peubah bebas dan peubah terikat pada sebuah persamaan, lalu menjelaskan mengapa penandaan itu menentukan bentuk turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian peubah terikat sebagai peubah yang nilainya ditentukan persamaan</li>
    <li>Penulisan y = y(x) sebagai penanda bahwa y bergantung pada x</li>
    <li>Contoh x² + y² = 25 yang menetapkan y secara tersirat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah bebas adalah peubah yang nilainya dipilih, biasanya x. Peubah terikat adalah peubah yang nilainya ditentukan oleh persamaan, biasanya y. Diferensiasi implisit adalah penurunan kedua ruas persamaan terhadap peubah bebas dengan memperlakukan peubah terikat sebagai fungsi dari peubah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai peubah bebas dan terikat, lalu turunkan kedua ruas terhadap peubah bebas dengan aturan rantai pada setiap suku yang memuat peubah terikat, kemudian kumpulkan suku ber-dy/dx, misalnya x² + y² = 25 memberi 2x + 2y·dy/dx = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x² + y² = 25 diperoleh dy/dx = −x/y, sehingga di titik (3, 4) kemiringannya −3/4 = −0,75. Latihan: tentukan dy/dx dari x² + xy = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini hanya memakai aturan turunan yang sudah ada; penurunan aturan rantai itu sendiri tidak diulang karena sudah dibahas pada Buku 04 Bab 3, dan penurunan rumus umum berbasis turunan parsial ditunda ke Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan aturan rantai Buku 04 Bab 3, lalu menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 diferensiasi implisit dan notasi dy/dx.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan y sebagai tetapan sehingga sukunya hilang, padahal y bergantung pada x dan harus diturunkan dengan aturan rantai.</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan aturan rantai pada suku yang memuat y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan suku berbentuk y^n, sin y, dan e^y terhadap x dengan menyertakan faktor dy/dx pada setiap hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan y^n terhadap x sebesar n y^{n−1} dy/dx</li>
    <li>Hasil turunan sin y sebesar cos y · dy/dx dan e^y sebesar e^y · dy/dx</li>
    <li>Contoh x³ + y³ = 9 yang memberi 3x² + 3y² dy/dx = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor dy/dx adalah penanda bahwa peubah terikat diturunkan terhadap peubah bebas. Setiap turunan fungsi yang memuat y menghasilkan faktor itu sebagai akibat aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan bagian luarnya terhadap y, lalu kalikan hasilnya dengan dy/dx, kemudian kumpulkan semua suku yang memuat faktor itu, misalnya y³ menjadi 3y² dy/dx dan sin y menjadi cos y dy/dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x³ + y³ = 9 memberi dy/dx = −x²/y², sehingga di titik (2, 1) kemiringannya −4. Latihan: tentukan dy/dx dari x² + sin y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada fungsi elementer yang turunannya sudah dikenal; turunan fungsi yang lebih rumit dikerjakan dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bahan Subbab C serta D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 aturan rantai pada diferensiasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan turunan y³ sebagai 3y² tanpa faktor dy/dx, sehingga persamaan hasilnya tidak dapat diselesaikan untuk kemiringan.</p>

  </details>

  <details>
  <summary><h3>C. Notasi dan pembacaan hasil turunan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil turunan implisit dalam notasi dy/dx dan y′, lalu menjelaskan mengapa hasilnya masih memuat kedua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua notasi yang setara: dy/dx dan y′(x)</li>
    <li>Hasil implisit yang memuat x dan y sekaligus, berbeda dari hasil eksplisit</li>
    <li>Contoh dy/dx = −x/y yang memerlukan nilai x dan y untuk menghitung kemiringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dy/dx menandakan turunan y terhadap x, sedangkan y′ menandakan hal yang sama dengan penulisan lebih ringkas. Hasil turunan implisit disebut bentuk campuran karena masih memuat kedua peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan hasilnya dengan satu notasi secara konsisten, lalu sederhanakan bentuk pecahannya, kemudian hitung nilainya dengan memasukkan pasangan (x, y) yang diketahui, misalnya dy/dx = −x/y di (3, 4) bernilai −0,75.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x² + xy = 6 diperoleh dy/dx = −(2x + y)/x, sehingga di titik (2, 2) kemiringannya −3. Latihan: hitung kemiringan x² + y² = 25 di titik (4, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan notasi ini tidak membahas notasi turunan orde tinggi secara rinci; penulisannya dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan pemeriksaan Subbab D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 notasi turunan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti dy/dx dengan y′ lalu mencampur keduanya dalam satu persamaan, sehingga penyelesaian menjadi kacau tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil dengan penurunan eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan implisit dengan menyelesaikan y secara eksplisit pada contoh yang mengizinkannya, lalu membandingkan kedua hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian y secara eksplisit pada persamaan yang dapat diselesaikan</li>
    <li>Perbandingan hasil implisit dan hasil eksplisit pada titik yang sama</li>
    <li>Contoh x² + y² = 25 yang dapat diselesaikan menjadi dua cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan eksplisit adalah cara memastikan hasil implisit dengan menyelesaikan peubah terikat lebih dahulu. Cara ini hanya dapat dipakai bila persamaannya memang dapat diselesaikan, dan hasilnya harus sama pada cabang yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan y sebagai fungsi x, lalu turunkan hasilnya dengan aturan biasa, kemudian bandingkan nilainya di satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi y′ = −x/√(25 − x²) yang sama dengan −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 cabang atas memberi y′ = −x/√(25 − x²); di titik (3, 4) hasilnya −0,75, sama dengan hasil implisit. Latihan: periksa hasil implisit x² + xy = 6 dengan cara eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya berlaku bila peubah terikat dapat dinyatakan eksplisit; pada persamaan seperti x³ + y³ = 9 pemeriksaan dilakukan dengan titik uji, bukan dengan penyelesaian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penyelesaian persamaan Buku 01 Bab 9 dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan hasil implisit dengan bentuk eksplisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil implisit dengan cabang yang salah, sehingga selisih tanda dikira kesalahan hitungan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: persamaan yang tidak dapat diselesaikan secara eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan persamaan yang tidak dapat diselesaikan menjadi y = f(x), lalu menjelaskan mengapa diferensiasi implisit tetap berfungsi pada persamaan semacam itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh x³ + y³ = 6xy yang tidak memberi satu rumus y tunggal</li>
    <li>Contoh sin(xy) = x yang mengikat kedua peubah secara campuran</li>
    <li>Alasan diferensiasi implisit tidak memerlukan bentuk eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan tak terselesaikan adalah persamaan yang tidak dapat diubah menjadi satu rumus y = f(x) yang tunggal. Diferensiasi implisit tidak memerlukan bentuk itu, karena hanya memakai kenyataan bahwa y bergantung pada x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan persamaan tidak dapat diselesaikan dengan mudah, lalu turunkan kedua ruas apa adanya, kemudian selesaikan untuk dy/dx dengan mengumpulkan sukunya, misalnya sin(xy) = x memberi cos(xy)·(y + x y′) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(xy) = x memberi y′ = (1 − y cos(xy))/(x cos(xy)), yang tetap berlaku walaupun y tidak dapat dinyatakan eksplisit. Latihan: tentukan y′ dari x³ + y³ = 6xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keberadaan cabang secara formal; pemilihan cabang melalui titik uji menjadi isi Bab 7, dan bentuk geometri kurvanya pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyiapkan pembahasan cabang pada Bab 2 serta Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 contoh persamaan yang tidak dapat diselesaikan eksplisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan diferensiasi implisit tidak sah karena y tidak dapat dinyatakan eksplisit, padahal justru di situlah kegunaannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyiapkan jalan menuju turunan fungsi invers dengan menetapkan lebih dahulu kapan sebuah fungsi memiliki invers. Pemeriksaan itu bertumpu pada satu sifat, yaitu tidak ada dua nilai masukan yang menghasilkan keluaran sama, dan pada penyesuaian domain yang membuat sifat tersebut terpenuhi.</p>

  <details>
  <summary><h3>A. Syarat fungsi memiliki invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah sebuah fungsi memiliki invers dengan menetapkan bahwa tidak ada dua masukan berbeda yang menghasilkan keluaran sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat satu-satu sebagai syarat perlu dan cukup adanya invers</li>
    <li>Pemeriksaan melalui grafik: setiap garis mendatar memotong paling banyak sekali</li>
    <li>Contoh y = x² yang gagal dan y = x³ yang berhasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi satu-satu adalah fungsi yang memenuhi: bila f(a) = f(b) maka a = b. Hanya fungsi satu-satu yang memiliki invers pada seluruh domainnya, karena invers harus memberi satu jawaban untuk setiap keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil sebarang dua masukan a dan b dengan f(a) = f(b), lalu buktikan a = b, kemudian periksa hasilnya pada grafik dengan uji garis mendatar, misalnya y = x² gagal karena f(−2) = f(2) = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ satu-satu sehingga mempunyai invers, sedangkan g(x) = x² tidak satu-satu pada seluruh garis bilangan. Latihan: periksa apakah h(x) = 2x + 5 satu-satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pengertian fungsi dan komposisi yang sudah dibangun pada Buku 01; di sini yang ditetapkan hanya syarat satu-satu sebagai pintu masuk invers.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengertian fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 syarat fungsi satu-satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi memiliki invers hanya karena grafiknya terlihat naik pada satu bagian, padahal bagian lain mungkin mendatar atau berbalik.</p>

  </details>

  <details>
  <summary><h3>B. Restriksi domain agar fungsi memiliki invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih restriksi domain yang membuat fungsi tidak satu-satu menjadi satu-satu, lalu menuliskan domain dan rentang hasil restriksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Restriksi y = x² pada [0, ∞) atau pada (−∞, 0]</li>
    <li>Restriksi fungsi trigonometri pada satu periode atau setengah periode</li>
    <li>Penulisan domain dan rentang hasil restriksi secara berpasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Restriksi domain adalah pembatasan daerah asal agar fungsi menjadi satu-satu. Setelah dibatasi, fungsi itu memiliki invers pada daerah hasil yang bersesuaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selang tempat fungsi monoton, lalu pilih satu selang sebagai domain baru, kemudian hitung daerah hasilnya, misalnya y = x² pada [0, ∞) mempunyai invers y = √x dengan daerah hasil [0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² pada [0, ∞) memberi invers √x, sedangkan pada (−∞, 0] memberi invers −√x. Latihan: tentukan restriksi domain y = x² − 4x + 3 agar memiliki invers.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemilihan restriksi; pengaruh restriksi pada bentuk grafik sudah dibahas pada Buku 02 dan tidak diulang, sedangkan pemilihan cabang invers trigonometri menjadi isi Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kemonotonan Buku 06 Bab 3 untuk menentukan selang yang layak dibatasi. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 restriksi domain fungsi kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatasi domain pada selang yang masih memuat dua nilai dengan keluaran sama, sehingga fungsi hasil restriksinya tetap tidak satu-satu.</p>

  </details>

  <details>
  <summary><h3>C. Sifat cermin grafik fungsi dan inversnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan grafik fungsi dan inversnya sebagai pencerminan terhadap garis y = x, lalu memakainya untuk memeriksa hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan titik (a, b) pada grafik f dan titik (b, a) pada grafik inversnya</li>
    <li>Pencerminan terhadap garis y = x sebagai akibat pertukaran peran peubah</li>
    <li>Contoh grafik y = x² pada [0, ∞) dan y = √x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat cermin adalah sifat grafik invers yang diperoleh dengan menukar koordinat setiap titik. Pencerminannya terhadap garis y = x karena peran masukan dan keluaran bertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil beberapa titik pada grafik asal, lalu tukar koordinatnya, kemudian gambar titik-titik hasilnya, misalnya (2, 4) pada y = x² berpadanan dengan (4, 2) pada y = √x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik y = √x adalah cermin y = x² pada [0, ∞) terhadap garis y = x, dan keduanya berpotongan di titik (0, 0) serta (1, 1). Latihan: gambar grafik invers y = x³ beserta cerminnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang transformasi grafik yang sudah dibahas pada Buku 02; sifat cermin di sini dipakai sebagai alat pemeriksaan hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pencerminan Buku 02 Bab 8 dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 grafik fungsi invers sebagai cerminan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencerminkan grafik terhadap sumbu x atau sumbu y, sehingga gambar inversnya menjadi salah walaupun titiknya benar.</p>

  </details>

  <details>
  <summary><h3>D. Domain dan daerah hasil invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan domain dan daerah hasil fungsi invers dengan menukar keduanya dari fungsi asal, lalu memeriksa batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran domain dan daerah hasil antara f dan f⁻¹</li>
    <li>Pemeriksaan batas yang muncul, misalnya akar yang menuntut masukan tak negatif</li>
    <li>Contoh f(x) = √(x − 3) dengan domain [3, ∞) dan daerah hasil [0, ∞)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain invers adalah daerah hasil fungsi asal, dan daerah hasil invers adalah domain fungsi asal. Karena itu batas yang tadinya membatasi keluaran berubah menjadi batas masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan domain dan daerah hasil f, lalu tukar keduanya untuk f⁻¹, kemudian periksa apakah rumus inversnya memang hanya terdefinisi pada daerah hasil itu, misalnya f(x) = √(x − 3) berdomain [3, ∞) dan berdaerah hasil [0, ∞) sehingga f⁻¹(x) = x² + 3 berdomain [0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = √(x − 3) mempunyai invers x² + 3 yang hanya sah untuk x ≥ 0, bukan untuk seluruh garis bilangan. Latihan: tentukan domain dan daerah hasil invers f(x) = 1/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi f⁻¹ yang sering tertukar dengan 1/f secara panjang; pembedaan itu sudah dibahas pada Buku 01 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penetapan domain Buku 01 Bab 12 dan menjadi bahan pemeriksaan Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 domain dan daerah hasil invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan invers f(x) = √(x − 3) sebagai x² + 3 tanpa batas, sehingga grafiknya memuat cabang yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang tidak memiliki invers pada domain manapun yang wajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang tetap tidak satu-satu walaupun domainnya dibatasi secara wajar, lalu menjelaskan akibatnya pada pemilihan cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi periodik yang selalu berulang pada setiap selang cukup lebar</li>
    <li>Contoh fungsi dengan dua puncak berdekatan yang sulit dipisahkan</li>
    <li>Kesimpulan bahwa inversnya hanya dapat didefinisikan per cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tanpa invers wajar adalah fungsi yang tetap tidak satu-satunya walaupun domainnya dibatasi pada selang yang masuk akal. Pada fungsi semacam itu invers hanya didefinisikan per cabang, dengan menyebut cabangnya secara tegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah ada selang tempat fungsi monoton, lalu bila tidak ada tetapkan bahwa inversnya hanya berlaku per cabang, kemudian sebut cabangnya pada setiap pemakaian, misalnya sin x hanya terbalikkan pada selang selebar setengah periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x tidak mempunyai invers pada seluruh garis bilangan dan hanya dapat dibalik pada selang seperti [−π/2, π/2]; fungsi dengan dua puncak berdekatan hanya terbalikkan pada salah satu lengkungnya. Latihan: tentukan dua cabang yang mungkin untuk invers cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan keberadaan cabang; pemilihan cabang utama untuk fungsi invers trigonometri dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyiapkan Bab 8 serta Bab 9. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 fungsi periodik dan pembatasan cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi periodik memiliki invers pada satu periode penuh, padahal di dalamnya masih ada dua nilai dengan keluaran sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Garis Singgung Tegak dan Uji Garis Vertikal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani dua keadaan yang mudah tertukar: garis singgung tegak pada kurva implisit dan kegagalan uji garis vertikal. Keduanya membuat rumus dy/dx tidak dapat dipakai, tetapi sebabnya berbeda, sehingga cara memeriksanya pun berbeda.</p>

  <details>
  <summary><h3>A. Garis singgung tegak dari penyebut nol pada dy/dx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali garis singgung tegak dari bentuk hasil turunan implisit, lalu membedakannya dari titik yang tidak terturunkan sama sekali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut dy/dx yang nol sebagai penanda garis singgung tegak</li>
    <li>Contoh x² + y² = 25 di titik (0, ±5) yang bergaris singgung tegak</li>
    <li>Pembedaan garis singgung tegak dari titik singular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung tegak adalah garis singgung yang sejajar sumbu y, sehingga kemiringannya tidak berhingga. Pada kurva implisit keadaan itu muncul ketika penyebut hasil dy/dx bernilai nol sementara pembilangnya tidak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dy/dx, lalu periksa titik tempat penyebutnya nol, kemudian periksa apakah pembilangnya juga nol di titik itu, misalnya x² + y² = 25 memberi dy/dx = −x/y yang penyebutnya nol di y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 titik (0, 5) dan (0, −5) bergaris singgung tegak x = 0, sedangkan di (3, 4) garis singgungnya miring dengan kemiringan −0,75. Latihan: tentukan titik bergaris singgung tegak pada x² + 4y² = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menetapkan garis singgung tegak pada titik reguler; keadaan yang lebih rumit, yaitu pembilang dan penyebut sama-sama nol, dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil dy/dx Bab 1 Subbab A dan menjadi bahan Subbab B serta C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 garis singgung tegak pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut garis singgung tegak sebagai kemiringan nol, sehingga gambar garisnya menjadi mendatar.</p>

  </details>

  <details>
  <summary><h3>B. Uji garis vertikal dan maknanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji garis vertikal untuk memutuskan apakah sebuah kurva merupakan grafik fungsi, lalu menjelaskan akibatnya pada pemakaian dy/dx.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan uji garis vertikal: setiap garis tegak memotong kurva paling banyak sekali</li>
    <li>Contoh lingkaran yang gagal uji garis vertikal sehingga bukan grafik fungsi</li>
    <li>Akibatnya: kurva semacam itu hanya dapat ditangani per cabang atau secara implisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji garis vertikal adalah pemeriksaan apakah setiap garis tegak memotong kurva paling banyak sekali. Kurva yang gagal uji itu bukan grafik fungsi, sehingga tidak dapat ditulis sebagai y = f(x) tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa garis tegak pada kurva, lalu hitung jumlah perpotongannya, kemudian simpulkan apakah kurva itu grafik fungsi, misalnya lingkaran x² + y² = 25 dipotong dua kali oleh garis tegak di antara −5 dan 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran x² + y² = 25 gagal uji garis vertikal, sedangkan parabola y = x² lolos. Latihan: periksa apakah kurva y² = x + 1 merupakan grafik fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pengertian fungsi yang sudah dibahas pada Buku 01 Bab 15; uji garis vertikal dipakai di sini sebagai pemeriksaan sebelum menetapkan cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengertian fungsi Buku 01 Bab 15 dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 uji garis vertikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kurva bukan fungsi hanya karena bentuknya melingkar, padahal yang menentukan adalah jumlah perpotongan dengan garis tegak.</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan uji garis vertikal dan penanganan per cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kurva yang gagal uji garis vertikal menjadi cabang-cabang fungsi, lalu menetapkan dy/dx yang berlaku pada setiap cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan lingkaran menjadi cabang atas dan cabang bawah</li>
    <li>Penetapan dy/dx per cabang beserta tanda kemiringannya</li>
    <li>Contoh x² + y² = 25 pada cabang atas dan bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang fungsi adalah potongan kurva yang lolos uji garis vertikal. Setiap cabang dapat ditulis sebagai fungsi, sehingga turunannya dapat dihitung dengan dy/dx pada cabang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah kurva pada titik bergaris singgung tegak, lalu tulis setiap cabang sebagai fungsi, kemudian hitung turunannya, misalnya lingkaran terpecah menjadi y = √(25 − x²) dan y = −√(25 − x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 cabang atas memberi dy/dx = −x/√(25 − x²) dan cabang bawah memberi dy/dx = x/√(25 − x²), sehingga di x = 3 kemiringannya berlawanan tanda. Latihan: pecah y² = x + 1 menjadi cabang-cabangnya beserta turunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada kurva dengan dua cabang; kurva dengan lebih banyak cabang ditangani dengan pola yang sama dan pemeriksaan cabangnya menjadi isi Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Subbab A dan B dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penanganan kurva implisit per cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dy/dx tanpa menyebut cabang, sehingga tanda kemiringan tidak dapat ditentukan pada titik tertentu.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan garis singgung pada titik bergaris singgung tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan garis singgung tegak maupun miring pada kurva implisit, lalu memeriksanya melalui titik singgungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan x = a untuk garis singgung tegak di titik (a, b)</li>
    <li>Penulisan y − b = m(x − a) untuk garis singgung miring</li>
    <li>Contoh garis singgung lingkaran di (3, 4) dan di (0, 5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan garis singgung adalah persamaan garis yang menyentuh kurva di satu titik dan sejajar arah kurva di titik itu. Pada titik bergaris singgung tegak bentuknya x = a, sedangkan pada titik biasa bentuknya memakai kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kemiringan di titik singgung, lalu pilih bentuk persamaan sesuai kemiringannya, kemudian periksa bahwa titik singgungnya memenuhi persamaan itu, misalnya di (3, 4) pada lingkaran diperoleh y − 4 = −0,75(x − 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 garis singgung di (3, 4) adalah y = −0,75x + 6,25, sedangkan di (0, 5) adalah x = 0. Latihan: tentukan persamaan garis singgung x² + 4y² = 16 di titik (0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai bentuk persamaan garis yang sudah dibahas pada Buku 01 Bab 19 dan tidak mengulang penurunannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A untuk menentukan titik yang bergaris singgung tegak. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 persamaan garis singgung kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk y = mx + c untuk garis tegak, sehingga garisnya tidak dapat dituliskan sama sekali.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik dengan pembilang dan penyebut sama-sama nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik tempat dy/dx berbentuk 0/0, lalu menjelaskan bahwa kemiringan di titik itu belum dapat ditetapkan tanpa pemeriksaan tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kurva dengan titik 0/0 pada rumus turunannya</li>
    <li>Dua kemungkinan bentuk di titik itu: simpul atau titik teratur dengan arah khusus</li>
    <li>Perlunya pemeriksaan lanjutan melalui limit atau bentuk kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 0/0 pada dy/dx menandakan bahwa rumus turunan tidak memberi jawaban di titik itu. Keadaannya disebut titik singular, dan penetapan arah kurva di sana memerlukan pemeriksaan lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tempat pembilang dan penyebut keduanya nol, lalu periksa apakah titik itu terletak pada kurva, kemudian tetapkan perlunya pemeriksaan lanjutan, misalnya kurva y² = x³ mempunyai dy/dx = 3x²/(2y) yang berbentuk 0/0 di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y² = x³ titik asal memberi 0/0 dan kurvanya membentuk puncak tajam, sedangkan pada x² + y² = 25 tidak ada titik 0/0. Latihan: periksa apakah titik asal pada y² = x⁴ merupakan titik singular.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan itu; penggolongan bentuk simpul dan puncak tajam menjadi isi Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi pintu masuk Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 titik dengan turunan implisit berbentuk 0/0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemiringan di titik 0/0 sama dengan nol karena pembilangnya nol, padahal hasil bagi 0/0 tidak menentukan apa pun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Turunan Orde Tinggi secara Implisit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung turunan kedua dan seterusnya dari persamaan implisit dengan tetap mengganti turunan orde sebelumnya yang sudah diketahui. Pekerjaannya menuntut disiplin notasi, karena setiap penurunan menambah satu lapis turunan yang harus ditulis dan diganti dengan benar.</p>

  <details>
  <summary><h3>A. Notasi turunan kedua dan ketiga pada persamaan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan turunan kedua dan ketiga hasil implisit dalam notasi yang konsisten, lalu menjelaskan arti setiap lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua notasi turunan kedua: d²y/dx² dan y″</li>
    <li>Penulisan turunan ketiga dan seterusnya beserta batas pemakaiannya</li>
    <li>Contoh penulisan d²y/dx² dari x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua adalah turunan dari turunan pertama, ditulis d²y/dx² atau y″. Turunan ketiga ditulis d³y/dx³ atau y‴, dan seterusnya, walaupun dalam prakteknya jarang melewati orde ketiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hasil turunan pertama dengan rapi, lalu turunkan hasil itu terhadap x sambil memperlakukan y sebagai fungsi, kemudian sederhanakan dan ganti dy/dx dengan hasil sebelumnya, misalnya x² + y² = 25 memberi y′ = −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x² + y² = 25 diperoleh y″ = −(y − x y′)/y², yang setelah penggantian y′ = −x/y menjadi −(x² + y²)/y³ = −25/y³. Latihan: tuliskan y″ dari x² + xy = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai orde ketiga; penurunan orde tinggi untuk keperluan deret tidak termasuk cakupan buku ini dan dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai notasi turunan Bab 1 Subbab C dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 notasi turunan orde tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan d²y/dx² sebagai (dy/dx)², sehingga arti lambangnya berubah sama sekali.</p>

  </details>

  <details>
  <summary><h3>B. Mengganti turunan pertama yang sudah diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan dy/dx dari hasil turunan kedua dengan menggantinya memakai hasil turunan pertama, lalu menyederhanakan bentuk akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian dy/dx pada hasil turunan kedua sebagai langkah wajib</li>
    <li>Penyederhanaan bentuk akhir agar hanya memuat x dan y</li>
    <li>Contoh penggantian pada x² + y² = 25 yang memberi y″ = −25/y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian adalah langkah memasukkan hasil turunan pertama ke dalam hasil turunan kedua. Tanpa langkah ini, jawaban masih memuat dy/dx dan belum dinyatakan dalam peubah aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasil pertama untuk memperoleh bentuk yang masih memuat y′, lalu ganti setiap y′ dengan hasil turunan pertama, kemudian sederhanakan, misalnya y″ = −(y − x(−x/y))/y² menjadi −25/y³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 hasil akhirnya y″ = −25/y³, sehingga di titik (3, 4) nilainya −25/64 ≈ −0,391. Latihan: tentukan y″ dari x² + y² = 16 di titik (2, 2√3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada penggantian satu kali; bila hasilnya masih memuat y′, penggantian diulang sampai bersih dan tidak ditambah aturan baru.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 penurunan kedua secara implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dy/dx di dalam jawaban akhir, sehingga hasilnya tidak dapat dihitung pada titik tertentu.</p>

  </details>

  <details>
  <summary><h3>C. Turunan kedua tanpa menyelesaikan dy/dx terlebih dahulu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan dua kali secara langsung, lalu menyelesaikan dy/dx dan d²y/dx² dari sistem yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan langsung persamaan asal dua kali berturut-turut</li>
    <li>Penyelesaian dua persamaan: satu untuk dy/dx dan satu untuk d²y/dx²</li>
    <li>Contoh x³ + y³ = 9 yang diturunkan dua kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan langsung adalah cara menurunkan persamaan asal dua kali tanpa memisahkan dy/dx lebih dahulu. Cara ini menghasilkan dua persamaan yang diselesaikan bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan persamaan asal sekali dan tulis hasilnya, lalu turunkan sekali lagi, kemudian selesaikan d²y/dx² setelah dy/dx diketahui, misalnya x³ + y³ = 9 memberi 3x² + 3y²y′ = 0 dan 6x + 6y(y′)² + 3y²y″ = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x³ + y³ = 9 diperoleh y′ = −x²/y² dan y″ = −2x/y² + 2x⁴/y⁵, sehingga di titik (2, 1) nilainya −4. Latihan: tentukan y″ dari x³ + y³ = 16 di titik (2, 2) dengan cara langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan efisiensi kedua cara secara panjang; keduanya sah, dan pilihan caranya diserahkan pada pembaca sesuai bentuk persamaannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi jalan alternatif terhadap Subbab B dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penurunan berulang persamaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan persamaan dua kali tetapi lupa menurunkan faktor y′ pada suku hasil kali, sehingga suku y″ hilang dari persamaan.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil turunan kedua melalui bentuk eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan kedua implisit dengan menurunkannya dari bentuk eksplisit pada persamaan yang mengizinkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan kedua bentuk eksplisit y = √(25 − x²)</li>
    <li>Perbandingan hasil dengan bentuk implisit −25/y³</li>
    <li>Contoh pemeriksaan pada titik (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan eksplisit orde kedua adalah cara memastikan hasil implisit orde kedua dengan menurunkan dua kali bentuk eksplisitnya. Hasilnya harus sama dengan bentuk implisit pada cabang yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan y secara eksplisit, lalu turunkan dua kali, kemudian bandingkan nilainya di satu titik dengan hasil implisit, misalnya y = √(25 − x²) memberi y″ = −25/(25 − x²)^{3/2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di titik (3, 4) bentuk implisit memberi −25/64 ≈ −0,391 dan bentuk eksplisit memberi −25/64 pula. Latihan: periksa hasil turunan kedua x² + y² = 16 di titik (2, 2√3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya untuk persamaan yang dapat diselesaikan; pada persamaan lain pemeriksaan dilakukan dengan titik uji pada grafik, seperti pada Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemeriksaan Bab 1 Subbab D dan menjadi bekal verifikasi Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 pemeriksaan turunan kedua implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan bentuk eksplisit satu kali saja, sehingga hasil yang dibandingkan bukan turunan kedua.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan kedua yang tidak terdefinisi di titik tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik tempat turunan kedua implisit tidak terdefinisi, lalu menjelaskan hubungannya dengan garis singgung tegak dan titik singular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut hasil turunan kedua yang nol di titik tertentu</li>
    <li>Contoh x² + y² = 25 di titik (0, ±5) yang turunan keduanya tidak terdefinisi</li>
    <li>Pembedaan keadaan tak terdefinisi karena garis singgung tegak dan karena titik singular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua tidak terdefinisi di titik tempat bentuk hasilnya memuat pembagian oleh nol. Pada kurva implisit keadaan itu biasanya berimpit dengan garis singgung tegak atau dengan titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa penyebut hasil turunan kedua, lalu cari titik pada kurva yang membuat penyebut itu nol, kemudian simpulkan sifat titik itu berdasarkan Bab 3, misalnya −25/y³ tidak terdefinisi di y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 turunan keduanya tidak terdefinisi di (0, 5) dan (0, −5) karena di sana garis singgungnya tegak, bukan karena titik singular. Latihan: periksa titik mana pada y² = x³ yang membuat turunan keduanya tidak terdefinisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan hubungan itu; penggolongan bentuk titik singular menjadi isi Bab 6, dan kecekungan kurva implisit dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung Bab 3 Subbab E dengan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 keterbatasan turunan orde tinggi pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kurva tidak mempunyai turunan kedua di mana pun karena penyebutnya nol di satu titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Turunan Implisit pada Ekspresi Majemuk dan Campuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan aturan rantai, hasil kali, dan hasil bagi pada ekspresi yang mengikat dua peubah tanpa bentuk eksplisit. Yang diuji bukan aturan barunya, melainkan ketepatan memilih aturan pada setiap suku dan kerapian mengumpulkan suku yang memuat dy/dx.</p>

  <details>
  <summary><h3>A. Suku hasil kali yang memuat kedua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan suku berbentuk xy, x²y, dan xy³ dengan aturan hasil kali, lalu mengumpulkan sukunya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan xy sebesar y + x y′</li>
    <li>Hasil turunan x²y sebesar 2xy + x² y′</li>
    <li>Contoh x² + xy = 6 yang memberi y′ = −(2x + y)/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku hasil kali adalah suku yang memuat kedua peubah dalam bentuk perkalian. Turunannya memakai aturan hasil kali, dan salah satu bagiannya menyumbang faktor dy/dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan faktor pertama sambil menahan faktor kedua, lalu turunkan faktor kedua dengan menyertakan dy/dx, kemudian jumlahkan hasilnya, misalnya xy menjadi y + x y′.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x² + xy = 6 diperoleh 2x + y + x y′ = 0 sehingga y′ = −(2x + y)/x, dan di titik (2, 2) nilainya −3. Latihan: tentukan y′ dari x³y + x = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pembuktian aturan hasil kali yang sudah dibahas pada Buku 04 Bab 5; yang dilatih di sini penerapannya pada suku campuran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali Buku 04 Bab 5 dan menjadi dasar Subbab B sampai D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 suku hasil kali pada diferensiasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan xy sebagai y saja, sehingga suku x y′ hilang dan persamaan tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>B. Suku hasil bagi dan pangkat negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan suku berbentuk y/x atau x/y dengan aturan hasil bagi, lalu menuliskan hasilnya dalam satu pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan y/x sebesar (x y′ − y)/x²</li>
    <li>Penulisan ulang sebagai pangkat negatif untuk memeriksa hasil</li>
    <li>Contoh x² + y/x = 3 yang memberi y′ setelah penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku hasil bagi adalah suku berbentuk pembagian dua ekspresi yang memuat peubah. Turunannya memakai aturan hasil bagi, dan hasilnya paling rapi bila ditulis sebagai satu pecahan dengan penyebut dikuadratkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pembilang dan penyebut, lalu terapkan aturan hasil bagi dengan menyertakan dy/dx pada turunan pembilang, kemudian sederhanakan menjadi satu pecahan, misalnya y/x menjadi (x y′ − y)/x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x² + y/x = 3 diperoleh 2x + (x y′ − y)/x² = 0 sehingga y′ = (y − 2x³)/x. Latihan: tentukan y′ dari x/y + y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang aturan hasil bagi Buku 04 Bab 5; penulisan ulang sebagai pangkat negatif dipakai hanya sebagai pemeriksaan, bukan sebagai cara utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dengan aturan yang berbeda pada suku campuran. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 suku hasil bagi pada persamaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan pembilang dan penyebut secara terpisah lalu membaginya, sehingga hasilnya kehilangan suku silang.</p>

  </details>

  <details>
  <summary><h3>C. Suku campuran dengan fungsi transenden</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan suku seperti sin(xy), e^{xy}, dan ln(y/x) dengan menggabungkan aturan rantai, hasil kali, dan hasil bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan sin(xy) sebesar cos(xy)·(y + x y′)</li>
    <li>Hasil turunan e^{xy} dan ln(y/x) beserta faktor dalamnya</li>
    <li>Contoh e^{xy} = x + y yang diturunkan sekali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku transenden campuran adalah suku yang menggabungkan fungsi transenden dengan perkalian atau pembagian kedua peubah. Penurunannya menuntut aturan rantai pada lapisan luar dan aturan hasil kali atau bagi pada lapisan dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan fungsi luarnya, lalu turunkan isi yang memuat kedua peubah dengan aturan yang sesuai, kemudian kumpulkan suku ber-dy/dx, misalnya sin(xy) menjadi cos(xy)·(y + x y′).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari e^{xy} = x + y diperoleh e^{xy}(y + x y′) = 1 + y′ sehingga y′ = (1 − y e^{xy})/(x e^{xy} − 1). Latihan: tentukan y′ dari ln(xy) = x + 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada fungsi transenden yang turunannya sudah dikenal; penggabungan tiga lapis dikerjakan dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 suku transenden pada diferensiasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan sin(xy) sebagai cos(xy) saja, sehingga faktor dalam (y + x y′) hilang seluruhnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun ulang persamaan untuk mengumpulkan dy/dx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang persamaan hasil penurunan agar semua suku ber-dy/dx berada di satu ruas, lalu menyelesaikan bentuk akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindahan suku ber-dy/dx ke satu ruas sebagai langkah baku</li>
    <li>Pengeluaran faktor dy/dx dari beberapa suku sekaligus</li>
    <li>Contoh penyelesaian pada persamaan yang memuat tiga suku campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengumpulan suku adalah langkah memindahkan semua suku yang memuat dy/dx ke satu ruas dan suku lain ke ruas lainnya. Setelah terkumpul, faktor dy/dx dapat dikeluarkan dan dibagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai semua suku yang memuat dy/dx, lalu pindahkan ke satu ruas, kemudian keluarkan faktornya dan bagi, misalnya 2x + y + x y′ = 0 menjadi x y′ = −2x − y sehingga y′ = −(2x + y)/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x²y + y³ = 8 diperoleh 2xy + x² y′ + 3y² y′ = 0 sehingga y′ = −2xy/(x² + 3y²). Latihan: tentukan y′ dari x y² + sin y = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah aturan baru; langkah ini murni penyusunan ulang aljabar yang sudah dibahas pada Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Subbab A sampai C dan menyiapkan latihan campuran pada Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 penyelesaian dy/dx pada persamaan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas sebelum mengeluarkan faktor dy/dx, sehingga sebagian suku ber-dy/dx ikut terbuang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: suku yang membuat dy/dx tidak dapat diselesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika penyelesaian dy/dx mustahil, lalu menjelaskan arti geometrinya pada kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan ketika koefisien dy/dx menjadi nol setelah pengumpulan</li>
    <li>Hubungan keadaan itu dengan garis singgung tegak</li>
    <li>Contoh x² + y² = 25 di titik (0, 5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>dy/dx tidak dapat diselesaikan bila koefisiennya nol setelah pengumpulan. Secara geometri keadaan itu berarti garis singgung kurva tegak, sehingga kemiringannya memang tidak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan suku ber-dy/dx, lalu periksa koefisiennya, kemudian bila koefisien itu nol tetapkan garis singgung tegak, misalnya pada x² + y² = 25 koefisien 2y menjadi nol di y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di titik (0, 5) koefisien 2y = 10 bukan nol, tetapi pembilang dan penyebut menjadi nol setelah dibagi, sehingga bentuknya 0/0 dan memerlukan pemeriksaan Bab 6. Latihan: periksa titik mana pada x² − y² = 4 yang koefisien dy/dx-nya nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan itu; penggolongan bentuk kurva di titik singular menjadi isi Bab 6, dan penanganan titiknya pada Bab 3 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyiapkan Bab 6. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 keadaan ketika dy/dx tidak dapat diselesaikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dy/dx tidak ada di mana pun karena satu titik gagal diselesaikan, padahal hanya titik itu yang bermasalah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Titik Singular dan Geometri Kurva Implisit</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenali titik pada kurva implisit yang turunannya tidak ada atau tidak tunggal, beserta bentuk geometrinya seperti simpul dan puncak tajam. Pekerjaannya bertumpu pada satu pemeriksaan, yaitu apakah pembilang dan penyebut hasil turunan sama-sama nol, lalu dilanjutkan dengan membaca bentuk kurva di sekitarnya.</p>

  <details>
  <summary><h3>A. Mengenali titik singular melalui bentuk 0/0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik singular pada kurva implisit dengan memeriksa titik tempat pembilang dan penyebut hasil turunan sama-sama nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat titik singular: terletak pada kurva sekaligus membuat penyebut turunan nol</li>
    <li>Contoh y² = x³ di titik asal</li>
    <li>Pembedaan titik singular dari titik bergaris singgung tegak biasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik singular adalah titik pada kurva yang membuat hasil turunan implisit berbentuk 0/0. Titik itu harus memenuhi persamaan kurva, tetapi arah kurvanya belum dapat ditetapkan dari rumus turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil turunan implisit, lalu cari titik yang membuat penyebutnya nol, kemudian periksa apakah titik itu terletak pada kurva, misalnya y² = x³ memberi y′ = 3x²/(2y) yang berbentuk 0/0 di (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva y² = x³ mempunyai titik singular di (0, 0), sedangkan lingkaran x² + y² = 25 tidak mempunyai titik singular walaupun ada titik bergaris singgung tegak. Latihan: cari titik singular pada y² = x²(x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menetapkan keberadaan titik singular; penggolongan bentuknya dikerjakan pada Subbab B sampai D, dan pemeriksaan lanjut dengan turunan parsial ditunda ke Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab E dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 titik singular kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap titik dengan penyebut nol sebagai titik singular, padahal pada lingkaran titik itu hanya bergaris singgung tegak dan arahnya tetap jelas.</p>

  </details>

  <details>
  <summary><h3>B. Puncak tajam dan bentuknya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali puncak tajam pada kurva implisit dengan membandingkan arah cabang di kedua sisi titik singular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri puncak tajam: kedua cabang datang dari arah yang sama lalu berbalik</li>
    <li>Contoh y² = x³ yang berpuncak tajam di titik asal menghadap ke kanan</li>
    <li>Pemeriksaan melalui penyelesaian y sebagai akar x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak tajam adalah titik singular tempat kurva membentuk satu ujung runcing, karena kedua cabangnya datang dari arah yang sama lalu berbalik. Bahasanya berasal dari bentuk yang menyerupai paruh burung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan y sebagai akar, lalu periksa tanda kedua cabangnya di satu sisi titik, kemudian simpulkan bentuknya, misalnya y = ±x^{3/2} untuk x ≥ 0 memberi dua cabang yang bertemu di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y² = x³ hanya terdefinisi untuk x ≥ 0 dan kedua cabangnya bertemu tegak lurus sumbu x di (0, 0), membentuk puncak tajam. Latihan: tentukan bentuk titik asal pada y² = x⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai penyelesaian akar sebagai alat pemeriksaan, bukan sebagai cara umum; kurva yang tidak dapat diselesaikan diperiksa dengan uji titik seperti pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan pembanding Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 bentuk puncak tajam kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut puncak tajam sebagai titik belok, padahal titik belok menuntut kurva yang melewati titik itu, bukan berbalik di sana.</p>

  </details>

  <details>
  <summary><h3>C. Simpul dan perpotongan diri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali simpul pada kurva implisit, yaitu titik tempat kurva melewati dirinya sendiri dengan dua arah berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri simpul: dua cabang datang dan pergi dengan arah berbeda</li>
    <li>Contoh y² = x²(x + 1) yang bersimpul di titik asal</li>
    <li>Pembedaan simpul dari puncak tajam melalui jumlah arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul adalah titik singular tempat kurva melewati dirinya sendiri, sehingga di titik itu terdapat dua arah datang yang berbeda. Berbeda dari puncak tajam, kurva di simpul melanjutkan perjalanannya melewati titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan persamaan dalam bentuk y = ±√(…) untuk melihat dua cabang, lalu periksa kemiringan kedua cabang di titik singular, kemudian simpulkan bentuknya, misalnya y² = x²(x + 1) memberi y = ±x√(x + 1) dengan kemiringan ±1 di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y² = x²(x + 1) bersimpul di (0, 0) dengan dua garis singgung y = x dan y = −x, sedangkan y² = x³ berpuncak tajam dengan satu arah saja. Latihan: periksa apakah y² = x²(1 − x) bersimpul di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penghitungan kemiringan cabang melalui deret; cara yang dipakai hanya penyelesaian akar dan uji titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sebagai pembanding dan menyiapkan penggolongan pada Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 simpul pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva bersimpul sebagai dua kurva terpisah, sehingga titik potongnya tidak diakui sebagai bagian dari satu kurva.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan bentuk melalui uji titik di sekitar singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bentuk kurva di sekitar titik singular dengan menguji titik pada beberapa arah, tanpa memerlukan penyelesaian akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan arah uji: mendatar, tegak, dan dua arah miring</li>
    <li>Pembacaan hasil uji sebagai peta keberadaan kurva di sekitar titik</li>
    <li>Contoh uji titik pada x² − y² = 0 dan pada x² + y² = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji titik di sekitar singularitas adalah pemeriksaan keberadaan kurva pada arah tertentu dengan memasukkan nilai x atau y yang sangat dekat ke titik singular. Hasilnya memberi peta kasar bentuk kurva tanpa menyelesaikan persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih beberapa arah dari titik singular, lalu uji apakah persamaan mempunyai jawaban nyata pada arah itu, kemudian susun petanya, misalnya x² − y² = 0 memberi dua garis lurus sedangkan x² + y² = 0 hanya memberi satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 0 hanya titik (0, 0) yang memenuhi, sehingga kurvanya berupa titik tunggal, sedangkan pada x² − y² = 0 kurvanya dua garis yang berpotongan. Latihan: uji bentuk x² + 4y² = 0 di sekitar titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai uji titik sederhana; pembacaan bentuk melalui suku berderajat terendah tidak dituntut, dan pemeriksaan dengan turunan parsial menjadi isi Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji titik Buku 02 Bab 3 dan menjadi alat Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 pemeriksaan bentuk di sekitar titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bentuk kurva dari satu arah uji saja, sehingga kurva yang hanya hidup di arah lain dikira tidak ada.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kurva yang hanya berupa satu titik atau satu garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan persamaan implisit yang kurvanya bukan lengkung sama sekali, lalu menjelaskan mengapa pemeriksaan turunan tidak bermakna pada kurva semacam itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh x² + y² = 0 yang kurvanya satu titik</li>
    <li>Contoh x² − y² = 0 yang kurvanya dua garis berpotongan</li>
    <li>Akibatnya pada pemakaian dy/dx: tidak ada lengkung yang dapat disinggung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva merosot adalah persamaan implisit yang himpunan penyelesaiannya bukan lengkung, melainkan titik tunggal, garis, atau gabungan beberapa garis. Pada kurva semacam itu pemeriksaan kemiringan tidak berlaku umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah persamaan dapat difaktorkan, lalu tentukan himpunan penyelesaiannya, kemudian simpulkan bentuknya, misalnya x² − y² = (x − y)(x + y) = 0 memberi dua garis y = x dan y = −x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 0 hanya dipenuhi (0, 0) sehingga kurvanya satu titik, dan x² − y² = 0 memberi dua garis lurus, bukan lengkung. Latihan: tentukan bentuk kurva x² − 4y² = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan kurva merosot; penggolongan lengkap irisan kerucut sudah dibahas pada Buku 02 Bab 11 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyiapkan audit cabang pada Bab 7. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kurva merosot pada persamaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva merosot sebagai elips atau hiperbola karena bentuk persamaannya mirip, padahal himpunan penyelesaiannya hanya titik atau garis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Audit Cabang Implisit: Titik Uji, Singularitas, dan Keluaran Baru</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit relasi implisit yang cabangnya tidak tunggal, yaitu memilih cabang melalui titik uji, menandai singularitas, dan menyusun keluaran pemeriksaan yang tidak berhenti pada contoh dasar. Bentuk keluarannya tetap, sehingga hasil pekerjaan dapat diperiksa orang lain tanpa bertanya.</p>

  <details>
  <summary><h3>A. Menyusun daftar cabang dari sebuah relasi implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar cabang sebuah relasi implisit beserta batas keberlakuannya, lalu menuliskannya dalam bentuk tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan relasi menjadi cabang melalui penyelesaian akar</li>
    <li>Batas keberlakuan setiap cabang, misalnya syarat di bawah akar tak negatif</li>
    <li>Contoh relasi x² + y² = 25 yang menghasilkan dua cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cabang adalah tabel yang memuat setiap cabang sebuah relasi beserta rumusnya dan batas keberlakuannya. Daftar itu menjadi rujukan ketika satu cabang dipilih untuk keperluan tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan relasi untuk y, lalu catat setiap cabang beserta syaratnya, kemudian susun tabelnya, misalnya x² + y² = 25 memberi y = ±√(25 − x²) dengan syarat |x| ≤ 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 25 memberi dua cabang dengan batas |x| ≤ 5, sedangkan y² = x³ memberi dua cabang dengan batas x ≥ 0. Latihan: susun daftar cabang untuk relasi y² = x² − 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas relasi yang tidak dapat diselesaikan menjadi cabang eksplisit; relasi semacam itu diaudit melalui uji titik seperti pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan Bab 3 Subbab C, lalu menjadi rujukan Subbab B sampai F. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 cabang eksplisit dari relasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kedua cabang dengan tanda ± tanpa menyebut syaratnya, sehingga cabang yang tidak sah ikut dipakai pada nilai x tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Memilih cabang melalui titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cabang yang sesuai dengan sebuah titik uji, lalu menghitung kemiringan di titik itu pada cabang tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan titik uji ke setiap cabang sebagai penentu pilihan</li>
    <li>Penghitungan kemiringan pada cabang terpilih</li>
    <li>Contoh titik (3, 4) yang memilih cabang atas lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik uji adalah pasangan (x, y) yang diketahui terletak pada kurva. Cabang yang memuat titik itu dipilih dengan memasukkannya, dan kemiringan di titik itu dihitung dari cabang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama masukkan titik uji ke setiap cabang, lalu pilih cabang yang memenuhinya, kemudian hitung kemiringannya, misalnya (3, 4) memenuhi cabang atas lingkaran sehingga kemiringannya −x/y = −0,75.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (3, −4) memilih cabang bawah x² + y² = 25 dengan kemiringan 0,75, berbeda tanda dari titik (3, 4). Latihan: pilih cabang dan hitung kemiringan di titik (4, −3) pada x² + y² = 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan cabang di sini hanya memakai titik uji tunggal; bila dua titik uji memberi cabang berbeda, berarti keduanya terletak pada cabang yang berbeda dan diperiksa terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan pencatatan Subbab C. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemilihan cabang melalui titik uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cabang dari tanda pada rumus dy/dx tanpa memasukkan titik uji, sehingga tanda kemiringan dapat terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Menandai singularitas pada daftar cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai titik singular dan titik bergaris singgung tegak pada daftar cabang, lalu menjelaskan akibat penandaan itu pada pemakaian dy/dx.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan titik ujung cabang tempat akar menjadi nol</li>
    <li>Penandaan titik singular sebagai titik yang rumusnya gagal</li>
    <li>Contoh penandaan pada lingkaran dan pada y² = x³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penandaan singularitas adalah pencatatan titik pada daftar cabang yang tidak dapat ditangani rumus turunan biasa. Ada dua jenis yang perlu ditandai, yaitu titik ujung cabang dan titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik ujung dari syarat akar, lalu cari titik singular dari bentuk 0/0, kemudian tandai keduanya dengan keterangan berbeda, misalnya pada lingkaran titik (±5, 0) bertanda ujung dan (0, ±5) bertanda garis singgung tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 titik (±5, 0) adalah ujung cabang dengan garis singgung tegak, sedangkan pada y² = x³ titik (0, 0) adalah titik singular berpuncak tajam. Latihan: tandai semua titik khusus pada y² = x²(1 − x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang definisi titik singular yang sudah ditetapkan pada Bab 6; di sini penandaan itu ditempatkan dalam daftar kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab A dan Bab 3 Subbab A untuk menandai titik khusus. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 titik khusus pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai titik ujung cabang sebagai titik singular, sehingga laporan memuat istilah yang keliru walaupun gambarnya benar.</p>

  </details>

  <details>
  <summary><h3>D. Audit relasi yang tidak dapat diselesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit relasi implisit yang tidak dapat diselesaikan menjadi cabang eksplisit dengan memakai titik-titik terpilih pada kurvanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik pada kurva melalui pencarian jawaban numerik</li>
    <li>Penyusunan tabel kemiringan di titik-titik terpilih</li>
    <li>Contoh audit pada x³ + y³ = 6xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit tanpa penyelesaian adalah cara memeriksa relasi yang tidak dapat diubah menjadi y = f(x) dengan memilih beberapa titik pada kurvanya, lalu menghitung kemiringan di titik itu secara implisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari beberapa titik yang memenuhi relasi, lalu hitung dy/dx di setiap titik, kemudian susun tabelnya, misalnya x³ + y³ = 6xy memberi y′ = (2y − x²)/(y² − 2x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x³ + y³ = 6xy titik (3, 3) memenuhi relasi dan memberi y′ = (6 − 9)/(9 − 6) = −1. Latihan: hitung y′ di titik (0, 0) pada relasi itu dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada beberapa titik terpilih; pemeriksaan menyeluruh seluruh kurva memerlukan alat hitung dan diserahkan ke Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab E dan menjadi bahan penyusunan keluaran pada Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 audit relasi tanpa bentuk eksplisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bentuk seluruh kurva dari satu titik terpilih, padahal titik lain dapat memberi kemiringan yang sama sekali berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Keluaran pemeriksaan yang harus diserahkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun keluaran pemeriksaan empat bagian untuk satu relasi implisit, yaitu daftar cabang, penandaan titik khusus, tabel kemiringan, dan kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat bagian keluaran: daftar cabang, penandaan, tabel kemiringan, kesimpulan</li>
    <li>Aturan penulisan kesimpulan yang menyebut cabang dan titiknya</li>
    <li>Contoh keluaran lengkap untuk x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran pemeriksaan adalah dokumen ringkas hasil audit relasi implisit. Isinya empat bagian tetap, sehingga hasil kerja dapat diperiksa tanpa melihat prosesnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar cabang, lalu tandai titik khusus, kemudian isi tabel kemiringan di titik-titik terpilih, dan tutup dengan kesimpulan, misalnya untuk lingkaran kesimpulannya menyebut dua cabang dan empat titik khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keluaran untuk x² + y² = 25 memuat dua cabang, empat titik khusus, dan tabel kemiringan di (3, 4), (3, −4), (0, 5), (5, 0). Latihan: susun keluaran lengkap untuk y² = x³ − x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format tipografi keluaran; yang ditetapkan hanya empat bagian dan aturan penyebutan cabang pada kesimpulan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk kerja Bab 20 serta Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penyajian hasil audit kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan tanpa menyebut cabangnya, sehingga pernyataan tentang kemiringan menjadi ambigu ketika kurvanya bercabang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: relasi dengan cabang yang berpotongan di luar titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan relasi yang cabangnya berpotongan pada titik teratur, lalu menjelaskan mengapa perpotongan itu bukan titik singular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh relasi yang terfaktor menjadi dua lengkung berbeda</li>
    <li>Perpotongan dua cabang pada titik teratur dengan dua kemiringan berbeda</li>
    <li>Pembedaan perpotongan cabang dari simpul satu kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perpotongan cabang di luar titik singular terjadi ketika relasi implisit terfaktor menjadi dua lengkung yang berbeda. Di titik potongnya, setiap lengkung tetap teratur dengan kemiringannya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan relasi menjadi dua bagian, lalu tentukan titik potong kedua bagian itu, kemudian hitung kemiringan masing-masing di titik itu, misalnya (y − x²)(y + x² − 4) = 0 berpotongan di x = ±√2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: relasi (y − x²)(y + x² − 4) = 0 memuat parabola dan parabola terbalik yang berpotongan di (±√2, 2), dengan kemiringan berbeda di titik itu sehingga bentuknya menyilang. Latihan: tentukan titik potong cabang relasi (y − x)(y − x²) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada dua lengkung; relasi hasil kali tiga faktor diperiksa dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menjadi bahan pemeriksaan Bab 21. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 relasi terfaktor dan perpotongan cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik potong dua cabang sebagai titik singular, padahal rumus turunan di titik itu tetap memberi jawaban yang sah untuk setiap cabang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Cabang Utama Invers Trigonometri dan Pemilihannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan cabang utama arcsin, arccos, dan arctan dengan logika pemisahan cabang yang sama seperti fungsi invers lain, yaitu memilih satu selang tempat fungsi asalnya satu-satu. Pemilihan itu bukan kesepakatan sewenang-wenang, melainkan akibat dari kebutuhan agar nilai inversnya tunggal.</p>

  <details>
  <summary><h3>A. Masalah banyak nilai pada invers trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa sin, cos, dan tan tidak memiliki invers pada seluruh domainnya, lalu menyebut akibatnya pada penulisan nilai invers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat periodik yang membuat setiap keluaran muncul berkali-kali</li>
    <li>Contoh sin(π/6) = sin(5π/6) = 0,5 sebagai sumber banyak nilai</li>
    <li>Kebutuhan memilih satu jawaban agar invers menjadi fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak nilai adalah keadaan ketika satu keluaran fungsi trigonometri berasal dari tak hingga banyak masukan. Akibatnya inversnya tidak dapat ditulis sebagai fungsi tanpa pembatasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tunjukkan dua masukan berbeda yang menghasilkan keluaran sama, lalu jelaskan bahwa invers harus memilih satu di antaranya, kemudian tetapkan perlunya pembatasan domain, misalnya sin(π/6) = sin(5π/6) = 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x = 0,5 dipenuhi x = π/6, 5π/6, 13π/6, dan seterusnya, sehingga penulisan arcsin(0,5) harus menunjuk satu nilai saja. Latihan: sebutkan tiga nilai x yang memenuhi cos x = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang sifat periodik yang sudah dibahas pada Buku 02 Bab 14; di sini yang ditekankan adalah akibatnya pada invers.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab E dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 masalah banyak nilai pada invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan arcsin(0,5) = π/6 + 2kπ sebagai jawaban tunggal, padahal bentuk itu memuat tak hingga nilai sehingga bukan fungsi.</p>

  </details>

  <details>
  <summary><h3>B. Selang cabang utama arcsin dan arccos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebut selang cabang utama arcsin dan arccos beserta daerah hasilnya, lalu memakainya untuk menghitung nilai invers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang utama arcsin pada [−π/2, π/2] dengan daerah hasil yang sama</li>
    <li>Cabang utama arccos pada [0, π] dengan daerah hasil [0, π]</li>
    <li>Contoh arcsin(0,5) = π/6 dan arccos(0,5) = π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang utama adalah selang pilihan tempat fungsi trigonometri satu-satunya yang dipakai untuk mendefinisikan inversnya. Untuk arcsin selangnya [−π/2, π/2], dan untuk arccos selangnya [0, π].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai sinus atau kosinus yang diberikan, lalu cari sudut di dalam selang cabang utama yang menghasilkan nilai itu, kemudian tuliskan hasilnya, misalnya arcsin(0,5) = π/6 karena π/6 berada di [−π/2, π/2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(−0,5) = −π/6 sedangkan arccos(−0,5) = 2π/3, karena masing-masing dipilih di dalam selang cabang utamanya. Latihan: hitung arcsin(√2/2) dan arccos(−1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan sifat-sifat lanjut fungsi invers trigonometri seperti identitas jumlah; identitas itu dibahas sejauh diperlukan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 selang cabang utama invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab arccos(0,5) dengan −π/3 karena itu juga bernilai kosinus 0,5, padahal nilai itu di luar selang cabang utama.</p>

  </details>

  <details>
  <summary><h3>C. Selang cabang utama arctan dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebut cabang utama arctan beserta batas nilai di kejauhan, lalu menjelaskan mengapa batas itu berupa asimtot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang utama arctan pada (−π/2, π/2) dengan daerah hasil yang sama</li>
    <li>Batas arctan menuju ±π/2 ketika x menuju ±∞</li>
    <li>Contoh arctan(1) = π/4 dan arctan(−√3) = −π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang utama arctan adalah selang (−π/2, π/2), yaitu selang tempat tangen naik tegas dari −∞ ke ∞. Karena tangen tidak pernah mencapai ±π/2, nilai arctan hanya mendekati kedua batas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari sudut di dalam (−π/2, π/2) yang tangennya sama dengan nilai yang diberikan, lalu tuliskan hasilnya, kemudian periksa tanda hasilnya sesuai tanda masukannya, misalnya arctan(1) = π/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan(1000) ≈ 1,5698 yang sangat dekat ke π/2 ≈ 1,5708 tetapi tidak pernah mencapainya. Latihan: hitung arctan(0) dan arctan(−1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang sifat asimtot fungsi tangen yang sudah dibahas pada Buku 02 Bab 14; batas nilai arctan di sini dipakai sebagai bahan pemeriksaan grafik pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sebagai pembanding dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.4 cabang utama arctan dan batasnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arctan(∞) = π/2 sebagai nilai yang dicapai, padahal nilai itu hanya didekati sehingga grafiknya berasimtot.</p>

  </details>

  <details>
  <summary><h3>D. Membaca nilai invers trigonometri pada segitiga dan lingkaran satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai invers trigonometri melalui segitiga siku-siku dan lingkaran satuan, lalu memeriksa kesesuaiannya dengan selang cabang utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan arcsin sebagai sudut dalam segitiga siku-siku</li>
    <li>Pemeriksaan melalui lingkaran satuan untuk tanda sudut negatif</li>
    <li>Contoh arcsin(3/5) sebagai sudut dengan sisi depan 3 dan sisi miring 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan geometri adalah cara menafsirkan nilai invers trigonometri sebagai sudut pada segitiga siku-siku atau pada lingkaran satuan. Cara ini memudahkan pemeriksaan tanda dan letak kuadran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar segitiga atau lingkaran satuan yang sesuai nilainya, lalu tandai sudutnya, kemudian periksa apakah sudut itu berada di selang cabang utama, misalnya arcsin(3/5) adalah sudut lancar dengan sin = 3/5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(3/5) ≈ 0,6435 rad ≈ 36,87 derajat, dan arccos(−3/5) ≈ 2,2143 rad ≈ 126,87 derajat karena berada di kuadran kedua. Latihan: baca arctan(3/4) melalui segitiga dan nyatakan dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan ini hanya sebagai alat bantu; nilai tepatnya tetap ditulis dalam bentuk π atau dinyatakan sebagai perbandingan sisi, bukan sebagai desimal panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai perbandingan trigonometri Buku 02 Bab 14 dan menjadi bahan Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 penafsiran geometri nilai invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca arcsin(3/5) sebagai sudut di kuadran kedua, sehingga tandanya menjadi salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: nilai di luar daerah hasil fungsi asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa arcsin(2) dan arccos(−1,5) tidak terdefinisi, lalu membedakannya dari nilai yang terdefinisi tetapi tidak lazim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah hasil sin dan cos yang terbatas pada [−1, 1]</li>
    <li>Contoh arcsin(2) yang tidak terdefinisi pada bilangan nyata</li>
    <li>Pembedaan nilai tak terdefinisi dari nilai yang hanya sukar dihitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai di luar daerah hasil adalah masukan yang tidak pernah dihasilkan fungsi asalnya. Karena sin dan cos hanya bernilai antara −1 dan 1, inversnya tidak terdefinisi untuk masukan di luar selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah masukan berada di dalam daerah hasil fungsi asal, lalu bila tidak nyatakan tidak terdefinisi, kemudian bila ya hitung seperti biasa, misalnya arcsin(2) tidak terdefinisi karena 2 > 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(2) dan arccos(−1,5) tidak terdefinisi pada bilangan nyata, sedangkan arctan(2) terdefinisi karena daerah hasil tangen mencakup semua bilangan. Latihan: tentukan mana yang terdefinisi antara arccos(1,01) dan arctan(100).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memasukkan bilangan kompleks sebagai jawaban alternatif; seluruh pembahasan dibatasi pada bilangan nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyiapkan turunan fungsi invers pada Bab 9. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 daerah hasil dan batas nilai invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan nilai arcsin(2) dengan membalik rumus, sehingga muncul sudut yang sinusnya tidak mungkin 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Turunan Fungsi Invers melalui Aturan Rantai</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus turunan invers umum dari persamaan f(g(x)) = x dan membuktikannya lewat aturan rantai. Rumus itu menjadi induk bagi seluruh turunan invers yang dibahas pada bab-bab berikutnya, termasuk invers trigonometri.</p>

  <details>
  <summary><h3>A. Persamaan f(g(x)) = x sebagai titik tolak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai persamaan f(g(x)) = x untuk menurunkan hubungan antara turunan fungsi dan turunan inversnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat saling membatalkan antara f dan g = f⁻¹</li>
    <li>Penurunan kedua ruas terhadap x dengan aturan rantai</li>
    <li>Contoh f(x) = x³ dan g(x) = ∛x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan f(g(x)) = x menyatakan bahwa fungsi dan inversnya saling membatalkan. Turunannya menghasilkan hubungan antara f′ dan g′ yang berlaku di setiap titik dalam domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan f(g(x)) = x, lalu turunkan kedua ruas terhadap x sehingga muncul f′(g(x))·g′(x) = 1, kemudian selesaikan g′(x), misalnya f(x) = x³ memberi 3g(x)² g′(x) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x³ dan g(x) = ∛x diperoleh 3x^{2/3} g′(x) = 1 sehingga g′(x) = (1/3)x^{−2/3}. Latihan: tentukan g′ untuk f(x) = x⁵ dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pembuktian aturan rantai yang sudah dibahas pada Buku 04 Bab 3; di sini aturan itu dipakai sebagai alat penurunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai syarat invers Bab 2 Subbab A dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan fungsi invers melalui aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan f(g(x)) = x sebagai f′(g′(x)) = 1, sehingga faktor turunan fungsi dalam hilang.</p>

  </details>

  <details>
  <summary><h3>B. Rumus turunan invers umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus turunan invers umum beserta syarat keberlakuannya, lalu memakainya pada contoh sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus g′(x) = 1/f′(g(x)) dengan g = f⁻¹</li>
    <li>Syarat f′(g(x)) tidak nol agar rumus berlaku</li>
    <li>Contoh turunan ∛x dan turunan √(x + 2) yang diperoleh dari rumus itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan invers menyatakan bahwa turunan invers di x sama dengan kebalikan turunan fungsi asal di titik pasangannya, yaitu g′(x) = 1/f′(g(x)). Rumus ini menuntut f′ tidak nol di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f′, lalu tentukan titik pasangan g(x), kemudian hitung kebalikan f′ di titik itu, misalnya untuk f(x) = x³ rumusnya memberi g′(x) = 1/(3g(x)²) = (1/3)x^{−2/3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x² pada [0, ∞) diperoleh g′(x) = 1/(2√x), dan untuk f(x) = √(x + 2) diperoleh turunan inversnya 2x. Latihan: pakai rumus itu untuk f(x) = 2x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan rumus sekali lagi melalui limit; pembuktian melalui aturan rantai sudah cukup, dan pembuktian sifat invers yang lebih umum menjadi isi Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi induk rumus pada Bab 10 serta Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 rumus turunan fungsi invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus dengan memasukkan x langsung ke f′, bukan ke g(x), sehingga nilai turunannya berada di titik yang salah.</p>

  </details>

  <details>
  <summary><h3>C. Membaca rumus melalui kemiringan yang bersesuaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rumus turunan invers sebagai hubungan kemiringan pada dua titik yang bercermin, lalu memakainya untuk menaksir kemiringan invers dari grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kemiringan di titik (a, b) pada f dan di (b, a) pada f⁻¹</li>
    <li>Kemiringan yang saling berkebalikan, termasuk keadaan kemiringan nol</li>
    <li>Contoh kemiringan f(x) = x² di (2, 4) dan kemiringan inversnya di (4, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan bersesuaian adalah pasangan kemiringan pada titik yang saling bertukar koordinat. Kemiringan invers di (b, a) sama dengan kebalikan kemiringan f di (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik pada grafik f beserta kemiringannya, lalu tukar koordinatnya, kemudian hitung kebalikan kemiringan itu, misalnya f(x) = x² berkemiringan 4 di (2, 4) sehingga inversnya berkemiringan 1/4 di (4, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ berkemiringan 3 di (1, 1) sehingga inversnya berkemiringan 1/3 di titik yang sama. Latihan: tentukan kemiringan invers f(x) = √x di titik (2, 4) dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan ini hanya memberi hubungan kemiringan, bukan rumus turunan; rumusnya tetap diperoleh dari Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memberi tafsiran geometri bagi Subbab B dan menjadi bahan pemeriksaan Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 hubungan kemiringan fungsi dan inversnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kemiringan invers sama dengan negatif kemiringan asal, padahal hubungannya adalah kebalikan, bukan lawan tanda.</p>

  </details>

  <details>
  <summary><h3>D. Turunan invers pada titik dengan kemiringan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan apa yang terjadi pada turunan invers ketika kemiringan fungsi asalnya nol, lalu menghubungkannya dengan garis singgung tegak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan asal nol yang membuat kebalikannya tidak berhingga</li>
    <li>Contoh f(x) = x² di (0, 0) yang inversnya bergaris singgung tegak di titik asal</li>
    <li>Kesimpulan bahwa invers tidak terturunkan di titik itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan nol pada fungsi asal berarti garis singgungnya mendatar. Inversnya di titik pasangan menjadi tegak, sehingga turunannya tidak berhingga dan tidak terdefinisi di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tempat f′ = 0, lalu tentukan titik pasangannya pada invers, kemudian simpulkan sifatnya, misalnya f(x) = x² mempunyai f′(0) = 0 sehingga inversnya bergaris singgung tegak di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invers x² pada [0, ∞), yaitu √x, tidak terturunkan di x = 0 karena garis singgungnya tegak. Latihan: tentukan titik tempat invers x³ tidak terturunkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan keadaan itu; perilaku invers di titik ujung dan asimtotnya dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 3 Subbab A, lalu menjadi bahan Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 turunan invers di titik dengan kemiringan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan invers tidak ada di titik dengan kemiringan nol, padahal inversnya tetap ada tetapi tidak terturunkan di sana.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang tidak satu-satu sehingga rumus invers tidak berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika rumus turunan invers tidak dapat diterapkan, lalu menjelaskan cara memperbaikinya dengan pembatasan domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan rumus pada fungsi tidak satu-satu sebagai sumber kesalahan</li>
    <li>Perbaikan melalui pemilihan satu cabang</li>
    <li>Contoh f(x) = x² pada seluruh garis bilangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan invers hanya berlaku bila fungsinya satu-satu pada domain yang dibahas. Pada fungsi tidak satu-satu rumus itu hanya berlaku per cabang, dan cabangnya harus disebut lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketersediaan invers melalui uji garis mendatar, lalu bila gagal batasi domainnya, kemudian terapkan rumus pada cabang terpilih, misalnya x² dibatasi pada [0, ∞) sebelum rumusnya dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus invers untuk x² pada seluruh garis bilangan tidak bermakna karena dua cabang memberi turunan berlawanan tanda, sedangkan pada [0, ∞) hasilnya tunggal. Latihan: tentukan dua hasil berbeda bila rumus invers dipakai pada x² tanpa pembatasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pemeriksaan satu-satu yang sudah dibahas pada Bab 2; di sini penekanannya pada akibatnya bagi keberlakuan rumus turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyiapkan penerapannya pada Bab 10 serta Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 keberlakuan rumus turunan invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus invers tanpa memeriksa syarat satu-satu, sehingga hasilnya hanya mewakili satu cabang yang tidak disebutkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Turunan Invers Trigonometri Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan turunan arcsin, arccos, dan arctan dari rumus invers umum beserta bentuk penyederhanaannya. Turunan di sini dibangun dari rumus invers yang sudah dibuktikan pada Bab 9, bukan dari pengantar Buku 04, sehingga batas perkenalan tetap berada di sana.</p>

  <details>
  <summary><h3>A. Turunan arcsin dan arccos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan arcsin dan arccos melalui rumus invers umum, lalu menjelaskan mengapa kedua hasilnya hanya berbeda tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan arcsin sebesar 1/√(1 − x²)</li>
    <li>Hasil turunan arccos sebesar −1/√(1 − x²)</li>
    <li>Contoh penurunan arcsin melalui rumus 1/f′(g(x))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan arcsin x adalah 1/√(1 − x²) untuk |x| < 1, sedangkan turunan arccos x adalah −1/√(1 − x²). Keduanya berlaku hanya di dalam selang terbuka karena di x = ±1 garis singgungnya tegak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis f(x) = sin x dan g = arcsin beserta hubungan cos(g(x)) = √(1 − x²), lalu pakai rumus 1/f′(g(x)), kemudian sederhanakan, misalnya 1/cos(arcsin x) = 1/√(1 − x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arcsin x di x = 0,5 bernilai 1/√(1 − 0,25) = 1,1547, dan turunan arccos x di titik yang sama bernilai −1,1547. Latihan: turunkan arcsin(3x) dengan aturan rantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pengenalan invers trigonometri yang sudah ada pada Buku 04 Bab 10; di sini rumusnya diturunkan dari rumus invers umum dan diberi bentuk bakunya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 turunan arcsin dan arccos.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa hasilnya hanya berlaku untuk |x| < 1, sehingga nilai di x = 1 dihitung seolah-olah terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Turunan arctan dan bentuk bakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan arctan melalui rumus invers umum, lalu menjelaskan mengapa hasilnya terdefinisi di seluruh garis bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan arctan sebesar 1/(1 + x²)</li>
    <li>Sebab hasilnya terdefinisi di semua x: 1 + tan² sudut = sec² sudut yang tak pernah nol</li>
    <li>Contoh turunan arctan(2x) dengan aturan rantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan arctan x adalah 1/(1 + x²). Bentuk ini terdefinisi untuk setiap x karena penyebutnya selalu positif, berbeda dari arcsin dan arccos yang terbatas pada selang tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis f(x) = tan x dan g = arctan, lalu pakai hubungan 1 + tan²(g(x)) = 1 + x², kemudian pakai rumus invers umum, misalnya hasilnya 1/(1 + x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arctan x di x = 1 bernilai 0,5, dan turunan arctan(2x) bernilai 2/(1 + 4x²). Latihan: turunkan arctan(x/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai bentuk baku sebagai hasil akhir; penyederhanaan lain melalui identitas trigonometri tidak dituntut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil Subbab A sebagai pembanding dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 turunan arctan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan turunan arctan sebagai 1/(1 + x)² yang mengacaukan letak kuadrat.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aturan rantai pada invers trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk seperti arcsin(u(x)) dan arctan(u(x)) dengan menyertakan turunan fungsi dalamnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum turunan arcsin(u) sebesar u′/√(1 − u²)</li>
    <li>Bentuk umum turunan arctan(u) sebesar u′/(1 + u²)</li>
    <li>Contoh arcsin(x²) dan arctan(e^x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum turunan invers trigonometri adalah hasil kali turunan fungsi dalam dengan turunan bentuk dasarnya. Fungsi dalam boleh berupa polinomial, eksponensial, atau fungsi lain yang terturunkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai fungsi dalam u(x), lalu hitung u′, kemudian kalikan dengan turunan bentuk dasarnya, misalnya arcsin(x²) menjadi 2x/√(1 − x⁴).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arcsin(x²) adalah 2x/√(1 − x⁴) untuk |x| < 1, dan turunan arctan(e^x) adalah e^x/(1 + e^{2x}). Latihan: turunkan arccos(1 − x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada satu lapis komposisi; komposisi berlapis dengan invers di tengah dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 komposisi dengan invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan fungsi dalam tetapi lupa membagi dengan akar, sehingga hasilnya tidak lagi berupa turunan invers trigonometri.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil melalui nilai di titik tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa turunan invers trigonometri dengan menghitung nilainya di satu atau dua titik dan membandingkannya dengan kemiringan yang terbaca pada grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan melalui nilai numerik di titik yang mudah dihitung</li>
    <li>Perbandingan dengan kemiringan grafik pada titik yang sama</li>
    <li>Contoh pemeriksaan turunan arcsin di x = 0 dan arctan di x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan titik adalah cara memastikan hasil turunan dengan menghitung nilainya di titik yang mudah dan membandingkannya dengan kemiringan yang tampak pada grafik fungsi inversnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik yang nilainya mudah, lalu hitung turunan menurut rumus, kemudian bandingkan dengan kemiringan grafik, misalnya turunan arcsin di x = 0 bernilai 1 dan grafiknya memang berkemiringan 1 di sana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arctan di x = 1 bernilai 0,5 dan grafik arctan di titik itu memang lebih landai daripada garis y = x. Latihan: periksa turunan arccos di x = 0 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya memakai satu atau dua titik; jaminan berlaku di seluruh selang berasal dari penurunan pada Subbab A sampai C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup pemeriksaan Bab 10 dan menjadi kebiasaan yang dipakai pada Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 pemeriksaan turunan invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rumus salah karena satu titik uji tidak cocok, padahal kesalahannya hanya pada pembulatan nilainya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan di titik ujung selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa turunan arcsin dan arccos tidak terdefinisi di x = ±1, lalu menjelaskan hubungannya dengan garis singgung tegak pada grafiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut √(1 − x²) yang menjadi nol di x = ±1</li>
    <li>Garis singgung tegak pada grafik arcsin di titik ujung</li>
    <li>Perbandingan dengan arctan yang turunannya terdefinisi di semua x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan invers trigonometri tidak terdefinisi di titik ujung selangnya karena penyebutnya menjadi nol. Secara geometri grafiknya bergaris singgung tegak di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik yang membuat penyebut nol, lalu periksa apakah titik itu termasuk daerah hasil yang dibahas, kemudian simpulkan sifatnya, misalnya arcsin tidak terturunkan di x = ±1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik arcsin mendekati tegak ketika x mendekati 1, sedangkan grafik arctan tetap landai di mana pun. Latihan: tentukan titik tempat turunan arccos tidak terdefinisi dan jelaskan gambarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan keadaan itu; perilaku asimtot dan titik ujung fungsi invers dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyiapkan Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 titik ujung pada turunan invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arcsin tidak terdefinisi di x = 1, padahal nilainya ada, hanya turunannya yang tidak ada di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Turunan arccot, arcsec, dan arccsc</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung turunan arccot, arcsec, dan arccsc, membandingkan tanda hasilnya dengan kelompok dasar, serta menegaskan konvensi cabang dan pemakaian nilai mutlak pada turunan sekan invers. Ketiga fungsi ini jarang dipakai, sehingga kesalahan kecil pada tanda dan nilai mutlak mudah lolos tanpa diperiksa.</p>

  <details>
  <summary><h3>A. Turunan arccot dan konvensi cabangnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan arccot beserta tanda hasilnya, lalu menjelaskan mengapa tanda itu bergantung pada konvensi cabang yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan arccot sebesar −1/(1 + x²)</li>
    <li>Dua konvensi cabang arccot yang mengubah tanda hasil</li>
    <li>Contoh perbandingan dengan turunan arctan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan arccot x adalah −1/(1 + x²) pada konvensi cabang (0, π). Konvensi lain memilih cabang berbeda sehingga tandanya berubah, dan pilihan konvensi harus disebutkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan konvensi cabang yang dipakai, lalu turunkan melalui rumus invers umum, kemudian periksa tandanya terhadap arctan, misalnya arccot x = π/2 − arctan x pada satu konvensi sehingga turunannya −1/(1 + x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan arccot x = π/2 − arctan x diperoleh turunan −1/(1 + x²), yang besarnya sama dengan turunan arctan tetapi tandanya berlawanan. Latihan: turunkan arccot(2x) dan periksa tandanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memilih satu konvensi sebagai satu-satunya yang sah; yang dituntut hanya konsistensi pemakaian konvensi di dalam satu pekerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus invers Bab 9 Subbab B dan melengkapi kelompok dasar Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 turunan arccot dan konvensi cabangnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin turunan arctan untuk arccot tanpa memeriksa tanda, sehingga hasilnya berlawanan dengan yang seharusnya pada konvensi yang dipakai.</p>

  </details>

  <details>
  <summary><h3>B. Nilai mutlak pada turunan arcsec dan arccsc</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan arcsec dan arccsc beserta nilai mutlak pada penyebutnya, lalu menjelaskan asal nilai mutlak itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan arcsec sebesar 1/(|x|√(x² − 1))</li>
    <li>Hasil turunan arccsc sebesar −1/(|x|√(x² − 1))</li>
    <li>Asal nilai mutlak dari tanda sekan yang bergantung pada kuadran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai mutlak pada turunan arcsec muncul karena sekan bernilai positif di kuadran pertama dan negatif di kuadran kedua, sedangkan hasil turunannya harus berlaku di kedua cabang sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan melalui rumus invers umum, lalu periksa tanda sekan di kedua bagian domain, kemudian tulis hasilnya dengan nilai mutlak, misalnya turunan arcsec adalah 1/(|x|√(x² − 1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arcsec di x = 2 bernilai 1/(2√3) ≈ 0,2887, dan di x = −2 bernilai sama karena nilai mutlaknya. Latihan: turunkan arccsc(3x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan ulang sifat sekan di kedua kuadran; sifat itu sudah dibahas pada Buku 02 Bab 14 dan hanya dipakai sebagai alasan nilai mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil Subbab A dan menjadi bahan perbandingan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 turunan arcsec dan arccsc.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan nilai mutlak pada penyebut, sehingga turunan di x negatif menjadi bertanda salah.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan tanda hasil dengan kelompok dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pembanding tanda keenam turunan invers trigonometri, lalu memakainya untuk memeriksa hasil sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel tanda: arcsin positif, arccos negatif, arctan positif, arccot negatif</li>
    <li>Tanda arcsec positif dan arccsc negatif pada kedua bagian domain</li>
    <li>Contoh pemeriksaan cepat melalui tabel itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pembanding tanda adalah daftar keenam turunan invers trigonometri beserta tandanya. Tabel itu memudahkan pemeriksaan hasil, karena kekeliruan tanda adalah kesalahan paling sering pada kelompok fungsi ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hasil turunan yang diperoleh, lalu bandingkan tandanya dengan tabel, kemudian periksa ulang penurunannya bila tandanya berbeda, misalnya turunan arccos harus negatif di seluruh selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arccot yang ditulis positif langsung ketahuan keliru dari tabel, dan turunan arccsc yang ditulis positif juga keliru. Latihan: periksa tanda hasil turunan keenam fungsi itu pada x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel ini tidak menggantikan penurunan; ia hanya alat pemeriksaan cepat sebelum hasil dipakai lebih lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Bab 10 dan Bab 11 dalam satu tabel pemeriksaan. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 tabel turunan invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tabel sebagai pengganti penurunan, sehingga fungsi dengan argumen bersusun diturunkan tanpa aturan rantai.</p>

  </details>

  <details>
  <summary><h3>D. Domain dan batas keberlakuan ketiga turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan domain setiap turunan pada kelompok ini, lalu menjelaskan mengapa batasnya berbeda dari kelompok dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain arcsec dan arccsc: |x| > 1 sehingga penyebutnya tak pernah nol</li>
    <li>Domain arccot: seluruh bilangan karena penyebutnya 1 + x²</li>
    <li>Contoh pemeriksaan nilai di x = 1 dan x = 0,5 pada arcsec</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain turunan pada kelompok ini berbeda-beda. Turunan arcsec dan arccsc hanya berlaku untuk |x| > 1, sedangkan turunan arccot berlaku di seluruh bilangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa penyebut hasil turunan, lalu tentukan nilai yang membuatnya nol atau tak terdefinisi, kemudian tuliskan domainnya, misalnya arcsec memerlukan |x| > 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arcsec tidak terdefinisi di x = 1 dan tidak berlaku untuk |x| < 1, sedangkan turunan arccot terdefinisi di semua x. Latihan: tentukan domain turunan arccsc(2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya pada penetapan domain; perilaku grafik di dekat batas domain dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Subbab A dan B dan menyiapkan pemeriksaan pada Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 domain turunan fungsi invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan arcsec di x = 0,5 tanpa memeriksa domain, padahal di sana fungsinya tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan yang berubah tanda di antara dua cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa turunan arcsec dan arccsc berubah tanda di antara cabang positif dan negatif, lalu menjelaskan cara menuliskannya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua cabang arcsec: x ≥ 1 dan x ≤ −1</li>
    <li>Penulisan hasil dengan nilai mutlak yang menyatukan kedua cabang</li>
    <li>Contoh perbandingan penulisan dengan dan tanpa nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan tanda antara dua cabang adalah keadaan ketika hasil turunan berbeda tanda pada x positif dan x negatif. Nilai mutlak pada penyebut menyatukan kedua bentuk itu menjadi satu rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan pada cabang positif, lalu hitung pada cabang negatif, kemudian bandingkan hasilnya dan tuliskan bentuk bersamanya, misalnya arcsec memberi 1/(x√(x² − 1)) di cabang positif dan −1/(x√(x² − 1)) di cabang negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di x = 2 turunan arcsec bernilai 1/(2√3), dan di x = −2 bernilai 1/(2√3) pula karena |x| = 2, sehingga penulisan tanpa nilai mutlak akan memberi tanda berlawanan. Latihan: periksa penulisan turunan arccsc di x = −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penyatuan penulisan; turunan fungsi invers trigonometri yang lebih rumit dibahas sejauh diperlukan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menegaskan pentingnya nilai mutlak. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 penyatuan dua cabang turunan sekan invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu rumus tanpa nilai mutlak lalu memakainya di kedua cabang, sehingga turunan di x negatif bertanda salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Komposisi Berlapis dengan Fungsi Invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani rantai komposisi yang memuat fungsi invers di tengah, termasuk penggabungan dengan aturan rantai biasa. Kesulitannya bukan pada aturan yang dipakai, melainkan pada urutan lapisan: fungsi mana yang di luar, mana yang di dalam, dan pada titik mana turunan fungsi dalam harus dihitung.</p>

  <details>
  <summary><h3>A. Mengurai lapisan komposisi yang memuat invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai sebuah komposisi berlapis menjadi daftar lapisan dari luar ke dalam, lalu menandai lapisan yang berupa fungsi invers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan lapisan luar, tengah, dan dalam pada satu rumus</li>
    <li>Contoh arcsin(x² + 1), ln(arctan x), dan e^{arcsin x}</li>
    <li>Daftar lapisan sebagai langkah sebelum menurunkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan komposisi adalah fungsi-fungsi yang tersusun dari luar ke dalam pada satu rumus. Mengurai lapisan berarti menuliskannya sebagai daftar, sehingga setiap aturan turunan dapat diterapkan pada lapisan yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai fungsi terluar, lalu lapisan berikutnya, kemudian lapisan terdalam, misalnya ln(arctan x) berlapis ln di luar dan arctan di dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(x² + 1) berlapis arcsin di luar dan x² + 1 di dalam, sedangkan e^{arcsin x} berlapis eksponensial di luar dan arcsin di dalam. Latihan: uraikan lapisan arctan(√(x + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang aturan rantai dasar yang sudah dibahas pada Buku 04 Bab 3; yang dilatih di sini penguraian lapisan yang memuat invers.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengertian komposisi Buku 01 Bab 17 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 komposisi berlapis dengan fungsi invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan dalam sama dengan lapisan luar, sehingga hanya satu aturan yang diterapkan pada komposisi yang sebenarnya berlapis dua.</p>

  </details>

  <details>
  <summary><h3>B. Aturan rantai berlapis dengan invers di tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan komposisi tiga lapis yang memuat fungsi invers di lapisan tengah dengan mengalikan turunan setiap lapisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian turunan lapisan luar, tengah, dan dalam secara berurutan</li>
    <li>Contoh ln(arctan x) yang memberi 1/((1 + x²) arctan x)</li>
    <li>Pemeriksaan hasil melalui kesederhanaan bentuk akhirnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rantai berlapis adalah penerapan aturan rantai berulang, sekali untuk setiap lapisan. Hasilnya berupa perkalian turunan semua lapisan, dievaluasi pada lapisan di bawahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan lapisan terluar sambil menahan isinya, lalu turunkan lapisan tengah, kemudian lapisan dalam, lalu kalikan semuanya, misalnya ln(arctan x) menjadi (1/arctan x)·1/(1 + x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ln(arctan x) adalah 1/((1 + x²) arctan x), dan turunan e^{arcsin x} adalah e^{arcsin x}/√(1 − x²). Latihan: turunkan arcsin(ln x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada tiga lapisan; komposisi lebih dalam dikerjakan dengan pola yang sama dan tidak ditambah aturan baru.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil Bab 10 dan Bab 11 sebagai turunan lapisan tengah. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 rantai komposisi tiga lapis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan turunan lapisan tetapi mengevaluasinya di titik x, bukan pada lapisan di bawahnya, sehingga bentuk akhirnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Komposisi yang saling membatalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan komposisi fungsi dan inversnya sebelum menurunkan, lalu membandingkan hasilnya dengan penurunan tanpa penyederhanaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan sin(arcsin x) menjadi x pada domain yang sah</li>
    <li>Penyederhanaan ln(e^x) menjadi x dan e^{ln x} menjadi x untuk x > 0</li>
    <li>Contoh perbandingan hasil dengan dan tanpa penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi yang saling membatalkan adalah komposisi fungsi dengan inversnya sendiri. Pada domain yang sah hasilnya kembali menjadi masukan, sehingga turunannya menjadi satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah komposisinya benar-benar saling membatalkan pada domain yang dibahas, lalu sederhanakan, kemudian turunkan hasil sederhananya, misalnya sin(arcsin x) = x sehingga turunannya 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan sin(arcsin x) adalah 1 untuk |x| < 1, sedangkan turunan arcsin(sin x) hanya 1 pada selang [−π/2, π/2] dan berubah tanda di luarnya. Latihan: turunkan cos(arccos(2x)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan komposisi yang tidak saling membatalkan; bentuk seperti itu tetap diturunkan dengan aturan rantai biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sifat saling membatalkan Bab 2 Subbab A dan menjadi bahan pemeriksaan Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 komposisi fungsi dengan inversnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan arcsin(sin x) menjadi x untuk semua x, padahal penyederhanaan itu hanya sah pada selang cabang utama.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil melalui domain dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan komposisi berlapis dengan menetapkan domainnya dan memeriksa tanda hasilnya pada beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan domain hasil turunan dari batas setiap lapisan</li>
    <li>Pemeriksaan tanda pada satu titik di setiap penggal domain</li>
    <li>Contoh pemeriksaan pada ln(arctan x) yang menuntut x > 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan domain dan tanda adalah cara memastikan hasil turunan komposisi berlapis masuk akal. Domainnya ditetapkan dari batas semua lapisan, dan tandanya diperiksa pada satu titik di setiap penggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan batas dari setiap lapisan, lalu tentukan domain irisan, kemudian pilih satu titik uji pada setiap penggal dan periksa tandanya, misalnya ln(arctan x) menuntut arctan x > 0 sehingga x > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ln(arctan x) positif untuk x > 0 karena semua faktornya positif, sedangkan turunan arcsin(ln x) hanya berlaku untuk 1/e ≤ x ≤ e. Latihan: tentukan domain dan tanda turunan arctan(√(x − 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya memakai satu titik per penggal; jaminan tanda di seluruh penggal berasal dari tanda setiap faktor, seperti pada Buku 06 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penetapan domain Buku 01 Bab 12 dan menjadi kebiasaan kerja Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 domain hasil turunan komposisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil turunan tanpa domain, sehingga rumusnya dipakai di luar selang yang sah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: komposisi yang turunannya tidak dapat disederhanakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani hasil turunan komposisi yang bentuknya panjang, lalu memutuskan kapan bentuk itu dibiarkan dan kapan disederhanakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh hasil panjang pada arcsin(x/(1 + x²))</li>
    <li>Kriteria penyederhanaan: menghilangkan pengulangan, bukan mengejar bentuk pendek</li>
    <li>Pemeriksaan bahwa bentuk panjang dan bentuk sederhana bernilai sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil yang tidak dapat disederhanakan adalah hasil turunan yang bentuknya panjang dan tidak berubah menjadi bentuk ringkas. Bentuk semacam itu tetap sah, dan penyederhanaan hanya dilakukan bila menghilangkan pengulangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan seperti biasa, lalu periksa apakah ada faktor yang sama di pembilang dan penyebut, kemudian sederhanakan seperlunya, misalnya arcsin(x/(1 + x²)) memberi hasil panjang yang tetap sah tanpa disederhanakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan arcsin(x/(1 + x²)) memuat √(1 − x²/(1 + x²)²) yang dapat ditulis ulang tetapi tidak menjadi jauh lebih pendek. Latihan: turunkan arctan(x/(1 − x)) dan putuskan perlunya penyederhanaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut satu bentuk akhir tertentu; yang dituntut hanya kesamaan nilai dengan bentuk bakunya pada titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyiapkan Bab 13. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 penanganan hasil turunan yang panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penyederhanaan yang salah demi bentuk pendek, sehingga hasilnya tidak lagi bernilai sama dengan bentuk asalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Turunan Invers dalam Persamaan Transenden</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai turunan invers untuk menganalisis persamaan yang memuat logaritma, arktangen, dan eksponen. Bentuk persamaan semacam itu jarang dapat diselesaikan secara eksplisit, sehingga yang ditetapkan adalah keberadaan jawaban, letaknya, dan kemiringan kurva di titik jawabannya.</p>

  <details>
  <summary><h3>A. Menetapkan keberadaan jawaban melalui kemonotonan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan bahwa sebuah persamaan transenden mempunyai tepat satu jawaban dengan memeriksa kemonotonan dan nilai di kedua ujung selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda fungsi di kedua ujung selang</li>
    <li>Kemonotonan sebagai jaminan ketunggalan jawaban</li>
    <li>Contoh persamaan x = e^{−x} yang mempunyai satu jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan jawaban ditetapkan oleh perubahan tanda fungsi pada sebuah selang, sedangkan ketunggalannya ditetapkan oleh kemonotonan fungsi pada selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi selisih kedua ruas, lalu periksa tandanya di kedua ujung selang, kemudian periksa turunannya untuk memastikan kemonotonan, misalnya f(x) = x − e^{−x} berubah tanda dari negatif ke positif pada [0, 1] dan naik tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x = e^{−x} mempunyai tepat satu jawaban sekitar 0,5671 karena f(x) = x − e^{−x} naik tegas dengan f(0) = −1 dan f(1) ≈ 0,632. Latihan: tunjukkan x = cos x mempunyai satu jawaban di [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode penghitungan jawaban secara rinci; metode Newton dan sekan sudah dibahas pada Buku 05 Bab 17 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 keberadaan dan ketunggalan jawaban persamaan transenden.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban tunggal hanya dari perubahan tanda, tanpa memeriksa kemonotonan yang menjamin ketunggalannya.</p>

  </details>

  <details>
  <summary><h3>B. Kemiringan kurva invers di titik jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kemiringan kurva invers di titik jawaban sebuah persamaan transenden dengan memakai rumus turunan invers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan rumus 1/f′(g(x)) pada titik jawaban</li>
    <li>Pembacaan kemiringan sebagai laju perubahan di sekitar jawaban</li>
    <li>Contoh kemiringan invers e^x di titik x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan kurva invers di titik jawaban adalah kebalikan kemiringan fungsi asal di titik pasangannya. Nilainya menunjukkan seberapa cepat perubahan kecil pada keluaran menggeser jawaban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik jawaban pada fungsi asal, lalu hitung turunan fungsi asal di titik itu, kemudian ambil kebalikannya, misalnya invers e^x mempunyai kemiringan 1/e^y = 1/x di titik x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invers e^x, yaitu ln x, berkemiringan 1 di x = 1 karena e^x berkemiringan e di titik pasangannya; invers arctan berkemiringan 1 + x² di titik x. Latihan: tentukan kemiringan invers fungsi x + e^x di titik jawaban x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai rumus invers yang sudah dibuktikan pada Bab 9; penurunan ulang rumus tidak dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi bahan tafsiran pada Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan kurva invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kemiringan fungsi asal tanpa membalikkannya, sehingga laju perubahannya terbalik arah.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan melalui fungsi invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan transenden dengan menerapkan fungsi invers pada kedua ruas, lalu memeriksa kesahihan jawabannya terhadap domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan ln pada kedua ruas persamaan eksponensial</li>
    <li>Penerapan arctan pada persamaan yang memuat tangen</li>
    <li>Contoh 2^{x} = 5 dan tan x = 3 dengan x di cabang utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian melalui invers adalah cara mengubah persamaan transenden menjadi bentuk aljabar dengan menerapkan fungsi invers pada kedua ruas. Cara ini hanya sah bila jawabannya berada di dalam selang cabang utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama isolasi bentuk transendennya, lalu terapkan invers yang sesuai pada kedua ruas, kemudian periksa jawabannya, misalnya 2^x = 5 memberi x = ln 5/ln 2 ≈ 2,3219.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2^x = 5 memberi x ≈ 2,3219, dan tan x = 3 pada cabang utama memberi x = arctan 3 ≈ 1,2490. Latihan: selesaikan e^{2x} = 7 dan arcsin x = 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian yang menuntut lebih dari satu cabang; jawaban pada cabang lain ditulis dengan menambahkan kelipatan periode dan tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai cabang utama Bab 8 dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.4 penyelesaian persamaan transenden melalui invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan invers tanpa memeriksa cabang, sehingga jawaban yang diperoleh berada di luar selang yang diminta.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir jawaban dan memeriksa ketelitiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jawaban persamaan transenden melalui beberapa langkah pendekatan, lalu melaporkan ketelitian taksirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyempitan selang melalui beberapa nilai uji</li>
    <li>Pelaporan jawaban beserta lebar selang pemeriksanya</li>
    <li>Contoh penaksiran jawaban x = cos x di [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran jawaban adalah nilai pendekatan yang diperoleh dengan menyempitkan selang. Ketelitiannya dinyatakan oleh lebar selang terakhir, bukan oleh banyaknya angka yang ditulis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua nilai yang tandanya berbeda, lalu sempitkan selang secara bertahap, kemudian laporkan jawaban beserta selangnya, misalnya x = cos x berjawaban di antara 0,73 dan 0,74.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x = cos x memberi f(0,73) ≈ 0,0156 dan f(0,74) ≈ −0,0009 sehingga jawabannya sekitar 0,7391 ± 0,0001. Latihan: taksir jawaban x = e^{−x} sampai lebar selang 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai penyempitan selang sederhana; penerapan metode Newton untuk ketelitian tinggi sudah dibahas pada Buku 05 Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemeriksaan tanda Subbab A dan menjadi bahan verifikasi Bab 21. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §2.1 penyempitan selang dan pelaporan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jawaban dengan banyak angka tanpa menyebut lebar selang, sehingga ketelitiannya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: persamaan dengan lebih dari satu jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan persamaan transenden yang mempunyai lebih dari satu jawaban, lalu menjelaskan mengapa kemonotonan tidak lagi menjamin ketunggalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh persamaan yang memotong dua kali karena fungsinya tidak monoton</li>
    <li>Penetapan jumlah jawaban melalui pemeriksaan tanda pada beberapa selang</li>
    <li>Contoh e^{−x} = x² yang mempunyai dua jawaban positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dengan lebih dari satu jawaban terjadi ketika fungsi selisihnya tidak monoton pada selang yang diperiksa. Pada keadaan itu setiap selang perubahan tanda harus diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kemonotonan fungsi selisih, lalu bila tidak monoton pecah selang pada titik stasionernya, kemudian periksa tanda di setiap penggal, misalnya e^{−x} = x² mempunyai dua jawaban positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x} = x² berjawaban sekitar 0,7035 dan tidak berjawaban negatif karena kedua ruas bertanda berbeda di sana. Latihan: tentukan jumlah jawaban ln x = x/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan jumlah jawaban; penghitungan setiap jawaban sampai ketelitian tinggi memakai alat bantu dan diserahkan ke Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyiapkan aplikasi pada Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 persamaan transenden dengan beberapa jawaban.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hanya ada satu jawaban karena grafiknya tampak memotong sekali pada jendela yang terlalu sempit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Implisit dalam Model Fisika dan Ekonomi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan besaran yang saling terikat persamaan seperti kurva indiferen dan lintasan, lalu menurunkannya secara implisit. Nilai tambahnya bukan pada rumus baru, melainkan pada pembacaan hasil: angka yang diperoleh selalu berarti perubahan satu besaran terhadap besaran lain sepanjang batasan yang dipegang tetap.</p>

  <details>
  <summary><h3>A. Kurva indiferen dan tingkat substitusi marginal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan kurva indiferen secara implisit, lalu menafsirkan hasilnya sebagai tingkat substitusi antara dua barang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum kurva indiferen xy = k atau x^a y^b = k</li>
    <li>Hasil dy/dx = −y/x yang menyatakan tingkat substitusi marginal</li>
    <li>Contoh kurva xy = 36 dengan tingkat substitusi di titik (6, 6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva indiferen adalah himpunan pasangan dua barang yang memberi tingkat kepuasan sama. Tingkat substitusi marginal adalah perubahan jumlah satu barang yang diperlukan untuk mengganti satu satuan barang lain tanpa mengubah kepuasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan persamaan kepuasan secara implisit, lalu selesaikan dy/dx, kemudian tafsirkan hasilnya sebagai perbandingan, misalnya xy = 36 memberi y + x y′ = 0 sehingga y′ = −y/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada xy = 36 di titik (6, 6) tingkat substitusinya −1, dan di titik (3, 12) menjadi −4, artinya penggantian menjadi makin mahal. Latihan: tentukan tingkat substitusi x²y = 32 di titik (4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi manfaat secara umum atau syarat keseimbangan konsumen; kedua hal itu berada di luar cakupan dan hanya bentuk kurvanya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi bahan perbandingan Subbab B. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 11 tingkat substitusi marginal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kemiringan negatif sebagai pengurangan kepuasan, padahal tanda negatif itu hanya menandakan arah penggantian antara dua barang.</p>

  </details>

  <details>
  <summary><h3>B. Isokuan dan tingkat substitusi teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan isokuan produksi secara implisit, lalu menafsirkan hasilnya sebagai tingkat pertukaran dua masukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk isokuan seperti K L = c atau K^{0,5} L^{0,5} = q</li>
    <li>Hasil dK/dL yang menyatakan pertukaran tenaga kerja dengan modal</li>
    <li>Contoh isokuan K L = 100 di titik (10, 10) dan (5, 20)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isokuan adalah himpunan pasangan masukan produksi yang menghasilkan keluaran sama. Tingkat substitusi teknis adalah perubahan jumlah satu masukan yang diperlukan untuk mengganti satu satuan masukan lain tanpa mengubah keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan persamaan isokuan secara implisit dengan masukan kedua sebagai peubah terikat, lalu selesaikan turunannya, kemudian tafsirkan, misalnya K L = 100 memberi K′ = −K/L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K L = 100 di titik (10, 10) tingkat pertukarannya −1, sedangkan di (5, 20) menjadi −4. Latihan: tentukan tingkat pertukaran isokuan K^{0,5} L^{0,5} = 10 di titik (4, 25).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peminimuman biaya produksi yang sudah menjadi isi Buku 05 Bab 15; di sini hanya bentuk kurvanya yang diturunkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola Subbab A dan menjadi bahan pemeriksaan Subbab C. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 11 isokuan dan tingkat substitusi teknis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran peubah terikat tanpa mengganti tanda hasil, sehingga tafsiran pertukarannya menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan partikel dan garis singgungnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan garis singgung lintasan yang dinyatakan secara implisit, lalu menafsirkannya sebagai arah gerak partikel di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk lintasan seperti x² + 4y² = 16 atau x² − y² = 4</li>
    <li>Penentuan kemiringan dan arah gerak di satu titik</li>
    <li>Contoh lintasan elips di titik (2, √3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan implisit adalah kurva yang dilalui partikel dan dinyatakan sebagai persamaan yang mengikat kedua koordinat. Garis singgungnya menunjukkan arah gerak sesaat di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dy/dx secara implisit, lalu tentukan nilainya di titik yang dibahas, kemudian tuliskan garis singgungnya, misalnya x² + 4y² = 16 memberi y′ = −x/(4y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + 4y² = 16 di titik (2, √3) kemiringannya −1/(2√3) ≈ −0,2887, sehingga garis singgungnya y − √3 = −0,2887(x − 2). Latihan: tentukan garis singgung x² − y² = 4 di titik (3, √5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecepatan dan percepatan sebagai turunan terhadap waktu; parameter waktu tidak dipakai karena persamaan di sini hanya mengikat kedua koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai garis singgung Bab 3 Subbab D dan menjadi bahan tafsiran Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 garis singgung lintasan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kemiringan garis singgung sebagai kecepatan, padahal kemiringan hanya menunjukkan arah lintasan, bukan besar kecepatan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil turunan sebagai laju penggantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil turunan implisit pada model sebagai laju penggantian, lalu menuliskannya dalam kalimat bidang asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penafsiran: hasil turunan dibaca sebagai per satuan peubah bebas</li>
    <li>Pemeriksaan tanda dan besaran hasil pada dua titik berbeda</li>
    <li>Contoh kalimat tafsiran pada kurva indiferen dan pada lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju penggantian adalah banyaknya perubahan peubah terikat untuk setiap satu satuan perubahan peubah bebas sepanjang batasan tetap dipegang. Nilai turunan implisit selalu dibaca dengan cara ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut batasan yang dipegang tetap, lalu sebut peubah bebasnya, kemudian nyatakan hasilnya sebagai perbandingan, misalnya pada xy = 36 di titik (3, 12) setiap tambahan satu unit x menuntut pengurangan empat unit y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lintasan x² + 4y² = 16 di titik (2, √3) setiap tambahan kecil x menurunkan y sebesar 0,2887 kali tambahan itu. Latihan: tuliskan kalimat tafsiran untuk isokuan K L = 100 di titik (5, 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penafsiran untuk perubahan besar; turunan hanya sah untuk perubahan kecil, dan hampiran untuk perubahan besar memerlukan bahan Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsiran Subbab A sampai C dan menjadi bahan laporan pada Bab 20. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 tafsiran laju pada persamaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil turunan sebagai perbandingan jumlah total, padahal nilainya berlaku untuk perubahan kecil di satu titik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: model yang berlaku hanya pada sebagian kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan model implisit yang hanya bermakna pada sebagian kurvanya, lalu menetapkan batas keberlakuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kurva indiferen yang hanya bermakna untuk x > 0 dan y > 0</li>
    <li>Contoh lintasan yang hanya berlaku sampai titik tertentu</li>
    <li>Penetapan batas sebagai bagian dari laporan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas keberlakuan model adalah bagian kurva tempat model masih bermakna dalam bidang asalnya. Di luar bagian itu persamaannya tetap dapat diturunkan, tetapi hasilnya tidak lagi dapat ditafsirkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas bidang, misalnya jumlah barang tidak negatif, lalu periksa bagian kurva yang masih masuk batas itu, kemudian nyatakan batasnya pada laporan, misalnya xy = 36 hanya bermakna untuk x > 0 dan y > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva xy = 36 tetap terdefinisi untuk x negatif, tetapi tafsiran ekonominya hilang di sana, sedangkan lintasan x² + 4y² = 16 hanya berlaku sampai titik (±4, 0). Latihan: tetapkan batas keberlakuan model K L = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan batas; pemilihan model yang lebih sesuai menuntut pengetahuan bidang dan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menjadi bekal laporan Bab 20. Sumber: Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill (2005), Bab 11 batas keberlakuan model ekonomi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan model di luar batas keberlakuannya, sehingga hasilnya secara matematis benar tetapi tidak dapat ditafsirkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kekonkavan dan Titik Belok pada Kurva Implisit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung turunan kedua persamaan implisit untuk menguji kecekungan dan menemukan titik belok kurva. Pada kurva implisit, kecekungan tidak selalu seragam sebagaimana pada grafik fungsi, sehingga pembacaan hasil turunan kedua harus dibatasi pada satu cabang.</p>

  <details>
  <summary><h3>A. Kecekungan per cabang pada kurva implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kecekungan kurva implisit pada setiap cabangnya dengan memeriksa tanda turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan pemeriksaan kecekungan pada satu cabang</li>
    <li>Tanda d²y/dx² sebagai penentu arah lengkung cabang</li>
    <li>Contoh lingkaran yang cekung ke bawah pada cabang atas dan ke atas pada cabang bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecekungan cabang adalah arah lengkung kurva pada satu cabangnya. Karena cabang atas dan cabang bawah dapat melengkung ke arah berlawanan, kecekungannya harus dinyatakan per cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu cabang melalui titik uji, lalu hitung d²y/dx² pada cabang itu, kemudian tentukan tandanya, misalnya x² + y² = 25 memberi y″ = −25/y³ yang negatif pada cabang atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 cabang atas cekung ke bawah karena y″ < 0, sedangkan cabang bawah cekung ke atas karena y″ > 0. Latihan: tentukan kecekungan x² + 4y² = 16 pada kedua cabangnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pengertian kecekungan fungsi yang sudah dibahas pada Buku 06 Bab 4; di sini pengertian itu diterapkan per cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan kedua Bab 4 Subbab B dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kecekungan kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut satu kurva cekung ke atas secara keseluruhan, padahal kedua cabangnya melengkung ke arah berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Menemukan titik belok melalui turunan kedua implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik belok kurva implisit dengan menyelesaikan d²y/dx² = 0 dan memeriksa perubahan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian d²y/dx² = 0 setelah penggantian y′</li>
    <li>Pemeriksaan perpindahan tanda di sekitar calon titik belok</li>
    <li>Contoh kurva x² − y² = 4 yang tidak mempunyai titik belok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik belok kurva implisit adalah titik tempat kecekungan berganti dari satu arah ke arah lain. Calonnya diperoleh dari d²y/dx² = 0, tetapi baru sah setelah tandanya berganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung y″ dan ganti y′ dengan hasil sebelumnya, lalu selesaikan y″ = 0, kemudian periksa tanda di kedua sisinya, misalnya x² − y² = 4 memberi y″ = −4/y³ yang tidak pernah nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva x² − y² = 4 tidak mempunyai titik belok karena y″ tidak pernah nol, sedangkan kurva y² = x³ mempunyai perubahan kecekungan di kedua cabangnya. Latihan: cari titik belok pada x² + y² = 25 bila ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada kurva yang dapat diselesaikan; kurva yang tidak dapat diselesaikan diperiksa melalui titik terpilih seperti pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 6 Subbab A untuk membedakan titik belok dari titik singular. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 titik belok pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik singular sebagai titik belok, padahal di titik singular kurva dapat berbalik tanpa melewati arah yang berlawanan.</p>

  </details>

  <details>
  <summary><h3>C. Kekonkavan pada elips dan hiperbola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kecekungan elips dan hiperbola pada setiap kuadran, lalu menjelaskan perbedaan bentuk keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elips yang cekung ke bawah pada cabang atas dan cekung ke atas pada cabang bawah</li>
    <li>Hiperbola yang kecekungannya berganti antar cabang</li>
    <li>Contoh x²/16 + y²/9 = 1 dan x²/16 − y²/9 = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elips adalah kurva tertutup yang kedua cabangnya melengkung ke arah berlawanan, sedangkan hiperbola terdiri atas dua cabang terpisah yang masing-masing melengkung menjauhi pusatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan y sebagai akar, lalu hitung y″ pada setiap cabang, kemudian tetapkan tandanya, misalnya x²/16 + y²/9 = 1 memberi cabang atas cekung ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x²/16 + y²/9 = 1 cabang atas cekung ke bawah dan cabang bawah cekung ke atas, sedangkan pada x²/16 − y²/9 = 1 cabang kanan cekung ke kanan. Latihan: tentukan kecekungan cabang kanan hiperbola x²/9 − y²/16 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pembahasan irisan kerucut yang sudah ada pada Buku 02 Bab 11; di sini hanya kecekungannya yang ditetapkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi contoh baku pada Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kecekungan pada irisan kerucut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kecekungan elips dan hiperbola karena persamaannya mirip, padahal bentuk keduanya sangat berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan kecekungan melalui titik terpilih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kecekungan kurva implisit yang tidak dapat diselesaikan dengan menghitung turunan kedua di beberapa titik terpilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik pada kurva melalui pencarian jawaban numerik</li>
    <li>Penghitungan d²y/dx² di titik terpilih beserta tandanya</li>
    <li>Contoh pemeriksaan pada x³ + y³ = 6xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan melalui titik terpilih adalah cara menetapkan kecekungan tanpa bentuk eksplisit, yaitu dengan menghitung turunan kedua di beberapa titik pada kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik yang memenuhi relasi, lalu hitung y′ lalu y″ di titik itu, kemudian catat tandanya, misalnya pada x³ + y³ = 6xy di titik (3, 3) diperoleh tanda tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x³ + y³ = 6xy di titik (3, 3) diperoleh y′ = −1 dan y″ bernilai negatif, sehingga kurva di sekitar titik itu cekung ke bawah. Latihan: periksa kecekungan relasi itu di titik (0, 0) dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin kecekungan di seluruh kurva dari beberapa titik; kesimpulannya dibatasi pada sekitar titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola audit Bab 7 Subbab D dan menjadi bahan laporan Bab 21. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 3 pemeriksaan turunan kedua pada titik terpilih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi tanda di satu titik menjadi tanda di seluruh kurva, padahal kecekungan dapat berganti di tempat lain.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kecekungan di sekitar titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kecekungan di titik singular tidak dapat ditetapkan dari rumus, lalu memakai pemeriksaan bentuk untuk menetapkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan rumus y″ di titik singular karena penyebutnya nol</li>
    <li>Pemeriksaan bentuk melalui cabang di kedua sisi titik</li>
    <li>Contoh y² = x³ di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecekungan di titik singular tidak dapat dibaca dari rumus karena turunan keduanya tidak terdefinisi di sana. Penetapannya memerlukan pemeriksaan bentuk cabang di sekitar titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan titik itu singular, lalu selesaikan cabangnya di kedua sisi, kemudian periksa arah lengkungnya, misalnya y² = x³ memberi cabang y = ±x^{3/2} yang keduanya cekung menjauhi sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y² = x³ di titik asal kedua cabang melengkung ke arah yang sama sehingga bentuknya runcing, bukan berbelok. Latihan: periksa kecekungan di sekitar titik asal pada y² = x²(1 − x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemeriksaan bentuk; penggolongan bentuk titik singular sudah ditetapkan pada Bab 6 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyatukan Bab 4 dengan Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kecekungan di sekitar titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kecekungan di titik singular dengan memasukkan nilai yang sangat kecil, sehingga hasilnya hanya derau hitungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Turunan Implisit melalui Turunan Parsial</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan rumus dy/dx = −(Fx/Fy) sebagai jalan pintas untuk persamaan F(x, y) = 0, dengan mendefinisikan turunan parsial Fx dan Fy secara lokal di bawah syarat F terturunkan secara sinambung dan Fy tidak nol. Pembuktian penuh rumus itu menjadi milik Buku 16 Bab 10, sehingga di sini rumus diterima sebagai pratinjau dan dipakai dengan hati-hati.</p>

  <details>
  <summary><h3>A. Turunan parsial sebagai turunan dengan satu peubah ditahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Fx dan Fy dari sebuah fungsi dua peubah dengan menahan peubah lainnya, lalu membedakannya dari turunan biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian Fx: turunkan terhadap x sambil menahan y</li>
    <li>Pengertian Fy: turunkan terhadap y sambil menahan x</li>
    <li>Contoh F(x, y) = x² + y² − 25 yang memberi Fx = 2x dan Fy = 2y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial adalah turunan fungsi dua peubah terhadap satu peubah sementara peubah lain dianggap tetap. Fx adalah turunan terhadap x, dan Fy adalah turunan terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih peubah yang diturunkan, lalu perlakukan peubah lain sebagai tetapan, kemudian turunkan seperti biasa, misalnya F = x² + y² − 25 memberi Fx = 2x dan Fy = 2y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F(x, y) = x²y + y³ memberi Fx = 2xy dan Fy = x² + 3y², sehingga di titik (1, 2) nilainya Fx = 4 dan Fy = 13. Latihan: hitung Fx dan Fy dari F(x, y) = x³y² − y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai turunan parsial sebagai alat hitung; definisi formal, sifat, dan pembuktiannya menjadi isi Buku 16 Bab 10 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan turunan Buku 04 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial tingkat pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap x tetapi tetap menyertakan faktor dy/dx, sehingga hasilnya bukan turunan parsial melainkan turunan total.</p>

  </details>

  <details>
  <summary><h3>B. Rumus dy/dx = −Fx/Fy dan syaratnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus dy/dx = −Fx/Fy pada persamaan F(x, y) = 0, lalu memeriksa bahwa syarat Fy ≠ 0 terpenuhi sebelum rumus dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk rumus dan letak tanda negatifnya</li>
    <li>Syarat Fy ≠ 0 sebagai syarat keberlakuan</li>
    <li>Contoh x² + y² = 25 yang memberi dy/dx = −x/y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan implisit melalui turunan parsial adalah dy/dx = −Fx/Fy untuk persamaan F(x, y) = 0. Rumus ini hanya berlaku bila Fy tidak nol, yaitu ketika kurvanya tidak bergaris singgung tegak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun F sebagai selisih kedua ruas, lalu hitung Fx dan Fy, kemudian periksa Fy ≠ 0 dan hitung hasilnya, misalnya F = x² + y² − 25 memberi dy/dx = −2x/2y = −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 rumus memberi −x/y sehingga di titik (3, 4) nilainya −0,75, sama dengan hasil penurunan langsung. Latihan: pakai rumus itu pada x³ + y³ = 9 di titik (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh rumus ini, termasuk alasan tanda negatifnya, berada pada Buku 16 Bab 10; di sini rumus diterima dan dipakai dengan syarat yang sudah disebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pemeriksa cepat bagi Bab 1 sampai Bab 5. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 rumus turunan implisit melalui turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada rumus, sehingga tanda kemiringan selalu berlawanan dengan yang sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan hasil dengan penurunan langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil rumus turunan parsial dengan hasil penurunan langsung, lalu menjelaskan mengapa keduanya harus sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan bentuk hasil pada dua persamaan berbeda</li>
    <li>Alasan kesamaan: keduanya menurunkan relasi yang sama</li>
    <li>Contoh perbandingan pada x²y + y³ = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan hasil adalah keadaan ketika rumus turunan parsial dan penurunan langsung memberi bentuk yang sama setelah penyederhanaan. Kesamaan itu harus terjadi karena keduanya menurunkan relasi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan penurunan langsung, lalu hitung dengan rumus Fx dan Fy, kemudian bandingkan bentuknya, misalnya x²y + y³ = 8 memberi −2xy/(x² + 3y²) pada kedua cara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x²y + y³ = 8 penurunan langsung dan rumus turunan parsial sama-sama memberi −2xy/(x² + 3y²). Latihan: bandingkan kedua cara pada x² + xy = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keadaan ketika kedua hasil tampak berbeda karena belum disederhanakan; perbandingan dilakukan setelah penyederhanaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil Bab 5 Subbab D dan menjadi jembatan ke Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 perbandingan dua cara turunan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rumus turunan parsial salah karena bentuknya berbeda, padahal perbedaannya hanya pada penyederhanaan yang belum dilakukan.</p>

  </details>

  <details>
  <summary><h3>D. Rumus turunan parsial untuk turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai turunan parsial untuk memeriksa hasil turunan kedua secara cepat, lalu menjelaskan batas pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda turunan kedua melalui Fx, Fy, dan turunan lanjutnya</li>
    <li>Batas pemakaian: hanya sebagai pemeriksaan, bukan pengganti penurunan penuh</li>
    <li>Contoh pemeriksaan pada x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan turunan kedua melalui turunan parsial adalah cara memastikan tanda d²y/dx² tanpa menurunkan seluruh bentuk. Caranya memakai turunan parsial orde kedua dari F dan hasil dy/dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Fx, Fy, dan turunan parsial orde kedua yang diperlukan, lalu susun tanda d²y/dx², kemudian bandingkan dengan hasil penurunan penuh, misalnya x² + y² = 25 memberi tanda negatif pada cabang atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di titik (3, 4) pemeriksaan itu memberi tanda negatif, sesuai dengan y″ = −25/64. Latihan: periksa tanda turunan kedua x²y + y³ = 8 di titik (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus turunan kedua secara penuh melalui turunan parsial; yang dipakai hanya pemeriksaan tanda, dan penurunannya menjadi bahan Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab D dan menjadi alat pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 pemeriksaan turunan kedua melalui turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pemeriksaan tanda sebagai nilai turunan kedua, sehingga angkanya tidak pernah cocok dengan hasil penurunan penuh.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: Fy = 0 dan hubungannya dengan garis singgung tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa rumus turunan parsial gagal ketika Fy = 0, lalu menghubungkan keadaan itu dengan garis singgung tegak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut Fy = 0 yang membuat rumus tidak terdefinisi</li>
    <li>Hubungan Fy = 0 dengan garis singgung tegak pada kurva</li>
    <li>Contoh x² + y² = 25 di titik (0, ±5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan Fy = 0 menandakan bahwa rumus turunan parsial tidak dapat dipakai. Secara geometri keadaan itu berpadanan dengan garis singgung tegak, sehingga kemiringannya memang tidak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Fy, lalu cari titik pada kurva yang membuatnya nol, kemudian tetapkan bahwa di titik itu garis singgungnya tegak, misalnya x² + y² = 25 memberi Fy = 2y yang nol di y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 titik (0, 5) dan (0, −5) membuat Fy = 0 sehingga rumus gagal dan garis singgungnya tegak. Latihan: cari titik dengan Fy = 0 pada x² + 4y² = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keadaan Fx = Fy = 0 yang menandakan titik singular; keadaan itu sudah dibahas pada Bab 6 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung Bab 3 Subbab A dengan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 keadaan ketika Fy nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus meskipun Fy = 0, sehingga hasilnya berupa pembagian oleh nol yang ditulis sebagai bilangan biasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Identitas Implisit dan Pembuktian Sifat Fungsi Invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai diferensiasi implisit untuk membuktikan identitas dan sifat invers tanpa menuliskan invers secara eksplisit. Caranya tetap dan sederhana: turunkan kedua ruas identitas, lalu periksa apakah hasilnya berupa pernyataan benar atau nol.</p>

  <details>
  <summary><h3>A. Membuktikan identitas dengan penurunan kedua ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sebuah identitas dengan menurunkan kedua ruasnya, lalu memeriksa apakah hasilnya menjadi pernyataan yang selalu benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah baku: turunkan kedua ruas, sederhanakan, periksa kesamaan</li>
    <li>Pemeriksaan tambahan di satu titik untuk menutup kemungkinan selisih tetapan</li>
    <li>Contoh arcsin x + arccos x = π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian melalui penurunan adalah cara memastikan dua bentuk selalu bernilai sama dengan menurunkan keduanya. Bila turunannya sama, kedua bentuk hanya mungkin berbeda oleh tetapan, dan tetapan itu ditetapkan dengan satu titik uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan ruas kiri dan kanan, lalu periksa apakah hasilnya sama, kemudian tetapkan tetapan melalui satu titik uji, misalnya arcsin x + arccos x memberi 1/√(1 − x²) − 1/√(1 − x²) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena turunan arcsin x + arccos x nol, jumlahnya tetapan, dan di x = 0 nilainya π/2 sehingga identitasnya terbukti. Latihan: buktikan arctan x + arctan(1/x) = π/2 untuk x > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas identitas yang ruasnya tidak terturunkan pada sebagian domain; identitas semacam itu diperiksa per penggal seperti pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan Bab 10 dan menjadi pola Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 pembuktian identitas invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua bentuk sama hanya karena turunannya sama, padahal keduanya masih dapat berbeda tetapan.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan rumus turunan invers tanpa bentuk eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus turunan invers dengan memakai persamaan f(g(x)) = x dan turunan implisit, lalu menuliskan langkah pembuktiannya secara utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pembuktian: turunkan f(g(x)) = x secara implisit</li>
    <li>Penyelesaian g′(x) dari persamaan hasil penurunan</li>
    <li>Contoh pembuktian untuk f(x) = x³ + x yang sulit dibalik secara eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian tanpa bentuk eksplisit adalah cara menetapkan rumus turunan invers walaupun inversnya tidak dapat ditulis sebagai rumus sederhana. Caranya memakai persamaan f(g(x)) = x dan menurunkannya secara implisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan f(g(x)) = x, lalu turunkan kedua ruas, kemudian selesaikan g′(x), misalnya f(x) = x³ + x memberi (3g(x)² + 1)g′(x) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x³ + x diperoleh g′(x) = 1/(3g(x)² + 1), dan di x = 2 dengan g(2) = 1 hasilnya 1/4. Latihan: buktikan rumus turunan invers f(x) = x⁵ + x³ di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pembuktian rumus umum yang sudah dikerjakan pada Bab 9; di sini langkahnya dinyatakan utuh sebagai pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan menjadi contoh penerapan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 pembuktian rumus turunan invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus tanpa menunjukkan langkah penurunannya, sehingga pembaca tidak dapat memeriksa keberlakuannya.</p>

  </details>

  <details>
  <summary><h3>C. Sifat kemiringan pada fungsi naik dan turun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa invers fungsi naik tegas juga naik tegas, lalu memakai sifat itu untuk menetapkan tanda turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan sifat: bila f naik tegas maka f⁻¹ naik tegas</li>
    <li>Akibatnya turunan invers bernilai positif</li>
    <li>Contoh f(x) = x³ + x yang naik tegas di seluruh garis bilangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat kemonotonan invers adalah pernyataan bahwa arah fungsi terbawa oleh inversnya. Bila f naik tegas, maka f⁻¹ juga naik tegas, sehingga turunannya tidak pernah negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kemonotonan f melalui tanda f′, lalu simpulkan kemonotonan inversnya, kemudian periksa tanda g′ dari rumus 1/f′(g(x)), misalnya f(x) = x³ + x naik tegas sehingga inversnya juga naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ + x naik tegas karena f′(x) = 3x² + 1 > 0, sehingga g′(x) = 1/(3g(x)² + 1) selalu positif. Latihan: tentukan arah invers f(x) = x + e^x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat itu melalui definisi limit; buktinya cukup melalui tanda turunan, dan pembuktian formal yang lebih ketat menjadi bahan Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi bahan pemeriksaan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 kemonotonan fungsi invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan invers fungsi naik dapat turun di sebagian domain, padahal arahnya selalu terbawa.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa identitas melalui titik uji dan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa identitas yang telah dibuktikan dengan titik uji dan grafik, lalu menjelaskan batas pemeriksaan semacam itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan numerik di beberapa titik sebagai penunjang</li>
    <li>Pembacaan grafik dua ruas identitas sebagai penunjang</li>
    <li>Contoh pemeriksaan arctan x + arctan(1/x) di x = 1 dan x = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan identitas adalah kegiatan memastikan hasil pembuktian melalui bilangan dan gambar. Pemeriksaan ini menunjang, tetapi tidak menggantikan pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua ruas di beberapa titik, lalu gambar kedua ruas pada satu bidang, kemudian simpulkan kesesuaiannya, misalnya arctan 1 + arctan 1 = π/2 ≈ 1,5708.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan 2 + arctan 0,5 ≈ 1,1071 + 0,4636 = 1,5707, sesuai dengan π/2 sampai pembulatan. Latihan: periksa arcsin 0,6 + arccos 0,6 di dua titik berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini hanya menunjang; identitas yang berlaku di seluruh domain tetap harus dibuktikan melalui penurunan pada Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi kebiasaan yang dipakai pada Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 pemeriksaan numerik identitas invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan identitas benar hanya karena cocok di dua titik, padahal dua titik tidak menjamin kesamaan di seluruh domain.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: identitas yang hanya berlaku pada sebagian domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan identitas yang berubah bentuk pada penggal domain yang berbeda, lalu menuliskan bentuknya per penggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh arctan x + arctan(1/x) yang bernilai π/2 untuk x > 0 dan −π/2 untuk x < 0</li>
    <li>Pemeriksaan per penggal melalui titik uji di setiap sisi</li>
    <li>Contoh arcsin(sin x) yang berbentuk x hanya pada satu selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas berpenggal adalah identitas yang bentuknya berbeda pada penggal domain yang berbeda. Bentuknya ditetapkan per penggal, dan setiap penggal diperiksa sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik tempat bentuk identitas berubah, lalu periksa satu titik di setiap penggal, kemudian tuliskan bentuknya per penggal, misalnya arctan x + arctan(1/x) bernilai π/2 untuk x > 0 dan −π/2 untuk x < 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(sin x) bernilai x pada [−π/2, π/2], tetapi bernilai π − x pada [π/2, 3π/2]. Latihan: tuliskan bentuk arccos(cos x) pada dua penggal pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada dua penggal; identitas dengan lebih banyak penggal diperiksa dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menegaskan pentingnya menyebut domain. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 identitas invers yang bergantung pada cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan identitas tanpa syarat, sehingga bentuk yang salah dipakai di penggal lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum Diferensiasi Implisit dan Turunan Invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan lazim seperti lupa menurunkan faktor peubah kedua dan salah memilih cabang invers. Setiap kesalahan dibahas sebagai kebiasaan kerja yang dapat dicegah dengan satu pemeriksaan tertentu, bukan sebagai kecelakaan yang sulit dilacak.</p>

  <details>
  <summary><h3>A. Lupa menyertakan faktor dy/dx dan cara mendeteksinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kekurangan faktor dy/dx pada hasil penurunan dengan memeriksa jumlah suku yang memuat peubah terikat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: persamaan hasil penurunan tidak memuat dy/dx sama sekali</li>
    <li>Penyebab: peubah terikat diperlakukan sebagai tetapan</li>
    <li>Contoh penurunan x² + y² = 25 yang keliru menjadi 2x + 2y = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor yang hilang adalah faktor dy/dx yang seharusnya muncul setiap kali fungsi yang memuat y diturunkan terhadap x. Tanpa faktor itu, persamaan hasilnya tidak dapat diselesaikan untuk kemiringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung banyaknya suku yang memuat y pada persamaan asal, lalu pastikan setiap suku itu menyumbang satu faktor dy/dx, kemudian periksa hasilnya, misalnya x² + y² = 25 harus memberi 2x + 2y·dy/dx = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan x² + y² = 25 yang menghasilkan 2x + 2y = 0 langsung ketahuan keliru karena tidak ada faktor dy/dx. Latihan: periksa hasil penurunan x³ + xy = 4 dan tandai suku yang kurang faktornya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang alasan aturan rantai yang sudah dibahas pada Buku 04 Bab 3; di sini yang dibahas cara mendeteksi kekurangannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi butir pertama daftar periksa Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kekeliruan lazim pada diferensiasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persamaan hasil penurunan yang tidak memuat dy/dx, sehingga jawabannya hanya memberi satu titik, bukan kemiringan.</p>

  </details>

  <details>
  <summary><h3>B. Salah memilih cabang invers dan akibatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan akibat salah memilih cabang invers, lalu memakai pemeriksaan selang untuk mencegahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: nilai invers berada di luar selang cabang utama</li>
    <li>Penyebab: rumus dibalik tanpa memeriksa selang</li>
    <li>Contoh arccos(−0,5) yang dijawab −π/3 padahal seharusnya 2π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Salah cabang adalah keadaan ketika nilai invers diambil dari selang yang bukan cabang utamanya. Akibatnya nilainya benar sebagai sudut, tetapi salah sebagai nilai fungsi invers.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai sudut yang mungkin, lalu periksa mana yang berada di selang cabang utama, kemudian ambil nilai itu, misalnya arccos(−0,5) harus 2π/3 karena −π/3 berada di luar [0, π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arccos(−0,5) = 2π/3 ≈ 2,0944, bukan −π/3, dan arcsin(−0,5) = −π/6, bukan 7π/6. Latihan: tentukan arctan(−1) pada cabang utama dan jelaskan pilihan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemilihan cabang utama; pemakaian cabang lain yang disengaja tetap sah asal disebutkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai cabang utama Bab 8 dan menjadi butir kedua daftar periksa Subbab E. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 kekeliruan pemilihan cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab nilai invers dari kuadran yang salah, sehingga hasilnya menyimpang sebesar satu periode.</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan peubah terikat sebagai tetapan pada suku campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan pada suku campuran yang diturunkan seolah-olah salah satu peubahnya tetapan, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: suku campuran memberi turunan yang jauh lebih sederhana daripada seharusnya</li>
    <li>Penyebab: aturan hasil kali tidak dipakai</li>
    <li>Contoh penurunan xy yang keliru menjadi y saja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan suku campuran terjadi ketika suku berbentuk perkalian dua peubah diturunkan dengan memperlakukan salah satunya sebagai tetapan. Akibatnya satu suku hilang dan hasilnya tidak lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai semua suku campuran pada persamaan, lalu turunkan masing-masing dengan aturan hasil kali, kemudian periksa jumlah sukunya, misalnya xy harus memberi y + x y′.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan x² + xy = 6 yang keliru memberi 2x + y = 0, padahal seharusnya 2x + y + x y′ = 0. Latihan: perbaiki penurunan x y² + y = 3 yang menghasilkan 2xy + 1 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang aturan hasil kali Buku 04 Bab 5; yang ditambahkan hanya cara mengenali gejalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab A dan menjadi butir ketiga daftar periksa Subbab E. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 kekeliruan pada suku campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persamaan yang kehilangan satu suku, sehingga hasilnya tampak rapi tetapi salah seluruhnya.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap turunan implisit menghasilkan fungsi tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa hasil turunan implisit selalu bergantung pada cabang, lalu memakai titik uji untuk menetapkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: hasil turunan dipakai tanpa menyebut titik atau cabang</li>
    <li>Penyebab: kurva implisit umumnya bercabang</li>
    <li>Contoh kemiringan lingkaran di x = 3 yang berbeda tanda pada dua cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggapan fungsi tunggal adalah kebiasaan memperlakukan hasil turunan implisit sebagai satu rumus yang berlaku sama di seluruh kurva. Pada kurva bercabang rumus yang sama memberi tanda berbeda di cabang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan cabang melalui titik uji, lalu hitung kemiringan pada cabang itu, kemudian sebut cabangnya pada hasil, misalnya di x = 3 kemiringan lingkaran −0,75 pada cabang atas dan 0,75 pada cabang bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di x = 3 terdapat dua kemiringan berbeda, yaitu −0,75 dan 0,75, sehingga jawaban tanpa sebutan cabang tidak lengkap. Latihan: sebutkan kedua kemiringan pada x = 4 untuk kurva x² + y² = 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan cabang melalui titik uji; pembahasan tuntas cabang menjadi isi Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan menjadi butir keempat daftar periksa Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 kemiringan pada kurva bercabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu kemiringan untuk satu nilai x, padahal di x itu kurva dapat mempunyai dua titik dengan kemiringan berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa dan latihan menemukan kesalahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa lima butir sebelum hasil penurunan dipakai, lalu memakainya untuk menemukan kesalahan pada pekerjaan orang lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima butir periksa: faktor dy/dx, cabang, suku campuran, domain, dan tanda</li>
    <li>Latihan menemukan kesalahan pada lembar kerja yang sengaja dibuat salah</li>
    <li>Pencatatan kesalahan yang paling sering muncul pada pekerjaan sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir adalah rangkaian lima pertanyaan yang dijawab sebelum hasil penurunan dipakai. Setiap butir merujuk satu kesalahan lazim yang sudah dibahas pada subbab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jawab kelima butir secara tertulis, lalu cocokkan dengan hasil penurunan, kemudian perbaiki ketidakcocokan yang ditemukan, misalnya butir domain menuntut penyebutan |x| < 1 pada arcsin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil turunan arcsin(x²) lolos daftar periksa bila memuat faktor dy/dx yang lengkap, domain |x| < 1, dan tanda yang sesuai. Latihan: temukan tiga kesalahan pada lembar kerja yang memuat penurunan x² + y² = 25 menjadi 2x + 2y = 0 dan arccos(−0,5) = −π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada kesalahan diferensiasi; kesalahan aritmetika dasar tidak dibahas karena sudah menjadi bahan Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi bekal pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 daftar kekeliruan dan pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan daftar periksa secara lisan tanpa menuliskan jawaban, sehingga butir yang terlewat tidak pernah ketahuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku invers di batas domainnya, termasuk asimtot yang mewarisi perilaku ujung fungsi asal. Karena invers diperoleh dengan menukar peran masukan dan keluaran, jenis asimtot pun bertukar: asimtot datar menjadi tegak, dan sebaliknya.</p>

  <details>
  <summary><h3>A. Pertukaran asimtot antara fungsi dan inversnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa asimtot datar fungsi menjadi asimtot tegak pada inversnya, lalu memakainya untuk menentukan asimtot invers tanpa rumus eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pertukaran: asimtot datar y = c menjadi asimtot tegak x = c</li>
    <li>Aturan pertukaran arah sebaliknya: asimtot tegak x = a menjadi asimtot datar y = a</li>
    <li>Contoh f(x) = e^x dan inversnya ln x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertukaran asimtot adalah akibat pertukaran peran peubah pada pencerminan terhadap garis y = x. Garis mendatar menjadi garis tegak, dan garis tegak menjadi garis mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat asimtot fungsi asal, lalu tukar jenisnya dan tukar nilai tetapannya, kemudian periksa pada grafik inversnya, misalnya e^x berasimtot datar y = 0 sehingga ln x berasimtot tegak x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x berasimtot tegak x = 0 dan datar y = 0, dan inversnya juga 1/x sehingga asimtotnya sama; f(x) = e^x memberi ln x dengan asimtot tegak x = 0. Latihan: tentukan asimtot invers f(x) = 1/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas asimtot miring secara rinci; asimtot miring fungsi rasional sudah dibahas pada Buku 06 Bab 7 dan pada inversnya hanya bertukar jenis dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai asimtot Buku 06 Bab 6 dan Bab 8, lalu menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 asimtot fungsi invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar nilai asimtot tanpa menukar jenisnya, sehingga invers fungsi eksponensial dikira berasimtot datar juga.</p>

  </details>

  <details>
  <summary><h3>B. Perilaku invers di titik ujung domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan perilaku invers di titik ujung domainnya, lalu menjelaskan mengapa di sana turunannya tidak berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ujung domain fungsi asal menjadi titik ujung daerah hasil invers</li>
    <li>Turunan invers yang menuju tak hingga di titik ujung itu</li>
    <li>Contoh f(x) = x² pada [0, ∞) dan inversnya √x di x = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ujung domain adalah batas tempat fungsi berhenti terdefinisi. Pada inversnya, titik itu menjadi batas daerah hasil, dan turunannya di sana tidak berhingga karena kemiringan asal bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik ujung domain fungsi asal, lalu periksa kemiringan fungsi di titik itu, kemudian simpulkan perilaku inversnya, misalnya x² pada [0, ∞) berkemiringan nol di 0 sehingga √x bergaris singgung tegak di 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invers x² pada [0, ∞), yaitu √x, mempunyai turunan 1/(2√x) yang menuju tak hingga ketika x menuju 0. Latihan: tentukan perilaku invers f(x) = x⁴ pada [0, ∞) di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan perilaku; penggambaran grafiknya mengikuti kaidah Buku 06 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 9 Subbab D, lalu menjadi bahan pemeriksaan Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 perilaku invers di titik ujung domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan invers tidak terdefinisi di titik ujung karena turunannya tak hingga, padahal nilainya tetap ada di sana.</p>

  </details>

  <details>
  <summary><h3>C. Invers fungsi yang mempunyai asimtot tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan asimtot datar invers dari fungsi yang mempunyai asimtot tegak, lalu memeriksa hasilnya melalui nilai fungsi di sekitar titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtot tegak x = a pada f menjadi asimtot datar y = a pada f⁻¹</li>
    <li>Pemeriksaan melalui nilai f di dekat a</li>
    <li>Contoh f(x) = 1/(x − 2) dan inversnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers fungsi berasimtot tegak mempunyai asimtot datar pada nilai a yang menjadi letak asimtot tegak itu. Nilai a muncul sebagai batas daerah hasil fungsi asal, sehingga menjadi batas domain inversnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat asimtot tegak fungsi asal, lalu tentukan batas daerah hasilnya, kemudian tuliskan asimtot datar inversnya, misalnya f(x) = 1/(x − 2) berasimtot tegak x = 2 sehingga inversnya berasimtot datar y = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/(x − 2) mempunyai invers f⁻¹(x) = 2 + 1/x yang berasimtot tegak x = 0 dan datar y = 2. Latihan: tentukan asimtot invers f(x) = 3/(x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penentuan asimtot tegak fungsi rasional yang sudah dibahas pada Buku 06 Bab 8; di sini hanya pertukaran jenisnya yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola Subbab A pada kasus yang konkret dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 asimtot fungsi invers rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan asimtot datar invers sebagai y = 0, padahal tingginya ditentukan letak asimtot tegak fungsi asal.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun sketsa invers dari sketsa fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sketsa invers hanya dengan mencerminkan sketsa fungsi dan menandai asimtot serta titik ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencerminan seluruh ciri: titik potong, asimtot, dan titik ujung</li>
    <li>Pemeriksaan hasil melalui pertukaran koordinat beberapa titik</li>
    <li>Contoh sketsa invers f(x) = e^x dan f(x) = x² pada [0, ∞)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa invers adalah gambar yang diperoleh dengan mencerminkan sketsa fungsi terhadap garis y = x. Setiap ciri ikut tercermin, termasuk asimtot yang bertukar jenis dan titik ujung yang bertukar peran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai ciri pada sketsa fungsi, lalu cerminkan setiap ciri terhadap y = x, kemudian periksa beberapa titik dengan menukar koordinatnya, misalnya e^x dengan asimtot y = 0 menjadi ln x dengan asimtot x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sketsa ln x diperoleh dari sketsa e^x dengan menukar sumbu; titik (0, 1) menjadi (1, 0) dan asimtot y = 0 menjadi x = 0. Latihan: susun sketsa invers f(x) = x² pada [0, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pencerminan grafik yang sudah dibahas pada Buku 02; di sini pencerminan dipakai sebagai cara menyusun sketsa invers.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sifat cermin Bab 2 Subbab C dan menjadi bahan pemeriksaan Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 sketsa invers melalui pencerminan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencerminkan kurva terhadap sumbu yang salah, sehingga sketsa inversnya menjadi gambar fungsi yang berbeda sama sekali.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: invers yang domainnya terbatas oleh asimtot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan invers yang domainnya dibatasi oleh asimtot fungsi asal, lalu menjelaskan akibatnya pada pemakaian rumus turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ln x yang berdomain x > 0 karena asimtot tegak f(x) = e^x tidak ada</li>
    <li>Contoh arctan yang berdomain seluruh bilangan walaupun daerah hasilnya terbatas</li>
    <li>Pemeriksaan domain sebelum memakai rumus turunan invers</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain terbatas oleh asimtot adalah keadaan ketika daerah hasil fungsi asal hanya mencakup sebagian bilangan. Pada keadaan itu inversnya hanya terdefinisi pada bagian itu, dan rumus turunannya pun demikian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan daerah hasil fungsi asal, lalu tetapkan domain inversnya, kemudian periksa pemakaian rumusnya, misalnya e^x berdaerah hasil (0, ∞) sehingga ln x berdomain (0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln x hanya terdefinisi untuk x > 0, sedangkan arctan terdefinisi untuk semua x walaupun daerah hasilnya terbatas pada (−π/2, π/2). Latihan: tentukan domain invers f(x) = 2^x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan domain; pemakaian rumus di luar domain itu tetap salah dan tidak diberi pengecualian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyiapkan aplikasi terpadu Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 domain invers yang dibatasi daerah hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus turunan invers di luar domainnya, sehingga hasilnya berupa akar atau logaritma dari bilangan yang tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi Terpadu: Persamaan Implisit dalam Geometri dan Fisika</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum penggunaan diferensiasi implisit pada lingkaran, elips, dan besaran yang saling terikat dalam satu alur penyelesaian. Setiap contoh menuntut satu rangkaian kerja tetap, yaitu menetapkan cabang, menurunkan, menafsirkan, lalu memeriksa hasilnya terhadap gambar.</p>

  <details>
  <summary><h3>A. Garis singgung dan garis normal lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan garis singgung dan garis normal lingkaran di satu titik melalui penurunan implisit, lalu memeriksa hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan x² + y² = r² yang memberi kemiringan −x/y</li>
    <li>Garis normal sebagai garis tegak lurus dengan kemiringan kebalikan berlawanan tanda</li>
    <li>Contoh x² + y² = 25 di titik (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung adalah garis yang menyentuh kurva dengan arah kurva di titik itu, sedangkan garis normal adalah garis yang tegak lurus terhadap garis singgung di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kemiringan melalui penurunan implisit, lalu tuliskan persamaan garis singgungnya, kemudian hitung kemiringan normal sebagai kebalikan berlawanan tanda, misalnya di (3, 4) kemiringan singgungnya −0,75 dan normalnya 4/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di (3, 4) garis singgungnya y = −0,75x + 6,25 dan garis normalnya y = (4/3)x. Latihan: tentukan garis singgung dan normal x² + y² = 25 di titik (0, −5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada lingkaran berpusat di titik asal; lingkaran bergeser ditangani dengan pola yang sama setelah persamaannya ditulis dalam bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab D dan menjadi contoh baku Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 garis normal pada lingkaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan garis normal dengan kemiringan yang sama seperti garis singgung, padahal keduanya saling tegak lurus.</p>

  </details>

  <details>
  <summary><h3>B. Elips: kemiringan, garis singgung, dan luas persegi panjang di dalamnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan elips secara implisit, lalu memakai hasilnya untuk menetapkan garis singgung di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan x²/a² + y²/b² = 1 yang memberi kemiringan −(b²x)/(a²y)</li>
    <li>Penulisan garis singgung di satu titik pada elips</li>
    <li>Contoh x²/16 + y²/9 = 1 di titik (2, 3√3/2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elips adalah kurva tertutup dengan dua sumbu simetri, dan kemiringannya di satu titik ditentukan oleh perbandingan kedua sumbunya. Rumus kemiringannya selalu memuat faktor b²/a².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan persamaannya secara implisit, lalu selesaikan dy/dx, kemudian hitung nilainya di titik yang dibahas, misalnya x²/16 + y²/9 = 1 memberi y′ = −9x/(16y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x²/16 + y²/9 = 1 di titik (2, 3√3/2) kemiringannya −9(2)/(16 · 3√3/2) = −3/(4√3) ≈ −0,4330. Latihan: tentukan kemiringan elips itu di titik (4, 0) dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung luas persegi panjang terbesar di dalam elips karena soal optimasi semacam itu sudah dibahas pada Buku 05 Bab 7; di sini hanya bentuk kurvanya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola Subbab A dan menjadi bahan pembanding Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan elips melalui diferensiasi implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor b²/a² pada kemiringan, sehingga kemiringan elips dikira sama dengan kemiringan lingkaran berjari-jari sama.</p>

  </details>

  <details>
  <summary><h3>C. Besaran terikat pada hukum fisika: gas dan lensa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan antar-besaran pada hukum gas dan rumus lensa secara implisit, lalu menafsirkan hasilnya sebagai laju perubahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum gas P V = n R T dengan dua besaran yang berubah</li>
    <li>Rumus lensa 1/f = 1/s + 1/s′ yang mengikat tiga besaran</li>
    <li>Contoh penurunan P V = k pada suhu tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran terikat pada hukum fisika adalah besaran-besaran yang dihubungkan oleh satu persamaan, sehingga perubahan satu besaran menuntut perubahan besaran lain. Turunan implisit memberi laju perubahan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan besaran mana yang berubah dan mana yang ditahan, lalu turunkan persamaannya secara implisit, kemudian tafsirkan hasilnya, misalnya P V = k memberi P dV + V dP = 0 sehingga dP/dV = −P/V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P V = k dengan k = 200 dan P = 20, laju perubahan tekanan terhadap volume adalah −0,1 satuan per satuan volume. Latihan: turunkan rumus lensa terhadap s dengan f tetap dan tafsirkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan dan ketidakpastian pengukuran; kedua hal itu berada di luar cakupan dan tidak diulang dari buku fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 14 Subbab D dan menjadi contoh tafsiran pada Subbab D. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 laju terikat pada hukum fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan persamaan tanpa menetapkan besaran mana yang ditahan, sehingga hasilnya memuat lebih dari satu turunan yang tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>D. Laju terikat dua besaran pada satu persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal laju terikat dengan menurunkan persamaan pengikat terhadap waktu dan memasukkan nilai yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan persamaan pengikat terhadap waktu, bukan terhadap peubah ruang</li>
    <li>Pemasukan nilai yang diketahui untuk memperoleh laju yang ditanyakan</li>
    <li>Contoh bola mengembang dengan V = (4/3)π r³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju terikat adalah laju perubahan satu besaran yang dihitung dari laju perubahan besaran lain melalui persamaan pengikat. Penurunannya dilakukan terhadap waktu, sehingga setiap besaran berubah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan pengikat, lalu turunkan terhadap waktu, kemudian masukkan nilai yang diketahui dan selesaikan laju yang ditanyakan, misalnya V = (4/3)π r³ memberi dV/dt = 4π r² dr/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jari-jari bola bertambah 0,5 cm per detik pada r = 10 cm, maka volumenya bertambah 4π(100)(0,5) = 200π ≈ 628,3 cm³ per detik. Latihan: tentukan laju perubahan sisi persegi bila luasnya bertambah 12 cm² per detik pada sisi 6 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal laju terikat yang menuntut geometri rumit seperti segitiga bergerak; polanya sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 14 Subbab D dan menjadi bahan pemeriksaan Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.9 laju terikat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap x, bukan terhadap waktu, sehingga hasilnya bukan laju perubahan terhadap waktu.</p>

  </details>

  <details>
  <summary><h3>E. Laporan penyelesaian terpadu satu halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan penyelesaian satu halaman yang memuat identitas persamaan, cabang, turunan, tafsiran, dan pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima bagian laporan: persamaan, cabang, turunan, tafsiran, pemeriksaan</li>
    <li>Aturan penulisan tafsiran yang menyebut besaran dan satuannya</li>
    <li>Contoh laporan ringkas untuk soal laju terikat bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan penyelesaian terpadu adalah dokumen ringkas yang memuat seluruh langkah satu soal implisit. Panjangnya satu halaman dengan lima bagian tetap, sehingga hasilnya dapat diperiksa tanpa melihat proses kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan beserta cabangnya, lalu turunkan, kemudian tafsirkan hasilnya dengan satuan, dan tutup dengan pemeriksaan, misalnya laporan bola mengembang memuat V = (4/3)π r³, dV/dt = 4π r² dr/dt, dan nilai 628,3 cm³ per detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk x² + y² = 25 memuat dua cabang, kemiringan di empat titik, dan pemeriksaan terhadap gambar lingkaran. Latihan: susun laporan satu halaman untuk soal elips Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format tipografi; yang ditetapkan hanya lima bagian dan aturan penyebutan satuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk kerja Bab 21. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 penyajian hasil soal implisit secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tafsiran tanpa satuan, sehingga angkanya tidak dapat dibaca sebagai laju perubahan yang bermakna.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal terpadu yang menuntut dua cabang sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani soal terpadu yang jawabannya berbeda pada dua cabang, lalu menyusun laporan yang memuat kedua jawaban beserta syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh soal yang menanyakan kemiringan pada satu nilai x dengan dua titik</li>
    <li>Penyusunan dua laporan cabang dalam satu dokumen</li>
    <li>Contoh lingkaran dan elips pada satu nilai x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dua cabang adalah soal yang pada satu nilai peubah bebas mempunyai dua jawaban berbeda. Penyelesaiannya menuntut kedua cabang ditulis terpisah beserta syarat pemakaiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari kedua titik pada nilai x yang diberikan, lalu hitung kemiringan di masing-masing titik, kemudian tuliskan keduanya secara terpisah, misalnya pada x = 3 lingkaran memberi titik (3, 4) dan (3, −4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 di x = 3 kemiringannya −0,75 di (3, 4) dan 0,75 di (3, −4), dan keduanya harus dilaporkan. Latihan: tentukan kemiringan x²/16 + y²/9 = 1 di x = 2 pada kedua titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada dua cabang; soal dengan tiga cabang atau lebih diperiksa dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan menyiapkan verifikasi grafik pada Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 soal implisit dengan dua cabang.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya satu cabang karena gambarnya hanya menampilkan bagian atas, sehingga jawaban menjadi tidak lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Memverifikasi Hasil Implisit dan Invers dengan Grafik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil turunan implisit dan invers terhadap tampilan grafik untuk memastikan kebenaran tiap langkah. Spesifikasi kasusnya ditetapkan lebih dahulu, yaitu satu kurva implisit tertentu beserta titik uji dan hasil periksa yang harus diserahkan, sehingga penutup buku ini berakhir pada satu dokumen yang dapat diperiksa butir demi butir.</p>

  <details>
  <summary><h3>A. Spesifikasi kasus: kurva x² + 4y² = 16</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan spesifikasi kasus verifikasi untuk x² + 4y² = 16, yaitu daftar titik uji dan keluaran yang harus diserahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan empat titik uji: dua pada cabang atas dan dua pada cabang bawah</li>
    <li>Daftar keluaran: turunan, kemiringan, garis singgung, dan gambar</li>
    <li>Pemeriksaan bahwa setiap titik uji benar-benar terletak pada kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi kasus adalah penetapan lebih dahulu apa yang akan diperiksa dan apa yang akan diserahkan. Tanpa spesifikasi, verifikasi mudah menyimpang menjadi pemeriksaan gambar secara umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik uji yang memenuhi persamaan, lalu tetapkan keluaran yang diminta, kemudian periksa kelengkapan titiknya, misalnya (2, √3) dan (0, 2) pada cabang atas serta (2, −√3) dan (0, −2) pada cabang bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (2, √3) memenuhi x² + 4y² = 4 + 12 = 16, dan titik (0, 2) memenuhi 0 + 16 = 16 sehingga keduanya sah sebagai titik uji. Latihan: periksa apakah (3, 1) terletak pada kurva itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya pada satu kurva; kurva lain diperiksa dengan pola yang sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab E dan menjadi dasar Subbab B sampai F. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 verifikasi hasil pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik uji tanpa memasukkannya ke persamaan, sehingga titik yang tidak terletak pada kurva ikut diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan dan menghitung kemiringan di titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan x² + 4y² = 16, lalu menghitung kemiringan di keempat titik uji beserta tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil turunan y′ = −x/(4y)</li>
    <li>Kemiringan di empat titik uji beserta tandanya</li>
    <li>Pemeriksaan tanda terhadap arah cabang pada gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan di titik uji adalah nilai dy/dx pada titik itu. Tandanya harus sesuai dengan arah cabang, yaitu negatif pada cabang atas di kuadran pertama dan positif pada cabang bawah di kuadran yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan persamaannya secara implisit, lalu masukkan koordinat setiap titik uji, kemudian periksa tandanya, misalnya y′ = −x/(4y) memberi −1/(2√3) ≈ −0,2887 di (2, √3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (2, √3) kemiringannya ≈ −0,2887, di (0, 2) kemiringannya 0, di (2, −√3) kemiringannya ≈ 0,2887, dan di (0, −2) kemiringannya 0. Latihan: hitung kemiringan di titik (4, 0) dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penurunan implisit yang sudah dibahas pada Bab 1; di sini hasilnya dipakai sebagai bahan verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kemiringan pada titik uji kurva elips.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kemiringan tanpa memperhatikan tanda y, sehingga kemiringan di cabang bawah bertanda salah.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan garis singgung dan memeriksanya pada gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan garis singgung di setiap titik uji, lalu memeriksanya terhadap gambar kurva dan garis bantunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan persamaan garis singgung di empat titik uji</li>
    <li>Pemeriksaan bahwa garis singgung menyentuh kurva hanya di titik itu secara lokal</li>
    <li>Contoh garis singgung tegak di titik (4, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan garis singgung adalah kegiatan mencocokkan persamaan garis dengan gambar kurva di sekitar titik singgung. Garis yang benar akan tampak menyinggung kurva dan tidak memotongnya di sekitar titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan garis singgung dengan kemiringan hasil Subbab B, lalu gambar garis itu bersama kurvanya, kemudian periksa persentuhannya, misalnya di (2, √3) garisnya y − √3 = −0,2887(x − 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (4, 0) garis singgungnya x = 4 karena kemiringannya tidak berhingga, dan garis itu tegak menyinggung ujung kanan elips. Latihan: tuliskan garis singgung di (0, 2) dan periksa gambarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ketepatan gambar; yang diperiksa hanya kesesuaian arah garis dengan arah kurva di titik itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 3 Subbab D, lalu menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan garis singgung pada kurva implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis singgung yang memotong kurva di titik lain, sehingga arahnya tidak sesuai dengan kemiringan yang dihitung.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil invers melalui pencerminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil turunan invers dengan mencerminkan gambar dan membandingkan kemiringannya pada titik pasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencerminan kurva terhadap garis y = x sebagai pemeriksaan</li>
    <li>Perbandingan kemiringan pada titik pasangan yang saling berkebalikan</li>
    <li>Contoh pemeriksaan pada f(x) = √(4 − x²) dan inversnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan pencerminan adalah cara memastikan hasil turunan invers dengan melihat gambar cerminnya. Kemiringan pada titik pasangan harus saling berkebalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu cabang yang satu-satu, lalu cerminkan kurvanya terhadap y = x, kemudian bandingkan kemiringan di titik pasangan, misalnya cabang atas elips yang dibatasi pada [0, 4] memberi fungsi y = 2√(1 − x²/16).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi y = 2√(1 − x²/16) pada [0, 4] mempunyai invers yang berkemiringan kebalikan di setiap titik pasangan. Latihan: periksa kemiringan invers di titik pasangan (2, √3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada satu cabang; pencerminan seluruh elips tidak menghasilkan fungsi sehingga tidak dipakai sebagai pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 19 Subbab D dan menjadi bahan Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 pemeriksaan invers melalui pencerminan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencerminkan seluruh kurva tertutup, sehingga hasilnya bukan grafik fungsi dan tidak dapat dibandingkan kemiringannya.</p>

  </details>

  <details>
  <summary><h3>E. Keluaran periksa yang harus diserahkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun keluaran periksa lima bagian untuk kasus ini, yaitu titik uji, turunan, kemiringan, garis singgung, dan catatan pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima bagian keluaran beserta isi setiap bagian</li>
    <li>Aturan penulisan catatan pemeriksaan yang menyebut sumber setiap ciri</li>
    <li>Contoh keluaran lengkap untuk kasus x² + 4y² = 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran periksa adalah dokumen hasil verifikasi yang memuat lima bagian tetap. Setiap bagian merujuk satu langkah kerja yang sudah dibahas pada subbab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun tabel titik uji, lalu tulis turunan dan kemiringannya, kemudian garis singgung, dan tutup dengan catatan pemeriksaan, misalnya catatan yang menyebut bahwa tanda kemiringan sesuai dengan arah cabang pada gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keluaran kasus ini memuat empat titik uji, turunan y′ = −x/(4y), empat kemiringan, empat garis singgung, dan catatan kesesuaian dengan gambar. Latihan: susun keluaran untuk kurva x² − y² = 4 dengan pola yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format tipografi; yang ditetapkan hanya lima bagian dan aturan penyebutan sumber ciri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Subbab A sampai D dan menjadi bentuk akhir pekerjaan buku ini. Sumber: Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 pemeriksaan hasil terhadap asal hitungannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan catatan pemeriksaan tanpa menyebut sumber ciri, sehingga kesesuaiannya tidak dapat diperiksa ulang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: hasil periksa yang gagal dan perbaikannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kegagalan pada hasil periksa, lalu memperbaikinya dengan mengulang hanya langkah yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kegagalan lazim: titik uji tidak sah, tanda kemiringan salah, dan garis singgung salah tempat</li>
    <li>Perbaikan terarah tanpa mengulang seluruh pekerjaan</li>
    <li>Contoh perbaikan pada kasus x² + 4y² = 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan hasil periksa adalah keadaan ketika satu bagian keluaran tidak sesuai dengan gambar atau dengan hitungan lain. Perbaikannya terarah, yaitu mengulang hanya langkah yang menghasilkan bagian itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat bagian yang gagal, lalu lacak ke subbab penghasilnya, kemudian ulangi langkah itu, misalnya tanda kemiringan yang salah diperbaiki dengan memeriksa tanda y pada Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keluaran yang menempatkan garis singgung tegak di (0, 2) gagal karena di titik itu kemiringannya 0, bukan tegak, dan perbaikannya cukup memindahkan garis tegak ke (4, 0). Latihan: perbaiki keluaran yang memakai titik (3, 1) sebagai titik uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada tiga jenis kegagalan; kegagalan yang berasal dari kesalahan aturan turunan sudah dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup buku dengan menegaskan bahwa verifikasi adalah bagian pekerjaan, bukan tambahan di akhir. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1 pemeriksaan hasil dan perbaikan terarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh keluaran setiap kali satu bagian gagal, sehingga waktunya habis dan kesalahan yang sama mudah muncul lagi.</p>

  </details>

</details>
