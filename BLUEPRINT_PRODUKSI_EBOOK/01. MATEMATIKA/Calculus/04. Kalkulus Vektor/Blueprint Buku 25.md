<h1>Medan Konservatif dan Potensial Skalar</h1>

<p><strong>Catatan:</strong> Batas: medan konservatif — definisi bebas lintasan, uji turunan silang dan curl nol, domain simpel terhubung, pencarian potensial, selisih potensial, serta penerapan fisika; integral garis medan vektor sendiri dibangun pada Buku 24, sedangkan teorema Green dan Stokes yang memakai sifat ini menjadi isi Buku 26 dan Buku 27.</p>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Buku ini merampungkan gagasan jalan pintas yang disinggung pada Buku 24. Rangkaiannya meliputi pengantar medan konservatif, bentuk gradien F = ∇φ, uji turunan silang dua dimensi, uji curl nol tiga dimensi, domain simpel terhubung, prosedur pencarian potensial, tetapan dan acuan energi, selisih potensial, penerapan gravitasi dan listrik, medan nonkonservatif, kasus curl nol tanpa potensial, latihan potensial, kekeliruan umum, potensial bidang, peta keputusan metode, latihan terpadu, persiapan teorema vektor, serta studi kasus model gaya.</p>

<details>
<summary><h2>Bab 1: Pengantar Medan Konservatif: Kerja yang Tidak Bergantung Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan silang dan uji curl; kedua uji itu menjadi isi Bab 3 dan Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan medan konservatif melalui sifat kerja yang sama pada semua lintasan.</p>

  <details>
  <summary><h3>A. Definisi melalui kerja yang tidak bergantung lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai definisi, lalu memutuskan sifat satu medan dari dua lintasan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja sama pada semua lintasan berujung sama</li>
    <li>Definisi medan konservatif</li>
    <li>Contoh pegas dan medan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan disebut konservatif bila kerja sepanjang setiap lintasan hanya bergantung pada titik awal dan titik akhirnya. Kesamaan hasil pada dua lintasan berujung sama adalah petunjuk awal, belum bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua lintasan berujung sama, lalu hitung kerja keduanya, kemudian bandingkan hasilnya, misalnya pegas dan medan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pegas ⟨−x, 0⟩ memberi kerja sama pada dua lintasan uji, sedangkan medan ⟨−y, x⟩ tidak. Latihan: uji medan ⟨2x, 2y⟩ pada dua lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan definisi melalui potensial; kaitannya dibahas pada Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bebas lintasan Buku 24 Bab 5 dan kerja Buku 24 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konservatif dari dua lintasan yang kebetulan memberi hasil sama.</p>

  </details>

  <details>
  <summary><h3>B. Kerja nol pada setiap lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa lintasan tertutup, lalu memakai hasil nol sebagai ciri medan konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri kerja tertutup nol</li>
    <li>Hubungan dengan bebas lintasan</li>
    <li>Contoh medan tetap dan medan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan konservatif, kerja sepanjang lintasan tertutup mana pun bernilai nol. Ciri itu setara dengan bebas lintasan karena lintasan tertutup dapat dipecah menjadi dua lintasan berujung sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun lintasan tertutupnya, lalu hitung kerjanya, kemudian periksa hasilnya nol, misalnya medan tetap dan medan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan tetap dan medan radial memberi kerja nol pada lingkaran tertutup, sedangkan ⟨−y, x⟩ memberi 2π. Latihan: periksa medan ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan tertutup yang memotong singularitas; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan lintasan tertutup Buku 24 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu lintasan tertutup bernilai nol sudah cukup membuktikan sifat konservatif.</p>

  </details>

  <details>
  <summary><h3>C. Medan konservatif dan medan nonkonservatif berdampingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua medan, lalu menyebutkan pembeda utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembanding kerja pada dua lintasan</li>
    <li>Pembeda hasil tertutup</li>
    <li>Contoh F = ⟨2x, 2y⟩ dan ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan konservatif dan nonkonservatif dapat memiliki bentuk serupa sehingga perlu dibandingkan melalui kerja. Pembeda utamanya adalah hasil pada lintasan tertutup atau pada dua lintasan berujung sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja kedua medan pada lintasan yang sama, lalu bandingkan hasilnya, kemudian tentukan sifat masing-masing, misalnya dua medan putar dan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ konservatif dengan hasil 5 dari (0, 0) ke (1, 2), sedangkan ⟨−y, x⟩ tidak. Latihan: bandingkan ⟨x, y⟩ dan ⟨y, −x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gabungan kedua medan; bentuk campuran ada pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembandingan Buku 24 Bab 12. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Conservative Fields*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan yang komponennya serupa pasti memiliki sifat yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Arti nama konservatif pada energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal nama, lalu menghubungkannya dengan kekekalan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja yang tersimpan sebagai energi</li>
    <li>Kembalinya energi pada putaran penuh</li>
    <li>Contoh pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nama konservatif berasal dari sifat kerja yang tersimpan sebagai energi dan kembali utuh pada satu putaran penuh. Pada medan nonkonservatif, sebagian energi berubah bentuk dan tidak kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja putaran penuhnya, lalu tafsirkan energinya, kemudian bandingkan dengan medan hambat, misalnya pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas yang diregangkan lalu dilepas mengembalikan seluruh kerja sehingga kerja putarannya nol. Latihan: bandingkan dengan medan gesek tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hukum kekekalan energi secara formal; tafsirannya dibatasi pada kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kerja pegas Buku 24 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua gaya alamiah bersifat konservatif tanpa pemeriksaan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang konservatif hanya pada sebagian domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi domain, lalu menjelaskan perubahan sifat medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain yang terpotong</li>
    <li>Sifat yang berubah pada lubang</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan konservatif pada satu bagian domain tetapi tidak pada bagian lain karena adanya lubang. Sifat konservatif karena itu selalu disertai keterangan domainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan domainnya, lalu periksa lubangnya, kemudian uji sifat konservatif pada tiap bagian, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² konservatif pada setengah bidang kanan tetapi tidak pada bidang berlubang. Latihan: periksa domain yang memuat titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori domain secara umum; domain dibatasi bidang atau ruang berlubang sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut medan konservatif tanpa menyatakan domain berlakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Menulis Medan sebagai Gradien Fungsi Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa prosedur pencarian potensial; langkahnya ada pada Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bentuk F = ∇φ dan makna eksistensi fungsi potensial.</p>

  <details>
  <summary><h3>A. Bentuk F = ∇φ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bentuk gradien, lalu mencocokkan medan dengan potensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi medan gradien</li>
    <li>Komponen sebagai turunan potensial</li>
    <li>Contoh φ = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan disebut medan gradien bila komponennya merupakan turunan parsial sebuah fungsi skalar. Fungsi skalar itu disebut potensial dan ditulis F = ∇φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien kandidat potensialnya, lalu bandingkan dengan medan, kemudian simpulkan kecocokannya, misalnya φ = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial φ = x² + y² memberi medan ⟨2x, 2y⟩. Latihan: periksa apakah φ = x y memberi medan ⟨y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial vektor; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 22 Bab 12 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 gradien potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap medan memiliki potensial tanpa memeriksa komponennya.</p>

  </details>

  <details>
  <summary><h3>B. Kesetaraan medan konservatif dan medan gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kesetaraan, lalu memakainya untuk memilih cara hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan konservatif memiliki potensial</li>
    <li>Kerja melalui selisih potensial</li>
    <li>Contoh pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan konservatif selalu dapat ditulis sebagai gradien potensial, dan sebaliknya. Kesetaraan itu memungkinkan kerja dihitung cukup dari selisih nilai potensial di kedua ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan medannya konservatif, lalu tentukan potensialnya, kemudian hitung selisihnya, misalnya pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pegas ⟨−k x, 0⟩ memiliki potensial −k x²/2 sehingga kerja bergantung selisih kuadrat simpangan. Latihan: tentukan potensial medan ⟨0, −k y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan kesetaraan itu; buktinya ada pada Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 fungsi potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih potensial pada medan yang tidak konservatif.</p>

  </details>

  <details>
  <summary><h3>C. Membaca medan gradien dari peta kontur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca peta kontur, lalu menyimpulkan arah medan gradiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien tegak lurus kontur</li>
    <li>Arah ke kenaikan tercepat</li>
    <li>Contoh peta kontur sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peta kontur potensial, medan gradien tegak lurus garis kontur dan berarah ke kenaikan potensial tercepat. Arah itu dipakai memeriksa hasil hitung komponennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar konturnya, lalu tentukan arah tegak lurusnya, kemudian cocokkan dengan komponen medannya, misalnya peta kontur sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial φ = x + y memiliki kontur berupa garis miring sehingga medannya ⟨1, 1⟩ tegak lurus kontur itu. Latihan: tentukan arah medan untuk φ = x − y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kontur potensial tiga peubah; contoh dibatasi bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kontur Buku 22 Bab 12. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Gradient Fields*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar medan sejajar kontur, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>D. Medan gradien yang komponennya saling terkait</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keterkaitan komponen, lalu menjelaskan akibatnya pada potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan turunan silang</li>
    <li>Komponen yang tidak bebas</li>
    <li>Contoh medan ⟨y, x⟩ dan ⟨y, −x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan gradien, komponen-komponennya tidak bebas karena berasal dari satu fungsi. Keterkaitan itu terlihat pada kesamaan turunan silang yang diuji pada Bab 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan silangnya, lalu bandingkan, kemudian simpulkan keterkaitan komponennya, misalnya ⟨y, x⟩ dan ⟨y, −x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, x⟩ memiliki turunan silang sama sehingga berasal dari potensial x y, sedangkan ⟨y, −x⟩ tidak. Latihan: periksa medan ⟨2x y, x²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti keterkaitan itu; ujinya ada pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 gradien potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen medan gradien dapat dipilih sembarang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: potensial yang tidak dapat ditulis dalam bentuk dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk sulit, lalu memakai bentuk lain yang setara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial berbentuk logaritma</li>
    <li>Bentuk setara melalui kuadrat</li>
    <li>Contoh φ = ln r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan gradien memiliki potensial berbentuk logaritma atau akar sehingga penulisannya perlu disesuaikan. Bentuk setara seperti kuadrat jarak sering dipakai agar turunannya lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba bentuk sederhana, lalu sesuaikan dengan komponen medan, kemudian periksa turunannya, misalnya φ = ln r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial ½ln(x² + y²) memberi medan ⟨x, y⟩/(x² + y²). Latihan: periksa gradien potensial √(x² + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial bersingularitas di titik asal; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk gradien. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 fungsi potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak potensial berbentuk logaritma karena tidak berbentuk polinomial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Uji Konservatif pada Dua Dimensi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan syarat domain; syarat itu menjadi isi Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memakai kesejajaran turunan silang P dan Q untuk menguji sifat konservatif dua dimensi.</p>

  <details>
  <summary><h3>A. Rumus uji P_y = Q_x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji, lalu menyimpulkan hasilnya pada satu medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan silang kedua komponen</li>
    <li>Kesamaan sebagai syarat</li>
    <li>Contoh ⟨x² − y x, y² − x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan bidang F = ⟨P, Q⟩, syarat konservatif adalah P_y = Q_x. Kesamaan itu perlu pada domain terbuka dan menjadi penentu utama sebelum potensial dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung P_y, lalu hitung Q_x, kemudian bandingkan keduanya, misalnya ⟨x² − y x, y² − x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x² − y x, y² − x y⟩ memberi P_y = −x dan Q_x = −y sehingga ujinya gagal. Latihan: uji medan ⟨2x y, x²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecukupan syarat pada domain berlubang; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan turunan parsial Buku 23 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 uji dua dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan P terhadap x sehingga ujinya membandingkan pasangan yang salah.</p>

  </details>

  <details>
  <summary><h3>B. Uji pada medan yang lolos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kelolosan uji, lalu menyebutkan langkah berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan turunan silang</li>
    <li>Langkah pencarian potensial</li>
    <li>Contoh ⟨2x e^{x y} + x² y e^{x y}, x³ e^{x y} + 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang lolos uji memiliki turunan silang yang sama sehingga potensialnya ada. Langkah berikutnya adalah mencari fungsi potensial melalui integrasi bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan uji, lalu pastikan kesamaannya, kemudian lanjutkan ke pencarian potensial, misalnya medan berpangkat eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x e^{x y} + x² y e^{x y}, x³ e^{x y} + 2y⟩ lolos uji karena kedua turunan silangnya x² e^{x y}(x y + 3). Latihan: uji medan ⟨y², 2x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan pencarian potensialnya; langkahnya ada pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji turunan silang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konservatif tanpa menyebut domain tempat uji dijalankan.</p>

  </details>

  <details>
  <summary><h3>C. Uji pada medan tetap dan medan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji medan sederhana, lalu menjelaskan hasil nol turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan silang nol pada medan tetap</li>
    <li>Medan radial dengan turunan silang sama</li>
    <li>Contoh ⟨3, −2⟩ dan ⟨x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan tetap memiliki turunan silang nol sehingga ujinya lolos dengan mudah. Medan radial sederhana juga lolos karena kedua turunan silangnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan silangnya, lalu bandingkan, kemudian simpulkan sifatnya, misalnya medan tetap dan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨3, −2⟩ dan ⟨x, y⟩ keduanya lolos uji dengan turunan silang nol. Latihan: uji medan ⟨x + y, x + y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan radial berpangkat lain; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola medan Buku 22 Bab 13. Sumber: MIT OpenCourseWare 18.02SC, *Notes: The Two-Dimensional Test*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan tetap pasti gagal uji karena komponennya bukan fungsi posisi.</p>

  </details>

  <details>
  <summary><h3>D. Membedakan medan yang mirip melalui uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua medan, lalu memilih yang konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua medan berkomponen serupa</li>
    <li>Pemilihan berdasarkan uji</li>
    <li>Contoh ⟨y, x⟩ dan ⟨y, −x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua medan dengan komponen serupa dapat berbeda sifatnya, dan uji turunan silang memisahkan keduanya. Perbedaan itu terlihat dari tanda pada turunan silangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji medan pertama, lalu medan kedua, kemudian bandingkan hasilnya, misalnya ⟨y, x⟩ dan ⟨y, −x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨y, x⟩ lolos uji dengan kedua turunan silang 1, sedangkan ⟨y, −x⟩ gagal karena P_y = 1 dan Q_x = −1. Latihan: uji ⟨2x y, x²⟩ dan ⟨2x y, −x²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penentuan potensial kedua medan; potensial hanya dicari bagi yang lolos.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 uji dua dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih medan konservatif berdasarkan kemiripan bentuk komponennya saja.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: uji yang lolos pada medan tanpa potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jebakan, lalu memeriksa domainnya sebelum menyimpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji lolos namun potensial tidak ada</li>
    <li>Peran domain berlubang</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan silang dapat lolos pada medan yang tetap tidak memiliki potensial di seluruh domainnya karena adanya lubang. Pemeriksaan domain harus dijalankan bersama ujinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan uji, lalu periksa domainnya, kemudian simpulkan keberadaan potensialnya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² lolos uji di luar titik asal namun tidak memiliki potensial pada bidang berlubang. Latihan: periksa domain setengah bidang kanan untuk medan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang secara rinci; rinciannya ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian uji dua dimensi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji turunan silang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil uji tanpa memeriksa bentuk domainnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Uji Curl Nol sebagai Syarat Konservatif</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti kecukupan uji; kecukupannya bergantung domain dan dibahas pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memakai hasil kali vektor nol sebagai uji konservatif tiga dimensi.</p>

  <details>
  <summary><h3>A. Uji curl F = 0 pada ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji, lalu menyimpulkan hasilnya pada satu medan ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga komponen curl harus nol</li>
    <li>Hubungan dengan turunan silang</li>
    <li>Contoh F = ⟨y z, x z, x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan ruang, syarat konservatif adalah curl F = 0, yaitu ketiga komponen curlnya nol. Syarat itu memperluas uji dua dimensi ke tiga komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl medannya, lalu periksa ketiga komponennya, kemudian simpulkan hasilnya, misalnya F = ⟨y z, x z, x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y z, x z, x y⟩ bercurl nol sehingga memenuhi syarat konservatif. Latihan: uji medan ⟨x y, y z, z x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan ulang rumus curl; rumusnya ada pada Buku 23 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Buku 23 Bab 6 dan Subbab A Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 uji curl.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu komponen curl lalu menyimpulkan hasilnya.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan uji curl dengan uji dua dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyetarakan kedua uji, lalu memakainya pada medan bidang yang ditulis tiga komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen z yang nol</li>
    <li>Kesetaraan dengan P_y = Q_x</li>
    <li>Contoh medan bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan bidang yang ditulis dengan komponen z nol, uji curl F = 0 mengecil menjadi P_y = Q_x pada komponen ketiganya. Kedua uji karena itu konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan bidangnya dalam tiga komponen, lalu hitung curl-nya, kemudian bandingkan dengan uji dua dimensi, misalnya medan bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x y, x², 0⟩ bercurl nol dan juga lolos uji P_y = Q_x. Latihan: bandingkan kedua uji untuk ⟨x + y, x − y, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan bidang yang ditulis dengan komponen z bukan nol; bentuk itu jarang muncul.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 medan irrotasional konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji dua dimensi pada medan ruang penuh sehingga komponen z terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Medan irrotasional yang gagal konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kegagalan, lalu menunjuk komponen curl yang bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen curl yang tersisa</li>
    <li>Contoh medan dengan satu komponen gagal</li>
    <li>Tafsir putaran lokal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan satu komponen curl bukan nol bersifat irrotasional gagal sehingga tidak konservatif. Komponen yang tersisa itu menunjukkan arah sumbu putarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tandai komponen yang bukan nol, kemudian tafsirkan arah putarnya, misalnya medan dengan satu komponen gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0, x, 0⟩ memiliki curl ⟨0, 0, 1⟩ sehingga tidak konservatif. Latihan: uji medan ⟨−y, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan komponen curl dengan sirkulasi; hubungan itu ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir putaran Buku 23 Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Curl Test in Three Dimensions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan konservatif karena dua dari tiga komponen curlnya nol.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun medan konservatif tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun medan, lalu memverifikasinya dengan uji curl.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan dari potensial</li>
    <li>Verifikasi dengan curl</li>
    <li>Contoh ∇(x y z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan konservatif paling mudah disusun dari sebuah potensial melalui gradiennya. Hasil susunan diverifikasi dengan uji curl untuk memastikan tidak ada kekeliruan turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih potensialnya, lalu hitung gradiennya, kemudian verifikasi dengan curl, misalnya ∇(x y z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x y z memberi medan ⟨y z, x z, x y⟩ yang bercurl nol. Latihan: susun medan dari potensial x² y + z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyusunan medan tanpa potensial; contoh selalu dimulai dari potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien Buku 22 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 uji curl.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun komponen secara bebas lalu kecewa ketika uji curl gagal.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: curl nol pada medan dengan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi kesimpulan, lalu menyebutkan domain yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol di luar singularitas</li>
    <li>Kesimpulan yang berlaku setempat</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl nol pada medan dengan singularitas hanya menjamin potensial setempat, belum potensial menyeluruh. Kesimpulannya harus dibatasi pada domain yang tidak memuat singularitas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya di luar singularitas, lalu periksa domainnya, kemudian batasi kesimpulannya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol di luar titik asal namun tidak memiliki potensial menyeluruh. Latihan: tentukan domain setempat potensialnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial setempat secara rinci; rinciannya ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian uji curl. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 medan irrotasional konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan potensial menyeluruh dari curl nol pada daerah berlubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Domain Simpel Terhubung dan Kelengkungan Jalur</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti topologi formal; domain dibatasi bidang dan ruang dengan lubang sederhana.</p>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa bentuk domain menentukan keabsahan uji curl nol.</p>

  <details>
  <summary><h3>A. Arti simpel terhubung secara intuitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa domain, lalu memutuskan kesimpulan uji yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain tanpa lubang</li>
    <li>Setiap lekukan tertutup dapat menyusut</li>
    <li>Contoh bidang, bidang berlubang, dan ruang berlubang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain simpel terhubung tidak memiliki lubang sehingga setiap lekukan tertutup di dalamnya dapat menyusut ke satu titik. Pada domain seperti itu, uji curl nol cukup untuk menjamin potensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar domainnya, lalu periksa lubangnya, kemudian tentukan jenis kesimpulan yang boleh diambil, misalnya bidang penuh dan bidang berlubang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang penuh dan setengah bidang simpel terhubung, sedangkan bidang tanpa titik asal tidak. Latihan: periksa ruang tanpa sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas definisi homotopi; penjelasan dibatasi pada penyusutan lekukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain terhubung sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan domain simpel terhubung hanya karena tampak lebar.</p>

  </details>

  <details>
  <summary><h3>B. Bidang berlubang satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali lubang satu titik, lalu menjelaskan akibatnya pada potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang tanpa titik asal</li>
    <li>Potensial yang tidak menyeluruh</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang tanpa satu titik tidak simpel terhubung sehingga uji curl nol tidak menjamin potensial menyeluruh. Potensial masih dapat dicari pada potongan domain yang tidak memuat lubang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai lubangnya, lalu potong domainnya, kemudian cari potensial setempat, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² memiliki potensial sudut kutub hanya pada potongan bidang yang menghindari sumbu negatif. Latihan: cari potongan lain yang juga sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potongan domain yang rumit; contoh memakai potongan setengah bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung potensial setempat lalu menyebutnya berlaku di seluruh bidang berlubang.</p>

  </details>

  <details>
  <summary><h3>C. Ruang tanpa satu garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lubang garis dari lubang titik, lalu menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang tanpa sumbu z</li>
    <li>Lingkaran yang tidak dapat menyusut</li>
    <li>Contoh medan berputar di sekitar sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang tanpa satu garis tidak simpel terhubung karena lingkaran yang mengelilingi garis itu tidak dapat menyusut. Akibatnya uji curl nol tidak menjamin potensial menyeluruh pada domain tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai garis lubangnya, lalu periksa lingkaran pengelilingnya, kemudian batasi kesimpulannya, misalnya medan berputar di sekitar sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/ρ² bercurl nol di luar sumbu z tetapi sirkulasinya 2π pada lingkaran pengeliling. Latihan: periksa lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan lilit pada ruang berlubang; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan sirkular Buku 22 Bab 13. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Simply Connected Domains*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang tanpa garis sama dengan ruang penuh karena tampak luas.</p>

  </details>

  <details>
  <summary><h3>D. Uji potongan domain sebagai pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih potongan, lalu menjelaskan hasil uji pada tiap potongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan yang menghindari lubang</li>
    <li>Hasil potensial yang berbeda tetapan</li>
    <li>Contoh dua potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain berlubang, potensial dapat dicari pada beberapa potongan yang masing-masing menghindari lubang. Hasilnya boleh berbeda tetapan antarpotongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih potongannya, lalu cari potensial di tiap potongan, kemudian bandingkan hasilnya, misalnya dua potongan bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan setengah bidang atas memberi potensial sudut 0 sampai π, sedangkan potongan bawah π sampai 2π. Latihan: cari potensial pada potongan yang dimulai dari sudut −π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyambungan potongan; penyambungan itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain terhubung sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu potongan lalu menyimpulkan potensial berlaku di seluruh domain berlubang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: domain simpel terhubung yang dipotong titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa domain setelah pemotongan, lalu menyesuaikan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain yang berubah karena singularitas</li>
    <li>Kesimpulan yang hanya berlaku setempat</li>
    <li>Contoh bidang dengan titik terpencil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan singularitas titik membuat domain efektifnya berlubang meski daerah soalnya tampak penuh. Kesimpulan uji harus disesuaikan dengan domain efektif itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu tentukan domain efektifnya, kemudian uji sifat konservatifnya, misalnya bidang dengan titik terpencil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan dengan singularitas di titik asal tidak dapat disebut konservatif menyeluruh pada cakram satuan. Latihan: periksa cakram berjari-jari 2 yang memuat titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan banyak singularitas; contoh memakai satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian domain. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daerah soal penuh padahal memuat titik singular medan.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan domain bidang dan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua domain, lalu menjelaskan perbedaan akibat lubangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang titik pada bidang</li>
    <li>Lubang garis pada ruang</li>
    <li>Contoh lingkaran pengeliling</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang, lubang berbentuk titik sudah cukup menggagalkan penyusutan lekukan. Pada ruang, lubang harus berbentuk garis agar lingkaran pengeliling tidak dapat menyusut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambarkan lubangnya, lalu periksa lekukan pengelilingnya, kemudian bandingkan kedua kasus, misalnya lingkaran pengeliling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang tanpa titik asal dan ruang tanpa sumbu z sama-sama memuat lekukan yang tidak dapat menyusut. Latihan: tentukan bentuk lubang pada ruang tanpa satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang berbentuk permukaan tertutup; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab A Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Simply Connected Domains*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lubang titik pada ruang juga menggagalkan penyusutan lingkaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Langkah Menemukan Potensial Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pencarian potensial melalui integral garis dari titik acuan; cara itu dibahas sebagai pembanding di Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan potensial melalui integrasi terhadap satu peubah lebih dulu, lalu menentukan fungsi sisanya.</p>

  <details>
  <summary><h3>A. Integrasi komponen pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegralkan komponen pertama, lalu menambahkan fungsi sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi P terhadap x</li>
    <li>Fungsi sisa h(y)</li>
    <li>Contoh F = ⟨2x y, x²⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama pencarian potensial adalah mengintegralkan komponen pertama terhadap peubahnya. Hasilnya memuat fungsi sisa yang hanya bergantung peubah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan P terhadap x, lalu tuliskan fungsi sisanya, kemudian lanjutkan ke komponen berikutnya, misalnya F = ⟨2x y, x²⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x y, x²⟩ memberi φ = x² y + h(y) dari integrasi komponen pertamanya. Latihan: integralkan komponen pertama medan ⟨3x², 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan integrasi lain; urutannya dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan aturan pangkat Buku 04 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 mencari potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan potensial tanpa fungsi sisa sehingga jawabannya terlalu sempit.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan fungsi sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan fungsi sisa, lalu memastikan hasilnya bebas peubah lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan hasil terhadap peubah sisa</li>
    <li>Penyamaan dengan komponen kedua</li>
    <li>Contoh lanjutan F = ⟨2x y, x²⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sisa ditentukan dengan menurunkan hasil sementara terhadap peubah sisa lalu menyamakannya dengan komponen kedua. Hasil fungsi sisa harus bebas peubah yang sudah dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan hasil sementara terhadap y, lalu samakan dengan Q, kemudian tentukan h(y), misalnya lanjutan F = ⟨2x y, x²⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2x y, x²⟩ turunannya x² sehingga h′(y) = 0 dan φ = x² y. Latihan: tentukan fungsi sisa untuk F = ⟨2x, 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi sisa yang memuat dua peubah; bentuk itu menandakan medan tidak konservatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 prosedur potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan h(y) sebagai fungsi x sehingga hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi potensial hasil pencarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi, lalu menolak potensial yang tidak cocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien potensial harus sama dengan medan</li>
    <li>Pemeriksaan kedua komponen</li>
    <li>Contoh φ = x² y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial hasil pencarian diverifikasi dengan menghitung gradiennya dan membandingkan dengan medan semula. Kedua komponen harus cocok, bukan hanya komponen yang dipakai saat integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien potensialnya, lalu bandingkan dengan medan, kemudian pastikan keduanya cocok, misalnya φ = x² y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gradien x² y adalah ⟨2x y, x²⟩ sehingga cocok dengan medan semula. Latihan: verifikasi potensial x² + y² untuk medan ⟨2x, 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi dengan nilai numerik; verifikasi memakai gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab D Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Finding Potential Functions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya komponen pertama sehingga kekeliruan fungsi sisa lolos.</p>

  </details>

  <details>
  <summary><h3>D. Urutan integrasi yang berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan integrasi, lalu menjelaskan kesamaan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi mulai dari Q</li>
    <li>Kesamaan potensial hingga tetapan</li>
    <li>Contoh F = ⟨y², 2x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian potensial dapat dimulai dari komponen kedua, dan hasilnya sama hingga tetapan. Pilihan urutan ditentukan oleh komponen yang lebih mudah diintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih komponen yang lebih mudah, lalu integralkan, kemudian tentukan fungsi sisanya, misalnya F = ⟨y², 2x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y², 2x y⟩ memberi φ = x y² baik dari komponen pertama maupun kedua. Latihan: kerjakan medan ⟨2x y², 2x² y⟩ dengan kedua urutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan urutan untuk medan tiga komponen; urutannya dibahas pada latihan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 mencari potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua urutan memberi potensial yang berbeda fungsi, bukan hanya berbeda tetapan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang gagal pada langkah fungsi sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kegagalan, lalu menyimpulkan medan tidak konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sisa yang memuat dua peubah</li>
    <li>Kesimpulan medan tidak konservatif</li>
    <li>Contoh F = ⟨x² − y x, y² − x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila fungsi sisa yang diperoleh memuat peubah yang seharusnya sudah hilang, medan itu tidak konservatif. Kegagalan pada langkah ini setara dengan gagal uji turunan silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan langkah integrasi, lalu periksa bentuk fungsi sisanya, kemudian simpulkan sifat medannya, misalnya medan bergagal uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada F = ⟨x² − y x, y² − x y⟩ fungsi sisa memuat x sehingga tidak ada potensial. Latihan: periksa medan ⟨x y, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kegagalan pada medan tiga komponen; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pencarian potensial. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 prosedur potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan potensial pada medan tidak konservatif dengan mengabaikan peubah sisa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Potensial hingga Konstanta dan Energi Potensial</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemilihan acuan energi yang baku untuk setiap sistem fisika; acuan ditetapkan menurut kebutuhan soal.</p>

<p><strong>Catatan:</strong> Bab ini membahas kebebasan konstanta potensial dan kaitannya dengan titik acuan energi.</p>

  <details>
  <summary><h3>A. Penambahan konstanta pada potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan konstanta, lalu menunjukkan hasil kerjanya tidak berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebebasan konstanta</li>
    <li>Gradien yang tidak terpengaruh</li>
    <li>Contoh φ = x² y + C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial hanya tertentu sampai sebuah konstanta karena turunan konstanta itu nol. Penambahan konstanta tidak mengubah medan yang dihasilkan maupun kerja antara dua titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tambahkan konstanta pada potensial, lalu hitung gradiennya, kemudian periksa medannya tetap, misalnya φ = x² y + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x² y + 5 memberi medan yang sama dengan x² y − 2. Latihan: periksa gradien potensial x y + 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan konstanta berdasarkan syarat batas; pemilihan itu bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 6 dan Subbab A Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tetapan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konstanta mengubah medan sehingga hasil ujinya berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Memilih titik acuan energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih acuan, lalu menyesuaikan konstanta potensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan sebagai titik potensial nol</li>
    <li>Penyesuaian konstanta</li>
    <li>Contoh pegas dengan acuan di simpangan nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik acuan energi ditetapkan sebagai tempat potensial bernilai nol. Konstanta potensial disesuaikan agar nilai di titik acuan itu benar-benar nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik acuannya, lalu hitung potensial di titik itu, kemudian sesuaikan konstantanya, misalnya pegas dengan acuan di simpangan nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial pegas −k x²/2 sudah nol di x = 0 sehingga konstantanya nol. Latihan: sesuaikan konstanta bila acuannya di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas acuan pada medan dengan singularitas; acuan selalu dipilih di titik halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kerja pegas Buku 24 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 acuan energi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih acuan di titik yang tidak termasuk domain medan.</p>

  </details>

  <details>
  <summary><h3>C. Energi potensial sebagai fungsi negatif kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keduanya, lalu menghitung kerja dari energi potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan U dan φ yang bertanda berlawanan</li>
    <li>Kerja sebagai penurunan energi</li>
    <li>Contoh gravitasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi potensial fisika biasanya ditulis sebagai negatif potensial matematis, sehingga kerja medan sama dengan penurunan energi potensial. Tanda itu perlu disepakati sebelum perhitungan dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan konvensinya, lalu hitung energi potensialnya, kemudian turunkan kerjanya, misalnya gravitasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi potensial gravitasi m g y memberi kerja −m g Δy saat benda naik. Latihan: hitung kerja gravitasi untuk kenaikan 4 meter dengan m g = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi potensial listrik secara rinci; contohnya ada pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kerja gravitasi Buku 24 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Potential Constants and Reference Points*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda antara energi potensial dan potensial matematis.</p>

  </details>

  <details>
  <summary><h3>D. Potensial dengan acuan di tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih acuan jauh, lalu menjelaskan akibatnya pada nilai potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan di tak hingga</li>
    <li>Potensial yang menuju nol</li>
    <li>Contoh gravitasi Newton</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan yang melemah jauh dari pusat, acuan sering dipilih di tak hingga agar potensial di sana nol. Nilai potensial lalu menjadi negatif di dekat pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih acuan di tak hingga, lalu hitung potensialnya, kemudian periksa tandanya di dekat pusat, misalnya gravitasi Newton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial gravitasi Newton −G M/r bernilai nol di tak hingga dan negatif di r berhingga. Latihan: tentukan tanda potensial listrik muatan positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang tidak melemah di tak hingga; contoh memakai medan berpangkat negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab E Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tetapan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih acuan di tak hingga untuk medan yang tidak melemah di sana.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: acuan yang membuat potensial tak terdefinisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan acuan, lalu memilih acuan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan di titik singular</li>
    <li>Konstanta yang tidak berhingga</li>
    <li>Contoh medan 1/r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan yang diletakkan pada titik singular membuat potensial tak terdefinisi di sana. Acuan seperti itu harus diganti titik halus lain dalam domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kehalusan titik acuannya, lalu hitung potensialnya, kemudian ganti acuan bila perlu, misalnya medan 1/r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: acuan di r = 0 untuk potensial −1/r tidak sah sehingga acuan dipindah ke r = 1. Latihan: pilih acuan sah untuk potensial ln r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran acuan secara rinci; pergeseran hanya mengubah konstanta.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian konstanta potensial. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 acuan energi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai acuan pada singularitas sehingga nilai potensialnya tak berhingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbedaan Potensial dan Kerja antara Dua Titik</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal teorema dasar integral garis; pembuktiannya disarikan melalui aturan rantai.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa kerja hanya bergantung ujung melalui selisih nilai potensial.</p>

  <details>
  <summary><h3>A. Rumus kerja melalui selisih potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus, lalu menghitung kerja tanpa integral garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus W = φ(B) − φ(A)</li>
    <li>Ketergantungan hanya pada ujung</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan konservatif, kerja dari A ke B sama dengan selisih nilai potensial di kedua titik. Rumus itu menghapus kebutuhan menghitung integral garis sepanjang lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan potensialnya, lalu hitung nilainya di kedua ujung, kemudian kurangkan, misalnya F = ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ dari (0, 0) ke (1, 2) memberi 1 + 4 − 0 = 5. Latihan: hitung dari (1, 1) ke (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan tidak konservatif; rumus hanya berlaku pada medan konservatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan kerja Buku 24 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 teorema dasar integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan nilai potensial dengan urutan terbalik sehingga tandanya salah.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakbergantungan pada lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat rumus, lalu memilih lintasan paling mudah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua lintasan memberi hasil sama</li>
    <li>Pemilihan lintasan termudah</li>
    <li>Contoh lintasan berliku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena hasilnya hanya bergantung ujung, lintasan berliku boleh diganti lintasan lurus tanpa mengubah hasil. Penggantian itu mempercepat perhitungan manual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan medannya konservatif, lalu pilih lintasan termudah, kemudian hitung integralnya, misalnya lintasan berliku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ pada lintasan berliku dari (0, 0) ke (1, 2) tetap memberi 5. Latihan: pilih lintasan termudah dari (0, 1) ke (2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian lintasan pada daerah berlubang; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemilihan lintasan Buku 24 Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 teorema dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti lintasan pada medan nonkonservatif sehingga hasilnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Kerja pada lintasan tertutup sebagai pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus, lalu menunjukkan kerja tertutup nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih potensial nol pada ujung sama</li>
    <li>Pemeriksaan kerja tertutup</li>
    <li>Contoh kurva tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan tertutup, titik awal dan akhirnya sama sehingga selisih potensialnya nol. Hasil itu memberi pemeriksaan cepat pada setiap perhitungan kerja tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali lintasan tertutupnya, lalu hitung selisih potensialnya, kemudian simpulkan hasilnya nol, misalnya kurva tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ pada segitiga tertutup mana pun memberi kerja 0. Latihan: periksa medan ⟨3x², 3y²⟩ pada persegi tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan tertutup yang memotong singularitas; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan lintasan tertutup Buku 24 Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Fundamental Theorem for Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja tertutup per segmen lalu lupa bahwa ujungnya sama.</p>

  </details>

  <details>
  <summary><h3>D. Beda potensial dan beda energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keduanya, lalu memakai satuan sebagai penanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial matematis dan energi fisika</li>
    <li>Satuan yang berbeda</li>
    <li>Contoh potensial listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial matematis bersatuan medan kali panjang, sedangkan energi potensial fisika bersatuan energi. Pada kasus listrik, potensial bersatuan volt dan energinya joule.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan besaran yang dicari, lalu pilih rumusnya, kemudian periksa satuannya, misalnya potensial listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial listrik 5 volt pada muatan 2 coulomb memberi energi 10 joule. Latihan: hitung energi untuk muatan 3 coulomb pada potensial yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbedaan potensial dan beda potensial secara istilah; keduanya dipakai bergantian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan satuan Buku 24 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 teorema dasar integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan potensial dengan energi karena rumusnya mirip.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kerja yang tampak bergantung lintasan karena salah potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak penyebab, lalu menghitung ulang potensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial yang tidak lolos verifikasi</li>
    <li>Hasil yang tampak berbeda</li>
    <li>Contoh potensial dengan fungsi sisa hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kerja yang tampak bergantung lintasan sering berasal dari potensial yang salah, misalnya fungsi sisa yang diabaikan. Verifikasi gradien potensial memunculkan kekeliruan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama verifikasi potensialnya, lalu hitung ulang selisihnya, kemudian bandingkan dengan integral langsung, misalnya potensial dengan fungsi sisa hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x y yang ditulis tanpa fungsi sisa tetap benar, tetapi potensial x² yang diabaikan suku y² memberi hasil salah. Latihan: verifikasi potensial medan ⟨2x y, x² + 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelacakan galat numerik; pelacakan dilakukan pada bentuk potensialnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian selisih potensial. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 teorema dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan lintasannya padahal potensial yang dipakai salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi: Gravitasi, Pegas, dan Potensial Listrik</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan hukum fisika dari prinsip pertama; bentuk medan dipakai sebagai titik tolak.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan potensial skalar pada tiga sistem gaya yang paling lazim.</p>

  <details>
  <summary><h3>A. Potensial gravitasi dekat permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensial, lalu memakainya untuk kerja angkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan ⟨0, −m g⟩</li>
    <li>Potensial m g y</li>
    <li>Contoh massa 2 kg dengan g = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial gravitasi dekat permukaan berbentuk m g y dengan acuan di ketinggian nol. Kerja angkat sama dengan kenaikan potensial itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medannya, lalu cari potensialnya, kemudian hitung selisihnya, misalnya massa 2 kg dengan g = 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda 2 kg yang naik 3 m mengalami kenaikan potensial 60 joule. Latihan: hitung untuk kenaikan 5 m pada massa 1,5 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan g terhadap ketinggian; g dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 8 dan kerja gravitasi Buku 24 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 penerapan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda potensial sehingga kerja angkat menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Potensial pegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan potensial pegas, lalu menghitung kerja pelepasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial −k x²/2 atau k x²/2</li>
    <li>Pilihan acuan di titik setimbang</li>
    <li>Contoh k = 2 dan x = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial pegas berbentuk kuadrat simpangan sehingga simetris terhadap titik setimbang. Kerja pelepasan dari simpangan x ke nol sama dengan energi yang tersimpan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih acuan di titik setimbang, lalu tuliskan potensialnya, kemudian hitung selisihnya, misalnya k = 2 dan x = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas k = 2 pada simpangan 3 menyimpan energi 9 joule. Latihan: hitung energi pada simpangan 4 dengan k = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pegas tak linear; contoh memakai pegas linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 7 dan kerja pegas Buku 24 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 potensial fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan potensial pegas berpangkat satu sehingga energinya salah.</p>

  </details>

  <details>
  <summary><h3>C. Potensial listrik satu muatan titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensial, lalu menjelaskan tandanya untuk muatan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial k q/r</li>
    <li>Tanda mengikuti muatan</li>
    <li>Contoh muatan positif dan negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial listrik satu muatan titik berbentuk k q/r dengan acuan di tak hingga. Tandanya mengikuti tanda muatan sumbernya sehingga muatan negatif memberi potensial negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan muatannya, lalu hitung potensialnya pada jarak tertentu, kemudian periksa tandanya, misalnya muatan positif dan negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: muatan positif memberi potensial 9 volt pada jarak tertentu bila k q/r = 9. Latihan: tentukan tanda potensial muatan negatif pada jarak yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas superposisi beberapa muatan; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 7 dan medan kebalikan jarak Buku 23 Bab 8. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Physical Potentials*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda muatan sehingga potensial negatif ditulis positif.</p>

  </details>

  <details>
  <summary><h3>D. Medan gravitasi Newton dan potensialnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan potensial, lalu menghitung kerja jatuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan −G M r̂/r²</li>
    <li>Potensial −G M/r</li>
    <li>Contoh kerja jatuh dari jarak jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gravitasi Newton berbentuk −G M r̂/r² dan potensialnya −G M/r dengan acuan di tak hingga. Kerja medan saat benda jatuh sama dengan penurunan potensialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan potensialnya, lalu hitung nilainya di kedua jarak, kemudian kurangkan, misalnya kerja jatuh dari jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial −G M/r bernilai nol di tak hingga dan negatif di jarak berhingga sehingga jatuh menurunkan potensial. Latihan: hitung selisih potensial antara r = 2R dan r = R.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi orbit; perhitungannya dibatasi pada selisih potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab D Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 penerapan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada potensial gravitasi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: potensial gabungan beberapa sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan potensial, lalu menjelaskan mengapa penjumlahannya skalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan skalar potensial</li>
    <li>Titik dengan potensial nol</li>
    <li>Contoh dua muatan berlawanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial dari beberapa sumber dijumlahkan secara skalar, bukan vektor, karena potensial adalah besaran skalar. Penjumlahan itu memudahkan pencarian titik dengan potensial nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung potensial tiap sumber, lalu jumlahkan secara aljabar, kemudian cari titik nolnya, misalnya dua muatan berlawanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua muatan sama besar berlawanan tanda memberi potensial nol pada bidang pembagi tegak lurus. Latihan: tentukan potensial di titik tengah dua muatan positif sama besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan resultan pada kasus itu; pembahasannya dibatasi pada potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A sampai D serta menutup rangkaian aplikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 potensial fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan potensial secara vektor sehingga hasilnya salah arah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Medan Nonkonservatif: Contoh dan Kriteria Penolakannya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan medan yang gagal hanya pada domain berlubang; bentuk itu menjadi isi Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan medan yang gagal diuji konservatif beserta alasannya masing-masing.</p>

  <details>
  <summary><h3>A. Kegagalan uji turunan silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak penyebab kegagalan, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan silang yang berbeda</li>
    <li>Tafsir ketergantungan lintasan</li>
    <li>Contoh ⟨x² − y x, y² − x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang turunan silangnya berbeda tidak konservatif sehingga kerjanya bergantung lintasan. Selisih turunan itu sendiri menjadi ukuran putaran lokal medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan silangnya, lalu cari selisihnya, kemudian tafsirkan akibatnya, misalnya ⟨x² − y x, y² − x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada F = ⟨x² − y x, y² − x y⟩ selisih turunan silangnya y − x sehingga medannya tidak konservatif. Latihan: uji medan ⟨x y, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas besar selisih sebagai ukuran putaran; ukurannya ada pada Buku 23 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan tafsir putaran Buku 23 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan bukan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan konservatif karena satu turunan silang kebetulan sama.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan uji curl pada medan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjuk komponen curl yang gagal, lalu menjelaskan arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen curl bukan nol</li>
    <li>Arah sumbu putar</li>
    <li>Contoh ⟨0, x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan ruang yang gagal uji curl memiliki paling sedikit satu komponen curl bukan nol. Komponen itu menunjukkan arah sumbu putaran medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tandai komponen yang gagal, kemudian tafsirkan arah putarnya, misalnya ⟨0, x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0, x, 0⟩ memiliki curl ⟨0, 0, 1⟩ sehingga putarannya searah sumbu z. Latihan: uji medan ⟨z, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan komponen curl dengan sirkulasi; hubungan itu ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 4 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 penolakan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan ruang konservatif karena komponen curl pertamanya nol.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria penolakan potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kriteria, lalu memakainya untuk menolak pencarian potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji gagal berarti hentikan pencarian</li>
    <li>Kegagalan fungsi sisa sebagai penanda</li>
    <li>Contoh medan bergagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila uji turunan silang atau uji curl gagal, pencarian potensial harus dihentikan karena hasilnya tidak akan konsisten. Kegagalan pada langkah fungsi sisa menjadi penanda kedua yang setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan ujinya, lalu putuskan kelanjutannya, kemudian catat alasannya, misalnya medan bergagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, −x⟩ gagal uji sehingga pencarian potensialnya dihentikan sejak awal. Latihan: putuskan langkah untuk medan ⟨x y, x²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencarian potensial setempat pada medan bergagal; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta Subbab E Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: When No Potential Exists*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pencarian potensial meski uji sudah gagal.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh medan nonkonservatif pada kerja tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja tertutup, lalu menjelaskan hasil bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja tertutup bukan nol</li>
    <li>Tafsir energi yang hilang</li>
    <li>Contoh medan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan nonkonservatif, kerja satu putaran tertutup umumnya bukan nol sehingga energinya tidak kembali utuh. Hasil itu menjadi ciri yang mudah diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja putarannya, lalu periksa hasilnya, kemudian tafsirkan energinya, misalnya medan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada lingkaran satuan memberi kerja 2π sehingga energinya tidak kembali. Latihan: hitung untuk medan ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah energi yang berubah bentuk; tafsirannya dibatasi pada kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kerja tertutup Buku 24 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan bukan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kerja tertutup nol hanya karena lintasannya sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang gagal hanya pada sebagian wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi wilayah kegagalan, lalu menyesuaikan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan setempat</li>
    <li>Wilayah yang masih konservatif</li>
    <li>Contoh medan dengan suku kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan gagal uji hanya pada wilayah tertentu, misalnya di dekat sumbu koordinat. Kesimpulan konservatif masih dapat diambil pada wilayah lain yang ujinya lolos.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung selisih turunannya, lalu periksa tandanya per wilayah, kemudian batasi kesimpulannya, misalnya medan dengan suku kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan dengan selisih turunan x − y gagal pada x ≠ y namun lolos pada garis x = y. Latihan: tentukan wilayah lolos untuk selisih y − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyambungan wilayah; kesimpulan dibatasi per wilayah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan nonkonservatif. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 penolakan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut medan tidak konservatif di seluruh ruang hanya dari satu titik uji.</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan medan hambat dan medan putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua medan gagal, lalu menjelaskan beda gejala kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hambatan yang selalu berlawanan gerak</li>
    <li>Putaran yang bergantung lintasan</li>
    <li>Contoh dua medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan hambat dan medan putar sama-sama nonkonservatif tetapi gejalanya berbeda. Hambatan selalu mengurangi kerja, sedangkan medan putar dapat menambah atau mengurangi bergantung arah lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja kedua medan pada lintasan tertutup, lalu bandingkan tandanya, kemudian jelaskan gejalanya, misalnya dua medan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan hambat tetap memberi kerja negatif pada kedua arah, sedangkan medan ⟨−y, x⟩ memberi tanda berlawanan. Latihan: bandingkan pada lintasan lingkaran penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan hambat yang bergantung laju; contoh memakai hambatan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kerja hambatan Buku 24 Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes: When No Potential Exists*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap medan nonkonservatif selalu mengurangi kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Curl Nol tetapi Tidak Konservatif pada Domain Tak Simpel</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan bilangan lilit yang formal; pengamatan dibatasi pada sirkulasi satu lingkaran pengeliling.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis kasus khas ketika uji curl lolos tetapi potensial tetap tidak ada.</p>

  <details>
  <summary><h3>A. Medan kebalikan jarak sebagai contoh utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl dan sirkulasi, lalu menjelaskan pertentangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol di luar titik asal</li>
    <li>Sirkulasi 2π pada lingkaran pengeliling</li>
    <li>Contoh ⟨−y, x, 0⟩/r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan kebalikan jarak memiliki curl nol di semua titik di luar pusatnya tetapi sirkulasi 2π pada lingkaran pengeliling. Pertentangan itu menunjukkan uji curl tidak cukup pada domain berlubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung sirkulasi pengeliling, kemudian bandingkan hasilnya, misalnya ⟨−y, x, 0⟩/r².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol namun sirkulasinya pada lingkaran satuan 2π. Latihan: hitung sirkulasi medan itu pada lingkaran berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial sudut secara rinci; potensial setempatnya ada pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji curl Bab 4 dan domain berlubang Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain berlubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konservatif hanya dari curl nol tanpa menghitung sirkulasi pengeliling.</p>

  </details>

  <details>
  <summary><h3>B. Sebab kegagalan: lubang di dalam kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran lubang, lalu membedakan dua kurva pengeliling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang sebagai penghalang penyusutan</li>
    <li>Dua kurva yang tidak dapat disusutkan</li>
    <li>Contoh dua lingkaran sepusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan terjadi karena kurva pengeliling tidak dapat disusutkan melewati lubang. Dua lingkaran sepusat di sekitar lubang karena itu tidak dapat disamakan hasilnya dengan kurva yang tidak mengelilingi lubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai lubangnya, lalu periksa letak kurvanya, kemudian tentukan sifat hasilnya, misalnya dua lingkaran sepusat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran sepusat berjari-jari 1 dan 3 sama-sama memberi sirkulasi 2π, sedangkan lingkaran yang tidak memuat pusat memberi 0. Latihan: periksa lingkaran berpusat di (5, 0) berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyusutan kurva secara topologi; penjelasannya dibatasi gambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji yang menyesatkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kurva tertutup pada domain berlubang memberi hasil sama.</p>

  </details>

  <details>
  <summary><h3>C. Potensial setempat dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan potensial setempat, lalu menyebutkan batas berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial sudut kutub</li>
    <li>Potongan domain yang menghindari lubang</li>
    <li>Contoh sudut θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan kebalikan jarak memiliki potensial setempat berupa sudut kutub, tetapi fungsi itu melompat saat melewati potongan domain. Potensial itu karena itu hanya berlaku pada satu potongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih potongan domainnya, lalu tentukan potensial sudutnya, kemudian tentukan selang nilainya, misalnya sudut θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial θ berlaku pada 0 ≤ θ < 2π dan melompat 2π pada potongan. Latihan: tentukan selang nilai untuk potongan yang dimulai dari −π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyambungan potensial antarpotongan; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab D Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Curl-Free but Not Conservative*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potensial sudut sebagai fungsi menyeluruh tanpa potongan.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan praktis sebelum menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemeriksaan, lalu memakainya pada soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji curl dan sirkulasi pengeliling</li>
    <li>Pemeriksaan letak lubang</li>
    <li>Contoh medan serupa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menyimpulkan sifat konservatif, uji curl dijalankan bersama pemeriksaan sirkulasi pada satu kurva pengeliling. Kedua pemeriksaan itu menutup celah yang ditinggalkan uji curl saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan uji curl, lalu periksa sirkulasi pengelilingnya, kemudian simpulkan sifatnya, misalnya medan serupa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² lolos uji curl namun sirkulasinya 2π sehingga tidak konservatif. Latihan: periksa medan ⟨−y, x, 0⟩/(x² + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan untuk lubang berbentuk garis lengkung; contoh memakai lubang titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan uji curl Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 domain berlubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan sirkulasi sehingga medan berlubang dianggap konservatif.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan berlubang yang tetap konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua medan berlubang, lalu menjelaskan pembedanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan berlubang berpotensial</li>
    <li>Pembedaan melalui sirkulasi</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak semua medan pada domain berlubang bersifat tidak konservatif. Medan radial ⟨x, y⟩ tetap memiliki potensial meski domainnya berlubang, karena sirkulasi pengelilingnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung sirkulasi pengelilingnya, kemudian bandingkan dengan medan kebalikan jarak, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada lingkaran pengeliling memberi sirkulasi 0 sehingga tetap konservatif. Latihan: periksa medan ⟨2x, 2y⟩ pada lingkaran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan berlubang dengan banyak lubang; contoh memakai satu lubang titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus curl nol. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 uji yang menyesatkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak konservatif hanya karena domainnya berlubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Menemukan Potensial Langkah demi Langkah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan potensial pada medan bersingularitas; bentuk itu diuji pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini melatih prosedur pencarian potensial pada berbagai bentuk medan.</p>

  <details>
  <summary><h3>A. Latihan potensial polinomial dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial, lalu memverifikasinya dengan gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi komponen pertama</li>
    <li>Penentuan fungsi sisa</li>
    <li>Contoh F = ⟨2x + y, x + 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan polinomial dua peubah memberi potensial yang juga polinomial. Verifikasi dengan gradien memastikan fungsi sisanya sudah benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian verifikasi gradiennya, misalnya F = ⟨2x + y, x + 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x + y, x + 2y⟩ memiliki potensial x² + x y + y². Latihan: cari potensial medan ⟨3x², 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial berpangkat tinggi; latihan dibatasi derajat dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai prosedur Bab 6 dan uji Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan potensial tanpa memverifikasi gradiennya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan potensial dengan fungsi trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial, lalu memeriksa tanda turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan sinus dan kosinus</li>
    <li>Tanda yang berpasangan</li>
    <li>Contoh F = ⟨cos x, cos y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan komponen trigonometri memberi potensial yang juga trigonometri. Tanda pada turunannya perlu diperiksa karena turunan kosinus bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian verifikasi tandanya, misalnya F = ⟨cos x, cos y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨cos x, cos y⟩ memiliki potensial sin x + sin y. Latihan: cari potensial medan ⟨−sin x, −sin y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan campuran trigonometri dan polinomial; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan trigonometri Buku 09 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada turunan kosinus.</p>

  </details>

  <details>
  <summary><h3>C. Latihan potensial dengan fungsi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial, lalu memakai aturan hasil kali pada verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan eksponensial berpasangan</li>
    <li>Aturan hasil kali pada verifikasi</li>
    <li>Contoh F = ⟨e^{x}, e^{y}⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan komponen eksponensial memberi potensial eksponensial yang sederhana bila peubahnya terpisah. Verifikasi memakai aturan hasil kali bila komponennya saling memuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertamanya, lalu tentukan fungsi sisanya, kemudian verifikasi dengan aturan hasil kali, misalnya F = ⟨e^{x}, e^{y}⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨e^{x}, e^{y}⟩ memiliki potensial e^{x} + e^{y}. Latihan: cari potensial medan ⟨y e^{x y}, x e^{x y}⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial berbentuk logaritma eksponensial; bentuk itu jarang muncul.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan eksponensial Buku 09 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Potential Functions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan eksponensial campuran tanpa aturan hasil kali.</p>

  </details>

  <details>
  <summary><h3>D. Latihan potensial tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegralkan tiga komponen, lalu menentukan dua fungsi sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sisa dua tahap</li>
    <li>Verifikasi ketiga komponen</li>
    <li>Contoh F = ⟨2x, 2y, 2z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian potensial tiga peubah menuntut dua fungsi sisa yang ditentukan bertahap. Verifikasi dilakukan pada ketiga komponennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertama, lalu tentukan fungsi sisa pertama, kemudian fungsi sisa kedua, misalnya F = ⟨2x, 2y, 2z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y, 2z⟩ memiliki potensial x² + y² + z². Latihan: cari potensial medan ⟨y z, x z, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial dengan komponen silang rumit; contoh memakai bentuk terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan prosedur Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan hanya satu fungsi sisa sehingga komponen ketiga terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan potensial dan hitung kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keduanya, lalu menghitung kerja melalui selisih potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial sebagai alat hitung kerja</li>
    <li>Selisih nilai di kedua ujung</li>
    <li>Contoh medan polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah potensial ditemukan, kerja dihitung sebagai selisih nilainya di kedua ujung. Latihan gabungan ini menguji kedua keterampilan sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari potensialnya, lalu hitung nilainya di kedua ujung, kemudian kurangkan, misalnya medan polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x² + x y + y² memberi kerja 3 dari (0, 0) ke (1, 1). Latihan: hitung kerja medan ⟨2x + y, x + 2y⟩ dari (1, 0) ke (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja pada medan nonkonservatif; latihan dibatasi medan berpotensial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan potensial. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja dengan integral garis meski potensialnya sudah tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kekeliruan Umum dalam Uji dan Penulisan Potensial</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 dan Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti lupa fungsi sisa dan uji pada domain yang tidak sederhana.</p>

  <details>
  <summary><h3>A. Lupa menambahkan fungsi sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala, lalu memperbaiki potensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sisa yang hilang</li>
    <li>Gejala pada komponen kedua</li>
    <li>Contoh F = ⟨2x, 2y + 3⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial yang ditulis tanpa fungsi sisa sering gagal pada komponen kedua. Gejalanya berupa selisih tetap yang seharusnya masuk ke fungsi sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama verifikasi gradiennya, lalu cari selisih pada komponen kedua, kemudian tambahkan fungsi sisanya, misalnya F = ⟨2x, 2y + 3⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y + 3⟩ memiliki potensial x² + y² + 3y, bukan x² + y². Latihan: perbaiki potensial medan ⟨3x², 2y + 1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi sisa dua peubah; bentuk itu menandakan medan tidak konservatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai prosedur Bab 6 dan verifikasi Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan potensial hanya dari komponen pertama lalu berhenti.</p>

  </details>

  <details>
  <summary><h3>B. Menguji pada domain yang tidak simpel terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa domain, lalu menolak kesimpulan yang terlalu luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji lolos pada domain berlubang</li>
    <li>Kesimpulan yang harus dibatasi</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan silang atau uji curl yang lolos pada domain berlubang belum menjamin potensial menyeluruh. Kesimpulannya harus dibatasi pada potongan domain yang tidak memuat lubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa domainnya, lalu jalankan ujinya, kemudian batasi kesimpulannya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² lolos uji di luar pusat namun potensialnya hanya setempat. Latihan: periksa domain setengah bidang atas untuk medan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk domain lain selain lubang titik dan garis; contoh dibatasi dua bentuk itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan domain berlubang Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut potensial menyeluruh tanpa menyebut domain yang dipakai.</p>

  </details>

  <details>
  <summary><h3>C. Menukar pasangan turunan silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pasangan, lalu memperbaiki ujinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P_y dibandingkan dengan Q_x</li>
    <li>Gejala kegagalan palsu</li>
    <li>Contoh medan konservatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji yang benar membandingkan P_y dengan Q_x, bukan P_x dengan Q_y. Pasangan yang tertukar membuat medan konservatif tampak gagal uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pasangan turunannya, lalu hitung, kemudian bandingkan hasilnya, misalnya medan konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, x⟩ memiliki P_y = 1 dan Q_x = 1 sehingga lolos, bukan P_x = 0 dan Q_y = 0. Latihan: perbaiki uji untuk medan ⟨2x y, x²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan serupa pada uji curl; kesalahan itu disebut pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab B. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Potentials*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan komponen terhadap peubahnya sendiri sehingga ujinya membandingkan besaran yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap potensial berlaku pada medan nonkonservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak akibatnya, lalu menghentikan pemakaian potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih potensial yang tidak konsisten</li>
    <li>Gejala hasil berbeda tiap lintasan</li>
    <li>Contoh F = ⟨y, −x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemakaian potensial pada medan nonkonservatif memberi hasil yang berbeda dari integral langsung. Gejala itu terlihat saat dua lintasan berujung sama diberi hasil berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan ujinya, lalu hentikan pemakaian potensial bila gagal, kemudian hitung dengan integral garis, misalnya F = ⟨y, −x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, −x⟩ tidak memiliki potensial sehingga kerja harus dihitung langsung dan hasilnya 2π pada lingkaran satuan. Latihan: hitung langsung medan ⟨y, −x⟩ pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial setempat untuk medan semacam ini; bentuknya ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan potensial dari komponen pertama saja pada medan yang gagal uji.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekeliruan berganda, lalu memakai verifikasi gradien sebagai penentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tanda pada komponen berbeda</li>
    <li>Verifikasi gradien sebagai penentu</li>
    <li>Contoh potensial bertanda salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tanda pada dua komponen potensial dapat saling menutupi pada satu titik uji. Verifikasi gradien pada beberapa titik memunculkannya kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama verifikasi gradiennya, lalu uji di dua titik berbeda, kemudian perbaiki tandanya, misalnya potensial bertanda salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial −x² + y² memberi gradien ⟨−2x, 2y⟩ sehingga salah tanda pada komponen pertama medan ⟨2x, 2y⟩. Latihan: perbaiki potensial −x² − y² untuk medan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi otomatis; verifikasi dilakukan manual di dua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kekeliruan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa potensial hanya di satu titik sehingga kesalahan tanda lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Potensial Skalar pada Bidang: Analoga Dua Dimensi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa potensial vektor dua dimensi; bentuk itu di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini memindahkan gagasan potensial ke medan dua dimensi dengan tafsir geometrisnya.</p>

  <details>
  <summary><h3>A. Penulisan potensial bidang dan gradiennya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan potensial bidang, lalu mencocokkannya dengan medannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien dengan dua komponen</li>
    <li>Potensial sebagai fungsi dua peubah</li>
    <li>Contoh φ = x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang, potensial adalah fungsi dua peubah dan gradiennya memberi medan dengan dua komponen. Penulisan itu setara dengan kasus ruang yang komponen z-nya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan potensialnya, lalu hitung kedua turunan parsialnya, kemudian susun medannya, misalnya φ = x² − y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = x² − y² memberi medan ⟨2x, −2y⟩. Latihan: tentukan medan dari potensial x y + x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial bidang yang berasal dari fungsi implisit; contoh memakai bentuk eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 22 Bab 12 dan Subbab A Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 potensial bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan komponen z pada medan bidang, padahal komponennya hanya dua.</p>

  </details>

  <details>
  <summary><h3>B. Tafsir geometris medan potensial bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arah medan, lalu menghubungkannya dengan kontur potensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan tegak lurus kontur</li>
    <li>Arah dari kontur rendah ke tinggi</li>
    <li>Contoh pelana φ = x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan potensial bidang tegak lurus garis konturnya dan berarah menuju kenaikan potensial tercepat. Pada potensial pelana, arah itu berubah di sekitar titik pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar konturnya, lalu tentukan arah tegak lurusnya, kemudian cocokkan dengan medannya, misalnya pelana φ = x² − y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontur x² − y² = tetap berupa hiperbola sehingga medan ⟨2x, −2y⟩ mengarah keluar sepanjang sumbu x dan masuk sepanjang sumbu y. Latihan: gambar arah medan untuk φ = x y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik pelana secara rinci; pelana hanya dipakai sebagai contoh arah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kontur Buku 22 Bab 12. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 analogi dua dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar medan sejajar kontur, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>C. Aliran potensial dan fungsi arus pendahuluan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebut pasangan fungsi, lalu menjelaskan hubungannya dengan medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan potensial dan fungsi arus</li>
    <li>Medan sebagai gradien potensial</li>
    <li>Contoh aliran seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kajian aliran dua dimensi, potensial dipasangkan dengan fungsi arus yang konturnya tegak lurus. Medan kecepatan diperoleh sebagai gradien potensialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih potensialnya, lalu hitung medannya, kemudian gambarkan kontur pasangannya, misalnya aliran seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x memberi medan seragam ⟨1, 0⟩ dengan kontur tegak. Latihan: tentukan medan dari potensial y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi arus secara rinci; fungsi itu hanya disebut sebagai pasangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan seragam Buku 22 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Two-Dimensional Potentials*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran potensial dan fungsi arus sehingga medannya salah.</p>

  </details>

  <details>
  <summary><h3>D. Potensial bidang dari integral garis titik acuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensial, lalu memverifikasinya dengan gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral garis dari titik acuan</li>
    <li>Hasil yang tidak bergantung lintasan</li>
    <li>Contoh medan ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial bidang dapat dihitung melalui integral garis dari titik acuan tetap ke titik sebarang. Hasilnya tidak bergantung lintasan bila medannya konservatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik acuannya, lalu integralkan sepanjang lintasan mudah, kemudian verifikasi gradiennya, misalnya ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral dari (0, 0) ke (a, b) pada medan ⟨2x, 2y⟩ memberi a² + b². Latihan: hitung untuk medan ⟨3x², 3y²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik acuan di luar domain; acuan selalu dipilih di dalam domain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 potensial bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan integral yang memotong singularitas medan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: potensial bidang yang tidak dapat dinyatakan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai bentuk alternatif, lalu memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial berbentuk sudut</li>
    <li>Bentuk alternatif melalui tangen</li>
    <li>Contoh θ = arctan(y/x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian potensial bidang hanya dapat ditulis dengan fungsi sudut atau fungsi invers trigonometri. Bentuk alternatif itu diverifikasi dengan gradien seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis bentuk alternatifnya, lalu hitung gradiennya, kemudian bandingkan dengan medan, misalnya θ = arctan(y/x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial arctan(y/x) memberi medan ⟨−y, x⟩/(x² + y²). Latihan: verifikasi potensial arctan(x/y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cabang fungsi invers trigonometri; cabangnya diatur oleh potongan domain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian potensial bidang. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 analogi dua dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi sudut tanpa memotong domain sehingga nilainya melompat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Peta Keputusan: Uji Konservatif atau Hitung Lintasan Langsung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa peta keputusan untuk integral permukaan; peta itu ada pada Buku 28 Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menyusun urutan langkah memilih antara menghitung integral langsung dan memakai potensial.</p>

  <details>
  <summary><h3>A. Peta keputusan empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan peta, lalu memilih metode pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah uji sifat medan</li>
    <li>Langkah pemeriksaan domain</li>
    <li>Contoh soal dua metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan dimulai dari uji sifat medan, lalu pemeriksaan domain, kemudian pemilihan metode. Urutan itu mencegah pemakaian potensial pada medan yang tidak memenuhinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan ujinya, lalu periksa domainnya, kemudian pilih metode sesuai hasilnya, misalnya dua soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ lolos uji sehingga kerja dihitung lewat potensial, sedangkan ⟨−y, x⟩ dihitung langsung. Latihan: putuskan metode untuk medan ⟨y z, x z, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas waktu tempuh perhitungan; pemilihan didasarkan pada sifat medan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 strategi perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih potensial lebih dulu lalu baru menguji medannya.</p>

  </details>

  <details>
  <summary><h3>B. Kapan integral langsung lebih cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai beban hitung, lalu memilih integral langsung pada kasus tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi sederhana</li>
    <li>Lintasan pendek dan lurus</li>
    <li>Contoh medan nonkonservatif pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral langsung lebih cepat bila lintasannya sederhana dan medannya tidak konservatif. Pada kasus seperti itu pencarian potensial hanya membuang waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai bentuk lintasannya, lalu periksa sifat medannya, kemudian pilih integral langsung bila sesuai, misalnya medan nonkonservatif pada ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada ruas lurus dari (0, 0) ke (1, 1) dihitung langsung dan memberi 0. Latihan: hitung medan yang sama pada ruas tegak dari (1, 0) ke (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pencarian potensial meski medannya gagal uji.</p>

  </details>

  <details>
  <summary><h3>C. Kapan potensial lebih cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai beban hitung, lalu memilih potensial pada kasus berliku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan berliku atau bersegmen banyak</li>
    <li>Medan konservatif yang sudah diketahui</li>
    <li>Contoh lintasan majemuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial lebih cepat bila lintasannya berliku atau terdiri atas banyak segmen. Selisih nilai potensial di kedua ujung menggantikan seluruh perhitungan segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan medannya konservatif, lalu cari potensialnya, kemudian hitung selisihnya, misalnya lintasan majemuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ pada lintasan lima segmen dari (0, 0) ke (1, 2) cukup dihitung dengan selisih potensial 5. Latihan: hitung medan ⟨3x², 3y²⟩ pada lintasan serupa dari (0, 0) ke (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencarian potensial yang sulit; contoh memakai potensial sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 8. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Choosing a Method*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tiap segmen meski medannya konservatif dan potensialnya tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan pada medan dengan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa singularitas, lalu menyesuaikan pilihan metodenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di dalam lintasan</li>
    <li>Pemilihan metode yang harus diubah</li>
    <li>Contoh lingkaran pengeliling</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan singularitas di dalam lintasan tidak dapat diselesaikan dengan potensial menyeluruh. Pilihan metodenya bergeser ke perhitungan langsung atau pemecahan lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu periksa letaknya terhadap lintasan, kemudian pilih metode yang sesuai, misalnya lingkaran pengeliling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² pada lingkaran pengeliling harus dihitung langsung dan memberi 2π. Latihan: tentukan metode untuk lingkaran yang tidak memuat pusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan lintasan di titik singular; bentuk itu ada pada Buku 24 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 strategi perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potensial sudut tanpa memotong domain sehingga hasilnya melompat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: peta keputusan yang keliru karena uji cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa uji cepat, lalu memakai uji lengkap sebelum memutuskan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cepat dua lintasan yang menyesatkan</li>
    <li>Perlunya uji turunan atau curl</li>
    <li>Contoh medan serupa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat dengan dua lintasan dapat menyesatkan bila lintasan yang dipilih kebetulan memberi hasil sama. Uji turunan silang atau uji curl harus dijalankan sebelum metode dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan uji cepat, lalu lengkapi dengan uji turunan, kemudian putuskan metodenya, misalnya medan serupa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x + 0,01y, y⟩ memberi hasil hampir sama pada dua lintasan namun gagal uji turunan silang. Latihan: putuskan metode untuk medan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas toleransi galat uji cepat; keputusan memakai uji turunan yang bersifat pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian peta keputusan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih potensial berdasarkan dua lintasan uji yang kebetulan sama.</p>

  </details>

  <details>
  <summary><h3>F. Peta keputusan untuk medan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan peta pada medan ruang, lalu memilih metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji curl tiga komponen</li>
    <li>Pemilihan metode lintasan ruang</li>
    <li>Contoh dua medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan ruang, peta keputusan memakai uji curl sebelum pemilihan metode. Medan dengan curl nol dan domain simpel terhubung diselesaikan lewat potensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa domainnya, kemudian pilih metodenya, misalnya dua medan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga dihitung lewat potensial x y z. Latihan: putuskan metode untuk medan ⟨z, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan ruang bersingularitas garis; bentuk itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Choosing a Method*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji dua dimensi pada medan ruang sehingga komponen z terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Medan Konservatif</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan pada medan dengan potensial trigonometri invers; bentuk itu ada pada Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan uji, pencarian potensial, dan perhitungan kerja dalam satu rangkaian.</p>

  <details>
  <summary><h3>A. Latihan uji cepat tiga medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji tiga medan, lalu mengurutkannya menurut sifatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pada tiga medan berbeda</li>
    <li>Pengurutan hasil uji</li>
    <li>Contoh polinomial, trigonometri, dan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta uji cepat pada tiga medan sekaligus. Pengurutan hasilnya memudahkan pemilihan medan yang layak dicari potensialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji tiap medan, lalu tandai yang lolos, kemudian urutkan hasilnya, misalnya polinomial, trigonometri, dan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di antara ⟨2x, 2y⟩, ⟨cos x, cos y⟩, dan ⟨−y, x⟩ hanya dua medan pertama yang lolos uji. Latihan: uji medan ⟨y², 2x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan bersingularitas; latihan dibatasi medan halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu komponen curl lalu menyimpulkan hasilnya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan potensial dan kerja pada lintasan berliku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial, lalu menghitung kerja lintasan berliku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial sebagai jalan pintas</li>
    <li>Lintasan berliku yang diganti ruas</li>
    <li>Contoh tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja pada lintasan berliku dihitung melalui potensial bila medannya konservatif. Hasilnya diperiksa dengan integral langsung pada salah satu segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari potensialnya, lalu hitung selisihnya, kemudian periksa dengan satu segmen, misalnya lintasan tiga segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ pada lintasan tiga segmen dari (0, 0) ke (2, 1) memberi 5. Latihan: hitung medan ⟨3x², 3y²⟩ pada lintasan serupa dari (0, 0) ke (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan seluruh segmen; pemeriksaan cukup pada satu segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung per segmen meski potensialnya sudah tersedia.</p>

  </details>

  <details>
  <summary><h3>C. Latihan medan yang gagal uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak pencarian potensial, lalu menghitung langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penolakan berdasarkan uji</li>
    <li>Perhitungan langsung pada ruas</li>
    <li>Contoh tiga medan gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang gagal uji tidak memiliki potensial sehingga perhitungannya dilakukan langsung. Latihan ini melatih keputusan berhenti sebelum waktu terbuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan ujinya, lalu hentikan pencarian, kemudian hitung langsung, misalnya tiga medan gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ gagal uji dan pada ruas dari (0, 0) ke (1, 0) memberi 0. Latihan: hitung medan ⟨x² − y, y² − x⟩ pada ruas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang gagal hanya pada sebagian wilayah; bentuk itu ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 10. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Conservative Fields*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari potensial pada medan yang sudah diketahui gagal uji.</p>

  </details>

  <details>
  <summary><h3>D. Latihan potensial tiga peubah dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial ruang, lalu memverifikasi ketiga komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi bertahap tiga komponen</li>
    <li>Verifikasi gradien lengkap</li>
    <li>Contoh F = ⟨y z, x z, x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian potensial ruang memerlukan integrasi bertahap dan verifikasi ketiga komponen. Kekeliruan pada satu komponen langsung terlihat pada gradiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertama, lalu lanjutkan ke komponen berikutnya, kemudian verifikasi gradiennya, misalnya F = ⟨y z, x z, x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y z, x z, x y⟩ memiliki potensial x y z. Latihan: cari potensial medan ⟨2x y z, x² z, x² y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial ruang dengan komponen silang rumit; contoh memakai bentuk terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memverifikasi hanya komponen pertama sehingga komponen lain terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan uji, potensial, dan laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji, potensial, kerja, verifikasi, kesimpulan</li>
    <li>Pemeriksaan tiap bagian</li>
    <li>Contoh laporan medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan memuat uji medan, potensial, kerja, verifikasi, dan kesimpulan. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan hasil ujinya, lalu potensialnya, kemudian kerjanya dan verifikasinya, misalnya laporan medan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat uji lolos, potensial x y z, kerja 1 dari (0, 0, 0) ke (1, 1, 1), dan verifikasi gradien. Latihan: susun laporan untuk medan ⟨2x, 2y, 2z⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan potensial tanpa verifikasi gradien sehingga kesalahan tidak terlacak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Persiapan Teorema Vektor melalui Medan Konservatif</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan teorema; pernyataannya ada pada Buku 26 dan Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan sifat konservatif dengan teorema Green dan Stokes berikutnya.</p>

  <details>
  <summary><h3>A. Sifat konservatif sebagai kasus khusus teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan, lalu menempatkan sifat konservatif pada teorema yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol sebagai syarat</li>
    <li>Teorema Stokes pada permukaan tertentu</li>
    <li>Contoh medan konservatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat konservatif dapat dipandang sebagai kasus khusus teorema Stokes ketika curl medannya nol. Integral permukaan curl menjadi nol sehingga integral garisnya hanya bergantung ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu terapkan teoremanya, kemudian simpulkan sifat garisnya, misalnya medan konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga integral garisnya hanya bergantung ujung. Latihan: jelaskan akibatnya untuk medan ⟨2x, 2y, 2z⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji curl Bab 4 dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 jembatan teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teorema Stokes hanya berlaku pada medan konservatif.</p>

  </details>

  <details>
  <summary><h3>B. Potensial dan integral lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu menghubungkannya dengan teorema daerah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja tertutup nol</li>
    <li>Pengaitan dengan integral luasan</li>
    <li>Contoh lingkaran bersingularitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan konservatif, integral tertutupnya nol sehingga integral luas pada teorema Green juga nol. Kasus berlubang menjadi pengecualian yang dibahas pada Buku 26.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hubungkan dengan integral luasnya, kemudian simpulkan hasil garisnya, misalnya lingkaran bersingularitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ memberi integral luas nol dan integral garis tertutup nol, sedangkan ⟨−y, x, 0⟩/r² memberi pengecualian. Latihan: jelaskan kasus medan ⟨x, −y⟩ pada lingkaran berpusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema Green untuk daerah berlubang; bentuknya ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 menuju teorema integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil nol selalu berlaku meski medan memiliki singularitas di dalam daerah.</p>

  </details>

  <details>
  <summary><h3>C. Peta pemakaian potensial pada buku berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan potensial pada peta buku, lalu menyebutkan pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial pada perhitungan kerja</li>
    <li>Potensial pada teorema Stokes</li>
    <li>Contoh tiga soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial dipakai untuk menghitung kerja, menjelaskan sifat konservatif, dan menyederhanakan teorema Stokes. Peta itu memperlihatkan kelanjutan bahasan ke buku berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali jenis soalnya, lalu tentukan peran potensialnya, kemudian pilih buku rujukannya, misalnya tiga soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal kerja berliku diselesaikan dengan selisih potensial, sedangkan soal permukaan memakai teorema Stokes. Latihan: tempatkan soal sirkulasi tertutup pada buku yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial vektor; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan peta jembatan Buku 24 Bab 17. Sumber: MIT OpenCourseWare 18.02SC, *Notes: From Potentials to Integral Theorems*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan soal permukaan pada buku potensial sehingga metodenya salah.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan yang harus dihindari saat melanjutkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebut kesalahan, lalu menjelaskan akibatnya pada teorema berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tanpa memeriksa domain</li>
    <li>Potensial setempat dipakai menyeluruh</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling berbahaya saat melanjutkan adalah memakai potensial setempat sebagai potensial menyeluruh. Kesalahan itu membuat teorema berikutnya memberi hasil yang bertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa domainnya, lalu tentukan keberlakuan potensialnya, kemudian sesuaikan pemakaian teoremanya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai potensial sudut tanpa potongan membuat sirkulasi medan kebalikan jarak tampak nol. Latihan: jelaskan hasil yang benar untuk lingkaran pengeliling.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyambungan potensial; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 jembatan teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan potongan domain sehingga hasil teoremanya bertentangan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: teorema yang tetap berlaku tanpa potensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan peran potensial, lalu menjelaskan teorema yang tidak memerlukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema tanpa syarat konservatif</li>
    <li>Peran potensial sebagai penyederhana</li>
    <li>Contoh teorema Gauss</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian teorema vektor berlaku tanpa syarat konservatif sehingga potensial bukan prasyaratnya. Potensial hanya berperan sebagai penyederhana pada kasus khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan teoremanya, lalu periksa syaratnya, kemudian tentukan peran potensialnya, misalnya teorema Gauss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema Gauss berlaku untuk medan mana pun yang halus sehingga potensial tidak diperlukan. Latihan: tentukan peran potensial pada teorema Green bentuk sirkulasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan teorema. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 menuju teorema integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut syarat konservatif pada teorema yang tidak memerlukannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Menghitung Potensial dan Kerja pada Model Fisika</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada medan gaya bidang konservatif berkomponen polinomial dan satu titik acuan energi yang sudah diberikan.</p>

<p><strong>Catatan:</strong> Bab ini menuntun analisis lengkap satu sistem gaya dari uji konservatif sampai energi potensialnya. Spesifikasi kasus: satu medan gaya bidang berkomponen polinomial dengan acuan energi yang ditetapkan pada soal.</p>

  <details>
  <summary><h3>A. Membaca model gaya kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca model, lalu menyebutkan besaran yang akan dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen gaya kasus</li>
    <li>Besaran yang dicari</li>
    <li>Contoh F = ⟨3x², 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kasus menyajikan medan gaya bidang dan satu titik acuan energi. Besaran yang dicari adalah potensial, kerja antara dua titik, dan energi potensial pada titik tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponen gayanya, lalu catat acuan energinya, kemudian susun daftar besaran yang dicari, misalnya F = ⟨3x², 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model F = ⟨3x², 2y⟩ dengan acuan di (0, 0) meminta potensial dan kerja menuju (1, 2). Latihan: catat besaran yang dicari untuk model F = ⟨2x, 4y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya yang bergantung waktu; model kasus tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan kerja Buku 24 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pencatatan acuan energi sehingga potensialnya tidak dapat ditetapkan.</p>

  </details>

  <details>
  <summary><h3>B. Menguji sifat konservatif gaya kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji, lalu menyimpulkan kelanjutan analisisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji turunan silang</li>
    <li>Kesimpulan kelayakan potensial</li>
    <li>Contoh model kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji turunan silang menentukan apakah analisis dapat dilanjutkan ke pencarian potensial. Medan yang gagal uji dihentikan dan kerjanya dihitung langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan silangnya, lalu bandingkan, kemudian putuskan kelanjutannya, misalnya model kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3x², 2y⟩ memiliki kedua turunan silang nol sehingga analisis dilanjutkan. Latihan: uji model F = ⟨3x², 2y + x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji curl pada kasus ruang; kasus dibatasi bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 studi kasus potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pencarian potensial meski ujinya gagal.</p>

  </details>

  <details>
  <summary><h3>C. Mencari potensial kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari potensial, lalu menyesuaikannya dengan acuan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi komponen pertama</li>
    <li>Penyesuaian konstanta acuan</li>
    <li>Contoh φ = x³ + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potensial kasus dicari melalui integrasi bertahap lalu disesuaikan konstantanya agar bernilai nol di titik acuan. Langkah penyesuaian itu mengaitkan potensial matematis dengan energi kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian sesuaikan konstantanya, misalnya φ = x³ + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3x², 2y⟩ memberi potensial x³ + y² yang sudah nol di (0, 0). Latihan: cari potensial untuk acuan di (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan acuan yang tidak halus; acuan kasus selalu titik halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan prosedur Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Case Study with Potentials*.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan konstanta sehingga potensial tidak nol di titik acuan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kerja dan energi potensial kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keduanya, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih potensial sebagai kerja</li>
    <li>Energi potensial pada satu titik</li>
    <li>Contoh kerja menuju (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja kasus dihitung sebagai selisih potensial, sedangkan energi potensial pada satu titik adalah nilai potensial di titik itu. Keduanya dipakai berdampingan dalam laporan kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai potensial di kedua titik, lalu kurangkan untuk kerja, kemudian catat energi potensialnya, misalnya kerja menuju (1, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x³ + y² memberi kerja 1 + 4 = 5 menuju (1, 2) dan energi potensial 5 di titik itu. Latihan: hitung kerja menuju (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan energi kinetik; tafsirannya dibatasi pada kerja dan energi potensial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pengurangan sehingga kerja menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>E. Laporan analisis kasus gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model, uji, potensial, kerja, verifikasi</li>
    <li>Pemeriksaan tiap bagian</li>
    <li>Contoh laporan lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kasus memuat model gaya, hasil uji, potensial, kerja, dan verifikasi gradien. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan modelnya, lalu hasil ujinya, kemudian potensial dan kerjanya, dan terakhir verifikasinya, misalnya laporan lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat F = ⟨3x², 2y⟩, uji lolos, potensial x³ + y², kerja 5, dan verifikasi gradien. Latihan: susun laporan untuk model F = ⟨2x, 4y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 studi kasus potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kerja tanpa verifikasi potensial sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

</details>
