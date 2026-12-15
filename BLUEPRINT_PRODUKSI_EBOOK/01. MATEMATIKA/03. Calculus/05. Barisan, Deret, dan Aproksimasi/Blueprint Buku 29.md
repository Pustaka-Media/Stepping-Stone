<h1>Barisan dan Kekonvergenan</h1>

<p><strong>Catatan:</strong> Batas: barisan bilangan dan kekonvergenannya termasuk tinjauan barisan sekolah; deret beserta seluruh uji konvergensi menjadi milik Buku 30, deret pangkat dan Taylor menjadi milik Buku 31 dan Buku 32, aproksimasi numerik menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan bukti epsilon-N formal menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membuka rumpun barisan, deret, dan aproksimasi dengan teori barisan. Rangkaiannya meliputi notasi indeks, definisi batas beserta uji dasarnya, landasan kelengkapan lewat supremum, kemonotonan dan bukti kekonvergenan e, metode apit, teorema aritmetika limit, barisan geometri dan polinomial, perbandingan laju pertumbuhan, barisan rekursif, kaitan dengan limit fungsi, sifat pertidaksamaan, sub-barisan dan ciri Cauchy, rangkuman sifat limit, bentuk tak tentu, latihan bukti, pengantar deret sebagai penjumlahan tanpa batas, kesalahan umum, aproksimasi numerik, latihan terpadu, aplikasi pertumbuhan, barisan fungsi, pembacaan grafik dan tabel, tinjauan teori, serta studi kasus analisis kekonvergenan.</p>

<details>
<summary><h2>Bab 1: Pengantar Barisan dan Notasi Indeks</h2></summary>

