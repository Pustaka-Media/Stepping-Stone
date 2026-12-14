<h1>Integral Garis dan Integral Permukaan Fungsi Skalar</h1>

<p><strong>Catatan:</strong> Batas: hanya fungsi skalar pada kurva dan permukaan; medan vektor, fluks, dan sirkulasi menjadi milik Buku 24 sampai Buku 28, sedangkan luas benda putar menjadi milik Buku 13.</p>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menutup integral skalar: kurva parametrik dan orientasinya, integral garis skalar beserta sifat dan pemotongan kurva, massa kawat, jembatan ke medan vektor yang didelegasikan ke Buku 24, permukaan parametrik, luas permukaan, integral permukaan pada grafik dan parameterisasi umum, orientasi dan pilihan normal, proyeksi pada bidang koordinat, massa selimut, pendahuluan aliran, kesalahan umum, peta keputusan, latihan terpadu garis dan permukaan, tinjauan terpadu, verifikasi hasil, serta studi kasus besaran campuran.</p>

<details>
<summary><h2>Bab 1: Tinjauan Kurva Parametrik dan Orientasi Kurva</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral garis; penilaiannya dibahas pada Bab 2 dan Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini mengulang penulisan kurva parametrik dan arah tempuh sebagai dasar integral garis.</p>

  <details>
  <summary><h3>A. Menuliskan kurva dengan satu parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kurva dengan satu parameter, lalu menyebutkan daerah asal parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r(t) = (x(t), y(t)) atau (x(t), y(t), z(t))</li>
    <li>Daerah asal parameter beserta batasnya</li>
    <li>Contoh garis dari (0, 0) ke (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva parametrik ditulis sebagai pasangan atau tripel fungsi satu parameter. Daerah asal parameternya menentukan potongan kurva yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan fungsi tiap koordinatnya, lalu tentukan batas parameternya, kemudian tuliskan kurvanya, misalnya garis dari (0, 0) ke (2, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis dari (0, 0) ke (2, 1) dapat ditulis r(t) = (2t, t) dengan 0 ≤ t ≤ 1. Latihan: tuliskan garis dari (1, 1) ke (3, 5). Kunci: r(t) = (1 + 2t, 1 + 4t) untuk 0 ≤ t ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang tidak satu-satu; bentuk seperti itu hanya disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai fungsi vektor Buku 15 Bab 3 dan garis lurus Buku 01 Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kurva tanpa batas parameter, sehingga potongan kurvanya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Orientasi dan arah tempuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi kurva, lalu menjelaskan pengaruh arah parameter terhadapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tempuh mengikuti pertambahan parameter</li>
    <li>Kurva yang sama dengan parameter terbalik</li>
    <li>Contoh lingkaran satuan berlawanan arah jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi kurva adalah arah tempuhnya ketika parameter bertambah. Membalik parameter menghasilkan kurva yang sama dengan orientasi berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah pertambahan parameternya, lalu tentukan arah tempuhnya, kemudian bandingkan dengan parameter terbalik, misalnya lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r(t) = (cos t, sin t) pada 0 ≤ t ≤ 2π menempuh lingkaran berlawanan arah jarum jam. Latihan: tentukan orientasi r(t) = (cos t, −sin t) pada 0 ≤ t ≤ 2π. Kunci: searah jarum jam, berawal di (1, 0) lalu melewati (0, −1) saat t = π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menempuh dirinya sendiri; bentuk itu dipecah pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sudut putar Buku 02 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orientasi tidak berpengaruh, padahal sebagian integral garis bergantung arah.</p>

  </details>

  <details>
  <summary><h3>C. Kurva halus dan titik singular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kehalusan kurva, lalu menemukan titik tempat turunannya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parameter yang tidak nol</li>
    <li>Titik singular dengan turunan nol</li>
    <li>Contoh r(t) = (t², t³) di t = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva halus memiliki turunan parameter yang tidak pernah nol. Titik dengan turunan nol disebut titik singular dan dikecualikan pada perhitungan panjang maupun integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan parameternya, lalu cari titik yang membuatnya nol, kemudian tentukan bagian kurva yang halus, misalnya r(t) = (t², t³).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva r(t) = (t², t³) memiliki turunan (2t, 3t²) yang nol di t = 0 sehingga titik asalnya singular. Latihan: periksa kehalusan r(t) = (t, t²) pada −1 ≤ t ≤ 1. Kunci: r′(t) = (1, 2t) ≠ (0, 0) untuk semua t, sehingga kurva halus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan titik singular secara formal; titik itu hanya dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan fungsi vektor Buku 16 Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kurva halus, sehingga titik singularnya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Panjang busur sebagai dasar integral garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang busur, lalu menjelaskan hubungannya dengan unsur ds.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus panjang busur dengan ‖r′(t)‖</li>
    <li>Unsur ds sebagai ‖r′(t)‖ dt</li>
    <li>Contoh panjang kurva r(t) = (t, t²) pada 0 ≤ t ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang busur dihitung dengan mengintegralkan panjang vektor turunannya. Unsur ds pada integral garis berasal dari besaran yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan parameternya, lalu hitung panjangnya, kemudian integralkan pada batas parameternya, misalnya r(t) = (t, t²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva r(t) = (t, t²) pada 0 ≤ t ≤ 1 memiliki panjang ∫₀¹ √(1 + 4t²) dt ≈ 1,479. Latihan: hitung panjang r(t) = (2t, 3t) pada 0 ≤ t ≤ 1. Kunci: ‖r′(t)‖ = √(4 + 9) = √13, sehingga panjangnya √13 ≈ 3,606.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral yang tidak memiliki antiturunan dasar; panjang seperti itu dihitung secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai panjang busur Buku 13 Bab 5 dan Subbab C. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang dengan selisih titik ujung saja, sehingga hasilnya berupa jarak lurus.</p>

  </details>

  <details>
  <summary><h3>E. Parameterisasi ulang tanpa mengubah kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan parameterisasi ulang, lalu memastikan kurvanya tetap sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian parameter yang naik monoton</li>
    <li>Pengaruh pada orientasi dan panjang</li>
    <li>Contoh t = 2u pada r(t) = (t, t²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi ulang memakai fungsi naik monoton sehingga kurvanya tidak berubah. Panjangnya tetap, tetapi bentuk turunannya berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih penggantian parameternya, lalu hitung turunan barunya, kemudian periksa panjangnya, misalnya t = 2u pada r(t) = (t, t²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian t = 2u pada r(t) = (t, t²) memberi r(u) = (2u, 4u²) (0 ≤ u ≤ 1/2) dengan panjang yang tetap. Latihan: parameterisasi ulang kurva yang sama (0 ≤ t ≤ 1) dengan t = u + 1. Kunci: r(u) = (u + 1, (u + 1)²) dengan −1 ≤ u ≤ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian yang tidak monoton; bentuk itu membalik orientasi kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan D serta substitusi Buku 11 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penggantian yang menurun, sehingga orientasi kurvanya terbalik tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva tertutup dan titik awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kurva tertutup, lalu menentukan titik awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal dan akhir yang berimpit</li>
    <li>Pengaruh pemilihan titik awal pada penulisan</li>
    <li>Contoh lingkaran mulai dari (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tertutup memiliki titik awal dan akhir yang berimpit. Pemilihan titik awal mengubah penulisan parameternya, tetapi tidak mengubah bentuk kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik awal dan akhirnya, lalu pilih titik awal yang diinginkan, kemudian tuliskan parameternya, misalnya lingkaran mulai dari (1, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran satuan mulai dari (1, 0) ditulis r(t) = (cos t, sin t) dengan 0 ≤ t ≤ 2π. Latihan: tuliskan lingkaran itu mulai dari (0, 1) berlawanan arah jarum jam. Kunci: r(t) = (cos(t + π/2), sin(t + π/2)) = (−sin t, cos t) untuk 0 ≤ t ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tertutup dengan banyak lintasan; bentuk itu dihitung per lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup tinjauan kurva parametrik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §10.1 dan §13.1; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik awal mengubah bentuk kurva, padahal hanya penulisannya yang berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Integral Garis Fungsi Skalar sepanjang Kurva</h2></summary>

<p><strong>Batas bab:</strong> Tanpa medan vektor dan tanpa kerja; keduanya menjadi milik Buku 24.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan integral garis skalar sebagai akumulasi nilai fungsi sepanjang lintasan.</p>

  <details>
  <summary><h3>A. Definisi melalui jumlah potongan busur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan definisi integral garis skalar, lalu menyusun jumlah potongan busurnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian kurva menjadi potongan busur</li>
    <li>Titik contoh pada setiap potongan</li>
    <li>Contoh f(x, y) = x pada ruas garis satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis skalar menjumlahkan nilai fungsi di setiap potongan busur dikali panjang potongannya. Karena itu satuannya adalah satuan fungsi dikali satuan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi kurvanya menjadi potongan, lalu ambil titik contoh pada setiap potongan, kemudian jumlahkan nilai fungsi dikali panjang potongannya, misalnya f(x, y) = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f(x, y) = x sepanjang ruas dari (0, 0) ke (1, 0) bernilai ∫₀¹ t dt = 1/2. Latihan: hitung integral f(x, y) = y sepanjang ruas dari (0, 0) ke (0, 1). Kunci: r(t) = (0, t), ‖r′(t)‖ = 1, sehingga ∫₀¹ t dt = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan jumlah untuk fungsi tak kontinu; fungsi selalu dianggap kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai panjang busur Bab 1 dan jumlah Riemann Buku 10 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai fungsi tanpa mengalikan panjang potongan, sehingga satuannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk penilaian dengan parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral garis skalar dengan parameter, lalu memakai unsur ds yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x, y, dan z dengan parameternya</li>
    <li>Unsur ds = ‖r′(t)‖ dt</li>
    <li>Contoh f(x, y) = x + y pada r(t) = (t, t)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis skalar dinilai dengan mengganti peubahnya menurut parameter kurva dan mengalikan dengan panjang turunannya. Unsur ds itu membuat hasilnya tidak bergantung pada cara parameterisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti peubahnya, lalu hitung ‖r′(t)‖, kemudian integralkan pada batas parameternya, misalnya f(x, y) = x + y pada r(t) = (t, t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x + y pada r(t) = (t, t) dengan 0 ≤ t ≤ 1 bernilai ∫₀¹ 2t√2 dt = √2. Latihan: hitung integral x − y pada kurva yang sama. Kunci: pada r(t) = (t, t) berlaku x − y = 0, sehingga hasilnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang tidak halus; kurva selalu dianggap halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dt sebagai unsur panjang, sehingga hasilnya tidak bergantung pada kecepatan tempuh.</p>

  </details>

  <details>
  <summary><h3>C. Integral garis pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral garis pada kurva ruang, lalu memeriksa panjang turunannya pada tiga komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen turunan parameter</li>
    <li>Unsur ds pada ruang</li>
    <li>Contoh f(x, y, z) = z pada heliks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva ruang, unsur ds memuat panjang turunan ketiga komponennya. Penilaiannya sama dengan kasus bidang, hanya jumlah komponennya bertambah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan parameternya, lalu hitung panjang turunannya, kemudian integralkan, misalnya f(x, y, z) = z pada heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada heliks r(t) = (cos t, sin t, t) dengan 0 ≤ t ≤ 2π bernilai ∫₀²π t√2 dt = 2√2π² ≈ 27,9. Latihan: hitung integral x pada heliks yang sama. Kunci: ∫₀²π cos t · √2 dt = √2[sin t]₀²π = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas heliks dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kurva ruang Buku 15 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang turunan dari dua komponen saja, sehingga unsur ds-nya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Kelinearan dan penjumlahan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kelinearan dan penjumlahan lintasan, lalu menilai integral tanpa menghitung ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelinearan terhadap penjumlahan fungsi</li>
    <li>Penjumlahan integral pada dua ruas</li>
    <li>Contoh f = 1 + x pada dua ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis skalar bersifat linear dan dapat dijumlahkan antarlintasan yang bersambung. Kedua sifat itu mempermudah perhitungan pada kurva bersegmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan integrannya, lalu pecah lintasannya bila perlu, kemudian jumlahkan hasilnya, misalnya f = 1 + x pada dua ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral 1 + x pada ruas (0, 0) ke (1, 0) lalu ke (1, 1) bernilai (1 + 1/2) + (1 + 1) = 3,5. Latihan: hitung integral 2 + y pada lintasan yang sama. Kunci: ruas I memberi ∫₀¹ 2 dt = 2 dan ruas II memberi ∫₀¹ (2 + t) dt = 2,5, sehingga totalnya 4,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang bertumpang tindih; lintasan yang dipakai selalu bersambung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kelinearan Buku 19 Bab 6 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang kedua ruas tanpa menghitung kontribusi fungsi pada tiap ruas.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan panjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan panjang lintasan, lalu menolak hasil di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari nilai fungsi terkecil dan terbesar</li>
    <li>Perkalian dengan panjang lintasan</li>
    <li>Contoh f(x, y) = 2 + x y pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral garis skalar terletak di antara nilai fungsi terkecil dan terbesarnya dikali panjang lintasan. Hasil di luar selang itu pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjang lintasannya, lalu tentukan nilai fungsi terkecil dan terbesarnya, kemudian apit hasilnya, misalnya f = 2 + x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral 2 + x y pada ruas dari (0, 0) ke (1, 1) bernilai √2·(2 + 1/3) = 7√2/3 ≈ 3,30. Latihan: apit hasil integral x y pada ruas yang sama. Kunci: panjang √2 dan 0 ≤ xy ≤ 1 memberi selang apit [0, √2] ≈ [0, 1,414] (nilai eksak √2/3 ≈ 0,471).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab A sampai D. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan panjang lintasan saja tanpa mengalikan nilai fungsinya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: fungsi tetap pada kurva tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani fungsi tetap pada kurva tertutup, lalu memeriksa hasilnya dengan keliling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral fungsi tetap sama dengan nilai dikali panjang</li>
    <li>Keliling lingkaran sebagai panjang kurva</li>
    <li>Contoh f = 3 pada lingkaran berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral fungsi tetap sepanjang kurva sama dengan nilai fungsi dikali panjang kurvanya. Pada kurva tertutup, panjang itu adalah kelilingnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjang kurvanya, lalu kalikan dengan nilai fungsinya, kemudian periksa hasilnya, misalnya f = 3 pada lingkaran berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 3 pada lingkaran berjari-jari 2 bernilai 3·4π = 12π. Latihan: hitung integral f = 5 pada lingkaran berjari-jari 1. Kunci: keliling 2π dikali f = 5 memberi 10π ≈ 31,42.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tertutup dengan banyak lilitan; bentuk itu dihitung per lilitan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menutup rangkaian definisi integral garis skalar. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan fungsi tetap sebagai nol pada kurva tertutup karena titik awalnya berimpit dengan titik akhirnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Evaluasi dengan Parameter dan Penggantian Variabel</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemilihan parameterisasi yang rumit; parameter selalu diberikan atau dipilih dari bentuk baku.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral garis dengan mensubstitusikan parameter kurva beserta batasnya.</p>

  <details>
  <summary><h3>A. Memilih parameterisasi yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih parameterisasi, lalu menjelaskan pengaruhnya pada panjang turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi ruas garis dan lingkaran</li>
    <li>Pengaruh parameterisasi pada ‖r′(t)‖</li>
    <li>Contoh ruas dari (0, 1) ke (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi menentukan bentuk turunan dan panjangnya. Parameterisasi yang tepat membuat unsurnya sederhana tanpa mengubah nilai integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk kurvanya, lalu pilih parameterisasi bakunya, kemudian hitung turunannya, misalnya ruas dari (0, 1) ke (2, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruas dari (0, 1) ke (2, 3) ditulis r(t) = (2t, 1 + 2t) dengan 0 ≤ t ≤ 1 dan ‖r′‖ = 2√2. Latihan: parameterisasi ruas dari (1, 1) ke (4, 5) dan hitung ‖r′‖. Kunci: r(t) = (1 + 3t, 1 + 4t) untuk 0 ≤ t ≤ 1 dengan ‖r′(t)‖ = √(3² + 4²) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang mempercepat tempuh secara tidak seragam; bentuknya tetap sah tetapi kurang ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva parametrik Bab 1 dan garis lurus Buku 01 Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter t yang langsung berupa koordinat, sehingga unsur ds-nya menjadi rumit.</p>

  </details>

  <details>
  <summary><h3>B. Penilaian integral pada ruas garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral pada ruas garis, lalu memeriksanya dengan panjang ruasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi ruas dengan satu arah</li>
    <li>Unsur ds konstan sepanjang ruas</li>
    <li>Contoh f(x, y) = x + 2y pada ruas (0, 0) ke (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruas garis, panjang turunannya konstan sehingga unsurnya dapat dikeluarkan dari integral. Penilaiannya menjadi integral fungsi parameter dikali panjang ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi ruasnya, lalu keluarkan ‖r′‖, kemudian integralkan, misalnya f = x + 2y pada ruas (0, 0) ke (2, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x + 2y pada ruas (0, 0) ke (2, 1) bernilai ∫₀¹ 4t√5 dt = 2√5 ≈ 4,47. Latihan: hitung integral x + y pada ruas yang sama. Kunci: r(t) = (2t, t), ‖r′‖ = √5, sehingga ∫₀¹ 3t√5 dt = 3√5/2 ≈ 3,354.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ruas yang arahnya berlawanan; arah tidak memengaruhi integral skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan ‖r′‖ padahal bentuknya bergantung parameter, sehingga hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Penilaian integral pada lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral pada lingkaran, lalu memakai identitas sudut untuk menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi lingkaran berjari-jari a</li>
    <li>Unsur ds = a dt</li>
    <li>Contoh f(x, y) = x² pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lingkaran berjari-jari a, unsur ds bernilai a dt sehingga konstan. Integrannya sering memerlukan identitas sudut ganda untuk diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi lingkarannya, lalu keluarkan a, kemudian integralkan dengan identitas sudut, misalnya f = x² pada lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x² pada lingkaran satuan bernilai π karena ∫₀²π cos² t dt = π. Latihan: hitung integral y² pada lingkaran yang sama. Kunci: ∫₀²π sin² t dt = π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lingkaran yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan identitas sudut ganda Buku 02 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan cos² t sepanjang 2π sebagai nol, padahal nilainya π.</p>

  </details>

  <details>
  <summary><h3>D. Penggantian peubah pada integral garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan penggantian peubah, lalu memastikan batas dan unsurnya ikut berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian parameter yang naik monoton</li>
    <li>Batas baru hasil penggantian</li>
    <li>Contoh t = 2u pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian peubah pada integral garis menuntut penyesuaian batas parameter dan unsurnya. Nilai integralnya tetap sama bila penggantiannya naik monoton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan penggantiannya, lalu sesuaikan batasnya, kemudian hitung unsurnya, misalnya t = 2u pada ruas satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian t = 2u pada ruas satuan menghasilkan batas 0 ≤ u ≤ 1/2 dengan nilai integral yang tetap. Latihan: kerjakan penggantian t = u + 1 pada ∫₀¹ 3t dt. Kunci: batas menjadi −1 ≤ u ≤ 0 untuk ∫₋₁⁰ 3(u + 1) du = 3/2, tetap sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian yang menurun; bentuk itu membalik orientasi tetapi tidak mengubah nilai integral skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai parameterisasi ulang Bab 1 dan substitusi Buku 11 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti parameternya tanpa menyesuaikan batasnya, sehingga nilai integralnya berubah.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan kasus simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan kasus simetris, lalu menjelaskan hasil yang seharusnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran ganjil pada lingkaran penuh</li>
    <li>Pemeriksaan pada seperempat lingkaran</li>
    <li>Contoh f(x, y) = x pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran ganjil yang diintegralkan sepanjang lingkaran penuh memberi hasil nol. Hasil bukan nol menandakan batas parameternya tidak penuh atau integrannya salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri integrannya, lalu periksa batas parameternya, kemudian simpulkan hasilnya, misalnya f = x pada lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x pada lingkaran satuan bernilai nol, sedangkan pada seperempat lingkaran pertama bernilai 1. Latihan: periksa integral x y pada lingkaran satuan. Kunci: ∫₀²π cos t sin t dt = [½ sin² t]₀²π = 0 (simetri kuadran).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap garis miring; pemeriksaan memakai sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan simetri Buku 19 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil bukan nol pada integran ganjil karena perhitungan integralnya panjang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva yang menempuh dirinya sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kurva yang menempuh dirinya sendiri, lalu membagi integralnya per lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva dengan dua lintasan bertumpuk</li>
    <li>Penjumlahan integral tiap lintasan</li>
    <li>Contoh ruas bolak-balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva yang menempuh dirinya sendiri memiliki panjang yang terhitung dua kali. Integralnya harus dihitung per lintasan agar hasilnya tidak berlipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali lintasannya, lalu pecah batas parameternya, kemudian jumlahkan hasilnya, misalnya ruas bolak-balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruas dari (0, 0) ke (1, 0) lalu kembali memiliki integral f = 1 sebesar 2, bukan 0. Latihan: hitung integral x pada lintasan bolak-balik yang sama. Kunci: kedua arah memberi ∫₀¹ t dt = 1/2, sehingga totalnya 1/2 + 1/2 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menempuh dirinya sendiri tak berhingga kali; bentuk itu tidak muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian evaluasi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integralnya nol karena titik awal dan akhir berimpit, padahal panjang lintasannya berlipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Integral Garis dan Pemotongan Kurva</h2></summary>

<p><strong>Batas bab:</strong> Tanpa orientasi dan tanpa kurva tertutup; keduanya dibahas pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini membahas sifat penjumlahan dan pemotongan kurva menjadi beberapa ruas yang dijumlahkan.</p>

  <details>
  <summary><h3>A. Sifat penjumlahan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat penjumlahan lintasan, lalu menghitung integral pada kurva bersegmen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan gabungan yang bersambung</li>
    <li>Titik sambung tanpa panjang tambahan</li>
    <li>Contoh kurva berbentuk huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis pada lintasan gabungan sama dengan jumlah integral pada setiap ruasnya. Titik sambung tidak menambah panjang karena hanya berupa satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah lintasannya di titik sambung, lalu hitung tiap ruas, kemudian jumlahkan hasilnya, misalnya kurva huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva huruf L dari (0, 0) ke (1, 0) lalu ke (1, 1) memberi panjang 1 + 1 = 2. Latihan: hitung panjang kurva huruf L dari (0, 0) ke (2, 0) lalu ke (2, 3). Kunci: panjang = 2 + 3 = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berpotongan di tengah; bentuk itu dipecah pada titik potongnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penjumlahan lintasan Subbab D Bab 2 dan panjang busur Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan panjang titik sambung sebagai ruas tambahan, sehingga panjangnya kelebihan.</p>

  </details>

  <details>
  <summary><h3>B. Kelinearan dan pengeluaran konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kelinearan integral garis, lalu mengeluarkan konstanta dari integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengeluaran konstanta pengali</li>
    <li>Penjumlahan dua fungsi</li>
    <li>Contoh 3x + 2y pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis bersifat linear sehingga konstanta dapat dikeluarkan dan dua fungsi dapat dipisah. Sifat itu berlaku pada lintasan mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama keluarkan konstantanya, lalu pisahkan sukunya, kemudian hitung masing-masing, misalnya 3x + 2y pada ruas satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral 3x + 2y pada ruas dari (0, 0) ke (1, 1) bernilai ∫₀¹ 5t√2 dt = 5√2/2 ≈ 3,54. Latihan: hitung integral 2x + y pada ruas yang sama. Kunci: ∫₀¹ 3t√2 dt = 3√2/2 ≈ 2,121.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak kontinu; fungsi selalu dianggap kontinu pada lintasannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kelinearan Subbab D Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan konstanta dari dalam akar, sehingga unsurnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Pemotongan kurva di titik sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong kurva di titik sudut, lalu menghitung integral dengan parameterisasi berbeda tiap ruas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi terpisah untuk tiap ruas</li>
    <li>Titik sudut sebagai batas bersama</li>
    <li>Contoh segitiga dengan tiga ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva bersudut dipotong di titik sudutnya karena arahnya berubah di sana. Setiap ruas memakai parameterisasi sendiri, lalu hasilnya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai titik sudutnya, lalu parameterisasi tiap ruas, kemudian jumlahkan hasilnya, misalnya segitiga dengan tiga ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0, 0), (1, 0), (0, 1) memiliki keliling 2 + √2 ≈ 3,41. Latihan: hitung keliling segitiga (0, 0), (2, 0), (0, 2). Kunci: 2 + 2 + √(2² + 2²) = 4 + 2√2 ≈ 6,828.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang sudutnya membulat; bentuk itu dihitung sebagai satu parameterisasi halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi ruas Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu parameterisasi untuk dua ruas bersudut, sehingga arah di titik sudut terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Sifat pembandingan dan taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat pembandingan, lalu menaksir integral garis dari nilai fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan antarintegran</li>
    <li>Taksiran dengan panjang lintasan</li>
    <li>Contoh f = 1 dan g = 1 + x pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran yang lebih besar pada seluruh lintasan memberi integral yang lebih besar pula. Sifat itu dipakai menaksir hasil tanpa menghitung penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan integrannya, lalu hitung integral pembandingnya, kemudian simpulkan arah ketaksamaannya, misalnya f = 1 dan g = 1 + x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral 1 + x pada ruas satuan lebih besar daripada integral 1 karena x ≥ 0 pada ruas itu. Latihan: bandingkan integral 2 dan 2 + y pada ruas dari (0, 0) ke (0, 1). Kunci: karena y ≥ 0, ∫(2 + y) ds = 2,5 &gt; ∫2 ds = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembandingan dengan integran yang berganti tanda; integran pada contoh selalu positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan ketaksamaan Buku 19 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai fungsi di satu titik saja, sehingga arah ketaksamaannya belum tentu berlaku.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil pemotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil pemotongan, lalu mencocokkan jumlah panjang ruasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan panjang total</li>
    <li>Pemeriksaan titik sambung</li>
    <li>Contoh kurva huruf L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil pemotongan diperiksa dengan menjumlahkan panjang setiap ruas dan mencocokkannya dengan panjang total. Titik sambung yang terlewat membuat panjangnya lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jumlahkan panjang tiap ruas, lalu bandingkan dengan panjang total, kemudian periksa titik sambungnya, misalnya kurva huruf L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva huruf L dari (0, 0) ke (1, 0) dan ke (1, 1) memiliki panjang total 2 yang sama dengan jumlah kedua ruasnya. Latihan: periksa panjang kurva dari (0, 0) ke (3, 0) dan ke (3, 4). Kunci: ruas pertama 3 dan ruas kedua 4, sehingga totalnya 3 + 4 = 7 (lebih panjang dari jarak langsung 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta taksiran Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima panjang total yang lebih kecil daripada jumlah ruasnya karena salah satu ruas terlewat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: ruas yang panjangnya nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ruas berpanjang nol, lalu menjelaskan mengapa sumbangannya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas dengan titik ujung berimpit</li>
    <li>Sumbangan nol pada integral</li>
    <li>Contoh ruas dari (1, 1) ke (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruas yang titik ujungnya berimpit memiliki panjang nol sehingga sumbangannya pada integral juga nol. Ruas seperti itu tidak mengubah hasil dan sebaiknya dihilangkan dari penulisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik ujung setiap ruasnya, lalu hilangkan ruas berpanjang nol, kemudian jumlahkan sisanya, misalnya ruas dari (1, 1) ke (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruas dari (1, 1) ke (1, 1) menyumbang nol sehingga tidak mengubah integral pada lintasan gabungan. Latihan: periksa sumbangan ruas dari (2, 0) ke (2, 0) untuk f(x, y) = 5x. Kunci: r(t) = (2, 0) memberi r′(t) = (0, 0), sehingga integralnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ruas yang panjangnya menuju nol tetapi tidak nol; bentuk itu tetap dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian sifat integral garis. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ruas berpanjang nol sebagai ruas biasa, sehingga muncul sumbangan palsu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Orientasi dan Kurva Tertutup pada Integral Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral medan vektor; perbandingan orientasi pada medan vektor ada di Buku 24.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa integral skalar tidak bergantung arah tempuh, berbeda dari kasus medan vektor.</p>

  <details>
  <summary><h3>A. Integral skalar tidak bergantung arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa integral skalar tidak bergantung arah, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur ds selalu positif</li>
    <li>Kurva terbalik memberi nilai sama</li>
    <li>Contoh f(x, y) = x pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral skalar, unsur ds selalu positif sehingga arah tempuh tidak mengubah nilai integralnya. Hal itu berbeda dari integral medan vektor yang memuat arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integral pada satu arah, lalu hitung pada arah sebaliknya, kemudian bandingkan hasilnya, misalnya f(x, y) = x pada ruas satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x pada ruas dari (0, 0) ke (1, 0) dan sebaliknya sama-sama bernilai 1/2. Latihan: periksa arah pada integral y sepanjang ruas tegak dari (0, 0) ke (0, 1) dan sebaliknya. Kunci: keduanya memberi ∫₀¹ t dt = 1/2 karena unsur ds selalu tak negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral yang memuat dx atau dy; bentuk itu termasuk integral medan vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 2 dan orientasi kurva Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda hasil karena arah tempuhnya dibalik, padahal integral skalar tidak bergantung arah.</p>

  </details>

  <details>
  <summary><h3>B. Kurva tertutup dan titik awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kurva tertutup, lalu menjelaskan pengaruh pemilihan titik awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal dan akhir berimpit</li>
    <li>Nilai integral yang tidak bergantung titik awal</li>
    <li>Contoh lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tertutup memiliki titik awal dan akhir yang berimpit, tetapi integralnya tidak bergantung pada titik awal yang dipilih. Yang berubah hanya penulisan parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik awalnya, lalu parameterisasi kurvanya, kemudian hitung integralnya, misalnya lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 2 pada lingkaran satuan bernilai 4π, berapa pun titik awalnya. Latihan: hitung integral 1 + x² pada lingkaran berjari-jari 2. Kunci: ∫₀²π (1 + 4 cos² t)·2 dt = 2(2π + 4π) = 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tertutup dengan arah ganda; bentuk itu dihitung per lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva tertutup Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik awal mengubah nilai integral, sehingga hasilnya dihitung ulang tanpa perlu.</p>

  </details>

  <details>
  <summary><h3>C. Orientasi positif dan negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan orientasi positif kurva tertutup, lalu memakainya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi berlawanan arah jarum jam sebagai positif</li>
    <li>Orientasi searah jarum jam sebagai negatif</li>
    <li>Contoh lingkaran dan segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif kurva tertutup di bidang adalah berlawanan arah jarum jam. Penamaan itu dipakai pada teorema Green di buku berikutnya, meskipun tidak mengubah nilai integral skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah tempuhnya, lalu tentukan orientasinya, kemudian catat pada penulisan integralnya, misalnya lingkaran dan segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran r(t) = (cos t, sin t) berorientasi positif, sedangkan (cos t, −sin t) berorientasi negatif. Latihan: tentukan orientasi segitiga (0, 0), (1, 0), (0, 1) yang ditempuh berurutan. Kunci: positif (berlawanan arah jarum jam, daerah segitiga berada di sebelah kiri).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penentuan orientasi untuk kurva yang menempuh dirinya sendiri; bentuk itu tidak dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan arah putar Buku 02 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut orientasi searah jarum jam sebagai positif, sehingga penulisan berikutnya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan notasi kurva tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai notasi kurva tertutup, lalu menjelaskannya pada pembaca naskah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lambang integral dengan lingkaran</li>
    <li>Kesamaan nilainya dengan integral biasa</li>
    <li>Contoh keliling lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kurva tertutup memakai lambang integral dengan lingkaran kecil di tengahnya. Nilainya sama dengan integral biasa sepanjang kurva itu, hanya menegaskan bahwa titik awalnya berimpit dengan titik akhirnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan lambangnya, lalu sebutkan kurvanya, kemudian hitung seperti biasa, misalnya keliling lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 1 pada lingkaran satuan dengan notasi tertutup bernilai 2π, sama dengan kelilingnya. Latihan: hitung integral f = 3 pada lingkaran berjari-jari 2 dengan notasi tertutup. Kunci: ∮ 3 ds = 3 · 2π(2) = 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lambang orientasi pada notasi itu; orientasi dicatat terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta notasi integral Buku 10 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap notasi tertutup mengubah aturan perhitungan, sehingga langkahnya tertahan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan integral medan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan integral skalar dengan integral medan vektor, lalu menyebutkan perbedaan utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur ds pada integral skalar</li>
    <li>Unsur F · dr pada integral medan vektor</li>
    <li>Contoh kerja yang berubah tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral medan vektor memuat hasil kali titik dengan arah, sehingga nilainya berubah tanda bila arah tempuh dibalik. Perbedaan itu menjadi alasan orientasi penting di buku berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa unsurnya, lalu periksa ketergantungan arahnya, kemudian bandingkan hasil keduanya, misalnya kerja sepanjang ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja medan tetap sepanjang ruas berubah tanda bila arahnya dibalik, sedangkan integral skalarnya tetap. Latihan: sebutkan unsur yang membuat kerja berubah tanda. Kunci: unsur dr = r′(t) dt berubah tanda saat orientasi dibalik, sedangkan ds = ‖r′(t)‖ dt tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan vektor secara rinci; pembahasannya ada pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan jembatan medan vektor Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda integral skalar karena mengira aturannya sama dengan integral medan vektor.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva tertutup yang berimpit dengan dirinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kurva tertutup yang berimpit dengan dirinya, lalu menjelaskan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva yang menempuh keliling dua kali</li>
    <li>Nilai integral yang berlipat</li>
    <li>Contoh lingkaran ditempuh dua putaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva yang menempuh kelilingnya dua kali memiliki panjang dua kali lipat sehingga integral skalar-nya ikut berlipat. Keadaan itu dikenali dari batas parameternya yang melebihi satu putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas parameternya, lalu hitung panjangnya, kemudian periksa hasil integralnya, misalnya lingkaran dua putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 1 pada lingkaran satuan dengan 0 ≤ t ≤ 4π bernilai 4π, bukan 2π. Latihan: hitung integral yang sama untuk tiga putaran (0 ≤ t ≤ 6π). Kunci: ∫₀⁶π 1 dt = 6π ≈ 18,85.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menempuh keliling ke arah berlawanan pada putaran berikutnya; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai E dan menutup rangkaian orientasi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua putaran memberi nilai yang sama dengan satu putaran, sehingga hasilnya terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aplikasi: Massa Kawat dengan Kepadatan Linier</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pusat massa kawat dan tanpa momen inersia; kedua besaran itu tidak dibahas pada buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menghitung massa kawat lengkung dengan kepadatan yang bervariasi sepanjangnya.</p>

  <details>
  <summary><h3>A. Massa kawat sebagai integral kepadatan linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa kawat, lalu menafsirkan satuan kepadatan liniernya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan bersatuan massa per panjang</li>
    <li>Integral kepadatan sepanjang kurva</li>
    <li>Contoh kawat lurus panjang 2 dengan kepadatan 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa kawat sama dengan integral garis kepadatan liniernya. Kepadatan bersatuan massa per panjang, sehingga hasilnya bersatuan massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kawatnya, lalu tuliskan kepadatannya, kemudian integralkan sepanjang kurva, misalnya kawat lurus panjang 2 dengan kepadatan 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat lurus panjang 2 berkepadatan tetap 3 memiliki massa 6 satuan massa. Latihan: hitung massa kawat lurus panjang 5 berkepadatan tetap 2. Kunci: m = 2 · 5 = 10 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kawat yang kepadatannya tidak kontinu; kepadatan selalu dianggap kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral garis skalar Bab 2 dan kepadatan Buku 16 Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kepadatan dengan luas penampang, padahal yang dipakai adalah panjang kawat.</p>

  </details>

  <details>
  <summary><h3>B. Kepadatan yang berubah sepanjang kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kepadatan yang berubah, lalu menghitungnya lewat parameter kawat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai fungsi posisi</li>
    <li>Penggantian posisi dengan parameternya</li>
    <li>Contoh kepadatan 1 + x pada ruas satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan yang berubah sepanjang kawat dinyatakan sebagai fungsi posisi. Fungsi itu diubah ke parameter kurvanya sebelum diintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan kepadatannya, lalu ganti posisinya dengan parameter, kemudian integralkan, misalnya kepadatan 1 + x pada ruas satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat pada ruas (0, 0) ke (1, 0) berkepadatan 1 + x memiliki massa 1,5. Latihan: hitung massa kawat itu bila kepadatan 1 + 2x. Kunci: m = ∫₀¹ (1 + 2x) dx = [x + x²]₀¹ = 2 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang bergantung pada bahan kawat; kepadatan hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata kepadatan di kedua ujung saja, sehingga kepadatan di tengah kawat terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Massa kawat berbentuk lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa kawat melingkar, lalu memakai simetri untuk memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi lingkaran</li>
    <li>Integran sudut yang memerlukan identitas</li>
    <li>Contoh kepadatan 1 + y² pada lingkaran berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kawat melingkar dihitung dengan parameterisasi sudut. Integran yang memuat kuadrat sinus atau kosinus diselesaikan dengan identitas sudut ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi lingkarannya, lalu ubah kepadatannya, kemudian integralkan, misalnya kepadatan 1 + y² pada lingkaran berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat lingkaran berjari-jari 2 berkepadatan 1 + y² memiliki massa 2∫₀²π (1 + 4 sin² t) dt = 12π. Latihan: hitung massa kawat itu bila kepadatan 2 + x². Kunci: m = 2∫₀²π (2 + 4 cos² t) dt = 2(4π + 4π) = 16π ≈ 50,27.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kawat melingkar dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab C Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan x² sepanjang lingkaran sebagai nol karena menganggapnya ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Massa kawat pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa kawat pada kurva ruang, lalu memeriksa panjang turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen parameter</li>
    <li>Kepadatan sebagai fungsi tiga peubah</li>
    <li>Contoh heliks dengan kepadatan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kawat pada kurva ruang memakai parameter dengan tiga komponen. Kepadatannya boleh bergantung pada ketiga peubah, sedangkan unsurnya tetap ds.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kurvanya, lalu tuliskan kepadatannya, kemudian integralkan dengan unsur ds ruang, misalnya heliks berkepadatan tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: heliks r(t) = (2 cos t, 2 sin t, t) dengan 0 ≤ t ≤ 2π dan kepadatan tetap 1 memiliki massa 2√5π ≈ 14,05. Latihan: hitung massa heliks itu bila kepadatan z. Kunci: ‖r′(t)‖ = √5, sehingga m = ∫₀²π t√5 dt = 2√5π² ≈ 44,14.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kawat ruang dengan kepadatan yang bergantung pada panjang busurnya sendiri; bentuk itu memerlukan parameterisasi panjang busur.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameter t sebagai panjang busur, sehingga massanya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan massa dengan taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa massa dengan taksiran, lalu menolak hasil di luar selang kepadatannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari kepadatan terkecil dan terbesar</li>
    <li>Perkalian dengan panjang kawat</li>
    <li>Contoh kepadatan 1 sampai 2 pada kawat panjang 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa kawat terletak di antara kepadatan terkecil dan terbesarnya dikali panjang kawat. Hasil di luar selang itu pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjang kawatnya, lalu tentukan selang kepadatannya, kemudian apit hasilnya, misalnya kepadatan 1 sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat panjang 3 berkepadatan antara 1 dan 2 bermassa antara 3 dan 6 satuan massa. Latihan: apit massa kawat panjang 4 berkepadatan antara 2 dan 5. Kunci: 2·4 ≤ m ≤ 5·4, sehingga 8 ≤ m ≤ 20 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Bab 2 dan Subbab A sampai D. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan massa dengan panjang kawat tanpa mengalikan kepadatannya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kawat dengan kepadatan nol di sebagian lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kepadatan nol di sebagian lintasan, lalu menjelaskan sumbangannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan nol pada sebagian ruas</li>
    <li>Bagian yang tidak menyumbang massa</li>
    <li>Contoh kepadatan x pada ruas dari (−1, 0) ke (1, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian kawat yang kepadatannya nol tidak menyumbang massa meskipun panjangnya positif. Sumbangan itu hilang dengan sendirinya pada integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda kepadatannya, lalu cari bagian yang nol, kemudian integralkan pada seluruh lintasan, misalnya kepadatan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat pada ruas dari (−1, 0) ke (1, 0) berkepadatan x memiliki massa 0 karena kedua bagiannya saling menghapus (bukan fungsi kepadatan fisik yang tak negatif). Latihan: hitung massa kawat itu bila kepadatan |x|. Kunci: m = ∫₋₁¹ |x| dx = 2∫₀¹ x dx = 1 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan negatif; kepadatan selalu tak negatif pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian massa kawat. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bagian berkepadatan nol tetap menyumbang massa karena panjangnya positif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Jembatan menuju Medan Vektor dan Delegasi ke Buku 24</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan medan vektor, fluks, dan sirkulasi; ketiganya menjadi milik Buku 24 sampai Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan kerja sepanjang lintasan sebagai persiapan pembahasan di Buku 24.</p>

  <details>
  <summary><h3>A. Medan skalar dan medan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan skalar dan medan vektor, lalu menyebutkan contoh masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan skalar sebagai satu nilai per titik</li>
    <li>Medan vektor sebagai arah dan besar per titik</li>
    <li>Contoh suhu dan kecepatan aliran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan skalar memberi satu nilai pada setiap titik, sedangkan medan vektor memberi arah dan besar. Integral garis skalar bekerja pada medan skalar, bukan pada medan vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan banyak nilai pada tiap titiknya, lalu kenali jenis medannya, kemudian pilih integral yang sesuai, misalnya suhu dan kecepatan aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu ruang adalah medan skalar, sedangkan kecepatan aliran air adalah medan vektor. Latihan: tentukan jenis medan pada tekanan udara dan gaya gravitasi. Kunci: tekanan udara adalah medan skalar; gaya gravitasi adalah medan vektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas operasi turunan pada medan vektor; operasi itu ada pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai fungsi dua dan tiga peubah Buku 15 Bab 1 serta Subbab A Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan vektor dapat diintegralkan dengan rumus integral skalar, sehingga hasilnya kehilangan arah.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan unsur ds dan dr</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan unsur ds dan dr, lalu menjelaskan pengaruhnya pada hasil integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ds sebagai panjang potongan busur</li>
    <li>dr sebagai vektor perpindahan potongan</li>
    <li>Contoh hasil skalar dan hasil vektor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur ds berupa panjang sehingga hasil integralnya skalar. Unsur dr berupa vektor sehingga hasil integralnya bergantung arah dan dapat berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan unsur yang dipakai, lalu periksa jenis hasilnya, kemudian pilih rumus yang sesuai, misalnya perbandingan hasil skalar dan vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f ds memberi skalar, sedangkan integral F · dr memberi skalar yang berubah tanda bila arahnya dibalik. Latihan: tentukan unsur yang dipakai pada perhitungan usaha (kerja). Kunci: memakai unsur dr = r′(t) dt pada integral ∫_C F · dr.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas unsur dr pada permukaan; bentuk itu ada pada buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orientasi Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar ds dengan dr, sehingga integral skalar ikut berubah tanda saat arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>C. Pembagian tugas dengan Buku 24</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan pembagian tugas dengan Buku 24, lalu menempatkan topik pada buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Topik yang tetap di buku ini</li>
    <li>Topik yang diserahkan ke Buku 24</li>
    <li>Contoh usaha dan fluks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini menangani integral skalar sepanjang kurva dan pada permukaan. Usaha, sirkulasi, dan fluks diserahkan ke Buku 24 karena memerlukan medan vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali topiknya, lalu periksa apakah memerlukan arah medan, kemudian tempatkan pada buku yang sesuai, misalnya usaha dan fluks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa kawat tetap di buku ini, sedangkan fluks medan melalui permukaan masuk Buku 24. Latihan: tempatkan topik sirkulasi medan pada buku yang tepat. Kunci: sirkulasi medan vektor termasuk integral garis vektor dan dibahas di Buku 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi Buku 24 secara rinci; pembagian tugasnya disebut satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta batas berkas Buku 21. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan fluks ke buku ini, sehingga muncul pembahasan medan vektor yang belum siap.</p>

  </details>

  <details>
  <summary><h3>D. Pembagian tugas dengan Buku 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan luas permukaan benda putar dan luas permukaan parametrik, lalu menempatkannya pada buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas benda putar sebagai milik Buku 13</li>
    <li>Luas permukaan parametrik sebagai milik buku ini</li>
    <li>Contoh kerucut dan bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas permukaan benda putar dihitung dengan rumus khusus pada Buku 13. Luas permukaan parametrik yang memerlukan integral lipat dibahas pada Bab 9 buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah permukaannya hasil putar, lalu pilih rumusnya, kemudian tempatkan pada buku yang sesuai, misalnya kerucut dan bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas selimut kerucut hasil putar dihitung dengan rumus Buku 13, sedangkan bola lewat parameterisasi dihitung di Bab 9. Latihan: tempatkan luas permukaan torus r(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) pada buku yang tepat. Kunci: memakai parameterisasi dua peubah di buku ini (Bab 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas torus secara rinci; bentuknya hanya dipakai sebagai contoh penempatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan luas benda putar Buku 13 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung luas permukaan parametrik dengan rumus benda putar, sehingga unsurnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan sebelum masuk Bab 8</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta keputusan, lalu memilih rumus yang tepat untuk soal yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang kurva atau permukaan</li>
    <li>Pertanyaan tentang medan skalar atau vektor</li>
    <li>Contoh empat jenis soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memeriksa dua hal: objeknya kurva atau permukaan, dan medannya skalar atau vektor. Jawaban kedua pertanyaan itu menentukan rumus yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan objeknya, lalu tentukan jenis medannya, kemudian pilih rumusnya, misalnya empat jenis soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva dengan medan skalar memakai ∫f ds, sedangkan kurva dengan medan vektor memakai ∫F · dr. Latihan: pilih rumus untuk permukaan S dengan medan skalar g. Kunci: memakai integral permukaan skalar ∬_S g dS.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memuat kurva dan permukaan sekaligus; bentuk itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan mengantar ke peta keputusan Bab 17. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rumus permukaan untuk soal kurva karena bentuk soalnya mirip.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal yang tampak milik buku lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal yang tampak milik buku lain, lalu memeriksa unsur yang dipakainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal dengan istilah kerja dan fluks</li>
    <li>Pemeriksaan unsur yang diminta</li>
    <li>Contoh istilah kepadatan linier dan keliling lilitan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal memakai istilah yang biasa muncul pada medan vektor, tetapi unsurnya masih skalar. Pemeriksaan dilakukan pada unsur yang diminta, bukan pada istilahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa unsur yang diminta, lalu periksa jenis medannya, kemudian tentukan buku yang menanganinya, misalnya soal dengan istilah kepadatan linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal massa kawat berkepadatan berubah tetap di buku ini meskipun memakai istilah kepadatan linier. Latihan: periksa soal panjang busur heliks dengan istilah keliling lilitan. Kunci: tetap dikerjakan dengan integral panjang busur ∫_C ds di buku ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal campuran yang memuat dua buku sekaligus; soal seperti itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta menutup jembatan ke medan vektor. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.1 dan §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.1 dan §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan soal ke buku lain hanya karena istilahnya, sehingga pembahasannya terlambat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Permukaan Parametrik dan Parameterisasi Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa luas permukaan hasil putar; bentuk itu menjadi milik Buku 13 Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini menyusun parameterisasi permukaan dari dua parameter bebas beserta domain parameternya. Vektor singgung dan hasil kali silang disediakan pada modul vektor dasar sebelum bagian ini, bukan diandaikan dari Buku 22.</p>

  <details>
  <summary><h3>A. Menuliskan permukaan dengan dua parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan permukaan dengan dua parameter, lalu menyebutkan daerah parameternya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r(u, v) dengan dua parameter</li>
    <li>Daerah parameter di bidang uv</li>
    <li>Contoh bidang z = 2x + 3y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan parametrik ditulis sebagai fungsi dua parameter. Daerah parameternya berupa wilayah di bidang uv yang petanya menutupi seluruh permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua parameternya, lalu tuliskan ketiga koordinatnya, kemudian tentukan daerah parameternya, misalnya bidang z = 2x + 3y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 2x + 3y ditulis r(u, v) = (u, v, 2u + 3v) dengan daerah parameter seluruh bidang uv. Latihan: tuliskan bidang z = x − y dalam bentuk parametrik. Kunci: r(u, v) = (u, v, u − v) dengan (u, v) ∈ ℝ².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat ditulis dengan dua parameter global; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai fungsi dua peubah Buku 15 Bab 1 dan Subbab A Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu parameter untuk permukaan, sehingga hasilnya hanya berupa kurva.</p>

  </details>

  <details>
  <summary><h3>B. Turunan parsial parameter dan vektor singgung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial parameter, lalu menafsirkan vektor singgungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan terhadap u dan terhadap v</li>
    <li>Dua vektor singgung pada permukaan</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan terhadap u dan v memberi dua vektor singgung pada permukaan. Kedua vektor itu menjadi dasar vektor normal dan unsur luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan terhadap u, lalu turunkan terhadap v, kemudian tafsirkan keduanya sebagai vektor singgung, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang r(u, v) = (u, v, 2u + 3v) memiliki r_u = (1, 0, 2) dan r_v = (0, 1, 3). Latihan: hitung kedua vektor singgung bidang r(u, v) = (u, v, u − v). Kunci: r_u = (1, 0, 1) dan r_v = (0, 1, −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik tempat kedua vektor singgung sejajar; titik seperti itu disebutkan sebagai kasus khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Buku 16 Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar turunan terhadap u dan v, sehingga arah normalnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Vektor normal melalui hasil kali silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung vektor normal, lalu memeriksa ketegaklurusannya terhadap kedua vektor singgung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali silang r_u × r_v</li>
    <li>Pemeriksaan hasil kali titik dengan vektor singgung</li>
    <li>Contoh normal bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan diperoleh dari hasil kali silang kedua vektor singgung. Ketegaklurusannya diperiksa dengan hasil kali titik yang harus nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali silangnya, lalu periksa hasil kali titiknya, kemudian tentukan arah normalnya, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal bidang r(u, v) = (u, v, 2u + 3v) adalah (−2, −3, 1) dengan panjang √14. Latihan: hitung normal r_u × r_v bidang z = x − y. Kunci: (1, 0, 1) × (0, 1, −1) = (−1, 1, 1) dengan panjang √3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan arah normal luar dan dalam; arah itu dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil kali silang Buku 15 Bab 4 dan Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai salah satu vektor singgung sebagai normal, sehingga unsurnya salah.</p>

  </details>

  <details>
  <summary><h3>D. Unsur luas ‖r_u × r_v‖ dA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung unsur luas, lalu menjelaskan perannya sebagai faktor perluasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang hasil kali silang sebagai faktor luas</li>
    <li>Unsur dA pada bidang parameter</li>
    <li>Contoh bidang dan silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur luas permukaan adalah panjang hasil kali silang dikali unsur luas parameter. Faktor itu berperan seperti Jacobian pada penggantian peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali silangnya, lalu hitung panjangnya, kemudian kalikan dengan dA parameter, misalnya bidang dan silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang miring dengan normal sepanjang √14 memiliki unsur luas √14 du dv. Latihan: hitung unsur luas silinder berjari-jari 2, r(θ, z) = (2 cos θ, 2 sin θ, z). Kunci: ‖r_θ × r_z‖ = ‖(2 cos θ, 2 sin θ, 0)‖ = 2, sehingga dS = 2 dθ dz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan faktor luas yang bergantung kedua parameter sekaligus pada contoh panjang; contohnya dibatasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Jacobian Buku 19 Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan panjang hasil kali silang, sehingga luasnya sama dengan luas daerah parameter.</p>

  </details>

  <details>
  <summary><h3>E. Permukaan sebagai grafik z = f(x, y)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan permukaan grafik, lalu memakai unsur luasnya yang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi x = u dan y = v</li>
    <li>Unsur luas √(1 + f_x² + f_y²) dA</li>
    <li>Contoh z = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan grafik memakai x dan y sebagai parameternya. Unsurnya menjadi akar dari satu ditambah kuadrat kedua turunan parsialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan parameternya, lalu hitung kedua turunan parsialnya, kemudian susun unsurnya, misalnya z = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x² + y² memiliki unsur luas √(1 + 4x² + 4y²) dA. Latihan: susun unsur luas z = x + y. Kunci: z_x = 1 dan z_y = 1 memberi dS = √(1 + 1 + 1) dA = √3 dA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan grafik yang menutup dirinya sendiri; bentuk itu memerlukan parameterisasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan turunan parsial Buku 16 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai unsur √(1 + f_x²) saja, sehingga turunan terhadap y terlewat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: permukaan dengan parameter yang berimpit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali parameter yang berimpit, lalu menjelaskan akibatnya pada unsur luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter yang saling bergantung</li>
    <li>Hasil kali silang yang nol</li>
    <li>Contoh r(u, v) = (u, v, u + v) dengan v = u</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua parameternya saling bergantung, hasil kali silangnya menjadi nol dan unsur luasnya hilang. Keadaan itu menandakan parameternya harus diganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kebebasan parameternya, lalu hitung hasil kali silangnya, kemudian ganti parameternya bila perlu, misalnya r(u, v) dengan v = u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameterisasi r(u, v) = (u, u, 2u) hanya menghasilkan kurva sehingga unsur luasnya nol. Latihan: periksa parameterisasi r(u, v) = (u, 2u, 3u). Kunci: r_u = (1, 2, 3) dan r_v = (0, 0, 0) memberi r_u × r_v = (0, 0, 0), merosot menjadi garis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang parameternya berimpit hanya di satu titik; titik itu tetap dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta menutup rangkaian permukaan parametrik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima unsur luas nol sebagai hasil yang wajar, padahal parameternya yang salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Luas Permukaan melalui Integral Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa fluks medan vektor; aliran melalui permukaan menjadi milik Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menghitung luas permukaan parametrik dari norma hasil kali silang dua vektor singgungnya, yaitu integral ‖r_u × r_v‖ du dv, di bawah syarat parameterisasi reguler dengan titik singular dikecualikan; integral skalar ini berbeda dari fluks vektor yang menjadi milik Buku 27 sampai Buku 28, dan prasyarat vektor singgung disediakan modul vektor dasar pada jalur baca, bukan mengandaikan Buku 22 sudah dibaca.</p>

  <details>
  <summary><h3>A. Luas permukaan sebagai integral skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan luas permukaan, lalu menjelaskan mengapa hasilnya skalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral panjang hasil kali silang</li>
    <li>Hasil bersatuan luas</li>
    <li>Contoh luas bidang miring di atas persegi satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas permukaan adalah integral skalar dari panjang hasil kali silang kedua vektor singgungnya. Hasilnya bersatuan luas dan tidak bergantung pada arah normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan parameterisasinya, lalu hitung panjang hasil kali silangnya, kemudian integralkan pada daerah parameternya, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 2x + 3y di atas persegi satuan memiliki luas √14 ≈ 3,74. Latihan: hitung luas bidang z = x − y di atas persegi satuan. Kunci: √(1 + 1² + (−1)²) · 1 = √3 ≈ 1,732.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak reguler; titik singular selalu dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai unsur luas Bab 8 dan integral lipat Buku 19 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan tanda arah pada luas, padahal luas selalu bernilai positif.</p>

  </details>

  <details>
  <summary><h3>B. Syarat parameterisasi reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kereguleran parameterisasi, lalu mengecualikan titik singularnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali silang yang tidak nol</li>
    <li>Titik singular pada kutub bola</li>
    <li>Contoh parameterisasi bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi reguler memiliki hasil kali silang yang tidak nol pada seluruh titiknya. Titik tempat hasil kali silang lenyap dikecualikan karena sumbangannya pada luas nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali silangnya, lalu cari titik yang membuatnya nol, kemudian kecualikan titik itu, misalnya parameterisasi bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameterisasi bola memiliki hasil kali silang a² sin φ yang lenyap di kedua kutubnya. Latihan: periksa nilai φ mana saja yang membuat hasil kali silang nol pada r(φ, θ) = (a sin φ cos θ, a sin φ sin θ, a cos φ). Kunci: sin φ = 0 terjadi di φ = 0 (kutub utara) dan φ = π (kutub selatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian bahwa titik singular tidak mengubah luas; pernyataannya dipakai langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab F Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap parameterisasi dengan hasil kali silang nol tetap sah, sehingga luasnya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>C. Luas permukaan bola dan silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas bola dan silinder, lalu mencocokkannya dengan rumus baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur luas bola ρ² sin φ</li>
    <li>Unsur luas silinder a du dv</li>
    <li>Contoh bola berjari-jari 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas bola berjari-jari R adalah 4πR², sedangkan luas selimut silinder berjari-jari a dan tinggi h adalah 2πah. Kedua rumus itu diperoleh langsung dari integral unsur luasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan parameterisasinya, lalu integralkan unsurnya, kemudian cocokkan dengan rumus baku, misalnya bola berjari-jari 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari 3 memiliki luas 36π, sedangkan selimut silinder berjari-jari 2 dan tinggi 5 memiliki luas 20π. Latihan: hitung luas bola berjari-jari 1. Kunci: ∫₀²π∫₀^π sin φ dφ dθ = 2π(2) = 4π ≈ 12,57.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas silinder dengan tutup; luas tutupnya dihitung terpisah sebagai cakram.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 2πR² untuk luas bola, sehingga hasilnya setengah dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>D. Luas grafik z = f(x, y)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas grafik, lalu memakai unsur akar yang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur √(1 + f_x² + f_y²) dA</li>
    <li>Daerah proyeksi pada bidang xy</li>
    <li>Contoh paraboloid z = x² + y² di atas cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas grafik dihitung dengan mengintegralkan akar dari satu ditambah kuadrat kedua turunan parsialnya. Daerah integralnya adalah proyeksi permukaan pada bidang xy.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsialnya, lalu susun unsurnya, kemudian integralkan pada proyeksinya, misalnya paraboloid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid z = x² + y² di atas cakram satuan memiliki luas (π/6)(5√5 − 1) ≈ 5,33. Latihan: susun integral luas paraboloid itu di atas cakram berjari-jari 2 dan hitung nilainya. Kunci: ∫₀²π∫₀² √(1 + 4r²) r dr dθ = (π/6)(17√17 − 1) ≈ 36,18.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik yang proyeksinya bertumpuk; bentuk itu dipecah pada lipatannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab E Bab 8 dan integral kutub Buku 20 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan akar pada daerah yang salah, sehingga luasnya tidak sesuai proyeksinya.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan luas dengan kasus khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa luas dengan kasus khusus, lalu menolak hasil yang menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus bidang datar dan bola</li>
    <li>Perbandingan dengan rumus baku</li>
    <li>Contoh bidang datar di atas persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas hasil perhitungan diperiksa dengan kasus khusus yang rumusnya sudah diketahui. Bidang datar dan bola menjadi pembanding yang paling mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kasus khususnya, lalu hitung dengan rumus baku, kemudian bandingkan hasilnya, misalnya bidang datar di atas persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 0 di atas persegi satuan memiliki luas 1, sesuai luas perseginya. Latihan: periksa luas bidang z = 2x di atas persegi satuan. Kunci: √(1 + 2² + 0²) · 1 = √5 ≈ 2,236.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus khusus permukaan yang terpotong; bentuk itu diperiksa pada bagiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta rumus bangun Buku 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima luas yang lebih kecil daripada luas proyeksinya, padahal kemiringan selalu memperbesar luas.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: permukaan yang menutup dirinya sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan yang menutup dirinya sendiri, lalu menjelaskan luas yang terhitung dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter yang menutup satu putaran penuh</li>
    <li>Luas yang berlipat</li>
    <li>Contoh silinder dengan sudut 0 sampai 4π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi yang menutup lebih dari satu putaran menghitung luas yang sama berkali-kali. Keadaan itu dikenali dari batas parameternya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas parameternya, lalu bandingkan dengan satu putaran, kemudian sesuaikan batasnya, misalnya silinder dengan sudut 0 sampai 4π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut silinder berjari-jari 1 tinggi 2 dengan sudut 0 sampai 4π terhitung seluas 8π, dua kali luas sebenarnya. Latihan: hitung luas selimut itu bila sudutnya 0 sampai 6π. Kunci: ∫₀⁶π∫₀² 1 dz dθ = 12π (tiga kali luas sebenarnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang menutup dirinya sendiri sebagian; bentuk itu diperiksa potongannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian luas permukaan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua putaran memberi luas yang sama dengan satu putaran, sehingga hasilnya terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Integral Permukaan Fungsi Skalar pada Grafik z = f(x,y)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa permukaan implisit dan tanpa permukaan parametrik umum; keduanya dibahas pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral permukaan pada permukaan yang dinyatakan sebagai grafik dua peubah.</p>

  <details>
  <summary><h3>A. Rumus ∬ g(x, y, z) dS pada grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus integral permukaan pada grafik, lalu menjelaskan tiap faktornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian z dengan f(x, y)</li>
    <li>Faktor akar unsur luas</li>
    <li>Contoh g = z pada bidang z = x + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grafik, peubah z diganti dengan f(x, y) dan unsurnya menjadi akar dari satu ditambah kuadrat turunan parsialnya. Faktor akar itu berasal dari kemiringan permukaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti z pada integrannya, lalu susun faktor akarnya, kemudian integralkan pada proyeksinya, misalnya g = z pada bidang z = x + y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada bidang z = x + y di atas persegi satuan bernilai √3 ≈ 1,73. Latihan: hitung integral x pada bidang yang sama. Kunci: ∫₀¹∫₀¹ x√3 dx dy = √3/2 ≈ 0,866.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas grafik yang proyeksinya berimpit; bentuk itu dipecah pada lipatannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai unsur luas Bab 8 dan Subbab D Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dA sebagai unsur permukaan, sehingga kemiringan permukaannya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Penilaian pada bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral permukaan pada bidang datar, lalu memakai faktor kemiringannya secara utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kemiringan yang konstan</li>
    <li>Penggantian z oleh persamaan bidang</li>
    <li>Contoh x + y pada bidang z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang datar, faktor unsurnya konstan sehingga dapat dikeluarkan dari integral. Integral yang tersisa hanya dihitung pada proyeksinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung faktor kemiringannya, lalu keluarkan faktor itu, kemudian integralkan pada proyeksinya, misalnya bidang datar z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x + y pada bidang z = 1 di atas persegi satuan bernilai 1. Latihan: hitung integral x y pada bidang yang sama. Kunci: dS = dx dy, sehingga ∫₀¹∫₀¹ xy dx dy = (1/2)(1/2) = 1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang yang tidak dapat ditulis sebagai grafik tegak; bentuk itu memakai Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur luas Subbab E Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung integral pada proyeksi lalu lupa mengalikan faktor kemiringannya.</p>

  </details>

  <details>
  <summary><h3>C. Penilaian pada paraboloid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral permukaan pada paraboloid, lalu memakai koordinat kutub untuk batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor akar yang bergantung jari-jari</li>
    <li>Batas kutub pada proyeksi</li>
    <li>Contoh g = z pada z = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada paraboloid, faktor unsurnya bergantung pada jari-jari sehingga batasnya lebih mudah ditulis dalam koordinat kutub. Integrannya juga berubah menjadi bentuk kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun faktor akarnya, lalu ubah batasnya ke kutub, kemudian integralkan, misalnya g = z pada paraboloid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada paraboloid z = x² + y² di atas cakram satuan bernilai π(25√5 + 1)/60 ≈ 2,98. Latihan: hitung integral g(x, y, z) = 1 + z pada paraboloid yang sama. Kunci: jumlah luas (π/6)(5√5 − 1) dan hasil contoh π(25√5 + 1)/60 memberi π(25√5 − 3)/20 ≈ 8,31.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas paraboloid yang terpotong bidang miring; bentuk itu memerlukan batas tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan integral kutub Buku 20 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah integrannya ke kutub tetapi lupa mengubah faktor unsurnya.</p>

  </details>

  <details>
  <summary><h3>D. Penilaian pada silinder sebagai grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral permukaan pada silinder yang ditulis sebagai grafik, lalu memeriksa batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Silinder sebagai grafik z = f(x, y)</li>
    <li>Batas proyeksi berupa persegi panjang atau pita</li>
    <li>Contoh selimut z = √(1 − x²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian silinder dapat ditulis sebagai grafik dengan proyeksi berupa persegi panjang atau pita, misalnya z = √(1 − x²) pada −1 ≤ x ≤ 1 dan 0 ≤ y ≤ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan silindernya sebagai grafik, lalu tentukan proyeksinya, kemudian integralkan pada batas itu, misalnya selimut z = √(1 − x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder z = √(1 − x²) di atas persegi −1 ≤ x ≤ 1 dan 0 ≤ y ≤ 2 memiliki luas ∫₀²∫₋₁¹ (1/√(1 − x²)) dx dy = 2π ≈ 6,283. Latihan: hitung luas silinder itu bila 0 ≤ y ≤ 3. Kunci: ∫₀³ π dy = 3π ≈ 9,425.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas silinder yang tidak dapat ditulis sebagai satu grafik; bentuk itu memakai Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan luas permukaan Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan proyeksi silinder sebagai persegi penuh, sehingga bagian yang tidak ada ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil integral permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral permukaan, lalu membandingkannya dengan taksiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari nilai fungsi terkecil dan terbesar</li>
    <li>Perkalian dengan luas permukaan</li>
    <li>Contoh g = z pada bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral permukaan terletak di antara nilai fungsi terkecil dan terbesarnya dikali luas permukaan. Perbandingan itu menangkap kekeliruan besar dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas permukaannya, lalu tentukan selang nilai fungsinya, kemudian apit hasilnya, misalnya g = z pada bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada bidang z = x + y di atas persegi satuan terletak antara 0 dan 2√3 ≈ 3,46. Latihan: apit integral z pada bidang z = 3 di atas persegi satuan. Kunci: z konstan 3 dan luas √(1+0+0)·1 = 1 memberi nilai tepat 3 dalam [3, 3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan taksiran Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan luas proyeksi, padahal pembandingnya harus luas permukaan.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: grafik yang tegak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali grafik yang tegak, lalu menjelaskan kegagalan penulisan z = f(x, y).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang tegak yang tidak dapat ditulis sebagai grafik</li>
    <li>Proyeksi yang mengecil menjadi garis</li>
    <li>Contoh bidang x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang tegak tidak dapat ditulis sebagai z = f(x, y) karena proyeksinya mengecil menjadi garis. Bidang seperti itu memerlukan penulisan x = f(y, z) atau y = f(x, z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa posisi bidangnya, lalu tentukan penulisan yang tepat, kemudian susun unsurnya, misalnya bidang x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang x = 1 di atas 0 ≤ y ≤ 1 dan 0 ≤ z ≤ 1 memiliki luas 1 dan harus ditulis x = f(y, z). Latihan: tuliskan bidang y = 2 di atas 0 ≤ x ≤ 1 dan 0 ≤ z ≤ 1 sebagai grafik beserta unsur luasnya. Kunci: y = 2 dengan y_x = 0, y_z = 0 sehingga dS = dx dz dan luasnya 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang miring yang proyeksinya berupa garis; bentuk itu jarang muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral pada grafik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa bidang tegak menjadi z = f(x, y), sehingga unsur luasnya menjadi nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Integral Permukaan pada Permukaan Parametrik r(u,v)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penilaian F · n dS dan tanpa curl; keduanya menjadi milik Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini memperluas penilaian integral permukaan ke parameterisasi umum dua peubah. Batas: parameterisasi umum tetap integral skalar; penilaian F · n dS dan curl F · n dS tidak dicakup. Parameterisasi umum ini tetap memakai prasyarat vektor dari modul jalur awal.</p>

  <details>
  <summary><h3>A. Rumus ∬ g(r(u, v)) ‖r_u × r_v‖ du dv</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus integral pada parameterisasi umum, lalu menjelaskan tiap unsurnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian posisi oleh parameternya</li>
    <li>Faktor ‖r_u × r_v‖</li>
    <li>Contoh g = z pada bola berjari-jari 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada parameterisasi umum, integrannya dievaluasi pada r(u, v) lalu dikalikan panjang hasil kali silangnya. Rumus itu memperumum rumus grafik pada Bab 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti posisinya dengan parameternya, lalu hitung panjang hasil kali silangnya, kemudian integralkan pada daerah parameternya, misalnya g = z pada bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada bola satuan bernilai nol karena bagian atas dan bawahnya saling menghapus. Latihan: hitung integral g(x, y, z) = 1 + z pada bola satuan. Kunci: ∫₀²π∫₀^π (1 + cos φ) sin φ dφ dθ = 4π + 0 = 4π ≈ 12,57.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan implisit yang sulit diparameterisasi; bentuk itu memakai Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai permukaan parametrik Bab 8 dan Subbab A Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi integrannya pada peubah parameter, bukan pada posisi permukaannya.</p>

  </details>

  <details>
  <summary><h3>B. Penilaian pada permukaan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral pada bola, lalu memakai parameterisasi sudut yang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi ρ sin φ cos θ dan seterusnya</li>
    <li>Faktor ρ² sin φ</li>
    <li>Contoh g = z² pada bola satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola, parameterisasi sudut memberi faktor ρ² sin φ sehingga unsurnya sederhana. Integran yang memuat z berubah menjadi ρ cos φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi bolanya, lalu ubah integrannya, kemudian integralkan pada batas sudutnya, misalnya g = z² pada bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z² pada bola satuan bernilai 4π/3. Latihan: hitung integral x² pada bola yang sama. Kunci: berdasarkan simetri x² + y² + z² = 1, nilainya sama yaitu 4π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bola yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor sin φ, sehingga hasilnya terlalu besar di dekat kutub.</p>

  </details>

  <details>
  <summary><h3>C. Penilaian pada silinder parametrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral pada silinder parametrik, lalu memakai faktor jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi dengan sudut dan tinggi</li>
    <li>Faktor a du dv pada silinder berjari-jari a</li>
    <li>Contoh g = z pada silinder berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada silinder berjari-jari a, parameterisasi sudut dan tinggi memberi faktor a sehingga unsurnya konstan. Integralnya menjadi keliling dikali integral sepanjang tingginya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi silindernya, lalu keluarkan faktor a, kemudian integralkan pada sudut dan tingginya, misalnya g = z pada silinder berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada silinder berjari-jari 2 dengan 0 ≤ z ≤ 3 bernilai 2·2π·(9/2) = 18π. Latihan: hitung integral 1 pada silinder yang sama. Kunci: luas selimut = 2π(2)(3) = 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas silinder yang sumbunya bukan sumbu z; bentuk itu memakai parameterisasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi silinder Buku 20 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai keliling 2π tanpa mengalikan jari-jarinya, sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Penilaian pada permukaan berbentuk kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral pada kerucut, lalu memakai parameterisasi dengan jari-jari berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi kerucut dengan tinggi dan sudut</li>
    <li>Faktor yang bergantung jari-jari</li>
    <li>Contoh g = 1 pada kerucut z = r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kerucut, parameterisasi memuat jari-jari yang berubah sehingga faktornya bergantung parameter itu. Unsurnya sering memuat akar dari kemiringannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi kerucutnya, lalu susun unsurnya, kemudian integralkan, misalnya g = 1 pada kerucut z = r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut z = r dengan 0 ≤ r ≤ 1 memiliki luas selimut π√2 ≈ 4,44. Latihan: hitung luas selimut kerucut z = 2r dengan 0 ≤ r ≤ 1. Kunci: dS = √(1 + 4) r dr dθ = √5 r dr dθ memberi ∫₀²π∫₀¹ √5 r dr dθ = π√5 ≈ 7,025.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerucut yang puncaknya tidak di titik asal; bentuknya memakai parameterisasi bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan geometri kerucut Buku 20 Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas alas kerucut sebagai luas selimutnya, sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil pada parameterisasi umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil parameterisasi umum, lalu membandingkannya dengan penulisan grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua parameterisasi</li>
    <li>Hasil yang harus sama</li>
    <li>Contoh bidang yang sama dengan dua parameterisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral tidak bergantung pada pilihan parameterisasi selama unsurnya benar. Perbandingan dua parameterisasi menjadi pemeriksaan yang kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan satu parameterisasi, lalu hitung dengan yang lain, kemudian bandingkan hasilnya, misalnya bidang yang sama dengan dua penulisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = x + y di atas persegi satuan memberi √3 pada kedua parameterisasi. Latihan: bandingkan penulisan grafik dan parametrik untuk bidang z = 2x di atas persegi satuan. Kunci: grafik dS = √5 dx dy dan parametrik r(u, v) = (u, v, 2u) memberi ‖r_u × r_v‖ = √5, sama-sama menghasilkan √5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang tidak reguler; bentuk itu dikecualikan seperti pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan Subbab A Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima dua hasil berbeda dari dua parameterisasi tanpa memeriksa kembali unsurnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: parameterisasi dengan daerah tak terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani daerah parameter tak terbatas, lalu memeriksa kekonvergenan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah parameter yang tak terbatas</li>
    <li>Integral yang menuju nilai hingga</li>
    <li>Contoh bidang tak terbatas dengan kepadatan menurun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah parameter yang tak terbatas masih dapat memberi nilai integral hingga bila integrannya menurun cukup cepat. Pemeriksaannya memakai limit batas atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batasnya sebagai limit, lalu integralkan, kemudian ambil limitnya, misalnya bidang tak terbatas dengan kepadatan menurun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral 1/(1 + x²) pada bidang z = 0 untuk x ∈ ℝ dan 0 ≤ y ≤ 1 bernilai ∫₀¹∫₋∞^∞ (1 + x²)⁻¹ dx dy = π. Latihan: hitung integral 1/(1 + x²)² pada daerah yang sama. Kunci: ∫₀¹ [½(x/(1+x²) + arctan x)]₋∞^∞ dy = π/2 ≈ 1,571.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral yang menuju tak hingga; kasus itu hanya disebut sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral permukaan parametrik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daerah tak terbatas selalu memberi nilai tak hingga, sehingga hasilnya ditolak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Orientasi Permukaan dan Pilihan Normal</h2></summary>

<p><strong>Batas bab:</strong> Tanpa fluks dan tanpa teorema divergensi; keduanya menjadi milik Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini membahas kebalikan dua sisi permukaan dan keharusan memilih normal yang konsisten.</p>

  <details>
  <summary><h3>A. Dua sisi permukaan dan normal satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan dua sisi permukaan, lalu memilih normal satuan pada salah satunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan normal yang berlawanan</li>
    <li>Normal satuan sebagai pembagi panjangnya</li>
    <li>Contoh bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan berorientasi memiliki dua sisi dengan normal satuan yang berlawanan arah. Pemilihan salah satu normal menentukan orientasi yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung vektor normalnya, lalu bagi dengan panjangnya, kemudian pilih arahnya, misalnya bidang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 3x + 4y memiliki normal satuan ±(−3, −4, 1)/√26. Latihan: tuliskan kedua normal satuan bidang z = 2x − 2y. Kunci: ±(−2, 2, 1)/√(4 + 4 + 1) = ±(−2, 2, 1)/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang hanya memiliki satu sisi seperti pita Möbius; bentuk itu disebut sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai normal permukaan Bab 8 dan vektor satuan Buku 15 Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai vektor normal tanpa membaginya dengan panjangnya, sehingga orientasinya tidak satuan.</p>

  </details>

  <details>
  <summary><h3>B. Normal luar pada permukaan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih normal luar pada permukaan tertutup, lalu menjelaskan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal luar sebagai arah menjauhi isi</li>
    <li>Tanda hasil integral yang bergantung orientasi</li>
    <li>Contoh bola berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan tertutup, normal luar mengarah menjauhi bagian dalamnya. Pada bola berpusat di titik asal, normal luar sejajar vektor posisinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bagian dalamnya, lalu pilih arah menjauhinya, kemudian periksa tandanya, misalnya bola berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari 2 memiliki normal luar sejajar (x, y, z). Latihan: tentukan normal luar tabung x² + y² = R² pada sisi lengkungnya. Kunci: sejajar (x, y, 0), dengan normal satuan (x/R, y/R, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tertutup dengan beberapa bagian terpisah; tiap bagian dipilih normalnya sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan parameterisasi bola Buku 20 Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih normal ke dalam pada sebagian permukaan, sehingga tandanya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Penulisan arah normal melalui tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan tanda arah normal, lalu menjelaskan pengaruhnya pada notasi integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda plus dan minus pada normal</li>
    <li>Notasi permukaan berorientasi</li>
    <li>Contoh bidang dengan dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah normal dituliskan sebagai tanda pada notasi permukaannya. Perbedaan tanda itu memisahkan dua orientasi yang mungkin pada permukaan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih arah normalnya, lalu tuliskan tandanya pada notasi, kemudian hitung integralnya, misalnya bidang dengan dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = x + y dapat ditulis dengan normal ke atas (−1, −1, 1)/√3 atau ke bawah (1, 1, −1)/√3. Latihan: tuliskan kedua normal satuan untuk bidang z = 2y. Kunci: ke atas (0, −2, 1)/√5 dan ke bawah (0, 2, −1)/√5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan tanda khusus untuk permukaan berpotongan; bentuk itu dibahas pada buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan notasi permukaan Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan notasi tanpa tanda, sehingga orientasi yang dipakai tidak jelas.</p>

  </details>

  <details>
  <summary><h3>D. Konsistensi normal pada seluruh permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konsistensi normal, lalu menemukan bagian yang arahnya terbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan arah pada tiap bagian</li>
    <li>Bagian yang terbalik pada parameterisasi</li>
    <li>Contoh silinder dengan tutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normal harus konsisten pada seluruh permukaan, termasuk pada bagian yang parameternya berbeda. Bagian yang arahnya terbalik dikenali dari tanda hasil kali silangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah tiap bagiannya, lalu bandingkan dengan bagian lain, kemudian betulkan tanda yang terbalik, misalnya silinder dengan tutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder dengan tutup atas memiliki normal mendatar pada selimut dan tegak (0, 0, 1) pada tutupnya. Latihan: periksa konsistensi normal luar pada tabung dengan dua tutup. Kunci: tutup atas (0, 0, 1), tutup bawah (0, 0, −1), selimut (cos θ, sin θ, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian tanda pada permukaan yang terpotong; bentuk itu diperiksa bagian demi bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta parameterisasi silinder Buku 20 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua bagian tanpa memeriksa arah normalnya, sehingga hasilnya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh orientasi pada integral skalar dan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengaruh orientasi pada dua jenis integral, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral skalar yang tidak terpengaruh</li>
    <li>Integral medan vektor yang berubah tanda</li>
    <li>Contoh luas dan fluks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar memakai panjang hasil kali silang sehingga tidak terpengaruh orientasi. Integral medan vektor memakai normal berarah sehingga tandanya berubah bila orientasinya dibalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis integralnya, lalu periksa ketergantungan orientasinya, kemudian simpulkan pengaruhnya, misalnya luas dan fluks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas bola tidak berubah bila orientasinya dibalik, sedangkan fluksnya berubah tanda. Latihan: tentukan pengaruh orientasi pada massa selimut. Kunci: tetap sama karena massa memakai integral skalar ∬_S σ dS yang tak bergantung arah normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral medan vektor secara rinci; pembahasannya ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan orientasi kurva Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda luas karena mengira orientasi memengaruhi integral skalar.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: permukaan yang tidak dapat diorientasikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan yang tidak dapat diorientasikan, lalu menjelaskan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita yang berpilin sebelum bertemu</li>
    <li>Normal yang tidak dapat konsisten</li>
    <li>Contoh pita Möbius</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian permukaan tidak dapat diberi normal yang konsisten pada seluruh permukaannya. Pada permukaan seperti itu integral berorientasi tidak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama telusuri normalnya sepanjang permukaan, lalu periksa apakah arahnya kembali terbalik, kemudian simpulkan orientasinya, misalnya pita Möbius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita Möbius tidak dapat diorientasikan sehingga integral berorientasi tidak didefinisikan di atasnya. Latihan: periksa orientasi pita yang dipilin dua kali (360°). Kunci: dapat diorientasikan karena memiliki dua sisi berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian ketidakorientasian; pernyataannya dipakai sebagai pengenalan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian orientasi permukaan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua permukaan dapat diorientasikan, sehingga muncul normal yang berlompatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Proyeksi Permukaan pada Bidang Koordinat dan Batasnya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggantian peubah umum; proyeksi dipakai untuk menyusun batas integral permukaan.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih bidang proyeksi yang membuat batas integrasi paling sederhana.</p>

  <details>
  <summary><h3>A. Memilih bidang proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bidang proyeksi, lalu menjelaskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi pada xy, yz, atau xz</li>
    <li>Pilihan yang menghindari proyeksi berupa garis</li>
    <li>Contoh bidang tegak x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang proyeksi dipilih agar hasil proyeksinya berupa wilayah berdimensi dua, bukan garis. Bidang yang tegak terhadap suatu arah tidak boleh diproyeksikan pada bidang yang memuat arah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kemiringan permukaannya, lalu pilih bidang proyeksinya, kemudian susun batasnya, misalnya bidang tegak x = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang x = 1 diproyeksikan pada bidang yz, bukan pada bidang xy. Latihan: pilih bidang proyeksi untuk bidang y = 3. Kunci: bidang xz (karena y = 3 tegak lurus terhadap bidang xz).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas proyeksi miring; bidang proyeksi selalu bidang koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab F Bab 10 serta bidang koordinat pada Buku 15 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan bidang tegak pada bidang yang memuat arahnya, sehingga proyeksinya menjadi garis.</p>

  </details>

  <details>
  <summary><h3>B. Batas proyeksi pada bidang koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas proyeksi, lalu memeriksa bentuknya pada bidang yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dari persamaan permukaan lain</li>
    <li>Irisan dua permukaan sebagai batas</li>
    <li>Contoh bola dan bidang z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas proyeksi berasal dari irisan permukaan yang dihitung dengan permukaan pembatas lainnya. Irisan itu diproyeksikan pada bidang yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari irisan permukaannya, lalu proyeksikan irisannya, kemudian susun batasnya, misalnya bola dan bidang z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola x² + y² + z² = 4 yang dipotong bidang z = 1 memproyeksikan cakram berjari-jari √3 pada bidang xy. Latihan: tentukan batas proyeksi belahan atas bola itu yang dipotong bidang z = 0. Kunci: cakram x² + y² ≤ 4 (jari-jari 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas irisan yang menghasilkan dua kurva terpisah; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A serta irisan permukaan pada Buku 20 Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari bola sebagai batas proyeksi, sehingga bagian yang terpotong ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Unsur luas pada proyeksi miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung unsur luas pada proyeksi miring, lalu menjelaskan faktor pembesarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor akar dari kemiringan</li>
    <li>Perbandingan luas proyeksi dan luas permukaan</li>
    <li>Contoh bidang miring di atas persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur luas pada proyeksi miring lebih besar daripada unsur luas proyeksinya. Faktor pembesarnya adalah akar dari satu ditambah kuadrat turunan parsialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung faktor kemiringannya, lalu kalikan dengan unsur proyeksi, kemudian integralkan, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = 2x + 2y di atas persegi satuan memiliki luas √(1 + 4 + 4) = 3 kali luas proyeksinya. Latihan: hitung faktor itu untuk bidang z = 3x − 4y. Kunci: √(1 + 3² + (−4)²) = √26 ≈ 5,099.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang menutupi proyeksinya lebih dari sekali; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A serta unsur luas pada Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai unsur proyeksi tanpa faktor kemiringan, sehingga luasnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Proyeksi untuk permukaan implisit sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memproyeksikan permukaan implisit sederhana, lalu menyusun integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk implisit F(x, y, z) = 0</li>
    <li>Penyelesaian z secara eksplisit</li>
    <li>Contoh z² + x² = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan implisit sederhana dapat diselesaikan menjadi bentuk eksplisit pada satu peubah. Penyelesaian itu memilih bidang proyeksi yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan persamaannya, lalu tentukan cabang yang dipakai, kemudian susun integralnya, misalnya z² + x² = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z² + x² = 1 memberi dua cabang z = ±√(1 − x²) pada proyeksi bidang xy. Latihan: tentukan cabang untuk y² + z² = 4 sebagai fungsi (x, z). Kunci: dua cabang y = ±√(4 − z²) pada −2 ≤ z ≤ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan implisit yang tidak dapat diselesaikan; bentuk itu memakai parameterisasi Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil satu cabang saja pada permukaan yang memiliki dua cabang, sehingga luasnya setengah.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan batas proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas proyeksi, lalu mencocokkannya dengan ukuran geometrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan dengan irisan mendatar</li>
    <li>Pemeriksaan dengan gambar potongan</li>
    <li>Contoh kerucut terpotong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas proyeksi diperiksa dengan membandingkannya pada beberapa ketinggian. Batas yang mengecil sesuai potongan geometrinya menandakan susunannya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil beberapa ketinggian, lalu periksa jari-jari irisannya, kemudian cocokkan dengan batas proyeksinya, misalnya kerucut terpotong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut z = r terpotong antara z = 1 dan z = 2 memiliki batas proyeksi berupa cincin 1 ≤ r ≤ 2. Latihan: periksa batas proyeksi kerucut z = r antara z = 0 dan z = 3. Kunci: cakram berjari-jari 3 (0 ≤ r ≤ 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan dengan potongan mendatar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan geometri kerucut Buku 20 Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima batas proyeksi yang tidak berubah terhadap ketinggian pada bangun yang mengecil.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: proyeksi yang bertumpuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali proyeksi yang bertumpuk, lalu memecah permukaannya per bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua cabang yang menutupi proyeksi yang sama</li>
    <li>Pemecahan per cabang</li>
    <li>Contoh bola penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang menutupi proyeksinya dua kali harus dipecah menjadi dua bagian. Pada bola penuh, bagian atas dan bawah menutupi cakram yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bagian yang bertumpuk, lalu pecah permukaannya, kemudian jumlahkan hasilnya, misalnya bola penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola penuh diproyeksikan pada cakram yang sama oleh bagian atas dan bawahnya sehingga dipecah dua. Latihan: periksa proyeksi permukaan z² = x² + y² (z ≥ 0) pada bidang xy. Kunci: satu cabang tunggal z = √(x² + y²), tidak bertumpuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas proyeksi yang bertumpuk lebih dari dua kali; bentuk itu dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E serta menutup rangkaian proyeksi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sekali pada proyeksi yang ditutupi dua kali, sehingga hasilnya setengah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Integral Permukaan: Massa Selimut dan Kepadatan Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa momen inersia dan tanpa pusat massa selimut; kedua besaran itu tidak ditagih pada buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menghitung massa lapisan tipis dengan kepadatan yang bervariasi di permukaan.</p>

  <details>
  <summary><h3>A. Massa selimut sebagai integral kepadatan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa selimut, lalu menafsirkan satuan kepadatan permukaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan bersatuan massa per luas</li>
    <li>Integral kepadatan terhadap unsur luas</li>
    <li>Contoh selimut silinder berkepadatan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa selimut sama dengan integral permukaan kepadatan permukaannya. Kepadatan bersatuan massa per luas sehingga hasilnya bersatuan massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi selimutnya, lalu tuliskan kepadatannya, kemudian integralkan terhadap unsur luasnya, misalnya selimut silinder berkepadatan tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut silinder berjari-jari 2 dan tinggi 3 berkepadatan tetap 4 memiliki massa 4·12π = 48π. Latihan: hitung massa selimut silinder berjari-jari 1 dan tinggi 4 berkepadatan 2. Kunci: M = 2·(2π·1·4) = 16π ≈ 50,27.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut dengan ketebalan berubah; selimut selalu dianggap tipis seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral permukaan Bab 11 dan kepadatan Buku 16 Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kepadatan dengan volume silinder, padahal yang dipakai luas selimutnya.</p>

  </details>

  <details>
  <summary><h3>B. Kepadatan yang berubah pada selimut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kepadatan yang berubah, lalu menghitungnya lewat parameter permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan sebagai fungsi posisi pada permukaan</li>
    <li>Penggantian posisi oleh parameternya</li>
    <li>Contoh kepadatan z pada silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan yang berubah dinyatakan sebagai fungsi posisi lalu diubah ke parameter permukaannya. Setelah itu integralnya diselesaikan seperti biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan kepadatannya, lalu ganti posisinya dengan parameter, kemudian integralkan pada batasnya, misalnya kepadatan z pada silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut silinder berjari-jari 2 dengan 0 ≤ z ≤ 3 berkepadatan z memiliki massa 2·2π·(9/2) = 18π. Latihan: hitung massa selimut itu bila kepadatan z². Kunci: M = 2·2π∫₀³ z² dz = 4π(9) = 36π ≈ 113,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kepadatan yang bergantung pada bahan selimut; kepadatan hanya bergantung posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata kepadatan di kedua ujung selimut, sehingga bagian tengahnya terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Massa selimut bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa selimut bola, lalu memakai simetri untuk memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi bola dengan sudut</li>
    <li>Faktor ρ² sin φ</li>
    <li>Contoh kepadatan z² pada bola satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selimut bola memakai parameterisasi sudut dengan faktor ρ² sin φ. Kepadatan yang memuat z berubah menjadi bentuk kosinus kolatitud.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi bolanya, lalu ubah kepadatannya, kemudian integralkan pada batas sudutnya, misalnya kepadatan z² pada bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut bola berjari-jari 2 berkepadatan 1 + z² memiliki massa 4(4π) + 64π/3 = 112π/3 ≈ 117,29. Latihan: hitung massa selimut itu bila kepadatan 2 + y². Kunci: 2(16π) + 64π/3 = 160π/3 ≈ 167,55.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut bola yang hanya sebagian; bentuk itu memakai batas sudut terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab B Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor sin φ, sehingga massa di dekat kutub terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Massa selimut pada grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa selimut pada permukaan grafik, lalu memakai unsur akar kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur √(1 + f_x² + f_y²)</li>
    <li>Kepadatan sebagai fungsi tiga peubah</li>
    <li>Contoh selimut bidang z = x + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selimut pada permukaan grafik memakai unsur akar kemiringannya. Kepadatannya boleh bergantung pada ketiga peubah, termasuk z yang diganti oleh f(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun unsur akarnya, lalu ganti z pada kepadatannya, kemudian integralkan pada proyeksinya, misalnya bidang z = x + y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut bidang z = 2x + 2y di atas persegi satuan berkepadatan 1 memiliki massa 3. Latihan: hitung massa selimut itu bila kepadatan z. Kunci: ∫₀¹∫₀¹ (2x + 2y)·3 dx dy = 3(1 + 1) = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selimut grafik yang terpotong bagian lain; bentuk itu memakai batas tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas proyeksi sebagai luas selimut, sehingga massa kemiringan terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan massa selimut dengan taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa massa selimut dengan taksiran, lalu menolak hasil di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari kepadatan terkecil dan terbesar</li>
    <li>Perkalian dengan luas selimut</li>
    <li>Contoh kepadatan 2 sampai 5 pada selimut luas 12π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa selimut terletak di antara kepadatan terkecil dan terbesarnya dikali luas selimutnya. Hasil di luar selang itu pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas selimutnya, lalu tentukan selang kepadatannya, kemudian apit hasilnya, misalnya kepadatan 2 sampai 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut seluas 12π berkepadatan antara 2 dan 5 bermassa antara 24π dan 60π. Latihan: apit massa selimut seluas 4π berkepadatan antara 1 dan 3. Kunci: 1·4π ≤ M ≤ 3·4π, sehingga 4π ≤ M ≤ 12π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan taksiran Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan massa dengan luas proyeksi, padahal pembandingnya luas selimut.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: selimut yang melipat menutupi dirinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali selimut yang melipat, lalu menghindari luas yang terhitung dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang melipat kembali ke proyeksinya</li>
    <li>Parameterisasi yang hanya menutupi satu sisi</li>
    <li>Contoh r(u, v) = (u², v, 0) pada −1 ≤ u ≤ 1 dan 0 ≤ v ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selimut yang melipat menutupi sebagian proyeksinya dua kali sehingga luasnya mudah terhitung ganda. Keadaan itu dikenali dari arah normal yang berbalik pada lipatannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari lipatan permukaannya, lalu pecah parameternya, kemudian jumlahkan hasil tiap bagian, misalnya r(u, v) = (u², v, 0) pada −1 ≤ u ≤ 1 dan 0 ≤ v ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameterisasi r(u, v) = (u², v, 0) pada −1 ≤ u ≤ 1 dan 0 ≤ v ≤ 1 melipat dua kali menutupi persegi satuan sehingga ∬ dS = 2. Latihan: hitung integralnya bila 0 ≤ u ≤ 1. Kunci: ∫₀¹∫₀¹ 2u du dv = 1 (luas sebenarnya tanpa lipatan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lipatan yang berimpit tepat pada satu kurva; kurva itu tidak menambah luas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan Subbab D Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sekali pada lipatan yang menutupi proyeksi dua kali, sehingga luasnya setengah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendahuluan Aliran Permukaan sebagai Persiapan Teorema</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan fluks dan tanpa teorema Green, Stokes, maupun Gauss; ketiganya menjadi milik Buku 27 dan Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini mengantar gagasan aliran melalui permukaan yang dirampungkan pada teorema Green, Stokes, dan Gauss.</p>

  <details>
  <summary><h3>A. Gagasan aliran melalui potongan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan aliran, lalu menyebutkan besaran yang menentukan besarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran sebagai banyaknya zat yang melewati permukaan</li>
    <li>Pengaruh besar medan dan sudutnya</li>
    <li>Contoh aliran air melalui jaring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran melalui permukaan menyatakan banyaknya zat yang melewatinya per satuan waktu. Besarnya bergantung pada besar medan, luas permukaan, dan sudut antara medan dengan normalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bayangkan zat yang melewati permukaan, lalu perhatikan arah medannya, kemudian hubungkan dengan sudutnya, misalnya aliran air melalui jaring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran air paling besar bila arahnya tegak lurus permukaan jaring. Latihan: jelaskan aliran air yang sejajar permukaan jaring. Kunci: fluks bernilai nol karena tidak ada komponen kecepatan yang menembus normal permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perhitungan aliran; perhitungannya ada pada Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan vektor Bab 7 dan permukaan berorientasi Bab 12. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aliran hanya bergantung pada besar medan, sehingga sudutnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Sudut antara medan dan normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengaruh sudut, lalu memakai kosinus sudutnya pada aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kosinus sudut</li>
    <li>Aliran nol pada arah sejajar permukaan</li>
    <li>Contoh medan tegak dan miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian medan yang melewati permukaan adalah komponennya sepanjang normal, yaitu besar medan dikali kosinus sudutnya. Komponen sejajar permukaan tidak melewatinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan sudutnya, lalu hitung kosinusnya, kemudian kalikan dengan besar medannya, misalnya medan tegak dan miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan berkekuatan 5 dengan sudut 60° terhadap normal memberi komponen 5 cos 60° = 2,5. Latihan: hitung komponen medan berkekuatan 8 dengan sudut 45°. Kunci: 8 cos 45° = 4√2 ≈ 5,657.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran pada permukaan yang melengkung tajam; bentuk itu dijumlahkan per potongan kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali titik Buku 15 Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai besar medan tanpa kosinus sudut, sehingga aliran yang sejajar permukaan ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Aliran pada permukaan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan aliran pada permukaan tertutup, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran keluar sebagai nilai positif</li>
    <li>Aliran masuk sebagai nilai negatif</li>
    <li>Contoh balon yang mengembang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan tertutup dengan normal luar, aliran positif berarti zat keluar dan aliran negatif berarti zat masuk. Tafsiran itu menjadi dasar teorema divergensi di buku berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih normal luarnya, lalu hitung aliran bersihnya, kemudian tafsirkan tandanya, misalnya balon yang mengembang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balon yang mengembang memiliki aliran keluar positif, sedangkan yang mengempis bernilai negatif. Latihan: tafsirkan aliran nol pada permukaan tertutup. Kunci: jumlah fluida yang masuk sama dengan yang keluar (tanpa sumber/lubang bersih).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perhitungan aliran bersih dengan teorema; teoremanya ada pada Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan normal luar Bab 12. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih normal ke dalam, sehingga tanda aliran keluar dan masuk tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Aliran dan sumber di dalam permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan aliran dengan sumber di dalamnya, lalu menjelaskan aliran nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber yang menambah zat</li>
    <li>Aliran nol tanpa sumber dan tanpa bocor</li>
    <li>Contoh pancuran di dalam kotak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran bersih melalui permukaan tertutup ditentukan oleh sumber atau bocoran di dalamnya. Tanpa keduanya, aliran bersihnya nol meskipun zat bergerak di dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sumber di dalamnya, lalu hitung aliran bersihnya, kemudian simpulkan tanda atau nolnya, misalnya pancuran di dalam kotak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak tertutup dengan pancuran di dalamnya memiliki aliran bersih nol bila airnya tidak menumpuk. Latihan: jelaskan aliran bersih pada kotak yang bocor. Kunci: aliran bersih positif bila laju keluar melebihi laju masuk (ada sumber di dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian hubungan itu; hubungannya dinyatakan sebagai gambaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C serta menyiapkan gagasan sumber/divergensi untuk Buku 24 dan Buku 28. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap zat yang bergerak di dalam selalu menghasilkan aliran bersih bukan nol.</p>

  </details>

  <details>
  <summary><h3>E. Pembagian tugas dengan Buku 27 dan Buku 28</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan pembagian tugas, lalu menempatkan topik aliran pada buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran sebagai pengantar di buku ini</li>
    <li>Fluks dan teoremanya di Buku 27 dan Buku 28</li>
    <li>Contoh fluks dan divergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini hanya mengantar gagasan aliran secara kualitatif. Perhitungan fluks, teorema Stokes, dan teorema divergensi menjadi milik Buku 27 dan Buku 28.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali topiknya, lalu periksa apakah memerlukan perhitungan integral medan, kemudian tempatkan pada buku yang sesuai, misalnya fluks dan divergensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan fluks medan melalui bola ada di Buku 27, sedangkan teorema divergensinya di Buku 28. Latihan: tempatkan topik sirkulasi medan pada buku yang tepat. Kunci: sirkulasi medan vektor dibahas pada integral garis vektor di Buku 24 dan Teorema Stokes di Buku 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi Buku 27 dan Buku 28 secara rinci; pembagian tugasnya disebut satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan batas berkas Buku 21. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung fluks di buku ini, sehingga muncul rumus yang belum siap dipakai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: aliran yang tampak bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali aliran yang tampak bukan nol, lalu menjelaskan mengapa aliran bersihnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zat yang berputar di dalam permukaan</li>
    <li>Aliran masuk dan keluar yang saling menghapus</li>
    <li>Contoh pusaran air</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zat yang berputar di dalam permukaan tertutup dapat menghasilkan aliran masuk dan keluar yang sama besar sehingga aliran bersihnya nol. Keadaan itu dikenali dari tidak adanya sumber maupun bocoran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah putarannya, lalu hitung aliran masuk dan keluarnya, kemudian jumlahkan keduanya, misalnya pusaran air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusaran air di dalam kotak tertutup memberi aliran bersih nol meskipun airnya bergerak cepat. Latihan: jelaskan aliran bersih pada pusaran yang disertai bocoran keluar. Kunci: aliran bersih menjadi positif sebesar debit bocoran yang menembus batas kotak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perhitungan pusaran secara kuantitatif; contohnya hanya bersifat gambaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta menutup pendahuluan aliran. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gerakan cepat selalu berarti aliran bersih besar, padahal arah masuk dan keluarnya dapat saling menghapus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Integral Garis dan Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada medan vektor; kesalahan itu dibahas pada buku berikutnya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti lupa parameterisasi, normal terbalik, dan batas parameter yang salah.</p>

  <details>
  <summary><h3>A. Lupa parameterisasi kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan lupa parameterisasi, lalu memperbaikinya sebelum mengintegralkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran yang masih memuat x dan y</li>
    <li>Batas integrasi yang tidak jelas</li>
    <li>Contoh pengintegralan langsung pada ruas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan ini muncul saat integrannya masih memuat peubah bebas tanpa parameter. Akibatnya batas integrasinya tidak terdefinisi dan hasilnya tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah pada integrannya, lalu parameterisasi kurvanya, kemudian tentukan batasnya, misalnya pengintegralan langsung pada ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integrannya masih memuat x dan y pada ruas garis, sehingga parameterisasinya belum dipakai. Latihan: periksa integran f(x, y) = x + y pada lingkaran r(t) = (cos t, sin t). Kunci: harus diubah menjadi cos t + sin t sebelum diintegralkan terhadap t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi yang rumit; contoh kesalahannya memakai kurva baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai parameterisasi Bab 3 dan integral garis Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan terhadap x lalu memakai batas titik ujung, sehingga nilainya bukan integral garis.</p>

  </details>

  <details>
  <summary><h3>B. Lupa unsur ds</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan lupa unsur ds, lalu memeriksa satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran terintegral tanpa panjang turunan</li>
    <li>Satuan hasil yang tidak sesuai</li>
    <li>Contoh fungsi tetap pada kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan ini muncul saat integrannya diintegralkan terhadap parameter tanpa panjang turunannya. Satuannya menjadi salah karena tidak ada faktor panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa unsurnya, lalu bandingkan satuannya, kemudian tambahkan panjang turunannya, misalnya fungsi tetap pada kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 1 pada ruas panjang 3 harus bernilai 3, bukan 1 karena unsurnya ds. Latihan: periksa hasil integral f = 2 pada ruas panjang 5. Kunci: 2 · 5 = 10 (bukan 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas unsur ds pada permukaan; unsurnya dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur ds Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dt sama dengan ds pada kurva yang ditempuh dengan kecepatan bukan satu.</p>

  </details>

  <details>
  <summary><h3>C. Normal terbalik pada integral permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali normal terbalik, lalu memeriksa arahnya pada seluruh permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda hasil yang berlawanan</li>
    <li>Pemeriksaan arah pada tiap bagian</li>
    <li>Contoh tutup dan selimut tabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normal yang terbalik tidak mengubah luas, tetapi membalik tanda pada besaran berorientasi. Kesalahan itu dikenali dari tanda hasil yang berlawanan dengan perkiraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah normal tiap bagian, lalu bandingkan tandanya, kemudian betulkan yang terbalik, misalnya tutup dan selimut tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup tabung memakai normal tegak, sedangkan selimutnya mendatar, sehingga tandanya harus diperiksa terpisah. Latihan: periksa arah normal luar pada bola berongga 1 ≤ ρ ≤ 2. Kunci: kulit luar (ρ = 2) mengarah keluar menjauhi asal; kulit dalam (ρ = 1) mengarah ke titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian tanda pada teorema; bahasan itu ada pada Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan orientasi permukaan Bab 12. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu normal untuk seluruh bagian permukaan, sehingga tandanya berlompatan.</p>

  </details>

  <details>
  <summary><h3>D. Batas parameter yang salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas parameter yang salah, lalu mencocokkannya dengan gambar kurvanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang tidak menutupi kurva penuh</li>
    <li>Batas yang melebihi satu putaran</li>
    <li>Contoh lingkaran dan heliks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas parameter yang salah membuat kurvanya hanya tertempuh sebagian atau berulang. Pencocokan dengan gambar kurva menjadi cara tercepat menemukannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar kurvanya, lalu periksa batas parameternya, kemudian sesuaikan batasnya, misalnya lingkaran dan heliks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran penuh memerlukan batas 0 sampai 2π, bukan 0 sampai π. Latihan: periksa batas untuk satu putaran heliks r(t) = (cos t, sin t, t). Kunci: 0 ≤ t ≤ 2π agar sudut θ menempuh satu putaran penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang batasnya bergantung pada sudut; bentuk itu ada pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas parameter Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas 0 sampai π untuk lingkaran penuh, sehingga hasilnya setengah.</p>

  </details>

  <details>
  <summary><h3>E. Menukar urutan penilaian pada permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penukaran urutan penilaian, lalu mengembalikan urutan yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian peubah sebelum menentukan batas</li>
    <li>Batas yang masih memuat peubah lain</li>
    <li>Contoh integral pada paraboloid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada integral permukaan, peubah diganti lebih dahulu, baru batasnya disusun. Menukar urutan itu menyisakan peubah pada batas sehingga integralnya tidak dapat diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti peubahnya, lalu susun batasnya, kemudian periksa peubah yang tersisa, misalnya integral pada paraboloid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral pada paraboloid memerlukan penggantian z = x² + y² sebelum batas kutubnya disusun. Latihan: periksa urutan pada integral permukaan silinder z² + y² = 4 dengan 0 ≤ x ≤ 1. Kunci: parameterisasi (x, 2 cos θ, 2 sin θ) dahulu, hitung ‖r_x × r_θ‖ = 2, lalu integralkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas urutan pada integral lipat tiga; urutan itu ada pada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan Subbab A Bab 10. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun batas lebih dahulu lalu mengganti peubah, sehingga batasnya menjadi tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kesalahan yang saling menghapus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan yang saling menghapus, lalu memeriksa langkahnya satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kesalahan dengan tanda berlawanan</li>
    <li>Hasil yang tampak benar</li>
    <li>Contoh faktor dua yang terhapus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kesalahan dengan arah berlawanan dapat saling menghapus sehingga hasilnya tampak benar. Karena itu pemeriksaan langkah tetap diperlukan meskipun hasilnya sesuai perkiraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa setiap langkahnya, lalu bandingkan dengan kasus khusus, kemudian ulangi bagian yang meragukan, misalnya faktor dua yang terhapus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: faktor dua yang hilang pada unsur luas dapat tertutup oleh batas yang juga salah faktor dua. Latihan: periksa langkah pada integral permukaan bola berjari-jari 2. Kunci: pastikan R² = 4 hadir di dS = 4 sin φ dφ dθ dan batas φ ∈ [0, π], θ ∈ [0, 2π].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan formal dengan bukti; pemeriksaan dilakukan dengan kasus khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian kesalahan umum. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan langkahnya benar hanya karena hasil akhirnya sesuai perkiraan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Peta Keputusan: Integral Garis, Permukaan, atau Lipat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral medan vektor; peta keputusan dibatasi pada integral skalar dan integral lipat.</p>

<p><strong>Catatan:</strong> Bab ini menyusun kriteria pemilihan jenis integral berdasarkan besaran yang dicari.</p>

  <details>
  <summary><h3>A. Pertanyaan pertama: objek atau besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pertanyaan pertama peta keputusan, lalu menentukan objek perhitungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek berupa kurva, permukaan, atau benda</li>
    <li>Besaran yang dicari pada objek itu</li>
    <li>Contoh massa kawat dan massa selimut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama peta keputusan adalah menentukan objeknya: kurva, permukaan, atau benda berdimensi tiga. Objek itu langsung menunjuk jenis integral yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan objeknya, lalu tentukan besarannya, kemudian pilih jenis integralnya, misalnya massa kawat dan massa selimut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa kawat memakai integral garis, sedangkan massa selimut memakai integral permukaan. Latihan: tentukan jenis integral untuk massa benda pejal berkepadatan ruang. Kunci: memakai integral lipat tiga ∭_E δ(x, y, z) dV (Buku 19/20).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas objek berupa titik; besaran pada titik dihitung tanpa integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva Bab 2 dan permukaan Bab 11 serta integral lipat Buku 19 Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2, §16.6, dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integral lipat untuk besaran pada kurva, sehingga muncul peubah yang tidak diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan kedua: dimensi wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pertanyaan kedua, lalu mencocokkan dimensi wilayah dengan jenis integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah satu, dua, dan tiga dimensi</li>
    <li>Pencocokan dimensi dengan unsur integralnya</li>
    <li>Contoh kawat, selimut, dan balok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah kedua adalah mencocokkan dimensi wilayah dengan unsur integralnya. Unsur ds untuk kurva, dS untuk permukaan, dan dV untuk benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ukur dimensi wilayahnya, lalu pilih unsurnya, kemudian susun integralnya, misalnya kawat, selimut, dan balok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat memakai ds, selimut memakai dS, dan balok memakai dV. Latihan: tentukan unsur yang dipakai pada plat datar tipis di bidang xy. Kunci: memakai unsur luas datar dA = dx dy (integral lipat dua).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah berdimensi pecahan seperti fractal; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur integral Bab 8 serta Buku 19 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2, §16.6, dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dV pada wilayah dua dimensi, sehingga hasilnya bersatuan salah.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan ketiga: jenis kepadatan atau fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai pertanyaan ketiga, lalu memastikan satuan fungsi sesuai wilayahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan linier, permukaan, dan ruang</li>
    <li>Satuan fungsi yang sesuai</li>
    <li>Contoh kepadatan kg/m, kg/m², dan kg/m³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah ketiga adalah memeriksa satuan fungsi terhadap wilayahnya. Kepadatan linier bersatuan massa per panjang, kepadatan permukaan massa per luas, dan kepadatan ruang massa per volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuan fungsinya, lalu cocokkan dengan wilayahnya, kemudian susun integralnya, misalnya tiga jenis kepadatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 3 kg/m pada kawat 2 m memberi massa 6 kg, sedangkan kepadatan 3 kg/m² pada selimut 2 m² juga 6 kg. Latihan: tentukan satuan hasil untuk kepadatan ruang 3 kg/m³ pada balok 2 m³. Kunci: 3 kg/m³ × 2 m³ = 6 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan satuan Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2, §16.6, dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satuan kepadatan ruang pada besaran permukaan, sehingga hasilnya tidak sesuai besarannya.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan dalam satu tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tabel peta keputusan, lalu memilih rumus untuk soal baru dalam satu langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris objek dan kolom besaran</li>
    <li>Rumus yang tertulis pada setiap sel</li>
    <li>Contoh empat soal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel peta keputusan memuat objek pada barisnya dan besaran pada kolomnya. Setiap sel berisi rumus yang dipakai sehingga pemilihan tidak perlu diulang dari awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan barisnya, lalu tentukan kolomnya, kemudian bacalah rumusnya, misalnya empat soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel massa kawat berisi ∫ρ ds, sedangkan sel massa selimut berisi ∬σ dS. Latihan: bacakan rumus untuk luas permukaan parametrik r(u, v). Kunci: L(S) = ∬_D ‖r_u × r_v‖ du dv.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan dua jenis integral sekaligus; bentuk itu dipecah pada Bab 22.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C serta memperluas peta keputusan Bab 7 (Subbab 7E). Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2, §16.6, dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca tabel tanpa memeriksa satuan fungsinya, sehingga rumus yang dipilih tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang dapat dikerjakan dua cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal yang dapat dikerjakan dua cara, lalu memilih cara yang lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas permukaan yang juga dapat dihitung dengan integral lipat</li>
    <li>Perbandingan panjang langkah</li>
    <li>Contoh bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal dapat dikerjakan dengan dua jenis integral dan memberi hasil sama. Pilihan dijatuhkan pada cara yang batasnya lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kerjakan dengan cara pertama, lalu periksa kemungkinan cara kedua, kemudian bandingkan panjang langkahnya, misalnya bidang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas bidang datar dapat dihitung sebagai luas proyeksi kali faktor kemiringan atau lewat integral permukaan. Latihan: bandingkan kedua cara untuk bidang z = 2x di atas [0, 1]×[0, 1]. Kunci: proyeksi luas 1 dikali √5 = √5; integral permukaan ∫₀¹∫₀¹ √5 dx dy = √5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian kesamaan kedua cara; kesamaannya dipakai sebagai pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menutup rangkaian peta keputusan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2, §16.6, dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cara yang lebih panjang hanya karena sudah terbiasa, sehingga langkahnya berlipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu Integral Garis Skalar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa medan vektor dan tanpa aplikasi momen; keduanya berada di luar batas buku ini.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan berbagai bentuk kurva dan integrand dalam satu rangkaian latihan integral garis.</p>

  <details>
  <summary><h3>A. Latihan pada ruas garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan ruas garis, lalu memeriksa hasilnya dengan panjang ruasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas dengan parameter sederhana</li>
    <li>Integran linear pada ruas</li>
    <li>Contoh f(x, y) = x y pada ruas (0, 0) ke (2, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruas garis, panjang turunannya konstan sehingga perhitungannya paling ringkas. Latihan ini menjadi pemanasan sebelum kurva melengkung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi ruasnya, lalu ubah integrannya, kemudian kalikan dengan panjang ruasnya, misalnya f = x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x y pada ruas (0, 0) ke (2, 1) bernilai ∫₀¹ 2t²√5 dt = 2√5/3 ≈ 1,49. Latihan: hitung integral x² + y pada ruas (0, 0) ke (1, 2). Kunci: r(t) = (t, 2t), ‖r′‖ = √5, sehingga ∫₀¹ (t² + 2t)√5 dt = 4√5/3 ≈ 2,981.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ruas dengan arah berlawanan; arah tidak memengaruhi integral skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 3 dan Subbab A Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan integrannya dengan panjang proyeksi pada sumbu x, sehingga nilainya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan lingkaran, lalu memakai identitas sudut ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi sudut pada lingkaran</li>
    <li>Integran kuadrat dan pangkat tiga</li>
    <li>Contoh f(x, y) = x² + y² pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lingkaran satuan, jumlah kuadrat koordinatnya selalu satu sehingga integrannya menyederhana. Integran pangkat tinggi memerlukan identitas sudut bertingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi lingkarannya, lalu sederhanakan integrannya, kemudian integralkan pada 0 sampai 2π, misalnya f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x² + y² pada lingkaran satuan bernilai 2π karena integrannya tetap 1. Latihan: hitung integral x³ pada lingkaran yang sama. Kunci: ∫₀²π cos³ t dt = 0 (fungsi ganjil terhadap x = −x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lingkaran yang berpusat di luar titik asal; bentuknya memakai parameterisasi bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 3 dan identitas sudut Buku 02 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap integral x³ pada lingkaran penuh bernilai bukan nol karena fungsinya ganjil.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada kurva parabola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan parabola, lalu memakai substitusi pada unsurnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi x = t dan y = t²</li>
    <li>Unsur akar dari turunan parameternya</li>
    <li>Contoh f(x, y) = y pada parabola 0 ≤ x ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada parabola, unsur akarnya memuat bentuk satu ditambah empat kuadrat parameter. Substitusi sering diperlukan untuk menyelesaikan integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi parabolanya, lalu susun unsurnya, kemudian integralkan dengan substitusi, misalnya f = y pada 0 ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f(x, y) = y pada parabola y = x² (0 ≤ x ≤ 1) bernilai ∫₀¹ x²√(1 + 4x²) dx = (9√5)/32 − ln(2 + √5)/64 ≈ 0,606. Latihan: susun dan hitung integral f = x pada parabola yang sama. Kunci: ∫₀¹ x√(1 + 4x²) dx = (5√5 − 1)/12 ≈ 0,848.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parabola yang tidak dapat ditulis sebagai fungsi x; bentuk itu memakai parameter lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 1 dan substitusi Buku 11 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap panjang parabola sama dengan panjang talibusurnya, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada kurva ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan kurva ruang tiga dimensi, lalu menyederhanakan unsur ds dari ketiga turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva ruang polinomial r(t) = (t, t², (2/3)t³)</li>
    <li>Penyederhanaan bentuk kuadrat sempurna pada akar ds</li>
    <li>Contoh f(x, y, z) = 6y pada kurva ruang kubik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva ruang berparameter r(t) = (x(t), y(t), z(t)) memiliki unsur panjang busur ds = √(x′(t)² + y′(t)² + z′(t)²) dt yang memuat ketiga komponennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r′(t), sederhanakan ‖r′(t)‖ menjadi bentuk tanpa akar bila kuadrat sempurna, lalu evaluasi ∫_a^b f(r(t)) ‖r′(t)‖ dt, misalnya pada kurva kubik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f(x, y, z) = 6y pada r(t) = (t, t², (2/3)t³) (0 ≤ t ≤ 1) memiliki ‖r′(t)‖ = 1 + 2t² sehingga nilainya ∫₀¹ 6t²(1 + 2t²) dt = 22/5 = 4,4. Latihan: hitung integral f(x, y, z) = x pada kurva yang sama. Kunci: ∫₀¹ t(1 + 2t²) dt = [t²/2 + t⁴/2]₀¹ = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva ruang yang memerlukan integrasi numerik; contoh dipilih agar akar ‖r′(t)‖ tersederhanakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 2 dan kurva ruang Buku 15 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung unsur ds dari dua komponen (x′ dan y′) saja tanpa memasukkan z′(t)², sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Latihan dengan pemotongan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pemotongan, lalu memeriksa jumlah panjang setiap ruasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan bersegmen dan bersudut</li>
    <li>Parameterisasi terpisah tiap ruas</li>
    <li>Contoh segitiga (0, 0), (3, 0), (0, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan bersudut dipotong di titik sudutnya lalu dijumlahkan. Pemeriksaan panjang totalnya memastikan tidak ada ruas yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong lintasannya, lalu parameterisasi tiap ruas, kemudian jumlahkan hasilnya, misalnya segitiga (0, 0), (3, 0), (0, 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f = 1 pada segitiga (0, 0), (3, 0), (0, 4) bernilai 3 + 4 + 5 = 12, sebesar kelilingnya. Latihan: hitung integral x pada segitiga yang sama. Kunci: alas 9/2 + sisi tegak 0 + sisi miring 5·(3/2) = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang berpotongan di tengah; bentuk itu dipecah pada titik potongnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 4 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang kedua ruas tanpa memeriksa ruas ketiga pada lintasan bersudut.</p>

  </details>

  <details>
  <summary><h3>F. Latihan dengan integran yang memerlukan identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan beridentitas, lalu memilih identitas yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas sudut ganda dan setengah sudut</li>
    <li>Integran hasil kali sinus dan kosinus</li>
    <li>Contoh f(x, y) = x² y² pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian integran pada lingkaran memerlukan identitas sudut untuk diselesaikan. Pemilihan identitas yang tepat memperpendek perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah integrannya ke bentuk sudut, lalu pilih identitasnya, kemudian integralkan, misalnya f = x² y² pada lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x² y² pada lingkaran satuan bernilai ∫₀²π cos² t sin² t dt = π/4. Latihan: hitung integral x⁴ pada lingkaran yang sama. Kunci: ∫₀²π cos⁴ t dt = 3π/4 ≈ 2,356.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas identitas sudut lipat tiga; bentuk itu jarang muncul pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan identitas sudut Buku 02 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan hasil kali sinus dan kosinus pada satu putaran sebagai nilai bukan nol.</p>

  </details>

  <details>
  <summary><h3>G. Latihan menemukan kesalahan pada penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan pada penyelesaian yang disediakan, lalu menuliskan perbaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian yang memuat satu kesalahan</li>
    <li>Penelusuran kesalahan sampai ke unsur ds</li>
    <li>Contoh kesalahan pada integral sepanjang lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian penyelesaian latihan memuat satu kesalahan tersembunyi pada parameterisasi atau unsurnya. Penelusuran dilakukan dari hasil akhir mundur ke langkah yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa hasil akhirnya, lalu telusuri unsurnya, kemudian perbaiki langkah yang keliru, misalnya kesalahan pada integral sepanjang lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyelesaian yang memakai ds = dθ pada lingkaran berjari-jari 2 terlalu kecil faktor duanya. Latihan: perbaiki penyelesaian ∫₀^π 2 dθ untuk keliling lingkaran berjari-jari 2. Kunci: batas harus 0 ≤ θ ≤ 2π sehingga hasilnya ∫₀²π 2 dθ = 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian dengan dua kesalahan sekaligus; setiap contoh memuat satu kesalahan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan kesalahan umum Bab 16. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai penyelesaian yang disediakan tanpa menelusuri unsurnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Terpadu Integral Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral medan vektor; seluruh latihan memakai integran skalar.</p>

<p><strong>Catatan:</strong> Bab ini melatih penilaian integral permukaan pada grafik, parametrik, dan permukaan implisit sederhana.</p>

  <details>
  <summary><h3>A. Latihan pada bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan bidang datar, lalu memakai faktor kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor kemiringan yang konstan</li>
    <li>Batas persegi pada proyeksi</li>
    <li>Contoh f(x, y, z) = x pada bidang z = 3x + 4y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang datar, faktor kemiringannya konstan sehingga dapat dikeluarkan. Latihan ini melatih pemakaian unsur luas sebelum masuk ke permukaan melengkung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung faktor kemiringannya, lalu keluarkan, kemudian integralkan pada proyeksinya, misalnya f = x pada bidang z = 3x + 4y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x pada bidang z = 3x + 4y di atas persegi satuan bernilai ∫₀¹∫₀¹ x√26 dx dy = √26/2 ≈ 2,55. Latihan: hitung integral y pada bidang yang sama. Kunci: ∫₀¹∫₀¹ y√26 dx dy = √26/2 ≈ 2,55.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang tegak; bentuk itu memakai proyeksi yang berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 10 dan Subbab B Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor kemiringan yang sebenarnya bergantung posisi pada permukaan melengkung.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pada silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan silinder, lalu memakai faktor jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi sudut dan tinggi</li>
    <li>Faktor a yang konstan</li>
    <li>Contoh f(x, y, z) = z pada silinder berjari-jari 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada silinder, unsurnya konstan sebesar a du dv sehingga perhitungannya ringkas. Integran yang memuat z bergantung pada tingginya saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi silindernya, lalu keluarkan faktor a, kemudian integralkan, misalnya f = z pada silinder berjari-jari 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral z pada silinder berjari-jari 3 dengan 0 ≤ z ≤ 2 bernilai 3·2π·2 = 12π. Latihan: hitung integral x² pada silinder yang sama. Kunci: ∫₀²∫₀²π 9 cos² θ · 3 dθ dz = 2·27π = 54π ≈ 169,65.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas silinder dengan sumbu lain; bentuk itu memakai parameterisasi bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 11 dan Subbab C Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan keliling tanpa jari-jari, sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pada bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan bola, lalu memakai parameterisasi sudut yang baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi dengan kolatitud</li>
    <li>Faktor ρ² sin φ</li>
    <li>Contoh f(x, y, z) = x² pada bola berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola, parameterisasi sudut memberi faktor ρ² sin φ dan integran berubah menjadi bentuk sudut. Simetri sering memperpendek perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi bolanya, lalu ubah integrannya, kemudian integralkan pada batas sudutnya, misalnya f = x² pada bola berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral x² pada bola berjari-jari 2 bernilai 64π/3. Latihan: hitung integral z² pada bola yang sama. Kunci: dengan simetri (1/3)∬(x² + y² + z²) dS = (1/3)·4·(16π) = 64π/3 ≈ 67,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bola yang hanya sebagian; bentuk itu memakai batas sudut terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 11 dan parameterisasi bola Buku 20 Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor ρ² sebagai pengganti ρ² sin φ, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pada permukaan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan permukaan implisit, lalu memilih cabang yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian satu peubah dari persamaan implisit</li>
    <li>Dua cabang dengan tanda berlawanan</li>
    <li>Contoh x − y² − z² = 0 (cabang tunggal) dan y² + z² = 4 (dua cabang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan implisit sederhana diselesaikan menjadi cabang eksplisit sebelum diintegralkan. Cabang yang dipakai ditentukan oleh batas soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan persamaannya, lalu pilih cabangnya, kemudian integralkan pada proyeksinya, misalnya x − y² − z² = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan implisit x − y² − z² = 0 diselesaikan menjadi cabang tunggal x = y² + z² (x ≤ 4) pada cakram y² + z² ≤ 4 dengan dS = √(1 + 4r²) dA. Latihan: selesaikan y² + z² = 4 untuk cabang atas y ≥ 0 (0 ≤ x ≤ 1) dan tuliskan unsur luasnya. Kunci: y = √(4 − z²) pada −2 ≤ z ≤ 2 memberi dS = (2/√(4 − z²)) dx dz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan implisit yang tidak dapat diselesaikan; bentuk itu memakai Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 13 dan Subbab A Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil satu cabang saja pada permukaan dua cabang, sehingga hasilnya setengah.</p>

  </details>

  <details>
  <summary><h3>E. Latihan dengan pemotongan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pemotongan, lalu memeriksa jumlah luas setiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang dipotong bidang datar</li>
    <li>Batas irisan pada proyeksi</li>
    <li>Contoh bola yang dipotong z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang dipotong bidang datar dihitung per bagian dengan batas irisan. Pemeriksaan luas totalnya memastikan bagian yang terpotong tidak terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari irisan pemotongnya, lalu tentukan batas tiap bagian, kemudian jumlahkan hasilnya, misalnya bola yang dipotong z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup bola berjari-jari 2 di atas z = 1 memiliki luas 4π. Latihan: hitung luas tutup bola berjari-jari 3 di atas z = 1. Kunci: cos φ₀ = 1/3 memberi L = 2π·9·(1 − 1/3) = 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potongan miring; bentuk itu memerlukan batas yang lebih rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 13 dan Subbab B Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas bola penuh untuk tutup yang terpotong, sehingga hasilnya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>F. Laporan hasil latihan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi, unsur, integrannya, batas, dan hasil</li>
    <li>Pemeriksaan dengan luas permukaan</li>
    <li>Contoh laporan pada silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan permukaan memuat parameterisasi, unsur luas, integrannya, batasnya, dan hasil akhirnya. Kelima bagian itu diperiksa satu per satu sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan parameterisasinya, lalu unsurnya, kemudian integrannya, lalu batasnya, dan terakhir hasilnya, misalnya laporan pada silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan pada silinder berjari-jari 2 dan tinggi 3 memuat parameterisasi (2 cos θ, 2 sin θ, z), unsur dS = 2 dθ dz, integran 1, batas θ ∈ [0, 2π] serta z ∈ [0, 3], dan hasil 12π. Latihan: susun laporan untuk latihan integral z² pada bola berjari-jari 2. Kunci: parameterisasi bola R = 2, dS = 4 sin φ dφ dθ, integran 4 cos² φ, batas φ ∈ [0, π], θ ∈ [0, 2π], hasil 64π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan permukaan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.6 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir tanpa menyertakan unsur luas yang dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Tinjauan Terpadu Garis dan Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa tambahan rumus baru; bab ini hanya menata ulang bahan Bab 1 sampai Bab 15.</p>

<p><strong>Catatan:</strong> Bab ini merangkum konsep, rumus, dan kondisi orientasi kedua jenis integral berdampingan.</p>

  <details>
  <summary><h3>A. Daftar rumus garis dan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar rumus, lalu mencocokkan setiap rumus dengan unsurnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus garis ∫f ds dan rumus permukaan ∬g dS</li>
    <li>Unsur ‖r′(t)‖ dt dan ‖r_u × r_v‖ du dv</li>
    <li>Contoh kurva dan permukaan sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar rumus memuat integral garis dan integral permukaan beserta unsurnya. Pencocokan unsur menjadi kunci agar rumus tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan rumus garisnya, lalu rumus permukaannya, kemudian cocokkan unsurnya, misalnya kurva dan permukaan sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral garis memakai ‖r′(t)‖ dt, sedangkan integral permukaan memakai ‖r_u × r_v‖ du dv. Latihan: cocokkan unsur untuk permukaan grafik z = f(x, y). Kunci: memakai dS = √(1 + f_x² + f_y²) dx dy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambahkan rumus medan vektor; rumus itu berada di Buku 24 sampai Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus Bab 2 dan rumus Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar unsur garis dan permukaan, sehingga hasilnya tidak sesuai dimensi wilayahnya.</p>

  </details>

  <details>
  <summary><h3>B. Peta orientasi kedua jenis integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pengaruh orientasi, lalu menyimpulkan perlakuan tiap jenis integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral skalar yang tidak bergantung orientasi</li>
    <li>Integral medan vektor yang bergantung orientasi</li>
    <li>Contoh ruas dan bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral skalar tidak berubah bila orientasinya dibalik, sedangkan integral medan vektor berubah tanda. Pemetaan itu mencegah kesalahan tanda pada bab berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis integralnya, lalu periksa ketergantungan orientasinya, kemudian simpulkan perlakuannya, misalnya ruas dan bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral f ds pada ruas tidak berubah tanda bila arahnya dibalik, sedangkan integral F · dr berubah. Latihan: bandingkan keduanya pada lingkaran penuh berlawanan vs searah jarum jam. Kunci: ∫_C f ds nilainya sama; ∫_C F · dr berlawanan tanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada permukaan tak terorientasi; bentuk itu ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 dan Bab 12 serta Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tanda negatif pada integral skalar karena arahnya dibalik.</p>

  </details>

  <details>
  <summary><h3>C. Kaitan massa kawat dan massa selimut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua besaran massa, lalu menjelaskan perbedaan unsur dan satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan linier pada kawat</li>
    <li>Kepadatan permukaan pada selimut</li>
    <li>Contoh kawat dan selimut berukuran sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa kawat dan massa selimut memakai pola yang sama, yaitu integral kepadatan terhadap unsurnya. Perbedaannya terletak pada jenis unsur dan satuan kepadatannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan objeknya, lalu pilih unsur dan satuan kepadatannya, kemudian hitung massanya, misalnya kawat dan selimut berukuran sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat panjang 2 dengan kepadatan 3 bermassa 6, sedangkan selimut luas 2 dengan kepadatan 3 juga bermassa 6. Latihan: bandingkan satuan kepadatan dan unsur kedua integral itu. Kunci: kawat memakai massa/panjang × ds; selimut memakai massa/luas × dS.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda pejal berkepadatan ruang; bentuk itu ada pada Buku 19 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai massa kawat pada Bab 6 serta massa selimut pada Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan massa kawat sebagai massa per luas, sehingga satuannya tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan yang paling sering muncul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kesalahan yang paling sering muncul, lalu menyebutkan cara menghindarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan unsur dan batas</li>
    <li>Kesalahan orientasi dan cabang</li>
    <li>Contoh tiga kesalahan utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan yang paling sering muncul adalah unsur yang tertukar, batas parameter yang salah, dan pemilihan cabang yang keliru. Ketiganya dapat dicegah dengan pemeriksaan dimensi dan satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa unsurnya, lalu periksa batasnya, kemudian periksa cabangnya, misalnya tiga kesalahan utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai du dv sebagai unsur permukaan membuat luasnya sama dengan luas parameternya. Latihan: sebutkan cara menghindari kesalahan orientasi pada permukaan tertutup. Kunci: pastikan semua normal bagian mengarah keluar (atau seluruhnya ke dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada medan vektor; daftarnya ada pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 16 dan Subbab A sampai C. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil akhir saja tanpa memeriksa unsur dan batas yang dipakai.</p>

  </details>

  <details>
  <summary><h3>E. Alur kerja lima langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai alur kerja lima langkah, lalu menerapkannya pada soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenali objek, pilih unsur, tentukan batas, hitung, periksa</li>
    <li>Pemeriksaan pada dua langkah terakhir</li>
    <li>Contoh soal gabungan sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja lima langkah dimulai dari mengenali objek dan berakhir dengan pemeriksaan hasil. Urutan itu mencegah pengerjaan yang melompat ke perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali objeknya, lalu pilih unsurnya, kemudian tentukan batasnya, hitung, dan periksa hasilnya, misalnya soal gabungan sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal massa selimut diselesaikan lewat lima langkah mulai dari objek permukaan sampai pemeriksaan taksiran. Latihan: terapkan alur itu pada soal panjang kawat r(t) = (3t, 4t), 0 ≤ t ≤ 1. Kunci: kurva, ds = 5 dt, integran 1, batas [0, 1], hasil 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alur kerja untuk soal medan vektor; alurnya sedikit berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D serta menutup peta keputusan sebelum latihan Bab 18–22. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perhitungan, sehingga unsur dan batasnya tidak pernah diperiksa.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal yang menuntut dua jenis integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal dua jenis integral, lalu memecahnya menjadi dua bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besaran pada kurva dan permukaan sekaligus</li>
    <li>Pemecahan menjadi dua perhitungan</li>
    <li>Contoh rangka kawat dengan selimut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal menuntut dua jenis integral karena besarannya tersebar pada kurva dan permukaan. Soal seperti itu dipecah menjadi dua perhitungan lalu hasilnya digabungkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan objeknya, lalu hitung tiap bagian, kemudian gabungkan hasilnya, misalnya rangka kawat dengan selimut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa rangka kawat berjumlah 3 dan selimut penutupnya berjumlah 5 memberi massa total 8. Latihan: hitung total bila selimutnya dua kali lebih rapat. Kunci: M_total = 3 + 2(5) = 13 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggabungan lebih dari dua bagian; bentuk itu dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup tinjauan terpadu. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil dari dua objek tanpa memeriksa satuannya, sehingga gabungannya tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Verifikasi Hasil: Uji Simetri dan Kasus Khusus</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal dan tanpa batas galat yang ketat; verifikasi memakai pemeriksaan kasus dan taksiran kasar.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil melalui simetri, kasus eksak sederhana, dan perkiraan kasar. Spesifikasi kasus: satu kawat dan satu selimut beserta massa atau luas hasil perhitungan yang diserahkan.</p>

  <details>
  <summary><h3>A. Uji simetri pada kawat dan selimut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji simetri, lalu menjelaskan hasil yang seharusnya nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran ganjil pada lintasan simetris</li>
    <li>Bagian yang saling menghapus</li>
    <li>Contoh integran x pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran ganjil pada lintasan atau permukaan simetris memberi hasil nol. Hasil bukan nol menandakan batas atau integran yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetrinya, lalu periksa kegenapan integrannya, kemudian simpulkan hasilnya, misalnya integran x pada lingkaran satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa kawat lingkaran satuan berkepadatan y bernilai nol karena bagian bawah menghapus bagian atas. Latihan: periksa massa kawat itu bila kepadatan |y|. Kunci: ∫₀²π |sin t| dt = 4 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap garis miring; pemeriksaan memakai sumbu koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai simetri Bab 6 dan Bab 14 serta simetri Buku 19 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil bukan nol pada integran ganjil karena perhitungannya panjang.</p>

  </details>

  <details>
  <summary><h3>B. Uji kasus eksak: lingkaran dan bola satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kasus eksak, lalu membandingkan hasil hitungnya dengan nilai baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keliling dan luas permukaan satuan</li>
    <li>Hasil baku sebagai pembanding</li>
    <li>Contoh massa selimut bola satuan berkepadatan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus lingkaran dan bola satuan memiliki nilai baku yang mudah diingat. Hasil hitung yang menyimpang dari nilai itu menunjukkan kesalahan pada unsur atau batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kasus eksaknya, lalu hitung dengan rumus yang dipakai, kemudian bandingkan hasilnya, misalnya massa selimut bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut bola satuan berkepadatan tetap 2 bermassa 8π, sesuai luas 4π dikali kepadatannya. Latihan: periksa massa selimut bola berjari-jari 2 berkepadatan tetap 1. Kunci: sama dengan luasnya yaitu 4π(2²) = 16π ≈ 50,27.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus khusus dengan jari-jari pecahan; kasus uji memakai jari-jari bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan luas permukaan Bab 9 serta massa Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan massa selimut dengan volume bola, sehingga pembandingnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Perkiraan kasar melalui taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai perkiraan kasar, lalu menolak hasil di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang nilai integrannya</li>
    <li>Perkalian dengan panjang atau luas</li>
    <li>Contoh kawat panjang 4 dan selimut luas 6π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral diapit oleh nilai integran terkecil dan terbesarnya dikali panjang atau luas objeknya. Hasil di luar selang itu pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selang integrannya, lalu hitung panjang atau luasnya, kemudian apit hasilnya, misalnya kawat panjang 4 dan selimut luas 6π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat panjang 4 berkepadatan 1 sampai 3 bermassa antara 4 dan 12. Latihan: apit massa selimut luas 6π berkepadatan 2 sampai 4. Kunci: 2·6π ≤ M ≤ 4·6π, sehingga 12π ≤ M ≤ 24π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; perkiraan bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Bab 10 dan Bab 14 serta Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan luas proyeksi, padahal pembandingnya luas permukaan sebenarnya.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan satuan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan hasil, lalu mencocokkannya dengan besarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan kepadatan linier dan permukaan</li>
    <li>Satuan hasil massa dan luas</li>
    <li>Contoh kg/m pada meter dan kg/m² pada meter persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil ditentukan oleh satuan integran dikali satuan unsur integralnya. Pencocokan satuan menangkap kesalahan pemakaian unsur dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan integrannya, lalu kalikan dengan satuan unsurnya, kemudian cocokkan besarannya, misalnya kg/m pada meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 4 kg/m pada kawat 3 m memberi 12 kg, sedangkan kepadatan 5 kg/m² pada selimut 2 m² memberi 10 kg. Latihan: tentukan satuan hasil untuk kepadatan ruang ρ (kg/m³) pada volume V (m³). Kunci: (kg/m³) × m³ = kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan satuan Bab 20. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sebagai satuan integrannya saja, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi pada kasus yang diserahkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kasus yang diserahkan, lalu menyusun laporan pemeriksaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kawat dan satu selimut</li>
    <li>Tiga pemeriksaan berurutan</li>
    <li>Contoh kawat heliks dan selimut bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus yang diserahkan berupa satu kawat dan satu selimut yang massanya telah dihitung. Verifikasinya memakai tiga pemeriksaan: simetri, kasus eksak, dan taksiran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetrinya, lalu bandingkan dengan kasus eksak, kemudian apit dengan taksiran, misalnya kawat heliks dan selimut bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat heliks berkepadatan 1 bermassa 2√2π ≈ 8,89 dan selimut bola satuan berkepadatan 1 bermassa 4π ≈ 12,57, keduanya lolos ketiga pemeriksaan. Latihan: verifikasi integral z pada selimut bola berjari-jari 2. Kunci: simetri belahan atas-bawah memberi 0 (di selang [−32π, 32π]).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyusunan baterai pemeriksaan yang lengkap; tiga pemeriksaan itu dianggap memadai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan kesalahan Bab 16. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasilnya benar hanya karena lolos satu pemeriksaan yang longgar.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: verifikasi yang menyesatkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali verifikasi yang menyesatkan, lalu memilih pemeriksaan tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang taksiran yang terlalu lebar</li>
    <li>Kasus eksak yang terlalu mirip soal</li>
    <li>Contoh selimut dengan kepadatan hampir tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pemeriksaan tidak menyaring kekeliruan karena selangnya terlalu lebar atau kasusnya terlalu mirip. Pada keadaan itu perlu pemeriksaan dengan parameterisasi kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kelebaran selangnya, lalu pilih pemeriksaan kedua, kemudian ulangi verifikasinya, misalnya selimut berkepadatan hampir tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang antara 0 dan 100π tidak menyaring kekeliruan pada selimut bola, sehingga perlu parameterisasi kedua. Latihan: tentukan pemeriksaan tambahan untuk kawat parabola y = x² (0 ≤ x ≤ 1). Kunci: bandingkan hasil terhadap panjang garis lurus √2 ≈ 1,414 sebagai batas bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian verifikasi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang hanya lolos pemeriksaan longgar tanpa memeriksa ulang unsurnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi Kasus: Menghitung Besaran pada Kurva dan Permukaan Campuran</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada rangka kawat berbentuk heliks dengan selimut silinder yang ditutup setengah bola, dengan acuan analitik berupa nilai baku kedua bangun itu.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu masalah yang menuntut integral garis dan permukaan dalam satu alur. Spesifikasi kasus: satu acuan analitik untuk verifikasi hasil integrasi kurva dan permukaan campuran.</p>

  <details>
  <summary><h3>A. Membaca kasus campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kasus campuran, lalu menyebutkan bagian kurva dan bagian permukaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangka kawat dan selimut penutup</li>
    <li>Besaran yang dicari pada tiap bagian</li>
    <li>Contoh heliks dengan selimut silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus campuran memuat bagian kurva dan bagian permukaan dengan besaran yang berbeda. Kedua bagian itu dibaca terpisah sebelum dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai bagian kurvanya, lalu bagian permukaannya, kemudian sebutkan besarannya, misalnya heliks dengan selimut silinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kasus memuat heliks satu putaran berjari-jari 1 dan selimut silinder berjari-jari 1 setinggi 2. Latihan: sebutkan besaran yang dicari pada masing-masing bagian. Kunci: massa kawat (∫_C ρ ds) pada heliks dan massa selimut (∬_S σ dS) pada silinder serta tutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus dengan tiga bagian; bentuk itu dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva ruang Bab 1 dan permukaan parametrik Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur besaran kurva dan permukaan dalam satu integral, sehingga unsurnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan pada bagian kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besaran pada bagian kurva, lalu memeriksanya dengan panjang heliksnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi heliks satu putaran</li>
    <li>Unsur ds = √2 dt</li>
    <li>Contoh massa kawat heliks berkepadatan z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian kurva dihitung dengan parameterisasi heliks dan unsur ds yang konstan. Pemeriksaannya memakai panjang heliks yang sudah diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi heliksnya, lalu susun unsurnya, kemudian integralkan kepadatannya, misalnya kepadatan z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kawat heliks berjari-jari 1 satu putaran dengan 0 ≤ z ≤ 2π berkepadatan z bermassa √2·2π² ≈ 27,9. Latihan: hitung massa kawat itu bila kepadatan 1. Kunci: ∫₀²π √2 dt = 2√2π ≈ 8,89 satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas heliks dengan jari-jari berubah; bentuknya memerlukan parameterisasi lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 18 dan massa kawat Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai unsur dt sebagai panjang busur, sehingga massanya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan pada bagian permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besaran pada bagian permukaan, lalu memeriksanya dengan luas bakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selimut silinder dengan faktor a</li>
    <li>Tutup setengah bola dengan faktor ρ² sin φ</li>
    <li>Contoh massa selimut berkepadatan tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian permukaan dihitung dengan parameterisasi masing-masing bagian. Setiap bagian memiliki faktor unsur sendiri sehingga hasilnya dijumlahkan setelah keduanya selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi tiap bagian, lalu hitung unsurnya, kemudian jumlahkan massanya, misalnya selimut dan tutup setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selimut silinder berjari-jari 1 setinggi 2 berkepadatan 1 bermassa 4π, dan tutup setengah bola berjari-jari 1 bermassa 2π. Latihan: hitung total massa kedua bagian itu bila kepadatan 2. Kunci: 2(4π + 2π) = 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sambungan antara selimut dan tutup; sambungan itu hanya berupa lingkaran tanpa luas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 11 dan Subbab A Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan luas proyeksi kedua bagian, sehingga lekuk permukaannya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Penggabungan hasil dan satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan hasil, lalu memastikan satuannya seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan besaran sejenis</li>
    <li>Pemeriksaan satuan tiap bagian</li>
    <li>Contoh massa total kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kedua bagian hanya dapat digabungkan bila besarannya sejenis. Satuan tiap bagian diperiksa lebih dahulu agar penjumlahannya bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kesamaan besarannya, lalu periksa satuannya, kemudian jumlahkan, misalnya massa total kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa kawat 27,9 satuan ditambah massa selimut 6π ≈ 18,85 memberi massa total ≈ 46,75 satuan. Latihan: hitung total massa bila kepadatan selimut menjadi 2. Kunci: 27,9 + 12π ≈ 27,9 + 37,70 = 65,60 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggabungan besaran berbeda jenis; bentuk itu hanya dilaporkan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta satuan Bab 20. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan massa dengan luas karena keduanya bilangan, sehingga hasilnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dengan acuan analitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil kasus, lalu memakai acuan analitik yang disediakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai baku panjang heliks dan luas bola</li>
    <li>Perbandingan hasil dengan acuan</li>
    <li>Contoh panjang heliks 2√2π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan analitik pada kasus ini adalah panjang heliks dan luas permukaan bola yang sudah diketahui. Hasil perhitungan dibandingkan dengan acuan itu sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung acuannya, lalu bandingkan hasilnya, kemudian tandai selisihnya, misalnya panjang heliks 2√2π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang heliks satu putaran berjari-jari 1 adalah 2√2π ≈ 8,89, sesuai hasil integral unsur ds-nya. Latihan: verifikasi luas tutup setengah bola berjari-jari 1. Kunci: separuh luas bola satuan 4π adalah 2π, sesuai ∫₀²π∫₀^{π/2} sin φ dφ dθ = 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas acuan untuk bentuk yang tidak baku; kasus memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta verifikasi Bab 21. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan acuan yang satuannya berbeda, sehingga selisihnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: bagian yang berimpit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bagian yang berimpit, lalu menghindari perhitungan ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selimut dan tutup yang bersambung pada lingkaran</li>
    <li>Luas sambungan yang nol</li>
    <li>Contoh sambungan pada z = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian yang bersambung pada sebuah lingkaran tidak menambah luas karena sambungannya hanya berupa kurva. Perhitungan ganda muncul bila bagian itu dihitung dua kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sambungannya, lalu pastikan tidak ada bagian yang dihitung dua kali, kemudian jumlahkan hasilnya, misalnya sambungan pada z = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sambungan selimut dan tutup pada z = 2 berupa lingkaran berjari-jari 1 sehingga luasnya nol. Latihan: periksa sambungan pada kasus tabung dengan dua tutup. Kunci: dua lingkaran berjari-jari 1 memiliki luas permukaan nol sehingga tidak memengaruhi total massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sambungan yang memiliki luas bukan nol; bentuk itu justru dihitung sebagai bagian tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup studi kasus. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e (2021), §16.2 dan §16.7; Pembanding: Strang & Herman, *Calculus Vol. 3*, OpenStax (2016), §6.2 dan §6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sambungan sebagai bagian berluas, sehingga hasilnya kelebihan.</p>

  </details>

</details>
