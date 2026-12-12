<h1>Aproksimasi Linear dan Teorema Nilai Rata-Rata: Galat, Ketaksamaan, dan Konsekuensi Turunan</h1>

<p><strong>Catatan:</strong> Batas: buku ini membangun hampiran linear, diferensial, pembatasan galat, dan teorema nilai rata-rata beserta konsekuensinya. Aturan diferensiasi beserta notasinya menjadi milik Buku 04, analisis bentuk kurva menjadi milik Buku 06, teknik implisit dan invers menjadi milik Buku 07, sedangkan teorema Taylor beserta bentuk sisa serta operasi deret menjadi milik Buku 31 dan Buku 32. Bukti formal epsilon-delta atas semua teorema di sini tidak dituntut dan menjadi bahan Buku 39.</p>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aproksimasi Linear dan Teorema Nilai Rata-Rata” menguraikan 19 bab berikut: Bab 1 Pengantar Aproksimasi dan Pengukuran Galat; Bab 2 Aproksimasi Linear dan Diferensial; Bab 3 Ketaksamaan Nilai Mutlak dan Pembatasan Galat; Bab 4 Selisih Pangkat dan Galat Orde Tinggi; Bab 5 Teorema Rolle; Bab 6 Teorema Nilai Rata-Rata Klasik; Bab 7 Ketaksamaan Dasar dari Teorema Nilai Rata-Rata; Bab 8 Membuktikan Ketaksamaan dan Kemonotonan dengan MVT; Bab 9 Teorema Nilai Rata-Rata Cauchy; Bab 10 Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton; Bab 11 Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya; Bab 12 Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri; Bab 13 Estimasi Nilai Akar Persamaan Nonlinear; Bab 14 Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata; Bab 15 Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi; Bab 16 Keterbatasan Aproksimasi Linear dan Titik Gagalnya; Bab 17 Kesalahan Umum Penulisan Galat dan Notasi Diferensial; Bab 18 Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata; Bab 19 Studi Kasus: Memilih Aproksimasi yang Tepat. Kesembilan belas bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 05 Aplikasi Turunan dalam Optimasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu grafik, limit, kekontinuan, dan nilai mutlak.</p>

