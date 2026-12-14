<h1>Medan Vektor: Definisi, Visualisasi, dan Operasi Dasar</h1>

<p><strong>Catatan:</strong> Batas: vektor dan medan vektor sebagai objek — definisi, visualisasi, dan operasi dasar; divergensi dan curl menjadi milik Buku 23, integral garis medan menjadi milik Buku 24, sedangkan teorema Green, Stokes, dan Gauss menjadi milik Buku 26 sampai Buku 28.</p>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Buku ini meletakkan bahasa vektor: komponen, panjang, vektor satuan, hasil kali titik dan hasil kali vektor, garis dan bidang berarah, lalu medan vektor sebagai pemetaan titik ke vektor. Setelah itu medan dibaca dan dioperasikan: jenis medan gaya, kecepatan, dan gradien, visualisasi panah serta garis alir, pembacaan dari persamaan dan gambar, aritmetika medan, keseragaman, notasi komponen, gradien sebagai medan, pola radial dan sirkular, penerapan fisika, kesalahan umum, latihan terpadu operasi vektor dan medan, tinjauan terpadu, jembatan ke Buku 23 sampai Buku 25, dan studi kasus penyusunan medan dari konteks fisika.</p>

<details>
<summary><h2>Bab 1: Vektor di Ruang: Komponen, Panjang, dan Vektor Satuan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa hasil kali titik dan hasil kali vektor; keduanya dibahas pada Bab 2 dan Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan pembacaan komponen, panjang vektor, dan vektor satuan sebagai bahasa dasar seluruh buku.</p>

  <details>
  <summary><h3>A. Menuliskan vektor dengan tiga komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan vektor dari satu titik ke titik lain, lalu membedakan vektor dengan titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen sebagai selisih koordinat</li>
    <li>Vektor posisi dari titik asal</li>
    <li>Contoh vektor dari (3, −1, 2) ke (5, 0, −4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor ditulis ⟨a, b, c⟩ dengan a, b, c berupa bilangan real, sedangkan titik ditulis (x, y, z). Vektor dari titik A ke titik B berkomponen B dikurangi A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kurangkan koordinat ujung dengan koordinat pangkal, lalu tuliskan dalam kurung siku, kemudian periksa tandanya satu per satu, misalnya vektor dari (3, −1, 2) ke (5, 0, −4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor dari (3, −1, 2) ke (5, 0, −4) adalah ⟨2, 1, −6⟩. Latihan: tuliskan vektor dari (0, 4, 1) ke (−2, 4, 7). Kunci: ⟨−2 − 0, 4 − 4, 7 − 1⟩ = ⟨−2, 0, 6⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai vektor berdimensi lebih dari tiga; ruang yang dipakai adalah bidang dan ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan koordinat ruang Buku 15 Bab 2 dan menjadi bahan Bab 2 serta Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan koordinat pangkal dengan ujung, sehingga seluruh tanda komponen terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Panjang vektor dan jarak dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang vektor, lalu memakainya untuk mengukur jarak dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar jumlah kuadrat komponen</li>
    <li>Jarak sebagai panjang selisih vektor</li>
    <li>Contoh ⟨2, 1, −6⟩ berpanjang √41</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang vektor ‖v‖ adalah akar dari jumlah kuadrat komponennya. Jarak dua titik sama dengan panjang vektor selisih keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kuadratkan setiap komponen, lalu jumlahkan, kemudian tarik akarnya, misalnya pada ⟨2, 1, −6⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ‖⟨2, 1, −6⟩‖ = √(4 + 1 + 36) = √41 ≈ 6,40. Latihan: hitung jarak (1, 2, 2) ke (4, 6, 2). Kunci: ‖⟨4 − 1, 6 − 2, 2 − 2⟩‖ = ‖⟨3, 4, 0⟩‖ = √(9 + 16 + 0) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ruang berdimensi n; panjang hanya dihitung untuk vektor dua dan tiga komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai rumus jarak Buku 15 Bab 2 dan komponen Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen tanpa menguadratkannya, sehingga panjangnya bisa lebih kecil dari komponen terbesar.</p>

  </details>

  <details>
  <summary><h3>C. Vektor satuan dan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk vektor satuan, lalu menafsirkan arah yang diwakilinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian vektor dengan panjangnya</li>
    <li>Vektor satuan baku i, j, k</li>
    <li>Contoh arah ⟨3, 0, 4⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor satuan memiliki panjang satu dan ditulis v/‖v‖ untuk v bukan vektor nol. Vektor satuan mewakili arah tanpa membawa besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjangnya, lalu bagi setiap komponennya, kemudian periksa panjang hasilnya sama dengan satu, misalnya ⟨3, 0, 4⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor satuan searah ⟨3, 0, 4⟩ adalah ⟨0,6; 0; 0,8⟩ karena panjangnya 5. Latihan: bentuk vektor satuan dari ⟨1, −2, 2⟩. Kunci: panjang = √(1 + 4 + 4) = 3, sehingga vektor satuannya ⟨1/3, −2/3, 2/3⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normalisasi vektor nol; vektor nol tidak memiliki arah sehingga tidak dapat dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan vektor basis Buku 15 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya sebagian komponen, sehingga panjang vektor hasilnya tidak sama dengan satu.</p>

  </details>

  <details>
  <summary><h3>D. Penjumlahan dan kelipatan skalar secara komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan vektor dan mengalikannya dengan skalar, lalu menafsirkan hasilnya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan komponen sejajar</li>
    <li>Kelipatan skalar dan pembalikan arah</li>
    <li>Contoh 2u − 3v</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan vektor dijalankan komponen demi komponen, begitu pula kelipatan skalar. Kelipatan negatif membalik arah vektornya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan tiap vektor dengan skalarnya, lalu jumlahkan komponen yang sejenis, kemudian periksa arah hasilnya, misalnya 2u − 3v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk u = ⟨1, 2, 0⟩ dan v = ⟨0, 1, −1⟩ diperoleh 2u − 3v = ⟨2, 1, 3⟩. Latihan: hitung 3u + v untuk vektor yang sama. Kunci: 3⟨1, 2, 0⟩ + ⟨0, 1, −1⟩ = ⟨3, 7, −1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ruang vektor abstrak; operasi dibatasi pada vektor berkomponen real di bidang dan ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan operasi aljabar Buku 01 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen silang, misalnya komponen x vektor pertama dengan komponen y vektor kedua.</p>

  </details>

  <details>
  <summary><h3>E. Penulisan dengan vektor basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah antara kurung siku dan penulisan i, j, k, lalu memilih bentuk yang lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan ⟨a, b, c⟩ dengan a i + b j + c k</li>
    <li>Keuntungan tiap bentuk penulisan</li>
    <li>Contoh konversi dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor basis i, j, k berturut-turut menunjuk arah sumbu x, y, dan z. Penulisan a i + b j + c k setara dengan ⟨a, b, c⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca koefisien setiap basis, lalu susun dalam kurung siku, kemudian periksa urutan komponennya, misalnya konversi dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2i − j + 5k setara dengan ⟨2, −1, 5⟩. Latihan: tuliskan ⟨0, 7, −2⟩ dalam bentuk basis. Kunci: 7j − 2k (komponen i bernilai 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai basis miring; basis yang dipakai selalu ortonormal baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan vektor basis Buku 15 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan j dan k, sehingga komponen y dan z bertukar tempat.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: vektor nol dan ketiadaan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani vektor nol, lalu menjelaskan mengapa arahnya tidak terdefinisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen nol seluruhnya</li>
    <li>Panjang nol dan vektor satuan yang gagal</li>
    <li>Contoh selisih titik yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor nol berkomponen ⟨0, 0, 0⟩ dan berpanjang nol. Karena panjangnya nol, vektor ini tidak memiliki vektor satuan maupun arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah semua komponennya nol, lalu hentikan penormalan, kemudian tafsirkan hasilnya sebagai tiadanya perpindahan, misalnya selisih titik yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih (2, 3, 4) dengan dirinya sendiri adalah vektor nol sehingga tidak dapat dinormalkan. Latihan: periksa apakah ⟨0, 0, 0⟩ sejajar dengan ⟨1, 0, 0⟩. Kunci: tidak punya arah tunggal; secara aljabar ⟨0, 0, 0⟩ = 0·⟨1, 0, 0⟩ sering disebut kelipatan nol, tetapi vektor nol tidak dapat mendefinisikan arah sejajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian dengan nol sebagai limit; kasus itu hanya dinyatakan tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta menutup rangkaian dasar vektor. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2 (*Vectors*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 (*Vectors in Three Dimensions*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan vektor satuan vektor nol sebagai ⟨0, 0, 0⟩, padahal hasil itu tidak sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hasil Kali Titik dan Sudut Antar Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa hasil kali vektor; luas dan arah tegak lurus dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menghitung hasil kali titik beserta makna proyeksi dan sudut yang menyertainya.</p>

  <details>
  <summary><h3>A. Definisi hasil kali titik melalui komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali titik, lalu menunjukkan bahwa hasilnya berupa skalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah hasil kali komponen sejenis</li>
    <li>Hasil berupa bilangan, bukan vektor</li>
    <li>Contoh ⟨1, 2, 3⟩·⟨4, −1, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali titik u·v adalah jumlah hasil kali komponen sejenisnya. Hasilnya skalar sehingga tidak memiliki arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan komponen yang sejenis, lalu jumlahkan ketiga hasilnya, kemudian periksa tandanya, misalnya ⟨1, 2, 3⟩·⟨4, −1, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨1, 2, 3⟩·⟨4, −1, 0⟩ = 4 − 2 + 0 = 2. Latihan: hitung ⟨2, 0, −1⟩·⟨−3, 5, 4⟩. Kunci: 2(−3) + 0(5) + (−1)(4) = −6 + 0 − 4 = −10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali titik pada ruang berdimensi n; contoh dibatasi tiga komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen Bab 1 dan menjadi bahan Subbab B serta Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 (*The Dot Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 (*The Dot Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasilnya sebagai vektor, padahal hasil kali titik selalu berupa bilangan.</p>

  </details>

  <details>
  <summary><h3>B. Sudut antara dua vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut dua vektor, lalu menafsirkan hasil lancip atau tumpulnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kosinus sudut</li>
    <li>Selang sudut 0 sampai π</li>
    <li>Contoh sudut ⟨1, 0, 0⟩ dan ⟨0, 1, 1⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kosinus sudut antara dua vektor sama dengan hasil kali titiknya dibagi hasil kali panjangnya. Sudut yang diperoleh selalu berada pada selang 0 sampai π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titiknya, lalu hitung kedua panjangnya, kemudian bagi dan ambil arkkosinusnya, misalnya ⟨1, 0, 0⟩ dan ⟨0, 1, 1⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut ⟨1, 0, 0⟩ dengan ⟨0, 1, 1⟩ adalah 90° karena hasil kali titiknya nol. Latihan: hitung sudut ⟨1, 1, 0⟩ dengan ⟨1, 0, 0⟩. Kunci: cos θ = 1/(√2 · 1) = √2/2, sehingga θ = 45° (π/4 rad).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut berorientasi; sudut yang dipakai selalu sudut terkecil antara dua vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 (*The Dot Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 (*The Dot Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan hasil kali panjang, sehingga kosinusnya lebih besar dari satu.</p>

  </details>

  <details>
  <summary><h3>C. Proyeksi skalar dan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proyeksi, lalu membedakan proyeksi skalar dengan vektor proyeksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi skalar u pada v</li>
    <li>Vektor proyeksi sebagai kelipatan vektor satuan</li>
    <li>Contoh proyeksi ⟨3, 4⟩ pada ⟨1, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi skalar adalah panjang bayangan u pada arah v, sedangkan vektor proyeksinya berarah sama dengan v. Keduanya berbeda karena satu berupa bilangan dan satu berupa vektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titiknya, lalu bagi dengan panjang v, kemudian kalikan dengan vektor satuan v untuk bentuk vektornya, misalnya ⟨3, 4⟩ pada ⟨1, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi ⟨3, 4⟩ pada ⟨1, 0⟩ bervektor ⟨3, 0⟩ dan proyeksi skalarnya 3. Latihan: hitung proyeksi ⟨2, 5⟩ pada ⟨0, 1⟩. Kunci: proyeksi skalar = (⟨2, 5⟩·⟨0, 1⟩)/1 = 5; proyeksi vektor = ⟨0, 5⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas proyeksi ortogonal pada bidang lengkung; proyeksi di sini selalu pada garis lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta vektor satuan Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 (*The Dot Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 (*The Dot Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran vektor yang diproyeksikan, sehingga hasilnya bersandar pada arah yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Uji tegak lurus dan kerja gaya tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hasil kali titik sebagai uji tegak lurus, lalu menghitung kerja gaya tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat tegak lurus u·v = 0</li>
    <li>Kerja sebagai hasil kali titik gaya dan perpindahan</li>
    <li>Contoh kerja 8 joule</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua vektor tegak lurus tepat ketika hasil kali titiknya nol. Kerja gaya tetap sepanjang perpindahan lurus dihitung sebagai hasil kali titik keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titiknya, lalu tafsirkan nol sebagai tegak lurus, kemudian hitung kerja bila gayanya tetap, misalnya gaya ⟨2, 3, 0⟩ pada perpindahan ⟨4, 0, 1⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya ⟨2, 3, 0⟩ newton pada perpindahan ⟨4, 0, 1⟩ meter menghasilkan kerja 8 joule. Latihan: hitung kerja gaya ⟨1, −1, 2⟩ pada perpindahan ⟨3, 1, 0⟩. Kunci: W = ⟨1, −1, 2⟩·⟨3, 1, 0⟩ = 3 − 1 + 0 = 2 joule.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja gaya berubah; gaya berubah memerlukan integral garis pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir kerja Buku 14 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 (*The Dot Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 (*The Dot Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kerja selalu hasil kali panjang gaya dengan panjang perpindahan, sehingga sudutnya terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: hasil kali titik negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil kali titik negatif, lalu menjelaskan sudut tumpul yang menyertainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda hasil kali titik dan jenis sudut</li>
    <li>Hubungan dengan proyeksi berlawanan arah</li>
    <li>Contoh sudut 120°</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali titik negatif menandakan sudut tumpul, sedangkan hasil kali titik positif menandakan sudut lancip. Pada sudut 90° hasilnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titiknya, lalu bandingkan tandanya dengan nol, kemudian simpulkan jenis sudutnya, misalnya sudut 120°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vektor ⟨1, 0⟩ dengan ⟨−1, √3⟩ membentuk sudut 120° sehingga hasil kali titiknya negatif, yaitu −1. Latihan: tentukan jenis sudut ⟨2, 0⟩ dengan ⟨−1, 1⟩. Kunci: ⟨2, 0⟩·⟨−1, 1⟩ = −2 < 0, sehingga sudutnya tumpul (135°).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut lancip dan tumpul pada ruang berdimensi lebih dari tiga; contoh dibatasi bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan D serta menutup rangkaian hasil kali titik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.3 (*The Dot Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 (*The Dot Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif karena menganggap hasil kali titik selalu menyatakan panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hasil Kali Vektor dan Luas Paralelogram</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penerapan pada momen gaya dan torsi; penerapannya diserahkan ke cabang Fisika.</p>

<p><strong>Catatan:</strong> Bab ini menghitung hasil kali vektor dan menafsirkannya sebagai luas dan arah tegak lurus dua vektor.</p>

  <details>
  <summary><h3>A. Definisi hasil kali vektor melalui determinan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali vektor, lalu memeriksa arahnya dengan aturan tangan kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Determinan tiga baris</li>
    <li>Urutan i, j, k yang tetap</li>
    <li>Contoh ⟨1, 2, 3⟩ × ⟨0, 1, 4⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali vektor u × v adalah vektor yang komponennya berasal dari determinan tiga kali tiga. Urutan komponen i, j, k tidak boleh bertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun determinan dengan baris i, j, k, lalu baris komponen u, kemudian baris komponen v, misalnya ⟨1, 2, 3⟩ × ⟨0, 1, 4⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨1, 2, 3⟩ × ⟨0, 1, 4⟩ = ⟨8 − 3, 0 − 4, 1 − 0⟩ = ⟨5, −4, 1⟩. Latihan: hitung ⟨2, 0, 1⟩ × ⟨1, 1, 0⟩. Kunci: ⟨0·0 − 1·1, 1·1 − 2·0, 2·1 − 0·1⟩ = ⟨−1, 1, 2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali vektor pada ruang berdimensi lebih dari tiga; hasilnya hanya terdefinisi di ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai determinan Buku 15 Bab 4 dan hasil kali titik Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 (*The Cross Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 (*The Cross Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan komponen sejenis seperti hasil kali titik, sehingga hasilnya berupa vektor yang salah.</p>

  </details>

  <details>
  <summary><h3>B. Sifat antisimetri dan hasil kali dengan diri sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat antisimetri, lalu menjelaskan akibatnya pada urutan operan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran operan membalik tanda</li>
    <li>Hasil kali vektor dengan dirinya nol</li>
    <li>Contoh v × u</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali vektor bersifat antisimetri sehingga v × u = −(u × v). Vektor yang dikalikan dengan dirinya sendiri memberi vektor nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung u × v, lalu tukar urutannya, kemudian periksa tandanya, misalnya v × u untuk pasangan pada Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨0, 1, 4⟩ × ⟨1, 2, 3⟩ = ⟨−5, 4, −1⟩, yaitu negatif hasil Subbab A. Latihan: hitung ⟨1, 1, 0⟩ × ⟨2, 0, 1⟩ dan bandingkan dengan Subbab A. Kunci: ⟨1, 1, 0⟩ × ⟨2, 0, 1⟩ = ⟨1, −1, −2⟩, tepat negatif dari ⟨−1, 1, 2⟩ pada Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas geometri aljabar luar secara umum; sifat yang dipakai hanya pada ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sifat komutatif yang tidak berlaku di sini. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 (*The Cross Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 (*The Cross Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasilnya sama saat urutan operan ditukar, sehingga arah normalnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Luas paralelogram dan segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas dari panjang hasil kali vektor, lalu memakainya untuk luas segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang hasil kali vektor sebagai luas</li>
    <li>Luas segitiga setengah luas paralelogram</li>
    <li>Contoh luas ⟨1, 2, 0⟩ dan ⟨0, 1, 2⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang hasil kali vektor dua vektor sama dengan luas paralelogram yang dibentuknya. Luas segitiga dengan dua sisi vektor itu setengah dari luas paralelogram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali vektornya, lalu hitung panjangnya, kemudian bagi dua bila yang dicari segitiga, misalnya ⟨1, 2, 0⟩ dan ⟨0, 1, 2⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨1, 2, 0⟩ × ⟨0, 1, 2⟩ = ⟨4, −2, 1⟩ berpanjang 4,58 sehingga luas segitiganya 2,29. Latihan: hitung luas paralelogram ⟨2, 1, 0⟩ dan ⟨0, 1, 3⟩. Kunci: ⟨2, 1, 0⟩ × ⟨0, 1, 3⟩ = ⟨3, −6, 2⟩; luasnya ‖⟨3, −6, 2⟩‖ = √(9 + 36 + 4) = √49 = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas bidang lengkung; luas di sini hanya untuk bangun datar bersisi lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 (*The Cross Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 (*The Cross Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil kali titik sebagai pengganti panjang hasil kali vektor, sehingga luasnya salah satuan.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan tegak lurus dengan kedua vektor asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketegaklurusan hasil, lalu menjelaskan mengapa hasilnya tegak lurus kedua operan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik dengan operan bernilai nol</li>
    <li>Arah normal bidang</li>
    <li>Contoh pemeriksaan ⟨5, −4, 1⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali vektor selalu tegak lurus terhadap kedua vektor asalnya. Pemeriksaannya dilakukan dengan hasil kali titik yang harus bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali vektornya, lalu hitung hasil kali titiknya dengan masing-masing operan, kemudian periksa nilainya nol, misalnya ⟨5, −4, 1⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨5, −4, 1⟩·⟨1, 2, 3⟩ = 5 − 8 + 3 = 0 dan ⟨5, −4, 1⟩·⟨0, 1, 4⟩ = 0 − 4 + 4 = 0. Latihan: periksa hasil Subbab A untuk pasangan kedua. Kunci: ⟨−1, 1, 2⟩·⟨2, 0, 1⟩ = −2 + 0 + 2 = 0 dan ⟨−1, 1, 2⟩·⟨1, 1, 0⟩ = −1 + 1 + 0 = 0 (keduanya tegak lurus).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan arah normal luar dan dalam; arah itu dipilih pada bab permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan uji tegak lurus Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 (*The Cross Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 (*The Cross Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang tidak tegak lurus karena tidak memeriksa hasil kali titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: vektor sejajar dan hasil nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali vektor sejajar, lalu menjelaskan hasil kali vektor yang lenyap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor sejajar memberi hasil nol</li>
    <li>Kelipatan skalar sebagai penanda kesejajaran</li>
    <li>Contoh ⟨2, 4, 6⟩ dan ⟨1, 2, 3⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua vektor sejajar bila salah satunya kelipatan skalar yang lain, dan hasil kali vektornya adalah vektor nol. Keadaan itu menandakan luas paralelogramnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah komponennya berkelipatan sama, lalu hitung hasil kali vektornya, kemudian tafsirkan hasil nol sebagai kesejajaran, misalnya ⟨2, 4, 6⟩ dan ⟨1, 2, 3⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨2, 4, 6⟩ × ⟨1, 2, 3⟩ = ⟨0, 0, 0⟩ sehingga keduanya sejajar dan luas paralelogramnya nol. Latihan: periksa kesejajaran ⟨1, 0, 2⟩ dengan ⟨3, 0, 6⟩. Kunci: ⟨1, 0, 2⟩ × ⟨3, 0, 6⟩ = ⟨0, 0, 0⟩, sehingga kedua vektor sejajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hampir sejajar dan galat pembulatan; contoh memakai bilangan bulat yang tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian hasil kali vektor. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 (*The Cross Product*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.4 (*The Cross Product*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil nol sebagai kesalahan hitung, padahal operannya memang sejajar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Garis dan Bidang Melalui Vektor Arah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa jarak titik ke bidang yang memerlukan optimasi; bentuk itu dipakai hanya sebagai pemeriksaan.</p>

<p><strong>Catatan:</strong> Bab ini menulis persamaan garis dan bidang dengan bahasa vektor sebagai kelanjutan Buku 15.</p>

  <details>
  <summary><h3>A. Persamaan parametrik garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan garis, lalu menentukan vektor arahnya dari dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r = r₀ + t v</li>
    <li>Vektor arah dari selisih dua titik</li>
    <li>Contoh garis melalui (1, 2, 3) arah ⟨2, −1, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis ditulis r(t) = r₀ + t v dengan r₀ titik pada garis dan v vektor arah bukan nol. Setiap nilai t memberi satu titik pada garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik pangkalnya, lalu tentukan vektor arahnya, kemudian susun persamaan komponennya, misalnya garis melalui (1, 2, 3) dengan arah ⟨2, −1, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis melalui (1, 2, 3) berarah ⟨2, −1, 0⟩ adalah (1 + 2t, 2 − t, 3). Latihan: tuliskan garis melalui (0, 1, 4) berarah ⟨1, 1, −2⟩. Kunci: (t, 1 + t, 4 − 2t) untuk t bilangan real.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas garis di ruang berdimensi lebih dari tiga; contoh dibatasi ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai vektor posisi Bab 1 dan garis lurus Buku 01 Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 (*Equations of Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 (*Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik sebagai vektor arah, sehingga parameternya tidak bergerak sepanjang garis.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan simetris dan pemilihan parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan parametrik menjadi bentuk simetris, lalu memilih parameter yang lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian t pada setiap komponen</li>
    <li>Penanganan komponen arah yang nol</li>
    <li>Contoh bentuk simetris garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk simetris diperoleh dengan menyelesaikan t pada setiap komponen lalu menyamakan hasilnya. Komponen arah yang nol ditulis sebagai persamaan tetap, bukan sebagai pembagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan t pada tiap komponen, lalu samakan, kemudian tuliskan komponen nol sebagai persamaan tetap, misalnya garis pada Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis (1 + 2t, 2 − t, 3) bersimetris (x − 1)/2 = (y − 2)/(−1) dengan z = 3. Latihan: tuliskan bentuk simetris garis (0, 1 + t, 4 − 2t). Kunci: x = 0 dengan y − 1 = (z − 4)/(−2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk simetris untuk garis yang arahnya nol pada dua komponen; bentuk itu ditulis sebagai titik tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembagian dengan nol Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 (*Equations of Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 (*Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan komponen arah nol, sehingga muncul bentuk tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan bidang melalui titik dan normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan bidang, lalu memeriksa normalnya tegak lurus vektor arah bidangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk n · (r − r₀) = 0</li>
    <li>Normal dari hasil kali vektor dua arah</li>
    <li>Contoh bidang melalui (1, 1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang ditentukan oleh satu titik dan satu vektor normal. Persamaannya n · (r − r₀) = 0 dengan n normal bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan normalnya, lalu susun persamaan titik normalnya, kemudian sederhanakan menjadi ax + by + cz = d, misalnya bidang melalui (1, 1, 1) dengan normal ⟨2, 3, 1⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang melalui (1, 1, 1) bernormal ⟨2, 3, 1⟩ adalah 2x + 3y + z = 6. Latihan: susun bidang melalui (0, 2, 1) bernormal ⟨1, −1, 4⟩. Kunci: 1(x − 0) − 1(y − 2) + 4(z − 1) = 0, yaitu x − y + 4z = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang di ruang berdimensi lebih dari tiga; normal selalu berkomponen tiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan hasil kali vektor Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 (*Equations of Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 (*Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai vektor arah garis sebagai normal bidang, sehingga bidangnya tidak tegak lurus garis itu.</p>

  </details>

  <details>
  <summary><h3>D. Bidang melalui tiga titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang melalui tiga titik, lalu memastikan ketiganya tidak segaris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua vektor arah dari tiga titik</li>
    <li>Normal dari hasil kali vektor</li>
    <li>Contoh bidang melalui (0, 0, 0), (1, 0, 1), (0, 1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang melalui tiga titik disusun dari dua vektor arah yang diambil antar titik. Normalnya adalah hasil kali vektor kedua arah itu, sehingga ketiga titik harus tidak segaris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bentuk dua vektor arahnya, lalu hitung hasil kali vektornya, kemudian susun persamaan bidangnya, misalnya tiga titik pada contoh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0, 0), (1, 0, 1), (0, 1, 2) memberi normal ⟨−1, −2, 1⟩ dan bidang x + 2y − z = 0. Latihan: susun bidang melalui (1, 0, 0), (0, 1, 0), (0, 0, 1). Kunci: vektor sisi ⟨−1, 1, 0⟩ dan ⟨−1, 0, 1⟩ memberi normal ⟨1, 1, 1⟩ sehingga bidangnya x + y + z = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga titik yang hampir segaris dan galat pembulatan; contoh memakai bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab C Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 (*Equations of Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 (*Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik sebagai arah, sehingga normalnya menjadi nol dan bidangnya tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan garis dan bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi garis terhadap bidang, lalu menghitung titik tembusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis sejajar, terletak, atau menembus</li>
    <li>Pemeriksaan melalui hasil kali titik normal dan arah</li>
    <li>Contoh garis menembus bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis sejajar bidang bila arah garis tegak lurus normalnya. Garis menembus bidang bila hasil kali titik arah dan normal tidak nol, dan titik tembusnya dicari dengan substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titik arah garis dengan normal bidang, lalu tentukan posisinya, kemudian substitusikan parameternya untuk titik tembus, misalnya garis pada Subbab A terhadap bidang Subbab C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis (1 + 2t, 2 − t, 3) menembus bidang 2x + 3y + z = 6 pada t = −5 sehingga titiknya (−9, 7, 3). Latihan: tentukan titik tembus garis (t, t, t) pada bidang x + y + z = 3. Kunci: 3t = 3 memberi t = 1, sehingga titik tembusnya (1, 1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut antara garis dan bidang secara rinci; sudutnya dihitung lewat sinus di latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta menutup rangkaian garis dan bidang. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.5 (*Equations of Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.5 (*Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil kali titik nol selalu berarti garis terletak pada bidang, padahal dapat pula sejajar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengantar Medan Vektor: Definisi dan Tafsir Laju</h2></summary>

<p><strong>Batas bab:</strong> Tanpa divergensi dan curl; kedua operator itu dibahas pada Buku 23.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan medan vektor sebagai pemetaan titik ke vektor beserta tafsir laju atau kekuatannya.</p>

  <details>
  <summary><h3>A. Medan vektor sebagai pemetaan titik ke vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan medan vektor, lalu menyebutkan daerah asal dan daerah hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>F(x, y) = P i + Q j</li>
    <li>Daerah asal berupa himpunan titik</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan vektor pada bidang adalah fungsi yang memasangkan setiap titik (x, y) dengan vektor F(x, y). Pada ruang, medan serupa memasangkan setiap titik dengan vektor tiga komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan banyaknya komponen medan, lalu tuliskan fungsi setiap komponennya, kemudian tentukan daerah asalnya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F(x, y) = ⟨−y, x⟩ memasangkan titik (1, 0) dengan vektor ⟨0, 1⟩. Latihan: tentukan F(0, 2) untuk medan yang sama. Kunci: F(0, 2) = ⟨−2, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan pada lipatan lengkung; daerah asal selalu himpunan bagian bidang atau ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai fungsi dua peubah Buku 15 Bab 1 dan vektor Bab 1 buku ini. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran titik dan vektor, sehingga medan dibaca sebagai satu vektor tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan komponen medan dan tabel nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen medan, lalu menyusun tabel nilai untuk beberapa titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua atau tiga fungsi komponen</li>
    <li>Tabel nilai medan pada kisi titik</li>
    <li>Contoh F = ⟨x + y, x − y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen medan adalah fungsi skalar tersendiri. Tabel nilai pada kisi titik membantu membaca pola medan sebelum digambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih beberapa titik pada kisi, lalu hitung kedua komponennya, kemudian susun tabelnya, misalnya F = ⟨x + y, x − y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x + y, x − y⟩ pada titik (1, 0) memberi ⟨1, 1⟩ dan pada (0, 1) memberi ⟨1, −1⟩. Latihan: lengkapi tabel pada titik (−1, 0) dan (0, −1). Kunci: F(−1, 0) = ⟨−1, −1⟩ dan F(0, −1) = ⟨−1, 1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen yang tidak kontinu; komponen selalu dianggap kontinu pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi linear Buku 01 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya satu komponen lalu menganggap komponen lainnya nol.</p>

  </details>

  <details>
  <summary><h3>C. Tafsir laju dan kekuatan medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan besar medan, lalu menghubungkannya dengan laju aliran pada titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besar vektor sebagai kekuatan</li>
    <li>Arah vektor sebagai arah aliran</li>
    <li>Contoh medan kecepatan air</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan kecepatan, besar vektor menyatakan laju aliran dan arahnya menyatakan arah gerak. Pada medan gaya, besar vektor menyatakan kekuatan gaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung besar vektornya, lalu tentukan arahnya, kemudian tafsirkan besaran fisisnya, misalnya medan kecepatan air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F = ⟨2x, 0⟩ pada titik (1, 3) menyatakan laju 2 satuan ke arah sumbu x. Latihan: tafsirkan F = ⟨0, −4⟩ pada titik (2, 2). Kunci: laju tetap sebesar 4 satuan mengarah ke sumbu y negatif pada titik (2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas satuan fisis secara rinci; satuan mengikuti soal yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan besar medan sebagai besar perpindahan, padahal satuannya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Gradien sebagai contoh medan vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk medan gradien, lalu menjelaskan arah kenaikan terbesarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gradien dari fungsi skalar</li>
    <li>Arah kenaikan terbesar</li>
    <li>Contoh f = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi skalar menghasilkan medan vektor yang menunjuk arah kenaikan terbesar fungsi itu. Medan gradien menjadi contoh medan yang seluruhnya berasal dari satu fungsi skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsialnya, lalu susun vektornya, kemudian tafsirkan arahnya, misalnya f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² + y² memiliki medan gradien ⟨2x, 2y⟩ yang menjauhi titik asal. Latihan: bentuk medan gradien f = x y. Kunci: ∇f(x, y) = ⟨y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hubungan gradien dengan medan konservatif secara rinci; hubungan itu ada pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 17 Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda gradien sehingga arahnya menunjuk penurunan, bukan kenaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang bergantung satu peubah saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani medan satu peubah, lalu menjelaskan pola yang tetap pada arah tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang hanya bergantung x</li>
    <li>Pola berulang pada arah y</li>
    <li>Contoh F = ⟨0, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan hanya bergantung pada satu peubah sehingga polanya berulang pada arah peubah lain. Keadaan itu dikenali dari komponen yang tidak memuat peubah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah pada tiap komponennya, lalu tentukan arah pola berulangnya, kemudian gambar potongannya, misalnya F = ⟨0, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨0, x⟩ berulang pada arah y karena komponennya hanya memuat x. Latihan: periksa pola berulang F = ⟨0, y²⟩. Kunci: nilai dan panjang ⟨0, y²⟩ tetap di sepanjang setiap garis mendatar y = c (bergantung hanya pada y, tidak bergantung x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan periode spasial; pola berulang di sini hanya akibat ketiadaan satu peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta menutup pengantar medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan yang hanya bergantung x selalu seragam, padahal arahnya dapat berubah terhadap x.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Jenis Medan: Kekuatan, Kecepatan, dan Gradien</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan kerja dan fluks; kedua besaran itu dibahas pada Buku 24 dan Buku 27.</p>

<p><strong>Catatan:</strong> Bab ini membedakan medan gaya, medan kecepatan, dan medan gradien lewat contoh masing-masing.</p>

  <details>
  <summary><h3>A. Medan gaya dan tafsir kekuatannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan gaya, lalu menjelaskan arti arah dan besarnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya sebagai vektor berarah</li>
    <li>Medan gaya bergantung posisi</li>
    <li>Contoh gaya pegas Hooke</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gaya memasangkan setiap titik dengan vektor gaya yang bekerja pada benda di titik itu. Arahnya menyatakan arah dorongan dan besarnya menyatakan kekuatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besaran fisisnya, lalu tuliskan komponen gayanya, kemudian tafsirkan arahnya pada satu titik, misalnya gaya pegas Hooke.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya pegas F = ⟨−k x, 0⟩ pada x = 2 dengan k = 3 memberi gaya −6 satuan ke arah sumbu x. Latihan: tafsirkan gaya itu pada x = −1. Kunci: pada x = −1 dengan k = 3 diperoleh F = ⟨3, 0⟩, yaitu gaya 3 satuan ke arah sumbu x positif (menuju titik asal).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas dinamika gerak benda; yang dibahas hanya medannya sebagai objek matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan vektor Bab 5 dan hukum Hooke Buku 14 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan arah gaya sebagai arah gerak, padahal gerak juga ditentukan kecepatan awal.</p>

  </details>

  <details>
  <summary><h3>B. Medan kecepatan aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca medan kecepatan, lalu membedakannya dari medan gaya melalui satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan sebagai laju berarah</li>
    <li>Satuan panjang per waktu</li>
    <li>Contoh aliran berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan kecepatan menyatakan laju dan arah gerak partikel fluida pada setiap titik. Satuannya panjang per waktu sehingga berbeda dari medan gaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuannya, lalu baca arah vektornya, kemudian hubungkan dengan pola aliran, misalnya aliran berputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan kecepatan ⟨−y, x⟩ pada titik (1, 0) mengalir ke arah sumbu y. Latihan: tentukan arah aliran pada titik (0, 1). Kunci: F(0, 1) = ⟨−1, 0⟩, yaitu mengalir ke arah sumbu x negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan Navier-Stokes; aliran di sini hanya dibaca dari medannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir laju Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar medan kecepatan dengan medan perpindahan, sehingga satuannya tidak lagi panjang per waktu.</p>

  </details>

  <details>
  <summary><h3>C. Medan gradien dan medan konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan gradien, lalu menjelaskan ciri yang membedakannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan gradien berasal dari fungsi skalar</li>
    <li>Ciri putaran yang lenyap</li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gradien selalu berbentuk ∇f sehingga berasal dari satu fungsi skalar. Ciri pembedanya adalah tidak adanya putaran lokal, yang diuji dengan curl pada Buku 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari fungsi skalar pembangkitnya, lalu periksa apakah medan itu dapat ditulis sebagai gradien, kemudian uji cirinya, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y⟩ adalah gradien f = x² + y² sehingga termasuk medan gradien. Latihan: periksa apakah ⟨y, x⟩ merupakan medan gradien. Kunci: ya, karena f(x, y) = x y memenuhi ∇f = ⟨y, x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji konservatif secara rinci; uji itu ada pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 5 dan medan radial Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua medan berbentuk radial sebagai medan gradien tanpa memeriksa bentuk fungsinya.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan tiga jenis medan pada satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga jenis medan, lalu memilih tafsir yang sesuai dengan konteksnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan satuan dan arah</li>
    <li>Kesesuaian tafsir dengan konteks</li>
    <li>Contoh satu titik pada tiga medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga jenis medan dibedakan dari satuan, sumber, dan tafsirnya. Pemilihan tafsir harus sesuai konteks soal, bukan sekadar bentuk aljabarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca konteks soalnya, lalu periksa satuannya, kemudian pilih tafsirnya, misalnya satu titik pada tiga medan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik (1, 1), medan ⟨1, 1⟩ dapat berarti gaya sebesar √2 ≈ 1,41 newton, kecepatan √2 ≈ 1,41 m/s, atau gradien dengan laju kenaikan √2 ≈ 1,41. Latihan: tentukan tafsir medan ⟨−2, 0⟩ pada konteks aliran. Kunci: kecepatan aliran sebesar 2 satuan/detik mengarah ke sumbu x negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan mengikuti konteks soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menutup rangkaian jenis medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi tafsir gaya pada medan yang satuannya panjang per waktu, sehingga konteksnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang berubah jenis karena konteks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan yang berubah tafsir, lalu menjelaskan peran konteks dalam penamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk aljabar yang sama, tafsir berbeda</li>
    <li>Peran satuan dalam penamaan</li>
    <li>Contoh medan ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk aljabar yang sama dapat menjadi medan gaya atau medan kecepatan bergantung satuan yang dipakai. Nama medan ditentukan konteks, bukan bentuk rumusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa satuannya, lalu tentukan konteksnya, kemudian namai medannya, misalnya ⟨−y, x⟩ pada dua konteks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨−y, x⟩ dapat menjadi medan kecepatan pusaran atau medan gaya sentripetal bergantung satuannya. Latihan: tentukan nama medan ⟨x, 0⟩ pada konteks medan listrik. Kunci: medan gaya listrik (atau medan listrik) yang arahnya ke kanan pada x > 0 dan ke kiri pada x < 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan listrik dan magnet secara fisis; contohnya hanya dipakai sebagai konteks penamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai medan hanya dari bentuk aljabarnya tanpa memeriksa satuan dan konteksnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Memvisualisasikan Medan: Arah, Panah, dan Garis Alir</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penyelesaian persamaan diferensial garis alir; bentuk garis alir hanya dikenali secara grafik.</p>

<p><strong>Catatan:</strong> Bab ini melukis medan melalui panah vektor dan mengenali garis alir yang menyusuri arah medan.</p>

  <details>
  <summary><h3>A. Panah medan pada kisi titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kisi titik, lalu melukis panah medan pada kisi itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi persegi berjarak tetap</li>
    <li>Panjang panah mewakili besar medan</li>
    <li>Contoh kisi 3 × 3 pada F = ⟨x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panah medan dilukis pada kisi titik berjarak tetap. Panjang panah mewakili besar medan dan ujungnya menunjuk arah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kisi dengan jarak tetap, lalu hitung vektor pada tiap titik, kemudian gambar panahnya dengan skala tetap, misalnya F = ⟨x, y⟩ pada kisi 3 × 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ pada kisi berjarak 1 memberi panah berpanjang 1 pada jarak 1 dari titik asal. Latihan: gambar medan itu pada kisi berjarak 2. Kunci: pada kisi berjarak 2, titik (±2, 0), (0, ±2) mendapat panah berpanjang 2 dan titik (±2, ±2) mendapat panah radial berpanjang 2√2 ≈ 2,83.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penskalaan panah yang dinormalkan; panjang panah selalu mewakili besar medan sebenarnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen medan Bab 5 dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalkan semua panah sehingga besar medan yang berbeda tampak sama.</p>

  </details>

  <details>
  <summary><h3>B. Garis alir dan arah penyusuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali garis alir, lalu menjelaskan hubungannya dengan panah medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva yang menyinggung medan di setiap titik</li>
    <li>Arah penyusuran mengikuti panah</li>
    <li>Contoh garis alir medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis alir adalah kurva yang di setiap titiknya menyinggung vektor medan. Arah penyusurannya mengikuti arah panah pada titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu titik awal, lalu ikuti arah panahnya, kemudian sambungkan menjadi kurva halus, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan radial ⟨x, y⟩ memiliki garis alir berupa garis lurus dari titik asal. Latihan: tentukan bentuk garis alir medan ⟨−y, x⟩. Kunci: lingkaran-lingkaran sepusat x² + y² = R² yang ditelusuri berlawanan arah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian persamaan diferensial garis alir; bentuknya dikenali dari pola panah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva parametrik Buku 21 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis alir tegak lurus panah, sehingga arahnya tidak sesuai medan.</p>

  </details>

  <details>
  <summary><h3>C. Medan berputar dan pusatannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar medan berputar, lalu menentukan pusat putarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola melingkar mengelilingi satu titik</li>
    <li>Pusat putaran dari titik tempat medan lenyap</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan berputar melingkari satu titik pusat tempat vektornya lenyap. Arah putarannya ditentukan tanda komponen medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik tempat medan lenyap, lalu gambar beberapa lingkaran, kemudian tentukan arah putarnya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ berputar berlawanan arah jarum jam mengelilingi titik asal. Latihan: tentukan arah putar F = ⟨y, −x⟩. Kunci: berputar searah jarum jam mengelilingi titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas vortisitas secara kuantitatif; besaran itu dihitung dengan curl pada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan medan sirkular Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pusat putaran dari titik yang bukan tempat medan lenyap.</p>

  </details>

  <details>
  <summary><h3>D. Skala dan kerapatan panah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala panah, lalu menjelaskan pengaruh kerapatan panah pada keterbacaan gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala panjang panah</li>
    <li>Kerapatan kisi dan keterbacaan</li>
    <li>Contoh medan dengan besar berubah cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala panah ditentukan agar panah terbesar masih muat pada gambar. Kerapatan kisi yang terlalu tinggi membuat panah saling menutupi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari besar medan terbesar pada kisi, lalu tentukan skala, kemudian atur jarak kisi, misalnya medan yang besarnya berubah cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y⟩ pada kisi berjarak 0,5 menghasilkan panah terpanjang 3 satuan sehingga perlu skala 1:3. Latihan: tentukan skala untuk medan ⟨2x, 2y⟩ pada kisi berjarak 1. Kunci: pada kisi berjarak 1, panah terpanjang di (±1, ±1) bernilai 2√2 ≈ 2,83 sehingga skala 1:3 menjaga panah di bawah 1 satuan panjang kisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala logaritma; skala yang dipakai selalu linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan perbandingan Buku 01 Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai skala berbeda pada setiap titik, sehingga perbandingan besar medan tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan dengan panah yang tidak berskala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gambar medan yang menyesatkan, lalu memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panah yang dinormalkan tanpa keterangan</li>
    <li>Kontradiksi panjang panah dengan nilai medan</li>
    <li>Contoh medan berkekuatan besar di dekat asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar medan yang menormalkan semua panah menghilangkan informasi besar medan. Gambar seperti itu perlu diberi keterangan bahwa hanya arah yang ditampilkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa keterangan gambar, lalu hitung besar medan pada dua titik, kemudian bandingkan panjang panahnya, misalnya medan yang kuat di dekat titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0⟩ memiliki besar tak hingga di dekat x = 0 sehingga panahnya harus dipotong. Latihan: periksa gambar medan ⟨x/(1 + r²), y/(1 + r²)⟩ dengan r² = x² + y² di dekat titik asal. Kunci: di dekat titik asal (r → 0), besar medan r/(1 + r²) → 0 sehingga panah memendek menuju nol dan tidak meledak (tidak perlu dipotong).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singularitas medan secara rinci; kasus itu hanya dicatat sebagai batas gambar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian visualisasi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan besar medan dari panjang panah pada gambar yang dinormalkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Membaca Medan dari Persamaan dan Gambar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penggambaran berskala presisi; gambar dipakai sebagai alat baca, bukan hasil akhir.</p>

<p><strong>Catatan:</strong> Bab ini melatih menerjemahkan persamaan medan menjadi gambar dan sebaliknya.</p>

  <details>
  <summary><h3>A. Dari persamaan ke gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan persamaan medan menjadi sketsa, lalu menjelaskan pola yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda komponen menentukan arah panah</li>
    <li>Besar komponen menentukan panjang</li>
    <li>Contoh F = ⟨y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan medan dibaca komponen demi komponen: tanda menentukan arah, besar menentukan panjang. Pola keseluruhan muncul dari perubahan tanda itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda komponen pada tiap kuadran, lalu tentukan arahnya, kemudian gambar beberapa panah wakil, misalnya F = ⟨y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, 0⟩ mengarah ke kanan pada y positif dan ke kiri pada y negatif. Latihan: sketsa medan F = ⟨0, x⟩. Kunci: panah tegak ke atas pada x > 0, nol pada sumbu y, dan tegak ke bawah pada x < 0 dengan panjang |x|.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen trigonometri rumit; contoh memakai komponen polinomial sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen medan Bab 5 dan panah medan Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca komponen pertama sebagai arah vertikal, sehingga seluruh gambar terputar.</p>

  </details>

  <details>
  <summary><h3>B. Dari gambar ke persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan dari gambar, lalu memeriksanya pada dua titik uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan tanda tiap komponen</li>
    <li>Penentuan besar relatif</li>
    <li>Contoh medan yang mengarah menjauhi asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar medan diterjemahkan dengan menuliskan tanda dan besar relatif komponennya. Pemeriksaan pada dua titik uji memastikan persamaan yang disusun sesuai gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama amati arah panah pada satu titik, lalu susun komponennya, kemudian uji pada titik kedua, misalnya medan yang menjauhi titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panah yang menjauhi titik asal dengan panjang sebanding jarak memberi F = ⟨x, y⟩. Latihan: susun persamaan bagi medan yang mendekati titik asal. Kunci: F(x, y) = ⟨−x, −y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan kurva dengan banyak parameter; bentuk yang dicari selalu sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir radial Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan persamaan dari satu titik saja, sehingga tanda pada kuadran lain terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Membaca medan pada garis dan lingkaran uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai garis dan lingkaran uji, lalu memeriksa keseragaman medan di sepanjangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis uji sejajar sumbu</li>
    <li>Lingkaran uji berpusat di asal</li>
    <li>Contoh medan dengan nilai tetap pada lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan dibaca lebih cepat dengan menelusuri garis uji sejajar sumbu atau lingkaran berpusat di titik asal. Nilai yang tetap pada lingkaran uji menandakan medan bergantung jari-jari saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih garis atau lingkaran ujinya, lalu hitung medan di beberapa titik, kemudian simpulkan ketergantungannya, misalnya medan yang tetap pada lingkaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ bernilai tetap sepanjang lingkaran berjari-jari tetap. Latihan: periksa F = ⟨x, y⟩ pada lingkaran berjari-jari 2. Kunci: pada lingkaran x² + y² = 4, panah mengarah radial keluar dengan panjang konstan √(x² + y²) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan simetri lipat tinggi; uji dibatasi garis dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir radial Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan seragam dari dua titik pada satu garis uji saja.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan membaca arah pada sumbu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah medan pada sumbu, lalu menghindari penafsiran yang keliru di titik nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai medan pada sumbu koordinat</li>
    <li>Titik tempat salah satu komponen nol</li>
    <li>Contoh F = ⟨y, x⟩ pada sumbu x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sumbu koordinat, salah satu komponen medan dapat bernilai nol sehingga arah panahnya tampak datar. Keadaan itu bukan berarti medan seluruhnya mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung medan pada sumbu, lalu bandingkan dengan titik di sekitarnya, kemudian simpulkan arah umumnya, misalnya F = ⟨y, x⟩ pada sumbu x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, x⟩ pada sumbu x bernilai ⟨0, x⟩ sehingga panahnya tegak, bukan mendatar. Latihan: periksa medan itu pada sumbu y. Kunci: pada sumbu y (x = 0), F(0, y) = ⟨y, 0⟩ sehingga seluruh panahnya mendatar (ke kanan untuk y > 0, ke kiri untuk y < 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang benar-benar lenyap pada seluruh sumbu; contohnya dibatasi pada satu komponen nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arah medan pada sumbu berlaku untuk seluruh kuadran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua persamaan dengan gambar serupa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua medan bergambar serupa, lalu memilih titik pembeda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan yang hanya tampak pada kuadran tertentu</li>
    <li>Pemilihan titik pembeda</li>
    <li>Contoh F = ⟨x, y⟩ dan G = ⟨x, |y|⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan menghasilkan gambar yang mirip pada satu kuadran tetapi berbeda pada kuadran lain. Titik pembeda dipilih di kuadran tempat tandanya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan kedua persamaannya, lalu cari kuadran tempat tandanya berbeda, kemudian uji medan di titik itu, misalnya F = ⟨x, y⟩ dan G = ⟨x, |y|⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kedua medan itu sama untuk y ≥ 0, tetapi berbeda pada kuadran dengan y negatif (misalnya di (1, −1): F memberi ⟨1, −1⟩ sedangkan G memberi ⟨1, 1⟩). Latihan: tentukan titik pembeda untuk ⟨x, y⟩ dan ⟨−x, y⟩. Kunci: titik (1, 1) atau kuadran mana pun dengan x ≠ 0: ⟨x, y⟩ mengarah ke (1, 1) sedangkan ⟨−x, y⟩ mengarah ke (−1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang berbeda hanya pada himpunan ukuran nol; kasus itu tidak muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian membaca medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kedua medan hanya pada satu titik, sehingga perbedaannya tidak terlihat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aritmetika Medan: Jumlah, Kelipatan, dan Hasil Kali</h2></summary>

<p><strong>Batas bab:</strong> Tanpa turunan dan integral medan; kedua operasi itu dibahas pada Buku 23 dan Buku 24.</p>

<p><strong>Catatan:</strong> Bab ini menjalankan operasi medan titik per titik: penjumlahan, skalar, hasil kali titik, dan hasil kali vektor.</p>

  <details>
  <summary><h3>A. Penjumlahan dan pengurangan medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dua medan, lalu menafsirkan hasilnya sebagai medan gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan komponen sejenis di setiap titik</li>
    <li>Medan gabungan dari dua sumber</li>
    <li>Contoh F + G</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan medan dijalankan komponen demi komponen pada setiap titik. Hasilnya dapat ditafsirkan sebagai medan gabungan dari dua sumber yang bekerja bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jumlahkan komponen pertama, lalu komponen kedua, kemudian susun medan hasilnya, misalnya F = ⟨x, 0⟩ dan G = ⟨0, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, 0⟩ ditambah G = ⟨0, y⟩ memberi ⟨x, y⟩. Latihan: hitung F − G untuk kedua medan itu. Kunci: F − G = ⟨x, −y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas superposisi fisis yang memerlukan syarat linearitas; operasinya hanya aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai penjumlahan vektor Bab 1 dan komponen medan Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan komponen silang, sehingga medan hasilnya bukan gabungan kedua sumber.</p>

  </details>

  <details>
  <summary><h3>B. Perkalian medan dengan fungsi skalar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan medan dengan fungsi skalar, lalu menjelaskan perubahan besarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengalian komponen dengan fungsi skalar</li>
    <li>Perubahan besar tanpa perubahan arah</li>
    <li>Contoh 2x F</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian medan dengan fungsi skalar mengubah besar vektornya di setiap titik tanpa mengubah arah bila fungsinya positif. Fungsi negatif membalik arah medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung fungsi skalarnya pada tiap titik, lalu kalikan setiap komponennya, kemudian periksa perubahan arahnya, misalnya 2x F untuk F = ⟨1, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2x F untuk F = ⟨1, 0⟩ memberi ⟨2x, 0⟩ yang arahnya berbalik pada x negatif. Latihan: hitung (1 + y) F untuk medan yang sama. Kunci: (1 + y)F = ⟨1 + y, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian dua medan secara umum; operasi dibatasi pada fungsi skalar pengali.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan perkalian skalar Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya satu komponen, sehingga arah medannya berubah tanpa disadari.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kali titik dua medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali titik dua medan, lalu menafsirkan hasilnya sebagai medan skalar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berupa fungsi skalar</li>
    <li>Kesejajaran medan di setiap titik</li>
    <li>Contoh F · G</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali titik dua medan menghasilkan fungsi skalar, bukan medan vektor. Nilainya nol di titik tempat kedua medan tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan komponen sejenisnya, lalu jumlahkan, kemudian periksa titik tempat hasilnya nol, misalnya F = ⟨x, 0⟩ dan G = ⟨0, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, 0⟩ dan G = ⟨0, y⟩ memberi F·G = 0 di seluruh bidang. Latihan: hitung F·G untuk F = ⟨x, y⟩ dan G = ⟨1, 1⟩. Kunci: F·G = x(1) + y(1) = x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali dalam berbobot; hasil kali titik memakai bobot satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil kali titik Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasilnya sebagai medan vektor, sehingga operasi lanjutannya salah.</p>

  </details>

  <details>
  <summary><h3>D. Hasil kali vektor dua medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali vektor dua medan, lalu memeriksa arah hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berupa medan vektor</li>
    <li>Arah tegak lurus kedua medan</li>
    <li>Contoh F × G</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali vektor dua medan menghasilkan medan vektor yang tegak lurus kedua medan asalnya di setiap titik. Hasilnya dapat lenyap di titik tempat keduanya sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali vektornya, lalu periksa ketegaklurusannya, kemudian cari titik tempat hasilnya lenyap, misalnya F = ⟨x, 0, 0⟩ dan G = ⟨0, y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, 0, 0⟩ dan G = ⟨0, y, 0⟩ memberi F × G = ⟨0, 0, x y⟩. Latihan: hitung G × F dan bandingkan tandanya. Kunci: G × F = ⟨0, 0, −x y⟩, berlawanan tanda dengan F × G = ⟨0, 0, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali vektor pada medan berdimensi lebih dari tiga; contoh dibatasi ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai hasil kali vektor Bab 3 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan operan tanpa membalik tanda hasilnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang lenyap pada sebagian wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani medan yang lenyap di sebagian wilayah, lalu menjelaskan hasil operasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dan garis tempat medan lenyap</li>
    <li>Hasil operasi pada wilayah lenyap</li>
    <li>Contoh F = ⟨x, 0⟩ pada sumbu y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada wilayah tempat salah satu medan lenyap, hasil penjumlahan sama dengan medan lainnya dan hasil kali titiknya nol. Keadaan itu mempermudah pemeriksaan hasil hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari wilayah tempat medan lenyap, lalu hitung operasinya di sana, kemudian bandingkan dengan di luar wilayah itu, misalnya F = ⟨x, 0⟩ pada sumbu y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, 0⟩ lenyap pada sumbu y sehingga F·G = 0 di sana untuk medan G apa pun. Latihan: periksa F × G pada sumbu y untuk G = ⟨1, 1, 0⟩. Kunci: pada sumbu y berlaku x = 0 sehingga F = ⟨0, 0, 0⟩ dan F × G = ⟨0, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang lenyap pada himpunan tak terbatas; contoh dibatasi garis dan titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup aritmetika medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil operasi selalu lenyap di seluruh wilayah karena lenyap di satu garis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Medan Seragam dan Medan Nonseragam</h2></summary>

<p><strong>Batas bab:</strong> Tanpa ukuran ketaksamaan medan; perubahannya dibaca dari bentuk komponennya.</p>

<p><strong>Catatan:</strong> Bab ini membedakan medan konstan dengan medan yang besaran dan arahnya berubah dari titik ke titik.</p>

  <details>
  <summary><h3>A. Medan seragam dan ciri komponen tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan seragam, lalu memeriksa komponennya bebas peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen yang tidak memuat x, y, z</li>
    <li>Panah yang sama di seluruh titik</li>
    <li>Contoh F = ⟨2, −1, 3⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan seragam memiliki komponen berupa konstanta sehingga vektornya sama di setiap titik. Panah medan seragam seluruhnya sejajar dan sama panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah pada setiap komponennya, lalu bandingkan vektor di dua titik, kemudian simpulkan keseragamannya, misalnya F = ⟨2, −1, 3⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2, −1, 3⟩ bernilai sama di (0, 0, 0) dan di (5, −2, 1). Latihan: periksa keseragaman F = ⟨2x, −1, 3⟩. Kunci: tidak seragam karena komponen pertamanya 2x bergantung pada x (misalnya di (0, 0, 0) bernilai ⟨0, −1, 3⟩ sedangkan di (1, 0, 0) bernilai ⟨2, −1, 3⟩).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang hampir seragam dan taksiran galatnya; pemeriksaan bersifat tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen medan Bab 5 dan konstanta Buku 01 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan seragam bila salah satu komponennya saja yang konstan.</p>

  </details>

  <details>
  <summary><h3>B. Medan nonseragam dengan besar berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan yang besarnya berubah, lalu menunjukkan titik tempat perubahannya terbesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Besar yang bergantung posisi</li>
    <li>Arah yang tetap</li>
    <li>Contoh F = ⟨x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan nonseragam hanya berubah besarnya dengan arah tetap. Perubahan itu terbaca dari komponen yang memuat peubah searah dengan arah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung besar medan di dua titik, lalu bandingkan arahnya, kemudian simpulkan jenis perubahannya, misalnya F = ⟨x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, 0⟩ berarah tetap ke sumbu x, tetapi besarnya berubah dari 1 pada x = 1 menjadi 3 pada x = 3. Latihan: periksa perubahan besar F = ⟨0, y²⟩. Kunci: besarnya ‖F‖ = y² selalu tak negatif dan membesar kuadratik saat |y| menjauhi sumbu x (1 pada y = ±1, 9 pada y = ±3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju perubahan besar medan secara diferensial; perubahannya dibandingkan antar titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arah yang tetap berarti medan seragam, padahal besarnya dapat berubah.</p>

  </details>

  <details>
  <summary><h3>C. Medan nonseragam dengan arah berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan yang arahnya berubah, lalu menentukan titik tempat arahnya berbalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah yang bergantung posisi</li>
    <li>Titik tempat komponen berganti tanda</li>
    <li>Contoh F = ⟨y, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan nonseragam dapat berubah arah meskipun besarnya sama. Perubahan arah terjadi pada titik tempat salah satu komponennya berganti tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda komponen pada tiap kuadran, lalu cari garis tempat tandanya berganti, kemudian gambar arahnya, misalnya F = ⟨y, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, 0⟩ mengarah ke kanan pada y positif dan ke kiri pada y negatif sehingga arahnya berbalik di sumbu x. Latihan: cari garis pembalik arah F = ⟨x, 0⟩. Kunci: sumbu y (garis x = 0): ke kanan untuk x > 0 dan ke kiri untuk x < 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang arahnya berputar kontinu tanpa pembalikan tanda; contohnya memakai komponen polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan pembacaan tanda Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arah berubah hanya bila besar medan juga berubah.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan keseragaman melalui beda vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keseragaman, lalu memakai beda vektor di dua titik sebagai bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda vektor di dua titik</li>
    <li>Beda nol sebagai tanda keseragaman</li>
    <li>Contoh F = ⟨x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan seragam tepat ketika beda vektornya di sembarang dua titik sama dengan vektor nol. Pemeriksaan itu lebih cepat daripada memeriksa seluruh komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih dua titik berbeda, lalu hitung beda vektornya, kemudian simpulkan keseragamannya, misalnya F = ⟨x, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ pada (1, 0) dan (2, 0) berbeda ⟨1, 0⟩ sehingga tidak seragam. Latihan: periksa F = ⟨0, 3⟩ dengan cara yang sama. Kunci: beda F(x₁, y₁) − F(x₂, y₂) = ⟨0, 3⟩ − ⟨0, 3⟩ = ⟨0, 0⟩ untuk sembarang dua titik, sehingga F seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji keseragaman dengan turunan; beda vektor sudah memadai pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pengurangan vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji keseragaman hanya pada satu pasangan titik yang kebetulan memberi beda nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang seragam pada satu garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keseragaman terbatas, lalu membedakannya dari keseragaman menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseragaman pada garis tertentu</li>
    <li>Perbedaan dengan keseragaman menyeluruh</li>
    <li>Contoh F = ⟨y, 0⟩ pada garis y = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan seragam hanya pada satu garis atau bidang, tetapi berubah di luar garis itu. Keadaan tersebut disebut keseragaman terbatas dan tidak boleh disamakan dengan medan seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih garis atau bidangnya, lalu periksa nilai medan di sepanjangnya, kemudian bandingkan dengan titik di luarnya, misalnya F = ⟨y, 0⟩ pada y = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, 0⟩ seragam pada garis y = 2 dengan nilai ⟨2, 0⟩, tetapi tidak seragam di seluruh bidang. Latihan: periksa keseragaman F = ⟨0, x⟩ pada garis x = 1. Kunci: pada garis x = 1 nilainya selalu ⟨0, 1⟩ sehingga seragam sepanjang garis itu, tetapi tidak seragam di seluruh bidang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseragaman pada himpunan yang lebih rumit; contoh dibatasi garis dan bidang koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian keseragaman. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan seragam menyeluruh dari keseragaman pada satu garis saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Komponen Medan pada Koordinat Kartesius</h2></summary>

<p><strong>Batas bab:</strong> Tanpa komponen pada koordinat kutub, silinder, dan bola; bentuk itu dibahas pada Buku 23 Bab 12 dan Buku 20.</p>

<p><strong>Catatan:</strong> Bab ini menulis medan dalam bentuk komponen P, Q, R beserta medan i, j, k khas.</p>

  <details>
  <summary><h3>A. Notasi komponen P, Q, dan R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan medan dengan tiga fungsi komponen, lalu memisahkan peran masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>F = P i + Q j + R k</li>
    <li>Fungsi komponen bergantung tiga peubah</li>
    <li>Contoh F = ⟨x y, y z, z x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan ruang ditulis F = P i + Q j + R k dengan P, Q, R berupa fungsi tiga peubah. Ketiga fungsi itu disebut komponen medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan fungsi komponennya, lalu tuliskan dalam bentuk basis, kemudian periksa peubah yang muncul, misalnya ⟨x y, y z, z x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x y, y z, z x⟩ memiliki P = x y, Q = y z, dan R = z x. Latihan: tuliskan komponen medan ⟨z², 0, x − y⟩. Kunci: P = z², Q = 0, R = x − y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan empat komponen; ruang yang dipakai selalu tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai vektor basis Bab 1 dan medan Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar nama P, Q, R dengan urutan sumbu, sehingga komponennya bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Medan khas: i, j, k, dan medan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan khas, lalu menuliskan rumusnya dalam notasi komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan tetap i, j, k</li>
    <li>Medan radial r = x i + y j + z k</li>
    <li>Contoh medan posisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan tetap i, j, k bernilai konstan di seluruh ruang. Medan radial r = ⟨x, y, z⟩ menunjuk menjauhi titik asal dengan besar sepanjang jarak titiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali pola medannya, lalu tuliskan komponennya, kemudian periksa besarnya di satu titik, misalnya medan posisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan posisi r pada titik (1, 2, 2) bernilai ⟨1, 2, 2⟩ dengan besar 3. Latihan: hitung besar medan itu pada (3, 0, 4). Kunci: ‖⟨3, 0, 4⟩‖ = √(9 + 0 + 16) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan radial ternormalkan secara rinci; bentuk itu muncul pada Buku 23 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan radial besarnya tetap, padahal besarnya bertambah sepanjang jarak.</p>

  </details>

  <details>
  <summary><h3>C. Medan dua dimensi sebagai kasus khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan medan bidang dari medan ruang, lalu menjelaskan komponen yang hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen R yang bernilai nol</li>
    <li>Ketergantungan pada x dan y saja</li>
    <li>Contoh F = ⟨−y, x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan bidang diperoleh dari medan ruang dengan menetapkan komponen ketiga nol dan menghilangkan peubah z. Bentuk itu memudahkan penggambaran pada satu potongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan z = 0, lalu hilangkan peubah z pada komponen lainnya, kemudian periksa hasilnya, misalnya F = ⟨−y, x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, z⟩ pada z = 0 menjadi medan bidang ⟨−y, x⟩. Latihan: turunkan medan bidang dari ⟨x z, y, z⟩. Kunci: pada bidang z = 0 diperoleh ⟨0, y, 0⟩, atau proyeksi dua komponen pertamanya pada z = 0 adalah ⟨0, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potongan miring; potongan yang dipakai selalu bidang z tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan bidang Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan peubah z tanpa menetapkan komponen ketiga nol, sehingga medannya masih bergantung z.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan notasi melalui titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa penulisan komponen, lalu memakai titik uji untuk menemukan kekeliruan urutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi satu titik</li>
    <li>Perbandingan hasil dengan tafsir geometris</li>
    <li>Contoh F = ⟨y, −x, z⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan komponen diperiksa dengan menyubstitusikan satu titik dan membandingkan hasilnya dengan tafsir geometris medan. Kekeliruan urutan komponen langsung terlihat dari arah yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik uji, lalu hitung komponennya, kemudian bandingkan dengan arah yang diharapkan, misalnya F = ⟨y, −x, z⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, −x, z⟩ pada (1, 0, 2) memberi ⟨0, −1, 2⟩ yang berarah ke sumbu y negatif dan ke atas. Latihan: periksa medan itu pada (0, 1, 0). Kunci: F(0, 1, 0) = ⟨1, 0, 0⟩, mengarah ke sumbu x positif dengan besar 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan hasil kali vektor Bab 3. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya besar medan tanpa memeriksa arahnya, sehingga urutan komponen yang salah lolos.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan dengan komponen yang tidak terdefinisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik tempat komponen gagal terdefinisi, lalu mempersempit daerah asal medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan nol pada komponen</li>
    <li>Daerah asal yang berlubang</li>
    <li>Contoh F = ⟨1/x, 0, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian medan memuat pembagian sehingga komponennya tidak terdefinisi di sebagian titik. Daerah asal medan itu harus dipersempit dengan mengecualikan titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik yang membuat penyebut nol, lalu kecualikan titik itu, kemudian periksa daerah asalnya, misalnya F = ⟨1/x, 0, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨1/x, 0, 0⟩ tidak terdefinisi pada bidang x = 0 sehingga daerah asalnya terbelah dua. Latihan: tentukan daerah asal F = ⟨1/(x² + y²), 0, 0⟩. Kunci: seluruh ruang ℝ³ kecuali sumbu z (garis x = 0 dan y = 0), karena x² + y² = 0 hanya di sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singularitas yang dapat dihapus; titik yang dikecualikan dibiarkan terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian notasi komponen. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik singular, sehingga medan dianggap terdefinisi di seluruh ruang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Gradien sebagai Medan Vektor (Tinjauan Buku 17)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji konservatif dan tanpa potensial skalar sebagai topik utama; keduanya ada pada Buku 25.</p>

<p><strong>Catatan:</strong> Bab ini mengulang gradien sebagai contoh medan yang berasal dari fungsi skalar.</p>

  <details>
  <summary><h3>A. Pembentukan medan gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk medan gradien, lalu menyebutkan fungsi pembangkitnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>∇f = ⟨f_x, f_y, f_z⟩</li>
    <li>Fungsi skalar pembangkit</li>
    <li>Contoh f = x² y + z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gradien dibentuk dengan menyusun ketiga turunan parsial fungsi skalarnya. Fungsi skalar itu disebut pembangkit medan gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan parsial terhadap x, y, dan z, lalu susun vektornya, kemudian periksa peubahnya, misalnya f = x² y + z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² y + z menghasilkan ∇f = ⟨2x y, x², 1⟩. Latihan: bentuk medan gradien f = x y z. Kunci: ∇f(x, y, z) = ⟨y z, x z, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gradien pada koordinat lengkung; bentuknya selalu komponen kartesius.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 17 Bab 2 dan komponen medan Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 (*Directional Derivatives and the Gradient Vector*) & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 (*Directional Derivatives and the Gradient*) & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap peubah yang salah, sehingga komponen medan tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Gradien tegak lurus kurva aras</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketegaklurusan gradien terhadap kurva aras, lalu memakainya untuk menentukan normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva aras f = k</li>
    <li>Gradien sebagai normal kurva aras</li>
    <li>Contoh f = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien di setiap titik tegak lurus kurva aras yang melalui titik itu. Karena itu gradien dapat dipakai sebagai vektor normal kurva aras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu kurva arasnya, lalu hitung gradien pada satu titik di kurva itu, kemudian periksa ketegaklurusannya terhadap garis singgungnya, misalnya f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² + y² pada (1, 1) memberi gradien ⟨2, 2⟩ yang tegak lurus garis singgung x + y = 2 pada kurva aras x² + y² = 2. Latihan: tentukan normal kurva aras f = x y di titik (2, 1). Kunci: ∇f(2, 1) = ⟨1, 2⟩ (tegak lurus kurva aras x y = 2 di titik (2, 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal permukaan aras tiga dimensi secara rinci; bentuk itu muncul pada Buku 17 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan garis singgung Buku 16 Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 (*Directional Derivatives and the Gradient Vector*) & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 (*Directional Derivatives and the Gradient*) & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien sebagai arah garis singgung, padahal arahnya tegak lurus.</p>

  </details>

  <details>
  <summary><h3>C. Arah kenaikan dan penurunan terbesar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kenaikan terbesar, lalu menghitung laju perubahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah gradien sebagai kenaikan terbesar</li>
    <li>Laju perubahan sebesar ‖∇f‖</li>
    <li>Contoh f = x² + 2y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi skalar naik paling cepat pada arah gradiennya dengan laju sebesar panjang gradien. Arah sebaliknya memberi penurunan terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu tentukan arahnya, kemudian hitung panjangnya sebagai laju, misalnya f = x² + 2y² pada (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x² + 2y² pada (1, 1) memberi gradien ⟨2, 4⟩ dengan laju kenaikan 2√5 ≈ 4,47 per satuan panjang. Latihan: tentukan arah penurunan terbesar di titik yang sama. Kunci: −∇f(1, 1) = ⟨−2, −4⟩, dengan vektor satuan arah penurunan terbesar ⟨−1/√5, −2/√5⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah turunan berarah pada sudut sembarang; bentuk itu ada pada Buku 17 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 (*Directional Derivatives and the Gradient Vector*) & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 (*Directional Derivatives and the Gradient*) & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arah penurunan terbesar tegak lurus gradien, padahal arahnya berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Medan gradien yang seragam dan yang berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan gradien seragam dari medan gradien berputar, lalu memberi contoh masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien fungsi linear memberi medan tetap</li>
    <li>Gradien fungsi kuadrat memberi medan berpusat</li>
    <li>Contoh dua fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien fungsi linear berupa medan tetap, sedangkan gradien fungsi kuadrat berpusat berupa medan radial. Bentuk medan gradien mengikuti bentuk fungsi pembangkitnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali derajat fungsi pembangkitnya, lalu hitung gradiennya, kemudian periksa pola medannya, misalnya f = 2x + 3y dan f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = 2x + 3y memberi medan tetap ⟨2, 3⟩, sedangkan f = x² + y² memberi medan radial ⟨2x, 2y⟩. Latihan: tentukan pola medan gradien f = x² − y². Kunci: ∇f = ⟨2x, −2y⟩ membentuk medan pelana (hiperbolik): menjauh secara horizontal di sumbu x dan mendekat secara vertikal di sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi pembangkit berderajat tinggi; contoh dibatasi derajat satu dan dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 (*Directional Derivatives and the Gradient Vector*) & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 (*Directional Derivatives and the Gradient*) & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap medan berpusat pasti medan gradien tanpa memeriksa fungsinya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang tampak gradien tetapi bukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa calon medan gradien, lalu menolaknya dengan uji silang turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji turunan silang</li>
    <li>Medan berputar yang gagal uji</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang tampak sederhana belum tentu medan gradien. Uji turunan silang memeriksa kesamaan turunan campuran, dan medan berputar biasanya gagal pada uji itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama anggap medan itu gradien, lalu samakan komponennya dengan turunan parsial, kemudian uji kesamaan turunan silangnya, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x⟩ gagal uji karena turunan P terhadap y bernilai −1 sedangkan turunan Q terhadap x bernilai 1. Latihan: uji F = ⟨2x y, x²⟩. Kunci: ∂P/∂y = 2x dan ∂Q/∂x = 2x sama (syarat perlu terpenuhi; pembangkitnya f = x² y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji pada daerah berlubang; syarat daerah terhubung sederhana dibahas pada Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian gradien. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 (*Directional Derivatives and the Gradient Vector*) & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 (*Directional Derivatives and the Gradient*) & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima medan sebagai gradien hanya karena komponennya tampak rapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Medan Radial dan Medan Sirkular (Deskriptif)</h2></summary>

<p><strong>Batas bab:</strong> Tanpa curl dan divergensi; pemeriksaan putaran dan sumber secara kuantitatif ada pada Buku 23.</p>

<p><strong>Catatan:</strong> Bab ini menggambarkan pola medan berpusat dan medan berputar tanpa perhitungan turunan lanjutan.</p>

  <details>
  <summary><h3>A. Pola medan radial dari satu pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan medan radial, lalu menentukan pusatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor yang menjauhi atau menuju satu titik</li>
    <li>Besar yang bergantung jarak</li>
    <li>Contoh F = ⟨x, y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial memiliki vektor yang seluruhnya menunjuk menjauhi atau menuju satu titik pusat. Besarnya hanya bergantung pada jarak titik itu dari pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan pusatnya, lalu periksa arah vektor pada dua titik, kemudian gambarkan beberapa panahnya, misalnya F = ⟨x, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x, y⟩ berpusat di titik asal dan menjauhi titik itu dengan besar sebanding jarak. Latihan: tentukan pusat medan F = ⟨x − 1, y − 2⟩. Kunci: pusatnya di titik (1, 2) karena vektor posisi relatifnya ⟨x − 1, y − 2⟩ bernilai nol di sana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan radial yang pusatnya bergeser secara rumit; contoh memakai pergeseran sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan vektor Bab 5 dan panjang vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pusat dari tempat panah terpanjang, padahal pusat ditentukan dari tempat vektornya lenyap.</p>

  </details>

  <details>
  <summary><h3>B. Besar medan radial dan penulisannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan besar medan radial, lalu membandingkannya pada dua jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk g(r) r̂</li>
    <li>Perbandingan besar pada dua jarak</li>
    <li>Contoh F = r r̂</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial ditulis sebagai hasil kali fungsi jarak dengan vektor satuan arah radial. Bentuk itu memisahkan besar dan arah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jaraknya, lalu tentukan vektor satuan radialnya, kemudian kalikan dengan fungsi jaraknya, misalnya F = r r̂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = r r̂ pada jarak 2 memberi besar 2, sedangkan pada jarak 3 memberi besar 3. Latihan: tuliskan F = r² r̂ dan bandingkan besarnya pada jarak 2 dan 3. Kunci: F = r² r̂ = r⟨x, y⟩ = ⟨x√(x² + y²), y√(x² + y²)⟩; besarnya 4 pada r = 2 dan 9 pada r = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan radial dengan fungsi jarak yang tidak monoton; contoh memakai pangkat sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan vektor satuan Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besar medan radial tetap di semua jarak, sehingga gambarnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>C. Pola medan sirkular dan arah putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar medan sirkular, lalu menetapkan arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor yang menyinggung lingkaran</li>
    <li>Arah putar berlawanan atau searah jarum jam</li>
    <li>Contoh F = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan sirkular memiliki vektor yang menyinggung lingkaran berpusat di satu titik. Arah putarnya ditentukan tanda relatif kedua komponennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponennya pada satu titik, lalu tentukan arah putarnya, kemudian gambar beberapa lingkaran, misalnya F = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−2y, 2x⟩ berputar berlawanan arah jarum jam dengan besar 2r pada jarak r dari titik asal. Latihan: tentukan arah putar dan besar F = ⟨3y, −3x⟩ pada lingkaran r = 2. Kunci: berputar searah jarum jam dengan besar 3r = 3(2) = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan sirkular yang pusatnya bukan titik asal; contoh memakai pusat di titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pola berputar Bab 7 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan arah putar dari satu komponen saja, sehingga arahnya sering terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan medan radial dan sirkular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua pola, lalu memilih pola yang sesuai gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tegak lurus antar kedua pola</li>
    <li>Perbedaan pada hasil kali titik</li>
    <li>Contoh F = ⟨x, y⟩ dan G = ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial dan sirkular dengan pusat sama saling tegak lurus di setiap titik. Hasil kali titiknya nol sehingga keduanya mudah dibedakan lewat perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali titik kedua medan, lalu periksa nilainya nol, kemudian bandingkan gambarnya, misalnya F = ⟨x, y⟩ dan G = ⟨−y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨x, y⟩·⟨−y, x⟩ = −x y + x y = 0 di seluruh bidang. Latihan: periksa ketegaklurusan ⟨2x, 2y⟩ dengan ⟨−y, x⟩. Kunci: ⟨2x, 2y⟩·⟨−y, x⟩ = −2x y + 2x y = 0 di seluruh bidang, sehingga keduanya selalu tegak lurus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kombinasi linear dua pola; bentuk itu hanya disebut sebagai medan gabungan pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan C serta hasil kali titik Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua pola sejajar karena panjang panahnya sama pada satu lingkaran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pusat medan yang bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pusat medan yang bergeser, lalu menuliskan bentuk umumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran pusat pada komponen</li>
    <li>Bentuk (r − r₀)</li>
    <li>Contoh F = ⟨x − 2, y + 1⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan radial atau sirkular yang pusatnya bergeser ditulis dengan mengurangkan vektor pusatnya. Pola medannya tetap, hanya letak pusatnya yang berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan vektor pusatnya, lalu kurangkan dari vektor posisi, kemudian periksa arahnya di satu titik, misalnya F = ⟨x − 2, y + 1⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x − 2, y + 1⟩ berpusat di (2, −1). Latihan: tentukan pusat medan sirkular ⟨−(y − 3), x − 1⟩. Kunci: pusatnya di titik (1, 3) karena kedua komponen bernilai nol saat x = 1 dan y = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran yang disertai rotasi sumbu; contoh hanya memakai pergeseran tegak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pola medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda pada pergeseran, sehingga pusatnya bergeser ke arah yang berlawanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Medan dalam Fisika: Gaya dan Kecepatan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa hukum fisika lanjutan; yang dipakai hanya pemodelan medan dari data sederhana.</p>

<p><strong>Catatan:</strong> Bab ini memakai medan untuk menerangkan gaya kontak dan aliran kecepatan dalam konteks nyata.</p>

  <details>
  <summary><h3>A. Medan gravitasi sebagai medan radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan medan gravitasi, lalu memeriksa arahnya terhadap pusat massa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah menuju pusat massa</li>
    <li>Besar sebanding kebalikan kuadrat jarak</li>
    <li>Contoh dua massa titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan gravitasi di sekitar satu massa titik mengarah ke pusat massa itu dengan besar sebanding kebalikan kuadrat jaraknya. Bentuknya medan radial yang menuju pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan pusat massanya, lalu tuliskan arahnya, kemudian hitung besarnya pada satu jarak, misalnya dua massa titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jarak 2 dari pusat bermassa 8, besar medan gravitasi sebanding 8/4 = 2 satuan. Latihan: hitung perbandingan besar medan pada jarak 1 dan 3. Kunci: perbandingan besar pada r = 1 terhadap r = 3 adalah (1/1²) : (1/3²) = 9 : 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan gravitasi banyak massa secara rinci; penjumlahannya hanya disebut sebagai superposisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan radial Bab 13 dan hukum gravitasi Buku 14 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar medan gravitasi menjauhi pusat massa, padahal arahnya menuju pusat.</p>

  </details>

  <details>
  <summary><h3>B. Medan listrik dan prinsip superposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun medan listrik dua muatan, lalu menjumlahkannya secara vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah menjauhi muatan positif</li>
    <li>Superposisi dua medan</li>
    <li>Contoh dua muatan berlawanan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik dari muatan positif mengarah menjauhi muatan itu, sedangkan dari muatan negatif menuju muatan itu. Medan gabungan diperoleh dengan menjumlahkan vektor medan tiap muatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung medan tiap muatan pada titik yang ditinjau, lalu jumlahkan secara vektor, kemudian periksa arah gabungannya, misalnya dua muatan berlawanan tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik tengah dua muatan sama besar berlawanan tanda, kedua medan searah sehingga gabungannya berlipat dua. Latihan: tentukan arah gabungan bila kedua muatan positif. Kunci: kedua medan saling berlawanan arah dengan besar sama pada titik tengah, sehingga resultannya bernilai nol (⟨0, 0⟩).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial listrik; pembahasannya ada pada cabang Fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan medan Bab 9. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan besar medan tanpa memperhatikan arahnya, sehingga hasil gabungannya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Medan kecepatan pada aliran sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan aliran sederhana, lalu memeriksa pola garis alirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran seragam</li>
    <li>Aliran di antara dua plat</li>
    <li>Contoh aliran bergeser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran sederhana dimodelkan dengan medan kecepatan yang komponennya bergantung pada satu arah. Pola garis alirnya mengikuti bentuk komponen itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan komponen kecepatannya, lalu periksa ketergantungannya pada posisi, kemudian gambar garis alirnya, misalnya aliran di antara dua plat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran Poiseuille sederhana ⟨1 − y², 0⟩ di antara pelat y = −1 dan y = 1 bergerak paling cepat di tengah saluran (y = 0) dan diam di kedua dinding. Latihan: gambarkan garis alir aliran ⟨0, 1 − x²⟩ untuk −1 ≤ x ≤ 1. Kunci: garis-garis alirnya berupa garis lurus vertikal x = c yang mengarah ke atas dengan laju terbesar 1 di sumbu y (x = 0) dan melambat hingga nol di x = ±1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekentalan dan tekanan fluida; model dibatasi pada medan kecepatan yang diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan kecepatan Bab 6 dan garis alir Bab 7. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besar kecepatan tetap pada seluruh penampang aliran, padahal komponennya bergantung posisi.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi dimensi pada model medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan model medan, lalu menolak model yang satuannya tidak konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan tiap komponen</li>
    <li>Konsistensi dengan besaran fisis</li>
    <li>Contoh medan gaya dan medan kecepatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen medan harus memiliki satuan yang sama dengan besaran fisis yang diwakilinya. Model yang satuannya tidak konsisten tidak dapat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan besaran yang dimodelkan, lalu periksa satuan tiap komponennya, kemudian tolak model yang tidak sesuai, misalnya medan gaya dan medan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan gaya harus bersatuan newton pada ketiga komponennya, bukan campuran newton dan meter. Latihan: periksa satuan medan kecepatan ⟨2t, 0⟩. Kunci: komponen pertama 2t bersatuan m/s sehingga faktor 2 bersatuan m/s² (percepatan); komponen kedua 0 bersatuan m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas analisis dimensi lanjutan; pemeriksaan dibatasi pada kesamaan satuan komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan tafsir laju Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan pada komponen berbeda, sehingga modelnya tidak bermakna fisis.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: medan yang berubah terhadap waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan bergantung waktu, lalu menjelaskan mengapa di luar cakupan buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah t pada komponen medan</li>
    <li>Perbedaan dengan medan tunak</li>
    <li>Contoh medan ⟨t x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang komponennya memuat waktu berubah di setiap titik seiring waktu. Buku ini membahas medan tunak, sehingga medan bergantung waktu hanya dikenali bentuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah komponennya memuat t, lalu tentukan jenis medannya, kemudian catat batas cakupannya, misalnya ⟨t x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨t x, 0⟩ berubah besar dan arahnya seiring waktu meskipun titiknya tetap. Latihan: tentukan jenis medan ⟨x, t⟩. Kunci: medan non-otonom (bergantung waktu t) sekaligus medan kecepatan/gaya nonseragam yang komponen vertikalnya berubah seragam terhadap waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran tak tunak; bentuk itu hanya dikenali tanpa dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian penerapan medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus medan tunak pada medan bergantung waktu, sehingga hasilnya tidak berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Penulisan dan Pembacaan Medan Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada operator turunan medan; daftar itu ada pada Buku 23 Bab 15.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti tertukarnya komponen dan lupa peubah titik evaluasi.</p>

  <details>
  <summary><h3>A. Menukar komponen x dan y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali komponen yang tertukar, lalu memeriksanya dengan satu titik uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan komponen yang tetap</li>
    <li>Gejala arah yang terputar</li>
    <li>Contoh F = ⟨y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan menukar komponen membuat arah medan terputar sehingga tidak sesuai konteksnya. Pemeriksaan dengan satu titik uji memperlihatkan gejala itu dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung medan pada satu titik, lalu bandingkan arahnya dengan gambar atau konteks, kemudian tukar kembali komponennya bila perlu, misalnya F = ⟨y, x⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨y, x⟩ pada (2, 1) memberi ⟨1, 2⟩, sedangkan penulisan yang benar menurut konteks mungkin ⟨2, 1⟩. Latihan: periksa F = ⟨y, x⟩ pada (3, 0). Kunci: F(3, 0) = ⟨0, 3⟩ (mengarah ke atas sepanjang sumbu y positif, bukan ke kanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada komponen ketiga; kesalahan itu dibahas pada bagian berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen medan Bab 11 dan titik uji Bab 8. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar komponen lalu membetulkannya dengan membalik tanda, sehingga kesalahannya berlipat.</p>

  </details>

  <details>
  <summary><h3>B. Lupa mengevaluasi medan pada titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali medan yang tidak dievaluasi, lalu memperbaiki penulisannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan yang masih memuat peubah</li>
    <li>Hasil yang seharusnya berupa vektor tetap</li>
    <li>Contoh F(x, y) pada satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang dievaluasi pada satu titik harus menghasilkan vektor berkomponen bilangan. Bila hasilnya masih memuat peubah, evaluasinya belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan koordinat titiknya, lalu hitung tiap komponennya, kemudian periksa tidak ada peubah tersisa, misalnya F = ⟨x + y, x − y⟩ pada (2, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x + y, x − y⟩ pada (2, 3) bernilai ⟨5, −1⟩, bukan ⟨x + y, x − y⟩. Latihan: evaluasi medan itu pada (−1, 4). Kunci: F(−1, 4) = ⟨−1 + 4, −1 − 4⟩ = ⟨3, −5⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas evaluasi medan pada kurva; evaluasi di sini hanya pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Buku 15 Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan hanya satu peubah, sehingga komponen hasilnya masih memuat peubah lain.</p>

  </details>

  <details>
  <summary><h3>C. Menulis medan sebagai titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan medan dan titik, lalu memperbaiki penulisan yang tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ditulis (x, y, z)</li>
    <li>Medan ditulis ⟨P, Q, R⟩</li>
    <li>Contoh titik dan vektor medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik dan vektor memakai tanda kurung berbeda dalam naskah ini. Menuliskan medan dengan tanda titik membuat operasinya tidak dapat dibedakan dari titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda kurungnya, lalu tentukan objeknya, kemudian tuliskan ulang dengan tanda yang sesuai, misalnya titik dan vektor medan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 2, 3) berbeda dari medan ⟨1, 2, 3⟩ yang bernilai tetap di seluruh ruang. Latihan: perbaiki penulisan medan (x, 0, 0). Kunci: F(x, y, z) = ⟨x, 0, 0⟩ (memakai kurung siku vektor ⟨...⟩ dan mencantumkan argumen titik).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konvensi notasi cabang lain; notasi yang dipakai mengikuti panduan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan notasi vektor Bab 1. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan medan dengan tanda titik, sehingga hasil kali titik dan hasil kali vektor sulit dibedakan.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan daerah asal medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa daerah asal, lalu mengecualikan titik yang membuat komponen gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut yang tidak boleh nol</li>
    <li>Akar yang menuntut argumen tak negatif</li>
    <li>Contoh F = ⟨1/x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap medan memiliki daerah asal yang ditentukan oleh batasan komponennya. Titik yang membuat penyebut nol atau akar imajiner harus dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa penyebut dan akar pada tiap komponen, lalu tentukan titik yang dikecualikan, kemudian tuliskan daerah asalnya, misalnya F = ⟨1/x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨1/x, 0⟩ berdaerah asal seluruh bidang kecuali garis x = 0. Latihan: tentukan daerah asal F = ⟨√(x − 1), 0⟩. Kunci: {(x, y) ∈ ℝ² | x ≥ 1} (setengah bidang kanan termasuk garis x = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah asal yang berupa himpunan rumit; contoh dibatasi garis dan setengah bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab E Bab 11. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan terdefinisi di seluruh bidang meskipun ada penyebut yang lenyap.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kesalahan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan berganda, lalu memeriksa langkah satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan komponen dan tanda yang berlawanan</li>
    <li>Hasil yang tampak benar</li>
    <li>Contoh medan simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kesalahan dengan arah berlawanan dapat menghasilkan gambar yang tampak benar pada satu kuadran. Pemeriksaan tetap diperlukan pada kuadran lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponennya, lalu periksa tandanya, kemudian uji pada kuadran berbeda, misalnya medan simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menukar komponen lalu membalik satu tanda dapat memberi gambar benar di kuadran satu tetapi salah di kuadran tiga. Latihan: uji medan ⟨−y, x⟩ hasil perbaikan pada kuadran dua. Kunci: pada kuadran dua (x < 0, y > 0), −y < 0 dan x < 0 sehingga F(x, y) = ⟨−y, x⟩ mengarah ke kiri-bawah (kuadran tiga), konsisten dengan putaran berlawanan arah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan formal; pemeriksaan dilakukan dengan titik uji pada beberapa kuadran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penulisan benar dari satu kuadran saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Operasi Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa medan vektor pada latihan ini; medan dipakai pada Bab 17.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh operasi vektor dalam satu rangkaian latihan sebelum medan diperkenalkan penuh.</p>

  <details>
  <summary><h3>A. Latihan panjang, sudut, dan vektor satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan gabungan vektor, lalu memeriksa hasilnya dengan panjang yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan panjang dan sudut</li>
    <li>Vektor satuan dari kombinasi linear</li>
    <li>Contoh u = ⟨2, −1, 2⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan gabungan menuntut pemakaian berurutan operasi panjang, sudut, dan penormalan. Pemeriksaan dilakukan dengan panjang hasil yang sudah diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung panjangnya, lalu hitung sudutnya, kemudian normalkan hasilnya, misalnya u = ⟨2, −1, 2⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u = ⟨2, −1, 2⟩ berpanjang 3 sehingga vektor satuannya ⟨2/3, −1/3, 2/3⟩. Latihan: hitung sudut u dengan sumbu x. Kunci: cos θ = 2/3, sehingga θ = arccos(2/3) ≈ 48,19°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai vektor berdimensi lebih dari tiga; seluruh latihan dibatasi pada ruang tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 dan Bab 2 serta menjadi pemanasan Bab 17. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 (*Vectors*, *Dot Product*, *Cross Product*, *Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 (*Vectors in Three Dimensions* s.d. *Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalkan vektor setelah membulatkan komponennya, sehingga panjang hasilnya tidak tepat satu.</p>

  </details>

  <details>
  <summary><h3>B. Latihan hasil kali titik dan proyeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan proyeksi, lalu memeriksa hasilnya tegak lurus terhadap sisa vektornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi pada arah tertentu</li>
    <li>Sisa vektor yang tegak lurus proyeksi</li>
    <li>Contoh proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa vektor setelah dikurangi proyeksinya selalu tegak lurus terhadap arah proyeksi. Pemeriksaan itu menjadi cara cepat memastikan hasilnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung proyeksinya, lalu kurangkan dari vektor asal, kemudian periksa hasil kali titik sisanya dengan arah proyeksi, misalnya proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi ⟨1, 3, 2⟩ pada ⟨0, 1, 0⟩ adalah ⟨0, 3, 0⟩ dengan sisa ⟨1, 0, 2⟩ yang tegak lurus arahnya. Latihan: proyeksikan ⟨2, 2, 1⟩ pada ⟨1, 0, 0⟩. Kunci: proyeksi pada ⟨1, 0, 0⟩ adalah ⟨2, 0, 0⟩ dengan komponen sisa ⟨0, 2, 1⟩ yang tegak lurus ⟨1, 0, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas proyeksi pada bidang miring; proyeksi dibatasi pada satu arah vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 2 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 (*Vectors*, *Dot Product*, *Cross Product*, *Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 (*Vectors in Three Dimensions* s.d. *Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sisa vektor selalu tegak lurus tanpa memeriksa hasil kali titiknya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan hasil kali vektor dan luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan luas, lalu memeriksa hasilnya dengan rumus bangun datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas segitiga dari tiga titik</li>
    <li>Luas jajar genjang dari dua vektor</li>
    <li>Contoh segitiga (0, 0, 0), (2, 0, 0), (0, 3, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas segitiga dari tiga titik dihitung dari setengah panjang hasil kali vektor dua sisinya. Pemeriksaannya memakai rumus luas bangun datar biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bentuk dua vektor sisinya, lalu hitung hasil kali vektornya, kemudian ambil setengah panjangnya, misalnya segitiga pada bidang xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (0, 0, 0), (2, 0, 0), (0, 3, 0) berluas 3, sesuai rumus setengah alas kali tinggi. Latihan: hitung luas segitiga (2, 1, 0), (0, 3, 0), (0, 1, 2). Kunci: ⟨−2, 2, 0⟩ × ⟨−2, 0, 2⟩ = ⟨4, 4, 4⟩ berpanjang 4√3, sehingga luas segitiganya 2√3 ≈ 3,464.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas permukaan lengkung; latihan dibatasi bangun bersisi lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 3 dan Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 (*Vectors*, *Dot Product*, *Cross Product*, *Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 (*Vectors in Three Dimensions* s.d. *Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dua untuk luas segitiga, sehingga hasilnya dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Latihan garis dan bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan garis dan bidang, lalu memeriksa titik potongnya dengan substitusi balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis melalui dua titik</li>
    <li>Bidang melalui tiga titik</li>
    <li>Contoh titik tembus garis pada bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan garis dan bidang digabungkan dengan memeriksa titik tembusnya. Substitusi balik ke kedua persamaan memastikan titik itu benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun persamaan garisnya, lalu susun bidangnya, kemudian cari titik tembusnya dan periksa, misalnya garis melalui dua titik pada bidang x + y + z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis dari (0, 0, 1) ke (1, 0, 0) menembus bidang z = 0 di titik (1, 0, 0). Latihan: cari titik tembus garis (t, t, 1 − t) pada bidang z = 0. Kunci: z = 1 − t = 0 memberi t = 1, sehingga titik tembusnya (1, 1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jarak garis ke bidang; bentuk itu hanya dipakai sebagai pemeriksaan di latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 4 serta hasil Subbab C pada latihan proyeksi. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 (*Vectors*, *Dot Product*, *Cross Product*, *Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 (*Vectors in Three Dimensions* s.d. *Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik tembus hanya pada persamaan garis, sehingga kekeliruan pada bidangnya lolos.</p>

  </details>

  <details>
  <summary><h3>E. Laporan hasil latihan operasi vektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan latihan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vektor masukan, operasi, langkah, hasil, pemeriksaan</li>
    <li>Pemeriksaan pada tiap bagian</li>
    <li>Contoh laporan luas segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan memuat vektor masukan, operasi yang dipakai, langkah hitung, hasil, dan pemeriksaan. Kelima bagian itu diperiksa satu per satu sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan masukannya, lalu operasinya, kemudian langkah dan hasilnya, dan terakhir pemeriksaannya, misalnya laporan luas segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan luas segitiga memuat tiga titik, hasil kali vektor, panjangnya, hasil 3, dan pemeriksaan dengan rumus alas kali tinggi. Latihan: susun laporan untuk latihan proyeksi. Kunci: laporan memuat vektor u = ⟨2, 2, 1⟩, arah v = ⟨1, 0, 0⟩, proyeksi ⟨2, 0, 0⟩, sisa ⟨0, 2, 1⟩, dan uji ⟨2, 0, 0⟩·⟨0, 2, 1⟩ = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan vektor. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 (*Vectors*, *Dot Product*, *Cross Product*, *Lines and Planes*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 (*Vectors in Three Dimensions* s.d. *Equations of Lines and Planes in Space*).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir tanpa menyertakan pemeriksaan, sehingga kekeliruan tanda tidak terlihat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Medan Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa turunan medan dan tanpa integral medan; keduanya ada pada Buku 23 dan Buku 24.</p>

<p><strong>Catatan:</strong> Bab ini melatih menyusun, membaca, dan mengoperasikan medan dari berbagai bentuk persamaan.</p>

  <details>
  <summary><h3>A. Latihan mengevaluasi medan pada titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi medan pada beberapa titik, lalu menyusun tabel nilainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada kisi titik</li>
    <li>Tabel nilai dua komponen</li>
    <li>Contoh F = ⟨x − y, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi medan pada kisi titik menghasilkan tabel nilai yang menjadi dasar gambar medan. Tabel itu diperiksa dengan membandingkan dua titik yang simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kisi titiknya, lalu hitung komponennya, kemudian susun tabelnya, misalnya F = ⟨x − y, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨x − y, 2y⟩ pada (1, 1) bernilai ⟨0, 2⟩ dan pada (−1, −1) bernilai ⟨0, −2⟩. Latihan: lengkapi tabel pada (2, 0) dan (0, 2). Kunci: F(2, 0) = ⟨2, 0⟩ dan F(0, 2) = ⟨−2, 4⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan komponen trigonometri; latihan memakai komponen polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai komponen medan Bab 11 dan tabel nilai Bab 5. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi hanya komponen pertama, sehingga arah medannya tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menyusun medan dari gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan medan dari gambar, lalu mengujinya pada dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tanda dan besar komponen</li>
    <li>Penyusunan persamaan sederhana</li>
    <li>Contoh medan yang menjauhi titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyusunan persamaan dari gambar memerlukan pembacaan tanda dan besar relatif komponen. Persamaan yang diperoleh diuji pada dua titik dari kuadran berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca arah panahnya, lalu susun komponennya, kemudian uji pada titik kedua, misalnya medan yang menjauhi titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panah yang menjauhi titik asal dengan panjang dua kali jarak memberi F = ⟨2x, 2y⟩. Latihan: susun medan yang mengarah ke kanan dengan besar sama dengan kuadrat jarak vertikal dari sumbu x. Kunci: F(x, y) = ⟨y², 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan medan dengan banyak parameter; bentuk persamaan dibatasi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 8 dan Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun persamaan dari satu titik, sehingga tanda pada kuadran lain keliru.</p>

  </details>

  <details>
  <summary><h3>C. Latihan operasi aritmetika medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan operasi medan, lalu memeriksa hasilnya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan dan pengurangan medan</li>
    <li>Perkalian dengan fungsi skalar</li>
    <li>Contoh 2F − G</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi medan dijalankan komponen demi komponen lalu diperiksa pada satu titik. Pemeriksaan itu menangkap kesalahan komponen silang dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan tiap medan dengan skalarnya, lalu kurangkan komponennya, kemudian periksa pada satu titik, misalnya 2F − G untuk F = ⟨x, 0⟩ dan G = ⟨0, y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2F − G untuk F = ⟨x, 0⟩ dan G = ⟨0, y⟩ memberi ⟨2x, −y⟩ yang pada (1, 2) bernilai ⟨2, −2⟩. Latihan: hitung F + 3G pada titik yang sama. Kunci: F + 3G = ⟨x, 3y⟩; pada (1, 2) nilainya ⟨1, 6⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas operasi medan dengan medan sebagai pengali; perkalian dibatasi pada fungsi skalar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aritmetika medan Bab 9 dan hasil Subbab A pada evaluasi titik. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya satu komponen dengan skalar, sehingga medan hasilnya tidak sejajar aslinya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membedakan jenis medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jenis medan, lalu memberi alasan berdasarkan komponennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan seragam, radial, dan sirkular</li>
    <li>Penentuan pusat medan</li>
    <li>Contoh tiga medan berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini meminta penentuan jenis medan beserta alasannya. Alasan harus menyebut komponen atau pusat medan, bukan hanya nama polanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa keseragamannya, lalu tentukan pusatnya bila ada, kemudian namai jenisnya, misalnya tiga medan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨2, 0⟩ seragam, ⟨x, y⟩ radial berpusat di titik asal, dan ⟨−y, x⟩ sirkular berpusat di titik asal. Latihan: tentukan jenis medan ⟨y, 0⟩. Kunci: nonseragam dengan arah berbalik di sumbu x (mendatar ke kanan untuk y > 0, ke kiri untuk y < 0), bukan radial dan bukan sirkular.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan gabungan dua pola; bentuk itu hanya disebut pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai keseragaman Bab 10 serta pola medan Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai medan dari gambar panahnya tanpa memeriksa komponennya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan medan konservatif secara deskriptif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji calon medan gradien, lalu menyebutkan fungsi pembangkitnya bila ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian fungsi pembangkit</li>
    <li>Uji turunan silang sederhana</li>
    <li>Contoh F = ⟨2x, 2y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini mencari fungsi pembangkit medan gradien. Bila fungsi itu ditemukan, medan terbukti gradien; bila turunan silangnya tidak sama, medan bukan gradien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tebak fungsi pembangkitnya, lalu periksa gradiennya, kemudian bandingkan dengan medan yang diberikan, misalnya F = ⟨2x, 2y⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨2x, 2y⟩ dibangkitkan oleh f = x² + y² karena gradiennya sama. Latihan: periksa lalu cari pembangkit F = ⟨3x² + y, x − 2y⟩. Kunci: ∂P/∂y = 1 = ∂Q/∂x, sehingga F medan gradien dengan pembangkit f(x, y) = x³ + xy − y² + C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat daerah terhubung sederhana; uji dibatasi pada daerah tanpa lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan gradien Bab 12 dan hasil Subbab D. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan medan gradien hanya karena satu komponennya cocok.</p>

  </details>

  <details>
  <summary><h3>F. Laporan latihan medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan latihan medan, lalu melengkapi keempat bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan, operasi, hasil, pemeriksaan</li>
    <li>Pemeriksaan dengan titik uji</li>
    <li>Contoh laporan medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan medan memuat medan masukan, operasi yang dipakai, hasil, dan pemeriksaan. Keempat bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan medannya, lalu operasinya, kemudian hasil dan pemeriksaannya, misalnya laporan medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan medan radial memuat F = ⟨x, y⟩, operasi penormalan, hasil r̂, dan pemeriksaan panjang satu. Latihan: susun laporan untuk medan sirkular. Kunci: laporan memuat F = ⟨−y, x⟩, besar ‖F‖ = √(x² + y²) = r, vektor satuan θ̂ = ⟨−y/r, x/r⟩, dan uji ‖θ̂‖ = 1 serta ⟨x, y⟩·θ̂ = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada empat bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan medan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil operasi tanpa menyertakan titik uji pemeriksaannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tinjauan Terpadu Vektor dan Medan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa tambahan rumus baru; bab ini menata ulang bahan Bab 1 sampai Bab 15.</p>

<p><strong>Catatan:</strong> Bab ini merangkum operasi vektor dan gagasan medan dalam satu kerangka sebelum turunan medan.</p>

  <details>
  <summary><h3>A. Daftar operasi vektor dan hasilnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar operasi vektor, lalu mencocokkan setiap operasi dengan jenis hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi yang menghasilkan skalar</li>
    <li>Operasi yang menghasilkan vektor</li>
    <li>Contoh hasil kali titik dan vektor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi vektor dibedakan dari jenis hasilnya: hasil kali titik menghasilkan skalar, sedangkan hasil kali vektor menghasilkan vektor. Pencocokan itu mencegah kesalahan pada langkah berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftarkan operasinya, lalu tentukan jenis hasilnya, kemudian cocokkan dengan pemakaiannya, misalnya hasil kali titik dan vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali titik ⟨1, 2, 0⟩·⟨0, 1, 3⟩ = 2 berupa skalar, sedangkan hasil kali vektornya ⟨6, −3, 1⟩ berupa vektor. Latihan: tentukan jenis hasil penjumlahan dua vektor. Kunci: berupa vektor (penjumlahan dua vektor menghasilkan vektor berdimensi sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah operasi baru; daftar dibatasi pada operasi Bab 1 sampai Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 1 sampai Bab 3 dan menjadi dasar Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil kali titik menghasilkan vektor, sehingga langkah normalkannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Peta medan dan ciri pengenalannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta medan, lalu mengenali jenis medan dari komponennya dalam satu langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri medan seragam</li>
    <li>Ciri medan radial dan sirkular</li>
    <li>Contoh empat medan berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta medan memuat ciri pengenalan tiap jenis medan: komponen tetap untuk seragam, komponen sebanding posisi untuk radial, dan komponen silang untuk sirkular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa keseragamannya, lalu periksa pola komponennya, kemudian namai medannya, misalnya empat medan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨0, −4⟩ seragam, ⟨−x, −y⟩ radial menuju pusat, ⟨y, −x⟩ sirkular searah jarum jam, dan ⟨x, −y⟩ medan pelana nonseragam. Latihan: klasifikasikan medan ⟨0, x²⟩. Kunci: medan nonseragam searah sumbu y positif (kecuali nol di sumbu y) yang besarnya bergantung kuadrat jarak dari sumbu y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan yang merupakan gabungan dua pola; bentuk itu disebut pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 10 dan Bab 13 serta Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai medan hanya dari besarnya, padahal arahnya juga menentukan jenisnya.</p>

  </details>

  <details>
  <summary><h3>C. Kaitan vektor dengan gradien dan normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan gradien dengan normal, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien sebagai normal kurva aras</li>
    <li>Arah kenaikan terbesar</li>
    <li>Contoh f = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien berperan ganda: sebagai arah kenaikan terbesar dan sebagai normal kurva aras. Kedua peran itu dipakai bergantian sesuai kebutuhan soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu tentukan peran yang dipakai, kemudian susun jawabannya, misalnya f = x² + y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gradien f = x² y di (1, 2) adalah ⟨4, 1⟩, yang tegak lurus kurva aras x² y = 2 di titik itu. Latihan: tentukan normal kurva aras f = x² − y² di (3, 1). Kunci: ∇f(3, 1) = ⟨6, −2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan aras tiga dimensi; peran normal di sini dibatasi kurva aras bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 12 dan daftar operasi Subbab A. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gradien sebagai arah garis singgung, sehingga normalnya tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan yang paling sering muncul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kesalahan tersering, lalu menyebutkan cara menghindarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan komponen dan tanda</li>
    <li>Kesalahan daerah asal</li>
    <li>Contoh tiga kesalahan utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tersering pada operasi vektor dan medan adalah komponen tertukar, tanda terbalik, dan daerah asal yang diabaikan. Ketiganya dicegah dengan titik uji dan pemeriksaan satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponennya, lalu periksa tandanya, kemudian periksa daerah asalnya, misalnya tiga kesalahan utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menukar komponen medan ⟨y, x⟩ membuat arahnya terputar 90° pada sumbu koordinat. Latihan: tentukan daerah asal medan F = ⟨ln(x), 1/(y − 2)⟩ agar tidak salah menggambar. Kunci: syarat logaritma memberi x > 0 dan syarat penyebut taknol memberi y ≠ 2, sehingga daerah asalnya {(x, y) | x > 0, y ≠ 2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan pada operator turunan medan; daftarnya ada pada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan Subbab A sampai C. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hasil akhir saja tanpa memeriksa komponen dan daerah asalnya.</p>

  </details>

  <details>
  <summary><h3>E. Alur kerja empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai alur kerja empat langkah, lalu menerapkannya pada soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenali objek, pilih operasi, hitung, periksa</li>
    <li>Pemeriksaan pada langkah terakhir</li>
    <li>Contoh soal gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja empat langkah dimulai dari mengenali objek dan berakhir dengan pemeriksaan hasil. Urutan itu mencegah pengerjaan yang melompat ke perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali objeknya, lalu pilih operasinya, kemudian hitung, dan periksa hasilnya, misalnya soal gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal luas segitiga diselesaikan lewat empat langkah mulai dari objek tiga titik sampai pemeriksaan luasnya. Latihan: terapkan alur itu pada soal proyeksi. Kunci: (1) identifikasi u dan v, (2) hitung u·v dan ‖v‖², (3) bentuk proyeksi (u·v/‖v‖²)v, (4) periksa sisa u − proj_v(u) tegak lurus v.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alur kerja untuk turunan medan; alurnya sedikit berbeda pada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup tinjauan terpadu. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.2–§12.5 & §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §2.2–§2.5 & §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke perhitungan, sehingga operasi dan pemeriksaannya tidak pernah dipilih sadar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Jembatan ke Buku 23–25: Pertanyaan Lanjutan tentang Medan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perhitungan divergensi, curl, integral garis medan, dan potensial; bab ini hanya memetakan tempatnya.</p>

<p><strong>Catatan:</strong> Bab ini memetakan pertanyaan tersebar, putaran, dan potensi yang dijawab tiga buku berikutnya.</p>

  <details>
  <summary><h3>A. Pertanyaan tentang penyebaran: divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan penyebaran, lalu menyebutkan operator yang menjawabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang sumber dan serapan</li>
    <li>Operator divergensi sebagai jawaban</li>
    <li>Contoh medan yang menyebar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan penyebaran menanyakan apakah medan memancar keluar atau mengumpul di satu titik. Operator divergensi pada Buku 23 menjawab pertanyaan itu secara kuantitatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bayangkan aliran di sekitar satu titik, lalu tanyakan arah pancarannya, kemudian hubungkan dengan divergensi, misalnya medan radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan radial ⟨x, y⟩ memancar keluar sehingga divergensinya positif, yaitu 2. Latihan: tanyakan arah pancaran medan ⟨−x, −y⟩. Kunci: medan ⟨−x, −y⟩ mengarah masuk (konvergen) menuju titik asal sehingga divergensinya negatif (−2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung divergensi; perhitungannya ada pada Buku 23 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan radial Bab 13 dan menyiapkan Buku 23 Bab 2. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–§16.5 (*Vector Fields* s.d. *Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–§6.5 (*Vector Fields* s.d. *Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan yang mengarah keluar selalu berdivergensi positif di setiap titik, padahal nilainya dapat berubah.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan tentang putaran: curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan putaran, lalu menyebutkan operator yang menjawabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang pusaran lokal</li>
    <li>Operator curl sebagai jawaban</li>
    <li>Contoh medan berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan putaran menanyakan apakah medan memutar di sekitar satu titik. Operator curl pada Buku 23 menjawab pertanyaan itu beserta arah sumbu putarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bayangkan sebuah kincir kecil di satu titik, lalu tanyakan arah putarnya, kemudian hubungkan dengan curl, misalnya medan sirkular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan sirkular ⟨−y, x⟩ memutar berlawanan arah jarum jam sehingga curl-nya menunjuk sumbu z positif. Latihan: tanyakan arah putar medan ⟨y, −x⟩. Kunci: medan ⟨y, −x⟩ memutar searah jarum jam sehingga curl-nya menunjuk sumbu z negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung curl; perhitungannya ada pada Buku 23 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan sirkular Bab 13 dan menyiapkan Buku 23 Bab 6. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–§16.5 (*Vector Fields* s.d. *Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–§6.5 (*Vector Fields* s.d. *Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap medan yang panahnya melingkar selalu bercurl besar, padahal besarnya bergantung posisi.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan tentang akumulasi sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan akumulasi lintasan, lalu menyebutkan integral yang menjawabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akumulasi medan sepanjang kurva</li>
    <li>Integral garis medan sebagai jawaban</li>
    <li>Contoh kerja gaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan akumulasi menanyakan berapa banyak medan yang bekerja sepanjang satu lintasan. Integral garis medan pada Buku 24 menjawab pertanyaan itu, misalnya sebagai kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan lintasannya, lalu bayangkan medan yang bekerja di sepanjangnya, kemudian hubungkan dengan integral garis, misalnya kerja gaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerja gaya tetap ⟨2, 0⟩ sepanjang ruas dari (0, 0) ke (3, 0) bernilai 6. Latihan: tanyakan kerja gaya ⟨0, 1⟩ sepanjang ruas yang sama. Kunci: kerjanya nol karena gaya ⟨0, 1⟩ tegak lurus perpindahan ⟨3, 0⟩ sepanjang sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menilai integral garis; penilaiannya ada pada Buku 24 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan gaya Bab 6 dan menyiapkan Buku 24. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–§16.5 (*Vector Fields* s.d. *Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–§6.5 (*Vector Fields* s.d. *Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kerja sebagai hasil kali besar gaya dengan panjang lintasan meskipun arahnya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan tentang potensi: medan konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan pertanyaan potensi, lalu menyebutkan syarat yang menjawabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang kerja yang tidak bergantung lintasan</li>
    <li>Potensial skalar sebagai jawaban</li>
    <li>Contoh medan gradien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan potensi menanyakan apakah kerja medan hanya bergantung titik ujung. Jawabannya berupa potensial skalar yang dibahas pada Buku 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan kerja pada dua lintasan berbeda, lalu tanyakan kesamaannya, kemudian hubungkan dengan potensial, misalnya medan gradien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan gradien ⟨2x, 2y⟩ memberi kerja yang sama pada dua lintasan dengan ujung sama. Latihan: bandingkan kerja medan ⟨−y, x⟩ pada dua lintasan. Kunci: pada segmen lurus dari (0, 0) ke (1, 1) kerja ⟨−y, x⟩ bernilai 0, sedangkan sepanjang lintasan patah dari (0, 0) ke (1, 0) lalu ke (1, 1) bernilai 1; hasilnya bergantung lintasan sehingga bukan konservatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas potensial pada medan dengan titik singular; bentuknya ada pada Buku 25 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 12 dan menyiapkan Buku 25. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–§16.5 (*Vector Fields* s.d. *Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–§6.5 (*Vector Fields* s.d. *Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua medan memiliki potensial, sehingga kerja dianggap tidak bergantung lintasan.</p>

  </details>

  <details>
  <summary><h3>E. Peta tempat setiap pertanyaan dijawab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta tempat, lalu menempatkan pertanyaan pada buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta pertanyaan dan buku</li>
    <li>Penanda pertanyaan pada soal</li>
    <li>Contoh empat pertanyaan berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta tempat menghubungkan setiap pertanyaan dengan buku yang menjawabnya. Peta itu dipakai agar pembaca tidak mencari jawaban pada buku yang salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali pertanyaannya, lalu cocokkan dengan bukunya, kemudian buka bab yang sesuai, misalnya empat pertanyaan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan penyebaran dijawab Buku 23, putaran di Buku 23, akumulasi di Buku 24, dan potensi di Buku 25. Latihan: tempatkan pertanyaan tentang fluks. Kunci: pertanyaan fluks medan vektor menembus permukaan dijawab pada lanjutan seri setelah Buku 25, khususnya Buku 27–28 (integral permukaan, Teorema Stokes, dan Teorema Gauss/Divergensi).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi rinci setiap buku lanjutan; peta hanya menyebut letaknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian jembatan. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1–§16.5 (*Vector Fields* s.d. *Curl and Divergence*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1–§6.5 (*Vector Fields* s.d. *Divergence and Curl*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari jawaban pertanyaan putaran pada Buku 24, sehingga pembahasannya tidak sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Membaca dan Menyusun Medan dari Konteks Fisika</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada medan gaya dua dimensi dengan komponen polinomial; kerja pada lintasan hanya ditaksir, bukan diintegralkan.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyusunan medan dari data situasi fisik beserta verifikasi dimensinya. Spesifikasi kasus: satu medan gaya terdefinisi beserta lintasan, titik tegak lurus, dan hasil akhir yang diserahkan.</p>

  <details>
  <summary><h3>A. Membaca data kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca data kasus, lalu menuliskan besaran yang diketahui dan yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data titik, gaya, dan lintasan</li>
    <li>Pemisahan besaran diketahui dan dicari</li>
    <li>Contoh gaya pegas dua dimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data kasus memuat titik pengamatan, vektor gaya pada titik itu, dan lintasan yang ditempuh benda. Kedua kelompok besaran itu dipisahkan sebelum penyusunan medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat titik dan gayanya, lalu catat lintasannya, kemudian tandai besaran yang dicari, misalnya gaya pegas dua dimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kasus memuat gaya ⟨−4, 0⟩ pada titik (2, 0) dan gaya ⟨0, 0⟩ pada titik asal dengan lintasan sepanjang sumbu x. Latihan: catat besaran yang perlu dicari pada kasus itu. Kunci: besar dan posisi titik sampel gaya (⟨−4, 0⟩ di (2, 0), ⟨0, 0⟩ di (0, 0)), arah lintasan (sumbu x), serta nilai konstanta pegas k yang perlu diturunkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gerak benda setelah gaya bekerja; kasus dibatasi pada medannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai medan gaya Bab 6 dan garis lurus Bab 4. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur titik pengamatan dengan vektor gaya, sehingga data kasus tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model medan gaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun model medan, lalu memeriksanya pada titik data yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan komponen dengan data</li>
    <li>Pemilihan bentuk paling sederhana</li>
    <li>Contoh model pegas F = ⟨−k x, 0⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model medan disusun dengan mencocokkan komponennya pada titik data. Bentuk paling sederhana yang cocok pada seluruh data dipilih sebagai model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tebak bentuk komponennya, lalu cocokkan dengan data, kemudian sederhanakan modelnya, misalnya model pegas F = ⟨−k x, 0⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data gaya ⟨−4, 0⟩ pada x = 2 memberi k = 2 sehingga modelnya F = ⟨−2x, 0⟩. Latihan: tentukan k bila gaya pada x = 3 adalah −9. Kunci: −k(3) = −9 memberi k = 3, sehingga modelnya F = ⟨−3x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pencocokan dengan lebih dari tiga parameter; model dibatasi satu parameter.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan medan radial Bab 13. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model berparameter banyak sehingga data tidak cukup untuk menentukannya.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan titik tegak lurus gaya dan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tegak lurus, lalu menafsirkan kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat hasil kali titik nol</li>
    <li>Titik tempat kerja gaya lenyap</li>
    <li>Contoh gaya pegas pada sumbu y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya tegak lurus lintasan pada titik tempat hasil kali titiknya dengan arah lintasan bernilai nol. Di titik itu gaya tidak melakukan kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah lintasannya, lalu hitung hasil kali titiknya dengan gaya, kemudian cari titik yang membuatnya nol, misalnya gaya pegas pada sumbu y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gaya ⟨−2x, 0⟩ tegak lurus lintasan sepanjang sumbu y di setiap titiknya sehingga kerjanya nol. Latihan: cari titik tegak lurus gaya itu pada lintasan y = x. Kunci: arah lintasan y = x adalah ⟨1, 1⟩, sehingga ⟨−2x, 0⟩·⟨1, 1⟩ = −2x = 0 hanya di titik asal (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerja pada lintasan lengkung; kasus dibatasi lintasan lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji tegak lurus Bab 2 dan model Subbab B. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gaya tegak lurus selalu berarti gaya nol, padahal hasil kali titiknya saja yang nol.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi dimensi dan tanda model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi model, lalu menolak model yang satuannya tidak konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan parameter model</li>
    <li>Tanda gaya pemulih</li>
    <li>Contoh satuan k pada model pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi model memeriksa satuan parameter dan tanda gayanya. Gaya pemulih harus berlawanan arah perpindahan sehingga tandanya negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan parameternya, lalu periksa tanda gaya, kemudian bandingkan dengan data, misalnya satuan k pada model pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model F = ⟨−2x, 0⟩ dengan x dalam meter memberi k = 2 newton per meter bersatuan N/m. Latihan: periksa satuan parameter pada model F = ⟨−3x², 0⟩. Kunci: agar −3x² bersatuan newton (N) dengan x dalam meter (m), parameter 3 harus bersatuan N/m².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan mengikuti data kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan verifikasi dimensi Bab 14. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif pada gaya pemulih, sehingga arahnya berbalik.</p>

  </details>

  <details>
  <summary><h3>E. Laporan hasil kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan kasus, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data, model, titik tegak lurus, verifikasi, kesimpulan</li>
    <li>Pemeriksaan pada setiap bagian</li>
    <li>Contoh laporan model pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kasus memuat data, model medan, titik tegak lurus, verifikasi dimensi, dan kesimpulan. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan datanya, lalu modelnya, kemudian titik tegak lurusnya, verifikasinya, dan kesimpulannya, misalnya laporan model pegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan model pegas memuat data ⟨−4, 0⟩ pada x = 2, model ⟨−2x, 0⟩, titik tegak lurus pada sumbu y, dan verifikasi N/m. Latihan: susun laporan untuk model gaya berparameter tiga. Kunci: laporan memuat tiga data titik uji, sistem persamaan untuk tiga parameter model F, penentuan titik tegak lurus terhadap lintasan, dan pemeriksaan satuan tiap parameter.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus. Sumber: Stewart, Clegg, & Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 (*Vector Fields*). Pembanding: Strang & Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 (*Vector Fields*).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan model tanpa verifikasi satuan, sehingga parameter yang salah tetap lolos.</p>

  </details>

</details>
