<h1>Analisis Real untuk Kalkulus</h1>

<p><strong>Catatan:</strong> Batas: landasan analisis real yang dipakai kalkulus - limit epsilon-delta, kekontinuan, integral Riemann, dan konvergensi; aksioma lapangan abstrak menjadi milik Aljabar rumpun 04 dan analisis fungsi kompleks menjadi milik Aljabar Buku 10.</p>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membangun landasan formal bagi kalkulus. Rangkaiannya meliputi konstruksi bilangan real lewat potongan Dedekind, kerapatan rasional dan sifat Archimedes, logika epsilon-delta, supremum dan selang bersarang, teorema kekontinuan, aturan mengerut, akar polinomial, teorema limit, turunan, teorema nilai rata-rata, kekonvergenan seragam, deret bilangan, deret fungsi, integrabilitas Riemann, teorema dasar kalkulus, kesalahan penulisan bukti, empat bab latihan pembuktian, tinjauan rantai teorema, peta kepemilikan, jembatan intuisi, serta studi kasus rantai bukti lengkap.</p>

<details>
<summary><h2>Bab 1: Konstruksi Bilangan Real (Potongan Dedekind) dan Aksioma Kelengkapan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan tidak membandingkan konstruksi lain seperti barisan Cauchy; pemilihan konstruksi dilakukan sekali dan tidak diulang pada bab berikutnya.</p>

<p><strong>Catatan:</strong> Bab ini memilih satu konstruksi bilangan real, yaitu potongan Dedekind, lalu menegaskan aksioma kelengkapan beserta konsekuensinya sebagai akar keabsahan semua bukti berikutnya.</p>

  <details>
  <summary><h3>A. Mengapa bilangan real perlu dikonstruksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan bilangan real perlu dikonstruksi dari bilangan rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasional tidak lengkap</li>
    <li>Contoh akar dua</li>
    <li>Kebutuhan supremum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan rasional memiliki lubang: himpunan bilangan rasional yang kuadratnya kurang dari dua tidak memiliki batas atas terkecil di dalam rasional. Konstruksi bilangan real menutup lubang itu sehingga setiap himpunan terbatas atas memiliki supremum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan satu lubang pada rasional, hubungkan dengan kebutuhan supremum.</li>
    <li>Nyatakan perlunya konstruksi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan rasional dengan kuadrat kurang dari dua tidak memiliki batas atas terkecil di dalam rasional. Latihan: tunjukkan lubang serupa untuk himpunan rasional yang kuadratnya kurang dari tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang sifat lapangan bilangan rasional secara rinci; sifat itu dianggap sudah dikenal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka buku dan menjadi alasan bagi seluruh rangkaian bukti. Sumber: MIT OpenCourseWare 18.100A, *Notes: Construction of the Reals*, potongan Dedekind.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan real sudah ada tanpa penjelasan sehingga kelengkapan dipakai tanpa dasar.</p>

  </details>

  <details>
  <summary><h3>B. Potongan Dedekind sebagai definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi potongan Dedekind dan memberi contohnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan ke bawah</li>
    <li>Tanpa unsur terbesar</li>
    <li>Bilangan real sebagai potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Potongan Dedekind adalah himpunan bagian bilangan rasional yang tertutup ke bawah, tidak kosong, bukan seluruh rasional, dan tidak memiliki unsur terbesar. Setiap potongan itu kemudian disebut satu bilangan real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa keempat syaratnya pada satu himpunan.</li>
    <li>Tentukan apakah himpunan itu potongan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan rasional yang kurang dari nol merupakan potongan, sedangkan himpunan rasional yang kurang dari atau sama dengan nol bukan potongan karena memiliki unsur terbesar. Latihan: periksa himpunan rasional yang kuadratnya kurang dari dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penjumlahan dan perkalian potongan secara rinci; definisi dan contohnya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi definisi pokok bab. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.1 potongan Dedekind dan kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ketaksamaan tegas tanpa memeriksa syarat tanpa unsur terbesar sehingga himpunannya bukan potongan.</p>

  </details>

  <details>
  <summary><h3>C. Urutan dan operasi pada potongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana urutan dan operasi didefinisikan pada potongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan himpunan bagian</li>
    <li>Penjumlahan potongan</li>
    <li>Perkalian potongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan didefinisikan melalui himpunan bagian, sedangkan penjumlahan didefinisikan dengan menjumlahkan anggotanya. Perkalian menuntut penanganan tanda karena potongan dapat bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan urutannya lewat relasi himpunan bagian, susun operasinya.</li>
    <li>Periksa bahwa hasilnya tetap potongan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan yang menyatakan nol ditambah potongan apa pun menghasilkan potongan itu sendiri. Latihan: periksa apakah hasil penjumlahan dua potongan tetap tertutup ke bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat lapangan secara lengkap; contoh pemeriksaan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi pelengkap konstruksi. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §1.1 aksioma kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan perkalian dengan mengalikan batas atasnya sehingga tandanya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Aksioma kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan aksioma kelengkapan dan menjelaskan isinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas</li>
    <li>Batas atas terkecil</li>
    <li>Keberadaan supremum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma kelengkapan menyatakan bahwa setiap himpunan bilangan real tak kosong yang terbatas atas memiliki batas atas terkecil di dalam bilangan real. Aksioma itu yang membedakan bilangan real dari bilangan rasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil himpunan terbatas atas, tuntut adanya supremum.</li>
    <li>Hubungkan dengan sifat yang gagal pada rasional.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan bilangan real yang kurang dari akar dua memiliki supremum akar dua itu sendiri. Latihan: tentukan supremum himpunan bilangan real yang kurang dari lima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bahwa konstruksi potongan memenuhi aksioma itu secara panjang; hasilnya diterima.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi puncak bab. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan aksioma bilangan real.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut batas atas sebagai supremum tanpa memeriksa bahwa nilainya paling kecil.</p>

  </details>

  <details>
  <summary><h3>E. Konsekuensi langsung kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan konsekuensi langsung aksioma kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat Archimedes</li>
    <li>Kerapatan rasional</li>
    <li>Akar bilangan positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari kelengkapan mengalir sifat Archimedes, kerapatan bilangan rasional, dan keberadaan akar kuadrat setiap bilangan positif. Ketiga konsekuensi itu dipakai pada bab-bab berikutnya tanpa dibangun ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Turunkan satu konsekuensi sebagai contoh.</li>
    <li>Catat keduanya yang lain beserta tempat pemakaiannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keberadaan akar dua dibuktikan dari kelengkapan, bukan diandaikan. Latihan: sebutkan tempat sifat Archimedes dipakai pada Bab 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketiga konsekuensi secara rinci; salah satunya diturunkan sebagai contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menyambung ke kerapatan Bab 2. Sumber: MIT OpenCourseWare 18.100A, *Notes: Construction of the Reals*, potongan Dedekind.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kerapatan rasional sebagai aksioma padahal ia konsekuensi yang perlu bukti.</p>

  </details>

  <details>
  <summary><h3>F. Menghindari pembuktian melingkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara menghindari pembuktian melingkar pada landasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan ketergantungan</li>
    <li>Daftar yang sudah dibuktikan</li>
    <li>Rujukan yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian melingkar terjadi bila suatu sifat dipakai untuk membuktikan sifat lain yang menjadi dasarnya. Pencegahan dilakukan dengan mencatat urutan ketergantungan dan hanya merujuk hasil yang sudah dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar hasil yang sudah terbukti, periksa rujukan tiap langkah.</li>
    <li>Susun urutan yang tidak melingkar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai teorema nilai antara untuk membuktikan kelengkapan merupakan pembuktian melingkar. Latihan: periksa apakah bukti keberadaan akar dua pada Subbab E melingkar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas logika formal secara rinci; pencatatan ketergantungan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menjadi kendali mutu landasan. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.1 potongan Dedekind dan kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Merujuk sifat kerapatan untuk membuktikan kelengkapan yang justru menjadi dasarnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kerapatan Bilangan Rasional dan Aksioma Archimedes</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada bukti kedua hasil itu beserta pemakaiannya. Sifat kelengkapan dipakai sebagai dasar dan tidak dibangun ulang.</p>

<p><strong>Catatan:</strong> Bab ini membuktikan kerapatan bilangan rasional pada bilangan real dan menurunkan sifat Archimedes beserta akibatnya, lalu memakai keduanya sebagai bahan bukti sepanjang buku.</p>

  <details>
  <summary><h3>A. Sifat Archimedes dan artinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan sifat Archimedes dan menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan asli melebihi bilangan real</li>
    <li>Tanpa tak hingga aktual</li>
    <li>Akibat pada hampiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Archimedes menyatakan bahwa untuk setiap bilangan real ada bilangan asli yang lebih besar. Sifat itu menjamin tidak ada bilangan real yang lebih besar daripada semua bilangan asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu bilangan real, tunjukkan adanya bilangan asli yang melebihinya.</li>
    <li>Jelaskan akibatnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bilangan real 1000 ada bilangan asli 1001 yang lebih besar. Latihan: tunjukkan bilangan asli yang melebihi sejuta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan hiperreal; sistem bilangan real yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kelengkapan Bab 1 dan menjadi sifat pertama bab ini. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §1.4 sifat Archimedes dan kerapatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya bilangan real terbesar, padahal sifat Archimedes melarangnya.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan sifat Archimedes dari kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sifat Archimedes dari aksioma kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti tak langsung</li>
    <li>Supremum</li>
    <li>Pertentangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan dilakukan dengan mengandaikan adanya bilangan real yang melebihi semua bilangan asli, lalu memakai supremum himpunan bilangan asli untuk memperoleh pertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan kebalikannya, ambil supremumnya, turunkan pertentangan.</li>
    <li>Simpulkan sifat Archimedes.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: andaikan bilangan real x melebihi semua bilangan asli, maka x dikurangi satu masih batas atas yang lebih kecil. Latihan: susun pertentangan serupa untuk himpunan bilangan asli itu sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti langsung tanpa supremum; bukti tak langsung dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan kelengkapan Bab 1. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.4 kerapatan rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandaikan supremum himpunan bilangan asli tercapai sebagai maksimum sehingga pertentangannya tidak muncul.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan kerapatan bilangan rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa bilangan rasional kerap di antara dua bilangan real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua bilangan real</li>
    <li>Rasional di antaranya</li>
    <li>Pemakaian Archimedes</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian kerapatan memakai sifat Archimedes untuk memilih penyebut yang cukup besar, lalu memilih pembilang terkecil yang menempatkan pecahannya di antara kedua bilangan real itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil dua bilangan real berjarak positif, pilih penyebut dengan Archimedes, tentukan pembilangnya.</li>
    <li>Periksa ketaksamaannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di antara 1,4142 dan 1,4143 terdapat pecahan dengan penyebut besar seperti 141425/100000 = 1,41425. Latihan: cari satu rasional di antara 2 dan 2,001.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerapatan bilangan irasional; kerapatan rasional yang dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab. Sumber: MIT OpenCourseWare 18.100A, *Notes: Density of the Rationals*, pembuktian kerapatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penyebut tanpa memakai Archimedes sehingga keberadaannya tidak terjamin.</p>

  </details>

  <details>
  <summary><h3>D. Akibat kerapatan bagi hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat kerapatan bagi hampiran dengan bilangan rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran sebarang</li>
    <li>Galat sekecil apa pun</li>
    <li>Pemakaian pada hitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan menjamin bahwa setiap bilangan real dapat dihampiri bilangan rasional dengan galat sekecil apa pun. Jaminan itu menjadi dasar penulisan desimal dan perhitungan numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu bilangan real dan satu toleransi, gunakan kerapatan untuk memilih rasionalnya.</li>
    <li>Periksa galatnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar dua dapat dihampiri 1,4142 dengan galat kurang dari 0,00002. Latihan: hampiri akar tiga dengan galat kurang dari 0,001.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas barisan hampiran terbaik; jaminan keberadaannya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi penerapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan aproksimasi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hampiran rasional harus berbentuk desimal berhingga, padahal pecahan lain juga sah.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian pada bukti berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tempat kerapatan dan Archimedes dipakai pada bab berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan epsilon</li>
    <li>Selang bersarang</li>
    <li>Kekontinuan seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan dipakai untuk memilih titik rasional di dalam selang, sedangkan Archimedes dipakai untuk memilih indeks yang cukup besar. Keduanya muncul berulang pada bukti limit dan kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tandai hasil yang tersedia, hubungkan dengan bab pemakainya.</li>
    <li>Catat bentuk pemakaiannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Archimedes dipakai memilih indeks sehingga suku barisan masuk ke dalam selang epsilon. Latihan: sebutkan bentuk pemakaian kerapatan pada bukti kekontinuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh pemakaian; dua contoh utama dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke logika epsilon-delta Bab 3. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.4 kerapatan rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Merujuk kerapatan tanpa menyebut bahwa hasilnya sudah dibuktikan pada bab ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Logika Limit Epsilon-Delta: Definisi dan Keabsahannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada logika definisi dan penolakannya. Teorema limit dibuktikan pada bab-bab berikutnya, bukan di sini.</p>

