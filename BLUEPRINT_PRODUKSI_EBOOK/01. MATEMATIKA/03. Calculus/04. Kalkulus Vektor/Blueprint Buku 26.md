<h1>Teorema Green dan Penerapannya</h1>

<p><strong>Catatan:</strong> Batas: teorema Green pada bidang: dua bentuk standar, gagasan bukti, syarat, rumus luas, sirkulasi dan fluks batas, serta wilayah berlubang; integral garisnya dibangun pada Buku 24, medan konservatifnya pada Buku 25, sedangkan teorema Stokes dan Gauss menjadi isi Buku 27 dan Buku 28.</p>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memperkenalkan teorema integral pertama pada kalkulus vektor. Rangkaiannya meliputi pengantar sirkulasi dan luas, dua bentuk standar teorema, gagasan bukti untuk wilayah sederhana, syarat kewajiban, rumus luas melalui integral garis, sirkulasi batas, bentuk fluks, parameterisasi tertutup, penilaian integral rumit, wilayah berlubang, aplikasi fluida, kesalahan umum, peta keputusan, latihan terpadu dan latihan luas, tinjauan curl-sirkulasi, persiapan teorema Stokes, verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit.</p>

<details>
<summary><h2>Bab 1: Pengantar Teorema Green dan Makna Sirkulasi-Luas</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian penuh; gagasan pembuktiannya dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan Teorema Green sebagai penghubung antara integral garis tertutup dan integral ganda di dalam wilayah.</p>

  <details>
  <summary><h3>A. Pernyataan teorema dalam satu kalimat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan teorema dan menyebutkan sisi yang dihubungkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral garis tertutup</li>
    <li>Integral ganda</li>
    <li>Wilayah lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menyatakan bahwa integral garis suatu medan sepanjang batas positif sebuah wilayah sama dengan integral ganda selisih turunan silangnya di dalam wilayah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Green menghubungkan sirkulasi pada batas positif C dengan integral ganda curl skalar di wilayah D:
  ∮₍C₎ P dx + Q dy = ∬₍D₎ (∂Q/∂x − ∂P/∂y) dA.</p>
  <ol>
    <li>Identifikasi wilayah D dan medan ⟨P,Q⟩.</li>
    <li>Tentukan batas positif C, yaitu batas yang berarah berlawanan dengan arah jarum jam.</li>
    <li>Hitung kedua sisi. Untuk medan ⟨−y,x⟩ pada cakram berjari-jari r, kedua sisi bernilai 2πr².</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan ⟨−y,x⟩ pada lingkaran satuan, P = −y dan Q = x. Integral garisnya bernilai 2π, sedangkan integral gandanya adalah 2 × π = 2π. Latihan: hitung kedua sisi untuk medan ⟨−y,x⟩ pada lingkaran berjari-jari 3. Jawaban: sisi integral garis dan sisi integral ganda masing-masing bernilai 2π(3²) = 18π.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dibahas batas sederhana berorientasi positif dan medan dengan turunan parsial kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konsep sirkulasi dari Buku 24 Bab 8 dan integral lipat dua dari Buku 19 Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4, Teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan Teorema Green dengan tanda negatif pada integran di sisi gandanya.</p>

  </details>

  <details>
  <summary><h3>B. Makna sirkulasi terhadap luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan teorema sebagai ukuran putaran menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi dan putaran</li>
    <li>Kontribusi lokal terhadap luas</li>
    <li>Medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menyatakan sirkulasi sepanjang batas sebagai penjumlahan putaran lokal di seluruh wilayah. Pada medan putar tegar, jumlah tersebut sebanding dengan luas wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung putaran lokal, jumlahkan nilainya pada wilayah dengan integral ganda, lalu bandingkan hasilnya dengan sirkulasi pada batas. Untuk medan ⟨−y,x⟩, putaran lokalnya adalah 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y,x⟩ memiliki putaran lokal 2. Pada lingkaran satuan yang luasnya π, sirkulasinya adalah 2 × π = 2π. Latihan: hitung sirkulasi medan yang sama pada persegi satuan [0,1] × [0,1]. Jawaban: luas persegi adalah 1, sehingga sirkulasinya 2 × 1 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tafsir fisis tidak dibahas terperinci; pembahasan terbatas pada konsep putaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan konsep sirkulasi dari Buku 24 Bab 8. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, pengantar Teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi hanya bergantung pada panjang batas, padahal dalam contoh ini sirkulasi diperoleh dengan menjumlahkan putaran lokal di seluruh luas wilayah.</p>

  </details>

  <details>
  <summary><h3>C. Wilayah yang memenuhi teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa kelayakan wilayah untuk Teorema Green.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tertutup dan terbatas</li>
    <li>Orientasi positif</li>
    <li>Cakram, setengah cakram, persegi panjang, segitiga, dan cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green berlaku pada wilayah tertutup dan terbatas yang batasnya terdiri atas sejumlah berhingga kurva halus sepotong-sepotong dan berorientasi positif. Batas halus sepotong-sepotong dapat memiliki berhingga titik sudut, seperti pada setengah cakram, persegi panjang, dan segitiga. Wilayah berlubang memiliki batas luar dan batas dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Green berlaku jika D tertutup dan terbatas, P dan Q memiliki turunan parsial kontinu pada D, serta ∂D berupa kurva tertutup yang halus sepotong-sepotong dengan orientasi positif. Untuk wilayah berlubang, ∂D mencakup batas luar dan semua batas lubang; batas luar berarah berlawanan dengan arah jarum jam, sedangkan batas lubang berarah searah jarum jam.</p>
  <ol>
    <li>Gambar D dan tandai semua komponen batasnya, termasuk batas setiap lubang.</li>
    <li>Periksa bahwa D tertutup dan terbatas, batasnya halus sepotong-sepotong, serta P, Q dan turunan parsial yang diperlukan kontinu pada D.</li>
    <li>Tetapkan arah positif. Batas luar cakram berarah berlawanan dengan arah jarum jam, sedangkan batas luar dan batas dalam cincin masing-masing berarah berlawanan dan searah dengan arah jarum jam. Setengah cakram juga memenuhi syarat jika seluruh batasnya, termasuk ruas diameternya, halus sepotong-sepotong.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah cakram berjari-jari 1 memiliki luas π/2. Untuk medan ⟨−y,x⟩, curl skalar bernilai 2, sehingga sirkulasi pada batas positifnya adalah 2 × (π/2) = π. Latihan: tentukan apakah persegi panjang [0,2] × [0,3] memenuhi syarat Teorema Green dan hitung sirkulasi medan ⟨−y,x⟩ pada batas positifnya. Jawaban: persegi panjang tersebut memenuhi syarat karena batasnya halus sepotong-sepotong dengan 4 titik sudut. Luasnya 6, sehingga sirkulasinya 2 × 6 = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibahas batas halus sepotong-sepotong dengan berhingga titik sudut, termasuk setengah cakram, persegi panjang, dan segitiga. Kurva fraktal dan batas dengan tak hingga titik sudut tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan konsep orientasi dari Buku 24 Bab 9. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sessions 64–67, <em>Notes: Green's Theorem</em>; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan orientasi searah jarum jam pada batas luar sehingga tanda hasil integral terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Kegunaan praktis teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih sisi Teorema Green yang lebih mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti integral garis atau integral ganda yang sulit</li>
    <li>Contoh pada lingkaran satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green dapat digunakan dua arah: mengganti integral garis yang sulit dengan integral ganda, atau mengganti integral ganda yang sulit dengan integral garis. Pemilihan arah bergantung pada bentuk wilayah dan medannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Green: ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA.</p>
  <ol>
    <li>Tulis integral garis dan integral gandanya, lalu periksa mana yang lebih mudah berdasarkan medan dan bentuk wilayah.</li>
    <li>Jika integral gandanya lebih mudah, hitung ∬D (∂Q/∂x − ∂P/∂y) dA. Jika integral garis lebih mudah, hitung ∮∂D P dx + Q dy.</li>
    <li>Pastikan orientasi batas positif dan syarat keberlakuan teorema terpenuhi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil F = ⟨P,Q⟩ = ⟨x⁴ − y, e^(y²) + 2x⟩ dan D berupa lingkaran satuan dengan batas positif C. Turunan silang selisihnya adalah Q_x − P_y = 2 − (−1) = 3. Karena luas lingkaran satuan adalah π, Teorema Green memberikan ∮C P dx + Q dy = ∬D 3 dA = 3π. Latihan: untuk medan ⟨−2y,3x⟩ pada lingkaran berjari-jari 2, gunakan Teorema Green untuk menghitung sirkulasi. Jawaban: curl skalar bernilai 3 − (−2) = 5 dan luas lingkaran adalah 4π, sehingga sirkulasinya 5 × 4π = 20π.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan sisi yang lebih mudah untuk wilayah berbentuk baku dengan batas yang memenuhi syarat Teorema Green.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan konsep pemilihan strategi integral dari Buku 24 Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4, Teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sisi yang lebih sulit dihitung karena tidak mempertimbangkan bentuk wilayah dan turunan medan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah yang batasnya berpotongan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali batas berpotongan sendiri dan memecahnya menjadi wilayah sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas berpotongan sendiri</li>
    <li>Pemecahan wilayah</li>
    <li>Kurva angka delapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu lintasan batas berpotongan sendiri, lintasan itu tidak langsung memenuhi bentuk batas sederhana yang digunakan dalam Teorema Green. Wilayah yang dibatasi dapat dipisah menjadi bagian-bagian sederhana, lalu teorema diterapkan pada setiap bagian dengan orientasi yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik potong, pisahkan wilayah menjadi bagian-bagian sederhana, tentukan orientasi positif untuk setiap bagian, lalu terapkan Teorema Green pada masing-masing bagian. Hasil integral tiap bagian kemudian dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan ⟨−y,x⟩, kurva angka delapan yang kontinu dan berorientasi sebagai satu lintasan dapat menelusuri satu lup secara positif dan lup lainnya secara negatif. Jika kedua lup berupa cakram satuan, kontribusi sirkulasinya adalah 2π − 2π = 0. Ini berbeda dari pemecahan wilayah menjadi dua kurva lingkaran yang masing-masing berorientasi positif: setiap lingkaran menyumbang 2π, sehingga jumlahnya 2π + 2π = 4π. Latihan: pecah dua cakram berjari-jari 1 yang bersinggungan di satu titik menjadi dua kurva berorientasi positif, lalu hitung jumlah sirkulasi medan ⟨−y,x⟩. Jawaban: setiap cakram menyumbang 2π, sehingga jumlahnya 2π + 2π = 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibahas pemecahan menjadi wilayah sederhana dengan berhingga titik potong; kasus dengan banyak titik potong tidak diulas terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, pengantar Teorema Green.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada lintasan yang berpotongan sendiri tanpa memisahkan wilayah dan memeriksa orientasi tiap bagian.</p>

  </details>

</details><details>
<summary><h2>Bab 2: Bentuk Standar Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan bentuk vektor; bentuk itu dibahas pada Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menguraikan dua bentuk utama teorema Green beserta kondisi orientasi dan penerapannya.</p>

  <details>
  <summary><h3>A. Bentuk sirkulasi ∮P dx + Q dy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk sirkulasi dan menerapkannya pada suatu medan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi P dx + Q dy</li>
    <li>Integran Q<sub>x</sub> − P<sub>y</sub></li>
    <li>Contoh medan ⟨−y, x⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk sirkulasi menyatakan bahwa integral garis P dx + Q dy sepanjang batas positif sama dengan integral ganda Q<sub>x</sub> − P<sub>y</sub> pada wilayah yang dibatasi. Urutan pengurangan tersebut merupakan bagian dari bentuk standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis medan sebagai F = ⟨P,Q⟩ dan pastikan batas C berorientasi positif, yaitu berlawanan arah jarum jam.</li>
    <li>Hitung turunannya, lalu bentuk selisih standar Q<sub>x</sub> − P<sub>y</sub>. Untuk F = ⟨−y,x⟩, diperoleh Q<sub>x</sub> − P<sub>y</sub> = 1 − (−1) = 2.</li>
    <li>Gunakan Teorema Green: ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (Q<sub>x</sub> − P<sub>y</sub>) dA. Untuk F = ⟨−y,x⟩, sirkulasi sama dengan 2 kali luas D. Untuk F = ⟨−2y,2x⟩, selisih turunannya adalah 4.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F = ⟨−y,x⟩ pada lingkaran satuan, Q<sub>x</sub> − P<sub>y</sub> = 2. Luas lingkaran satuan adalah π, sehingga sirkulasinya 2π. Jawaban: 2π.</p>
  <p>Latihan: Hitung sirkulasi F = ⟨−2y,2x⟩ pada lingkaran satuan yang berorientasi positif. Jawaban: Q<sub>x</sub> − P<sub>y</sub> = 4, sehingga sirkulasinya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mencakup bentuk sirkulasi untuk medan ruang; bentuk tersebut dibahas dalam Teorema Stokes.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Teorema Green pada Bab 1 dan turunan parsial pada Buku 23 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4, bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan menjadi P<sub>y</sub> − Q<sub>x</sub> sehingga tanda hasilnya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk fluks ∮P dy − Q dx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk fluks dan membedakannya dari bentuk sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi P dy − Q dx</li>
    <li>Integran P<sub>x</sub> + Q<sub>y</sub></li>
    <li>Contoh medan radial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk fluks menyatakan bahwa integral garis komponen normal yang mengarah ke luar sepanjang batas sama dengan integral ganda divergensi pada wilayah di dalamnya. Integrannya berupa jumlah turunan, bukan selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan F = ⟨P,Q⟩ dan batas positif C, persamaannya adalah ∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub> (P<sub>x</sub> + Q<sub>y</sub>) dA. Prosedurnya:</p>
  <ol>
    <li>Nyatakan medan sebagai F = ⟨P,Q⟩ dan pastikan C berorientasi positif, yaitu berlawanan arah jarum jam.</li>
    <li>Hitung divergensi medan bidang dengan menjumlahkan turunan komponennya: P<sub>x</sub> + Q<sub>y</sub>.</li>
    <li>Integralkan hasil tersebut pada wilayah D menggunakan persamaan ∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub> (P<sub>x</sub> + Q<sub>y</sub>) dA.</li>
    <li>Untuk medan radial F = ⟨x,y⟩ pada lingkaran satuan, P<sub>x</sub> + Q<sub>y</sub> = 1 + 1 = 2, sehingga fluksnya adalah 2π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F = ⟨x,y⟩ pada lingkaran satuan, divergensinya 2. Luas lingkaran satuan adalah π, sehingga fluks keluar sama dengan 2π. Jawaban: 2π.</p>
  <p>Latihan: Hitung fluks keluar F = ⟨2x,2y⟩ pada lingkaran satuan. Jawaban: Divergensinya 4, sehingga fluksnya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mencakup bentuk fluks pada permukaan ruang; bentuk tersebut dibahas dalam Teorema Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan konsep divergensi pada Buku 23 Bab 2. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, dua bentuk teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih turunan pada bentuk fluks, padahal integrannya adalah jumlah turunan.</p>

  </details>

  <details>
  <summary><h3>C. Orientasi batas pada kedua bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orientasi dan menyesuaikan tanda hasil perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah berlawanan jarum jam pada batas luar</li>
    <li>Normal luar pada bentuk fluks</li>
    <li>Contoh dua orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk teorema menggunakan orientasi positif, yaitu arah berlawanan arah jarum jam pada batas luar. Pada bentuk fluks, orientasi tersebut berkaitan dengan normal yang mengarah ke luar wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orientasi positif terlebih dahulu, periksa arah yang digunakan dalam soal, lalu sesuaikan tanda. Jika arah lintasan dibalik, nilai integral garis berubah tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F = ⟨−y,x⟩ pada lingkaran satuan, sirkulasi dengan orientasi positif adalah 2π. Jika lintasan ditempuh searah jarum jam, sirkulasinya menjadi −2π. Jawaban: −2π.</p>
  <p>Latihan: Untuk F = ⟨x,y⟩ pada lingkaran satuan, fluks keluar dengan orientasi positif adalah 2π. Berapakah nilai integral fluks jika arah lintasan dibalik? Jawaban: −2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mencakup orientasi pada wilayah berlubang; materi tersebut dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan B serta materi orientasi pada Buku 24 Bab 9. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sesi 64–67, <em>Notes: Forms of Green's Theorem</em>; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage Learning (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar orientasi batas dalam dan batas luar pada wilayah berlubang.</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian kedua bentuk pada satu soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua bentuk dan menjelaskan bahwa keduanya mengukur besaran yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan integran</li>
    <li>Kesesuaian hasil pada medan khusus</li>
    <li>Contoh medan ⟨x,y⟩</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk teorema menghitung besaran yang berbeda pada soal yang sama, yaitu sirkulasi dan fluks. Nilai keduanya dapat sama hanya pada medan khusus yang memenuhi kondisi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨P,Q⟩, sirkulasi ialah ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA, sedangkan fluks ke luar ialah ∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub> (∂P/∂x + ∂Q/∂y) dA. Keduanya mengukur besaran yang berbeda.</p>
  <ol>
    <li>Identifikasi P, Q, wilayah D, dan orientasi positif batas C.</li>
    <li>Hitung sirkulasi menggunakan ∂Q/∂x − ∂P/∂y dan fluks menggunakan ∂P/∂x + ∂Q/∂y.</li>
    <li>Bandingkan hasilnya sebagai sirkulasi dan fluks. Untuk F = ⟨x,y⟩ pada lingkaran satuan, sirkulasi adalah 0 dan fluksnya 2π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F = ⟨x,y⟩ pada lingkaran satuan, Q<sub>x</sub> − P<sub>y</sub> = 0, sehingga sirkulasinya 0. Sementara itu, P<sub>x</sub> + Q<sub>y</sub> = 2, sehingga fluksnya 2π. Jawaban: sirkulasi 0 dan fluks 2π.</p>
  <p>Latihan: Hitung sirkulasi dan fluks F = ⟨−y,x⟩ pada lingkaran satuan. Jawaban: Sirkulasinya 2π karena Q<sub>x</sub> − P<sub>y</sub> = 2; fluksnya 0 karena P<sub>x</sub> + Q<sub>y</sub> = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mencakup klasifikasi semua medan yang menghasilkan nilai sirkulasi dan fluks yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan B serta Subbab C Bab 7. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4, bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua bentuk selalu menghasilkan nilai yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bentuk yang salah dipakai pada medan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas keberlakuan Teorema Green dan memilih teorema yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan bentuk bidang</li>
    <li>Pengalihan ke Teorema Stokes</li>
    <li>Contoh medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green berlaku untuk medan dan wilayah pada bidang, sehingga bentuk standarnya tidak dapat diterapkan langsung pada medan ruang. Soal semacam itu dapat dialihkan ke Teorema Stokes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Green berlaku untuk medan bidang F = ⟨P,Q⟩ dan wilayah bidang D: ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Untuk medan ruang, gunakan Teorema Stokes: ∮<sub>C</sub> F·dr = ∬<sub>S</sub> (∇×F)·n dS.</p>
  <ol>
    <li>Periksa apakah medan dan kurva berada pada bidang atau di ruang.</li>
    <li>Gunakan Teorema Green untuk medan bidang atau Teorema Stokes untuk kurva ruang yang membatasi permukaan S.</li>
    <li>Tentukan permukaan dan orientasi normal n yang konsisten dengan arah C, lalu hitung integral yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gunakan F = ⟨z,x,y⟩ dan segitiga dengan titik sudut (0,0,0), (1,0,0), dan (0,1,0), dengan arah batas berlawanan arah jarum jam dilihat dari arah sumbu z positif. Teorema Green tidak dapat langsung digunakan pada medan ruang. Dengan Teorema Stokes, ∇×F = ⟨1,1,1⟩. Fluks curl melalui segitiga tersebut adalah luas segitiga, yaitu 1/2. Jawaban: integral garisnya 1/2.</p>
  <p>Latihan: Untuk F = ⟨yz,xz,xy⟩ dan segitiga dengan titik sudut (0,0,0), (1,0,0), dan (0,1,0), teorema mana yang digunakan dan berapakah integral garis pada batasnya? Jawaban: Gunakan Teorema Stokes karena medan berada di ruang. Curl F = ⟨0,0,0⟩, sehingga integral garisnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak menguraikan pernyataan lengkap Teorema Stokes; materi tersebut dibahas pada Buku 27 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A sampai D dan menutup rangkaian bentuk standar. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, dua bentuk teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan bentuk Green pada medan ruang dan mengabaikan komponen ketiga.</p>

  </details>

</details><details>
<summary><h2>Bab 3: Gagasan Bukti dan Pemecahan Wilayah Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Kerangka bukti Teorema Green untuk wilayah tipe I dan II serta penggabungan hasil, bukan bukti formal lengkap.</p>
<p><strong>Catatan:</strong> Intuisi bukti dibangun melalui batas integrasi, orientasi, dan pembatalan integral pada batas bersama.</p>

<details>
<summary><h3>A. Wilayah tipe I dan tipe II</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali tipe wilayah dan memilih batas yang memudahkan integrasi.</p>
<h4>Poin bahasan</h4>
<p>Tipe I memakai batas y sebagai fungsi x, tipe II batas x sebagai fungsi y; setengah cakram dapat ditulis dengan keduanya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tipe I ialah D = {(x,y): a ≤ x ≤ b, g₁(x) ≤ y ≤ g₂(x)} dengan irisan tegak, sedangkan tipe II ialah D = {(x,y): c ≤ y ≤ d, h₁(y) ≤ x ≤ h₂(y)} dengan irisan mendatar; wilayah yang sama dapat memiliki kedua bentuk dan pilihan bentuk bertujuan memudahkan integrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Luas tipe I: A(D) = ∫ₐᵇ [g₂(x) − g₁(x)] dx; luas tipe II: A(D) = ∫𝑐ᵈ [h₂(y) − h₁(y)] dy.</p>
<ol>
<li>Tetapkan rentang variabel luar, misalnya a ≤ x ≤ b untuk irisan tegak.</li>
<li>Tentukan batas bawah dan atas tiap irisan: g₁(x) ≤ y ≤ g₂(x).</li>
<li>Jika irisan mendatar lebih sederhana, gunakan c ≤ y ≤ d dan h₁(y) ≤ x ≤ h₂(y), lalu integralkan panjang irisan yang tidak negatif.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: setengah cakram atas x² + y² ≤ 4, y ≥ 0, bertipe I dengan −2 ≤ x ≤ 2 dan 0 ≤ y ≤ √(4 − x²), sehingga luasnya ∫₋₂² √(4 − x²) dx = 2π; sebagai tipe II, 0 ≤ y ≤ 2 dan −√(4 − y²) ≤ x ≤ √(4 − y²). Latihan: tulis wilayah di bawah y = 3 − x dan di atas sumbu x, 0 ≤ x ≤ 3, sebagai tipe I dan hitung luas. Jawaban: D = {(x,y): 0 ≤ x ≤ 3, 0 ≤ y ≤ 3 − x}; luas = ∫₀³ (3 − x) dx = 9/2.</p>
<h4>Batas Cakupan</h4>
<p>Irisan tegak atau mendatar yang terputus mengharuskan wilayah dipecah.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan integral lipat dua Buku 19 Bab 3 dan notasi wilayah Subbab A Bab 1, serta mendukung kerangka bukti Subbab B; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap semua wilayah bertipe I atau menetapkan batas tanpa memeriksa rentang variabel luar, dan pecah wilayah jika irisannya berubah bentuk.</p>
</details>

<details>
<summary><h3>B. Bukti untuk satu suku bentuk sirkulasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kerangka bukti tiap suku integral garis melalui teorema dasar kalkulus dan turunan parsial.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan P dx dan Q dy, teorema dasar kalkulus pada batas, pemilihan tipe wilayah, dan contoh persegi panjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk sirkulasi pada batas tertutup ialah ∮∂D P dx + Q dy; tinjau tiap suku terpisah, gunakan tipe I untuk Q dy dan tipe II untuk P dx, lalu terapkan teorema dasar kalkulus ketika turunan parsial P dan Q kontinu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tipe I, ∫ₐᵇ ∫g₁(x)^g₂(x) ∂Q/∂y dy dx = ∫ₐᵇ [Q(x,g₂(x)) − Q(x,g₁(x))] dx, sesuai dengan kontribusi Q dy pada batas.</p>
<ol>
<li>Pisahkan ∮∂D P dx + Q dy dan pilih batas sesuai tiap suku.</li>
<li>Untuk Q dy, tulis tipe I dengan g₁(x) ≤ y ≤ g₂(x), lalu integralkan ∂Q/∂y terhadap y.</li>
<li>Gunakan teorema dasar kalkulus untuk memperoleh selisih Q di batas; untuk P dx, gunakan tipe II dan cocokkan selisih P dengan arah batas.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Q(x,y) = xy pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1; integral ganda ∂Q/∂y ialah ∫₀² ∫₀¹ x dy dx = ∫₀² x dx = 2, sama dengan ∫₀² [Q(x,1) − Q(x,0)] dx = ∫₀² x dx = 2. Latihan: untuk P(x,y) = x² pada persegi panjang yang sama, hitung integral ganda ∂P/∂x. Jawaban: ∂P/∂x = 2x, sehingga ∫₀¹ ∫₀² 2x dx dy = ∫₀¹ 4 dy = 4.</p>
<h4>Batas Cakupan</h4>
<p>Kerangka ini bukan bukti formal semua batas; kehalusan batas dan syarat fungsi dianggap memadai.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan klasifikasi Subbab A dan teorema dasar kalkulus Buku 10 Bab 5; pemisahan suku menunjukkan kemunculan turunan ∂Q/∂x dan ∂P/∂y dalam Teorema Green; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai tipe I untuk semua suku tanpa memeriksa irisan atau membalik urutan pengurangan batas, dan ikuti urutan teorema dasar kalkulus.</p>
</details>

