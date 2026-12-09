<h1>Integral Tentu dan Teorema Dasar Kalkulus: Jumlah Riemann, Akumulasi, dan Integrasi Numerik</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun integral tentu dari jumlah Riemann, seluruh sifat dasarnya, teorema dasar kalkulus beserta tafsiran akumulasi, dan integrasi numerik pada tingkat dasar. Teknik integrasi menjadi milik Buku 11, integral tak wajar menjadi milik Buku 12, aplikasi geometri menjadi milik Buku 13, dan aplikasi fisika menjadi milik Buku 14. Bukti formal epsilon-delta atas teorema di sini tidak dituntut dan menjadi bahan Buku 39.</p>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku “Integral Tentu dan Teorema Dasar Kalkulus” menguraikan 20 bab berikut: Bab 1 Luas sebagai Batas Jumlah: Gagasan Awal; Bab 2 Jumlah Riemann Kiri, Kanan, dan Tengah; Bab 3 Definisi Integral Tentu melalui Batas Jumlah; Bab 4 Sifat Integral Tentu dan Tafsir Luas Bertanda; Bab 5 Penaksiran Nilai Integral dan Sifat Perbandingan; Bab 6 Teorema Dasar Kalkulus Bagian Pertama: Fungsi Akumulasi; Bab 7 Teorema Dasar Kalkulus Bagian Kedua: Penilaian melalui Antiturunan; Bab 8 Turunan Integral dengan Batas Bervariabel; Bab 9 Teorema Perubahan Total dan Tafsiran Akumulasi; Bab 10 Substitusi pada Integral Tentu dan Penggantian Batas; Bab 11 Simetri, Fungsi Ganjil-Genap, dan Integran Bernilai Mutlak; Bab 12 Integran Sepotong dan Titik Pemecah Selang; Bab 13 Membaca Integral dari Grafik Laju dan Grafik Turunan; Bab 14 Kecepatan Rata-Rata, Jarak, dan Nilai Sesaat; Bab 15 Integrasi Numerik: Aturan Titik Tengah dan Trapesium; Bab 16 Integrasi Numerik: Aturan Simpson dan Batas Galat; Bab 17 Nilai Rata-Rata Fungsi dan Teorema Nilai Rata-Rata Integral; Bab 18 Kesalahan Umum Penilaian Integral Tentu; Bab 19 Tinjauan Terpadu Teorema Dasar Kalkulus; Bab 20 Studi Kasus: Menghitung Akumulasi Langkah demi Langkah. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 13 Aplikasi Integral pada Luas, Volume, dan Panjang Kurva, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 08 pada rumpun 01. Fondasi dan Kalkulus Diferensial memuat prasyarat yang dipakai, yaitu limit, kekontinuan, dan seluruh aturan diferensiasi.</p>

