<h1>Integral Lipat Dua dan Tiga</h1>

<p><strong>Catatan:</strong> Batas: integral lipat dua dan tiga — konsep, iterasi, dan teorema pemindahan peubah; sistem koordinat khusus menjadi milik Buku 20, integral garis-permukaan menjadi milik Buku 21 dan 24, probabilitas peubah banyak menjadi milik cabang Probabilitas.</p>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyusun akumulasi dua dan tiga dimensi mulai dari jumlah Riemann ganda, penulisan batas wilayah, teorema Fubini, sifat serta penaksiran, luas dan volume, perubahan peubah dengan Jacobian, massa dan pusat massa bidang, integral lipat tiga beserta pertukaran urutannya, pemecahan wilayah, kesalahan umum, pengantar kuadratur tensor, latihan terpadu dua dan tiga dimensi, tinjauan, peta keputusan, aplikasi terpadu, studi kasus domain terpotong, serta latihan lintas topik dengan verifikasi akhir.</p>

<details>
<summary><h2>Bab 1: Integral Lipat Dua sebagai Akumulasi Dua Arah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa evaluasi iteratif dan tanpa perubahan koordinat; keduanya dibangun pada Bab 2 sampai Bab 4 dan Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini menafsirkan integral lipat dua sebagai penjumlahan akumulatif pada luas bidang dan tebalnya.</p>

  <details>
  <summary><h3>A. Akumulasi pada satu persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akumulasi dua arah pada persegi panjang, lalu menuliskannya sebagai jumlah Riemann ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian persegi panjang menjadi msn subpersegi</li>
    <li>Jumlah Riemann ganda dan titik contoh</li>
    <li>Contoh f(x, y) = 4 − x − y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat dua menjumlahkan nilai fungsi pada potongan luas yang kecil-kecil, bukan pada potongan garis. Karena itu penjumlahannya berlapis: satu lapis untuk arah x dan satu lapis untuk arah y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi persegi panjangnya menjadi kisi, lalu pilih satu titik contoh pada setiap sel, kemudian jumlahkan nilai fungsi dikali luas sel, misalnya 4 − x − y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 4 − x − y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1 dihampiri 0,5·(3,25 + 2,75 + 2,25 + 1,75) = 5 dengan kisi 2 × 2, dan nilai itu kebetulan sama dengan nilai eksaknya karena fungsinya linear. Latihan: hampiri akumulasi f(x, y) = x + y pada persegi 0 ≤ x, y ≤ 1 dengan kisi 2 × 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung galat hampiran; batas galat dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai jumlah Riemann satu peubah Buku 10 Bab 1 dan luas persegi Buku 01 Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 integral lipat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai fungsi tanpa mengalikannya dengan luas sel, sehingga hasilnya kehilangan satuan luas.</p>

  </details>

  <details>
  <summary><h3>B. Arti geometris: volume bertanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan integral lipat dua sebagai volume bertanda, lalu menjelaskan tanda negatifnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume di atas bidang xy untuk fungsi positif</li>
    <li>Volume bertanda bila fungsi bernilai negatif</li>
    <li>Contoh f(x, y) = 6 − x − y pada 0 ≤ x, y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat dua fungsi positif sama dengan volume benda antara permukaan dan bidang xy. Bila fungsinya negatif pada sebagian wilayah, bagian itu menyumbang volume bertanda negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda fungsi pada wilayahnya, lalu pisahkan bagian positif dan negatif, kemudian jumlahkan keduanya, misalnya 6 − x − y tetap positif pada persegi 0 ≤ x, y ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 6 − x − y pada 0 ≤ x, y ≤ 2 bernilai 24 − 4 − 4 = 16, yaitu volume prisma terpotong. Latihan: tentukan bagian wilayah tempat f(x, y) = 2 − x − y bernilai negatif pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang permukaannya memotong dirinya sendiri; seluruh contoh memakai grafik fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume benda putar Buku 13 Bab 2 dan permukaan grafik Buku 15 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral lipat dua pada persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut hasil integral sebagai volume padahal fungsinya negatif pada sebagian wilayah.</p>

  </details>

  <details>
  <summary><h3>C. Satuan dan tafsir besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan satuan hasil integral lipat dua, lalu mencocokkannya dengan besaran yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan fungsi dikali satuan luas</li>
    <li>Tafsir massa, muatan, dan laju</li>
    <li>Contoh kepadatan 3 kg/m² pada luas 4 m²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil integral lipat dua adalah satuan fungsi dikali satuan luas. Karena itu integral lipat dua dapat menyatakan massa, muatan, atau besaran lain yang terakumulasi pada bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan fungsinya, lalu kalikan dengan satuan luas, kemudian cocokkan dengan besaran yang dicari, misalnya 3 kg/m² pada luas 4 m² memberi 12 kg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan tetap 3 kg/m² pada pelat seluas 4 m² menghasilkan massa 12 kg melalui integral lipat dua fungsi tetap. Latihan: tentukan satuan hasil integral fungsi bersatuan °C pada luas bersatuan m².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kepadatan Buku 16 Bab 14 dan besaran terakumulasi Buku 14 Bab 1. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Double Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sebagai satuan fungsi saja, sehingga besaran yang dilaporkan tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Sifat dasar yang langsung terbaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat dasar integral lipat dua, lalu menjelaskan alasannya lewat penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelinearan terhadap penjumlahan fungsi</li>
    <li>Ketaksamaan untuk fungsi yang lebih besar</li>
    <li>Contoh f(x, y) = 2 dan g(x, y) = x pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat dua bersifat linear: jumlah dua fungsi terintegral sama dengan jumlah integral keduanya. Sifat itu langsung terbaca dari penjumlahan nilai pada setiap sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan fungsinya menjadi suku-suku, lalu integralkan tiap suku, kemudian jumlahkan hasilnya, misalnya 2 + x pada persegi satuan memberi 2 + 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi 0 ≤ x, y ≤ 1, integral f + g dengan f = 2 dan g = x bernilai 2 + 0,5 = 2,5. Latihan: hitung integral 3 − y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal kelinearan; sifat itu diturunkan dari sifat penjumlahan berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kelinearan integral tentu Buku 10 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 integral lipat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan suku yang memuat peubah silang lalu mengintegralkannya seolah-olah fungsi tetap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi tetap pada wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral fungsi tetap pada wilayah berlubang, lalu menjelaskan peran luas bersihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas wilayah dikurangi luas lubang</li>
    <li>Fungsi tetap yang dapat dikeluarkan dari integral</li>
    <li>Contoh cakram berjari-jari 2 berlubang jari-jari 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi tetap, integral lipat dua sama dengan nilai fungsi dikali luas wilayah. Untuk wilayah berlubang, luas yang dipakai adalah luas bersih, yaitu luas wilayah dikurangi luas lubangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas wilayah luarnya, lalu kurangi luas lubangnya, kemudian kalikan dengan nilai fungsinya, misalnya cakram 2π·4 dikurangi π·1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan tetap 5 pada cincin 1 ≤ x² + y² ≤ 4 memberi massa 5·(4π − π) = 15π. Latihan: hitung integral fungsi tetap 2 pada cincin 1 ≤ x² + y² ≤ 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang yang terletak di tepi wilayah; bentuk itu dipecah menjadi dua bagian pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas lingkaran Buku 01 Bab 10 dan sifat fungsi tetap Subbab D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral lipat dua pada persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas cakram luar tanpa mengurangi lubang, sehingga hasilnya kelebihan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Evaluasi dengan Integrasi Berurutan dan Batas Konstan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa batas yang bergantung peubah dan tanpa pertukaran urutan; keduanya dibahas pada Bab 3 dan Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral lipat dua dengan mengintegrasikan bertahap terhadap tiap peubah.</p>

  <details>
  <summary><h3>A. Integral dalam dan integral luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan integral dalam dari integral luar, lalu menyebutkan peubah yang dibekukan pada tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral dalam terhadap satu peubah</li>
    <li>Peubah lain diperlakukan sebagai tetapan</li>
    <li>Contoh integral x y terhadap y lalu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral berurutan dikerjakan dari dalam ke luar. Pada integral dalam, peubah integrasinya bergerak sedangkan peubah lain diperlakukan sebagai tetapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan integral dalam dengan membekukan peubah lain, lalu masukkan hasilnya ke integral luar, kemudian evaluasi, misalnya x y pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi 0 ≤ x, y ≤ 1, integral x y terhadap y memberi x/2, lalu terhadap x memberi 1/4. Latihan: hitung integral x + y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang tidak memiliki antiturunan dasar; kasus itu masuk Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral tentu Buku 10 Bab 2 dan turunan parsial Buku 16 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 integral berurutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan kedua peubah sekaligus, sehingga hasilnya kehilangan satu tahap evaluasi.</p>

  </details>

  <details>
  <summary><h3>B. Batas konstan pada persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang batas konstan pada persegi panjang, lalu mengevaluasi hasilnya secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dalam berupa konstanta</li>
    <li>Batas luar juga berupa konstanta</li>
    <li>Contoh x² y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persegi panjang, kedua batas berupa konstanta sehingga urutan pengerjaan bebas. Hasil integral dalam menjadi fungsi satu peubah yang kemudian diintegralkan pada batas luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pasang batas dalam, lalu evaluasi pada batas itu, kemudian pasang batas luar, misalnya x² y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3 bernilai (8/3)·(9/2) = 12. Latihan: hitung x y² pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persegi panjang yang batasnya tak hingga; bentuk itu menjadi integral tak wajar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas integral tentu Buku 10 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral berulang pada persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar batas ke peubah yang salah, sehingga hasil evaluasinya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Memisahkan integran yang berbentuk hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan integran hasil kali dua fungsi satu peubah, lalu mengevaluasi kedua integral terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk f(x) g(y) pada persegi</li>
    <li>Pemisahan menjadi dua integral tentu</li>
    <li>Contoh x² y³ pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persegi panjang, integran berbentuk hasil kali fungsi satu peubah dapat dipisah menjadi hasil kali dua integral tentu. Pemisahan itu hanya berlaku bila batasnya konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan faktornya, lalu integralkan masing-masing, kemudian kalikan hasilnya, misalnya x² y³ pada persegi satuan memberi (1/3)(1/4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² y³ pada 0 ≤ x, y ≤ 1 bernilai 1/12 setelah dipisah menjadi dua integral. Latihan: hitung x y² pada persegi 0 ≤ x ≤ 2, 0 ≤ y ≤ 1 dengan cara pemisahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemisahan pada batas bergantung peubah; bentuk itu harus dikerjakan berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kelinearan Subbab D Bab 1. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan integral pada wilayah yang batasnya bergantung peubah, sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Urutan pengerjaan dan penulisan dA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan pengerjaan, lalu menuliskan dA sesuai urutan yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan dx dy dan dy dx</li>
    <li>Kesesuaian urutan dengan lambang diferensial</li>
    <li>Contoh menuliskan ulang satu integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lambang dA pada integral lipat dua dapat ditulis dx dy atau dy dx sesuai urutan pengerjaan. Urutan lambang harus sesuai urutan integral, mulai dari yang paling dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan urutan yang dipilih, lalu tulis lambang diferensialnya dari dalam ke luar, kemudian evaluasi, misalnya dy dx berarti y lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi satuan, penulisan dy dx dan dx dy memberi nilai yang sama 1/4 untuk integran x y. Latihan: tuliskan ulang integral x² y pada persegi 0 ≤ x, y ≤ 2 dengan urutan berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pertukaran urutan pada batas bergantung peubah; syaratnya dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai notasi diferensial Buku 09 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 integral berurutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan dx dy tetapi mengevaluasi terhadap y lebih dahulu, sehingga pembacaannya bertentangan.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan taksiran kasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral berurutan dengan taksiran kasar, lalu memperbaiki hasil yang menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari nilai terkecil dan terbesar integran</li>
    <li>Perbandingan hasil dengan luas wilayah</li>
    <li>Contoh x y pada persegi satuan dengan hasil 0,25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral berurutan diperiksa dengan mengalikan luas wilayah dengan nilai integran terkecil dan terbesarnya. Hasil yang berada di luar selang itu pasti salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai terkecil dan terbesar integran, lalu kalikan dengan luas wilayah, kemudian bandingkan, misalnya x y pada persegi satuan terletak antara 0 dan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 0,25 untuk x y pada persegi satuan masuk akal karena terletak antara 0 dan 1. Latihan: periksa hasil 2,5 untuk integran 4 − x − y pada persegi 0 ≤ x, y ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran dipakai hanya sebagai pemeriksa kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai ketaksamaan Subbab D Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 integral berulang pada persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil di luar selang taksiran karena langkah aljabarnya tampak rapi.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: batas yang tertukar pada persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas tertukar, lalu memperbaikinya tanpa mengubah nilainya pada persegi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan dalam yang tertukar</li>
    <li>Akibatnya pada persegi dan pada wilayah lain</li>
    <li>Contoh batas 0 sampai 3 untuk x pada persegi 0 ≤ x ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persegi panjang, menukar batas luar dan dalam menghasilkan nilai berbeda karena batas itu milik peubah yang berbeda. Kekeliruan itu dikenali dari ketidaksesuaian batas dengan peubahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah tiap batas, lalu cocokkan dengan lambang diferensialnya, kemudian perbaiki, misalnya batas 0 sampai 2 hanya untuk x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 3, menukar batas y menjadi 0 sampai 2 mengubah hasil 12 menjadi 16/3 ≈ 5,33. Latihan: hitung dampak penukaran pada integran x² y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang memang bergantung peubah; kekeliruan itu dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian batas konstan. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas luar dan dalam dapat ditukar bebas, sehingga nilai integralnya berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas Berganda yang Bergantung Peubah</h2></summary>

<p><strong>Batas bab:</strong> Batas luar wajib berupa konstanta; bila masih memuat peubah, penulisan batasnya belum selesai dan urutannya perlu disusun ulang.</p>

<p><strong>Catatan:</strong> Bab ini menangani batas luar yang memuat peubah lain melalui integrasi berurutan yang benar. Bentuk batas ditulis eksplisit sebagai integral luar dx dari a sampai b berisi integral dalam dy dari g1(x) sampai g2(x) beserta analog tiga dimensinya, tanpa peubah lain tersisa pada batas integral luar yang dievaluasi.</p>

  <details>
  <summary><h3>A. Bentuk baku batas bergantung peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk baku batas bergantung peubah, lalu memeriksa batas luarnya konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral luar dx dari a sampai b</li>
    <li>Integral dalam dy dari g1(x) sampai g2(x)</li>
    <li>Contoh y dari x sampai x² pada x dari 0 sampai 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bergantung peubah ditulis dengan integral luar berbatas konstanta dan integral dalam berbatas fungsi peubah luar. Semua peubah pada batas dalam sudah terikat oleh batas luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan peubah luar, lalu nyatakan batas dalam sebagai fungsi peubah luar, kemudian tuliskan integralnya, misalnya y dari x sampai x² dengan x dari 0 sampai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral dengan y dari x sampai x² dan x dari 0 sampai 1 bernilai ∫₀¹ (x² − x) dx = −1/6 untuk integran tetap 1, dan tanda negatif itu menandakan kedua batasnya tertukar. Latihan: hitung integral yang sama dengan batas y dari x² sampai x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tidak dapat ditulis dengan satu pasang batas; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 2 dan grafik fungsi Buku 02 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 batas bergantung peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas luar yang masih memuat peubah, sehingga hasil akhirnya bergantung pada peubah bebas.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan batas dari gambar wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas dari gambar wilayah, lalu memindahkan gambar itu menjadi dua ketaksamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan sisi kiri dan kanan wilayah</li>
    <li>Pembacaan sisi bawah dan atas</li>
    <li>Contoh wilayah antara y = x dan y = x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral dibaca dari gambar wilayah: batas bawah dan atas menjadi batas integral dalam, sedangkan batas kiri dan kanan menjadi batas integral luar. Kedua pasang batas itu harus saling cocok di titik potongnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu baca batas bawah dan atas, kemudian tentukan batas kiri dan kanannya, misalnya wilayah antara y = x dan y = x² dari x = 0 sampai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 1 memiliki batas dalam y dari x² sampai x. Latihan: gambar wilayah antara y = 0 dan y = 4 − x² pada 0 ≤ x ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang sisinya berupa kurva tertutup penuh; bentuk itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gambar daerah Buku 15 Bab 1 dan pertidaksamaan Buku 01 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 batas wilayah umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas atas dan bawah dari sisi kiri dan kanan, sehingga kedua batasnya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi berurutan dengan batas fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral dengan batas fungsi, lalu menyederhanakan hasil integral dalamnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi batas fungsi ke antiturunan</li>
    <li>Penyederhanaan sebelum integral luar</li>
    <li>Contoh x + y dengan y dari 0 sampai x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral dalam, batas fungsi disubstitusikan ke antiturunannya sehingga hasilnya masih memuat peubah luar. Hasil itu disederhanakan lebih dahulu sebelum diintegralkan pada batas luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan terhadap peubah dalam, lalu substitusikan kedua batas fungsinya, kemudian sederhanakan, misalnya x + y dengan y dari 0 sampai x memberi x² + x²/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x + y dengan y dari 0 sampai x dan x dari 0 sampai 1 bernilai ∫₀¹ (3x²/2) dx = 1/2. Latihan: hitung integran 2x y dengan batas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang menghasilkan bentuk akar; bentuk itu dibahas pada latihan Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan antiturunan Buku 09 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian penentuan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan batas fungsi ke integral luar, sehingga hasilnya memuat peubah yang seharusnya sudah hilang.</p>

  </details>

  <details>
  <summary><h3>D. Analog tiga dimensi: dua batas dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun analog tiga dimensi, lalu memastikan hanya batas terluar yang konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral luar dx dengan batas konstanta</li>
    <li>Dua batas dalam yang bergantung peubah luar</li>
    <li>Contoh z dari 0 sampai x y dengan y dari 0 sampai x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral lipat tiga, dua batas dalam boleh bergantung peubah dan hanya batas terluar yang konstan. Setiap batas dalam hanya memuat peubah yang sudah ditetapkan oleh batas di luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan peubah terluar, lalu susun batas tengah, kemudian batas terdalam, misalnya z dari 0 sampai x y, y dari 0 sampai x, dan x dari 0 sampai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas z dari 0 sampai x y, y dari 0 sampai x, dan x dari 0 sampai 1 memberi volume 1/8 untuk integran tetap 1. Latihan: hitung volume dengan z dari 0 sampai x + y pada batas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan tiga lapis selain dz dy dx; urutan lain dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral lipat tiga Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 batas bergantung peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peubah y muncul pada batas z padahal y baru ditetapkan setelahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mengubah batas fungsi menjadi batas konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah batas fungsi menjadi batas konstan, lalu menjelaskan syarat yang harus dipenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian peubah agar batas menjadi konstan</li>
    <li>Faktor Jacobian yang menyertai penggantian</li>
    <li>Contoh x = u, y = u v</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas fungsi dapat diubah menjadi batas konstan melalui penggantian peubah. Penggantian itu menuntut faktor Jacobian agar luasnya tetap terhitung benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih penggantian yang meluruskan batas, lalu hitung Jacobiannya, kemudian tuliskan integral baru, misalnya x = u dan y = u v pada segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 0 ≤ y ≤ x ≤ 1 menjadi 0 ≤ u ≤ 1 dan 0 ≤ v ≤ 1 dengan Jacobian u. Latihan: tentukan penggantian untuk wilayah 0 ≤ y ≤ x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan penggantian yang rumit; faktor Jacobian dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penggantian peubah Buku 11 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 batas wilayah umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menghitung Jacobian, sehingga luas wilayahnya tidak lagi sesuai.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan batas dengan titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas dengan titik uji, lalu memastikan titik itu benar-benar berada di dalam wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik uji di dalam wilayah</li>
    <li>Pemeriksaan ketaksamaan batas</li>
    <li>Contoh titik (0,5; 0,6) pada wilayah antara y = x² dan y = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas yang benar selalu memuat titik uji dari wilayahnya. Titik di luar wilayah atau di luar batas menunjukkan bahwa salah satu ketaksamaan terbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik di dalam wilayah, lalu periksa kedua ketaksamaannya, kemudian perbaiki batas yang salah, misalnya (0,5; 0,6) berada antara x² = 0,25 dan x = 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0,5; 0,6) tidak berada di antara y = x² dan y = x, sehingga wilayahnya bukan yang dimaksud. Latihan: periksa titik (0,5; 0,3) pada wilayah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tidak terhubung; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pertidaksamaan Subbab B Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian penentuan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik uji di luar wilayah, sehingga batas yang salah tetap tampak benar.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: batas luar yang masih memuat peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki batas luar yang masih memuat peubah, lalu menuliskan ulang integralnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala batas luar tidak konstan</li>
    <li>Penyusunan ulang urutan integrasi</li>
    <li>Contoh y dari 0 sampai 2x pada x dari 0 sampai y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas luar yang masih memuat peubah menandakan penulisan batasnya belum selesai. Integral seperti itu harus disusun ulang dengan memilih peubah luar yang batasnya benar-benar konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas terluarnya, lalu pilih peubah luar lain, kemudian susun ulang batasnya, misalnya y luar dari 0 sampai 2 dengan x dalam dari y/2 sampai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas x dari 0 sampai y dengan y dari 0 sampai 2 sudah benar, sedangkan y dari 0 sampai 2x dengan x luar tidak sah. Latihan: susun ulang batas x dari y/2 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang batasnya tidak dapat diluruskan; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan menutup rangkaian batas bergantung peubah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 batas bergantung peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peubah tertinggal pada batas luar, sehingga hasil akhirnya bukan bilangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Wilayah Tipe I dan Tipe II serta Penulisan Batas</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perubahan koordinat dan tanpa wilayah berlubang yang rumit; keduanya dibahas pada Bab 8 dan Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini membedakan wilayah dibatasi fungsi vertikal dan horizontal beserta cara menuliskan batasnya.</p>

  <details>
  <summary><h3>A. Wilayah tipe I: dibatasi dua grafik vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah tipe I, lalu menuliskan batasnya sebagai integral berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah dan atas berupa fungsi x</li>
    <li>Batas kiri dan kanan berupa konstanta</li>
    <li>Contoh wilayah antara y = x² dan y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah tipe I dibatasi dua grafik fungsi x dengan batas kiri dan kanan berupa konstanta. Integralnya ditulis dengan integral dalam terhadap y dan integral luar terhadap x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas bawah dan atasnya, lalu pastikan keduanya fungsi x, kemudian tuliskan batasnya, misalnya y dari x² sampai 4 dengan x dari −2 sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x² dan y = 4 memiliki luas ∫₋₂² (4 − x²) dx = 32/3. Latihan: tentukan luas wilayah antara y = x² dan y = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang batas atasnya berganti fungsi di tengah; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas fungsi Bab 3 dan grafik parabola Buku 02 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 wilayah tipe I dan II.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas kiri dan kanan sebagai fungsi x, padahal keduanya harus konstanta.</p>

  </details>

  <details>
  <summary><h3>B. Wilayah tipe II: dibatasi dua grafik horizontal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah tipe II, lalu menuliskan batasnya dengan urutan terbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas kiri dan kanan berupa fungsi y</li>
    <li>Batas bawah dan atas berupa konstanta</li>
    <li>Contoh wilayah antara x = y² dan x = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah tipe II dibatasi dua grafik fungsi y dengan batas bawah dan atas berupa konstanta. Integralnya ditulis dengan integral dalam terhadap x dan integral luar terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas kiri dan kanannya, lalu pastikan keduanya fungsi y, kemudian tuliskan batasnya, misalnya x dari y² sampai 4 dengan y dari −2 sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara x = y² dan x = 4 memiliki luas ∫₋₂² (4 − y²) dy = 32/3, sama dengan luas pada Subbab A. Latihan: tentukan luas wilayah antara x = y² dan x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang sekaligus tipe I dan tipe II dengan batas berbeda; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan grafik fungsi Buku 02 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah tipe I dan tipe II.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas y untuk integral dalam x, sehingga kedua batasnya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah yang termasuk kedua tipe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tipe wilayah, lalu memilih tipe yang batasnya lebih sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan sudut dan sisi wilayah</li>
    <li>Perbandingan jumlah suku batas</li>
    <li>Contoh segitiga dengan titik (0, 0), (4, 0), dan (0, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah termasuk tipe I maupun tipe II, sehingga tipe yang dipilih bebas. Pilihannya didasarkan pada bentuk batas yang lebih sederhana, bukan pada kebiasaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah batasnya dapat ditulis sebagai fungsi x dan sebagai fungsi y, lalu bandingkan bentuknya, kemudian pilih yang lebih ringkas, misalnya segitiga dengan sisi miring 2x + 4y = 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0, 0), (4, 0), (0, 2) dapat ditulis dengan y dari 0 sampai 2 − x/2 atau x dari 0 sampai 4 − 2y. Latihan: hitung luasnya dengan kedua tipe.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada bentuk batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta persamaan garis Buku 01 Bab 9. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Double Integrals over General Regions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tipe tanpa memeriksa bentuk batasnya, sehingga muncul akar atau pecahan yang tidak perlu.</p>

  </details>

  <details>
  <summary><h3>D. Memecah wilayah menjadi beberapa bagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah wilayah menjadi beberapa bagian, lalu menjumlahkan integral tiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tempat batas atas berganti</li>
    <li>Penjumlahan integral pada bagian-bagiannya</li>
    <li>Contoh wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang batas atasnya berganti fungsi di tengah harus dipecah pada titik pergantiannya. Integral total adalah jumlah integral pada setiap bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik pergantian batasnya, lalu pecah wilayahnya, kemudian jumlahkan integralnya, misalnya batas berganti di x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 2 dipecah di x = 1 menjadi dua integral. Latihan: tentukan titik pergantian batas untuk wilayah antara y = 4 − x² dan y = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan lebih dari dua titik pergantian; bentuk itu dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan titik potong Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 wilayah tipe I dan II.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu integral untuk wilayah yang batas atasnya berganti, sehingga sebagian wilayahnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan batas dengan arah panah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas dengan arah panah, lalu memastikan batas dalam bergerak searah panahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panah vertikal untuk tipe I</li>
    <li>Panah horizontal untuk tipe II</li>
    <li>Contoh wilayah berbentuk segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dalam bergerak searah panah yang digambar pada wilayah: panah vertikal untuk tipe I dan panah horizontal untuk tipe II. Ujung panah menunjukkan batas masuk dan batas keluarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu gambar panah pada arah yang dipilih, kemudian baca batas masuk dan keluarnya, misalnya panah vertikal masuk di y = x² dan keluar di y = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada wilayah antara y = x² dan y = 4, panah vertikal masuk di y = x² dan keluar di y = 4. Latihan: gambar panah horizontal untuk wilayah yang sama dan baca batasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang panahnya keluar-masuk lebih dari sekali; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta gambar daerah Buku 15 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah tipe I dan tipe II.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas masuk dari ujung panah yang salah, sehingga kedua batasnya terbalik.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah yang tidak bertipe tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah yang tidak bertipe tunggal, lalu memilih cara penulisan yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah dengan lubang di tengah</li>
    <li>Wilayah dengan sisi melengkung tertutup</li>
    <li>Contoh cincin 1 ≤ x² + y² ≤ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah tidak dapat ditulis sebagai satu wilayah tipe I atau tipe II. Wilayah seperti itu ditulis sebagai selisih dua wilayah atau dipecah menjadi beberapa bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah wilayahnya berlubang, lalu tuliskan sebagai selisih wilayah luar dan dalam, kemudian hitung luasnya, misalnya cincin 1 ≤ x² + y² ≤ 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin 1 ≤ x² + y² ≤ 4 memiliki luas 4π − π = 3π lewat selisih dua cakram. Latihan: tentukan luas cincin 1 ≤ x² + y² ≤ 9 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah berlubang yang lubangnya tidak di tengah; bentuk itu memerlukan koordinat lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian tipe wilayah. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Double Integrals over General Regions*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu pasang batas pada wilayah berlubang, sehingga lubangnya ikut terhitung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema Fubini dan Kapan Urutan Boleh Ditukar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal teorema dan tanpa integral tak wajar; bukti dilewati dan integral tak wajar dibahas di Buku 12.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat aman pertukaran urutan integrasi dan akibatnya pada perhitungan.</p>

  <details>
  <summary><h3>A. Pernyataan teorema Fubini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema Fubini, lalu menyebutkan syarat yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan fungsi pada persegi panjang</li>
    <li>Kesamaan dua urutan integral</li>
    <li>Contoh x y pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Fubini menyatakan bahwa pada persegi panjang dengan fungsi kontinu, kedua urutan integrasi memberi nilai yang sama. Kesamaan itu berlaku karena penjumlahannya hanya berbeda urutan penambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan fungsinya, lalu hitung dengan satu urutan, kemudian periksa dengan urutan lain, misalnya x y pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x y pada 0 ≤ x, y ≤ 1 memberi 1/4 pada kedua urutan integrasi. Latihan: periksa kesamaan urutan untuk integran x² + y pada persegi 0 ≤ x, y ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema; pernyataannya dipakai sebagai izin bertukar urutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral berurutan Bab 2 dan kekontinuan Buku 03 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 teorema Fubini.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema Fubini tanpa memeriksa wilayah dan kekontinuannya, sehingga izin bertukar urutan tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Pertukaran urutan pada batas bergantung peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar urutan pada batas bergantung peubah, lalu menuliskan batas baru yang setara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggambaran ulang wilayah</li>
    <li>Batas baru hasil pertukaran</li>
    <li>Contoh segitiga 0 ≤ y ≤ x ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas bergantung peubah, pertukaran urutan menuntut penulisan ulang wilayahnya, bukan sekadar menukar lambang. Batas barunya dibaca dari gambar wilayah yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu baca batas baru menurut arah yang baru, kemudian tuliskan integralnya, misalnya 0 ≤ y ≤ x ≤ 1 menjadi x dari y sampai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 0 ≤ y ≤ x ≤ 1 ditulis dengan x dari y sampai 1 dan y dari 0 sampai 1. Latihan: tukar urutan pada wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang memerlukan pemecahan setelah ditukar; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan wilayah tipe I serta tipe II Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 teorema Fubini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lambang diferensial tanpa mengubah batasnya, sehingga wilayahnya ikut berubah.</p>

  </details>

  <details>
  <summary><h3>C. Pertukaran untuk menyederhanakan integran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan yang membuat integran dapat diintegralkan, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran yang sulit diintegralkan pada satu urutan</li>
    <li>Urutan lain yang membuat antiturunannya tersedia</li>
    <li>Contoh ∫₀¹∫ₓ¹ e^(−y²) dy dx</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran tidak memiliki antiturunan dasar pada satu urutan, tetapi dapat diintegralkan pada urutan lain. Pertukaran urutan dipakai untuk memperoleh antiturunan yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa urutan semula, lalu gambar wilayahnya, kemudian tukar urutannya dan evaluasi, misalnya e^(−y²) dengan segitiga 0 ≤ x ≤ y ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹∫ₓ¹ e^(−y²) dy dx ditukar menjadi ∫₀¹∫₀ʸ e^(−y²) dx dy sehingga bernilai (1 − e⁻¹)/2. Latihan: tukar urutan ∫₀¹∫₀ʸ x² dx dy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang tetap tanpa antiturunan dasar setelah ditukar; kasus itu diselesaikan secara numerik pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan eksponensial Buku 05 Bab 4. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals* dan *Fubini*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan tanpa memeriksa apakah antiturunannya benar-benar tersedia setelah ditukar.</p>

  </details>

  <details>
  <summary><h3>D. Kapan pertukaran tidak boleh dilakukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan pertukaran tidak boleh dilakukan, lalu menyebutkan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tidak kontinu pada wilayah</li>
    <li>Nilai kedua urutan yang berbeda</li>
    <li>Contoh fungsi dengan tanda berlawanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertukaran urutan tidak dijamin sah bila fungsinya tidak kontinu pada wilayahnya atau bila integralnya tak wajar. Pada keadaan itu kedua urutan dapat memberi nilai berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan fungsinya, lalu periksa apakah integralnya wajar, kemudian putuskan boleh atau tidak, misalnya fungsi dengan kutub di dalam wilayah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang memiliki kutub di dalam wilayah dapat memberi nilai berbeda pada dua urutan integrasi. Latihan: periksa kekontinuan 1/(x + y) pada persegi 0 ≤ x, y ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas contoh tanding yang rumit; contoh dibatasi pada fungsi dengan kutub sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral tak wajar Buku 12 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 teorema Fubini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pertukaran selalu sah karena hasilnya kebetulan sama pada contoh mudah.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil setelah pertukaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil setelah pertukaran, lalu memastikan wilayah dan nilai akhirnya tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan wilayah yang sama</li>
    <li>Pemeriksaan nilai akhir yang sama</li>
    <li>Contoh segitiga dengan hasil 1/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil pertukaran diperiksa dari dua hal: wilayahnya harus tetap sama dan nilai akhirnya harus sama. Bila salah satunya berubah, penulisan batas barunya keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa wilayahnya, lalu hitung nilai akhirnya, kemudian bandingkan dengan hasil urutan semula, misalnya segitiga dengan nilai 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x + y pada segitiga 0 ≤ x ≤ y ≤ 1 memberi 1/2 pada kedua urutan. Latihan: periksa hasil 1/3 untuk integran x y pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan gambar berskala; pemeriksaan dilakukan lewat batas dan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan pemeriksaan hasil Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 teorema Fubini.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa nilai akhirnya tanpa memeriksa wilayahnya, sehingga batas yang salah tetap lolos.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: pertukaran pada wilayah yang bercabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pertukaran pada wilayah bercabang, lalu memecahnya menjadi bagian yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah yang terbelah dua setelah ditukar</li>
    <li>Penjumlahan dua integral hasil pemecahan</li>
    <li>Contoh wilayah di atas y = x² dan di bawah y = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang setelah ditukar terbelah dua harus dipecah menjadi dua integral. Pemecahan itu dilakukan pada titik tempat batas kirinya berganti fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya pada arah baru, lalu cari titik pergantiannya, kemudian jumlahkan kedua integralnya, misalnya wilayah di atas y = x² dan di bawah y = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah 0 ≤ y ≤ 1 dengan x dari −√y sampai √y ditulis sebagai satu integral setelah ditukar. Latihan: tukar urutan pada wilayah 0 ≤ x ≤ 1 dengan y dari x sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan lebih dari dua cabang; bentuknya dipecah berulang pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian teorema Fubini. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Iterated Integrals* dan *Fubini*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu integral untuk wilayah bercabang, sehingga salah satu cabangnya terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sifat Integral Lipat dan Penilaian Tanpa Menghitung Penuh</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penaksiran galat yang ketat; taksiran di sini hanya dipakai sebagai pemeriksa hasil.</p>

