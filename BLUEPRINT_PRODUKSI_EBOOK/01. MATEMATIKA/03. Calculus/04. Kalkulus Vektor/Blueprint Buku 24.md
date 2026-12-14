<h1>Integral Garis pada Medan Vektor</h1>

<p><strong>Catatan:</strong> Batas: integral garis medan vektor — notasi F · dr, penilaian melalui parameter, kerja dan sirkulasi, ketergantungan lintasan; medan konservatif dan potensial skalar menjadi isi Buku 25, sedangkan teorema Green, Stokes, dan Gauss beserta integral permukaan menjadi isi Buku 26 sampai Buku 28.</p>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memindahkan pembaca dari integral garis fungsi skalar ke integral garis medan vektor. Rangkaiannya meliputi pengantar notasi F · dr, tafsir kerja, penilaian dengan parameter, kasus medan tetap, lintasan tertutup, medan pegas dan gravitasi, medan hambatan, sirkulasi, orientasi, kontinuitas medan, pemilihan lintasan, perbandingan lintasan, kesalahan umum, latihan terpadu, jembatan ke teorema Green dan potensial, tinjauan, analisis dimensi, latihan lintas topik, aplikasi gaya dan aliran, serta studi kasus lintasan majemuk.</p>

<details>
<summary><h2>Bab 1: Pengantar Integral Garis Medan Vektor dan Bedanya dengan Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penilaian integral medan vektor; penilaiannya dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini membedakan integral garis medan vektor dari integral skalar pada Buku 21 beserta notasi F · dr.</p>

  <details>
  <summary><h3>A. Beda integral skalar dan integral medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua integral, lalu menjelaskan peran arah pada masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur ds pada integral skalar</li>
    <li>Unsur F · dr pada integral medan</li>
    <li>Contoh satu medan dan satu fungsi skalar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar mengalikan nilai fungsi dengan panjang potongan busur, sedangkan integral medan mengalikan komponen medan dengan perpindahan berarah. Akibatnya hanya integral medan yang berubah tanda saat arah tempuh dibalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besaran yang diintegralkan, lalu tentukan unsur yang dipakai, kemudian periksa ketergantungan arahnya, misalnya satu medan dan satu fungsi skalar pada kurva yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral medan F = ⟨0, 1⟩ sepanjang ruas dari (0, 0) ke (1, 0) bernilai nol, sedangkan integral skalar f = 1 bernilai 1. Latihan: hitung integral medan yang sama pada arah sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang rumus integral skalar; rumus itu ada pada Buku 21 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral skalar Buku 21 Bab 2 dan medan vektor Buku 22 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 integral garis medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan tanda negatif pada integral skalar saat arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>B. Notasi F · dr dan arti dr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan notasi integral medan, lalu menjelaskan arti setiap lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dr = ⟨dx, dy, dz⟩</li>
    <li>Hasil kali titik dengan medan</li>
    <li>Contoh penulisan integral garis medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol dr menyatakan vektor perpindahan kecil sepanjang kurva. Hasil kali titik F · dr memilih komponen medan yang searah perpindahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan dan kurvanya, lalu nyatakan dr dalam komponen, kemudian susun hasil kali titiknya, misalnya penulisan pada satu kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨P, Q⟩ dan kurva bidang, F · dr ditulis P dx + Q dy. Latihan: tuliskan F · dr untuk medan ruang ⟨P, Q, R⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi diferensial bentuk pada lipatan; bentuk diferensial dipakai hanya sebagai notasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 integral garis medan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dr sebagai panjang skalar, sehingga hasil kali titiknya tidak dapat dijalankan.</p>

  </details>

  <details>
  <summary><h3>C. Integral medan sebagai jumlah lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan definisi melalui jumlah, lalu menyusun jumlah Riemann untuk satu kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan kurva dan perpindahan kecil</li>
    <li>Hasil kali titik pada tiap potongan</li>
    <li>Contoh ruas dari (0, 0) ke (2, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral medan adalah limit jumlah hasil kali titik antara medan dan perpindahan pada setiap potongan kurva. Jumlah itu memperlihatkan bahwa hanya komponen searah perpindahan yang menyumbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong kurvanya, lalu hitung hasil kali titik tiap potongan, kemudian jumlahkan dan ambil limitnya, misalnya ruas sepanjang sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F = ⟨3, 0⟩ sepanjang ruas dari (0, 0) ke (2, 0) memberi jumlah 3·2 = 6. Latihan: hitung jumlah untuk medan ⟨0, 3⟩ pada ruas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan jumlah secara formal; medan pada contoh selalu kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jumlah Riemann Buku 10 Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Line Integrals of Vector Fields*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar medan tanpa memproyeksikannya pada arah perpindahan.</p>

  </details>

  <details>
  <summary><h3>D. Tafsir tanda hasil integral medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda hasil, lalu menghubungkannya dengan arah medan terhadap lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil positif bila medan searah</li>
    <li>Hasil negatif bila berlawanan arah</li>
    <li>Contoh medan tetap pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil positif berarti medan bekerja searah perpindahan, sedangkan hasil negatif berarti berlawanan arah. Hasil nol terjadi ketika medan tegak lurus perpindahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah medan dan lintasannya, lalu hitung hasilnya, kemudian tafsirkan tandanya, misalnya medan tetap pada ruas lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2, 0⟩ pada ruas dari (0, 0) ke (3, 0) memberi 6, sedangkan medan ⟨−2, 0⟩ memberi −6. Latihan: tafsirkan hasil medan ⟨0, 2⟩ pada ruas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir fisis pada konteks tertentu; tafsirannya dibatasi pada arah kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 integral garis medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap hasil integral selalu besaran panjang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan tegak lurus lintasan di seluruh titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan tegak lurus, lalu menjelaskan hasil integralnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik yang lenyap</li>
    <li>Medan yang tidak melakukan kerja</li>
    <li>Contoh medan ⟨0, 3⟩ pada sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang tegak lurus lintasan di seluruh titiknya memberi hasil kali titik nol sehingga integralnya nol. Keadaan itu dikenali dari arah medan terhadap arah lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah lintasannya, lalu periksa arah medannya, kemudian simpulkan hasilnya, misalnya medan ⟨0, 3⟩ pada sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨0, 3⟩ tegak lurus sumbu x sehingga integralnya nol sepanjang ruas mana pun pada sumbu itu. Latihan: periksa medan ⟨0, 3⟩ pada ruas tegak x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang tegak lurus hanya di sebagian lintasan; bentuk itu diuji pada latihan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 integral garis medan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral nol karena medannya nol, padahal medannya dapat bukan nol tetapi tegak lurus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Tafsir Kerja: Gaya sepanjang Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa kerja oleh gaya yang bergantung waktu; gaya selalu bergantung posisi saja.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan kerja sebagai penjumlahan gaya sepanjang lintasan kecil.</p>

  <details>
  <summary><h3>A. Kerja sebagai penjumlahan gaya sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus kerja, lalu menjelaskan mengapa hanya komponen searah yang bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja kecil dW = F · dr</li>
    <li>Hanya komponen searah lintasan</li>
    <li>Contoh gaya miring pada perpindahan datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja pada potongan kecil lintasan sama dengan hasil kali titik gaya dan perpindahan potongan itu. Komponen gaya yang tegak lurus perpindahan tidak melakukan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong lintasannya, lalu proyeksikan gaya pada perpindahan, kemudian jumlahkan hasilnya, misalnya gaya miring pada perpindahan datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya ⟨3, 4⟩ newton pada perpindahan ⟨2, 0⟩ meter melakukan kerja 6 joule. Latihan: hitung kerja gaya ⟨0, 5⟩ pada perpindahan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja gaya yang berubah terhadap waktu; gaya yang dipakai hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan besar gaya dengan panjang lintasan meskipun arahnya berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Satuan kerja dan konsistensinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan kerja, lalu menolak hasil yang satuannya tidak konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan joule dari newton meter</li>
    <li>Konsistensi satuan komponen gaya</li>
    <li>Contoh gaya 3 N pada 2 m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja bersatuan newton meter atau joule bila gaya dalam newton dan perpindahan dalam meter. Satuan hasil yang tidak sesuai menandakan kekeliruan pada komponen atau batas integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan gaya, lalu satuan perpindahan, kemudian cocokkan satuan hasilnya, misalnya gaya 3 N pada 2 m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya tetap 3 N sepanjang 2 m melakukan kerja 6 J. Latihan: tentukan satuan hasil bila gaya dalam dyne dan perpindahan dalam sentimeter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi antarsistem satuan; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan satuan medan Buku 22 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 kerja sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan kerja sebagai newton, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Kerja gaya berubah sepanjang garis lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gaya berubah, lalu memeriksanya dengan grafik gaya terhadap posisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral satu peubah pada garis lurus</li>
    <li>Luas di bawah grafik gaya</li>
    <li>Contoh gaya F = ⟨x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan lurus, kerja gaya berubah menjadi integral satu peubah dan setara dengan luas di bawah grafik gaya terhadap posisi. Pemeriksaan dengan luas itu menangkap kekeliruan batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan gaya sebagai fungsi posisi, lalu integralkan sepanjang lintasannya, kemudian periksa dengan luas grafiknya, misalnya F = ⟨x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya ⟨x, 0⟩ sepanjang sumbu x dari 0 ke 2 melakukan kerja 2 joule. Latihan: hitung kerja gaya ⟨x², 0⟩ dari 0 ke 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya yang berubah arah sepanjang lintasan; contoh memakai lintasan lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral tentu Buku 10 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Work Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan gaya di titik ujung dengan panjang lintasan, sehingga kerja gaya berubah salah.</p>

  </details>

  <details>
  <summary><h3>D. Kerja pada lintasan melengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja pada lintasan melengkung, lalu memakai parameterisasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi lintasan</li>
    <li>Hasil kali titik dengan turunan parameter</li>
    <li>Contoh lintasan lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan melengkung, kerja dihitung dengan mengganti dr oleh turunan parameternya. Sudut antara gaya dan arah lintasan berubah di setiap titik sehingga hasilnya berbeda dari kasus lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi lintasannya, lalu hitung turunannya, kemudian integralkan hasil kali titiknya, misalnya setengah lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya ⟨−y, x⟩ sepanjang setengah lingkaran satuan dari (1, 0) ke (−1, 0) melakukan kerja π. Latihan: hitung kerja gaya ⟨0, x⟩ pada lintasan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; lintasan pada contoh selalu sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang lintasan lurus sebagai pengganti panjang busur lengkung.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kerja negatif dan gaya penghambat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kerja negatif, lalu menjelaskan peran gaya penghambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya berlawanan arah perpindahan</li>
    <li>Kerja negatif sebagai pengurangan energi</li>
    <li>Contoh gaya gesek tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja negatif muncul ketika gaya berlawanan arah dengan perpindahan, misalnya gaya gesek. Kerja semacam itu mengurangi energi benda, bukan menambah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah gaya terhadap perpindahan, lalu hitung hasilnya, kemudian tafsirkan tandanya, misalnya gaya gesek tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya gesek ⟨−2, 0⟩ newton sepanjang 5 meter melakukan kerja −10 joule. Latihan: hitung kerja gaya gesek ⟨−3, 0⟩ sepanjang 4 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi kinetik secara rinci; tafsiran energi hanya disebut sebagai akibat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir kerja. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 kerja sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap kerja selalu menambah energi.</p>

  </details>

  <details>
  <summary><h3>F. Kerja pada dua gaya yang bekerja bersamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan kerja beberapa gaya, lalu menjelaskan mengapa hasilnya dapat dihitung terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan gaya sebelum atau sesudah integrasi</li>
    <li>Contoh gaya dorong dan gaya gesek</li>
    <li>Pemeriksaan tanda hasil gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa gaya yang bekerja bersamaan menghasilkan kerja total yang sama dengan jumlah kerja masing-masing gaya. Penjumlahan itu boleh dilakukan sebelum maupun sesudah integrasi karena integral bersifat linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja tiap gaya, lalu jumlahkan hasilnya, kemudian periksa tandanya terhadap arah gerak, misalnya gaya dorong dan gaya gesek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya dorong 5 newton dan gesek 2 newton sepanjang 4 meter memberi kerja 20 − 8 = 12 joule. Latihan: hitung bila geseknya 3 newton.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya yang arahnya berubah terhadap waktu; gaya pada contoh tetap arahnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kerja gaya hambat Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Work Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kedua gaya tanpa memperhatikan tandanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Notasi F · dr dan Evaluasi dengan Parameter</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemilihan parameterisasi yang rumit; parameter selalu dipilih dari bentuk baku kurva.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral garis medan dengan mensubstitusikan parameter kurva beserta orientasinya.</p>

  <details>
  <summary><h3>A. Langkah penilaian melalui parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah penilaian, lalu menyebutkan urutan kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi, substitusi, hasil kali titik, integral</li>
    <li>Batas parameter yang naik</li>
    <li>Contoh medan pada ruas lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penilaian integral medan berjalan dalam empat langkah tetap: parameterisasi kurva, substitusi medan, hasil kali titik dengan turunan parameter, lalu integrasi. Urutan itu mencegah peubah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu substitusikan medan, kemudian hitung hasil kali titiknya, dan terakhir integralkan, misalnya medan pada ruas lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ pada ruas r(t) = (t, t) dengan 0 ≤ t ≤ 1 memberi ∫2t dt = 1. Latihan: hitung medan itu pada ruas r(t) = (t, 2t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang menurun; batas parameter selalu naik sehingga arah diatur oleh pemilihan kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan hasil kali titik tanpa menghitung turunan parameter, sehingga unsurnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan P dx + Q dy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bentuk diferensial, lalu menyetarakannya dengan notasi vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk P dx + Q dy</li>
    <li>Kesetaraan dengan F · dr</li>
    <li>Contoh lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk P dx + Q dy setara dengan F · dr untuk medan bidang F = ⟨P, Q⟩. Penilaiannya memakai dx dan dy dari parameterisasi kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan x dan y, lalu hitung dx dan dy, kemudian integralkan pada batas parameternya, misalnya lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk x dy − y dx pada lingkaran satuan dengan 0 ≤ t ≤ 2π bernilai 2π. Latihan: nilai bentuk y dx pada lingkaran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk diferensial orde lebih tinggi; bentuk yang dipakai selalu orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial Buku 10 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penilaian integral medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti dx dan dy dengan dt tanpa memperhatikan turunan parameternya.</p>

  </details>

  <details>
  <summary><h3>C. Penilaian pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral medan ruang, lalu memeriksa ketiga komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen hasil kali titik</li>
    <li>Parameterisasi heliks</li>
    <li>Contoh medan ⟨z, x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva ruang, hasil kali titik memuat tiga suku yang masing-masing berasal dari satu komponen. Pemeriksaan pada tiap suku mencegah komponen yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu hitung turunan ketiga komponennya, kemudian jumlahkan hasil kali titik tiap suku, misalnya heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨z, x, y⟩ pada heliks (cos t, sin t, t) dengan 0 ≤ t ≤ 2π memberi ∫(t(−sin t) + cos t + sin t) dt = 3π. Latihan: hitung medan ⟨0, 0, z⟩ pada heliks yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada contoh selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Evaluating Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya dua komponen sehingga sumbangan komponen ketiga hilang.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi pada penilaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi, lalu memakai batas yang sesuai arah tempuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tempuh dari batas parameter</li>
    <li>Pembalikan tanda pada arah sebaliknya</li>
    <li>Contoh ruas dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi kurva ditentukan oleh arah pertambahan parameter. Menempuh kurva dalam arah sebaliknya membalik tanda hasil integral medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah tempuhnya, lalu susun batas parameternya, kemudian periksa tanda hasilnya, misalnya ruas yang ditempuh dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨1, 0⟩ pada ruas dari (0, 0) ke (1, 0) memberi 1, sedangkan arah sebaliknya memberi −1. Latihan: hitung medan ⟨0, 1⟩ pada ruas tegak dua arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada kurva tertutup; bentuk itu ada pada Bab 5 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi kurva Buku 21 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik batas parameter tanpa membalik tanda hasilnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: parameterisasi yang tidak satu-satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali parameterisasi tidak satu-satu, lalu menjelaskan hasil yang berlipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva yang tertempuh dua kali</li>
    <li>Hasil integral yang berlipat</li>
    <li>Contoh ruas bolak-balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi yang menempuh kurva dua kali membuat integral terhitung dua kali. Keadaan itu dikenali dari batas parameter yang melebihi satu lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas parameternya, lalu tentukan banyaknya lintasan, kemudian sesuaikan batasnya, misalnya ruas bolak-balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruas dari (0, 0) ke (1, 0) lalu kembali dengan medan ⟨1, 0⟩ memberi 0, bukan 2. Latihan: hitung medan ⟨1, 0⟩ pada ruas yang ditempuh tiga kali bolak-balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menempuh dirinya sendiri tak berhingga kali; bentuk itu tidak muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian penilaian. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penilaian integral medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil dua arah seolah keduanya positif, sehingga hasilnya berlipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kerja oleh Medan Kekuatan Konstan pada Lintasan Lurus</h2></summary>

<p><strong>Batas bab:</strong> Tanpa lintasan lengkung pada medan tetap; bentuk itu dibahas sebagai pembanding pada Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan kasus paling sederhana yang menjadi pemeriksaan akal sehat hasil hitung.</p>

  <details>
  <summary><h3>A. Rumus kerja medan tetap W = F · (B − A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus kerja medan tetap, lalu menjelaskannya melalui parameterisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil hanya bergantung titik ujung</li>
    <li>Rumus W = F · (B − A)</li>
    <li>Contoh F = ⟨2, 3⟩ dari (0, 0) ke (1, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, kerja sepanjang lintasan lurus hanya bergantung pada vektor perpindahan ujung ke ujung. Rumusnya W = F · (B − A) sehingga parameterisasi lurus tidak perlu disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung vektor perpindahannya, lalu hitung hasil kali titiknya dengan medan, kemudian periksa satuannya, misalnya F = ⟨2, 3⟩ dari (0, 0) ke (1, 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2, 3⟩ dari (0, 0) ke (1, 4) memberi kerja 2 + 12 = 14. Latihan: hitung kerja F = ⟨−1, 4⟩ dari (1, 1) ke (3, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan tetap yang bekerja pada lintasan lengkung bertingkat; bentuk itu hanya disebut sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan hasil kali titik Buku 22 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan besar medan dengan panjang lintasan, sehingga sudutnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Kerja nol pada perpindahan tegak lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan perpindahan yang memberi kerja nol, lalu menjelaskannya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik nol</li>
    <li>Perpindahan tegak lurus medan</li>
    <li>Contoh F = ⟨3, 0⟩ dan perpindahan tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja medan tetap bernilai nol bila perpindahannya tegak lurus medan. Keadaan itu dapat dipakai sebagai pemeriksaan cepat pada soal serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah medan, lalu tentukan arah perpindahan, kemudian periksa ketegaklurusannya, misalnya F = ⟨3, 0⟩ dengan perpindahan tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3, 0⟩ dengan perpindahan ⟨0, 5⟩ memberi kerja 0. Latihan: cari satu perpindahan yang memberi kerja nol untuk medan ⟨1, 2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja nol karena perpindahan nol; kasus itu hanya disebut sebagai kasus sepele.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan uji tegak lurus Buku 22 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kerja nol karena medannya nol, padahal medannya dapat bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Kerja medan tetap pada lintasan bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja lintasan bersegmen, lalu memeriksanya dengan perpindahan total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan kerja tiap segmen</li>
    <li>Hasil sama dengan perpindahan ujung ke ujung</li>
    <li>Contoh lintasan huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, kerja lintasan bersegmen sama dengan kerja perpindahan ujung ke ujungnya. Sifat itu menjadi pemeriksaan yang kuat untuk hasil hitung per segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja tiap segmen, lalu jumlahkan, kemudian bandingkan dengan perpindahan ujung ke ujung, misalnya lintasan huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2, 1⟩ dari (0, 0) ke (1, 0) lalu ke (1, 3) memberi kerja 2 + 3 = 5, sama dengan 2 + 3 dari perpindahan ⟨1, 3⟩. Latihan: hitung kerja F = ⟨1, 1⟩ pada lintasan (0, 0) ke (2, 0) lalu ke (2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berbalik arah di tengah; bentuk itu dipecah pada titik baliknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan lintasan Buku 21 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Constant Field Work*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang kedua segmen sebagai pengganti kerja tiap segmen.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil dengan panjang dan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu memakai batas W ≤ ‖F‖·‖d‖.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas hasil kerja</li>
    <li>Sudut yang memperkecil hasil</li>
    <li>Contoh F = ⟨3, 4⟩ dan perpindahan 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja tidak pernah melebihi hasil kali panjang medan dengan panjang perpindahan. Batas itu dipakai menolak hasil yang terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjang medan dan perpindahan, lalu kalikan, kemudian bandingkan dengan hasil, misalnya F = ⟨3, 4⟩ dengan perpindahan berpanjang 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3, 4⟩ berpanjang 5 dengan perpindahan berpanjang 2 memberi kerja paling besar 10. Latihan: periksa hasil kerja 12 untuk data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas bawah hasil kerja; batas bawah hanya bernilai negatif dari batas atas itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Buku 22 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil kerja yang melebihi hasil kali kedua panjangnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan hampir tetap pada lintasan panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai batas keberlakuan rumus, lalu memutuskan kapan rumus tetap dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang berubah sedikit</li>
    <li>Galat yang tumbuh dengan panjang lintasan</li>
    <li>Contoh medan ⟨1 + 0,01x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus medan tetap hanya berlaku bila perubahannya dapat diabaikan sepanjang lintasan. Pada lintasan sangat panjang, perubahan kecil medan dapat menumpuk menjadi galat besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa besar perubahan medan, lalu bandingkan dengan panjang lintasannya, kemudian putuskan pemakaian rumus, misalnya medan ⟨1 + 0,01x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1 + 0,01x, 0⟩ sepanjang 100 satuan berubah 1 satuan sehingga galatnya mencapai 100 kali lipat perubahan. Latihan: periksa pemakaian rumus pada panjang 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat secara formal; keputusan diambil dari perbandingan perubahan dan panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan tetap. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan konstan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus medan tetap pada medan yang berubah nyata, sehingga hasilnya menyimpang jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kerja pada Lintasan Tertutup dan Pengamatan Ketergantungan Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian syarat bebas lintasan; buktinya dan potensial skalar ada pada Buku 25.</p>

<p><strong>Catatan:</strong> Bab ini mengamati hasil integral pada lintasan tertutup dan mulai menimbang ketergantungan lintasan.</p>

  <details>
  <summary><h3>A. Notasi integral pada lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan integral tertutup, lalu menjelaskan arah putar positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol ∮ dan arah putar</li>
    <li>Titik awal dan akhir yang sama</li>
    <li>Contoh lingkaran berlawanan jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral pada lintasan tertutup ditulis dengan simbol ∮ dan titik awal yang sama dengan titik akhir. Arah putar positif ditetapkan berlawanan jarum jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah putarnya, lalu parameterisasi satu putaran penuh, kemudian hitung integralnya, misalnya lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∮ F · dr untuk F = ⟨−y, x⟩ pada lingkaran satuan berlawanan jarum jam bernilai 2π. Latihan: hitung pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah putar pada kurva ruang; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 ketergantungan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ∮ tetapi batas parameternya tidak menutup satu putaran penuh.</p>

  </details>

  <details>
  <summary><h3>B. Integral tertutup medan tetap selalu nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu memakainya sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpindahan total nol</li>
    <li>Hasil ∮ F · dr = 0 untuk medan tetap</li>
    <li>Contoh medan tetap pada segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap, perpindahan total satu putaran tertutup adalah nol sehingga integralnya juga nol. Hasil itu dipakai sebagai pemeriksaan pada medan yang hampir tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perpindahan totalnya, lalu kalikan dengan medan, kemudian periksa hasil nolnya, misalnya medan tetap pada segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨3, −2⟩ pada segitiga tertutup mana pun memberi ∮ F · dr = 0. Latihan: periksa hasil pada persegi tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan tetap pada lintasan yang tidak tertutup; bentuk itu ada pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan rumus medan tetap Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja per segmen lalu lupa menjumlahkan segmen penutupnya.</p>

  </details>

  <details>
  <summary><h3>C. Dua lintasan dengan ujung sama yang hasilnya berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua lintasan, lalu menyimpulkan ketergantungan lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berbeda pada ujung yang sama</li>
    <li>Tafsir ketergantungan lintasan</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memberi hasil berbeda pada dua lintasan dengan ujung sama. Perbedaan itu menjadi bukti bahwa hasilnya bergantung lintasan, bukan hanya titik ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil pada lintasan pertama, lalu pada lintasan kedua, kemudian bandingkan keduanya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ dari (0, 0) ke (1, 1) lewat sumbu x lalu ruas tegak memberi 1, sedangkan lewat ruas miring memberi 0. Latihan: bandingkan kedua lintasan itu untuk F = ⟨y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab aljabar perbedaan itu; penyebabnya dijelaskan pada Buku 25 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penilaian Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Closed Paths and Path Independence*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasilnya sama karena kedua lintasan berujung sama.</p>

  </details>

  <details>
  <summary><h3>D. Lintasan tertutup dari dua lintasan berujung sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lintasan tertutup, lalu menjelaskan hubungan hasil keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan lintasan dan pembalikannya</li>
    <li>Selisih hasil sebagai integral tertutup</li>
    <li>Contoh dua lintasan berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua lintasan berujung sama dapat digabung menjadi lintasan tertutup dengan membalik salah satunya. Integral tertutup itu sama dengan selisih hasil kedua lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun lintasan tertutupnya, lalu hitung integralnya, kemudian hubungkan dengan selisih hasil kedua lintasan, misalnya dua lintasan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih hasil 1 − 0 pada Subbab C sama dengan integral tertutup sepanjang gabungan kedua lintasan. Latihan: susun lintasan tertutup dari ruas lurus dan busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berpotongan di tengah; contoh memakai lintasan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 ketergantungan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil kedua lintasan tanpa membalik salah satunya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang hasilnya tampak bebas lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dugaan bebas lintasan, lalu memutuskan berdasarkan dua lintasan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lintasan uji sebagai pembanding</li>
    <li>Dugaan yang perlu diuji lagi</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan hasil pada dua lintasan belum membuktikan bebas lintasan. Dugaan itu masih perlu diuji pada lintasan lain atau melalui syarat turunan silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung pada dua lintasan, lalu uji lintasan ketiga, kemudian putuskan dugaan bebas lintasannya, misalnya F = ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ memberi hasil sama pada semua lintasan uji karena bebas lintasan. Latihan: uji F = ⟨2x, y⟩ pada tiga lintasan berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan secara lengkap; syaratnya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengamatan ketergantungan lintasan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bebas lintasan dari dua lintasan uji saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kerja pada Medan Pegas dan Gravitasi secara Langsung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemakaian fungsi potensial; kerja dihitung langsung dari integral garis.</p>

<p><strong>Catatan:</strong> Bab ini menghitung kerja dua medan terkenal lewat integral garis sebelum teori konservatif dibahas.</p>

  <details>
  <summary><h3>A. Kerja pegas satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja pegas, lalu menjelaskan tanda hasilnya saat pegas diregangkan dan dilepas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan pegas ⟨−kx, 0⟩</li>
    <li>Kerja saat meregang dan kembali</li>
    <li>Contoh k = 2 dari 0 ke 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan pegas satu arah berbentuk ⟨−k x, 0⟩ dengan k tetapan pegas. Kerjanya negatif saat pegas diregangkan dan positif saat pegas kembali ke posisi setimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan pegasnya, lalu integralkan sepanjang perpindahannya, kemudian tafsirkan tandanya, misalnya k = 2 dari 0 ke 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas k = 2 dari 0 ke 3 memerlukan kerja luar 9 joule sehingga kerja pegas −9 joule. Latihan: hitung kerja pegas k = 4 dari 0 ke 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas osilasi pegas terhadap waktu; gaya yang dipakai hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan integral tentu Buku 10 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan pegas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kerja pegas positif saat pegas diregangkan, padahal gayanya berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>B. Kerja pegas pada perpindahan bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja bolak-balik, lalu menjelaskan hasil nol pada satu putaran penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perjalanan pergi dan kembali</li>
    <li>Hasil nol pada putaran penuh</li>
    <li>Contoh k = 2 dari 0 ke 3 lalu kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja pegas pada perjalanan pergi lalu kembali ke titik semula berjumlah nol. Sifat itu berlaku karena medan pegas hanya bergantung posisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja perjalanan perginya, lalu kerja kembalinya, kemudian jumlahkan keduanya, misalnya k = 2 dari 0 ke 3 lalu kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pegas k = 2 dari 0 ke 3 lalu kembali ke 0 memberi −9 + 9 = 0. Latihan: hitung kerja pegas k = 5 dari 0 ke 1 lalu kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan pada pegas; contoh mengabaikan hambatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan lintasan tertutup Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan gaya fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kerja kedua arah tanpa memperhatikan tandanya.</p>

  </details>

  <details>
  <summary><h3>C. Kerja gravitasi sepanjang lintasan tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi, lalu menjelaskan ketergantungannya pada selisih ketinggian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan ⟨0, −mg⟩</li>
    <li>Hasil bergantung selisih ketinggian</li>
    <li>Contoh m = 2, g = 10 dari 0 ke 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja gravitasi dekat permukaan bergantung pada selisih ketinggian, bukan pada lintasan yang ditempuh. Medannya berbentuk ⟨0, −m g⟩ dengan arah ke bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan gravitasinya, lalu hitung kerja sepanjang lintasan tegaknya, kemudian periksa ketergantungan ketinggiannya, misalnya m = 2 dan g = 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda bermassa 2 kg dengan g = 10 dari ketinggian 0 ke 3 mengalami kerja gravitasi −60 joule. Latihan: hitung kerja gravitasi saat benda turun dari 5 ke 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan g terhadap ketinggian; g dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan tetap Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Spring and Gravity Work*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja gravitasi positif saat benda naik, padahal gayanya ke bawah.</p>

  </details>

  <details>
  <summary><h3>D. Kerja gravitasi pada lintasan miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi pada lintasan miring, lalu membandingkannya dengan lintasan tegak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sama dengan lintasan tegak</li>
    <li>Peran komponen mendatar yang tidak bekerja</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan miring, hanya komponen tegak perpindahan yang menghasilkan kerja gravitasi. Hasilnya sama dengan lintasan tegak dengan selisih ketinggian yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selisih ketinggiannya, lalu hitung kerjanya, kemudian bandingkan dengan lintasan tegak, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda 2 kg yang naik 3 m lewat bidang miring mengalami kerja gravitasi −60 joule, sama dengan lintasan tegak. Latihan: hitung untuk kenaikan 4 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan bidang miring; contoh hanya menghitung kerja gravitasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab B Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan pegas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang bidang miring sebagai pengganti selisih ketinggian.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan gravitasi dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gravitasi dua titik, lalu menjelaskan hasilnya pada lintasan melingkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gravitasi berpangkat dua</li>
    <li>Kerja pada lintasan melingkar</li>
    <li>Contoh orbit lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gravitasi dua titik berkekuatan sebanding kebalikan kuadrat jarak. Pada lintasan melingkar mengelilingi pusatnya, kerja medan itu nol karena gayanya selalu menuju pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medan gravitasinya, lalu periksa arah gaya terhadap lintasan, kemudian hitung kerjanya, misalnya orbit lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satelit pada orbit lingkaran mengalami kerja gravitasi nol karena gaya tegak lurus perpindahan. Latihan: jelaskan hasil kerja pada orbit elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas energi orbit; perhitungannya dibatasi pada kerja medan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab D serta menutup rangkaian medan terkenal. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan gaya fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kerja nol karena gaya gravitasinya nol pada orbit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kerja pada Medan Hambatan dan Medan Nonkonservatif</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan silang sebagai syarat; ujinya dibahas pada Buku 25 Bab 2.</p>

<p><strong>Catatan:</strong> Bab ini menghitung kerja medan yang hasilnya berbeda tiap lintasan sebagai pembanding.</p>

  <details>
  <summary><h3>A. Medan hambatan sebanding kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja hambatan, lalu menjelaskan mengapa hasilnya selalu negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan hambatan berlawanan arah gerak</li>
    <li>Kerja selalu negatif</li>
    <li>Contoh F = −v pada ruas lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan hambatan selalu berlawanan arah gerak sehingga hasil kali titiknya dengan perpindahan selalu negatif. Kerjanya karena itu mengurangi energi benda di setiap lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah geraknya, lalu tuliskan medan hambatannya, kemudian hitung kerjanya, misalnya F = −v pada ruas lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda bergerak 4 satuan dengan hambatan tetap −2 satuan gaya mengalami kerja −8. Latihan: hitung kerja hambatan tetap −3 sepanjang 5 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hambatan yang bergantung laju secara kuadratik; contoh memakai hambatan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan tafsir tanda Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan nonkonservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kerja hambatan positif karena menjumlahkan besarnya saja.</p>

  </details>

  <details>
  <summary><h3>B. Kerja berbeda pada lintasan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kerja pada dua lintasan, lalu menyimpulkan sifat medannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lintasan berujung sama</li>
    <li>Hasil yang berbeda</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan nonkonservatif memberi kerja berbeda pada dua lintasan dengan ujung sama. Perbedaan itu dipakai sebagai pemeriksaan sifat medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua lintasan, lalu hitung kerja masing-masing, kemudian bandingkan hasilnya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ memberi kerja 1 dan 0 pada dua lintasan dari (0, 0) ke (1, 1). Latihan: ulangi untuk F = ⟨x, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ukuran perbedaan kerja; contoh hanya membandingkan tandanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembandingan lintasan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan bukan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan konservatif dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>C. Kerja pada putaran tertutup medan nonkonservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja putaran tertutup, lalu menjelaskan hasil bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bukan nol pada putaran tertutup</li>
    <li>Tafsir energi yang tidak kembali</li>
    <li>Contoh F = ⟨−y, x⟩ pada lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan nonkonservatif, kerja satu putaran tertutup umumnya bukan nol. Hasil itu menunjukkan energi tidak kembali ke nilai semula setelah satu putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi putarannya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya F = ⟨−y, x⟩ pada lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ pada lingkaran satuan memberi kerja 2π. Latihan: hitung pada lingkaran berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja putaran pada medan dengan singularitas di dalamnya; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan lintasan tertutup Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Nonconservative Fields*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua integral tertutup bernilai nol tanpa memeriksa medannya.</p>

  </details>

  <details>
  <summary><h3>D. Medan gesek kinetik pada lintasan bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja gesek bolak-balik, lalu menjelaskan hasil yang berlipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hambatan yang selalu berlawanan gerak</li>
    <li>Kerja berlipat pada perjalanan bolak-balik</li>
    <li>Contoh gesek tetap 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gesek selalu berlawanan arah gerak sehingga kerja pada perjalanan pergi dan kembali berjumlah negatif dua kali, bukan nol. Sifat itu membedakannya dari medan pegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerja perginya, lalu kerja kembalinya, kemudian jumlahkan hasilnya, misalnya gesek tetap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gesek tetap 2 sepanjang 3 satuan pergi dan kembali memberi −6 − 6 = −12. Latihan: hitung untuk panjang 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbedaan gesek statik dan kinetik; contoh memakai gesek kinetik tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan perbandingan pegas Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 medan nonkonservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan kerja gesek bolak-balik nol karena lintasannya tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang hampir konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penyimpangan kecil, lalu memutuskan pemakaian pendekatan konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan yang kecil</li>
    <li>Keputusan berdasarkan toleransi</li>
    <li>Contoh medan dengan suku kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan nonkonservatif memiliki penyimpangan yang sangat kecil sehingga dapat diperlakukan sebagai konservatif dalam batas toleransi tertentu. Keputusannya bergantung pada besar penyimpangan yang masih diterima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ukur kerja putaran tertutupnya, lalu bandingkan dengan skala kerja yang diharapkan, kemudian putuskan pendekatannya, misalnya medan dengan suku kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ yang diperkecil 0,01 kali memberi kerja putaran 0,02π sehingga dapat diabaikan pada skala 1. Latihan: putuskan untuk perbesaran 0,1 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat baku; keputusan diambil dari perbandingan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan nonkonservatif. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 medan bukan konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan konservatif hanya karena kerja putarannya kecil, tanpa menyebut toleransinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendahuluan Sirkulasi dan Medan Kekuatan Putar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa hubungan sirkulasi dengan curl melalui teorema; hubungan itu ada pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan integral garis tertutup sebagai sirkulasi pada medan berputar.</p>

  <details>
  <summary><h3>A. Sirkulasi sebagai ukuran putaran menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi, lalu menjelaskan bedanya dari putaran lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi sebagai integral tertutup</li>
    <li>Ukuran menyeluruh, bukan lokal</li>
    <li>Contoh aliran berputar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi adalah integral garis medan sepanjang kurva tertutup. Nilainya mengukur putaran menyeluruh sepanjang kurva, bukan putaran pada satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kurva tertutupnya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya aliran berputar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada lingkaran berjari-jari 1 memberi sirkulasi 2π, sedangkan pada jari-jari 2 memberi 8π. Latihan: hitung pada jari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sirkulasi pada kurva ruang; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral tertutup Bab 5 dan tafsir putaran Buku 23 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi bergantung panjang kurva saja, padahal juga bergantung medannya.</p>

  </details>

  <details>
  <summary><h3>B. Sirkulasi pada medan seragam dan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan sirkulasi nol, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan seragam pada kurva tertutup</li>
    <li>Medan radial pada lingkaran berpusat</li>
    <li>Contoh dua medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan seragam memberi sirkulasi nol pada kurva tertutup mana pun, dan medan radial memberi sirkulasi nol pada lingkaran berpusat. Keduanya tidak memiliki komponen searah keliling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah medannya, lalu bandingkan dengan arah keliling, kemudian simpulkan hasilnya, misalnya dua medan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨3, 1⟩ dan medan ⟨x, y⟩ keduanya memberi sirkulasi nol pada lingkaran berpusat di titik asal. Latihan: periksa sirkulasi medan ⟨2x, 2y⟩ pada lingkaran berjari-jari 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tertutup yang tidak berpusat pada asal; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola medan Buku 22 Bab 13. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 sirkulasi aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sirkulasi nol karena medannya nol, padahal hanya arahnya yang tegak lurus.</p>

  </details>

  <details>
  <summary><h3>C. Sirkulasi dan pemilihan arah putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda sirkulasi, lalu menghubungkannya dengan arah putar medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif pada arah berlawanan jarum jam</li>
    <li>Tanda negatif pada arah sebaliknya</li>
    <li>Contoh dua arah putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi bertanda positif bila medan mendukung arah putar berlawanan jarum jam, dan negatif bila mendukung arah sebaliknya. Tanda itu menyatakan arah putaran medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah putarnya, lalu hitung integralnya, kemudian periksa tandanya, misalnya dua arah putar berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, −x⟩ pada lingkaran berlawanan jarum jam memberi −2π. Latihan: tentukan tanda sirkulasi medan ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penetapan arah pada kurva yang tidak sederhana; contoh memakai lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Circulation*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap sirkulasi besaran panjang.</p>

  </details>

  <details>
  <summary><h3>D. Sirkulasi pada medan putar tak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi medan tak seragam, lalu membandingkan hasil dua jari-jari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan putar yang bergantung jarak</li>
    <li>Perbandingan dua jari-jari</li>
    <li>Contoh F = ⟨−y, x⟩/r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan putar tak seragam, sirkulasi bergantung pada jari-jari kurvanya. Perbandingan dua jari-jari memperlihatkan pola ketergantungan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi lingkarannya, lalu hitung integralnya, kemudian bandingkan dua jari-jari, misalnya F = ⟨−y, x⟩/r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩/r memberi sirkulasi 2πR pada lingkaran berjari-jari R sehingga nilainya naik sebanding jari-jari. Latihan: hitung sirkulasi medan ⟨−y, x⟩/r² pada jari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan singularitas di dalam kurva; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola sirkular Buku 22 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 sirkulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi selalu sebanding jari-jari, padahal sebagian medan memberi nilai tetap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sirkulasi nol dengan medan berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sirkulasi nol, lalu memakai dua putaran berlawanan sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran berlawanan yang saling meniadakan</li>
    <li>Kurva tertutup berlekuk</li>
    <li>Contoh kurva berbentuk angka delapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kurva tertutup berlekuk menghasilkan sirkulasi nol meskipun medan berputar, karena bagian yang satu meniadakan bagian lainnya. Keadaan itu dikenali dari arah putaran pada kedua lengkungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah putaran pada tiap lengkungan, lalu hitung sumbangannya, kemudian jumlahkan hasilnya, misalnya kurva berbentuk angka delapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva angka delapan pada medan ⟨−y, x⟩ memberi sirkulasi nol karena kedua lengkungannya berlawanan arah. Latihan: periksa kurva dua lingkaran terpisah yang dihubungkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva dengan bilangan lilit yang lebih besar dari satu; bentuk itu tidak muncul.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian sirkulasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 sirkulasi aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan tidak berputar karena sirkulasinya nol pada satu kurva berlekuk.</p>

  </details>

  <details>
  <summary><h3>F. Sirkulasi pada lintasan bersegmen tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi segi banyak, lalu memeriksanya dengan arah putar bakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segi banyak sebagai lintasan tertutup</li>
    <li>Arah putar berlawanan jarum jam</li>
    <li>Contoh persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi pada segi banyak dihitung per sisi lalu dijumlahkan dengan tanda sesuai arah putarnya. Arah berlawanan jarum jam dipakai sebagai arah baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah putarnya, lalu hitung tiap sisi, kemudian jumlahkan hasilnya, misalnya persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada persegi satuan berlawanan jarum jam memberi sirkulasi 2. Latihan: hitung pada persegi berukuran dua satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segi banyak yang tidak beraturan; contoh memakai persegi dan segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Circulation*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang sisi sebagai pengganti sirkulasinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ketergantungan pada Orientasi dan Pembalikan Arah Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa aturan orientasi pada permukaan; aturan itu dibahas pada Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan pengaruh arah tempuh pada hasil integral garis medan vektor.</p>

  <details>
  <summary><h3>A. Aturan ∫_{−C} F · dr = −∫_C F · dr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan pembalikan, lalu menjelaskan asalnya dari hasil kali titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan tanda turunan parameter</li>
    <li>Aturan ∫_{−C} = −∫_C</li>
    <li>Contoh ruas lurus dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menempuh kurva dalam arah sebaliknya membalik tanda turunan parameternya sehingga hasil integral medan berubah tanda. Aturan itu ditulis ∫_{−C} F · dr = −∫_C F · dr.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah semula, lalu balik arah tempuhnya, kemudian periksa perubahan tandanya, misalnya ruas lurus dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ dari (0, 0) ke (1, 0) memberi ½, sedangkan arah sebaliknya memberi −½. Latihan: periksa aturan itu pada ruas dari (1, 0) ke (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada kurva ruang tertutup; contoh dibatasi kurva bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 orientasi kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik batas parameter tanpa membalik tanda hasil integralnya.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan dengan integral skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua integral, lalu menjelaskan mengapa hanya integral medan berubah tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral skalar tidak bergantung arah</li>
    <li>Integral medan bergantung arah</li>
    <li>Contoh fungsi f = 1 pada satu ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar menjumlahkan panjang busur tanpa arah sehingga tidak berubah tanda. Integral medan memuat hasil kali titik dengan perpindahan berarah sehingga berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral skalar kedua arah, lalu integral medannya, kemudian bandingkan tandanya, misalnya f = 1 pada satu ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = 1 pada ruas berpanjang 1 memberi 1 pada kedua arah, sedangkan medan ⟨1, 0⟩ memberi 1 dan −1. Latihan: ulangi untuk medan ⟨0, 2⟩ pada ruas tegak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang definisi integral skalar; definisinya ada pada Buku 21 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral skalar Buku 21 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 arah penelusuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda negatif pada integral skalar saat arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh orientasi pada lintasan bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintasan bersegmen, lalu menjumlahkan kerja dengan tanda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda tiap segmen sesuai arahnya</li>
    <li>Penjumlahan aljabar segmen</li>
    <li>Contoh lintasan pergi dan kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan bersegmen, setiap segmen membawa tandanya sendiri sesuai arah tempuhnya. Penjumlahan dilakukan secara aljabar, bukan dengan menjumlahkan besarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah tiap segmen, lalu hitung kerja masing-masing, kemudian jumlahkan secara aljabar, misalnya lintasan pergi dan kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨1, 0⟩ pada lintasan dari (0, 0) ke (2, 0) lalu kembali ke (0, 0) memberi 2 − 2 = 0. Latihan: hitung bila kembalinya hanya sampai (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; contoh memakai lintasan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Orientation of a Curve*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar kerja tiap segmen sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi baku lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi baku, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan jarum jam sebagai baku</li>
    <li>Penyesuaian bila arahnya berlawanan</li>
    <li>Contoh lingkaran dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi baku lintasan tertutup bidang adalah berlawanan jarum jam. Bila soal memakai arah sebaliknya, hasil integral dikalikan negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan orientasi bakunya, lalu periksa arah soal, kemudian sesuaikan tandanya, misalnya lingkaran dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi baku medan ⟨−y, x⟩ pada lingkaran satuan adalah 2π, sedangkan arah sebaliknya −2π. Latihan: tentukan sirkulasi baku medan ⟨y, −x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi baku pada kurva ruang; aturan untuk permukaan ada pada Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 orientasi kurva.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil arah sebaliknya sebagai nilai baku, sehingga tandanya tertukar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan yang arahnya berubah di tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah lintasan, lalu menjumlahkan hasil dengan tanda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik balik sebagai pemecah</li>
    <li>Tanda berbeda pada tiap bagian</li>
    <li>Contoh lintasan bolak-balik sebagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang berbalik arah di tengah harus dipecah pada titik baliknya. Setiap bagian membawa tandanya sendiri sehingga hasil akhirnya tidak dapat dihitung sebagai satu integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik baliknya, lalu pecah lintasannya, kemudian jumlahkan hasil tiap bagian, misalnya lintasan bolak-balik sebagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1, 0⟩ pada lintasan (0, 0) ke (2, 0), kembali ke (1, 0), lalu ke (3, 0) memberi 2 − 1 + 2 = 3. Latihan: hitung bila bagian terakhir berakhir di (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan banyak titik balik; contoh dibatasi dua titik balik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 arah penelusuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan lintasan berbalik arah sebagai satu parameter naik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengaruh Kontinuitas Medan terhadap Hasil Integral</h2></summary>

<p><strong>Batas bab:</strong> Tanpa teori ukuran; pembahasan dibatasi pada diskontinuitas titik dan garis.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis dampak titik dan wilayah diskontinuitas medan pada keberadaan hasil integral.</p>

  <details>
  <summary><h3>A. Syarat kontinuitas pada lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu memutuskan keberadaan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen kontinu pada lintasan</li>
    <li>Parameterisasi yang halus</li>
    <li>Contoh medan bersuku 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral medan ada bila komponennya kontinu pada seluruh lintasan dan parameterisasinya halus. Pelanggaran syarat itu membuat hasilnya tidak dapat dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponen medannya, lalu periksa lintasannya, kemudian putuskan keberadaan integralnya, misalnya medan bersuku 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0⟩ terdefinisi pada lintasan dari (1, 0) ke (2, 0) sehingga integralnya ada dan bernilai ln 2. Latihan: periksa lintasan dari (−1, 0) ke (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar secara rinci; contoh memakai titik singular yang dilewati.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral medan Bab 1 dan kontinuitas Buku 06 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tak kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan medan melewati titik singular tanpa memeriksa batasnya.</p>

  </details>

  <details>
  <summary><h3>B. Titik singular di luar lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keberadaan integral, lalu menjelaskan peran letak singularitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di luar lintasan</li>
    <li>Integral tetap ada</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas yang berada di luar lintasan tidak mengganggu integral karena medan tetap kontinu pada lintasan itu. Letak singularitas, bukan keberadaannya, yang menentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai letak singularitasnya, lalu periksa lintasannya, kemudian hitung integralnya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² tetap dapat diintegralkan pada lingkaran berjari-jari 1 yang tidak melalui titik asal. Latihan: periksa lingkaran berpusat di (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singularitas pada kurva ruang; contoh dibatasi medan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan daerah asal Buku 23 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 syarat keberadaan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak perhitungan karena ada singularitas, padahal letaknya di luar lintasan.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan yang melewati titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah lintasan, lalu menjelaskan mengapa hasilnya tidak ada atau tak wajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan lintasan di titik singular</li>
    <li>Integral tak wajar yang menyimpang</li>
    <li>Contoh medan 1/x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang melewati titik singular harus dipecah di titik itu. Bila integral pada bagian yang mendekati singularitas menyimpang, integral keseluruhannya tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik singularnya, lalu pecah lintasannya, kemudian periksa kekonvergenan tiap bagian, misalnya medan 1/x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x², 0⟩ pada lintasan dari 1 ke 0 menyimpang sehingga integralnya tidak ada. Latihan: periksa medan ⟨1/√x, 0⟩ dari 1 ke 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta integral tak wajar Buku 11 Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Continuity and Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil berhingga dari integral yang sebenarnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>D. Diskontinuitas satu titik di tengah lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dampak diskontinuitas titik, lalu menghitung bagian yang masih sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai medan yang melompat di satu titik</li>
    <li>Dampak pada hasil integral</li>
    <li>Contoh medan yang diubah di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai medan pada satu titik tidak mengubah hasil integral karena satu titik tidak berpengaruh pada integral. Keadaan itu berbeda dari singularitas yang membuat medan tak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jenis diskontinuitasnya, lalu hitung integral bagian yang sah, kemudian simpulkan dampaknya, misalnya medan yang diubah di satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1, 0⟩ yang diubah nilainya di satu titik tetap memberi integral 1 pada ruas berpanjang 1. Latihan: periksa medan yang diubah di dua titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan pada seluruh ruas; bentuk itu termasuk singularitas garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tak kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu titik yang diubah membalik seluruh hasil integral.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: diskontinuitas sepanjang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani diskontinuitas garis, lalu memutuskan pemecahan lintasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang tak terdefinisi pada satu garis</li>
    <li>Pemecahan lintasan di garis itu</li>
    <li>Contoh medan 1/y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang tak terdefinisi sepanjang garis membuat lintasan yang memotong garis itu harus dipecah. Bagian lintasan di kedua sisi garis dihitung terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai garis singularnya, lalu periksa perpotongannya dengan lintasan, kemudian pecah dan hitung tiap bagian, misalnya medan 1/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨0, 1/y⟩ pada lintasan mendatar di y = 0 tidak terdefinisi sehingga lintasan harus digeser. Latihan: periksa lintasan yang memotong garis y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan himpunan singular yang rumit; contoh memakai satu garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kontinuitas. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 syarat keberadaan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lintasan yang memotong garis singular sebagai satu integral.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Teknik: Memilih Lintasan yang Paling Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggantian lintasan pada medan nonkonservatif; penggantian itu hanya sah bila medannya bebas lintasan.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih lintasan parametrik paling ringan tanpa mengubah hasil permasalahan yang sah.</p>

  <details>
  <summary><h3>A. Kriteria lintasan yang ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kandidat lintasan, lalu memilih yang paling mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi linear sebagai pilihan pertama</li>
    <li>Kesederhanaan turunan parameter</li>
    <li>Contoh dua kandidat lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan paling ringan memiliki parameterisasi sederhana dengan turunan yang mudah dihitung. Ruas lurus dengan parameter linear biasanya menjadi pilihan pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kandidat lintasannya, lalu bandingkan turunan parameternya, kemudian pilih yang paling sederhana, misalnya dua kandidat lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (0, 0) ke (1, 1) ruas lurus memberi turunan tetap ⟨1, 1⟩ sehingga lebih ringan daripada parabola. Latihan: pilih lintasan untuk soal pada medan ⟨x, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan lintasan yang mengubah nilai integral; lintasan pengganti hanya dipakai bila sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan parameterisasi Buku 21 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 pemilihan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan lengkung hanya karena tampak lebih pendek di sketsa.</p>

  </details>

  <details>
  <summary><h3>B. Syarat sahnya penggantian lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak penggantian yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian hanya sah pada medan bebas lintasan</li>
    <li>Ujung yang tetap</li>
    <li>Contoh medan pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian lintasan hanya mengubah bentuk hitung bila medannya bebas lintasan. Pada medan nonkonservatif, penggantian itu mengubah hasil sehingga tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sifat medannya, lalu pastikan ujungnya tetap, kemudian putuskan penggantiannya, misalnya medan pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pegas ⟨−k x, 0⟩ bebas lintasan sehingga ruas lurus dapat menggantikan lintasan berliku. Latihan: periksa penggantian pada medan ⟨−y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan; syaratnya dipakai dari Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti lintasan pada medan nonkonservatif sehingga hasilnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Penggantian lintasan bersegmen menjadi satu ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan lintasan, lalu menghitung kerja dengan satu integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan segmen pada medan tetap</li>
    <li>Satu integral menggantikan beberapa segmen</li>
    <li>Contoh lintasan huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan tetap atau medan bebas lintasan, lintasan bersegmen dapat diganti satu ruas lurus. Cara itu memangkas perhitungan menjadi satu integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan medannya bebas lintasan, lalu tentukan ruas lurus ujung ke ujung, kemudian hitung satu integral itu, misalnya lintasan huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan tetap ⟨2, 3⟩ pada lintasan huruf L dari (0, 0) ke (1, 2) cukup dihitung dengan ruas lurus dan memberi 8. Latihan: hitung medan ⟨1, 4⟩ pada lintasan bersegmen dari (0, 0) ke (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak dapat digabung karena memotong singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan tetap Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Choosing a Path*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan segmen pada medan nonkonservatif sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan parameter pada lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameter lingkaran, lalu menghitung integral tanpa kekeliruan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter sudut berlawanan jarum jam</li>
    <li>Turunan parameter yang sederhana</li>
    <li>Contoh lingkaran berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran paling mudah diparameterisasi dengan sudut yang bertambah berlawanan jarum jam. Pemilihan itu membuat turunan parameternya sederhana dan arahnya sesuai baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih parameter sudutnya, lalu tuliskan turunannya, kemudian hitung integralnya, misalnya lingkaran berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran berjari-jari 2 dengan parameter sudut memberi sirkulasi 8π pada medan ⟨−y, x⟩. Latihan: hitung pada lingkaran berjari-jari 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi lingkaran yang tidak berpusat di asal; bentuk itu dipakai pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 pemilihan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter sudut yang menurun, sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan sederhana yang melewati singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa lintasan sederhana, lalu menolaknya bila melewati singularitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesederhanaan yang menutupi masalah</li>
    <li>Pemeriksaan titik singular</li>
    <li>Contoh ruas lurus melalui titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan paling sederhana belum tentu sah bila melewati titik singular medan. Pemeriksaan singularitas harus dijalankan sebelum lintasan dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu periksa lintasan sederhananya, kemudian pilih lintasan lain bila perlu, misalnya ruas lurus melalui titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruas lurus dari (−1, 0) ke (1, 0) melewati titik asal sehingga tidak dapat dipakai pada medan kebalikan jarak. Latihan: pilih lintasan pengganti yang menghindari titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan pengganti yang rumit; contoh memakai busur setengah lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pemilihan lintasan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan terpendek tanpa memeriksa singularitas medan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan Lintasan Berbeda pada Satu Medan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa kesimpulan umum dari dua contoh; simpulan hanya berlaku untuk medan yang diuji.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan hasil integral beberapa lintasan untuk membaca sifat medan secara empiris.</p>

  <details>
  <summary><h3>A. Membandingkan lintasan lurus dan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua lintasan, lalu menjelaskan sumber perbedaan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas lurus dan busur</li>
    <li>Perbedaan akibat arah medan</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan hasil antara ruas lurus dan busur berasal dari arah medan sepanjang lintasan. Pada medan nonkonservatif, perbedaan itu tetap ada meski ujungnya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil pada ruas lurus, lalu pada busurnya, kemudian bandingkan selisihnya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ dari (0, 0) ke (1, 1) memberi 1 lewat lintasan bersumbu dan 0 lewat ruas lurus. Latihan: bandingkan untuk F = ⟨x, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab aljabar perbedaan itu; sebabnya ada pada Buku 25 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan pembandingan Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 perbandingan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua lintasan sama karena panjang busurnya sama.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan beberapa lintasan pada medan bebas lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesamaan hasil, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sama pada semua lintasan uji</li>
    <li>Hanya bergantung titik ujung</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan bebas lintasan, semua lintasan dengan ujung sama memberi hasil yang sama. Kesamaan itu menjadi ciri khas medan semacam ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung tiga lintasan berbeda, lalu bandingkan hasilnya, kemudian simpulkan sifat medannya, misalnya F = ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ dari (0, 0) ke (1, 2) selalu memberi 5 pada lintasan lurus, bersegmen, maupun busur. Latihan: uji medan ⟨3x², 3y²⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bebas lintasan; buktinya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 membandingkan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bebas lintasan hanya dari dua lintasan yang kebetulan sama.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan hasil pada lintasan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua kurva tertutup, lalu membandingkan sirkulasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kurva tertutup berbeda</li>
    <li>Perbandingan sirkulasi</li>
    <li>Contoh dua lingkaran berpusat sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kurva tertutup pada medan yang sama dapat memberi sirkulasi berbeda bergantung pada besar medan di sepanjang kurvanya. Perbandingan itu memperlihatkan pola ketergantungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasi kurva pertama, lalu kurva kedua, kemudian bandingkan hasilnya, misalnya dua lingkaran berpusat sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ memberi 2π pada lingkaran jari-jari 1 dan 8π pada jari-jari 2. Latihan: bandingkan lingkaran jari-jari 1 dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan sirkulasi dengan luas; hubungan itu ada pada Buku 26 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sirkulasi Bab 8. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Comparing Paths*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi sama pada semua kurva tertutup medan itu.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan lintasan yang menyimpang dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih lintasan, lalu menjelaskan hasil nol karena arah tegak lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan tegak lurus medan</li>
    <li>Hasil nol sebagai pembanding</li>
    <li>Contoh medan radial pada lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang selalu tegak lurus medan memberi hasil nol. Hasil itu dipakai sebagai pembanding untuk lintasan yang sebagian searah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah medan terhadap lintasan, lalu hitung hasilnya, kemudian bandingkan dengan lintasan searah, misalnya medan radial pada lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan radial ⟨x, y⟩ pada lingkaran berpusat memberi 0, sedangkan pada ruas radial memberi selisih kuadrat jarak. Latihan: hitung medan radial pada ruas dari (1, 0) ke (3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tegak lurus hanya di sebagian titik; bentuk itu dipecah per bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 perbandingan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol karena medan lemah, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kesimpulan dari dua contoh yang menyesatkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kesimpulan, lalu menambah lintasan uji sebelum menyimpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua contoh yang kebetulan sama</li>
    <li>Perlunya lintasan uji ketiga</li>
    <li>Contoh medan hampir bebas lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan dari dua lintasan dapat menyesatkan bila keduanya kebetulan memberi hasil sama. Lintasan uji ketiga diperlukan sebelum sifat medannya disimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat hasil dua lintasan, lalu pilih lintasan ketiga yang berbeda bentuknya, kemudian bandingkan hasilnya, misalnya medan hampir bebas lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x + 0,01y, y⟩ memberi hasil hampir sama pada dua lintasan namun berbeda pada lintasan ketiga. Latihan: uji lintasan keempat untuk medan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah lintasan uji yang memadai; contoh memakai tiga lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian perbandingan lintasan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 membandingkan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sifat medan hanya dari dua lintasan yang dipilih kebetulan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Integral Garis Medan Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema Green dan Stokes; daftar itu ada pada Buku 26 dan Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti orientasi terbalik dan lupa mengalikan turunan parameter.</p>

  <details>
  <summary><h3>A. Lupa mengganti dr dengan turunan parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali unsur yang hilang, lalu memperbaiki penulisannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dr harus diganti r′(t) dt</li>
    <li>Gejala hasil yang berdimensi salah</li>
    <li>Contoh medan ⟨x, y⟩ pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tersering adalah menulis F · dr lalu mengintegralkan F terhadap t tanpa mengganti dr. Akibatnya hasilnya kehilangan satu pangkat parameter dan satuannya tidak sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ada tidaknya r′(t), lalu tuliskan ulang integralnya, kemudian hitung kembali, misalnya medan ⟨x, y⟩ pada ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada r(t) = (t, t) seharusnya memberi ∫2t dt = 1, bukan ∫2t² dt. Latihan: perbaiki hasil medan ⟨0, x⟩ pada ruas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan notasi diferensial pada bentuk P dx + Q dy; bentuk itu diperiksa sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan aturan rantai Buku 10 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan komponen medan langsung terhadap t tanpa turunan parameternya.</p>

  </details>

  <details>
  <summary><h3>B. Orientasi terbalik pada batas parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah tempuh, lalu memperbaiki batas parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang menurunkan arah</li>
    <li>Tanda hasil yang terbalik</li>
    <li>Contoh ruas dari (1, 0) ke (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas parameter yang tidak sesuai arah tempuh membalik tanda hasil. Pemeriksaan arah titik ujungnya menangkap kesalahan itu sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah tempuh soal, lalu susun batas parameternya, kemudian periksa tanda hasilnya, misalnya ruas dari (1, 0) ke (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1, 0⟩ dari (1, 0) ke (0, 0) bernilai −1, bukan 1. Latihan: perbaiki hasil medan ⟨2, 0⟩ dari (3, 0) ke (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada permukaan; aturan itu ada pada Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orientasi Bab 9 dan penilaian Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 1 untuk semua soal meski arah tempuhnya berlawanan.</p>

  </details>

  <details>
  <summary><h3>C. Menukar komponen P dan Q</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pasangan komponen, lalu memperbaiki hasil kali titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan dx dengan P</li>
    <li>Pasangan dy dengan Q</li>
    <li>Contoh medan ⟨x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk P dx + Q dy menuntut pasangan yang tetap antara komponen dan diferensialnya. Menukar pasangan itu mengubah hasil integral meski bentuk medannya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai pasangan komponennya, lalu susun hasil kali titiknya, kemudian periksa dengan medan tetap, misalnya ⟨x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, 2y⟩ pada ruas dari (0, 0) ke (1, 1) memberi ∫(t + 2t) dt = 3/2, bukan ∫(2t + t) dt pada medan lain. Latihan: hitung medan ⟨2x, y⟩ pada ruas yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada medan ruang; bentuk tiga komponen diperiksa pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Common Mistakes with Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua komponen tanpa memperhatikan pasangan diferensialnya.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap hasil integral selalu positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda, lalu mempertahankan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja negatif yang sah</li>
    <li>Sirkulasi bertanda</li>
    <li>Contoh gaya hambat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral medan dapat negatif dan tanda itu bagian dari jawaban. Membuang tanda membuat tafsiran arah kerja menjadi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasilnya dengan tanda, lalu tafsirkan arahnya, kemudian periksa kesesuaiannya dengan medan, misalnya gaya hambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya hambat ⟨−2, 0⟩ pada ruas berpanjang 3 memberi kerja −6 yang sah. Latihan: tafsirkan hasil −10 pada medan ⟨0, −5⟩ sepanjang 2 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai mutlak hasil; nilai mutlak hanya dipakai untuk besar kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir tanda Bab 1 dan kerja negatif Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil sebagai nilai mutlak sehingga arah kerja hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kesalahan yang saling menghapus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesalahan berganda, lalu memakai pemeriksaan titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tanda berpasangan</li>
    <li>Pemeriksaan dengan medan tetap</li>
    <li>Contoh lintasan bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda pada dua segmen dapat saling menghapus sehingga hasil akhirnya tampak benar. Pemeriksaan dengan medan tetap atau perhitungan per segmen memunculkannya kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung per segmen, lalu bandingkan dengan hasil gabungan, kemudian periksa dengan medan tetap, misalnya lintasan bersegmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan tanda pada dua segmen berlawanan arah membuat hasil gabungan nol padahal seharusnya 4. Latihan: periksa lintasan tiga segmen dengan medan tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan dilakukan manual per segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil akhir karena tampak wajar, padahal segmennya bertanda salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Kerja dan Integral Garis Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan pada medan konservatif; latihannya ada pada Buku 25 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan berbagai bentuk kurva dan medan dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Latihan pada ruas lurus dan medan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral ruas lurus, lalu memeriksanya dengan parameterisasi linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi linear sederhana</li>
    <li>Medan polinomial berpangkat rendah</li>
    <li>Contoh F = ⟨x², x y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas lurus dengan parameterisasi linear memberi turunan tetap sehingga perhitungannya ringkas. Medan polinomial berpangkat rendah menjadi latihan pemanasan yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi ruasnya, lalu substitusikan medannya, kemudian hitung integralnya, misalnya F = ⟨x², x y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x², x y⟩ pada r(t) = (t, t) dengan 0 ≤ t ≤ 1 memberi ∫2t² dt = 2/3. Latihan: hitung medan itu pada r(t) = (t, 2t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan berpangkat tinggi; latihan dibatasi derajat dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan ruas lurus Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan parameter sebagai ⟨1, 0⟩ untuk lintasan miring.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada lingkaran dan busur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral pada busur, lalu memeriksa arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi sudut</li>
    <li>Batas busur yang sesuai arah</li>
    <li>Contoh F = ⟨−y, x⟩ pada seperempat busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Busur lingkaran dihitung dengan parameter sudut dan batas yang sesuai arahnya. Pemeriksaan arah memastikan tanda hasil sesuai orientasi soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi busurnya, lalu tentukan batas sudutnya, kemudian hitung integralnya, misalnya F = ⟨−y, x⟩ pada seperempat busur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ pada busur satuan dari (1, 0) ke (0, 1) memberi π/2. Latihan: hitung pada busur jari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas busur yang tidak berpusat di asal; bentuk itu dipakai pada latihan berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sirkulasi Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 latihan integral medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 2π untuk busur seperempat lingkaran.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada kurva grafik fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral pada kurva grafik, lalu memakai parameter x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter x dan turunan y</li>
    <li>Batas x yang sesuai</li>
    <li>Contoh F = ⟨y, x⟩ pada parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva berbentuk grafik fungsi paling mudah diparameterisasi dengan x sebagai parameter. Turunan y terhadap x masuk ke komponen kedua hasil kali titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan y sebagai fungsi x, lalu hitung dy/dx, kemudian integralkan pada batas x-nya, misalnya F = ⟨y, x⟩ pada parabola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, x⟩ pada y = x² dari x = 0 ke 1 memberi ∫(x² + 2x²) dx = 1. Latihan: hitung pada y = x² dari x = 1 ke 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang berbalik arah terhadap x; kurva pada latihan selalu fungsi x.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva grafik Buku 21 Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dx = dt pada parameter x sehingga komponen kedua hilang.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral kurva ruang, lalu memeriksa ketiga komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi ruang</li>
    <li>Tiga suku hasil kali titik</li>
    <li>Contoh heliks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva ruang menuntut tiga suku hasil kali titik yang diperiksa satu per satu. Pemeriksaan itu menangkap komponen yang terlewat sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu hitung ketiga turunannya, kemudian jumlahkan suku hasil kali titiknya, misalnya heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨z, x, y⟩ pada heliks (cos t, sin t, t) dari 0 ke 2π memberi 3π. Latihan: hitung medan ⟨y, z, x⟩ pada heliks yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada latihan selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dua suku saja sehingga sebagian hasilnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Latihan lintasan bersegmen dan pemeriksaan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintasan bersegmen, lalu memeriksa hasil dengan medan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan kerja per segmen</li>
    <li>Pemeriksaan dengan medan tetap</li>
    <li>Contoh lintasan tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan bersegmen dihitung per segmen lalu dijumlahkan. Pemeriksaan dengan medan tetap yang sama memastikan tanda tiap segmen benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah lintasannya, lalu hitung tiap segmen, kemudian jumlahkan dan periksa dengan medan tetap, misalnya lintasan tiga segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨0, x⟩ pada lintasan (0, 0) ke (2, 0) ke (2, 3) memberi 0 + 6 = 6. Latihan: hitung medan itu pada lintasan (0, 0) ke (0, 3) ke (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan segmen lengkung di tengah; contoh memakai segmen lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 latihan integral medan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil segmen tanpa memeriksa tanda arahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendahuluan Hubungan dengan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan teorema Green dan syaratnya; keduanya menjadi isi Buku 26 Bab 1.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan integral garis tertutup dengan teorema Green yang dibahas di Buku 26.</p>

  <details>
  <summary><h3>A. Dugaan hubungan garis dan daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati hubungan, lalu menjelaskan kecurigaan yang muncul dari dua hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi lingkaran dan luasnya</li>
    <li>Hasil yang sebanding luas</li>
    <li>Contoh lingkaran berjari-jari R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi medan putar tegar pada lingkaran sebanding dengan luas daerah di dalamnya. Pengamatan itu memunculkan dugaan bahwa integral garis tertutup dapat dihitung melalui integral lipat dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasinya, lalu hitung luas daerahnya, kemudian bandingkan keduanya, misalnya lingkaran berjari-jari R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2πR² pada lingkaran berjari-jari R, yaitu dua kali luasnya. Latihan: bandingkan untuk jari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan hubungan itu; pembuktiannya ada pada Buku 26 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sirkulasi Bab 8 dan luas daerah Buku 20 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 jembatan Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi selalu dua kali luas, padahal faktor itu bergantung medan.</p>

  </details>

  <details>
  <summary><h3>B. Peran turunan silang pada dugaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan dugaan dengan turunan silang, lalu menjelaskan peran selisih Q_x − P_y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih turunan silang</li>
    <li>Kaitannya dengan hasil sirkulasi</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan hubungan garis dan daerah memuat selisih turunan silang Q_x − P_y sebagai pengganti medan. Untuk medan putar tegar, selisih itu tetap sehingga hasilnya sebanding luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan silangnya, lalu bandingkan dengan hasil sirkulasi, kemudian periksa kesebandingannya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ memiliki Q_x − P_y = 2 sehingga sirkulasinya dua kali luas daerah. Latihan: hitung selisih itu untuk medan ⟨−2y, 2x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk umum teorema; bentuknya ada pada Buku 26 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah turunan silang sebagai pengganti selisihnya.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan dugaan pada daerah persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dugaan, lalu menghitung kedua sisi untuk daerah persegi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi garis pada keliling persegi</li>
    <li>Sisi luas pada daerah persegi</li>
    <li>Contoh persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan hubungan garis dan daerah diuji pada persegi dengan menghitung kedua sisinya. Kesamaan hasil pada bentuk sederhana itu memperkuat dugaan sebelum teoremanya dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral garis kelilingnya, lalu hitung integral lipat dua daerahnya, kemudian bandingkan hasilnya, misalnya persegi satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada persegi satuan memberi sirkulasi 2 dari kedua sisi hitungan. Latihan: uji pada persegi dua satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan lubang; bentuk itu ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta integral lipat dua Buku 19 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Toward Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi garis dengan arah yang tidak konsisten pada keempat sisi.</p>

  </details>

  <details>
  <summary><h3>D. Arti penting hubungan bagi perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sisi yang lebih mudah, lalu menjelaskan keuntungan hubungan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan garis yang sulit diganti luas</li>
    <li>Syarat kelayakan penggantian</li>
    <li>Contoh keliling bersegi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan garis dan daerah memungkinkan penggantian perhitungan keliling yang rumit dengan integral lipat dua yang lebih ringkas. Penggantian itu hanya sah bila syarat teoremanya terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai kesulitan kedua sisi, lalu pilih sisi yang lebih ringan, kemudian periksa syaratnya, misalnya keliling bersegi banyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling segi enam beraturan lebih mudah dihitung melalui luasnya, yaitu tiga kali luas. Latihan: pilih sisi untuk keliling segitiga sebarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema untuk daerah tak sederhana; bentuk itu ada pada Buku 26 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 jembatan Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian pada medan yang tidak memenuhi syarat, sehingga hasilnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah yang memuat singularitas medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali daerah bermasalah, lalu menyimpulkan batas keberlakuan hubungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di dalam daerah</li>
    <li>Hasil yang tidak sesuai dugaan</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah yang memuat singularitas medan tidak memenuhi syarat hubungan garis dan daerah. Hasil kedua sisi dapat berbeda sehingga dugaan tidak berlaku langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu periksa daerahnya, kemudian bandingkan kedua sisi, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² pada lingkaran berpusat memberi sirkulasi 2π, sedangkan integral lipat duanya nol. Latihan: periksa lingkaran yang tidak memuat titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang secara rinci; penanganannya ada pada Buku 26 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan Green. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pengantar Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hubungan pada daerah bersingularitas tanpa memeriksa syaratnya.</p>

  </details>

  <details>
  <summary><h3>F. Dugaan serupa untuk bentuk fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua bentuk teorema, lalu menjelaskan beda integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi dan bentuk fluks</li>
    <li>Divergensi sebagai pengganti curl</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green memiliki bentuk kedua yang menghubungkan fluks keluar dengan integral lipat dua divergensi. Kedua bentuk itu berbeda pada integrannya, bukan pada daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk yang dipakai soal, lalu tentukan integrannya, kemudian pilih rumus yang sesuai, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fluks medan radial ⟨x, y⟩ keluar dari lingkaran satuan bernilai 2π, sama dengan integral lipat dua divergensi 2 atas luas π. Latihan: hitung fluks medan ⟨2x, 2y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pernyataan resmi bentuk fluks; pernyataannya ada pada Buku 26 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Toward Green's Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai curl pada bentuk fluks sehingga integrannya salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pendahuluan Energi Potensial dan Delegasi ke Buku 25</h2></summary>

<p><strong>Batas bab:</strong> Tanpa prosedur pencarian fungsi potensial; prosedurnya menjadi isi Buku 25 Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini menyinggung potensi skalar sebagai jalan pintas menghitung kerja, dirampungkan di Buku 25.</p>

  <details>
  <summary><h3>A. Gagasan jalan pintas melalui energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan potensial, lalu memakainya pada kerja pegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi potensial sebagai cadangan kerja</li>
    <li>Kerja sebagai selisih potensial</li>
    <li>Contoh pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kerja hanya bergantung pada posisi awal dan akhir, kerja itu dapat ditulis sebagai selisih sebuah fungsi skalar. Fungsi itu disebut potensial dan memangkas perhitungan integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketergantungan kerja pada ujungnya, lalu cari fungsi yang selisihnya memberi kerja, kemudian pakai fungsi itu, misalnya pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja pegas k = 2 dari 0 ke 3 sama dengan selisih potensial −9, yaitu 0 − 9. Latihan: hitung kerja pegas k = 4 dari 0 ke 2 lewat selisih potensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencarian fungsi potensial; caranya ada pada Buku 25 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan kerja pegas Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 menuju potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi awal dan akhir pada selisih potensial sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Syarat agar jalan pintas berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu memutuskan pemakaian potensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas lintasan sebagai syarat</li>
    <li>Uji dua lintasan sebagai pemeriksaan awal</li>
    <li>Contoh medan pegas dan medan putar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalan pintas potensial hanya berlaku pada medan yang bebas lintasan. Uji dua lintasan atau uji turunan silang menjadi pemeriksaan awal sebelum fungsi potensial dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bebas lintasan, lalu tentukan apakah potensial ada, kemudian pakai jalan pintasnya, misalnya medan pegas dan medan putar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pegas memenuhi syarat sehingga potensialnya ada, sedangkan medan ⟨−y, x⟩ tidak. Latihan: periksa medan ⟨2x, 3y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah berlubang sebagai penghalang; bentuk itu ada pada Buku 25 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bebas lintasan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pengantar potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potensial pada medan nonkonservatif sehingga hasilnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil jalan pintas dari grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca selisih potensial, lalu menjelaskan arah penurunan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak dan lembah potensial</li>
    <li>Arah penurunan sebagai arah kerja medan</li>
    <li>Contoh kurva potensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grafik potensial, medan bekerja ke arah penurunan potensial. Arah itu menjelaskan tanda kerja tanpa menghitung integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca bentuk grafiknya, lalu tentukan arah penurunannya, kemudian tafsirkan kerja medannya, misalnya kurva potensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial U = x² menurun ke arah x negatif pada x > 0 sehingga medannya berarah negatif. Latihan: tentukan arah medan untuk U = −x² di x > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik potensial dua peubah; contoh memakai satu peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan grafik fungsi Buku 07 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Potential Functions Preview*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan bekerja ke arah kenaikan potensial.</p>

  </details>

  <details>
  <summary><h3>D. Delegasi perhitungan ke Buku 25</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan perhitungan dialihkan, lalu menyebutkan bagian yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian potensial di Buku 25</li>
    <li>Penggunaan potensial untuk kerja</li>
    <li>Contoh soal kerja berliku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal kerja pada medan bebas lintasan sebaiknya dialihkan ke prosedur potensial Buku 25. Pengalihan itu menghemat perhitungan pada lintasan berliku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sifat medannya, lalu tentukan perlunya pengalihan, kemudian pakai prosedur Buku 25, misalnya soal kerja berliku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja medan ⟨2x, 2y⟩ pada lintasan berliku dari (0, 0) ke (1, 2) selesai dengan potensial x² + y² dan memberi 5. Latihan: hitung kerja medan ⟨3x², 3y²⟩ pada lintasan serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang prosedur potensial; prosedurnya sepenuhnya ada pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan bebas lintasan Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 menuju potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalihkan soal medan nonkonservatif ke prosedur potensial yang tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: potensial yang tidak tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ketidaktunggalan, lalu memakai selisih potensial sebagai hasil akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan tetapan pada potensial</li>
    <li>Selisih yang tidak terpengaruh tetapan</li>
    <li>Contoh U = x² + C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi potensial hanya tertentu sampai sebuah tetapan. Karena kerja dihitung dari selisihnya, tetapan itu tidak memengaruhi hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tambahkan tetapan pada potensial, lalu hitung selisihnya, kemudian periksa hasilnya tetap, misalnya U = x² + C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial x² + 5 dan x² − 3 memberi kerja yang sama antara x = 1 dan x = 2, yaitu 3. Latihan: periksa untuk potensial −x² + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tetapan berdasarkan acuan energi; pemilihan itu bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pendahuluan potensial. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pengantar potensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tetapan potensial mengubah hasil kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Kerja, Sirkulasi, dan Lintasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rangkuman medan konservatif; rangkumannya ada pada Buku 25 Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini merangkum tiga bacaan integral garis: kerja, sirkulasi, dan ketergantungan lintasan.</p>

  <details>
  <summary><h3>A. Peta tiga bacaan integral garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bacaan yang sesuai, lalu menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja untuk lintasan terbuka</li>
    <li>Sirkulasi untuk lintasan tertutup</li>
    <li>Contoh dua soal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan terbuka biasanya dibaca sebagai kerja, sedangkan lintasan tertutup dibaca sebagai sirkulasi. Pemilihan bacaan menentukan tafsir hasilnya, bukan perhitungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jenis lintasannya, lalu pilih bacaannya, kemudian tafsirkan hasilnya, misalnya dua soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal pada ruas terbuka dibaca sebagai kerja, sedangkan soal pada lingkaran penuh dibaca sebagai sirkulasi. Latihan: tentukan bacaan untuk lintasan segitiga tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fluks; fluks dibahas pada Buku 21 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir kerja Bab 2 dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca lintasan tertutup sebagai kerja tanpa menyebut sirkulasinya.</p>

  </details>

  <details>
  <summary><h3>B. Ringkasan prosedur penilaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur, lalu menyusunnya untuk soal campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat langkah penilaian</li>
    <li>Pemeriksaan tanda tiap segmen</li>
    <li>Contoh soal campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur penilaian tetap sama untuk semua bentuk kurva: parameterisasi, substitusi, hasil kali titik, integrasi. Perbedaan hanya terletak pada bentuk parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu substitusi dan kalikan, kemudian integrasikan dan periksa tandanya, misalnya soal campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y, x⟩ pada ruas dari (0, 0) ke (1, 2) memberi ∫(2t + 2t) dt = 2. Latihan: hitung medan ⟨x, y⟩ pada lintasan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas prosedur untuk kurva tak halus; contoh memakai kurva halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan orientasi Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah hasil kali titik sehingga diferensialnya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan tanda dan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda hasil, lalu menjelaskan sumbernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda dari arah tempuh</li>
    <li>Tanda dari arah medan</li>
    <li>Contoh dua sumber tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda hasil integral medan berasal dari dua sumber: arah tempuh dan arah medan terhadap lintasan. Keduanya diperiksa terpisah agar tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah tempuhnya, lalu arah medannya, kemudian tentukan tanda hasilnya, misalnya dua sumber tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−1, 0⟩ pada ruas ke kanan memberi −2, sedangkan pada ruas ke kiri memberi 2. Latihan: tentukan tanda medan ⟨0, −1⟩ pada ruas ke atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan tanda pada permukaan; aturan itu ada pada Buku 21 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orientasi Bab 9 dan tafsir tanda Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Review of Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan arah tempuh padahal medannya yang berlawanan arah.</p>

  </details>

  <details>
  <summary><h3>D. Ringkasan sifat ketergantungan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan medan, lalu memakai uji cepat untuk penggolongannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan bergantung lintasan</li>
    <li>Medan bebas lintasan</li>
    <li>Contoh dua medan pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan digolongkan menjadi bergantung lintasan dan bebas lintasan. Uji cepat dengan dua lintasan atau turunan silang mempercepat penggolongannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua lintasan uji, lalu bandingkan hasilnya, kemudian golongkan medannya, misalnya dua medan pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ tergolong bebas lintasan, sedangkan ⟨−y, x⟩ bergantung lintasan. Latihan: golongkan medan ⟨x + y, x + y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti penggolongan; buktinya ada pada Buku 25 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggolongkan medan dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: rangkuman yang menyesatkan pada medan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan medan campuran, lalu merangkum tiap bagiannya sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gabungan konservatif dan tidak</li>
    <li>Pemisahan bagian medan</li>
    <li>Contoh medan campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan campuran memuat bagian konservatif dan bagian nonkonservatif sekaligus. Rangkuman harus dijalankan per bagian agar simpulannya tidak salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan bagian medannya, lalu rangkum tiap bagiannya, kemudian gabungkan hasilnya, misalnya medan campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x − y, 2y + x⟩ memuat bagian bebas lintasan ⟨2x, 2y⟩ dan bagian putar ⟨−y, x⟩. Latihan: pisahkan medan ⟨3x + y, 3y − x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penguraian medan secara umum; penguraian dibatasi bentuk polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggolongkan medan campuran dari bagian yang paling menonjol saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Analisis Dimensi dan Verifikasi Hasil Integral Garis</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penanganan galat numerik; pemeriksaan dibatasi pada satuan dan batas kasar.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil terhadap satuan dan perkiraan kasar agar kesalahan langkah cepat tertangkap.</p>

  <details>
  <summary><h3>A. Memeriksa satuan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan, lalu menolak hasil yang satuannya tidak sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan medan kali satuan panjang</li>
    <li>Satuan kerja sebagai pembanding</li>
    <li>Contoh medan gaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan integral medan adalah satuan komponen medan dikali satuan panjang. Pada medan gaya, hasilnya harus bersatuan kerja seperti joule.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan satuan medan, lalu kalikan dengan satuan panjang, kemudian cocokkan dengan hasilnya, misalnya medan gaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan berkomponen newton pada lintasan meter memberi hasil joule, bukan newton. Latihan: tentukan satuan hasil medan berkomponen volt per meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan pada sistem soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satuan kerja Bab 2 dan penilaian Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 verifikasi hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sama dengan satuan medan tanpa panjang.</p>

  </details>

  <details>
  <summary><h3>B. Perkiraan kasar melalui panjang dan besar medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan hasil, lalu membandingkannya dengan hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas ‖F‖·panjang lintasan</li>
    <li>Perkiraan melalui nilai rata-rata</li>
    <li>Contoh medan berukuran tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral tidak melebihi hasil kali panjang lintasan dengan besar medan terbesar. Perkiraan itu menangkap kesalahan pangkat pada hasil hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari besar medan terbesar, lalu kalikan dengan panjang lintasan, kemudian bandingkan dengan hasil, misalnya medan berukuran tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan berukuran 2 pada lintasan berpanjang 5 memberi hasil paling besar 10. Latihan: periksa hasil 25 pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat relatif; perbandingan dilakukan pada batas atas saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai panjang vektor Buku 22 Bab 1 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 analisis dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang melampaui batas atas tanpa memeriksa ulang parameternya.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan dengan medan tetap pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pembanding, lalu memakai medan tetap untuk menguji tanda tiap segmen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan tetap yang searah lintasan</li>
    <li>Pemeriksaan tanda per segmen</li>
    <li>Contoh lintasan bersegmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan tetap yang searah tiap segmen memberi hasil sebesar panjang segmennya. Pembanding itu menguji tanda dan urutan batas pada setiap segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun medan tetap pembandingnya, lalu hitung hasilnya, kemudian bandingkan dengan panjang segmennya, misalnya lintasan bersegmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pembanding ⟨1, 0⟩ pada segmen datar berpanjang 3 memberi 3, sedangkan arah sebaliknya −3. Latihan: uji lintasan tiga segmen dengan pembanding yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembanding lengkung; pembanding selalu medan tetap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan tetap Bab 4 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Sanity Checks for Line Integrals*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembanding yang tidak searah lintasan sehingga hasilnya nol tanpa makna.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan melalui simetri lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri, lalu menjelaskan pemusnahan sumbangan yang berlawanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri lintasan tertutup</li>
    <li>Sumbangan yang saling meniadakan</li>
    <li>Contoh lingkaran penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan bersimetri, bagian yang berhadapan dapat memberi sumbangan berlawanan yang saling meniadakan. Pemeriksaan itu menjelaskan hasil nol tanpa menghitung integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri lintasannya, lalu bandingkan sumbangan bagian yang berhadapan, kemudian simpulkan hasilnya, misalnya lingkaran penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, 0⟩ pada lingkaran penuh berpusat memberi hasil nol karena sumbangan kanan dan kiri meniadakan. Latihan: periksa medan ⟨0, y⟩ pada lingkaran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri pada kurva tak tertutup; contoh memakai lintasan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan lintasan tertutup Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 verifikasi hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol dari simetri yang tidak dimiliki medannya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: verifikasi yang lolos meski hasilnya salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih verifikasi yang saling melengkapi, lalu menolak verifikasi tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi satuan yang tidak cukup</li>
    <li>Perlunya verifikasi kedua</li>
    <li>Contoh hasil yang lolos satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi satuan dapat lolos meskipun parameternya salah karena kesalahan itu tidak mengubah satuan. Verifikasi kedua melalui pembanding atau perkiraan kasar diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jalankan verifikasi satuan, lalu lakukan perkiraan kasar, kemudian bandingkan keduanya, misalnya hasil yang lolos satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 6 dari medan berukuran 1 pada lintasan berpanjang 2 lolos satuan tetapi melampaui batas atas 2. Latihan: periksa hasil 0,5 pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daftar verifikasi yang lengkap; contoh memakai dua verifikasi utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 analisis dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada verifikasi satuan sehingga kesalahan parameter tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Parametrisasi Lintasan dan Perhitungan Kerja</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal yang memerlukan fungsi potensial; soal potensial ada pada Buku 25 Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan cepat antara kerja, sirkulasi, dan estimasi.</p>

  <details>
  <summary><h3>A. Soal pemilihan bacaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bacaan, lalu menjelaskan dasarnya pada soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci lintasan terbuka dan tertutup</li>
    <li>Pemilihan kerja atau sirkulasi</li>
    <li>Contoh dua soal cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita memuat kata kunci yang menunjukkan jenis lintasannya. Kata kunci itu dipakai memilih bacaan kerja atau sirkulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca soal ceritanya, lalu tandai kata kunci lintasannya, kemudian pilih bacaannya, misalnya dua soal cerita.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal tentang benda yang berpindah tempat dibaca sebagai kerja, sedangkan soal tentang satu putaran penuh dibaca sebagai sirkulasi. Latihan: pilih bacaan untuk soal tentang kipas yang berputar satu kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal fluks; fluks dibahas pada Buku 21 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tinjauan Bab 17 dan tafsir kerja Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sirkulasi untuk lintasan terbuka karena medannya berputar.</p>

  </details>

  <details>
  <summary><h3>B. Soal pemilihan parameterisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameterisasi, lalu menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva grafik dengan parameter x</li>
    <li>Lingkaran dengan parameter sudut</li>
    <li>Contoh dua kurva berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kurva menentukan pilihan parameterisasi: grafik fungsi memakai x, sedangkan lingkaran memakai sudut. Pilihan itu menjaga turunan parameternya tetap sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk kurvanya, lalu pilih parameternya, kemudian hitung turunannya, misalnya parabola dan lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parabola y = x² diparameterisasi dengan x, sedangkan lingkaran jari-jari 2 dengan sudut. Latihan: pilih parameterisasi untuk elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi alternatif yang lebih rumit; pilihan dibatasi dua bentuk itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemilihan lintasan Bab 11 dan kurva parametrik Buku 21 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter sudut untuk kurva yang bukan lingkaran.</p>

  </details>

  <details>
  <summary><h3>C. Soal estimasi sebelum hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir hasil, lalu memakai taksiran untuk memeriksa jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran tanda hasil</li>
    <li>Taksiran besar hasil</li>
    <li>Contoh medan dan lintasan campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran tanda dan besar hasil dilakukan sebelum perhitungan. Taksiran itu menjadi pembanding cepat bagi jawaban akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama taksir tandanya, lalu taksir besarnya, kemudian hitung dan bandingkan, misalnya medan dan lintasan campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2, 1⟩ pada lintasan berpanjang 3 memberi taksiran antara 0 dan 9, dan hasil hitung 6 sesuai taksiran. Latihan: taksir hasil medan ⟨−1, 2⟩ pada lintasan berpanjang 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat; taksiran hanya dipakai sebagai batas kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan verifikasi Bab 18. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Mixed Line Integral Problems*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir hasil dari panjang lintasan saja tanpa memperhatikan arah medan.</p>

  </details>

  <details>
  <summary><h3>D. Soal lintasan bersegmen dengan medan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani medan berbeda per segmen, lalu menjumlahkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang berganti tiap segmen</li>
    <li>Penjumlahan hasil per segmen</li>
    <li>Contoh dua segmen berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal memakai medan berbeda pada tiap segmen, misalnya medan gaya yang berganti di batas wilayah. Hasilnya dijumlahkan setelah tiap segmen dihitung dengan medannya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan medan tiap segmen, lalu hitung masing-masing, kemudian jumlahkan hasilnya, misalnya dua segmen berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1, 0⟩ pada segmen pertama berpanjang 2 dan medan ⟨0, 1⟩ pada segmen tegak berpanjang 3 memberi 2 + 3 = 5. Latihan: hitung bila medan kedua diganti ⟨0, 2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang berganti di tengah segmen; batas medan selalu berimpit dengan titik segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu medan untuk seluruh lintasan meski medannya berganti.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa hasilnya dengan tiga cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan satuan, tanda, dan besar</li>
    <li>Penyusunan langkah soal gabungan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui satuan, tanda, dan besar. Ketiga pemeriksaan itu menangkap kesalahan yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun langkahnya, lalu hitung, kemudian periksa dengan tiga cara itu, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja medan ⟨y, x⟩ pada ruas dari (0, 0) ke (1, 2) bernilai 2 dan lolos ketiga pemeriksaan. Latihan: selesaikan soal medan ⟨x², y²⟩ pada lintasan bersegmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan tanda sehingga hasil negatif ditulis positif.</p>

  </details>

  <details>
  <summary><h3>F. Soal dengan arah tempuh yang ditentukan sketsa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan arah dari sketsa, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan arah dari panah sketsa</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh sketsa berlawanan arah baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa soal sering menetapkan arah tempuh yang berlawanan dengan arah baku. Arah itu harus dibaca dari panahnya lalu dipakai menyesuaikan tanda hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca arah panahnya, lalu hitung dengan arah baku, kemudian sesuaikan tandanya, misalnya sketsa berlawanan arah baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi baku 2π pada sketsa yang arahnya dibalik menjadi −2π. Latihan: sesuaikan hasil 6 untuk sketsa sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sketsa tiga dimensi; sketsa pada latihan selalu bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panah sketsa sehingga tanda hasilnya berlawanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi pada Medan Gaya dan Medan Kecepatan Fluida</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan fluks permukaan; fluks permukaan ada pada Buku 21 Bab 8 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan integral garis pada dua konteks utama: gaya mekanis dan aliran fluida.</p>

  <details>
  <summary><h3>A. Tafsir integral garis pada medan gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menyebutkan satuannya pada medan gaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sebagai kerja</li>
    <li>Satuan joule</li>
    <li>Contoh gaya dorong pada lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan gaya, integral garis medan dibaca sebagai kerja dengan satuan joule. Tanda hasilnya menyatakan arah kerja relatif terhadap gerak benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali medan sebagai gaya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya gaya dorong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya dorong tetap 5 newton sepanjang 4 meter melakukan kerja 20 joule. Latihan: hitung kerja gaya 3 newton sepanjang 7 meter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan energi kinetik; tafsirannya dibatasi pada kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kerja Bab 2 dan satuan Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penerapan fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa satuan sehingga tafsirnya kabur.</p>

  </details>

  <details>
  <summary><h3>B. Tafsir integral garis pada medan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil, lalu menjelaskan arti sirkulasi pada aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil sebagai sirkulasi aliran</li>
    <li>Tafsir putaran menyeluruh</li>
    <li>Contoh aliran berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan kecepatan, integral garis tertutup dibaca sebagai sirkulasi aliran. Nilainya menyatakan kecenderungan aliran berputar sepanjang kurva itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali medan sebagai kecepatan, lalu hitung sirkulasinya, kemudian tafsirkan hasilnya, misalnya aliran berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan kecepatan ⟨−y, x⟩ pada lingkaran satuan memberi sirkulasi 2π. Latihan: hitung pada lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan sirkulasi dengan vortisitas; hubungan itu ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sirkulasi Bab 8 dan tafsir putaran Buku 23 Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sirkulasi sebagai laju aliran, padahal laju aliran diukur melalui fluks.</p>

  </details>

  <details>
  <summary><h3>C. Perpindahan partikel pada aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perpindahan partikel, lalu menjelaskan artinya pada aliran tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis arus sebagai lintasan partikel</li>
    <li>Integral sepanjang garis arus</li>
    <li>Contoh aliran seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran tetap, partikel mengikuti garis arus sehingga lintasannya ditentukan medan kecepatan. Integral sepanjang garis arus memberi ukuran sepanjang lintasan, dan versi ternormalkan memberi waktu tempuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan garis arusnya, lalu hitung integralnya, kemudian tafsirkan hasilnya, misalnya aliran seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran seragam ⟨2, 0⟩ sepanjang ruas berpanjang 4 memberi hasil 8. Latihan: hitung aliran seragam ⟨3, 1⟩ sepanjang ruas mendatar berpanjang 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran tak tetap; aliran pada contoh selalu tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan seragam Buku 22 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Work and Flow Applications*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil integral langsung sebagai waktu tempuh tanpa menormalkan medan.</p>

  </details>

  <details>
  <summary><h3>D. Kerja dan daya pada medan gaya berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kerja dan daya, lalu menghitung keduanya pada contoh sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja sebagai integral garis</li>
    <li>Daya sebagai kerja per waktu</li>
    <li>Contoh gaya berubah pada lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja dihitung melalui integral garis medan gaya, sedangkan daya adalah kerja per satuan waktu. Keduanya berbeda satuan dan tidak dapat disamakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kerjanya, lalu bagi dengan waktu tempuhnya, kemudian periksa satuannya, misalnya gaya berubah pada lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja 20 joule yang berlangsung 4 sekon memberi daya 5 watt. Latihan: hitung daya bila kerjanya 45 joule dalam 9 sekon.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daya sesaat melalui turunan; contoh memakai daya rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan satuan kerja Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penerapan fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kerja dengan daya karena satuannya mirip.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: aliran berputar dengan sirkulasi nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu membedakannya dari aliran tanpa putaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi nol pada aliran berputar</li>
    <li>Pembedaan dengan aliran lurus</li>
    <li>Contoh aliran kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran yang tampak berputar dapat memberi sirkulasi nol pada kurva tertentu, misalnya kurva berbentuk angka delapan. Keadaan itu berbeda dari aliran lurus yang sirkulasinya nol pada semua kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah putaran alirannya, lalu hitung sirkulasi pada dua kurva, kemudian bandingkan hasilnya, misalnya aliran kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran ⟨−y, x⟩/r² memberi sirkulasi 2π pada lingkaran berpusat dan nol pada kurva angka delapan. Latihan: periksa kurva dua lingkaran terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan lilit; bentuk itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi gaya dan aliran. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aliran tanpa putaran karena satu kurva memberi sirkulasi nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Menghitung Kerja pada Sistem Lintasan Majemuk</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada medan gaya bidang berkomponen polinomial derajat satu dan lintasan majemuk tiga sampai empat bagian.</p>

<p><strong>Catatan:</strong> Bab ini menuntun perhitungan kerja pada lintasan berpotongan beberapa segmen dan lengkung. Spesifikasi kasus: lintasan majemuk dengan satu medan gaya berkomponen polinomial sehingga hasilnya dapat diverifikasi melalui perhitungan per segmen.</p>

  <details>
  <summary><h3>A. Membaca sketsa lintasan majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca sketsa, lalu menyusun daftar segmen beserta arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan titik sudut</li>
    <li>Daftar segmen berarah</li>
    <li>Contoh lintasan tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa lintasan majemuk dibaca dengan mencatat titik sudutnya menurut urutan tempuh. Daftar segmen berarah itu menjadi dasar perhitungan per bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik sudutnya, lalu susun daftar segmen menurut arah tempuh, kemudian tentukan parameterisasi tiap segmen, misalnya lintasan tiga segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan dari (0, 0) ke (2, 0), lalu ke (2, 2), lalu ke (0, 2) memiliki tiga segmen berarah. Latihan: susun daftar segmen untuk lintasan empat titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan segmen lengkung; segmen lengkung diuji pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penilaian Bab 3 dan kurva bersegmen Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah tempuh sehingga urutan titik sudutnya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Memilih parameterisasi tiap segmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameter, lalu menyusun integral tiap segmen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter linear untuk segmen lurus</li>
    <li>Batas parameter yang naik</li>
    <li>Contoh dua segmen tegak lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen lurus paling tepat diparameterisasi secara linear dari titik awal ke titik akhir. Batas parameter yang selalu naik menjaga arah tempuh sesuai sketsa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik awal dan akhir segmen, lalu susun parameter linearnya, kemudian tuliskan integralnya, misalnya dua segmen tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segmen dari (2, 0) ke (2, 2) diparameterisasi r(t) = (2, 2t) dengan 0 ≤ t ≤ 1. Latihan: parameterisasi segmen dari (2, 2) ke (0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang lebih lambat atau lebih cepat; parameter linear dipakai selalu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi Buku 21 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 studi kasus kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai 1 tanpa menyesuaikan panjang segmennya.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung kerja segmen lurus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja tiap segmen, lalu memeriksa tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik dengan turunan tetap</li>
    <li>Pemeriksaan tanda per segmen</li>
    <li>Contoh medan gaya polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada segmen lurus, turunan parameternya tetap sehingga hasil kali titiknya menjadi fungsi linear parameter. Pemeriksaan tanda tiap segmen mencegah kesalahan penjumlahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan medannya, lalu kalikan dengan turunan tetapnya, kemudian integrasikan dan periksa tandanya, misalnya medan gaya polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada segmen dari (0, 0) ke (2, 0) memberi ∫2t dt = 2. Latihan: hitung medan yang sama pada segmen berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang berganti di antara segmen; medan kasus berlaku di seluruh lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Case Study with Composite Paths*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja segmen dengan panjang segmen sebagai pengganti integralnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kerja segmen lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerja busur, lalu menggabungkannya dengan segmen lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi busur lingkaran</li>
    <li>Penggabungan dengan segmen lurus</li>
    <li>Contoh busur seperempat lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen lengkung pada kasus biasanya berupa busur lingkaran berpusat di salah satu titik sudut. Kerjanya dihitung dengan parameter sudut lalu digabungkan dengan segmen lurus lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi busurnya, lalu hitung kerjanya, kemudian jumlahkan dengan segmen sebelumnya, misalnya busur seperempat lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x⟩ pada busur satuan dari (1, 0) ke (0, 1) memberi π/2. Latihan: gabungkan busur itu dengan segmen lurus sebelum dan sesudahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas busur elips; kasus memakai busur lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan sirkulasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas sudut yang berlawanan arah sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dan laporan kerja majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil, lalu menyusun laporan singkat kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi dengan perhitungan per segmen</li>
    <li>Pemeriksaan tanda dan satuan</li>
    <li>Contoh laporan kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kerja majemuk diverifikasi dengan menghitung ulang per segmen dan memeriksa tanda serta satuannya. Laporan kasus memuat daftar segmen, kerja tiap segmen, jumlah, dan verifikasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar segmen, lalu tuliskan kerja tiap segmen, kemudian jumlahkan dan verifikasi hasilnya, misalnya laporan kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat kerja 2, 2, dan 0 pada tiga segmen dengan jumlah 4 yang terverifikasi. Latihan: susun laporan untuk lintasan empat segmen dengan satu busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 studi kasus kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jumlah kerja tanpa daftar segmen sehingga kesalahan tidak terlacak.</p>

  </details>

</details>