<details>
<summary><h2>Bab 1: Luas sebagai Batas Jumlah: Gagasan Awal</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menetapkan gagasan yang menopang seluruh buku: daerah yang bentuknya tidak dikenal didekati dengan potongan persegi panjang, lalu jumlahnya dirapatkan. Penekanannya pada gagasan, bukan pada perhitungan.</p>

  <details>
  <summary><h3>A. Menaksir luas daerah di bawah kurva dengan persegi panjang</h3></summary>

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
  <p>Subbab ini memakai luas persegi panjang sekolah menengah dan menjadi dasar seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.1 masalah luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran sama dengan luas sebenarnya, sehingga selisih akibat potongan tidak pernah diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa taksiran bawah dan atas mengapit luas</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi gagasan pengapitan pada Bab 3. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 taksiran bawah dan atas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua taksiran selalu sama, sehingga pengapitan tidak dipakai untuk memeriksa hasil.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh penyempitan potongan pada selisih taksiran</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi gagasan batas pada Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 penyempitan potongan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan taksiran sudah tepat karena potongannya banyak, tanpa memeriksa selisih kedua taksiran.</p>

  </details>

  <details>
  <summary><h3>D. Jarak tempuh sebagai jumlah potongan laju</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi jembatan ke tafsiran akumulasi Bab 9. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.1 masalah jarak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan laju tanpa mengalikannya dengan lebar waktu, sehingga satuannya menjadi laju, bukan jarak.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah yang tidak dapat diukur dengan rumus sekolah</h3></summary>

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
  <p>Subbab ini menutup Bab 1 dan menjadi alasan keberadaan seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.1 daerah dengan batas lengkung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerah pada daerah lengkung karena tidak ada rumus sekolah, padahal pendekatan potongan tetap tersedia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Jumlah Riemann Kiri, Kanan, dan Tengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi nama dan notasi pada gagasan Bab 1. Tiga pilihan titik sampel dibandingkan, lalu dipakai untuk membaca ketelitian taksiran secara kualitatif.</p>

  <details>
  <summary><h3>A. Notasi jumlah Riemann dan tiga pilihan titik sampel</h3></summary>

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
  <p>Subbab ini memakai Bab 1 Subbab B dan menjadi dasar Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 notasi jumlah Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lebar potongan dengan banyaknya potongan, sehingga jumlahnya menjadi n kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah kiri dan kanan pada fungsi naik dan turun</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi gagasan pengapitan yang dipakai pada Bab 5. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 jumlah kiri dan kanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah kiri selalu taksiran bawah, padahal pada fungsi turun kedudukannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Jumlah tengah dan ketelitiannya yang lebih baik</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi dasar aturan titik tengah pada Bab 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.2 jumlah tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah tengah selalu tepat, sehingga tidak ada pemeriksaan tambahan yang dilakukan.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang berubah arah di dalam selang</h3></summary>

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
  <p>Contoh: pada selang yang memuat puncak, jumlah kiri bagian pertama menjadi taksiran bawah dan bagian kedua menjadi taksiran atas. Latihan: pecah selang untuk fungsi dengan titik balik di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan banyak titik balik; fungsi semacam itu dipecah dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 12. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.1 fungsi berubah arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu jenis jumlah untuk seluruh selang yang berubah arah, sehingga pengapitan luas tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Memilih banyak potongan untuk ketelitian yang ditargetkan</h3></summary>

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
  <p>Subbab ini memakai Subbab C dan menjadi pratinjau bab integrasi numerik. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 pemilihan banyak potongan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan banyak potongan tanpa menghitung selisih, sehingga ketelitiannya tidak pernah diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Definisi Integral Tentu melalui Batas Jumlah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan integral tentu sebagai batas jumlah Riemann ketika banyak potongan menuju tak hingga. Definisi itu menjadi rujukan seluruh perhitungan pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Definisi batas jumlah dan notasi integral tentu</h3></summary>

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
  <p>Subbab ini memakai Bab 2 Subbab A dan menjadi definisi pokok seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 definisi integral tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas jumlah tanpa menyebut batas bawah dan batas atas, sehingga integralnya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah Riemann sebagai hampiran dan batas sebagai nilai</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi dasar sifat pada Bab 4. Sumber: Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 batas jumlah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu jumlah Riemann berhingga sudah sama dengan integral tentu, sehingga nilai n diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi yang terintegralkan dan yang tidak</h3></summary>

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
  <p>Contoh: fungsi tangga bernilai 0 lalu 1 pada [0, 1] terintegralkan dengan nilai 1, sedangkan 1/x tidak terbatas di 0. Latihan: tentukan keterintegralan fungsi bernilai 2 kecuali di satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral fungsi tak terbatas; bentuk itu menjadi bahan Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi batas kejujuran definisi. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 keterintegralan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi terintegralkan, sehingga fungsi tak terbatas dipaksa masuk ke definisi.</p>

  </details>

  <details>
  <summary><h3>D. Nilai integral tentu sebagai bilangan bertanda</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi bekal tafsiran Bab 4 dan Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.3 luas bertanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral tentu selalu positif karena dianggap luas, sehingga tanda hasilnya diabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: integral dengan batas terbalik dan batas sama</h3></summary>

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
  <p>Subbab ini menutup Bab 3 dan menjadi sifat pertama pada Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 sifat batas terbalik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif pada integral berbatas terbalik karena dianggap luas, sehingga hasilnya salah tanda.</p>

  </details>

</details>