<details>
<summary><h3>C. Penggabungan wilayah menjadi satu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecah wilayah, menjumlahkan hasil, dan menunjukkan pembatalan integral pada batas bersama.</p>
<h4>Poin bahasan</h4>
<p>Pemecahan wilayah sederhana, penjumlahan integral, pembatalan batas bersama, dan persegi panjang yang dibagi dua.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika D = D₁ ∪ D₂ dan bagian dalamnya tak beririsan, ∬D f dA = ∬D₁ f dA + ∬D₂ f dA; batas bersama muncul dengan arah berlawanan sehingga integral garisnya saling meniadakan dan tersisa batas luar D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk medan (P,Q), ∮∂D₁(P dx + Q dy) + ∮∂D₂(P dx + Q dy) = ∮∂D(P dx + Q dy); pada ruas bersama C, ∫C(P dx + Q dy) + ∫−C(P dx + Q dy) = 0.</p>
<ol>
<li>Pilih garis pemisah agar D₁ dan D₂ menutupi D tanpa celah atau tumpang tindih bagian dalam.</li>
<li>Orientasikan tiap batas positif, dengan wilayah di kiri lintasan.</li>
<li>Jumlahkan integral batas; pasangkan C dengan −C pada ruas bersama dan pertahankan batas luar.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: D = [0,2] × [0,1] dibagi oleh x = 1 menjadi D₁ dan D₂; untuk P = 0, Q = x, integral batas D₁ dan D₂ masing-masing 1, sisi bersama x = 1 menyumbang 1 dan −1, dan jumlahnya 2, sama dengan integral batas luar D. Latihan: [0,3] × [0,2] dibagi oleh y = 1; jika integral batas luar bagian pertama 5 dan bagian kedua 7, sementara sisi bersama menyumbang 3 dan −3, tentukan jumlahnya. Jawaban: 5 + 7 + 3 − 3 = 12; kontribusi bersama saling meniadakan.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai dua bagian; prinsip berlaku untuk banyak bagian dengan sisi pemisah berarah berlawanan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan kerangka Subbab B dengan sifat aditif integral lipat dua dan integral garis untuk memperluas hasil wilayah sederhana ke wilayah gabungan; sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Notes: Proving Green's Theorem</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em>, edisi ke-14, Pearson (2018), §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memberi arah sama pada batas bersama karena tiap bagian berorientasi positif dan sisi tersebut ditempuh berlawanan arah.</p>
</details>

<details>
<summary><h3>D. Mengapa orientasi positif muncul</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tanda integral batas dan orientasi positif melalui selisih nilai fungsi di tepi wilayah.</p>
<h4>Poin bahasan</h4>
<p>Arah batas atas dan bawah tipe I, perubahan tanda saat arah berbalik, orientasi positif, dan sisi persegi panjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Orientasi positif membuat wilayah berada di kiri lintasan; untuk tipe I, D = {(x,y): a ≤ x ≤ b, g₁(x) ≤ y ≤ g₂(x)}, batas bawah y = g₁(x) ditempuh dari a ke b dan batas atas y = g₂(x) ditempuh dari b ke a, sehingga batas luar berorientasi berlawanan arah jarum jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontribusi batas bawah dan atas untuk P dx ialah ∫ₐᵇ P(x,g₁(x)) dx − ∫ₐᵇ P(x,g₂(x)) dx; arah sisi kanan dan kiri memberi selisih sepadan untuk Q dy.</p>
<ol>
<li>Tetapkan batas bawah y = g₁(x) dan batas atas y = g₂(x), dengan a ≤ x ≤ b.</li>
<li>Ikuti orientasi positif: batas bawah dari kiri ke kanan dan batas atas dari kanan ke kiri.</li>
<li>Ubah lintasan balik batas atas menjadi −∫ₐᵇ P(x,g₂(x)) dx dan periksa sisi lain dengan aturan wilayah di kiri lintasan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 1, ambil P(x,y) = y; batas atas menyumbang −∫₀² 1 dx = −2, sedangkan batas bawah menyumbang ∫₀² 0 dx = 0, sehingga totalnya −2. Latihan: untuk Q(x,y) = x pada sisi kanan x = 2, ditempuh dari y = 0 ke 1, hitung kontribusinya. Jawaban: dx = 0, dy bergerak naik, sehingga ∫₀¹ 2 dy = 2.</p>
<h4>Batas Cakupan</h4>
<p>Orientasi wilayah berlubang tidak dibahas; batas dalam mengarahkan wilayah ke kiri, berlawanan dengan batas luar.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan tanda arah pada kerangka Subbab B dan pembatalan batas bersama Subbab C, serta konvensi integral garis dan teorema integral lain; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menempuh batas atas ke kanan atau batas bawah ke kiri; tetapkan arah batas bawah dari a ke b dan batas atas dari b ke a, lalu gunakan tanda integral secara konsisten.</p>
</details>

<details>
<summary><h3>E. Kasus batas: wilayah yang menuntut pemecahan lebih halus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali wilayah yang perlu dipecah dan memastikan batas internal hilang dari hasil akhir.</p>
<h4>Poin bahasan</h4>
<p>Wilayah berlubang atau berlekuk, pemecahan sederhana, pembatalan garis pemisah, dan wilayah berbentuk huruf U.</p>
<h4>Definisi &amp; notasi</h4>
<p>Wilayah berlubang atau berlekuk mungkin tak dapat ditulis sebagai satu tipe I atau II dengan satu pasang batas, sehingga pecah menjadi D₁, …, Dₖ, terapkan Teorema Green pada tiap bagian, lalu jumlahkan; sisi pemisah internal saling meniadakan, sedangkan batas lubang tetap bagian batas wilayah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika tiap bagian memenuhi syarat Teorema Green, ∑ᵢ ∮∂Dᵢ (P dx + Q dy) = ∑ᵢ ∬Dᵢ (∂Q/∂x − ∂P/∂y) dA; untuk sisi pemisah C, ∫C(P dx + Q dy) + ∫−C(P dx + Q dy) = 0.</p>
<ol>
<li>Gambar batas dan tandai lekukan, lubang, serta irisan yang tak terhubung.</li>
<li>Pilih pemisah yang menghasilkan bagian sederhana dan menutupi wilayah tepat satu kali.</li>
<li>Terapkan Teorema Green dengan orientasi positif, jumlahkan hasil, lalu hapus pasangan sisi pemisah berarah berlawanan dan pertahankan batas luar serta batas lubang.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: wilayah U dibagi menjadi batang kiri, batang kanan, dan penghubung bawah; untuk P = 0, Q = x, berlaku ∂Q/∂x − ∂P/∂y = 1, sehingga integral garis batas positif sama dengan luas, yaitu 3 + 3 + 2 = 8 untuk dua batang 1 × 3 dan penghubung bawah 2 × 1 yang belum terhitung. Latihan: wilayah dibagi menjadi tiga bagian sederhana dengan luas 2, 4, dan 5; untuk medan yang sama, tentukan jumlah integral garis batas positif setelah sisi pemisah dibatalkan. Jawaban: ∂Q/∂x − ∂P/∂y = 1, maka integralnya sama dengan luas total, 2 + 4 + 5 = 11.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi jumlah bagian tidak dibahas; batas sangat tidak teratur perlu diperiksa kehalusan dan keterhubungannya.</p>
<h4>Keterkaitan</h4>
<p>Merangkum klasifikasi Subbab A, kerangka bukti Subbab B, pembatalan Subbab C, dan orientasi Subbab D untuk memperluas hasil ke wilayah gabungan yang memenuhi syarat; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menerapkan bukti wilayah sederhana pada wilayah berlubang tanpa memperhitungkan batas dalam atau menghapus batas lubang sebagai pemisah internal; periksa peran dan arah tiap komponen batas.</p>
</details>
</details><details>
<summary><h2>Bab 4: Syarat Kewajiban: Kontinuitas Medan dan Wilayah Tanpa Lubang</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian syarat; syarat dipakai sebagai daftar periksa sebelum teorema diterapkan.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat kontinuitas komponen medan dan kepatuhan wilayah agar teorema berlaku.</p>

  <details>
  <summary><h3>A. Kontinuitas komponen pada wilayah tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat kontinuitas dan menolak pemakaian teorema jika syarat tersebut gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen kontinu pada wilayah dan batas</li>
    <li>Turunan parsial yang kontinu</li>
    <li>Medan yang singular di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green mensyaratkan komponen medan dan turunan parsial yang digunakan kontinu pada wilayah tertutup beserta batasnya. Jika syarat gagal di satu titik wilayah, hasil teorema tidak dapat dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan <strong>F</strong> = ⟨P,Q⟩, pemeriksaan turunan mencakup ∂P/∂y dan ∂Q/∂x. Contohnya, medan <strong>F</strong> = ⟨−y/(x²+y²), x/(x²+y²)⟩ tidak terdefinisi di (0,0).</p>
  <ol>
    <li>Tentukan wilayah D dan batas ∂D yang harus diperiksa.</li>
    <li>Periksa P, Q, ∂P/∂y, dan ∂Q/∂x. Untuk medan tersebut, penyebut x²+y² bernilai 0 di (0,0), sehingga medan tidak kontinu di sana.</li>
    <li>Jika D adalah cakram satuan, titik (0,0) termasuk D; karena itu, jangan terapkan Teorema Green pada seluruh cakram.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada D = {(x,y): x²+y² ≤ 1}, medan ⟨−y/(x²+y²), x/(x²+y²)⟩ gagal memenuhi syarat karena tidak terdefinisi di pusat. Latihan: apakah medan ⟨x/(x²+y²), y/(x²+y²)⟩ memenuhi syarat pada cakram satuan? Jawaban: tidak, sebab penyebutnya nol di (0,0), yang termasuk wilayah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar pada singularitas; medan hanya dapat dipakai pada wilayah yang menghindari titik singularnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan konsep kontinuitas. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema meskipun medan tidak terdefinisi di dalam wilayah.</p>

  </details>

  <details>
  <summary><h3>B. Wilayah tanpa lubang dan batas tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas wilayah dan menentukan jumlah komponen batas yang harus dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tunggal pada wilayah tanpa lubang</li>
    <li>Batas ganda pada wilayah berlubang</li>
    <li>Contoh cakram dan cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah tanpa lubang, seperti cakram, memiliki satu komponen batas. Wilayah berlubang, seperti cincin, memiliki batas luar dan batas dalam; keduanya harus disertakan dalam integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan ⟨P,Q⟩, Teorema Green menyatakan ∮<sub>C</sub>P dx + Q dy = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y)dA. Orientasi positif membuat wilayah tetap berada di sebelah kiri saat batas dilalui.</p>
  <ol>
    <li>Gambarkan D dan tandai setiap komponen batas. Cakram berjari-jari 2 memiliki satu komponen batas; cincin berjari-jari luar 2 dan dalam 1 memiliki dua.</li>
    <li>Untuk cakram, telusuri batas luar berlawanan arah jarum jam; untuk cincin, telusuri batas dalam searah jarum jam.</li>
    <li>Hitung integral pada setiap komponen lalu jumlahkan. Pada medan ⟨−y,x⟩, rotasi ∂Q/∂x − ∂P/∂y = 1 − (−1) = 2.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cincin 1 ≤ x²+y² ≤ 4 dan medan ⟨−y,x⟩, integral Green ialah 2 kali luas cincin, yaitu 2π(2²−1²)=6π. Latihan: berapa komponen batas cakram berjari-jari 3 dan nilai integral medan ⟨−y,x⟩ di dalamnya? Jawaban: satu komponen batas dan integralnya 2π(3²)=18π.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan batas wilayah berlubang; penanganan lengkapnya dibahas pada bab tentang wilayah berlubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konsep wilayah dan orientasi dari Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya batas luar pada wilayah berlubang atau mengarahkan batas dalam secara keliru.</p>

  </details>

  <details>
  <summary><h3>C. Batas yang halus sepotong-sepotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kehalusan batas dan memecahnya pada titik sudut sebelum menghitung integral garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas halus sepotong-sepotong</li>
    <li>Titik sudut pada batas</li>
    <li>Contoh persegi dan segitiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas halus sepotong-sepotong terdiri atas sejumlah hingga kurva halus yang tersambung. Titik sudut diperbolehkan, asalkan batas dapat dipecah menjadi segmen-segmen halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap segmen berparameter r(t) = ⟨x(t),y(t)⟩, integral garis medan ⟨P,Q⟩ adalah ∫[P(x(t),y(t))x′(t)+Q(x(t),y(t))y′(t)]dt.</p>
  <ol>
    <li>Untuk persegi [0,1] × [0,1], bagi batas menjadi empat sisi dengan parameterisasi terpisah.</li>
    <li>Ambil medan ⟨P,Q⟩ = ⟨0,x⟩. Pada sisi bawah, kanan, dan atas, nilai integral berturut-turut 0, 1, dan 0.</li>
    <li>Pada sisi kiri, x=0 sehingga integralnya 0. Jumlah keempat sisi adalah 0+1+0+0=1, sesuai ∬<sub>D</sub>1 dA=1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral medan ⟨0,x⟩ pada batas persegi satuan berorientasi positif adalah 1. Latihan: hitung integral yang sama pada persegi [0,2] × [0,1]. Jawaban: ∂Q/∂x−∂P/∂y=1, sehingga integralnya sama dengan luas persegi, yaitu 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mencakup batas dengan tak berhingga banyak titik sudut atau bagian yang tidak dapat diparameterkan secara layak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan parameterisasi kurva dan integral garis. Sumber: MIT OpenCourseWare 18.02SC, <em>Notes: Hypotheses of Green's Theorem</em>; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9 (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas bersudut sebagai satu kurva halus tanpa memisahkan segmennya.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa sebelum memakai teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menjalankan daftar periksa pada soal konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat medan, turunan, wilayah, dan orientasi</li>
    <li>Urutan pemeriksaan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa mencakup kontinuitas komponen medan, kontinuitas turunan yang diperlukan, bentuk wilayah, serta orientasi batas. Semua butir diperiksa sebelum Teorema Green digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan ⟨P,Q⟩ dan batas positif C, gunakan ∮<sub>C</sub>P dx + Q dy = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y)dA.</p>
  <ol>
    <li>Periksa P, Q, ∂P/∂y, dan ∂Q/∂x pada wilayah yang diperlukan.</li>
    <li>Pastikan wilayah sesuai dan batasnya telah mencakup semua komponen.</li>
    <li>Untuk cakram satuan dan medan ⟨−y,x⟩, komponen serta turunannya kontinu, wilayah terbatas, dan batas positif berlawanan arah jarum jam. Karena ∂Q/∂x−∂P/∂y=2, integralnya 2π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cakram berjari-jari 2 dengan medan ⟨−y,x⟩, semua syarat terpenuhi dan integralnya 2π(2²)=8π. Latihan: apakah medan ⟨−y,x⟩ pada cakram berjari-jari 1/2 lolos pemeriksaan, dan berapa integralnya? Jawaban: ya; turunan dan medan kontinu, batas berorientasi positif, dan integralnya 2π(1/2)²=π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini dijalankan secara manual dan tidak membahas pemeriksaan otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Subbab A sampai C dan menggunakan orientasi batas dari Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan orientasi sehingga tanda integral menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: syarat yang lolos tetapi wilayah tidak terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah tak terbatas dan menjelaskan penggunaan pendekatan melalui limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tak terbatas</li>
    <li>Batas di tak hingga</li>
    <li>Contoh setengah bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green dalam bentuk dasar digunakan pada wilayah terbatas dengan batas yang sesuai. Untuk wilayah tak terbatas, pendekatan melalui wilayah terbatas dan limit memerlukan pemeriksaan kekonvergenan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan D<sub>R</sub> adalah bagian wilayah tak terbatas yang dipotong pada jarak R. Jika limitnya ada, integral di wilayah tak terbatas dinyatakan sebagai lim<sub>R→∞</sub> ∬<sub>D<sub>R</sub></sub> f(x,y)dA.</p>
  <ol>
    <li>Ambil medan ⟨P,Q⟩=⟨0,0⟩ pada setengah bidang y≥0; medan dan turunannya kontinu.</li>
    <li>Potong wilayah dengan setengah cakram D<sub>R</sub>={x²+y²≤R², y≥0}, yang terbatas dan memiliki batas sepotong-sepotong halus.</li>
    <li>Untuk setiap R, integral ganda rotasi medan bernilai ∬<sub>D<sub>R</sub></sub>0 dA=0; limit saat R→∞ tetap 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan nol pada setengah bidang, setiap pemotongan setengah cakram menghasilkan integral 0, sehingga limitnya 0. Latihan: dengan prosedur yang sama, hitung limit integral medan nol pada kuadran pertama yang dipotong oleh cakram berjari-jari R. Jawaban: untuk setiap R, integralnya 0; limitnya juga 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh ini hanya menunjukkan pemotongan wilayah; kekonvergenan limit untuk medan umum harus dibuktikan secara terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan daftar periksa Subbab A sampai D dan memperkenalkan pendekatan limit. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema langsung pada wilayah tak terbatas tanpa membentuk pendekatan terbatas dan memeriksa limit.</p>

  </details>

