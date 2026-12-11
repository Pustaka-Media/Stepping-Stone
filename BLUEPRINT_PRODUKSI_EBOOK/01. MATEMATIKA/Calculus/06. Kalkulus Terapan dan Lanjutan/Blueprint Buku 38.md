<h1>Kalkulus Variasi</h1>

<p><strong>Catatan:</strong> Batas: kalkulus variasi tingkat pengantar — persamaan Euler-Lagrange dan masalah klasik; optimasi fungsi satu peubah menjadi milik Buku 05 dan optimasi peubah banyak menjadi milik Buku 18, persamaan diferensial menjadi milik Buku 35–37, sisi teoretis tingkat lanjut tidak dibahas.</p>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memperkenalkan pencarian fungsi optimal lewat kalkulus variasi. Rangkaiannya meliputi pergeseran dari optimasi angka ke optimasi fungsi, ruang fungsi dan variasi kecil, masalah dasar dengan batas tetap, persamaan Euler-Lagrange, identitas Beltrami, koordinat siklik, penyelesaian awal, ujung bebas dan transversalitas, kendala integral isoperimetrik, pengayaan fungsi dua peubah, pembobot dengan turunan kedua, pemeriksaan variasi kedua, masalah lintasan terpendek dan brakistokron, prinsip aksi stasioner, pendekatan numerik, kesalahan umum, latihan terpadu, tinjauan peta, serta studi kasus masalah optimasi fungsi.</p>

<details>
<summary><h2>Bab 1: Pengantar Kalkulus Variasi: Masalah Optimalitas Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada gambaran umum dan contoh pembanding. Penurunan persamaan Euler-Lagrange dilakukan pada Bab 4.</p>

