<h1>Integral Tentu dan Teorema Dasar Kalkulus: Jumlah Riemann, Akumulasi, dan Integrasi Numerik</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun integral tentu dari jumlah Riemann, seluruh sifat dasarnya, teorema dasar kalkulus beserta tafsiran akumulasi, dan integrasi numerik pada tingkat dasar. Teknik integrasi menjadi milik Buku 11, integral tak wajar menjadi milik Buku 12, aplikasi geometri menjadi milik Buku 13, dan aplikasi fisika menjadi milik Buku 14. Bukti formal epsilon-delta atas teorema di sini tidak dituntut dan menjadi bahan Buku 39.</p>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku “Integral Tentu dan Teorema Dasar Kalkulus” menguraikan 20 bab berikut: Bab 1 Luas sebagai Batas Jumlah: Gagasan Awal; Bab 2 Jumlah Riemann Kiri, Kanan, dan Tengah; Bab 3 Definisi Integral Tentu melalui Batas Jumlah; Bab 4 Sifat Integral Tentu dan Tafsir Luas Bertanda; Bab 5 Penaksiran Nilai Integral dan Sifat Perbandingan; Bab 6 Teorema Dasar Kalkulus Bagian Pertama: Fungsi Akumulasi; Bab 7 Teorema Dasar Kalkulus Bagian Kedua: Penilaian melalui Antiturunan; Bab 8 Turunan Integral dengan Batas Bervariabel; Bab 9 Teorema Perubahan Total dan Tafsiran Akumulasi; Bab 10 Substitusi pada Integral Tentu dan Penggantian Batas; Bab 11 Simetri, Fungsi Ganjil-Genap, dan Integran Bernilai Mutlak; Bab 12 Integran Sepotong dan Titik Pemecah Selang; Bab 13 Membaca Integral dari Grafik Laju dan Grafik Turunan; Bab 14 Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat; Bab 15 Integrasi Numerik: Aturan Titik Tengah dan Trapesium; Bab 16 Integrasi Numerik: Aturan Simpson dan Batas Galat; Bab 17 Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral; Bab 18 Kesalahan Umum Penilaian Integral Tentu; Bab 19 Tinjauan Terpadu Teorema Dasar Kalkulus; Bab 20 Studi Kasus: Menghitung Akumulasi Langkah demi Langkah. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral, Buku 09 Integral Tak Tentu dan Antiturunan, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata, membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 08 pada rumpun 01. Fondasi dan Kalkulus Diferensial memuat prasyarat yang dipakai, yaitu limit, kekontinuan, dan seluruh aturan diferensiasi.</p>

