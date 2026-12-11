<h1>Deret Fourier dan Aplikasi</h1>

<p><strong>Catatan:</strong> Batas: deret Fourier trigonometri beserta koefisien, ortogonalitas, periode umum, simetri ganjil dan genap, syarat kekonvergenan, perilaku di titik loncatan, ekstensi setengah periode, identitas Parseval, dan aplikasi gelombang ringkas; deret pangkat serta Taylor menjadi milik Buku 31–32, persamaan diferensial penuh menjadi milik Buku 35–37, dan statistika sinyal menjadi milik cabang Statistika.</p>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menutup rumpun barisan, deret, dan aproksimasi dengan cara pendekatan yang berbeda dari Taylor: gelombang dasar periodik. Rangkaiannya meliputi gagasan Fourier, ortogonalitas trigonometri, rumus koefisien, periode umum, fungsi ganjil dan genap, syarat Dirichlet, perilaku di titik ketidaklanjutan, ekstensi setengah periode, pergeseran sumbu, identitas Parseval, fenomena Gibbs, kesalahan umum, latihan koefisien, latihan konvergensi dan ekstensi, peta keputusan, aplikasi suara dan getaran, pembacaan spektrum, pendahuluan bentuk kompleks, tinjauan terpadu, latihan identitas, serta studi kasus analisis sinyal periodik.</p>