<p><strong>Catatan:</strong> Bab ini merapikan logika definisi limit epsilon-delta, mulai dari urutan kuantor sampai penulisan penolakannya, agar setiap bukti limit berdiri di atas dasar yang sama.</p>

  <details>
  <summary><h3>A. Urutan kuantor pada definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan urutan kuantor pada definisi limit dan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap epsilon</li>
    <li>Ada delta</li>
    <li>Ketergantungan delta pada epsilon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi limit menuntut bahwa untuk setiap epsilon positif ada delta positif sedemikian rupa sehingga setiap titik dekat titik limit dengan jarak kurang dari delta memberi nilai fungsi dekat nilai limit dengan jarak kurang dari epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis urutan kuantornya, tandai peubah yang boleh bergantung pada peubah lain.</li>
    <li>Periksa ketergantungannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi linear, delta dapat dipilih sebesar epsilon dibagi kemiringannya. Latihan: tentukan ketergantungan delta pada epsilon untuk fungsi kuadrat di titik satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang definisi limit secara informal; definisi formalnya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bahan bukti Bab 2 dan menjadi dasar seluruh bab. Sumber: MIT OpenCourseWare 18.100A, *Notes: Epsilon-Delta*, urutan kuantor pada definisi limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan kuantor sehingga delta dipilih lebih dahulu daripada epsilon.</p>

  </details>

  <details>
  <summary><h3>B. Keabsahan pemilihan delta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemilihan delta yang sah beserta pemeriksaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan bergantung epsilon</li>
    <li>Batas atas ekspresi</li>
    <li>Pemeriksaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan delta dinyatakan sah bila ekspresi yang hendak dibatasi memang lebih kecil daripada epsilon untuk semua titik yang memenuhi syarat jaraknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Taksir ekspresinya, pilih delta yang membuat taksirannya lebih kecil daripada epsilon.</li>
    <li>Periksa untuk semua titik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk fungsi dengan nilai mutlak, memilih delta sebesar epsilon bekerja langsung. Latihan: pilih delta untuk fungsi yang ekspresinya memuat kuadrat jarak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan delta yang bergantung pada titik selain titik limit; kasus itu ditandai sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan utama bab. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §4.1 definisi limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih delta yang memenuhi satu titik saja, bukan semua titik di dalam lingkungannya.</p>

  </details>

  <details>
  <summary><h3>C. Menuliskan penolakan definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan penolakan definisi limit dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penukaran kuantor</li>
    <li>Adanya epsilon</li>
    <li>Semua delta gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penolakan definisi menukar urutan kuantornya: ada epsilon positif sehingga untuk setiap delta positif terdapat titik dekat titik limit yang nilainya tetap jauh dari nilai limit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tukar kuantornya satu per satu, periksa hasilnya.</li>
    <li>Susun contoh yang memenuhi penolakan itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang melompat di satu titik menolak definisi limit karena ada epsilon yang tidak dapat dipenuhi. Latihan: tuliskan penolakan untuk kekontinuan di satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penolakan untuk limit di tak hingga; limit berhingga dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat bukti tak langsung. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §4.2 logika limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan hanya bagian akhir definisi tanpa menukar urutan kuantornya.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan epsilon yang tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan memakai satu epsilon untuk semua keadaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Epsilon sebarang</li>
    <li>Bukan epsilon terkecil</li>
    <li>Pemeriksaan logika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi menuntut berlakunya pernyataan untuk setiap epsilon positif, bukan untuk satu nilai tertentu. Memakai satu epsilon tetap membuat buktinya tidak sah meskipun hasilnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah epsilon dinyatakan sebarang, telusuri pemakaiannya.</li>
    <li>Pastikan tidak ada nilai khusus yang disisipkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti yang memulai dengan mengambil epsilon sama dengan satu hanya membuktikan satu kasus. Latihan: perbaiki bukti semacam itu untuk fungsi linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan epsilon terkecil; epsilon sebarang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi kendali logika. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 definisi limit secara formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti epsilon sebarang dengan nilai tertentu di tengah bukti.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan limit dan kekontinuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan definisi limit dengan kekontinuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi di titik</li>
    <li>Limit sama dengan nilai</li>
    <li>Prasyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan di satu titik menuntut limit di titik itu ada dan nilainya sama dengan nilai fungsi di titik tersebut. Karena itu definisi limit menjadi prasyarat bagi definisi kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis definisi limitnya, tambahkan syarat nilai fungsinya.</li>
    <li>Simpulkan definisi kekontinuannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang limitnya ada tetapi nilainya berbeda di titik itu tidak kontinu di titik tersebut. Latihan: tentukan apakah fungsi yang tidak terdefinisi di satu titik dapat kontinu di titik itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan pada selang; kekontinuan di satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menyambung ke supremum Bab 4. Sumber: MIT OpenCourseWare 18.100A, *Notes: Epsilon-Delta*, urutan kuantor pada definisi limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap adanya limit sudah cukup untuk kekontinuan tanpa memeriksa nilai fungsinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Supremum, Infimum, dan Jaminan Selang Bersarang</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada himpunan terbatas dan keluarga selang tertutup bersarang. Keluarga selang terbuka yang gagal bersarang hanya disebut sebagai perbandingan.</p>

<p><strong>Catatan:</strong> Bab ini menjelaskan batas atas terkecil sebagai sebuah bilangan beserta jaminan keberadaan titik persekutuan pada keluarga selang bersarang.</p>

  <details>
  <summary><h3>A. Batas atas, batas atas terkecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas atas dari batas atas terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas mana pun</li>
    <li>Yang terkecil</li>
    <li>Ketunggalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas adalah bilangan yang tidak lebih kecil daripada semua anggota himpunan, sedangkan batas atas terkecil adalah yang paling kecil di antara batas atas itu. Nilainya tunggal bila ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan satu batas atas, bandingkan dengan batas atas lain.</li>
    <li>Tetapkan yang terkecil beserta ketunggalannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan bilangan berbentuk satu dikurangi satu per n memiliki batas atas satu, dan satu itu juga batas atas terkecilnya. Latihan: tentukan supremum himpunan bilangan berbentuk satu per n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas himpunan tak terbatas atas; himpunan terbatas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kelengkapan Bab 1 dan menjadi definisi pokok. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.3 supremum dan infimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas atas terbesar, padahal yang dipakai batas atas terkecil.</p>

  </details>

  <details>
  <summary><h3>B. Sifat epsilon untuk supremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat epsilon untuk membuktikan bahwa suatu bilangan adalah supremum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurang dari epsilon</li>
    <li>Ada anggota himpunan</li>
    <li>Bukti dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bilangan adalah supremum bila ia batas atas dan untuk setiap epsilon positif ada anggota himpunan yang lebih besar daripada bilangan itu dikurangi epsilon. Sifat itu dipakai sebagai alat bukti baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan batas atasnya.</li>
    <li>Untuk setiap epsilon tunjukkan adanya anggota yang melewati bilangan itu dikurangi epsilon.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan satu sebagai supremum himpunan satu dikurangi satu per n menuntut pemilihan n yang cukup besar. Latihan: buktikan supremum himpunan satu per n adalah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti dengan barisan; sifat epsilon dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat bukti utama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan batas himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunjukkan adanya anggota yang lebih besar tanpa menyebut epsilon sehingga sifatnya tidak terbukti.</p>

  </details>

  <details>
  <summary><h3>C. Infimum dan hubungannya dengan supremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan infimum dan menghubungkannya dengan supremum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah terbesar</li>
    <li>Pencerminan tanda</li>
    <li>Ketunggalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Infimum adalah batas bawah terbesar, dan nilainya dapat diperoleh dari supremum himpunan yang dicerminkan tandanya. Karena itu bukti tentang infimum biasanya dipindahkan menjadi bukti tentang supremum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cerminkan himpunannya, cari supremumnya.</li>
    <li>Kembalikan tandanya untuk memperoleh infimum.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: infimum himpunan satu per n adalah nol, diperoleh dari supremum himpunan negatifnya. Latihan: tentukan infimum himpunan bilangan berbentuk satu ditambah satu per n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas infimum himpunan tak terbatas bawah; himpunan terbatas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi pasangan supremum. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §1.3 supremum dan selang bersarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan infimum sama dengan minimum sehingga keberadaannya diandaikan tercapai.</p>

  </details>

  <details>
  <summary><h3>D. Selang bersarang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan jaminan titik persekutuan selang bersarang tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tertutup</li>
    <li>Panjang mengecil</li>
    <li>Titik persekutuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga selang tertutup yang bersarang memiliki paling sedikit satu titik persekutuan. Jaminan itu diperoleh dengan mengambil supremum titik ujung kirinya dan menunjukkan bahwa titik itu berada di semua selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil titik ujung kirinya, tunjukkan himpunannya terbatas atas, ambil supremumnya.</li>
    <li>Periksa keanggotaannya di setiap selang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang tertutup dari nol sampai satu per n bersarang dan berpotongan di nol. Latihan: periksa apakah selang terbuka dengan bentuk sama tetap berpotongan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keluarga selang tak berhingga yang tidak mengecil panjangnya; panjang mengecil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil utama bab. Sumber: MIT OpenCourseWare 18.100A, *Notes: Supremum and Infimum*, bukti keberadaan supremum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti selang tertutup dengan selang terbuka sehingga titik persekutuannya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan selang terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selang terbuka dapat gagal berpotongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik ujung tidak termasuk</li>
    <li>Titik persekutuan hilang</li>
    <li>Pelajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada keluarga selang terbuka yang panjangnya mengecil menuju nol, titik persekutuannya dapat hilang karena titik ujungnya tidak termasuk. Perbandingan itu menunjukkan bahwa syarat tertutup tidak dapat diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil contoh selang terbuka bersarang, periksa titik persekutuannya.</li>
    <li>Bandingkan dengan kasus tertutup.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang terbuka dari nol sampai satu per n tidak memiliki titik persekutuan karena nol tidak termasuk. Latihan: berikan contoh lain dengan titik persekutuan tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keluarga selang yang tidak mengecil panjangnya; contoh mengecil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke teorema kekontinuan Bab 5. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §2.3 supremum dan infimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keberadaan titik persekutuan hanya dari sifat bersarang tanpa memeriksa ketertutupannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kekontinuan, Selang Bersarang, dan Teorema-Teorema Dasar</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada tiga teorema itu beserta statusnya, yaitu mana yang dibuktikan dan mana yang diterima dari bab sebelumnya. Perluasan ke fungsi bernilai vektor tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan jaminan selang bersarang menjadi teorema dasar kekontinuan, yaitu teorema nilai antara, teorema nilai ekstrem, dan kekontinuan seragam pada selang tertutup.</p>

  <details>
  <summary><h3>A. Definisi kekontinuan pada selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi kekontinuan pada selang tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinu di tiap titik</li>
    <li>Titik ujung</li>
    <li>Prasyarat titik limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi disebut kontinu pada selang tertutup bila ia kontinu di setiap titik dalamnya dan memenuhi syarat sepihak di kedua titik ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kekontinuan di titik dalam.</li>
    <li>Periksa syarat sepihak di titik ujungnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi akar kontinu pada selang tertutup dari nol sampai satu karena syarat sepihaknya terpenuhi di nol. Latihan: periksa kekontinuan fungsi satu per x pada selang tertutup yang memuat nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan pada himpunan yang bukan selang; selang tertutup dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi limit Bab 3 dan menjadi prasyarat teorema. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.3 teorema nilai antara dan nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa kekontinuan di titik dalam saja sehingga syarat di titik ujungnya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Teorema nilai antara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan teorema nilai antara dengan selang bersarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai berbeda</li>
    <li>Nilai di antaranya</li>
    <li>Bagi dua selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai antara menyatakan bahwa fungsi kontinu pada selang tertutup mengambil setiap nilai di antara nilai di kedua ujungnya. Pembuktiannya memakai pembagian selang berulang sehingga diperoleh selang bersarang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil nilai sasaran, bagi dua selangnya berulang, pilih bagian yang memuat perubahan tanda.</li>
    <li>Gunakan titik persekutuannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi pangkat tiga dikurangi fungsi dikurangi satu bernilai negatif di satu dan positif di dua sehingga akarnya terletak di antaranya. Latihan: tunjukkan akar fungsi pangkat tiga dikurangi dua berada di antara satu dan dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan yang gagal di satu titik; fungsi kontinu pada seluruh selang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan jaminan selang bersarang Bab 4. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §4.5 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema nilai antara pada fungsi yang tidak kontinu sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Teorema nilai ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan teorema nilai ekstrem beserta syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbatas</li>
    <li>Mencapai maksimum</li>
    <li>Mencapai minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai ekstrem menyatakan bahwa fungsi kontinu pada selang tertutup terbatas dan mencapai nilai terbesar serta terkecilnya di dalam selang itu. Kedua syarat, yaitu kontinu dan selang tertutup terbatas, diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan keterbatasannya, tunjukkan pencapaian nilai terbesarnya.</li>
    <li>Lakukan hal yang sama untuk nilai terkecil.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi satu per x tidak mencapai maksimum pada selang terbuka nol sampai satu sehingga syarat selang tertutup diperlukan. Latihan: tentukan nilai terbesar fungsi kuadrat pada selang tertutup dari nol sampai dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak terbatas; fungsi kontinu pada selang tertutup dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi teorema kedua. Sumber: MIT OpenCourseWare 18.100A, *Notes: Continuous Functions on Intervals*, teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya nilai terbesar dari gambar grafik tanpa memeriksa syarat selang tertutupnya.</p>

  </details>

  <details>
  <summary><h3>D. Kekontinuan seragam pada selang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kekontinuan seragam dan teorema Heine-Cantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu delta untuk semua titik</li>
    <li>Selang tertutup</li>
    <li>Perbandingan dengan kekontinuan biasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan seragam menuntut satu delta yang berlaku untuk semua titik pada selang, tidak bergantung pada titiknya. Pada selang tertutup terbatas, setiap fungsi kontinu otomatis kontinu seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bandingkan kedua definisinya, periksa ketergantungan delta pada titik.</li>
    <li>Gunakan teorema pada selang tertutup.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi satu per x kontinu tetapi tidak kontinu seragam pada selang terbuka nol sampai satu. Latihan: periksa kekontinuan seragam fungsi kuadrat pada selang tertutup dari nol sampai dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas modulus kekontinuan; definisi dan teoremanya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi teorema ketiga. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekontinuan biasa sudah cukup untuk menjamin kekontinuan seragam pada selang terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Status dan ketergantungan teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan status tiap teorema beserta ketergantungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Yang dibuktikan</li>
    <li>Yang diterima</li>
    <li>Urutan ketergantungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai antara dan teorema nilai ekstrem dibuktikan pada bab ini dengan memakai kelengkapan dan selang bersarang. Kelengkapan sendiri diterima dari Bab 1 sebagai aksioma hasil konstruksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar teoremanya, tandai statusnya.</li>
    <li>Susun urutan ketergantungannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai antara bergantung pada kelengkapan dan jaminan selang bersarang. Latihan: susun urutan ketergantungan untuk teorema nilai ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh rantai bukti secara rinci; status dan urutannya yang dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke aturan mengerut Bab 6. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §4.5 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut teorema sebagai aksioma sehingga urutan ketergantungannya kabur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aturan yang Mengerut dan Ketunggalan Titik Tetap</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada aturan mengerut pada selang tertutup dengan konstanta mengerut kurang dari satu. Aturan yang tidak mengerut tidak dijamin memiliki titik tetap.</p>

