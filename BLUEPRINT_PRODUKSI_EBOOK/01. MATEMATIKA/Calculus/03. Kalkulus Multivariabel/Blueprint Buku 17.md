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

  <p><strong>Catatan:</strong> Fokus subbab ini adalah operasi aljabar vektor bidang (komponen, norma, perkalian titik) sebagai prasyarat langsung gradien; perkalian silang tidak dibahas.</p>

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
  <p>Untuk v = (v₁, v₂) dan w = (w₁, w₂): (1) hitung norma ‖v‖ = √(v₁² + v₂²); (2) hitung perkalian titik v · w = v₁w₁ + v₂w₂; (3) periksa keortogonalan bila v · w = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor (3, 4) memiliki norma ‖(3, 4)‖ = √(3² + 4²) = √25 = 5, dan (3, 4) · (1, 2) = 3(1) + 4(2) = 11, sedangkan (1, 0) · (0, 1) = 0. Latihan: hitung norma (6, 8) dan perkalian titiknya dengan (2, 1). Kunci: norma = 10, perkalian titik = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian silang dan proyeksi vektor ruang; keduanya menjadi bahan Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi dasar bagi seluruh bab dan memakai jarak bidang Buku 15 Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen sebelum dikuadratkan saat menghitung norma, sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Vektor arah dan vektor satuan</h3></summary>

  <p><strong>Catatan:</strong> Menekankan pembagian vektor taknol dengan normanya agar panjangnya tepat 1 sebelum dipakai dalam turunan berarah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor satuan dari sebuah arah, lalu memeriksa panjangnya satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor satuan sebagai vektor dibagi normanya</li>
    <li>Arah tanpa memperhatikan panjang</li>
    <li>Contoh (5, 12) memiliki vektor satuan (5/13, 12/13)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor satuan adalah vektor yang dibagi normanya sendiri sehingga panjangnya satu. Vektor satuan menyatakan arah saja, tanpa memperhatikan panjang asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk vektor arah taknol v = (v₁, v₂): (1) hitung ‖v‖ = √(v₁² + v₂²); (2) pastikan ‖v‖ &gt; 0; (3) bentuk vektor satuan u = v / ‖v‖ = (v₁/‖v‖, v₂/‖v‖) lalu cek ‖u‖ = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor (5, 12) bernorma √(25 + 144) = 13, sehingga vektor satuannya u = (5/13, 12/13) dengan ‖u‖ = √(25/169 + 144/169) = 1. Latihan: susun vektor satuan dari (7, 24). Kunci: (7/25, 24/25) atau (0,28; 0,96).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas vektor arah dalam ruang tiga dimensi; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menyiapkan turunan berarah Bab 3. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi komponen dengan salah satu komponen, bukan dengan norma, sehingga panjangnya tidak satu.</p>

  </details>

  <details>
  <summary><h3>C. Definisi dan notasi gradien</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan definisi dan notasi gradien ∇f sebagai vektor dua komponen dari turunan parsial orde satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien sebuah fungsi dua peubah, lalu membacanya sebagai vektor dua komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai pasangan turunan parsial</li>
    <li>Lambang ∇f dan f_x i + f_y j</li>
    <li>Contoh f(x, y) = x² + 3xy memberi ∇f(1, 2) = (8, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi dua peubah adalah vektor yang komponennya kedua turunan parsialnya. Lambangnya ∇f atau f_x i + f_y j, dan hasilnya bergantung pada titik yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi dua peubah f(x, y): (1) turunkan f secara parsial terhadap x untuk f_x(x, y); (2) turunkan terhadap y untuk f_y(x, y); (3) susun ∇f(x, y) = (f_x(x, y), f_y(x, y)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3xy memiliki f_x = 2x + 3y dan f_y = 3x, sehingga ∇f(x, y) = (2x + 3y, 3x) dan di (1, 2) nilainya ∇f(1, 2) = (2(1) + 3(2), 3(1)) = (8, 3). Latihan: susun ∇f untuk f(x, y) = xy + y². Kunci: ∇f(x, y) = (y, x + 2y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai operator diferensial secara formal; gradien ditulis sebagai vektor biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 3. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen sehingga gradien menunjuk arah yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Membaca gradien sebagai vektor laju</h3></summary>

  <p><strong>Catatan:</strong> Membaca setiap komponen gradien sebagai laju perubahan per satuan perubahan peubah pada arah sumbu koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca gradien sebagai vektor laju pada satu titik, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen gradien sebagai laju pada tiap arah</li>
    <li>Tanda komponen sebagai arah kenaikan</li>
    <li>Contoh ∇f = (−2, 5) berarti turun 2 pada x dan naik 5 pada y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen gradien menyatakan laju perubahan fungsi pada arah sumbu yang bersangkutan. Tanda positif berarti fungsi naik pada arah itu, dan tanda negatif berarti turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan ∇f(x₀, y₀) = (a, b): (1) baca a = f_x(x₀, y₀) sebagai laju perubahan terhadap x saat y tetap; (2) baca b = f_y(x₀, y₀) sebagai laju terhadap y saat x tetap; (3) tanda positif berarti naik, negatif berarti turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f(x₀, y₀) = (−2, 5) berarti di titik itu fungsi turun 2 satuan per satuan kenaikan x (f_x = −2) dan naik 5 satuan per satuan kenaikan y (f_y = 5). Latihan: tafsirkan ∇f = (4, −1) di sebuah titik. Kunci: fungsi naik 4 satuan per satuan x dan turun 1 satuan per satuan y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pada arah miring; arah itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan tafsir laju Buku 16 Bab 19. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan gradien sebagai nilai fungsi, padahal gradien adalah vektor laju.</p>

  </details>

  <details>
  <summary><h3>E. Gradien di titik tertentu dan pemeriksaannya</h3></summary>

  <p><strong>Catatan:</strong> Menghitung nilai numerik gradien di satu titik tertentu dan memverifikasi tiap komponennya dengan turunan parsial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien di satu titik, lalu memeriksanya dengan turunan berarah pada arah sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Pemeriksaan dengan turunan parsial di titik itu</li>
    <li>Contoh f(x, y) = x²y di (2, 3) memberi ∇f(2, 3) = (12, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien di satu titik diperoleh dengan menurunkan lebih dahulu, lalu memasukkan koordinat titiknya. Pemeriksaannya memakai turunan parsial di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengevaluasi ∇f di (x₀, y₀): (1) cari rumus umum ∇f(x, y) = (f_x, f_y); (2) substitusikan x = x₀ dan y = y₀ ke tiap komponen; (3) periksa f_x(x₀, y₀) dan f_y(x₀, y₀) secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y memiliki ∇f(x, y) = (2xy, x²), sehingga di (2, 3) nilainya ∇f(2, 3) = (2·2·3, 2²) = (12, 4) dan cocok dengan f_x(2, 3) = 12, f_y(2, 3) = 4. Latihan: hitung ∇f di (1, 2) untuk f(x, y) = xy². Kunci: (4, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gradien pada titik yang tidak terdiferensialkan; titik seperti itu dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik sebelum menurunkan, sehingga gradiennya menjadi vektor tetap.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: gradien nol</h3></summary>

  <p><strong>Catatan:</strong> Membahas kasus batas gradien nol ∇f = (0, 0) di mana bidang singgung mendatar dan semua laju sumbu bernilai nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gradien nol, lalu menjelaskan arti permukaan yang datar di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai vektor (0, 0)</li>
    <li>Permukaan yang tampak datar di titik itu</li>
    <li>Contoh f(x, y) = x² + y² memiliki ∇f(0, 0) = (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol berarti kedua turunan parsialnya nol di titik itu. Di titik tersebut permukaan tampak datar, tetapi bentuknya belum tentu lembah atau bukit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari titik bergradien nol: (1) susun ∇f(x, y) = (f_x, f_y); (2) selesaikan sistem f_x(x, y) = 0 dan f_y(x, y) = 0 secara serempak; (3) verifikasi bahwa kedua turunan parsial memang bernilai 0 di titik hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki ∇f = (2x, 2y); menyamakan 2x = 0 dan 2y = 0 menghasilkan titik (0, 0) dengan ∇f(0, 0) = (0, 0). Latihan: cari titik dengan gradien nol pada f(x, y) = x² − y². Kunci: (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik dengan gradien nol; penentuan itu menjadi bahan Bab 13 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C sampai E dan menutup rangkaian pengenalan gradien. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menunjukkan bahwa arah kenaikan tercepat selalu searah dengan gradien dan dinyatakan sebagai vektor satuan ∇f / ‖∇f‖.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kenaikan tercepat dari gradien, lalu menyatakannya sebagai vektor satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai arah kenaikan tercepat</li>
    <li>Vektor satuan gradien sebagai arah tanpa panjang</li>
    <li>Contoh ∇f = (8, 15) memberi arah kenaikan tercepat (8/17, 15/17)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah kenaikan tercepat di satu titik adalah arah gradien di titik itu. Karena yang dibutuhkan hanya arah, gradien dibagi normanya agar panjangnya satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∇f(x₀, y₀) ≠ (0, 0): (1) hitung gradien v = ∇f(x₀, y₀); (2) hitung normanya ‖v‖ = √(f_x² + f_y²); (3) arah kenaikan tercepat adalah vektor satuan u_maks = v / ‖v‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (8, 15) memiliki norma ‖∇f‖ = √(8² + 15²) = 17, sehingga arah kenaikan tercepat adalah u_maks = (8/17, 15/17) ≈ (0,47; 0,88). Latihan: tentukan arah kenaikan tercepat bila ∇f = (1, √3). Kunci: (0,5; √3/2) atau (0,5; 0,87).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah pada titik dengan gradien nol; titik itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien tanpa dinormalkan sebagai arah, sehingga panjangnya ikut terbawa.</p>

  </details>

  <details>
  <summary><h3>B. Besar laju kenaikan tercepat</h3></summary>

  <p><strong>Catatan:</strong> Memastikan besar laju kenaikan tercepat sama persis dengan norma gradien ‖∇f‖ dan selalu tidak lebih kecil dari tiap komponennya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar laju kenaikan tercepat, lalu membandingkannya dengan laju pada arah sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma gradien sebagai laju terbesar</li>
    <li>Perbandingan dengan laju pada arah x dan y</li>
    <li>Contoh ∇f = (7, 24) memberi laju kenaikan tercepat 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besar laju kenaikan tercepat sama dengan norma gradien. Nilainya tidak pernah lebih kecil daripada laju pada arah sumbu mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan ∇f(x₀, y₀) = (f_x, f_y): (1) hitung laju kenaikan tercepat L_maks = ‖∇f‖ = √(f_x² + f_y²); (2) bandingkan dengan |f_x| dan |f_y| sebagai cek konsistensi (L_maks ≥ maks(|f_x|, |f_y|)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (7, 24) memiliki laju kenaikan tercepat ‖∇f‖ = √(7² + 24²) = √625 = 25, lebih besar daripada laju 7 pada arah x dan 24 pada arah y. Latihan: tentukan laju tercepat bila ∇f = (9, 12). Kunci: 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pada arah yang membentuk sudut tertentu; arah itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan norma vektor Bab 1. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai pengganti norma, sehingga lajunya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Arah penurunan tercepat</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan arah penurunan tercepat sebagai lawan arah gradien (−∇f / ‖∇f‖) dengan besar laju penurunan −‖∇f‖.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah penurunan tercepat, lalu menjelaskan hubungannya dengan arah kenaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan gradien</li>
    <li>Besar laju penurunan sama dengan norma gradien</li>
    <li>Contoh ∇f = (9, 12) memberi arah penurunan tercepat (−0,6; −0,8) dengan laju −15</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah penurunan tercepat adalah arah berlawanan gradien, yaitu negatif dari vektor satuannya. Besar laju penurunannya sama dengan norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∇f(x₀, y₀) ≠ (0, 0): (1) balik tanda kedua komponen menjadi −∇f; (2) bagi dengan ‖∇f‖ untuk memperoleh u_min = −∇f / ‖∇f‖; (3) laju penurunannya adalah D_{u_min} f = −‖∇f‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (9, 12) bernorma √(81 + 144) = 15, sehingga arah penurunan tercepatnya u_min = (−9/15, −12/15) = (−0,6; −0,8) dengan laju −15. Latihan: tentukan arah penurunan tercepat bila ∇f = (−1, 2). Kunci: (1/√5, −2/√5) ≈ (0,45; −0,89).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol; arah itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik komponen saat membalik tanda, sehingga arahnya tidak lagi berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca gradien pada peta kurva level</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan gradien dengan kurva level: ∇f tegak lurus kurva level dan mengarah ke nilai kontur yang lebih tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca arah gradien pada peta kurva level, lalu menjelaskan mengapa arahnya tegak lurus kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien tegak lurus kurva level</li>
    <li>Arah menuju kurva level bernilai lebih tinggi</li>
    <li>Contoh f(x, y) = x² + y² di (1, 1) bergradien (2, 2) radial keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peta kurva level, gradien tegak lurus kurva di titik itu dan menunjuk ke kurva bernilai lebih tinggi. Sifat itu dipakai memeriksa arah gradien secara gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada peta kurva level f(x, y) = c: (1) hitung ∇f(x₀, y₀); (2) periksa ketegaklurusan terhadap vektor singgung kurva level t (∇f · t = 0); (3) pastikan panah menunjuk ke kurva dengan c lebih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki kurva level lingkaran x² + y² = c; di (1, 1), ∇f(1, 1) = (2, 2) menunjuk radial keluar dari pusat ke lingkaran c &gt; 2. Latihan: tentukan arah gradien f(x, y) = x + y di titik mana pun. Kunci: (1, 1) atau vektor satuan (1/√2, 1/√2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat tegak lurus secara formal; sifat itu dipakai sebagai pemeriksa gambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar gradien sejajar kurva level, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien nol dan arah yang tidak terdefinisi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa arah kenaikan tercepat tidak terdefinisi ketika ∇f = (0, 0) atau salah satu turunan parsial tidak ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik dengan gradien nol, lalu menjelaskan mengapa arah tercepat tidak terdefinisi di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Norma gradien nol pada pembagian arah</li>
    <li>Titik datar tanpa arah kenaikan</li>
    <li>Contoh f(x, y) = (x − 2)² + y² memiliki ∇f(2, 0) = (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila gradiennya nol, pembagian dengan normanya tidak terdefinisi sehingga arah tercepat tidak ada. Di titik itu permukaan datar dan semua arah memberi laju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa kasus batas arah tercepat: (1) evaluasi ∇f(x₀, y₀); (2) jika ∇f = (0, 0), pembagian ∇f / ‖∇f‖ menjadi 0/0 sehingga arah tidak terdefinisi; (3) jika f_x atau f_y tak ada, gradien tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x − 2)² + y² memiliki ∇f(x, y) = (2(x − 2), 2y), sehingga di (2, 0) diperoleh ∇f(2, 0) = (0, 0) dan laju tercepatnya 0 tanpa arah unik. Latihan: periksa gradien f(x, y) = (x − 1)² + y² di titik (1, 0). Kunci: ∇f(1, 0) = (0, 0), arah tidak terdefinisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik pelana secara rinci; jenis titik dengan gradien nol dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian arah tercepat. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menghitung turunan berarah D_u f = ∇f · u dengan syarat mutlak u adalah vektor satuan (‖u‖ = 1).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah dengan rumus perkalian titik, lalu memeriksa syarat vektor satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk D_u f = ∇f · u</li>
    <li>Syarat norma u sama dengan satu</li>
    <li>Contoh f(x, y) = x² + 3y² di (1, 2) pada (1, 0) dan (0, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah adalah perkalian titik gradien dengan vektor arah bersatuan. Bila vektor arahnya belum bersatuan, vektor itu dinormalkan lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung turunan berarah di (x₀, y₀) pada arah u: (1) pastikan ‖u‖ = 1; (2) hitung ∇f(x₀, y₀) = (f_x, f_y); (3) hitung perkalian titik D_u f(x₀, y₀) = f_x u₁ + f_y u₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y² memiliki ∇f = (2x, 6y), sehingga di (1, 2) nilainya (2, 12); pada arah u = (1, 0) diperoleh D_u f = 2(1) + 12(0) = 2, dan pada u = (0, 1) diperoleh D_u f = 12. Latihan: hitung turunan berarah f(x, y) = xy di (1, 2) pada arah (1, 1) setelah dinormalkan. Kunci: 3/√2 ≈ 2,12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi batas hasil bagi; rumus perkalian titik dipakai langsung setelah vektor arah dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai vektor arah yang belum dinormalkan, sehingga lajunya terlipat oleh panjang arah.</p>

  </details>

  <details>
  <summary><h3>B. Menormalkan vektor arah sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan langkah penormalan vektor arah v menjadi u = v / ‖v‖ sebelum melakukan perkalian titik dengan gradien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalkan vektor arah, lalu menunjukkan akibatnya bila langkah itu terlewat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan norma vektor arah</li>
    <li>Perbandingan hasil sebelum dan sesudah penormalan</li>
    <li>Contoh arah (−4, 3) dinormalkan menjadi (−0,8; 0,6) memberi D_u f = −0,2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menormalkan vektor arah berarti membaginya dengan normanya sendiri. Tanpa penormalan, hasil perkalian titik terlipat oleh panjang vektor arah sehingga bukan lagi laju per satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika arah diberikan sebagai vektor taksatuan v: (1) hitung ‖v‖ = √(v₁² + v₂²); (2) bentuk u = v / ‖v‖; (3) hitung D_u f = ∇f · u = (∇f · v) / ‖v‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ∇f = (4, 5) dan arahnya v = (−4, 3), maka ‖v‖ = 5 dan u = (−0,8; 0,6), sehingga D_u f = 4(−0,8) + 5(0,6) = −0,2 (bukan ∇f · v = −1 yang 5 kali lebih besar). Latihan: normalkan arah (1, √3) lalu hitung turunan berarah f(x, y) = 2x + 2y di (0, 0). Kunci: u = (0,5; √3/2), D_u f = 1 + √3 ≈ 2,73.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penormalan pada arah ruang tiga dimensi; caranya sama dan hanya ditambah satu komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan norma vektor Bab 1. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan jumlah komponen, bukan dengan norma, sehingga vektor arahnya tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>C. Turunan berarah sebagai proyeksi gradien</h3></summary>

  <p><strong>Catatan:</strong> Memaknai turunan berarah sebagai proyeksi skalar gradien pada arah u: D_u f = ‖∇f‖ cos θ yang selalu berada di selang [−‖∇f‖, ‖∇f‖].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca turunan berarah sebagai proyeksi gradien pada arah, lalu menjelaskan nilainya yang terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai turunan berarah sebagai norma gradien kali kosinus sudut</li>
    <li>Batas nilai antara negatif dan positif norma gradien</li>
    <li>Contoh ∇f = (8, 15) bernorma 17 pada arah (8/17, 15/17) dan (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah sama dengan norma gradien dikali kosinus sudut antara gradien dan arah. Karena kosinus terbatas antara −1 dan 1, nilainya tidak pernah melampaui norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menggunakan proyeksi gradien: (1) identifikasi θ sebagai sudut antara ∇f dan u; (2) pakai D_u f = ‖∇f‖ cos θ; (3) periksa bahwa nilai maksimumnya +‖∇f‖ (θ = 0°), minimumnya −‖∇f‖ (θ = 180°), dan 0 saat tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (8, 15) bernorma 17; pada arah searah u = (8/17, 15/17) hasilnya D_u f = 17, pada arah u = (1, 0) hasilnya 8, dan pada arah berlawanan (−8/17, −15/17) hasilnya −17. Latihan: hitung turunan berarah ∇f = (7, 24) pada arah (−7/25, −24/25). Kunci: −25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut secara geometris dengan gambar; kosinus dihitung dari perkalian titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan berarah dapat melebihi norma gradien, padahal batasnya norma itu.</p>

  </details>

  <details>
  <summary><h3>D. Membaca tanda turunan berarah</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan tanda D_u f (positif = naik, negatif = turun, nol = sesaat datar) sebagai laju perubahan per satuan panjang lintasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda turunan berarah, lalu menyimpulkan arah naik atau turunnya nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif sebagai kenaikan pada arah itu</li>
    <li>Tanda negatif sebagai penurunan</li>
    <li>Contoh D_u f = −3 pada arah (1, 0) berarti turun 3 satuan per langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda turunan berarah menyatakan apakah nilai fungsi naik atau turun ketika bergerak pada arah tersebut. Nilai nol menyatakan nilai fungsi tetap pada arah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menafsirkan D_u f(x₀, y₀) = k: (1) periksa tanda k (k &gt; 0 naik, k &lt; 0 turun, k = 0 stasioner arah); (2) nyatakan |k| sebagai laju perubahan nilai f per 1 satuan jarak sepanjang arah u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D_u f = −3 pada arah u = (1, 0) berarti saat bergerak 1 satuan panjang ke arah (1, 0) dari titik kerja, nilai f turun sekitar 3 satuan. Latihan: tafsirkan D_u f = 0 pada arah (0, 1). Kunci: laju perubahan sesaat nol (mendatar) sepanjang arah sumbu y positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol secara rinci; arah itu dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda sehingga arah penurunan dilaporkan sebagai kenaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: arah sumbu dan arah berlawanan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa arah sumbu koordinat memulihkan turunan parsial (±f_x dan ±f_y) sebagai kasus khusus turunan berarah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa turunan berarah pada arah sumbu dan arah berlawanan, lalu membandingkannya dengan turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah (1, 0) yang menghasilkan f_x</li>
    <li>Arah berlawanan yang menghasilkan negatif f_x</li>
    <li>Contoh f(x, y) = 2x² + y² di (1, 2) pada arah (1, 0) dan (−1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah pada arah (1, 0) sama dengan turunan parsial terhadap x, dan pada arah berlawanan sama dengan negatifnya. Kedua kasus itu menjadi pemeriksa rumus umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah sumbu satuan: (1) u = (1, 0) memberi D_u f = f_x dan u = (−1, 0) memberi −f_x; (2) u = (0, 1) memberi D_u f = f_y dan u = (0, −1) memberi −f_y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x² + y² memiliki ∇f(1, 2) = (4, 4), sehingga pada arah (1, 0) memberi D_u f = 4 = f_x(1, 2) dan pada arah (−1, 0) memberi −4 = −f_x(1, 2). Latihan: hitung turunan berarah pada arah (0, 1) dan (0, −1) di titik yang sama. Kunci: 4 dan −4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah diagonal secara rinci; arah diagonal dihitung dengan rumus yang sama setelah dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menentukan arah dengan laju sesaat nol dengan mencari vektor satuan yang tegak lurus gradien taknol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah yang memberi turunan berarah nol, lalu menghubungkannya dengan arah tegak lurus gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tegak lurus gradien</li>
    <li>Turunan berarah nol pada arah itu</li>
    <li>Contoh ∇f = (8, 15) memberi turunan berarah nol pada (−15/17, 8/17)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah bernilai nol pada arah yang tegak lurus gradien. Pada arah itu nilai fungsi tidak berubah sampai turunan kedua mulai berpengaruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∇f = (a, b) ≠ (0, 0): (1) bentuk vektor tegak lurus v = (−b, a) atau (b, −a); (2) periksa a(−b) + ba = 0; (3) normalkan u = v / √(a² + b²) sehingga D_u f = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (8, 15) tegak lurus terhadap (−15, 8); setelah dinormalkan diperoleh u = (−15/17, 8/17) dan D_u f = 8(−15/17) + 15(8/17) = 0. Latihan: tentukan arah dengan turunan berarah nol bila ∇f = (1, 2). Kunci: (−2/√5, 1/√5) atau (2/√5, −1/√5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah nol pada gradien nol; keadaan itu dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah sejajar gradien, sehingga turunan berarahnya justru bernilai terbesar.</p>

  </details>

  <details>
  <summary><h3>B. Turunan berarah nol pada semua arah</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan ∇f = (0, 0) dengan D_u f = 0 untuk seluruh arah vektor satuan sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan bahwa turunan berarah nol pada semua arah hanya terjadi bila gradien nol, lalu menuliskannya sebagai syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian titik yang nol untuk semua arah</li>
    <li>Kesimpulan gradien nol</li>
    <li>Contoh f(x, y) = 3x² + y² memiliki D_u f = 0 di semua arah di (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila turunan berarah nol untuk setiap arah, maka gradiennya harus nol. Sebaliknya, gradien nol membuat turunan berarah nol pada semua arah sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji D_u f = 0 di semua arah pada satu titik: (1) hitung ∇f(x₀, y₀) = (f_x, f_y); (2) periksa apakah f_x = 0 dan f_y = 0 sekaligus; (3) jika ya, maka D_u f = 0 · u₁ + 0 · u₂ = 0 untuk setiap u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 3x² + y² memiliki ∇f(0, 0) = (0, 0), sehingga untuk sembarang u = (u₁, u₂) diperoleh D_u f(0, 0) = 0·u₁ + 0·u₂ = 0. Latihan: periksa apakah gradien f(x, y) = x² + y² nol di titik (1, 0). Kunci: tidak, ∇f(1, 0) = (2, 0) ≠ (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bukti aljabar penuh; kesimpulan diperoleh dari arah sumbu dan syarat terdiferensialkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien nol Bab 1 Subbab F. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gradien nol dari turunan berarah nol pada satu arah saja, padahal arah lain belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi stasioner dan tafsirnya</h3></summary>

  <p><strong>Catatan:</strong> Membedakan makna kondisi stasioner ∇f = (0, 0) sebagai titik datar lokal yang masih bisa berupa minimum, maksimum, atau pelana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kondisi stasioner sebagai kandidat puncak, lembah, atau bidang datar, lalu menyebutkan keterbatasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai syarat stasioner</li>
    <li>Kandidat puncak, lembah, atau titik pelana</li>
    <li>Contoh f(x, y) = x² + y² (lembah) vs x² − y² (pelana) di (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik dengan gradien nol disebut titik stasioner. Titik itu hanya kandidat, karena dapat berupa puncak, lembah, titik pelana, atau bagian bidang yang datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menafsirkan titik stasioner: (1) selesaikan ∇f(x, y) = (0, 0); (2) uji nilai fungsi di sekitar titik pada dua arah berbeda (misalnya sumbu x dan sumbu y); (3) bedakan lembah, puncak, atau pelana dari tanda selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² stasioner di (0, 0) dengan f(±1, 0) = 1 &gt; 0 dan f(0, ±1) = 1 &gt; 0 (lembah), sedangkan g(x, y) = x² − y² stasioner di (0, 0) dengan g(1, 0) = 1 dan g(0, 1) = −1 (pelana). Latihan: sebutkan titik stasioner f(x, y) = x² + 4y². Kunci: (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik secara sistematis; penentuan itu menjadi bahan Bab 13 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan permukaan pelana Bab 9 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik stasioner sebagai titik terendah tanpa memeriksa bentuk permukaannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh lawan: gradien nol tetapi bukan ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan lewat contoh lawan bahwa syarat ∇f = (0, 0) perlu tetapi tidak cukup untuk menjamin ekstrem lokal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang gradiennya nol di satu titik tetapi titik itu bukan ekstrem, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pelana sebagai lawan contoh</li>
    <li>Permukaan naik pada satu arah dan turun pada arah lain</li>
    <li>Contoh lawan f(x, y) = x² − y² di (0, 0) bernilai 1 dan −1 di sekitar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol tidak menjamin titik itu puncak atau lembah. Fungsi x² − y² memiliki gradien nol di titik asal, tetapi permukaannya naik pada arah x dan turun pada arah y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan titik stasioner bukan ekstrem: (1) verifikasi ∇f(x₀, y₀) = (0, 0); (2) pilih dua lintasan mendekati (x₀, y₀) yang memberi f &gt; f(x₀, y₀) dan f &lt; f(x₀, y₀); (3) simpulkan titik tersebut titik pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki ∇f(0, 0) = (0, 0) dengan f(0, 0) = 0, tetapi f(0,1; 0) = 0,01 &gt; 0 dan f(0; 0,1) = −0,01 &lt; 0, sehingga (0, 0) bukan ekstrem. Latihan: periksa titik asal pada f(x, y) = xy. Kunci: ∇f(0, 0) = (0, 0), tetapi f(1, 1) = 1 &gt; 0 dan f(1, −1) = −1 &lt; 0 sehingga bukan ekstrem (pelana).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang memiliki garis titik stasioner; seluruh contoh memiliki satu titik stasioner terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan kedua Buku 16 Bab 18. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik stasioner sebagai ekstrem karena gradiennya nol, tanpa memeriksa arah lain.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien nol di sepanjang garis</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kasus batas himpunan titik stasioner takterhingga yang membentuk garis atau kurva datar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gradien nol di sepanjang garis, lalu menjelaskan arti permukaan yang datar di daerah itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol pada seluruh garis</li>
    <li>Permukaan datar pada satu arah</li>
    <li>Contoh f(x, y) = y² memiliki gradien nol di sepanjang garis y = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian fungsi memiliki gradien nol di sepanjang garis, bukan hanya di satu titik. Permukaannya datar pada satu arah dan melengkung pada arah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika persamaan f_x = 0 dan f_y = 0 tidak menghasilkan titik tunggal: (1) cari hubungan peubah yang membuat kedua komponen nol bersamaan; (2) nyatakan himpunan solusinya sebagai garis atau kurva titik stasioner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = y² memiliki ∇f(x, y) = (0, 2y); menyamakan 2y = 0 memberi y = 0 untuk semua x, sehingga seluruh sumbu x (y = 0) adalah garis gradien nol. Latihan: cari himpunan gradien nol pada f(x, y) = x². Kunci: garis x = 0 (seluruh sumbu y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi himpunan stasioner yang lebih rumit; pembahasan dibatasi pada titik dan garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian kondisi stasioner. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menurunkan persamaan bidang singgung permukaan grafik z = f(x, y) secara langsung dari nilai fungsi dan kedua turunan parsialnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan bidang singgung permukaan grafik, lalu memeriksanya dengan titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk z = f(a, b) + f_x (x − a) + f_y (y − b)</li>
    <li>Pemeriksaan dengan titik singgung</li>
    <li>Contoh f(x, y) = x² + y² di (1, 2) memiliki bidang singgung z = 2x + 4y − 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan z = f(x, y) di titik (a, b) memiliki persamaan z sama dengan nilai fungsi ditambah kedua turunan parsial dikali selisih koordinatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk permukaan z = f(x, y) yang terdiferensialkan di (x₀, y₀): (1) hitung z₀ = f(x₀, y₀); (2) hitung f_x(x₀, y₀) dan f_y(x₀, y₀); (3) tulis z = z₀ + f_x(x₀, y₀)(x − x₀) + f_y(x₀, y₀)(y − y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 2) memberi z₀ = 5, f_x(1, 2) = 2, dan f_y(1, 2) = 4, sehingga bidang singgungnya z = 5 + 2(x − 1) + 4(y − 2) = 2x + 4y − 5. Latihan: susun bidang singgung f(x, y) = x²y − y² di (2, 1). Kunci: z = 4x + 2y − 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di titik yang tidak terdiferensialkan; titik seperti itu dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 3 dan permukaan grafik Bab 5 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan nilai fungsi pada ruas kanan, sehingga bidangnya bergeser ke titik asal.</p>

  </details>

  <details>
  <summary><h3>B. Membaca kemiringan bidang singgung</h3></summary>

  <p><strong>Catatan:</strong> Membaca koefisien x dan y pada persamaan bidang singgung sebagai kemiringan penampang pada arah sumbu koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kemiringan bidang singgung pada dua arah, lalu menghubungkannya dengan turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan pada arah x dan y</li>
    <li>Kesamaan kemiringan dengan turunan parsial</li>
    <li>Contoh bidang z = 4x + 4y − 6 pada f(x, y) = 2x² + y² di (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan bidang singgung pada arah x sama dengan turunan parsial terhadap x di titik itu, dan pada arah y sama dengan turunan parsial terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari bentuk eksplisit z = ax + by + c: (1) koefisien a = ∂z/∂x adalah kemiringan bidang pada arah sumbu x; (2) koefisien b = ∂z/∂y adalah kemiringan pada arah sumbu y; (3) keduanya harus sama dengan f_x(x₀, y₀) dan f_y(x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x, y) = 2x² + y² di (1, 2), f(1, 2) = 6, f_x = 4, dan f_y = 4, sehingga bidang singgungnya z = 4x + 4y − 6 yang bermiring 4 pada arah x dan 4 pada arah y. Latihan: baca kemiringan bidang singgung f(x, y) = √(x + 2y) di (1, 4). Kunci: kemiringan arah x = 1/6, kemiringan arah y = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah kemiringan miring; arah itu dihitung dengan turunan berarah Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan berarah Bab 3. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 bidang singgung dan hampiran linear; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kemiringan dari konstanta ruas kanan, padahal konstanta itu hanya menggeser bidang.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan bidang singgung dengan permukaan</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan ketinggian bidang singgung dan ketinggian permukaan di sekitar titik singgung untuk melihat kedekatan lokal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai bidang singgung dengan nilai permukaan di sekitar titik, lalu menjelaskan arah penyimpangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan nilai di titik singgung</li>
    <li>Penyimpangan yang membesar menjauh dari titik</li>
    <li>Contoh f(x, y) = x² + 2y² di sekitar (2, 1) dibanding bidang singgungnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung berimpit dengan permukaan di titik singgung dan menyimpang semakin jauh di titik lain. Pada permukaan yang melengkung ke atas, bidang singgungnya berada di bawah permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan bidang singgung L(x, y) dan f(x, y) di titik dekat (x₁, y₁): (1) hitung L(x₁, y₁); (2) hitung f(x₁, y₁); (3) hitung selisih f(x₁, y₁) − L(x₁, y₁) untuk melihat apakah permukaan melengkung di atas atau di bawah bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 2y² di (2, 1) bernilai 6 dengan bidang singgung L(x, y) = 4x + 4y − 6; di (2,1; 0,9) diperoleh L = 4(2,1) + 4(0,9) − 6 = 6,0 sedangkan f = 2,1² + 2(0,9)² = 6,03 (permukaan di atas bidang). Latihan: susun bidang singgung f(x, y) = x²y di (2, 1), lalu bandingkan nilai bidang singgung dan permukaan di (2,1; 0,9). Kunci: L(x, y) = 4x + 4y − 8, L(2,1; 0,9) = 4,0; f(2,1; 0,9) = 3,969.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat secara terukur; ukuran galat menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Buku 16 Bab 7. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.4 linearisasi dan bidang singgung; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bidang singgung berimpit dengan permukaan di semua titik, padahal hanya di titik singgung.</p>

  </details>

  <details>
  <summary><h3>D. Bidang singgung pada permukaan datar dan bola</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kasus khusus bidang singgung pada permukaan datar (identik dengan bidang itu sendiri) dan bola (tegak lurus jari-jari).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung pada permukaan datar dan pada belahan bola, lalu membedakan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung bidang datar sebagai bidang itu sendiri</li>
    <li>Bidang singgung belahan bola yang miring</li>
    <li>Contoh belahan bola z = √(9 − x² − y²) di (0, 0, 3) berbidang singgung z = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan datar, bidang singgungnya berimpit dengan permukaan itu sendiri. Pada belahan bola, bidang singgungnya miring dan hanya menyentuh di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk permukaan khusus: (1) jika f(x, y) = ax + by + c (bidang datar), bidang singgungnya di setiap titik tepat z = ax + by + c; (2) pada bola z = √(R² − x² − y²) di puncak (0, 0, R), f_x = f_y = 0 sehingga z = R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: belahan bola z = √(9 − x² − y²) di puncak (0, 0, 3) memiliki f_x(0, 0) = 0 dan f_y(0, 0) = 0, sehingga bidang singgungnya mendatar z = 3. Latihan: susun bidang singgung z = 3x + 2y di (1, 1). Kunci: z = 3x + 2y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di tepi belahan bola; di tepi itu turunan parsialnya tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bola Bab 2 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung belahan bola sebagai bidang mendatar di setiap titik, padahal kemiringannya berubah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bidang singgung tegak dan tidak ada</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi kegagalan bentuk eksplisit z = f(x, y) saat turunan parsial menuju takhingga sehingga bidang singgung menjadi tegak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan bidang singgung tegak atau tidak ada, lalu menjelaskan sebabnya dari turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial yang membesar tanpa batas</li>
    <li>Permukaan yang tidak dapat ditulis sebagai grafik di titik itu</li>
    <li>Contoh z = √(9 − x² − y²) di tepi x² + y² = 9 memiliki bidang singgung tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung tegak muncul bila kemiringannya membesar tanpa batas, dan bidang singgung tidak ada bila turunannya tidak terdefinisi. Kedua keadaan itu terjadi di tepi atau sudut permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendeteksi bidang singgung tegak pada z = f(x, y): (1) cek apakah penyebut f_x atau f_y menjadi 0 di titik batas; (2) bila kemiringan membesar tanpa batas sementara permukaan mulus secara implisit, nyatakan permukaan sebagai F(x, y, z) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = √(9 − x² − y²) memiliki f_x = −x / √(9 − x² − y²); saat (x, y) mendekati (3, 0), penyebut menuju 0 dan kemiringan takterbatas, menandakan bidang singgung tegak x = 3. Latihan: periksa bidang singgung z = √x di titik (0, 0). Kunci: bidang singgung tegak x = 0 (f_x = 1/(2√x) tak terdefinisi di x = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bentuk implisit untuk menangani titik tegak; bentuk itu menjadi bahan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung grafik. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 bidang singgung dan hampiran linear; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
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

  <p><strong>Catatan:</strong> Memperkenalkan gradien ruang ∇F = (F_x, F_y, F_z) untuk permukaan implisit F(x, y, z) = k sebagai arah normal permukaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien ruang dari permukaan implisit, lalu menghitungnya di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen turunan parsial F</li>
    <li>Penulisan F sebagai selisih fungsi dan konstanta</li>
    <li>Contoh F(x, y, z) = x² + y² + z² = 9 di (1, 2, 2) bergradien (2, 4, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien ruang permukaan implisit adalah vektor yang komponennya turunan parsial fungsi permukaan terhadap x, y, dan z. Permukaan ditulis sebagai F(x, y, z) = k (atau G(x, y, z) = F(x, y, z) − k = 0) agar seluruh suku berpeubah terbaca sebagai F dan ketiga komponennya dapat dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk permukaan implisit F(x, y, z) = k: (1) pisahkan suku berpeubah ke satu sisi dan konstanta ke sisi lain dalam bentuk F(x, y, z) = k (atau pindahkan semua suku ke satu sisi menjadi G(x, y, z) = 0); (2) hitung F_x, F_y, F_z; (3) susun ∇F(x₀, y₀, z₀) = (F_x, F_y, F_z) di titik permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + y² + z² = 9 memiliki F(x, y, z) = x² + y² + z² dan ∇F = (2x, 2y, 2z), sehingga di (1, 2, 2) nilainya ∇F(1, 2, 2) = (2, 4, 4). Latihan: susun gradien ruang permukaan x y z = 6. Kunci: ∇F(x, y, z) = (yz, xz, xy).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat ditulis sebagai F = 0 di sekitar titik; bentuk itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 12 dan bola Bab 2 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta ruas kanan sebagai komponen gradien, padahal konstanta tidak menurunkan apa pun.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan bidang singgung dari gradien ruang</h3></summary>

  <p><strong>Catatan:</strong> Menyusun persamaan bidang singgung permukaan implisit dari perkalian titik ∇F(P₀) · (r − r₀) = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan bidang singgung implisit, lalu memeriksanya dengan tiga titik koordinat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk F_x (x − a) + F_y (y − b) + F_z (z − c) = 0</li>
    <li>Pemeriksaan dengan tiga titik potong</li>
    <li>Contoh x² + 2y² + z² = 12 di (2, 2, 0) berbidang singgung x + 2y = 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan implisit memakai gradien ruang sebagai koefisien dan selisih koordinat titik singgung. Pemeriksaannya dilakukan dengan titik potong sumbu yang mudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bidang singgung F(x, y, z) = k di titik P₀(x₀, y₀, z₀): (1) pastikan F(x₀, y₀, z₀) = k; (2) hitung ∇F(P₀) = (A, B, C) ≠ (0, 0, 0); (3) tulis A(x − x₀) + B(y − y₀) + C(z − z₀) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + 2y² + z² = 12 di (2, 2, 0) memiliki ∇F(2, 2, 0) = (4, 8, 0), sehingga bidang singgungnya 4(x − 2) + 8(y − 2) + 0(z − 0) = 0 yang disederhanakan menjadi x + 2y = 6. Latihan: susun bidang singgung bola bergeser (x − 1)² + y² + z² = 9 di (1, 0, 3). Kunci: z = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di titik dengan gradien nol; titik itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bidang datar Bab 13 Buku 15. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan dengan tanda sama dengan nilai fungsi, padahal bidang singgung implisit memakai nol.</p>

  </details>

  <details>
  <summary><h3>C. Bidang singgung bola dan pemeriksaan jari-jari</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bidang singgung bola dengan memeriksa jarak dari pusat bola ke bidang singgung harus tepat sama dengan jari-jari R.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung bola, lalu memeriksa jarak pusat ke bidang itu sama dengan jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung bola di satu titik</li>
    <li>Jarak pusat ke bidang singgung sama dengan jari-jari</li>
    <li>Contoh bola x² + y² + z² = 25 di (3, 4, 0) berjarak 5 dari pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung bola berjarak sama dengan jari-jari dari pusat bola. Sifat itu menjadi pemeriksa kuat atas hasil bidang singgung yang disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bola x² + y² + z² = R² di (x₀, y₀, z₀): (1) susun bidang singgung x₀x + y₀y + z₀z = R²; (2) hitung jarak pusat (0, 0, 0) ke bidang d = |−R²| / √(x₀² + y₀² + z₀²); (3) pastikan d = R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola x² + y² + z² = 25 di (3, 4, 0) memiliki bidang singgung 3x + 4y = 25; jarak dari (0, 0, 0) adalah |−25| / √(3² + 4²) = 25/5 = 5, tepat sama dengan jari-jari bola. Latihan: periksa bidang singgung bola x² + y² + z² = 9 di (1, 2, 2). Kunci: bidang x + 2y + 2z = 9 berjarak 9/√(1+4+4) = 3 = R.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung pada elipsoid selain sebagai contoh rumus; pemeriksaan jari-jari hanya berlaku pada bola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bidang singgung benar tanpa memeriksa jaraknya, sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Bidang singgung silinder dan kerucut</h3></summary>

  <p><strong>Catatan:</strong> Menangani permukaan implisit silinder dan kerucut pada titik mulusnya menggunakan gradien ruang ∇F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung silinder dan kerucut, lalu membedakan bentuknya dari bidang singgung bola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung silinder yang sejajar sumbunya</li>
    <li>Bidang singgung kerucut yang miring</li>
    <li>Contoh silinder x² + z² = 9 di (3, 0, 0) berbidang singgung x = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung silinder memuat arah panjang silindernya, sedangkan bidang singgung kerucut miring mengikuti kemiringan permukaannya. Keduanya disusun dengan rumus gradien ruang yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk silinder atau kerucut mulus F(x, y, z) = 0: (1) hitung ∇F = (F_x, F_y, F_z) (peubah yang absen memberi turunan parsial 0); (2) pastikan ∇F(P₀) ≠ (0, 0, 0); (3) terapkan ∇F(P₀) · (P − P₀) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder x² + z² = 9 tidak memuat y sehingga ∇F = (2x, 0, 2z); di (3, 0, 0) diperoleh ∇F = (6, 0, 0) dan bidang singgung 6(x − 3) = 0 atau x = 3 yang sejajar sumbu y. Latihan: susun bidang singgung kerucut z² = x² + y² di (0, 3, 3). Kunci: y − z = 0 (atau z = y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang singgung di puncak kerucut; di puncak itu gradien ruangnya nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai silinder Bab 7 dan kerucut Bab 8 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung silinder sebagai bidang miring, padahal bidangnya sejajar sumbu panjang silinder.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: gradien ruang nol dan permukaan singular</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kondisi singular di mana ∇F = (0, 0, 0) di titik permukaan sehingga bidang singgung tunggal tidak ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik dengan gradien ruang nol, lalu menjelaskan mengapa bidang singgungnya tidak terjamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang nol pada titik singular</li>
    <li>Bidang singgung yang tidak dapat ditentukan</li>
    <li>Contoh puncak kerucut z² = x² + y² di (0, 0, 0) bergradien (0, 0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik dengan gradien ruang nol, rumus bidang singgung tidak memberi bidang yang terjamin. Titik seperti itu disebut singular, dan bentuk permukaan di sekitarnya perlu diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji titik singular pada F(x, y, z) = k: (1) pastikan titik memenuhi F(x₀, y₀, z₀) = k; (2) hitung ∇F(x₀, y₀, z₀); (3) jika seluruh komponen bernilai 0, persamaan 0·(x−x₀)+0·(y−y₀)+0·(z−z₀) = 0 merosot dan tidak mendefinisikan bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut x² + y² − z² = 0 di titik asal (0, 0, 0) memenuhi persamaan permukaan, tetapi ∇F = (2x, 2y, −2z) bernilai (0, 0, 0) di (0, 0, 0), sehingga puncak kerucut tidak memiliki bidang singgung. Latihan: periksa gradien ruang silinder x² + z² = 9 di (0, 0, 0). Kunci: ∇F(0, 0, 0) = (0, 0, 0), tetapi (0, 0, 0) bahkan tidak terletak pada silinder.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengklasifikasikan jenis singularitas; klasifikasi itu memerlukan turunan orde dua ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bidang singgung implisit. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menyatakan ulang persamaan bidang singgung sebagai fungsi hampiran linear L(x, y) di sekitar titik kerja (x₀, y₀).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun linearisasi permukaan di satu titik kerja, lalu menuliskannya sebagai fungsi dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk L(x, y) sebagai bidang singgung</li>
    <li>Titik kerja sebagai pusat linearisasi</li>
    <li>Contoh f(x, y) = 2x² + y² di (1, 1) memiliki linearisasi L(x, y) = 4x + 2y − 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Linearisasi permukaan adalah fungsi linear yang berimpit dengan bidang singgung di titik kerja. Fungsinya dipakai menghitung nilai pendekatan tanpa mengevaluasi rumus aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyusun linearisasi L(x, y) di (x₀, y₀): (1) hitung f(x₀, y₀), f_x(x₀, y₀), dan f_y(x₀, y₀); (2) tulis L(x, y) = f(x₀, y₀) + f_x(x₀, y₀)(x − x₀) + f_y(x₀, y₀)(y − y₀); (3) sederhanakan ke bentuk ax + by + c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x² + y² di titik kerja (1, 1) memiliki f(1, 1) = 3, f_x(1, 1) = 4, dan f_y(1, 1) = 2, sehingga L(x, y) = 3 + 4(x − 1) + 2(y − 1) = 4x + 2y − 3. Latihan: susun linearisasi f(x, y) = ln(x² + y²) di (1, 0). Kunci: L(x, y) = 2x − 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas linearisasi pada titik dengan turunan tak hingga; titik itu dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan pendekatan linear Buku 16 Bab 7. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 linearisasi dan diferensial; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 linearisasi dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan linearisasi tanpa nilai fungsi, sehingga hasilnya bukan bidang singgung.</p>

  </details>

  <details>
  <summary><h3>B. Memperkirakan nilai dengan linearisasi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan fungsi linearisasi L(x, y) untuk menaksir nilai f(x, y) pada titik tetangga yang sulit dihitung langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan nilai fungsi dengan linearisasi, lalu membandingkannya dengan nilai sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik dekat ke fungsi linear</li>
    <li>Perbandingan dengan nilai sebenarnya</li>
    <li>Contoh f(x, y) = √(x² + y²) di (3,02; 3,96) ditaksir 4,98 dari (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pendekatan diperoleh dengan memasukkan titik dekat ke fungsi linearisasi. Selisihnya terhadap nilai sebenarnya mengecil bila titiknya makin dekat ke titik kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperkirakan f(x₁, y₁): (1) pilih titik kerja dekat (x₀, y₀) yang mudah dihitung; (2) susun L(x, y) di (x₀, y₀); (3) hitung L(x₁, y₁) sebagai taksiran f(x₁, y₁).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = √(x² + y²) di titik kerja (3, 4), f(3, 4) = 5, f_x = 0,6, dan f_y = 0,8 sehingga L(x, y) = 5 + 0,6(x − 3) + 0,8(y − 4); di (3,02; 3,96) diperoleh taksiran L = 5 + 0,6(0,02) + 0,8(−0,04) = 4,98 (nilai asli ≈ 4,9802). Latihan: perkirakan nilai f(x, y) = e^x cos y di (0,05; 0,1) dengan linearisasi di (0, 0). Kunci: 1,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja yang paling tepat; titik kerja selalu diberikan pada soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 5. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 linearisasi dan diferensial; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 linearisasi dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai linearisasi di titik kerja yang jauh dari titik perkiraan, sehingga selisihnya besar.</p>

  </details>

  <details>
  <summary><h3>C. Membaca linearisasi sebagai perkiraan perubahan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan linearisasi dengan diferensial total Δf ≈ df = f_x Δx + f_y Δy untuk memperkirakan perubahan nilai fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca linearisasi sebagai perkiraan perubahan nilai, lalu menghubungkannya dengan diferensial total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan nilai sebagai jumlah dua suku</li>
    <li>Kesetaraan dengan diferensial total</li>
    <li>Contoh f(x, y) = 3x² + y² dari (1, 2) memberi perkiraan perubahan 6Δx + 4Δy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai yang diperkirakan linearisasi sama dengan diferensial total di titik kerja. Kedua cara itu memakai turunan parsial sebagai koefisien perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperkirakan perubahan Δf = f(x₀ + Δx, y₀ + Δy) − f(x₀, y₀): (1) hitung f_x(x₀, y₀) dan f_y(x₀, y₀); (2) hitung df = f_x(x₀, y₀)Δx + f_y(x₀, y₀)Δy; (3) gunakan Δf ≈ df untuk Δx, Δy kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 3x² + y² di (1, 2) memiliki f_x = 6 dan f_y = 4, sehingga perubahan dari (1, 2) ditaksir oleh df = 6Δx + 4Δy; untuk Δx = 0,05 dan Δy = −0,1 diperoleh df = 0,3 − 0,4 = −0,1. Latihan: tentukan perkiraan perubahan f(x, y) = x²y dari (2, 1) dengan Δx = 0,1 dan Δy = −0,1. Kunci: 0,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan besar; bentuk itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.4 linearisasi dan bidang singgung; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 linearisasi dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku kuadrat pada perkiraan, padahal linearisasi hanya memuat suku linear.</p>

  </details>

  <details>
  <summary><h3>D. Memilih titik kerja yang tepat</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kriteria pemilihan titik kerja (x₀, y₀): terdekat ke titik sasaran dan membuat evaluasi f, f_x, f_y tepat serta mudah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik kerja yang membuat perhitungan mudah, lalu memeriksa ketepatan perkiraannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kerja dengan nilai mudah dihitung</li>
    <li>Kedekatan titik kerja ke titik sasaran</li>
    <li>Contoh sasaran (2,02; 2,98) memakai titik kerja (2, 3) dengan jarak 0,028</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kerja dipilih agar nilainya mudah dihitung dan tetap dekat dengan titik sasaran. Kedua syarat itu menjaga perkiraan tetap sederhana sekaligus cukup tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memilih titik kerja (x₀, y₀) bagi sasaran (x₁, y₁): (1) cari koordinat bulat/sederhana terdekat ke (x₁, y₁); (2) hitung jarak √((x₁ − x₀)² + (y₁ − y₀)²) untuk meminimalkan galat kuadratik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sasaran (2,02; 2,98), jarak ke (2, 3) adalah √(0,02² + 0,02²) ≈ 0,028, jauh lebih kecil daripada jarak ke (0, 0) sebesar √(2,02² + 2,98²) ≈ 3,60, sehingga (2, 3) dipilih sebagai titik kerja. Latihan: pilih titik kerja untuk memperkirakan nilai f(x, y) = x²y di (3,01; 1,98). Kunci: (3, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja secara optimasi; pemilihan dilakukan dengan pemeriksaan kedekatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pemeriksaan taksiran Buku 16 Bab 14. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 linearisasi dan diferensial; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 linearisasi dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik kerja yang jauh agar angkanya bulat, sehingga perkiraannya menyimpang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perkiraan yang menyimpang jauh</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan batas keberlakuan hampiran linear: galat tumbuh sebanding kuadrat jarak saat titik sasaran menjauhi titik kerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan perkiraan linear menyimpang jauh, lalu menjelaskan sebabnya dari kelengkungan permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan besar pada permukaan yang melengkung kuat</li>
    <li>Pengaruh jarak titik sasaran dari titik kerja</li>
    <li>Contoh f(x, y) = x² + y² dari (1, 2) ke (3, 4) menyimpang 8 satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan linear menyimpang jauh bila titik sasaran berjauhan dari titik kerja atau permukaannya melengkung kuat. Pada keadaan itu nilai sebenarnya berbeda jauh dari nilai linearisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa penyimpangan hampiran linear: (1) hitung nilai linearisasi L(x₁, y₁); (2) hitung nilai sejati f(x₁, y₁); (3) hitung galat mutlak |f(x₁, y₁) − L(x₁, y₁)| yang umumnya sebanding dengan (Δx² + Δy²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² di titik kerja (1, 2), L(x, y) = 2x + 4y − 5; di titik jauh (3, 4), L(3, 4) = 6 + 16 − 5 = 17, sedangkan f(3, 4) = 9 + 16 = 25, sehingga menyimpang 8 satuan. Latihan: bandingkan perkiraan dan nilai sebenarnya untuk f(x, y) = x²y dari (1, 2) ke (3, 4). Kunci: L(3, 4) = 12, f(3, 4) = 36, galat = 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat terukur; batas itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian pendekatan linear. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 linearisasi dan diferensial; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 linearisasi dan diferensial.</p>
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

  <p><strong>Catatan:</strong> Menurunkan vektor normal permukaan grafik z = f(x, y) dengan mengubahnya menjadi F(x, y, z) = f(x, y) − z = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal permukaan grafik, lalu memeriksanya tegak lurus bidang singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (−f_x, −f_y, 1) sebagai vektor normal</li>
    <li>Pemeriksaan tegak lurus dengan bidang singgung</li>
    <li>Contoh permukaan z = x² + xy di (2, 1) memiliki normal (−5, −2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan z = f(x, y) memiliki komponen (−f_x, −f_y, 1) atau kelipatannya. Vektor itu tegak lurus bidang singgung di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk z = f(x, y) di (x₀, y₀, z₀): (1) hitung f_x(x₀, y₀) dan f_y(x₀, y₀); (2) susun vektor normal n = (−f_x(x₀, y₀), −f_y(x₀, y₀), 1) atau lawannya (f_x, f_y, −1); (3) cek tegak lurus terhadap arah singgung (1, 0, f_x) dan (0, 1, f_y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + xy di (2, 1, 6) memiliki f_x = 2x + y = 5 dan f_y = x = 2, sehingga normalnya n = (−5, −2, 1) dan n · (1, 0, 5) = −5 + 5 = 0 (tegak lurus bidang singgung). Latihan: susun normal permukaan z = x²y − y² di (2, 1). Kunci: (−4, −2, 1) atau (4, 2, −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tanda normal; kedua arah normal sama-sama sah karena hanya arahnya yang dibutuhkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan vektor dasar Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen normal sehingga arahnya tidak lagi tegak lurus permukaan.</p>

  </details>

  <details>
  <summary><h3>B. Vektor normal permukaan implisit</h3></summary>

  <p><strong>Catatan:</strong> Membaca vektor normal permukaan implisit F(x, y, z) = k langsung sebagai ∇F(x₀, y₀, z₀) dan mencocokkannya dengan koefisien bidang singgung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal permukaan implisit, lalu memeriksanya dengan bidang singgungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang sebagai vektor normal</li>
    <li>Pemeriksaan dengan persamaan bidang singgung</li>
    <li>Contoh x² + 2y² + 3z² = 6 di (1, 1, 1) memiliki normal (2, 4, 6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan implisit, gradien ruang langsung menjadi vektor normalnya. Komponennya sama dengan koefisien bidang singgung di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F(x, y, z) = k di P₀(x₀, y₀, z₀): (1) hitung ∇F(P₀) = (F_x(P₀), F_y(P₀), F_z(P₀)); (2) pastikan ∇F(P₀) ≠ (0, 0, 0); (3) vektor ini sejajar dengan koefisien (A, B, C) bidang singgung Ax + By + Cz = D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan x² + 2y² + 3z² = 6 di (1, 1, 1) memiliki ∇F = (2x, 4y, 6z) sehingga normalnya (2, 4, 6), sebanding dengan koefisien bidang singgung x + 2y + 3z = 6 yaitu (1, 2, 3). Latihan: susun normal permukaan x y z = 6 di (1, 2, 3). Kunci: (6, 3, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal permukaan di titik singular; titik itu dibahas pada Bab 6 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien ruang Bab 6 dan bidang singgung implisit Bab 6 Subbab B. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai F sebagai komponen normal, padahal komponennya turunan parsial F.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan persamaan garis normal</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan persamaan garis normal tegak lurus permukaan dalam bentuk parametrik maupun simetris melalui titik singgung dan vektor normal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan garis normal permukaan, lalu memeriksanya melalui titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis normal melalui titik singgung dengan arah normal</li>
    <li>Pemeriksaan dengan substitusi titik</li>
    <li>Contoh bola x² + y² + z² = 14 di (1, 2, 3) bergaris normal r(t) = (1+t, 2+2t, 3+3t)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis normal adalah garis yang melalui titik singgung dengan arah vektor normal permukaan. Persamaannya dapat ditulis dalam bentuk parametrik maupun bentuk simetris sebagai perbandingan selisih koordinat terhadap komponen normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui P₀(x₀, y₀, z₀) dengan vektor normal n = (a, b, c) ≠ (0, 0, 0): (1) tulis bentuk parametrik x = x₀ + at, y = y₀ + bt, z = z₀ + ct; (2) jika a, b, c ≠ 0, dapat ditulis simetris (x − x₀)/a = (y − y₀)/b = (z − z₀)/c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola x² + y² + z² = 14 di (1, 2, 3) memiliki normal (2, 4, 6) atau arah sederhana (1, 2, 3), sehingga garis normalnya x = 1 + t, y = 2 + 2t, z = 3 + 3t yang melewati pusat (0, 0, 0) saat t = −1. Latihan: tuliskan garis normal permukaan z = x² + y² di (1, 2). Kunci: x = 1 − 2t, y = 2 − 4t, z = 5 + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada bentuk parametrik dan simetris garis normal tanpa membahas reparametrisasi panjang busur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta garis dalam ruang Bab 13 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan garis normal dengan arah bidang singgung, sehingga garisnya terletak pada bidang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jarak titik ke permukaan sepanjang garis normal</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak tegak lurus dari sebuah titik luar Q ke bidang singgung di P₀ menggunakan proyeksi vektor QP₀ pada vektor normal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak sebuah titik ke permukaan sepanjang garis normal, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak sepanjang garis normal</li>
    <li>Penggunaan jarak titik ke bidang singgung sebagai pendekatan</li>
    <li>Contoh jarak (1, 1, 1) ke bidang singgung x² + 4y² + z² = 21 di (1, 2, 2) adalah 10/√69</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak sepanjang garis normal dari sebuah titik ke permukaan didekati oleh jarak titik itu ke bidang singgung. Pendekatan itu makin tepat bila titiknya makin dekat ke permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jarak titik Q(x₁, y₁, z₁) ke bidang singgung Ax + By + Cz = D: (1) ubah menjadi Ax + By + Cz − D = 0; (2) hitung d = |Ax₁ + By₁ + Cz₁ − D| / √(A² + B² + C²); (3) periksa bahwa Q pada bidang memberi d = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elipsoida x² + 4y² + z² = 21 di (1, 2, 2) memiliki bidang singgung x + 8y + 2z − 21 = 0; jarak titik (1, 1, 1) ke bidang itu adalah |1 + 8 + 2 − 21| / √(1² + 8² + 2²) = 10/√69 ≈ 1,20. Latihan: hitung jarak titik (0, 0, 0) ke bidang singgung bola x² + y² + z² = 16 di (0, 4, 0). Kunci: 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung jarak sesungguhnya ke permukaan lengkung; jarak itu memerlukan optimasi pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jarak ke bidang singgung sebagai jarak ke permukaan untuk titik yang jauh, padahal keduanya berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: normal nol pada permukaan singular</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa garis normal tidak terdefinisi ketika vektor normal bernilai nol di titik singular permukaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik dengan vektor normal nol, lalu menjelaskan akibatnya bagi garis normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang nol pada titik singular</li>
    <li>Garis normal yang tidak terdefinisi</li>
    <li>Contoh kerucut eliptis z² = 4x² + y² di (0, 0, 0) tidak memiliki garis normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan implisit sama dengan gradien ruangnya. Bila gradien itu nol, vektor normalnya nol dan garis normal tidak terdefinisi di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa keberlakuan garis normal di P₀: (1) hitung n = ∇F(P₀); (2) jika n = (0, 0, 0), tidak ada arah vektor taknol sehingga persamaan garis parametrik merosot menjadi satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut eliptis 4x² + y² − z² = 0 di (0, 0, 0) memiliki n = ∇F(0, 0, 0) = (8x, 2y, −2z)|_(0,0,0) = (0, 0, 0), sehingga persamaan garis normalnya merosot menjadi titik asal. Latihan: periksa normal silinder y² + z² = 4 di (0, 0, 0). Kunci: n(0, 0, 0) = (0, 0, 0) dan titik (0, 0, 0) tidak terletak pada silinder.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal sepihak di titik singular; pembahasan dibatasi pada pernyataan tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian normal permukaan. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Memperluas gradien ke fungsi tiga peubah f(x, y, z) sebagai vektor tiga komponen (f_x, f_y, f_z).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gradien fungsi tiga peubah, lalu menghitungnya di satu titik ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen turunan parsial</li>
    <li>Substitusi titik ruang</li>
    <li>Contoh f(x, y, z) = x²y + z³ di (2, 1, 2) bergradien (4, 4, 12)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi tiga peubah memiliki tiga komponen, yaitu turunan parsial terhadap x, y, dan z. Nilainya bergantung pada titik ruang yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi tiga peubah f(x, y, z): (1) hitung f_x, f_y, dan f_z secara terpisah; (2) susun ∇f = (f_x, f_y, f_z); (3) evaluasi ketiga komponen pada titik (x₀, y₀, z₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x²y + z³ memiliki ∇f = (2xy, x², 3z²), sehingga di (2, 1, 2) nilainya ∇f(2, 1, 2) = (2·2·1, 2², 3·2²) = (4, 4, 12). Latihan: hitung ∇f dari x y z di (1, 2, 3). Kunci: (6, 3, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan vektor gradien secara menyeluruh; medan itu menjadi bahan Buku 22–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan parsial Buku 16 Bab 12. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya dua komponen gradien ruang, sehingga arahnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Turunan berarah ruang dengan vektor arah bersatuan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung turunan berarah ruang dengan memastikan vektor arah berdimensi tiga telah dinormalkan menjadi vektor satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah fungsi tiga peubah, lalu memeriksa syarat vektor satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penormalan vektor arah ruang</li>
    <li>Perkalian titik dengan gradien tiga komponen</li>
    <li>Contoh f(x, y, z) = x² + y² + z² di (1, 2, 2) pada (2/3, 1/3, 2/3) memberi 16/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah fungsi tiga peubah dihitung dengan perkalian titik gradien tiga komponen dan vektor arah bersatuan. Vektor arah ruang dinormalkan dengan cara yang sama seperti vektor bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah ruang v = (v₁, v₂, v₃): (1) hitung ‖v‖ = √(v₁² + v₂² + v₃²); (2) bentuk vektor satuan u = v / ‖v‖; (3) hitung D_u f = ∇f · u = f_x u₁ + f_y u₂ + f_z u₃.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y, z) = x² + y² + z² di (1, 2, 2), ∇f(1, 2, 2) = (2, 4, 4); vektor arah v = (2, 1, 2) bernorma √(4 + 1 + 4) = 3 sehingga u = (2/3, 1/3, 2/3), dan D_u f = 2(2/3) + 4(1/3) + 4(2/3) = 16/3 ≈ 5,33. Latihan: hitung turunan berarah f = x y z di (1, 2, 3) pada arah (1, 0, 0). Kunci: 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan berarah Bab 3. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalkan vektor arah dengan menjumlahkan komponennya, sehingga vektornya tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>C. Arah tercepat pada ruang</h3></summary>

  <p><strong>Catatan:</strong> Menentukan arah kenaikan tercepat dan besar laju maksimum fungsi tiga peubah langsung dari ∇f / ‖∇f‖ dan ‖∇f‖.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kenaikan tercepat fungsi tiga peubah, lalu menyebutkan besar lajunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah gradien tiga komponen</li>
    <li>Besar laju sebagai norma gradien</li>
    <li>Contoh ∇f = (6, 2, 3) memberi arah tercepat (6/7, 2/7, 3/7) dan laju 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang, arah kenaikan tercepat tetap ditentukan oleh gradien, dan besar lajunya adalah norma gradien tiga komponen itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∇f(x₀, y₀, z₀) ≠ (0, 0, 0): (1) hitung laju kenaikan tercepat ‖∇f‖ = √(f_x² + f_y² + f_z²); (2) tentukan arah kenaikan tercepat u_maks = ∇f / ‖∇f‖; (3) arah penurunan tercepat adalah −u_maks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (6, 2, 3) memiliki norma ‖∇f‖ = √(36 + 4 + 9) = √49 = 7, sehingga arah kenaikan tercepatnya adalah u_maks = (6/7, 2/7, 3/7) dengan laju maksimum 7. Latihan: tentukan arah dan laju tercepat bila ∇f = (1, 2, 2). Kunci: arah (1/3, 2/3, 2/3), laju 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik dengan gradien nol; keadaan itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai pengganti norma tiga komponen.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan berarah pada medan suhu ruang</h3></summary>

  <p><strong>Catatan:</strong> Mengaplikasikan gradien ruang pada medan suhu T(x, y, z) untuk membaca arah pemanasan tercepat (+∇T) dan pendinginan tercepat (−∇T).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca turunan berarah pada medan suhu ruang, lalu menyimpulkan arah pendinginan pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi tiga posisi</li>
    <li>Arah penurunan suhu tercepat</li>
    <li>Contoh T(x, y, z) = 100 − x² − 2y² − z² di (1, 1, 1) mendingin tercepat ke arah (2, 4, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan suhu ruang, turunan berarah menyatakan laju perubahan suhu pada arah tertentu. Arah penurunan suhu tercepat berlawanan dengan gradien suhunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada medan suhu T(x, y, z): (1) hitung ∇T(x₀, y₀, z₀) sebagai arah pemanasan tercepat; (2) balik tanda menjadi −∇T untuk arah pendinginan tercepat; (3) normalkan vektor arah dan nyatakan laju dalam satuan suhu per satuan panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y, z) = 100 − x² − 2y² − z² memiliki ∇T = (−2x, −4y, −2z); di (1, 1, 1) nilainya ∇T = (−2, −4, −2), sehingga arah pendinginan tercepat adalah searah −∇T = (2, 4, 2) dengan vektor satuan (1/√6, 2/√6, 1/√6) dan laju penurunan √24 ≈ 4,90 °C/m. Latihan: tentukan arah pendinginan tercepat di (2, 0, 1). Kunci: searah (4, 0, 2), vektor satuan (2/√5, 0, 1/√5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas dan persamaan kalor; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan aplikasi Bab 10. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah perpindahan suhu sama dengan arah gradien, padahal panas bergerak berlawanan gradien.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: arah pada sumbu ruang dan gradien nol</h3></summary>

  <p><strong>Catatan:</strong> Menangani kasus batas arah sumbu ruang dan titik bergradien nol pada fungsi tiga peubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa turunan berarah pada arah sumbu ruang dan pada gradien nol, lalu menyimpulkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah sumbu yang menghasilkan turunan parsial</li>
    <li>Gradien nol yang membuat semua arah nol</li>
    <li>Contoh f(x, y, z) = x y z di (0, 0, 0) bergradien (0, 0, 0) dengan D_u f = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah pada arah sumbu ruang sama dengan turunan parsial yang bersangkutan. Bila gradiennya nol, turunan berarahnya nol pada semua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kasus batas tiga peubah: (1) pada arah sumbu (1, 0, 0), (0, 1, 0), (0, 0, 1), nilai D_u f berturut-turut sama dengan f_x, f_y, f_z; (2) bila ∇f = (0, 0, 0), maka D_u f = 0 untuk semua arah ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x y z memiliki ∇f = (yz, xz, xy); di (0, 0, 0) diperoleh ∇f(0, 0, 0) = (0, 0, 0) sehingga D_u f(0, 0, 0) = 0 pada setiap vektor satuan ruang. Latihan: hitung turunan berarah x y z di (1, 2, 3) pada arah (0, 0, 1). Kunci: 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan sudut khusus secara rinci; seluruh arah dihitung dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah ruang. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menerapkan gradien pada medan suhu T(x, y) untuk menentukan arah kenaikan suhu (+∇T) dan arah penurunan suhu tercepat (−∇T).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah perubahan suhu tercepat pada pelat, lalu menafsirkan lajunya dengan satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi dua posisi</li>
    <li>Arah perubahan tercepat sebagai gradien</li>
    <li>Contoh T(x, y) = 100 − x² − 4y² di (1, 1) mendingin tercepat ke arah (0,24; 0,97)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan suhu, arah perubahan tercepat ditentukan oleh gradien suhunya. Besar lajunya adalah norma gradien itu, dan satuannya derajat per satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan suhu T(x, y): (1) hitung ∇T(x₀, y₀) = (T_x, T_y); (2) arah pemanasan tercepat adalah +∇T / ‖∇T‖; (3) arah pendinginan tercepat adalah −∇T / ‖∇T‖ dengan laju −‖∇T‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − x² − 4y² di (1, 1) memiliki ∇T(1, 1) = (−2, −8), sehingga −∇T = (2, 8) dengan norma √68 ≈ 8,25 dan suhu turun tercepat pada arah (2/√68, 8/√68) ≈ (0,24; 0,97). Latihan: tentukan arah penurunan suhu tercepat di (2, 1). Kunci: (1/√5, 2/√5) ≈ (0,45; 0,89).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas dan konduksi; seluruh kasus dibatasi pada pembacaan gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah gradien sebagai arah panas mengalir, padahal panas mengalir berlawanan gradien.</p>

  </details>

  <details>
  <summary><h3>B. Medan potensial dan gaya</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan medan gaya konservatif dengan negatif gradien energi potensial (F = −∇V) dalam fisika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca medan potensial melalui gradiennya, lalu menyimpulkan arah gaya yang bekerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensial sebagai fungsi tiga posisi</li>
    <li>Arah gaya berlawanan gradien potensial</li>
    <li>Contoh V(x, y, z) = x² + y² + z² memberi F = −∇V = (−2x, −2y, −2z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan potensial memberi arah gaya melalui gradiennya, dengan gaya bergerak berlawanan arah gradien potensial. Pembacaan itu memakai gradien tiga komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari fungsi potensial V(x, y, z): (1) hitung gradien ∇V = (V_x, V_y, V_z); (2) tentukan medan gaya F = −∇V yang mengarah ke potensial lebih rendah; (3) besar gaya di titik itu adalah ‖∇V‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potensial V(x, y, z) = x² + y² + z² memiliki ∇V = (2x, 2y, 2z), sehingga gaya F = −∇V = (−2x, −2y, −2z) selalu berarah menuju titik asal (0, 0, 0). Latihan: tentukan arah gaya pada V = x² + 4y² + z² di (1, 1, 1). Kunci: (−2, −8, −2) atau vektor satuan (−1/√18, −4/√18, −1/√18).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hukum Newton dan energi mekanik; tafsir dibatasi pada arah gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien tiga komponen Bab 9. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut gaya searah gradien potensial, sehingga arahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi biaya bermasukan banyak</h3></summary>

  <p><strong>Catatan:</strong> Membaca laju perubahan fungsi biaya C(x, y) ketika dua masukan diubah serempak menurut arah vektor satuan u.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berarah fungsi biaya bermasukan banyak, lalu menafsirkan hasilnya sebagai laju biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya sebagai fungsi beberapa masukan</li>
    <li>Arah perubahan masukan yang diberikan</li>
    <li>Contoh C(x, y) = 4x + 6y + 0,5xy di (20, 10) pada arah (0,6; 0,8) memberi 18,2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi biaya bermasukan banyak dihitung turunan berarahnya pada arah perubahan masukan yang diberikan. Hasilnya menyatakan laju biaya per satuan panjang perubahan masukan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi biaya C(x, y) pada tingkat masukan (x₀, y₀): (1) hitung biaya marjinal C_x dan C_y untuk menyusun ∇C; (2) normalkan arah perubahan masukan u; (3) hitung laju biaya D_u C = ∇C · u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 4x + 6y + 0,5xy memiliki C_x = 4 + 0,5y dan C_y = 6 + 0,5x, sehingga di (20, 10) diperoleh ∇C = (9, 16) dan pada arah (0,6; 0,8) laju biayanya D_u C = 9(0,6) + 16(0,8) = 18,2. Latihan: hitung laju biaya pada arah (1, 0) di titik yang sama. Kunci: 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan arah yang paling murah; pemilihan itu memerlukan optimasi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir laju Buku 16 Bab 19. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Hoffmann, Bradley, Sobecki, &amp; Price, <em>Applied Calculus for Business, Economics, and the Social and Life Sciences</em> 11e, McGraw-Hill (2013), §7.2 analisis marjinal multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua komponen gradien tanpa menormalkan arah, sehingga lajunya tidak sesuai arah.</p>

  </details>

  <details>
  <summary><h3>D. Arah perubahan dengan laju nol pada model</h3></summary>

  <p><strong>Catatan:</strong> Menentukan arah perubahan proporsi masukan yang menjaga nilai model sesaat tetap (D_u C = 0) dengan mencari arah ortogonal terhadap ∇C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah perubahan yang membuat laju model nol, lalu menafsirkannya sebagai arah tanpa perubahan biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tegak lurus gradien</li>
    <li>Tafsir laju nol pada model biaya</li>
    <li>Contoh C(x, y) = 4x + 6y + 0,5xy di (20, 10) memberi laju nol pada arah (16, −9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah dengan laju nol adalah arah tegak lurus gradien model. Pada model biaya, arah itu menyatakan pergeseran masukan yang tidak mengubah biaya secara lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk laju perubahan sesaat nol pada model f(x, y): (1) hitung ∇f(x₀, y₀) = (a, b) ≠ (0, 0); (2) pilih arah tegak lurus (−b, a) atau (b, −a); (3) normalkan menjadi u sehingga D_u f = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), ∇C = (9, 16); arah (16, −9) memberi 9(16) + 16(−9) = 0, sehingga vektor satuan (16/√337, −9/√337) menjaga biaya tetap sesaat. Latihan: tentukan arah laju nol pada C(x, y) = 3x + 5y di titik mana pun. Kunci: (5/√34, −3/√34) atau (−5/√34, 3/√34).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah nol pada seluruh domain; hasil itu hanya berlaku lokal di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan berarah nol Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Hoffmann, Bradley, Sobecki, &amp; Price, <em>Applied Calculus for Business, Economics, and the Social and Life Sciences</em> 11e, McGraw-Hill (2013), §7.2 analisis marjinal multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan laju nol berlaku untuk semua titik, padahal arahnya bergantung titik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: model yang tidak dapat diturunkan di satu titik</h3></summary>

  <p><strong>Catatan:</strong> Menangani model terapan bertarif bertingkat yang memiliki sudut tajam sehingga turunan berarah hanya dibaca terpisah di kiri dan kanan batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali model yang tidak dapat diturunkan di satu titik, lalu memilih cara membaca yang tetap sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut tajam pada model biaya bertingkat</li>
    <li>Pembacaan pada titik di sekitar sudut</li>
    <li>Contoh C(x, y) bertarif batas 100 unit memberi ∇C(99, 10) = (10, 5) dan ∇C(101, 10) = (8, 5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian model memiliki sudut tajam akibat potongan harga atau batas kapasitas. Di titik sudut itu gradiennya tidak terdefinisi, sehingga pembacaan dilakukan pada titik di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada model sepotong-sepotong di batas x = b: (1) periksa apakah gradien kiri dan gradien kanan di x = b berbeda; (2) jika berbeda, evaluasi gradien pada dua titik uji x &lt; b dan x &gt; b secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk model biaya sepotong-sepotong C(x, y) = 10x + 5y (x ≤ 100) dan C(x, y) = 1000 + 8(x − 100) + 5y (x &gt; 100), terdapat sudut tajam di x = 100 sehingga gradien dibaca terpisah menjadi ∇C(99, 10) = (10, 5) dan ∇C(101, 10) = (8, 5). Latihan: untuk C(x, y) = 20x + 12y (x ≤ 50) dan C(x, y) = 1000 + 15(x − 50) + 12y (x &gt; 50), hitung gradien di (49, 10) dan (51, 10). Kunci: (20, 12) dan (15, 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sepihak secara formal; pembacaan dilakukan pada titik di kedua sisi sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi turunan berarah. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Hoffmann, Bradley, Sobecki, &amp; Price, <em>Applied Calculus for Business, Economics, and the Social and Life Sciences</em> 11e, McGraw-Hill (2013), §7.2 analisis marjinal multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menghitung gradien di titik sudut, sehingga hasilnya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Gradien, Turunan Berarah, dan Bidang Singgung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kekeliruan pada optimasi dan medan vektor; keduanya dibahas pada Buku 18 dan Buku 22–23.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada gradien, turunan berarah, dan bidang singgung. Setiap kekeliruan disertai pemeriksa sederhana agar dapat ditemukan sebelum jawaban dikumpulkan.</p>

  <details>
  <summary><h3>A. Vektor arah yang belum dinormalkan</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki kesalahan nilai turunan berarah yang sudah terlanjur dihitung tanpa menormalkan arah, dengan deteksi cepat lewat pertidaksamaan |D_u f| &gt; ‖∇f‖.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan vektor arah yang belum dinormalkan, lalu memperbaikinya dengan membagi normanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil yang terlipat panjang vektor arah</li>
    <li>Perbandingan dengan laju pada arah satuan</li>
    <li>Contoh s = 61 pada ∇f = (2, 3) dan arah (8, 15) terdeteksi melanggar ‖∇f‖ ≈ 3,61 lalu dikoreksi menjadi 61/17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan arah taksatuan terdeteksi seketika ketika hasil perkalian titik s = ∇f · v melampaui batas maksimum ‖∇f‖. Koreksi mundur dilakukan dengan membagi hasil mentah s oleh norma vektor arah ‖v‖ tanpa mengulang perkalian titik dari awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendeteksi dan mengoreksi mundur hasil mentah s = ∇f · v: (1) uji apakah |s| &gt; ‖∇f‖; (2) hitung faktor skala ‖v‖ = √(v₁² + v₂²); (3) peroleh nilai benar secara langsung via D_u f = s / ‖v‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∇f = (2, 3) (‖∇f‖ = √13 ≈ 3,61) dan arah v = (8, 15), hasil mentah s = 2(8) + 3(15) = 61 jelas melanggar batas 3,61; koreksi mundur dengan ‖v‖ = 17 memberi D_u f = 61/17 ≈ 3,59 ≤ 3,61. Latihan: koreksi hasil mentah 10 pada ∇f = (1, 2) dan arah (4, 3). Kunci: 10/5 = 2,0 (memenuhi 2,0 ≤ √5 ≈ 2,24).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penormalan pada arah ruang; caranya sama dengan satu komponen tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil dengan jumlah komponen arah, sehingga pembaginya salah.</p>

  </details>

  <details>
  <summary><h3>B. Komponen gradien yang tertukar</h3></summary>

  <p><strong>Catatan:</strong> Mencegah tertukarnya urutan komponen (f_x, f_y) saat menyusun vektor gradien ∇f.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan komponen gradien yang tertukar, lalu memperbaikinya dengan urutan turunan parsialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan komponen gradien terhadap x dan y</li>
    <li>Pemeriksaan dengan turunan berarah pada arah sumbu</li>
    <li>Contoh f(x, y) = x² + 3y memberi ∇f(1, 1) = (2, 3), bukan (3, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen gradien tersusun menurut urutan peubah, yaitu terhadap x lebih dahulu lalu terhadap y. Kekeliruan urutan membuat arah gradien menunjuk arah yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencegah tertukar komponen: (1) beri label eksplisit f_x di posisi pertama dan f_y di posisi kedua; (2) cek nilai f_x pada sumbu x dan f_y pada sumbu y sebelum melakukan operasi lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y memiliki f_x = 2x dan f_y = 3, sehingga ∇f = (2x, 3) dan di (1, 1) nilainya (2, 3), bukan (3, 2). Latihan: periksa gradien f(x, y) = 4x + y² di (2, 1). Kunci: ∇f(2, 1) = (4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi vektor baris dan kolom; komponen selalu ditulis berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar komponen setelah menghitung turunan berarah, sehingga hasil akhirnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Bidang singgung yang kehilangan nilai fungsi</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki kesalahan lupa memasukkan konstanta z₀ = f(x₀, y₀) dan pengurangan (x − x₀), (y − y₀) pada bidang singgung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan bidang singgung tanpa nilai fungsi, lalu memperbaikinya dengan menambahkan nilai di titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung yang melalui titik asal secara keliru</li>
    <li>Pemeriksaan dengan titik singgung</li>
    <li>Contoh f(x, y) = x² + 3y² di (2, 1) berbidang singgung z = 4x + 6y − 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung yang ditulis tanpa nilai fungsi akan melalui titik asal, bukan melalui titik singgung. Pemeriksaannya dilakukan dengan memasukkan titik singgung ke persamaan bidangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji kelengkapan persamaan bidang singgung: (1) substitusikan titik (x₀, y₀) ke persamaan bidang; (2) pastikan hasilnya tepat sama dengan z₀ = f(x₀, y₀); (3) jika tidak sama, perbaiki suku konstantanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + 3y² di (2, 1), f(2, 1) = 7, f_x = 4, dan f_y = 6; bidang yang benar adalah z = 7 + 4(x − 2) + 6(y − 1) = 4x + 6y − 7 (bernilai 7 di (2, 1)), bukan z = 4x + 6y yang bernilai 14. Latihan: perbaiki bidang singgung z = 4x + 2y untuk f(x, y) = x²y di (2, 1). Kunci: z = 4x + 4y − 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekeliruan tanda pada konstanta; pemeriksaan titik singgung sudah menangkapnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.4 linearisasi dan bidang singgung; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang konstanta karena tampak tidak perlu, sehingga bidangnya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan tanda pada arah penurunan</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kesalahan tanda sebagian (hanya membalik satu komponen) ketika membentuk arah penurunan tercepat −∇f / ‖∇f‖.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan tanda pada arah penurunan tercepat, lalu memperbaikinya dengan membalik kedua komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah penurunan sebagai negatif gradien</li>
    <li>Pembalikan tanda seluruh komponen</li>
    <li>Contoh ∇f = (8, 6) memberi arah penurunan tercepat (−0,8; −0,6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah penurunan tercepat adalah negatif dari arah kenaikan, sehingga seluruh komponennya berubah tanda. Membalik satu komponen saja memberi arah yang berbeda sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memastikan arah penurunan tercepat benar: (1) balik tanda semua komponen gradien secara serempak: −∇f = (−f_x, −f_y); (2) bagi dengan ‖∇f‖; (3) uji ∇f · u_min = −‖∇f‖ &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∇f = (8, 6) memiliki norma 10 dan arah penurunan tercepat u_min = (−0,8; −0,6); jika keliru menulis (0,8; −0,6), maka ∇f · u = 6,4 − 3,6 = +2,8 (malah naik). Latihan: perbaiki arah penurunan yang ditulis (−24/25, 7/25) untuk ∇f = (7, 24). Kunci: (−7/25, −24/25).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah dengan laju nol; arah itu tegak lurus gradien dan bukan penurunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab C dan Bab 4 Subbab A. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik satu komponen saja, sehingga arahnya berputar bukan berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum jawaban dikumpulkan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun daftar periksa lima langkah wajib sebelum jawaban gradien, turunan berarah, dan bidang singgung dinyatakan final.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban gradien sudah layak dikumpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan norma arah dan urutan komponen</li>
    <li>Pemeriksaan titik singgung dan tanda arah</li>
    <li>Contoh ∇f = (8, 15) pada arah (8/17, 15/17) lolos semua butir daftar periksa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memuat lima butir: urutan komponen, norma vektor arah, batas nilai |D_u f| ≤ ‖∇f‖, tanda arah, dan titik singgung. Kelimanya menangkap sebagian besar kekeliruan pada bab ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 5 butir: (1) cek urutan komponen (f_x, f_y); (2) cek ‖u‖ = 1 untuk turunan berarah; (3) cek |D_u f| ≤ ‖∇f‖; (4) cek tanda naik (+) vs turun (−); (5) cek titik singgung (x₀, y₀, z₀) memenuhi bidang singgung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∇f = (8, 15) dan u = (8/17, 15/17), ‖u‖ = 1 terpenuhi, D_u f = 17 sama dengan ‖∇f‖ = 17, dan tandanya positif sehingga lolos seluruh butir daftar periksa. Latihan: jalankan daftar periksa pada hasil arah penurunan (−0,8; −0,6) untuk ∇f = (4, 3). Kunci: ‖u‖ = 1, ∇f · u = −5 = −‖∇f‖ &lt; 0 (lolos).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Menggabungkan perhitungan gradien dan turunan berarah pada satu titik kerja secara berurutan dan terverifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien dan turunan berarah pada satu titik, lalu memeriksa hasilnya dengan batas norma gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai vektor dua komponen</li>
    <li>Turunan berarah dengan arah bersatuan</li>
    <li>Contoh f(x, y) = x² + 2y² di (1, 1) memberi ∇f = (2, 4) dan D_u f = 4,4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Butir gabungan meminta gradien lebih dahulu, lalu turunan berarah memakai arah bersatuan. Pemeriksaannya memakai batas bahwa laju tidak melebihi norma gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur terpadu satu titik: (1) hitung ∇f(x₀, y₀); (2) normalkan vektor arah menjadi u; (3) hitung D_u f = ∇f · u; (4) verifikasi |D_u f| ≤ ‖∇f‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 2y² di (1, 1) memiliki ∇f(1, 1) = (2, 4) bernorma √20 ≈ 4,47; pada arah u = (0,6; 0,8) diperoleh D_u f = 2(0,6) + 4(0,8) = 4,4 ≤ 4,47. Latihan: hitung turunan berarah di titik yang sama pada arah (0, 1). Kunci: 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan berarah tanpa memeriksa hasilnya terhadap norma gradien, sehingga kekeliruan besarnya lolos.</p>

  </details>

  <details>
  <summary><h3>B. Bidang singgung dan linearisasi pada satu titik</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan penyusunan bidang singgung z = L(x, y) dan pengecekan nilai di titik singgung dalam satu alur kerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung dan linearisasi, lalu memeriksa keduanya memberi nilai yang sama di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung sebagai grafik linearisasi</li>
    <li>Pemeriksaan nilai di titik kerja</li>
    <li>Contoh f(x, y) = x²y di (1, 2) berbidang singgung z = 4x + y − 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung dan linearisasi adalah dua penulisan untuk fungsi yang sama. Pemeriksaannya dilakukan dengan memasukkan titik kerja ke keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bidang singgung dan linearisasi: (1) hitung z₀ = f(x₀, y₀), f_x(x₀, y₀), f_y(x₀, y₀); (2) bentuk L(x, y) = z₀ + f_x(x − x₀) + f_y(y − y₀); (3) verifikasi L(x₀, y₀) = z₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y di (1, 2) memberi z₀ = 2, f_x = 2xy = 4, dan f_y = x² = 1, sehingga L(x, y) = 2 + 4(x − 1) + 1(y − 2) = 4x + y − 4 yang bernilai 4(1) + 2 − 4 = 2 di (1, 2). Latihan: susun bidang singgung f(x, y) = x y² di (2, 1). Kunci: z = x + 4y − 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat linearisasi; galat itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan linearisasi Bab 7. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 bidang singgung dan hampiran linear; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan linearisasi dengan koefisien tertukar, sehingga bidangnya bukan bidang singgung.</p>

  </details>

  <details>
  <summary><h3>C. Vektor normal dan garis normal pada satu titik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun vektor normal dan garis normal permukaan grafik secara langsung dari turunan parsial di satu titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor normal dan garis normal, lalu memeriksa keduanya saling sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal sebagai koefisien bidang singgung</li>
    <li>Garis normal dengan arah normal</li>
    <li>Contoh permukaan z = 2x² + 3y di (1, 2, 8) bernormal (−4, −3, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan menjadi koefisien bidang singgungnya dan sekaligus arah garis normalnya. Kedua hasil itu harus saling sesuai di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk z = f(x, y) di (x₀, y₀, z₀): (1) hitung f_x dan f_y di (x₀, y₀); (2) bentuk normal n = (−f_x, −f_y, 1); (3) tulis garis normal x = x₀ − f_x t, y = y₀ − f_y t, z = z₀ + t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = 2x² + 3y di (1, 2, 8) memiliki f_x(1, 2) = 4 dan f_y(1, 2) = 3, sehingga normalnya n = (−4, −3, 1) dan garis normalnya x = 1 − 4t, y = 2 − 3t, z = 8 + t. Latihan: susun normal dan garis normal permukaan z = x² + 2y di (2, 1). Kunci: normal (−4, −2, 1), garis x = 2 − 4t, y = 1 − 2t, z = 6 + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal pada permukaan implisit selain sebagai pembanding; bentuk itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal permukaan Bab 8. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda satu komponen normal, sehingga garis normalnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada permukaan implisit dan normal ruang</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan normal ruang dan turunan berarah fungsi tiga peubah pada permukaan implisit F(x, y, z) = k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung normal permukaan implisit dan turunan berarah ruang, lalu memeriksa hasilnya di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang sebagai bahan normal</li>
    <li>Turunan berarah dengan arah ruang bersatuan</li>
    <li>Contoh x² + 2y² + 4z² = 13 di (1, 2, 1) bernormal (2, 8, 8) dan D_i F = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Butir ini menggabungkan gradien ruang dengan turunan berarah tiga komponen. Pemeriksaannya memakai bidang singgung permukaan di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada F(x, y, z) = k di P₀: (1) hitung ∇F(P₀) sebagai vektor normal permukaan; (2) untuk laju F pada arah satuan u, hitung D_u F = ∇F(P₀) · u; (3) periksa bidang singgungnya ∇F(P₀) · (P − P₀) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan F(x, y, z) = x² + 2y² + 4z² = 13 di (1, 2, 1) memiliki normal ∇F(1, 2, 1) = (2, 8, 8), dan turunan berarah F pada arah (1, 0, 0) bernilai (2, 8, 8) · (1, 0, 0) = 2. Latihan: hitung turunan berarah pada arah (0, 0, 1) di titik yang sama. Kunci: 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sisa linearisasi ruang; sisa itu menjadi bahan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai normal Bab 8 dan turunan berarah ruang Bab 9. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen hilang.</p>

  </details>

  <details>
  <summary><h3>E. Soal berjenjang dengan pemeriksaan seragam</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyelesaian paket soal berjenjang dengan satu protokol pemeriksaan seragam di setiap butir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu set soal berjenjang, lalu memeriksa seluruh butir di satu titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenjang dari gradien sampai normal</li>
    <li>Pemeriksaan seragam di satu titik</li>
    <li>Contoh empat fungsi diuji seragam di (1, 1) dengan cek komponen dan norma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal berjenjang disusun dari gradien sampai garis normal, dan seluruh butir diperiksa di titik yang sama. Pemeriksaan seragam memudahkan pembandingan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol seragam soal berjenjang: (1) hitung ∇f di titik soal; (2) hitung norma ‖∇f‖; (3) turunkan bidang singgung dan normal; (4) verifikasi nilai titik singgung dan keortogonalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket empat butir untuk x² + y², x³ − y, x² + 2y², dan x y² di (1, 1) berturut-turut memberi gradien (2, 2), (3, −1), (2, 4), dan (1, 2) yang langsung teruji pada sumbu x dan y. Latihan: periksa gradien x y² di titik (1, 1). Kunci: (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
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

  <p><strong>Catatan:</strong> Menggunakan syarat perlu ∇f = (0, 0) sebagai penyaring awal calon titik optimum di bagian dalam domain sebelum uji lanjutan di Buku 18.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring titik calon optimum dengan syarat gradien nol, lalu menyebutkan keterbatasan penyaringan itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai syarat perlu</li>
    <li>Titik calon yang belum tentu optimum</li>
    <li>Contoh f(x, y) = x² + y² − 4x memberi calon tunggal ∇f(2, 0) = (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat gradien nol adalah syarat perlu, bukan syarat cukup, untuk titik optimum di dalam domain. Penyaringan itu memperkecil kandidat, tetapi jenis tiap kandidat belum ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyaring calon titik kritis interior: (1) hitung ∇f(x, y) = (f_x, f_y); (2) pecahkan sistem f_x = 0 dan f_y = 0; (3) catat juga titik di mana f_x atau f_y tidak ada sebagai calon tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x memiliki ∇f = (2x − 4, 2y); menyamakan 2x − 4 = 0 dan 2y = 0 menghasilkan calon tunggal (2, 0). Latihan: cari calon optimum f(x, y) = x² + 4y² − 2x. Kunci: (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis titik calon; penentuan itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan kondisi stasioner Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7 nilai ekstrem dan titik kritis; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7 masalah maksimum dan minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik calon sebagai titik optimum, padahal jenisnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Arah gerak menuju nilai yang lebih tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara numerik bahwa bergerak langkah kecil searah +∇f menaikkan nilai fungsi dan searah −∇f menurunkannya (prinsip pendakian gradien).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah gerak yang menaikkan nilai fungsi, lalu menjelaskan hubungannya dengan gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gerak searah gradien sebagai kenaikan</li>
    <li>Gerak berlawanan gradien sebagai penurunan</li>
    <li>Contoh f(x, y) = x² + y² dari (1, 1) naik dari 2 menjadi 2,42 di (1,1; 1,1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bergerak searah gradien menaikkan nilai fungsi, dan bergerak berlawanan gradien menurunkannya. Arah gerak itu menjadi dasar pencarian nilai optimum secara bertahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu langkah gradien dengan ukuran langkah α &gt; 0 kecil: (1) langkah naik x_baru = x₀ + α∇f(x₀); (2) langkah turun x_baru = x₀ − α∇f(x₀); (3) verifikasi f(x_baru) terhadap f(x₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (1, 1) bernilai 2 dengan ∇f(1, 1) = (2, 2); langkah α = 0,05 searah ∇f membawa ke (1,1; 1,1) dengan f(1,1; 1,1) = 2,42 &gt; 2. Latihan: hitung nilai fungsi di (0,9; 0,9) untuk fungsi yang sama. Kunci: 1,62.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan panjang langkah; panjang langkah menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan arah tercepat Bab 2. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7 masalah maksimum dan minimum; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7 nilai ekstrem dan titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Bergerak searah gradien untuk mencari nilai terkecil, sehingga nilainya justru naik.</p>

  </details>

  <details>
  <summary><h3>C. Titik optimum di dalam dan di batas domain</h3></summary>

  <p><strong>Catatan:</strong> Membedakan calon optimum di dalam domain (∇f = 0) dan titik batas domain ketika gradien tidak pernah nol di bagian dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pencarian titik optimum di dalam domain dari pencarian di batasnya, lalu menyebutkan alat untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol untuk titik di dalam</li>
    <li>Pemeriksaan batas secara terpisah</li>
    <li>Contoh f(x, y) = x + y pada cakram x² + y² ≤ 1 memiliki optimum di batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik optimum di dalam domain dicari dengan gradien nol, sedangkan titik optimum di batas dicari dengan memeriksa batas itu sebagai kurva. Kedua kemungkinan harus diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada domain tertutup D: (1) cari calon interior lewat ∇f = (0, 0); (2) jika tidak ada calon interior, seluruh ekstrem wajib berada di batas ∂D; (3) jika ada calon interior, tetap periksa batas ∂D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y memiliki ∇f = (1, 1) ≠ (0, 0) di mana-mana, sehingga tidak ada calon interior pada cakram x² + y² ≤ 1 dan nilai maksimumnya berada di batas (1/√2, 1/√2) bernilai √2. Latihan: periksa calon di dalam untuk f(x, y) = x² + y² pada cakram yang sama. Kunci: (0, 0) dengan nilai minimum 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pengali Lagrange untuk batas lengkung; batas yang dibahas masih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai ekstrem permukaan Bab 5 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7 optimasi multivariabel; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7 nilai ekstrem dan titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik di dalam saja lalu menyimpulkan nilai terbesar, padahal nilai itu dapat muncul di batas.</p>

  </details>

  <details>
  <summary><h3>D. Membaca permukaan level sebagai calon optimum</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan syarat kesejajaran gradien ∇f = λ∇g secara geometris melalui persinggungan kurva level f dengan kurva batas g = c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca permukaan level fungsi tiga peubah sebagai calon optimum, lalu menjelaskan perannya pada pencarian nilai optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan level yang saling bersinggungan</li>
    <li>Titik singgung sebagai calon optimum</li>
    <li>Contoh f(x, y) = x² + y² dengan batas x + y = 2 bersinggungan di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pencarian optimum dengan batasan, permukaan level yang bersinggungan dengan batas menunjukkan calon optimum. Gagasan itu menjadi dasar pengali Lagrange pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Membaca calon pada kendala g(x, y) = c: (1) hitung ∇f dan ∇g; (2) di titik singgung kurva level, ∇f sejajar ∇g sehingga f_x / g_x = f_y / g_y (atau ∇f = λ∇g); (3) gabungkan dengan g(x, y) = c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² dan batas g(x, y) = x + y = 2, ∇f = (2x, 2y) sejajar ∇g = (1, 1) saat x = y; substitusikan ke x + y = 2 menghasilkan calon (1, 1). Latihan: tentukan calon optimum f(x, y) = x² + y² dengan x + y = 4. Kunci: (2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pengali Lagrange; gagasan singgungan hanya dibaca secara gambar dan angka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta kurva level Bab 4 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7 optimasi multivariabel; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7 nilai ekstrem dan pratinjau §14.8 pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik potong batas dengan sumbu sebagai calon optimum, padahal singgungan yang menentukan.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan daftar calon untuk Buku 18</h3></summary>

  <p><strong>Catatan:</strong> Menyusun daftar calon lengkap (interior + batas) secara rapi sebagai input langsung bagi klasifikasi turunan kedua di Buku 18.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar calon optimum, lalu menandai alat yang akan menentukan jenis tiap calonnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar calon dari gradien nol dan batas</li>
    <li>Penandaan alat uji untuk tiap calon</li>
    <li>Contoh f(x, y) = x² + y² − 2x pada cakram memberi calon interior (1, 0) dan calon batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar calon memuat titik dalam dengan gradien nol dan titik batas yang mencurigakan. Tiap calon ditandai dengan alat uji yang akan dipakai pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menyusun daftar calon untuk Buku 18: (1) selesaikan ∇f = (0, 0) dan saring yang berada di interior domain; (2) catat calon batas tempat ∇f sejajar normal batas atau titik sudut batas; (3) kelompokkan keduanya untuk uji lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 2x pada cakram x² + y² ≤ 4 memiliki ∇f = (2x − 2, 2y) = (0, 0) di (1, 0) (interior) serta calon batas di (−2, 0) dan (2, 0) tempat ∇f sejajar (x, y). Latihan: susun daftar calon untuk f(x, y) = x² + 4y² pada cakram x² + y² ≤ 4. Kunci: interior (0, 0); batas (±2, 0) dan (0, ±2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menentukan jenis calon; seluruh daftar diserahkan ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian jalan menuju optimasi. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7 nilai ekstrem dan titik kritis; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7 masalah maksimum dan minimum.</p>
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

  <p><strong>Catatan:</strong> Menghitung selisih mutlak antara nilai sejati dan nilai linearisasi di sekitar titik kerja sebagai ukuran galat hampiran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan linear beserta galatnya, lalu menyatakan hasilnya dengan batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkiraan linear di titik kerja</li>
    <li>Galat sebagai selisih nilai sebenarnya</li>
    <li>Contoh f(x, y) = x³ − xy di (2,05; 0,98) memberi L = 6,59 dan galat bertanda +0,016</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat perkiraan linear adalah selisih antara nilai sebenarnya dan nilai perkiraan. Hasilnya dinyatakan sebagai nilai perkiraan beserta besar galatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengukur galat estimasi linear: (1) hitung L(x₁, y₁) di titik sasaran; (2) hitung nilai sejati f(x₁, y₁); (3) hitung galat bertanda ε = f(x₁, y₁) − L(x₁, y₁) untuk arah penyimpangan dan galat mutlak E = |ε| untuk besarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³ − xy di titik kerja (2, 1) memiliki f(2, 1) = 6, f_x = 11, dan f_y = −2, sehingga L(2,05; 0,98) = 6 + 11(0,05) − 2(−0,02) = 6,59; nilai sejati f(2,05; 0,98) = 6,606125 memberi galat bertanda ε = +0,016125 (E ≈ 0,016). Latihan: hitung perkiraan, nilai asli, dan galat bertanda untuk f(x, y) = x²y − y² di (2,1; 1,1) dari titik kerja (2, 1). Kunci: L = 3,6; f = 3,641; ε = +0,041.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan batas galat secara formal; galat dihitung langsung dari selisih nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai linearisasi Bab 7 dan pemeriksaan nilai Bab 5. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 hampiran linear dan galat; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 hampiran linear dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan galat tanpa tanda, padahal tanda galat menunjukkan arah penyimpangan.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat dari jarak titik ke titik kerja</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pola kuadratik galat: menggandakan jarak dari titik kerja membuat galat estimasi linear membesar sekitar empat kali lipat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir batas galat dari jarak titik ke titik kerja, lalu menjelaskan hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak titik ke titik kerja</li>
    <li>Batas galat yang membesar sebanding kuadrat jarak (r²)</li>
    <li>Contoh f(x, y) = 2x² + y² di (1, 1) memberi galat 0,02 pada jarak 0,1 dan 0,50 pada 0,5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat perkiraan linear untuk fungsi mulus membesar sebanding kuadrat jarak (r²) dari titik ke titik kerja. Makin jauh titiknya, makin besar kemungkinan penyimpangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan galat menurut jarak r = √(Δx² + Δy²): (1) amati suku sisa f − L yang berorde O(r²); (2) jika jarak dikalikan k, galat berubah sekitar k² kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = 2x² + y² di titik kerja (1, 1), galat tepatnya 2Δx² + Δy²; untuk Δx = 0,1, Δy = 0 (jarak 0,1) galatnya 0,02, sedangkan untuk Δx = 0,5, Δy = 0 (jarak 0,5) galatnya 0,50 (25 kali lebih besar). Latihan: bandingkan galat untuk Δx = 0,2 dan Δx = 0,4 (Δy = 0) pada fungsi yang sama. Kunci: 0,08 dan 0,32 (naik 4 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai konstanta pembanding tetap; batas galat hanya dinyatakan membesar sebanding kuadrat jarak (r²).</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan jarak ruang Bab 3 Buku 15. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 hampiran linear dan galat; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 hampiran linear dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat tetap untuk semua jarak, sehingga titik yang jauh diperkirakan terlalu tepat.</p>

  </details>

  <details>
  <summary><h3>C. Memilih titik kerja untuk galat terkecil</h3></summary>

  <p><strong>Catatan:</strong> Memilih titik kerja yang paling dekat dengan titik sasaran dan mudah dihitung secara eksak untuk menekan galat kuadratik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik kerja yang memberi galat lebih kecil, lalu memeriksanya dengan satu hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kerja terdekat sebagai pilihan utama</li>
    <li>Perbandingan galat dua titik kerja</li>
    <li>Contoh sasaran (1,9; 1,1) pada x² + xy lebih akurat memakai (2, 1) daripada (2; 1,5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kerja yang lebih dekat ke titik sasaran umumnya memberi galat lebih kecil. Pemeriksaannya dilakukan dengan membandingkan galat dari dua titik kerja berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan titik kerja optimal: (1) bandingkan jarak kuadrat r² = (x₁ − x₀)² + (y₁ − y₀)² dari beberapa kandidat titik kerja; (2) pilih titik kerja dengan r² terkecil yang nilai f, f_x, f_y-nya eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x, y) = x² + xy di (1,9; 1,1), titik kerja (2, 1) memberi galat |5,70 − 5,7| = 0,00 (tepatnya 5,70 − 5,7 = 0,00; f = 1,9² + 1,9·1,1 = 5,70 dan L = 6 + 5(−0,1) + 2(0,1) = 5,7), sedangkan (2; 1,5) memberi L = 7 + 5,5(−0,1) + 2(−0,4) = 5,65 dengan galat 0,05. Latihan: bandingkan jarak kuadrat titik kerja (1, 1) dan (2, 2) untuk sasaran (1,4; 1,4). Kunci: dari (1, 1) r² = 0,32; dari (2, 2) r² = 0,72 sehingga (1, 1) lebih baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik kerja secara sistematis; pemilihan dilakukan dengan perbandingan dua pilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemilihan titik kerja Bab 7. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.4 linearisasi dan bidang singgung; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 hampiran linear dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik kerja yang jauh tetapi angkanya bulat, sehingga galatnya besar.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan estimasi linear dengan diferensial total</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kesetaraan aljabar antara L(x₀ + Δx, y₀ + Δy) dan f(x₀, y₀) + df dalam satu perhitungan ganda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil estimasi linear dengan diferensial total, lalu menjelaskan mengapa keduanya sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan koefisien kedua cara</li>
    <li>Pemeriksaan satu titik sebagai bukti</li>
    <li>Contoh f(x, y) = x³ − y² di (1, 2) dengan Δx = Δy = 0,1 memberi −3,1 lewat kedua cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi linear dan diferensial total memakai koefisien yang sama, yaitu turunan parsial di titik kerja. Karena itu hasil keduanya identik bila titik dan perubahannya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua bentuk setara estimasi linear: (1) cara linearisasi L(x₀ + Δx, y₀ + Δy); (2) cara diferensial total f(x₀, y₀) + f_x(x₀, y₀)Δx + f_y(x₀, y₀)Δy; keduanya selalu menghasilkan bilangan identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x³ − y² di (1, 2) dengan Δx = 0,1 dan Δy = 0,1: lewat L(x, y) = 3x − 4y + 2 diperoleh L(1,1; 2,1) = −3,1, dan lewat diferensial diperoleh −3 + 3(0,1) − 4(0,1) = −3,1. Latihan: hitung kedua cara untuk f(x, y) = x² + y² di (1, 1) dengan Δx = Δy = 0,1. Kunci: kedua cara memberi 2,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbedaan penulisan; keduanya hanya berbeda dalam cara menyusun suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Buku 16 Bab 7. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 hampiran linear dan galat; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 hampiran linear dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua cara berbeda karena penulisannya berbeda, sehingga hasilnya dibandingkan secara keliru.</p>

  </details>

  <details>
  <summary><h3>E. Menyatakan hasil estimasi secara jujur</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan hasil perkiraan secara jujur dengan menyertakan nilai taksiran dan selang batas galatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hasil estimasi beserta batas galatnya, lalu menjelaskan arti batas itu bagi pembaca hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan hasil beserta batas galat</li>
    <li>Batas galat sebagai jaminan penyimpangan</li>
    <li>Contoh perkiraan 4,8 dengan batas galat 0,05 ditulis dalam selang [4,75; 4,85]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil estimasi dinyatakan sebagai nilai perkiraan beserta batas galatnya. Batas itu menjamin penyimpangan tidak melebihi nilai yang disebutkan selama titiknya berada dalam jarak yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format pelaporan estimasi jujur: (1) nyatakan nilai hampiran L; (2) nyatakan batas atas galat E_maks ≥ |f − L|; (3) tulis selang keyakinan deterministik [L − E_maks, L + E_maks].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perkiraan 4,8 dengan batas galat 0,05 dilaporkan sebagai 4,8 ± 0,05, yang berarti nilai sebenarnya berada di antara 4,75 dan 4,85. Latihan: tuliskan selang serupa untuk perkiraan 6,5 dengan batas galat 0,1. Kunci: 6,5 ± 0,1 atau di antara 6,4 dan 6,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penulisan angka penting secara rinci; batas galat sudah memberi gambaran ketelitian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian estimasi nilai. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 hampiran linear dan galat; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.4 hampiran linear dan galat.</p>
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

  <p><strong>Catatan:</strong> Memeriksa satuan fisik setiap komponen gradien sebagai [satuan keluaran] per [satuan masukan masing-masing].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan gradien, lalu menyimpulkan apakah hasilnya masuk akal untuk modelnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan tiap komponen gradien</li>
    <li>Perbandingan satuan komponen dengan peubahnya</li>
    <li>Contoh gradien suhu (2, 4) bersatuan °C/m pada arah x dan arah y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen gradien bersatuan satuan keluaran per satuan peubah yang bersangkutan. Satuan yang tidak sesuai menandakan kekeliruan penurunan atau penukaran komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa satuan ∇f = (f_x, f_y): (1) satuan f_x = [satuan f] / [satuan x]; (2) satuan f_y = [satuan f] / [satuan y]; (3) satuan turunan berarah sama bila satuan x dan y seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan suhu T (°C) terhadap posisi x, y (meter), ∇T = (2, 4) berarti laju 2 °C/m pada arah x dan 4 °C/m pada arah y. Latihan: tentukan satuan gradien biaya bila biaya bersatuan ribu rupiah dan kedua masukan bersatuan unit. Kunci: ribu rupiah per unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antar sistem; seluruh besaran memakai satuan yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan tafsir satuan Buku 16 Bab 19. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan gradien sama dengan satuan fungsi, padahal gradien adalah perbandingan.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan tanda gradien</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan intuisi tanda (naik = positif, turun = negatif) untuk menangkap kesalahan tanda komponen gradien pada model nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda tiap komponen gradien, lalu mencocokkannya dengan perilaku fungsi pada model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda komponen sebagai arah kenaikan</li>
    <li>Perbandingan dengan model yang diketahui</li>
    <li>Contoh biaya kuadratik C(x, y) = 50 + 3x² + 2xy + y² di (5, 4) bergradien (38, 18) &gt; 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda komponen gradien harus sesuai dengan perilaku fungsi yang diketahui. Bila model biaya naik terhadap kedua masukan, kedua komponen gradiennya seharusnya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan tanda gradien: (1) tentukan apakah f seharusnya naik atau turun saat peubah bertambah; (2) verifikasi tanda f_x dan f_y cocok dengan arah perubahan itu; (3) tinjau ulang turunan bila tandanya berlawanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) = 50 + 3x² + 2xy + y² di (5, 4) memiliki ∇C = (6x + 2y, 2x + 2y) = (38, 18) yang kedua komponennya positif, sesuai dengan biaya yang naik terhadap kedua masukan. Latihan: periksa tanda turunan parsial fungsi laba terhadap biaya bahan baku. Kunci: negatif (kenaikan biaya bahan menurunkan laba).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan tanda yang berubah di dalam domain; pemeriksaan dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif yang seharusnya ada, sehingga arah gradiennya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan geometris bidang singgung</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bidang singgung dengan dua syarat geometris: melewati titik singgung dan memiliki kemiringan yang tepat pada sumbu x dan y.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bidang singgung secara geometris, lalu menyimpulkan apakah bidangnya benar-benar menyinggung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung yang melalui titik singgung</li>
    <li>Kemiringan bidang yang sesuai turunan parsial</li>
    <li>Contoh z = 6x + 4y − 7 melewati (1, 2, 7) pada f(x, y) = 3x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung yang benar melalui titik singgung dan memiliki kemiringan yang sama dengan permukaan di dua arah utama. Kedua ciri itu cukup untuk pemeriksaan geometris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan geometris bidang singgung z = ax + by + c di (x₀, y₀): (1) cek ax₀ + by₀ + c = f(x₀, y₀); (2) cek a = f_x(x₀, y₀); (3) cek b = f_y(x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = 3x² + y² di (1, 2), f(1, 2) = 7, f_x = 6, dan f_y = 4, sehingga bidang singgungnya z = 6x + 4y − 7 yang tepat bernilai 6(1) + 4(2) − 7 = 7 di (1, 2) dengan kemiringan 6 dan 4. Latihan: periksa bidang singgung f(x, y) = x² − xy di (3, 1). Kunci: z = 5x − 3y − 6 bernilai 6 di (3, 1) dengan kemiringan 5 dan −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan gambar tiga dimensi; pemeriksaan memakai angka dan persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan kemiringan Bab 5 Subbab B. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.4 linearisasi dan bidang singgung; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.4 bidang singgung dan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik singgungnya saja tanpa memeriksa kemiringannya, sehingga bidang miring yang salah tetap lolos.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan kekoherensian arah normal</h3></summary>

  <p><strong>Catatan:</strong> Memastikan koherensi arah normal dengan memeriksa perkalian titiknya bernilai nol terhadap dua vektor arah bebas di bidang singgung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekoherensian arah normal dengan bidang singgung, lalu menyimpulkan apakah keduanya sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal sebagai koefisien bidang singgung</li>
    <li>Pemeriksaan perkalian titik dengan arah bidang</li>
    <li>Contoh normal (−8, −2, 1) pada z = 2x² + y² tegak lurus (1, 0, 8) dan (0, 1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal harus tegak lurus setiap arah pada bidang singgung. Pemeriksaan kekoherensian dilakukan dengan perkalian titik antara normal dan satu arah bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji vektor normal n = (n₁, n₂, n₃) terhadap bidang singgung z = z₀ + f_x(x − x₀) + f_y(y − y₀): (1) hitung n · (1, 0, f_x) = 0; (2) hitung n · (0, 1, f_y) = 0; (3) pastikan n ≠ (0, 0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = 2x² + y² di (2, 1, 9) memiliki f_x = 8, f_y = 2, dan normal n = (−8, −2, 1); uji n · (1, 0, 8) = −8 + 8 = 0 dan n · (0, 1, 2) = −2 + 2 = 0 (koheren). Latihan: periksa normal (3, 2, −1) terhadap arah (1, 0, 3) dan (0, 1, 2). Kunci: (3, 2, −1)·(1, 0, 3) = 0 dan (3, 2, −1)·(0, 1, 2) = 0 (tegak lurus).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normalisasi vektor normal; pemeriksaan hanya memerlukan hasil perkalian titik nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai normal permukaan Bab 8 dan bidang singgung Bab 5. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah yang tidak terletak pada bidang singgung, sehingga hasilnya bukan nol tanpa ada kekeliruan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pemeriksaan yang tidak dapat dipakai</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kapan pemeriksaan tanda atau satuan tidak informatif (seperti di titik gradien nol atau model nirdimensi) dan menggantinya dengan cek penampang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keadaan ketika pemeriksaan dimensi dan tanda tidak dapat dipakai, lalu memilih pemeriksaan pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model tanpa satuan yang jelas</li>
    <li>Titik dengan gradien nol yang tidak bertanda</li>
    <li>Contoh pada titik gradien nol pemeriksaan tanda diganti dengan uji penampang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan satuan tidak berlaku pada model tanpa satuan, dan pemeriksaan tanda tidak berlaku pada gradien nol. Dalam keadaan itu pemeriksaan diganti dengan pengecekan titik uji atau bentuk permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pemeriksaan standar tidak berlaku: (1) saat ∇f = (0, 0), ganti cek tanda gradien dengan evaluasi f pada penampang di sekitar titik; (2) pada model nirdimensi, gunakan cek batas rasio dan konsistensi aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² di (0, 0), ∇f = (0, 0) sehingga pemeriksaan tanda tidak bermakna; pemeriksaannya diganti dengan mengecek penampang z = x² dan z = y² di sekitar 0. Latihan: periksa konsistensi aljabar untuk f(x, y) = x³ − 3xy di (1, 1) pada arah (0,6; 0,8). Kunci: ∇f(1, 1) = (0, −3) bernorma 3, D_u f = −2,4 yang memenuhi |D_u f| ≤ ‖∇f‖.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; penggantian pemeriksaan dipilih sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Memetakan empat alat utama Buku 17 beserta jenis keluaran masing-masing agar tidak tertukar antara skalar, vektor, bidang, dan garis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan keluaran tiap alat, lalu memilih alat berdasarkan bentuk keluaran yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien menghasilkan vektor dua atau tiga komponen</li>
    <li>Turunan berarah menghasilkan bilangan</li>
    <li>Contoh g(x, y) = 2x² − y di (1, 3): D_u g = −1, ∇g = (4, −1), bidang z = 4x − y − 2, normal (−4, 1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien menghasilkan vektor, turunan berarah menghasilkan bilangan, bidang singgung menghasilkan persamaan bidang, dan normal menghasilkan vektor arah. Bentuk keluaran itu menentukan pilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran empat alat: (1) gradien ∇f → vektor pada domain; (2) turunan berarah D_u f → bilangan skalar; (3) bidang singgung → persamaan linear bidang; (4) normal → vektor atau persamaan garis ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada g(x, y) = 2x² − y di (1, 3) dengan g(1, 3) = −1, turunan berarah pada u = (0, 1) memberi skalar D_u g = −1, gradien memberi vektor ∇g = (4, −1), bidang singgung memberi bidang z = 4x − y − 2, dan normal memberi vektor ruang (−4, 1, 1). Latihan: untuk h(x, y) = x² + 3y di (2, 1), tentukan keluaran skalar pada arah (1, 0) dan keluaran vektor gradiennya. Kunci: skalar D_u h = 4, vektor ∇h = (4, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah alat baru; seluruh alat sudah dibangun pada bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien untuk pertanyaan yang meminta persamaan bidang, sehingga keluarannya tidak sesuai bentuk.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan gradien dengan bidang singgung</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa satu vektor gradien ∇f(x₀, y₀) = (f_x, f_y) langsung melahirkan bidang singgung maupun vektor normal permukaan z = f(x, y).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan gradien dengan bidang singgung, lalu memakainya memeriksa hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai koefisien bidang singgung</li>
    <li>Normal permukaan dari gradien ruang</li>
    <li>Contoh f(x, y) = x² + 2xy di (1, 2) bergradien (6, 2) dan normal (−6, −2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan grafik, gradien memberi kemiringan bidang singgung, sedangkan pada permukaan implisit gradien ruang memberi vektor normalnya. Kedua hubungan itu dipakai memeriksa hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari ∇f(x₀, y₀) = (a, b) dan z₀ = f(x₀, y₀): (1) bidang singgung langsung berbentuk z = z₀ + a(x − x₀) + b(y − y₀); (2) vektor normalnya langsung berbentuk n = (−a, −b, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 2xy di (1, 2) bernilai z₀ = 5 dengan ∇f(1, 2) = (6, 2); dari sini langsung diperoleh bidang singgung z = 5 + 6(x − 1) + 2(y − 2) = 6x + 2y − 5 dan normal (−6, −2, 1). Latihan: hubungkan gradien f(x, y) = x³ + y² di (1, 2) dengan bidang singgung dan normalnya. Kunci: ∇f = (3, 4) memberi z = 3x + 4y − 6 dan normal (−3, −4, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelengkungan permukaan; kelengkungan itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gradien sebagai normal permukaan grafik, padahal normalnya memiliki komponen ketiga.</p>

  </details>

  <details>
  <summary><h3>C. Gambar geometris tiap alat</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan ruang tempat tiap objek hidup: gradien di bidang domain xy, sedangkan bidang singgung dan normal di ruang tiga dimensi xyz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan kedudukan keempat alat pada satu titik, lalu menjelaskan arah masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien pada bidang domain</li>
    <li>Normal tegak lurus bidang singgung</li>
    <li>Contoh f(x, y) = x² + 3y di (2, 1): ∇f = (4, 3) di domain, bidang & normal di ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu titik, gradien digambar pada bidang domain, bidang singgung menempel pada permukaan, dan normal tegak lurus bidang itu. Turunan berarah dibaca sebagai proyeksi gradien pada arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Posisi geometris tiga objek: (1) ∇f(x₀, y₀) adalah panah 2D pada bidang xy tegak lurus kurva level; (2) bidang singgung adalah bidang datar 3D yang menempel di (x₀, y₀, z₀); (3) normal n adalah panah 3D tegak lurus bidang singgung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + 3y di (2, 1, 7), gradien (4, 3) tergambar di bidang xy, bidang singgung z = 4x + 3y − 4 menempel di (2, 1, 7), dan normal (−4, −3, 1) menjulang tegak lurus bidang itu di ruang. Latihan: bedakan dimensi tempat ketiga unsur berada untuk f(x, y) = x² + 4y di (1, 2). Kunci: ∇f = (2, 4) di bidang 2D; bidang z = 2x + 4y − 1 dan normal (−2, −4, 1) di ruang 3D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak penggambar; sketsa dibuat dari angka yang dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta penampang Bab 6 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar normal sejajar permukaan, sehingga gambarnya tidak sesuai definisi.</p>

  </details>

  <details>
  <summary><h3>D. Meninjau kembali hasil yang mencurigakan</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis hasil yang mencurigakan (seperti |D_u f| &gt; ‖∇f‖ atau titik singgung gagal masuk bidang) langsung ke sumber kesalahannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai hasil yang mencurigakan pada keempat alat, lalu menelusuri penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri hasil mencurigakan pada vektor, bilangan, dan persamaan</li>
    <li>Penelusuran dari keluaran ke alat</li>
    <li>Contoh D_u f = 11 saat ‖∇f‖ = √5 ≈ 2,24 menandakan arah belum dinormalkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil mencurigakan pada bab ini berbentuk vektor dengan panjang tidak wajar, bilangan yang melebihi norma gradien, atau persamaan bidang yang tidak melalui titik singgung. Penelusuran dimulai dari keluaran yang menyimpang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit gejala hasil mencurigakan: (1) jika |D_u f| &gt; ‖∇f‖, cek apakah vektor arah lupa dinormalkan; (2) jika titik singgung tidak memenuhi persamaan bidang, cek konstanta z₀ atau tanda (x − x₀); (3) jika n · v_singgung ≠ 0, cek tanda komponen normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperoleh D_u f = 11 padahal ‖∇f‖ = √5 ≈ 2,24 langsung menandakan vektor arah belum dinormalkan. Latihan: telusuri penyebab bidang singgung z = 3x + 2y yang tidak melalui titik singgung (0, 2, 1) pada f(x, y) = e^x + xy. Kunci: f_y(0, 2) = 0 (bukan 2) dan konstanta z₀ = 1 terlewat; bidang yang benar adalah z = 3x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan tiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 dan menutup rangkaian tinjauan bersama peta keputusan. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan pemakaian alat</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta keputusan satu halaman yang menghubungkan kata kunci soal dengan alat hitung dan pemeriksa pasangannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta keputusan pemakaian alat, lalu memeriksa hasilnya dengan alat kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pertanyaan pemilihan alat</li>
    <li>Pemeriksaan silang dengan alat kedua</li>
    <li>Contoh x² + 2y² + 4z² = 7 di (1, 1, 1) memberi normal (2, 4, 8) dan cek bidang 2(1)+4(1)+8(1) = 14</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memilih alat lewat tiga pertanyaan: bentuk keluaran yang diminta, dimensi ruangnya, dan ada atau tidaknya titik singgung. Pemeriksaan silang memakai alat kedua bila hasilnya dapat dihitung dua cara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta keputusan: (1) 'arah tercepat' → ∇f/‖∇f‖ (cek ‖u‖ = 1); (2) 'laju pada arah v' → D_u f = ∇f·(v/‖v‖) (cek |D_u f| ≤ ‖∇f‖); (3) 'bidang singgung/linearisasi' → rumus bidang/L (cek L(P₀) = z₀); (4) 'normal' → (−f_x, −f_y, 1) atau ∇F (cek n·v_singgung = 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada permukaan implisit x² + 2y² + 4z² = 7 di (1, 1, 1), peta keputusan memilih alat ∇F(1, 1, 1) = (2, 4, 8) dan bidang singgung 2x + 4y + 8z = 14, lalu pemeriksa silang menguji 2(1) + 4(1) + 8(1) = 14 serta (2, 4, 8)·(−2, 1, 0) = 0. Latihan: untuk h(x, y) = x³y di (1, 2) pada arah (3/5, 4/5), hitung D_u h dan jalankan pemeriksa batasnya. Kunci: ∇h(1, 2) = (6, 1) bernorma √37 ≈ 6,08; D_u h = 22/5 = 4,4 ≤ 6,08.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian tinjauan. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat tanpa memeriksa silang, sehingga kekeliruan pemilihan tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Aplikasi Lintas Topik: Gradien, Singgung, dan Normal Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal optimasi dan tanpa medan vektor; keduanya menjadi bahan Buku 18 dan Buku 22–23.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan cepat antara gradien, turunan berarah, bidang singgung, dan garis normal. Setiap butir memuat petunjuk bentuk keluaran yang mempersempit pilihan alat.</p>

  <details>
  <summary><h3>A. Memilih alat dari kata kunci soal</h3></summary>

  <p><strong>Catatan:</strong> Melatih identifikasi cepat alat kalkulus yang tepat dari kata kunci dalam soal lintas topik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat dari kata kunci soal, lalu menyebutkan keluarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci arah dan laju</li>
    <li>Kata kunci bidang dan normal</li>
    <li>Contoh f(x, y) = 3x² − xy di (2, 1) pada arah (3, 4) memberi D_u f = 5,0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata kunci arah dan laju menunjuk turunan berarah, sedangkan kata kunci bidang dan normal menunjuk bidang singgung serta garis normal. Pembacaan kata kunci mempercepat pemilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan kata kunci ke alat: (1) 'laju pada arah' → D_u f; (2) 'laju terbesar/arah tercepat' → ‖∇f‖ dan ±∇f/‖∇f‖; (3) 'persamaan bidang/hampiran' → bidang singgung; (4) 'tegak lurus/garis normal' → n dan r(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal "hitung laju perubahan f(x, y) = 3x² − xy di (2, 1) pada arah (3, 4)" dikenali dari kata kunci "laju pada arah", sehingga memakai turunan berarah: ∇f(2, 1) = (11, −2) dan u = (0,6; 0,8) memberi D_u f = 11(0,6) − 2(0,8) = 5,0. Latihan: pilih alat dan hitung nilai untuk soal "tentukan kemiringan terbesar permukaan z = x² + 3y² di (1, 1)". Kunci: norma gradien ‖∇f(1, 1)‖ = ‖(2, 6)‖ = √40 ≈ 6,32.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan kata kunci ganda; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh alat Bab 1 sampai Bab 10. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat dari angka pada soal, bukan dari kata kuncinya, sehingga keluarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Soal gabungan gradien dan normal</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan soal lintas-konsep antara gradien dan normal permukaan, seperti menentukan titik pada permukaan yang vektor normalnya sejajar vektor tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan gradien dan normal, lalu memeriksa keduanya saling sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai bahan normal</li>
    <li>Pemeriksaan tegak lurus dengan bidang singgung</li>
    <li>Contoh z = x² + 2y² di (1, 1) memberi gradien (2, 4) dan normal (−2, −4, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan gradien dan normal menghubungkan turunan parsial ∇f di bidang domain dengan vektor normal ruang n = (−f_x, −f_y, 1) untuk menentukan arah tegak lurus maupun mencari titik permukaan dengan orientasi normal tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungan gradien dan normal untuk z = f(x, y): (1) hitung ∇f(x, y) = (f_x, f_y) dan normal n = (−f_x, −f_y, 1); (2) jika diminta sejajar vektor target (a, b, c) dengan c ≠ 0, samakan rasio (−f_x)/a = (−f_y)/b = 1/c; (3) selesaikan koordinat titiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + 2y² di (1, 1, 3) memiliki gradien ∇f(1, 1) = (2, 4), sehingga vektor normalnya langsung terbaca n = (−2, −4, 1). Latihan: susun normal permukaan z = 2x² + y² di (1, 1). Kunci: (−4, −2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal permukaan implisit; bentuk itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan normal Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun normal dari gradien tanpa komponen ketiga, sehingga vektornya bukan normal permukaan.</p>

  </details>

  <details>
  <summary><h3>C. Soal gabungan turunan berarah dan bidang singgung</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan laju terbesar ‖∇f‖ dengan kemiringan bidang singgung pada permukaan linear maupun lengkung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan turunan berarah dan bidang singgung, lalu menjelaskan hubungan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju terbesar pada bidang singgung</li>
    <li>Arah tercepat sebagai bahan kemiringan</li>
    <li>Contoh z = 3x + 2y bergradien (3, 2) dan laju terbesar √13 di semua titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan berarah dan bidang singgung memberi dua sudut pandang atas kemiringan yang sama. Laju terbesar sama dengan norma gradien, yang menjadi kemiringan terjal bidang singgung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghubungkan D_u f dan bidang singgung: (1) hitung ∇f(x₀, y₀); (2) laju kenaikan maksimum permukaan adalah ‖∇f‖ yang juga sama dengan kemiringan tercuram bidang singgungnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan bidang z = 3x + 2y memiliki ∇f = (3, 2) di setiap titik, sehingga laju terbesarnya √(3² + 2²) = √13, tepat sama dengan kemiringan bidang singgungnya sendiri. Latihan: tentukan laju terbesar z = x + 2y. Kunci: √5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut kemiringan bidang secara trigonometri; pembahasan memakai laju saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan berarah Bab 3 dan bidang singgung Bab 5. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen gradien sebagai laju terbesar, sehingga nilainya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan permukaan implisit</h3></summary>

  <p><strong>Catatan:</strong> Memecahkan soal permukaan implisit F(x, y, z) = k untuk memperoleh vektor normal, bidang singgung, dan garis normal sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal permukaan implisit dengan memilih gradien ruang, lalu memeriksa hasilnya dengan titik singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien ruang untuk permukaan F = 0</li>
    <li>Pemeriksaan bidang singgung dengan titik singgung</li>
    <li>Contoh elipsoida 2x² + y² + 3z² = 9 di (1, 2, 1) bernormal (4, 4, 6) dan bidang 2x + 2y + 3z = 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan implisit ditangani dengan gradien ruang, bukan dengan gradien fungsi dua peubah. Pemeriksaannya memakai titik singgung pada bidang singgung yang disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur soal permukaan implisit F(x, y, z) = k di P₀: (1) cek F(P₀) = k; (2) hitung normal n = ∇F(P₀); (3) susun bidang singgung n · (P − P₀) = 0; (4) tulis garis normal P₀ + t n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elipsoida 2x² + y² + 3z² = 9 di (1, 2, 1) memiliki ∇F = (4x, 2y, 6z), sehingga normalnya n = (4, 4, 6) dan bidang singgungnya 4(x − 1) + 4(y − 2) + 6(z − 1) = 0 atau 2x + 2y + 3z = 9. Latihan: susun bidang singgung elipsoida 3x² + y² + 2z² = 14 di (1, 3, 1). Kunci: 3x + 3y + 2z = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik singular permukaan implisit; titik itu dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien ruang Bab 6 dan normal implisit Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen normal hilang.</p>

  </details>

  <details>
  <summary><h3>E. Soal berjenjang dengan satu pemeriksa akhir</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan soal lintas topik berjenjang dengan satu pemeriksa akhir untuk memastikan konsistensi semua jawaban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu set soal lintas topik, lalu memeriksa seluruhnya dengan satu daftar periksa akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenjang dari gradien sampai soal implisit</li>
    <li>Pemeriksa akhir berupa titik uji</li>
    <li>Contoh empat soal lintas fungsi diuji dengan satu daftar periksa akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal berjenjang lintas topik dikerjakan berurutan, lalu seluruh hasilnya diperiksa dengan satu daftar periksa akhir. Daftar itu memuat titik uji, tanda, dan bentuk keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksa akhir soal berjenjang: (1) cek titik awal berada pada permukaan; (2) cek ‖u‖ = 1 dan |D_u f| ≤ ‖∇f‖; (3) cek titik singgung memenuhi bidang singgung; (4) cek normal tegak lurus bidang singgung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket soal berisi g(x, y) = x²y di (2, 1) (∇g = (4, 4), bidang singgung z = 4x + 4y − 8 bernilai 4 di (2, 1)) dan 2x² + y² + 3z² = 9 di (1, 2, 1) (normal (4, 4, 6) tegak lurus arah singgung (−1, 1, 0) dengan hasil kali titik 0) lulus pemeriksaan silang. Latihan: periksa apakah bidang singgung x + 3y + z = 9 pada elipsoida x² + 3y² + 2z² = 18 melalui (2, 2, 1) dan normalnya sejajar (1, 3, 1). Kunci: 2 + 3(2) + 1 = 9 (memenuhi) dan normal (4, 12, 4) = 4(1, 3, 1) (sejajar).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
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

  <p><strong>Catatan:</strong> Memulai studi kasus terpadu pada model suhu paraboloid T(x, y) = 100 − x² − 2y² dengan menghitung nilai suhu, gradien, dan arah pendinginan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis suhu pada permukaan paraboloid di satu titik, lalu menyimpulkan arah pendinginan tercepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi dua posisi pada paraboloid</li>
    <li>Gradien suhu sebagai arah perubahan tercepat</li>
    <li>Contoh T(2, 1) = 94, ∇T(2, 1) = (−4, −4), arah pendinginan (1/√2, 1/√2) ≈ (0,71; 0,71)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pada permukaan paraboloid ditulis sebagai fungsi dua posisi dengan suku kuadrat negatif. Gradien suhunya menunjuk arah kenaikan tercepat, dan arah berlawanannya adalah arah pendinginan tercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada studi kasus T(x, y) = 100 − x² − 2y²: (1) hitung T(x₀, y₀); (2) hitung ∇T = (−2x, −4y); (3) tentukan arah pendinginan tercepat u_dingin = −∇T / ‖∇T‖ dengan laju −‖∇T‖.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (2, 1), T(2, 1) = 100 − 4 − 2 = 94 dan ∇T(2, 1) = (−4, −4), sehingga −∇T = (4, 4) bernorma √32 = 4√2 ≈ 5,66 dan pendinginan tercepat berada pada arah (1/√2, 1/√2) ≈ (0,71; 0,71). Latihan: tentukan arah pendinginan tercepat di (1, 2). Kunci: −∇T = (2, 8), arah (1/√17, 4/√17) ≈ (0,24; 0,97).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perpindahan panas; seluruh tafsir dibatasi pada pembacaan gradien.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 dan aplikasi medan suhu Bab 10. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut arah gradien sebagai arah pendinginan, padahal pendinginan berada pada arah berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Bidang singgung dan garis normal pada titik khas</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi studi kasus paraboloid suhu dengan menyusun bidang singgung untuk hampiran suhu lokal dan garis normal permukaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang singgung dan garis normal permukaan suhu, lalu menafsirkan kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang singgung pada titik khas</li>
    <li>Garis normal tegak lurus bidang singgung dengan proyeksi sejajar −∇T</li>
    <li>Contoh di (2, 1, 94) bidang singgung z = 106 − 4x − 4y dan garis normal berarah (4, 4, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang singgung permukaan suhu memberi gambaran kemiringan suhu di sekitar titik. Garis normal tegak lurus bidang singgung permukaan suhu, dan proyeksinya pada bidang domain-xy sejajar dengan arah penurunan suhu tercepat (−∇T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk permukaan z = T(x, y) di (x₀, y₀, z₀): (1) tulis bidang singgung z = z₀ + T_x(x − x₀) + T_y(y − y₀); (2) tulis normal n = (−T_x, −T_y, 1); (3) bentuk garis normal x = x₀ − T_x t, y = y₀ − T_y t, z = z₀ + t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T(x, y) = 100 − x² − 2y² di (2, 1, 94) dengan T_x = −4 dan T_y = −4, bidang singgungnya z = 94 − 4(x − 2) − 4(y − 1) = 106 − 4x − 4y dan garis normalnya x = 2 + 4t, y = 1 + 4t, z = 94 + t (berarah (4, 4, 1)). Latihan: susun bidang singgung permukaan T di (1, 2). Kunci: z = 109 − 2x − 8y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelengkungan permukaan suhu; kelengkungan itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun bidang singgung tanpa nilai fungsi, sehingga bidangnya tidak melalui titik kerja.</p>

  </details>

  <details>
  <summary><h3>C. Analisis arah pada beberapa titik sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan besar perubahan suhu ‖∇T‖ di beberapa titik pengamatan sekaligus untuk menentukan lokasi paling curam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis arah perubahan suhu di beberapa titik, lalu membandingkan titik mana yang paling cepat berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien di beberapa titik</li>
    <li>Perbandingan norma gradien</li>
    <li>Contoh di (1, 0), (2, 1), dan (0, 2) nilai ‖∇T‖ adalah 2, √32, dan 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma gradien di beberapa titik menunjukkan titik mana yang perubahannya paling cepat. Arah perubahannya dibaca dari arah gradien di titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis multi-titik: (1) hitung ∇T di tiap titik; (2) hitung norma ‖∇T‖ = √(T_x² + T_y²) di masing-masing titik; (3) urutkan dari ‖∇T‖ terbesar untuk menemukan titik dengan perubahan paling curam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T(x, y) = 100 − x² − 2y², gradien di (1, 0), (2, 1), dan (0, 2) berturut-turut (−2, 0), (−4, −4), dan (0, −8) dengan norma 2, √32 ≈ 5,66, dan 8, sehingga (0, 2) paling cepat berubah. Latihan: bandingkan norma gradien di (1, 1) dan (2, 0). Kunci: di (1, 1) bernorma √20 ≈ 4,47; di (2, 0) bernorma 4, sehingga (1, 1) lebih curam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah optimum global; analisis dibatasi pada titik yang diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.6 turunan berarah dan gradien; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan besar komponen tunggal sebagai ganti norma, sehingga titik tercepat keliru.</p>

  </details>

  <details>
  <summary><h3>D. Kasus perbandingan dua model suhu</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan sensitivitas dua model suhu berbeda (T₁ vs T₂) di titik uji yang sama menggunakan norma gradien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua model suhu pada titik yang sama, lalu menyimpulkan model mana yang lebih cepat berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua model dengan koefisien berbeda</li>
    <li>Perbandingan norma gradien</li>
    <li>Contoh di (2, 1), T₁ bernorma √32 sedangkan T₂ = 100 − 2x² − y² bernorma √68</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua model suhu dengan koefisien berbeda dapat dibandingkan melalui norma gradiennya di titik yang sama. Model dengan koefisien lebih besar pada arah yang dominan berubah lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan dua model T₁ dan T₂ di (x₀, y₀): (1) hitung ∇T₁(x₀, y₀) dan ∇T₂(x₀, y₀); (2) bandingkan ‖∇T₁‖ dan ‖∇T₂‖; (3) model dengan norma lebih besar memiliki laju perubahan spasial lebih curam di titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (2, 1), model T₁ = 100 − x² − 2y² memiliki ∇T₁ = (−4, −4) dengan norma √32 ≈ 5,66, sedangkan model T₂ = 100 − 2x² − y² memiliki ∇T₂ = (−8, −2) dengan norma √68 ≈ 8,25 sehingga T₂ berubah lebih curam. Latihan: bandingkan norma gradien T₁ dan T₂ di (1, 2). Kunci: ‖∇T₁(1, 2)‖ = ‖(−2, −8)‖ = √68 ≈ 8,25; ‖∇T₂(1, 2)‖ = ‖(−4, −4)‖ = √32 ≈ 5,66 (T₁ lebih curam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan model terbaik; perbandingan dibatasi pada laju perubahan di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta arah tercepat Bab 2. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai suhu sebagai ganti norma gradien, padahal yang dibandingkan laju perubahannya.</p>

  </details>

  <details>
  <summary><h3>E. Laporan analisis model singkat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh temuan analisis model (nilai, gradien, arah pendinginan, bidang singgung, dan uji sumbu) dalam format laporan ringkas siap pakai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan analisis model singkat, lalu memeriksa kelengkapan bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian model, perhitungan, tafsir, dan pemeriksaan</li>
    <li>Pemeriksaan kelengkapan laporan</li>
    <li>Contoh laporan suhu di (2, 1) memuat nilai 94, ∇T = (−4, −4), arah (0,71; 0,71), dan cek sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis memuat empat bagian utama (model, perhitungan, tafsir, dan pemeriksaan) yang dijabarkan ke dalam lima unsur isi. Laporan yang lengkap dapat dibaca ulang tanpa membuka catatan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur empat bagian dijabarkan ke dalam 5 unsur isi: (1) bagian model: nilai model T(P₀); (2) bagian perhitungan: vektor gradien ∇T(P₀) dan ‖∇T(P₀)‖ serta (3) bidang singgung/linearisasi; (4) bagian tafsir: arah naik/turun tercepat bersatuan; (5) bagian pemeriksaan: verifikasi arah sumbu (1, 0) dan (0, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan titik (2, 1) pada T(x, y) = 100 − x² − 2y² mencatat T = 94, ∇T = (−4, −4), laju maksimum 4√2 ≈ 5,66, arah pendinginan (0,71; 0,71), bidang singgung z = 106 − 4x − 4y, dan cek D_(1,0)T = −4, D_(0,1)T = −4. Latihan: susun poin nilai, gradien, dan arah pendinginan untuk titik (1, 2). Kunci: T(1, 2) = 91, ∇T(1, 2) = (−2, −8), arah pendinginan tercepat (1/√17, 4/√17) ≈ (0,24; 0,97).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup Buku 17. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.6 turunan berarah dan vektor gradien; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.6 turunan berarah dan gradien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak tertangkap.</p>

  </details>

</details>