<details>
<summary><h2>Bab 1: Pengantar Gagasan Fourier: Mengapa Sin dan Cos?</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengantar dan belum menghitung koefisien. Rumus koefisien baru muncul pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan bahwa fungsi periodik dapat diuraikan menjadi jumlah gelombang sinus dan kosinus sederhana, serta menjelaskan mengapa kedua fungsi itu yang dipilih.</p>

  <details>
  <summary><h3>A. Fungsi periodik dan gelombang dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri fungsi periodik dan mengenali gelombang dasar penyusunnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode</li>
    <li>Amplitudo</li>
    <li>Gelombang sinus dan kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi periodik mengulang nilainya setiap satu periode. Gelombang sinus dan kosinus adalah fungsi periodik paling sederhana, dengan periode 2π untuk bentuk dasarnya, sehingga dipakai sebagai bahan penyusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan periode fungsi, periksa pengulangan nilainya, lalu bandingkan dengan gelombang dasar yang periodenya sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi bernilai 1 dan −1 berganti setiap setengah periode memiliki periode 2π. Latihan: tentukan periode gelombang gigi gergaji yang berulang setiap 4 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi periodik tak kontinu secara formal; contoh diambil dari gelombang yang mudah digambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret Taylor Buku 32 dan membuka cara pendekatan yang berbeda. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, motivasi penguraian sinyal menjadi gelombang dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua fungsi periodik harus mulus agar dapat diuraikan.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa bukan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keterbatasan polinomial untuk fungsi periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial tidak periodik</li>
    <li>Pertumbuhan di luar selang</li>
    <li>Kebutuhan pengulangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial tidak periodik kecuali polinomial konstan, sehingga tidak dapat mengikuti pengulangan fungsi periodik di seluruh sumbu. Gelombang sinus dan kosinus sudah periodik sejak awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah fungsi yang ditangani periodik, bila ya pilih bahan penyusun yang periodik pula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran Taylor untuk gelombang persegi hanya baik di dekat satu titik dan tidak mengulang di periode berikutnya. Latihan: jelaskan mengapa hal itu terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyatakan polinomial tak berguna; polinomial tetap dipakai untuk fungsi tak periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjelaskan pilihan bahan penyusun. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 catatan pendekatan fungsi dengan polinomial dan fungsi periodik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret Taylor untuk fungsi periodik lalu mengharapkan pengulangan di luar selang.</p>

  </details>

  <details>
  <summary><h3>C. Gagasan superposisi gelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana penjumlahan beberapa gelombang membentuk gelombang lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan gelombang</li>
    <li>Amplitudo tiap komponen</li>
    <li>Bentuk hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi berarti penjumlahan nilai beberapa gelombang di setiap titik; harmonik adalah gelombang yang frekuensinya kelipatan bulat frekuensi dasar; deret Fourier adalah penjumlahan seluruh harmonik berbobot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih beberapa gelombang, tentukan amplitudonya, jumlahkan nilainya di setiap titik, lalu gambar hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ditambah sepertiga sin 3x menghasilkan gelombang yang mulai menyerupai persegi. Latihan: tambahkan seperlima sin 5x dan amati perubahannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan amplitudo secara sistematis; hal itu menjadi urusan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti gagasan Fourier. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, pengantar bentuk deret Fourier trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan gelombang dengan periode berbeda tanpa menyamakan periodenya lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>D. Harmonik dan kelipatan frekuensi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali harmonik dan menjelaskan hubungannya dengan frekuensi dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dasar</li>
    <li>Harmonik kedua dan ketiga</li>
    <li>Nisbah bilangan bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik adalah gelombang yang frekuensinya kelipatan bulat frekuensi dasar. Nisbah bilangan bulat itulah yang menjamin jumlah seluruh harmonik tetap periodik dengan periode dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan frekuensi dasar, hitung kelipatan bulatnya, lalu periksa apakah jumlahnya masih periodik dengan periode dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dasar memiliki periode 2π, harmoniknya adalah sin 2x, sin 3x, dan seterusnya. Latihan: sebutkan tiga harmonik pertama untuk periode dasar π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nada musik secara rinci; tafsiran akustik muncul pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi alasan bentuk bilangan bulat pada indeks. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 gelombang sinus dan kosinus sebagai fungsi periodik dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kelipatan yang bukan bilangan bulat sehingga hasilnya tidak periodik dengan periode dasar.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk umum deret Fourier trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk umum deret Fourier trigonometri beserta arti tiap sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tetap</li>
    <li>Suku kosinus</li>
    <li>Suku sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum deret Fourier memuat satu suku tetap, deret kosinus, dan deret sinus. Suku tetap mewakili nilai rata-rata fungsi, sedangkan kedua deret lain mewakili variasi di sekitar rata-rata itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk umumnya, tandai suku tetap dan kedua deret, lalu hubungkan tiap bagian dengan sifat fungsi yang diwakilinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk fungsi yang rata-ratanya 2, suku tetapnya bernilai 2. Latihan: tulis bentuk umum untuk fungsi dengan rata-rata nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk kompleks; bentuk itu dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Subbab A sampai D dan menyambung ke bab ortogonalitas. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, pengantar bentuk deret Fourier trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar letak suku sinus dan kosinus sehingga rumus koefisien keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Ortogonalitas Trigonometri pada Satu Periode</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dilakukan pada periode 2π. Perluasan ke periode umum ditunda sampai Bab 4 agar sifat dasarnya terlihat lebih dahulu.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa hasil kali dua gelombang dasar yang berbeda terintegrasi menjadi nol pada satu periode, dan sifat itulah yang memungkinkan koefisien Fourier dihitung satu per satu.</p>

  <details>
  <summary><h3>A. Makna ortogonal pada fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti ortogonal untuk fungsi dan menghubungkannya dengan hasil kali titik pada vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali dalam fungsi</li>
    <li>Nilai nol pada satu periode</li>
    <li>Kemiripan dengan vektor tegak lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi disebut ortogonal pada suatu selang bila integral hasil kalinya nol. Gagasan ini meniru hasil kali titik dua vektor yang tegak lurus dan bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun integral hasil kali kedua fungsi, hitung pada satu periode, lalu simpulkan ortogonal atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x dan cos x saling ortogonal pada selang −π sampai π karena integral hasil kalinya nol. Latihan: periksa pasangan sin x dan sin 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai istilah ruang hasil kali dalam secara formal; gagasan kecocokan yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk umum deret Fourier Bab 1 dan menjadi dasar perhitungan koefisien. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, tabel integral ortogonalitas pada satu periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ortogonal berarti grafik kedua fungsi tidak pernah berpotongan.</p>

  </details>

  <details>
  <summary><h3>B. Integral sinus dan kosinus pada satu periode penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral sinus dan kosinus pada satu periode penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode penuh</li>
    <li>Hasil nol</li>
    <li>Kasus fungsi kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral sin nx dan cos nx pada satu periode penuh selalu nol untuk n bilangan bulat bukan nol. Sebaliknya integral kuadrat fungsi itu pada periode penuh tidak nol, melainkan setengah periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung antiturunannya, masukkan batas satu periode, lalu periksa apakah hasilnya nol atau setengah periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral cos 2x dari −π sampai π bernilai nol, sedangkan integral cos² 2x bernilai π. Latihan: hitung integral sin² 3x pada periode yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas periode selain 2π; perluasan ada pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi hasil hitung yang dipakai berulang. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 integral fungsi trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas setengah periode sehingga hasilnya tidak nol dan rumusnya menjadi keliru.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali dua kosinus berbeda frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa hasil kali cos mx dan cos nx bernilai nol pada satu periode bila m ≠ n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hasil kali ke jumlah</li>
    <li>Suku berfrekuensi beda</li>
    <li>Hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali dua kosinus dapat diubah menjadi jumlah dua kosinus berfrekuensi m + n dan m − n. Kedua suku itu berintegral nol pada satu periode penuh selama frekuensinya bukan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah hasil kali menjadi jumlah, integrasikan tiap suku, lalu simpulkan hasilnya nol untuk m ≠ n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral cos 2x cos 3x dari −π sampai π bernilai 0. Latihan: hitung integral cos x cos 4x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus hasil kali ke jumlah; rumus itu dipakai sebagai alat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pasangan ortogonal pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, perhitungan integral hasil kali sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah hasil kali menjadi jumlah dengan tanda yang salah sehingga kesimpulannya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Hasil kali sinus dan kosinus serta sinus berbeda frekuensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ortogonalitas pasangan campuran dan pasangan sinus berbeda frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganjil dikali genap</li>
    <li>Rumus hasil kali sinus</li>
    <li>Kesimpulan umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali sinus dengan kosinus selalu fungsi ganjil sehingga integralnya nol pada selang simetris. Hasil kali dua sinus berbeda frekuensi juga berintegral nol karena dapat diubah menjadi selisih dua kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas hasil kalinya atau ubah menjadi jumlah, lalu integrasikan pada satu periode penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral sin 2x cos 2x dari −π sampai π bernilai 0, dan integral sin x sin 3x juga 0. Latihan: hitung integral sin 2x sin 5x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pasangan dengan frekuensi sama; kasus itu menjadi isi Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan melengkapi pasangan ortogonal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 ortogonalitas fungsi trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil nol untuk semua pasangan tanpa memeriksa frekuensinya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus frekuensi sama dan nilai normanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral kuadrat gelombang dasar yang menjadi penyebut rumus koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat kosinus</li>
    <li>Kuadrat sinus</li>
    <li>Nilai π pada periode 2π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila frekuensinya sama, hasil kali tidak lagi berintegral nol. Integral cos² nx dan sin² nx pada satu periode penuh bernilai π, dan nilai itulah yang muncul sebagai penyebut pada rumus koefisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral kuadrat dengan rumus sudut ganda, masukkan batas satu periode, lalu catat nilai π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral cos² 3x dari −π sampai π bernilai π. Latihan: hitung integral sin² 4x dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai istilah norma fungsi; nilai integral kuadrat dipakai langsung sebagai penyebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke rumus koefisien Bab 3. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, tabel integral ortogonalitas pada satu periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral kuadrat juga nol sehingga pembagian koefisien menjadi tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>F. Ortogonalitas pada periode umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ortogonalitas gelombang dasar ketika periodenya bukan 2π.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang periode 2L</li>
    <li>Pembagi L</li>
    <li>Hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada periode 2L, gelombang dasarnya adalah cos(nπx/L) dan sin(nπx/L). Hasil kali dua gelombang berbeda frekuensi tetap berintegral nol, tetapi integral kuadrat fungsi itu bernilai L, bukan π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan L, susun integral hasil kali pada satu periode, lalu periksa hasil nol atau nilai L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada periode 4 dengan L = 2, integral cos²(πx/2) dari −2 sampai 2 bernilai 2. Latihan: periksa ortogonalitas cos(πx/2) dan cos(πx).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan ulang rumus ortogonalitas; hasilnya diperiksa lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Subbab C sampai E dan menyambung ke periode umum Bab 4. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, perhitungan integral hasil kali sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai π sebagai hasil integral kuadrat padahal periodenya bukan 2π.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rumus Koefisien Fourier dan Langkah Perhitungannya</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dibatasi pada periode 2π dan fungsi yang mudah diintegralkan bagian demi bagian. Fungsi dengan loncatan diizinkan selama integralnya berhingga.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus koefisien deret Fourier dengan memanfaatkan ortogonalitas, lalu memakainya menghitung deret beberapa gelombang sederhana.</p>

  <details>
  <summary><h3>A. Menurunkan rumus koefisien dari ortogonalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa koefisien dapat dihitung satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengintegralan seluruh deret</li>
    <li>Suku lain lenyap</li>
    <li>Penyelesaian satu koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila seluruh deret diintegralkan setelah dikalikan satu gelombang dasar, semua suku lain lenyap karena ortogonal. Yang tersisa hanya suku dengan gelombang itu, sehingga koefisiennya dapat diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan deret dengan gelombang yang dicari, integrasikan pada satu periode, pakai ortogonalitas, lalu bagi dengan nilai normanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengalikan deret dengan cos x lalu mengintegralkan menyisakan hanya suku cos x. Latihan: jelaskan langkah serupa untuk suku sin 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penukaran urutan jumlah dan integral secara formal; pertukaran itu dianggap sah untuk fungsi yang ditangani.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan ortogonalitas Bab 2 dan menjadi dasar rumus koefisien. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, penurunan koefisien lewat ortogonalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan deret tanpa mengalikannya dengan gelombang dasar sehingga semua suku lenyap.</p>

  </details>

  <details>
  <summary><h3>B. Rumus suku tetap dan rumus kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan memakai rumus suku tetap serta koefisien kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi 2π</li>
    <li>Pembagi π</li>
    <li>Faktor dua pada suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku tetap dihitung sebagai integral fungsi dibagi 2π, sedangkan koefisien kosinus dihitung sebagai integral fungsi kali cos nx dibagi π. Faktor pembagi itu berasal dari nilai norma yang dihitung pada Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan periode, hitung integral fungsi, bagi menurut rumus, lalu tulis koefisiennya berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x² pada −π sampai π, suku tetapnya 2π²/3 dan koefisien kosinus pertamanya −4. Latihan: hitung koefisien kosinus kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan bentuk suku tetap setengah atau penuh; bentuk yang dipakai dijelaskan pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus kerja bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 rumus koefisien deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi π untuk suku tetap sehingga hasilnya dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Rumus koefisien sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien sinus untuk fungsi yang tidak simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi π</li>
    <li>Fungsi ganjil</li>
    <li>Koefisien yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien sinus dihitung sebagai integral fungsi kali sin nx dibagi π. Untuk fungsi genap, seluruh koefisien sinus lenyap sehingga deretnya hanya memuat kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas fungsi, hitung integralnya, bagi dengan π, lalu tulis koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gelombang persegi, koefisien sinus bernilai 4/(nπ) untuk n ganjil dan nol untuk n genap. Latihan: hitung koefisien sinus ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak ganjil maupun genap secara terpisah; rumus umum tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan melengkapi rumus koefisien. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 bahan integral untuk koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien sinus untuk fungsi genap lalu terkejut hasilnya nol; hasil nol itu memang benar.</p>

  </details>

  <details>
  <summary><h3>D. Langkah perhitungan yang tersusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan perhitungan koefisien dengan urutan langkah yang tidak melewatkan pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Integrasi bagian demi bagian</li>
    <li>Pemeriksaan hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan yang tersusun dimulai dari pemeriksaan paritas, dilanjutkan integrasi bagian demi bagian, dan ditutup dengan pemeriksaan apakah koefisien yang nol memang seharusnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas, hitung suku tetap, hitung koefisien kosinus dan sinus, lalu periksa hasilnya dengan sifat paritas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x pada −π sampai π adalah fungsi ganjil sehingga seluruh koefisien kosinusnya nol. Latihan: tentukan koefisien mana yang nol untuk f(x) = x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penggunaan tabel integral; integrasi dikerjakan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi prosedur baku. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh perhitungan koefisien gelombang persegi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan paritas sehingga menghitung integral yang sebenarnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Contoh lengkap gelombang persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret Fourier gelombang persegi secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai 1 dan −1</li>
    <li>Koefisien ganjil</li>
    <li>Penulisan deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi bernilai 1 pada selang positif dan −1 pada selang negatif memiliki suku tetap nol dan koefisien sinus 4/(nπ) untuk n ganjil. Deretnya hanya memuat sinus berindeks ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku tetap, hitung koefisien sinus, periksa indeks genap, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deretnya adalah 4/π kali jumlah sin x + sin 3x/3 + sin 5x/5 dan seterusnya. Latihan: hitung nilai deret terpotong empat suku di x = π/2 dan bandingkan dengan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan di titik loncatan; hal itu dibahas pada Bab 6 dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B sampai D dan menjadi contoh baku. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh perhitungan koefisien gelombang persegi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan indeks genap ke dalam deret sehingga muncul suku yang seharusnya nol.</p>

  </details>

  <details>
  <summary><h3>F. Contoh fungsi kuadrat dan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret Fourier fungsi kuadrat dan memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi genap</li>
    <li>Koefisien 4(−1)ⁿ/n²</li>
    <li>Pemeriksaan di titik nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi x² pada −π sampai π adalah fungsi genap sehingga deretnya hanya memuat kosinus dengan koefisien 4(−1)ⁿ/n². Memasukkan x = 0 memberi deret bilangan yang dapat dibandingkan dengan nilai fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku tetap, hitung koefisien kosinus, tulis deretnya, lalu masukkan satu nilai x untuk pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di x = 0 deretnya memberi π²/3 − 4 + 1 − 4/9 + … yang menuju 0. Latihan: hitung deret terpotong tiga suku di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian identitas yang muncul dari pemeriksaan; hasilnya dipakai sebagai pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke periode umum Bab 4. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 rumus koefisien deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil pada titik loncatan yang nilai deretnya berbeda dari nilai fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Deret pada Interval Periode Umum dan Pemetaannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada periode simetris di sekitar nol. Selang tidak simetris ditangani dengan pergeseran yang dibahas pada Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini memperluas deret Fourier dari periode 2π ke periode 2L, baik lewat penyesuaian rumus maupun lewat pemetaan selang ke selang baku.</p>

  <details>
  <summary><h3>A. Periode 2L dan bentuk rumusnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk deret Fourier untuk periode 2L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang periode 2L</li>
    <li>Argumen nπx/L</li>
    <li>Pembagi L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk periode 2L, gelombang dasarnya adalah cos(nπx/L) dan sin(nπx/L). Argumen itu membuat satu periode penuh tercapai tepat ketika x berjalan sepanjang 2L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan L dari panjang periode, tulis argumen gelombangnya, lalu susun bentuk deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk periode 2 (L = 1), gelombang dasarnya cos πx dan sin πx. Latihan: tulis gelombang dasar untuk periode 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas periode tak berhingga; perluasan ke transformasi Fourier berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus koefisien Bab 3 dan menjadi perluasannya. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, rumus koefisien untuk periode 2L.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai argumen nx, bukan nπx/L, sehingga periodenya salah.</p>

  </details>

  <details>
  <summary><h3>B. Rumus koefisien pada periode umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien Fourier pada periode 2L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi 2L dan L</li>
    <li>Batas −L sampai L</li>
    <li>Faktor dua pada suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pada periode 2L memakai pembagi 2L untuk suku tetap dan L untuk koefisien kosinus serta sinus. Batas integralnya berjalan dari −L sampai L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan L, susun batas integral, hitung tiap koefisien menurut pembaginya, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x pada 0 sampai 2 dengan L = 1, suku tetapnya 1 dan koefisien kosinusnya nol. Latihan: hitung koefisien sinus pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik awal selang; selang simetris dipakai agar rumusnya sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus kerja periode umum. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret Fourier pada periode umum 2L.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas −π sampai π padahal periode fungsinya 2L dengan L berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan selang ke periode baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan selang umum ke selang baku agar rumus lama dapat dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi penskalaan</li>
    <li>Perubahan batas</li>
    <li>Pengembalian ke peubah asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang −L sampai L dapat dipetakan ke −π sampai π dengan substitusi t = πx/L. Setelah deret dalam t diperoleh, peubahnya dikembalikan ke x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan substitusi, ubah batasnya, hitung deret dalam peubah baru, lalu kembalikan ke peubah asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L = 2 dipakai t = πx/2 sehingga batas −2 sampai 2 menjadi −π sampai π. Latihan: petakan selang −3 sampai 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemetaan selang tak simetris; hal itu menjadi urusan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B sebagai jalan pintas perhitungan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh periode 2 dan pemetaan ke periode 2π.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan peubah sehingga deret akhirnya masih dalam t.</p>

  </details>

  <details>
  <summary><h3>D. Contoh periode 2 dan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret Fourier untuk fungsi berperiode 2 dan memeriksanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi x pada 0 sampai 2</li>
    <li>Koefisien −2/(nπ)</li>
    <li>Pemeriksaan di titik tengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi x pada selang 0 sampai 2 memiliki suku tetap 1 dan koefisien sinus −2/(nπ). Deretnya memuat suku tetap dan seluruh harmonik sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku tetap, hitung koefisien sinus, tulis deretnya, lalu masukkan satu titik untuk pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret terpotong lima suku di x = 0,5 memberi 0,4483 sedangkan nilai fungsinya 0,5. Latihan: hitung deret terpotong di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyimpangan di titik ujung selang; hal itu dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi contoh baku periode umum. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 substitusi untuk menyesuaikan periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku tetap 2, bukan 1, karena tertukar dengan rumus periode 2π.</p>

  </details>

  <details>
  <summary><h3>E. Menyesuaikan hasil ketika periode berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana perubahan periode mempengaruhi deret yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan skala sumbu</li>
    <li>Perubahan frekuensi harmonik</li>
    <li>Amplitudo yang tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperpanjang periode meregangkan sumbu sehingga harmoniknya menjadi lebih rapat. Amplitudo fungsi tidak berubah, tetapi letak harmoniknya bergeser sesuai panjang periode baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua periode untuk fungsi yang sama, catat letak harmoniknya, lalu simpulkan pergeserannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periode 2π memberi harmonik sin nx, sedangkan periode 2 memberi harmonik sin nπx. Latihan: sebutkan letak harmonik kedua untuk periode 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas spektrum secara rinci; hal itu menjadi isi Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke fungsi ganjil dan genap Bab 5. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret Fourier pada periode umum 2L.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap amplitudo harmonik tetap sama ketika periode diubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Deret Fourier Fungsi Ganjil dan Genap</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan berlaku untuk selang simetris di sekitar nol. Fungsi yang tidak memiliki simetri dibahas sebagai pembanding pada subbab terakhir.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana simetri fungsi menghapus separuh perhitungan koefisien, sehingga deretnya hanya memuat sinus atau hanya memuat kosinus.</p>

  <details>
  <summary><h3>A. Fungsi ganjil dan deret sinus saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi ganjil dan menyusun deretnya tanpa suku kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f(−x) = −f(x)</li>
    <li>Koefisien kosinus nol</li>
    <li>Suku tetap nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ganjil memenuhi f(−x) = −f(x) sehingga hasil kalinya dengan kosinus menjadi fungsi ganjil dan berintegral nol. Deretnya karena itu hanya memuat suku sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat keganjilan, simpulkan koefisien kosinus nol, lalu hitung hanya koefisien sinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x pada −π sampai π adalah fungsi ganjil sehingga deretnya hanya memuat sinus. Latihan: periksa apakah x³ juga ganjil dan hitung koefisien sinus pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi ganjil yang terdefinisi pada selang tak simetris; kesimetrian dianggap syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan periode umum Bab 4 dan menjadi penyederhanaan pertama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 simetri fungsi dan integralnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi ganjil dari grafik setengah selang saja tanpa memeriksa seluruh selang.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi genap dan deret kosinus saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi genap dan menyusun deretnya tanpa suku sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f(−x) = f(x)</li>
    <li>Koefisien sinus nol</li>
    <li>Suku tetap boleh ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi genap memenuhi f(−x) = f(x) sehingga hasil kalinya dengan sinus menjadi ganjil dan berintegral nol. Deretnya hanya memuat suku tetap dan suku kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat kegenapan, simpulkan koefisien sinus nol, lalu hitung suku tetap dan koefisien kosinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² pada −π sampai π adalah fungsi genap dengan deret kosinus saja. Latihan: hitung koefisien kosinus kedua fungsi itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi genap yang tidak kontinu; contoh diambil dari fungsi mulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pasangan penyederhanaannya. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh fungsi ganjil dan genap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi genap tidak memiliki suku tetap sehingga rata-ratanya diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung integral pada setengah selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri untuk menghitung integral pada setengah selang saja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggandaan integral</li>
    <li>Setengah selang</li>
    <li>Penghematan kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi genap, integral pada selang simetris sama dengan dua kali integral pada setengah selang. Untuk fungsi ganjil, integralnya nol sehingga perhitungan dapat dilewati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas fungsi, gandakan integral setengah selang bila genap, lalu lanjutkan perhitungan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien kosinus x² dapat dihitung sebagai dua kali integral dari 0 sampai π. Latihan: hitung koefisien sinus x³ dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang hanya genap pada sebagian selang; paritas dianggap menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi jalan pintas hitung. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, penggunaan simetri untuk mempercepat perhitungan koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan integral fungsi ganjil sehingga hasilnya menjadi dua kali nilai yang seharusnya nol.</p>

  </details>

  <details>
  <summary><h3>D. Membaca deret dari grafik fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak bentuk deret hanya dengan memeriksa grafik fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri grafik</li>
    <li>Nilai rata-rata</li>
    <li>Bentuk deret dugaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik yang simetris terhadap titik asal menandakan fungsi ganjil sehingga deretnya hanya sinus. Grafik yang simetris terhadap sumbu tegak menandakan fungsi genap sehingga deretnya hanya kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simetri grafik, tentukan nilai rata-ratanya, lalu tulis bentuk deret dugaannya sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang gigi gergaji yang simetris terhadap titik asal memiliki deret sinus saja. Latihan: tentukan bentuk deret untuk grafik yang simetris terhadap sumbu tegak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik yang setengah simetris; bentuk deretnya dianggap mengikuti simetri menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi pemeriksaan cepat. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 penyederhanaan deret untuk fungsi ganjil dan genap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simetri dari satu potong grafik tanpa memeriksa seluruh periode.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi tanpa simetri dan konsekuensinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fungsi tanpa simetri memerlukan kedua jenis suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ganjil tidak genap</li>
    <li>Kedua koefisien terpakai</li>
    <li>Beban hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tanpa simetri tidak memenuhi syarat ganjil maupun genap sehingga deretnya memuat suku tetap, kosinus, dan sinus. Beban perhitungannya karena itu paling besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua syarat simetri, bila keduanya gagal hitung seluruh koefisien, lalu periksa dengan nilai di satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai 1 pada selang 0 sampai π dan 2 pada selang −π sampai 0 tidak memiliki simetri. Latihan: tentukan koefisien mana yang perlu dihitung untuk fungsi itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penguraian fungsi tak simetris menjadi bagian ganjil dan genap; hal itu disebut sebagai kemungkinan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menyambung ke syarat kekonvergenan Bab 6. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh fungsi ganjil dan genap.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa fungsi tak simetris masuk ke deret sinus saja lalu menyimpulkan hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>F. Memakai simetri untuk memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri sebagai pemeriksaan hasil perhitungan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien yang harus nol</li>
    <li>Pemeriksaan tanda</li>
    <li>Penelusuran kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila fungsi ganjil tetapi perhitungan memberi koefisien kosinus tidak nol, ada kesalahan pada perhitungan. Pemeriksaan ini murah dan menangkap kekeliruan tanda maupun batas integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat koefisien yang seharusnya nol, bandingkan dengan hasil hitung, lalu telusuri kesalahan bila tidak sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien kosinus x yang tidak nol menandakan batas integral tertukar. Latihan: susun pemeriksaan untuk satu fungsi pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan manual dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 setelah fungsi tanpa simetri dibahas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 simetri fungsi dan integralnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien yang seharusnya nol karena dianggap pembulatan kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Syarat Dirichlet dan Kekonvergenan Deret</h2></summary>

