<h1>Deret Taylor dan Maclaurin</h1>

<p><strong>Catatan:</strong> Batas: deret Taylor dan Maclaurin beserta koefisien turunan, pengembangan fungsi dasar, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, batas galat, syarat kesetaraan fungsi dengan deretnya, serta aplikasi perhitungan nilai dan limit; deret pangkat umum beserta radius dan operasinya dibangun pada Buku 31, metode numerik praktis menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menuntaskan gagasan aproksimasi yang dimulai dari deret pangkat. Rangkaiannya meliputi gagasan Taylor dari garis singgung ke orde tinggi, rumus koefisien Taylor dan Maclaurin, pengembangan eksponen dan trigonometri, deret logaritma dan pangkat pecah, deret binomial, ekspansi pada pusat sembarang, sisa Lagrange, pemilihan orde, syarat fungsi analitik, contoh fungsi tandingan, perhitungan limit, deret komposisi, dua bab latihan, kesalahan umum, peta keputusan, tinjauan terpadu, aplikasi numerik, latihan lintas topik, serta studi kasus pemilihan orde.</p>

<details>
<summary><h2>Bab 1: Gagasan Taylor: Dari Garis Singgung ke Aproksimasi Orde Tinggi</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya membangun gagasan. Rumus koefisien, sisa, dan batas galat dibahas pada Bab 2 dan Bab 7.</p>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa aproksimasi linear perlu ditingkatkan ordonya, lalu memperkenalkan gagasan polinomial yang menyesuaikan turunan fungsi di satu titik.</p>

  <details>
  <summary><h3>A. Aproksimasi linear dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang dicapai aproksimasi linear dan di mana ia meleset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis singgung di pusat</li>
    <li>Cocok sampai turunan pertama</li>
    <li>Meleset jauh dari pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear menyesuaikan nilai fungsi dan turunan pertamanya di satu titik. Karena hanya memuat dua informasi, ketelitiannya menurun cepat ketika titik menjauh dari pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pusat, tulis garis singgungnya, hitung nilai di beberapa titik, lalu bandingkan dengan nilai fungsi asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1 + x) ≈ 1 + x/2 memberi 1,05 di x = 0,1 sedangkan nilai aslinya 1,0488. Latihan: bandingkan di x = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus galat aproksimasi linear; galat dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan garis singgung kalkulus dasar dan menjadi titik tolak seluruh Buku 32. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, gagasan aproksimasi bertingkat lebih baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis singgung tetap teliti jauh dari titik singgungnya.</p>

  </details>

  <details>
  <summary><h3>B. Menambah kesesuaian turunan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa penambahan suku kuadrat memperbaiki ketelitian aproksimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku kuadratik</li>
    <li>Kesesuaian turunan kedua</li>
    <li>Perbaikan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan suku berpangkat dua memungkinkan polinomial menyesuaikan turunan kedua fungsi di pusat. Hasilnya lebih teliti daripada garis singgung pada titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun polinomial kuadratik, sesuaikan nilai dan dua turunannya di pusat, lalu bandingkan hasilnya dengan aproksimasi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1 + x) ≈ 1 + x/2 − x²/8 memberi 1,04875 di x = 0,1, lebih dekat ke 1,04881. Latihan: hitung di x = 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan orde; pemilihan orde menjadi isi Bab 8 dan Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan suku orde tinggi. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh aproksimasi linear dan kuadratik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku kuadratik tanpa menyesuaikan turunan keduanya di pusat.</p>

  </details>

  <details>
  <summary><h3>C. Pola umum: menyesuaikan turunan sampai orde n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pola umum polinomial yang menyesuaikan turunan sampai orde ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian sampai orde n</li>
    <li>Banyak syarat</li>
    <li>Derajat polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berderajat n memiliki n + 1 koefisien, sehingga dapat menyesuaikan nilai fungsi dan n turunannya di pusat. Inilah gagasan dasar polinomial Taylor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan fungsi di pusat sampai orde n, susun syaratnya, lalu tentukan koefisien yang memenuhinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk √(1 + x) di pusat 0, turunan ketiga di pusat bernilai 3/8 sehingga koefisien kubiknya 3/48 = 1/16. Latihan: tentukan koefisien orde empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian keunikan polinomial; keunikan dipakai dari Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan rumus koefisien pada Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 aproksimasi dengan polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun polinomial berderajat n tanpa memeriksa jumlah koefisien yang tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa pusat dipilih di titik yang mudah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pusat aproksimasi berdasarkan kemudahan perhitungan turunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan mudah dihitung</li>
    <li>Titik yang dekat dengan sasaran</li>
    <li>Pusat nol sebagai pilihan umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat dipilih agar turunan fungsi di titik itu mudah dihitung dan agar titik yang ingin dihampiri tidak terlalu jauh. Pusat nol menjadi pilihan umum karena menyederhanakan bentuk suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa turunan di beberapa calon pusat, pilih yang termudah, lalu pastikan sasaran masih di dalam jangkauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menghampiri √1,1 dipilih pusat 1 karena turunan di sana sederhana. Latihan: pilih pusat untuk menghampiri ln(1,02).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pertimbangan praktis pada Bab 20. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 aproksimasi polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat jauh dari sasaran sehingga banyak suku diperlukan.</p>

  </details>

  <details>
  <summary><h3>E. Dari aproksimasi ke deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana aproksimasi berorde naik berujung pada deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial orde n</li>
    <li>Penambahan suku</li>
    <li>Batas menuju deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila orde polinomial dinaikkan terus, diperoleh barisan polinomial yang mendekati fungsi. Limit barisan itu adalah deret Taylor fungsi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun polinomial untuk beberapa orde, amati penambahan sukunya, lalu tuliskan bentuk deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: polinomial √(1 + x) sampai orde tiga memberi 1 + x/2 − x²/8 + x³/16. Latihan: tulis sampai orde empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa deretnya mewakili fungsi; syarat itu dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke rumus koefisien Bab 2. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, gagasan aproksimasi bertingkat lebih baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deretnya mewakili fungsi di semua titik tanpa memeriksa sisa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Rumus Deret Taylor dan Maclaurin (Koefisien Turunan ke-n)</h2></summary>