<p><strong>Catatan:</strong> Bab ini memakai sifat linear, simetri, dan estimasi untuk menilai integral lipat lebih hemat.</p>

  <details>
  <summary><h3>A. Kelinearan dan penjumlahan wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kelinearan dan penjumlahan wilayah, lalu menilai integral tanpa menghitung penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan suku pada integran</li>
    <li>Penjumlahan dua wilayah yang bersebelahan</li>
    <li>Contoh f + g pada dua bagian persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat dua bersifat linear dan dapat dijumlahkan antawilayah yang bersebelahan. Kedua sifat itu memungkinkan penilaian sebagian tanpa menghitung ulang seluruh integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan integrannya, lalu pecah wilayahnya bila perlu, kemudian jumlahkan hasil tiap bagian, misalnya dua bagian persegi dengan integran berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi 0 ≤ x, y ≤ 2, integran 3 + x y terpisah menjadi 3·4 + 4 = 16. Latihan: hitung integran 5 − x y pada persegi yang sama lewat pemisahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tumpang tindih; wilayah yang dipakai selalu bersebelahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kelinearan Subbab D Bab 1 dan penjumlahan wilayah Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 sifat integral lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua wilayah yang tumpang tindih, sehingga sebagian luasnya terhitung dua kali.</p>

  </details>

  <details>
  <summary><h3>B. Simetri genap dan ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri genap dan ganjil, lalu menyimpulkan integral yang bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran ganjil terhadap satu peubah</li>
    <li>Wilayah simetris terhadap sumbu</li>
    <li>Contoh x pada cakram simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran ganjil terhadap satu peubah pada wilayah yang simetris terhadap sumbu itu memberi integral nol. Sifat itu dipakai untuk melewati perhitungan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian simpulkan, misalnya x pada cakram berpusat di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x pada cakram x² + y² ≤ 1 bernilai 0 karena ganjil terhadap x dan wilayahnya simetris. Latihan: tentukan nilai integran y pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap garis miring; simetri dibatasi pada sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai fungsi ganjil Buku 02 Bab 3 dan wilayah simetris Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sifat dan penaksiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral nol tanpa memeriksa simetri wilayahnya, sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Taksiran bawah dan atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun taksiran bawah dan atas, lalu mempersempitnya dengan nilai integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian nilai terkecil dengan luas</li>
    <li>Perkalian nilai terbesar dengan luas</li>
    <li>Contoh x + y pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran bawah adalah nilai terkecil integran dikali luas wilayah, sedangkan taksiran atas memakai nilai terbesarnya. Hasil sebenarnya selalu berada di antara keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai terkecil dan terbesar, lalu kalikan dengan luas wilayah, kemudian apit hasilnya, misalnya x + y pada persegi satuan terletak antara 0 dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x + y pada persegi satuan bernilai 1 dan terletak antara 0 dan 2. Latihan: apit integran 2 + x y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran yang lebih tajam dengan pembagian wilayah; cara itu masuk pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai ketaksamaan Subbab D Bab 1 dan luas wilayah Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian sifat dan simetri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai integran di satu titik sebagai taksiran atas, padahal nilainya belum tentu terbesar.</p>

  </details>

  <details>
  <summary><h3>D. Nilai rata-rata pada wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai rata-rata pada wilayah, lalu menafsirkannya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai rata-rata sebagai integral dibagi luas</li>
    <li>Tafsir sebagai tinggi rata-rata permukaan</li>
    <li>Contoh x + y pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai rata-rata fungsi pada wilayah adalah integralnya dibagi luas wilayah. Secara geometris, nilai itu adalah tinggi rata-rata permukaan di atas wilayahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integralnya, lalu bagi dengan luas wilayahnya, kemudian tafsirkan, misalnya x + y pada persegi satuan memberi 1/1 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai rata-rata x + y pada persegi satuan bernilai 1, yaitu separuh tinggi maksimumnya. Latihan: hitung nilai rata-rata x² pada persegi 0 ≤ x, y ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai rata-rata berbobot; bentuk itu memakai kepadatan pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai nilai rata-rata Buku 14 Bab 6 dan luas wilayah Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 sifat integral lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan luas persegi luar, padahal wilayahnya hanya sebagian dari persegi itu.</p>

  </details>

  <details>
  <summary><h3>E. Sifat yang tidak berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan sifat yang tidak berlaku pada integral lipat, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian integral yang tidak dapat dipisah</li>
    <li>Wilayah yang tidak berbentuk persegi</li>
    <li>Contoh x y pada segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat pemisahan hasil kali hanya berlaku pada persegi panjang. Pada wilayah lain, pemisahan itu tidak sah karena batasnya saling bergantung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk wilayahnya, lalu pilih pemisahan atau integrasi berurutan, kemudian hitung, misalnya x y pada segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x y pada segitiga 0 ≤ y ≤ x ≤ 1 bernilai 1/8 dan tidak dapat dipisah menjadi hasil kali dua integral. Latihan: hitung x y pada segitiga 0 ≤ x ≤ y ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang dapat dipisah lewat penggantian peubah; bentuk itu masuk Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sifat dan penaksiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan integral pada wilayah segitiga, sehingga nilai yang diperoleh tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: simetri yang rusak oleh integran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali simetri yang rusak oleh integran, lalu menghitung sumbunya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah simetris dengan integran tak simetris</li>
    <li>Sumbangan suku ganjil dan suku genap</li>
    <li>Contoh 1 + x pada cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang simetris belum tentu memberi integral nol bila integrannya tidak simetris. Suku ganjilnya hilang, sedangkan suku genapnya tetap tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan integrannya, lalu hilangkan suku ganjilnya, kemudian hitung suku genapnya, misalnya 1 + x pada cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran 1 + x pada cakram satuan bernilai π karena suku x hilang dan suku 1 tersisa. Latihan: hitung integran 2 + y pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran dengan suku silang x y pada wilayah simetris; bentuk itu dibahas di latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian sifat integral. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian sifat dan simetri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan seluruh integral nol hanya karena wilayahnya simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Luas dan Volume melalui Integral Lipat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa volume benda putar; bentuk itu sudah menjadi milik Buku 13 dan hanya dipakai sebagai pemeriksa hasil.</p>