<p><strong>Batas bab:</strong> Syarat dinyatakan tanpa pembuktian. Pembuktian kekonvergenan deret Fourier berada di luar cakupan buku ini dan diserahkan pada kajian analisis.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan syarat yang cukup agar deret Fourier konvergen, lalu menjelaskan nilai apa yang dicapai deret di titik kontinu dan di titik loncatan.</p>

  <details>
  <summary><h3>A. Syarat Dirichlet secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan syarat cukup kekonvergenan deret Fourier dan memeriksanya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi terbatas</li>
    <li>Loncatan berhingga</li>
    <li>Ekstrem berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Fourier konvergen bila fungsi terbatas, memiliki loncatan berhingga, dan jumlah ekstremnya berhingga dalam satu periode. Ketiga syarat itu dipenuhi hampir semua gelombang yang dipakai dalam penerapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga syarat pada fungsi, bila terpenuhi deretnya konvergen, lalu tentukan nilai yang dicapai di tiap titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi memiliki dua loncatan berhingga per periode sehingga memenuhi syarat Dirichlet. Latihan: periksa fungsi 1/x pada −π sampai π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat yang lebih lemah; syarat cukup sudah memadai untuk keperluan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret ganjil dan genap Bab 5 dan menjadi syarat keabsahan seluruh bab berikutnya. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, pernyataan syarat Dirichlet secara ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi dengan loncatan tidak memiliki deret Fourier.</p>

  </details>

  <details>
  <summary><h3>B. Nilai deret di titik kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan nilai deret di titik kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi</li>
    <li>Titik dalam selang</li>
    <li>Pemeriksaan contoh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik kontinu, deret Fourier konvergen menuju nilai fungsi di titik itu. Sifat ini memungkinkan deret dipakai menghitung nilai fungsi lewat penjumlahan suku-sukunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekontinuan titik, bila kontinu nilai deret sama dengan nilai fungsi, lalu bandingkan dengan deret terpotongnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = x² di x = 0, deretnya konvergen menuju 0, dan deret terpotong tiga suku memberi 0,0954. Latihan: hitung deret terpotong empat suku di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecepatan konvergensi; hanya nilainya yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi nilai deret pada titik biasa. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 syarat kekonvergenan deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai deret dari satu suku pertama sehingga hasilnya jauh menyimpang.</p>

  </details>

  <details>
  <summary><h3>C. Nilai deret di titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai deret di titik loncatan sebagai rata-rata dua nilai sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Perbedaan dengan nilai fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik loncatan, deret Fourier konvergen menuju rata-rata nilai fungsi dari kiri dan dari kanan. Bila fungsi didefinisikan lain di titik itu, nilai definisinya tidak dipakai deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit kiri dan kanan, ambil rata-ratanya, lalu bandingkan dengan nilai fungsi yang tertulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi bernilai 1 dan −1 memiliki loncatan di 0 dengan nilai deret 0. Latihan: tentukan nilai deret di titik loncatan fungsi yang bernilai 1 dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas loncatan tak berhingga; loncatan dianggap berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi nilai deret pada titik istimewa. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan konvergensi di titik kontinu dan loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fungsi di titik loncatan, padahal deretnya menuju rata-rata dua sisi.</p>

  </details>

  <details>
  <summary><h3>D. Kekonvergenan seragam pada selang tanpa loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kekonvergenan lebih baik pada selang tanpa loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tertutup tanpa loncatan</li>
    <li>Pendekatan menyeluruh</li>
    <li>Gejala dekat loncatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada selang tertutup yang tidak memuat loncatan, deret Fourier konvergen seragam sehingga deret terpotong mendekati fungsi secara menyeluruh. Di dekat loncatan, pendekatan itu tidak menyeluruh lagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih selang yang tidak memuat loncatan, bandingkan deret terpotong dengan fungsi di beberapa titik, lalu simpulkan keseragamannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gelombang persegi, selang 0,2 sampai 1,2 memberi pendekatan yang rapat di seluruh selang. Latihan: periksa selang yang mendekati titik loncatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan keseragaman; gejalanya ditunjukkan lewat perbandingan titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjelaskan mutu pendekatan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan kekonvergenan deret sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pendekatan selalu rapat di dekat loncatan seperti di tengah selang.</p>

  </details>

  <details>
  <summary><h3>E. Uji cepat sebelum memakai deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan pemakaian deret Fourier dengan uji cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat</li>
    <li>Pemeriksaan titik loncatan</li>
    <li>Pemeriksaan paritas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat terdiri atas pemeriksaan syarat Dirichlet, penandaan titik loncatan, dan pemeriksaan paritas. Ketiganya dilakukan sebelum perhitungan koefisien dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ketiga pemeriksaan, catat hasilnya, lalu mulai perhitungan dengan bentuk deret yang sudah dipastikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi lolos ketiga pemeriksaan dengan catatan dua titik loncatan per periode. Latihan: jalankan uji cepat pada satu fungsi pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan tak hingga loncatan; fungsi semacam itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke perilaku di titik loncatan Bab 7. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, pernyataan syarat Dirichlet secara ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati uji cepat lalu menemukan gejala aneh yang sebenarnya sudah diperkirakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perilaku Deret pada Titik Ketidaklanjutan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat gejala dan pengukuran. Analisis lonjakan secara analitis diserahkan pada kajian lanjut.</p>

<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada titik tempat fungsi meloncat, tempat deret terpotong memperlihatkan gejala yang tidak muncul di selang kontinu.</p>

  <details>
  <summary><h3>A. Loncatan berhingga dan nilai deretnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai deret di titik loncatan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Nilai yang berbeda dari fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada loncatan berhingga, deret menuju rata-rata limit kiri dan kanannya. Nilai itu dapat berbeda dari nilai fungsi yang didefinisikan di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua limit, ambil rata-ratanya, lalu bandingkan dengan nilai fungsi yang tertulis di titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi dengan nilai 1 dan −1 memiliki nilai deret 0 di titik loncatan. Latihan: tentukan nilai deret bila loncatannya dari 2 ke 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas loncatan tak berhingga; loncatan dianggap berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan syarat kekonvergenan Bab 6 dan menjadi dasar bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan nilai rata-rata di titik ketidaklanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret meloncat mengikuti fungsi sehingga nilainya didefinisikan sebagai nilai fungsi.</p>

  </details>

  <details>
  <summary><h3>B. Gejala lonjakan di dekat titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa deret terpotong melampaui nilai fungsi di dekat loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret terpotong</li>
    <li>Nilai maksimum berlebih</li>
    <li>Sifat yang tidak hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dekat titik loncatan, deret terpotong naik melebihi nilai fungsi sebelum berbalik. Lonjakan itu tidak hilang ketika jumlah suku ditambah, hanya menyempit ke sekitar titik loncatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deret terpotong di beberapa titik dekat loncatan, catat nilai terbesarnya, lalu bandingkan untuk jumlah suku berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi dengan 101 suku mencapai 1,1784 di dekat loncatan, sedangkan nilai fungsinya 1. Latihan: bandingkan dengan 11 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan nilai lonjakan secara analitis; nilainya diukur dari hitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi gejala khas deret Fourier. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh deret terpotong di sekitar loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lonjakan dapat dihilangkan dengan menambah suku tanpa batas.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur besar lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur besar lonjakan relatif terhadap tinggi loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai puncak</li>
    <li>Tinggi loncatan</li>
    <li>Nisbah tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan mencapai kira-kira 1,1789 kali tinggi loncatan, berapa pun jumlah suku yang dipakai. Nisbah itu tetap sehingga lonjakan tidak dapat dihilangkan dengan menambah suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur nilai puncak, bagi dengan tinggi loncatan, lalu bandingkan hasilnya untuk beberapa jumlah suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak 1,1784 pada loncatan berukuran 2 dari −1 ke 1 memberi nisbah 1,089 terhadap setengah loncatan. Latihan: hitung nisbah untuk loncatan berukuran 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai nisbah secara analitis; nisbah diukur dari hitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi ukuran kuantitatif gejala. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 perilaku deret di titik loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nisbah lonjakan bergantung pada jumlah suku sehingga hasilnya dianggap kesalahan hitung.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh jumlah suku pada penyempitan lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana lonjakan menyempit ketika jumlah suku ditambah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar lonjakan</li>
    <li>Titik yang terpengaruh</li>
    <li>Kesimpulan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambah jumlah suku tidak menghilangkan lonjakan, tetapi menyempitkan daerah yang terpengaruh. Di luar daerah sempit itu, deret terpotong mendekati fungsi dengan sangat rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deret terpotong pada beberapa jarak dari loncatan, bandingkan untuk dua jumlah suku, lalu simpulkan penyempitannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 11 suku lonjakan terasa sampai jarak sekitar 0,4 dari loncatan, sedangkan dengan 101 suku hanya sampai 0,05. Latihan: perkirakan jarak untuk 51 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju penyempitan secara formal; pengamatan jarak dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran praktis. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan sisa deret sebagai pembanding kasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan.</p>

  </details>

  <details>
  <summary><h3>E. Kapan lonjakan tidak menjadi masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah lonjakan perlu diperhatikan pada suatu pemakaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keperluan ketelitian</li>
    <li>Jarak dari loncatan</li>
    <li>Pemilihan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan tidak menjadi masalah bila pengamatan dilakukan jauh dari titik loncatan atau bila ketelitian yang diminta longgar. Lonjakan menjadi masalah bila nilai tepat di dekat loncatan harus ditaksir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jarak titik pengamatan ke loncatan, periksa ketelitian yang diminta, lalu tentukan jumlah suku yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 1,5 dengan loncatan di 0, deret 11 suku sudah rapat. Latihan: tentukan jumlah suku untuk x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peredaman lonjakan; jumlah suku dipakai sebagai satu-satunya kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke ekstensi setengah periode Bab 8. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan nilai rata-rata di titik ketidaklanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah suku sangat besar untuk mengatasi lonjakan di titik yang sebenarnya jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ekstensi Ganjil dan Genap (Deret Setengah Periode)</h2></summary>