</details><details>
<summary><h2>Bab 5: Menghitung Luas melalui Integral Garis Tertutup</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membahas luas permukaan. Materinya ada di Buku 21 Bab 7.</p>
<p><strong>Catatan:</strong> Luas dapat dihitung dengan integral tertutup ∮x dy, ∮−y dx, atau setengah selisihnya. Tanda hasil bergantung pada orientasi.</p>

  <details>
  <summary><h3>A. Rumus luas ∮x dy</h3></summary>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan ∮x dy untuk menghitung luas daerah tertutup berorientasi positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus luas ∮x dy</li>
    <li>Orientasi positif berlawanan arah jarum jam</li>
    <li>Persegi panjang bertitik sudut (0, 0), (3, 0), (3, 2), (0, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika C batas sederhana D dan berorientasi positif, teorema Green memberi A(D) = ∬D 1 dA = ∮C x dy. Pilihan P = 0, Q = x menghasilkan ∂Q/∂x − ∂P/∂y = 1. Orientasi searah jarum jam memberi integral negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x = x(t), y = y(t), a ≤ t ≤ b, berlaku ∮C x dy = ∫aᵇ x(t)y′(t) dt. Persegi panjang berorientasi positif:</p>
  <ol>
    <li>Ruas bawah (t, 0), 0 ≤ t ≤ 3: dy = 0, jadi kontribusinya 0.</li>
    <li>Ruas kanan (3, t), 0 ≤ t ≤ 2: ∫₀² 3 dt = 6.</li>
    <li>Ruas atas memberi 0 karena dy = 0; ruas kiri memberi 0 karena x = 0. Jumlahnya 6 = 3 × 2.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang bertitik sudut (0, 0), (3, 0), (3, 2), (0, 2) memiliki ∮C x dy = 6, yaitu 6 satuan luas. Latihan: hitung luas persegi panjang (0, 0), (4, 0), (4, 1), (0, 1), berorientasi positif. Jawaban: ruas kanan memberi ∫₀¹ 4 dt = 4; ruas lain memberi 0. Luasnya 4 satuan luas.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus dibahas untuk batas tertutup sederhana dan bersegmen. Pada batas berpotongan atau daerah berlubang, perhatikan orientasi setiap komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teorema Green pada Bab 1 dan berkaitan dengan rumus luas daerah di Buku 20 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, rumus luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Orientasi searah jarum jam memberi hasil negatif. Periksa urutan titik atau arah parameter sebelum menafsirkan hasil sebagai luas.</p>
  </details>

  <details>
  <summary><h3>B. Rumus luas ∮−y dx dan bentuk setengah selisih</h3></summary>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga rumus luas dan memilih yang sesuai dengan parametrik batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus luas ∮−y dx</li>
    <li>Rumus ½∮(x dy − y dx)</li>
    <li>Penerapan pada elips</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk batas tertutup berorientasi positif, A = ∮C x dy = ∮C −y dx = ½∮C(x dy − y dx). Teorema Green memberi ∂Q/∂x − ∂P/∂y = 1 untuk pilihan (P, Q) = (0, x), (−y, 0), atau (−y/2, x/2). Bentuk setengah selisih berguna saat x dan y berubah pada tiap ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk elips x = a cos t, y = b sin t, 0 ≤ t ≤ 2π, dx = −a sin t dt dan dy = b cos t dt.</p>
  <ol>
    <li>∮x dy = ∫₀²π ab cos²t dt = abπ.</li>
    <li>∮−y dx = ∫₀²π ab sin²t dt = abπ.</li>
    <li>½∮(x dy − y dx) = ½∫₀²π ab(cos²t + sin²t)dt = πab. Pilih bentuk dengan aljabar termudah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips a = 3, b = 2 memiliki luas πab = 6π. Bentuk setengah selisih memberi integran ½(6 cos²t + 6 sin²t) = 3, sehingga integralnya 6π. Latihan: hitung luas elips a = 4, b = 1. Jawaban: A = πab = 4π satuan luas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pilih rumus berdasarkan kemudahan aljabar parametrik. Bab ini tidak membahas algoritme umum untuk mengoptimalkan perhitungan semua kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus ∮x dy pada Subbab A dan menggunakan rumus luas elips. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, luas melalui integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Bentuk gabungan memakai x dy − y dx, bukan penjumlahan. Jangan hilangkan faktor ½.</p>
  </details>

  <details>
  <summary><h3>C. Luas wilayah dengan batas bersegmen</h3></summary>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah batas menjadi ruas, menjumlahkan integralnya, lalu memeriksa hasil dengan geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan titik sudut dan arah segmen</li>
    <li>Penjumlahan integral tiap ruas</li>
    <li>Pemeriksaan dengan rumus luas segi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk poligon berorientasi positif dengan titik berurutan (xᵢ, yᵢ), A = ½Σᵢ(xᵢyᵢ₊₁ − xᵢ₊₁yᵢ), dengan titik terakhir diikuti titik pertama. Rumus ini setara dengan menjumlahkan integral tiap ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Segi empat dengan titik (0, 0), (4, 0), (3, 2), (0, 2) berurutan berlawanan arah jarum jam:</p>
  <ol>
    <li>Ruas (0, 0) ke (4, 0): 0 × 0 − 4 × 0 = 0.</li>
    <li>Ruas (4, 0) ke (3, 2): 4 × 2 − 3 × 0 = 8; ruas (3, 2) ke (0, 2): 3 × 2 − 0 × 2 = 6.</li>
    <li>Ruas (0, 2) ke (0, 0) memberi 0. Jumlah 14 dibagi dua, jadi luas 7 satuan luas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas segi empat di atas adalah 7 satuan luas, sesuai luas trapesium ½(4 + 3) × 2 = 7. Latihan: gunakan rumus titik sudut untuk (0, 0), (5, 0), (4, 3), (0, 3), berurutan berlawanan arah jarum jam. Jawaban: jumlah kontribusi 0 + 15 + 12 + 0 = 27; luasnya 27/2 = 13,5 satuan luas.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk poligon sederhana dengan titik berurutan sepanjang batas. Batas melengkung memerlukan parametrik atau integral tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan bentuk setengah selisih pada Subbab B dan menghubungkan integral garis dengan luas poligon. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, sesi 64–67, <em>Notes: Area by Line Integral</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em>, edisi ke-14, Pearson (2018), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Urutan titik harus mengikuti batas. Membalik urutan mengubah tanda; titik yang tidak berurutan dapat menghasilkan luas yang keliru.</p>
  </details>

  <details>
  <summary><h3>D. Luas wilayah berlubang dengan beberapa batas</h3></summary>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung luas daerah berlubang dengan memperhitungkan orientasi batas luar dan lubang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan batas lubang</li>
    <li>Orientasi berlawanan pada komponen batas</li>
    <li>Persegi dengan lubang lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daerah D berlubang, batas luar berorientasi berlawanan arah jarum jam dan batas lubang searah jarum jam. A(D) = ∮∂D x dy = −∮∂D y dx = ½∮∂D(x dy − y dx). Integral ∂D menjumlahkan kontribusi batas luar dan semua lubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil persegi [−3, 3] × [−3, 3] dengan lubang lingkaran berjari-jari 1 berpusat di asal. Batas persegi berorientasi positif; lingkaran searah jarum jam.</p>
  <ol>
    <li>Luas batas persegi: Aluar = 6 × 6 = 36.</li>
    <li>Parametrik lubang x = cos t, y = −sin t, 0 ≤ t ≤ 2π, memberi ∮x dy = ∫₀²π −cos²t dt = −π.</li>
    <li>Jumlah kontribusinya A(D) = 36 − π. Pemeriksaan geometri: 6 × 6 − π × 1² = 36 − π satuan luas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi sisi 6 dengan lubang berjari-jari 1 memiliki luas 36 − π satuan luas. Latihan: persegi sisi 8 memiliki lubang lingkaran berjari-jari 2 di tengah. Tentukan luas tersisa. Jawaban: 8² − π(2²) = 64 − 4π satuan luas.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memakai satu lubang. Prinsip sama berlaku untuk beberapa lubang; semua batas lubang berorientasi searah jarum jam.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus luas pada Subbab A dan C serta orientasi batas dalam teorema Green. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, rumus luas.</p>
  <h4>Kesalahan umum</h4>
  <p>Batas lubang berorientasi berlawanan dengan batas luar. Jika arahnya sama, kontribusi lubang justru menambah luas.</p>
  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan tertutup yang menempuh wilayah dua kali</h3></summary>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pengaruh banyaknya putaran lintasan terhadap nilai integral luas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter menempuh batas lebih dari sekali</li>
    <li>Hubungan jumlah putaran dan hasil integral</li>
    <li>Lingkaran satuan dengan beberapa putaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis bergantung pada lintasan berparameter dan jumlah penelusuran batas. Jika kurva berorientasi positif ditempuh n kali, integralnya n kali nilai satu putaran. Bedakan luas geometris dari luas berorientasi yang dihitung berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkaran satuan x = cos t, y = sin t, 0 ≤ t ≤ 4π, ditempuh dua putaran berlawanan arah jarum jam. Gunakan ∮x dy = ∫x(t)y′(t)dt.</p>
  <ol>
    <li>Turunkan y = sin t, sehingga dy = cos t dt.</li>
    <li>Kalikan x dengan y′: x(t)y′(t) = cos²t.</li>
    <li>∫₀⁴π cos²t dt = [t/2 + sin(2t)/4]₀⁴π = 2π, dua kali luas geometris π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua putaran lingkaran satuan memberi integral luas 2π, sedangkan luas geometrisnya π. Latihan: hitung ∮x dy untuk tiga putaran positif, 0 ≤ t ≤ 6π. Jawaban: ∫₀⁶π cos²t dt = 3π; luas geometris yang ditutupi tetap π.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibahas putaran penuh searah. Penelusuran sebagian berulang atau pembalikan arah memerlukan analisis jumlah lilitan dan orientasi lebih terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus luas Subbab A sampai D: integral garis menghitung kontribusi lintasan, bukan hanya luas geometris yang ditutupi. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, luas melalui integral garis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hasil integral tidak selalu sama dengan luas geometris. Periksa interval parameter dan jumlah putaran.</p>
  </details>

</details><details>
<summary><h2>Bab 6: Sirkulasi sepanjang Keliling dan Tafsirnya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan terbatas pada sirkulasi menyeluruh dan tidak mencakup vortisitas mikroskopik.</p>
<p><strong>Catatan:</strong> Bab ini membahas penghitungan sirkulasi medan pada batas wilayah dan tafsir fisiknya.</p>

<details>
<summary><h3>A. Sirkulasi sebagai sisi kiri teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sirkulasi dan menyamakannya dengan sisi ganda Teorema Green.</p>
<h4>Poin bahasan</h4><p>Integral garis batas, kesetaraan dengan integral ganda, dan medan ⟨−y, x⟩.</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi batas adalah sisi kiri Teorema Green dan setara dengan integral ganda selisih turunan silang di wilayah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk batas berorientasi positif, ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA; pada F = ⟨−y, x⟩, integrannya ∂x/∂x − ∂(−y)/∂y = 2.</p>
<ol>
<li>Tentukan P dan Q, lalu hitung ∂Q/∂x − ∂P/∂y.</li>
<li>Hitung sisi yang lebih mudah; pada persegi satuan, ∬D 2 dA = 2.</li>
<li>Verifikasi sisi lainnya: sirkulasi pada persegi satuan berorientasi berlawanan arah jarum jam juga 2.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨−y, x⟩ pada keliling persegi satuan [0,1] × [0,1], sirkulasi = 2 × 1 = 2. <strong>Jawaban:</strong> 2. <strong>Latihan:</strong> Hitung sirkulasi pada [0,2] × [0,2]. <strong>Jawaban:</strong> Curl = 2 dan luas = 4, sehingga sirkulasi = 2 × 4 = 8.</p>
<h4>Batas Cakupan</h4><p>Sirkulasi pada batas wilayah berlubang dibahas di Bab 10.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A Bab 2 dan konsep sirkulasi dalam Buku 24 Bab 8; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 tentang sirkulasi batas.</p>
<h4>Kesalahan umum</h4><p>Membalik urutan selisih turunan pada sisi ganda sehingga hasilnya negatif.</p>
</details>

<details>
<summary><h3>B. Tafsir sirkulasi pada aliran fluida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan sirkulasi dan mengenali ciri aliran berputar.</p>
<h4>Poin bahasan</h4><p>Sirkulasi besar pada aliran berputar, sirkulasi nol pada aliran irrotasional, dan contoh kedua aliran.</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi menyatakan putaran bersih aliran pada batas, tetapi nilai nol pada satu batas tidak membuktikan aliran irrotasional di seluruh wilayah.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Hitung sirkulasi dengan Γ = ∮∂D P dx + Q dy = ∬D (Qₓ − Pᵧ) dA.</li>
<li>Tafsirkan tanda dan besar Γ sebagai putaran bersih: positif menunjukkan kecenderungan berlawanan arah jarum jam, negatif searah jarum jam.</li>
<li>Pada cakram satuan, F = ⟨−y, x⟩ memberi Qₓ − Pᵧ = 2 dan Γ = 2π, sedangkan F = ⟨−2y, 2x⟩ memberi Γ = 4π.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada cakram satuan, F = ⟨−y, x⟩ memiliki curl 2 dan sirkulasi 2π, sedangkan medan radial F = ⟨x, y⟩ memiliki curl dan sirkulasi 0. <strong>Jawaban:</strong> Masing-masing 2π dan 0. <strong>Latihan:</strong> Tafsirkan sirkulasi F = ⟨−2y, 2x⟩ pada cakram satuan. <strong>Jawaban:</strong> Curl = 4, sirkulasi positif = 4π, sehingga putaran bersih berlawanan arah jarum jam.</p>
<h4>Batas Cakupan</h4><p>Aliran dengan putaran berlawanan di berbagai bagian wilayah tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A dan tafsir putaran dalam Buku 23 Bab 7; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 tentang sirkulasi.</p>
<h4>Kesalahan umum</h4><p>Menganggap sirkulasi nol pada satu batas membuktikan aliran tidak berputar di setiap titik.</p>
</details>

<details>
<summary><h3>C. Sirkulasi pada wilayah yang terbagi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjumlahkan sirkulasi bagian-bagian wilayah gabungan.</p>
<h4>Poin bahasan</h4><p>Penjumlahan sirkulasi dua bagian, peniadaan batas dalam, dan persegi panjang terbagi.</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi gabungan adalah jumlah sirkulasi bagian-bagiannya; batas dalam saling meniadakan karena ditempuh berlawanan arah, sehingga berguna untuk wilayah tak beraturan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika D = D₁ ∪ D₂ dengan batas dalam bersama, ∮∂D P dx + Q dy = ∮∂D₁ P dx + Q dy + ∮∂D₂ P dx + Q dy; integral pada batas bersama saling meniadakan karena arah tempuh berlawanan.</p>
<ol>
<li>Bagi wilayah menjadi bagian sederhana dan tandai batas bersama.</li>
<li>Hitung sirkulasi tiap bagian atau gunakan ∬Dᵢ (∂Q/∂x − ∂P/∂y) dA.</li>
<li>Jumlahkan hasil dan pastikan batas bersama saling meniadakan; F = ⟨−y, x⟩ pada persegi panjang 2 × 1 memiliki sirkulasi 4, baik dihitung sekaligus maupun sebagai gabungan dua bagian.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = ⟨−y, x⟩ pada [0,2] × [0,1] memiliki curl 2 dan luas 2. <strong>Jawaban:</strong> Sirkulasi = 2 × 2 = 4. <strong>Latihan:</strong> Hitung sirkulasi pada wilayah L, [0,2] × [0,2] dikurangi [1,2] × [1,2]. <strong>Jawaban:</strong> Luas = 4 − 1 = 3, sehingga sirkulasi = 2 × 3 = 6.</p>
<h4>Batas Cakupan</h4><p>Pemecahan wilayah dengan jumlah bagian paling sedikit tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A dan konsep penggabungan wilayah dalam Bab 3; sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sesi 64–67, <em>Notes: Circulation around a Boundary</em>; Marsden dan Tromba, <em>Vector Calculus</em>, edisi ke-6, W.H. Freeman (2012), §8.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung kontribusi batas dalam dua kali, padahal keduanya saling meniadakan.</p>
</details>

<details>
<summary><h3>D. Sirkulasi dan putaran lokal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan sirkulasi dengan putaran lokal dan sebarannya.</p>
<h4>Poin bahasan</h4><p>Sebaran putaran lokal, penjumlahan pada wilayah, dan putaran yang berubah terhadap jarak dari pusat.</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi batas merupakan integral putaran lokal di seluruh wilayah, sehingga perubahan sebaran putaran memengaruhi totalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨P,Q⟩ dan batas ∂D berorientasi positif, Γ = ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA. Pada cakram satuan, Γ = ∫₀¹ curl(r) 2πr dr.</p>
<ol>
<li>Tentukan curl skalar, yaitu ∂Q/∂x − ∂P/∂y.</li>
<li>Integralkan curl di seluruh wilayah; untuk cakram berjari-jari 1, gunakan Γ = ∫₀¹ curl(r) 2πr dr.</li>
<li>Tafsirkan hasil integral sebagai jumlah kontribusi putaran lokal pada wilayah.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = ⟨−3y, x⟩ pada cakram berjari-jari 1 memiliki curl 1 − (−3) = 4 dan luas π. <strong>Jawaban:</strong> Sirkulasi = 4π. <strong>Latihan:</strong> Pada cakram satuan, hitung sirkulasi F = ⟨−y(1 − r), x(1 − r)⟩, dengan r = √(x² + y²). <strong>Jawaban:</strong> Untuk r &gt; 0, curl = 2 − 3r; sirkulasi = ∫₀¹ (2 − 3r) 2πr dr = 2π[r² − r³]₀¹ = 0.</p>
<h4>Batas Cakupan</h4><p>Sebaran putaran yang berganti tanda di banyak bagian wilayah tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A dan tafsir curl dalam Buku 23 Bab 7; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 tentang sirkulasi batas.</p>
<h4>Kesalahan umum</h4><p>Menganggap sirkulasi hanya ditentukan putaran pada batas, bukan sebaran di seluruh wilayah.</p>
</details>

<details>
<summary><h3>E. Kasus batas: sirkulasi nol pada wilayah dengan putaran berlawanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan sirkulasi nol dan menerapkan pemisahan wilayah.</p>
<h4>Poin bahasan</h4><p>Keseimbangan putaran berlawanan, pemisahan wilayah, dan medan berganti tanda.</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi batas dapat nol meski wilayah memiliki putaran apabila kontribusi berlawanan saling meniadakan, dan pemisahan wilayah memperlihatkannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika curl skalar berubah tanda, ∬D (∂Q/∂x − ∂P/∂y) dA dapat nol karena kontribusi bagian-bagian saling meniadakan; untuk F = ⟨P,Q⟩ = sign(x)⟨−y,x⟩, curl pada x ≠ 0 ialah 2 sign(x), tetapi P = −y sign(x) tidak kontinu pada x = 0. Terapkan Teorema Green terpisah pada D₊ dan D₋; pada batas bersama x = 0, dx = 0 dan Q(0,y) = 0, sehingga integral garisnya nol.</p>
<ol>
<li>Pisahkan D menjadi D₊ = D ∩ {x &gt; 0} dan D₋ = D ∩ {x &lt; 0}.</li>
<li>Hitung integral curl tiap bagian; pada cakram simetris terhadap sumbu y, kontribusinya sama besar dan berlawanan tanda.</li>
<li>Saat menerapkan Teorema Green pada kedua bagian, periksa batas pemisah x = 0, tempat dx = 0 dan Q(0,y) = 0.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada cakram satuan, F = sign(x)⟨−y,x⟩ memiliki curl 2 di kanan sumbu y dan −2 di kirinya. <strong>Jawaban:</strong> Tiap setengah cakram luasnya π/2, sehingga sirkulasi total = 2(π/2) − 2(π/2) = 0. <strong>Latihan:</strong> Periksa medan yang sama pada [−1,1] × [−1,1]. <strong>Jawaban:</strong> Luas tiap bagian 2; kontribusinya 2 × 2 = 4 dan −2 × 2 = −4, sehingga total 0.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada dua bagian sederhana, bukan sebaran putaran rumit.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A sampai D dan menutup rangkaian sirkulasi batas; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 tentang sirkulasi.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada putaran di wilayah hanya karena sirkulasi totalnya nol.</p>
</details>

<details>
<summary><h3>F. Sirkulasi pada batas segitiga dan pemeriksaan luas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sirkulasi segitiga dan memeriksanya dengan luas.</p>
<h4>Poin bahasan</h4><p>Sirkulasi pada sisi segitiga, pemeriksaan dengan luas, dan segitiga (0, 0), (2, 0), (0, 3).</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi segitiga dapat dihitung per sisi dan diperiksa dengan Teorema Green untuk menemukan kesalahan arah sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung integral garis tiap sisi sesuai orientasi positif, jumlahkan, lalu bandingkan dengan integral ganda curl di dalam segitiga.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨2y, 5x⟩ pada segitiga berorientasi positif dengan titik (0, 0), (2, 0), dan (0, 3), luas = 3 dan curl = 5 − 2 = 3; sirkulasi pada sisi berturut-turut ialah 0 dari (0,0) ke (2,0), 9 dari (2,0) ke (0,3), dan 0 dari (0,3) ke (0,0). <strong>Jawaban:</strong> Total = 9, sesuai curl 3 × luas 3. <strong>Latihan:</strong> Hitung sirkulasi F = ⟨−y, x⟩ pada segitiga berorientasi positif dengan titik (0, 0), (2, 0), dan (0, 2). <strong>Jawaban:</strong> Curl = 2 dan luas = 2, sehingga sirkulasi = 2 × 2 = 4.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya memakai orientasi positif, yaitu berlawanan arah jarum jam.</p>
<h4>Keterkaitan</h4><p>Memakai Subbab A dan Subbab A Bab 5; sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sesi 64–67, <em>Notes: Circulation around a Boundary</em>; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage Learning (2021), §16.4.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan integral sisi tanpa memeriksa arah tempuh.</p>
</details>
</details><details>
<summary><h2>Bab 7: Bentuk Fluks Teorema Green (Fluks Melalui Batas)</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membahas fluks permukaan dalam ruang. Bentuk teorema untuk ruang dibahas sebagai teorema Gauss pada Buku 28.</p>

<p><strong>Catatan:</strong> Bab ini menggunakan bentuk normal teorema Green untuk menghitung aliran melalui batas wilayah.</p>

<details>
<summary><h3>A. Pernyataan bentuk fluks</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyatakan bentuk fluks teorema Green dan mengenali integrannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integral garis komponen normal</li>
<li>Divergensi sebagai integran</li>
<li>Medan radial</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk fluks menyamakan integral garis komponen normal medan pada batas dengan integral ganda divergensi di dalam wilayah. Integrannya berupa jumlah turunan parsial. Untuk medan <em>F</em> = ⟨<em>P</em>, <em>Q</em>⟩ pada wilayah <em>D</em> dengan batas tertutup sederhana dan berorientasi positif, berlaku ∮<sub>∂D</sub> <em>F</em> · <em>n</em> ds = ∬<sub>D</sub> (∂<em>P</em>/∂<em>x</em> + ∂<em>Q</em>/∂<em>y</em>) dA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Samakan integral batas dengan integral divergensi, lalu evaluasi integral pada wilayah.</p>
<ol>
<li>Tentukan medan <em>F</em> = ⟨<em>P</em>, <em>Q</em>⟩ dan wilayah <em>D</em>, lalu tuliskan persamaan fluks ∮<sub>∂D</sub> <em>F</em> · <em>n</em> ds = ∬<sub>D</sub> ∇ · <em>F</em> dA.</li>
<li>Hitung divergensi ∇ · <em>F</em> = ∂<em>P</em>/∂<em>x</em> + ∂<em>Q</em>/∂<em>y</em>.</li>
<li>Integralkan divergensi pada <em>D</em>. Misalnya, untuk <em>F</em> = ⟨2<em>x</em>, 3<em>y</em>⟩ pada cakram berjari-jari 2, divergensinya 5 dan fluksnya 5 × 4π = 20π.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk <em>F</em> = ⟨2<em>x</em>, 3<em>y</em>⟩ pada cakram berjari-jari 2, ∇ · <em>F</em> = 5. Luas cakram 4π, sehingga fluks keluar 20π. Jawaban: 20π.</p>
<p>Latihan: Hitung fluks keluar <em>F</em> = ⟨3<em>x</em>, 3<em>y</em>⟩ pada lingkaran berjari-jari 1. Jawaban: ∇ · <em>F</em> = 6, sehingga fluksnya 6π.</p>
<h4>Batas Cakupan</h4>
<p>Penurunan dari bentuk sirkulasi tidak dibahas; teorema Green hanya diringkas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Subbab B Bab 2 dan konsep divergensi pada Buku 23 Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, bentuk fluks.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan selisih, bukan jumlah turunan, sehingga divergensi medan radial keliru dihitung nol.</p>
</details>

<details>
<summary><h3>B. Komponen normal dan vektor singgung</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun komponen normal dari vektor singgung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Vektor singgung satuan</li>
<li>Normal luar melalui putaran singgung</li>
<li>Lingkaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada batas berorientasi positif, normal diperoleh dengan memutar vektor singgung satuan seperempat putaran searah jarum jam. Pada lingkaran berpusat di asal, normal luar sejajar dengan vektor posisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika kurva berorientasi positif diparameterkan oleh <em>r</em>(<em>t</em>) = ⟨<em>x</em>(<em>t</em>), <em>y</em>(<em>t</em>)⟩, vektor singgung satuannya ialah <em>T</em> = ⟨<em>x</em>′(<em>t</em>), <em>y</em>′(<em>t</em>)⟩/‖<em>r</em>′(<em>t</em>)‖. Normal luar ialah <em>n</em> = ⟨<em>T</em><sub>y</sub>, −<em>T</em><sub>x</sub>⟩.</p>
<ol>
<li>Tentukan arah lintasan dan hitung <em>r</em>′(<em>t</em>) = ⟨<em>x</em>′(<em>t</em>), <em>y</em>′(<em>t</em>)⟩.</li>
<li>Normalkan vektor singgung dengan menghitung <em>T</em> = <em>r</em>′(<em>t</em>)/‖<em>r</em>′(<em>t</em>)‖.</li>
<li>Untuk orientasi berlawanan arah jarum jam, tentukan normal luar dengan <em>n</em> = ⟨<em>T</em><sub>y</sub>, −<em>T</em><sub>x</sub>⟩. Pada lingkaran satuan, <em>r</em>(<em>t</em>) = ⟨cos <em>t</em>, sin <em>t</em>⟩, sehingga <em>T</em> = ⟨−sin <em>t</em>, cos <em>t</em>⟩ dan <em>n</em> = ⟨cos <em>t</em>, sin <em>t</em>⟩. Untuk persegi, tentukan normal luar pada tiap sisi.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran satuan dengan parameter <em>r</em>(<em>t</em>) = ⟨cos <em>t</em>, sin <em>t</em>⟩, normal luar ialah ⟨cos <em>t</em>, sin <em>t</em>⟩. Jawaban: normal luar sama dengan vektor posisi di setiap titik lingkaran.</p>
<p>Latihan: Tentukan normal luar pada sisi atas persegi satuan [0, 1] × [0, 1] jika sisi itu dilintasi dari kiri ke kanan. Jawaban: vektor singgung satuannya ⟨1, 0⟩, sehingga normal luar ⟨0, −1⟩ untuk arah tersebut. Agar batas berorientasi positif, sisi atas harus dilintasi dari kanan ke kiri; normal luarnya tetap ⟨0, 1⟩.</p>
<h4>Batas Cakupan</h4>
<p>Normal di titik sudut tajam tidak dibahas. Pada wilayah bersegmen, normal tiap sisi cukup ditentukan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Subbab A dan konsep vektor singgung pada Buku 21 Bab 6. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, bentuk normal.</p>
<h4>Kesalahan umum</h4>
<p>Memutar vektor singgung ke arah dalam, sehingga normal dan tanda fluks terbalik.</p>
</details>

<details>
<summary><h3>C. Fluks keluar dan fluks masuk</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan tanda fluks sebagai aliran bersih keluar atau masuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Positif: aliran bersih keluar</li>
<li>Negatif: aliran bersih masuk</li>
<li>Medan mengarah ke dalam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks positif menunjukkan aliran bersih keluar, sedangkan fluks negatif menunjukkan aliran bersih masuk. Tandanya dapat ditentukan melalui integral divergensi di dalam wilayah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fluks keluar memenuhi ∮<sub>∂D</sub> <em>F</em> · <em>n</em> ds = ∬<sub>D</sub> ∇ · <em>F</em> dA = ∬<sub>D</sub> (∂<em>P</em>/∂<em>x</em> + ∂<em>Q</em>/∂<em>y</em>) dA. Nilai positif berarti fluks bersih keluar, sedangkan nilai negatif berarti fluks bersih masuk.</p>
<ol>
<li>Untuk <em>F</em> = ⟨<em>P</em>, <em>Q</em>⟩, hitung divergensi ∇ · <em>F</em> = ∂<em>P</em>/∂<em>x</em> + ∂<em>Q</em>/∂<em>y</em>.</li>
<li>Hitung ∬<sub>D</sub> ∇ · <em>F</em> dA, lalu tentukan tanda hasilnya.</li>
<li>Tafsirkan tanda hasil. Misalnya, untuk <em>F</em> = ⟨−2<em>x</em>, −2<em>y</em>⟩ pada lingkaran satuan, divergensinya −4 dan fluksnya −4π. Artinya, fluks bersih masuk besarnya 4π.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Medan ⟨−<em>x</em>, −<em>y</em>⟩ memiliki divergensi −2. Pada lingkaran satuan, fluksnya −2π. Jawaban: fluks bersih masuk sebesar 2π.</p>
<p>Latihan: Tafsirkan fluks medan ⟨−2<em>x</em>, −2<em>y</em>⟩ pada lingkaran satuan. Jawaban: fluksnya −4π, sehingga fluks bersih masuk sebesar 4π.</p>
<h4>Batas Cakupan</h4>
<p>Kasus campuran sumber dan serapan tidak dirinci; integral divergensi seluruh wilayah tetap berlaku.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Subbab A dan penafsiran divergensi pada Buku 23 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Double Integrals and Line Integrals in the Plane</em>, Sesi 64–67, catatan <em>Flux Form of Green's Theorem</em>; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan tanda negatif hasil integral sehingga aliran masuk keliru disebut aliran keluar.</p>
</details>

<details>
<summary><h3>D. Fluks pada wilayah bersegmen</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung dan menjumlahkan fluks tiap sisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fluks tiap sisi</li>
<li>Jumlah aljabar kontribusi</li>
<li>Persegi satuan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hitung fluks tiap sisi menggunakan komponen normalnya, lalu jumlahkan semua hasil secara aljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Uraikan batas tertutup menjadi sisi-sisi berorientasi positif, lalu tentukan normal satuan keluar tiap sisi.</li>
<li>Untuk setiap sisi <em>C</em><sub>i</sub>, hitung fluks Φ<sub>i</sub> = ∫<sub>Cᵢ</sub> <em>F</em> · <em>n</em> ds. Pada persegi satuan [0, 1] × [0, 1] dengan <em>F</em> = ⟨<em>x</em>, <em>y</em>⟩, fluks pada sisi kanan, atas, kiri, dan bawah berturut-turut adalah 1, 1, 0, dan 0.</li>
<li>Jumlahkan semua kontribusi: Φ = Σ<sub>i</sub> Φ<sub>i</sub>. Untuk contoh tersebut, Φ = 1 + 1 + 0 + 0 = 2. Untuk <em>F</em> = ⟨2<em>x</em>, 0⟩ pada persegi satuan, fluks totalnya 2.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada persegi satuan [0, 1] × [0, 1], medan ⟨<em>x</em>, <em>y</em>⟩ memberi fluks 1 pada sisi kanan dan atas, serta 0 pada sisi kiri dan bawah. Jawaban: fluks totalnya 2.</p>
<p>Latihan: Hitung fluks medan ⟨2<em>x</em>, 0⟩ pada persegi satuan yang sama. Jawaban: sisi kanan memberi fluks 2, sedangkan sisi kiri, atas, dan bawah masing-masing memberi 0. Jadi, fluks totalnya 2.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan langsung pada sisi lengkung tidak dibahas; busur dapat dibagi menjadi beberapa bagian untuk dihitung terpisah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Subbab B dan konsep batas bersegmen pada Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, bentuk fluks.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arah normal yang sama pada semua sisi, padahal normal luar berubah arah di tiap sisi.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fluks nol pada wilayah dengan aliran melintas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan fluks total nol saat aliran masuk dan keluar seimbang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keseimbangan aliran masuk dan keluar</li>
<li>Divergensi nol</li>
<li>Aliran seragam</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks batas dapat bernilai nol meskipun medan melintasi wilayah, misalnya ketika aliran masuk sama dengan aliran keluar. Jika divergensi nol di seluruh wilayah, teorema Green bentuk fluks memberi fluks total nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung divergensi, integralkan pada wilayah, lalu tafsirkan hasilnya sebagai fluks bersih. Untuk aliran seragam <em>F</em> = ⟨1, 0⟩, divergensinya nol; aliran masuk dan keluar melalui batas tertutup saling menyeimbangkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Medan seragam ⟨1, 0⟩ pada persegi satuan memiliki divergensi nol. Fluks sisi kanan adalah 1 dan sisi kiri −1, sedangkan sisi atas dan bawah masing-masing 0. Jawaban: fluks totalnya 1 − 1 + 0 + 0 = 0, meskipun medan mengalir melintasi persegi.</p>
<p>Latihan: Periksa fluks medan seragam ⟨1, 0⟩ pada lingkaran satuan. Jawaban: divergensinya nol, sehingga fluks totalnya 0. Aliran masuk dan keluar pada bagian batas yang berbeda saling menyeimbangkan.</p>
<h4>Batas Cakupan</h4>
<p>Medan dengan divergensi nol yang berubah antartitik tidak dirinci. Integral divergensi wilayah tetap menentukan fluks total.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan Subbab A sampai D dan menutup rangkaian pembahasan bentuk fluks. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, bentuk normal.</p>
<h4>Kesalahan umum</h4>
<p>Fluks total nol bukan berarti tidak ada aliran, melainkan aliran bersih melalui seluruh batas seimbang.</p>
</details>

</details><details>
<summary><h2>Bab 8: Parameterisasi Tertutup dan Pilihan Orientasi yang Tepat</h2></summary>

<p><strong>Batas bab:</strong> Orientasi permukaan ruang tidak dibahas; lihat Buku 27 Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini melatih pemilihan arah parameterisasi agar orientasi batas sesuai wilayah.</p>

  <details>
  <summary><h3>A. Arah baku berlawanan jarum jam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa arah lintasan dan menyesuaikan parameterisasi dengan orientasi positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah positif batas luar</li>
    <li>Parameter sudut menaik</li>
    <li>Dua arah lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas luar berorientasi positif jika ditempuh berlawanan arah jarum jam, sehingga wilayah berada di kiri. Pada lingkaran berpusat di asal, sudut yang meningkat menghasilkan arah ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lingkaran berjari-jari r, gunakan r(t) = (r cos t, r sin t), 0 ≤ t ≤ 2π. Turunannya r′(t) = (−r sin t, r cos t). Integral garisnya ∮<sub>C</sub> P dx + Q dy = ∫<sub>0</sub><sup>2π</sup> [P(r(t))(−r sin t) + Q(r(t))r cos t] dt.</p>
  <ol>
    <li>Pastikan wilayah berada di kiri lintasan; batas luar positif ditempuh berlawanan arah jarum jam.</li>
    <li>Substitusikan x = r cos t dan y = r sin t, dengan t meningkat dari 0 hingga 2π.</li>
    <li>Gunakan dx = −r sin t dt dan dy = r cos t dt dalam integral garis.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran berjari-jari 2 dan F = (−y/2, x/2). Untuk sudut menaik, P dx + Q dy = (−y/2)dx + (x/2)dy. Integral ∮<sub>C</sub> P dx + Q dy = πr² = 4π; arah terbalik memberi −4π.</p>
  <p>Latihan: lingkaran berjari-jari 3 berorientasi positif. Hitung integral F = (−y/2, x/2).<br>Jawaban: πr² = 9π.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas luar. Orientasi batas dalam wilayah berlubang dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab C Bab 2 dan orientasi Buku 24 Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sudut menurun tanpa menyadari bahwa arah dan tanda integral berbalik.</p>

  </details>

  <details>
  <summary><h3>B. Aturan wilayah di sebelah kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arah batas tak lazim dengan aturan wilayah di kiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah di kiri lintasan</li>
    <li>Pemeriksaan bentuk L</li>
    <li>Batas berlekuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif menempatkan wilayah D di kiri saat batas C ditempuh. Aturan ini berlaku pula pada batas berlekuk berbentuk L atau U.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan F = (P,Q) yang terdiferensialkan pada D dan batasnya, Teorema Green menyatakan ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Batas C harus berorientasi positif.</p>
  <ol>
    <li>Sketsakan batas dan tandai wilayahnya.</li>
    <li>Pilih arah tiap sisi agar wilayah berada di kiri saat sisi ditempuh.</li>
    <li>Periksa arah keseluruhan; batas sederhana tertutup positif berarah berlawanan jarum jam.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah L bertitik batas berurutan (0,0), (3,0), (3,1), (1,1), (1,3), (0,3), lalu kembali ke (0,0). Wilayah berada di kiri. Untuk F = (0,x), ∂Q/∂x − ∂P/∂y = 1. Luasnya 3 + 2 = 5, sehingga ∮<sub>C</sub> x dy = 5.</p>
  <p>Latihan: persegi panjang [0,2] × [0,3] berorientasi positif. Hitung ∮<sub>C</sub> x dy.<br>Jawaban: ∂Q/∂x = 1 dan luasnya 6, jadi integralnya 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas satu komponen; batas dengan beberapa komponen dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A dan orientasi Buku 24 Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, parameterisasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan wilayah di kanan atau memakai Teorema Green tanpa memeriksa orientasi.</p>

  </details>

  <details>
  <summary><h3>C. Menyesuaikan parameter dengan orientasi soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun parameter sesuai arah soal atau mengubah tanda hasil dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter sesuai arah soal</li>
    <li>Penyesuaian tanda</li>
    <li>Elips berarah terbalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan nilai parameter menentukan arah lintasan. Membalik arah mengubah tanda integral garis, bukan besar nilainya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −C adalah C dengan arah terbalik, ∫<sub>−C</sub> F · dr = −∫<sub>C</sub> F · dr. Untuk elips x = a cos t dan y = b sin t, 0 ≤ t ≤ 2π memberi arah berlawanan jarum jam. Mengganti t dengan −t membalik arah.</p>
  <ol>
    <li>Catat arah yang diminta dan bandingkan dengan parameterisasi.</li>
    <li>Jika arahnya sesuai, hitung ∫<sub>α</sub><sup>β</sup> F(r(t)) · r′(t) dt.</li>
    <li>Jika berlawanan, balik batas integral atau ubah tanda hasil.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips x = 3 cos t, y = 2 sin t, 0 ≤ t ≤ 2π, berarah berlawanan jarum jam. Untuk F = (y,0), ∮<sub>C</sub> y dx = ∫<sub>0</sub><sup>2π</sup> (2 sin t)(−3 sin t) dt = −6π. Arah terbalik memberi 6π.</p>
  <p>Latihan: integral pada arah baku bernilai 7. Berapa nilainya jika arah dibalik?<br>Jawaban: −7.</p>
  <h4>Batas Cakupan</h4>
  <p>Arah lintasan dinyatakan dalam soal atau terbaca dari parameter yang diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A, Subbab B, dan Subbab C Bab 2. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: <em>Double Integrals and Line Integrals in the Plane</em>, sesi 64–67, <em>Notes: Orienting the Boundary</em>; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage Learning (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan perubahan tanda saat arah parameter berbeda dari yang diminta.</p>

  </details>

  <details>
  <summary><h3>D. Memecah batas bersudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah batas poligon di titik sudut dan memberi parameter pada tiap sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik sudut memecah lintasan</li>
    <li>Parameter linear tiap sisi</li>
    <li>Contoh segi empat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas poligon terdiri atas ruas garis yang diparameterisasi dari satu titik sudut ke titik berikutnya. Urutan titik menentukan orientasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sisi dari A<sub>i</sub> = (x<sub>i</sub>, y<sub>i</sub>) ke A<sub>i+1</sub> = (x<sub>i+1</sub>, y<sub>i+1</sub>), gunakan r<sub>i</sub>(t) = A<sub>i</sub> + t(A<sub>i+1</sub> − A<sub>i</sub>), 0 ≤ t ≤ 1. Integral batas poligon ialah Σ<sub>i</sub> ∫<sub>0</sub><sup>1</sup> [P(r<sub>i</sub>(t))x′<sub>i</sub>(t) + Q(r<sub>i</sub>(t))y′<sub>i</sub>(t)] dt.</p>
  <ol>
    <li>Tulis titik sudut berurutan; untuk orientasi positif, urutkan berlawanan arah jarum jam.</li>
    <li>Untuk tiap sisi, hitung Δx = x<sub>i+1</sub> − x<sub>i</sub> dan Δy = y<sub>i+1</sub> − y<sub>i</sub>.</li>
    <li>Gunakan x(t) = x<sub>i</sub> + tΔx, y(t) = y<sub>i</sub> + tΔy, 0 ≤ t ≤ 1, lalu jumlahkan integral sisi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi bertitik (0,0), (2,0), (2,2), (0,2), berorientasi positif. Untuk F = (0,x), hanya sisi kanan menyumbang: x = 2 dan dy = 2 dt. Jadi ∮<sub>C</sub> x dy = ∫<sub>0</sub><sup>1</sup> 2(2) dt = 4.</p>
  <p>Latihan: gunakan titik (0,0), (3,0), (3,1), (0,1) dan F = (0,x). Hitung integral kelilingnya.<br>Jawaban: ∂Q/∂x = 1 dan luasnya 3, sehingga integralnya 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada poligon sederhana, bukan titik potong batas atau poligon dengan beberapa komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab B dan pembahasan batas bersegmen pada Bab 4. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah sisi atau memakai parameter yang tidak menghubungkan titik sudut berurutan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: orientasi yang berubah karena wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan orientasi batas luar dan lubang pada wilayah berlubang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi batas luar</li>
    <li>Arah berlawanan pada batas lubang</li>
    <li>Lubang tak bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas luar wilayah berlubang ditempuh berlawanan arah jarum jam, sedangkan batas lubang searah jarum jam. Dengan begitu, wilayah selalu berada di kiri lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika batas terdiri atas C<sub>0</sub>, C<sub>1</sub>, ..., C<sub>n</sub>, maka ∮<sub>∂D</sub> P dx + Q dy = Σ<sub>j=0</sub><sup>n</sup> ∮<sub>C<sub>j</sub></sub> P dx + Q dy. C<sub>0</sub> ialah batas luar; C<sub>1</sub> hingga C<sub>n</sub> ialah batas lubang dengan orientasi sesuai.</p>
  <ol>
    <li>Identifikasi batas luar dan semua lubang pada sketsa.</li>
    <li>Orientasikan batas luar berlawanan arah jarum jam.</li>
    <li>Orientasikan batas lubang searah jarum jam, lalu hitung dan jumlahkan integral tiap komponen.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi berukuran 6 × 4 dengan lubang persegi 2 × 1 di tengah memiliki luas bersih 24 − 2 = 22. Untuk F = (0,x), ∂Q/∂x = 1. Batas luar berarah berlawanan jarum jam dan batas lubang searah jarum jam. Teorema Green memberi ∮<sub>∂D</sub> x dy = 22.</p>
  <p>Latihan: persegi panjang 5 × 3 dengan lubang persegi 1 × 1. Hitung ∮<sub>∂D</sub> x dy untuk orientasi positif dan F = (0,x).<br>Jawaban: luas bersih 15 − 1 = 14, sehingga integralnya 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi beberapa komponen diperkenalkan di sini. Penerapan Teorema Green pada wilayah berlubang dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A sampai D dan melengkapi rangkaian orientasi batas. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, parameterisasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi arah sama pada batas luar dan lubang sehingga wilayah tidak selalu di kiri.</p>

  </details>

</details><details>
<summary><h2>Bab 9: Penilaian Integral Garis Rumit melalui Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membahas penanganan batas yang tidak dapat diparameterisasi. Contoh-contohnya menggunakan batas yang dapat diparameterisasi.</p>

<p><strong>Catatan:</strong> Bab ini menggunakan Teorema Green untuk mengubah integral garis yang sulit menjadi integral lipat yang lebih mudah dihitung.</p>

  <details>
  <summary><h3>A. Langkah penukaran integral garis ke integral ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah-langkah Teorema Green dan memilih bentuk perhitungan yang lebih ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan teorema dan bentuknya</li>
    <li>Perhitungan selisih turunan</li>
    <li>Contoh persegi panjang [1, 3] × [0, 2]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran dimulai dengan memilih bentuk Teorema Green, dilanjutkan dengan menghitung selisih turunan, lalu diakhiri dengan menghitung integral lipat pada wilayah. Urutan ini memastikan integran ditentukan dengan benar sebelum batas wilayah digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan vektor F = ⟨P, Q⟩ dan batas tertutup berorientasi positif, Teorema Green menyatakan ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Hitung selisih turunan tersebut, lalu integralkan pada wilayah D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil F = ⟨y², 3xy⟩ dan D = [1, 3] × [0, 2], dengan batas C berorientasi positif. Selisih turunannya adalah ∂(3xy)/∂x − ∂(y²)/∂y = 3y − 2y = y. Maka ∮<sub>C</sub> y² dx + 3xy dy = ∫<sub>1</sub><sup>3</sup>∫<sub>0</sub><sup>2</sup> y dy dx = 4. Latihan: hitung integral garis medan F = ⟨−y, x⟩ pada batas persegi panjang [0, 2] × [0, 1] yang berorientasi positif. Jawaban: selisih turunannya 1 − (−1) = 2, luas wilayahnya 2, sehingga integral garisnya 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mencakup wilayah dengan batas lengkung yang rumit. Contoh menggunakan persegi panjang, segitiga, dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A Bab 2 dan materi integral lipat dua Buku 19 Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, contoh penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum terjadi adalah menggunakan batas integral yang tidak sesuai dengan wilayah.</p>

  </details>

  <details>
  <summary><h3>B. Contoh lingkaran dengan hasil sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral garis yang rumit dan menyederhanakannya dengan menggunakan luas wilayah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan berpangkat tiga pada lingkaran</li>
    <li>Penyederhanaan melalui luas</li>
    <li>Contoh medan dengan curl skalar konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral garis dengan komponen berpangkat tinggi pada lingkaran dapat disederhanakan menjadi hasil kali curl skalar konstan dengan luas wilayah. Penyederhanaan ini menggunakan Teorema Green.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ∂Q/∂x − ∂P/∂y. Jika hasilnya konstan, kalikan konstanta tersebut dengan luas wilayah dan perhatikan orientasi batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨y³ − 3y, 3xy² + x⟩ pada batas cakram berjari-jari 2 yang berorientasi positif, diperoleh ∂Q/∂x − ∂P/∂y = (3y² + 1) − (3y² − 3) = 4. Luas cakram adalah 4π, sehingga integral garisnya bernilai 4 × 4π = 16π. Latihan: gunakan medan yang sama pada batas cakram berjari-jari 1 dengan orientasi positif. Jawaban: curl skalar tetap 4 dan luas cakram π, sehingga integral garisnya 4π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulas medan yang curl skalarnya tidak konstan. Untuk medan semacam itu, integral ganda perlu dihitung sesuai bentuk integrannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan rumus luas lingkaran Buku 21 Bab 1. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, contoh penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum terjadi adalah mengabaikan tanda yang ditentukan oleh orientasi batas.</p>

  </details>

  <details>
  <summary><h3>C. Contoh dengan wilayah bersegmen dan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan wilayah dan menghitung integral lipatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah yang terdiri atas segmen dan busur</li>
    <li>Pemilihan urutan integrasi</li>
    <li>Contoh setengah cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah campuran dapat diuraikan berdasarkan urutan integrasi yang paling sederhana. Penguraian ini menentukan batas integral lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setengah cakram satuan di atas sumbu x adalah D = {(x, y): −1 ≤ x ≤ 1, 0 ≤ y ≤ √(1 − x²)}. Dengan urutan dy dx, batas integral mengikuti irisan vertikal wilayah tersebut.</p>
  <ol>
    <li>Tentukan batas x dari titik paling kiri hingga paling kanan, yaitu −1 ≤ x ≤ 1.</li>
    <li>Untuk setiap x tetap, tentukan batas y, yaitu 0 ≤ y ≤ √(1 − x²).</li>
    <li>Tulis integral sebagai ∬<sub>D</sub> f(x, y) dA = ∫<sub>−1</sub><sup>1</sup>∫<sub>0</sub><sup>√(1−x²)</sup> f(x, y) dy dx.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung integral ∬<sub>D</sub> x dA pada setengah cakram satuan di atas sumbu x. Karena integran x ganjil terhadap x dan batas wilayah simetris terhadap sumbu y, nilainya 0. Latihan: hitung ∬<sub>D</sub> y dA pada wilayah yang sama. Jawaban: ∫<sub>−1</sub><sup>1</sup>∫<sub>0</sub><sup>√(1−x²)</sup> y dy dx = ½∫<sub>−1</sub><sup>1</sup>(1 − x²) dx = 2/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah dengan batas yang melibatkan bentuk akar rumit. Contoh dibatasi pada bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan materi urutan integrasi Buku 19 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Double Integrals and Line Integrals in the Plane</em>, sesi 64–67, catatan <em>Evaluating Hard Line Integrals</em>; Marsden dan Tromba, <em>Vector Calculus</em>, edisi ke-6, W.H. Freeman (2012), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum terjadi adalah memilih urutan integrasi yang memerlukan penguraian wilayah lebih banyak.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dengan medan yang integrannya nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang bernilai nol dan menyimpulkan hasil integral tanpa perhitungan panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih turunan bernilai nol</li>
    <li>Hasil nol pada lintasan tertutup dalam kondisi yang sesuai</li>
    <li>Contoh medan konservatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika selisih turunan bernilai nol di seluruh wilayah yang dibatasi oleh lintasan tertutup sederhana, Teorema Green menyatakan bahwa integral garis pada lintasan tersebut bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ∂Q/∂x − ∂P/∂y. Jika hasilnya nol di seluruh wilayah dan batasnya tertutup sederhana, integral garisnya bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2x, 2y⟩ pada lingkaran satuan berorientasi positif, diperoleh ∂Q/∂x − ∂P/∂y = 0 − 0 = 0. Jadi, integral garisnya adalah 0. Latihan: periksa F = ⟨y², 2xy⟩ pada batas persegi panjang [0, 1] × [0, 2] berorientasi positif. Jawaban: ∂Q/∂x − ∂P/∂y = 2y − 2y = 0, sehingga integral garisnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mencakup wilayah berlubang dengan curl skalar nol. Kasus tersebut dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan sifat medan konservatif Buku 25 Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, contoh penilaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum terjadi adalah menghitung integral secara panjang padahal selisih turunannya sudah bernilai nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penukaran yang menambah pekerjaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai beban perhitungan dan mempertahankan bentuk integral garis jika bentuk itu lebih sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral lipat yang lebih sulit</li>
    <li>Pemilihan bentuk berdasarkan beban perhitungan</li>
    <li>Contoh medan sederhana pada batas tertutup berlekuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran menjadi integral lipat tidak selalu meringankan perhitungan, terutama jika batas wilayah sulit ditentukan. Dalam keadaan tersebut, integral garis langsung dapat menjadi pilihan yang lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan integral garis ∮<sub>C</sub> P dx + Q dy dengan integral ganda ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Pilih bentuk dengan integran dan batas yang lebih sederhana. Untuk medan konstan F = ⟨1, 0⟩ pada lintasan tertutup, ∮<sub>C</sub> dx = 0.</p>
  <ol>
    <li>Tuliskan bentuk integral garis dan integral ganda yang terkait.</li>
    <li>Nilai kesulitan memparametrisasi setiap segmen C dan menyusun batas integral pada D.</li>
    <li>Pilih bentuk yang lebih sederhana. Untuk F = ⟨1, 0⟩ pada batas tertutup berbentuk huruf L, gunakan ∮<sub>C</sub> dx = 0.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil batas tertutup berbentuk huruf L dengan titik sudut berurutan (0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2), lalu kembali ke (0, 0). Untuk medan F = ⟨1, 0⟩, integral garisnya adalah ∮<sub>C</sub> dx = 0 karena lintasan tertutup. Latihan: pilih cara menghitung integral medan F = ⟨1, 0⟩ pada batas persegi panjang [0, 3] × [0, 2] berorientasi positif. Jawaban: gunakan integral garis langsung, ∮<sub>C</sub> dx = 0. Teorema Green juga memberi hasil yang sama karena curl skalarnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan waktu perhitungan secara terperinci. Penilaian didasarkan pada bentuk aljabar dan kerumitan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A sampai D dan menutup rangkaian pembahasan tentang penilaian integral garis. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, contoh penerapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum terjadi adalah mengubah integral garis menjadi integral lipat tanpa menilai kerumitan wilayahnya.</p>

  </details>

</details><details>
<summary><h2>Bab 10: Wilayah dengan Beberapa Lubang dan Perluasan Teorema</h2></summary>

<p><strong>Batas bab:</strong> Terbatas pada wilayah dengan satu atau dua lubang; tidak mencakup perhitungan bilangan lilit.</p>

<p><strong>Catatan:</strong> Hitung integral pada wilayah berlubang dengan membatasi medan pada wilayah dan menjumlahkan integral di sepanjang batasnya.</p>

  <details>
  <summary><h3>A. Memecah wilayah berlubang dengan potongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong wilayah dan menjelaskan pembatalan kontribusi batas bantu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potongan dari lubang ke batas luar</li>
    <li>Orientasi berlawanan pada kedua sisinya</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potong wilayah berlubang melalui kurva yang menghubungkan batas lubang ke batas luar. Pada batas wilayah hasil potongan, kedua sisi potongan ditempuh dengan arah berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika C adalah satu sisi potongan, kontribusi kedua sisinya saling meniadakan: ∫<sub>C</sub> F · dr + ∫<sub>−C</sub> F · dr = 0.</p>
  <ol>
    <li>Buat potongan dari setiap lubang ke batas luar atau jaringan potongan.</li>
    <li>Bagi wilayah dan tandai orientasi positif setiap bagian, termasuk kedua sisi potongan.</li>
    <li>Jumlahkan integral batas. Potongan saling meniadakan; tersisa batas luar dan batas lubang dengan orientasi sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada cincin yang dipotong sepanjang satu ruas, integral pada satu sisi potongan bernilai 5. Sisi berorientasi sebaliknya bernilai −5, sehingga jumlahnya 5 + (−5) = 0.</p>
  <p><strong>Latihan:</strong> Wilayah dengan dua lubang dipotong melalui dua ruas. Kontribusi pada satu sisi setiap ruas berturut-turut 3 dan −2. Tentukan jumlah kontribusi seluruh sisi potongan.</p>
  <p><strong>Jawaban:</strong> Sisi berlawanan bernilai −3 dan 2. Jumlah kontribusi ialah 3 − 3 − 2 + 2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas potongan lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep batas dan integral garis dari Subbab A Bab 1 serta penggabungan wilayah dari Bab 3. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arah yang sama pada kedua sisi potongan, padahal orientasinya berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Menjumlahkan sirkulasi seluruh batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi batas dan menjumlahkannya dengan orientasi benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar berorientasi berlawanan arah jarum jam</li>
    <li>Batas lubang berorientasi searah jarum jam</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi wilayah berlubang adalah jumlah integral garis pada batas luar dan semua batas lubang. Orientasi positifnya berlawanan arah jarum jam pada batas luar dan searah jarum jam pada batas lubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan F = ⟨P, Q⟩ pada D, Teorema Green menyatakan ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (Q<sub>x</sub> − P<sub>y</sub>) dA. Batas ∂D mencakup batas luar dan semua lubang dengan orientasi positif wilayah.</p>
  <ol>
    <li>Daftar batas luar dan lubang, lalu tetapkan orientasi positif.</li>
    <li>Hitung integral garis tiap batas atau integral ganda pada wilayah jika Teorema Green dapat diterapkan.</li>
    <li>Jumlahkan dengan orientasi benar. Untuk F = ⟨x − 2y, 3x + y⟩, Q<sub>x</sub> − P<sub>y</sub> = 3 − (−2) = 5.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada cincin berjari-jari luar R = 3 dan dalam r = 1, ambil F = ⟨x − 2y, 3x + y⟩. Karena Q<sub>x</sub> − P<sub>y</sub> = 5 dan luas cincin π(3<sup>2</sup> − 1<sup>2</sup>) = 8π, sirkulasi totalnya 5 · 8π = 40π.</p>
  <p><strong>Latihan:</strong> Hitung sirkulasi medan F = ⟨x − 2y, 3x + y⟩ pada cincin berjari-jari luar 2 dan dalam 1.</p>
  <p><strong>Jawaban:</strong> Q<sub>x</sub> − P<sub>y</sub> = 5 dan luas cincin π(2<sup>2</sup> − 1<sup>2</sup>) = 3π. Sirkulasinya 5 · 3π = 15π.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada wilayah dengan satu atau dua lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab A serta konsep orientasi dan Teorema Green dari Bab 8. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi batas lubang yang berlawanan dengan batas luar.</p>

  </details>

  <details>
  <summary><h3>C. Kasus medan dengan singularitas di lubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Teorema Green dan menjelaskan sirkulasi yang tetap saat ukuran lubang berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas di dalam lubang</li>
    <li>Rotasi nol di luar lubang</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika singularitas berada di dalam lubang, medan dapat terdefinisi dan memiliki turunan parsial kontinu pada wilayah berlubang. Untuk F = ⟨−y, x⟩/(x<sup>2</sup> + y<sup>2</sup>), rotasi Q<sub>x</sub> − P<sub>y</sub> nol di luar titik asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan singularitas berada di dalam lubang, bukan pada wilayah atau batas. Jika syarat Teorema Green terpenuhi, integral ganda rotasi nol, sehingga jumlah sirkulasi batas berorientasi positif wilayah nol. Sirkulasi batas luar CCW sama dengan batas lubang CCW, tetapi batas lubang berorientasi positif wilayah dilalui CW, sehingga tandanya negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk F = ⟨−y, x⟩/(x<sup>2</sup> + y<sup>2</sup>) pada cincin berpusat di asal dengan jari-jari dalam 1 dan luar 2, sirkulasi setiap lingkaran berjari-jari ρ berorientasi CCW adalah 2π untuk ρ &gt; 0. Jadi, sirkulasi batas luar CCW dan batas lubang CCW masing-masing 2π. Dalam orientasi positif wilayah, batas luar CCW dan batas lubang CW memberi 2π − 2π = 0.</p>
  <p><strong>Latihan:</strong> Untuk medan yang sama pada cincin berjari-jari dalam 0,5 dan luar 3, hitung sirkulasi batas luar dan batas lubang jika keduanya berorientasi CCW.</p>
  <p><strong>Jawaban:</strong> Kedua lingkaran memiliki sirkulasi 2π. Jadi, batas luar CCW = 2π dan batas lubang CCW = 2π. Jika batas lubang berorientasi CW sesuai orientasi positif wilayah, kontribusinya −2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup satu titik singular.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab B serta konsep medan dan integral garis. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Double Integrals and Line Integrals in the Plane</em>, sesi 64–67, <em>Notes: Multiply Connected Regions</em>; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua sirkulasi CCW saling meniadakan. Keduanya 2π; pembatalan terjadi karena batas lubang pada orientasi positif dilalui CW.</p>

  </details>

  <details>
  <summary><h3>D. Perluasan teorema pada batas bercabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun, mengorientasikan, dan mengintegralkan komponen batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dengan beberapa komponen</li>
    <li>Penjumlahan aljabar integral</li>
    <li>Contoh wilayah berbentuk huruf C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas wilayah dapat terdiri atas beberapa kurva atau segmen. Integral batas gabungan adalah jumlah integral setiap komponen sesuai orientasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gambarkan batas dan bagi menjadi komponen atau segmen tak tumpang tindih. Catat titik awal, akhir, dan arah setiap bagian.</li>
    <li>Tetapkan orientasi agar wilayah berada di sebelah kiri lintasan. Hitung integral tiap bagian atau gunakan Teorema Green jika syarat terpenuhi.</li>
    <li>Jumlahkan secara aljabar: ∮<sub>∂D</sub> P dx + Q dy = Σ<sub>i</sub> ∫<sub>Cᵢ</sub> P dx + Q dy.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Batas berbentuk C terdiri atas tiga komponen. Jika integralnya berturut-turut 4, −1, dan 2, integral batas gabungan adalah 4 + (−1) + 2 = 5.</p>
  <p><strong>Latihan:</strong> Batas wilayah berbentuk tapal kuda terdiri atas empat segmen. Nilai integral berturut-turut 3, 2, −4, dan 1. Tentukan integral batas gabungan.</p>
  <p><strong>Jawaban:</strong> Integral batas gabungan adalah 3 + 2 − 4 + 1 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua atau tiga komponen, atau segmen dengan orientasi jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab A dan B serta konsep orientasi dari Bab 8. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan integral komponen tanpa memperhatikan arah lintasan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: wilayah berlubang yang lubangnya bersinggungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa persinggungan dan menentukan apakah wilayah perlu dibagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang bersinggungan</li>
    <li>Keterhubungan wilayah tersisa</li>
    <li>Contoh dua lubang bersinggungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persinggungan dua lubang tidak selalu memecah wilayah tersisa. Periksa bentuk dan keterhubungannya sebelum menerapkan Teorema Green. Jika wilayah terbagi menjadi beberapa bagian yang memenuhi syarat, hitung tiap bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap bagian D yang memenuhi syarat Teorema Green, gunakan ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA dengan orientasi batas yang sesuai.</p>
  <ol>
    <li>Gambarkan batas luar dan lubang, lalu tandai titik persinggungan.</li>
    <li>Periksa apakah wilayah tersisa benar-benar terpisah. Persinggungan tidak otomatis memecah wilayah.</li>
    <li>Terapkan Teorema Green pada setiap bagian yang memenuhi syarat, lalu jumlahkan dengan arah batas yang benar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Di dalam cakram berjari-jari 5 terdapat dua lubang berjari-jari 1, berpusat di (−1, 0) dan (1, 0). Keduanya bersinggungan di (0, 0). Persinggungan tidak membagi wilayah tersisa: daerah atas dan bawah titik singgung masih dapat terhubung melalui sisi luar kedua lubang.</p>
  <p><strong>Latihan:</strong> Di dalam cakram berjari-jari 6 terdapat dua lubang berjari-jari 1, berpusat di (−2, 0) dan (2, 0). Apakah keduanya bersinggungan?</p>
  <p><strong>Jawaban:</strong> Jarak pusatnya 4, sedangkan jumlah jari-jarinya 1 + 1 = 2. Karena 4 &gt; 2, kedua lubang tidak bersinggungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup lubang yang berimpit sebagian; paling banyak dua lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab A sampai D dan menutup pembahasan wilayah berlubang. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persinggungan dua lubang pasti memisahkan wilayah tersisa.</p>

  </details>

</details><details>
<summary><h2>Bab 11: Aplikasi Sirkulasi dan Fluks pada Medan Fluida Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Bab ini menghitung sirkulasi dan fluks dari medan kecepatan yang diberikan, tanpa menyelesaikan persamaan gerak fluida.</p>
<p><strong>Catatan:</strong> Dua bentuk Teorema Green menggambarkan putaran dan aliran keluar; orientasi positif batas selalu berlawanan arah jarum jam.</p>

<details>
<summary><h3>A. Membaca pusaran dan sumber dari medan kecepatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan sirkulasi dan fluks, memilih bentuk Teorema Green, serta menafsirkan tandanya.</p>
<h4>Poin bahasan</h4>
<p>Sirkulasi mengukur kecenderungan putar, sedangkan fluks mengukur aliran bersih keluar. Keduanya dapat berbeda pada medan yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk <strong>F</strong> = ⟨P,Q⟩ pada D berbatas positif C, sirkulasi ialah ∮<sub>C</sub> P dx + Q dy dan fluks keluar ialah ∮<sub>C</sub> P dy − Q dx. Keduanya terkait dengan curl skalar ∂Q/∂x − ∂P/∂y dan divergensi ∂P/∂x + ∂Q/∂y. Tanda positif menunjukkan putaran berlawanan arah jarum jam atau aliran bersih keluar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y) dA dan ∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub>(∂P/∂x + ∂Q/∂y) dA.</p>
<ol>
<li>Tentukan apakah yang diminta sirkulasi atau fluks keluar.</li>
<li>Untuk sirkulasi, hitung ∂Q/∂x − ∂P/∂y; untuk fluks, hitung ∂P/∂x + ∂Q/∂y.</li>
<li>Integralkan pada D, lalu tafsirkan tanda dan satuannya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨−2y, 2x⟩ pada cakram satuan memiliki curl 2 − (−2) = 4 dan divergensi 0 + 0 = 0. Karena luasnya π, sirkulasi = 4π dan fluks keluar = 0. Latihan: untuk F = ⟨x, y⟩ pada cakram berjari-jari 2, hitung sirkulasi dan fluks keluar. Jawaban: curl = 0, divergensi = 2, luas = 4π, sirkulasi = 0, dan fluks keluar = 8π.</p>
<h4>Batas Cakupan</h4>
<p>Medan diasumsikan cukup mulus pada wilayah dan batasnya. Interpretasi fluida bersifat kualitatif dan tidak mencakup sifat fisik seperti viskositas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan integral garis dan turunan parsial dari bab sebelumnya sebagai dasar perbandingan medan. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage, 2021, §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan tertukar antara bentuk sirkulasi dan fluks atau mengabaikan orientasi batas. Tentukan dahulu besaran yang diminta.</p>
</details>

<details>
<summary><h3>B. Wilayah dengan sumber di dalam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung fluks keluar saat divergensi positif dan membandingkannya dengan luas wilayah.</p>
<h4>Poin bahasan</h4>
<p>Divergensi positif menandakan sumber bersih. Fluks total merupakan integral divergensi dan pada cakram sederhana dapat ditentukan dari luas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F = ⟨P,Q⟩, div F = ∂P/∂x + ∂Q/∂y. Divergensi positif di D menandakan aliran bersih keluar; fluks total bergantung pada luas dan sebaran divergensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub>(∂P/∂x + ∂Q/∂y) dA; jika div F = k konstan, fluks keluar = k · Luas(D).</p>
<ol>
<li>Turunkan P terhadap x dan Q terhadap y, lalu jumlahkan untuk memperoleh div F.</li>
<li>Jika hasilnya k konstan, tentukan luas D dan hitung k · Luas(D).</li>
<li>Nilai positif berarti fluks bersih keluar, sedangkan nilai negatif berarti ke dalam.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨3x, 3y⟩ pada cakram berjari-jari 2 memiliki div F = 3 + 3 = 6 dan luas 4π, sehingga fluks keluar = 6(4π) = 24π. Latihan: hitung fluks keluar F = ⟨2x, 2y⟩ pada cakram berjari-jari 3. Jawaban: divergensi = 4, luas = 9π, dan fluks keluar = 36π.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan divergensi konstan agar hubungannya dengan luas terlihat langsung. Jika divergensi berubah terhadap posisi, hitung integral ganda dengan batas yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan bentuk fluks Teorema Green dan mengembangkan konsep sumber dari Subbab A. Divergensi mengukur aliran bersih setempat. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax, 2016, §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Fluks bukan sekadar nilai divergensi: divergensi bersifat lokal, sedangkan fluks total adalah integralnya pada seluruh wilayah.</p>
</details>

<details>
<summary><h3>C. Wilayah dengan putaran merata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung sirkulasi saat curl skalar konstan dan menjelaskan hubungannya dengan luas.</p>
<h4>Poin bahasan</h4>
<p>Curl skalar mengukur putaran lokal, sedangkan sirkulasi mengintegralkannya pada wilayah. Medan putar tegar pada cakram menjadi contoh langsung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F = ⟨P,Q⟩, curl skalar ialah ∂Q/∂x − ∂P/∂y. Jika nilainya konstan c, sirkulasi pada batas positif C sama dengan c dikalikan luas D; tanda c menunjukkan arah kecenderungan putar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y) dA; untuk curl skalar konstan c, sirkulasi = c · Luas(D).</p>
<ol>
<li>Hitung ∂Q/∂x − ∂P/∂y dengan urutan tersebut.</li>
<li>Tentukan luas wilayah yang dibatasi C.</li>
<li>Kalikan curl skalar konstan dengan luas dan tafsirkan tandanya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨−3y, 3x⟩ memiliki curl skalar = 3 − (−3) = 6. Pada cakram berjari-jari 2, luasnya 4π sehingga sirkulasi = 24π. Latihan: curl skalar tetap −2 pada wilayah berluas 5; tentukan sirkulasinya. Jawaban: (−2)(5) = −10, sehingga sirkulasi = −10.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan langsung dengan luas berlaku bila curl skalar konstan. Jika curl berubah tanda atau besar, sirkulasi ditentukan oleh integral keseluruhan dan dapat mengalami pembatalan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi pembacaan sumber pada Subbab B dengan pembacaan putaran. Keduanya berasal dari turunan komponen medan, tetapi memakai kombinasi berbeda. Sumber: MIT OpenCourseWare 18.02SC, <em>Notes: Applications of Green's Theorem</em>; Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage, 2021, §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengalikan curl dengan keliling karena Teorema Green mengintegralkan curl terhadap luas, bukan panjang batas.</p>
</details>