<p><strong>Catatan:</strong> Bab ini membuktikan keberadaan dan ketunggalan titik tetap sebuah aturan yang mengerut dengan memakai sifat kelengkapan dan sifat Archimedes, bukan membangunnya ulang.</p>

  <details>
  <summary><h3>A. Arti aturan yang mengerut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti aturan yang mengerut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta mengerut</li>
    <li>Jarak mengecil</li>
    <li>Syarat kurang dari satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan disebut mengerut bila jarak dua hasilnya selalu tidak lebih besar daripada konstanta mengerut dikali jarak dua masukannya, dengan konstanta itu kurang dari satu. Akibatnya jarak hasil berulang mengecil menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung nisbah jarak hasil terhadap jarak masukan, periksa apakah nisbahnya terbatas oleh konstanta kurang dari satu.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan satu ditambah satu per satu ditambah x memiliki konstanta mengerut sekitar 0,1716 pada lingkungan titik tetapnya. Latihan: periksa aturan setengah x ditambah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan yang mengerut hanya secara lokal; selang tertutup dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kekontinuan Bab 5 dan menjadi definisi pokok. Sumber: MIT OpenCourseWare 18.100A, *Notes: Contraction Mapping*, aturan mengerut dan ketunggalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan yang memperkecil jarak sedikit selalu mengerut, padahal konstantanya harus kurang dari satu.</p>

  </details>

  <details>
  <summary><h3>B. Barisan iterasi dan sifat Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa barisan iterasi aturan mengerut bersifat Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi berulang</li>
    <li>Taksiran jarak</li>
    <li>Deret geometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan iterasi aturan mengerut memiliki jarak antar suku yang mengecil mengikuti deret geometri. Karena itu barisannya bersifat Cauchy dan karenanya konvergen pada bilangan real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Taksir jarak antar suku berurutan, jumlahkan dengan deret geometri.</li>
    <li>Simpulkan sifat Cauchy-nya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: iterasi mulai dari satu memberi barisan 1; 1,5; 1,4; 1,4167; 1,4138 yang menuju akar dua. Latihan: hitung dua suku berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kelengkapan bilangan real secara rinci; sifat itu diterima dari Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan kelengkapan Bab 1. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.5 aturan mengerut dan titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi dari mengecilnya jarak antar suku saja, padahal sifat Cauchy yang diperlukan.</p>

  </details>

  <details>
  <summary><h3>C. Keberadaan titik tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keberadaan titik tetap aturan mengerut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit barisan</li>
    <li>Kekontinuan aturan</li>
    <li>Titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit barisan iterasi merupakan titik tetap aturan itu. Pembuktiannya memakai kekontinuan aturan sehingga limit dapat dipindahkan ke dalam aturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil limit barisan iterasinya, gunakan kekontinuan aturannya.</li>
    <li>Tunjukkan bahwa limit itu memenuhi persamaan titik tetap.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limit barisan iterasi aturan yang disebut pada Subbab B adalah akar dua yang memenuhi persamaan titik tetapnya. Latihan: tentukan titik tetap aturan setengah x ditambah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan yang tidak kontinu; aturan kontinu dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi hasil pertama. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan iterasi dan titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan limit ke dalam aturan tanpa memeriksa kekontinuannya.</p>

  </details>

  <details>
  <summary><h3>D. Ketunggalan titik tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketunggalan titik tetap aturan mengerut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Andaikan dua titik tetap</li>
    <li>Jarak tetap</li>
    <li>Pertentangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan dibuktikan dengan mengandaikan adanya dua titik tetap, lalu memakai sifat mengerut untuk menunjukkan bahwa jaraknya harus lebih kecil daripada dirinya sendiri, suatu pertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan dua titik tetap berbeda, terapkan sifat mengerutnya.</li>
    <li>Tunjukkan pertentangannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua titik tetap berbeda akan memberi jarak yang lebih kecil daripada dirinya sendiri sehingga keduanya harus sama. Latihan: susun bukti serupa untuk aturan yang konstanta mengerutnya setengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan dengan beberapa titik tetap; aturan mengerut dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi hasil kedua. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §6.6 teorema titik tetap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketunggalan dari konvergensi satu barisan iterasi tanpa memeriksa kemungkinan titik tetap lain.</p>

  </details>

  <details>
  <summary><h3>E. Taksiran galat dan pemakaian praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat iterasi dan memakainya untuk menghentikan perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran jarak</li>
    <li>Kriteria berhenti</li>
    <li>Jumlah langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat setelah sejumlah langkah dapat ditaksir dari jarak dua suku berurutan dibagi satu dikurangi konstanta mengerutnya. Taksiran itu dipakai untuk menghentikan iterasi ketika ketelitian yang dikehendaki tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jarak dua suku terakhir, bagi dengan satu dikurangi konstanta mengerutnya.</li>
    <li>Bandingkan dengan toleransi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: iterasi akar dua mencapai galat di bawah satu per sejuta setelah sekitar dua puluh langkah dengan konstanta mengerut 0,1716. Latihan: taksir jumlah langkah untuk galat satu per seribu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi; taksiran galat baku dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke akar polinomial Bab 7. Sumber: MIT OpenCourseWare 18.100A, *Notes: Contraction Mapping*, aturan mengerut dan ketunggalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi berdasarkan perubahan hasil tanpa menaksir galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Eksistensi Akar Real Polinomial dari Sifat Kelengkapan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada keberadaan dan penaksiran letak akar. Rumus akar secara eksplisit tidak dicari kecuali pada kasus sederhana.</p>

<p><strong>Catatan:</strong> Bab ini membuktikan keberadaan akar real polinomial berderajat ganjil melalui analisis kelengkapan, lalu menaksir letak akarnya dengan pembagian selang.</p>

  <details>
  <summary><h3>A. Perilaku polinomial di kedua ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan perilaku polinomial berderajat ganjil di kedua ujungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku berpangkat tertinggi</li>
    <li>Tanda berlawanan</li>
    <li>Batas nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial berderajat ganjil dengan koefisien terdepan positif bernilai negatif untuk bilangan sangat negatif dan positif untuk bilangan sangat positif. Karena itu tandanya berbeda di kedua ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa derajat dan koefisien terdepannya, tentukan tanda di kedua ujung.</li>
    <li>Simpulkan perbedaan tandanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: polinomial pangkat tiga dikurangi fungsi dikurangi satu bernilai negatif di satu dan positif di dua. Latihan: tentukan tanda di kedua ujung untuk polinomial pangkat tiga ditambah fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas polinomial berderajat genap yang tidak selalu berganti tanda; derajat ganjil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan teorema nilai antara Bab 5 dan menjadi langkah pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.3 penerapan teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan perbedaan tanda dari derajat polinomial tanpa memeriksa koefisien terdepannya.</p>

  </details>

  <details>
  <summary><h3>B. Keberadaan akar real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa polinomial berderajat ganjil memiliki akar real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai berlawanan tanda</li>
    <li>Kekontinuan</li>
    <li>Teorema nilai antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena tandanya berbeda di kedua ujung dan polinomialnya kontinu, teorema nilai antara menjamin adanya titik yang nilainya nol. Titik itu adalah akar real polinomialnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan perbedaan tandanya, gunakan kekontinuan polinomial.</li>
    <li>Terapkan teorema nilai antara.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: polinomial pangkat tiga dikurangi fungsi dikurangi satu memiliki akar di antara satu dan dua. Latihan: tunjukkan keberadaan akar untuk polinomial pangkat lima dikurangi fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas banyaknya akar real; keberadaan satu akar dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan teorema nilai antara Bab 5. Sumber: MIT OpenCourseWare 18.100A, *Notes: Roots of Polynomials*, keberadaan akar real.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema nilai antara pada selang yang tidak memuat perubahan tanda sehingga kesimpulannya kosong.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir letak akar dengan bagi dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir letak akar dengan pembagian selang berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang awal</li>
    <li>Tanda di titik tengah</li>
    <li>Pelebaran ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran dilakukan dengan membagi selang yang memuat akar menjadi dua dan memilih bagian yang tandanya masih berlawanan. Setiap pembagian memperkecil panjang selang menjadi separuhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan selang awal bertanda berlawanan, bagi dua, pilih bagian yang mempertahankan perbedaan tanda.</li>
    <li>Ulangi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar polinomial pangkat tiga dikurangi fungsi dikurangi satu terletak di antara 1,25 dan 1,375 setelah dua pembagian. Latihan: lanjutkan tiga pembagian berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju konvergensi secara formal; panjang selang yang mengecil dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi cara penaksiran. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §4.5 akar polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bagian selang yang tandanya sama sehingga akarnya justru terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Ketelitian dan jumlah pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah pembagian untuk mencapai ketelitian tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang awal</li>
    <li>Setengah berpangkat</li>
    <li>Perbandingan dengan toleransi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang selang setelah n pembagian adalah panjang awal dibagi dua pangkat n. Jumlah pembagian yang diperlukan ditentukan dengan membandingkan panjang itu terhadap toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung panjang awal, tentukan n yang membuat panjangnya di bawah toleransi.</li>
    <li>Periksa hasilnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang awal berpanjang satu mencapai panjang di bawah seperseribu setelah sepuluh pembagian. Latihan: hitung n untuk toleransi satu per sejuta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas metode berorde lebih tinggi; pembagian dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi perkiraan kerja. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan akar dan tanda fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung n dari panjang selang tanpa memperhitungkan panjang awalnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas penaksiran ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas penaksiran yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu akar</li>
    <li>Tanpa rumus eksak</li>
    <li>Akar kompleks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penaksiran ini hanya memberi letak satu akar real tanpa rumus eksaknya, dan tidak memberi informasi tentang akar kompleks. Untuk keperluan lain, metode lain diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat hasil yang diperoleh, tandai yang tidak diperoleh.</li>
    <li>Hubungkan dengan kebutuhan lain.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penaksiran memberi letak akar tetapi tidak memberi nilai eksaknya dalam bentuk akar. Latihan: sebutkan dua hal yang tidak diberikan oleh penaksiran ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas akar kompleks; akar real dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke teorema limit Bab 8. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §5.3 penerapan teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan letak akar sebagai nilai akar eksak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema-Teorema Limit Fungsi dari Definisi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada limit berhingga di titik berhingga. Limit di tak hingga dan limit sepihak hanya dipakai sebagai kasus pembanding.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan sifat aritmetika dan ketaksamaan limit langsung dari definisi epsilon-delta, tanpa memakai teorema yang belum dibuktikan.</p>

  <details>
  <summary><h3>A. Ketunggalan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa limit fungsi tunggal bila ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai dugaan</li>
    <li>Jarak kecil</li>
    <li>Pertentangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan dibuktikan dengan mengandaikan dua nilai limit berbeda, lalu memakai dua lingkungan yang saling terpisah untuk memperoleh pertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan dua nilai limit, pilih dua lingkungan terpisah, gunakan definisinya.</li>
    <li>Tunjukkan pertentangannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua nilai limit yang berjarak positif tidak dapat keduanya memenuhi definisi. Latihan: susun bukti ketunggalan limit barisan sebagai pembanding.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas limit yang tidak ada; ketunggalan bila ada yang dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi limit Bab 3 dan menjadi teorema pertama. Sumber: MIT OpenCourseWare 18.100A, *Notes: Limit Theorems*, pembuktian sifat limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak yang sama untuk kedua nilai limit sehingga lingkungannya tidak terpisah.</p>

  </details>

  <details>
  <summary><h3>B. Sifat aritmetika limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat penjumlahan dan perkalian limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan segitiga</li>
    <li>Batas suku</li>
    <li>Pembagian epsilon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian sifat penjumlahan memakai ketaksamaan segitiga dengan membagi epsilon menjadi dua bagian. Sifat perkalian memerlukan pembatasan salah satu faktor lebih dahulu agar hasil kalinya kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Taksir selisihnya dengan ketaksamaan segitiga, bagi epsilon.</li>
    <li>Pilih delta terkecil yang memenuhi kedua bagian.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembuktian limit jumlah menuntut delta yang membuat masing-masing suku kurang dari setengah epsilon. Latihan: susun bukti serupa untuk limit selisih.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil bagi secara panjang; syarat penyebutnya tidak nol disebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi teorema inti. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §4.2 teorema limit fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai delta yang sama untuk dua suku tanpa mengambil yang terkecil.</p>

  </details>

  <details>
  <summary><h3>C. Sifat urutan dan pengapit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat urutan dan teorema pengapit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan yang dipertahankan</li>
    <li>Tiga fungsi</li>
    <li>Pertentangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit mempertahankan ketaksamaan tak tegas, dan fungsi yang terapit dua fungsi lain yang limitnya sama memiliki limit yang sama pula. Kedua sifat itu dibuktikan langsung dari definisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun ketiga ketaksamaannya, gunakan definisi pada kedua fungsi pengapit.</li>
    <li>Simpulkan limit fungsi yang diapitnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang nilainya di antara dua fungsi menuju nol juga menuju nol. Latihan: apit fungsi sinus dibagi peubah di sekitar nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketaksamaan tegas; ketaksamaan tak tegas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi teorema kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit fungsi yang diapit dari satu pengapit saja.</p>

  </details>

  <details>
  <summary><h3>D. Limit komposisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan syarat pada limit komposisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan fungsi luar</li>
    <li>Nilai antara</li>
    <li>Syarat tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit komposisi dapat dipindahkan ke dalam fungsi luar bila fungsi luar kontinu di titik limit yang bersangkutan. Tanpa syarat itu, pemindahan tersebut tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kekontinuan fungsi luarnya, periksa nilai antara yang terlibat.</li>
    <li>Pindahkan limitnya bila syaratnya terpenuhi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan limit ke dalam fungsi akar sah bila nilai limitnya positif. Latihan: tentukan syarat untuk fungsi luar berupa nilai mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus nilai antara yang tidak tercapai; kekontinuan dipakai sebagai syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kekontinuan Bab 5. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §4.3 aljabar limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan limit ke dalam fungsi luar tanpa memeriksa kekontinuannya.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian pada perhitungan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai teorema limit untuk menghitung limit secara sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah yang dirujuk</li>
    <li>Bukan manipulasi bebas</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan limit yang sah menyebut teorema yang dipakai pada tiap langkah. Manipulasi aljabar tanpa rujukan membuat bukti tidak lengkap meskipun hasilnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis langkahnya, rujuk teoremanya.</li>
    <li>Periksa bahwa syarat tiap teorema terpenuhi.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung limit polinomial memakai sifat aritmetika dan kekontinuan polinomial secara bertahap. Latihan: hitung limit fungsi rasional dengan menyebut rujukannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perhitungan limit bentuk tak tentu; kasus yang dapat dirujuk dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke turunan Bab 9. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §4.2 teorema limit fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung limit dengan membagi peubah tanpa memeriksa apakah nilainya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Turunan Fungsi: Definisi dan Sifat-Sifat Formal</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada turunan di titik dan pada selang terbuka. Turunan orde tinggi hanya dipakai seperlunya pada bab berikutnya.</p>