<p><strong>Batas bab:</strong> Fungsi dianggap ditentukan pada selang 0 sampai L. Pemilihan jenis ekstensi menentukan bentuk deret, dan pilihan itu bukan hasil perhitungan melainkan keputusan pemodelan.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menguraikan fungsi yang hanya ditentukan pada setengah selang dengan memperpanjangnya secara ganjil atau genap, sehingga diperoleh deret sinus saja atau kosinus saja.</p>

  <details>
  <summary><h3>A. Mengapa ekstensi diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan ekstensi setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pada setengah selang</li>
    <li>Kebutuhan periode penuh</li>
    <li>Kebebasan memilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Fourier menuntut fungsi terdefinisi pada satu periode penuh. Bila fungsi hanya diketahui pada setengah selang, nilainya di setengah lainnya ditentukan sendiri melalui ekstensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selang tempat fungsi ditentukan, tentukan jenis ekstensi, lalu susun fungsi pada periode penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x pada 0 sampai π dapat diperpanjang secara genap menjadi |x| pada −π sampai π. Latihan: perpanjang fungsi yang sama secara ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin ekstensi yang dipilih sesuai dengan gejala fisis; pilihan diserahkan pada pemodel.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret ganjil dan genap Bab 5 dan menjadi dasar ekstensi. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, ekstensi ganjil dan genap pada deret setengah periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret periode penuh pada data setengah selang lalu mengisi kekosongan dengan tebakan sembarang.</p>

  </details>

  <details>
  <summary><h3>B. Ekstensi genap dan deret kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret kosinus setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan genap</li>
    <li>Koefisien kosinus</li>
    <li>Faktor dua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi genap membuat fungsi menjadi genap sehingga deretnya hanya memuat kosinus. Karena fungsi asli hanya didefinisikan pada setengah selang, integral koefisiennya dihitung dari 0 sampai L lalu digandakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perpanjang secara genap, hitung suku tetap dan koefisien kosinus dari 0 sampai L, gandakan, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x pada 0 sampai π diperpanjang genap menghasilkan deret kosinus dengan suku tetap π/2. Latihan: hitung koefisien kosinus pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstensi genap pada selang tidak simetris; selang 0 sampai L dianggap baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi salah satu pilihan ekstensi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret setengah periode untuk fungsi pada 0 sampai π.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.</p>

  </details>

  <details>
  <summary><h3>C. Ekstensi ganjil dan deret sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret sinus setengah periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan ganjil</li>
    <li>Koefisien sinus</li>
    <li>Nilai nol di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi ganjil membuat fungsi menjadi ganjil sehingga deretnya hanya memuat sinus. Deret itu selalu bernilai nol di titik asal dan di titik nol periode, berbeda dari nilai fungsi aslinya bila fungsi tidak nol di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perpanjang secara ganjil, hitung koefisien sinus dari 0 sampai L, gandakan, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi 1 pada 0 sampai π diperpanjang ganjil menghasilkan deret sinus dengan koefisien 4/(nπ) untuk n ganjil. Latihan: hitung koefisien sinus kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidaksesuaian nilai di titik ujung; hal itu diperlakukan sebagai loncatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pilihan ekstensi kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 integral pada setengah selang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan deret sinus bernilai 1 di titik asal, padahal deretnya selalu nol di sana.</p>

  </details>

  <details>
  <summary><h3>D. Memilih jenis ekstensi sesuai keperluan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis ekstensi berdasarkan perilaku yang diinginkan di titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku di titik nol</li>
    <li>Perilaku di titik L</li>
    <li>Kemulusan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi genap memberi deret yang menerus di titik nol dengan turunan nol, sedangkan ekstensi ganjil memberi deret yang bernilai nol di titik nol. Pilihan ditentukan oleh perilaku yang diharapkan di titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai yang diharapkan di titik ujung, pilih ekstensi yang sesuai, lalu periksa kemulusan deret yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang harus bernilai nol di titik asal lebih baik diperpanjang ganjil. Latihan: tentukan pilihan untuk fungsi yang harus mendatar di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstensi campuran; hanya dua jenis ekstensi yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi patokan pemilihan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh deret kosinus setengah periode untuk fungsi linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi hanya karena perhitungannya lebih mudah tanpa memeriksa perilaku di titik ujung.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan hasil kedua ekstensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan deret dari kedua ekstensi pada selang asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan di dalam selang</li>
    <li>Perbedaan di luar selang</li>
    <li>Jumlah suku yang diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua ekstensi memberi nilai yang sama di dalam selang asal, tetapi berbeda di luarnya. Jumlah suku yang diperlukan juga berbeda karena kemulusan deretnya berbeda di titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua deret pada beberapa titik di dalam selang, bandingkan, lalu periksa perilakunya di luar selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang 0 sampai π keduanya mendekati x, tetapi di luar selang yang satu menerus dan yang lain meloncat. Latihan: bandingkan jumlah suku untuk mencapai ketelitian 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kecepatan konvergensi secara formal; perbandingan jumlah suku dipakai sebagai gambaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menyambung ke pergeseran sumbu Bab 9. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, ekstensi ganjil dan genap pada deret setengah periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret di luar selang asal lalu mengira nilainya tetap benar.</p>

  </details>

  <details>
  <summary><h3>F. Menerapkan ekstensi pada data pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ekstensi setengah periode pada data yang hanya tersedia pada setengah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data setengah selang</li>
    <li>Pilihan ekstensi</li>
    <li>Tafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data yang hanya tersedia pada setengah selang dapat diuraikan dengan deret setengah periode. Pilihan ekstensi menentukan tafsiran hasil di luar selang data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun data, pilih ekstensi yang sesuai dengan gejala, hitung koefisiennya, lalu tafsirkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data suhu harian pada siang hari dapat diperpanjang genap untuk memperoleh deret kosinus. Latihan: tentukan ekstensi untuk data yang harus bernilai nol di awal pengamatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas data berderau; data dianggap cukup teratur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 setelah perbandingan kedua ekstensi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret setengah periode untuk fungsi pada 0 sampai π.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi tanpa mempertimbangkan tafsiran fisis di luar selang data.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perpindahan Sumbu Fungsi dan Pengaruhnya pada Deret</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada pergeseran titik awal selang. Perubahan skala sumbu sudah dibahas pada Bab 4 dan tidak diulang.</p>

<p><strong>Catatan:</strong> Bab ini membahas fungsi yang ditentukan pada selang tidak simetris, serta cara menyesuaikan rumus koefisien agar tetap dapat dipakai.</p>

  <details>
  <summary><h3>A. Selang tidak simetris dan akibatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selang tidak simetris menuntut penyesuaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas a sampai b</li>
    <li>Titik tengah selang</li>
    <li>Rumus yang berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus koefisien yang diturunkan pada selang simetris memakai batas −L sampai L. Bila selangnya bergeser menjadi a sampai b, titik tengahnya berpindah sehingga argumen gelombangnya harus disesuaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik tengah selang, hitung L sebagai setengah panjangnya, lalu susun argumen gelombang terhadap titik tengah itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang 0 sampai 2 memiliki titik tengah 1 dan L = 1 sehingga argumennya nπ(x − 1). Latihan: tentukan titik tengah selang 1 sampai 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selang dengan panjang tak berhingga; panjang selang dianggap berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan periode umum Bab 4 dan menjadi dasar bab ini. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh selang 0 sampai 2L.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selang simetris pada selang bergeser sehingga letak harmoniknya melenceng.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai substitusi pergeseran agar rumus lama dapat dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah baru t</li>
    <li>Batas simetris</li>
    <li>Pengembalian peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan substitusi t = x − c, selang a sampai b berubah menjadi selang simetris di sekitar nol. Deret dihitung dalam t, lalu peubahnya dikembalikan ke x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan c, susun substitusi, hitung deret dalam t, lalu ganti t dengan x − c pada hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang 0 sampai 2 dengan c = 1 memberi selang −1 sampai 1 dalam t. Latihan: kerjakan substitusi untuk selang 2 sampai 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran pada fungsi yang juga diskalakan; hanya pergeseran yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jalan pintas perhitungan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 substitusi pergeseran pada integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan peubah sehingga deret akhirnya masih dinyatakan dalam t.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh pergeseran pada suku tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana pergeseran mempengaruhi suku tetap deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai rata-rata fungsi</li>
    <li>Ketidakubahan rata-rata</li>
    <li>Perubahan bentuk deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran sumbu tidak mengubah nilai rata-rata fungsi pada satu periode, sehingga suku tetapnya tetap. Yang berubah adalah bentuk suku-suku lain karena argumennya bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata fungsi sebelum dan sesudah pergeseran, bandingkan, lalu periksa perubahan bentuk suku lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x pada 0 sampai 2 memiliki rata-rata 1 baik dihitung langsung maupun setelah pergeseran. Latihan: periksa rata-rata fungsi 2x pada selang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran yang disertai perubahan tinggi fungsi; tinggi dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan hasil. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, pergeseran titik awal selang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah suku tetap setiap kali selang digeser sehingga rata-ratanya salah.</p>

  </details>

  <details>
  <summary><h3>D. Contoh fungsi pada selang bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret fungsi pada selang bergeser secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pada 0 sampai 2</li>
    <li>Suku tetap 1</li>
    <li>Koefisien kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi x pada selang 0 sampai 2 memberi suku tetap 1 dan koefisien kosinus yang lenyap karena fungsi ganjil terhadap titik tengah setelah pergeseran. Deretnya hanya memuat suku tetap dan sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Geser fungsi ke titik tengah, periksa paritasnya, lalu hitung koefisien yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah pergeseran, fungsi x − 1 bersifat ganjil pada −1 sampai 1 sehingga deretnya hanya sinus. Latihan: hitung koefisien sinus keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak simetris terhadap titik tengah; contoh diambil dari fungsi linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi contoh baku. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret Fourier pada selang tidak simetris.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien kosinus untuk fungsi yang sudah menjadi ganjil setelah pergeseran.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan lazim pada selang bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan yang sering muncul pada selang bergeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang tertukar</li>
    <li>Titik tengah yang salah</li>
    <li>Argumen yang keliru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan lazim pada selang bergeser adalah memakai titik tengah yang salah, memasang batas terbalik, dan mempertahankan argumen nx. Ketiganya menghasilkan deret yang tidak mewakili fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik tengah, periksa urutan batas, periksa argumen gelombang, lalu hitung ulang bila ada yang keliru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai argumen nx pada selang 0 sampai 2 membuat harmoniknya dua kali terlalu rapat. Latihan: perbaiki satu perhitungan yang memakai argumen keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; pemeriksaan manual pada tiga hal itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke identitas Parseval Bab 10. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh selang 0 sampai 2L.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan argumen lama karena rumusnya sudah dihafal tanpa memeriksa selangnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Identitas Parseval dan Energi Sinyal</h2></summary>

<p><strong>Batas bab:</strong> Perhitungan dilakukan pada periode 2π. Tafsiran energi dipakai sebagai bahasa, tanpa pengembangan teori sinyal yang menjadi milik cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan identitas Parseval yang menghubungkan energi fungsi pada satu periode dengan jumlah kuadrat koefisiennya, lalu memakainya menjumlahkan deret bilangan.</p>

  <details>
  <summary><h3>A. Energi fungsi pada satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi fungsi pada satu periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral kuadrat fungsi</li>
    <li>Pembagi periode</li>
    <li>Tafsiran rata-rata kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi fungsi pada satu periode diukur sebagai integral kuadrat fungsi pada periode itu. Nilai itu menyatakan seberapa besar simpangan fungsi dari nol secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan fungsi, integrasikan pada satu periode, lalu bagi dengan panjang periodenya bila rata-rata yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi bernilai 1 dan −1 memiliki energi rata-rata 1 pada satu periode. Latihan: hitung energi rata-rata fungsi sin x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan fisis energi; istilah dipakai sebagai ukuran matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret dan koefisien Bab 3 sampai Bab 8 dan membuka identitas Parseval. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, tafsiran energi dan contoh Parseval.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan fungsi, bukan kuadratnya, sehingga hasilnya selalu nol untuk fungsi ganjil.</p>

  </details>

  <details>
  <summary><h3>B. Identitas Parseval untuk periode 2π</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan identitas Parseval dan menerapkannya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat suku tetap</li>
    <li>Jumlah kuadrat koefisien</li>
    <li>Faktor seperdua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Parseval menyatakan energi rata-rata fungsi sama dengan kuadrat suku tetap ditambah setengah jumlah kuadrat seluruh koefisien kosinus dan sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi rata-rata fungsi, hitung ruas kanan dari koefisien, lalu periksa kesamaan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gelombang persegi, ruas kanan memberi 1 sesuai energi rata-ratanya. Latihan: periksa identitas itu untuk fungsi x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan identitas; pemakaiannya yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus utama bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 identitas Parseval pada deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor seperdua pada jumlah kuadrat sehingga hasilnya dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Menjumlahkan deret bilangan lewat Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Parseval untuk memperoleh jumlah deret bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien yang diketahui</li>
    <li>Penyusunan persamaan</li>
    <li>Penyelesaian deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena koefisien Fourier sudah diketahui, Parseval memberi persamaan yang memuat jumlah deret bilangan. Persamaan itu dapat diselesaikan untuk memperoleh nilai deretnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis identitas dengan koefisien yang diketahui, susun persamaannya, lalu selesaikan untuk deret yang dicari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi memberi jumlah 1 + 1/9 + 1/25 + … = π²/8. Latihan: pakai fungsi x untuk memperoleh deret lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembenaran penukaran jumlah dan integral; hal itu diterima sebagai bagian identitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi kegunaan khas Parseval. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan jumlah kuadrat koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun persamaan dengan koefisien yang salah indeks sehingga deret yang diperoleh keliru.</p>

  </details>

  <details>
  <summary><h3>D. Tafsiran energi sebagai sebaran koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana energi tersebar pada harmonik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebaran per harmonik</li>
    <li>Harmonik dominan</li>
    <li>Penjumlahan seluruh harmonik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap harmonik menyumbang energi sebesar setengah kuadrat koefisiennya. Harmonik dengan koefisien besar mendominasi energi, sedangkan harmonik kecil hampir tidak berpengaruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sumbangan energi tiap harmonik, bandingkan besarnya, lalu tentukan harmonik yang dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gelombang persegi, harmonik pertama menyumbang sekitar 0,81 dari total energi pada deret yang sudah ditulis. Latihan: hitung sumbangan harmonik ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerapatan spektrum; hanya sebaran pada harmonik diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran praktis. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 gagasan jumlah kuadrat sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira harmonik pertama selalu menyumbang seluruh energi.</p>

  </details>

  <details>
  <summary><h3>E. Memakai Parseval sebagai pemeriksaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai Parseval untuk memeriksa kebenaran koefisien hasil hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan dua ruas</li>
    <li>Penyimpangan kecil</li>
    <li>Penelusuran kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila koefisien hasil hitung benar, kedua ruas Parseval hampir sama. Penyimpangan besar menandakan ada koefisien yang keliru atau terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua ruas, bandingkan, lalu telusuri koefisien yang mungkin keliru bila selisihnya besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x² pada −π sampai π memberi kedua ruas 38,96 sehingga koefisiennya terverifikasi. Latihan: periksa satu deret hasil hitung sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan ambang penyimpangan; perbandingan besarnya selisih dipakai sebagai penilaian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke fenomena Gibbs Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 identitas Parseval pada deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih besar karena dianggap kesalahan pembulatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Fenomena Gibbs pada Pendekatan Deret Terpotong</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pengukuran dan penafsiran. Penurunan nilai lonjakan secara analitis tidak dilakukan.</p>