<details>
<summary><h2>Bab 1: Luas sebagai Batas Jumlah: Gagasan Awal</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menetapkan gagasan yang menopang seluruh buku: daerah yang bentuknya tidak dikenal didekati dengan potongan persegi panjang, lalu jumlahnya dirapatkan. Penekanannya pada gagasan, bukan pada perhitungan.</p>

  <details>
  <summary><h3>A. Menaksir luas daerah di bawah kurva dengan persegi panjang</h3></summary>

  <p><strong>Catatan:</strong> Daerah di bawah kurva dipecah menjadi potongan tegak yang tingginya diambil dari kurva.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir luas daerah di bawah kurva dengan beberapa persegi panjang, lalu menjelaskan mengapa banyaknya potongan mengubah ketelitian taksiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan tegak sebagai pendekatan daerah lengkung</li>
    <li>Lebar potongan dan jumlah potongan</li>
    <li>Contoh luas di bawah y = x² pada [0, 1] dengan empat potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah di bawah kurva dipecah menjadi potongan tegak yang tingginya diambil dari kurva. Jumlah luas potongan menjadi taksiran luas daerah, dan taksiran itu membaik ketika potongannya menyempit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi selang menjadi beberapa potongan, lalu hitung luas setiap potongan, kemudian jumlahkan, misalnya empat potongan selebar 0,25 di bawah y = x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan empat potongan dan tinggi diambil dari ujung kiri, taksiran luas di bawah y = x² pada [0, 1] adalah 0,21875, sedangkan luas sebenarnya 1/3. Latihan: ulangi dengan delapan potongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum menetapkan definisi batas maupun notasi integral; keduanya dibahas pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas persegi panjang sekolah menengah dan menjadi dasar seluruh buku. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1 masalah luas. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran sama dengan luas sebenarnya, sehingga selisih akibat potongan tidak pernah diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa taksiran bawah dan atas mengapit luas</h3></summary>

  <p><strong>Catatan:</strong> Pada fungsi yang naik, tinggi terkecil tiap potongan berada di ujung kiri dan tinggi terbesar di ujung kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun taksiran bawah dan atas untuk satu daerah, lalu menjelaskan mengapa luas sebenarnya berada di antara keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran bawah dari tinggi terkecil setiap potongan</li>
    <li>Taksiran atas dari tinggi terbesar setiap potongan</li>
    <li>Contoh pengapitan pada y = x² di [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi yang naik, tinggi terkecil tiap potongan berada di ujung kiri dan tinggi terbesar di ujung kanan. Kedua pilihan itu menghasilkan dua taksiran yang mengapit luas sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah naik atau turun fungsinya, lalu pilih ujung untuk taksiran bawah dan atas, kemudian bandingkan keduanya, misalnya x² naik sehingga ujung kiri memberi taksiran bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² di [0, 1] dengan empat potongan, taksiran bawah 0,21875 dan taksiran atas 0,46875 mengapit 1/3. Latihan: tentukan kedua taksiran untuk lima potongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak monoton; fungsi semacam itu dipecah lebih dahulu pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi gagasan pengapitan pada Bab 3. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.1 taksiran bawah dan atas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua taksiran selalu sama, sehingga pengapitan tidak dipakai untuk memeriksa hasil.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh penyempitan potongan pada selisih taksiran</h3></summary>

  <p><strong>Catatan:</strong> Selisih antara taksiran atas dan bawah menunjukkan seberapa jauh taksiran dapat menyimpang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa selisih taksiran bawah dan atas mengecil ketika potongan menyempit, lalu menafsirkan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih taksiran sebagai ukuran ketelitian</li>
    <li>Penyempitan potongan dan penyusutan selisih</li>
    <li>Contoh selisih pada empat, delapan, dan enam belas potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih antara taksiran atas dan bawah menunjukkan seberapa jauh taksiran dapat menyimpang. Selisih itu menyusut ketika potongan menyempit, sehingga luas sebenarnya terkurung makin rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua taksiran, lalu hitung selisihnya, kemudian ulangi dengan potongan lebih banyak, misalnya empat, delapan, dan enam belas potongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² di [0, 1] selisih taksiran menyusut dari 0,25 pada empat potongan menjadi sekitar 0,0625 pada enam belas potongan. Latihan: hitung selisih pada tiga puluh dua potongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum memberi rumus selisih secara umum; rumus itu muncul pada Bab 15 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi gagasan batas pada Bab 3. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.1 penyempitan potongan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan taksiran sudah tepat karena potongannya banyak, tanpa memeriksa selisih kedua taksiran.</p>

  </details>

  <details>
  <summary><h3>D. Jarak tempuh sebagai jumlah potongan laju</h3></summary>

  <p><strong>Catatan:</strong> Jarak tempuh pada laju yang berubah ditaksir dengan menganggap laju tetap pada setiap potongan waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jarak tempuh dari grafik laju dengan potongan waktu, lalu menjelaskan kesamaan gagasannya dengan luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju konstan per potongan waktu sebagai pendekatan</li>
    <li>Kesamaan gagasan dengan luas di bawah kurva laju</li>
    <li>Contoh laju 2 m/det selama 5 detik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tempuh pada laju yang berubah ditaksir dengan menganggap laju tetap pada setiap potongan waktu. Hasilnya sama bentuknya dengan luas di bawah grafik laju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi waktu menjadi potongan, lalu ambil satu nilai laju per potongan, kemudian jumlahkan hasil kalinya, misalnya laju 2 m/det selama 5 detik memberi 10 m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju 2 m/det yang tetap selama 5 detik menghasilkan jarak 10 m, dan laju yang naik linear memerlukan potongan lebih halus. Latihan: taksir jarak untuk laju 3t pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak dengan laju negatif; tanda laju dibahas pada Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi jembatan ke tafsiran akumulasi Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1 masalah jarak. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan laju tanpa mengalikannya dengan lebar waktu, sehingga satuannya menjadi laju, bukan jarak.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah yang tidak dapat diukur dengan rumus sekolah</h3></summary>

  <p><strong>Catatan:</strong> Sebagian daerah tidak memiliki rumus luas dari geometri sekolah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan daerah yang bentuknya tidak memiliki rumus luas sederhana, lalu menjelaskan mengapa pendekatan potongan tetap berguna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah dengan batas lengkung dan tidak beraturan</li>
    <li>Rumus sekolah yang tidak menjangkau bentuk semacam itu</li>
    <li>Contoh daerah di antara y = x² dan garis y = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian daerah tidak memiliki rumus luas dari geometri sekolah. Pendekatan potongan tetap dapat dipakai karena hanya menuntut tinggi fungsi, bukan bentuk daerah secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas daerahnya, lalu potong menurut arah yang sesuai, kemudian jumlahkan taksirannya, misalnya daerah antara x² dan x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah antara y = x² dan y = x pada [0, 1] memiliki luas 1/6, yang sulit diperoleh tanpa potongan. Latihan: taksir luas daerah antara y = x² dan y = x dengan empat potongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas antara dua kurva secara rinci; bentuk itu menjadi bahan Buku 13 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menjadi alasan keberadaan seluruh buku. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1 daerah dengan batas lengkung. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerah pada daerah lengkung karena tidak ada rumus sekolah, padahal pendekatan potongan tetap tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Jumlah Riemann Kiri, Kanan, dan Tengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi nama dan notasi pada gagasan Bab 1. Tiga pilihan titik sampel dibandingkan, lalu dipakai untuk membaca ketelitian taksiran secara kualitatif.</p>

  <details>
  <summary><h3>A. Notasi jumlah Riemann dan tiga pilihan titik sampel</h3></summary>

  <p><strong>Catatan:</strong> Jumlah Riemann menjumlahkan hasil kali tinggi fungsi di titik sampel dengan lebar potongan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jumlah Riemann dengan notasi sigma, lalu menyebutkan tiga pilihan titik sampel yang lazim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar potongan Δx dan titik sampel xᵢ*</li>
    <li>Pilihan kiri, kanan, dan tengah</li>
    <li>Contoh penulisan jumlah Riemann untuk y = x² di [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah Riemann menjumlahkan hasil kali tinggi fungsi di titik sampel dengan lebar potongan. Notasi sigma menuliskan penjumlahan itu secara ringkas dan dapat diperiksa suku demi suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan banyak potongan n, lalu tentukan lebar Δx dan titik sampelnya, kemudian tuliskan jumlahnya, misalnya n = 4 pada [0, 1] memberi Δx = 0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk y = x² di [0, 1] dengan n = 4, jumlah kiri bernilai 0,21875 dan jumlah kanan 0,46875. Latihan: tuliskan jumlah tengah untuk n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum memakai batas n menuju tak hingga; batas itu baru dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi dasar Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 notasi jumlah Riemann. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lebar potongan dengan banyaknya potongan, sehingga jumlahnya menjadi n kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah kiri dan kanan pada fungsi naik dan turun</h3></summary>

  <p><strong>Catatan:</strong> Posisi ujung potongan menentukan apakah tingginya menjadi yang terkecil atau terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan mana di antara jumlah kiri dan kanan yang menjadi taksiran bawah pada fungsi naik atau turun, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi naik: kiri bawah, kanan atas</li>
    <li>Fungsi turun: kiri atas, kanan bawah</li>
    <li>Contoh pada x² dan pada 1 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi ujung potongan menentukan apakah tingginya menjadi yang terkecil atau terbesar. Pada fungsi naik, ujung kiri selalu yang terendah; pada fungsi turun, kebalikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah fungsi, lalu pilih ujung yang memberi tinggi terkecil, kemudian bandingkan kedua jumlahnya, misalnya x² memakai ujung kiri untuk taksiran bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = 1 − x di [0, 1] dengan n = 4, jumlah kiri 0,625 dan jumlah kanan 0,375, sedangkan luas sebenarnya 0,5. Latihan: tentukan jumlah kiri dan kanan untuk y = x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang naik lalu turun pada satu selang; fungsi semacam itu dipecah pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi gagasan pengapitan yang dipakai pada Bab 5. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.1 jumlah kiri dan kanan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah kiri selalu taksiran bawah, padahal pada fungsi turun kedudukannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Jumlah tengah dan ketelitiannya yang lebih baik</h3></summary>

  <p><strong>Catatan:</strong> Titik tengah potongan memberi tinggi yang mewakili nilai rata-rata pada potongan itu, sehingga kelebihan di satu bagian menutup kekurangan di bagian lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah tengah, lalu membandingkan ketelitiannya dengan jumlah kiri dan kanan pada contoh yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sampel di tengah potongan</li>
    <li>Kelebihan dan kekurangan yang saling meniadakan</li>
    <li>Contoh jumlah tengah untuk y = x² di [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tengah potongan memberi tinggi yang mewakili nilai rata-rata pada potongan itu, sehingga kelebihan di satu bagian menutup kekurangan di bagian lain. Hasilnya biasanya lebih dekat ke nilai sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik tengah setiap potongan, lalu hitung jumlahnya, kemudian bandingkan dengan jumlah kiri dan kanan, misalnya y = x² dengan n = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² di [0, 1] dengan n = 4, jumlah tengah sekitar 0,328125, jauh lebih dekat ke 1/3 daripada kedua jumlah lainnya. Latihan: hitung jumlah tengah untuk n = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum memberi taksiran galat; batas galat dibahas pada Bab 15 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi dasar aturan titik tengah pada Bab 15. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.2 jumlah tengah. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah tengah selalu tepat, sehingga tidak ada pemeriksaan tambahan yang dilakukan.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang berubah arah di dalam selang</h3></summary>

  <p><strong>Catatan:</strong> Fungsi yang berubah arah di dalam selang tidak memiliki satu ujung yang selalu memberi taksiran bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah selang ketika fungsinya berubah arah, lalu menyusun jumlah Riemann pada setiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik balik sebagai titik pemecah</li>
    <li>Penjumlahan hasil kedua bagian</li>
    <li>Contoh fungsi yang naik lalu turun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang berubah arah di dalam selang tidak memiliki satu ujung yang selalu memberi taksiran bawah. Selangnya dipecah di titik balik, lalu setiap bagian dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik baliknya, lalu pecah selang di titik itu, kemudian jumlahkan hasil kedua bagian, misalnya fungsi yang naik lalu turun pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = (x − 1)² pada [0, 2] dengan Δx = 1, jumlah kiri pada [0, 1] bernilai 1 (taksiran atas) dan pada [1, 2] bernilai 0 (taksiran bawah). Latihan: hitung jumlah kiri dan kanan dengan Δx = 0,5 untuk f(x) = |x − 1| pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan banyak titik balik; fungsi semacam itu dipecah dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 12. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1 fungsi berubah arah. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu jenis jumlah untuk seluruh selang yang berubah arah, sehingga pengapitan luas tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Memilih banyak potongan untuk ketelitian yang ditargetkan</h3></summary>

  <p><strong>Catatan:</strong> Ketelitian taksiran diperiksa dengan membandingkan dua banyak potongan berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan banyak potongan yang diperlukan untuk mencapai ketelitian tertentu, lalu memeriksanya dengan selisih dua taksiran berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua taksiran berurutan sebagai ukuran ketelitian</li>
    <li>Penggandaan potongan dan penyusutan selisih</li>
    <li>Contoh ketelitian 0,01 pada y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian taksiran diperiksa dengan membandingkan dua banyak potongan berurutan. Bila selisihnya sudah di bawah target, taksiran itu memadai untuk keperluan praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung taksiran untuk n dan 2n, lalu hitung selisihnya, kemudian gandakan lagi bila belum mencapai target, misalnya n = 8 dan n = 16 pada x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² di [0, 1] selisih jumlah tengah antara n = 4 dan n = 8 sudah di bawah 0,01. Latihan: tentukan selisih antara n = 8 dan n = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi batas galat yang dijamin; batas itu dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi pratinjau bab integrasi numerik. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.1 pemilihan banyak potongan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan banyak potongan tanpa menghitung selisih, sehingga ketelitiannya tidak pernah diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Definisi Integral Tentu melalui Batas Jumlah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan integral tentu sebagai batas jumlah Riemann ketika banyak potongan menuju tak hingga. Definisi itu menjadi rujukan seluruh perhitungan pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Definisi batas jumlah dan notasi integral tentu</h3></summary>

  <p><strong>Catatan:</strong> Integral tentu dari a sampai b adalah batas jumlah Riemann ketika banyak potongan menuju tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan integral tentu sebagai batas jumlah Riemann, lalu membaca setiap bagian lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas n menuju tak hingga atas jumlah Riemann</li>
    <li>Batas bawah a, batas atas b, dan integran f(x) dx</li>
    <li>Contoh penulisan batas untuk y = x² pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu dari a sampai b adalah batas jumlah Riemann ketika banyak potongan menuju tak hingga. Lambangnya memuat batas bawah, batas atas, integran, dan diferensial yang menandai peubah integrasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan selang dan integran, lalu tuliskan jumlah Riemannnya, kemudian ambil batasnya, misalnya x² pada [0, 1] memberi batas 1/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas jumlah Riemann x² pada [0, 1] adalah 1/3, dan nilai itu ditulis ∫₀¹ x² dx = 1/3. Latihan: tuliskan integral tentu x³ pada [0, 2] dalam notasi itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat keterintegralan secara formal; syarat itu disebutkan pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi definisi pokok seluruh buku. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 definisi integral tentu. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas jumlah tanpa menyebut batas bawah dan batas atas, sehingga integralnya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah Riemann sebagai hampiran dan batas sebagai nilai</h3></summary>

  <p><strong>Catatan:</strong> Jumlah Riemann dengan n berhingga masih bergantung pada pilihan titik sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jumlah Riemann berhingga dari integral tentu, lalu menunjukkan hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah berhingga bergantung pada n dan titik sampel</li>
    <li>Batasnya tidak lagi bergantung pada pilihan titik sampel</li>
    <li>Contoh jumlah kiri yang menuju 1/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah Riemann dengan n berhingga masih bergantung pada pilihan titik sampel. Batasnya tidak lagi bergantung pada pilihan itu, selama fungsinya terintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jumlah untuk beberapa n, lalu amati arah nilainya, kemudian bandingkan dengan batasnya, misalnya jumlah kiri x² menuju 1/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah kiri x² pada [0, 1] bernilai 0,21875; 0,2734; 0,3027 untuk n = 4, 8, 16 dan menuju 1/3. Latihan: hitung jumlah kiri untuk n = 32 dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketidakbergantungan pada titik sampel; hal itu dinyatakan sebagai sifat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi dasar sifat pada Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 batas jumlah. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu jumlah Riemann berhingga sudah sama dengan integral tentu, sehingga nilai n diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi yang terintegralkan dan yang tidak</h3></summary>

  <p><strong>Catatan:</strong> Fungsi kontinu pada selang tertutup selalu terintegralkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan ciri fungsi yang terintegralkan pada selang tertutup, lalu memberi contoh yang gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan sebagai syarat cukup</li>
    <li>Fungsi terbatas dengan banyak loncatan terhingga</li>
    <li>Contoh fungsi dengan loncatan dan fungsi tak terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kontinu pada selang tertutup selalu terintegralkan. Fungsi terbatas dengan banyak loncatan terhingga juga terintegralkan, sedangkan fungsi tak terbatas tidak termasuk cakupan definisi ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan atau banyaknya loncatan, lalu periksa keterbatasan, kemudian simpulkan, misalnya fungsi tangga tetap terintegralkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tangga bernilai 0 pada [0; 0,5) dan 1 pada [0,5; 1] terintegralkan dengan nilai 0,5, sedangkan 1/x tidak terbatas di 0. Latihan: tentukan nilai integral fungsi bernilai 2 pada [0, 3] kecuali f(1) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral fungsi tak terbatas; bentuk itu menjadi bahan Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi batas kejujuran definisi. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 keterintegralan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi terintegralkan, sehingga fungsi tak terbatas dipaksa masuk ke definisi.</p>

  </details>

  <details>
  <summary><h3>D. Nilai integral tentu sebagai bilangan bertanda</h3></summary>

  <p><strong>Catatan:</strong> Integral tentu menjumlahkan tinggi fungsi yang bertanda, sehingga bagian di bawah sumbu x mengurangi hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa integral tentu dapat bernilai negatif, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas di bawah sumbu x dihitung negatif</li>
    <li>Tafsiran bertanda, bukan luas geometri</li>
    <li>Contoh ∫₀^{2π} sin x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu menjumlahkan tinggi fungsi yang bertanda, sehingga bagian di bawah sumbu x mengurangi hasil. Nilainya karena itu bukan luas geometri, melainkan luas bertanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bagian yang berada di bawah sumbu x, lalu jumlahkan dengan tandanya, kemudian tafsirkan hasilnya, misalnya sin x pada satu periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀^{2π} sin x dx = 0 karena bagian positif dan negatif sama besar. Latihan: tentukan ∫₀^π sin x dx dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas geometri; cara menghitungnya menjadi bahan Buku 13 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bekal tafsiran Bab 4 dan Bab 9. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.3 luas bertanda. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral tentu selalu positif karena dianggap luas, sehingga tanda hasilnya diabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: integral dengan batas terbalik dan batas sama</h3></summary>

  <p><strong>Catatan:</strong> Bila kedua batas sama, lebar selangnya nol sehingga jumlahnya nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan nilai integral untuk batas terbalik dan batas sama dari definisi jumlah, lalu memakainya sebagai sifat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sama menghasilkan nol</li>
    <li>Batas terbalik mengubah tanda</li>
    <li>Contoh ∫₀¹ x dx dan ∫₁⁰ x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua batas sama, lebar selangnya nol sehingga jumlahnya nol. Bila batasnya ditukar, lebar potongan menjadi negatif sehingga tandanya berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kedua batasnya, lalu tentukan tandanya, kemudian hitung nilainya, misalnya ∫₁⁰ x dx = −½.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x dx = ½, sedangkan ∫₁⁰ x dx = −½ dan ∫₁¹ x dx = 0. Latihan: tentukan ∫₂² x³ dx tanpa menghitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian formal kedua sifat itu; keduanya diturunkan dari definisi jumlah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi sifat pertama pada Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 sifat batas terbalik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif pada integral berbatas terbalik karena dianggap luas, sehingga hasilnya salah tanda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Integral Tentu dan Tafsir Luas Bertanda</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun sifat-sifat integral tentu yang dipakai terus-menerus, lalu menafsirkan hasilnya sebagai luas bertanda. Setiap sifat diturunkan dari definisi jumlah, bukan dihafal.</p>

  <details>
  <summary><h3>A. Linearitas integral tentu</h3></summary>

  <p><strong>Catatan:</strong> Integral tentu bersifat linear karena jumlah Riemann juga linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat penjumlahan dan pengeluaran konstanta pada integral tentu, lalu memeriksanya pada contoh kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral jumlah sebagai jumlah integral</li>
    <li>Konstanta boleh keluar dari integral tentu</li>
    <li>Contoh ∫₀¹ (3x² + 2x) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu bersifat linear karena jumlah Riemann juga linear. Penjumlahan fungsi menjadi penjumlahan integral, dan konstanta dapat dikeluarkan tanpa mengubah nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah integran menjadi suku, lalu hitung setiap integral, kemudian jumlahkan hasilnya, misalnya 3x² + 2x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ (3x² + 2x) dx = 1 + 1 = 2. Latihan: hitung ∫₀² (x + 1) dx dengan sifat linearitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas linearitas pada hasil kali; sifat itu tidak berlaku dan diuji pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab A dan menjadi alat hitung utama bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 sifat linearitas. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor yang memuat peubah dari integral, sehingga hasilnya bukan lagi integral yang setara.</p>

  </details>

  <details>
  <summary><h3>B. Penjumlahan selang dan pemecahan batas</h3></summary>

  <p><strong>Catatan:</strong> Integral pada sebuah selang dapat dipecah di titik mana pun, karena jumlah luas pada dua bagian sama dengan luas keseluruhan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah integral pada satu titik dalam selang, lalu menyusun kembali hasilnya dari dua bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ∫ₐᵇ = ∫ₐᶜ + ∫꜀ᵇ</li>
    <li>Berlaku juga bila c berada di luar [a, b]</li>
    <li>Contoh ∫₀² x dx yang dipecah di x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral pada sebuah selang dapat dipecah di titik mana pun, karena jumlah luas pada dua bagian sama dengan luas keseluruhan. Sifat ini berlaku juga bila titik pemecahnya di luar selang, dengan tanda yang menyesuaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik pemecah, lalu hitung kedua bagian, kemudian jumlahkan, misalnya ∫₀² x dx dipecah di 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀² x dx = ∫₀¹ x dx + ∫₁² x dx = ½ + 1,5 = 2. Latihan: pecah ∫₀³ x² dx di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan di luar selang secara rinci; tandanya mengikuti sifat batas terbalik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab E dan menjadi dasar penanganan integran sepotong. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.3 sifat penjumlahan selang. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua bagian dengan tanda yang sama padahal salah satu batasnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan integral dan penaksiran kasar</h3></summary>

  <p><strong>Catatan:</strong> Bila integran pertama tidak lebih kecil dari integran kedua di seluruh selang, integralnya juga tidak lebih kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua integral berdasarkan perbandingan integrannya, lalu memakai perbandingan itu untuk menaksir nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran lebih besar menghasilkan integral lebih besar</li>
    <li>Penaksiran melalui batas atas dan bawah integran</li>
    <li>Contoh penaksiran ∫₀¹ x² dx antara 0 dan 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila integran pertama tidak lebih kecil dari integran kedua di seluruh selang, integralnya juga tidak lebih kecil. Sifat ini memberi penaksiran murah tanpa menghitung nilai tepatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas atas dan bawah integran, lalu integralkan batas itu, kemudian apit nilai integralnya, misalnya x² di antara 0 dan x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena 0 ≤ x² ≤ x pada [0, 1], maka 0 ≤ ∫₀¹ x² dx ≤ ½. Latihan: apit ∫₀¹ sin x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran yang lebih tajam; batas galat numerik dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab D dan menjadi bekal pemeriksaan hasil. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 sifat perbandingan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah pertidaksamaan, sehingga penaksiran yang diperoleh tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Luas bertanda dan pemisahan bagian positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Integral tentu memberi luas bertanda, sedangkan luas geometri menghitung semua bagian sebagai positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian positif dan negatif sebuah integral, lalu menghitung luas geometri daerahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral menjumlahkan luas bertanda</li>
    <li>Luas geometri sebagai jumlah nilai mutlak bagian</li>
    <li>Contoh y = x pada [−1, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu memberi luas bertanda, sedangkan luas geometri menghitung semua bagian sebagai positif. Pemisahan selang di titik nol fungsi menghubungkan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik nol fungsi, lalu hitung integral setiap bagian, kemudian jumlahkan nilai mutlaknya, misalnya y = x pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₋₁¹ x dx = 0, tetapi luas geometri daerahnya 1. Latihan: hitung luas geometri y = x² − 1 pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas antara dua kurva; bentuk itu menjadi bahan Buku 13 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab D dan menjadi jembatan ke Buku 13. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 luas bertanda. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan luas geometri sama dengan nilai integral, padahal keduanya hanya sama bila fungsi tak negatif.</p>

  </details>

  <details>
  <summary><h3>E. Sifat yang tidak berlaku pada hasil kali</h3></summary>

  <p><strong>Catatan:</strong> Sifat linearitas hanya menjamin perlakuan terhadap jumlah dan konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan melalui contoh bahwa integral hasil kali bukan hasil kali integral, lalu menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyangkalan aturan keliru pada hasil kali</li>
    <li>Contoh angka yang membuktikan penyangkalan</li>
    <li>Contoh ∫₀¹ x · x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat linearitas hanya menjamin perlakuan terhadap jumlah dan konstanta. Pada hasil kali fungsi, integralnya tidak dapat dipecah menjadi hasil kali integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral hasil kali secara langsung, lalu hitung hasil kali kedua integralnya, kemudian bandingkan, misalnya x · x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x · x dx = 1/3, sedangkan (∫₀¹ x dx)² = 1/4, sehingga keduanya tidak sama. Latihan: bandingkan ∫₀¹ x(1 − x) dx dengan hasil kali kedua integralnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cara menghitung integral hasil kali yang sulit; tekniknya ada pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menegaskan batas sifat linearitas. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 batas sifat linearitas. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat hasil kali karena bentuknya menyerupai linearitas, sehingga hasilnya salah tanpa terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Penaksiran Nilai Integral dan Sifat Perbandingan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penaksiran integral tanpa menghitungnya. Kemampuan ini dipakai untuk memeriksa hasil, membandingkan dua pilihan, dan menilai kewajaran jawaban.</p>

  <details>
  <summary><h3>A. Batas bawah dan atas dari batas integran</h3></summary>

  <p><strong>Catatan:</strong> Nilai integral terletak di antara hasil kali nilai terkecil integran dengan panjang selang dan hasil kali nilai terbesarnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas nilai integral dari nilai terkecil dan terbesar integran pada selang, lalu memeriksa hasil hitungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus apitan: m(b − a) ≤ ∫ ≤ M(b − a)</li>
    <li>Penentuan m dan M pada selang tertutup</li>
    <li>Contoh apitan ∫₀² x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai integral terletak di antara hasil kali nilai terkecil integran dengan panjang selang dan hasil kali nilai terbesarnya. Apitan ini murah dan cukup untuk memeriksa kewajaran hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai terkecil dan terbesar integran, lalu kalikan dengan panjang selang, kemudian apit nilai integralnya, misalnya x² pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2] berlaku 0 ≤ x² ≤ 4 sehingga 0 ≤ ∫₀² x² dx ≤ 8, sedangkan nilai tepatnya 8/3. Latihan: apit ∫₀¹ (x + 1)² dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas apitan yang lebih tajam; batas galat numerik dibahas pada Bab 15 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab C dan menjadi pemeriksaan pertama bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 sifat penaksiran. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai integran di salah satu ujung saja sebagai batas, padahal nilai terbesar mungkin di tengah.</p>

  </details>

  <details>
  <summary><h3>B. Memakai fungsi pembanding yang lebih sederhana</h3></summary>

  <p><strong>Catatan:</strong> Fungsi pembanding yang lebih sederhana memberi nilai integral yang mudah dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti integran dengan fungsi pembanding yang lebih sederhana, lalu memindahkan hasil perbandingan ke integral aslinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dengan fungsi yang integralnya diketahui</li>
    <li>Arah pertidaksamaan yang harus dijaga</li>
    <li>Contoh ∫₀¹ x³ dx dibandingkan dengan ∫₀¹ x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembanding yang lebih sederhana memberi nilai integral yang mudah dihitung. Perbandingan nilai integralnya diwarisi dari perbandingan integrannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih fungsi pembanding, lalu pastikan arah pertidaksamaannya, kemudian pindahkan ke integral, misalnya x³ ≤ x² pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena x³ ≤ x² pada [0, 1], maka ∫₀¹ x³ dx ≤ ∫₀¹ x² dx = 1/3. Latihan: bandingkan ∫₀¹ √x dx dengan ∫₀¹ 1 dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan yang berbalik di tengah selang; fungsi semacam itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 4 Subbab C. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 fungsi pembanding. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik pertidaksamaan pada sebagian selang, sehingga kesimpulan perbandingannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir integral dari data terbatas</h3></summary>

  <p><strong>Catatan:</strong> Data terbatas hanya memberi informasi pada titik-titik tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir integral ketika integran hanya diketahui di beberapa titik, lalu menyebutkan batas ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksiran dari beberapa nilai fungsi</li>
    <li>Kombinasi jumlah kiri, kanan, dan tengah</li>
    <li>Contoh penaksiran dari tabel lima titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data terbatas hanya memberi informasi pada titik-titik tertentu. Penaksiran memakai data itu tetap berguna, asalkan ketelitiannya dinyatakan jujur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jumlah kiri dan kanan dari data, lalu hitung jumlah tengahnya bila memungkinkan, kemudian apit hasilnya, misalnya tabel dengan lima titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari data f(x) = 1; 1,5; 2; 2,5; 3 pada x = 0; 0,25; 0,5; 0,75; 1 (Δx = 0,25), jumlah kiri = 0,25·(1 + 1,5 + 2 + 2,5) = 1,75 dan jumlah kanan = 0,25·(1,5 + 2 + 2,5 + 3) = 2,25 mengapit nilai eksak 2. Latihan: taksir integral untuk data f(x) = 2, 4, 6, 4, 2 pada x = 0, 1, 2, 3, 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran melalui pencocokan kurva; metode itu menjadi bahan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi latihan membaca data. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.2 penaksiran dari data. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka taksiran tanpa menyebut rentang ketelitiannya, sehingga pembaca mengira hasilnya tepat.</p>

  </details>

  <details>
  <summary><h3>D. Penaksiran melalui simetri dan periode</h3></summary>

  <p><strong>Catatan:</strong> Simetri mengubah nilai integral tanpa perlu menghitung antiturunannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri atau periode integran untuk mempersingkat penaksiran, lalu menjelaskan syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran ganjil pada selang simetris bernilai nol</li>
    <li>Integran periodik berulang pada setiap selang sepanjang periode p</li>
    <li>Contoh ∫₋₂² x/(x² + 1) dx dan ∫₀^{10π} |sin x| dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri dan keperiodikan mengubah nilai integral tanpa perlu menghitung antiturunannya secara penuh. Untuk fungsi periodik dengan periode p, berlaku ∫_a^{a+p} f(x) dx = ∫₀^p f(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa paritas integran pada selang simetris atau kenali periode p pada selang panjang, lalu sederhanakan menjadi nol atau kelipatan integral satu periode, misalnya x/(x² + 1) pada [−2, 2] dan |sin x| pada [0, 10π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₋₂² x/(x² + 1) dx = 0 (fungsi ganjil pada selang simetris), sedangkan karena |sin x| berperiode π dengan ∫₀^π |sin x| dx = 2, maka ∫₀^{10π} |sin x| dx = 10 · 2 = 20. Latihan: gunakan keperiodikan untuk menghitung ∫₀^{6π} |cos x| dx dari nilai ∫₀^π |cos x| dx = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap titik selain nol; bentuk itu memerlukan penggeseran lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab B dan menjadi bekal Bab 11. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 sifat integral tentu dan simetri. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat ganjil pada selang yang tidak simetris, sehingga hasil nolnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penaksiran yang terlalu longgar</h3></summary>

  <p><strong>Catatan:</strong> Apitan yang terlalu lebar tidak memberi informasi yang berguna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan sebuah penaksiran tidak berguna, lalu memilih cara penaksiran yang lebih tajam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apitan lebar yang tidak menyimpulkan apa pun</li>
    <li>Pemecahan selang untuk mempertajam apitan</li>
    <li>Contoh apitan pada fungsi yang berubah cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apitan yang terlalu lebar tidak memberi informasi yang berguna. Memecah selang menjadi beberapa bagian membuat apitan lebih tajam karena nilai terkecil dan terbesar dihitung per bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung apitan pada selang utuh, lalu pecah selang, kemudian jumlahkan apitan per bagian, misalnya fungsi yang naik cepat di dekat ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x² pada [0, 2], apitan pada selang utuh memberi 0 ≤ ∫₀² x² dx ≤ 8, sedangkan pemecahan menjadi [0, 1] dan [1, 2] menyempitkan apitan menjadi 1 ≤ ∫₀² x² dx ≤ 5 (nilai eksak 8/3). Latihan: pecah selang [0, 2] menjadi empat bagian sama lebar untuk mempersempit apitan f(x) = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik pemecah terbaik; pilihan itu bergantung pada bentuk fungsinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi alasan keberadaan integrasi numerik Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 apitan yang dipertajam. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima apitan yang rentangnya lebih lebar daripada hasil hitungnya, sehingga tidak ada yang diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Dasar Kalkulus Bagian Pertama: Fungsi Akumulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi yang nilainya berupa integral dengan batas atas berubah. Sifat turunannya menjadi jembatan antara integral dan turunan.</p>

  <details>
  <summary><h3>A. Fungsi akumulasi dan penulisannya</h3></summary>

  <p><strong>Catatan:</strong> Fungsi akumulasi mengukur banyaknya kuantitas yang terkumpul dari batas bawah sampai titik berjalan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi akumulasi dari sebuah integran, lalu menghitung nilainya di beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk F(x) = ∫ₐˣ f(t) dt</li>
    <li>Peubah boneka t dan batas bawah tetap a</li>
    <li>Contoh F(x) = ∫₀ˣ t² dt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi akumulasi mengukur banyaknya kuantitas yang terkumpul dari batas bawah sampai titik berjalan. Peubah di dalam integral hanya boneka, sehingga hasilnya bergantung pada batas atasnya saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas bawah dan integran, lalu hitung nilai di beberapa titik, kemudian gambarkan pertumbuhannya, misalnya ∫₀ˣ t² dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F(x) = ∫₀ˣ t² dt memberi F(0) = 0, F(1) = 1/3, dan F(2) = 8/3. Latihan: hitung F(3) untuk integran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi akumulasi yang batas bawahnya berubah; bentuk itu dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab A dan menjadi dasar seluruh bab. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 fungsi akumulasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x sebagai peubah boneka di dalam integral, sehingga batas dan integran bercampur dan hasilnya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi akumulasi sama dengan integrannya</h3></summary>

  <p><strong>Catatan:</strong> Turunan fungsi akumulasi terhadap batas atasnya sama dengan nilai integran di titik itu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi akumulasi, lalu menjelaskan mengapa hasilnya adalah integran itu sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema dasar bagian pertama</li>
    <li>Peran kekontinuan integran</li>
    <li>Contoh turunan ∫₀ˣ t² dt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan fungsi akumulasi terhadap batas atasnya sama dengan nilai integran di titik itu. Sifat ini berlaku bila integrannya kontinu pada selang yang dibicarakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan fungsi akumulasinya, lalu turunkan terhadap batas atasnya, kemudian periksa hasilnya, misalnya ∫₀ˣ t² dt berturunan x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila F(x) = ∫₀ˣ t² dt, maka F′(x) = x², sehingga F naik di semua x ≠ 0. Latihan: turunkan G(x) = ∫₁ˣ √t dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema secara formal; bukti lengkap menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi inti teorema dasar bagian pertama. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3 teorema dasar bagian pertama. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan integran terhadap x alih-alih menurunkan fungsi akumulasi, sehingga hasilnya tidak berkaitan.</p>

  </details>

  <details>
  <summary><h3>C. Membaca grafik fungsi akumulasi dari grafik integran</h3></summary>

  <p><strong>Catatan:</strong> Kemiringan grafik fungsi akumulasi sama dengan tinggi grafik integran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan bentuk grafik fungsi akumulasi dari grafik integrannya, lalu menandai titik stasionernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi integran sebagai kemiringan fungsi akumulasi</li>
    <li>Titik nol integran sebagai titik stasioner</li>
    <li>Contoh fungsi akumulasi dari integran yang berganti tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan grafik fungsi akumulasi sama dengan tinggi grafik integran. Karena itu, titik tempat integran bernilai nol menjadi titik stasioner fungsi akumulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca tanda integran, lalu tentukan arah fungsi akumulasi, kemudian tandai titik nolnya, misalnya integran yang positif lalu negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk integran f(t) = 2 − t pada [0, 4] (positif pada [0, 2) dan negatif pada (2, 4]), fungsi akumulasi F(x) = ∫₀ˣ (2 − t) dt = 2x − x²/2 naik dari F(0) = 0 ke puncak F(2) = 2 lalu turun ke F(4) = 0. Latihan: hitung nilai fungsi akumulasi F(x) = ∫₀ˣ (−2) dt pada x = 0, 1, 2, 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecekungan fungsi akumulasi; sifat itu muncul dari turunan kedua pada Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsiran kemiringan Buku 04 Bab 1. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.4 grafik fungsi akumulasi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca tinggi grafik fungsi akumulasi sama dengan tinggi integran, padahal yang sama adalah kemiringannya.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi akumulasi dengan integran yang tidak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Teorema dasar bagian pertama menuntut integran kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tempat teorema dasar tidak berlaku, lalu menjelaskan akibatnya pada grafik fungsi akumulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kekontinuan integran</li>
    <li>Titik loncatan sebagai titik yang perlu diperiksa terpisah</li>
    <li>Contoh integran fungsi tangga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema dasar bagian pertama menuntut integran kontinu. Pada titik loncatan, fungsi akumulasi tetap terdefinisi dan kontinu, tetapi tidak terturunkan di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan integran, lalu tandai titik loncatan, kemudian periksa turunan fungsi akumulasi di titik itu, misalnya integran fungsi tangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk integran tangga f(t) = 1 pada [0, 1) dan f(t) = 3 pada [1, 2], fungsi akumulasi F(x) = x pada [0, 1] dan F(x) = 3x − 2 pada [1, 2] tetap kontinu di x = 1 (F(1) = 1), tetapi memiliki sudut karena turunan kiri 1 ≠ turunan kanan 3. Latihan: tentukan F(x) = ∫₀ˣ f(t) dt dan titik sudutnya bila f(t) = 0 pada [0, 1) dan f(t) = 2 pada [1, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan titik tak terturunkan; hal itu ada pada Buku 04 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 12. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §6.4 fungsi akumulasi dan kekontinuan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada titik loncatan, sehingga fungsi akumulasi dilaporkan memiliki turunan di titik itu.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi akumulasi yang tidak dapat dihitung tertutup</h3></summary>

  <p><strong>Catatan:</strong> Fungsi akumulasi dapat didefinisikan untuk integran yang antiturunannya tidak tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa fungsi akumulasi tetap sah walaupun nilainya tidak dapat dihitung dengan fungsi dasar, lalu memakai teorema untuk menurunkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi akumulasi dari integran tanpa antiturunan elementer</li>
    <li>Penurunan tetap dapat dilakukan</li>
    <li>Contoh ∫₀ˣ e^{−t²} dt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi akumulasi dapat didefinisikan untuk integran yang antiturunannya tidak tertutup. Penurunannya tetap dapat dilakukan karena teorema dasar hanya menuntut kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan fungsi akumulasinya, lalu turunkan dengan teorema dasar, kemudian tafsirkan hasilnya, misalnya e^{−t²}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F(x) = ∫₀ˣ e^{−t²} dt mempunyai F′(x) = e^{−x²} walaupun F tidak memiliki bentuk tertutup. Latihan: turunkan ∫₀ˣ sin(t²) dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendekatan numerik fungsi semacam itu; bentuk itu menjadi bahan Bab 15 dan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menegaskan kekuatan teorema dasar. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 fungsi akumulasi tanpa bentuk tertutup. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi akumulasi tidak ada karena antiturunannya tidak tertutup, sehingga teorema tidak dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teorema Dasar Kalkulus Bagian Kedua: Penilaian melalui Antiturunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi cara menghitung integral tentu tanpa menjumlahkan potongan: cari antiturunan, lalu kurangkan nilainya di kedua batas. Cara inilah yang membuat integral tentu dapat dipakai sehari-hari.</p>

  <details>
  <summary><h3>A. Pernyataan teorema dan penilaian batas</h3></summary>

  <p><strong>Catatan:</strong> Bila F adalah antiturunan f pada selang yang memuat a dan b, nilai integral tentu sama dengan selisih nilai F di kedua batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral tentu melalui antiturunan dan pengurangan nilai di kedua batas, lalu memeriksa hasilnya dengan apitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus penilaian ∫ₐᵇ f = F(b) − F(a)</li>
    <li>Penulisan kurung siku pada batas</li>
    <li>Contoh ∫₀¹ x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila F adalah antiturunan f pada selang yang memuat a dan b, nilai integral tentu sama dengan selisih nilai F di kedua batas. Konstanta integrasi tidak memengaruhi hasil karena saling menghapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari antiturunannya, lalu hitung nilainya di batas atas dan bawah, kemudian kurangkan, misalnya x² menjadi x³/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x² dx = 1/3 − 0 = 1/3, dan hasilnya berada di dalam apitan 0 ≤ nilai ≤ 1. Latihan: hitung ∫₁² x² dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema; bukti lengkap menjadi bahan Buku 39 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab B dan Buku 09 Bab 4 dan menjadi alat hitung utama buku ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 teorema dasar bagian kedua. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta C pada hasil akhir integral tentu, sehingga nilainya tidak lagi berupa bilangan.</p>

  </details>

  <details>
  <summary><h3>B. Penilaian dengan tanda kurung siku dan urutan pengurangan</h3></summary>

  <p><strong>Catatan:</strong> Pengurangan dilakukan dengan urutan tetap, yaitu batas atas dikurangi batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan langkah penilaian secara lengkap, lalu menjelaskan akibat penukaran urutan pengurangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan: nilai di batas atas dikurangi nilai di batas bawah</li>
    <li>Penukaran urutan mengubah tanda hasil</li>
    <li>Contoh ∫₁³ (2x + 1) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan dilakukan dengan urutan tetap, yaitu batas atas dikurangi batas bawah. Penukaran urutan menghasilkan negatif dari nilai yang benar, sehingga mudah dikenali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan antiturunannya, lalu substitusi batas atas, kemudian kurangkan hasil batas bawah, misalnya 2x + 1 menjadi x² + x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₁³ (2x + 1) dx = (9 + 3) − (1 + 1) = 10. Latihan: hitung ∫₀² (3x² − 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian dengan batas yang memuat parameter; bentuk itu dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi latihan ketelitian. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.3 penilaian batas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan nilai batas atas dengan batas bawah secara tertukar, sehingga hasilnya negatif tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>C. Memilih antiturunan yang paling sederhana</h3></summary>

  <p><strong>Catatan:</strong> Setiap antiturunan memberi hasil yang sama pada penilaian batas, karena konstanta muncul di kedua nilai lalu saling menghapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antiturunan tanpa konstanta, lalu menjelaskan mengapa pilihan itu tidak mengubah hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta saling menghapus pada selisih</li>
    <li>Pemilihan bentuk antiturunan yang paling mudah</li>
    <li>Contoh dua antiturunan berbeda pada ∫₀² 3x² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap antiturunan memberi hasil yang sama pada penilaian batas, karena konstanta muncul di kedua nilai lalu saling menghapus. Karena itu, antiturunan dengan konstanta nol selalu cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari antiturunan tanpa konstanta, lalu nilai di kedua batas, kemudian periksa hasilnya dengan antiturunan lain, misalnya x³ dan x³ + 7 pada 3x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀² 3x² dx = 8, baik memakai x³ maupun x³ + 7. Latihan: hitung ∫₁² 4x³ dx dengan dua antiturunan berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang berbeda bentuk; kesetaraan bentuk sudah dibahas pada Buku 09 Bab 16 Subbab F.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Buku 09 Bab 16 dan menjadi penyederhanaan kerja. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.4 penilaian dengan antiturunan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa konstanta ke dalam penilaian lalu salah menghitung selisihnya, padahal konstanta itu selalu menghapus.</p>

  </details>

  <details>
  <summary><h3>D. Menilai integral yang memerlukan penulisan ulang lebih dahulu</h3></summary>

  <p><strong>Catatan:</strong> Sebagian integran belum siap dinilai karena bentuknya belum termasuk bentuk dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan integran sebelum mencari antiturunannya, lalu menilai hasilnya pada batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ulang bentuk akar dan pecahan</li>
    <li>Pemecahan suku sebelum penilaian</li>
    <li>Contoh ∫₁⁴ (√x + 1/x) dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran belum siap dinilai karena bentuknya belum termasuk bentuk dasar. Penulisan ulang lebih dahulu membuat antiturunannya tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sederhanakan integran, lalu cari antiturunan, kemudian nilai di kedua batas, misalnya √x menjadi x^{1/2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₁⁴ (√x + 1/x) dx = (16/3 − 2/3) + (ln 4 − 0) = 14/3 + ln 4. Latihan: hitung ∫₁⁴ (x + √x) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang memerlukan teknik lanjut; bentuk itu menjadi bahan Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Buku 09 Bab 14 dan menjadi latihan terpadu. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 penilaian setelah penyederhanaan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai batas sebelum integran disederhanakan, sehingga antiturunannya sulit ditemukan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penilaian yang melintasi titik tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Teorema dasar menuntut antiturunan yang kontinu pada seluruh selang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integral yang melintasi titik tak kontinu, lalu menyatakan bahwa teorema dasar tidak dapat langsung dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat antiturunan kontinu pada selang tertutup</li>
    <li>Contoh 1/x² pada [−1, 1]</li>
    <li>Tindakan: pecah selang atau tandai sebagai tak wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema dasar menuntut antiturunan yang kontinu pada seluruh selang. Bila selangnya melintasi titik tak kontinu, penilaian langsung memberi hasil yang menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan integran pada selang, lalu pecah selang bila perlu, kemudian nilai setiap bagian, misalnya 1/x² pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penilaian langsung 1/x² pada [−1, 1] memberi −2, padahal integrannya positif sehingga hasilnya tidak mungkin. Latihan: jelaskan mengapa hasil itu salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai integral tak wajar; bentuk itu menjadi bahan Buku 12 Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menjadi peringatan paling penting pada buku ini. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3 syarat teorema dasar. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema pada selang yang memuat titik tak kontinu, sehingga hasilnya bertanda salah tanpa disadari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Turunan Integral dengan Batas Bervariabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas teorema dasar bagian pertama ke batas yang berupa fungsi. Aturan rantai masuk ke dalam integral, dan hasilnya menjadi alat penting pada penurunan fungsi akumulasi yang rumit.</p>

  <details>
  <summary><h3>A. Batas atas berupa fungsi dan aturan rantai</h3></summary>

  <p><strong>Catatan:</strong> Bila batas atasnya berupa fungsi, turunan integral sama dengan nilai integran di batas itu dikali turunan batasnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan integral dengan batas atas fungsi, lalu menuliskan hasilnya secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus turunan ∫ₐ^{g(x)} f(t) dt</li>
    <li>Faktor turunan batas g′(x)</li>
    <li>Contoh turunan ∫₀^{x²} t³ dt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila batas atasnya berupa fungsi, turunan integral sama dengan nilai integran di batas itu dikali turunan batasnya. Faktor kedua berasal dari aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan integran di titik batas, lalu kalikan dengan turunan batasnya, kemudian sederhanakan, misalnya ∫₀^{x²} t³ dt berturunan 2x(x²)³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ∫₀^{x²} t³ dt adalah 2x⁷. Latihan: turunkan ∫₁^{x³} √t dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti aturan ini; bukti menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab B dan aturan rantai Buku 04 Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 turunan integral dengan batas bervariabel. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan integran terhadap x alih-alih mengevaluasinya di batas, sehingga hasilnya tidak berkaitan.</p>

  </details>

  <details>
  <summary><h3>B. Batas bawah yang juga bervariabel</h3></summary>

  <p><strong>Catatan:</strong> Bila kedua batas bervariabel, turunannya adalah nilai integran di batas atas dikali turunan batas atas dikurangi nilai integran di batas bawah dikali turunan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan integral dengan kedua batas bervariabel, lalu menjelaskan asal tanda negatif pada suku kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dua batas bervariabel</li>
    <li>Tanda negatif dari sifat batas terbalik</li>
    <li>Contoh turunan ∫_{x}^{x²} t² dt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua batas bervariabel, turunannya adalah nilai integran di batas atas dikali turunan batas atas dikurangi nilai integran di batas bawah dikali turunan batas bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah menjadi dua suku, lalu beri tanda negatif pada suku batas bawah, kemudian sederhanakan, misalnya ∫_{x}^{x²} t² dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ∫_{x}^{x²} t² dt adalah 2x(x²)² − x² = 2x⁵ − x². Latihan: turunkan ∫_{2x}^{3x} t dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang berupa hasil kali fungsi; pola yang sama berlaku dengan aturan rantai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 4 Subbab B. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §6.4 dua batas bervariabel. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua suku tanpa tanda negatif, sehingga hasilnya terlalu besar pada suku batas bawah.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan turunan integral dengan persamaan</h3></summary>

  <p><strong>Catatan:</strong> Turunan integral sering muncul di dalam persamaan yang harus diselesaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan yang memuat turunan integral, lalu menyelesaikannya untuk besaran yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan integral sebagai salah satu suku persamaan</li>
    <li>Penyelesaian untuk titik yang memenuhi</li>
    <li>Contoh F′(x) = 0 dengan F berupa fungsi akumulasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan integral sering muncul di dalam persamaan yang harus diselesaikan. Setelah diturunkan, persamaan itu menjadi persamaan aljabar biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan integralnya, lalu susun persamaannya, kemudian selesaikan, misalnya F′(x) = 0 pada ∫₁ˣ (t − 2) dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila F(x) = ∫₁ˣ (t − 2) dt, maka F′(x) = x − 2 sehingga titik stasionernya x = 2. Latihan: cari titik stasioner ∫₀ˣ (t² − 4) dt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan titik stasioner; hal itu menjadi bahan Buku 05 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penerapan pertama bab ini. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.4 persamaan dengan fungsi akumulasi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persamaan sebelum menurunkan integralnya, sehingga peubahnya tercampur di dalam integral.</p>

  </details>

  <details>
  <summary><h3>D. Sifat kemonotonan fungsi akumulasi</h3></summary>

  <p><strong>Catatan:</strong> Fungsi akumulasi naik ketika integrannya positif dan turun ketika integrannya negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang naik dan turun fungsi akumulasi dari tanda integrannya, lalu memeriksanya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda integran menentukan arah fungsi akumulasi</li>
    <li>Titik nol integran sebagai titik balik</li>
    <li>Contoh fungsi akumulasi dari integran kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi akumulasi naik ketika integrannya positif dan turun ketika integrannya negatif. Sifat ini dibaca langsung dari tanda integran tanpa menghitung antiturunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan tanda integran, lalu tentukan arah fungsi akumulasi, kemudian tandai titik baliknya, misalnya integran t² − 4 berganti tanda di ±2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi akumulasi dari t² − 4 naik di luar selang (−2, 2) dan turun di dalamnya. Latihan: tentukan selang naik fungsi akumulasi dari t − 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecekungan fungsi akumulasi; sifat itu mengikuti turunan kedua integran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bekal pemetaan grafik. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 kemonotonan fungsi akumulasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi akumulasi selalu naik karena integral dianggap luas, sehingga tanda integran diabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: batas yang memuat titik tak kontinu integran</h3></summary>

  <p><strong>Catatan:</strong> Batas yang melintasi titik loncatan membuat fungsi akumulasi memiliki sudut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan integral dengan batas yang melewati titik tak kontinu integrannya, lalu menyatakan batas keberlakuan teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang melintasi titik loncatan</li>
    <li>Fungsi akumulasi tetap kontinu tetapi tidak terturunkan</li>
    <li>Contoh integran fungsi tangga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas yang melintasi titik loncatan membuat fungsi akumulasi memiliki sudut. Turunannya tidak ada di titik itu, sehingga rumus turunan integral hanya berlaku di luar titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tak kontinu integrannya, lalu periksa letaknya terhadap batas, kemudian nyatakan batas keberlakuan hasilnya, misalnya integran tangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(t) = 1 pada [0, 2) dan f(t) = 4 pada [2, 5], turunan F(x) = ∫₀ˣ f(t) dt bernilai 1 pada (0, 2) dan 4 pada (2, 5), tetapi F′(2) tidak ada karena turunan kiri 1 ≠ turunan kanan 4. Latihan: tentukan F′(x) dan titik tempat F′(x) tidak ada untuk f(t) = 2 pada [0, 3) dan f(t) = −1 pada [3, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan titik tak terturunkan; hal itu ada pada Buku 04 Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menjadi peringatan bagi Bab 12. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3 batas keberlakuan turunan integral. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus turunan di titik loncatan, sehingga fungsi akumulasi dilaporkan terturunkan di titik itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teorema Perubahan Total dan Tafsiran Akumulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membaca integral sebagai jumlah perubahan kecil yang terkumpul. Tafsiran akumulasi inilah yang membuat integral dipakai pada laju, bukan hanya pada luas.</p>

  <details>
  <summary><h3>A. Perubahan total sebagai integral laju perubahan</h3></summary>

  <p><strong>Catatan:</strong> Perubahan total sebuah besaran sama dengan integral laju perubahannya pada selang yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan perubahan total sebuah besaran sebagai integral lajunya, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perubahan total: F(b) − F(a) = ∫ₐᵇ F′(x) dx</li>
    <li>Laju sebagai turunan besaran kumulatif</li>
    <li>Contoh perubahan suhu dari laju 4t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan total sebuah besaran sama dengan integral laju perubahannya pada selang yang sama. Sifat ini adalah bentuk lain teorema dasar bagian kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besarannya, lalu kenali lajunya, kemudian integrasikan laju pada selang, misalnya laju 4t memberi perubahan 2t².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila T′(t) = 4t derajat per menit, perubahan suhu dari t = 0 ke t = 3 adalah 18 derajat. Latihan: hitung perubahan bila T′(t) = 6t dari t = 1 ke t = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas besaran yang lajunya berganti tanda; tafsiran itu muncul pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab A dan menjadi pola bagi seluruh bab. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 teorema perubahan total. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan besarannya alih-alih lajunya, sehingga hasilnya bukan perubahan total.</p>

  </details>

  <details>
  <summary><h3>B. Akumulasi laju positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Akumulasi laju bertanda memberi perubahan bersih, sedangkan akumulasi nilai mutlaknya memberi banyaknya perubahan keseluruhan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian laju positif dan negatif, lalu menafsirkan hasil bersih dan hasil keseluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bersih sebagai jumlah bertanda</li>
    <li>Hasil keseluruhan sebagai jumlah nilai mutlak</li>
    <li>Contoh laju air masuk dan keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi laju bertanda memberi perubahan bersih, sedangkan akumulasi nilai mutlaknya memberi banyaknya perubahan keseluruhan. Keduanya menjawab pertanyaan yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bagian laju yang positif dan negatif, lalu hitung keduanya, kemudian tafsirkan hasilnya, misalnya air masuk dan keluar dari tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk laju +4 liter/menit selama 3 menit lalu −2 liter/menit selama 2 menit, perubahan bersihnya adalah 4·3 − 2·2 = 8 liter sedangkan perubahan keseluruhannya 12 + 4 = 16 liter. Latihan: hitung hasil bersih dan keseluruhan untuk laju 2 m/det selama 3 detik lalu −1 m/det selama 3 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model tangki yang lebih rumit; model semacam itu menjadi bahan Buku 35.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 3 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.1 akumulasi bertanda. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil bersih sama dengan hasil keseluruhan, sehingga banyaknya perubahan yang sebenarnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Akumulasi dari data laju yang terukur</h3></summary>

  <p><strong>Catatan:</strong> Data laju yang terukur pada beberapa waktu hanya memberi informasi terbatas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir akumulasi dari data laju pada beberapa waktu, lalu menyatakan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksiran akumulasi dari tabel laju</li>
    <li>Jumlah kiri dan kanan sebagai pengapit</li>
    <li>Contoh laju terukur setiap 2 menit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data laju yang terukur pada beberapa waktu hanya memberi informasi terbatas. Penaksiran akumulasi memakai potongan waktu, dan ketelitiannya dinyatakan melalui pengapit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun data laju, lalu hitung jumlah kiri dan kanan, kemudian apit nilai akumulasinya, misalnya laju terukur tiap 2 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila laju terukur 2, 3, dan 4 satuan pada t = 0, 2, 4, jumlah kiri 10 dan kanan 14 mengapit akumulasinya. Latihan: apit akumulasi untuk data empat titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran melalui pencocokan kurva; metode itu menjadi bahan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Bab 5 Subbab C. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.4 akumulasi dari data. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka taksiran tanpa pengapit, sehingga ketelitiannya tidak diketahui pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Satuan akumulasi dan pemeriksaannya</h3></summary>

  <p><strong>Catatan:</strong> Satuan hasil integral adalah hasil kali satuan integran dengan satuan peubah integrasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan satuan hasil integral dari satuan integran dan satuan peubahnya, lalu memeriksa kewajaran hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan hasil sebagai hasil kali satuan integran dan peubah</li>
    <li>Pemeriksaan kewajaran melalui perkiraan kasar</li>
    <li>Contoh laju liter per menit dengan waktu menit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil integral adalah hasil kali satuan integran dengan satuan peubah integrasinya. Pemeriksaan satuan menangkap banyak kesalahan sebelum angkanya diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan satuan integran, lalu kalikan dengan satuan peubah, kemudian cocokkan dengan besaran yang diminta, misalnya liter per menit dikali menit menghasilkan liter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran 3 liter per menit pada selang 5 menit menghasilkan akumulasi 15 liter. Latihan: tentukan satuan hasil integral laju meter per detik pada selang detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan berantai yang rumit; di sini satuan diperiksa melalui hasil kali satuan laju dan satuan peubah bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pemeriksaan wajib pada Bab 20. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4 satuan akumulasi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan sehingga hasil akumulasi dilaporkan dalam satuan laju, bukan satuan besaran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: laju yang tidak terukur pada seluruh selang</h3></summary>

  <p><strong>Catatan:</strong> Data yang tidak lengkap tidak dapat menghasilkan taksiran untuk bagian yang hilang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani data laju yang tidak lengkap, lalu menyatakan bagian yang tidak dapat ditaksir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tanpa data sebagai bagian yang tidak diketahui</li>
    <li>Pemisahan bagian yang terukur dan tidak terukur</li>
    <li>Contoh data yang hilang pada satu selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data yang tidak lengkap tidak dapat menghasilkan taksiran untuk bagian yang hilang. Bagian itu harus dinyatakan terpisah agar hasil keseluruhan tidak menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai selang yang memiliki data, lalu taksir bagian itu, kemudian nyatakan bagian lainnya tidak diketahui, misalnya data hilang antara t = 2 dan t = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila laju aliran terukur 4 liter/menit pada [0, 2] dan 6 liter/menit pada [4, 6] (data hilang pada [2, 4]), akumulasi yang dapat dihitung hanyalah 4·2 + 6·2 = 20 liter pada bagian terukur, sedangkan selang [2, 4] tidak dapat ditentukan. Latihan: hitung akumulasi bagian terukur dari data laju 3 m/det pada [0, 2] dan 5 m/det pada [3, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengisian celah melalui interpolasi; metode itu menjadi bahan Buku 08 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menjadi peringatan bagi studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 data laju yang tidak lengkap. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi celah dengan tebakan lalu melaporkan hasilnya seolah terukur, sehingga ketelitiannya menyesatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Substitusi pada Integral Tentu dan Penggantian Batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas satu kesalahan yang paling sering muncul pada integral tentu: batas yang tidak ikut berubah ketika peubahnya diganti. Dua rute yang sah dibandingkan, lalu dipilih menurut keperluan.</p>

  <details>
  <summary><h3>A. Dua rute yang sah pada integral tentu dengan substitusi</h3></summary>

  <p><strong>Catatan:</strong> Kedua rute sah karena keduanya menghitung bilangan yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan integral tentu melalui dua rute, yaitu mengganti batas atau kembali ke peubah asal, lalu menunjukkan bahwa hasilnya sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute satu: ganti batas, selesai dalam peubah baru</li>
    <li>Rute dua: kembali ke peubah asal, pakai batas asli</li>
    <li>Contoh ∫₀¹ 2x(x² + 1)³ dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua rute sah karena keduanya menghitung bilangan yang sama. Yang tidak sah adalah campuran keduanya, yaitu integran dalam peubah baru dengan batas dalam peubah asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih rute, lalu kerjakan sampai akhir tanpa berpindah rute, kemudian periksa hasilnya, misalnya u = x² + 1 pada 2x(x² + 1)³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ 2x(x² + 1)³ dx bernilai 15/4 melalui kedua rute. Latihan: kerjakan ∫₀² x(x² + 1)² dx melalui dua rute.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi yang memerlukan penyesuaian faktor; bentuk itu menjadi bahan Buku 11 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Buku 09 Bab 15 dan menjadi inti bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 substitusi pada integral tentu. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur kedua rute, sehingga lambang integral tidak lagi konsisten dan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Mengganti batas melalui peubah baru</h3></summary>

  <p><strong>Catatan:</strong> Batas lama dinyatakan dalam peubah asal, sehingga harus diubah ke peubah baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas baru dengan menyubstitusi batas lama ke peubah baru, lalu menilai hasilnya tanpa kembali ke x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas baru: u = g(a) dan u = g(b)</li>
    <li>Penilaian langsung dalam peubah baru</li>
    <li>Contoh batas baru pada u = x² + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas lama dinyatakan dalam peubah asal, sehingga harus diubah ke peubah baru. Setelah diubah, penilaian dilakukan sepenuhnya dalam peubah baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas baru, lalu integrasikan dalam peubah baru, kemudian nilai di batas baru itu, misalnya x dari 0 ke 1 menjadi u dari 1 ke 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada u = x² + 1, batas x = 0 dan x = 1 menjadi u = 1 dan u = 2. Latihan: tentukan batas baru untuk u = 3x + 1 pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas baru yang urutannya terbalik; keadaan itu sah dan tandanya menyesuaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi rute yang paling sering dipakai. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.1 penggantian batas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas baru tanpa menghitungnya, sehingga batas lama tetap dipakai pada peubah baru.</p>

  </details>

  <details>
  <summary><h3>C. Batas baru yang terbalik dan penanganan tandanya</h3></summary>

  <p><strong>Catatan:</strong> Substitusi yang menurun membuat batas atas baru lebih kecil daripada batas bawah baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani batas baru yang urutannya terbalik, lalu memilih antara membalik batas atau membiarkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas baru dapat menurun bila fungsi substitusinya menurun</li>
    <li>Pilihan: biarkan atau balik dengan tanda negatif</li>
    <li>Contoh u = 1 − x pada [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi yang menurun membuat batas atas baru lebih kecil daripada batas bawah baru. Kedua pilihan, yaitu membiarkan urutan itu atau membaliknya dengan tanda negatif, memberi hasil yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas baru, lalu periksa urutannya, kemudian pilih penanganan yang konsisten, misalnya u = 1 − x pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan u = 1 − x, batas x = 0 dan x = 1 menjadi u = 1 dan u = 0, dan integralnya dapat dihitung dengan urutan itu. Latihan: tangani batas baru untuk u = 2 − x pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi yang tidak monoton; bentuk itu memerlukan pemecahan selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Bab 3 Subbab E. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §5.3 batas baru terbalik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik batas tanpa menambahkan tanda negatif, sehingga hasilnya berlawanan tanda dengan yang benar.</p>

  </details>

  <details>
  <summary><h3>D. Memilih rute menurut bentuk soal</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan rute bergantung pada bentuk soal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rute yang lebih murah berdasarkan bentuk integran dan batasnya, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute kembali ke x cocok bila antiturunannya mudah ditulis dalam x</li>
    <li>Rute ganti batas cocok bila batasnya sederhana</li>
    <li>Contoh perbandingan pada dua soal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan rute bergantung pada bentuk soal. Rute ganti batas lebih cepat bila batas barunya sederhana, sedangkan rute kembali ke x lebih jelas bila antiturunannya mudah dinyatakan dalam peubah asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama perkirakan bentuk batas baru, lalu perkirakan bentuk antiturunannya, kemudian pilih rute yang lebih sedikit langkahnya, misalnya batas menjadi 0 dan 1 pada u = sin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫₀^{π/2} cos x · sin² x dx, substitusi u = sin x mengubah batas x = 0, π/2 menjadi u = 0, 1 sehingga langsung diperoleh ∫₀¹ u² du = [u³/3]₀¹ = 1/3 tanpa kembali ke peubah x. Latihan: pilih rute ganti batas untuk menghitung ∫₁² 2x√(x² − 1) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi patokan mutlak; pilihan bergantung pada kebiasaan pengerjanya juga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi latihan keputusan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 pemilihan rute. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rute yang lebih panjang pada soal dengan batas sederhana, sehingga pekerjaan bertambah tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: substitusi yang tidak sah pada seluruh selang</h3></summary>

  <p><strong>Catatan:</strong> Substitusi yang tidak dapat dibalik secara tunggal pada seluruh selang hanya sah pada bagian-bagiannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan substitusi yang hanya sah pada sebagian selang, lalu memecah integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pembalikan substitusi pada seluruh selang</li>
    <li>Pemecahan integral di titik perubahan</li>
    <li>Contoh substitusi yang menuntut tanda berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi yang tidak dapat dibalik secara tunggal pada seluruh selang hanya sah pada bagian-bagiannya. Integralnya dipecah di titik perubahan, lalu setiap bagian dihitung dengan tanda yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kemonotonan substitusi, lalu pecah selang bila perlu, kemudian hitung setiap bagian, misalnya substitusi yang memuat akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi u = x² pada [−1, 1] tidak dapat dibalik secara tunggal, sehingga selangnya dipecah di nol. Latihan: pecah selang untuk u = x² pada [−2, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas substitusi trigonometri; bentuk itu menjadi bahan Buku 11 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 18. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5 syarat substitusi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu tanda pembalikan untuk seluruh selang, sehingga hasil pada separuh selang salah tanda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Simetri, Fungsi Ganjil-Genap, dan Integran Bernilai Mutlak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai simetri untuk memotong pekerjaan, lalu menangani nilai mutlak yang menghapus sifat simetri. Keduanya menuntut pembacaan bentuk integran lebih dahulu.</p>

  <details>
  <summary><h3>A. Fungsi ganjil pada selang simetris</h3></summary>

  <p><strong>Catatan:</strong> Fungsi ganjil memiliki nilai berlawanan tanda pada titik yang berseberangan terhadap nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran ganjil dan selang simetris, lalu menyimpulkan integralnya nol tanpa menghitung antiturunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri fungsi ganjil: f(−x) = −f(x)</li>
    <li>Selang simetris terhadap nol</li>
    <li>Contoh ∫₋₂² x³ dx dan ∫₋π^π sin x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ganjil memiliki nilai berlawanan tanda pada titik yang berseberangan terhadap nol. Pada selang simetris, bagian positif dan negatifnya saling menghapus sehingga integralnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa paritas fungsinya, lalu periksa keseimbangan selangnya, kemudian simpulkan hasilnya, misalnya x³ pada [−2, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₋₂² x³ dx = 0 dan ∫₋π^π sin x dx = 0. Latihan: hitung ∫₋₃³ x⁵ dx tanpa antiturunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang ganjil hanya pada sebagian selang; fungsi semacam itu tidak memenuhi syarat simetri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab C dan menjadi pola bagi Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 integran ganjil. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat ganjil pada selang tidak simetris, sehingga hasil nolnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi genap dan penggandaan separuh selang</h3></summary>

  <p><strong>Catatan:</strong> Fungsi genap memiliki nilai sama pada titik yang berseberangan, sehingga kedua separuh selang memberi sumbangan sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat fungsi genap untuk menghitung integral pada selang simetris sebagai dua kali integral pada separuh selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri fungsi genap: f(−x) = f(x)</li>
    <li>Penggandaan integral pada [0, a]</li>
    <li>Contoh ∫₋₁¹ x² dx dan ∫₋₂² cos x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi genap memiliki nilai sama pada titik yang berseberangan, sehingga kedua separuh selang memberi sumbangan sama. Integralnya cukup dihitung pada separuh selang lalu digandakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa paritasnya, lalu hitung integral pada separuh selang, kemudian gandakan hasilnya, misalnya x² pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₋₁¹ x² dx = 2∫₀¹ x² dx = 2/3. Latihan: hitung ∫₋₂² x⁴ dx dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang bukan ganjil maupun genap; fungsi semacam itu dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pola penghematan kerja. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 integran genap. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan integral pada selang sembarang, padahal sifat itu hanya berlaku pada selang simetris.</p>

  </details>

  <details>
  <summary><h3>C. Nilai mutlak yang menghapus simetri</h3></summary>

  <p><strong>Catatan:</strong> Nilai mutlak mengubah tanda negatif menjadi positif, sehingga fungsi ganjil yang diberi nilai mutlak menjadi genap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan nilai mutlak membatalkan sifat ganjil, lalu memilih cara penanganan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>|f| menjadi genap bila f ganjil</li>
    <li>Akibat: integral |f| pada selang simetris tidak nol</li>
    <li>Contoh |x³| dan |sin x|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai mutlak mengubah tanda negatif menjadi positif, sehingga fungsi ganjil yang diberi nilai mutlak menjadi genap. Sifat ganjil tidak lagi dapat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama buka nilai mutlaknya, lalu tentukan paritas bentuk hasilnya, kemudian hitung integralnya, misalnya |x³| pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₋₁¹ x³ dx = 0, tetapi ∫₋₁¹ |x³| dx = 1/2. Latihan: hitung ∫₋π^π |sin x| dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai mutlak yang membungkus fungsi bertanda campuran; fungsi semacam itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Buku 09 Bab 12. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.3 nilai mutlak pada integral tentu. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral nol karena integrannya ganjil, padahal nilai mutlaknya membuatnya genap.</p>

  </details>

  <details>
  <summary><h3>D. Memakai simetri untuk memeriksa hasil</h3></summary>

  <p><strong>Catatan:</strong> Simetri memberi pemeriksaan murah: integran genap harus memberi hasil positif pada selang simetris, sedangkan integran ganjil harus memberi nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral dengan membandingkan nilai pada dua selang simetris, lalu menunjukkan ketidaksesuaian bila ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda hasil pada selang simetris</li>
    <li>Kesalahan yang tertangkap oleh pemeriksaan simetri</li>
    <li>Contoh pemeriksaan pada integran genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri memberi pemeriksaan murah: integran genap harus memberi hasil positif pada selang simetris, sedangkan integran ganjil harus memberi nol. Hasil yang menyimpang menandakan kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan paritas integran, lalu tentukan nilai yang seharusnya, kemudian bandingkan dengan hasil hitung, misalnya x² harus positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil negatif untuk ∫₋₂² x² dx pasti salah karena integrannya genap dan positif. Latihan: periksa hasil ∫₋₁¹ (x³ + x) dx yang dilaporkan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan pada integran yang tidak simetris; integran semacam itu diperiksa melalui apitan pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi pemeriksaan cepat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 pemeriksaan melalui simetri. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan paritas integran atau kesimetrisan selang saat memeriksa tanda hasil, sehingga hasil yang bertentangan dengan simetri tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: simetri terhadap titik selain nol</h3></summary>

  <p><strong>Catatan:</strong> Simetri dapat dipakai pada selang yang tidak berpusat di nol setelah peubahnya digeser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser peubah agar simetri terhadap titik lain dapat dipakai, lalu menghitung integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggeseran untuk memusatkan selang di nol</li>
    <li>Syarat simetri setelah penggeseran</li>
    <li>Contoh selang [2, 4] yang dipusatkan di x = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri dapat dipakai pada selang yang tidak berpusat di nol setelah peubahnya digeser. Setelah penggeseran, sifat ganjil dan genap berlaku seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik pusat selang, lalu geser peubahnya, kemudian periksa paritas bentuk hasilnya, misalnya selang [2, 4] dipusatkan di 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang [2, 4], peubah u = x − 3 memusatkan selang menjadi [−1, 1]. Latihan: pusatkan selang [5, 9] dan tentukan peubah barunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggeseran yang mengubah bentuk integran secara rumit; bentuk semacam itu dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menjadi latihan penggeseran. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 simetri setelah penggeseran. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat simetri pada selang yang belum dipusatkan, sehingga kesimpulannya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Integran Sepotong dan Titik Pemecah Selang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggarap integran yang rumusnya berganti di dalam selang. Integralnya dipecah di titik ganti, lalu setiap bagian dihitung dengan rumusnya sendiri.</p>

  <details>
  <summary><h3>A. Memecah integral di titik ganti rumus</h3></summary>

  <p><strong>Catatan:</strong> Integran sepotong memiliki rumus berbeda pada setiap bagian selang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah integral integran sepotong di titik ganti, lalu menghitung setiap bagian secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ganti sebagai batas pemecahan</li>
    <li>Penjumlahan hasil kedua bagian</li>
    <li>Contoh integran bernilai x lalu 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran sepotong memiliki rumus berbeda pada setiap bagian selang. Integralnya dipecah di titik ganti agar setiap bagian memakai rumus yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik ganti, lalu pecah integralnya, kemudian hitung setiap bagian, misalnya integran bernilai x pada [0, 1] dan 2x pada [1, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀² f(x) dx dengan f(x) = x pada [0, 1] dan 2x pada (1, 2] bernilai ½ + 3 = 3,5. Latihan: hitung integral serupa dengan f(x) = x² lalu 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran sepotong yang memiliki lebih dari dua bagian; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab B dan menjadi pola dasar bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 integran sepotong. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus untuk seluruh selang, sehingga bagian yang memakai rumus lain dihitung salah.</p>

  </details>

  <details>
  <summary><h3>B. Nilai mutlak sebagai integran sepotong</h3></summary>

  <p><strong>Catatan:</strong> Nilai mutlak setara dengan fungsi sepotong yang berganti tanda di titik nol fungsi dalamnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuka nilai mutlak menjadi rumus sepotong, lalu menghitung integralnya pada selang yang melintasi titik ganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik nol fungsi dalam sebagai titik ganti</li>
    <li>Pembukaan nilai mutlak pada dua atau tiga selang</li>
    <li>Contoh ∫₀³ |x − 1| dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai mutlak setara dengan fungsi sepotong yang berganti tanda di titik nol fungsi dalamnya. Setelah dibuka, integralnya dipecah dengan pola yang sama seperti Subbab A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik nol fungsi dalamnya, lalu buka nilai mutlaknya, kemudian pecah integralnya, misalnya |x − 1| berganti di x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀³ |x − 1| dx = ½ + 2 = 2,5. Latihan: hitung ∫₋₁² |x| dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai mutlak bertingkat; bentuk itu dibuka dari dalam ke luar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Buku 09 Bab 12. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 nilai mutlak pada integral tentu. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka nilai mutlak tanpa mencari titik nolnya, sehingga batas pemecahan salah.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi tangga dan penjumlahan bagian tetap</h3></summary>

  <p><strong>Catatan:</strong> Fungsi tangga tidak berubah di dalam setiap bagian, sehingga integralnya adalah jumlah luas persegi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral fungsi tangga sebagai jumlah luas persegi panjang, lalu memeriksanya dengan pemecahan selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tangga bernilai tetap per bagian</li>
    <li>Luas persegi panjang sebagai hasil kali nilai dan lebar</li>
    <li>Contoh fungsi tangga tiga nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tangga tidak berubah di dalam setiap bagian, sehingga integralnya adalah jumlah luas persegi panjang. Cara ini sama dengan pemecahan selang, tetapi lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai dan lebar setiap bagian, lalu hitung luasnya, kemudian jumlahkan, misalnya fungsi bernilai 1, 2, dan 3 pada tiga bagian sama lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi bernilai 1, 2, dan 3 pada tiga bagian selebar 1 memberi integral 6. Latihan: hitung integral fungsi tangga dengan lebar bagian berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi tangga dengan tak hingga banyak loncatan; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pemeriksaan silang. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.1 fungsi tangga. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai fungsi tanpa mengalikannya dengan lebar bagian, sehingga hasilnya bukan integral.</p>

  </details>

  <details>
  <summary><h3>D. Titik ganti yang berada di luar selang</h3></summary>

  <p><strong>Catatan:</strong> Bila titik ganti berada di luar selang integrasi, seluruh selang memakai satu rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bahwa titik ganti di luar selang tidak memerlukan pemecahan, lalu memilih rumus yang berlaku pada seluruh selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan letak titik ganti terhadap selang</li>
    <li>Satu rumus berlaku bila titik ganti di luar selang</li>
    <li>Contoh titik ganti di x = 5 pada selang [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila titik ganti berada di luar selang integrasi, seluruh selang memakai satu rumus. Pemecahan yang tidak perlu hanya menambah pekerjaan tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan letak titik ganti dengan batas selang, lalu pilih rumus yang berlaku, kemudian hitung tanpa memecah, misalnya titik ganti di x = 5 pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = 2x pada x < 5 dan f(x) = 10 pada x ≥ 5, integral pada [0, 2] (di sebelah kiri titik ganti x = 5) cukup memakai cabang pertama: ∫₀² 2x dx = [x²]₀² = 4. Latihan: tentukan cabang yang berlaku dan hitung ∫₃⁴ f(x) dx bila f(x) = x untuk x < 2 dan f(x) = 3x − 4 untuk x ≥ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik ganti yang tepat berimpit dengan batas; keadaan itu tetap memerlukan pemeriksaan rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi penghematan kerja. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 integran sepotong pada selang terbatas. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah integral di titik yang berada di luar selang, sehingga muncul batas yang tidak berurutan.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil integral sepotong</h3></summary>

  <p><strong>Catatan:</strong> Setiap bagian integral sepotong dapat diapit secara terpisah, sehingga hasil akhirnya mudah diperiksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral sepotong melalui apitan dan perbandingan bagian, lalu menunjukkan kekeliruan yang tertangkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apitan per bagian sebagai pemeriksaan</li>
    <li>Perbandingan besar sumbangan setiap bagian</li>
    <li>Contoh pemeriksaan pada integran nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bagian integral sepotong dapat diapit secara terpisah, sehingga hasil akhirnya mudah diperiksa. Cara ini menangkap kesalahan pada bagian yang sumbangannya kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama apit setiap bagian, lalu jumlahkan apitannya, kemudian bandingkan dengan hasil hitung, misalnya |2x − 1| pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫₀² |2x − 1| dx, bagian [0; 0,5] paling besar 0,5·1 = 0,5 dan bagian [0,5; 2] paling besar 1,5·3 = 4,5 sehingga hasil eksak 0,25 + 2,25 = 2,5 sesuai apitan [0; 5]. Latihan: apit ∫₀² f(x) dx untuk f bernilai x pada [0, 1) lalu x² pada [1, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas apitan yang lebih tajam per bagian; pemecahan lebih halus dapat dipakai bila perlu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menjadi penutup bab. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 pemeriksaan integral sepotong. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang berada di luar apitan, sehingga kesalahan pada salah satu bagian tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Membaca Integral dari Grafik Laju dan Grafik Turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan integral dari gambar, bukan dari rumus. Kemampuan ini dipakai ketika data datang sebagai grafik, dan ketika hasil hitung perlu diperiksa kewajarannya.</p>

  <details>
  <summary><h3>A. Luas bertanda pada grafik laju</h3></summary>

  <p><strong>Catatan:</strong> Grafik laju menampilkan laju sebagai tinggi terhadap waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perubahan bersih dari grafik laju dengan menghitung luas bertanda bagian di atas dan di bawah sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian di atas sumbu menambah, di bawah sumbu mengurangi</li>
    <li>Perubahan bersih sebagai selisih luas</li>
    <li>Contoh grafik laju berbentuk segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik laju menampilkan laju sebagai tinggi terhadap waktu. Integralnya adalah luas bertanda, sehingga bagian di bawah sumbu mengurangi hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai bagian positif dan negatif, lalu hitung luasnya dengan rumus geometri, kemudian kurangkan, misalnya laju berbentuk dua segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik laju berbentuk segitiga di atas sumbu pada [0, 4] dengan tinggi 3 (luas ½·4·3 = 6) dan segitiga di bawah sumbu pada [4, 6] dengan kedalaman −2 (luas bertanda −½·2·2 = −2) memberi perubahan bersih 6 − 2 = 4. Latihan: hitung perubahan bersih dari segitiga positif alas [0, 2] tinggi 4 dan segitiga negatif alas [2, 5] kedalaman −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju yang garisnya melengkung; bentuk itu memerlukan penaksiran pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab B dan menjadi pola pembacaan grafik. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 luas bertanda pada grafik laju. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan semua luas sebagai positif, sehingga bagian negatif tidak mengurangi hasil.</p>

  </details>

  <details>
  <summary><h3>B. Grafik turunan dan perubahan fungsi asal</h3></summary>

  <p><strong>Catatan:</strong> Grafik turunan memberi dua informasi sekaligus: tandanya menentukan arah perubahan fungsi, dan luas di bawahnya menentukan besarnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan perubahan fungsi asal dari grafik turunannya, lalu menyatakan arah dan besarnya perubahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda grafik turunan sebagai arah perubahan fungsi</li>
    <li>Luas di bawah grafik turunan sebagai besar perubahan</li>
    <li>Contoh turunan positif lalu negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik turunan memberi dua informasi sekaligus: tandanya menentukan arah perubahan fungsi, dan luas di bawahnya menentukan besarnya. Keduanya dibaca bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca tandanya, lalu hitung luas bagian positif dan negatif, kemudian simpulkan perubahan bersih, misalnya turunan positif lalu negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan bernilai 2 selama 3 satuan lalu −2 selama 1 satuan memberi perubahan bersih 4. Latihan: tentukan perubahan bersih dari turunan −1 lalu 3 dengan lebar sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemulihan bentuk fungsi asal dari grafik turunannya; hal itu memerlukan nilai awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan tafsiran turunan Buku 04 Bab 8. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.3 grafik turunan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca tinggi grafik turunan sebagai nilai fungsi asal, padahal yang diberikan adalah laju perubahannya.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir integral dari grafik dengan potongan</h3></summary>

  <p><strong>Catatan:</strong> Grafik tanpa rumus tetap dapat diintegrasikan melalui penaksiran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir integral dari grafik tanpa rumus fungsi, lalu menyebutkan ketelitian taksirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksiran melalui potongan persegi panjang</li>
    <li>Pemilihan ketinggian wakil setiap potongan</li>
    <li>Contoh grafik dengan lima potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik tanpa rumus tetap dapat diintegrasikan melalui penaksiran. Ketinggian setiap potongan diambil dari gambar, dan ketelitian taksiran bergantung pada banyak serta lebar potongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi sumbu mendatar menjadi potongan, lalu baca ketinggian wakilnya, kemudian jumlahkan hasil kalinya, misalnya lima potongan selebar 0,2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik dengan ketinggian 1, 2, 3, 2, 1 pada lima potongan selebar 0,2 memberi taksiran 1,8. Latihan: taksir integral grafik yang ketinggiannya 2, 4, 2 pada tiga potongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengukuran galat gambar; batas galat numerik dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi bekal Bab 15. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.2 penaksiran dari grafik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil ketinggian dari ujung potongan secara tidak konsisten, sehingga taksiran bawah dan atas bercampur.</p>

  </details>

  <details>
  <summary><h3>D. Grafik yang memuat nilai negatif dan pemeriksaan hasil</h3></summary>

  <p><strong>Catatan:</strong> Grafik memberi patokan murah untuk memeriksa hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil hitung terhadap grafik, lalu menunjukkan ketidaksesuaian yang menandakan kekeliruan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan tanda hasil dengan tanda grafik</li>
    <li>Perbandingan besar hasil dengan luas perkiraan</li>
    <li>Contoh hasil yang bertanda salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik memberi patokan murah untuk memeriksa hasil. Hasil yang bertanda berlawanan dengan daerah dominan grafik pasti salah, demikian pula hasil yang besarnya jauh melebihi luas gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa daerah dominan grafik, lalu bandingkan tanda hasil, kemudian bandingkan besarnya, misalnya grafik yang sebagian besar di atas sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk grafik laju positif f(t) = t + 1 pada [0, 2] yang seluruhnya di atas sumbu, luas trapesiumnya adalah ½(1 + 3)·2 = 4, sehingga jawaban −4 pasti salah tanda. Latihan: periksa klaim hasil 5 untuk grafik segitiga dengan alas [0, 2] dan tinggi 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan kuantitatif yang ketat; apitan pada Bab 5 memberi cara yang lebih tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta menjadi pemeriksaan cepat. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 membaca integral dari grafik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan tanda sehingga hasil yang mustahil tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: grafik yang tidak dapat dibaca dengan tepat</h3></summary>

  <p><strong>Catatan:</strong> Grafik dengan skala kasar atau osilasi cepat tidak memberi taksiran yang dapat dipercaya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan sebuah grafik terlalu kasar untuk dipakai, lalu memilih cara lain yang lebih dapat dipercaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri grafik yang tidak memadai: skala kasar atau osilasi cepat</li>
    <li>Pilihan: data tabel atau perhitungan langsung</li>
    <li>Contoh grafik berosilasi cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik dengan skala kasar atau osilasi cepat tidak memberi taksiran yang dapat dipercaya. Pada keadaan itu, data tabel atau perhitungan langsung lebih baik dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa skala dan kerapatan osilasi, lalu nilai kelayakan pembacaan, kemudian pilih cara lain bila perlu, misalnya grafik dengan banyak puncak sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi f(x) = sin(20πx) pada [0, 1] memiliki sepuluh gelombang penuh sehingga penaksiran 5 potongan (Δx = 0,2) mengambil sampel di titik nol semua dan memberi hasil palsu 0, padahal integral pada setengah gelombang pertama [0; 0,05] bernilai 1/(10π) ≈ 0,0318. Latihan: tentukan lebar potongan maksimum agar setiap setengah gelombang f(x) = sin(8πx) pada [0, 1] memuat minimal satu titik sampel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembacaan grafik melalui perangkat lunak; hal itu menjadi bahan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menjadi peringatan bagi studi kasus. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1 keterbatasan bacaan grafik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan taksiran dari grafik kasar lalu melaporkannya seolah teliti, sehingga kesimpulannya menyesatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan tiga besaran yang sering tertukar pada gerak: perpindahan, jarak tempuh, dan kecepatan. Integral memberi cara menghitung ketiganya tanpa mengulang definisi.</p>

  <details>
  <summary><h3>A. Perpindahan sebagai integral kecepatan bertanda</h3></summary>

  <p><strong>Catatan:</strong> Perpindahan adalah perubahan posisi bersih, sehingga kecepatan yang berlawanan arah saling mengurangi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perpindahan melalui integral kecepatan bertanda, lalu membedakannya dari jarak tempuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan sebagai integral kecepatan</li>
    <li>Tanda kecepatan menentukan arah gerak</li>
    <li>Contoh kecepatan 3 lalu −3 pada dua selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perpindahan adalah perubahan posisi bersih, sehingga kecepatan yang berlawanan arah saling mengurangi. Integralnya memakai tanda kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan tanda kecepatan, lalu integrasikan pada setiap selang, kemudian jumlahkan hasilnya, misalnya kecepatan 3 lalu −3 dengan lebar sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kecepatan 3 m/det selama 2 detik lalu −3 m/det selama 2 detik memberi perpindahan 0. Latihan: hitung perpindahan untuk kecepatan 2 lalu −1 dengan lebar sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak dengan percepatan berubah; bentuk itu memerlukan fungsi kecepatan yang lebih rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab B dan menjadi pembeda utama bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 perpindahan dan kecepatan. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kecepatan tanpa memperhatikan tandanya, sehingga perpindahan yang seharusnya nol menjadi besar.</p>

  </details>

  <details>
  <summary><h3>B. Jarak tempuh sebagai integral laju</h3></summary>

  <p><strong>Catatan:</strong> Jarak tempuh menghitung semua gerak sebagai positif, sehingga tidak ada bagian yang saling mengurangi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak tempuh melalui integral nilai mutlak kecepatan, lalu membandingkannya dengan perpindahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak tempuh sebagai integral |v(t)|</li>
    <li>Pemisahan selang sesuai tanda kecepatan</li>
    <li>Contoh kecepatan 4 m/det selama 3 detik lalu −2 m/det selama 3 detik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tempuh menghitung semua gerak sebagai positif, sehingga tidak ada bagian yang saling mengurangi. Integralnya memakai nilai mutlak kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik perubahan tanda kecepatan, lalu pecah selangnya, kemudian jumlahkan nilai mutlak setiap bagian, misalnya kecepatan 4 lalu −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kecepatan 4 m/det selama 3 detik lalu −2 m/det selama 3 detik memberi perpindahan 6 m dan jarak tempuh |12| + |−6| = 18 m. Latihan: hitung jarak tempuh untuk kecepatan 5 lalu −3 pada selang masing-masing 2 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak pada dua dimensi; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi pasangan pembandingnya. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.4 jarak dan perpindahan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak tempuh sama dengan perpindahan, sehingga gerak yang berbalik arah tidak terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Kecepatan rata-rata dan laju rata-rata</h3></summary>

  <p><strong>Catatan:</strong> Kecepatan rata-rata memakai perpindahan bersih, sedangkan laju rata-rata memakai jarak tempuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan rata-rata dan laju rata-rata, lalu menjelaskan mengapa keduanya berbeda pada gerak yang berbalik arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan rata-rata sebagai perpindahan dibagi waktu</li>
    <li>Laju rata-rata sebagai jarak tempuh dibagi waktu</li>
    <li>Contoh pada gerak bolak-balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rata-rata memakai perpindahan bersih, sedangkan laju rata-rata memakai jarak tempuh. Pada gerak yang berbalik arah, keduanya memberi angka berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perpindahan dan jarak tempuh, lalu bagi masing-masing dengan panjang waktu, kemudian bandingkan keduanya, misalnya gerak 4 lalu −2 pada contoh Subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada contoh Subbab B (perpindahan 6 m dan jarak tempuh 18 m dalam 6 detik), kecepatan rata-ratanya adalah 6/6 = 1 m/det sedangkan laju rata-ratanya adalah 18/6 = 3 m/det. Latihan: hitung keduanya untuk gerak dengan kecepatan 2 m/det selama 2 detik lalu −1 m/det selama 2 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rata-rata berbobot; bentuk itu muncul pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi latihan tafsiran. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.1 kecepatan rata-rata. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu istilah untuk kedua besaran, sehingga hasil yang dilaporkan ambigu.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan kecepatan sesaat dengan nilai rata-rata</h3></summary>

  <p><strong>Catatan:</strong> Pada gerak kontinu, ada saat ketika kecepatan sesaat sama dengan kecepatan rata-rata seluruh perjalanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kecepatan sesaat sama dengan laju rata-rata pada suatu titik, lalu menjelaskan syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan sesaat sebagai turunan posisi</li>
    <li>Kesamaan dengan laju rata-rata pada satu titik</li>
    <li>Contoh gerak dengan kecepatan linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak kontinu, ada saat ketika kecepatan sesaat sama dengan kecepatan rata-rata seluruh perjalanan. Sifat ini adalah bentuk teorema nilai rata-rata pada konteks gerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kecepatan rata-rata, lalu bandingkan dengan kecepatan sesaat pada beberapa saat, kemudian tentukan saat keduanya sama, misalnya kecepatan linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada v(t) = 2t dengan t dari 0 sampai 2, kecepatan rata-rata 2 m/det tercapai pada t = 1. Latihan: tentukan saat kecepatan sesaat sama dengan rata-rata untuk v(t) = 3t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti teorema nilai rata-rata; buktinya ada pada Buku 08 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan teorema nilai rata-rata Buku 08. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4 kecepatan sesaat dan rata-rata. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan itu berlaku di setiap saat, padahal hanya berlaku pada satu saat tertentu.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gerak dengan kecepatan tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Kecepatan yang meloncat membuat kecepatan sesaat tidak ada di titik loncatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani gerak yang kecepatannya meloncat, lalu menjelaskan batas keberlakuan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Loncatan kecepatan sebagai perubahan mendadak</li>
    <li>Perpindahan tetap terdefinisi, tetapi kecepatan sesaat tidak</li>
    <li>Contoh kecepatan yang berubah mendadak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan yang meloncat membuat kecepatan sesaat tidak ada di titik loncatan. Perpindahan dan jarak tempuh tetap dapat dihitung karena keduanya hanya memerlukan integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik loncatan, lalu hitung integral setiap bagian, kemudian nyatakan bahwa kecepatan sesaat tidak ada di titik itu, misalnya kecepatan yang berubah mendadak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kecepatan sepotong v(t) = 2 m/det pada [0, 3) dan v(t) = 5 m/det pada [3, 5], perpindahannya adalah 2·3 + 5·2 = 16 m, meskipun v(3) melompat sehingga kecepatan sesaat di t = 3 tidak tunggal. Latihan: hitung perpindahan untuk v(t) = 1 m/det pada [0, 2) dan v(t) = 4 m/det pada [2, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model tumbukan; bentuk itu memerlukan impuls dan menjadi bahan fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menjadi peringatan bagi soal terapan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 kecepatan tak kontinu. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kecepatan sesaat pada titik loncatan, padahal nilainya tidak ada di titik itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Integrasi Numerik: Aturan Titik Tengah dan Trapesium</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi dua aturan hitung yang dipakai ketika antiturunan tidak tersedia atau terlalu mahal. Keduanya memakai data fungsi dan mengapit nilai integral dari dua sisi.</p>

  <details>
  <summary><h3>A. Aturan titik tengah dan penulisannya</h3></summary>

  <p><strong>Catatan:</strong> Aturan titik tengah menghampiri integral dengan persegi panjang yang tingginya diambil di tengah potongan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan titik tengah pada selang beraturan, lalu memeriksa hasilnya dengan aturan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Mₙ dengan lebar h = (b − a)/n</li>
    <li>Ketinggian diambil dari titik tengah setiap potongan</li>
    <li>Contoh aturan titik tengah pada ∫₁² dx/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan titik tengah menghampiri integral dengan persegi panjang yang tingginya diambil di tengah potongan. Pemilihan titik tengah membuat kelebihan dan kekurangan bagian potongan saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan h dan titik tengahnya, lalu hitung jumlah tinggi, kemudian kalikan dengan h, misalnya n = 2 pada ∫₁² dx/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 2, aturan titik tengah memberi 0,685714 untuk ∫₁² dx/x, sedangkan ln 2 ≈ 0,693147. Latihan: hitung M₄ untuk integral yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan belum memberi batas galat; batas itu dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab C dan menjadi aturan numerik pertama. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.4 aturan titik tengah komposit. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil tinggi di ujung potongan, sehingga aturan itu menjadi aturan kiri atau kanan, bukan titik tengah.</p>

  </details>

  <details>
  <summary><h3>B. Aturan trapesium dan penulisannya</h3></summary>

  <p><strong>Catatan:</strong> Aturan trapesium menghampiri integral dengan trapesium, bukan persegi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium, lalu menjelaskan mengapa ujung selang berbobot setengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Tₙ dengan bobot ½ pada ujung dan 1 di titik dalam</li>
    <li>Trapesium sebagai pengganti persegi panjang</li>
    <li>Contoh aturan trapesium pada ∫₁² dx/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium menghampiri integral dengan trapesium, bukan persegi panjang. Titik dalam dipakai dua kali karena menjadi sisi dua trapesium yang bertetangga, sedangkan ujung hanya sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik bagi, lalu terapkan bobot ½ dan 1, kemudian kalikan dengan h, misalnya n = 2 pada ∫₁² dx/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 2, aturan trapesium memberi 0,708333 untuk ∫₁² dx/x. Latihan: hitung T₄ untuk integral yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas trapesium dengan lebar tidak sama; bentuk itu menjadi bahan Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi aturan kedua. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.3 aturan trapesium. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi bobot 1 pada titik ujung, sehingga hasilnya menjadi dua kali terlalu besar di ujung.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan kedua aturan pada contoh yang sama</h3></summary>

  <p><strong>Catatan:</strong> Trapesium dan titik tengah cenderung menyimpang ke arah berlawanan pada fungsi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil kedua aturan dengan nilai sebenarnya, lalu menafsirkan arah kelebihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan galat titik tengah dan trapesium</li>
    <li>Arah kelebihan pada fungsi cekung</li>
    <li>Contoh pada 1/x dan pada x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trapesium dan titik tengah cenderung menyimpang ke arah berlawanan pada fungsi yang sama. Perbandingan keduanya memberi gambaran tentang besar galat tanpa mengetahui nilai sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua aturan, lalu bandingkan hasilnya, kemudian periksa arah selisihnya, misalnya pada 1/x dengan n = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫₁² dx/x, titik tengah 0,685714 dan trapesium 0,708333 mengapit ln 2 ≈ 0,693147. Latihan: bandingkan keduanya pada ∫₀¹ x² dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rata-rata berbobot kedua aturan; bentuk itu muncul pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi bekal aturan Simpson. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.5 perbandingan aturan numerik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aturan yang memberi angka lebih besar pasti lebih buruk, padahal arah kelebihan bergantung pada kecekungan fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Penggandaan potongan dan penyusutan galat</h3></summary>

  <p><strong>Catatan:</strong> Galat kedua aturan bergantung pada kuadrat lebar potongan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana galat menyusut ketika potongan digandakan, lalu memperkirakan galat tersisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kedua aturan berorde h²</li>
    <li>Penggandaan potongan menyusutkan galat sekitar empat kali</li>
    <li>Contoh penyusutan pada ∫₁² dx/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat kedua aturan bergantung pada kuadrat lebar potongan. Menggandakan banyak potongan memotong lebar menjadi separuh, sehingga galatnya menyusut sekitar empat kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat pada n dan 2n, lalu bandingkan rasionya, kemudian perkirakan galat pada n berikutnya, misalnya pada 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat trapesium pada n = 2 sekitar 0,0152 dan pada n = 4 sekitar 0,0039, yaitu sekitar seperempatnya. Latihan: perkirakan galat pada n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orde galat secara formal; notasi orde dibahas pada Buku 08 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi bekal batas galat Bab 16. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.6 penyusutan galat. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penggandaan potongan memotong galat menjadi separuh, sehingga perkiraan galatnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: selang dengan lebar tidak sama</h3></summary>

  <p><strong>Catatan:</strong> Rumus baku aturan titik tengah dan trapesium mengandaikan lebar potongan sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kedua aturan pada selang yang lebarnya tidak sama, lalu menjelaskan mengapa rumus baku tidak dapat dipakai langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus baku menuntut lebar sama</li>
    <li>Penyesuaian melalui penjumlahan per potongan</li>
    <li>Contoh data dengan jarak tidak beraturan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku aturan titik tengah dan trapesium mengandaikan lebar potongan sama. Pada data dengan jarak tidak beraturan, penjumlahan dilakukan per potongan dengan lebarnya masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung lebar setiap potongan, lalu kalikan dengan tinggi wakilnya, kemudian jumlahkan, misalnya data pada 0; 0,5; 2; 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk data f(x) = 1; 2; 4; 3 pada x = 0; 0,5; 2; 3 (lebar tak sama Δx = 0,5; 1,5; 1), jumlah trapesiumnya adalah 0,5·(1 + 2)/2 + 1,5·(2 + 4)/2 + 1·(4 + 3)/2 = 0,75 + 4,5 + 3,5 = 8,75. Latihan: hitung jumlah trapesium untuk data f(x) = 2, 6, 4 pada x = 0, 1, 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik pengukuran yang optimal; hal itu menjadi bahan Buku 08 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menjadi peringatan bagi pemakaian rumus baku. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.4 lebar tidak sama. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus baku pada data berjarak tidak sama, sehingga hasilnya tidak sesuai data.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Integrasi Numerik: Aturan Simpson dan Batas Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup pembahasan numerik dengan aturan berorde lebih tinggi dan batas galat yang dapat dijamin. Batas galat membuat hasil hampiran dapat dipakai dengan tanggung jawab.</p>

  <details>
  <summary><h3>A. Aturan Simpson sebagai gabungan titik tengah dan trapesium</h3></summary>

  <p><strong>Catatan:</strong> Aturan Simpson menggabungkan titik tengah dan trapesium dengan bobot dua banding satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan Simpson melalui bobot 1-4-2-4-1, lalu menjelaskan asalnya dari dua aturan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Sₙ dengan bobot 1, 4, 2, 4, …, 1</li>
    <li>Hubungan S₂ₙ = (2/3)Mₙ + (1/3)Tₙ</li>
    <li>Contoh aturan Simpson pada ∫₁² dx/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson menggabungkan titik tengah dan trapesium dengan bobot dua banding satu. Penggabungan itu menghapus suku galat utama, sehingga hasilnya jauh lebih teliti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan banyak potongan genap, lalu terapkan bobot 1-4-2-4-1, kemudian kalikan dengan h/3, misalnya n = 2 pada ∫₁² dx/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 2, aturan Simpson memberi 0,694444 untuk ∫₁² dx/x, lebih dekat ke ln 2 daripada kedua aturan sebelumnya. Latihan: hitung S₄ untuk integral yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus bobot; penurunannya memerlukan interpolasi kuadratik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 Subbab A sampai C dan menjadi aturan numerik terbaik pada buku ini. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.4 aturan Simpson. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai banyak potongan ganjil, sehingga bobot 1-4-2-4-1 tidak dapat diterapkan sampai ujung.</p>

  </details>

  <details>
  <summary><h3>B. Ketepatan aturan Simpson pada polinomial</h3></summary>

  <p><strong>Catatan:</strong> Aturan Simpson menghampiri integran dengan parabola, tetapi galatnya justru hilang pada polinomial sampai derajat tiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa aturan Simpson tepat untuk polinomial sampai derajat tiga, lalu menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketepatan eksak pada polinomial derajat ≤ 3</li>
    <li>Contoh ∫₀¹ x³ dx dengan n = 2</li>
    <li>Akibat: galat bergantung pada turunan keempat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson menghampiri integran dengan parabola, tetapi galatnya justru hilang pada polinomial sampai derajat tiga. Karena itu, batas galatnya dinyatakan melalui turunan keempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan aturan Simpson, lalu bandingkan dengan nilai tepatnya, kemudian periksa sisa galatnya, misalnya x³ pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x³ dx dihitung dengan n = 2 memberi tepat 0,25. Latihan: hitung ∫₀¹ x⁴ dx dengan n = 2 dan bandingkan dengan 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketepatan itu; bukti menjadi bahan analisis numerik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi alasan bentuk batas galat. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §7.5 ketepatan aturan Simpson. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan Simpson tepat untuk semua polinomial, padahal ketepatannya berhenti pada derajat tiga.</p>

  </details>

  <details>
  <summary><h3>C. Batas galat untuk titik tengah dan trapesium</h3></summary>

  <p><strong>Catatan:</strong> Batas galat memberi jaminan, bukan ramalan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat kedua aturan melalui turunan kedua integran, lalu memakainya untuk menentukan banyak potongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas |E_T| ≤ K(b − a)³/(12n²) dan |E_M| ≤ K(b − a)³/(24n²)</li>
    <li>K sebagai batas |f″| pada selang</li>
    <li>Contoh penentuan n untuk galat di bawah 0,001</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat memberi jaminan, bukan ramalan. Nilainya dihitung dari batas turunan kedua integran, lalu dipakai untuk menentukan banyak potongan yang memenuhi target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas turunan kedua, lalu susun pertidaksamaan galat, kemudian selesaikan untuk n, misalnya 1/x pada [1, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫₁² dx/x dengan batas |f″| ≤ 2, trapesium memerlukan n ≥ 13 untuk galat di bawah 0,001. Latihan: tentukan n untuk aturan titik tengah dengan target yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang lebih tajam; bentuk itu memerlukan analisis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 Subbab D dan menjadi inti bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7 batas galat aturan numerik. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas galat sama dengan galat sebenarnya, padahal batas itu hanya jaminan terburuk.</p>

  </details>

  <details>
  <summary><h3>D. Batas galat aturan Simpson</h3></summary>

  <p><strong>Catatan:</strong> Batas galat Simpson bergantung pada pangkat empat banyak potongan, sehingga penyusutan galatnya jauh lebih cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat aturan Simpson melalui turunan keempat, lalu membandingkannya dengan batas kedua aturan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas |E_S| ≤ K(b − a)⁵/(180n⁴)</li>
    <li>K sebagai batas |f⁽⁴⁾| pada selang</li>
    <li>Contoh perbandingan banyak potongan yang diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat Simpson bergantung pada pangkat empat banyak potongan, sehingga penyusutan galatnya jauh lebih cepat. Akibatnya, banyak potongan yang diperlukan untuk target yang sama jauh lebih sedikit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas turunan keempat, lalu susun pertidaksamaan galat, kemudian selesaikan untuk n yang genap, misalnya pada 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫₁² dx/x aturan Simpson dengan n = 4 sudah memberi galat jauh di bawah 0,001. Latihan: hitung batas galat S₄ untuk integral yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat untuk integran yang turunan keempatnya tidak terbatas; keadaan itu membatalkan jaminannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi penutup pembahasan galat. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.4 batas galat Simpson. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas galat Simpson ketika turunan keempat tidak ada, sehingga jaminan yang diklaim tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: galat pembulatan pada perhitungan panjang</h3></summary>

  <p><strong>Catatan:</strong> Galat numerik tidak hanya berasal dari hampiran aturan, tetapi juga dari pembulatan setiap suku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan munculnya galat pembulatan pada perhitungan numerik, lalu memilih cara menguranginya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pembulatan dari penjumlahan banyak suku</li>
    <li>Pengaruh banyak potongan pada galat pembulatan</li>
    <li>Contoh penjumlahan seribu suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat numerik tidak hanya berasal dari hampiran aturan, tetapi juga dari pembulatan setiap suku. Pada penjumlahan yang sangat panjang, galat pembulatan dapat menyaingi galat aturannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama perkirakan besar galat pembulatan per suku, lalu kalikan dengan banyak suku, kemudian bandingkan dengan galat aturan, misalnya seribu suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penjumlahan seribu suku dengan galat 10⁻¹⁶ per suku dapat menyumbang galat 10⁻¹³, yang masih jauh di bawah galat aturan. Latihan: perkirakan galat pembulatan untuk sepuluh ribu suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arsitektur titik-ambang perangkat keras tertentu; di sini hanya dihitung orde batas galat pembulatan secara teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menjadi peringatan bagi pemakaian aturan secara berlebihan. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah banyak potongan tanpa henti, sehingga galat pembulatan justru membesar tanpa manfaat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi arti pada rata-rata sebuah fungsi, lalu menjamin bahwa nilai rata-rata itu benar-benar dicapai di suatu titik. Kedua gagasan itu dipakai pada banyak tafsiran terapan.</p>

  <details>
  <summary><h3>A. Nilai rata-rata fungsi dan penulisannya</h3></summary>

  <p><strong>Catatan:</strong> Nilai rata-rata fungsi adalah luas daerahnya dibagi panjang selangnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai rata-rata fungsi pada sebuah selang, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rata-rata: (1/(b − a))∫ₐᵇ f(x) dx</li>
    <li>Rata-rata sebagai tinggi persegi panjang setara luas</li>
    <li>Contoh rata-rata x² pada [0, 3]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai rata-rata fungsi adalah luas daerahnya dibagi panjang selangnya. Secara geometris, nilai itu adalah tinggi persegi panjang yang luasnya sama dengan daerah di bawah kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integralnya, lalu bagi dengan panjang selang, kemudian tafsirkan hasilnya, misalnya x² pada [0, 3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata x² pada [0, 3] adalah 3, dan rata-rata sin x pada [0, π] adalah 2/π ≈ 0,6366. Latihan: hitung rata-rata x pada [0, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rata-rata berbobot; bentuk itu menjadi bahan Buku 14 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab A dan menjadi definisi pokok bab ini. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.5 nilai rata-rata fungsi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi integral dengan panjang selang yang salah, sehingga rata-ratanya menjadi terlalu besar atau kecil.</p>

  </details>

  <details>
  <summary><h3>B. Teorema nilai rata-rata integral</h3></summary>

  <p><strong>Catatan:</strong> Pada fungsi kontinu, selalu ada titik di dalam selang yang nilai fungsinya sama dengan nilai rata-ratanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan jaminan keberadaan titik dengan nilai fungsi sama dengan rata-ratanya, lalu menemukan titik itu pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema untuk fungsi kontinu</li>
    <li>Pencarian titik yang memenuhi f(c) = rata-rata</li>
    <li>Contoh pada x² di [0, 3]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi kontinu, selalu ada titik di dalam selang yang nilai fungsinya sama dengan nilai rata-ratanya. Teorema ini menjamin keberadaannya tanpa memberi cara mencarinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung rata-ratanya, lalu selesaikan persamaan f(c) = rata-rata, kemudian periksa letak c di dalam selang, misalnya x² di [0, 3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata x² pada [0, 3] adalah 3, dan titik c = √3 memenuhi f(c) = 3. Latihan: cari c untuk x pada [0, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema; buktinya memerlukan teorema nilai ekstrem dan menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi inti bab ini. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.3 teorema nilai rata-rata integral. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik c berada di luar selang tanpa memeriksa, padahal jaminan teorema menuntut c di dalam.</p>

  </details>

  <details>
  <summary><h3>C. Nilai rata-rata pada laju dan tafsirannya</h3></summary>

  <p><strong>Catatan:</strong> Rata-rata laju adalah laju tetap yang, bila dipakai sepanjang selang, memberi perubahan total yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan rata-rata laju sebagai laju tetap yang memberi akumulasi sama, lalu memakainya pada contoh nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata laju sebagai laju tetap setara</li>
    <li>Hubungan dengan perubahan total</li>
    <li>Contoh laju 3t² pada [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata laju adalah laju tetap yang, bila dipakai sepanjang selang, memberi perubahan total yang sama. Tafsiran ini memudahkan pembandingan antarselang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perubahan totalnya, lalu bagi dengan panjang waktu, kemudian tafsirkan hasilnya, misalnya laju 3t² pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk laju 3t² pada [0, 2], perubahan totalnya adalah ∫₀² 3t² dt = [t³]₀² = 8, sehingga laju rata-ratanya adalah 8/(2 − 0) = 4 satuan per waktu (dicapai saat t = 2/√3). Latihan: hitung rata-rata laju 6t pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rata-rata laju yang berganti tanda; bentuk itu memerlukan pemisahan selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan menjadi tafsiran terapan. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.1 rata-rata laju. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi perubahan total dengan panjang waktu yang salah, sehingga rata-ratanya tidak sesuai selang.</p>

  </details>

  <details>
  <summary><h3>D. Rata-rata fungsi sepotong dan bernilai mutlak</h3></summary>

  <p><strong>Catatan:</strong> Rata-rata fungsi sepotong dihitung dari integral yang sudah dipecah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata fungsi sepotong atau bernilai mutlak dengan memecah integralnya lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan integral sebelum pembagian</li>
    <li>Pengaruh nilai mutlak pada rata-rata</li>
    <li>Contoh rata-rata |x| pada [−1, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata fungsi sepotong dihitung dari integral yang sudah dipecah. Nilai mutlak membuat semua sumbangan positif, sehingga rata-ratanya tidak dapat nol kecuali fungsinya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah integralnya, lalu jumlahkan hasilnya, kemudian bagi dengan panjang selang, misalnya |x| pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata |x| pada [−1, 1] adalah ½, sedangkan rata-rata x pada selang itu 0. Latihan: hitung rata-rata |x − 1| pada [0, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan banyak titik ganti; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 12 Subbab A dan B. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2 rata-rata fungsi sepotong. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata tanpa memecah integral, sehingga bagian yang memakai rumus lain terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: rata-rata yang tidak dicapai pada fungsi tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Teorema nilai rata-rata integral menuntut kekontinuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa jaminan teorema nilai rata-rata integral gagal pada fungsi tak kontinu, lalu memberi contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kekontinuan pada teorema</li>
    <li>Contoh fungsi tangga yang tidak mencapai rata-ratanya</li>
    <li>Akibat: teorema tidak boleh dipakai tanpa syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai rata-rata integral menuntut kekontinuan. Pada fungsi yang meloncat, nilai rata-ratanya dapat berada di antara dua nilai yang diambil fungsi tanpa pernah dicapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan, lalu hitung rata-ratanya, kemudian periksa apakah nilai itu dicapai, misalnya fungsi tangga bernilai 0 lalu 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi bernilai 0 pada [0, 1] dan 1 pada (1, 2] memiliki rata-rata ½ yang tidak pernah dicapai. Latihan: periksa fungsi bernilai 1 lalu 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas versi teorema yang lebih longgar; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menjadi peringatan bagi pemakaian teorema. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §6.5 syarat teorema nilai rata-rata integral. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada fungsi tak kontinu, sehingga titik c yang diklaim ada sebenarnya tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum Penilaian Integral Tentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kesalahan yang paling sering muncul pada penilaian integral tentu, dari yang paling sepele sampai yang membuat hasil salah tanda. Setiap butir disertai cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Kesalahan notasi dan penulisan batas</h3></summary>

  <p><strong>Catatan:</strong> Notasi integral tentu wajib memuat batas dan diferensial yang sesuai dengan peubah integrasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan penulisan batas dan diferensial, lalu memperbaikinya tanpa mengubah nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang tidak tertulis atau tertukar letaknya</li>
    <li>Diferensial yang diganti peubahnya tanpa mengganti batasnya</li>
    <li>Contoh ∫₀¹ x² dy yang tidak bermakna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi integral tentu wajib memuat batas dan diferensial yang sesuai dengan peubah integrasinya. Kesalahan notasi membuat nilai integral tidak tertentu atau tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batasnya, lalu periksa diferensialnya, kemudian cocokkan dengan integrannya, misalnya x² dengan dx pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x² dy bukan integral terhadap x sehingga hasilnya tidak sesuai maksud penulisnya. Latihan: perbaiki penulisan ∫ x² dari nol sampai satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi integral lipat; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab A dan menjadi kesalahan pertama galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2 kesalahan notasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah integrasi tanpa mengganti diferensialnya, sehingga lambang integralnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan menambahkan konstanta pada integral tentu</h3></summary>

  <p><strong>Catatan:</strong> Integral tentu menghasilkan bilangan tunggal, sehingga penulisan konstanta pada hasilnya salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa hasil integral tentu berupa bilangan, lalu memperbaiki hasil yang memuat konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral tentu tidak memuat konstanta</li>
    <li>Konstanta saling menghapus pada penilaian batas</li>
    <li>Contoh hasil 1/3 + C yang keliru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu menghasilkan bilangan tunggal, sehingga penulisan konstanta pada hasilnya salah. Konstanta memang muncul di antiturunan, tetapi hilang saat batas dinilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung selisih antiturunan di kedua batas, lalu pastikan tidak ada konstanta tersisa, kemudian tulis hasilnya sebagai bilangan, misalnya 1/3 tanpa C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x² dx = 1/3, bukan 1/3 + C. Latihan: perbaiki hasil ∫₁² x dx = 1,5 + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penjelasan konstanta pada antiturunan; hal itu ada pada Buku 09 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab C dan menjadi kesalahan kedua galeri. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.3 kesalahan konstanta. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa kebiasaan integral tak tentu ke integral tentu, sehingga hasilnya tidak lagi berupa bilangan.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan menerapkan teorema pada selang yang memuat titik tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Penilaian langsung pada selang yang memuat titik tak kontinu memberi hasil menyesatkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan penilaian yang melintasi titik tak kontinu, lalu memperbaikinya dengan memecah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: hasil bertanda berlawanan dengan tanda integran</li>
    <li>Penyebab: antiturunan tidak kontinu pada selang</li>
    <li>Contoh sec² x pada [0, π]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian langsung pada selang yang memuat titik tak kontinu memberi hasil menyesatkan. Pemecahan selang atau penanganan sebagai integral tak wajar adalah perbaikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tak kontinu, lalu periksa apakah titik itu di dalam selang, kemudian pecah atau tandai tak wajar, misalnya sec² x di x = π/2 pada selang [0, π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penilaian ∫₀^π sec² x dx secara langsung menghasilkan [tan x]₀^π = 0 − 0 = 0, padahal sec² x ≥ 1 pada seluruh selang dan tak terdefinisi di x = π/2 sehingga hasil nol itu pasti salah. Latihan: periksa mengapa ∫₋₁¹ (1/x³) dx tidak boleh dinilai langsung dengan [−1/(2x²)]₋₁¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung nilai integral tak wajar; bentuk itu menjadi bahan Buku 12 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab E dan menjadi kesalahan ketiga galeri. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.4 syarat teorema dasar. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema tanpa memeriksa syaratnya, sehingga hasil yang mustahil tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan pada penggantian batas substitusi</h3></summary>

  <p><strong>Catatan:</strong> Mencampur batas lama dengan peubah baru menghasilkan bilangan yang salah walaupun antiturunannya benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan campuran batas lama dan peubah baru, lalu memperbaikinya dengan memilih satu rute.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: integran dalam u dengan batas dalam x</li>
    <li>Dua perbaikan yang sah</li>
    <li>Contoh ∫₀¹ 3x²(x³ + 1)² dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mencampur batas lama dengan peubah baru menghasilkan bilangan yang salah walaupun antiturunannya benar. Perbaikannya adalah memilih satu rute dan menyelesaikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah integran, lalu periksa peubah batas, kemudian samakan keduanya, misalnya batas 0 dan 1 berubah menjadi 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ 3x²(x³ + 1)² dx dengan u = x³ + 1 harus dinilai pada batas u = 1 dan u = 2 menjadi [u³/3]₁² = 7/3, bukan tetap memakai batas lama x = 0 dan x = 1 yang keliru memberi 1/3. Latihan: perbaiki penilaian ∫₀¹ 3(3x + 1)² dx dengan substitusi u = 3x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang kedua rute; keduanya sudah dibahas pada Bab 10 Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 10 Subbab B dan menjadi kesalahan keempat galeri. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.5 kesalahan batas substitusi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas lama setelah peubah diganti, sehingga hasilnya salah walaupun langkah lainnya benar.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan tanda pada penilaian batas</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan tanda muncul dari dua sumber: urutan pengurangan yang tertukar dan tanda negatif pada antiturunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan penilaian yang tertukar atau salah tanda, lalu memperbaikinya melalui pemeriksaan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pengurangan batas atas dan bawah</li>
    <li>Tanda negatif yang hilang pada antiturunan bertanda negatif</li>
    <li>Contoh penilaian −cos x di kedua batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda muncul dari dua sumber: urutan pengurangan yang tertukar dan tanda negatif pada antiturunan. Pemeriksaan tanda hasil menangkap keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan antiturunannya beserta tandanya, lalu nilai di batas atas dan bawah, kemudian kurangkan dengan urutan benar, misalnya −cos x di 0 dan π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀^π sin x dx = −cos π + cos 0 = 2, dan hasil negatif menandakan urutan yang tertukar. Latihan: hitung ∫₀^{π/2} cos x dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tanda pada antiturunan sepotong; hal itu ada pada Buku 09 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab B dan menjadi kesalahan kelima galeri. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3 kesalahan tanda penilaian. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan nilai bawah dari nilai atas secara tertukar, sehingga hasilnya negatif tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan menilai luas geometri sama dengan integral</h3></summary>

  <p><strong>Catatan:</strong> Nilai integral dan luas geometri hanya sama bila integran tak negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan luas geometri dari nilai integral, lalu menghitung keduanya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral menjumlahkan luas bertanda</li>
    <li>Luas geometri memakai nilai mutlak bagian</li>
    <li>Contoh y = sin x pada [0, 2π]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai integral dan luas geometri hanya sama bila integran tak negatif. Pada integran yang berganti tanda, luas geometri dihitung dari jumlah nilai mutlak bagian-bagiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik nol integran, lalu hitung integral setiap bagian, kemudian jumlahkan nilai mutlaknya jika yang diminta luas, misalnya y = sin x pada [0, 2π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀^{2π} sin x dx = 0, tetapi luas geometri daerahnya ∫₀^π sin x dx + |∫_π^{2π} sin x dx| = 2 + 2 = 4. Latihan: hitung keduanya untuk y = cos x pada [0, π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas antara dua kurva; bentuk itu menjadi bahan Buku 13 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 Subbab D dan menjadi kesalahan keenam galeri. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.2 luas bertanda dan luas geometri. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan luas geometri sama dengan nilai integral, sehingga luas yang sebenarnya hilang.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan memilih aturan numerik</h3></summary>

  <p><strong>Catatan:</strong> Setiap aturan numerik memiliki syarat: banyak potongan genap, lebar sama, dan turunan yang diperlukan ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan aturan numerik yang dipakai di luar syaratnya, lalu memilih aturan yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Simpson menuntut banyak potongan genap</li>
    <li>Lebar tidak sama membatalkan rumus baku</li>
    <li>Contoh data berjarak tidak sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap aturan numerik memiliki syarat: banyak potongan genap, lebar sama, dan turunan yang diperlukan ada. Pemakaian di luar syarat itu membatalkan jaminan galatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syaratnya, lalu sesuaikan aturan atau data, kemudian hitung galatnya, misalnya data dengan lebar tidak sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3 potongan (ganjil) pada f(x) = x² di [0, 3], aturan Simpson baku tidak dapat diterapkan utuh sehingga harus memakai aturan trapesium T₃ = 1·(0/2 + 1 + 4 + 9/2) = 9,5 (nilai eksak 9) atau menggabung Simpson pada [0, 2] dengan trapesium pada [2, 3]. Latihan: tentukan aturan yang sesuai dan hitung taksiran untuk data f(x) = 1, 3, 5 pada x = 0, 1, 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan adaptif; bentuk itu menjadi bahan analisis numerik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi peringatan bagi Bab 20. Sumber: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §4.4 syarat aturan numerik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus baku pada data yang tidak memenuhi syaratnya, sehingga jaminan galatnya tidak berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Teorema Dasar Kalkulus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun kembali seluruh isi buku menjadi satu rangkaian kerja: dari jumlah menuju batas, dari batas menuju akumulasi, lalu dari akumulasi menuju penilaian.</p>

  <details>
  <summary><h3>A. Rantai gagasan dari jumlah menuju penilaian</h3></summary>

  <p><strong>Catatan:</strong> Buku ini bergerak dari jumlah berhingga menuju batasnya, lalu menghubungkan batas itu dengan antiturunan melalui teorema dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rantai gagasan buku ini secara utuh, lalu menunjukkan tempat setiap bab di dalam rantai itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah Riemann sebagai titik tolak</li>
    <li>Batas jumlah sebagai definisi integral tentu</li>
    <li>Fungsi akumulasi dan penilaian melalui antiturunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini bergerak dari jumlah berhingga menuju batasnya, lalu menghubungkan batas itu dengan antiturunan melalui teorema dasar. Setiap bab menempati satu mata rantai pada rangkaian itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebutkan titik tolaknya, lalu sebutkan hasil batasnya, kemudian hubungkan dengan antiturunan, misalnya jumlah Riemann x² menuju 1/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah Riemann x² pada [0, 1] menuju 1/3, dan teorema dasar memberi 1/3 melalui x³/3. Latihan: jelaskan rantai itu untuk x³ pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah gagasan baru; seluruh isinya sudah dibahas pada Bab 1 sampai Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 9 dan menjadi peta bagi subbab berikutnya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3 ringkasan teorema dasar. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus penilaian tanpa mengetahui asalnya, sehingga tidak dapat memilih alat saat rumus tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>B. Memilih alat: penilaian, akumulasi, atau numerik</h3></summary>

  <p><strong>Catatan:</strong> Tiga alat itu menutup tiga keadaan berbeda: antiturunan tersedia, data berupa laju, atau antiturunan tidak tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat yang tepat untuk sebuah soal integral tentu, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penilaian melalui antiturunan untuk integran bersahaja</li>
    <li>Akumulasi untuk data laju</li>
    <li>Numerik untuk integran tanpa antiturunan tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga alat itu menutup tiga keadaan berbeda: antiturunan tersedia, data berupa laju, atau antiturunan tidak tersedia. Pemilihan alat yang tepat menghemat waktu dan menjaga ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketersediaan antiturunan, lalu periksa bentuk datanya, kemudian pilih alat, misalnya e^{−x²} memerlukan numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹ x² dx dinilai melalui antiturunan, akumulasi laju memakai data, dan ∫₀¹ e^{−x²} dx memerlukan numerik. Latihan: pilih alat untuk ∫₀¹ sin(x²) dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan ketelitian ketiga alat secara kuantitatif; batas galat sudah dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7, Bab 9, dan Bab 15 dan menjadi inti keputusan. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.4 pemilihan alat. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penilaian pada integran tanpa antiturunan tertutup, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan berlapis pada hasil integral tentu</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan berlapis menangkap kesalahan yang tidak terlihat oleh satu cara.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral tentu melalui apitan, tanda, dan satuan, lalu menyimpulkan kelayakannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apitan dari nilai integran</li>
    <li>Pemeriksaan tanda terhadap grafik</li>
    <li>Pemeriksaan satuan akumulasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan berlapis menangkap kesalahan yang tidak terlihat oleh satu cara. Apitan menguji besarnya, tanda menguji arah, dan satuan menguji kesesuaian dengan besaran yang diminta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama apit nilainya, lalu periksa tandanya, kemudian periksa satuannya, misalnya hasil 1/3 untuk x² pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 1/3 untuk ∫₀¹ x² dx lulus ketiga pemeriksaan. Latihan: periksa hasil 8 untuk ∫₀² x² dx terhadap apitannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah pemeriksaan keempat; tiga lapis itu sudah memadai untuk kasus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5, Bab 11, dan Bab 9 Subbab D. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.4 pemeriksaan hasil integral. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya besarnya, sehingga kesalahan tanda dan satuan tetap lolos.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dua jalur pada soal yang sama</h3></summary>

  <p><strong>Catatan:</strong> Dua jalur yang berbeda pada soal yang sama memberi pemeriksaan silang yang kuat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu soal melalui dua jalur, lalu membandingkan panjang pekerjaan dan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur antiturunan melawan jalur numerik</li>
    <li>Kesamaan hasil sebagai pemeriksaan silang</li>
    <li>Contoh ∫₁² dx/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua jalur yang berbeda pada soal yang sama memberi pemeriksaan silang yang kuat. Kesamaan hasilnya menaikkan keyakinan, sedangkan perbedaan menandakan kekeliruan pada salah satu jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan dengan satu jalur, lalu selesaikan dengan jalur lain, kemudian bandingkan hasilnya, misalnya ∫₁² dx/x secara analitik dan numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₁² dx/x bernilai ln 2 ≈ 0,693147 secara analitik dan 0,694444 melalui Simpson dengan n = 2. Latihan: bandingkan kedua jalur untuk ∫₀¹ x³ dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perangkat lunak komputer aljabar; penggunaannya menjadi bahan Buku 11 Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 16 Subbab A dan menjadi pemeriksaan silang. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.6 pemeriksaan silang numerik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua jalur yang sesungguhnya sama, sehingga kesalahan yang sama terulang.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan ke buku berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Buku ini berhenti pada integral tentu pada selang berhingga dengan integran yang bersahaja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pertanyaan yang belum terjawab ke buku lanjutan, lalu memilih buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan teknik integrasi dan pemiliknya</li>
    <li>Pertanyaan selang tak hingga dan pemiliknya</li>
    <li>Pertanyaan luas dan volume serta pemiliknya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini berhenti pada integral tentu pada selang berhingga dengan integran yang bersahaja. Pertanyaan tentang teknik, selang tak hingga, dan ukuran geometri dijawab oleh buku berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan pertanyaan yang muncul, lalu golongkan, kemudian cocokkan dengan buku lanjutan, misalnya teknik integrasi masuk Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknik integrasi masuk Buku 11, integral tak wajar masuk Buku 12, dan luas serta volume masuk Buku 13. Latihan: susun peta tiga pertanyaanmu sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memetakan isi; tidak ada materi baru yang diperkenalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh bab dan menjadi jembatan ke studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), peta isi Bab 5 sampai Bab 8. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap buku ini sudah memuat seluruh pemakaian integral, sehingga pembaca berhenti sebelum aplikasinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menghitung Akumulasi Langkah demi Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab terakhir ini menyatukan seluruh isi buku pada enam kasus. Setiap kasus disusun dengan urutan tetap: memahami besaran, memilih alat, menghitung, memeriksa, lalu melaporkan.</p>

  <details>
  <summary><h3>A. Kasus satu: akumulasi dari laju yang diketahui rumusnya</h3></summary>

  <p><strong>Catatan:</strong> Laju yang diketahui rumusnya diintegrasikan pada selang yang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akumulasi dari laju berbentuk rumus, lalu memeriksa hasilnya melalui satuan dan apitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan: besaran, alat, hitung, periksa, laporkan</li>
    <li>Satuan hasil sebagai hasil kali satuan laju dan waktu</li>
    <li>Kasus laju 3t² liter per menit pada [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju yang diketahui rumusnya diintegrasikan pada selang yang diminta. Pemeriksaan satuan dan apitan memastikan hasilnya masuk akal sebelum dilaporkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan besarannya, lalu integrasikan lajunya, kemudian periksa satuan dan besarnya, misalnya laju 3t² pada [0, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju 3t² liter per menit pada [0, 2] menghasilkan akumulasi 8 liter. Latihan: hitung akumulasi laju 4t pada [0, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah aturan baru; seluruh alat sudah dibahas pada Bab 7 sampai Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan menjadi kasus pembuka. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 kasus akumulasi. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan laju dengan waktu tanpa integrasi, sehingga laju yang berubah diperlakukan sebagai tetap.</p>

  </details>

  <details>
  <summary><h3>B. Kasus dua: akumulasi dari data laju terukur</h3></summary>

  <p><strong>Catatan:</strong> Data laju yang terukur pada beberapa waktu tidak memberi nilai tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir akumulasi dari tabel laju, lalu menyatakan ketelitiannya melalui pengapit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksiran melalui jumlah kiri dan kanan</li>
    <li>Pengapit sebagai pernyataan ketelitian</li>
    <li>Kasus laju terukur setiap menit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data laju yang terukur pada beberapa waktu tidak memberi nilai tepat. Penaksiran jumlah kiri dan kanan mengapit akumulasi sebenarnya, dan pengapit itulah yang dilaporkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun data, lalu hitung jumlah kiri dan kanan, kemudian apit hasilnya, misalnya data setiap menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data 2, 3, 5, 4 pada t = 0, 1, 2, 3 (3 selang berlebar Δt = 1) memberi jumlah kiri 1·(2 + 3 + 5) = 10 dan jumlah kanan 1·(3 + 5 + 4) = 12, sehingga akumulasinya terapit di antaranya. Latihan: hitung pengapit untuk data 1, 4, 6, 3 pada t = 0, 1, 2, 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan kurva atau regresi; di sini akumulasi ditaksir langsung dari data diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab C dan menjadi kasus kedua. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.4 akumulasi dari data. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka tanpa pengapit, sehingga pembaca mengira hasilnya tepat.</p>

  </details>

  <details>
  <summary><h3>C. Kasus tiga: perpindahan dan jarak pada gerak bolak-balik</h3></summary>

  <p><strong>Catatan:</strong> Gerak yang berbalik arah memberi perpindahan yang lebih kecil daripada jarak tempuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perpindahan dari jarak tempuh pada satu grafik kecepatan, lalu menghitung keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan sebagai integral bertanda</li>
    <li>Jarak tempuh sebagai integral nilai mutlak</li>
    <li>Kasus kecepatan 4 lalu −2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak yang berbalik arah memberi perpindahan yang lebih kecil daripada jarak tempuh. Keduanya dihitung dari kecepatan yang sama dengan perlakuan tanda yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik balik, lalu hitung kedua besaran, kemudian bandingkan hasilnya, misalnya kecepatan 4 lalu −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kecepatan 4 m/det selama 2 detik lalu −2 m/det selama 3 detik memberi perpindahan 2 m dan jarak tempuh 14 m. Latihan: hitung keduanya untuk kecepatan 3 lalu −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak dua dimensi; bentuk itu menjadi bahan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 14 Subbab A dan B dan menjadi kasus ketiga. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.4 kasus gerak. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perpindahan sama dengan jarak tempuh, sehingga gerak yang berbalik arah tidak terhitung.</p>

  </details>

  <details>
  <summary><h3>D. Kasus empat: integran sepotong pada soal nyata</h3></summary>

  <p><strong>Catatan:</strong> Laju yang rumusnya berganti menuntut pemecahan integral di titik ganti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akumulasi dari laju yang rumusnya berganti, lalu memeriksa sambungan dan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ganti rumus sebagai batas pemecahan</li>
    <li>Pemeriksaan hasil per bagian</li>
    <li>Kasus laju 2t lalu 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju yang rumusnya berganti menuntut pemecahan integral di titik ganti. Pemeriksaan per bagian menjaga agar kedua rumus dipakai pada selang yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik ganti, lalu pecah integral, kemudian jumlahkan hasilnya, misalnya laju 2t pada [0, 1] lalu 6 pada [1, 3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju 2t pada [0, 1] lalu 6 pada [1, 3] memberi akumulasi 1 + 12 = 13. Latihan: hitung untuk laju 3t lalu 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju dengan lebih dari dua rumus; polanya sama dan diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 12 Subbab A dan menjadi kasus keempat. Sumber: Boelkins, Austin, dan Schlicker, <em>Active Calculus</em> 2e (2025), §4.3 laju sepotong. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus untuk seluruh selang, sehingga bagian yang memakai rumus lain dihitung salah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus lima: memilih antara penilaian dan numerik</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan alat bergantung pada ketersediaan antiturunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat yang tepat pada dua integral berbeda, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penilaian untuk integran dengan antiturunan tersedia</li>
    <li>Numerik untuk integran tanpa antiturunan tertutup</li>
    <li>Kasus ∫₁² (1/x²) dx dan ∫₁² (sin x)/x dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan alat bergantung pada ketersediaan antiturunan. Alat yang salah membuat pekerjaan tidak selesai atau ketelitiannya tidak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa antiturunannya, lalu pilih alat, kemudian hitung dan periksa, misalnya (sin x)/x memerlukan numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₁² (1/x²) dx dinilai tepat sebagai [−1/x]₁² = 1/2, sedangkan ∫₁² (sin x)/x dx dihampiri dengan aturan trapesium T₂ = 0,5·(½ sin 1 + (sin 1,5)/1,5 + ¼ sin 2) ≈ 0,6565. Latihan: pilih alat dan hitung ∫₀¹ e^{x} dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung deret hampiran (sin x)/x; deret Taylor menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan Bab 16 dan menjadi kasus kelima. Sumber: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §3.6 pemilihan alat numerik. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penilaian pada integran yang antiturunannya tidak tertutup, sehingga pekerjaan tidak pernah selesai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus enam: laporan akumulasi dan daftar periksa</h3></summary>

  <p><strong>Catatan:</strong> Laporan akumulasi yang lengkap memuat besaran yang dicari, model lajunya, perhitungan, pemeriksaan, dan tafsiran hasilnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan akumulasi yang lengkap, lalu memeriksanya dengan daftar periksa sebelum diserahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam butir daftar periksa laporan akumulasi</li>
    <li>Susunan laporan: besaran, model, hitung, periksa, tafsir</li>
    <li>Kasus laporan lengkap untuk satu laju</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan akumulasi yang lengkap memuat besaran yang dicari, model lajunya, perhitungan, pemeriksaan, dan tafsiran hasilnya. Daftar periksa menjaga agar tidak ada bagian yang tertinggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan besarannya, lalu model dan perhitungannya, kemudian pemeriksaan dan tafsirannya, misalnya laporan untuk laju 3t².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk laju 2t + 1 liter/menit pada [0, 4] memuat hasil [t² + t]₀⁴ = 20 liter beserta pemeriksaan satuannya. Latihan: susun laporan lengkap untuk laju 4t pada [0, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan format baku; susunan yang dianjurkan bersifat praktis dan dapat disesuaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan menutup Buku 10 secara keseluruhan. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §5.4 pedoman pelaporan akumulasi. Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan laporan tanpa daftar periksa, sehingga satuan dan selang sering tertinggal.</p>

  </details>

  <details>
  <summary><h3>G. Penutup: kesiapan menuju teknik integrasi</h3></summary>

  <p><strong>Catatan:</strong> Buku ini melatih tiga hal: membaca integral, menilainya, dan menghampirinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kesiapan dirinya untuk Buku 11 berdasarkan daftar kemampuan yang sudah dilatih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuh kemampuan hasil belajar Buku 10</li>
    <li>Tanda kesiapan sebelum masuk Buku 11</li>
    <li>Latihan mandiri sebagai penutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini melatih tiga hal: membaca integral, menilainya, dan menghampirinya. Pembaca yang menguasai ketiganya siap mempelajari teknik integrasi yang lebih rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa daftar kemampuan, lalu tandai yang belum mantap, kemudian kerjakan latihan tambahan pada topik itu, misalnya menilai integral dengan substitusi tanpa bantuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji kesiapan dengan menilai ∫₀¹ 2xe^{x²} dx melalui u = x² menjadi [eᵘ]₀¹ = e − 1 ≈ 1,7183, lalu membandingkannya dengan aturan trapesium T₂ = 0,5·(0/2 + e^{0,25} + (2e)/2) ≈ 2,0012. Latihan: nilai ∫₀¹ 3x²e^{x³} dx dan bandingkan dengan T₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi ujian akhir; penilaian dilakukan melalui latihan mandiri dan pemeriksaan diri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Buku 10 dan menyerahkan pembaca ke Buku 11 sampai Buku 14. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), penutup Bab 5. Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §1.5 dan §3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Merasa siap karena pernah membaca, padahal belum pernah menilai integral dengan substitusi tanpa contoh.</p>

  </details>

</details>