<p><strong>Catatan:</strong> Bab ini mengubah pertanyaan optimal dari mencari satu angka menjadi mencari sebuah fungsi utuh, lalu memperkenalkan bentuk masalah yang akan dibahas sepanjang buku.</p>

  <details>
  <summary><h3>A. Dari angka ke fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pergeseran pertanyaan optimal dari mencari angka ke mencari fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah bebas tunggal</li>
    <li>Fungsi sebagai jawaban</li>
    <li>Ruang jawaban yang luas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada optimasi biasa, jawabannya berupa satu atau beberapa angka. Pada kalkulus variasi, jawabannya berupa fungsi utuh sehingga ruang kemungkinan jawabannya jauh lebih luas dan tidak dapat disusun sebagai daftar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua pertanyaan, tandai jenis jawabannya, lalu jelaskan mengapa daftar jawaban tidak dapat disusun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih panjang pagar bersifat optimasi angka, sedangkan memilih bentuk lintasan bersifat variasi fungsi. Latihan: golongkan pertanyaan tentang bentuk talang air yang menampung paling banyak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori ruang fungsi secara formal; gambaran intuitif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan optimasi Buku 05 dan Buku 18 serta membuka cara pandang baru. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, pengantar masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jawaban variasi dapat dicari dengan mencoba beberapa fungsi saja.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk umum masalah variasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk umum masalah variasi yang dipakai buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral fungsional</li>
    <li>Fungsi pembobot</li>
    <li>Batas tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah variasi buku ini berbentuk pencarian fungsi yang membuat integral suatu pembobot menjadi minimum atau maksimum. Pembobotnya bergantung pada peubah bebas, fungsinya, dan turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pembobotnya, tulis integralnya, tetapkan batasnya, lalu nyatakan masalahnya sebagai pencarian fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang busur lintasan ditulis sebagai integral akar satu tambah kuadrat turunan. Latihan: tulis ukuran luas permukaan putaran sebagai integral fungsional.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsional yang memuat turunan tinggi; bentuk orde satu dipakai sampai Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kerangka seluruh buku. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan optimasi fungsi sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan integral tanpa menyebut fungsi pembobotnya sehingga masalahnya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pembanding: optimasi satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan masalah variasi dengan optimasi satu peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik kritis</li>
    <li>Perbedaan syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada optimasi satu peubah, syarat perlu adalah turunan pertama nol. Pada masalah variasi, syarat serupa berupa persamaan diferensial yang harus dipenuhi seluruh fungsi, bukan hanya satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan satu contoh optimasi biasa, bandingkan syaratnya dengan masalah variasi, lalu catat perbedaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimumkan x² cukup dengan turunan nol di satu titik, sedangkan meminimumkan panjang lintasan menuntut persamaan untuk seluruh lintasan. Latihan: bandingkan untuk kasus memilih tinggi tabung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang teknik optimasi Buku 05; hanya perbandingannya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan dari materi sebelumnya. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Optimization*, optimasi satu peubah sebagai titik tolak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat turunan nol pada fungsi pembobot, bukan pada integral fungsionalnya.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa masalah ini penting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kegunaan kalkulus variasi pada bidang lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan terpendek</li>
    <li>Prinsip fisika</li>
    <li>Bentuk permukaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalkulus variasi dipakai untuk mencari lintasan terpendek, menurunkan prinsip fisika, dan menentukan bentuk permukaan yang paling efisien. Sebagian besar hukum fisika klasik dapat ditulis sebagai pencarian nilai stasioner.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan satu contoh dari tiap bidang, hubungkan dengan bentuk umum masalah, lalu catat kegunaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk tali yang menggantung dan lintasan tercepat turun keduanya merupakan masalah variasi. Latihan: sebutkan satu contoh dari bidang teknik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan hukum fisika secara rinci; contoh pemakaian yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan contoh Bab 13 dan Bab 14. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan soal optimasi lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalkulus variasi hanya soal geometri sehingga contoh fisiknya terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Syarat batas pada masalah variasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran syarat batas pada masalah variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terikat</li>
    <li>Ujung bebas</li>
    <li>Pengaruh pada jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban masalah variasi bergantung pada syarat di kedua ujungnya. Ujung yang terikat menetapkan nilai fungsi, sedangkan ujung bebas menuntut syarat tambahan yang dibahas pada Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan status tiap ujungnya, tulis syarat yang sesuai, lalu periksa apakah jawabannya memenuhinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah lintasan terpendek dengan kedua ujung terikat memberi garis lurus. Latihan: tentukan syarat untuk masalah dengan satu ujung bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas campuran secara rinci; dua ujung terikat dipakai lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke ruang fungsi Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan optimasi fungsi sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat batas sehingga jawabannya memuat konstanta yang tidak ditentukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ruang Fungsi dan Kerangka Pertanyaan Variasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan tidak membahas struktur ruang fungsi secara formal seperti kelengkapan dan norma. Gagasan keluarga fungsi dan variasi kecil dipakai secara intuitif.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan ruang fungsi secara intuitif dan menyusun kerangka pertanyaan variasi sebagai pembanding antarfungsi dalam satu keluarga.</p>

  <details>
  <summary><h3>A. Keluarga fungsi dan parameternya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun keluarga fungsi dengan parameter yang dapat diubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum</li>
    <li>Parameter bebas</li>
    <li>Anggota keluarga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga fungsi adalah himpunan fungsi yang berbentuk sama dengan beberapa parameter bebas. Mengubah parameter menghasilkan anggota keluarga yang berbeda sehingga pembandingan menjadi lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan bentuk umumnya, tandai parameter bebasnya, lalu pilih beberapa nilai untuk memperoleh anggotanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keluarga y = ax + b dengan a dan b bebas memuat semua garis lurus. Latihan: susun keluarga parabola yang melalui titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keluarga fungsi yang tidak dapat ditulis dengan parameter; bentuk berparameter dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk umum masalah Bab 1 dan menjadi alat pembandingan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan keluarga fungsi dan parameternya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu keluarga sudah mencakup semua fungsi yang mungkin, sehingga jawaban optimalnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Variasi kecil di sekitar satu fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti variasi kecil di sekitar suatu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pembanding</li>
    <li>Selisih kecil</li>
    <li>Nilai nol di ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kecil adalah perubahan fungsi yang sangat kecil di sekitar fungsi yang sedang diperiksa. Pada masalah dengan ujung terikat, variasi itu harus bernilai nol di kedua ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil satu fungsi, tambahkan variasi kecil yang lenyap di ujung, lalu periksa pengaruhnya pada integralnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variasi y + εη dengan η lenyap di ujung membuat fungsi tetap memenuhi syarat batas. Latihan: tentukan variasi yang lenyap di kedua ujung untuk masalah pada selang 0 sampai 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas variasi yang tidak lenyap di ujung; kasus ujung bebas ditunda ke Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat utama penurunan syarat. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, keluarga fungsi dan variasi kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai variasi yang tidak lenyap di ujung sehingga fungsi pembandingnya melanggar syarat batas.</p>

  </details>

  <details>
  <summary><h3>C. Fungsional dan nilainya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti fungsional dan menghitung nilainya untuk fungsi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan berupa fungsi</li>
    <li>Keluaran berupa angka</li>
    <li>Perbandingan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional adalah aturan yang menerima fungsi dan menghasilkan angka. Nilainya dihitung dengan menyubstitusikan fungsi itu ke integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsionalnya, substitusikan satu fungsi, hitung integralnya, lalu bandingkan dengan fungsi lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsional panjang busur memberi nilai √2 untuk garis lurus dari (0, 0) ke (1, 1). Latihan: hitung nilai fungsional yang sama untuk lintasan patah lewat (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsional bernilai vektor; fungsional bernilai skalar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti pembandingan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan ruang fungsi secara intuitif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai fungsional pada satu titik, bukan pada seluruh fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan variasi yang tersusun rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pertanyaan variasi secara rapi dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional</li>
    <li>Kelas fungsi</li>
    <li>Syarat batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan variasi yang lengkap memuat tiga hal: fungsional yang dinilai, kelas fungsi yang dibandingkan, dan syarat batasnya. Tanpa ketiga hal itu, jawaban optimalnya tidak dapat ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsionalnya, tetapkan kelas fungsinya, sebutkan syarat batasnya, lalu nyatakan pertanyaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimumkan panjang busur dalam kelas fungsi bernilai real yang melalui dua titik tetap. Latihan: susun pertanyaan untuk memaksimumkan luas dengan keliling tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelas fungsi yang tidak terbatas; kelas wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi format baku pertanyaan. Sumber: Paul's Online Math Notes, *Calculus — Optimization*, keluarga fungsi dan pembandingnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan kelas fungsinya sehingga jawaban yang diperoleh tidak dapat dibandingkan.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan kerangka intuitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan keterbatasan kerangka intuitif yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa bukti keberadaan</li>
    <li>Tanpa syarat cukup</li>
    <li>Cukup untuk pengantar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka intuitif tidak membuktikan bahwa jawaban optimalnya ada, dan tidak memastikan bahwa titik stasioner yang diperoleh benar-benar minimum. Kedua hal itu dibahas secara terbatas pada Bab 12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hal yang belum dibuktikan, hubungkan dengan bab terkait, lalu gunakan kerangka ini sesuai batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan Euler-Lagrange hanya memberi syarat perlu sehingga jawabannya masih perlu diperiksa. Latihan: sebutkan dua hal yang belum dijamin kerangka intuitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti keberadaan secara formal; batas kerangka yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke masalah dasar Bab 3. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, keluarga fungsi dan variasi kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik stasioner otomatis minimum tanpa pemeriksaan tambahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Masalah Dasar: Fungsi yang Meminimumkan Integral</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada fungsional orde satu dengan dua ujung terikat. Pembobot yang memuat turunan kedua ditunda ke Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menuliskan masalah variasi paling sederhana dengan batas tetap, yaitu pencarian fungsi yang meminimumkan integral pembobot tertentu.</p>

  <details>
  <summary><h3>A. Panjang busur sebagai fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan panjang busur lintasan sebagai fungsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus panjang busur</li>
    <li>Turunan fungsi</li>
    <li>Batas integrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang busur lintasan ditulis sebagai integral akar satu tambah kuadrat turunannya. Rumus itu menjadi contoh baku fungsional yang akan diminimumkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus panjang busurnya, tentukan batasnya, lalu susun fungsional yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan dari (0, 0) ke (1, 1) memiliki panjang busur yang dihitung dengan integral dari nol sampai satu. Latihan: tulis fungsional untuk lintasan dari (0, 0) ke (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak dapat ditulis sebagai fungsi; grafik fungsi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk umum fungsional Bab 2 dan menjadi contoh pertama. Sumber: Paul's Online Math Notes, *Calculus — Arc Length*, rumus panjang busur dan pemakaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus panjang busur dengan akar satu tambah kuadrat absis sehingga tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Nilai fungsional pada beberapa kandidat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai fungsional pada beberapa kandidat lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis lurus</li>
    <li>Lintasan patah</li>
    <li>Perbandingan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai fungsional dihitung untuk beberapa kandidat agar terlihat perbedaan nilainya. Perbandingan itu memberi gambaran bahwa jawaban optimal bukan satu-satunya lintasan yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih beberapa kandidat, hitung nilai fungsionalnya, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis lurus dari (0, 0) ke (1, 1) memberi panjang √2 ≈ 1,4142, sedangkan lintasan patah lewat (0, 1) memberi 2. Latihan: hitung untuk lintasan parabolik y = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian bahwa garis lurus memang terpendek; perbandingan nilainya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi gambaran awal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur sebagai fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kandidat dengan nilai terkecil di antara beberapa contoh sudah pasti optimal.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk masalah dengan batas tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah variasi dengan batas tetap secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung ditetapkan</li>
    <li>Kelas fungsi</li>
    <li>Pernyataan masalah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah dengan batas tetap menetapkan nilai fungsi di kedua ujungnya. Penetapan itu membatasi kelas fungsi yang dibandingkan sehingga jawabannya tidak memuat konstanta bebas yang berlebihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan nilai di kedua ujung, batasi kelas fungsinya, lalu nyatakan masalahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah panjang busur terpendek dari (0, 0) ke (1, 1) menetapkan nilai nol dan satu di kedua ujung. Latihan: nyatakan masalah untuk lintasan dari (0, 1) ke (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ujung bebas; kasus itu dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi format masalah baku. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, contoh masalah dasar variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai di satu ujung saja sehingga jawabannya masih memuat konstanta.</p>

  </details>

  <details>
  <summary><h3>D. Kasus pembobot yang hanya bergantung turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus pembobot yang hanya bergantung pada turunan fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembobot tanpa y</li>
    <li>Persamaan sederhana</li>
    <li>Garis lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pembobotnya hanya bergantung pada turunan, fungsionalnya tidak berubah terhadap geseran vertikal. Akibatnya jawaban optimalnya berupa garis lurus yang menyesuaikan syarat batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketergantungan pembobotnya, tulis kesimpulan bentuk jawabannya, lalu sesuaikan dengan syarat batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot akar satu tambah kuadrat turunan hanya bergantung pada turunan sehingga jawabannya garis lurus. Latihan: tentukan garis untuk ujung (1, 2) dan (3, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan sifat itu secara formal; pembacaan bentuk pembobotnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jalan pintas. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 panjang busur dan luas permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua masalah dengan pembobot sederhana berjawaban garis lurus.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan syarat stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa masalah dasar ini menuntun pada persamaan Euler-Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai stasioner</li>
    <li>Variasi kecil</li>
    <li>Persamaan yang menyusul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban masalah dasar ditandai oleh nilai fungsional yang stasioner terhadap variasi kecil. Syarat itu diterjemahkan menjadi persamaan diferensial yang diturunkan pada Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil variasi kecil, tuntut nilai fungsionalnya stasioner, lalu catat persamaan yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variasi kecil pada panjang busur menuntun pada persamaan turunan kedua nol yang berarti garis lurus. Latihan: jelaskan mengapa variasi yang lenyap di ujung diperlukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan persamaannya secara rinci; arah penurunannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke persamaan Euler-Lagrange Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur sebagai fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut nilai fungsional nol, padahal yang dituntut adalah nilai stasioner.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Euler-Lagrange untuk F(x, y, y')</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pembobot yang bergantung pada x, y, dan turunan pertamanya. Pembobot dengan turunan kedua dibahas pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan diferensial orde dua yang harus dipenuhi fungsi optimal melalui variasi kecil dan integral parsial per bagian.</p>

  <details>
  <summary><h3>A. Variasi dan turunan fungsional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun variasi kecil dan menurunkan fungsionalnya terhadap parameter variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter variasi</li>
    <li>Turunan terhadap parameter</li>
    <li>Nilai di parameter nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembanding ditulis sebagai y ditambah parameter variasi dikali fungsi variasi. Nilai fungsionalnya menjadi fungsi parameter itu, dan syarat stasioner menuntut turunannya nol pada parameter nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsi pembandingnya, susun nilai fungsionalnya, turunkan terhadap parameternya, lalu evaluasi di parameter nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variasi y + εη membuat panjang busur menjadi fungsi ε yang harus stasioner di ε = 0. Latihan: susun bentuk yang sama untuk pembobot y² + turunan kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsional secara abstrak; parameter variasi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan variasi kecil Bab 2 dan menjadi langkah pertama penurunan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Euler-Lagrange Equation*, penurunan persamaan Euler-Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut turunan terhadap parameter bernilai nol untuk semua nilai parameter, bukan hanya di nol.</p>

  </details>

  <details>
  <summary><h3>B. Integral parsial dan hilangnya suku batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan integral parsial dan menjelaskan mengapa suku batasnya hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral parsial</li>
    <li>Suku batas</li>
    <li>Variasi lenyap di ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan memuat suku yang harus diintegralkan secara parsial agar turunan fungsi variasi tidak muncul. Suku batas yang muncul lenyap karena variasi bernilai nol di kedua ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan integral parsial, tandai suku batasnya, lalu hilangkan dengan alasan variasi lenyap di ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suku turunan variasi diintegralkan secara parsial sehingga tersisa suku batas yang bernilai nol. Latihan: tentukan suku batas untuk masalah dengan ujung bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus ujung bebas secara rinci; suku batas dianggap lenyap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah kunci penurunan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 catatan turunan fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku batas tanpa alasan sehingga penurunannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk akhir persamaan Euler-Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan Euler-Lagrange dan menjelaskan arti tiap sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial terhadap y</li>
    <li>Turunan total terhadap x</li>
    <li>Turunan parsial terhadap y′</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk akhirnya menyatakan bahwa turunan total dari turunan parsial pembobot terhadap turunan fungsi sama dengan turunan parsialnya terhadap fungsi itu. Persamaan itu merupakan syarat perlu bagi fungsi optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaannya, jelaskan tiap sukunya, lalu periksa apakah fungsi yang dicurigai memenuhinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pembobot akar satu tambah kuadrat turunan, persamaannya tereduksi menjadi turunan kedua fungsi nol. Latihan: tulis persamaannya untuk pembobot y² ditambah kuadrat turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menekankan bahwa persamaan ini syarat perlu, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Euler-Lagrange Equation*, penurunan persamaan Euler-Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi turunan total dan turunan parsial sehingga persamaannya salah.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan persamaan pada contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan persamaan Euler-Lagrange pada dua contoh baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh panjang busur</li>
    <li>Contoh pembobot kuadratik</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan pada panjang busur memberi persamaan turunan kedua nol dengan jawaban garis lurus. Penerapan pada pembobot kuadratik memberi persamaan linear orde dua yang jawabannya fungsi hiperbolik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsialnya, susun persamaannya, selesaikan, lalu sesuaikan dengan syarat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot turunan kuadrat ditambah fungsi kuadrat dengan syarat nol di nol dan satu di satu memberi sinus hiperbolik. Latihan: kerjakan contoh itu dengan nilai ujung yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian persamaan yang tak linear; contoh linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi latihan penerapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan persamaannya tanpa menerapkan syarat batas sehingga konstantanya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil Euler-Lagrange dengan substitusi balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke persamaan</li>
    <li>Pemeriksaan syarat batas</li>
    <li>Nilai fungsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dilakukan dengan mensubstitusikan jawabannya ke persamaan Euler-Lagrange, memeriksa syarat batasnya, dan membandingkan nilai fungsionalnya dengan kandidat lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jawabannya, periksa syarat batasnya, hitung nilai fungsionalnya, lalu bandingkan dengan kandidat lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban sinus hiperbolik memberi nilai fungsional sekitar 1,3130, lebih kecil daripada garis lurus yang memberi 1,3333. Latihan: bandingkan dengan kandidat kubik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian minimum secara menyeluruh; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke identitas Beltrami Bab 5. Sumber: Paul's Online Math Notes, *Calculus — Partial Derivatives*, turunan parsial yang dipakai pada penurunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban karena memenuhi persamaan tanpa memeriksa syarat batasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kasus F Tanpa x: Identitas Beltrami F − y′F_y′ = C</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pembobot yang tidak memuat peubah bebas. Kasus pembobot tanpa fungsi (koordinat siklik) dibahas pada Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan identitas Beltrami dari persamaan Euler-Lagrange ketika pembobotnya tidak memuat peubah bebas secara eksplisit, lalu memakainya untuk menurunkan orde persamaan.</p>

  <details>
  <summary><h3>A. Syarat pembobot tanpa peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah suatu pembobot memenuhi syarat tanpa peubah bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan eksplisit</li>
    <li>Pembobot tetap</li>
    <li>Pemeriksaan bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syaratnya adalah turunan parsial pembobot terhadap peubah bebas sama dengan nol. Pembobot masih boleh bergantung pada peubah bebas melalui fungsi dan turunannya, tetapi tidak secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk pembobotnya, cari ketergantungan eksplisit pada peubah bebas, lalu tetapkan apakah syaratnya terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan tidak memuat peubah bebas secara eksplisit. Latihan: periksa pembobot fungsi ditambah peubah bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot yang memuat peubah bebas secara tersamar; bentuk eksplisit yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi syarat utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Beltrami Identity*, penurunan identitas untuk pembobot tanpa x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembobot yang memuat fungsi otomatis memuat peubah bebas secara eksplisit.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan identitas Beltrami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas Beltrami dari persamaan Euler-Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan total</li>
    <li>Aturan rantai</li>
    <li>Suku yang saling meniadakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan dimulai dengan menurunkan hasil kali antara turunan fungsi dan turunan parsial pembobot terhadap turunannya. Dengan menggunakan persamaan Euler-Lagrange, sebagian suku saling meniadakan sehingga tersisa turunan dari selisih pembobot dan hasil kalinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan hasil kalinya dengan aturan rantai, gunakan persamaan Euler-Lagrange, lalu sederhanakan sampai tersisa satu turunan total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penurunan itu menghasilkan turunan dari pembobot dikurangi hasil kali turunan fungsi dengan turunan parsialnya sama dengan nol. Latihan: ulangi penurunan itu untuk pembobot yang bergantung pada peubah bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan dengan notasi yang lebih umum; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti penurunan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pembobot tanpa peubah bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan hasil kalinya tanpa memakai persamaan Euler-Lagrange sehingga sukunya tidak meniadakan.</p>

  </details>

  <details>
  <summary><h3>C. Memakai identitas untuk menurunkan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai identitas Beltrami untuk menurunkan orde persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu</li>
    <li>Pemisahan peubah</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Beltrami memberi persamaan orde satu karena tidak memuat turunan kedua fungsi. Persamaan itu biasanya dapat diselesaikan dengan pemisahan peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis identitasnya, susun sebagai persamaan orde satu, pisahkan peubahnya, lalu integrasikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan, identitasnya memberi turunan fungsi berupa akar dari kuadrat fungsi dibagi konstanta kuadrat dikurangi satu. Latihan: selesaikan untuk fungsi berbentuk kosinus hiperbolik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang tidak dapat dipisah; bentuk terpisah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kegunaan utama identitas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa konstanta pada identitas ditentukan oleh satu titik pada kurva, bukan oleh syarat batas keduanya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh kurva rantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan contoh kurva rantai dengan identitas Beltrami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kosinus hiperbolik</li>
    <li>Konstanta dari titik terendah</li>
    <li>Panjang busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh kurva rantai menuntut pencarian bentuk tali yang panjangnya tetap dan titik beratnya paling rendah. Penyelesaiannya berbentuk kosinus hiperbolik dengan konstanta yang ditentukan titik terendahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pembobotnya, gunakan identitas Beltrami, integrasikan, lalu tentukan konstantanya dari titik terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva kosinus hiperbolik dengan parameter satu memiliki nilai 1,5431 di x = 1 dan panjang busur 2,3504 pada selang simetris. Latihan: hitung nilai fungsi itu di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan syarat panjang tetap; bentuk kurvanya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi contoh klasik. Sumber: Paul's Online Math Notes, *Calculus — Partial Derivatives*, aturan turunan berantai pada dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta dari kedua ujung sekaligus sehingga nilainya bertentangan.</p>

  </details>

  <details>
  <summary><h3>E. Batas penggunaan identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penggunaan identitas Beltrami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya tanpa peubah bebas</li>
    <li>Syarat perlu</li>
    <li>Pemeriksaan tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Beltrami hanya berlaku bila pembobot tidak memuat peubah bebas secara eksplisit, dan tetap hanya merupakan syarat perlu. Jawaban yang diperoleh masih perlu diperiksa terhadap syarat batas dan nilai fungsionalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syaratnya, gunakan identitasnya, lalu periksa jawabannya terhadap syarat batas dan nilai fungsionalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai identitas pada pembobot yang memuat peubah bebas memberi persamaan yang salah. Latihan: periksa apakah pembobot fungsi ditambah kuadrat peubah bebas memenuhi syaratnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan identitas ke kasus lain; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke koordinat siklik Bab 6. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Beltrami Identity*, penurunan identitas untuk pembobot tanpa x.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas pada semua pembobot tanpa memeriksa syaratnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kasus F Tanpa y: Koordinat Siklik dan Momentum Konjugat</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pembobot tanpa fungsi. Kasus pembobot tanpa peubah bebas pada Bab 5 dibedakan secara tegas di sini.</p>

<p><strong>Catatan:</strong> Bab ini membahas pembobot yang tidak memuat fungsi secara eksplisit sehingga turunan parsialnya terhadap fungsi sama dengan nol dan momentum konjugatnya tetap.</p>

  <details>
  <summary><h3>A. Syarat pembobot tanpa fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pembobot tanpa fungsi dari pembobot tanpa peubah bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial nol</li>
    <li>Koordinat siklik</li>
    <li>Perbedaan syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot disebut tanpa fungsi bila turunan parsialnya terhadap fungsi sama dengan nol. Syarat itu berbeda dari syarat pada Bab 5 yang menuntut turunan parsial terhadap peubah bebas nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua turunan parsialnya, bandingkan dengan syarat tiap kasus, lalu tentukan kasus yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang hanya memuat turunan fungsi memenuhi kedua syarat sekaligus. Latihan: periksa pembobot yang hanya memuat peubah bebas dan turunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot yang memenuhi salah satu syarat secara tersamar; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan identitas Beltrami Bab 5 dan menjadi pembeda penting. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Cyclic Coordinates*, koordinat siklik dan besaran yang tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua syarat itu sama sehingga kasusnya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Momentum konjugat yang tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa momentum konjugat tetap pada kasus ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial pembobot</li>
    <li>Persamaan Euler-Lagrange</li>
    <li>Konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pembobot tidak memuat fungsi, turunan parsialnya terhadap fungsi lenyap. Persamaan Euler-Lagrange lalu menyatakan bahwa turunan total momentum konjugatnya nol, sehingga besaran itu tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan Euler-Lagrange, hilangkan suku yang lenyap, lalu simpulkan ketetapan momentum konjugatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang hanya memuat turunan memberi momentum konjugat tetap sehingga turunannya konstan. Latihan: tentukan momentum konjugat untuk pembobot kuadrat turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arti fisis momentum konjugat secara rinci; ketetapannya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketetapan fungsi itu sendiri, padahal yang tetap adalah momentum konjugatnya.</p>

  </details>

  <details>
  <summary><h3>C. Memakai ketetapan untuk menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketetapan momentum konjugat untuk menyelesaikan masalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan orde satu</li>
    <li>Pemisahan</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketetapan momentum konjugat memberi persamaan orde satu yang menghubungkan turunan fungsi dengan peubahnya. Persamaan itu biasanya dapat diselesaikan dengan integrasi langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketetapannya, susun persamaan untuk turunan fungsinya, integrasikan, lalu sesuaikan dengan syarat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: momentum konjugat tetap sebesar satu memberi turunan fungsi konstan sehingga jawabannya garis lurus. Latihan: selesaikan untuk momentum konjugat sebesar dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tidak dapat diintegralkan secara elementer; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi penerapan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pembobot tanpa fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan momentum konjugat sebagai fungsi, padahal nilainya tetap.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dengan koordinat siklik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan gagasan koordinat siklik pada contoh mekanika sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat sudut</li>
    <li>Ketergantungan pembobot</li>
    <li>Besaran tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah mekanika, peubah yang tidak muncul pada pembobot disebut koordinat siklik. Momentum konjugat yang bersesuaian dengan koordinat itu tetap sepanjang gerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan peubah yang tidak muncul, cari momentum konjugatnya, lalu simpulkan ketetapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang tidak memuat sudut memberi momentum sudut tetap. Latihan: tentukan koordinat siklik pada pembobot yang tidak memuat salah satu koordinat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas mekanika Hamilton secara rinci; ketetapan momentum yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan prinsip aksi Bab 14. Sumber: Paul's Online Math Notes, *Calculus — Partial Derivatives*, ketergantungan pembobot pada fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua koordinat siklik memberi momentum tetap yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan dua kasus khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kasus tanpa peubah bebas dengan kasus tanpa fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beltrami</li>
    <li>Momentum konjugat</li>
    <li>Pilihan yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus tanpa peubah bebas memakai identitas Beltrami, sedangkan kasus tanpa fungsi memakai ketetapan momentum konjugat. Bila keduanya berlaku, kedua jalur memberi hasil yang sama sehingga yang lebih sederhana dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua syaratnya, pilih jalur yang berlaku, lalu bandingkan hasilnya bila keduanya berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang hanya memuat turunan memenuhi kedua syarat dan keduanya menuntun pada garis lurus. Latihan: bandingkan hasil kedua jalur untuk pembobot kuadrat turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang hanya memenuhi satu syarat secara panjang; contoh dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke penyelesaian Euler-Lagrange Bab 7. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Cyclic Coordinates*, koordinat siklik dan besaran yang tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas Beltrami pada kasus yang sebenarnya hanya memenuhi syarat momentum konjugat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Solusi Awal: Mengintegrasikan Persamaan Euler-Lagrange</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan yang dapat diselesaikan dengan dua integrasi atau dengan penurunan orde. Persamaan tak linear yang rumit tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini melatih penyelesaian persamaan Euler-Lagrange dari bentuk khasnya sampai solusi eksplisit yang memenuhi syarat batas.</p>

  <details>
  <summary><h3>A. Kasus turunan kedua konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus ketika persamaan Euler-Lagrange tereduksi menjadi turunan kedua konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua integrasi</li>
    <li>Dua konstanta</li>
    <li>Garis lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar masalah panjang busur menghasilkan persamaan turunan kedua sama dengan nol. Penyelesaiannya menuntut dua integrasi dan memberi garis lurus dengan dua konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan sekali, integrasikan lagi, lalu tentukan kedua konstantanya dari syarat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat nol di nol dan satu di satu memberi jawaban y = x. Latihan: selesaikan untuk syarat satu di nol dan tiga di dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus dengan kemiringan tak hingga; bentuk fungsi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi kasus paling sederhana. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penyelesaian persamaan turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta dari satu ujung saja sehingga jawabannya belum tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Kasus persamaan linear orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus persamaan linear orde dua berkoefisien tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik</li>
    <li>Akar real atau kompleks</li>
    <li>Syarat batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pembobot menghasilkan persamaan linear orde dua berkoefisien tetap. Penyelesaiannya memakai persamaan karakteristik seperti pada Buku 36, lalu disesuaikan dengan syarat batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan karakteristiknya, tentukan akarnya, tulis solusi umumnya, lalu terapkan syarat batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot turunan kuadrat ditambah fungsi kuadrat memberi akar satu dan minus satu sehingga jawabannya kombinasi eksponensial. Latihan: selesaikan bila pembobotnya memberi akar ±2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang seluruh kasus akar Buku 36; bentuk yang muncul diulang secukupnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan pengetahuan Buku 36. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan linear orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal, bukan syarat batas, sehingga kedua konstantanya tidak dapat ditentukan.</p>

  </details>

  <details>
  <summary><h3>C. Penurunan orde lewat identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan orde persamaan dengan identitas Beltrami atau ketetapan momentum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan orde satu</li>
    <li>Integrasi langsung</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pembobot memenuhi salah satu syarat khusus, persamaan Euler-Lagrange dapat diturunkan ordenya menjadi persamaan orde satu. Persamaan itu diselesaikan dengan integrasi langsung atau pemisahan peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat khususnya, turunkan ordenya, integrasikan, lalu periksa hasilnya pada persamaan asalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan menghasilkan persamaan orde satu yang terpisah. Latihan: selesaikan untuk fungsi berbentuk kosinus hiperbolik dengan parameter dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan orde dengan cara lain; identitas Beltrami dan momentum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta Bab 5 dan Bab 6. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Solving Euler-Lagrange*, langkah penyelesaian dari bentuk khas ke solusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan orde tanpa memeriksa apakah syarat khususnya benar-benar terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan dengan syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan solusi umum dengan syarat batas pada masalah variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat</li>
    <li>Sistem persamaan</li>
    <li>Kasus tanpa solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat batas pada masalah variasi memberi dua persamaan untuk dua konstanta. Pada sebagian masalah, sistem itu tidak memiliki penyelesaian sehingga tidak ada fungsi stasioner dengan bentuk yang diandaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kedua syarat, selesaikan sistemnya, lalu periksa apakah penyelesaiannya ada dan masuk akal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat yang saling bertentangan pada persamaan turunan kedua nol menandakan tidak ada garis lurus yang memenuhi. Latihan: periksa keberadaan jawaban untuk syarat nol di nol dan nol di satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus tanpa solusi secara panjang; keberadaannya diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi kendali kelayakan. Sumber: Paul's Online Math Notes, *Differential Equations — Second Order*, penyelesaian persamaan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan solusi dengan konstanta yang tidak masuk akal meskipun sistemnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa nilai fungsional akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa nilai fungsional jawaban yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai integral</li>
    <li>Perbandingan kandidat</li>
    <li>Kesimpulan terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai fungsional jawaban dihitung dan dibandingkan dengan kandidat lain yang memenuhi syarat batas. Perbandingan itu menguatkan dugaan minimum, tetapi belum membuktikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai fungsionalnya, bandingkan dengan kandidat lain, lalu simpulkan dengan menyebut batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban sinus hiperbolik memberi nilai 1,3130, lebih kecil daripada garis lurus yang memberi 1,3333. Latihan: bandingkan dengan kandidat fungsi pangkat tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan minimum secara menyeluruh; pemeriksaan variasi kedua ada di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke ujung bebas Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan penyelesaian persamaan turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban pasti minimum hanya karena nilainya lebih kecil dari satu kandidat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Transversalitas dan Ujung yang Bebas</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu ujung bebas dengan ujung lainnya terikat. Ujung yang bebas bergerak sepanjang kurva tertentu hanya disinggung sebagai catatan.</p>

<p><strong>Catatan:</strong> Bab ini menangani masalah variasi yang ujungnya tidak terikat, sehingga syarat tambahan muncul dari variasi di ujung itu.</p>

  <details>
  <summary><h3>A. Mengapa ujung bebas menuntut syarat tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ujung bebas menuntut syarat tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku batas tidak hilang</li>
    <li>Syarat alami</li>
    <li>Jumlah syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah dengan ujung bebas, variasi di ujung itu tidak harus lenyap sehingga suku batasnya tidak hilang dengan sendirinya. Suku batas itu memberi syarat tambahan yang disebut syarat alami.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai ujung yang bebas, periksa suku batasnya, lalu susun syarat tambahan yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah panjang busur dengan satu ujung bebas menuntut turunan fungsinya nol di ujung itu. Latihan: tentukan syarat untuk masalah dengan kedua ujung bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ujung bebas yang terletak pada kurva; ujung bebas pada garis vertikal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan suku batas Bab 4 dan menjadi gagasan utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Natural Boundary Conditions*, syarat ujung bebas dan transversalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat batas biasa pada ujung bebas sehingga syaratnya berlebihan.</p>

  </details>

  <details>
  <summary><h3>B. Syarat alami pada ujung bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat alami pada ujung bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial di ujung</li>
    <li>Nilai nol</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat alami menyatakan bahwa turunan parsial pembobot terhadap turunan fungsi bernilai nol di ujung yang bebas. Syarat itu menggantikan penetapan nilai fungsi di ujung tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil suku batasnya, tuntut suku itu lenyap, lalu tuliskan syarat yang diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah panjang busur, syarat alami menuntut turunan fungsi bernilai nol di ujung bebas sehingga lintasannya mendatar di sana. Latihan: turunkan syarat alami untuk pembobot fungsi kuadrat ditambah turunan kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ujung bebas dengan pembobot yang lenyap; kasus wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan syarat batas alami.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan syarat alami dengan syarat batas biasa sehingga nilainya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Transversalitas pada ujung yang bergerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan transversalitas pada ujung yang bergerak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung sepanjang kurva</li>
    <li>Arah lintasan</li>
    <li>Sudut potong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila ujung bebas dibatasi bergerak sepanjang suatu kurva, syarat tambahannya memuat arah kurva itu. Syarat semacam itu disebut syarat transversalitas dan biasanya menyatakan bahwa lintasan optimal memotong kurva itu tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kurva tempat ujung bergerak, susun suku batasnya, lalu tafsirkan syarat yang diperoleh sebagai sudut potong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah terpendek dari titik ke kurva diselesaikan oleh lintasan yang memotong kurva itu tegak lurus. Latihan: tentukan arah potong bila kurvanya berupa garis miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai fungsi; bentuk sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi perluasan syarat alami. Sumber: Paul's Online Math Notes, *Differential Equations — Boundary Value Problems*, syarat batas pada persamaan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah kurva sehingga syarat alaminya dipakai apa adanya.</p>

  </details>

  <details>
  <summary><h3>D. Menyelesaikan masalah dengan ujung bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah variasi dengan satu ujung bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum</li>
    <li>Syarat batas terikat</li>
    <li>Syarat alami</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian menuntut penerapan syarat batas di ujung terikat dan syarat alami di ujung bebas. Kedua syarat itu dipakai untuk menentukan kedua konstantanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis solusi umumnya, terapkan syarat di ujung terikat, terapkan syarat alami, lalu tentukan konstantanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah dengan ujung terikat di nol dan ujung bebas di satu memberi lintasan mendatar dengan kemiringan nol di ujung bebas. Latihan: selesaikan masalah serupa dengan ujung bebas di dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus dengan dua ujung bebas sekaligus; satu ujung bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi latihan penerapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan masalah nilai batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua syarat batas biasa sehingga syarat alaminya terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil ujung bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil masalah dengan ujung bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan di ujung</li>
    <li>Bentuk lintasan</li>
    <li>Batas tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil masalah dengan ujung bebas biasanya berupa lintasan yang mendatar atau memotong tegak lurus di ujung itu. Tafsiran itu dibatasi oleh asumsi bahwa ujungnya benar-benar bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca kemiringan di ujungnya, hubungkan dengan bentuk lintasan, lalu sebutkan batas asumsinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan mendatar di ujung bebas menandakan tidak ada keuntungan mengubah kemiringan di titik itu. Latihan: tafsirkan hasil untuk ujung bebas pada kurva miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ujung yang bebas tetapi terbatas oleh rintangan; kasus bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke kendala integral Bab 9. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Natural Boundary Conditions*, syarat ujung bebas dan transversalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kemiringan nol sebagai tanda lintasan terpendek secara umum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kendala Integral dan Masalah Isoperimetrik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu kendala integral dengan ujung terikat. Kendala yang memuat turunan fungsi dan beberapa kendala sekaligus tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memasukkan kendala berbentuk integral melalui pengali Lagrange versi fungsi, lalu menerapkannya pada masalah isoperimetrik.</p>

  <details>
  <summary><h3>A. Bentuk masalah dengan kendala integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah variasi dengan kendala integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional utama</li>
    <li>Fungsional kendala</li>
    <li>Nilai kendala tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah dengan kendala integral menuntut fungsional utama dioptimalkan sambil menjaga fungsional kendalanya bernilai tetap. Kedua fungsional itu disusun dari pembobot yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsional utamanya, tulis fungsional kendalanya, tetapkan nilai kendalanya, lalu nyatakan masalahnya lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan luas dengan keliling tetap menuntut kendala berupa fungsional panjang busur bernilai tetap. Latihan: tulis masalah memaksimumkan volume dengan luas permukaan tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala berupa pertaksamaan; kendala kesamaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan masalah dasar Bab 3 dan membuka kendala. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Isoperimetric Problems*, kendala integral dan pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kendala sebagai nilai fungsi di satu titik, bukan sebagai integral.</p>

  </details>

  <details>
  <summary><h3>B. Pengali Lagrange versi fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsional gabungan dengan pengali Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional gabungan</li>
    <li>Pengali tetap</li>
    <li>Persamaan Euler-Lagrange</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala integral ditangani dengan menggabungkan kedua fungsional memakai satu pengali yang belum diketahui. Fungsional gabungan itu lalu ditundukkan pada persamaan Euler-Lagrange seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun fungsional gabungannya, terapkan persamaan Euler-Lagrange, selesaikan, lalu tentukan pengalinya dari kendalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah isoperimetrik diselesaikan dari fungsional gabungan luas dan keliling. Latihan: susun fungsional gabungan untuk masalah volume dan luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan syarat pengali Lagrange; pemakaiannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan pengali Lagrange Buku 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan pengali sebagai fungsi peubah, padahal nilainya tetap.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan masalah isoperimetrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu masalah isoperimetrik secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan hasil</li>
    <li>Bentuk lingkaran</li>
    <li>Penentuan jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian masalah isoperimetrik dengan kendala keliling tetap menuntun pada persamaan yang jawabannya berupa lingkaran. Jari-jarinya ditentukan oleh nilai keliling yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan persamaan Euler-Lagrange pada fungsional gabungan, kenali bentuk jawabannya, lalu tentukan ukurannya dari kendalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling 2π memberi jari-jari 1 dan luas π ≈ 3,1416, lebih besar daripada luas bujur sangkar berkeliling sama. Latihan: hitung luas untuk keliling 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bahwa lingkaran memang memberikan luas terbesar secara menyeluruh; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi contoh klasik. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan kendala berbentuk integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan jari-jari dari syarat batas, bukan dari nilai kendalanya.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan pengali Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti pengali Lagrange pada masalah isoperimetrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan nilai optimum</li>
    <li>Laju terhadap kendala</li>
    <li>Satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali Lagrange menyatakan seberapa cepat nilai optimum berubah bila nilai kendalanya diubah sedikit. Satuannya adalah satuan fungsional utama dibagi satuan kendalanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai optimum untuk dua nilai kendala, bandingkan perubahannya, lalu tafsirkan pengalinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah luas dan keliling, pengalinya menyatakan tambahan luas per tambahan satuan keliling. Latihan: tafsirkan pengali pada masalah volume dan luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus pengali bernilai nol; tafsiran umum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran tambahan. Sumber: Paul's Online Math Notes, *Calculus III — Lagrange Multipliers*, gagasan pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengali hanya alat hitung tanpa arti.</p>

  </details>

  <details>
  <summary><h3>E. Batas penanganan kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penanganan kendala pada bab ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kendala</li>
    <li>Kendala kesamaan</li>
    <li>Kendala lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bab ini hanya menangani satu kendala kesamaan berbentuk integral. Kendala pertaksamaan dan beberapa kendala sekaligus menuntut teori tambahan di luar batas buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah kendalanya, periksa jenisnya, lalu tentukan apakah masalahnya masih tercakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah dengan dua kendala integral sekaligus berada di luar batas bab ini. Latihan: tentukan apakah kendala berupa pertaksamaan tercakup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kendali dengan kendala pertaksamaan; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke fungsi dua peubah Bab 10. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Isoperimetric Problems*, kendala integral dan pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pengali Lagrange pada kendala pertaksamaan sehingga syaratnya tidak berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pendahuluan Persamaan Euler untuk Fungsi Dua Peubah</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan merupakan pengayaan terbatas: penurunan formal hanya untuk fungsional dua peubah pada satu contoh, tanpa menjanjikan teknik penyelesaian persamaan diferensial parsial umum. Prasyarat turunan parsial dan integral lipat dua dinyatakan.</p>

<p><strong>Catatan:</strong> Bab ini mengangkat gagasan variasi ke fungsi dua peubah dengan persamaan Euler yang sesuai, dibatasi pada satu contoh yang sudah ditetapkan.</p>

  <details>
  <summary><h3>A. Prasyarat turunan parsial dan integral lipat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan prasyarat yang diperlukan bab ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial</li>
    <li>Integral lipat dua</li>
    <li>Notasi fungsi dua peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bab ini memerlukan turunan parsial orde dua dan integral lipat dua atas daerah di bidang. Keduanya dipakai untuk menyusun fungsional atas fungsi dua peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar prasyaratnya, periksa penguasaannya, lalu lanjutkan ke penyusunan fungsional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsional luas permukaan ditulis sebagai integral lipat dua atas daerah parameternya. Latihan: tulis integral lipat dua untuk luas daerah persegi satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang teknik integral lipat; prasyarat dianggap sudah dikuasai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan fungsional satu peubah Bab 2 dan menetapkan prasyaratnya. Sumber: Paul's Online Math Notes, *Calculus III — Double Integrals*, integral lipat dua yang dipakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan fungsional dua peubah sebagai integral tunggal sehingga daerahnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Fungsional untuk fungsi dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsional untuk fungsi dua peubah pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembobot dua peubah</li>
    <li>Turunan parsial</li>
    <li>Daerah integrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional dua peubah memuat pembobot yang bergantung pada fungsi dan kedua turunan parsialnya, lalu diintegralkan atas daerah di bidang. Contoh bakunya adalah luas permukaan grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan pembobotnya, tulis kedua turunan parsialnya, susun integral lipatnya, lalu tentukan daerahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas permukaan grafik fungsi dua peubah ditulis dengan akar satu tambah kuadrat kedua turunan parsialnya. Latihan: tulis fungsional untuk grafik fungsi konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsional dengan turunan parsial orde dua; orde satu dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh utama bab. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu turunan parsial sehingga pembobotnya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Euler dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk persamaan Euler untuk fungsi dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial pembobot</li>
    <li>Turunan terhadap koordinat</li>
    <li>Bentuk akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler dua peubah menyatakan bahwa jumlah turunan parsial dari turunan pembobot terhadap masing-masing turunan parsial fungsi sama dengan turunan pembobot terhadap fungsinya. Bentuknya menyerupai persamaan satu peubah dengan dua suku tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk persamaannya, jelaskan tiap sukunya, lalu periksa pada contoh yang sudah ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembobot luas permukaan, persamaannya menjadi persamaan diferensial parsial yang rumit. Latihan: tulis bentuk persamaan untuk pembobot yang hanya memuat kedua turunan parsialnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan persamaan diferensial parsial yang muncul; penulisannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Variational Problems in Two Variables*, pengantar variasi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku turunan parsial tanpa memperhatikan koordinatnya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh permukaan minimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan contoh permukaan minimal secara kualitatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pelana</li>
    <li>Kelengkungan rata-rata</li>
    <li>Perbandingan dengan satu peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan dengan luas terkecil yang dibatasi suatu lengkung tertutup disebut permukaan minimal. Contohnya berupa bentuk pelana yang kelengkungan rata-ratanya nol di setiap titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali lengkung batasnya, hubungkan dengan syarat kelengkungan, lalu bandingkan dengan kurva rantai satu peubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selaput sabun yang terbentang pada kerangka kawat berbentuk permukaan minimal. Latihan: sebutkan perbedaan permukaan minimal dengan kurva rantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian permukaan minimal secara analitis; gambaran kualitatifnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi contoh pengayaan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan integral lipat dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan minimal selalu berupa bidang datar.</p>

  </details>

  <details>
  <summary><h3>E. Batas pengayaan ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas pengayaan bab ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu contoh</li>
    <li>Tanpa teknik umum</li>
    <li>Arah lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bab ini hanya menurunkan bentuk persamaan pada satu contoh dan tidak menyediakan teknik umum penyelesaian persamaan diferensial parsial. Pembahasan lanjut menjadi urusan cabang Persamaan Diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan arah lanjutannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk persamaan sudah diperoleh, tetapi cara menyelesaikannya belum. Latihan: sebutkan dua hal yang perlu dipelajari lanjut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori persamaan diferensial parsial; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke fungsi dengan turunan kedua Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bab ini sudah memberi cara menyelesaikan semua masalah dua peubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Fungsi dengan Turunan Orde Dua: F(x, y, y', y'')</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pembobot yang memuat turunan kedua dengan syarat batas di kedua ujung. Pembobot yang memuat turunan lebih tinggi tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperluas persamaan Euler ke pembobot yang memuat turunan kedua fungsi, beserta syarat batas tambahan yang diperlukan.</p>

  <details>
  <summary><h3>A. Bentuk pembobot dengan turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pembobot yang memuat turunan kedua dan menyebut contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkungan</li>
    <li>Turunan kedua</li>
    <li>Contoh baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot yang memuat turunan kedua muncul ketika ukuran yang dinilai bergantung pada kelengkungan, seperti energi lentur batang. Pembobotnya memuat fungsi, turunan pertama, dan turunan kedua sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketergantungan pembobotnya, tandai suku turunan keduanya, lalu tentukan contoh yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi lentur batang sebanding dengan integral kuadrat kelengkungannya. Latihan: periksa apakah pembobot yang hanya memuat turunan pertama tercakup bab ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot dengan turunan ketiga; kasus orde dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembobot orde satu Bab 4 dan membuka kasus baru. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Higher Order Variations*, pembobot yang memuat turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembobot dengan turunan kedua sama penanganannya dengan pembobot orde satu.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Euler orde empat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk persamaan Euler untuk pembobot dengan turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua pembobot</li>
    <li>Turunan total dua kali</li>
    <li>Orde empat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler untuk pembobot semacam ini memuat turunan total kedua dari turunan parsial pembobot terhadap turunan keduanya. Persamaannya berorde empat sehingga menuntut empat syarat batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun suku-sukunya, tulis turunan totalnya, lalu tentukan orde persamaannya dan jumlah syarat yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot kuadrat turunan kedua memberi persamaan dengan turunan keempat fungsi sama dengan nol. Latihan: tentukan orde persamaan untuk pembobot yang memuat kuadrat turunan kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan secara rinci; bentuk hasilnya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan persamaan orde empat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan suku turunan total kedua sehingga orde persamaannya kurang.</p>

  </details>

  <details>
  <summary><h3>C. Syarat batas tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan empat syarat batas yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat per ujung</li>
    <li>Nilai dan turunan</li>
    <li>Kasus ujung bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan orde empat menuntut dua syarat di setiap ujung, biasanya nilai fungsi dan turunannya. Pada ujung bebas, syarat itu digantikan syarat alami yang menyangkut turunan yang lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan status tiap ujungnya, tetapkan dua syaratnya, lalu periksa jumlah seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok terjepit di kedua ujung menuntut lendutan dan kemiringan nol di kedua ujung. Latihan: tentukan syarat untuk ujung bebas pada masalah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat campuran yang rumit; kasus baku dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kelengkapan masalah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan orde empat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi dua syarat saja pada persamaan orde empat sehingga jawabannya belum tertentu.</p>

  </details>

  <details>
  <summary><h3>D. Contoh lentur batang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan contoh lentur batang secara sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan orde empat</li>
    <li>Beban terbagi</li>
    <li>Lendutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh lentur batang menuntut penyelesaian persamaan orde empat dengan beban terbagi. Penyelesaiannya memuat empat konstanta yang ditentukan oleh syarat batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaannya, integrasikan empat kali, lalu tentukan keempat konstantanya dari syarat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang dengan beban seragam dan kedua ujung ditumpu memberi lendutan simetris yang puncaknya di tengah. Latihan: tentukan bentuk lendutan untuk beban yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bahan tak homogen; batang seragam dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi contoh terapan. Sumber: Paul's Online Math Notes, *Differential Equations — Higher Order*, penyelesaian persamaan orde empat sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegrasikan tiga kali sehingga jumlah konstantanya kurang satu.</p>

  </details>

  <details>
  <summary><h3>E. Batas kasus turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas kasus pembobot dengan turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas lebih banyak</li>
    <li>Penyelesaian lebih sulit</li>
    <li>Pilihan pendekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot dengan turunan kedua menuntut syarat batas lebih banyak dan penyelesaian yang lebih sulit. Untuk masalah yang rumit, pendekatan numerik lebih praktis daripada penyelesaian analitis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah syaratnya, nilai kesulitan penyelesaiannya, lalu putuskan pendekatan yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah lentur dengan beban tak seragam lebih praktis diselesaikan dengan pendekatan diskrit. Latihan: sebutkan dua keadaan yang menuntut pendekatan numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode numerik secara rinci; arah pemilihannya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke pemeriksaan minimum Bab 12. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Higher Order Variations*, pembobot yang memuat turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penyelesaian analitis pada masalah yang syarat batasnya tidak dapat dipenuhi bentuk sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Menilai dan Menguji Apakah Solusi Benar-Benar Meminimumkan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar. Penurunan syarat cukup secara menyeluruh tidak dilakukan, dan istilah titik pelana dipakai tanpa menyebutnya titik belok fungsional.</p>

<p><strong>Catatan:</strong> Bab ini mengantar pemeriksaan variasi kedua sebagai syarat minimum yang lebih kuat, sekaligus membedakan minimum, maksimum, dan titik stasioner yang bukan keduanya.</p>

  <details>
  <summary><h3>A. Mengapa syarat perlu belum cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa persamaan Euler-Lagrange belum menjamin minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu</li>
    <li>Titik stasioner</li>
    <li>Kemungkinan maksimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler-Lagrange hanya menyatakan bahwa nilai fungsionalnya stasioner. Keadaan itu dapat berupa minimum, maksimum, atau titik pelana sehingga jawabannya masih perlu diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pemenuhan persamaannya, tandai bahwa syaratnya hanya perlu, lalu lanjutkan ke pemeriksaan tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang memenuhi persamaan Euler-Lagrange dapat memberi nilai fungsional terbesar, bukan terkecil. Latihan: berikan satu contoh pembanding sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal syarat cukup; pengantarnya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi alasan bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Variation*, syarat perlu dan cukup untuk minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan minimum hanya karena persamaan Euler-Lagrange terpenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Variasi kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan variasi kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua fungsional</li>
    <li>Tanda</li>
    <li>Syarat minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kedua adalah turunan kedua nilai fungsional terhadap parameter variasi. Untuk minimum, variasi kedua harus bernilai positif untuk semua variasi yang lenyap di ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nilai fungsionalnya sebagai fungsi parameter, turunkan dua kali, lalu periksa tandanya di parameter nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot turunan kuadrat memberi variasi kedua yang selalu positif sehingga jawabannya minimum. Latihan: periksa tanda variasi kedua untuk pembobot dengan tanda berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus variasi kedua secara panjang; pemakaiannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat utama bab. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pemeriksaan minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa tanda variasi pertama, padahal variasi pertama bernilai nol pada titik stasioner.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan minimum, maksimum, dan titik pelana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga kemungkinan titik stasioner fungsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda positif</li>
    <li>Tanda negatif</li>
    <li>Tanda berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi kedua yang selalu positif menandakan minimum, selalu negatif menandakan maksimum, dan yang tandanya berubah menandakan titik pelana. Titik pelana tetap stasioner tetapi bukan ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda variasi keduanya, bandingkan dengan tiga kemungkinan, lalu simpulkan jenis titiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang memuat suku negatif dapat memberi variasi kedua bertanda berubah sehingga titiknya pelana. Latihan: golongkan titik untuk pembobot yang variasi keduanya nol di sebagian arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus variasi kedua bernilai nol secara rinci; kasus tanda tegas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil pembedaan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik pelana sebagai titik belok fungsional sehingga istilahnya tercampur.</p>

  </details>

  <details>
  <summary><h3>D. Contoh titik stasioner yang bukan minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh titik stasioner yang bukan minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh sederhana</li>
    <li>Perbandingan nilai</li>
    <li>Pelajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh sederhana dapat disusun dari pembobot yang memuat selisih dua suku sehingga fungsionalnya dapat diperbesar dengan mengubah lintasan. Pada kasus semacam itu, persamaan Euler-Lagrange tetap terpenuhi tetapi jawabannya bukan minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pembobot semacam itu, selesaikan persamaan Euler-Lagrange, lalu bandingkan dengan kandidat lain yang lebih baik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot turunan kuadrat dikurangi fungsi kuadrat memberi fungsi sinus yang stasioner tetapi bukan minimum. Latihan: bandingkan nilainya dengan lintasan garis lurus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas contoh yang lebih rumit; contoh pembanding sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi peringatan praktis. Sumber: Paul's Online Math Notes, *Calculus — Second Derivative Test*, uji turunan kedua sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap jawaban persamaan Euler-Lagrange adalah minimum.</p>

  </details>

  <details>
  <summary><h3>E. Peran ujung dalam kestabilan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh panjang selang pada sifat jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang selang</li>
    <li>Perubahan tanda</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebagian masalah, jawaban yang minimum untuk selang pendek berubah menjadi titik pelana untuk selang yang lebih panjang. Perubahan itu terjadi ketika variasi kedua berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa variasi kedua sebagai fungsi panjang selang, cari titik perubahan tandanya, lalu simpulkan batas keberlakuannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi sinus dengan selang lebih panjang daripada satu periode memberi variasi kedua bertanda berubah. Latihan: tentukan panjang selang yang membuat tanda variasi keduanya berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis kestabilan secara menyeluruh; contoh perubahan tanda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan D serta menjadi catatan penting. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Second Variation*, syarat perlu dan cukup untuk minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jawaban yang minimum pada satu selang selalu minimum pada selang lain.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa untuk menilai jawaban masalah variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu</li>
    <li>Syarat cukup</li>
    <li>Pemeriksaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memuat pemenuhan persamaan Euler-Lagrange, pemenuhan syarat batas, tanda variasi kedua, dan perbandingan nilai fungsional dengan kandidat lain. Keempat butir itu memberi gambaran yang lebih lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keempat butir itu secara berurutan, lalu susun kesimpulan beserta batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban yang memenuhi semua butir dapat disebut minimum pada kelas fungsi yang dibandingkan. Latihan: terapkan daftar ini pada jawaban Bab 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjanjikan bukti menyeluruh; daftar periksa praktis dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke masalah klasik Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pemeriksaan minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan nilai karena jawabannya sudah memenuhi persamaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi: Lintasan Terpendek dan Masalah Brakistokron</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada dua masalah itu dengan ujung terikat. Masalah dengan gesekan dan masalah dengan beberapa benda tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan dua masalah klasik yang melahirkan kalkulus variasi: lintasan terpendek dan lintasan tercepat turun.</p>

  <details>
  <summary><h3>A. Masalah lintasan terpendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah lintasan terpendek antara dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional panjang busur</li>
    <li>Persamaan tereduksi</li>
    <li>Garis lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah lintasan terpendek menuntut meminimumkan panjang busur di antara semua kurva yang menghubungkan dua titik. Persamaan Euler-Lagrange tereduksi menjadi turunan kedua nol sehingga jawabannya garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsionalnya, terapkan persamaan Euler-Lagrange, integrasikan dua kali, lalu sesuaikan dengan kedua titiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan dari (0, 0) ke (1, 1) memberi panjang √2 ≈ 1,4142, sedangkan lintasan melalui (0, 1) memberi 2. Latihan: hitung panjang lintasan parabolik y = x² yang memberi sekitar 1,4789.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak dapat ditulis sebagai fungsi; grafik fungsi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan masalah dasar Bab 3 dan menjadi aplikasi pertama. Sumber: Paul's Online Math Notes, *Calculus — Arc Length*, perhitungan panjang busur untuk lintasan pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan garis lurus tanpa memeriksa bahwa persamaan Euler-Lagrange memang tereduksi menjadi turunan kedua nol.</p>

  </details>

  <details>
  <summary><h3>B. Rumus waktu tempuh pada brakistokron</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus waktu tempuh masalah brakistokron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekekalan energi</li>
    <li>Kecepatan bergantung tinggi</li>
    <li>Fungsional waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada brakistokron, benda meluncur tanpa gesekan dari keadaan diam sehingga kecepatannya bergantung pada akar tinggi yang sudah ditempuh. Waktu tempuh ditulis sebagai integral panjang busur dibagi kecepatan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kecepatannya dari kekekalan energi, susun integral waktu tempuhnya, lalu tentukan batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan percepatan gravitasi 9,8, waktu tempuh pada lintasan sikloide dari (0, 0) ke (π, 2) sekitar 1,0035. Latihan: tulis fungsional waktunya untuk titik ujung yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan dan putaran benda; benda dianggap partikel tanpa gesekan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan fungsional panjang busur dan menjadi inti masalah kedua. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Brachistochrone*, masalah lintasan tercepat turun.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kecepatan sebagai fungsi waktu, padahal kecepatannya bergantung tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Penyelesaian dengan identitas Beltrami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan brakistokron dengan identitas Beltrami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembobot tanpa x</li>
    <li>Persamaan orde satu</li>
    <li>Sikloide</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot masalah brakistokron tidak memuat peubah bebas secara eksplisit sehingga identitas Beltrami berlaku. Penyelesaian persamaan orde satunya memberi kurva sikloide berparameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syaratnya, terapkan identitas Beltrami, integrasikan, lalu tulis jawabannya dalam bentuk berparameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban brakistokron adalah sikloide dengan x = t − sin t dan y = 1 − cos t untuk parameter satu. Latihan: tentukan titik ujung sikloide pada parameter π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan bentuk berparameter secara panjang; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan identitas Beltrami Bab 5. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 panjang busur dan penerapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan Euler-Lagrange secara langsung sehingga persamaannya tidak terpisah.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan waktu tempuh beberapa lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan waktu tempuh beberapa lintasan pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis lurus</li>
    <li>Lintasan patah</li>
    <li>Pendekatan berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan waktu tempuh menunjukkan bahwa garis lurus bukan lintasan tercepat, meskipun lintasan terpendek. Lintasan yang lebih curam di awal memberi kecepatan lebih besar sehingga waktunya lebih singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu tempuh beberapa lintasan, bandingkan hasilnya, lalu jelaskan mengapa lintasan terpendek bukan tercepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis lurus dari (0, 0) ke (π, 2) memerlukan waktu sekitar 1,1896, sedangkan sikloide hanya sekitar 1,0035. Latihan: hitung waktu untuk lintasan patah dengan satu titik antara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bahwa sikloide benar-benar tercepat; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pemeriksaan hasil. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan terpendek selalu memberi waktu tercepat.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran dari dua masalah klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan pelajaran dari kedua masalah klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran menentukan jawaban</li>
    <li>Peran pembobot</li>
    <li>Generalisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua masalah memakai lintasan yang sama-sama menghubungkan dua titik, tetapi ukuran yang berbeda memberi jawaban berbeda. Pembobot fungsionalnya, bukan letak titik ujungnya, yang menentukan bentuk jawaban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua pembobotnya, hubungkan dengan bentuk jawabannya, lalu susun kesimpulannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot panjang busur memberi garis lurus, sedangkan pembobot waktu memberi sikloide. Latihan: sebutkan satu ukuran lain yang mungkin dan dugaan bentuk jawabannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah dengan ukuran gabungan; dua ukuran tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke prinsip aksi Bab 14. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Brachistochrone*, masalah lintasan tercepat turun.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bentuk jawaban ditentukan oleh letak titik ujung saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Prinsip Aksi Stasioner sebagai Pengantar Fisika</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu partikel dengan satu koordinat dan energi potensial sederhana. Prinsip aksi untuk medan dan sistem banyak partikel tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan persamaan Euler-Lagrange dengan prinsip aksi stasioner yang dipakai fisika, sekaligus menegaskan bahwa nilai stasioner belum tentu minimum.</p>

  <details>
  <summary><h3>A. Bentuk aksi dan fungsi Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk aksi dan fungsi Lagrange untuk satu partikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik</li>
    <li>Energi potensial</li>
    <li>Selisih keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Lagrange untuk satu partikel adalah selisih energi kinetik dan energi potensialnya. Aksi adalah integral fungsi Lagrange terhadap waktu sepanjang lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis energi kinetiknya, tulis energi potensialnya, susun fungsi Lagrange, lalu tulis integral aksinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel bermassa satu pada pegas berpotensial setengah kuadrat simpangan memiliki fungsi Lagrange tertentu. Latihan: tulis fungsi Lagrange untuk partikel jatuh bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan banyak koordinat; satu koordinat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk fungsional Bab 2 dan menjadi kerangka fisika. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Principle of Least Action*, aksi stasioner dan persamaan gerak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan energi kinetik dan potensial, padahal fungsi Lagrange adalah selisihnya.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan persamaan gerak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan gerak dari fungsi Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Euler-Lagrange</li>
    <li>Turunan parsial</li>
    <li>Persamaan Newton</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler-Lagrange yang diterapkan pada fungsi Lagrange memberi persamaan gerak partikel. Untuk potensial sederhana, persamaan itu sama dengan hukum Newton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsial yang diperlukan, susun persamaan Euler-Lagrange, lalu sederhanakan menjadi persamaan gerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi Lagrange partikel pada pegas dengan kekakuan empat memberi persamaan simpangan dengan turunan kedua sama dengan minus empat kali simpangannya. Latihan: turunkan persamaan untuk potensial kubik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gaya tak konservatif; potensial dianggap ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan persamaan Euler-Lagrange Bab 4. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling*, contoh persamaan gerak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada suku potensial sehingga persamaan geraknya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Aksi stasioner, bukan selalu minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa aksi disebut stasioner, bukan minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai stasioner</li>
    <li>Contoh maksimum</li>
    <li>Istilah yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang ditempuh benda membuat aksi bernilai stasioner, tetapi nilainya belum tentu minimum. Pada sebagian selang waktu, lintasan yang sama justru memberi nilai maksimum atau titik pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda variasi keduanya, bandingkan dengan kemungkinan yang ada, lalu gunakan istilah stasioner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang waktu yang cukup panjang, lintasan gerak dapat memberi aksi maksimum. Latihan: sebutkan istilah yang tepat untuk nilai semacam itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti sifat stasioner secara formal; pengantarnya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan pemeriksaan Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan penerapan variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut prinsip aksi minimum untuk semua keadaan, padahal tidak selalu minimum.</p>

  </details>

  <details>
  <summary><h3>D. Contoh osilator harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan osilator harmonik dari prinsip aksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Lagrange</li>
    <li>Frekuensi</li>
    <li>Solusi berosilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Lagrange osilator harmonik memberi persamaan gerak berosilasi dengan frekuensi yang ditentukan kekakuan dan massa. Solusinya berupa kosinus dan sinus dengan amplitudo tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun fungsi Lagrangenya, turunkan persamaan geraknya, tentukan frekuensinya, lalu tulis solusinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kekakuan empat dan massa satu memberi frekuensi dua dan periode π. Latihan: tentukan frekuensi untuk kekakuan sembilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas redaman; osilator tanpa redaman dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan getaran bebas Buku 36 Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan prinsip variasi dalam fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung frekuensi sebagai kekakuan dibagi massa, bukan akar nisbahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas penggunaan prinsip aksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penggunaan prinsip aksi pada buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa gaya tak konservatif</li>
    <li>Satu partikel</li>
    <li>Arah lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip aksi yang dipakai dibatasi pada sistem konservatif dengan satu partikel. Sistem dengan gesekan, medan, dan banyak partikel menuntut perluasan yang tidak dibahas di buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sistemnya konservatif, hitung jumlah partikelnya, lalu tentukan apakah masalahnya tercakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gerak dengan gesekan tidak dapat ditulis dengan fungsi Lagrange sederhana. Latihan: sebutkan dua sistem yang berada di luar batas bab ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perumusan gaya tak konservatif; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke pendekatan numerik Bab 15. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Principle of Least Action*, aksi stasioner dan persamaan gerak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai prinsip aksi pada sistem bergesekan tanpa penyesuaian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Penyelesaian Numerik Masalah Variasi (Pengantar)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada diskretisasi sederhana dengan titik terbagi rata dan pengecekan dengan beberapa jumlah titik. Metode numerik tingkat lanjut tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan diskrit untuk masalah variasi sebagai pengantar metode numerik, yaitu mengganti fungsi dengan titik-titik yang nilainya dicari.</p>

  <details>
  <summary><h3>A. Gagasan diskretisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan diskretisasi pada masalah variasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik terbagi</li>
    <li>Selisih hingga</li>
    <li>Fungsi diganti daftar nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskretisasi mengganti fungsi yang dicari dengan daftar nilai di sejumlah titik terbagi. Turunannya didekati dengan selisih nilai antar titik yang berdekatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik terbaginya, ganti turunannya dengan selisih, lalu tulis fungsionalnya sebagai jumlah hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan dengan empat titik antara diganti oleh lima nilai yang dicari. Latihan: tentukan jumlah nilai untuk enam bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik tak seragam; titik terbagi rata dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan fungsional Bab 2 dan menjadi dasar pendekatan numerik. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Numerical Approaches*, pendekatan diskrit masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti turunan dengan nilai fungsi itu sendiri sehingga fungsionalnya berubah arti.</p>

  </details>

  <details>
  <summary><h3>B. Fungsional sebagai jumlah hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsional sebagai jumlah hingga dan menghitung nilainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah suku</li>
    <li>Panjang tiap bagian</li>
    <li>Penjumlahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional ditulis sebagai jumlah suku yang masing-masing menyatakan sumbangan satu bagian. Nilai jumlah itu menghampiri nilai fungsional sebenarnya bila jumlah bagiannya diperbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selangnya, hitung sumbangan tiap bagian, jumlahkan, lalu bandingkan dengan nilai sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang busur garis lurus dihampiri jumlah yang nilainya tetap √2 ≈ 1,4142 untuk semua jumlah bagian. Latihan: hitung hampiran untuk lintasan patah dengan empat bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pemotongan secara rinci; perbandingan nilai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk yang dihitung. Sumber: Paul's Online Math Notes, *Calculus — Numerical Integration*, jumlah hingga sebagai pendekatan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan tanpa mengalikan dengan panjang tiap bagian sehingga nilainya bergantung skala.</p>

  </details>

  <details>
  <summary><h3>C. Memperbaiki hampiran secara berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki hampiran dengan memperbesar jumlah bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah bagian</li>
    <li>Perubahan nilai</li>
    <li>Kecenderungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran diperbaiki dengan memperbesar jumlah bagian, lalu memeriksa perubahan nilainya. Bila perubahannya mengecil, nilai itu mendekati nilai sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung untuk beberapa jumlah bagian, catat perubahannya, lalu simpulkan kecenderungannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu tempuh sikloide dihampiri dua bagian memberi 1,1896, empat bagian 1,0107, dan delapan bagian 1,0052, mendekati 1,0035. Latihan: hitung untuk enam belas bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orde galat metode; kecenderungan nilainya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi cara pemeriksaan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 pendekatan jumlah untuk panjang busur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran terbaik dari satu jumlah bagian saja.</p>

  </details>

  <details>
  <summary><h3>D. Menyelesaikan masalah diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah diskrit dengan syarat di titik-titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai titik sebagai peubah</li>
    <li>Syarat ujung</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah diskrit, nilai fungsi di titik-titik antara menjadi peubah yang dicari, sedangkan nilai di ujung tetap. Penyelesaiannya menuntut turunan jumlah terhadap tiap peubah bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan peubahnya, tulis jumlahnya, turunkan terhadap tiap peubah, selesaikan, lalu bandingkan dengan jawaban analitis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah lintasan terpendek dengan satu titik antara memberi titik yang terletak pada garis lurus. Latihan: selesaikan dengan dua titik antara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem persamaan besar; jumlah titik kecil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi inti penyelesaian. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 pendekatan jumlah hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa nilai di ujung tetap sehingga turut diturunkan.</p>

  </details>

  <details>
  <summary><h3>E. Batas pendekatan numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas pendekatan numerik yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat hampiran</li>
    <li>Jumlah titik</li>
    <li>Kebutuhan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan numerik hanya memberi hampiran dengan galat yang bergantung jumlah titiknya. Untuk masalah dengan syarat rumit, pendekatan ini lebih praktis daripada penyelesaian analitis, tetapi hasilnya tetap perlu diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir galatnya, periksa dengan beberapa jumlah titik, lalu tentukan apakah ketelitiannya memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran waktu sikloide dengan delapan bagian masih berselisih sekitar 0,0017 dari nilai sebenarnya. Latihan: taksir ketelitian yang diperoleh dengan tiga puluh dua bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis galat formal; pemeriksaan praktis dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Numerical Approaches*, pendekatan diskrit masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil hampiran sebagai nilai eksak tanpa menyebut galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Kalkulus Variasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada kekeliruan yang berkaitan dengan bab-bab sebelumnya. Kekeliruan aritmetika biasa tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul, mulai dari lupa syarat batas sampai salah memilih kasus khusus pembobot.</p>

  <details>
  <summary><h3>A. Lupa syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghindari kekeliruan lupa syarat batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua ujung</li>
    <li>Jumlah konstanta</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menyelesaikan persamaan Euler-Lagrange tanpa menerapkan syarat batas. Jawabannya masih memuat dua konstanta sehingga tidak menentukan satu lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah konstanta jawabannya, terapkan syarat di kedua ujung, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban garis lurus tanpa syarat batas masih memuat kemiringan dan potong sumbu yang belum ditentukan. Latihan: tentukan kedua konstanta untuk ujung (0, 0) dan (2, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah dengan ujung bebas; kasus terikat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian Bab 7 dan menjadi kekeliruan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Boundary Value*, kesalahan penerapan syarat batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat batas pada persamaan yang salah sehingga konstantanya tidak memenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Salah memilih kasus khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan pemilihan kasus pembobot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa peubah bebas</li>
    <li>Tanpa fungsi</li>
    <li>Pemeriksaan syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah memakai identitas Beltrami pada pembobot yang masih memuat peubah bebas, atau memakai ketetapan momentum pada pembobot yang masih memuat fungsi. Keduanya memberi persamaan yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua turunan parsialnya, cocokkan dengan syarat tiap kasus, lalu pilih jalur yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang memuat peubah bebas tidak boleh memakai identitas Beltrami. Latihan: tentukan jalur untuk pembobot yang memuat fungsi dan peubah bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot yang memenuhi satu syarat secara tersamar; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan Bab 6 serta menjadi kekeliruan kedua. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Common Errors*, kekeliruan lazim pada masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kedua jalur sekaligus sehingga konstantanya berlebihan.</p>

  </details>

  <details>
  <summary><h3>C. Kekeliruan turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan pada turunan parsial pembobot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anggapan peubah tetap</li>
    <li>Urutan turunan</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menurunkan pembobot terhadap turunan fungsi, fungsi dan peubah bebas harus dianggap tetap. Kekeliruan pada anggapan itu membuat persamaan Euler-Lagrangenya salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai peubah yang dianggap tetap, hitung turunannya, lalu periksa dengan menurunkan ulang secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan terhadap turunannya menghasilkan bentuk yang memuat fungsi sebagai faktor tetap. Latihan: periksa turunan itu untuk fungsi konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang aturan turunan parsial; pemeriksaan hasil yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penurunan Bab 4 dan menjadi kekeliruan ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), kesalahan turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan fungsi ketika yang diturunkan adalah turunannya.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap stasioner berarti minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan menamai setiap titik stasioner sebagai minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu</li>
    <li>Variasi kedua</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Euler-Lagrange hanya memberi syarat perlu sehingga jawabannya dapat berupa maksimum atau titik pelana. Penamaan minimum menuntut pemeriksaan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda variasi keduanya, bandingkan nilai fungsional dengan kandidat lain, lalu namai titiknya dengan tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot turunan kuadrat dikurangi fungsi kuadrat memberi titik stasioner yang bukan minimum. Latihan: periksa satu jawaban Bab 7 dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian syarat cukup; pemeriksaan praktis dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 12 dan menjadi kekeliruan keempat. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan syarat batas pada masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik pelana sebagai titik belok fungsional sehingga istilahnya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan mengabaikan kendala integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional gabungan</li>
    <li>Pengali</li>
    <li>Nilai kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah dengan kendala integral, menyelesaikan fungsional utamanya saja memberi jawaban yang tidak memenuhi kendalanya. Kendala harus dimasukkan melalui fungsional gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ada kendala, susun fungsional gabungannya, selesaikan, lalu tentukan pengalinya dari nilai kendalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan luas tanpa kendala keliling memberi jawaban yang tidak terbatas. Latihan: periksa jawaban masalah isoperimetrik Bab 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala pertaksamaan; kendala kesamaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke latihan terpadu Bab 17. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Common Errors*, kekeliruan lazim pada masalah variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pengali dari syarat batas, bukan dari nilai kendalanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Persamaan Euler-Lagrange</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pembobot orde satu dan dua dengan ujung terikat. Soal yang menuntut perangkat lunak tidak dipakai.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan berbagai bentuk pembobot dalam satu rangkaian latihan penyelesaian, dari penulisan fungsional sampai pemeriksaan jawabannya.</p>

  <details>
  <summary><h3>A. Alur latihan Euler-Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalani alur latihan Euler-Lagrange secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis fungsional</li>
    <li>Susun persamaan</li>
    <li>Periksa jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur latihan dimulai dengan menulis fungsional, dilanjutkan penyusunan persamaan Euler-Lagrange, dan ditutup pemeriksaan jawaban terhadap syarat batas dan nilai fungsionalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsionalnya, susun persamaannya, selesaikan, lalu periksa jawabannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot panjang busur diselesaikan menjadi garis lurus dan diperiksa terhadap kedua ujungnya. Latihan: kerjakan alur yang sama untuk pembobot fungsi ditambah turunan kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan ujung bebas; ujung terikat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab penurunan dan menjadi kerangka latihan. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan persamaan Euler-Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan jawaban sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pembobot tanpa x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pembobot tanpa peubah bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Beltrami</li>
    <li>Orde satu</li>
    <li>Integrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini memakai identitas Beltrami untuk menurunkan orde persamaan, lalu menyelesaikannya dengan integrasi. Pembaca dilatih memeriksa syaratnya lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syaratnya, terapkan identitasnya, integrasikan, lalu sesuaikan dengan syarat batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot perkalian fungsi dengan akar satu tambah kuadrat turunan memberi jawaban kosinus hiperbolik dengan parameter satu dan nilai 1,5431 di x = 1. Latihan: kerjakan dengan parameter dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot tanpa peubah bebas yang tak linear berat; contoh sedang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan identitas Beltrami Bab 5 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 latihan penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas tanpa memeriksa apakah pembobotnya benar-benar tanpa peubah bebas.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pembobot tanpa y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pembobot tanpa fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Momentum konjugat</li>
    <li>Ketetapan</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini memakai ketetapan momentum konjugat sehingga persamaannya turun menjadi orde satu. Penyelesaiannya menuntut integrasi dan penyesuaian dengan syarat batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syaratnya, tulis ketetapan momentumnya, integrasikan, lalu tentukan konstantanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: momentum konjugat tetap sebesar satu memberi turunan fungsi konstan sehingga jawabannya garis lurus. Latihan: selesaikan untuk momentum tetap sebesar akar dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus momentum yang bergantung tanda; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan momentum konjugat Bab 6 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan turunan parsial dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap momentum konjugat sama dengan fungsi sehingga persamaannya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Latihan dengan kendala integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan satu kendala integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsional gabungan</li>
    <li>Pengali</li>
    <li>Nilai kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini menuntut penyusunan fungsional gabungan dengan pengali, penyelesaian persamaan Euler-Lagrange, dan penentuan pengalinya dari nilai kendalanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun fungsional gabungannya, selesaikan persamaannya, tentukan pengalinya, lalu periksa kendalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah isoperimetrik dengan keliling 2π memberi lingkaran berjari-jari satu dan luas sekitar 3,1416. Latihan: kerjakan dengan keliling 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dua kendala sekaligus; satu kendala dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kendala integral Bab 9 dan Subbab A. Sumber: Paul's Online Math Notes, *Differential Equations — Practice*, latihan persamaan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pengali dari syarat batas sehingga kendalanya tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pembobot dengan turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pembobot yang memuat turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde empat</li>
    <li>Empat syarat</li>
    <li>Integrasi berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini menuntut persamaan orde empat dengan empat syarat batas. Penyelesaiannya dilakukan dengan integrasi berulang atau dengan bentuk eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaannya, integrasikan, terapkan empat syaratnya, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot kuadrat turunan kedua memberi fungsi kubik sebagai jawaban dengan empat konstanta. Latihan: terapkan syarat nol dan kemiringan nol di kedua ujung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot dengan turunan ketiga; orde dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 11 dan Subbab A. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan persamaan Euler-Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi dua syarat saja sehingga dua konstanta jawabannya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jawaban latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban latihan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik</li>
    <li>Syarat batas</li>
    <li>Nilai fungsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan sistematis mencakup substitusi ke persamaan Euler-Lagrange, pemenuhan syarat batas, dan perbandingan nilai fungsional dengan kandidat lain. Ketiga butir itu menangkap sebagian besar kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jawabannya, periksa syarat batasnya, hitung nilai fungsionalnya, lalu telusuri bagian yang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban sinus hiperbolik bernilai 1,3130, lebih kecil daripada garis lurus bernilai 1,3333. Latihan: periksa jawaban Latihan Subbab B dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke tinjauan Bab 18. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 latihan penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa syarat batas tanpa memeriksa persamaan Euler-Lagrangenya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan Terpadu Kalkulus Variasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat merangkum dan tidak memperkenalkan teknik baru. Perluasan ke fungsi dua peubah hanya disebut sebagai pengayaan.</p>

<p><strong>Catatan:</strong> Bab ini merangkum masalah, persamaan, syarat batas, dan kendala integral dalam satu kerangka yang dapat dipakai untuk memilih jalur penyelesaian.</p>

  <details>
  <summary><h3>A. Peta masalah dan pembobotnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis masalah ke bentuk pembobotnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang busur</li>
    <li>Waktu tempuh</li>
    <li>Energi lentur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap masalah variasi memiliki pembobot khas: panjang busur untuk lintasan terpendek, kebalikan kecepatan untuk waktu tempuh, dan kuadrat kelengkungan untuk energi lentur. Pengenalan pembobot menunjuk jalur penyelesaiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali ukuran yang dinilai, tulis pembobotnya, lalu cocokkan dengan jalur penyelesaian yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot kebalikan kecepatan menuntun pada masalah brakistokron dengan jawaban sikloide. Latihan: tentukan pembobot untuk masalah permukaan putar dengan luas terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembobot gabungan; satu ukuran dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dan Bab 13 serta menjadi pintu tinjauan. Sumber: MIT OpenCourseWare 18.03SC, *Summary Notes*, peta masalah variasi dan syaratnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembobot dari bentuk jawaban yang diinginkan, bukan dari ukuran yang dinilai.</p>

  </details>

  <details>
  <summary><h3>B. Peta kasus khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kasus khusus pembobot ke jalur penyelesaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa peubah bebas</li>
    <li>Tanpa fungsi</li>
    <li>Kasus umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot tanpa peubah bebas diselesaikan dengan identitas Beltrami, pembobot tanpa fungsi dengan ketetapan momentum, dan pembobot umum dengan persamaan Euler-Lagrange langsung. Peta ini mempercepat pemilihan jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua turunan parsialnya, tentukan kasusnya, lalu pilih jalurnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembobot yang hanya memuat turunan fungsi memenuhi kedua kasus khusus sehingga jalur mana pun berlaku. Latihan: petakan pembobot fungsi ditambah kuadrat turunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang memenuhi syarat secara tersamar; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dan Bab 6 serta menjadi peta kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan penerapan variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai identitas Beltrami pada pembobot yang hanya memenuhi syarat momentum.</p>

  </details>

  <details>
  <summary><h3>C. Peta syarat batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis ujung ke syarat yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terikat</li>
    <li>Ujung bebas</li>
    <li>Ujung pada kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ujung terikat menuntut nilai fungsi, ujung bebas menuntut syarat alami berupa turunan parsial nol, dan ujung pada kurva menuntut syarat transversalitas. Peta itu membantu memastikan jumlah syaratnya cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan status tiap ujungnya, tetapkan syaratnya, lalu hitung jumlah syarat terhadap jumlah konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah dengan satu ujung bebas dan satu ujung terikat memerlukan satu syarat alami. Latihan: petakan syarat untuk masalah dengan kedua ujung bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ujung yang bebas tetapi terhalang; kasus bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan menjadi peta ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan turunan dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi syarat batas biasa pada ujung bebas sehingga syaratnya berlebihan.</p>

  </details>

  <details>
  <summary><h3>D. Peta kendala dan pengali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kendala integral ke bentuk fungsional gabungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kendala</li>
    <li>Pengali tetap</li>
    <li>Penentuan pengali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala integral dimasukkan melalui fungsional gabungan dengan satu pengali tetap. Pengalinya ditentukan dari nilai kendala, bukan dari syarat batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kendalanya, susun fungsional gabungannya, selesaikan, lalu tentukan pengalinya dari nilai kendalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala keliling tetap pada masalah luas memberi lingkaran dengan jari-jari bergantung kelilingnya. Latihan: petakan kendala pada masalah volume dan luas permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala pertaksamaan; kendala kesamaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 9 dan menjadi peta keempat. Sumber: Paul's Online Math Notes, *Differential Equations — Summary*, ringkasan persamaan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pengali dari syarat batas sehingga kendalanya tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Peta pemeriksaan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan langkah pemeriksaan jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu</li>
    <li>Syarat batas</li>
    <li>Variasi kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan jawaban berjalan dari pemenuhan persamaan Euler-Lagrange, pemenuhan syarat batas, sampai tanda variasi keduanya. Ketiga langkah itu memberi keyakinan yang lebih besar daripada satu langkah saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa persamaannya, periksa syarat batasnya, lalu periksa tanda variasi keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban yang memenuhi ketiganya dapat disebut minimum pada kelas fungsinya. Latihan: terapkan peta ini pada jawaban Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan syarat cukup secara menyeluruh; peta praktis dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 12 dan menjadi peta kelima. Sumber: MIT OpenCourseWare 18.03SC, *Summary Notes*, peta masalah variasi dan syaratnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan variasi kedua karena jawabannya tampak wajar.</p>

  </details>

  <details>
  <summary><h3>F. Arah lanjutan setelah buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan arah lanjutan setelah buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi dua peubah</li>
    <li>Kendali optimal</li>
    <li>Pendekatan numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah buku ini, pembaca dapat melanjutkan ke variasi fungsi dua peubah, kendali optimal, dan pendekatan numerik. Ketiga arah itu menuntut tambahan teori di luar batas buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan arah lanjutannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variasi fungsi dua peubah sudah disinggung sebagai pengayaan pada Bab 10. Latihan: sebutkan dua arah lanjutan yang paling menarik bagi Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak merinci isi arah lanjutan; kaitannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke studi kasus Bab 19. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan penerapan variasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap buku ini sudah mencakup variasi fungsi dua peubah secara penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Menyelesaikan Masalah Optimasi Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu masalah dengan parameter yang diberikan. Perbandingan beberapa ukuran sekaligus tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu masalah variasi lengkap dari penyusunan integral sampai verifikasi solusinya, dengan satu lintasan terpilih yang diperiksa dari beberapa sisi.</p>

  <details>
  <summary><h3>A. Merumuskan masalah dan parameternya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan masalah variasi studi kasus beserta parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ujung</li>
    <li>Ukuran yang dinilai</li>
    <li>Asumsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perumusan dimulai dengan menetapkan titik ujung, memilih ukuran yang dinilai, dan menuliskan asumsi seperti tanpa gesekan. Asumsi itu membatasi keberlakuan jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan titik ujungnya, pilih ukurannya, tulis asumsi, lalu susun fungsionalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah lintasan tercepat dari (0, 0) ke (π, 2) tanpa gesekan dengan percepatan gravitasi 9,8. Latihan: rumuskan masalah serupa dengan titik ujung (π/2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian parameter; nilai tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan perumusan masalah Bab 1 dan menjadi langkah pertama. Sumber: MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap masalah brakistokron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jawaban tanpa menyebut asumsi sehingga batasnya kabur.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun fungsional waktu tempuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsional waktu tempuh untuk studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekekalan energi</li>
    <li>Kecepatan</li>
    <li>Integral waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional waktu tempuh disusun dari kekekalan energi yang memberi kecepatan bergantung tinggi. Integral waktunya memuat panjang busur dibagi kecepatan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kecepatannya, tulis unsur panjang busurnya, lalu susun integral waktunya beserta batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsional waktu tempuh untuk studi kasus ini memuat akar perbandingan antara satu tambah kuadrat kemiringan dan tinggi. Latihan: tulis fungsionalnya untuk tinggi awal yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gesekan dan putaran; partikel tanpa gesekan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan rumus brakistokron Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 contoh penerapan lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kecepatan sebanding tinggi, padahal sebanding akar tingginya.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan Euler-Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan Euler-Lagrange studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Beltrami</li>
    <li>Sikloide</li>
    <li>Parameter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobot studi kasus tidak memuat peubah bebas sehingga identitas Beltrami berlaku. Penyelesaiannya memberi sikloide berparameter yang harus disesuaikan dengan titik ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan identitasnya, integrasikan, tulis bentuk berparameternya, lalu sesuaikan parameternya dengan titik ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik ujung (0, 0) dan (π, 2) dipenuhi sikloide dengan parameter satu pada parameter sudut π. Latihan: sesuaikan parameter untuk titik ujung (2π, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian parameter yang menuntut penyelesaian numerik; contoh yang sesuai dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan identitas Beltrami Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 contoh panjang busur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyesuaikan parameter dari satu koordinat saja sehingga koordinat lainnya tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung waktu tempuh dan membandingkannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tempuh jawaban dan membandingkannya dengan lintasan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai integral</li>
    <li>Garis lurus</li>
    <li>Hampiran diskrit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tempuh jawaban dihitung dari integralnya dan dibandingkan dengan lintasan lain. Perbandingan itu menunjukkan bahwa lintasan terpendek tidak memberi waktu tercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral waktunya, hitung waktu lintasan pembanding, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sikloide memerlukan waktu sekitar 1,0035, sedangkan garis lurus memerlukan sekitar 1,1896. Latihan: hitung waktu untuk lintasan patah dengan satu titik antara.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat integrasi numerik secara rinci; nilai acuan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan perbandingan Bab 13. Sumber: Paul's Online Math Notes, *Calculus — Applications*, contoh penerapan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis lurus selalu memberi waktu tercepat karena lintasannya terpendek.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun simpulan dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun simpulan studi kasus beserta verifikasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik</li>
    <li>Syarat batas</li>
    <li>Simpulan bersyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi dilakukan dengan memeriksa pemenuhan identitas, syarat batas, dan perbandingan nilai. Simpulan disusun bersyarat pada asumsi tanpa gesekan dan bentuk partikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jawabannya, bandingkan nilainya, lalu susun simpulan yang menyebut asumsinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban sikloide memenuhi syarat batas dan memberi waktu lebih singkat daripada garis lurus. Latihan: susun simpulan untuk studi kasus dengan titik ujung berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penerapan pada rancangan nyata; simpulan pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan seluruh Buku 38. Sumber: MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap masalah brakistokron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun simpulan umum padahal modelnya satu partikel tanpa gesekan.</p>

  </details>

</details>