<p><strong>Catatan:</strong> Bab ini menegaskan definisi turunan sebagai limit hasil bagi beda beserta sifat dasarnya secara formal, sebagai landasan bagi teorema nilai rata-rata.</p>

  <details>
  <summary><h3>A. Definisi turunan sebagai limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi turunan dan menghitungnya langsung dari definisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi beda</li>
    <li>Limit di titik</li>
    <li>Keterdiferensiatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan di satu titik adalah limit hasil bagi beda ketika jarak menuju nol. Fungsi disebut terdiferensiasi di titik itu bila limit tersebut ada dan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun hasil bagi bedanya, sederhanakan, hitung limitnya.</li>
    <li>Simpulkan keterdiferensiatannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan fungsi kuadrat di titik satu diperoleh dari limit hasil bagi beda yang tereduksi menjadi dua. Latihan: hitung turunan fungsi pangkat tiga di titik dua dari definisinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan di titik ujung selang; titik dalam dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan teorema limit Bab 8 dan menjadi definisi pokok. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.1 definisi turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan hasil bagi beda dengan membagi jarak yang justru menuju nol tanpa mengambil limitnya.</p>

  </details>

  <details>
  <summary><h3>B. Keterdiferensiatan mengimplikasikan kekontinuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa fungsi terdiferensiasi kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi beda terbatas</li>
    <li>Selisih nilai</li>
    <li>Kesimpulan sepihak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang terdiferensiasi di satu titik pasti kontinu di titik itu. Kebalikannya tidak berlaku, seperti ditunjukkan fungsi nilai mutlak di nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis selisih nilai fungsinya, nyatakan sebagai hasil bagi beda dikali jarak.</li>
    <li>Gunakan keterbatasan hasil baginya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi nilai mutlak kontinu di nol tetapi tidak terdiferensiasi di sana. Latihan: tunjukkan fungsi tangga tidak terdiferensiasi di titik lompatannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang terdiferensiasi di semua titik; contoh pembanding dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan kekontinuan Bab 5. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §5.2 sifat turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kekontinuan menjamin keterdiferensiatan sehingga arah implikasinya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Aturan turunan dan pembuktiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aturan jumlah, hasil kali, dan rantai dari definisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jumlah</li>
    <li>Aturan hasil kali</li>
    <li>Aturan rantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan turunan dibuktikan dengan menyusun hasil bagi beda dari bentuk yang bersangkutan, lalu memakai teorema limit. Aturan rantai menuntut penambahan dan pengurangan suku antara agar hasil bagi bedanya terurai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun hasil bagi bedanya, tambahkan suku antara bila perlu, hitung limitnya.</li>
    <li>Tulis aturannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan hasil kali muncul dari menambahkan dan mengurangi hasil kali antara di pembilangnya. Latihan: buktikan aturan turunan fungsi kebalikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian aturan turunan fungsi implisit; aturan dasar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat hitung. Sumber: MIT OpenCourseWare 18.100A, *Notes: Differentiation*, definisi turunan dan aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan rantai tanpa memeriksa keterdiferensiatan fungsi dalamnya.</p>

  </details>

  <details>
  <summary><h3>D. Turunan dan nilai ekstrem lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan turunan nol dengan nilai ekstrem lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dalam</li>
    <li>Turunan nol</li>
    <li>Syarat perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik dalam tempat fungsi mencapai nilai ekstrem lokal dan turunannya ada, turunannya harus nol. Syarat itu hanya perlu, karena turunan nol juga dapat terjadi tanpa ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa titiknya di dalam selang, periksa turunannya ada.</li>
    <li>Gunakan syarat turunan nol sebagai syarat perlu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi pangkat tiga memiliki turunan nol di nol, tetapi titik itu bukan ekstrem. Latihan: periksa titik dengan turunan nol pada fungsi pangkat empat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji turunan kedua; syarat perlu yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan teorema Rolle Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 definisi turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya ekstrem hanya karena turunannya nol.</p>

  </details>

  <details>
  <summary><h3>E. Batas definisi turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas definisi turunan yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya titik dalam</li>
    <li>Turunan tak hingga</li>
    <li>Fungsi nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi turunan yang dipakai hanya berlaku di titik dalam selang dan hanya memberi nilai berhingga. Turunan tak hingga dan titik ujung selang tidak tercakup, sehingga keduanya perlu penanganan terpisah bila muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa letak titiknya, periksa keberhinggaan limitnya.</li>
    <li>Catat kasus yang tidak tercakup.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi akar memiliki turunan tak hingga di nol sehingga definisi berhingga tidak berlaku di titik itu. Latihan: sebutkan dua kasus yang tidak tercakup definisi ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sepihak secara rinci; kasus tak tercakup hanya ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke teorema nilai rata-rata Bab 10. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.1 definisi turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai definisi turunan di titik ujung selang sehingga limit sepihaknya terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teorema Nilai Rata-Rata (Lagrange) dan Akibatnya Secara Formal</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada dua teorema itu beserta status dan ketergantungannya. Perluasan ke fungsi bernilai vektor tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema nilai rata-rata beserta akibatnya dari kekontinuan dan keterdiferensiatan, dengan daftar akibat dibatasi pada teorema Rolle dan teorema nilai rata-rata itu sendiri.</p>

  <details>
  <summary><h3>A. Teorema Rolle sebagai dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan teorema Rolle dari teorema nilai ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai sama di ujung</li>
    <li>Titik ekstrem</li>
    <li>Turunan nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Rolle menyatakan bahwa fungsi kontinu pada selang tertutup, terdiferensiasi di dalamnya, dan bernilai sama di kedua ujungnya memiliki titik dengan turunan nol. Pembuktiannya memakai teorema nilai ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa ketiga syaratnya, gunakan teorema nilai ekstrem.</li>
    <li>Tunjukkan titik ekstremnya memberi turunan nol.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai nol di nol dan di dua memiliki titik dengan turunan nol di antaranya. Latihan: tentukan titik itu untuk fungsi kuadrat yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus fungsi konstan secara terpisah; kasus itu termasuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan teorema nilai ekstrem Bab 5 dan turunan Bab 9. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.2 teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya titik ekstrem di dalam tanpa memakai teorema nilai ekstrem.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian teorema nilai rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan teorema nilai rata-rata dari teorema Rolle.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi bantu</li>
    <li>Selisih dengan garis potong</li>
    <li>Penerapan Rolle</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai rata-rata dibuktikan dengan menyusun fungsi bantu berupa selisih fungsi asal dan garis potong kedua titik ujungnya. Fungsi bantu itu memenuhi syarat Rolle sehingga turunannya nol di suatu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun fungsi bantunya, periksa syarat Rolle.</li>
    <li>Terjemahkan kesimpulannya ke bentuk teorema nilai rata-rata.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi bantu untuk selang nol sampai dua memakai garis potong yang menghubungkan kedua nilai ujungnya. Latihan: susun fungsi bantu untuk selang satu sampai tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema nilai rata-rata umum; bentuk Lagrange dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab. Sumber: MIT OpenCourseWare 18.100A, *Notes: Mean Value Theorem*, teorema Rolle dan akibatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun fungsi bantu tanpa memastikan nilainya sama di kedua ujung sehingga syarat Rolle tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>C. Akibat: fungsi dengan turunan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa fungsi dengan turunan nol adalah konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik sebarang</li>
    <li>Nilai rata-rata</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila turunan fungsi nol di seluruh selang, maka fungsi itu konstan. Buktinya memakai teorema nilai rata-rata pada dua titik sebarang di dalam selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil dua titik sebarang, terapkan teorema nilai rata-rata.</li>
    <li>Simpulkan kesamaan nilainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang turunannya nol di semua titik bernilai sama di setiap titik. Latihan: gunakan akibat ini untuk menunjukkan dua antiturunan hanya berbeda konstanta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang turunannya nol kecuali di satu titik; kasus seluruh selang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi akibat pertama. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §5.3 teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada selang yang memuat titik ketidakterdiferensiatan sehingga syaratnya gagal.</p>

  </details>

  <details>
  <summary><h3>D. Akibat: tanda turunan dan kemonotonan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan tanda turunan dengan kemonotonan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan positif</li>
    <li>Turunan negatif</li>
    <li>Ketaksamaan nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan yang positif di seluruh selang menjamin fungsi naik tegas, sedangkan turunan negatif menjamin fungsi turun tegas. Keduanya dibuktikan dengan teorema nilai rata-rata pada dua titik sebarang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil dua titik berurutan, terapkan teorema nilai rata-rata.</li>
    <li>Gunakan tanda turunannya untuk membandingkan nilainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi dengan turunan positif di semua titik bernilai lebih besar di titik yang lebih kanan. Latihan: tentukan kemonotonan fungsi kuadrat pada selang positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemonotonan tak tegas secara rinci; kemonotonan tegas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi akibat kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemonotonan dari tanda turunan di satu titik saja.</p>

  </details>

  <details>
  <summary><h3>E. Status dan ketergantungan akibat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan status dua teorema itu dan ketergantungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Yang dibuktikan</li>
    <li>Yang diterima</li>
    <li>Urutan rantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Rolle dan teorema nilai rata-rata dibuktikan pada bab ini. Keduanya bergantung pada teorema nilai ekstrem, yang bergantung pada kelengkapan, sehingga rantainya tetap linear dari bab pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar teoremanya, tandai statusnya.</li>
    <li>Susun urutan ketergantungannya sampai kelengkapan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai rata-rata bergantung pada Rolle, yang bergantung pada nilai ekstrem dan kelengkapan. Latihan: susun rantai yang sama untuk akibat kemonotonan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema Taylor; daftar akibat dibatasi pada dua teorema itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke kekonvergenan seragam Bab 11. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.2 teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut teorema nilai rata-rata sebagai akibat langsung kelengkapan tanpa menyebut perantaraannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kekonvergenan Seragam Fungsi dan Sifatnya</h2></summary>

<p><strong>Batas bab:</strong> Yang dibedakan adalah kekontinuan fungsi limit, bukan sekadar kekonvergenan seragam fungsi. Turunan per suku dibahas pada bab deret fungsi.</p>