<details>
<summary><h3>D. Membandingkan dua wilayah pada medan yang sama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan sirkulasi atau fluks pada dua wilayah dan menentukan kapan perbandingan luas berlaku.</p>
<h4>Poin bahasan</h4>
<p>Jika curl atau divergensi konstan, perbandingan hasil pada dua wilayah mengikuti rasio luas, termasuk untuk cakram berjari-jari berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika curl skalar konstan c, sirkulasi pada D ialah cA; jika divergensi konstan k, fluks keluar ialah kA. Untuk D<sub>1</sub> dan D<sub>2</sub>, rasio hasil sama dengan A<sub>1</sub>/A<sub>2</sub> bila c atau k tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk curl konstan c, Γ<sub>1</sub>/Γ<sub>2</sub> = A<sub>1</sub>/A<sub>2</sub>; untuk divergensi konstan k, Φ<sub>1</sub>/Φ<sub>2</sub> = A<sub>1</sub>/A<sub>2</sub>; luas cakram berjari-jari r ialah πr².</p>
<ol>
<li>Tentukan besaran yang dibandingkan dan pastikan curl atau divergensinya konstan.</li>
<li>Hitung luas kedua wilayah; untuk cakram gunakan πr².</li>
<li>Gunakan rasio luas dan periksa tanda faktor konstan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨−y, x⟩ memiliki curl skalar = 2. Cakram berjari-jari 1 memiliki sirkulasi 2π, sedangkan cakram berjari-jari 3 memiliki sirkulasi 18π. Rasionya 9, sama dengan rasio luas 9π/π. Latihan: untuk F = ⟨2x, 2y⟩, bandingkan fluks keluar pada cakram berjari-jari 1 dan 4. Jawaban: divergensi = 4, fluksnya 4π dan 64π, sehingga rasio fluks wilayah besar terhadap kecil = 16.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan luas tidak langsung berlaku jika curl atau divergensi berubah terhadap posisi; kedua integral ganda harus dihitung terpisah.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai rumus Subbab B dan C untuk membandingkan hasil tanpa menghitung ulang batas, termasuk saat luas diketahui tetapi bentuk wilayah sulit. Sumber: Thomas, Weir, dan Hass, <em>Thomas' Calculus</em>, edisi ke-14, Pearson, 2018, §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Untuk nilai lokal konstan, rasio sirkulasi atau fluks mengikuti rasio luas, bukan keliling; luas cakram berbanding dengan kuadrat jari-jari.</p>
</details>