<details>
<summary><h2>Bab 1: Pengantar Aproksimasi dan Pengukuran Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan galat absolut, galat relatif, dan toleransi hitung sebagai dasar menilai kualitas sebuah pendekatan. Pembedaan itu penting karena angka yang tampak kecil dapat berarti sangat besar ketika nilainya sendiri kecil, dan sebaliknya.</p>

  <details>
  <summary><h3>A. Galat absolut dan galat relatif</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji galat absolut dan galat relatif dengan batas syarat dan verifikasi numerik.</p>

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
  <p>Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat absolut dan galat relatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas pendekatan hanya dari galat absolut, sehingga pendekatan untuk bilangan kecil dianggap lebih buruk padahal galat relatifnya sama.</p>

  </details>

  <details>
  <summary><h3>B. Toleransi hitung dan kriteria berhenti</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji toleransi hitung dan kriteria berhenti dengan batas syarat dan verifikasi numerik.</p>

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
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta Bab 14. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 toleransi dan kriteria berhenti.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih toleransi lebih kecil daripada ketelitian alat yang dipakai, sehingga pekerjaan tidak pernah mencapai kriteria berhentinya.</p>

  </details>

  <details>
  <summary><h3>C. Tiga sumber galat dalam hitungan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji tiga sumber galat dalam hitungan dengan batas syarat dan verifikasi numerik.</p>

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
  <p>Subbab ini memakai Subbab A dan B dan menjadi kerangka seluruh buku ini. Sumber: Strang dan Herman,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan dan aritmetika komputer.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 sumber galat pada hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pembulatan atas galat yang sebenarnya berasal dari pemotongan rumus, sehingga usahanya diarahkan ke tempat yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Membaca notasi galat dan tanda hampiran</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca notasi galat dan tanda hampiran dengan batas syarat dan verifikasi numerik.</p>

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
  <p>Subbab ini memakai Subbab A sampai C dan menjadi bahan Bab 4. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 notasi orde galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca O(x²) sebagai galat yang besarnya tepat x², padahal notasi itu hanya menyatakan laju, bukan besaran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran yang lebih buruk daripada tebakan sederhana</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: hampiran yang lebih buruk daripada tebakan sederhana dengan batas syarat dan verifikasi numerik.</p>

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
  <p>Subbab ini menutup Bab 1 dan menjadi peringatan bagi seluruh buku ini. Sumber: Strang dan Herman,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan dan aritmetika komputer.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 batas keberlakuan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran linear untuk selisih besar tanpa memeriksa galatnya, sehingga hasilnya lebih buruk daripada tebakan kasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aproksimasi Linear dan Diferensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pendekatan f(x) di sekitar titik sentuh serta menafsirkan diferensial sebagai perubahan kecil nilai fungsi. Batasnya jelas: pembangunan hanya sejauh teorema nilai rata-rata orde satu, tanpa deret umum yang menjadi milik buku lanjutan.</p>

  <details>
  <summary><h3>A. Garis singgung sebagai hampiran terbaik di sekitar titik sentuh</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji garis singgung sebagai hampiran terbaik di sekitar titik sentuh dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hampiran linear sebuah fungsi di titik sentuh, lalu menjelaskan mengapa garis singgung dipakai sebagai pengganti kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk hampiran f(x) ≈ f(a) + f′(a)(x − a)</li>
    <li>Sifat hampiran: nilai dan kemiringannya sama dengan kurva di titik sentuh</li>
    <li>Contoh √(1 + x) ≈ 1 + x/2 di titik sentuh x = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran linear adalah hampiran yang memakai garis singgung di titik sentuh a, yaitu L(x) = f(a) + f′(a)(x − a). Disebut terbaik karena di titik sentuh nilai dan kemiringannya sama dengan fungsi aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik sentuh a yang dekat dengan titik hitung, lalu hitung f(a) dan f′(a), kemudian susun L(x), misalnya √(1 + x) di a = 0 memberi L(x) = 1 + x/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(4,1) dihampiri dengan mengambil a = 4 sehingga L(x) = 2 + (x − 4)/4 dan L(4,1) = 2,025, sedangkan nilai sebenarnya 2,02485. Latihan: hampiri √(9,2) dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai hampiran orde satu; hampiran kuadrat dan kubik menjadi isi Bab 11, dan deret umum beserta sisanya menjadi milik Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai garis singgung Buku 04 Bab 4 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik sentuh yang jauh dari titik hitung, sehingga selisihnya besar dan hampirannya tidak lagi memadai.</p>

  </details>

  <details>
  <summary><h3>B. Diferensial sebagai perubahan kecil nilai fungsi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji diferensial sebagai perubahan kecil nilai fungsi dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan diferensial dx dan dy, lalu menafsirkan dy sebagai taksiran perubahan nilai fungsi ketika masukan berubah sedikit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi diferensial: dy = f′(x) dx</li>
    <li>Pembedaan dy (taksiran perubahan) dari Δy (perubahan sebenarnya)</li>
    <li>Contoh y = x² di x = 3 dengan dx = 0,02</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial adalah perubahan kecil pada peubah, ditulis dx, beserta perubahan kecil yang bersesuaian pada fungsi, ditulis dy = f′(x) dx. Nilai dy adalah taksiran bagi perubahan sebenarnya Δy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan f′, lalu kalikan dengan dx yang diberikan, kemudian bandingkan hasilnya dengan perubahan sebenarnya, misalnya y = x² di x = 3 dengan dx = 0,02 memberi dy = 6 · 0,02 = 0,12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² dari x = 3 ke x = 3,02 diperoleh Δy = 0,1204 sedangkan dy = 0,12, sehingga selisihnya 0,0004 yang berorde dx². Latihan: hitung dy untuk y = x³ di x = 2 dengan dx = 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial sebagai bentuk dalam integral; pemakaiannya di sini hanya sebagai taksiran perubahan, dan penerapan pada integral menjadi bahan buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan Subbab C sampai E. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 diferensial dan taksiran perubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dy dengan Δy, sehingga galat hampirannya tidak pernah diperhitungkan.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran perubahan dan penerapannya pada pengukuran</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji hampiran perubahan dan penerapannya pada pengukuran dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai diferensial untuk menaksir perubahan besaran turunan ketika besaran ukurnya berubah sedikit, lalu menyatakan hasilnya dengan satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan dy = f′(x) dx pada besaran geometri</li>
    <li>Penyebutan satuan hasil dan artinya dalam pengukuran</li>
    <li>Contoh perubahan isi kubus ketika sisinya bertambah 0,02 cm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran perubahan adalah pemakaian diferensial untuk menaksir besar perubahan satu besaran ketika besaran lain berubah sedikit. Hasilnya selalu disertai satuan besaran yang ditaksir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis besaran sebagai fungsi besaran ukur, lalu turunkan, kemudian kalikan dengan perubahan kecilnya, misalnya isi kubus V = s³ memberi dV = 3s² ds.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kubus bersisi 5 cm yang sisinya bertambah 0,02 cm menambah isinya sekitar 3 · 25 · 0,02 = 1,5 cm³. Latihan: taksir tambahan luas lingkaran berjari-jari 10 cm bila jari-jarinya bertambah 0,05 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian pengukuran secara statistika; yang dipakai hanya satu nilai perubahan kecil seperti pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi contoh penerapan Bab 14. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 taksiran perubahan dengan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa satuan, sehingga angkanya tidak dapat dibaca sebagai perubahan besaran nyata.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hampiran melalui nilai galat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pemeriksaan hampiran melalui nilai galat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kualitas hampiran linear dengan menghitung galatnya pada beberapa titik, lalu menjelaskan pola penyusutan galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan galat hampiran pada beberapa selisih</li>
    <li>Pola penyusutan galat yang sebanding dengan kuadrat selisih</li>
    <li>Contoh pemeriksaan √(1 + x) pada x = 0,1 dan x = 0,01</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan hampiran adalah kegiatan menghitung galat hampiran linear pada beberapa titik untuk melihat polanya. Galat itu menyusut secepat kuadrat selisih, sehingga selisih yang diperkecil sepuluh kali memperkecil galat sekitar seratus kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai hampiran dan nilai sebenarnya, lalu hitung selisihnya, kemudian bandingkan selisih itu dengan kuadrat jarak titiknya, misalnya √(1 + 0,01) memberi galat sekitar 1,25 × 10⁻⁵.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat hampiran √(1 + x) pada x = 0,1 sekitar 1,19 × 10⁻³, dan pada x = 0,01 sekitar 1,25 × 10⁻⁵, yaitu menyusut sekitar seratus kali. Latihan: periksa pola galat hampiran (1 + x)^{1/3} pada x = 0,1 dan x = 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menunjukkan pola galat melalui hitungan; jaminan formal atas pola itu memakai teorema nilai rata-rata pada Bab 7 dan bentuk sisa Taylor pada Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 4 serta Bab 3. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 pemeriksaan galat hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran salah karena galatnya tidak nol, padahal setiap hampiran mempunyai galat dan yang dinilai adalah besarnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran linear di titik dengan kemiringan nol</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: hampiran linear di titik dengan kemiringan nol dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa hampiran linear di titik dengan kemiringan nol tetap sah, lalu menjelaskan mengapa hampirannya hanya memberi nilai tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = x² di titik sentuh 0 yang memberi L(x) = 0</li>
    <li>Alasan hampiran tetap sah: nilai dan kemiringan sama di titik sentuh</li>
    <li>Kesimpulan bahwa yang gagal adalah ketelitiannya, bukan keabsahannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran di titik dengan kemiringan nol adalah hampiran yang garis singgungnya mendatar. Bentuknya menjadi tetapan, sehingga perkiraan perubahan nilainya nol walaupun fungsi sebenarnya berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f′(a), lalu periksa apakah nilainya nol, kemudian susun hampirannya sebagai tetapan, misalnya x² di a = 0 memberi L(x) = 0 dan galat x² pada jarak x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran x² di sekitar 0 memberi L(0,1) = 0 sedangkan nilai sebenarnya 0,01, sehingga galatnya 0,01; hampiran tetap sah tetapi tidak teliti. Latihan: susun hampiran x³ di sekitar 0 dan hitung galatnya di x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu keadaan; kegagalan yang berasal dari jarak yang terlalu jauh dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi peringatan agar ketelitian tidak disamakan dengan keabsahan. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 hampiran di titik stasioner.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran tidak sah karena kemiringannya nol, padahal yang kurang hanyalah ketelitiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Ketaksamaan Nilai Mutlak dan Pembatasan Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai ketaksamaan nilai mutlak untuk membatasi besar galat aproksimasi linear pada selang di sekitar titik sentuh. Hasilnya bukan angka galat yang tepat, melainkan batas aman yang tidak akan dilampaui, dan batas semacam itulah yang dibutuhkan dalam pekerjaan terapan.</p>

  <details>
  <summary><h3>A. Ketaksamaan nilai mutlak yang dipakai berulang</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji ketaksamaan nilai mutlak yang dipakai berulang dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketaksamaan segitiga dan sifat nilai mutlak untuk menyusun batas atas suatu ungkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan segitiga |a + b| ≤ |a| + |b|</li>
    <li>Sifat |a b| = |a| |b| dan |a/b| = |a|/|b|</li>
    <li>Contoh penyusunan batas atas |x² − 1| pada selang [0; 0,1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan segitiga menyatakan bahwa nilai mutlak jumlah tidak melebihi jumlah nilai mutlak. Sifat lain memungkinkan nilai mutlak dipindahkan ke setiap faktor secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan ungkapan menjadi suku-suku, lalu batasi setiap suku dengan nilai terbesarnya pada selang, kemudian jumlahkan batasnya, misalnya |x² − 1| ≤ |x|² + 1 ≤ 1,01 pada |x| ≤ 0,1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang |x| ≤ 0,1 diperoleh |3x² + 2x| ≤ 3(0,01) + 2(0,1) = 0,23. Latihan: batasi |x³ − 2x| pada selang |x| ≤ 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian ketaksamaan segitiga; sifat itu dipakai sebagai alat, dan pembuktiannya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §1.2 ketaksamaan nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatasi setiap suku dengan nilai terbesar pada titik ujung yang berbeda, sehingga batas yang diperoleh terlalu ketat dan tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat hampiran linear pada satu selang</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji batas galat hampiran linear pada satu selang dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas atas galat hampiran linear pada sebuah selang dengan memakai batas turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk batas galat: |E(x)| ≤ (M/2)(x − a)² dengan M batas |f″|</li>
    <li>Penetapan M pada selang yang dibahas</li>
    <li>Contoh batas galat √(1 + x) pada selang |x| ≤ 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat hampiran linear adalah batas atas bagi selisih fungsi dan garis singgungnya. Bentuknya memuat batas turunan kedua M, sehingga batas itu bergantung pada kelengkungan fungsi di selang yang dibahas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f″, lalu tentukan batas M = maks |f″| pada selang, kemudian susun batas galatnya, misalnya √(1 + x) mempunyai |f″| ≤ 1/4 pada |x| ≤ 0,1 sehingga batas galatnya 0,00125.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada selang |x| ≤ 0,1 batas galat √(1 + x) sekitar 1,25 × 10⁻³, dan galat sebenarnya pada x = 0,1 sekitar 1,19 × 10⁻³ sehingga batas itu memang aman. Latihan: batasi galat hampiran (1 + x)^{1/3} pada selang |x| ≤ 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai batas turunan kedua sebagai jalan pintas; justifikasinya berasal dari teorema nilai rata-rata umum yang dibahas pada Bab 11 dan bentuk sisa Taylor pada Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi hasil utama bab ini. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 batas galat hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai turunan kedua di titik sentuh saja sebagai M, padahal M harus batas pada seluruh selang yang dibahas.</p>

  </details>

  <details>
  <summary><h3>C. Memilih titik sentuh yang memperkecil batas galat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji memilih titik sentuh yang memperkecil batas galat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan batas galat beberapa titik sentuh, lalu memilih titik sentuh yang memberi batas terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh jarak titik sentuh terhadap besar batas galat</li>
    <li>Pemilihan titik sentuh di antara bilangan yang mudah dihitung</li>
    <li>Contoh hampiran √10 dengan titik sentuh 9 dan 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan titik sentuh adalah keputusan memilih a yang membuat batas galat kecil tanpa memerlukan hitungan yang sulit. Titik sentuh yang dekat memberi batas lebih kecil, tetapi titik yang mudah dihitung lebih praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan beberapa calon titik sentuh, lalu hitung batas galat untuk masing-masing, kemudian pilih yang batasnya paling kecil atau paling praktis, misalnya √10 dihampiri dari a = 9 memberi batas lebih kecil daripada dari a = 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran √10 dari a = 9 memberi L(10) = 3,1667 dengan batas galat sekitar 0,0046, sedangkan dari a = 16 memberi 4,25 dengan batas sekitar 0,0312. Latihan: pilih titik sentuh untuk menghampiri √26 dan bandingkan batasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik sentuh untuk fungsi yang tidak dapat dihitung tepat di titik mana pun; keadaan itu diserahkan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 pemilihan titik sentuh hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik sentuh yang jauh hanya karena bilangannya bulat, sehingga batas galatnya membesar tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>D. Membaca batas galat sebagai jaminan, bukan perkiraan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca batas galat sebagai jaminan, bukan perkiraan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas galat dari galat sebenarnya, lalu memakai batas itu untuk menjamin ketelitian hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan batas galat dan galat sebenarnya</li>
    <li>Jaminan yang diberikan batas: galat tidak akan melampaui batas itu</li>
    <li>Contoh perbandingan batas dan galat sebenarnya pada √(1 + 0,1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat adalah angka yang menjamin galat tidak melampauinya, sedangkan galat sebenarnya adalah selisih yang terjadi pada satu titik. Batas biasanya lebih besar, dan justru karena itu dapat dipakai sebagai jaminan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas galat pada selang, lalu hitung galat sebenarnya di beberapa titik, kemudian bandingkan keduanya, misalnya batas 1,25 × 10⁻³ dengan galat sebenarnya 1,19 × 10⁻³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada hampiran √(1 + x) dengan |x| ≤ 0,1 batasnya 1,25 × 10⁻³ dan galat terbesar yang terjadi 1,19 × 10⁻³, sehingga batas itu aman tetapi tidak ketat. Latihan: bandingkan batas dan galat sebenarnya pada hampiran sin x ≈ x untuk |x| ≤ 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; yang dituntut hanya batas yang sah dan cukup kecil untuk keperluan yang dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan Bab 11. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 batas galat dan galat sebenarnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas galat sebagai galat yang benar-benar terjadi, sehingga hasilnya dilaporkan terlalu pesimistis.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: selang yang memuat titik dengan turunan kedua tak terbatas</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: selang yang memuat titik dengan turunan kedua tak terbatas dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika batas galat tidak dapat disusun karena turunan keduanya tak terbatas, lalu menyempitkan selang sebagai jalan keluar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi dengan turunan kedua membesar tanpa batas di dekat titik tertentu</li>
    <li>Penyempitan selang agar batas M menjadi berhingga</li>
    <li>Contoh √x di sekitar titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua tak terbatas adalah keadaan ketika |f″| membesar tanpa batas di dekat titik tertentu. Pada keadaan itu batas galat pada selang yang memuat titik tersebut tidak berhingga, sehingga selangnya harus disempitkan atau digeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah f″ terbatas pada selang, lalu bila tidak geser titik sentuh menjauhi titik itu, kemudian susun batasnya, misalnya √x di dekat 0 harus dihampiri dari titik sentuh yang cukup jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran √x di sekitar 0 tidak dapat dibatasi galatnya, tetapi di sekitar a = 1 dengan selang |x − 1| ≤ 0,1 batasnya berhingga. Latihan: periksa batas galat (1 + x)^{1/3} di sekitar x = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penyempitan selang; penanganan titik singular secara umum sudah dibahas pada Buku 06 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 11. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 keterbatasan batas galat di dekat titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas galat yang memuat M tak berhingga, sehingga batasnya tidak memberi jaminan apa pun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Selisih Pangkat dan Galat Orde Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenali bahwa galat pendekatan mengecil secepat pangkat selisih, dengan selisih kuadrat dan kubik sebagai pola pembuka. Pengenalan pola itu memungkinkan penaksiran galat tanpa menghitung bentuk sisanya secara penuh.</p>

  <details>
  <summary><h3>A. Pola penyusutan galat pada pangkat dua dan tiga</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pola penyusutan galat pada pangkat dua dan tiga dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa galat hampiran linear menyusut secepat kuadrat selisih, lalu memakai pola itu untuk menaksir galat di titik lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan galat pada selisih yang diperkecil sepuluh kali</li>
    <li>Faktor penyusutan sekitar seratus kali pada pola kuadrat</li>
    <li>Contoh galat hampiran √(1 + x) pada x = 0,1 dan x = 0,01</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola penyusutan galat adalah keteraturan besar galat ketika jarak titik hitung ke titik sentuh diperkecil. Pada hampiran linear galatnya sebanding dengan kuadrat jarak, sehingga jarak yang menjadi sepersepuluh membuat galat menjadi sekitar seperseratus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat pada dua jarak berbeda, lalu bandingkan nisbahnya, kemudian periksa apakah nisbah itu mendekati kuadrat nisbah jaraknya, misalnya galat pada x = 0,1 dan 0,01 berbanding sekitar 100.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada √(1 + x) galat di x = 0,1 sekitar 1,19 × 10⁻³ dan di x = 0,01 sekitar 1,25 × 10⁻⁵ dengan nisbah sekitar 95, dekat ke 100. Latihan: periksa pola itu pada hampiran ln(1 + x) ≈ x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menunjukkan pola melalui hitungan; jaminan formalnya berasal dari teorema nilai rata-rata umum dan bentuk sisa, yang dibahas pada Bab 11 dan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab D dan menjadi dasar Subbab B sampai E. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 orde galat hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan galat berbanding lurus dengan jarak, sehingga taksiran galatnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Membaca orde galat dari bentuk hampirannya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca orde galat dari bentuk hampirannya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca orde galat langsung dari suku pertama yang dihilangkan pada bentuk hampiran, lalu menuliskannya dengan notasi O.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku pertama yang dihilangkan sebagai penentu orde galat</li>
    <li>Contoh √(1 + x) = 1 + x/2 + E(x) dengan E berorde x²</li>
    <li>Penulisan hasil dengan notasi O(x²) atau O(x³)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde galat adalah pangkat terkecil dari selisih yang muncul pada suku pertama yang dihilangkan. Orde itu dibaca dari bentuk hampirannya, tanpa perlu menghitung galat sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan fungsi sampai beberapa suku, lalu tandai suku pertama yang tidak dipakai, kemudian tetapkan ordenya dari pangkat selisih pada suku itu, misalnya ln(1 + x) ≈ x − x²/2 meninggalkan galat berorde x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1 + x) ≈ 1 + x/2 meninggalkan galat berorde x², sedangkan (1 + x)³ ≈ 1 + 3x + 3x² meninggalkan galat berorde x³. Latihan: tentukan orde galat hampiran sin x ≈ x − x³/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan uraian itu dari teorema Taylor; uraian dipakai sebagai pola yang diperiksa melalui hitungan, dan penurunannya menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 orde galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil pangkat tertinggi pada bentuk hampiran sebagai orde galat, padahal yang menentukan adalah suku pertama yang dihilangkan.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir galat melalui satu pengukuran</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menaksir galat melalui satu pengukuran dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat pada jarak baru dengan memakai satu galat yang sudah diukur dan orde galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penaksiran: galat baru ≈ galat lama × (jarak baru/jarak lama)^p</li>
    <li>Pemakaian p = 2 untuk hampiran linear dan p = 3 untuk hampiran kuadrat</li>
    <li>Contoh penaksiran galat √(1 + x) pada x = 0,05 dari galat di x = 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran galat melalui satu pengukuran adalah cara memperkirakan galat di jarak lain dengan memakai orde galat sebagai patokan. Caranya membandingkan pangkat nisbah jaraknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat galat pada satu jarak, lalu tentukan orde galatnya, kemudian kalikan dengan pangkat nisbah jarak, misalnya galat 1,19 × 10⁻³ pada x = 0,1 memberi taksiran 2,98 × 10⁻⁴ pada x = 0,05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat hampiran √(1 + x) di x = 0,05 ditaksir 1,19 × 10⁻³ × (0,5)² ≈ 2,98 × 10⁻⁴, sedangkan nilai sebenarnya sekitar 3,09 × 10⁻⁴. Latihan: taksir galat hampiran sin x ≈ x di x = 0,05 dari galat di x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penaksiran ini hanya memberi perkiraan; jaminan tetap memakai batas galat Bab 3, dan keduanya dipakai bersama pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan pemeriksaan Bab 11. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 penaksiran galat melalui orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nisbah jarak tanpa pangkat, sehingga taksiran galatnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Galat orde tinggi pada hampiran kuadrat dan kubik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji galat orde tinggi pada hampiran kuadrat dan kubik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa penambahan satu suku menurunkan orde galat satu tingkat, lalu memakainya untuk memilih tingkat hampiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran kuadrat yang meninggalkan galat berorde x³</li>
    <li>Hampiran kubik yang meninggalkan galat berorde x⁴</li>
    <li>Contoh perbandingan galat ketiga tingkat pada √(1 + x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat orde tinggi adalah galat yang tersisa setelah beberapa suku dipakai. Setiap penambahan satu suku menurunkan orde galat satu tingkat, sehingga galatnya menyusut lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun hampiran dengan tingkat yang diinginkan, lalu tandai suku pertama yang dihilangkan, kemudian tetapkan orde galatnya, misalnya hampiran kuadrat √(1 + x) ≈ 1 + x/2 − x²/8 meninggalkan galat berorde x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 0,1 hampiran linear √(1 + x) bergalat sekitar 1,19 × 10⁻³, hampiran kuadrat sekitar 1,2 × 10⁻⁴, dan hampiran kubik sekitar 1,3 × 10⁻⁵. Latihan: bandingkan ketiga tingkat pada (1 + x)^{1/3} di x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai tingkat tiga; teorema Taylor beserta bentuk sisa yang umum menjadi milik Buku 32 dan tidak dibangun di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi landasan Bab 11. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 galat orde tinggi pada hampiran bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penambahan suku selalu memperbaiki hasil, padahal pada jarak besar penambahannya dapat memperburuk hampiran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: jarak yang cukup besar sehingga orde galat tidak lagi berlaku</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: jarak yang cukup besar sehingga orde galat tidak lagi berlaku dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan jarak tempat pola orde galat berhenti berlaku, lalu menjelaskan tandanya pada hitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh x = 1 pada hampiran √(1 + x) yang memberi galat jauh lebih besar daripada taksiran</li>
    <li>Sebabnya: suku berorde tinggi tidak lagi kecil dibandingkan suku utama</li>
    <li>Kesimpulan bahwa pola orde galat hanya berlaku untuk jarak kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas keberlakuan orde galat adalah jarak tempat suku berorde tinggi tidak lagi dapat diabaikan. Di luar jarak itu, pola penyusutan masih cenderung berlaku tetapi taksirannya menjadi jauh dari kenyataan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat pada jarak yang cukup besar, lalu bandingkan dengan taksiran berdasarkan orde, kemudian simpulkan batas keberlakuannya, misalnya x = 1 memberi galat 0,086 pada √(1 + x) sedangkan taksiran berorde x² memberi 0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada √(1 + x) di x = 1 nilai sebenarnya 1,41421 dan hampiran linear 1,5, sehingga galatnya 0,0858 — lebih kecil daripada taksiran 0,25 tetapi jauh lebih besar daripada pola di jarak kecil. Latihan: periksa galat hampiran ln(1 + x) ≈ x di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu contoh; pemilihan radius pemakaian hampiran secara menyeluruh dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 11 serta Bab 16. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 batas keberlakuan taksiran galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai taksiran orde galat untuk jarak yang jauh, sehingga hasilnya menyesatkan ke arah yang tidak dapat dipastikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema Rolle</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatakan dan membahas syarat teorema Rolle sebagai fondasi sebelum teorema nilai rata-rata. Teoremanya sederhana, yaitu bila kedua ujung bernilai sama maka ada titik dengan garis singgung mendatar, tetapi syaratnya justru bagian yang paling sering dilanggar dalam pemakaian.</p>

  <details>
  <summary><h3>A. Pernyataan teorema Rolle dan ketiga syaratnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pernyataan teorema rolle dan ketiga syaratnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema Rolle beserta ketiga syaratnya, lalu menjelaskan peran setiap syarat pada kesimpulan teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kontinu pada selang tertutup [a, b]</li>
    <li>Syarat terturunkan pada selang terbuka (a, b) dan syarat f(a) = f(b)</li>
    <li>Kesimpulan: ada c di (a, b) dengan f′(c) = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Rolle menyatakan bahwa bila f kontinu pada [a, b], terturunkan pada (a, b), dan f(a) = f(b), maka terdapat paling sedikit satu titik c di dalam (a, b) dengan f′(c) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketiga syaratnya satu per satu, lalu pastikan kedua nilai ujung sama, kemudian cari titik dengan garis singgung mendatar, misalnya f(x) = x² − 4x + 3 pada [1, 3] memberi c = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² − 4x + 3 memenuhi ketiga syarat pada [1, 3] karena f(1) = f(3) = 0, dan titik c = 2 memenuhi f′(2) = 0. Latihan: periksa syarat Rolle untuk f(x) = x³ − x pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian teorema; pembuktiannya bersandar pada teorema nilai ekstrem dan menjadi bahan Buku 39, sedangkan di sini teorema dipakai sebagai alat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema Rolle hanya dengan syarat f(a) = f(b), padahal kekontinuan dan keterturunan juga diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Menunjukkan syarat yang gagal dan akibatnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menunjukkan syarat yang gagal dan akibatnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan contoh fungsi yang melanggar satu syarat Rolle sehingga kesimpulannya tidak berlaku, lalu menunjuk syarat mana yang gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggaran kekontinuan di ujung selang</li>
    <li>Pelanggaran keterturunan di dalam selang, misalnya titik sudut</li>
    <li>Contoh f(x) = |x| pada [−1, 1] yang gagal karena tidak terturunkan di 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat yang gagal adalah syarat yang tidak dipenuhi fungsi pada selang tertentu. Menunjukkan syarat yang gagal sekaligus menunjukkan mengapa kesimpulan teorema tidak berlaku pada fungsi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketiga syarat berurutan, lalu tandai syarat yang gagal, kemudian tunjukkan bahwa tidak ada titik dengan f′ = 0, misalnya |x| pada [−1, 1] tidak terturunkan di 0 dan tidak pernah mempunyai kemiringan nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = |x| pada [−1, 1] memenuhi f(−1) = f(1) = 1 dan kontinu, tetapi tidak terturunkan di 0 sehingga kesimpulan Rolle tidak berlaku. Latihan: tunjukkan syarat yang gagal pada f(x) = 1/x pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penunjukan syarat; pembahasan tuntas titik tak terturunkan sudah ada pada Buku 04 Bab 12 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab E dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 syarat teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan teorema Rolle salah karena satu contoh gagal, padahal yang gagal adalah syaratnya, bukan teoremanya.</p>

  </details>

  <details>
  <summary><h3>C. Menemukan seluruh titik c yang mungkin</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menemukan seluruh titik c yang mungkin dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan semua titik c yang memenuhi kesimpulan Rolle pada satu selang, lalu menjelaskan kemungkinan adanya lebih dari satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian f′(x) = 0 di dalam selang terbuka</li>
    <li>Kemungkinan lebih dari satu titik c pada fungsi berosilasi</li>
    <li>Contoh f(x) = sin x pada [0, 2π] yang memberi dua titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik c teorema Rolle adalah titik di dalam selang tempat turunan bernilai nol. Jumlahnya dapat lebih dari satu, dan teorema hanya menjamin adanya paling sedikit satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan fungsinya, lalu selesaikan f′(x) = 0, kemudian saring jawaban yang berada di dalam selang terbuka, misalnya sin x pada [0, 2π] memberi c = π/2 dan 3π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = sin x pada [0, 2π] memenuhi Rolle dan mempunyai dua titik c, yaitu π/2 dan 3π/2. Latihan: temukan seluruh titik c untuk f(x) = x³ − 3x pada [−2, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan tak hingga titik c; keadaan itu jarang dipakai dan tidak menambah pemahaman baru.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab D. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 penentuan titik c pada teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu titik c yang ditemukan, sehingga kemungkinan titik lain tidak pernah dilaporkan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca teorema Rolle melalui gambar</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca teorema rolle melalui gambar dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan teorema Rolle melalui gambar kurva, lalu memakainya untuk menaksir letak titik dengan garis singgung mendatar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan titik tertinggi atau terendah di antara dua ujung yang sama tinggi</li>
    <li>Kemungkinan titik itu berupa puncak, lembah, atau keduanya</li>
    <li>Contoh kurva yang naik lalu turun dan kurva yang berbelok tiga kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan melalui gambar adalah cara memahami Rolle secara visual: bila kedua ujung kurva sama tinggi, kurva harus berbalik arah di antaranya, dan di titik pembalikan itu garis singgungnya mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar kurva beserta kedua ujung yang sama tinggi, lalu cari titik pembalikan arahnya, kemudian periksa dengan turunan, misalnya kurva yang naik lalu turun memberi satu puncak di antaranya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva f(x) = x² − 4x + 3 antara x = 1 dan x = 3, kurva turun lalu naik sehingga titik pembalikannya di x = 2. Latihan: gambar f(x) = x³ − 3x pada [−1, 1] dan tandai titik Rolle-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai gambar sebagai penjelas, bukan bukti; kesimpulan tetap dinyatakan dari hitungan turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi jembatan ke Bab 6. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 tafsiran gambar teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik Rolle berada di titik tertinggi gambar walaupun ujungnya tidak sama tinggi, padahal syarat f(a) = f(b) tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang mempunyai titik Rolle tetapi tidak memenuhi syarat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: fungsi yang mempunyai titik rolle tetapi tidak memenuhi syarat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang tetap mempunyai titik dengan turunan nol walaupun satu syarat Rolle dilanggar, lalu menjelaskan mengapa hal itu tidak membatalkan teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi yang gagal di syarat kekontinuan ujung tetapi tetap mempunyai f′ = 0</li>
    <li>Alasan: teorema hanya memberi syarat cukup, bukan syarat perlu</li>
    <li>Contoh f(x) = x² pada (0, 1] yang tetap berpuncak datar di luar selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat cukup adalah syarat yang menjamin kesimpulan bila dipenuhi, tanpa menjadi satu-satunya jalan. Teorema Rolle bersifat demikian, sehingga kegagalan syaratnya tidak berarti titik dengan f′ = 0 tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tunjukkan syarat yang gagal, lalu periksa apakah titik dengan f′ = 0 tetap ada, kemudian simpulkan bahwa teorema tidak dapat dipakai sebagai jaminan, misalnya x² pada [−1, 2] tetap mempunyai titik datar di 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² pada [−1, 2] mempunyai f(−1) ≠ f(2) sehingga Rolle tidak berlaku, tetapi f′(0) = 0 tetap ada. Latihan: periksa fungsi x³ pada [−1, 1] dan jelaskan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pembedaan syarat cukup dan syarat perlu; pembahasan formalnya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyiapkan Bab 6. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 syarat cukup pada teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada titik datar karena syarat Rolle gagal, padahal titik itu mungkin tetap ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Nilai Rata-Rata Klasik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan laju rata-rata sebuah fungsi dengan keberadaan laju sesaat di titik tertentu pada selangnya. Teorema ini menjadi induk bagi hampir seluruh isi buku, karena darinya diturunkan batas galat, ketaksamaan, dan sifat kemonotonan.</p>

  <details>
  <summary><h3>A. Laju rata-rata dan laju sesaat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji laju rata-rata dan laju sesaat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju rata-rata sebuah fungsi pada selang, lalu membandingkannya dengan laju sesaat di titik tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju rata-rata sebagai (f(b) − f(a))/(b − a)</li>
    <li>Laju sesaat sebagai f′(c) di satu titik</li>
    <li>Contoh f(x) = x² pada [0, 2] dengan laju rata-rata 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju rata-rata adalah kemiringan garis yang menghubungkan kedua ujung grafik pada selang. Laju sesaat adalah kemiringan garis singgung di satu titik. Teorema nilai rata-rata menyatakan keduanya bertemu di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung laju rata-rata pada selang, lalu hitung f′, kemudian cari titik yang membuat f′ sama dengan laju rata-rata itu, misalnya x² pada [0, 2] memberi laju rata-rata 2 dan titik c = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² pada [0, 2] mempunyai laju rata-rata 2 dan laju sesaat 2 di c = 1, sedangkan pada [0, 3] laju rata-ratanya 3 dengan c = 1,5. Latihan: tentukan c untuk f(x) = x³ pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema; pembuktiannya memakai teorema Rolle dan menjadi bahan Buku 39, sedangkan di sini teorema dipakai sebagai alat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Rolle Bab 5 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan laju rata-rata dengan nilai fungsi rata-rata, padahal yang pertama adalah kemiringan dan yang kedua adalah tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan teorema dan ketiga syaratnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pernyataan teorema dan ketiga syaratnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema nilai rata-rata beserta syaratnya, lalu memeriksa syarat itu sebelum teorema dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kontinu pada [a, b] dan terturunkan pada (a, b)</li>
    <li>Kesimpulan: ada c di (a, b) dengan f′(c) = (f(b) − f(a))/(b − a)</li>
    <li>Contoh pemeriksaan syarat pada f(x) = √x di [1, 4]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai rata-rata menyatakan bahwa bila f kontinu pada [a, b] dan terturunkan pada (a, b), maka terdapat c di dalam selang itu dengan f′(c) sama dengan laju rata-ratanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kekontinuan dan keterturunan, lalu hitung laju rata-ratanya, kemudian selesaikan persamaan f′(c) untuk c, misalnya √x pada [1, 4] memberi laju rata-rata 1/3 dan c = 9/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = √x pada [1, 4] memenuhi syarat MVT dan memberi c = 9/4 karena 1/(2√c) = 1/3. Latihan: tentukan c untuk f(x) = ln x pada [1, e].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema pada selang tak terbatas; seluruh pemakaian di buku ini dibatasi pada selang tertutup terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi dasar Subbab C sampai E. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 pernyataan teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan f′(c) tanpa memeriksa apakah c yang diperoleh benar-benar berada di dalam selang.</p>

  </details>

  <details>
  <summary><h3>C. Teorema nilai rata-rata sebagai jaminan, bukan rumus titik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji teorema nilai rata-rata sebagai jaminan, bukan rumus titik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa teorema nilai rata-rata menjamin keberadaan titik tanpa memberi rumus menghitungnya, lalu memakai jaminan itu dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jaminan keberadaan dan rumus penghitungan</li>
    <li>Pemakaian jaminan untuk menyimpulkan sifat fungsi tanpa mencari c</li>
    <li>Contoh penurunan batas galat yang tidak menuntut nilai c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaminan keberadaan adalah pernyataan bahwa sesuatu ada, tanpa menyebut cara menghitungnya. Teorema nilai rata-rata bersifat demikian, dan justru jaminan itulah yang dipakai pada pembatasan galat serta pembuktian ketaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai besaran yang hendak dibatasi, lalu pakai jaminan keberadaan c untuk menyusun batasnya, kemudian hilangkan c dengan memakai batas turunannya, misalnya |f(b) − f(a)| = |f′(c)|(b − a) ≤ M(b − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila |f′| ≤ 3 pada selang dengan panjang 0,5, maka selisih nilai fungsi di kedua ujung paling besar 1,5 tanpa perlu mengetahui letak c. Latihan: batasi selisih ln 1,1 dan ln 1 dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai jaminan ini sebagai dasar Bab 7 dan Bab 10; penurunan batas galat orde dua yang memerlukan teorema yang lebih umum dilakukan pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi kunci seluruh buku ini. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 jaminan keberadaan pada teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha menghitung c untuk setiap pemakaian teorema, padahal banyak kesimpulan tidak menuntut nilainya.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan teorema pada gerak dan laju</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menafsirkan teorema pada gerak dan laju dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan teorema nilai rata-rata pada besaran gerak, lalu menyatakan hasilnya dalam kalimat yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran: laju rata-rata pada selang waktu dicapai sesaat di suatu waktu</li>
    <li>Pemeriksaan bahwa tafsiran itu masuk akal pada gerak yang berhenti di tengah</li>
    <li>Contoh perjalanan 120 km dalam 2 jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tafsiran gerak adalah pembacaan teorema pada besaran jarak dan waktu. Teorema menjamin bahwa laju rata-rata sebuah perjalanan pernah terjadi sesaat, sekalipun lajunya berubah-ubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung laju rata-rata perjalanan, lalu nyatakan jaminan teorema, kemudian periksa kasus khusus seperti kendaraan yang berhenti, misalnya 120 km dalam 2 jam berarti laju 60 km/jam pernah terjadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perjalanan 120 km dalam 2 jam memberi laju rata-rata 60 km/jam, sehingga pada suatu saat kecepatannya tepat 60 km/jam walaupun pernah berhenti. Latihan: tafsirkan teorema untuk perjalanan 90 km dalam 1,5 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak dengan laju yang tidak kontinu, misalnya loncatan kecepatan mendadak; syarat kontinu tetap dipegang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi contoh penerapan Bab 18. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 tafsiran teorema nilai rata-rata pada gerak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kendaraan selalu bergerak 60 km/jam, padahal yang dijamin hanya adanya satu saat dengan laju itu.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: teorema yang tidak menjamin ketunggalan titik c</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: teorema yang tidak menjamin ketunggalan titik c dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi dengan lebih dari satu titik c, lalu menjelaskan mengapa teorema tetap sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi berosilasi dengan beberapa titik c</li>
    <li>Perbedaan jaminan keberadaan dan jaminan ketunggalan</li>
    <li>Contoh f(x) = x³ − 3x pada selang simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan titik c adalah keadaan ketika hanya ada satu titik yang memenuhi kesimpulan teorema. Teorema nilai rata-rata tidak menjamin ketunggalan itu, sehingga keberadaan beberapa titik c tetap sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung laju rata-rata, lalu selesaikan persamaan f′(c) sama dengan laju itu, kemudian periksa banyaknya jawaban di dalam selang, misalnya x³ − 3x pada [−2, 2] memberi laju rata-rata 1 dengan dua titik c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x pada [−2, 2] mempunyai laju rata-rata 1 dan dua titik c, yaitu ±2/√3. Latihan: tentukan banyak titik c untuk f(x) = sin x pada [0, 2π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada contoh dua titik; fungsi dengan tak hingga titik c tidak dibahas karena tidak menambah pemahaman baru.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyiapkan Bab 7. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 ketunggalan titik c pada teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan teorema salah karena ada dua titik c, padahal teoremanya hanya menjamin paling sedikit satu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ketaksamaan Dasar dari Teorema Nilai Rata-Rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan batas atas dan batas bawah nilai fungsi dari besaran turunannya pada sebuah selang. Hasilnya berupa ketaksamaan yang berlaku menyeluruh, bukan sekadar perkiraan di satu titik, sehingga dapat dipakai sebagai jaminan.</p>

  <details>
  <summary><h3>A. Bentuk dasar ketaksamaan dari MVT</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji bentuk dasar ketaksamaan dari mvt dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bentuk dasar |f(b) − f(a)| ≤ M |b − a| dari teorema nilai rata-rata, lalu menjelaskan arti setiap lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas M sebagai batas |f′| pada selang</li>
    <li>Penghilangan titik c melalui pertidaksamaan</li>
    <li>Contoh fungsi dengan |f′| ≤ 2 pada selang panjang 0,3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan dasar menyatakan bahwa selisih nilai fungsi di dua titik tidak melebihi batas turunannya dikalikan jarak kedua titik. Bentuknya |f(b) − f(a)| ≤ M|b − a| dengan M batas |f′| pada selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan batas M untuk |f′| pada selang, lalu kalikan dengan jarak kedua titik, kemudian nyatakan hasilnya sebagai batas selisih nilai fungsi, misalnya |f′| ≤ 2 dan jarak 0,3 memberi batas 0,6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila |f′| ≤ 2 pada [1; 1,3], maka |f(1,3) − f(1)| ≤ 0,6 tanpa perlu mengetahui nilai c. Latihan: batasi |sin 0,2 − sin 0| dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai ketaksamaan orde satu; bentuk berorde lebih tinggi yang memuat turunan kedua dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema nilai rata-rata Bab 6 Subbab C dan menjadi dasar Subbab B sampai E. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 ketaksamaan dari teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai turunan di satu titik sebagai M, padahal M harus batas pada seluruh selang.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan batas M pada selang yang dibahas</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menetapkan batas m pada selang yang dibahas dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas M untuk turunan sebuah fungsi pada selang tertentu, lalu menjelaskan mengapa batas itu harus berlaku di seluruh selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian nilai terbesar |f′| pada selang</li>
    <li>Pemeriksaan titik ujung dan titik stasioner turunan</li>
    <li>Contoh M untuk f(x) = √x pada [1, 4]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas M adalah bilangan yang tidak dilampaui oleh |f′| di seluruh selang. Nilainya ditetapkan dengan memeriksa titik ujung dan titik stasioner turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan fungsinya, lalu periksa |f′| di titik ujung dan titik tempat f″ = 0, kemudian ambil nilai terbesarnya sebagai M, misalnya √x pada [1, 4] memberi M = 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = √x pada [1, 4] mempunyai |f′| = 1/(2√x) yang terbesar di x = 1, sehingga M = 0,5. Latihan: tentukan M untuk f(x) = ln x pada [1, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang turunannya tak terbatas pada selang; keadaan itu sudah disinggung pada Bab 3 Subbab E dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pemeriksaan nilai ekstrem Buku 06 Bab 16 dan menjadi bahan Subbab C. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 batas turunan pada selang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai |f′| di titik sentuh sebagai M, sehingga batasnya terlalu kecil dan ketaksamaannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan untuk fungsi yang naik dan turun</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji ketaksamaan untuk fungsi yang naik dan turun dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ketaksamaan satu sisi untuk fungsi yang diketahui naik atau turun pada selang, lalu memakainya untuk membandingkan nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan f(b) ≥ f(a) untuk fungsi naik dan b &gt; a</li>
    <li>Pemakaian batas turunan untuk memperkuat ketaksamaan</li>
    <li>Contoh ln(1 + x) ≤ x untuk x ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan satu sisi adalah perbandingan yang hanya berlaku pada satu arah karena fungsi naik atau turun pada selangnya. Arahnya ditetapkan dari tanda turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda turunan pada selang, lalu tetapkan arah ketaksamaannya, kemudian kuatkan dengan batas turunan bila perlu, misalnya ln(1 + x) ≤ x untuk x ≥ 0 karena turunannya 1/(1 + t) ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,1) ≈ 0,0953 ≤ 0,1 sehingga ketaksamaan ln(1 + x) ≤ x terpenuhi, dan selisihnya sekitar 0,0047. Latihan: buktikan e^x ≥ 1 + x untuk semua x dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyusun ketaksamaan dari batas turunan; pembuktian ketaksamaan yang lebih rumit dilakukan pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta kemonotonan Buku 06 Bab 3. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 ketaksamaan dari teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah ketaksamaan ketika mengalikan dengan bilangan negatif, sehingga hasilnya tidak lagi sah.</p>

  </details>

  <details>
  <summary><h3>D. Membaca ketaksamaan sebagai jaminan ketelitian</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca ketaksamaan sebagai jaminan ketelitian dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketaksamaan dari MVT untuk menjamin ketelitian sebuah hampiran, lalu menyatakan jaminan itu secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan ketaksamaan pada hampiran linear dan pada nilai fungsi</li>
    <li>Penyebutan angka jaminan, bukan perkiraan</li>
    <li>Contoh jaminan ketelitian hampiran sin x ≈ x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaminan ketelitian adalah pernyataan bahwa hasil sebuah hampiran menyimpang tidak lebih dari angka tertentu. Ketaksamaan dari teorema nilai rata-rata memberi jaminan semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi selisih antara nilai sebenarnya dan hampirannya, lalu batasi turunannya, kemudian kalikan dengan jarak untuk memperoleh jaminan, misalnya |sin x − x| ≤ x²/2 pada selang kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk |x| ≤ 0,2 diperoleh |sin x − x| ≤ 0,02 sehingga hampiran sin x ≈ x menyimpang paling besar 0,02. Latihan: jamin ketelitian hampiran e^x ≈ 1 + x untuk |x| ≤ 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai batas orde satu; batas yang lebih tajam untuk hampiran bertingkat memakai Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menjadi bahan Bab 18. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 jaminan ketelitian melalui ketaksamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut jaminan tanpa angka, sehingga ketelitiannya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: ketaksamaan yang gagal karena selang terlalu lebar</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: ketaksamaan yang gagal karena selang terlalu lebar dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketaksamaan yang tetap sah tetapi menjadi terlalu longgar pada selang lebar, lalu menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh batas |sin x − x| ≤ x²/2 yang menjadi sangat longgar pada x besar</li>
    <li>Pembedaan ketaksamaan yang salah dan ketaksamaan yang longgar</li>
    <li>Kesimpulan bahwa ketaksamaan longgar tetap sah, tetapi kurang berguna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan longgar adalah ketaksamaan yang benar tetapi batasnya jauh lebih besar daripada kenyataan. Ketaksamaan semacam itu tetap sah dan tetap memberi jaminan, hanya jaminannya lemah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kebenaran ketaksamaan, lalu bandingkan batasnya dengan nilai sebenarnya, kemudian simpulkan kegunaannya, misalnya |sin x − x| ≤ x²/2 memberi batas 0,5 pada x = 1 sedangkan selisih sebenarnya 0,1585.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 1 batas x²/2 = 0,5 sudah lebih besar daripada nilai |sin x| sendiri, sehingga jaminannya hampir tidak berguna. Latihan: periksa batas yang sama pada x = 0,5 dan nilai sebenarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada satu contoh; pemilihan lebar selang yang wajar menjadi bahan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menegaskan bahwa ketaksamaan yang sah belum tentu berguna. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 ketaksamaan yang longgar pada selang lebar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketaksamaan salah karena batasnya jauh dari kenyataan, padahal kesalahannya hanya pada kegunaan, bukan pada kebenaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Membuktikan Ketaksamaan dan Kemonotonan dengan MVT</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai teorema nilai rata-rata untuk membuktikan ketaksamaan dan sifat naik-turun yang lazim muncul dalam analisis. Bab ini khusus membahas pembuktian ketaksamaan konkret dengan teorema nilai rata-rata, sedangkan bukti monoton tidak diulang di sini karena sudah ditetapkan pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Pola pembuktian ketaksamaan dengan fungsi bantu</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pola pembuktian ketaksamaan dengan fungsi bantu dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi bantu untuk membuktikan sebuah ketaksamaan, lalu memakai turunannya untuk menetapkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan fungsi bantu sebagai selisih kedua ruas</li>
    <li>Pemeriksaan nilai fungsi bantu di titik awal selang</li>
    <li>Contoh pembuktian e^x ≥ 1 + x melalui f(x) = e^x − 1 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi bantu adalah fungsi yang dibentuk dari selisih kedua ruas ketaksamaan. Bila fungsi bantu bernilai nol di titik awal dan turunannya tidak negatif sesudahnya, ketaksamaannya terbukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi bantu sebagai selisih ruas kiri dan ruas kanan, lalu hitung nilainya di titik awal, kemudian periksa tanda turunannya, misalnya e^x − 1 − x bernilai 0 di x = 0 dengan turunan e^x − 1 ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^x − 1 − x bernilai 0 di x = 0 dan naik sesudahnya karena f′(x) = e^x − 1 ≥ 0, sehingga e^x ≥ 1 + x untuk x ≥ 0. Latihan: buktikan ln(1 + x) ≤ x dengan pola yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketaksamaan yang menuntut lebih dari satu fungsi bantu; pola dasarnya sama dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menjadi pola Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 pembuktian ketaksamaan dengan turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun fungsi bantu dengan urutan terbalik, sehingga tanda turunannya menjadi berlawanan dan kesimpulannya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian ketaksamaan melalui nilai rata-rata</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pembuktian ketaksamaan melalui nilai rata-rata dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketaksamaan dengan menerapkan teorema nilai rata-rata pada dua titik, lalu membatasi turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan MVT pada [0, x] atau [1, 1 + x]</li>
    <li>Pembatasan turunan pada titik c yang dijamin ada</li>
    <li>Contoh pembuktian √(1 + x) ≤ 1 + x/2 untuk x ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian melalui nilai rata-rata adalah cara menyimpulkan ketaksamaan dari hubungan f(x) − f(0) = f′(c)x. Karena c hanya dijamin ada, kesimpulannya diperoleh dengan membatasi f′(c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama terapkan MVT pada selang yang sesuai, lalu batasi f′(c) dengan nilai terbesarnya, kemudian susun ketaksamaannya, misalnya √(1 + x) memberi 1/(2√(1 + c)) ≤ 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari MVT pada √(1 + x) diperoleh √(1 + x) − 1 = x/(2√(1 + c)) ≤ x/2 sehingga √(1 + x) ≤ 1 + x/2. Latihan: buktikan sin x ≤ x untuk x ≥ 0 dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai MVT sekali; ketaksamaan yang menuntut penerapan berulang tidak dibahas karena jarang dipakai pada tingkat ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 pembuktian ketaksamaan melalui nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai f′ di titik ujung sebagai batas, padahal c berada di dalam selang dan batas harus berlaku untuk semua kemungkinan c.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan yang membandingkan dua fungsi berbeda</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji ketaksamaan yang membandingkan dua fungsi berbeda dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua fungsi berbeda pada satu selang melalui fungsi bantu, lalu menetapkan fungsi mana yang lebih besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan fungsi bantu dari selisih dua fungsi berbeda</li>
    <li>Pemeriksaan titik potong kedua fungsi sebagai titik awal</li>
    <li>Contoh perbandingan x dan sin x pada [0, π/2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua fungsi adalah penetapan fungsi mana yang lebih besar pada suatu selang. Caranya sama dengan pembuktian ketaksamaan, hanya saja kedua ruasnya berupa fungsi yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potong kedua fungsi, lalu susun fungsi bantu dari selisihnya, kemudian periksa tanda turunannya, misalnya sin x ≤ x pada [0, π/2] karena turunan x − sin x adalah 1 − cos x ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, π/2] berlaku sin x ≤ x dengan kesamaan hanya di x = 0, dan pada selang yang sama x ≤ tan x. Latihan: bandingkan ln x dan √x pada [1, 4].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada dua fungsi yang berpapasan di satu titik; perbandingan yang berpapasan di beberapa titik diperiksa per penggal dan tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B dan menjadi bahan Subbab D. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 perbandingan dua fungsi dengan turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu fungsi selalu lebih besar setelah memeriksa satu titik, padahal urutannya dapat berbalik di tempat lain.</p>

  </details>

  <details>
  <summary><h3>D. Kemonotonan sebagai akibat langsung teorema nilai rata-rata</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kemonotonan sebagai akibat langsung teorema nilai rata-rata dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai teorema nilai rata-rata untuk menjelaskan mengapa tanda turunan menentukan arah fungsi, lalu menuliskannya sebagai alasan yang singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan: f(b) − f(a) = f′(c)(b − a) dengan c di antara a dan b</li>
    <li>Akibat tanda turunan positif pada kenaikan fungsi</li>
    <li>Contoh f(x) = x + sin x yang naik tegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemonotonan sebagai akibat MVT adalah hubungan langsung antara tanda turunan dan arah fungsi. Bila f′ &gt; 0 di seluruh selang, maka f(b) − f(a) selalu positif untuk b &gt; a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda f′ pada selang, lalu pakai MVT untuk menyimpulkan arah fungsi, kemudian periksa kasus khusus ketika f′ nol di beberapa titik, misalnya x + sin x naik tegas walaupun f′ nol di titik tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + sin x mempunyai f′(x) = 1 + cos x ≥ 0 yang nol hanya di titik terpisah, sehingga f naik tegas. Latihan: jelaskan mengapa x³ naik tegas walaupun f′(0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian monoton secara menyeluruh sudah ditetapkan pada Bab 10; di sini teorema nilai rata-rata hanya dipakai sebagai alasan singkat, dan pembahasan tuntasnya tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kemonotonan Buku 06 Bab 3 dan menyerahkan pembahasan tuntasnya kepada Bab 10. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 kemonotonan melalui teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak naik karena turunannya nol di satu titik, padahal fungsi dapat tetap naik tegas.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: ketaksamaan yang hanya berlaku pada satu sisi titik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: ketaksamaan yang hanya berlaku pada satu sisi titik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketaksamaan yang berlaku hanya untuk x ≥ 0 atau hanya untuk x ≤ 0, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh e^x ≥ 1 + x yang berlaku di semua x tetapi pembuktiannya berbeda per sisi</li>
    <li>Contoh ln(1 + x) ≤ x yang hanya berlaku untuk x &gt; −1</li>
    <li>Peran titik awal selang pada arah ketaksamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan satu sisi adalah ketaksamaan yang arah dan keberlakuannya bergantung pada sisi titik awal. Sebabnya, fungsi bantu hanya bernilai nol di satu titik dan arah naiknya berbeda di kedua sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik awal yang menjadi tempat kesamaan, lalu periksa tanda turunan di setiap sisi, kemudian nyatakan keberlakuan ketaksamaannya per sisi, misalnya ln(1 + x) ≤ x hanya untuk x &gt; −1 karena domainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1 + x) ≤ x berlaku untuk x &gt; −1 dan kesamaannya hanya di x = 0, sedangkan e^x ≥ 1 + x berlaku untuk semua x. Latihan: tentukan selang keberlakuan sin x ≤ x dan jelaskan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penentuan selang; penggambaran daerah keberlakuannya memakai kaidah Buku 06 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyiapkan Bab 9. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 keberlakuan ketaksamaan per sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ketaksamaan tanpa selang keberlakuannya, sehingga pernyataannya menjadi salah di luar selang itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teorema Nilai Rata-Rata Cauchy</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas teorema nilai rata-rata pada dua fungsi dan menyiapkan dasar bagi aturan bentuk tak tentu. Bentuk teoremanya menyerupai perbandingan dua laju rata-rata, dan justru perbandingan itu yang dipakai untuk membandingkan dua fungsi yang sama-sama menuju nol.</p>

  <details>
  <summary><h3>A. Pernyataan teorema nilai rata-rata Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pernyataan teorema nilai rata-rata cauchy dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema nilai rata-rata Cauchy beserta syaratnya, lalu membedakannya dari teorema nilai rata-rata klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: f dan g kontinu pada [a, b], terturunkan pada (a, b), dan g′ tidak nol</li>
    <li>Kesimpulan: ada c dengan f′(c)/g′(c) = (f(b) − f(a))/(g(b) − g(a))</li>
    <li>Contoh f(x) = x² dan g(x) = x³ pada [1, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai rata-rata Cauchy menyatakan bahwa perbandingan dua selisih nilai fungsi sama dengan perbandingan turunan keduanya di suatu titik. Berbeda dari bentuk klasik, yang dibandingkan adalah dua fungsi sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syarat kedua fungsi, lalu hitung selisih nilai di kedua ujung, kemudian selesaikan persamaan perbandingan turunannya, misalnya x² dan x³ pada [1, 2] memberi 3/7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x² dan g(x) = x³ pada [1, 2] memberi perbandingan selisih 3/7, dan persamaan 2c/(3c²) = 3/7 menghasilkan c = 14/9 ≈ 1,5556. Latihan: tentukan c untuk f(x) = sin x dan g(x) = cos x pada [0, π/2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian teorema; pembuktiannya memakai fungsi bantu dan menjadi bahan Buku 39, sedangkan di sini teorema dipakai sebagai alat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 6 Subbab B dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.8 aturan L'Hôpital.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.4 teorema nilai rata-rata umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan g(b) − g(a) yang mungkin nol, sehingga bentuk perbandingannya tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Peran g′ yang tidak nol pada teorema</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji peran g′ yang tidak nol pada teorema dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa syarat g′ tidak nol diperlukan, lalu menunjukkan akibatnya bila syarat itu dilanggar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan syarat: pembagian dengan g′ harus sah di titik c</li>
    <li>Contoh pelanggaran ketika g′(c) = 0 sehingga perbandingan tidak terdefinisi</li>
    <li>Contoh g(x) = x² pada selang simetris yang g′ nol di tengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat g′ tidak nol menjamin bahwa perbandingan turunan di titik c selalu terdefinisi. Bila g′ nol di dalam selang, titik c yang dijamin teorema dapat jatuh tepat di sana dan perbandingannya menjadi tak berarti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah g′ pernah nol di dalam selang, lalu bila ya geser selangnya, kemudian selesaikan perbandingannya, misalnya g(x) = x² pada [−1, 1] mempunyai g′(0) = 0 sehingga selangnya harus diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g(x) = x² pada [1, 2] syarat terpenuhi karena g′ = 2x tidak nol, sedangkan pada [−1, 1] syarat itu dilanggar di x = 0. Latihan: periksa syarat g′ untuk g(x) = cos x pada [0, π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membahas syarat itu sebagai keperluan pembagian; pembahasan formal tentang titik singular tidak diulang dari Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.4 bentuk tak tentu dan teorema nilai rata-rata umum.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 syarat pada teorema nilai rata-rata umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat g′ tidak nol, sehingga hasil perbandingannya berupa pembagian oleh nol.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan dengan aturan bentuk tak tentu</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji hubungan dengan aturan bentuk tak tentu dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana teorema Cauchy mendasari aturan bentuk tak tentu 0/0, lalu memakainya pada satu contoh sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk 0/0 yang muncul ketika kedua selisih nol</li>
    <li>Penyusunan perbandingan turunan sebagai pengganti perbandingan nilai</li>
    <li>Contoh sin x/x ketika x menuju 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tak tentu adalah perbandingan yang kedua bagiannya menuju nol atau tak hingga, sehingga nilainya tidak langsung terbaca. Teorema Cauchy menunjukkan bahwa perbandingan semacam itu dapat digantikan oleh perbandingan turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan bentuknya 0/0, lalu susun perbandingan turunan kedua fungsinya, kemudian hitung limitnya, misalnya sin x/x memberi cos x/1 yang menuju 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x/x pada x menuju 0 berbentuk 0/0, dan perbandingan turunannya cos x/1 menuju 1 sehingga limitnya 1. Latihan: tentukan limit (e^x − 1)/x ketika x menuju 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai aturan itu pada bentuk 0/0 dan tidak membahas bentuk ∞/∞ secara rinci; aturan L'Hôpital secara menyeluruh sudah dibahas pada Buku 03 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bukti asal aturan yang sudah dipakai pada Buku 03. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.4 bentuk tak tentu dan teorema nilai rata-rata umum.<em>Active Calculus</em> 2e (2025), §2.8 dasar aturan bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan bentuk tak tentu pada perbandingan yang bukan 0/0 atau ∞/∞, sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dua laju perubahan dengan teorema Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membandingkan dua laju perubahan dengan teorema cauchy dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua laju perubahan melalui teorema Cauchy, lalu menafsirkan hasilnya pada besaran terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan laju dua besaran yang berubah bersama</li>
    <li>Tafsiran hasil sebagai perbandingan kepekaan</li>
    <li>Contoh perbandingan laju dua model pertumbuhan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan laju adalah hasil bagi dua turunan yang menunjukkan besaran mana yang berubah lebih cepat pada titik tertentu. Teorema Cauchy menjamin perbandingan itu juga berlaku untuk rata-rata pada selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kedua besaran sebagai fungsi peubah bersama, lalu susun perbandingan turunannya, kemudian tafsirkan hasilnya, misalnya perbandingan turunan x² dan x³ adalah 2/(3x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk besaran x² dan x³ pada x = 2, perbandingan lajunya 2(2)/(3(4)) = 1/3 sehingga besaran ketiga berubah tiga kali lebih cepat. Latihan: bandingkan laju x dan ln x pada x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan laju pada besaran yang tidak sepeubah; keadaan itu memerlukan bahan buku lanjutan dan tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan tafsiran Bab 18. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.8 aturan L'Hôpital.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.4 perbandingan laju melalui teorema Cauchy.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik perbandingan turunan, sehingga kesimpulan tentang besaran mana yang lebih cepat menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: teorema Cauchy yang tidak dapat dipakai karena selangnya memuat titik stasioner g</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: teorema cauchy yang tidak dapat dipakai karena selangnya memuat titik stasioner g dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika teorema Cauchy tidak dapat dipakai, lalu memilih selang lain yang memenuhi syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh g dengan titik stasioner di dalam selang yang diminta</li>
    <li>Pemilihan selang baru yang menghindari titik itu</li>
    <li>Contoh g(x) = sin x pada selang yang memuat π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik stasioner g adalah titik tempat g′ = 0. Bila titik itu berada di dalam selang, teorema Cauchy tidak dapat dipakai, sehingga selangnya harus dipecah atau digeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tempat g′ = 0, lalu periksa apakah titik itu di dalam selang, kemudian pecah selangnya di titik itu, misalnya g(x) = sin x pada [0, π] harus dipecah di π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g(x) = sin x pada [0, π], titik π/2 membuat g′ = 0 sehingga teorema dipakai pada [0, π/2] atau [π/2, π] secara terpisah. Latihan: periksa penggunaan teorema Cauchy untuk g(x) = x² − 4x pada [1, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemecahan selang; pemakaian teorema pada selang tak terbatas tidak dibahas karena di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyiapkan Bab 10. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.4 bentuk tak tentu dan teorema nilai rata-rata umum.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 titik stasioner pada teorema Cauchy.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema pada selang yang memuat titik stasioner, sehingga hasilnya bergantung pada pembagian oleh nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Konsekuensi MVT: Fungsi Konstan dan Sifat Monoton</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyimpulkan bahwa turunan dua fungsi yang sama pada suatu selang hanya menjamin selisih konstan di selang itu, dan bahwa kesamaan nilai di satu titik cukup untuk membuat kedua fungsi sama persis. Sifat yang sama juga menjadi dasar membuktikan kenaikan atau penurunan fungsi pada selangnya.</p>

  <details>
  <summary><h3>A. Turunan nol berarti fungsi konstan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji turunan nol berarti fungsi konstan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa fungsi yang turunannya nol pada sebuah selang bernilai konstan di selang itu, lalu memakai hasilnya pada selang yang tidak terhubung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian melalui f(b) − f(a) = f′(c)(b − a) = 0</li>
    <li>Peran selang yang terhubung pada kesimpulan</li>
    <li>Contoh f(x) = 5 yang konstan pada seluruh garis bilangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi konstan adalah fungsi yang nilainya tidak berubah. Turunan nol pada selang terhubung menjamin sifat itu, karena selisih nilai di dua titik sembarang selalu nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil dua titik sembarang di selang, lalu terapkan teorema nilai rata-rata, kemudian simpulkan selisihnya nol, misalnya f′(x) = 0 pada (−∞, ∞) memberi f(x) = f(0) untuk semua x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila f′(x) = 0 pada [2, 7] dan f(3) = 4, maka f(x) = 4 untuk seluruh x di selang itu. Latihan: tentukan bentuk f bila f′(x) = 0 pada (−3, 3) dan f(0) = −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selang yang tidak terhubung; pada selang semacam itu fungsi hanya konstan per penggal, dan keadaan itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema nilai rata-rata Bab 6 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 konsekuensi teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi konstan pada seluruh garis bilangan dari turunan nol pada satu selang saja.</p>

  </details>

  <details>
  <summary><h3>B. Dua fungsi dengan turunan sama berbeda oleh tetapan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji dua fungsi dengan turunan sama berbeda oleh tetapan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua fungsi yang turunannya sama pada satu selang hanya berbeda oleh tetapan, lalu menetapkan tetapan itu dari satu nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan hasil turunan nol pada fungsi selisih</li>
    <li>Penetapan tetapan melalui satu titik yang diketahui</li>
    <li>Contoh f′(x) = 2x dan g′(x) = 2x dengan f(0) = 1, g(0) = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih konstan adalah keadaan ketika dua fungsi berbeda dengan nilai yang tetap di seluruh selang. Keadaan itu terjadi bila turunan keduanya sama di selang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi selisih, lalu tunjukkan turunannya nol, kemudian tetapkan tetapannya dari satu titik, misalnya f(x) = x² + 1 dan g(x) = x² + 4 berselisih 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila f′(x) = g′(x) = 2x pada (−∞, ∞) dengan f(0) = 1 dan g(0) = 4, maka f(x) = x² + 1 dan g(x) = x² + 4. Latihan: tentukan f bila f′(x) = 3x² dan f(1) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penetapan tetapan melalui dua titik yang saling bertentangan; keadaan itu hanya berarti datanya tidak konsisten dan tidak dibahas lebih jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 dua antiturunan berbeda tetapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua fungsi sama karena turunannya sama, padahal keduanya masih dapat berbeda tetapan.</p>

  </details>

  <details>
  <summary><h3>C. Sifat monoton dari tanda turunan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji sifat monoton dari tanda turunan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa turunan positif pada selang menjamin fungsi naik tegas pada selang itu, lalu memakai hasilnya untuk membandingkan nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti melalui f(b) − f(a) = f′(c)(b − a) &gt; 0</li>
    <li>Kasus turunan tidak negatif dengan titik nol terpisah</li>
    <li>Contoh f(x) = x³ + x yang naik tegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Naik tegas berarti f(b) &gt; f(a) untuk setiap b &gt; a pada selang. Sifat itu dijamin oleh turunan positif, dan juga oleh turunan tidak negatif yang hanya nol di titik terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda turunan pada selang, lalu terapkan teorema nilai rata-rata, kemudian simpulkan arah fungsinya, misalnya f(x) = x³ + x memberi f′ = 3x² + 1 &gt; 0 sehingga naik tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ naik tegas pada seluruh garis bilangan walaupun f′(0) = 0, karena turunannya positif di semua titik lain. Latihan: buktikan x + sin x naik tegas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang pemeriksaan kemonotonan melalui tabel tanda yang sudah dibahas pada Buku 06 Bab 3; di sini yang ditambahkan adalah pembuktiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab D serta E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.4 teorema nilai rata-rata dan konsekuensinya.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.3 uji kemonotonan dengan turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak naik karena turunannya nol di satu titik, padahal fungsi dapat naik tegas.</p>

  </details>

  <details>
  <summary><h3>D. Selang yang tidak terhubung dan kesimpulan per penggal</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji selang yang tidak terhubung dan kesimpulan per penggal dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kesimpulan konstan dan monoton hanya berlaku per penggal pada selang yang tidak terhubung, lalu menyusun kesimpulan yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = 1/x yang turunannya negatif pada dua penggal terpisah</li>
    <li>Kesimpulan per penggal tanpa penggabungan</li>
    <li>Pemeriksaan nilai di kedua penggal sebagai pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggal adalah bagian selang yang terhubung. Pada selang yang tidak terhubung, turunan yang sama hanya menjamin kesimpulan di dalam setiap penggal, bukan di antara penggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah selang pada titik terlarangnya, lalu simpulkan sifat per penggal, kemudian bandingkan nilai antar penggal secara terpisah, misalnya 1/x turun pada (−∞, 0) dan pada (0, ∞) secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x mempunyai f′ = −1/x² &lt; 0 di kedua penggalnya, tetapi f(−1) = −1 &lt; f(1) = 1 sehingga tidak turun pada seluruh domainnya. Latihan: periksa kesimpulan monoton untuk f(x) = 1/x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penggolongan titik terlarang yang sudah dibahas pada Buku 06 Bab 8; di sini penekanannya pada bentuk kesimpulan yang sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab A dan menjadi bahan Subbab E. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.3 kemonotonan dan bentuk grafik.<em>Active Calculus</em> 2e (2025), §3.1 kesimpulan monoton per penggal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kesimpulan dua penggal, sehingga fungsi seperti 1/x disebut turun pada seluruh domainnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi yang turunannya nol di tak hingga banyak titik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: fungsi yang turunannya nol di tak hingga banyak titik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang turunannya nol di tak hingga banyak titik tetapi tetap naik tegas, lalu menjelaskan mengapa kesimpulan monoton tetap berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh fungsi dengan turunan nol di setiap titik tertentu yang terpisah</li>
    <li>Syarat agar kesimpulan naik tegas tetap berlaku</li>
    <li>Contoh f(x) = x + sin x dengan f′ nol di setiap 2kπ + π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan nol di tak hingga banyak titik tidak membatalkan kemonotonan selama titik-titik itu terpisah dan tidak membentuk selang. Kesimpulan naik tegas tetap berlaku bila turunannya tidak negatif di antara titik-titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda turunan di antara titik nolnya, lalu pastikan titik nolnya tidak membentuk selang, kemudian simpulkan kemonotonannya, misalnya x + sin x mempunyai f′ = 1 + cos x ≥ 0 yang nol di titik terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + sin x naik tegas karena antara dua titik nol turunannya positif, dan titik nolnya berjarak 2π. Latihan: periksa kemonotonan f(x) = 2x + sin 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemeriksaan titik nol terpisah; fungsi yang turunannya nol pada satu selang penuh justru konstan di selang itu dan tidak naik tegas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menegaskan bahwa titik nol turunan tidak selalu membatalkan kemonotonan. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.2 teorema Rolle dan nilai rata-rata.<em>Calculus Volume 1</em>, OpenStax (2016), §4.4 turunan nol pada titik terpisah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak monoton karena turunannya nol di banyak titik, padahal titik-titik itu hanya terpisah dan tidak membentuk selang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pendekatan derajat dua dan tiga serta membatasi sisa galatnya dengan ketaksamaan. Batas cakupannya tegas: pendekatan kuadrat dan kubik beserta batas sisa hanya sampai contoh polinomial, sedangkan teorema Taylor dan bentuk sisa umum menjadi milik Buku 32 dan operasi deret menjadi milik Buku 31.</p>

  <details>
  <summary><h3>A. Menyusun pendekatan kuadrat di titik sentuh</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menyusun pendekatan kuadrat di titik sentuh dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pendekatan kuadrat sebuah fungsi di titik sentuh dengan menyamakan nilai, kemiringan, dan kecekungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk P₂(x) = f(a) + f′(a)(x − a) + f″(a)(x − a)²/2</li>
    <li>Tiga kesamaan di titik sentuh: nilai, kemiringan, dan kecekungan</li>
    <li>Contoh √(1 + x) ≈ 1 + x/2 − x²/8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan kuadrat adalah polinomial derajat dua yang meniru fungsi di titik sentuh sampai turunan kedua. Bentuknya memuat pembagi 2 karena turunan kedua dari (x − a)² adalah 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f(a), f′(a), dan f″(a), lalu susun P₂ dengan pembagi yang sesuai, kemudian periksa kesamaannya di titik sentuh, misalnya √(1 + x) memberi 1 + x/2 − x²/8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P₂(0,1) = 1 + 0,05 − 0,00125 = 1,04875, sedangkan nilai sebenarnya 1,04881 sehingga galatnya sekitar 6 × 10⁻⁵. Latihan: susun pendekatan kuadrat ln(1 + x) di a = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai orde dua; pembangunan deret umum beserta pembuktian bentuknya menjadi milik Buku 32 dan tidak dibangun di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan kedua Buku 04 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 tinjauan kalkulus dan sisa Taylor.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 pendekatan kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan pembagi 2 pada suku kuadrat, sehingga kecekungan hamirannya tidak lagi sama dengan fungsi aslinya.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun pendekatan kubik dan memeriksa keempat kesamaannya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menyusun pendekatan kubik dan memeriksa keempat kesamaannya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pendekatan kubik, lalu memeriksa bahwa nilai, kemiringan, kecekungan, dan turunan ketiganya sama di titik sentuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk P₃(x) dengan tambahan suku f‴(a)(x − a)³/6</li>
    <li>Empat kesamaan di titik sentuh sampai turunan ketiga</li>
    <li>Contoh (1 + x)^{1/2} dengan pendekatan kubik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan kubik adalah polinomial derajat tiga yang meniru fungsi sampai turunan ketiga di titik sentuh. Pembaginya 6 karena turunan ketiga dari (x − a)³ adalah 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan sampai ketiga, lalu susun P₃ dengan pembagi yang sesuai, kemudian periksa keempat kesamaannya, misalnya √(1 + x) memberi tambahan suku x³/16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendekatan kubik √(1 + x) adalah 1 + x/2 − x²/8 + x³/16, yang di x = 0,1 memberi 1,0488125 dengan galat sekitar 2 × 10⁻⁶. Latihan: susun pendekatan kubik sin x di a = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai orde tiga; penambahan suku lebih tinggi menuntut teorema Taylor dan menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 pendekatan kubik pada titik sentuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan pembagi 6 pada suku kubik, sehingga turunan ketiganya tidak lagi sama di titik sentuh.</p>

  </details>

  <details>
  <summary><h3>C. Membatasi galat pendekatan kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membatasi galat pendekatan kuadrat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi galat pendekatan kuadrat dengan memakai batas turunan ketiga pada selang yang dibahas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk batas: |E₂| ≤ (M/6)|x − a|³ dengan M batas |f‴|</li>
    <li>Penetapan M pada selang</li>
    <li>Contoh batas galat √(1 + x) pada |x| ≤ 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat pendekatan kuadrat adalah batas atas bagi selisih fungsi dan polinomial kuadratnya. Bentuknya memuat batas turunan ketiga, karena suku pertama yang dihilangkan berderajat tiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f‴, lalu tentukan batas M pada selang, kemudian susun batas galatnya, misalnya √(1 + x) mempunyai |f‴| ≤ 3/8 pada |x| ≤ 0,1 sehingga batasnya sekitar 5 × 10⁻⁵.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada |x| ≤ 0,1 batas galat pendekatan kuadrat √(1 + x) sekitar 5 × 10⁻⁵, sedangkan galat sebenarnya pada x = 0,1 sekitar 6 × 10⁻⁵ — batas itu masih perlu diperiksa dengan M yang lebih tepat. Latihan: batasi galat pendekatan kuadrat ln(1 + x) pada |x| ≤ 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai bentuk batas ini sebagai jalan pintas; justifikasinya berasal dari teorema nilai rata-rata berulang dan bentuk sisa Taylor pada Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab D. Sumber: Strang dan Herman,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 tinjauan kalkulus dan sisa Taylor.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 batas galat pendekatan kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai turunan ketiga di titik sentuh sebagai M, padahal M harus batas pada seluruh selang.</p>

  </details>

  <details>
  <summary><h3>D. Membatasi galat pendekatan kubik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membatasi galat pendekatan kubik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi galat pendekatan kubik dengan memakai batas turunan keempat, lalu membandingkan batas itu dengan batas pendekatan kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk batas: |E₃| ≤ (M/24)|x − a|⁴ dengan M batas |f⁗|</li>
    <li>Perbandingan batas kuadrat dan kubik pada selang yang sama</li>
    <li>Contoh batas galat sin x dengan pendekatan kubik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat pendekatan kubik adalah batas atas bagi selisih fungsi dan polinomial kubiknya. Bentuknya memuat batas turunan keempat dan pembagi 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f⁗, lalu tentukan batas M pada selang, kemudian susun batasnya, misalnya sin x mempunyai |f⁗| ≤ 1 sehingga batas galatnya |x|⁴/24.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada |x| ≤ 0,2 batas galat pendekatan kubik sin x sekitar 6,7 × 10⁻⁵, sedangkan galat sebenarnya sekitar 2,6 × 10⁻⁶. Latihan: batasi galat pendekatan kubik cos x pada |x| ≤ 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai orde tiga; bentuk sisa umum untuk sembarang orde menjadi milik Buku 32 dan tidak dibangun di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C sebagai pembanding dan menjadi bahan Subbab E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 tinjauan kalkulus dan sisa Taylor.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 batas galat pendekatan kubik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembagi 6 pada batas galat kubik, padahal pembaginya 24 karena turunan keempat dari (x − a)⁴ adalah 24.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: batas galat yang dilampaui karena M ditetapkan terlalu kecil</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: batas galat yang dilampaui karena m ditetapkan terlalu kecil dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika batas galat dilampaui, lalu menjelaskan bahwa penyebabnya adalah M yang tidak benar-benar batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh M yang diambil dari titik ujung saja</li>
    <li>Perbandingan batas dengan galat sebenarnya yang lebih besar</li>
    <li>Cara memperbaiki M dengan memeriksa seluruh selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas yang dilampaui adalah keadaan ketika galat sebenarnya melebihi batas yang dilaporkan. Penyebabnya bukan rumus batasnya, melainkan M yang ditetapkan lebih kecil daripada nilai sebenarnya pada selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan batas dengan galat sebenarnya, lalu bila batas dilampaui periksa kembali M pada seluruh selang, kemudian perbaiki batasnya, misalnya turunan ketiga yang membesar di ujung selang harus dipakai sebagai M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila |f‴| pada √(1 + x) diambil 1/2 padahal nilai terbesarnya 3/8 pada selang sempit, batasnya tetap aman; sebaliknya mengambil 1/8 membuat batas dilampaui. Latihan: periksa apakah M = 1/4 cukup untuk √(1 + x) pada |x| ≤ 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pemeriksaan M; pemilihan selang yang lebih sempit sebagai jalan lain dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menegaskan bahwa batas galat hanya sah bila M benar-benar batas. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 penetapan batas M pada selang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil M dari titik sentuh, sehingga batas galatnya terlalu kecil dan jaminannya tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan aproksimasi linear pada fungsi dasar pada titik-titik yang lazim dipakai perhitungan. Kelima fungsi dasar di sini dipakai berulang pada buku lain, sehingga pola hampirannya perlu dikenal sampai hafal beserta batas galatnya.</p>

  <details>
  <summary><h3>A. Hampiran e^x ≈ 1 + x dan batas galatnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji hampiran e^x ≈ 1 + x dan batas galatnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hampiran e^x ≈ 1 + x di sekitar nol, lalu membatasi galatnya pada selang kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan hampiran dari titik sentuh a = 0</li>
    <li>Batas galat melalui turunan kedua e^x yang sama dengan fungsinya</li>
    <li>Contoh e^{0,1} dengan hampiran 1,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran eksponensial di sekitar nol adalah e^x ≈ 1 + x, karena e^0 = 1 dan turunannya di nol juga 1. Galatnya dibatasi oleh suku x²/2 kali nilai terbesar e^x pada selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hampirannya, lalu batasi e^x pada selang, kemudian susun batas galatnya, misalnya pada |x| ≤ 0,1 batas galatnya sekitar 0,0055.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{0,1} ≈ 1,1 sedangkan nilai sebenarnya 1,10517, sehingga galatnya 0,00517 dan batas x²e^{0,1}/2 = 0,00553 memang aman. Latihan: hampiri e^{−0,05} dan batasi galatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai hampiran orde satu; hampiran kuadrat dan kubik untuk fungsi yang sama dibahas sebagai contoh pada Bab 11 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hampiran linear Bab 2 dan menjadi pola Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 hampiran fungsi eksponensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran e^x ≈ 1 + x untuk x besar, sehingga hasilnya menyimpang sangat jauh.</p>

  </details>

  <details>
  <summary><h3>B. Hampiran ln(1 + x) ≈ x dan batas galatnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji hampiran ln(1 + x) ≈ x dan batas galatnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hampiran ln(1 + x) ≈ x di sekitar nol, lalu membatasi galatnya dan menjelaskan arah penyimpangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan hampiran dari titik sentuh a = 0</li>
    <li>Arah penyimpangan: hampiran selalu lebih besar daripada nilai sebenarnya</li>
    <li>Contoh ln(1,1) dengan hampiran 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran logaritma di sekitar nol adalah ln(1 + x) ≈ x, karena turunan ln(1 + x) di nol sama dengan 1. Hampiran ini selalu melebihkan nilai sebenarnya untuk x &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hampirannya, lalu periksa tanda galat melalui fungsi bantu, kemudian batasi besarnya, misalnya |ln(1 + x) − x| ≤ x²/2 pada selang kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,1) ≈ 0,1 sedangkan nilai sebenarnya 0,09531, sehingga hampirannya melebihkan sekitar 0,00469. Latihan: hampiri ln(0,95) dengan hampiran yang sama dan tentukan arah penyimpangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sampai hampiran orde satu; ketaksamaan ln(1 + x) ≤ x sudah dibuktikan pada Bab 8 Subbab C dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sebagai pembanding dan menjadi pola Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 hampiran fungsi logaritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tanda negatif pada ln(1 + x) ketika x negatif, sehingga arah penyimpangannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran sin x ≈ x dan tan x ≈ x</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji hampiran sin x ≈ x dan tan x ≈ x dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hampiran sin x ≈ x dan tan x ≈ x untuk sudut kecil, lalu menjelaskan arah penyimpangan masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran dari titik sentuh a = 0 dengan turunan 1</li>
    <li>Arah penyimpangan yang berlawanan antara sin dan tan</li>
    <li>Contoh sin 0,1 dan tan 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran sudut kecil menyatakan bahwa untuk x kecil, sin x dan tan x keduanya mendekati x. Penyimpangannya berlawanan arah: sin x lebih kecil daripada x, sedangkan tan x lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hampirannya, lalu hitung nilai sebenarnya, kemudian tentukan arah penyimpangannya melalui suku berikutnya, misalnya sin x ≈ x − x³/6 dan tan x ≈ x + x³/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin 0,1 ≈ 0,099833 sedangkan hampirannya 0,1, dan tan 0,1 ≈ 0,100335 sedangkan hampirannya juga 0,1. Latihan: hampiri sin 0,05 dan tan 0,05 lalu bandingkan dengan nilai sebenarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hampiran untuk sudut yang tidak kecil; di luar selang kecil hampiran itu tidak lagi memadai, seperti dijelaskan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hampiran linear Bab 2 dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 hampiran sudut kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran sin x ≈ x dan tan x ≈ x secara bertukar, padahal arah penyimpangan keduanya berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Memilih titik sentuh yang lazim untuk tiap fungsi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji memilih titik sentuh yang lazim untuk tiap fungsi dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik sentuh yang lazim untuk setiap fungsi dasar, lalu menjelaskan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sentuh nol untuk fungsi yang nilainya mudah dihitung di nol</li>
    <li>Titik sentuh lain untuk fungsi yang tidak terdefinisi di nol, misalnya ln x di a = 1</li>
    <li>Contoh ln x di sekitar 1 dan √x di sekitar 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik sentuh lazim adalah titik yang membuat nilai fungsi dan turunannya mudah dihitung. Untuk fungsi yang tidak terdefinisi di nol, titik itu digeser ke bilangan yang mudah, misalnya 1 untuk logaritma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa domain fungsi, lalu pilih titik yang nilainya mudah dihitung, kemudian susun hampirannya, misalnya ln x di a = 1 memberi ln x ≈ x − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln 1,05 ≈ 0,05 dengan titik sentuh 1, dan √4,2 ≈ 2,05 dengan titik sentuh 4. Latihan: pilih titik sentuh untuk hampiran ln 2,1 dan √8,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak mempunyai titik sentuh mudah sama sekali; keadaan itu diselesaikan dengan pendekatan bertingkat dan tidak termasuk cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi bahan Subbab E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 pemilihan titik sentuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik sentuh nol untuk ln x, sehingga hampirannya tidak dapat disusun karena fungsinya tidak terdefinisi di sana.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran sudut kecil yang dipakai di luar selangnya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: hampiran sudut kecil yang dipakai di luar selangnya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan penyimpangan hampiran sudut kecil ketika dipakai pada sudut besar, lalu menetapkan batas pemakaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh sin 0,5 yang bergalat sekitar 0,0026</li>
    <li>Contoh sin 1,5 yang bergalat lebih dari 0,1</li>
    <li>Penetapan batas pemakaian berdasarkan galat yang masih diterima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemakaian di luar selang adalah keadaan ketika hampiran sudut kecil dipakai pada sudut yang tidak lagi kecil. Penyimpangannya tumbuh secepat pangkat tiga sudut, sehingga cepat menjadi besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat pada beberapa sudut, lalu tentukan sudut terbesar yang galatnya masih dapat diterima, kemudian tetapkan batasnya, misalnya galat 1% tercapai di sekitar 0,4 radian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat sin x ≈ x sekitar 0,0026 pada x = 0,5 dan sekitar 0,0707 pada x = 1,5, sehingga batas pemakaiannya jauh di bawah 1 radian. Latihan: tentukan sudut terbesar agar galat sin x ≈ x di bawah 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penetapan batas melalui hitungan; jaminan formalnya memakai batas galat Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyiapkan Bab 13. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 batas pemakaian hampiran sudut kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran sudut kecil pada sudut satu radian penuh, sehingga hasilnya menyimpang lebih dari 15%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Estimasi Nilai Akar Persamaan Nonlinear</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai aproksimasi dan teorema nilai rata-rata untuk menaksir akar persamaan f(x) = 0 tanpa solusi tertutup. Pekerjaannya selalu dua lapis: menetapkan bahwa akarnya ada, lalu mendekatinya sampai ketelitian yang dinyatakan.</p>

  <details>
  <summary><h3>A. Menetapkan keberadaan akar melalui perubahan tanda</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menetapkan keberadaan akar melalui perubahan tanda dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan keberadaan akar sebuah persamaan kontinu dengan memeriksa perubahan tanda pada sebuah selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberadaan: tanda berbeda di kedua ujung selang</li>
    <li>Peran kekontinuan pada kesimpulan itu</li>
    <li>Contoh f(x) = x³ + x − 3 yang berubah tanda di [1, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan tanda adalah keadaan ketika nilai fungsi di kedua ujung selang berbeda tanda. Bila fungsinya kontinu, keadaan itu menjamin adanya paling sedikit satu akar di dalam selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih selang, lalu hitung nilai fungsi di kedua ujungnya, kemudian periksa tandanya, misalnya x³ + x − 3 memberi f(1) = −1 dan f(2) = 7 sehingga akarnya ada di [1, 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ + x − 3 berubah tanda pada [1, 2] dan akarnya sekitar 1,2134. Latihan: tunjukkan x³ − 2x − 5 = 0 berakar di [2, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema nilai antara secara formal; penggunaannya di sini hanya sebagai alasan keberadaan akar, dan pembuktiannya menjadi bahan Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §2.1 metode bagi dua.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 keberadaan akar melalui perubahan tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan akar hanya ada satu karena tandanya berubah sekali, padahal perubahan tanda hanya menjamin paling sedikit satu akar.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir akar melalui hampiran linear</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menaksir akar melalui hampiran linear dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir akar persamaan dengan memakai hampiran linear di satu titik, lalu memperbaiki taksirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan hampiran f(x) ≈ f(x₀) + f′(x₀)(x − x₀)</li>
    <li>Penyelesaian hampiran itu untuk x sebagai taksiran akar</li>
    <li>Contoh penaksiran akar x³ + x − 3 = 0 dari x₀ = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran akar melalui hampiran linear adalah cara memakai garis singgung untuk mendekati titik potong sumbu x. Hasilnya berupa satu nilai yang kemudian dapat diperbaiki dengan pengulangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik awal, lalu susun hampiran linearnya, kemudian selesaikan persamaan hampiran itu untuk x, misalnya dari x₀ = 1 diperoleh x₁ = 1 + 1/4 = 1,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x₀ = 1 pada f(x) = x³ + x − 3 diperoleh x₁ = 1,25, kemudian dari x₁ diperoleh x₂ ≈ 1,2143. Latihan: taksir akar x³ − 2x − 5 = 0 dari x₀ = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai satu dan dua langkah perbaikan; metode Newton secara menyeluruh sudah dibahas pada Buku 05 Bab 17 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hampiran linear Bab 2 dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.8 metode Newton.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 penaksiran akar dengan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran linear di titik yang jauh dari akar, sehingga taksirannya tidak membaik.</p>

  </details>

  <details>
  <summary><h3>C. Membatasi galat taksiran akar</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membatasi galat taksiran akar dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi galat taksiran akar dengan memakai kemiringan fungsi di sekitar akar, lalu menyatakan ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan galat akar dengan galat nilai fungsi melalui kemiringan</li>
    <li>Bentuk batas: galat akar ≈ galat nilai / kemiringan terkecil</li>
    <li>Contoh batas galat taksiran akar x³ + x − 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat taksiran akar adalah jarak antara taksiran dan akar sebenarnya. Besarnya berbanding terbalik dengan kemiringan fungsi di sekitar akar, sehingga fungsi yang landai memberi taksiran yang lebih kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsi di taksiran, lalu tentukan kemiringan terkecil di sekitar akar, kemudian bagi keduanya, misalnya galat nilai 0,02 dengan kemiringan 5,4 memberi galat akar sekitar 0,0037.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila f(1,25) = 0,2031 dan f′ di sekitar akar sekitar 5,4, maka galat akar taksiran 1,25 sekitar 0,038. Latihan: batasi galat akar taksiran dari x₀ = 2 pada x³ − 2x − 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai perbandingan sederhana; analisis galat yang lebih teliti memakai teorema nilai rata-rata pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.9 metode Newton.<em>Numerical Analysis</em> 10e, Cengage (2016), §2.3 batas galat taksiran akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi galat nilai dengan kemiringan di titik awal, padahal yang dipakai adalah kemiringan di sekitar akar.</p>

  </details>

  <details>
  <summary><h3>D. Menyempitkan selang sampai ketelitian yang diminta</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menyempitkan selang sampai ketelitian yang diminta dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyempitkan selang akar secara bertahap sampai lebar yang diminta, lalu melaporkan hasilnya beserta selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyempitan selang dengan membagi dua berulang</li>
    <li>Pelaporan akar beserta selang yang memuatnya</li>
    <li>Contoh penyempitan untuk x³ + x − 3 = 0 sampai lebar 0,01</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyempitan selang adalah cara memperbaiki taksiran dengan memilih bagian selang yang masih berubah tanda. Lebar selang terakhir menjadi ukuran ketelitian, bukan banyaknya angka yang ditulis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih selang yang berubah tanda, lalu bagi dua dan pilih bagian yang tetap berubah tanda, kemudian ulangi sampai lebar yang diminta, misalnya [1,21; 1,22] memberi akar 1,213 ± 0,005.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x³ + x − 3 = 0, akarnya berada di [1,213; 1,214] setelah beberapa penyempitan, sehingga dapat dilaporkan 1,2135 ± 0,0005. Latihan: sempitkan selang akar x³ − 2x − 5 sampai lebar 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai pembagian dua sederhana; metode lain sudah dibahas pada Buku 05 Bab 17 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C dan menjadi bahan Subbab E. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.9 metode Newton.<em>Numerical Analysis</em> 10e, Cengage (2016), §2.1 penyempitan selang akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan akar dengan enam angka setelah penyempitan hanya sampai lebar 0,1, sehingga angkanya melebihi ketelitian yang dicapai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: akar ganda yang tidak mengubah tanda</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: akar ganda yang tidak mengubah tanda dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan akar yang tidak mengubah tanda fungsi, lalu menjelaskan mengapa pemeriksaan perubahan tanda tidak menemukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = (x − 2)² yang akarnya tidak mengubah tanda</li>
    <li>Pemeriksaan melalui nilai minimum fungsi dan turunannya</li>
    <li>Contoh f(x) = x³ − 3x + 2 yang berakar ganda di 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar ganda adalah akar yang muncul lebih dari sekali, sehingga grafiknya hanya menyentuh sumbu x tanpa melewatinya. Akibatnya pemeriksaan perubahan tanda tidak menemukan akar itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah fungsi dapat difaktorkan, lalu cari titik dengan nilai nol tanpa perubahan tanda, kemudian pastikan melalui turunan, misalnya (x − 2)² bernilai nol di 2 dengan turunan juga nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x³ − 3x + 2 = (x − 1)²(x + 2) mempunyai akar ganda di 1, yang tidak terdeteksi dari perubahan tanda pada [−3, 3]. Latihan: temukan akar ganda pada f(x) = x⁴ − 2x² + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengenalan keadaan itu; penggolongan multiplisitas secara umum sudah dibahas pada Buku 06 Bab 2 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menjadi peringatan agar keberadaan akar tidak hanya diperiksa dari tanda. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §2.1 metode bagi dua.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 akar ganda dan perubahan tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada akar karena tandanya tidak berubah, padahal akar ganda tetap ada di titik sentuh sumbu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung pengaruh pembulatan operasi hitung terhadap galat akhir sebuah perhitungan berantai. Pesan utamanya sederhana: galat kecil pada masukan dapat membesar, mengecil, atau berbalik tanda setelah melewati beberapa operasi.</p>

  <details>
  <summary><h3>A. Galat pembulatan pada satu operasi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji galat pembulatan pada satu operasi dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat pembulatan satu operasi hitung, lalu menyatakan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat pembulatan dari banyaknya angka yang disimpan</li>
    <li>Pembulatan setengah ke atas sebagai aturan yang dipakai</li>
    <li>Contoh pembulatan 1/3 pada empat angka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan adalah selisih antara nilai yang disimpan dan nilai sebenarnya akibat keterbatasan angka. Besarnya paling besar setengah satuan angka terakhir yang disimpan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan banyak angka yang disimpan, lalu tetapkan satuan angka terakhirnya, kemudian ambil setengahnya sebagai batas galat, misalnya 1/3 pada empat angka memberi 0,3333 dengan batas galat 0,00005.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2/3 pada tiga angka disimpan sebagai 0,667 dengan galat 0,00033, sedangkan batasnya 0,0005 sehingga pembulatannya masih aman. Latihan: taksir galat pembulatan π pada dua dan empat angka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas representasi bilangan di dalam komputer; yang dibahas hanya pembulatan pada hitungan tangan dan lembar hitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan menjadi dasar Subbab B sampai E. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembulatan tidak menimbulkan galat karena angkanya tampak rapi, padahal setiap pembulatan menyimpan selisih.</p>

  </details>

  <details>
  <summary><h3>B. Propagasi galat pada penjumlahan dan pengurangan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji propagasi galat pada penjumlahan dan pengurangan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat hasil penjumlahan dan pengurangan dari batas galat masukannya, lalu menjelaskan mengapa pengurangan dapat memperbesar galat relatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat jumlah: jumlah batas galat masing-masing</li>
    <li>Pengurangan dua bilangan berdekatan yang memperbesar galat relatif</li>
    <li>Contoh 1,234 − 1,232 dengan galat masing-masing 0,0005</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Propagasi galat adalah perambatan galat dari masukan ke hasil. Pada penjumlahan dan pengurangan, batas galat hasil adalah jumlah batas galat semua masukannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat batas galat setiap masukan, lalu jumlahkan untuk memperoleh batas galat hasil, kemudian periksa galat relatifnya bila hasilnya kecil, misalnya 1,234 − 1,232 = 0,002 dengan batas galat 0,001.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih 1,234 − 1,232 bernilai 0,002 tetapi batas galatnya 0,001, sehingga galat relatifnya mencapai 50%. Latihan: hitung batas galat dan galat relatif 5,67 − 5,65 dengan dua angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai aturan jumlah batas; pembahasan galat dalam arti statistika tidak dipakai karena di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 propagasi galat pada penjumlahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurangan tidak menambah galat karena angkanya lebih kecil, padahal galat relatifnya justru membesar.</p>

  </details>

  <details>
  <summary><h3>C. Propagasi galat pada perkalian dan pembagian</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji propagasi galat pada perkalian dan pembagian dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat relatif hasil perkalian dan pembagian, lalu memakainya untuk menilai ketelitian hasil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat relatif perkalian: jumlah galat relatif masukan</li>
    <li>Batas galat relatif pembagian: juga jumlah galat relatif masukan</li>
    <li>Contoh 2,54 × 3,16 dengan galat masing-masing 0,005</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada perkalian dan pembagian, yang dijumlahkan bukan galat absolut melainkan galat relatif. Akibatnya hasil perkalian tidak dapat lebih teliti daripada masukan yang paling kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat relatif setiap masukan, lalu jumlahkan, kemudian kalikan dengan hasil untuk memperoleh batas galat absolutnya, misalnya 2,54 × 3,16 = 8,0264 dengan galat relatif sekitar 0,0036.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2,54 × 3,16 dengan galat relatif masing-masing 0,002 dan 0,0016 memberi galat relatif hasil sekitar 0,0036 sehingga hasilnya 8,03 ± 0,03. Latihan: hitung batas galat hasil 12,5/3,2 dengan galat relatif masing-masing 0,004.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas korelasi antar-masukan; seluruh masukan dianggap bebas sehingga batasnya dijumlahkan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sebagai pembanding dan menjadi bahan Subbab D. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan dan aritmetika komputer.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 galat relatif pada perkalian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat absolut pada perkalian, sehingga batas galat hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Propagasi galat melalui fungsi: diferensial sebagai alat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji propagasi galat melalui fungsi: diferensial sebagai alat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai diferensial untuk menaksir galat hasil sebuah fungsi ketika masukannya bergalat, lalu menyatakan hasilnya dalam bentuk batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk taksiran galat: |dy| ≈ |f′(x)| |dx|</li>
    <li>Pemakaian batas turunan pada seluruh selang masukan</li>
    <li>Contoh galat luas lingkaran akibat galat jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Propagasi melalui fungsi adalah perambatan galat masukan menjadi galat keluaran melalui turunan fungsi. Besarnya galat keluaran sebanding dengan galat masukan dikalikan besar turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan fungsi yang mengubah masukan menjadi keluaran, lalu hitung turunannya, kemudian kalikan dengan batas galat masukan, misalnya L = πr² memberi |dL| ≈ 2πr|dr|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jari-jari 10 cm dengan galat 0,05 cm memberi galat luas sekitar 2π(10)(0,05) ≈ 3,14 cm². Latihan: taksir galat isi bola berjari-jari 5 cm dengan galat 0,02 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai turunan pertama; galat orde lebih tinggi diabaikan dan pengabaian itu sah selama galat masukannya kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial Bab 2 Subbab B dan menjadi bahan Subbab E. Sumber: Strang dan Herman,  Pembanding: Burden, Faires, dan Burden, <em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 galat pembulatan dan aritmetika komputer.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 propagasi galat melalui diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan galat masukan dengan fungsi itu sendiri, bukan dengan turunannya, sehingga taksiran galatnya salah besar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: galat yang saling membatalkan dan galat yang saling memperkuat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: galat yang saling membatalkan dan galat yang saling memperkuat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika galat dua masukan saling membatalkan, lalu menjelaskan mengapa batas jumlah galat tetap dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh pengurangan dua bilangan yang galatnya berlawanan tanda</li>
    <li>Batasan batas galat: selalu menganggap kasus terburuk</li>
    <li>Contoh perhitungan yang hasil sebenarnya lebih teliti daripada batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat yang saling membatalkan adalah keadaan ketika galat dua masukan berlawanan tanda sehingga hasilnya lebih teliti daripada batas. Karena tanda galat tidak diketahui, batas galat tetap disusun untuk kasus terburuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas galat menurut aturan, lalu bandingkan dengan galat sebenarnya bila tanda galatnya diketahui, kemudian simpulkan bahwa batas tetap sah tetapi tidak ketat, misalnya 1,234 − 1,232 dengan galat berlawanan tanda memberi hasil yang lebih teliti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila kedua bilangan dibulatkan ke bawah, selisihnya justru lebih teliti daripada batas 0,001, sedangkan bila satu ke atas dan satu ke bawah, hasilnya tepat pada batas itu. Latihan: susun contoh penjumlahan yang galatnya saling memperkuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pembedaan batas dan galat sebenarnya; penanganan galat secara statistika tidak dibahas karena di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menegaskan bahwa batas galat selalu bersifat konservatif. Sumber: Burden, Faires, dan Burden,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 pembatalan galat dan batas terburuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan batas galat salah karena hasil sebenarnya lebih teliti, padahal batas itu memang disusun untuk kasus terburuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa aproksimasi linear adalah langkah pertama deret Taylor sebagai jembatan menuju Buku 32. Jembatan ini menyatakan arah perkembangan, bukan penggantian: teorema Taylor beserta bentuk sisanya tetap milik Buku 32 Bab 7 dan tidak dibangun di sini.</p>

  <details>
  <summary><h3>A. Pola suku demi suku dari linear ke orde tinggi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji pola suku demi suku dari linear ke orde tinggi dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pola suku deret Taylor dari pengamatan pada orde satu sampai tiga, lalu menjelaskan peran setiap turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku ke-n memuat f^(n)(a)(x − a)^n / n!</li>
    <li>Pertumbuhan pembagi faktorial yang membuat suku makin kecil</li>
    <li>Contoh deret e^x di a = 0 sampai orde empat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor adalah penjumlahan suku-suku yang dibangun dari turunan fungsi di titik sentuh. Setiap suku memuat turunan ke-n, pangkat ke-n, dan pembagi faktorial n!.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan di titik sentuh secara berurutan, lalu susun sukunya dengan pembagi faktorial, kemudian tuliskan penjumlahannya, misalnya e^x di a = 0 memberi 1 + x + x²/2 + x³/6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^x di a = 0 sampai orde empat adalah 1 + x + x²/2 + x³/6 + x⁴/24, yang di x = 1 memberi 2,70833 sedangkan nilai sebenarnya 2,71828. Latihan: tuliskan deret sin x di a = 0 sampai orde lima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membangun teorema Taylor beserta syarat kekonvergenannya; kedua hal itu menjadi milik Buku 32 Bab 7 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pendekatan kuadrat dan kubik Bab 11 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret Taylor dan sisa.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 pendahuluan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan pembagi faktorial pada suku orde tinggi, sehingga penjumlahannya menyimpang jauh.</p>

  </details>

  <details>
  <summary><h3>B. Membaca pola deret dari fungsi yang sudah dikenal</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membaca pola deret dari fungsi yang sudah dikenal dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca pola deret e^x, sin x, dan cos x dari beberapa suku pertamanya, lalu menuliskannya dalam bentuk umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret e^x yang memuat semua pangkat dengan pembagi faktorial</li>
    <li>Deret sin x yang hanya memuat pangkat ganjil dengan tanda berganti</li>
    <li>Deret cos x yang hanya memuat pangkat genap dengan tanda berganti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola deret adalah keteraturan pangkat dan tanda pada suku-sukunya. Pola itu dibaca dari beberapa suku pertama, lalu dinyatakan dalam bentuk umum yang memuat penanda indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan empat suku pertama, lalu tandai pangkat yang muncul dan tanda yang berganti, kemudian nyatakan bentuk umumnya, misalnya sin x hanya memuat pangkat ganjil dengan tanda berganti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x = x − x³/6 + x⁵/120 − … dan cos x = 1 − x²/2 + x⁴/24 − …, sehingga di x = 0,5 keduanya memberi nilai dekat ke nilai sebenarnya. Latihan: tuliskan tiga suku pertama deret ln(1 + x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membaca pola, tidak membuktikan bahwa penjumlahannya sama dengan fungsinya; pembuktian itu menjadi milik Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret Taylor dan Maclaurin.<em>Calculus Volume 2</em>, OpenStax (2016), §6.3 pola deret fungsi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pola yang terlihat pada empat suku berlaku selamanya tanpa memeriksa turunan berikutnya, sehingga tanda atau pangkatnya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan hampiran linear, kuadrat, dan deret pada satu titik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membandingkan hampiran linear, kuadrat, dan deret pada satu titik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil hampiran linear, kuadrat, dan deret beberapa suku pada satu titik, lalu menjelaskan pola perbaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan galat pada tiga tingkat hampiran</li>
    <li>Perbaikan yang makin kecil pada setiap penambahan suku</li>
    <li>Contoh e^{0,5} pada tiga tingkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan tingkat hampiran adalah kegiatan menghitung beberapa hampiran pada satu titik untuk melihat seberapa cepat galatnya menyusut. Setiap penambahan suku biasanya memperbaiki hasil, tetapi perbaikannya makin kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hampiran linear, lalu kuadrat, kemudian deret beberapa suku, lalu bandingkan galatnya masing-masing, misalnya e^{0,5} memberi 1,5; 1,625; dan 1,6487.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{0,5} dengan hampiran linear 1,5 bergalat 0,1487, dengan kuadrat 1,625 bergalat 0,0237, dan dengan empat suku 1,64844 bergalat 0,00028. Latihan: bandingkan tiga tingkat hampiran untuk sin 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan banyak suku yang diperlukan untuk mencapai ketelitian tertentu; penentuan itu memakai bentuk sisa Taylor yang menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 Subbab A dan B serta Subbab A bab ini, lalu menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret Taylor dan Maclaurin.<em>Active Calculus</em> 2e (2025), §1.8 perbandingan tingkat hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penambahan suku tidak berguna karena perbaikan pada suku akhir kecil, padahal justru perbaikan itulah yang menurunkan galat.</p>

  </details>

  <details>
  <summary><h3>D. Menyatakan arah pengembangan tanpa mengklaim teoremanya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menyatakan arah pengembangan tanpa mengklaim teoremanya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa deret Taylor melanjutkan pola hampiran linear, lalu membatasi diri dari klaim tentang kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan arah: hampiran linear adalah suku pertama deret Taylor</li>
    <li>Batas klaim: kekonvergenan dan bentuk sisa tidak dibuktikan di sini</li>
    <li>Contoh penulisan hasil sebagai hampiran bertingkat, bukan sebagai deret tak hingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah pengembangan adalah pernyataan bahwa pola hampiran bertingkat berlanjut tanpa batas orde. Menyatakan arah itu berbeda dari mengklaim bahwa penjumlahannya konvergen ke fungsinya, karena klaim kedua menuntut pembuktian tersendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis hampiran sampai orde tertentu, lalu nyatakan bahwa pola itu dapat diteruskan, kemudian hindari pernyataan tentang kekonvergenan, misalnya √(1 + x) ditulis sampai orde tiga dengan tanda elipsis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1 + x) = 1 + x/2 − x²/8 + x³/16 + … ditulis sebagai arah pengembangan, sedangkan besar galatnya tetap dibatasi dengan cara Bab 11. Latihan: tuliskan arah pengembangan untuk (1 + x)^{1/3} sampai orde tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Taylor beserta bentuk sisanya, syarat kekonvergenan, dan deret pangkat secara umum menjadi milik Buku 32 Bab 7, sedangkan operasi pada deret menjadi milik Buku 31; keduanya tidak dibangun di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi penutup isi bab ini. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret Taylor dan sisa.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 batas antara hampiran dan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret tak hingga sama dengan fungsinya hanya dari beberapa suku yang cocok, padahal kesamaan itu menuntut pembuktian kekonvergenan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pola deret yang berhenti karena turunan menjadi nol</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: pola deret yang berhenti karena turunan menjadi nol dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang deretnya berhenti pada orde tertentu, lalu menjelaskan mengapa pola umumnya tidak berlanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh polinomial yang turunannya nol setelah orde tertentu</li>
    <li>Kesimpulan bahwa deretnya berhingga dan sama dengan fungsinya</li>
    <li>Contoh x³ di a = 0 yang berhenti pada orde tiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret yang berhenti adalah deret yang sukunya menjadi nol setelah orde tertentu. Keadaan itu terjadi pada polinomial, karena turunannya lenyap setelah orde yang sama dengan derajatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan berurutan, lalu periksa orde tempat turunannya menjadi nol, kemudian simpulkan deretnya berhingga, misalnya x³ memberi 0 + 0 + 0 + x³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x³ di a = 0 hanya memuat satu suku, yaitu x³, sehingga hampirannya tepat sama dengan fungsinya di mana pun. Latihan: tuliskan deret x⁴ − 2x di a = 0 dan tentukan ordenya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada polinomial; fungsi yang deretnya berhenti karena sebab lain tidak dibahas karena memerlukan alat Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menegaskan bahwa deret Taylor adalah kelanjutan pola, bukan rumus baru. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 deret Taylor dan Maclaurin.<em>Calculus Volume 2</em>, OpenStax (2016), §6.3 deret berhingga pada polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret polinomial salah karena banyak sukunya nol, padahal nol itu memang bagian dari polanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterbatasan Aproksimasi Linear dan Titik Gagalnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis kapan pendekatan linear kehilangan akurasinya: linearisasi di titik datar atau titik belok tetap sah bagi fungsi terdiferensialkan, sementara yang bisa gagal adalah target akurasi, galat relatif, atau radius pemakaian yang terlalu jauh dari titik sentuh.</p>

  <details>
  <summary><h3>A. Membedakan keabsahan hampiran dari ketelitiannya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membedakan keabsahan hampiran dari ketelitiannya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hampiran yang sah tetapi tidak teliti dari hampiran yang tidak sah, lalu memberi contoh masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keabsahan: hampiran linear selalu ada bila turunannya ada</li>
    <li>Ketelitian: bergantung pada jarak, kelengkungan, dan target akurasi</li>
    <li>Contoh linearisasi di titik belok yang sah tetapi sangat kasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keabsahan hampiran adalah sifat bahwa garis singgung memang ada di titik sentuh, sedangkan ketelitiannya adalah seberapa dekat hampiran itu dengan fungsi pada jarak tertentu. Keduanya dinilai terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa keberadaan turunan di titik sentuh untuk menetapkan keabsahan, lalu hitung galat pada jarak yang dipakai, kemudian nilai ketelitiannya, misalnya linearisasi x³ di 0 sah tetapi galatnya x³ pada jarak x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: linearisasi f(x) = x³ di a = 0 sah karena turunannya ada, tetapi galat pada x = 0,5 mencapai 0,125 sehingga tidak teliti. Latihan: periksa keabsahan dan ketelitian linearisasi x⁴ di a = 0 pada x = 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membedakan kedua penilaian itu; pembahasan bentuk kurva di titik belok sudah ada pada Buku 06 Bab 4 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab E dan menjadi kerangka Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 keterbatasan hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran tidak sah karena galatnya besar, padahal yang gagal hanyalah target ketelitiannya.</p>

  </details>

  <details>
  <summary><h3>B. Titik datar: hampiran linear tidak memberi arah perubahan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji titik datar: hampiran linear tidak memberi arah perubahan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa hampiran linear di titik dengan kemiringan nol tidak mampu memperkirakan arah perubahan, lalu menentukan apa yang masih dapat disimpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran linear yang berupa tetapan di titik datar</li>
    <li>Arah perubahan yang ditentukan oleh turunan kedua, bukan turunan pertama</li>
    <li>Contoh f(x) = x² di a = 0 dan f(x) = x³ di a = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik datar adalah titik dengan f′ = 0, sehingga hampiran linearnya berupa tetapan. Pada keadaan itu arah perubahan tidak terbaca dari hampiran linear, tetapi dapat dibaca dari turunan kedua atau dari bentuk kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f′, lalu periksa apakah nol di titik sentuh, kemudian periksa f″ untuk menetapkan arah, misalnya x² di 0 memberi L(x) = 0 dengan f″ = 2 &gt; 0 sehingga kurvanya naik di kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² di a = 0 memberi hampiran 0 dan galat x², sedangkan x³ di a = 0 memberi hampiran 0 dan fungsi yang naik di kedua sisi dengan titik belok. Latihan: tentukan hampiran linear x⁴ di a = 0 dan jelaskan bentuk galatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntun pembaca ke hampiran kuadrat secara rinci; hampiran itu sudah dibahas pada Bab 11 dan hanya disebut sebagai jalan keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi bahan Subbab C. Sumber: Boelkins, Austin, dan Schlicker,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Active Calculus</em> 2e (2025), §1.8 hampiran linear di titik stasioner.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak berubah karena hampirannya tetapan, padahal fungsinya berubah dengan orde lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Radius pemakaian hampiran dan cara menetapkannya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji radius pemakaian hampiran dan cara menetapkannya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan radius pemakaian sebuah hampiran linear berdasarkan target akurasi, lalu memeriksanya dengan batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti radius pemakaian: jarak terjauh yang masih memenuhi target</li>
    <li>Penetapan melalui batas galat (M/2)(x − a)²</li>
    <li>Contoh radius untuk √(1 + x) dengan target galat 10⁻³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius pemakaian adalah jarak terjauh dari titik sentuh tempat hampiran masih memenuhi target akurasi. Nilainya ditetapkan dengan menyelesaikan ketaksamaan batas galat terhadap jarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan target galat, lalu susun batas galat sebagai fungsi jarak, kemudian selesaikan ketaksamaannya, misalnya batas (1/8)x² ≤ 10⁻³ memberi |x| ≤ 0,089.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk √(1 + x) dengan target 10⁻³ radiusnya sekitar 0,089, sehingga x = 0,1 sudah di luar radius itu. Latihan: tentukan radius pemakaian hampiran ln(1 + x) ≈ x dengan target 10⁻².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai batas galat orde dua; penentuan radius untuk hampiran orde tinggi memakai Bab 11 dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas galat Bab 3 Subbab B dan menjadi hasil utama bab ini. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 radius pemakaian hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan radius dari selisih yang tampak kecil pada gambar, padahal radius harus berasal dari target akurasi yang dinyatakan.</p>

  </details>

  <details>
  <summary><h3>D. Target akurasi, galat relatif, dan pemilihan ukuran galat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji target akurasi, galat relatif, dan pemilihan ukuran galat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ukuran galat yang sesuai dengan target akurasi, lalu menjelaskan akibat pemilihan yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target akurasi mutlak versus target akurasi relatif</li>
    <li>Kasus ketika galat absolut kecil tetapi galat relatif besar</li>
    <li>Contoh nilai fungsi yang sangat kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran galat yang dipilih menentukan cara menilai keberhasilan hampiran. Untuk besaran yang nilainya besar, galat absolut lebih bermakna; untuk besaran yang nilainya kecil, galat relatif lebih bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa besarnya nilai yang dihampiri, lalu pilih ukuran galat yang sesuai, kemudian nilai hasilnya, misalnya sin(0,001) dengan galat absolut 10⁻⁹ tetap bergalat relatif 10⁻⁶.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran sin x ≈ x di x = 0,001 memberi galat absolut sekitar 1,7 × 10⁻¹⁰, yaitu galat relatif sekitar 1,7 × 10⁻⁷ yang jauh lebih kecil. Latihan: tentukan ukuran galat yang sesuai untuk menghampiri ln(1,0001).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas target akurasi statistika; yang dipakai hanya ukuran galat absolut dan relatif seperti pada Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab A dan menjadi bahan Subbab E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 ukuran galat pada hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai galat absolut untuk besaran kecil, sehingga hampiran yang sebenarnya sangat teliti dinilai buruk.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran linear pada fungsi dengan turunan tak terbatas</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: hampiran linear pada fungsi dengan turunan tak terbatas dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika hampiran linear tidak dapat disusun karena turunannya tak terbatas, lalu menentukan langkah pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh f(x) = x^{2/3} di a = 0 yang turunannya tak terbatas</li>
    <li>Kesimpulan bahwa hampiran linear tidak ada di titik itu</li>
    <li>Langkah pengganti: memilih titik sentuh lain atau memakai pendekatan berorde pecahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan tak terbatas di titik sentuh membuat hampiran linear tidak dapat disusun, karena kemiringannya tidak berhingga. Pada keadaan itu titik sentuh harus digeser, atau hampiran diganti dengan bentuk lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah turunan terbatas di titik sentuh, lalu bila tidak geser titiknya, kemudian susun hampirannya, misalnya x^{2/3} harus dihampiri dari a = 1 dan bukan dari 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran x^{2/3} di a = 1 memberi L(x) = 1 + (2/3)(x − 1), yang tidak dapat dipakai untuk x di dekat nol. Latihan: periksa apakah √x dapat dihampiri secara linear di a = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada penggeseran titik sentuh; hampiran berorde pecahan tidak dibahas karena berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menegaskan bahwa keabsahan hampiran menuntut keberadaan turunan yang berhingga. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 hampiran di titik dengan turunan tak terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menyusun hampiran linear di titik dengan turunan tak terbatas, sehingga kemiringannya ditulis sebagai bilangan besar yang tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum Penulisan Galat dan Notasi Diferensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan penulisan batas galat, salah tanda, dan tertukarnya diferensial dengan selisih terhingga. Kesalahan semacam ini jarang merusak gagasan, tetapi membuat hasil tidak dapat diperiksa, sehingga perbaikannya terutama menyangkut kerapian penulisan.</p>

  <details>
  <summary><h3>A. Menulis batas galat sebagai galat yang pasti terjadi</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menulis batas galat sebagai galat yang pasti terjadi dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penulisan batas galat dari penulisan galat yang terukur, lalu menyusun kalimat yang benar untuk masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata yang tepat: “paling besar” untuk batas dan “sekitar” untuk galat terukur</li>
    <li>Kesalahan lazim: menulis galat = batas</li>
    <li>Contoh penulisan batas dan galat sebenarnya pada satu hampiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan batas galat menuntut kata yang menyatakan jaminan, sedangkan penulisan galat terukur menuntut kata yang menyatakan perkiraan. Mencampur keduanya membuat hasil tidak dapat dibedakan mana yang dijamin dan mana yang diukur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan apakah angka yang ditulis berasal dari batas atau dari pengukuran, lalu pilih kata yang sesuai, kemudian periksa apakah kalimatnya masih benar bila galatnya berubah, misalnya “galat paling besar 0,0012” dan “galat sekitar 0,0011”.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada hampiran √(1 + 0,1) batas galatnya 0,00125 dan galat sebenarnya 0,00119, sehingga penulisan yang tepat membedakan keduanya. Latihan: perbaiki kalimat “galatnya 0,00125” pada laporan hampiran itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyangkut penulisan; perhitungan batas dan galatnya sendiri sudah dibahas pada Bab 3 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 3 Subbab D dan menjadi butir pertama daftar periksa Subbab E. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.2 penulisan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas sebagai galat yang pasti terjadi, sehingga laporan tampak memberi jaminan yang sebenarnya tidak ada.</p>

  </details>

  <details>
  <summary><h3>B. Mencampur dx dengan Δx dan dy dengan Δy</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji mencampur dx dengan δx dan dy dengan δy dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penulisan dx dan Δx, lalu menjelaskan kapan masing-masing dipakai pada perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>dx sebagai perubahan kecil yang dipakai dalam diferensial</li>
    <li>Δx sebagai perubahan sebenarnya yang berhingga</li>
    <li>Contoh y = x² dengan dx = 0,02 dan Δy = 0,1204</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>dx adalah perubahan kecil yang dipakai di dalam rumus diferensial, sedangkan Δx adalah perubahan sebenarnya yang dapat berhingga. Pada perhitungan nyata keduanya sering bernilai sama, tetapi perannya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan apakah perubahan itu dipakai sebagai masukan rumus atau sebagai selisih terukur, lalu pilih lambangnya, kemudian periksa hasilnya, misalnya dy = f′(x)dx tetapi Δy dihitung dari nilai fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada y = x² dengan perubahan 0,02 diperoleh dy = 0,12 dan Δy = 0,1204, sehingga selisihnya 0,0004 adalah galat hampirannya. Latihan: hitung dy dan Δy untuk y = x³ dari 2 ke 2,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dx sebagai bentuk diferensial dalam integral; pemakaian itu berada di buku lanjutan dan tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 2 Subbab B dan menjadi butir kedua daftar periksa Subbab E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 perbedaan diferensial dan selisih terhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan Δy sebagai dy pada hasil pengukuran, sehingga selisih hampiran dan kenyataan tidak pernah terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan tanda pada galat dan pada batas galat</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kesalahan tanda pada galat dan pada batas galat dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan tanda pada penulisan galat, lalu memperbaikinya dengan memakai nilai mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sebagai selisih bertanda dan sebagai jarak</li>
    <li>Kewajiban nilai mutlak pada batas galat</li>
    <li>Contoh galat −0,03 yang ditulis sebagai batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat dapat ditulis bertanda untuk menunjukkan arah penyimpangan, tetapi batas galat selalu berupa bilangan tak negatif karena menyatakan jarak. Mencampur keduanya membuat batas dapat bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan apakah angka itu menyatakan arah atau jarak, lalu pakai tanda hanya untuk arah, kemudian pakai nilai mutlak untuk batas, misalnya galat −0,03 berarti hampiran terlalu kecil sebesar 0,03.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penulisan “galat ≤ −0,03” tidak bermakna sebagai batas, sedangkan “galat = −0,03 dengan besar 0,03” bermakna. Latihan: perbaiki penulisan “|galat| ≥ 0,02” pada laporan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang sifat nilai mutlak yang sudah dibahas pada Buku 01 Bab 3; yang ditekankan hanya pemakaiannya pada penulisan galat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi butir ketiga daftar periksa Subbab E. Sumber: Strang dan Herman,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Calculus Volume 1</em>, OpenStax (2016), §4.2 penulisan galat bertanda dan tak bertanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas galat negatif, sehingga pernyataannya tidak lagi menyatakan jaminan apa pun.</p>

  </details>

  <details>
  <summary><h3>D. Menulis notasi orde galat secara berlebihan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menulis notasi orde galat secara berlebihan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai notasi orde galat secara tepat, lalu menghindari pemakaian yang menyiratkan ketelitian yang tidak ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti O(x²) yang hanya menyatakan laju, bukan besaran</li>
    <li>Kesalahan lazim: menulis galat = O(x²) lalu memperlakukannya sebagai angka</li>
    <li>Contoh penulisan yang tepat pada hampiran fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi orde menyatakan laju penyusutan galat, bukan besar galatnya. Menuliskannya sebagai angka membuat pembaca mengira ada jaminan kuantitatif padahal tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan apakah yang dibutuhkan besaran atau laju, lalu pakai notasi orde hanya untuk laju, kemudian pakai batas galat untuk besaran, misalnya “galat berorde x²” dan “galat paling besar 0,0012”.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penulisan “galat = O(x²) = 0,01” keliru, sedangkan “galat berorde x² dan pada x = 0,1 besarnya 0,00119” tepat. Latihan: perbaiki kalimat “galatnya O(x³), yaitu 0,002”.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyangkut ketepatan penulisan; penurunan orde galat sudah dibahas pada Bab 4 dan tidak diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 Subbab D dan Bab 4 Subbab B, lalu menjadi butir keempat daftar periksa Subbab E. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 pemakaian notasi orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai notasi orde sebagai pengganti angka, sehingga laporan tidak memuat jaminan yang dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa dan latihan memperbaiki laporan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji daftar periksa dan latihan memperbaiki laporan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa lima butir pada sebuah laporan hampiran, lalu memperbaiki kesalahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima butir periksa: kata batas, lambang dx dan Δx, tanda, notasi orde, dan satuan</li>
    <li>Latihan memperbaiki laporan yang sengaja dibuat salah</li>
    <li>Pencatatan kesalahan yang paling sering muncul pada laporan sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa laporan adalah rangkaian lima pertanyaan yang dijawab sebelum laporan diserahkan. Setiap butir merujuk satu kesalahan penulisan yang sudah dibahas pada subbab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jawab kelima butir secara tertulis, lalu cocokkan dengan laporan, kemudian perbaiki ketidakcocokannya, misalnya butir satuan menuntut satuan cm³ pada hasil taksiran isi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan “galat ≤ 0,0012 dengan dy = 0,12” lolos daftar periksa bila kata batas dan lambang diferensialnya sudah tepat. Latihan: perbaiki laporan yang menulis “Δy = dy = 1,5” untuk perubahan isi kubus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada penulisan laporan hampiran; kesalahan hitungan itu sendiri diperiksa melalui langkah-langkah pada Bab 3 sampai Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menjadi bekal pemeriksaan Bab 18 serta Bab 19. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 pemeriksaan penulisan hasil hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan daftar periksa secara lisan tanpa menuliskannya, sehingga butir yang terlewat tidak pernah ketahuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum alur dari pendekatan linear sampai teorema nilai rata-rata beserta kapan tiap alat dipakai. Isinya bukan ringkasan definisi, melainkan peta keputusan: pertanyaan apa yang dijawab alat mana, dan kesalahan apa yang muncul bila alatnya tertukar.</p>

  <details>
  <summary><h3>A. Peta alat: hampiran, batas galat, ketaksamaan, dan teorema</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji peta alat: hampiran, batas galat, ketaksamaan, dan teorema dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan empat kelompok alat buku ini ke pertanyaan yang dijawabnya, lalu memilih alat yang tepat untuk satu pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran linear dan diferensial untuk menaksir nilai atau perubahan</li>
    <li>Batas galat dan ketaksamaan untuk menjamin ketelitian</li>
    <li>Teorema nilai rata-rata dan konsekuensinya untuk membuktikan sifat fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta alat adalah daftar yang menghubungkan setiap kelompok alat dengan jenis pertanyaan yang dijawabnya. Peta itu mencegah pemakaian alat yang sah tetapi tidak menjawab pertanyaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis pertanyaannya, yaitu menaksir, menjamin, atau membuktikan, lalu pilih kelompok alatnya, kemudian jalankan langkah bakunya, misalnya pertanyaan “seberapa teliti” dijawab oleh batas galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan tentang nilai √(4,1) dijawab hampiran linear, pertanyaan tentang ketelitiannya dijawab batas galat, dan pertanyaan tentang arah fungsi dijawab turunan. Latihan: tentukan alat untuk pertanyaan “apakah ln(1 + x) selalu di bawah x”.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang rincian setiap alat; peta ini hanya menunjukkan tempatnya, dan rinciannya tetap berada pada bab masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 sampai Bab 11 dan menjadi kerangka Subbab B sampai E. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), Bab 1 peta alat aproksimasi dan analisis galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran untuk menjawab pertanyaan tentang jaminan, sehingga hasilnya berupa angka tanpa batas kesalahan.</p>

  </details>

  <details>
  <summary><h3>B. Alur kerja lengkap satu soal hampiran</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji alur kerja lengkap satu soal hampiran dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur kerja lima langkah untuk satu soal hampiran, mulai dari pemilihan titik sentuh sampai pelaporan batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah satu sampai lima: titik sentuh, hampiran, galat, batas, dan laporan</li>
    <li>Pemeriksaan akhir bahwa batas galat tidak dilampaui</li>
    <li>Contoh alur lengkap untuk √(26)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja hampiran adalah urutan lima langkah yang dijalankan pada setiap soal hampiran. Urutan itu memastikan soal tidak berhenti pada angka tanpa keterangan ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik sentuh terdekat yang mudah dihitung, lalu susun hampirannya, kemudian hitung galat dan batasnya, dan tutup dengan laporan, misalnya √26 dari a = 25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √26 dihampiri dari a = 25 dengan L(x) = 5 + (x − 25)/10 sehingga L(26) = 5,1, sedangkan nilai sebenarnya 5,09902 dan batas galat pada selang itu 0,01. Latihan: jalankan alur yang sama untuk ln 1,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah langkah lain; alur ini sudah mencakup kelima langkah yang dituntut buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menjadi contoh baku Subbab C sampai E. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 alur kerja hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada langkah kedua, sehingga hasilnya berupa angka tanpa keterangan ketelitian maupun batasnya.</p>

  </details>

  <details>
  <summary><h3>C. Alur kerja lengkap satu soal pembuktian</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji alur kerja lengkap satu soal pembuktian dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur kerja empat langkah untuk soal pembuktian ketaksamaan atau kemonotonan, mulai dari fungsi bantu sampai kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah satu sampai empat: fungsi bantu, titik awal, tanda turunan, kesimpulan</li>
    <li>Pemeriksaan selang keberlakuan sebelum menyimpulkan</li>
    <li>Contoh alur lengkap untuk e^x ≥ 1 + x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja pembuktian adalah urutan empat langkah yang dijalankan pada soal yang menuntut bukti, bukan taksiran. Urutan itu memastikan kesimpulan selalu disertai selang keberlakuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi bantu, lalu periksa nilainya di titik awal, kemudian periksa tanda turunannya, dan tutup dengan kesimpulan berselang, misalnya e^x − 1 − x ≥ 0 untuk semua x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membuktikan e^x ≥ 1 + x, fungsi bantu e^x − 1 − x bernilai nol di 0, turunannya e^x − 1 berganti tanda di 0, sehingga ketaksamaannya berlaku untuk semua x. Latihan: jalankan alur yang sama untuk ln(1 + x) ≤ x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berbatas pada ketaksamaan satu fungsi bantu; soal yang menuntut lebih dari satu fungsi bantu dikerjakan bertahap dengan pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 8 Subbab A dan menjadi contoh baku Subbab D. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 alur pembuktian ketaksamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketaksamaan tanpa menyebut selangnya, sehingga pernyataannya salah di luar selang itu.</p>

  </details>

  <details>
  <summary><h3>D. Memilih antara menghampiri, menjamin, dan membuktikan</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji memilih antara menghampiri, menjamin, dan membuktikan dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara tiga sikap kerja, yaitu menghampiri, menjamin, dan membuktikan, lalu menjelaskan akibat pemilihan yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghampiri: menghasilkan angka dengan galat yang dilaporkan</li>
    <li>Menjamin: menghasilkan batas yang berlaku untuk semua titik</li>
    <li>Membuktikan: menghasilkan pernyataan yang berlaku di seluruh selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga sikap kerja itu berbeda hasilnya. Menghampiri memberi satu angka, menjamin memberi batas, dan membuktikan memberi pernyataan umum, sehingga pertukaran di antaranya mengubah sifat hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apa yang diminta soal, lalu pilih sikap kerjanya, kemudian periksa apakah hasilnya sesuai bentuk yang diminta, misalnya soal yang meminta bukti tidak dapat dijawab dengan satu angka hampiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal “taksir √26” dijawab dengan 5,099, soal “jamin ketelitiannya” dijawab dengan batas 0,01, dan soal “buktikan √(1 + x) ≤ 1 + x/2” dijawab dengan fungsi bantu. Latihan: tentukan sikap kerja untuk soal “periksa apakah sin x ≤ x pada [0, 1]”.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang menuntut ketiga sikap sekaligus; soal semacam itu dikerjakan bertahap dan tidak ditambah di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi bahan daftar keputusan Subbab E. Sumber: Nocedal dan Wright,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Optimization</em> 2e, Springer (2006), Bab 1 perbedaan taksiran, jaminan, dan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab soal pembuktian dengan satu contoh angka, sehingga pernyataannya tidak berlaku umum.</p>

  </details>

  <details>
  <summary><h3>E. Daftar keputusan dan pemeriksaan akhir</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji daftar keputusan dan pemeriksaan akhir dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai daftar keputusan enam butir untuk memilih alat dan memeriksa hasil, lalu menjalankannya pada satu soal campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam butir: jenis pertanyaan, titik sentuh, target akurasi, selang, alat, dan bentuk laporan</li>
    <li>Pemeriksaan akhir bahwa hasil sesuai bentuk yang diminta</li>
    <li>Contoh penerapan daftar itu pada satu soal campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar keputusan adalah rangkaian enam pertanyaan yang dijawab sebelum pekerjaan dimulai. Daftar itu menggabungkan pemilihan alat dengan penetapan selang dan bentuk laporan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis pertanyaannya, lalu tetapkan titik sentuh dan target akurasi bila perlu, kemudian tetapkan selang dan alatnya, dan terakhir tentukan bentuk laporannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal “taksir ln 1,05 dan jamin ketelitiannya” memilih hampiran linear dengan titik sentuh 1, target 10⁻³, selang [1; 1,1], dan laporan berisi batas galat. Latihan: jalankan daftar keputusan untuk soal “buktikan x − x³/6 ≤ sin x pada [0, 1]”.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah butir lain; keenam butir itu sudah mencakup seluruh keputusan yang dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi bekal Bab 19. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.1 pemeriksaan akhir pekerjaan analisis.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati butir target akurasi, sehingga hasil akhirnya tidak dapat dinilai memadai atau tidak.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal yang tidak dapat dijawab oleh alat mana pun dalam buku ini</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: soal yang tidak dapat dijawab oleh alat mana pun dalam buku ini dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan soal yang menuntut alat di luar cakupan buku ini, lalu menyebutkan ke mana soal itu diarahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh soal yang menuntut bentuk sisa Taylor untuk sembarang orde</li>
    <li>Contoh soal yang menuntut bukti formal epsilon-delta</li>
    <li>Pengarahan ke Buku 32 dan Buku 39</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan buku adalah kumpulan soal yang tidak dapat dijawab dengan alat yang dibangun di sini. Mengetahuinya penting agar pekerjaan tidak berhenti tanpa arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah soal menuntut jaminan orde tinggi atau bukti formal, lalu bila ya arahkan ke buku yang memuat alatnya, kemudian jelaskan alasannya, misalnya soal bentuk sisa orde lima diarahkan ke Buku 32.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal “batasi galat hampiran orde lima” tidak dapat dijawab dengan Bab 11 karena bentuk sisa umum ada di Buku 32, sedangkan bukti epsilon-delta ada di Buku 39. Latihan: arahkan soal “buktikan setiap fungsi kontinu di selang tertutup mencapai nilai maksimum” ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengarahan; isi buku tujuan tidak dijelaskan di sini karena menjadi cakupan buku itu sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menegaskan batas cakupan yang sudah dinyatakan pada awal buku. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §11.10 batas antara hampiran bertingkat dan teorema Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan alat dari buku ini pada soal yang menuntutnya lebih, sehingga hasilnya berupa bukti yang tidak lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Memilih Aproksimasi yang Tepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan beberapa tingkat aproksimasi pada satu masalah nyata dan menentukan pilihan yang paling efisien. Spesifikasi kasusnya ditetapkan lebih dahulu, yaitu satu acuan analitik sebagai pembanding verifikasi hasil aproksimasi, sehingga penutup buku ini berakhir pada satu keputusan yang dapat diperiksa.</p>

  <details>
  <summary><h3>A. Spesifikasi kasus dan acuan analitik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji spesifikasi kasus dan acuan analitik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan spesifikasi kasus pemilihan aproksimasi, yaitu besaran yang ditaksir, target akurasi, dan acuan analitiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan besaran yang ditaksir dan target akurasinya</li>
    <li>Penetapan acuan analitik sebagai pembanding</li>
    <li>Contoh penaksiran √(1,2) dengan target galat 10⁻⁴</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi kasus adalah penetapan lebih dahulu apa yang ditaksir dan dengan ketelitian berapa. Acuan analitik adalah nilai yang dianggap benar dan dipakai untuk memeriksa hasil hampiran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan besarannya, lalu tetapkan target akurasinya, kemudian pilih acuan yang dapat dihitung dengan teliti, misalnya √(1,2) dengan acuan 1,0954451.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1,2) ditaksir dengan target galat 10⁻⁴ dan acuan analitik 1,0954451 dari perangkat hitung yang teliti. Latihan: tetapkan spesifikasi untuk ln 1,3 dan tuliskan acuannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menetapkan spesifikasi; perhitungan acuan dengan perangkat tidak dibahas karena bukan inti persoalan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai daftar keputusan Bab 18 Subbab E dan menjadi dasar Subbab B sampai F. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 acuan analitik dan verifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih acuan dari hampiran yang sedang diuji, sehingga pemeriksaan menjadi berputar.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan tingkat aproksimasi pada satu titik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji membandingkan tingkat aproksimasi pada satu titik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan galat hampiran linear, kuadrat, dan kubik pada satu titik, lalu memilih tingkat yang memenuhi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan galat ketiga tingkat pada titik yang sama</li>
    <li>Pemilihan tingkat terkecil yang memenuhi target</li>
    <li>Contoh √(1,2) pada tiga tingkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan tingkat adalah kegiatan menghitung beberapa hampiran pada satu titik dengan target yang sama. Tingkat dipilih sekecil mungkin, yaitu tingkat terkecil yang galatnya sudah di bawah target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hampiran setiap tingkat, lalu hitung galatnya terhadap acuan, kemudian pilih tingkat terkecil yang memenuhi target, misalnya untuk target 10⁻⁴ tingkat kuadrat sudah cukup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1,2) memberi galat sekitar 0,00466 pada hampiran linear, 0,000163 pada kuadrat, dan 0,0005 pada kubik dengan suku x³ bertanda keliru. Latihan: bandingkan tiga tingkat untuk ln 1,3 dengan target 10⁻³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membandingkan tingkat satu sampai tiga; tingkat lebih tinggi menuntut teorema Taylor dan menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 11 Subbab A dan B serta Subbab A bab ini, lalu menjadi bahan Subbab C. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 perbandingan tingkat hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tingkat tertinggi tanpa alasan, padahal tingkat yang lebih rendah sudah memenuhi target.</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan radius pemakaian untuk target yang dipilih</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji menetapkan radius pemakaian untuk target yang dipilih dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan radius pemakaian hampiran terpilih pada target akurasi kasus ini, lalu memeriksanya terhadap titik yang hendak dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan batas galat sebagai fungsi jarak</li>
    <li>Penyelesaian ketaksamaan untuk memperoleh radius</li>
    <li>Contoh radius untuk tingkat kuadrat dengan target 10⁻⁴</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius pemakaian pada kasus ini adalah jarak terjauh yang masih memenuhi target 10⁻⁴. Radius itu ditetapkan dari batas galat tingkat terpilih, bukan dari tingkat lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas galat tingkat terpilih, lalu selesaikan ketaksamaannya terhadap jarak, kemudian periksa apakah titik yang dihitung berada di dalam radius itu, misalnya jarak 0,2 masih memenuhi target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tingkat kuadrat √(1 + x) dengan batas M = 3/8, target 10⁻⁴ tercapai bila |x| ≤ 0,086, sehingga x = 0,2 memerlukan tingkat kubik. Latihan: tentukan radius tingkat kubik untuk target 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai batas galat tingkat tiga; penetapan radius untuk orde lebih tinggi memakai pola yang sama dengan bentuk sisa Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 16 Subbab C dan menjadi bahan keputusan Subbab D. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 radius pemakaian pada target akurasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan radius dari galat sebenarnya di satu titik, sehingga radiusnya terlalu kecil atau terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Memilih pilihan paling efisien beserta alasannya</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji memilih pilihan paling efisien beserta alasannya dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat hampiran yang paling efisien untuk kasus ini, lalu menuliskan alasannya secara singkat dan dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria efisiensi: tingkat terkecil yang memenuhi target pada radius yang dibutuhkan</li>
    <li>Perbandingan biaya hitung antar-tingkat</li>
    <li>Contoh keputusan akhir untuk √(1,2) dengan target 10⁻⁴</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi hampiran adalah perbandingan antara ketelitian yang dicapai dan usaha hitung yang diperlukan. Hampiran paling efisien adalah yang memenuhi target dengan tingkat dan usaha paling kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan tingkat yang memenuhi target, lalu bandingkan usaha hitungnya, kemudian pilih yang paling sederhana, misalnya tingkat kuadrat dipilih karena hanya menuntut satu turunan kedua tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk √(1,2) dengan target 10⁻⁴, tingkat kuadrat memenuhi target dan hanya menuntut nilai f″ di titik sentuh, sehingga dipilih tanpa perlu tingkat kubik. Latihan: tentukan pilihan efisien untuk ln 1,3 dengan target 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas biaya hitung perangkat secara rinci; biaya diukur dari banyaknya turunan yang harus dihitung, bukan dari waktu komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C dan menjadi keputusan akhir kasus. Sumber: Nocedal dan Wright,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Numerical Optimization</em> 2e, Springer (2006), Bab 1 pertimbangan efisiensi pada aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tingkat tertinggi karena dianggap selalu lebih akurat, padahal targetnya sudah terpenuhi pada tingkat lebih rendah.</p>

  </details>

  <details>
  <summary><h3>E. Memverifikasi hasil terhadap acuan analitik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji memverifikasi hasil terhadap acuan analitik dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hampiran terpilih terhadap acuan analitik, lalu menyatakan hasilnya beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan hasil hampiran dengan acuan</li>
    <li>Pernyataan hasil beserta batas galat dan satuannya</li>
    <li>Pemeriksaan bahwa batas galat memang tidak dilampaui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi terhadap acuan adalah langkah terakhir yang memastikan hampiran terpilih benar-benar memenuhi target. Hasilnya dinyatakan sebagai nilai hampiran beserta batas galatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hampiran terpilih, lalu bandingkan dengan acuan, kemudian nyatakan hasilnya beserta batas galat, misalnya 1,0954 dengan batas 0,0002.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hampiran kuadrat √(1,2) memberi 1,095375, sedangkan acuannya 1,0954451 sehingga galatnya 0,00007 dan batas yang dinyatakan 0,0002 memang tidak dilampaui. Latihan: verifikasi hampiran ln 1,3 yang Anda pilih.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai perbandingan langsung dengan acuan; analisis galat yang lebih rinci sudah dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menjadi bahan Subbab F. Sumber: Stewart, Clegg, dan Watson,  Pembanding: Strang dan Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §4.2 aproksimasi linear dan diferensial.<em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 verifikasi hasil hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan batas galat lebih kecil daripada galat sebenarnya, sehingga jaminannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: target yang tidak dapat dicapai dengan tingkat tiga</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji kasus batas: target yang tidak dapat dicapai dengan tingkat tiga dengan batas syarat dan verifikasi numerik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan keadaan ketika target akurasi tidak tercapai pada tingkat tiga di dalam radius yang dibutuhkan, lalu menentukan jalan keluar yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh target 10⁻¹² dengan radius 0,5</li>
    <li>Jalan keluar: menambah tingkat, memperkecil radius, atau memakai acuan lain</li>
    <li>Pernyataan batas cakupan buku pada keadaan itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target yang tidak tercapai adalah keadaan ketika batas galat tingkat tiga masih di atas target di dalam radius yang dibutuhkan. Pada keadaan itu pilihannya menambah tingkat, memperkecil radius, atau mengakui soal itu di luar cakupan buku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung batas galat tingkat tiga pada radius yang diminta, lalu bandingkan dengan target, kemudian tentukan jalan keluarnya, misalnya target 10⁻¹² menuntut tingkat jauh lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target 10⁻¹² pada radius 0,5 tidak tercapai dengan tingkat tiga, sehingga soal itu diarahkan ke Buku 32 untuk bentuk sisa umum. Latihan: tentukan tingkat yang diperlukan untuk target 10⁻⁸ pada radius 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada pengarahan; penambahan tingkat secara umum menuntut teorema Taylor dan menjadi bahan Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup buku dengan keputusan yang jujur tentang batas alat yang dibangun. Sumber: Burden, Faires, dan Burden,  Pembanding: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.10 aproksimasi linear dan diferensial.<em>Numerical Analysis</em> 10e, Cengage (2016), §1.3 batas ketelitian metode aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan tingkat tiga untuk target yang jauh lebih kecil, sehingga laporan menjanjikan ketelitian yang tidak dicapai.</p>

  </details>

</details>
