<h1>Aproksimasi Numerik dalam Kalkulus</h1>

<p><strong>Catatan:</strong> Batas: metode numerik untuk akar, turunan, integral, dan PDB orde satu beserta analisis galat, pemilihan langkah, dan verifikasi hasil; metode Newton-Raphson dibahas sebagai satu di antara metode akar pada bab awal lalu pengembangannya menjadi milik Buku 08, deret sebagai aproksimasi fungsi menjadi milik Buku 32, dan implementasi komputer menjadi milik cabang Ilmu Komputer.</p>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyatukan cara memperoleh nilai hampiran ketika jawaban eksak tidak terjangkau. Rangkaiannya meliputi klasifikasi galat, tiga metode akar, iterasi titik tetap, perbandingan dan kegagalan metode akar, aturan trapesium dan jumlah Riemann, aturan Simpson, analisis galat integrasi, selisih terhingga untuk turunan, pemilihan lebar langkah, interpolasi polinomial, langkah Euler untuk PDB, kestabilan iterasi, propagasi galat, pertimbangan memilih metode analitik, dua bab latihan terpadu, kesalahan umum, peta metode, latihan aplikasi, studi kasus pemilihan langkah, serta verifikasi hasil terhadap penyelesaian eksak.</p>

<details>
<summary><h2>Bab 1: Pengantar Metode Numerik dan Klasifikasi Galat</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar dan tidak menuntut analisis galat formal yang ketat. Setiap jenis galat diperkenalkan lewat contoh hitung yang dapat diperiksa.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan metode numerik sebagai cara memperoleh nilai hampiran ketika jawaban eksak tidak terjangkau, lalu mengelompokkan galat yang menyertainya.</p>

  <details>
  <summary><h3>A. Mengapa metode numerik diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan situasi yang menuntut metode numerik dan situasi yang tidak memerlukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tanpa rumus tertutup</li>
    <li>Integral tanpa antiturunan elementer</li>
    <li>Perhitungan berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode numerik dipakai ketika jawaban eksak sulit atau tidak mungkin diperoleh dengan rumus tertutup. Metode ini memberi hampiran yang dapat diperbaiki dengan menambah usaha hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah rumus tertutup tersedia, bila tidak pilih metode hampiran, lalu tentukan ketelitian yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar x = cos x tidak memiliki rumus tertutup sehingga ditangani secara numerik. Latihan: tentukan apakah ∫ e^{−x²} dx dari 0 sampai 1 memerlukan metode numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan algoritme yang rumit; contoh dibatasi pada masalah satu variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aproksimasi deret Buku 32 dan menjadi kerangka seluruh Buku 33. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 perhitungan hampiran dan sumber galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap metode numerik selalu lebih baik daripada penyelesaian eksak.</p>

  </details>

  <details>
  <summary><h3>B. Galat pemotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal galat pemotongan dan membedakannya dari galat pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghentian proses tak hingga</li>
    <li>Pengabaian suku sisa</li>
    <li>Perbaikan dengan menambah langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan muncul karena proses yang seharusnya tak hingga dihentikan pada langkah berhingga. Galat ini dapat diperkecil dengan menambah langkah atau suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bagian yang dipotong, taksir besarnya, lalu tentukan apakah penambahan langkah memperkecilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret e^x yang dihentikan pada lima suku meninggalkan galat pemotongan sekitar 0,0016 di x = 1. Latihan: taksir galat pemotongan sin 1 dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat pemotongan secara umum; taksiran dilakukan per contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sisa Taylor Buku 32 Bab 7 dan menjadi jenis galat pertama yang dibahas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran dan galat pada perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan galat pemotongan dengan galat pembulatan.</p>

  </details>

  <details>
  <summary><h3>C. Galat pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana pembulatan angka menimbulkan galat dan bagaimana galat itu menjalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas angka yang disimpan</li>
    <li>Penjalaran melalui operasi</li>
    <li>Perbesaran pada pembagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan muncul karena bilangan disimpan dengan jumlah angka terbatas. Galat ini dapat membesar ketika bilangan kecil dikurangkan atau ketika terjadi pembagian oleh bilangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan banyak angka yang disimpan, hitung selisihnya dengan nilai sebenarnya, lalu periksa apakah operasi berikutnya memperbesarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/3 disimpan sebagai 0,3333 sehingga selisihnya 0,0000333. Latihan: hitung galat 2/3 yang disimpan dengan empat angka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas representasi bilangan mesin secara rinci; hal itu disebut sebagai batas praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi jenis galat kedua yang dibahas. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, pengantar galat pemotongan dan pembulatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan angka selalu memperbaiki hasil tanpa memeriksa galat yang sudah ada.</p>

  </details>

  <details>
  <summary><h3>D. Galat mutlak dan galat relatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat mutlak dan galat relatif serta menafsirkan bedanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih terhadap nilai acuan</li>
    <li>Perbandingan dengan nilai acuan</li>
    <li>Penafsiran ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat mutlak adalah besar selisih terhadap nilai acuan, sedangkan galat relatif adalah galat mutlak dibagi nilai acuan. Galat relatif lebih berguna untuk menilai ketelitian pada nilai berukuran besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai acuan, hitung selisihnya, bagi dengan nilai acuan bila perlu, lalu tafsirkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai 3,14 untuk π memberi galat mutlak 0,00159 dan galat relatif 0,000507. Latihan: hitung keduanya untuk nilai 2,718 untuk e.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi persen pada rumus; penafsiran dilakukan dalam bentuk pecahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menjadi ukuran galat yang dipakai pada bab berikutnya. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, catatan ketelitian perhitungan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai galat mutlak untuk membandingkan ketelitian pada nilai berukuran sangat berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Ketelitian yang dapat dijamin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hasil perhitungan bersama jaminan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat</li>
    <li>Angka yang dijamin</li>
    <li>Pembulatan yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil perhitungan dinyatakan bersama batas galatnya, sehingga pembaca tahu angka mana yang dapat dipercaya. Menulis angka melebihi batas galat termasuk menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas galatnya, tentukan angka pertama yang tidak dijamin, lalu bulatkan hasil sampai angka sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 1,4142 dengan batas galat 0,001 ditulis 1,414. Latihan: bulatkan 2,71828 dengan batas galat 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan formal; posisi angka terhadap batas yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Bab 1 dan menjadi kebiasaan wajib pada seluruh Buku 33. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 perhitungan hampiran dan sumber galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil dengan banyak angka tanpa menyebut batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendekatan Akar Persamaan: Metode Sekan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut mekanisme iterasi dan penghentiannya. Pembandingan kecepatan dengan metode lain dibahas pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode sekan, yaitu iterasi yang memakai dua tebakan awal dan garis potong di antara keduanya untuk menaksir akar persamaan.</p>

  <details>
  <summary><h3>A. Gagasan garis potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana garis potong dua titik dipakai menaksir akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua tebakan awal</li>
    <li>Garis melalui dua titik</li>
    <li>Titik potong dengan sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode sekan memakai garis lurus yang melalui dua titik grafik fungsi. Titik potong garis itu dengan sumbu x menjadi tebakan berikutnya, menggantikan salah satu titik lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dua tebakan, hitung nilai fungsi di keduanya, susun garis potongnya, lalu cari titik potong dengan sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x² − 2 dengan tebakan 1 dan 2 diperoleh titik potong di x = 4/3. Latihan: lanjutkan satu langkah dengan tebakan 2 dan 4/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus secara formal; rumus disusun dari kemiringan garis potong.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembahasan akar pada kalkulus dasar dan menjadi dasar Subbab B. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode sekan dan hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu tebakan saja lalu menyusun garis potong yang tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Rumus iterasi sekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus iterasi sekan secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dengan dua suku sebelumnya</li>
    <li>Pembagi selisih nilai fungsi</li>
    <li>Penggantian tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus sekan menyatakan tebakan baru dari dua tebakan sebelumnya dan nilai fungsinya. Setelah tebakan baru diperoleh, tebakan tertua dibuang dan proses diulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumusnya, hitung nilai fungsi tiap tebakan, lalu perbarui pasangan tebakan untuk langkah berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x² − 2 dari 1 dan 2 diperoleh 1,3333 lalu 1,4 lalu 1,4146. Latihan: lanjutkan dua langkah berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyederhanaan aljabar rumus; perhitungan desimal empat angka dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku metode sekan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 metode hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pasangan tebakan yang sama pada langkah berikutnya sehingga iterasi berhenti bergerak.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria penghentian iterasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kriteria penghentian yang sah dan menerapkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua tebakan</li>
    <li>Nilai fungsi kecil</li>
    <li>Kombinasi keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi dihentikan ketika selisih dua tebakan berurutan lebih kecil dari toleransi, atau ketika nilai fungsinya cukup dekat nol. Kedua kriteria dapat dipakai bersama agar lebih aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan toleransi, hitung selisih tiap langkah, lalu hentikan ketika kriteria terpenuhi dan tulis hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² − 2, langkah keempat memberi 1,4142157 dengan selisih 0,000002 dari tebakan sebelumnya. Latihan: tentukan langkah penghentian untuk toleransi 10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria yang lebih canggih; dua kriteria di atas dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi syarat keabsahan hasil iterasi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh iterasi sekan pada akar kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi karena jumlah langkah habis, bukan karena kriteria terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan metode sekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang membuat metode sekan gagal atau melambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi nol</li>
    <li>Dua tebakan terlalu dekat</li>
    <li>Akar ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode sekan gagal bila nilai fungsi di dua tebakan sama sehingga pembaginya nol. Iterasi juga melambat bila dua tebakan terlalu dekat atau bila akarnya berganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai fungsi di kedua tebakan, bila sama ganti tebakan, lalu amati kecepatan penurunan selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x) = x² dengan tebakan simetris −1 dan 1, nilai fungsinya sama sehingga rumus tidak terdefinisi. Latihan: pilih tebakan lain yang menghindari masalah itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbaikan algoritme; penggantian tebakan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menyambung ke pembandingan metode Bab 5. Sumber: Paul's Online Math Notes, *Calculus I — Newton's Method*, catatan metode sekan sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan iterasi setelah pembagi nol muncul sehingga hasilnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan sekan pada persamaan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode sekan pada persamaan yang mencampur fungsi trigonometri dan polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x = cos x</li>
    <li>Penulisan f(x) = 0</li>
    <li>Pemilihan tebakan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan campuran diselesaikan dengan menulisnya sebagai f(x) = 0 lebih dahulu. Tebakan awal dipilih dari perkiraan letak akar melalui pemeriksaan tanda fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis f(x), periksa tanda di beberapa titik, pilih dua tebakan yang mengapit akar, lalu jalankan iterasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = cos x dipakai f(x) = x − cos x dengan tebakan 0 dan 1, menghasilkan 0,7363; 0,73912; lalu 0,739085. Latihan: lanjutkan satu langkah dan periksa selisihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin konvergensi untuk semua tebakan; pemilihan tebakan yang mengapit akar diutamakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke metode Newton-Raphson Bab 3. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode sekan dan hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua tebakan pada sisi yang sama tanpa memeriksa tanda fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendekatan Akar Persamaan: Metode Newton-Raphson</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membahas mekanisme dan syarat keberhasilan, bukan analisis kecepatan yang formal. Perbandingan kecepatan dengan metode sekan ada pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode Newton-Raphson yang memakai garis singgung di satu tebakan untuk menaksir akar, beserta syarat agar iterasinya berhasil.</p>

  <details>
  <summary><h3>A. Gagasan garis singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana garis singgung di satu titik menaksir akar fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan tunggal</li>
    <li>Garis singgung di titik itu</li>
    <li>Titik potong dengan sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton memakai garis singgung di tebakan awal. Titik potong garis itu dengan sumbu x menjadi tebakan berikutnya, dan proses diulang sampai konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tebakan, hitung nilai dan turunan fungsinya, susun garis singgungnya, lalu cari titik potong dengan sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x² − 2 dengan tebakan 1 diperoleh 1,5 lalu 1,4167. Latihan: lanjutkan satu langkah lagi dan bandingkan dengan √2 = 1,41421356.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus secara formal; rumus disusun dari persamaan garis singgung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode sekan Bab 2 dan menjadi dasar Subbab B. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode Newton dan syarat konvergensinya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai garis potong padahal metode Newton menuntut garis singgung.</p>

  </details>

  <details>
  <summary><h3>B. Rumus iterasi Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus iterasi Newton secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x − f(x)/f'(x)</li>
    <li>Syarat turunan bukan nol</li>
    <li>Perbaruan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Newton menyatakan tebakan baru sama dengan tebakan lama dikurangi nilai fungsi dibagi turunannya. Rumus ini hanya sah bila turunannya tidak nol di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai fungsi dan turunannya, bagi, kurangkan dari tebakan, lalu ulangi dengan tebakan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x² − 2 dari tebakan 1 diperoleh 1,5; 1,41667; 1,4142157. Latihan: hitung dua langkah dari tebakan 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyederhanaan aljabar rumus; perhitungan desimal empat angka dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku metode Newton. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 metode Newton untuk hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan turunan yang bernilai nol sehingga iterasinya meloncat tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi cepat pada akar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa iterasinya cepat menyusutkan galat pada akar sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kuadratik</li>
    <li>Jumlah angka yang berlipat</li>
    <li>Perbandingan dengan sekan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada akar sederhana, metode Newton memperkecil galat dengan orde kuadratik, sehingga jumlah angka benar kira-kira berlipat setiap langkah. Metode sekan lebih lambat karena memakai dua tebakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat galat tiap langkah, periksa perbandingan galat berurutan, lalu simpulkan kecepatannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat 0,0858 lalu 0,00245 lalu 0,0000021 lalu 3,4·10⁻¹² menunjukkan angka benar berlipat tiap langkah. Latihan: catat galat dua langkah berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan orde kuadratik secara formal; penyusutan galat ditunjukkan lewat tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bahan pembanding pada Bab 5. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh Newton pada akar kuadrat dan akar pangkat tiga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kecepatan dari dua langkah saja tanpa memeriksa penyusutan galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan metode Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang membuat metode Newton gagal atau melenceng.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Tebakan jauh dari akar</li>
    <li>Siklus berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton gagal bila turunannya nol di tebakan, dan dapat melenceng bila tebakannya jauh dari akar atau bila iterasinya masuk siklus. Pemilihan tebakan awal karenanya menentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa turunan di tebakan, periksa tanda fungsi di sekitar akar, lalu pilih tebakan yang aman sebelum iterasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x³ − 2x + 2 dengan tebakan 0 diperoleh turunan −2 lalu iterasi berayun tanpa konvergen. Latihan: pilih tebakan lain dan jalankan dua langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori siklus secara formal; gejalanya ditunjukkan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan penting bab ini. Sumber: Paul's Online Math Notes, *Calculus I — Newton's Method*, contoh iterasi dan peringatan turunan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang iterasi dengan tebakan yang sama setelah turunannya nol.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan Newton pada persamaan campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode Newton pada persamaan yang memuat eksponen dan trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan f(x) = 0</li>
    <li>Turunan yang mudah dihitung</li>
    <li>Pemilihan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan campuran diselesaikan setelah ditulis sebagai f(x) = 0. Turunan fungsinya dihitung sekali di awal dan dipakai berulang pada setiap langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis f(x), hitung turunannya, pilih tebakan, lalu jalankan iterasi sampai kriteria penghentian terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = cos x dipakai f(x) = x − cos x dan f'(x) = 1 + sin x, memberi 0,7504 lalu 0,73911. Latihan: lanjutkan satu langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut turunan orde tinggi; hanya turunan pertama yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke metode titik tetap Bab 4. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 metode Newton dan syarat konvergensinya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan ulang dengan rumus yang salah pada langkah berikutnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Metode Titik Tetap dan Kajiannya secara Numerik</h2></summary>