<details>
<summary><h3>E. Kasus batas: wilayah yang memuat sumber dan pusaran sekaligus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung fluks dan sirkulasi dari medan gabungan serta membedakan turunan yang menentukan keduanya.</p>
<h4>Poin bahasan</h4>
<p>Medan dapat memiliki divergensi dan curl skalar tak nol. Karena itu, bentuk fluks dan sirkulasi perlu diterapkan terpisah, termasuk pada medan linear di cakram.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan dapat memiliki sumber bersih sekaligus kecenderungan berputar. Divergensi menentukan fluks keluar dan curl skalar menentukan sirkulasi, sehingga nilai salah satunya tidak menentukan nilai yang lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fluks keluar = ∬<sub>D</sub>(∂P/∂x + ∂Q/∂y) dA dan sirkulasi = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y) dA. Untuk F = ⟨2x − y, x + 3y⟩ pada cakram satuan, divergensi = 2 + 3 = 5 dan curl skalar = 1 − (−1) = 2; karena luas cakram π, fluks = 5π dan sirkulasi = 2π.</p>
<ol>
<li>Identifikasi P dan Q dari komponen medan.</li>
<li>Hitung div F = ∂P/∂x + ∂Q/∂y dan curl skalar = ∂Q/∂x − ∂P/∂y secara terpisah.</li>
<li>Integralkan masing-masing hasil pada D; jika konstan, kalikan dengan luas D.</li>
<li>Laporkan fluks dan sirkulasi sebagai jawaban berbeda beserta tanda dan satuannya.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = ⟨x − 2y, 4x + 2y⟩ pada cakram berjari-jari 2 memiliki divergensi = 1 + 2 = 3 dan curl skalar = 4 − (−2) = 6. Luasnya 4π, maka fluks keluar = 12π dan sirkulasi = 24π. Latihan: hitung kedua besaran untuk F = ⟨3x − y, 2x + y⟩ pada cakram satuan. Jawaban: divergensi = 3 + 1 = 4, curl skalar = 2 − (−1) = 3, fluks keluar = 4π, dan sirkulasi = 3π.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai komponen linear sehingga divergensi dan curl skalar konstan. Medan dengan singularitas atau komponen yang tidak terdiferensialkan perlu diperiksa sebelum Teorema Green diterapkan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan penafsiran sumber pada Subbab B dan putaran pada Subbab C untuk menegaskan bahwa fluks dan sirkulasi memberi informasi berbeda tentang medan yang sama. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax, 2016, §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Adanya sumber tidak meniadakan putaran, atau sebaliknya. Hitung divergensi dan curl skalar secara mandiri, lalu gunakan bentuk Teorema Green yang sesuai.</p>
</details>