<p><strong>Catatan:</strong> Bab ini menelaah lonjakan yang muncul ketika deret Fourier terpotong dipakai mendekati fungsi berloncatan, beserta akibat praktisnya.</p>

  <details>
  <summary><h3>A. Apa yang dimaksud fenomena Gibbs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang dimaksud fenomena Gibbs dan kapan gejalanya muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan di dekat loncatan</li>
    <li>Deret terpotong</li>
    <li>Tidak hilang dengan menambah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fenomena Gibbs adalah lonjakan deret terpotong melebihi nilai fungsi di dekat titik loncatan. Lonjakan itu menyempit ketika jumlah suku ditambah, tetapi tingginya tidak mengecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati deret terpotong di sekitar loncatan, ukur nilai puncaknya, lalu bandingkan untuk dua jumlah suku berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi dengan 101 suku mencapai 1,1784 di dekat loncatan, sedangkan nilai fungsinya 1. Latihan: ukur puncak dengan 21 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nama lain gejala ini; istilah yang dipakai adalah fenomena Gibbs.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan perilaku di titik ketidaklanjutan Bab 7 dan menjadi nama gejalanya. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, gejala lonjakan pada deret terpotong di dekat loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lonjakan sebagai kesalahan perhitungan yang dapat dihilangkan.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur lonjakan pada beberapa jumlah suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel lonjakan untuk beberapa jumlah suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah suku</li>
    <li>Nilai puncak</li>
    <li>Lebar lonjakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel lonjakan memuat jumlah suku, nilai puncak, dan lebar daerah yang terpengaruh. Tabel itu memperlihatkan bahwa tinggi puncak menuju nilai tetap sedangkan lebarnya menyusut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deret terpotong pada beberapa jumlah suku, catat puncak dan lebarnya, lalu susun tabelnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak 1,1784 dan lebar 0,05 untuk 101 suku, sedangkan lebar 0,4 untuk 11 suku. Latihan: lengkapi tabel untuk 51 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak; perhitungan dilakukan pada beberapa titik terpilih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bukti gejala. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh deret terpotong gelombang persegi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur puncak pada jarak yang terlalu jauh sehingga lonjakannya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Batas nilai lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas nilai lonjakan relatif terhadap tinggi loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah tetap</li>
    <li>Kira-kira 1,179</li>
    <li>Tidak bergantung jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai puncak deret terpotong menuju kira-kira 1,179 kali tinggi loncatan, berapa pun jumlah sukunya. Angka itu disebut konstanta Gibbs dan tidak berubah dengan penambahan suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi nilai puncak dengan tinggi loncatan, bandingkan hasilnya untuk beberapa jumlah suku, lalu simpulkan ketetapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak 1,1784 pada loncatan berukuran 2 memberi nisbah 1,089 terhadap setengah loncatan dan 1,1784 terhadap loncatan penuh. Latihan: hitung nisbah untuk loncatan berukuran 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan konstanta Gibbs; nilainya disebut sebagai hasil pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi angka penting bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 catatan pendekatan fungsi berloncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nisbah lonjakan bergantung pada jumlah suku yang dipakai.</p>

  </details>

  <details>
  <summary><h3>D. Akibat praktis pada penaksiran nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat lonjakan pada penaksiran nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dekat loncatan</li>
    <li>Kelebihan taksiran</li>
    <li>Pilihan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dekat loncatan, deret terpotong memberi taksiran yang melebihi nilai fungsi. Karena itu penaksiran nilai di daerah sempit itu perlu dihindari atau diberi catatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jarak titik ke loncatan, periksa apakah lonjakan masih terasa, lalu pilih jumlah suku atau pindah titik pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jarak 0,02 dari loncatan, deret 101 suku masih melebihi nilai fungsi. Latihan: tentukan jarak aman untuk ketelitian 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan rumus jarak aman; jarak ditentukan lewat percobaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi peringatan pemakaian. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan sisa untuk membandingkan penyimpangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret terpotong untuk menaksir nilai tepat di dekat loncatan lalu menyalahkan rumus koefisien.</p>

  </details>

  <details>
  <summary><h3>E. Membedakan lonjakan dari kesalahan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lonjakan Gibbs dari kesalahan perhitungan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola lonjakan</li>
    <li>Penyimpangan menyeluruh</li>
    <li>Pemeriksaan Parseval</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan Gibbs hanya terbatas di dekat loncatan, sedangkan kesalahan koefisien menimbulkan penyimpangan menyeluruh. Pemeriksaan Parseval membantu membedakan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa letak penyimpangan, periksa Parseval, lalu simpulkan apakah gejalanya Gibbs atau kesalahan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyimpangan yang hanya muncul di dekat loncatan menandakan gejala Gibbs, sedangkan penyimpangan yang menyebar di seluruh selang menandakan koefisien yang keliru. Latihan: tentukan jenis penyimpangan pada satu hasil pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gejala lain seperti kesalahan pembulatan; dua jenis itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke kesalahan umum Bab 12. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 catatan pendekatan fungsi berloncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai koefisien untuk menghilangkan lonjakan sehingga deretnya justru salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan dengan contoh hitung yang memperlihatkan akibatnya.</p>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan deret Fourier, mulai dari periode yang keliru sampai penulisan deret yang tidak lengkap.</p>

  <details>
  <summary><h3>A. Salah menentukan periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan periode fungsi dengan benar sebelum menghitung koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang satu gelombang penuh</li>
    <li>Batas integral</li>
    <li>Pembagi koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode adalah panjang satu gelombang penuh, bukan setengah panjang selang yang digambar. Kekeliruan menentukan periode membuat batas integral dan pembagi koefisien ikut salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pengulangan fungsi, ukur satu gelombang penuh, tentukan L, lalu susun batas integral dan pembaginya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang berulang setiap 4 satuan memiliki periode 4 sehingga L = 2. Latihan: tentukan L untuk fungsi berulang setiap 6 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan dua periode berbeda; fungsi tunggal dianggap kasus yang ditangani.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan periode umum Bab 4 dan menjadi kekeliruan pertama. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, peringatan tentang periode dan batas integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil setengah panjang grafik sebagai periode sehingga harmoniknya terlalu rapat.</p>

  </details>

  <details>
  <summary><h3>B. Memakai batas integral yang tidak sesuai periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang batas integral yang tepat untuk periode yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas selebar satu periode</li>
    <li>Selang simetris</li>
    <li>Kesetaraan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral koefisien harus selebar satu periode penuh. Batas selebar setengah periode atau lebih dari satu periode menghasilkan koefisien yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lebar batas, bandingkan dengan periode, lalu sesuaikan sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi berperiode 2 diintegralkan dari 0 sampai 2, bukan 0 sampai 1. Latihan: perbaiki batas untuk fungsi berperiode 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik awal batas; lebar batas yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 kekeliruan lazim pada perhitungan koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai π untuk fungsi berperiode 2π lalu mengira hasilnya sudah benar.</p>

  </details>

  <details>
  <summary><h3>C. Lupa faktor seperdua pada suku tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan faktor seperdua pada suku tetap secara benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tetap</li>
    <li>Bentuk deret</li>
    <li>Pemeriksaan rata-rata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku tetap dihitung dengan pembagi 2L, sehingga nilainya adalah dua kali rata-rata fungsi. Dalam deret, suku tetap itu ditulis sebagai setengahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku tetap dengan pembagi 2L, tulis setengahnya di depan deret, lalu periksa dengan rata-rata fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x pada 0 sampai 2 memiliki suku tetap 2 sehingga deretnya dimulai dengan 1. Latihan: periksa suku tetap fungsi 2x pada selang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dua bentuk penulisan yang berbeda; satu bentuk dipakai secara konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pemeriksaan integral trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis suku tetap penuh di depan deret sehingga seluruh nilai deret menjadi dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung koefisien untuk fungsi yang seharusnya nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari perhitungan koefisien yang seharusnya nol karena paritas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Penghematan kerja</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ganjil memiliki koefisien kosinus nol dan fungsi genap memiliki koefisien sinus nol. Menghitung koefisien itu membuang usaha dan membuka peluang kekeliruan tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas lebih dahulu, lewati koefisien yang seharusnya nol, lalu hitung yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi x adalah ganjil sehingga koefisien kosinusnya nol tanpa perlu dihitung. Latihan: tentukan koefisien yang dapat dilewati untuk fungsi x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi tanpa paritas; fungsi semacam itu tetap memerlukan seluruh perhitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan menjadi kekeliruan keempat. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, daftar kesalahan mahasiswa pada deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien yang seharusnya nol lalu memaksakan hasilnya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>E. Menulis deret tanpa suku yang lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret lengkap beserta tanda kurung dan faktor di luarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor bersama</li>
    <li>Tanda kurung</li>
    <li>Indeks yang benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret sering memuat faktor bersama di luar tanda kurung, misalnya 4/π. Faktor yang tertinggal atau tanda kurung yang salah membuat nilai deret menyimpang meskipun koefisiennya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis faktor bersama, buka tanda kurung, masukkan setiap suku, lalu periksa satu nilai untuk memastikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang persegi ditulis sebagai 4/π dikali jumlah sin x + sin 3x/3 + …, bukan sebagai jumlah suku yang faktornya dipasang pada suku pertama saja. Latihan: perbaiki satu penulisan deret yang keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tata tulis baku; kelengkapan deret yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke latihan koefisien Bab 13. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, peringatan tentang periode dan batas integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor bersama hanya dari suku pertama sehingga sukunya tidak seimbang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Menghitung Koefisien Fourier</h2></summary>

<p><strong>Batas bab:</strong> Semua soal dikerjakan pada periode 2π kecuali dinyatakan lain. Penyelesaian dituntut menyertakan bentuk deret akhir, bukan hanya koefisien.</p>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan koefisien secara berjenjang, dari fungsi linear dan kuadrat sampai gelombang berpotongan yang menuntut pemecahan integral menjadi dua bagian.</p>

  <details>
  <summary><h3>A. Latihan fungsi linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret untuk fungsi linear pada selang simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganjil</li>
    <li>Integrasi bagian demi bagian</li>
    <li>Koefisien 2(−1)ⁿ⁺¹/n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi x pada −π sampai π adalah fungsi ganjil sehingga hanya koefisien sinusnya yang tidak nol. Integrasi bagian demi bagian memberi koefisien 2(−1)ⁿ⁺¹/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas, integrasikan bagian demi bagian, tentukan koefisien untuk n umum, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien sinus pertama adalah 2 dan kedua adalah −1. Latihan: hitung koefisien sinus ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan ulang dalam bentuk tertutup; bentuk deret dengan indeks dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus koefisien Bab 3 dalam bentuk latihan. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan berjenjang perhitungan koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda yang seragam untuk semua indeks sehingga deretnya tidak berselang-seling.</p>

  </details>

  <details>
  <summary><h3>B. Latihan fungsi kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret untuk fungsi kuadrat pada selang simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi genap</li>
    <li>Suku tetap 2π²/3</li>
    <li>Koefisien 4(−1)ⁿ/n²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi x² pada −π sampai π adalah fungsi genap sehingga hanya suku tetap dan koefisien kosinus yang tidak nol. Integrasi bagian demi bagian dua kali memberi koefisien 4(−1)ⁿ/n².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas, hitung suku tetap, integrasikan dua kali untuk koefisien kosinus, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien kosinus pertama −4 dan kedua 1. Latihan: hitung koefisien kosinus ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi bernilai mutlak; fungsi kuadrat dipakai sebagai contoh genap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi latihan fungsi genap. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal latihan koefisien deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan integrasi kedua kali sehingga koefisiennya mengandung pangkat yang salah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan fungsi yang bernilai berbeda pada dua selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah integral untuk fungsi yang rumusnya berbeda pada dua bagian selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan batas</li>
    <li>Dua integral</li>
    <li>Pemeriksaan suku tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang bernilai berbeda pada dua bagian selang ditangani dengan memecah integral pada titik batas itu. Setiap bagian diintegralkan dengan rumusnya sendiri, lalu hasilnya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah batas pada titik ganti rumus, integrasikan tiap bagian, jumlahkan, lalu periksa dengan nilai rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi bernilai 0 dan 1 pada dua bagian selang memberi suku tetap 1/2. Latihan: hitung koefisien kosinus pertamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan lebih dari dua ganti rumus; dua bagian dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menambah keterampilan memecah integral. Sumber: MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal koefisien berbagai bentuk gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu rumus untuk seluruh selang sehingga bagian lain fungsi terabaikan.</p>

  </details>

  <details>
  <summary><h3>D. Latihan gelombang persegi dan gigi gergaji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien dua gelombang baku dan membandingkan deretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien ganjil</li>
    <li>Deret sinus</li>
    <li>Perbandingan bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi hanya memiliki harmonik ganjil dengan koefisien 4/(nπ), sedangkan gelombang gigi gergaji memiliki seluruh harmonik dengan koefisien yang menurun lebih lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien kedua gelombang, bandingkan indeks yang muncul, lalu tulis kedua deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi memberi 4/(π) untuk n = 1 dan 4/(3π) untuk n = 3. Latihan: hitung koefisien gigi gergaji untuk n = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gelombang dengan puncak asimetris; dua gelombang baku itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi latihan penggabungan. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan berjenjang perhitungan koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan harmonik genap pada gelombang persegi sehingga deretnya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membaca hasil dan memeriksanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil koefisien dengan paritas dan nilai di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan paritas</li>
    <li>Nilai di titik nol</li>
    <li>Kesesuaian tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil koefisien diperiksa dengan paritas fungsi dan dengan nilai deret di satu titik yang mudah dihitung. Kesesuaian tanda pada beberapa suku pertama juga menjadi penanda hasil yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas, hitung deret terpotong di satu titik, bandingkan dengan nilai fungsi, lalu periksa tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret x dengan tiga suku di x = 1 memberi 0,8677 sedangkan nilai fungsinya 1. Latihan: periksa tanda koefisien keempat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas penyimpangan yang boleh diterima; perbandingan besarnya selisih dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke latihan konvergensi Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 latihan integral trigonometri untuk koefisien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil pada titik loncatan sehingga nilai pembandingnya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Konvergensi dan Ekstensi</h2></summary>