<p><strong>Catatan:</strong> Bab ini membedakan konvergen titik per titik dari konvergen seragam beserta akibatnya bagi kekontinuan fungsi limitnya.</p>

  <details>
  <summary><h3>A. Konvergen titik per titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti konvergen titik per titik pada barisan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap titik</li>
    <li>Indeks bergantung titik</li>
    <li>Fungsi limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan fungsi konvergen titik per titik bila di setiap titik nilai barisannya konvergen. Indeks yang diperlukan untuk mencapai ketelitian tertentu boleh bergantung pada titiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu titik, tentukan barisan nilainya.</li>
    <li>Periksa kekonvergenannya beserta ketergantungan indeksnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan fungsi pangkat n pada selang nol sampai satu konvergen titik per titik menuju nol di dalam selang dan satu di titik satu. Latihan: tentukan fungsi limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas barisan fungsi yang tidak konvergen di sebagian titik; kekonvergenan di seluruh selang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan bilangan Bab 2 dan menjadi pembanding. Sumber: MIT OpenCourseWare 18.100A, *Notes: Uniform Convergence*, perbedaan dengan konvergensi titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi limit dari beberapa titik saja.</p>

  </details>

  <details>
  <summary><h3>B. Konvergen seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti konvergen seragam dan membedakannya dari konvergen titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu indeks untuk semua titik</li>
    <li>Selisih terbesar</li>
    <li>Supremum selisih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan fungsi konvergen seragam bila satu indeks berlaku untuk semua titik pada selangnya. Ukurannya adalah supremum selisih antara fungsi dan limitnya, bukan selisih di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung supremum selisihnya, periksa apakah nilainya menuju nol.</li>
    <li>Bandingkan dengan kasus titik per titik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan fungsi pangkat n pada selang nol sampai satu tidak konvergen seragam karena supremum selisihnya tetap satu. Latihan: periksa kekonvergenan seragam barisan itu pada selang nol sampai setengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ukuran keseragaman secara kuantitatif; supremum selisih dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi gagasan utama bab. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §8.2 konvergensi seragam.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai selisih di satu titik sebagai ukuran keseragaman.</p>

  </details>

  <details>
  <summary><h3>C. Kekontinuan fungsi limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa limit seragam fungsi kontinu tetap kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga suku selisih</li>
    <li>Pemilihan indeks</li>
    <li>Pemilihan titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit seragam barisan fungsi kontinu tetap kontinu. Pembuktiannya memecah selisih nilai menjadi tiga suku dan memilih indeks yang berlaku untuk semua titik berkat keseragamannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah selisihnya menjadi tiga, pilih indeks dengan keseragaman.</li>
    <li>Pilih lingkungan titik yang cukup kecil.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi limit barisan yang konvergen seragam pada selang tertutup tetap kontinu di setiap titiknya. Latihan: tunjukkan kekontinuan gagal pada contoh Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseragaman lokal; keseragaman pada seluruh selang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kekontinuan Bab 5. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §6.2 konvergensi seragam fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih indeks yang bergantung pada titik sehingga keseragamannya tidak terpakai.</p>

  </details>

  <details>
  <summary><h3>D. Uji keseragaman yang praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji praktis untuk memeriksa keseragaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih supremum</li>
    <li>Batas fungsi</li>
    <li>Pemeriksaan langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji praktis yang lazim adalah menghitung supremum selisih antara fungsi dan limitnya, lalu memeriksa apakah nilainya menuju nol. Bila ya, kekonvergenannya seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis fungsi limitnya, susun selisihnya, cari supremumnya.</li>
    <li>Periksa apakah nilainya menuju nol.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih fungsi pangkat n dan nol memiliki supremum satu sehingga tidak seragam. Latihan: periksa keseragaman barisan fungsi linear nol sampai satu per n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lain seperti uji Weierstrass; uji supremum dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi keterampilan memeriksa. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan barisan fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil supremum selisih pada titik ujung yang tidak termasuk selangnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas dan pemakaian di bab berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas bab ini dan pemakaiannya pada bab berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa turunan per suku</li>
    <li>Tanpa integral per suku</li>
    <li>Arah lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bab ini belum membahas penurunan dan pengintegralan per suku. Kedua hal itu menuntut syarat tambahan dan dibahas pada bab deret fungsi serta integrabilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat hasil yang diperoleh, tandai yang belum.</li>
    <li>Hubungkan dengan bab pemakainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kekontinuan fungsi limit sudah diperoleh, sedangkan penurunan per suku belum. Latihan: sebutkan dua hal yang belum dibahas pada bab ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan per suku; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menyambung ke deret bilangan Bab 12. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §8.2 konvergensi seragam.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan per suku boleh dilakukan hanya karena kekonvergenannya seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Deret Bilangan: Sifat Formal dan Teorema Penunjang</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada deret bilangan real. Deret fungsi dan uji kekonvergenan lanjut dibahas pada bab berikutnya atau tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini merangkum sifat deret konvergen secara formal, termasuk kekonvergenan mutlak yang menjamin kebergantian suku, dengan istilah yang dipakai secara tegas.</p>

  <details>
  <summary><h3>A. Deret sebagai limit jumlah bagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan deret sebagai limit jumlah bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah bagian</li>
    <li>Kekonvergenan</li>
    <li>Nilai deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret didefinisikan sebagai limit barisan jumlah bagiannya. Deret disebut konvergen bila limit itu ada dan berhingga, dan nilainya adalah limit tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun barisan jumlah bagiannya, hitung limitnya.</li>
    <li>Simpulkan kekonvergenan dan nilainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret satu per dua pangkat n memiliki jumlah bagian yang menuju satu sehingga nilainya satu. Latihan: hitung jumlah bagian keempat untuk memeriksa kecenderungannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang jumlahnya tak hingga; kasus konvergen dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan Bab 2 dan menjadi definisi pokok. Sumber: MIT OpenCourseWare 18.100A, *Notes: Series*, uji kekonvergenan dan kekonvergenan mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku deret satu per satu tanpa mengambil limit jumlah bagiannya.</p>

  </details>

  <details>
  <summary><h3>B. Syarat perlu kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai syarat perlu kekonvergenan deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku menuju nol</li>
    <li>Bukan syarat cukup</li>
    <li>Contoh pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila deret konvergen, sukunya harus menuju nol. Kebalikannya tidak berlaku: deret harmonik memiliki suku menuju nol tetapi jumlahnya tidak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa limit sukunya.</li>
    <li>Bila tidak nol simpulkan divergen.</li>
    <li>Bila nol lanjutkan dengan pemeriksaan lain.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret harmonik dengan sepuluh suku pertama berjumlah sekitar 2,9290 dan terus bertambah. Latihan: periksa syarat perlu untuk deret satu per akar n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lain secara rinci; syarat perlu dipakai sebagai saringan awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi saringan pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §3.3 deret dan kekonvergenan mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi hanya karena sukunya menuju nol.</p>

  </details>

  <details>
  <summary><h3>C. Deret positif dan perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai perbandingan untuk deret positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembanding diketahui</li>
    <li>Ketaksamaan suku</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret bersuku positif, perbandingan dengan deret yang kekonvergenannya sudah diketahui memberi kesimpulan langsung. Bila sukunya lebih kecil daripada deret konvergen, deretnya konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih deret pembanding, tunjukkan ketaksamaan sukunya.</li>
    <li>Simpulkan kekonvergenannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret satu per n kuadrat berjumlah sekitar 1,6449, sedangkan jumlah sepuluh suku pertamanya sekitar 1,5498. Latihan: bandingkan deret satu per n pangkat tiga dengan deret itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji integral dan uji rasio secara rinci; perbandingan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alat pemeriksaan. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §2.7 deret bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dengan deret yang lebih kecil sehingga kesimpulannya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Kekonvergenan mutlak dan bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kekonvergenan mutlak dari kekonvergenan bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak suku</li>
    <li>Kebergantian suku</li>
    <li>Istilah tegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret disebut konvergen mutlak bila deret nilai mutlak sukunya konvergen. Deret yang konvergen tetapi tidak mutlak disebut konvergen bersyarat, dan hanya pada deret semacam itu pengaturan ulang suku dapat mengubah nilainya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa deret nilai mutlaknya, tentukan jenis kekonvergenannya.</li>
    <li>Tentukan apakah pengaturan ulang suku dibolehkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret berganti tanda satu per n konvergen bersyarat sehingga nilai jumlahnya bergantung urutan sukunya. Latihan: tentukan jenis kekonvergenan deret berganti tanda satu per n kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti teorema pengaturan ulang; pemakaian istilahnya yang ditegaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi pembeda istilah penting. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 kekonvergenan mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai istilah berselang-seling untuk menyebut kekonvergenan bersyarat sehingga istilahnya tercampur.</p>

  </details>

  <details>
  <summary><h3>E. Deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji deret berganti tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku menurun</li>
    <li>Menuju nol</li>
    <li>Taksiran sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda yang sukunya menurun menuju nol selalu konvergen. Sisa setelah sejumlah suku dibatasi oleh besar suku berikutnya sehingga ketelitian taksirannya mudah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa pola tandanya, periksa suku yang menurun menuju nol.</li>
    <li>Taksir sisanya dengan suku berikutnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret berganti tanda satu per n faktorial konvergen sangat cepat sehingga suku kesebelas sudah memberi ketelitian sekitar satu per seratus juta. Latihan: taksir sisa setelah lima suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lain untuk deret berganti tanda; syarat menurun dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke deret fungsi Bab 13. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §3.3 deret dan kekonvergenan mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji deret berganti tanda pada deret yang sukunya tidak menurun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kekonvergenan Seragam Deret Fungsi dan Akibatnya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada deret fungsi yang konvergen seragam dan deret pangkat sederhana. Deret Fourier tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan kapan deret fungsi mempertahankan kekontinuan dan dapat diturunkan per suku, dengan syarat-syarat yang dinyatakan tegas.</p>

  <details>
  <summary><h3>A. Dari barisan ke deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan hasil barisan fungsi ke deret fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah bagian sebagai barisan</li>
    <li>Keseragaman jumlah bagian</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret fungsi adalah barisan jumlah bagiannya. Karena itu kekonvergenan seragam deret fungsi berarti kekonvergenan seragam barisan jumlah bagiannya, dan hasil bab sebelumnya dapat dipindahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun barisan jumlah bagiannya, periksa keseragamannya.</li>
    <li>Pindahkan hasil yang berlaku.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret pangkat dengan koefisien mengecil cepat memberi jumlah bagian yang konvergen seragam. Latihan: tulis jumlah bagian ketiga untuk deret satu per dua pangkat n kali fungsi pangkat n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret fungsi bernilai vektor; deret bernilai real dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan fungsi Bab 11 dan menjadi jembatan. Sumber: MIT OpenCourseWare 18.100A, *Notes: Series of Functions*, uji Weierstrass dan turunan per suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa keseragaman tiap suku, padahal keseragaman yang diperlukan pada jumlah bagiannya.</p>

  </details>

  <details>
  <summary><h3>B. Uji Weierstrass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji Weierstrass untuk membuktikan keseragaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas suku</li>
    <li>Deret bilangan konvergen</li>
    <li>Keseragaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Weierstrass menyatakan bahwa bila setiap suku deret fungsi dibatasi oleh suku deret bilangan yang konvergen, maka deret fungsinya konvergen seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari batas tiap sukunya, tunjukkan deret batasnya konvergen.</li>
    <li>Simpulkan keseragamannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret fungsi dengan suku dibatasi satu per dua pangkat n konvergen seragam karena deret batasnya konvergen. Latihan: periksa syarat uji untuk deret dengan batas satu per n kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lain seperti uji Dirichlet; uji Weierstrass dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat utama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §9.2 deret fungsi dan uji Weierstrass.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas yang bergantung pada titik sehingga keseragamannya tidak terbukti.</p>

  </details>

  <details>
  <summary><h3>C. Kekontinuan jumlah deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jumlah deret seragam fungsi kontinu tetap kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku kontinu</li>
    <li>Keseragaman</li>
    <li>Pemindahan limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila setiap suku deret fungsi kontinu dan deretnya konvergen seragam, jumlahnya kontinu. Kesimpulan itu diperoleh dengan memindahkan limit ke dalam jumlah memakai keseragaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kekontinuan tiap sukunya, periksa keseragamannya.</li>
    <li>Pindahkan limitnya ke dalam jumlah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah deret pangkat yang konvergen seragam pada selang tertutup di dalam jari-jarinya tetap kontinu. Latihan: periksa kekontinuan jumlah deret yang konvergen seragam pada selang nol sampai satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan pada titik ujung jari-jari; selang tertutup di dalamnya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan kekontinuan Bab 11. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §6.4 deret fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan limit ke dalam jumlah tanpa memeriksa keseragamannya.</p>

  </details>

  <details>
  <summary><h3>D. Turunan per suku dan syaratnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat yang membolehkan turunan per suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseragaman turunan</li>
    <li>Konvergensi di satu titik</li>
    <li>Hipotesis selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan per suku dibolehkan bila deret turunannya konvergen seragam pada selang dan deret aslinya konvergen di paling sedikit satu titik. Kedua syarat itu perlu dinyatakan bersama hipotesis selangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa keseragaman deret turunannya, periksa konvergensi di satu titik.</li>
    <li>Simpulkan turunan per sukunya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret pangkat dapat diturunkan per suku di dalam jari-jari kekonvergenannya. Latihan: periksa syarat turunan per suku untuk deret dengan suku fungsi pangkat n dibagi n kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat yang lebih lemah; syarat baku dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi hasil kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan per suku hanya dengan alasan deret aslinya konvergen seragam, tanpa memeriksa deret turunannya.</p>

  </details>

  <details>
  <summary><h3>E. Integral per suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan syarat pengintegralan per suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseragaman deret</li>
    <li>Suku kontinu</li>
    <li>Penukaran limit dan integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengintegralan per suku dibolehkan bila deretnya konvergen seragam dan setiap sukunya kontinu. Keseragaman itulah yang membolehkan penukaran urutan limit dan integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa keseragamannya, periksa kekontinuan sukunya.</li>
    <li>Tukar urutan limit dan integralnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret pangkat dapat diintegralkan per suku di dalam jari-jarinya sehingga diperoleh deret antiturunannya. Latihan: tentukan syarat untuk mengintegralkan deret satu per n kuadrat kali fungsi pangkat n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar; integral pada selang tertutup dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung ke integrabilitas Riemann Bab 14. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §9.2 deret fungsi dan uji Weierstrass.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan limit dan integral tanpa memeriksa keseragamannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Integrabilitas Riemann dan Syarat Keterintegralkan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada fungsi terbatas di selang tertutup. Integral tak wajar dan integral fungsi tak terbatas tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat keterintegralkan Riemann beserta sifat integralnya secara formal, dengan daftar definisi dan kriteria yang dinyatakan tepat pada bab ini.</p>

  <details>
  <summary><h3>A. Partisi dan jumlah atas bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun partisi serta jumlah atas dan bawah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi selang</li>
    <li>Supremum dan infimum tiap bagian</li>
    <li>Jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi membagi selang menjadi bagian-bagian. Jumlah bawah memakai infimum tiap bagian, sedangkan jumlah atas memakai supremumnya, sehingga jumlah bawah tidak pernah melebihi jumlah atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun partisinya, tentukan infimum dan supremum tiap bagian.</li>
    <li>Hitung kedua jumlahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi identitas pada selang nol sampai satu dengan empat bagian memberi jumlah bawah 0,375 dan jumlah atas 0,625. Latihan: hitung kedua jumlah itu untuk fungsi kuadrat dengan empat bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas partisi tak berhingga; partisi berhingga dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kekontinuan Bab 5 dan menjadi definisi pokok. Sumber: MIT OpenCourseWare 18.100A, *Notes: Riemann Integration*, jumlah atas dan bawah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai fungsi di titik ujung, bukan infimum dan supremum bagian, sehingga jumlahnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Definisi integral Riemann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi integral Riemann melalui supremum dan infimum jumlah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral bawah</li>
    <li>Integral atas</li>
    <li>Kesamaan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral bawah adalah supremum semua jumlah bawah, sedangkan integral atas adalah infimum semua jumlah atas. Fungsi terintegralkan bila kedua nilai itu sama, dan nilai bersamanya menjadi integralnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung integral bawah dan atasnya, bandingkan.</li>
    <li>Simpulkan keterintegralkannya beserta nilainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi konstan bernilai dua pada selang nol sampai satu memiliki kedua nilai sama dengan dua. Latihan: tentukan integral bawah dan atas fungsi tangga sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral yang nilainya tak hingga; fungsi terbatas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi definisi utama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.1 integral Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keterintegralkan dari satu partisi saja tanpa membandingkan kedua integralnya.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria keterintegralkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai kriteria keterintegralkan Riemann.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih jumlah</li>
    <li>Kurang dari epsilon</li>
    <li>Partisi yang sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi terbatas terintegralkan bila untuk setiap epsilon positif ada partisi yang membuat selisih jumlah atas dan bawahnya kurang dari epsilon. Kriteria itu dipakai sebagai alat bukti utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil epsilon, pilih partisi yang membuat selisihnya kecil.</li>
    <li>Simpulkan keterintegralkannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi kontinu pada selang tertutup memenuhi kriteria itu karena selisihnya dapat dibuat kecil dengan partisi cukup halus. Latihan: periksa kriteria untuk fungsi yang melompat di satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti bahwa kekontinuan cukup secara panjang; kriteria dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alat bukti. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §7.2 kriteria keterintegralkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih partisi untuk satu epsilon saja lalu menyimpulkan berlaku untuk semua epsilon.</p>

  </details>

  <details>
  <summary><h3>D. Kelas fungsi yang terintegralkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan kelas fungsi yang terintegralkan Riemann.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kontinu</li>
    <li>Fungsi monoton</li>
    <li>Fungsi dengan banyak lompatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kontinu pada selang tertutup terintegralkan, demikian pula fungsi monoton. Fungsi dengan sejumlah hingga lompatan juga terintegralkan, sedangkan fungsi dengan lompatan tak hingga banyaknya perlu pemeriksaan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kelas fungsinya, tentukan apakah kriteria terpenuhi.</li>
    <li>Simpulkan keterintegralkannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tangga dengan dua nilai terintegralkan meskipun tidak kontinu. Latihan: periksa keterintegralkan fungsi yang melompat di setiap bilangan rasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas karakterisasi lengkap himpunan titik ketidakkontinuan; kelas fungsi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi penerapan kriteria. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 jumlah Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak terintegralkan hanya karena fungsi itu tidak kontinu.</p>

  </details>

  <details>
  <summary><h3>E. Sifat integral dan statusnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan sifat integral beserta status pembuktiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelinearan</li>
    <li>Keterbatasan</li>
    <li>Keterbandingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral bersifat linear, terbatas oleh panjang selang dikali batas fungsinya, dan mempertahankan ketaksamaan. Sifat-sifat itu dibuktikan dari definisi jumlah atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar sifatnya, tandai status pembuktiannya.</li>
    <li>Pakai sifat yang sudah terbukti.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keterbatasan integral fungsi bernilai paling besar dua pada selang panjang satu memberi nilai paling besar dua. Latihan: buktikan sifat kelinearan untuk fungsi konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sifat pada selang tak terbatas; selang tertutup dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke teorema dasar kalkulus Bab 15. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.1 integral Riemann.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat keterbandingan tanpa memeriksa tanda fungsinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teorema Dasar Kalkulus: Bukti dari Sifat Kelengkapan</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada fungsi kontinu di selang tertutup. Perluasan ke fungsi yang terintegralkan tetapi tidak kontinu hanya disebut sebagai catatan.</p>