</details><details>
<summary><h2>Bab 12: Kesalahan Umum Penerapan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak membahas kesalahan pada teorema Stokes dan Gauss; daftarnya terdapat pada Buku 27 dan Buku 28.</p>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan orientasi, kelalaian memeriksa kontinuitas, dan kekeliruan membedakan bentuk sirkulasi dengan fluks.</p>

  <details>
  <summary><h3>A. Orientasi batas yang terbalik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali orientasi terbalik dan memperbaiki tanda hasil integral garis.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda hasil, pemeriksaan arah batas, dan persegi dengan orientasi searah atau berlawanan arah jarum jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi batas terbalik membalik tanda hasil integral garis dibandingkan orientasi positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk orientasi positif, ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Jika orientasi dibalik, ∮<sub>−∂D</sub> P dx + Q dy = −∮<sub>∂D</sub> P dx + Q dy.<ol><li>Tentukan arah penelusuran batas dan pastikan apakah orientasinya positif atau terbalik.</li><li>Hitung integral dengan orientasi positif menggunakan Teorema Green atau integral garis langsung.</li><li>Jika orientasinya searah jarum jam, balik tanda hasil integral berorientasi positif.</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨−y, x⟩ pada persegi satuan [0,1] × [0,1], orientasi positif memberi 2, sedangkan orientasi searah jarum jam memberi −2. Jawaban: −2. Latihan: hitung integral F = ⟨−y, x⟩ pada persegi [0,2] × [0,2] dengan orientasi searah jarum jam. Jawaban: −8.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi wilayah berlubang dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab C Bab 2 dan orientasi Bab 8; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan orientasi searah jarum jam pada batas luar tanpa membalik tanda hasil.</p>
  </details>

  <details>
  <summary><h3>B. Menukar bentuk sirkulasi dengan bentuk fluks</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bentuk sirkulasi dan fluks serta memilih bentuk yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan integran, hasil nol yang perlu diperiksa, serta medan radial dan medan putar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi memakai ∂Q/∂x − ∂P/∂y, sedangkan fluks memakai ∂P/∂x + ∂Q/∂y; pertukaran keduanya mengubah hasil, dan fluks medan putar tegar bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk sirkulasi: ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Bentuk fluks keluar: ∮<sub>∂D</sub> P dy − Q dx = ∬<sub>D</sub> (∂P/∂x + ∂Q/∂y) dA.<ol><li>Kenali apakah soal meminta sirkulasi sepanjang batas atau aliran keluar melalui batas.</li><li>Untuk integral P dx + Q dy, gunakan bentuk sirkulasi dengan integran ∂Q/∂x − ∂P/∂y.</li><li>Untuk aliran keluar, gunakan bentuk fluks dengan integran ∂P/∂x + ∂Q/∂y.</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran satuan berorientasi positif, F = ⟨−y, x⟩ memiliki sirkulasi 2π dan fluks 0. Jawaban: untuk sirkulasi, hasilnya 2π. Latihan: pilih bentuk Teorema Green untuk aliran keluar F = ⟨x, y⟩ melalui lingkaran satuan dan tentukan nilainya. Jawaban: bentuk fluks, 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup dua bentuk standar Teorema Green.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab A Bab 2 dan Subbab C Bab 7; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bentuk sirkulasi untuk soal aliran keluar.</p>
  </details>

  <details>
  <summary><h3>C. Lupa memeriksa kontinuitas medan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kontinuitas dan menghindari penerapan teorema saat syaratnya gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Singularitas di dalam wilayah, hasil teorema yang menyimpang, dan medan berlubang di titik (1,0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singularitas di dalam wilayah menggagalkan syarat Teorema Green, sehingga kontinuitas medan dan turunan parsialnya harus diperiksa sebelum teorema digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan P, Q, dan turunan parsialnya kontinu pada seluruh D; jika tidak, kesamaan ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA tidak dapat langsung digunakan.<ol><li>Temukan titik di D tempat P, Q, ∂P/∂y, atau ∂Q/∂x tidak terdefinisi atau tidak kontinu.</li><li>Periksa apakah titik tersebut berada di bagian dalam atau pada batas D.</li><li>Jika ada singularitas di D, jangan gunakan teorema langsung; F = ⟨−y, x−1⟩/((x−1)² + y²) singular di (1,0), yang berada di dalam persegi [0,2] × [−1,1].</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x−1⟩/((x−1)² + y²) pada persegi [0,2] × [−1,1] tidak terdefinisi di (1,0) di dalam persegi. Jawaban: Teorema Green tidak dapat diterapkan langsung. Latihan: periksa G = ⟨0, 1/y⟩ pada persegi [0,1] × [0,1]. Jawaban: G tidak terdefinisi pada y = 0 di batas, sehingga syarat kontinuitas gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan singularitas dengan mengeluarkan lubang dari wilayah dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab A Bab 4 dan Subbab C Bab 10; sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sessions 64–67, <em>Notes: Common Errors with Green's Theorem</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em>, edisi ke-14, Pearson (2018), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Green pada wilayah yang memuat singularitas medan.</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan batas lubang</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung semua batas wilayah berlubang dan memperbaiki hasil yang mengabaikan batas lubang.</p>
  <h4>Poin bahasan</h4>
  <p>Batas lubang yang terlewat, perbedaan hasil dengan perhitungan langsung, serta wilayah berbatas elips dan berlubang lingkaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah berlubang memiliki batas luar dan dalam yang harus dihitung dengan orientasi tepat agar hasil tidak keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan seluruh batas dalam ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA; batas luar berorientasi berlawanan arah jarum jam dan batas lubang searah jarum jam, sementara untuk F = ⟨−y, 2x⟩, ∂Q/∂x − ∂P/∂y = 2 − (−1) = 3.<ol><li>Identifikasi batas luar dan semua lubang.</li><li>Hitung integral pada seluruh wilayah atau jumlahkan integral di setiap komponen batas dengan orientasi tepat.</li><li>Untuk wilayah di dalam elips 4x² + y² = 16 dan di luar lingkaran x² + y² = 1, luasnya 8π − π = 7π, sehingga sirkulasi F = ⟨−y, 2x⟩ adalah 3 × 7π = 21π.</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi F = ⟨−y, 2x⟩ di dalam elips 4x² + y² = 16 dan di luar lingkaran x² + y² = 1. Jawaban: 21π. Latihan: hitung sirkulasi medan yang sama pada cincin berjari-jari luar 3 dan dalam 1. Jawaban: 3π(9 − 1) = 24π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada wilayah dengan satu lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab B Bab 10 dan Subbab A bab ini; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya batas luar wilayah berlubang.</p>
  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kekeliruan yang terjadi bersamaan dengan membandingkan dua jalur perhitungan.</p>
  <h4>Poin bahasan</h4>
  <p>Kesalahan tanda dan batas yang berpasangan, perbandingan dua jalur, serta wilayah bersegmen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan orientasi dan penentuan batas dapat saling menutupi; bandingkan integral garis langsung dengan hasil Teorema Green untuk mendeteksinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><ol><li>Hitung integral garis langsung dengan membagi batas berorientasi positif menjadi segmen: Γ<sub>garis</sub> = Σᵢ ∫<sub>Cᵢ</sub> P dx + Q dy.</li><li>Hitung terpisah dengan Teorema Green: Γ<sub>lipat</sub> = ∬D (Qₓ − Pᵧ) dA; untuk F = ⟨2x, 2y⟩, Qₓ − Pᵧ = 0.</li><li>Bandingkan hasil dan periksa orientasi, batas wilayah, serta kontinuitas turunan; hasil sama belum menjamin benar jika syarat teorema gagal atau integran nol.</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2x, 2y⟩ pada persegi [0,1] × [0,1] berorientasi positif, hitung integral garis dan integral ganda Teorema Green. Jawaban: keduanya 0 karena Qₓ − Pᵧ = 0. Latihan: hitung keduanya untuk medan sama pada persegi [0,2] × [0,1] berorientasi positif. Jawaban: keduanya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dilakukan secara manual, bukan otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab A sampai D dan menutup rangkaian kesalahan umum; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil dua jalur yang cocok tanpa memeriksa integran dan syarat teorema.</p>
  </details>

  <details>
  <summary><h3>F. Menghitung integral lipat dengan batas terbalik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun batas integral lipat dengan benar dan memperbaiki urutannya.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas dan bawah tertukar, luas bernilai negatif, dan wilayah tipe I.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral lipat yang tertukar membalik tanda dan dapat menghasilkan luas negatif, sehingga batas harus disusun dari bawah ke atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk wilayah tipe I, ∬D 1 dA = ∫ₐᵇ ∫<sub>g₁(x)</sub><sup>g₂(x)</sup> 1 dy dx dengan g₁(x) ≤ g₂(x); membalik batas dalam tanpa mengubah tanda menghasilkan nilai negatif.<ol><li>Tentukan rentang x dan kurva bawah g₁ serta kurva atas g₂.</li><li>Pastikan g₁(x) ≤ g₂(x); jika tertukar, tukar batas atau sertakan tanda minus.</li><li>Untuk 0 ≤ x ≤ 1, 0 ≤ y ≤ 2x, gunakan ∫₀¹∫₀²ˣ 1 dy dx; untuk 0 ≤ x ≤ 1, 1 ≤ y ≤ 3, gunakan ∫₀¹∫₁³ 1 dy dx.</li></ol></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah 0 ≤ x ≤ 1 dan 0 ≤ y ≤ 2x memiliki luas ∫₀¹∫₀²ˣ 1 dy dx = 1; menukar batas y tanpa mengubah tanda memberi −1. Jawaban: luasnya 1. Latihan: hitung luas wilayah 0 ≤ x ≤ 1 dan 1 ≤ y ≤ 3. Jawaban: ∫₀¹∫₁³ 1 dy dx = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai fungsi eksplisit dan tidak mencakup batas berbentuk fungsi implisit.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan materi Subbab A Bab 4 dan integral lipat dua Buku 19 Bab 3; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil integrasi dengan batas yang tidak berurutan.</p>
  </details>

</details><details>
<summary><h2>Bab 13: Peta Keputusan: Pakai Teorema Green atau Integrasi Langsung</h2></summary>

<p><strong>Batas bab:</strong> Peta keputusan untuk Teorema Stokes tidak dibahas; lihat Buku 27 Bab 12.</p>
<p><strong>Catatan:</strong> Bab ini membantu memilih antara integral garis langsung dan Teorema Green.</p>

  <details>
  <summary><h3>A. Kriteria pertama: bentuk batas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai bentuk batas dan memilih metode yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dengan banyak segmen</li>
    <li>Batas lengkung berparameter rumit</li>
    <li>Perbandingan dua metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak ruas atau parameterisasi rumit dapat membuat integral garis panjang. Jika curl skalar dan wilayah D mudah ditulis, Teorema Green dapat menyederhanakannya menjadi integral lipat. Pilihan bergantung pada bentuk kedua integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨P,Q⟩ dan batas positif berorientasi berlawanan arah jarum jam, ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA.</p>
  <ol>
    <li>Periksa jumlah ruas dan kerumitan parameterisasi C.</li>
    <li>Hitung curl skalar ∂Q/∂x − ∂P/∂y dan periksa kemudahan batas integral pada D.</li>
    <li>Bandingkan beban hitung. Pada lingkaran satuan, x = cos t, y = sin t, 0 ≤ t ≤ 2π; bandingkan integral garis dengan integral lipat pada cakram x² + y² ≤ 1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y/2,x/2⟩ pada segi enam beraturan berluas 3√3/2 memiliki curl 1. Green langsung memberi 3√3/2, tanpa menghitung enam ruas. Latihan: pada lingkaran satuan, F = ⟨−y,x⟩ memiliki curl 2. Berapa integral garisnya? Jawaban: 2π, sebab luas cakram π.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini berlaku untuk batas yang dapat dinyatakan jelas. Batas yang tidak terdefinisi atau wilayah yang tidak memenuhi syarat Green perlu diperiksa lebih lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A Bab 4 dan Subbab D Bab 1. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Green hanya karena batas memiliki banyak ruas, tanpa memeriksa curl dan batas integral lipat.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria kedua: bentuk integrannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kerumitan integran integral garis dan integral lipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl skalar sederhana</li>
    <li>Parameter yang menyederhanakan integral garis</li>
    <li>Pemilihan berdasarkan perhitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan integran setelah substitusi. Curl sederhana dapat menguntungkan integral lipat; parameter batas yang menyederhanakan P dx + Q dy dapat menguntungkan integral garis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Untuk x = x(t), y = y(t), integran garis menjadi [P(x(t),y(t))x′(t) + Q(x(t),y(t))y′(t)] dt.</p>
  <ol>
    <li>Hitung ∂Q/∂x − ∂P/∂y.</li>
    <li>Substitusikan parameter batas ke P dx + Q dy dan sederhanakan.</li>
    <li>Pilih integran yang lebih ringan. Untuk F = ⟨x³y²,x²y³⟩, curl ialah 2xy³ − 2x³y; pada daerah simetris terhadap pertukaran x dan y, kedua suku dapat saling meniadakan dalam integral lipat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran satuan, F = ⟨−y/2,x/2⟩ dan x = cos t, y = sin t memberi P dx + Q dy = (1/2)dt. Integral langsung ∫<sub>0</sub><sup>2π</sup>(1/2)dt = π. Green memberi curl 1 pada cakram berluas π, hasil yang sama. Latihan: untuk F = ⟨x,y⟩ pada lingkaran satuan, tentukan curl dan integral garis. Jawaban: curl 0 dan integral garis 0, sebab medan merupakan gradien dari (x² + y²)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memakai medan yang dapat diturunkan dan diintegralkan dengan aturan biasa. Integran yang tampak sederhana belum tentu membuat seluruh integral mudah.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A dan Subbab D Bab 9. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integral lipat karena tampak ringkas, tanpa membandingkan batas dan integran setelah disederhanakan.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria ketiga: syarat teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa syarat Green dan menolak penerapan yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas medan dan turunan parsial</li>
    <li>Kesesuaian wilayah dan batas</li>
    <li>Singularitas di dalam wilayah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Green berlaku pada wilayah bidang dengan batas sederhana dan tertutup, jika P, Q, serta turunan parsial relevan kontinu pada wilayah tersebut. Medan yang tidak terdefinisi di dalam wilayah atau pada batas memerlukan pemeriksaan khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus yang diuji ialah ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Rumus ini tidak menggantikan pemeriksaan domain medan.</p>
  <ol>
    <li>Temukan titik tempat P, Q, atau turunannya tidak terdefinisi atau tidak kontinu.</li>
    <li>Periksa apakah titik tersebut berada pada D atau ∂D. Jika ya, jangan terapkan Green tanpa pembenaran tambahan.</li>
    <li>Gunakan integral langsung atau uraikan wilayah dengan batas tambahan. Untuk F = ⟨−y/(x²+y²),x/(x²+y²)⟩, asal adalah singularitas; integral pada lingkaran yang mengelilinginya harus ditangani langsung atau melalui wilayah berlubang beserta semua batasnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran satuan berorientasi positif, x = cos t, y = sin t memberi F = ⟨−sin t,cos t⟩ dan F·r′(t) = 1. Integral garisnya ∫<sub>0</sub><sup>2π</sup>1 dt = 2π. Green tidak berlaku langsung pada seluruh cakram karena medan tidak terdefinisi di asal. Latihan: apakah Green langsung berlaku pada cakram satuan untuk F = ⟨x²,y²⟩? Jawaban: ya, komponen dan turunannya kontinu pada seluruh cakram.</p>
  <h4>Batas Cakupan</h4>
  <p>Ini pemeriksaan awal, bukan pembahasan lengkap wilayah berlubang dan orientasi tiap komponennya. Penanganannya memerlukan batas yang lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A Bab 4 dan Subbab A Bab 12. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Notes: When to Use Green's Theorem</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em> edisi ke-14, Pearson (2018), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung curl dan memakai Green tanpa memeriksa medan pada seluruh wilayah.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan tiga tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan berurutan untuk memilih metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat Green</li>
    <li>Perbandingan integran dan batas</li>
    <li>Keputusan melalui perhitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa syarat Green lebih dahulu. Jika terpenuhi, bandingkan curl dan batas wilayah dengan parameterisasi batas. Urutan ini mencegah penggunaan teorema yang tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨P,Q⟩, Teorema Green menyatakan ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA jika syaratnya terpenuhi.</p>
  <ol>
    <li>Pastikan P, Q, dan turunan parsialnya kontinu pada wilayah serta batas.</li>
    <li>Hitung curl skalar dan periksa kemudahan integral lipat.</li>
    <li>Bandingkan dengan parameterisasi batas. Untuk F = ⟨−y,x⟩ pada segitiga bertitik sudut (0,0), (2,0), dan (0,3), curl 2 dan luas 3, sehingga Green memberi 6.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan pada segitiga di atas mulus dan curl-nya konstan. Integral lipat ∬<sub>D</sub>2 dA = 2(3) = 6, sehingga Green ringkas. Latihan: untuk F = ⟨0,x²⟩ pada persegi panjang 0 ≤ x ≤ 2, 0 ≤ y ≤ 1, tentukan integral positif sepanjang batas. Jawaban: curl = 2x; integralnya ∬<sub>D</sub>2x dA = ∫<sub>0</sub><sup>2</sup>∫<sub>0</sub><sup>1</sup>2x dy dx = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Kemudahan dinilai secara kualitatif. Jika batas memiliki beberapa komponen atau orientasi tidak positif, periksa setiap komponen dan tandanya.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Subbab A sampai C dan memakai peta Buku 25 Bab 15. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa bentuk batas sebelum memastikan syarat Green terpenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang sama ringan pada kedua metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan satu metode dan memeriksa hasilnya dengan metode lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan kedua metode</li>
    <li>Pemeriksaan silang</li>
    <li>Pengaruh luas dan orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika integral garis dan integral lipat sama-sama sederhana, gunakan salah satunya untuk menghitung dan satunya lagi untuk memeriksa nilai serta tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk F = ⟨−y,x⟩, curl skalar ialah ∂x/∂x − ∂(−y)/∂y = 1 − (−1) = 2. Maka, untuk batas positif, ∮<sub>∂D</sub> −y dx + x dy = 2A, dengan A luas D.</p>
  <ol>
    <li>Pastikan syarat Green terpenuhi; tentukan luas dan orientasi.</li>
    <li>Hitung salah satu integral. Pada persegi panjang 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, Green memberi 2A = 2(6) = 12.</li>
    <li>Periksa dengan metode lain. Jika orientasi dibalik, integral garis menjadi −12.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi panjang 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, Green memberi ∬<sub>D</sub>2 dA = 2(2)(3) = 12. Perhitungan langsung pada empat ruas juga menghasilkan 12. Latihan: tentukan integral positif F = ⟨−y,x⟩ pada persegi panjang 0 ≤ x ≤ 4, 0 ≤ y ≤ 1. Jawaban: luas 4, jadi integralnya 2(4) = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan silang berlaku jika syarat teorema, batas, dan orientasi sudah dipastikan. Green tidak dapat diterapkan langsung pada wilayah yang memuat singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab A sampai D dan menutup rangkaian peta keputusan. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi, lalu menganggap tanda negatif sebagai kesalahan hitung.</p>

  </details>

</details><details>
<summary><h2>Bab 14: Latihan Terpadu Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak mencakup latihan pada wilayah berlubang berlapis. Bentuk tersebut dibahas di Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan penilaian integral garis, luas, dan fluks dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Latihan sirkulasi pada sektor kuadran I</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi pada batas sektor dan memeriksanya menggunakan integral lipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi dua jari-jari dan busur lingkaran</li>
    <li>Pemeriksaan dengan integral lipat</li>
    <li>Contoh sektor kuadran I dengan jari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi pada batas sektor dihitung dengan memperhatikan orientasi setiap bagian batas. Pemeriksaan menggunakan Teorema Green membantu mendeteksi kesalahan tanda atau arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan F = ⟨P,Q⟩ pada batas positif C, sirkulasi memenuhi ∮C P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA. Pada sektor kuadran I berjari-jari 2, batas positif ditempuh dari pusat ke (2,0), dilanjutkan sepanjang busur menuju (0,2), lalu kembali ke pusat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F = ⟨y, 4x⟩ pada sektor kuadran I berjari-jari 2, rotasi medan adalah ∂(4x)/∂x − ∂y/∂y = 4 − 1 = 3. Luas sektor tersebut adalah π, sehingga sirkulasinya 3π. Jawaban eksplisit: ∮C y dx + 4x dy = 3π.</p>
  <p>Latihan: Hitung sirkulasi F = ⟨2y, 5x⟩ pada sektor yang sama. Kunci jawaban: rotasinya 5 − 2 = 3 dan luas sektor π, sehingga sirkulasinya 3π.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan pada subbab ini menggunakan satu sektor lingkaran sederhana di kuadran I, bukan gabungan beberapa sektor atau busur dengan jari-jari berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab A Bab 9. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4, latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi positif pada busur atau menggunakan luas sektor yang keliru saat menerapkan Teorema Green.</p>

  </details>

  <details>
  <summary><h3>B. Latihan luas dengan tiga rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas dan membandingkan hasil dari tiga rumus yang setara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x dy, y dx, dan setengah selisih</li>
    <li>Perbandingan hasil</li>
    <li>Contoh elips</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas wilayah yang sama dapat dihitung melalui tiga rumus. Kesamaan hasilnya menjadi pemeriksaan atas perhitungan dan orientasi kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kurva batas C berorientasi positif, tiga rumus luas yang setara ialah A = ∮C x dy, A = −∮C y dx, dan A = ½∮C (x dy − y dx). Untuk elips x = a cos t, y = b sin t, 0 ≤ t ≤ 2π, ketiganya memberi A = πab.</p>
  <ol>
    <li>Tentukan parameterisasi C dengan orientasi berlawanan arah jarum jam, lalu hitung dx dan dy.</li>
    <li>Hitung tiga integral luas: ∮C x dy, −∮C y dx, dan ½∮C (x dy − y dx).</li>
    <li>Bandingkan hasilnya. Untuk lingkaran berjari-jari 1,5, setiap rumus harus menghasilkan luas π(1,5)² = 9π/4.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips dengan setengah sumbu 2 dan 1 memiliki luas π × 2 × 1 = 2π. Jawaban eksplisit: ketiga rumus menghasilkan luas 2π.</p>
  <p>Latihan: Hitung luas lingkaran berjari-jari 1,5. Kunci jawaban: A = π(1,5)² = 9π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus di subbab ini diterapkan pada kurva tertutup sederhana yang membatasi wilayah terhingga; lintasan terbuka tidak digunakan untuk menghitung luas wilayah dengan cara ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C Bab 5. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah arah kurva tanpa menyesuaikan tanda pada rumus integral luas.</p>

  </details>

  <details>
  <summary><h3>C. Latihan fluks pada wilayah bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks keluar dan memeriksanya menggunakan divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks per sisi bersegmen</li>
    <li>Pemeriksaan dengan integral lipat divergensi</li>
    <li>Contoh persegi panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks keluar pada batas wilayah bersegmen dapat dihitung sisi demi sisi, lalu diperiksa dengan integral lipat divergensi. Pemeriksaan ini membantu mendeteksi kekeliruan dalam arah normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fluks keluar medan ⟨P,Q⟩ pada batas positif C dapat dihitung dengan integral ∮C P dy − Q dx atau diperiksa dengan ∬D (∂P/∂x + ∂Q/∂y) dA. Pada persegi panjang [0,2] × [0,1], medan ⟨2x,0⟩ memiliki divergensi 2 dan fluks total 4.</p>
  <ol>
    <li>Parametrisasikan setiap sisi C dan hitung fluks menggunakan integral P dy − Q dx.</li>
    <li>Jumlahkan fluks dari semua sisi dengan arah batas positif berlawanan arah jarum jam.</li>
    <li>Periksa hasil melalui integral divergensi. Untuk persegi panjang [0,2] × [0,1], ∬D 2 dA = 4.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan ⟨x,y⟩ pada persegi panjang berukuran 2 × 1 memiliki divergensi 2 dan luas 2. Jawaban eksplisit: fluks keluar adalah 2 × 2 = 4.</p>
  <p>Latihan: Hitung fluks keluar medan ⟨2x,0⟩ pada persegi panjang yang sama. Kunci jawaban: divergensinya 2 dan luas wilayahnya 2, sehingga fluksnya 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Wilayah yang digunakan di sini dibatasi oleh ruas-ruas garis lurus. Batas melengkung tidak termasuk dalam latihan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 7 dan Subbab C Bab 11. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sessions 64–67, <em>Problem Set: Green's Theorem</em>. Sumber lain: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan orientasi normal yang tidak mengarah keluar dari wilayah pada setiap sisi.</p>

  </details>

  <details>
  <summary><h3>D. Latihan wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontribusi batas luar dan batas lubang, lalu memeriksa hasilnya menggunakan Teorema Green.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas luar dan lubang</li>
    <li>Pemeriksaan berdasarkan selisih luas</li>
    <li>Contoh persegi berlubang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk wilayah berlubang, orientasi positif menempatkan batas luar berlawanan arah jarum jam dan batas lubang searah jarum jam. Integral pada batas keseluruhan dapat diperiksa melalui integral ganda pada wilayah yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sirkulasi, Teorema Green menyatakan ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA. Untuk fluks keluar, berlaku ∮∂D P dy − Q dx = ∬D (∂P/∂x + ∂Q/∂y) dA. Pada persegi berlubang [-2,2]² \ [-1,1]², luas wilayah adalah 16 − 4 = 12.</p>
  <ol>
    <li>Tentukan orientasi positif untuk batas luar dan batas lubang, lalu gunakan rumus Green yang sesuai.</li>
    <li>Untuk medan F = ⟨−y,3x⟩, hitung rotasi ∂(3x)/∂x − ∂(−y)/∂y = 3 − (−1) = 4.</li>
    <li>Kalikan rotasi dengan luas wilayah: 4 × 12 = 48. Hasil ini merupakan sirkulasi pada batas positif keseluruhan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Medan F = ⟨−y,3x⟩ pada wilayah [-2,2]² \ [-1,1]² memiliki rotasi 4 dan luas wilayah 12. Jawaban eksplisit: sirkulasinya 4 × 12 = 48.</p>
  <p>Latihan: Hitung fluks keluar medan F = ⟨x,y⟩ pada wilayah yang sama. Kunci jawaban: divergensinya 1 + 1 = 2, sehingga fluksnya 2 × 12 = 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh subbab ini menggunakan satu lubang berbentuk persegi yang terletak di dalam persegi luar. Lubang dengan batas melengkung atau lebih dari satu komponen tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 10 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §16.4, latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan batas lubang seolah-olah memiliki orientasi yang sama dengan batas luar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan dan laporan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan perhitungan yang mencakup lima bagian utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode, integran, hasil, verifikasi, dan tafsiran</li>
    <li>Pemeriksaan setiap bagian</li>
    <li>Contoh laporan lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan mencatat metode yang dipilih, integran yang digunakan, hasil hitung, verifikasi, serta tafsiran hasil. Susunan ini memperjelas cara memperoleh kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporan dapat memeriksa identitas ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA atau identitas fluks ∮∂D F · n ds = ∬D ∇ · F dA. Laporan lengkap memuat metode, integran, hasil, verifikasi, dan tafsiran.</p>
  <ol>
    <li>Nyatakan metode yang dipilih dan tulis integrannya, yaitu ∂Q/∂x − ∂P/∂y untuk sirkulasi atau ∇ · F untuk fluks.</li>
    <li>Tampilkan perhitungan dan hasil numerik, termasuk wilayah serta orientasi yang digunakan.</li>
    <li>Verifikasi dengan menghitung sisi lain dari teorema, kemudian tafsirkan hasil, misalnya tanda fluks menunjukkan aliran bersih keluar atau masuk.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran satuan dengan orientasi positif dan medan F = ⟨−y,x⟩, metodenya adalah Teorema Green, integrannya 2, dan luas wilayahnya π. Sirkulasinya adalah 2π.</p>
  <p>Latihan: Susun laporan untuk fluks medan F = ⟨x,y⟩ pada persegi panjang [0,2] × [0,1]. Kunci jawaban: metode yang digunakan adalah Teorema Green untuk fluks; integrannya div F = 2; hasil integral ganda adalah 2 × 2 = 4; verifikasi pada batas juga menghasilkan 4; tafsirannya adalah fluks bersih sebesar 4 mengarah keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menilai kelengkapan penalaran dari pemilihan teorema hingga penafsiran nilai akhir. Penyajian data dalam format artikel ilmiah atau penggunaan perangkat lunak tidak menjadi bagian latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rotasi untuk sirkulasi dengan divergensi untuk fluks, sehingga integral yang digunakan tidak sesuai dengan besaran yang dicari.</p>

  </details>

</details><details>
<summary><h2>Bab 15: Latihan Luas melalui Integral Garis</h2></summary>
<p><strong>Batas bab:</strong> Luas permukaan lengkung dibahas dalam Buku 21 Bab 7.</p>
<p><strong>Catatan:</strong> Teorema Green menghitung luas daerah tertutup; orientasi batas positif menghasilkan integral positif.</p>

<details>
<summary><h3>A. Latihan luas segitiga dan segi banyak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas segitiga dengan integral garis dan memeriksanya secara geometri.</p>
<h4>Poin bahasan</h4><p>Selisih koordinat, pemeriksaan dengan ½ alas kali tinggi, serta urutan titik dan orientasi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk kurva tertutup berorientasi positif, A = ½∮<sub>∂D</sub>(x dy − y dx), setara dengan setengah nilai mutlak determinan dua vektor sisi segitiga. Orientasi searah jarum jam menghasilkan integral negatif, sehingga luasnya nilai mutlak integral.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk titik berurutan (x<sub>1</sub>,y<sub>1</sub>), (x<sub>2</sub>,y<sub>2</sub>), (x<sub>3</sub>,y<sub>3</sub>): A = ½|x<sub>1</sub>y<sub>2</sub> + x<sub>2</sub>y<sub>3</sub> + x<sub>3</sub>y<sub>1</sub> − y<sub>1</sub>x<sub>2</sub> − y<sub>2</sub>x<sub>3</sub> − y<sub>3</sub>x<sub>1</sub>|.</p>
<ol><li>Urutkan titik sepanjang keliling, misalnya berlawanan arah jarum jam.</li><li>Substitusikan (1,1), (4,1), (1,5): A = ½|1·1 + 4·5 + 1·1 − 1·4 − 1·1 − 5·1| = 6.</li><li>Periksa dengan alas 3 dan tinggi 4: A = ½·3·4 = 6 satuan luas.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Segitiga (0,0), (3,0), (0,2) memiliki A = ½|3·2| = 3, sesuai ½·3·2 = 3. <strong>Latihan mandiri:</strong> Hitung luas segitiga (1,1), (4,1), (1,5). <strong>Jawaban:</strong> A = ½·3·4 = 6 satuan luas.</p>
<h4>Batas Cakupan</h4><p>Segitiga dan segi banyak bersisi lurus; bukan batas melengkung.</p>
<h4>Keterkaitan</h4><p>Menggunakan orientasi batas pada Subbab A Bab 5 dan menghubungkan integral garis dengan luas segitiga di Buku 20 Bab 2. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage, 2021, §16.4.</p>
<h4>Kesalahan umum</h4><p>Urutan titik menentukan tanda integral: arah searah jarum jam memberi nilai negatif, tetapi luas tetap positif.</p>
</details>

<details>
<summary><h3>B. Latihan luas wilayah lengkung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas batas lengkung melalui parameterisasi dan rumus setengah selisih.</p>
<h4>Poin bahasan</h4><p>Parameterisasi lingkaran dan elips, rumus luas integral garis, serta pemeriksaan dengan setengah sumbu.</p>
<h4>Definisi &amp; notasi</h4><p>Jika batas tertutup C diparameterisasikan positif sebagai r(t) = (x(t),y(t)), a ≤ t ≤ b, maka A = ½∫<sub>a</sub><sup>b</sup>[x(t)y′(t) − y(t)x′(t)]dt. Elips berpusat di asal dengan setengah sumbu u, v memiliki x = u cos t, y = v sin t.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus luas parametrik: A = ½∫<sub>a</sub><sup>b</sup>(xy′ − yx′)dt.</p>
<ol><li>Pilih parameterisasi dan interval yang menelusuri batas sekali dengan orientasi positif.</li><li>Hitung turunan dan integran; untuk elips, xy′ − yx′ = (u cos t)(v cos t) − (v sin t)(−u sin t) = uv.</li><li>Integralkan pada 0 ≤ t ≤ 2π: A = ½∫<sub>0</sub><sup>2π</sup>uv dt = πuv; jika u = 4 dan v = 3, luasnya 12π.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Elips dengan setengah sumbu 4 dan 3 memiliki A = π·4·3 = 12π satuan luas. <strong>Latihan mandiri:</strong> Hitung luas lingkaran berjari-jari 4 dengan x = 4 cos t, y = 4 sin t. <strong>Jawaban:</strong> xy′ − yx′ = 16, sehingga A = ½∫<sub>0</sub><sup>2π</sup>16 dt = 16π satuan luas.</p>
<h4>Batas Cakupan</h4><p>Parameterisasi baku lingkaran dan elips; kurva tak halus dan batas terbuka dikecualikan.</p>
<h4>Keterkaitan</h4><p>Menggunakan parameterisasi kurva pada Subbab B Bab 5 dan rumus luas integral garis. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax, 2016, §6.4.</p>
<h4>Kesalahan umum</h4><p>Bedakan panjang sumbu dan setengah sumbu: untuk panjang 6 dan 4, gunakan u = 3 dan v = 2 dalam πuv.</p>
</details>

<details>
<summary><h3>C. Latihan luas wilayah berlubang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas wilayah berlubang dengan orientasi tepat dan memeriksanya melalui pengurangan luas.</p>
<h4>Poin bahasan</h4><p>Orientasi batas luar dan lubang, integral pada kedua komponen, serta pengurangan luas lubang.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk wilayah D dengan satu lubang, batas luar ditelusuri berlawanan arah jarum jam dan batas lubang searah jarum jam. Maka A = ½∮<sub>∂D</sub>(x dy − y dx) sama dengan luas luar dikurangi luas lubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan geometri: A = A<sub>luar</sub> − A<sub>lubang</sub>; integral positif pada batas lingkaran berjari-jari R bernilai πR².</p>
<ol><li>Tentukan batas luar dan lubang serta arah penelusuran positif untuk daerah tersisa.</li><li>Hitung luas tiap bagian; cincin persegi bersisi luar 5 dan lubang 3 memiliki luas 25 dan 9.</li><li>Kurangkan: A = 25 − 9 = 16 satuan luas; orientasi lubang memberi kontribusi integral −9.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Cincin persegi bersisi luar 4 dan lubang 2 memiliki luas 4² − 2² = 12 satuan luas. <strong>Latihan mandiri:</strong> Hitung luas cincin persegi bersisi luar 5 dan lubang 3. <strong>Jawaban:</strong> A = 5² − 3² = 25 − 9 = 16 satuan luas.</p>
<h4>Batas Cakupan</h4><p>Satu lubang sederhana; bukan lubang tak beraturan atau banyak komponen.</p>
<h4>Keterkaitan</h4><p>Mengembangkan orientasi batas dari Subbab D Bab 5 dan menghubungkan integral garis dengan pengurangan luas. Sumber: Thomas, Weir, &amp; Hass, <em>Thomas' Calculus</em>, edisi ke-14, Pearson, 2018, §16.4.</p>
<h4>Kesalahan umum</h4><p>Jangan menambahkan luas lubang atau menelusurinya searah dengan batas luar.</p>
</details>

<details>
<summary><h3>D. Latihan luas dari parameterisasi tak baku</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas dari parameterisasi tak baku dan memeriksanya dari bentuk daerah.</p>
<h4>Poin bahasan</h4><p>Substitusi parameter, interval kurva tertutup, serta pemeriksaan luas dan simetri.</p>
<h4>Definisi &amp; notasi</h4><p>Parameterisasi tak baku dapat digunakan jika kurva tertutup, cukup mulus, dan ditelusuri sekali. Luas bertanda A = ½∫(xy′ − yx′)dt, bernilai positif untuk orientasi berlawanan arah jarum jam.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan A = ½∫<sub>a</sub><sup>b</sup>(xy′ − yx′)dt.</p>
<ol><li>Catat x(t), y(t), interval, dan arah; untuk x = 2 cos t, y = sin 2t, gunakan 0 ≤ t ≤ 2π.</li><li>Turunkan: x′ = −2 sin t dan y′ = 2 cos 2t; maka xy′ − yx′ = 4 cos t cos 2t + 2 sin t sin 2t = 4 cos<sup>3</sup> t.</li><li>Hitung A bertanda: ½∫<sub>0</sub><sup>2π</sup>4 cos<sup>3</sup> t dt = 0. Kurva ini adalah kurva Lissajous angka-8, bukan elips; integral bertanda nol karena kedua lobus saling meniadakan.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk x = 2 cos(2t), y = 3 sin(2t), 0 ≤ t ≤ π, diperoleh xy′ − yx′ = 12, sehingga A = ½∫<sub>0</sub><sup>π</sup>12 dt = 6π satuan luas. <strong>Latihan mandiri:</strong> Hitung luas x = 3 cos t, y = 2 sin t, 0 ≤ t ≤ 2π. <strong>Jawaban:</strong> xy′ − yx′ = 6, sehingga A = ½·6·2π = 6π satuan luas.</p>
<h4>Batas Cakupan</h4><p>Kurva terparameterisasi yang cukup mulus; titik sudut dan lintasan berpotongan diri perlu pemeriksaan tambahan.</p>
<h4>Keterkaitan</h4><p>Memakai rumus parametrik Subbab B dan keterampilan membaca sketsa dari Bab 1. Contoh elips menunjukkan perubahan laju parameter tidak mengubah luas jika batas ditelusuri sekali. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage, 2021, §16.4.</p>
<h4>Kesalahan umum</h4><p>Integral nol tidak selalu berarti tak ada daerah karena penelusuran berulang atau beberapa lobus dapat saling meniadakan.</p>
</details>

<details>
<summary><h3>E. Latihan gabungan luas dan sirkulasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan luas dan sirkulasi, memilih rumus, serta menjelaskan hubungannya pada medan tertentu.</p>
<h4>Poin bahasan</h4><p>Sirkulasi dan luas pada medan putar tegar, pemilihan komponen medan dalam teorema Green, serta pemeriksaan integral garis langsung.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk F = ⟨P,Q⟩, teorema Green menyatakan ∮<sub>∂D</sub>(P dx + Q dy) = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y)dA. Pada F = ⟨−ωy, ωx⟩, ∂Q/∂x − ∂P/∂y = 2ω, sehingga Γ = 2ωA, khusus untuk medan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Γ = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y)dA; khusus F = ⟨−ωy, ωx⟩, Γ = 2ωA.</p>
<ol><li>Tentukan P dan Q, lalu hitung ∂Q/∂x − ∂P/∂y; untuk ω = 3, P = −3y dan Q = 3x, hasilnya 3 − (−3) = 6.</li><li>Hitung luas wilayah; persegi panjang berukuran 4 kali 2 memiliki A = 8.</li><li>Kalikan rotasi dengan luas: Γ = 6·8 = 48; integral garis berorientasi positif harus sama.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨−2y, 2x⟩ dan wilayah berluas 3, ∂Q/∂x − ∂P/∂y = 2 − (−2) = 4, sehingga Γ = 4·3 = 12. <strong>Latihan mandiri:</strong> Hitung sirkulasi F = ⟨−3y, 3x⟩ pada persegi panjang berukuran 4 kali 2. <strong>Jawaban:</strong> A = 8 dan rotasi medan 6, jadi Γ = 6·8 = 48.</p>
<h4>Batas Cakupan</h4><p>Hubungan sirkulasi dan luas berlaku untuk medan putar tegar dengan ω konstan; rotasi medan umum dapat berubah menurut titik.</p>
<h4>Keterkaitan</h4><p>Merangkum latihan luas Subbab A sampai D dan menerapkan teorema Green untuk sirkulasi. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax, 2016, §6.4.</p>
<h4>Kesalahan umum</h4><p>Faktor pengali luas ialah rotasi medan, ∂Q/∂x − ∂P/∂y, dengan tanda mengikuti orientasi batas.</p>
</details>

<details>
<summary><h3>F. Latihan luas dari titik sudut poligon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas poligon dari titik sudut dan memeriksa urutannya.</p>
<h4>Poin bahasan</h4><p>Rumus koordinat, urutan sisi, serta pemeriksaan tanda dan luas.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk poligon sederhana dengan titik berurutan (x<sub>1</sub>,y<sub>1</sub>), …, (x<sub>n</sub>,y<sub>n</sub>), hubungkan titik terakhir ke pertama. A = ½|Σ<sub>i=1</sub><sup>n</sup>(x<sub>i</sub>y<sub>i+1</sub> − y<sub>i</sub>x<sub>i+1</sub>)|, dengan indeks n+1 berarti 1, adalah bentuk diskret integral garis.</p>
<h4>Rumus &amp; prosedur</h4><p>Kontribusi sisi dari titik i ke titik berikutnya ialah x<sub>i</sub>y<sub>i+1</sub> − y<sub>i</sub>x<sub>i+1</sub>.</p>
<ol><li>Urutkan titik sudut mengelilingi batas dan ulangi titik pertama di akhir.</li><li>Hitung jumlah diagonal turun dan naik; untuk (0,0), (2,0), (2,2), (0,1), jumlah pertama 0 + 4 + 2 + 0 = 6, kedua 0 + 0 + 0 + 0 = 0.</li><li>Ambil setengah nilai mutlak selisih: A = ½|6 − 0| = 3 satuan luas; jika selisih bertanda negatif, periksa orientasi.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Poligon (0,0), (2,0), (2,2), (0,1) memiliki A = ½|6 − 0| = 3 satuan luas. <strong>Latihan mandiri:</strong> Hitung luas poligon (0,0), (3,0), (2,2), (1,2), dalam urutan tersebut. <strong>Jawaban:</strong> Jumlah pertama 0 + 6 + 4 + 0 = 10, kedua 0 + 0 + 2 + 0 = 2, sehingga A = ½|10 − 2| = 4 satuan luas.</p>
<h4>Batas Cakupan</h4><p>Poligon sederhana dengan titik berurutan di keliling; poligon berpotongan diri dikecualikan karena luas bertanda dapat saling meniadakan.</p>
<h4>Keterkaitan</h4><p>Menerapkan rumus luas segi banyak Subbab A dengan perhitungan langsung dari koordinat. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage, 2021, §16.4.</p>
<h4>Kesalahan umum</h4><p>Urutkan titik agar sisi tidak menyilang, lalu hubungkan titik terakhir ke titik pertama.</p>
</details>
</details><details>
<summary><h2>Bab 16: Tinjauan Kaitan Curl, Sirkulasi, dan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak merangkum teorema Stokes; rangkuman tersebut terdapat dalam Buku 27, Bab 13.</p>

