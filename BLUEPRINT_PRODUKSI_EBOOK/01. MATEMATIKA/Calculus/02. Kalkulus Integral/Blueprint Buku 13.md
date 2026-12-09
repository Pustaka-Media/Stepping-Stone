<h1>Aplikasi Integral pada Luas, Volume, dan Panjang Kurva: Potongan, Benda Putar, Busur, dan Permukaan</h1>

<p><strong>Catatan:</strong> Batas: buku ini menerapkan integral tentu pada geometri datar dan benda putar, yaitu luas daerah, volume benda putar, panjang busur, dan luas permukaan. Kerja, massa, pusat massa, dan nilai rata-rata menjadi milik Buku 14, ukuran bangun ruang beserta penampangnya menjadi milik Buku 15, integral lipat menjadi milik Buku 19, integral tak wajar menjadi milik Buku 12, dan teknik integrasi yang dipakai menjadi milik Buku 11. Rumus-rumus di sini dipakai sebagai alat, bukan diturunkan dari awal.</p>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Integral pada Luas, Volume, dan Panjang Kurva” menguraikan 20 bab berikut: Bab 1 Luas Daerah antara Dua Kurva; Bab 2 Volume Benda Putar dengan Metode Cakram; Bab 3 Volume Benda Putar dengan Metode Cincin; Bab 4 Volume Benda Putar dengan Metode Selimut Silinder; Bab 5 Volume dengan Penampang Melintang; Bab 6 Pemilihan Metode Volume dan Peta Keputusan; Bab 7 Panjang Busur Kurva Kartesius; Bab 8 Panjang Busur Kurva Parametrik dan Polar; Bab 9 Luas Permukaan Benda Putar; Bab 10 Luas Daerah pada Kurva Parametrik dan Polar; Bab 11 Aplikasi Luas pada Denah dan Penampang Nyata; Bab 12 Aplikasi Volume pada Tangki dan Galian; Bab 13 Verifikasi Hasil: Uji Dimensi dan Uji Skala; Bab 14 Pendahuluan Integrasi Numerik untuk Luas dan Volume; Bab 15 Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah; Bab 16 Kesalahan Umum Batas Integral dan Arah Rotasi; Bab 17 Latihan Memilih Cakram, Cincin, Selimut, atau Penampang; Bab 18 Aplikasi Terpadu dalam Satu Masalah Perancangan; Bab 19 Tinjauan Terpadu Luas, Volume, dan Panjang; Bab 20 Studi Kasus: Proyek Perancangan Benda Putar. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 06 pada rumpun 01 memuat grafik fungsi yang menjadi prasyarat pembacaan daerah.</p>