<p><strong>Batas bab:</strong> Soal dikerjakan pada periode 2π atau periode 2L yang dinyatakan pada tiap butir. Penyelesaian menuntut alasan pemilihan ekstensi, bukan hanya hasil koefisien.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan syarat kekonvergenan, nilai deret di titik loncatan, dan ekstensi setengah periode dalam rangkaian soal yang menuntut keputusan sebelum perhitungan.</p>

  <details>
  <summary><h3>A. Latihan memeriksa syarat kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat Dirichlet pada beberapa fungsi dan menyimpulkan kekonvergenannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi terbatas</li>
    <li>Jumlah loncatan</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dimulai dari keterbatasan fungsi, dilanjutkan penghitungan loncatan per periode, lalu ditutup kesimpulan tentang kekonvergenan deretnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keterbatasan, hitung loncatan per periode, lalu simpulkan konvergen atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi 1/x pada −π sampai π tidak terbatas di 0 sehingga syaratnya tidak dipenuhi. Latihan: periksa fungsi tangga dengan tiga loncatan per periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus fungsi tak terbatas yang masih memiliki deret; kasus itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan syarat Dirichlet Bab 6 dalam bentuk latihan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal gabungan konvergensi dan ekstensi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergen hanya dari grafik yang tampak rapi tanpa memeriksa keterbatasan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan nilai deret di titik loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai deret di beberapa titik loncatan sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit kiri dan kanan</li>
    <li>Rata-rata</li>
    <li>Tabel nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik loncatan ditangani dengan menghitung kedua limitnya lalu mengambil rata-rata. Hasilnya disusun dalam tabel agar mudah diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik loncatan, hitung kedua limit, ambil rata-rata, lalu susun tabel nilainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi bernilai −1 dan 1 memiliki nilai deret 0 di titik loncatan. Latihan: susun tabel untuk fungsi bernilai 0 dan 4 dengan loncatan di dua titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik loncatan yang berimpit; titik loncatan dianggap terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi latihan nilai istimewa. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan nilai deret di titik loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fungsi di titik loncatan karena terlanjur membaca grafiknya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan ekstensi genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret kosinus setengah periode untuk fungsi yang diberikan pada setengah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan genap</li>
    <li>Integral digandakan</li>
    <li>Deret kosinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi genap menuntut integral dari 0 sampai L digandakan. Hasilnya deret kosinus yang menerus di titik nol dengan turunan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perpanjang genap, gandakan integral, hitung suku tetap dan koefisien kosinus, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi 1 pada 0 sampai π diperpanjang genap menghasilkan suku tetap 1 dan deret yang bernilai 1 di seluruh selang. Latihan: kerjakan fungsi x pada 0 sampai π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstensi genap untuk fungsi yang tidak kontinu di L; fungsi dianggap terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan ekstensi Bab 8 dalam bentuk latihan. Sumber: MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal ekstensi setengah periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.</p>

  </details>

  <details>
  <summary><h3>D. Latihan ekstensi ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret sinus setengah periode dan memeriksa nilainya di titik nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perpanjangan ganjil</li>
    <li>Nilai nol di titik asal</li>
    <li>Deret sinus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi ganjil menghasilkan deret sinus yang selalu bernilai nol di titik asal. Bila fungsi aslinya tidak nol di sana, titik itu menjadi loncatan dan nilainya mengikuti rata-rata dua sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perpanjang ganjil, hitung koefisien sinus, tulis deretnya, lalu periksa nilainya di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi 1 pada 0 sampai π memberi deret sinus dengan koefisien 4/(nπ) untuk n ganjil. Latihan: hitung nilai deret itu di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstensi ganjil pada fungsi yang sudah bernilai nol di titik asal; contoh tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pasangan latihan ekstensi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal gabungan konvergensi dan ekstensi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan deret sinus bernilai sama dengan fungsi di titik nol.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih ekstensi beralasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis ekstensi disertai alasan yang sesuai keperluan soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku di titik ujung</li>
    <li>Kemulusan yang diinginkan</li>
    <li>Alasan tertulis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan ekstensi didasarkan pada perilaku yang diinginkan di titik ujung dan pada kemulusan hasil. Alasan itu ditulis sebelum perhitungan agar pilihan dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca keperluan soal, tentukan perilaku di titik ujung, pilih ekstensi, tulis alasannya, lalu hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang harus mendatar di titik nol lebih sesuai diperpanjang genap. Latihan: pilih ekstensi untuk fungsi yang harus bernilai nol di kedua ujung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke peta keputusan Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 latihan pemeriksaan kekonvergenan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi karena perhitungannya lebih pendek tanpa menuliskan alasan yang dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Peta Keputusan: Bentuk Deret Mana yang Dipakai</h2></summary>

<p><strong>Batas bab:</strong> Peta bersifat ringkasan dan tidak menggantikan perhitungan pada bab asal. Rumus koefisien tetap mengikuti Bab 3, Bab 4, dan Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini menyusun peta keputusan untuk memilih antara deret penuh, deret sinus saja, dan deret kosinus saja, berdasarkan selang tempat fungsi diketahui dan perilaku yang diinginkan.</p>

  <details>
  <summary><h3>A. Peta berdasarkan selang tempat fungsi diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan panjang selang yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang satu periode</li>
    <li>Selang setengah periode</li>
    <li>Bentuk yang sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila fungsi diketahui pada satu periode penuh, deret penuh dipakai. Bila hanya setengah periode yang tersedia, deret setengah periode dipakai dengan pilihan ekstensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa panjang selang terhadap periode, lalu pilih deret penuh atau deret setengah periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi pada −π sampai π memakai deret penuh, sedangkan fungsi pada 0 sampai π memakai deret setengah periode. Latihan: tentukan pilihan untuk fungsi pada 0 sampai 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selang yang lebih pendek dari setengah periode; selang dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 dan Bab 8 menjadi satu patokan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, peta keputusan antara deret penuh, sinus saja, dan kosinus saja.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret setengah periode untuk fungsi yang sudah diketahui pada satu periode penuh.</p>

  </details>

  <details>
  <summary><h3>B. Peta berdasarkan simetri fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan simetri fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganjil</li>
    <li>Genap</li>
    <li>Tanpa simetri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ganjil hanya memerlukan deret sinus, fungsi genap hanya memerlukan deret kosinus, dan fungsi tanpa simetri memerlukan deret penuh. Peta ini menghemat separuh pekerjaan pada dua kasus pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simetri, tentukan bentuk deret, lalu hitung hanya koefisien yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi x³ adalah ganjil sehingga deretnya hanya sinus, sedangkan cos x genap sehingga deretnya hanya kosinus. Latihan: tentukan bentuk deret untuk fungsi sin x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang ganjil hanya pada sebagian selang; simetri dianggap menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan menjadi patokan kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §6.1 pemilihan bentuk deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan simetri dari satu potong grafik yang kebetulan tampak simetris.</p>

  </details>

  <details>
  <summary><h3>C. Peta berdasarkan perilaku di titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ekstensi berdasarkan perilaku yang diinginkan di titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol di ujung</li>
    <li>Kemiringan nol di ujung</li>
    <li>Pilihan ekstensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi ganjil memberi nilai nol di titik ujung, sedangkan ekstensi genap memberi kemiringan nol. Pilihan itu ditentukan oleh perilaku yang dituntut soal atau gejala yang dimodelkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan perilaku yang diinginkan di titik ujung, pilih ekstensi yang sesuai, lalu hitung koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: getaran yang terikat mati di ujung lebih sesuai dimodelkan dengan ekstensi ganjil. Latihan: tentukan pilihan untuk suhu yang mendatar di ujung pemodelan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemodelan fisis secara rinci; perilaku di ujung dipakai sebagai patokan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menambah patokan ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 ringkasan pemilihan bentuk pendekatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ekstensi yang bertentangan dengan syarat batas soal.</p>

  </details>

  <details>
  <summary><h3>D. Peta berdasarkan tuntutan ketelitian di dekat loncatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret dan jumlah suku dengan mempertimbangkan loncatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke loncatan</li>
    <li>Jumlah suku</li>
    <li>Bentuk yang lebih mulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pengamatan dilakukan dekat loncatan, bentuk deret yang lebih mulus di titik itu mengurangi lonjakan. Ekstensi genap pada fungsi yang bernilai sama di kedua ujung biasanya memberi hasil lebih mulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa letak pengamatan, pilih bentuk yang lebih mulus, lalu tentukan jumlah suku yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai nol di kedua ujung lebih baik diperpanjang genap agar tidak menimbulkan loncatan tambahan. Latihan: tentukan pilihan untuk pengamatan di dekat ujung selang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung besar lonjakan pada setiap pilihan; pilihan didasarkan pada kemulusan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 7 dan Bab 11 serta menjadi patokan keempat. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, ringkasan bentuk deret penuh dan setengah periode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk yang menimbulkan loncatan tambahan lalu mengira lonjakannya kesalahan hitung.</p>

  </details>

  <details>
  <summary><h3>E. Menerapkan peta pada soal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan peta keputusan secara berurutan pada soal yang belum dijumpai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pemeriksaan</li>
    <li>Keputusan bentuk</li>
    <li>Pencatatan alasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan peta mengikuti urutan: periksa panjang selang, periksa simetri, periksa perilaku di titik ujung, lalu periksa tuntutan ketelitian. Hasilnya dicatat sebagai keputusan bentuk deret beserta alasannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat pemeriksaan berurutan, catat keputusannya, lalu mulai perhitungan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi pada 0 sampai π yang harus nol di ujung memakai ekstensi ganjil dengan deret sinus. Latihan: terapkan peta pada satu fungsi pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin peta selalu memberi pilihan terbaik; peta membantu mempersempit pilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke aplikasi Bab 16. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, peta keputusan antara deret penuh, sinus saja, dan kosinus saja.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke perhitungan tanpa menjalankan pemeriksaan sehingga bentuk deretnya tidak sesuai soal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi: Suara, Getaran, dan Sinyal Periodik</h2></summary>

<p><strong>Batas bab:</strong> Tafsiran fisis dibatasi pada gejala yang dapat dijelaskan dengan gelombang periodik sederhana. Analisis sinyal lanjut dan statistika sinyal berada di cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Fourier untuk membaca gejala suara dan getaran: nada dasar, nada tambahan, dan bentuk gelombang yang berbeda meskipun frekuensinya sama.</p>

  <details>
  <summary><h3>A. Nada dasar dan nada tambahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan harmonik dengan nada dasar dan nada tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi dasar</li>
    <li>Harmonik sebagai nada tambahan</li>
    <li>Amplitudo menentukan warna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi dasar menentukan tinggi nada, sedangkan harmoniknya terdengar sebagai nada tambahan. Besar amplitudo tiap harmonik menentukan warna suara yang terdengar berbeda meskipun tingginya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan frekuensi dasar, daftar harmoniknya, lalu bandingkan amplitudo tiap harmonik untuk menjelaskan warna nada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua alat musik memainkan nada dasar 440 Hz dengan amplitudo harmonik berbeda sehingga terdengar berbeda. Latihan: jelaskan pengaruh penggandaan amplitudo harmonik kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fisiologi pendengaran; tafsirannya dibatasi pada amplitudo harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan harmonik Bab 1 dan menjadi penerapan pertama. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh penerapan pada getaran dan nada gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi dasar ditentukan oleh harmonik terbesar, bukan oleh pengulangan gelombang.</p>

  </details>

  <details>
  <summary><h3>B. Getaran dengan syarat batas tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa syarat batas menentukan pilihan ekstensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terikat</li>
    <li>Ujung bebas</li>
    <li>Kesesuaian ekstensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Getaran dengan ujung terikat menuntut simpangan nol di kedua ujung sehingga ekstensi ganjil lebih sesuai. Ujung bebas menuntut kemiringan nol sehingga ekstensi genap lebih sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat batas, pilih ekstensi yang memenuhinya, lalu susun deret yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dawai yang terikat di kedua ujung memakai deret sinus saja. Latihan: tentukan ekstensi untuk dawai dengan ujung bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan persamaan getaran; syarat batas dipakai sebagai patokan pemilihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan ekstensi Bab 8 dan peta keputusan Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 penerapan deret Fourier pada gelombang periodik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret kosinus pada dawai terikat sehingga simpangannya tidak nol di ujung.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk gelombang berbeda dengan frekuensi sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana dua gelombang berfrekuensi sama dapat berbentuk berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase dan amplitudo harmonik</li>
    <li>Bentuk gelombang</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang dengan frekuensi dasar sama dapat berbentuk berbeda karena amplitudo dan fase harmoniknya berbeda. Perbedaan itulah yang membedakan sumber suara yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan amplitudo harmonik dua gelombang, lalu jelaskan perbedaan bentuk yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi hanya memuat harmonik ganjil, sedangkan gelombang gigi gergaji memuat seluruh harmonik. Latihan: bandingkan bentuk kedua gelombang itu di dekat puncaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fase secara mendalam; amplitudo dipakai sebagai pembeda utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi penjelasan warna nada. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan pemakaian deret pada sinyal berkala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua gelombang berfrekuensi sama selalu berbentuk sama.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung besar simpangan pada satu waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan gelombang pada satu waktu dari deret terpotongnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai deret terpotong</li>
    <li>Jumlah suku</li>
    <li>Ketelitian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan pada satu waktu dihitung dengan menjumlahkan beberapa suku deret. Jumlah suku menentukan ketelitian, terutama di dekat titik loncatan gelombang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan waktu, hitung beberapa suku, bandingkan dengan penambahan suku, lalu tentukan ketelitian hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi di waktu seperempat periode memberi 1,2732 dengan satu suku dan 1,1035 dengan tiga suku. Latihan: hitung dengan lima suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan waktu terbaik; waktu pengamatan dianggap ditentukan soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi hitungan penerapan. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh penerapan pada getaran dan nada gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu suku saja lalu menyimpulkan bentuk gelombang secara keseluruhan.</p>

  </details>

  <details>
  <summary><h3>E. Membaca gejala dari deret yang sudah dihitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca gejala fisis dari besaran koefisien yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik dominan</li>
    <li>Kehadiran harmonik genap</li>
    <li>Tafsiran gejala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien yang besar menunjukkan harmonik dominan, sedangkan kehadiran harmonik genap menandakan gelombang yang tidak simetris terhadap setengah periode. Kedua petunjuk itu dipakai membaca gejala fisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan koefisien menurut besarnya, periksa kehadiran harmonik genap, lalu tafsirkan gejalanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang yang tidak memiliki harmonik genap bersifat simetris terhadap setengah periode. Latihan: tafsirkan gelombang yang harmonik keduanya besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengukuran sinyal nyata; tafsiran dibatasi pada deret hasil hitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke pembacaan spektrum Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 model fungsi periodik sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan harmonik kecil padahal kehadirannya menandakan sifat simetri gelombang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Membaca Spektrum dari Besaran Koefisien</h2></summary>

