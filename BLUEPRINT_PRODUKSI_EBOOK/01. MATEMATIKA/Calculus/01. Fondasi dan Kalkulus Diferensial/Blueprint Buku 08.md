<h1>Aproksimasi Linear dan Teorema Nilai Rata-Rata: Galat, Ketaksamaan, dan Konsekuensi Turunan</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun hampiran linear, diferensial, pembatasan galat, dan teorema nilai rata-rata beserta konsekuensinya. Aturan diferensiasi beserta notasinya menjadi milik Buku 04, analisis bentuk kurva menjadi milik Buku 06, teknik implisit dan invers menjadi milik Buku 07, sedangkan teorema Taylor beserta bentuk sisa serta operasi deret menjadi milik Buku 31 dan Buku 32. Bukti formal epsilon-delta atas semua teorema di sini tidak dituntut dan menjadi bahan Buku 39.</p>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aproksimasi Linear dan Teorema Nilai Rata-Rata” menguraikan 19 bab berikut: Bab 1 Pengantar Aproksimasi dan Pengukuran Galat; Bab 2 Aproksimasi Linear dan Diferensial; Bab 3 Ketaksamaan Nilai Mutlak dan Pembatasan Galat; Bab 4 Selisih Pangkat dan Galat Orde Tinggi; Bab 5 Teorema Rolle; Bab 6 Teorema Nilai Rata-Rata Klasik; Bab 7 Ketaksamaan Dasar dari Teorema Nilai Rata-Rata; Bab 8 Membuktikan Ketaksamaan dan Kemonotonan dengan MVT; Bab 9 Teorema Nilai Rata-Rata Cauchy; Bab 10 Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton; Bab 11 Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya; Bab 12 Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri; Bab 13 Estimasi Nilai Akar Persamaan Nonlinear; Bab 14 Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata; Bab 15 Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi; Bab 16 Keterbatasan Aproksimasi Linear dan Titik Gagalnya; Bab 17 Kesalahan Umum Penulisan Galat dan Notasi Diferensial; Bab 18 Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata; Bab 19 Studi Kasus: Memilih Aproksimasi yang Tepat. Kesembilan belas bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, kekontinuan, dan nilai mutlak.</p>

