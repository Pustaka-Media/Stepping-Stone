<h1>Gradien, Turunan Berarah, dan Bidang Singgung</h1>

<p><strong>Catatan:</strong> Batas: gradien, turunan berarah, bidang singgung dan normal, serta hampiran linear permukaan; optimasi berbasis gradien menjadi milik Buku 18, medan vektor beserta operasinya menjadi milik Buku 22–23.</p>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menghubungkan turunan parsial dengan arah dan geometri permukaan: gradien beserta modul vektor dasarnya, arah kenaikan tercepat, turunan berarah, kondisi stasioner, bidang singgung permukaan grafik dan implisit, pendekatan linear, vektor normal serta garis normal, perluasan ke tiga peubah, aplikasi medan suhu dan biaya, kesalahan umum, latihan terpadu, jalan menuju optimasi, estimasi nilai beserta galatnya, pemeriksaan dimensi dan tanda, tinjauan terpadu, latihan lintas topik, dan studi kasus permukaan model.</p>

<details>
<summary><h2>Bab 1: Gradien: Definisi, Notasi, dan Pembacaan</h2></summary>

<p><strong>Batas bab:</strong> Seluruh pernyataan dibatasi pada fungsi yang terdiferensialkan; vektor dasar hanya dibahas sebatas perkalian titik, norma, dan vektor arah, sedangkan operasi vektor lanjutan menjadi bahan Buku 22.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan gradien sebagai kumpulan turunan parsial dan melatih membacanya sebagai vektor laju. Modul vektor dasar disertakan lebih dahulu agar perkalian titik dan norma dapat dipakai tanpa prasyarat lain.</p>

  <details>
  <summary><h3>A. Vektor dasar: komponen, norma, dan perkalian titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung norma dan perkalian titik dua vektor bidang, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen vektor sebagai pasangan berurutan</li>
    <li>Norma sebagai akar jumlah kuadrat komponen</li>
    <li>Contoh (3, 4) bernorma 5 dan (3, 4) · (1, 2) = 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma vektor adalah panjangnya, yaitu akar jumlah kuadrat komponennya. Perkalian titik dua vektor adalah jumlah hasil kali komponen seletak, dan hasilnya berupa bilangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kuadratkan tiap komponen lalu jumlahkan untuk norma, lalu kalikan komponen seletak dan jumlahkan untuk perkalian titik, misalnya (3, 4) · (1, 2) = 3 + 8 = 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor (3, 4) bernorma 5 dan (3, 4) · (1, 2) = 11, sedangkan (1, 0) · (0, 1) = 0. Latihan: hitung norma (6, 8) dan perkalian titiknya dengan (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian silang dan proyeksi vektor ruang; keduanya menjadi bahan Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi dasar bagi seluruh bab dan memakai jarak bidang Buku 15 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen sebelum dikuadratkan saat menghitung norma, sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Vektor arah dan vektor satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor satuan dari sebuah arah, lalu memeriksa panjangnya satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor satuan sebagai vektor dibagi normanya</li>
    <li>Arah tanpa memperhatikan panjang</li>
    <li>Contoh (3, 4) menjadi (0,6; 0,8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor satuan adalah vektor yang dibagi normanya sendiri sehingga panjangnya satu. Vektor satuan menyatakan arah saja, tanpa memperhatikan panjang asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung normanya, lalu bagi tiap komponen dengan norma itu, kemudian periksa panjangnya, misalnya (3, 4) menjadi (0,6; 0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor (3, 4) memiliki vektor satuan (0,6; 0,8), dan (−1, 0) memiliki vektor satuan (−1, 0). Latihan: susun vektor satuan dari (6, 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas vektor arah dalam ruang tiga dimensi; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menyiapkan turunan berarah Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 vektor dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi komponen dengan salah satu komponen, bukan dengan norma, sehingga panjangnya tidak satu.</p>

  </details>

  <details>
  <summary><h3>C. Definisi dan notasi gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien sebuah fungsi dua peubah, lalu membacanya sebagai vektor dua komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai pasangan turunan parsial</li>
    <li>Lambang ∇f dan f_x i + f_y j</li>
    <li>Contoh f(x, y) = x² + 3xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi dua peubah adalah vektor yang komponennya kedua turunan parsialnya. Lambangnya ∇f atau f_x i + f_y j, dan hasilnya bergantung pada titik yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsialnya, lalu susun sebagai vektor berurutan, kemudian substitusikan titiknya, misalnya x² + 3xy memberi (2x + 3y, 3x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3xy memiliki ∇f = (2x + 3y, 3x), sehingga di (1, 2) nilainya (8, 3). Latihan: susun ∇f untuk f(x, y) = xy + y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai operator diferensial secara formal; gradien ditulis sebagai vektor biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen sehingga gradien menunjuk arah yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Membaca gradien sebagai vektor laju</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca gradien sebagai vektor laju pada satu titik, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen gradien sebagai laju pada tiap arah</li>
    <li>Tanda komponen sebagai arah kenaikan</li>
    <li>Contoh ∇f = (−2, 5) di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen gradien menyatakan laju perubahan fungsi pada arah sumbu yang bersangkutan. Tanda positif berarti fungsi naik pada arah itu, dan tanda negatif berarti turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca tiap komponennya, lalu tafsirkan tandanya, kemudian simpulkan arah naik dan turunnya, misalnya (−2, 5) berarti turun pada arah x dan naik pada arah y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (−2, 5) di satu titik berarti fungsi turun 2 satuan per satuan x dan naik 5 satuan per satuan y di titik itu. Latihan: tafsirkan ∇f = (4, −1) di sebuah titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pada arah miring; arah itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan tafsir laju Buku 16 Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan gradien sebagai nilai fungsi, padahal gradien adalah vektor laju.</p>

  </details>

  <details>
  <summary><h3>E. Gradien di titik tertentu dan pemeriksaannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien di satu titik, lalu memeriksanya dengan turunan berarah pada arah sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Pemeriksaan dengan turunan parsial di titik itu</li>
    <li>Contoh f(x, y) = x²y di (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien di satu titik diperoleh dengan menurunkan lebih dahulu, lalu memasukkan koordinat titiknya. Pemeriksaannya memakai turunan parsial di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun ∇f, lalu substitusikan titiknya, kemudian bandingkan dengan turunan parsial terpisah, misalnya x²y memberi (12, 4) di (2, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y memiliki ∇f = (2xy, x²), sehingga di (2, 3) nilainya (12, 4) dan f_x(2, 3) = 12. Latihan: hitung ∇f di (1, 2) untuk f(x, y) = xy².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gradien pada titik yang tidak terdiferensialkan; titik seperti itu dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 vektor dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik sebelum menurunkan, sehingga gradiennya menjadi vektor tetap.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: gradien nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gradien nol, lalu menjelaskan arti permukaan yang datar di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai vektor (0, 0)</li>
    <li>Permukaan yang tampak datar di titik itu</li>
    <li>Contoh f(x, y) = x² + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol berarti kedua turunan parsialnya nol di titik itu. Di titik tersebut permukaan tampak datar, tetapi bentuknya belum tentu lembah atau bukit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsialnya, lalu cari titik yang membuat keduanya nol, kemudian simpulkan, misalnya x² + y² memberi gradien nol di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki ∇f = (0, 0) di titik asal dan permukaannya datar di sana. Latihan: cari titik dengan gradien nol pada f(x, y) = x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik dengan gradien nol; penentuan itu menjadi bahan Bab 13 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C sampai E dan menutup rangkaian pengenalan gradien. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik dengan gradien nol sebagai titik terendah, padahal jenisnya belum diketahui.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Gradien sebagai Arah Kenaikan Tercepat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kurva ketinggian yang tegak lurus gradien secara formal; sifat tegak lurus hanya dipakai sebagai pemeriksa gambar.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa gradien menunjuk arah peningkatan nilai fungsi paling curam. Arah maksimum dinyatakan sebagai gradien dibagi normanya, dan pernyataan itu hanya berlaku bila gradiennya tidak nol.</p>

  <details>
  <summary><h3>A. Arah gradien dan arah kenaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kenaikan tercepat dari gradien, lalu menyatakannya sebagai vektor satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai arah kenaikan tercepat</li>
    <li>Vektor satuan gradien sebagai arah tanpa panjang</li>
    <li>Contoh ∇f = (3, 4) memberi arah (0,6; 0,8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah kenaikan tercepat di satu titik adalah arah gradien di titik itu. Karena yang dibutuhkan hanya arah, gradien dibagi normanya agar panjangnya satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu bagi dengan normanya, kemudian tuliskan vektor satuannya, misalnya (3, 4) menjadi (0,6; 0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) memberi arah kenaikan tercepat (0,6; 0,8) dan besar laju kenaikan 5. Latihan: tentukan arah kenaikan tercepat bila ∇f = (6, 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah pada titik dengan gradien nol; titik itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 arah kenaikan tercepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien tanpa dinormalkan sebagai arah, sehingga panjangnya ikut terbawa.</p>

  </details>

  <details>
  <summary><h3>B. Besar laju kenaikan tercepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar laju kenaikan tercepat, lalu membandingkannya dengan laju pada arah sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma gradien sebagai laju terbesar</li>
    <li>Perbandingan dengan laju pada arah x dan y</li>
    <li>Contoh ∇f = (3, 4) memberi laju 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besar laju kenaikan tercepat sama dengan norma gradien. Nilainya tidak pernah lebih kecil daripada laju pada arah sumbu mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu hitung normanya, kemudian bandingkan dengan komponennya, misalnya (3, 4) memberi laju 5 yang lebih besar daripada 3 dan 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) memberi laju tercepat 5, lebih besar daripada laju 3 pada arah x dan 4 pada arah y. Latihan: tentukan laju tercepat bila ∇f = (5, 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pada arah yang membentuk sudut tertentu; arah itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan norma vektor Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai pengganti norma, sehingga lajunya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Arah penurunan tercepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah penurunan tercepat, lalu menjelaskan hubungannya dengan arah kenaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan gradien</li>
    <li>Besar laju penurunan sama dengan norma gradien</li>
    <li>Contoh ∇f = (−2, 1) memberi arah penurunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah penurunan tercepat adalah arah berlawanan gradien, yaitu negatif dari vektor satuannya. Besar laju penurunannya sama dengan norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah kenaikannya, lalu balik tandanya, kemudian tuliskan vektor satuannya, misalnya (3, 4) memberi arah penurunan (−0,6; −0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) memberi arah penurunan tercepat (−0,6; −0,8) dengan laju 5. Latihan: tentukan arah penurunan tercepat bila ∇f = (−1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol; arah itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 arah tercepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik komponen saat membalik tanda, sehingga arahnya tidak lagi berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca gradien pada peta kurva level</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arah gradien pada peta kurva level, lalu menjelaskan mengapa arahnya tegak lurus kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien tegak lurus kurva level</li>
    <li>Arah menuju kurva level bernilai lebih tinggi</li>
    <li>Contoh f(x, y) = x² + y² di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peta kurva level, gradien tegak lurus kurva di titik itu dan menunjuk ke kurva bernilai lebih tinggi. Sifat itu dipakai memeriksa arah gradien secara gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar kurva levelnya, lalu tentukan arah tegak lurusnya, kemudian periksa arah nilainya naik, misalnya x² + y² di (1, 1) memberi arah (2, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki kurva level lingkaran, dan gradien di (1, 1) menunjuk radial keluar menuju nilai lebih besar. Latihan: tentukan arah gradien f(x, y) = x + y di titik mana pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat tegak lurus secara formal; sifat itu dipakai sebagai pemeriksa gambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 arah kenaikan tercepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar gradien sejajar kurva level, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien nol dan arah yang tidak terdefinisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik dengan gradien nol, lalu menjelaskan mengapa arah tercepat tidak terdefinisi di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma gradien nol pada pembagian arah</li>
    <li>Titik datar tanpa arah kenaikan</li>
    <li>Contoh f(x, y) = x² + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila gradiennya nol, pembagian dengan normanya tidak terdefinisi sehingga arah tercepat tidak ada. Di titik itu permukaan datar dan semua arah memberi laju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu periksa normanya, kemudian simpulkan bila normanya nol, misalnya x² + y² di titik asal memberi gradien (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki ∇f = (0, 0) di titik asal, sehingga tidak ada arah kenaikan tercepat di sana. Latihan: periksa gradien f(x, y) = (x − 1)² + y² di titik (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik pelana secara rinci; jenis titik dengan gradien nol dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian arah tercepat. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan norma nol lalu melaporkan arah tertentu, padahal arahnya tidak terdefinisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Turunan Berarah dan Hubungannya dengan Gradien</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan turunan berarah pada arah yang bergantung titik dan tanpa turunan kedua berarah; keduanya di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menghitung laju perubahan sepanjang arah sembarang melalui perkalian titik gradien dengan vektor arah. Vektor arah wajib bersatuan, sehingga rumusnya berbentuk D_u f = ∇f · u dengan norma u sama dengan satu.</p>

  <details>
  <summary><h3>A. Rumus turunan berarah dengan vektor satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah dengan rumus perkalian titik, lalu memeriksa syarat vektor satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk D_u f = ∇f · u</li>
    <li>Syarat norma u sama dengan satu</li>
    <li>Contoh f(x, y) = x² + y² pada arah (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah adalah perkalian titik gradien dengan vektor arah bersatuan. Bila vektor arahnya belum bersatuan, vektor itu dinormalkan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama normalkan vektor arahnya, lalu hitung gradiennya, kemudian kalikan titik keduanya, misalnya x² + y² pada arah (1, 0) di (1, 2) memberi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 2) pada arah (1, 0) memberi D_u f = 2, sedangkan pada arah (0, 1) memberi 4. Latihan: hitung turunan berarah f(x, y) = xy di (1, 2) pada arah (1, 1) setelah dinormalkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi batas hasil bagi; rumus perkalian titik dipakai langsung setelah vektor arah dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai vektor arah yang belum dinormalkan, sehingga lajunya terlipat oleh panjang arah.</p>

  </details>

  <details>
  <summary><h3>B. Menormalkan vektor arah sebelum menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalkan vektor arah, lalu menunjukkan akibatnya bila langkah itu terlewat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan norma vektor arah</li>
    <li>Perbandingan hasil sebelum dan sesudah penormalan</li>
    <li>Contoh arah (3, 4) menjadi (0,6; 0,8)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menormalkan vektor arah berarti membaginya dengan normanya sendiri. Tanpa penormalan, hasil perkalian titik terlipat oleh panjang vektor arah sehingga bukan lagi laju per satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung norma vektor arahnya, lalu bagi komponennya, kemudian hitung turunan berarahnya, misalnya (3, 4) menjadi (0,6; 0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada arah (3, 4), vektor satuannya (0,6; 0,8) sehingga hasilnya lima kali lebih kecil daripada memakai (3, 4) langsung. Latihan: normalkan arah (6, 8) lalu hitung turunan berarah f(x, y) = x + y di (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penormalan pada arah ruang tiga dimensi; caranya sama dan hanya ditambah satu komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan norma vektor Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan jumlah komponen, bukan dengan norma, sehingga vektor arahnya tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>C. Turunan berarah sebagai proyeksi gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca turunan berarah sebagai proyeksi gradien pada arah, lalu menjelaskan nilainya yang terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai turunan berarah sebagai norma gradien kali kosinus sudut</li>
    <li>Batas nilai antara negatif dan positif norma gradien</li>
    <li>Contoh ∇f = (3, 4) pada arah (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah sama dengan norma gradien dikali kosinus sudut antara gradien dan arah. Karena kosinus terbatas antara −1 dan 1, nilainya tidak pernah melampaui norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu tentukan sudut atau kosinusnya, kemudian kalikan, misalnya (3, 4) pada arah (1, 0) memberi 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) pada arah (0,6; 0,8) memberi 5, pada arah (1, 0) memberi 3, dan pada arah berlawanan memberi −5. Latihan: hitung turunan berarah ∇f = (6, 8) pada arah (−0,6; −0,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut secara geometris dengan gambar; kosinus dihitung dari perkalian titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan berarah dapat melebihi norma gradien, padahal batasnya norma itu.</p>

  </details>

  <details>
  <summary><h3>D. Membaca tanda turunan berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda turunan berarah, lalu menyimpulkan arah naik atau turunnya nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif sebagai kenaikan pada arah itu</li>
    <li>Tanda negatif sebagai penurunan</li>
    <li>Contoh D_u f = −3 pada arah (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda turunan berarah menyatakan apakah nilai fungsi naik atau turun ketika bergerak pada arah tersebut. Nilai nol menyatakan nilai fungsi tetap pada arah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilainya, lalu periksa tandanya, kemudian simpulkan, misalnya −3 berarti nilai turun 3 satuan per satuan panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D_u f = −3 pada arah (1, 0) berarti fungsi turun 3 satuan per satuan panjang pada arah itu. Latihan: tafsirkan D_u f = 0 pada arah (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol secara rinci; arah itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda sehingga arah penurunan dilaporkan sebagai kenaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: arah sumbu dan arah berlawanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa turunan berarah pada arah sumbu dan arah berlawanan, lalu membandingkannya dengan turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah (1, 0) yang menghasilkan f_x</li>
    <li>Arah berlawanan yang menghasilkan negatif f_x</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah pada arah (1, 0) sama dengan turunan parsial terhadap x, dan pada arah berlawanan sama dengan negatifnya. Kedua kasus itu menjadi pemeriksa rumus umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan berarah pada arah sumbu, lalu bandingkan dengan turunan parsialnya, kemudian periksa arah berlawanan, misalnya x² + y² memberi 2 dan −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 2) memberi 2 pada arah (1, 0) dan −2 pada arah (−1, 0), sesuai turunan parsial f_x = 2. Latihan: hitung turunan berarah pada arah (0, 1) dan (0, −1) di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah diagonal secara rinci; arah diagonal dihitung dengan rumus yang sama setelah dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan berarah pada arah berlawanan sama nilainya, padahal tandanya berbalik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Turunan Berarah Nol, Gradien Nol, dan Kondisi Stasioner</h2></summary>

<p><strong>Batas bab:</strong> Syarat utama bab ini adalah fungsi terdiferensialkan di titik yang diperiksa; tanpa syarat itu kesimpulannya tidak berlaku, dan jenis titiknya sendiri baru ditentukan pada Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan bahwa turunan berarah nol pada semua arah bersyarat gradien nol, lalu menafsirkan keadaan itu sebagai kandidat puncak, lembah, atau bidang datar. Latihan lawan contoh disertakan agar kesimpulan tidak berlebihan.</p>

  <details>
  <summary><h3>A. Turunan berarah nol pada satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah yang memberi turunan berarah nol, lalu menghubungkannya dengan arah tegak lurus gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tegak lurus gradien</li>
    <li>Turunan berarah nol pada arah itu</li>
    <li>Contoh ∇f = (3, 4) dengan arah (−0,8; 0,6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah bernilai nol pada arah yang tegak lurus gradien. Pada arah itu nilai fungsi tidak berubah sampai turunan kedua mulai berpengaruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu susun vektor tegak lurusnya dengan menukar komponen dan membalik satu tanda, kemudian hitung turunan berarahnya, misalnya (3, 4) memberi arah (−0,8; 0,6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) memberi turunan berarah nol pada arah (−0,8; 0,6), sebagaimana dapat diperiksa dengan perkalian titiknya. Latihan: tentukan arah dengan turunan berarah nol bila ∇f = (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah nol pada gradien nol; keadaan itu dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah sejajar gradien, sehingga turunan berarahnya justru bernilai terbesar.</p>

  </details>

  <details>
  <summary><h3>B. Turunan berarah nol pada semua arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan bahwa turunan berarah nol pada semua arah hanya terjadi bila gradien nol, lalu menuliskannya sebagai syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian titik yang nol untuk semua arah</li>
    <li>Kesimpulan gradien nol</li>
    <li>Contoh ∇f = (0, 0) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila turunan berarah nol untuk setiap arah, maka gradiennya harus nol. Sebaliknya, gradien nol membuat turunan berarah nol pada semua arah sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama misalkan turunan berarah nol untuk arah sumbu, lalu untuk arah lainnya, kemudian simpulkan gradiennya nol, misalnya kedua komponen gradien harus nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki gradien nol di titik asal, sehingga turunan berarahnya nol pada semua arah di sana. Latihan: periksa apakah gradien f(x, y) = x² + y² nol di titik (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bukti aljabar penuh; kesimpulan diperoleh dari arah sumbu dan syarat terdiferensialkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien nol Bab 1 Subbab F. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah dengan laju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gradien nol dari turunan berarah nol pada satu arah saja, padahal arah lain belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi stasioner dan tafsirnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kondisi stasioner sebagai kandidat puncak, lembah, atau bidang datar, lalu menyebutkan keterbatasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai syarat stasioner</li>
    <li>Kandidat puncak, lembah, atau titik pelana</li>
    <li>Contoh f(x, y) = x² + y² dan x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik dengan gradien nol disebut titik stasioner. Titik itu hanya kandidat, karena dapat berupa puncak, lembah, titik pelana, atau bagian bidang yang datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik dengan gradien nol, lalu periksa bentuk permukaan di sekitarnya, kemudian simpulkan jenisnya, misalnya x² + y² memberi lembah dan x² − y² memberi pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² stasioner di titik asal dan berupa lembah, sedangkan x² − y² stasioner di titik asal dan berupa pelana. Latihan: sebutkan titik stasioner f(x, y) = x² + 4y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik secara sistematis; penentuan itu menjadi bahan Bab 13 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan permukaan pelana Bab 9 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 kondisi stasioner.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik stasioner sebagai titik terendah tanpa memeriksa bentuk permukaannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh lawan: gradien nol tetapi bukan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang gradiennya nol di satu titik tetapi titik itu bukan ekstrem, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pelana sebagai lawan contoh</li>
    <li>Permukaan naik pada satu arah dan turun pada arah lain</li>
    <li>Contoh f(x, y) = x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol tidak menjamin titik itu puncak atau lembah. Fungsi x² − y² memiliki gradien nol di titik asal, tetapi permukaannya naik pada arah x dan turun pada arah y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa gradiennya, lalu periksa nilai fungsi pada dua arah, kemudian simpulkan bahwa titik itu bukan ekstrem, misalnya x² − y² memberi 1 dan −1 di sekitar titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki ∇f = (0, 0) di titik asal, tetapi f(1, 0) = 1 dan f(0, 1) = −1 sehingga titik asal bukan ekstrem. Latihan: periksa titik asal pada f(x, y) = xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang memiliki garis titik stasioner; seluruh contoh memiliki satu titik stasioner terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan kedua Buku 16 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik stasioner sebagai ekstrem karena gradiennya nol, tanpa memeriksa arah lain.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien nol di sepanjang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gradien nol di sepanjang garis, lalu menjelaskan arti permukaan yang datar di daerah itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol pada seluruh garis</li>
    <li>Permukaan datar pada satu arah</li>
    <li>Contoh f(x, y) = y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian fungsi memiliki gradien nol di sepanjang garis, bukan hanya di satu titik. Permukaannya datar pada satu arah dan melengkung pada arah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik dengan gradien nol, lalu periksa apakah himpunannya berupa garis, kemudian tafsirkan permukaannya, misalnya y² memberi garis y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = y² memiliki gradien (0, 2y) yang nol di sepanjang garis y = 0, dan permukaannya datar pada arah x. Latihan: cari himpunan gradien nol pada f(x, y) = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi himpunan stasioner yang lebih rumit; pembahasan dibatasi pada titik dan garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian kondisi stasioner. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah dengan laju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan gradien nol selalu satu titik, sehingga garis stasioner terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bidang Singgung Permukaan Grafik dan Persamaannya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan bidang singgung pada permukaan implisit dan tanpa rumus galat; keduanya menjadi bahan Bab 6 dan Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menyusun persamaan bidang singgung permukaan z = f(x, y) dari turunan parsial di titik singgung. Bidang itu dipakai sebagai pengganti permukaan di sekitar titik kerja.</p>

  <details>
  <summary><h3>A. Persamaan bidang singgung dari turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan bidang singgung permukaan grafik, lalu memeriksanya dengan titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk z = f(a, b) + f_x (x − a) + f_y (y − b)</li>
    <li>Pemeriksaan dengan titik singgung</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan z = f(x, y) di titik (a, b) memiliki persamaan z sama dengan nilai fungsi ditambah kedua turunan parsial dikali selisih koordinatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsi dan kedua turunan parsial di titik itu, lalu susun persamaannya, kemudian periksa dengan titik singgungnya, misalnya x² + y² di (1, 2) memberi z = 2x + 4y − 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 2) memiliki bidang singgung z = 2x + 4y − 5, yang di (1, 2) bernilai 5. Latihan: susun bidang singgung f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di titik yang tidak terdiferensialkan; titik seperti itu dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 3 dan permukaan grafik Bab 5 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan nilai fungsi pada ruas kanan, sehingga bidangnya bergeser ke titik asal.</p>

  </details>

  <details>
  <summary><h3>B. Membaca kemiringan bidang singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kemiringan bidang singgung pada dua arah, lalu menghubungkannya dengan turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan pada arah x dan y</li>
    <li>Kesamaan kemiringan dengan turunan parsial</li>
    <li>Contoh bidang z = 2x + 4y − 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan bidang singgung pada arah x sama dengan turunan parsial terhadap x di titik itu, dan pada arah y sama dengan turunan parsial terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca koefisien x dan y pada persamaan bidang, lalu bandingkan dengan turunan parsialnya, kemudian simpulkan, misalnya koefisien 2 dan 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 2x + 4y − 5 memiliki kemiringan 2 pada arah x dan 4 pada arah y, sesuai turunan parsial f di (1, 2). Latihan: baca kemiringan bidang singgung f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah kemiringan miring; arah itu dihitung dengan turunan berarah Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan berarah Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 bidang singgung grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kemiringan dari konstanta ruas kanan, padahal konstanta itu hanya menggeser bidang.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan bidang singgung dengan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai bidang singgung dengan nilai permukaan di sekitar titik, lalu menjelaskan arah penyimpangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan nilai di titik singgung</li>
    <li>Penyimpangan yang membesar menjauh dari titik</li>
    <li>Contoh f(x, y) = x² + y² di sekitar (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung berimpit dengan permukaan di titik singgung dan menyimpang semakin jauh di titik lain. Pada permukaan yang melengkung ke atas, bidang singgungnya berada di bawah permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu titik di dekat titik singgung, lalu bandingkan nilai bidang dan nilai permukaan, kemudian jelaskan arah penyimpangannya, misalnya x² + y² memberi bidang di bawah permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di sekitar (1, 2) bernilai 5 di titik singgung, sedangkan bidang singgungnya bernilai 4,8 di (1,1; 1,9). Latihan: bandingkan nilai bidang singgung dan permukaan xy di (2,1; 3,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat secara terukur; ukuran galat menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Buku 16 Bab 7. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 bidang singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bidang singgung berimpit dengan permukaan di semua titik, padahal hanya di titik singgung.</p>

  </details>

  <details>
  <summary><h3>D. Bidang singgung pada permukaan datar dan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung pada permukaan datar dan pada belahan bola, lalu membedakan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung bidang datar sebagai bidang itu sendiri</li>
    <li>Bidang singgung belahan bola yang miring</li>
    <li>Contoh z = 3x + 2y dan z = √(9 − x² − y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan datar, bidang singgungnya berimpit dengan permukaan itu sendiri. Pada belahan bola, bidang singgungnya miring dan hanya menyentuh di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik singgungnya, lalu hitung turunan parsialnya, kemudian susun persamaannya, misalnya belahan bola di (0, 0) memberi bidang mendatar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = √(9 − x² − y²) di titik (0, 0, 3) memiliki bidang singgung z = 3 yang mendatar. Latihan: susun bidang singgung z = 3x + 2y di (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di tepi belahan bola; di tepi itu turunan parsialnya tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bola Bab 2 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung belahan bola sebagai bidang mendatar di setiap titik, padahal kemiringannya berubah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bidang singgung tegak dan tidak ada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan bidang singgung tegak atau tidak ada, lalu menjelaskan sebabnya dari turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial yang membesar tanpa batas</li>
    <li>Permukaan yang tidak dapat ditulis sebagai grafik di titik itu</li>
    <li>Contoh z = √(9 − x² − y²) di tepi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung tegak muncul bila kemiringannya membesar tanpa batas, dan bidang singgung tidak ada bila turunannya tidak terdefinisi. Kedua keadaan itu terjadi di tepi atau sudut permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa turunan parsialnya di titik itu, lalu periksa apakah nilainya berhingga, kemudian simpulkan, misalnya tepi belahan bola memberi turunan tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = √(9 − x² − y²) memiliki kemiringan yang membesar tanpa batas di tepi x² + y² = 9, sehingga bidang singgungnya tegak. Latihan: periksa bidang singgung z = √x di titik (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bentuk implisit untuk menangani titik tegak; bentuk itu menjadi bahan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung grafik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 bidang singgung grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa rumus bidang singgung pada titik dengan turunan tak hingga, sehingga hasilnya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bidang Singgung pada Permukaan Implisit</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan klasifikasi titik singular dan tanpa bidang singgung orde dua; keduanya di luar cakupan bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperoleh bidang singgung permukaan F(x, y, z) = 0 memakai tiga turunan parsialnya. Rumus gradien ruang hanya menjamin bidang singgung bila gradiennya tidak nol, karena pada titik itu permukaan dapat singular.</p>

  <details>
  <summary><h3>A. Gradien ruang dari permukaan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien ruang dari permukaan implisit, lalu menghitungnya di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen turunan parsial F</li>
    <li>Penulisan F sebagai selisih fungsi dan konstanta</li>
    <li>Contoh bola x² + y² + z² = 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien ruang permukaan implisit berkomponen F_x, F_y, dan F_z. Permukaan ditulis lebih dahulu sebagai F = 0 agar ketiga komponennya terbaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis F = 0, lalu hitung ketiga turunan parsialnya, kemudian susun vektornya, misalnya bola memberi (2x, 2y, 2z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + y² + z² = 9 memiliki gradien ruang (2x, 2y, 2z), sehingga di (1, 2, 2) nilainya (2, 4, 4). Latihan: susun gradien ruang permukaan x y z = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat ditulis sebagai F = 0 di sekitar titik; bentuk itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 12 dan bola Bab 2 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta ruas kanan sebagai komponen gradien, padahal konstanta tidak menurunkan apa pun.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan bidang singgung dari gradien ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan bidang singgung implisit, lalu memeriksanya dengan tiga titik koordinat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk F_x (x − a) + F_y (y − b) + F_z (z − c) = 0</li>
    <li>Pemeriksaan dengan tiga titik potong</li>
    <li>Contoh bola x² + y² + z² = 9 di (1, 2, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan implisit memakai gradien ruang sebagai koefisien dan selisih koordinat titik singgung. Pemeriksaannya dilakukan dengan titik potong sumbu yang mudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien ruangnya di titik singgung, lalu susun persamaannya, kemudian periksa titik potongnya, misalnya bola di (1, 2, 2) memberi x + 2y + 2z = 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + y² + z² = 9 di titik (1, 2, 2) memiliki bidang singgung x + 2y + 2z = 9. Latihan: susun bidang singgung permukaan yang sama di (3, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di titik dengan gradien nol; titik itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bidang datar Bab 13 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 permukaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan dengan tanda sama dengan nilai fungsi, padahal bidang singgung implisit memakai nol.</p>

  </details>

  <details>
  <summary><h3>C. Bidang singgung bola dan pemeriksaan jari-jari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung bola, lalu memeriksa jarak pusat ke bidang itu sama dengan jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung bola di satu titik</li>
    <li>Jarak pusat ke bidang singgung sama dengan jari-jari</li>
    <li>Contoh bola berjari-jari 3 di (1, 2, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung bola berjarak sama dengan jari-jari dari pusat bola. Sifat itu menjadi pemeriksa kuat atas hasil bidang singgung yang disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun bidang singgungnya, lalu hitung jarak pusat ke bidang itu, kemudian bandingkan dengan jari-jarinya, misalnya x + 2y + 2z = 9 berjarak 3 dari titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang singgung x + 2y + 2z = 9 pada bola x² + y² + z² = 9 berjarak 3 dari pusat, sama dengan jari-jari bolanya. Latihan: periksa bidang singgung bola berjari-jari 5 di titik (3, 4, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung pada elipsoid selain sebagai contoh rumus; pemeriksaan jari-jari hanya berlaku pada bola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 bidang singgung F = 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bidang singgung benar tanpa memeriksa jaraknya, sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Bidang singgung silinder dan kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung silinder dan kerucut, lalu membedakan bentuknya dari bidang singgung bola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung silinder yang sejajar sumbunya</li>
    <li>Bidang singgung kerucut yang miring</li>
    <li>Contoh x² + z² = 9 dan z² = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung silinder memuat arah panjang silindernya, sedangkan bidang singgung kerucut miring mengikuti kemiringan permukaannya. Keduanya disusun dengan rumus gradien ruang yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis permukaannya sebagai F = 0, lalu hitung gradien ruangnya di titik itu, kemudian susun bidangnya, misalnya silinder x² + z² = 9 di (3, 0, 0) memberi x = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder x² + z² = 9 di titik (3, 0, 0) memiliki bidang singgung x = 3 yang sejajar sumbu y. Latihan: susun bidang singgung kerucut z² = x² + y² di (0, 3, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di puncak kerucut; di puncak itu gradien ruangnya nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai silinder Bab 7 dan kerucut Bab 8 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 bidang singgung implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung silinder sebagai bidang miring, padahal bidangnya sejajar sumbu panjang silinder.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien ruang nol dan permukaan singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik dengan gradien ruang nol, lalu menjelaskan mengapa bidang singgungnya tidak terjamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang nol pada titik singular</li>
    <li>Bidang singgung yang tidak dapat ditentukan</li>
    <li>Contoh kerucut di puncaknya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik dengan gradien ruang nol, rumus bidang singgung tidak memberi bidang yang terjamin. Titik seperti itu disebut singular, dan bentuk permukaan di sekitarnya perlu diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien ruangnya, lalu cari titik yang membuatnya nol, kemudian periksa bentuk permukaannya, misalnya kerucut memberi puncak di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut z² = x² + y² memiliki gradien ruang nol di titik asal, sehingga bidang singgungnya tidak terjamin di sana. Latihan: periksa gradien ruang silinder x² + z² = 9 di (0, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengklasifikasikan jenis singularitas; klasifikasi itu memerlukan turunan orde dua ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung implisit. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 permukaan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus bidang singgung pada titik singular, sehingga diperoleh persamaan yang tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendekatan Linear Permukaan dan Perkiraan Nilai</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan sisa orde dua dan tanpa taksiran galat terukur; keduanya menjadi bahan Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini memakai bidang singgung sebagai alat memperkirakan nilai fungsi di sekitar titik kerja. Linearisasi permukaan karena itu menjadi dasar seluruh perkiraan nilai pada bab ini.</p>

  <details>
  <summary><h3>A. Linearisasi permukaan di titik kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun linearisasi permukaan di satu titik kerja, lalu menuliskannya sebagai fungsi dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk L(x, y) sebagai bidang singgung</li>
    <li>Titik kerja sebagai pusat linearisasi</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi permukaan adalah fungsi linear yang berimpit dengan bidang singgung di titik kerja. Fungsinya dipakai menghitung nilai pendekatan tanpa mengevaluasi rumus aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik kerjanya, lalu hitung nilai dan kedua turunan parsialnya, kemudian susun fungsi linearnya, misalnya x² + y² di (1, 2) memberi L = 2x + 4y − 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di titik kerja (1, 2) memiliki linearisasi L(x, y) = 2x + 4y − 5. Latihan: susun linearisasi f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas linearisasi pada titik dengan turunan tak hingga; titik itu dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan pendekatan linear Buku 16 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 linearisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan linearisasi tanpa nilai fungsi, sehingga hasilnya bukan bidang singgung.</p>

  </details>

  <details>
  <summary><h3>B. Memperkirakan nilai dengan linearisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan nilai fungsi dengan linearisasi, lalu membandingkannya dengan nilai sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik dekat ke fungsi linear</li>
    <li>Perbandingan dengan nilai sebenarnya</li>
    <li>Contoh f(x, y) = x² + y² di (1,1; 1,9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pendekatan diperoleh dengan memasukkan titik dekat ke fungsi linearisasi. Selisihnya terhadap nilai sebenarnya mengecil bila titiknya makin dekat ke titik kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun linearisasinya, lalu masukkan titik dekatnya, kemudian bandingkan dengan nilai sebenarnya, misalnya x² + y² di (1,1; 1,9) memberi 4,8 dan sebenarnya 4,82.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² diperkirakan bernilai 4,8 di (1,1; 1,9) dengan linearisasi, sedangkan nilai sebenarnya 4,82. Latihan: perkirakan nilai xy di (2,1; 3,1) dengan linearisasi di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja yang paling tepat; titik kerja selalu diberikan pada soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai linearisasi di titik kerja yang jauh dari titik perkiraan, sehingga selisihnya besar.</p>

  </details>

  <details>
  <summary><h3>C. Membaca linearisasi sebagai perkiraan perubahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca linearisasi sebagai perkiraan perubahan nilai, lalu menghubungkannya dengan diferensial total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan nilai sebagai jumlah dua suku</li>
    <li>Kesetaraan dengan diferensial total</li>
    <li>Contoh perubahan f(x, y) = x² + y² dari (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai yang diperkirakan linearisasi sama dengan diferensial total di titik kerja. Kedua cara itu memakai turunan parsial sebagai koefisien perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung linearisasinya, lalu kurangkan nilai di titik kerja, kemudian bandingkan dengan diferensial total, misalnya x² + y² memberi 2Δx + 4Δy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dari (1, 2) berubah dengan perkiraan 2Δx + 4Δy, sama dengan diferensial totalnya. Latihan: tentukan perkiraan perubahan xy dari (2, 3) dengan Δx = 0,1 dan Δy = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan besar; bentuk itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 perkiraan nilai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku kuadrat pada perkiraan, padahal linearisasi hanya memuat suku linear.</p>

  </details>

  <details>
  <summary><h3>D. Memilih titik kerja yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik kerja yang membuat perhitungan mudah, lalu memeriksa ketepatan perkiraannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kerja dengan nilai mudah dihitung</li>
    <li>Kedekatan titik kerja ke titik sasaran</li>
    <li>Contoh perkiraan √(4,02) lewat f(x, y) dua peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kerja dipilih agar nilainya mudah dihitung dan tetap dekat dengan titik sasaran. Kedua syarat itu menjaga perkiraan tetap sederhana sekaligus cukup tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik sasaran, lalu pilih titik kerja terdekat dengan nilai mudah, kemudian susun linearisasinya, misalnya 4 sebagai titik kerja untuk 4,02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperkirakan nilai di (2,02; 2,98) lebih baik memakai titik kerja (2, 3) daripada (0, 0). Latihan: pilih titik kerja untuk memperkirakan nilai f(x, y) = x²y di (3,01; 1,98).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja secara optimasi; pemilihan dilakukan dengan pemeriksaan kedekatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemeriksaan taksiran Buku 16 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 linearisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik kerja yang jauh agar angkanya bulat, sehingga perkiraannya menyimpang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perkiraan yang menyimpang jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan perkiraan linear menyimpang jauh, lalu menjelaskan sebabnya dari kelengkungan permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan besar pada permukaan yang melengkung kuat</li>
    <li>Pengaruh jarak titik sasaran dari titik kerja</li>
    <li>Contoh f(x, y) = x² + y² dari (1, 2) ke (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan linear menyimpang jauh bila titik sasaran berjauhan dari titik kerja atau permukaannya melengkung kuat. Pada keadaan itu nilai sebenarnya berbeda jauh dari nilai linearisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perkiraannya, lalu hitung nilai sebenarnya, kemudian bandingkan selisihnya, misalnya x² + y² dari (1, 2) ke (3, 4) menyimpang 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dari titik kerja (1, 2) ke titik (3, 4) diperkirakan 17 dan sebenarnya 25, sehingga menyimpang 8. Latihan: bandingkan perkiraan dan nilai sebenarnya untuk xy dari (2, 3) ke (4, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat terukur; batas itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian pendekatan linear. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perkiraan linear untuk titik yang jauh tanpa memeriksa penyimpangannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Vektor Normal Permukaan dan Garis Normal Tegak</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kelengkungan permukaan dan tanpa garis normal pada titik singular; keduanya di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membentuk vektor normal dari turunan parsial, lalu menuliskan garis normal yang tegak lurus permukaan. Bentuk vektor normal ini dibatasi pada permukaan nonsingular tempat gradien ruang tidak nol.</p>

  <details>
  <summary><h3>A. Vektor normal permukaan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal permukaan grafik, lalu memeriksanya tegak lurus bidang singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (−f_x, −f_y, 1) sebagai vektor normal</li>
    <li>Pemeriksaan tegak lurus dengan bidang singgung</li>
    <li>Contoh z = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan z = f(x, y) memiliki komponen (−f_x, −f_y, 1) atau kelipatannya. Vektor itu tegak lurus bidang singgung di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsialnya, lalu susun vektornya, kemudian periksa dengan perkalian titik terhadap arah bidang, misalnya x² + y² di (1, 2) memberi (−2, −4, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + y² di (1, 2) memiliki normal (−2, −4, 1), yang tegak lurus arah (1, 0, 2) pada bidang singgung. Latihan: susun normal permukaan z = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tanda normal; kedua arah normal sama-sama sah karena hanya arahnya yang dibutuhkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan vektor dasar Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 garis normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen normal sehingga arahnya tidak lagi tegak lurus permukaan.</p>

  </details>

  <details>
  <summary><h3>B. Vektor normal permukaan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal permukaan implisit, lalu memeriksanya dengan bidang singgungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang sebagai vektor normal</li>
    <li>Pemeriksaan dengan persamaan bidang singgung</li>
    <li>Contoh bola x² + y² + z² = 9 di (1, 2, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan implisit, gradien ruang langsung menjadi vektor normalnya. Komponennya sama dengan koefisien bidang singgung di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis F = 0, lalu hitung gradien ruangnya, kemudian bandingkan dengan koefisien bidang singgung, misalnya bola di (1, 2, 2) memberi (2, 4, 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola x² + y² + z² = 9 di (1, 2, 2) memiliki normal (2, 4, 4), yang sebanding dengan koefisien bidang singgung x + 2y + 2z = 9. Latihan: susun normal permukaan x y z = 6 di (1, 2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal permukaan di titik singular; titik itu dibahas pada Bab 6 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien ruang Bab 6 dan bidang singgung implisit Bab 6 Subbab B. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 vektor normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai F sebagai komponen normal, padahal komponennya turunan parsial F.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan persamaan garis normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan garis normal permukaan, lalu memeriksanya melalui titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis normal melalui titik singgung dengan arah normal</li>
    <li>Pemeriksaan dengan substitusi titik</li>
    <li>Contoh bola x² + y² + z² = 9 di (1, 2, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis normal adalah garis yang melalui titik singgung dengan arah vektor normal permukaan. Persamaannya ditulis sebagai perbandingan selisih koordinat terhadap komponen normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung vektor normalnya, lalu susun perbandingan koordinatnya, kemudian periksa titik singgungnya, misalnya (1, 2, 2) dengan normal (1, 2, 2) memberi garis radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis normal bola x² + y² + z² = 9 di (1, 2, 2) berarah (1, 2, 2) sehingga melalui pusat bola. Latihan: tuliskan garis normal permukaan z = x² + y² di (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bentuk parameter garis normal; persamaan ditulis sebagai perbandingan selisih koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta garis dalam ruang Bab 13 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 normal permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan garis normal dengan arah bidang singgung, sehingga garisnya terletak pada bidang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jarak titik ke permukaan sepanjang garis normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak sebuah titik ke permukaan sepanjang garis normal, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak sepanjang garis normal</li>
    <li>Penggunaan jarak titik ke bidang singgung sebagai pendekatan</li>
    <li>Contoh bola berjari-jari 3 dan titik (2, 2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak sepanjang garis normal dari sebuah titik ke permukaan didekati oleh jarak titik itu ke bidang singgung. Pendekatan itu makin tepat bila titiknya makin dekat ke permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun bidang singgungnya, lalu hitung jarak titik ke bidang itu, kemudian tafsirkan hasilnya, misalnya titik di dalam bola memberi jarak positif ke bidang singgung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (2, 2, 1) ke bidang singgung bola x² + y² + z² = 9 di (1, 2, 2) adalah 1/3. Latihan: hitung jarak titik (0, 0, 0) ke bidang singgung bola yang sama di (3, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung jarak sesungguhnya ke permukaan lengkung; jarak itu memerlukan optimasi pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 garis normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jarak ke bidang singgung sebagai jarak ke permukaan untuk titik yang jauh, padahal keduanya berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: normal nol pada permukaan singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik dengan vektor normal nol, lalu menjelaskan akibatnya bagi garis normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang nol pada titik singular</li>
    <li>Garis normal yang tidak terdefinisi</li>
    <li>Contoh kerucut di puncaknya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan implisit sama dengan gradien ruangnya. Bila gradien itu nol, vektor normalnya nol dan garis normal tidak terdefinisi di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien ruangnya, lalu cari titik yang membuatnya nol, kemudian simpulkan, misalnya kerucut memberi puncak di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut z² = x² + y² memiliki gradien ruang nol di titik asal, sehingga garis normalnya tidak terdefinisi di sana. Latihan: periksa normal silinder x² + z² = 9 di (0, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal sepihak di titik singular; pembahasan dibatasi pada pernyataan tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian normal permukaan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 vektor normal.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan normal nol lalu melaporkan garis normal tertentu, padahal arahnya tidak terdefinisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Turunan Berarah pada Fungsi Tiga Peubah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan permukaan level tegak lurus gradien secara formal dan tanpa turunan berarah orde dua; keduanya di luar cakupan bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperluas konsep turunan berarah ke ruang tiga dimensi dengan gradien tiga komponen. Vektor arah ruang dinormalkan lebih dahulu, lalu lajunya dihitung dengan perkalian titik.</p>

  <details>
  <summary><h3>A. Gradien tiga komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien fungsi tiga peubah, lalu menghitungnya di satu titik ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen turunan parsial</li>
    <li>Substitusi titik ruang</li>
    <li>Contoh f(x, y, z) = x² + y² + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi tiga peubah memiliki tiga komponen, yaitu turunan parsial terhadap x, y, dan z. Nilainya bergantung pada titik ruang yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ketiga turunan parsialnya, lalu susun vektornya, kemudian substitusikan titiknya, misalnya x² + y² + z² di (1, 2, 2) memberi (2, 4, 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² memiliki ∇f = (2x, 2y, 2z), sehingga di (1, 2, 2) nilainya (2, 4, 4). Latihan: hitung ∇f dari x y z di (1, 2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan vektor gradien secara menyeluruh; medan itu menjadi bahan Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan parsial Buku 16 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya dua komponen gradien ruang, sehingga arahnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Turunan berarah ruang dengan vektor arah bersatuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah fungsi tiga peubah, lalu memeriksa syarat vektor satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penormalan vektor arah ruang</li>
    <li>Perkalian titik dengan gradien tiga komponen</li>
    <li>Contoh arah (2, 1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah fungsi tiga peubah dihitung dengan perkalian titik gradien tiga komponen dan vektor arah bersatuan. Vektor arah ruang dinormalkan dengan cara yang sama seperti vektor bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama normalkan vektor arahnya, lalu hitung gradiennya, kemudian kalikan titik keduanya, misalnya (2, 1, 2) menjadi (2/3, 1/3, 2/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y, z) = x² + y² + z² di (1, 2, 2) dengan arah (2/3, 1/3, 2/3) turunan berarahnya 6. Latihan: hitung turunan berarah f = x y z di (1, 2, 3) pada arah (1, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan berarah Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 gradien tiga komponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalkan vektor arah dengan menjumlahkan komponennya, sehingga vektornya tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>C. Arah tercepat pada ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kenaikan tercepat fungsi tiga peubah, lalu menyebutkan besar lajunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah gradien tiga komponen</li>
    <li>Besar laju sebagai norma gradien</li>
    <li>Contoh ∇f = (2, 4, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang, arah kenaikan tercepat tetap ditentukan oleh gradien, dan besar lajunya adalah norma gradien tiga komponen itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu normalkan untuk arahnya, kemudian hitung normanya untuk laju, misalnya (2, 4, 4) memberi laju 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (2, 4, 4) memberi arah tercepat (1/3, 2/3, 2/3) dengan laju 6. Latihan: tentukan arah dan laju tercepat bila ∇f = (1, 2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik dengan gradien nol; keadaan itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 turunan berarah ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai pengganti norma tiga komponen.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan berarah pada medan suhu ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca turunan berarah pada medan suhu ruang, lalu menyimpulkan arah pendinginan pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi tiga posisi</li>
    <li>Arah penurunan suhu tercepat</li>
    <li>Contoh T(x, y, z) = 100 − x² − 2y² − z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan suhu ruang, turunan berarah menyatakan laju perubahan suhu pada arah tertentu. Arah penurunan suhu tercepat berlawanan dengan gradien suhunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien suhunya, lalu tentukan arah berlawanannya, kemudian tafsirkan lajunya, misalnya T = 100 − x² − 2y² − z² di (1, 1, 1) memberi (−2, −4, −2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y, z) = 100 − x² − 2y² − z² di (1, 1, 1) memiliki ∇T = (−2, −4, −2), sehingga pendinginan tercepat berada pada arah (2, 4, 2). Latihan: tentukan arah pendinginan tercepat di (2, 0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas dan persamaan kalor; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan aplikasi Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah perpindahan suhu sama dengan arah gradien, padahal panas bergerak berlawanan gradien.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: arah pada sumbu ruang dan gradien nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa turunan berarah pada arah sumbu ruang dan pada gradien nol, lalu menyimpulkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah sumbu yang menghasilkan turunan parsial</li>
    <li>Gradien nol yang membuat semua arah nol</li>
    <li>Contoh f(x, y, z) = x y z di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah pada arah sumbu ruang sama dengan turunan parsial yang bersangkutan. Bila gradiennya nol, turunan berarahnya nol pada semua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah sumbunya, lalu periksa gradiennya, kemudian simpulkan, misalnya x y z di titik asal memberi gradien nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x y z memiliki gradien nol di titik asal, sehingga turunan berarahnya nol pada semua arah di sana. Latihan: hitung turunan berarah x y z di (1, 2, 3) pada arah (0, 0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan sudut khusus secara rinci; seluruh arah dihitung dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah ruang. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 gradien tiga komponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan berarah nol pada satu arah berarti gradien nol, padahal arah lain belum diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Turunan Berarah dalam Fisika dan Ekonomi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan persamaan medan fisika dan tanpa optimasi berkendala; kedua hal itu di luar cakupan bab ini.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan turunan berarah pada medan suhu, medan potensial, dan fungsi biaya bermasukan banyak. Setiap kasus dibaca sebagai rumus, diturunkan pada arah yang diminta, lalu ditafsirkan dengan satuannya.</p>

  <details>
  <summary><h3>A. Medan suhu dan arah perubahan tercepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah perubahan suhu tercepat pada pelat, lalu menafsirkan lajunya dengan satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi dua posisi</li>
    <li>Arah perubahan tercepat sebagai gradien</li>
    <li>Contoh T(x, y) = 100 − x² − 4y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan suhu, arah perubahan tercepat ditentukan oleh gradien suhunya. Besar lajunya adalah norma gradien itu, dan satuannya derajat per satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun gradien suhunya, lalu tentukan arahnya, kemudian hitung normanya, misalnya T = 100 − x² − 4y² di (1, 1) memberi (−2, −8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − x² − 4y² di (1, 1) memiliki ∇T = (−2, −8), sehingga suhu turun tercepat pada arah (−0,24; −0,97). Latihan: tentukan arah penurunan suhu tercepat di (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas dan konduksi; seluruh kasus dibatasi pada pembacaan gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 aplikasi turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah gradien sebagai arah panas mengalir, padahal panas mengalir berlawanan gradien.</p>

  </details>

  <details>
  <summary><h3>B. Medan potensial dan gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca medan potensial melalui gradiennya, lalu menyimpulkan arah gaya yang bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial sebagai fungsi tiga posisi</li>
    <li>Arah gaya berlawanan gradien potensial</li>
    <li>Contoh V(x, y, z) = x² + y² + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan potensial memberi arah gaya melalui gradiennya, dengan gaya bergerak berlawanan arah gradien potensial. Pembacaan itu memakai gradien tiga komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien potensialnya, lalu balik tandanya untuk arah gaya, kemudian tafsirkan, misalnya V = x² + y² + z² memberi gaya menuju titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V(x, y, z) = x² + y² + z² memiliki ∇V = (2x, 2y, 2z), sehingga gaya berarah menuju titik asal. Latihan: tentukan arah gaya pada V = x² + 4y² + z² di (1, 1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hukum Newton dan energi mekanik; tafsir dibatasi pada arah gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien tiga komponen Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 aplikasi gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut gaya searah gradien potensial, sehingga arahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi biaya bermasukan banyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah fungsi biaya bermasukan banyak, lalu menafsirkan hasilnya sebagai laju biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya sebagai fungsi beberapa masukan</li>
    <li>Arah perubahan masukan yang diberikan</li>
    <li>Contoh C(x, y) = 4x + 6y + 0,5xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi biaya bermasukan banyak dihitung turunan berarahnya pada arah perubahan masukan yang diberikan. Hasilnya menyatakan laju biaya per satuan panjang perubahan masukan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien biayanya, lalu normalkan arah perubahannya, kemudian kalikan titik keduanya, misalnya C = 4x + 6y + 0,5xy di (20, 10) memberi (9, 16).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 4x + 6y + 0,5xy di (20, 10) memiliki gradien (9, 16), sehingga pada arah (0,6; 0,8) laju biayanya 18,2. Latihan: hitung laju biaya pada arah (1, 0) di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan arah yang paling murah; pemilihan itu memerlukan optimasi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir laju Buku 16 Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 aplikasi turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua komponen gradien tanpa menormalkan arah, sehingga lajunya tidak sesuai arah.</p>

  </details>

  <details>
  <summary><h3>D. Arah perubahan dengan laju nol pada model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah perubahan yang membuat laju model nol, lalu menafsirkannya sebagai arah tanpa perubahan biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tegak lurus gradien</li>
    <li>Tafsir laju nol pada model biaya</li>
    <li>Contoh C(x, y) = 4x + 6y + 0,5xy di (20, 10)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah dengan laju nol adalah arah tegak lurus gradien model. Pada model biaya, arah itu menyatakan pergeseran masukan yang tidak mengubah biaya secara lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien modelnya, lalu susun vektor tegak lurusnya, kemudian periksa lajunya, misalnya (9, 16) memberi arah (0,87; −0,49).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), arah (16, −9) yang dinormalkan memberi laju biaya nol. Latihan: tentukan arah laju nol pada C(x, y) = 3x + 5y di titik mana pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah nol pada seluruh domain; hasil itu hanya berlaku lokal di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan berarah nol Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 aplikasi turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan laju nol berlaku untuk semua titik, padahal arahnya bergantung titik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: model yang tidak dapat diturunkan di satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali model yang tidak dapat diturunkan di satu titik, lalu memilih cara membaca yang tetap sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut tajam pada model biaya bertingkat</li>
    <li>Pembacaan pada titik di sekitar sudut</li>
    <li>Contoh biaya dengan potongan harga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian model memiliki sudut tajam akibat potongan harga atau batas kapasitas. Di titik sudut itu gradiennya tidak terdefinisi, sehingga pembacaan dilakukan pada titik di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah modelnya mulus di titik itu, lalu pilih titik di sekitarnya bila tidak, kemudian tafsirkan hasilnya, misalnya potongan harga menimbulkan sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya dengan potongan harga di atas 100 unit memiliki sudut tajam di 100 unit, sehingga lajunya dibaca terpisah di 99 dan 101 unit. Latihan: sebutkan dua titik baca untuk model dengan batas kapasitas 50 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sepihak secara formal; pembacaan dilakukan pada titik di kedua sisi sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi turunan berarah. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 aplikasi gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menghitung gradien di titik sudut, sehingga hasilnya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Gradien, Turunan Berarah, dan Bidang Singgung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kekeliruan pada optimasi dan medan vektor; keduanya dibahas pada Buku 18 dan Buku 21.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada gradien, turunan berarah, dan bidang singgung. Setiap kekeliruan disertai pemeriksa sederhana agar dapat ditemukan sebelum jawaban dikumpulkan.</p>

  <details>
  <summary><h3>A. Vektor arah yang belum dinormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan vektor arah yang belum dinormalkan, lalu memperbaikinya dengan membagi normanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil yang terlipat panjang vektor arah</li>
    <li>Perbandingan dengan laju pada arah satuan</li>
    <li>Contoh arah (3, 4) yang dilaporkan laju 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah yang dihitung dengan vektor arah belum bersatuan akan terlipat oleh panjang vektor itu. Pemeriksaannya dilakukan dengan membandingkan hasil terhadap laju pada arah satuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa norma vektor arahnya, lalu bagi hasilnya bila normanya bukan satu, kemudian bandingkan dengan batas norma gradien, misalnya (3, 4) memberi pembagi 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∇f = (1, 2) dan arah (3, 4), hasil 11 harus dibagi 5 sehingga laju sebenarnya 2,2. Latihan: perbaiki hasil 26 pada ∇f = (2, 2) dan arah (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penormalan pada arah ruang; caranya sama dengan satu komponen tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 kekeliruan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil dengan jumlah komponen arah, sehingga pembaginya salah.</p>

  </details>

  <details>
  <summary><h3>B. Komponen gradien yang tertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan komponen gradien yang tertukar, lalu memperbaikinya dengan urutan turunan parsialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan komponen gradien terhadap x dan y</li>
    <li>Pemeriksaan dengan turunan berarah pada arah sumbu</li>
    <li>Contoh f(x, y) = x² + 3y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen gradien tersusun menurut urutan peubah, yaitu terhadap x lebih dahulu lalu terhadap y. Kekeliruan urutan membuat arah gradien menunjuk arah yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa urutan penurunannya, lalu bandingkan dengan turunan berarah pada arah sumbu, kemudian susun ulang komponennya, misalnya x² + 3y memberi (2x, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y memiliki ∇f = (2x, 3), bukan (3, 2x), sehingga di (1, 1) arahnya (2, 3). Latihan: periksa gradien f(x, y) = 4x + y² di (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi vektor baris dan kolom; komponen selalu ditulis berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 kekeliruan turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar komponen setelah menghitung turunan berarah, sehingga hasil akhirnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Bidang singgung yang kehilangan nilai fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan bidang singgung tanpa nilai fungsi, lalu memperbaikinya dengan menambahkan nilai di titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung yang melalui titik asal secara keliru</li>
    <li>Pemeriksaan dengan titik singgung</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung yang ditulis tanpa nilai fungsi akan melalui titik asal, bukan melalui titik singgung. Pemeriksaannya dilakukan dengan memasukkan titik singgung ke persamaan bidangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama masukkan titik singgung ke persamaan, lalu periksa apakah nilainya sesuai, kemudian tambahkan nilai fungsinya bila belum, misalnya x² + y² di (1, 2) menuntut konstanta −5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang singgung yang benar untuk f(x, y) = x² + y² di (1, 2) adalah z = 2x + 4y − 5, bukan z = 2x + 4y. Latihan: perbaiki bidang singgung z = 3x + 2y untuk f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekeliruan tanda pada konstanta; pemeriksaan titik singgung sudah menangkapnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 kekeliruan bidang singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang konstanta karena tampak tidak perlu, sehingga bidangnya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan tanda pada arah penurunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan tanda pada arah penurunan tercepat, lalu memperbaikinya dengan membalik kedua komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah penurunan sebagai negatif gradien</li>
    <li>Pembalikan tanda seluruh komponen</li>
    <li>Contoh ∇f = (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah penurunan tercepat adalah negatif dari arah kenaikan, sehingga seluruh komponennya berubah tanda. Membalik satu komponen saja memberi arah yang berbeda sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah kenaikan, lalu balik seluruh komponennya, kemudian periksa dengan turunan berarah negatif, misalnya (0,6; 0,8) menjadi (−0,6; −0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (3, 4) memberi arah penurunan (−0,6; −0,8), bukan (0,6; −0,8). Latihan: perbaiki arah penurunan yang ditulis (−0,8; 0,6) untuk ∇f = (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol; arah itu tegak lurus gradien dan bukan penurunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab C dan Bab 4 Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 kekeliruan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik satu komponen saja, sehingga arahnya berputar bukan berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum jawaban dikumpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban gradien sudah layak dikumpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan norma arah dan urutan komponen</li>
    <li>Pemeriksaan titik singgung dan tanda arah</li>
    <li>Contoh daftar periksa empat butir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memuat empat butir: norma vektor arah, urutan komponen, titik singgung, dan tanda arah. Keempatnya menangkap sebagian besar kekeliruan pada bab ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa norma arahnya, lalu urutan komponennya, kemudian titik singgung dan tanda arahnya, misalnya ∇f = (3, 4) dengan arah (0,6; 0,8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil turunan berarah 5 pada ∇f = (3, 4) dengan arah (0,6; 0,8) lolos seluruh butir daftar periksa. Latihan: jalankan daftar periksa pada hasil arah penurunan (−0,6; −0,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 kekeliruan turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melampaui butir urutan komponen karena angkanya tampak wajar, sehingga arah tetap salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Terpadu Gradien dan Bidang Singgung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal optimasi dan tanpa bidang singgung orde dua; keduanya menjadi bahan Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan perhitungan gradien, turunan berarah, dan bidang singgung dalam satu kumpulan soal. Setiap butir meminta dua alat sekaligus, dan pemeriksaannya memakai satu titik yang sama.</p>

  <details>
  <summary><h3>A. Gradien dan turunan berarah pada satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien dan turunan berarah pada satu titik, lalu memeriksa hasilnya dengan batas norma gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai vektor dua komponen</li>
    <li>Turunan berarah dengan arah bersatuan</li>
    <li>Contoh f(x, y) = x² + 2y² di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Butir gabungan meminta gradien lebih dahulu, lalu turunan berarah memakai arah bersatuan. Pemeriksaannya memakai batas bahwa laju tidak melebihi norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu normalkan arahnya, kemudian kalikan titik keduanya, misalnya x² + 2y² di (1, 1) memberi (2, 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 2y² di (1, 1) memiliki gradien (2, 4) dan turunan berarah 4,4 pada arah (0,6; 0,8). Latihan: hitung turunan berarah di titik yang sama pada arah (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan berarah tanpa memeriksa hasilnya terhadap norma gradien, sehingga kekeliruan besarnya lolos.</p>

  </details>

  <details>
  <summary><h3>B. Bidang singgung dan linearisasi pada satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung dan linearisasi, lalu memeriksa keduanya memberi nilai yang sama di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung sebagai grafik linearisasi</li>
    <li>Pemeriksaan nilai di titik kerja</li>
    <li>Contoh f(x, y) = x²y di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung dan linearisasi adalah dua penulisan untuk fungsi yang sama. Pemeriksaannya dilakukan dengan memasukkan titik kerja ke keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsi dan kedua turunan parsialnya, lalu susun linearisasinya, kemudian periksa nilainya di titik kerja, misalnya x²y di (1, 2) memberi L = 4x + y − 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y di (1, 2) memiliki bidang singgung z = 4x + y − 4 yang bernilai 2 di (1, 2). Latihan: susun bidang singgung f(x, y) = x y² di (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat linearisasi; galat itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan linearisasi Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan turunan berarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan linearisasi dengan koefisien tertukar, sehingga bidangnya bukan bidang singgung.</p>

  </details>

  <details>
  <summary><h3>C. Vektor normal dan garis normal pada satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal dan garis normal, lalu memeriksa keduanya saling sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal sebagai koefisien bidang singgung</li>
    <li>Garis normal dengan arah normal</li>
    <li>Contoh permukaan z = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan menjadi koefisien bidang singgungnya dan sekaligus arah garis normalnya. Kedua hasil itu harus saling sesuai di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan parsialnya, lalu susun vektor normalnya, kemudian tulis garis normalnya, misalnya x² + y² di (1, 2) memberi (−2, −4, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + y² di (1, 2) memiliki normal (−2, −4, 1) dan garis normal berarah vektor itu. Latihan: susun normal dan garis normal permukaan z = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal pada permukaan implisit selain sebagai pembanding; bentuk itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal permukaan Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan bidang singgung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda satu komponen normal, sehingga garis normalnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada permukaan implisit dan normal ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung normal permukaan implisit dan turunan berarah ruang, lalu memeriksa hasilnya di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang sebagai bahan normal</li>
    <li>Turunan berarah dengan arah ruang bersatuan</li>
    <li>Contoh x² + y² + z² = 14 di (1, 2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Butir ini menggabungkan gradien ruang dengan turunan berarah tiga komponen. Pemeriksaannya memakai bidang singgung permukaan di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien ruangnya, lalu normalkan arah ruangnya, kemudian kalikan titik keduanya, misalnya x² + y² + z² = 14 di (1, 2, 3) memberi (2, 4, 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + y² + z² = 14 di (1, 2, 3) memiliki normal (2, 4, 6), dan turunan berarah pada arah (1, 0, 0) bernilai 2. Latihan: hitung turunan berarah pada arah (0, 0, 1) di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sisa linearisasi ruang; sisa itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai normal Bab 8 dan turunan berarah ruang Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan implisit ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen hilang.</p>

  </details>

  <details>
  <summary><h3>E. Soal berjenjang dengan pemeriksaan seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu set soal berjenjang, lalu memeriksa seluruh butir di satu titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenjang dari gradien sampai normal</li>
    <li>Pemeriksaan seragam di satu titik</li>
    <li>Contoh empat butir pada titik (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal berjenjang disusun dari gradien sampai garis normal, dan seluruh butir diperiksa di titik yang sama. Pemeriksaan seragam memudahkan pembandingan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan butir gradiennya, lalu naik ke turunan berarah, kemudian bidang singgung dan garis normal, misalnya seluruh butir pada (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat butir tentang x² + y², xy, x² + 2y², dan x y² diperiksa di titik (1, 1) yang memberi gradien (2, 2) pada butir pertama. Latihan: periksa gradien x y² di titik (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik uji berbeda pada tiap butir, sehingga hasilnya tidak dapat dibandingkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Gradien sebagai Jalan Menuju Optimasi Multivariabel</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan kedua dan tanpa pengali Lagrange; kedua alat itu dibangun pada Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menyiapkan gagasan gradien nol sebagai syarat awal optimasi yang dibahas di Buku 18. Bab ini tidak menentukan nilai optimum, tetapi mempersempit pencarian ke titik-titik calon.</p>

  <details>
  <summary><h3>A. Syarat gradien nol sebagai penyaring calon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring titik calon optimum dengan syarat gradien nol, lalu menyebutkan keterbatasan penyaringan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai syarat perlu</li>
    <li>Titik calon yang belum tentu optimum</li>
    <li>Contoh f(x, y) = x² + y² − 4x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat gradien nol adalah syarat perlu, bukan syarat cukup, untuk titik optimum di dalam domain. Penyaringan itu memperkecil kandidat, tetapi jenis tiap kandidat belum ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu cari titik yang membuatnya nol, kemudian kumpulkan sebagai calon, misalnya x² + y² − 4x memberi (2, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x memiliki ∇f = (2x − 4, 2y) yang nol di (2, 0), sehingga titik itu menjadi calon. Latihan: cari calon optimum f(x, y) = x² + 4y² − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik calon; penentuan itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan kondisi stasioner Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 gradien dan optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik calon sebagai titik optimum, padahal jenisnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Arah gerak menuju nilai yang lebih tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah gerak yang menaikkan nilai fungsi, lalu menjelaskan hubungannya dengan gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak searah gradien sebagai kenaikan</li>
    <li>Gerak berlawanan gradien sebagai penurunan</li>
    <li>Contoh f(x, y) = x² + y² di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bergerak searah gradien menaikkan nilai fungsi, dan bergerak berlawanan gradien menurunkannya. Arah gerak itu menjadi dasar pencarian nilai optimum secara bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu pilih arah geraknya, kemudian hitung nilai fungsi di titik baru, misalnya x² + y² di (1, 1) bergerak ke (1,1; 1,1) menaikkan nilainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 1) bernilai 2, dan bergerak searah gradien ke (1,1; 1,1) menaikkan nilainya menjadi 2,42. Latihan: hitung nilai fungsi di (0,9; 0,9) untuk fungsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan panjang langkah; panjang langkah menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan arah tercepat Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 gradien nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Bergerak searah gradien untuk mencari nilai terkecil, sehingga nilainya justru naik.</p>

  </details>

  <details>
  <summary><h3>C. Titik optimum di dalam dan di batas domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pencarian titik optimum di dalam domain dari pencarian di batasnya, lalu menyebutkan alat untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol untuk titik di dalam</li>
    <li>Pemeriksaan batas secara terpisah</li>
    <li>Contoh f(x, y) = x + y pada cakram x² + y² ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik optimum di dalam domain dicari dengan gradien nol, sedangkan titik optimum di batas dicari dengan memeriksa batas itu sebagai kurva. Kedua kemungkinan harus diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari calon di dalam dengan gradien nol, lalu periksa batasnya sebagai kurva, kemudian bandingkan nilainya, misalnya x + y pada cakram memberi optimum di batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 tidak memiliki calon di dalam, dan nilai terbesarnya muncul di batas. Latihan: periksa calon di dalam untuk f(x, y) = x² + y² pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pengali Lagrange untuk batas lengkung; batas yang dibahas masih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai ekstrem permukaan Bab 5 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 jalan menuju optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik di dalam saja lalu menyimpulkan nilai terbesar, padahal nilai itu dapat muncul di batas.</p>

  </details>

  <details>
  <summary><h3>D. Membaca permukaan level sebagai calon optimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca permukaan level fungsi tiga peubah sebagai calon optimum, lalu menjelaskan perannya pada pencarian nilai optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan level yang saling bersinggungan</li>
    <li>Titik singgung sebagai calon optimum</li>
    <li>Contoh f(x, y) = x² + y² dengan batasan x + y = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pencarian optimum dengan batasan, permukaan level yang bersinggungan dengan batas menunjukkan calon optimum. Gagasan itu menjadi dasar pengali Lagrange pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar permukaan level fungsinya, lalu cari yang bersinggungan dengan batas, kemudian tandai titik singgungnya, misalnya x² + y² dengan x + y = 2 bersinggungan di (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan batasan x + y = 2 memiliki calon optimum di (1, 1) karena kurva levelnya bersinggungan dengan garis batas. Latihan: tentukan calon optimum f(x, y) = x² + y² dengan x + y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pengali Lagrange; gagasan singgungan hanya dibaca secara gambar dan angka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta kurva level Bab 4 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 permukaan level dan calon optimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik potong batas dengan sumbu sebagai calon optimum, padahal singgungan yang menentukan.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan daftar calon untuk Buku 18</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar calon optimum, lalu menandai alat yang akan menentukan jenis tiap calonnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar calon dari gradien nol dan batas</li>
    <li>Penandaan alat uji untuk tiap calon</li>
    <li>Contoh f(x, y) = x² + y² − 2x pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar calon memuat titik dalam dengan gradien nol dan titik batas yang mencurigakan. Tiap calon ditandai dengan alat uji yang akan dipakai pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan calon dari kedua sumber, lalu tandai alat ujinya, kemudian urutkan pemeriksaannya, misalnya x² + y² − 2x memberi calon (1, 0) dan titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 2x memiliki calon (1, 0) di dalam dan titik batas pada lingkaran, keduanya diuji pada Buku 18. Latihan: susun daftar calon untuk f(x, y) = x² + 4y² pada cakram x² + y² ≤ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis calon; seluruh daftar diserahkan ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian jalan menuju optimasi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 gradien dan optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang calon batas karena rumit diperiksa, sehingga nilai terbesar terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Estimasi Nilai Permukaan di Sekitar Titik Kerja</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rumus sisa Hessian secara penuh; sisa hanya dipakai sebagai batas praktis yang dihitung dari selisih nilai, sedangkan bentuk Hessian menjadi bahan Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini melatih memperkirakan nilai permukaan pada titik dekat dengan galat yang wajar. Perkiraan dibatasi pada linearisasi di titik kerja, dan galatnya diukur terhadap nilai sebenarnya di titik yang sama.</p>

  <details>
  <summary><h3>A. Perkiraan linear dan galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan linear beserta galatnya, lalu menyatakan hasilnya dengan batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkiraan linear di titik kerja</li>
    <li>Galat sebagai selisih nilai sebenarnya</li>
    <li>Contoh f(x, y) = x² + y² di (1,1; 1,9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat perkiraan linear adalah selisih antara nilai sebenarnya dan nilai perkiraan. Hasilnya dinyatakan sebagai nilai perkiraan beserta besar galatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perkiraannya, lalu hitung nilai sebenarnya, kemudian kurangkan untuk memperoleh galatnya, misalnya x² + y² memberi 4,8 dan galat 0,02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1,1; 1,9) diperkirakan 4,8 dengan galat 0,02 terhadap nilai sebenarnya 4,82. Latihan: hitung perkiraan dan galat untuk f(x, y) = xy di (2,1; 3,1) dengan titik kerja (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan batas galat secara formal; galat dihitung langsung dari selisih nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai linearisasi Bab 7 dan pemeriksaan nilai Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 galat linearisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan galat tanpa tanda, padahal tanda galat menunjukkan arah penyimpangan.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat dari jarak titik ke titik kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir batas galat dari jarak titik ke titik kerja, lalu menjelaskan hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak titik ke titik kerja</li>
    <li>Batas galat yang membesar sebanding jarak</li>
    <li>Contoh jarak 0,1 dan 0,5 pada f(x, y) = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat perkiraan linear membesar sebanding jarak titik ke titik kerja. Makin jauh titiknya, makin besar kemungkinan penyimpangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jarak titik ke titik kerja, lalu hitung galat sebenarnya, kemudian bandingkan keduanya, misalnya jarak 0,5 memberi galat jauh lebih besar daripada jarak 0,1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² dengan titik kerja (1, 2), titik berjarak 0,1 memberi galat 0,02 sedangkan titik berjarak 0,5 memberi galat 0,25. Latihan: bandingkan galat untuk jarak 0,2 dan 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai konstanta pembanding tetap; batas galat hanya dinyatakan membesar sebanding jarak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan jarak ruang Bab 3 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 sisa hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat tetap untuk semua jarak, sehingga titik yang jauh diperkirakan terlalu tepat.</p>

  </details>

  <details>
  <summary><h3>C. Memilih titik kerja untuk galat terkecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik kerja yang memberi galat lebih kecil, lalu memeriksanya dengan satu hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kerja terdekat sebagai pilihan utama</li>
    <li>Perbandingan galat dua titik kerja</li>
    <li>Contoh titik kerja (2, 3) dan (2, 2,5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kerja yang lebih dekat ke titik sasaran umumnya memberi galat lebih kecil. Pemeriksaannya dilakukan dengan membandingkan galat dari dua titik kerja berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua titik kerja, lalu hitung galat masing-masing, kemudian pilih yang lebih kecil, misalnya (2,3) memberi galat lebih kecil daripada (2, 2,5) untuk sasaran (2,1; 3,1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sasaran (2,1; 3,1) pada f(x, y) = xy, titik kerja (2, 3) memberi galat 0,01 sedangkan (2, 2,5) memberi galat lebih besar. Latihan: bandingkan galat titik kerja (1, 1) dan (2, 2) untuk sasaran (1,5; 1,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja secara sistematis; pemilihan dilakukan dengan perbandingan dua pilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemilihan titik kerja Bab 7. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 estimasi nilai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik kerja yang jauh tetapi angkanya bulat, sehingga galatnya besar.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan estimasi linear dengan diferensial total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil estimasi linear dengan diferensial total, lalu menjelaskan mengapa keduanya sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan koefisien kedua cara</li>
    <li>Pemeriksaan satu titik sebagai bukti</li>
    <li>Contoh f(x, y) = xy di (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi linear dan diferensial total memakai koefisien yang sama, yaitu turunan parsial di titik kerja. Karena itu hasil keduanya identik bila titik dan perubahannya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung estimasi linearnya, lalu hitung diferensial totalnya, kemudian bandingkan hasilnya, misalnya xy di (2, 3) memberi 6,5 pada kedua cara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = xy di titik kerja (2, 3) dengan perubahan 0,1 pada tiap peubah, kedua cara memberi 6,5. Latihan: bandingkan kedua cara untuk f(x, y) = x² + y² di (1, 1) dengan perubahan 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbedaan penulisan; keduanya hanya berbeda dalam cara menyusun suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 estimasi dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua cara berbeda karena penulisannya berbeda, sehingga hasilnya dibandingkan secara keliru.</p>

  </details>

  <details>
  <summary><h3>E. Menyatakan hasil estimasi secara jujur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hasil estimasi beserta batas galatnya, lalu menjelaskan arti batas itu bagi pembaca hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan hasil beserta batas galat</li>
    <li>Batas galat sebagai jaminan penyimpangan</li>
    <li>Contoh 4,8 dengan batas 0,05</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil estimasi dinyatakan sebagai nilai perkiraan beserta batas galatnya. Batas itu menjamin penyimpangan tidak melebihi nilai yang disebutkan selama titiknya berada dalam jarak yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perkiraannya, lalu tentukan batas galatnya, kemudian tuliskan keduanya, misalnya 4,8 dengan batas 0,05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perkiraan 4,8 dengan batas galat 0,05 menyatakan nilai sebenarnya berada antara 4,75 dan 4,85. Latihan: tuliskan pernyataan serupa untuk perkiraan 6,5 dengan batas 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penulisan angka penting secara rinci; batas galat sudah memberi gambaran ketelitian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian estimasi nilai. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 galat linearisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan perkiraan tanpa batas galat, sehingga pembaca hasil tidak tahu ketelitiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Verifikasi Hasil dengan Pemeriksaan Dimensi dan Tanda</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan analisis galat terukur dan tanpa pemeriksaan dengan perangkat lunak; keduanya dibahas pada Bab 14 dan Buku 16 Bab 17.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil gradien dan bidang singgung melalui satuan, tanda, dan kekoherensian geometris. Pemeriksaan itu menangkap kekeliruan yang tidak terlihat pada angka saja.</p>

  <details>
  <summary><h3>A. Pemeriksaan satuan gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan gradien, lalu menyimpulkan apakah hasilnya masuk akal untuk modelnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan tiap komponen gradien</li>
    <li>Perbandingan satuan komponen dengan peubahnya</li>
    <li>Contoh gradien suhu pada pelat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen gradien bersatuan satuan keluaran per satuan peubah yang bersangkutan. Satuan yang tidak sesuai menandakan kekeliruan penurunan atau penukaran komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan keluaran dan masukannya, lalu periksa tiap komponennya, kemudian simpulkan, misalnya suhu bersatuan derajat dan posisi bersatuan meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gradien suhu bersatuan derajat per meter, sehingga komponen (2, 4) berarti 2 derajat per meter pada arah x. Latihan: tentukan satuan gradien biaya bila biaya bersatuan ribu rupiah dan masukan bersatuan unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antar sistem; seluruh besaran memakai satuan yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan tafsir satuan Buku 16 Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan gradien sama dengan satuan fungsi, padahal gradien adalah perbandingan.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan tanda gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda tiap komponen gradien, lalu mencocokkannya dengan perilaku fungsi pada model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda komponen sebagai arah kenaikan</li>
    <li>Perbandingan dengan model yang diketahui</li>
    <li>Contoh biaya yang seharusnya naik terhadap kedua masukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda komponen gradien harus sesuai dengan perilaku fungsi yang diketahui. Bila model biaya naik terhadap kedua masukan, kedua komponen gradiennya seharusnya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan tanda yang diharapkan, lalu bandingkan dengan hasil hitung, kemudian telusuri bila berbeda, misalnya biaya naik memberi tanda positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) = 4x + 6y + 0,5xy memiliki kedua komponen gradien positif, sesuai dengan biaya yang naik terhadap kedua masukan. Latihan: periksa tanda gradien fungsi laba yang turun terhadap biaya bahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan tanda yang berubah di dalam domain; pemeriksaan dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 pemeriksaan dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif yang seharusnya ada, sehingga arah gradiennya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan geometris bidang singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bidang singgung secara geometris, lalu menyimpulkan apakah bidangnya benar-benar menyinggung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung yang melalui titik singgung</li>
    <li>Kemiringan bidang yang sesuai turunan parsial</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung yang benar melalui titik singgung dan memiliki kemiringan yang sama dengan permukaan di dua arah utama. Kedua ciri itu cukup untuk pemeriksaan geometris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama masukkan titik singgung ke persamaan bidang, lalu baca kemiringannya, kemudian bandingkan dengan turunan parsialnya, misalnya x² + y² menuntut bidang bernilai 5 di (1, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 2x + 4y − 5 bernilai 5 di (1, 2) dan bermiring 2 serta 4, sesuai turunan parsial f di titik itu. Latihan: periksa bidang singgung f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan gambar tiga dimensi; pemeriksaan memakai angka dan persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan kemiringan Bab 5 Subbab B. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 pemeriksaan tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik singgungnya saja tanpa memeriksa kemiringannya, sehingga bidang miring yang salah tetap lolos.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan kekoherensian arah normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekoherensian arah normal dengan bidang singgung, lalu menyimpulkan apakah keduanya sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal sebagai koefisien bidang singgung</li>
    <li>Pemeriksaan perkalian titik dengan arah bidang</li>
    <li>Contoh normal (−2, −4, 1) pada z = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal harus tegak lurus setiap arah pada bidang singgung. Pemeriksaan kekoherensian dilakukan dengan perkalian titik antara normal dan satu arah bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil satu arah pada bidang singgung, lalu kalikan titik dengan normal, kemudian periksa hasilnya nol, misalnya (−2, −4, 1) · (1, 0, 2) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal (−2, −4, 1) pada permukaan z = x² + y² tegak lurus arah (1, 0, 2) dan (0, 1, 4) pada bidang singgungnya. Latihan: periksa normal (3, 2, −1) terhadap arah (1, 0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normalisasi vektor normal; pemeriksaan hanya memerlukan hasil perkalian titik nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai normal permukaan Bab 8 dan bidang singgung Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah yang tidak terletak pada bidang singgung, sehingga hasilnya bukan nol tanpa ada kekeliruan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pemeriksaan yang tidak dapat dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keadaan ketika pemeriksaan dimensi dan tanda tidak dapat dipakai, lalu memilih pemeriksaan pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model tanpa satuan yang jelas</li>
    <li>Titik dengan gradien nol yang tidak bertanda</li>
    <li>Contoh gradien nol di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan satuan tidak berlaku pada model tanpa satuan, dan pemeriksaan tanda tidak berlaku pada gradien nol. Dalam keadaan itu pemeriksaan diganti dengan pengecekan titik uji atau bentuk permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah modelnya bersatuan, lalu periksa apakah gradiennya nol, kemudian pilih pemeriksaan pengganti, misalnya titik uji untuk gradien nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² di titik asal gradiennya nol sehingga pemeriksaan tanda tidak bermakna, dan pemeriksaan diganti dengan penampang permukaan. Latihan: pilih pemeriksaan untuk model tanpa satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; penggantian pemeriksaan dipilih sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 pemeriksaan dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa pemeriksaan tanda pada gradien nol, sehingga kesimpulannya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Tinjauan Terpadu Gradien, Berarah, Singgung, dan Normal</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rumus baru pada bab ini; seluruh perhitungan memakai hasil Bab 1 sampai Bab 15.</p>

<p><strong>Catatan:</strong> Bab ini merangkum empat alat utama beserta gambar geometris masing-masing. Tekanannya adalah hubungan antarempat alat itu, bukan penambahan rumus baru.</p>

  <details>
  <summary><h3>A. Empat alat dan keluarannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan keluaran tiap alat, lalu memilih alat berdasarkan bentuk keluaran yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien menghasilkan vektor dua atau tiga komponen</li>
    <li>Turunan berarah menghasilkan bilangan</li>
    <li>Bidang singgung dan normal menghasilkan persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien menghasilkan vektor, turunan berarah menghasilkan bilangan, bidang singgung menghasilkan persamaan bidang, dan normal menghasilkan vektor arah. Bentuk keluaran itu menentukan pilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk keluaran yang diminta soal, lalu pilih alat yang sesuai, kemudian hitung, misalnya pertanyaan laju memerlukan turunan berarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal yang meminta laju pada arah tertentu memakai turunan berarah, sedangkan soal yang meminta persamaan bidang memakai bidang singgung. Latihan: sebutkan alat untuk soal yang meminta arah tegak lurus permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah alat baru; seluruh alat sudah dibangun pada bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 tinjauan alat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien untuk pertanyaan yang meminta persamaan bidang, sehingga keluarannya tidak sesuai bentuk.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan gradien dengan bidang singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan gradien dengan bidang singgung, lalu memakainya memeriksa hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai koefisien bidang singgung</li>
    <li>Normal permukaan dari gradien ruang</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan grafik, gradien memberi kemiringan bidang singgung, sedangkan pada permukaan implisit gradien ruang memberi vektor normalnya. Kedua hubungan itu dipakai memeriksa hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu susun bidang singgung atau normalnya, kemudian periksa kesesuaiannya, misalnya x² + y² memberi bidang z = 2x + 4y − 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gradien (2, 4) pada f(x, y) = x² + y² di (1, 2) memberi bidang singgung z = 2x + 4y − 5 dan normal (−2, −4, 1). Latihan: hubungkan gradien f(x, y) = xy di (2, 3) dengan bidang singgungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelengkungan permukaan; kelengkungan itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 tinjauan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gradien sebagai normal permukaan grafik, padahal normalnya memiliki komponen ketiga.</p>

  </details>

  <details>
  <summary><h3>C. Gambar geometris tiap alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan kedudukan keempat alat pada satu titik, lalu menjelaskan arah masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien pada bidang domain</li>
    <li>Normal tegak lurus bidang singgung</li>
    <li>Turunan berarah sebagai proyeksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu titik, gradien digambar pada bidang domain, bidang singgung menempel pada permukaan, dan normal tegak lurus bidang itu. Turunan berarah dibaca sebagai proyeksi gradien pada arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar titiknya, lalu gambar gradien pada bidang domain, kemudian gambar bidang singgung dan normalnya, misalnya x² + y² di (1, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² di (1, 2), gradien (2, 4) tergambar pada bidang domain, bidang singgung z = 2x + 4y − 5 menempel di permukaan, dan normal (−2, −4, 1) tegak lurus bidang itu. Latihan: gambarkan ketiga unsur untuk f(x, y) = xy di (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak penggambar; sketsa dibuat dari angka yang dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta penampang Bab 6 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 tinjauan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar normal sejajar permukaan, sehingga gambarnya tidak sesuai definisi.</p>

  </details>

  <details>
  <summary><h3>D. Meninjau kembali hasil yang mencurigakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai hasil yang mencurigakan pada keempat alat, lalu menelusuri penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri hasil mencurigakan pada vektor, bilangan, dan persamaan</li>
    <li>Penelusuran dari keluaran ke alat</li>
    <li>Contoh turunan berarah yang melebihi norma gradien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil mencurigakan pada bab ini berbentuk vektor dengan panjang tidak wajar, bilangan yang melebihi norma gradien, atau persamaan bidang yang tidak melalui titik singgung. Penelusuran dimulai dari keluaran yang menyimpang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai keluarannya, lalu periksa alat yang dipakai, kemudian periksa titiknya, misalnya laju 11 pada gradien bernorma 2 menandakan arah belum dinormalkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan berarah 11 pada gradien bernorma 2 menandakan vektor arah belum dinormalkan. Latihan: telusuri penyebab bidang singgung yang tidak melalui titik singgungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan tiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 dan menutup rangkaian tinjauan bersama peta keputusan. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.5 penelusuran hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan pemakaian alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta keputusan pemakaian alat, lalu memeriksa hasilnya dengan alat kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pertanyaan pemilihan alat</li>
    <li>Pemeriksaan silang dengan alat kedua</li>
    <li>Contoh soal gabungan gradien dan normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memilih alat lewat tiga pertanyaan: bentuk keluaran yang diminta, dimensi ruangnya, dan ada atau tidaknya titik singgung. Pemeriksaan silang memakai alat kedua bila hasilnya dapat dihitung dua cara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan bentuk keluarannya, lalu dimensi ruangnya, kemudian ada tidaknya titik singgung, misalnya normal memerlukan titik singgung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal yang meminta normal permukaan implisit memakai gradien ruang di titik singgung dan diperiksa dengan bidang singgungnya. Latihan: pilih alat dan pemeriksa untuk soal laju pada arah tertentu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian tinjauan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 tinjauan alat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat tanpa memeriksa silang, sehingga kekeliruan pemilihan tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Aplikasi Lintas Topik: Gradien, Singgung, dan Normal Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal optimasi dan tanpa medan vektor; keduanya menjadi bahan Buku 18 dan Buku 21.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan cepat antara gradien, turunan berarah, bidang singgung, dan garis normal. Setiap butir memuat petunjuk bentuk keluaran yang mempersempit pilihan alat.</p>

  <details>
  <summary><h3>A. Memilih alat dari kata kunci soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat dari kata kunci soal, lalu menyebutkan keluarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci arah dan laju</li>
    <li>Kata kunci bidang dan normal</li>
    <li>Contoh soal laju pada arah (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata kunci arah dan laju menunjuk turunan berarah, sedangkan kata kunci bidang dan normal menunjuk bidang singgung serta garis normal. Pembacaan kata kunci mempercepat pemilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai kata kuncinya, lalu pilih alatnya, kemudian tentukan keluarannya, misalnya laju pada arah tertentu memerlukan turunan berarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal yang menanyakan laju pada arah (1, 1) memakai turunan berarah, sedangkan soal yang menanyakan persamaan bidang memakai bidang singgung. Latihan: pilih alat untuk soal yang menanyakan kemiringan terbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan kata kunci ganda; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh alat Bab 1 sampai Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan lintas topik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat dari angka pada soal, bukan dari kata kuncinya, sehingga keluarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Soal gabungan gradien dan normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan gradien dan normal, lalu memeriksa keduanya saling sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai bahan normal</li>
    <li>Pemeriksaan tegak lurus dengan bidang singgung</li>
    <li>Contoh z = x² + 2y² di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan meminta gradien lebih dahulu, lalu normal permukaan disusun dari gradien itu. Pemeriksaannya memakai kenyataan bahwa normal tegak lurus bidang singgung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu susun normalnya, kemudian periksa tegak lurusnya, misalnya x² + 2y² di (1, 1) memberi (−2, −4, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + 2y² di (1, 1) memiliki gradien (2, 4) dan normal (−2, −4, 1). Latihan: susun normal permukaan z = 2x² + y² di (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal permukaan implisit; bentuk itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan normal Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun normal dari gradien tanpa komponen ketiga, sehingga vektornya bukan normal permukaan.</p>

  </details>

  <details>
  <summary><h3>C. Soal gabungan turunan berarah dan bidang singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan turunan berarah dan bidang singgung, lalu menjelaskan hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju terbesar pada bidang singgung</li>
    <li>Arah tercepat sebagai bahan kemiringan</li>
    <li>Contoh z = 3x + 2y di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah dan bidang singgung memberi dua sudut pandang atas kemiringan yang sama. Laju terbesar sama dengan norma gradien, yang menjadi kemiringan terjal bidang singgung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu hitung laju terbesarnya, kemudian bandingkan dengan kemiringan bidang singgung, misalnya z = 3x + 2y memberi laju √13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = 3x + 2y memiliki gradien (3, 2) di setiap titik, sehingga laju terbesarnya √13 dan kemiringan bidang singgungnya sama dengan itu. Latihan: tentukan laju terbesar z = x + 2y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut kemiringan bidang secara trigonometri; pembahasan memakai laju saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan bidang singgung Bab 5. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai laju terbesar, sehingga nilainya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan permukaan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal permukaan implisit dengan memilih gradien ruang, lalu memeriksa hasilnya dengan titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang untuk permukaan F = 0</li>
    <li>Pemeriksaan bidang singgung dengan titik singgung</li>
    <li>Contoh x² + y² + z² = 14 di (1, 2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan implisit ditangani dengan gradien ruang, bukan dengan gradien fungsi dua peubah. Pemeriksaannya memakai titik singgung pada bidang singgung yang disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis F = 0, lalu hitung gradien ruangnya, kemudian susun bidang singgungnya dan periksa titiknya, misalnya bola memberi (2, 4, 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + y² + z² = 14 di (1, 2, 3) memiliki normal (2, 4, 6) dan bidang singgung x + 2y + 3z = 14. Latihan: susun bidang singgung x² + y² + z² = 14 di (3, 2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik singular permukaan implisit; titik itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien ruang Bab 6 dan normal implisit Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan lintas topik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen normal hilang.</p>

  </details>

  <details>
  <summary><h3>E. Soal berjenjang dengan satu pemeriksa akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu set soal lintas topik, lalu memeriksa seluruhnya dengan satu daftar periksa akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenjang dari gradien sampai soal implisit</li>
    <li>Pemeriksa akhir berupa titik uji</li>
    <li>Contoh empat butir dengan titik uji sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal berjenjang lintas topik dikerjakan berurutan, lalu seluruh hasilnya diperiksa dengan satu daftar periksa akhir. Daftar itu memuat titik uji, tanda, dan bentuk keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan butir termudah, lalu naik ke butir implisit, kemudian periksa semuanya dengan daftar periksa akhir, misalnya titik uji (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat butir tentang x² + y², xy, x² + 2y², dan x² + y² + z² = 14 diperiksa dengan daftar periksa yang sama. Latihan: periksa bidang singgung x² + y² + z² = 14 di (3, 2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa butir dengan daftar berbeda, sehingga hasilnya tidak dapat dibandingkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Menganalisis Permukaan Model di Titik Penting</h2></summary>

<p><strong>Batas bab:</strong> Tanpa peramalan dan tanpa optimasi; analisis dibatasi pada gradien, laju berarah, bidang singgung, dan garis normal di titik tertentu.</p>

<p><strong>Catatan:</strong> Bab ini menuntun analisis lengkap permukaan model pada titik-titik yang khas dan bermakna. Kasus utama adalah suhu pada permukaan paraboloid beserta nilai pada titik-titik yang diperiksa.</p>

  <details>
  <summary><h3>A. Kasus suhu pada permukaan paraboloid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis suhu pada permukaan paraboloid di satu titik, lalu menyimpulkan arah pendinginan tercepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi dua posisi pada paraboloid</li>
    <li>Gradien suhu sebagai arah perubahan tercepat</li>
    <li>Contoh T(x, y) = 100 − x² − 2y² di (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pada permukaan paraboloid ditulis sebagai fungsi dua posisi dengan suku kuadrat negatif. Gradien suhunya menunjuk arah kenaikan tercepat, dan arah berlawanannya adalah arah pendinginan tercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun rumus suhunya, lalu hitung gradien di titik yang diperiksa, kemudian tafsirkan arahnya, misalnya T = 100 − x² − 2y² di (2, 1) memberi (−4, −4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − x² − 2y² di (2, 1) bernilai 94 dengan gradien (−4, −4), sehingga pendinginan tercepat berada pada arah (0,71; 0,71). Latihan: tentukan arah pendinginan tercepat di (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas; seluruh tafsir dibatasi pada pembacaan gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan aplikasi medan suhu Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 studi kasus permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah gradien sebagai arah pendinginan, padahal pendinginan berada pada arah berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Bidang singgung dan garis normal pada titik khas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung dan garis normal permukaan suhu, lalu menafsirkan kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung pada titik khas</li>
    <li>Garis normal sebagai arah perubahan tercepat</li>
    <li>Contoh T(x, y) = 100 − x² − 2y² di (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan suhu memberi gambaran kemiringan suhu di sekitar titik. Garis normalnya sejajar arah perubahan suhu tercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai dan gradiennya, lalu susun bidang singgungnya, kemudian susun garis normalnya, misalnya T = 100 − x² − 2y² di (2, 1) memberi z = 94 − 4(x − 2) − 4(y − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang singgung permukaan T di (2, 1) adalah z = 106 − 4x − 4y, dengan garis normal berarah (−4, −4, 1). Latihan: susun bidang singgung permukaan T di (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelengkungan permukaan suhu; kelengkungan itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 studi kasus gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung tanpa nilai fungsi, sehingga bidangnya tidak melalui titik kerja.</p>

  </details>

  <details>
  <summary><h3>C. Analisis arah pada beberapa titik sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis arah perubahan suhu di beberapa titik, lalu membandingkan titik mana yang paling cepat berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien di beberapa titik</li>
    <li>Perbandingan norma gradien</li>
    <li>Contoh titik (1, 0), (2, 1), dan (0, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma gradien di beberapa titik menunjukkan titik mana yang perubahannya paling cepat. Arah perubahannya dibaca dari arah gradien di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien di tiap titik, lalu hitung normanya, kemudian bandingkan hasilnya, misalnya (2, 1) memberi norma √32.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − x² − 2y² memiliki gradien (−2, 0), (−4, −4), dan (0, −8) di tiga titik itu, sehingga titik (0, 2) paling cepat berubah. Latihan: bandingkan norma gradien di (1, 1) dan (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah optimum global; analisis dibatasi pada titik yang diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 studi kasus model.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan besar komponen tunggal sebagai ganti norma, sehingga titik tercepat keliru.</p>

  </details>

  <details>
  <summary><h3>D. Kasus perbandingan dua model suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua model suhu pada titik yang sama, lalu menyimpulkan model mana yang lebih cepat berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua model dengan koefisien berbeda</li>
    <li>Perbandingan norma gradien</li>
    <li>Contoh T₁ = 100 − x² − 2y² dan T₂ = 100 − 2x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua model suhu dengan koefisien berbeda dapat dibandingkan melalui norma gradiennya di titik yang sama. Model dengan koefisien lebih besar pada arah yang dominan berubah lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien kedua model, lalu hitung normanya, kemudian bandingkan, misalnya T₁ memberi (−4, −4) dan T₂ memberi (−4, −2) di (2, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik (2, 1), T₁ = 100 − x² − 2y² memiliki norma gradien √32, sedangkan T₂ = 100 − 2x² − y² memiliki norma √20. Latihan: bandingkan kedua model di titik (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan model terbaik; perbandingan dibatasi pada laju perubahan di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta arah tercepat Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 perbandingan model.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai suhu sebagai ganti norma gradien, padahal yang dibandingkan laju perubahannya.</p>

  </details>

  <details>
  <summary><h3>E. Laporan analisis model singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan analisis model singkat, lalu memeriksa kelengkapan bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian model, perhitungan, tafsir, dan pemeriksaan</li>
    <li>Pemeriksaan kelengkapan laporan</li>
    <li>Contoh laporan suhu di titik (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis memuat empat bagian: model, perhitungan, tafsir, dan pemeriksaan. Laporan yang lengkap dapat dibaca ulang tanpa membuka catatan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis modelnya, lalu catat perhitungannya, kemudian susun tafsir dan pemeriksaannya, misalnya laporan suhu memuat gradien (−4, −4) dan pemeriksaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan analisis suhu di (2, 1) mencatat nilai 94, gradien (−4, −4), arah pendinginan, dan pemeriksaan pada arah sumbu. Latihan: susun laporan singkat untuk titik (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup Buku 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 studi kasus permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak tertangkap.</p>

  </details>

</details>
