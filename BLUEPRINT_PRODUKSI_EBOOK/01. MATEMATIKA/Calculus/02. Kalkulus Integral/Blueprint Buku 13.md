<h1>Aplikasi Integral pada Luas, Volume, dan Panjang Kurva: Potongan, Benda Putar, Busur, dan Permukaan</h1>

<p><strong>Catatan:</strong> Batas: buku ini menerapkan integral tentu pada geometri datar dan benda putar, yaitu luas daerah, volume benda putar, panjang busur, dan luas permukaan. Kerja, massa, pusat massa, dan nilai rata-rata menjadi milik Buku 14, ukuran bangun ruang beserta penampangnya menjadi milik Buku 15, integral lipat menjadi milik Buku 19, integral tak wajar menjadi milik Buku 12, dan teknik integrasi yang dipakai menjadi milik Buku 11. Rumus-rumus di sini dipakai sebagai alat, bukan diturunkan dari awal.</p>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Integral pada Luas, Volume, dan Panjang Kurva” menguraikan 21 bab berikut: Bab 1 Luas Daerah antara Dua Kurva; Bab 2 Volume Benda Putar dengan Metode Cakram; Bab 3 Volume Benda Putar dengan Metode Cincin; Bab 4 Volume Benda Putar dengan Metode Selimut Silinder; Bab 5 Volume dengan Penampang Melintang; Bab 6 Pemilihan Metode Volume dan Peta Keputusan; Bab 7 Panjang Busur Kurva Kartesius; Bab 8 Panjang Busur Kurva Parametrik dan Polar; Bab 9 Luas Permukaan Benda Putar; Bab 10 Luas Daerah pada Kurva Parametrik dan Polar; Bab 11 Aplikasi Luas pada Denah dan Penampang Nyata; Bab 12 Aplikasi Volume pada Tangki dan Galian; Bab 13 Verifikasi Hasil: Uji Dimensi dan Uji Skala; Bab 14 Pendahuluan Integrasi Numerik untuk Luas dan Volume; Bab 15 Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah; Bab 16 Kesalahan Umum Batas Integral dan Arah Rotasi; Bab 17 Latihan Memilih Cakram, Cincin, Selimut, atau Penampang; Bab 18 Aplikasi Terpadu dalam Satu Masalah Perancangan; Bab 19 Tinjauan Terpadu Luas, Volume, dan Panjang; Bab 20 Studi Kasus: Proyek Perancangan Benda Putar; Bab 21 Latihan Terpadu Bangun Gabungan. Kedua puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 06 pada rumpun 01 memuat grafik fungsi yang menjadi prasyarat pembacaan daerah.</p>

