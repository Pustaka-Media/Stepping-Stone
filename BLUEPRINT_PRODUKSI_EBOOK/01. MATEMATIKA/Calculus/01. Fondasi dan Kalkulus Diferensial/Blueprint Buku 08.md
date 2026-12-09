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

<details>
<summary><h2>Bab 2: Aproksimasi Linear dan Diferensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pendekatan f(x) di sekitar titik sentuh serta menafsirkan diferensial sebagai perubahan kecil nilai fungsi. Batasnya jelas: pembangunan hanya sejauh teorema nilai rata-rata orde satu, tanpa deret umum yang menjadi milik buku lanjutan.</p>

  <details>
  <summary><h3>A. Garis singgung sebagai hampiran terbaik di sekitar titik sentuh</h3></summary>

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
  <p>Subbab ini memakai garis singgung Buku 04 Bab 13 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik sentuh yang jauh dari titik hitung, sehingga selisihnya besar dan hampirannya tidak lagi memadai.</p>

  </details>

  <details>
  <summary><h3>B. Diferensial sebagai perubahan kecil nilai fungsi</h3></summary>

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
  <p>Subbab ini memakai notasi turunan Buku 04 Bab 1 dan menjadi bahan Subbab C sampai E. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 diferensial dan taksiran perubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dy dengan Δy, sehingga galat hampirannya tidak pernah diperhitungkan.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran perubahan dan penerapannya pada pengukuran</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi contoh penerapan Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 taksiran perubahan dengan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa satuan, sehingga angkanya tidak dapat dibaca sebagai perubahan besaran nyata.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hampiran melalui nilai galat</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi bahan Bab 4 serta Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemeriksaan galat hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran salah karena galatnya tidak nol, padahal setiap hampiran mempunyai galat dan yang dinilai adalah besarnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hampiran linear di titik dengan kemiringan nol</h3></summary>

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
  <p>Subbab ini menutup Bab 2 dan menjadi peringatan agar ketelitian tidak disamakan dengan keabsahan. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §3.1 hampiran di titik stasioner.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hampiran tidak sah karena kemiringannya nol, padahal yang kurang hanyalah ketelitiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Ketaksamaan Nilai Mutlak dan Pembatasan Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai ketaksamaan nilai mutlak untuk membatasi besar galat aproksimasi linear pada selang di sekitar titik sentuh. Hasilnya bukan angka galat yang tepat, melainkan batas aman yang tidak akan dilampaui, dan batas semacam itulah yang dibutuhkan dalam pekerjaan terapan.</p>

  <details>
  <summary><h3>A. Ketaksamaan nilai mutlak yang dipakai berulang</h3></summary>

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
  <p>Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 ketaksamaan nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatasi setiap suku dengan nilai terbesar pada titik ujung yang berbeda, sehingga batas yang diperoleh terlalu ketat dan tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat hampiran linear pada satu selang</h3></summary>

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
  <p>Subbab ini memakai Subbab A dan menjadi hasil utama bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 batas galat hampiran linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai turunan kedua di titik sentuh saja sebagai M, padahal M harus batas pada seluruh selang yang dibahas.</p>

  </details>

  <details>
  <summary><h3>C. Memilih titik sentuh yang memperkecil batas galat</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi bahan Subbab D. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemilihan titik sentuh hampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik sentuh yang jauh hanya karena bilangannya bulat, sehingga batas galatnya membesar tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>D. Membaca batas galat sebagai jaminan, bukan perkiraan</h3></summary>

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
  <p>Subbab ini memakai Subbab B dan menjadi bahan Bab 11. Sumber: Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 batas galat dan galat sebenarnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas galat sebagai galat yang benar-benar terjadi, sehingga hasilnya dilaporkan terlalu pesimistis.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: selang yang memuat titik dengan turunan kedua tak terbatas</h3></summary>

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
  <p>Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 keterbatasan batas galat di dekat titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas galat yang memuat M tak berhingga, sehingga batasnya tidak memberi jaminan apa pun.</p>

  </details>

</details>