<p><strong>Batas bab:</strong> Hanya notasi dan penulisan; kekonvergenan diperkenalkan sebagai gagasan, bukan diuji di sini. Deret dan penjumlahannya dibahas pada Buku 30.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan barisan sebagai fungsi berdomain bilangan asli beserta notasi umumnya, sebelum limit barisan dibahas pada bab berikutnya.</p>

  <details>
  <summary><h3>A. Barisan sebagai fungsi berdomain bilangan asli</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan barisan sebagai fungsi a: N → R dan menjelaskan akibatnya pada bentuk grafiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi barisan</li>
    <li>Domain bilangan asli</li>
    <li>Grafik berupa titik terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan adalah fungsi yang memetakan setiap bilangan asli n ke sebuah bilangan real a_n. Karena domainnya terpisah-pisah, grafiknya berupa titik, bukan kurva bersambung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan rumus suku ke-n, tentukan domain indeksnya.</li>
    <li>Gambarkan beberapa titik pertama pada bidang n-a_n.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 1/n memberi titik (1,1), (2,0,5), (3,0,33), dan seterusnya. Latihan: gambarkan lima titik pertama a_n = n/(n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas barisan bernilai kompleks; seluruh contoh bernilai real.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi dasar notasi bagi Subbab B dan seluruh Buku 29, serta menopang pembahasan deret pada Buku 30. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan dan notasi suku ke-n.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar barisan sebagai kurva bersambung sehingga ciri titik terpisah hilang.</p>

  </details>

  <details>
  <summary><h3>B. Suku umum, indeks awal, dan penulisan a_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan suku umum suatu barisan dan memilih indeks awal yang sesuai tanpa mengubah isinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi a_n</li>
    <li>Indeks awal n = 0 atau n = 1</li>
    <li>Penulisan himpunan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku umum ditulis a_n, sedangkan barisan seluruhnya ditulis {a_n} atau (a_n). Indeks awal boleh n = 1, n = 0, atau bilangan lain asalkan rumus suku umumnya menyesuaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan aturan pembentukan suku, pilih indeks awal.</li>
    <li>Tuliskan rumusnya dan periksa dua suku pertama.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/2, 2/3, 3/4, ... dapat ditulis a_n = n/(n+1) dengan n mulai 1, atau b_k = (k+1)/(k+2) dengan k mulai 0. Latihan: tulis 2, 4, 8, 16, ... dengan dua indeks awal berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pergeseran indeks hanya mengubah penamaan, tidak mengubah himpunan nilai; hal ini dipakai lagi pada Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan notasi Subbab A dan menjadi bekal pergeseran indeks pada deret pangkat di Buku 31. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 pengantar barisan tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti indeks awal tanpa menyesuaikan rumus sehingga suku pertamanya bergeser.</p>

  </details>

  <details>
  <summary><h3>C. Menebak rumus dari pola suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak suku umum dari beberapa suku awal dan menguji tebakan itu pada suku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola beda tetap</li>
    <li>Pola rasio tetap</li>
    <li>Pola pecahan bersusun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menebak suku umum berarti mencari bentuk tertutup yang menghasilkan suku-suku awal yang diberikan. Tebakan wajib diuji, sebab satu pola awal dapat dilanjutkan dengan banyak rumus berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung beda atau rasio antar suku, kenali pembilang dan penyebutnya, susun rumus.</li>
    <li>Uji pada suku ke-5.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3, 7, 11, 15, ... memiliki beda 4 sehingga a_n = 4n − 1. Contoh lain: 1/2, 2/5, 3/10, 4/17, ... memberi a_n = n/(n² + 1). Latihan: tebak suku umum 1, 4, 9, 16, ... dan 2, 6, 12, 20, ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjamin keunikan rumus; yang dituntut hanya tebakan yang lolos uji suku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan bahan latihan pada Bab 19 serta pola rekursif pada Bab 9. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian notasi dan daftar suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suku umum dari dua suku saja lalu mengabaikan uji pada suku keempat.</p>

  </details>

  <details>
  <summary><h3>D. Barisan hingga dan barisan tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan barisan hingga dan tak hingga serta menyebutkan akibatnya pada penulisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak suku berhingga</li>
    <li>Banyak suku tak berhingga</li>
    <li>Penulisan elipsis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan hingga hanya memiliki suku 1 sampai N, sedangkan barisan tak hingga memiliki suku untuk setiap bilangan asli. Elipsis pada penulisan hanya boleh dipakai bila rumus suku umumnya sudah jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung atau sebutkan batas indeksnya, tentukan apakah ada suku terakhir.</li>
    <li>Pilih penulisan yang tepat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2, 4, 6, 8, 10 adalah barisan hingga dengan lima suku, sedangkan 2, 4, 6, 8, ... adalah barisan tak hingga. Latihan: tentukan banyak suku barisan a_n = 3n − 1 untuk 1 ≤ n ≤ 40.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke kardinalitas himpunan indeks; cukup dibedakan secara operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prasyarat gagasan limit pada Bab 2 serta jumlah parsial pada Buku 30. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, definisi barisan sebagai fungsi pada bilangan asli.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis elipsis pada barisan yang rumusnya belum jelas sehingga pembaca menebak pola berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Membaca barisan dari tabel dan rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu berpindah antara rumus suku umum dan tabel nilai tanpa kehilangan ketelitian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel n dan a_n</li>
    <li>Substitusi langsung</li>
    <li>Pemeriksaan konsistensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel nilai dan rumus suku umum adalah dua wujud data yang sama. Konsistensi keduanya diperiksa dengan substitusi beberapa nilai n yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun kolom n dan a_n, hitung tiap entri dari rumus.</li>
    <li>Periksa apakah selisih antar entri masuk akal.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = (2n + 1)/(n + 3) memberi a_1 = 0,75; a_2 = 1; a_3 = 7/6 ≈ 1,167. Latihan: lengkapi tabel untuk n = 4 dan n = 5 lalu bandingkan dengan rumus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak; tabel dihitung manual dengan pecahan atau desimal tiga angka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan pembacaan grafik pada Bab 22 serta aproksimasi numerik pada Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan dan notasi suku ke-n.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan terlalu awal sehingga selisih kecil antar suku tampak seperti pola yang keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas Barisan: Definisi dan Uji Dasar</h2></summary>

<p><strong>Batas bab:</strong> Definisi dipakai dalam bentuk kerja: cukup menuntut suku-suku akhirnya sedekat apa pun ke satu nilai. Penyusunan bukti epsilon-N yang formal disimpan untuk Buku 39.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan arti limit barisan dan menyediakan uji cepat untuk menilai kekonvergenan barisan sederhana.</p>

  <details>
  <summary><h3>A. Gagasan limit sebagai tujuan suku-suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti a_n → L melalui perilaku suku-suku jauh, bukan melalui satu suku tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku-suku akhir mendekati L</li>
    <li>Jarak |a_n − L| mengecil</li>
    <li>Peran indeks besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan {a_n} konvergen ke L bila untuk indeks yang cukup besar, suku a_n berada sedekat apa pun yang diinginkan ke L. Yang menentukan bukan suku awal, melainkan perilaku pada indeks besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung beberapa suku jauh, periksa jaraknya ke calon limit.</li>
    <li>Simpulkan arah perilakunya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 1/n memberi a_10 = 0,1; a_100 = 0,01; a_1000 = 0,001 sehingga arahnya ke 0. Latihan: ulangi untuk a_n = 1/n² dan a_n = 3 + 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut barisan mencapai limitnya; nilai limit boleh tidak pernah muncul sebagai suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan sebagai fungsi pada Bab 1 dan menjadi dasar seluruh pembahasan limit berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 definisi limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit dari tiga suku pertama sehingga perilaku jangka panjang tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Definisi kerja dengan epsilon dan N</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai syarat epsilon-N sebagai alat periksa, lalu menentukan N untuk toleransi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi epsilon</li>
    <li>Ambang indeks N</li>
    <li>Kuantor untuk setiap dan ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>a_n → L berarti untuk setiap epsilon > 0 ada bilangan asli N sehingga |a_n − L| < epsilon untuk semua n ≥ N. Epsilon mengatur ketelitian, N menyatakan seberapa jauh suku harus dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan epsilon, selesaikan |a_n − L| < epsilon menjadi n > sesuatu.</li>
    <li>Ambil N sebagai pembulatan ke atas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 1/n dan L = 0, syarat 1/n < 0,01 memberi n > 100 sehingga N = 101. Latihan: tentukan N untuk epsilon = 0,001 pada barisan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal lengkap dengan penyusunan kuantor menjadi isi Buku 39; di sini definisi hanya dipakai memeriksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas gagasan Subbab A dan menjadi acuan pembuktian pada Bab 15 serta barisan Cauchy pada Bab 12. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian definisi kerja limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik peran epsilon dan N sehingga ambang indeks ditetapkan lebih dahulu daripada toleransi.</p>

  </details>

  <details>
  <summary><h3>C. Barisan konstan dan barisan 1/n^p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan limit barisan konstan dan barisan pangkat kebalikan secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit barisan konstan</li>
    <li>Perilaku 1/n^p untuk p > 0</li>
    <li>Kasus p = 1 sebagai acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan konstan a_n = c konvergen ke c karena jaraknya nol sejak suku pertama. Barisan 1/n^p konvergen ke 0 untuk setiap p > 0, dan makin besar p makin cepat penurunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali bentuk barisan, tentukan pangkat penyebutnya.</li>
    <li>Tuliskan limitnya beserta alasan singkatnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/√n → 0 karena p = 1/2 > 0, sedangkan 1/n³ → 0 lebih cepat sehingga a_10 = 0,001. Latihan: tentukan limit 5, 5, 5, ... dan limit 1/n^0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai p > 0; kasus p ≤ 0 dibahas sebagai barisan divergen pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi kerja Subbab B dan menjadi pembanding pada uji integral di Buku 30 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 limit barisan dan contoh dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 1/n^p menuju 1 karena pangkatnya kecil, padahal limitnya tetap 0.</p>

  </details>

  <details>
  <summary><h3>D. Barisan (−1)^n dan barisan yang berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa barisan berayun tidak konvergen karena suku-sukunya mendekati dua nilai berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua nilai tujuan berbeda</li>
    <li>Sub-barisan tetap</li>
    <li>Ketidakkonvergenan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (−1)^n menghasilkan 1 pada indeks genap dan −1 pada indeks ganjil sehingga tidak dapat mendekati satu nilai tunggal. Barisan seperti ini divergen, tetapi tetap terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pisahkan suku berindeks genap dan ganjil, tentukan nilai tujuan masing-masing.</li>
    <li>Bandingkan keduanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = (−1)^n + 1/n memberi suku genap menuju 1 dan suku ganjil menuju −1. Latihan: selidiki b_n = (−1)^n · n/(n+1) dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai istilah limit dua arah secara teknis; cukup ditunjukkan dua nilai tujuan berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan sub-barisan pada Bab 12 serta uji deret berganti pada Buku 30 Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, uji dasar dan contoh barisan divergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut barisan berayun sebagai konvergen karena semua sukunya terbatas.</p>

  </details>

  <details>
  <summary><h3>E. Uji dasar: menebak limit lalu memeriksanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji cepat yang sesuai untuk barisan rasional, akar, dan eksponen sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi pangkat tertinggi</li>
    <li>Rasionalisasi bentuk akar</li>
    <li>Pembandingan dengan barisan baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dasar bekerja dengan tiga langkah: tebak nilai limit, sederhanakan bentuk suku umum, lalu periksa apakah sisa suku menuju nol. Untuk bentuk rasional, pangkat tertinggi pembilang dan penyebut menentukan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tebak dari koefisien pangkat tertinggi, bagi pembilang dan penyebut dengan pangkat tertinggi.</li>
    <li>Hitung limit setiap bagian.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (3n² − 1)/(10 + 5n²) → 3/5 karena pangkat tertinggi kedua pihak sama. Contoh lain: (2n)/(n + 3) → 2. Latihan: tentukan limit (n + 5)/(n² + 1) dan (√n)/(√n + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aturan L'Hôpital; cara itu disiapkan pada Bab 10 setelah kaitan limit fungsi dibuka.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Subbab A sampai D dan menjadi bekal teorema aritmetika limit pada Bab 6. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian definisi kerja limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya pembilang atau hanya penyebut sehingga bentuk barunya tidak setara.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Landasan Kelengkapan: Supremum dan Jaminan Eksistensi Batas</h2></summary>

<p><strong>Batas bab:</strong> Kelengkapan diterima sebagai aksioma, bukan dibuktikan. Konstruksi bilangan real dari potongan Dedekind atau barisan Cauchy menjadi isi Buku 39. Bab ini hanya memakai akibatnya.</p>

<p><strong>Catatan:</strong> Bab ini menerima sifat kelengkapan bilangan real sebagai landasan, membangun gagasan supremum dan infimum, lalu memakainya untuk menjamin bahwa barisan monoton terbatas selalu memiliki limit.</p>

  <details>
  <summary><h3>A. Apa yang dijamin oleh kelengkapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa bilangan rasional saja tidak cukup untuk menjamin setiap barisan naik terbatas memiliki limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan rasional memiliki celah</li>
    <li>Contoh barisan naik terbatas tanpa limit rasional</li>
    <li>Peran bilangan real</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan menyatakan setiap himpunan tak kosong yang terbatas di atas memiliki batas atas terkecil di dalam bilangan real. Tanpa sifat ini, barisan naik yang terbatas dapat menuju celah yang tidak terisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil barisan rasional naik yang terbatas, tunjukkan batasnya bukan bilangan rasional.</li>
    <li>Tunjukkan bilangan real mengisinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1; 1,4; 1,41; 1,414; ... naik dan terbatas oleh 2, tetapi batasnya √2 bukan bilangan rasional. Latihan: susun lima suku pendekatan √3 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membangun bilangan real; ia hanya memakai kenyataan bahwa garis real tidak berlubang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menopang Subbab B dan C serta menjadi alasan keberadaan limit pada teorema barisan monoton di Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Lampiran bilangan real dan kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap barisan terbatas sudah pasti konvergen padahal belum tentu monoton.</p>

  </details>

  <details>
  <summary><h3>B. Batas atas terkecil dan batas bawah terbesar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan supremum dan infimum suatu himpunan nilai barisan dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi supremum</li>
    <li>Definisi infimum</li>
    <li>Bedanya dengan maksimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Supremum adalah batas atas terkecil, infimum adalah batas bawah terbesar. Keduanya belum tentu anggota himpunan, berbeda dengan maksimum dan minimum yang harus menjadi anggota.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kumpulkan nilai barisan, tentukan batas atas dan bawahnya.</li>
    <li>Periksa apakah batas itu tercapai sebagai suku.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/n memiliki supremum 1 karena a_1 = 1, dan infimum 0 yang tidak pernah dicapai. Latihan: tentukan supremum dan infimum barisan n/(n+1) dan barisan (−1)^n/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke supremum himpunan tak terbatas; seluruh contoh memakai himpunan nilai barisan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada bukti teorema barisan monoton terbatas di Bab 4. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, aksioma kelengkapan dan teorema barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut infimum sebagai minimum sehingga nilai yang tidak pernah dicapai dianggap tercapai.</p>

  </details>

  <details>
  <summary><h3>C. Sifat Archimedes dan akibatnya pada barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat Archimedes untuk membuktikan bahwa 1/n dapat dibuat sekecil apa pun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat Archimedes</li>
    <li>Kebalikan bilangan asli</li>
    <li>Ketaksamaan yang mengikutinya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Archimedes menyatakan untuk setiap bilangan real positif x ada bilangan asli n dengan 1/n < x. Akibatnya barisan 1/n menuju 0 dan tidak ada bilangan positif terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil toleransi positif, gunakan sifat Archimedes untuk mendapat n.</li>
    <li>Simpulkan posisi suku setelah n.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk toleransi 10⁻⁶ cukup ambil n > 10⁶ sehingga 1/n < 10⁻⁶. Latihan: tentukan n agar 1/n < 0,0004.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan sifat Archimedes dari aksioma lain; sifat ini diterima sebagai akibat kelengkapan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Subbab B dan menjadi bekal definisi kerja epsilon-N pada Bab 2 Subbab B serta Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 catatan kelengkapan dan barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa 1/n mencapai 0 untuk suatu n yang berhingga.</p>

  </details>

  <details>
  <summary><h3>D. Selang bersarang dan titik temu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa selang tertutup yang bersarang selalu memiliki titik bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tertutup bersarang</li>
    <li>Panjang menuju nol</li>
    <li>Titik temu tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila selang tertutup I_1 ⊇ I_2 ⊇ I_3 ⊇ ... dengan panjang menuju nol, maka ada tepat satu titik yang menjadi anggota semua selang. Sifat ini adalah wujud lain kelengkapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan kedua ujung setiap selang, periksa sarangnya, hitung panjangnya.</li>
    <li>Tunjukkan ujung-ujungnya mengarah ke satu titik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang [0,1], [0;0,5], [0;0,25], ... memiliki titik temu 0 dan panjangnya menuju 0. Latihan: tentukan titik temu selang [1;2], [1,5;2], [1,5;1,75], ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai selang terbuka; pada selang terbuka titik temunya bisa hilang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bahan bukti Bolzano-Weierstrass pada Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, aksioma kelengkapan dan teorema barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang terbuka sehingga titik temu yang seharusnya ada justru terbuang.</p>

  </details>

  <details>
  <summary><h3>E. Dari kelengkapan ke jaminan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai kelengkapan, supremum, dan Archimedes menjadi satu pernyataan jaminan eksistensi limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian tiga alat</li>
    <li>Jaminan tanpa menghitung limit</li>
    <li>Kapan jaminan dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan menjamin supremum, supremum memberi calon limit, dan sifat Archimedes memastikan calon itu benar-benar didekati. Hasil akhirnya: barisan naik yang terbatas selalu konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kenaikan barisan, periksa keterbatasannya, ambil supremum himpunan nilainya.</li>
    <li>Tunjukkan suku-suku mendekati supremum itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan a_n = 1 − 1/n naik dan terbatas oleh 1 sehingga konvergen ke 1 tanpa perlu rumus limit. Latihan: jelaskan jaminan limit untuk barisan 2 − 1/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penentuan nilai limit lewat jaminan ini; jaminan hanya menyatakan limitnya ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dan langsung dipakai pada teorema barisan monoton terbatas di Bab 4 Subbab A. Sumber: Paul's Online Math Notes, *Calculus II - More on Sequences*, bagian barisan monoton dan terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jaminan eksistensi untuk menyimpulkan nilai limit tertentu tanpa bukti tambahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kemonotonan, Keterbatasan, dan Bukti Kekonvergenan e</h2></summary>

<p><strong>Batas bab:</strong> Teorema dipakai dalam bentuk siap pakai; buktinya cukup dirujuk pada kelengkapan Bab 3. Nilai e diperkenalkan sebagai limit, bukan lewat deret, karena deret menjadi milik Buku 30.</p>

<p><strong>Catatan:</strong> Bab ini memadukan kemonotonan dan keterbatasan menjadi teorema yang menjamin kekonvergenan tanpa menghitung limit, lalu menerapkannya pada barisan yang menuju bilangan e.</p>

  <details>
  <summary><h3>A. Teorema barisan monoton terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai teorema untuk menyimpulkan kekonvergenan dari dua pemeriksaan sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat naik dan terbatas</li>
    <li>Kesimpulan konvergen</li>
    <li>Nilai limit sebagai supremum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan yang naik dan terbatas di atas selalu konvergen, dan limitnya adalah supremum himpunan nilainya. Sebaliknya barisan turun yang terbatas di bawah konvergen ke infimumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan kenaikan lewat a_{n+1} − a_n > 0 atau rasio lebih dari 1, tunjukkan batasnya.</li>
    <li>Simpulkan konvergen.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 3 − 1/n naik karena a_{n+1} − a_n = 1/(n(n+1)) > 0, dan terbatas oleh 3 sehingga konvergen. Latihan: periksa barisan b_n = 2 + 1/n terhadap teorema.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teoremanya; bukti cukup dirujuk pada kelengkapan di Bab 3 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kelengkapan Bab 3 dan menjadi alat utama Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema pada barisan yang terbatas tetapi tidak monoton sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Menguji kemonotonan lewat selisih dan rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji selisih atau uji rasio dan menafsirkan hasilnya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji selisih a_{n+1} − a_n</li>
    <li>Uji rasio a_{n+1}/a_n</li>
    <li>Kemonotonan mulai suku tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan naik bila a_{n+1} ≥ a_n untuk semua n, dan turun bila sebaliknya. Uji selisih cocok untuk bentuk tambahan, uji rasio cocok untuk bentuk perkalian dan pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun a_{n+1}, hitung selisih atau rasio, sederhanakan tandanya.</li>
    <li>Simpulkan arahnya untuk n yang cukup besar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = n/(n+1) memberi rasio (n+1)²/(n(n+2)) > 1 sehingga naik. Latihan: tentukan arah barisan c_n = 2^n/n! lewat uji rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Kemonotonan hanya perlu berlaku akhirnya, bukan sejak suku pertama; contoh dengan penurunan awal diizinkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada uji deret di Buku 30 Bab 6 serta deret berganti Bab 13. Sumber: Paul's Online Math Notes, *Calculus II - More on Sequences*, bagian barisan monoton dan terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kenaikan dari dua suku pertama saja tanpa memeriksa bentuk umumnya.</p>

  </details>

  <details>
  <summary><h3>C. Keterbatasan: mencari batas atas yang sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun batas atas eksplisit dan membedakannya dari calon limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas longgar</li>
    <li>Batas atas ketat</li>
    <li>Batas yang dibuktikan lewat ketaksamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terbatas di atas berarti ada bilangan M dengan a_n ≤ M untuk semua n. Batas atas tidak harus ketat dan tidak harus menjadi limit, tetapi harus sah untuk seluruh indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari bentuk yang lebih besar dari suku umum, sederhanakan dengan ketaksamaan.</li>
    <li>Pastikan hasilnya konstan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = n/(n² + 1) < 1/n ≤ 1 sehingga terbatas oleh 1. Latihan: tunjukkan barisan (3n + 2)/(n + 7) terbatas di atas oleh 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas atas yang dipakai cukup satu bilangan; pembahasan tidak menuntut batas terkecil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi syarat kedua teorema barisan monoton terbatas di Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 barisan monoton dan bukti konvergensi menuju e.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas atas yang bergantung pada n sehingga sifat terbatasnya hilang.</p>

  </details>

  <details>
  <summary><h3>D. Barisan (1 + 1/n)^n menuju e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa barisan itu naik dan terbatas, lalu mengenali limitnya sebagai bilangan e.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (1 + 1/n)^n</li>
    <li>Kenaikan barisan</li>
    <li>Batas atas oleh 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan a_n = (1 + 1/n)^n naik dan terbatas di atas oleh 3. Limitnya didefinisikan sebagai bilangan e yang nilainya sekitar 2,71828.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung beberapa suku untuk melihat arahnya, tunjukkan kenaikan lewat ekspansi binomial, tunjukkan batas atas.</li>
    <li>Sebut limitnya e.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 2; a_2 = 2,25; a_10 ≈ 2,5937; a_100 ≈ 2,7048; a_1000 ≈ 2,7169. Latihan: hitung a_5 dan a_20 lalu bandingkan dengan e.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan deret e^x; ekspansi binomial dipakai hanya untuk menunjukkan kenaikan dan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan menjadi bekal bentuk 1^∞ pada Bab 14 serta deret e^x di Buku 32 Bab 3. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, bukti konvergensi (1 + 1/n)^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap barisan itu mencapai e pada suatu indeks berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Barisan terkait e: (1 + k/n)^n dan bentuk kebalikannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan limit bentuk (1 + k/n)^n untuk k tetap dan bentuk (1 − 1/n)^n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi u = n/k</li>
    <li>Bentuk (1 + k/n)^n menuju e^k</li>
    <li>Bentuk (1 − 1/n)^n menuju 1/e</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan substitusi u = n/k, bentuk (1 + k/n)^n menjadi ((1 + 1/u)^{u})^k sehingga limitnya e^k. Bentuk (1 − 1/n)^n menuju e^(−1) lewat substitusi serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah variabel agar berbentuk baku, hitung limit bagian dalamnya.</li>
    <li>Naikkan ke pangkat yang tersisa.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + 2/n)^n → e² dan (1 − 1/n)^n → 1/e ≈ 0,3679. Latihan: tentukan limit (1 + 3/n)^{2n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya untuk k konstan; bila k bergantung pada n, bentuknya masuk kategori tak tentu pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menyiapkan pengenalan bentuk 1^∞ pada Bab 14 serta penerapan pada Bab 20. Sumber: Paul's Online Math Notes, *Calculus II - More on Sequences*, bagian barisan monoton dan terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti (1 + k/n)^n dengan e^{k/n} sehingga pangkatnya hilang.</p>

  </details>

  <details>
  <summary><h3>F. Kapan monoton-terbatas tidak menjawab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali barisan yang memenuhi syarat tetapi nilai limitnya belum diketahui, lalu memilih alat lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergen tanpa nilai</li>
    <li>Perlu alat tambahan</li>
    <li>Peran tebakan dan aritmetika limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema barisan monoton terbatas hanya menjamin keberadaan limit, bukan nilainya. Untuk memperoleh nilai, diperlukan tebakan yang diverifikasi atau aturan aritmetika limit pada Bab 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Simpulkan dulu keberadaan limit lewat teorema, tetapkan L sebagai nilainya.</li>
    <li>Gunakan hubungan rekursif atau aritmetika limit untuk menentukan L.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan a_1 = 1 dan a_{n+1} = √(2 + a_n) naik dan terbatas oleh 2; dengan L = √(2 + L) diperoleh L = 2. Latihan: tentukan nilai limit barisan serupa dengan a_{n+1} = √(6 + a_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rekursif di sini hanya sebagai contoh pemakaian; pola rekursif dibahas lebih jauh pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke aritmetika limit Bab 6 serta barisan rekursif Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai L = √(2 + L) sebelum keberadaan L dijamin sehingga penalarannya melingkar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ketaksamaan dan Metode Sandwich untuk Barisan</h2></summary>

<p><strong>Batas bab:</strong> Teorema apit dipakai untuk menetapkan nilai limit, bukan sekadar menaksir. Batas pengapit wajib sah untuk semua indeks besar, bukan hanya beberapa suku awal.</p>

<p><strong>Catatan:</strong> Bab ini melatih penyusunan ketaksamaan yang mengapit barisan sulit di antara dua barisan yang limitnya sudah diketahui.</p>

  <details>
  <summary><h3>A. Gagasan mengapit di antara dua barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa barisan yang terjepit oleh dua barisan menuju nilai sama harus menuju nilai itu juga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan bawah</li>
    <li>Barisan atas</li>
    <li>Titik temu kedua pengapit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila b_n ≤ a_n ≤ c_n untuk semua n besar dan kedua pengapit menuju L, maka a_n juga menuju L. Barisan yang diapit tidak punya pilihan lain selain mengikuti pengapitnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari batas bawah dan batas atas, periksa keduanya menuju nilai sama.</li>
    <li>Simpulkan limit barisan di tengah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: −1/n ≤ (−1)^n/n ≤ 1/n dengan kedua pengapit menuju 0 sehingga (−1)^n/n → 0. Latihan: apit barisan sin(n)/n dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pengapit terketat; yang penting sah dan limitnya sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan gagasan ketaksamaan Bab 3 dan menjadi alat utama Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema apit untuk barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pengapit yang hanya berlaku untuk beberapa suku awal lalu menyimpulkan untuk semua n.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun pengapit dari nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah barisan berayun menjadi barisan yang mudah diapit dengan bantuan nilai mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan |sin n| ≤ 1</li>
    <li>Ketaksamaan |(−1)^n| = 1</li>
    <li>Pembagian dengan penyebut positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan yang berayun karena faktor (−1)^n atau trigonometri dapat diapit dengan mengganti faktor itu oleh batas nilainya. Penyebut positif menjaga arah ketaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pisahkan faktor yang berayun, ganti dengan batas nilainya, susun pengapit.</li>
    <li>Hitung limit kedua pengapit.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |cos(n)/n²| ≤ 1/n² sehingga cos(n)/n² → 0. Latihan: tentukan limit (−1)^n · n/(n² + 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret untuk menyimpulkan limit; seluruhnya lewat ketaksamaan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menopang penanganan barisan berayun pada Bab 2 Subbab D serta Bab 11. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian squeeze theorem pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah ketaksamaan karena penyebut yang dipakai negatif untuk sebagian indeks.</p>

  </details>

  <details>
  <summary><h3>C. Mengapit bentuk akar dan selisih akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani limit berbentuk √(n + a) − √n lewat rasionalisasi dan pengapitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasionalisasi selisih akar</li>
    <li>Ketaksamaan untuk akar</li>
    <li>Hasil limit nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih akar √(n + a) − √n dapat dirasionalkan menjadi a/(√(n + a) + √n) yang jelas menuju 0. Pengapitan dipakai bila rasionalisasi belum cukup sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kalikan dengan bentuk sekawan, sederhanakan penyebutnya.</li>
    <li>Apit dengan barisan yang limitnya diketahui.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(n + 1) − √n = 1/(√(n + 1) + √n) < 1/(2√n) sehingga menuju 0. Latihan: tentukan limit √(n² + n) − n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai ekspansi deret untuk aproksimasi akar; cara itu masuk Buku 32 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bekal bentuk tak tentu ∞ − ∞ pada Bab 14. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penggunaan teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus akar dengan menjumlahkan langsung sehingga hasilnya salah secara aljabar.</p>

  </details>

  <details>
  <summary><h3>D. Mengapit jumlah dan bentuk pecahan bersusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapit barisan yang berbentuk jumlah banyak suku atau pecahan bersusun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas jumlah suku</li>
    <li>Penggantian penyebut terbesar</li>
    <li>Pecahan bersusun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah yang banyak sukunya dapat diapit dengan mengganti setiap suku oleh suku terbesar atau terkecilnya. Pecahan bersusun dapat disederhanakan lebih dahulu agar bentuknya setara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan suku terbesar dalam jumlah, ganti semua suku dengan batas itu, hitung batas jumlah.</li>
    <li>Apit.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan a_n = (1 + 2 + ... + n)/n² = (n+1)/(2n) menuju 1/2. Latihan: tentukan limit (1² + 2² + ... + n²)/n³ dengan rumus jumlah yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai rumus jumlah baku seperlunya; penurunannya tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada perhitungan jumlah Riemann di Buku 12 serta Bab 20. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh apitan dengan nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti penyebut sebagian saja sehingga arah ketaksamaannya tidak lagi sah.</p>

  </details>

  <details>
  <summary><h3>E. Batas kemampuan metode apit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali barisan yang tidak dapat diselesaikan dengan apitan dan memilih alat lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengapit menuju nilai berbeda</li>
    <li>Barisan tanpa pengapit rapat</li>
    <li>Pilihan alat lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode apit gagal bila kedua pengapit menuju nilai berbeda atau bila batas bawah dan atasnya tidak dapat dibuat rapat. Pada kasus itu perlu aritmetika limit, uji rasio, atau kaitan dengan limit fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa nilai limit kedua pengapit, bila berbeda hentikan apitan.</li>
    <li>Pilih alat lain yang sesuai bentuk barisan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan (−1)^n · (1 + 1/n) tidak dapat diapit rapat karena nilai tujuannya dua. Latihan: jelaskan mengapa n²/(n² + (−1)^n) lebih baik diselesaikan dengan aritmetika limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa apitan pada semua barisan; pemilihan alat menjadi bagian penilaian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke aritmetika limit Bab 6 serta pemilihan alat pada Bab 17. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian squeeze theorem pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pengapit yang limitnya berbeda lalu tetap menyimpulkan satu nilai limit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Aritmetika Limit Barisan</h2></summary>

<p><strong>Batas bab:</strong> Aturan hanya berlaku bila limit masing-masing barisan sudah ada dan penyebut tidak menuju nol. Bentuk yang gagal memenuhi syarat itu dibahas pada Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini merumuskan aturan penjumlahan, perkalian, pembagian, dan pemangkatan limit barisan beserta syarat berlakunya.</p>

  <details>
  <summary><h3>A. Limit jumlah dan selisih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit jumlah atau selisih dua barisan konvergen tanpa menguraikan definisi epsilon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan limit jumlah</li>
    <li>Aturan limit selisih</li>
    <li>Syarat kedua limit ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_n → A dan b_n → B maka a_n + b_n → A + B dan a_n − b_n → A − B. Aturan ini berlaku untuk jumlah berhingga banyak barisan, bukan jumlah tak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan limit tiap barisan, pastikan keduanya ada.</li>
    <li>Jumlahkan atau kurangkan hasilnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1/n + 3) → 0 + 3 = 3 dan (2 − 1/n²) → 2. Latihan: hitung limit (5/n + 7/n²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memperluas aturan ke deret; penjumlahan tak berhingga menjadi milik Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji dasar Bab 2 dan menjadi dasar perhitungan limit bentuk rasional pada Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sifat limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan limit padahal salah satu barisannya divergen sehingga aturan tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>B. Limit hasil kali, kelipatan, dan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan hasil kali dan pemangkatan untuk barisan berbentuk suku banyak dan rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan hasil kali</li>
    <li>Kelipatan konstanta</li>
    <li>Pangkat bilangan asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_n → A dan b_n → B maka a_n b_n → AB, c a_n → cA, dan (a_n)^k → A^k untuk bilangan asli k. Aturan pangkat ini yang membuat polinomial dapat dihitung limitnya suku demi suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah bentuk menjadi hasil kali atau pangkat barisan sederhana, hitung limit masing-masing.</li>
    <li>Gabungkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (3 + 1/n)(2 − 1/n) → 3 · 2 = 6 dan (1 + 2/n)³ → 1. Latihan: hitung limit (n/(n+1))⁴ · (2 + 1/n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pangkat yang dibahas hanya bilangan asli; pangkat real memerlukan kaitan dengan fungsi kontinu pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada perhitungan limit bentuk rasional serta barisan e pada Bab 4. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian limit properties.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan pangkat pada pangkat yang bergantung pada n sehingga bentuknya menjadi tak tentu.</p>

  </details>

  <details>
  <summary><h3>C. Limit hasil bagi dan syarat penyebut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat pembagian sebelum menghitung limit hasil bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan hasil bagi</li>
    <li>Syarat B ≠ 0</li>
    <li>Penanganan penyebut menuju nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_n → A dan b_n → B dengan B ≠ 0 maka a_n/b_n → A/B. Bila B = 0, aturan ini tidak boleh dipakai dan bentuknya harus diperiksa ulang, misalnya lewat penyederhanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung limit pembilang dan penyebut, periksa penyebutnya, bila nol sederhanakan dulu.</li>
    <li>Hitung ulang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (2n + 1)/(n + 4) → 2/1 = 2 karena penyebut menuju 1. Latihan: hitung limit (n² − 1)/(n² + n) dengan menyederhanakan lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila penyebut menuju nol sedangkan pembilang tidak, barisannya divergen; kasus itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alat utama perhitungan limit rasional di Bab 7 serta Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 operasi aljabar pada limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi limit padahal penyebut menuju nol sehingga hasilnya tampak berhingga padahal tidak.</p>

  </details>

  <details>
  <summary><h3>D. Aritmetika limit pada bentuk rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit barisan rasional dengan membagi pangkat tertinggi dan menafsirkan tiga kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat pembilang lebih kecil</li>
    <li>Pangkat sama</li>
    <li>Pangkat pembilang lebih besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan rasional, bila pangkat penyebut lebih besar limitnya 0, bila sama limitnya rasio koefisien terdepan, dan bila pangkat pembilang lebih besar barisannya divergen menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi pembilang dan penyebut dengan pangkat tertinggi, hitung limit setiap suku.</li>
    <li>Simpulkan menurut kasusnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (4n³ + n)/(2n³ − 5) → 2; (n + 1)/(n² + 3) → 0; (n² + 1)/(n + 1) → ∞. Latihan: tentukan limit (7n² − 3n)/(2n² + n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aturan L'Hôpital; cara itu baru dibuka pada Bab 10 setelah kaitan limit fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Subbab A sampai C dan dipakai pada perbandingan laju pertumbuhan di Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sifat limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit nol hanya karena penyebutnya panjang tanpa memeriksa pangkat sebenarnya.</p>

  </details>

  <details>
  <summary><h3>E. Aritmetika limit yang sah dan yang tidak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu perhitungan limit sah menurut syarat teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan prasyarat</li>
    <li>Kasus ∞ − ∞</li>
    <li>Kasus 0 · ∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pemakaian aturan aritmetika menuntut limit bagian-bagiannya sudah ada dan berhingga. Bila muncul bentuk ∞ − ∞ atau 0 · ∞, aturan tidak berlaku dan barisan harus ditulis ulang lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa limit setiap bagian, tandai bentuk yang tidak sah, tulis ulang bentuknya.</li>
    <li>Hitung kembali.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (n + 1) − n → 1, bukan ∞ − ∞ = 0. Latihan: jelaskan mengapa (√n)(1/√n − 1/n) harus disederhanakan lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyiapkan pengenalan; daftar lengkap bentuk tak tentu dan penyelesaiannya ada pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke bentuk tak tentu Bab 14 serta latihan bukti Bab 15. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, aturan jumlah, kali, dan bagi limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ∞ − ∞ = 0 lalu melanjutkan perhitungan dengan aturan aritmetika biasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Barisan Geometri, Aritmetika, dan Polinomial</h2></summary>

<p><strong>Batas bab:</strong> Rumus jumlah deret geometri tak hingga tidak dibahas di sini; rumus itu menjadi isi Buku 30 Bab 2. Bab ini hanya membicarakan barisannya, bukan jumlahnya.</p>

<p><strong>Catatan:</strong> Bab ini mengelompokkan barisan menurut pola beda dan rasio, lalu menetapkan kapan tiap jenisnya konvergen.</p>

  <details>
  <summary><h3>A. Barisan aritmetika dan pertumbuhannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali barisan aritmetika, menuliskan suku umumnya, dan menjelaskan mengapa ia divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda tetap d</li>
    <li>Suku umum a + (n−1)d</li>
    <li>Divergensi kecuali d = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan aritmetika memiliki beda tetap: a_{n+1} − a_n = d. Suku umumnya a_n = a_1 + (n − 1)d sehingga barisannya divergen untuk d ≠ 0 dan konstan untuk d = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih dua suku berurutan, tentukan d, tulis suku umum.</li>
    <li>Simpulkan perilakunya untuk n besar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3, 8, 13, 18, ... memiliki d = 5 sehingga a_n = 5n − 2 dan menuju ∞. Latihan: tentukan suku ke-20 barisan 7, 11, 15, ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai barisan aritmetika untuk uji deret; deret aritmetika selalu divergen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pola suku pada Bab 1 dan menjadi pembanding bagi barisan geometri pada Subbab B. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh barisan aritmetika dan geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap barisan aritmetika dengan d kecil tetap konvergen karena pertambahannya lambat.</p>

  </details>

  <details>
  <summary><h3>B. Barisan geometri dan rasio tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan suku umum barisan geometri dan membaca perilakunya dari nilai rasionya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tetap r</li>
    <li>Suku umum a r^{n−1}</li>
    <li>Tanda suku bergantung r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan geometri memiliki rasio tetap: a_{n+1}/a_n = r. Suku umumnya a_n = a_1 r^{n−1}, dan perilakunya untuk n besar sepenuhnya ditentukan oleh nilai r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi dua suku berurutan, tentukan r, tulis suku umum.</li>
    <li>Bandingkan |r| dengan 1.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5, 15, 45, ... memiliki r = 3 sehingga menuju ∞; 8; 4; 2; 1; ... memiliki r = 1/2 sehingga menuju 0. Latihan: tentukan suku ke-8 barisan 3; 1,5; 0,75; ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyangkut barisan; penjumlahan suku-sukunya dibahas pada Buku 30 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar Subbab C serta uji rasio di Buku 30 Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan geometri dan limit r^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio dengan membagi suku yang tidak berurutan sehingga rasionya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Limit r^n menurut nilai r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan limit r^n untuk semua nilai r tanpa terkecuali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus |r| < 1</li>
    <li>Kasus r = 1</li>
    <li>Kasus r = −1 dan |r| > 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan r^n menuju 0 bila |r| < 1, tetap 1 bila r = 1, berayun tanpa limit bila r = −1, dan membesar tanpa batas bila |r| > 1. Khusus r = 0 barisannya nol sejak suku kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan nilai mutlak r, bandingkan dengan 1, periksa tanda negatifnya.</li>
    <li>Tetapkan perilakunya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (0,9)^n → 0; (−0,5)^n → 0; (−1)^n divergen; (1,1)^n → ∞. Latihan: tentukan limit (2/3)^n dan (−4/3)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai konvensi bahwa r^n untuk n bilangan asli tidak menimbulkan kasus 0^0.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan dipakai pada deret geometri Buku 30 Bab 2 serta deret pangkat Buku 31 Bab 2. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian barisan geometri dan tujuh kasus r^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan (−1)^n menuju 0 hanya karena nilai mutlaknya tidak membesar.</p>

  </details>

  <details>
  <summary><h3>D. Barisan polinomial dan derajatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan limit barisan polinomial dari tanda dan derajat suku tertingginya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku berderajat tertinggi</li>
    <li>Tanda koefisien terdepan</li>
    <li>Perilaku menuju ±∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan polinomial, suku berderajat tertinggi menentukan perilaku untuk n besar. Derajat positif memberi divergensi menuju ±∞ sesuai tanda koefisien terdepannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan derajat dan koefisien terdepan, abaikan suku berderajat rendah.</li>
    <li>Simpulkan arah divergensinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = −2n³ + 100n menuju −∞ karena suku −2n³ mendominasi. Latihan: tentukan perilaku b_n = 5n² − 1000n + 7 untuk n besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendekatan polinomial pada fungsi lain; itu masuk Buku 32 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk rasional Bab 6 dan menjadi bahan perbandingan pangkat pada Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 barisan geometri dan penerapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit dari suku berderajat rendah yang nilainya kebetulan lebih besar pada n kecil.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan ketiga jenis barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah pemeriksaan yang tepat berdasarkan jenis barisan yang dihadapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri beda tetap</li>
    <li>Ciri rasio tetap</li>
    <li>Ciri bentuk polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga jenis barisan dibedakan oleh cara memperoleh suku berikutnya: penambahan tetap, perkalian tetap, atau rumus polinomial. Pengenalan jenis ini menentukan uji mana yang dipakai lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa selisih.</li>
    <li>Rasio.</li>
    <li>Bentuk rumus.</li>
    <li>Pilih uji yang sesuai dan tuliskan kesimpulannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2, 6, 18, 54, ... bergaris r = 3 sehingga divergen, bukan aritmetika. Latihan: klasifikasikan 1, 4, 9, 16, ... dan 1, 3, 5, 7, ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa satu klasifikasi tunggal; barisan tertentu dapat ditulis dalam lebih dari satu bentuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke perbandingan laju pertumbuhan pada Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan geometri dan limit r^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan barisan hanya dari selisih pertama tanpa memeriksa keseragaman polanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan Laju Pertumbuhan: Pangkat, Eksponen, Faktorial</h2></summary>

<p><strong>Batas bab:</strong> Urutan yang dibangun bersifat kualitatif: cukup menyatakan mana yang menang untuk n besar. Bukti formal lewat aturan L'Hôpital berulang dirujuk pada Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menyusun urutan laju pertumbuhan antara pangkat, eksponen, dan faktorial, lalu memakainya untuk menetapkan limit nisbah.</p>

  <details>
  <summary><h3>A. Tangga pertumbuhan logaritma, pangkat, eksponen, faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan keempat jenis pertumbuhan dan memakainya untuk menebak limit nisbah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Logaritma paling lambat</li>
    <li>Eksponen mengalahkan pangkat</li>
    <li>Faktorial mengalahkan eksponen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n besar berlaku log n ≪ n^p ≪ a^n ≪ n! dengan p > 0 dan a > 1. Jenis yang lebih kanan menang bila keduanya muncul dalam satu nisbah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali jenis pembilang dan penyebut, tentukan pemenangnya menurut tangga.</li>
    <li>Simpulkan limit nisbahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n²/2^n → 0, sedangkan 2^n/n² → ∞ dan n!/2^n → ∞. Latihan: tentukan limit n^10/1,1^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi bukti formal tangga ini; bukti dipilih untuk dua kasus saja pada Subbab C dan D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan geometri dan polinomial Bab 7 dan menjadi alat pemilihan uji pada Buku 30 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 perbandingan laju pertumbuhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pangkat selalu menang karena pangkatnya besar, padahal eksponen tetap menang.</p>

  </details>

  <details>
  <summary><h3>B. Nisbah pangkat dan eksponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit n^p/a^n untuk p > 0 dan a > 1 dengan penyederhanaan bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk n^p/a^n</li>
    <li>Pengaruh p pada kecepatan</li>
    <li>Nilai a mendekati 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p > 0 dan a > 1, n^p/a^n selalu menuju 0. Mendekatnya a ke 1 memperlambat penurunan, tetapi limit tetap 0 selama a > 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis sebagai (n/a^{n/p})^p, periksa perilaku bagian dalamnya.</li>
    <li>Simpulkan limit keseluruhannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n³/2^n → 0 dengan a_10 = 1000/1024 ≈ 0,977 dan a_20 ≈ 0,0076. Latihan: hitung n²/1,5^n untuk n = 10 dan n = 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai turunan; cara itu baru muncul setelah kaitan limit fungsi dibuka pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan tangga Subbab A dan dipakai pada uji rasio serta uji akar di Buku 30 Bab 10 dan 11. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian factorial dan exponential growth.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit 0 padahal a < 1 sehingga nisbahnya justru membesar.</p>

  </details>

  <details>
  <summary><h3>C. Faktorial dan nisbah n!/n^n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir besar faktorial dan menghitung limit nisbah yang memuatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan faktorial</li>
    <li>Nisbah n!/n^n</li>
    <li>Batas atas lewat perkalian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktorial tumbuh lebih cepat daripada eksponen mana pun. Nisbah n!/n^n menuju 0 karena setiap faktor pembilang paling besar sama dengan faktor penyebut yang bersesuaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis nisbah sebagai hasil kali faktor, apit setiap faktor dengan 1/n.</li>
    <li>Gunakan metode apit.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n!/n^n = (1/n)(2/n)···(n/n) ≤ 1/n sehingga menuju 0. Latihan: tentukan limit 3^n/n! dengan uji rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aproksimasi Stirling; taksiran cukup lewat ketaksamaan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menopang uji rasio pada deret yang memuat faktorial di Buku 30 Bab 10. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh n!/n^n dan pembandingan pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung n!/n^n sebagai 1 karena pembilang dan penyebut sama-sama memuat n faktor.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat yang pangkatnya juga tumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani barisan berbentuk (1 + 1/n)^n dan n^{1/n} yang tidak masuk tangga biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk n^{1/n}</li>
    <li>Kaitan dengan eksponen dan logaritma</li>
    <li>Nilai limit 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan n^{1/n} menuju 1, meskipun tampak seperti pangkat yang membesar. Hal ini terjadi karena pertumbuhan pangkat kalah cepat dibanding akar ke-n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil logaritma suku umumnya, hitung limit logaritma itu.</li>
    <li>Kembalikan lewat eksponensial.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n^{1/n} memberi 1; 2^{1/2} ≈ 1,414; 100^{1/100} ≈ 1,047; 10000^{1/10000} ≈ 1,0009. Latihan: tentukan limit (3n)^{1/n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai logaritma secara ringkas; penggunaannya yang sistematis ada pada Bab 10 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan dipakai pada uji akar di Buku 30 Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 contoh barisan dengan faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit ∞ karena pangkatnya naik, padahal akar ke-n menekannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menetapkan pemenang nisbah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemenang pertumbuhan pada nisbah campuran dan menyebut alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah campuran tiga jenis</li>
    <li>Alasan pemilihan</li>
    <li>Pemeriksaan dengan suku besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada nisbah campuran, pemenangnya adalah jenis paling kanan pada tangga pertumbuhan yang muncul di pembilang atau penyebut. Alasannya wajib disebut, bukan hanya hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar jenis yang muncul, urutkan menurut tangga, tentukan sisi pemenang.</li>
    <li>Tuliskan limit beserta alasannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (n! + 3^n)/(n^5 + 2^n) → ∞ karena faktorial di pembilang mengalahkan semua penyebut. Latihan: tentukan limit (n^3 + 2^n)/(n! + 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan eksak; yang dinilai ketepatan alasan dan arah hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan menjadi bekal peta keputusan uji deret pada Buku 30 Bab 12. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian factorial dan exponential growth.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pemenang dari suku yang angkanya kebetulan besar pada n kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendahuluan Barisan Rekursif dan Pola Barisannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada barisan rekursif orde satu yang sederhana. Penyelesaian tertutup untuk barisan rekursif umum dan persamaan beda menjadi isi cabang lain.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan barisan yang didefinisikan lewat suku sebelumnya, menghitung suku-sukunya, lalu menebak perilaku jangka panjangnya.</p>

  <details>
  <summary><h3>A. Bentuk rekursif dan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan barisan rekursif lengkap dengan syarat awalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus a_{n+1} dari a_n</li>
    <li>Syarat awal a_1</li>
    <li>Kecukupan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan rekursif menyatakan suku berikutnya sebagai fungsi suku sebelumnya. Tanpa syarat awal, barisan seperti ini tidak menentukan nilai apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan syarat awal, tulis rumus peralihannya.</li>
    <li>Hitung suku-suku berikut satu per satu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 2 dan a_{n+1} = 3a_n − 1 memberi 2; 5; 14; 41; ... Latihan: hitung empat suku pertama untuk b_1 = 1 dan b_{n+1} = b_n/2 + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut rumus tertutup; cukup nilai suku dan pola perilakunya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pola suku Bab 1 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan rekursif dan contoh Fibonacci.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus rekursif tanpa syarat awal sehingga barisannya tidak tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Iterasi: menghitung suku demi suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suku ke-n barisan rekursif secara berurutan tanpa melewatkan langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan berurutan</li>
    <li>Tabel iterasi</li>
    <li>Pemeriksaan tiap langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi adalah pemakaian rumus peralihan berulang. Ketelitian pada setiap langkah penting karena galat satu langkah terbawa ke semua suku berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabel n dan a_n, hitung satu suku per baris.</li>
    <li>Periksa hasilnya dengan substitusi balik.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 1 dan a_{n+1} = (a_n + 2)/2 memberi 1; 1,5; 1,75; 1,875; ... Latihan: iterasi lima langkah untuk c_1 = 4 dan c_{n+1} = √c_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pembulatan secara rinci; hal itu menjadi isi Buku 33 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan kestabilan di Bab 18. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 barisan yang didefinisikan secara rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil suku lama karena tidak memperbarui nilai antar langkah.</p>

  </details>

  <details>
  <summary><h3>C. Titik tetap dan arti limitnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tetap barisan rekursif dan menjelaskan hubungannya dengan nilai limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan L = f(L)</li>
    <li>Titik tetap sebagai calon limit</li>
    <li>Syarat tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap adalah nilai L yang memenuhi L = f(L), yaitu calon limit barisan rekursif a_{n+1} = f(a_n). Titik tetap baru menjadi limit bila barisannya memang konvergen ke sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis persamaan L = f(L), selesaikan.</li>
    <li>Periksa apakah barisannya mendekati titik tetap yang dipilih.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_{n+1} = (a_n + 2)/2 memberi L = (L + 2)/2 sehingga L = 2, dan barisannya memang menuju 2. Latihan: cari titik tetap d_{n+1} = 0,5 d_n + 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat cukup lewat turunan f; itu masuk Buku 33 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bekal nilai limit tanpa rumus tertutup pada Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh iterasi titik tetap sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik tetap adalah limit tanpa memeriksa kekonvergenan barisannya.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan limit rekursif lewat titik tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai limit barisan rekursif setelah keberadaan limitnya dijamin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaminan keberadaan lebih dahulu</li>
    <li>Substitusi L ke rumus</li>
    <li>Pemilihan akar yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menentukan nilai limit, keberadaan limit harus dijamin lebih dahulu, misalnya lewat teorema barisan monoton terbatas. Setelah itu nilai L dicari dari persamaan titik tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan kenaikan dan keterbatasan, tulis L = f(L), selesaikan.</li>
    <li>Buang akar yang tidak sesuai rentang suku.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 1 dan a_{n+1} = √(2 + a_n) memberi L² = 2 + L sehingga L = 2 atau L = −1, dan yang sah L = 2. Latihan: tentukan limit b_1 = 2 dan b_{n+1} = √(6 + b_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai teorema Bab 4 tanpa mengulang buktinya; pemilihan akar didasarkan pada tanda suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan memakai teorema barisan monoton terbatas Bab 4 Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan rekursif dan contoh Fibonacci.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar negatif padahal semua suku barisannya positif.</p>

  </details>

  <details>
  <summary><h3>E. Pola barisan rekursif klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola pada barisan rekursif terkenal dan menaksir pertumbuhannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan Fibonacci</li>
    <li>Rasio suku berdekatan</li>
    <li>Pertumbuhan menyerupai geometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan Fibonacci a_1 = a_2 = 1 dan a_{n+1} = a_n + a_{n−1} tumbuh mengikuti pola geometri dengan rasio mendekati 1,618. Rasio suku berdekatan itulah yang konvergen, bukan suku-sukunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung beberapa suku, hitung rasio berdekatan.</li>
    <li>Amati arah rasio itu untuk n besar.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1; 1; 2; 3; 5; 8; 13; 21 dengan rasio 1; 2; 1,5; 1,667; 1,6; 1,625; 1,615; ... Latihan: hitung lima rasio berikutnya dan bandingkan dengan 1,618.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus Binet; cukup ditunjukkan pola rasionya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Bab 9 dan menyiapkan pemeriksaan kekonvergenan pada Bab 12 serta studi kasus Bab 24. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian recursively defined sequences.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan Fibonacci konvergen padahal sukunya membesar tanpa batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kaitan Limit Barisan dengan Limit Fungsi</h2></summary>

<p><strong>Batas bab:</strong> Kaitan hanya berlaku satu arah: bila limit fungsi ada maka limit barisan mengikutinya, tetapi limit barisan dapat ada tanpa limit fungsinya. Syarat kesamaan ini ditegaskan pada Subbab E.</p>

<p><strong>Catatan:</strong> Bab ini menghubungkan limit barisan dengan limit fungsi bersambung sehingga aturan dari kalkulus diferensial dapat dipakai.</p>

  <details>
  <summary><h3>A. Teorema jembatan barisan dan fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai limit fungsi untuk menyimpulkan limit barisan yang bersesuaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi f dengan f(n) = a_n</li>
    <li>Limit di tak hingga</li>
    <li>Arah kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila f terdefinisi untuk x ≥ 1 dan f(n) = a_n, maka limit f(x) untuk x menuju tak hingga sama dengan limit barisannya. Dengan demikian aturan limit fungsi dapat dipinjam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari fungsi yang cocok, hitung limit fungsinya.</li>
    <li>Pindahkan hasilnya ke barisan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = (3n² − 1)/(5n² + 10), fungsi f(x) = (3x² − 1)/(5x² + 10) memberi limit 3/5. Latihan: tentukan limit (1 + 4/n)^n lewat fungsi (1 + 4/x)^x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teoremanya; teorema dipakai sebagai jembatan kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji dasar Bab 2 dan membuka pemakaian alat diferensial pada Subbab B sampai D. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, Teorema 1 limit fungsi memberi limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai fungsi yang tidak memenuhi f(n) = a_n sehingga hasilnya tidak berlaku bagi barisan.</p>

  </details>

  <details>
  <summary><h3>B. Aturan L'Hôpital untuk barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan L'Hôpital pada barisan bentuk 0/0 dan ∞/∞ setelah diubah menjadi limit fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat bentuk tak tentu</li>
    <li>Turunan pembilang dan penyebut</li>
    <li>Pengulangan bila perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan L'Hôpital menyatakan limit nisbah dua fungsi sama dengan limit nisbah turunannya bila bentuknya 0/0 atau ∞/∞. Aturan ini hanya dipakai pada limit fungsi, bukan langsung pada barisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah barisan menjadi fungsi, pastikan bentuknya tak tentu, turunkan pembilang dan penyebut.</li>
    <li>Hitung limitnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limit (ln n)/n adalah 0 karena turunan 1/x dibagi 1 menuju 0. Latihan: tentukan limit n²/e^n lewat dua kali L'Hôpital.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai L'Hôpital pada barisan faktorial; bentuk itu lebih tepat lewat uji rasio.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada Subbab C serta uji integral di Buku 30 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penggunaan L'Hôpital pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan L'Hôpital pada bentuk yang bukan 0/0 atau ∞/∞ sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Logaritma sebagai alat bantu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani barisan berbentuk pangkat berpangkat dengan mengambil logaritmanya lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil ln a_n</li>
    <li>Limit logaritma</li>
    <li>Kembali lewat eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan berbentuk a_n = b_n^{c_n}, ambil logaritmanya sehingga menjadi c_n ln b_n. Setelah limit logaritmanya diperoleh, nilai limit aslinya adalah eksponensial dari hasil itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil logaritma, sederhanakan, hitung limitnya.</li>
    <li>Kembalikan dengan e^{hasil}.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = (1 + 1/n)^n memberi ln a_n = n ln(1 + 1/n) → 1 sehingga a_n → e. Latihan: tentukan limit (1 + 2/n)^{3n} dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai kesinambungan fungsi eksponen tanpa membuktikannya; sifat itu diterima sebagai baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyambung ke bentuk 1^∞ pada Bab 14 serta uji akar di Buku 30 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema kaitan limit fungsi dan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan hasil logaritma tanpa eksponensial sehingga nilainya salah skala.</p>

  </details>

  <details>
  <summary><h3>D. Barisan yang limitnya ada meski limit fungsinya tidak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa arah sebaliknya tidak berlaku dan memberi contoh pembandingnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi berayun</li>
    <li>Barisan pada titik teratur</li>
    <li>Kesimpulan satu arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan sin(nπ) bernilai 0 untuk semua n sehingga konvergen ke 0, sedangkan fungsi sin(πx) tidak memiliki limit untuk x menuju tak hingga. Jadi limit fungsi yang tidak ada tidak menghalangi limit barisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan nilai barisan pada indeks bilangan asli, periksa perilaku fungsinya.</li>
    <li>Bandingkan kedua hasilnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = cos(2πn) = 1 untuk semua n, sedangkan cos(2πx) berayun. Latihan: berikan contoh serupa dengan fungsi sinus dan jelaskan bedanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai contoh yang melibatkan fungsi tak kontinu; cukup fungsi trigonometri baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyeimbangkan Subbab A dan menjadi peringatan pada Bab 17 tentang kesalahan menyimpulkan terlalu cepat. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh perhitungan limit lewat fungsi bersambung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan divergen hanya karena fungsi bersambungnya tidak punya limit.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun jembatan yang sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih fungsi yang tepat dan memeriksa syaratnya sebelum memindahkan hasil limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan fungsi</li>
    <li>Pemeriksaan domain</li>
    <li>Kesamaan nilai pada bilangan asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan hanya sah bila fungsi terdefinisi pada seluruh x yang dibutuhkan dan nilainya pada bilangan asli sama dengan suku barisan. Fungsi yang hanya cocok pada beberapa titik tidak memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan fungsi, periksa domainnya untuk x ≥ 1, periksa kesamaan f(n) = a_n.</li>
    <li>Hitung limit fungsinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = n^{1/n} dipakai f(x) = x^{1/x} yang terdefinisi untuk x ≥ 1. Latihan: pilih fungsi untuk b_n = (1 + 3/n)^n dan periksa syaratnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke kasus fungsi yang terdefinisi hanya pada bilangan bulat; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 10 dan menyiapkan pemilihan alat pada Bab 14 serta bukti pada Bab 15. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, Teorema 1 limit fungsi memberi limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih fungsi yang pada bilangan asli tidak sama dengan suku barisan sehingga hasilnya tidak dapat dipindahkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sifat Limit dan Pertidaksamaan pada Barisan</h2></summary>

<p><strong>Batas bab:</strong> Ketaksamaan tegas tidak selalu terbawa menjadi ketaksamaan tegas pada limit. Penyimpangan ini menjadi fokus Subbab C dan D.</p>

<p><strong>Catatan:</strong> Bab ini membahas bagaimana ketaksamaan antar suku terbawa ke limit, termasuk batas yang tidak boleh dilanggar dan kasus kesamaan yang hilang.</p>

  <details>
  <summary><h3>A. Ketaksamaan yang terbawa ke limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan ketaksamaan a_n ≤ b_n menjadi perbandingan limit yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat a_n ≤ b_n</li>
    <li>Kesimpulan A ≤ B</li>
    <li>Ketaksamaan tidak tegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_n ≤ b_n untuk semua n besar dan kedua barisan konvergen, maka limitnya memenuhi A ≤ B. Tanda sama dengan tetap dipertahankan; tanda tegas belum tentu bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa ketaksamaan sukunya, pastikan kedua limit ada.</li>
    <li>Tuliskan kesimpulan dengan tanda tidak tegas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 − 1/n < 1 + 1/n memberi limit 1 ≤ 1, bukan 1 < 1. Latihan: tentukan perbandingan limit 2 − 1/n² dan 2 + 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan sifat ini; sifat dipakai sebagai akibat kelengkapan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan metode apit Bab 5 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sifat urutan pada limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan dengan tanda tegas padahal limitnya dapat sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas bawah dan batas atas limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai batas suku untuk membatasi nilai limit, atau menunjukkan bahwa limitnya tidak mungkin di luar batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dari ketaksamaan suku</li>
    <li>Limit di dalam selang</li>
    <li>Pemakaian untuk menolak nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila m ≤ a_n ≤ M untuk semua n besar, maka limit barisan (bila ada) juga berada dalam [m, M]. Sifat ini dipakai untuk menolak calon limit yang berada di luar batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan batas bawah dan atas suku, periksa calon limitnya.</li>
    <li>Simpulkan apakah calon itu mungkin.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/n² selalu di antara 0 dan 1 sehingga limitnya tidak mungkin 2. Latihan: tentukan batas yang sah untuk (n + 3)/(n + 1) dan periksa calon limit 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut batas terketat; yang dinilai kesahihan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan nilai limit rekursif di Bab 9 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 sifat perbandingan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai limit dari batas suku tanpa memeriksa keberadaan limitnya.</p>

  </details>

  <details>
  <summary><h3>C. Ketaksamaan tegas yang hilang di limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ketaksamaan tegas dapat menjadi kesamaan setelah diambil limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh a_n < b_n</li>
    <li>Limit sama</li>
    <li>Penjelasan lewat selisih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan tegas pada suku tidak menjamin ketegasan pada limit. Selisih b_n − a_n dapat menuju 0 sehingga kedua limit bertemu di satu nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih kedua barisan, tunjukkan selisih itu menuju 0.</li>
    <li>Simpulkan limitnya sama.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/n > 0 untuk semua n, tetapi limitnya 0 sehingga ketegasan hilang. Latihan: tunjukkan 1 + 1/n > 1 tetapi limitnya 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke kasus barisan yang selisihnya tidak menuju nol; kasus itu justru mempertahankan ketegasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas Subbab A dan menjadi bahan kesalahan umum pada Bab 17. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh pelanggaran arah ketaksamaan pada limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit barisan positif selalu positif karena semua sukunya positif.</p>

  </details>

  <details>
  <summary><h3>D. Sifat urutan pada operasi limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai sifat urutan bersama aritmetika limit untuk membandingkan dua barisan konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan selisih</li>
    <li>Perbandingan hasil bagi</li>
    <li>Pemeriksaan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_n → A dan b_n → B dengan A < B, maka untuk n besar berlaku a_n < b_n. Sebaliknya a_n ≤ b_n tidak menjamin A < B. Arah pemakaian sifat ini penting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung kedua limit, bandingkan nilainya.</li>
    <li>Simpulkan perbandingan suku hanya bila limitnya benar-benar berbeda.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 2 + 1/n dan b_n = 3 − 1/n memberi A = 2 < 3 = B sehingga a_n < b_n untuk n besar. Latihan: bandingkan c_n = 1 − 1/n dan d_n = 1 + 1/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyebut ambang N secara eksplisit; cukup dinyatakan berlaku untuk n besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan C serta menyiapkan pembuktian pada Bab 15 Subbab D. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian limit barisan dan ketaksamaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan limit untuk menyimpulkan perbandingan yang berlaku untuk semua indeks.</p>

  </details>

  <details>
  <summary><h3>E. Nilai mutlak dan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hubungan limit nilai mutlak dengan limit barisan aslinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat |a_n| → 0</li>
    <li>Arah sebaliknya tidak berlaku</li>
    <li>Pemakaian pada barisan berayun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila |a_n| menuju 0 maka a_n juga menuju 0. Namun bila |a_n| menuju L ≠ 0, barisan aslinya belum tentu konvergen karena tandanya dapat berayun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung limit nilai mutlaknya, periksa apakah hasilnya nol.</li>
    <li>Simpulkan hanya pada kasus nol.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |(−1)^n/n| = 1/n → 0 sehingga (−1)^n/n → 0. Latihan: jelaskan mengapa |(−1)^n| = 1 tidak memberi limit bagi (−1)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai sifat serupa untuk limit tak hingga; hanya limit berhingga yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada uji deret berganti di Buku 30 Bab 13 serta konvergensi mutlak Bab 14. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 sifat perbandingan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan konvergen dari fakta nilai mutlaknya konvergen ke bilangan bukan nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kebergantungan Cauchy, Teorema Bolzano-Weierstrass, dan Sub-barisan Konvergen</h2></summary>

<p><strong>Batas bab:</strong> Barisan Cauchy hanya diperkenalkan sebagai ciri: suku-suku akhirnya saling berdekatan. Bukti kesetaraannya dengan kekonvergenan disimpan untuk Buku 39.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sub-barisan, sifat Cauchy secara pengantar, serta jaminan bahwa setiap barisan terbatas memiliki sub-barisan yang konvergen.</p>

  <details>
  <summary><h3>A. Sub-barisan: memilih sebagian indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk sub-barisan dari barisan yang diketahui dan menentukan limitnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks naik n_1 < n_2 < ...</li>
    <li>Penulisan a_{n_k}</li>
    <li>Limit tetap sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sub-barisan dibentuk dengan memilih indeks yang naik dan mengambil suku pada indeks itu. Bila barisan aslinya konvergen ke L, setiap sub-barisannya juga konvergen ke L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih aturan indeks, tulis suku sub-barisannya.</li>
    <li>Hitung limitnya dengan aturan yang sama.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari a_n = 1/n diambil indeks n_k = 2k sehingga sub-barisannya 1/(2k) → 0. Latihan: bentuk sub-barisan dari a_n = n/(n+1) dengan indeks n_k = k².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sub-barisan dengan indeks tidak beraturan; indeks selalu berbentuk rumus sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan berayun Bab 2 dan menjadi alat utama Subbab B dan C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sub-barisan dan catatan Bolzano-Weierstrass.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil indeks yang tidak naik sehingga hasilnya bukan sub-barisan.</p>

  </details>

  <details>
  <summary><h3>B. Barisan berayun dan dua sub-barisan berbeda limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketidakkonvergenan dengan menunjukkan dua sub-barisan yang limitnya berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sub-barisan genap dan ganjil</li>
    <li>Dua nilai berbeda</li>
    <li>Kesimpulan divergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua sub-barisan dari satu barisan menuju nilai berbeda, barisan aslinya tidak konvergen. Cara ini lebih ringkas daripada memeriksa definisi epsilon secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih dua aturan indeks, hitung limit masing-masing sub-barisan, bandingkan hasilnya.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari a_n = (−1)^n diperoleh a_{2k} = 1 dan a_{2k−1} = −1 sehingga barisannya divergen. Latihan: selidiki b_n = cos(nπ/2) dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai sub-barisan yang lebih rumit daripada pemisahan ganjil-genap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan deret berganti di Buku 30 Bab 13. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh sub-barisan dengan limit berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari satu sub-barisan yang divergen padahal barisan aslinya bisa konvergen.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Bolzano-Weierstrass</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema dan memakainya untuk menjamin adanya sub-barisan konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat terbatas</li>
    <li>Jaminan sub-barisan konvergen</li>
    <li>Letak limit di dalam batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap barisan terbatas memiliki paling sedikit satu sub-barisan yang konvergen. Limit sub-barisan itu berada di dalam batas barisan aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa keterbatasan barisan, gunakan teorema untuk menjamin sub-barisan.</li>
    <li>Tentukan arah limitnya dari batas.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = sin(n) terbatas antara −1 dan 1 sehingga memiliki sub-barisan konvergen. Latihan: jelaskan mengapa b_n = n/(n+1) memenuhi syarat teorema ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teoremanya; bukti lewat selang bersarang cukup disebut pada Bab 3 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menopang tinjauan sifat pada Bab 13. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, sub-barisan dan barisan Cauchy secara pengantar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema pada barisan tak terbatas sehingga jaminannya tidak berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Ciri Cauchy secara pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri barisan Cauchy dan membedakannya dari sekadar barisan terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku-suku akhir berdekatan</li>
    <li>Tanpa menyebut nilai limit</li>
    <li>Cauchy berarti konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan disebut Cauchy bila untuk setiap toleransi positif, suku-suku setelah indeks tertentu saling berjarak kurang dari toleransi itu. Ciri ini tidak menyebut nilai limit, tetapi tetap menjamin kekonvergenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil dua indeks besar, tulis jarak antar sukunya, tunjukkan jarak itu menuju nol.</li>
    <li>Simpulkan ciri Cauchy.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 1/n memenuhi |a_m − a_n| ≤ 1/min(m,n) sehingga Cauchy. Latihan: tunjukkan b_n = 1/n² juga memenuhi ciri itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti kesetaraan Cauchy dan konvergen menjadi isi Buku 39; di sini ciri dipakai sebagai alat periksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi bekal rangkuman sifat pada Bab 13. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 sub-barisan dan teorema titik batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap barisan terbatas sebagai Cauchy padahal barisan berayun bukan Cauchy.</p>

  </details>

  <details>
  <summary><h3>E. Pemakaian bersama ketiga alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara sub-barisan, Bolzano-Weierstrass, dan ciri Cauchy sesuai pertanyaan yang diajukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan nilai limit</li>
    <li>Pertanyaan jaminan keberadaan</li>
    <li>Pertanyaan kedekatan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sub-barisan dipakai untuk membuktikan ketidakkonvergenan atau menghitung limit bagian, Bolzano-Weierstrass untuk menjamin keberadaan sub-barisan, dan ciri Cauchy untuk memeriksa kedekatan suku tanpa nilai limit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Baca pertanyaannya, pilih alat yang sesuai, jalankan langkahnya.</li>
    <li>Nyatakan kesimpulan yang benar-benar diperoleh.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menolak kekonvergenan (−1)^n dipakai dua sub-barisan, bukan ciri Cauchy. Latihan: pilih alat untuk menunjukkan bahwa barisan terbatas selalu punya titik kumpul.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian kesetaraan antar alat; pemilihan alat menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 12 dan menyambung ke rangkuman sifat limit pada Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sub-barisan dan catatan Bolzano-Weierstrass.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Bolzano-Weierstrass untuk menyimpulkan barisan aslinya konvergen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Eksistensi dan Keunikan Batas: Rangkuman Sifat</h2></summary>

<p><strong>Batas bab:</strong> Bab ini bersifat merangkum, bukan menambah teorema baru. Rujukan tiap sifat diarahkan ke bab tempat sifat itu dibangun agar tidak terjadi pengulangan pembahasan.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun sifat-sifat limit barisan yang telah dibangun pada bab sebelumnya menjadi satu daftar kerja beserta syarat pemakaiannya.</p>

  <details>
  <summary><h3>A. Keunikan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa satu barisan tidak dapat memiliki dua limit berhingga yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Andaikan dua limit</li>
    <li>Selisih tetap positif</li>
    <li>Pertentangan dengan definisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit barisan, bila ada, tunggal. Andaikan ada dua nilai A dan B dengan A ≠ B, maka suku-suku jauh harus berada dekat keduanya sekaligus, dan itu mustahil bila jaraknya melebihi |A − B|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan dua limit berbeda, ambil toleransi lebih kecil dari setengah jaraknya.</li>
    <li>Tunjukkan pertentangannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/n tidak mungkin menuju 0 dan 0,001 sekaligus. Latihan: jelaskan pertentangannya untuk calon limit 2 dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun bukti epsilon secara penuh; inti pertentangannya saja yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum definisi kerja Bab 2 dan menjadi dasar seluruh sifat pada Subbab B sampai E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 keunikan limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap barisan berayun memiliki dua limit sekaligus alih-alih tidak memiliki limit.</p>

  </details>

  <details>
  <summary><h3>B. Sifat aljabar yang sudah dibangun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sifat aljabar yang tepat dan menyebutkan syarat berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah dan selisih</li>
    <li>Hasil kali dan pangkat</li>
    <li>Hasil bagi dengan syarat penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelima sifat aljabar limit barisan (jumlah, selisih, kelipatan, hasil kali, hasil bagi) menuntut limit bagian-bagiannya ada dan, untuk hasil bagi, penyebutnya tidak menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uraikan barisan menjadi bagian-bagian, periksa syarat tiap sifat.</li>
    <li>Gabungkan hasilnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (3 + 1/n)(2 − 1/n²)/(1 + 1/n) → 3 · 2/1 = 6. Latihan: hitung limit (n² + 1)/(n² + n) · (1 − 1/n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti sifat-sifat ini; rujukannya ada pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan menjadi bekal perhitungan pada Subbab C serta Bab 14. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, daftar sifat dan contoh penerapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat hasil bagi padahal penyebutnya menuju nol.</p>

  </details>

  <details>
  <summary><h3>C. Sifat urutan dan apitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara sifat urutan dan teorema apit sesuai bentuk barisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan suku</li>
    <li>Pengapit dengan limit sama</li>
    <li>Peran nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat urutan memindahkan ketaksamaan suku ke limit, sedangkan teorema apit menetapkan nilai limit dari dua pengapit. Keduanya berbeda fungsi: yang satu membandingkan, yang lain menetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah bentuknya dapat dibandingkan atau perlu diapit, pilih sifatnya.</li>
    <li>Jalankan langkah yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan (−1)^n/n butuh apitan, sedangkan 1 − 1/n cukup dengan sifat urutan. Latihan: tentukan metode untuk sin(n)/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemakaian keduanya sekaligus; contoh dipilih agar salah satunya jelas lebih tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dan Bab 11 serta menjadi bekal pemilihan alat pada Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 ringkasan sifat limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat urutan pada barisan berayun sehingga tanda ketaksamaannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Sifat keberadaan tanpa nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pernyataan keberadaan limit dari pernyataan nilai limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema monoton terbatas</li>
    <li>Bolzano-Weierstrass</li>
    <li>Ciri Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ada tiga alat yang menjamin keberadaan limit tanpa memberi nilainya: teorema barisan monoton terbatas, Bolzano-Weierstrass untuk sub-barisan, dan ciri Cauchy. Nilai limitnya dicari dengan alat lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan pertanyaannya: keberadaan atau nilai. Bila keberadaan, pilih salah satu dari tiga alat.</li>
    <li>Bila nilai, pakai aritmetika limit atau titik tetap.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1 − 1/n dijamin konvergen oleh teorema monoton terbatas, sedangkan nilainya 1 diperoleh dari aritmetika limit. Latihan: tentukan alat untuk menjamin keberadaan limit barisan a_{n+1} = (a_n + 3)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketiga alat; rujukannya tersebar pada Bab 4 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 dan Bab 12 serta menyambung ke latihan bukti pada Bab 15. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, rangkuman teorema dasar barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai limit dari teorema yang hanya menjamin keberadaannya.</p>

  </details>

  <details>
  <summary><h3>E. Peta sifat dalam satu tabel kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai daftar sifat sebagai daftar periksa saat menghadapi barisan baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa bentuk</li>
    <li>Sifat yang cocok</li>
    <li>Syarat yang harus dipenuhi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar kerja memuat bentuk barisan, sifat yang dipakai, dan syaratnya. Pemakaian daftar ini mengurangi kekeliruan memilih alat dan membuat alasan tiap langkah dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali bentuk barisan, cari barisnya pada tabel, penuhi syaratnya.</li>
    <li>Tuliskan langkah beserta sifat yang dipakai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk rasional memakai sifat hasil bagi dengan syarat penyebut tidak nol; bentuk berayun memakai apitan. Latihan: susun tabel kecil untuk lima barisan pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat kasus bentuk tak tentu; kasus itu dibahas tersendiri pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menjadi bekal langsung bagi Bab 14 serta Bab 19. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, daftar sifat dan contoh penerapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat tanpa menuliskan syaratnya sehingga kesalahan tidak terlihat saat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Bentuk Tak Tentu pada Limit Barisan dan Pembanding</h2></summary>

<p><strong>Batas bab:</strong> Setiap bentuk diselesaikan dengan menulis ulang suku umum, bukan dengan menghafal hasil akhir. Aturan yang dipakai adalah aritmetika limit, apitan, dan jembatan limit fungsi.</p>

<p><strong>Catatan:</strong> Bab ini mengelompokkan bentuk tak tentu yang muncul pada barisan, menyediakan langkah penyelesaian tiap bentuk, dan menegaskan bahwa hasilnya tidak boleh ditebak dari bentuk luarnya.</p>

  <details>
  <summary><h3>A. Daftar bentuk tak tentu yang muncul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk tak tentu pada barisan dan menyebutkan penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ∞/∞</li>
    <li>Bentuk ∞ − ∞</li>
    <li>Bentuk 1^∞ dan 0·∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tak tentu muncul bila aturan aritmetika limit tidak langsung berlaku karena bagian-bagiannya tidak memiliki limit berhingga. Bentuknya harus ditulis ulang sebelum dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung limit tiap bagian, kenali bentuk yang muncul, catat bentuknya.</li>
    <li>Pilih cara penulisan ulang yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (n + 1)/(n²) bukan bentuk tak tentu karena penyebutnya jelas lebih cepat menuju tak hingga. Latihan: kenali bentuk limit n(√(n+1) − √n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memuat bentuk yang muncul pada barisan, bukan seluruh bentuk pada limit fungsi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan peringatan Bab 6 Subbab E dan menjadi peta bagi Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 bentuk tak tentu pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap bentuk yang memuat tak hingga sebagai bentuk tak tentu padahal banyak yang dapat langsung dihitung.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk ∞ dibagi ∞ dan 0 dibagi 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk ∞/∞ dan 0/0 dengan pembagian pangkat tertinggi atau L'Hôpital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi pangkat tertinggi</li>
    <li>L'Hôpital lewat fungsi</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk ∞/∞ pada barisan rasional diselesaikan dengan membagi pangkat tertinggi. Untuk bentuk yang memuat logaritma atau eksponen, L'Hôpital lewat jembatan fungsi lebih tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah ke fungsi bila perlu, pilih pembagian atau L'Hôpital, hitung limitnya.</li>
    <li>Periksa apakah hasilnya masuk akal.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (ln n)/n → 0 lewat L'Hôpital dan (3n² + n)/(n² − 4) → 3 lewat pembagian. Latihan: tentukan limit (n − √n)/(2n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai L'Hôpital pada bentuk yang bukan 0/0 atau ∞/∞; syarat itu wajib diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai jembatan limit fungsi Bab 10. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh bentuk ∞/∞ dan 1^∞ pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi pangkat tertinggi pada bentuk yang memuat faktorial sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk ∞ dikurangi ∞</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang bentuk ∞ − ∞ menjadi bentuk pecahan yang dapat dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasionalisasi selisih akar</li>
    <li>Penyamaan penyebut</li>
    <li>Faktorisasi selisih pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk ∞ − ∞ diselesaikan dengan menyatukan kedua bagian menjadi satu pecahan. Untuk selisih akar dipakai bentuk sekawan, untuk selisih pecahan dipakai penyamaan penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ulang sebagai satu pecahan, sederhanakan.</li>
    <li>Hitung limitnya dengan aturan biasa.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(n² + n) − n = n/(√(n² + n) + n) → 1/2. Latihan: tentukan limit √(4n² + 3n) − 2n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai ekspansi deret untuk aproksimasi akar; cara itu masuk Buku 32 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan melengkapi bentuk tak tentu dari selisih akar pada Bab 5 Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 bentuk tak tentu pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih dua bentuk tak hingga sebagai nol karena keduanya sama-sama tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk satu pangkat tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk 1^∞ dengan logaritma dan mengenali hasil bakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil logaritma</li>
    <li>Limit logaritma berhingga</li>
    <li>Hasil e^L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 1^∞ muncul pada barisan seperti (1 + k/n)^n. Penyelesaiannya lewat logaritma: limit logaritmanya berhingga, lalu hasil akhirnya adalah eksponensial dari nilai itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil logaritma suku umum, sederhanakan menjadi bentuk 0/0, hitung limitnya.</li>
    <li>Kembalikan lewat eksponen.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + 3/n)^n → e³ ≈ 20,09 dan (1 − 2/n)^n → e^(−2) ≈ 0,135. Latihan: tentukan limit (1 + 1/(2n))^{n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membedakan bentuk 1^∞ dari bentuk 0^0 secara rinci; keduanya diselesaikan lewat logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai barisan e pada Bab 4 Subbab E. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh (1 + 1/n)^n dan n^{1/n}.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit 1 karena pangkalnya menuju 1 tanpa memperhatikan pangkatnya.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk nol kali tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bentuk 0·∞ menjadi bentuk pecahan sebelum dihitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pindahkan satu faktor ke penyebut</li>
    <li>Pemilihan arah pemindahan</li>
    <li>Pemeriksaan bentuk hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 0·∞ diubah menjadi 0/0 atau ∞/∞ dengan memindahkan salah satu faktor ke penyebut. Pemilihan arah didasarkan pada bentuk mana yang lebih mudah diturunkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis hasil kali sebagai pecahan, periksa bentuk barunya, hitung dengan L'Hôpital atau pembagian.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (ln n)/n = (1/n)·ln n dibaca sebagai 0·∞ tetapi ditulis sebagai ln n / n sehingga limitnya 0. Latihan: tentukan limit n · sin(1/n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret untuk sin(1/n); pendekatan itu baru dipakai pada Buku 32 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyambung ke pemilihan alat pada Subbab F. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penyelesaian bentuk tak tentu lewat fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan faktor ke penyebut tanpa memeriksa bentuk baru yang muncul.</p>

  </details>

  <details>
  <summary><h3>F. Memilih cara penyelesaian yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah pembuka yang paling ringkas untuk setiap bentuk tak tentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenali bentuk lebih dahulu</li>
    <li>Pilih penulisan ulang</li>
    <li>Hindari langkah berlebih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan penyelesaian bentuk tak tentu bergantung pada pengenalan bentuk dan pemilihan penulisan ulang. Langkah yang salah membuka bentuk tak tentu baru yang lebih rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali bentuknya, pilih penulisan ulang yang menghasilkan pecahan sederhana, jalankan.</li>
    <li>Periksa apakah bentuk tak tentunya hilang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk √(n² + 3n) − n dipilih bentuk sekawan, bukan L'Hôpital. Latihan: pilih langkah pembuka untuk n²(1 − cos(1/n)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut jalur tercepat; yang dinilai kesahihan dan kejelasan alasannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menjadi bekal latihan bukti pada Bab 15 serta kesalahan umum pada Bab 17. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh bentuk ∞/∞ dan 1^∞ pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan L'Hôpital berulang pada bentuk yang sebenarnya dapat diselesaikan dengan satu penyederhanaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Membangun Bukti Kekonvergenan</h2></summary>

<p><strong>Batas bab:</strong> Bukti yang disusun tidak dituntut sepanjang bukti formal penuh. Yang dinilai adalah pilihan alat, urutan langkah, dan kelengkapan syarat.</p>

<p><strong>Catatan:</strong> Bab ini melatih penyusunan bukti singkat untuk tiga jenis pertanyaan: menetapkan nilai limit, menjamin keberadaan limit, dan menolak kekonvergenan.</p>

  <details>
  <summary><h3>A. Kerangka bukti nilai limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti tiga langkah untuk barisan yang limitnya dapat dihitung langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebak nilai limit</li>
    <li>Sederhanakan bentuk</li>
    <li>Tutup dengan aturan yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti nilai limit berjalan dari tebakan, penyederhanaan, lalu penutup dengan sifat aritmetika atau apitan. Setiap langkah harus menyebut sifat yang dipakai agar tidak tampak sebagai manipulasi bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis calon nilai, sederhanakan suku umum, sebut sifat yang dipakai.</li>
    <li>Tutup dengan kesimpulan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk (2n + 1)/(n + 3) bukti ditutup dengan sifat hasil bagi setelah penyebut dibagi n. Latihan: susun kerangka bukti untuk (5n² − 1)/(n² + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan kuantor secara formal; cukup alasan yang dapat diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 10 menjadi satu kerangka kerja. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 latihan pembuktian limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup bukti dengan kata 'jelas' tanpa menyebut sifat yang dipakai.</p>

  </details>

  <details>
  <summary><h3>B. Kerangka bukti keberadaan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti keberadaan limit lewat kemonotonan dan keterbatasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa kenaikan</li>
    <li>Periksa batas atas</li>
    <li>Sebut teorema penjamin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti keberadaan limit menuntut dua pemeriksaan, yaitu arah barisan dan batasnya, lalu penyebutan teorema yang menjamin kekonvergenan. Nilai limit tidak perlu dicari pada tahap ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan a_{n+1} − a_n bertanda tetap, tunjukkan batas eksplisit, sebut teorema.</li>
    <li>Simpulkan konvergen.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 2 − 1/n naik karena selisihnya positif dan terbatas oleh 2 sehingga konvergen. Latihan: susun bukti untuk b_n = 3 − 1/√n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti teoremanya; rujukannya pada Bab 4 Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Bab 4 dan menjadi bekal bukti nilai limit pada barisan rekursif. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 latihan barisan monoton terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai limit dari bukti keberadaan tanpa langkah tambahan.</p>

  </details>

  <details>
  <summary><h3>C. Kerangka bukti penolakan kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti bahwa suatu barisan divergen dengan dua cara yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dua sub-barisan</li>
    <li>Tunjukkan suku tak terbatas</li>
    <li>Sebut alasan yang dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekonvergenan ditolak dengan menunjukkan dua sub-barisan berbeda limit, atau dengan menunjukkan suku-sukunya melewati setiap batas. Kedua cara sah, tetapi tidak boleh dicampur dalam satu langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih cara, susun dua sub-barisan atau tunjukkan ketakterbatasan.</li>
    <li>Simpulkan divergensinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (−1)^n ditolak lewat sub-barisan genap dan ganjil; n² ditolak lewat ketakterbatasan. Latihan: tolak kekonvergenan n/(n + (−1)^n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai ciri Cauchy untuk menolak kekonvergenan; alat itu disiapkan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan kerangka pada Subbab A dan memakai sub-barisan Bab 12 Subbab B. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, latihan memilih alat bukti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari satu sub-barisan saja tanpa memperhatikan sub-barisan lainnya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti dengan sifat urutan dan ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti perbandingan limit yang memakai ketaksamaan suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan yang sah</li>
    <li>Kedua limit ada</li>
    <li>Kesimpulan tidak tegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti lewat ketaksamaan menuntut ketaksamaan yang berlaku untuk semua n besar dan kedua limit yang berhingga. Kesimpulan yang diperoleh selalu berbentuk tidak tegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ketaksamaan, sebutkan berlakunya untuk n besar, hitung kedua limit.</li>
    <li>Simpulkan perbandingannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena 1 − 1/n < 1 + 1/n maka limitnya memenuhi 1 ≤ 1. Latihan: susun bukti perbandingan untuk 2 − 1/n² dan 2 + 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penentuan ambang N; cukup dinyatakan berlaku untuk n besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai sifat urutan Bab 11. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh penyusunan bukti epsilon-N sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan dengan tanda tegas sehingga buktinya melampaui apa yang dibuktikan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bukti sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bukti yang sudah ditulis dan menemukan langkah yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat tiap langkah</li>
    <li>Pemeriksaan arah kesimpulan</li>
    <li>Pemeriksaan kelengkapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti diperiksa dengan tiga pertanyaan: apakah syarat tiap sifat dipenuhi, apakah arah kesimpulannya sesuai, dan apakah semua yang diklaim benar-benar sudah ditunjukkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Baca bukti baris demi baris, tandai sifat yang dipakai, periksa syaratnya.</li>
    <li>Perbaiki langkah yang tidak sah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti yang memakai hasil bagi padahal penyebutnya menuju nol perlu diganti dengan penyederhanaan. Latihan: periksa bukti buatan sendiri pada Subbab A sampai D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menilai gaya penulisan; yang dinilai kesahihan langkah dan kelengkapan syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke pengantar deret pada Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 latihan pembuktian limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan syarat karena langkahnya tampak masuk akal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Deret sebagai Penjumlahan Barisan Tanpa Batas</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan dibatasi pada gagasan dan contoh pengantar. Seluruh uji konvergensi, termasuk uji integral dan uji banding, menjadi isi Buku 30.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan deret sebagai limit jumlah parsial, sehingga pertanyaan tentang deret selalu diterjemahkan menjadi pertanyaan tentang barisan.</p>

  <details>
  <summary><h3>A. Jumlah parsial dan barisan jumlah parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk barisan jumlah parsial dari suatu deret dan menghitung beberapa sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S_n = a_1 + ... + a_n</li>
    <li>Barisan jumlah parsial</li>
    <li>Penulisan deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah parsial S_n adalah jumlah n suku pertama. Deret tak hingga dinyatakan konvergen bila barisan S_n konvergen, dan jumlah deretnya adalah limit barisan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis suku umum, bentuk S_n untuk beberapa n, susun barisannya.</li>
    <li>Periksa apakah barisannya menuju nilai tertentu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1/2 + 1/4 + 1/8 + ... memberi S_1 = 0,5; S_2 = 0,75; S_3 = 0,875 sehingga menuju 1. Latihan: susun S_1 sampai S_4 untuk deret 1/3 + 1/9 + 1/27 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai rumus jumlah deret geometri; rumus itu dibahas pada Buku 30 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan pada Bab 1 dan menjadi dasar seluruh pembahasan deret berikutnya. Sumber: Paul's Online Math Notes, *Calculus II - Series Intro*, definisi jumlah parsial dan deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku-suku deret secara langsung tanpa membentuk barisan jumlah parsial.</p>

  </details>

  <details>
  <summary><h3>B. Deret sebagai limit barisan jumlah parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan ulang pertanyaan deret menjadi pertanyaan limit barisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konvergensi deret</li>
    <li>Jumlah sebagai limit</li>
    <li>Kaitan dengan Bab 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret konvergen bila barisan jumlah parsialnya konvergen, dan jumlahnya adalah limit barisan itu. Dengan demikian seluruh alat limit barisan dari bab sebelumnya langsung berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk S_n, hitung limitnya dengan alat barisan.</li>
    <li>Tafsirkan hasilnya sebagai jumlah deret.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1/(1·2) + 1/(2·3) + ... memiliki S_n = 1 − 1/(n+1) sehingga jumlahnya 1. Latihan: tentukan jumlah deret dengan S_n = 2 − 1/2^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji konvergensi apa pun; seluruh kesimpulan diperoleh dari limit jumlah parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai definisi limit barisan Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret dan jumlah parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah deret sebagai nilai S_n untuk n tertentu yang cukup besar.</p>

  </details>

  <details>
  <summary><h3>C. Deret teleskopik sebagai contoh pembuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan jumlah parsial deret teleskopik dan menentukan jumlahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan pecahan</li>
    <li>Suku yang saling menghapus</li>
    <li>Sisa dua suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret teleskopik, suku-sukunya saling menghapus sehingga S_n menyusut menjadi selisih dua suku saja. Jumlah deretnya adalah limit dari selisih itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah suku umum menjadi selisih dua pecahan, tulis S_n, coret suku yang berpasangan.</li>
    <li>Hitung limit sisanya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(n(n+1)) = 1/n − 1/(n+1) memberi S_n = 1 − 1/(n+1) sehingga jumlahnya 1. Latihan: tentukan jumlah deret dengan suku 1/(n(n+2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai pemecahan pecahan sederhana; pemecahan yang lebih rumit dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi contoh baku pada peta uji di Buku 30 Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret teleskopik dan jumlah parsialnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret suku yang tidak benar-benar berpasangan sehingga sisa S_n keliru.</p>

  </details>

  <details>
  <summary><h3>D. Deret geometri sebagai pengenalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret geometri dan menaksir jumlahnya dari pola jumlah parsialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tetap</li>
    <li>Jumlah parsial bertingkat</li>
    <li>Kecenderungan jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri memiliki rasio tetap antar suku. Jumlah parsialnya mendekati nilai berhingga bila |r| < 1 dan membesar tanpa batas bila |r| ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan rasio, hitung beberapa jumlah parsial, amati arahnya.</li>
    <li>Simpulkan kecenderungan jumlahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1 + 1/2 + 1/4 + ... memiliki S_1 = 1; S_2 = 1,5; S_3 = 1,75; S_4 = 1,875 sehingga menuju 2. Latihan: amati jumlah parsial deret 1 + 3 + 9 + 27 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus jumlah deret geometri beserta syaratnya dibahas pada Buku 30 Bab 2, bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke pembahasan deret geometri di Buku 30. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 deret tak hingga dan jumlah parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret geometri dengan r = 2 konvergen karena sukunya masih kecil pada awal.</p>

  </details>

  <details>
  <summary><h3>E. Deret harmonik sebagai pengenalan divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa deret harmonik divergen meskipun sukunya menuju nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku menuju nol</li>
    <li>Jumlah parsial tetap membesar</li>
    <li>Contoh pengelompokan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret harmonik 1 + 1/2 + 1/3 + ... memiliki suku yang menuju nol, tetapi jumlah parsialnya membesar tanpa batas. Jadi suku menuju nol tidak cukup untuk menjamin konvergensi deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan suku-sukunya, tunjukkan setiap kelompok menyumbang paling sedikit 1/2.</li>
    <li>Simpulkan divergensinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelompok (1/3 + 1/4) > 1/2 dan (1/5 + ... + 1/8) > 1/2 sehingga S_n melewati setiap batas. Latihan: tunjukkan kelompok berikutnya juga melebihi 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap lewat uji integral disimpan untuk Buku 30 Bab 6; di sini dipakai pengelompokan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan penting bagi uji keharusan di Buku 30 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret dan jumlah parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret konvergen hanya karena suku umumnya menuju nol.</p>

  </details>

  <details>
  <summary><h3>F. Membedakan barisan dan deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan objek barisan dan deret serta akibatnya pada jenis pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek barisan a_n</li>
    <li>Objek deret jumlah S_n</li>
    <li>Perbedaan kriteria</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan menanyakan tujuan suku-sukunya, sedangkan deret menanyakan tujuan jumlah parsialnya. Barisan yang konvergen dapat menghasilkan deret yang divergen, seperti pada deret harmonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan objek yang ditanyakan, pilih barisan yang sesuai.</li>
    <li>Gunakan kriteria kekonvergenan yang tepat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/n konvergen ke 0, tetapi deret 1 + 1/2 + 1/3 + ... divergen. Latihan: bandingkan barisan 1/n² dengan deretnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menetapkan kriteria deret selain lewat jumlah parsial; uji khusus ada pada Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menjadi bekal penting bagi Bab 17 serta Buku 30 Bab 3. Sumber: Paul's Online Math Notes, *Calculus II - Series Intro*, definisi jumlah parsial dan deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan deret dengan memeriksa limit suku umumnya saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum pada Barisan dan Kekonvergenan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang sebenarnya dibangun, sehingga pembaca dapat kembali ke sumbernya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul saat menentukan limit dan membuktikan kekonvergenan, lalu menunjukkan cara memeriksa diri agar kekeliruan itu tidak lolos.</p>

  <details>
  <summary><h3>A. Menyimpulkan limit dari beberapa suku awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan menebak limit dari suku-suku awal dan memeriksa perilaku jangka panjangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku awal tidak menentukan limit</li>
    <li>Contoh barisan yang menipu</li>
    <li>Pemeriksaan indeks besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai beberapa suku awal tidak menentukan limit barisan. Barisan dapat tampak menuju satu nilai pada suku-suku kecil lalu berbelok karena bentuk suku umumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung suku pada indeks yang jauh lebih besar, periksa bentuk suku umumnya.</li>
    <li>Simpulkan dari bentuk itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = (1 + 1/n)^n suku awal 2; 2,25; 2,49 tampak lambat, tetapi limitnya e ≈ 2,718. Latihan: hitung suku ke-100 barisan itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas barisan yang suku awalnya dirancang khusus menipu; contoh diambil dari barisan baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 2 Subbab A dan menjadi peringatan bagi latihan pada Bab 19. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian common mistakes pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan limit sama dengan nilai suku ke-5 karena angkanya sudah dekat.</p>

  </details>

  <details>
  <summary><h3>B. Menganggap terbatas berarti konvergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keterbatasan dari kekonvergenan dan memberi contoh pembedanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbatas tetapi divergen</li>
    <li>Contoh (−1)^n</li>
    <li>Syarat tambahan yang diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan terbatas belum tentu konvergen; (−1)^n terbatas tetapi berayun. Keterbatasan baru memberi kekonvergenan bila disertai kemonotonan seperti pada teorema Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa keterbatasan, periksa kemonotonan atau sub-barisannya.</li>
    <li>Simpulkan hanya bila syaratnya lengkap.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (−1)^n terbatas dan divergen, sedangkan 1 − 1/n terbatas dan konvergen. Latihan: klasifikasikan sin(n) terhadap kedua sifat itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai contoh barisan yang terbatas dan monoton sebagian; cukup kasus baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 4 Subbab A dan Bab 2 Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, catatan kesalahan lazim mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema monoton terbatas pada barisan yang tidak monoton.</p>

  </details>

  <details>
  <summary><h3>C. Kekeliruan pada pembagian pangkat tertinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa langkah pembagian dan menemukan pembagian yang tidak seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi semua suku</li>
    <li>Pangkat yang dipakai</li>
    <li>Bentuk akar yang perlu hati-hati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membagi pangkat tertinggi harus dilakukan pada seluruh suku pembilang dan penyebut. Pada bentuk akar, membagi di dalam akar menuntut penyesuaian pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan pangkat tertinggi, bagi setiap suku, sederhanakan termasuk akarnya.</li>
    <li>Hitung limit tiap bagian.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (√(n² + 1))/(3n) dibagi n menjadi √(1 + 1/n²)/3 sehingga limitnya 1/3. Latihan: hitung limit (√(4n² + n))/(2n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi limit parsial; langkah ditulis utuh agar mudah diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 6 Subbab D dan Bab 8 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 catatan peringatan pada limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi sebagian suku saja sehingga bentuk barunya tidak setara dengan bentuk asal.</p>

  </details>

  <details>
  <summary><h3>D. Kekeliruan pada bentuk tak tentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pemakaian aturan pada bentuk yang tidak memenuhi syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukan 0/0 atau ∞/∞</li>
    <li>Salah menerapkan L'Hôpital</li>
    <li>Lupa mengembalikan logaritma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan L'Hôpital hanya berlaku pada bentuk 0/0 dan ∞/∞, dan pemakaian logaritma harus diakhiri dengan pengembalian lewat eksponensial. Melupakan salah satu syarat membuat hasilnya salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bentuknya, catat aturan yang dipakai, jalankan.</li>
    <li>Periksa apakah ada langkah pengembalian yang terlewat.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (n + 1)/n bukan ∞/∞ yang perlu L'Hôpital karena langsung menuju 1. Latihan: periksa apakah n^{1/n} dapat diselesaikan tanpa logaritma.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk tak tentu yang lebih rumit daripada lima bentuk baku pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 14 Subbab B sampai E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 peringatan pada pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan L'Hôpital pada bentuk 1·∞ sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada penulisan bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bukti yang melompat atau memakai kesimpulan sebagai alasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penalaran melingkar</li>
    <li>Syarat yang tidak disebut</li>
    <li>Kesimpulan melampaui bukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti menjadi tidak sah bila memakai nilai limit sebelum keberadaannya dijamin, tidak menyebut syarat, atau menyimpulkan lebih dari yang ditunjukkan. Ketiga kekeliruan ini paling sering muncul pada barisan rekursif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa urutan klaim, tandai tempat nilai limit dipakai, pastikan keberadaannya sudah dijamin.</li>
    <li>Periksa cakupan kesimpulannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis L = √(2 + L) tanpa lebih dahulu menunjukkan barisannya konvergen adalah penalaran melingkar. Latihan: perbaiki urutan bukti itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke pemeriksaan formal kuantor; cukup pemeriksaan urutan dan syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 9 Subbab D dan Bab 15 Subbab A sampai E. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, bagian common mistakes pada barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai limit sebagai alasan keberadaan limit itu sendiri.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan mencampur barisan dan deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga batas antara pertanyaan barisan dan pertanyaan deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku umum versus jumlah</li>
    <li>Deret harmonik sebagai contoh</li>
    <li>Penulisan yang membingungkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan deret tidak dijawab oleh limit suku umumnya. Deret harmonik memiliki suku menuju nol tetapi jumlahnya divergen, sehingga batas antara kedua pertanyaan harus dijaga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan objek pertanyaannya, tulis objek yang dihitung.</li>
    <li>Gunakan kriteria yang sesuai dengan objek itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pernyataan '1/n → 0' benar, sedangkan 'jumlah 1/n berhingga' salah. Latihan: tandai pernyataan yang keliru pada satu daftar soal campuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji deret; uji itu menjadi isi Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 16 Subbab F dan menjadi jembatan ke Buku 30 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 catatan peringatan pada limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan deret dengan menghitung limit suku umumnya saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Aproksimasi Numerik Batas Barisan</h2></summary>

<p><strong>Batas bab:</strong> Aproksimasi numerik hanya dipakai untuk menduga nilai, bukan untuk membuktikan. Pembuktian tetap menuntut aritmetika limit, apitan, atau teorema keberadaan.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan nilai limit lewat tabel dan grafik, sekaligus menunjukkan batas ketelitian yang dapat diharapkan dari pendekatan numerik.</p>

  <details>
  <summary><h3>A. Menyusun tabel nilai menuju limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel nilai pada indeks yang membesar dan membaca arahnya dengan hati-hati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan indeks</li>
    <li>Angka signifikan</li>
    <li>Arah nilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel nilai membantu melihat arah barisan, tetapi hanya pada indeks yang dipilih. Ketelitian angka harus cukup agar arahnya terlihat, tanpa dibanjiri angka yang tidak bermakna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih indeks berlipat, hitung suku dengan ketelitian tetap, susun tabelnya.</li>
    <li>Baca arah nilai akhirnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 1 − 1/n memberi 0,9; 0,99; 0,999; 0,9999 pada n = 10; 100; 1000; 10000 sehingga arahnya ke 1. Latihan: susun tabel serupa untuk (2n + 1)/(n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak; perhitungan dilakukan manual atau dengan kalkulator sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembacaan tabel Bab 1 dan menjadi bekal verifikasi pada Bab 24. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh pembuatan tabel nilai untuk menduga limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan tabel pada indeks kecil sehingga arah barisan belum tampak.</p>

  </details>

  <details>
  <summary><h3>B. Membaca grafik barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan grafik titik barisan dan menarik kesimpulan sementara yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pada bidang n-a_n</li>
    <li>Garis bantu calon limit</li>
    <li>Kesimpulan sementara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik barisan memperlihatkan arah dan penyebaran suku. Kesimpulan dari grafik bersifat sementara dan harus dikuatkan dengan perhitungan atau alasan bentuk suku umumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gambarkan titik, tambahkan garis bantu calon limit, amati penyebarannya.</li>
    <li>Tuliskan kesimpulan sementara.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik a_n = 3 + (−1)^n/n memperlihatkan penyebaran yang menyempit ke garis 3. Latihan: tafsirkan grafik b_n = 2 − 1/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat grafik; grafik digambar tangan dengan skala sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal pembacaan data pada Bab 22. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 perhitungan numerik barisan dan peringatan pembulatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi dari grafik tanpa memeriksa kemungkinan penyimpangan pada indeks besar.</p>

  </details>

  <details>
  <summary><h3>C. Galat pendekatan numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir selisih antara nilai suku ke-n dan calon limitnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih ke calon limit</li>
    <li>Penurunan selisih</li>
    <li>Batas ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pendekatan adalah selisih antara suku ke-n dan calon limit. Galat ini dapat dihitung bila calon limit sudah ditetapkan, dan dapat dipakai untuk menaksir indeks yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan calon limit, hitung selisihnya, periksa penurunannya saat n berlipat.</li>
    <li>Taksir indeks yang dibutuhkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 1 − 1/n galatnya 1/n sehingga n = 1000 memberi galat 0,001. Latihan: taksir indeks agar galat b_n = 1/n² kurang dari 10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat pembulatan mesin; hal itu menjadi isi Buku 33 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan analisis galat di Buku 33. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, pendekatan numerik dan batas ketelitian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung galat terhadap nilai suku sebelumnya, bukan terhadap calon limit.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya pembulatan dini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana pembulatan terlalu awal menyesatkan pembacaan limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan menutupi selisih</li>
    <li>Contoh pembulatan tiga angka</li>
    <li>Pemilihan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembulatan terlalu awal menutupi selisih kecil antar suku sehingga barisan tampak berhenti bergerak. Ketelitian harus dipilih sesuai besar selisih yang ingin diamati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung dengan angka secukupnya, bandingkan hasil pada dua ketelitian berbeda.</li>
    <li>Putuskan ketelitian yang dipakai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + 1/n)^n pada n = 1000 bernilai 2,7169; dibulatkan ke dua desimal menjadi 2,72 sehingga selisih dengan e hilang. Latihan: hitung dengan empat desimal dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat relatif secara rinci; cukup ditunjukkan akibat pembulatan dini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi peringatan pada Bab 22 serta Buku 33 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 taksiran numerik limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan konvergen karena semua nilai pada tabel sudah sama setelah dibulatkan.</p>

  </details>

  <details>
  <summary><h3>E. Kapan numerik tidak meyakinkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai keandalan dugaan numerik dan memilih cara pembuktian yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks terlalu kecil</li>
    <li>Barisan menurun sangat lambat</li>
    <li>Perlu bukti bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan numerik tidak meyakinkan bila penurunan barisan sangat lambat atau bila indeks yang dihitung masih kecil. Pada kasus itu nilai limit harus ditetapkan lewat bentuk suku umumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa kecepatan penurunan, tentukan apakah tabel sudah cukup, bila belum kembali ke bentuk suku umum.</li>
    <li>Tetapkan limit secara analitis.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (ln n)/n menurun sangat lambat sehingga tabel pada n = 100 belum meyakinkan. Latihan: jelaskan mengapa 1/n^{0,1} sulit dibaca secara numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran asimtotik; penegasan tetap lewat limit fungsi pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menjadi bekal verifikasi numerik pada Bab 24 serta Buku 33. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 perhitungan numerik barisan dan peringatan pembulatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit dari tabel yang belum menunjukkan arah yang stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Terpadu Barisan</h2></summary>

<p><strong>Batas bab:</strong> Tingkat kesulitan latihan dinaikkan bertahap, tetapi seluruh alat yang dipakai sudah dibahas pada Bab 1 sampai 18. Tidak ada materi baru pada bab ini.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang menuntut pemilihan alat dari beberapa kemungkinan, bukan pemakaian satu rumus yang baru saja diajarkan.</p>

  <details>
  <summary><h3>A. Latihan bentuk rasional dan akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan barisan berbentuk rasional dan akar dengan langkah yang tepat dan ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian pangkat tertinggi</li>
    <li>Rasionalisasi</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan rasional diselesaikan dengan pembagian pangkat tertinggi, sedangkan barisan berselisih akar memerlukan rasionalisasi. Pemilihan langkah bergantung pada bentuk sukunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali bentuknya, pilih pembagian atau rasionalisasi, sederhanakan.</li>
    <li>Hitung limit beserta alasannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (√(n² + 2n))/(n + 1) → 1 karena masing-masing bagian dibagi n. Latihan: hitung limit (3n² − 2√n)/(n² + 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai L'Hôpital untuk bentuk akar; cara itu hanya dipakai bila diperlukan pada bentuk lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 8 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, himpunan latihan limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasionalisasi pada bentuk yang cukup diselesaikan dengan pembagian sehingga langkahnya berlebih.</p>

  </details>

  <details>
  <summary><h3>B. Latihan barisan geometri dan faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji rasio atau tangga pertumbuhan pada barisan yang memuat pangkat dan faktorial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio suku berdekatan</li>
    <li>Tangga pertumbuhan</li>
    <li>Nisbah campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan yang memuat pangkat dengan basis tetap lebih mudah dibaca lewat uji rasio, sedangkan nisbah campuran lebih cepat dibaca lewat tangga pertumbuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung rasio atau bandingkan jenis pertumbuhannya, tentukan arahnya.</li>
    <li>Tuliskan limit beserta alasannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3^n/n³ → ∞ karena eksponen mengalahkan pangkat. Latihan: tentukan limit (n! + 2^n)/(n^n + 3^n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai tengah; cukup arah dan alasannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7 dan Bab 8 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 soal latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan suku pada n kecil lalu menyimpulkan arah jangka panjangnya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan bentuk tak tentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk tak tentu campuran dan menyebut bentuknya lebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk</li>
    <li>Penulisan ulang</li>
    <li>Pengembalian logaritma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap soal bentuk tak tentu dimulai dengan penamaan bentuknya. Penamaan ini menentukan penulisan ulang yang dipakai, dan pada bentuk berpangkatan menuntut pengembalian lewat eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sebut bentuknya, tulis ulang, hitung limit, periksa langkah pengembalian.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n(1 − cos(1/n)) berbentuk 0·∞ dan setelah ditulis ulang menuju 0. Latihan: tentukan limit (1 + 2/n)^{n/3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret untuk cos; pendekatan itu masuk Buku 32 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 14 dalam bentuk soal bertingkat. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 soal latihan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut bentuk tak tentu secara keliru sehingga langkah penulisan ulangnya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Latihan bukti singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bukti singkat kekonvergenan atau ketidakkonvergenan dalam lima sampai delapan baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan alat</li>
    <li>Urutan langkah</li>
    <li>Kelengkapan syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti singkat tetap menuntut pemilihan alat yang tepat, urutan langkah yang runtut, dan penyebutan syarat. Panjang bukti bukan ukuran kesahihannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan apa yang hendak ditunjukkan, pilih alat, tulis langkahnya, sebut syaratnya.</li>
    <li>Tutup kesimpulannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti bahwa (1 + (−1)^n)/n → 0 cukup lewat apitan dengan 2/n. Latihan: buktikan bahwa n/(n² + 1) konvergen dan tentukan limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan kuantor; yang dinilai kesahihan dan kelengkapan alasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 15 dalam bentuk latihan bertingkat. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Sequences*, soal latihan bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup bukti dengan kesimpulan yang lebih kuat daripada yang ditunjukkan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran dengan verifikasi numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan perhitungan analitis dan pemeriksaan numerik pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil analitis</li>
    <li>Tabel pembanding</li>
    <li>Pemeriksaan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi numerik dipakai untuk memeriksa kewajaran hasil analitis, bukan untuk menggantikannya. Bila keduanya berbeda, kesalahannya harus dicari pada langkah analitis lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung secara analitis, susun tabel pembanding, bandingkan hasilnya.</li>
    <li>Telusuri bila ada ketidaksesuaian.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: limit (1 + 1/n)^n ditetapkan e ≈ 2,718 dan tabel pada n = 1000 memberi 2,7169 sehingga hasilnya wajar. Latihan: verifikasi limit (1 − 1/n)^n dengan tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ketelitian lebih dari empat angka di belakang koma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 18 dan menutup rangkaian latihan inti Buku 29. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, himpunan latihan limit barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah hasil analitis agar cocok dengan tabel, bukan memeriksa ulang langkah analitisnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi Limit Barisan dalam Pertumbuhan dan Pendekatan</h2></summary>

<p><strong>Batas bab:</strong> Model yang dipakai adalah model diskret sederhana. Persamaan diferensial dan model kontinu menjadi isi Buku 35 sampai Buku 37.</p>

<p><strong>Catatan:</strong> Bab ini memakai limit barisan untuk menetapkan nilai akhir proses berulang, seperti bunga majemuk, populasi terbatas, dan pendekatan berulang.</p>

  <details>
  <summary><h3>A. Bunga majemuk berulang dan batas e</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir bunga majemuk untuk banyak periode dan menetapkan batas kontinunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus A(1 + r/m)^{mt}</li>
    <li>Periode m bertambah</li>
    <li>Batas e^{rt}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akhir tabungan dengan modal A, bunga r, dan m periode per tahun adalah A(1 + r/m)^{mt}. Bila m diperbesar tanpa batas, nilainya menuju A e^{rt}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan modal, bunga, dan banyak periode, hitung nilainya.</li>
    <li>Ambil limit untuk m menuju tak hingga.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modal 1000 dengan bunga 6% selama 1 tahun memberi 1060 pada m = 1; 1061,36 pada m = 4; dan 1061,84 pada batas kontinunya. Latihan: hitung untuk bunga 5% dan modal 2000.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas inflasi atau risiko; model hanya menyangkut perhitungan bunga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai barisan e pada Bab 4 dan menjadi contoh penerapan pertama limit barisan di luar matematika murni. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penerapan barisan pada bunga majemuk dan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan periode majemuk menaikkan nilai tanpa batas.</p>

  </details>

  <details>
  <summary><h3>B. Pertumbuhan populasi dengan daya dukung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca limit barisan populasi model diskret dan menafsirkan daya dukungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model rekursif populasi</li>
    <li>Titik tetap sebagai daya dukung</li>
    <li>Kestabilan sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model populasi diskret seperti p_{n+1} = p_n + k p_n(1 − p_n/M) memiliki titik tetap di 0 dan M. Populasi yang berawal di antara keduanya menuju M, yang disebut daya dukung lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis modelnya, cari titik tetapnya, hitung beberapa langkah awal.</li>
    <li>Simpulkan arah populasinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p_{n+1} = p_n + 0,5 p_n(1 − p_n/100) dengan p_1 = 10 memberi 14,5; 20,7; 28,9; 39,1 sehingga menuju 100. Latihan: hitung tiga langkah berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas osilasi atau kekacauan pada konstanta besar; hanya kestabilan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai titik tetap Bab 9 dan menjadi bekal kestabilan iterasi di Buku 33 Bab 13. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh penerapan barisan pada pertumbuhan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan populasi tumbuh tanpa batas karena kenaikan awalnya besar.</p>

  </details>

  <details>
  <summary><h3>C. Nilai sekarang dan deret pendekatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai sekarang pembayaran berulang lewat pendekatan jumlah parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskonto tiap periode</li>
    <li>Jumlah parsial</li>
    <li>Batas jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang pembayaran tetap tiap periode adalah jumlah dari pembayaran yang didiskon. Taksirannya diperoleh dari jumlah parsial, sedangkan nilai lengkapnya dari limit jumlah parsial itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Diskon setiap pembayaran, susun jumlah parsialnya, hitung beberapa suku.</li>
    <li>Taksir batasnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran 1000 tiap tahun dengan diskonto 10% memberi 909,09 + 826,45 + 751,31 = 2486,85 untuk tiga tahun. Latihan: hitung nilai sekarang untuk empat tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai rumus anuitas jadi; rumus itu diturunkan dari jumlah parsial di Buku 30 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai jumlah parsial Bab 16 dan menjadi contoh nyata bagi deret geometri di Buku 30. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 penerapan limit barisan pada model pertumbuhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan pembayaran nominal tanpa mendiskon tiap periode.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan akar dengan iterasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai iterasi sederhana untuk menghampiri nilai akar dan menetapkan batas ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus iterasi</li>
    <li>Pemeriksaan selisih</li>
    <li>Penghentian iterasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan akar dilakukan dengan rumus berulang, misalnya rata-rata antara tebakan dan hasil bagi. Iterasi dihentikan ketika selisih dua tebakan berurutan lebih kecil dari toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih tebakan awal, jalankan rumus, hitung selisih antar tebakan.</li>
    <li>Hentikan saat toleransi tercapai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk √2 dengan t_1 = 1 dan t_{n+1} = (t_n + 2/t_n)/2 diperoleh 1,5; 1,4167; 1,41422; 1,4142136. Latihan: hampiri √10 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menganalisis kecepatan konvergensi secara formal; analisis itu ada pada Buku 33 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai iterasi Bab 9 dan menjadi bekal metode numerik di Buku 33. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, penerapan pada nilai akhir dan pendekatan berulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi setelah dua langkah tanpa memeriksa toleransi yang ditetapkan.</p>

  </details>

  <details>
  <summary><h3>E. Menafsirkan hasil limit dalam konteks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai limit sebagai keadaan mantap dan menjelaskan batas keberlakuan modelnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mantap</li>
    <li>Batas keberlakuan</li>
    <li>Penafsiran angka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit barisan pada model pertumbuhan biasanya ditafsirkan sebagai keadaan mantap jangka panjang. Penafsiran ini hanya sah selama model dan konstantanya masih menggambarkan keadaan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung limit, tafsirkan sebagai keadaan akhir.</li>
    <li>Sebutkan asumsi yang mendasarinya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model populasi dengan daya dukung 100, nilai 100 berarti populasi berhenti tumbuh. Latihan: tafsirkan limit 1061,84 pada contoh bunga majemuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keabsahan statistik model; hanya penafsiran matematis yang dijelaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan menyambung ke barisan fungsi pada Bab 21. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penerapan barisan pada bunga majemuk dan populasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil limit sebagai ramalan pasti tanpa menyebut asumsi modelnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pendahuluan Barisan Fungsi dan Kekonvergenan Titik per Titik</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan hanya sampai kekonvergenan titik per titik. Kekonvergenan seragam, penukaran limit dengan turunan dan integral, serta deret pangkat menjadi isi Buku 31 dan buku lanjutan.</p>

<p><strong>Catatan:</strong> Bab ini memperluas gagasan barisan dari bilangan ke fungsi: setiap suku berupa fungsi, dan kekonvergenannya diperiksa pada tiap titik secara terpisah.</p>

  <details>
  <summary><h3>A. Barisan fungsi dan nilai pada tiap titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa barisan fungsi menghasilkan barisan bilangan untuk setiap titik x yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku f_n(x)</li>
    <li>Titik x tetap</li>
    <li>Barisan bilangan yang bergantung pada x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan fungsi {f_n} memuat fungsi untuk setiap indeks n. Bila titik x ditahan tetap, nilai f_n(x) membentuk barisan bilangan biasa yang dapat diperiksa limitnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih titik x, hitung nilai tiap fungsi pada titik itu, susun barisan bilangannya.</li>
    <li>Tentukan limitnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_n(x) = x^n pada x = 0,5 memberi 0,5; 0,25; 0,125; ... menuju 0. Latihan: hitung barisan nilai pada x = 0,9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai fungsi yang tidak terdefinisi pada sebagian titik; domain selalu disepakati lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan barisan bilangan Bab 1 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 barisan fungsi dan kekonvergenan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai pada beberapa titik lalu menganggap semua titik berperilaku sama.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi limit dan penentuannya per titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan fungsi limit dari barisan fungsi dengan menghitung limit pada tiap titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit untuk x tetap</li>
    <li>Fungsi limit f(x)</li>
    <li>Daerah kekonvergenan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi limit f didefinisikan dengan f(x) sama dengan limit barisan f_n(x) pada setiap titik x yang limitnya ada. Himpunan titik itu disebut daerah kekonvergenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil x sembarang, tentukan syarat agar limitnya ada, tulis fungsi limitnya.</li>
    <li>Sebutkan daerah kekonvergenannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_n(x) = x^n pada [0,1] memberi fungsi limit 0 untuk x < 1 dan 1 untuk x = 1. Latihan: tentukan fungsi limit g_n(x) = x^n pada [0,2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti keseragaman; daerah kekonvergenan cukup ditentukan per titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal contoh titik ketidakseragaman pada Subbab D. Sumber: Paul's Online Math Notes, *Calculus II - Power Series*, bagian fungsi sebagai limit barisan fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi limit dari beberapa titik contoh tanpa memeriksa batas daerahnya.</p>

  </details>

  <details>
  <summary><h3>C. Kekonvergenan titik per titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan arti kekonvergenan titik per titik dan membedakannya dari kekonvergenan menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat per titik</li>
    <li>Ambang N bergantung pada x</li>
    <li>Kesimpulan menyeluruh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan fungsi konvergen titik per titik bila pada setiap titik x, barisan bilangannya konvergen. Ambang indeks N boleh bergantung pada titik x yang dipilih dan pada toleransinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil titik x, tetapkan toleransi, cari ambang N untuk titik itu.</li>
    <li>Tunjukkan hal yang sama berlaku untuk setiap titik di daerahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_n(x) = x/n konvergen titik per titik ke 0 pada seluruh garis real. Latihan: tunjukkan h_n(x) = x/n² juga konvergen titik per titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keseragaman ambang N; hal itu menjadi isi Buku 31 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bahan pembanding pada Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 catatan barisan fungsi dan kekonvergenan titik per titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ambang N harus sama untuk semua titik, lalu menyimpulkan kekonvergenan gagal.</p>

  </details>

  <details>
  <summary><h3>D. Contoh yang tidak seragam: x^n pada satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kekonvergenan titik per titik tidak menjamin sifat fungsi limit yang baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kontinu</li>
    <li>Limit yang tidak kontinu</li>
    <li>Sumber ketidakseragaman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap f_n(x) = x^n kontinu pada [0,1], tetapi fungsi limitnya tidak kontinu di x = 1. Jadi kekonvergenan titik per titik tidak mempertahankan kesinambungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan kekontinuan tiap suku, tentukan fungsi limitnya, periksa kesinambungannya.</li>
    <li>Jelaskan penyebabnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_n(x) = x^n memberi limit 0 pada [0,1) dan 1 di x = 1 sehingga melompat di ujung selang. Latihan: periksa kesinambungan fungsi limit g_n(x) = x^n pada [0;0,5].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ukuran ketidakseragaman secara kuantitatif; cukup ditunjukkan contohnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi alasan kehati-hatian pada Buku 31 Bab 18. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh f_n(x) = x^n pada selang satuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar limit dan operasi kesinambungan tanpa memeriksa keseragaman.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan ke deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa deret fungsi adalah barisan jumlah parsial fungsi, sehingga alatnya sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah parsial fungsi</li>
    <li>Kekonvergenan per titik</li>
    <li>Jembatan ke deret pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret fungsi dibaca sebagai limit barisan jumlah parsial fungsinya. Karena itu seluruh pengertian pada bab ini berlaku juga bagi deret fungsi, termasuk peringatan tentang ketidakseragaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk jumlah parsial fungsinya, tentukan limitnya per titik.</li>
    <li>Tafsirkan hasilnya sebagai fungsi jumlah.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah parsial 1 + x + x² + ... adalah (1 − x^{n+1})/(1 − x) yang menuju 1/(1 − x) untuk |x| < 1. Latihan: tentukan fungsi jumlah untuk 1 + x² + x⁴ + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus jumlah deret geometri dipakai sebagai contoh; penurunannya ada pada Buku 30 Bab 2 dan Buku 31 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan menyambung ke deret fungsi Buku 30 Bab 18 serta deret pangkat Buku 31. Sumber: Paul's Online Math Notes, *Calculus II - Power Series*, bagian fungsi sebagai limit barisan fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret fungsi dengan rumus deret bilangan tanpa memeriksa daerah kekonvergenannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Membaca Kekonvergenan dari Grafik dan Tabel Data</h2></summary>

<p><strong>Batas bab:</strong> Data hanya dipakai untuk menduga dan memeriksa. Penetapan limit tetap menuntut alasan dari bentuk suku umumnya, sebagaimana dijelaskan pada Subbab E.</p>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan data barisan, baik berupa tabel nilai maupun grafik titik, dan menuntut kesimpulan yang jujur sesuai kekuatan data yang tersedia.</p>

  <details>
  <summary><h3>A. Skala dan pemilihan indeks pada grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala grafik yang memperlihatkan arah barisan tanpa menyesatkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala sumbu a_n</li>
    <li>Pemotongan sumbu</li>
    <li>Pengaruh skala pada kesan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala grafik menentukan kesan pembaca. Skala yang terlalu lebar menyembunyikan selisih kecil, sedangkan skala yang terlalu sempit membuat barisan tampak berayun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan rentang nilai barisan, pilih skala yang memuatnya, tandai beberapa titik kunci.</li>
    <li>Baca arahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 3 + 1/n pada skala 0 sampai 10 tampak datar, tetapi pada skala 2,9 sampai 4,5 arahnya jelas. Latihan: pilih skala untuk barisan 100 − 1/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak grafik; skala dipilih manual dan dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pembacaan grafik Bab 18 dan menjadi dasar Subbab B serta C. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh tabel nilai dan grafik untuk menduga limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan konvergen dari grafik berskala terlalu lebar.</p>

  </details>

  <details>
  <summary><h3>B. Membaca pola ayunan dan penyempitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ayunan tetap, ayunan menyempit, dan ayunan melebar dari data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ayunan tetap</li>
    <li>Ayunan menyempit</li>
    <li>Ayunan melebar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ayunan tetap menandakan ketiadaan limit, ayunan menyempit menandakan limit yang mungkin ada, dan ayunan melebar menandakan divergensi. Pembedaan ini dibaca dari lebar sebaran titik pada indeks besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Amati lebar sebaran pada indeks kecil dan besar, bandingkan.</li>
    <li>Klasifikasikan arah ayunannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (−1)^n berayun tetap; (−1)^n/n menyempit; (−1)^n n melebar. Latihan: klasifikasikan (−1)^n (1 + 1/n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ayunan yang berubah jenis pada indeks tertentu; contoh diambil dari bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal kesimpulan pada Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, latihan membaca data dan menaksir limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut ayunan menyempit sebagai ayunan tetap karena hanya melihat dua titik.</p>

  </details>

  <details>
  <summary><h3>C. Membaca data dari tabel bertingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel bertingkat dan menyimpulkan arah nilai dari selisih antar baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks berlipat</li>
    <li>Selisih antar baris</li>
    <li>Arah selisih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel bertingkat memakai indeks yang berlipat, misalnya 10, 100, 1000, sehingga arah nilai terlihat dari selisih antar baris. Selisih yang mengecil menandakan pendekatan ke suatu nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun indeks berlipat, hitung nilai dengan ketelitian tetap, hitung selisih antar baris.</li>
    <li>Tafsirkan arahnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 1 − 1/n selisihnya 0,09; 0,009; 0,0009 sehingga nilai mendekati 1 makin rapat. Latihan: susun tabel serupa untuk 2 − 1/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran orde galat; cukup arah selisih yang dibaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan pembacaan kestabilan pada Bab 24. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 pembacaan grafik barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit dari satu baris tabel tanpa membandingkan dengan baris sebelumnya.</p>

  </details>

  <details>
  <summary><h3>D. Kesimpulan yang boleh dan tidak boleh diambil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dugaan yang sah dari kesimpulan yang melampaui data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dugaan berbasis data</li>
    <li>Kesimpulan menuntut bukti</li>
    <li>Penulisan yang jujur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data hanya mendukung dugaan, bukan kepastian. Penulisan yang jujur menyebut dugaan sebagai dugaan dan menyertakan alasan bentuk suku umum sebagai penopangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan dulu dugaan dari data.</li>
    <li>Tambahkan alasan bentuk.</li>
    <li>Nyatakan kesimpulan dengan tingkat keyakinan yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'tabel menunjukkan nilai mendekati 1, dan bentuk 1 − 1/n memastikan limitnya 1' adalah penulisan yang jujur. Latihan: perbaiki penulisan kesimpulan pada satu soal pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penulisan laporan statistik; hanya penulisan kesimpulan matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi bahan pemeriksaan pada Subbab E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penyajian data barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'terbukti' untuk kesimpulan yang hanya didukung tabel.</p>

  </details>

  <details>
  <summary><h3>E. Menutup celah antara data dan bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih langkah pembuktian yang sesuai setelah data menunjukkan arah tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dugaan dari data</li>
    <li>Pemilihan alat bukti</li>
    <li>Pemeriksaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah dugaan diperoleh, langkah berikutnya adalah memilih alat bukti: aritmetika limit untuk bentuk rasional, apitan untuk bentuk berayun, atau teorema keberadaan untuk barisan monoton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan dugaan, klasifikasikan bentuk barisan, pilih alat bukti, jalankan.</li>
    <li>Periksa kesesuaiannya dengan data.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dugaan bahwa (−1)^n/n menuju 0 dibuktikan lewat apitan dengan 1/n. Latihan: pilih alat bukti untuk barisan n/(n² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti formal panjang; cukup alat yang tepat beserta syaratnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 22 dan menjadi rangkuman praktis sebelum tinjauan pada Bab 23. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, contoh tabel nilai dan grafik untuk menduga limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat bukti tanpa memeriksa apakah syaratnya terpenuhi oleh barisan yang dihadapi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Tinjauan Terpadu Teori Barisan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar pembaca dapat menelusuri kembali.</p>

<p><strong>Catatan:</strong> Bab ini menyusun seluruh isi Buku 29 menjadi satu peta: definisi, sifat, alat keberadaan, dan alat penolakan kekonvergenan.</p>

  <details>
  <summary><h3>A. Peta definisi dan notasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan definisi yang membangun teori barisan dari notasi sampai limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi suku umum</li>
    <li>Jumlah parsial</li>
    <li>Limit barisan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teori barisan dibangun bertahap: notasi suku umum, lalu barisan sebagai fungsi, lalu limit sebagai tujuan suku, dan akhirnya jumlah parsial untuk deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun urutan definisi, hubungkan satu ke berikutnya.</li>
    <li>Tandai definisi yang dipakai paling sering.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: notasi a_n dari Bab 1 menjadi bahan definisi limit pada Bab 2 dan bahan jumlah parsial pada Bab 16. Latihan: susun peta serupa untuk istilah monoton dan terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang definisi secara penuh; peta hanya menunjukkan kaitan antar bab.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1, 2, dan 16 sebagai kerangka teori. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 ringkasan teori barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai istilah tanpa definisi yang disepakati sehingga kesimpulannya tidak dapat diperiksa.</p>

  </details>

  <details>
  <summary><h3>B. Peta sifat limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan setiap sifat limit pada bab asalnya dan menyebutkan syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aljabar</li>
    <li>Sifat urutan</li>
    <li>Sifat nilai mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat limit terbagi tiga kelompok: aljabar (jumlah, kali, bagi), urutan (ketaksamaan), dan nilai mutlak. Masing-masing memiliki syarat sendiri yang wajib disebut saat dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan sifat, tuliskan syaratnya.</li>
    <li>Hubungkan ke bentuk barisan yang biasa ditangani sifat itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sifat hasil bagi dipakai pada bentuk rasional dengan syarat penyebut bukan nol. Latihan: sebutkan syarat sifat urutan dan beri satu contoh pemakaiannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti sifat; semuanya dirujuk ke Bab 6 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 11 dalam bentuk peta. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, ringkasan uji dan sifat limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat tanpa memeriksa syarat, terutama pada sifat hasil bagi.</p>

  </details>

  <details>
  <summary><h3>C. Peta alat keberadaan dan penolakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat yang tepat antara menjamin keberadaan dan menolak kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema monoton terbatas</li>
    <li>Sub-barisan dan Bolzano-Weierstrass</li>
    <li>Penolakan lewat ketakterbatasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alat keberadaan menjamin limit tanpa memberi nilainya, sedangkan alat penolakan menunjukkan limit tidak mungkin ada. Keduanya berbeda tujuan dan tidak dapat saling menggantikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan tujuan pemeriksaan, pilih alatnya, periksa syaratnya.</li>
    <li>Tuliskan kesimpulan yang sesuai tujuan itu.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1 − 1/n dijamin konvergen oleh Bab 4, sedangkan (−1)^n ditolak lewat dua sub-barisan Bab 12. Latihan: pilih alat untuk barisan a_{n+1} = (a_n + 4)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti antar alat; pemilihan dan syarat menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 dan Bab 12 dalam bentuk peta pemakaian. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Sequences*, ikhtisar teorema utama barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai alat keberadaan untuk menyimpulkan nilai limit tertentu.</p>

  </details>

  <details>
  <summary><h3>D. Peta bentuk tak tentu dan penyelesaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar bentuk tak tentu beserta langkah pembukanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima bentuk baku</li>
    <li>Langkah pembuka</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima bentuk baku pada barisan adalah ∞/∞, 0/0, ∞ − ∞, 1^∞, dan 0·∞. Setiap bentuk memiliki langkah pembuka yang sesuai, dan hasilnya selalu diperiksa kewajarannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sebut bentuknya, pilih langkah pembuka, jalankan.</li>
    <li>Periksa apakah bentuk tak tentunya benar-benar hilang.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk ∞ − ∞ pada selisih akar dibuka dengan bentuk sekawan. Latihan: susun daftar lima bentuk beserta satu contoh masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah bentuk lain; hanya lima bentuk yang muncul pada barisan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 14 dalam bentuk daftar periksa. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, ringkasan uji dan sifat limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan langkah pembuka tanpa memastikan bentuknya memang tak tentu.</p>

  </details>

  <details>
  <summary><h3>E. Ujian mandiri atas teori barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai penguasaan sendiri dengan memeriksa apakah setiap pertanyaan barisan dijawab dengan alat yang sahih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan nilai</li>
    <li>Pertanyaan keberadaan</li>
    <li>Pertanyaan penolakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan teori barisan diukur dari kemampuan memilih alat sesuai pertanyaan dan menyebut syaratnya. Jawaban yang benar dengan alat yang salah tetap tidak sahih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil satu barisan, ajukan tiga pertanyaan, pilih alat untuk masing-masing.</li>
    <li>Periksa kelengkapan syaratnya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk barisan n/(n² + 1) pertanyaan nilai dijawab sifat hasil bagi, keberadaan dijamin aritmetika limit. Latihan: lakukan hal yang sama untuk barisan (1 + 1/n)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi kunci jawaban; penilaian dilakukan lewat pemeriksaan syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 23 dan menyiapkan studi kasus pada Bab 24. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 ikhtisar barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab benar tanpa dapat menyebut sifat atau syarat yang dipakai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Studi Kasus: Menganalisis dan Membuktikan Kekonvergenan Barisan</h2></summary>

<p><strong>Batas bab:</strong> Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; yang disediakan adalah langkah kerja dan pemeriksaan.</p>

<p><strong>Catatan:</strong> Bab ini menutup Buku 29 dengan lima kasus yang masing-masing menuntut penggabungan beberapa alat: pengenalan bentuk, dugaan nilai, bukti, dan penafsiran hasil.</p>

  <details>
  <summary><h3>A. Kasus nisbah polinomial berderajat sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis barisan rasional lengkap dengan dugaan, bukti, dan periksa numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dugaan dari koefisien terdepan</li>
    <li>Bukti dengan pembagian pangkat</li>
    <li>Pemeriksaan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan rasional berderajat sama, limitnya adalah nisbah koefisien terdepan. Bukti singkatnya memakai pembagian pangkat tertinggi, dan hasilnya diperiksa dengan tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tebak dari koefisien, bagi pangkat tertinggi, hitung limit tiap suku.</li>
    <li>Periksa dengan tabel pada dua indeks.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (6n² − 5n + 2)/(3n² + n − 7) → 2; pada n = 10 nilainya 1,77 dan pada n = 100 nilainya 1,977. Latihan: kerjakan hal yang sama untuk (4n² + n)/(2n² − 3n).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai L'Hôpital karena pembagian pangkat sudah cukup dan lebih ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 6, Bab 8, dan Bab 18 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 soal analisis barisan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak limit dari nilai tabel yang belum stabil sehingga dugaan awalnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Kasus selisih akar berderajat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan barisan selisih akar dengan rasionalisasi dan memeriksa hasilnya secara numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sekawan</li>
    <li>Penyederhanaan penyebut</li>
    <li>Nilai limit pecahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih akar berderajat dua diselesaikan dengan mengalikan bentuk sekawan, sehingga penyebutnya memuat jumlah akar yang tumbuh seperti n. Limitnya adalah nisbah koefisien yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kalikan bentuk sekawan, sederhanakan, bagi pangkat tertinggi.</li>
    <li>Hitung limit serta periksa dengan tabel.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: √(n² + 5n) − n = 5n/(√(n² + 5n) + n) → 5/2 = 2,5. Latihan: hitung limit √(9n² + 4n) − 3n.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai ekspansi binomial untuk akar; pendekatan itu masuk Buku 32 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 5 Subbab C dan Bab 14 Subbab C. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, himpunan soal pembuktian kekonvergenan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus akar dengan menjumlahkan sehingga bentuk sekawannya tidak terbentuk.</p>

  </details>

  <details>
  <summary><h3>C. Kasus barisan rekursif dengan titik tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis barisan rekursif dari syarat awal sampai nilai limitnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kemonotonan</li>
    <li>Jaminan keberadaan</li>
    <li>Penyelesaian titik tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis barisan rekursif berjalan berurutan: tentukan arah barisan, tunjukkan keterbatasannya, jamin keberadaan limit, lalu selesaikan titik tetapnya dan pilih akar yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung beberapa suku, tentukan arahnya, tunjukkan batas, sebut teorema.</li>
    <li>Selesaikan L = f(L).</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_1 = 3 dan a_{n+1} = (a_n + 6)/2 memberi 3; 4,5; 5,25; 5,625 sehingga menuju 6 karena L = (L + 6)/2. Latihan: selesaikan b_1 = 1 dan b_{n+1} = (b_n + 8)/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti kemonotonan formal; cukup ditunjukkan arahnya lewat beberapa langkah pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 4, Bab 9, dan Bab 15. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Sequences*, soal pembuktian bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan nilai limit tanpa lebih dahulu menjamin bahwa limitnya ada.</p>

  </details>

  <details>
  <summary><h3>D. Kasus bentuk satu pangkat tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis barisan berpangkatan dengan logaritma dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk 1^∞</li>
    <li>Logaritma suku umum</li>
    <li>Hasil berbentuk e^L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (1 + k/n)^{cn} berbentuk 1^∞ dan diselesaikan lewat logaritma, sehingga hasilnya e^{kc}. Analisis lengkapnya memuat pemeriksaan bentuk, perhitungan limit logaritma, dan pengembalian lewat eksponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sebut bentuknya, ambil logaritma, sederhanakan, hitung limitnya.</li>
    <li>Kembalikan hasilnya lewat eksponen.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + 2/n)^{3n} → e⁶ ≈ 403,4; pada n = 1000 nilainya 402,6. Latihan: tentukan limit (1 + 1/(2n))^{4n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk 0⁰ dan ∞⁰ secara terpisah; keduanya diselesaikan lewat logaritma yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 4 Subbab E, Bab 10 Subbab C, dan Bab 14 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 soal terapan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengembalian lewat eksponen sehingga nilai limitnya ditulis sebagai pangkat logaritma.</p>

  </details>

  <details>
  <summary><h3>E. Kasus penolakan kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak kekonvergenan dengan bukti yang paling ringkas dan sahih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan sub-barisan</li>
    <li>Ketakterbatasan</li>
    <li>Pemilihan bukti terpendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penolakan kekonvergenan paling ringkas dilakukan dengan dua sub-barisan berbeda limit atau dengan menunjukkan suku yang melewati setiap batas. Pemilihan cara bergantung pada bentuk barisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bentuknya, pilih cara penolakan, susun dua sub-barisan atau tunjukkan ketakterbatasan.</li>
    <li>Simpulkan.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan (−1)^n (2 + 1/n) ditolak lewat sub-barisan yang menuju 2 dan −2. Latihan: tolak kekonvergenan barisan (−1)^n n/(n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai ciri Cauchy untuk penolakan; alat itu hanya diperkenalkan pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 2 Subbab D dan Bab 12 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 soal analisis barisan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari satu sub-barisan tanpa menunjukkan sub-barisan pembandingnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus pertumbuhan bercampur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis barisan yang memuat pangkat dan eksponen sekaligus, beserta alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tangga pertumbuhan</li>
    <li>Uji rasio</li>
    <li>Penafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan bercampur, pemenang pertumbuhan menentukan limitnya. Uji rasio dipakai untuk memastikan arahnya, dan hasilnya ditafsirkan sebagai dominasi salah satu jenis pertumbuhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali jenis yang muncul, bandingkan menurut tangga, bila perlu hitung rasio.</li>
    <li>Simpulkan arahnya beserta alasannya.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n⁴/2^n → 0 dengan n = 10 memberi 9,77 dan n = 20 memberi 0,0095. Latihan: tentukan arah (1,2)^n/n³ dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aproksimasi Stirling; tangga pertumbuhan sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 7 Subbab C dan Bab 8 Subbab A sampai D. Sumber: Paul's Online Math Notes, *Calculus II - Sequences*, himpunan soal pembuktian kekonvergenan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan arah dari satu nilai besar pada n kecil tanpa memeriksa rasio pertumbuhannya.</p>

  </details>

  <details>
  <summary><h3>G. Menyusun laporan analisis barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil analisis satu barisan dalam bentuk laporan singkat yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan tiap langkah</li>
    <li>Kesimpulan dan batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis memuat bentuk barisan, dugaan, alat yang dipakai beserta syaratnya, hasil, dan pemeriksaan. Struktur ini membuat kesalahan mudah ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis bentuk barisan, dugaan, alat dan syaratnya, hasil, pemeriksaan numerik.</li>
    <li>Kesimpulan yang sesuai.</li>
  </ol>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk (3n + 1)/(n + 2) memuat dugaan 3, bukti dengan pembagian, tabel pada n = 100, dan kesimpulan limit 3. Latihan: susun laporan untuk barisan pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; urutan isi yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 24 dan merangkum seluruh Buku 29. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 soal terapan barisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa menyebut alat dan syarat sehingga laporan tidak dapat diperiksa ulang.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Abbott, S.</strong> (2015). <em>Understanding Analysis</em> (Edisi ke-2). Springer Undergraduate Texts in Mathematics. ISBN 978-1-4939-2711-1. (Bab 1: The Real Numbers; Bab 2: Sequences and Series, §2.2-§2.6).</li>
  <li><strong>Bartle, R. G., &amp; Sherbert, D. R.</strong> (2011). <em>Introduction to Real Analysis</em> (Edisi ke-4). John Wiley &amp; Sons. ISBN 978-0-471-43331-6. (Bab 2: The Real Numbers; Bab 3: Sequences and Series, §3.1-§3.7).</li>
  <li><strong>Dawkins, P.</strong> (Paul's Online Math Notes). <em>Calculus II - Sequences</em>. Lamar University. <a href="https://tutorial.math.lamar.edu/Classes/CalcII/Sequences.aspx">https://tutorial.math.lamar.edu/Classes/CalcII/Sequences.aspx</a></li>
  <li><strong>Rudin, W.</strong> (1976). <em>Principles of Mathematical Analysis</em> (Edisi ke-3). McGraw-Hill. ISBN 978-0-07-054235-8. (Bab 3: Numerical Sequences and Series).</li>
  <li><strong>Stewart, J., Clegg, D. K., &amp; Watson, S.</strong> (2021). <em>Calculus: Early Transcendentals</em> (Edisi ke-9). Cengage Learning. ISBN 978-1-337-61392-7. (Bab 11: Infinite Sequences and Series, §11.1).</li>
  <li><strong>Strang, G., &amp; Herman, E.</strong> (2016). <em>Calculus Volume 2</em>. OpenStax, Rice University. ISBN 978-1-938168-06-2. (Bab 5: Sequences and Series, §5.1 Sequences).</li>
</ul>