<p><strong>Catatan:</strong> Bab ini membuktikan kedua bagian teorema dasar kalkulus dari landasan yang sudah dibangun, yaitu kelengkapan, kekontinuan, dan integrabilitas Riemann.</p>

  <details>
  <summary><h3>A. Fungsi akumulasi dan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bagian pertama teorema dasar kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi akumulasi</li>
    <li>Hasil bagi beda</li>
    <li>Nilai di titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian pertama menyatakan bahwa fungsi akumulasi dari fungsi kontinu terdiferensiasi dan turunannya sama dengan fungsi aslinya. Pembuktiannya menaksir hasil bagi bedanya dengan nilai fungsi di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun fungsi akumulasinya, taksir hasil bagi bedanya, gunakan kekontinuan fungsinya.</li>
    <li>Simpulkan turunannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi akumulasi dari fungsi identitas memiliki turunan yang sama dengan fungsi identitas itu. Latihan: tentukan turunan fungsi akumulasi dari fungsi kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi akumulasi dengan batas bawah berubah; batas bawah tetap dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan integrabilitas Bab 14 dan menjadi bagian pertama teorema. Sumber: MIT OpenCourseWare 18.100A, *Notes: Fundamental Theorem*, kedua bagian teorema dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir hasil bagi beda dengan nilai fungsi di titik ujung, bukan di titik dalam selangnya.</p>

  </details>

  <details>
  <summary><h3>B. Bagian kedua dan pemakaian antiturunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bagian kedua teorema dasar kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan</li>
    <li>Selisih nilai ujung</li>
    <li>Pembuktian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian kedua menyatakan bahwa integral fungsi kontinu sama dengan selisih nilai antiturunannya di kedua ujung selang. Pembuktiannya memakai bagian pertama dan akibat bahwa dua antiturunan hanya berbeda konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil antiturunannya, gunakan akibat selisih konstan.</li>
    <li>Hitung selisih nilai di kedua ujungnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral fungsi identitas dari nol sampai satu bernilai setengah, sesuai selisih nilai antiturunannya. Latihan: hitung integral fungsi kuadrat dari nol sampai dua dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang sulit dicari; kasus elementer dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan akibat Bab 10. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.3 teorema dasar kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih dengan urutan terbalik sehingga tandanya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan pada kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri ketergantungan teorema dasar kalkulus pada kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai bukti</li>
    <li>Teorema perantara</li>
    <li>Akar kelengkapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema dasar kalkulus bergantung pada integrabilitas, kekontinuan, teorema nilai ekstrem, dan akhirnya kelengkapan. Penelusuran rantai itu menunjukkan bahwa hasil akhir kalkulus berdiri di atas aksioma pertama buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar teorema perantaranya, susun urutannya.</li>
    <li>Hubungkan dengan kelengkapan sebagai akarnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian pertama bergantung pada kriteria keterintegralkan dan kekontinuan seragam pada selang tertutup. Latihan: susun rantai untuk bagian kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh rantai secara rinci; urutan utamanya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta Bab 1. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §7.5 teorema dasar kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema nilai antara untuk membuktikan kelengkapan sehingga rantainya melingkar.</p>

  </details>

  <details>
  <summary><h3>D. Pemakaian pada perhitungan integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai teorema dasar kalkulus untuk menghitung integral secara sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiturunan elementer</li>
    <li>Batas selang</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan integral dengan antiturunan menjadi sah karena teorema dasar kalkulus. Hasilnya diperiksa dengan menaksir nilainya lewat jumlah atas dan bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari antiturunannya, hitung selisihnya di kedua ujung.</li>
    <li>Periksa dengan taksiran jumlah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral fungsi kuadrat dari nol sampai satu bernilai sepertiga, terletak antara jumlah bawah 0,21875 dan jumlah atas 0,46875 dengan empat bagian. Latihan: periksa integral fungsi identitas dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teknik integrasi lanjutan; antiturunan elementer dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi penerapan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.3 teorema dasar kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai antiturunan yang turunannya bukan fungsi aslinya sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>E. Batas teorema dan catatan perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan batas teorema dasar kalkulus yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kontinu</li>
    <li>Selang tertutup</li>
    <li>Perluasan yang tidak dibahas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema yang dibuktikan dibatasi pada fungsi kontinu di selang tertutup. Perluasan ke fungsi yang terintegralkan tetapi tidak kontinu hanya disebut sebagai catatan tanpa bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa syarat fungsinya, periksa selangnya.</li>
    <li>Tentukan apakah teoremanya berlaku.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi dengan satu lompatan masih terintegralkan, tetapi bagian pertama teorema tidak berlaku di titik lompatan. Latihan: sebutkan dua syarat yang tidak boleh dilanggar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan perluasan itu; batasnya yang ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §7.3 teorema dasar kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bagian pertama teorema pada fungsi yang tidak kontinu di titik yang diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Penulisan Bukti dan Notasi Analisis</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada kekeliruan penulisan dan logika bukti. Kekeliruan aritmetika biasa tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada penulisan bukti analisis, mulai dari urutan kuantor yang tertukar sampai epsilon yang tidak konsisten.</p>

  <details>
  <summary><h3>A. Urutan kuantor yang tertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghindari penukaran urutan kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap</li>
    <li>Ada</li>
    <li>Ketergantungan peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menukar urutan dua kuantor mengubah arti pernyataan secara menyeluruh. Pernyataan dengan delta yang boleh bergantung pada epsilon tidak sama dengan pernyataan dengan delta yang berlaku untuk semua epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis pernyataannya, tandai urutan kuantornya.</li>
    <li>Periksa peubah mana yang boleh bergantung pada peubah lain.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: definisi kekontinuan seragam berbeda dari kekontinuan biasa justru pada urutan dua kuantornya. Latihan: tulis kedua definisi itu berdampingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas logika orde pertama secara formal; pemeriksaan urutan kuantor dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi limit Bab 3 dan menjadi kekeliruan pertama. Sumber: MIT OpenCourseWare 18.100A, *Notes: Writing Proofs*, kesalahan kuantor dan epsilon.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca definisi dari belakang sehingga urutan kuantornya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Epsilon yang tidak konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga konsistensi epsilon sepanjang bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Epsilon sebarang</li>
    <li>Pembagian epsilon</li>
    <li>Satu nilai untuk satu tujuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu bukti, epsilon harus dinyatakan sebarang di awal dan tidak boleh diganti nilai tertentu di tengah. Bila epsilon dibagi menjadi beberapa bagian, pembagiannya harus dijumlahkan kembali dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan epsilon sebarang, catat setiap pembagiannya.</li>
    <li>Periksa jumlahnya kembali menjadi epsilon.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membagi epsilon menjadi dua untuk dua suku menuntut masing-masing suku kurang dari setengah epsilon. Latihan: periksa konsistensi epsilon pada bukti jumlah tiga suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan epsilon terkecil; konsistensi pemakaiannya yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan penulisan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti epsilon sebarang dengan nilai satu di tengah bukti.</p>

  </details>

  <details>
  <summary><h3>C. Mengandaikan yang hendak dibuktikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pengandaian atas kesimpulan yang hendak dibuktikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah implikasi</li>
    <li>Cara tak langsung</li>
    <li>Pemeriksaan alur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti yang mengandaikan kesimpulannya sendiri tidak sah karena tidak memberi informasi baru. Bukti tak langsung yang sah mengandaikan penolakan kesimpulan untuk memperoleh pertentangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis hipotesisnya, tulis kesimpulannya.</li>
    <li>Periksa bahwa yang diandaikan bukan kesimpulan itu sendiri.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan ketunggalan dengan mengandaikan titiknya tunggal tidak membuktikan apa pun. Latihan: susun bukti tak langsung ketunggalan yang sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh jenis bukti; dua bentuk yang lazim dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan ketiga. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), catatan kesalahan lazim pada latihan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandaikan penolakan hipotesis, bukan penolakan kesimpulan, pada bukti tak langsung.</p>

  </details>

  <details>
  <summary><h3>D. Notasi ketaksamaan dan himpunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai notasi ketaksamaan dan himpunan secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan tegas</li>
    <li>Selang terbuka dan tertutup</li>
    <li>Notasi supremum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan notasi lazim adalah memakai ketaksamaan tegas pada tempat yang menuntut tak tegas, atau menulis selang terbuka untuk himpunan yang memuat titik ujungnya. Ketelitian notasi menentukan kebenaran pernyataan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa setiap ketaksamaan, periksa keanggotaan titik ujungnya.</li>
    <li>Perbaiki notasinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan Dedekind menuntut ketaksamaan tegas agar tidak memiliki unsur terbesar. Latihan: perbaiki notasi selang yang seharusnya memuat titik ujung kirinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi lanjutan seperti limit superior; notasi dasar dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi kekeliruan keempat. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan notasi ketaksamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis supremum sebagai unsur terbesar himpunan sehingga keberadaannya diandaikan tercapai.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan dari contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bukti umum dari pemeriksaan contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh bukan bukti</li>
    <li>Peran contoh</li>
    <li>Pernyataan berkuantor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan berkuantor universal tidak dapat dibuktikan dengan beberapa contoh, tetapi dapat dibantah dengan satu contoh penyangkal. Pembedaan itu sering terlewat pada latihan bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bentuk pernyataannya, tentukan apakah contoh cukup.</li>
    <li>Susun bukti umum atau contoh penyangkal sesuai kebutuhan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa keseragaman pada tiga fungsi tidak membuktikan keseragaman semua fungsi. Latihan: bantah satu pernyataan dengan contoh penyangkal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas heuristik penemuan bukti; kedudukan contoh yang ditegaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke latihan pembuktian Bab 17. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan penulisan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pernyataan universal dari pemeriksaan beberapa kasus khusus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Pembuktian: Kelengkapan dan Supremum</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada himpunan bagian bilangan real yang terbatas. Himpunan tak terbatas hanya dipakai sebagai pembanding.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembuktian berbasis supremum, infimum, dan sifat kelengkapan dengan pola bukti yang baku dan pemeriksaan yang ketat.</p>

  <details>
  <summary><h3>A. Pola bukti supremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalani pola bukti supremum secara baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua langkah</li>
    <li>Batas atas</li>
    <li>Sifat epsilon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola bukti supremum selalu terdiri atas dua langkah: menunjukkan bilangan itu batas atas, lalu menunjukkan tidak ada batas atas yang lebih kecil dengan memakai sifat epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan batas atasnya, ambil epsilon sebarang, pilih anggota himpunan yang melewati bilangan dikurangi epsilon.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan satu sebagai supremum himpunan satu dikurangi satu per n menuntut pemilihan n yang cukup besar. Latihan: buktikan supremum himpunan satu per n adalah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas supremum himpunan yang tidak ada; himpunan terbatas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 1 dan Bab 4 serta menjadi pola pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan supremum dan infimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah pertama sehingga hanya terbukti tidak ada batas atas yang lebih besar.</p>

  </details>

  <details>
  <summary><h3>B. Bukti infimum dengan pencerminan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan klaim infimum dengan memindahkannya ke supremum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencerminan tanda</li>
    <li>Supremum hasil</li>
    <li>Kembali ke infimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim tentang infimum dipindahkan menjadi klaim tentang supremum himpunan yang dicerminkan tandanya. Pola itu menghindari penulisan ulang bukti yang serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cerminkan himpunannya, buktikan supremumnya dengan pola baku.</li>
    <li>Kembalikan tandanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: infimum himpunan satu per n adalah nol, dibuktikan lewat supremum himpunan negatifnya. Latihan: buktikan infimum himpunan satu ditambah satu per n adalah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti langsung infimum; pencerminan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pola kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan batas himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik arah ketaksamaan saat mencerminkan sehingga klaimnya berubah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan kerapatan rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan klaim kerapatan rasional pada kasus konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua bilangan</li>
    <li>Penyebut besar</li>
    <li>Pembilang terkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim kerapatan pada kasus konkret dibuktikan dengan memilih penyebut yang cukup besar, lalu memilih pembilang terkecil yang menempatkan pecahannya di antara kedua bilangan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan kedua bilangannya, pilih penyebut dengan Archimedes, tentukan pembilangnya.</li>
    <li>Periksa ketaksamaannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di antara akar dua dan akar dua ditambah seperseribu terdapat pecahan dengan penyebut seribu. Latihan: cari rasional di antara sepertiga dan 0,334.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hampiran terbaik; keberadaan satu rasional yang dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan kerapatan Bab 2. Sumber: MIT OpenCourseWare 18.100A, *Problem Sets*, latihan kelengkapan dan kerapatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembilang tanpa memeriksa kedua sisi ketaksamaannya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan sifat Archimedes</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat Archimedes dalam bukti konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan real</li>
    <li>Bilangan asli lebih besar</li>
    <li>Pemilihan indeks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Archimedes dipakai untuk memilih bilangan asli yang melebihi suatu bilangan real. Pemilihan itu menjadi langkah awal pada banyak bukti limit dan kerapatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan bilangan realnya, pilih bilangan asli yang melebihinya.</li>
    <li>Pakai pilihan itu pada langkah berikutnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membuktikan satu per n kurang dari seperseribu cukup dipilih n lebih besar daripada seribu. Latihan: pilih n yang membuat satu per n kurang dari satu per sejuta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bilangan asli terkecil yang memenuhi; keberadaannya yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan sifat Archimedes Bab 2. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §1.3 dan §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bilangan asli tanpa dasar sehingga keberadaannya tidak terjamin.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan bukti latihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bukti latihan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedua langkah</li>
    <li>Kuantor</li>
    <li>Epsilon konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan bukti supremum mencakup kelengkapan dua langkahnya, ketepatan urutan kuantornya, dan konsistensi pemakaian epsilon. Ketiga hal itu menangkap kekeliruan yang paling sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kedua langkahnya, periksa urutan kuantornya.</li>
    <li>Periksa konsistensi epsilonnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti yang hanya menunjukkan batas atas belum membuktikan supremum. Latihan: periksa bukti Latihan Subbab A dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke latihan limit Bab 18. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan supremum dan infimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima bukti yang hanya memuat satu dari dua langkah yang diperlukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Pembuktian: Batas dan Kekontinuan Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada fungsi elementer dan titik berhingga. Limit di tak hingga hanya dipakai sebagai pembanding.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembuktian limit dan kekontinuan langsung dari definisi epsilon-delta dengan pola penaksiran yang baku.</p>

  <details>
  <summary><h3>A. Pola bukti limit linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan limit fungsi linear dari definisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran selisih</li>
    <li>Pemilihan delta</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi linear, selisih nilai fungsi terhadap limitnya sebanding dengan jarak titiknya. Karena itu delta dapat dipilih sebesar epsilon dibagi kemiringannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Taksir selisihnya, pilih delta yang sesuai.</li>
    <li>Periksa bahwa syaratnya terpenuhi untuk semua titik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi dua x ditambah satu menuju tiga di titik satu menuntut delta sebesar setengah epsilon. Latihan: buktikan limit fungsi tiga x dikurangi dua di titik dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang kemiringannya nol; fungsi linear tak konstan dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi limit Bab 3 dan menjadi pola pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan limit dan kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih delta tanpa memeriksa bahwa taksirannya berlaku untuk semua titik di lingkungannya.</p>

  </details>

  <details>
  <summary><h3>B. Pola bukti limit kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan limit fungsi kuadratik dengan pembatasan delta lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas delta awal</li>
    <li>Faktor jarak</li>
    <li>Pemilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi kuadratik, selisihnya memuat faktor jarak dan faktor lain yang harus dibatasi. Pembatasan dilakukan dengan memilih delta lebih kecil daripada satu terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Batasi delta lebih dahulu, taksir faktor lainnya.</li>
    <li>Pilih delta akhir yang memenuhi epsilon.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi kuadrat di titik satu menuntut pembatasan delta menjadi paling besar satu agar faktornya terbatas oleh tiga. Latihan: buktikan limit fungsi kuadrat di titik dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi berderajat lebih tinggi; derajat dua dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pola kedua. Sumber: MIT OpenCourseWare 18.100A, *Problem Sets*, latihan epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih delta besar tanpa membatasi faktor lainnya sehingga taksirannya tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>C. Bukti kekontinuan di satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kekontinuan fungsi di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi limit</li>
    <li>Nilai fungsi</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan di satu titik dibuktikan dengan menunjukkan bahwa limit fungsinya di titik itu sama dengan nilai fungsinya. Buktinya memakai pola limit yang sama dengan tambahan pemeriksaan nilainya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buktikan limitnya, periksa nilai fungsinya di titik itu.</li>
    <li>Bandingkan keduanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi nilai mutlak kontinu di nol meskipun tidak terdiferensiasi di sana. Latihan: buktikan kekontinuan fungsi akar di titik satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan seragam; kekontinuan di satu titik dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta Bab 5. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §4.2 sampai §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kekontinuan dari adanya limit tanpa memeriksa nilai fungsinya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti ketidakkontinuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu fungsi tidak kontinu di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penolakan definisi</li>
    <li>Pilihan epsilon</li>
    <li>Titik penyangkal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakkontinuan dibuktikan dengan menolak definisi: memilih satu epsilon yang tidak dapat dipenuhi oleh delta mana pun, lalu menunjukkan titik penyangkalnya untuk setiap delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih epsilon yang sesuai, ambil delta sebarang, tunjukkan titik penyangkalnya.</li>
    <li>Simpulkan ketidakkontinuannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tangga yang melompat di nol tidak kontinu di titik itu karena selisihnya tetap satu. Latihan: buktikan ketidakkontinuan fungsi satu per x di nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jenis ketidakkontinuan; bukti penolakan yang dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan penolakan definisi Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan limit formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih epsilon yang masih dapat dipenuhi sehingga penolakannya gagal.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan bukti limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bukti limit secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Epsilon sebarang</li>
    <li>Ketergantungan delta</li>
    <li>Konsistensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan bukti limit mencakup pernyataan epsilon sebarang, ketergantungan delta yang sah, dan konsistensi pemakaiannya. Ketiganya menangkap kekeliruan yang paling sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa pernyataan epsilonnya, periksa ketergantungan deltanya.</li>
    <li>Periksa konsistensi pemakaiannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti yang memilih delta lebih besar daripada satu pada kasus kuadratik tidak sah bila tidak dibatasi lebih dahulu. Latihan: periksa bukti Latihan Subbab B dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke latihan turunan Bab 19. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan limit dan kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima bukti dengan delta yang bergantung pada titik yang diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Pembuktian: Turunan dan Teorema Nilai Rata-Rata</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada fungsi elementer yang terdiferensiasi. Turunan fungsi implisit dan turunan orde tinggi tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembuktian turunan dari definisi serta penerapan teorema Rolle dan teorema nilai rata-rata beserta akibatnya.</p>

  <details>
  <summary><h3>A. Bukti turunan dari definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan turunan fungsi elementer dari definisinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil bagi beda</li>
    <li>Penyederhanaan</li>
    <li>Limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian turunan dimulai dengan menyusun hasil bagi beda, lalu menyederhanakannya sehingga limitnya dapat dihitung tanpa bentuk tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun hasil bagi bedanya, sederhanakan dengan aljabar, hitung limitnya.</li>
    <li>Tulis hasilnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan fungsi kuadrat di titik dua diperoleh dari hasil bagi beda yang tereduksi menjadi empat. Latihan: buktikan turunan fungsi kebalikan dari definisinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang turunannya hanya ada di sebagian titik; fungsi elementer dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi turunan Bab 9 dan menjadi pola pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan turunan dan teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan jarak yang menuju nol tanpa mengambil limitnya sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan teorema Rolle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema Rolle pada fungsi konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga syarat</li>
    <li>Titik turunan nol</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan teorema Rolle menuntut pemeriksaan ketiga syaratnya: kontinu pada selang tertutup, terdiferensiasi di dalamnya, dan bernilai sama di kedua ujung. Setelah itu titik dengan turunan nol dapat dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa ketiga syaratnya, tentukan titik dengan turunan nol.</li>
    <li>Periksa letaknya di dalam selang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi yang bernilai nol di nol dan di dua memiliki titik turunan nol di satu. Latihan: tentukan titik itu untuk fungsi yang bernilai sama di satu dan tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan turunan tak hingga; fungsi terdiferensiasi dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan teorema Rolle Bab 10 dan menjadi penerapan. Sumber: MIT OpenCourseWare 18.100A, *Problem Sets*, latihan teorema Rolle.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari titik turunan nol tanpa memeriksa syarat nilai sama di kedua ujung.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan teorema nilai rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema nilai rata-rata untuk menaksir perubahan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju rata-rata</li>
    <li>Titik dengan laju sesaat sama</li>
    <li>Taksiran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai rata-rata menyatakan bahwa laju sesaat di suatu titik sama dengan laju rata-rata pada selangnya. Akibatnya perubahan fungsi dapat ditaksir dari batas turunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung laju rata-ratanya, cari titik dengan laju sesaat sama.</li>
    <li>Pakai batas turunannya untuk menaksir perubahan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi dengan turunan paling besar dua pada selang panjang satu berubah paling banyak dua. Latihan: taksir perubahan fungsi dengan turunan paling besar lima pada selang panjang dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema Taylor; taksiran orde satu dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan teorema nilai rata-rata Bab 10. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §5.2 dan §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas turunan di satu titik untuk seluruh selang sehingga taksirannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Akibat kemonotonan dan ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai akibat teorema nilai rata-rata untuk membuktikan ketaksamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda turunan</li>
    <li>Nilai di satu titik</li>
    <li>Ketaksamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan antara dua fungsi dibuktikan dengan memeriksa tanda selisihnya melalui turunannya. Bila turunan selisihnya bertanda tertentu dan nilainya nol di satu titik, ketaksamaannya berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun selisih kedua fungsinya, periksa tanda turunannya, periksa nilai di satu titik.</li>
    <li>Simpulkan ketaksamaannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi eksponensial melebihi satu ditambah peubahnya untuk peubah positif, dibuktikan dari tanda turunan selisihnya. Latihan: buktikan ketaksamaan serupa untuk fungsi logaritma.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketaksamaan yang berganti tanda; ketaksamaan pada satu selang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan akibat kemonotonan Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa tanda turunan tanpa memeriksa nilai selisih di satu titik sehingga konstantanya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan bukti turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bukti turunan dan teorema nilai rata-rata secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dipakai</li>
    <li>Syarat teorema</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan bukti turunan mencakup penggunaan definisi yang tepat, pemeriksaan syarat teorema, dan pemeriksaan hasil terhadap nilai yang sudah diketahui. Ketiganya menangkap kekeliruan yang sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa definisi yang dipakai, periksa syarat teoremanya.</li>
    <li>Bandingkan hasilnya dengan nilai yang diketahui.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai teorema nilai rata-rata pada fungsi yang tidak kontinu di satu titik tidak sah. Latihan: periksa bukti Latihan Subbab C dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke latihan deret Bab 20. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan turunan dan teorema nilai rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima bukti yang memakai teorema tanpa memeriksa seluruh syaratnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Latihan Pembuktian: Deret dan Integrabilitas</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada deret bilangan real dan fungsi terbatas pada selang tertutup. Integral tak wajar tidak dibahas.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembuktian kekonvergenan deret dan keterintegralkan fungsi dengan kriteria yang sudah dibuktikan pada bab sebelumnya.</p>

  <details>
  <summary><h3>A. Bukti kekonvergenan dengan perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kekonvergenan deret dengan perbandingan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret pembanding</li>
    <li>Ketaksamaan suku</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian kekonvergenan dengan perbandingan menuntut deret pembanding yang kekonvergenannya sudah diketahui, lalu ketaksamaan suku yang menunjukkan suku deret lebih kecil daripada suku pembandingnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih deret pembanding, tunjukkan ketaksamaannya.</li>
    <li>Simpulkan kekonvergenan deretnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret satu per n kuadrat dikurangi n berhingga jumlahnya dan dapat dibandingkan dengan deret satu per n kuadrat yang berjumlah sekitar 1,6449. Latihan: buktikan kekonvergenan deret satu per n pangkat tiga ditambah satu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret dengan suku berganti tanda; deret positif dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret Bab 12 dan menjadi pola pertama. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan deret dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dengan deret yang lebih kecil sehingga kesimpulannya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Bukti divergen deret harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa deret harmonik divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku</li>
    <li>Batas bawah</li>
    <li>Pertumbuhan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi deret harmonik dibuktikan dengan mengelompokkan sukunya menjadi blok dengan jumlah tetap di atas setengah. Karena jumlahnya tumbuh tanpa batas, deretnya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan sukunya, tunjukkan tiap blok berjumlah paling sedikit setengah.</li>
    <li>Simpulkan divergensinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah sepuluh suku pertama deret harmonik sekitar 2,9290 dan terus tumbuh perlahan. Latihan: buktikan bahwa jumlah seratus suku pertama melebihi lima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju pertumbuhan secara rinci; divergensinya yang dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan syarat perlu Bab 12. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §2.7 dan §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari suku yang tidak menuju nol, padahal suku harmonik menuju nol.</p>

  </details>

  <details>
  <summary><h3>C. Bukti kekonvergenan mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa deret konvergen mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak suku</li>
    <li>Perbandingan</li>
    <li>Kebergantian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekonvergenan mutlak dibuktikan dengan menunjukkan deret nilai mutlaknya konvergen. Setelah itu kebergantian suku dibolehkan tanpa mengubah nilai jumlahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun deret nilai mutlaknya, buktikan kekonvergenannya.</li>
    <li>Simpulkan kebergantian sukunya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret berganti tanda satu per n kuadrat konvergen mutlak sehingga pengaturan ulang sukunya tidak mengubah nilainya. Latihan: buktikan kekonvergenan mutlak deret satu per n faktorial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema pengaturan ulang secara rinci; kebergantian dipakai sebagai akibat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan kekonvergenan mutlak Bab 12. Sumber: MIT OpenCourseWare 18.100A, *Problem Sets*, latihan kriteria keterintegralkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kekonvergenan mutlak dari konvergensi deret berganti tandanya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti keterintegralkan dengan kriteria</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keterintegralkan fungsi dengan kriteria epsilon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi yang dipilih</li>
    <li>Selisih jumlah</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterintegralkan dibuktikan dengan memilih partisi yang membuat selisih jumlah atas dan bawahnya kurang dari epsilon. Pemilihan partisi biasanya memanfaatkan keteraturan fungsi seperti kemonotonan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil epsilon, pilih partisi yang sesuai, hitung selisih jumlahnya.</li>
    <li>Simpulkan keterintegralkannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi monoton pada selang tertutup memenuhi kriteria dengan partisi terbagi rata yang cukup halus. Latihan: buktikan keterintegralkan fungsi tangga sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan titik ketidakkontinuan tak hingga; kelas sederhana dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kriteria Bab 14 dan menjadi pola kedua. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), latihan deret dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih partisi untuk satu epsilon lalu menyimpulkan berlaku untuk semua epsilon.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan deret dan integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan deret dengan integral untuk menaksir jumlah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan integral</li>
    <li>Taksiran sisa</li>
    <li>Pemeriksaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah deret dengan suku menurun dapat ditaksir dengan integral fungsi yang bersesuaian. Taksiran itu memberi batas atas dan bawah bagi sisa deretnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun integral pembandingnya, taksir sisanya.</li>
    <li>Periksa batas atas dan bawahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisa deret satu per n kuadrat setelah sepuluh suku terletak di antara integral berikutnya. Latihan: taksir sisa deret satu per n pangkat tiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji integral secara formal; taksiran sisa dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta integral Bab 14. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), latihan deret dan integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai integral fungsi yang tidak menurun sehingga taksirannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan bukti deret dan integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bukti deret dan integral secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rujukan teorema</li>
    <li>Syarat terpenuhi</li>
    <li>Kesimpulan sesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan bukti mencakup rujukan teorema yang tepat, pemenuhan seluruh syaratnya, dan kesesuaian kesimpulan dengan yang hendak dibuktikan. Ketiganya menangkap kekeliruan yang sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa rujukannya, periksa syaratnya.</li>
    <li>Bandingkan kesimpulannya dengan klaimnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai uji perbandingan pada deret dengan suku negatif tidak sah tanpa memeriksa tandanya. Latihan: periksa bukti Latihan Subbab A dengan daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat; pemeriksaan tangan dilatih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan menyambung ke tinjauan rantai Bab 21. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), latihan §2.7 dan §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima bukti yang menyimpulkan lebih banyak daripada yang dijamin teoremanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Tinjauan Rantai: Dari Aksioma Kelengkapan ke Teorema Kalkulus</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat merangkum dan tidak memperkenalkan teorema baru. Pembuktian tiap mata rantai ada pada babnya masing-masing.</p>