<p><strong>Batas bab:</strong> Spektrum dibaca dari koefisien deret trigonometri, bukan dari transformasi Fourier. Pengolahan sinyal secara rinci berada di cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membaca sebaran koefisien sebagai spektrum: harmonik mana yang besar, seberapa cepat koefisien menurun, dan apa artinya bagi bentuk gelombang.</p>

  <details>
  <summary><h3>A. Menyusun daftar amplitudo harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar amplitudo harmonik dari koefisien deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo gabungan</li>
    <li>Indeks harmonik</li>
    <li>Penyusunan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo tiap harmonik diperoleh dengan menggabungkan koefisien kosinus dan sinus yang berindeks sama. Daftar itu disusun menurut indeks dan menjadi bahan pembacaan spektrum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo gabungan tiap indeks, susun tabelnya, lalu urutkan menurut indeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gelombang persegi, amplitudo harmonik pertama 1,2732 dan ketiga 0,4244. Latihan: susun daftar untuk gelombang gigi gergaji.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi akar kuadrat jumlah kuadrat secara formal; penggabungan dijelaskan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan koefisien Bab 3 dan menjadi dasar pembacaan spektrum. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, penyajian amplitudo harmonik sebagai spektrum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan amplitudo kosinus dan sinus secara langsung, padahal keduanya digabungkan secara geometris.</p>

  </details>

  <details>
  <summary><h3>B. Laju penurunan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana laju penurunan koefisien menentukan kemulusan gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan 1/n</li>
    <li>Penurunan 1/n²</li>
    <li>Hubungan dengan kemulusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien yang menurun secepat 1/n menandakan gelombang berloncatan, sedangkan penurunan 1/n² menandakan gelombang yang menerus tetapi turunannya berloncatan. Makin cepat penurunannya, makin mulus gelombangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pola penurunan koefisien, bandingkan dengan 1/n atau 1/n², lalu simpulkan kemulusan gelombangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi menurun secepat 1/n sedangkan gelombang segitiga menurun secepat 1/n², sehingga gelombang segitiga lebih mulus. Latihan: tentukan kemulusan gelombang yang koefisiennya menurun 1/n³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan hubungan itu secara umum; pola dibaca dari contoh yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi tafsiran kemulusan. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan penurunan besaran koefisien terhadap indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemulusan dari besar koefisien pertama saja tanpa memeriksa pola penurunannya.</p>

  </details>

  <details>
  <summary><h3>C. Membaca harmonik dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan harmonik dominan dan menjelaskan pengaruhnya pada bentuk gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo terbesar</li>
    <li>Sumbangan bentuk</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik dengan amplitudo terbesar menyumbang bentuk gelombang paling banyak. Menghapus harmonik itu mengubah bentuk gelombang jauh lebih besar daripada menghapus harmonik kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan amplitudo, tandai yang terbesar, lalu bandingkan bentuk gelombang dengan dan tanpa harmonik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gelombang persegi harmonik pertama menyumbang sekitar 0,81 dari energi. Latihan: hitung sumbangan harmonik ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis sumbangan secara statistik; perbandingan amplitudo dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi tafsiran pentingnya harmonik tertentu. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 gagasan sebaran koefisien pada deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap harmonik berindeks besar selalu dominan karena indeksnya besar.</p>

  </details>

  <details>
  <summary><h3>D. Spektrum gelombang yang berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan spektrum beberapa gelombang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang persegi</li>
    <li>Gelombang gigi gergaji</li>
    <li>Gelombang segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi hanya memiliki harmonik ganjil dengan penurunan 1/n, gelombang gigi gergaji memiliki seluruh harmonik dengan penurunan 1/n, dan gelombang segitiga memiliki harmonik ganjil dengan penurunan 1/n².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo beberapa harmonik tiap gelombang, susun tabel pembanding, lalu jelaskan bedanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang segitiga memiliki amplitudo harmonik ketiga sebesar 1/9 dari harmonik pertama. Latihan: bandingkan dengan gelombang persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas spektrum kontinu; hanya spektrum harmonik diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pembanding bentuk. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 gagasan suku dominan pada deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan spektrum gelombang persegi dan segitiga karena keduanya hanya memiliki harmonik ganjil.</p>

  </details>

  <details>
  <summary><h3>E. Memakai spektrum untuk menaksir jumlah suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai spektrum untuk menaksir jumlah suku yang diperlukan mencapai ketelitian tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo sisa</li>
    <li>Penjumlahan ekor deret</li>
    <li>Perkiraan jumlah suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena amplitudo harmonik diketahui, besar sisa deret dapat ditaksir dari jumlah amplitudo harmonik yang dibuang. Taksiran itu dipakai menentukan jumlah suku yang memadai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung amplitudo harmonik berikutnya, jumlahkan sampai di bawah toleransi, lalu tetapkan jumlah sukunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gelombang persegi, harmonik kesebelas beramplitudo 0,1157 sehingga suku setelahnya dapat diabaikan untuk ketelitian 0,1. Latihan: tentukan jumlah suku untuk ketelitian 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai batas sisa yang ketat; penjumlahan amplitudo dipakai sebagai taksiran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menyambung ke penyajian spektrum. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, penyajian amplitudo harmonik sebagai spektrum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ekor deret yang jumlahnya masih di atas toleransi yang diminta.</p>

  </details>

  <details>
  <summary><h3>F. Menyajikan spektrum dalam tabel dan gambar batang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan spektrum dalam tabel dan gambar batang sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu indeks</li>
    <li>Tinggi batang</li>
    <li>Pembacaan cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum disajikan dengan indeks harmonik pada sumbu mendatar dan amplitudo pada sumbu tegak. Penyajian batang memudahkan pembacaan harmonik dominan tanpa menghitung ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel amplitudo, gambar batang pada tiap indeks, lalu tandai harmonik terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spektrum gelombang persegi hanya memiliki batang pada indeks 1, 3, 5, dan seterusnya. Latihan: gambar spektrum gelombang segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak penggambar; gambar batang dibuat dengan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menutup Bab 17. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan penurunan besaran koefisien terhadap indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar batang pada indeks genap untuk gelombang persegi sehingga spektrumnya keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Deret Fourier Kompleks</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada penulisan bentuk dan hubungan koefisien. Perhitungan dengan bilangan kompleks yang rumit tidak dituntut, dan transformasi Fourier tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bentuk kompleks deret Fourier yang memakai eksponensial imajiner, lalu menunjukkan hubungannya dengan bentuk trigonometri yang telah dibahas.</p>

  <details>
  <summary><h3>A. Rumus Euler sebagai jembatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus Euler untuk mengubah sinus dan kosinus menjadi eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponensial imajiner</li>
    <li>Bagian nyata dan imajiner</li>
    <li>Penggunaan pada deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Euler menyatakan eksponensial imajiner sebagai jumlah kosinus dan sinus dikali satuan imajiner. Rumus itu memungkinkan seluruh suku deret Fourier ditulis dalam satu bentuk eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus Euler, ganti kosinus dan sinus pada deret, lalu kelompokkan sukunya menurut indeks eksponensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos nx ditulis sebagai setengah jumlah eksponensial inx dan −inx. Latihan: tulis sin 2x dalam bentuk eksponensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan kompleks dari awal; pembaca dianggap sudah mengenal satuan imajiner.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret trigonometri Bab 3 dan menjadi pintu masuk bentuk kompleks. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, bentuk eksponensial dan hubungannya dengan bentuk trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada eksponen negatif sehingga suku imajinernya tidak meniadakan.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kompleks deret dan koefisiennya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk kompleks deret Fourier beserta koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks dari −∞ sampai ∞</li>
    <li>Pembagi 2π</li>
    <li>Koefisien kompleks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kompleks menjumlahkan suku eksponensial untuk seluruh indeks bilangan bulat. Koefisiennya dihitung sebagai integral fungsi kali eksponensial berindeks negatif, dibagi 2π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan periode, hitung koefisien untuk indeks umum, lalu tulis deretnya dalam bentuk penjumlahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi memiliki koefisien −i/(nπ) untuk indeks ganjil. Latihan: hitung koefisien untuk n = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan bentuk kompleks secara terpisah; sifatnya mengikuti bentuk trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus kerja bab ini. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan koefisien kompleks gelombang persegi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi π, bukan 2π, sehingga seluruh koefisien menjadi dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan koefisien kompleks dengan koefisien trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan koefisien kompleks dengan koefisien kosinus dan sinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setengah selisih</li>
    <li>Setengah jumlah</li>
    <li>Indeks negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kompleks berindeks positif berkaitan dengan setengah selisih koefisien kosinus dan sinus, sedangkan indeks negatif adalah pasangan konjugatnya. Suku tetap trigonometri menjadi koefisien indeks nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien trigonometri, susun hubungannya dengan koefisien kompleks, lalu periksa pasangan konjugatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gelombang persegi, koefisien indeks 1 bernilai −0,3183i. Latihan: hitung koefisien indeks −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan hubungan itu secara penuh; hubungan ditunjukkan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan kesetaraan kedua bentuk. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 catatan bentuk kompleks deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien indeks negatif selalu nol sehingga deretnya kehilangan separuh suku.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan bentuk kompleks secara ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelebihan bentuk kompleks untuk penulisan dan perhitungan lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan yang ringkas</li>
    <li>Satu rumus koefisien</li>
    <li>Kemudahan pada turunan dan integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kompleks hanya memerlukan satu rumus koefisien dan menuliskan seluruh harmonik dalam satu penjumlahan. Keringkasan itu memudahkan penurunan dan pengintegralan suku demi suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan penulisan kedua bentuk untuk deret yang sama, lalu catat penghematan yang diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi ditulis dengan satu penjumlahan atas indeks ganjil, tanpa memisahkan kosinus dan sinus. Latihan: tulis deret fungsi x dalam bentuk kompleks.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penerapan pada persamaan diferensial; hal itu berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi alasan pemakaian bentuk kompleks. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret dengan suku kompleks sebagai pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk kompleks lalu melupakan bahwa hasil akhir harus dikembalikan ke bilangan nyata.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung satu contoh sampai selesai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deret kompleks satu gelombang sederhana secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien indeks ganjil</li>
    <li>Penulisan deret</li>
    <li>Pemeriksaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang persegi memberi contoh lengkap: koefisiennya nol untuk indeks genap dan −i/(nπ) untuk indeks ganjil. Deret kompleksnya dapat diperiksa dengan mengambil bagian imajinernya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisien, tulis deretnya, ambil bagian imajiner, lalu bandingkan dengan deret sinus yang telah dikenal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian imajiner deret kompleks gelombang persegi memberi 4/π kali jumlah sin x + sin 3x/3 + …. Latihan: periksa dengan tiga suku di x = π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gelombang lain secara lengkap; satu contoh dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke tinjauan terpadu Bab 19. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, bentuk eksponensial dan hubungannya dengan bentuk trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil bagian nyata, bukan bagian imajiner, sehingga hasilnya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Tinjauan bersifat ringkasan dan tidak menambah rumus baru. Rincian tiap rumus tetap berada pada bab asalnya.</p>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh gagasan Buku 34 dalam satu tinjauan: dari gagasan superposisi sampai bentuk kompleks, beserta hal yang perlu diperiksa pada setiap tahap.</p>

  <details>
  <summary><h3>A. Alur dari gelombang ke deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menceritakan alur penyusunan deret Fourier dari awal sampai akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan superposisi</li>
    <li>Ortogonalitas</li>
    <li>Perhitungan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alurnya dimulai dari gagasan bahwa gelombang rumit dapat disusun dari gelombang dasar, dilanjutkan dengan ortogonalitas yang memungkinkan koefisien dihitung satu per satu, lalu ditutup dengan penulisan deret lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis alurnya dalam tiga tahap, tandai rumus yang dipakai pada tiap tahap, lalu periksa kelengkapannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi melewati ketiga tahap dan menghasilkan deret sinus berharmonik ganjil. Latihan: susun alur untuk gelombang segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambahkan tahap baru; alur mengikuti bab yang telah dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 4. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, ringkasan bentuk trigonometri dan kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati tahap pemeriksaan ortogonalitas lalu memakai rumus koefisien tanpa alasan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus pokok dalam satu tempat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan rumus pokok deret Fourier beserta syarat pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus suku tetap</li>
    <li>Rumus kosinus dan sinus</li>
    <li>Pembagi dan batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus pokok mencakup suku tetap dengan pembagi 2L, koefisien kosinus dan sinus dengan pembagi L, serta batas integral selebar satu periode. Syarat pemakaiannya adalah selang selebar periode dengan argumen yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketiga rumus, tandai pembaginya, lalu periksa kesesuaiannya dengan periode fungsi yang ditangani.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada periode 2L rumusnya memakai argumen nπx/L. Latihan: sesuaikan rumus untuk fungsi berperiode 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk setengah periode secara terpisah; bentuk itu dirujuk ke Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3, Bab 4, dan Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §6.1 deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembagi 2π dan 2L sehingga rumusnya tidak konsisten dengan periode yang dipakai.</p>

  </details>

  <details>
  <summary><h3>C. Hal yang wajib diperiksa sebelum menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar pemeriksaan sebelum perhitungan koefisien dimulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode dan selang</li>
    <li>Paritas fungsi</li>
    <li>Titik loncatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pemeriksaan memuat periode, paritas, dan titik loncatan. Ketiganya menentukan bentuk deret, koefisien yang dapat dilewati, dan nilai yang dicapai deret di titik istimewa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga hal itu, catat hasilnya, lalu mulai perhitungan dengan bentuk deret yang sudah dipastikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi ganjil berperiode 2π dengan satu loncatan per periode memerlukan pemeriksaan ketiga hal itu. Latihan: susun daftar untuk satu fungsi pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; urutan tiga pemeriksaan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 sampai Bab 8. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, ringkasan rumus koefisien dan nilai di titik loncatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan titik loncatan lalu memakai nilai deret di titik itu sebagai nilai fungsi.</p>

  </details>

  <details>
  <summary><h3>D. Kesetaraan bentuk trigonometri dan kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kedua bentuk deret menghasilkan gelombang yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Euler</li>
    <li>Hubungan koefisien</li>
    <li>Pemeriksaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk deret menggambarkan gelombang yang sama karena dihubungkan rumus Euler. Pemeriksaan sederhana dapat dilakukan dengan mengambil bagian imajiner deret kompleks dan membandingkannya dengan deret sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua bentuk, hubungkan koefisiennya, lalu periksa nilainya di satu titik yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian imajiner deret kompleks gelombang persegi sama dengan deret sinusnya. Latihan: periksa kesetaraan itu untuk fungsi x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian kesetaraan secara umum; pemeriksaan pada contoh dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 18 dan menutup tinjauan rumus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 ringkasan pendekatan fungsi lewat deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan bagian nyata kedua bentuk lalu menyimpulkan keduanya tidak setara.</p>

  </details>

  <details>
  <summary><h3>E. Peta kesulitan soal deret Fourier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan tingkat kesulitan soal dari ciri fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi mulus</li>
    <li>Fungsi berloncatan</li>
    <li>Fungsi berganti rumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan fungsi mulus dan simetris paling mudah karena banyak koefisien lenyap. Fungsi berloncatan menambah kebutuhan pemeriksaan titik istimewa, sedangkan fungsi berganti rumus menuntut pemecahan integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga ciri itu, perkirakan pekerjaan yang diperlukan, lalu siapkan pemeriksaan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi berganti rumus pada dua selang menuntut dua integral untuk setiap koefisien. Latihan: perkirakan kesulitan satu soal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi skala kesulitan yang baku; perkiraan didasarkan pada ciri fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke latihan lintas topik Bab 20. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, ringkasan bentuk trigonometri dan kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua soal deret Fourier sama panjangnya sehingga perencanaan waktu meleset.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Aplikasi Lintas Topik: Transformasi dan Identitas Fourier</h2></summary>