<p><strong>Catatan:</strong> Bab ini melanjutkan aplikasi luas dan volume dari Buku 13 ke wilayah yang lebih umum.</p>

  <details>
  <summary><h3>A. Luas wilayah sebagai integral fungsi tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas wilayah dengan integral fungsi tetap, lalu memeriksa hasilnya dengan rumus geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran 1 pada wilayah tipe I atau tipe II</li>
    <li>Pemeriksaan dengan rumus luas bangun dasar</li>
    <li>Contoh wilayah antara y = x² dan y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah sama dengan integral lipat fungsi tetap 1 pada wilayah itu. Hasilnya diperiksa dengan rumus luas bangun dasar bila wilayahnya berupa gabungan bangun yang dikenal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih tipe wilayahnya, lalu tuliskan batasnya, kemudian integralkan fungsi 1, misalnya wilayah antara y = x² dan y = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x² dan y = 4 memiliki luas 32/3 ≈ 10,67 satuan luas. Latihan: hitung luas wilayah antara y = x² dan y = 9 lalu periksa dengan luas persegi panjang 6 × 9 dikurangi bagian parabola.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas permukaan lengkung; bentuk itu dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan luas bidang Buku 13 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 luas dan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai integran selain 1 lalu menyebut hasilnya luas, padahal satuannya berubah.</p>

  </details>

  <details>
  <summary><h3>B. Volume di bawah permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume di bawah permukaan, lalu menentukan integran yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran berupa tinggi permukaan</li>
    <li>Wilayah proyeksi pada bidang xy</li>
    <li>Contoh z = 4 − x² − y² di atas cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume benda di bawah permukaan z = f(x, y) dan di atas wilayahnya sama dengan integral lipat f pada wilayah itu. Wilayahnya adalah proyeksi benda pada bidang xy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan proyeksi bendanya, lalu tuliskan tinggi permukaannya sebagai integran, kemudian hitung batasnya, misalnya z = 4 − x² − y² di atas cakram x² + y² ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume di bawah z = 4 − x² − y² dan di atas cakram satuan bernilai 2π·2 − π/2 = 7π/2. Latihan: hitung volume di bawah z = 9 − x² − y² pada cakram satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang permukaannya berlubang; bentuk itu dipecah menjadi beberapa bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume Buku 13 Bab 2 dan permukaan grafik Buku 15 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 luas dan volume dengan integral lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas wilayah proyeksi sebagai batas peubah z, sehingga integralnya tidak dapat dievaluasi.</p>

  </details>

  <details>
  <summary><h3>C. Volume antara dua permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume antara dua permukaan, lalu memilih permukaan atas dan bawahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih permukaan atas dan bawah sebagai integran</li>
    <li>Titik potong kedua permukaan</li>
    <li>Contoh z = x² + y² dan z = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume antara dua permukaan sama dengan integral lipat selisih permukaan atas dan bawahnya. Wilayah integrasinya adalah proyeksi titik potong kedua permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potong kedua permukaan, lalu tentukan permukaan atas dan bawahnya, kemudian integralkan selisihnya, misalnya z = x² + y² dan z = 4 berpotongan di x² + y² = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume antara z = x² + y² dan z = 4 bernilai 8π dari selisih 4 − (x² + y²). Latihan: hitung volume antara z = x² + y² dan z = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang saling menembus lebih dari sekali; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pertemuan dua permukaan Buku 15 Bab 12. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian luas dan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan permukaan bawah dari permukaan atas secara terbalik, sehingga hasilnya negatif.</p>

  </details>

  <details>
  <summary><h3>D. Volume benda dengan alas miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume benda beralas miring, lalu menuliskan batas alas dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alas berupa segitiga atau trapesium</li>
    <li>Batas miring pada satu sisi</li>
    <li>Contoh alas segitiga dengan puncak di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda dengan alas miring memerlukan penulisan batas yang mengikuti kemiringan alasnya. Batas miring itu menjadi salah satu batas integral dalam atau luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar alasnya, lalu tuliskan persamaan sisi miringnya, kemudian susun batasnya, misalnya segitiga dengan sisi miring y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alas segitiga dengan titik (0, 0), (1, 0), dan (1, 1) memakai batas y dari 0 sampai x. Latihan: tuliskan batas alas dengan titik (0, 0), (2, 0), dan (2, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alas dengan sisi lengkung penuh; bentuk itu memakai koordinat kutub pada Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan persamaan garis Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 luas dan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas persegi untuk alas segitiga, sehingga volume benda menjadi terlalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan rumus geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral lipat dengan rumus geometri, lalu menjelaskan selisih yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan prisma dan limas</li>
    <li>Pemeriksaan melalui kasus khusus</li>
    <li>Contoh limas dengan alas persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral lipat untuk volume diperiksa dengan rumus bangun ruang yang sudah dikenal. Bila bendanya bukan bangun dasar, pemeriksaan dilakukan pada kasus khususnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung volume dengan rumus bangun itu, kemudian bandingkan hasilnya, misalnya limas dengan alas persegi berukuran 2 × 2 dan tinggi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limas beralas persegi 2 × 2 dan tinggi 2 memiliki volume 8/3, sama dengan hasil integral lipatnya. Latihan: periksa volume prisma beralas segitiga dengan rumus geometri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun ruang yang tidak memiliki rumus dasar; pemeriksaan memakai taksiran kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume limas Buku 13 Bab 2 dan Subbab A sampai D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 luas dan volume dengan integral lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil integral tanpa membandingkannya dengan rumus bangun yang sama, sehingga kekeliruan batas lolos.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: luas nol karena batas berimpit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas yang berimpit, lalu menjelaskan mengapa luasnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua batas yang berimpit sepanjang selang</li>
    <li>Hasil integral yang bernilai nol</li>
    <li>Contoh y dari x sampai x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dalam yang berimpit membuat wilayahnya mengecil menjadi ruas garis, sehingga luasnya nol. Keadaan itu menandakan batas wilayahnya belum ditulis dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kedua batas dalamnya, lalu bandingkan bentuknya, kemudian perbaiki batas yang salah, misalnya y dari x sampai x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas y dari x sampai x pada x dari 0 sampai 1 memberi luas nol karena wilayahnya hanya ruas garis. Latihan: periksa batas y dari x sampai x² pada 0 ≤ x ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang menyusut hanya di satu titik; bentuk itu tetap memiliki luas positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menutup rangkaian luas serta volume. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian luas dan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan wilayahnya kosong padahal hanya kedua batasnya yang tertulis sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perubahan Variabel dan Faktor Jacobian (Pendahuluan)</h2></summary>

<p><strong>Batas bab:</strong> Koordinat kutub, silinder, dan bola beserta faktor pengalinya menjadi milik Buku 20; bab ini hanya membahas penggantian peubah umum dua dimensi.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penggantian peubah dua dimensi dengan faktor Jacobian, dengan khusus kutub di Buku 20.</p>

  <details>
  <summary><h3>A. Peta penggantian peubah dan wilayah bayangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta penggantian peubah, lalu menentukan wilayah bayangannya di bidang baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta (u, v) menjadi (x, y)</li>
    <li>Wilayah bayangan hasil penggantian</li>
    <li>Contoh x = u + v, y = u − v pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian peubah memetakan wilayah di bidang u v ke wilayah di bidang x y. Wilayah bayangannya ditentukan dengan menyelesaikan peta itu terhadap peubah barunya pada setiap sisi wilayah asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan petanya, lalu tentukan bayangan setiap sisi wilayahnya, kemudian periksa sudut-sudutnya, misalnya x = u + v dan y = u − v pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta x = u + v, y = u − v mengubah persegi 0 ≤ u, v ≤ 1 menjadi belah ketupat dengan titik (0, 0), (1, 1), (2, 0), dan (1, −1). Latihan: tentukan bayangan titik (0, 1) pada peta yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peta yang tidak satu-satu; syarat itu hanya disebutkan sebagai prasyarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai grafik fungsi dua peubah Buku 15 Bab 3 dan transformasi Buku 02 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9 perubahan peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan wilayah bayangan dari satu titik saja, sehingga bentuk wilayah barunya tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Jacobian sebagai faktor pengubah luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Jacobian penggantian, lalu menjelaskan perannya sebagai faktor pengubah luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Determinan matriks turunan parsial</li>
    <li>Nilai mutlak Jacobian sebagai faktor luas</li>
    <li>Contoh x = u + v, y = u − v memberi Jacobian −2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian adalah determinan matriks turunan parsial peta penggantian. Nilai mutlaknya menyatakan berapa kali luas diperbesar atau diperkecil oleh peta itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung keempat turunan parsialnya, lalu susun determinannya, kemudian ambil nilai mutlaknya, misalnya x = u + v dan y = u − v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta x = u + v, y = u − v memiliki Jacobian −2 sehingga luasnya membesar 2 kali. Latihan: hitung Jacobian peta x = 2u, y = 3v.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Jacobian yang berubah tanda di dalam wilayah; nilai mutlaknya tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai determinan Buku 01 Bab 8 dan turunan parsial Buku 16 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7 perubahan peubah dan Jacobian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Jacobian bertanda lalu melaporkan luas negatif, padahal luas selalu positif.</p>

  </details>

  <details>
  <summary><h3>C. Rumus perubahan peubah pada integral lipat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus perubahan peubah, lalu memindahkan integran dan unsur luasnya ke peubah baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran dinyatakan dalam peubah baru</li>
    <li>Unsur luas dikali nilai mutlak Jacobian</li>
    <li>Contoh x y pada belah ketupat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus perubahan peubah mengganti integran dengan bentuk peubah barunya dan mengganti unsur luas dengan nilai mutlak Jacobian dikali unsur luas baru. Kedua penggantian itu harus dikerjakan bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan integrannya pada peubah baru, lalu kalikan dengan nilai mutlak Jacobiannya, kemudian tuliskan batas barunya, misalnya x y pada peta x = u + v dan y = u − v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x y pada peta x = u + v dan y = u − v menjadi (u² − v²), lalu dikali 2 dengan batas persegi satuan. Latihan: ubah integran x² − y² pada peta yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan peta yang paling hemat; peta diberikan pada setiap contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta integrasi berurutan Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.3: Change of Variables*, bagian Jacobian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti integrannya tanpa mengalikan unsur luas, sehingga hasilnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Memilih penggantian yang mempermudah batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih penggantian yang mempermudah batas, lalu membandingkannya dengan batas semula.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas miring yang menjadi batas datar</li>
    <li>Pemeriksaan bentuk wilayah setelah penggantian</li>
    <li>Contoh u = x + y, v = x − y pada belah ketupat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian dipilih agar batas miring berubah menjadi batas datar. Pilihan yang tepat membuat batas integralnya konstan pada kedua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sisi miring wilayahnya, lalu susun penggantian yang meluruskannya, kemudian periksa batas barunya, misalnya u = x + y dan v = x − y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian u = x + y dan v = x − y mengubah belah ketupat |x| + |y| ≤ 1 menjadi persegi 0 ≤ u, v ≤ 1 pada kuadran pertama. Latihan: pilih penggantian untuk wilayah 0 ≤ x + y ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian yang membuat batas menjadi lengkung; pilihan seperti itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan wilayah tipe I Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9 perubahan peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penggantian yang membuat batas justru lebih rumit, sehingga perhitungannya bertambah panjang.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan luas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil perubahan peubah dengan luas wilayah, lalu mencocokkan faktor pengalinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan luas wilayah asal dan bayangan</li>
    <li>Pemeriksaan melalui integran tetap 1</li>
    <li>Contoh persegi satuan menjadi belah ketupat berluas 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan peubah diuji dengan integran tetap 1, karena hasilnya harus sama dengan luas wilayah aslinya. Pemeriksaan itu sekaligus menguji kebenaran faktor Jacobian yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas wilayah aslinya, lalu hitung luas bayangannya dikali Jacobian, kemudian bandingkan, misalnya persegi satuan berluas 1 dan belah ketupat berluas 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi satuan berluas 1 dipetakan ke belah ketupat berluas 2 dengan Jacobian 2, dan hasil 2·(1/2) = 1 sesuai. Latihan: periksa peta x = 2u, y = 3v pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan galat numerik; pemeriksaan dilakukan dengan luas eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan luas wilayah Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7 perubahan peubah dan Jacobian.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan luas tanpa mengalikan Jacobian, sehingga hasilnya tampak tidak sama.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: Jacobian nol pada sebagian wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali Jacobian nol, lalu menjelaskan akibatnya bagi penggantian peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian nol di sepanjang garis</li>
    <li>Peta yang tidak satu-satu di sana</li>
    <li>Contoh x = u², y = v</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian yang bernilai nol menandakan peta tidak satu-satu di titik itu, sehingga luas wilayahnya mengecil menjadi nol. Penggantian seperti itu tidak sah pada seluruh wilayah, tetapi masih dapat dipakai pada bagian yang Jacobiannya tidak nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Jacobiannya, lalu cari tempat nilainya nol, kemudian batasi wilayahnya, misalnya x = u², y = v dengan Jacobian 2u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta x = u², y = v memiliki Jacobian 2u yang nol di u = 0, sehingga wilayah dibatasi pada u > 0. Latihan: periksa Jacobian peta x = u v, y = u.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan titik singular secara formal; titik itu hanya dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian penggantian peubah. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.3: Change of Variables*, bagian Jacobian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian yang Jacobiannya nol di tengah wilayah, sehingga sebagian wilayahnya hilang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Massa dan Pusat Massa Bidang dengan Kepadatan Titik</h2></summary>

<p><strong>Batas bab:</strong> Momen inersia hanya disinggung sebagai perluasan; pembahasan rincinya di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menghitung massa dan letak pusat massa bidang yang kepadatannya bervariasi. Bab ini pemilik kepadatan dua peubah umum beserta massa dan pusat massa bidang yang tidak tereduksi.</p>

  <details>
  <summary><h3>A. Massa pelat dengan kepadatan dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa pelat dengan kepadatan dua peubah, lalu menafsirkan satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai fungsi dua peubah</li>
    <li>Integral kepadatan pada wilayah pelat</li>
    <li>Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa pelat sama dengan integral lipat kepadatannya pada wilayah pelat. Kepadatan bersatuan massa per luas, sehingga hasilnya bersatuan massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan wilayah pelatnya, lalu tuliskan kepadatannya, kemudian integralkan pada wilayah itu, misalnya kepadatan x + y pada persegi 0 ≤ x, y ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi massa 8 satuan massa. Latihan: hitung massa kepadatan 2x pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelat yang kepadatannya tidak kontinu; kepadatan selalu dianggap kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kepadatan Buku 16 Bab 14 dan integral lipat Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa dan pusat massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kepadatan di satu titik dengan luas pelat, padahal kepadatannya berubah antartitik.</p>

  </details>

  <details>
  <summary><h3>B. Momen terhadap sumbu koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen terhadap sumbu koordinat, lalu menuliskan integrannya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen terhadap sumbu x memakai lengan y</li>
    <li>Momen terhadap sumbu y memakai lengan x</li>
    <li>Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen terhadap sumbu x dihitung dengan lengan y, sedangkan momen terhadap sumbu y memakai lengan x. Penamaan itu mengikuti jarak titik ke sumbu yang bersangkutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih sumbunya, lalu kalikan kepadatan dengan jarak ke sumbu itu, kemudian integralkan, misalnya momen terhadap sumbu x memakai y(x + y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi momen terhadap sumbu x sebesar 28/3 dan terhadap sumbu y juga 28/3. Latihan: hitung momen terhadap sumbu y untuk kepadatan 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas momen terhadap sumbu miring; sumbu yang dipakai hanya sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan momen gaya Buku 14 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar lengan x dan y pada kedua momen, sehingga koordinat pusat massanya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Pusat massa dari momen dan massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa dari momen dan massa, lalu memeriksa letaknya di dalam wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat pusat massa sebagai momen dibagi massa</li>
    <li>Pemeriksaan letak di dalam wilayah</li>
    <li>Contoh kepadatan x + y pada persegi 0 ≤ x, y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat massa memiliki koordinat momen terhadap sumbu y dibagi massa dan momen terhadap sumbu x dibagi massa. Letaknya selalu berada di dalam wilayah pelat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massa dan kedua momennya, lalu bagi momen dengan massanya, kemudian periksa letaknya, misalnya pusat massa pada (1; 1) untuk pelat simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan x + y pada persegi 0 ≤ x, y ≤ 2 memberi pusat massa (7/6; 7/6) setelah momen 28/3 dibagi massa 8. Latihan: tentukan pusat massa kepadatan x pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat massa yang berada di luar wilayah akibat kepadatan negatif; kepadatan selalu positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta pusat massa Buku 14 Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian massa dan pusat massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi momen dengan luas wilayah, sehingga koordinat pusat massanya tidak bersatuan panjang.</p>

  </details>

  <details>
  <summary><h3>D. Pusat massa pada wilayah simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri wilayah, lalu menyimpulkan satu koordinat pusat massanya tanpa menghitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri wilayah dan kepadatan</li>
    <li>Koordinat yang langsung bernilai nol</li>
    <li>Contoh cakram dengan kepadatan x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah dan kepadatan yang simetris terhadap sebuah sumbu membuat pusat massanya terletak pada sumbu itu. Karena itu satu koordinatnya dapat disimpulkan tanpa perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri wilayah dan kepadatannya, lalu simpulkan koordinat pada sumbu simetri, kemudian hitung koordinat lainnya, misalnya cakram dengan kepadatan x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram x² + y² ≤ 1 dengan kepadatan x² + y² memiliki pusat massa di titik asal karena simetris. Latihan: tentukan letak pusat massa setengah cakram y ≥ 0 dengan kepadatan tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri yang hanya berlaku pada kepadatannya; kedua syarat harus terpenuhi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan simetri Subbab B Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa dan pusat massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pusat massa di titik asal padahal kepadatannya tidak simetris.</p>

  </details>

  <details>
  <summary><h3>E. Kepadatan yang tereduksi menjadi satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kepadatan yang hanya bergantung satu peubah, lalu menyederhanakan perhitungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan yang hanya bergantung pada x</li>
    <li>Penyederhanaan integral dalam</li>
    <li>Contoh kepadatan x pada persegi 0 ≤ x, y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan yang hanya bergantung pada satu peubah membuat integral dalamnya menjadi perkalian panjang sisi dengan nilai kepadatan. Penyederhanaan itu memperpendek perhitungan tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketergantungan kepadatannya, lalu sederhanakan integral dalamnya, kemudian hitung integral luarnya, misalnya kepadatan x pada persegi 0 ≤ x, y ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan x pada persegi 0 ≤ x, y ≤ 2 memberi massa 2·2 = 4 setelah integral dalam disederhanakan. Latihan: hitung massa kepadatan y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang hanya bergantung sudut; bentuk itu memerlukan koordinat kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan integral dalam padahal batasnya bergantung peubah luar, sehingga hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah yang tidak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani wilayah tidak seragam, lalu menentukan bagian yang perlu dipecah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah dengan dua kepadatan berbeda</li>
    <li>Penjumlahan momen tiap bagian</li>
    <li>Contoh pelat dua bagian dengan kepadatan 1 dan 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelat yang tersusun dari dua bagian berkepadatan berbeda dihitung bagian demi bagian. Massa dan momen total adalah jumlah massa dan momen setiap bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah pelatnya menurut kepadatannya, lalu hitung massa dan momen tiap bagian, kemudian jumlahkan, misalnya setengah persegi berkepadatan 1 dan setengahnya 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat 2 × 1 dengan kepadatan 1 pada x ≤ 1 dan 3 pada x > 1 memiliki massa 4 dan pusat massa di x = 1,25. Latihan: hitung pusat massa bila kepadatan kedua bagian tertukar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang berubah secara bertahap di antara kedua bagian; bentuk itu memakai fungsi kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian pusat massa bidang. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian massa dan pusat massa.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan kedua kepadatan tanpa menimbang luasnya, sehingga pusat massanya bergeser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Integral Lipat Tiga: Konsep dan Evaluasi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat silinder dan bola; kedua sistem itu menjadi milik Buku 20.</p>

<p><strong>Catatan:</strong> Bab ini mengembangkan akumulasi tiga arah pada ruang beserta integrasi berurutannya.</p>

  <details>
  <summary><h3>A. Akumulasi tiga arah pada kotak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akumulasi tiga arah pada kotak, lalu menuliskannya sebagai jumlah Riemann tiga lapis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian kotak menjadi sel-sel kecil</li>
    <li>Jumlah Riemann tiga lapis</li>
    <li>Contoh f(x, y, z) = x + y + z pada kotak satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat tiga menjumlahkan nilai fungsi pada potongan volume kecil-kecil. Karena itu penjumlahannya berlapis tiga, satu lapis untuk setiap peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi kotaknya menjadi kisi tiga arah, lalu pilih titik contoh pada setiap sel, kemudian jumlahkan nilai fungsi dikali volume sel, misalnya x + y + z pada kotak satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x + y + z pada kotak 0 ≤ x, y, z ≤ 1 bernilai 3/2 karena ketiga sukunya menyumbang 1/2. Latihan: hitung f(x, y, z) = x y z pada kotak yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung galat hampiran; batas galat dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai jumlah Riemann Bab 1 dan volume balok Buku 15 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai fungsi tanpa mengalikan volume sel, sehingga satuannya bukan besaran ruang.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi berurutan tiga lapis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral tiga lapis, lalu menyebutkan urutan pengerjaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral terdalam terhadap satu peubah</li>
    <li>Dua peubah lain dibekukan</li>
    <li>Contoh z x y pada kotak satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat tiga dievaluasi dari lapis terdalam ke terluar. Pada setiap lapis hanya satu peubah yang bergerak, sedangkan dua peubah lainnya dibekukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan lapis terdalam, lalu lapis tengah, kemudian lapis terluar, misalnya z x y pada kotak satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran z x y pada kotak satuan bernilai (1/2)(1/2)(1/2) = 1/8. Latihan: hitung integran x² y z pada kotak 0 ≤ x, y, z ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan yang batasnya berubah; urutan tetap dz dy dx pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integrasi berurutan Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi dua lapis sekaligus, sehingga salah satu batas terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Batas konstan dan pemisahan integran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas konstan, lalu memisahkan integran hasil kali tiga fungsi satu peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas konstan pada ketiga arah</li>
    <li>Pemisahan menjadi tiga integral tentu</li>
    <li>Contoh x² y z³ pada kotak 0 ≤ x, y, z ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kotak dengan batas konstan, integran hasil kali tiga fungsi satu peubah dapat dipisah menjadi hasil kali tiga integral tentu. Pemisahan itu mempersingkat perhitungan tiga lapis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan faktornya, lalu integralkan masing-masing pada batasnya, kemudian kalikan hasilnya, misalnya x² y z³ pada kotak 0 ≤ x, y, z ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x² y z³ pada kotak 0 ≤ x, y, z ≤ 2 bernilai (8/3)(2)(4) = 64/3. Latihan: hitung integran x y² z pada kotak yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemisahan pada batas bergantung peubah; bentuk itu harus dikerjakan berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemisahan Subbab C Bab 2. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan integral pada batas bergantung peubah, sehingga nilainya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Batas bergantung peubah pada integral tiga lapis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas bergantung peubah, lalu memastikan hanya batas terluar yang konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas terdalam berupa fungsi dua peubah</li>
    <li>Batas tengah berupa fungsi satu peubah</li>
    <li>Contoh z dari 0 sampai 1 − x − y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral tiga lapis, batas terdalam boleh memuat dua peubah dan batas tengah memuat satu peubah, sedangkan batas terluar harus konstan. Setiap batas hanya memuat peubah yang sudah ditetapkan di luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas terluar, lalu batas tengah, kemudian batas terdalam, misalnya z dari 0 sampai 1 − x − y dengan y dari 0 sampai 1 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas z dari 0 sampai 1 − x − y, y dari 0 sampai 1 − x, dan x dari 0 sampai 1 memberi volume 1/6 untuk integran tetap 1. Latihan: hitung volume dengan z dari 0 sampai 2(1 − x − y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan selain dz dy dx; urutan lain dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas berganda Bab 3 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peubah y muncul pada batas terluar, sehingga hasilnya bergantung pada peubah bebas.</p>

  </details>

  <details>
  <summary><h3>E. Tafsir besaran pada integral tiga lapis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan besaran hasil integral tiga lapis, lalu mencocokkan satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan fungsi dikali satuan volume</li>
    <li>Tafsir massa dan muatan ruang</li>
    <li>Contoh kepadatan 2 kg/m³ pada volume 5 m³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil integral tiga lapis adalah satuan fungsi dikali satuan volume. Karena itu integral ini dipakai untuk massa, muatan, dan besaran lain yang terakumulasi pada ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan fungsinya, lalu kalikan dengan satuan volume, kemudian cocokkan dengan besaran yang dicari, misalnya kepadatan 2 kg/m³ pada volume 5 m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan tetap 2 kg/m³ pada benda bervolume 5 m³ memberi massa 10 kg. Latihan: tentukan satuan hasil integral fungsi bersatuan °C pada volume bersatuan m³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satuan Bab 1 dan volume Buku 15 Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sebagai satuan fungsi saja, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kotak yang menyusut menjadi bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kotak yang menyusut, lalu menjelaskan mengapa integralnya bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas terdalam yang berimpit</li>
    <li>Volume nol dan integral nol</li>
    <li>Contoh z dari 0 sampai 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kotak yang salah satu batasnya berimpit menyusut menjadi bidang datar, sehingga volumenya nol. Integral lipat tiga pada benda itu juga bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketiga batasnya, lalu bandingkan batas terdalamnya, kemudian perbaiki batas yang berimpit, misalnya z dari 0 sampai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas z dari 0 sampai 0 membuat bendanya berupa bidang datar dengan volume nol. Latihan: periksa batas z dari 1 sampai 1 pada kotak 0 ≤ x, y ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang volumenya nol hanya di satu titik; bentuk itu tetap memiliki volume positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian konsep integral tiga lapis. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bendanya tidak ada padahal hanya satu batasnya yang tertulis sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Volume Benda Ruang melalui Integral Lipat Tiga</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat khusus; benda simetris radial dihitung lebih ringkas pada Buku 20.</p>

<p><strong>Catatan:</strong> Bab ini menghitung volume ruang yang dibatasi permukaan melalui integral lipat tiga.</p>

  <details>
  <summary><h3>A. Volume sebagai integral fungsi tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume dengan integral fungsi tetap, lalu membandingkannya dengan hasil integral lipat dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran 1 pada benda ruang</li>
    <li>Perbandingan dengan integral lipat dua tinggi</li>
    <li>Contoh balok 2 × 3 × 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume benda ruang sama dengan integral lipat tiga fungsi tetap 1. Hasilnya harus sama dengan volume yang dihitung lewat integral lipat dua dari selisih permukaan atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas ketiga arahnya, lalu integralkan fungsi 1, kemudian bandingkan dengan cara dua lapis, misalnya balok 2 × 3 × 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, 0 ≤ z ≤ 4 memiliki volume 24 baik lewat tiga lapis maupun dua lapis. Latihan: hitung volume balok 1 × 4 × 5 dengan kedua cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda berlubang; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral fungsi tetap Bab 7 dan Subbab A Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai integran selain 1 lalu menyebut hasilnya volume, sehingga satuannya berubah.</p>

  </details>

  <details>
  <summary><h3>B. Benda dengan batas atas berupa permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas atas benda, lalu memilih urutan integrasi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas z berupa fungsi x dan y</li>
    <li>Proyeksi benda pada bidang xy</li>
    <li>Contoh z dari 0 sampai 4 − x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda dengan batas atas berupa permukaan memakai batas z yang bergantung x dan y. Proyeksinya pada bidang xy ditentukan oleh tempat batas atas itu menyentuh bidang z = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari proyeksi bendanya, lalu tuliskan batas z, kemudian susun batas x dan y, misalnya z dari 0 sampai 4 − x² − y² dengan proyeksi x² + y² ≤ 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda di bawah z = 4 − x² − y² dan di atas bidang z = 0 memiliki volume 8π. Latihan: hitung volume benda di bawah z = 9 − x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan atas yang terlipat; bentuk itu dipecah menjadi beberapa bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan permukaan grafik Buku 15 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 volume dengan integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas z konstan padahal permukaan atasnya melengkung, sehingga volumenya kelebihan.</p>

  </details>

  <details>
  <summary><h3>C. Benda antara dua permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume benda antara dua permukaan, lalu menentukan batas z dari selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah dan atas berupa permukaan</li>
    <li>Titik potong kedua permukaan sebagai proyeksi</li>
    <li>Contoh z = x² + y² dan z = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume benda antara dua permukaan dihitung dengan batas z dari permukaan bawah ke permukaan atas. Proyeksinya adalah wilayah tempat kedua permukaan bertemu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potong kedua permukaan, lalu tentukan batas z-nya, kemudian susun batas x dan y, misalnya z dari x² + y² sampai 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda antara z = x² + y² dan z = 4 memiliki volume 8π. Latihan: hitung volume antara z = x² + y² dan z = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang bertemu di lebih dari satu kurva; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan volume antara dua permukaan Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian volume benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas z dari 0 ke permukaan atas saja, sehingga bagian bawah bendanya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Benda dengan batas samping miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani batas samping miring, lalu menyusun batas yang mengikuti kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi miring pada bidang xz atau yz</li>
    <li>Batas yang berubah sepanjang satu arah</li>
    <li>Contoh limas dengan puncak di (1, 1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda dengan sisi miring memiliki batas yang berubah sepanjang satu arah. Batas miring itu dituliskan sebagai fungsi peubah di luarnya, bukan sebagai konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar sisi miringnya, lalu tentukan bidang yang memuatnya, kemudian susun batasnya, misalnya limas dengan puncak (1, 1, 1) dan alas persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limas berpuncak (1, 1, 1) dan beralas persegi 0 ≤ x, y ≤ 1 memiliki volume 1/3. Latihan: hitung volume limas berpuncak (2, 2, 2) dengan alas 0 ≤ x, y ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda dengan lebih dari satu sisi miring yang saling memotong; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang Buku 15 Bab 12 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas tegak untuk semua sisi, sehingga bendanya berubah menjadi balok.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan volume dengan rumus bangun ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa volume dengan rumus bangun ruang, lalu menjelaskan selisih yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan limas dan kerucut</li>
    <li>Pemeriksaan pada kasus khusus</li>
    <li>Contoh kerucut berjari-jari 1 dan tinggi 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume hasil integral diperiksa dengan rumus bangun ruang yang sudah dikenal. Bila bendanya bukan bangun dasar, pemeriksaan dilakukan pada kasus khusus yang menyerupai bangun dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya kerucut berjari-jari 1 dan tinggi 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berjari-jari 1 dan tinggi 3 memiliki volume π, sama dengan hasil integral lipat tiganya. Latihan: periksa volume limas beralas 2 × 2 dan tinggi 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume kerucut Buku 13 Bab 2 dan Subbab A sampai D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 volume dengan integral lipat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil integral tanpa pembanding, sehingga kekeliruan batas tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: benda yang terbelah dua bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah benda yang terbelah dua bidang, lalu menjumlahkan volume tiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang pemecah di tengah benda</li>
    <li>Penjumlahan dua integral lipat tiga</li>
    <li>Contoh bola yang dipotong bidang z = 0,5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda yang terbelah dua bidang dihitung bagian demi bagian. Batas z pada tiap bagian berbeda, sehingga integralnya dijumlahkan, bukan digabung dalam satu batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bidang pemecahnya, lalu susun batas tiap bagian, kemudian jumlahkan volumenya, misalnya bola satuan yang dipotong bidang z = 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola satuan yang dipotong bidang z = 0,5 terbagi menjadi tutup bola dan bagian bawah yang dihitung terpisah. Latihan: tentukan batas z pada bagian bawah potongan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang pemecah miring; bentuk itu memerlukan penggantian peubah pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai E dan menutup rangkaian volume benda ruang. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian volume benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua bagian bervolume berbeda dalam satu batas z, sehingga salah satu bagiannya salah hitung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Massa dan Pusat Massa Benda Ruang</h2></summary>

<p><strong>Batas bab:</strong> Momen inersia dan tensor inersia tidak dibahas; buku ini berhenti pada pusat massa.</p>

<p><strong>Catatan:</strong> Bab ini menentukan massa dan pusat massa benda padat dengan kepadatan ruang yang tidak seragam.</p>

  <details>
  <summary><h3>A. Massa benda dengan kepadatan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa benda dengan kepadatan ruang, lalu menafsirkan satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai fungsi tiga peubah</li>
    <li>Integral kepadatan pada benda</li>
    <li>Contoh kepadatan z pada kubus 0 ≤ x, y, z ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa benda sama dengan integral lipat tiga kepadatannya pada benda itu. Kepadatan bersatuan massa per volume, sehingga hasilnya bersatuan massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas bendanya, lalu tuliskan kepadatannya, kemudian integralkan, misalnya kepadatan z pada kubus satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z pada kubus 0 ≤ x, y, z ≤ 1 memberi massa 1/2 satuan massa. Latihan: hitung massa kepadatan x + y pada kubus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang tidak kontinu; kepadatan selalu dianggap kontinu pada bendanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab E Bab 10 dan kepadatan Buku 16 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kepadatan di satu titik dengan volume benda, padahal kepadatannya berubah antartitik.</p>

  </details>

  <details>
  <summary><h3>B. Momen terhadap bidang koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen terhadap bidang koordinat, lalu memakai lengan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Momen terhadap bidang xy memakai lengan z</li>
    <li>Momen terhadap bidang xz memakai lengan y</li>
    <li>Contoh kepadatan z pada kubus satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen terhadap bidang xy memakai lengan z, momen terhadap bidang xz memakai lengan y, dan momen terhadap bidang yz memakai lengan x. Lengannya adalah jarak tegak lurus ke bidang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih bidangnya, lalu kalikan kepadatan dengan jaraknya, kemudian integralkan, misalnya momen terhadap bidang xy memakai z·ρ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z pada kubus satuan memberi momen terhadap bidang xy sebesar 1/3. Latihan: hitung momen terhadap bidang yz untuk kepadatan x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas momen terhadap bidang miring; bidang yang dipakai hanya bidang koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan momen bidang Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lengan x untuk momen terhadap bidang xy, sehingga koordinat pusat massanya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Pusat massa benda ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa benda ruang, lalu memeriksa letaknya di dalam benda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga koordinat pusat massa dari momen dan massa</li>
    <li>Pemeriksaan letak di dalam benda</li>
    <li>Contoh kepadatan z pada kubus satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat massa benda ruang memiliki tiga koordinat, masing-masing berupa momen terhadap bidang yang tegak lurus sumbunya dibagi massanya. Letaknya selalu di dalam benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massa dan ketiga momennya, lalu bagi tiap momen dengan massanya, kemudian periksa letaknya, misalnya kepadatan z pada kubus satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z pada kubus satuan dengan massa 1/2 memberi pusat massa (1/2; 1/2; 2/3). Latihan: tentukan pusat massa kepadatan x pada kubus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat massa di luar benda akibat kepadatan negatif; kepadatan selalu positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta pusat massa Bab 9. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Center of Mass*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi momen dengan volume benda, sehingga koordinat pusat massanya tidak bersatuan panjang.</p>

  </details>

  <details>
  <summary><h3>D. Pusat massa pada benda bersimetri dua bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa benda yang simetris terhadap dua bidang koordinat, lalu menghitung satu koordinat sisanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri terhadap bidang xz dan bidang yz</li>
    <li>Dua koordinat yang langsung nol</li>
    <li>Contoh setengah bola z ≥ 0 berjari-jari 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda yang simetris terhadap bidang xz dan bidang yz memiliki pusat massa pada sumbu z, sehingga koordinat x dan y pusat massanya nol. Perhitungan tinggal menyisakan satu koordinat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kedua bidang simetrinya, lalu nolkan dua koordinatnya, kemudian hitung koordinat ketiga lewat momen terhadap bidang xy, misalnya setengah bola berjari-jari 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola z ≥ 0 berjari-jari 1 berkepadatan tetap memiliki pusat massa (0; 0; 3/8) karena volumenya 2π/3 dan momen xy-nya π/4. Latihan: tentukan pusat massa setengah bola berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang hanya simetris terhadap satu bidang; kasus itu masih menyisakan dua koordinat untuk dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan simetri bidang Bab 6 Buku 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.6 massa benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua koordinat nol hanya dengan memeriksa satu bidang simetri.</p>

  </details>

  <details>
  <summary><h3>E. Kepadatan yang hanya bergantung satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan perhitungan kepadatan satu arah, lalu menghitung massanya lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan yang hanya bergantung pada z</li>
    <li>Penyederhanaan dua lapis integral</li>
    <li>Contoh kepadatan z pada balok 2 × 2 × 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan yang hanya bergantung pada satu arah membuat dua lapis integralnya menjadi luas penampang. Penyederhanaan itu mempercepat perhitungan tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketergantungan kepadatannya, lalu sederhanakan dua lapis integral, kemudian hitung lapis terakhirnya, misalnya kepadatan z pada balok 2 × 2 × 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z pada balok 0 ≤ x, y ≤ 2 dan 0 ≤ z ≤ 3 memberi massa 4·(9/2) = 18. Latihan: hitung massa kepadatan z pada balok 1 × 1 × 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang bergantung pada dua arah sekaligus; bentuk itu dihitung berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 pusat massa benda ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan dua lapis integral padahal batasnya bergantung peubah luar.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: benda dua lapis kepadatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung benda dua lapis kepadatan, lalu menjumlahkan momen tiap lapisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lapis dengan kepadatan berbeda</li>
    <li>Penjumlahan massa dan momen tiap lapis</li>
    <li>Contoh balok dua lapis berkepadatan 1 dan 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda yang tersusun dua lapis berkepadatan berbeda dihitung lapis demi lapis. Massa dan momen total adalah jumlah dari kedua lapis itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah bendanya menurut lapisnya, lalu hitung massa dan momennya, kemudian jumlahkan, misalnya balok dua lapis berkepadatan 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok 1 × 1 × 2 dengan lapis bawah berkepadatan 1 dan lapis atas berkepadatan 2 memiliki massa 3 dan pusat massa di z = 7/6. Latihan: hitung pusat massa bila kepadatan lapisnya tertukar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang berubah bertahap di antara lapisnya; bentuk itu memakai fungsi kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian pusat massa benda ruang. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Center of Mass*.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan kedua kepadatan tanpa menimbang volumenya, sehingga pusat massanya bergeser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertukaran Urutan Integrasi pada Integral Lipat Tiga</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggantian peubah; penyusunan ulang hanya memakai pertukaran urutan dan gambar proyeksi.</p>

<p><strong>Catatan:</strong> Bab ini menyusun ulang urutan integrasi tiga lapis untuk memudahkan penilaian wilayah rumit.</p>

  <details>
  <summary><h3>A. Enam urutan yang mungkin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan enam urutan integrasi, lalu memilih urutan yang batasnya paling sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam urutan dari dz dy dx sampai dy dx dz</li>
    <li>Pemeriksaan batas tiap urutan</li>
    <li>Contoh kotak satuan dengan enam urutan sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat tiga memiliki enam urutan integrasi yang mungkin. Pada kotak dengan batas konstan, keenam urutan memberi nilai yang sama; pada wilayah lain hanya sebagian urutan yang praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar keenam urutannya, lalu periksa batas tiap urutan, kemudian pilih yang paling sederhana, misalnya kotak satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kotak satuan, integran x y z bernilai 1/8 pada keenam urutan integrasi. Latihan: sebutkan keenam urutan untuk wilayah z dari 0 sampai 1 − x − y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti kesamaan keenam urutan; kesamaannya dipakai sebagai akibat teorema Fubini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Fubini Bab 5 dan Subbab A Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 urutan integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keenam urutan selalu sama mudahnya, padahal batasnya dapat berbeda jauh.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun ulang melalui gambar proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang urutan melalui gambar proyeksi, lalu membaca batas barunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi pada bidang xy, xz, dan yz</li>
    <li>Pembacaan batas dari proyeksi</li>
    <li>Contoh wilayah di bawah z = 1 − x − y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyusunan ulang urutan dilakukan dengan memilih bidang proyeksi yang sesuai. Batas dua lapis luar dibaca dari proyeksi itu, sedangkan lapis terdalam dibaca dari arah tegak lurusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih bidang proyeksinya, lalu gambar wilayah proyeksinya, kemudian baca batasnya, misalnya wilayah di bawah z = 1 − x − y diproyeksikan ke bidang xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah di bawah z = 1 − x − y dengan x, y ≥ 0 diproyeksikan ke segitiga x + y ≤ 1. Latihan: proyeksikan wilayah yang sama ke bidang xz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas proyeksi yang terbelah dua; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan wilayah tipe I Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 pertukaran urutan tiga lapis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas lapis terdalam dari proyeksi, sehingga batasnya tertukar dengan lapis luar.</p>

  </details>

  <details>
  <summary><h3>C. Pertukaran dua lapis luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar dua lapis luar, lalu menyesuaikan batasnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penukaran urutan dx dan dy</li>
    <li>Batas dalam yang tidak berubah</li>
    <li>Contoh segitiga x + y ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menukar dua lapis luar tidak mengubah batas lapis terdalamnya, tetapi menuntut penulisan ulang batas kedua lapis luarnya. Batas baru dibaca dari proyeksi yang sama dengan arah baca yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan proyeksi wilayahnya, lalu baca batas dengan urutan baru, kemudian susun integralnya, misalnya segitiga x + y ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi segitiga 0 ≤ y ≤ 1 − x dengan x dari 0 sampai 1 ditukar menjadi 0 ≤ x ≤ 1 − y. Latihan: tukar dua lapis luar pada proyeksi 0 ≤ y ≤ x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penukaran yang menuntut pemecahan wilayah; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pertukaran urutan Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian pengaturan ulang urutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar dua lapis luar tanpa mengubah batasnya, sehingga wilayahnya ikut berubah.</p>

  </details>

  <details>
  <summary><h3>D. Memilih urutan dengan batas konstan terbanyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan dengan batas konstan terbanyak, lalu menjelaskan keuntungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan jumlah batas konstan</li>
    <li>Keuntungan pada penilaian manual</li>
    <li>Contoh benda dengan proyeksi persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan yang batasnya paling banyak konstan lebih mudah dinilai. Karena itu urutan dipilih dengan menghitung berapa banyak dari ketiga batasnya berupa konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar urutan yang mungkin, lalu hitung batas konstan pada tiap urutan, kemudian pilih yang terbanyak, misalnya benda dengan proyeksi persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda dengan proyeksi persegi 0 ≤ x, y ≤ 1 dan z dari 0 sampai x y memiliki dua batas konstan pada urutan dz dy dx. Latihan: hitung batas konstan pada urutan dx dz dy untuk benda itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas biaya perhitungan antiturunannya; pilihan hanya mempertimbangkan bentuk batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan batas konstan Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 urutan integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih urutan yang batas luarnya konstan tetapi integrannya sulit diintegralkan.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil setelah penyusunan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil penyusunan ulang, lalu memastikan nilai dan wilayahnya tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan wilayah yang sama</li>
    <li>Pemeriksaan nilai akhir yang sama</li>
    <li>Contoh volume 1/6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil penyusunan ulang diperiksa dari wilayah yang tetap sama dan nilai akhir yang tetap sama. Bila nilai berubah, ada batas yang salah dibaca ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa wilayahnya, lalu hitung nilai akhirnya, kemudian bandingkan dengan hasil urutan semula, misalnya volume 1/6 pada dua urutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume di bawah z = 1 − x − y bernilai 1/6 pada urutan dz dy dx maupun dz dx dy. Latihan: periksa volume 1/6 pada urutan dy dz dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan pemeriksaan hasil Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 pertukaran urutan tiga lapis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa nilai akhirnya tanpa memeriksa wilayahnya, sehingga batas yang salah tetap lolos.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: urutan yang tidak mungkin ditulis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan urutan yang tidak mungkin ditulis sebagai satu integral, lalu memecahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah yang terbelah pada satu urutan</li>
    <li>Pemecahan menjadi dua integral</li>
    <li>Contoh wilayah di atas z = x² dan di bawah z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah tidak dapat ditulis sebagai satu integral pada urutan tertentu karena terbelah dua. Wilayah seperti itu dipecah menjadi dua integral pada titik belahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya pada urutan yang diminta, lalu cari titik belahnya, kemudian jumlahkan dua integralnya, misalnya wilayah di atas z = x² dan di bawah z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah di atas z = x² dan di bawah z = 1 dengan |x| ≤ 1 terbelah pada urutan dz dx dy di x = 0. Latihan: tentukan titik belah untuk wilayah di atas z = y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan lebih dari dua belahan; bentuknya dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian pertukaran urutan tiga lapis. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian pengaturan ulang urutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu integral untuk wilayah yang terbelah, sehingga salah satu bagiannya terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Memotong Wilayah: Menggabungkan Beberapa Integral</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggantian peubah sebagai alat pemecah; pemecahan hanya memakai batas fungsi dan garis bantu.</p>

<p><strong>Catatan:</strong> Bab ini memecah wilayah kompleks menjadi beberapa bagian yang masing-masing mudah dibatasi.</p>

  <details>
  <summary><h3>A. Kapan wilayah perlu dipecah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan wilayah perlu dipecah, lalu menyebutkan tandanya pada batas integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas yang berganti fungsi</li>
    <li>Batas yang tidak dapat ditulis satu pasang</li>
    <li>Contoh wilayah antara y = x² dan y = 2 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah perlu dipecah bila batas atasnya berganti fungsi atau bila satu pasang batas tidak dapat mewakilinya. Tandanya adalah munculnya dua persamaan berbeda pada sisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sisi-sisi wilayahnya, lalu cari titik pergantiannya, kemudian pecah wilayahnya, misalnya wilayah antara y = x² dan y = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah yang dibatasi y = x², y = 2 − x, dan sumbu x dipecah pada titik potong x = 1 dan x = −2. Latihan: tentukan titik potong y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang memerlukan lebih dari tiga bagian; pemecahan diulang pada titik berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan titik potong Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 pemecahan wilayah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu integral untuk batas yang berganti, sehingga satu bagian wilayahnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Memecah menurut garis bantu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah wilayah menurut garis bantu, lalu menjumlahkan hasil tiap bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis bantu vertikal atau horizontal</li>
    <li>Penjumlahan integral pada bagian kiri dan kanan</li>
    <li>Contoh wilayah berbentuk huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis bantu dipilih agar setiap bagian menjadi wilayah tipe I atau tipe II. Integral total adalah jumlah integral pada semua bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar garis bantunya, lalu tuliskan batas tiap bagian, kemudian jumlahkan integralnya, misalnya wilayah berbentuk huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah huruf L dengan sisi 2 dan potongan 1 × 1 dipecah menjadi dua persegi panjang berluas 3. Latihan: hitung luas huruf L dengan sisi 3 dan potongan 1 × 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan garis bantu yang paling hemat; garis bantu diberikan pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan wilayah Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih garis bantu yang membuat salah satu bagian tetap rumit, sehingga pemecahannya tidak selesai.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah dengan lubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani wilayah berlubang, lalu menuliskan integralnya sebagai selisih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang di tengah wilayah</li>
    <li>Selisih integral wilayah luar dan lubang</li>
    <li>Contoh persegi berlubang lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah berlubang ditulis sebagai selisih integral wilayah luarnya dan integral lubangnya. Cara itu menghindari penulisan batas yang berbelit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral wilayah luarnya, lalu hitung integral lubangnya, kemudian kurangkan, misalnya persegi 2 × 2 berlubang cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi 2 × 2 berlubang cakram berjari-jari 1 memiliki luas 4 − π. Latihan: hitung luas persegi 4 × 4 berlubang cakram berjari-jari 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang yang menyentuh tepi wilayah; bentuk itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan wilayah berlubang Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian wilayah yang dipecah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan integral lubang, sehingga luasnya bertambah padahal seharusnya berkurang.</p>

  </details>

  <details>
  <summary><h3>D. Menjumlahkan bagian yang bersebelahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan bagian bersebelahan, lalu memastikan tidak ada bagian yang terhitung dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bersama antara dua bagian</li>
    <li>Pemeriksaan tumpang tindih</li>
    <li>Contoh dua persegi yang berbagi sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bagian yang bersebelahan hanya berbagi batas, sehingga integralnya dapat dijumlahkan langsung. Bagian yang tumpang tindih harus dihindari karena luasnya akan terhitung dua kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas bersamanya, lalu pastikan tidak ada tumpang tindih, kemudian jumlahkan, misalnya dua persegi yang berbagi sisi x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua persegi satuan yang berbagi sisi x = 1 memiliki luas gabungan 2. Latihan: hitung luas gabungan dua persegi 2 × 2 yang berbagi sisi x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bagian yang beririsan pada sebagian luas; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kelinearan Subbab A Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 pemecahan wilayah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua bagian yang beririsan, sehingga sebagian wilayahnya terhitung dua kali.</p>

  </details>

  <details>
  <summary><h3>E. Memilih pemecahan yang paling hemat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua cara pemecahan, lalu memilih yang paling sedikit bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan vertikal dan horizontal</li>
    <li>Perbandingan jumlah integral</li>
    <li>Contoh segitiga dengan sisi miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemecahan dipilih dengan membandingkan jumlah bagian yang diperlukan pada tiap arah. Cara dengan bagian paling sedikit biasanya lebih ringkas, tetapi bentuk batasnya juga harus diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba pemecahan vertikal, lalu coba pemecahan horizontal, kemudian pilih yang lebih ringkas, misalnya segitiga dengan sisi miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga dengan titik (0, 0), (2, 0), dan (0, 2) cukup satu integral horizontal tanpa pemecahan. Latihan: bandingkan kedua arah untuk segitiga (0, 0), (2, 0), dan (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan panjang aljabarnya secara rinci; pilihan didasarkan pada jumlah bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan peta keputusan Bab 20. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pemecahan dengan bagian terbanyak karena terbiasa pada satu arah saja.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan luas gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa luas gabungan, lalu mencocokkannya dengan jumlah luas bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan melalui jumlah luas bagian</li>
    <li>Pemeriksaan melalui luas bangun luar</li>
    <li>Contoh wilayah huruf L bersisi 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas gabungan diperiksa dengan menjumlahkan luas tiap bagian dan membandingkannya dengan luas bangun luarnya. Hasil yang melebihi luas bangun luar pasti salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jumlahkan luas tiap bagian, lalu bandingkan dengan luas bangun luarnya, kemudian periksa selisihnya, misalnya huruf L bersisi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: huruf L bersisi 2 memiliki luas 3 dan tidak melebihi luas persegi luarnya 4. Latihan: periksa luas huruf L bersisi 3 yang dihitung 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemeriksaan hasil Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian wilayah yang dipecah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima luas gabungan yang melebihi luas bangun luarnya karena tiap bagian tampak benar.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: bagian yang berimpit pada satu garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani bagian yang berimpit pada satu garis, lalu memastikan tidak ada luas tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua bagian yang berbagi ruas garis</li>
    <li>Luas ruas garis yang nol</li>
    <li>Contoh dua segitiga yang berbagi sisi tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian yang hanya berimpit pada satu garis tidak menambah luas, karena luas ruas garis itu nol. Karena itu penjumlahannya tetap sah tanpa pengurangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk irisan kedua bagian, lalu pastikan irisannya hanya ruas garis, kemudian jumlahkan, misalnya dua segitiga yang berbagi sisi tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua segitiga yang berbagi sisi tegak x = 1 memiliki luas gabungan sama dengan jumlah luas keduanya. Latihan: periksa irisan dua persegi yang berbagi titik sudut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas irisan berupa kurva lengkung; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menutup rangkaian pemecahan wilayah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 pemecahan wilayah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan luas irisan yang sebenarnya nol, sehingga luas gabungannya menjadi terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Penulisan Batas Integral Lipat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan galat pembulatan; bab ini dibatasi pada kekeliruan penulisan batas dan tafsirnya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti batas yang tertukar, peubah terlewat, dan wilayah yang salah digambar.</p>

  <details>
  <summary><h3>A. Batas yang tertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas tertukar, lalu memperbaikinya dengan memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala batas tertukar berupa hasil negatif</li>
    <li>Pemeriksaan dengan titik uji</li>
    <li>Contoh y dari x sampai x² pada x dari 0 sampai 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tertukar menghasilkan integral dengan tanda berlawanan pada integran tetap positif. Gejalanya mudah dikenali dari hasil negatif pada besaran yang seharusnya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda hasilnya, lalu periksa titik uji di dalam wilayah, kemudian tukar batas yang salah, misalnya y dari x sampai x² pada 0 ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas y dari x sampai x² pada 0 ≤ x ≤ 1 memberi luas −1/6, sedangkan urutan yang benar memberi 1/6. Latihan: perbaiki batas y dari 2x sampai 0 pada 0 ≤ x ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang memang bertanda negatif; pemeriksaan dilakukan pada integran positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan pemeriksaan tanda Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 kesalahan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil negatif sebagai luas karena langkah integralnya sudah benar.</p>

  </details>

  <details>
  <summary><h3>B. Peubah yang terlewat pada batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas yang kehilangan peubah, lalu menuliskannya kembali dengan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang seharusnya memuat peubah luar</li>
    <li>Gejala batas berbentuk konstanta yang salah</li>
    <li>Contoh batas y dari 0 sampai x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dalam yang seharusnya memuat peubah luar tetapi ditulis tetap membuat wilayahnya berubah menjadi persegi. Kekeliruan itu dikenali dengan memeriksa apakah batas dalam masih memuat peubah luarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas dalamnya, lalu cocokkan dengan persamaan sisi wilayahnya, kemudian tuliskan kembali batasnya, misalnya y dari 0 sampai x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas y dari 0 sampai 1 pada wilayah di bawah y = x² hanya benar pada x = 1. Latihan: perbaiki batas y dari 0 sampai 4 pada wilayah di bawah y = x² dengan x dari 0 sampai 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang memang konstan; bentuk itu sah pada persegi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas berganda Bab 3 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 pemeriksaan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas konstan pada wilayah bersisi lengkung, sehingga sebagian wilayahnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah yang salah digambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa gambar wilayah, lalu mencocokkannya dengan ketaksamaan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan titik sudut wilayah</li>
    <li>Pemeriksaan arah pembukaan kurva</li>
    <li>Contoh y = x² dan y = 2 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar wilayah yang keliru menghasilkan batas yang keliru pula. Pemeriksaan dilakukan dengan mencocokkan titik sudut dan arah pembukaan kurvanya dengan ketaksamaan yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu periksa titik sudutnya, kemudian cocokkan dengan ketaksamaan batasnya, misalnya wilayah antara y = x² dan y = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x² dan y = 2 − x berpotongan di (−2, 4) dan (1, 1). Latihan: tentukan titik potong y = x² dan y = 3 − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; pemeriksaan dilakukan lewat titik potong dan tanda ketaksamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan grafik fungsi Buku 02 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian kesalahan yang sering terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar parabola terbuka ke arah yang salah, sehingga batas atas dan bawahnya tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Lupa faktor Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keberadaan faktor Jacobian, lalu menjelaskan akibat kelalaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor r pada koordinat kutub</li>
    <li>Akibat kelalaian pada nilai akhir</li>
    <li>Contoh cakram satuan dengan integran 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penggantian peubah menuntut faktor Jacobian pada unsur luas atau volumenya. Kelalaian faktor itu membuat hasilnya menyimpang, biasanya terlalu kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah peubahnya diganti, lalu periksa faktor Jacobiannya, kemudian kalikan unsur luasnya, misalnya faktor r pada koordinat kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram satuan dengan integran 1 bernilai π dengan faktor r, tetapi hanya 1 tanpa faktor itu. Latihan: hitung cakram berjari-jari 2 dengan dan tanpa faktor r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan faktor Jacobian; penurunannya ada pada Bab 8 dan Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai faktor Jacobian Bab 8 dan Subbab C Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 kesalahan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menambahkan faktor Jacobian, sehingga hasilnya bukan luas yang dicari.</p>

  </details>

  <details>
  <summary><h3>E. Batas luar yang masih memuat peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas luar yang belum selesai, lalu menyusun ulang integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas terluar harus konstan</li>
    <li>Penyusunan ulang urutan</li>
    <li>Contoh x dari 0 sampai y dengan y dari 0 sampai 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas terluar suatu integral lipat harus konstan, karena hasil akhirnya berupa bilangan. Batas luar yang masih memuat peubah menandakan urutannya belum disusun dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas terluarnya, lalu pilih peubah luar yang tepat, kemudian susun ulang batasnya, misalnya x dari 0 sampai y dengan y dari 0 sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas x dari 0 sampai y dan y dari 0 sampai 2 sudah benar karena batas luarnya konstan. Latihan: susun ulang batas y dari 0 sampai 2x dengan x dari 0 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tidak dapat ditulis dengan batas luar konstan; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan pertukaran urutan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 pemeriksaan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil yang masih memuat peubah sebagai jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>F. Menukar urutan tanpa mengubah batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki pertukaran urutan yang salah, lalu menyesuaikan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyesuaian batas setelah pertukaran</li>
    <li>Pemeriksaan nilai akhir</li>
    <li>Contoh segitiga 0 ≤ y ≤ x ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menukar lambang diferensial tanpa mengubah batas akan mengubah wilayahnya. Batas baru harus dibaca ulang dari wilayah yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu baca batas dengan arah baru, kemudian periksa nilai akhirnya, misalnya segitiga 0 ≤ y ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 0 ≤ y ≤ x ≤ 1 berubah menjadi x dari y sampai 1 setelah urutan ditukar. Latihan: tukar urutan pada wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang terbelah setelah ditukar; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 5 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian kesalahan yang sering terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan dengan batas yang tetap, sehingga nilai integralnya berubah.</p>

  </details>

  <details>
  <summary><h3>G. Menyimpulkan hasil tanpa taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan taksiran, lalu menolak hasil yang berada di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran bawah dan atas</li>
    <li>Pemeriksaan satuan hasil</li>
    <li>Contoh luas 32/3 pada wilayah antara y = x² dan y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral lipat sebaiknya diperiksa dengan taksiran bawah dan atasnya serta satuannya. Hasil di luar selang taksiran atau bersatuan salah pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selang taksirannya, lalu periksa satuannya, kemudian bandingkan hasilnya, misalnya luas 32/3 pada wilayah antara y = x² dan y = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas 32/3 terletak antara luas persegi 4 × 4 = 16 dan setengahnya, sehingga masuk akal. Latihan: periksa hasil 40 untuk luas wilayah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran yang lebih tajam; taksiran dipakai hanya sebagai penyaring kekeliruan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan menutup rangkaian kesalahan penulisan batas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 kesalahan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban akhir tanpa pemeriksaan taksiran maupun satuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Estimasi dan Pendekatan Integral Lipat secara Numerik (Pengantar)</h2></summary>

<p><strong>Batas bab:</strong> Hanya kuadratur tensor sederhana dua dan tiga dimensi dengan asumsi serta galat awal; aturan kuadratur satu dimensi milik Buku 33 Bab 6 sampai Bab 8 dan perluasan multidimensi belum mempunyai pemilik rinci sehingga tidak boleh ditagih ke Buku 33.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan diskrit dua dan tiga dimensi sebagai pengantar ke Buku 33. Batas: hanya kuadratur tensor sederhana dua dan tiga dimensi dengan asumsi serta galat awal; aturan kuadratur satu dimensi milik Buku 33 Bab 6 sampai Bab 8 dan perluasan multidimensi belum mempunyai pemilik rinci sehingga tidak boleh ditagih ke Buku 33.</p>

  <details>
  <summary><h3>A. Hampiran titik tengah dua dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghampiri integral lipat dua dengan titik tengah sel, lalu menaksir galatnya secara kasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian wilayah menjadi sel</li>
    <li>Nilai fungsi di titik tengah sel</li>
    <li>Contoh x² + y² pada persegi satuan dengan 2 × 2 sel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran titik tengah dua dimensi menjumlahkan nilai fungsi di titik tengah setiap sel dikali luas selnya. Hampirannya mendekati nilai eksak ketika selnya diperkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi wilayahnya menjadi sel, lalu ambil titik tengah tiap sel, kemudian jumlahkan nilai fungsi dikali luas sel, misalnya x² + y² pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran titik tengah dengan 2 × 2 sel untuk x² + y² pada persegi satuan bernilai 0,625, sedangkan nilai eksaknya 2/3 ≈ 0,667. Latihan: hitung hampiran dengan 4 × 4 sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan orde galat; penurunan orde menjadi bagian Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai jumlah Riemann Bab 1 dan titik tengah Buku 10 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 hampiran jumlah Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil titik sudut sel sebagai wakil, padahal titik tengah memberi hampiran yang lebih baik.</p>

  </details>

  <details>
  <summary><h3>B. Hampiran tiga dimensi dan biaya hitungnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghampiri integral lipat tiga, lalu menjelaskan pertumbuhan biaya hitungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian kotak menjadi sel ruang</li>
    <li>Pertumbuhan jumlah sel terhadap n</li>
    <li>Contoh x + y + z pada kotak satuan dengan 2 × 2 × 2 sel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran tiga dimensi memakai sel ruang dengan titik tengah masing-masing. Jumlah sel tumbuh sebanding pangkat tiga banyaknya pembagian, sehingga biaya hitungnya naik cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi kotaknya menjadi sel, lalu ambil titik tengahnya, kemudian jumlahkan nilai dikali volume sel, misalnya x + y + z pada kotak satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran 2 × 2 × 2 sel untuk x + y + z pada kotak satuan bernilai 1,5, sama dengan nilai eksaknya. Latihan: hitung jumlah sel bila pembagian dinaikkan menjadi 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan jumlah sel yang optimal; pembagian dipilih dari ketelitian yang diinginkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan jumlah Riemann tiga lapis Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 hampiran dan galat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan jumlah sel tanpa mempertimbangkan biaya hitung, sehingga perhitungannya tidak selesai.</p>

  </details>

  <details>
  <summary><h3>C. Aturan trapesium dan Simpson sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan satu dimensi sebagai pembanding, lalu menjelaskan batas pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan trapesium satu dimensi</li>
    <li>Aturan Simpson satu dimensi</li>
    <li>Contoh x² pada 0 ≤ x ≤ 1 dengan dua selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium dan Simpson satu dimensi dipakai sebagai pembanding hasil hampiran dua dimensi. Aturan Simpson lebih teliti pada fungsi licin, tetapi menuntut jumlah selang genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih aturan satu dimensi, lalu hitung hampirannya, kemudian bandingkan dengan hasil dua dimensi, misalnya x² pada 0 ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan trapesium dengan dua selang memberi 0,375 untuk x² pada 0 ≤ x ≤ 1, sedangkan Simpson memberi 1/3 tepat. Latihan: hitung aturan trapesium dengan empat selang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan aturan kuadratur; penurunannya ada pada Buku 33 Bab 6 sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan trapesium Buku 10 Bab 5 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian hampiran diskrit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan Simpson dengan jumlah selang ganjil, sehingga aturannya tidak dapat diterapkan.</p>

  </details>

  <details>
  <summary><h3>D. Asumsi yang menyertai hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan asumsi hampiran, lalu menjelaskan akibat pelanggarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan fungsi pada wilayah</li>
    <li>Keterbatasan perubahan fungsi di dalam sel</li>
    <li>Contoh fungsi yang berubah cepat dekat tepi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran numerik mengasumsikan fungsi kontinu dan perubahannya tidak terlalu cepat di dalam satu sel. Bila asumsi itu dilanggar, hampirannya dapat menyimpang jauh meski selnya kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan fungsinya, lalu periksa perubahan nilainya di dalam sel, kemudian perkecil selnya bila perlu, misalnya fungsi yang berubah cepat dekat tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang naik tajam di dekat tepi memerlukan sel lebih kecil agar hampirannya mendekati nilai eksak. Latihan: periksa hampiran 1/(x + 0,01) pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti kekonvergenan; asumsi hanya dipakai sebagai syarat pemakaian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kekontinuan Buku 03 Bab 3 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 hampiran jumlah Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil sel tanpa memeriksa kekontinuan, sehingga hampirannya tetap menyimpang.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir galat secara kasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hampiran secara kasar, lalu menentukan apakah hampirannya sudah memadai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua tingkat pembagian</li>
    <li>Selisih hasil sebagai taksiran galat</li>
    <li>Contoh x² + y² dengan 2 × 2 dan 4 × 4 sel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hampiran ditaksir dari selisih hasil dua tingkat pembagian yang berbeda. Selisih itu menjadi gambaran kasar seberapa jauh hasilnya masih bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hampiran dengan pembagian kasar, lalu hitung dengan pembagian lebih halus, kemudian bandingkan selisihnya, misalnya x² + y² pada 2 × 2 dan 4 × 4 sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran 0,625 pada 2 × 2 sel dan 0,656 pada 4 × 4 sel memberi selisih 0,031 untuk x² + y² pada persegi satuan. Latihan: hitung selisih antara 4 × 4 dan 8 × 8 sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberikan batas galat yang dijamin; taksiran hanya bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan hasil Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 hampiran dan galat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasilnya sudah tepat karena dua tingkat pembagian memberi angka yang berdekatan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah yang tidak persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani wilayah tidak persegi, lalu menjelaskan perlakuan sel di tepinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sel yang terpotong tepi wilayah</li>
    <li>Pilihan memperkecil sel atau memakai sel penuh</li>
    <li>Contoh wilayah segitiga dengan sel 2 × 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada wilayah tidak persegi, sebagian sel terpotong tepinya sehingga luasnya tidak penuh. Sel seperti itu dihitung dengan luas sebenarnya atau dihindari dengan memperkecil selnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai sel yang terpotong, lalu hitung luas sebenarnya tiap sel, kemudian jumlahkan, misalnya segitiga 0 ≤ y ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah segitiga 0 ≤ y ≤ x ≤ 1 dengan sel 2 × 2 memiliki dua sel penuh dan dua sel terpotong. Latihan: tentukan luas tiap sel terpotong untuk segitiga itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode sel adaptif; pembagian tetap seragam pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup pengantar numerik. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian hampiran diskrit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sel terpotong sebagai sel penuh, sehingga hasilnya melebihi luas wilayahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Integral Lipat Dua</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat kutub; seluruh latihan memakai koordinat kartesius agar pemeriksaannya ringkas.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan penulisan batas, pertukaran urutan, dan aplikasi dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Penulisan batas dari gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan batas dari gambar wilayah, lalu menyebutkan tipe wilayahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan wilayah tipe I dan tipe II</li>
    <li>Penulisan integral tanpa menghitung</li>
    <li>Contoh wilayah antara y = x² dan y = 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan penulisan batas menuntut pembacaan gambar wilayah dan penulisan integral yang sesuai. Hasilnya diperiksa dengan memastikan titik sudut wilayahnya terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu tentukan tipenya, kemudian tuliskan batasnya, misalnya wilayah antara y = x² dan y = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x² dan y = 2x pada 0 ≤ x ≤ 2 memakai batas y dari x² sampai 2x dengan luas 4/3. Latihan: tuliskan batas wilayah antara y = x² dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan lebih dari dua batas atas; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan luas wilayah Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.5 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas dalam dengan fungsi yang salah arah, sehingga luasnya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Pertukaran urutan untuk mempermudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan yang mempermudah, lalu menuliskan batas barunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan antiturunan yang tersedia</li>
    <li>Penulisan ulang batas</li>
    <li>Contoh ∫₀¹∫₀ʸ x² dx dy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pertukaran urutan memilih urutan yang membuat integralnya dapat diselesaikan. Batas barunya dibaca dari wilayah yang sama, bukan dari urutan semula.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa antiturunannya, lalu pilih urutan yang sesuai, kemudian tuliskan batas barunya, misalnya ∫₀¹∫₀ʸ x² dx dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫₀¹∫₀ʸ x² dx dy sama dengan ∫₀¹∫ₓ¹ x² dy dx dan bernilai 1/3. Latihan: tukar urutan ∫₀¹∫₀ˣ y² dy dx.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang tetap tanpa antiturunan setelah ditukar; kasus itu memakai hampiran Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pertukaran urutan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 dan §5.2 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan tanpa menyesuaikan batas, sehingga wilayahnya berubah menjadi segitiga lain.</p>

  </details>

  <details>
  <summary><h3>C. Volume benda di bawah permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume di bawah permukaan, lalu memeriksanya dengan taksiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran berupa tinggi permukaan</li>
    <li>Wilayah proyeksi pada bidang xy</li>
    <li>Contoh z = 2x + y di atas segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan volume memakai tinggi permukaan sebagai integran dengan wilayah proyeksinya sebagai batas. Hasilnya diperiksa dengan taksiran tinggi rata-rata dikali luas wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan proyeksinya, lalu tuliskan tingginya, kemudian integralkan pada wilayah itu, misalnya z = 2x + y di atas segitiga 0 ≤ y ≤ 1 − x/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume di bawah z = 2x + y di atas segitiga tersebut bernilai 5/3. Latihan: hitung volume di bawah z = x + 2y pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang memotong bidang xy di tengah wilayah; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume Bab 7 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, latihan campuran integral lipat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas wilayah sebagai volume, sehingga tinggi permukaannya terabaikan.</p>

  </details>

  <details>
  <summary><h3>D. Massa dan pusat massa pelat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa dan pusat massa pelat, lalu memeriksa letaknya di dalam wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai integran massa</li>
    <li>Momen terhadap kedua sumbu</li>
    <li>Contoh kepadatan 1 + x pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pusat massa menuntut massa dan kedua momennya. Letak pusat massanya diperiksa agar berada di dalam wilayah pelatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massanya, lalu hitung kedua momennya, kemudian bagi keduanya dengan massa, misalnya kepadatan 1 + x pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 1 + x pada persegi satuan memberi massa 3/2 dan pusat massa (5/9; 1/2). Latihan: tentukan pusat massa kepadatan 1 + y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelat berkepadatan negatif; kepadatan selalu positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai massa dan pusat massa Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.5 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi momen dengan luas wilayah, sehingga koordinat pusat massanya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Wilayah yang perlu dipecah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah wilayah, lalu menjumlahkan hasil tiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pergantian batas</li>
    <li>Penjumlahan dua integral</li>
    <li>Contoh wilayah antara y = x dan y = 4 − x² pada x ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemecahan wilayah menuntut penentuan titik pergantian lebih dahulu. Setelah itu tiap bagian dihitung dan hasilnya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik pergantiannya, lalu pecah wilayahnya, kemudian jumlahkan hasilnya, misalnya wilayah antara y = x dan y = 4 − x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x dan y = 4 − x² berpotongan di x = 1,64 sehingga perlu dua bagian bila dibatasi x ≥ 0. Latihan: tentukan titik potong y = x dan y = 4 − x² secara eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang memerlukan lebih dari dua bagian; latihan dibatasi pada dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemecahan wilayah Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 dan §5.2 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua bagian yang beririsan, sehingga sebagian wilayahnya terhitung dua kali.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi hasil latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil latihannya, lalu menolak jawaban yang tidak lolos pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan pada wilayah dan satuan</li>
    <li>Perbandingan dengan taksiran selang</li>
    <li>Contoh massa 3/2 pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban latihan diperiksa pada wilayahnya, satuannya, dan taksiran selangnya. Jawaban yang tidak lolos salah satu pemeriksaan diperbaiki, bukan dipertahankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa wilayahnya, lalu periksa satuannya, kemudian bandingkan dengan taksiran, misalnya massa 3/2 pada persegi satuan berkepadatan 1 sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 3/2 masuk akal karena kepadatan 1 + x pada persegi satuan terletak antara 1 dan 2. Latihan: periksa hasil 4 untuk massa kepadatan 1 + x pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan dua dimensi. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, latihan campuran integral lipat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban karena langkahnya rapi, tanpa memeriksa wilayah dan satuannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu Integral Lipat Tiga</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat silinder dan bola; seluruh latihan memakai koordinat kartesius.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih urutan integrasi dan memotong wilayah ruang yang tidak seragam.</p>

  <details>
  <summary><h3>A. Memilih urutan integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan integrasi, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan batas pada tiap urutan</li>
    <li>Jumlah batas konstan sebagai patokan</li>
    <li>Contoh tetrahedron 0 ≤ z ≤ 1 − x − y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemilihan urutan menuntut perbandingan bentuk batas pada beberapa urutan. Urutan dengan batas paling sederhana dipilih lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar urutan yang mungkin, lalu bandingkan batasnya, kemudian pilih yang paling sederhana, misalnya tetrahedron 0 ≤ z ≤ 1 − x − y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tetrahedron 0 ≤ z ≤ 1 − x − y memiliki volume 1/6 dan paling mudah dihitung pada urutan dz dy dx. Latihan: hitung volume tetrahedron 0 ≤ z ≤ 2 − x − y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas enam urutan sekaligus untuk setiap soal; latihan dibatasi pada dua urutan pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 13 dan volume benda ruang Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih urutan yang batas luarnya memuat peubah, sehingga hasilnya tidak selesai.</p>

  </details>

  <details>
  <summary><h3>B. Volume benda bersisi miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume benda bersisi miring, lalu memeriksanya dengan rumus limas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas z bergantung dua peubah</li>
    <li>Pemeriksaan dengan rumus limas</li>
    <li>Contoh limas dengan alas 2 × 2 dan tinggi 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan volume bersisi miring memakai batas z yang bergantung x dan y. Hasilnya diperiksa dengan rumus limas bila bendanya berbentuk limas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas z-nya, lalu susun batas alasnya, kemudian hitung dan periksa dengan rumus limas, misalnya limas beralas 2 × 2 dan tinggi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limas beralas 2 × 2 dan tinggi 2 memiliki volume 8/3, sama dengan hasil integral lipat tiganya. Latihan: hitung volume limas beralas 3 × 3 dan tinggi 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda dengan dua sisi miring berbeda; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 11 dan volume limas Buku 13 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 latihan campuran tiga dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas z konstan, sehingga bendanya berubah menjadi prisma.</p>

  </details>

  <details>
  <summary><h3>C. Massa benda berkepadatan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa benda berkepadatan ruang, lalu memeriksanya dengan taksiran selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai fungsi tiga peubah</li>
    <li>Taksiran massa dari kepadatan terkecil dan terbesar</li>
    <li>Contoh kepadatan z² pada kubus satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan massa benda ruang memakai kepadatan tiga peubah sebagai integran. Hasilnya diperiksa dengan mengalikan volume benda dengan kepadatan terkecil dan terbesarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massanya, lalu tentukan kepadatan terkecil dan terbesarnya, kemudian apit hasilnya, misalnya kepadatan z² pada kubus satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z² pada kubus satuan memberi massa 1/3, terletak antara 0 dan 1 sesuai taksiran. Latihan: hitung massa kepadatan z³ pada kubus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda berkepadatan tidak kontinu; kepadatan selalu kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai massa benda ruang Bab 12 dan taksiran Bab 6. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kepadatan rata-rata dengan volume tanpa memeriksa sebarannya, sehingga hasilnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>D. Pusat massa benda ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa benda ruang, lalu memeriksa letaknya di dalam benda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga momen terhadap bidang koordinat</li>
    <li>Pusat massa pada benda simetris</li>
    <li>Contoh kepadatan z pada kubus satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pusat massa benda ruang menuntut massa dan tiga momennya. Pada benda simetris, sebagian koordinatnya dapat disimpulkan tanpa perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama manfaatkan simetri, lalu hitung massa dan momen yang diperlukan, kemudian bagi dengan massanya, misalnya kepadatan z pada kubus satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan z pada kubus satuan memberi pusat massa (1/2; 1/2; 2/3) karena dua koordinatnya simetris. Latihan: tentukan pusat massa kepadatan z pada balok 1 × 1 × 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda tanpa simetri pada ketiga arah; latihan dibatasi pada benda simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pusat massa Bab 12 dan simetri Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan simetri lalu salah menetapkan koordinat momen yang harusnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Memecah benda ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah benda ruang, lalu menjumlahkan volume tiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang pemecah di dalam benda</li>
    <li>Dua integral lipat tiga yang dijumlahkan</li>
    <li>Contoh kerucut terpancung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemecahan benda ruang memecah benda pada bidang tertentu. Batas tiap bagian ditulis terpisah, lalu volumenya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bidang pemecahnya, lalu susun batas tiap bagian, kemudian jumlahkan hasilnya, misalnya kerucut terpancung setinggi 2 dengan jari-jari 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut terpancung dengan jari-jari bawah 2, jari-jari atas 1, dan tinggi 2 memiliki volume 14π/3. Latihan: hitung volume kerucut terpancung dengan jari-jari 3 dan 1 serta tinggi 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang pemecah miring; bentuk itu memerlukan penggantian peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemecahan wilayah Bab 14 dan volume Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 latihan campuran tiga dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu batas z untuk benda yang batas atasnya berganti, sehingga sebagian bendanya hilang.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi hasil latihan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil latihannya, lalu memperbaiki jawaban yang gagal diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan satuan dan volume</li>
    <li>Perbandingan dengan rumus bangun ruang</li>
    <li>Contoh volume tetrahedron 1/6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban tiga dimensi diperiksa satuannya, batas volumenya, dan rumus bangun pembandingnya. Jawaban yang gagal salah satu pemeriksaan diperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuannya, lalu bandingkan dengan rumus bangun pembanding, kemudian periksa batas volumenya, misalnya volume tetrahedron 1/6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume tetrahedron 1/6 lebih kecil daripada kotak satuan yang memuatnya, sehingga masuk akal. Latihan: periksa hasil 2 untuk volume tetrahedron pada kotak satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan tiga dimensi. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Triple Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang lebih besar daripada bangun pemuatnya karena langkah integralnya rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan: Dua Dimensi dan Tiga Dimensi dalam Satu Kerangka</h2></summary>

<p><strong>Batas bab:</strong> Tanpa materi baru; setiap subbab hanya merangkum gagasan dari Bab 1 sampai Bab 18.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan konsep dan teknik integral lipat dua dan tiga berdampingan.</p>

  <details>
  <summary><h3>A. Akumulasi: luas dan volume sebagai satu gagasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akumulasi dua dan tiga dimensi sebagai satu gagasan, lalu menempatkannya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur luas dan unsur volume</li>
    <li>Peran integran sebagai kerapatan besaran</li>
    <li>Contoh luas dan volume dari integran tetap 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral lipat dua dan tiga sama-sama menjumlahkan kerapatan besaran pada potongan wilayah. Bedanya hanya dimensi potongan itu: luas pada dua dimensi dan volume pada tiga dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan dimensi wilayahnya, lalu pilih unsur luas atau volumenya, kemudian kalikan dengan integrannya, misalnya integran tetap 1 memberi luas atau volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran tetap 1 pada cakram satuan memberi luas π, sedangkan pada bola satuan memberi volume 4π/3. Latihan: sebutkan unsur yang dipakai untuk massa pelat dan massa benda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akumulasi pada dimensi lebih tinggi; kerangkanya berhenti pada tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau Bab 1, Bab 7, dan Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.7 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar unsur luas dengan unsur volume, sehingga satuannya tidak sesuai besaran yang dicari.</p>

  </details>

  <details>
  <summary><h3>B. Batas: satu pasang, dua pasang, dan tiga pasang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan penulisan batas pada kedua dimensi, lalu menyebutkan aturan yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas terluar selalu konstan</li>
    <li>Batas dalam boleh bergantung peubah luar</li>
    <li>Contoh tetrahedron dan segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan penulisan batas sama pada kedua dimensi: batas terluar konstan dan batas dalam boleh bergantung peubah di luarnya. Jumlah pasang batas mengikuti banyaknya peubah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas terluarnya, lalu susun batas dalamnya, kemudian cocokkan dengan gambar wilayahnya, misalnya segitiga dan tetrahedron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 0 ≤ y ≤ 1 − x dengan x dari 0 sampai 1 menjadi tetrahedron bila ditambah z dari 0 sampai 1 − x − y. Latihan: tambahkan batas z untuk segitiga 0 ≤ y ≤ x dengan x dari 0 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang batasnya tidak dapat ditulis dengan satu pasang; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau Bab 3, Bab 4, dan Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.4 ringkasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan batas terluar memuat peubah, sehingga hasil akhirnya bukan bilangan.</p>

  </details>

  <details>
  <summary><h3>C. Pertukaran urutan dan biayanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pertukaran urutan pada kedua dimensi, lalu menyebutkan biaya hitungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua urutan pada dua dimensi</li>
    <li>Enam urutan pada tiga dimensi</li>
    <li>Contoh nilai yang tetap sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertukaran urutan pada tiga dimensi memiliki enam kemungkinan, bukan dua. Biaya pemeriksaannya bertambah, tetapi syariatnya sama: wilayahnya harus dibaca ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar urutan yang mungkin, lalu periksa batas tiap urutan, kemudian pilih yang paling sederhana, misalnya kotak satuan dengan enam urutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kotak satuan, keenam urutan memberi nilai 1/8 untuk integran x y z. Latihan: sebutkan dua urutan pada segitiga 0 ≤ y ≤ x ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan urutan secara otomatis; pilihan dilakukan dengan membandingkan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau pertukaran urutan pada Bab 5 dan pada Bab 13. Sumber: Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, ringkasan *Multiple Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pertukaran urutan tidak mengubah batas, sehingga wilayahnya ikut berubah.</p>

  </details>

  <details>
  <summary><h3>D. Kepadatan dan besaran terakumulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kepadatan bidang dan kepadatan ruang, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan per luas dan per volume</li>
    <li>Massa serta pusat massa pada kedua dimensi</li>
    <li>Contoh kepadatan tetap pada cakram dan bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan bidang bersatuan massa per luas, sedangkan kepadatan ruang bersatuan massa per volume. Pola perhitungan massa dan pusat massanya sama, hanya jumlah momennya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis kepadatannya, lalu hitung massa dan momennya, kemudian bagi momen dengan massanya, misalnya kepadatan tetap pada cakram dan bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan tetap pada cakram berjari-jari 1 memberi massa π, sedangkan pada bola berjari-jari 1 memberi massa 4π/3. Latihan: sebutkan banyaknya momen pada pelat dan pada benda ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas momen inersia; kerangkanya berhenti pada pusat massa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau pusat massa bidang Bab 9 dan pusat massa ruang Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.7 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai momen dua dimensi untuk benda ruang, sehingga koordinat pusat massanya kurang satu.</p>

  </details>

  <details>
  <summary><h3>E. Peta ringkas seluruh buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta ringkas seluruh buku, lalu menunjukkan hubungan antarbabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur dari akumulasi ke aplikasi</li>
    <li>Tempat perubahan peubah dalam alur itu</li>
    <li>Contoh penempatan tiga soal pada peta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta buku ini bergerak dari akumulasi, ke penulisan batas, ke evaluasi, lalu ke aplikasi luas, volume, dan massa. Perubahan peubah serta pemecahan wilayah menjadi alat bantu di sepanjang alur itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama letakkan soalnya pada alur, lalu pilih alat bantunya, kemudian periksa hasilnya, misalnya soal bervolume dengan batas miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal luas wilayah melengkung berada di awal alur, soal volume bersisi miring di tengah, dan soal massa ruang di akhir. Latihan: letakkan soal perubahan peubah pada peta itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kaitan dengan buku lain selain penunjukan batasnya; peta dibatasi pada isi buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau Bab 17 dan Bab 18 serta menutup rangkaian tinjauan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.4 ringkasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan soal perubahan peubah di awal alur, sehingga alat yang dipilih tidak sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Peta Keputusan: Memilih Urutan Integrasi dan Wilayah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemilihan sistem koordinat; keputusan itu menjadi milik Buku 20 Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menyusun kriteria pemilihan peubah integrasi pertama berdasarkan bentuk batas wilayah.</p>

  <details>
  <summary><h3>A. Pertanyaan pertama: berapa dimensi wilayahnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi wilayah lebih dahulu, lalu memilih jenis integral yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah bidang dan wilayah ruang</li>
    <li>Besaran yang dicari sebagai penentu kedua</li>
    <li>Contoh luas pelat dan volume benda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan pertama selalu dimensi wilayahnya, karena dimensi itu menentukan jenis integral yang dipakai. Besaran yang dicari menjadi penentu kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan dimensi wilayahnya, lalu tentukan besarannya, kemudian pilih integral lipat dua atau tiga, misalnya luas pelat dan volume benda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas pelat memakai integral lipat dua, sedangkan volume benda ruang memakai integral lipat tiga. Latihan: tentukan jenis integral untuk massa pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas besaran yang dapat dihitung dengan kedua jenis integral; pilihan jatuh pada yang lebih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 dan Bab 11 serta peta keputusan Buku 01 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integral lipat tiga untuk wilayah bidang, sehingga muncul batas yang tidak diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan kedua: sisi mana yang paling mudah dijadikan batas dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sisi batas dalam, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan sisi datar dan sisi lengkung</li>
    <li>Sisi yang tidak memerlukan akar</li>
    <li>Contoh wilayah antara y = x² dan y = 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dalam dipilih dari sisi wilayah yang bentuk fungsinya paling sederhana. Sisi yang memerlukan akar atau dua cabang dihindari bila ada pilihan lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk setiap sisinya, lalu pilih sisi yang tanpa akar, kemudian susun batasnya, misalnya wilayah antara y = x² dan y = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah antara y = x² dan y = 2x lebih mudah ditulis dengan y sebagai batas dalam. Latihan: bandingkan kedua pilihan untuk wilayah antara x = y² dan x = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sisi yang keduanya memerlukan akar; bentuk itu memakai pemecahan wilayah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan wilayah tipe I serta tipe II Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 strategi penulisan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sisi lengkung sebagai batas dalam, sehingga perhitungannya memerlukan akar yang tidak perlu.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan ketiga: apakah wilayah perlu dipecah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kebutuhan pemecahan, lalu memilih titik pecahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi yang berganti fungsi</li>
    <li>Titik potong sebagai titik pecah</li>
    <li>Contoh wilayah berbentuk huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah perlu dipecah bila salah satu sisinya berganti fungsi. Titik pecahnya adalah titik potong tempat pergantian itu terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sisi wilayahnya, lalu cari titik potongnya, kemudian pecah wilayahnya, misalnya wilayah huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah huruf L dengan sisi 2 perlu dipecah pada x = 1 menjadi dua bagian. Latihan: tentukan titik pecah wilayah di bawah y = x² dan di atas y = 0 dengan x sampai 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan lebih dari dua titik pecah; bentuk itu dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemecahan wilayah Bab 14. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian strategi memilih urutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu integral untuk wilayah yang sisinya berganti, sehingga sebagian wilayahnya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan keempat: apakah ada simetri yang dapat dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri wilayah, lalu menyederhanakan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri wilayah dan integran</li>
    <li>Suku yang langsung hilang</li>
    <li>Contoh x pada cakram berpusat di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri wilayah yang disertai integran ganjil membuat sebagian suku langsung hilang. Pemeriksaan itu dilakukan sebelum integrasi dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian hilangkan suku ganjilnya, misalnya x pada cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x pada cakram berpusat di titik asal bernilai nol sehingga tidak perlu dihitung. Latihan: periksa integran x y pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap garis miring; simetri dibatasi pada sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai simetri Bab 6 dan Subbab A sampai C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral nol tanpa memeriksa kegenapan integrannya.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan dalam satu tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta keputusan dalam satu tabel, lalu menerapkannya pada tiga soal berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat pertanyaan berurutan</li>
    <li>Pilihan tindakan pada setiap jawaban</li>
    <li>Contoh tiga soal dengan jalur berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memuat empat pertanyaan berurutan tentang dimensi, sisi batas, pemecahan, dan simetri. Keempat jawaban itu menentukan bentuk integral yang ditulis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ajukan keempat pertanyaannya, lalu tuliskan integralnya, kemudian periksa hasilnya, misalnya soal luas, volume, dan massa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal luas wilayah lengkung berhenti pada pertanyaan pertama, sedangkan soal massa ruang melewati keempat pertanyaan. Latihan: susun jalur untuk soal volume bersisi miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan koordinat khusus; keputusan itu ada pada Buku 20 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 01 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 strategi penulisan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pertanyaan simetri, sehingga perhitungannya menjadi jauh lebih panjang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal yang dapat diselesaikan dua jalur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu soal dengan dua jalur, lalu membandingkan hasil dan panjang langkahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur tipe I dan tipe II</li>
    <li>Kesamaan hasil sebagai pemeriksa</li>
    <li>Contoh segitiga 0 ≤ y ≤ 1 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal dapat diselesaikan dengan dua jalur dan memberi hasil yang sama. Perbandingan itu dipakai sebagai pemeriksa, bukan sebagai keharusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu jalur, lalu selesaikan dengan jalur lain, kemudian bandingkan hasilnya, misalnya segitiga 0 ≤ y ≤ 1 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga 0 ≤ y ≤ 1 − x memberi luas 1/2 pada kedua jalur penulisan batas. Latihan: bandingkan kedua jalur untuk wilayah 0 ≤ y ≤ x² dengan x dari 0 sampai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang hanya dapat diselesaikan satu jalur; contoh dibatasi pada wilayah sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup peta keputusan. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian strategi memilih urutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan hasil membuktikan kebenaran cara, padahal keduanya dapat salah pada batas yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Aplikasi Terpadu: Luas, Massa, dan Pusat Massa dalam Satu Masalah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa momen inersia; besaran yang dihitung dibatasi pada luas, massa, dan pusat massa.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan satu wilayah yang menuntut ketiga besaran dengan data yang saling terkait.</p>

  <details>
  <summary><h3>A. Menetapkan wilayah dan data kepadatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan wilayah dan data kepadatan, lalu menuliskan keduanya dalam satu model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah dari batas kurva</li>
    <li>Kepadatan sebagai fungsi dua peubah</li>
    <li>Contoh segitiga (0, 0), (2, 0), (0, 2) dengan kepadatan 1 + x + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model masalah memuat wilayah dan kepadatan sekaligus. Wilayah ditulis dengan ketaksamaan batas, sedangkan kepadatan ditulis sebagai fungsi yang berlaku pada seluruh wilayah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batas wilayahnya, lalu tuliskan kepadatannya, kemudian periksa kesesuaian keduanya, misalnya segitiga dengan kepadatan 1 + x + y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga dengan titik (0, 0), (2, 0), dan (0, 2) memiliki batas y dari 0 sampai 2 − x. Latihan: tuliskan wilayah yang sama dengan tipe II.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang berbeda antarbagian wilayah; kepadatan dianggap satu fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan kepadatan Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.5 dan §15.6 aplikasi terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kepadatan pada wilayah yang lebih luas daripada wilayah pelatnya, sehingga massanya kelebihan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung luas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas wilayah, lalu memakainya sebagai pemeriksa massa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran tetap 1 pada wilayah</li>
    <li>Pemeriksaan dengan rumus luas segitiga</li>
    <li>Contoh segitiga dengan alas 2 dan tinggi 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah dihitung lebih dahulu karena menjadi pembanding massa. Pada segitiga, luasnya diperiksa dengan rumus setengah alas kali tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batasnya, lalu integralkan fungsi 1, kemudian periksa dengan rumus bangunnya, misalnya segitiga dengan alas 2 dan tinggi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0, 0), (2, 0), (0, 2) memiliki luas 2, sama dengan setengah alas kali tinggi. Latihan: hitung luas segitiga (0, 0), (3, 0), (0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas permukaan lengkung; bentuk itu menjadi milik Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas wilayah Bab 7 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 aplikasi terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas bangun luar sebagai luas wilayah, sehingga pemeriksaan massanya ikut salah.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung massa dan momen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa dan momen, lalu memastikan satuannya sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa sebagai integral kepadatan</li>
    <li>Momen terhadap kedua sumbu</li>
    <li>Contoh kepadatan 1 + x + y pada segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa dihitung dari integral kepadatan, sedangkan momen dihitung dari kepadatan dikali jarak ke sumbunya. Keduanya memakai wilayah yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massanya, lalu hitung kedua momennya, kemudian periksa satuannya, misalnya kepadatan 1 + x + y pada segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 1 + x + y pada segitiga tersebut memberi massa 14/3 dan momen 10/3 pada kedua sumbu. Latihan: hitung massa untuk kepadatan 2 + x pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang berubah tanda; kepadatan selalu positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai massa dan momen Bab 9 serta Subbab B. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung momen dengan lengan yang tertukar, sehingga pusat massanya bercermin.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan pusat massa dan menafsirkannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa, lalu menafsirkan letaknya bagi keseimbangan pelat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat massa sebagai momen dibagi massa</li>
    <li>Pemeriksaan letak di dalam wilayah</li>
    <li>Contoh pusat massa (5/7; 5/7)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat massa adalah momen dibagi massa pada kedua arah. Letaknya menandakan titik tempat pelat seimbang bila ditumpu di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi momen dengan massanya, lalu periksa letaknya di dalam wilayah, kemudian tafsirkan, misalnya pusat massa (5/7; 5/7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 1 + x + y pada segitiga tersebut memberi pusat massa (5/7; 5/7) yang bergeser ke sisi miring. Latihan: tafsirkan pergeseran itu bila kepadatannya seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan pelat secara mekanika; tafsir dibatasi pada letak titik seimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pusat massa Bab 9 dan Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.5 dan §15.6 aplikasi terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pusat massa di titik berat segitiga, padahal kepadatannya tidak seragam.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan menyeluruh ketiga besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketiga besaran secara menyeluruh, lalu menolak hasil yang tidak konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa terletak antara kepadatan terkecil dan terbesar dikali luas</li>
    <li>Pusat massa di dalam wilayah</li>
    <li>Konsistensi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga besaran diperiksa bersama: massa harus terletak di antara kedua batas taksirannya, pusat massa harus di dalam wilayah, dan satuannya harus konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa massa dengan taksiran, lalu periksa letak pusat massanya, kemudian periksa satuannya, misalnya massa 14/3 pada luas 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 14/3 terletak antara 2·1 dan 2·5 sehingga masuk akal bagi kepadatan 1 + x + y. Latihan: periksa hasil massa 12 untuk kasus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan pemeriksaan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 aplikasi terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima massa yang melebihi batas taksirannya karena momennya sudah benar.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah dengan kepadatan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus kepadatan tetap, lalu menjelaskan hubungannya dengan titik berat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat massa yang berimpit dengan titik berat</li>
    <li>Penyederhanaan karena kepadatan dapat dikeluarkan</li>
    <li>Contoh kepadatan tetap 2 pada segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kepadatan tetap, pusat massa berimpit dengan titik berat wilayahnya karena kepadatan dapat dikeluarkan dari integral. Kasus itu menjadi pemeriksa hasil pada kepadatan tidak tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama keluarkan kepadatan tetapnya, lalu hitung titik berat wilayahnya, kemudian bandingkan dengan hasil kepadatan tidak tetap, misalnya kepadatan tetap 2 pada segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan tetap 2 pada segitiga tersebut memberi pusat massa (2/3; 2/3), yaitu titik beratnya. Latihan: bandingkan dengan hasil (5/7; 5/7) pada kepadatan 1 + x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan tetap yang hanya berlaku pada sebagian wilayah; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menutup rangkaian aplikasi terpadu. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pusat massa sama dengan titik berat meskipun kepadatannya berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi Kasus: Menghitung Besaran Akumulatif pada Wilayah Rumit</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada satu domain dua dimensi dengan batas parabola dan garis; volume yang dihitung memakai bidang atas datar miring, bukan permukaan lengkung.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyelesaian akumulasi pada wilayah berkelok dari gambar sampai angka akhir. Spesifikasi kasus: satu domain lipat terpotong beserta batas integral yang diserahkan.</p>

  <details>
  <summary><h3>A. Membedah domain lipat terpotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedah domain lipat terpotong, lalu menyebutkan batas bawah dan atasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain antara y = x² dan y = 2 − x</li>
    <li>Titik potong sebagai ujung selang</li>
    <li>Contoh domain terpotong pada −2 ≤ x ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain kasus ini dibatasi parabola y = x² di bawah dan garis y = 2 − x di atas. Ujung selangnya adalah titik potong kedua kurva, yaitu x = −2 dan x = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potongnya, lalu tentukan batas bawah dan atasnya, kemudian tuliskan selangnya, misalnya domain antara y = x² dan y = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: domain antara y = x² dan y = 2 − x memiliki titik potong (−2, 4) dan (1, 1) sehingga selangnya −2 ≤ x ≤ 1. Latihan: tentukan titik potong y = x² dan y = 3 − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain yang terbelah dua oleh kurva ketiga; bentuk itu dipecah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai wilayah tipe I Bab 4 dan titik potong Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 dan §15.6 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil ujung selang dari gambar tanpa menghitung titik potongnya, sehingga batasnya bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Batas integral yang diserahkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan batas integral yang diserahkan, lalu memeriksanya dengan titik uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dalam dari x² sampai 2 − x</li>
    <li>Batas luar dari −2 sampai 1</li>
    <li>Contoh pemeriksaan titik (0; 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral kasus ini ditulis dengan integral luar dari −2 sampai 1 dan integral dalam dari x² sampai 2 − x. Keduanya diperiksa dengan satu titik uji di dalam domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batasnya, lalu pilih titik uji, kemudian periksa ketaksamaannya, misalnya titik (0; 1) memenuhi 0 ≤ 1 ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0; 1) memenuhi 0² = 0 ≤ 1 ≤ 2 − 0 = 2 sehingga berada di dalam domain. Latihan: periksa titik (0,5; 2) pada domain yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penulisan batas dengan urutan terbalik; bentuk itu dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas berganda Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 studi kasus wilayah terpotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas luar sebagai fungsi x, sehingga hasil akhirnya masih memuat peubah.</p>

  </details>

  <details>
  <summary><h3>C. Luas domain sebagai pemeriksa awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas domain, lalu memakainya sebagai pemeriksa besaran berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran tetap 1 pada domain</li>
    <li>Pemeriksaan dengan luas bangun pembanding</li>
    <li>Contoh luas 9/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas domain dihitung lebih dahulu sebagai pemeriksa awal. Nilainya menjadi pembanding bagi massa dan volume pada subbab berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama integralkan selisih batasnya, lalu hitung hasilnya, kemudian bandingkan dengan luas bangun pembanding, misalnya luas 9/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: domain antara y = x² dan y = 2 − x memiliki luas 9/2 ≈ 4,5 satuan luas. Latihan: hitung luas domain antara y = x² dan y = 3 − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas bangun pembanding yang tidak tersedia; pemeriksaan memakai taksiran selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas wilayah Bab 7 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, studi kasus domain lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan selisih batas dengan urutan terbalik, sehingga luasnya menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>D. Volume di atas domain dengan bidang atas miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume di atas domain, lalu memilih bidang atasnya sebagai integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang atas z = 2 − x sebagai integran</li>
    <li>Batas z dari 0 sampai 2 − x</li>
    <li>Contoh volume 81/20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume pada kasus ini memakai bidang atas z = 2 − x sehingga integran volumnya bergantung pada x saja. Batas z berjalan dari bidang z = 0 sampai bidang miring itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bidang atasnya, lalu tuliskan batas z, kemudian integralkan pada domain, misalnya bidang atas z = 2 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume di atas domain dan di bawah z = 2 − x bernilai 81/20 = 4,05 satuan volume. Latihan: hitung volume dengan bidang atas z = 3 − x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang atas yang memotong domain di tengah; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai volume benda ruang Bab 11 dan Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 dan §15.6 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bidang atas konstan, sehingga volumenya dihitung sebagai luas dikali tinggi tetap.</p>

  </details>

  <details>
  <summary><h3>E. Massa dan momen dengan kepadatan 2 + x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa dan momen, lalu memeriksanya dengan taksiran selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan 2 + x pada domain</li>
    <li>Momen terhadap kedua sumbu</li>
    <li>Contoh massa 27/4 dan momen 351/40 serta −27/20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan kasus ini adalah 2 + x yang selalu positif pada domain. Massa dan momennya dihitung dengan integran kepadatan dikali lengan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung massanya, lalu hitung kedua momennya, kemudian periksa tanda momennya, misalnya kepadatan 2 + x pada domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 2 + x pada domain memberi massa 27/4 = 6,75 serta momen 351/40 = 8,775 dan −27/20 = −1,35. Latihan: hitung massa untuk kepadatan 3 + x pada domain yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang berubah tanda pada domain; kepadatan selalu positif di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai massa dan momen Bab 9 serta Subbab B. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 studi kasus wilayah terpotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda momen yang negatif, sehingga koordinat pusat massanya bergeser ke sisi yang salah.</p>

  </details>

  <details>
  <summary><h3>F. Pusat massa dan tafsirnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat massa, lalu menafsirkan pergeserannya terhadap titik berat domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat massa (−1/5; 13/10)</li>
    <li>Perbandingan dengan titik berat domain</li>
    <li>Pemeriksaan letak di dalam domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat massa kasus ini terletak di (−1/5; 13/10), yaitu (−0,2; 1,3). Letaknya bergeser ke kiri dan ke atas karena kepadatan 2 + x lebih besar pada sisi kiri domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi momen dengan massanya, lalu periksa letaknya di dalam domain, kemudian tafsirkan arah pergeserannya, misalnya (−0,2; 1,3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat massa (−1/5; 13/10) berada di dalam domain dan bergeser ke kiri dari titik beratnya. Latihan: tafsirkan arah pergeseran bila kepadatannya 2 − x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan pelat secara mekanika; tafsir dibatasi pada arah pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pusat massa Bab 9 dan Subbab E. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, studi kasus domain lipat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pergeseran tanpa memeriksa sebaran kepadatannya, sehingga arahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>G. Kasus batas: pemeriksaan di titik potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil di titik potong, lalu memastikan batasnya menutup rapat di kedua ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan batas di x = −2 dan x = 1</li>
    <li>Nilai kedua batas yang sama di ujung</li>
    <li>Contoh 4 = 4 dan 1 = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di kedua ujung selang, batas bawah dan batas atas harus memberi nilai yang sama. Bila tidak sama, titik potongnya salah dan seluruh hasil kasus ini perlu dihitung ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai batas bawah di ujungnya, lalu hitung batas atasnya, kemudian bandingkan, misalnya 4 = 4 di x = −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di x = −2 kedua batas bernilai 4, dan di x = 1 kedua batas bernilai 1, sehingga selangnya menutup rapat. Latihan: periksa penutupan selang untuk domain antara y = x² dan y = 3 − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain yang batasnya bersilangan di tengah selang; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan menutup studi kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 dan §15.6 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu ujung selang, sehingga titik potong yang salah tetap lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Latihan Aplikasi Lintas Topik dan Verifikasi Akhir</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat kutub, silinder, dan bola; latihan penutup memakai koordinat kartesius dengan perubahan peubah umum.</p>

<p><strong>Catatan:</strong> Bab ini menutup buku dengan latihan lintas topik beserta pemeriksaan hasil terhadap estimasi kasar.</p>

  <details>
  <summary><h3>A. Latihan gabungan luas, volume, dan massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan gabungan tiga besaran, lalu memeriksa konsistensi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu domain dengan tiga besaran</li>
    <li>Pemeriksaan silang antarbesaran</li>
    <li>Contoh persegi satuan berkepadatan 1 + x y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan gabungan menuntut luas, volume, dan massa dari satu domain. Ketiga hasilnya diperiksa silang agar saling konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luasnya, lalu hitung volumenya, kemudian hitung massanya, misalnya persegi satuan berkepadatan 1 + x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi satuan berluas 1 dengan kepadatan 1 + x y bermassa 5/4 dan volumenya di bawah z = 1 sama dengan 1. Latihan: hitung massa kepadatan 2 + x y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain tiga dimensi dengan kepadatan dan volume sekaligus; latihan dibatasi pada dua tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7, Bab 9, dan Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.9 latihan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan massa dengan volume padahal satuannya berbeda, sehingga pemeriksaan silangnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>B. Latihan perubahan peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan perubahan peubah, lalu memeriksa hasilnya dengan luas domain asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan penggantian yang meluruskan batas</li>
    <li>Jacobian sebagai faktor luas</li>
    <li>Contoh u = x + y, v = x − y pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan perubahan peubah menuntut pemilihan penggantian yang membuat batas menjadi datar. Hasilnya diperiksa dengan membandingkan luas domain asal dan luas bayangannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih penggantiannya, lalu hitung Jacobiannya, kemudian periksa hasilnya, misalnya u = x + y dan v = x − y pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian u = x + y dan v = x − y memiliki Jacobian −2 sehingga luasnya dihitung dengan faktor 2. Latihan: hitung Jacobian penggantian u = 2x, v = 3y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian dengan Jacobian nol; bentuk itu dikecualikan pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai perubahan peubah Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.7 latihan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti peubah tanpa menyesuaikan batasnya, sehingga domainnya ikut berubah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan taksiran dan hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir integral, lalu membandingkan taksiran dengan hampiran numeriknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang taksiran dari nilai integran</li>
    <li>Hampiran titik tengah</li>
    <li>Contoh x² + y² pada persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan taksiran memakai selang nilai integran dan hampiran titik tengah. Kedua hasil itu dibandingkan dengan nilai eksaknya bila tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun selang taksirannya, lalu hitung hampiran titik tengahnya, kemudian bandingkan keduanya, misalnya x² + y² pada persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² pada persegi satuan terletak antara 0 dan 2, dengan hampiran 0,625 dan nilai eksak 2/3. Latihan: susun selang taksiran untuk x y pada persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan orde galat hampiran; penurunannya ada pada Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Bab 6 dan hampiran Bab 16. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* sampai *I.3*, latihan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hampiran sudah pasti benar hanya karena terletak di dalam selang taksirannya.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi akhir: satuan dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi satuan dan tanda hasil, lalu memperbaiki jawaban yang menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan hasil sesuai besaran</li>
    <li>Tanda hasil sesuai tafsir</li>
    <li>Contoh luas dan massa pada satu domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi akhir memeriksa satuan dan tanda setiap hasil. Luas dan massa harus positif, sedangkan momen boleh bertanda menurut letak massanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuannya, lalu periksa tandanya, kemudian cocokkan dengan tafsirnya, misalnya luas dan massa harus positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: momen −27/20 pada studi kasus Bab 22 sah karena massanya lebih banyak di sisi x negatif. Latihan: periksa tanda momen untuk kepadatan 2 − x pada domain yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian angka; verifikasi dibatasi pada satuan, tanda, dan taksiran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan pemeriksaan Bab 22. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.9 latihan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif pada momen karena menganggapnya kekeliruan hitung.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi akhir: taksiran kasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil dengan taksiran kasar, lalu menyaring kekeliruan besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dengan luas atau volume bangun pembanding</li>
    <li>Penyaringan kekeliruan satu orde</li>
    <li>Contoh volume 81/20 pada domain berluas 9/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran kasar membandingkan hasil dengan bangun pembandingnya. Cara itu menyaring kekeliruan besar, meskipun tidak membuktikan kebenaran hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung nilai kasarnya, kemudian bandingkan, misalnya volume 81/20 pada domain berluas 9/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 81/20 = 4,05 masuk akal karena domain berluas 4,5 dengan tinggi rata-rata sekitar 0,9. Latihan: periksa hasil volume 40 untuk kasus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran hanya dipakai sebagai penyaring.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan taksiran Bab 21. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.7 latihan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang berbeda satu orde dari taksirannya karena langkah aljabarnya rapi.</p>

  </details>

  <details>
  <summary><h3>F. Penutup: kebiasaan memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kebiasaan memeriksa hasil, lalu menerapkannya pada soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pemeriksaan baku</li>
    <li>Pemeriksaan batas, satuan, tanda, dan taksiran</li>
    <li>Contoh penerapan pada satu soal baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebiasaan memeriksa hasil disusun berurutan: batas, satuan, tanda, lalu taksiran. Urutan itu dipakai pada setiap soal baru sebelum jawabannya ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batasnya, lalu satuannya, kemudian tandanya, dan terakhir taksirannya, misalnya soal massa pada domain lengkung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal massa pada domain lengkung diperiksa batasnya, lalu satuannya kg, tandanya positif, dan taksirannya masuk akal. Latihan: terapkan urutan itu pada soal volume di Bab 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; kebiasaan ini disusun untuk pemeriksaan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan E serta menutup rangkaian buku. Sumber: MIT OpenCourseWare 18.02SC, *Notes I.1* sampai *I.3*, latihan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil hanya pada satu aspek, sehingga kekeliruan pada aspek lain tetap lolos.</p>

  </details>

</details>