<p><strong>Batas bab:</strong> Syarat konvergensi diperiksa secara numerik lewat pengamatan selisih, bukan lewat pembuktian teoretis. Landasan formalnya berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membahas iterasi berbentuk x_{n+1} = g(x_n) sebagai cara paling sederhana memperoleh hampiran, sekaligus menunjukkan mengapa tidak semua penulisan ulang persamaan berhasil.</p>

  <details>
  <summary><h3>A. Menulis ulang persamaan menjadi x = g(x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan menjadi bentuk titik tetap yang dapat diiterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindahan suku</li>
    <li>Pemilihan bentuk g(x)</li>
    <li>Kesetaraan akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan f(x) = 0 dapat ditulis ulang menjadi x = g(x) dengan berbagai cara. Setiap penulisan ulang memberi iterasi berbeda, dan akar persamaan asli tetap menjadi titik tetap g.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan satu suku x, susun g(x), lalu periksa bahwa akar persamaan asli memenuhi x = g(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² − 2 = 0 dapat ditulis x = (x + 2/x)/2 atau x = 2/x. Latihan: tulis dua bentuk titik tetap untuk x² − 3 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas semua kemungkinan penulisan ulang; dua bentuk pembanding dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode akar Bab 3 dan menjadi dasar Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 catatan iterasi berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan g(x) yang akarnya tidak sama dengan akar persamaan asli.</p>

  </details>

  <details>
  <summary><h3>B. Iterasi dan pemeriksaan selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan iterasi titik tetap dan memeriksa penyusutan selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan awal</li>
    <li>Penerapan g berulang</li>
    <li>Selisih antar tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi dijalankan dengan menerapkan g berulang kali dari satu tebakan awal. Bila selisih antar tebakan menyusut menuju nol, iterasinya menuju titik tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tebakan, hitung g(x) berulang, catat selisihnya, lalu hentikan ketika selisih di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g(x) = (x + 2/x)/2 dari 1 diperoleh 1,5; 1,4167; 1,41422 dengan selisih menyusut. Latihan: jalankan tiga langkah untuk g(x) = 2/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian konvergensi; pengamatan selisih dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti kajian numerik bab ini. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh iterasi x = g(x) dan konvergensinya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi setelah jumlah langkah tertentu tanpa memeriksa selisihnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa satu bentuk berhasil dan yang lain gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan keberhasilan dua bentuk titik tetap lewat kemiringan g.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan g di dekat akar</li>
    <li>Penyusutan atau pembesaran selisih</li>
    <li>Contoh dua bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi berhasil bila kemiringan g di dekat akar lebih kecil dari satu dalam nilai mutlak, sehingga selisih menyusut. Bila kemiringannya lebih besar dari satu, selisih justru membesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan g di dekat akar, periksa nilai mutlaknya, lalu simpulkan apakah iterasinya akan menyusut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: g(x) = (x + 2/x)/2 memiliki kemiringan 0 di √2 sehingga cepat konvergen, sedangkan g(x) = 2/x memiliki kemiringan −1 sehingga berayun. Latihan: periksa kemiringan bentuk ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan syarat kemiringan; syarat dipakai sebagai penjelas gejala yang diamati.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi penjelasan utama perbedaan hasil. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 iterasi titik tetap sebagai pengantar metode akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keberhasilan dari dua langkah awal yang kebetulan menyusut.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan hasil iterasi yang berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala berayun dan menentukan langkah perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai bergantian</li>
    <li>Kemiringan mendekati satu negatif</li>
    <li>Pilihan bentuk lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi berayun bila tebakan bergantian di sekitar akar tanpa menyempit. Gejala ini menandakan kemiringan g mendekati −1, dan perbaikannya adalah memilih bentuk titik tetap lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati dua tebakan berurutan, periksa apakah selisihnya tidak menyusut, lalu ganti bentuk g(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: g(x) = 2/x dari 1 memberi 2; 1; 2; 1 sehingga tidak konvergen. Latihan: ganti bentuk agar iterasinya menyusut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teknik peredaman; penggantian bentuk dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi peringatan praktis bab ini. Sumber: Paul's Online Math Notes, *Calculus I — Newton's Method*, perbandingan dengan iterasi titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ayunan sebagai konvergensi karena nilainya tetap dekat akar.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan titik tetap dengan Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara iterasi titik tetap dan metode Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Newton sebagai bentuk khusus</li>
    <li>Kemiringan nol</li>
    <li>Pilihan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton dapat dipandang sebagai iterasi titik tetap dengan g(x) = x − f(x)/f'(x). Bentuk ini memiliki kemiringan nol di akar sederhana, sehingga konvergensinya cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun g dari rumus Newton, hitung kemiringannya di akar, lalu bandingkan dengan bentuk titik tetap sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x² − 2, bentuk Newton memberi kemiringan 0 di √2. Latihan: periksa kemiringan bentuk Newton untuk x² − 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan syarat kemiringan; perbandingan dilakukan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke perbandingan metode Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 catatan iterasi berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua iterasi titik tetap sama cepatnya dengan Newton.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan Cepat-Lambat dan Kegagalan Metode Akar</h2></summary>

<p><strong>Batas bab:</strong> Perbandingan dilakukan lewat jumlah langkah untuk mencapai toleransi tertentu, bukan lewat analisis orde secara formal. Pembuktian laju konvergensi berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan metode bagi dua, sekan, dan Newton pada soal yang sama, lalu mengumpulkan pola kegagalan yang muncul pada masing-masing metode.</p>

  <details>
  <summary><h3>A. Menyiapkan tabel perbandingan yang adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel perbandingan dengan soal, tebakan, dan toleransi yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal tunggal</li>
    <li>Toleransi seragam</li>
    <li>Kolom jumlah langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan baru bermakna bila soal, tebakan awal, dan toleransi penghentiannya sama. Tabel mencatat langkah, nilai akhir, dan selisih terhadap nilai acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan satu soal, satu toleransi, lalu jalankan setiap metode dan catat langkah sampai kriteria terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² − 2 dengan toleransi 10⁻⁶, bagi dua memerlukan 20 langkah, sekan 6 langkah, Newton 4 langkah. Latihan: susun tabel serupa untuk x² − 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menormalkan biaya hitung per langkah; hanya jumlah langkah yang dibandingkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan tiga metode akar pada Bab 2 sampai Bab 4. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, tabel perbandingan iterasi pada soal yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan metode dengan toleransi berbeda sehingga hasilnya menyesatkan.</p>

  </details>

  <details>
  <summary><h3>B. Metode bagi dua sebagai pembanding aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelebihan dan kekurangan metode bagi dua dalam perbandingan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan konvergensi</li>
    <li>Lambat tetapi pasti</li>
    <li>Syarat tanda berlawanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode bagi dua selalu konvergen bila dua titik awal mengapit akar dengan tanda fungsi berlawanan. Kelemahannya hanya kecepatan, karena setiap langkah memangkas selang menjadi separuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda fungsi di ujung selang, pangkas separuh tiap langkah, lalu hitung galat dari panjang selang akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang [1, 2] memerlukan 20 pemangkasan agar panjangnya di bawah 10⁻⁶. Latihan: hitung jumlah langkah untuk selang [1, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti teorema nilai antara; jaminan diterima sebagai sifat metode.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan berperan sebagai pembanding yang aman. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 perbandingan metode hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bagi dua pada selang yang kedua ujungnya bertanda sama.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur laju lewat penyusutan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju metode dari perbandingan galat berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat berurutan</li>
    <li>Nisbah penyusutan</li>
    <li>Pembacaan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju metode terbaca dari nisbah galat berurutan. Bagi dua memberi nisbah tetap sekitar 0,5, sekan menyusut lebih tajam, dan Newton menyusut paling tajam pada akar sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat galat tiap langkah, hitung nisbahnya, lalu bandingkan dengan pola yang diharapkan pada tiap metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagi dua memberi galat 0,25; 0,125; 0,0625 dengan nisbah 0,5. Latihan: hitung nisbah galat Newton pada dua langkah pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi orde konvergensi; pola nisbah dipakai sebagai pengganti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi alat baca tabel perbandingan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 catatan laju konvergensi metode Newton dan sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nisbah dari galat bertanda sehingga tandanya mengaburkan penyusutan.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan karena tebakan awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana tebakan awal menjatuhkan metode yang tampak unggul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan di titik stasioner</li>
    <li>Tebakan jauh dari akar</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Newton dan sekan bergantung pada tebakan awal, sedangkan bagi dua hanya menuntut pengapit akar. Tebakan di titik stasioner atau terlalu jauh dapat membuat kedua metode cepat itu melenceng.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji beberapa tebakan, catat mana yang gagal, lalu bandingkan dengan hasil bagi dua pada selang yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 2x + 2 dengan tebakan 0 membuat Newton berayun antara 0 dan 1, sedangkan bagi dua pada [−2, −1] tetap berjalan. Latihan: ulangi dengan tebakan −1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah tarik konvergensi secara formal; pengujian tebakan dipakai sebagai pengganti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi sisi lemah metode cepat. Sumber: Paul's Online Math Notes, *Calculus I — Newton's Method*, peringatan kasus tebakan awal yang gagal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode terbaik dari satu tebakan yang kebetulan berhasil.</p>

  </details>

  <details>
  <summary><h3>E. Kegagalan karena bentuk fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk fungsi yang menyulitkan metode tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ganda</li>
    <li>Turunan nol di akar</li>
    <li>Fungsi berosilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar ganda membuat Newton melambat karena turunannya ikut mendekati nol. Fungsi berosilasi cepat menyulitkan pemilihan tebakan, sedangkan bagi dua tetap aman asalkan pengapitnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kerataan grafik di dekat akar, hitung turunan di akar, lalu pilih metode yang tidak bergantung turunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = (x − 1)² memiliki akar ganda di 1 sehingga Newton hanya menyusutkan galat menjadi separuh tiap langkah. Latihan: bandingkan dengan bagi dua pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas modifikasi untuk akar ganda; gejalanya cukup dikenali.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan melengkapi daftar kegagalan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 catatan laju konvergensi metode Newton dan sekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lambatnya Newton sebagai kesalahan hitung, bukan sifat akar ganda.</p>

  </details>

  <details>
  <summary><h3>F. Memilih metode untuk pekerjaan nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode akar berdasarkan jaminan, kecepatan, dan kemudahan turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan jaminan</li>
    <li>Ketersediaan turunan</li>
    <li>Batas waktu hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagi dua dipilih ketika jaminan lebih penting daripada kecepatan. Newton dipilih ketika turunan mudah dihitung dan tebakan awal dapat dipercaya. Sekan dipakai bila turunan sulit diperoleh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kebutuhan jaminan, periksa ketersediaan turunan, lalu pilih metode dan tetapkan kriteria penghentian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk akar x = cos x yang turunannya mudah, Newton dipilih dan mencapai 0,739085 dalam tiga langkah. Latihan: tentukan pilihan untuk fungsi yang turunannya panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode gabungan yang lebih rumit; pilihan di antara tiga metode dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab dan menyambung ke integrasi numerik Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 perbandingan metode hampiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode tercepat tanpa memeriksa apakah tebakan awalnya masuk akal.</p>

  </details>

  <details>
  <summary><h3>G. Membaca hasil akhir bersama batas galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil perbandingan dengan batas galat yang jujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dari kriteria</li>
    <li>Angka yang dijamin</li>
    <li>Penyajian tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil ditulis bersama batas galat yang berasal dari kriteria penghentian. Hasil Newton yang berhenti pada selisih 10⁻⁶ tidak boleh ditulis sampai delapan angka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil batas dari kriteria, tentukan angka terakhir yang dijamin, lalu bulatkan dan sajikan dalam tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 1,41421356 dengan batas 10⁻⁶ disajikan sebagai 1,41421. Latihan: sajikan hasil bagi dua dengan batas 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembulatan berganda; batas diambil dari kriteria terakhir.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi kebiasaan penyajian pada bab berikutnya. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, tabel perbandingan iterasi pada soal yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh angka keluaran iterasi tanpa memeriksa batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendekatan Integral: Aturan Trapesium dan Jumlah Riemann</h2></summary>

<p><strong>Batas bab:</strong> Semua taksiran dihitung dengan lebar langkah seragam. Pemilihan langkah yang tidak seragam tidak dibahas pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menaksir nilai integral tentu ketika antiturunannya sulit diperoleh, mulai dari jumlah Riemann sampai aturan trapesium.</p>

  <details>
  <summary><h3>A. Mengapa integral perlu ditaksir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keadaan yang menuntut taksiran integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan bukan fungsi elementer</li>
    <li>Data pengukuran diskret</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran integral diperlukan ketika antiturunannya tidak dapat ditulis dengan fungsi elementer atau ketika yang tersedia hanya data pada sejumlah titik. Taksiran juga dipakai untuk memeriksa hasil eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketersediaan antiturunan, bila tidak ada pilih aturan taksiran, lalu tentukan lebar langkahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 e^{−x²} dx tidak memiliki antiturunan elementer. Latihan: sebutkan satu integral lain yang serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral lipat atau integral tak wajar; hanya integral tentu berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 dan menjadi pintu masuk integrasi numerik. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 integrasi numerik dengan aturan trapesium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran numerik lebih rendah mutunya daripada hasil eksak dalam segala hal.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah kiri, kanan, dan titik tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah Riemann kiri, kanan, dan titik tengah untuk fungsi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi selang</li>
    <li>Titik wakil</li>
    <li>Pengaruh kemonotonan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah Riemann memakai satu titik wakil pada tiap subselang. Untuk fungsi menaik, jumlah kiri menjadi taksiran bawah dan jumlah kanan menjadi taksiran atas, sedangkan titik tengah biasanya lebih dekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selang menjadi n bagian, pilih titik wakil, jumlahkan nilai fungsi dikali lebar, lalu bandingkan ketiga hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 x² dx dengan n = 4 diperoleh jumlah kiri 0,21875, kanan 0,46875, titik tengah 0,328125, sedangkan nilai eksaknya 1/3. Latihan: hitung ulang dengan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan batas galat jumlah Riemann; perbandingan hasil dipakai sebagai pengganti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar aturan trapesium. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 dan §7.7 aturan trapesium.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik kiri pada fungsi menurun lalu menyebutnya taksiran atas.</p>

  </details>

  <details>
  <summary><h3>C. Aturan trapesium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium dan menjelaskan mengapa ia lebih baik daripada jumlah kiri atau kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata dua jumlah</li>
    <li>Rumus dengan faktor seperdua</li>
    <li>Bentuk geometri trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium mengambil rata-rata jumlah kiri dan jumlah kanan, sehingga galat kedua ujungnya saling meniadakan. Secara geometri, daerah diganti oleh trapesium di tiap subselang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lebar langkah, jumlahkan nilai fungsi di titik dalam dengan bobot satu, ujung dengan bobot seperdua, lalu kalikan lebar langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4 diperoleh 0,742984, sedangkan nilai acuannya 0,746824. Latihan: hitung dengan n = 8 dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan trapesium pada langkah tidak seragam; lebar langkah dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi aturan dasar bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh aturan trapesium dan taksiran galatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai ujung dengan bobot penuh sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh lebar langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana lebar langkah mempengaruhi ketelitian taksiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemangkasan lebar langkah</li>
    <li>Perbaikan hasil</li>
    <li>Batas praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran ialah nilai integral hasil aturan berhingga suku; galat ialah selisihnya terhadap nilai acuan; orde perbaikan menyatakan seberapa cepat galat menyusut ketika lebar langkah diperkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mengecilkan lebar langkah memperbaiki taksiran, tetapi perbaikannya makin kecil pada langkah sangat halus karena galat pembulatan ikut membesar. Langkah kerja: hitung taksiran pada dua lebar, bandingkan galatnya, lalu tetapkan lebar yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: trapesium n = 4 memberi 0,742984 dan n = 8 memberi 0,745866, sedangkan acuannya 0,746824. Latihan: taksir hasil n = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan orde galat trapesium; pola perbaikan dibaca dari tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi alasan pemilihan langkah. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, perbandingan jumlah kiri, kanan, titik tengah, dan trapesium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecilan langkah selalu memperbaiki hasil tanpa batas.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir galat dari selisih dua taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai selisih dua taksiran sebagai penaksir galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua lebar langkah</li>
    <li>Faktor koreksi</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih antara taksiran berlangkah kasar dan halus memberi gambaran besarnya galat taksiran halus. Untuk aturan trapesium, galatnya sekitar sepertiga selisih itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua taksiran, ambil selisihnya, terapkan faktor koreksi, lalu sajikan hasil bersama batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih 0,002882 antara n = 8 dan n = 4 memberi taksiran galat 0,00096 untuk n = 8. Latihan: hitung taksiran serupa untuk n = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstrapolasi Richardson secara rinci; faktor koreksi dipakai sebagai penaksir kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menyambung ke aturan Simpson Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 dan §7.7 aturan trapesium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selisih dua taksiran sebagai batas galat yang pasti.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan trapesium pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan trapesium pada data yang hanya tersedia di sejumlah titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Tidak ada rumus fungsi</li>
    <li>Tafsiran luas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan trapesium dapat dipakai tanpa rumus fungsi asalkan nilai pada titik-titik pengukuran tersedia dan jaraknya sama. Hasilnya ditafsirkan sebagai luas daerah di bawah kurva yang melalui titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel nilai, kalikan lebar jarak, beri bobot seperdua pada ujung, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data kecepatan pada lima waktu berjarak 2 detik memberi jarak tempuh sebagai luas trapesium. Latihan: hitung jarak dari data lima titik lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas data berjarak tidak sama; jarak seragam dianggap syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke aturan Simpson Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 integrasi numerik dengan aturan trapesium.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai data berjarak tidak sama dengan rumus trapesium berjarak seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aturan Simpson dan Ketepatannya</h2></summary>

<p><strong>Batas bab:</strong> Aturan Simpson menuntut jumlah subselang genap. Penurunan rumus lewat polinomial penginterpolasi hanya ditampilkan ringkas, tidak dibuktikan penuh.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan aturan Simpson yang menaksir integral dengan busur parabola pada setiap pasangan subselang, lalu menjelaskan mengapa ketepatannya melampaui aturan trapesium.</p>

  <details>
  <summary><h3>A. Gagasan busur parabola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana busur parabola menggantikan garis lurus pada aturan trapesium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik per pasangan</li>
    <li>Parabola melalui tiga titik</li>
    <li>Luas di bawah busur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson memakai tiga titik berjarak sama untuk menentukan satu parabola, lalu menghitung luas di bawah parabola itu. Karena itu subselangnya dipakai berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil tiga titik berurutan, tentukan parabolanya, hitung luas di bawahnya, lalu jumlahkan untuk seluruh pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik (0; 1), (0,5; 0,6065), dan (1; 0,3679) parabola yang melalui ketiganya menaksir luas ∫ dari 0 sampai 1 e^{−x} dx. Latihan: hitung luas itu dengan rumus Simpson.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus bobot 1, 4, 1 secara penuh; bobot diperoleh dari integrasi parabola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aturan trapesium Bab 6 dan menjadi dasar Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 aturan Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah subselang ganjil sehingga satu subselang tidak mendapat pasangan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Simpson dan bobot 1, 4, 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus Simpson dengan bobot berselang-seling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar langkah h/3</li>
    <li>Bobot 4 pada indeks ganjil</li>
    <li>Bobot 2 pada indeks genap dalam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Simpson mengalikan sepertiga lebar langkah dengan jumlah nilai fungsi berbobot: ujung berbobot 1, titik berindeks ganjil berbobot 4, dan titik berindeks genap di dalam berbobot 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selang menjadi jumlah genap, beri bobot menurut indeks, jumlahkan, lalu kalikan sepertiga lebar langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4 diperoleh 0,746855, sedangkan nilai acuannya 0,746824. Latihan: hitung dengan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penerapan pada jumlah subselang ganjil; syarat genap dianggap mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh Simpson dengan n = 4 dan n = 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar bobot 2 dan 4 sehingga hasilnya menyimpang tanpa terlihat jelas.</p>

  </details>

  <details>
  <summary><h3>C. Ketepatan pada polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa aturan Simpson tepat untuk polinomial sampai derajat tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji polinomial derajat satu sampai tiga</li>
    <li>Hasil eksak</li>
    <li>Perbandingan dengan trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson memberi hasil tepat untuk polinomial berderajat sampai tiga, sedangkan aturan trapesium hanya tepat untuk polinomial derajat satu. Sifat ini menjelaskan ketelitiannya yang tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aturan pada polinomial berderajat naik, bandingkan hasilnya dengan integral eksak, lalu catat derajat tertinggi yang masih tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 x³ dx dengan n = 2, Simpson memberi tepat 1/4, sedangkan trapesium memberi 0,34375 pada x². Latihan: uji ∫ x⁴ dx dan amati penyimpangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat ketepatan itu secara umum; pengujian pada contoh dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alasan pemilihan Simpson. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, ketepatan Simpson pada polinomial kubik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa Simpson tepat untuk semua polinomial tanpa batas derajat.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan Simpson dan trapesium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua aturan pada jumlah titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah titik sama</li>
    <li>Selisih galat</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan jumlah titik yang sama, galat Simpson jauh lebih kecil daripada galat trapesium. Tambahan biayanya hanya bobot yang berbeda, bukan titik baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua taksiran dengan jumlah subselang sama, bandingkan selisihnya terhadap acuan, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^{−x²} dengan n = 4, trapesium memberi galat 0,00384 sedangkan Simpson memberi 0,0000312 (tanda berlawanan). Latihan: ulangi perbandingan dengan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyatakan nisbah galat secara umum; perbandingan dilakukan per contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi dasar pemilihan aturan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 aturan Simpson dan batas galatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan Simpson n = 4 dengan trapesium n = 8 lalu menyimpulkan Simpson lebih buruk.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir galat Simpson dan memperbaiki hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat Simpson dan memperbaiki taksiran dengan selisih dua langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua langkah</li>
    <li>Faktor lima belas</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat Simpson kira-kira seperlima belas selisih antara taksiran berlangkah kasar dan halus. Menambahkan koreksi itu ke taksiran halus memberi hasil yang jauh lebih teliti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua taksiran, ambil selisihnya, bagi lima belas, lalu tambahkan ke taksiran halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S₄ = 0,7468554 dan S₈ = 0,7468261 memberi koreksi 0,00000195 sehingga hasil perbaikan 0,74682417, sangat dekat acuan 0,7468241. Latihan: terapkan pada fungsi lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstrapolasi berulang; satu tingkat koreksi dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menutup rangkaian aturan integral. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, ketepatan Simpson pada polinomial kubik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih dengan lima, bukan lima belas, sehingga koreksinya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>F. Memilih aturan untuk ketelitian yang diminta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara trapesium dan Simpson berdasarkan ketelitian dan usaha hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian yang diminta</li>
    <li>Jumlah titik tersedia</li>
    <li>Kemudahan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trapesium dipilih bila data hanya tersedia pada sedikit titik atau bila fungsi kurang mulus. Simpson dipilih bila ketelitian tinggi diperlukan dan fungsi cukup mulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketelitian yang diminta, hitung perkiraan galat tiap aturan, lalu pilih aturan yang paling ekonomis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk empat angka benar pada e^{−x²}, Simpson n = 8 sudah memadai sedangkan trapesium memerlukan n jauh lebih besar. Latihan: tentukan aturan untuk tiga angka benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi tak mulus berkeping; pemilihan dibatasi pada fungsi mulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke analisis galat Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 aturan Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Simpson untuk data yang titiknya tidak berjarak sama.</p>

  </details>

  <details>
  <summary><h3>G. Fungsi berpuncak tajam dan batas keberlakuan Simpson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk fungsi yang membuat keunggulan Simpson berkurang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak sempit di dalam selang</li>
    <li>Turunan keempat besar</li>
    <li>Pilihan aturan lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpson mengandaikan fungsi cukup mulus pada setiap pasangan subselang. Bila fungsi memiliki puncak sempit, busur parabola pada subselang itu tidak mampu mengikutinya dan galatnya membesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk grafik, cari puncak sempit, bila ada perhalus langkah di sekitar puncak atau pakai aturan trapesium dengan langkah kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi berpuncak sempit di dekat 0,5 memerlukan n jauh lebih besar daripada yang diperkirakan rumus galat berbasis turunan keempat maksimum. Latihan: bandingkan hasil n = 8 dan n = 16 pada fungsi semacam itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan adaptif yang memusatkan titik di sekitar puncak; gejalanya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Subbab C sampai E dan menutup Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 aturan Simpson dan batas galatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas galat Simpson selalu terpenuhi tanpa memeriksa kemulusan fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Galat Pembulatan dan Galat Pemotongan dalam Integrasi</h2></summary>

<p><strong>Batas bab:</strong> Rumus batas galat dipakai sebagai alat taksir, bukan dibuktikan. Turunan yang muncul dalam rumus diambil nilai maksimumnya pada selang integrasi.</p>

<p><strong>Catatan:</strong> Bab ini memisahkan dua sumber galat pada integrasi numerik, yaitu galat pemotongan yang berasal dari rumus hampiran dan galat pembulatan yang berasal dari penyimpanan angka.</p>

  <details>
  <summary><h3>A. Dua sumber galat pada satu taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan galat pemotongan dan galat pembulatan pada satu perhitungan integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal galat pemotongan</li>
    <li>Asal galat pembulatan</li>
    <li>Arah pengaruh langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan menyusut ketika langkah diperkecil, sedangkan galat pembulatan cenderung membesar karena jumlah penjumlahan bertambah. Keduanya bekerja berlawanan arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung taksiran pada beberapa lebar langkah, amati galat total, lalu tentukan lebar tempat galat total terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada trapesium, galat pemotongan n = 4 sebesar 0,00384. Latihan: jelaskan apa yang terjadi bila langkah diperhalus sampai 10⁻⁸.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aritmetika mesin secara rinci; galat pembulatan ditaksir secara kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aturan trapesium dan Simpson Bab 6 sampai Bab 7. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, sumber galat pembulatan pada penjumlahan panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecilan langkah selalu memperkecil galat total.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat trapesium dengan turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas galat trapesium yang memuat turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus batas galat</li>
    <li>Nilai maksimum turunan kedua</li>
    <li>Pengaruh n kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat trapesium sebanding dengan panjang selang, kuadrat lebar langkah, dan nilai maksimum turunan kedua. Karena bergantung pada n kuadrat, penggandaan n memperkecil batas sekitar empat kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan turunan kedua, cari nilai maksimumnya pada selang, masukkan ke rumus, lalu selesaikan untuk n bila batas yang diminta diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4, batas galatnya 0,01042 sedangkan galat sebenarnya 0,00384. Latihan: hitung batas itu untuk n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus batas galat; rumus dipakai langsung dengan turunan maksimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat taksir utama trapesium. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 batas galat aturan trapesium dan Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan kedua di titik ujung saja, padahal yang diperlukan nilai maksimumnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas galat Simpson dengan turunan keempat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas galat Simpson yang memuat turunan keempat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan keempat</li>
    <li>Pengaruh n pangkat empat</li>
    <li>Perbandingan dengan trapesium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat Simpson memuat turunan keempat dan bergantung pada n pangkat empat, sehingga penyusutannya jauh lebih cepat daripada trapesium. Turunan keempat yang besar memperkecil keunggulan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan keempat, cari maksimumnya, masukkan ke rumus batas, lalu bandingkan dengan batas trapesium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^{−x²} dengan n = 4, batas galat Simpson 0,0002604 sedangkan galat sebenarnya 0,0000312. Latihan: hitung batas untuk n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus turunan keempat tak terbatas; fungsi dianggap cukup mulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan melengkapi pasangan batas galat. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh batas galat dengan turunan kedua dan keempat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus batas Simpson untuk n ganjil yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan jumlah subselang dari batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah subselang terkecil yang memenuhi ketelitian yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian pertidaksamaan</li>
    <li>Pembulatan ke atas</li>
    <li>Syarat genap untuk Simpson</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah subselang diperoleh dengan menyelesaikan pertidaksamaan batas galat lebih kecil dari toleransi. Hasilnya dibulatkan ke atas, dan untuk Simpson dibulatkan lagi ke bilangan genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun pertidaksamaan, selesaikan untuk n, bulatkan ke atas, lalu sesuaikan dengan syarat genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuntut galat trapesium di bawah 10⁻⁴ pada e^{−x²} memerlukan n = 41. Latihan: hitung n untuk toleransi 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan n yang jauh lebih besar dari kebutuhan; nilai terkecil yang memenuhi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi penerapan praktisnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 taksiran galat integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah sehingga batas galat justru terlampaui.</p>

  </details>

  <details>
  <summary><h3>E. Ketika galat pembulatan mendominasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika galat pembulatan menjadi lebih besar daripada galat pemotongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah penjumlahan besar</li>
    <li>Selisih bilangan hampir sama</li>
    <li>Batas praktis langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan mendominasi ketika langkah sangat halus sehingga penjumlahannya sangat banyak, atau ketika nilai fungsi saling meniadakan. Pada keadaan itu, memperhalus langkah tidak lagi menolong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati apakah hasil berhenti membaik ketika langkah diperhalus, periksa orde nilainya, lalu hentikan penghalusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil trapesium dengan langkah 10⁻⁸ pada fungsi bernilai sekitar 1 memberi galat pembulatan orde 10⁻⁸ kali jumlah suku. Latihan: jelaskan mengapa hasilnya dapat berhenti membaik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis galat mesin secara mendalam; gejala praktisnya yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menjadi peringatan penutup. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, sumber galat pembulatan pada penjumlahan panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memperhalus langkah setelah hasil berhenti berubah secara berarti.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendekatan Turunan melalui Selisih Terhingga</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada turunan pertama di titik dalam. Turunan orde tinggi hanya disinggung pada satu contoh dan tidak diturunkan rumusnya.</p>

<p><strong>Catatan:</strong> Bab ini menaksir turunan dengan hasil bagi selisih, membandingkan tiga bentuk selisih, dan menjelaskan sumber galat pada masing-masing bentuk.</p>

  <details>
  <summary><h3>A. Turunan sebagai limit hasil bagi selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan definisi turunan dengan taksiran selisih berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi selisih</li>
    <li>Pemilihan h kecil</li>
    <li>Batas pemilihan h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan didefinisikan sebagai limit hasil bagi selisih ketika h menuju nol. Dalam perhitungan, h tidak dapat dibuat nol sehingga hasil bagi itu menjadi taksiran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hasil bagi selisih, pilih h kecil, hitung nilainya, lalu bandingkan dengan turunan eksaknya bila diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x di 0 dengan h = 0,1, hasil bagi selisih maju memberi 1,0517 sedangkan nilai eksaknya 1. Latihan: hitung dengan h = 0,01 dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sebagai operator pada ruang fungsi; hanya nilai di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi turunan pada kalkulus dasar dan menjadi titik tolak bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 definisi turunan sebagai limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap h yang sangat kecil selalu memberi hasil paling baik.</p>

  </details>

  <details>
  <summary><h3>B. Selisih maju dan selisih mundur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran turunan dengan selisih maju dan mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus maju</li>
    <li>Rumus mundur</li>
    <li>Perbedaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih maju memakai titik di kanan, sedangkan selisih mundur memakai titik di kiri. Keduanya berorde satu, sehingga galatnya sebanding dengan h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai fungsi di dua titik berdekatan, susun selisihnya, bagi dengan jaraknya, lalu catat arah pemakaiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1, selisih maju memberi 1,0517 dan selisih mundur memberi 0,9516. Latihan: hitung keduanya di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat kedua selisih; orde galat dibaca dari pola hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pembanding selisih tengah. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, selisih maju, mundur, dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus maju untuk titik di ujung kanan selang sehingga titik yang diperlukan berada di luar data.</p>

  </details>

  <details>
  <summary><h3>C. Selisih tengah dan keunggulannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selisih tengah lebih teliti daripada selisih satu sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kiri dan kanan</li>
    <li>Penghapusan suku galat</li>
    <li>Orde dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih tengah memakai titik di kedua sisi sehingga suku galat berorde satu saling meniadakan. Akibatnya galatnya berorde dua dan menyusut jauh lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua titik simetris terhadap titik yang ditinjau, susun selisihnya, bagi dua jaraknya, lalu bandingkan dengan selisih satu sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1, selisih tengah memberi 1,00167, jauh lebih dekat ke 1 daripada 1,0517. Latihan: ulangi dengan h = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan deret Taylor yang menjelaskan orde dua; hasilnya dibandingkan lewat angka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bentuk yang dianjurkan. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, selisih maju, mundur, dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah di titik ujung selang yang salah satu sisinya tidak tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh pemilihan h</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan adanya h terbaik dan menjelaskan mengapa h terlalu kecil merugikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan awal</li>
    <li>Pemburukan karena pembulatan</li>
    <li>Nilai h yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil h memperbaiki galat pemotongan, tetapi memperbesar galat pembulatan karena selisih dua bilangan hampir sama. Akibatnya ada nilai h yang memberi hasil paling baik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung taksiran pada beberapa h menurun, catat galatnya, lalu tentukan h dengan galat terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0, h = 0,01 memberi galat 0,00502 pada selisih maju, sedangkan h = 0,001 memberi galat 0,0005. Latihan: amati pola penyusutannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung galat pembulatan secara mesin; gejala penurunan perbaikan yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menjadi batas praktis bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 selisih terhingga untuk taksiran turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih h sekecil mungkin tanpa memeriksa apakah hasilnya masih membaik.</p>

  </details>

  <details>
  <summary><h3>E. Turunan orde dua secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir turunan kedua dengan selisih tengah orde dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus selisih kedua</li>
    <li>Pembagi h kuadrat</li>
    <li>Kegunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua ditaksir dengan selisih nilai di kiri dan kanan dikurangi dua kali nilai di titik itu, dibagi kuadrat jarak. Rumus ini dipakai ketika turunan kedua hanya tersedia lewat data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil tiga titik berjarak sama, susun kombinasinya, bagi dengan kuadrat jarak, lalu bandingkan dengan nilai eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1 diperoleh 1,00083, sedangkan nilai eksaknya 1. Latihan: hitung dengan h = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan orde tiga dan seterusnya; hanya turunan kedua yang dicontohkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menutup rangkaian selisih terhingga. Sumber: Paul's Online Math Notes, *Calculus I — Derivatives*, tafsiran selisih hasil bagi sebagai turunan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan h, bukan h kuadrat, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan taksiran turunan pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju perubahan dari tabel data pengukuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Titik ujung</li>
    <li>Tafsiran laju</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari tabel data, laju perubahan ditaksir dengan selisih nilai dibagi jarak waktu. Di titik ujung hanya selisih satu sisi yang tersedia, sedangkan di titik dalam selisih tengah dapat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel, pilih bentuk selisih sesuai posisi titik, hitung laju, lalu tafsirkan dalam satuan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu pada tiga waktu berjarak 2 menit memberi laju perubahan 0,5 derajat per menit di titik tengah. Latihan: hitung laju di titik ujung dengan selisih satu sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemulusan data berderau; data dianggap cukup teliti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke interpolasi Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 selisih terhingga untuk taksiran turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah di titik ujung sehingga memerlukan data yang tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Langkah dan Galat Pendekatan Turunan</h2></summary>

<p><strong>Batas bab:</strong> Analisis dilakukan lewat tabel galat, bukan lewat penurunan rumus umum. Turunan yang ditinjau dianggap cukup mulus.</p>

<p><strong>Catatan:</strong> Bab ini menelaah hubungan antara lebar langkah dan galat taksiran turunan, termasuk cara membaca orde galat dari tabel hasil hitung.</p>

  <details>
  <summary><h3>A. Membaca orde galat dari tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde galat suatu rumus dengan membandingkan galat pada dua lebar langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggandaan atau pembagian h</li>
    <li>Nisbah galat</li>
    <li>Penentuan pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde galat terbaca dari nisbah galat ketika h dibagi dua. Bila galat menyusut menjadi seperempat, ordonya dua; bila menjadi separuh, ordonya satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat pada dua h yang berbeda dengan nisbah tetap, hitung nisbah galatnya, lalu simpulkan pangkatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selisih tengah e^x, h = 0,1 memberi galat 0,001667 dan h = 0,05 memberi 0,0004167, nisbahnya 4. Latihan: tentukan orde selisih maju dari data serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi O besar; orde dinyatakan sebagai pangkat hasil pengamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan selisih terhingga Bab 9 dan menjadi alat analisis bab ini. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, perbandingan galat selisih maju dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan orde dari satu pasang h yang kebetulan berdekatan.</p>

  </details>

  <details>
  <summary><h3>B. Galat selisih maju secara terperinci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat selisih maju dan memeriksa kesesuaiannya dengan hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku galat seperdua h</li>
    <li>Turunan kedua</li>
    <li>Kesesuaian taksiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat selisih maju kira-kira seperdua h kali turunan kedua di titik itu. Tanda galat bergantung pada tanda turunan kedua sehingga hasil dapat terlalu besar atau terlalu kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan kedua, kalikan dengan seperdua h, lalu bandingkan taksiran galat itu dengan galat sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1, taksiran galat 0,05 sedangkan galat sebenarnya 0,0517. Latihan: ulangi untuk h = 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat; rumus dipakai sebagai taksiran orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memperjelas orde satu. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, penggunaan deret Taylor untuk menaksir galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda galat sehingga arah penyimpangan hasil tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>C. Galat selisih tengah secara terperinci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat selisih tengah dan membandingkannya dengan selisih maju.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku galat seperenam h kuadrat</li>
    <li>Turunan ketiga</li>
    <li>Perbandingan langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat selisih tengah kira-kira seperenam h kuadrat kali turunan ketiga. Karena memuat h kuadrat, galatnya menyusut jauh lebih cepat daripada selisih maju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan ketiga, kalikan seperenam h kuadrat, lalu bandingkan dengan galat sebenarnya pada tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1, taksiran galat 0,001667 sama dengan galat sebenarnya karena turunan ketiga e^x bernilai 1. Latihan: ulangi untuk h = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku galat orde berikutnya; taksiran orde pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi keunggulan selisih tengah. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, perbandingan galat selisih maju dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan kedua pada rumus galat selisih tengah.</p>

  </details>

  <details>
  <summary><h3>D. Memilih h untuk ketelitian yang diminta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan h yang memenuhi toleransi galat taksiran turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian pertidaksamaan</li>
    <li>Pengaruh orde</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar langkah yang memenuhi toleransi diperoleh dengan menyelesaikan pertidaksamaan galat. Untuk selisih tengah, kebutuhan h jauh lebih besar daripada untuk selisih maju pada toleransi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan toleransi, susun pertidaksamaan dengan taksiran galat, selesaikan untuk h, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuntut galat di bawah 10⁻⁴ pada e^x dengan selisih tengah memerlukan h sekitar 0,024. Latihan: hitung h untuk selisih maju dengan toleransi sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memperhitungkan galat pembulatan dalam pemilihan h; batas itu dibahas pada bab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi penerapan praktis. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 orde galat selisih terhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus galat selisih maju untuk menentukan h pada selisih tengah.</p>

  </details>

  <details>
  <summary><h3>E. Batas praktis ketika h terlalu kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa h sangat kecil memberi hasil yang memburuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih bilangan hampir sama</li>
    <li>Kehilangan angka berarti</li>
    <li>Nilai h yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika h sangat kecil, nilai fungsi di dua titik hampir sama sehingga selisihnya kehilangan angka berarti. Galat pembulatan kemudian mendominasi dan hasilnya memburuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung taksiran pada h menurun berturut-turut, catat galatnya, lalu hentikan pengecilan ketika galat berbalik naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x, h = 10⁻⁸ memberi galat lebih besar daripada h = 10⁻⁵ karena kehilangan angka. Latihan: jelaskan gejala itu dengan banyaknya angka yang dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah angka mesin tertentu; gejalanya dijelaskan secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menutup analisis galat turunan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran galat pada perhitungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa h terkecil selalu memberi taksiran terbaik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Interpolasi Polinomial sebagai Penaksir Nilai</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada interpolasi linear dan kuadratik yang dihitung langsung. Rumus pembagi selisih Newton ditampilkan sebagai alat bantu, bukan diturunkan penuh.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan mencocokkan polinomial pada sejumlah titik data agar nilai di antaranya dapat ditaksir, lalu membandingkannya dengan pendekatan Taylor.</p>

  <details>
  <summary><h3>A. Gagasan mencocokkan polinomial pada titik data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa polinomial dipakai untuk menaksir nilai di antara titik data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik data</li>
    <li>Polinomial pencocok</li>
    <li>Penaksiran di antaranya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial dipilih karena mudah dihitung dan cukup lentur untuk mencocokkan beberapa titik. Polinomial berderajat n dapat mencocokkan n + 1 titik, sehingga nilai di antaranya dapat ditaksir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik data, pilih derajat polinomial, cocokkan koefisiennya, lalu hitung nilai di titik yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) dicocokkan oleh x² + 1 sehingga nilai di 0,5 adalah 1,25. Latihan: taksir nilai di 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat interpolasi secara formal; perbandingan dengan fungsi asal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan taksiran turunan Bab 9 dan menjadi dasar interpolasi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, interpolasi linear dan kuadratik pada tabel data.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai polinomial berderajat lebih rendah daripada jumlah titik yang harus dicocokkan.</p>

  </details>

  <details>
  <summary><h3>B. Interpolasi linear antara dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai dengan interpolasi linear dan menaksir galatnya secara kasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik terdekat</li>
    <li>Rumus garis</li>
    <li>Taksiran galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear memakai dua titik terdekat dan menghubungkannya dengan garis lurus. Taksirannya baik bila fungsi nyaris lurus pada selang itu, dan galatnya sebanding dengan kuadrat jarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua titik yang mengapit nilai yang dicari, susun persamaan garisnya, lalu hitung nilainya di titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (1; 2) dan (2; 5) diperoleh taksiran 3,5 di x = 1,5, sedangkan nilai sebenarnya 3,25. Latihan: taksir nilai di 1,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat interpolasi linear; besar galat ditunjukkan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk paling sederhana. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 interpolasi data pada integrasi numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik yang tidak mengapit nilai yang dicari sehingga taksirannya jauh melenceng.</p>

  </details>

  <details>
  <summary><h3>C. Interpolasi kuadratik melalui tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan parabola pada tiga titik dan memakainya menaksir nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik</li>
    <li>Parabola pencocok</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi kuadratik mencocokkan parabola pada tiga titik sehingga melengkung mengikuti data. Hasilnya biasanya jauh lebih dekat daripada interpolasi linear pada data yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga persamaan dari tiga titik, selesaikan koefisiennya, lalu hitung nilai yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) memberi parabola x² + 1 dengan taksiran tepat di 1,5 sebesar 3,25. Latihan: cocokkan parabola pada tiga titik lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas interpolasi berderajat lebih tinggi; tiga titik dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menunjukkan perbaikan ketelitian. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 polinomial Taylor sebagai penginterpolasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun persamaan dari titik yang salah urut sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan interpolasi dengan pendekatan Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan titik acuan antara interpolasi dan deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taylor memusat di satu titik</li>
    <li>Interpolasi mencocokkan banyak titik</li>
    <li>Pilihan pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor memusatkan seluruh informasi turunan di satu titik, sedangkan interpolasi mencocokkan nilai di beberapa titik sekaligus. Interpolasi dipakai untuk data, Taylor dipakai untuk fungsi yang rumusnya diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah yang tersedia rumus fungsi atau tabel data, lalu pilih pendekatan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x yang rumusnya diketahui, Taylor di 0 memberi taksiran baik di dekat 0. Latihan: jelaskan pilihan untuk data hasil pengukuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan ketelitian kedua pendekatan secara formal; perbedaan titik acuan yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyambung ke pendekatan Taylor Buku 32. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, hubungan polinomial Taylor dengan pencocokan nilai di satu titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret Taylor ketika yang tersedia hanya tabel data tanpa turunan.</p>

  </details>

  <details>
  <summary><h3>E. Bahaya polinomial berderajat tinggi pada data berderau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala ayunan pada interpolasi berderajat tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ayunan di antara titik</li>
    <li>Data berderau</li>
    <li>Derajat rendah lebih aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berderajat tinggi yang mencocokkan banyak titik cenderung berayun di antara titik data, terutama bila datanya berderau. Karena itu interpolasi berderajat rendah sering lebih dapat dipercaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil derajat rendah dan derajat tinggi, amati ayunan di antara titik, lalu pilih derajat yang wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencocokkan tujuh titik pengukuran dengan polinomial derajat enam memberi lonjakan di antara titik. Latihan: bandingkan dengan interpolasi linear pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode pemulusan khusus; pemilihan derajat rendah dipakai sebagai jalan keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan D serta menjadi peringatan praktis. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 interpolasi data pada integrasi numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan derajat polinomial setiap kali data bertambah tanpa memeriksa ayunannya.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan interpolasi pada tabel fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai fungsi dari tabel dengan interpolasi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai yang dicari di antara dua baris</li>
    <li>Pemilihan dua atau tiga titik</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel fungsi, titik yang dipakai sebaiknya yang terdekat dengan nilai yang dicari. Dua titik cukup bila perubahan fungsi hampir seragam, tiga titik dipakai bila kelengkungannya nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari baris yang mengapit nilai, pilih dua atau tiga titik terdekat, terapkan interpolasi, lalu sajikan hasil bersama ketelitiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel sin pada 30 dan 45 derajat memberi taksiran sin 40 derajat dengan interpolasi linear 0,6381. Latihan: perbaiki dengan interpolasi kuadratik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tabel dengan jarak tidak seragam; jarak seragam dianggap syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke PDB numerik Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, interpolasi linear dan kuadratik pada tabel data.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik yang berjauhan sehingga taksirannya menyimpang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penyelesaian Numerik PDB Orde Satu (Pendahuluan Euler)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya menyangkut persamaan orde satu dengan nilai awal yang diketahui. Penyelesaian bentuk tertutup dan metode orde tinggi tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan Euler untuk persamaan diferensial orde satu, yaitu penelusuran solusi langkah demi langkah mengikuti kemiringan yang diberikan persamaan.</p>

  <details>
  <summary><h3>A. Masalah nilai awal dan medan kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca masalah nilai awal dan menghubungkannya dengan medan kemiringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan y' = f(x, y)</li>
    <li>Nilai awal</li>
    <li>Arah kemiringan di tiap titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal terdiri atas persamaan diferensial dan satu nilai awal. Persamaan itu memberi kemiringan solusi di setiap titik, sedangkan nilai awal menentukan solusi mana yang ditelusuri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan dan nilai awal, hitung kemiringan di titik awal, lalu telusuri arahnya bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y dengan y(0) = 1 memberi kemiringan 1 di titik awal sehingga solusinya menanjak. Latihan: tentukan kemiringan di titik (0; 2) untuk persamaan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keberadaan dan ketunggalan solusi; keberadaannya dianggap terjamin.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan taksiran turunan Bab 9 dan menjadi dasar metode Euler. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 medan arah dan garis singgung pada PDB orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai awal sehingga solusi yang ditelusuri tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Langkah Euler dan tabel iterasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah Euler dan menyusun tabel iterasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar langkah h</li>
    <li>Perbaruan y</li>
    <li>Tabel x dan y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah Euler memajukan nilai y sebesar h kali kemiringan di titik sekarang. Iterasi diulang sampai x yang diinginkan tercapai, dan hasilnya disusun dalam tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan h, hitung kemiringan, perbarui y, majukan x, lalu ulangi dan catat hasilnya dalam tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y dengan y(0) = 1 dan h = 0,5 memberi 1; 1,5; 2,25; 3,375; 5,0625 sampai x = 2. Latihan: susun tabel untuk h = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas langkah adaptif; lebar langkah dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh tabel iterasi Euler.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kemiringan di titik baru untuk memajukan nilai di titik lama.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur galat Euler terhadap solusi eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil Euler dengan solusi eksak dan menghitung galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksak pembanding</li>
    <li>Galat di titik akhir</li>
    <li>Pengaruh h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat Euler diukur dengan membandingkan hasil iterasi terhadap solusi eksak di titik yang sama. Galatnya menyusut kira-kira sebanding dengan h, sehingga pemangkasan h memberi perbaikan yang lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari solusi eksaknya, hitung nilai di titik akhir, bandingkan dengan hasil Euler, lalu hitung galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y sampai x = 2 memberi 5,0625 untuk h = 0,5 dan 5,9605 untuk h = 0,25, sedangkan solusi eksaknya 7,3891. Latihan: hitung galat untuk kedua h itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat Euler; perbandingan angka dipakai sebagai pengganti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi ukuran mutu metode. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Differential Equations*, metode Euler sebagai pendekatan langkah demi langkah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.</p>

  </details>

  <details>
  <summary><h3>D. Euler selalu menaksir terlalu rendah pada fungsi cekung ke atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arah penyimpangan Euler pada solusi yang cekung ke atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan di awal langkah</li>
    <li>Solusi sebenarnya makin menanjak</li>
    <li>Arah galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Euler memakai kemiringan di awal langkah, sedangkan pada solusi cekung ke atas kemiringannya terus bertambah. Akibatnya hasil Euler selalu berada di bawah solusi sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kecekungan solusi, bandingkan hasil Euler dengan solusi eksak, lalu tentukan arah galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y' = y hasil Euler 5,0625 selalu di bawah 7,3891. Latihan: tentukan arah galat untuk y' = −y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas solusi cekung ke bawah secara terpisah; arah galat dibaca dari contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjelaskan pola galatnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 medan arah dan metode Euler ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat Euler selalu positif tanpa memeriksa kecekungan solusi.</p>

  </details>

  <details>
  <summary><h3>E. Memperkecil langkah dan batas praktisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan langkah yang memadai dan mengenali batas praktisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah langkah</li>
    <li>Perbaikan galat</li>
    <li>Kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil h memperbaiki galat, tetapi jumlah langkah bertambah dan galat pembulatan menumpuk. Pada persamaan tertentu, langkah yang terlalu besar bahkan membuat hasilnya menyimpang jauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil pada beberapa h, bandingkan galatnya, lalu pilih h yang memberi ketelitian memadai dengan langkah terjangkau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y' = y, h = 0,25 memberi galat 1,4286 sedangkan h = 0,125 memberi 0,8058. Latihan: taksir galat h = 0,0625.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menganalisis kestabilan secara formal; gejalanya ditunjukkan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyambung ke kestabilan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Differential Equations*, metode Euler sebagai pendekatan langkah demi langkah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih h sangat kecil tanpa mempertimbangkan penumpukan galat pembulatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kestabilan, Divergensi, dan Pengendalian Iterasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat gejala dan pengendalian praktis. Analisis kestabilan formal dengan bilangan kompleks berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini membahas keadaan ketika iterasi numerik menghasilkan nilai yang makin jauh dari solusi, beserta cara mengenali dan mengendalikannya.</p>

  <details>
  <summary><h3>A. Tanda-tanda divergensi pada iterasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala divergensi dari tabel iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai membesar</li>
    <li>Tanda berganti-ganti</li>
    <li>Selisih antar langkah membesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi divergen bila nilainya makin jauh dari solusi, sering dengan tanda yang berganti-ganti. Selisih antar langkah juga membesar, bukan menyusut seperti pada iterasi yang sehat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel iterasi, periksa pola nilainya, lalu bandingkan dengan solusi eksak bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = −10y dengan h = 0,25 memberi y(1) = 5,0625 sedangkan solusi eksaknya mendekati nol. Latihan: susun tabel untuk h = 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria kestabilan secara aljabar; gejalanya dibaca dari tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan langkah Euler Bab 12 dan menjadi pintu masuk kestabilan. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, gejala divergensi ketika langkah terlalu besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai yang berganti tanda sebagai osilasi solusi, bukan gejala divergensi.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh langkah terhadap kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa langkah terlalu besar merusak hasil meskipun metodenya benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas langkah</li>
    <li>Contoh h kecil dan besar</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan dengan laju perubahan besar, langkah yang terlalu besar membuat iterasi melampaui solusi dan membesar. Langkah yang cukup kecil menjaga hasilnya tetap mendekati solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji beberapa h, catat hasil akhirnya, lalu tentukan h terbesar yang masih memberi hasil wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = −10y dengan h = 0,1 memberi 0, h = 0,2 memberi −1, dan h = 0,25 memberi 5,0625. Latihan: uji h = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan batas langkah secara umum; batas dibaca dari percobaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penjelasan utama gejalanya. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan kestabilan pada penelusuran solusi PDB.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode Euler selalu buruk padahal yang salah adalah pilihan langkah.</p>

  </details>

  <details>
  <summary><h3>C. Kestabilan pada persamaan dengan laju besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa persamaan dengan laju besar menuntut langkah sangat kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien laju</li>
    <li>Kebutuhan langkah</li>
    <li>Biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar koefisien laju, semakin kecil langkah yang diperlukan agar iterasi tetap stabil. Karena itu persamaan semacam itu menuntut biaya hitung tinggi pada metode Euler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa koefisien laju, tentukan batas langkah dari percobaan, lalu perkirakan jumlah langkah yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y' = −10y, h = 0,2 masih tidak stabil sedangkan h = 0,1 stabil. Latihan: tentukan batas untuk y' = −20y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi kaku atau metode implisit; batas praktis yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjelaskan hubungan dengan koefisien. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 catatan batas langkah metode Euler.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langkah yang sama untuk semua persamaan tanpa memeriksa koefisiennya.</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian iterasi dengan pemeriksaan mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemeriksaan mandiri pada iterasi yang dijalankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua langkah</li>
    <li>Pemeriksaan tanda</li>
    <li>Penghentian dini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi dikendalikan dengan membandingkan hasil dua langkah berbeda dan memeriksa tanda hasilnya. Bila keduanya jauh berbeda atau tandanya tidak wajar, langkah diperkecil sebelum iterasi dilanjutkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan iterasi dengan dua h, bandingkan hasil akhirnya, periksa tanda, lalu putuskan apakah h perlu diperkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil h = 0,25 yang bernilai 5,0625 pada solusi menurun langsung menandakan masalah. Latihan: susun pemeriksaan untuk persamaan menurun lainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendali langkah otomatis; pemeriksaan manual dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi kebiasaan kerja. Sumber: Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh hasil Euler yang berayun membesar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan iterasi setelah hasilnya jelas tidak wajar.</p>

  </details>

  <details>
  <summary><h3>E. Divergensi pada iterasi akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali divergensi pada metode akar dan membedakannya dari divergensi PDB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan menjauh</li>
    <li>Nilai fungsi membesar</li>
    <li>Perbaikan tebakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi akar juga dapat divergen, yaitu ketika tebakan makin jauh dari akar. Gejalanya berbeda: nilai fungsinya membesar, bukan sekadar berganti tanda seperti pada PDB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati nilai fungsi tiap langkah, periksa apakah membesar, lalu ganti tebakan atau metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: metode Newton pada f(x) = x³ − 2x + 2 dari tebakan 0 berayun antara 0 dan 1 tanpa menyusut. Latihan: tentukan tebakan lain yang konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan kedua jenis divergensi secara formal; gejalanya dibedakan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 3 sampai Bab 5 dan menyatukan gejala divergensi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, gejala divergensi ketika langkah terlalu besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan divergensi PDB dengan divergensi iterasi akar karena keduanya berganti tanda.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun prosedur pengendalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur kerja yang mencegah hasil menyesatkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan langkah awal</li>
    <li>Pemeriksaan hasil</li>
    <li>Pencatatan batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur yang aman dimulai dari langkah yang cukup kecil, disertai pemeriksaan hasil pada dua langkah berbeda dan pencatatan batas galat. Hasil yang lolos pemeriksaan baru disajikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan h awal, jalankan dua kali dengan h berbeda, periksa kestabilan dan tanda, lalu sajikan hasil bersama batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 5,0625 pada solusi menurun ditolak, sedangkan 0,0000 dari h = 0,1 diterima dengan catatan. Latihan: terapkan prosedur pada satu persamaan pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perangkat lunak khusus; prosedur ditulis sebagai langkah manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke propagasi galat Bab 14. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan kestabilan pada penelusuran solusi PDB.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil iterasi tanpa pernah membandingkannya dengan langkah lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Propagasi Galat dalam Rangkaian Perhitungan</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan galat memakai pendekatan diferensial orde pertama. Penjalaran galat pada rangkaian panjang dengan korelasi antar masukan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini membahas bagaimana galat pada besaran masukan menjalar ke hasil akhir, dan operasi mana yang paling memperbesar galat itu.</p>

  <details>
  <summary><h3>A. Diferensial sebagai alat taksir galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai diferensial untuk menaksir galat hasil perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dy = f'(x) dx</li>
    <li>Tafsiran galat masukan</li>
    <li>Batas galat hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial menghubungkan perubahan kecil masukan dengan perubahan hasil melalui turunan. Karena itu galat hasil ditaksir dari galat masukan dikali turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan fungsi hasil, hitung turunannya, kalikan dengan galat masukan, lalu nyatakan batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas lingkaran dengan r = 10 ± 0,05 memberi galat luas sekitar 3,14, sedangkan luasnya 314,159. Latihan: hitung galat luas untuk r = 20 ± 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sebaran galat secara statistik; galat diperlakukan sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan klasifikasi galat Bab 1 dan menjadi dasar propagasi. Sumber: Paul's Online Math Notes, *Calculus I — Differentials*, contoh taksiran galat luas dan volume.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan galat masukan dengan turunan yang salah tanda sehingga batasnya kurang.</p>

  </details>

  <details>
  <summary><h3>B. Penjalaran pada penjumlahan dan perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat hasil penjumlahan dan perkalian dari galat masukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat mutlak pada penjumlahan</li>
    <li>Galat relatif pada perkalian</li>
    <li>Penambahan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penjumlahan, galat mutlak masukannya dijumlahkan. Pada perkalian, galat relatif masukannya yang dijumlahkan, sehingga hasilnya memiliki galat relatif sebesar jumlah galat relatif masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis operasinya, jumlahkan galat yang sesuai jenisnya, lalu ubah ke bentuk yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali 2,0 ± 0,01 dengan 3,0 ± 0,01 memberi galat mutlak 0,05 dan galat relatif 0,00833. Latihan: hitung galat hasil kali 4,0 ± 0,02 dengan 5,0 ± 0,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemungkinan galat saling meniadakan; batas diambil dari penjumlahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi aturan dasar propagasi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, penjalaran galat pada operasi aritmetika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat relatif pada penjumlahan, padahal yang dijumlahkan galat mutlaknya.</p>

  </details>

  <details>
  <summary><h3>C. Penjalaran pada pembagian dan pemangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat hasil pembagian dan pemangkatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif pembagian</li>
    <li>Pengaruh pangkat</li>
    <li>Contoh hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembagian, galat relatif masukannya juga dijumlahkan. Pada pemangkatan, galat relatif hasil adalah pangkat dikali galat relatif dasarnya, sehingga pangkat besar memperbesar galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ke galat relatif, terapkan aturan sesuai operasi, lalu kembalikan ke galat mutlak bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2,0 ± 0,01 dibagi 0,5 ± 0,01 memberi galat relatif 0,025 dan galat mutlak 0,1 pada hasil 4. Latihan: hitung galat pada pangkat tiga dari 2,0 ± 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian oleh bilangan yang mendekati nol secara khusus; batasnya disebut sebagai bahaya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan melengkapi aturan propagasi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 diferensial dan taksiran galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan galat relatif pada pembilang karena hanya memeriksa penyebut.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya pengurangan bilangan hampir sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengurangan dapat merusak ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan angka berarti</li>
    <li>Pembesaran galat relatif</li>
    <li>Contoh hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengurangkan dua bilangan yang hampir sama menghasilkan bilangan kecil dengan galat relatif besar, karena galat mutlaknya tetap. Peristiwa ini disebut kehilangan angka berarti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selisih relatif kedua bilangan, bila sangat kecil susun ulang rumusnya, lalu hitung kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1,234 − 1,233 = 0,001 dengan galat mutlak 0,0005 di tiap masukan memberi galat relatif 1. Latihan: susun ulang rumus yang memuat selisih semacam itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penataan ulang aljabar secara panjang; prinsipnya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi peringatan utama propagasi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, penjalaran galat pada operasi aritmetika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurangan selalu aman karena bilangannya kecil.</p>

  </details>

  <details>
  <summary><h3>E. Menjaga ketelitian pada rangkaian perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkaian perhitungan yang tidak memperbesar galat secara berlebihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan operasi</li>
    <li>Penataan rumus</li>
    <li>Pemeriksaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan operasi mempengaruhi besarnya galat akhir. Mengalikan sebelum mengurangi, atau menata ulang rumus agar tidak memuat selisih bilangan hampir sama, dapat menjaga ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri rangkaian operasi, tandai titik rawan pengurangan, tata ulang bila perlu, lalu periksa hasil akhirnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaksir √(1 + x) − 1 untuk x kecil lebih baik ditata lewat deret daripada dikurangkan langsung. Latihan: tata ulang satu rumus pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pembulatan tiap operasi secara rinci; prinsip penataan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke pemilihan metode Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 taksiran galat melalui diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menata ulang rumus tanpa memeriksa apakah hasil akhirnya masih memenuhi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>F. Menaksir galat hasil bagi dua besaran terukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hasil bagi dua besaran terukur dan menafsirkan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif pembilang dan penyebut</li>
    <li>Pembesaran oleh penyebut kecil</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil bagi dua besaran terukur memuat galat relatif dari kedua besaran itu. Penyebut yang kecil memperbesar galat relatif hasil, sehingga hasil bagi oleh bilangan kecil paling rawan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat relatif masing-masing besaran, jumlahkan, kalikan dengan nilai hasil, lalu sajikan bersama batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 12,0 ± 0,1 gram dibagi volume 4,0 ± 0,1 mL memberi massa jenis 3,0 dengan galat relatif 0,0333. Latihan: hitung galat relatif bila volumenya 1,0 ± 0,1 mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas korelasi antara pembilang dan penyebut; keduanya dianggap bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C pada soal terapan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 taksiran galat melalui diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat mutlak pada pembagian, padahal yang dijumlahkan galat relatifnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kapan Metode Analitik Lebih Baik daripada Numerik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pertimbangan praktis dan tidak menetapkan aturan mutlak. Kedua cara dianggap saling melengkapi, bukan saling menggantikan.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan penyelesaian analitik dan numerik, lalu memberi patokan memilih di antara keduanya untuk pekerjaan nyata.</p>

  <details>
  <summary><h3>A. Nilai hasil eksak yang tidak dapat digantikan hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan hasil eksak yang tidak dimiliki hampiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk tertutup</li>
    <li>Keberlakuan umum</li>
    <li>Kemungkinan analisis lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil eksak memberi bentuk tertutup yang berlaku untuk semua nilai, sehingga dapat dianalisis lebih lanjut. Hampiran hanya memberi angka pada satu titik dan tidak menunjukkan perilaku umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah bentuk tertutup tersedia, bila ada gunakan dan manfaatkan untuk analisis lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ x e^x dx memiliki bentuk tertutup, sedangkan ∫ e^{−x²} dx tidak. Latihan: sebutkan satu integral lain yang memiliki bentuk tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelas fungsi elementer secara formal; contoh dipakai sebagai penanda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh pembahasan integrasi numerik Bab 6 sampai Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 catatan pemilihan cara penyelesaian integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hampiran selalu cukup karena hanya memeriksa satu nilai.</p>

  </details>

  <details>
  <summary><h3>B. Kapan hampiran numerik lebih praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan yang membuat hampiran numerik lebih praktis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan tidak elementer</li>
    <li>Data pengukuran</li>
    <li>Ketelitian terbatas yang cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran numerik lebih praktis ketika antiturunan tidak elementer, ketika yang tersedia hanya data, atau ketika ketelitian yang diperlukan memang terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga keadaan itu, bila salah satunya terpenuhi gunakan metode numerik dengan batas galat yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaksir ∫ dari 0 sampai 1 e^{−x²} dx dengan Simpson n = 8 memberi 0,746826, dan nilai itu sudah memadai untuk banyak keperluan. Latihan: tentukan keadaan pada satu soal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perangkat lunak komputasi; perhitungan tangan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pasangan pertimbangannya. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 perbandingan hasil eksak dan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran untuk fungsi yang antiturunannya sederhana sehingga hasil eksaknya terbuang.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan menyamakan hampiran dengan penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat menyajikan hampiran sebagai penyelesaian eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat yang hilang</li>
    <li>Pemakaian di luar selang</li>
    <li>Penyesatan pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran yang disajikan tanpa batas galat mudah disalahgunakan, terutama di luar selang hitungnya. Penyajian yang benar selalu menyertakan selang keberlakuan dan batas galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah hasil disertai selang dan batas galat, bila tidak lengkapi sebelum disajikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran linear √(1 + x) ≈ 1 + x/2 hanya baik untuk x kecil, sedangkan di x = 1 galatnya mencapai 0,0012. Latihan: tentukan batas x agar galatnya di bawah 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyajian hasil secara baku; prinsip penyertaan batas yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi peringatan penyajian. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, batas keberlakuan hampiran numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran di luar selang yang diuji tanpa memeriksa galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara dua cara lewat perkiraan biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya kedua cara sebelum memutuskan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Usaha memperoleh bentuk tertutup</li>
    <li>Usaha hitung numerik</li>
    <li>Ketelitian yang dicapai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan cara sebaiknya mempertimbangkan usaha memperoleh bentuk tertutup dan usaha hitung numerik untuk mencapai ketelitian yang sama. Cara yang lebih murah dipilih selama ketelitiannya memadai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan usaha kedua cara, bandingkan ketelitian yang tercapai, lalu pilih yang paling sepadan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx, usaha mencari antiturunan sia-sia sehingga Simpson n = 8 lebih murah. Latihan: bandingkan biaya untuk satu integral pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengukur biaya dalam satuan waktu; perbandingan bersifat perkiraan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi patokan keputusan. Sumber: Paul's Online Math Notes, *Calculus II — Integrals*, daya banding teknik integrasi eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cara yang paling rumit hanya karena tampak lebih canggih.</p>

  </details>

  <details>
  <summary><h3>E. Contoh gabungan: memakai keduanya secara berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hasil eksak dan numerik secara berurutan untuk saling memeriksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil eksak sebagai acuan</li>
    <li>Hasil numerik sebagai pemeriksa</li>
    <li>Penyimpangan yang wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil eksak dapat dipakai sebagai acuan untuk menguji perhitungan numerik, dan sebaliknya hasil numerik dapat memeriksa kecurigaan pada hasil eksak. Penyimpangan kecil yang wajar menandakan keduanya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua cara, bandingkan hasilnya, lalu tafsirkan selisihnya sesuai batas galat yang diharapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 x² dx memberi 1/3 secara eksak dan 0,34375 dengan trapesium n = 4, selisihnya 0,0104. Latihan: bandingkan cara yang sama untuk x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; perbandingan manual dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 perbandingan hasil eksak dan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap selisih sebagai kesalahan, padahal selisih kecil itu wajar.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun catatan keputusan untuk soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan singkat berisi alasan pemilihan cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan antiturunan</li>
    <li>Ketelitian yang diminta</li>
    <li>Catatan batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keputusan memuat hasil pemeriksaan antiturunan, ketelitian yang diminta, cara yang dipilih, dan batas galatnya. Catatan itu memudahkan pemeriksaan ulang oleh orang lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hasil pemeriksaan, cara pilihan, dan batas galatnya dalam tiga baris sebelum mulai menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan untuk ∫ e^{−x²} dx menyebut antiturunan tidak elementer, ketelitian empat angka, dan Simpson n = 8. Latihan: susun catatan untuk satu soal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; urutan tiga baris dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup rangkaian pertimbangan bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 catatan pemilihan cara penyelesaian integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis catatan setelah perhitungan selesai sehingga alasannya direkayasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Pendekatan Akar dan Integral</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dengan perhitungan tangan atau tabel. Penyelesaian dituntut menyertakan batas galat, bukan hanya angka akhir.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan metode akar dan integrasi numerik dalam rangkaian soal berjenjang, dari yang langsung sampai yang menuntut pemilihan metode sendiri.</p>

  <details>
  <summary><h3>A. Soal akar dengan pemeriksaan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal akar yang menuntut pemeriksaan tanda sebelum iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda fungsi</li>
    <li>Pemilihan selang</li>
    <li>Iterasi terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal jenis ini menuntut pemeriksaan tanda fungsi di beberapa titik agar selang pengapit akar diketahui. Setelah itu iterasi dijalankan dengan jumlah langkah terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tanda fungsi di beberapa titik, tentukan selang pengapit, jalankan iterasi, lalu tulis hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − x − 1 berganti tanda antara 1 dan 2, dan bagi dua 10 langkah memberi 1,3247. Latihan: lanjutkan tiga langkah lagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut jumlah langkah minimum; yang dinilai ketepatan prosedur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 dalam bentuk latihan. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal campuran akar dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih selang tanpa memeriksa tanda sehingga akarnya tidak terkurung.</p>

  </details>

  <details>
  <summary><h3>B. Soal integral dengan antiturunan yang tidak elementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aturan integrasi yang sesuai untuk fungsi tanpa antiturunan elementer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan antiturunan</li>
    <li>Pilihan aturan</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi tanpa antiturunan elementer, aturan integrasi dipilih berdasarkan kemulusan fungsi dan ketelitian yang diminta. Simpson dipilih bila fungsi mulus dan ketelitiannya tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa antiturunannya, pilih aturan, tentukan n dari batas galat, lalu hitung dan sajikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 sin(x²) dx ditaksir dengan Simpson n = 4 memberi 0,30994. Latihan: hitung dengan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral lipat; hanya integral tentu satu variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aturan integrasi Bab 6 dan Bab 7 dalam bentuk latihan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 dan §7.7 sebagai bahan latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih n tanpa memeriksa apakah batas galatnya memenuhi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>C. Soal gabungan: akar di dalam integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal yang menuntut akar lebih dahulu, lalu integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar sebagai batas integral</li>
    <li>Urutan pengerjaan</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan menuntut akar ditentukan lebih dahulu karena menjadi batas integrasi. Setelah batasnya diketahui, integral ditaksir dengan aturan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan akarnya, pakai sebagai batas, pilih aturan integrasi, lalu hitung dan sajikan kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas ∫ dari 0 sampai a e^{−x} dx dengan a akar x² − 2 = 0 adalah 1,41421, dan integralnya 0,75688. Latihan: hitung dengan a dari akar x³ − 2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut akar dengan ketelitian lebih tinggi daripada integralnya; ketelitian disetarakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 2 sampai Bab 8 dalam satu soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 dan §3.6 soal gabungan metode akar dan integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung integral dengan batas yang masih berupa hampiran kasar tanpa memperbaruinya.</p>

  </details>

  <details>
  <summary><h3>D. Soal perbandingan dua aturan integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua aturan integrasi pada soal yang sama dan menyimpulkan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel dua aturan</li>
    <li>Selisih terhadap acuan</li>
    <li>Kesimpulan pilihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan menuntut tabel berisi hasil kedua aturan pada jumlah subselang sama, selisihnya terhadap acuan, dan kesimpulan aturan yang dipilih beserta alasannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel, hitung kedua taksiran, bandingkan terhadap acuan, lalu tulis kesimpulan beralasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ∫ dari 0 sampai 1 e^{−x²} dx, trapesium n = 4 memberi 0,742984 dan Simpson n = 4 memberi 0,746855 dengan acuan 0,746824. Latihan: ulangi dengan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji statistik; perbandingan angka langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta melatih pengambilan keputusan. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, latihan berjenjang aturan trapesium dan Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua aturan dengan jumlah subselang berbeda tanpa menyebutkannya.</p>

  </details>

  <details>
  <summary><h3>E. Soal mandiri: memilih metode untuk soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sendiri metode untuk soal yang belum pernah dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan soal</li>
    <li>Pemilihan metode</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal mandiri menuntut pembacaan yang cermat untuk menentukan apakah yang dicari akar, integral, atau keduanya. Setelah itu metode dipilih dan hasilnya diperiksa dengan acuan sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca soal, tandai besaran yang dicari, pilih metode, hitung, lalu periksa hasil dengan acuan atau taksiran kasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal menanyakan luas daerah di bawah kurva dengan batas berupa akar, sehingga menuntut akar dan integral. Latihan: susun rencana penyelesaian tanpa menghitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan kunci jawaban tunggal; rencana penyelesaian yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke latihan turunan dan interpolasi Bab 17. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal campuran akar dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menghitung sebelum menandai besaran yang dicari sehingga metode terpilih keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Turunan dan Interpolasi</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan dari tabel nilai atau rumus sederhana. Galat ditaksir dengan perbandingan terhadap nilai eksak atau dengan taksiran orde yang telah dipelajari.</p>

<p><strong>Catatan:</strong> Bab ini melatih taksiran turunan dan interpolasi dalam rangkaian soal berjenjang, termasuk soal yang menuntut pemilihan bentuk selisih dan pemilihan derajat polinomial.</p>

  <details>
  <summary><h3>A. Menaksir turunan dari tabel nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk selisih yang sesuai dengan posisi titik pada tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dalam dan titik ujung</li>
    <li>Ketersediaan dua sisi</li>
    <li>Perhitungan laju</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik dalam tabel dapat memakai selisih tengah yang lebih teliti, sedangkan titik ujung hanya dapat memakai selisih satu sisi. Pemilihan itu menentukan besarnya galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan posisi titik, pilih bentuk selisih, hitung, lalu sebutkan orde galat yang melekat pada bentuk itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel dengan jarak 0,5 memberi taksiran selisih tengah 1,0017 di titik dalam dan selisih maju 1,0517 di titik ujung untuk e^x. Latihan: hitung untuk titik lain pada tabel yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan kemonotonan data; data dianggap teratur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan selisih terhingga Bab 9 dan Bab 10 dalam bentuk latihan. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal taksiran turunan dari tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selisih tengah pada titik ujung sehingga memerlukan nilai di luar tabel.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan taksiran turunan dengan nilai eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mutu taksiran turunan dengan membandingkannya pada nilai eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eksak pembanding</li>
    <li>Galat mutlak</li>
    <li>Kesesuaian dengan taksiran orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mutu taksiran dinilai dari galat mutlaknya dan dari kesesuaiannya dengan taksiran orde yang diharapkan. Bila galat jauh lebih besar dari taksiran orde, ada kesalahan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung taksiran, hitung galatnya, bandingkan dengan taksiran orde, lalu simpulkan mutunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1 selisih tengah memberi galat 0,00167, sesuai dengan taksiran h²/6 = 0,00167. Latihan: periksa kesesuaian itu untuk h = 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji signifikansi; kesesuaian orde dipakai sebagai pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan mandiri. Sumber: Paul's Online Math Notes, *Calculus I — Derivatives*, latihan selisih maju, mundur, dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat kecil selalu berarti rumus yang dipakai sudah benar.</p>

  </details>

  <details>
  <summary><h3>C. Soal interpolasi dengan dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal interpolasi linear dan menaksir galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik pengapit</li>
    <li>Persamaan garis</li>
    <li>Batas galat kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear dipakai bila data hanya dua titik atau bila perubahan fungsi hampir seragam. Galatnya ditaksir dari selisih terhadap nilai sebenarnya bila tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua titik pengapit, susun garisnya, hitung nilai, lalu taksir galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari tabel sin 30 dan 45 derajat, sin 40 derajat ditaksir 0,6381 sedangkan nilai sebenarnya 0,6428. Latihan: taksir sin 35 derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik secara optimum; titik pengapit terdekat dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan interpolasi Bab 11 dalam bentuk latihan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 soal selisih terhingga dan interpolasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik yang keduanya di satu sisi nilai yang dicari.</p>

  </details>

  <details>
  <summary><h3>D. Soal interpolasi dengan tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan parabola pada tiga titik dan menghitung taksiran yang lebih teliti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik</li>
    <li>Penyelesaian koefisien</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi kuadratik menuntut penyelesaian tiga koefisien dari tiga titik. Hasilnya dibandingkan dengan interpolasi linear pada titik yang sama untuk menunjukkan perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga persamaan, selesaikan koefisiennya, hitung nilai, lalu bandingkan dengan hasil interpolasi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) memberi parabola x² + 1, sehingga nilai di 1,5 tepat 3,25. Latihan: cocokkan parabola pada tiga titik lain dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas interpolasi kubik; tiga titik dianggap cukup untuk latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menunjukkan perbaikan ketelitian. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 dan §9.2 latihan turunan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan koefisien tanpa memeriksa apakah parabola yang diperoleh benar-benar melalui ketiga titik.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan: turunan dari hasil interpolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir turunan dengan lebih dahulu menyusun polinomial interpolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial pencocok</li>
    <li>Turunan polinomial</li>
    <li>Tafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan dapat ditaksir dengan menyusun polinomial interpolasi lebih dahulu, lalu menurunkan polinomial itu. Cara ini berguna ketika data tersedia pada beberapa titik berjarak sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan polinomial, turunkan, hitung di titik yang diminta, lalu bandingkan dengan taksiran selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parabola melalui (0; 1), (1; 2), (2; 5) memiliki turunan 2x, sehingga di 1,5 turunannya 3. Latihan: bandingkan dengan selisih tengah dari data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat turunan hasil interpolasi secara formal; perbandingan hasil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 9 dan Bab 11 dalam satu soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal taksiran turunan dari tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan polinomial yang tidak melalui titik data karena koefisiennya salah.</p>

  </details>

  <details>
  <summary><h3>F. Soal mandiri: memilih bentuk taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk taksiran turunan atau interpolasi untuk soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan data</li>
    <li>Pemilihan bentuk</li>
    <li>Penyajian bersama galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal mandiri menuntut pemilihan bentuk berdasarkan data yang tersedia dan ketelitian yang diminta. Penyajiannya selalu menyertakan taksiran galat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca data, tentukan bentuk taksiran, hitung, lalu sajikan hasil bersama taksiran galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data berjarak sama pada lima titik menuntut selisih tengah di tiga titik dalam dan selisih satu sisi di dua titik ujung. Latihan: susun tabel taksiran untuk seluruh titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke kesalahan umum Bab 18. Sumber: Paul's Online Math Notes, *Calculus I — Derivatives*, latihan selisih maju, mundur, dan tengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu bentuk taksiran untuk semua titik tanpa memeriksa posisinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum dalam Komputasi Numerik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis, bukan teori galat. Setiap kekeliruan ditampilkan lewat contoh hitung yang menunjukkan akibatnya.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan numerik, mulai dari pemilihan langkah sampai penyajian hasil, beserta cara menghindarinya.</p>

  <details>
  <summary><h3>A. Menyajikan hasil melebihi ketelitiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyajian angka yang melebihi batas galat hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka yang dijamin</li>
    <li>Pembulatan sesuai batas</li>
    <li>Penyesatan pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan angka melebihi batas galat menyesatkan pembaca karena mengesankan ketelitian yang tidak ada. Jumlah angka yang sah ditentukan oleh batas galat, bukan oleh banyaknya angka yang tercetak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas galat, cari angka pertama yang tidak dijamin, lalu bulatkan hasil pada angka sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 0,7468554 dengan batas 0,00004 disajikan sebagai 0,74686. Latihan: sajikan 1,41421356 dengan batas 10⁻³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan resmi; posisi angka terhadap batas yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab E Bab 1 dan menjadi kesalahan penyajian utama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 peringatan penyajian hasil hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh angka keluaran kalkulator tanpa memeriksa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Memakai jumlah subselang ganjil pada aturan Simpson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki pemakaian aturan Simpson dengan jumlah subselang ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat genap</li>
    <li>Akibat ganjil</li>
    <li>Perbaikan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Simpson memerlukan jumlah subselang genap karena setiap pasangan memakai tiga titik. Bila n ganjil, satu subselang tidak mendapat pasangan dan bobotnya menjadi keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas n, bila ganjil tambahkan satu, lalu hitung ulang dengan bobot yang benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpson dengan n = 5 memakai bobot yang tidak berselang-seling dengan benar dan hasilnya menyimpang. Latihan: perbaiki dengan n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan Simpson untuk n ganjil yang dimodifikasi; syarat genap dianggap mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aturan Simpson Bab 7 dan menjadi kekeliruan penerapan. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, peringatan penggunaan n ganjil pada Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n ke bawah agar genap sehingga ketelitian yang diminta tidak tercapai.</p>

  </details>

  <details>
  <summary><h3>C. Menganggap pengecilan langkah selalu memperbaiki hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengecilan langkah tanpa batas justru merugikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pemotongan</li>
    <li>Galat pembulatan</li>
    <li>Titik berhenti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengecilan langkah hanya memperbaiki galat pemotongan, sedangkan galat pembulatan bertambah. Setelah titik tertentu, hasil justru memburuk sehingga pengecilan langkah perlu dihentikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil pada beberapa langkah, amati titik tempat hasil berhenti membaik, lalu hentikan di sekitar titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selisih terhingga, h = 10⁻⁸ memberi galat lebih besar daripada h = 10⁻⁵. Latihan: jelaskan gejalanya dengan banyaknya angka yang dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aritmetika mesin; gejala praktis yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 8 dan Bab 10 serta menjadi kekeliruan berpikir. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 kesalahan lazim pada integrasi numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap h terkecil selalu memberi hasil terbaik tanpa menguji.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan pemeriksaan tanda dan kestabilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemeriksaan tanda dan kestabilan sebelum menerima hasil iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda</li>
    <li>Pemeriksaan kestabilan</li>
    <li>Penolakan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil iterasi yang tandanya tidak wajar atau yang berubah drastis ketika langkah diubah patut ditolak. Pemeriksaan ini murah dan mencegah kesalahan yang menyebar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan iterasi dengan dua langkah berbeda, periksa tanda dan besarnya hasil, lalu tolak hasil yang tidak wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 5,0625 pada solusi y' = −y menandakan langkah terlalu besar. Latihan: susun pemeriksaan untuk satu persamaan pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendali otomatis; pemeriksaan manual dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kestabilan Bab 13 dan menjadi kebiasaan kerja. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, daftar kekeliruan mahasiswa pada hitungan hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil karena angkanya tampak rapi tanpa memeriksa kewajarannya.</p>

  </details>

  <details>
  <summary><h3>E. Menyamakan taksiran galat dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan taksiran galat dari batas galat yang dijamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran galat</li>
    <li>Batas yang dijamin</li>
    <li>Pemakaian yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran galat berasal dari selisih dua perhitungan dan bersifat perkiraan, sedangkan batas galat berasal dari rumus yang menjamin. Keduanya tidak boleh dipertukarkan dalam penyajian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sumber angkanya, sebut sebagai taksiran atau batas, lalu pakai istilah yang tepat pada penyajian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih trapesium n = 4 dan n = 8 memberi taksiran galat, sedangkan rumus turunan kedua memberi batas. Latihan: tentukan istilah yang tepat untuk satu hasil pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat yang lebih halus; dua jenis itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 sampai Bab 8 dan menjadi kekeliruan istilah. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, peringatan penggunaan n ganjil pada Simpson.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut taksiran galat sebagai batas galat yang pasti.</p>

  </details>

  <details>
  <summary><h3>F. Memakai rumus yang tidak sesuai dengan datanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus yang sesuai dengan bentuk data yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data berjarak sama</li>
    <li>Data berjarak tidak sama</li>
    <li>Ketersediaan titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus trapesium dan Simpson yang dibahas menuntut jarak seragam, sedangkan selisih tengah menuntut titik di kedua sisi. Memakai rumus di luar syaratnya menghasilkan angka yang tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jarak data dan ketersediaan titik, pilih rumus yang syaratnya terpenuhi, lalu hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data berjarak tidak sama tidak boleh dimasukkan ke rumus trapesium berjarak seragam. Latihan: pilih rumus untuk data dengan jarak 1, 2, dan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas rumus untuk jarak tidak seragam; pemilihan rumus yang sesuai yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke peta metode Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 peringatan penyajian hasil hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus pada data karena rumusnya lebih dikenal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Metode dan Galat dalam Satu Peta</h2></summary>

<p><strong>Batas bab:</strong> Peta bersifat ringkasan dan tidak menggantikan pembahasan tiap metode. Rincian rumus tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh metode pada Buku 33 dalam satu peta: masalah apa yang ditangani, data apa yang diperlukan, dan galat apa yang melekat.</p>

  <details>
  <summary><h3>A. Peta masalah dan metode yang sesuai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis masalah ke metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar persamaan</li>
    <li>Integral tentu</li>
    <li>Turunan di satu titik</li>
    <li>Solusi PDB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat jenis masalah pada buku ini memiliki metode khasnya: akar memakai bagi dua, sekan, atau Newton; integral memakai trapesium atau Simpson; turunan memakai selisih terhingga; dan PDB memakai langkah Euler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis masalah, pilih metode yang sesuai, lalu catat data yang diperlukan metode itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah akar x = cos x diselesaikan Newton dengan tebakan 0 dan hasil 0,739085. Latihan: petakan empat soal pilihan ke metodenya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah metode baru; peta hanya merangkum yang sudah dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 sampai Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, peta hubungan metode akar, integral, dan turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode integral untuk masalah akar karena keduanya melibatkan partisi.</p>

  </details>

  <details>
  <summary><h3>B. Peta kebutuhan data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan data yang wajib tersedia bagi setiap metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fungsi atau tabel</li>
    <li>Turunan fungsi</li>
    <li>Nilai awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Newton menuntut turunan, sekan dan bagi dua hanya menuntut nilai fungsi, interpolasi menuntut tabel, dan langkah Euler menuntut nilai awal. Peta ini mencegah pemilihan metode yang datanya tidak tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa data yang tersedia, cocokkan dengan kebutuhan metode, lalu pilih metode yang datanya terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa turunan, Newton tidak dapat dipakai sehingga sekan atau bagi dua yang dipilih. Latihan: petakan kebutuhan data untuk interpolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penaksiran turunan dari data sebagai pengganti; hal itu sudah dibahas Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pemeriksaan kelayakan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan §4.8, §7.7, dan §9.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Newton pada data tabel yang tidak memiliki turunan.</p>

  </details>

  <details>
  <summary><h3>C. Peta galat dan orde penyusutannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan orde galat berbagai metode dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu</li>
    <li>Orde dua</li>
    <li>Orde empat</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagi dua menyusutkan galat secara linear, selisih terhingga orde satu juga linear, selisih tengah dan trapesium berorde dua, sedangkan Simpson berorde empat. Orde menentukan seberapa cepat hasil membaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel metode beserta ordonya, lalu pakai tabel itu untuk menaksir usaha yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada galat 10⁻², Simpson n = 4 memberi 0,0000312 sedangkan trapesium n = 4 memberi 0,00384. Latihan: susun tabel orde untuk metode lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan orde secara formal; orde diambil dari hasil pembahasan tiap bab.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 8 dan Bab 10 serta menjadi ringkasan galat. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §3.6 dan §4.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orde lebih tinggi selalu berarti hasil lebih baik tanpa memeriksa kemulusan fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Peta pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemeriksaan yang sesuai untuk setiap metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua langkah</li>
    <li>Perbandingan dengan acuan</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap metode memiliki pemeriksaan yang murah: perbandingan dua langkah untuk integrasi dan PDB, perbandingan dengan acuan sederhana untuk akar dan turunan, serta pemeriksaan tanda untuk hasil yang mencurigakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pemeriksaan yang sesuai, jalankan sebelum menyajikan hasil, lalu catat batas galat yang diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil trapesium n = 8 diperiksa dengan n = 4 dan selisihnya dipakai menaksir galat. Latihan: susun pemeriksaan untuk hasil interpolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ganda pada setiap hasil; satu pemeriksaan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi kebiasaan penutup. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, ringkasan pemakaian hampiran pada kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil tanpa pemeriksaan karena angkanya tampak masuk akal.</p>

  </details>

  <details>
  <summary><h3>E. Peta biaya hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya hitung berbagai metode secara kasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah evaluasi fungsi</li>
    <li>Kebutuhan turunan</li>
    <li>Kemudahan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya hitung diukur dari banyaknya evaluasi fungsi dan turunan. Newton menuntut dua evaluasi per langkah tetapi langkahnya sedikit, sedangkan bagi dua hanya satu evaluasi tetapi langkahnya banyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah evaluasi tiap metode untuk satu soal, bandingkan dengan ketelitian yang dicapai, lalu pilih yang paling sepadan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² − 2 dengan toleransi 10⁻⁶, Newton memerlukan 4 langkah dan bagi dua 20 langkah. Latihan: hitung evaluasi untuk soal lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai satuan waktu; perbandingan bersifat jumlah evaluasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke latihan lintas topik Bab 20. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, peta hubungan metode akar, integral, dan turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan metode hanya dari jumlah langkah tanpa memperhitungkan evaluasi per langkah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Aplikasi Lintas Topik: Metode dan Langkah Numerik</h2></summary>

<p><strong>Batas bab:</strong> Soal diambil dari model sederhana satu variabel. Pemodelan lanjut dan penyelesaian bentuk tertutup PDB berada di luar cakupan buku ini.</p>

<p><strong>Catatan:</strong> Bab ini memakai metode numerik pada soal terapan: pertumbuhan, pendinginan, luas, dan laju perubahan, dengan penekanan pada pemilihan langkah dan penyajian batas galat.</p>

  <details>
  <summary><h3>A. Pertumbuhan dengan langkah Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah Euler pada model pertumbuhan sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model y' = ky</li>
    <li>Nilai awal</li>
    <li>Perbandingan dengan eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pertumbuhan menyatakan laju sebanding dengan besar populasinya. Langkah Euler menelusurinya bertahap, dan hasilnya dibandingkan dengan solusi eksak e^{kt}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan k dan nilai awal, pilih h, jalankan iterasi, lalu bandingkan dengan solusi eksaknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y dengan y(0) = 1 dan h = 0,5 memberi 5,0625 di x = 2, sedangkan solusi eksaknya 7,3891. Latihan: ulangi dengan h = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemodelan pertumbuhan bersyarat; model linear dipakai sebagai contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan langkah Euler Bab 12 pada soal terapan. Sumber: Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh terapan langkah Euler pada laju pendinginan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai h besar pada model dengan laju besar sehingga hasilnya menyimpang jauh.</p>

  </details>

  <details>
  <summary><h3>B. Pendinginan dan penaksiran waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir waktu yang diperlukan sampai suhu tertentu dengan iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model pendinginan</li>
    <li>Pencarian waktu</li>
    <li>Ketelitian taksiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pendinginan menyatakan laju penurunan suhu sebanding dengan selisih suhu terhadap lingkungan. Waktu yang diperlukan ditaksir dengan menjalankan iterasi sampai suhu yang dicari tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun model, jalankan iterasi, hentikan pada suhu sasaran, lalu taksir ketelitian waktunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu turun dari 90 ke 60 derajat dengan lingkungan 20 dan k = 0,05 memerlukan sekitar 11,2 menit menurut iterasi berlangkah 1 menit. Latihan: ulangi dengan langkah 0,5 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model pendinginan yang lebih rinci; model linear dipakai sebagai contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penerapan kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 dan §4.9 soal terapan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi pada suhu yang belum melewati sasaran sehingga waktunya ditaksir terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Luas daerah dengan batas hasil taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah yang batasnya ditentukan secara numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar sebagai batas</li>
    <li>Aturan integrasi</li>
    <li>Penyajian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas daerah sering dibatasi oleh titik potong dua kurva yang hanya dapat ditentukan secara numerik. Setelah batas itu diperoleh, luasnya dihitung dengan aturan integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik potongnya, pakai sebagai batas, hitung integralnya, lalu sajikan luas bersama ketelitiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas di bawah e^{−x} dari 0 sampai akar x² − 2 = 0 adalah 0,75688. Latihan: hitung luas untuk batas akar x³ − 2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang batasnya lebih dari dua titik potong; satu batas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan latihan terpadu Bab 16 pada soal terapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), soal terapan §4.8 dan §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas yang masih kasar sehingga luasnya menyimpang melebihi ketelitian yang diminta.</p>

  </details>

  <details>
  <summary><h3>D. Laju perubahan dari data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir laju perubahan dari data terapan dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih terhingga</li>
    <li>Satuan hasil</li>
    <li>Tafsiran fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan dari data ditaksir dengan selisih nilai dibagi jarak pengamatan. Hasilnya harus disertai satuan yang benar agar tafsirannya tidak keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel data, pilih bentuk selisih, hitung laju, lalu tuliskan satuannya dan tafsirannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu turun dari 90 ke 60 derajat dalam 11,2 menit memberi laju rata-rata 2,68 derajat per menit. Latihan: hitung laju pada selang lain dari data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemulusan data; data dianggap cukup teliti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan selisih terhingga Bab 9 pada soal terapan. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal terapan berjenjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laju tanpa satuan sehingga tafsirannya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Memilih langkah untuk ketelitian terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah hitung berdasarkan ketelitian yang dituntut soal terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian yang diminta</li>
    <li>Pengaruh langkah</li>
    <li>Kesetaraan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal terapan menetapkan ketelitian lewat keperluannya, misalnya dua angka di belakang koma untuk waktu. Langkah dipilih agar ketelitian itu tercapai tanpa usaha berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ketelitian dari keperluan, taksir pengaruh langkah, lalu pilih langkah terkecil yang memenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu 11,2 menit dengan ketelitian 0,5 menit cukup dihitung dengan langkah 0,5 menit. Latihan: tentukan langkah untuk ketelitian 0,1 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut analisis galat formal; taksiran pengaruh langkah dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menjadi patokan pilihan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), soal terapan §4.8 dan §7.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langkah sangat halus untuk ketelitian yang sebenarnya longgar.</p>

  </details>

  <details>
  <summary><h3>F. Menyajikan laporan hasil numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat berisi hasil numerik beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil utama</li>
    <li>Batas galat</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil numerik memuat hasil utama, batas galatnya, dan keterangan pemeriksaan yang dilakukan. Tanpa ketiga bagian itu, hasil sulit dipercaya pembaca lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hasil, sertakan batas galat, sebutkan pemeriksaan yang dijalankan, lalu tutup dengan tafsiran singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan luas 0,75688 dengan batas 0,00001 disertai pemeriksaan dua langkah berbeda. Latihan: susun laporan untuk satu soal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; tiga bagian itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan rangkaian penerapan buku ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 dan §4.9 soal terapan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan angka hasil tanpa menyebut cara pemeriksaan atau batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Memilih Metode dan Langkah untuk Ketepatan Tertentu</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu fungsi dan satu tuntutan ketelitian. Pola pengerjaannya dapat dipindahkan ke masalah lain, tetapi tidak dibahas sebagai algoritme umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyelesaian lengkap satu masalah: menaksir nilai integral dengan ketepatan tertentu, mulai dari pemilihan aturan sampai penyajian hasil beserta batas galatnya.</p>

  <details>
  <summary><h3>A. Merumuskan masalah dan tuntutan ketelitian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan masalah hitung beserta tuntutan ketelitian yang jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sasaran</li>
    <li>Selang integrasi</li>
    <li>Ketepatan yang diminta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumusan masalah memuat fungsi sasaran, selang integrasi, dan ketepatan dalam bentuk batas galat. Tanpa ketepatan yang jelas, pemilihan langkah tidak dapat dipertanggungjawabkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsi dan selangnya, nyatakan ketepatan sebagai batas galat, lalu periksa apakah antiturunannya tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah ∫ dari 0 sampai 1 e^{−x²} dx dengan batas galat 10⁻⁵. Latihan: rumuskan satu masalah serupa dengan batas 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan selang; selang sudah ditetapkan pada soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan latihan aplikasi Bab 20 dan membuka studi kasus. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh pemilihan langkah dari ketelitian yang diminta.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut ketepatan sebagai banyak angka tanpa menyatakan batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa ketersediaan antiturunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan perlu tidaknya metode numerik setelah memeriksa antiturunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk elementer</li>
    <li>Percobaan substitusi</li>
    <li>Keputusan pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan antiturunan menentukan apakah metode numerik memang diperlukan. Bila antiturunannya tersedia dalam bentuk sederhana, hasil eksak lebih baik dipakai sebagai acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba substitusi dan pengintegralan per bagian, bila gagal putuskan memakai metode numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x²} tidak memiliki antiturunan elementer sehingga metode numerik diperlukan. Latihan: periksa ∫ x e^{−x²} dx dan putuskan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketiadaan antiturunan; pemeriksaan praktis yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pembenaran pemakaian metode. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), penerapan §7.7 pada studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketiadaan antiturunan hanya karena satu percobaan gagal.</p>

  </details>

  <details>
  <summary><h3>C. Memilih aturan dan menetapkan jumlah subselang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aturan integrasi dan menetapkan jumlah subselang dari batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan aturan</li>
    <li>Rumus batas galat</li>
    <li>Pembulatan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan dipilih dari kemulusan fungsi dan ketepatan yang diminta. Jumlah subselang ditetapkan dengan menyelesaikan pertidaksamaan batas galat, lalu dibulatkan ke atas dan disesuaikan dengan syarat genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih aturan, susun pertidaksamaan batas galat, selesaikan untuk n, bulatkan, lalu sesuaikan syarat genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^{−x²} dengan batas 10⁻⁵, aturan Simpson memerlukan n = 9 sehingga dipakai n = 10. Latihan: hitung n untuk aturan trapesium.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan aturan berorde lebih tinggi; dua aturan yang telah dibahas dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti studi kasus. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 studi kasus ketelitian integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n ke bawah sehingga batas galat yang diminta justru terlampaui.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dan memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran dan memeriksanya dengan langkah berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel nilai fungsi</li>
    <li>Penjumlahan berbobot</li>
    <li>Pemeriksaan dua langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan dilakukan dengan tabel nilai fungsi, lalu diulang dengan jumlah subselang berbeda untuk pemeriksaan. Selisih kedua hasil dipakai menaksir galat sesungguhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel, jumlahkan berbobot, ulangi dengan n berbeda, lalu bandingkan kedua hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simpson n = 8 memberi 0,7468261 dan n = 4 memberi 0,7468554, selisihnya 0,0000293. Latihan: hitung dengan n = 10 sesuai Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan acuan eksternal; perbandingan dua langkah dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pelaksanaan hitung. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh penyelesaian lengkap satu soal integrasi hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dua aturan berbeda, bukan dua langkah pada aturan yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Menyajikan hasil beserta batas galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil akhir studi kasus secara jujur dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil taksiran</li>
    <li>Batas galat</li>
    <li>Angka yang dijamin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir disajikan bersama batas galat dan angka yang dijamin. Penyajian itu memungkinkan pembaca menilai apakah ketepatan yang diminta sudah terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas galat, tentukan angka terakhir yang dijamin, bulatkan, lalu sajikan hasil bersama keterangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 0,74682417 dengan batas 10⁻⁵ disajikan sebagai 0,74682. Latihan: sajikan hasil dengan batas 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan baku; penyertaan batas yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menutup studi kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), penerapan §7.7 pada studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil dengan delapan angka padahal batas galatnya hanya menjamin lima.</p>

  </details>

  <details>
  <summary><h3>F. Memindahkan pola ke masalah lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan pola studi kasus ke masalah sejenis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan langkah</li>
    <li>Penyesuaian aturan</li>
    <li>Pemeriksaan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola studi kasus terdiri atas perumusan masalah, pemeriksaan antiturunan, pemilihan aturan, penetapan n, perhitungan, pemeriksaan, dan penyajian. Pola itu berlaku untuk masalah integral lain dengan penyesuaian pada pemilihan aturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan urutan pola pada masalah baru, sesuaikan aturan bila fungsi kurang mulus, lalu pertahankan pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah ∫ dari 0 sampai 1 sin(x²) dx ditangani dengan pola yang sama dan Simpson n = 8 memberi 0,31025. Latihan: terapkan pola pada satu integral pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin pola berhasil untuk fungsi tak mulus; pola ditujukan untuk fungsi mulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan menyambung ke verifikasi hasil Bab 22. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 studi kasus ketelitian integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perhitungan tanpa menetapkan batas galat lebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Verifikasi Hasil Numerik terhadap Penyelesaian Eksak Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Verifikasi dilakukan pada fungsi uji sederhana. Pemeriksaan ini menilai kebenaran penerapan rumus, bukan menjamin ketelitian pada semua fungsi.</p>