<p><strong>Catatan:</strong> Bab ini menyusun urutan ketergantungan seluruh teorema dari aksiomatisasi sampai teorema inti kalkulus dalam satu rantai yang dapat ditelusuri.</p>

  <details>
  <summary><h3>A. Akar rantai: kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan kelengkapan sebagai akar seluruh rantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma</li>
    <li>Hasil konstruksi</li>
    <li>Semua bergantung padanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan menjadi akar rantai karena semua teorema berikutnya bergantung padanya, baik langsung maupun melalui teorema perantara. Kelengkapan sendiri diterima sebagai hasil konstruksi pada Bab 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tandai kelengkapan sebagai akar, daftar teorema yang bergantung langsung padanya.</li>
    <li>Hubungkan dengan mata rantai berikutnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai ekstrem bergantung langsung pada kelengkapan melalui supremum. Latihan: sebutkan dua teorema lain yang bergantung langsung padanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konstruksi lain; potongan Dedekind yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 1 dan menjadi titik awal tinjauan. Sumber: MIT OpenCourseWare 18.100A, *Summary Notes*, urutan teorema dari kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teorema nilai antara sebagai akar sehingga rantainya melingkar.</p>

  </details>

  <details>
  <summary><h3>B. Mata rantai pertama: supremum dan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan supremum dan selang bersarang dalam rantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Supremum</li>
    <li>Jaminan selang</li>
    <li>Penerus ke kekontinuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Supremum dan jaminan selang bersarang merupakan mata rantai pertama. Keduanya meneruskan kelengkapan menjadi alat bukti bagi teorema kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tempatkan supremum dan jaminan selang.</li>
    <li>Hubungkan dengan teorema kekontinuan di atasnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jaminan selang bersarang dipakai membuktikan teorema nilai antara. Latihan: sebutkan teorema lain yang memakai jaminan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian tiap mata rantai; urutannya yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan Bab 2 serta Bab 4. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), ringkasan ketergantungan teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan jaminan selang bersarang sesudah teorema yang memakainya.</p>

  </details>

  <details>
  <summary><h3>C. Mata rantai kedua: kekontinuan dan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan teorema kekontinuan dan turunan dalam rantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema nilai antara</li>
    <li>Teorema nilai ekstrem</li>
    <li>Teorema nilai rata-rata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai antara dan teorema nilai ekstrem berdiri di atas jaminan selang, sedangkan teorema nilai rata-rata berdiri di atas teorema nilai ekstrem dan definisi turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun urutannya, hubungkan tiap teorema dengan yang di bawahnya.</li>
    <li>Tandai ketergantungannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema Rolle bergantung pada teorema nilai ekstrem, lalu teorema nilai rata-rata bergantung pada Rolle. Latihan: susun rantai untuk akibat kemonotonan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh akibat teorema nilai rata-rata; rantai utamanya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan Bab 5 sampai Bab 10. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §1.1 dan peta ketergantungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teorema Rolle di bawah teorema nilai ekstrem padahal Rolle bergantung padanya.</p>

  </details>

  <details>
  <summary><h3>D. Mata rantai ketiga: deret dan integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan deret dan integral dalam rantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria keterintegralkan</li>
    <li>Teorema dasar kalkulus</li>
    <li>Keseragaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria keterintegralkan berdiri di atas kekontinuan, sedangkan teorema dasar kalkulus berdiri di atas kriteria itu dan akibat antiturunan. Keseragaman barisan dan deret fungsi menambah mata rantai bagi deret fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tempatkan kriteria, teorema dasar, dan keseragaman dalam urutan yang benar.</li>
    <li>Hubungkan dengan klaim akhirnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema dasar kalkulus bagian kedua bergantung pada bagian pertama dan akibat selisih antiturunan. Latihan: tempatkan kekonvergenan seragam pada rantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh teorema deret; mata rantai utamanya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan Bab 11 sampai Bab 15. Sumber: MIT OpenCourseWare 18.100A, *Summary Notes*, urutan teorema dari kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teorema dasar kalkulus sebelum kriteria keterintegralkan yang menjadi dasarnya.</p>

  </details>

  <details>
  <summary><h3>E. Peta akhir dan klaim puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta akhir rantai beserta klaim puncaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta menyeluruh</li>
    <li>Klaim puncak</li>
    <li>Titik yang masih diterima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta akhir memperlihatkan kelengkapan di akar, supremum dan selang sebagai penerus, lalu kekontinuan, turunan, deret, dan integral, dengan teorema dasar kalkulus sebagai klaim puncaknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun petanya, tandai klaim puncaknya.</li>
    <li>Sebutkan titik yang masih diterima tanpa bukti.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim puncak rantai ini adalah teorema dasar kalkulus dari sifat kelengkapan. Latihan: sebutkan dua titik yang masih diterima tanpa bukti rinci.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh percabangan akibat; peta utamanya dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan menyambung ke peta kepemilikan Bab 22. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), ringkasan ketergantungan teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut seluruh rantai sudah terbukti penuh padahal ada titik yang masih diterima.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Peta Kepemilikan: Landasan Formal dan Batas Cakupannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat pemetaan. Teorema yang diserahkan ke buku lain hanya disebut namanya, bukan dibuktikan di sini.</p>