<p><strong>Catatan:</strong> Bab ini merangkum hubungan antara curl lokal dan sirkulasi global melalui Teorema Green.</p>

  <details>
  <summary><h3>A. Curl sebagai kerapatan sirkulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara curl dan sirkulasi, lalu menggunakannya untuk menaksir sirkulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl sebagai putaran per satuan luas</li>
    <li>Penaksiran sirkulasi pada wilayah kecil</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl dapat ditafsirkan sebagai kerapatan sirkulasi. Karena itu, pada wilayah kecil, sirkulasi dapat ditaksir dengan mengalikan curl dengan luas wilayah tersebut. Secara lokal, Γ ≈ (curl F)A, dengan Γ menyatakan sirkulasi dan A luas wilayah kecil. Gagasan ini menjelaskan mengapa integral lipat curl menghasilkan sirkulasi pada batas wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Γ ≈ (curl F)A untuk menaksir sirkulasi pada wilayah kecil. Langkah-langkahnya sebagai berikut:</p>
  <ol>
    <li>Hitung curl medan pada wilayah yang ditinjau.</li>
    <li>Tentukan luas A wilayah kecil tersebut.</li>
    <li>Kalikan curl dengan luas untuk memperoleh taksiran sirkulasi. Jika curl = 2 dan A = 0,01, maka Γ ≈ 2 × 0,01 = 0,02.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika curl bernilai 2 pada medan putar tegar dan luas wilayahnya 0,01, sirkulasinya adalah 2 × 0,01 = 0,02. Latihan: jika curl bernilai 2 dan luas wilayahnya 0,5, taksiran sirkulasinya adalah 2 × 0,5 = 1. Jawaban: 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak menurunkan secara formal penafsiran curl sebagai kerapatan sirkulasi; gagasan tersebut digunakan secara intuitif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan penafsiran curl dalam Buku 23, Bab 7, dan Bab 1, Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan curl dengan keliling, bukan dengan luas wilayah.</p>

  </details>

  <details>
  <summary><h3>B. Alur dari lokal ke global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur dari informasi lokal ke hasil global dan menjelaskan peran penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl lokal pada setiap titik</li>
    <li>Penjumlahan di seluruh wilayah</li>
    <li>Contoh wilayah yang terbagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur dari lokal ke global dilakukan dengan menjumlahkan sirkulasi pada potongan-potongan kecil wilayah. Batas-batas dalam antara potongan yang bersebelahan saling meniadakan, sehingga yang tersisa hanya batas luar wilayah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan penjumlahan sirkulasi dapat ditulis sebagai Γ<sub>luar</sub> = ΣΓ<sub>potongan</sub>, karena kontribusi pada batas dalam saling meniadakan. Langkah-langkahnya sebagai berikut:</p>
  <ol>
    <li>Bagi wilayah menjadi beberapa potongan dan tentukan batas setiap potongan.</li>
    <li>Jumlahkan sirkulasi di sepanjang batas setiap potongan dengan orientasi yang konsisten.</li>
    <li>Periksa bahwa setiap batas dalam dilalui dalam dua arah berlawanan dan saling meniadakan. Jika wilayah dibagi menjadi dua bagian, batas bersama kedua bagian tidak menyumbang sirkulasi bersih.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah wilayah dibagi menjadi dua potongan. Jika sirkulasi pada batas luar potongan pertama adalah 5 dan pada batas luar potongan kedua adalah 7, sedangkan kontribusi pada batas bersama saling meniadakan, sirkulasi pada batas luar seluruh wilayah adalah 5 + 7 = 12. Latihan: sebuah wilayah dibagi menjadi empat potongan dengan kontribusi bersih pada batas luar masing-masing sebesar 2, 3, 4, dan 5. Berapakah sirkulasi pada batas luar seluruh wilayah jika semua batas dalam saling meniadakan? Jawaban: 2 + 3 + 4 + 5 = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak menguraikan penjumlahan limit secara formal; alur dijelaskan melalui sejumlah potongan yang berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan konsep penggabungan wilayah dalam Bab 3. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sirkulasi pada potongan-potongan tanpa memperhitungkan bahwa kontribusi pada batas dalam saling meniadakan.</p>

  </details>

  <details>
  <summary><h3>C. Rangkuman tiga besaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga besaran dan menyatakan hubungan di antara ketiganya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl, sirkulasi, dan luas</li>
    <li>Hubungan pada medan dengan curl tetap</li>
    <li>Contoh tiga besaran pada satu wilayah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menghubungkan curl, sirkulasi, dan luas: sirkulasi pada batas adalah integral curl skalar di seluruh wilayah. Hubungan ini menyatukan ketiga besaran yang dibahas pada bab-bab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam Teorema Green, curl skalar menghubungkan sirkulasi dengan luas: ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Jika curl skalar bernilai tetap c, sirkulasi sama dengan c dikalikan luas wilayah. Langkah-langkahnya sebagai berikut:</p>
  <ol>
    <li>Hitung curl skalar, yaitu ∂Q/∂x − ∂P/∂y.</li>
    <li>Tentukan luas A wilayah D, lalu integralkan curl skalar di atas wilayah tersebut.</li>
    <li>Jika curl = 3 dan A = 4, sirkulasi adalah 3 × 4 = 12. Jika curl = 5 dan A = 2, sirkulasi adalah 5 × 2 = 10.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl bernilai 3 pada wilayah seluas 4, sehingga sirkulasinya adalah 3 × 4 = 12. Latihan: hitung sirkulasi jika curl bernilai 5 dan luas wilayahnya 2. Jawaban: 5 × 2 = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulas secara terperinci medan dengan curl yang berubah tanda. Contoh tersebut dapat dikaji dengan mengintegralkan curl pada setiap bagian wilayah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A dan B serta Bab 6, Subbab D. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: Double Integrals and Line Integrals in the Plane, Sessions 64–67, <em>Notes: Review of Green's Theorem</em>. Sumber lainnya: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage Learning (2021), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran curl dan sirkulasi dalam hubungan tersebut.</p>

  </details>

  <details>
  <summary><h3>D. Rangkuman dua bentuk teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua bentuk Teorema Green dan memilih bentuk yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi dan bentuk fluks</li>
    <li>Perbedaan integran</li>
    <li>Contoh satu medan untuk menghitung dua besaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk Teorema Green menggunakan wilayah dan orientasi batas yang sama, tetapi integrannya berbeda. Bentuk sirkulasi menggunakan ∂Q/∂x − ∂P/∂y, sedangkan bentuk fluks menggunakan ∂P/∂x + ∂Q/∂y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dari prosedur pada Bab 12.B yang berfokus pada penghitungan besaran yang diminta, di sini langkah pertama adalah menentukan apakah soal meminta sirkulasi atau fluks. Untuk medan F = ⟨P, Q⟩ pada batas berorientasi positif C dari wilayah D, gunakan langkah konkret berikut:</p>
  <ol>
    <li>Untuk sirkulasi, hitung ∂Q/∂x − ∂P/∂y, lalu integralkan di atas D.</li>
    <li>Untuk fluks ke luar, hitung ∂P/∂x + ∂Q/∂y, lalu integralkan di atas D.</li>
    <li>Untuk cakram berjari-jari 2, luasnya 4π. Pada medan F = ⟨3x − 2y, 2x + y⟩, curl skalar adalah 2 − (−2) = 4 dan divergensinya adalah 3 + 1 = 4. Jadi, sirkulasi dan fluks ke luar masing-masing bernilai 4 × 4π = 16π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan ⟨3x − 2y, 2x + y⟩ pada cakram berjari-jari 2, curl skalar dan divergensi sama-sama bernilai 4. Karena luas cakram adalah 4π, sirkulasi dan fluks ke luar masing-masing bernilai 16π. Latihan: hitung sirkulasi dan fluks ke luar medan ⟨2x, −2y⟩ pada lingkaran satuan. Jawaban: curl skalar = 0 − 0 = 0 dan divergensi = 2 + (−2) = 0, sehingga sirkulasi = 0 dan fluks ke luar = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak membahas bentuk ketiga teorema; hanya dua bentuk standar yang dirangkum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Bab 2, Subbab A, dan Bab 7, Subbab A. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4, tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan integran untuk sirkulasi ketika yang dicari adalah fluks, atau sebaliknya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: rangkuman yang gagal pada wilayah berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi penggunaan rangkuman dan memperhitungkan batas lubang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas lubang yang harus dihitung</li>
    <li>Penyesuaian rangkuman</li>
    <li>Contoh cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkuman hubungan curl dan sirkulasi harus diterapkan dengan memperhitungkan setiap batas pada wilayah berlubang. Batas lubang turut menyumbang sirkulasi dan orientasinya berlawanan dengan orientasi batas luar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk wilayah berlubang, Teorema Green berlaku pada seluruh ∂D: ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Batas luar berorientasi berlawanan arah jarum jam, sedangkan batas lubang berorientasi searah jarum jam. Jangan menghilangkan kontribusi batas lubang.</p>
  <ol>
    <li>Identifikasi batas luar dan setiap batas lubang, lalu tentukan orientasi positif masing-masing.</li>
    <li>Hitung sirkulasi pada setiap batas dengan orientasi tersebut, atau integralkan curl skalar ∂Q/∂x − ∂P/∂y di seluruh wilayah berlubang.</li>
    <li>Jumlahkan kontribusi pada semua batas dan cocokkan hasilnya dengan integral lipat. Untuk medan ⟨−3y, 2x⟩, curl skalar bernilai 2 − (−3) = 5. Pada cincin berjari-jari dalam 2 dan luar 4, luasnya adalah π(4² − 2²) = 12π. Jadi, sirkulasinya adalah 5 × 12π = 60π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk medan ⟨−3y, 2x⟩ pada cincin dengan jari-jari dalam 2 dan luar 4, curl skalar = 5 dan luas cincin = 12π. Sirkulasinya adalah 5 × 12π = 60π. Latihan: untuk medan yang sama pada cincin dengan jari-jari dalam 1 dan luar 3, hitung sirkulasi menggunakan Teorema Green. Jawaban: luas cincin = π(3² − 1²) = 8π, sehingga sirkulasi = 5 × 8π = 40π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak mengulas lubang dengan singularitas di dalamnya; kasus tersebut dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan Subbab A sampai D dan menutup rangkaian tinjauan. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, rangkuman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rangkuman tanpa menghitung kontribusi batas lubang pada wilayah berlubang.</p>

  </details>

</details><details>
<summary><h2>Bab 17: Persiapan Teorema Stokes dari Sisi Dua Dimensi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak menyatakan teorema Stokes; lihat Buku 27 Bab 1.</p>
<p><strong>Catatan:</strong> Pola teorema Green di sini kelak diperluas Stokes ke permukaan ruang.</p>

  <details>
  <summary><h3>A. Pola Green yang diangkat ke permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali hubungan batas dan bagian dalam, serta peralihannya dari bidang ke permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas wilayah bidang</li>
    <li>Batas permukaan ruang</li>
    <li>Bidang datar di ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Green menghubungkan integral garis pada batas tertutup C dengan integral ganda pada wilayah D. Pola Stokes menghubungkan batas permukaan S dengan integral curl di atasnya. Peralihan ini juga menyesuaikan besaran dan unsur luas, bukan hanya gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk Green ialah ∮<sub>C</sub>P dx + Q dy = ∬<sub>D</sub>(∂Q/∂x − ∂P/∂y) dA. Pola ruang membandingkan integral medan pada batas dengan integral komponen curl searah normal permukaan.</p>
  <ol>
    <li>Ambil P = −2y dan Q = 2x pada cakram berjari-jari 1. Maka ∂Q/∂x − ∂P/∂y = 2 − (−2) = 4.</li>
    <li>Luas D adalah π, sehingga ∬<sub>D</sub>4 dA = 4π.</li>
    <li>C adalah kurva dan D wilayah. Di ruang, kurva batas berdimensi satu, permukaannya dua.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = ⟨−y, x, 0⟩ pada cakram z = 0 berjari-jari 1 memiliki curl F = ⟨0, 0, 2⟩. Dengan normal ⟨0, 0, 1⟩, integral pola curl bernilai 2π. Latihan: gunakan pola Green untuk P = −y, Q = x pada cakram berjari-jari 3. Jawaban: ∬<sub>D</sub>2 dA = 2(9π) = 18π.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini tidak membuktikan Stokes atau membahas lengkap orientasi permukaan; lihat Buku 27 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai teorema Green Bab 1 dan permukaan parametrik Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 menuju Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Green langsung pada permukaan miring tanpa memperhitungkan normal dan unsur luas.</p>

  </details>

  <details>
  <summary><h3>B. Batas tertutup pada bidang miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arah batas segitiga pada bidang miring sesuai arah normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas segitiga pada bidang miring</li>
    <li>Arah lintasan terhadap normal</li>
    <li>Bidang x + y + z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif batas ditentukan oleh normal pilihan. Bidang x + y + z = 1 memiliki normal searah ⟨1, 1, 1⟩. Membalik normal berarti membalik arah lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk titik berurutan A, B, C pada bidang, normal dihitung dengan n = (B − A) × (C − A). Arah lintasan cocok jika hasil kali silang searah normal pilihan.</p>
  <ol>
    <li>Ambil A = (1, 0, 0), B = (0, 1, 0), C = (0, 0, 1). Maka B − A = ⟨−1, 1, 0⟩ dan C − A = ⟨−1, 0, 1⟩.</li>
    <li>(B − A) × (C − A) = ⟨1, 1, 1⟩. Urutan A, B, C cocok dengan normal tersebut.</li>
    <li>Untuk normal ⟨−1, −1, −1⟩, balik urutannya, misalnya A, C, B.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = (2, 0, 0), B = (0, 2, 0), C = (0, 0, 2) memberi (B − A) × (C − A) = ⟨4, 4, 4⟩. Urutan A, B, C cocok dengan normal ⟨1, 1, 1⟩. Latihan: apakah urutan A = (1, 0, 0), C = (0, 0, 1), B = (0, 1, 0) cocok dengan normal ⟨1, 1, 1⟩? Jawaban: tidak; arahnya ⟨−1, −1, −1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas batas segitiga sederhana, bukan permukaan berbatas bercabang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan pola Subbab A dan pengetahuan bidang datar Buku 22 Bab 4. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 jembatan ke Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik normal tanpa membalik batas, sehingga orientasinya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Komponen curl yang berperan pada bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung curl dan menentukan komponennya yang berperan pada bidang datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl medan vektor</li>
    <li>Komponen normal pada bidang datar</li>
    <li>Bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk F = ⟨P, Q, R⟩, curl F = ⟨R<sub>y</sub> − Q<sub>z</sub>, P<sub>z</sub> − R<sub>x</sub>, Q<sub>x</sub> − P<sub>y</sub>⟩. Pada bidang bernormal n, kontribusinya ditentukan oleh curl F · n; bidang miring dapat melibatkan beberapa komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika r(u,v) memparametrisasikan bidang, vektor luas berarahnya r<sub>u</sub> × r<sub>v</sub>. Integrannya ialah (curl F) · (r<sub>u</sub> × r<sub>v</sub>).</p>
  <ol>
    <li>Ambil F = ⟨0, 0, xy⟩. Maka curl F = ⟨x, −y, 0⟩, sebab R<sub>y</sub> = x dan R<sub>x</sub> = y.</li>
    <li>Parametrisasikan z = x + y sebagai r(u,v) = ⟨u, v, u + v⟩. Maka r<sub>u</sub> × r<sub>v</sub> = ⟨−1, −1, 1⟩.</li>
    <li>Dengan x = u dan y = v, hasil kali titiknya ⟨u, −v, 0⟩ · ⟨−1, −1, 1⟩ = v − u.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada z = 0, normal ⟨0, 0, 1⟩ memilih komponen z curl. Untuk F = ⟨−y, x, 0⟩, curl F = ⟨0, 0, 2⟩, sehingga komponen terkait bernilai 2. Latihan: untuk G = ⟨0, 0, xy⟩, tentukan komponen curl pada y = 0 dengan normal ⟨0, 1, 0⟩. Jawaban: curl G = ⟨x, −y, 0⟩; komponen normal −y = 0 pada y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas bidang datar; permukaan lengkung dibahas pada Buku 27 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai curl dari Buku 23 Bab 6 dan normal permukaan dari Buku 21 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Notes: Preparing for Stokes' Theorem</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em>, edisi ke-14, Pearson (2018), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil hanya komponen z curl pada bidang miring; komponen yang berkontribusi ditentukan oleh hasil kali titik dengan normal.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa luas permukaan menggantikan luas wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan unsur luas permukaan dan menghitung faktor proyeksi pada bidang miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur luas permukaan</li>
    <li>Proyeksi pada bidang koordinat</li>
    <li>Bidang miring bernormal tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral permukaan memakai dS, bukan dA. Untuk r(u,v), dS = |r<sub>u</sub> × r<sub>v</sub>| du dv. Pada grafik z = g(x,y), dS = √(1 + g<sub>x</sub><sup>2</sup> + g<sub>y</sub><sup>2</sup>) dA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bidang z = ax + by + c, faktor luas terhadap proyeksi xy ialah √(1 + a<sup>2</sup> + b<sup>2</sup>). Dengan normal satuan n = ⟨−a, −b, 1⟩/√(1 + a<sup>2</sup> + b<sup>2</sup>), berlaku dS = dA/|n · k|.</p>
  <ol>
    <li>Ambil z = 2x + 2y dengan proyeksi xy; a = 2 dan b = 2.</li>
    <li>Faktor luasnya √(1 + 2<sup>2</sup> + 2<sup>2</sup>) = 3, sehingga dS = 3 dA.</li>
    <li>Jika luas proyeksi 5, luas permukaan terkait 3 × 5 = 15 satuan luas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang z = x + 2y di atas persegi panjang proyeksi 2 × 1 memiliki faktor √6 dan luas 2√6. Latihan: hitung faktor luas bidang z = 3x di atas proyeksi seluas 4. Jawaban: faktor √10, luas 4√10.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya bidang bernormal tetap; unsur luas permukaan lengkung dibahas pada Buku 27 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil kali titik Subbab C dan unsur luas Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 menuju Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan luas proyeksi dengan luas bidang miring tanpa faktor kemiringan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang tidak dapat diproyeksikan tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali proyeksi tidak tunggal dan membagi permukaan agar perhitungan sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang melipat</li>
    <li>Pemecahan menjadi bagian berproyeksi tunggal</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi tunggal berarti tiap titik proyeksi berasal dari paling banyak satu titik permukaan. Permukaan terlipat dapat memiliki beberapa titik di atas titik proyeksi yang sama, sehingga perlu dibagi menjadi bagian berproyeksi tunggal. Parametrisasi reguler memenuhi r<sub>u</sub> × r<sub>v</sub> ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gabungan S<sub>1</sub>, ..., S<sub>k</sub>, ∬<sub>S</sub> f dS = Σ<sub>i=1</sub><sup>k</sup> ∬<sub>Sᵢ</sub> f dS.</p>
  <ol>
    <li>Periksa apakah proyeksi tiap bagian tunggal dan r<sub>u</sub> × r<sub>v</sub> tidak nol.</li>
    <li>Jika proyeksi tidak tunggal, bagi permukaan pada kurva lipatan agar setiap bagian dapat diproyeksikan dengan sah.</li>
    <li>Hitung integral tiap bagian dengan parametrisasi masing-masing, lalu jumlahkan dengan orientasi konsisten.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola satuan z<sup>2</sup> = 1 − x<sup>2</sup> − y<sup>2</sup> tidak memiliki proyeksi xy tunggal: titik cakram umumnya berpadanan dengan titik di belahan atas dan bawah. Bagi menjadi grafik z = √(1 − x<sup>2</sup> − y<sup>2</sup>) dan z = −√(1 − x<sup>2</sup> − y<sup>2</sup>). Latihan: bagi tabung x<sup>2</sup> + y<sup>2</sup> = 4, 0 ≤ z ≤ 3, menjadi bagian yang dapat diproyeksikan ke xz. Jawaban: gunakan setengah tabung y ≥ 0 dan y ≤ 0; masing-masing dinyatakan y = ±√(4 − x<sup>2</sup>) di atas daerah proyeksi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencari pembagian dengan bagian paling sedikit; tujuannya memastikan tiap bagian dapat dihitung secara sah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan unsur luas Subbab D, normal Subbab C, serta pola batas Subbab A sampai C. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 jembatan ke Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan permukaan terlipat sebagai satu grafik, sehingga titik permukaan terlewat atau terhitung lebih dari sekali.</p>

  </details>

</details><details>
<summary><h2>Bab 18: Verifikasi: Membandingkan Dua Jalur Perhitungan</h2></summary>
<p><strong>Batas bab:</strong> Pemeriksaan numerik dilakukan manual tanpa perangkat lunak.</p>
<p><strong>Catatan:</strong> Bab ini memeriksa teorema dengan membandingkan integral garis dan integral lipat.</p>

<details>
<summary><h3>A. Menyusun dua jalur perhitungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dan membandingkan dua jalur perhitungan.</p>
<h4>Poin bahasan</h4><p>Integral garis tiap segmen, integral lipat, dan contoh trapesium.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi menghitung integral garis pada tiap segmen batas dan integral lipat di wilayahnya; hasil sama menunjukkan kesesuaian dengan teorema Green.</p>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Orienteer setiap sisi positif, berlawanan arah jarum jam, lalu hitung Γ<sub>garis</sub> = Σ<sub>i</sub> ∫<sub>Cᵢ</sub> P dx + Q dy.</li>
<li>Hitung Γ<sub>lipat</sub> = ∬<sub>D</sub> (Q<sub>x</sub> − P<sub>y</sub>) dA. Pada trapesium bertitik (0,0), (3,0), (2,2), (0,2), dengan F = ⟨y, 2x⟩, integrannya 2 − 1 = 1 dan luasnya ((3 + 2)/2) × 2 = 5, sehingga Γ<sub>lipat</sub> = 5.</li>
<li>Bandingkan hasil; integral garis pada sisi-sisi trapesium tersebut juga 5.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨y, 2x⟩ pada trapesium bertitik (0,0), (3,0), (2,2), (0,2), luasnya 5 dan Q<sub>x</sub> − P<sub>y</sub> = 1; integral lipat dan garis sama-sama 5. <strong>Jawaban:</strong> Kedua jalur menghasilkan 5.</p>
<p><strong>Latihan:</strong> Verifikasikan F = ⟨2y, 4x⟩ pada trapesium yang sama. <strong>Jawaban:</strong> Q<sub>x</sub> − P<sub>y</sub> = 4 − 2 = 2, maka integral lipatnya 2 × 5 = 10 dan integral garisnya juga 10.</p>
<h4>Batas Cakupan</h4><p>Wilayah berlubang dibahas pada Subbab D.</p>
<h4>Keterkaitan</h4><p>Menggunakan Subbab A Bab 9 dan Subbab A Bab 14; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 tentang verifikasi.</p>
<h4>Kesalahan umum</h4><p>Membandingkan hasil yang sama-sama dihitung dengan integral lipat, bukan melalui jalur berbeda.</p>
</details>

<details>
<summary><h3>B. Membandingkan dua bentuk teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kedua bentuk teorema dan menjelaskan perbedaan hasilnya.</p>
<h4>Poin bahasan</h4><p>Bentuk sirkulasi dan fluks, perbedaan integran, serta satu medan dengan dua hasil.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua bentuk teorema menghitung besaran berbeda pada wilayah sama, sehingga hasilnya tidak harus sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk F = ⟨P,Q⟩, sirkulasi ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA, sedangkan fluks ke luar ∮<sub>C</sub> P dy − Q dx = ∬<sub>D</sub> (∂P/∂x + ∂Q/∂y) dA; keduanya mengukur besaran berbeda.</p>
<ol>
<li>Identifikasi P, Q, wilayah D, dan orientasi positif C.</li>
<li>Hitung sirkulasi dengan ∂Q/∂x − ∂P/∂y dan fluks dengan ∂P/∂x + ∂Q/∂y.</li>
<li>Jelaskan makna hasil; untuk F = ⟨3x, −y⟩ pada lingkaran satuan, sirkulasi 0 dan fluks ke luar 2π.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨3x, −y⟩ pada lingkaran satuan, Q<sub>x</sub> − P<sub>y</sub> = 0 dan P<sub>x</sub> + Q<sub>y</sub> = 3 − 1 = 2; luas cakram π, sehingga sirkulasi 0 dan fluks ke luar 2π. <strong>Jawaban:</strong> Sirkulasi = 0; fluks ke luar = 2π.</p>
<p><strong>Latihan:</strong> Hitung kedua bentuk untuk F = ⟨−2y, 2x⟩ pada lingkaran satuan. <strong>Jawaban:</strong> Q<sub>x</sub> − P<sub>y</sub> = 2 − (−2) = 4, sehingga sirkulasi = 4π; P<sub>x</sub> + Q<sub>y</sub> = 0, sehingga fluks ke luar = 0.</p>
<h4>Batas Cakupan</h4><p>Kasus kedua bentuk bernilai sama tidak dibahas khusus, tetapi dapat diuji dengan menghitung masing-masing.</p>
<h4>Keterkaitan</h4><p>Menggunakan Subbab A dan Subbab D Bab 2; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 tentang pemeriksaan hasil.</p>
<h4>Kesalahan umum</h4><p>Menganggap bentuk sirkulasi dan fluks harus menghasilkan nilai sama.</p>
</details>