<details>
<summary><h2>Bab 1: Luas Daerah antara Dua Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka penerapan integral pada geometri dengan daerah yang dibatasi dua kurva. Luasnya dibaca sebagai jumlah potongan tegak, dan selisih tinggi potongan itu menjadi integrannya.</p>

  <details>
  <summary><h3>A. Gagasan potongan tegak dan selisih tinggi</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas gagasan potongan tegak dan selisih tinggi lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan luas antara dua kurva sebagai jumlah potongan tegak, lalu menuliskan integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan tegak dengan lebar dx</li>
    <li>Selisih tinggi sebagai panjang potongan</li>
    <li>Contoh y = x dan y = x² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah antara dua kurva dipecah menjadi potongan tegak selebar dx. Panjang setiap potongan adalah selisih tinggi kedua kurva pada posisi x, sehingga luasnya menjadi integral selisih itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kurva atas dan bawah, lalu susun selisih tingginya, kemudian integralkan pada selang yang sesuai, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas daerah antara y = x dan y = x² pada [0, 1] adalah ∫₀¹ (x − x²) dx = [½x² − ⅓x³]₀¹ = 1/6. Latihan: hitung luas antara y = x² dan y = x pada [0, 1] dengan urutan kurva yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang kurvanya berpotongan di dalam selang; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Buku 10 Bab 1 dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1 luas antara kurva. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan kurva bawah dari kurva atas tanpa memeriksa mana yang lebih tinggi pada selang itu.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan batas melalui titik potong</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas menentukan batas melalui titik potong lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas integrasi melalui titik potong kedua kurva, lalu memakai batas itu pada integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian persamaan titik potong</li>
    <li>Batas dari titik potong terkecil dan terbesar</li>
    <li>Contoh y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila batas tidak diberikan, titik potong kedua kurva menjadi batasnya. Titik potong dicari dengan menyamakan kedua persamaan, lalu batasnya diambil dari nilai terkecil dan terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama samakan kedua persamaannya, lalu selesaikan titik potongnya, kemudian pakai batas itu, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x dan y = x² berpotongan di x = 0 dan x = 1 sehingga batasnya [0, 1]. Latihan: tentukan batas untuk y = x² dan y = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik potong yang lebih dari dua; bentuk itu memerlukan pemecahan selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi keterampilan batas. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 batas dari titik potong. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas yang diberikan soal sebagai batas titik potong, padahal keduanya berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Kurva yang berganti posisi di dalam selang</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas kurva yang berganti posisi di dalam selang lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah selang ketika kedua kurva berganti posisi, lalu menjumlahkan luas setiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik potong di dalam selang sebagai titik pemecah</li>
    <li>Nilai mutlak selisih sebagai jalan ringkas</li>
    <li>Contoh y = x dan y = x³ pada [−1, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua kurva berganti posisi di dalam selang, integral tunggal selisihnya dapat menghasilkan selisih luas, bukan jumlah luas. Selang harus dipecah di titik potongnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potong di dalam selang, lalu pecah selangnya, kemudian jumlahkan luas setiap bagian, misalnya y = x dan y = x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas antara y = x dan y = x³ pada [−1, 1] adalah 1/2. Latihan: hitung luas antara y = x² dan y = x⁴ pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan di lebih dari satu titik; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi peringatan utama bab ini. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 kurva berganti posisi. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan selisih tanpa memecah selang, sehingga sebagian luas saling menghapus.</p>

  </details>

  <details>
  <summary><h3>D. Daerah yang dibatasi kurva terhadap sumbu y</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas daerah yang dibatasi kurva terhadap sumbu y lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integral terhadap y ketika potongan mendatar lebih sederhana, lalu menghitung luasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan mendatar dengan lebar dy</li>
    <li>Selisih absis sebagai panjang potongan</li>
    <li>Contoh x = y² dan x = y + 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian daerah lebih mudah dipotong mendatar, sehingga peubah integrasinya y. Panjang potongan menjadi selisih absis kedua kurva pada ketinggian y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kurva kanan dan kiri, lalu susun selisih absisnya, kemudian integralkan terhadap y, misalnya x = y² dan x = y + 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas daerah antara x = y² dan x = y + 2 adalah 9/2. Latihan: hitung luas antara x = y² dan x = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang lebih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pilihan arah. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1 integral terhadap y. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun integral terhadap y tanpa membalik persamaan kurvanya menjadi x sebagai fungsi y.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui taksiran geometri</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas pemeriksaan hasil melalui taksiran geometri lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir luas daerah melalui bentuk geometrinya, lalu membandingkan hasil integral dengan taksiran itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran melalui persegi pembatas</li>
    <li>Taksiran melalui segitiga atau trapesium</li>
    <li>Contoh luas 1/6 pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran geometri memberi batas kasar atas luas daerah. Hasil integral yang jauh di luar batas itu menandakan kekeliruan pada batas atau pada urutan kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar daerahnya, lalu taksir luasnya melalui bangun sederhana, kemudian bandingkan dengan hasil, misalnya luas 1/6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas 1/6 pada [0, 1] masih masuk akal karena daerahnya berada di dalam persegi berluas 0,5. Latihan: taksir luas antara y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran melalui integrasi numerik; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 taksiran luas. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang lebih besar daripada persegi pembatasnya tanpa memeriksa ulang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang tidak terbatas</h3></summary>

  <p><strong>Catatan:</strong> Bab 1 mengulas kasus batas: daerah yang tidak terbatas lewat selisih kurva atas–bawah pada batas tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali daerah yang tidak terbatas, lalu menyatakan bahwa luasnya memerlukan integral tak wajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh daerah di bawah 1/x² pada [1, ∞)</li>
    <li>Luas berhingga pada daerah tak terbatas</li>
    <li>Arahan ke Buku 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian daerah yang dibatasi dua kurva memanjang tanpa batas. Luasnya hanya dapat dinyatakan melalui integral tak wajar, dan nilainya dapat berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah daerahnya terbatas, lalu pilih alat yang sesuai, kemudian nyatakan hasilnya, misalnya 1/x² pada [1, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas daerah di bawah 1/x² pada [1, ∞) adalah 1. Latihan: tentukan status luas di bawah 1/x pada [1, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian integral tak wajar; cara itu sudah dibahas pada Buku 12 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menjadi jembatan ke Buku 12. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.1 luas tak terbatas. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung luas daerah tak terbatas dengan integral biasa, sehingga hasilnya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Volume Benda Putar dengan Metode Cakram</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar daerah terhadap sumbu sehingga setiap potongannya berupa cakram. Volume dijumlahkan dari cakram tipis, dan jari-jari cakram itu ditentukan oleh jarak kurva ke sumbu putar.</p>

  <details>
  <summary><h3>A. Gagasan cakram tipis dan jari-jarinya</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada gagasan cakram tipis dan jari-jarinya mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan cakram dari potongan tegak yang diputar, lalu menuliskan jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan tegak yang diputar menjadi cakram</li>
    <li>Jari-jari sebagai jarak kurva ke sumbu putar</li>
    <li>Contoh y = √x pada [0, 4] diputar terhadap sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potongan tegak setinggi kurva yang diputar terhadap sumbu menghasilkan cakram tipis. Jari-jarinya adalah jarak kurva ke sumbu putar, dan tebalnya adalah dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan sumbu putarnya, lalu tentukan jari-jari cakram, kemudian susun integral volumenya, misalnya y = √x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar y = √x pada [0, 4] terhadap sumbu x memberi volume π∫₀⁴ (√x)² dx = π[½x²]₀⁴ = 8π. Latihan: tentukan jari-jari cakram untuk y = x² pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda putar dengan lubang; bentuk itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 metode cakram. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jari-jari dari titik asal, bukan dari sumbu putarnya.</p>

  </details>

  <details>
  <summary><h3>B. Rumus volume dan penerapannya</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada rumus volume dan penerapannya mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus volume cakram, lalu menghitungnya untuk beberapa kurva sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>V = π∫y² dx</li>
    <li>Penguadratan yang wajib</li>
    <li>Contoh y = x pada [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume cakram dijumlahkan dari luas cakram πy² dikali tebal dx. Penguadratan jari-jari wajib, karena yang dijumlahkan adalah luas penampang, bukan tingginya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun jari-jarinya, lalu kuadratkan, kemudian integralkan, misalnya y = x pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar y = x pada [0, 2] terhadap sumbu x memberi volume 8π/3. Latihan: hitung volume untuk y = 2x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis mendatar lain; bentuk itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 rumus cakram. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan jari-jari tanpa menguadratkannya, sehingga volumenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap sumbu y dan penyesuaian peubah</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada pemutaran terhadap sumbu y dan penyesuaian peubah mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integral volume ketika pemutaran dilakukan terhadap sumbu y, lalu menyesuaikan peubah integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan kurva sebagai x fungsi y</li>
    <li>Rumus V = π∫x² dy</li>
    <li>Contoh x = y² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemutaran terhadap sumbu y menuntut jari-jari dinyatakan sebagai fungsi y. Integralnya disusun terhadap y, dan batasnya juga dinyatakan dalam y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan kurvanya sebagai x fungsi y, lalu susun jari-jarinya, kemudian integralkan terhadap y, misalnya x = y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar x = y² pada [0, 1] terhadap sumbu y memberi volume π/5. Latihan: hitung volume untuk x = √y pada [0, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai x fungsi y; bentuk itu memerlukan pemecahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi penyesuaian arah. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 pemutaran terhadap sumbu y. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus dx padahal pemutarannya terhadap sumbu y, sehingga peubahnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Pemutaran terhadap garis mendatar yang bukan sumbu</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada pemutaran terhadap garis mendatar yang bukan sumbu mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume ketika sumbu putarnya garis mendatar lain, lalu menentukan jari-jari yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai selisih terhadap garis putar</li>
    <li>Contoh y = √x diputar terhadap y = −1</li>
    <li>Pemeriksaan tanda jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila sumbu putarnya bukan sumbu x, jari-jarinya menjadi jarak kurva ke garis itu. Jarak tersebut adalah selisih ordinat, dan harus tetap positif sepanjang selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan garis putarnya, lalu hitung jarak kurva ke garis itu, kemudian integralkan, misalnya y = √x terhadap y = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar y = √x pada [0, 4] terhadap y = −1 memberi volume 68π/3. Latihan: hitung volume untuk y = x² pada [0, 1] terhadap y = −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis yang memotong daerah; bentuk itu dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi perluasan jari-jari. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 garis putar lain. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ordinat kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui perbandingan volume bangun</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada pemeriksaan hasil melalui perbandingan volume bangun mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan volume hasil integral dengan volume bangun sederhana, lalu memeriksa kewajarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabung pembatas sebagai pembanding</li>
    <li>Kerucut sebagai pembanding untuk kurva linear</li>
    <li>Contoh y = x pada [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume benda putar dapat diperiksa dengan membandingkannya terhadap tabung atau kerucut pembatas. Hasil yang berada di luar batas itu menandakan kekeliruan pada jari-jari atau batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembatasnya, lalu hitung volume bangun itu, kemudian bandingkan dengan hasil, misalnya y = x pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 8π/3 untuk y = x pada [0, 2] adalah sepertiga volume tabung pembatas 8π, sesuai bentuk kerucutnya. Latihan: periksa hasil untuk y = 2x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 pemeriksaan volume. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang lebih besar daripada tabung pembatas tanpa memeriksa ulang jari-jarinya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang menyentuh sumbu putar</h3></summary>

  <p><strong>Catatan:</strong> Metode cakram pada kasus batas: daerah yang menyentuh sumbu putar mengintegralkan πR² tegak lurus sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani daerah yang sebagian sisinya berimpit dengan sumbu putar, lalu memastikan cakramnya tidak berlubang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi daerah yang berimpit dengan sumbu</li>
    <li>Tidak adanya lubang pada cakram</li>
    <li>Contoh daerah di antara y = x dan sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila salah satu sisi daerah berimpit dengan sumbu putar, cakramnya pejal tanpa lubang. Keadaan itu sesuai dengan rumus cakram sederhana, dan tidak memerlukan pengurangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak sisi daerah, lalu pastikan tidak ada lubang, kemudian pakai rumus cakram, misalnya daerah antara y = x dan sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x dan sumbu x yang diputar terhadap sumbu x menghasilkan cakram pejal. Latihan: tentukan apakah daerah antara y = x dan y = 2x berlubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan sisi yang hanya menyinggung sumbu di satu titik; bentuk itu tetap pejal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi jembatan ke Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 cakram pejal. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus cakram pada daerah berlubang, sehingga volumenya terlalu besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Volume Benda Putar dengan Metode Cincin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani daerah yang tidak menyentuh sumbu putar. Setiap potongan menjadi cincin berlubang, dan volumenya adalah selisih dua cakram.</p>

  <details>
  <summary><h3>A. Gagasan cincin dan dua jari-jarinya</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada gagasan cincin dan dua jari-jarinya memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan cincin dari daerah berlubang, lalu menuliskan kedua jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari luar dan jari-jari dalam</li>
    <li>Selisih luas dua cakram</li>
    <li>Contoh daerah antara y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah yang tidak menyentuh sumbu putar menghasilkan cincin berlubang. Volumenya adalah selisih volume cakram luar dan cakram dalam, sehingga jari-jari luar dan dalam harus ditentukan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jari-jari luar, lalu jari-jari dalam, kemudian susun selisihnya, misalnya daerah antara y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x dan y = x² diputar terhadap sumbu x menghasilkan cincin dengan jari-jari luar x dan jari-jari dalam x². Latihan: tentukan kedua jari-jari untuk daerah antara y = 2x dan y = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cincin yang jari-jari dalamnya berubah perpotongan; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 metode cincin. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jari-jari luar dan dalam dapat dipertukarkan, sehingga volumenya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Rumus dan penerapannya</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada rumus dan penerapannya memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus cincin, lalu menghitung volume untuk beberapa daerah sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>V = π∫(R² − r²) dx</li>
    <li>Penguadratan masing-masing jari-jari</li>
    <li>Contoh daerah antara y = x dan y = x² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume cincin dijumlahkan dari selisih luas kedua cakram. Setiap jari-jari dikuadratkan sendiri, karena selisih kuadrat tidak sama dengan kuadrat selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kedua jari-jarinya, lalu kuadratkan masing-masing, kemudian integralkan selisihnya, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume daerah antara y = x dan y = x² pada [0, 1] terhadap sumbu x adalah π∫₀¹ (x² − x⁴) dx = π(1/3 − 1/5) = 2π/15. Latihan: hitung volume untuk daerah antara y = x dan y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis tegak; bentuk itu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 rumus cincin. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (R − r)² sebagai pengganti R² − r², sehingga volumenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap garis tegak</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada pemutaran terhadap garis tegak memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan metode cincin ketika pemutaran terhadap garis tegak, lalu menentukan jari-jari terhadap garis itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai jarak mendatar ke garis putar</li>
    <li>Integral terhadap y</li>
    <li>Contoh x = y² diputar terhadap x = −1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemutaran terhadap garis tegak menuntut jari-jari yang diukur mendatar, sehingga integralnya disusun terhadap y. Jarak diukur dari garis putar, bukan dari sumbu y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan garis putarnya, lalu susun jari-jari mendatarnya, kemudian integralkan terhadap y, misalnya x = y² terhadap x = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar x = y² pada [0, 1] terhadap x = −1 memberi cincin dengan jari-jari luar 1 + y² dan jari-jari dalam 1. Latihan: tentukan kedua jari-jari untuk x = y² terhadap x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis putar yang memotong daerah; bentuk itu dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi penyesuaian arah. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 cincin pada garis tegak. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jari-jari dari sumbu y walaupun garis putarnya x = −1.</p>

  </details>

  <details>
  <summary><h3>D. Daerah yang kurvanya berpotongan di dalam selang</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada daerah yang kurvanya berpotongan di dalam selang memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah perhitungan cincin ketika kurvanya berpotongan, lalu memastikan jari-jari luar dan dalam tetap benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran posisi kurva di titik potong</li>
    <li>Pemecahan selang pada titik itu</li>
    <li>Contoh y = x² dan y = 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong di dalam selang menukar posisi kurva, sehingga jari-jari luar dan dalam berganti. Perhitungan harus dipecah pada titik potong itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potongnya, lalu pecah selangnya, kemudian tentukan jari-jari pada setiap bagian, misalnya y = x² dan y = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² dan y = 2x berpotongan di x = 0 dan x = 2 sehingga batasnya [0, 2] tanpa pemecahan tambahan. Latihan: periksa apakah y = x² dan y = 2 − x berpotongan di dalam [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan lebih dari satu titik; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 1 Subbab C. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 cincin dengan titik potong. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan jari-jari yang sama di seluruh selang walaupun kurvanya bertukar posisi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan metode cakram</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada perbandingan dengan metode cakram memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara cakram dan cincin berdasarkan letak daerah, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakram untuk daerah yang menyentuh sumbu</li>
    <li>Cincin untuk daerah berlubang</li>
    <li>Contoh dua daerah yang mirip</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode bergantung pada apakah daerahnya menyentuh sumbu putar. Daerah yang menyentuh sumbu cukup memakai cakram, sedangkan daerah berlubang memerlukan cincin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak daerah terhadap sumbu, lalu pilih metodenya, kemudian susun integralnya, misalnya dua daerah yang mirip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x dan sumbu x memakai cakram, sedangkan daerah antara y = x dan y = x² memakai cincin. Latihan: pilih metode untuk daerah antara y = x² dan y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan melalui metode selimut; perbandingan itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi patokan pemilihan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 pemilihan cakram atau cincin. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cincin pada daerah yang menyentuh sumbu, sehingga pekerjaannya lebih panjang tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: cincin yang jari-jari dalamnya nol di satu titik</h3></summary>

  <p><strong>Catatan:</strong> Metode cincin pada kasus batas: cincin yang jari-jari dalamnya nol di satu titik memakai π(R² − r²) terhadap sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani cincin yang jari-jari dalamnya menyusut menjadi nol di satu titik, lalu menjelaskan akibatnya pada bentuk benda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah yang menyinggung sumbu di satu titik</li>
    <li>Bentuk ujung yang meruncing</li>
    <li>Contoh daerah antara y = x² dan y = 0 di titik nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila jari-jari dalam menyusut menjadi nol di satu titik, cincinnya menjadi cakram pejal di titik itu. Rumus cincin tetap berlaku, dan bentuk ujungnya menjadi meruncing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik tempat jari-jari dalam nol, lalu tetap pakai rumus cincin, kemudian periksa bentuknya, misalnya y = x² dan sumbu x di titik nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jari-jari dalam nol hanya di x = 0 sehingga rumus cincin tetap sah sepanjang selang. Latihan: periksa titik tempat jari-jari dalam nol untuk daerah antara y = x² dan y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang meruncing pada seluruh selang; bentuk itu menjadi kasus cakram.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 10. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 cincin menyusut. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik tempat jari-jari dalam nol, sehingga bentuk benda yang dilaporkan tidak sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Volume Benda Putar dengan Metode Selimut Silinder</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar potongan yang sejajar sumbu putar. Setiap potongan menjadi selimut tipis, dan volumenya adalah keliling selimut kali tingginya kali tebalnya.</p>

  <details>
  <summary><h3>A. Gagasan selimut tipis dan unsur-unsurnya</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada gagasan selimut tipis dan unsur-unsurnya mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan selimut dari potongan yang sejajar sumbu putar, lalu menuliskan unsur-unsurnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan sejajar sumbu putar</li>
    <li>Jari-jari, tinggi, dan tebal selimut</li>
    <li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potongan yang sejajar sumbu putar membentuk selimut tipis. Volumenya adalah keliling selimut dikali tingginya dikali tebalnya, sehingga tiga unsur itu harus ditentukan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jari-jari selimutnya, lalu tingginya, kemudian tebalnya, misalnya y = x² terhadap sumbu y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x² pada [0, 1] yang diputar terhadap sumbu y menghasilkan selimut berjari-jari x dan tinggi x². Latihan: tentukan tiga unsur selimut untuk y = √x terhadap sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut dengan sumbu putar tegak terhadap potongan; bentuk itu justru kasus cakram.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.3 metode selimut. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar jari-jari dengan tinggi selimut, sehingga volumenya salah secara sistematis.</p>

  </details>

  <details>
  <summary><h3>B. Rumus volume selimut dan penerapannya</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada rumus volume selimut dan penerapannya mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus volume selimut, lalu menghitungnya untuk beberapa daerah sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>V = 2π∫(jari-jari)(tinggi) dx</li>
    <li>Tidak ada penguadratan pada selimut</li>
    <li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume selimut dijumlahkan dari keliling 2πr dikali tinggi dan tebal. Tidak ada penguadratan, karena yang dijumlahkan adalah luas permukaan selimut, bukan luas penampang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun jari-jari dan tingginya, lalu kalikan dengan 2π, kemudian integralkan, misalnya y = x² terhadap sumbu y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume y = x² pada [0, 1] terhadap sumbu y dengan selimut silinder adalah 2π∫₀¹ x·x² dx = 2π[¼x⁴]₀¹ = π/2. Latihan: hitung volume y = x² pada [0, 2] terhadap sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut yang tingginya berubah tanda; bentuk itu memerlukan pemeriksaan daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 rumus selimut. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguadratkan jari-jari pada rumus selimut karena terbawa kebiasaan rumus cakram.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap garis tegak yang bukan sumbu y</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada pemutaran terhadap garis tegak yang bukan sumbu y mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume selimut ketika sumbu putarnya garis tegak lain, lalu menentukan jari-jari terhadap garis itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai jarak mendatar ke garis putar</li>
    <li>Contoh y = x² pada [0, 1] terhadap x = 2</li>
    <li>Pemeriksaan tanda jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila garis putarnya bukan sumbu y, jari-jarinya menjadi jarak mendatar kurva ke garis itu. Jarak tersebut harus tetap positif sepanjang selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan garis putarnya, lalu hitung jarak mendatarnya, kemudian integralkan, misalnya y = x² terhadap x = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume y = x² pada [0, 1] terhadap x = 2 adalah 5π/6. Latihan: hitung volume y = x pada [0, 1] terhadap x = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis putar yang memotong daerah; bentuk itu dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi perluasan jari-jari. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 selimut pada garis lain. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai absis kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara selimut dan cincin</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada memilih antara selimut dan cincin mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode yang lebih sederhana untuk sebuah daerah, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selimut memerlukan satu integral, cincin memerlukan penguraian fungsi</li>
    <li>Contoh y = x² dan y = 2 − x</li>
    <li>Perbandingan panjang pekerjaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode ditentukan oleh kemudahan penulisan, bukan oleh kebiasaan. Selimut sering lebih singkat ketika fungsi mudah diselesaikan terhadap peubah yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kemudahan menulis fungsi, lalu bandingkan kedua metode, kemudian pilih yang lebih singkat, misalnya y = x² dan y = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x² dan y = 2 − x lebih singkat dihitung dengan selimut terhadap sumbu y. Latihan: pilih metode untuk daerah antara y = x² dan y = 1 terhadap sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan melalui gambar; gambar dipakai sebagai alat bantu, bukan patokan tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Bab 3 Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.3 pemilihan selimut atau cincin. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode hanya karena lebih dikenal, sehingga pekerjaan menjadi jauh lebih panjang.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui tabung pembatas</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada pemeriksaan hasil melalui tabung pembatas mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa volume selimut melalui tabung pembatas, lalu menyimpulkan kewajaran hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabung dengan jari-jari terbesar dan tinggi terbesar</li>
    <li>Batas atas volume</li>
    <li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume selimut selalu lebih kecil daripada tabung pembatas yang memakai jari-jari dan tinggi terbesar. Batas itu menangkap kekeliruan besar pada unsur selimutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan tabung pembatasnya, lalu hitung volumenya, kemudian bandingkan dengan hasil, misalnya y = x² terhadap sumbu y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil π/2 untuk y = x² pada [0, 1] masih di bawah tabung pembatas berjari-jari 1 dan tinggi 1 yang volumenya 2π. Latihan: periksa hasil untuk y = x² pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.3 pemeriksaan selimut. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang melebihi tabung pembatasnya tanpa memeriksa ulang unsur selimutnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang seluruhnya berada di satu sisi garis putar</h3></summary>

  <p><strong>Catatan:</strong> Metode selimut silinder pada kasus batas: daerah yang seluruhnya berada di satu sisi garis putar mengintegralkan 2π·jari-jari·tinggi sejajar sumbu putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan daerah berada di satu sisi garis putar, lalu menangani daerah yang melintasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat jarak positif pada selimut</li>
    <li>Contoh daerah yang melintasi garis putar</li>
    <li>Pemecahan atau penggantian metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus selimut menuntut jarak yang positif, sehingga daerahnya harus berada di satu sisi garis putar. Daerah yang melintasi garis putar harus dipecah atau dihitung dengan metode lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak daerahnya, lalu pilih metode atau pecah selangnya, kemudian hitung, misalnya daerah yang melintasi garis putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah yang melintasi x = 1 tidak dapat dihitung dengan satu integral selimut terhadap garis itu. Latihan: periksa letak daerah antara y = x² dan y = 1 terhadap x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan menjadi dua selimut berlawanan arah; bentuk itu jarang dan di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 10. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 selimut satu sisi. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selimut pada daerah yang melintasi garis putar, sehingga sebagian volumenya terhitung dua kali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Volume dengan Penampang Melintang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperumum metode volume. Yang dijumlahkan bukan lagi cakram atau cincin, melainkan luas penampang yang bentuknya diberikan, dan alasnya cukup berupa daerah datar sembarang.</p>

  <details>
  <summary><h3>A. Gagasan penampang melintang</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada gagasan penampang melintang mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan volume sebagai jumlah luas penampang, lalu menyusun integralnya dari luas itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang tegak lurus sumbu tertentu</li>
    <li>Luas penampang sebagai fungsi posisi</li>
    <li>Contoh penampang persegi pada alas segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda dengan penampang melintang dapat dihitung volumenya dengan menjumlahkan luas penampang sepanjang sumbu. Bentuk penampangnya bebas, asalkan luasnya dapat dinyatakan sebagai fungsi posisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah penampangnya, lalu nyatakan luasnya, kemudian integralkan pada selang alasnya, misalnya penampang persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas berbentuk segitiga dengan penampang persegi tegak lurus sumbu x memberi volume tertentu yang dihitung dari luas persegi. Latihan: susun luas penampang bila bentuknya setengah lingkaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda dengan penampang yang berubah arah; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi gagasan pokok bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 penampang melintang. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang sisi penampang, bukan luasnya, sehingga hasilnya bukan volume.</p>

  </details>

  <details>
  <summary><h3>B. Penampang persegi dan persegi panjang</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada penampang persegi dan persegi panjang mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun luas penampang persegi dari panjang sisi alas, lalu menghitung volumenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi persegi sebagai panjang potongan alas</li>
    <li>Luas penampang = s²</li>
    <li>Contoh alas daerah antara y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang persegi memiliki luas sisi kuadrat, dan sisinya ditentukan oleh panjang potongan alas. Karena itu volumenya memuat kuadrat panjang potongan, bukan panjangnya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan panjang potongan alas, lalu kuadratkan sebagai luas penampang, kemudian integralkan, misalnya daerah antara y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas antara y = x dan y = x² dengan penampang persegi tegak lurus sumbu x memberi volume 1/30 satuan kubik. Latihan: hitung volume bila penampangnya persegi panjang dengan tinggi dua kali lebarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang yang bentuknya berubah sepanjang sumbu; bentuk itu jarang dan di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penerapan pertama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 penampang persegi. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan panjang sisi tanpa menguadratkannya, sehingga hasilnya bukan volume.</p>

  </details>

  <details>
  <summary><h3>C. Penampang segitiga dan setengah lingkaran</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada penampang segitiga dan setengah lingkaran mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun luas penampang segitiga sama sisi dan setengah lingkaran, lalu menghitung volumenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas segitiga sama sisi dari sisinya</li>
    <li>Luas setengah lingkaran dari diameternya</li>
    <li>Contoh alas yang sama dengan bentuk berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk penampang menentukan rumus luasnya. Segitiga sama sisi memakai faktor akar tiga, sedangkan setengah lingkaran memakai seperdelapan π kali kuadrat sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih rumus luas penampangnya, lalu susun fungsinya, kemudian integralkan, misalnya segitiga sama sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penampang segitiga sama sisi pada alas yang sama memberi volume akar tiga per empat kali volume penampang persegi. Latihan: hitung volume dengan penampang setengah lingkaran pada alas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang yang tidak seragam sepanjang sumbu; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi perluasan bentuk. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 penampang segitiga. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus luas segitiga sembarang, sehingga faktor akar tiganya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Penampang tegak lurus sumbu y</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada penampang tegak lurus sumbu y mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integral volume ketika penampangnya tegak lurus sumbu y, lalu menyesuaikan peubahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang potongan mendatar sebagai sisi penampang</li>
    <li>Integral terhadap y</li>
    <li>Contoh alas x = y² dan x = y + 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang yang tegak lurus sumbu y memiliki sisi berupa potongan mendatar alas. Integralnya disusun terhadap y, dan batasnya diambil dari rentang y alas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan panjang potongan mendatarnya, lalu susun luas penampangnya, kemudian integralkan terhadap y, misalnya alas antara x = y² dan x = y + 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas antara x = y² dan x = y + 2 dengan penampang persegi memberi volume yang dihitung terhadap y. Latihan: susun luas penampang untuk alas antara x = y² dan x = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang yang miring terhadap sumbu; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 1 Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 penampang pada sumbu y. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan terhadap x padahal penampangnya tegak lurus sumbu y.</p>

  </details>

  <details>
  <summary><h3>E. Membaca alas dari gambar dan dari pertidaksamaan</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada membaca alas dari gambar dan dari pertidaksamaan mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca alas benda dari gambar maupun pertidaksamaan, lalu memastikan batas dan panjang potongannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan batas dari gambar</li>
    <li>Pembacaan batas dari pertidaksamaan</li>
    <li>Contoh alas berbentuk daerah di antara dua kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alas benda dapat dinyatakan melalui gambar atau pertidaksamaan. Keduanya harus memberi batas dan panjang potongan yang sama sebelum integralnya disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca batasnya, lalu tentukan panjang potongannya, kemudian susun integralnya, misalnya alas antara dua kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas yang dinyatakan 0 ≤ x ≤ 1 dan x² ≤ y ≤ x memberi potongan setinggi x − x². Latihan: baca alas yang dinyatakan 0 ≤ y ≤ 2 dan y² ≤ x ≤ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alas dengan batas yang berubah bentuk; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi keterampilan pembacaan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 membaca alas. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas dari gambar tanpa mencocokkannya dengan pertidaksamaan, sehingga panjang potongannya salah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: penampang yang luasnya nol di satu ujung</h3></summary>

  <p><strong>Catatan:</strong> Metode penampang melintang pada kasus batas: penampang yang luasnya nol di satu ujung mengintegralkan A(x) atau A(y) sesuai bentuk alas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani benda yang penampangnya menyusut menjadi nol di satu ujung, lalu menjelaskan bentuknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung yang meruncing</li>
    <li>Luas penampang nol tanpa mengubah rumus</li>
    <li>Contoh alas berbentuk segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda dengan penampang yang menyusut menjadi nol memiliki ujung meruncing. Rumus volume tetap berlaku, dan titik nol itu tidak menuntut penanganan khusus karena luasnya berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik tempat luas penampang nol, lalu tetap pakai rumusnya, kemudian periksa bentuk ujungnya, misalnya alas berbentuk segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas segitiga dengan penampang tegak lurus salah satu sisinya memberi ujung meruncing di titik sudut. Latihan: periksa ujung benda dengan alas berbentuk trapesium.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang yang luasnya nol di seluruh selang; bentuk itu berarti bendanya tidak ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi jembatan ke Bab 6. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 penampang menyusut. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap luas penampang nol di satu ujung membuat volumenya tak wajar, sehingga rumusnya ditinggalkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pemilihan Metode Volume dan Peta Keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun keempat metode volume menjadi satu peta keputusan. Metode dipilih dari letak daerah terhadap sumbu putar dan dari kemudahan penulisan fungsinya.</p>

  <details>
  <summary><h3>A. Dua pertanyaan penentu pilihan</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan metode volume pada dua pertanyaan penentu pilihan menimbang arah irisan serta kemudahan integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan dua pertanyaan penentu pilihan metode, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah daerah menyentuh sumbu putar</li>
    <li>Apakah fungsi mudah ditulis terhadap peubah integrasi</li>
    <li>Contoh daerah antara y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode hanya bergantung pada dua pertanyaan: apakah daerah menyentuh sumbu putar, dan apakah fungsinya mudah ditulis terhadap peubah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan letak daerahnya, lalu tanyakan kemudahan penulisannya, kemudian pilih metodenya, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x dan y = x² menyentuh titik asal sehingga memakai cincin dengan jari-jari dalam nol di satu titik. Latihan: tetapkan dua pertanyaan itu untuk daerah antara y = x² dan y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan melalui gambar berskala; gambar hanya alat bantu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 sampai Bab 5 dan menjadi dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 peta metode. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode berdasarkan kebiasaan, bukan berdasarkan dua pertanyaan penentu itu.</p>

  </details>

  <details>
  <summary><h3>B. Peta keputusan cakram, cincin, dan selimut</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan metode volume pada peta keputusan cakram, cincin, dan selimut menimbang arah irisan serta kemudahan integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta keputusan untuk memilih antara cakram, cincin, dan selimut, lalu menuliskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakram: daerah menyentuh sumbu putar dan potongan tegak lurus</li>
    <li>Cincin: daerah berlubang dengan potongan tegak lurus</li>
    <li>Selimut: potongan sejajar sumbu putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memetakan letak daerah dan arah potongan ke metode yang dipakai. Arah potongan menentukan apakah metode cakram-cincin atau selimut yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah potongannya, lalu periksa letak daerahnya, kemudian pilih metodenya, misalnya tiga daerah berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan tegak lurus pada daerah berlubang memakai cincin, sedangkan potongan sejajar sumbu memakai selimut. Latihan: pilih metode untuk daerah antara y = x² dan y = 2x terhadap sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode penampang melintang di dalam peta; metode itu dipakai bila bentuk penampangnya diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 3 Subbab E serta Bab 4 Subbab D. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 peta keputusan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih selimut pada potongan yang tegak lurus sumbu putar, sehingga unsur selimutnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Peta keputusan untuk penampang melintang</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan metode volume pada peta keputusan untuk penampang melintang menimbang arah irisan serta kemudahan integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan metode penampang melintang pada peta, lalu memakainya ketika bentuk penampang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang diberikan bentuknya</li>
    <li>Alas bebas, bukan daerah antara dua kurva</li>
    <li>Contoh alas segitiga dengan penampang persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode penampang melintang dipakai ketika bentuk penampangnya diberikan, bukan ketika daerahnya diputar. Alasnya boleh berupa daerah apa pun yang batasnya jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah bentuk penampang diberikan, lalu susun luasnya, kemudian integralkan pada alas, misalnya alas segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas segitiga dengan penampang persegi tidak termasuk benda putar, tetapi tetap dihitung dengan prinsip penjumlahan. Latihan: pilih metode untuk alas lingkaran dengan penampang persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang penampangnya diberikan hanya melalui gambar tanpa ukuran; bentuk itu memerlukan pembacaan tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 5 Subbab A. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 peta penampang. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode benda putar pada alas yang bentuk penampangnya diberikan, sehingga modelnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan panjang pekerjaan dua metode</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan metode volume pada perbandingan panjang pekerjaan dua metode menimbang arah irisan serta kemudahan integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan panjang pekerjaan dua metode pada satu daerah, lalu memilih yang lebih efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh daerah antara y = x² dan y = 2 − x</li>
    <li>Selimut dengan satu integral</li>
    <li>Cincin dengan penguraian fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian daerah dapat dihitung dengan dua metode, tetapi salah satunya jauh lebih panjang. Perbandingan dilakukan sebelum memulai, bukan setelah pekerjaan selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kedua integralnya, lalu bandingkan panjangnya, kemudian pilih yang lebih singkat, misalnya y = x² dan y = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x² dan y = 2 − x lebih singkat dengan selimut terhadap sumbu y. Latihan: bandingkan untuk daerah antara y = x² dan y = 4 terhadap sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengukur panjang pekerjaan secara kuantitatif; yang dibandingkan adalah jumlah langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi latihan pemilihan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 perbandingan metode. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dengan metode yang lebih panjang tanpa membandingkan, sehingga pekerjaan berlipat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua metode yang sama panjangnya</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan metode volume pada kasus batas: dua metode yang sama panjangnya menimbang arah irisan serta kemudahan integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani keadaan ketika dua metode sama panjangnya, lalu memilih berdasarkan risiko keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh daerah simetris</li>
    <li>Risiko keliru pada masing-masing metode</li>
    <li>Pilihan berdasarkan pemeriksaan yang tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua metode sama panjang, pilihan dijatuhkan pada metode dengan risiko keliru lebih kecil. Pemeriksaan yang tersedia, misalnya uji dimensi, ikut menentukan pilihan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan panjangnya, lalu bandingkan risikonya, kemudian pilih, misalnya daerah simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada daerah simetris, metode cincin lebih mudah diperiksa dengan uji skala daripada selimut. Latihan: pilih metode untuk daerah antara y = x² dan y = 1 terhadap sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan melalui perangkat lunak; pilihan tetap dibuat oleh perancang soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menjadi jembatan ke Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 risiko metode. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode yang lebih rawan keliru hanya karena tampak lebih singkat pada awalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Panjang Busur Kurva Kartesius</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan gagasan potongan dari luas ke panjang. Potongan kecil kurva lurus didekati oleh segitiga kecil, dan unsur panjangnya itu dijumlahkan sepanjang kurva.</p>

  <details>
  <summary><h3>A. Unsur panjang ds dan segitiga kecil</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada unsur panjang ds dan segitiga kecil memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan unsur panjang busur dari segitiga kecil, lalu menuliskannya dalam bentuk diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan dx dan dy pada kurva</li>
    <li>Hubungan ds² = dx² + dy²</li>
    <li>Contoh y = x pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potongan kecil kurva mendekati garis lurus, sehingga unsurnya membentuk segitiga siku-siku dengan sisi dx dan dy. Unsur panjang busur adalah sisi miring segitiga itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil potongan kecil, lalu susun segitiganya, kemudian tuliskan unsur panjangnya, misalnya y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x berlaku ds = √2 dx sehingga panjang pada [0, 1] adalah √2. Latihan: susun ds untuk y = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian melalui jumlahan Riemann; gagasannya dipakai sebagai pendekatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Buku 10 Bab 1 dan menjadi dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.1 unsur panjang busur. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dx saja tanpa unsur dy, sehingga panjangnya selalu sama dengan lebar selang.</p>

  </details>

  <details>
  <summary><h3>B. Rumus panjang busur dan penerapannya</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada rumus panjang busur dan penerapannya memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus panjang busur pada kurva kartesius, lalu menghitung panjangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L = ∫√(1 + (y′)²) dx</li>
    <li>Penurunan y terhadap x sebagai langkah pertama</li>
    <li>Contoh y = x^{3/2} pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang busur dihitung dari integral akar satu ditambah kuadrat turunan. Turunan itu harus dicari lebih dahulu, dan hasilnya sering menuntut penyederhanaan sebelum diintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari turunannya, lalu susun akarnya, kemudian integralkan, misalnya y = x^{3/2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang y = x^{3/2} pada [0, 1] adalah ∫₀¹ √(1 + (9/4)x) dx = (1/27)(13√13 − 8) ≈ 1,4397. Latihan: hitung panjang y = x² pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk yang menuntut substitusi trigonometri; teknik itu sudah dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 rumus panjang busur. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan akar pada rumus, sehingga panjangnya dihitung dari integral turunan saja.</p>

  </details>

  <details>
  <summary><h3>C. Integran yang memerlukan penyederhanaan</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada integran yang memerlukan penyederhanaan memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan integran panjang busur sebelum mengintegralkan, lalu memilih teknik yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk akar yang menjadi kuadrat sempurna</li>
    <li>Penyederhanaan sebelum integrasi</li>
    <li>Contoh kurva yang integran akarnya sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran panjang busur sering tampak rumit tetapi menyederhana menjadi bentuk kuadrat sempurna. Penyederhanaan lebih dahulu mengubahnya menjadi bentuk dasar yang mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun akarnya, lalu sederhanakan isinya, kemudian integrasikan, misalnya kurva dengan turunan linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: isi akar yang berbentuk kuadrat sempurna membuat akarnya hilang sehingga integralnya menjadi polinomial. Latihan: sederhanakan isi akar untuk y = (2/3)x^{3/2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan melalui substitusi; substitusi dipakai setelah penyederhanaan gagal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi keterampilan aljabar. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 penyederhanaan integran busur. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan akar tanpa menyederhanakan isinya, sehingga bentuknya menjadi lebih rumit.</p>

  </details>

  <details>
  <summary><h3>D. Panjang busur yang ditulis terhadap y</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada panjang busur yang ditulis terhadap y memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun panjang busur terhadap y, lalu memilih peubah yang lebih sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L = ∫√(1 + (x′)²) dy</li>
    <li>Pemilihan peubah berdasarkan kemudahan</li>
    <li>Contoh x = y² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kurvanya lebih mudah ditulis sebagai x fungsi y, integral panjangnya disusun terhadap y. Pemilihan peubah tidak mengubah panjangnya, hanya panjang pekerjaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan kurvanya terhadap y, lalu susun integralnya, kemudian hitung, misalnya x = y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang x = y² pada [0, 1] adalah sekitar 1,4789. Latihan: hitung panjang x = y³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang lebih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pilihan peubah. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.4 panjang busur terhadap y. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus terhadap x pada kurva yang turunannya menuju tak hingga, sehingga integralnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan numerik ketika integral tidak tertutup</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada pendekatan numerik ketika integral tidak tertutup memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir panjang busur melalui integrasi numerik, lalu menyatakan ketelitian taksirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran yang tidak memiliki antiturunan dasar</li>
    <li>Aturan trapesium atau Simpson sebagai alat</li>
    <li>Contoh y = x² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran panjang busur tidak memiliki antiturunan dasar. Pada keadaan itu, panjang busurnya ditaksir melalui integrasi numerik dengan ketelitian yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketersediaan antiturunannya, lalu pilih aturan numeriknya, kemudian nyatakan taksirannya, misalnya y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang y = x² pada [0, 1] sekitar 1,4789 dan ditaksir dengan aturan Simpson beberapa subselang. Latihan: taksir panjang y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat secara rinci; batas itu sudah dibahas pada Buku 10 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Buku 10 Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.1 panjang busur numerik. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan taksiran tanpa menyebut ketelitiannya, sehingga angkanya tidak dapat dinilai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva dengan ujung yang tidak mulus</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur Kartesius pada kasus batas: kurva dengan ujung yang tidak mulus memakai unsur √(1 + (dy/dx)²) dx atau padanannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kurva di titik yang tidak mulus, lalu menghitung panjang setiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sudut pada kurva</li>
    <li>Pemecahan pada titik itu</li>
    <li>Contoh kurva bernilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva yang memiliki titik sudut tidak memiliki turunan di titik itu, sehingga integralnya harus dipecah. Panjang keseluruhan adalah jumlah panjang setiap bagian yang mulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik sudutnya, lalu pecah integralnya, kemudian jumlahkan bagiannya, misalnya kurva bernilai mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang y = |x| pada [−1, 1] adalah 2√2, dihitung dari dua bagian lurus. Latihan: hitung panjang kurva yang terdiri atas dua segmen lurus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik sudut yang tak terhingga jumlahnya; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 kurva tidak mulus. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan melewati titik sudut, sehingga turunan di titik itu dianggap ada padahal tidak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Panjang Busur Kurva Parametrik dan Polar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas gagasan unsur panjang ke kurva yang bukan grafik fungsi. Parametrisasi dan koordinat polar mengubah bentuk unsur panjangnya, tetapi gagasan penjumlahannya tetap.</p>

  <details>
  <summary><h3>A. Unsur panjang pada kurva parametrik</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada unsur panjang pada kurva parametrik memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun unsur panjang kurva parametrik, lalu menjelaskan asal bentuknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dx = x′(t) dt dan dy = y′(t) dt</li>
    <li>ds = √((x′)² + (y′)²) dt</li>
    <li>Contoh lingkaran berjari-jari satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva parametrik, potongan kecil kurva ditentukan oleh perubahan kedua koordinat terhadap parameter. Unsur panjangnya adalah akar jumlah kuadrat kedua turunan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan parametrisasinya, lalu cari kedua turunannya, kemudian susun unsur panjangnya, misalnya lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran (cos t, sin t) dengan t dari 0 sampai 2π, unsur panjangnya dt sehingga panjangnya 2π. Latihan: susun unsur panjang untuk (t, t²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva parametrik yang menelusuri titik yang sama lebih dari sekali; bentuk itu dihitung dengan batas yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab A dan Buku 11 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.2 busur parametrik. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus busur kartesius tanpa mengganti diferensialnya, sehingga parameternya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung panjang kurva parametrik</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada menghitung panjang kurva parametrik memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang kurva parametrik, lalu menyederhanakan integran sebelum mengintegralkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas parameter sebagai batas integral</li>
    <li>Penyederhanaan integran yang sering muncul</li>
    <li>Contoh (t², t³) pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kurva parametrik dihitung dengan mengintegralkan unsur panjangnya pada batas parameternya. Integrannya sering menyederhana sebelum diintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun unsur panjangnya, lalu sederhanakan, kemudian integralkan pada batas parameternya, misalnya (t², t³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva (t², t³) pada [0, 1] memiliki panjang sekitar 1,4397. Latihan: hitung panjang (t, t²) pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang integran parametriknya tidak tertutup; bentuk itu ditaksir secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penerapan utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.3 busur parametrik. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §10.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas x sebagai batas integral, padahal batasnya adalah parameter t.</p>

  </details>

  <details>
  <summary><h3>C. Unsur panjang pada koordinat polar</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada unsur panjang pada koordinat polar memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun unsur panjang kurva polar, lalu menjelaskan peran kedua suku di dalamnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ds = √(r² + (dr/dθ)²) dθ</li>
    <li>Suku r sebagai akibat perubahan sudut</li>
    <li>Contoh lingkaran r = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat polar, perubahan sudut saja sudah menggerakkan titik sejauh r dθ. Unsur panjangnya karena itu memuat suku r selain suku turunan r terhadap sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan r sebagai fungsi θ, lalu cari turunannya, kemudian susun unsur panjangnya, misalnya r = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran r = 3, unsur panjangnya 3 dθ sehingga kelilingnya 6π. Latihan: susun unsur panjang untuk r = θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan koordinat secara formal; bentuk unsur panjangnya dipakai sebagai hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Buku 11 Bab 1. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 busur polar. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku r di dalam akar, sehingga panjangnya hanya mengukur perubahan jari-jarinya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung panjang kurva polar</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada menghitung panjang kurva polar memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang kurva polar pada satu putaran, lalu memeriksa kewajaran hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas θ pada satu putaran</li>
    <li>Penyederhanaan isi akar</li>
    <li>Contoh r = 1 + cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kurva polar dihitung dengan mengintegralkan unsur panjangnya pada batas sudut yang sesuai. Isi akarnya sering menyederhana melalui identitas trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas sudutnya, lalu sederhanakan isi akarnya, kemudian integralkan, misalnya r = 1 + cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang kardioida r = 1 + cos θ pada satu putaran adalah 8. Latihan: hitung panjang r = 2 + 2 cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva polar yang menutup diri lebih dari satu putaran; bentuk itu dipecah sesuai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Bab 5 Subbab B. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.4 busur polar. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 2π pada kurva yang hanya menutup pada sebagian putaran.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan ketiga bentuk unsur panjang</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada perbandingan ketiga bentuk unsur panjang memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketiga bentuk unsur panjang, lalu memilih bentuk yang sesuai dengan penyajian kurvanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kartesius, parametrik, dan polar</li>
    <li>Pemilihan berdasarkan penyajian kurva</li>
    <li>Kesetaraan hasil pada kurva yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga bentuk unsur panjang menyatakan hal yang sama dengan penyajian berbeda. Pemilihan bentuknya mengikuti cara kurva disajikan, bukan preferensi pribadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa penyajian kurvanya, lalu pilih bentuk unsur panjangnya, kemudian hitung, misalnya lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran satuan dapat dihitung dengan ketiga bentuk dan memberi panjang 2π. Latihan: hitung lingkaran berjari-jari 2 dengan dua bentuk berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan bentuk secara formal; kesetaraannya dipakai sebagai hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi patokan pemilihan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.2 perbandingan unsur panjang. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan bentuk kartesius pada kurva yang disajikan polar, sehingga batasnya sulit ditentukan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva yang berulang pada satu putaran</h3></summary>

  <p><strong>Catatan:</strong> Panjang busur non-Kartesius pada kasus batas: kurva yang berulang pada satu putaran memakai ds parametrik/polar pada batas tanpa ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas sudut yang tepat agar kurva tidak terhitung berulang, lalu menghitung panjangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran kurva polar yang berulang</li>
    <li>Penentuan batas satu lintasan penuh</li>
    <li>Contoh r = cos 2θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kurva polar menelusuri bagian yang sama lebih dari sekali dalam satu putaran penuh. Batas sudutnya harus disesuaikan agar panjangnya tidak terhitung berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa pola penelusurannya, lalu tentukan batas satu lintasan, kemudian hitung panjangnya, misalnya r = cos 2θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = cos 2θ menelusuri seluruh kelopaknya dalam satu putaran sehingga batasnya 0 sampai 2π. Latihan: tentukan batas untuk r = cos 3θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penentuan batas melalui analisis simetri; cara itu menjadi pilihan yang lebih singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.3 kurva polar berulang. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §10.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 2π pada kurva yang menutup lebih awal, sehingga panjangnya terhitung dua kali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Luas Permukaan Benda Putar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar kurva, bukan daerah, sehingga yang dijumlahkan adalah luas pita tipis. Pita itu mengikuti panjang busur, dan kelilingnya ditentukan jari-jari terhadap sumbu putar.</p>

  <details>
  <summary><h3>A. Gagasan pita tipis dan peran panjang busur</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada gagasan pita tipis dan peran panjang busur mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pembentukan pita tipis pada permukaan, lalu membedakannya dari cakram pada volume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita dengan lebar ds, bukan dx</li>
    <li>Keliling pita 2πr</li>
    <li>Contoh y = x pada [0, 1] terhadap sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan benda putar tersusun dari pita tipis yang lebarnya adalah unsur panjang busur. Keliling pita adalah 2πr, dengan r jarak ke sumbu putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jari-jari pitanya, lalu susun kelilingnya, kemudian kalikan dengan ds, misalnya y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar y = x pada [0, 1] terhadap sumbu x memberi pita dengan jari-jari x dan lebar √2 dx. Latihan: tentukan jari-jari pita untuk y = x² terhadap sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tertutup yang dibentuk dua kurva; bentuk itu dijumlahkan dari dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab A dan menjadi gagasan pokok bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.2 luas permukaan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dx sebagai lebar pita, sehingga permukaan miring terhitung lebih kecil dari seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Rumus luas permukaan dan penerapannya</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada rumus luas permukaan dan penerapannya mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus luas permukaan, lalu menghitungnya untuk kurva sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S = 2π∫y√(1 + (y′)²) dx</li>
    <li>Peran jari-jari terhadap sumbu putar</li>
    <li>Contoh y = x pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas permukaan dihitung dari integral keliling pita dikali unsur panjang busur. Jari-jarinya diukur terhadap sumbu putar, bukan terhadap titik asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun jari-jarinya, lalu kalikan dengan unsur panjang busur, kemudian integralkan, misalnya y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas permukaan y = x pada [0, 1] terhadap sumbu x adalah 2π∫₀¹ x√2 dx = π√2. Latihan: hitung luas permukaan y = 2x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis mendatar lain; bentuk itu memerlukan penyesuaian jari-jari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 luas permukaan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor 2π, sehingga hasilnya menjadi panjang busur dikali jari-jari saja.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap sumbu y</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada pemutaran terhadap sumbu y mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan rumus luas permukaan ketika pemutaran terhadap sumbu y, lalu menentukan jari-jari yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai absis kurva</li>
    <li>Peubah integrasi yang menyesuaikan penyajian kurva</li>
    <li>Contoh x = y² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemutaran terhadap sumbu y menjadikan absis sebagai jari-jari pita. Integralnya disusun terhadap peubah yang sesuai dengan penyajian kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jari-jarinya, lalu susun unsur panjangnya, kemudian integralkan, misalnya x = y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar x = y² pada [0, 1] terhadap sumbu y memberi permukaan yang dihitung terhadap y. Latihan: susun jari-jari pita untuk x = √y terhadap sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai satu fungsi peubah; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 8 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 permukaan terhadap sumbu y. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ordinat sebagai jari-jari padahal pemutarannya terhadap sumbu y.</p>

  </details>

  <details>
  <summary><h3>D. Permukaan yang dibentuk dua kurva</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada permukaan yang dibentuk dua kurva mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas permukaan yang dibentuk dua kurva berbeda, lalu menjumlahkan kedua bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua bagian permukaan yang berbeda jari-jarinya</li>
    <li>Penjumlahan tanpa pengurangan</li>
    <li>Contoh daerah antara y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila benda putar dibentuk dua kurva, permukaannya terdiri atas dua bagian dengan jari-jari berbeda. Kedua bagian dijumlahkan, bukan dikurangkan, karena keduanya permukaan luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung bagian pertama, lalu hitung bagian kedua, kemudian jumlahkan, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar daerah antara y = x dan y = x² terhadap sumbu x memberi dua permukaan yang dijumlahkan. Latihan: tentukan kedua jari-jari untuk daerah antara y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bagian permukaan yang saling menutupi; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 3 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.4 permukaan dua kurva. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan kedua bagian permukaan, sehingga hasilnya bukan luas permukaan luar.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui uji skala</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada pemeriksaan hasil melalui uji skala mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil luas permukaan melalui uji skala, lalu menjelaskan mengapa hasilnya berubah sebanding kuadrat faktor skala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan hasil bila kurva diperbesar</li>
    <li>Satuan luas dan satuan panjang</li>
    <li>Contoh y = x pada [0, 1] dan [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila seluruh ukuran diperbesar dengan faktor k, luas permukaan berubah sebanding k². Uji skala menangkap kekeliruan yang membuat hasilnya berubah secara linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil pada ukuran asli, lalu hitung pada ukuran yang diperbesar, kemudian bandingkan rasionya, misalnya y = x pada [0, 1] dan [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperbesar y = x dari [0, 1] ke [0, 2] menggandakan panjang dan jari-jari sehingga permukaannya menjadi empat kali. Latihan: periksa skala untuk y = 2x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji skala untuk bentuk yang tidak sebangun; bentuk itu tidak memenuhi syarat uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.2 uji skala permukaan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang berubah linear terhadap faktor skala, padahal luas seharusnya berubah kuadratik.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva yang menyentuh sumbu putar</h3></summary>

  <p><strong>Catatan:</strong> Luas permukaan putar pada kasus batas: kurva yang menyentuh sumbu putar mengalikan 2πr dengan unsur panjang busur ds.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kurva yang menyentuh sumbu putar, lalu menjelaskan akibatnya pada bagian permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari nol di satu titik</li>
    <li>Permukaan yang menutup di titik itu</li>
    <li>Contoh y = x³ di titik nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva yang menyentuh sumbu putar memiliki jari-jari nol di titik itu. Permukaannya menutup di titik tersebut, dan rumusnya tetap berlaku tanpa penanganan khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik sentuhnya, lalu tetap pakai rumusnya, kemudian periksa bentuk permukaannya, misalnya y = x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = x³ yang menyentuh sumbu di titik nol menghasilkan permukaan yang menutup di titik itu. Latihan: periksa titik sentuh untuk y = x⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang hanya menyinggung sumbu di sepanjang selang; bentuk itu berarti jari-jarinya nol di seluruh selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menjadi jembatan ke Bab 10. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 permukaan menyentuh sumbu. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jari-jari nol membuat rumusnya tidak berlaku, sehingga bagian permukaannya dilewati.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Luas Daerah pada Kurva Parametrik dan Polar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung luas daerah yang batasnya bukan grafik fungsi biasa. Bentuk integralnya berubah, tetapi gagasan penjumlahan potongan tetap sama.</p>

  <details>
  <summary><h3>A. Luas daerah di bawah kurva parametrik</h3></summary>

  <p><strong>Catatan:</strong> Luas daerah non-Kartesius pada luas daerah di bawah kurva parametrik memakai ½∫r² dθ atau ∫y(t)x′(t) dt sesuai arah batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integral luas untuk kurva parametrik, lalu menjelaskan perubahan diferensialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan dx menjadi x′(t) dt</li>
    <li>Tanda hasil dan arah penelusuran</li>
    <li>Contoh (t, t²) pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas di bawah kurva parametrik dihitung dengan mengganti dx oleh x′(t) dt. Arah penelusuran menentukan tanda hasilnya, sehingga batasnya harus disusun menaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan parametrisasinya, lalu ganti diferensialnya, kemudian integralkan, misalnya (t, t²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas di bawah (t, t²) pada [0, 1] adalah 1/3, sama dengan luas di bawah y = x². Latihan: hitung luas di bawah (t², t) pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang batasnya menelusuri kurva tertutup; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab A dan Buku 10 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.2 luas parametrik. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah batas tanpa menyesuaikan tanda, sehingga luasnya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Luas daerah pada koordinat polar</h3></summary>

  <p><strong>Catatan:</strong> Luas daerah non-Kartesius pada luas daerah pada koordinat polar memakai ½∫r² dθ atau ∫y(t)x′(t) dt sesuai arah batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus luas daerah polar, lalu menjelaskan asal faktor setengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = ½∫r² dθ</li>
    <li>Potongan berupa juring kecil</li>
    <li>Contoh r = 2 pada satu putaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah polar dipecah menjadi juring kecil dengan luas ½r² dθ. Faktor setengah berasal dari rumus luas segitiga juring, bukan dari kesepakatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan r sebagai fungsi θ, lalu susun integrannya, kemudian integralkan pada batas sudutnya, misalnya r = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas daerah r = 2 pada satu putaran adalah 4π. Latihan: hitung luas daerah r = 3 pada satu putaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang dibatasi dua kurva polar; bentuk itu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 8 Subbab C. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.3 luas polar. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §10.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor setengah, sehingga luasnya menjadi dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Daerah yang dibatasi dua kurva polar</h3></summary>

  <p><strong>Catatan:</strong> Luas daerah non-Kartesius pada daerah yang dibatasi dua kurva polar memakai ½∫r² dθ atau ∫y(t)x′(t) dt sesuai arah batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah antara dua kurva polar, lalu menentukan batasnya dari titik potong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua juring</li>
    <li>Batas dari titik potong kurva polar</li>
    <li>Contoh r = 1 dan r = 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas daerah antara dua kurva polar adalah selisih dua integral juring. Batasnya ditentukan oleh titik potong kedua kurva itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potongnya, lalu susun selisih integrannya, kemudian hitung, misalnya r = 1 dan r = 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di dalam r = 1 dan di luar r = 2 cos θ memerlukan batas dari titik potong keduanya. Latihan: tentukan titik potong r = 2 dan r = 2 sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang batasnya berganti kurva lebih dari sekali; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 1 Subbab B. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 luas antara kurva polar. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 2π pada daerah yang hanya menutup di sebagian putaran.</p>

  </details>

  <details>
  <summary><h3>D. Luas daerah yang ditelusuri kurva tertutup</h3></summary>

  <p><strong>Catatan:</strong> Luas daerah non-Kartesius pada luas daerah yang ditelusuri kurva tertutup memakai ½∫r² dθ atau ∫y(t)x′(t) dt sesuai arah batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah yang ditelusuri kurva tertutup parametrik, lalu memeriksa tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran berlawanan arah jarum jam</li>
    <li>Tanda hasil dan orientasi</li>
    <li>Contoh elips (2 cos t, sin t)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tertutup yang ditelusuri berlawanan arah jarum jam memberi luas bertanda positif. Arah sebaliknya memberi tanda negatif dengan besar yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah penelusurannya, lalu susun integralnya, kemudian periksa tandanya, misalnya elips.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips (2 cos t, sin t) pada satu putaran memiliki luas 2π. Latihan: hitung luas elips (3 cos t, 2 sin t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rumus luas melalui integral garis; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan tanda. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §7.4 luas kurva tertutup. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi penelusuran, sehingga luas yang dilaporkan bertanda negatif.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah yang sebagian batasnya bukan kurva polar</h3></summary>

  <p><strong>Catatan:</strong> Luas daerah non-Kartesius pada kasus batas: daerah yang sebagian batasnya bukan kurva polar memakai ½∫r² dθ atau ∫y(t)x′(t) dt sesuai arah batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani daerah yang batasnya bercampur, lalu memecahnya menjadi bagian polar dan bagian kartesius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh daerah di dalam lingkaran dan di bawah garis</li>
    <li>Pemecahan menjadi dua bagian</li>
    <li>Penjumlahan luas kedua bagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah dengan batas bercampur tidak dapat dihitung dengan satu rumus. Bagiannya dipecah menurut jenis batasnya, lalu luas setiap bagian dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah daerahnya, lalu hitung setiap bagian dengan rumusnya, kemudian jumlahkan, misalnya daerah di dalam lingkaran dan di bawah garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di dalam r = 2 dan di bawah y = 1 dipecah menjadi bagian polar dan bagian kartesius. Latihan: tentukan bagian-bagian untuk daerah di dalam r = 1 dan di atas sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan lebih dari dua bagian; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §10.4 batas bercampur. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus untuk batas bercampur, sehingga sebagian daerah tidak terhitung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Luas pada Denah dan Penampang Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membawa luas integral ke denah dan penampang nyata. Angka hasil integral diterjemahkan menjadi satuan lapangan, dan batas model diakui secara jujur.</p>

  <details>
  <summary><h3>A. Membaca denah sebagai daerah antara kurva</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada membaca denah sebagai daerah antara kurva memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah gambar denah menjadi daerah antara dua kurva, lalu menyusun integral luasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu acuan pada denah</li>
    <li>Batas nyata sebagai batas integral</li>
    <li>Contoh denah berbentuk daerah antara dua jalan lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Denah nyata diubah menjadi daerah antara dua kurva dengan menetapkan sumbu acuan dan satuan panjang. Batas nyata menjadi batas integral, dan lebar denah menjadi selisih kedua kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan sumbu acuannya, lalu tuliskan kedua batasnya sebagai fungsi, kemudian susun integralnya, misalnya denah antara dua jalan lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: denah yang lebarnya menyusut dari 40 m ke 20 m sepanjang 100 m dapat dimodelkan dengan lebar linear. Latihan: susun integral untuk denah yang lebarnya tetap 30 m sepanjang 120 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas denah dengan batas yang tidak dapat dinyatakan sebagai fungsi; bentuk itu dipecah menjadi beberapa bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi gagasan pembuka. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1 penerapan luas. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan sumbu acuan tanpa satuan, sehingga hasil integralnya tidak memiliki makna lapangan.</p>

  </details>

  <details>
  <summary><h3>B. Satuan dan konversi pada hasil luas</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada satuan dan konversi pada hasil luas memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah hasil integral menjadi satuan luas nyata, lalu memeriksa kewajarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan panjang pada sumbu sebagai penentu satuan luas</li>
    <li>Konversi hektar dan meter persegi</li>
    <li>Contoh luas 2.000 m²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil integral adalah kuadrat satuan pada sumbunya. Konversi ke satuan lapangan, misalnya hektar, memerlukan faktor yang tepat agar angkanya bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan sumbunya, lalu hitung luasnya, kemudian konversikan, misalnya luas 2.000 m².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas 2.000 m² setara 0,2 hektar. Latihan: konversikan luas 45.000 m² ke hektar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi keterampilan satuan. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 satuan luas. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hasil dengan faktor konversi yang salah, sehingga luas lapangannya keliru sepuluh kali.</p>

  </details>

  <details>
  <summary><h3>C. Penampang nyata yang menyusut</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada penampang nyata yang menyusut memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan penampang yang menyusut, lalu menghitung luasnya dengan integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar sebagai fungsi posisi</li>
    <li>Model linear dan model kuadratik</li>
    <li>Contoh lebar menyusut dari 40 m ke 20 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang yang menyusut dimodelkan dengan lebar sebagai fungsi posisi. Model linear memberi hasil yang setara lebar rata-rata dikali panjangnya, sedangkan model kuadratik memberi hasil lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih model lebarnya, lalu susun integralnya, kemudian hitung dan tafsirkan, misalnya lebar menyusut linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lebar yang menyusut linear dari 40 m ke 20 m sepanjang 100 m memberi luas 3.000 m². Latihan: hitung luas bila lebarnya menyusut dari 30 m ke 10 m sepanjang 80 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan model melalui data pengukuran; bentuk itu menjadi bahan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi penerapan model. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 denah menyusut. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar rata-rata tanpa integral, sehingga penampang yang menyusut dianggap persegi panjang.</p>

  </details>

  <details>
  <summary><h3>D. Luas daerah yang dibatasi jalan dan sungai</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada luas daerah yang dibatasi jalan dan sungai memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas lahan yang dibatasi dua batas nyata, lalu menyatakan asumsi modelnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas lurus dan batas melengkung</li>
    <li>Asumsi bahwa batas dapat dimodelkan fungsi</li>
    <li>Contoh lahan antara jalan lurus dan sungai melengkung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lahan nyata sering dibatasi satu batas lurus dan satu batas melengkung. Perhitungannya menuntut asumsi bahwa batas melengkung dapat dinyatakan sebagai fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batas lurusnya, lalu tuliskan batas melengkungnya, kemudian susun integralnya, misalnya lahan antara jalan dan sungai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lahan antara jalan y = 0 dan sungai y = 4 − x²/25 sepanjang 50 m dapat dihitung dengan integral. Latihan: susun integral untuk sungai y = 9 − x²/9 sepanjang 30 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengukuran lapangan; bentuk itu menjadi bahan pekerjaan survei.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi penerapan gabungan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.1 lahan nyata. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas melengkung sebagai garis lurus, sehingga luasnya menyimpang jauh pada lahan panjang.</p>

  </details>

  <details>
  <summary><h3>E. Batas keberlakuan model luas</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada batas keberlakuan model luas memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan batas keberlakuan model luas, lalu menjelaskan akibat melampaui batas itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model yang hanya berlaku pada rentang terukur</li>
    <li>Bahaya melampaui rentang data</li>
    <li>Contoh penyusutan lebar yang berlanjut tanpa batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model luas dibangun dari rentang pengukuran tertentu dan tidak otomatis berlaku di luar rentang itu. Melampaui batasnya dapat memberi hasil yang tidak masuk akal, misalnya lebar negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan rentang berlakunya, lalu periksa hasil di ujung rentang, kemudian nyatakan batasnya, misalnya penyusutan lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model lebar yang menyusut linear menjadi negatif setelah 200 m, sehingga tidak sah di luar 200 m. Latihan: tentukan batas berlaku model lebar 40 − 0,2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbaikan model melalui fungsi sepotong; bentuk itu dibahas pada Buku 10 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D dan menjadi peringatan pemodelan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1 batas model. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model di luar rentang pengukurannya, sehingga hasilnya tidak dapat dipertanggungjawabkan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: denah yang tidak dapat dimodelkan fungsi tunggal</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan denah pada kasus batas: denah yang tidak dapat dimodelkan fungsi tunggal memodelkan lebar terhadap posisi bersatuan konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah denah yang tidak dapat dimodelkan satu fungsi, lalu menghitung luas setiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang berbalik arah</li>
    <li>Pemecahan menjadi beberapa bagian</li>
    <li>Contoh denah berbentuk huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Denah yang batasnya berbalik arah tidak dapat dimodelkan satu fungsi. Denah semacam itu dipecah menjadi beberapa bagian yang masing-masing dapat dimodelkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah denahnya, lalu hitung setiap bagian, kemudian jumlahkan, misalnya denah berbentuk huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: denah berbentuk huruf L dipecah menjadi dua persegi panjang yang masing-masing dihitung. Latihan: pecah denah berbentuk huruf T menjadi bagian yang dapat dimodelkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan otomatis; pemecahan dilakukan berdasarkan bentuk denahnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 denah tidak tunggal. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu fungsi pada denah yang berbalik arah, sehingga sebagian luasnya hilang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Volume pada Tangki dan Galian</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai volume integral pada tangki dan galian nyata. Bentuk benda menentukan metode, dan satuan menentukan makna angka yang diperoleh.</p>

  <details>
  <summary><h3>A. Tangki silinder dan kerucut terpancung</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada tangki silinder dan kerucut terpancung mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan tangki silinder dan kerucut terpancung, lalu menghitung isinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakram untuk tangki silinder</li>
    <li>Cincin atau penampang untuk kerucut terpancung</li>
    <li>Contoh tangki jari-jari 2 m dan tinggi 5 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki silinder dihitung dengan cakram berjari-jari tetap, sedangkan kerucut terpancung memerlukan jari-jari yang berubah terhadap ketinggian. Keduanya memakai prinsip penjumlahan penampang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bentuk penampangnya, lalu nyatakan jari-jarinya, kemudian integralkan, misalnya tangki silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki silinder berjari-jari 2 m dan tinggi 5 m berisi 20π m³, yaitu sekitar 62,83 m³. Latihan: hitung isi tangki berjari-jari 1,5 m dan tinggi 4 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki dengan sekat; bentuk itu dijumlahkan dari beberapa bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan menjadi penerapan pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 volume tangki. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari tetap pada tangki yang jari-jarinya berubah, sehingga isinya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Galian dengan penampang trapesium</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada galian dengan penampang trapesium mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan galian dengan penampang trapesium, lalu menghitung volumenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas penampang trapesium sebagai fungsi posisi</li>
    <li>Dinding miring pada galian</li>
    <li>Contoh galian lebar atas 6 m, lebar dasar 4 m, dan dalam 2 m sepanjang 50 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galian dengan dinding miring memiliki penampang trapesium yang tetap sepanjang saluran. Volumenya adalah luas penampang dikali panjangnya, dan hasilnya dapat diperiksa dengan rumus prisma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas penampangnya, lalu kalikan dengan panjangnya, kemudian periksa satuannya, misalnya galian trapesium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galian dengan lebar atas 6 m, lebar dasar 4 m, dan dalam 2 m sepanjang 50 m bervolume 500 m³. Latihan: hitung volume galian serupa sepanjang 80 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galian dengan penampang yang berubah sepanjang saluran; bentuk itu memerlukan integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab A dan menjadi penerapan penampang. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 volume galian. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar atas saja sebagai lebar galian, sehingga volumenya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Tangki dengan penampang yang berubah</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada tangki dengan penampang yang berubah mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung isi tangki yang penampangnya berubah sepanjang ketinggian, lalu memilih metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai fungsi ketinggian</li>
    <li>Integral terhadap ketinggian</li>
    <li>Contoh tangki berbentuk kerucut terbalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki yang penampangnya berubah sepanjang ketinggian menuntut integral terhadap ketinggian. Jari-jarinya dinyatakan sebagai fungsi ketinggian melalui kesebangunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan jari-jarinya, lalu susun integralnya, kemudian hitung isinya, misalnya kerucut terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m berisi 18π m³. Latihan: hitung isi kerucut terbalik berjari-jari 2 m dan tinggi 5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tangki dengan bentuk gabungan; bentuk itu dijumlahkan dari beberapa bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 2 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 tangki berubah. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari puncak untuk seluruh ketinggian, sehingga isinya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Konversi satuan volume</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada konversi satuan volume mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah hasil volume ke satuan lapangan, lalu memeriksa kewajaran angkanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meter kubik dan liter</li>
    <li>Kubikasi pada pekerjaan galian</li>
    <li>Contoh 500 m³ setara 500.000 liter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil integral volume adalah pangkat tiga satuan panjangnya. Konversi ke liter atau kubikasi pekerjaan memerlukan faktor yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan panjangnya, lalu hitung volumenya, kemudian konversikan, misalnya 500 m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 500 m³ setara 500.000 liter. Latihan: konversikan 62,83 m³ ke liter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi keterampilan satuan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 satuan volume. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan faktor seratus, sehingga hasilnya meleset tiga orde besaran.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui kubikasi kasar</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada pemeriksaan hasil melalui kubikasi kasar mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil volume melalui kubikasi kasar, lalu menafsirkan selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Balok pembatas sebagai taksiran</li>
    <li>Selisih sebagai akibat bentuk</li>
    <li>Contoh kerucut dan tabung dengan ukuran sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume hasil integral dapat diperiksa dengan kubikasi kasar dari balok atau tabung pembatas. Selisih yang besar menandakan kekeliruan pada model atau batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kubikasi kasarnya, lalu bandingkan dengan hasil, kemudian telusuri selisihnya, misalnya kerucut dan tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berjari-jari 3 m dan tinggi 6 m bervolume 18π m³, yaitu sepertiga tabung pembatas 54π m³. Latihan: periksa hasil tangki berjari-jari 2 m dan tinggi 5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kubikasi melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 kubikasi kasar. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume kerucut yang melebihi tabung pembatasnya tanpa memeriksa ulang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: tangki yang tidak penuh</h3></summary>

  <p><strong>Catatan:</strong> Pemodelan tangki dan galian pada kasus batas: tangki yang tidak penuh mengintegralkan luas penampang terhadap kedalaman/panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung isi tangki yang terisi sebagian, lalu menyesuaikan batas integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas integral dari dasar sampai tinggi isi</li>
    <li>Perbandingan dengan isi penuh</li>
    <li>Contoh kerucut terbalik terisi setengah tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki yang terisi sebagian dihitung dengan batas integral dari dasar sampai tinggi isi. Isinya tidak sebanding dengan perbandingan tinggi, karena penampangnya berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan tinggi isinya, lalu susun batas integralnya, kemudian hitung, misalnya kerucut terbalik terisi setengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m yang terisi sampai 3 m berisi 2,25π m³, yaitu sekitar 7,07 m³. Latihan: hitung isi kerucut serupa yang terisi sampai 2 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian melalui perbandingan volume; cara itu sah tetapi memerlukan kesebangunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 tangki sebagian. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap isi sebanding dengan tinggi isi, sehingga hasilnya terlalu besar pada tangki yang menyempit ke atas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Verifikasi Hasil: Uji Dimensi dan Uji Skala</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji hasil, bukan menghitung ulang. Dua alat dipakai: uji dimensi memeriksa satuan, dan uji skala memeriksa perilaku hasil ketika ukuran benda diubah.</p>

  <details>
  <summary><h3>A. Uji dimensi pada luas dan volume</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada uji dimensi pada luas dan volume menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan hasil luas dan volume, lalu menemukan kekeliruan yang tertangkap olehnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan integran dikali satuan diferensial</li>
    <li>Luas bersatuan kuadrat, volume bersatuan kubik</li>
    <li>Contoh hasil yang bersatuan salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi memeriksa apakah satuan hasil sesuai dengan besaran yang dicari. Hasil luas harus bersatuan kuadrat, dan hasil volume harus bersatuan kubik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan integrannya, lalu periksa satuan diferensialnya, kemudian cocokkan hasilnya, misalnya luas dan volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral panjang busur yang hasilnya bersatuan kuadrat menandakan ada jari-jari yang ikut terintegrasi. Latihan: periksa satuan hasil luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis dimensi secara formal; uji ini dipakai sebagai pemeriksaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi alat pertama bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1–6.2 uji dimensi. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil tanpa memeriksa satuannya, sehingga kekeliruan dimensi lolos.</p>

  </details>

  <details>
  <summary><h3>B. Uji skala pada luas</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada uji skala pada luas menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji skala pada luas, lalu menjelaskan mengapa hasilnya berubah kuadratik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbesaran dengan faktor k</li>
    <li>Luas berubah sebanding k²</li>
    <li>Contoh daerah yang diperbesar dua kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila seluruh ukuran diperbesar dengan faktor k, luas berubah sebanding k². Uji ini menangkap kekeliruan yang membuat luas berubah linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas aslinya, lalu hitung luas setelah diperbesar, kemudian bandingkan rasionya, misalnya daerah yang diperbesar dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas daerah yang diperbesar dua kali menjadi empat kali, bukan dua kali. Latihan: hitung rasio luas bila faktornya tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbesaran yang tidak seragam; bentuk itu tidak memenuhi syarat uji skala.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi alat kedua. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 uji skala luas. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan luas berubah linear, sehingga hasil yang sebenarnya benar dituduh salah.</p>

  </details>

  <details>
  <summary><h3>C. Uji skala pada volume dan panjang busur</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada uji skala pada volume dan panjang busur menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji skala pada volume dan panjang busur, lalu membedakan pangkat perubahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume berubah sebanding k³</li>
    <li>Panjang busur berubah sebanding k</li>
    <li>Contoh tabung yang diperbesar dua kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume berubah sebanding k³ karena tiga arah ikut diperbesar, sedangkan panjang busur hanya sebanding k karena satu arah. Perbedaan pangkat itu menjadi pemeriksaan yang kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan besaran yang dicari, lalu tentukan pangkat perubahannya, kemudian bandingkan hasilnya, misalnya volume tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung yang diperbesar dua kali memiliki volume delapan kali, bukan dua kali. Latihan: tentukan rasio panjang busur bila kurva diperbesar tiga kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbesaran sebagian arah; bentuk itu mengubah pangkat perubahannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi perluasan uji. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 uji skala volume. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat perubahan yang sama untuk luas dan volume, sehingga pemeriksaan menjadi tidak peka.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil yang gagal uji</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada membaca hasil yang gagal uji menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tanda kegagalan uji, lalu menelusuri sumber kekeliruannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan uji sebagai petunjuk, bukan bukti</li>
    <li>Penelusuran jari-jari, batas, atau penguadratan</li>
    <li>Contoh hasil yang gagal uji dimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan uji menunjukkan adanya kekeliruan, tetapi kelulusan uji tidak membuktikan hasilnya benar. Penelusuran diarahkan pada unsur jari-jari, batas, dan penguadratan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan ujinya, lalu telusuri unsur yang paling mungkin keliru, kemudian perbaiki dan uji lagi, misalnya hasil yang gagal uji dimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil luas yang bersatuan kubik biasanya berasal dari jari-jari yang ikut diintegrasikan. Latihan: telusuri hasil volume yang gagal uji skala.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penelusuran sistematis melalui tabel; urutan unsur di atas sudah cukup praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi langkah penelusuran. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.1 membaca kegagalan uji. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kelulusan satu uji sebagai bukti kebenaran, sehingga kekeliruan lain terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan melalui pendekatan sederhana</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada pemeriksaan melalui pendekatan sederhana menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pendekatan sederhana sebagai pemeriksaan, lalu membandingkan hasilnya dengan hasil integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian kurva melengkung oleh garis</li>
    <li>Selisih hasil sebagai ukuran kewajaran</li>
    <li>Contoh daerah lengkung dan pendekatan trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti kurva melengkung oleh garis memberi nilai pendekatan yang mudah dihitung. Selisih yang wajar antara kedua hasil menandakan perhitungan integralnya berjalan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung pendekatannya, lalu hitung integralnya, kemudian bandingkan selisihnya, misalnya daerah lengkung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di bawah parabola dibandingkan dengan trapesium yang menghubungkan ujung-ujungnya. Latihan: bandingkan pendekatan dan hasil untuk daerah di bawah y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas besar selisih yang dianggap wajar; penilaiannya bergantung pada kelengkungan kurvanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menjadi pemeriksaan tambahan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1–6.2 pendekatan sederhana. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima selisih yang sangat besar tanpa memeriksa batas atau metode yang dipakai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: uji yang tidak dapat dipakai</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi dimensi dan skala pada kasus batas: uji yang tidak dapat dipakai menguji pangkat satuan hasil akhir (L, L², L³).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika uji dimensi dan uji skala tidak dapat dipakai, lalu memilih pemeriksaan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model dengan satuan campuran</li>
    <li>Benda yang tidak sebangun</li>
    <li>Pilihan: pemeriksaan numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi dan uji skala memerlukan satuan yang seragam dan bentuk yang sebangun. Bila syarat itu tidak dipenuhi, pemeriksaan numerik menjadi pilihan yang lebih sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syarat ujinya, lalu pilih pemeriksaan lain bila gagal, kemudian jalankan pemeriksaannya, misalnya model dengan satuan campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model dengan panjang dalam meter dan lebar dalam sentimeter tidak dapat diuji skalanya tanpa konversi. Latihan: tentukan pemeriksaan untuk benda yang tidak sebangun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan numerik secara rinci; cara itu sudah dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menjadi jembatan ke Bab 14. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 batas uji. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji skala pada benda yang tidak sebangun, sehingga kesimpulannya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendahuluan Integrasi Numerik untuk Luas dan Volume</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai integrasi numerik ketika antiturunannya tidak tersedia atau tidak praktis. Aturan titik tengah, trapesium, dan Simpson dipakai sebagai alat hitung, dan ketelitiannya dinyatakan.</p>

  <details>
  <summary><h3>A. Kapan integrasi numerik diperlukan</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada kapan integrasi numerik diperlukan menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan integrasi numerik diperlukan, lalu memilih alasannya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran tanpa antiturunan dasar</li>
    <li>Integran yang antiturunannya terlalu rumit</li>
    <li>Contoh panjang busur y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi numerik diperlukan ketika antiturunannya tidak tersedia atau terlalu rumit untuk dipakai. Keputusan itu diambil setelah pemeriksaan ketersediaan antiturunan, bukan sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa antiturunannya, lalu putuskan perlunya numerik, kemudian pilih aturannya, misalnya panjang busur y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang busur y = x² pada [0, 1] memerlukan numerik karena integran akarnya tidak sederhana. Latihan: putuskan untuk luas permukaan y = x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrasi numerik adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab E dan menjadi dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.1 integrasi numerik. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai numerik pada integran yang antiturunannya sederhana, sehingga ketelitiannya tidak perlu dikorbankan.</p>

  </details>

  <details>
  <summary><h3>B. Aturan titik tengah dan trapesium pada luas</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada aturan titik tengah dan trapesium pada luas menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan titik tengah dan trapesium pada luas daerah, lalu membandingkan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi selang menjadi n bagian</li>
    <li>Selisih kedua aturan pada fungsi melengkung</li>
    <li>Contoh luas di bawah y = x² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan titik tengah dan trapesium mendekati luas dengan potongan sederhana. Pada fungsi melengkung, titik tengah dan trapesium memberi hasil dari sisi yang berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi selangnya, lalu hitung setiap aturan, kemudian bandingkan hasilnya, misalnya y = x² pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 4, aturan titik tengah memberi 0,328125 dan trapesium memberi 0,34375, sedangkan nilai sebenarnya 1/3. Latihan: hitung kedua aturan untuk y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat kedua aturan; batas itu sudah dibahas pada Buku 10 Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Buku 10 Bab 15. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 aturan numerik luas. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua aturan selalu memberi hasil yang sama, sehingga selisihnya tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Simpson pada volume</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada aturan Simpson pada volume menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan Simpson pada volume, lalu menjelaskan mengapa ketelitiannya lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpson memakai potongan parabola</li>
    <li>Tepat untuk polinomial berderajat tiga</li>
    <li>Contoh volume benda putar y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson mendekati integran dengan potongan parabola sehingga jauh lebih teliti daripada trapesium. Aturan itu tepat untuk polinomial berderajat tiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi selangnya menjadi jumlah genap, lalu hitung dengan Simpson, kemudian bandingkan hasilnya, misalnya volume y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume benda putar y = x² pada [0, 1] terhadap sumbu x bernilai π/5 ≈ 0,6283, dan aturan Simpson dengan n = 4 memberi ≈ 0,6300. Latihan: hitung volume y = x³ pada [0, 2] dengan Simpson n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat Simpson; batas itu sudah dibahas pada Buku 10 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Buku 10 Bab 16. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.6 aturan Simpson. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah subselang ganjil pada Simpson, sehingga aturannya tidak dapat diterapkan.</p>

  </details>

  <details>
  <summary><h3>D. Ketelitian taksiran dan penyajiannya</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada ketelitian taksiran dan penyajiannya menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan ketelitian taksiran numerik, lalu menyajikan hasilnya dengan angka yang wajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka yang wajar sesuai ketelitian</li>
    <li>Perbandingan dua nilai n</li>
    <li>Contoh hasil 1,48 pada panjang busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran numerik harus disajikan dengan jumlah angka yang sesuai ketelitiannya. Menuliskan banyak angka di luar ketelitian memberi kesan presisi yang tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan ketelitiannya, lalu bulatkan hasilnya, kemudian periksa dengan n yang lebih besar, misalnya panjang busur 1,48.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang busur y = x² pada [0, 1] sekitar 1,4789 sehingga 1,48 sudah memadai untuk banyak keperluan. Latihan: sajikan taksiran volume y = x³ pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan secara rinci; aturan itu menjadi bahan pelajaran umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi keterampilan penyajian. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.6 penyajian taksiran. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan delapan angka di belakang koma dari taksiran yang hanya teliti sampai dua angka.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil numerik melalui dua nilai n</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada pemeriksaan hasil numerik melalui dua nilai n menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kestabilan taksiran numerik melalui dua nilai n, lalu menyimpulkan kewajarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan n kecil dan n besar</li>
    <li>Kestabilan sebagai tanda kewajaran</li>
    <li>Contoh panjang busur dengan n = 4 dan n = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran numerik yang stabil antara dua nilai n menandakan hasilnya mendekati nilai sebenarnya. Perubahan besar menandakan n masih terlalu kecil atau integrannya berperilaku buruk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan n kecil, lalu hitung dengan n lebih besar, kemudian bandingkan hasilnya, misalnya panjang busur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang busur y = x² dengan n = 4 dan n = 8 hanya berbeda pada angka ketiga sehingga taksirannya stabil. Latihan: periksa kestabilan taksiran untuk y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §8.1 kestabilan taksiran. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu nilai n saja, sehingga kestabilan taksirannya tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: integran yang berperilaku buruk</h3></summary>

  <p><strong>Catatan:</strong> Integrasi numerik pada kasus batas: integran yang berperilaku buruk menghampiri integral tak elementer lewat aturan numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang berperilaku buruk, lalu memilih penanganan yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran yang berubah cepat di sebagian selang</li>
    <li>Integran yang turunannya besar</li>
    <li>Contoh akar yang hampir tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran yang berubah cepat menuntut pembagian selang yang lebih rapat. Tanpa itu, aturan numerik memberi taksiran yang jauh dari nilai sebenarnya walaupun n tampak besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa perilaku integrannya, lalu rapatkan pembagian di bagian itu, kemudian periksa kestabilannya, misalnya akar yang hampir tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran akar yang hampir tegak di ujung selang memerlukan pembagian lebih rapat di dekat ujung itu. Latihan: tentukan bagian yang perlu dirapatkan untuk panjang busur y = √x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 integran berperilaku buruk. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagian seragam pada integran yang berubah cepat, sehingga taksirannya menyimpang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menandai tepi buku. Sebagian persoalan geometri tampak cocok dengan integral satu peubah, tetapi sesungguhnya menuntut alat lain, dan pengakuan itu mencegah pemaksaan model.</p>

  <details>
  <summary><h3>A. Persoalan yang menuntut integral lipat</h3></summary>

  <p><strong>Catatan:</strong> Batas cakupan pada persoalan yang menuntut integral lipat menandai masalah di luar integral satu peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persoalan yang menuntut integral lipat, lalu menyebutkan buku yang membahasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume benda dengan penampang yang berubah dua arah</li>
    <li>Luas permukaan yang tidak dibentuk putaran</li>
    <li>Contoh volume balok yang dipotong miring dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persoalan yang berubah pada dua arah tidak dapat diselesaikan integral satu peubah. Alatnya adalah integral lipat yang menjadi bahan Buku 19.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jumlah arah perubahannya, lalu pilih alat yang sesuai, kemudian arahkan pembaca, misalnya volume dengan dua arah perubahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume daerah yang batasnya berubah pada dua arah menuntut integral lipat, bukan integral tunggal. Latihan: tentukan jumlah arah perubahan pada luas permukaan bola.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral lipat; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab A dan menjadi batas pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §15.1 batas integral tunggal. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan integral satu peubah pada persoalan dua arah, sehingga sebagian perubahan diabaikan.</p>

  </details>

  <details>
  <summary><h3>B. Persoalan yang menuntut geometri ruang</h3></summary>

  <p><strong>Catatan:</strong> Batas cakupan pada persoalan yang menuntut geometri ruang menandai masalah di luar integral satu peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah persoalan yang menuntut geometri ruang, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran bangun ruang yang tidak dibentuk putaran</li>
    <li>Luas permukaan bangun sembarang</li>
    <li>Contoh luas permukaan limas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian persoalan geometri ruang tidak berasal dari putaran dan tidak memerlukan integral. Penyelesaiannya menjadi bahan Buku 15, dan integral hanya dipakai bila bentuknya memang dibentuk kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa asal bentuknya, lalu pilih alatnya, kemudian arahkan pembaca, misalnya luas permukaan limas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas permukaan limas dihitung dengan geometri ruang, bukan dengan integral permukaan putar. Latihan: tentukan alat untuk volume prisma miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas geometri ruang secara rinci; bentuk itu menjadi bahan Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi batas kedua. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 batas geometri ruang. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus permukaan putar pada bangun yang tidak dibentuk putaran.</p>

  </details>

  <details>
  <summary><h3>C. Persoalan fisis yang menuntut besaran lain</h3></summary>

  <p><strong>Catatan:</strong> Batas cakupan pada persoalan fisis yang menuntut besaran lain menandai masalah di luar integral satu peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan persoalan fisis yang menuntut kerja, massa, atau rata-rata, lalu mengarahkannya ke Buku 14.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja, massa, dan pusat massa</li>
    <li>Nilai rata-rata sebagai besaran tersendiri</li>
    <li>Contoh kerja memompa air</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persoalan fisis yang menuntut kerja, massa, atau nilai rata-rata bukan cakupan buku ini. Pembahasannya ada pada Buku 14, walaupun alat integralnya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besarannya, lalu arahkan ke buku yang sesuai, kemudian lanjutkan dengan alat yang sama, misalnya kerja memompa air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja memompa air dari tangki dibahas pada Buku 14, bukan di sini. Latihan: tentukan besaran pada soal massa kawat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja dan massa; keduanya menjadi bahan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi batas ketiga. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 batas besaran fisis. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persoalan kerja dengan rumus volume, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Persoalan yang menuntut deret dan aproksimasi</h3></summary>

  <p><strong>Catatan:</strong> Batas cakupan pada persoalan yang menuntut deret dan aproksimasi menandai masalah di luar integral satu peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persoalan yang menuntut deret, lalu mengarahkannya ke buku yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi yang dinyatakan melalui deret</li>
    <li>Aproksimasi fungsi dengan polinomial</li>
    <li>Contoh integran yang hanya diketahui melalui deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran hanya diketahui melalui deret, sehingga integrasinya menuntut alat dari Buku 32. Pengenalan dini mencegah pemaksaan teknik integrasi yang tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa penyajian integrannya, lalu pilih alatnya, kemudian arahkan pembaca, misalnya integran berbentuk deret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran yang hanya tersedia sebagai deret pangkat diselesaikan dengan integrasi suku demi suku. Latihan: tentukan alat untuk integran yang dinyatakan sebagai polinomial Taylor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi batas keempat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.1 batas deret. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teknik integrasi dasar pada integran yang hanya diketahui melalui deret, sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: persoalan yang tampak satu peubah tetapi bukan</h3></summary>

  <p><strong>Catatan:</strong> Batas cakupan pada kasus batas: persoalan yang tampak satu peubah tetapi bukan menandai masalah di luar integral satu peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persoalan yang tampak satu peubah tetapi sebenarnya bukan, lalu menjelaskan sumber kekeliruannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda yang bentuknya berubah pada dua arah</li>
    <li>Daerah yang batasnya bergantung pada dua peubah</li>
    <li>Contoh permukaan yang tidak simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian persoalan tampak satu peubah karena penyajiannya sederhana, padahal perubahannya terjadi pada dua arah. Pengenalan itu menuntut pemeriksaan batas dan bentuknya lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batasnya, lalu periksa arah perubahannya, kemudian pilih alatnya, misalnya permukaan tidak simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan yang tidak simetris terhadap sumbu putar tidak dapat dihitung dengan rumus permukaan putar. Latihan: periksa simetri pada daerah yang batasnya dua kurva miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji simetri secara formal; pemeriksaan dilakukan dengan membandingkan kedua sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menjadi peringatan bagi Bab 16. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 batas simetri. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap persoalan geometri cocok dengan integral satu peubah karena bentuk rumusnya mirip.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Batas Integral dan Arah Rotasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada aplikasi geometri. Setiap kekeliruan dikaitkan dengan pemeriksaan yang dapat menangkapnya.</p>

  <details>
  <summary><h3>A. Batas yang dipakai tanpa titik potong</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada batas yang dipakai tanpa titik potong memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi batas yang dipakai tanpa memeriksa titik potong, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dari soal dan batas dari titik potong</li>
    <li>Contoh daerah antara y = x dan y = x²</li>
    <li>Pemeriksaan melalui gambar daerah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral untuk luas daerah harus berasal dari titik potong bila batasnya tidak diberikan. Memakai batas sebarang membuat luasnya tidak sesuai daerah yang dimaksud.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potongnya, lalu bandingkan dengan batas pada soal, kemudian pakai batas yang benar, misalnya y = x dan y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai batas [0, 2] pada daerah antara y = x dan y = x² menghitung daerah yang salah. Latihan: tentukan batas untuk y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang diberikan sebagian; bentuk itu dilengkapi dengan titik potong.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi kekeliruan pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1 kesalahan batas. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas dari soal tanpa memeriksa apakah kedua kurva berpotongan di dalamnya.</p>

  </details>

  <details>
  <summary><h3>B. Jari-jari yang diukur dari sumbu yang salah</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada jari-jari yang diukur dari sumbu yang salah memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi jari-jari yang diukur dari sumbu yang salah, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari diukur dari garis putar</li>
    <li>Contoh pemutaran terhadap y = −1</li>
    <li>Pemeriksaan melalui nilai jari-jari di ujung selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari selalu diukur dari garis putar, bukan dari sumbu koordinat. Kekeliruan pada titik ini membuat volumenya salah secara sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan garis putarnya, lalu ukur jarak kurva ke garis itu, kemudian periksa nilainya di ujung selang, misalnya pemutaran terhadap y = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pemutaran terhadap y = −1, jari-jari kurva y = √x adalah √x + 1, bukan √x. Latihan: tentukan jari-jari untuk pemutaran terhadap x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis miring; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab D dan menjadi kekeliruan kedua. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 kesalahan jari-jari. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jari-jari dari sumbu koordinat walaupun garis putarnya bukan sumbu itu.</p>

  </details>

  <details>
  <summary><h3>C. Penguadratan yang salah tempat</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada penguadratan yang salah tempat memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa letak penguadratan pada rumus cakram dan selimut, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguadratan pada cakram dan cincin</li>
    <li>Tidak ada penguadratan pada selimut</li>
    <li>Contoh hasil yang berbeda jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus cakram dan cincin memuat kuadrat jari-jari, sedangkan rumus selimut tidak. Menempatkan penguadratan pada rumus yang salah mengubah hasil secara besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan metodenya, lalu periksa letak penguadratannya, kemudian hitung, misalnya cakram dan selimut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai π∫y² dx pada metode selimut memberi hasil yang jauh berbeda dari π∫2xy dx. Latihan: periksa letak penguadratan pada rumus cincin.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus; bentuk rumusnya dipakai sebagai hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan Bab 4 Subbab B. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 kesalahan penguadratan. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguadratkan jari-jari pada rumus selimut karena terbawa kebiasaan rumus cakram.</p>

  </details>

  <details>
  <summary><h3>D. Memakai dx sebagai lebar pita permukaan</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada memakai dx sebagai lebar pita permukaan memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pemakaian dx pada luas permukaan, lalu menggantinya dengan unsur panjang busur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pita adalah ds</li>
    <li>Akibat pada permukaan yang miring</li>
    <li>Contoh y = x pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pita permukaan adalah unsur panjang busur, bukan dx. Memakai dx membuat permukaan miring terhitung lebih kecil daripada seharusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun unsur panjangnya, lalu periksa apakah dx masih dipakai, kemudian ganti dengan ds, misalnya y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai dx pada permukaan y = x memberi π alih-alih π√2. Latihan: periksa hasil permukaan y = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pita yang lebarnya sama dengan dx; keadaan itu hanya terjadi pada kurva mendatar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan menjadi kekeliruan keempat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.4 kesalahan lebar pita. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dx pada luas permukaan, sehingga hasilnya hilang faktor akar dari turunannya.</p>

  </details>

  <details>
  <summary><h3>E. Arah rotasi yang tidak memengaruhi hasil</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada arah rotasi yang tidak memengaruhi hasil memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa arah rotasi tidak memengaruhi volume, lalu membedakannya dari kesalahan yang benar-benar berpengaruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah putar tidak mengubah volume</li>
    <li>Yang berpengaruh: letak sumbu dan daerah</li>
    <li>Contoh dua arah pada daerah yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah perputaran tidak mengubah volume maupun luas permukaan, karena benda yang terbentuk sama. Yang berpengaruh adalah letak sumbu putar dan bentuk daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak sumbu, lalu periksa daerahnya, kemudian hitung tanpa mempersoalkan arah putar, misalnya daerah yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar daerah ke kiri atau ke kanan menghasilkan benda yang sama sehingga volumenya sama. Latihan: tentukan unsur yang berpengaruh pada hasil luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi permukaan berarah; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Bab 10 Subbab D. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 arah putar. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arah putar mengubah volume, sehingga pekerjaan diulang tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>F. Satuan yang tidak konsisten pada model nyata</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada satuan yang tidak konsisten pada model nyata memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konsistensi satuan pada model nyata, lalu menemukan sumber ketidaksesuaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan panjang dan satuan turunan luas</li>
    <li>Contoh denah dengan satuan campuran</li>
    <li>Pemeriksaan sebelum pelaporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model nyata sering mencampur satuan, misalnya panjang dalam meter dan lebar dalam sentimeter. Hasil integralnya hanya bermakna bila satuannya diseragamkan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan setiap sumbu, lalu seragamkan, kemudian hitung dan laporkan, misalnya denah dengan satuan campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lebar 200 cm harus diubah menjadi 2 m sebelum diintegralkan bersama panjang dalam meter. Latihan: seragamkan satuan pada denah 50 m kali 3.000 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan secara rinci; konversi mengikuti faktor baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 Subbab B dan Bab 12 Subbab D. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 satuan model nyata. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sumbu dengan satuan berbeda, sehingga hasilnya keliru sebesar faktor konversi.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Catatan:</strong> Pencegahan kekeliruan pada kasus batas: kekeliruan yang saling menutupi memeriksa titik potong, jari-jari sumbu, dan kuadrat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua kekeliruan yang saling menutupi, lalu memeriksa keduanya secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh jari-jari salah dengan batas salah</li>
    <li>Pemeriksaan terpisah setiap unsur</li>
    <li>Bahaya hasil yang tampak wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kekeliruan dapat saling menutupi sehingga hasilnya tampak wajar. Pemeriksaan terpisah pada setiap unsur, yaitu batas, jari-jari, dan metode, menemukan kekeliruan semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batasnya, lalu periksa jari-jarinya, kemudian periksa metodenya, misalnya hasil yang tampak wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jari-jari yang terlalu kecil dengan batas yang terlalu lebar dapat menghasilkan volume yang tampak masuk akal. Latihan: periksa ketiga unsur pada hasil luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menjadi jembatan ke Bab 17. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 kekeliruan menutupi. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil karena angkanya tampak wajar, tanpa memeriksa unsur-unsurnya secara terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Memilih Cakram, Cincin, Selimut, atau Penampang</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan pemilihan metode pada bentuk-bentuk yang mirip. Yang dilatih bukan perhitungan panjang, melainkan ketepatan memilih alat sebelum menghitung.</p>

  <details>
  <summary><h3>A. Empat bentuk yang mirip dan metodenya</h3></summary>

  <p><strong>Catatan:</strong> Latihan pemilihan metode pada empat bentuk yang mirip dan metodenya memetakan daerah dan sumbu putar ke satu integral efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode untuk empat daerah yang mirip, lalu menuliskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah yang menyentuh sumbu dan yang berlubang</li>
    <li>Potongan tegak lurus dan potongan sejajar</li>
    <li>Contoh empat daerah pada sumbu yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat daerah yang mirip dapat menuntut metode berbeda karena letaknya terhadap sumbu dan arah potongannya. Alasannya ditulis bersama pilihan metodenya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak daerahnya, lalu periksa arah potongannya, kemudian pilih metodenya, misalnya empat daerah pada sumbu yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah yang menyentuh sumbu memakai cakram, sedangkan daerah berlubang memakai cincin. Latihan: pilih metode untuk daerah antara y = x² dan y = 2 − x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat kunci jawaban terpisah; alasan pemilihan menjadi bagian penilaiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab B dan menjadi latihan pembuka. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 latihan metode. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode dari bentuk rumusnya, bukan dari letak daerah dan arah potongannya.</p>

  </details>

  <details>
  <summary><h3>B. Daerah yang memerlukan penampang melintang</h3></summary>

  <p><strong>Catatan:</strong> Latihan pemilihan metode pada daerah yang memerlukan penampang melintang memetakan daerah dan sumbu putar ke satu integral efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal yang menuntut penampang melintang, lalu menyusun luas penampangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk penampang disebutkan pada soal</li>
    <li>Alas bebas dan bukan hasil putaran</li>
    <li>Contoh alas lingkaran dengan penampang persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan bentuk penampang yang disebutkan menuntut metode penampang melintang, bukan metode benda putar. Penentuan luas penampangnya menjadi inti pekerjaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca bentuk penampangnya, lalu susun luasnya, kemudian integralkan pada alas, misalnya alas lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas lingkaran dengan penampang persegi menuntut luas sisi kuadrat, bukan luas lingkaran. Latihan: susun luas penampang untuk alas persegi dengan penampang segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang yang berubah bentuk sepanjang alas; bentuk itu jarang dan di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab A dan menjadi latihan pembeda. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 latihan penampang. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode benda putar pada soal penampang, sehingga unsur jari-jarinya tidak relevan.</p>

  </details>

  <details>
  <summary><h3>C. Latihan dengan satu daerah dan dua sumbu</h3></summary>

  <p><strong>Catatan:</strong> Latihan pemilihan metode pada latihan dengan satu daerah dan dua sumbu memetakan daerah dan sumbu putar ke satu integral efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume satu daerah terhadap dua sumbu berbeda, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu putar berbeda memberi benda berbeda</li>
    <li>Metode yang sesuai untuk setiap sumbu</li>
    <li>Contoh daerah antara y = x² dan y = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu daerah yang diputar terhadap sumbu berbeda menghasilkan benda yang berbeda. Perbandingan itu memperlihatkan bahwa sumbu putar adalah bagian dari soal, bukan pilihan bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan sumbunya, lalu pilih metodenya, kemudian hitung dan bandingkan, misalnya daerah antara y = x² dan y = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x² dan y = 1 yang diputar terhadap sumbu x memberi cincin, dan terhadap sumbu y memberi selimut. Latihan: hitung volume daerah yang sama terhadap y = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil numerik kedua volume; yang ditekankan adalah pemilihan metode.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 6 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.2 satu daerah dua sumbu. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua sumbu memberi volume yang sama, sehingga salah satu hasilnya tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membaca soal cerita</h3></summary>

  <p><strong>Catatan:</strong> Latihan pemilihan metode pada latihan membaca soal cerita memetakan daerah dan sumbu putar ke satu integral efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan soal cerita menjadi model integral, lalu memilih metodenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci pada soal cerita</li>
    <li>Penetapan sumbu dan batas dari cerita</li>
    <li>Contoh tangki dan galian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita menuntut penerjemahan kata kunci menjadi model: benda apa yang dibentuk, sumbu mana yang menjadi acuan, dan batas mana yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari kata kunci bentuknya, lalu tetapkan sumbu dan batasnya, kemudian susun integralnya, misalnya soal tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal tentang tangki kerucut terbalik menetapkan sumbu tegak sebagai acuan dan jari-jari sebagai fungsi ketinggian. Latihan: terjemahkan soal galian trapesium menjadi model.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal cerita yang datanya tidak lengkap; bentuk itu memerlukan asumsi yang dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Bab 12 Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 latihan soal cerita. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan sumbu tanpa dasar pada cerita, sehingga modelnya tidak sesuai benda yang dimaksud.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang menyebut metode tertentu</h3></summary>

  <p><strong>Catatan:</strong> Latihan pemilihan metode pada kasus batas: soal yang menyebut metode tertentu memetakan daerah dan sumbu putar ke satu integral efisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani soal yang menyebut metode tertentu, lalu memeriksa apakah metodenya memang berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permintaan metode pada soal</li>
    <li>Pemeriksaan keberlakuan metode itu</li>
    <li>Contoh permintaan selimut pada daerah berlubang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal kadang menyebut metode tertentu. Metode itu tetap harus diperiksa keberlakuannya, karena permintaan pada soal tidak menjamin modelnya sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca permintaan metodenya, lalu periksa keberlakuannya, kemudian kerjakan atau jelaskan mengapa tidak berlaku, misalnya permintaan selimut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permintaan selimut pada daerah yang melintasi garis putar tidak dapat dipenuhi dengan satu integral. Latihan: periksa permintaan cakram pada daerah berlubang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian soal yang keliru; yang dilatih adalah kejujuran memeriksa keberlakuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menjadi jembatan ke Bab 18. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 metode yang diminta. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan metode yang diminta tanpa memeriksa apakah metode itu berlaku pada daerahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Terpadu dalam Satu Masalah Perancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan luas, volume, panjang busur, dan luas permukaan dalam satu masalah perancangan. Setiap besaran dihitung dengan alatnya sendiri, lalu hasilnya ditafsirkan bersama.</p>

  <details>
  <summary><h3>A. Menetapkan besaran yang diperlukan</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada menetapkan besaran yang diperlukan memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan besaran yang diperlukan pada masalah perancangan, lalu memilih alat untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar besaran: luas, volume, panjang, permukaan</li>
    <li>Pemetaan besaran ke alat integral</li>
    <li>Contoh wadah berbentuk kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah perancangan menuntut daftar besaran lebih dahulu, baru pemilihan alat. Tanpa daftar itu, pekerjaan cenderung menghitung besaran yang tidak diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar besarannya, lalu petakan ke alatnya, kemudian hitung satu per satu, misalnya wadah kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wadah kerucut memerlukan volume untuk isi, luas permukaan untuk bahan, dan panjang busur untuk garis jahitan. Latihan: daftar besaran untuk tangki silinder dengan tutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas optimasi biaya; bentuk itu menjadi bahan buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab A dan menjadi langkah pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 besaran perancangan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung volume padahal yang diperlukan luas permukaan untuk bahan, sehingga pekerjaan tidak berguna.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung volume isi wadah</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada menghitung volume isi wadah memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume isi wadah pada masalah perancangan, lalu memeriksa hasilnya dengan uji skala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode cakram atau cincin sesuai bentuk</li>
    <li>Uji skala sebagai pemeriksaan</li>
    <li>Contoh wadah berbentuk dua kerucut terpancung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume isi wadah dihitung dengan metode yang sesuai bentuknya. Uji skala dipakai untuk memeriksa apakah hasilnya berubah secara kubik ketika ukurannya diperbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih metodenya, lalu hitung volumenya, kemudian periksa skalanya, misalnya wadah dua kerucut terpancung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wadah yang diperbesar dua kali memiliki isi delapan kali, sesuai uji skala kubik. Latihan: periksa skala pada wadah berjari-jari 2 m dan tinggi 4 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketebalan dinding; bentuk itu diabaikan pada model sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 12 Subbab A. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 isi wadah. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan isi tanpa memeriksa skalanya, sehingga kekeliruan pangkat tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung bahan melalui luas permukaan</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada menghitung bahan melalui luas permukaan memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bahan yang diperlukan melalui luas permukaan, lalu menambahkan bagian yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas permukaan putar sebagai bahan</li>
    <li>Bagian tambahan: tutup dan sambungan</li>
    <li>Contoh wadah tanpa tutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahan wadah dihitung dari luas permukaan putarnya, ditambah bagian yang tidak termasuk putaran. Bagian tambahan itu harus disebut agar hasilnya tidak menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas permukaan putarnya, lalu tambahkan bagian lain, kemudian jumlahkan, misalnya wadah tanpa tutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wadah tanpa tutup memerlukan luas permukaan putar tanpa lingkaran tutupnya. Latihan: hitung bahan untuk wadah dengan tutup datar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas toleransi pemotongan bahan; bentuk itu menjadi bahan pekerjaan teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab B dan menjadi penerapan permukaan. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 bahan wadah. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tutup atau sambungan, sehingga bahan yang dilaporkan terlalu sedikit.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung panjang garis pada permukaan</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada menghitung panjang garis pada permukaan memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang garis pada permukaan, lalu memakainya untuk keperluan jahitan atau potongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang busur sebagai panjang garis</li>
    <li>Garis miring pada permukaan putar</li>
    <li>Contoh garis pelukis kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang garis pada permukaan dihitung dengan rumus panjang busur bila garis itu berupa kurva pada permukaan. Untuk garis lurus pelukis, panjangnya dihitung langsung dari geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bentuk garisnya, lalu pilih alatnya, kemudian hitung panjangnya, misalnya garis pelukis kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis pelukis kerucut berjari-jari 3 m dan tinggi 4 m panjangnya 5 m. Latihan: hitung panjang garis pelukis kerucut berjari-jari 5 m dan tinggi 12 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan menjadi penerapan busur. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.4 garis pada permukaan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tinggi kerucut sebagai panjang garis pelukis, sehingga panjangnya terlalu pendek.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan hasil perancangan</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada menyusun laporan hasil perancangan memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan hasil perancangan, lalu menyatakan asumsi dan ketelitian setiap besaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyajian besaran beserta satuannya</li>
    <li>Pernyataan asumsi model</li>
    <li>Contoh laporan singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perancangan menyajikan setiap besaran beserta satuannya, disertai asumsi model dan ketelitian hasilnya. Tanpa asumsi, angka pada laporan tidak dapat dinilai pembaca lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar besarannya, lalu tuliskan satuannya, kemudian nyatakan asumsinya, misalnya laporan wadah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan mencantumkan isi 18π m³, bahan sekitar 20,12π m², dan asumsi dinding tanpa ketebalan. Latihan: susun laporan untuk tangki silinder dengan tutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi langkah penutup. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 laporan perancangan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka tanpa satuan dan asumsi, sehingga hasilnya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: besaran yang saling bergantung</h3></summary>

  <p><strong>Catatan:</strong> Perancangan terpadu pada kasus batas: besaran yang saling bergantung memadukan isi, luas bahan, dan panjang busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali besaran yang saling bergantung pada perancangan, lalu menjelaskan akibatnya pada keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan ukuran memengaruhi beberapa besaran</li>
    <li>Contoh tinggi yang menambah bahan dan isi sekaligus</li>
    <li>Penjelasan tanpa optimasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada perancangan, satu perubahan ukuran memengaruhi beberapa besaran sekaligus. Buku ini hanya menghitung besarannya, sedangkan pemilihan ukuran terbaik menjadi persoalan optimasi di buku lanjutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar besarannya, lalu periksa keterkaitannya, kemudian hitung setiap kemungkinan, misalnya tinggi yang menambah bahan dan isi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah tinggi wadah menambah isi secara kubik tetapi menambah bahan secara kuadratik pada sisi tegak. Latihan: bandingkan kedua perubahan pada wadah berjari-jari tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas optimasi; bentuk itu menjadi bahan buku kalkulus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi jembatan ke Bab 19. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 besaran bergantung. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah satu ukuran tanpa memeriksa akibatnya pada besaran lain, sehingga laporannya tidak konsisten.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Luas, Volume, dan Panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih adalah pembacaan bentuk, pemilihan alat, dan pemeriksaan hasil dalam satu alur.</p>

  <details>
  <summary><h3>A. Peta besaran dan alatnya</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada peta besaran dan alatnya mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap besaran geometri ke alat integralnya, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas, volume, panjang busur, dan luas permukaan</li>
    <li>Alat untuk setiap besaran</li>
    <li>Contoh satu daerah dengan empat besaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap besaran geometri memiliki alat integralnya sendiri. Peta besaran dan alat mencegah pemakaian rumus yang tidak sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besarannya, lalu pilih alatnya, kemudian hitung, misalnya satu daerah dengan empat besaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu daerah dapat ditanyakan luasnya, volume putarnya, panjang batasnya, dan luas permukaan putarnya. Latihan: petakan empat besaran untuk daerah antara y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas besaran lain di luar geometri; besaran fisis menjadi bahan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 14. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1–6.2 peta besaran. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus volume untuk besaran luas, sehingga hasilnya tidak sesuai besaran yang diminta.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan tiga tingkat</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada pemeriksaan tiga tingkat mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil pada tiga tingkat, yaitu satuan, skala, dan kewajaran, lalu menyusun urutannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat satuan, skala, dan kewajaran</li>
    <li>Urutan dari cepat ke lambat</li>
    <li>Contoh pemeriksaan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan hasil dilakukan bertingkat: satuan paling cepat, lalu skala, lalu kewajaran angka. Urutan itu menangkap sebagian besar kekeliruan dengan biaya kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuannya, lalu periksa skalanya, kemudian periksa kewajaran angkanya, misalnya volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume yang bersatuan kuadrat langsung tertangkap pada tingkat pertama. Latihan: periksa hasil luas permukaan dengan tiga tingkat itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 13 Subbab A sampai C dan menjadi patokan pemeriksaan. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 tiga tingkat pemeriksaan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa kewajaran angka lebih dahulu, sehingga kekeliruan satuan yang mudah terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan antar besaran pada satu benda</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada hubungan antar besaran pada satu benda mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antar besaran pada satu benda, lalu memakainya sebagai pemeriksaan silang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas permukaan dan volume pada benda yang sama</li>
    <li>Rasio sebagai pemeriksaan</li>
    <li>Contoh tabung berjari-jari 2 m dan tinggi 5 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran pada satu benda saling terkait, sehingga rasionya dapat dipakai sebagai pemeriksaan silang. Rasio yang janggal menandakan salah satu hasilnya keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua besaran, lalu bandingkan rasionya, kemudian periksa kewajarannya, misalnya tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 2 m dan tinggi 5 m memiliki volume 20π m³ dan permukaan 28π m², dengan rasio 5/7. Latihan: hitung rasio untuk tabung berjari-jari 1 m dan tinggi 3 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rasio untuk benda yang tidak sebangun; rasio itu bergantung pada ukurannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan silang. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 hubungan besaran. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan rasio dua benda berbeda, sehingga selisihnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan yang paling mahal dan penangkalnya</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada kesalahan yang paling mahal dan penangkalnya mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan yang paling mahal, lalu menyebutkan penangkalnya masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas salah, jari-jari salah, dan lebar pita salah</li>
    <li>Penangkal: gambar, uji ujung, dan pemeriksaan satuan</li>
    <li>Contoh pekerjaan yang berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan pada batas, jari-jari, dan lebar pita paling mahal karena mengubah hasil secara menyeluruh. Penangkalnya adalah gambar daerah, uji nilai di ujung, dan pemeriksaan satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali kekeliruannya, lalu jalankan penangkalnya, kemudian hitung, misalnya pekerjaan yang berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jari-jari yang diukur dari sumbu koordinat mengubah setiap suku volume secara sistematis. Latihan: tentukan penangkal untuk batas yang salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daftar lengkap kekeliruan; daftar itu sudah ada pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 16 Subbab A sampai G dan menjadi ringkasan. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.1 kekeliruan mahal. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang perhitungan tanpa memperbaiki sumber kekeliruannya, sehingga hasilnya tetap salah.</p>

  </details>

  <details>
  <summary><h3>E. Meninjau kembali daerah yang tampak sederhana</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada meninjau kembali daerah yang tampak sederhana mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau kembali daerah sederhana, lalu menemukan hal yang terlewat pada pandangan pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh daerah segitiga dan daerah di bawah parabola</li>
    <li>Peran titik potong yang berimpit dengan batas</li>
    <li>Pemeriksaan ulang yang menghasilkan koreksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah yang tampak sederhana sering menyimpan titik potong yang berimpit dengan batas atau perubahan posisi kurva. Peninjauan ulang dengan pertanyaan yang tepat menemukan hal itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan letak titik potongnya, lalu tanyakan urutan kurvanya, kemudian periksa batasnya, misalnya daerah di bawah parabola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di bawah y = x² pada [−1, 1] memuat titik potong dengan sumbu di tengah selang. Latihan: tinjau daerah antara y = x² dan y = x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peninjauan melalui grafik berskala; gambar hanya alat bantu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi latihan peninjauan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1–6.2 peninjauan daerah. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil pandangan pertama tanpa meninjau letak titik potongnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: benda yang volumenya nol</h3></summary>

  <p><strong>Catatan:</strong> Tinjauan terpadu pada kasus batas: benda yang volumenya nol mengaitkan panjang, luas, dan volume lewat uji silang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana benda putar dapat bervolume nol, lalu memeriksa model yang memberinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah yang lebarnya nol</li>
    <li>Kesalahan model yang menghasilkan volume nol</li>
    <li>Contoh batas yang berimpit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume nol muncul bila daerahnya tidak memiliki lebar atau bila batas integralnya berimpit. Hasil semacam itu hampir selalu menandakan kekeliruan model, bukan benda yang benar-benar kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas integralnya, lalu periksa lebar daerahnya, kemudian telusuri modelnya, misalnya batas berimpit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas yang tertulis dua kali sama membuat volume nol walaupun benda yang dimaksud jelas bervolume. Latihan: periksa hasil nol pada volume daerah antara y = x dan y = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang memang kosong; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 volume nol. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan volume nol sebagai hasil sah tanpa memeriksa batas dan lebar daerahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Proyek Perancangan Benda Putar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup buku dengan satu proyek utuh. Proyek dimulai dari gambar penampang, dilanjutkan dengan pemilihan alat, dan ditutup dengan laporan besaran beserta pemeriksaannya.</p>

  <details>
  <summary><h3>A. Kasus 1: wadah berbentuk cekung</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada kasus 1: wadah berbentuk cekung memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang wadah cekung sederhana, lalu menghitung isi dan bahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang sebagai y = x² pada selang terbatas</li>
    <li>Volume isi melalui cakram</li>
    <li>Bahan melalui luas permukaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang cekung dinyatakan sebagai fungsi sederhana, sehingga volume isinya dihitung dengan cakram. Bahannya dihitung dari luas permukaan yang dibentuk kurva itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan penampangnya, lalu hitung isinya, kemudian hitung bahannya, misalnya y = x² pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wadah cekung dibentuk dari y = x² pada 0 ≤ y ≤ 4 (x = √y) diputar terhadap sumbu y sehingga isinya π∫₀⁴ y dy = 8π ≈ 25,13 satuan volume. Latihan: hitung isi penampang y = x² pada [0, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketebalan bahan; bentuk itu diabaikan pada model sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan Bab 9 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 studi kasus wadah. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung bahan dari volume, sehingga satuannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: tangki dengan penampang berubah</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada kasus 2: tangki dengan penampang berubah memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tangki dengan penampang berubah, lalu menghitung isi dan tinggi isi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari sebagai fungsi ketinggian</li>
    <li>Isi penuh dan isi sebagian</li>
    <li>Pemeriksaan melalui uji skala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangki dengan penampang berubah menuntut jari-jari sebagai fungsi ketinggian. Isi sebagian dihitung dengan batas integral yang disesuaikan, dan hasilnya diperiksa melalui uji skala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan jari-jarinya, lalu hitung isi penuh, kemudian hitung isi sebagian, misalnya tangki kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki berbentuk kerucut terbalik berjari-jari puncak 2 m dan tinggi 4 m berisi 16π/3 m³, yaitu sekitar 16,76 m³. Latihan: hitung isi tangki serupa yang terisi setengah tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk tangki yang tidak dapat dinyatakan fungsi tunggal; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 12 Subbab C dan Bab 13 Subbab C. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 studi kasus tangki. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap isi sebagian sebanding dengan tinggi isi, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: lengkung jembatan dan panjang bahannya</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada kasus 3: lengkung jembatan dan panjang bahannya memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang lengkung jembatan sederhana, lalu menghitung panjang bahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang lengkung sebagai parabola</li>
    <li>Panjang busur sebagai panjang bahan</li>
    <li>Pendekatan numerik bila perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lengkung jembatan dinyatakan sebagai fungsi, sehingga panjang bahannya dihitung dengan rumus panjang busur. Bila integralnya tidak tertutup, taksiran numerik dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan fungsi lengkungnya, lalu hitung panjang busurnya, kemudian periksa hasilnya, misalnya parabola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengkung y = 4 − x² pada [−2, 2] memiliki panjang sekitar 9,294 satuan. Latihan: hitung panjang lengkung y = 9 − x² pada [−3, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas beban dan kekuatan bahan; bentuk itu menjadi bahan teknik sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan Bab 14 Subbab A. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 studi kasus lengkung. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lebar mendatar sebagai panjang bahan, sehingga bahannya terlalu pendek.</p>

  </details>

  <details>
  <summary><h3>D. Kasus 4: pelat berpenampang berubah</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada kasus 4: pelat berpenampang berubah memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pelat dengan penampang berubah, lalu menghitung volumenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas penampang sebagai fungsi posisi</li>
    <li>Alas berbentuk daerah sederhana</li>
    <li>Pemeriksaan melalui kubikasi kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelat dengan penampang berubah dihitung dengan menjumlahkan luas penampang. Kubikasi kasar dari balok pembatas dipakai untuk memeriksa hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun luas penampangnya, lalu integralkan pada alasnya, kemudian periksa hasilnya, misalnya pelat dengan penampang persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat dengan alas persegi 2 kali 2 dan penampang persegi yang menyusut memberi volume tertentu yang diperiksa dengan balok pembatas. Latihan: hitung volume pelat dengan penampang segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelat yang penampangnya berubah dua arah; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 Subbab C dan Bab 13 Subbab E. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.2 studi kasus pelat. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas penampang terbesar untuk seluruh panjang, sehingga volumenya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan proyek</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada menyusun laporan proyek memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan proyek lengkap, lalu menyatakan asumsi dan hasil pemeriksaan setiap besaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar besaran, satuan, dan asumsi</li>
    <li>Hasil pemeriksaan satuan dan skala</li>
    <li>Contoh laporan singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan proyek memuat daftar besaran, satuannya, asumsi modelnya, dan hasil pemeriksaan. Kelengkapan itu membuat laporan dapat diperiksa ulang oleh pembaca lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar besarannya, lalu tuliskan satuannya, kemudian cantumkan pemeriksaannya, misalnya proyek wadah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan wadah mencantumkan isi, bahan, dan hasil uji skala kubik. Latihan: susun laporan untuk proyek lengkung jembatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 18 Subbab E dan menjadi langkah penutup. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 laporan proyek. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa pemeriksaan, sehingga kekeliruan yang sebenarnya mudah ditangkap tetap lolos.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: proyek yang berakhir dengan perubahan model</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus proyek pada kasus batas: proyek yang berakhir dengan perubahan model memadukan formulasi integral, hitung, dan uji kewajaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup proyek yang berakhir dengan perubahan model, lalu menjelaskan alasan perubahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model awal yang gagal uji</li>
    <li>Perubahan model dan akibatnya pada hasil</li>
    <li>Penutupan proyek yang jujur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian proyek berakhir dengan perubahan model karena model awal gagal pada pemeriksaan. Perubahan itu dinyatakan beserta akibatnya pada besaran yang sudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat kegagalan ujinya, lalu ubah modelnya, kemudian hitung ulang dan laporkan, misalnya model yang gagal uji skala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model lebar yang menyusut linear menjadi negatif sehingga diganti model dengan lebar tetap. Latihan: tutup proyek dengan model yang gagal uji dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan model terbaik; bentuk itu menjadi bahan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan seluruh Buku 13 serta mengarahkan ke Buku 14. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1 perubahan model. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan model yang gagal uji agar hasil lama tetap dipakai, sehingga laporannya menyesatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Latihan Terpadu Bangun Gabungan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memakai seluruh alat buku pada bangun yang tersusun dari beberapa bagian. Setiap bagian dihitung dengan alatnya sendiri, lalu hasilnya digabungkan dan diperiksa bersama.</p>

  <details>
  <summary><h3>A. Membaca bangun gabungan sebagai beberapa bagian</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada membaca bangun gabungan sebagai beberapa bagian memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah bangun gabungan menjadi bagian yang masing-masing dapat dihitung, lalu menetapkan alat setiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas antarbagian sebagai titik pemecah</li>
    <li>Alat setiap bagian ditetapkan terpisah</li>
    <li>Contoh bangun berbentuk tabung dengan kerucut di atasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bangun gabungan dipecah pada batas antarbagian, dan setiap bagian memakai alatnya sendiri. Pemecahan itu mencegah pemaksaan satu rumus pada seluruh bangun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai batas antarbagian, lalu tetapkan alat setiap bagian, kemudian hitung bergiliran, misalnya tabung dengan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bangun berupa tabung dengan kerucut di atasnya memakai cakram pada tabung dan penampang pada kerucut. Latihan: pecah bangun berbentuk dua kerucut terpancung yang bertemu pada bagian tengahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun dengan bagian yang saling menembus; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab C dan menjadi langkah pertama. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.2 bangun gabungan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus pada seluruh bangun gabungan, sehingga salah satu bagian terhitung keliru.</p>

  </details>

  <details>
  <summary><h3>B. Volume bangun gabungan</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada volume bangun gabungan memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume bangun gabungan, lalu memastikan tidak ada bagian yang terhitung dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan volume bagian</li>
    <li>Pemeriksaan pada batas antarbagian</li>
    <li>Contoh tabung dengan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume bangun gabungan adalah jumlah volume bagiannya. Pemeriksaan pada batas antarbagian memastikan tidak ada bagian yang terhitung dua kali atau terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung volume setiap bagian, lalu periksa batasnya, kemudian jumlahkan, misalnya tabung dengan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 1 m dan tinggi 3 m dengan kerucut setinggi 2 m di atasnya bervolume 3π + 2π/3, yaitu sekitar 11,52 m³. Latihan: hitung volume tabung berjari-jari 2 m dan tinggi 2 m dengan kerucut setinggi 3 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bagian yang bertumpang tindih; bentuk itu memerlukan pengurangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 2 Subbab B. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 volume gabungan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan bagian tanpa memeriksa batasnya, sehingga bagian yang berimpit terhitung dua kali.</p>

  </details>

  <details>
  <summary><h3>C. Luas permukaan bangun gabungan</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada luas permukaan bangun gabungan memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas permukaan bangun gabungan, lalu mengecualikan bidang yang saling menempel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan luar saja yang dihitung</li>
    <li>Bidang tempel sebagai pengurang</li>
    <li>Contoh tabung dengan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas permukaan bangun gabungan hanya menghitung permukaan luar. Bidang tempat dua bagian menempel tidak termasuk, dan pengurangan itu harus dilakukan secara sadar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung permukaan setiap bagian, lalu kurangkan bidang tempelnya, kemudian jumlahkan, misalnya tabung dengan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung dengan kerucut di atasnya mengurangi luas lingkaran penutup tabung dan alas kerucut yang berimpit. Latihan: hitung permukaan untuk tabung dengan dua kerucut di kedua ujungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sambungan yang tidak rapat; bentuk itu menjadi bahan pekerjaan teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 9 Subbab B. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §6.1 permukaan gabungan. Pembanding: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e (2017), §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh permukaan bagian, sehingga bidang tempel terhitung sebagai permukaan luar.</p>

  </details>

  <details>
  <summary><h3>D. Panjang garis pada bangun gabungan</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada panjang garis pada bangun gabungan memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang garis pada bangun gabungan, lalu memecahnya menurut bagian yang dilalui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis yang melintasi beberapa bagian</li>
    <li>Pemecahan menurut batas bagian</li>
    <li>Contoh garis pelukis kerucut dan sisi tabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis pada bangun gabungan dipecah menurut bagian yang dilaluinya. Setiap bagian dihitung dengan alatnya sendiri, dan hasilnya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah garisnya, lalu hitung setiap bagian, kemudian jumlahkan, misalnya garis pelukis dan sisi tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis yang menuruni kerucut setinggi 2 m dan berjari-jari 1 m lalu menyusuri tabung 3 m berpanjang √5 + 3 meter. Latihan: hitung panjang garis untuk kerucut berjari-jari 3 m dan tinggi 4 m dengan tabung 2 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan Bab 18 Subbab D. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §2.4 garis pada bangun gabungan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung garis lurus tanpa memecahnya, sehingga bagian yang melengkung terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil bangun gabungan</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada pemeriksaan hasil bangun gabungan memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil bangun gabungan melalui uji skala dan kubikasi kasar, lalu menafsirkan selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skala pada seluruh bangun</li>
    <li>Kubikasi kasar dari balok pembatas</li>
    <li>Contoh tabung dengan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil bangun gabungan diperiksa dengan uji skala dan kubikasi kasar. Kedua pemeriksaan itu menangkap kekeliruan yang berasal dari satu bagian saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan uji skalanya, lalu hitung kubikasi kasarnya, kemudian bandingkan hasilnya, misalnya tabung dengan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 11,52 m³ untuk tabung (tinggi 3 m) dan kerucut (tinggi 2 m) berjari-jari 1 m masih di bawah tabung pembatas berjari-jari 1 m dan tinggi total 5 m yang bervolume 5π ≈ 15,71 m³. Latihan: periksa hasil untuk tabung berjari-jari 2 m dengan kerucut setinggi 3 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Bab 13 Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.1–6.2 pemeriksaan gabungan. Pembanding: Strang &amp; Herman, <em>Calculus Volume 2</em> (2016), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang melebihi balok pembatasnya tanpa memeriksa bagian yang keliru.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: bangun gabungan yang sebagian permukaannya tertutup</h3></summary>

  <p><strong>Catatan:</strong> Analisis bangun gabungan pada kasus batas: bangun gabungan yang sebagian permukaannya tertutup memecah komponen dan mengurangkan bidang berimpit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani bangun gabungan yang sebagian permukaannya tertutup, lalu menyatakan bagian yang tidak dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang menempel pada bidang lain</li>
    <li>Pernyataan batas pada laporan</li>
    <li>Contoh bangun yang berdiri di atas alas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian permukaan bangun gabungan dapat tertutup oleh bidang lain, misalnya alas lantai. Bagian itu dinyatakan tidak dihitung, dan pernyataannya masuk ke laporan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bagian yang tertutup, lalu kecualikan, kemudian nyatakan pada laporan, misalnya bangun yang berdiri di atas alas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung yang berdiri di atas lantai tidak menghitung luas alas bawahnya sebagai permukaan luar. Latihan: tentukan bagian yang dikecualikan pada kerucut yang diletakkan di atas meja.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun yang tertanam sebagian; bentuk itu memerlukan perhitungan bagian yang tersembunyi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan seluruh Buku 13. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2 permukaan tertutup. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung seluruh permukaan tanpa mengecualikan bagian yang tertutup, sehingga bahannya terlalu banyak.</p>

  </details>

</details>