<p><strong>Catatan:</strong> Bab ini menutup rangkaian metode numerik dengan membiasakan pemeriksaan hasil terhadap kasus yang penyelesaian eksaknya diketahui, sehingga kesalahan rumus dapat ditemukan sebelum dipakai pada masalah sulit.</p>

  <details>
  <summary><h3>A. Mengapa hasil numerik perlu diverifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat verifikasi pada kasus yang jawabannya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kesalahan rumus</li>
    <li>Deteksi kesalahan bobot</li>
    <li>Kepercayaan pada hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pada kasus sederhana memperlihatkan apakah rumus dan bobot yang dipakai benar. Kesalahan yang lolos pada kasus sederhana hampir pasti terbawa ke kasus sulit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kasus uji, hitung dengan metode, bandingkan dengan jawaban eksak, lalu periksa apakah selisihnya sesuai orde.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan trapesium pada ∫ dari 0 sampai 1 x² dx memberi 0,34375, sedangkan jawaban eksaknya 1/3. Latihan: verifikasi aturan Simpson pada fungsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi otomatis; pemeriksaan manual pada satu atau dua kasus dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh metode Buku 33 dan menjadi penutup rangkaiannya. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, pengujian program hitung pada kasus yang jawabannya diketahui.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil yang tampak wajar sudah benar tanpa membandingkannya pada kasus uji.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi uji polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai polinomial sebagai fungsi uji karena integralnya mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral eksak sederhana</li>
    <li>Uji orde ketepatan</li>
    <li>Perbandingan aturan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial dipakai sebagai fungsi uji karena integral eksaknya mudah diperoleh. Pengujian pada polinomial berderajat naik juga memperlihatkan derajat tertinggi yang masih dihitung tepat oleh suatu aturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral eksak, terapkan aturan, bandingkan, lalu naikkan derajat sampai aturan tidak lagi tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: trapesium tepat untuk derajat satu, sedangkan Simpson tepat sampai derajat tiga. Latihan: uji aturan trapesium pada x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi uji trigonometri secara khusus; polinomial dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kasus uji utama. Sumber: Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh pemeriksaan aturan pada polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mutu aturan dari satu polinomial derajat rendah saja.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi metode akar pada persamaan berakar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi metode akar pada persamaan yang akarnya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar yang diketahui</li>
    <li>Iterasi terbatas</li>
    <li>Pemeriksaan penyusutan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan seperti x² − 4 = 0 memiliki akar yang diketahui sehingga hasil iterasi dapat langsung diperiksa. Penyusutan galat juga dapat dicocokkan dengan orde metode yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih persamaan berakar sederhana, jalankan iterasi, bandingkan dengan akar yang diketahui, lalu periksa ordenya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Newton pada x² − 4 dari tebakan 1 memberi 2,5; 2,05; 2,0006 menuju akar 2. Latihan: verifikasi metode sekan pada persamaan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan dengan akar irasional sebagai kasus uji utama; akar sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 lewat pemeriksaan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 pemeriksaan hasil integrasi hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memverifikasi hanya nilai akhir tanpa memeriksa penyusutan galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi metode turunan pada fungsi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi taksiran turunan pada fungsi yang turunannya diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan eksak</li>
    <li>Tiga bentuk selisih</li>
    <li>Kesesuaian orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi eksponensial memiliki turunan yang sama dengan fungsinya sehingga mudah dipakai sebagai kasus uji. Ketiga bentuk selisih dapat diperiksa ordenya pada satu fungsi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan eksak, terapkan ketiga bentuk selisih, hitung galatnya, lalu cocokkan dengan orde masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada e^x di 0 dengan h = 0,1 selisih maju memberi galat 0,0517 dan selisih tengah 0,00167. Latihan: verifikasi selisih mundur pada fungsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan turunan tak terbatas; fungsi mulus dipakai sebagai kasus uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan selisih terhingga Bab 9 dan Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 pemeriksaan dengan integral eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai h sangat kecil sehingga galat pembulatan mengaburkan hasil verifikasi.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi langkah Euler pada persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi langkah Euler pada persamaan yang solusinya berbentuk eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksak</li>
    <li>Tabel iterasi</li>
    <li>Pemeriksaan arah galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan y' = ky memiliki solusi eksak berbentuk eksponensial sehingga hasil Euler dapat diperiksa langsung. Arah galat juga dapat dicocokkan dengan kecekungan solusinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung solusi eksak, jalankan iterasi, bandingkan di titik akhir, lalu periksa arah galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y' = y dengan h = 0,5 memberi 5,0625 di x = 2, sedangkan solusi eksaknya 7,3891 sehingga galatnya 2,3266. Latihan: verifikasi untuk h = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan tak linear; persamaan linear dipakai sebagai kasus uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan langkah Euler Bab 12 dan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, pengujian program hitung pada kasus yang jawabannya diketahui.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun daftar periksa verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa yang dipakai sebelum menerima hasil numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus uji wajib</li>
    <li>Pemeriksaan orde</li>
    <li>Pencatatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memuat kasus uji untuk setiap metode, pemeriksaan orde galat, dan pencatatan hasil verifikasi. Daftar itu menjadikan pemeriksaan kebiasaan, bukan tindakan sewaktu-waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar, jalankan pada satu kasus uji per metode, catat hasilnya, lalu simpan bersama hasil perhitungan utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daftar memuat polinomial untuk integrasi, x² − 4 untuk akar, dan e^x untuk turunan. Latihan: lengkapi daftar untuk interpolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; urutan tiga bagian dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 22 dan seluruh rangkaian Buku 33. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 pemeriksaan hasil integrasi hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun daftar tetapi tidak pernah menjalankannya pada perhitungan nyata.</p>

  </details>

</details>
