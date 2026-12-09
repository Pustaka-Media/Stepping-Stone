<h1>Teorema Green dan Penerapannya</h1>

<p><strong>Catatan:</strong> Batas: teorema Green pada bidang — dua bentuk standar, gagasan bukti, syarat, rumus luas, sirkulasi dan fluks batas, serta wilayah berlubang; integral garisnya dibangun pada Buku 24, medan konservatifnya pada Buku 25, sedangkan teorema Stokes dan Gauss menjadi isi Buku 27 dan Buku 28.</p>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memperkenalkan teorema integral pertama pada kalkulus vektor. Rangkaiannya meliputi pengantar sirkulasi dan luas, dua bentuk standar teorema, gagasan bukti untuk wilayah sederhana, syarat kewajiban, rumus luas melalui integral garis, sirkulasi batas, bentuk fluks, parameterisasi tertutup, penilaian integral rumit, wilayah berlubang, aplikasi fluida, kesalahan umum, peta keputusan, latihan terpadu dan latihan luas, tinjauan curl-sirkulasi, persiapan teorema Stokes, verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit.</p>

<details>
<summary><h2>Bab 1: Pengantar Teorema Green dan Makna Sirkulasi-Luas</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian penuh; gagasan pembuktiannya dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan teorema Green sebagai penghubung integral garis tertutup dengan integral ganda di dalamnya.</p>

  <details>
  <summary><h3>A. Pernyataan teorema dalam satu kalimat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema, lalu menyebutkan kedua sisi yang dihubungkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral garis tertutup sebagai sisi kiri</li>
    <li>Integral ganda sebagai sisi kanan</li>
    <li>Contoh wilayah lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menyatakan bahwa integral garis medan sepanjang batas positif sebuah wilayah sama dengan integral ganda selisih turunan silangnya di dalam wilayah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali wilayahnya, lalu tentukan batas positifnya, kemudian tuliskan kedua sisinya, misalnya wilayah lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada lingkaran satuan memberi sisi garis 2π dan sisi ganda 2 dikali luas π. Latihan: hitung kedua sisi untuk lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas berpotongan; contoh memakai batas sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sirkulasi Buku 24 Bab 8 dan integral lipat dua Buku 19 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan teorema dengan tanda negatif pada sisi gandanya.</p>

  </details>

  <details>
  <summary><h3>B. Makna sirkulasi terhadap luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan makna, lalu membaca hasilnya sebagai ukuran putaran menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi sebagai ukuran putaran</li>
    <li>Luas sebagai penjumlah lokal</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menyatakan sirkulasi sepanjang batas sebagai penjumlahan putaran lokal di seluruh wilayah. Pada medan putar tegar, penjumlahan itu sebanding luas wilayahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu jumlahkan pada wilayah, kemudian bandingkan dengan sirkulasi batasnya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: putaran lokal 2 pada medan ⟨−y, x⟩ dijumlahkan atas luas π menghasilkan sirkulasi 2π. Latihan: hitung untuk wilayah persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir fisis secara rinci; tafsirnya dibatasi pada putaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sirkulasi Buku 24 Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi bergantung panjang batas saja, padahal bergantung luasnya.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah yang memenuhi teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa wilayah, lalu menentukan kelayakan pemakaian teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tertutup dan terbatas</li>
    <li>Batas berorientasi positif</li>
    <li>Contoh cakram dan cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green berlaku pada wilayah tertutup terbatas yang batasnya terdiri atas kurva halus dan berorientasi positif. Wilayah berlubang memerlukan penanganan batas tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu periksa batasnya, kemudian tentukan orientasi positifnya, misalnya cakram dan cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram memenuhi teorema dengan satu batas, sedangkan cincin memerlukan dua batas berorientasi berlawanan. Latihan: periksa wilayah setengah cakram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas tak halus di satu titik; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Buku 24 Bab 9. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai orientasi searah jarum jam pada batas luar sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Kegunaan praktis teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sisi yang lebih ringan, lalu menjelaskan keuntungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian integral garis sulit</li>
    <li>Penggantian integral ganda sulit</li>
    <li>Contoh keliling bersegi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green dapat dipakai dua arah: mengganti integral garis yang sulit dengan integral ganda, atau sebaliknya. Pemilihan arah bergantung pada bentuk wilayah dan medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai kesulitan kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya keliling bersegi banyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling segi banyak beraturan lebih mudah dihitung melalui luasnya. Latihan: pilih sisi untuk keliling segitiga sebarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang batasnya tidak dapat diparameterisasi; contoh memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta Buku 24 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sisi yang lebih sulit karena mengabaikan bentuk wilayahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah yang batasnya berpotongan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas berpotongan, lalu memecah wilayahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang berpotongan sendiri</li>
    <li>Pemecahan menjadi wilayah sederhana</li>
    <li>Contoh kurva angka delapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang batasnya berpotongan sendiri tidak dapat langsung memakai teorema. Wilayah itu dipecah menjadi bagian sederhana yang masing-masing memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik potongnya, lalu pecah wilayahnya, kemudian terapkan teorema per bagian, misalnya kurva angka delapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva angka delapan dipecah menjadi dua lengkungan yang masing-masing memenuhi teorema. Latihan: pecah wilayah berbentuk dua lingkaran bersinggungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan banyak titik potong; contoh dibatasi satu titik potong.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada batas berpotongan tanpa memecah wilayahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk Standar Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan bentuk vektor; bentuk itu dibahas pada Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menuliskan dua bentuk utama teorema beserta kondisi orientasi dan kesesuaiannya.</p>

  <details>
  <summary><h3>A. Bentuk sirkulasi ∮P dx + Q dy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk sirkulasi, lalu memakainya pada satu medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi P dx + Q dy</li>
    <li>Integran Q_x − P_y</li>
    <li>Contoh medan ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk sirkulasi menyatakan integral garis P dx + Q dy sepanjang batas positif sama dengan integral ganda Q_x − P_y atas wilayahnya. Urutan pengurangan itu bagian dari bentuk standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan P dan Q, lalu hitung selisih turunannya, kemudian integralkan atas wilayah, misalnya ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ memberi Q_x − P_y = 2 sehingga hasilnya dua kali luas wilayah. Latihan: hitung untuk ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk sirkulasi pada medan ruang; bentuk itu diangkat oleh teorema Stokes.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Green Bab 1 dan turunan parsial Buku 23 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan menjadi P_y − Q_x sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk fluks ∮P dy − Q dx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk fluks, lalu membedakannya dari bentuk sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi P dy − Q dx</li>
    <li>Integran P_x + Q_y</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk fluks menyatakan integral garis komponen normal sepanjang batas sama dengan integral ganda divergensi di dalamnya. Integrannya berupa jumlah turunan, bukan selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan komponen normalnya, lalu hitung divergensinya, kemudian integralkan atas wilayah, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ memberi divergensi 2 sehingga fluks keluar lingkaran satuan 2π. Latihan: hitung fluks ⟨2x, 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk fluks pada permukaan ruang; bentuk itu menjadi teorema Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 dua bentuk teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih turunan pada bentuk fluks sehingga hasilnya nol.</p>

  </details>

  <details>
  <summary><h3>C. Orientasi batas pada kedua bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan jarum jam pada batas luar</li>
    <li>Normal luar pada bentuk fluks</li>
    <li>Contoh dua orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk teorema memakai orientasi positif, yaitu arah berlawanan jarum jam pada batas luar. Pada bentuk fluks, arah itu berkaitan dengan normal luar wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan orientasi bakunya, lalu periksa arah soal, kemudian sesuaikan tandanya, misalnya dua orientasi berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil bentuk sirkulasi berubah tanda bila batas ditempuh searah jarum jam. Latihan: tentukan tanda fluks pada batas yang ditempuh terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta orientasi Buku 24 Bab 9. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Forms of Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar orientasi batas dalam dan luar pada wilayah berlubang.</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian kedua bentuk pada satu soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua bentuk, lalu menjelaskan hasilnya berbeda peran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan integrannya</li>
    <li>Kesesuaian hasil pada medan khusus</li>
    <li>Contoh medan ⟨x, −y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk teorema menghitung besaran berbeda pada soal yang sama, yaitu sirkulasi dan fluks. Hasilnya hanya sama pada medan khusus yang memenuhi syarat tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung bentuk sirkulasi, lalu bentuk fluks, kemudian bandingkan perannya, misalnya ⟨x, −y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, −y⟩ memberi sirkulasi 0 dan fluks 2π pada lingkaran satuan. Latihan: hitung keduanya untuk ⟨−y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang memberi hasil sama pada kedua bentuk; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab C Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua bentuk selalu memberi hasil yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bentuk yang salah dipakai pada medan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas keberlakuan, lalu mengalihkan ke teorema yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan bentuk bidang</li>
    <li>Pengalihan ke teorema Stokes</li>
    <li>Contoh medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green hanya berlaku pada medan dan wilayah bidang, sehingga bentuk standarnya tidak dapat dipakai langsung pada medan ruang. Soal semacam itu dialihkan ke teorema Stokes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa dimensi medannya, lalu pilih teoremanya, kemudian sesuaikan bentuknya, misalnya medan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨z, x, y⟩ pada kurva ruang tidak dapat diselesaikan dengan Green tetapi dengan Stokes. Latihan: tentukan teorema untuk medan ⟨y z, x z, x y⟩ pada segitiga ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pernyataan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk standar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 dua bentuk teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk Green pada medan ruang lalu mengabaikan komponen ketiga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Gagasan Bukti dan Pemecahan Wilayah Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal lengkap; langkah yang dituntut hanya kerangka untuk wilayah tipe I dan tipe II.</p>