<p><strong>Catatan:</strong> Bab ini memetakan teorema mana yang menjadi wewenang buku ini dan mana yang diserahkan ke buku teknik, sehingga tidak ada teorema yang dipakai tanpa pemilik yang jelas.</p>

  <details>
  <summary><h3>A. Teorema yang dibuktikan di buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan teorema yang dibuktikan di buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan</li>
    <li>Teorema kekontinuan</li>
    <li>Teorema dasar kalkulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini membuktikan kelengkapan sebagai hasil konstruksi, teorema kekontinuan, teorema nilai rata-rata, kekonvergenan seragam, kriteria keterintegralkan, dan teorema dasar kalkulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar teoremanya, tandai yang dibuktikan.</li>
    <li>Hubungkan dengan bab pembuktiannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai antara dan teorema dasar kalkulus termasuk yang dibuktikan penuh. Latihan: sebutkan dua teorema lain yang termasuk daftar ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema yang dibuktikan sebagian; daftar tegas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rantai Bab 21 dan menjadi sisi pertama peta. Sumber: MIT OpenCourseWare 18.100A, *Syllabus Notes*, cakupan dan batas mata kuliah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut teorema yang sebenarnya diterima sebagai teorema yang dibuktikan.</p>

  </details>

  <details>
  <summary><h3>B. Hasil yang diterima dari buku lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hasil yang diterima dari buku lain tanpa dibuktikan ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma lapangan</li>
    <li>Sifat eksponensial</li>
    <li>Rumus turunan elementer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini menerima aksioma lapangan dan urutan dari buku aljabar, sifat fungsi eksponensial dan logaritma dari buku kalkulus, serta rumus turunan fungsi elementer setelah keberadaannya dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar hasil yang diterima, sebutkan asal buku atau rumpunnya.</li>
    <li>Tandai bahwa hasil itu tidak dibuktikan di sini.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus turunan fungsi sinus dipakai tanpa diturunkan dari definisi pada buku ini. Latihan: sebutkan dua hasil lain yang diterima dari buku kalkulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas isi buku lain; asal hasilnya yang dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi sisi kedua peta. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan cakupan analisis real.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil yang diterima sudah dibuktikan pada buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Hasil yang diserahkan ke buku teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hasil yang diserahkan ke buku teknik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Taylor</li>
    <li>Persamaan diferensial</li>
    <li>Analisis kompleks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku ini tidak membuktikan teorema Taylor secara penuh, tidak membahas persamaan diferensial, dan tidak membahas analisis fungsi kompleks. Ketiganya diserahkan pada buku teknik atau rumpun lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar hasil yang diserahkan, sebutkan penerimanya.</li>
    <li>Tandai bahwa buku ini tidak menjanjikannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggunaan deret Taylor di buku teknik tidak disertai bukti sisa di buku ini. Latihan: sebutkan dua hasil lain yang diserahkan ke rumpun lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alasan pemilihan cakupan; batasnya yang dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi sisi ketiga peta. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), catatan batas buku pengantar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap buku ini membuktikan seluruh teorema yang dipakai buku teknik.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa batas cakupan perlu tegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya batas cakupan yang tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari klaim berlebih</li>
    <li>Menghindari celah</li>
    <li>Rujukan yang jelas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan yang tegas mencegah klaim berlebih dan mencegah celah pembuktian yang tidak disadari. Setiap teorema yang dipakai harus punya pemilik yang jelas beserta tempat pembuktiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa satu teorema yang dipakai, telusuri pemiliknya.</li>
    <li>Pastikan tempat pembuktiannya tercatat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai teorema Taylor tanpa menandai bahwa buktinya di buku lain membuat rantainya tampak lengkap padahal tidak. Latihan: telusuri pemilik dua teorema yang Anda pakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tata kelola rujukan secara formal; pencatatan pemilik yang ditekankan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi alasan pemetaan. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan hubungan kalkulus dan analisis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil tanpa menyebut asalnya sehingga batas cakupannya kabur.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kepemilikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan kepemilikan dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga golongan</li>
    <li>Tempat pembuktian</li>
    <li>Pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan kepemilikan memuat tiga golongan: yang dibuktikan di buku ini, yang diterima dari buku lain, dan yang diserahkan ke buku lain. Tiap golongan disertai tempat pembuktiannya dan bentuk pemakaiannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabelnya, isi tiap golongan.</li>
    <li>Periksa tidak ada teorema yang tidak tergolong.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai ekstrem tergolong golongan pertama dengan pembuktian pada Bab 5. Latihan: lengkapi tabel untuk lima teorema yang Anda pilih.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh teorema; contoh pengisian tabel dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 22 dan menyambung ke jembatan intuisi Bab 23. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan cakupan analisis real.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan satu teorema tanpa golongan sehingga asalnya tidak jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Dari Intuisi Buku Sebelumnya ke Bukti Formal</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan bersifat perbandingan tingkat ketelitian. Pembuktian baru tidak diperkenalkan pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan penerimaan intuitif pada buku kalkulus dengan pembuktian penuh pada buku ini, beserta contoh klaim intuitif yang ternyata perlu syarat tambahan.</p>

  <details>
  <summary><h3>A. Apa yang diterima intuitif pada buku kalkulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan klaim yang diterima intuitif pada buku kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafik sebagai alasan</li>
    <li>Kelengkapan tanpa bukti</li>
    <li>Turunan sebagai kemiringan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku kalkulus sering menerima kelengkapan dan teorema kekontinuan berdasarkan gambaran grafik. Penerimaan itu wajar untuk keperluan berhitung, tetapi tidak memenuhi standar bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar klaim yang diterima intuitif, sebutkan alasan penerimaannya.</li>
    <li>Tandai bahwa alasan itu bukan bukti.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema nilai antara diterima karena grafik kontinu tampak tidak melompat. Latihan: sebutkan dua klaim lain yang diterima dengan cara serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak merendahkan pendekatan intuitif; perbedaan standar yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan peta kepemilikan Bab 22 dan menjadi sisi intuisi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan klaim intuitif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gambaran grafik sebagai bukti yang sah.</p>

  </details>

  <details>
  <summary><h3>B. Klaim intuitif yang menuntut syarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan klaim intuitif yang ternyata menuntut syarat tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinu tetapi tidak terdiferensiasi</li>
    <li>Terbatas tetapi tidak mencapai maksimum</li>
    <li>Seragam tetapi tidak titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian klaim intuitif gagal tanpa syarat tambahan: fungsi kontinu belum tentu terdiferensiasi, fungsi terbatas belum tentu mencapai maksimum pada selang terbuka, dan konvergensi titik belum tentu seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu klaim, cari contoh penyangkalnya.</li>
    <li>Tentukan syarat yang perlu ditambahkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi nilai mutlak kontinu tetapi tidak terdiferensiasi di nol. Latihan: cari contoh penyangkal untuk klaim bahwa konvergensi titik menjamin keseragaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh klaim yang menuntut syarat; tiga contoh dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh pembanding. Sumber: MIT OpenCourseWare 18.100A, *Notes: From Intuition to Proof*, contoh klaim intuitif yang keliru.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan syarat tanpa menunjukkan contoh yang gagal tanpanya.</p>

  </details>

  <details>
  <summary><h3>C. Menerjemahkan intuisi menjadi bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan satu intuisi menjadi kerangka bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan tegas</li>
    <li>Kuantor</li>
    <li>Langkah bukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerjemahan dimulai dengan menuliskan pernyataan secara tegas beserta kuantornya, dilanjutkan memilih bentuk bukti, dan ditutup dengan menyusun langkahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis pernyataannya, tetapkan kuantornya, pilih bentuk buktinya.</li>
    <li>Susun langkahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: intuisi bahwa fungsi kontinu tidak melompat diterjemahkan menjadi pernyataan kuantor tentang nilai antara. Latihan: terjemahkan intuisi bahwa barisan mengecil pasti konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh bentuk bukti; dua bentuk lazim dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi keterampilan inti. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan hubungan intuisi dan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pernyataan tanpa kuantor sehingga bentuk buktinya tidak dapat dipilih.</p>

  </details>

  <details>
  <summary><h3>D. Peran contoh dan contoh penyangkal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai contoh dan contoh penyangkal secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh memperjelas</li>
    <li>Penyangkal membantah</li>
    <li>Tidak membuktikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh memperjelas pernyataan dan contoh penyangkal membantahnya, tetapi tidak ada contoh yang dapat membuktikan pernyataan universal. Kedudukan itu perlu dinyatakan tegas pada penulisan bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bentuk pernyataannya, tentukan peran contoh yang dipakai.</li>
    <li>Susun bukti umum bila diperlukan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu fungsi yang gagal seragam membantah klaim bahwa semua fungsi kontinu seragam pada selang terbuka. Latihan: bantah satu klaim dengan contoh penyangkal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas heuristik penemuan bukti; kedudukan contoh yang ditegaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan kesalahan umum Bab 16. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), §1.2 mengapa bukti diperlukan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan pernyataan universal dengan beberapa contoh yang berhasil.</p>

  </details>

  <details>
  <summary><h3>E. Nilai pendekatan formal bagi pemakaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan nilai pendekatan formal bagi pemakaian kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas keberlakuan</li>
    <li>Kepercayaan pada hasil</li>
    <li>Pemilihan syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan formal menunjukkan batas keberlakuan setiap hasil sehingga pemakaiannya tidak melampaui syaratnya. Nilai itu terasa ketika sebuah masalah menuntut syarat tambahan yang tidak tampak pada pendekatan intuitif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu hasil yang biasa dipakai, periksa syaratnya.</li>
    <li>Tentukan apakah pemakaian Anda memenuhinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggunaan turunan per suku pada deret menuntut keseragaman deret turunannya. Latihan: periksa satu pemakaian hasil pada buku teknik terhadap syaratnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh syarat pada pemakaian teknik; satu contoh dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 23 dan menyambung ke studi kasus Bab 24. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), catatan hubungan intuisi dan bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil formal dengan mengabaikan syaratnya karena hasilnya sudah terbukti.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Studi Kasus: Membangun Satu Rantai Bukti Lengkap dari Awal</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada satu rantai dengan mata rantai terpilih. Cabang akibat yang tidak dipakai pada rantai itu hanya disebut namanya.</p>

<p><strong>Catatan:</strong> Bab ini menuntun pembangunan satu rantai teorema lengkap dari kelengkapan sampai teorema dasar kalkulus, dengan seluruh ketergantungan yang didaftarkan.</p>

  <details>
  <summary><h3>A. Menetapkan klaim akhir dan daftar mata rantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan klaim akhir rantai beserta daftar mata rantainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klaim akhir</li>
    <li>Mata rantai terpilih</li>
    <li>Ketergantungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim akhir rantai ini adalah teorema dasar kalkulus dari sifat kelengkapan. Daftar mata rantainya memuat supremum, jaminan selang bersarang, teorema nilai ekstrem, dan kriteria keterintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan klaim akhirnya, susun daftar mata rantainya.</li>
    <li>Periksa tiap ketergantungannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai memuat kelengkapan, supremum, teorema nilai ekstrem, kriteria keterintegralkan, dan teorema dasar kalkulus. Latihan: susun daftar mata rantai untuk klaim akhir berupa teorema nilai rata-rata.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas cabang yang tidak dipakai; mata rantai terpilih dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan rantai Bab 21 dan menjadi langkah pertama studi kasus. Sumber: MIT OpenCourseWare 18.100A, *Case Studies*, rantai bukti dari aksioma ke teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun daftar mata rantai tanpa memeriksa urutan ketergantungannya.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan mata rantai pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mata rantai pertama dari aksioma kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Supremum</li>
    <li>Sifat epsilon</li>
    <li>Bukti dua langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mata rantai pertama membuktikan keberadaan supremum bagi himpunan terbatas atas. Pembuktiannya memakai kelengkapan dan pola dua langkah yang baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan klaimnya, gunakan kelengkapan.</li>
    <li>Jalankan pola dua langkah supremum.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan bilangan berbentuk satu dikurangi satu per n memiliki supremum satu dengan bukti dua langkah. Latihan: buktikan supremum himpunan satu per n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas supremum himpunan tak terbatas; himpunan terbatas dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan pola supremum Bab 17. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), contoh rantai bukti lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah kedua sehingga supremumnya belum terbukti.</p>

  </details>

  <details>
  <summary><h3>C. Menyambung ke teorema kekontinuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyambung mata rantai supremum ke teorema kekontinuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan selang</li>
    <li>Teorema nilai ekstrem</li>
    <li>Kesimpulan antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Supremum memberi jaminan selang bersarang, yang lalu dipakai membuktikan teorema nilai antara. Teorema nilai ekstrem diperoleh dari kelengkapan melalui himpunan nilai fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sambungkan supremum ke jaminan selang, gunakan jaminan itu untuk teorema nilai antara.</li>
    <li>Catat ketergantungannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keberadaan akar polinomial pangkat tiga dikurangi fungsi dikurangi satu mengikuti teorema nilai antara. Latihan: sambungkan rantai itu ke teorema nilai rata-rata.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas seluruh teorema kekontinuan; dua teorema utama dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan Bab 4 serta Bab 5. Sumber: Abbott, *Understanding Analysis* 2e, Springer (2015), contoh bukti berantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema nilai antara untuk membuktikan jaminan selang sehingga rantainya melingkar.</p>

  </details>

  <details>
  <summary><h3>D. Menyambung ke integrabilitas dan teorema dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyambung rantai sampai teorema dasar kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan</li>
    <li>Kriteria keterintegralkan</li>
    <li>Teorema dasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan yang sudah diperoleh dipakai membuktikan kriteria keterintegralkan, yang lalu dipakai membuktikan kedua bagian teorema dasar kalkulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sambungkan kekontinuan ke kriteria, gunakan kriteria untuk teorema dasar.</li>
    <li>Periksa kelengkapan rantainya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral fungsi kuadrat dari nol sampai satu bernilai sepertiga, diperoleh lewat antiturunan yang keabsahannya berasal dari teorema dasar. Latihan: hitung integral fungsi identitas dengan rantai yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan teorema dasar; kasus fungsi kontinu dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan Bab 14 serta Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan teorema dasar kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema dasar tanpa menyebut kriteria keterintegralkan sebagai dasarnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kelengkapan rantai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan rantai beserta titik yang masih diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada mata rantai hilang</li>
    <li>Titik yang diterima</li>
    <li>Klaim akhir tercapai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan menelusuri rantai dari klaim akhir ke akar untuk memastikan tidak ada mata rantai yang hilang. Titik yang masih diterima tanpa bukti rinci, seperti kelengkapan sebagai hasil konstruksi, harus disebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Telusuri rantai dari akhir ke akar, tandai mata rantai yang hilang.</li>
    <li>Sebutkan titik yang masih diterima.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai ini utuh asalkan kelengkapan diterima dari konstruksi potongan Dedekind. Latihan: periksa rantai Anda sendiri dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian konstruksi secara rinci; kelengkapan diterima sebagai hasilnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 24 dan seluruh Buku 39. Sumber: Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), contoh rantai bukti lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rantai lengkap padahal satu mata rantainya hanya diterima tanpa bukti.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Abbott, S.</strong> (2015). <em>Understanding Analysis</em> (Edisi ke-2). Springer Undergraduate Texts in Mathematics. ISBN 978-1-4939-2711-1.</li>
  <li><strong>Bartle, R. G., &amp; Sherbert, D. R.</strong> (2011). <em>Introduction to Real Analysis</em> (Edisi ke-4). John Wiley &amp; Sons. ISBN 978-0-471-43331-6.</li>
  <li><strong>Rudin, W.</strong> (1976). <em>Principles of Mathematical Analysis</em> (Edisi ke-3). McGraw-Hill. ISBN 978-0-07-054235-8.</li>
  <li><strong>Spivak, M.</strong> (2008). <em>Calculus</em> (Edisi ke-4). Publish or Perish. ISBN 978-0-914098-91-1.</li>
  <li><strong>Stewart, J., Clegg, D. K., &amp; Watson, S.</strong> (2021). <em>Calculus: Early Transcendentals</em> (Edisi ke-9). Cengage Learning. ISBN 978-1-337-61392-7.</li>
  <li><strong>Tao, T.</strong> (2022). <em>Analysis I</em> (Edisi ke-4). Springer, Texts and Readings in Mathematics. ISBN 978-981-19-7261-4.</li>
</ul>