<details>
<summary><h2>Bab 1: Luas Daerah antara Dua Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka penerapan integral pada geometri dengan daerah yang dibatasi dua kurva. Luasnya dibaca sebagai jumlah potongan tegak, dan selisih tinggi potongan itu menjadi integrannya.</p>

  <details>
  <summary><h3>A. Gagasan potongan tegak dan selisih tinggi</h3></summary>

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
  <p>Contoh: luas daerah antara y = x dan y = x² pada [0, 1] adalah 1/6. Latihan: hitung luas antara y = x² dan y = x pada [0, 1] dengan urutan kurva yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang kurvanya berpotongan di dalam selang; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Buku 10 Bab 1 dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 luas antara kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan kurva bawah dari kurva atas tanpa memeriksa mana yang lebih tinggi pada selang itu.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan batas melalui titik potong</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi keterampilan batas. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 batas dari titik potong.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas yang diberikan soal sebagai batas titik potong, padahal keduanya berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Kurva yang berganti posisi di dalam selang</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi peringatan utama bab ini. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.1 kurva berganti posisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan selisih tanpa memecah selang, sehingga sebagian luas saling menghapus.</p>

  </details>

  <details>
  <summary><h3>D. Daerah yang dibatasi kurva terhadap sumbu y</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi pilihan arah. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 integral terhadap y.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun integral terhadap y tanpa membalik persamaan kurvanya menjadi x sebagai fungsi y.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui taksiran geometri</h3></summary>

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
  <p>Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 taksiran luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang lebih besar daripada persegi pembatasnya tanpa memeriksa ulang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang tidak terbatas</h3></summary>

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
  <p>Subbab ini menutup Bab 1 dan menjadi jembatan ke Buku 12. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 luas tak terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung luas daerah tak terbatas dengan integral biasa, sehingga hasilnya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Volume Benda Putar dengan Metode Cakram</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar daerah terhadap sumbu sehingga setiap potongannya berupa cakram. Volume dijumlahkan dari cakram tipis, dan jari-jari cakram itu ditentukan oleh jarak kurva ke sumbu putar.</p>

  <details>
  <summary><h3>A. Gagasan cakram tipis dan jari-jarinya</h3></summary>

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
  <p>Contoh: memutar y = √x pada [0, 4] terhadap sumbu x memberi volume 8π. Latihan: tentukan jari-jari cakram untuk y = x² pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda putar dengan lubang; bentuk itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 metode cakram.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jari-jari dari titik asal, bukan dari sumbu putarnya.</p>

  </details>

  <details>
  <summary><h3>B. Rumus volume dan penerapannya</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus cakram.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan jari-jari tanpa menguadratkannya, sehingga volumenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap sumbu y dan penyesuaian peubah</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi penyesuaian arah. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 pemutaran terhadap sumbu y.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus dx padahal pemutarannya terhadap sumbu y, sehingga peubahnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Pemutaran terhadap garis mendatar yang bukan sumbu</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi perluasan jari-jari. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 garis putar lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ordinat kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui perbandingan volume bangun</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 pemeriksaan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang lebih besar daripada tabung pembatas tanpa memeriksa ulang jari-jarinya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang menyentuh sumbu putar</h3></summary>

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
  <p>Subbab ini menutup Bab 2 dan menjadi jembatan ke Bab 3. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 cakram pejal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus cakram pada daerah berlubang, sehingga volumenya terlalu besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Volume Benda Putar dengan Metode Cincin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani daerah yang tidak menyentuh sumbu putar. Setiap potongan menjadi cincin berlubang, dan volumenya adalah selisih dua cakram.</p>

  <details>
  <summary><h3>A. Gagasan cincin dan dua jari-jarinya</h3></summary>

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
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 metode cincin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jari-jari luar dan dalam dapat dipertukarkan, sehingga volumenya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Rumus dan penerapannya</h3></summary>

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
  <p>Contoh: volume daerah antara y = x dan y = x² pada [0, 1] terhadap sumbu x adalah 2π/15. Latihan: hitung volume untuk daerah antara y = x dan y = x³ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemutaran terhadap garis tegak; bentuk itu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus cincin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (R − r)² sebagai pengganti R² − r², sehingga volumenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap garis tegak</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi penyesuaian arah. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 cincin pada garis tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jari-jari dari sumbu y walaupun garis putarnya x = −1.</p>

  </details>

  <details>
  <summary><h3>D. Daerah yang kurvanya berpotongan di dalam selang</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan Bab 1 Subbab C. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 cincin dengan titik potong.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan jari-jari yang sama di seluruh selang walaupun kurvanya bertukar posisi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan metode cakram</h3></summary>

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
  <p>Subbab ini memakai Subbab A sampai D dan menjadi patokan pemilihan. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 pemilihan cakram atau cincin.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cincin pada daerah yang menyentuh sumbu, sehingga pekerjaannya lebih panjang tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: cincin yang jari-jari dalamnya nol di satu titik</h3></summary>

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
  <p>Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 10. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 cincin menyusut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik tempat jari-jari dalam nol, sehingga bentuk benda yang dilaporkan tidak sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Volume Benda Putar dengan Metode Selimut Silinder</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar potongan yang sejajar sumbu putar. Setiap potongan menjadi selimut tipis, dan volumenya adalah keliling selimut kali tingginya kali tebalnya.</p>

  <details>
  <summary><h3>A. Gagasan selimut tipis dan unsur-unsurnya</h3></summary>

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
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.3 metode selimut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar jari-jari dengan tinggi selimut, sehingga volumenya salah secara sistematis.</p>

  </details>

  <details>
  <summary><h3>B. Rumus volume selimut dan penerapannya</h3></summary>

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
  <p>Contoh: volume y = x² pada [0, 1] terhadap sumbu y adalah π/2. Latihan: hitung volume y = x² pada [0, 2] terhadap sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut yang tingginya berubah tanda; bentuk itu memerlukan pemeriksaan daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus selimut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguadratkan jari-jari pada rumus selimut karena terbawa kebiasaan rumus cakram.</p>

  </details>

  <details>
  <summary><h3>C. Pemutaran terhadap garis tegak yang bukan sumbu y</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi perluasan jari-jari. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 selimut pada garis lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai absis kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara selimut dan cincin</h3></summary>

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
  <p>Subbab ini memakai Subbab A sampai C dan Bab 3 Subbab E. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 pemilihan selimut atau cincin.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode hanya karena lebih dikenal, sehingga pekerjaan menjadi jauh lebih panjang.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil melalui tabung pembatas</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.3 pemeriksaan selimut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang melebihi tabung pembatasnya tanpa memeriksa ulang unsur selimutnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: daerah yang seluruhnya berada di satu sisi garis putar</h3></summary>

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
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 10. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 selimut satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selimut pada daerah yang melintasi garis putar, sehingga sebagian volumenya terhitung dua kali.</p>

  </details>

</details>