<p><strong>Catatan:</strong> Bab ini memberi intuisi pembuktian melalui wilayah tipe sederhana lalu penggabungannya.</p>

  <details>
  <summary><h3>A. Wilayah tipe I dan tipe II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan wilayah, lalu memilih tipe yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tipe I dengan batas atas dan bawah</li>
    <li>Wilayah tipe II dengan batas kiri dan kanan</li>
    <li>Contoh setengah cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah tipe I dibatasi grafik fungsi x dengan batas atas dan bawah, sedangkan wilayah tipe II dibatasi grafik fungsi y. Penggolongan itu menentukan urutan integrasi yang dipakai pada bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu tentukan batas atas bawah atau kiri kanannya, kemudian golongkan tipenya, misalnya setengah cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah cakram di atas sumbu x merupakan wilayah tipe I sekaligus tipe II. Latihan: golongkan wilayah di antara dua parabola.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang bukan kedua tipe; wilayah seperti itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral lipat dua Buku 19 Bab 3 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 gagasan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua wilayah hanya bertipe I sehingga batas kirinya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Bukti untuk satu suku bentuk sirkulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti kerangka bukti, lalu menyusun langkahnya untuk satu suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku P dx dan suku Q dy dipisah</li>
    <li>Teorema dasar kalkulus pada batas</li>
    <li>Contoh wilayah tipe I</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka bukti memisahkan kedua suku bentuk sirkulasi. Suku Q dy dibuktikan dengan wilayah tipe I, sedangkan suku P dx dengan wilayah tipe II.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan sukunya, lalu pilih tipe wilayahnya, kemudian terapkan teorema dasar kalkulus pada batasnya, misalnya wilayah tipe I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada wilayah tipe I, suku Q dy terbukti melalui integral dalam terhadap y lalu teorema dasar kalkulus. Latihan: susun langkah untuk suku P dx pada wilayah tipe II.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat kehalusan batas secara rinci; batas dianggap halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan teorema dasar kalkulus Buku 10 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bukti untuk wilayah sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai wilayah tipe I untuk membuktikan suku P dx sehingga batasnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Penggabungan wilayah menjadi satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah wilayah, lalu menjelaskan pemusnahan batas dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan wilayah menjadi bagian sederhana</li>
    <li>Batas dalam yang saling meniadakan</li>
    <li>Contoh persegi panjang terbagi dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang rumit dipecah menjadi bagian bertipe sederhana, lalu hasil tiap bagian dijumlahkan. Batas dalam yang berimpit ditempuh dua arah sehingga saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah wilayahnya, lalu jumlahkan hasil tiap bagian, kemudian periksa batas dalamnya, misalnya persegi panjang terbagi dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang terbagi dua garis tegak memberi hasil yang sama dengan dihitung utuh karena batas dalam meniadakan. Latihan: pecah wilayah huruf L menjadi dua persegi panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan menjadi lebih dari tiga bagian; contoh dibatasi dua atau tiga bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan penjumlahan wilayah Buku 19 Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Proving Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan batas dalam dua kali searah sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa orientasi positif muncul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal orientasi, lalu memakainya pada bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tempuh pada batas atas dan bawah</li>
    <li>Tanda yang berasal dari arah</li>
    <li>Contoh wilayah tipe I</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif muncul karena batas atas ditempuh ke kanan dan batas bawah ke kiri pada wilayah tipe I. Arah itu menghasilkan tanda yang tepat pada kedua suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah tiap batasnya, lalu periksa tandanya, kemudian susun hasilnya, misalnya wilayah tipe I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas bawah wilayah tipe I ditempuh dari kanan ke kiri sehingga menyumbang tanda negatif. Latihan: tentukan arah batas pada wilayah tipe II.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B serta orientasi Buku 24 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 gagasan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempuh batas bawah ke kanan sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah yang menuntut pemecahan lebih halus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai syarat, lalu memecah wilayah lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah berlubang sebagai batas</li>
    <li>Pemecahan bertahap</li>
    <li>Contoh wilayah berbentuk cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah dengan lubang atau batas berlekuk menuntut pemecahan bertahap sebelum bukti dapat dijalankan. Pemecahan itu menjaga agar setiap bagian termasuk tipe sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai bagian yang rumit, lalu pecah bertahap, kemudian buktikan per bagian, misalnya wilayah cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin dipecah menjadi empat bagian sederhana agar bukti berlaku di tiap bagian. Latihan: pecah wilayah berbentuk huruf U.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan minimal; jumlah bagian tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian gagasan bukti. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bukti untuk wilayah sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan bukti pada wilayah berlubang tanpa memecahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Syarat Kewajiban: Kontinuitas Medan dan Wilayah Tanpa Lubang</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian syarat; syarat dipakai sebagai daftar periksa sebelum teorema diterapkan.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat kontinuitas komponen medan dan kepatuhan wilayah agar teorema berlaku.</p>

  <details>
  <summary><h3>A. Kontinuitas komponen pada wilayah tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema bila syarat gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen kontinu pada wilayah dan batas</li>
    <li>Turunan parsial yang kontinu</li>
    <li>Contoh medan bersuku 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menuntut komponen medan beserta turunan parsialnya kontinu pada wilayah tertutup dan batasnya. Pelanggaran syarat itu membuat hasil teorema tidak dapat dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponennya, lalu periksa turunannya, kemudian putuskan pemakaian teorema, misalnya medan bersuku 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0⟩ tidak memenuhi syarat pada wilayah yang memuat x = 0. Latihan: periksa medan ⟨1/y, 0⟩ pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar pada batas; contoh memakai wilayah yang menghindari singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan kontinuitas Buku 09 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 syarat teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema meski komponen medan tidak terdefinisi di dalam wilayah.</p>

  </details>

  <details>
  <summary><h3>B. Wilayah tanpa lubang dan batas tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas wilayah, lalu menentukan jumlah batas yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tunggal pada wilayah tanpa lubang</li>
    <li>Batas ganda pada wilayah berlubang</li>
    <li>Contoh cakram dan cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah tanpa lubang memiliki satu batas sehingga teorema dapat diterapkan langsung. Wilayah berlubang memiliki batas tambahan yang harus diperhitungkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar batasnya, lalu hitung jumlahnya, kemudian tentukan penanganannya, misalnya cakram dan cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram memiliki satu batas, sedangkan cincin memiliki dua batas berorientasi berlawanan. Latihan: periksa batas wilayah berbentuk huruf C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan penuh wilayah berlubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 syarat berlaku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya batas luar pada wilayah berlubang sehingga hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Batas yang halus sepotong-sepotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kehalusan, lalu memecah batas bila perlu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas halus sepotong-sepotong</li>
    <li>Titik sudut pada batas</li>
    <li>Contoh persegi dan segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema tetap berlaku pada batas yang halus sepotong-sepotong, asalkan titik sudutnya berhingga. Batas seperti itu dipecah pada titik sudutnya saat integral garis dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik sudutnya, lalu pecah batasnya, kemudian hitung integral tiap bagian, misalnya persegi dan segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas persegi dipecah menjadi empat segmen yang masing-masing halus. Latihan: hitung batas segitiga dengan tiga segmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan tak berhingga titik sudut; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas bersegmen Buku 24 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Hypotheses of Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas bersudut sebagai satu kurva halus.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa sebelum memakai teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar, lalu menjalankannya pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat medan, turunan, wilayah, orientasi</li>
    <li>Urutan pemeriksaan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memuat empat butir: kontinuitas medan, kontinuitas turunan, kepatuhan wilayah, dan orientasi batas. Keempatnya diperiksa sebelum teorema dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa medannya, lalu wilayahnya, kemudian orientasinya, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada cakram memenuhi keempat butir sehingga teorema langsung dipakai. Latihan: periksa medan ⟨y/x, 0⟩ pada cakram yang memuat x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; daftar dijalankan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab C Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 syarat teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan orientasi sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: syarat yang lolos tetapi wilayah tidak terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah tak terbatas, lalu memakai pendekatan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tak terbatas</li>
    <li>Batas di tak hingga</li>
    <li>Contoh setengah bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green diturunkan untuk wilayah terbatas sehingga wilayah tak terbatas memerlukan pendekatan melalui limit. Pemakaian langsung pada wilayah tak terbatas tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa keterbatasan wilayahnya, lalu tentukan pendekatannya, kemudian hitung melalui limit, misalnya setengah bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah setengah bidang dihitung melalui limit cakram besar yang batasnya menjauh. Latihan: jelaskan langkah untuk wilayah kuadran pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan limit secara rinci; contoh memakai medan yang mengecil di jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian syarat. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 syarat berlaku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema langsung pada wilayah tak terbatas tanpa limit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung Luas melalui Integral Garis Tertutup</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan luas permukaan; bentuk itu ada pada Buku 21 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini memakai rumus luas berbasis x dy, y dx, dan setengah selisihnya pada lintasan tertutup.</p>

  <details>
  <summary><h3>A. Rumus luas ∮x dy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus, lalu menghitung luas satu wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ∮x dy</li>
    <li>Orientasi positif</li>
    <li>Contoh segitiga (0, 0), (1, 0), (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah tertutup sama dengan integral garis x dy sepanjang batas positifnya. Rumus itu diperoleh dari teorema Green dengan P = 0 dan Q = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas positifnya, lalu hitung integral x dy tiap segmen, kemudian jumlahkan hasilnya, misalnya segitiga bersudut tiga titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0, 0), (1, 0), (1, 2) memiliki luas 1 yang juga diperoleh dari ∮x dy. Latihan: hitung luas segitiga (0, 0), (2, 0), (0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang berpotongan; contoh memakai batas sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Green Bab 1 dan luas daerah Buku 20 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 rumus luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dengan orientasi negatif sehingga luasnya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Rumus luas ∮−y dx dan bentuk setengah selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga rumus, lalu memilih yang paling ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ∮−y dx</li>
    <li>Rumus ½∮(x dy − y dx)</li>
    <li>Contoh lingkaran berjari-jari r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas juga dapat dihitung dengan −y dx atau dengan setengah selisih kedua bentuk. Bentuk setengah selisih sering paling ringkas pada lintasan melingkar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih rumus sesuai bentuk batasnya, lalu hitung integralnya, kemudian bandingkan hasilnya, misalnya lingkaran berjari-jari r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran berjari-jari r memberi luas πr² melalui ketiga bentuk rumus. Latihan: hitung luas elips dengan bentuk setengah selisih.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan rumus secara umum; pemilihan didasarkan pada bentuk batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan rumus lingkaran Buku 21 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 luas melalui integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua bentuk lalu membagi dua, padahal rumusnya memakai selisih.</p>

  </details>

  <details>
  <summary><h3>C. Luas wilayah dengan batas bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu memeriksanya dengan rumus geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bersegmen dan titik sudut</li>
    <li>Pemeriksaan dengan rumus geometri</li>
    <li>Contoh segi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah bersegmen dihitung per segmen lalu dijumlahkan. Hasilnya diperiksa dengan rumus geometri yang sesuai bentuk wilayahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun segmen batasnya, lalu hitung integral tiap segmen, kemudian periksa dengan rumus geometri, misalnya segi banyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi satuan memberi luas 1 melalui empat segmen maupun rumus geometri. Latihan: hitung luas segi enam beraturan berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segi banyak dengan sisi lengkung; bentuk itu dipecah pada contoh lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas bersegmen Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Area by Line Integral*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan segmen tanpa memeriksa arah setiap sisinya.</p>

  </details>

  <details>
  <summary><h3>D. Luas wilayah berlubang dengan beberapa batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu mengurangkan luas lubangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan batas lubang</li>
    <li>Pengurangan luas</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah berlubang dihitung dengan menjumlahkan integral garis atas seluruh batasnya, dengan orientasi batas lubang berlawanan. Hasilnya setara dengan luas luar dikurangi luas lubangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan orientasi tiap batas, lalu hitung integralnya, kemudian jumlahkan hasilnya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi luas 3π. Latihan: hitung luas cincin berjari-jari luar 3 dan dalam 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan banyak lubang; contoh memakai satu lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 rumus luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua batas dengan orientasi sama sehingga luas lubangnya bertambah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan tertutup yang menempuh wilayah dua kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil berlipat, lalu memeriksa batas parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter yang menempuh dua kali</li>
    <li>Luas yang berlipat</li>
    <li>Contoh lingkaran dua putaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang menempuh batas dua kali menghasilkan luas berlipat dua. Keadaan itu dikenali dari batas parameter yang melebihi satu putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas parameternya, lalu tentukan banyak putarannya, kemudian sesuaikan hasilnya, misalnya lingkaran dua putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran satuan yang ditempuh dua putaran memberi luas 2π, bukan π. Latihan: hitung untuk tiga putaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang menempuh sebagian wilayah dua kali; contoh memakai putaran penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian luas. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 luas melalui integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima luas berlipat tanpa memeriksa banyaknya putaran parameternya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sirkulasi sepanjang Keliling dan Tafsirnya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan vortisitas secara mikroskopik; tafsirnya dibatasi pada sirkulasi menyeluruh.</p>

<p><strong>Catatan:</strong> Bab ini menghitung sirkulasi medan sepanjang batas wilayah beserta pembacaan fisiknya.</p>

  <details>
  <summary><h3>A. Sirkulasi sebagai sisi kiri teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu menyetarakannya dengan sisi ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral garis sepanjang batas</li>
    <li>Penyetaraan dengan integral ganda</li>
    <li>Contoh medan ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi sepanjang batas wilayah adalah sisi kiri teorema Green. Nilainya sama dengan integral ganda selisih turunan silang di dalam wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasinya, lalu hitung sisi gandanya, kemudian bandingkan hasilnya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada keliling persegi satuan memberi sirkulasi 2 dari kedua sisi. Latihan: hitung pada persegi berukuran dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sirkulasi pada batas berlubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan sirkulasi Buku 24 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 sirkulasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi ganda dengan selisih terbalik sehingga hasilnya negatif.</p>

  </details>

  <details>
  <summary><h3>B. Tafsir sirkulasi pada aliran fluida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menyebutkan ciri aliran yang berputar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi besar pada aliran berputar</li>
    <li>Sirkulasi nol pada aliran irrotasional</li>
    <li>Contoh dua aliran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi besar menandakan aliran berputar menyeluruh sepanjang batas, sedangkan sirkulasi nol menandakan aliran irrotasional di dalam wilayah. Tafsir itu dipakai membaca pola aliran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasinya, lalu bandingkan dengan aliran pembanding, kemudian tafsirkan polanya, misalnya dua aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran ⟨−y, x⟩ memberi sirkulasi 2π sedangkan aliran radial memberi 0. Latihan: tafsirkan sirkulasi aliran ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran dengan putaran berlawanan di dalam wilayah; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir putaran Buku 23 Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aliran lurus dari sirkulasi nol pada satu batas.</p>

  </details>

  <details>
  <summary><h3>C. Sirkulasi pada wilayah yang terbagi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat penjumlahan, lalu menghitung sirkulasi wilayah gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan sirkulasi dua bagian</li>
    <li>Batas dalam yang meniadakan</li>
    <li>Contoh persegi panjang terbagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi wilayah gabungan sama dengan jumlah sirkulasi bagiannya karena batas dalam ditempuh dua arah. Sifat itu memudahkan perhitungan wilayah tak beraturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah wilayahnya, lalu hitung sirkulasi tiap bagian, kemudian jumlahkan, misalnya persegi panjang terbagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang berukuran dua kali satu memberi sirkulasi 4 baik dihitung utuh maupun terbagi. Latihan: hitung wilayah huruf L pada medan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan minimal; jumlah bagian tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penggabungan wilayah Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Circulation around a Boundary*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan batas dalam dua kali sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>D. Sirkulasi dan putaran lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keduanya, lalu menjelaskan peran sebaran putaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran lokal yang tersebar</li>
    <li>Penjumlahan atas wilayah</li>
    <li>Contoh putaran yang mengecil ke tepi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi batas merupakan penjumlahan putaran lokal di seluruh wilayah. Sebaran putaran yang mengecil ke tepi memberi sirkulasi lebih kecil daripada putaran tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu integralkan atas wilayah, kemudian bandingkan dengan putaran tetap, misalnya medan yang melemah ke tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ memberi putaran tetap 2 sehingga sirkulasinya dua kali luas. Latihan: hitung untuk medan ⟨−y, x⟩(1 − r).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan putaran berlawanan tanda dalam satu wilayah; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir curl Buku 23 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 sirkulasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi hanya ditentukan nilai putaran di batas.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sirkulasi nol pada wilayah dengan putaran berlawanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu memakai pemisahan wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran berlawanan yang seimbang</li>
    <li>Pemisahan wilayah</li>
    <li>Contoh medan berganti tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi batas dapat nol meski di dalam wilayah ada putaran, karena bagian yang berlawanan saling meniadakan. Pemisahan wilayah memperlihatkan kedua bagian itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu periksa tandanya per bagian, kemudian jumlahkan, misalnya medan berganti tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan yang berputar berlawanan di dua belahan memberi sirkulasi total nol. Latihan: periksa medan ⟨−y, x⟩·tanda(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan sebaran putaran rumit; contoh memakai dua belahan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian sirkulasi batas. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada putaran karena sirkulasi totalnya nol.</p>

  </details>

  <details>
  <summary><h3>F. Sirkulasi pada batas segitiga dan pemeriksaan luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi segitiga, lalu memeriksanya dengan luasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi per sisi segitiga</li>
    <li>Pemeriksaan dengan luas segitiga</li>
    <li>Contoh segitiga (0, 0), (1, 0), (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi segitiga dihitung per sisi lalu diperiksa melalui hubungannya dengan luas. Pemeriksaan itu menangkap kekeliruan arah pada salah satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasi tiap sisinya, lalu jumlahkan, kemudian periksa dengan luasnya, misalnya segitiga bersudut tiga titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi sirkulasi 2, yaitu dua kali luasnya. Latihan: hitung untuk segitiga (0, 0), (2, 0), (0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segitiga dengan orientasi negatif; contoh memakai arah baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Circulation around a Boundary*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sisi tanpa memeriksa arah tempuhnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Fluks Teorema Green (Fluks Melalui Batas)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa fluks permukaan ruang; bentuk ruangnya menjadi teorema Gauss pada Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini memakai bentuk normal teorema Green untuk menghitung aliran melalui batas wilayah.</p>

  <details>
  <summary><h3>A. Pernyataan bentuk fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bentuk fluks, lalu menyebutkan integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral garis komponen normal</li>
    <li>Integran divergensi</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk fluks menyatakan integral garis komponen normal medan sepanjang batas sama dengan integral ganda divergensinya di dalam wilayah. Integrannya jumlah turunan, bukan selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan komponen normalnya, lalu hitung divergensinya, kemudian integralkan atas wilayah, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ memberi fluks 2π keluar lingkaran satuan. Latihan: hitung fluks ⟨3x, 3y⟩ pada lingkaran berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan bentuk fluks dari bentuk sirkulasi; penurunannya hanya disarikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 2 dan divergensi Buku 23 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk fluks.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih turunan sehingga hasilnya nol pada medan radial.</p>

  </details>

  <details>
  <summary><h3>B. Komponen normal dan vektor singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun komponen normal, lalu menjelaskan asalnya dari vektor singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor singgung satuan</li>
    <li>Normal luar dari putaran singgung</li>
    <li>Contoh lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen normal diperoleh dengan memutar vektor singgung satuan seperempat putaran ke arah luar. Pada lingkaran berpusat, normalnya sejajar vektor posisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan vektor singgungnya, lalu putar ke arah luar, kemudian susun komponen normalnya, misalnya lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran satuan, vektor singgung berlawanan jarum jam memberi normal luar sejajar posisi. Latihan: tentukan normal luar pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal pada batas berlekuk tajam; bentuk itu dipecah pada titik sudutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan vektor singgung Buku 21 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bentuk normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar vektor singgung ke arah dalam sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Fluks keluar dan fluks masuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda, lalu menentukan apakah aliran keluar atau masuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif untuk aliran keluar</li>
    <li>Tanda negatif untuk aliran masuk</li>
    <li>Contoh medan menyusut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks bertanda positif berarti aliran keluar wilayah, sedangkan tanda negatif berarti aliran masuk. Tanda itu dibaca dari divergensi yang menjadi integrannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa tandanya, kemudian tafsirkan arah alirannya, misalnya medan menyusut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−x, −y⟩ berdivergensi −2 sehingga fluksnya masuk sebesar 2π pada lingkaran satuan. Latihan: tafsirkan fluks medan ⟨−2x, −2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan sumber dan serapan bercampur; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir divergensi Buku 23 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Flux Form of Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif sehingga aliran masuk ditulis keluar.</p>

  </details>

  <details>
  <summary><h3>D. Fluks pada wilayah bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks, lalu menjumlahkan sumbangan tiap sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks per sisi bersegmen</li>
    <li>Penjumlahan aljabar sisi</li>
    <li>Contoh persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks pada wilayah bersegmen dihitung per sisi dengan komponen normal masing-masing. Hasil tiap sisi dijumlahkan secara aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan normal tiap sisinya, lalu hitung fluksnya, kemudian jumlahkan, misalnya persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada persegi satuan memberi fluks 2 dari keempat sisinya. Latihan: hitung fluks ⟨2x, 0⟩ pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sisi lengkung pada wilayah bersegmen; bentuk itu dipecah menjadi busur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan batas bersegmen Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk fluks.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal yang sama untuk semua sisi sehingga tandanya salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fluks nol pada wilayah dengan aliran melintas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu menunjuk aliran yang masuk dan keluar seimbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran masuk sama dengan keluar</li>
    <li>Divergensi nol di dalam wilayah</li>
    <li>Contoh aliran seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks batas dapat nol meski ada aliran melintas wilayah, karena aliran yang masuk sama dengan yang keluar. Keadaan itu ditandai divergensi nol di seluruh wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu periksa keseimbangan alirannya, kemudian tafsirkan hasilnya, misalnya aliran seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran seragam ⟨1, 0⟩ memberi fluks nol pada persegi satuan. Latihan: periksa aliran seragam pada lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran dengan divergensi nol setempat; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk fluks. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bentuk normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada aliran karena fluksnya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Parameterisasi Tertutup dan Pilihan Orientasi yang Tepat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa orientasi permukaan ruang; aturan itu ada pada Buku 27 Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih arah parameterisasi agar orientasi batas konsisten dengan wilayahnya.</p>

  <details>
  <summary><h3>A. Arah baku berlawanan jarum jam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah, lalu menyesuaikan parameterisasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah baku pada batas luar</li>
    <li>Parameter sudut yang menaik</li>
    <li>Contoh lingkaran dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas luar wilayah ditempuh berlawanan jarum jam dengan wilayah di sebelah kiri. Parameter sudut yang menaik memberi arah itu secara alami.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah bakunya, lalu susun parameter sudutnya, kemudian hitung integralnya, misalnya lingkaran dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameter sudut menaik pada lingkaran memberi orientasi positif. Latihan: tentukan parameter untuk arah sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada batas dalam wilayah berlubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 2 dan orientasi Buku 24 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter sudut menurun sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Aturan wilayah di sebelah kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa aturan, lalu menentukan arah batas pada bentuk tak lazim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah di sebelah kiri penelusuran</li>
    <li>Pemeriksaan pada bentuk huruf L</li>
    <li>Contoh batas berlekuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan orientasi menyatakan wilayah harus berada di sebelah kiri saat batas ditempuh. Aturan itu menentukan arah pada bentuk batas yang tidak lazim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar batasnya, lalu periksa sisi kirinya, kemudian tentukan arah tempuhnya, misalnya bentuk huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas huruf L ditempuh sehingga bagian dalamnya selalu di kiri. Latihan: tentukan arah batas huruf U.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan untuk batas dengan banyak komponen; contoh dibatasi satu komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Buku 24 Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 parameterisasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arah yang menempatkan wilayah di sebelah kanan.</p>

  </details>

  <details>
  <summary><h3>C. Menyesuaikan parameter dengan orientasi soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun parameter, lalu menyesuaikannya dengan orientasi yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter yang mengikuti arah soal</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh sketsa berlawanan baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter disusun agar arah tempuhnya sesuai permintaan soal, atau hasilnya disesuaikan tandanya bila arahnya berlawanan baku. Kedua cara itu memberi jawaban yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca arah pada soalnya, lalu susun parameternya, kemudian sesuaikan tandanya, misalnya sketsa berlawanan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi baku 2π pada sketsa searah jarum jam ditulis −2π. Latihan: sesuaikan hasil 6 untuk sketsa sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal tanpa sketsa; arah pada soal selalu dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta Subbab C Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Orienting the Boundary*.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penyesuaian tanda saat arah soal berlawanan baku.</p>

  </details>

  <details>
  <summary><h3>D. Memecah batas bersudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah batas, lalu menyusun parameter tiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sudut sebagai pemecah</li>
    <li>Parameter linear tiap sisi</li>
    <li>Contoh segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bersudut dipecah pada titik sudutnya, lalu tiap sisi diparameterisasi secara linear. Penyusunan itu menjaga arah tempuhnya tetap sesuai orientasi wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik sudutnya, lalu parameterisasi tiap sisi, kemudian jumlahkan hasilnya, misalnya segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas segitiga dipecah menjadi tiga sisi berparameter linear. Latihan: susun parameter batas persegi panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan sudut tumpul berganda; contoh memakai segitiga dan persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan batas bersegmen Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memparameterisasi seluruh batas bersudut sebagai satu kurva halus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: orientasi yang berubah karena wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi, lalu mengatur arah batas lubangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi batas luar</li>
    <li>Orientasi batas lubang yang berlawanan</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada wilayah berlubang, batas lubang ditempuh searah jarum jam agar wilayah tetap di sebelah kiri. Arah itu berlawanan dengan batas luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas luarnya, lalu tentukan batas lubangnya, kemudian tetapkan arah keduanya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin berjari-jari luar 2 dan dalam 1 memakai batas luar berlawanan jarum jam dan batas dalam searah jarum jam. Latihan: tentukan arah untuk wilayah dengan dua lubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan penuh wilayah berlubang; rinciannya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi batas. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 parameterisasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah yang sama pada batas luar dan batas lubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Penilaian Integral Garis Rumit melalui Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penanganan batas yang tidak dapat diparameterisasi; contoh memakai batas yang dapat diparameterisasi.</p>

<p><strong>Catatan:</strong> Bab ini menukar integral garis sulit dengan integral lipat yang lebih ringan dievaluasi.</p>

  <details>
  <summary><h3>A. Langkah penukaran integral garis ke integral ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah, lalu memilih sisi yang lebih ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan teorema dan bentuknya</li>
    <li>Perhitungan selisih turunan</li>
    <li>Contoh segitiga (0, 0), (1, 0), (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran dimulai dari pemilihan bentuk teorema, lalu perhitungan selisih turunan, dan diakhiri integral lipat atas wilayah. Urutan itu memastikan integrannya sudah benar sebelum wilayahnya dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bentuk teoremanya, lalu hitung integrannya, kemudian integralkan atas wilayah, misalnya segitiga bersudut tiga titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk x y dx + x² y³ dy pada segitiga (0, 0), (1, 0), (1, 2) memberi hasil 2/3. Latihan: hitung medan ⟨−y, x⟩ pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas lengkung rumit; contoh memakai segitiga dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan integral lipat dua Buku 19 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 contoh penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan atas wilayah yang salah sehingga batasnya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Contoh lingkaran dengan hasil sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral garis rumit, lalu menyederhanakannya dengan luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan berpangkat tiga pada lingkaran</li>
    <li>Penyederhanaan melalui luas</li>
    <li>Contoh ∮y³ dx − x³ dy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis dengan komponen berpangkat tinggi pada lingkaran dapat disederhanakan menjadi hasil kali tetapan dengan luas. Penyederhanaan itu memanfaatkan selisih turunan yang tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung selisih turunannya, lalu kalikan dengan luas wilayahnya, kemudian periksa orientasinya, misalnya ∮y³ dx − x³ dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∮y³ dx − x³ dy pada lingkaran berjari-jari 2 bernilai −24π. Latihan: hitung pada lingkaran berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas komponen berpangkat dengan selisih tidak tetap; bentuk itu dipecah per suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan luas lingkaran Buku 21 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 contoh penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada hasil yang berasal dari orientasi negatif.</p>

  </details>

  <details>
  <summary><h3>C. Contoh dengan wilayah bersegmen dan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah wilayah, lalu menghitung integral lipatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah campuran segmen dan busur</li>
    <li>Pemecahan urutan integrasi</li>
    <li>Contoh setengah cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah campuran dipecah menurut urutan integrasi yang paling ringan. Pemecahan itu menentukan batas integral lipatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu pilih urutan integrasinya, kemudian susun batasnya, misalnya setengah cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah cakram satuan di atas sumbu x diintegralkan dengan batas y dari 0 sampai akar. Latihan: hitung integral lipat x atas wilayah itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas berbentuk akar rumit; contoh dibatasi bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan urutan integrasi Buku 19 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Evaluating Hard Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih urutan integrasi yang memerlukan pemecahan lebih banyak.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dengan medan yang integrannya nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integrannya, lalu menyimpulkan hasilnya tanpa menghitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih turunan nol</li>
    <li>Hasil nol pada semua lintasan tertutup</li>
    <li>Contoh medan konservatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila selisih turunannya nol di seluruh wilayah, integral garis tertutupnya nol. Pengenalan itu menghemat perhitungan sepenuhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung selisih turunannya, lalu periksa hasilnya nol, kemudian simpulkan hasil integralnya, misalnya medan konservatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ memberi selisih nol sehingga integral tertutupnya nol. Latihan: periksa medan ⟨y², 2x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah berlubang dengan selisih nol; bentuk itu ada pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sifat konservatif Buku 25 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 contoh penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung integral panjang padahal selisih turunannya sudah nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penukaran yang menambah pekerjaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai beban, lalu mempertahankan integral garis langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral lipat yang lebih sulit</li>
    <li>Pemilihan sisi berdasarkan beban</li>
    <li>Contoh medan sederhana pada batas rumit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran ke integral lipat tidak selalu meringankan, terutama bila wilayahnya sulit diintegralkan. Pada kasus seperti itu integral garis langsung lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya medan sederhana pada batas rumit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan tetap pada batas berlekuk lebih cepat dihitung langsung karena integrannya sederhana. Latihan: pilih sisi untuk medan ⟨1, 0⟩ pada batas huruf L.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian penilaian. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 contoh penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar ke integral lipat tanpa menilai kesulitan wilayahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Wilayah dengan Beberapa Lubang dan Perluasan Teorema</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan bilangan lilit; pembahasan dibatasi pada satu atau dua lubang.</p>

<p><strong>Catatan:</strong> Bab ini menangani wilayah berlubang dengan membatasi medan dan menjumlahkan batasnya.</p>

  <details>
  <summary><h3>A. Memecah wilayah berlubang dengan potongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong wilayah, lalu menjelaskan batas bantu yang saling meniadakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan dari lubang ke batas luar</li>
    <li>Batas bantu dua arah</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah berlubang dipecah dengan potongan yang menghubungkan lubang ke batas luar. Batas bantu potongan itu ditempuh dua arah sehingga saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar potongannya, lalu tentukan arah batas bantunya, kemudian jumlahkan hasilnya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin dipotong satu kali menjadi wilayah simpel terhubung dengan dua batas. Latihan: potong wilayah dengan dua lubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potongan berbentuk lengkung; contoh memakai potongan lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan penggabungan wilayah Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 wilayah berlubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan batas bantu dua kali searah sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>B. Menjumlahkan sirkulasi seluruh batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu menjumlahkan batas luar dan batas lubang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar berlawanan jarum jam</li>
    <li>Batas lubang searah jarum jam</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi wilayah berlubang sama dengan jumlah integral atas batas luar dan seluruh batas lubang dengan orientasi masing-masing. Orientasi batas lubang berlawanan dengan batas luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas luarnya, lalu batas lubangnya, kemudian jumlahkan, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 2π(4 − 1). Latihan: hitung untuk jari-jari luar 3 dan dalam 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan banyak lubang sekaligus; contoh dibatasi dua lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 perluasan wilayah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan batas lubang tanpa membalik orientasinya.</p>

  </details>

  <details>
  <summary><h3>C. Kasus medan dengan singularitas di lubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema, lalu menjelaskan hasil yang bertahan meski lubangnya mengecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di dalam lubang</li>
    <li>Integran nol di luar lubang</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila singularitas medan berada di dalam lubang, integrannya nol di seluruh wilayah sehingga sirkulasinya berasal dari batas lubang saja. Hasilnya tidak bergantung besar lubangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak singularitasnya, lalu hitung integralnya, kemudian bandingkan dua ukuran lubang, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² memberi sirkulasi 2π untuk lubang berjari-jari berapa pun. Latihan: hitung untuk lubang berjari-jari 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singularitas ganda; contoh memakai satu titik singular.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Buku 25 Bab 11. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Multiply Connected Regions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan hasil bergantung ukuran lubang padahal integrannya nol.</p>

  </details>

  <details>
  <summary><h3>D. Perluasan teorema pada batas bercabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas gabungan, lalu menghitung hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas gabungan dari beberapa komponen</li>
    <li>Penjumlahan aljabar</li>
    <li>Contoh wilayah berbentuk huruf C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah dengan batas bercabang disusun sebagai gabungan beberapa komponen batas. Hasil integralnya dijumlahkan secara aljabar menurut orientasi tiap komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar batasnya, lalu hitung tiap komponen, kemudian jumlahkan, misalnya wilayah huruf C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah huruf C memiliki batas luar dan satu lekukan yang dihitung terpisah. Latihan: susun batas wilayah berbentuk tapal kuda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan cabang lebih dari tiga; contoh dibatasi dua atau tiga komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta orientasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 wilayah berlubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua komponen batas tanpa memperhatikan arahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah berlubang yang lubangnya bersinggungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa persinggungan, lalu memisahkan wilayahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang yang bersinggungan</li>
    <li>Wilayah yang terpecah</li>
    <li>Contoh dua lubang bersinggungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lubang yang bersinggungan membuat wilayah terpecah menjadi bagian yang tidak lagi berlubang. Wilayah seperti itu dihitung per bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa persinggungannya, lalu pecah wilayahnya, kemudian hitung per bagian, misalnya dua lubang bersinggungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua lubang bersinggungan membagi wilayah menjadi dua bagian simpel terhubung. Latihan: periksa tiga lubang bersinggungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang yang berimpit sebagian; contoh memakai persinggungan di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian wilayah berlubang. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 perluasan wilayah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan dua lubang bersinggungan sebagai satu lubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Sirkulasi dan Fluks pada Medan Fluida Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penyelesaian persamaan gerak fluida; medan kecepatan diberikan sebagai titik tolak.</p>

<p><strong>Catatan:</strong> Bab ini membaca gerak putar dan aliran keluar wilayah dari dua bentuk teorema.</p>

  <details>
  <summary><h3>A. Membaca pusaran dan sumber dari medan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk teorema, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi untuk pusaran</li>
    <li>Fluks untuk sumber</li>
    <li>Contoh dua medan kecepatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi dibaca sebagai ukuran pusaran, sedangkan fluks sebagai ukuran sumber di dalam wilayah. Pemilihan bentuk teorema mengikuti besaran yang ditanyakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besaran yang ditanyakan, lalu pilih bentuknya, kemudian tafsirkan hasilnya, misalnya dua medan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2π dan fluks 0 pada lingkaran satuan. Latihan: tafsirkan kedua besaran untuk medan ⟨x, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran tak tetap; medan kecepatan pada contoh tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk sirkulasi untuk besaran fluks sehingga tafsirnya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Wilayah dengan sumber di dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks, lalu membandingkannya dengan besar sumbernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Divergensi positif sebagai sumber</li>
    <li>Fluks sebanding besar sumber</li>
    <li>Contoh medan dengan sumber tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang memuat sumber memiliki fluks positif yang besarnya bergantung pada divergensi dan luas wilayahnya. Perbandingan itu memperlihatkan peran keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu kalikan dengan luas wilayahnya, kemudian bandingkan dengan fluks batasnya, misalnya medan dengan sumber tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ memberi fluks 2 dikali luas wilayah. Latihan: hitung fluks pada lingkaran berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sumber terlokalisasi; contoh memakai sumber tersebar merata.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir sumber Buku 23 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan fluks dengan divergensi tanpa mengalikannya dengan luas.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah dengan putaran merata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu menjelaskan hasilnya sebanding luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran merata di dalam wilayah</li>
    <li>Sirkulasi sebanding luas</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah dengan putaran merata memiliki sirkulasi sebanding luasnya. Faktor kesebandingannya adalah nilai putaran lokal medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu kalikan dengan luas wilayahnya, kemudian periksa satuannya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: putaran 2 pada medan ⟨−y, x⟩ memberi sirkulasi 2π untuk lingkaran satuan. Latihan: hitung untuk luas 9π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas putaran yang berubah tanda; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Applications of Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan putaran dengan keliling sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dua wilayah pada medan yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil, lalu menjelaskan peran luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua wilayah berbeda luas</li>
    <li>Rasio hasil sebanding rasio luas</li>
    <li>Contoh lingkaran dua jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan dengan putaran atau divergensi merata, hasil kedua bentuk teorema sebanding luas wilayahnya. Perbandingan dua wilayah karena itu sama dengan perbandingan luasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil wilayah pertama, lalu wilayah kedua, kemudian bandingkan rasionya, misalnya lingkaran dua jari-jari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi pada lingkaran jari-jari 2 empat kali sirkulasi pada jari-jari 1. Latihan: bandingkan fluks medan ⟨2x, 2y⟩ pada kedua lingkaran itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan bentuk berbeda; contoh memakai lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Subbab B Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil berdasarkan keliling wilayahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah yang memuat sumber dan pusaran sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua besaran, lalu menjelaskan bahwa keduanya tidak saling mengganggu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber dan putaran dalam satu medan</li>
    <li>Perhitungan kedua bentuk terpisah</li>
    <li>Contoh medan gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dapat memuat sumber dan putaran sekaligus sehingga kedua bentuk teorema memberi hasil bukan nol. Kedua besaran itu dihitung terpisah dan tidak saling mengganggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung divergensinya, lalu curl-nya, kemudian hitung kedua bentuk teoremanya, misalnya medan gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x − y, x + y⟩ memberi fluks 2π dan sirkulasi 2π pada lingkaran satuan. Latihan: hitung kedua besaran untuk medan ⟨2x − y, x + 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan sumber dan putaran yang bergantung posisi; contoh memakai bentuk tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan dengan sumber otomatis tidak berputar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Penerapan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema Stokes dan Gauss; daftar itu ada pada Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan orientasi, lupa syarat kontinuitas, dan tertukarnya bentuk P dx dan bentuk fluks.</p>

  <details>
  <summary><h3>A. Orientasi batas yang terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala, lalu memperbaiki tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala tanda yang berlawanan</li>
    <li>Pemeriksaan arah batas</li>
    <li>Contoh persegi dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi terbalik membuat hasil teorema berbeda tanda dari hasil integral garis langsung. Gejala itu terlihat saat kedua sisi dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral garisnya, lalu bandingkan dengan sisi gandanya, kemudian periksa arah batasnya, misalnya persegi dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas persegi yang ditempuh searah jarum jam memberi hasil −2, bukan 2. Latihan: perbaiki hasil −6 pada medan putar tegar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 2 dan orientasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah searah jarum jam pada batas luar tanpa membalik tanda hasilnya.</p>

  </details>

  <details>
  <summary><h3>B. Menukar bentuk sirkulasi dengan bentuk fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keduanya, lalu memilih bentuk yang sesuai soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan integrannya</li>
    <li>Gejala hasil nol yang mencurigakan</li>
    <li>Contoh medan radial dan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk sirkulasi memakai selisih turunan, sedangkan bentuk fluks memakai jumlahnya. Menukar keduanya memberi hasil yang berbeda peran, misalnya fluks nol pada medan putar tegar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besaran yang diminta, lalu pilih bentuknya, kemudian periksa integrannya, misalnya medan radial dan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2π namun fluks 0 sehingga bentuk yang dipakai harus sesuai soal. Latihan: pilih bentuk untuk medan ⟨x, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk lain teorema; hanya dua bentuk standar yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab C Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk sirkulasi untuk soal aliran keluar.</p>

  </details>

  <details>
  <summary><h3>C. Lupa memeriksa kontinuitas medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan bersingularitas di dalam wilayah</li>
    <li>Hasil teorema yang menyimpang</li>
    <li>Contoh medan 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dengan singularitas di dalam wilayah tidak memenuhi syarat teorema sehingga hasilnya tidak sah. Pemeriksaan kontinuitas harus dijalankan sebelum teorema dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa singularitasnya, lalu tentukan wilayahnya, kemudian putuskan pemakaian teorema, misalnya medan 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0⟩ pada persegi yang memuat x = 0 tidak memenuhi syarat teorema. Latihan: periksa medan ⟨0, 1/y⟩ pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan singularitas melalui lubang; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 4 dan Subbab C Bab 10. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada wilayah yang memuat titik singular medan.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan batas lubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas lengkap, lalu memperbaiki hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas lubang yang terlewat</li>
    <li>Selisih hasil dengan perhitungan langsung</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah berlubang menuntut perhitungan seluruh batasnya, bukan hanya batas luar. Batas yang terlewat membuat hasilnya terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar seluruh batasnya, lalu hitung masing-masing, kemudian jumlahkan, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π, bukan 8π. Latihan: hitung untuk jari-jari luar 3 dan dalam 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan banyak lubang; contoh dibatasi satu lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 10 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya batas luar pada wilayah berlubang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekeliruan berganda, lalu memakai perbandingan dua jalur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tanda dan batas yang berpasangan</li>
    <li>Perbandingan dua jalur perhitungan</li>
    <li>Contoh wilayah bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan orientasi dan kesalahan batas dapat saling menutupi sehingga hasilnya tampak benar. Perbandingan dua jalur perhitungan memunculkan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua jalurnya, lalu bandingkan, kemudian periksa tanda dan batasnya, misalnya wilayah bersegmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil yang sama pada kedua jalur tetap perlu diperiksa bila integrannya nol di sebagian wilayah. Latihan: periksa hasil pada medan ⟨2x, 2y⟩ di wilayah bersegmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; perbandingan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang cocok pada dua jalur tanpa memeriksa integrannya.</p>

  </details>

  <details>
  <summary><h3>F. Menghitung integral lipat dengan batas terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas, lalu memperbaiki urutan integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas dan bawah tertukar</li>
    <li>Gejala hasil negatif pada luas</li>
    <li>Contoh wilayah tipe I</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral lipat yang tertukar membalik tanda hasil, termasuk pada luas yang seharusnya positif. Penyusunan batas dari bawah ke atas perlu diperiksa sebelum integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batasnya, lalu periksa urutannya, kemudian hitung ulang, misalnya wilayah tipe I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah di antara y = 0 dan y = 2x dengan batas tertukar memberi luas negatif. Latihan: perbaiki batas untuk wilayah di antara y = 1 dan y = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas berbentuk fungsi implisit; contoh memakai fungsi eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 4 dan integral lipat dua Buku 19 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil integrasi dengan batas yang tidak berurutan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Peta Keputusan: Pakai Teorema Green atau Integrasi Langsung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa peta keputusan untuk teorema Stokes; peta itu ada pada Buku 27 Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini menyusun kriteria memilih antara integral garis langsung dan jalan pintas teorema.</p>

  <details>
  <summary><h3>A. Kriteria pertama: bentuk batas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bentuk batas, lalu memilih metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bersegmen banyak</li>
    <li>Batas lengkung berparameter rumit</li>
    <li>Contoh dua batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dengan banyak segmen atau parameter rumit biasanya lebih ringan diselesaikan melalui integral lipat. Kriteria pertama karena itu adalah bentuk batas wilayahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk batasnya, lalu nilai beban parameternya, kemudian pilih metodenya, misalnya dua batas berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas segi enam beraturan lebih ringan diselesaikan dengan integral lipat. Latihan: pilih metode untuk batas lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan parameter rumit yang tak dapat ditulis; contoh memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 4 dan Subbab D Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memparameterisasi batas bersegmen banyak padahal integral lipat lebih ringan.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria kedua: bentuk integrannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integrannya, lalu memilih sisi yang lebih ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran sederhana pada integral lipat</li>
    <li>Integran rumit pada integral garis</li>
    <li>Contoh dua medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran yang sederhana lebih murah diintegralkan berulang, sedangkan integrannya yang rumit lebih baik dihindari. Kriteria kedua karena itu menyangkut bentuk integrannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan integrannya, lalu nilai kesulitannya, kemudian pilih sisinya, misalnya dua medan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih turunan yang tetap jauh lebih ringan daripada komponen berpangkat tinggi pada lintasan. Latihan: pilih sisi untuk medan ⟨x³ y², x² y³⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrannya yang tak terintegralkan secara elementer; contoh memakai bentuk polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 strategi perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integral lipat untuk integrannya yang rumit tanpa memeriksa komponennya.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria ketiga: syarat teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak teorema bila syarat gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas medan</li>
    <li>Wilayah tanpa lubang atau dengan batas lengkap</li>
    <li>Contoh medan bersingularitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema hanya dipakai bila syarat kontinuitas dan wilayah terpenuhi. Bila syarat gagal, integrasi langsung atau pemecahan wilayah menjadi pilihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syaratnya, lalu putuskan pemakaian teorema, kemudian pilih alternatifnya, misalnya medan bersingularitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0⟩ pada wilayah yang memuat x = 0 harus dihitung langsung. Latihan: putuskan metode untuk medan ⟨0, 1/y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah berlubang dengan potongan; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 4 dan Subbab A Bab 12. Sumber: MIT OpenCourseWare 18.02SC, *Notes: When to Use Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema meski syarat kontinuitasnya gagal.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan tiga tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan peta, lalu memutuskan metode pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan berurutan tiga kriteria</li>
    <li>Keputusan akhir metode</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memeriksa syarat lebih dulu, lalu bentuk integrannya, kemudian bentuk batasnya. Urutan itu mencegah pemakaian metode yang tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syaratnya, lalu integrannya, kemudian batasnya, dan terakhir putuskan metodenya, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada segitiga memenuhi syarat dan integrannya tetap sehingga integral lipat dipilih. Latihan: putuskan metode untuk medan ⟨y³, x³⟩ pada persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian beban secara kuantitatif; penilaian memakai bentuk aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta Buku 25 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa bentuk batas lebih dulu sehingga syarat teorema terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang sama ringan pada kedua metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode, lalu memakai pemeriksaan silang sebagai keuntungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban setara pada kedua metode</li>
    <li>Pemeriksaan silang antarmetode</li>
    <li>Contoh wilayah persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal memberi beban setara pada kedua metode sehingga pilihan bebas. Pada kasus itu kedua metode dipakai sebagai pemeriksaan silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan satu metode, lalu dengan metode lain, kemudian bandingkan hasilnya, misalnya wilayah persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada persegi satuan memberi hasil 2 dari kedua metode. Latihan: periksa hasil 4 pada persegi dua satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan silang untuk soal bersingularitas; bentuk itu dihitung satu metode saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian peta keputusan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 strategi perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih satu metode tanpa memanfaatkan kesempatan pemeriksaan silang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan pada wilayah berlubang berlapis; bentuk itu dibatasi pada Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan penilaian integral garis, luas, dan fluks dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Latihan sirkulasi pada segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu memeriksanya dengan integral lipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi tiga segmen</li>
    <li>Pemeriksaan dengan integral lipat</li>
    <li>Contoh segitiga (0, 0), (1, 0), (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi segitiga dihitung per segmen lalu diperiksa dengan integral lipat. Pemeriksaan itu menangkap kekeliruan tanda pada salah satu segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi ketiga segmennya, lalu jumlahkan hasilnya, kemudian periksa dengan integral lipat, misalnya segitiga bersudut tiga titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi sirkulasi 2 dari kedua jalur. Latihan: hitung medan ⟨−2y, 2x⟩ pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segitiga dengan titik sudut pecahan; latihan memakai bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan segmen tanpa memeriksa arah tiap sisinya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan luas dengan tiga rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu membandingkan hasil ketiga rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x dy, y dx, dan setengah selisih</li>
    <li>Perbandingan hasil</li>
    <li>Contoh elips</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas yang sama dihitung melalui tiga rumus untuk memastikan hasilnya konsisten. Perbandingan itu juga memperlihatkan rumus mana yang paling ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan rumus pertama, lalu kedua dan ketiga, kemudian bandingkan hasilnya, misalnya elips.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips dengan setengah sumbu 2 dan 1 memberi luas 2π dari ketiga rumus. Latihan: hitung luas lingkaran berjari-jari 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas wilayah tak tertutup; rumus hanya berlaku pada batas tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus luas pada lintasan yang belum tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Latihan fluks pada wilayah bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks, lalu memeriksanya dengan divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks per sisi bersegmen</li>
    <li>Pemeriksaan dengan integral lipat divergensi</li>
    <li>Contoh persegi panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks wilayah bersegmen dihitung per sisi lalu diperiksa dengan integral lipat divergensinya. Pemeriksaan itu menangkap kekeliruan normal pada salah satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung fluks tiap sisi, lalu jumlahkan, kemudian periksa dengan integral lipat, misalnya persegi panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada persegi panjang 2 kali 1 memberi fluks 4 dari kedua jalur. Latihan: hitung medan ⟨2x, 0⟩ pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan sisi lengkung; latihan memakai wilayah bersegmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 7 dan Subbab C Bab 11. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal yang sama untuk sisi yang berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>D. Latihan wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua batas, lalu memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan lubang</li>
    <li>Pemeriksaan dengan pengurangan luas</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan wilayah berlubang menuntut perhitungan dua batas dengan orientasi berlawanan. Hasilnya diperiksa dengan pengurangan luas atau divergensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas luarnya, lalu batas lubangnya, kemudian periksa hasilnya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π. Latihan: hitung fluks medan ⟨x, y⟩ pada cincin yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang dengan bentuk tak beraturan; latihan memakai lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 10 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua batas dengan orientasi yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan dan laporan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode, integrannya, hasil, verifikasi, tafsiran</li>
    <li>Pemeriksaan tiap bagian</li>
    <li>Contoh laporan lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan memuat metode yang dipilih, integrannya, hasil hitung, verifikasi, dan tafsiran. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan metode dan integrannya, lalu hasilnya, kemudian verifikasi dan tafsirannya, misalnya laporan lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat metode teorema, integrannya 2, hasil 2, verifikasi dengan integral garis, dan tafsiran putaran. Latihan: susun laporan untuk latihan fluks.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa verifikasi sehingga kekeliruan tanda tidak terlacak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Luas melalui Integral Garis</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan luas permukaan lengkung; bentuk itu ada pada Buku 21 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini khusus melatih perhitungan luas daerah tertutup melalui berbagai bentuk rumus teorema.</p>

  <details>
  <summary><h3>A. Latihan luas segitiga dan segi banyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu memeriksanya dengan rumus geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus setengah selisih pada segitiga</li>
    <li>Pemeriksaan dengan rumus geometri</li>
    <li>Contoh segitiga sebarang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas segitiga dapat dihitung dengan rumus integral garis lalu diperiksa dengan rumus setengah alas kali tinggi. Pemeriksaan itu memastikan tanda dan orientasinya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas segitiganya, lalu hitung integral garisnya, kemudian periksa dengan rumus geometri, misalnya segitiga sebarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga dengan titik (0, 0), (3, 0), (0, 2) memiliki luas 3 dari kedua cara. Latihan: hitung segitiga (1, 1), (4, 1), (1, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segi banyak dengan sisi lengkung; latihan dibatasi sisi lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 5 dan luas segitiga Buku 20 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sisi tanpa memperhatikan arah penelusurannya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan luas wilayah lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu memakai parameterisasi baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi lingkaran dan elips</li>
    <li>Rumus setengah selisih</li>
    <li>Contoh elips dengan sumbu 3 dan 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah lengkung paling ringkas dihitung dengan parameterisasi baku dan rumus setengah selisih. Bentuk itu menghindari integral yang rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi batasnya, lalu hitung setengah selisihnya, kemudian periksa hasilnya, misalnya elips.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips dengan setengah sumbu 3 dan 2 memiliki luas 6π. Latihan: hitung luas lingkaran berjari-jari 4 dengan rumus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas lengkung tak baku; latihan memakai elips dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 5 dan kurva parametrik Buku 21 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar setengah sumbu pada elips sehingga hasilnya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Latihan luas wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua batas, lalu memeriksanya dengan pengurangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua batas dengan orientasi berlawanan</li>
    <li>Pemeriksaan dengan pengurangan luas</li>
    <li>Contoh cincin persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah berlubang diperiksa dengan mengurangkan luas lubang dari luas luarnya. Kesamaan hasil kedua cara itu menjadi pemeriksaan yang kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas luarnya, lalu luas lubangnya, kemudian kurangkan, misalnya cincin persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin persegi berukuran luar 4 dan lubang 2 memiliki luas 12 dari kedua cara. Latihan: hitung cincin berukuran luar 5 dan lubang 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang berbentuk tak beraturan; latihan memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 5 dan Subbab B Bab 10. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Area by Line Integral*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan luas lubang alih-alih menguranginya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan luas dari parameterisasi tak baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas, lalu memeriksa hasilnya dengan sketsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi kurva tertutup tak baku</li>
    <li>Pemeriksaan dengan sketsa</li>
    <li>Contoh kurva berbentuk tetes</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tertutup tak baku diparameterisasi menurut bentuknya, lalu luasnya diperiksa dengan sketsa kasar. Pemeriksaan itu menangkap hasil yang jauh menyimpang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu hitung integral garisnya, kemudian periksa dengan sketsa, misalnya kurva berbentuk tetes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva yang membatasi wilayah seluas kira-kira 3 satuan harus memberi hasil mendekati 3. Latihan: periksa hasil 30 untuk wilayah yang tampak kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva dengan parameterisasi tidak halus; latihan memakai kurva halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemeriksaan sketsa Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil jauh dari taksiran sketsa tanpa memeriksa parameternya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan luas dan sirkulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus, lalu menjelaskan hubungan luas dengan sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan sirkulasi dan luas pada medan putar</li>
    <li>Pemilihan rumus yang tepat</li>
    <li>Contoh satu wilayah dua besaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan putar tegar, sirkulasi sama dengan dua kali luas sehingga satu perhitungan dapat dipakai untuk keduanya. Latihan ini menggabungkan kedua besaran pada satu wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luasnya, lalu kalikan dua untuk sirkulasi, kemudian periksa dengan integral garis, misalnya satu wilayah dua besaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah seluas 3 memberi sirkulasi 6 pada medan putar tegar. Latihan: hitung sirkulasi untuk wilayah seluas 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan putar tak seragam; contoh memakai putaran tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan luas. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 latihan luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan luas dengan sembarang faktor tanpa memeriksa medannya.</p>

  </details>

  <details>
  <summary><h3>F. Latihan luas dari titik sudut poligon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas poligon, lalu memeriksanya dengan rumus titik sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dari daftar titik sudut</li>
    <li>Urutan titik yang konsisten</li>
    <li>Contoh poligon empat titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas poligon dapat dihitung dari daftar titik sudutnya melalui integral garis. Urutan titiknya harus konsisten agar orientasinya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar titiknya, lalu hitung integral tiap sisi, kemudian periksa dengan rumus luas poligon, misalnya poligon empat titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poligon (0, 0), (2, 0), (2, 2), (0, 1) memiliki luas 3. Latihan: hitung luas poligon (0, 0), (3, 0), (2, 2), (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas poligon yang memotong dirinya sendiri; latihan memakai poligon sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 8. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Area by Line Integral*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun titik sudut tidak berurutan sehingga sisi-sisinya bersilangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Tinjauan Kaitan Curl, Sirkulasi, dan Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rangkuman teorema Stokes; rangkumannya ada pada Buku 27 Bab 13.</p>

<p><strong>Catatan:</strong> Bab ini merangkum hubungan curl lokal dengan sirkulasi global yang diwujudkan teorema Green.</p>

  <details>
  <summary><h3>A. Curl sebagai kerapatan sirkulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan, lalu memakainya untuk menaksir sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl sebagai putaran per satuan luas</li>
    <li>Penaksiran sirkulasi kecil</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl dapat dibaca sebagai kerapatan sirkulasi sehingga sirkulasi kecil sebanding curl dikali luasnya. Gagasan itu menjelaskan mengapa integral ganda curl memberi sirkulasi menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu kalikan dengan luas kecil, kemudian bandingkan dengan sirkulasi sesungguhnya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl 2 pada medan putar tegar memberi sirkulasi 0,02 pada wilayah seluas 0,01. Latihan: taksir sirkulasi wilayah seluas 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan formal kerapatan sirkulasi; gagasannya dipakai secara intuitif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir curl Buku 23 Bab 7 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan curl dengan keliling alih-alih luas wilayah.</p>

  </details>

  <details>
  <summary><h3>B. Alur dari lokal ke global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur, lalu menjelaskan peran penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl lokal pada setiap titik</li>
    <li>Penjumlahan atas wilayah</li>
    <li>Contoh wilayah terbagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur dari lokal ke global berjalan melalui penjumlahan curl pada potongan kecil wilayah. Batas dalam potongan saling meniadakan sehingga yang tersisa hanya batas luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi wilayah menjadi potongan, lalu jumlahkan sirkulasi potongannya, kemudian periksa batas dalamnya, misalnya wilayah terbagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah yang dibagi dua memberi jumlah sirkulasi sama dengan sirkulasi batas luarnya. Latihan: jelaskan alur untuk wilayah terbagi empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penjumlahan limit secara formal; alurnya dijelaskan melalui potongan berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penggabungan wilayah Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sirkulasi potongan tanpa meniadakan batas dalamnya.</p>

  </details>

  <details>
  <summary><h3>C. Rangkuman tiga besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga besaran, lalu menyebutkan hubungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl, sirkulasi, dan luas</li>
    <li>Hubungan pada medan putar tetap</li>
    <li>Contoh tiga besaran satu wilayah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl, sirkulasi, dan luas terhubung melalui teorema Green: sirkulasi adalah integral curl atas luas. Rangkuman itu menyatukan ketiga besaran yang dibahas pada bab-bab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu sirkulasinya, kemudian hubungkan dengan luasnya, misalnya medan putar tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl 3 pada wilayah seluas 4 memberi sirkulasi 12. Latihan: hitung sirkulasi bila curl 5 dan luas 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan curl berubah tanda; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab D Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Review of Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran curl dan sirkulasi pada rangkuman.</p>

  </details>

  <details>
  <summary><h3>D. Rangkuman dua bentuk teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua bentuk, lalu memilih yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi dan bentuk fluks</li>
    <li>Perbedaan integrannya</li>
    <li>Contoh satu medan dua besaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk teorema Green berbagi wilayah dan orientasi tetapi berbeda integrannya. Rangkuman itu memudahkan pemilihan bentuk pada soal baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besaran yang dicari, lalu pilih bentuknya, kemudian periksa integrannya, misalnya satu medan dua besaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x − y, x + y⟩ memberi sirkulasi 2π dan fluks 2π pada lingkaran satuan. Latihan: hitung kedua besaran untuk medan ⟨2x, −2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk ketiga teorema; hanya dua bentuk standar yang dirangkum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai integrannya yang satu untuk besaran yang lain.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: rangkuman yang gagal pada wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi rangkuman, lalu menambahkan batas lubangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas lubang yang harus dihitung</li>
    <li>Rangkuman yang perlu disesuaikan</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkuman curl dan sirkulasi harus disesuaikan pada wilayah berlubang karena batas lubang ikut menyumbang sirkulasi. Tanpa penyesuaian itu hasilnya terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas luarnya, lalu batas lubangnya, kemudian jumlahkan sesuai orientasinya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π, bukan 8π. Latihan: sesuaikan rangkuman untuk jari-jari luar 3 dan dalam 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang dengan singularitas di dalamnya; bentuknya ada pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rangkuman tanpa menghitung batas lubang pada wilayah berlubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Persiapan Teorema Stokes dari Sisi Dua Dimensi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan pola yang akan diangkat teorema Stokes ke permukaan ruang.</p>

  <details>
  <summary><h3>A. Pola Green yang diangkat ke permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan pola, lalu menjelaskan perpindahan dari bidang ke permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas wilayah bidang</li>
    <li>Batas permukaan ruang</li>
    <li>Contoh bidang datar dalam ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menghubungkan batas wilayah bidang dengan integral luasnya, sedangkan teorema Stokes menghubungkan batas permukaan dengan integral curl atas permukaan itu. Polanya sama dengan wilayah yang dinaikkan dimensinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali batasnya, lalu tentukan permukaannya, kemudian bandingkan pola kedua teorema, misalnya bidang datar dalam ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga pada bidang z = 0 memakai Green, sedangkan segitiga pada bidang miring memerlukan Stokes. Latihan: tentukan batas segitiga pada bidang x + y + z = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi permukaan; aturannya ada pada Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Green Bab 1 dan permukaan parametrik Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 menuju Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Green berlaku pada permukaan miring tanpa penyesuaian.</p>

  </details>

  <details>
  <summary><h3>B. Batas tertutup pada bidang miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas, lalu menjelaskan orientasinya terhadap permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas segitiga pada bidang miring</li>
    <li>Arah tempuh terhadap normal</li>
    <li>Contoh bidang x + y + z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas permukaan miring ditempuh sehingga permukaan berada di sebelah kiri arah normalnya. Aturan itu memperluas orientasi positif pada bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan normal permukaannya, lalu susun arah batasnya, kemudian hitung integralnya, misalnya bidang x + y + z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memiliki batas berarah sesuai normal bidangnya. Latihan: tentukan arah batas untuk normal sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan batas bercabang; contoh memakai segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bidang datar Buku 22 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 jembatan ke Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arah batas yang menempatkan permukaan di kanan normalnya.</p>

  </details>

  <details>
  <summary><h3>C. Komponen curl yang berperan pada bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integran, lalu menjelaskan komponen curl yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl penuh pada permukaan miring</li>
    <li>Komponen normal pada bidang datar</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan miring, seluruh komponen curl berperan melalui hasil kali titik dengan normalnya. Pada bidang datar mendatar, hanya komponen tegak yang berperan seperti pada teorema Green.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian hitung hasil kali titiknya, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bidang z = 0 hanya komponen z curl yang berperan. Latihan: tentukan komponen yang berperan pada bidang y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan lengkung; contoh memakai bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Buku 23 Bab 6 dan normal permukaan Buku 21 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Preparing for Stokes' Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hanya komponen z curl pada permukaan miring.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa luas permukaan menggantikan luas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan penggantian, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur luas permukaan</li>
    <li>Proyeksi pada bidang koordinat</li>
    <li>Contoh bidang miring dengan normal tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada teorema Stokes, unsur luas permukaan menggantikan unsur luas wilayah bidang. Unsur itu memuat faktor proyeksi yang bergantung arah normalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan unsur luas permukaannya, lalu hitung integrannya, kemudian bandingkan dengan proyeksinya, misalnya bidang miring dengan normal tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang dengan normal ⟨1, 1, 1⟩/√3 memiliki faktor proyeksi √3 terhadap bidang xy. Latihan: hitung faktor proyeksi untuk normal ⟨0, 0, 1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas unsur luas pada permukaan lengkung; bentuknya ada pada Buku 27 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan unsur luas Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 menuju Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor proyeksi sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang tidak dapat diproyeksikan tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas proyeksi, lalu memecah permukaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang melipat</li>
    <li>Pemecahan menjadi bagian tunggal</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang melipat tidak dapat diproyeksikan tunggal ke bidang koordinat sehingga dipecah menjadi bagian yang masing-masing tunggal. Pemecahan itu menjaga agar parameternya tetap sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah normalnya, lalu pecah permukaannya, kemudian hitung per bagian, misalnya setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola dipecah menjadi dua bagian agar proyeksinya tunggal. Latihan: pecah permukaan berbentuk pelana menjadi dua bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan Subbab A sampai C serta menutup rangkaian persiapan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 jembatan ke Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan permukaan melipat sebagai satu bagian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Verifikasi: Membandingkan Dua Jalur Perhitungan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil teorema dengan membandingkan jalur integral garis dan integral lipatnya.</p>

  <details>
  <summary><h3>A. Menyusun dua jalur perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kedua jalur, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur integral garis per segmen</li>
    <li>Jalur integral lipat</li>
    <li>Contoh segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi disusun dengan menghitung integral garis per segmen dan integral lipat atas wilayahnya. Kesamaan hasil kedua jalur menjadi bukti kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jalur garisnya, lalu jalur lipatnya, kemudian bandingkan hasilnya, misalnya segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada segitiga (0, 0), (1, 0), (1, 2) memberi 2 pada kedua jalur. Latihan: verifikasi medan ⟨−2y, 2x⟩ pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi untuk wilayah berlubang; bentuknya ada pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 verifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dua jalur yang sama-sama memakai integral lipat.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan dua bentuk teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua bentuk, lalu menjelaskan beda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi dan bentuk fluks</li>
    <li>Beda integrannya</li>
    <li>Contoh satu medan dua hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua bentuk teorema memperlihatkan bahwa keduanya menghitung besaran berbeda pada wilayah yang sama. Hasilnya tidak seharusnya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung bentuk sirkulasi, lalu bentuk fluks, kemudian bandingkan perannya, misalnya satu medan dua hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, −y⟩ memberi sirkulasi 0 dan fluks 2π pada lingkaran satuan. Latihan: hitung kedua bentuk untuk medan ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang memberi kedua hasil sama; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua bentuk harus memberi hasil yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa tanda dan orientasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda, lalu melacak sumber perbedaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda dari arah batas</li>
    <li>Tanda dari selisih turunan</li>
    <li>Contoh dua orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan tanda antara kedua jalur biasanya berasal dari orientasi batas atau urutan pengurangan turunan. Pemeriksaan tanda dijalankan sebelum mencari penyebab lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah batasnya, lalu urutan turunannya, kemudian bandingkan tandanya, misalnya dua orientasi berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil −2 pada jalur garis dan 2 pada jalur lipat menandakan orientasi batas yang terbalik. Latihan: perbaiki hasil −4 pada medan putar tegar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab lain selain tanda; penyebab aljabar diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 12. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Verifying with Two Routes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif tanpa melacak sumbernya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil pada wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas lengkap, lalu mencocokkan hasil kedua jalur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan lubang pada jalur garis</li>
    <li>Integral lipat di luar lubang</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada wilayah berlubang, jalur garis harus memuat batas lubangnya sedangkan jalur lipat berjalan di luar lubang. Kesamaan hasil keduanya memastikan batas sudah lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jalur garisnya, lalu jalur lipatnya, kemudian cocokkan hasilnya, misalnya cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π pada kedua jalur. Latihan: verifikasi fluks pada cincin yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lebih dari satu lubang; contoh dibatasi satu lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 verifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jalur garis tanpa batas lubang sehingga hasilnya tidak cocok.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: verifikasi yang cocok secara kebetulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kecocokan palsu, lalu menambah pemeriksaan ketiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran nol pada sebagian wilayah</li>
    <li>Pemeriksaan pada wilayah lebih kecil</li>
    <li>Contoh wilayah bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecocokan dua jalur dapat terjadi secara kebetulan bila integrannya nol pada sebagian wilayah. Pemeriksaan pada wilayah lebih kecil memunculkan kekeliruan yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua jalur, lalu ulangi pada wilayah lebih kecil, kemudian bandingkan hasilnya, misalnya wilayah bersegmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah yang dibagi dua memberi hasil sama pada kedua jalur meski salah pada satu bagian. Latihan: periksa bagian kiri wilayah itu secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan menyeluruh; pemeriksaan tambahan dilakukan pada bagian yang meragukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu kecocokan tanpa memeriksa bagian wilayah yang integrannya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Sirkulasi dan Fluks pada Bidang Planar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal permukaan ruang; soal semacam itu ada pada Buku 27 Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan bentuk teorema dan orientasi yang tepat.</p>

  <details>
  <summary><h3>A. Soal pemilihan bentuk teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk, lalu menjelaskan dasarnya pada soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci aliran keluar</li>
    <li>Kata kunci putaran</li>
    <li>Contoh dua soal cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita memuat kata kunci yang menunjukkan besaran yang dicari: aliran keluar menandakan fluks, sedangkan putaran menandakan sirkulasi. Kata kunci itu menentukan bentuk teorema yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca soal ceritanya, lalu tandai kata kuncinya, kemudian pilih bentuknya, misalnya dua soal cerita.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal tentang air yang keluar dari wadah dibaca sebagai fluks, sedangkan soal tentang kincir dibaca sebagai sirkulasi. Latihan: pilih bentuk untuk soal tentang asap yang menyebar dari cerobong.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan dua besaran sekaligus; bentuk itu dipecah pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 11 dan Subbab A Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk sirkulasi untuk soal aliran keluar.</p>

  </details>

  <details>
  <summary><h3>B. Soal orientasi batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan arah, lalu menghitung hasil dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah baku pada batas luar</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh sketsa searah jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal sering menetapkan arah batas yang berlawanan baku sehingga hasilnya perlu disesuaikan tandanya. Penetapan arah dijalankan sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca arah pada soalnya, lalu hitung dengan arah baku, kemudian sesuaikan tandanya, misalnya sketsa searah jarum jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi baku 2π pada sketsa searah jarum jam ditulis −2π. Latihan: sesuaikan hasil 8 untuk arah sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal tanpa sketsa; arah selalu dinyatakan pada soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orientasi Bab 8 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah pada sketsa sehingga tanda hasilnya berlawanan.</p>

  </details>

  <details>
  <summary><h3>C. Soal lubang di tengah wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan lubang, lalu menghitung dua batas dengan arah berlawanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang sebagai sumbangan negatif</li>
    <li>Orientasi berlawanan pada batas lubang</li>
    <li>Contoh lubang persegi di dalam persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan lubang di tengah wilayah menuntut batas luar dan batas lubang dihitung dengan arah berlawanan. Sumbangan lubang karena itu mengurangi hasil batas luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas luarnya, lalu batas lubang dengan arah berlawanan, kemudian jumlahkan hasilnya, misalnya lubang persegi di dalam persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi medan ⟨−y, x⟩ pada cincin persegi berukuran luar 4 dan lubang 2 bernilai 2(16 − 4) = 24. Latihan: hitung untuk lubang berukuran 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang yang letaknya tidak di tengah; kasus memakai lubang terpusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 10 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Circulation and Flux*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lubang dengan arah yang sama sehingga hasilnya bertambah.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan dua besaran sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua besaran, lalu menyusun jawabannya terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan sirkulasi dan fluks terpisah</li>
    <li>Penyusunan jawaban</li>
    <li>Contoh medan gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan dua besaran dijawab dengan menghitung keduanya secara terpisah. Penyusunan jawaban menjaga agar kedua hasil tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasinya, lalu fluksnya, kemudian susun jawabannya, misalnya medan gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x − y, x + y⟩ memberi sirkulasi 2π dan fluks 2π pada lingkaran satuan. Latihan: hitung keduanya untuk medan ⟨3x − y, x + 3y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan sumber dan putaran yang bergantung posisi; contoh memakai bentuk tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kedua hasil pada jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa dengan tiga cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda, syarat, dan besaran</li>
    <li>Penyusunan langkah soal gabungan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui tanda, syarat teorema, dan taksiran besar. Ketiga pemeriksaan itu menangkap kesalahan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun langkahnya, lalu hitung, kemudian periksa ketiga hal itu, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal pada medan putar tegar dengan wilayah bersegmen memberi hasil yang lolos ketiga pemeriksaan. Latihan: selesaikan soal pada medan ⟨x, y⟩ dengan wilayah berlubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan syarat sehingga teorema dipakai pada wilayah yang salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menyelesaikan Integral Sulit dengan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada integral garis dengan komponen polinomial berpangkat tinggi atas wilayah segitiga atau lingkaran.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyelesaian satu integral garis rumit yang lebih efisien diselesaikan lewat teorema.</p>

  <details>
  <summary><h3>A. Membaca soal integral garis kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca soal, lalu menilai kesulitan jalur langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen berpangkat tinggi</li>
    <li>Batas wilayah kasus</li>
    <li>Contoh ∮y³ dx − x³ dy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal kasus memuat komponen berpangkat tinggi sehingga jalur langsung memerlukan perhitungan panjang. Penilaian itu menjadi alasan pemakaian teorema.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan komponennya, lalu nilai beban jalur langsungnya, kemudian catat batas wilayahnya, misalnya ∮y³ dx − x³ dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∮y³ dx − x³ dy pada lingkaran menuntut integrasi pangkat tiga bila dihitung langsung. Latihan: nilai beban soal ∮x⁵ dy pada persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan komponen trigonometri; kasus memakai polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih jalur langsung tanpa menilai bebannya lebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun integrannya melalui teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integrannya, lalu menyederhanakannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan bentuk teorema</li>
    <li>Perhitungan selisih turunan</li>
    <li>Contoh integrannya −3(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah kedua adalah menyusun integrannya melalui selisih turunan silangnya. Penyederhanaan integrannya menentukan kemudahan integral lipat berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan P dan Q, lalu hitung selisih turunannya, kemudian sederhanakan integrannya, misalnya integrannya −3(x² + y²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk y³ dx − x³ dy memberi integrannya −3(x² + y²). Latihan: susun integrannya untuk bentuk x⁴ dy − y⁴ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrannya yang tak dapat disederhanakan; kasus memakai bentuk kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah turunan alih-alih selisihnya.</p>

  </details>

  <details>
  <summary><h3>C. Memilih koordinat untuk integral lipat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih koordinat, lalu menyusun batas integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat kartesius untuk wilayah segitiga</li>
    <li>Koordinat kutub untuk wilayah lingkaran</li>
    <li>Contoh dua wilayah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan koordinat mengikuti bentuk wilayahnya: segitiga memakai kartesius, sedangkan lingkaran memakai kutub. Pilihan itu memangkas batas integral lipatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk wilayahnya, lalu pilih koordinatnya, kemudian susun batasnya, misalnya dua wilayah berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran berjari-jari 2 pada integrannya −3(x² + y²) dihitung dengan koordinat kutub dan memberi −24π. Latihan: hitung integrannya −3(x² + y²) pada segitiga (0, 0), (1, 0), (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koordinat lain seperti elips; kasus memakai kartesius dan kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan koordinat kutub Buku 20 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Case Study with Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koordinat kartesius pada lingkaran sehingga batasnya menjadi akar.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dan menafsirkan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan integral lipat</li>
    <li>Tafsir tanda hasil</li>
    <li>Contoh hasil −24π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral lipat dihitung dengan batas yang sudah disusun, lalu tandanya ditafsirkan menurut orientasi batasnya. Tanda negatif menandakan putaran berlawanan arah baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral lipatnya, lalu periksa tandanya, kemudian tafsirkan arah putarannya, misalnya hasil −24π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil −24π pada lingkaran berjari-jari 2 menandakan putaran berlawanan arah medan pada arah baku. Latihan: tafsirkan hasil 12 pada kasus segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir fisis lanjutan; tafsirnya dibatasi pada arah putaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif sehingga arah putarannya tertukar.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dan laporan kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil, lalu menyusun laporan kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi dengan satu segmen</li>
    <li>Pemeriksaan tanda dan satuan</li>
    <li>Contoh laporan kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kasus diverifikasi dengan menghitung satu segmen pada jalur langsung atau dengan membandingkan dua bentuk teorema. Laporan memuat soal, integrannya, hasil, dan verifikasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama verifikasi hasilnya, lalu susun laporannya, kemudian periksa tanda dan satuannya, misalnya laporan kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat integrannya −3(x² + y²), hasil −24π, dan verifikasi melalui perbandingan dua bentuk. Latihan: susun laporan untuk kasus segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa verifikasi sehingga kekeliruan tanda tidak terlacak.</p>

  </details>

</details>