<p><strong>Batas bab:</strong> Rumus ini memberi syarat perlu bagi koefisien deret Taylor. Pemenuhan syarat itu belum menjamin deretnya mewakili fungsi; pertanyaan itu dibahas pada Bab 9.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus koefisien dengan menurunkan deret pangkat berulang lalu mengevaluasinya di pusat, dan memperkenalkan nama khusus Maclaurin untuk pusat nol.</p>

  <details>
  <summary><h3>A. Penurunan koefisien langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus koefisien lewat penurunan berulang dan evaluasi di pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama di pusat</li>
    <li>Turunan kedua di pusat</li>
    <li>Pola faktorial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret sekali lalu mengevaluasi di pusat memberi c_1, menurunkan dua kali memberi 2c_2, dan seterusnya. Pola faktorial inilah yang menghasilkan pembagi k!.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deretnya, turunkan bertahap, evaluasi di pusat, lalu catat koefisien yang diperoleh pada tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret f(x) = 1/(1 − x) di pusat 0 memberi c_2 = 1 dan c_3 = 1 sesuai turunan f''(0) = 2 dan f'''(0) = 6. Latihan: turunkan rumus untuk c_4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa rumus ini satu-satunya; keunikan dipakai dari Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, rumus koefisien dan contoh pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagi faktorial karena hanya mengandalkan nilai turunan.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Taylor di pusat a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor fungsi pada pusat sembarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (x − a)^k</li>
    <li>Koefisien f^{(k)}(a)/k!</li>
    <li>Penulisan sigma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor fungsi f di pusat a berbentuk ∑ f^{(k)}(a)(x − a)^k/k!. Pusat a menentukan bentuk pangkatnya, sedangkan fungsi menentukan koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan di pusat, susun koefisiennya, lalu tulis deret dengan pangkat (x − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x di pusat 1 memberi c_k = (−1)^k sehingga deretnya ∑ (−1)^k (x − 1)^k. Latihan: tentukan tiga koefisien pertama f(x) = √x di pusat 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang membuat fungsi tidak terdefinisi; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus baku seluruh bab berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 rumus deret Taylor dan Maclaurin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Deret Maclaurin sebagai kasus pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin dan menyebutnya sebagai kasus khusus deret Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Bentuk ∑ f^{(k)}(0) x^k/k!</li>
    <li>Penamaan Maclaurin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Maclaurin adalah deret Taylor dengan pusat nol. Namanya berbeda karena sering dipakai tersendiri, tetapi rumusnya identik dengan rumus Taylor pada a = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pusatnya nol, hitung turunan di nol, susun koefisiennya, lalu tulis deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^x memberi deret Maclaurin ∑ x^k/k!. Latihan: tulis deret Maclaurin f(x) = 1/(1 + x) sampai empat suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membedakan keduanya secara konseptual; perbedaannya hanya pada nama dan pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bentuk yang paling sering dipakai. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 rumus koefisien Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut deret berpusat di 2 sebagai deret Maclaurin.</p>

  </details>

  <details>
  <summary><h3>D. Polinomial Taylor dan sukunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan polinomial Taylor berorde n dan menyebut suku terakhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi T_n(x)</li>
    <li>Suku ke-n</li>
    <li>Hubungan dengan deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Taylor T_n memuat suku sampai orde n, yaitu potongan deret Taylor setelah suku ke-n. Suku berikutnya menentukan besarnya sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deretnya, potong setelah suku ke-n, lalu tandai suku berikutnya sebagai suku pertama sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x, T_3(x) = 1 + x + x²/2 + x³/6 dan suku pertama sisanya x⁴/24. Latihan: tulis T_4 untuk cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran sisa; batas sisa dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi acuan pada aproksimasi Bab 8. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, penurunan koefisien lewat turunan berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong deret pada suku yang salah lalu menyebutnya T_n.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan penulisan rumus yang lazim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa penulisan rumus Taylor dan menemukan kekeliruan yang sering muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorial yang terlewat</li>
    <li>Pangkat yang tidak sesuai pusat</li>
    <li>Indeks awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah melupakan faktorial, menulis x^k untuk pusat bukan nol, dan memulai indeks dari 1 padahal suku pertama berindeks 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa faktorial, pangkat, dan indeks awal, lalu cocokkan koefisien pertama dengan nilai fungsi di pusat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penulisan ∑ f^{(k)}(a)(x − a)^k tanpa faktorial memberi c_1 = f'(a) yang salah. Latihan: perbaiki penulisan deret untuk f(x) = cos x di pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan formal; pemeriksaan koefisien pertama sudah menangkap banyak kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke pengembangan fungsi dasar Bab 3. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, rumus koefisien dan contoh pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa rumus dengan satu suku saja sehingga kekeliruan pada suku lain lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mengembangkan Fungsi Dasar: e pangkat x, sin, dan cos</h2></summary>

<p><strong>Batas bab:</strong> Rumus yang diperoleh berlaku untuk semua bilangan real, tetapi bukti keberlakuannya ditunda sampai Bab 9. Di sini deretnya dibangun lewat pola koefisien.</p>

<p><strong>Catatan:</strong> Bab ini mengembangkan tiga fungsi dasar yang turunannya berpola sederhana, sehingga deret Maclaurinnnya dapat ditulis dengan rumus umum.</p>

  <details>
  <summary><h3>A. Deret Maclaurin e pangkat x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin e^x dan menyebutkan pola koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan sama</li>
    <li>Koefisien 1/k!</li>
    <li>Berlaku untuk semua x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi e^x memiliki semua turunan sama dengan e^x sehingga nilainya di pusat nol selalu 1. Koefisiennya karena itu 1/k! dan deretnya berlaku untuk semua x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan di nol, susun koefisiennya, lalu tulis deretnya beserta daerah berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^x = 1 + x + x²/2 + x³/6 + ... dan di x = 1 memberi 2,66667 dengan empat suku lalu 2,70833 dengan lima suku. Latihan: hitung dengan enam suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan berlakunya untuk semua x; hal itu dibahas pada Bab 9 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus Maclaurin Bab 2 dan menjadi sumber deret bagi subbab berikutnya. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh pengembangan e^x, sin, dan cos.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deretnya hanya berlaku di sekitar nol karena pangkatnya kecil.</p>

  </details>

  <details>
  <summary><h3>B. Deret Maclaurin sin dan cos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Maclaurin sinus dan kosinus beserta pola tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola empat turunan</li>
    <li>Pangkat ganjil untuk sin</li>
    <li>Pangkat genap untuk cos</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan sinus dan kosinus berulang dengan pola empat langkah, sehingga hanya pangkat ganjil atau genap yang muncul. Tandanya berganti setiap dua suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung empat turunan pertama di nol, kenali pola yang muncul, lalu tulis deretnya dengan rumus umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x = x − x³/6 + x⁵/120 − ... dan cos x = 1 − x²/2 + x⁴/24 − ... . Latihan: hitung sin(0,5) dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai satuan derajat; seluruh perhitungan memakai satuan radian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh pola tanda pada latihan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, pola koefisien sinus dan kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sinus dalam derajat lalu memakai rumus yang berlaku untuk radian.</p>

  </details>

  <details>
  <summary><h3>C. Turunan deret sinus dan kosinus saling bertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa turunan deret sinus menghasilkan deret kosinus dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan suku demi suku</li>
    <li>Pertukaran sin dan cos</li>
    <li>Pemeriksaan konsistensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret sinus suku demi suku menghasilkan deret kosinus, dan menurunkan deret kosinus menghasilkan min deret sinus. Hasil ini konsisten dengan sifat turunan kedua fungsi itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan deretnya suku demi suku, susun ulang indeksnya, lalu bandingkan dengan deret pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan dari x − x³/6 + x⁵/120 adalah 1 − x²/2 + x⁴/24 yang tepat deret kosinus. Latihan: turunkan deret kosinus dan bandingkan dengan min deret sinus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti keabsahan penukaran turunan; sifat itu dipakai dari Buku 31 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan mandiri yang murah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret Maclaurin e^x, sin x, cos x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan deret tanpa menyesuaikan indeks sehingga sukunya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret fungsi baru dari kombinasi deret dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan deret</li>
    <li>Perkalian konstanta</li>
    <li>Substitusi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi linear deret dasar memberi deret fungsi baru tanpa perlu menghitung turunan ulang. Substitusi sederhana seperti −x juga dapat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deret dasar yang terlibat, gabungkan suku demi suku, lalu periksa dua suku pertamanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cosh x = (e^x + e^{−x})/2 memberi 1 + x²/2 + x⁴/24 + ... . Latihan: tentukan deret untuk (e^x − e^{−x})/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian dua deret dasar; kasus itu memakai Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B dan menjadi bekal deret komposisi Bab 12. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret Maclaurin fungsi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret dengan pusat berbeda tanpa menyamakan pusatnya.</p>

  </details>

  <details>
  <summary><h3>E. Nilai pendekatan dari deret dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai pendekatan fungsi dasar dengan beberapa suku dan membandingkannya dengan nilai acuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi nilai kecil</li>
    <li>Jumlah beberapa suku</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pendekatan diperoleh dengan mensubstitusikan bilangan kecil ke deret dan menjumlahkan beberapa suku. Makin dekat nilai x ke nol, makin sedikit suku yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai x, jumlahkan suku-sukunya, lalu bandingkan hasilnya dengan nilai acuan yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(0,5) dengan tiga suku memberi 0,479427 sedangkan nilai acuannya 0,479426. Latihan: hitung cos(0,5) dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke deret logaritma serta pangkat pecah Bab 4. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh pengembangan e^x, sin, dan cos.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai x yang jauh dari pusat sehingga banyak suku diperlukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Deret Maclaurin Logaritma dan Pangkat Pecah</h2></summary>

<p><strong>Batas bab:</strong> Kedua deret memiliki batas daerah yang lebih sempit daripada deret eksponen. Batas itu menjadi bagian wajib pada setiap penulisan hasil.</p>

<p><strong>Catatan:</strong> Bab ini mengembangkan deret untuk ln(1 + x) dan fungsi berpangkat pecahan, dengan penekanan pada batas daerah berlakunya.</p>

  <details>
  <summary><h3>A. Deret ln(1 + x) lewat integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret ln(1 + x) dari deret geometri dengan integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret 1/(1 + x)</li>
    <li>Integrasi suku demi suku</li>
    <li>Konstanta dari nilai di nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ln(1 + x) diperoleh dengan mengintegrasikan deret 1/(1 + t) = ∑ (−1)^k t^k. Konstanta integrasinya nol karena ln 1 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deret 1/(1 + t), integrasikan suku demi suku, tentukan konstantanya, lalu tulis hasilnya beserta batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1 + x) = x − x²/2 + x³/3 − x⁴/4 + ... untuk −1 < x ≤ 1. Latihan: hitung ln(1,2) dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perilaku di x = −1; titik itu di luar daerah yang dipakai pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan integrasi deret Buku 31 Bab 6 dan menjadi contoh pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret ln(1 + x) lewat integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deretnya tanpa batas −1 < x ≤ 1 sehingga kesetaraannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Batas daerah deret logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa daerah deret logaritma lebih sempit daripada deret eksponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius 1</li>
    <li>Perilaku di x = 1</li>
    <li>Kegagalan di x = −1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ln(1 + x) memiliki radius 1 karena titik singular fungsi aslinya di x = −1. Di x = 1 deretnya konvergen bersyarat, sedangkan di x = −1 deretnya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik singularnya, hitung jarak ke pusat, lalu periksa kedua titik ujung dengan uji bilangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di x = 1 deretnya menjadi deret harmonik berganti tanda yang konvergen ke ln 2. Latihan: periksa x = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji lanjutan di luar Buku 30; pemeriksaan ujung memakai uji yang sudah ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret logaritma dan pangkat rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret berlaku juga di x = −1 karena fungsinya terdefinisi di sana.</p>

  </details>

  <details>
  <summary><h3>C. Deret untuk pangkat pecahan satu per dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret √(1 + x) beserta koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang akar</li>
    <li>Pola koefisien</li>
    <li>Daerah |x| < 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien deret √(1 + x) mengikuti pola yang melibatkan pangkat setengah. Bentuk umumnya diturunkan dari rumus binomial pada Bab 5, tetapi beberapa suku pertamanya dapat dihitung langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan di nol sampai orde yang diperlukan, susun koefisiennya, lalu tulis deret beserta daerahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(1 + x) = 1 + x/2 − x²/8 + x³/16 − 5x⁴/128 + ... . Latihan: hitung √1,1 dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus koefisien umum; rumus itu menjadi isi Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal deret binomial Bab 5. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh ln(1 + x) dan (1 + x)^{1/2}.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan akar tanpa menyederhanakan pangkat negatifnya.</p>

  </details>

  <details>
  <summary><h3>D. Deret 1/(1 − x) sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan deret logaritma dan deret pangkat pecah dengan deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien deret geometri</li>
    <li>Perbedaan kecepatan</li>
    <li>Perbandingan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri memiliki koefisien konstan sehingga lebih cepat dijumlahkan, sedangkan deret logaritma dan pangkat pecah memiliki koefisien yang menurun perlahan. Perbandingan ini penting saat memilih representasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua deret, bandingkan koefisiennya, lalu tentukan mana yang lebih cepat mencapai ketelitian tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,1) dengan tiga suku memberi 0,09533 sedangkan nilai acuannya 0,09531, dan 1/(1 − 0,1) dengan empat suku memberi 1,1111. Latihan: bandingkan untuk nilai x = 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi; perbandingan dibatasi pada suku-suku awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C dan menjadi bekal pemilihan representasi Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret ln(1 + x) dan pangkat pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah suku tanpa memperhatikan besarnya nilai x.</p>

  </details>

  <details>
  <summary><h3>E. Menulis hasil dengan batas berlakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil pengembangan disertai batas daerah yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi selang</li>
    <li>Pemeriksaan ujung</li>
    <li>Penulisan hasil lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pengembangan fungsi ditulis bersama batas daerahnya, termasuk keterangan apakah titik ujung termasuk. Penulisan tanpa batas dianggap belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deretnya, tentukan radius dan titik ujungnya, lalu tulis batasnya dalam notasi selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1 + x) = ∑ (−1)^{k+1} x^k/k untuk −1 < x ≤ 1. Latihan: tulis hasil √(1 + x) beserta batasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung untuk setiap contoh; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke deret binomial Bab 5. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret ln(1 + x) lewat integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret dengan tanda sama dengan tanpa menyebut batas berlakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Deret Binomial untuk Pangkat Rasional</h2></summary>

<p><strong>Batas bab:</strong> Deret binomial hanya berlaku untuk |x| < 1. Pada pangkat bilangan bulat positif, deretnya berhenti dan kembali menjadi polinomial biasa.</p>

<p><strong>Catatan:</strong> Bab ini memperluas teorema binomial dari pangkat bilangan bulat ke pangkat bilangan real, sehingga fungsi berpangkat pecahan dan negatif dapat dikembangkan menjadi deret.</p>

  <details>
  <summary><h3>A. Koefisien binomial untuk pangkat real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien binomial yang pangkatnya bukan bilangan bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien</li>
    <li>Perkalian menurun</li>
    <li>Pembagi faktorial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien binomial untuk pangkat k didefinisikan sebagai hasil kali menurun k, k − 1, k − 2, dan seterusnya, dibagi faktorial indeksnya. Definisi ini berlaku juga untuk k bukan bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali menurunnya, bagi dengan faktorial, lalu sederhanakan tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk k = 1/2 diperoleh koefisien kedua (1/2)(−1/2)/2 = −1/8. Latihan: hitung koefisien ketiga untuk k = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi kombinatorial formal; definisinya ditulis eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret pangkat pecah Bab 4 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Binomial Series*, koefisien binomial dan contoh pangkat setengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan hasil kali menurun lebih awal sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Rumus deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret binomial (1 + x)^k beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk jumlah koefisien</li>
    <li>Daerah |x| < 1</li>
    <li>Kasus k bilangan bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial menyatakan (1 + x)^k = ∑ c(k, n) x^n untuk |x| < 1. Bila k bilangan bulat tak negatif, deretnya berhenti pada n = k dan menjadi polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis koefisiennya satu per satu, susun deretnya, lalu tentukan batas daerah dan kasus berhentinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + x)^{1/2} = 1 + x/2 − x²/8 + x³/16 − ... untuk |x| < 1. Latihan: tulis empat suku pertama (1 + x)^{1/3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan rumusnya; rumus dipakai sebagai hasil pengembangan Taylor di pusat nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi rumus baku bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret binomial di luar |x| < 1 sehingga hasilnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat negatif dan tanda koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret binomial dengan pangkat negatif dan menentukan pola tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat negatif</li>
    <li>Tanda seluruh koefisien</li>
    <li>Bentuk kebalikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pangkat negatif, seluruh koefisien binomial bertanda sama atau berganti menurut pangkatnya. Bentuk ini setara dengan deret geometri untuk pangkat −1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung koefisiennya, periksa tanda yang muncul, lalu tulis deretnya dan bandingkan dengan deret geometri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + x)^{−1} = 1 − x + x² − x³ + ... sesuai deret geometri. Latihan: tulis empat suku pertama (1 − x)^{−2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pangkat negatif yang bukan bilangan bulat pada contoh utama; contoh dipilih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan konsistensi dengan Buku 31 Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada hasil kali menurun sehingga koefisiennya salah tanda.</p>

  </details>

  <details>
  <summary><h3>D. Batas berlakunya deret binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa batas |x| < 1 muncul dan bagaimana perilaku di titik ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius 1</li>
    <li>Perilaku di x = 1</li>
    <li>Ketergantungan pada k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial memiliki radius 1 karena fungsi (1 + x)^k memiliki titik singular di x = −1. Perilaku di x = 1 bergantung pada nilai k dan harus diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik singular, tulis radiusnya, lalu periksa titik ujung dengan uji deret bilangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + x)^{1/2} konvergen di x = 1 tetapi divergen di x = −1. Latihan: periksa titik ujung untuk k = −1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyimpulkan titik ujung secara umum untuk semua k; contoh dipilih per kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 15. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh (1 + x)^k untuk k bukan bilangan bulat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret binomial dengan tanda sama dengan tanpa batas |x| < 1.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian binomial untuk aproksimasi akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret binomial untuk menaksir nilai akar dan pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan 1 + x</li>
    <li>Beberapa suku pertama</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar dan pangkat pecahan didekati dengan menulis bilangannya sebagai 1 + x dengan x kecil, lalu memakai beberapa suku deret binomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bilangan sebagai kelipatan 1 + x, hitung beberapa suku, lalu bandingkan hasilnya dengan nilai acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∜16,8 = 2(1 + 0,05)^{1/4} ≈ 2(1 + 0,0125 − 0,00023 + 0,00001) = 2,02455 sedangkan nilai acuannya 2,02454. Latihan: taksir ∛8,4 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke perluasan pada pusat sembarang Bab 6. Sumber: Paul's Online Math Notes, *Calculus II — Binomial Series*, koefisien binomial dan contoh pangkat setengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x yang tidak kecil sehingga banyak suku diperlukan dan galat membesar.</p>

  </details>

  <details>
  <summary><h3>F. Deret binomial untuk akar pangkat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret binomial berpangkat sepertiga untuk menaksir akar pangkat tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat 1/3</li>
    <li>Tiga suku pertama</li>
    <li>Pemilihan titik pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret binomial berpangkat sepertiga memakai koefisien 1/3, −1/9, dan 5/81. Deret itu dipakai menaksir akar pangkat tiga bilangan yang dekat dengan satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bilangan sebagai pangkat tiga dikali (1 + x), terapkan deret binomial, lalu kalikan kembali pangkat tiganya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∜16,8 ditaksir lewat bentuk 2(1 + 0,05)^{1/4} dan memberi 2,02455. Latihan: taksir ∛1,2 dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan titik pusat selain satu; penggeseran pangkat dilakukan lewat pemfaktoran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan melengkapi contoh pangkat pecah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret binomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali pangkat tiga di luar kurung sehingga hasilnya jauh terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ekspansi Taylor pada Titik Sembarang dan Pergeseran Sumbu</h2></summary>

<p><strong>Batas bab:</strong> Pergeseran pusat tidak mengubah radius, tetapi mengubah selang berlaku. Kekeliruan menyamakan selang dengan pusat nol menjadi fokus Subbab D.</p>

<p><strong>Catatan:</strong> Bab ini melatih pengembangan fungsi pada pusat selain nol, termasuk penentuan daerah berlaku yang ikut bergeser bersama pusatnya.</p>

  <details>
  <summary><h3>A. Pusat sembarang dan bentuk pangkatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor pada pusat a beserta bentuk pangkat yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (x − a)^k</li>
    <li>Evaluasi turunan di a</li>
    <li>Peran pergeseran sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat a, seluruh pangkat berbentuk (x − a)^k dan turunan dievaluasi di a. Pengembangan di pusat bukan nol sama dengan menggeser sumbu koordinat ke titik a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pusatnya, evaluasi turunan di titik itu, susun koefisiennya, lalu tulis deret dengan pangkat (x − a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln x di pusat 1 memberi (x − 1) − (x − 1)²/2 + (x − 1)³/3 − ... . Latihan: tulis tiga suku pertama √x di pusat 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat di luar domain fungsi; pusat selalu di dalam domain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rumus Taylor Bab 2 dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret berpusat di a bukan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>B. Turunan fungsi rasional di pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan berulang fungsi rasional di pusat selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang</li>
    <li>Pola tanda</li>
    <li>Penyederhanaan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional di pusat bukan nol memiliki turunan berulang yang membentuk pola tanda dan pangkat. Pola itu memungkinkan penulisan rumus koefisien umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beberapa turunan di pusat, kenali polanya, lalu tulis koefisiennya secara umum bila pola sudah jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/x di pusat 1 memberi koefisien (−1)^k karena turunannya berganti tanda. Latihan: tentukan pola koefisien 1/(x + 2) di pusat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian pola lewat induksi; pola diperiksa pada beberapa orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada latihan Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret Taylor pada pusat sembarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan tanpa menyamakan penyebut sehingga polanya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Daerah berlaku setelah pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selang berlaku deret Taylor setelah pusatnya digeser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius tetap</li>
    <li>Selang bergeser</li>
    <li>Titik singular terdekat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius deret tidak berubah karena pergeseran pusat, tetapi selangnya bergeser menjadi (a − R, a + R). Radius ditentukan oleh jarak pusat ke titik singular terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik singular, hitung jaraknya ke pusat, lalu tulis selang berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln x di pusat 1 memiliki radius 1 dan berlaku pada 0 < x ≤ 2. Latihan: tentukan selang untuk 1/x di pusat 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan beberapa titik singular pada subbab ini; contoh dibatasi satu singular.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Subbab E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 pergeseran pusat pengembangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin selang deret berpusat nol padahal pusatnya sudah bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menggeser hasil deret yang sudah dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh deret berpusat a dengan mensubstitusikan x − a ke deret berpusat nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x − a</li>
    <li>Deret baku</li>
    <li>Pemeriksaan dua suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar deret berpusat a diperoleh dengan mensubstitusikan x − a ke deret baku berpusat nol. Cara ini lebih hemat daripada menghitung turunan berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih deret baku, substitusikan x − a, sesuaikan pangkatnya, lalu tentukan selang berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − (x − 2)) memberi ∑ (x − 2)^k untuk |x − 2| < 1. Latihan: tulis deret e^{x−1} di pusat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi yang mengubah bentuk fungsi secara rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C serta menjadi cara tercepat pada latihan Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh ln x di pusat 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan x − a tanpa menyesuaikan selang berlakunya.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan lazim pada pusat bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan yang sering muncul saat pusatnya bukan nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat tanpa pengurangan</li>
    <li>Selang tanpa pergeseran</li>
    <li>Turunan di titik salah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah menulis x^k alih-alih (x − a)^k, memakai selang berpusat nol, dan mengevaluasi turunan di nol padahal pusatnya a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pangkatnya, periksa titik evaluasi turunannya, lalu periksa selang berlakunya sebelum menutup jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret √x di pusat 4 harus memakai (x − 4)^k, bukan x^k. Latihan: perbaiki penulisan deret 1/x di pusat 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan formal; tiga pemeriksaan di atas menangkap sebagian besar kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke sisa Lagrange Bab 7. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret berpusat di a bukan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa pangkat tetapi lupa memeriksa selang berlakunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sisa Lagrange dan Pembatasan Galat Aproksimasi</h2></summary>

<p><strong>Batas bab:</strong> Pembatasan galat menuntut batas atas turunan ke-(n+1) pada selang, bukan hanya di pusat. Pencarian batas M inilah bagian tersulit pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan bentuk sisa Lagrange dan memakainya untuk membatasi galat polinomial Taylor pada suatu selang.</p>

  <details>
  <summary><h3>A. Definisi sisa dan perannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hubungan fungsi, polinomial Taylor, dan sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>f(x) = T_n(x) + R_n(x)</li>
    <li>Sisa sebagai galat</li>
    <li>Ketergantungan pada x dan n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa R_n adalah selisih antara fungsi dan polinomial Taylor-nya. Karena itu galat aproksimasi tepat sama dengan nilai sisa pada titik yang dihampiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hubungannya, tentukan titik yang dihampiri, lalu hitung selisihnya sebagai nilai sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x dengan T_3 di x = 0,2, sisa sekitar 0,000069 dan positif. Latihan: tentukan tanda sisa untuk cos x dengan T_2 di x = 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk sisa; bentuk itu dipakai sebagai rumus siap pakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan polinomial Taylor Bab 2 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, bentuk sisa dan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan galat dengan suku terakhir yang dijumlahkan.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Lagrange untuk sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk Lagrange sisa Taylor beserta letak titik antaranya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R_n(x)</li>
    <li>Turunan ke-(n+1)</li>
    <li>Titik c di antara a dan x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Lagrange menyatakan R_n(x) sama dengan turunan ke-(n+1) fungsi di suatu titik c dikali (x − a)^{n+1} dibagi (n+1)!. Titik c berada di antara pusat a dan titik x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumusnya, tentukan n dan pusatnya, lalu sebutkan bahwa c berada di antara a dan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk T_2 e^x di pusat 0, sisanya e^c x³/6 dengan c di antara 0 dan x. Latihan: tulis sisa untuk T_3 sin x di pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bentuk Lagrange; bentuknya dipakai sebagai rumus baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran galat dan sisa Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan turunan ke-n padahal rumusnya memakai turunan ke-(n+1).</p>

  </details>

  <details>
  <summary><h3>C. Mencari batas atas turunan pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas M untuk turunan ke-(n+1) pada selang yang relevan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas M pada selang</li>
    <li>Pemeriksaan tanda turunan</li>
    <li>Pemilihan batas aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat diperoleh dengan mengganti turunan di titik c oleh batas atasnya pada seluruh selang. Batas M harus sah untuk setiap c yang mungkin, sehingga dipilih batas aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan bentuk turunan ke-(n+1), periksa nilainya pada selang, ambil batas terbesarnya, lalu tulis M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x pada [0;0,2] dipakai M = e^{0,2} ≈ 1,2214. Latihan: tentukan M untuk sin x pada [0;0,5] dengan n = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman yang mudah dibuktikan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi langkah tersulit pada pembatasan galat. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 sisa Taylor dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai turunan di pusat sebagai batas, padahal batas harus berlaku di seluruh selang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat aproksimasi dengan rumus sisa Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi M</li>
    <li>Pangkat (x − a)^{n+1}</li>
    <li>Pembagi (n+1)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah M ditentukan, batas galat diperoleh dengan mengganti turunan oleh M pada rumus sisa. Hasilnya berupa bilangan yang bergantung pada jarak x ke pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumusnya, sisipkan M dan jarak ke pusat, hitung batasnya, lalu bandingkan dengan toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x dengan T_3 di x = 0,2 diperoleh batas galat 1,2214 · 0,0016/24 ≈ 0,0000814. Latihan: hitung batas galat untuk T_4 di x = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas dari M aman sudah memenuhi syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi hasil akhir bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, bentuk sisa dan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak ke pusat tanpa memangkatkan ke-(n+1).</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan batas galat dengan galat sebenarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa batas galat memang lebih besar daripada galat sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sebenarnya</li>
    <li>Batas aman</li>
    <li>Pemeriksaan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat dari sisa Lagrange selalu lebih besar atau sama dengan galat sebenarnya. Bila hasilnya lebih kecil, ada kekeliruan pada penentuan M atau pada perhitungan batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat sebenarnya dengan nilai acuan, bandingkan dengan batasnya, lalu telusuri bila batasnya lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas 0,0000814 pada contoh Subbab D memang lebih besar daripada galat sebenarnya 0,000069. Latihan: periksa hal serupa untuk cos x dengan T_2 di x = 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penghitungan galat sebenarnya secara teliti; pemeriksaan kewajaran sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke pemilihan orde Bab 8. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh pembatasan galat dengan M.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima batas galat yang lebih kecil daripada galat sebenarnya tanpa memeriksa ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Galat Jumlah Terpotong dan Pemilihan Orde yang Cukup</h2></summary>

<p><strong>Batas bab:</strong> Penentuan orde menuntut percobaan bertahap karena batas galat bergantung pada n melalui faktorial dan pangkat. Tidak ada rumus tertutup untuk n.</p>

<p><strong>Catatan:</strong> Bab ini membalik arah pemakaian sisa Lagrange: dari batas galat yang diketahui ditentukan orde polinomial yang diperlukan untuk mencapai toleransi.</p>

  <details>
  <summary><h3>A. Menyusun ketaksamaan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ketaksamaan yang menghubungkan batas galat dengan toleransi yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat sebagai fungsi n</li>
    <li>Toleransi</li>
    <li>Ketaksamaan yang harus dipenuhi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde yang diperlukan adalah orde terkecil yang membuat batas galatnya tidak melebihi toleransi. Ketaksamaan itu disusun dari rumus sisa dengan M yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas galat sebagai fungsi n, tetapkan toleransi, lalu susun ketaksamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x di x = 0,5 dengan toleransi 10⁻³, ketaksamaannya M · 0,5^{n+1}/(n+1)! ≤ 0,001. Latihan: susun ketaksamaan untuk cos x di x = 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelesaian ketaksamaan secara tertutup; percobaan bertahap dianggap sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi langkah pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh menentukan orde untuk toleransi tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun ketaksamaan tanpa menyertakan faktorial sehingga ordenya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Mencoba orde bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde minimum dengan mencoba beberapa nilai n secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Percobaan n = 1, 2, 3</li>
    <li>Pemeriksaan batas</li>
    <li>Penghentian pada orde pertama yang cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde minimum dicari dengan menaikkan n satu per satu sampai batas galat memenuhi toleransi. Karena faktorial tumbuh cepat, biasanya hanya perlu beberapa percobaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas untuk n = 1, bila belum cukup naikkan n, lalu hentikan pada orde pertama yang memenuhi toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x di x = 0,5 dengan toleransi 10⁻³, n = 3 memberi batas 0,00043 sehingga cukup. Latihan: tentukan n untuk toleransi 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran asimtotik untuk mempercepat pencarian; percobaan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencarian pada orde yang batasnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh jarak ke pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana jarak titik ke pusat mempengaruhi orde yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak |x − a|</li>
    <li>Pangkat jarak</li>
    <li>Penambahan orde</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin jauh titik dari pusat, makin besar pangkat jarak yang muncul sehingga orde yang diperlukan bertambah. Karena itu pemilihan pusat yang dekat dengan sasaran sangat menolong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak ke pusat, bandingkan kebutuhan orde pada dua jarak berbeda, lalu simpulkan pengaruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghampiri e^{0,1} cukup dengan n = 2, sedangkan e^{1} memerlukan n = 6 untuk toleransi 10⁻³ karena batas pada n = 5 masih 0,00378. Latihan: bandingkan n untuk x = 0,2 dan x = 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut tabel lengkap; dua contoh pembanding sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan pemilihan pusat pada Bab 1 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 banyak suku dan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orde yang sama selalu cukup untuk semua titik.</p>

  </details>

  <details>
  <summary><h3>D. Galat jumlah terpotong pada deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan galat pemotongan deret dari galat aproksimasi polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan setelah suku ke-n</li>
    <li>Sisa deret</li>
    <li>Kesamaan kedua sudut pandang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemotongan deret setelah suku ke-n sama dengan sisa R_n pada titik yang sama. Kedua sudut pandang memberi batas yang sama, sehingga rumus sisa Lagrange dapat dipakai untuk keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik dan n, tulis sisanya, lalu hitung batasnya dengan rumus yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memotong deret e^x setelah suku ke-4 di x = 0,5 memberi galat di bawah 0,00043. Latihan: hitung batas untuk pemotongan setelah suku ke-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membedakan kedua istilah secara formal; kesamaannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyambung ke pemilihan orde pada Bab 20. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh penentuan n dari batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung galat pemotongan dengan suku terakhir yang dijumlahkan.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan hasil lengkap dengan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil aproksimasi beserta orde dan batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi T_n</li>
    <li>Titik yang dihampiri</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil aproksimasi ditulis lengkap bila memuat polinomial yang dipakai, titiknya, nilai hasilnya, dan batas galatnya. Penulisan ini membuat hasil dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis T_n, titiknya, hasil hitungnya, lalu batas galat yang diperoleh dari sisa Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{0,5} ≈ T_3(0,5) = 1,64583 dengan batas galat 0,00043. Latihan: tulis hasil lengkap untuk cos 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke fungsi analitik Bab 9. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh menentukan orde untuk toleransi tertentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa orde sehingga ketelitiannya tidak dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Analitik dan Kapan Deret Taylor Mewakili Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Koefisien yang benar belum menjamin kesetaraan. Bab ini menjelaskan mengapa syarat tambahan diperlukan dan bagaimana syarat itu diperiksa.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat agar deret Taylor benar-benar mewakili fungsinya, yaitu sisa yang menuju nol pada titik yang ditinjau.</p>

  <details>
  <summary><h3>A. Syarat sisa menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat yang membuat deret Taylor sama dengan fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R_n(x) menuju nol</li>
    <li>Kesetaraan fungsi dan deret</li>
    <li>Berlaku per titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Taylor mewakili fungsi di titik x bila sisa R_n(x) menuju nol saat n membesar. Tanpa syarat ini, deretnya hanya memiliki koefisien yang benar tetapi belum tentu jumlahnya sama dengan fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hubungan fungsi dengan polinomial dan sisa, lalu periksa apakah sisanya menuju nol di titik itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^x, sisa Lagrange dibatasi M |x|^{n+1}/(n+1)! yang menuju nol untuk semua x. Latihan: periksa syarat itu untuk cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa sisa menuju nol untuk semua fungsi; pemeriksaan dilakukan per contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi pernyataan inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, teorema sisa menuju nol dan syarat representasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kesetaraan hanya dari kesamaan koefisien.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi analitik pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti fungsi analitik dan menyebutkan contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan ada</li>
    <li>Deret mewakili pada selang</li>
    <li>Contoh fungsi elementer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi disebut analitik pada selang bila deret Taylor di setiap titik selang mewakili fungsi itu pada suatu lingkungan titik tersebut. Fungsi elementer seperti eksponen, sinus, kosinus, dan rasional bersifat analitik di dalam daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keberadaan semua turunan, periksa sisa menuju nol, lalu simpulkan sifat analitiknya pada selang itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^x, sin x, dan cos x analitik pada seluruh garis real. Latihan: jelaskan mengapa 1/(1 − x) analitik pada |x| < 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke syarat analitik pada bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi istilah baku pada bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 fungsi yang sama dengan deret Taylor-nya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi analitik di seluruh garis real padahal ada titik singular.</p>

  </details>

  <details>
  <summary><h3>C. Bukti sisa menuju nol untuk fungsi dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa sisa menuju nol pada fungsi eksponen dan trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas turunan oleh M</li>
    <li>Faktorial mengalahkan pangkat</li>
    <li>Kesimpulan untuk semua x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi eksponen dan trigonometri, seluruh turunannya dibatasi oleh satu bilangan. Karena faktorial tumbuh lebih cepat daripada pangkat, batas sisanya menuju nol untuk setiap x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi turunannya, tulis batas sisanya, tunjukkan batas itu menuju nol, lalu simpulkan kesetaraannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sin x, turunannya dibatasi 1 sehingga batas sisa |x|^{n+1}/(n+1)! menuju nol. Latihan: tulis argumen serupa untuk cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai tangga pertumbuhan Buku 29 Bab 8 tanpa membuktikannya ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi bukti terpenting bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 syarat deret Taylor mewakili fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pangkat mengalahkan faktorial sehingga batas sisanya tidak menuju nol.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang deretnya tidak mewakili</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa ada fungsi dengan semua turunan di pusat tetapi deretnya tidak mewakili fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol di pusat</li>
    <li>Deret nol</li>
    <li>Fungsi bukan nol di luar pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat fungsi yang semua turunannya di pusat bernilai nol, sehingga deret Taylor-nya nol, padahal fungsinya tidak nol di titik lain. Kasus ini menunjukkan koefisien yang benar tidak cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa turunan di pusat, tulis deret yang muncul, lalu bandingkan nilainya dengan fungsi di titik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai nol di pusat namun positif di sekitarnya memiliki deret Taylor nol di pusat. Latihan: jelaskan mengapa kasus ini tidak melanggar ketunggalan koefisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun rumus fungsi rumit; contohnya dijelaskan secara deskriptif pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan Bab 10. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, catatan syarat sisa menuju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi dengan semua turunan memiliki deret yang mewakilinya.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan dengan benar pada soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kesimpulan kesetaraan dengan syarat yang tepat pada soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan sisa</li>
    <li>Penulisan selang</li>
    <li>Kesimpulan yang tidak melampaui bukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan kesetaraan ditulis bersama selang berlakunya dan alasan sisa menuju nol. Kesimpulan tanpa salah satu unsur itu dianggap belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sisa, tentukan selangnya, lalu tulis kesimpulan beserta alasan yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'e^x = ∑ x^k/k! untuk semua x karena batas sisanya menuju nol'. Latihan: tulis kesimpulan serupa untuk ln(1 + x) pada −1 < x ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap contoh; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke contoh fungsi tandingan Bab 10. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, teorema sisa menuju nol dan syarat representasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesetaraan tanpa menyebut alasan sisa menuju nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh Fungsi dengan Turunan Semua Orde Nol yang Bukan Nol</h2></summary>

<p><strong>Batas bab:</strong> Contoh disajikan secara deskriptif, bukan sebagai latihan menghitung turunan rumit. Tujuannya memahami mengapa syarat sisa menuju nol tidak boleh dilewati.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan contoh tandingan yang menunjukkan batas tegas antara koefisien Taylor dan kesetaraan fungsi dengan deretnya.</p>

  <details>
  <summary><h3>A. Bentuk fungsi tandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bentuk fungsi yang semua turunannya nol di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol di pusat</li>
    <li>Turunan nol semua orde</li>
    <li>Nilai positif di luar pusat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tandingan bernilai nol di pusat, dan semua turunannya di pusat juga nol karena faktor eksponensial menekan pertumbuhannya lebih cepat daripada pangkat mana pun. Di titik lain fungsinya positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai di pusat, periksa bentuk turunannya, lalu tunjukkan nilainya di titik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang menyerupai e^{−1/x²} untuk x ≠ 0 dan bernilai 0 di x = 0 memiliki semua turunan nol di pusat. Latihan: jelaskan mengapa nilainya positif di x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan turunan orde tinggi fungsi itu; hasilnya dinyatakan sebagai sifat yang sudah dikenal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan peringatan Bab 9 dan menjadi inti contoh tandingan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi yang semua turunannya nol di pusat berarti fungsi nol di mana-mana.</p>

  </details>

  <details>
  <summary><h3>B. Deret Taylor yang dihasilkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret Taylor fungsi tandingan dan membandingkannya dengan fungsi aslinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua koefisien nol</li>
    <li>Deret nol</li>
    <li>Fungsi tidak nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua turunan di pusat bernilai nol, deret Taylor fungsi tandingan seluruhnya nol. Deret itu sama dengan fungsi hanya di pusat, bukan di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis koefisiennya, susun deretnya, lalu bandingkan nilainya dengan fungsi di titik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deretnya 0 + 0x + 0x² + ... yang bernilai nol di setiap x, sedangkan fungsinya positif di x = 0,1. Latihan: bandingkan keduanya di x = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekonvergenan deret nol; deret nol konvergen ke nol di semua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi akibat langsung dari sifat turunannya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 catatan fungsi dengan deret Taylor nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deretnya mewakili fungsi karena deretnya konvergen.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa ketunggalan koefisien tidak dilanggar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa contoh tandingan tidak bertentangan dengan ketunggalan koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketunggalan berlaku bila deret ada</li>
    <li>Syarat representasi</li>
    <li>Dua hal berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan koefisien berlaku bila fungsi memang memiliki deret pangkat yang mewakilinya. Fungsi tandingan tidak memiliki representasi seperti itu di pusatnya, sehingga ketunggalan tidak berlaku di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pertanyaan keberadaan representasi dari pertanyaan ketunggalan koefisien, lalu simpulkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tandingan tidak memiliki deret pangkat yang mewakilinya di pusat, jadi ketunggalan tidak dibahas. Latihan: jelaskan bedanya dengan 1/(1 − x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketunggalan; bukti itu dirujuk pada Buku 31 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan mencegah kesalahpahaman teoretis. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, catatan keterbatasan representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketunggalan koefisien menjamin keberadaan representasi.</p>

  </details>

  <details>
  <summary><h3>D. Istilah analitik dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa fungsi tandingan tidak analitik di pusatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua turunan ada</li>
    <li>Analitik menuntut lebih</li>
    <li>Kesimpulan istilah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tandingan memiliki semua turunan di pusat, tetapi tidak analitik di sana karena deret Taylor-nya tidak mewakili fungsi pada lingkungan titik itu. Semua turunan ada tidak berarti analitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keberadaan turunan, periksa representasi deretnya, lalu simpulkan sifat analitiknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tandingan memiliki turunan semua orde namun tidak analitik di pusat. Latihan: bandingkan dengan e^x yang analitik di semua titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke definisi analitik kompleks; istilah dipakai dalam arti real.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi penegasan istilah Bab 9. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh fungsi yang tidak analitik di satu titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan semua turunan dengan sifat analitik.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran untuk pemakaian aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat praktis contoh tandingan pada pemakaian aproksimasi Taylor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan sisa tetap perlu</li>
    <li>Fungsi elementer aman</li>
    <li>Kewaspadaan pada fungsi khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh tandingan menunjukkan bahwa pemeriksaan sisa tidak boleh dilewati. Untuk fungsi elementer, sisa biasanya menuju nol, tetapi untuk fungsi yang didefinisikan khusus, hal itu harus diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jenis fungsinya, tentukan apakah sisa menuju nol, lalu gunakan aproksimasi hanya bila syaratnya jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aproksimasi e^x aman karena sisanya menuju nol, sedangkan fungsi tandingan tidak. Latihan: jelaskan langkah pemeriksaan yang diperlukan pada fungsi baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun daftar fungsi khusus; cukup satu contoh tandingan sebagai peringatan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke pemakaian deret untuk limit Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi Taylor pada fungsi tanpa memeriksa syarat representasinya.</p>

  </details>

  <details>
  <summary><h3>F. Fungsi tandingan yang bernilai nol di sekitar satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fungsi yang nol pada suatu selang tetap memiliki deret Taylor trivial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai nol pada selang</li>
    <li>Turunan semuanya nol</li>
    <li>Deret yang lenyap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang bernilai nol pada seluruh selang di sekitar satu titik memiliki semua turunan nol di titik itu, sehingga deret Taylor-nya lenyap. Deret itu benar di titik pusatnya, tetapi tidak mewakili fungsi di luar titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai fungsi pada selang, periksa turunannya di titik pusat, lalu bandingkan deret dengan fungsi di titik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai nol untuk x ≤ 0 dan e^{−1/x²} untuk x > 0 memiliki seluruh turunan nol di titik asal. Latihan: jelaskan mengapa deretnya tidak mewakili fungsi di x = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bentuk fungsi secara penuh; sifat nolnya dipakai sebagai penjelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menjadi contoh kedua fungsi tandingan. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 contoh tandingan pada representasi Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret Taylor selalu mewakili fungsi karena koefisiennya terdefinisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Menghitung Limit dan Pendekatan Nilai melalui Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Deret dipakai sampai orde yang menyingkap bentuk tak tentunya. Memotong terlalu awal menyisakan bentuk tak tentu, sedangkan memotong terlalu jauh menambah pekerjaan tanpa manfaat.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Taylor untuk menghitung limit bentuk tak tentu dan menaksir nilai, terutama ketika aturan L'Hôpital menuntut turunan berulang.</p>

  <details>
  <summary><h3>A. Prinsip memilih orde pada limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde ekspansi yang menyingkap bentuk tak tentu pada limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde terkecil yang muncul</li>
    <li>Penghapusan bentuk tak tentu</li>
    <li>Pemeriksaan sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi dipakai sampai orde pertama yang tidak saling menghapus pada pembilang dan penyebut. Orde itu adalah orde terendah yang masih tersisa setelah penyederhanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan setiap bagian sampai dua suku pertama yang tidak nol, sederhanakan, lalu hitung limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (e^x − 1 − x)/x² memberi (x²/2 + ...)/x² sehingga limitnya 1/2. Latihan: hitung (sin x − x)/x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi sisa besar; cukup dituliskan bahwa suku berikutnya menuju nol setelah dibagi pangkat yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret dasar Bab 3 dan menjadi prinsip utama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh limit dengan ekspansi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong ekspansi pada orde yang masih saling menghapus sehingga limitnya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>B. Limit dengan penyebut berpangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit yang penyebutnya berpangkat dengan ekspansi pembilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi pembilang</li>
    <li>Pembagian pangkat</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila penyebutnya berpangkat n, pembilang diekspansikan sampai orde n. Suku-suku berorde lebih rendah saling menghapus, dan limitnya ditentukan koefisien suku berorde n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan pembilang, buang suku yang menghapus, bagi dengan penyebutnya, lalu baca limitnya dari koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 − cos x)/x² memberi (x²/2 − ...)/x² sehingga limitnya 1/2. Latihan: hitung (1 − cos x)/x⁴ sampai dua suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan sisa; cukup ditandai suku yang dibuang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk latihan paling umum. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 pemakaian deret untuk limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan penyebut sebelum membuang suku yang menghapus.</p>

  </details>

  <details>
  <summary><h3>C. Limit dengan selisih dua ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani limit yang memuat selisih dua fungsi yang keduanya diekspansikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi kedua fungsi</li>
    <li>Pengurangan suku sejenis</li>
    <li>Orde tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada limit berbentuk selisih, kedua fungsi diekspansikan pada orde yang sama lalu dikurangkan. Suku yang sama hilang sehingga orde pertama yang tersisa menentukan hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan keduanya, kurangkan, tentukan orde yang tersisa, lalu hitung limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (e^x − e^{−x} − 2x)/x³ memberi (2x³/6 + ...)/x³ sehingga limitnya 1/3. Latihan: hitung (sin x − x + x³/6)/x⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ekspansi lebih dari lima suku; contoh dipilih agar ordenya terlihat cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk tersulit pada bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 limit lewat ekspansi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua ekspansi dengan orde berbeda sehingga selisihnya tidak seimbang.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dengan aturan L'Hôpital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan deret lebih hemat daripada aturan L'Hôpital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan berulang</li>
    <li>Ekspansi sekali jalan</li>
    <li>Pilihan cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan L'Hôpital menuntut turunan berulang yang dapat menjadi rumit, sedangkan ekspansi deret memberi hasil dalam satu langkah. Untuk fungsi dengan deret yang sudah dikenal, ekspansi biasanya lebih hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah deret fungsinya sudah dikenal, bila ya pakai ekspansi, bila tidak pertimbangkan L'Hôpital.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (tan x − x)/x³ lebih mudah dengan ekspansi tan x = x + x³/3 + ... yang memberi limit 1/3. Latihan: hitung (arctan x − x)/x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan pada kehematan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi pembanding cara. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh limit (e^x − 1)/x dan sejenisnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai L'Hôpital berulang pada bentuk yang ekspansinya sudah tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir nilai fungsi dari hasil limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ekspansi untuk menaksir nilai fungsi di sekitar titik limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi di sekitar titik</li>
    <li>Beberapa suku</li>
    <li>Perbandingan dengan nilai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi di sekitar titik juga memberi taksiran nilai di titik terdekat. Ketelitiannya meningkat dengan penambahan suku, dan deret yang dipakai sama dengan deret Taylor biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titiknya, ekspansikan di sekitar titik itu, jumlahkan beberapa suku, lalu bandingkan dengan nilai acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(0,2) ≈ 0,2 − 0,008/6 = 0,198667 dengan nilai acuan 0,198669. Latihan: taksir tan(0,1) dengan tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyertakan batas galat; batas galat sudah dibahas pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke deret komposisi Bab 12. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh limit dengan ekspansi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ekspansi yang pusatnya jauh dari titik yang ingin ditaksir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Deret Taylor Fungsi Komposisi</h2></summary>

<p><strong>Batas bab:</strong> Substitusi hanya sah bila nilai dalam fungsi berada di daerah kekonvergenan deret asalnya. Syarat ini yang paling sering terlewat pada penghitungan komposisi.</p>

<p><strong>Catatan:</strong> Bab ini memakai substitusi ke deret yang sudah dikenal untuk memperoleh deret fungsi komposisi tanpa menghitung turunan berulang.</p>

  <details>
  <summary><h3>A. Substitusi ke deret baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh deret fungsi komposisi dengan mensubstitusikan bentuk dalam ke deret baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret baku e^u</li>
    <li>Substitusi u = g(x)</li>
    <li>Penyesuaian pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila g(x) berada di daerah deret baku, deret komposisi diperoleh dengan mengganti variabel deret itu oleh g(x). Hasilnya deret dalam pangkat g(x) yang dapat disusun ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih deret baku, tentukan g(x), lakukan substitusi, susun ulang pangkatnya, lalu tentukan daerah berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{x²} = ∑ x^{2k}/k! yang berlaku untuk semua x. Latihan: tulis deret sin(x²) sampai tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas komposisi dua fungsi yang keduanya bukan fungsi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret dasar Bab 3 dan menjadi cara utama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh komposisi seperti e^{x²} dan sin(x²).</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan g(x) tanpa memeriksa apakah nilainya di dalam daerah deret asal.</p>

  </details>

  <details>
  <summary><h3>B. Daerah berlaku setelah komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah berlaku deret komposisi dari syarat deret asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat |g(x)| < R</li>
    <li>Ketaksamaan dalam x</li>
    <li>Penulisan selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah komposisi ditentukan oleh syarat nilai g(x) berada di dalam radius deret asal. Syarat itu diselesaikan menjadi ketaksamaan dalam x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat |g(x)| < R, selesaikan untuk x, lalu periksa titik batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1 + x²) berlaku untuk |x²| < 1 yaitu |x| < 1. Latihan: tentukan daerah untuk 1/(1 + x²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang syaratnya menghasilkan himpunan kosong; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan seluruh contoh. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret fungsi komposisi lewat substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin daerah deret asal tanpa menerjemahkannya ke x.</p>

  </details>

  <details>
  <summary><h3>C. Komposisi menghasilkan deret berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani komposisi yang hanya memunculkan pangkat kelipatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat kelipatan dua atau tiga</li>
    <li>Suku yang hilang</li>
    <li>Penulisan indeks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi dengan g(x) = x² hanya memunculkan pangkat genap, sehingga banyak suku deret hilang. Penulisan indeksnya harus disesuaikan agar tidak menuliskan suku yang sebenarnya nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan g(x), kumpulkan pangkat yang muncul, lalu tulis indeks yang sesuai untuk pangkat kelipatan itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos(x²) = 1 − x⁴/2 + x⁸/24 − ... hanya memuat pangkat kelipatan empat. Latihan: tulis tiga suku pertama sin(x³).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai komposisi dengan pangkat pecahan; contoh dibatasi pangkat bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal integrasi deret berlubang. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh komposisi dan pengaruhnya pada daerah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan suku yang sebenarnya nol karena pangkatnya tidak muncul.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dan turunan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil substitusi dengan hasil turunan berulang pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan komposisi</li>
    <li>Aturan rantai</li>
    <li>Kesamaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung deret komposisi lewat turunan berulang menuntut aturan rantai berlapis, sedangkan substitusi memberi hasil yang sama dengan jauh lebih sedikit langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua cara pada satu contoh, bandingkan hasilnya, lalu simpulkan kehematan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{2x} lewat substitusi memberi ∑ 2^k x^k/k!, sama dengan hasil turunan berulang. Latihan: bandingkan kedua cara untuk cos(2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan lengkap dengan aturan rantai; cukup dua orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan praktis pemakaian substitusi. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 substitusi pada deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan komposisi tanpa menerapkan aturan rantai pada faktor dalamnya.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun deret komposisi yang lebih rumit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret komposisi gabungan seperti e^{x} sin x lewat perkalian deret sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi dan perkalian</li>
    <li>Pengumpulan suku</li>
    <li>Pemeriksaan daerah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi gabungan dapat memerlukan substitusi lalu perkalian deret. Setiap langkah memperhatikan daerah berlakunya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan lebih dahulu, kalikan bila perlu, kumpulkan suku menurut pangkat, lalu tentukan daerah hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{x} sin x sampai orde tiga memberi x + x² + x³/3. Latihan: hitung cos x · sin x sampai orde lima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut orde lebih dari lima; contoh dipilih agar pengumpulannya masih ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke latihan pengembangan Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh komposisi seperti e^{x²} dan sin(x²).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan deret tanpa memeriksa daerah irisan keduanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Pengembangan Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap jawaban menuntut tiga unsur: deretnya, pusatnya, dan daerah berlakunya. Jawaban yang hanya menuliskan beberapa suku tanpa daerah dianggap belum lengkap.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan pengembangan deret dengan berbagai pusat dan bentuk fungsi, disertai pemeriksaan koefisien dan daerah berlaku.</p>

  <details>
  <summary><h3>A. Latihan fungsi elementer di pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi elementer di pusat nol dengan pola koefisien yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola turunan</li>
    <li>Tanda berganti</li>
    <li>Penggunaan deret baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi elementer di pusat nol paling cepat dikembangkan lewat deret baku atau substitusi sederhana. Pola turunan dipakai untuk memeriksa hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih deret baku atau substitusi, tulis beberapa suku, lalu periksa polanya dengan turunan di nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x} = 1 − x + x²/2 − x³/6 + ... . Latihan: kembangkan cos(3x) sampai tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus umum; empat suku pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dan Bab 12 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan pangkat saat melakukan substitusi berskala.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi di pusat selain nol beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi turunan di pusat</li>
    <li>Bentuk (x − a)^k</li>
    <li>Selang bergeser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat bukan nol, turunan dievaluasi di titik itu dan pangkatnya berbentuk (x − a). Daerah berlakunya ikut bergeser sesuai jarak ke titik singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung turunan di pusat, susun koefisiennya, tulis deret dengan (x − a), lalu tentukan selangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √x di pusat 4 memberi 2 + (x − 4)/4 − (x − 4)²/64 + ... untuk 0 < x < 8. Latihan: kembangkan ln x di pusat 1 sampai tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 soal latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pangkat x^k padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret binomial dan pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan fungsi berpangkat pecahan lewat deret binomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien binomial</li>
    <li>Syarat |x| < 1</li>
    <li>Beberapa suku pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi berpangkat pecahan dikembangkan dengan deret binomial setelah ditulis dalam bentuk (1 + u)^k dengan u kecil. Daerah berlakunya mengikuti |u| < 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk bakunya, tentukan k dan u, susun koefisiennya, lalu tulis daerah berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/√(1 + x) = 1 − x/2 + 3x²/8 − ... untuk |x| < 1. Latihan: kembangkan ∛(1 + x) sampai tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus koefisien umum; beberapa suku pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 soal latihan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret binomial tanpa menuliskan syarat |u| < 1.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memeriksa hasil dengan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa deret hasil pengembangan dengan membandingkan koefisien turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan di pusat</li>
    <li>Perbandingan koefisien</li>
    <li>Perbaikan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap deret hasil pengembangan dapat diperiksa dengan menghitung turunan fungsi di pusat dan membandingkannya dengan koefisien yang diperoleh. Cara ini menangkap kekeliruan tanda dan faktorial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua turunan di pusat, bandingkan dengan koefisien deret, lalu perbaiki bila ada ketidaksesuaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien x² pada deret √(1 + x) harus −1/8 sesuai f''(0) = −1/4. Latihan: periksa koefisien x³ pada deret yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh koefisien; dua koefisien pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi kebiasaan baik pada latihan. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal pengembangan bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa koefisien tanpa membagi turunan dengan faktorialnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jawaban pengembangan dengan tiga unsur lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret</li>
    <li>Pusat</li>
    <li>Daerah berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban lengkap memuat deret, pusat pengembangannya, dan daerah berlakunya. Ketiga unsur itu memungkinkan pembaca lain memakai hasilnya dengan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis deretnya, sebut pusatnya, tentukan daerahnya, lalu periksa kembali koefisien pertamanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'ln x = ∑ (−1)^{k+1}(x − 1)^k/k di pusat 1 untuk 0 < x ≤ 2'. Latihan: tulis jawaban lengkap untuk e^{2x}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke latihan galat Bab 14. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pengembangan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deret tanpa menyebut pusat sehingga bentuk pangkatnya tidak dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Perhitungan dan Pembatasan Galat</h2></summary>

<p><strong>Batas bab:</strong> Setiap latihan menuntut dua hasil: nilai aproksimasi dan batas galatnya. Nilai tanpa batas galat tidak dianggap jawaban lengkap.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang memadukan perhitungan aproksimasi dengan pembatasan galat lewat sisa Lagrange.</p>

  <details>
  <summary><h3>A. Latihan menghitung nilai dan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai aproksimasi beserta batas galatnya secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial yang dipakai</li>
    <li>Batas M</li>
    <li>Hasil dan batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan lengkap memuat polinomial T_n, titik yang dihampiri, nilai hasilnya, dan batas galat dari sisa Lagrange. Keempat unsur itu saling melengkapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan T_n, hitung nilainya, tentukan M pada selang, lalu hitung batas galatnya dan tulis hasil lengkapnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(0,5) ≈ 0,479427 dengan batas galat aman 0,00261 untuk n = 3. Latihan: hitung cos(0,5) dengan n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7 dan Bab 8 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai M di pusat saja sebagai batas, padahal batas harus berlaku di seluruh selang.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menentukan orde dari toleransi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde minimum yang memenuhi toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan galat</li>
    <li>Percobaan bertahap</li>
    <li>Orde minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde minimum ditentukan dengan menyusun ketaksamaan galat lalu mencoba nilai n secara bertahap. Orde pertama yang memenuhi toleransi adalah jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas galat sebagai fungsi n, uji n = 1, 2, 3, lalu hentikan pada n pertama yang memenuhi toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk e^{0,3} dengan toleransi 10⁻⁴ diperlukan n = 4 karena n = 3 masih memberi batas 0,000456. Latihan: tentukan n untuk cos 0,5 dengan toleransi 10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran asimtotik; percobaan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 soal taksiran galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada orde yang batasnya belum dihitung.</p>

  </details>

  <details>
  <summary><h3>C. Latihan batas galat pada pusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas galat pada pengembangan berpusat di titik selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke pusat</li>
    <li>Batas M pada selang</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pusat bukan nol, jarak yang dipakai adalah |x − a| dan M dicari pada selang antara a dan x. Kedua penyesuaian ini penting agar batasnya sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jarak ke pusat, tentukan M pada selang itu, lalu hitung batas galat dengan rumus sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,1) lewat pusat 1 dengan n = 3 memberi 0,09533 dengan batas galat di bawah 0,00003. Latihan: hitung batas untuk √1,2 lewat pusat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman sudah memenuhi tujuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 7 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal taksiran dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak |x| padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memilih antara dua aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua aproksimasi dan memilih yang lebih hemat untuk toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde yang diperlukan</li>
    <li>Banyak suku</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua aproksimasi dapat mencapai toleransi yang sama dengan orde berbeda. Aproksimasi yang memerlukan orde lebih rendah dipilih karena perhitungannya lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde minimum untuk kedua aproksimasi, bandingkan, lalu pilih yang lebih hemat beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghampiri e^{0,2} lewat deret langsung memerlukan n = 3, sedangkan lewat pengembangan (1 + u)^k bentuk lain dapat lebih ringkas. Latihan: bandingkan dua cara untuk sin 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi khusus; perbandingan dibatasi pada orde minimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan Bab 13 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih aproksimasi dengan suku awal terbesar tanpa memeriksa orde minimumnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis laporan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan perhitungan galat yang lengkap dan dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan batas M</li>
    <li>Kesimpulan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan galat memuat polinomial, titik, nilai, batas M beserta alasan pemilihannya, dan batas galat akhir. Struktur ini memudahkan pemeriksaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kelima unsur itu berurutan, lalu periksa apakah batas galatnya lebih besar daripada galat sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk sin(0,5) memuat T_3, M = 1, dan batas 0,00261. Latihan: susun laporan untuk cos 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke kesalahan umum Bab 15. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pembatasan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas galat tanpa menjelaskan asal nilai M.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Deret Taylor dan Penulisan Galat</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun agar pembaca dapat kembali ke sumbernya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada pengembangan deret Taylor dan penulisan batas galat.</p>

  <details>
  <summary><h3>A. Faktorial yang terlewat dan salah pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pembagi faktorial dan bentuk pangkat pada deret yang ditulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi k!</li>
    <li>Pangkat (x − a)^k</li>
    <li>Pemeriksaan koefisien pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kekeliruan tersering adalah melupakan pembagi faktorial dan menulis x^k padahal pusatnya bukan nol. Keduanya menghasilkan koefisien yang tampak wajar tetapi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa faktorial dan pangkatnya, lalu cocokkan koefisien pertama dengan nilai fungsi di pusat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penulisan sin x = x − x³ + ... salah karena kehilangan pembagi 6. Latihan: perbaiki penulisan deret cos x yang kehilangan pembagi 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh suku; dua suku pertama sudah menangkap banyak kekeliruan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 2 Subbab E dan menjadi peringatan pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, bagian kesalahan lazim pada ekspansi dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya suku pertama sehingga kesalahan pada suku berikutnya lolos.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat yang tidak sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesahihan batas M yang dipakai pada sisa Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>M di seluruh selang</li>
    <li>Arah ketaksamaan</li>
    <li>Pemeriksaan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat tidak sah bila M hanya diambil di pusat atau bila arah ketaksamaannya terbalik. Batas yang sah harus berlaku untuk setiap titik pada selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selangnya, cari batas M di seluruh selang, lalu periksa bahwa batasnya lebih besar dari galat sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai M = 1 untuk e^x pada [0;1] tidak sah karena e^1 melebihi 1. Latihan: tentukan M yang sah untuk selang itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; kesahihan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 7 Subbab C dan D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 catatan peringatan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai fungsi di pusat sebagai batas atas seluruh selang.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kesetaraan tanpa memeriksa sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penyimpulan kesetaraan yang melampaui bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sisa menuju nol</li>
    <li>Kesimpulan per selang</li>
    <li>Peringatan contoh tandingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan fungsi dan deret Taylor menuntut sisa menuju nol. Menyimpulkannya hanya dari kesamaan koefisien mengabaikan syarat itu dan dapat salah pada fungsi khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sisa menuju nol, tentukan selangnya, lalu tulis kesimpulan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpulkan e^x sama dengan deretnya di semua titik menuntut pemeriksaan batas sisa. Latihan: jelaskan mengapa contoh tandingan Bab 10 menjadi peringatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus lanjut di luar contoh tandingan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 9 Subbab A dan Bab 10 Subbab E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 peringatan pada penulisan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda sama dengan tanpa menyebut alasan sisa menuju nol.</p>

  </details>

  <details>
  <summary><h3>D. Salah menafsirkan suku pertama sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku pertama sisa dan arah galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku ke-(n+1)</li>
    <li>Tanda galat</li>
    <li>Pemotongan yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku pertama sisa adalah suku berorde n+1, bukan suku ke-n yang terakhir dijumlahkan. Arah galat mengikuti tanda suku itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai suku terakhir yang dijumlahkan, ambil suku berikutnya, lalu tentukan tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T_3 cos x memuat sampai suku berpangkat tiga yang koefisiennya nol, sehingga sisa pertamanya justru berorde empat, yaitu x⁴/24. Latihan: tentukan sisa pertama T_2 sin x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelidikan suku berkoefisien nol; cukup diperiksa orde berikutnya yang tidak nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 7 Subbab B dan Bab 8 Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, catatan kekeliruan mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil suku terakhir yang dijumlahkan sebagai batas galat.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada pemilihan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pemilihan pusat dan akibatnya pada banyaknya suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ke pusat</li>
    <li>Jumlah suku</li>
    <li>Perbaikan pilihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pusat yang jauh dari sasaran menuntut banyak suku untuk mencapai toleransi. Pemilihan pusat yang dekat biasanya menurunkan orde yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak sasaran ke pusat, taksir orde yang diperlukan, lalu pindahkan pusat bila ordenya terlalu tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghampiri ln(1,5) jauh lebih hemat dengan pusat 1 daripada pusat 0. Latihan: bandingkan orde untuk kedua pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 1 Subbab D dan Bab 8 Subbab C. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, bagian kesalahan lazim pada ekspansi dan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol untuk sasaran yang jauh lalu menambah orde berkali-kali.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan pada batas daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas daerah pengembangan sebelum memakai hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius dari singularitas</li>
    <li>Selang bergeser</li>
    <li>Pemeriksaan titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas daerah ditentukan oleh jarak ke singularitas dan bergeser bersama pusat. Memakai hasil di luar batas itu menghasilkan nilai yang menyimpang tanpa peringatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan singularitasnya, hitung jaraknya ke pusat, tulis selangnya, lalu periksa titik yang dipakai ada di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1 + x) tidak boleh dipakai di x = −1,5. Latihan: periksa keabsahan pemakaian di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan beberapa singularitas sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke peta keputusan Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 catatan peringatan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret di luar selang berlakunya lalu menyebut hasilnya sebagai nilai fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Peta Keputusan: Aproksimasi Linear, Pangkat, atau Taylor</h2></summary>

<p><strong>Batas bab:</strong> Peta ini bersifat praktis dan tidak menambah teorema. Setiap cabang merujuk pada bab tempat bentuk itu dibangun.</p>

<p><strong>Catatan:</strong> Bab ini menyusun peta pemilihan bentuk aproksimasi: linear untuk perkiraan cepat, deret pangkat baku untuk fungsi yang sudah dikenal, dan Taylor untuk pusat sembarang.</p>

  <details>
  <summary><h3>A. Kapan aproksimasi linear cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aproksimasi linear untuk perkiraan cepat dengan toleransi longgar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi longgar</li>
    <li>Titik sangat dekat pusat</li>
    <li>Biaya hitung rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi linear cukup bila titik sangat dekat pusat dan toleransi yang diminta longgar. Untuk tuntutan yang lebih ketat, orde harus dinaikkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jarak ke pusat dan toleransinya, bila keduanya longgar pakai linear, bila tidak naikkan orde.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √1,01 dengan linear memberi 1,005 dan galatnya 0,0000124. Latihan: periksa kecukupannya untuk toleransi 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan galat linear secara khusus; perbandingan dengan nilai acuan dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi cabang pertama peta. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, urutan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi linear untuk titik yang jauh dari pusat.</p>

  </details>

  <details>
  <summary><h3>B. Kapan deret baku dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret baku untuk fungsi yang sudah memiliki pengembangan terkenal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi elementer</li>
    <li>Pusat nol</li>
    <li>Suku sudah tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi elementer di pusat nol, deret baku lebih cepat dipakai daripada menurunkan ulang. Substitusi sederhana dapat memperluas pemakaiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali fungsinya, pilih deret bakunya, lakukan substitusi bila perlu, lalu tentukan daerah berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x²} memakai deret baku e^u dengan u = −x². Latihan: pilih deret baku untuk cos(2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret baku yang tidak dibahas pada bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum Bab 3 sampai Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 pemilihan bentuk aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan ulang fungsi elementer padahal deret bakunya sudah tersedia.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Taylor pada pusat sembarang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi yang menuntut pengembangan pada pusat selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sasaran jauh dari nol</li>
    <li>Fungsi rasional berpusat a</li>
    <li>Tuntutan ketelitian tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengembangan pada pusat sembarang diperlukan bila sasaran jauh dari nol atau bila fungsinya memiliki singularitas dekat sasaran. Pusat dipilih dekat sasaran agar orde tetap rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jarak sasaran ke nol, tentukan pusat yang dekat, lalu kembangkan di pusat itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghampiri ln(1,5) lebih hemat dengan pusat 1 daripada pusat 0. Latihan: pilih pusat untuk menghampiri √4,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat secara optimasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan merangkum Bab 6. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh pemilihan bentuk aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa pusat nol untuk sasaran yang jauh sehingga orde melonjak.</p>

  </details>

  <details>
  <summary><h3>D. Kapan pendekatan numerik lain lebih tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kasus yang lebih baik diselesaikan dengan metode numerik lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tanpa deret mudah</li>
    <li>Tuntutan galat mesin</li>
    <li>Peralihan ke Buku 33</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila fungsi tidak memiliki deret yang mudah atau tuntutan ketelitiannya mendekati batas mesin, metode numerik khusus lebih tepat. Pembahasannya ada pada Buku 33.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketersediaan deret dan tuntutan ketelitiannya, bila tidak memadai beralih ke metode numerik Buku 33.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyelesaian persamaan yang tidak memiliki bentuk tertutup lebih tepat ditangani metode numerik. Latihan: tentukan cara untuk menyelesaikan x = cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas algoritme numerik; hanya arah peralihan yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi batas buku ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 ringkasan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan ekspansi Taylor pada masalah yang bukan masalah aproksimasi fungsi.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun peta pemilihan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan pemilihan aproksimasi yang dapat dipakai ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan bentuk dan syarat</li>
    <li>Alasan pemilihan</li>
    <li>Pembaruan catatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan pemilihan memuat bentuk aproksimasi, syarat pemakaiannya, dan alasan pemilihannya. Catatan diperbarui setiap kali menemukan bentuk baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bentuk, syarat, dan alasan, lalu tambahkan baris baru saat menemukan kasus yang belum tercatat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan memuat baris 'sasaran jauh → Taylor di pusat dekat'. Latihan: tambahkan tiga baris dari soal yang sudah dikerjakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format catatan; kelengkapan isinya yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke tinjauan terpadu Bab 17. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, urutan pemilihan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat bentuk tanpa mencatat syaratnya sehingga catatan menyesatkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tinjauan Terpadu Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar dapat ditelusuri kembali.</p>

<p><strong>Catatan:</strong> Bab ini menyusun seluruh isi Buku 32 menjadi satu peta: koefisien, daerah berlaku, batas galat, dan syarat kesetaraan.</p>

  <details>
  <summary><h3>A. Peta koefisien dan pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan pusat pengembangan dengan bentuk koefisien dan pangkatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat a</li>
    <li>Koefisien dari turunan</li>
    <li>Pangkat (x − a)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ditentukan oleh turunan di pusat, sedangkan pangkat ditentukan oleh pusatnya. Kedua unsur ini harus selalu ditulis bersama agar deretnya sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pusat, hitung koefisien, lalu tulis deret beserta pangkat yang sesuai pusat itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat 1 pada ln x memberi koefisien (−1)^{k+1}/k dengan pangkat (x − 1). Latihan: susun peta untuk √x di pusat 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang contoh perhitungan; peta kaitannya yang ditampilkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 dan Bab 6 dalam bentuk peta. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, ringkasan rumus dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan koefisien yang benar dengan pangkat yang salah pusatnya.</p>

  </details>

  <details>
  <summary><h3>B. Peta deret dasar dan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan deret dasar dengan operasi yang menghasilkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>e^x dan turunannya</li>
    <li>sin dan cos</li>
    <li>Logaritma dan binomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dasar saling terhubung lewat turunan dan integrasi: sinus dan kosinus saling bertukar, logaritma diperoleh dari integrasi geometri, dan binomial mencakup akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun deret dasar dalam satu tabel, lalu tandai operasi yang menghubungkan pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan deret sinus memberi deret kosinus. Latihan: tandai hubungan antara e^x dan dirinya sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah deret fungsi khusus di luar yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 sampai Bab 5 dalam bentuk peta. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 ringkasan deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan deret dasar tanpa memeriksa kesesuaian daerah berlakunya.</p>

  </details>

  <details>
  <summary><h3>C. Peta daerah berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah berlaku setiap deret dari bentuk fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius dari singularitas</li>
    <li>Batas logaritma</li>
    <li>Batas binomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah berlaku bergantung pada titik singular fungsi dan bergeser bersama pusatnya. Deret eksponen dan trigonometri berlaku di seluruh garis real, sedangkan logaritma dan binomial beradius satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan singularitasnya, hitung jaraknya ke pusat, lalu tulis daerah berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret ln(1 + x) berlaku untuk −1 < x ≤ 1. Latihan: tentukan daerah untuk (1 + x)^{1/2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memeriksa ujung setiap selang; contoh dipilih agar batasnya jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 Subbab B dan Bab 5 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 ikhtisar deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin daerah deret berpusat nol pada pengembangan berpusat lain.</p>

  </details>

  <details>
  <summary><h3>D. Peta batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk batas galat yang sesuai dengan jenis deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa Lagrange</li>
    <li>Batas deret berganti</li>
    <li>Batas geometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa Lagrange berlaku umum tetapi menuntut batas turunan M. Untuk deret berganti tanda dan geometri, batas yang lebih sederhana sudah tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali jenis deretnya, pilih bentuk batas yang paling sederhana, lalu hitung batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk deret berganti tanda, batas galat adalah suku pertama yang dibuang. Latihan: pilih batas untuk deret e^{−x} dengan x positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan ketatnya batas; pemilihan bentuk yang sesuai menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7, Bab 8, dan Buku 30 Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, ikhtisar sifat utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sisa Lagrange pada deret berganti tanda padahal batasnya sudah tersedia lebih sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Ujian mandiri atas deret Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang penguasaannya lewat empat pertanyaan baku pada satu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan koefisien</li>
    <li>Pertanyaan daerah</li>
    <li>Pertanyaan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan deret Taylor terbaca dari empat jawaban: koefisiennya, deretnya, daerah berlakunya, dan batas galat aproksimasinya. Keempat jawaban itu saling melengkapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil satu fungsi, jawab keempat pertanyaan itu, lalu nilai kelengkapan alasan setiap jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = cos x jawabannya 1 − x²/2 + x⁴/24, berlaku di semua x, dengan batas galat x⁶/720. Latihan: lakukan untuk f(x) = ln(1 + x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi kunci jawaban; penilaian lewat kelengkapan alasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke aplikasi numerik Bab 18. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, ringkasan rumus dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab deret dengan benar tetapi tidak dapat menyebut batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi: Menghitung Nilai Numerik dari Deret Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap perhitungan dituntut menyertakan jaminan ketelitian. Nilai tanpa jaminan dianggap belum menjawab pertanyaan ketelitian.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret Taylor untuk menghitung nilai fungsi sampai ketelitian yang dijamin, lengkap dengan pemilihan pusat dan orde.</p>

  <details>
  <summary><h3>A. Menghitung nilai dengan pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai fungsi di dekat nol dengan deret pusat nol dan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Orde minimum</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sasaran dekat nol, deret pusat nol sudah memadai. Orde minimum ditentukan dari toleransi, dan batas galat dihitung dengan sisa Lagrange.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orde dari toleransi, hitung T_n pada titiknya, lalu tulis hasil beserta batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{0,1} ≈ 1,105167 dengan n = 3 memberi batas galat 0,0000046. Latihan: hitung sin 0,2 dengan jaminan 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan aplikasi nilai Bab 11 dan menjadi langkah pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh perhitungan nilai dengan jaminan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai tanpa memeriksa orde yang diperlukan.</p>

  </details>

  <details>
  <summary><h3>B. Memindahkan pusat untuk sasaran jauh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pusat yang lebih dekat agar orde yang diperlukan turun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat dekat sasaran</li>
    <li>Penurunan orde</li>
    <li>Perbandingan banyak suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran yang jauh dari nol menuntut orde tinggi bila pusatnya nol. Memindahkan pusat ke titik yang dekat dengan sasaran menurunkan orde secara nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde untuk pusat nol, hitung orde untuk pusat dekat, bandingkan, lalu pilih yang lebih hemat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,5) memerlukan orde jauh lebih tinggi di pusat 0 daripada di pusat 1. Latihan: bandingkan orde untuk √4,5 di pusat 4 dan pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan pusat secara optimasi; dua kandidat dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai pemilihan pusat Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 penerapan taksiran galat pada nilai numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol lalu menambah orde berkali-kali.</p>

  </details>

  <details>
  <summary><h3>C. Menjamin angka yang dapat dipercaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak angka yang dapat dipercaya dari batas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat</li>
    <li>Angka pertama yang tidak dijamin</li>
    <li>Pembulatan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak angka yang dapat dipercaya ditentukan oleh besarnya batas galat. Angka pertama yang posisinya lebih kecil daripada batas galat tidak dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas galat, bandingkan dengan posisi angka desimal, lalu tulis hasil sampai angka yang dijamin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 1,105167 dengan batas 0,0000046 dapat dipercaya sampai empat angka desimal. Latihan: tentukan angka yang dijamin untuk batas 0,002.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan formal; posisi angka terhadap batas yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti jaminan ketelitian. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh penghitungan sinus dan eksponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan semua angka hasil hitung tanpa memeriksa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung nilai trigonometri dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sinus, kosinus, dan logaritma lewat deret dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret sinus dan kosinus</li>
    <li>Deret logaritma</li>
    <li>Satuan radian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai trigonometri dihitung dengan deret pusat nol dalam satuan radian. Nilai logaritma memakai deret ln(1 + x) dengan sasaran ditulis sebagai 1 + x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sasarannya dalam bentuk deret yang sesuai, tentukan orde, hitung, lalu sertakan batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos 0,3 ≈ 0,9553375 dengan n = 4 dan batas galat 0,0000011. Latihan: hitung ln 1,25 dengan n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan derajat; seluruh nilai dinyatakan dalam radian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum deret dasar Bab 3 dan Bab 4. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 perhitungan nilai dan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai derajat tanpa mengonversi ke radian.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan perhitungan numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan perhitungan numerik yang lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi dan titik</li>
    <li>Pusat dan orde</li>
    <li>Hasil dan jaminan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perhitungan memuat fungsi, titik sasaran, pusat, orde, hasil, dan jaminan ketelitian. Struktur itu memudahkan pemeriksaan dan pemakaian ulang hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kelima unsur itu berurutan, lalu periksa bahwa jaminan ketelitiannya konsisten dengan batas galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk e^{0,1} memuat pusat 0, n = 3, hasil 1,105167, jaminan empat angka. Latihan: susun laporan untuk sin 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke latihan lintas topik Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh perhitungan nilai dengan jaminan ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa menyebut orde dan jaminan ketelitiannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Aproksimasi Fungsi dan Sisa Taylor</h2></summary>

<p><strong>Batas bab:</strong> Setiap latihan menuntut lebih dari satu keterampilan, dan jawabannya dinilai lengkap hanya bila menyertakan batas galatnya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang memadukan pengembangan deret, perhitungan nilai, dan pembatasan sisa dalam satu soal.</p>

  <details>
  <summary><h3>A. Latihan aproksimasi dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan aproksimasi lengkap dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde dari toleransi</li>
    <li>Nilai aproksimasi</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi dianggap selesai bila orde dipilih dari toleransi, nilainya dihitung, dan batas galatnya dituliskan. Ketiga langkah itu saling bergantung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orde, hitung nilai, hitung batas galat, lalu periksa bahwa batasnya di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √1,02 dengan toleransi 10⁻⁵ memerlukan n = 2 dan memberi 1,00995. Latihan: kerjakan untuk √1,05 dengan toleransi 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan Bab 18 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih orde dari kebiasaan, bukan dari toleransi yang diminta.</p>

  </details>

  <details>
  <summary><h3>B. Latihan limit lewat ekspansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan limit bentuk tak tentu dengan ekspansi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan orde</li>
    <li>Penghapusan suku</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit bentuk tak tentu diselesaikan dengan ekspansi sampai orde yang menyingkap bentuknya. Orde yang terlalu rendah menyisakan bentuk tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan sampai dua suku tak nol pertama, sederhanakan, lalu hitung limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 − cos x)/x² memberi 1/2 lewat ekspansi. Latihan: hitung (x − sin x)/x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak melarang L'Hôpital; keduanya sah dan pemilihan didasarkan kehematan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 11 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 soal aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada orde yang masih saling menghapus.</p>

  </details>

  <details>
  <summary><h3>C. Latihan integral lewat deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral tentu lewat deret beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret integran</li>
    <li>Integrasi suku demi suku</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu dari integran tanpa antiturunan elementer dihitung lewat deret, lalu batas galatnya diambil dari suku pertama yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun deret integrannya, integrasikan suku demi suku, hitung beberapa suku, lalu tentukan batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1/2 e^{−x²} dx ≈ 0,46127 dengan batas galat 0,00001. Latihan: hitung integral yang sama dengan empat suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Buku 31 Bab 18 dan Bab 8 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal aplikasi bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil integral tanpa batas galatnya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan dua pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan perhitungan dengan dua pusat berbeda dan memilih yang lebih hemat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde tiap pusat</li>
    <li>Banyak suku</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pusat dapat memberi ketelitian sama dengan orde berbeda. Perbandingan orde minimum menjadi dasar pemilihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde minimum untuk kedua pusat, bandingkan, lalu pilih yang lebih hemat beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,5) lewat pusat 1 memerlukan orde jauh lebih rendah daripada lewat pusat 0. Latihan: bandingkan untuk √4,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 16 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah suku tanpa memperhatikan jarak sasaran ke pusat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jawaban aplikasi lengkap dengan semua unsur penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret dan pusat</li>
    <li>Nilai hasil</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban aplikasi lengkap memuat deret yang dipakai, pusatnya, nilai hasilnya, dan batas galatnya. Tanpa salah satu unsur, jawaban belum dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keempat unsur itu, lalu periksa kewajaran hasilnya dengan satu nilai acuan bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '√1,02 ≈ 1 + 0,01 − 0,00005 = 1,00995 dengan batas 10⁻⁵ di pusat 0'. Latihan: tulis jawaban lengkap untuk e^{0,2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai hasil tanpa menyebut deret dan pusat yang dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Memilih Orde Aproksimasi untuk Suatu Masalah</h2></summary>

<p><strong>Batas bab:</strong> Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; yang disediakan adalah langkah kerja dan pemeriksaan.</p>

<p><strong>Catatan:</strong> Bab ini menutup Buku 32 dengan lima kasus pemilihan orde aproksimasi, masing-masing dengan tuntutan ketelitian dan batasan perhitungan yang berbeda.</p>

  <details>
  <summary><h3>A. Kasus nilai fungsi di titik dekat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde untuk menghampiri nilai fungsi di dekat nol dengan toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat nol</li>
    <li>Orde minimum</li>
    <li>Jaminan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sasaran dekat nol, pusat nol sudah memadai dan orde minimum ditentukan dari toleransi. Kasus ini menjadi acuan sebelum kasus yang lebih rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan toleransi, tentukan orde dari batas galat, hitung nilainya, lalu tulis jaminan ketelitiannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{0,15} dengan toleransi 10⁻⁴ memerlukan n = 3 dan memberi 1,161813. Latihan: kerjakan untuk sin 0,25 dengan toleransi 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; batas aman dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 8 dan Bab 18 dalam satu kasus. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, studi kasus pemilihan orde dan pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih orde dari kebiasaan tanpa menghitung batas galatnya.</p>

  </details>

  <details>
  <summary><h3>B. Kasus nilai fungsi jauh dari pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan pusat agar orde yang diperlukan tetap rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan pusat</li>
    <li>Orde tiap pusat</li>
    <li>Perbandingan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran jauh dari nol menuntut pusat yang lebih dekat agar orde tetap rendah. Pusat dipilih di titik yang turunannya mudah dihitung dan dekat dengan sasaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde untuk pusat nol, hitung orde untuk pusat dekat, bandingkan, lalu pilih yang paling hemat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ln(1,4) lewat pusat 1 cukup akurat dengan n = 5, sedangkan lewat pusat 0 memerlukan puluhan suku. Latihan: bandingkan untuk √3,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang dioptimalkan secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 6 dan Bab 8 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 soal pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan pusat nol lalu menambah orde sampai batas perhitungan.</p>

  </details>

  <details>
  <summary><h3>C. Kasus tuntutan ketelitian tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang perhitungan untuk tuntutan ketelitian yang tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde besar</li>
    <li>Batas galat kecil</li>
    <li>Pemeriksaan angka mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tuntutan ketelitian tinggi, orde harus besar dan hasilnya harus diperiksa terhadap ketelitian angka mesin. Melewati batas itu membuat penambahan suku tidak lagi menambah ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan orde dari toleransi, hitung batasnya, lalu bandingkan dengan ketelitian angka yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuntut galat 10⁻⁸ pada e^{0,5} memerlukan n = 8 dengan batas 8,9·10⁻⁹. Latihan: tentukan orde untuk cos 0,5 dengan toleransi 10⁻¹².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pembulatan mesin secara rinci; hal itu menjadi isi Buku 33 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 8 dan pembacaan hasil Bab 18. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal bertingkat pemilihan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah suku terus tanpa memeriksa apakah angka mesin masih menampungnya.</p>

  </details>

  <details>
  <summary><h3>D. Kasus aproksimasi untuk limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orde ekspansi yang tepat pada masalah limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk</li>
    <li>Orde penyingkap</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah limit, orde dipilih agar bentuk tak tentunya hilang. Orde yang lebih tinggi hanya menambah pekerjaan tanpa mengubah hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuknya, ekspansikan sampai dua suku tak nol, sederhanakan, lalu hitung limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (tan x − x)/x³ memerlukan ekspansi sampai orde tiga dan memberi 1/3. Latihan: hitung (x − arctan x)/x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ekspansi lebih dari lima suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 11 dan Bab 12 dalam satu kasus. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 soal pemilihan orde.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai orde yang terlalu rendah sehingga bentuk tak tentunya tetap ada.</p>

  </details>

  <details>
  <summary><h3>E. Kasus perhitungan integral dengan jaminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral numerik lewat deret dengan jaminan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret integran</li>
    <li>Integrasi suku demi suku</li>
    <li>Batas galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral numerik lewat deret menuntut pemilihan banyak suku agar batas galatnya di bawah toleransi. Batas galat diambil dari suku pertama yang dibuang setelah integrasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun deret integrannya, integrasikan, tentukan banyak suku, lalu tulis hasil beserta jaminannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 e^{−x²} dx dengan empat suku memberi 0,7429 dengan galat di bawah 0,005. Latihan: tentukan banyak suku untuk galat di bawah 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan antiturunan umum; bentuk deret dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Buku 31 Bab 18 dan Bab 8 dalam satu kasus. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, studi kasus pemilihan orde dan pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku tanpa memeriksa besar suku pertama yang dibuang.</p>

  </details>

  <details>
  <summary><h3>F. Kasus menulis laporan pemilihan orde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan pemilihan orde yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan pemilihan orde</li>
    <li>Jaminan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pemilihan orde memuat masalahnya, pusat yang dipilih, orde dengan alasannya, hasil, dan jaminan ketelitiannya. Struktur ini membuat keputusan dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis masalah, pusat, orde beserta alasannya, hasil, dan jaminan, lalu periksa kelengkapan unsurnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk e^{0,15} memuat pusat 0, n = 3, hasil 1,161813, jaminan empat angka. Latihan: susun laporan untuk kasus Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 16 dan Bab 18 serta menutup Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 soal pemilihan orde aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan orde tanpa menjelaskan dasar pemilihannya.</p>

  </details>

</details>