<details>
<summary><h2>Bab 1: Pengantar Aproksimasi dan Pengukuran Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan galat absolut, galat relatif, dan toleransi hitung sebagai dasar menilai kualitas sebuah pendekatan. Pembedaan itu penting karena angka yang tampak kecil dapat berarti sangat besar ketika nilainya sendiri kecil, dan sebaliknya.</p>

  <details>
  <summary><h3>A. Galat absolut dan galat relatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat absolut dan galat relatif sebuah pendekatan, lalu menjelaskan kapan masing-masing ukuran dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi galat absolut sebagai selisih nilai hampiran dan nilai acuan</li>
    <li>Definisi galat relatif sebagai galat absolut dibagi nilai acuan</li>
    <li>Contoh pendekatan π ≈ 3,14 dibandingkan nilai acuan 3,14159</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat absolut adalah besar selisih antara nilai hampiran dan nilai acuan, ditulis |hampiran − acuan|. Galat relatif adalah galat absolut dibagi nilai acuan, sehingga menyatakan besar kesalahan dalam perbandingan terhadap nilainya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai acuan, lalu hitung selisihnya untuk memperoleh galat absolut, kemudian bagi dengan nilai acuan untuk memperoleh galat relatif, misalnya π ≈ 3,14 memberi galat absolut 0,00159 dan galat relatif 0,000507.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendekatan π ≈ 3,14 mempunyai galat relatif sekitar 5,07 × 10⁻⁴, sedangkan pendekatan 22/7 mempunyai galat relatif sekitar 4,03 × 10⁻⁴. Latihan: hitung kedua galat untuk pendekatan √2 ≈ 1,414.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai kedua ukuran galat itu; ukuran lain seperti galat baku tidak dibahas karena termasuk wilayah statistika dan tidak dipakai pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 galat absolut dan galat relatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas pendekatan hanya dari galat absolut, sehingga pendekatan untuk bilangan kecil dianggap lebih buruk padahal galat relatifnya sama.</p>

  </details>

  <details>
  <summary><h3>B. Toleransi hitung dan kriteria berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan toleransi hitung sebuah pekerjaan pendekatan, lalu memakainya sebagai kriteria berhenti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi sebagai batas galat yang masih dapat diterima</li>
    <li>Kriteria berhenti: pengulangan dihentikan ketika galat di bawah toleransi</li>
    <li>Contoh penetapan toleransi 0,001 pada penaksiran sebuah akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi hitung adalah batas galat terbesar yang masih dianggap memadai untuk keperluan tertentu. Toleransi itu menjadi kriteria berhenti, yaitu patokan kapan pekerjaan pendekatan dinyatakan cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan keperluan ketelitiannya, lalu pilih toleransi yang sesuai, kemudian hentikan pekerjaan ketika galat sudah di bawah toleransi itu, misalnya toleransi 0,001 pada penaksiran akar berarti empat angka di belakang koma sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penaksiran √2 dengan toleransi 0,001 cukup berhenti pada 1,414, sedangkan toleransi 0,00001 menuntut 1,41421. Latihan: tentukan banyak angka yang diperlukan untuk toleransi 10⁻⁶ pada ln 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan toleransi berdasarkan analisis galat yang rumit; pemilihan itu diserahkan pada keperluan pemakainya dan tidak dinilai di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta Bab 14. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 toleransi dan kriteria berhenti.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih toleransi lebih kecil daripada ketelitian alat yang dipakai, sehingga pekerjaan tidak pernah mencapai kriteria berhentinya.</p>

  </details>

  <details>
  <summary><h3>C. Tiga sumber galat dalam hitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tiga sumber galat, yaitu pemodelan, pemotongan, dan pembulatan, lalu menunjukkan mana yang dapat dikendalikan pada pekerjaan tangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pemodelan yang berasal dari penyederhanaan gejala</li>
    <li>Galat pemotongan yang berasal dari pemakaian rumus terpotong</li>
    <li>Galat pembulatan yang berasal dari keterbatasan angka yang disimpan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemodelan muncul karena gejala sebenarnya disederhanakan menjadi rumus. Galat pemotongan muncul karena rumus yang dipakai hanya sebagian, dan galat pembulatan muncul karena bilangan disimpan dengan jumlah angka terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai tahap pekerjaan yang menghasilkan galat, lalu klasifikasikan sumbernya, kemudian tentukan mana yang dapat diperkecil dengan usaha wajar, misalnya toleransi ketat mengurangi galat pemotongan tetapi tidak mengurangi galat pemodelan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendekatan √(1 + x) ≈ 1 + x/2 pada x = 0,1 mengandung galat pemotongan dari suku x² dan galat pembulatan dari penulisan 0,1 itu sendiri. Latihan: sebutkan sumber galat pada penaksiran volume tabung dengan jari-jari yang diukur secara kasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada klasifikasi; penghitungan galat pemotongan secara rinci dibahas pada Bab 4 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi kerangka seluruh buku ini. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 sumber galat pada hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pembulatan atas galat yang sebenarnya berasal dari pemotongan rumus, sehingga usahanya diarahkan ke tempat yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Membaca notasi galat dan tanda hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca notasi E(x), O(x²), dan tanda ± pada penulisan galat, lalu memakainya tanpa menyalahartikan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan galat sebagai E(x) beserta arti tanda mutlaknya</li>
    <li>Penulisan orde galat sebagai O(x²) dan artinya</li>
    <li>Contoh penulisan galat hampiran √(1 + x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi galat adalah cara menuliskan besar dan laju penyusutan galat. E(x) menyatakan besar galat itu sendiri, sedangkan O(x²) menyatakan bahwa galat menyusut secepat x² ketika x menuju nol, tanpa menyebut tetapan pengalinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis bentuk hampirannya, lalu hitung selisih terhadap nilai sebenarnya, kemudian nyatakan selisih itu dengan notasi yang sesuai, misalnya √(1 + x) = 1 + x/2 + E(x) dengan E(x) berorde x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 0,1 hampiran 1 + x/2 memberi 1,05 sedangkan nilai sebenarnya 1,04881, sehingga galatnya sekitar 0,00119 yang berorde x². Latihan: tuliskan galat hampiran (1 + x)³ ≈ 1 + 3x beserta ordernya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut definisi formal notasi O; pengertiannya dipakai sebatas menyatakan laju penyusutan galat, dan definisi formalnya menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi bahan Bab 4. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 notasi orde galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca O(x²) sebagai galat yang besarnya tepat x², padahal notasi itu hanya menyatakan laju, bukan besaran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran yang lebih buruk daripada tebakan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika hampiran resmi memberi hasil lebih buruk daripada tebakan sederhana, lalu menjelaskan penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh hampiran linear yang gagal karena titik sentuh terlalu jauh dari titik hitung</li>
    <li>Contoh tebakan sederhana yang kebetulan lebih dekat</li>
    <li>Kesimpulan bahwa kualitas hampiran bergantung pada jarak, bukan pada kerumitan rumusnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran yang lebih buruk adalah keadaan ketika rumus hampiran memberi galat lebih besar daripada tebakan kasar. Penyebabnya jarak titik hitung ke titik sentuh yang terlalu jauh, sehingga suku orde tinggi tidak lagi kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat hampiran, lalu bandingkan dengan tebakan sederhana, kemudian periksa jarak titik hitung ke titik sentuh, misalnya √(1 + x) ≈ 1 + x/2 menjadi buruk ketika x besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran √(9 + 1) ≈ 3 + 1/6 = 3,167 memberi galat 0,005, sedangkan tebakan 3,2 justru lebih jauh; namun hampiran √(9 + 6) ≈ 3 + 1 = 4 memberi galat 0,128 sehingga tebakan sederhana dapat lebih baik. Latihan: bandingkan hampiran √(16 + 4) dengan tebakan 4,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu contoh pembanding; analisis radius pemakaian hampiran secara rinci dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menjadi peringatan bagi seluruh buku ini. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 batas keberlakuan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran linear untuk selisih besar tanpa memeriksa galatnya, sehingga hasilnya lebih buruk daripada tebakan kasar.</p>

  </details>

</details>
