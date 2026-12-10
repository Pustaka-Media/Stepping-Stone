<h1>Pengantar Sistem Persamaan Diferensial: Formulasi dan Model Multivariabel</h1>

<p><strong>Catatan:</strong> Batas: pengantar sistem persamaan diferensial — formulasi model, titik tetap, dan analisis kualitatif sederhana; persamaan tunggal menjadi milik Buku 35–36 dan teori sistem tingkat lanjut menjadi milik cabang Persamaan Diferensial.</p>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membuka cara kerja dengan sistem persamaan diferensial. Rangkaiannya meliputi notasi dan peubah keadaan, penulisan ulang orde tinggi, formulasi model terkait, penyelesaian eksak sederhana, bidang arah dan trajektori, titik keseimbangan, kestabilan menarik dan menolak, besaran konservasi, nilai karakteristik, penyelesaian sistem linear, model predasi, model SIR, model kompetisi dan kerja sama, sistem non-homogen, kesalahan umum, latihan terpadu, jembatan ke kalkulus variasi, serta studi kasus sistem interaktif.</p>

<details>
<summary><h2>Bab 1: Pengantar Sistem Persamaan Diferensial dan Notasinya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem orde satu dengan dua peubah. Sistem berpeubah banyak dan sistem orde tinggi hanya disinggung sebagai perluasan.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem persamaan diferensial sebagai beberapa persamaan yang harus dipenuhi bersama-sama, beserta notasi vektor yang dipakai sepanjang buku.</p>

  <details>
  <summary><h3>A. Mengapa satu persamaan tidak cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan suatu persoalan menuntut sistem, bukan satu persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran yang saling memengaruhi</li>
    <li>Dua laju sekaligus</li>
    <li>Ketergantungan dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu persoalan menuntut sistem ketika dua besaran atau lebih saling memengaruhi sehingga laju masing-masing bergantung pada nilai besaran lainnya. Satu persamaan tidak dapat memuat ketergantungan dua arah semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar besaran yang berubah, periksa apakah lajunya saling bergantung, lalu tetapkan perlunya sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah pemangsa menentukan laju perubahan mangsa dan sebaliknya sehingga diperlukan dua persamaan. Latihan: tentukan apakah pendinginan dua bejana yang bersentuhan menuntut sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berpersamaan banyak; dua persamaan dipakai sebagai contoh utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan persamaan tunggal Buku 35 dan Buku 36 serta membuka cara pandang sistem. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of Differential Equations*, istilah dan bentuk sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua persamaan terpisah padahal keduanya saling bergantung sehingga penyelesaiannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Notasi vektor dan peubah keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan sistem dalam notasi vektor dan menamai peubah keadaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor keadaan</li>
    <li>Turunan vektor</li>
    <li>Penulisan ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem ditulis ringkas dengan mengumpulkan peubahnya menjadi vektor keadaan x, sehingga sistem menjadi x' = F(x, t). Penulisan itu mempermudah pembacaan bidang fase pada bab-bab berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan vektor keadaannya, tulis turunannya, susun fungsi F, lalu tuliskan sistem dalam bentuk vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x₁' = x₁ + 2x₂ dan x₂' = 3x₁ + 2x₂ ditulis sebagai satu persamaan vektor. Latihan: tulis sistem x' = −y dan y' = x dalam notasi vektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi matriks secara rinci; notasi vektor sudah cukup pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan notasi bab berikutnya. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Introduction to Systems*, peubah keadaan dan penulisan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan komponen vektor keadaan sehingga tanda pada sistemnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Sistem linear dan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem linear dari sistem tak linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat satu</li>
    <li>Tidak ada hasil kali peubah</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem disebut linear bila setiap peubah dan turunannya muncul berpangkat satu dan tidak ada hasil kali antarpeubah. Kehadiran hasil kali seperti xy membuat sistemnya tak linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pangkat tiap peubah, periksa hasil kali antarpeubah, lalu golongkan sistemnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' = x + 2y linear, sedangkan x' = x(2 − y) tak linear karena memuat hasil kali xy. Latihan: golongkan x' = xy − 1 dan y' = x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem linear berkoefisien bergantung waktu; koefisien tetap yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pembeda penting dua kelas sistem. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem terkait.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem linear karena tidak memuat pangkat, padahal memuat hasil kali peubah.</p>

  </details>

  <details>
  <summary><h3>D. Solusi sistem dan tafsirannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti solusi sistem dan menafsirkannya sebagai lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan fungsi</li>
    <li>Memenuhi kedua persamaan</li>
    <li>Lintasan pada bidang fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi sistem adalah pasangan fungsi yang memenuhi kedua persamaan sekaligus. Pasangan itu dapat dibaca sebagai lintasan pada bidang yang sumbunya adalah peubah keadaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pasangan fungsi ke kedua persamaan, periksa pemenuhannya, lalu gambar lintasannya pada bidang fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x = cos t dan y = sin t memenuhi x' = −y dan y' = x, dengan lintasan berupa lingkaran. Latihan: periksa pasangan x = e^{t} dan y = e^{t} pada sistem yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas solusi yang hanya memenuhi satu persamaan; pemenuhan bersama yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi arti penting solusi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa satu persamaan saja sehingga pasangan yang salah tampak benar.</p>

  </details>

  <details>
  <summary><h3>E. Masalah nilai awal pada sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun masalah nilai awal pada sistem dan menjelaskan peran syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat untuk tiap peubah</li>
    <li>Jumlah syarat</li>
    <li>Ketunggalan lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah nilai awal pada sistem memerlukan satu syarat untuk setiap peubah keadaan. Syarat itu menetapkan satu titik awal sehingga lintasan yang dipilih tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah peubah, tetapkan syarat untuk masing-masing, lalu tuliskan masalah nilai awalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dua peubah dengan x(0) = 1 dan y(0) = 0 menetapkan satu titik awal pada bidang fase. Latihan: susun masalah nilai awal untuk sistem tiga peubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas pada sistem; syarat awal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke penulisan ulang orde tinggi Bab 2. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Introduction to Systems*, peubah keadaan dan penulisan vektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi satu syarat untuk sistem dua peubah sehingga lintasannya tidak tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Penulisan Ulang Orde Tinggi menjadi Sistem Orde Satu</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada persamaan linear dan tak linear yang dapat ditulis eksplisit terhadap turunan tertingginya.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan prosedur baku mengubah satu persamaan orde tinggi menjadi sistem orde satu melalui peubah keadaan, beserta pemindahan syarat awalnya.</p>

  <details>
  <summary><h3>A. Prosedur peubah keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur peubah keadaan pada persamaan orde dua dan tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah berturut-turut</li>
    <li>Turunan berantai</li>
    <li>Jumlah persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur peubah keadaan menetapkan peubah pertama sebagai fungsi aslinya dan peubah berikutnya sebagai turunan berturut-turut. Persamaan orde n berubah menjadi sistem n persamaan orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan peubahnya berturut-turut, tulis turunan tiap peubah, lalu pakai persamaan aslinya untuk turunan terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' = −y menjadi x₁' = x₂ dan x₂' = −x₁. Latihan: ubah y'' + 3y' + 2y = 0 menjadi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tak eksplisit terhadap turunan tertingginya; bentuk eksplisit dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan jembatan sistem Buku 36 Bab 19 dan menjadi prosedur utama bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah keadaan berturut-turut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah kedua sebagai turunan kedua, sehingga turunan pertamanya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Memindahkan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan syarat awal persamaan asal ke peubah keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai awal tiap peubah</li>
    <li>Jumlah syarat</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal persamaan asal dipindahkan dengan mengevaluasi tiap peubah keadaan pada titik awalnya. Jumlah syaratnya sama dengan orde persamaan asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiap peubah pada titik awal, susun vektor syaratnya, lalu periksa jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y(0) = 1 dan y'(0) = 2 pada persamaan orde dua memberi x₁(0) = 1 dan x₂(0) = 2. Latihan: pindahkan syarat y(3) = 6 dan y'(3) = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas dua titik; syarat awal satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kelengkapan pengubahan. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of Differential Equations*, contoh pengubahan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan hanya syarat y tanpa syarat turunannya sehingga sistemnya kekurangan syarat.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk matriks untuk persamaan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan sistem hasil pengubahan dalam bentuk matriks bila persamaannya linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks koefisien</li>
    <li>Suku tak homogen</li>
    <li>Orde matriks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan linear, sistem hasil pengubahan dapat ditulis x' = Ax + g(t). Matriks A memuat koefisien persamaan asal dan berorde sama dengan orde persamaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun koefisiennya ke dalam matriks, taruh suku bebas sebagai g(t), lalu tuliskan bentuk matriksnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2y'' − 5y' + y = 0 menjadi matriks dengan baris pertama 0 dan 1, baris kedua −1/2 dan 5/2. Latihan: susun matriks untuk y'' + 4y = t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks berkoefisien bergantung waktu; koefisien tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan nilai karakteristik Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan bentuk sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan koefisien pada baris yang salah sehingga matriksnya bukan bentuk baku.</p>

  </details>

  <details>
  <summary><h3>D. Pengubahan persamaan tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan tak linear menjadi sistem tanpa membuatnya linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien bergantung peubah</li>
    <li>Bentuk tak linear</li>
    <li>Peringatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengubahan orde tidak mengubah sifat tak linear persamaan. Sistem yang dihasilkan tetap tak linear meskipun bentuknya ordo satu, sehingga metode linear tidak langsung berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ordenya, periksa apakah suku tak linearnya masih ada, lalu catat bahwa metode linear belum tentu berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y'' + sin y = 0 menjadi x₁' = x₂ dan x₂' = −sin x₁ yang tetap tak linear. Latihan: ubah y'' = y² menjadi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyelesaikan sistem tak linear secara rinci; pengubahan bentuk yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan penting. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan pengubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem orde satu selalu dapat diselesaikan dengan cara linear.</p>

  </details>

  <details>
  <summary><h3>E. Memilih peubah keadaan yang menguntungkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih peubah keadaan yang memudahkan pembacaan hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah bermakna</li>
    <li>Skala besaran</li>
    <li>Bacaan fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan peubah keadaan tidak selalu harus turunan berturut-turut. Pada model terapan, peubah yang bermakna seperti simpangan dan kecepatan lebih memudahkan pembacaan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan besaran yang bermakna, periksa apakah himpunannya lengkap, lalu susun sistemnya dengan peubah itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model pegas dipakai simpangan dan kecepatan sebagai peubah keadaan. Latihan: pilih peubah untuk model tangki dua bejana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan peubah secara sistematis; pemilihan yang wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke formulasi model Bab 3. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah keadaan berturut-turut.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peubah yang tidak lengkap sehingga sistemnya tidak dapat disusun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Formulasi Sistem dari Model yang Saling Terkait</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dengan dua besaran dan laju yang sebanding. Model dengan tunda waktu dan model stokastik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menerjemahkan interaksi beberapa besaran yang berubah bersama menjadi sistem persamaan, dengan langkah yang sama seperti pemodelan satu persamaan.</p>

  <details>
  <summary><h3>A. Langkah formulasi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah formulasi sistem secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Neraca laju</li>
    <li>Penulisan hubungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi sistem dimulai dengan menetapkan besaran yang berubah, dilanjutkan neraca laju masuk dan keluar untuk masing-masing, lalu ditutup dengan menuliskan hubungan antar besaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan besarannya, susun neraca lajunya, tulis hubungannya, lalu susun sistem persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tangki yang saling mengalirkan air menuntut neraca laju untuk masing-masing tangki. Latihan: susun langkahnya untuk dua bejana bersuhu berbeda yang bersentuhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan aliran berubah bentuk; laju dianggap sebanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pemodelan Buku 35 dan menjadi kerangka bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with Systems*, formulasi model interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan persamaan tanpa neraca laju sehingga tanda suku masuk dan keluar tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Sistem dua tangki yang saling terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem untuk dua tangki yang saling mengalirkan zat terlarut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi keluar</li>
    <li>Laju aliran</li>
    <li>Tanda suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua tangki terhubung, laju perubahan massa di tiap tangki bergantung pada konsentrasi di tangki asal aliran. Suku yang keluar dari satu tangki masuk ke tangki lainnya dengan laju yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan laju aliran antar tangki, hitung konsentrasi keluar, lalu susun neraca untuk kedua tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangki A berisi 100 L dengan aliran 5 L/jam ke B dan B mengalir balik 5 L/jam ke A memberi dua persamaan terkait. Latihan: susun sistem bila aliran balik hanya 3 L/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas volume tangki yang berubah; volume dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan model tangki Buku 35 dan menjadi contoh sistem pertama. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Modeling with Systems*, penyusunan sistem dari neraca besaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konsentrasi tangki tujuan untuk suku keluar sehingga arah alirannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Interaksi dua populasi secara umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem interaksi dua populasi dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interaksi</li>
    <li>Tanda menguntungkan</li>
    <li>Tanda merugikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interaksi dua populasi, suku interaksi berbentuk hasil kali kedua populasi. Tandanya positif bila interaksi menguntungkan dan negatif bila merugikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jenis interaksinya, tulis suku interaksinya, tentukan tandanya, lalu susun kedua persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interaksi pemangsa-mangsa memberi tanda negatif pada mangsa dan positif pada pemangsa. Latihan: susun sistem untuk dua spesies yang saling menguntungkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas interaksi tiga populasi; dua populasi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan model Bab 11 sampai Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh pemodelan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada kedua suku interaksi padahal interaksinya merugikan salah satu pihak.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan dimensi dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sistem hasil formulasi dari segi dimensi dan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan tiap suku</li>
    <li>Tanda wajar</li>
    <li>Kesetimbangan masuk akal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan formulasi mencakup kesesuaian satuan tiap suku, kewajaran tanda, dan kewajaran titik setimbangnya. Ketidaksesuaian satuan biasanya menandakan koefisien yang salah tempat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan tiap suku, periksa tandanya, lalu periksa apakah titik setimbangnya masuk akal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suku dengan satuan massa per waktu harus sama satuannya dengan suku lainnya. Latihan: periksa sistem dua tangki yang disusun pada Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kalibrasi parameter dari data; pemeriksaan kewajaran yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan mutu formulasi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan pemodelan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satuan karena semua angka ditulis tanpa satuan.</p>

  </details>

  <details>
  <summary><h3>E. Dari model ke pertanyaan yang dapat dijawab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan yang dapat dijawab oleh model sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan kualitatif</li>
    <li>Pertanyaan kuantitatif</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model sistem dapat menjawab pertanyaan kualitatif seperti kestabilan dan pertanyaan kuantitatif seperti nilai akhir. Pertanyaan yang dipilih harus berada dalam batas keberlakuan modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan pertanyaannya, tentukan jenisnya, periksa apakah modelnya dapat menjawab, lalu catat batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan apakah kedua populasi dapat hidup berdampingan bersifat kualitatif dan dapat dijawab lewat titik tetap. Latihan: rumuskan satu pertanyaan kuantitatif untuk model dua tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peramalan jangka panjang di luar batas model; pertanyaan dalam batas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke penyelesaian eksak Bab 4. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling with Systems*, formulasi model interaksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan pertanyaan yang menuntut ketelitian data melebihi model yang disusun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penyelesaian Eksak Sederhana: Substitusi dan Eliminasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem linear dua persamaan berkoefisien tetap dan sistem yang dapat direduksi menjadi satu persamaan orde dua.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan sistem kecil melalui penggantian dan penghapusan peubah, yaitu cara yang tidak menuntut nilai karakteristik.</p>

  <details>
  <summary><h3>A. Penyelesaian dengan substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua persamaan dengan substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan satu peubah</li>
    <li>Substitusi ke persamaan lain</li>
    <li>Selesaikan persamaan tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi dilakukan dengan menyatakan satu peubah dari satu persamaan, lalu memasukkannya ke persamaan lainnya. Hasil akhirnya berupa satu persamaan tunggal yang lebih mudah diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan satu peubah, substitusikan, selesaikan persamaan tunggalnya, lalu kembalikan ke peubah semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x' = y dan y' = −x diperoleh x'' = −x sehingga x = c₁ cos t + c₂ sin t. Latihan: selesaikan x' = 2y dan y' = 2x dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan koefisien bergantung waktu; koefisien tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi cara penyelesaian pertama. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Elimination*, penghapusan peubah pada sistem dua persamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan hasil tanpa menurunkan kembali sehingga turunan keduanya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Penyelesaian dengan eliminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua persamaan dengan eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunkan satu persamaan</li>
    <li>Hapus peubah lain</li>
    <li>Persamaan orde dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi dilakukan dengan menurunkan satu persamaan lalu memakainya untuk menghapus peubah lainnya. Hasilnya berupa satu persamaan orde dua untuk peubah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan satu persamaan, hapus peubah lainnya, selesaikan persamaan orde duanya, lalu tentukan peubah kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = x + 2y dan y' = 3x + 2y tereduksi menjadi persamaan orde dua dengan akar −1 dan 4. Latihan: kerjakan eliminasi pada sistem x' = y dan y' = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berpersamaan tiga; dua persamaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi cara penyelesaian kedua. Sumber: Paul's Online Math Notes, *Differential Equations — Solving Systems by Elimination*, penyelesaian lewat penghapusan peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus peubah tanpa menurunkan persamaannya sehingga orde persamaan tidak naik.</p>

  </details>

  <details>
  <summary><h3>C. Memulihkan peubah kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memulihkan peubah kedua setelah satu peubah diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan persamaan asal</li>
    <li>Konstanta bersama</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah satu peubah diperoleh, peubah kedua dipulihkan dari persamaan aslinya. Konstanta integrasi yang muncul di sini harus konsisten dengan konstanta yang sudah ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil persamaan asal yang paling sederhana, substitusikan peubah pertama, lalu tentukan peubah keduanya tanpa menambah konstanta baru yang berlebihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x = c₁e^{−t} + c₂e^{4t} diperoleh y yang memuat konstanta yang sama. Latihan: pulihkan y untuk sistem x' = y dan y' = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang menuntut turunan tambahan; persamaan asal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi langkah penutup. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan penyelesaian sistem sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta baru saat memulihkan peubah kedua sehingga jumlah konstanta melebihi orde sistemnya.</p>

  </details>

  <details>
  <summary><h3>D. Sistem yang mudah dipisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali sistem yang dapat diselesaikan tanpa eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terpisah</li>
    <li>Penyelesaian berurutan</li>
    <li>Substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian sistem memuat satu persamaan yang hanya bergantung pada satu peubah sehingga dapat diselesaikan lebih dahulu. Hasilnya disubstitusikan ke persamaan lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ada persamaan yang terpisah, selesaikan lebih dahulu, lalu substitusikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = −x dan y' = x − y diselesaikan dari persamaan pertama. Latihan: selesaikan x' = 0 dan y' = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang terpisah sebagian; satu persamaan terpisah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi jalan pintas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan eliminasi pada sistem yang sebenarnya sudah terpisah sehingga langkahnya berlebihan.</p>

  </details>

  <details>
  <summary><h3>E. Batas cara substitusi dan eliminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas cara substitusi dan eliminasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbatas pada dua persamaan</li>
    <li>Koefisien tetap</li>
    <li>Pilihan cara lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cara substitusi dan eliminasi mudah dipakai pada dua persamaan berkoefisien tetap, tetapi menjadi berbelit untuk tiga persamaan atau lebih. Untuk sistem semacam itu, pendekatan nilai karakteristik dipakai pada Bab 9 dan Bab 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah persamaannya, periksa koefisiennya, lalu pilih cara yang sesuai dengan batas itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem tiga persamaan lebih baik diselesaikan dengan nilai karakteristik daripada eliminasi berulang. Latihan: tentukan cara untuk sistem empat persamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengajarkan nilai karakteristik pada bab ini; hanya arah pemilihannya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke bidang fase Bab 5. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Elimination*, penghapusan peubah pada sistem dua persamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan eliminasi pada sistem besar sehingga kekeliruan aljabarnya menumpuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bidang Arah dan Trajektori Sistem Dua Peubah</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sketsa tangan dan pembacaan kualitatif. Penggambaran dengan perangkat lunak dan analisis numerik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menggambar medan arah sistem dua peubah dan membaca lintasan solusi pada bidang fase tanpa menyelesaikan persamaannya.</p>

  <details>
  <summary><h3>A. Bidang fase dan medan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti bidang fase dan medan arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu peubah keadaan</li>
    <li>Vektor laju</li>
    <li>Kemiringan lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang fase adalah bidang dengan sumbu berupa peubah keadaan. Pada setiap titik bidang itu, sistem memberi vektor laju yang menunjukkan arah gerak solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan sumbunya, hitung vektor laju di beberapa titik, lalu gambar panah-panahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = −y dan y' = x memberi vektor laju yang berputar berlawanan arah jarum jam di sekitar titik asal. Latihan: hitung vektor laju di titik (1, 0) dan (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perangkat lunak penggambar medan; sketsa tangan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan notasi vektor Bab 1 dan menjadi dasar pembacaan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Phase Portraits*, sketsa medan arah dan trajektori.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sumbu peubah sehingga arah putarannya terbalik dari seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Menggambar medan arah secara sistematis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar medan arah secara sistematis pada beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi titik</li>
    <li>Kemiringan dy/dx</li>
    <li>Arah panah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan arah digambar dengan memilih kisi titik, menghitung kemiringan lintasan di tiap titik, lalu menggambar panah sesuai kemiringan itu. Kemiringan lintasan adalah y' dibagi x'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kisi titik, hitung kemiringannya, gambar panahnya, lalu periksa kesimetriannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem x' = y dan y' = −x kemiringan di (1, 0) adalah nol karena x' = 0. Latihan: hitung kemiringan di (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kisi tak seragam; kisi seragam dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan menggambar. Sumber: Paul's Online Math Notes, *Differential Equations — Phase Plane*, bidang fase dan pembacaan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kemiringan sebagai x' dibagi y' sehingga arah panahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Trajektori dan sifatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar trajektori dan menjelaskan sifat-sifatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva solusi</li>
    <li>Tidak berpotongan</li>
    <li>Arah waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trajektori adalah kurva yang dilalui satu solusi pada bidang fase. Trajektori tidak saling berpotongan, kecuali di titik keseimbangan, dan arahnya mengikuti waktu yang makin besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari satu titik awal, ikuti arah panah medan, lalu gambar kurvanya dan tandai arah waktunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = −y dan y' = x memberi trajektori berupa lingkaran berarah berlawanan jarum jam. Latihan: gambar trajektori dari titik (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas trajektori untuk sistem tiga peubah; bidang dua peubah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti pembacaan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kualitatif sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar trajektori yang berpotongan sehingga sistemnya tampak tidak tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Membaca perilaku jangka panjang dari medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku jangka panjang dari medan arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju titik</li>
    <li>Menjauhi titik</li>
    <li>Melingkar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku jangka panjang dibaca dari arah panah: trajektori dapat menuju suatu titik, menjauhi titik, atau melingkari titik tanpa mendekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti panah dari beberapa titik awal, catat tujuannya, lalu simpulkan perilaku jangka panjangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan yang panahnya menuju titik asal menandakan kestabilan menarik. Latihan: simpulkan perilaku medan sistem x' = x dan y' = y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian kestabilan; pembacaan visual yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyiapkan klasifikasi Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan bidang fase.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan perilaku dari satu trajektori saja tanpa memeriksa beberapa titik awal.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan pembacaan visual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan keterbatasan pembacaan visual medan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketelitian sketsa</li>
    <li>Daerah yang belum digambar</li>
    <li>Perlu dukungan hitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa tangan hanya memberi gambaran kasar sehingga kesimpulan yang halus perlu didukung hitungan. Daerah yang tidak digambar juga tidak boleh disimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai daerah yang sudah digambar, catat kesimpulan kasarnya, lalu dukung dengan hitungan bila kesimpulannya halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua trajektori yang tampak berdekatan dapat berperilaku berbeda sehingga perlu hitungan tambahan. Latihan: sebutkan dua hal yang tidak dapat disimpulkan dari sketsa kasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat penggambaran secara kuantitatif; batas kualitatif ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, *Differential Equations — Phase Plane*, bidang fase dan pembacaan lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keseluruhan bidang dari sketsa di sekitar titik asal saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Titik Keseimbangan dan Klasifikasi Kualitatifnya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah dengan koefisien tetap atau tak linear sederhana. Klasifikasi penuh melalui nilai karakteristik menjadi urusan Bab 7 dan Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini mencari titik keseimbangan sistem dua peubah dan memberi nama bentuk lintasan di sekitarnya secara kualitatif.</p>

  <details>
  <summary><h3>A. Mencari titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik keseimbangan sistem dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Sistem aljabar</li>
    <li>Titik pada bidang fase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan dicari dengan menetapkan kedua turunan sama dengan nol. Hasilnya berupa sistem persamaan aljabar yang penyelesaiannya adalah titik tetap pada bidang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kedua turunan nol, selesaikan sistem aljabarnya, lalu tandai titiknya pada bidang fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = x(2 − y) dan y' = y(x − 1) memiliki titik keseimbangan (0, 0) dan (1, 2). Latihan: cari titik keseimbangan sistem x' = x − y dan y' = y − x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan yang tak terhingga banyaknya; kasus terpisah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 dan menjadi langkah pertama klasifikasi. Sumber: Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, titik keseimbangan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan peubah sama dengan nol, bukan turunannya, sehingga titik yang diperoleh bukan keseimbangan.</p>

  </details>

  <details>
  <summary><h3>B. Menggolongkan bentuk sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan bentuk lintasan di sekitar titik keseimbangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul</li>
    <li>Pusat</li>
    <li>Pelana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk lintasan di sekitar titik keseimbangan digolongkan menjadi simpul, pusat, dan pelana. Simpul memusat ke satu arah, pusat melingkar, dan pelana mendekat pada satu arah tetapi menjauh pada arah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar beberapa trajektori di sekitar titiknya, bandingkan arah masuk dan keluarnya, lalu namai bentuknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = x dan y' = −y memberi bentuk pelana karena satu arah menjauh dan lainnya mendekat. Latihan: golongkan bentuk sekitar titik asal untuk x' = −x dan y' = −y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggolongan melalui nilai karakteristik; pembacaan bentuk yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi penamaan kualitatif. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Critical Points*, pencarian dan penamaan titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut pusat untuk lintasan yang sebenarnya berbentuk spiral menuju titik.</p>

  </details>

  <details>
  <summary><h3>C. Pelinearan di sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan sistem tak linear di sekitar titik keseimbangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial</li>
    <li>Matriks Jacobi</li>
    <li>Sistem linear pendekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelinearan dilakukan dengan mengambil turunan parsial fungsi ruas kanan di titik keseimbangannya. Matriks yang diperoleh memberi sistem linear yang mendekati perilaku sistem aslinya di dekat titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan parsialnya, evaluasi di titik keseimbangan, susun matriksnya, lalu tuliskan sistem linearnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelinearan x' = x(2 − y) di sekitar (1, 2) memberi matriks dengan entri 0, 1, 2, dan 0. Latihan: linearkan di sekitar (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik yang pelinearannya gagal; titik dengan matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi turunan parsial di titik asal padahal titik keseimbangannya bukan titik asal.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan titik keseimbangan pada model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan titik keseimbangan pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan populasi</li>
    <li>Kesetimbangan konsentrasi</li>
    <li>Kesetimbangan sepele</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model terapan, titik keseimbangan menyatakan keadaan yang tidak berubah terhadap waktu. Sebagian titik itu sepele, misalnya populasi nol, sedangkan yang lain bermakna bagi modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik keseimbangannya, tandai yang sepele, lalu tafsirkan yang bermakna bagi modelnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0) pada model pemangsa-mangsa berarti kedua populasi nol, sedangkan (1, 2) berarti keduanya hidup bersama. Latihan: tafsirkan titik keseimbangan pada model dua tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan titik secara rinci; tafsirannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi tafsiran model. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik keseimbangan sepele sehingga jumlah titiknya kurang.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun gambar kualitatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gambar kualitatif lengkap untuk sistem dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ditandai</li>
    <li>Arah panah</li>
    <li>Keterangan gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar kualitatif lengkap memuat semua titik keseimbangan, beberapa trajektori dengan arah panahnya, dan keterangan singkat tentang nama bentuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik keseimbangannya, gambar trajektori di sekitarnya, beri arah panah, lalu lengkapi keterangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gambar untuk sistem dengan titik (0, 0) dan (1, 2) memuat dua titik beserta arah lintasan di sekitarnya. Latihan: susun gambar untuk sistem x' = y dan y' = −x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke kestabilan Bab 7. Sumber: Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, titik keseimbangan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar trajektori tanpa menandai arah waktunya sehingga kestabilannya tidak terbaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kestabilan Keseimbangan: Menarik, Menolak, dan Pelana</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada klasifikasi kualitatif. Perhitungan nilai karakteristik secara rinci menjadi urusan Bab 9 dan Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menilai kecenderungan solusi di sekitar titik keseimbangan dan memberi nama kestabilannya sebagai dasar membaca model.</p>

  <details>
  <summary><h3>A. Arti kestabilan pada sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti kestabilan titik keseimbangan pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan kecil</li>
    <li>Kembali atau menjauh</li>
    <li>Bukan soal besar gangguan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan disebut stabil bila solusi yang mulai dekat dengannya tetap dekat, dan stabil asimtotik bila solusi itu menuju titik tersebut. Kestabilan membahas gangguan kecil, bukan gangguan besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil titik awal dekat keseimbangan, ikuti trajektorinya, lalu bandingkan jaraknya terhadap titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = −x dan y' = −y memiliki titik asal yang stabil asimtotik karena semua lintasan menuju ke sana. Latihan: tentukan sifat titik asal untuk x' = x dan y' = y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan terhadap gangguan parameter; gangguan keadaan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan titik keseimbangan Bab 6 dan menjadi dasar istilah. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Stability of Critical Points*, istilah stabil, tak stabil, dan pelana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan dari satu lintasan yang kebetulan menuju titik.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan menarik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan menarik beserta bentuk lintasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju titik</li>
    <li>Simpul atau spiral</li>
    <li>Daerah tarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan menarik ditandai oleh lintasan di sekitarnya yang menuju titik itu, baik lurus menuju simpul maupun berputar menuju spiral. Daerah yang lintasannya menuju titik disebut daerah tarikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah lintasan di beberapa titik sekitar, tentukan bentuknya, lalu tandai daerah tarikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dengan lintasan berputar menuju titik asal memberi spiral menarik. Latihan: tentukan bentuk tarikan untuk x' = −2x dan y' = −y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas daerah tarikan secara rinci; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi golongan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, penamaan kestabilan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut keseimbangan menarik padahal lintasan di satu arah justru menjauh.</p>

  </details>

  <details>
  <summary><h3>C. Keseimbangan menolak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan menolak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjauhi titik</li>
    <li>Arah waktu</li>
    <li>Kebalikan keseimbangan menarik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan menolak ditandai oleh lintasan di sekitarnya yang menjauh bila waktu bertambah. Bila arah waktu dibalik, keseimbangan menolak berperilaku seperti keseimbangan menarik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah lintasan di sekitar titik, bandingkan dengan arah waktu, lalu simpulkan sifatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = x dan y' = y memiliki titik asal yang menolak semua lintasan. Latihan: tentukan sifat titik asal untuk x' = 2x dan y' = 3y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseimbangan yang menolak pada satu arah saja; kasus pelana dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi golongan kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan kestabilan kualitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keseimbangan menolak karena lintasan tampak menjauh pada gambar yang arah waktunya tidak ditandai.</p>

  </details>

  <details>
  <summary><h3>D. Keseimbangan pelana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseimbangan pelana dan menjelaskan perilaku campurannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu arah masuk</li>
    <li>Satu arah keluar</li>
    <li>Lintasan mendekat lalu menjauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada keseimbangan pelana, ada satu arah yang lintasannya menuju titik dan satu arah lain yang menjauh. Lintasan lain mendekat dahulu lalu berbelok menjauh sehingga titik itu tidak menarik maupun menolak secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari arah masuk dan arah keluarnya, gambar lintasan di antaranya, lalu simpulkan sifat campurannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = x dan y' = −y memberi pelana dengan arah masuk pada sumbu y dan arah keluar pada sumbu x. Latihan: tentukan arah masuk dan keluar untuk x' = 2x dan y' = −3y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelana pada sistem nonlinear yang lebih rumit; contoh linear dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi golongan ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan kestabilan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai pelana sebagai keseimbangan menolak karena sebagian lintasan menjauh.</p>

  </details>

  <details>
  <summary><h3>E. Membaca kestabilan pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kestabilan bagi keberlangsungan model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan bertahan</li>
    <li>Keseimbangan rapuh</li>
    <li>Keputusan tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan yang menarik menandakan keadaan yang bertahan terhadap gangguan kecil, sedangkan keseimbangan pelana menandakan keadaan rapuh. Tafsiran itu dipakai untuk menilai keberlangsungan model, bukan untuk meramalkan nilai persisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sifat keseimbangannya, hubungkan dengan keberlangsungan keadaan, lalu susun tafsirannya beserta batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keseimbangan hidup bersama yang menarik menandakan kedua populasi dapat bertahan. Latihan: tafsirkan keseimbangan pelana pada model dua populasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan pengelolaan; tafsiran pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke besaran konservasi Bab 8. Sumber: Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, penamaan kestabilan titik keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keadaan akan bertahan hanya karena titik keseimbangannya ada, tanpa memeriksa sifatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Konservasi Besaran dalam Bidang Fase</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah yang memiliki besaran konservasi sederhana. Sistem dengan lebih dari satu besaran konservasi tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan besaran yang tetap sepanjang trajektori sebagai alat tambahan untuk membaca bidang fase tanpa menyelesaikan sistem.</p>

  <details>
  <summary><h3>A. Gagasan besaran yang tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan besaran yang tetap sepanjang trajektori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai tetap</li>
    <li>Fungsi peubah keadaan</li>
    <li>Satu besaran per lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran konservasi adalah fungsi peubah keadaan yang nilainya tetap sepanjang satu trajektori. Nilainya berbeda antar lintasan sehingga lintasan dapat dikenali dari nilai besaran itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari fungsi yang turunannya nol sepanjang solusi, lalu periksa ketetapannya pada beberapa titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem x' = −y dan y' = x, besaran x² + y² tetap sehingga lintasannya lingkaran. Latihan: periksa ketetapan besaran itu di titik (1, 0) dan (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cara umum mencari besaran konservasi; tebakan sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 dan menjadi gagasan utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Conserved Quantities*, besaran tetap dan lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi peubah keadaan bernilai tetap, padahal hanya fungsi tertentu yang tetap.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa ketetapan dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketetapan suatu besaran melalui turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai</li>
    <li>Turunan nol</li>
    <li>Substitusi sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketetapan diperiksa dengan menurunkan fungsi itu terhadap waktu lalu mensubstitusikan sistemnya. Bila hasilnya nol, besarannya tetap sepanjang semua solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan fungsinya dengan aturan rantai, substitusikan sistemnya, sederhanakan, lalu periksa apakah hasilnya nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan x² + y² pada sistem x' = −y dan y' = x adalah 2x(−y) + 2y(x) = 0. Latihan: periksa besaran xy pada sistem x' = x dan y' = −y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan kestabilan lewat besaran konservasi; ketetapan yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi cara verifikasi. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, catatan besaran yang tetap sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan fungsi tanpa mensubstitusikan sistemnya sehingga hasilnya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Lintasan tertutup dan periodisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan besaran konservasi dengan lintasan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tertutup</li>
    <li>Solusi periodik</li>
    <li>Titik pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kurva tempat besaran konservasi bernilai tetap berupa kurva tertutup, solusinya periodik. Keadaan itu biasanya muncul di sekitar titik keseimbangan berbentuk pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kurva nilai tetapnya, periksa apakah tertutup, lalu simpulkan periodisitas solusinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai tetap x² + y² menghasilkan lingkaran sehingga solusinya periodik dengan periode 2π. Latihan: tentukan periode untuk sistem x' = −2y dan y' = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian periodisitas secara formal; pembacaan kurva dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan lintasan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan periodisitas dari lintasan yang hanya tampak melingkar pada sketsa kasar.</p>

  </details>

  <details>
  <summary><h3>D. Besaran konservasi pada model terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca besaran konservasi pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi mekanis</li>
    <li>Jumlah populasi</li>
    <li>Batas lintasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model mekanis, besaran konservasi lazimnya berupa energi. Pada model populasi tertentu, besaran lain dapat tetap sepanjang lintasan sehingga membatasi daerah yang dapat dicapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali modelnya, cari besarannya, lalu tafsirkan batas lintasan yang diberikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model pemangsa-mangsa klasik terdapat besaran yang tetap sehingga lintasannya tertutup di sekitar keseimbangan. Latihan: sebutkan besaran yang tetap pada model pegas tanpa redaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan besarannya secara panjang; bentuk sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menyiapkan model Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan besaran konservasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besaran konservasi berlaku juga pada model teredam.</p>

  </details>

  <details>
  <summary><h3>E. Batas alat ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penggunaan besaran konservasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak selalu ada</li>
    <li>Sulit dicari</li>
    <li>Tidak memberi laju waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran konservasi tidak selalu ada, terutama pada sistem teredam, dan tidak selalu mudah dicari. Selain itu, besaran itu tidak memberi tahu seberapa cepat lintasan ditempuh sehingga laju waktunya tetap perlu dihitung terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah besarannya ada, cari bila mungkin, lalu catat bahwa laju waktunya belum diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem teredam x' = −x − y dan y' = x − y tidak ada besaran konservasi sederhana karena lintasannya menuju titik asal. Latihan: tentukan apakah sistem dengan redaman memiliki lintasan tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori umum sistem konservatif; batas praktis yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke nilai karakteristik Bab 9. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, catatan besaran yang tetap sepanjang lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan periodisitas pada sistem teredam karena lintasannya tampak berputar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendahuluan Nilai Karakteristik untuk Sistem Linear</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap dan real. Matriks berukuran lebih besar dan matriks kompleks tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memberi algoritme kerja menghitung nilai dan vektor karakteristik matriks 2×2 sehingga sistem linear dapat diselesaikan secara sistematis.</p>

  <details>
  <summary><h3>A. Arti nilai karakteristik bagi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti nilai karakteristik bagi sistem linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tetap</li>
    <li>Faktor pengali</li>
    <li>Bentuk eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai karakteristik menyatakan faktor pengali pada arah yang tidak berubah saat matriks diterapkan, sedangkan vektor karakteristik menyatakan arah itu. Pasangan keduanya memberi solusi berbentuk eksponensial pada arah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali sistemnya sebagai x' = Ax, lalu tafsirkan nilai karakteristik sebagai laju pada arah tetapnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan nilai −1 dan 4 memiliki satu arah yang meluruh dan satu arah yang tumbuh. Latihan: tafsirkan nilai 0 pada suatu arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai karakteristik berulang yang tidak diagonalisabel; kasus berbeda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk matriks Bab 2 dan menjadi gagasan utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Eigenvalues and Eigenvectors*, algoritme lengkap untuk matriks 2×2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai karakteristik sebagai solusi, padahal ia faktor pengali pada suatu arah.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung nilai karakteristik 2×2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai karakteristik matriks 2×2 dengan persamaan karakteristiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak dan determinan</li>
    <li>Persamaan kuadrat</li>
    <li>Rumus akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai karakteristik matriks 2×2 diperoleh dari persamaan λ² − (jejak)λ + (determinan) = 0. Akar persamaan itu dapat dihitung dengan rumus kuadrat biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jejak dan determinannya, susun persamaan karakteristiknya, lalu hitung akarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan jejak 3 dan determinan −4 memberi λ² − 3λ − 4 = 0 dengan akar −1 dan 4. Latihan: hitung akar untuk matriks dengan jejak −5 dan determinan 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks berukuran lebih besar; 2×2 dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi algoritme inti. Sumber: Paul's Online Math Notes, *Differential Equations — Review: Eigenvalues and Eigenvectors*, cara menghitung nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda positif pada suku jejak sehingga akarnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Mencari vektor karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari vektor karakteristik bagi setiap nilai yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi nilai</li>
    <li>Persamaan bergantung</li>
    <li>Pilihan komponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor karakteristik dicari dengan mensubstitusikan nilai karakteristik ke dalam matriks (A − λI) lalu menyelesaikan sistem yang bergantung. Satu komponen dipilih bebas dan komponen lainnya ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilainya, tulis sistemnya, pilih satu komponen bebas, lalu tentukan komponen lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai 4 pada matriks dengan entri 1, 2, 3, 2 memberi vektor karakteristik berarah (2, 3). Latihan: cari vektor untuk nilai −1 pada matriks yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan skala vektor; vektor tak nol dipakai apa adanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pasangan yang diperlukan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan matriks sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai baris yang salah sehingga sistemnya tidak konsisten dengan nilainya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa nilai dan vektor karakteristik yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian matriks</li>
    <li>Kesebandingan</li>
    <li>Jumlah dan hasil kali akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dilakukan dengan mengalikan matriks dengan vektornya dan memastikan hasilnya sebanding dengan vektor itu. Jumlah akar harus sama dengan jejak dan hasil kalinya sama dengan determinan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan matriks dengan vektornya, periksa kesebandingannya, lalu periksa jumlah dan hasil kali akarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan akar −1 dan 4 harus berjejak 3 dan berdeterminan −4. Latihan: periksa pasangan yang diperoleh pada Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi kendali mutu. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya jumlah akar tanpa memeriksa vektornya.</p>

  </details>

  <details>
  <summary><h3>E. Tiga kemungkinan jenis akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan nilai karakteristik menjadi tiga kemungkinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Real berbeda</li>
    <li>Real berulang</li>
    <li>Kompleks konjugat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan karakteristik dapat memberi akar real berbeda, real berulang, atau kompleks konjugat. Ketiga kemungkinan itu menentukan bentuk solusi yang disusun pada Bab 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan persamaan karakteristiknya, lalu golongkan akarnya menurut tiga kemungkinan itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diskriminan positif memberi akar real berbeda, sedangkan diskriminan negatif memberi pasangan kompleks. Latihan: golongkan akar untuk matriks dengan jejak 0 dan determinan 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus diskriminan nol secara panjang; penyusunan solusinya ada di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke penyelesaian sistem linear Bab 10. Sumber: Paul's Online Math Notes, *Differential Equations — Review: Eigenvalues and Eigenvectors*, cara menghitung nilai karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap diskriminan negatif berarti tidak ada solusi real sama sekali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penyelesaian Kuantitatif Sistem Linear Homogen</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap. Sistem berukuran lebih besar dan sistem tak homogen dibahas pada Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan bentuk solusi sistem linear homogen dari pasangan nilai dan vektor karakteristiknya, untuk ketiga jenis akar.</p>

  <details>
  <summary><h3>A. Akar real berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi sistem untuk akar real berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pasangan</li>
    <li>Dua eksponensial</li>
    <li>Kombinasi linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berbeda memberi dua solusi berbentuk eksponensial pada arah vektor karakteristiknya. Solusi umumnya adalah kombinasi linear keduanya dengan dua konstanta bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akarnya, cari vektornya, susun dua solusinya, lalu kombinasikan dengan dua konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 dan 4 pada matriks dengan entri 1, 2, 3, 2 memberi solusi kombinasikan eksponensial pada arah masing-masing. Latihan: susun solusi umum untuk akar −2 dan −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan vektor berskala khusus; vektor sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan nilai karakteristik Bab 9 dan menjadi kasus pertama. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Linear Systems*, solusi untuk akar real, berulang, dan kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan vektor karakteristik dengan eksponensial yang salah nilainya.</p>

  </details>

  <details>
  <summary><h3>B. Akar kompleks konjugat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun solusi sistem untuk akar kompleks konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian real dan imajiner</li>
    <li>Kosinus dan sinus</li>
    <li>Arah berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kompleks memberi solusi yang memuat kosinus dan sinus dikalikan eksponensial bagian realnya. Arah putarannya ditentukan oleh tanda bagian imajinernya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil pasangan kompleksnya, susun bagian real dan imajinernya, lalu tulis solusinya dengan kosinus dan sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar ±i memberi solusi berputar dengan lintasan lingkaran pada bidang fase. Latihan: susun solusi untuk akar −1 ± 2i.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan bentuk kosinus-sinus secara panjang; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar kompleks Buku 36 Bab 3. Sumber: Paul's Online Math Notes, *Differential Equations — Solutions to Systems*, penyusunan solusi dari pasangan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian real akar sehingga solusinya tidak meluruh.</p>

  </details>

  <details>
  <summary><h3>C. Akar real berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani akar real berulang pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekurangan vektor</li>
    <li>Faktor t</li>
    <li>Vektor tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar real berulang dapat memberi hanya satu vektor karakteristik bebas. Dalam keadaan itu solusi kedua memuat faktor t bersama vektor tambahan yang diselesaikan dari sistem terkait.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah vektor bebasnya, bila kurang cari vektor tambahannya, lalu susun solusi dengan faktor t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan akar −1 berulang dan satu vektor bebas memerlukan solusi kedua berfaktor t. Latihan: periksa jumlah vektor bebas untuk matriks dengan akar 2 berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk kanonik Jordan secara rinci; kasus dua dimensi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akar berulang Buku 36 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan bentuk solusi sistem linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan vektor yang sama dengan faktor t tanpa mencari vektor tambahannya.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat awal pada solusi sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat</li>
    <li>Sistem linear konstanta</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal pada sistem dua peubah memberi dua persamaan linear untuk konstantanya. Penyelesaian kedua persamaan itu menentukan satu lintasan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun solusi umumnya, terapkan kedua syarat awal, selesaikan sistem linearnya, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat x(0) = 1 dan y(0) = 0 pada solusi berputar memberi satu lintasan lingkaran tertentu. Latihan: terapkan syarat x(0) = 0 dan y(0) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang saling bertentangan; syarat bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi penutup perhitungan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan solusi sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan hasil dengan bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan solusi kuantitatif dengan pembacaan bidang fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis akar dan bentuk lintasan</li>
    <li>Arah putar</li>
    <li>Pemeriksaan silang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kuantitatif harus cocok dengan pembacaan bidang fase: akar real memberi lintasan tanpa putaran, akar kompleks memberi putaran, dan tanda bagian real menentukan arah menuju atau menjauh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jenis akarnya dengan bentuk lintasan, periksa arah putarnya, lalu perbaiki bila tidak cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar −1 ± 2i harus memberi lintasan spiral menuju titik asal, bukan lingkaran. Latihan: cocokkan hasil Subbab B dengan sketsa bidang fase.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan dengan data pengamatan; pencocokan dua cara analisis yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke model predasi Bab 11. Sumber: Paul's Online Math Notes, *Differential Equations — Solutions to Systems*, penyusunan solusi dari pasangan karakteristik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang tidak cocok dengan bidang fase karena perhitungannya tampak rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model Predasi: Lotka-Volterra</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model dua spesies tanpa batas daya dukung dan tanpa pemanenan. Model dengan pemanenan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memformulasikan interaksi pemangsa-mangsa dengan suku interaksi berbentuk hasil kali, lalu membaca titik keseimbangan dan periodisitas solusinya.</p>

  <details>
  <summary><h3>A. Menyusun model Lotka-Volterra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model Lotka-Volterra dari asumsi interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan mangsa</li>
    <li>Kematian pemangsa</li>
    <li>Suku interaksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model disusun dengan asumsi mangsa tumbuh sebanding jumlahnya dan berkurang karena interaksi, sedangkan pemangsa berkurang sebanding jumlahnya dan bertambah karena interaksi. Bentuk bakunya x' = x(a − by) dan y' = y(cx − d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan laju pertumbuhan dan kematian, tulis suku interaksinya, lalu susun kedua persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki laju pertumbuhan mangsa 2 dan ambang pemangsa 1. Latihan: susun model dengan laju pertumbuhan 3 dan ambang 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas daya dukung; pertumbuhan dianggap tak terbatas tanpa pemangsa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model utama bab. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Predator-Prey*, model Lotka-Volterra dan titik keseimbangannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada suku interaksi mangsa sehingga pemangsaan justru menambah mangsa.</p>

  </details>

  <details>
  <summary><h3>B. Titik keseimbangan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan model Lotka-Volterra.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sepele</li>
    <li>Titik hidup bersama</li>
    <li>Bentuk titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model ini memiliki dua titik keseimbangan: titik sepele dengan kedua populasi nol dan titik hidup bersama dengan kedua populasi positif. Titik hidup bersama ditentukan oleh nisbah laju pada modelnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kedua turunan nol, selesaikan sistemnya, lalu tandai kedua titik keseimbangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki titik (0, 0) dan (1, 2). Latihan: cari titik keseimbangan untuk model pada Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan di luar kuadran positif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh model pemangsa-mangsa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik sepele sehingga gambarnya hanya memuat satu titik.</p>

  </details>

  <details>
  <summary><h3>C. Pelinearan di titik hidup bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melinearkan model di titik hidup bersamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Nilai karakteristik imajiner</li>
    <li>Pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelinearan di titik hidup bersama memberi matriks dengan entri yang saling meniadakan sehingga nilai karakteristiknya imajiner murni. Keadaan itu menandakan bentuk pusat pada pendekatan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks Jacobinya, evaluasi di titik hidup bersama, hitung nilainya, lalu simpulkan bentuk pendekatannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelinearan model x' = x(2 − y) dan y' = y(x − 1) di (1, 2) memberi matriks dengan nilai ±i√2. Latihan: linearkan di titik sepele.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dibaca sebagai petunjuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan pelinearan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.</p>

  </details>

  <details>
  <summary><h3>D. Periodisitas dan besaran konservasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan periodisitas solusi model Lotka-Volterra.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan tertutup</li>
    <li>Besaran tetap</li>
    <li>Amplitudo bergantung awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model Lotka-Volterra memiliki besaran yang tetap sepanjang lintasan sehingga lintasannya tertutup di sekitar titik hidup bersama. Periodenya bergantung pada titik awalnya, bukan hanya pada parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari besarannya, periksa bentuk kurvanya, lalu simpulkan periodisitas dan ketergantungannya pada titik awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelinearan di (1, 2) memberi frekuensi √2 sehingga periode pendekatannya sekitar 4,4429. Latihan: hitung periode pendekatan untuk model pada Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung periode sebenarnya secara eksak; periode pendekatan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan besaran konservasi Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh interaksi populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap periode model ini tetap untuk semua titik awal.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil bagi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil model Lotka-Volterra dan menyebut batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naik turun bergantian</li>
    <li>Batas model</li>
    <li>Data yang menuntut perluasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil model menunjukkan populasi yang naik turun bergantian: puncak pemangsa menyusul puncak mangsa. Tafsiran itu dibatasi oleh asumsi tanpa daya dukung dan tanpa pemanenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca urutan puncaknya, hubungkan dengan interaksi, lalu sebutkan asumsi yang membatasi tafsirannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak populasi mangsa mendahului puncak pemangsa pada lintasan tertutup. Latihan: sebutkan dua keadaan nyata yang tidak tercakup model ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan model dengan daya dukung; batasnya hanya ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke model penyebaran penyakit Bab 12. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh model pemangsa-mangsa.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil model untuk meramalkan jumlah populasi nyata tanpa menyebut batasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model Penyebaran Penyakit (Pendahuluan SIR)</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada model SIR tanpa kelahiran, kematian, dan vaksinasi. Model dengan struktur umur dan model stokastik tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memformulasikan tiga kelompok populasi pada model penyebaran penyakit sederhana dan membaca titik keseimbangan serta ambang penyebarannya.</p>

  <details>
  <summary><h3>A. Tiga kelompok dan aliran antar kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tiga kelompok pada model SIR beserta aliran di antaranya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentan</li>
    <li>Terinfeksi</li>
    <li>Sembuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model SIR membagi populasi menjadi kelompok rentan, terinfeksi, dan sembuh. Aliran bergerak dari rentan ke terinfeksi melalui kontak, lalu dari terinfeksi ke sembuh melalui kesembuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ketiga kelompoknya, gambarkan aliran antar kelompok, lalu tuliskan laju tiap aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelompok rentan berkurang sebanding hasil kali kelompok rentan dan terinfeksi. Latihan: gambarkan aliran untuk model dengan kelompok rentan yang bertambah karena kelahiran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelahiran dan kematian; populasi total dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi sistem Bab 3 dan menjadi kerangka model bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Epidemic Models*, model SIR dan ambang penyebaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalirkan kesembuhan kembali ke kelompok rentan sehingga penyakitnya tidak pernah hilang.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun persamaan SIR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ketiga persamaan model SIR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kontak</li>
    <li>Laju kesembuhan</li>
    <li>Jumlah populasi tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan SIR memuat laju kontak yang mengurangi kelompok rentan dan menambah kelompok terinfeksi, serta laju kesembuhan yang mengurangi kelompok terinfeksi dan menambah kelompok sembuh. Jumlah ketiga kelompok tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan laju kontaknya, tulis ketiga persamaannya, lalu periksa apakah jumlahnya tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan laju kontak 0,3 dan laju kesembuhan 0,1 diperoleh tiga persamaan yang jumlahnya tetap. Latihan: susun persamaan bila laju kontaknya 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan laju kontak secara rinci; nilainya dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti formulasi. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling*, catatan model penyebaran tiga kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda positif pada suku kontak bagi kelompok rentan sehingga jumlahnya tidak lagi tetap.</p>

  </details>

  <details>
  <summary><h3>C. Titik keseimbangan bebas penyakit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan bebas penyakit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok terinfeksi nol</li>
    <li>Kesetimbangan</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan bebas penyakit terjadi ketika kelompok terinfeksi nol dan seluruh populasi berada pada kelompok rentan atau sembuh. Pada model tanpa kelahiran, titik itu bergantung pada keadaan awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kelompok terinfeksi nol, selesaikan persamaannya, lalu tafsirkan keadaan yang diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tidak ada individu terinfeksi mula-mula, penyakitnya tidak menyebar dan kelompok rentan tetap. Latihan: tentukan titik bebas penyakit bila sebagian populasi sudah sembuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemunculan kembali penyakit dari luar; populasi dianggap tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan titik keseimbangan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model tiga kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik bebas penyakit selalu berarti seluruh populasi rentan.</p>

  </details>

  <details>
  <summary><h3>D. Ambang penyebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang penyebaran dan menafsirkan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah laju</li>
    <li>Ambang lebih dari satu</li>
    <li>Tafsiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang penyebaran dihitung sebagai nisbah laju kontak terhadap laju kesembuhan. Bila nisbah itu lebih dari satu, penyakit menyebar; bila kurang dari satu, penyakit mereda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nisbahnya, bandingkan dengan satu, lalu tafsirkan apakah penyebaran berlangsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju kontak 0,3 dan laju kesembuhan 0,1 memberi nisbah 3 sehingga penyakit menyebar. Latihan: tentukan nisbah bila laju kesembuhan dinaikkan menjadi 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan rumus ambang secara panjang; hasilnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi besaran khas model. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan model populasi terbagi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik nisbahnya sehingga kesimpulan penyebarannya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Pembacaan kualitatif dan batas model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perilaku model SIR secara kualitatif dan menyebut batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak terinfeksi</li>
    <li>Kelompok sembuh bertambah</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model SIR, kelompok terinfeksi naik sampai puncak lalu turun, sedangkan kelompok sembuh bertambah terus. Model ini mengabaikan kelahiran, kematian, vaksinasi, dan perubahan perilaku sehingga hanya memberi gambaran awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca urutan perubahan ketiga kelompok, periksa puncaknya, lalu sebutkan keadaan nyata yang tidak tercakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak kelompok terinfeksi terjadi ketika kelompok rentan turun sampai ambang tertentu. Latihan: sebutkan tiga keadaan nyata yang tidak tercakup model ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas puncak secara kuantitatif; pembacaan kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke model kompetisi Bab 13. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Epidemic Models*, model SIR dan ambang penyebaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah penderita dari model tanpa menyebut asumsi yang diabaikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model Kompetisi dan Kerja Sama Populasi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada dua spesies dengan daya dukung tetap. Model dengan lebih dari dua spesies dan model dengan penundaan waktu tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis dua spesies yang bersaing atau saling menguntungkan melalui sistem persamaannya, dengan penekanan pada tanda suku interaksi.</p>

  <details>
  <summary><h3>A. Model kompetisi dengan daya dukung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model kompetisi dua spesies dengan daya dukung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya dukung</li>
    <li>Suku interaksi negatif</li>
    <li>Bentuk persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model kompetisi, kedua populasi tumbuh sampai batas daya dukungnya dan saling mengurangi melalui suku interaksi negatif. Bentuknya menyerupai model logistik dengan tambahan suku interaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan daya dukung masing-masing, tulis suku interaksi negatifnya, lalu susun kedua persamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' = x(3 − x − 2y) dan y' = y(2 − y − x) merupakan model kompetisi dua spesies. Latihan: susun model dengan daya dukung 4 dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien kompetisi yang tidak seimbang secara panjang; contoh sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model pertama bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Population Models*, kompetisi dan kerja sama dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda positif pada suku interaksi kompetisi sehingga kedua spesies justru saling membantu.</p>

  </details>

  <details>
  <summary><h3>B. Empat titik keseimbangan kompetisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keempat titik keseimbangan model kompetisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keduanya nol</li>
    <li>Salah satu nol</li>
    <li>Keduanya positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kompetisi dua spesies umumnya memiliki empat titik keseimbangan: keduanya nol, masing-masing hidup sendiri, dan keduanya hidup bersama. Titik hidup bersama hanya bermakna bila keduanya bernilai positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kedua turunan nol, selesaikan untuk tiap kemungkinan, lalu saring titik yang bernilai positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model x' = x(3 − x − 2y) dan y' = y(2 − y − x) memiliki titik (0, 0), (3, 0), (0, 2), dan (1, 1). Latihan: cari titik untuk model pada Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan negatif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling*, catatan interaksi dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima titik keseimbangan bernilai negatif sebagai keadaan yang bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi melalui pelinearan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan keempat titik keseimbangan melalui pelinearan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Tanda nilai</li>
    <li>Pelana dan simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik keseimbangan diklasifikasikan dengan melinearkan modelnya di titik itu. Tanda nilai karakteristik matriks hasil pelinearan menentukan apakah titik itu menarik, menolak, atau pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks Jacobinya, evaluasi di tiap titik, hitung nilainya, lalu klasifikasikan tiap titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (3, 0) dan (0, 2) pada model kompetisi memberi nilai negatif sehingga keduanya menarik. Latihan: klasifikasikan titik (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelinearan yang gagal; titik dengan matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kestabilan Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan titik dari gambar saja tanpa memeriksa tanda nilainya.</p>

  </details>

  <details>
  <summary><h3>D. Model kerja sama dan akibatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model kerja sama dan menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku interaksi positif</li>
    <li>Pertumbuhan bersama</li>
    <li>Batas daya dukung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model kerja sama, suku interaksi bertanda positif pada kedua persamaan sehingga kedua populasi saling menambah. Pertumbuhan itu tetap dibatasi daya dukung sehingga tidak berlangsung tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tanda positif pada kedua suku interaksi, susun persamaannya, lalu periksa titik keseimbangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' = x(1 − x + 0,5y) dan y' = y(1 − y + 0,5x) merupakan model kerja sama. Latihan: cari titik keseimbangan positifnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja sama yang berujung pada pertumbuhan tak terbatas; daya dukung dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk interaksi kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh kompetisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan daya dukung sehingga populasi tumbuh tanpa batas.</p>

  </details>

  <details>
  <summary><h3>E. Membaca hasil kompetisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca hasil model kompetisi bagi keberlangsungan kedua spesies.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hidup bersama</li>
    <li>Salah satu kalah</li>
    <li>Ketergantungan parameter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kompetisi bergantung pada nilai parameter: kedua spesies dapat hidup bersama, atau salah satu mendesak yang lain. Titik hidup bersama yang menarik menandakan keduanya dapat bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan titik-titiknya, bandingkan daya tariknya, lalu simpulkan keadaan yang bertahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 1) pada model kompetisi bersifat pelana sehingga hidup bersama rapuh. Latihan: simpulkan hasil bila koefisien kompetisi dinaikkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peramalan jumlah populasi; kesimpulan kualitatif yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke sistem tak homogen Bab 14. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling*, catatan interaksi dua spesies.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan salah satu spesies pasti punah tanpa memeriksa nilai parameternya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sistem Non-Homogen dan Masukan Luar</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada masukan luar yang tetap atau berbentuk sederhana. Masukan berubah bentuk secara umum tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menangani sistem dengan suku bebas berupa masukan luar dan menunjukkan bagaimana keseimbangannya bergeser.</p>

  <details>
  <summary><h3>A. Bentuk sistem non-homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk sistem non-homogen dan suku bebasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku bebas g(t)</li>
    <li>Masukan luar</li>
    <li>Perbedaan dengan homogen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem non-homogen memuat suku bebas yang tidak bergantung pada peubah keadaannya, biasanya mewakili masukan luar. Sistem homogen tidak memiliki suku semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistemnya, pisahkan suku yang bergantung peubah dan yang tidak, lalu tandai suku bebasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' = −x + 1 dan y' = −2y + 4 memiliki suku bebas tetap 1 dan 4. Latihan: tandai suku bebas pada sistem x' = x + y + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku bebas yang bergantung pada peubah; bentuk bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sistem homogen Bab 10 dan membuka sistem terdorong. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Forced Systems*, tanggapan tetap dan keseimbangan bergeser.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku bebas sebagai bagian matriks sehingga sistemnya tetap dianggap homogen.</p>

  </details>

  <details>
  <summary><h3>B. Keseimbangan baru dan pergeserannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keseimbangan baru sistem non-homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Pergeseran titik</li>
    <li>Penyelesaian aljabar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem non-homogen memiliki keseimbangan baru yang diperoleh dengan menetapkan turunannya nol. Keseimbangan itu umumnya bergeser dari titik asal menuju titik yang ditentukan suku bebasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kedua turunan nol, selesaikan sistem aljabarnya, lalu bandingkan letaknya dengan titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x' = −x + 1 dan y' = −2y + 4 memiliki keseimbangan di (1, 2). Latihan: tentukan keseimbangan untuk suku bebas 2 dan 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseimbangan yang tidak tunggal; matriks tak singular dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: Paul's Online Math Notes, *Differential Equations — Nonhomogeneous Systems*, bentuk x' = Ax + g(t) dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keseimbangan tetap di titik asal meskipun ada suku bebas.</p>

  </details>

  <details>
  <summary><h3>C. Tanggapan tetap dan tanggapan sesaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tanggapan tetap dari tanggapan sesaat pada sistem non-homogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi homogen</li>
    <li>Solusi khusus</li>
    <li>Perilaku jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi sistem non-homogen terdiri atas solusi homogen yang meluruh dan solusi khusus yang tetap. Untuk waktu besar, solusi didominasi solusi khususnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan solusi homogennya, tentukan solusi khususnya, lalu periksa mana yang bertahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x' = −x + 1 dan y' = −2y + 4, solusi khususnya tetap di (1, 2) sedangkan suku homogennya meluruh. Latihan: tentukan tanggapan tetap untuk masukan tetap 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang tidak stabil; sistem stabil dipakai agar tanggapan tetapnya bermakna.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan tanggapan tetap Buku 36 Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan sistem dengan suku bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanggapan sesaat bertahan sehingga nilai akhirnya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Masukan luar yang berosilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani masukan luar berosilasi pada sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku sinus</li>
    <li>Tebakan berpasangan</li>
    <li>Resonansi sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan berosilasi menuntut tebakan berpasangan pada solusi khususnya. Bila frekuensi masukannya sama dengan frekuensi sistem, amplitudo tanggapannya membesar seperti pada resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tebakan berpasangannya, cocokkan koefisiennya, lalu periksa apakah frekuensinya berimpit dengan frekuensi sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masukan cos t pada sistem dengan frekuensi 1 menuntut tebakan berfaktor t. Latihan: tentukan tebakan untuk masukan cos 2t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masukan dengan beberapa frekuensi; satu frekuensi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan gaya trigonometri Buku 36 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan masukan luar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak satu suku sinus saja pada solusi khusus sehingga suku kosinusnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan pengaruh masukan luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pengaruh masukan luar pada model terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan bergeser</li>
    <li>Masukan tetap</li>
    <li>Batas model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model terapan, masukan luar seperti penambahan populasi atau aliran masuk menggeser keseimbangan. Besarnya pergeseran bergantung pada masukan dan koefisien sistemnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan keseimbangan barunya, bandingkan dengan keseimbangan lama, lalu tafsirkan pergeserannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran masuk tetap 1 satuan pada dua tangki menggeser keseimbangan konsentrasinya. Latihan: tafsirkan pergeseran bila aliran masuknya dua kali lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masukan yang berubah karena tanggapan sistemnya sendiri; masukan bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15. Sumber: Paul's Online Math Notes, *Differential Equations — Nonhomogeneous Systems*, bentuk x' = Ax + g(t) dan penyelesaiannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pergeseran keseimbangan tanpa menyebut besarnya masukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Formulasi Sistem PDB</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada kekeliruan formulasi dan penyelesaian. Kekeliruan aritmetika biasa tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul saat menyusun dan menyelesaikan sistem, mulai dari arah interaksi sampai kelengkapan peubah keadaan.</p>

  <details>
  <summary><h3>A. Arah interaksi yang terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghindari kekeliruan arah interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku memberi manfaat</li>
    <li>Suku merugikan</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menukar tanda suku interaksi sehingga pihak yang seharusnya dirugikan justru bertambah. Pemeriksaan tanda dilakukan dengan membaca peran tiap pihak dalam interaksinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan peran tiap pihak, tulis tanda sukunya, lalu periksa apakah tandanya sesuai peran itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model pemangsa-mangsa, suku interaksi mangsa harus negatif karena pemangsaan mengurangi mangsa. Latihan: periksa tanda pada model kerja sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah interaksi yang berubah terhadap waktu; interaksi tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi kekeliruan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, peringatan pada penulisan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tanda dari satu persamaan ke persamaan lain karena keduanya tampak serupa.</p>

  </details>

  <details>
  <summary><h3>B. Peubah keadaan yang tidak lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan peubah keadaan yang dipakai lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah peubah</li>
    <li>Jumlah syarat</li>
    <li>Kelengkapan informasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan peubah keadaan harus memuat semua informasi yang menentukan perubahan-perubahan lajunya. Bila satu besaran yang diperlukan tidak dimasukkan, sistemnya tidak dapat ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar besaran yang menentukan laju, periksa kelengkapannya, lalu lengkapi peubahnya sebelum menulis sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model pegas, hanya memakai simpangan tanpa kecepatan membuat sistemnya tidak tertutup. Latihan: periksa kelengkapan peubah pada model dua tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peubah yang berlebihan; kelengkapan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pengubahan orde Bab 2 dan menjadi kekeliruan kedua. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Common Errors with Systems*, daftar kekeliruan formulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan peubah baru tanpa persamaan tambahan sehingga sistemnya kekurangan persamaan.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan secara terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penyelesaian persamaan secara terpisah pada sistem terkait.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan terkait</li>
    <li>Penyelesaian bersama</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem terkait, menyelesaikan satu persamaan tanpa memperhatikan persamaan lainnya memberi hasil yang tidak memenuhi sistemnya. Penyelesaiannya harus dilakukan bersama atau melalui eliminasi yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keterkaitan persamaannya, selesaikan secara bersama, lalu substitusikan hasilnya ke kedua persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyelesaikan x' = x + 2y dengan mengabaikan y memberi hasil yang tidak memenuhi persamaan kedua. Latihan: periksa jawaban yang diperoleh dengan cara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang memang terpisah; sistem terkait yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian eksak Bab 4 dan menjadi kekeliruan ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 kesalahan formulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil satu persamaan sudah memenuhi kedua persamaan karena bentuknya mirip.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan pada titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan saat mencari titik keseimbangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik negatif</li>
    <li>Titik sepele</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim adalah menetapkan peubah sama dengan nol, bukan turunannya, atau menerima titik bernilai negatif sebagai keadaan yang bermakna pada model populasi. Titik sepele yang terlewat juga mengubah gambar bidang fase.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan turunannya nol, saring titik yang bermakna, lalu pastikan titik sepele ikut didaftar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model persaingan memiliki titik (0, 2) yang mudah terlewat bila hanya titik positif yang dicari. Latihan: periksa daftar titik pada model Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik keseimbangan di batas daerah; daerah positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 dan Bab 7 serta menjadi kekeliruan keempat. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 kesalahan lazim sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima titik keseimbangan bernilai negatif sebagai keadaan populasi yang wajar.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan jumlah syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah syarat awal sesuai jumlah peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu syarat per peubah</li>
    <li>Lintasan tunggal</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dengan n peubah memerlukan n syarat awal agar lintasannya tunggal. Kekurangan syarat membuat jawaban masih memuat konstanta, sedangkan kelebihan syarat membuatnya bertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah peubahnya, periksa jumlah syarat awalnya, lalu lengkapi atau kurangi sesuai kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem dua peubah dengan hanya x(0) yang diberikan masih memuat satu konstanta bebas. Latihan: periksa masalah nilai awal pada Bab 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat awal yang bergantung; syarat bebas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, peringatan pada penulisan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan syarat awal baru untuk memaksakan jawaban agar cocok dengan tebakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Formulasi dan Penyelesaian Sistem</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada sistem dua peubah yang dapat diselesaikan dengan tangan. Soal yang menuntut perangkat lunak tidak dipakai.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan penulisan, penyelesaian, dan pembacaan kualitatif sistem dalam satu rangkaian latihan yang saling memeriksa.</p>

  <details>
  <summary><h3>A. Alur kerja latihan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalani alur kerja latihan sistem secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis sistem</li>
    <li>Selesaikan</li>
    <li>Baca kualitatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja latihan dimulai dengan menulis sistem, dilanjutkan penyelesaian kuantitatif, dan ditutup pembacaan kualitatif berupa bidang fase. Ketiga tahap itu saling memeriksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistemnya, tentukan penyelesaiannya, gambar bidang fasenya, lalu periksa kesesuaian keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x' = y dan y' = −x diselesaikan menjadi solusi berputar dengan bidang fase berbentuk lingkaran. Latihan: kerjakan alur yang sama untuk x' = 2y dan y' = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem berukuran lebih besar; dua peubah dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab penyelesaian dan menjadi kerangka latihan. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan sistem dengan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pembacaan bidang fase sehingga kekeliruan tanda tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>B. Latihan akar real dan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dengan akar real beserta syarat awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar real</li>
    <li>Vektor karakteristik</li>
    <li>Dua syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan jenis ini menuntut penentuan akar real, pencarian vektor karakteristiknya, dan penerapan dua syarat awal. Hasilnya diperiksa dengan mensubstitusikannya ke kedua persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akarnya, cari vektornya, susun solusi umum, terapkan syarat awal, lalu periksa hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan entri 1, 2, 3, 2 memiliki akar −1 dan 4 sehingga solusinya memuat dua eksponensial. Latihan: terapkan x(0) = 1 dan y(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar real yang sangat berdekatan; kasus berbeda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penyelesaian Bab 10 dan Subbab A. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, latihan gabungan formulasi dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Latihan akar kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dengan akar kompleks dan menafsirkan arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai imajiner</li>
    <li>Arah putar</li>
    <li>Lintasan spiral atau lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kompleks memberi lintasan berputar; tanda bagian realnya menentukan apakah lintasan menuju, menjauh, atau melingkari titik asal. Arah putarnya ditentukan tanda bagian imajinernya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akarnya, tentukan tanda bagian real dan imajinernya, lalu susun solusi beserta arah putarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks dengan entri 0, 1, −1, 0 memiliki akar ±i sehingga lintasannya lingkaran berlawanan jarum jam. Latihan: tentukan arah putar untuk matriks dengan entri 0, −1, 1, 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah putar secara formal; pembacaan tanda dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan akar kompleks Bab 10. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 latihan sistem linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arah putar dari gambar tanpa memeriksa tanda bagian imajinernya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan formulasi dari cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem dari uraian cerita dan menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran</li>
    <li>Neraca laju</li>
    <li>Penyelesaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan formulasi menuntut penerjemahan uraian menjadi besaran dan neraca laju sebelum penyelesaian. Kekeliruan pada tahap ini tidak dapat diperbaiki oleh penyelesaian yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan besarannya, susun neraca lajunya, tulis sistemnya, lalu selesaikan dan tafsirkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uraian tentang dua tangki terhubung diterjemahkan menjadi dua persamaan terkait. Latihan: susun sistem untuk uraian dua ruang yang bertukar panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cerita yang memuat data berlebih; data yang diperlukan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 latihan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan sebelum besarannya ditetapkan sehingga sistemnya tidak sesuai cerita.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membaca bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bidang fase sistem pada latihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik keseimbangan</li>
    <li>Arah lintasan</li>
    <li>Kesimpulan kualitatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan bidang fase menuntut penandaan titik keseimbangan, arah lintasan, dan kesimpulan tentang keberlangsungan keadaan. Pembacaan itu menjadi pemeriksaan bagi hasil kuantitatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik keseimbangannya, gambar arah lintasannya, lalu simpulkan keadaan yang bertahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang fase dengan satu titik menarik dan satu pelana menandakan hanya satu keadaan yang bertahan. Latihan: baca bidang fase model kompetisi Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bidang fase Bab 5 sampai Bab 7 dan Subbab A. Sumber: MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan sistem dengan syarat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keadaan yang bertahan dari satu lintasan saja.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa jawaban latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa jawaban latihan sistem secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke kedua persamaan</li>
    <li>Pemeriksaan syarat</li>
    <li>Pemeriksaan jumlah konstanta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan sistematis mencakup substitusi ke kedua persamaan, pemenuhan syarat awal, dan jumlah konstanta yang sesuai jumlah peubah. Ketiga hal itu menangkap sebagian besar kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jawaban ke kedua persamaan, periksa syarat awalnya, hitung konstantanya, lalu telusuri bagian yang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban dengan tiga konstanta pada sistem dua peubah langsung menandakan kekeliruan. Latihan: periksa jawaban Latihan Subbab B dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke jembatan kalkulus variasi Bab 17. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, latihan gabungan formulasi dan penyelesaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu persamaan sehingga kekeliruan pada persamaan lain terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Jembatan Menuju Kalkulus Variasi dan Pemodelan Lanjutan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar kaitan antar bidang. Perhitungan variasi secara rinci tidak dilakukan pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan sistem dinamis dengan pertanyaan optimalitas yang dibahas pada Buku 38 dan pemodelan lanjutan pada Buku 40.</p>

  <details>
  <summary><h3>A. Pertanyaan dinamika dan pertanyaan optimalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pertanyaan dinamika dari pertanyaan optimalitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagaimana berubah</li>
    <li>Bagaimana sebaiknya</li>
    <li>Kaitan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan dinamika menanyakan bagaimana keadaan berubah menurut waktu, sedangkan pertanyaan optimalitas menanyakan lintasan mana yang terbaik menurut suatu ukuran. Keduanya terkait karena lintasan yang dibandingkan biasanya memenuhi aturan dinamika tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan pertanyaannya, tentukan jenisnya, lalu periksa apakah lintasan yang dibandingkan memenuhi aturan dinamika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menanyakan jumlah populasi pada waktu tertentu bersifat dinamika, sedangkan menanyakan cara pemanenan terbaik bersifat optimalitas. Latihan: golongkan pertanyaan tentang waktu tercepat menuju tujuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kendali optimal; pembedaan pertanyaan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh analisis sistem dan membuka kaitan ke Buku 38. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Dynamics and Optimization*, kaitan sistem dengan pertanyaan optimalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua pertanyaan itu sama sehingga lintasan terbaik dipilih tanpa memeriksa aturan dinamikanya.</p>

  </details>

  <details>
  <summary><h3>B. Ukuran yang hendak dioptimalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan ukuran yang hendak dioptimalkan pada suatu persoalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang lintasan</li>
    <li>Waktu tempuh</li>
    <li>Biaya atau hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran yang dioptimalkan dapat berupa panjang lintasan, waktu tempuh, atau gabungan biaya dan hasil. Perumusan ukuran itu menentukan bentuk soal variasi yang disusun pada Buku 38.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan besaran yang dinilai, tuliskan bentuk ukurannya, lalu periksa apakah satuannya masuk akal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ukuran waktu tempuh menuntut bentuk integral atas kebalikan kecepatan sepanjang lintasan. Latihan: rumuskan ukuran biaya bahan untuk lintasan yang panjangnya menjadi penentu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan persamaan Euler-Lagrange; perumusan ukuran yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan bahan Buku 38. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan soal optimasi lintasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Merumuskan ukuran dengan satuan campuran sehingga hasil optimalnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Dari sistem ke kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana sistem dinamis menjadi kendala pada soal optimalitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala dinamika</li>
    <li>Kebolehan lintasan</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dinamis membatasi lintasan yang boleh dibandingkan sehingga menjadi kendala pada soal optimalitas. Lintasan yang melanggar sistemnya tidak boleh ikut dibandingkan meskipun nilainya tampak lebih baik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sistemnya sebagai kendala, periksa kebolehan tiap lintasan, lalu bandingkan hanya lintasan yang boleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan populasi yang tidak memenuhi sistem pemangsa-mangsa tidak boleh dipilih sebagai lintasan terbaik. Latihan: periksa kebolehan satu lintasan pada model dua tangki.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat batas pada soal kendali; kendala dinamika yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi kaitan utama. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan kaitan sistem dinamis dengan optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan lintasan yang tidak memenuhi sistem sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Pemodelan lanjutan dan pilihan tingkat kerumitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat kerumitan model yang sesuai dengan pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model sederhana</li>
    <li>Model rinci</li>
    <li>Biaya analisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model yang lebih rinci dapat menjawab lebih banyak pertanyaan, tetapi menuntut lebih banyak data dan analisis. Pilihan tingkat kerumitan ditentukan oleh pertanyaan yang hendak dijawab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan pertanyaannya, bandingkan dua tingkat kerumitan, lalu pilih tingkat yang cukup untuk menjawabnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan kualitatif tentang keberlangsungan cukup dijawab model dua populasi tanpa struktur umur. Latihan: pilih tingkat kerumitan untuk pertanyaan tentang puncak penyebaran penyakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan model secara kuantitatif; pilihan wajar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menyiapkan Buku 40. Sumber: Paul's Online Math Notes, *Differential Equations — Modeling*, catatan pemodelan lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model paling rinci meskipun pertanyaannya sederhana sehingga datanya tidak tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Hal yang belum tercakup pada buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hal yang belum tercakup dan di mana dibahas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teori sistem lanjut</li>
    <li>Kalkulus variasi</li>
    <li>Pemodelan terapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini belum mencakup teori sistem tingkat lanjut, kalkulus variasi, dan pemodelan terapan yang lebih luas. Ketiganya dibahas pada cabang Persamaan Diferensial, Buku 38, dan Buku 40.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan tempat pembahasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal lintasan tercepat dibahas pada Buku 38, sedangkan kestabilan sistem nonlinear lanjut pada cabang Persamaan Diferensial. Latihan: sebutkan dua hal yang ingin dipelajari setelah buku ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak merinci isi buku lain; kaitannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke studi kasus Bab 18. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Dynamics and Optimization*, kaitan sistem dengan pertanyaan optimalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap buku ini sudah mencakup seluruh persoalan sistem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Menganalisis Sistem Model Interaktif</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu sistem dengan parameter yang diberikan. Perbandingan beberapa rancangan tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu analisis lengkap sistem interaksi dua peubah, dari formulasi sampai simpulan kualitatif beserta verifikasinya.</p>

  <details>
  <summary><h3>A. Merumuskan sistem studi kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan sistem studi kasus dari data yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data parameter</li>
    <li>Besaran yang dicari</li>
    <li>Asumsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perumusan dimulai dengan mendaftar parameter, menetapkan besaran yang dicari, dan menuliskan asumsi. Asumsi menentukan batas keberlakuan simpulan akhirnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar parameternya, tetapkan yang dicari, tulis asumsi, lalu susun sistemnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model x' = x(2 − y) dan y' = y(x − 1) dipakai untuk menanyakan keberlangsungan kedua populasi. Latihan: tetapkan besaran yang dicari bila yang diberikan adalah nilai awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian parameter; nilai tunggal dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan formulasi Bab 3 dan menjadi langkah pertama studi kasus. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh analisis sistem interaktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan simpulan tanpa menyebut asumsi sehingga batasnya kabur.</p>

  </details>

  <details>
  <summary><h3>B. Mencari titik keseimbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari semua titik keseimbangan sistem studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol</li>
    <li>Titik sepele</li>
    <li>Titik hidup bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian titik keseimbangan menuntut penetapan kedua turunan sama dengan nol, lalu penyaringan titik yang bermakna. Titik sepele dan titik hidup bersama harus sama-sama didaftar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan turunannya nol, selesaikan sistemnya, saring titiknya, lalu tandai pada bidang fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki titik (0, 0) dan (1, 2). Latihan: cari titik untuk model kompetisi Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik di luar kuadran positif; daerah populasi positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6. Sumber: MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap sistem dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan titik sepele sehingga bidang fasenya tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>C. Mengklasifikasikan tiap titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan tiap titik keseimbangan melalui pelinearan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Jacobi</li>
    <li>Nilai karakteristik</li>
    <li>Pusat dan pelana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik diklasifikasikan dengan melinearkan sistemnya di titik itu dan menghitung nilai karakteristik matriksnya. Nilai imajiner murni menandakan pusat pada pendekatan linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks Jacobinya, evaluasi di tiap titik, hitung nilainya, lalu klasifikasikan titiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelinearan di (1, 2) memberi nilai ±i√2 sehingga titik itu berbentuk pusat. Latihan: klasifikasikan titik (0, 0) pada model yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dipakai sebagai petunjuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kestabilan Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 studi kasus sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.</p>

  </details>

  <details>
  <summary><h3>D. Menggambar bidang fase</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar bidang fase sistem studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ditandai</li>
    <li>Arah lintasan</li>
    <li>Daerah tarikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar bidang fase memuat semua titik keseimbangan, beberapa lintasan dengan arah panah, dan daerah tarikan bila ada. Gambar itu dipakai untuk memeriksa hasil klasifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titiknya, gambar lintasan di sekitarnya, beri arah panah, lalu periksa kesesuaiannya dengan klasifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang fase dengan pusat di (1, 2) memuat lintasan tertutup di sekitarnya. Latihan: gambar bidang fase untuk model kompetisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan bidang fase Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh terapan lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lintasan yang berpotongan sehingga gambarnya tidak sesuai sistem.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil dan menyusun simpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil studi kasus dan menyusun simpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberlangsungan keadaan</li>
    <li>Ketergantungan awal</li>
    <li>Batas simpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan studi kasus menyebutkan keadaan yang bertahan, ketergantungannya pada keadaan awal, dan batas keberlakuannya. Pada model dengan pusat, keadaan yang bertahan bergantung pada titik awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan klasifikasi dengan keberlangsungan, sebut ketergantungan awalnya, lalu tutup dengan batas simpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model dengan pusat, kedua populasi berosilasi dengan amplitudo yang bergantung pada keadaan awal. Latihan: susun simpulan untuk model kompetisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan pengelolaan; simpulan pada batas model yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan seluruh Buku 37. Sumber: Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh analisis sistem interaktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu keadaan selalu bertahan padahal modelnya bergantung pada keadaan awal.</p>

  </details>

</details>