<p><strong>Batas bab:</strong> Latihan dibatasi pada identitas yang muncul dari titik tertentu dan dari identitas Parseval. Pembahasan transformasi Fourier sebagai alat lanjut tidak dilakukan.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Fourier untuk memperoleh identitas bilangan dan memeriksa kesetaraan nilai, sekaligus melatih peralihan antara bentuk trigonometri dan bentuk kompleks.</p>

  <details>
  <summary><h3>A. Identitas dari nilai deret di satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh identitas bilangan dengan memasukkan satu nilai ke dalam deret Fourier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan titik</li>
    <li>Deret bilangan</li>
    <li>Penyelesaian identitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memasukkan satu nilai x ke dalam deret yang sudah diketahui memberi deret bilangan. Bila nilai fungsi di titik itu diketahui, deret bilangan tersebut dapat dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik yang nilainya mudah dihitung, masukkan ke deret, lalu samakan dengan nilai fungsi di titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan x = 0 pada deret x² memberi π²/3 − 4 + 1 − 4/9 + … = 0. Latihan: masukkan x = π pada deret yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik terbaik; titik yang dipakai dijelaskan pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan nilai deret Bab 6 dan Bab 13 dalam bentuk latihan identitas. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan pemakaian nilai deret di titik tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik loncatan lalu memakai nilai fungsi, bukan rata-rata dua sisinya.</p>

  </details>

  <details>
  <summary><h3>B. Identitas dari Parseval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh identitas jumlah kuadrat lewat Parseval.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi rata-rata</li>
    <li>Kuadrat koefisien</li>
    <li>Penyelesaian deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parseval menyamakan energi rata-rata fungsi dengan jumlah kuadrat koefisiennya. Dengan koefisien yang sudah diketahui, persamaan itu memberi jumlah deret kuadrat kebalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi rata-rata, susun persamaan Parseval, lalu selesaikan deret yang dicari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelombang persegi memberi 1 + 1/9 + 1/25 + … = π²/8. Latihan: pakai fungsi x untuk memperoleh identitas lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan deret bilangan secara terpisah; hasilnya dipakai langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Parseval Bab 10 dan menjadi latihan identitas kedua. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal penerapan identitas deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor seperdua sehingga deret yang diperoleh bernilai dua kali terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Latihan peralihan ke bentuk kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah deret trigonometri ke bentuk kompleks dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Euler</li>
    <li>Penggabungan suku</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peralihan dilakukan dengan mengganti kosinus dan sinus menurut rumus Euler, lalu menggabungkan suku berindeks positif dan negatif. Pemeriksaan dilakukan dengan mengambil bagian nyata atau imajiner hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti fungsi trigonometri, gabungkan suku, tulis penjumlahan atas seluruh indeks, lalu periksa satu nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret sinus gelombang persegi berpadanan dengan koefisien −i/(nπ) pada indeks ganjil. Latihan: ubah deret kosinus fungsi x² ke bentuk kompleks.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perhitungan kompleks yang panjang; contoh dipilih dari deret sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk kompleks Bab 18 dalam bentuk latihan. Sumber: MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal identitas bilangan dari deret Fourier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan suku tanpa memasangkan indeks negatifnya sehingga deretnya tidak setara.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan dua cara memperoleh nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai yang diperoleh dari deret dan dari rumus tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai dari deret</li>
    <li>Nilai dari rumus</li>
    <li>Kesimpulan kesetaraan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai yang diperoleh dari deret terpotong dibandingkan dengan nilai dari rumus tertutup. Kesesuaian keduanya menandakan deret dan koefisiennya sudah benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai dari kedua cara, bandingkan selisihnya, lalu simpulkan kesetaraannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret x dengan tiga suku di x = 1 memberi 0,8677 sedangkan nilai fungsinya 1. Latihan: hitung dengan lima suku dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan ambang kesesuaian; besarnya selisih dipakai sebagai penilaian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan silang. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 latihan pemeriksaan identitas lewat deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan deret terpotong dengan nilai fungsi di titik loncatan sehingga selisihnya selalu besar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret dari grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret dari grafik fungsi tanpa rumus tertulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan grafik</li>
    <li>Penentuan rumus bagian</li>
    <li>Perhitungan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik dibaca untuk menentukan rumus pada tiap bagian selang, lalu paritas dan titik loncatannya dicatat. Setelah itu koefisien dihitung seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca grafik, tulis rumus tiap bagian, periksa paritas, lalu hitung koefisiennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik berbentuk segitiga pada 0 sampai π memberi deret kosinus dengan penurunan 1/n². Latihan: susun deret untuk grafik berbentuk trapesium.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik hasil pengukuran berderau; grafik dianggap berasal dari fungsi pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan menyambung ke studi kasus Bab 21. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan pemakaian nilai deret di titik tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca grafik pada satu bagian saja lalu memakai rumusnya untuk seluruh selang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Menganalisis Sinyal Periodik dengan Deret Fourier</h2></summary>

<p><strong>Batas bab:</strong> Studi kasus dibatasi pada satu sinyal kotak simetris. Pola pengerjaannya dapat dipindahkan ke sinyal lain, tetapi tidak dibahas sebagai algoritme umum.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu analisis lengkap: dari pembacaan sinyal berbentuk kotak, perhitungan koefisien, sampai penentuan jumlah suku yang memadai untuk pengamatan tertentu.</p>

  <details>
  <summary><h3>A. Membaca sinyal dan menetapkan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah keterangan sinyal menjadi fungsi periodik yang siap diolah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi dan lebar pulsa</li>
    <li>Periode</li>
    <li>Penulisan fungsi bagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal kotak digambarkan oleh tinggi pulsa dan lebar pulsanya, sedangkan periodenya menentukan panjang satu gelombang penuh. Kedua keterangan itu menjadi rumus fungsi bagian pada satu periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca keterangan sinyal, tulis tinggi dan lebar pulsanya, tentukan periode, lalu susun rumus fungsi bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pulsa bernilai 2 selebar setengah periode memberi fungsi bagian bernilai 2 dan 0. Latihan: susun model untuk sinyal dengan pulsa selebar seperempat periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sinyal dengan pulsa bergeser; pulsa dianggap mulai di titik nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aplikasi Bab 16 dan membuka studi kasus. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh analisis sinyal berkotak dan pengaruh jumlah suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan periode dari lebar pulsa sehingga panjang gelombang penuhnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa simetri dan memilih bentuk deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk deret berdasarkan simetri sinyal yang dimodelkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri terhadap sumbu tegak</li>
    <li>Simetri terhadap titik asal</li>
    <li>Bentuk deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal kotak yang pulsanya simetris terhadap sumbu tegak bersifat genap sehingga deretnya hanya memuat kosinus. Bila pulsanya digeser menjadi ganjil, deretnya hanya memuat sinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simetri model, tentukan bentuk deret, lalu hitung hanya koefisien yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa simetris selebar setengah periode memberi suku tetap 1 dan koefisien kosinus yang lenyap untuk indeks genap. Latihan: tentukan bentuk deret untuk pulsa yang digeser.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sinyal dengan simetri sebagian; simetri dianggap menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan Bab 5 serta menjadi keputusan bentuk. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 studi kasus gelombang periodik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih deret sinus untuk sinyal genap sehingga suku tetapnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung koefisien sinyal kotak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien deret sinyal kotak secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku tetap</li>
    <li>Koefisien kosinus</li>
    <li>Indeks yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal kotak genap dengan pulsa selebar setengah periode memiliki suku tetap 1 dan koefisien kosinus 2 sin(nπ/2)/(nπ). Koefisien itu lenyap untuk indeks genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku tetap, hitung koefisien kosinus, periksa indeks genap, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koefisien pertamanya 2/π dan ketiganya −2/(3π). Latihan: hitung koefisien kelima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sinyal dengan pulsa tidak simetris; contoh diambil dari pulsa simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan kasus. Sumber: Paul's Online Math Notes, *Differential Equations — Fourier Series*, contoh penyelesaian lengkap satu gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus koefisien sinus untuk sinyal genap sehingga hasilnya nol di semua indeks.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan jumlah suku untuk pengamatan tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah suku yang memadai untuk pengamatan di titik tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak dari loncatan</li>
    <li>Amplitudo harmonik</li>
    <li>Ketelitian yang diminta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah suku ditentukan dari jarak titik pengamatan ke loncatan dan dari ketelitian yang diminta. Makin dekat titik ke loncatan, makin banyak suku yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jarak titik ke loncatan, periksa amplitudo harmonik berikutnya, lalu tetapkan jumlah suku yang memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan di titik tengah pulsa cukup dengan lima suku, sedangkan di dekat loncatan diperlukan lebih dari lima puluh suku. Latihan: tentukan jumlah suku untuk jarak seperdelapan periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan rumus jumlah suku; penetapan dilakukan lewat pemeriksaan beberapa nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan Bab 11 serta menjadi keputusan praktis. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 pola penyelesaian masalah pendekatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah suku yang sama untuk semua titik pengamatan tanpa memeriksa jaraknya ke loncatan.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil analisis sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil analisis dalam bahasa sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik dominan</li>
    <li>Pengaruh lebar pulsa</li>
    <li>Kesimpulan analisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik dominan menentukan bentuk dasar sinyal, sedangkan lebar pulsa menentukan seberapa cepat amplitudo harmonik menurun. Kedua hal itu dipakai menyimpulkan gejala sinyal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan amplitudo, hubungkan dengan lebar pulsa, lalu tulis kesimpulan analisisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa selebar setengah periode memberi harmonik ganjil dominan, sedangkan pulsa sempit memberi penurunan yang lebih lambat. Latihan: tafsirkan sinyal dengan pulsa seperempat periode.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengaruh fase; tafsiran dibatasi pada amplitudo.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan D serta menjadi penutup kasus. Sumber: MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh analisis sinyal berkotak dan pengaruh jumlah suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gejala hanya dari satu harmonik tanpa memeriksa kehadiran harmonik lain.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun laporan analisis singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan analisis sinyal beserta batas keberlakuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model sinyal</li>
    <li>Bentuk deret</li>
    <li>Batas keberlakuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis memuat model sinyal, bentuk deret yang dipilih, koefisien utama, dan batas keberlakuan hasil di dekat loncatan. Laporan itu memudahkan pemeriksaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis model, bentuk deret, koefisien utama, lalu sebutkan batas keberlakuan dan pemeriksaan yang dilakukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan sinyal kotak mencantumkan suku tetap 1 dan koefisien 2/π, −2/(3π), serta catatan lonjakan di dekat titik ganti. Latihan: susun laporan untuk satu sinyal pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyediakan format baku; urutan empat bagian itu dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan seluruh rangkaian Buku 34. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 studi kasus gelombang periodik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan deret tanpa menyebut batas keberlakuannya di dekat loncatan.</p>

  </details>

</details>