<details>
<summary><h3>C. Memeriksa tanda dan orientasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa tanda dan menentukan sumber perbedaan hasil.</p>
<h4>Poin bahasan</h4><p>Tanda dari arah batas, urutan pengurangan turunan, dan contoh dua orientasi.</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan tanda biasanya berasal dari orientasi batas atau urutan pengurangan turunan, yang perlu diperiksa terlebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk orientasi positif, ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA; membalik arah C atau urutan pengurangan turunan pada curl skalar membalik tanda.</p>
<ol>
<li>Pastikan C berlawanan arah jarum jam; jika searah jarum jam, integral garis negatif dari hasil orientasi positif.</li>
<li>Pastikan urutan turunan adalah ∂Q/∂x − ∂P/∂y.</li>
<li>Untuk ⟨−y, x⟩ pada lingkaran satuan, curl skalar = 1 − (−1) = 2 dan hasil orientasi positif 2π; hasil −2π menunjukkan arah batas terbalik.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨−y, x⟩ pada lingkaran satuan, arah berlawanan jarum jam memberi 2π dan arah searah jarum jam memberi −2π. <strong>Jawaban:</strong> Hasil −2π untuk arah berlawanan jarum jam menandakan kesalahan tanda atau orientasi; hasil benar 2π.</p>
<p><strong>Latihan:</strong> Periksa hasil −4π untuk F = ⟨−2y, 2x⟩ pada lingkaran satuan dengan orientasi positif. <strong>Jawaban:</strong> Curl skalar = 2 − (−2) = 4, sehingga hasil benar 4π; −4π menunjukkan arah batas terbalik.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas tanda dan orientasi, bukan kesalahan aljabar lain.</p>
<h4>Keterkaitan</h4><p>Menggunakan Subbab A dan Subbab A Bab 12; sumber: MIT OpenCourseWare 18.02SC, Unit 3: <em>Double Integrals and Line Integrals in the Plane</em>, sesi 64–67, catatan <em>Verifying with Two Routes</em>; Marsden dan Tromba, <em>Vector Calculus</em>, edisi ke-6, W.H. Freeman (2012), §8.1.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif tanpa menelusuri apakah penyebabnya orientasi atau urutan turunan.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil pada wilayah berlubang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa semua komponen batas dan mencocokkan kedua jalur.</p>
<h4>Poin bahasan</h4><p>Batas luar dan lubang pada jalur garis, integral lipat di luar lubang, serta contoh cakram dengan dua lubang.</p>
<h4>Definisi &amp; notasi</h4><p>Pada wilayah berlubang, integral garis mencakup batas luar dan semua batas lubang, sedangkan integral lipat mencakup wilayah di luar lubang; orientasi positifnya berlawanan arah jarum jam pada batas luar dan searah jarum jam pada lubang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sirkulasi, ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA; untuk fluks ke luar, ∮<sub>∂D</sub> P dy − Q dx = ∬<sub>D</sub> (∂P/∂x + ∂Q/∂y) dA.</p>
<ol>
<li>Hitung integral garis pada batas luar berarah berlawanan jarum jam dan tiap batas lubang berarah searah jarum jam.</li>
<li>Hitung integral lipat pada D setelah lubang dikeluarkan, menggunakan curl untuk sirkulasi atau divergensi untuk fluks.</li>
<li>Bandingkan hasil dan pastikan semua batas dihitung; cakram berjari-jari 4 dengan dua lubang berjari-jari 1 berpusat di (−2,0) dan (2,0) memiliki luas 16π − 2π = 14π.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨−y, x⟩ pada cakram berjari-jari 4 dengan dua lubang berjari-jari 1 di (−2,0) dan (2,0), curl skalar 2 dan integral lipat 2 × 14π = 28π; batas luar memberi 2 × 16π = 32π, sedangkan tiap lubang berorientasi searah jarum jam memberi −2π, sehingga jumlah batas 32π − 2π − 2π = 28π. <strong>Jawaban:</strong> Kedua jalur menghasilkan 28π.</p>
<p><strong>Latihan:</strong> Untuk F = ⟨x, y⟩ pada wilayah sama, hitung fluks ke luar dengan kedua jalur. <strong>Jawaban:</strong> Divergensi 1 + 1 = 2, sehingga integral lipat 2 × 14π = 28π; batas luar memberi 2 × 16π = 32π, tiap lubang −2π, dan jumlahnya 32π − 2π − 2π = 28π.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya memakai dua lubang berbentuk cakram.</p>
<h4>Keterkaitan</h4><p>Menggunakan Subbab A dan Subbab B Bab 10; sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em>, edisi ke-9, Cengage (2021), §16.4 tentang verifikasi.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas lubang atau salah menentukan orientasi integral garis.</p>
</details>

<details>
<summary><h3>E. Kasus batas: verifikasi yang cocok secara kebetulan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bahwa hasil total cocok atau nol belum menyingkap kesalahan lokal, lalu memeriksa subwilayah.</p>
<h4>Poin bahasan</h4><p>Integran yang saling meniadakan, pemeriksaan subwilayah, dan contoh wilayah yang dibagi dua.</p>
<h4>Definisi &amp; notasi</h4><p>Kontribusi positif dan negatif dapat saling meniadakan hingga integral total nol, sementara pemeriksaan subwilayah mengungkap kontribusi tiap bagian.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung integral pada seluruh wilayah dan tiap subwilayah; jumlah integral subwilayah harus sama dengan integral keseluruhan meskipun kontribusi berbeda dan saling meniadakan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika curl skalar x pada persegi D = [−1,1] × [−1,1], maka ∬<sub>D</sub> x dA = 0 karena bagian kiri dan kanan saling meniadakan; integral pada [0,1] × [−1,1] adalah 1 dan pada [−1,0] × [−1,1] adalah −1. <strong>Jawaban:</strong> Integral total = 0, dengan kontribusi kanan 1 dan kiri −1.</p>
<p><strong>Latihan:</strong> Untuk F = ⟨0, x²/2⟩ pada persegi [−1,1] × [−1,1], curl skalar x; hitung integral pada separuh kanan dan kiri. <strong>Jawaban:</strong> Integral kanan 1 dan kiri −1; jumlahnya 0, sama dengan integral seluruh persegi.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan subwilayah menelaah kontribusi yang saling meniadakan dan melengkapi, bukan menggantikan, verifikasi menyeluruh pada batas dan wilayah.</p>
<h4>Keterkaitan</h4><p>Menggunakan Subbab A sampai D dan menutup rangkaian verifikasi; sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4 tentang pemeriksaan hasil.</p>
<h4>Kesalahan umum</h4><p>Menganggap integral total nol berarti integran nol di seluruh wilayah atau menerima kecocokan tanpa memeriksa tiap bagian.</p>
</details>
</details><details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Sirkulasi dan Fluks pada Bidang Planar</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak memuat soal tentang permukaan di ruang. Soal semacam itu dibahas dalam Buku 27 Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan bentuk Teorema Green dan orientasi yang tepat.</p>

  <details>
  <summary><h3>A. Soal pemilihan bentuk teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk Teorema Green yang tepat dan menjelaskan alasannya berdasarkan soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci aliran keluar</li>
    <li>Kata kunci putaran</li>
    <li>Dua contoh soal cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita memuat kata kunci yang menunjukkan besaran yang dicari. Aliran keluar menandakan fluks, sedangkan putaran menandakan sirkulasi. Kata kunci tersebut membantu menentukan bentuk teorema yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk sirkulasi Teorema Green adalah ∮∂D P dx + Q dy = ∬D (∂Q/∂x − ∂P/∂y) dA, sedangkan bentuk fluks adalah ∮∂D F · n ds = ∬D ∇ · F dA. Kata-kata seperti “keluar” atau “menyebar” menunjukkan fluks, sedangkan kata “putaran” menunjukkan sirkulasi.</p>
  <ol>
    <li>Baca besaran yang diminta dan tandai kata kunci, seperti “keluar”, “menyebar”, atau “putaran”.</li>
    <li>Pilih bentuk teorema: gunakan fluks dan divergensi untuk aliran keluar atau menyebar; gunakan sirkulasi dan turunan silang untuk putaran.</li>
    <li>Periksa medan dan wilayah, lalu tulis integral yang sesuai. Misalnya, untuk F = ⟨x, y⟩ pada cakram berjari-jari 2, pertanyaan tentang aliran keluar menggunakan bentuk fluks, dengan divergensi 2 dan hasil 2 kali luas cakram, yaitu 8π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir keluar dari wadah berbentuk cakram berjari-jari 1 dengan medan F = ⟨x, y⟩. Besaran yang dicari adalah fluks keluar; karena divergensinya 2, fluksnya 2π. Jawaban: 2π. Latihan: asap menyebar dari cerobong yang penampangnya berupa cakram berjari-jari 2 dan dimodelkan oleh F = ⟨x, y⟩. Pilih bentuk teorema dan hitung aliran keluarnya. Jawaban: gunakan bentuk fluks; hasilnya 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak membahas soal yang meminta dua besaran sekaligus; soal seperti itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan materi Subbab A Bab 11 dan Subbab A Bab 2. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4, latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk sirkulasi untuk soal yang menanyakan aliran keluar.</p>

  </details>

  <details>
  <summary><h3>B. Soal orientasi batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan arah orientasi dan menghitung hasil dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah baku pada batas luar</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh batas searah jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi positif pada batas luar suatu wilayah adalah berlawanan arah jarum jam. Jika soal menetapkan arah searah jarum jam, hasil integral garis berlawanan tanda dengan hasil untuk orientasi positif. Tetapkan arah sebelum menghitung integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk orientasi positif, Γ<sub>CCW</sub> = ∮<sub>∂D</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Untuk orientasi searah jarum jam, Γ<sub>CW</sub> = −Γ<sub>CCW</sub>.</p>
  <ol>
    <li>Tentukan arah orientasi yang diminta pada batas.</li>
    <li>Hitung integral dengan orientasi positif menggunakan Teorema Green.</li>
    <li>Jika arah yang diminta searah jarum jam, kalikan hasil orientasi positif dengan −1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨0, x²⟩ pada persegi [0,1] × [0,1], Teorema Green memberikan sirkulasi berlawanan arah jarum jam sebesar ∬[0,1]×[0,1] 2x dA = 1. Karena itu, sirkulasi searah jarum jam adalah −1. Jawaban: berlawanan arah jarum jam 1 dan searah jarum jam −1. Latihan: jika sirkulasi berorientasi positif bernilai 8, tentukan nilainya untuk orientasi searah jarum jam. Jawaban: −8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak membahas soal tanpa informasi arah; arah batas dinyatakan pada soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan materi orientasi pada Bab 8 dan Subbab A. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah pada gambar atau soal sehingga tanda hasil menjadi keliru.</p>

  </details>

  <details>
  <summary><h3>C. Soal lubang di tengah wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kontribusi batas luar dan batas lubang, lalu menghitung keduanya dengan orientasi yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang sebagai sumbangan yang dikurangkan</li>
    <li>Orientasi berlawanan pada batas lubang</li>
    <li>Contoh lubang persegi di dalam persegi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk wilayah berlubang, orientasi positif pada batas luar berlawanan arah jarum jam, sedangkan orientasi positif pada batas lubang searah jarum jam. Dengan demikian, kontribusi lubang dikurangkan dari kontribusi wilayah utuh yang mencakup lubang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rotasi konstan k, sirkulasi pada wilayah berlubang adalah Γ = k(A<sub>luar</sub> − A<sub>lubang</sub>). Ini setara dengan mengurangkan kontribusi lubang dari kontribusi batas luar.</p>
  <ol>
    <li>Tentukan orientasi positif: batas luar berlawanan arah jarum jam dan batas lubang searah jarum jam.</li>
    <li>Hitung kontribusi batas luar dan kontribusi lubang menggunakan rotasi medan atau Teorema Green.</li>
    <li>Kurangi kontribusi lubang dari kontribusi batas luar, atau gunakan luas wilayah tersisa jika rotasinya konstan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan F = ⟨−y, x⟩ memiliki rotasi ∂Q/∂x − ∂P/∂y = 2. Wilayahnya berupa persegi luar dengan panjang sisi 4 dan lubang persegi terpusat dengan panjang sisi 2. Luas wilayah tersisa adalah 4² − 2² = 12, sehingga sirkulasinya 2 × 12 = 24. Jawaban: 24. Latihan: untuk medan yang sama, hitung sirkulasi jika panjang sisi lubang adalah 1. Jawaban: 2 × (4² − 1²) = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini berfokus pada lubang yang terletak di tengah wilayah. Contoh menggunakan persegi dengan lubang persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan materi Subbab B Bab 10 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, Unit 3: <em>Double Integrals and Line Integrals in the Plane</em>, Sesi 64–67, <em>Problem Set: Circulation and Flux</em>; Thomas, Weir, dan Hass, <em>Thomas' Calculus: Early Transcendentals</em>, edisi ke-14, Pearson (2018), §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kontribusi batas lubang dengan orientasi yang sama seperti batas luar sehingga kontribusinya ditambahkan, bukan dikurangkan.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan dua besaran sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sirkulasi dan fluks secara terpisah serta menyajikan kedua hasil dengan jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan sirkulasi dan fluks secara terpisah</li>
    <li>Penyusunan jawaban</li>
    <li>Contoh medan pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika soal meminta sirkulasi dan fluks sekaligus, hitung kedua besaran secara terpisah. Beri label yang jelas agar hasilnya tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi P dan Q, lalu hitung sirkulasi dengan Γ = ∬D (Qₓ − Pᵧ) dA.</li>
    <li>Hitung fluks keluar secara terpisah dengan Φ = ∬D (Pₓ + Qᵧ) dA.</li>
    <li>Laporkan sirkulasi dan fluks dengan label yang jelas. Untuk F = ⟨2x − y, 3x + 2y⟩, rotasinya adalah 3 − (−1) = 4 dan divergensinya adalah 2 + 2 = 4. Pada cakram berjari-jari 2, luasnya 4π, sehingga kedua besaran bernilai 16π.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨2x − y, 3x + 2y⟩ pada lingkaran berjari-jari 2 dengan orientasi positif, sirkulasi adalah 4 × 4π = 16π dan fluks keluar adalah 4 × 4π = 16π. Jawaban: sirkulasi 16π dan fluks keluar 16π. Latihan: untuk F = ⟨x − y, x + y⟩ pada lingkaran satuan, hitung kedua besaran. Jawaban: rotasi 2 dan divergensi 2, sehingga sirkulasi 2π dan fluks keluar 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini berfokus pada medan yang rotasi dan divergensinya konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan materi Subbab A dan Subbab E Bab 11. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4, latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar hasil sirkulasi dan fluks pada jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan dan memeriksa hasilnya melalui tiga cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda, syarat, dan besar hasil</li>
    <li>Urutan penyelesaian soal gabungan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan diselesaikan dengan urutan yang teratur. Setelah itu, hasil diperiksa dari sisi tanda, syarat teorema, dan kewajaran besar hasil. Ketiga pemeriksaan tersebut membantu menemukan jenis kesalahan yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Teorema Green setelah memastikan medan cukup mulus dan batas wilayah sesuai. Untuk sirkulasi, gunakan ∬D (∂Q/∂x − ∂P/∂y) dA. Untuk fluks keluar, gunakan ∬D (∂P/∂x + ∂Q/∂y) dA.</p>
  <ol>
    <li>Tentukan P, Q, wilayah D, seluruh komponen batas, dan besaran yang diminta. Pastikan turunan parsial medan kontinu pada wilayah tersebut.</li>
    <li>Hitung integral lipat yang sesuai dengan batas wilayah. Perhatikan orientasi batas luar dan batas lubang.</li>
    <li>Periksa tanda berdasarkan orientasi, kesesuaian syarat Teorema Green, dan kewajaran besar hasil. Misalnya, untuk F = ⟨x, y⟩, divergensinya 2, sehingga fluks keluar pada wilayah berlubang sama dengan 2 kali luas wilayah yang tersisa.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk F = ⟨x, y⟩ pada persegi [−2,2] × [−2,2] yang memiliki lubang persegi terpusat dengan panjang sisi 2, luas wilayah tersisa adalah 16 − 4 = 12. Karena divergensinya 2, fluks keluar adalah 2 × 12 = 24. Jawaban: 24. Latihan: untuk medan yang sama, hitung fluks keluar jika panjang sisi lubang adalah 1. Jawaban: luas wilayah tersisa 16 − 1 = 15, sehingga fluks keluar 2 × 15 = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan materi Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4, soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan syarat sehingga teorema diterapkan pada wilayah atau medan yang tidak memenuhi ketentuannya.</p>

  </details>

</details><details>
<summary><h2>Bab 20: Studi Kasus: Menyelesaikan Integral Sulit dengan Teorema Green</h2></summary>

<p><strong>Batas bab:</strong> Kasus ini membahas integral garis pada batas lingkaran dan segitiga, dengan medan yang memuat eksponensial, trigonometri, dan polinomial berpangkat tinggi.</p>
<p><strong>Catatan:</strong> Teorema Green menyederhanakan integral garis yang rumit; hasilnya kemudian diperiksa secara langsung.</p>

<details>
<summary><h3>A. Membaca soal integral garis kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali komponen medan dan menilai beban perhitungan integral garis langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen eksponensial, trigonometri, dan polinomial</li>
<li>Batas wilayah berupa lingkaran</li>
<li>Integral garis pada cakram berjari-jari 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tulis medan vektor sebagai F = ⟨P, Q⟩ dan integral garis sebagai ∮<sub>C</sub> P dx + Q dy. Di sini, P = e<sup>x²</sup> − y³/3 dan Q = cos(y²) + x³/3. Kurva C membatasi cakram D: x² + y² ≤ 4 dan berorientasi positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi P, Q, kurva, dan orientasinya, lalu nilai beban parametrisasinya. Untuk lingkaran berjari-jari 2, gunakan x = 2 cos t dan y = 2 sin t, 0 ≤ t ≤ 2π. Substitusi komponen eksponensial, trigonometri, dan kubik menghasilkan beberapa integral terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk F = ⟨e<sup>x²</sup> − y³/3, cos(y²) + x³/3⟩ pada lingkaran x² + y² = 4 berorientasi positif, parametrisasi langsung menghasilkan empat suku. <strong>Kunci jawaban:</strong> Perhitungan langsung cukup berat; Teorema Green lebih efisien dan integralnya 8π.</p>
<p><strong>Latihan:</strong> Sebutkan P, Q, dan jari-jari wilayah untuk medan tersebut pada batas positif lingkaran x² + y² = 4. <strong>Kunci jawaban:</strong> P = e<sup>x²</sup> − y³/3, Q = cos(y²) + x³/3, dan jari-jari 2.</p>
<h4>Batas Cakupan</h4>
<p>Kasus dibatasi pada medan tersebut dan wilayah cakram serta segitiga dalam bab ini. Kasus polinomial Bab 9.B tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai konsep integral garis dan orientasi batas dari bab sebelumnya. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan orientasi positif atau menganggap integral garis langsung selalu lebih mudah daripada integral ganda.</p>
</details>

<details>
<summary><h3>B. Menyusun integrannya melalui teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dan menyederhanakan integran Teorema Green dari komponen medan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk Teorema Green untuk sirkulasi</li>
<li>Selisih turunan silang</li>
<li>Integran x² + y² pada kasus ini</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk batas positif berorientasi berlawanan arah jarum jam, Teorema Green menyatakan ∮<sub>C</sub> P dx + Q dy = ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Selisih turunan silang menjadi integran sirkulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk P = e<sup>x²</sup> − y³/3 dan Q = cos(y²) + x³/3, diperoleh ∂Q/∂x = x² dan ∂P/∂y = −y². Jadi, ∂Q/∂x − ∂P/∂y = x² + y².</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Tentukan integran Green untuk F = ⟨e<sup>x²</sup> − y³/3, cos(y²) + x³/3⟩. <strong>Kunci jawaban:</strong> ∂Q/∂x − ∂P/∂y = x² − (−y²) = x² + y².</p>
<p><strong>Latihan:</strong> Hitung ∂Q/∂x − ∂P/∂y di (1, 2). <strong>Kunci jawaban:</strong> 1² + 2² = 5.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya ialah bentuk sirkulasi Teorema Green untuk medan dan wilayah dalam kasus ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai P dan Q dari Subbab A serta turunan parsial. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ∂P/∂y − ∂Q/∂x, sehingga tanda integran terbalik.</p>
</details>

<details>
<summary><h3>C. Memilih koordinat untuk integral lipat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih koordinat sesuai bentuk wilayah dan menyusun batas integral dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koordinat Kartesius pada segitiga</li>
<li>Koordinat kutub pada cakram</li>
<li>Integral pada cakram dan segitiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilih koordinat berdasarkan bentuk wilayah. Pada cakram, koordinat kutub mengubah x² + y² menjadi r². Untuk segitiga bertitik sudut (0, 0), (1, 0), dan (1, 1), batas Kartesiusnya 0 ≤ x ≤ 1 dan 0 ≤ y ≤ x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada cakram, gunakan x = r cos θ, y = r sin θ, dan dA = r dr dθ. Pada segitiga, integral untuk integran x² + y² ialah ∫₀¹ ∫₀ˣ (x² + y²) dy dx.</p>
<ol>
<li>Kenali wilayah dan pilih koordinat yang menyederhanakan batas.</li>
<li>Pada cakram berjari-jari 2, gunakan 0 ≤ r ≤ 2 dan 0 ≤ θ ≤ 2π.</li>
<li>Pada segitiga, ∫₀¹ ∫₀ˣ (x² + y²) dy dx = ∫₀¹ (x³ + x³/3) dx = 1/4 + 1/12 = 1/3. Untuk y² saja, ∫₀¹ ∫₀ˣ y² dy dx = 1/12.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Hitung integral Green untuk integran x² + y² pada cakram x² + y² ≤ 4. <strong>Kunci jawaban:</strong> Dalam koordinat kutub, ∫₀²π ∫₀² r² · r dr dθ = 2π · 4 = 8π.</p>
<p><strong>Latihan:</strong> Hitung ∫₀¹ ∫₀ˣ (x² + y²) dy dx pada segitiga bertitik sudut (0, 0), (1, 0), dan (1, 1). <strong>Kunci jawaban:</strong> ∫₀¹ (x³ + x³/3) dx = 4/3 · 1/4 = 1/3.</p>
<h4>Batas Cakupan</h4>
<p>Kasus ini memakai koordinat Kartesius untuk segitiga dan kutub untuk cakram. Wilayah lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai integran Subbab B dan konsep koordinat kutub. Sumber: MIT OpenCourseWare 18.02SC, Unit 3, <em>Double Integrals and Line Integrals in the Plane</em>; Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor r pada unsur luas dA = r dr dθ dalam koordinat kutub.</p>
</details>

<details>
<summary><h3>D. Menghitung dan menafsirkan hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung integral ganda hasil Teorema Green dan menafsirkan tandanya berdasarkan orientasi batas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integral ganda pada cakram</li>
<li>Integral ganda pada segitiga</li>
<li>Tanda hasil dan orientasi batas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk orientasi positif, sirkulasi pada batas sama dengan ∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA. Integrannya x² + y², sehingga pada cakram berjari-jari 2 hasilnya 8π. Nilai positif sesuai dengan orientasi berlawanan arah jarum jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan batas wilayah yang sesuai. Pada cakram x² + y² ≤ 4, hasilnya ∫₀²π ∫₀² r³ dr dθ = 8π. Pada segitiga bertitik sudut (0, 0), (1, 0), dan (1, 1), hasilnya ∫₀¹ ∫₀ˣ (x² + y²) dy dx = 1/3. Tafsirkan tanda dengan memperhatikan orientasi batas.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Tentukan sirkulasi F = ⟨e<sup>x²</sup> − y³/3, cos(y²) + x³/3⟩ pada batas positif cakram x² + y² ≤ 4. <strong>Kunci jawaban:</strong> Teorema Green memberi ∬<sub>D</sub> (x² + y²) dA = 8π.</p>
<p><strong>Latihan:</strong> Tentukan sirkulasi medan yang sama pada batas positif segitiga bertitik sudut (0, 0), (1, 0), dan (1, 1). <strong>Kunci jawaban:</strong> ∬<sub>D</sub> (x² + y²) dA = ∫₀¹ ∫₀ˣ (x² + y²) dy dx = 1/3.</p>
<h4>Batas Cakupan</h4>
<p>Penafsiran tanda dibatasi pada sirkulasi dan orientasi positif atau negatif. Tafsir fisis lebih lanjut tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai batas integral Subbab C dan bentuk Teorema Green Subbab B. Sumber: Stewart, Clegg, dan Watson, <em>Calculus: Early Transcendentals</em> edisi ke-9, Cengage (2021), §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan orientasi saat membandingkan integral garis dengan integral ganda.</p>
</details>

<details>
<summary><h3>E. Verifikasi dan laporan kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi hasil Teorema Green dengan parametrisasi dan menyusun laporan kasus lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi langsung pada seluruh lingkaran</li>
<li>Pemeriksaan orientasi dan hasil</li>
<li>Laporan berisi medan, wilayah, perhitungan, dan kesimpulan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi langsung berarti menyubstitusikan parametrization ke integral P dx + Q dy. Untuk lingkaran berjari-jari 2 berorientasi positif, gunakan r(t) = ⟨2 cos t, 2 sin t⟩, 0 ≤ t ≤ 2π.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan x = 2 cos t, y = 2 sin t, dx = −2 sin t dt, dan dy = 2 cos t dt, integral menjadi empat suku:
<span>∫₀²π e<sup>4 cos²t</sup>(−2 sin t) dt</span>,
<span>∫₀²π (16/3) sin⁴t dt</span>,
<span>∫₀²π 2 cos t cos(4 sin²t) dt</span>, dan
<span>∫₀²π (16/3) cos⁴t dt</span>.
Suku pertama bernilai 0: substitusi u = cos t memberi nilai antiturunan yang sama di kedua batas. Suku kedua bernilai 4π karena ∫₀²π sin⁴t dt = 3π/4. Suku ketiga bernilai 0 karena merupakan turunan dari sin(4 sin²t). Suku keempat bernilai 4π karena ∫₀²π cos⁴t dt = 3π/4. Jadi, integral langsung bernilai 8π, sesuai dengan Teorema Green.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Verifikasi integral F = ⟨e<sup>x²</sup> − y³/3, cos(y²) + x³/3⟩ pada lingkaran x² + y² = 4 memakai r(t) = ⟨2 cos t, 2 sin t⟩. <strong>Kunci jawaban:</strong> Keempat suku berturut-turut bernilai 0, 4π, 0, dan 4π. Jumlahnya 8π.</p>
<p><strong>Latihan:</strong> Susun kesimpulan laporan untuk medan yang sama pada segitiga bertitik sudut (0, 0), (1, 0), dan (1, 1). <strong>Kunci jawaban:</strong> Medan F = ⟨e<sup>x²</sup> − y³/3, cos(y²) + x³/3⟩ memiliki integran Green x² + y². Pada batas positif segitiga tersebut, sirkulasinya 1/3.</p>
<h4>Batas Cakupan</h4>
<p>Verifikasi langsung dilakukan untuk cakram melalui parametrisasinya, bukan dengan membandingkan dua bentuk teorema atau menghitung ulang integral lipat. Pemeriksaan berfokus pada hasil dan orientasi, bukan format publikasi atau perangkat lunak pelaporan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil Subbab A sampai D dan menutup kasus dengan pemeriksaan langsung. Sumber: Strang dan Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan P dx atau Q dy saat substitusi parametrik, atau memakai tanda dx dan dy yang tidak sesuai arah lintasan.</p>
</details>
</details>