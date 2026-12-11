<h1>Ruang Vektor dan Transformasi Linear: Basis, Kernel, dan Isomorfisme</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan buku:</strong> Buku ini membahas ruang vektor umum atas ℝ maupun ℂ, subruang, kombinasi linear, kebebasan linear, basis, dimensi, koordinat, jumlah langsung, transformasi linear beserta kernel dan ruang hasilnya, teorema rank–nullity, matriks representasi dan pergantian basis, isomorfisme, ruang quotient, ruang dual beserta annihilator, serta bekal hasil kali dalam real dan proyeksi ortogonal. Operasi matriks dasar, determinan, dan sistem persamaan linear telah dibahas pada Buku 08, sedangkan nilai eigen, diagonalisasi, dan bentuk kanonik dibahas pada buku lanjutan berikutnya.</p>

<details>
<summary><h2>Bab 1: Medan skalar dan aksioma ruang vektor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari susunan angka menuju himpunan dengan operasi yang dinyatakan secara eksplisit, serta menetapkan medan skalar yang digunakan sebelum membahas ruang vektor.</p>

  <details>
  <summary><h3>A. Menetapkan medan sebelum membahas vektor</h3></summary>

  <p><strong>Catatan:</strong> Dimensi dan basis tidak bermakna lengkap sebelum medan skalarnya disebutkan karena himpunan yang sama dapat memiliki dimensi berbeda atas medan yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan skalar dari vektor dan menyatakan medan skalar yang digunakan dalam suatu ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Skalar berasal dari medan yang ditetapkan, sedangkan vektor merupakan anggota himpunan yang dilengkapi operasi penjumlahan dan perkalian skalar. Medan bilangan real ℝ dan medan bilangan kompleks ℂ merupakan pilihan yang lazim dalam aljabar linier. Penyebutan medan penting karena konsep kebebasan linier, basis, dan dimensi selalu ditafsirkan relatif terhadap medan tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan 𝔽 adalah himpunan dengan operasi penjumlahan dan perkalian yang memenuhi aksioma medan. Dalam bab ini, 𝔽 biasanya berupa ℝ atau ℂ. Ruang vektor V atas 𝔽 adalah himpunan yang memiliki penjumlahan vektor V × V → V dan perkalian skalar 𝔽 × V → V yang memenuhi aksioma ruang vektor. Unsur 𝔽 disebut skalar, sedangkan unsur V disebut vektor; kedua jenis unsur ini tidak harus berupa susunan bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan medan skalar 𝔽 yang dipakai. Berikutnya, tentukan himpunan V dan jelaskan unsur-unsurnya. Terakhir, nyatakan operasi penjumlahan dan perkalian skalar pada V, lalu periksa apakah operasi tersebut memenuhi aksioma ruang vektor atas 𝔽.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau ℂ sebagai ruang vektor atas ℝ dan atas ℂ. Langkah 1: Atas ℝ, setiap z ∈ ℂ dapat ditulis secara tunggal sebagai z = a + bi = a(1) + b(i), dengan a,b ∈ ℝ, sehingga (1,i) merupakan basis dan dimensinya 2. Langkah 2: Atas ℂ, setiap z ∈ ℂ dapat ditulis sebagai z = z(1), sehingga (1) merupakan basis dan dimensinya 1. Hasil akhir: Dimensi ℂ adalah 2 atas ℝ, tetapi 1 atas ℂ. Verifikasi: Pasangan (1,i) bebas linier atas ℝ karena a + bi = 0 mengakibatkan a = b = 0, sedangkan satu vektor tak nol, yaitu 1, membentuk basis ℂ atas ℂ. Latihan: Tuliskan 3 + 2i sebagai kombinasi linier 1 dan i dengan koefisien real.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai sifat dasar medan dan tidak mengembangkan teori medan umum. Bilangan kompleks digunakan hanya dengan aljabar dasar, bukan dengan analisis kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan medan memengaruhi pembahasan dimensi dan basis pada bab-bab berikutnya, sedangkan operasi skalar menjadi dasar definisi transformasi linier. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Aksioma penjumlahan vektor</h3></summary>

  <p><strong>Catatan:</strong> Daftar aksioma penjumlahan yang lengkap mencegah pemeriksaan berhenti hanya setelah penutupan terlihat terpenuhi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa aksioma penjumlahan pada suatu himpunan vektor tanpa bergantung pada bentuk koordinatnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan vektor harus tertutup, asosiatif, dan komutatif. Himpunan juga harus memiliki vektor nol sebagai identitas penjumlahan serta memiliki lawan aditif untuk setiap vektornya. Semua sifat tersebut harus berlaku bagi setiap unsur yang memenuhi syarat, bukan hanya bagi beberapa contoh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap u,v,w ∈ V, aksioma penjumlahan mensyaratkan u + v ∈ V, (u + v) + w = u + (v + w), dan u + v = v + u. Harus ada 0_V ∈ V sehingga v + 0_V = v untuk setiap v ∈ V, dan untuk setiap v ∈ V harus ada −v ∈ V sehingga v + (−v) = 0_V. Simbol 0_V menyatakan vektor nol dan dibedakan dari skalar nol 0_𝔽 ∈ 𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan himpunan V dan definisi operasinya. Berikutnya, periksa bahwa jumlah dua unsur V tetap berada di V. Kemudian, periksa sifat asosiatif, komutatif, keberadaan identitas, dan keberadaan lawan untuk unsur-unsur V. Terakhir, bedakan vektor nol 0_V dari skalar nol 0_𝔽 berdasarkan himpunan tempat keduanya berada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa penjumlahan pada ℝ² dengan operasi komponen demi komponen. Langkah 1: Untuk u = (1,2) dan v = (3,−2), diperoleh u + v = (1 + 3, 2 − 2) = (4,0) ∈ ℝ². Langkah 2: Vektor nolnya ialah 0_ℝ² = (0,0), dan lawan dari u ialah −u = (−1,−2), sehingga u + (−u) = (0,0). Hasil akhir: Penjumlahan tersebut tertutup, memiliki vektor nol, dan setiap vektor memiliki lawan aditif. Verifikasi: Untuk sembarang u,v,w ∈ ℝ², kesamaan asosiatif dan komutatif berlaku pada setiap komponen karena penjumlahan bilangan real memiliki kedua sifat tersebut. Latihan: Tentukan vektor nol dan lawan dari (−3,5) dalam ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aksioma penjumlahan, bukan seluruh aksioma ruang vektor. Satu contoh yang memenuhi sifat-sifat tersebut belum cukup untuk membuktikan bahwa suatu himpunan merupakan ruang vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Penjumlahan yang diwarisi dari ruang induk akan mempermudah pemeriksaan subruang pada bab berikutnya. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>C. Aksioma perkalian skalar</h3></summary>

  <p><strong>Catatan:</strong> Dua hukum distributif melibatkan penjumlahan yang berbeda, yaitu penjumlahan vektor dan penjumlahan skalar, sehingga keduanya perlu dinyatakan terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa aksioma perkalian skalar dan membedakan hukum distributif terhadap penjumlahan vektor dari hukum distributif terhadap penjumlahan skalar.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian skalar harus tertutup dan kompatibel dengan perkalian dalam medan. Skalar satu bertindak sebagai identitas pada vektor. Dua hukum distributif memastikan bahwa perkalian skalar selaras dengan penjumlahan vektor dan penjumlahan skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a,b ∈ 𝔽 dan u,v ∈ V, aksioma perkalian skalar mensyaratkan av ∈ V, 1_𝔽v = v, a(bv) = (ab)v, a(u + v) = au + av, dan (a + b)v = av + bv. Di sini 1_𝔽 adalah identitas perkalian dalam medan 𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan definisi perkalian skalar yang digunakan dan pastikan hasilnya merupakan anggota V. Berikutnya, uji identitas skalar satu dan kompatibilitas perkalian skalar dengan perkalian di 𝔽. Terakhir, uji secara terpisah hukum distributif terhadap penjumlahan vektor dan hukum distributif terhadap penjumlahan skalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa kedua hukum distributif pada vektor u = (1,0), v = (0,1) di ℝ² dengan skalar 2, 3 ∈ ℝ. Langkah 1: Pada penjumlahan vektor, 2(u + v) = 2(1,1) = (2,2), sedangkan 2u + 2v = (2,0) + (0,2) = (2,2). Langkah 2: Pada penjumlahan skalar, (2 + 3)u = 5(1,0) = (5,0), sedangkan 2u + 3u = (2,0) + (3,0) = (5,0). Hasil akhir: Kedua hukum distributif terpenuhi dalam contoh tersebut. Verifikasi: Kedua sisi setiap kesamaan memberikan pasangan koordinat yang sama; untuk membuktikan aksioma pada ℝ², kesamaan itu juga mengikuti dari operasi bilangan real pada setiap komponen. Latihan: Hitung 3((1,−2) + (2,1)) dan 3(1,−2) + 3(2,1), lalu bandingkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh hitung hanya mengilustrasikan aksioma dan tidak menggantikan pembuktian untuk semua vektor dan skalar. Penutupan terhadap perkalian skalar tetap harus diperiksa berdasarkan definisi himpunan dan operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Aksioma ini menjadi dasar pembentukan kombinasi linier dan kelak digunakan untuk memeriksa linearitas pemetaan. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2022), §1.2.</p>

  </details>

  <details>
  <summary><h3>D. Polinomial, matriks, dan fungsi sebagai vektor</h3></summary>

  <p><strong>Catatan:</strong> Objek yang bentuknya berbeda dapat memenuhi aksioma yang sama tanpa harus dianggap identik secara literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa polinomial, matriks, dan fungsi dapat menjadi vektor ketika operasi yang ditetapkan memenuhi aksioma ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang vektor tidak terbatas pada pasangan atau rangkap bilangan. Polinomial dengan derajat paling tinggi dua, matriks berukuran tetap, dan fungsi bernilai di medan yang sama dapat dijumlahkan serta dikalikan skalar. Operasi pada polinomial dan matriks dilakukan sesuai definisinya, sedangkan operasi pada fungsi dapat ditetapkan titik demi titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽, P₂(𝔽) = {a + bt + ct² : a,b,c ∈ 𝔽} adalah himpunan polinomial berderajat paling tinggi dua, termasuk polinomial nol. M₂×₂(𝔽) adalah himpunan matriks 2 × 2 dengan entri di 𝔽. Untuk fungsi f,g : S → 𝔽, penjumlahan dan perkalian skalar didefinisikan dengan (f + g)(s) = f(s) + g(s) dan (af)(s) = a f(s), untuk setiap s ∈ S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan bentuk unsur dan medan koefisiennya. Berikutnya, nyatakan penjumlahan, perkalian skalar, dan vektor nol secara eksplisit. Kemudian, periksa penutupan serta aksioma ruang vektor dengan menggunakan hukum yang berlaku pada koefisien, entri matriks, atau nilai fungsi. Terakhir, pastikan semua operasi menghasilkan objek yang masih berada dalam himpunan yang ditetapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung jumlah polinomial 1 + t dan 2 − t + t² di P₂(ℝ), serta kalikan matriks identitas berukuran 2 × 2 dengan skalar 2. Langkah 1: (1 + t) + (2 − t + t²) = 3 + t², yang masih berada di P₂(ℝ). Langkah 2: 2[[1,0],[0,1]] = [[2,0],[0,2]], yang masih berada di M₂×₂(ℝ). Hasil akhir: Kedua hasil merupakan anggota himpunan masing-masing. Verifikasi: Derajat polinomial hasil tidak melebihi dua, dan matriks hasil tetap berukuran 2 × 2 dengan entri real. Latihan: Hitung (2t − 1) + (t² + 3) di P₂(ℝ).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya memperkenalkan operasi dasar pada polinomial, matriks, dan fungsi sebagai objek ruang vektor. Diferensiasi dan integrasi tidak digunakan sebagai fokus pembahasan, dan matriks tidak dibahas lebih jauh daripada operasi yang diperlukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ruang yang berlainan bentuk ini menjadi landasan untuk membahas kombinasi linier, basis, dan dimensi pada bab-bab berikutnya. Sumber: <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2022), §1.2; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>E. Akibat aksioma dan contoh bukan ruang</h3></summary>

  <p><strong>Catatan:</strong> Satu saksi yang melanggar aksioma cukup untuk menolak klaim bahwa suatu himpunan merupakan ruang vektor, sedangkan pembuktian bahwa suatu himpunan adalah ruang vektor menuntut pemeriksaan seluruh aksioma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas 0_𝔽v = 0_V dan menggunakan satu pelanggaran aksioma untuk menunjukkan bahwa suatu himpunan bukan ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Aksioma ruang vektor mengakibatkan identitas penting, termasuk hasil perkalian skalar nol dengan vektor. Identitas tersebut diperoleh melalui hukum distributif dan pembatalan terhadap penjumlahan vektor. Untuk menolak suatu kandidat ruang, cukup tunjukkan satu unsur atau satu operasi yang melanggar satu aksioma.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang vektor atas 𝔽 dan v ∈ V. Dengan hukum distributif, 0_𝔽v = (0_𝔽 + 0_𝔽)v = 0_𝔽v + 0_𝔽v. Menambahkan lawan aditif dari 0_𝔽v pada kedua sisi memberikan 0_𝔽v = 0_V. Jadi, 0_𝔽 adalah skalar nol, sedangkan 0_V adalah vektor nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan aksioma yang ingin diturunkan atau diuji. Untuk menurunkan akibat aksioma, gunakan hukum yang telah ditetapkan dan sifat pembatalan penjumlahan. Untuk menguji kandidat ruang, periksa definisi himpunan dan operasi yang diberikan, lalu cari saksi konkret apabila penutupan atau aksioma lain gagal. Satu saksi kegagalan sudah cukup untuk menyimpulkan bahwa kandidat tersebut bukan ruang vektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau W = {(x,y) ∈ ℝ² : x &gt; 0} dengan operasi standar ℝ². Langkah 1: Ambil v = (1,0) ∈ W dan skalar −1 ∈ ℝ. Langkah 2: Perkalian skalar menghasilkan (−1)v = (−1,0), tetapi −1 tidak lebih besar dari 0 sehingga (−1,0) ∉ W. Hasil akhir: W bukan ruang vektor atas ℝ karena tidak tertutup terhadap perkalian skalar. Verifikasi: Satu kegagalan penutupan sudah melanggar aksioma ruang vektor, sehingga tidak perlu menguji aksioma lainnya untuk menolak W. Latihan: Tunjukkan bahwa himpunan {(x,y) ∈ ℝ² : x + y = 1} tidak memuat vektor nol (0,0), lalu simpulkan apakah himpunan tersebut merupakan ruang vektor dengan operasi standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan bergantung pada himpunan dan operasi yang dinyatakan; mengubah salah satunya berarti menguji struktur yang berbeda. Subbab ini menurunkan akibat dasar aksioma dan tidak membahas klasifikasi lengkap seluruh himpunan yang bukan ruang vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi mencari satu saksi kegagalan berguna saat membedakan ruang vektor dari himpunan afin dan saat menguji subruang. Sumber: <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2022), §1.2; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Subruang dan kendala homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji himpunan bagian dengan operasi warisan dan membedakan kendala linear homogen yang menghasilkan subruang dari kendala nonhomogen yang umumnya menghasilkan himpunan afin.</p>

  <details>
  <summary><h3>A. Uji subruang dengan kombinasi dua vektor</h3></summary>

  <p><strong>Catatan:</strong> Syarat tidak kosong tidak boleh dihilangkan karena syarat penutupan dapat berlaku secara hampa pada himpunan kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu himpunan bagian merupakan subruang dengan menggunakan kriteria kombinasi linear dua vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria kombinasi dua vektor merangkum penutupan terhadap penjumlahan dan perkalian skalar. Syarat tidak kosong memastikan bahwa himpunan yang diuji benar-benar memiliki anggota. Jika kriteria dipenuhi, semua aksioma subruang diwarisi dari ruang vektor induknya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 𝔽 suatu medan dan V ruang vektor atas 𝔽. Himpunan U⊆V merupakan subruang V, ditulis U≤V, jika U≠∅ dan au+bv∈U untuk setiap u,v∈U serta setiap a,b∈𝔽. Dengan memilih b=0 atau a=0, syarat ini memberikan penutupan terhadap perkalian skalar; dengan memilih a=b=1, syarat ini memberikan penutupan terhadap penjumlahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan U tidak kosong. Kedua, ambil dua anggota u,v∈U dan dua skalar a,b∈𝔽 yang sembarang. Ketiga, buktikan bahwa au+bv∈U. Setelah ketiga langkah tersebut terpenuhi, simpulkan bahwa U adalah subruang V karena aksioma lainnya diwarisi dari V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², tetapkan U={(x,y)∈ℝ²:x+y=0}. Langkah 1: U tidak kosong karena (0,0)∈U. Langkah 2: Jika u=(r,−r) dan v=(s,−s) berada di U, maka untuk a,b∈ℝ berlaku au+bv=(ar+bs,−ar−bs), yang jumlah koordinatnya nol. Hasil akhir: U adalah subruang ℝ². Verifikasi: 2(1,−1)+3(2,−2)=(8,−8)∈U karena 8+(−8)=0. Latihan: Buktikan bahwa {(x,y,z)∈ℝ³:x−2y+z=0} merupakan subruang ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan U harus menggunakan penjumlahan dan perkalian skalar yang sama dengan V, serta skalar harus berasal dari medan 𝔽 yang menjadi medan skalar V. Bab ini tidak mengulang seluruh pembuktian aksioma ruang vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini digunakan kembali untuk mengenali ruang nol dan ruang kolom yang muncul dari pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Sistem homogen sebagai subruang</h3></summary>

  <p><strong>Catatan:</strong> Homogenitas merupakan alasan struktural bagi ketertutupan terhadap kombinasi linear, bukan sekadar bentuk yang memudahkan penulisan jawaban parametrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa himpunan penyelesaian sistem linear homogen merupakan subruang dari ruang vektor yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Sistem homogen memiliki ruas kanan nol, sehingga vektor nol selalu menjadi salah satu penyelesaiannya. Kombinasi linear dari dua penyelesaian tetap memenuhi setiap persamaan dalam sistem. Sifat tersebut menjadikan himpunan penyelesaian sistem homogen sebuah subruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks A∈M_{m×n}(𝔽), ruang nol A didefinisikan sebagai N(A)={x∈𝔽ⁿ:Ax=0}. Himpunan ini merupakan subruang 𝔽ⁿ karena A0=0 dan, jika Ax=Ay=0, maka A(ax+by)=aAx+bAy=0 untuk setiap a,b∈𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan kendala sebagai Ax=0. Kedua, periksa bahwa vektor nol memenuhi sistem. Ketiga, ambil dua penyelesaian x dan y serta skalar a dan b, lalu gunakan sifat linear perkalian matriks untuk memperoleh A(ax+by)=aAx+bAy=0. Terakhir, simpulkan bahwa himpunan penyelesaian adalah subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ³, tetapkan U={(x₁,x₂,x₃):x₁+x₂+x₃=0}. Langkah 1: Vektor u=(1,−1,0) memenuhi kendala karena 1−1+0=0, dan v=(0,1,−1) memenuhi kendala karena 0+1−1=0. Langkah 2: Jumlah u+v=(1,0,−1) juga memenuhi kendala karena 1+0−1=0. Hasil akhir: U adalah subruang ℝ³; secara umum, setiap kombinasi linear au+bv tetap memenuhi kendala. Verifikasi: Untuk sembarang u,v∈U, jumlah koordinat au+bv adalah a·0+b·0=0. Latihan: Buktikan bahwa himpunan solusi x₁−x₂+2x₃=0 merupakan subruang ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan struktur himpunan solusi homogen dan tidak mengulang prosedur eliminasi untuk mencari solusinya. Sistem dengan ruas kanan bukan nol dibahas sebagai himpunan afin pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi ruang nol dapat digunakan untuk menemukan basis dan dimensinya, sedangkan ruang nol juga merupakan contoh penting subruang yang terkait dengan pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan afin yang bukan subruang</h3></summary>

  <p><strong>Catatan:</strong> Himpunan penyelesaian suatu sistem tidak otomatis merupakan ruang vektor; sifat ini bergantung pada apakah kendalanya homogen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan himpunan penyelesaian nonhomogen dari subruang serta mengenali subruang arah yang berkaitan dengannya.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan penyelesaian persamaan linear nonhomogen dapat berupa translasi dari ruang solusi homogen yang berkaitan. Jika konstanta ruas kanannya tidak nol, vektor nol tidak memenuhi persamaan, sehingga himpunan solusi yang tidak kosong bukan subruang. Selisih dua penyelesaian, sebaliknya, memenuhi sistem homogen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ℓ:V→𝔽 adalah pemetaan linear tak nol dan c∈𝔽 dengan c≠0, himpunan S={v∈V:ℓ(v)=c} bukan subruang karena 0∉S. Jika S tidak kosong dan x₀∈S, maka S=x₀+ker(ℓ), dengan ker(ℓ)={v∈V:ℓ(v)=0}; bentuk ini disebut himpunan afin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, uji apakah vektor nol memenuhi kendala. Jika tidak, simpulkan bahwa himpunan solusi bukan subruang. Untuk mengenali arah himpunan tersebut, ambil dua penyelesaian dan kurangkan persamaannya; selisihnya memenuhi persamaan homogen. Jika diketahui satu penyelesaian x₀, tuliskan semua penyelesaian sebagai x₀ ditambah anggota ruang solusi homogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², tetapkan S={(x,y):x+y=1}. Langkah 1: Pasangan (1,0) dan (0,1) termasuk S karena masing-masing memiliki jumlah koordinat 1. Langkah 2: Vektor nol tidak termasuk S karena 0+0≠1; selisih (1,0)−(0,1)=(1,−1) memenuhi kendala homogen x+y=0. Hasil akhir: S bukan subruang ℝ² dan dapat ditulis sebagai (1,0)+{(t,−t):t∈ℝ}. Verifikasi: Setiap titik dalam bentuk (1+t,−t) memiliki jumlah koordinat 1. Latihan: Nyatakan himpunan {(x,y)∈ℝ²:2x−y=3} sebagai translasi dari ruang solusi persamaan homogen terkait.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas himpunan afin yang ditentukan oleh kendala linear dan tidak membahas geometri afin secara umum. Himpunan kosong juga bukan subruang karena tidak memuat vektor nol.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan antara solusi nonhomogen dan solusi homogen merupakan dasar untuk memahami serat suatu pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Subruang polinomial dari syarat nilai</h3></summary>

  <p><strong>Catatan:</strong> Contoh ini menguji struktur ruang vektor pada fungsi tanpa memerlukan materi kalkulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa syarat nilai nol pada titik tetap menentukan subruang dari ruang polinomial.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi pada titik tetap bersifat linear terhadap polinomial yang dievaluasi. Karena itu, polinomial yang bernilai nol pada titik tersebut tetap bernilai nol setelah dikalikan skalar atau dijumlahkan. Himpunan yang memenuhi syarat evaluasi nol merupakan subruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 𝔽 suatu medan dan P₂(𝔽) ruang polinomial berkoefisien di 𝔽 dengan derajat paling tinggi dua, termasuk polinomial nol. Untuk titik 1∈𝔽, definisikan U={p∈P₂(𝔽):p(1)=0}. Evaluasi p↦p(1) merupakan pemetaan linear, sehingga U adalah kernelnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa polinomial nol memenuhi syarat p(1)=0. Kedua, ambil p,q∈U dan a,b∈𝔽. Ketiga, gunakan (ap+bq)(1)=ap(1)+bq(1)=0 untuk membuktikan penutupan. Terakhir, simpulkan bahwa U adalah subruang P₂(𝔽).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di P₂(ℝ), tetapkan U={p:p(1)=0}. Langkah 1: Untuk p(t)=1−t, diperoleh p(1)=0; untuk q(t)=t²−t, diperoleh q(1)=0. Langkah 2: Jumlahnya ialah p(t)+q(t)=1−2t+t², dan nilainya pada t=1 adalah 1−2+1=0. Hasil akhir: p, q, dan p+q berada di U, dan U merupakan subruang P₂(ℝ). Verifikasi: Untuk setiap a,b∈ℝ, (ap+bq)(1)=a·0+b·0=0. Latihan: Buktikan bahwa {p∈P₂(ℝ):p(−1)=0} merupakan subruang dan tentukan satu polinomial tak nol di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas satu syarat evaluasi pada titik tetap dan tidak menggunakan turunan atau integral. Polinomial nol termasuk dalam P₂(𝔽), meskipun derajatnya tidak ditetapkan sebagai bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi pada titik merupakan contoh pemetaan linear, sedangkan subruang yang dibentuk oleh syarat nilai nol merupakan contoh ruang nol. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>E. Subruang matriks dengan kendala entri</h3></summary>

  <p><strong>Catatan:</strong> Matriks dipandang sebagai anggota ruang vektor, sehingga kendala pada entri dapat diuji menggunakan operasi matriks yang diwarisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa himpunan matriks simetris berukuran tetap merupakan subruang dari ruang semua matriks berukuran tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks yang dibandingkan harus berukuran sama agar penjumlahan dan perkalian skalarnya terdefinisi. Operasi transpose memenuhi hubungan (aA+bB)ᵀ=aAᵀ+bBᵀ. Hubungan ini memastikan bahwa kombinasi linear matriks simetris tetap simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽, M₂(𝔽) menyatakan ruang matriks 2×2 dengan entri di 𝔽. Matriks A∈M₂(𝔽) disebut simetris jika Aᵀ=A. Himpunan S={A∈M₂(𝔽):Aᵀ=A} merupakan subruang M₂(𝔽).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa matriks nol memenuhi 0ᵀ=0. Kedua, ambil A,B∈S dan a,b∈𝔽. Ketiga, hitung (aA+bB)ᵀ=aAᵀ+bBᵀ=aA+bB. Terakhir, simpulkan bahwa aA+bB∈S dan S merupakan subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di M₂(ℝ), ambil A=[[1,2],[2,3]] dan B=[[0,1],[1,0]]. Langkah 1: Kedua matriks simetris karena masing-masing sama dengan transposenya. Langkah 2: Jumlahnya ialah A+B=[[1,3],[3,3]], yang juga sama dengan transposenya. Hasil akhir: A+B∈S dan himpunan matriks simetris merupakan subruang M₂(ℝ). Verifikasi: Transpose [[1,3],[3,3]] menghasilkan [[1,3],[3,3]]. Latihan: Buktikan bahwa himpunan matriks diagonal dalam M₂(ℝ) merupakan subruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas subruang yang ditentukan oleh kesamaan dengan transpose dan tidak membahas nilai eigen ataupun sifat definit matriks simetris. Semua matriks yang dibandingkan harus memiliki ukuran sama.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah menjadi subruang, himpunan matriks simetris dapat dipelajari melalui pembangun, basis, dan dimensi. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.2–§1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>F. Gabungan dua subruang tidak selalu subruang</h3></summary>

  <p><strong>Catatan:</strong> Contoh tandingan menunjukkan bahwa gabungan biasa berbeda dari jumlah dua subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa gabungan dua subruang tidak selalu merupakan subruang dan menyatakan syarat tepat agar gabungan tersebut menjadi subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan U∪W memuat anggota yang berada di U atau di W, tetapi tidak harus memuat jumlah satu anggota U dengan satu anggota W. Kegagalan penutupan terhadap penjumlahan dapat dibuktikan dengan memilih satu anggota dari masing-masing subruang. Untuk dua subruang, gabungan menjadi subruang tepat ketika salah satunya termuat dalam yang lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika U,W≤V, gabungannya ialah U∪W={x∈V:x∈U atau x∈W}, sedangkan jumlahnya ialah U+W={u+w:u∈U,w∈W}. Selalu berlaku U∪W⊆U+W, tetapi kedua himpunan itu tidak harus sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih u∈U dan w∈W. Kedua, periksa apakah u+w termasuk U∪W; jika tidak, gabungan gagal tertutup terhadap penjumlahan. Untuk menentukan kondisi umumnya, andaikan U∪W subruang dan, jika U tidak termuat dalam W, pilih u∈U dengan u∉W. Untuk setiap w∈W, penutupan gabungan mengharuskan u+w berada di U atau W; jika u+w∈W, maka u=(u+w)−w∈W, suatu kontradiksi. Jadi u+w∈U dan akibatnya w=(u+w)−u∈U, sehingga W⊆U. Dengan demikian, U⊆W atau W⊆U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², tetapkan U={(x,0):x∈ℝ} dan W={(0,y):y∈ℝ}. Langkah 1: (1,0)∈U dan (0,1)∈W, sehingga kedua vektor tersebut berada di U∪W. Langkah 2: Jumlahnya (1,0)+(0,1)=(1,1), yang bukan anggota U karena koordinat keduanya tidak nol dan bukan anggota W karena koordinat pertamanya tidak nol. Hasil akhir: U∪W bukan subruang ℝ², sedangkan U+W=ℝ². Verifikasi: Setiap anggota U memiliki koordinat kedua nol, dan setiap anggota W memiliki koordinat pertama nol. Latihan: Tentukan apakah gabungan {(x,0):x∈ℝ} dengan {(x,x):x∈ℝ} merupakan subruang ℝ², lalu berikan alasan berdasarkan syarat pemuatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas gabungan dan jumlah dua subruang. Pembahasan sistematis tentang irisan, jumlah, dan jumlah langsung dilakukan pada bab lain.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan antara gabungan dan jumlah membantu membedakan himpunan yang tertutup dari ruang yang dibangun oleh beberapa subruang. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kombinasi linear dan span</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan konstruksi subruang terkecil yang memuat suatu himpunan pembangkit dan membedakan keberadaan representasi dari keunikannya.</p>

  <details>
  <summary><h3>A. Kombinasi linear berhingga</h3></summary>

  <p><strong>Catatan:</strong> Istilah berhingga memisahkan operasi aljabar dalam ruang vektor dari pembahasan deret dan topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun suatu vektor sebagai kombinasi linear berhingga dan memeriksa bahwa hasilnya berada di ruang vektor yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi linear berhingga dibentuk dari sejumlah hingga vektor dan koefisien skalar yang berasal dari medan yang sama. Hasil penjumlahan tersebut tetap merupakan anggota ruang vektor tempat vektor-vektor asal berada. Banyaknya vektor dalam himpunan pembangkit boleh tak hingga, tetapi setiap kombinasi linear yang digunakan tetap hanya melibatkan sejumlah hingga vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(V\) ruang vektor atas medan \(\mathbb{F}\), dan \(v_1,\ldots,v_n\in V\). Setiap vektor berbentuk \(a_1v_1+\cdots+a_nv_n\), dengan \(a_1,\ldots,a_n\in\mathbb{F}\), disebut kombinasi linear berhingga dari \(v_1,\ldots,v_n\). Jumlah kosong didefinisikan sebagai vektor nol \(0_V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan vektor-vektor yang akan digunakan dan koefisien skalar untuk masing-masing vektor. Kedua, kalikan setiap vektor dengan koefisiennya, lalu jumlahkan hasilnya menurut operasi penjumlahan di \(V\). Terakhir, periksa setiap komponen atau objek hasil agar sesuai dengan ruang vektor yang memuat vektor-vektor asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan \(2(1,0,1)+3(0,1,1)\) di \(\mathbb{R}^3\). Langkah 1: Kalikan setiap vektor dengan skalarnya, sehingga diperoleh \(2(1,0,1)=(2,0,2)\) dan \(3(0,1,1)=(0,3,3)\). Langkah 2: Jumlahkan hasilnya, yaitu \((2,0,2)+(0,3,3)=(2,3,5)\). Hasil akhir: Kombinasi linear tersebut adalah \((2,3,5)\in\mathbb{R}^3\). Verifikasi: Penjumlahan komponen demi komponen menghasilkan \((2+0,0+3,2+3)=(2,3,5)\). Latihan: Hitung \(4(1,0,1)-2(0,1,1)\) dan periksa hasilnya di \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membahas kombinasi linear berhingga, bukan penjumlahan tak hingga, deret, atau konvergensi. Himpunan pembangkit boleh tak hingga, tetapi setiap kombinasi linearnya tetap menggunakan hanya sejumlah hingga anggota himpunan tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi linear berhingga menjadi dasar definisi span pada subbab B dan pengujian keanggotaan pada subbab C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.A.</p>

  </details>

  <details>
  <summary><h3>B. Span sebagai subruang terkecil</h3></summary>

  <p><strong>Catatan:</strong> Sifat terkecil pada span merupakan klaim tentang inklusi himpunan dan perlu dibuktikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa span suatu himpunan sama dengan irisan semua subruang yang memuat himpunan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Span suatu himpunan terdiri atas semua kombinasi linear berhingga dari anggota himpunan itu. Himpunan tersebut merupakan subruang yang memuat semua pembangkitnya. Setiap subruang lain yang memuat pembangkit harus memuat seluruh kombinasi linearnya, sehingga span merupakan subruang terkecil berdasarkan inklusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) atas \(\mathbb{F}\) dan himpunan \(S\subseteq V\), span \(S\), ditulis \(\operatorname{span}(S)\), adalah himpunan semua kombinasi linear berhingga dari anggota \(S\). Secara setara, \(\operatorname{span}(S)=\bigcap\{U\subseteq V: U\text{ subruang }V\text{ dan }S\subseteq U\}\). Dengan konvensi jumlah kosong, \(\operatorname{span}(\varnothing)=\{0_V\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tunjukkan bahwa \(0_V\) berada dalam span \(S\), lalu periksa bahwa span \(S\) tertutup terhadap penjumlahan dan perkalian skalar. Kedua, tunjukkan bahwa setiap anggota \(S\) berada dalam span \(S\). Ketiga, ambil sembarang subruang \(U\) yang memuat \(S\), lalu gunakan sifat tertutup \(U\) untuk membuktikan bahwa setiap kombinasi linear berhingga dari anggota \(S\) berada dalam \(U\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan span dari \(u=(1,0,1)\) dan \(v=(0,1,1)\) di \(\mathbb{R}^3\). Langkah 1: Ambil \(a,b\in\mathbb{R}\) dan hitung \(au+bv=a(1,0,1)+b(0,1,1)=(a,b,a+b)\). Langkah 2: Setiap pasangan koefisien \(a,b\) menghasilkan vektor berbentuk \((a,b,a+b)\), dan setiap vektor berbentuk itu diperoleh dengan memilih koefisien yang sama. Hasil akhir: \(\operatorname{span}\{u,v\}=\{(a,b,a+b):a,b\in\mathbb{R}\}\). Verifikasi: Himpunan tersebut memuat \(u\) dan \(v\), serta tertutup terhadap penjumlahan dan perkalian skalar karena kedua operasi mempertahankan hubungan komponen ketiga sama dengan jumlah dua komponen pertama. Latihan: Nyatakan \(\operatorname{span}\{(1,1,0),(0,1,1)\}\) sebagai himpunan vektor dengan parameter real.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas span aljabar yang dibentuk dari kombinasi linear berhingga. Jarak, penutupan topologis, dan span tertutup tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat minimal span menjelaskan mengapa penghapusan pembangkit redundan pada subbab D dapat mempertahankan subruang yang dibangkitkan. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1.</p>

  </details>

  <details>
  <summary><h3>C. Keanggotaan span melalui sistem koefisien</h3></summary>

  <p><strong>Catatan:</strong> Representasi target harus memenuhi seluruh persamaan komponen, bukan hanya sebagian persamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu target merupakan kombinasi linear dari vektor-vektor pembangkit dengan menyelesaikan dan memeriksa sistem koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Keanggotaan suatu target dalam span berarti terdapat koefisien skalar yang menghasilkan target tersebut. Persyaratan ini dapat ditulis sebagai sistem persamaan dengan koefisien yang tidak diketahui. Target termasuk span tepat ketika sistem tersebut konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(v_1,\ldots,v_n\in V\) dan \(w\in V\), berlaku \(w\in\operatorname{span}\{v_1,\ldots,v_n\}\) jika dan hanya jika terdapat \(a_1,\ldots,a_n\in\mathbb{F}\) sehingga \(a_1v_1+\cdots+a_nv_n=w\). Jika vektor-vektor ditulis sebagai kolom matriks \(A=[v_1\ \cdots\ v_n]\), syarat tersebut setara dengan adanya solusi \(x\in\mathbb{F}^n\) untuk \(Ax=w\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan koefisien tak diketahui untuk setiap vektor pembangkit. Kedua, susun persamaan dengan menyamakan setiap komponen kombinasi linear dengan komponen target. Ketiga, selesaikan seluruh sistem persamaan dan periksa konsistensinya. Jika sistem konsisten, target berada dalam span; jika tidak, target tidak berada dalam span.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji apakah \((2,3,5)\) dan \((2,3,6)\) berada dalam \(\operatorname{span}\{(1,0,1),(0,1,1)\}\). Langkah 1: Bentuk kombinasi \(a(1,0,1)+b(0,1,1)=(a,b,a+b)\), sehingga target \((x,y,z)\) berada dalam span tepat ketika \(a=x\), \(b=y\), dan \(z=x+y\). Langkah 2: Untuk \((2,3,5)\), pilihan \(a=2\) dan \(b=3\) memenuhi \(a+b=5\); untuk \((2,3,6)\), pilihan yang dipaksakan \(a=2\) dan \(b=3\) menghasilkan \(a+b=5\ne6\). Hasil akhir: \((2,3,5)\) berada dalam span, sedangkan \((2,3,6)\) tidak. Verifikasi: \(2(1,0,1)+3(0,1,1)=(2,3,5)\), dan tidak ada pilihan \(a,b\) yang menghasilkan komponen pertama \(2\), komponen kedua \(3\), serta komponen ketiga \(6\) sekaligus. Latihan: Uji apakah \((1,4,5)\) dan \((1,4,6)\) berada dalam span yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai penyelesaian sistem linear dasar untuk memutuskan keanggotaan span, tanpa mengembangkan teori matriks secara terpisah. Penafsiran yang lebih umum melalui ruang kolom dan pemetaan linear dibahas pada bab lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian keanggotaan span merupakan contoh langsung dari pemeriksaan konsistensi \(Ax=w\), sedangkan hubungan umumnya dengan ruang kolom dibahas pada materi pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Menghapus pembangkit redundan</h3></summary>

  <p><strong>Catatan:</strong> Penghapusan suatu pembangkit hanya sah jika span yang dibangkitkan terbukti tidak berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghapus satu pembangkit yang merupakan kombinasi linear pembangkit lain dan membuktikan bahwa span tetap sama.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu daftar pembangkit memiliki unsur redundan jika salah satu vektornya merupakan kombinasi linear dari vektor-vektor lain dalam daftar. Vektor tersebut dapat dihapus tanpa mengubah span. Kesetaraan span dibuktikan dengan menunjukkan inklusi dalam kedua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor \(v_k\) disebut redundan terhadap \(v_1,\ldots,v_{k-1},v_{k+1},\ldots,v_n\) jika \(v_k\in\operatorname{span}\{v_1,\ldots,v_{k-1},v_{k+1},\ldots,v_n\}\). Dalam keadaan itu, \(\operatorname{span}\{v_1,\ldots,v_n\}=\operatorname{span}\{v_1,\ldots,v_{k-1},v_{k+1},\ldots,v_n\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan vektor yang hendak dihapus sebagai kombinasi linear vektor-vektor yang dipertahankan. Kedua, gunakan representasi tersebut untuk menunjukkan bahwa setiap kombinasi linear dari daftar semula berada dalam span daftar yang dipertahankan. Ketiga, gunakan fakta bahwa daftar yang dipertahankan merupakan bagian dari daftar semula untuk mendapatkan inklusi sebaliknya. Kedua inklusi itu membuktikan kesamaan span.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan \(v_1=(1,0,1)\), \(v_2=(0,1,1)\), dan \(v_3=(1,2,3)\). Langkah 1: Hitung \(v_1+2v_2=(1,0,1)+2(0,1,1)=(1,2,3)=v_3\). Langkah 2: Karena \(v_3\) berada dalam \(\operatorname{span}\{v_1,v_2\}\), setiap kombinasi \(av_1+bv_2+cv_3\) dapat ditulis sebagai \((a+c)v_1+(b+2c)v_2\). Hasil akhir: \(\operatorname{span}\{v_1,v_2,v_3\}=\operatorname{span}\{v_1,v_2\}\). Verifikasi: Inklusi dari kanan ke kiri berlaku karena \(v_1,v_2\) ada pada kedua daftar, sedangkan inklusi dari kiri ke kanan berlaku karena \(v_3=v_1+2v_2\). Latihan: Tentukan apakah \((2,1,4)\) dapat dihapus dari daftar \((1,0,1),(0,1,1),(2,1,4)\), lalu buktikan kesamaan span jika dapat.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghapusan pembangkit dalam subbab ini memerlukan hubungan kombinasi linear yang dinyatakan secara eksplisit. Teori lengkap tentang basis, kebebasan linear, dan algoritme memperoleh basis dibahas pada bab tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Penghapusan pembangkit redundan membantu membentuk daftar yang lebih sederhana dan mengantar pada pembahasan basis serta dimensi. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4.</p>

  </details>

  <details>
  <summary><h3>E. Ruang polinomial semua derajat</h3></summary>

  <p><strong>Catatan:</strong> Ruang ini menunjukkan bahwa himpunan pembangkit tak hingga dapat membentuk ruang vektor yang tidak dibangkitkan oleh sejumlah hingga vektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa setiap polinomial merupakan kombinasi linear berhingga dari monomial, meskipun ruang semua polinomial memiliki pembangkit tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang \(\mathbb{F}[t]\) memuat polinomial berkoefisien dalam medan \(\mathbb{F}\) dan berderajat berhingga. Monomial \(1,t,t^2,\ldots\) membangkitkan ruang tersebut karena setiap polinomial hanya memiliki sejumlah hingga suku tak nol. Pembangkit tak hingga tidak berarti bahwa kombinasi linear yang digunakan boleh memiliki tak hingga banyak suku tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk suatu medan \(\mathbb{F}\), \(\mathbb{F}[t]\) adalah ruang polinomial dalam peubah \(t\) dengan koefisien di \(\mathbb{F}\). Setiap \(p(t)\in\mathbb{F}[t]\) berbentuk \(p(t)=a_0+a_1t+\cdots+a_nt^n\) untuk suatu bilangan bulat \(n\geq0\) dan koefisien \(a_0,\ldots,a_n\in\mathbb{F}\). Dengan demikian, \(\mathbb{F}[t]=\operatorname{span}\{t^k:k\geq0\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tulis polinomial yang diberikan dalam bentuk jumlah suku-suku monomialnya. Kedua, identifikasi koefisien tak nol dan pangkat yang bersesuaian. Ketiga, nyatakan polinomial tersebut sebagai kombinasi linear dari monomial yang muncul dengan koefisiennya, sambil menetapkan koefisien nol untuk pangkat lain yang diperlukan. Kesimpulannya, representasi setiap polinomial hanya memuat sejumlah hingga suku tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan \(3-2t+5t^4\) sebagai kombinasi linear dari monomial \(1,t,t^2,\ldots\). Langkah 1: Identifikasi koefisien tak nol, yaitu \(3\) untuk \(1\), \(-2\) untuk \(t\), dan \(5\) untuk \(t^4\). Langkah 2: Berikan koefisien nol kepada \(t^2\) dan \(t^3\), sehingga diperoleh \(3\cdot1-2t+0t^2+0t^3+5t^4\). Hasil akhir: \(3-2t+5t^4=3\cdot1-2\cdot t+5\cdot t^4\), suatu kombinasi linear berhingga. Verifikasi: Menggabungkan suku-suku pada ruas kanan menghasilkan kembali \(3-2t+5t^4\). Latihan: Tulis \(t^7-4t^2+1\) sebagai kombinasi linear berhingga dari monomial dan sebutkan monomial yang koefisiennya tidak nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas polinomial berderajat berhingga, bukan deret formal tak hingga atau fungsi analitik. Pembuktian bahwa \(\mathbb{F}[t]\) tidak memiliki pembangkit hingga ditunda hingga pembahasan dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas perbedaan antara himpunan pembangkit yang tak hingga dan kombinasi linear berhingga, serta menyiapkan pembahasan dimensi ruang vektor. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.A.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kebebasan linear dan relasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menentukan kebebasan linear melalui relasi nol, mengenali dependensi dari satu relasi nontrivial, dan menghubungkan kebebasan dengan keunikan representasi.</p>

  <details>
  <summary><h3>A. Relasi nol dan definisi independen</h3></summary>

  <p><strong>Catatan:</strong> Relasi nol memberikan cara umum untuk menguji kebebasan tanpa mencoba berbagai kemungkinan koefisien satu per satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu daftar vektor bebas dengan menunjukkan bahwa relasi nolnya hanya memiliki koefisien nol.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi nol menyatakan bahwa kombinasi linear suatu daftar vektor menghasilkan vektor nol. Daftar vektor disebut bebas apabila satu-satunya relasi nol yang mungkin adalah relasi dengan semua koefisien sama dengan nol. Urutan anggota daftar dipertahankan selama pengujian, sehingga setiap koefisien merujuk pada vektor tertentu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 𝔽 suatu medan dan V ruang vektor atas 𝔽. Daftar terurut (v₁,…,vₖ) di V disebut bebas linear apabila, untuk setiap a₁,…,aₖ ∈ 𝔽, persamaan Σᵢ₌₁ᵏ aᵢvᵢ = 0 mengakibatkan a₁ = ⋯ = aₖ = 0. Jika ada koefisien yang tidak nol dalam suatu relasi tersebut, daftar itu disebut bergantung linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan persamaan a₁v₁ + ⋯ + aₖvₖ = 0 dengan koefisien yang belum diketahui. Kedua, samakan komponen yang bersesuaian pada kedua ruas untuk memperoleh persamaan bagi koefisien. Terakhir, selesaikan persamaan tersebut dan nyatakan daftar bebas hanya jika semua koefisien harus bernilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji kebebasan v₁ = (1,0,1) dan v₂ = (0,1,1) di ℝ³. Langkah 1: Misalkan av₁ + bv₂ = (0,0,0), sehingga (a,b,a+b) = (0,0,0). Langkah 2: Dari komponen pertama diperoleh a = 0, sedangkan dari komponen kedua diperoleh b = 0; komponen ketiga juga bernilai a + b = 0. Hasil akhir: Kedua vektor tersebut bebas linear. Verifikasi: Satu-satunya pasangan koefisien yang memenuhi relasi nol adalah (a,b) = (0,0). Latihan: Uji apakah (1,1,0) dan (0,1,1) bebas linear di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dan pengujian langsung kebebasan daftar vektor yang berhingga. Penggunaan eliminasi baris secara sistematis untuk menguji kebebasan dalam bentuk matriks tidak dibahas secara terperinci di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Relasi nol menjadi dasar untuk memahami dependensi pada Subbab B dan keunikan representasi pada Subbab F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Dependensi dari satu relasi nontrivial</h3></summary>

  <p><strong>Catatan:</strong> Satu relasi nol dengan koefisien yang tidak semuanya nol sudah cukup untuk membuktikan bahwa suatu daftar bergantung linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dependensi linear dengan menyajikan dan memeriksa satu relasi nol nontrivial.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan dependensi, tidak perlu menentukan semua relasi nol yang mungkin. Cukup tunjukkan satu kombinasi linear yang bernilai vektor nol dan memiliki setidaknya satu koefisien tidak nol. Relasi tersebut memperlihatkan bahwa setidaknya satu vektor dapat dinyatakan sebagai kombinasi linear vektor lain dalam daftar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar (v₁,…,vₖ) bergantung linear apabila terdapat a₁,…,aₖ ∈ 𝔽 yang tidak semuanya nol sehingga Σᵢ₌₁ᵏ aᵢvᵢ = 0. Sebagai contoh, persamaan v₁ + 2v₂ − v₃ = 0 adalah relasi nontrivial apabila koefisien 1, 2, dan −1 tidak semuanya nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih atau temukan koefisien yang membentuk suatu kombinasi linear dari vektor-vektor dalam daftar. Kedua, hitung kombinasi tersebut dan pastikan hasilnya benar-benar vektor nol. Terakhir, tunjukkan bahwa setidaknya satu koefisien tidak nol, lalu simpulkan bahwa daftar itu bergantung linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa daftar v₁ = (1,0,1), v₂ = (0,1,1), dan v₃ = (1,2,3) di ℝ³. Langkah 1: Hitung v₁ + 2v₂ = (1,0,1) + (0,2,2) = (1,2,3). Langkah 2: Kurangi v₃ sehingga v₁ + 2v₂ − v₃ = (1,2,3) − (1,2,3) = (0,0,0). Hasil akhir: Daftar tersebut bergantung linear karena relasi nolnya memiliki koefisien 1, 2, dan −1 yang tidak semuanya nol. Verifikasi: Persamaan itu juga dapat ditulis sebagai v₃ = v₁ + 2v₂, sehingga v₃ merupakan kombinasi linear dua vektor lainnya. Latihan: Temukan satu relasi nol nontrivial untuk (1,0), (0,1), dan (1,1) di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menggunakan satu saksi relasi nontrivial untuk membuktikan dependensi. Banyaknya vektor saja bukan bukti yang memadai kecuali dimensi ruang ambien telah diketahui dan teorema yang sesuai telah dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Dependensi menunjukkan adanya anggota yang dapat dihilangkan tanpa mengubah ruang yang dibangun oleh daftar tersebut; gagasan ini berkaitan dengan pembentukan basis pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Vektor nol, pengulangan, dan daftar kosong</h3></summary>

  <p><strong>Catatan:</strong> Penanganan kasus batas membuat definisi kebebasan berlaku konsisten, termasuk untuk ruang vektor nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kebebasan linear daftar yang memuat vektor nol, vektor berulang, atau tidak memiliki anggota.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar yang memuat vektor nol selalu bergantung linear karena vektor nol dapat diberi koefisien tidak nol tanpa mengubah jumlahnya. Dua anggota yang sama juga menghasilkan relasi nol dengan koefisien berlawanan tanda. Sebaliknya, daftar kosong bebas secara konvensi karena tidak ada koefisien yang dapat menjadi saksi relasi nontrivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang vektor V, daftar yang memuat 0 ∈ V bergantung linear, sebab koefisien 1 pada vektor nol dan koefisien 0 pada anggota lainnya menghasilkan jumlah nol. Daftar kosong, yang dinotasikan dengan (), bebas linear secara konvensi. Daftar terurut yang memiliki anggota berulang tetap memperhitungkan setiap kemunculan sebagai posisi tersendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah salah satu anggota daftar adalah vektor nol; jika demikian, gunakan koefisien 1 untuk anggota itu dan 0 untuk anggota lainnya. Jika dua anggota sama, beri koefisien 1 dan −1 kepada kedua kemunculan tersebut serta koefisien 0 kepada anggota lainnya. Untuk daftar kosong, terapkan definisi dengan memperhatikan bahwa tidak ada koefisien dan relasi nontrivial tidak mungkin dibentuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kebebasan daftar ((0,0), (1,0)) dan daftar ((1,0), (1,0)) di ℝ². Langkah 1: Pada daftar pertama, ambil koefisien 1 untuk (0,0) dan 0 untuk (1,0), sehingga 1(0,0) + 0(1,0) = (0,0). Langkah 2: Pada daftar kedua, ambil koefisien 1 dan −1, sehingga 1(1,0) − 1(1,0) = (0,0). Hasil akhir: Kedua daftar bergantung linear; daftar kosong justru bebas linear. Verifikasi: Setiap contoh memiliki relasi nol dengan koefisien yang tidak semuanya nol, sedangkan daftar kosong tidak memiliki koefisien apa pun. Latihan: Tentukan apakah daftar ((2,−1), (2,−1)) bebas atau bergantung linear, lalu tuliskan relasi nolnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kasus batas berdasarkan definisi kebebasan dan tidak membahas klasifikasi semua himpunan bagian ruang vektor. Daftar berulang tetap diperlakukan sebagai daftar terurut, bukan sebagai himpunan yang menghapus kemunculan berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi bahwa daftar kosong bebas mendukung definisi basis bagi ruang nol dan konsistensi dimensi nol pada Bab 5. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.5–§1.6.</p>

  </details>

  <details>
  <summary><h3>D. Independensi polinomial dari koefisien</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan polinomial diperiksa dengan membandingkan koefisien pangkat yang bersesuaian, bukan dengan menguji nilai pada satu titik saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kebebasan daftar polinomial dengan menyamakan koefisien pada relasi polinomial.</p>

  <h4>Poin bahasan</h4>
  <p>Polinomial diperlakukan sebagai unsur ruang vektor, sehingga relasi di antara polinomial merupakan identitas polinomial. Suatu polinomial sama dengan polinomial nol jika dan hanya jika semua koefisiennya sama dengan nol. Kesamaan nilai dua polinomial pada satu atau beberapa titik tertentu tidak dengan sendirinya membuktikan bahwa keduanya identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>𝔽[t] menyatakan ruang polinomial dalam variabel t dengan koefisien di medan 𝔽. Polinomial a + bt + ct² sama dengan polinomial nol di 𝔽[t] jika dan hanya jika a = b = c = 0. Daftar polinomial (p₁,…,pₖ) bebas apabila identitas Σᵢ₌₁ᵏ aᵢpᵢ(t) = 0 mengakibatkan semua aᵢ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan kombinasi linear umum dari polinomial yang diuji dan samakan kombinasi itu dengan polinomial nol. Kedua, kumpulkan suku-suku dengan pangkat t yang sama dan samakan setiap koefisiennya dengan nol. Terakhir, selesaikan persamaan koefisien dan simpulkan kebebasan hanya jika semua koefisien kombinasi linear harus nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji kebebasan p₁ = 1, p₂ = 1 + t, dan p₃ = t² di ℝ[t]. Langkah 1: Misalkan ap₁ + bp₂ + cp₃ = 0, sehingga a + b(1 + t) + ct² = (a + b) + bt + ct² = 0. Langkah 2: Samakan koefisien tiap pangkat, sehingga a + b = 0, b = 0, dan c = 0; dari b = 0 dan a + b = 0 diperoleh a = 0. Hasil akhir: Ketiga polinomial tersebut bebas linear. Verifikasi: Satu-satunya penyelesaian bagi persamaan koefisien adalah a = b = c = 0. Latihan: Uji kebebasan polinomial 1 + t dan 1 − t di ℝ[t].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pengujian pada polinomial berderajat hingga dengan membandingkan koefisien. Evaluasi polinomial dan penggunaan matriks untuk menyelesaikan sistem koefisien dibahas pada bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian ini berguna saat menentukan koordinat polinomial dan saat membuktikan identitas aljabar, tetapi tidak menggantikan pembuktian berdasarkan koefisien. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.3–§4.4.</p>

  </details>

  <details>
  <summary><h3>E. Independensi matriks melalui entri</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan matriks ditentukan oleh kesamaan entri pada posisi yang sama, sehingga entri dapat digunakan langsung untuk menguji kebebasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kebebasan suatu daftar matriks dengan memeriksa entri-entri pada posisi yang bersesuaian.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap posisi entri pada matriks memberikan persamaan bagi koefisien kombinasi linear. Matriks satuan posisi menyediakan contoh langsung daftar matriks yang bebas. Jika entri diratakan menjadi vektor, urutan pembacaan entri harus dinyatakan agar korespondensi tetap jelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mₘ,ₙ(𝔽) menyatakan ruang matriks berukuran m × n dengan entri di 𝔽. Matriks Eᵢⱼ ∈ Mₘ,ₙ(𝔽) memiliki entri 1 pada posisi (i,j) dan entri 0 pada semua posisi lainnya. Dua matriks sama jika dan hanya jika semua entri pada posisi yang bersesuaian sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan kombinasi linear umum Σᵢ,ⱼ aᵢⱼEᵢⱼ dan samakan dengan matriks nol. Kedua, periksa entri pada posisi (i,j); entri itu sama dengan aᵢⱼ. Terakhir, simpulkan bahwa semua koefisien nol dan daftar bebas jika setiap entri memaksa aᵢⱼ = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji kebebasan empat matriks E₁₁, E₁₂, E₂₁, dan E₂₂ di M₂,₂(ℝ). Langkah 1: Misalkan aE₁₁ + bE₁₂ + cE₂₁ + dE₂₂ = 0₂, sehingga matriks di ruas kiri adalah [[a,b],[c,d]]. Langkah 2: Samakan entri-entri yang bersesuaian dengan matriks nol [[0,0],[0,0]], sehingga a = b = c = d = 0. Hasil akhir: Keempat matriks tersebut bebas linear. Verifikasi: Setiap koefisien sama dengan satu entri pada matriks hasil, maka tidak ada relasi nol nontrivial. Latihan: Uji kebebasan [[1,0],[0,0]] dan [[0,0],[0,1]] di M₂,₂(ℝ).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan kebebasan melalui entri matriks dan tidak membahas penghitungan determinan. Perataan entri dapat digunakan jika urutan pembacaan dinyatakan dengan jelas dan tidak mengubah korespondensi antarkoefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar matriks satuan posisi menjadi contoh konkret basis ruang matriks dan terhubung dengan pembahasan dimensi pada Bab 5. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.3–§4.5.</p>

  </details>

  <details>
  <summary><h3>F. Keunikan representasi pada span</h3></summary>

  <p><strong>Catatan:</strong> Kebebasan linear menjamin keunikan koefisien representasi, sedangkan keberadaan representasi berkaitan dengan apakah vektor tersebut berada di dalam span.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu daftar bebas jika dan hanya jika setiap vektor di span-nya memiliki representasi linear yang unik.</p>

  <h4>Poin bahasan</h4>
  <p>Dua representasi untuk vektor yang sama dapat dibandingkan dengan mengurangkan salah satunya dari yang lain. Selisih tersebut menghasilkan relasi nol yang koefisiennya adalah selisih koefisien dari kedua representasi. Kebebasan memastikan bahwa selisih semua koefisien itu nol, sedangkan keunikan representasi memaksa setiap relasi nol menjadi trivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Span daftar (v₁,…,vₖ) di V adalah himpunan semua kombinasi linear Σᵢ₌₁ᵏ aᵢvᵢ dengan aᵢ ∈ 𝔽. Representasi suatu x ∈ span(v₁,…,vₖ) adalah pilihan koefisien a₁,…,aₖ yang memenuhi x = Σᵢ₌₁ᵏ aᵢvᵢ. Jika dua representasi memenuhi Σaᵢvᵢ = Σbᵢvᵢ, maka Σ(aᵢ − bᵢ)vᵢ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, untuk membuktikan keunikan dari kebebasan, anggap suatu vektor memiliki dua representasi dan kurangkan kedua persamaan tersebut. Kedua, gunakan kebebasan untuk menyimpulkan aᵢ − bᵢ = 0 bagi setiap i, sehingga kedua representasi sama. Untuk arah sebaliknya, andaikan setiap vektor di span memiliki representasi unik, lalu terapkan keunikan itu pada representasi vektor nol dan representasi trivialnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan representasi (2,3,5) menggunakan v₁ = (1,0,1) dan v₂ = (0,1,1) di ℝ³. Langkah 1: Hitung 2v₁ + 3v₂ = 2(1,0,1) + 3(0,1,1) = (2,3,5). Langkah 2: Jika av₁ + bv₂ = (2,3,5), maka (a,b,a+b) = (2,3,5), sehingga a = 2 dan b = 3; persamaan komponen ketiga juga terpenuhi karena 2 + 3 = 5. Hasil akhir: Representasi (2,3,5) pada span kedua vektor tersebut adalah 2v₁ + 3v₂ dan representasi itu unik. Verifikasi: Jika dua pasangan koefisien menghasilkan vektor yang sama, pengurangan kedua persamaan menghasilkan relasi nol; kebebasan v₁ dan v₂ memaksa kedua pasangan koefisien sama. Latihan: Tentukan koordinat unik (4,−1,3) terhadap v₁ = (1,0,1) dan v₂ = (0,1,1), atau jelaskan jika vektor itu tidak berada dalam span keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan yang dibahas berlaku untuk representasi relatif terhadap daftar tertentu dan hanya bagi vektor dalam span daftar itu. Keunikan tersebut tidak menyatakan bahwa daftar membangun seluruh ruang ambien.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan kebebasan dan sifat representasi yang menjadi salah satu dasar definisi basis pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Basis pada beberapa jenis ruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan syarat perentangan dan kebebasan linear, serta memperjelas ruang yang sedang diberi basis.</p>

  <details>
  <summary><h3>A. Dua syarat basis dan ruang ambien</h3></summary>

  <p><strong>Catatan:</strong> Dua bukti pendek lebih informatif daripada menyatakan bahwa vektor tampak berbeda arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu daftar vektor merupakan basis bagi ruang yang dinyatakan.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu basis harus merentang seluruh ruang dan bebas linear. Sifat basis selalu relatif terhadap ruang ambien yang disebutkan, sehingga daftar yang menjadi basis bagi suatu subruang belum tentu menjadi basis bagi ruang yang lebih besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) atas medan \(\mathbb{F}\), daftar terurut \(B=(v_1,\ldots,v_k)\), dengan \(v_i\in V\), disebut basis bagi \(V\) jika \(\operatorname{span}(B)=V\) dan \(B\) bebas linear. Artinya, setiap \(v\in V\) dapat ditulis sebagai kombinasi linear anggota \(B\), dan persamaan \(\sum_{i=1}^{k}a_i v_i=0\), dengan \(a_i\in\mathbb{F}\), hanya memiliki solusi \(a_1=\cdots=a_k=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan vektor sembarang \(v\in V\) sebagai kombinasi linear calon anggota basis untuk membuktikan bahwa daftar itu merentang \(V\). Berikutnya, tetapkan kombinasi linear daftar tersebut sama dengan vektor nol dan buktikan bahwa semua koefisiennya harus nol. Terakhir, pastikan kedua bukti berlaku pada ruang ambien yang dinyatakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(V=\{(x,y,z)\in\mathbb{R}^3:z=x+y\}\), \(u=(1,0,1)\), dan \(v=(0,1,1)\). Langkah 1: Untuk setiap \((x,y,z)\in V\), berlaku \(z=x+y\), sehingga \((x,y,z)=x(1,0,1)+y(0,1,1)=xu+yv\); jadi \(\operatorname{span}\{u,v\}=V\). Langkah 2: Jika \(au+bv=(0,0,0)\), maka \((a,b,a+b)=(0,0,0)\), sehingga \(a=b=0\); jadi \(u,v\) bebas linear. Hasil akhir: \(\{u,v\}\) merupakan basis bagi \(V\), tetapi bukan basis bagi \(\mathbb{R}^3\) karena rentangnya hanya bidang \(V\). Verifikasi: \(u\) dan \(v\) memenuhi \(z=x+y\), sedangkan \((0,0,1)\in\mathbb{R}^3\) tidak berada di \(V\). Latihan: Buktikan bahwa \(\{(1,0),(0,1)\}\) merupakan basis bagi \(\mathbb{R}^2\), tetapi bukan basis bagi \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembuktian basis melalui perentangan dan kebebasan linear pada ruang vektor dasar. Klaim bahwa suatu daftar merupakan basis harus selalu menyebut ruang yang direntangnya.</p>

  <h4>Keterkaitan</h4>
  <p>Perentangan dan kebebasan linear menjadi dasar untuk membahas koordinat relatif pada Bab 7. Untuk konsep ruang, subruang, basis, dan dimensi lebih lanjut, lihat Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4, dan David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Basis standar dan basis bergeser polinomial</h3></summary>

  <p><strong>Catatan:</strong> Basis bergeser mengubah koefisien tanpa mengubah polinomial yang diwakilinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua daftar polinomial yang berbeda merupakan basis bagi \(P_2\).</p>

  <h4>Poin bahasan</h4>
  <p>Ruang \(P_2\) terdiri atas semua polinomial berkoefisien dalam \(\mathbb{R}\) yang berderajat paling tinggi dua, termasuk polinomial nol. Basis standar dan basis bergeser memberikan dua cara berbeda untuk menyatakan polinomial yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(P_2=\{a_0+a_1t+a_2t^2:a_0,a_1,a_2\in\mathbb{R}\}\). Daftar \(E=(1,t,t^2)\) dan \(B=(1,t-1,(t-1)^2)\) adalah calon basis bagi \(P_2\); suatu daftar menjadi basis jika merentang \(P_2\) dan bebas linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, uraikan setiap anggota daftar bergeser dalam basis standar untuk memperoleh hubungan antara kedua daftar. Berikutnya, gunakan hubungan tersebut untuk menyatakan \(1,t,t^2\) melalui anggota \(B\), sehingga terbukti bahwa \(B\) merentang \(P_2\). Terakhir, bandingkan koefisien \(1,t,t^2\) dalam relasi linear untuk membuktikan bahwa koefisien relasi itu semuanya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan \(1+t^2\) menggunakan daftar \(B=(1,t-1,(t-1)^2)\). Langkah 1: Kembangkan suku bergeser, sehingga \(2+2(t-1)+(t-1)^2=2+2t-2+t^2-2t+1=1+t^2\). Langkah 2: Koefisien terhadap \(B\) adalah \(2,2,1\), berturut-turut. Hasil akhir: \(1+t^2=2\cdot1+2(t-1)+(t-1)^2\). Verifikasi: Penyederhanaan ruas kanan menghasilkan \(1+t^2\), sesuai dengan polinomial semula. Latihan: Nyatakan \(t^2\) sebagai kombinasi linear anggota \(B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas polinomial berderajat paling tinggi dua, dengan koefisien dalam \(\mathbb{R}\), dan tidak menggunakan turunan atau rumus Taylor. Polinomial nol termasuk dalam \(P_2\), meskipun tidak memiliki derajat dalam pengertian biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan basis pada contoh ini menjadi bahan untuk membahas koordinat relatif pada Bab 7C. Konsep basis dan koordinat polinomial juga berkaitan dengan pembahasan basis dan sistem koordinat pada sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Basis matriks umum dan simetris</h3></summary>

  <p><strong>Catatan:</strong> Simetri menyatukan dua posisi entri luar diagonal menjadi satu parameter bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan basis bagi \(M_{2\times2}(\mathbb{R})\) dan subruang matriks simetris di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks satuan \(E_{ij}\) memiliki entri satu pada posisi \((i,j)\) dan nol pada posisi lainnya. Dalam matriks simetris, entri pada posisi \((1,2)\) dan \((2,1)\) harus sama, sehingga keduanya ditentukan oleh satu parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(M_{2\times2}(\mathbb{R})\) adalah ruang semua matriks \(2\times2\) dengan entri dalam \(\mathbb{R}\), dan \(S=\{A\in M_{2\times2}(\mathbb{R}):A^{\mathsf T}=A\}\) adalah subruang matriks simetris. Matriks \(E_{ij}\) memiliki entri ke-\((i,j)\) sama dengan satu dan semua entri lainnya sama dengan nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tulis matriks umum dalam \(M_{2\times2}(\mathbb{R})\) dengan empat parameter bebas dan nyatakan matriks itu sebagai kombinasi linear matriks-matriks satuan. Berikutnya, terapkan syarat \(A^{\mathsf T}=A\) untuk memperoleh bentuk matriks simetris dengan tiga parameter bebas. Terakhir, bandingkan entri-entri matriks untuk membuktikan bahwa koefisien representasinya unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan representasi basis bagi \(A=\begin{bmatrix}2&-1\\-1&3\end{bmatrix}\) dalam ruang matriks simetris. Langkah 1: Tetapkan \(E_{11}=\begin{bmatrix}1&0\\0&0\end{bmatrix}\), \(E_{12}=\begin{bmatrix}0&1\\0&0\end{bmatrix}\), \(E_{21}=\begin{bmatrix}0&0\\1&0\end{bmatrix}\), dan \(E_{22}=\begin{bmatrix}0&0\\0&1\end{bmatrix}\), sehingga \(A=2E_{11}-(E_{12}+E_{21})+3E_{22}\). Langkah 2: Setiap matriks simetris \(\begin{bmatrix}a&b\\b&c\end{bmatrix}\) memiliki representasi \(aE_{11}+b(E_{12}+E_{21})+cE_{22}\), dan kesamaan entri memaksa koefisiennya unik. Hasil akhir: \(\{E_{11},E_{12}+E_{21},E_{22}\}\) merupakan basis bagi \(S\), sehingga \(\dim S=3\). Verifikasi: Kombinasi tersebut menghasilkan entri diagonal \(2,3\) dan kedua entri luar diagonal \(-1\), tepat seperti pada \(A\). Latihan: Tuliskan \(\begin{bmatrix}4&2\\2&-1\end{bmatrix}\) sebagai kombinasi linear basis matriks simetris tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas matriks real berukuran \(2\times2\) dan subruang matriks simetrisnya. Dimensi ditentukan dari banyaknya anggota basis, bukan sekadar banyaknya entri yang tercetak.</p>

  <h4>Keterkaitan</h4>
  <p>Penguraian ke komponen simetris dan antisimetris pada Bab 9D menggunakan gagasan bahwa subruang dapat memiliki basis tersendiri. Konsep basis dan dimensi ruang matriks juga dibahas dalam sumber-sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Basis fungsi pada himpunan hingga</h3></summary>

  <p><strong>Catatan:</strong> Setiap nilai fungsi dapat dibaca oleh satu fungsi indikator, sehingga contoh abstrak menjadi konkret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan memverifikasi basis ruang fungsi pada domain hingga tanpa menggunakan kalkulus.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi pada domain berhingga ditentukan sepenuhnya oleh nilainya pada setiap titik domain. Fungsi indikator memisahkan kontribusi nilai di satu titik dari nilai di titik-titik lainnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(X=\{a,b,c\}\) dan \(\mathbb{F}\) suatu medan. Ruang \(\mathbb{F}^X\) adalah himpunan semua fungsi \(f:X\to\mathbb{F}\). Untuk setiap \(j\in X\), fungsi indikator \(\delta_j:X\to\mathbb{F}\) didefinisikan dengan \(\delta_j(s)=1\) jika \(s=j\), dan \(\delta_j(s)=0\) jika \(s\ne j\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, untuk fungsi \(f\in\mathbb{F}^X\), bentuk kombinasi \(f(a)\delta_a+f(b)\delta_b+f(c)\delta_c\). Berikutnya, evaluasi kombinasi itu pada setiap titik \(a,b,c\) untuk membuktikan bahwa hasilnya sama dengan \(f\). Terakhir, evaluasi relasi linear antara fungsi-fungsi indikator pada setiap titik untuk membuktikan kebebasan linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(X=\{a,b,c\}\), misalkan \(f(a)=2\), \(f(b)=-1\), dan \(f(c)=3\). Langkah 1: Bentuk \(g=2\delta_a-\delta_b+3\delta_c\). Langkah 2: Evaluasi diperoleh \(g(a)=2\), \(g(b)=-1\), dan \(g(c)=3\), sehingga \(g\) sama dengan \(f\) pada seluruh domain. Hasil akhir: \(f=2\delta_a-\delta_b+3\delta_c\), dan \(\{\delta_a,\delta_b,\delta_c\}\) merupakan basis bagi \(\mathbb{F}^X\). Verifikasi: Jika \(\alpha\delta_a+\beta\delta_b+\gamma\delta_c=0\), evaluasi pada \(a,b,c\) berturut-turut memberikan \(\alpha=\beta=\gamma=0\). Latihan: Nyatakan fungsi \(h:X\to\mathbb{R}\) dengan \(h(a)=0\), \(h(b)=4\), dan \(h(c)=-2\) sebagai kombinasi fungsi-fungsi indikator.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi pada domain hingga tiga titik; argumennya berlaku pula bagi himpunan hingga yang lebih besar. Hasil ini tidak menyatakan bahwa fungsi indikator berhingga membentuk basis bagi ruang semua fungsi pada domain tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi fungsi melalui nilai-nilainya berkaitan dengan pembahasan evaluasi dan ruang dual pada Bab 18A–B. Basis, koordinat, dan ruang fungsi berdimensi hingga juga dibahas dalam sumber-sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Basis ruang nol dan batas klaim daftar</h3></summary>

  <p><strong>Catatan:</strong> Kasus ruang nol memastikan bahwa definisi basis tetap konsisten pada ruang berdimensi paling kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa daftar kosong merupakan basis bagi ruang nol, sedangkan daftar yang memuat vektor nol bukanlah basis.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang nol \(\{0\}\) hanya memiliki satu vektor, yaitu vektor nol. Kombinasi linear dari daftar kosong secara konvensional bernilai nol, sedangkan daftar yang memuat vektor nol tidak bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar kosong, yang dinotasikan \(()\), memiliki rentang \(\operatorname{span}(\varnothing)=\{0\}\) dan dianggap bebas linear karena tidak memiliki koefisien yang dapat membentuk relasi taktrivial. Karena itu, \(()\) merupakan basis bagi ruang nol dan \(\dim\{0\}=0\). Sebaliknya, daftar yang memuat vektor nol tidak bebas linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan definisi kombinasi linear untuk melihat bahwa rentang daftar kosong hanya memuat vektor nol. Berikutnya, periksa bahwa syarat kebebasan linear untuk daftar kosong terpenuhi secara hampa. Terakhir, untuk daftar yang memuat vektor nol, berikan koefisien satu pada vektor nol tersebut dan nol pada anggota lainnya untuk memperoleh relasi taktrivial bernilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan daftar kosong dengan daftar \(((0,0))\) di \(\mathbb{R}^2\). Langkah 1: Rentang daftar kosong adalah \(\{(0,0)\}\), sehingga sama dengan ruang nol. Langkah 2: Daftar \(((0,0))\) juga merentang \(\{(0,0)\}\), tetapi persamaan \(1(0,0)=(0,0)\) merupakan relasi taktrivial. Hasil akhir: Daftar kosong merupakan basis bagi \(\{(0,0)\}\), sedangkan \(((0,0))\) bukan basis karena tidak bebas linear. Verifikasi: Banyaknya anggota basis ruang nol adalah nol, sehingga \(\dim\{(0,0)\}=0\). Latihan: Tentukan apakah daftar kosong merupakan basis bagi subruang \(\{0\}\) di \(\mathbb{R}^3\), lalu jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membedakan vektor nol, daftar kosong, dan himpunan ruang nol. Pembahasan dibatasi pada definisi basis dan dimensi ruang nol, bukan pada penerapan teorema rank–nullitas.</p>

  <h4>Keterkaitan</h4>
  <p>Ruang nol berkaitan dengan pembahasan kernel pada Bab 11A dan dengan rank penuh pada Bab 12C. Ruang nol, basis, dan dimensi juga dibahas dalam sumber-sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Dimensi, pertukaran, dan perluasan basis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun konsep dimensi dari lemma pertukaran, bukan dari pengamatan visual atau pilihan koordinat. Argumen tentang panjang daftar dan perluasan basis dalam bab ini mengandaikan ruang berdimensi hingga, kecuali ketika dibahas secara khusus bahwa ruang polinomial berdimensi tak hingga.</p>

  <details>
  <summary><h3>A. Lemma pertukaran dan ukuran daftar</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran menyediakan alasan matematis bahwa ukuran basis sama, bukan asumsi yang ditarik dari gambar. Koefisien yang dipakai untuk melakukan pertukaran harus dibuktikan tidak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap daftar bebas dalam ruang yang dibangkitkan oleh daftar hingga memiliki panjang paling banyak sepanjang daftar pembangkit tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Jika suatu daftar vektor membangkitkan ruang, setiap vektor dalam ruang itu dapat dinyatakan sebagai kombinasi linear daftar tersebut. Apabila vektor bebas pertama belum tercakup oleh vektor pembangkit yang tersisa, setidaknya satu koefisien dalam representasinya harus tidak nol sehingga satu vektor pembangkit dapat diganti tanpa mengubah ruang yang dibangkitkan. Penggantian ini dapat diulangi untuk setiap vektor dalam daftar bebas, sehingga panjang daftar bebas tidak mungkin melampaui panjang daftar pembangkit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) atas medan \(\mathbb{F}\), daftar \(u_1,\ldots,u_r\) bebas jika persamaan \(\sum_{i=1}^{r} a_i u_i=0\), dengan \(a_i\in\mathbb{F}\), hanya mempunyai solusi \(a_1=\cdots=a_r=0\). Daftar \(v_1,\ldots,v_n\) membangkitkan \(V\) jika \(V=\operatorname{span}(v_1,\ldots,v_n)\). Lemma pertukaran menyatakan bahwa jika daftar pertama bebas dan daftar kedua membangkitkan \(V\), maka \(r\le n\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan vektor bebas pertama sebagai kombinasi linear vektor pembangkit. Karena vektor bebas itu bukan vektor nol, setidaknya satu koefisien dalam representasi tersebut tidak nol. Selesaikan persamaan itu terhadap vektor pembangkit yang koefisiennya tidak nol, lalu gantikan vektor tersebut dengan vektor bebas pertama; operasi ini mempertahankan rentang linear daftar pembangkit. Ulangi langkah tersebut untuk setiap vektor bebas berikutnya, dengan menggunakan kebebasan linear untuk memastikan bahwa vektor yang sedang dimasukkan tidak berada dalam rentang linear vektor bebas sebelumnya. Setelah \(r\) penggantian, daftar pembangkit tetap mempunyai \(n\) anggota, sehingga \(r\le n\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa kebebasan tiga vektor \((1,0),(0,1),(1,1)\) di \(\mathbb{R}^2\). Langkah 1: Misalkan \(a(1,0)+b(0,1)+c(1,1)=(0,0)\), dengan \(a,b,c\in\mathbb{R}\). Langkah 2: Kesamaan komponen memberikan \(a+c=0\) dan \(b+c=0\); pilihan \(c=1\), \(a=-1\), dan \(b=-1\) menghasilkan relasi taktrivial. Hasil akhir: Ketiga vektor tersebut bergantung linear, sesuai dengan lemma karena \(\mathbb{R}^2\) dibangkitkan oleh dua vektor, yaitu \((1,0)\) dan \((0,1)\). Verifikasi: \(-(1,0)-(0,1)+(1,1)=(0,0)\). Latihan: Tentukan apakah \((1,0),(0,1)\) bebas di \(\mathbb{R}^2\), lalu jelaskan mengapa lemma pertukaran melarang tiga vektor bebas di ruang yang dibangkitkan oleh dua vektor.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti pertukaran ini menggunakan daftar pembangkit hingga dan tidak menyatakan bahwa suatu ruang berdimensi hingga mempunyai basis tunggal. Pembagian hanya dilakukan oleh koefisien yang telah dibuktikan tidak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Lemma ini menjadi landasan untuk mengekstrak basis dari daftar pembangkit dan membuktikan bahwa semua basis hingga memiliki panjang sama. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Mengekstrak basis dari pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Proses penghapusan berhenti karena panjang daftar berkurang setiap kali satu vektor yang berlebihan dihapus, bukan karena pemilihan vektor secara acak. Setiap penghapusan harus mempertahankan ruang yang dibangkitkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah daftar pembangkit hingga menjadi suatu basis dengan menghapus vektor yang bergantung pada vektor lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar pembangkit dapat memuat vektor yang tidak diperlukan untuk membangkitkan ruang. Jika satu vektor merupakan kombinasi linear vektor lainnya, penghapusan vektor itu tidak mengubah rentang linear daftar. Karena daftar semula hingga, penghapusan berulang berakhir pada daftar yang tetap membangkitkan ruang dan bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daftar hingga \(S=(v_1,\ldots,v_n)\) di \(V\), vektor \(v_j\) dapat dihapus tanpa mengubah rentang linear jika \(v_j\in\operatorname{span}(v_1,\ldots,v_{j-1},v_{j+1},\ldots,v_n)\). Basis \(V\) adalah daftar bebas yang membangkitkan \(V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah daftar pembangkit bebas. Jika tidak bebas, gunakan relasi linear taktrivial untuk memilih satu vektor yang dapat ditulis sebagai kombinasi linear vektor lainnya. Hapus vektor tersebut dan pertahankan daftar yang tersisa, sebab rentang linearnya tidak berubah. Ulangi pemeriksaan dan penghapusan sampai daftar bebas; proses pasti berhenti karena setiap penghapusan mengurangi panjang daftar sekurang-kurangnya satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ekstrak basis dari daftar \((1,0,1),(0,1,1),(1,2,3)\) di \(\mathbb{R}^3\). Langkah 1: Hitung \((1,0,1)+2(0,1,1)=(1,2,3)\), sehingga vektor ketiga merupakan kombinasi linear dua vektor pertama. Langkah 2: Hapus vektor ketiga dan periksa kebebasan \(a(1,0,1)+b(0,1,1)=(0,0,0)\); komponen pertama memberi \(a=0\), sedangkan komponen kedua memberi \(b=0\). Hasil akhir: Daftar \((1,0,1),(0,1,1)\) adalah basis bagi ruang yang dibangkitkan oleh daftar semula. Verifikasi: Vektor yang dihapus tetap dapat diperoleh dari dua vektor yang tersisa, sehingga ruang yang dibangkitkan tidak berubah. Latihan: Ekstrak basis dari daftar \((1,1),(2,2),(1,-1)\) di \(\mathbb{R}^2\), dan verifikasi rentang linear hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis yang diperoleh tidak harus tunggal, sebab daftar pembangkit awal dan pilihan vektor yang dihapus dapat berbeda. Prosedur ini berlaku langsung untuk daftar pembangkit hingga dan tidak menentukan basis ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini menggunakan kebebasan linear dan rentang linear, lalu mengantar pembaca kepada definisi dimensi melalui basis. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

  <details>
  <summary><h3>C. Memperluas daftar bebas menjadi basis</h3></summary>

  <p><strong>Catatan:</strong> Penambahan vektor harus didasarkan pada pengujian terhadap rentang linear, bukan sekadar pada apakah vektor itu berbeda dari vektor yang sudah tercantum. Vektor di luar rentang linear daftar bebas mempertahankan kebebasan linear ketika ditambahkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas daftar bebas di ruang berdimensi hingga menjadi suatu basis dengan menambahkan vektor yang belum berada dalam rentang linear daftar tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar bebas yang belum membangkitkan seluruh ruang dapat diperluas dengan menambahkan vektor dari luar rentang linearnya. Penambahan semacam itu mempertahankan kebebasan linear, sebab relasi yang melibatkan vektor baru akan menempatkannya dalam rentang linear vektor lama apabila koefisiennya tidak nol. Dalam ruang berdimensi hingga, proses berhenti ketika daftar yang diperoleh membangkitkan seluruh ruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(S\) adalah daftar bebas di ruang vektor \(V\) atas \(\mathbb{F}\), dan \(v\in V\setminus\operatorname{span}(S)\), maka daftar yang diperoleh dengan menambahkan \(v\) ke \(S\) tetap bebas. Basis adalah daftar bebas yang rentang linearnya sama dengan \(V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah rentang linear daftar bebas yang diberikan sudah sama dengan \(V\). Jika belum, pilih \(v\in V\) yang tidak termasuk dalam rentang linear daftar tersebut, lalu tambahkan \(v\); lemma penambahan menjamin daftar baru tetap bebas. Ulangi pemeriksaan ini sampai rentang linear daftar sama dengan \(V\). Jika \(V\) dibangkitkan oleh daftar hingga, lemma pertukaran membatasi banyaknya vektor bebas yang dapat ditambahkan, sehingga proses berakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Perluas daftar \((1,1,0)\) menjadi basis \(\mathbb{R}^3\). Langkah 1: Tambahkan \((0,1,0)\), yang tidak merupakan kelipatan \((1,1,0)\), sehingga kedua vektor tetap bebas. Langkah 2: Tambahkan \((0,0,1)\); jika \(a(1,1,0)+b(0,1,0)+c(0,0,1)=(0,0,0)\), komponen pertama memberi \(a=0\), komponen kedua memberi \(b=0\), dan komponen ketiga memberi \(c=0\). Hasil akhir: \((1,1,0),(0,1,0),(0,0,1)\) merupakan basis \(\mathbb{R}^3\). Verifikasi: Untuk setiap \((x,y,z)\in\mathbb{R}^3\), berlaku \((x,y,z)=x(1,1,0)+(y-x)(0,1,0)+z(0,0,1)\). Latihan: Perluas \((1,0,1)\) menjadi basis \(\mathbb{R}^3\) dan verifikasi kebebasan serta sifat pembangkitnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen bahwa penambahan berhenti menggunakan hipotesis bahwa \(V\) dibangkitkan oleh daftar hingga. Teorema ini menjamin adanya pelengkap yang menghasilkan basis, tetapi tidak menyatakan bahwa pelengkap itu tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan basis melengkapi proses pada subbab B: yang satu menghapus vektor dari daftar pembangkit, sedangkan yang lain menambahkan vektor pada daftar bebas. Gagasan ini juga digunakan dalam pembuktian hubungan antara dimensi ruang asal, kernel, dan jangkauan transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi tidak bergantung basis</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan ukuran semua basis harus dibuktikan sebelum dimensi didefinisikan sebagai bilangan yang melekat pada ruang. Bukti ini mengikuti langsung dari lemma pertukaran dengan menerapkan ketaksamaan pada dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa semua basis hingga suatu ruang vektor mempunyai jumlah anggota yang sama dan menggunakan jumlah tersebut untuk menentukan dimensi ruang.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap basis merupakan daftar bebas sekaligus daftar pembangkit. Jika \(B\) dan \(C\) adalah dua basis hingga dari ruang yang sama, lemma pertukaran memberi ketaksamaan antara panjang \(B\) dan panjang \(C\), lalu memberi ketaksamaan sebaliknya setelah perannya ditukar. Kedua ketaksamaan itu membuktikan bahwa jumlah anggota semua basis hingga sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang vektor \(V\) berdimensi hingga jika memiliki basis hingga. Untuk ruang tersebut, \(\dim_{\mathbb{F}}V\) adalah jumlah anggota suatu basis \(V\), yang tidak bergantung pada pilihan basis; untuk ruang nol, \(\dim_{\mathbb{F}}\{0\}=0\). Subskrip \(\mathbb{F}\) menandai medan skalar jika penegasan medan diperlukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua basis hingga \(B\) dan \(C\) bagi \(V\). Karena \(B\) bebas dan \(C\) membangkitkan \(V\), lemma pertukaran menghasilkan \(|B|\le |C|\). Karena \(C\) bebas dan \(B\) membangkitkan \(V\), penerapan lemma yang sama menghasilkan \(|C|\le |B|\). Simpulkan \(|B|=|C|\), lalu definisikan \(\dim_{\mathbb{F}}V=|B|\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan dimensi ruang polinomial \(P_2(\mathbb{R})\), yaitu polinomial berderajat paling tinggi dua. Langkah 1: Daftar \(1,t,t^2\) bebas karena \(a+bt+ct^2=0\) sebagai polinomial hanya jika \(a=b=c=0\), dan daftar itu membangkitkan setiap \(a+bt+ct^2\). Langkah 2: Daftar \(1,t-1,(t-1)^2\) juga membangkitkan ruang yang sama karena \(t=(t-1)+1\) dan \(t^2=(t-1)^2+2(t-1)+1\); kebebasannya mengikuti dari koefisien berturut-turut pada pangkat tertinggi. Hasil akhir: Kedua daftar merupakan basis dan \(\dim_{\mathbb{R}}P_2(\mathbb{R})=3\). Verifikasi: Setiap polinomial di \(P_2(\mathbb{R})\) memiliki tepat satu representasi sebagai kombinasi linear dari masing-masing daftar. Latihan: Buktikan bahwa \((1,0),(0,1)\) dan \((1,1),(1,-1)\) masing-masing merupakan basis \(\mathbb{R}^2\), lalu gunakan lemma pertukaran untuk membandingkan ukurannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi menghitung banyaknya vektor dalam suatu basis, bukan banyaknya entri atau koefisien pada satu vektor. Definisi ini dalam subbab ini berlaku untuk ruang yang memiliki basis hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi yang tidak bergantung pada basis memungkinkan perbandingan ukuran ruang dan menjadi dasar bagi teorema dimensi subruang serta klasifikasi ruang berdimensi hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh medan dan kesamaan dimensi subruang</h3></summary>

  <p><strong>Catatan:</strong> Nilai dimensi bergantung pada medan yang digunakan sebagai medan skalar. Sementara itu, kesamaan dimensi menyiratkan kesamaan ruang hanya jika kedua ruang merupakan subruang dari ruang yang sama dan salah satunya termuat dalam yang lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dimensi suatu ruang atas medan yang berbeda dan menggunakan kesamaan dimensi untuk menyimpulkan kesamaan subruang hanya ketika hipotesis inklusi dan dimensi hingga terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu himpunan dapat dipandang sebagai ruang vektor atas medan yang berbeda, dan perubahan medan dapat mengubah jumlah anggota basis. Contohnya, \(\mathbb{C}\) berdimensi dua atas \(\mathbb{R}\), tetapi berdimensi satu atas \(\mathbb{C}\). Untuk subruang \(U\subseteq V\) yang berdimensi hingga atas medan yang sama, kesamaan dimensi memaksa \(U=V\), sebab basis \(U\) yang diperluas menjadi basis \(V\) tidak dapat memperoleh anggota tambahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(\mathbb{C}\) sebagai ruang vektor atas \(\mathbb{R}\), basisnya adalah \(1,i\), sehingga \(\dim_{\mathbb{R}}\mathbb{C}=2\); sebagai ruang vektor atas \(\mathbb{C}\), basisnya adalah \(1\), sehingga \(\dim_{\mathbb{C}}\mathbb{C}=1\). Jika \(U\subseteq V\) adalah subruang berdimensi hingga atas medan \(\mathbb{F}\), maka \(\dim_{\mathbb{F}}U\le \dim_{\mathbb{F}}V\), dan \(\dim_{\mathbb{F}}U=\dim_{\mathbb{F}}V\) jika dan hanya jika \(U=V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan medan skalar yang digunakan untuk kedua ruang sebelum membandingkan dimensinya. Untuk \(U\subseteq V\), ambil basis \(U\) dan perluas basis itu menjadi basis \(V\). Jika dimensi \(U\) dan \(V\) sama, perluasan tersebut tidak dapat menambahkan vektor, sehingga basis \(U\) sudah membangkitkan \(V\) dan \(U=V\). Tanpa relasi inklusi, kesamaan dimensi hanya menyatakan bahwa kedua ruang memiliki basis dengan jumlah anggota sama, bukan bahwa keduanya merupakan himpunan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan subruang \(U=\mathbb{R}\cdot 1\) dan ruang \(V=\mathbb{C}\), dengan keduanya dipandang sebagai ruang atas \(\mathbb{R}\). Langkah 1: Basis \(U\) adalah \(\{1\}\), sehingga \(\dim_{\mathbb{R}}U=1\); basis \(V\) adalah \(\{1,i\}\), sehingga \(\dim_{\mathbb{R}}V=2\). Langkah 2: Karena \(U\subseteq V\) tetapi dimensinya tidak sama, \(U\) bukan seluruh \(V\). Hasil akhir: \(U\) adalah subruang sejati dari \(V\), sedangkan \(\dim_{\mathbb{C}}\mathbb{C}=1\) jika medan skalarnya \(\mathbb{C}\). Verifikasi: \(i\in\mathbb{C}\), tetapi \(i\notin\mathbb{R}\cdot 1\). Latihan: Untuk \(U=\{(x,0):x\in\mathbb{R}\}\subseteq\mathbb{R}^2\), hitung kedua dimensi dan gunakan inklusi untuk menentukan apakah \(U=\mathbb{R}^2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan \(U=V\) dari kesamaan dimensi memerlukan \(U\subseteq V\), dimensi hingga, dan medan skalar yang sama. Kesamaan dimensi dua ruang yang tidak memiliki relasi inklusi tidak menyatakan bahwa kedua ruang itu sama.</p>

  <h4>Keterkaitan</h4>
  <p>Pengaruh medan memperjelas bahwa dimensi selalu dihitung relatif terhadap medan skalar, sedangkan kriteria subruang ini digunakan ketika membandingkan ruang dan subruangnya. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.2.</p>

  </details>

  <details>
  <summary><h3>F. Batas dimensi hingga dan ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Batas derajat memberikan pembuktian langsung bahwa polinomial dalam satu variabel tidak dapat dibangkitkan oleh daftar hingga. Bukti ini tidak memerlukan teori basis tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ruang semua polinomial \(\mathbb{F}[t]\) berdimensi tak hingga dengan menggunakan batas derajat yang dihasilkan oleh daftar pembangkit hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap daftar hingga polinomial tak nol memiliki derajat maksimum yang membatasi derajat semua kombinasi linearnya. Polinomial \(t^{d+1}\) tidak dapat berada dalam rentang linear daftar yang seluruh anggotanya berderajat paling tinggi \(d\). Karena argumen ini berlaku untuk setiap daftar hingga, \(\mathbb{F}[t]\) tidak mempunyai daftar pembangkit hingga dan tidak berdimensi hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan \(\mathbb{F}\), \(\mathbb{F}[t]\) adalah ruang vektor polinomial dalam variabel \(t\) dengan koefisien di \(\mathbb{F}\). Jika \(p_1,\ldots,p_n\) adalah polinomial tak nol dan \(d=\max_i\deg p_i\), maka setiap polinomial dalam \(\operatorname{span}(p_1,\ldots,p_n)\) mempunyai derajat paling tinggi \(d\), kecuali polinomial nol yang derajatnya tidak didefinisikan atau dapat diperlakukan terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan \(\mathbb{F}[t]\) mempunyai daftar pembangkit hingga. Jika daftar itu memuat polinomial tak nol, ambil \(d\) sebagai derajat maksimum polinomial dalam daftar tersebut; polinomial nol tidak memengaruhi rentang linear. Setiap kombinasi linear daftar itu berderajat paling tinggi \(d\), sehingga \(t^{d+1}\) tidak berada dalam rentang linear tersebut, bertentangan dengan anggapan bahwa daftar itu membangkitkan \(\mathbb{F}[t]\). Jika seluruh daftar terdiri atas polinomial nol atau daftar itu kosong, rentang linearnya hanya \(\{0\}\), yang juga tidak sama dengan \(\mathbb{F}[t]\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tunjukkan bahwa \(t^3\notin\operatorname{span}(1,t,t^2)\) di \(\mathbb{F}[t]\). Langkah 1: Setiap kombinasi linear \(a+bt+ct^2\), dengan \(a,b,c\in\mathbb{F}\), berderajat paling tinggi dua jika polinomialnya tidak nol. Langkah 2: Polinomial \(t^3\) berderajat tiga, sehingga tidak mungkin sama dengan \(a+bt+ct^2\) untuk pilihan \(a,b,c\in\mathbb{F}\). Hasil akhir: \(t^3\notin\operatorname{span}(1,t,t^2)\), sehingga daftar tersebut tidak membangkitkan \(\mathbb{F}[t]\). Verifikasi: Kesamaan \(t^3=a+bt+ct^2\) akan membuat koefisien \(t^3\) pada ruas kanan sama dengan nol, padahal koefisiennya pada ruas kiri satu. Latihan: Buktikan bahwa untuk setiap daftar hingga polinomial di \(\mathbb{F}[t]\), terdapat polinomial yang tidak berada dalam rentang linear daftar tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini hanya menunjukkan bahwa \(\mathbb{F}[t]\) tidak memiliki basis hingga dan tidak membahas teori basis tak hingga. Kesimpulan mengenai derajat berlaku untuk kombinasi linear polinomial dalam satu variabel dengan koefisien dari medan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini membedakan ruang berdimensi hingga dari ruang yang memerlukan pembangkit tak hingga dan mengingatkan bahwa beberapa kesimpulan aljabar linier mensyaratkan dimensi hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Koordinat relatif terhadap basis terurut</h2></summary>

<p><strong>Catatan:</strong> Membaca koefisien sebagai representasi yang bergantung urutan, bukan mengganti vektor dengan daftar angka tanpa label.</p>

  <details>
  <summary><h3>A. Definisi vektor koordinat terurut</h3></summary>

  <p><strong>Catatan:</strong> Label basis adalah bagian jawaban, bukan hiasan notasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan vektor koordinat suatu vektor dengan memperhatikan urutan basis yang digunakan.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat ditentukan oleh koefisien dalam ekspansi vektor terhadap basis terurut. Urutan anggota basis menentukan urutan koefisien dalam vektor koordinat. Karena itu, notasi koordinat harus menyertakan penanda basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(V\) adalah ruang vektor atas medan \(\mathbb{F}\), dan \(B=(b_1,\ldots,b_n)\) adalah basis terurut bagi \(V\). Untuk setiap \(v\in V\), terdapat tepat satu \(n\)-tupel skalar \((c_1,\ldots,c_n)\in\mathbb{F}^n\) sehingga \(v=\sum_{i=1}^{n}c_i b_i\); vektor kolom \([v]_B=(c_1,\ldots,c_n)^{\mathsf T}\) disebut vektor koordinat \(v\) relatif terhadap \(B\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan anggota basis \(B\) dalam urutan yang diberikan. Kedua, nyatakan \(v\) sebagai kombinasi linear anggota-anggota basis tersebut dan tentukan koefisiennya. Ketiga, susun koefisien sebagai vektor kolom dengan urutan yang sama, lalu tulis label basis pada notasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(B=((1,1),(1,-1))\) dan \(v=(3,1)\). Langkah 1: Cari \(c_1,c_2\in\mathbb{R}\) yang memenuhi \(c_1(1,1)+c_2(1,-1)=(3,1)\), sehingga \(c_1+c_2=3\) dan \(c_1-c_2=1\). Langkah 2: Penjumlahan kedua persamaan memberi \(2c_1=4\), jadi \(c_1=2\) dan \(c_2=1\). Hasil akhir: \([v]_B=(2,1)^{\mathsf T}\). Verifikasi: \(2(1,1)+1(1,-1)=(3,1)=v\). Latihan: Tentukan \([(4,2)]_B\) untuk basis terurut yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat relatif terhadap \(B\) didefinisikan untuk vektor \(v\in V\), dengan \(B\) merupakan basis bagi \(V\). Daftar koefisien tanpa label basis tidak menentukan representasi secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Koordinat terurut menjadi dasar untuk merekonstruksi vektor pada Subbab B dan untuk menyusun matriks transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>B. Rekonstruksi vektor dari koordinat</h3></summary>

  <p><strong>Catatan:</strong> Rekonstruksi memberikan pemeriksa langsung bagi hasil penyelesaian koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi vektor dari koordinatnya dengan menggunakan kolom-kolom basis dalam urutan yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat relatif terhadap basis dapat digunakan untuk membangun kembali vektor asal melalui kombinasi linear anggota basis. Matriks kolom basis menyatakan operasi rekonstruksi secara ringkas. Ukuran matriks tersebut bergantung pada dimensi ruang ambien dan banyaknya anggota basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(B=(b_1,\ldots,b_n)\), dengan \(b_i\in\mathbb{F}^m\), definisikan \(P_B=[\,b_1\ \cdots\ b_n\,]\in\mathbb{F}^{m\times n}\). Jika \(v\in\operatorname{span}(B)\), maka \(v=P_B[v]_B=\sum_{i=1}^{n}c_i b_i\), dengan \([v]_B=(c_1,\ldots,c_n)^{\mathsf T}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, susun vektor-vektor basis sebagai kolom matriks \(P_B\) sesuai urutannya. Kedua, kalikan \(P_B\) dengan vektor koordinat yang bersesuaian. Ketiga, periksa hasil perkalian dengan menghitung kembali kombinasi linear kolom-kolom basis dan membandingkannya dengan vektor yang dituju.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(B=((1,1),(1,-1))\) dan \(c=(2,1)^{\mathsf T}\), matriks kolom basisnya ialah \(P_B=\begin{bmatrix}1&amp;1\\1&amp;-1\end{bmatrix}\). Langkah 1: Kalikan \(P_Bc=\begin{bmatrix}1&amp;1\\1&amp;-1\end{bmatrix}\begin{bmatrix}2\\1\end{bmatrix}\). Langkah 2: Hitung hasilnya sebagai \(\begin{bmatrix}2+1\\2-1\end{bmatrix}=\begin{bmatrix}3\\1\end{bmatrix}\). Hasil akhir: Vektor yang direkonstruksi ialah \(v=(3,1)\). Verifikasi: \(2(1,1)+1(1,-1)=(3,1)\). Latihan: Rekonstruksikan vektor yang koordinatnya \((1,3)^{\mathsf T}\) terhadap basis \(B\) tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks \(P_B\) berukuran \(m\times n\), dan tidak selalu mempunyai invers dua sisi; hal itu hanya mungkin jika \(m=n\) dan matriksnya tak singular. Pada ruang berdimensi lebih tinggi, sifat-sifat invers dan perubahan basis dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Rekonstruksi merupakan kebalikan dari penentuan koordinat pada Subbab A, sedangkan hubungan antara dua sistem koordinat dibahas pada perubahan basis. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Koordinat polinomial pada basis bergeser</h3></summary>

  <p><strong>Catatan:</strong> Perbedaan dua daftar tidak menandakan perbedaan polinomial yang direpresentasikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koordinat polinomial relatif terhadap basis bergeser dengan menyamakan koefisien polinomial.</p>

  <h4>Poin bahasan</h4>
  <p>Polinomial yang sama dapat mempunyai vektor koordinat berbeda pada basis yang berbeda. Untuk memperoleh koordinat pada basis bergeser, koefisien dalam kombinasi linear basis perlu dicari melalui identitas polinomial. Urutan basis menentukan urutan koordinat yang dihasilkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(P_2\) adalah ruang polinomial berkoefisien dalam \(\mathbb{R}\) yang berderajat paling tinggi dua. Basis terurut \(B=(1,t-1,(t-1)^2)\) menghasilkan \([p]_B=(c_0,c_1,c_2)^{\mathsf T}\) apabila \(p(t)=c_0+c_1(t-1)+c_2(t-1)^2\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan polinomial sebagai kombinasi linear anggota basis bergeser. Kedua, kembangkan setiap anggota basis ke dalam pangkat baku \(1,t,t^2\). Ketiga, samakan koefisien untuk setiap pangkat, selesaikan sistem persamaan, lalu substitusikan koefisien yang diperoleh untuk memeriksa identitas polinomial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan koordinat \(p(t)=1+t^2\) terhadap \(B=(1,t-1,(t-1)^2)\). Langkah 1: Misalkan \(1+t^2=c_0+c_1(t-1)+c_2(t-1)^2\); setelah dikembangkan, ruas kanan menjadi \((c_0-c_1+c_2)+(c_1-2c_2)t+c_2t^2\). Langkah 2: Samakan koefisien dengan \(1+0t+1t^2\), sehingga \(c_2=1\), \(c_1-2c_2=0\), dan \(c_0-c_1+c_2=1\); diperoleh \(c_1=2\) dan \(c_0=2\). Hasil akhir: \([1+t^2]_B=(2,2,1)^{\mathsf T}\). Verifikasi: \(2+2(t-1)+(t-1)^2=1+t^2\). Latihan: Tentukan koordinat \(t\) terhadap basis \(B\) yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat ditentukan dari kesamaan polinomial, bukan dari kesamaan nilai pada satu atau beberapa titik saja. Perubahan basis polinomial secara umum dibahas pada materi perubahan basis.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan konsep koordinat pada Subbab A dan rekonstruksi pada Subbab B dalam ruang polinomial. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

  <details>
  <summary><h3>D. Koordinat subruang berdimensi lebih kecil</h3></summary>

  <p><strong>Catatan:</strong> Panjang koordinat mencerminkan dimensi subruang, bukan banyak komponen ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan panjang vektor koordinat berdasarkan dimensi subruang, meskipun vektor dalam subruang memiliki lebih banyak komponen dalam ruang ambien.</p>

  <h4>Poin bahasan</h4>
  <p>Basis suatu subruang menentukan koordinat relatif yang panjangnya sama dengan banyak anggota basis tersebut. Banyak komponen vektor dalam ruang ambien tidak menentukan panjang koordinat relatif. Keanggotaan vektor dalam subruang perlu dipastikan sebelum koordinatnya ditentukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(V=\operatorname{span}\{(1,0,1),(0,1,1)\}\subseteq\mathbb{R}^3\), tetapkan basis terurut \(B=((1,0,1),(0,1,1))\). Setiap \(v\in V\) mempunyai bentuk unik \(v=a(1,0,1)+b(0,1,1)=(a,b,a+b)\), sehingga \([v]_B=(a,b)^{\mathsf T}\in\mathbb{R}^2\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah vektor sasaran dapat ditulis sebagai kombinasi linear anggota basis subruang. Kedua, tentukan koefisien kombinasi tersebut dengan mencocokkan komponen-komponennya. Ketiga, susun koefisien sebagai vektor koordinat dan substitusikan kembali untuk memeriksa semua komponen vektor asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan koordinat \(v=(2,3,5)\) relatif terhadap \(B=((1,0,1),(0,1,1))\). Langkah 1: Cari \(a,b\in\mathbb{R}\) sehingga \(a(1,0,1)+b(0,1,1)=(2,3,5)\), yang memberikan \(a=2\), \(b=3\), dan syarat \(a+b=5\). Langkah 2: Karena \(2+3=5\), syarat komponen ketiga terpenuhi dan koordinatnya ialah \((a,b)^{\mathsf T}\). Hasil akhir: \([v]_B=(2,3)^{\mathsf T}\). Verifikasi: \(2(1,0,1)+3(0,1,1)=(2,3,5)\). Latihan: Tentukan apakah \((1,2,4)\) termasuk \(V\); jika termasuk, tentukan koordinatnya terhadap \(B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks kolom basis berukuran \(3\times2\), sehingga tidak mempunyai invers dua sisi sebagai matriks persegi. Pembahasan ini terbatas pada koordinat dalam subruang yang diberikan dan tidak mencakup proyeksi ke subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas rekonstruksi pada Subbab B dengan membedakan dimensi subruang dari dimensi ruang ambien. Konsep dimensi dan basis menjelaskan mengapa koordinatnya memiliki dua komponen. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>E. Peta koordinat sebagai peta linear bijektif</h3></summary>

  <p><strong>Catatan:</strong> Pembaca dapat melihat informasi apa yang dijaga meski teori pemetaan belum seluruhnya dibangun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pemetaan koordinat relatif terhadap suatu basis merupakan pemetaan linear bijektif dengan invers yang membangun kembali vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Keunikan ekspansi terhadap basis memastikan setiap vektor mempunyai satu vektor koordinat. Penjumlahan vektor dan perkalian skalar diteruskan menjadi operasi yang sama pada koordinat. Setiap vektor koordinat dapat direkonstruksi menjadi tepat satu vektor di ruang asal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) berdimensi \(n\) atas \(\mathbb{F}\) dengan basis terurut \(B\), definisikan \(\kappa_B:V\to\mathbb{F}^n\) melalui \(\kappa_B(v)=[v]_B\). Pemetaan rekonstruksi \(\rho_B:\mathbb{F}^n\to V\) didefinisikan oleh \(\rho_B((c_1,\ldots,c_n)^{\mathsf T})=\sum_{i=1}^{n}c_i b_i\); kedua pemetaan ini saling invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan \(u\) dan \(v\) sebagai kombinasi linear anggota \(B\) dengan koefisien masing-masing. Kedua, gunakan keunikan ekspansi untuk menunjukkan bahwa \([au+bv]_B=a[u]_B+b[v]_B\) bagi \(a,b\in\mathbb{F}\). Ketiga, tunjukkan bahwa \(\rho_B(\kappa_B(v))=v\) dan \(\kappa_B(\rho_B(c))=c\), sehingga kedua pemetaan saling invers dan bijektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil \(V=\mathbb{R}^2\) dan \(B=((1,1),(1,-1))\). Langkah 1: Dari \(2(1,1)+1(1,-1)=(3,1)\), diperoleh \(\kappa_B(3,1)=(2,1)^{\mathsf T}\). Langkah 2: Rekonstruksi koordinat tersebut memberi \(\rho_B((2,1)^{\mathsf T})=2(1,1)+1(1,-1)\). Hasil akhir: \(\kappa_B(3,1)=(2,1)^{\mathsf T}\) dan \(\rho_B((2,1)^{\mathsf T})=(3,1)\). Verifikasi: \(\rho_B(\kappa_B(3,1))=(3,1)\); keunikan ekspansi pada basis juga memastikan koordinat hasil rekonstruksi kembali sama dengan \((2,1)^{\mathsf T}\). Latihan: Gunakan linearitas \(\kappa_B\) untuk menentukan \(\kappa_B((3,1)+(1,3))\) dari koordinat masing-masing vektor terhadap \(B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini membuktikan sifat peta koordinat untuk ruang berdimensi hingga yang memiliki basis. Representasi matriks pemetaan linear umum dan komposisi pemetaan dibahas pada materi transformasi linear.</p>

  <h4>Keterkaitan</h4>
  <p>Peta koordinat merangkum hasil Subbab A–D dan menyediakan contoh dasar isomorfisme antara ruang berdimensi \(n\) dan \(\mathbb{F}^n\). Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Irisan, jumlah, dan rumus dimensi</h2></summary>

<p><strong>Catatan:</strong> Menghitung hubungan subruang melalui basis sambil membedakan jumlah dari gabungan.</p>

  <details>
  <summary><h3>A. Irisan subruang melalui syarat serentak</h3></summary>

  <p><strong>Catatan:</strong> Keanggotaan serentak memberi syarat lebih ketat, bukan menggabungkan daftar pembangkit begitu saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa irisan dua subruang adalah subruang dan menentukan basisnya dari syarat keanggotaan.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu vektor berada dalam irisan apabila vektor itu memenuhi syarat keanggotaan pada kedua subruang sekaligus. Irisan dua subruang merupakan subruang karena memuat vektor nol serta tertutup terhadap penjumlahan dan perkalian skalar. Untuk menentukan basis irisan, syarat keanggotaan kedua subruang perlu diselesaikan secara serentak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang \(U,W\subseteq V\) atas medan \(\mathbb{F}\), irisan didefinisikan sebagai \(U\cap W=\{v\in V:v\in U\text{ dan }v\in W\}\). Himpunan ini memuat \(0\), dan jika \(x,y\in U\cap W\) serta \(a,b\in\mathbb{F}\), maka \(ax+by\in U\cap W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan syarat keanggotaan untuk masing-masing subruang. Berikutnya, gabungkan kedua syarat dan selesaikan persamaan yang dihasilkan untuk memperoleh semua vektor yang memenuhi keduanya. Terakhir, tuliskan vektor-vektor tersebut dengan parameter bebas, lalu pilih vektor pembangkit yang bebas linear sebagai basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di \(\mathbb{R}^3\), misalkan \(U=\operatorname{span}\{e_1,e_2\}\) dan \(W=\operatorname{span}\{e_2,e_3\}\), dengan \(e_1=(1,0,0)\), \(e_2=(0,1,0)\), dan \(e_3=(0,0,1)\). Langkah 1: Vektor dalam \(U\) berbentuk \((a,b,0)\), sedangkan vektor dalam \(W\) berbentuk \((0,c,d)\). Langkah 2: Kesamaan \((a,b,0)=(0,c,d)\) mengharuskan \(a=0\), \(d=0\), dan \(b=c\), sehingga vektor dalam irisan berbentuk \((0,b,0)\). Hasil akhir: \(U\cap W=\operatorname{span}\{(0,1,0)\}\), dengan basis \(\{e_2\}\). Verifikasi: \(e_2\) berada di \(U\) dan \(W\), sedangkan setiap vektor dalam irisan merupakan kelipatan \(e_2\). Latihan: Tentukan basis \(P\cap Q\) jika \(P=\operatorname{span}\{(1,0,0),(0,0,1)\}\) dan \(Q=\operatorname{span}\{(1,1,0),(0,0,1)\}\) di \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua subruang harus berada dalam ruang vektor dan atas medan yang sama. Metode ini membahas irisan subruang berdimensi hingga melalui syarat keanggotaan, bukan algoritma umum untuk ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Irisan trivial menjadi syarat penting untuk jumlah langsung, yang dibahas pada Bab 9A. Penentuan basis irisan juga memakai konsep basis dan dimensi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah subruang dari gabungan pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Semua arah ikut tersedia tetapi hubungan antaranggota tetap harus dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jumlah dua subruang sama dengan rentang gabungan himpunan pembangkitnya dan menentukan basis jumlah tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah subruang memuat semua vektor yang dapat ditulis sebagai penjumlahan satu vektor dari setiap subruang. Jika masing-masing subruang direntang oleh suatu himpunan, jumlahnya direntang oleh gabungan kedua himpunan itu. Gabungan pembangkit belum tentu bebas linear, sehingga unsur yang berlebihan perlu disingkirkan untuk memperoleh basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang \(U,W\subseteq V\), jumlahnya didefinisikan sebagai \(U+W=\{u+w:u\in U,\ w\in W\}\). Jika \(U=\operatorname{span}(B_U)\) dan \(W=\operatorname{span}(B_W)\), maka \(U+W=\operatorname{span}(B_U\cup B_W)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan setiap \(u\in U\) dan \(w\in W\) sebagai kombinasi linear dari pembangkit masing-masing. Berikutnya, gabungkan kedua kombinasi untuk menunjukkan bahwa \(u+w\) berada dalam rentang \(B_U\cup B_W\). Kemudian, tunjukkan bahwa setiap kombinasi linear dari \(B_U\cup B_W\) dapat dipisah menjadi satu vektor di \(U\) dan satu vektor di \(W\). Terakhir, periksa kebebasan linear gabungan pembangkit dan buang unsur yang bergantung linear jika diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di \(\mathbb{R}^3\), misalkan \(U=\operatorname{span}\{e_1,e_2\}\) dan \(W=\operatorname{span}\{e_2,e_3\}\). Langkah 1: Gabungan pembangkitnya adalah \(\{e_1,e_2,e_2,e_3\}\), sehingga \(U+W=\operatorname{span}\{e_1,e_2,e_3\}\). Langkah 2: Vektor \(e_1,e_2,e_3\) bebas linear dan merentang \(\mathbb{R}^3\). Hasil akhir: \(U+W=\mathbb{R}^3\), dengan basis \(\{e_1,e_2,e_3\}\). Verifikasi: Setiap \((x,y,z)\in\mathbb{R}^3\) dapat ditulis sebagai \((x,y,0)+(0,0,z)\), dengan suku pertama di \(U\) dan suku kedua di \(W\). Latihan: Tentukan \(P+Q\) dan satu basisnya jika \(P=\operatorname{span}\{(1,0,0)\}\) dan \(Q=\operatorname{span}\{(0,1,0)\}\) di \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Jumlah \(U+W\) adalah subruang, sedangkan gabungan himpunan \(U\cup W\) pada umumnya bukan subruang. Gabungan basis \(U\) dan \(W\) hanya langsung menjadi basis \(U+W\) jika gabungan itu bebas linear.</p>

  <h4>Keterkaitan</h4>
  <p>Penentuan jumlah memakai konsep rentang dan basis, serta berkaitan dengan penghapusan ketergantungan linear pada Bab 6B. Hubungan jumlah dengan irisan dinyatakan lebih lanjut oleh rumus dimensi pada subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>C. Irisan dari persamaan dua kombinasi</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan koefisien dan objek mencegah salah ruang ambien dalam jawaban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan basis irisan dua subruang yang diberikan oleh basis masing-masing dengan menyelesaikan persamaan antarkombinasi.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor di irisan harus dapat dinyatakan sebagai kombinasi linear dari basis kedua subruang. Menyamakan kedua bentuk tersebut menghasilkan sistem homogen pada koefisien, bukan langsung pada vektor irisan. Setiap solusi koefisien harus dipetakan kembali ke vektor asal sebelum basis irisan ditentukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kolom-kolom matriks \(A\) membentuk basis \(U\) dan kolom-kolom matriks \(B\) membentuk basis \(W\), maka \(x\in U\cap W\) tepat ketika terdapat vektor koefisien \(\alpha,\beta\) sehingga \(A\alpha=B\beta=x\). Syarat koefisiennya adalah \([A\ -B]\begin{pmatrix}\alpha\\\beta\end{pmatrix}=0\), dengan \(\alpha\) dan \(\beta\) masing-masing memiliki panjang yang sesuai dengan banyak kolom \(A\) dan \(B\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, susun matriks kolom dari basis \(U\) dan \(W\). Berikutnya, bentuk sistem homogen \(A\alpha-B\beta=0\) dan tentukan semua solusi koefisiennya. Setelah itu, petakan setiap solusi ke \(x=A\alpha\), lalu cari rentang vektor-vektor hasil pemetaan tersebut. Terakhir, singkirkan vektor nol dan ketergantungan linear untuk memperoleh basis irisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di \(\mathbb{R}^3\), misalkan \(U=\operatorname{span}\{(1,0,0),(0,1,0)\}\) dan \(W=\operatorname{span}\{(0,1,0),(0,0,1)\}\). Langkah 1: Tulis \(A\alpha=(a,b,0)\) dan \(B\beta=(c,0,d)\) dengan \(A\) dan \(B\) tersusun dari basis yang dinyatakan. Langkah 2: Persamaan \((a,b,0)=(c,0,d)\) memberikan \(a=c=0\), \(d=0\), dan \(b\) bebas; vektor hasil pemetaannya adalah \((0,b,0)\). Hasil akhir: \(U\cap W=\operatorname{span}\{(0,1,0)\}\), dengan basis \(\{(0,1,0)\}\). Verifikasi: Vektor \((0,1,0)\) merupakan anggota kedua subruang, dan persamaan koefisien menunjukkan bahwa setiap vektor irisan adalah kelipatannya. Latihan: Gunakan persamaan dua kombinasi untuk menentukan basis irisan \(\operatorname{span}\{(1,0,1),(0,1,0)\}\) dan \(\operatorname{span}\{(1,1,1),(0,0,1)\}\) di \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Basis ruang solusi koefisien tidak otomatis menjadi basis irisan karena solusi tersebut harus dipetakan melalui \(A\alpha\). Metode ini menggunakan penyelesaian sistem linear dan tidak membahas algoritma khusus untuk ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Metode ini menghubungkan representasi basis dengan penyelesaian sistem homogen, yang menjadi dasar pembahasan ruang nol pada bab lanjutan. Hasilnya juga dapat diperiksa menggunakan rumus dimensi pada subbab D. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2.</p>

  </details>

  <details>
  <summary><h3>D. Pembuktian rumus dimensi jumlah</h3></summary>

  <p><strong>Catatan:</strong> Perhitungan ukuran mengikuti konstruksi basis yang nyata agar pengurangan irisan bermakna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menggunakan rumus \(\dim(U+W)=\dim U+\dim W-\dim(U\cap W)\) untuk subruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Basis irisan dapat diperluas menjadi basis masing-masing subruang. Dengan menggabungkan basis irisan satu kali dan unsur tambahan dari kedua basis, diperoleh basis untuk jumlah subruang. Pengurangan \(\dim(U\cap W)\) mencegah unsur irisan dihitung dua kali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(U,W\) adalah subruang berdimensi hingga dari ruang vektor \(V\) atas medan \(\mathbb{F}\). Dimensi \(\dim U\) adalah banyaknya vektor dalam suatu basis \(U\), dan rumus dimensi jumlah menyatakan \(\dim(U+W)=\dim U+\dim W-\dim(U\cap W)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih basis \(\{z_1,\ldots,z_r\}\) untuk \(U\cap W\). Berikutnya, perluas basis tersebut menjadi basis \(U\), yaitu dengan menambahkan vektor \(u_1,\ldots,u_p\), dan menjadi basis \(W\), yaitu dengan menambahkan vektor \(w_1,\ldots,w_q\). Gabungkan daftar \(\{z_1,\ldots,z_r,u_1,\ldots,u_p,w_1,\ldots,w_q\}\). Tunjukkan bahwa daftar itu merentang \(U+W\) dan bebas linear; banyak vektornya \(r+p+q\), sedangkan \(\dim U=r+p\) dan \(\dim W=r+q\), sehingga rumus diperoleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(U=\operatorname{span}\{e_1,e_2\}\) dan \(W=\operatorname{span}\{e_2,e_3\}\) di \(\mathbb{R}^3\), berlaku \(\dim U=2\), \(\dim W=2\), dan \(\dim(U\cap W)=1\). Langkah 1: Dari subbab A, \(U\cap W=\operatorname{span}\{e_2\}\), sedangkan dari subbab B, \(U+W=\mathbb{R}^3\). Langkah 2: Substitusikan dimensi yang diketahui ke dalam rumus, sehingga \(\dim(U+W)=2+2-1=3\). Hasil akhir: \(\dim(U+W)=3\), sesuai dengan \(\dim\mathbb{R}^3=3\). Verifikasi: \(\{e_1,e_2,e_3\}\) merupakan basis \(U+W\) yang dibentuk dengan menghitung \(e_2\), unsur bersama, hanya satu kali. Latihan: Jika \(\dim U=4\), \(\dim W=3\), dan \(\dim(U\cap W)=2\), tentukan \(\dim(U+W)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk dua subruang berdimensi hingga yang berada dalam ruang vektor dan medan yang sama. Rumus tersebut tidak menyatakan bahwa \(U\cup W\) merupakan subruang atau bahwa \(\dim(U\cup W)\) terdefinisi.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini mendasari batas dimensi irisan pada subbab E dan menjadi dasar untuk memahami jumlah langsung pada Bab 9A. Bukti konstruktifnya menggunakan perluasan basis dan konsep dimensi. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

  </details>

  <details>
  <summary><h3>E. Perpotongan besar yang dipaksa dimensi</h3></summary>

  <p><strong>Catatan:</strong> Teori dapat memastikan keberadaan sebelum menghitung vektor irisan tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas bawah dimensi irisan untuk menyimpulkan bahwa dua subruang harus memiliki vektor bersama yang tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah dua subruang merupakan subruang dari ruang ambien, sehingga dimensinya tidak melebihi dimensi ruang ambien. Menggabungkan batas ini dengan rumus dimensi jumlah menghasilkan batas bawah untuk dimensi irisan. Jika batas bawah itu positif, irisan pasti memuat vektor tak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(U,W\subseteq V\) dan \(\dim V=n<\infty\), maka \(\dim(U+W)\leq n\). Karena \(\dim(U+W)=\dim U+\dim W-\dim(U\cap W)\), diperoleh \(\dim(U\cap W)\geq\dim U+\dim W-n\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, catat dimensi ruang ambien dan kedua subruang. Berikutnya, gunakan \(\dim(U+W)\leq\dim V\) bersama rumus dimensi jumlah. Setelah itu, susun ulang pertidaksamaan untuk memperoleh batas bawah dimensi irisan. Jika batas bawahnya paling sedikit satu, simpulkan bahwa irisan memuat vektor tak nol; jangan menyatakan nilai dimensi tepat tanpa informasi tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(U,W\subseteq\mathbb{R}^5\) dan \(\dim U=\dim W=3\). Langkah 1: Karena \(U+W\subseteq\mathbb{R}^5\), berlaku \(\dim(U+W)\leq5\). Langkah 2: Rumus dimensi jumlah memberikan \(6-\dim(U\cap W)\leq5\), sehingga \(\dim(U\cap W)\geq1\). Hasil akhir: \(U\cap W\) memuat setidaknya satu vektor tak nol. Verifikasi: Jika irisan hanya memuat vektor nol, dimensinya nol, yang bertentangan dengan batas bawah satu. Latihan: Tentukan batas bawah \(\dim(U\cap W)\) jika \(U,W\subseteq\mathbb{R}^7\), \(\dim U=5\), dan \(\dim W=4\).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah dimensi tidak selalu merupakan nilai tepat dan tidak menentukan basis irisan. Kesimpulan keberadaan vektor tak nol hanya berlaku jika batas bawah yang diperoleh positif.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan rumus dimensi jumlah pada subbab D dan konsep batas dimensi ruang ambien. Hasilnya dapat digunakan untuk menguji kemungkinan irisan trivial sebelum mencari basis secara langsung. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

  </details>

  <details>
  <summary><h3>F. Jumlah yang tidak langsung dan banyak dekomposisi</h3></summary>

  <p><strong>Catatan:</strong> Arah yang tersedia pada dua sisi dapat dipindahkan tanpa mengubah hasil total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa representasi suatu vektor sebagai jumlah unsur \(U\) dan \(W\) tidak tunggal ketika irisan kedua subruang memuat vektor tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>Jika \(h\in U\cap W\), maka \(h\) dapat dipindahkan dari satu komponen ke komponen lain tanpa mengubah jumlahnya. Karena itu, setiap pilihan \(h\) dalam irisan menghasilkan pasangan komponen yang mungkin berbeda untuk vektor jumlah yang sama. Ketunggalan dekomposisi berlaku tepat ketika irisan kedua subruang hanya memuat vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(u\in U\), \(w\in W\), dan \(h\in U\cap W\), berlaku \(u+w=(u+h)+(w-h)\), sebab \(u+h\in U\) dan \(w-h\in W\). Jumlah \(U+W\) disebut jumlah langsung dan ditulis \(U\oplus W\) jika \(U\cap W=\{0\}\); dalam keadaan itu, dekomposisi setiap vektor dalam \(U+W\) sebagai \(u+w\) tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah \(U\cap W\) memuat suatu vektor \(h\neq0\). Jika memuat, pilih \(u\in U\) dan \(w\in W\), lalu bentuk pasangan \((u+h,w-h)\) dan bandingkan dengan \((u,w)\). Pastikan bahwa kedua pasangan menghasilkan jumlah yang sama dan bahwa masing-masing komponennya tetap berada dalam subruang yang sesuai. Jika irisan hanya memuat vektor nol, gunakan kesamaan dua dekomposisi untuk menunjukkan bahwa komponen-komponennya harus sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(U=\operatorname{span}\{e_1,e_2\}\) dan \(W=\operatorname{span}\{e_2,e_3\}\) di \(\mathbb{R}^3\), ambil \(h=e_2\in U\cap W\). Langkah 1: Vektor \(e_2\) memiliki dekomposisi \(e_2=e_2+0\), dengan suku pertama di \(U\) dan suku kedua di \(W\). Langkah 2: Dengan \(u=0\), \(w=e_2\), dan \(h=e_2\), rumus pemindahan memberikan \(e_2=(0+e_2)+(e_2-e_2)=e_2+0\); pasangan komponen yang berbeda juga terlihat langsung pada \(e_2=e_2+0=0+e_2\). Hasil akhir: \(e_2\) memiliki sekurang-kurangnya dua dekomposisi berbeda sebagai jumlah unsur \(U\) dan \(W\). Verifikasi: Kedua komponen pada setiap dekomposisi berada di subruang yang sesuai, dan masing-masing jumlahnya adalah \(e_2\). Latihan: Tunjukkan bahwa dekomposisi suatu vektor dalam \(U+W\) tunggal jika \(U\cap W=\{0\}\).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketidakunikan yang dibahas adalah ketidakunikan pasangan komponen, bukan ketidakjelasan vektor hasil penjumlahan. Sifat ini membahas dua subruang; perluasan ke lebih dari dua subruang memerlukan syarat tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ketunggalan ini menjadi dasar pengertian jumlah langsung pada Bab 9A dan dapat diperiksa melalui dimensi irisan. Hubungannya dengan rumus dimensi jumlah tampak ketika \(\dim(U\cap W)=0\). Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Jumlah langsung dan pelengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan dekomposisi unik, perluasan basis, dan proyeksi aljabar tanpa mengasumsikan ortogonalitas.</p>

  <details>
  <summary><h3>A. Definisi jumlah langsung internal</h3></summary>

  <p><strong>Catatan:</strong> Kedua syarat memastikan eksistensi dan keunikan dekomposisi secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah subruang U dan W memenuhi V=U⊕W dengan memeriksa jumlah dan irisan keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah subruang U dan W, yang ditulis U+W, terdiri atas semua vektor berbentuk u+w dengan u∈U dan w∈W. Jumlah tersebut sama dengan V apabila setiap v∈V dapat dinyatakan dalam bentuk itu. Jumlahnya disebut langsung apabila irisan U∩W hanya memuat vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang vektor atas medan 𝔽 dan U,W⊆V adalah subruang. Jumlah langsung internal ditulis V=U⊕W apabila V=U+W dan U∩W={0}; ekuivalen dengan menyatakan bahwa setiap v∈V memiliki tepat satu representasi v=u+w, dengan u∈U dan w∈W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, buktikan bahwa setiap v∈V dapat ditulis sebagai u+w dengan u∈U dan w∈W, sehingga U+W=V. Kedua, tentukan U∩W dan buktikan bahwa irisan itu sama dengan {0}. Jika kedua syarat terpenuhi, simpulkan bahwa V=U⊕W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil U=span{(1,0,0),(0,1,0)} dan W=span{(0,0,1)} di ℝ³. Langkah 1: Setiap (a,b,c)∈ℝ³ dapat ditulis sebagai (a,b,0)+(0,0,c), sehingga U+W=ℝ³. Langkah 2: Vektor yang sekaligus berada di U dan W harus berbentuk (a,b,0)=(0,0,c), sehingga a=b=c=0 dan U∩W={0}. Hasil akhir: ℝ³=U⊕W. Verifikasi: Representasi (a,b,c)=(a,b,0)+(0,0,c) tunggal karena kedua subruang beririsan hanya di vektor nol. Latihan: Tentukan apakah ℝ²=span{(1,0)}+span{(1,1)} merupakan jumlah langsung dan buktikan jawabanmu.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas jumlah langsung internal untuk dua subruang dan tidak mengembangkan teori jumlah langsung untuk keluarga subruang yang lebih umum. Syarat irisan nol saja tidak cukup apabila jumlah subruang belum mencakup seluruh V.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menggunakan konsep subruang dan dimensi serta menjadi dasar bagi konstruksi proyeksi aljabar pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Ekuivalensi irisan nol dan dekomposisi unik</h3></summary>

  <p><strong>Catatan:</strong> Bukti dua arah memperlihatkan tepat bagaimana syarat irisan nol menghapus pilihan komponen yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap vektor dalam U+W memiliki dekomposisi unik tepat ketika U∩W={0}.</p>

  <h4>Poin bahasan</h4>
  <p>Jika suatu vektor memiliki dua dekomposisi, selisih komponen dari kedua dekomposisi berada sekaligus di U dan W. Sebaliknya, setiap vektor taknol di U∩W menghasilkan dua dekomposisi berbeda bagi suatu vektor di U+W. Karena itu, keunikan dekomposisi pada U+W ekuivalen dengan irisan nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang U,W⊆V, dekomposisi v∈U+W adalah penulisan v=u+w dengan u∈U dan w∈W. Dekomposisi tersebut unik apabila dari u+w=u′+w′, dengan u,u′∈U dan w,w′∈W, selalu diperoleh u=u′ dan w=w′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan arah pertama, andaikan U∩W={0} dan samakan dua dekomposisi u+w=u′+w′. Susun ulang persamaan menjadi u−u′=w′−w; ruas kiri berada di U dan ruas kanan berada di W, sehingga kedua ruas berada di U∩W dan harus sama dengan nol. Untuk arah sebaliknya, andaikan dekomposisi setiap v∈U+W unik; jika h∈U∩W, maka h+0=0+h merupakan dua dekomposisi bagi h, sehingga keunikan memaksa h=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil U=span{(1,0)} dan W=span{(0,1)} di ℝ². Langkah 1: Persamaan (3,2)=(3,0)+(0,2) menunjukkan bahwa (3,2)∈U+W. Langkah 2: Jika (3,2)=(a,0)+(0,b), penyamaan koordinat menghasilkan a=3 dan b=2. Hasil akhir: Dekomposisi (3,2)=(3,0)+(0,2) unik. Verifikasi: U∩W={(0,0)}, sesuai dengan kriteria keunikan. Latihan: Buktikan bahwa untuk U=span{(1,0)} dan W=span{(1,1)} di ℝ², dekomposisi setiap v∈U+W unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini menjamin keunikan hanya bagi vektor di U+W. Agar setiap vektor di V memiliki dekomposisi, masih diperlukan syarat U+W=V.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjelaskan syarat keunikan dalam definisi jumlah langsung pada Subbab A dan mendukung pembuktian sifat proyeksi pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>C. Pelengkap ada tetapi tidak unik</h3></summary>

  <p><strong>Catatan:</strong> Pilihan vektor tambahan yang berbeda dapat menghasilkan pelengkap yang berbeda bagi subruang yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun pelengkap suatu subruang di ruang berdimensi hingga dengan memperluas basisnya.</p>

  <h4>Poin bahasan</h4>
  <p>Basis suatu subruang dapat diperluas menjadi basis bagi ruang berdimensi hingga yang memuatnya. Vektor-vektor tambahan dalam basis tersebut merentang sebuah pelengkap. Pelengkap umumnya tidak unik karena perluasan basis dapat dilakukan dengan pilihan vektor tambahan yang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika U⊆V adalah subruang, subruang W⊆V disebut pelengkap aljabar U apabila V=U⊕W. Dalam ruang berdimensi hingga, jika {u₁,…,uₖ} adalah basis U dan {u₁,…,uₖ,w₁,…,wₘ} adalah basis V, maka W=span{w₁,…,wₘ} merupakan pelengkap U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih basis {u₁,…,uₖ} bagi U. Perluas basis itu menjadi basis {u₁,…,uₖ,w₁,…,wₘ} bagi V, lalu definisikan W=span{w₁,…,wₘ}. Karena gabungan kedua kelompok merupakan basis V, gabungan itu merentang V dan bebas linear; akibatnya U+W=V dan U∩W={0}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil U=span{(1,0)} di ℝ². Langkah 1: Vektor (0,1) melengkapi basis {(1,0)} menjadi basis {(1,0),(0,1)}, sehingga W₁=span{(0,1)} merupakan pelengkap U. Langkah 2: Vektor (1,1) juga melengkapi basis tersebut menjadi basis {(1,0),(1,1)}, sehingga W₂=span{(1,1)} merupakan pelengkap U. Hasil akhir: U memiliki sekurang-kurangnya dua pelengkap yang berbeda, yaitu W₁ dan W₂. Verifikasi: Kedua pasangan vektor pembentuk basis memiliki determinan masing-masing 1 dan 1, sehingga keduanya bebas linear dan merentang ℝ². Latihan: Tunjukkan bahwa span{(1,0)} merupakan pelengkap bagi span{(0,1)} di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi ini berlaku untuk ruang berdimensi hingga dan tidak menyatakan bahwa pelengkap yang diperoleh ortogonal. Pelengkap ortogonal memerlukan hasil kali dalam dan dibahas pada bab tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan basis menghubungkan konsep dimensi dengan jumlah langsung pada Subbab A dan menyediakan pilihan pelengkap bagi proyeksi pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi simetris dan antisimetris</h3></summary>

  <p><strong>Catatan:</strong> Rumus pemisahan matriks simetris dan antisimetris dapat dipahami sebagai dekomposisi jumlah langsung yang unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa M₂₂(ℝ)=Sym₂⊕Skew₂ dan menghitung komponen simetris serta antisimetris suatu matriks.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks simetris memenuhi Sᵀ=S, sedangkan matriks antisimetris memenuhi Kᵀ=−K. Setiap A∈M₂₂(ℝ) dapat ditulis sebagai jumlah komponen simetris dan antisimetris. Irisan kedua subruang hanya memuat matriks nol, sehingga dekomposisinya unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M₂₂(ℝ) adalah ruang matriks berukuran 2×2 dengan entri real. Definisikan Sym₂={S∈M₂₂(ℝ):Sᵀ=S} dan Skew₂={K∈M₂₂(ℝ):Kᵀ=−K}. Untuk setiap A∈M₂₂(ℝ), berlaku A=(A+Aᵀ)/2+(A−Aᵀ)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S=(A+Aᵀ)/2 dan K=(A−Aᵀ)/2. Periksa bahwa Sᵀ=S, Kᵀ=−K, dan A=S+K. Jika suatu matriks X berada di Sym₂∩Skew₂, maka Xᵀ=X dan Xᵀ=−X; karena medan ℝ memiliki karakteristik bukan dua, diperoleh 2X=0 dan X=0. Dengan demikian, jumlah kedua subruang adalah langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A=[[2,4],[0,−1]]∈M₂₂(ℝ). Langkah 1: Aᵀ=[[2,0],[4,−1]], sehingga S=(A+Aᵀ)/2=[[2,2],[2,−1]]. Langkah 2: K=(A−Aᵀ)/2=[[0,2],[−2,0]]. Hasil akhir: A=S+K dengan S∈Sym₂ dan K∈Skew₂. Verifikasi: S+K=[[2,4],[0,−1]]=A, Sᵀ=S, dan Kᵀ=−K. Latihan: Untuk B=[[1,−2],[6,3]], hitung komponen simetris dan antisimetrisnya, lalu verifikasi bahwa jumlahnya B.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada M₂₂(ℝ), yang memungkinkan pembagian dengan 2 dan memastikan bahwa irisan kedua subruang hanya berisi matriks nol. Kasus medan berkarakteristik dua tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Dekomposisi ini menggunakan transpose dan operasi matriks serta merupakan contoh jumlah langsung yang dapat dipakai untuk membangun proyeksi aljabar. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Proyeksi aljabar sepanjang pelengkap</h3></summary>

  <p><strong>Catatan:</strong> Suatu pemetaan dapat menjadi proyeksi dalam pengertian aljabar tanpa menggunakan konsep panjang atau sudut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan proyeksi pada U sepanjang W ketika V=U⊕W serta menentukan citra, kernel, dan sifat idempoten pemetaan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi unik v=u+w menentukan pemetaan yang mengambil komponen U dari setiap v∈V. Pemetaan itu linear, memiliki citra U dan kernel W, serta bersifat idempoten. Proyeksi tersebut tidak harus ortogonal karena tidak bergantung pada panjang maupun sudut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V=U⊕W. Proyeksi pada U sepanjang W adalah pemetaan p_U:V→V yang didefinisikan oleh p_U(u+w)=u untuk u∈U dan w∈W. Pemetaan ini memenuhi p_U²=p_U, im(p_U)=U, dan ker(p_U)=W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap v∈V, gunakan dekomposisi unik v=u+w dan tetapkan p_U(v)=u. Untuk membuktikan linearitas, tulis v₁=u₁+w₁ dan v₂=u₂+w₂, lalu gunakan keunikan dekomposisi untuk memperoleh p_U(av₁+bv₂)=a u₁+b u₂ bagi a,b∈𝔽. Selanjutnya, tentukan citra dari keluaran yang selalu berada di U dan dari p_U(u)=u untuk u∈U, lalu tentukan kernel dengan menyelesaikan p_U(u+w)=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², ambil U=span{(1,0)} dan W=span{(1,1)}. Langkah 1: Tulis (x,y)=(x−y,0)+(y,y), dengan (x−y,0)∈U dan (y,y)∈W. Langkah 2: Berdasarkan dekomposisi tersebut, p_U(x,y)=(x−y,0). Hasil akhir: im(p_U)=U dan ker(p_U)=W. Verifikasi: p_U(p_U(x,y))=p_U(x−y,0)=(x−y,0)=p_U(x,y), sehingga p_U²=p_U. Latihan: Untuk U=span{(1,0)} dan W=span{(0,1)} di ℝ², tentukan rumus p_U(x,y), citra, dan kernelnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi yang dibahas adalah proyeksi aljabar sepanjang pelengkap dan tidak harus ortogonal atau memiliki matriks simetris. Proyeksi ortogonal memerlukan struktur hasil kali dalam dan dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menggunakan keunikan dekomposisi pada Subbab B dan pelengkap pada Subbab C, serta menghubungkan jumlah langsung dengan pemetaan linear. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Transformasi linear dan ruang peta</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan pelestarian operasi dan membangun peta melalui basis sebelum merepresentasikannya dengan matriks.</p>

  <details>
  <summary><h3>A. Definisi linearitas dua skalar</h3></summary>

  <p><strong>Catatan:</strong> Peta dipandang sebagai aturan pada objek, bukan hanya matriks yang sudah tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu peta mempertahankan kombinasi linear dengan memeriksa definisi untuk semua vektor dan skalar yang relevan.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas menghubungkan operasi pada ruang asal dengan operasi pada ruang tujuan. Ruang asal dan ruang tujuan harus merupakan ruang vektor atas medan yang sama. Syarat linearitas berlaku untuk setiap pilihan vektor dan skalar, bukan hanya untuk beberapa contoh tertentu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(V\) dan \(W\) ruang vektor atas medan \(\mathbb{F}\). Peta \(T:V\to W\) disebut linear jika \(T(au+bv)=aT(u)+bT(v)\) untuk setiap \(u,v\in V\) dan setiap \(a,b\in\mathbb{F}\). Syarat ini setara dengan mempertahankan penjumlahan dan perkalian skalar secara terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan ruang asal, ruang tujuan, dan medan skalarnya. Berikutnya, ambil vektor umum \(u,v\) dan skalar umum \(a,b\), lalu hitung \(T(au+bv)\) menggunakan rumus peta. Setelah itu, sederhanakan hasilnya dan bandingkan dengan \(aT(u)+bT(v)\). Kesamaan untuk pilihan umum tersebut membuktikan linearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(T:\mathbb{R}^3\to\mathbb{R}^2\) dengan \(T(x,y,z)=(x+y,y+z)\). Langkah 1: Ambil \(u=(u_1,u_2,u_3)\), \(v=(v_1,v_2,v_3)\), dan \(a,b\in\mathbb{R}\). Maka \(T(au+bv)=(a(u_1+u_2)+b(v_1+v_2),a(u_2+u_3)+b(v_2+v_3))\). Langkah 2: Hasil tersebut sama dengan \(aT(u)+bT(v)\), sebab \(T(u)=(u_1+u_2,u_2+u_3)\) dan \(T(v)=(v_1+v_2,v_2+v_3)\). Hasil akhir: \(T\) linear. Verifikasi: \(T(1,2,3)=(3,5)\), sesuai dengan rumus yang diberikan. Latihan: Buktikan bahwa \(S:\mathbb{R}^2\to\mathbb{R}^2\), \(S(x,y)=(2x-y,x+3y)\), linear dengan menggunakan vektor dan skalar umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dan pembuktian langsung linearitas. Pengujian pada sejumlah berhingga pasangan vektor tidak membuktikan linearitas pada seluruh ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar pembahasan kernel dan jangkauan pada subbab lanjutan. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>B. Nol dipertahankan tetapi tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Contoh sengaja memenuhi uji nol agar pembaca memeriksa syarat penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa \(T(0)=0\) merupakan syarat perlu bagi linearitas, tetapi bukan syarat yang cukup.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap peta linear harus mengirim vektor nol ke vektor nol. Sebaliknya, suatu peta yang memenuhi syarat tersebut belum tentu mempertahankan penjumlahan atau perkalian skalar. Untuk membuktikan bahwa peta tidak linear, cukup ditemukan satu kegagalan terhadap syarat linearitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(T:V\to W\) linear, maka \(T(0_V)=0_W\), dengan \(0_V\) dan \(0_W\) masing-masing vektor nol pada \(V\) dan \(W\). Kesimpulan ini diperoleh dari \(T(0_V)=T(0_V+0_V)=T(0_V)+T(0_V)\), lalu mengurangi \(T(0_V)\) pada kedua ruas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah \(T(0_V)=0_W\); jika tidak, peta tersebut langsung bukan linear. Jika syarat itu terpenuhi, periksa pula pelestarian penjumlahan atau perkalian skalar. Temukan satu pasangan yang gagal memenuhi salah satu sifat tersebut untuk memperoleh bukti bahwa peta tidak linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(f:\mathbb{R}\to\mathbb{R}\) dengan \(f(x)=x^2\). Langkah 1: \(f(0)=0^2=0\), sehingga peta ini memenuhi syarat perlu pada vektor nol. Langkah 2: Untuk \(x=y=1\), diperoleh \(f(1+1)=f(2)=4\), sedangkan \(f(1)+f(1)=1+1=2\). Hasil akhir: \(f\) tidak linear karena \(4\ne2\). Verifikasi: Kegagalan pelestarian penjumlahan sudah cukup untuk menolak linearitas. Latihan: Tunjukkan bahwa \(g:\mathbb{R}\to\mathbb{R}\), \(g(x)=|x|\), memenuhi \(g(0)=0\), tetapi tidak linear dengan memeriksa \(g(1)+g(-1)\) dan \(g(1+(-1))\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan syarat perlu dan contoh tandingan untuk menilai linearitas. Peta afin dan klasifikasi peta nonlinear tidak dibahas secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian ini melengkapi definisi linearitas pada Subbab A dan menjadi langkah awal sebelum menyelidiki kernel. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi dan pengambilan koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Linearitas dapat muncul tanpa mengoperasikan turunan atau integral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa evaluasi polinomial pada titik tetap dan pengambilan koefisien tertentu merupakan peta linear.</p>

  <h4>Poin bahasan</h4>
  <p>Polinomial dapat diperlakukan sebagai vektor dengan penjumlahan dan perkalian skalar yang didefinisikan menurut koefisiennya. Evaluasi pada titik tetap mengubah polinomial menjadi skalar. Pengambilan koefisien juga menghasilkan skalar dan mempertahankan kombinasi linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(P_2(\mathbb{R})\) adalah ruang polinomial real berderajat paling tinggi dua. Untuk \(p(t)=a+bt+ct^2\), definisikan \(\operatorname{ev}_1(p)=p(1)=a+b+c\) dan \(\operatorname{coeff}_2(p)=c\). Kedua peta tersebut memiliki kodomain \(\mathbb{R}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan polinomial umum \(p\) dan \(q\), serta skalar \(\alpha,\beta\in\mathbb{R}\). Berikutnya, bentuk polinomial \(\alpha p+\beta q\). Untuk evaluasi, substitusikan titik tetap ke polinomial tersebut; untuk pengambilan koefisien, samakan koefisien suku yang bersesuaian. Tunjukkan bahwa hasilnya sama dengan \(\alpha\) kali hasil pada \(p\) ditambah \(\beta\) kali hasil pada \(q\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil \(p(t)=1+2t+3t^2\), \(q(t)=2-t+t^2\), dan \(\alpha=2,\beta=-1\). Langkah 1: \(2p-q=2(1+2t+3t^2)-(2-t+t^2)=5t+5t^2\). Langkah 2: \(\operatorname{ev}_1(2p-q)=5+5=10\), sedangkan \(2\operatorname{ev}_1(p)-\operatorname{ev}_1(q)=2(6)-2=10\); selain itu, \(\operatorname{coeff}_2(2p-q)=5=2(3)-1\). Hasil akhir: Kedua peta memberikan hasil yang mempertahankan kombinasi linear pada perhitungan ini. Verifikasi: Untuk polinomial umum, evaluasi memenuhi \((\alpha p+\beta q)(1)=\alpha p(1)+\beta q(1)\), dan koefisien \(t^2\) pada \(\alpha p+\beta q\) adalah \(\alpha\operatorname{coeff}_2(p)+\beta\operatorname{coeff}_2(q)\). Latihan: Buktikan bahwa \(\operatorname{ev}_{-1}:P_2(\mathbb{R})\to\mathbb{R}\), dengan \(\operatorname{ev}_{-1}(p)=p(-1)\), linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi pada titik tetap dan pengambilan satu koefisien dalam ruang polinomial berderajat paling tinggi dua. Turunan, integral, dan persoalan analisis fungsi tidak termasuk dalam cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan definisi linearitas pada ruang vektor yang unsur-unsurnya polinomial. Peta bernilai skalar tersebut juga berkaitan dengan konsep ruang dual yang dibahas lebih lanjut. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.2 dan §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A.</p>

  </details>

  <details>
  <summary><h3>D. Peta ditentukan nilai pada basis</h3></summary>

  <p><strong>Catatan:</strong> Kebebasan basis adalah alasan semua pilihan citra diizinkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun satu-satunya peta linear dari ruang berdimensi hingga yang memiliki nilai tertentu pada setiap vektor basis.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap vektor dalam ruang berdimensi hingga memiliki ekspansi yang unik terhadap suatu basis. Nilai peta linear pada vektor basis menentukan nilai peta pada seluruh vektor. Citra vektor-vektor basis dapat dipilih bebas di ruang tujuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(B=(b_1,\ldots,b_n)\) basis \(V\), dan pilih \(w_1,\ldots,w_n\in W\). Terdapat tepat satu peta linear \(T:V\to W\) yang memenuhi \(T(b_i)=w_i\) untuk setiap \(i\), dengan aturan \(T(\sum_{i=1}^{n}c_i b_i)=\sum_{i=1}^{n}c_iw_i\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan setiap \(v\in V\) dalam ekspansi unik \(v=\sum_i c_i b_i\). Berikutnya, definisikan \(T(v)=\sum_i c_iw_i\). Keunikan koefisien \(c_i\) memastikan bahwa aturan tersebut terdefinisi dengan baik. Periksa bahwa aturan mempertahankan kombinasi linear, lalu gunakan ekspansi basis untuk membuktikan bahwa setiap peta linear dengan nilai basis yang ditentukan harus mengikuti aturan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(\mathbb{R}^2\), ambil basis \(b_1=(1,1)\), \(b_2=(1,-1)\), dan tetapkan \(T(b_1)=(2,0)\), \(T(b_2)=(0,3)\). Langkah 1: Cari \(c_1,c_2\) sehingga \(c_1b_1+c_2b_2=(3,1)\). Persamaan \(c_1+c_2=3\) dan \(c_1-c_2=1\) memberikan \(c_1=2\), \(c_2=1\). Langkah 2: Gunakan linearitas untuk memperoleh \(T(3,1)=2T(b_1)+T(b_2)=2(2,0)+(0,3)=(4,3)\). Hasil akhir: \(T(3,1)=(4,3)\). Verifikasi: \(2(1,1)+(1,-1)=(3,1)\), sehingga citra yang dihitung sesuai dengan ekspansi basis. Latihan: Dengan nilai basis yang sama, hitung \(T(1,3)\) menggunakan ekspansi terhadap \(b_1,b_2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini menggunakan basis ruang asal yang berdimensi hingga. Jika nilai hanya diberikan pada himpunan pembangkit yang bergantung linear, nilai-nilai tersebut harus memenuhi semua relasi ketergantungan agar peta dapat terdefinisi.</p>

  <h4>Keterkaitan</h4>
  <p>Penentuan peta melalui basis menjadi dasar representasi peta linear dengan matriks pada bab berikutnya. Gagasan ini juga mendasari perbandingan antara ruang berdimensi hingga melalui peta linear. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6 dan §2.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.B dan §3.C.</p>

  </details>

  <details>
  <summary><h3>E. Ruang L(V,W) dengan operasi titik demi titik</h3></summary>

  <p><strong>Catatan:</strong> Ruang baru beranggotakan fungsi, sehingga nolnya adalah peta nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa semua peta linear dari \(V\) ke \(W\) membentuk ruang vektor dengan operasi yang dilakukan pada setiap masukan.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan dua peta didefinisikan dengan menjumlahkan keluarannya pada setiap vektor. Perkalian skalar pada peta juga dilakukan pada keluarannya. Operasi ini menghasilkan ruang peta linear jika \(V\) dan \(W\) merupakan ruang vektor atas medan yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V,W\) atas \(\mathbb{F}\), \(L(V,W)\) menyatakan himpunan semua peta linear dari \(V\) ke \(W\). Operasinya didefinisikan oleh \((S+T)(v)=S(v)+T(v)\) dan \((aT)(v)=aT(v)\), untuk \(S,T\in L(V,W)\), \(a\in\mathbb{F}\), dan \(v\in V\). Peta nol \(0\) memenuhi \(0(v)=0_W\) untuk setiap \(v\in V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, verifikasi bahwa jumlah dua peta linear mempertahankan kombinasi linear. Berikutnya, verifikasi hal yang sama untuk kelipatan skalar suatu peta linear. Peta nol termasuk dalam himpunan tersebut, dan peta \(T\) memiliki lawan \(-T\), yang didefinisikan oleh \((-T)(v)=-T(v)\). Aksioma ruang vektor lainnya diwarisi dari operasi pada \(W\) karena semua operasi dilakukan titik demi titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(L(\mathbb{R}^2,\mathbb{R}^2)\), definisikan \(S(x,y)=(x,0)\) dan \(T(x,y)=(0,y)\). Langkah 1: Kedua peta linear karena setiap koordinat keluarannya merupakan kombinasi linear koordinat masukan. Langkah 2: Untuk setiap \((x,y)\), \((S+T)(x,y)=(x,0)+(0,y)=(x,y)\). Hasil akhir: \(S+T=I\), dengan \(I(x,y)=(x,y)\). Verifikasi: Pada \((2,-1)\), \(S(2,-1)=(2,0)\), \(T(2,-1)=(0,-1)\), dan jumlahnya \((2,-1)=I(2,-1)\). Latihan: Tentukan \((2S-T)(x,y)\) dan hitung nilainya pada \((1,3)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur ruang vektor pada himpunan peta linear. Komposisi peta merupakan operasi yang berbeda dari penjumlahan titik demi titik dan tidak selalu menjadi operasi internal pada \(L(V,W)\).</p>

  <h4>Keterkaitan</h4>
  <p>Jika \(V\) dan \(W\) berdimensi hingga, dimensi ruang peta dapat ditentukan dari basis kedua ruang tersebut. Kasus \(W=\mathbb{F}\) menghasilkan ruang peta bernilai skalar yang berkaitan dengan ruang dual. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.2 dan §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A.</p>

  </details>

  <details>
  <summary><h3>F. Linear atas ℝ tetapi tidak atas ℂ</h3></summary>

  <p><strong>Catatan:</strong> Mempertahankan penjumlahan saja tidak mengunci jenis linearitas yang dimaksud.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa suatu peta dapat linear sebagai peta ruang vektor real, tetapi tidak linear sebagai peta ruang vektor kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi linearitas bergantung pada medan skalar yang digunakan. Peta konjugasi kompleks mempertahankan penjumlahan dan perkalian dengan skalar real. Peta tersebut tidak mempertahankan perkalian dengan semua skalar kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada \(\mathbb{C}\), definisikan \(K:\mathbb{C}\to\mathbb{C}\) dengan \(K(z)=\overline{z}\), yaitu konjugat kompleks dari \(z\). Linearitas atas \(\mathbb{R}\) mensyaratkan \(K(az+bw)=aK(z)+bK(w)\) untuk \(a,b\in\mathbb{R}\); linearitas atas \(\mathbb{C}\) mensyaratkan identitas yang sama untuk \(a,b\in\mathbb{C}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan sifat konjugat \(\overline{z+w}=\overline{z}+\overline{w}\) untuk memeriksa pelestarian penjumlahan. Berikutnya, untuk \(a\in\mathbb{R}\), gunakan \(\overline{az}=a\overline{z}\) untuk memeriksa linearitas real. Terakhir, uji skalar kompleks \(i\); jika \(K(iz)\ne iK(z)\) untuk suatu \(z\), maka \(K\) bukan linear atas \(\mathbb{C}\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan \(K(z)=\overline{z}\) pada \(\mathbb{C}\). Langkah 1: Untuk \(z,w\in\mathbb{C}\), \(K(z+w)=\overline{z+w}=\overline{z}+\overline{w}=K(z)+K(w)\); untuk \(a\in\mathbb{R}\), \(K(az)=\overline{az}=a\overline{z}=aK(z)\). Langkah 2: Dengan \(z=1\), diperoleh \(K(i\cdot1)=K(i)=-i\), sedangkan \(iK(1)=i\). Hasil akhir: \(K\) linear atas \(\mathbb{R}\), tetapi tidak linear atas \(\mathbb{C}\). Verifikasi: \(-i\ne i\), sehingga syarat perkalian skalar kompleks gagal. Latihan: Buktikan bahwa \(J:\mathbb{C}\to\mathbb{C}\), \(J(z)=2\overline{z}\), linear atas \(\mathbb{R}\), tetapi tidak linear atas \(\mathbb{C}\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan linearitas atas dua medan untuk peta konjugasi. Sifat fungsi kompleks seperti keholomorfan dan persamaan Cauchy–Riemann tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan medan ini melengkapi definisi linearitas dan menunjukkan pentingnya menyebutkan medan pada ruang vektor. Konsep tersebut juga berkaitan dengan pemilihan skalar dalam pembahasan basis dan dimensi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.2 dan §2.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kernel, ruang hasil, dan serat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan kernel di domain dan ruang hasil di kodomain, lalu menghubungkan keduanya melalui himpunan prapeta.</p>

  <details>
  <summary><h3>A. Kernel sebagai subruang domain</h3></summary>

  <p><strong>Catatan:</strong> Arah masukan yang tidak mengubah keluaran menjadi unsur ruang masukan, bukan ruang keluaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kernel transformasi linear merupakan subruang domainnya dan menentukan kernel dalam contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel suatu transformasi linear terdiri atas semua vektor domain yang dipetakan ke vektor nol kodomain. Pembuktiannya menggunakan sifat transformasi linear terhadap kombinasi linear. Vektor nol domain dan vektor nol kodomain berada di ruang yang mungkin berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) dan \(W\) atas medan \(\mathbb{F}\), transformasi linear \(T:V\to W\) memiliki kernel \(\ker(T)=\{v\in V:T(v)=0_W\}\), dengan \(0_W\) vektor nol di \(W\). Notasi \(\ker(T)\leq V\) menyatakan bahwa kernel merupakan subruang dari domain \(V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan linearitas untuk memperoleh \(T(0_V)=0_W\), sehingga \(0_V\in\ker(T)\). Berikutnya, ambil sembarang \(u,v\in\ker(T)\) dan skalar \(a,b\in\mathbb{F}\), lalu hitung \(T(au+bv)=aT(u)+bT(v)=0_W\). Dengan demikian, \(au+bv\in\ker(T)\), sehingga kernel tertutup terhadap kombinasi linear dan merupakan subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(T:\mathbb{R}^3\to\mathbb{R}^2\) didefinisikan oleh \(T(x,y,z)=(x+y,y+z)\). Tentukan \(\ker(T)\). Langkah 1: Syarat \(T(x,y,z)=(0,0)\) memberikan persamaan \(x+y=0\) dan \(y+z=0\). Langkah 2: Dengan menetapkan \(y=-s\), diperoleh \(x=s\) dan \(z=s\), sehingga \((x,y,z)=s(1,-1,1)\) untuk \(s\in\mathbb{R}\). Hasil akhir: \(\ker(T)=\operatorname{span}\{(1,-1,1)\}\). Verifikasi: \(T(1,-1,1)=(1-1,-1+1)=(0,0)\), dan setiap penyelesaian kedua persamaan tersebut merupakan kelipatan \((1,-1,1)\). Latihan: Tentukan kernel transformasi \(S:\mathbb{R}^2\to\mathbb{R}\) dengan \(S(x,y)=2x-y\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kernel transformasi linear dan pembuktian sifat subruangnya, bukan kriteria lengkap untuk keterbalikan transformasi. Ukuran ruang nol domain dan kodomain tidak harus sama.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel menjadi dasar untuk membahas keunikan prapeta dan hubungan antara dimensi domain, kernel, serta ruang hasil. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>B. Image sebagai subruang kodomain</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian memakai unsur domain sebagai saksi bahwa keluaran tertentu termasuk ruang hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ruang hasil transformasi linear merupakan subruang kodomain serta membedakannya dari kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang hasil memuat semua keluaran yang benar-benar dicapai oleh transformasi dari unsur domain. Untuk membuktikan ketertutupan, unsur-unsur ruang hasil dinyatakan sebagai keluaran dari saksi di domain. Ruang hasil tidak harus sama dengan kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transformasi linear \(T:V\to W\) atas medan \(\mathbb{F}\), ruang hasilnya adalah \(\operatorname{im}(T)=\{T(v):v\in V\}\subseteq W\). Notasi \(\operatorname{im}(T)\leq W\) menyatakan bahwa ruang hasil merupakan subruang kodomain \(W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tunjukkan bahwa \(0_W\in\operatorname{im}(T)\) dengan menggunakan \(T(0_V)=0_W\). Berikutnya, ambil \(T(u),T(v)\in\operatorname{im}(T)\) dan skalar \(a,b\in\mathbb{F}\). Dengan linearitas, \(aT(u)+bT(v)=T(au+bv)\), sehingga kombinasi tersebut juga berada di ruang hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(T:\mathbb{R}^3\to\mathbb{R}^2\) didefinisikan oleh \(T(x,y,z)=(x+y,y+z)\). Tunjukkan bahwa \((2,3)\in\operatorname{im}(T)\). Langkah 1: Pilih saksi \((2,0,3)\in\mathbb{R}^3\). Langkah 2: Hitung \(T(2,0,3)=(2+0,0+3)=(2,3)\). Hasil akhir: \((2,3)\in\operatorname{im}(T)\). Verifikasi: Saksi yang dipilih berada di domain \(\mathbb{R}^3\) dan hasil pemetaannya tepat \((2,3)\); bahkan, untuk sembarang \((a,b)\in\mathbb{R}^2\), berlaku \(T(a,0,b)=(a,b)\), sehingga \(\operatorname{im}(T)=\mathbb{R}^2\). Latihan: Tentukan apakah \((1,0)\) termasuk ruang hasil transformasi \(S:\mathbb{R}^2\to\mathbb{R}^2\) dengan \(S(x,y)=(x+y,x+y)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membuktikan bahwa ruang hasil merupakan subruang kodomain dan memperlihatkan bahwa keduanya dapat berbeda. Penghitungan basis dan dimensi ruang hasil dibahas pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Ruang hasil berkaitan dengan ruang kolom ketika transformasi dinyatakan menggunakan matriks, sedangkan kesamaan ruang hasil dengan kodomain merupakan syarat surjektivitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>C. Basis kernel dan image pada model koordinat</h3></summary>

  <p><strong>Catatan:</strong> Matriks transformasi membantu menghitung dua ruang yang hidup di ruang berbeda: kernel di domain dan ruang hasil di kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan basis kernel dan ruang hasil suatu transformasi linear yang diberikan oleh matriks.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel diperoleh dengan menyelesaikan sistem homogen \(Ax=0\), sedangkan ruang hasil merupakan ruang yang direntang oleh kolom-kolom matriks \(A\). Kolom pivot pada matriks asal memberikan kolom yang dipilih untuk membentuk basis ruang hasil. Basis kernel berada di domain, sedangkan basis ruang hasil berada di kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks \(A=\begin{bmatrix}1&1&0\\0&1&1\end{bmatrix}\) mewakili transformasi linear \(T:\mathbb{R}^3\to\mathbb{R}^2\) melalui \(T(x)=Ax\). Dalam notasi ini, \(\ker(T)=\{x\in\mathbb{R}^3:Ax=0\}\) dan \(\operatorname{im}(T)=\{Ax:x\in\mathbb{R}^3\}\subseteq\mathbb{R}^2\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, selesaikan \(Ax=0\) dan nyatakan himpunan penyelesaiannya sebagai rentangan vektor-vektor bebas. Berikutnya, tentukan kolom pivot dengan mereduksi matriks, tetapi ambil kolom yang bersesuaian dari matriks asal. Terakhir, periksa bahwa vektor basis kernel memenuhi \(Ax=0\) dan bahwa kolom yang dipilih membentuk basis ruang hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(A=\begin{bmatrix}1&1&0\\0&1&1\end{bmatrix}\), tentukan basis \(\ker(T)\) dan \(\operatorname{im}(T)\). Langkah 1: Sistem \(Ax=0\) memberikan \(x_1+x_2=0\) dan \(x_2+x_3=0\); dengan \(x_2=-s\), diperoleh \(x=s\begin{bmatrix}1\\-1\\1\end{bmatrix}\). Langkah 2: Kolom pertama dan kedua matriks asal, yaitu \(\begin{bmatrix}1\\0\end{bmatrix}\) dan \(\begin{bmatrix}1\\1\end{bmatrix}\), bebas linear karena determinan matriks yang dibentuk dari kedua kolom itu bernilai \(1\). Hasil akhir: Basis \(\ker(T)\) adalah \(\left\{\begin{bmatrix}1\\-1\\1\end{bmatrix}\right\}\), sedangkan basis \(\operatorname{im}(T)\) adalah \(\left\{\begin{bmatrix}1\\0\end{bmatrix},\begin{bmatrix}1\\1\end{bmatrix}\right\}\), sehingga \(\operatorname{im}(T)=\mathbb{R}^2\). Verifikasi: \(A\begin{bmatrix}1\\-1\\1\end{bmatrix}=\begin{bmatrix}0\\0\end{bmatrix}\), dan dua kolom basis ruang hasil bebas linear serta berada di \(\mathbb{R}^2\). Latihan: Untuk \(B=\begin{bmatrix}1&2&0\\0&0&1\end{bmatrix}\), tentukan basis kernel dan ruang hasil transformasi yang diwakilinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung basis kernel dan ruang hasil melalui sistem homogen dan kolom matriks. Teorema dimensi yang menghubungkan dimensi kernel dengan dimensi ruang hasil dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan ini menghubungkan ruang nol dan ruang kolom matriks dengan konsep kernel dan ruang hasil transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Kernel evaluasi pada ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Ruang polinomial memperlihatkan bahwa kernel dapat ditentukan tanpa terlebih dahulu menganggap unsur ruang sebagai daftar koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kernel transformasi evaluasi pada ruang polinomial berderajat paling tinggi dua.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi evaluasi mengirim polinomial ke nilai-nilainya pada titik yang ditetapkan. Kernel terdiri atas polinomial yang bernilai nol di semua titik evaluasi tersebut. Koefisien polinomial dapat digunakan untuk menyelesaikan syarat evaluasi secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(P_2\) adalah ruang polinomial berkoefisien real berderajat paling tinggi dua, dan definisikan \(E:P_2\to\mathbb{R}^2\) dengan \(E(p)=(p(0),p(1))\). Untuk \(p(t)=a+bt+ct^2\), berlaku \(E(p)=(a,a+b+c)\), sehingga \(\ker(E)=\{p\in P_2:p(0)=p(1)=0\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan polinomial umum \(p(t)=a+bt+ct^2\). Berikutnya, terapkan syarat \(p(0)=0\) dan \(p(1)=0\) untuk memperoleh persamaan pada koefisiennya. Terakhir, nyatakan himpunan polinomial yang memenuhi syarat sebagai rentangan dan verifikasi nilai evaluasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel \(E:P_2\to\mathbb{R}^2\), dengan \(E(p)=(p(0),p(1))\). Langkah 1: Untuk \(p(t)=a+bt+ct^2\), syarat \(E(p)=(0,0)\) memberikan \(a=0\) dan \(a+b+c=0\). Langkah 2: Dari \(a=0\), diperoleh \(b=-c\), sehingga \(p(t)=c(t^2-t)\). Hasil akhir: \(\ker(E)=\operatorname{span}\{t^2-t\}\). Verifikasi: \((t^2-t)|_{t=0}=0\) dan \((t^2-t)|_{t=1}=0\); selain itu, \(E(1+2t)=(1,3)\). Latihan: Tentukan kernel transformasi \(F:P_2\to\mathbb{R}^2\) yang didefinisikan oleh \(F(p)=(p(1),p(2))\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi polinomial pada titik-titik tertentu dan penyelesaian syaratnya melalui koefisien. Pembahasan tidak memerlukan teorema turunan atau teori akar polinomial tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperluas gagasan kernel dari ruang koordinat ke ruang vektor fungsi dan polinomial. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.B.</p>

  </details>

  <details>
  <summary><h3>E. Serat kosong atau translasi kernel</h3></summary>

  <p><strong>Catatan:</strong> Semua prapeta suatu keluaran yang tercapai membentuk translasi kernel, sedangkan keluaran yang tidak tercapai memiliki serat kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menggunakan bentuk \(T^{-1}(\{w\})=v_0+\ker(T)\) ketika \(w\) tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>Serat suatu keluaran adalah himpunan semua unsur domain yang dipetakan ke keluaran tersebut. Jika ada satu prapeta \(v_0\), selisih antara setiap prapeta lain dan \(v_0\) berada di kernel. Jika tidak ada prapeta, seratnya kosong dan tidak membentuk translasi kernel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\) dan \(w\in W\), serat \(w\) adalah \(T^{-1}(\{w\})=\{v\in V:T(v)=w\}\). Jika \(T(v_0)=w\), notasi \(v_0+\ker(T)\) berarti himpunan \(\{v_0+k:k\in\ker(T)\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa apakah terdapat \(v_0\in V\) dengan \(T(v_0)=w\). Jika terdapat, tunjukkan bahwa setiap \(v_0+k\), dengan \(k\in\ker(T)\), dipetakan ke \(w\). Sebaliknya, untuk setiap \(v\) dengan \(T(v)=w\), gunakan linearitas untuk memperoleh \(T(v-v_0)=0_W\), sehingga \(v-v_0\in\ker(T)\) dan \(v\in v_0+\ker(T)\). Jika tidak terdapat \(v_0\), serat \(w\) adalah himpunan kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y,z)=(x+y,y+z)\), tentukan serat keluaran \((2,3)\). Langkah 1: Ambil prapeta \(v_0=(2,0,3)\), sebab \(T(2,0,3)=(2,3)\), dan gunakan \(\ker(T)=\operatorname{span}\{(1,-1,1)\}\). Langkah 2: Bentuk semua vektor \(v_0+s(1,-1,1)=(2+s,-s,3+s)\), dengan \(s\in\mathbb{R}\). Hasil akhir: \(T^{-1}(\{(2,3)\})=\{(2,0,3)+s(1,-1,1):s\in\mathbb{R}\}\). Verifikasi: \(T(2+s,-s,3+s)=(2+s-s,-s+3+s)=(2,3)\), dan setiap prapeta \((x,y,z)\) memenuhi \(x+y=2\) serta \(y+z=3\), sehingga \((x,y,z)-(2,0,3)=(-y,y,-y)\in\ker(T)\). Latihan: Tentukan serat keluaran \((1,0)\) untuk transformasi \(S(x,y)=(x+y,x-y)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan serat satu keluaran dan tidak mengandaikan bahwa transformasi memiliki fungsi invers. Syarat keberadaan prapeta adalah keluaran tersebut termasuk ruang hasil.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk serat ini menjelaskan mengapa solusi suatu persamaan linear tak homogen, jika ada, merupakan translasi himpunan solusi homogen. Gagasan tersebut juga menyiapkan pembahasan kelas-kelas ekuivalensi yang berkaitan dengan kernel. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teorema rank–nullity dan kriteria bijeksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan keseimbangan dimensi melalui perluasan basis kernel, lalu menggunakan hasilnya untuk menguji injektivitas, surjektivitas, dan bijektivitas. Teorema rank–nullity dalam bab ini berlaku untuk ruang asal berdimensi hingga.</p>

  <details>
  <summary><h3>A. Rank dan nullitas sebagai dimensi</h3></summary>

  <p><strong>Catatan:</strong> Rank dan nullitas adalah bilangan yang menyatakan dimensi dua ruang berbeda; kesamaan nilainya tidak menyamakan kernel dan image.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rank dan nullitas suatu peta linear dari basis image dan basis kernel tanpa menyamakan kedua ruang tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel suatu peta linear merupakan subruang dari ruang asal, sedangkan image-nya merupakan subruang dari kodomain. Rank dan nullitas masing-masing adalah dimensi image dan dimensi kernel, sehingga keduanya berupa bilangan tak negatif, bukan ruang vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta linear \(T:V\to W\), kernel dan image didefinisikan oleh \(\ker T=\{v\in V:T(v)=0_W\}\) dan \(\operatorname{im}T=\{T(v):v\in V\}\subseteq W\). Jika dimensinya berhingga, \(\operatorname{nullity}(T)=\dim(\ker T)\) dan \(\operatorname{rank}(T)=\dim(\operatorname{im}T)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan himpunan vektor yang dipetakan ke vektor nol untuk memperoleh \(\ker T\). Kedua, tentukan semua citra vektor di ruang asal untuk memperoleh \(\operatorname{im}T\). Ketiga, cari basis masing-masing subruang dan hitung banyak vektor pada setiap basis; nyatakan ruang ambiennya agar kernel dan image tidak tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(T:\mathbb{R}^3\to\mathbb{R}^2\) didefinisikan oleh \(T(x,y,z)=(x+y,y+z)\), dengan matriks \(\begin{bmatrix}1&amp;1&amp;0\\0&amp;1&amp;1\end{bmatrix}\). Langkah 1: Persamaan \(T(x,y,z)=(0,0)\) memberikan \(x=-y\) dan \(z=-y\), sehingga \(\ker T=\operatorname{span}\{(-1,1,-1)\}\) dan \(\operatorname{nullity}(T)=1\). Langkah 2: Citra vektor basis standar adalah \((1,0),(1,1),(0,1)\); dua vektor pertama bebas linear, sehingga \(\operatorname{im}T=\mathbb{R}^2\) dan \(\operatorname{rank}(T)=2\). Hasil akhir: \(\operatorname{nullity}(T)=1\) dan \(\operatorname{rank}(T)=2\); kernel berada di \(\mathbb{R}^3\), sedangkan image berada di \(\mathbb{R}^2\). Verifikasi: \(T(-1,1,-1)=(0,0)\), dan \(T(1,0,0)=(1,0)\), \(T(0,1,0)=(1,1)\) merupakan dua vektor bebas di \(\mathbb{R}^2\). Latihan: Tentukan kernel, rank, dan nullitas peta \(S:\mathbb{R}^2\to\mathbb{R}^2\), \(S(x,y)=(x+y,2x+2y)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan rank dan nullitas untuk peta linear dengan ruang asal berdimensi hingga. Perhitungan matriks, determinan, dan penyelesaian sistem persamaan linear dasar telah dibahas di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Rank dan nullitas menjadi dua suku pada teorema rank–nullity di Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>B. Bukti rank–nullity melalui basis kernel</h3></summary>

  <p><strong>Catatan:</strong> Untuk membuktikan bahwa citra vektor tambahan membentuk basis image, perlu dibuktikan bahwa citra-citra itu bebas linear sekaligus merentang image.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa \(\dim V=\operatorname{nullity}(T)+\operatorname{rank}(T)\) untuk peta linear \(T:V\to W\) dengan \(V\) berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Mulai dengan basis kernel, lalu perluas basis tersebut menjadi basis seluruh ruang asal. Citra vektor-vektor tambahan membentuk basis image karena merentang image dan bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(T:V\to W\) linear dan \(\dim V=n&lt;\infty\). Jika \((k_1,\ldots,k_r)\) basis \(\ker T\) yang diperluas menjadi basis \(V\), yaitu \((k_1,\ldots,k_r,v_1,\ldots,v_s)\), maka \((T(v_1),\ldots,T(v_s))\) adalah basis \(\operatorname{im}T\). Akibatnya, \(n=r+s=\dim(\ker T)+\dim(\operatorname{im}T)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, ambil basis \((k_1,\ldots,k_r)\) dari \(\ker T\), lalu perluas menjadi basis \(V\) dengan menambahkan \(v_1,\ldots,v_s\). Kedua, tunjukkan bahwa setiap \(T(x)\), dengan \(x\in V\), merupakan kombinasi linear \(T(v_1),\ldots,T(v_s)\), karena komponen \(x\) pada arah \(k_i\) dipetakan ke nol. Ketiga, jika \(\sum_{j=1}^{s}a_jT(v_j)=0_W\), maka \(\sum_{j=1}^{s}a_jv_j\in\ker T\); tuliskan vektor itu sebagai kombinasi \(k_i\) dan gunakan kebebasan linear basis \(V\) untuk menyimpulkan semua \(a_j=0\). Terakhir, samakan dimensi \(V\) dengan jumlah banyaknya vektor pada basis kernel dan vektor tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y,z)=(x+y,y+z)\), diperoleh basis kernel \(\{(-1,1,-1)\}\) dan basis image \(\{(1,0),(1,1)\}\). Langkah 1: Vektor \(k=(-1,1,-1)\) berada di \(\ker T\), sedangkan \(v_1=(1,0,0)\) dan \(v_2=(0,1,0)\) bersama \(k\) bebas linear dan membentuk basis \(\mathbb{R}^3\). Langkah 2: Citra vektor tambahan adalah \(T(v_1)=(1,0)\) dan \(T(v_2)=(1,1)\); keduanya bebas linear dan merentang \(\mathbb{R}^2\). Hasil akhir: \(\dim\mathbb{R}^3=\dim(\ker T)+\dim(\operatorname{im}T)=1+2=3\). Verifikasi: Determinan matriks dengan kolom \(k,v_1,v_2\) adalah \(1\), sehingga ketiga vektor itu memang membentuk basis \(\mathbb{R}^3\). Latihan: Untuk \(U:\mathbb{R}^3\to\mathbb{R}^2\), \(U(x,y,z)=(x-y,0)\), tentukan basis kernel dan image, lalu verifikasi teorema rank–nullity.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ini mengasumsikan \(V\) berdimensi hingga; \(W\) tidak harus berdimensi hingga karena \(\operatorname{im}T\) direntang oleh citra suatu basis \(V\). Kasus ruang berdimensi tak hingga memerlukan pembahasan tambahan mengenai dimensi dan basis.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti ini memakai perluasan basis dan menjadi dasar kriteria bijeksi pada Subbab C–E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

  <details>
  <summary><h3>C. Injektif tepat ketika kernel trivial</h3></summary>

  <p><strong>Catatan:</strong> Kriteria kernel trivial berlaku untuk peta linear, termasuk peta yang tidak dinyatakan dengan matriks persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa peta linear injektif jika dan hanya jika kernelnya hanya memuat vektor nol.</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan dua citra dapat diubah menjadi pernyataan tentang citra selisih kedua vektor. Sifat injektif kemudian setara dengan tidak adanya vektor tak nol yang dipetakan ke nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta \(T:V\to W\) disebut injektif jika \(T(u)=T(v)\) mengakibatkan \(u=v\) untuk setiap \(u,v\in V\). Untuk peta linear, \(T(u)=T(v)\) jika dan hanya jika \(u-v\in\ker T\); oleh karena itu, \(T\) injektif jika dan hanya jika \(\ker T=\{0_V\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, andaikan \(T\) injektif dan ambil \(x\in\ker T\), sehingga \(T(x)=0_W=T(0_V)\); injektivitas memberi \(x=0_V\). Kedua, andaikan \(\ker T=\{0_V\}\) dan \(T(u)=T(v)\); linearitas memberi \(T(u-v)=0_W\), sehingga \(u-v=0_V\) dan \(u=v\). Jika \(V\) berdimensi hingga, teorema rank–nullity juga menyatakan bahwa \(\ker T=\{0_V\}\) tepat ketika \(\operatorname{rank}(T)=\dim V\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(T:\mathbb{R}^2\to\mathbb{R}^3\) oleh \(T(x,y)=(x,y,0)\). Langkah 1: Persamaan \(T(x,y)=(0,0,0)\) setara dengan \(x=0\) dan \(y=0\), sehingga \(\ker T=\{(0,0)\}\). Langkah 2: Jika \(T(x_1,y_1)=T(x_2,y_2)\), kesamaan koordinat pertama dan kedua memberi \(x_1=x_2\) dan \(y_1=y_2\). Hasil akhir: \(T\) injektif karena kernelnya trivial. Verifikasi: Tidak ada dua vektor berbeda di \(\mathbb{R}^2\) yang memiliki citra sama menurut rumus \(T\). Latihan: Tentukan apakah \(S:\mathbb{R}^2\to\mathbb{R}^2\), \(S(x,y)=(x+y,2x+2y)\), injektif dengan menghitung kernelnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi antara injektivitas dan kernel trivial berlaku bagi setiap peta linear, tanpa syarat dimensi hingga. Kesetaraan antara injektivitas dan rank maksimum menggunakan teorema rank–nullity untuk ruang asal berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menyediakan cara menentukan injektivitas tanpa menguji seluruh pasangan vektor dan digunakan pada Subbab E. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.1.</p>

  </details>

  <details>
  <summary><h3>D. Surjektif dan basis ruang hasil</h3></summary>

  <p><strong>Catatan:</strong> Kesurjektifan selalu ditentukan terhadap kodomain yang dinyatakan; rumus yang sama dapat surjektif ke satu kodomain, tetapi tidak surjektif ke kodomain lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kesurjektifan peta linear dengan membandingkan image dan kodomain serta menggunakan citra basis ruang asal.</p>

  <h4>Poin bahasan</h4>
  <p>Peta \(T:V\to W\) surjektif tepat ketika setiap vektor di \(W\) merupakan citra suatu vektor di \(V\). Karena setiap vektor asal merupakan kombinasi linear basis, image direntang oleh citra-citra vektor basis tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta \(T:V\to W\) disebut surjektif jika \(\operatorname{im}T=W\). Jika \(V\) berdimensi hingga, \(B=(v_1,\ldots,v_n)\) basis \(V\), maka \(\operatorname{im}T=\operatorname{span}\{T(v_1),\ldots,T(v_n)\}\); jika \(W\) juga berdimensi hingga, \(T\) surjektif tepat ketika \(\operatorname{rank}(T)=\dim W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, catat kodomain \(W\) sebagaimana dinyatakan dalam definisi peta. Kedua, pilih basis \(V\) dan hitung citra setiap vektor basis. Ketiga, tentukan apakah citra-citra itu merentang seluruh \(W\); untuk \(W\) berdimensi hingga, uji ini setara dengan membandingkan rank \(T\) dan \(\dim W\). Jangan mengganti kodomain selama pemeriksaan, sebab perubahan kodomain mengubah peta yang sedang dinilai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(T:\mathbb{R}^2\to\mathbb{R}^2\) oleh \(T(x,y)=(x,0)\). Langkah 1: Citra basis standar adalah \(T(1,0)=(1,0)\) dan \(T(0,1)=(0,0)\), sehingga \(\operatorname{im}T=\operatorname{span}\{(1,0)\}\). Langkah 2: Vektor \((0,1)\in\mathbb{R}^2\) tidak berada dalam image, jadi image tidak sama dengan kodomain. Hasil akhir: \(T\) tidak surjektif sebagai peta ke \(\mathbb{R}^2\), tetapi rumus yang sama mendefinisikan peta surjektif ke kodomain \(\operatorname{span}\{(1,0)\}\). Verifikasi: Untuk kodomain yang dipersempit itu, setiap \((a,0)\) merupakan citra \((a,0)\). Latihan: Tentukan apakah \(S:\mathbb{R}^2\to\mathbb{R}^2\), \(S(x,y)=(x+y,2x+2y)\), surjektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan surjektivitas dengan \(\operatorname{rank}(T)=\dim W\) dinyatakan untuk kodomain berdimensi hingga. Mengubah kodomain berarti mengubah spesifikasi peta, meskipun rumusnya tidak berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi kriteria kernel pada Subbab C dan menyiapkan perbandingan injektivitas dengan surjektivitas pada Subbab E. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3.</p>

  </details>

  <details>
  <summary><h3>E. Injektif dan surjektif pada dimensi sama</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan dimensi ruang asal dan kodomain adalah hipotesis penting bagi kesetaraan injektivitas dan surjektivitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa peta linear antara dua ruang berdimensi sama dan hingga bersifat injektif jika dan hanya jika bersifat surjektif, sehingga juga setara dengan bijektivitas.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema rank–nullity menghubungkan dimensi ruang asal, nullitas, dan rank. Jika dimensi ruang asal dan kodomain sama, kernel trivial memaksa rank sama dengan dimensi kodomain, sedangkan rank sebesar dimensi kodomain memaksa nullitas nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(T:V\to W\) linear dengan \(\dim V=\dim W=n&lt;\infty\). Maka pernyataan bahwa \(T\) injektif, \(T\) surjektif, dan \(T\) bijektif semuanya ekuivalen; melalui rank–nullity, masing-masing ekuivalen dengan \(\operatorname{nullity}(T)=0\) dan \(\operatorname{rank}(T)=n\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, jika \(T\) injektif, gunakan \(\ker T=\{0_V\}\) dan teorema rank–nullity untuk memperoleh \(\operatorname{rank}(T)=n=\dim W\), sehingga \(T\) surjektif. Kedua, jika \(T\) surjektif, maka \(\operatorname{rank}(T)=\dim W=n\), sehingga teorema rank–nullity memberi \(\operatorname{nullity}(T)=0\) dan \(T\) injektif. Ketiga, gunakan definisi bijektif sebagai peta yang sekaligus injektif dan surjektif untuk memperoleh kesetaraan ketiga sifat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(T:\mathbb{R}^2\to\mathbb{R}^2\) oleh \(T(x,y)=(x+y,y)\). Langkah 1: Persamaan \(T(x,y)=(0,0)\) memberikan \(y=0\) dan kemudian \(x=0\), sehingga \(T\) injektif dan rank-nya \(2\). Langkah 2: Untuk setiap \((a,b)\in\mathbb{R}^2\), persamaan \(T(x,y)=(a,b)\) diselesaikan oleh \(y=b\) dan \(x=a-b\). Hasil akhir: \(T\) injektif, surjektif, dan bijektif. Verifikasi: Inversnya diberikan oleh \(T^{-1}(a,b)=(a-b,b)\), dan komposisi \(T(T^{-1}(a,b))=(a,b)\). Latihan: Tentukan apakah \(S:\mathbb{R}^2\to\mathbb{R}^2\), \(S(x,y)=(x+y,2x+2y)\), injektif, surjektif, atau bijektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan ini mensyaratkan kedua ruang berdimensi hingga dan memiliki dimensi yang sama; tanpa kesamaan dimensi, injektivitas dan surjektivitas dapat berbeda. Ruang berdimensi tak hingga berada di luar cakupan teorema dalam subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan rank–nullity dengan keberadaan invers dan konsep isomorfisme yang dibahas pada bab lanjutan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.6.</p>

  </details>

  <details>
  <summary><h3>F. Batas rank untuk komposisi</h3></summary>

  <p><strong>Catatan:</strong> Komposisi peta linear dapat menghilangkan informasi, sehingga rank komposisi tidak selalu sama dengan rank peta-peta penyusunnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa rank komposisi dua peta linear berdimensi hingga tidak melebihi rank masing-masing peta.</p>

  <h4>Poin bahasan</h4>
  <p>Image komposisi adalah citra image peta pertama oleh peta kedua, sehingga merupakan subruang dari image peta kedua. Dimensi image tersebut juga tidak melebihi dimensi image peta pertama karena pembatasan peta kedua pada image itu tidak dapat meningkatkan dimensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(T:U\to V\) dan \(S:V\to W\) linear, dengan ruang-ruang berdimensi hingga. Komposisinya memenuhi \(\operatorname{im}(S\circ T)=S(\operatorname{im}T)\subseteq\operatorname{im}S\), sehingga \(\operatorname{rank}(S\circ T)\leq\min\{\operatorname{rank}(S),\operatorname{rank}(T)\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan \(\operatorname{im}(S\circ T)=S(\operatorname{im}T)\) dan gunakan inklusi \(S(\operatorname{im}T)\subseteq\operatorname{im}S\) untuk memperoleh \(\operatorname{rank}(S\circ T)\leq\operatorname{rank}(S)\). Kedua, batasi \(S\) pada \(\operatorname{im}T\); dimensi image hasil pembatasan paling besar sama dengan dimensi domain pembatasan, yaitu \(\operatorname{rank}(T)\). Ketiga, gabungkan kedua batas tersebut dan periksa contoh ketika komposisi memiliki rank lebih kecil daripada kedua peta penyusunnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan \(T:\mathbb{R}^2\to\mathbb{R}^2\) oleh \(T(x,y)=(x,0)\) dan \(S:\mathbb{R}^2\to\mathbb{R}^2\) oleh \(S(x,y)=(0,y)\). Langkah 1: Masing-masing image adalah satu dimensi, yaitu \(\operatorname{im}T=\operatorname{span}\{(1,0)\}\) dan \(\operatorname{im}S=\operatorname{span}\{(0,1)\}\), sehingga rank \(T\) dan rank \(S\) sama dengan \(1\). Langkah 2: Untuk setiap \((x,y)\), diperoleh \((S\circ T)(x,y)=S(x,0)=(0,0)\). Hasil akhir: \(\operatorname{rank}(S\circ T)=0\leq\min\{1,1\}\). Verifikasi: Image \(T\) berada di sumbu pertama, yang seluruh vektornya dipetakan \(S\) ke nol. Latihan: Untuk \(T(x,y)=(x,0)\) dan \(S(x,y)=(x+y,y)\), keduanya dari \(\mathbb{R}^2\) ke \(\mathbb{R}^2\), tentukan rank \(S\), rank \(T\), dan rank \(S\circ T\).</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen dimensi pada subbab ini mengasumsikan ruang-ruang yang terlibat berdimensi hingga. Komposisi hanya terdefinisi jika kodomain \(T\) sesuai dengan ruang asal \(S\).</p>

  <h4>Keterkaitan</h4>
  <p>Batas rank ini berkaitan dengan komposisi peta linear dan, setelah basis dipilih, dengan perkalian matriks. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Matriks representasi transformasi</h2></summary>

<p><strong>Catatan:</strong> Menurunkan matriks dari citra basis dan memastikan koordinat domain/kodomain dilabeli berbeda.</p>

  <details>
  <summary><h3>A. Kolom sebagai koordinat citra basis</h3></summary>

  <p><strong>Catatan:</strong> Angka citra standar belum tentu angka kolom bila basis keluaran tidak standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks representasi transformasi linear relatif terhadap basis terurut pada domain dan kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan \(V\) dan \(W\) ruang vektor berdimensi hingga atas medan yang sama, dengan basis terurut \(B=(b_1,\ldots,b_n)\) pada \(V\) dan \(C=(c_1,\ldots,c_m)\) pada \(W\). Kolom ke-\(j\) matriks representasi memuat koordinat \(T(b_j)\) relatif terhadap \(C\), bukan selalu komponen standar \(T(b_j)\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transformasi linear \(T:V\to W\), matriks representasi \(T\) relatif terhadap \(B\) dan \(C\) didefinisikan sebagai \([T]_{C\leftarrow B}=\bigl[[T(b_1)]_C\ \cdots\ [T(b_n)]_C\bigr]\in\mathbb{F}^{m\times n}\). Vektor \([T(b_j)]_C\) adalah kolom koordinat tunggal yang memenuhi \(T(b_j)=\sum_{i=1}^{m}([T(b_j)]_C)_i c_i\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, hitung citra \(T(b_j)\) untuk setiap vektor basis domain \(b_j\). Berikutnya, nyatakan setiap citra sebagai kombinasi linear basis kodomain \(C\) dan catat koefisiennya sebagai kolom koordinat. Terakhir, susun kolom-kolom itu sesuai urutan \(b_1,\ldots,b_n\), sehingga hasilnya berukuran \(m\times n\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y)=(x+2y,y)\), \(B=((1,1),(1,-1))\), dan \(C=((1,0),(1,1))\), tentukan \([T]_{C\leftarrow B}\). Langkah 1: Hitung \(T(1,1)=(3,1)=2(1,0)+(1,1)\) dan \(T(1,-1)=(-1,-1)=0(1,0)-(1,1)\). Langkah 2: Koordinat kedua citra relatif terhadap \(C\) adalah \((2,1)\) dan \((0,-1)\), sehingga kolom-kolom matriksnya adalah vektor-vektor tersebut. Hasil akhir: \([T]_{C\leftarrow B}=\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\). Verifikasi: Mengalikan matriks ini dengan \([1,0]^{\mathsf T}\) dan \([0,1]^{\mathsf T}\) menghasilkan koordinat \(T(b_1)\) dan \(T(b_2)\) relatif terhadap \(C\). Latihan: Tentukan kolom pertama matriks representasi yang sama jika \(b_1\) diganti dengan \((2,1)\), sementara \(C\) tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas transformasi linear antara ruang berdimensi hingga atas medan yang sama serta basis terurut pada kedua ruang. Operasi matriks dasar, determinan, dan penyelesaian sistem persamaan linear telah dibahas dalam Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom-kolom yang dibangun di sini menjadi dasar identitas evaluasi koordinat pada Subbab B. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.4.</p>

  </details>

  <details>
  <summary><h3>B. Identitas evaluasi koordinat</h3></summary>

  <p><strong>Catatan:</strong> Diagram hitung harus selesai dengan rekonstruksi bila jawaban diminta sebagai objek semula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menggunakan identitas \([T(v)]_C=[T]_{C\leftarrow B}[v]_B\).</p>

  <h4>Poin bahasan</h4>
  <p>Setiap vektor \(v\in V\) dapat dinyatakan sebagai kombinasi linear basis \(B\), dengan koefisien yang disimpan dalam vektor koordinat \([v]_B\). Linearitas \(T\) memastikan bahwa koefisien tersebut membobot kolom-kolom matriks representasi untuk menghasilkan koordinat citra \(T(v)\) relatif terhadap \(C\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \([v]_B=(\alpha_1,\ldots,\alpha_n)^{\mathsf T}\), maka \(v=\sum_{j=1}^{n}\alpha_jb_j\). Dengan definisi matriks representasi, berlaku \([T]_{C\leftarrow B}[v]_B=\sum_{j=1}^{n}\alpha_j[T(b_j)]_C=[T(v)]_C\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan koordinat \([v]_B\) dengan menyatakan \(v\) sebagai kombinasi basis \(B\). Berikutnya, kalikan matriks \([T]_{C\leftarrow B}\) dengan kolom koordinat tersebut untuk memperoleh \([T(v)]_C\). Terakhir, jika jawaban diminta sebagai vektor atau objek di \(W\), rekonstruksi objek itu dari koordinatnya relatif terhadap \(C\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan \(T\), \(B\), dan \(C\) pada Subbab A untuk mencari \(T(v)\) jika \(v=(3,1)\). Langkah 1: Persamaan \(v=2(1,1)+(1,-1)\) memberikan \([v]_B=(2,1)^{\mathsf T}\). Langkah 2: Perkalian \(\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\begin{bmatrix}2\\1\end{bmatrix}=\begin{bmatrix}4\\1\end{bmatrix}\) menghasilkan \([T(v)]_C=(4,1)^{\mathsf T}\), sehingga \(T(v)=4(1,0)+(1,1)=(5,1)\). Hasil akhir: \(T(3,1)=(5,1)\), dengan koordinat relatif terhadap \(C\) sebesar \((4,1)\). Verifikasi: Substitusi langsung ke rumus \(T(x,y)=(x+2y,y)\) memberi \(T(3,1)=(5,1)\). Latihan: Untuk \(v=(1,0)\), tentukan \([v]_B\), \([T(v)]_C\), dan \(T(v)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas ini berlaku untuk transformasi linear dan basis terurut pada domain serta kodomain. Koordinat \([T(v)]_C\) tidak boleh disamakan dengan komponen standar vektor \(T(v)\), kecuali \(C\) memang basis standar.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas ini menggunakan konsep koordinat basis dan menjadi alat untuk memeriksa perubahan basis pada Bab 14C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Matriks evaluasi dua titik pada P₂</h3></summary>

  <p><strong>Catatan:</strong> Jenis objek berbeda tidak menghalangi satu mekanisme representasi matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk matriks representasi transformasi linear dari ruang polinomial ke ruang koordinat berdasarkan citra vektor-vektor basis.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang \(P_2(\mathbb{R})\) terdiri atas polinomial berkoefisien real dengan derajat paling tinggi dua dan memiliki basis terurut \((1,t,t^2)\). Peta evaluasi pada \(0\) dan \(1\) mengirim polinomial ke pasangan nilai real, sehingga matriks representasinya berukuran \(2\times3\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan \(E:P_2(\mathbb{R})\to\mathbb{R}^2\) dengan \(E(p)=(p(0),p(1))\). Relatif terhadap basis \((1,t,t^2)\) pada \(P_2(\mathbb{R})\) dan basis standar pada \(\mathbb{R}^2\), matriks \(E\) adalah \(\begin{bmatrix}1&amp;0&amp;0\\1&amp;1&amp;1\end{bmatrix}\), sebab citra \(1,t,t^2\) berturut-turut adalah \((1,1),(0,1),(0,1)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, evaluasi setiap polinomial basis pada titik \(0\) dan \(1\). Berikutnya, tuliskan hasil evaluasi sebagai kolom koordinat pada basis standar \(\mathbb{R}^2\). Terakhir, susun kolom-kolom tersebut menurut urutan basis polinomial dan verifikasi hasilnya pada polinomial umum \(p(t)=a+bt+ct^2\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan hasil evaluasi \(p(t)=1+2t+3t^2\) pada \(0\) dan \(1\). Langkah 1: Vektor koefisien \(p\) relatif terhadap \((1,t,t^2)\) adalah \((1,2,3)^{\mathsf T}\). Langkah 2: Kalikan matriks evaluasi dengan vektor koefisien, yaitu \(\begin{bmatrix}1&amp;0&amp;0\\1&amp;1&amp;1\end{bmatrix}\begin{bmatrix}1\\2\\3\end{bmatrix}=\begin{bmatrix}1\\6\end{bmatrix}\). Hasil akhir: \(E(p)=(1,6)\). Verifikasi: \(p(0)=1\) dan \(p(1)=1+2+3=6\). Latihan: Tentukan matriks evaluasi yang mengirim \(p\in P_2(\mathbb{R})\) ke \((p(1),p(2))\), lalu hitung citra \(p(t)=2-t+t^2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada evaluasi polinomial derajat paling tinggi dua di dua titik dan pada basis yang telah dinyatakan. Ruang \(P_2(\mathbb{R})\) tidak disamakan secara harfiah dengan \(\mathbb{R}^3\); keduanya dihubungkan melalui pemetaan koordinat terhadap basis polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel peta evaluasi dapat dikaji melalui ruang nol matriks representasinya, dengan tetap membedakan polinomial dari vektor koordinatnya. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.4.</p>

  </details>

  <details>
  <summary><h3>D. Rank representasi dan pilihan basis</h3></summary>

  <p><strong>Catatan:</strong> Invariant dimensi bertahan meskipun entri dan label koordinat berganti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa rank matriks representasi sama dengan dimensi citra transformasi linear.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan koordinat relatif terhadap suatu basis merupakan isomorfisme linear, sehingga mempertahankan dimensi. Matriks representasi membawa vektor koordinat domain ke koordinat citra transformasi, dan ruang kolomnya tepat merepresentasikan citra tersebut dalam koordinat kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transformasi linear \(T:V\to W\) dengan basis terurut \(B\) dan \(C\), rank \(T\) didefinisikan sebagai \(\dim(\operatorname{im}T)\), sedangkan rank matriks adalah dimensi ruang kolomnya. Identitas evaluasi koordinat memberikan \(\operatorname{Col}([T]_{C\leftarrow B})=\{[w]_C:w\in\operatorname{im}T\}\), sehingga \(\operatorname{rank}([T]_{C\leftarrow B})=\dim(\operatorname{im}T)=\operatorname{rank}T\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan identitas evaluasi koordinat untuk menyatakan bahwa setiap kolom matriks adalah koordinat citra suatu vektor basis domain. Berikutnya, perhatikan bahwa kombinasi linear kolom-kolom tersebut menghasilkan koordinat semua vektor dalam \(\operatorname{im}T\). Terakhir, karena pemetaan koordinat pada kodomain bijektif dan mempertahankan dimensi, simpulkan bahwa rank matriks sama dengan dimensi citra \(T\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan matriks \(\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\) dari Subbab A untuk menentukan rank transformasi \(T\). Langkah 1: Determinan matriks adalah \(2(-1)-0(1)=-2\), yang tidak sama dengan nol. Langkah 2: Karena matriks persegi tersebut invertibel, kedua kolomnya bebas linear dan ruang kolomnya berdimensi dua. Hasil akhir: Rank matriks representasi adalah \(2\), sehingga \(\dim(\operatorname{im}T)=2\). Verifikasi: \(T(1,1)=(3,1)\) dan \(T(1,-1)=(-1,-1)\) tidak merupakan kelipatan satu sama lain, sehingga citra \(T:\mathbb{R}^2\to\mathbb{R}^2\) berdimensi dua. Latihan: Tentukan rank transformasi yang matriks representasinya \(\begin{bmatrix}1&amp;2&amp;3\\2&amp;4&amp;6\end{bmatrix}\), lalu jelaskan dimensi citranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan rank berlaku untuk setiap matriks representasi transformasi linear antara ruang berdimensi hingga, termasuk matriks yang tidak persegi. Determinan hanya dapat dipakai sebagai alat bantu pada contoh matriks persegi dan bukan sebagai definisi rank transformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan rank ini memungkinkan perbandingan citra transformasi meskipun basis domain atau kodomain berubah, sebagaimana dibahas pada Bab 14F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.6.</p>

  </details>

  <details>
  <summary><h3>E. Dimensi ruang semua transformasi</h3></summary>

  <p><strong>Catatan:</strong> Basis ruang peta menjelaskan mengapa seluruh entri matriks dapat dipilih bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis ruang transformasi linear dari peta-peta yang citranya ditentukan pada vektor basis domain.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan \(V\) berdimensi \(n\) dengan basis \(B=(b_1,\ldots,b_n)\), dan \(W\) berdimensi \(m\) dengan basis \(C=(c_1,\ldots,c_m)\). Setiap transformasi linear \(T:V\to W\) ditentukan secara tunggal oleh \(n\) citra vektor basisnya, dan setiap citra dapat dipilih bebas dari \(W\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang semua transformasi linear dari \(V\) ke \(W\) ditulis \(\mathcal{L}(V,W)\). Untuk \(1\leq i\leq m\) dan \(1\leq j\leq n\), definisikan \(E_{ij}\in\mathcal{L}(V,W)\) melalui \(E_{ij}(b_k)=\delta_{jk}c_i\) untuk setiap \(1\leq k\leq n\), dengan \(\delta_{jk}=1\) jika \(j=k\) dan \(\delta_{jk}=0\) jika \(j\ne k\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, bentuk \(mn\) peta \(E_{ij}\) dengan menetapkan citra setiap vektor basis domain seperti pada definisi. Berikutnya, untuk sembarang \(T\in\mathcal{L}(V,W)\), tuliskan \(T(b_j)=\sum_{i=1}^{m}a_{ij}c_i\) dan bentuk peta \(S=\sum_{i=1}^{m}\sum_{j=1}^{n}a_{ij}E_{ij}\). Karena \(S\) dan \(T\) sepakat pada semua vektor basis \(b_j\), keduanya sama; koefisien \(a_{ij}\) yang diperoleh dari citra basis juga menunjukkan bahwa keluarga \(\{E_{ij}\}\) bebas linear. Dengan demikian, keluarga tersebut merupakan basis dan \(\dim\mathcal{L}(V,W)=mn\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan dimensi \(\mathcal{L}(P_2(\mathbb{R}),\mathbb{R}^2)\). Langkah 1: Ruang \(P_2(\mathbb{R})\) memiliki basis \((1,t,t^2)\) dan berdimensi \(3\), sedangkan \(\mathbb{R}^2\) berdimensi \(2\). Langkah 2: Terapkan rumus \(\dim\mathcal{L}(V,W)=(\dim W)(\dim V)\), sehingga diperoleh \(2\cdot3=6\). Hasil akhir: \(\dim\mathcal{L}(P_2(\mathbb{R}),\mathbb{R}^2)=6\). Verifikasi: Setiap peta ditentukan oleh citra \(1,t,t^2\), dan masing-masing dari tiga citra tersebut memerlukan dua koefisien real, sehingga terdapat enam koefisien bebas. Latihan: Tentukan dimensi \(\mathcal{L}(\mathbb{R}^2,P_2(\mathbb{R}))\) dan jelaskan banyaknya koefisien bebas yang menentukan sebuah peta.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus dimensi ini berlaku untuk ruang \(V\) dan \(W\) berdimensi hingga atas medan yang sama. Rumus tersebut menyatakan dimensi ruang seluruh transformasi, bukan dimensi citra atau rank suatu transformasi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Jika \(W=\mathbb{F}\), ruang \(\mathcal{L}(V,\mathbb{F})\) adalah ruang dual \(V\), yang menjadi penghubung ke pembahasan dual pada Bab 18B. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pergantian basis dan diagram koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan arah konversi koordinat dan rumus perubahan representasi dari definisi matriks transisi. Pembahasan dibatasi pada perubahan basis dan tidak mencakup diagonalisasi ataupun bentuk kanonik.</p>

  <details>
  <summary><h3>A. Matriks transisi sebagai koordinat basis lama</h3></summary>

  <p><strong>Catatan:</strong> Arah konversi harus dapat dibaca dari persamaan yang mendefinisikan matriks, bukan ditebak dari letak subskrip.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks transisi yang mengubah koordinat suatu vektor dari basis B ke basis C dan memeriksa hasilnya pada vektor tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom matriks transisi diperoleh dengan menyatakan setiap vektor basis B dalam koordinat basis C. Matriks tersebut mengubah koordinat, sedangkan vektor dalam ruang yang direpresentasikan tetap sama. Arah konversi ditentukan oleh persamaan yang dipenuhi oleh koordinat masukan dan keluaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang vektor berdimensi n atas lapangan 𝔽, dengan basis B=(b₁,…,bₙ) dan C=(c₁,…,cₙ). Matriks transisi dari koordinat B ke koordinat C, yang ditulis P_C←B, adalah matriks berukuran n×n yang memenuhi [v]_C=P_C←B[v]_B untuk setiap v∈V. Kolom ke-j matriks P_C←B adalah [bⱼ]_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan setiap vektor bⱼ sebagai kombinasi linear vektor-vektor basis C. Kedua, tulis koordinat [bⱼ]_C sebagai kolom ke-j dan susun semua kolom tersebut menjadi P_C←B. Ketiga, uji persamaan [v]_C=P_C←B[v]_B untuk sekurang-kurangnya satu vektor yang koordinatnya dapat dihitung langsung pada kedua basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada ℝ², ambil B=((1,1),(1,−1)) dan C=((1,0),(1,1)). Langkah 1: Nyatakan (1,1)=0(1,0)+1(1,1), sehingga [(1,1)]_C=(0,1), dan nyatakan (1,−1)=2(1,0)−1(1,1), sehingga [(1,−1)]_C=(2,−1). Langkah 2: Susun kedua koordinat tersebut sebagai kolom, sehingga P_C←B=[[0,2],[1,−1]]. Hasil akhir: Untuk setiap v∈ℝ², [v]_C=[[0,2],[1,−1]][v]_B. Verifikasi: Jika v=(1,1), maka [v]_B=(1,0) dan P_C←B[v]_B=(0,1)=[v]_C. Latihan: Hitung [v]_B dan [v]_C untuk v=(2,0), lalu verifikasi persamaan transisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas koordinat dan matriks transisi bagi dua basis pada ruang berdimensi hingga yang sama. Operasi matriks dasar dan penyelesaian sistem persamaan linear telah dibahas dalam Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom matriks transisi menggunakan konsep basis dan koordinat, sedangkan komposisi perubahan koordinat dibahas pada Subbab 14B. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.6.</p>

  </details>

  <details>
  <summary><h3>B. Invers dan komposisi matriks transisi</h3></summary>

  <p><strong>Catatan:</strong> Kembali ke koordinat basis awal memberi cara langsung untuk menguji arah dan susunan faktor matriks transisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa transisi balik merupakan invers dan bahwa transisi berantai diperoleh dengan mengalikan matriks sesuai urutan perubahan koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan dari basis B ke C dan perubahan balik dari C ke B saling membatalkan. Untuk beberapa perubahan basis berurutan, urutan perkalian matriks mengikuti urutan penerapan pada kolom koordinat. Hasil komposisi harus membawa koordinat awal ke koordinat akhir yang dimaksud.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis B, C, dan D pada ruang berdimensi n yang sama, berlaku P_B←C P_C←B=Iₙ dan P_B←C=(P_C←B)⁻¹. Untuk setiap v∈V, perubahan berturut-turut dari B ke C lalu ke D memenuhi [v]_D=P_D←C P_C←B[v]_B; dengan demikian P_D←B=P_D←C P_C←B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan persamaan koordinat untuk setiap perubahan basis dengan arah yang jelas. Kedua, substitusikan persamaan antara ke persamaan akhir; matriks yang diterapkan lebih dahulu berada di sebelah kanan. Ketiga, untuk transisi balik, gunakan keunikan koordinat untuk memperoleh hasil kali identitas dan simpulkan bahwa kedua matriks saling invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk P_C←B=[[0,2],[1,−1]], tentukan matriks transisi balik. Langkah 1: Hitung determinan P_C←B, yaitu 0(−1)−2(1)=−2, sehingga matriks tersebut dapat dibalik. Langkah 2: Gunakan rumus invers matriks 2×2 untuk memperoleh (P_C←B)⁻¹=[[1/2,1],[1/2,0]]. Hasil akhir: P_B←C=[[1/2,1],[1/2,0]]. Verifikasi: P_B←C P_C←B=[[1,0],[0,1]]. Latihan: Hitung [v]_B dari [v]_C=(3,2) menggunakan matriks transisi balik tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas transisi di antara basis-basis ruang berdimensi sama, sehingga semua matriks transisi yang digunakan berukuran sama dan dapat dibalik. Tidak dibahas perubahan yang melibatkan pemetaan linear yang bukan isomorfisme.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menggunakan invers dan perkalian matriks serta menjadi dasar pembacaan diagram koordinat pada Subbab 14F. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.6.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah basis domain dan kodomain sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus dari arah perubahan koordinat mencegah pemakaian rumus konjugasi tanpa memperhatikan basis domain dan kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus perubahan matriks pemetaan linear ketika basis domain dan basis kodomain berubah secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan basis pada domain mengubah koordinat masukan sebelum pemetaan diterapkan. Perubahan basis pada kodomain mengubah koordinat keluaran setelah pemetaan diterapkan. Karena kedua perubahan dapat berbeda, matriks transisi pada domain dan kodomain tidak boleh disamakan tanpa alasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T:V→W pemetaan linear. Tuliskan M_lama=[T]_{C_lama←B_lama} dan M_baru=[T]_{C_baru←B_baru}. Jika [v]_{B_lama}=R[v]_{B_baru} dan [w]_{C_lama}=S[w]_{C_baru}, dengan R dan S matriks transisi yang dapat dibalik, maka M_baru=S⁻¹M_lama R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan hubungan koordinat lama dan baru pada domain serta kodomain. Kedua, masukkan hubungan domain ke persamaan keluaran lama [T(v)]_{C_lama}=M_lama[v]_{B_lama}. Ketiga, ubah keluaran lama menjadi keluaran baru dengan mengalikan S⁻¹ di sebelah kiri, lalu baca matriks yang menghubungkan [v]_{B_baru} dengan [T(v)]_{C_baru}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan M_lama=[[1,2],[0,1]], R=[[1,1],[1,−1]], dan S=[[1,1],[0,1]]. Langkah 1: Karena S⁻¹=[[1,−1],[0,1]], hitung M_lama R=[[3,−1],[1,−1]]. Langkah 2: Kalikan S⁻¹M_lama R=[[1,−1],[0,1]][[3,−1],[1,−1]]=[[2,0],[1,−1]]. Hasil akhir: M_baru=[[2,0],[1,−1]]. Verifikasi: Jika [v]_{B_baru}=(1,0), koordinat masukan lama adalah R(1,0)=(1,1); keluaran lama M_lama(1,1)=(3,1), dan koordinat keluaran baru S⁻¹(3,1)=(2,1)=M_baru(1,0). Latihan: Gunakan rumus yang sama untuk menghitung M_baru ketika [v]_{B_baru}=(0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk representasi pemetaan linear antara ruang berdimensi hingga dengan perubahan basis yang dapat dibalik. Matriks domain dan kodomain dapat berbeda; bentuk konjugasi dengan satu matriks dibahas secara khusus pada Subbab 14D.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menggabungkan representasi pemetaan linear dengan matriks transisi pada Subbab 14A dan 14B. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

  <details>
  <summary><h3>D. Operator dengan basis sama di dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Untuk operator pada satu ruang, basis yang sama dapat digunakan pada domain dan kodomain, tetapi urutan faktor dalam rumus perubahan tetap ditentukan oleh arah koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan dan menghitung matriks representasi satu operator ketika basis ruangnya diganti.</p>

  <h4>Poin bahasan</h4>
  <p>Operator linear adalah pemetaan linear dari suatu ruang ke ruang itu sendiri. Jika basis yang digunakan pada domain dan kodomain sama, kedua perubahan koordinat memakai matriks transisi yang sama. Akibatnya, rumus umum pada Subbab 14C menjadi rumus perubahan representasi operator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T:V→V adalah operator linear dan B_lama serta B_baru adalah basis V. Jika [v]_{B_lama}=P[v]_{B_baru}, maka M_lama=[T]_{B_lama←B_lama} dan M_baru=[T]_{B_baru←B_baru} memenuhi M_baru=P⁻¹M_lama P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan matriks P yang mengubah koordinat basis baru menjadi koordinat basis lama. Kedua, hitung P⁻¹M_lama P dengan urutan perkalian tersebut. Ketiga, uji hasilnya pada suatu kolom koordinat baru dengan membandingkan keluaran yang dihitung melalui basis lama dan basis baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan M_lama=[[1,2],[0,1]] dan P=[[1,1],[1,−1]]. Langkah 1: Hitung P⁻¹=[[1/2,1/2],[1/2,−1/2]] dan M_lama P=[[3,−1],[1,−1]]. Langkah 2: Kalikan P⁻¹M_lama P=[[1/2,1/2],[1/2,−1/2]][[3,−1],[1,−1]]=[[2,−1],[1,0]]. Hasil akhir: M_baru=[[2,−1],[1,0]]. Verifikasi: Untuk [v]_{B_baru}=(1,0), koordinat lama ialah P(1,0)=(1,1); keluaran lama M_lama(1,1)=(3,1), dan koordinat barunya P⁻¹(3,1)=(2,1)=M_baru(1,0). Latihan: Hitung keluaran dalam koordinat B_baru untuk masukan (0,1) menggunakan M_baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perubahan matriks representasi umum bagi operator tanpa memilih basis khusus. Penentuan eigenvektor, diagonalisasi, dan bentuk kanonik tidak termasuk dalam cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini merupakan kasus khusus dari perubahan basis domain dan kodomain pada Subbab 14C, dengan matriks transisi yang sama pada kedua sisi. Pemilihan basis yang menghasilkan bentuk matriks khusus memerlukan pembahasan lanjutan. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

  <details>
  <summary><h3>E. Pergantian basis polinomial tanpa turunan</h3></summary>

  <p><strong>Catatan:</strong> Basis polinomial menunjukkan bahwa matriks transisi berlaku pada ruang abstrak yang anggotanya bukan hanya vektor koordinat biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks transisi antara basis polinomial dengan menguraikan setiap polinomial basis sebagai kombinasi linear basis lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat polinomial terhadap basis monomial adalah koefisien polinomial dalam urutan pangkat yang telah ditetapkan. Setiap kolom matriks transisi berisi koefisien satu polinomial basis terhadap basis tujuan. Perkalian matriks tersebut mengubah koordinat polinomial tanpa mengubah polinomialnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang P₂(ℝ) yang terdiri atas polinomial berkoefisien real dengan derajat paling tinggi dua, ambil basis E=(1,t,t²) dan B=(1,t−1,(t−1)²). Matriks P_E←B didefinisikan oleh [p]_E=P_E←B[p]_B untuk setiap p∈P₂(ℝ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, kembangkan setiap anggota basis B sebagai kombinasi linear 1, t, dan t². Kedua, susun koefisiennya sebagai kolom dalam urutan anggota B. Ketiga, kalikan matriks yang diperoleh dengan koordinat [p]_B dan periksa apakah hasilnya sama dengan koefisien p dalam basis E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk E=(1,t,t²) dan B=(1,t−1,(t−1)²), tentukan koordinat q(t)=2+2(t−1)+(t−1)² dalam kedua basis. Langkah 1: Gunakan 1=1, t−1=−1+t, dan (t−1)²=1−2t+t², sehingga P_E←B=[[1,−1,1],[0,1,−2],[0,0,1]]. Langkah 2: Kalikan P_E←B(2,2,1)ᵀ=(1,0,1)ᵀ. Hasil akhir: [q]_B=(2,2,1)ᵀ dan [q]_E=(1,0,1)ᵀ, sehingga q(t)=1+t². Verifikasi: Mengembangkan q(t) secara langsung menghasilkan 2+2t−2+1−2t+t²=1+t². Latihan: Tentukan koordinat 3−t+2t² terhadap B dengan menggunakan P_E←B atau penguraian langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menggunakan penguraian polinomial dan perkalian matriks untuk ruang P₂(ℝ). Deret Taylor, turunan, integral, dan perubahan variabel tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan ini menerapkan definisi koordinat dan basis pada ruang polinomial serta mengikuti prosedur umum Subbab 14A. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.4.</p>

  </details>

  <details>
  <summary><h3>F. Audit invariant dan arah transisi</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan pada beberapa vektor dan penggunaan sifat yang tidak berubah dapat mengungkap kesalahan arah yang mungkin tidak tampak pada satu contoh khusus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit arah matriks transisi dan perubahan representasi dengan memeriksa rekonstruksi koordinat, komposisi balik, serta rank.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat yang benar harus merekonstruksi vektor yang sama ketika digabungkan dengan basis masing-masing. Matriks transisi balik harus menghasilkan matriks identitas saat dikomposisikan dengan transisi awal. Untuk representasi pemetaan linear, rank tidak berubah oleh pergantian basis karena matriks transisi dapat dibalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P=P_C←B, maka P_B←C P=Iₙ. Untuk pemetaan linear T yang dinyatakan pada dua pasangan basis, matriks-matriks representasinya terkait melalui perkalian di kiri dan kanan oleh matriks yang dapat dibalik; akibatnya, rank matriks representasi tetap sama. Rank suatu matriks adalah dimensi ruang kolomnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, uji apakah hasil kali matriks transisi dengan transisi balik adalah identitas. Kedua, pilih vektor yang koordinatnya mudah dihitung secara langsung pada kedua basis dan pastikan kedua koordinat tersebut merekonstruksi vektor yang sama. Ketiga, untuk perubahan representasi pemetaan linear, periksa apakah matriks transisi dapat dibalik dan pastikan rank sebelum serta sesudah perubahan tetap sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada B=((1,1),(1,−1)) dan C=((1,0),(1,1)), periksa arah transisi untuk v=(3,1) dan v=(1,0). Langkah 1: Untuk v=(3,1), diperoleh [v]_B=(2,1), sebab 2(1,1)+(1,−1)=(3,1), dan [v]_C=(2,1), sebab 2(1,0)+(1,1)=(3,1). Langkah 2: Untuk v=(1,0), diperoleh [v]_B=(1/2,1/2), sebab (1/2)(1,1)+(1/2)(1,−1)=(1,0), sedangkan [v]_C=(1,0). Hasil akhir: Dengan P_C←B=[[0,2],[1,−1]], kedua pasangan koordinat memenuhi [v]_C=P_C←B[v]_B, dan satu contoh memberi koordinat sama sedangkan contoh lainnya tidak. Verifikasi: P_C←B(2,1)ᵀ=(2,1)ᵀ dan P_C←B(1/2,1/2)ᵀ=(1,0)ᵀ; selain itu, P_B←C P_C←B=I₂. Latihan: Gunakan kedua basis tersebut untuk menghitung koordinat v=(0,2), lalu periksa hasilnya melalui matriks transisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu vektor dapat menghasilkan koordinat numerik yang kebetulan sama pada dua basis, sehingga satu uji saja tidak membuktikan arah transisi yang benar. Pembahasan invariant di sini terbatas pada rekonstruksi koordinat, invers transisi, dan rank; nilai eigen serta diagonalisasi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Audit ini menggabungkan transisi pada Subbab 14A–14B dengan perubahan representasi pada Subbab 14C–14D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komposisi, restriksi, dan invers linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan operasi pada peta linear dengan representasi matriks, serta menekankan pentingnya memeriksa domain dan kodomain pada setiap komposisi.</p>

  <details>
  <summary><h3>A. Komposisi linear dengan ruang perantara cocok</h3></summary>

  <p><strong>Catatan:</strong> Ruang perantara membantu memastikan bahwa komposisi terdefinisi sebelum nilainya dihitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa komposisi dua peta linear tetap linear dan menentukan urutan penerapan kedua peta dengan benar.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan T: U → V dan S: V → W adalah peta linear. Komposisi S∘T menerapkan T terlebih dahulu, kemudian menerapkan S pada hasilnya. Kodomain T harus sama dengan domain S agar komposisi tersebut terdefinisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor U, V, dan W atas medan yang sama 𝔽, peta T: U → V dan S: V → W memiliki komposisi S∘T: U → W yang didefinisikan oleh (S∘T)(u) = S(T(u)) untuk setiap u ∈ U. Jika S dan T linear, maka untuk setiap u₁, u₂ ∈ U dan α, β ∈ 𝔽 berlaku (S∘T)(αu₁ + βu₂) = α(S∘T)(u₁) + β(S∘T)(u₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa kodomain T sama dengan domain S. Kedua, tuliskan definisi komposisi dengan menerapkan T sebelum S. Ketiga, substitusikan kombinasi linear αu₁ + βu₂ ke dalam komposisi dan gunakan linearitas T, lalu linearitas S. Terakhir, cocokkan hasilnya dengan syarat linearitas pada U dan W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil T: ℝ² → ℝ², T(x,y) = (x+y,y), dan S: ℝ² → ℝ, S(a,b) = a−b. Langkah 1: Hitung T(x,y) = (x+y,y). Langkah 2: Terapkan S pada hasil tersebut, sehingga (S∘T)(x,y) = (x+y)−y = x. Hasil akhir: (S∘T)(x,y) = x untuk setiap (x,y) ∈ ℝ². Verifikasi: Untuk (x₁,y₁), (x₂,y₂) ∈ ℝ² dan α, β ∈ ℝ, nilai komposisi pada α(x₁,y₁)+β(x₂,y₂) sama dengan αx₁+βx₂, yaitu α(S∘T)(x₁,y₁)+β(S∘T)(x₂,y₂). Latihan: Jika R: ℝ → ℝ² didefinisikan oleh R(t) = (t,2t), tentukan (S∘R)(t) dan buktikan bahwa komposisi itu linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komposisi peta linear dan pemeriksaan kecocokan domain serta kodomainnya. Perhitungan matriks komposisi secara umum dibahas pada Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar untuk memahami produk matriks yang merepresentasikan komposisi pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>B. Matriks komposisi dan basis perantara yang sama</h3></summary>

  <p><strong>Catatan:</strong> Kecocokan ukuran matriks saja belum cukup; basis pada ruang perantara juga harus sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan basis yang konsisten untuk membuktikan rumus matriks komposisi dan menghitung matriks hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks suatu peta bergantung pada basis yang dipakai pada domain dan kodomainnya. Dalam komposisi, basis pada kodomain peta pertama harus sama dengan basis pada domain peta kedua. Jika basis perantara berbeda, matriks perubahan basis perlu disisipkan sebelum perkalian dilakukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T: U → V dan S: V → W linear, dengan basis B untuk U, C untuk V, dan D untuk W. Notasi M<sub>C←B</sub>(T) menyatakan matriks T yang mengubah koordinat relatif terhadap B menjadi koordinat relatif terhadap C. Dengan konvensi ini, M<sub>D←B</sub>(S∘T) = M<sub>D←C</sub>(S)M<sub>C←B</sub>(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan basis domain dan kodomain bagi setiap peta. Kedua, pastikan basis kodomain peta pertama sama dengan basis domain peta kedua. Ketiga, kalikan matriks peta kedua di sebelah kiri matriks peta pertama. Terakhir, periksa bahwa ukuran hasil kali sesuai dengan ruang awal dan ruang akhir komposisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada basis standar, misalkan T: ℝ² → ℝ² memiliki matriks [[1,1],[0,1]] dan S: ℝ² → ℝ memiliki matriks [[1,−1]]. Langkah 1: Pastikan basis standar pada kodomain T sama dengan basis standar pada domain S. Langkah 2: Kalikan matriks S dengan matriks T, sehingga [[1,−1]][[1,1],[0,1]] = [[1,0]]. Hasil akhir: Matriks S∘T adalah [[1,0]], sehingga (S∘T)(x,y) = x. Verifikasi: Untuk setiap (x,y), T(x,y) = (x+y,y), lalu S(T(x,y)) = (x+y)−y = x, sesuai dengan hasil perkalian matriks. Latihan: Dengan basis standar, hitung matriks komposisi R∘T jika R: ℝ² → ℝ² memiliki matriks [[2,0],[1,1]] dan T seperti pada contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan matriks representasi peta linear dengan basis yang telah ditentukan. Jika basis perantara berbeda, kedua matriks tidak dapat langsung dikalikan tanpa matriks perubahan basis yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menghubungkan komposisi peta pada Subbab A dengan koordinat dan perubahan basis. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.2.</p>

  </details>

  <details>
  <summary><h3>C. Restriksi peta pada subruang</h3></summary>

  <p><strong>Catatan:</strong> Mempersempit domain dapat mengubah kernel dan sifat injektif atau surjektif, meskipun rumus peta tidak berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan restriksi peta linear pada subruang dan menentukan citra subruang tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Restriksi mempertahankan aturan pemetaan yang sama, tetapi membatasi masukan pada suatu subruang. Linearitas tetap berlaku karena operasi penjumlahan dan perkalian skalar pada subruang diwarisi dari ruang asal. Citra subruang berada di dalam kodomain peta, tetapi belum tentu merupakan subruang yang sama dengan domain restriksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T: V → W linear dan U ⊆ V merupakan subruang. Restriksi T pada U, ditulis T|<sub>U</sub>: U → W, didefinisikan oleh T|<sub>U</sub>(u) = T(u) untuk setiap u ∈ U. Citra U di bawah T adalah T(U) = {T(u) : u ∈ U}, yang merupakan subruang W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan himpunan masukan U merupakan subruang dari V. Kedua, pertahankan aturan T dan batasi masukan hanya pada unsur U. Ketiga, hitung T(u) untuk u ∈ U dan tentukan himpunan semua hasilnya. Terakhir, periksa apakah citra yang diperoleh berada di dalam kodomain yang dinyatakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan T: ℝ² → ℝ², T(x,y) = (x+y,y), dan U = span{(1,0)}. Langkah 1: Tuliskan setiap unsur U sebagai (t,0), dengan t ∈ ℝ. Langkah 2: Hitung T(t,0) = (t,0). Hasil akhir: T(U) = span{(1,0)} dan T|<sub>U</sub>(t,0) = (t,0). Verifikasi: Untuk t₁,t₂, α,β ∈ ℝ, T|<sub>U</sub>(α(t₁,0)+β(t₂,0)) = (αt₁+βt₂,0) = αT|<sub>U</sub>(t₁,0)+βT|<sub>U</sub>(t₂,0). Latihan: Untuk peta T yang sama, tentukan T(U) jika U = span{(1,1)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Restriksi tidak berarti setiap subruang dipetakan ke dalam dirinya sendiri; citra dapat berada pada subruang lain dari kodomain. Subbab ini tidak membahas peta hasil bagi atau syarat agar suatu peta terdefinisi pada ruang hasil bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Restriksi membantu memeriksa perilaku peta pada bagian tertentu dari domain dan menjadi dasar untuk memahami pemetaan yang melibatkan subruang. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1.</p>

  </details>

  <details>
  <summary><h3>D. Invers fungsi bijektif otomatis linear</h3></summary>

  <p><strong>Catatan:</strong> Linearitas invers harus dibuktikan, bukan diasumsikan hanya dari keberadaan invers sebagai fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa invers dari peta linear bijektif juga merupakan peta linear.</p>

  <h4>Poin bahasan</h4>
  <p>Peta bijektif memberikan tepat satu prapeta bagi setiap unsur kodomain. Keunikan prapeta memungkinkan sifat linear peta asal digunakan untuk membuktikan linearitas invers. Invers fungsi berbeda dari prapeta suatu himpunan, yang dapat berupa himpunan unsur dan tidak harus mendefinisikan fungsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T: V → W bijektif, fungsi invers T⁻¹: W → V memenuhi T⁻¹(T(v)) = v untuk setiap v ∈ V dan T(T⁻¹(w)) = w untuk setiap w ∈ W. Jika T juga linear, maka T⁻¹ linear dan T⁻¹(αw₁ + βw₂) = αT⁻¹(w₁) + βT⁻¹(w₂) untuk w₁,w₂ ∈ W dan α,β ∈ 𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan kebijektifan T untuk memastikan setiap unsur w ∈ W memiliki prapeta tunggal. Kedua, tetapkan x = T⁻¹(w₁) dan y = T⁻¹(w₂). Ketiga, gunakan linearitas T untuk menghitung T(αx+βy). Terakhir, gunakan keunikan prapeta untuk menyimpulkan rumus linearitas T⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Definisikan T: ℝ² → ℝ² dengan T(x,y) = (x+y,y). Langkah 1: Jika (a,b) = T(x,y), maka b = y dan a = x+y, sehingga y = b dan x = a−b. Langkah 2: Peroleh T⁻¹(a,b) = (a−b,b). Hasil akhir: T⁻¹(a,b) = (a−b,b). Verifikasi: T(T⁻¹(a,b)) = T(a−b,b) = (a,b), dan T⁻¹(T(x,y)) = T⁻¹(x+y,y) = (x,y). Latihan: Buktikan bahwa T⁻¹ pada contoh memenuhi T⁻¹(αw₁+βw₂) = αT⁻¹(w₁)+βT⁻¹(w₂) untuk semua w₁,w₂ ∈ ℝ² dan α,β ∈ ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan bahwa invers linear berlaku apabila peta asal linear dan bijektif. Jika peta tidak bijektif, invers sebagai fungsi dari seluruh kodomain ke domain tidak tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Invers linear digunakan untuk menentukan apakah dua ruang berhingga dimensi isomorfik dan untuk membalik perubahan koordinat. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

  <details>
  <summary><h3>E. Kernel komposisi dan relasi citra</h3></summary>

  <p><strong>Catatan:</strong> Keluaran bukan nol dari peta pertama dapat menjadi unsur kernel peta kedua, sehingga kernel komposisi dapat lebih besar daripada kernel peta pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hubungan antara kernel komposisi dan prapeta kernel peta kedua, lalu menggunakannya untuk membandingkan kernel.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu unsur berada dalam kernel komposisi tepat ketika hasil peta pertama berada dalam kernel peta kedua. Karena itu, kernel peta pertama selalu termuat dalam kernel komposisi. Kesamaan kedua kernel tidak berlaku umum dan bergantung pada perilaku peta kedua terhadap citra peta pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T: U → V dan S: V → W linear, ker T = {u ∈ U : T(u) = 0} dan ker S = {v ∈ V : S(v) = 0}. Berlaku ker(S∘T) = T⁻¹(ker S) = {u ∈ U : T(u) ∈ ker S}, dengan T⁻¹(ker S) menyatakan prapeta himpunan, bukan invers fungsi. Selain itu, ker T ⊆ ker(S∘T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan syarat keanggotaan u ∈ ker(S∘T) sebagai S(T(u)) = 0. Kedua, gunakan definisi ker S untuk menyatakan bahwa syarat tersebut setara dengan T(u) ∈ ker S. Ketiga, simpulkan kesamaan ker(S∘T) = T⁻¹(ker S). Terakhir, gunakan T(u) = 0 untuk menunjukkan ker T ⊆ ker(S∘T), lalu periksa apakah ada unsur tambahan yang masuk ke kernel komposisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil T: ℝ² → ℝ², T(x,y) = (x,0), dan S: ℝ² → ℝ, S(a,b) = b. Langkah 1: Ker T = {(x,y) ∈ ℝ² : x = 0} = span{(0,1)}. Langkah 2: Hitung (S∘T)(x,y) = S(x,0) = 0 untuk semua (x,y) ∈ ℝ². Hasil akhir: ker(S∘T) = ℝ², sedangkan ker T = span{(0,1)}, sehingga ker T ⊊ ker(S∘T). Verifikasi: ker S = span{(1,0)}, dan T⁻¹(ker S) = ℝ² karena T(x,y) = (x,0) selalu berada dalam ker S. Latihan: Untuk T(x,y) = (x,0) dan S(a,b) = a, tentukan ker T, ker S, dan ker(S∘T), lalu periksa apakah inklusinya merupakan kesamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kernel komposisi dan inklusi yang selalu berlaku di antara kernel. Kesamaan ker(S∘T) = ker T terjadi tepat ketika setiap u ∈ U yang memenuhi T(u) ∈ ker S juga memenuhi T(u) = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan ini melengkapi pembahasan kernel dan membantu menganalisis bagaimana komposisi memengaruhi banyaknya arah yang dipetakan ke nol. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Isomorfisme dan klasifikasi dimensi hingga</h2></summary>

<p><strong>Catatan:</strong> Membedakan kesamaan objek dari kesamaan struktur dan membangun peta pembanding yang eksplisit.</p>

  <details>
  <summary><h3>A. Definisi dan konstruksi isomorfisme dari basis</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme mengkodekan operasi yang dijaga, bukan sekadar banyak elemen himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan membuktikan bahwa pemetaan yang mengirim suatu basis ke basis lain dengan panjang sama merupakan isomorfisme linear.</p>

  <h4>Poin bahasan</h4>
  <p>Dua ruang vektor harus didefinisikan atas medan yang sama agar pemetaan linear di antara keduanya menjaga operasi skalar yang sama. Jika basis-basisnya berurutan dan memiliki panjang sama, setiap vektor mempunyai koordinat tunggal terhadap basisnya. Koordinat tersebut menentukan perluasan linear secara unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V dan W ruang vektor berdimensi n atas medan 𝔽, dengan basis berurutan B=(b₁,…,bₙ) dan C=(c₁,…,cₙ). Pemetaan T:V→W yang ditentukan oleh T(bᵢ)=cᵢ untuk setiap i dan diperluas secara linear memenuhi T(∑ᵢ₌₁ⁿ aᵢbᵢ)=∑ᵢ₌₁ⁿ aᵢcᵢ. Pemetaan linear disebut isomorfisme jika bijektif; dalam hal ini V dan W disebut isomorfik dan ditulis V≅W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan setiap vektor domain sebagai kombinasi linear tunggal dari basis B. Kedua, definisikan citranya dengan mengganti setiap bᵢ oleh cᵢ dan pertahankan koefisiennya. Ketiga, gunakan rumus tersebut untuk memeriksa linearitas. Keempat, bangun pemetaan balik yang mengirim cᵢ ke bᵢ; kedua komposisi kemudian bertindak sebagai identitas pada basis dan, karena linear, pada seluruh ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil P₁(ℝ), ruang polinomial berderajat paling tinggi satu, dengan basis (1,t), serta ℝ² dengan basis standar (e₁,e₂). Definisikan T(a+bt)=ae₁+be₂=(a,b). Langkah 1: Setiap polinomial di P₁(ℝ) ditulis secara tunggal sebagai a·1+b·t, sehingga T(a+bt)=(a,b). Langkah 2: Pemetaan balik S:ℝ²→P₁(ℝ) diberikan oleh S(x,y)=x+yt, dan S(T(a+bt))=a+bt serta T(S(x,y))=(x,y). Hasil akhir: T merupakan isomorfisme linear dengan invers S. Verifikasi: T(a₁+ b₁t+a₂+b₂t)=(a₁+a₂,b₁+b₂)=T(a₁+b₁t)+T(a₂+b₂t), dan T(λ(a+bt))=λT(a+bt). Latihan: Tuliskan isomorfisme yang mengirim basis (1,t) ke basis ((1,1),(1,−1)) pada ℝ², lalu tentukan citra 2+3t.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ruang vektor berdimensi hingga dan peta linear yang ditentukan oleh citra basis. Pembahasan tidak mencakup klasifikasi ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi ini menggunakan konsep basis dan kebebasan linear, lalu menjadi alat untuk membuktikan klasifikasi ruang berdimensi hingga pada Subbab D. Sumber: Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Konstruksi konkret membedakan pernyataan ada dari pilihan peta tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun isomorfisme antara ruang polinomial berderajat paling tinggi dua dan 𝔽³ dengan menggunakan koefisien terhadap basis baku.</p>

  <h4>Poin bahasan</h4>
  <p>Koefisien suatu polinomial menjadi koordinat terhadap basis (1,t,t²). Pemetaan koefisien bersifat linear karena penjumlahan polinomial dan perkalian skalar dilakukan pada koefisien yang bersesuaian. Setiap tripel di 𝔽³ menentukan tepat satu polinomial, sehingga pemetaan tersebut memiliki invers yang dapat dituliskan secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽, definisikan P₂(𝔽)={a+bt+ct² : a,b,c∈𝔽}. Pemetaan Φ:P₂(𝔽)→𝔽³ yang diberikan oleh Φ(a+bt+ct²)=(a,b,c) disebut pemetaan koefisien terhadap basis (1,t,t²). Inversnya ialah Φ⁻¹(a,b,c)=a+bt+ct².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan polinomial menggunakan koefisien terhadap basis baku. Kedua, periksa bahwa Φ mempertahankan penjumlahan dan perkalian skalar. Ketiga, tunjukkan bahwa Φ injektif dengan memeriksa bahwa Φ(p)=0 mengakibatkan semua koefisien p sama dengan nol. Keempat, untuk setiap (a,b,c)∈𝔽³, bentuk polinomial a+bt+ct²; langkah ini membuktikan bahwa Φ surjektif dan sekaligus memberikan rumus inversnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan pemetaan Φ:P₂(ℝ)→ℝ³ yang mengirim a+bt+ct² ke (a,b,c). Langkah 1: Untuk p(t)=1+2t+3t², diperoleh Φ(p)=(1,2,3). Langkah 2: Terapkan invers untuk memperoleh Φ⁻¹(1,2,3)=1+2t+3t². Hasil akhir: Polinomial 1+2t+3t² berkorespondensi dengan tripel (1,2,3), dan Φ merupakan isomorfisme. Verifikasi: Φ((1+2t+3t²)+(4−t+t²))=(5,1,4)=(1,2,3)+(4,−1,1). Latihan: Tentukan Φ(−2+5t−t²) dan hitung Φ⁻¹(0,−3,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat yang digunakan bergantung pada basis (1,t,t²) yang telah ditetapkan. Subbab ini tidak membahas perubahan koordinat ketika basis polinomial diganti.</p>

  <h4>Keterkaitan</h4>
  <p>Pemetaan ini merupakan contoh langsung hubungan antara basis, koordinat, dan dimensi yang digunakan dalam klasifikasi pada Subbab D. Sumber: Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.C.</p>

  </details>

  <details>
  <summary><h3>C. Subruang ambien besar isomorfik ke koordinat kecil</h3></summary>

  <p><strong>Catatan:</strong> Besar representasi ambien tidak sama dengan dimensi intrinsik ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun isomorfisme antara bidang z=x+y di ℝ³ dan ℝ² serta memeriksa pemetaan baliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu subruang dapat berada di dalam ruang ambien yang berdimensi lebih besar daripada dimensi subruang tersebut. Pada bidang z=x+y, dua koordinat pertama menentukan koordinat ketiga secara tunggal. Karena itu, proyeksi ke dua koordinat pertama dapat dipasangkan dengan pemetaan yang merekonstruksi titik pada bidang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan U={(x,y,z)∈ℝ³ : z=x+y}. Pemetaan Φ:U→ℝ² diberikan oleh Φ(x,y,x+y)=(x,y), dan pemetaan Ψ:ℝ²→U diberikan oleh Ψ(a,b)=(a,b,a+b). Ruang U merupakan subruang ℝ³ karena persamaan z−x−y=0 bersifat homogen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan bahwa setiap unsur U dapat ditulis sebagai (x,y,x+y). Kedua, periksa bahwa proyeksi Φ mempertahankan penjumlahan dan perkalian skalar. Ketiga, periksa bahwa Ψ memiliki nilai di U dengan menguji persamaan koordinatnya. Keempat, hitung Φ∘Ψ dan Ψ∘Φ; jika keduanya identitas pada ruang masing-masing, kedua pemetaan tersebut saling invers dan merupakan isomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil titik (2,3,5)∈U karena 5=2+3. Langkah 1: Terapkan Φ untuk memperoleh Φ(2,3,5)=(2,3). Langkah 2: Terapkan Ψ pada hasil tersebut sehingga Ψ(2,3)=(2,3,5). Hasil akhir: Φ dan Ψ saling invers, sehingga U≅ℝ². Verifikasi: Untuk setiap (a,b)∈ℝ², Φ(Ψ(a,b))=Φ(a,b,a+b)=(a,b), dan untuk setiap (x,y,x+y)∈U, Ψ(Φ(x,y,x+y))=(x,y,x+y). Latihan: Tentukan Φ(−1,4,3) dan gunakan Ψ untuk merekonstruksi titik tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Isomorfisme yang dibangun hanya menghubungkan subruang U dengan ℝ², bukan seluruh ℝ³ dengan ℝ². Subbab ini tidak membahas persamaan umum subruang melalui bentuk matriks atau metode penyelesaian sistem linear.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menghubungkan konsep subruang dengan koordinat dan menunjukkan bahwa dimensi ditentukan oleh struktur ruang, bukan banyaknya koordinat ambien. Sumber: Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi ruang hingga oleh dimensi</h3></summary>

  <p><strong>Catatan:</strong> Teorema menyatakan keberadaan peta, tetapi tugas tetap dapat meminta pilihan peta eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua ruang vektor berdimensi hingga atas medan yang sama isomorfik jika dan hanya jika dimensinya sama.</p>

  <h4>Poin bahasan</h4>
  <p>Isomorfisme mengirim basis domain ke basis kodomain, sehingga banyaknya vektor dalam kedua basis tersebut sama. Sebaliknya, jika dua ruang berdimensi sama, pilih basis untuk masing-masing ruang dan pasangkan vektor-vektor basisnya. Konstruksi dari Subbab A kemudian menghasilkan isomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor V dan W berdimensi hingga atas medan 𝔽, berlaku V≅W jika dan hanya jika dim𝔽V=dim𝔽W. Simbol dim𝔽V menyatakan banyaknya vektor dalam suatu basis V atas 𝔽; nilai ini tidak bergantung pada pilihan basis. Pernyataan tersebut tidak berlaku sebagai klaim umum jika medan skalar kedua ruang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, jika diberikan isomorfisme T:V→W, ambil suatu basis B bagi V dan buktikan bahwa citra T(B) merentang W menggunakan kesurjektifan T. Kedua, buktikan bahwa T(B) bebas linear menggunakan injektivitas T; dengan demikian T(B) merupakan basis W dan dimensinya sama dengan dimensi V. Ketiga, jika dimV=dimW=n, pilih basis berurutan yang masing-masing memiliki n vektor. Keempat, definisikan pemetaan dengan mengirim vektor basis ke vektor basis yang berpasangan dan gunakan Subbab A untuk memperoleh isomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan P₂(ℝ) dan Sym₂(ℝ), yaitu ruang matriks simetris 2×2 berentri real. Langkah 1: Basis P₂(ℝ) adalah (1,t,t²), sehingga dimℝP₂(ℝ)=3. Langkah 2: Setiap matriks di Sym₂(ℝ) berbentuk ((a,b),(b,c)), sehingga basisnya dapat dipilih sebagai ((1,0),(0,0)), ((0,1),(1,0)), dan ((0,0),(0,1)); maka dimℝSym₂(ℝ)=3. Hasil akhir: P₂(ℝ)≅Sym₂(ℝ). Verifikasi: Pemetaan T(a+bt+ct²)=((a,b),(b,c)) linear dan bijektif karena setiap matriks simetris tersebut menentukan tepat satu tripel (a,b,c). Latihan: Bangun isomorfisme eksplisit dari P₂(ℝ) ke ℝ³ dan tentukan citra 2−t+4t².</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema ini berlaku untuk ruang vektor berdimensi hingga atas medan yang sama. Kesamaan dimensi tidak berarti kedua ruang merupakan himpunan yang sama, dan pembahasan ruang berdimensi tak hingga berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini merangkum konstruksi basis pada Subbab A dan contoh koordinat pada Subbab B. Sumber: Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>E. Saksi ketidakisomorfikan dan peta yang salah</h3></summary>

  <p><strong>Catatan:</strong> Dua jenis penolakan ini memerlukan alasan yang berbeda dan tidak boleh dicampur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bukti bahwa dua ruang tidak isomorfik dari bukti bahwa satu kandidat pemetaan bukan isomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang berdimensi hingga atas medan yang sama, perbedaan dimensi membuktikan bahwa tidak ada isomorfisme di antara keduanya. Sebaliknya, kegagalan injektivitas atau kesurjektifan hanya menggugurkan pemetaan tertentu. Kesimpulan tentang semua kemungkinan pemetaan memerlukan alasan yang berlaku bagi pasangan ruang secara keseluruhan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V dan W berdimensi hingga atas medan yang sama, V≇W jika dan hanya jika dimV≠dimW. Suatu pemetaan T:V→W bukan isomorfisme jika T tidak linear atau jika T tidak bijektif; kegagalan satu pemetaan T tidak dengan sendirinya menyatakan V≇W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan kedua ruang menggunakan medan skalar yang sama dan berdimensi hingga. Kedua, hitung dimensinya; jika berbeda, simpulkan bahwa ruang-ruang tersebut tidak isomorfik. Ketiga, jika dimensi sama dan yang diperiksa adalah pemetaan tertentu, uji linearitas, injektivitas, dan kesurjektifannya. Keempat, simpulkan hanya bahwa kandidat tersebut gagal apabila salah satu syarat isomorfisme tidak terpenuhi, kecuali tersedia alasan tambahan untuk menolak semua kandidat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan P₂(ℝ) dengan ℝ², lalu periksa T:ℝ²→ℝ² yang didefinisikan oleh T(x,y)=(x,0). Langkah 1: Basis (1,t,t²) menunjukkan dimℝP₂(ℝ)=3, sedangkan dimℝℝ²=2; karena itu P₂(ℝ)≇ℝ². Langkah 2: Untuk kandidat T, diperoleh T(0,1)=(0,0), padahal (0,1)≠(0,0), sehingga T tidak injektif. Hasil akhir: P₂(ℝ) dan ℝ² tidak isomorfik karena dimensinya berbeda, sedangkan T gagal menjadi isomorfisme pada ℝ² karena tidak injektif. Verifikasi: T(1,0)=(1,0)=T(1,1), dengan (1,0)≠(1,1), sehingga T memang tidak injektif. Latihan: Jelaskan mengapa kegagalan pemetaan S:ℝ²→ℝ², S(x,y)=(x,0), tidak membuktikan bahwa ℝ² tidak isomorfik dengan dirinya sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi hanya menjadi kriteria lengkap untuk isomorfisme bagi ruang berdimensi hingga atas medan yang sama. Subbab ini tidak membahas cara mengklasifikasikan ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan kriteria klasifikasi pada Subbab D dan menghubungkannya dengan pengujian injektivitas serta kesurjektifan pemetaan linear. Sumber: Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5; Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

  <details>
  <summary><h3>F. Isomorfisme memindahkan subruang dan basis</h3></summary>

  <p><strong>Catatan:</strong> Struktur bagian dapat dipindahkan sesudah pembalik yang sah tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa isomorfisme mengirim subruang ke subruang dan mengirim basis subruang tersebut menjadi basis citranya.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas memastikan bahwa citra subruang tertutup terhadap penjumlahan dan perkalian skalar. Jika pemetaan injektif, kebebasan linear suatu basis dipertahankan oleh citra basisnya. Citra basis juga merentang citra subruang karena setiap vektor subruang merupakan kombinasi linear dari vektor-vektor basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T:V→W isomorfisme dan U⊆V subruang. Citra U ditulis T(U)={T(u):u∈U}⊆W. Jika B=(u₁,…,uₖ) merupakan basis U, maka (T(u₁),…,T(uₖ)) merupakan basis T(U), sehingga dimT(U)=dimU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tunjukkan bahwa 0∈T(U) dan bahwa kombinasi linear unsur-unsur T(U) tetap berada di T(U), dengan menggunakan linearitas T dan sifat subruang U. Kedua, nyatakan setiap u∈U sebagai kombinasi linear vektor-vektor basis uᵢ untuk membuktikan bahwa T(uᵢ) merentang T(U). Ketiga, jika ∑ᵢ aᵢT(uᵢ)=0, gunakan linearitas untuk memperoleh T(∑ᵢ aᵢuᵢ)=0. Keempat, injektivitas T memberikan ∑ᵢ aᵢuᵢ=0; kebebasan linear basis U lalu mengakibatkan semua aᵢ=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan isomorfisme Φ:P₂(ℝ)→ℝ³ yang diberikan oleh Φ(a+bt+ct²)=(a,b,c), dan subruang U=span{1,t²}. Langkah 1: Basis U adalah (1,t²), sehingga citra vektor-vektor basisnya ialah Φ(1)=(1,0,0) dan Φ(t²)=(0,0,1). Langkah 2: Untuk α,β∈ℝ, diperoleh Φ(α+βt²)=(α,0,β), sehingga Φ(U)=span{(1,0,0),(0,0,1)}. Hasil akhir: Citra basis U merupakan basis Φ(U), dan dimΦ(U)=2. Verifikasi: Jika r(1,0,0)+s(0,0,1)=(0,0,0), maka (r,0,s)=(0,0,0), sehingga r=s=0; kedua vektor citra bebas linear. Latihan: Tentukan citra subruang span{1+t,t²} di bawah Φ dan nyatakan basis citranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan bahwa citra basis tetap bebas linear memerlukan injektivitas pemetaan; pernyataan tersebut tidak berlaku untuk setiap pemetaan linear. Subbab ini membahas citra subruang, bukan analisis ruang hasil bagi atau ruang dual.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menggunakan isomorfisme dan kebebasan linear untuk memindahkan struktur subruang tanpa mengubah dimensinya. Sumber: Lay, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.B.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ruang quotient dan isomorfisme pertama</h2></summary>

<p><strong>Catatan:</strong> Memberi pengayaan yang menjelaskan hilangnya arah kernel melalui kelas ekuivalensi, bukan sekadar kesamaan angka dimensi.</p>

  <details>
  <summary><h3>A. Kelas v+U dan kesamaan kelas</h3></summary>

  <p><strong>Catatan:</strong> Menyebut kelas secara eksplisit menghindari salah memilih satu wakil sebagai seluruh elemen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan ruang quotient sebagai himpunan kelas ekuivalensi dan menentukan kapan dua wakil menghasilkan kelas yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Misalkan V ruang vektor atas lapangan 𝔽 dan U subruang V. Setiap v∈V menentukan kelas v+U={v+u:u∈U}, sedangkan ruang quotient V/U adalah himpunan semua kelas tersebut. Dua kelas sama tepat ketika selisih wakilnya berada di U, sehingga kelas nol adalah 0+U=U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk v,w∈V, didefinisikan v+U=w+U jika dan hanya jika v−w∈U. Relasi ini merupakan relasi ekuivalensi: setiap vektor berelasi dengan dirinya sendiri, relasi bersifat simetris, dan relasi bersifat transitif. Ruang quotient ditulis V/U={v+U:v∈V}; elemen nolnya adalah 0+U=U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan subruang U⊆V. Berikutnya, bentuk kelas v+U dengan menggabungkan v dengan semua anggota U. Untuk memeriksa apakah v+U=w+U, hitung v−w dan uji apakah hasilnya termasuk U. Terakhir, kenali kelas nol dengan memilih wakil mana pun yang termasuk U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil V=ℝ² dan U=span{(1,0)}. Langkah 1: Kelas (2,3)+U={ (2,3)+(a,0):a∈ℝ }={ (2+a,3):a∈ℝ }. Langkah 2: Kelas (0,3)+U={ (a,3):a∈ℝ }; karena (2,3)−(0,3)=(2,0)∈U, kedua kelas sama. Hasil akhir: (2,3)+U=(0,3)+U, sedangkan kelas nol adalah U={ (a,0):a∈ℝ }. Verifikasi: Setiap anggota kedua kelas memiliki koordinat kedua 3, dan setiap titik (b,3) diperoleh pada kelas pertama dengan memilih a=b−2. Latihan: Untuk U=span{(1,1)}⊆ℝ², tentukan apakah (3,2)+U=(1,0)+U dan nyatakan alasanmu.</p>

  <h4>Batas Cakupan</h4>
  <p>Elemen V/U adalah kelas v+U, bukan satu wakil tertentu; satu kelas dapat memiliki banyak wakil. Konstruksi ini belum dengan sendirinya menetapkan koordinat bagi V/U.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan kelas menjadi dasar untuk membuktikan bahwa operasi quotient pada Subbab B tidak bergantung pada pilihan wakil. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4.</p>

  </details>

  <details>
  <summary><h3>B. Operasi quotient yang tidak bergantung wakil</h3></summary>

  <p><strong>Catatan:</strong> Penutupan U tepat menjadi alasan pilihan wakil tidak memengaruhi hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan membuktikan bahwa penjumlahan serta perkalian skalar pada kelas V/U terdefinisi dengan baik.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi pada V/U diwarisi dari operasi di V dengan menggunakan wakil kelas. Agar hasilnya tidak bergantung pada wakil yang dipilih, perlu dipastikan bahwa perubahan wakil hanya mengubah hasil sebesar anggota U. Sifat tersebut berlaku karena U tertutup terhadap penjumlahan dan perkalian skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk v,w∈V dan a∈𝔽, definisikan (v+U)+(w+U)=(v+w)+U dan a(v+U)=(av)+U. Operasi ini terdefinisi dengan baik apabila penggantian wakil v dan w oleh anggota kelas yang sama tidak mengubah kelas hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, ambil wakil lain v′=v+u dan w′=w+u′, dengan u,u′∈U. Untuk penjumlahan, selisih hasilnya adalah (v′+w′)−(v+w)=u+u′∈U. Untuk perkalian skalar, selisih hasilnya adalah av′−av=au∈U. Karena itu, kelas hasil tidak bergantung pada pilihan wakil, dan aksioma ruang vektor diwarisi dari V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil V=ℝ² dan U=span{(1,0)}. Langkah 1: Jumlahkan wakil (2,3) dan (4,1), sehingga diperoleh (6,4). Langkah 2: Karena (6,4)−(0,4)=(6,0)∈U, wakil (6,4) dan (0,4) menentukan kelas yang sama. Hasil akhir: ((2,3)+U)+((4,1)+U)=(0,4)+U. Verifikasi: Jika wakil pertama diganti dengan (2+a,3) dan wakil kedua dengan (4+b,1), dengan a,b∈ℝ, jumlahnya (6+a+b,4) yang berbeda dari (6,4) sebesar (a+b,0)∈U. Latihan: Untuk U=span{(1,0)}⊆ℝ², hitung 2((1,3)+U) dan nyatakan satu wakil lain bagi hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan operasi pada V/U harus disertai bukti bahwa hasilnya tidak bergantung pada wakil. Pembahasan ini tidak mencakup representasi matriks bagi operasi quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi yang terdefinisi dengan baik memungkinkan peta linear turun melalui quotient pada Subbab C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4.</p>

  </details>

  <details>
  <summary><h3>C. Peta turun melalui quotient</h3></summary>

  <p><strong>Catatan:</strong> Syarat mematikan U adalah uji inti, bukan tambahan opsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat perlu dan cukup agar rumus T̄(v+U)=T(v) mendefinisikan peta linear dari V/U ke W.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu peta linear T:V→W dapat menghasilkan peta pada kelas-kelas V/U jika semua wakil dalam kelas yang sama mempunyai citra yang sama. Kondisi ini terpenuhi tepat ketika U⊆ker T. Peta yang diperoleh memiliki kodomain W, tetapi belum tentu surjektif ke W.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T:V→W linear dan U⊆V subruang. Rumus T̄:V/U→W, T̄(v+U)=T(v), terdefinisi dengan baik jika dan hanya jika U⊆ker T, dengan ker T={v∈V:T(v)=0}. Jika syarat tersebut berlaku, T̄ juga linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, bandingkan wakil v dan v+u, dengan u∈U. Karena T(v+u)=T(v)+T(u), keluaran tidak berubah untuk semua u∈U jika dan hanya jika T(u)=0 untuk semua u∈U. Dengan demikian, uji apakah U⊆ker T. Jika syarat itu terpenuhi, gunakan rumus T̄(v+U)=T(v) dan periksa linearitas menggunakan operasi quotient.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil V=ℝ², W=ℝ, U=span{(1,0)}, dan T(x,y)=y. Langkah 1: Setiap u∈U berbentuk (a,0), sehingga T(a,0)=0 dan U⊆ker T. Langkah 2: Untuk setiap (x,y)∈ℝ², tetapkan T̄((x,y)+U)=y. Hasil akhir: T̄:ℝ²/U→ℝ terdefinisi dengan baik dan linear. Verifikasi: Wakil lain dalam kelas yang sama berbentuk (x+a,y), dengan a∈ℝ, dan T(x+a,y)=y. Latihan: Untuk U yang sama, periksa apakah peta S(x,y)=x dapat turun ke V/U, dan jelaskan hasilnya dengan menguji S(1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat U⊆ker T menjamin peta turun terdefinisi dengan baik, tetapi tidak menjamin peta itu injektif atau surjektif ke W. Penentuan citra dan kernel peta turun dibahas dalam kaitan dengan teorema isomorfisme pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus khusus U=ker T menghasilkan peta bijektif dari quotient ke citra T pada Subbab E. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi quotient dari basis yang diperluas</h3></summary>

  <p><strong>Catatan:</strong> Dimensi quotient menghitung arah yang masih dibedakan setelah U dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menggunakan rumus dim(V/U)=dim V−dim U untuk ruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Mulailah dengan suatu basis bagi subruang U, lalu perluas basis itu menjadi basis V. Kelas-kelas dari vektor tambahan tersebut membentuk basis V/U, sedangkan kelas vektor basis U semuanya menjadi kelas nol. Akibatnya, banyak vektor basis quotient sama dengan selisih dimensi V dan dimensi U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang vektor berdimensi hingga atas 𝔽 dan U⊆V subruang. Jika (u₁,…,uᵣ) adalah basis U yang diperluas menjadi basis V, yaitu (u₁,…,uᵣ,v₁,…,vₛ), maka (v₁+U,…,vₛ+U) adalah basis V/U. Dengan demikian, dim(V/U)=s=dim V−dim U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih basis U dan perluas menjadi basis V. Kedua, ambil kelas dalam V/U dari semua vektor tambahan di luar basis U. Untuk membuktikan kelas-kelas itu merentang, tulis setiap x∈V sebagai kombinasi linear vektor basis V dan ingat bahwa suku dari basis U menjadi kelas nol. Untuk membuktikan kebebasan linear, tunjukkan bahwa kombinasi vektor tambahan yang kelasnya nol harus berada di U; keunikan representasi terhadap basis V memaksa semua koefisiennya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada P₂, ruang polinomial berderajat paling tinggi 2 atas ℝ, definisikan E:P₂→ℝ² dengan E(p)=(p(0),p(1)). Langkah 1: Jika p(t)=a+bt+ct² berada di ker E, maka p(0)=a=0 dan p(1)=b+c=0, sehingga p(t)=c(t²−t) dan ker E=span{t²−t}. Langkah 2: Dim P₂=3 dan dim ker E=1, sehingga dim(P₂/ker E)=3−1=2. Hasil akhir: dim(P₂/ker E)=2, dengan basis quotient dapat dipilih sebagai (1+ker E, t+ker E). Verifikasi: Kelas 1 dan t merentang karena setiap polinom a+bt+ct² berbeda dari a+bt sebesar c(t²−t)∈ker E; keduanya bebas karena α+βt∈ker E hanya jika α=β=0. Latihan: Untuk U=span{(1,1)}⊆ℝ², tentukan dim(ℝ²/U) dan satu basis quotient.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus dimensi ini dibahas untuk V berdimensi hingga; pembuktian menggunakan basis yang dapat diperluas. Dalam quotient, kelas vektor basis U menjadi nol sehingga tidak termasuk basis V/U.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi quotient memberi cara menghitung banyak arah yang tersisa dan mendukung penerapan teorema isomorfisme pertama pada Subbab E. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

  </details>

  <details>
  <summary><h3>E. Teorema isomorfisme pertama dengan peta eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Peta eksplisit memberi informasi lebih kuat daripada kebetulan dua ruang berdimensi sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan membuktikan isomorfisme V/ker T≅im T untuk setiap peta linear T:V→W.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap vektor yang berbeda sebesar unsur kernel memiliki citra yang sama, sehingga T menentukan peta dari kelas-kelas modulo ker T. Peta ini injektif karena hanya kelas nol yang dipetakan ke nol, dan surjektif ke im T karena setiap unsur citra merupakan T(v) untuk suatu v∈V. Hasil tersebut memberikan hubungan struktural antara quotient dan citra peta linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta linear T:V→W, definisikan T̃:V/ker T→im T dengan T̃(v+ker T)=T(v). Teorema isomorfisme pertama menyatakan bahwa T̃ merupakan isomorfisme linear, sehingga V/ker T≅im T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan Subbab C untuk memastikan rumus T̃ terdefinisi dengan baik karena ker T⊆ker T. Kedua, buktikan linearitas dari linearitas T dan operasi quotient. Ketiga, jika T̃(v+ker T)=0, simpulkan bahwa T(v)=0 sehingga v∈ker T dan v+ker T adalah kelas nol; hal ini membuktikan injektivitas. Keempat, untuk setiap y∈im T, pilih v∈V dengan y=T(v), sehingga y=T̃(v+ker T); hal ini membuktikan surjektivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil E:P₂→ℝ², E(p)=(p(0),p(1)). Langkah 1: Untuk p(t)=a+bt+ct², diperoleh E(p)=(a,a+b+c), dan ker E=span{t²−t}. Langkah 2: Untuk setiap (r,s)∈ℝ², polinom p(t)=r+(s−r)t memenuhi E(p)=(r,s), sehingga im E=ℝ². Hasil akhir: P₂/span{t²−t}≅ℝ² melalui p+span{t²−t}↦(p(0),p(1)). Verifikasi: Peta tersebut terdefinisi dengan baik karena dua polinom dalam kelas yang sama berbeda sebesar kelipatan t²−t, yang bernilai nol pada 0 dan 1; peta ini injektif karena ker E tepat span{t²−t}, serta surjektif karena setiap (r,s) memiliki wakil r+(s−r)t. Latihan: Untuk D:P₂→P₁ yang didefinisikan oleh D(p)=p′, tentukan ker D dan nyatakan isomorfisme quotient yang diberikan teorema ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Kodomain isomorfisme adalah im T, bukan seluruh W kecuali T surjektif ke W. Pernyataan isomorfisme ini tidak mensyaratkan V berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menyatukan konstruksi kelas quotient, peta turun, kernel, dan citra yang dibahas pada Subbab A–D. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ruang dual, basis dual, dan annihilator</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlakukan fungsional linear sebagai pembaca koefisien dan membedakannya dari identifikasi yang menggunakan hasil kali dalam.</p>

  <details>
  <summary><h3>A. Fungsional linear dan ruang dual</h3></summary>

  <p><strong>Catatan:</strong> Hasil evaluasi suatu fungsional adalah skalar, tetapi fungsional itu sendiri merupakan pemetaan, bukan skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan ruang dual suatu ruang vektor dan memeriksa bahwa fungsional linear membentuk ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsional linear adalah pemetaan dari ruang vektor ke lapangan skalarnya yang mempertahankan penjumlahan dan perkalian skalar. Penjumlahan fungsional dan perkalian skalar didefinisikan pada setiap masukan, sehingga fungsional nol menjadi unsur nol ruang dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor V atas lapangan 𝔽, ruang dual aljabar V* didefinisikan sebagai L(V,𝔽), yaitu himpunan semua pemetaan linear f:V→𝔽. Operasi pada V* diberikan oleh (f+g)(v)=f(v)+g(v) dan (αf)(v)=αf(v), untuk f,g∈V*, v∈V, dan α∈𝔽; fungsional nol memenuhi 0*(v)=0 untuk setiap v∈V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa setiap fungsional yang dibahas memenuhi f(u+v)=f(u)+f(v) dan f(αv)=αf(v). Kedua, gunakan definisi operasi titik demi titik untuk memeriksa bahwa jumlah dan kelipatan skalar fungsional tetap linear. Ketiga, evaluasi fungsional pada vektor yang diberikan dengan memasukkan koordinat vektor ke dalam rumusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada V=ℝ², definisikan f(x,y)=2x−y dan ambil v=(3,1). Langkah 1: Periksa linearitas, sebab f((x₁,y₁)+(x₂,y₂))=2(x₁+x₂)−(y₁+y₂)=f(x₁,y₁)+f(x₂,y₂). Langkah 2: Hitung f(3,1)=2(3)−1=5. Hasil akhir: f∈(ℝ²)* dan f(3,1)=5. Verifikasi: Untuk setiap α∈ℝ, f(αx,αy)=2αx−αy=αf(x,y). Latihan: Tentukan nilai g(2,−1) untuk g(x,y)=x+3y dan periksa linearitas g.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dual aljabar tanpa mengasumsikan adanya hasil kali dalam atau syarat kontinuitas. Dual ruang berdimensi tak hingga dengan struktur topologi berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Ruang dual menjadi landasan untuk membangun basis dual pada Subbab B dan merupakan ruang pemetaan linear dengan kodomain 𝔽. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.F.</p>

  </details>

  <details>
  <summary><h3>B. Basis dual sebagai pembaca koefisien</h3></summary>

  <p><strong>Catatan:</strong> Evaluasi fungsional basis dual pada vektor basis menghasilkan koefisien yang bersesuaian, satu demi satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk basis dual dari basis terurut suatu ruang vektor berdimensi hingga dan menggunakan fungsionalnya untuk mengambil koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap basis terurut menentukan tepat satu basis dual yang nilainya pada vektor-vektor basis diberikan oleh delta Kronecker. Fungsional basis dual mengambil koefisien koordinat suatu vektor terhadap basis asal. Setiap fungsional pada ruang berdimensi hingga dapat dinyatakan secara tunggal sebagai kombinasi linear fungsional basis dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika B=(b₁,…,bₙ) adalah basis V atas 𝔽, basis dualnya B*=(b¹,…,bⁿ) adalah basis V* yang memenuhi bⁱ(bⱼ)=δᵢⱼ, dengan δᵢⱼ=1 jika i=j dan δᵢⱼ=0 jika i≠j. Untuk v=Σⱼ₌₁ⁿcⱼbⱼ, berlaku bⁱ(v)=cᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan nilai setiap fungsional yang dicari pada semua vektor basis dengan syarat bⁱ(bⱼ)=δᵢⱼ. Kedua, perluas nilai tersebut secara linear ke setiap vektor dalam V. Ketiga, buktikan bahwa fungsional-fungsional itu bebas linear dan merentang V*, atau tunjukkan bahwa setiap f∈V* mempunyai representasi tunggal f=Σⱼ₌₁ⁿf(bⱼ)bʲ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada V=ℝ², ambil basis B=(b₁,b₂), dengan b₁=(1,1) dan b₂=(1,−1). Langkah 1: Untuk (x,y)=c₁b₁+c₂b₂, selesaikan c₁+c₂=x dan c₁−c₂=y sehingga c₁=(x+y)/2 dan c₂=(x−y)/2. Langkah 2: Definisikan b¹(x,y)=(x+y)/2 dan b²(x,y)=(x−y)/2. Hasil akhir: B*=(b¹,b²) adalah basis dual terhadap B. Verifikasi: b¹(1,1)=1, b¹(1,−1)=0, b²(1,1)=0, dan b²(1,−1)=1. Latihan: Bentuk basis dual dari basis ℝ² yang terdiri atas (1,0) dan (1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada ruang berdimensi hingga, sehingga setiap fungsional dapat ditentukan dari nilainya pada basis. Basis dual bergantung pada basis asal yang dipilih.</p>

  <h4>Keterkaitan</h4>
  <p>Basis dual menggunakan koordinat terhadap basis seperti yang dipelajari dalam teori basis dan dimensi, serta menjadi alat untuk menyatakan matriks pemetaan dual pada Subbab C. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6 dan §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Matriks dual sebagai transpose</h3></summary>

  <p><strong>Catatan:</strong> Transpose matriks pemetaan memiliki makna konseptual: fungsional pada keluaran ditarik kembali menjadi fungsional pada masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa matriks pemetaan dual, relatif terhadap basis-basis dual yang sesuai, merupakan transpose matriks pemetaan asal.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap pemetaan linear T:V→W menginduksi pemetaan dual T*:W*→V* melalui komposisi. Arah pemetaan dual berbalik karena fungsional pada W dikomposisikan dengan T untuk menghasilkan fungsional pada V. Evaluasi pada basis-basis dual menunjukkan bahwa entri matriks pemetaan dual diperoleh dengan menukar indeks baris dan kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T∈L(V,W), pemetaan dual T*:W*→V* didefinisikan oleh T*(f)=f∘T, sehingga T*(f)(v)=f(T(v)). Jika B=(b₁,…,bₙ) basis V dan C=(c₁,…,cₘ) basis W, maka [T]_{C←B} berukuran m×n, sedangkan [T*]_{B*←C*} berukuran n×m dan memenuhi [T*]_{B*←C*}=([T]_{C←B})ᵀ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan T(bⱼ)=Σᵢaᵢⱼcᵢ, sehingga aᵢⱼ adalah entri baris i dan kolom j dari [T]_{C←B}. Kedua, evaluasi T*(cⁱ) pada bⱼ dengan menghitung cⁱ(T(bⱼ))=aᵢⱼ. Ketiga, gunakan nilai tersebut sebagai koefisien cⁱ pada ekspansi T*(cⁱ) terhadap B*, lalu simpulkan bahwa matriksnya adalah transpose.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan T:ℝ²→ℝ³ memiliki matriks relatif terhadap basis standar M=[[1,1],[0,1],[0,1]]. Langkah 1: Kolom-kolom M menyatakan T(e₁)=(1,0,0) dan T(e₂)=(1,1,1). Langkah 2: Transpose matriks tersebut adalah Mᵀ=[[1,0,0],[1,1,1]]. Hasil akhir: Matriks T* terhadap basis dual standar adalah Mᵀ. Verifikasi: Jika ε¹, ε², ε³ adalah fungsional koordinat pada ℝ³, maka T*(ε¹)=(1,1), T*(ε²)=(0,1), dan T*(ε³)=(0,1), yang menjadi baris-baris Mᵀ. Latihan: Tentukan matriks pemetaan dual untuk pemetaan dengan matriks [[2,−1],[3,4]] terhadap basis standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Transpose di sini adalah transpose aljabar, bukan transpose konjugat yang digunakan pada adjoint dalam ruang kompleks dengan hasil kali dalam. Rumus matriks berlaku dengan basis domain, kodomain, dan basis dual yang bersesuaian seperti yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan komposisi pemetaan dengan transpose matriks dan menggunakan basis dual dari Subbab B. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.2 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>D. Annihilator subruang dan dimensinya</h3></summary>

  <p><strong>Catatan:</strong> Syarat bahwa suatu fungsional menolkan subruang tidak memerlukan pilihan panjang, sudut, atau hasil kali dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan annihilator suatu subruang dan membuktikan rumus dimensinya untuk ruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Annihilator suatu subruang terdiri atas semua fungsional yang bernilai nol pada setiap vektor subruang tersebut. Dengan memperluas basis subruang menjadi basis seluruh ruang, fungsional basis dual yang berkaitan dengan vektor tambahan membentuk basis annihilator. Akibatnya, dimensi annihilator adalah selisih antara dimensi ruang dan dimensi subruangnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U⊆V, annihilator U adalah U°={f∈V*: f(u)=0 untuk setiap u∈U}. Jika V berdimensi hingga, maka U° adalah subruang V* dan dim U°=dim V−dim U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih basis u₁,…,uₖ untuk U dan perluas menjadi basis V dengan menambahkan vektor vₖ₊₁,…,vₙ. Kedua, bentuk basis dual terhadap basis V tersebut. Ketiga, tunjukkan bahwa fungsional basis dual yang terkait dengan vektor tambahan menolkan seluruh U, bebas linear, dan merentang U°. Keempat, hitung banyaknya fungsional tersebut, yaitu n−k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada V=ℝ³, ambil U=span{(1,1,0)} dan tulis f_{a,b,c}(x,y,z)=ax+by+cz. Langkah 1: Syarat f_{a,b,c}|_U=0 setara dengan f_{a,b,c}(1,1,0)=a+b=0. Langkah 2: Nyatakan b=−a, sehingga f_{a,b,c}(x,y,z)=a(x−y)+cz. Hasil akhir: U°={f_{a,−a,c}:a,c∈ℝ} dan dim U°=2=3−1. Verifikasi: Setiap f_{a,−a,c} bernilai nol pada (t,t,0) untuk setiap t∈ℝ; fungsional f_{1,−1,0} dan f_{0,0,1} bebas linear serta merentang U°. Latihan: Tentukan annihilator dan dimensinya untuk U=span{(1,0,0),(0,1,0)} di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus dimensi dinyatakan untuk ruang berdimensi hingga. Unsur U° adalah fungsional pada V, bukan otomatis vektor yang ortogonal terhadap U; pengertian ortogonal baru tersedia setelah hasil kali dalam ditetapkan.</p>

  <h4>Keterkaitan</h4>
  <p>Annihilator menggunakan basis dual dari Subbab B dan dapat dibandingkan dengan komplemen ortogonal setelah hasil kali dalam dibahas. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.3 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>E. Dual ganda dan evaluasi alami</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan evaluasi alami menuju dual ganda berbeda dari pemilihan basis untuk membentuk dual pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pemetaan evaluasi alami V→V** merupakan isomorfisme jika V berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap v∈V menentukan fungsional pada V* dengan mengevaluasi anggota V* di v. Pemetaan dari vektor ke fungsional tersebut linear dan injektif, sebagaimana dapat dilihat dengan memakai basis dual. Untuk ruang berdimensi hingga, kesamaan dimensi V dan V** kemudian menjamin bahwa pemetaan itu surjektif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual ganda V** didefinisikan sebagai (V*)*. Pemetaan evaluasi alami J:V→V** diberikan oleh J(v)(f)=f(v) untuk setiap v∈V dan f∈V*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa J(v) linear sebagai fungsi dari f dan bahwa J linear sebagai fungsi dari v. Kedua, jika J(v)=0, gunakan basis dual untuk menunjukkan bahwa setiap koordinat v bernilai nol, sehingga v=0 dan J injektif. Ketiga, jika V berdimensi hingga, gunakan dim V**=dim V untuk menyimpulkan bahwa J juga surjektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil V=ℝ², v=(3,1), dan f(x,y)=2x−y. Langkah 1: Gunakan definisi evaluasi alami J(v)(f)=f(v). Langkah 2: Hitung f(3,1)=2(3)−1=5. Hasil akhir: J(3,1)(f)=5. Verifikasi: J(3,1) merupakan fungsional pada V* karena J(3,1)(αf+g)=αf(3,1)+g(3,1). Latihan: Untuk V=ℝ², hitung J(1,−2)(g) jika g(x,y)=x+3y.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan bahwa J surjektif berlaku di sini untuk ruang berdimensi hingga dan tidak boleh digeneralisasi begitu saja ke semua ruang berdimensi tak hingga. Pemetaan J tidak memerlukan pemilihan basis, sedangkan identifikasi sebarang antara V dan V* umumnya memerlukan struktur atau pilihan tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian injektivitas memakai fungsional basis dual dari Subbab B, sedangkan kesimpulan isomorfisme memakai fakta dimensi hingga. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>F. Irisan annihilator dan jumlah subruang</h3></summary>

  <p><strong>Catatan:</strong> Annihilator mengubah jumlah subruang menjadi irisan himpunan fungsional yang menolkan subruang tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan identitas (U+W)°=U°∩W° untuk subruang U dan W dari V.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsional menolkan U+W tepat ketika fungsional itu menolkan setiap unsur U dan setiap unsur W. Salah satu arah diperoleh dengan menuliskan u=u+0 dan w=0+w, sedangkan arah sebaliknya mengikuti linearitas. Identitas ini berlaku untuk annihilator aljabar tanpa memerlukan hasil kali dalam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang U,W⊆V, jumlahnya adalah U+W={u+w:u∈U, w∈W}. Annihilator U° didefinisikan sebagai {f∈V*:f(u)=0 untuk setiap u∈U}; dengan notasi ini, (U+W)°=U°∩W°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, ambil f∈(U+W)° dan gunakan fakta bahwa u=u+0 serta w=0+w untuk membuktikan f(u)=0 dan f(w)=0. Kedua, ambil f∈U°∩W° dan tulis setiap unsur U+W sebagai u+w. Ketiga, gunakan f(u+w)=f(u)+f(w)=0 untuk membuktikan f∈(U+W)°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada ℝ³, ambil U=span{e₁} dan W=span{e₂}, dengan e₁=(1,0,0) dan e₂=(0,1,0). Langkah 1: U+W=span{e₁,e₂}, sehingga unsur-unsurnya berbentuk (x,y,0). Langkah 2: Fungsional f_{a,b,c}(x,y,z)=ax+by+cz menolkan U+W tepat ketika a=0 dan b=0. Hasil akhir: (U+W)°=span{ε³}, dengan ε³(x,y,z)=z, dan dimensinya 1. Verifikasi: U°={f_{0,b,c}:b,c∈ℝ}, W°={f_{a,0,c}:a,c∈ℝ}, sehingga U°∩W°={f_{0,0,c}:c∈ℝ}=(U+W)°. Latihan: Di ℝ³, ambil U=span{e₁} dan W=span{e₂+e₃}; tentukan (U+W)° dan U°∩W°.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas ini membahas jumlah dan irisan annihilator aljabar. Simbol ° tidak berarti komplemen ortogonal, kecuali suatu identifikasi melalui hasil kali dalam telah ditetapkan secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas ini menggunakan definisi annihilator pada Subbab D dan sifat linearitas fungsional pada Subbab A. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.3 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bekal hasil kali dalam real dan ortogonalitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menambahkan struktur pengukuran secara eksplisit sebagai bekal Buku 11 dan tidak menganggap struktur tersebut melekat pada setiap ruang vektor.</p>

  <details>
  <summary><h3>A. Aksioma hasil kali dalam real</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali dalam merupakan pilihan struktur tambahan yang dapat berbeda pada ruang vektor yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah suatu fungsi dua masukan pada ruang vektor real memenuhi aksioma hasil kali dalam.</p>

  <h4>Poin bahasan</h4>
  <p>Hasil kali dalam real memetakan sepasang vektor ke suatu bilangan real dan bersifat linear pada setiap masukan. Hasil kali dalam juga harus simetris dan positif definit, sehingga nilai hasil kali suatu vektor dengan dirinya sendiri positif kecuali untuk vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang vektor real \(V\), hasil kali dalam adalah fungsi \(\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}\) yang memenuhi linearitas pada setiap masukan, simetri \(\langle u,v\rangle=\langle v,u\rangle\), dan kepositifan definit \(\langle v,v\rangle>0\) untuk setiap \(v\in V\) dengan \(v\ne0\). Linearitas berarti \(\langle au+bw,v\rangle=a\langle u,v\rangle+b\langle w,v\rangle\) untuk \(a,b\in\mathbb{R}\) dan \(u,w,v\in V\); berdasarkan simetri, sifat yang sama berlaku pada masukan kedua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan fungsi yang diusulkan beserta domain dan kodomainnya. Kedua, periksa linearitas pada setiap masukan dan simetri untuk semua pasangan vektor. Ketiga, hitung \(\langle v,v\rangle\) dan buktikan bahwa nilainya positif untuk setiap \(v\ne0\), serta nol hanya ketika \(v=0\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(V=\mathbb{R}^2\), definisikan \(\langle(x,y),(a,b)\rangle=2xa+yb\). Langkah 1: Rumus ini linear pada setiap masukan dan simetris karena \(2xa+yb=2ax+by\). Langkah 2: Untuk \(v=(x,y)\), diperoleh \(\langle v,v\rangle=2x^2+y^2\), yang positif jika \((x,y)\ne(0,0)\). Hasil akhir: Fungsi tersebut merupakan hasil kali dalam real, dan \(\langle(1,2),(3,4)\rangle=2(1)(3)+(2)(4)=14\). Verifikasi: Nilai \(2x^2+y^2\) hanya nol apabila \(x=y=0\), sehingga syarat positif definit terpenuhi. Latihan: Periksa apakah \(\langle(x,y),(a,b)\rangle=xa-yb\) merupakan hasil kali dalam real.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hasil kali dalam pada ruang vektor real. Hasil kali dalam pada ruang kompleks, yang melibatkan konjugasi kompleks, tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Aksioma ini menjadi dasar definisi norma dan ortogonalitas pada Subbab B serta membedakan struktur pengukuran dari struktur ruang vektor semata. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>B. Norma dan ortogonalitas dari hasil kali dalam</h3></summary>

  <p><strong>Catatan:</strong> Pilihan hasil kali dalam menentukan ukuran vektor, sehingga panjang tidak dapat disimpulkan hanya dari tampilan koordinatnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan norma dan memeriksa ortogonalitas berdasarkan hasil kali dalam yang diberikan, tanpa mengandaikan penggunaan basis standar.</p>

  <h4>Poin bahasan</h4>
  <p>Norma yang diturunkan dari hasil kali dalam adalah akar kuadrat hasil kali suatu vektor dengan dirinya sendiri. Ortogonalitas ditentukan oleh hasil kali dalam yang bernilai nol, bukan semata-mata oleh bentuk koordinat vektor. Vektor nol ortogonal terhadap setiap vektor, tetapi norma nol hanya dimiliki oleh vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk hasil kali dalam real \(\langle\cdot,\cdot\rangle\) pada \(V\), norma vektor \(v\in V\) didefinisikan sebagai \(\|v\|=\sqrt{\langle v,v\rangle}\), sehingga \(\|v\|^2=\langle v,v\rangle\). Dua vektor \(u,v\in V\) disebut ortogonal, ditulis \(u\perp v\), jika dan hanya jika \(\langle u,v\rangle=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan hasil kali dalam yang telah ditentukan untuk menghitung \(\langle v,v\rangle\). Kedua, ambil akar kuadrat nonnegatif untuk memperoleh \(\|v\|\). Ketiga, hitung \(\langle u,v\rangle\) untuk menguji ortogonalitas dan bedakan hasil tersebut dari pemeriksaan norma, khususnya ketika salah satu vektor adalah vektor nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan hasil kali dalam standar pada \(\mathbb{R}^2\), yaitu \(\langle(x,y),(a,b)\rangle=xa+yb\). Langkah 1: Untuk \(v=(3,4)\), diperoleh \(\|v\|^2=3^2+4^2=25\), sehingga \(\|v\|=5\). Langkah 2: Untuk \(u=(1,1)\) dan \(w=(1,-1)\), diperoleh \(\langle u,w\rangle=1-1=0\). Hasil akhir: \((3,4)\) bernorma \(5\), dan \((1,1)\perp(1,-1)\). Verifikasi: Norma \(5\) tidak negatif dan hasil kali dalam pasangan \(u,w\) memang nol. Latihan: Dengan hasil kali dalam standar, tentukan norma \((5,12)\) dan periksa apakah \((2,1)\perp(1,-2)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menggunakan norma yang berasal dari hasil kali dalam positif definit. Bentuk bilinear yang tidak positif definit tidak menghasilkan norma melalui rumus tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Norma pada subbab ini digunakan untuk normalisasi dan prosedur Gram–Schmidt pada Subbab E, sedangkan ortogonalitas menjadi dasar pembahasan proyeksi pada materi lanjutan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>C. Cauchy–Schwarz dan tanda positif</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian ketaksamaan ini melatih pembaca memisahkan kasus vektor nol sebelum melakukan pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketaksamaan Cauchy–Schwarz dan menjelaskan kapan kesamaan terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan Cauchy–Schwarz membatasi besar hasil kali dalam dua vektor oleh hasil kali norma keduanya. Buktinya menggunakan kepositifan norma kuadrat dan harus menangani vektor nol secara terpisah sebelum pembagian. Kesamaan terjadi tepat ketika kedua vektor bergantung linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap \(u,v\) dalam ruang hasil kali dalam real, berlaku \(|\langle u,v\rangle|^2\leq\|u\|^2\|v\|^2\). Jika \(v\ne0\), kepositifan memberikan \(0\leq\left\|u-\frac{\langle u,v\rangle}{\|v\|^2}v\right\|^2\). Kesamaan dalam ketaksamaan Cauchy–Schwarz berlaku jika dan hanya jika \(u\) dan \(v\) bergantung linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, jika \(v=0\), periksa bahwa kedua ruas ketaksamaan bernilai nol. Kedua, jika \(v\ne0\), gunakan kepositifan norma kuadrat dari \(u-\frac{\langle u,v\rangle}{\|v\|^2}v\). Ketiga, kembangkan kuadrat dengan linearitas dan simetri, lalu susun ulang hasilnya menjadi ketaksamaan Cauchy–Schwarz. Terakhir, periksa kondisi kesamaan dengan menentukan kapan vektor yang normanya dikuadratkan tersebut merupakan vektor nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada hasil kali dalam standar, ambil \(u=(1,2)\) dan \(v=(2,1)\). Langkah 1: Hitung \(\langle u,v\rangle=1(2)+2(1)=4\), sehingga \(|\langle u,v\rangle|^2=16\). Langkah 2: Hitung \(\|u\|^2=1^2+2^2=5\) dan \(\|v\|^2=2^2+1^2=5\), sehingga \(\|u\|^2\|v\|^2=25\). Hasil akhir: \(16\leq25\), sesuai ketaksamaan Cauchy–Schwarz. Verifikasi: Vektor \(u\) dan \(v\) tidak saling merupakan kelipatan skalar, sehingga ketaksamaan berlaku secara ketat. Latihan: Untuk \(u=(1,0)\) dan \(v=(3,4)\), hitung kedua ruas ketaksamaan Cauchy–Schwarz dan tentukan apakah terjadi kesamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian dengan \(\|v\|^2\) hanya dilakukan ketika \(v\ne0\). Subbab ini tidak membahas ketaksamaan pada ruang bernorma umum yang normanya tidak berasal dari hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Ketaksamaan ini mendasari pengukuran sudut dan proyeksi dalam pembahasan hasil kali dalam, serta berkaitan dengan ortogonalitas pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>D. Koordinat terhadap basis ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Koefisien koordinat pada basis ortogonal dapat diperoleh melalui hasil kali dalam yang strukturnya telah dinyatakan secara eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien representasi suatu vektor terhadap basis ortogonal melalui hasil kali dalam.</p>

  <h4>Poin bahasan</h4>
  <p>Basis ortogonal terdiri atas vektor-vektor tak nol yang saling ortogonal. Untuk basis seperti itu, hasil kali dalam dengan satu vektor basis menghilangkan seluruh suku yang berasal dari vektor basis lainnya. Pada basis ortonormal, setiap vektor basis juga bernorma satu sehingga rumus koefisien menjadi lebih sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(\{u_1,\ldots,u_n\}\) adalah basis ortogonal suatu ruang hasil kali dalam real dan \(v=\sum_{i=1}^{n}c_i u_i\). Maka \(c_i=\frac{\langle v,u_i\rangle}{\langle u_i,u_i\rangle}=\frac{\langle v,u_i\rangle}{\|u_i\|^2}\), karena \(u_i\ne0\). Jika basis tersebut ortonormal, berlaku \(\|u_i\|=1\) dan rumusnya menjadi \(c_i=\langle v,u_i\rangle\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan bahwa vektor-vektor basis saling ortogonal dan tidak nol. Kedua, hitung \(\langle v,u_i\rangle\) dan \(\|u_i\|^2\) untuk setiap indeks \(i\). Ketiga, bagi hasil kali dalam dengan norma kuadrat yang bersesuaian untuk memperoleh setiap koefisien. Terakhir, susun kembali kombinasi linear dan periksa bahwa hasilnya sama dengan \(v\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada hasil kali dalam standar di \(\mathbb{R}^2\), ambil \(u_1=(1,1)\), \(u_2=(1,-1)\), dan \(v=(3,1)\). Langkah 1: Karena \(\langle u_1,u_2\rangle=1-1=0\), kedua vektor membentuk basis ortogonal; selain itu, \(\|u_1\|^2=\|u_2\|^2=2\). Langkah 2: Hitung \(c_1=\frac{\langle v,u_1\rangle}{2}=\frac{3+1}{2}=2\) dan \(c_2=\frac{\langle v,u_2\rangle}{2}=\frac{3-1}{2}=1\). Hasil akhir: \(v=2u_1+u_2\), sehingga koordinat \(v\) terhadap basis tersebut adalah \((2,1)\). Verifikasi: \(2(1,1)+(1,-1)=(3,1)=v\). Latihan: Tentukan koordinat \((2,0)\) terhadap basis ortogonal \(\{(1,1),(1,-1)\}\) pada \(\mathbb{R}^2\) dengan hasil kali dalam standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus koefisien ini berlaku langsung untuk basis ortogonal dan tidak berlaku dalam bentuk yang sama untuk basis tidak ortogonal. Representasi lengkap mengandaikan bahwa \(v\) berada dalam ruang yang dibentang oleh basis tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini berbeda dari penghitungan koordinat terhadap basis umum dan menjadi dasar penguraian vektor pada prosedur Gram–Schmidt di Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>E. Gram–Schmidt dan normalisasi yang sah</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian bahwa setiap residu tidak nol merupakan syarat algoritme dan tidak boleh dilewati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis ortogonal, dan kemudian basis ortonormal, dari suatu daftar vektor yang bebas linear.</p>

  <h4>Poin bahasan</h4>
  <p>Prosedur Gram–Schmidt mengurangi komponen setiap vektor yang berada pada arah vektor-vektor ortogonal yang telah dibentuk sebelumnya. Jika masukan bebas linear, setiap residu yang dihasilkan tidak nol dan ruang bentang setiap bagian awal daftar tetap sama. Residu tak nol dapat dinormalisasi untuk menghasilkan basis ortonormal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daftar bebas linear \(v_1,\ldots,v_n\) dalam ruang hasil kali dalam real, definisikan \(u_1=v_1\) dan, untuk \(k\geq2\), \(u_k=v_k-\sum_{j=1}^{k-1}\frac{\langle v_k,u_j\rangle}{\|u_j\|^2}u_j\). Vektor-vektor \(u_1,\ldots,u_n\) saling ortogonal dan membentang ruang yang sama dengan \(v_1,\ldots,v_n\); vektor \(e_k=\frac{u_k}{\|u_k\|}\) kemudian membentuk basis ortonormal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tetapkan \(u_1=v_1\) dan periksa bahwa \(u_1\ne0\). Kedua, untuk setiap \(k\) berikutnya, kurangi \(v_k\) dengan jumlah proyeksinya pada arah \(u_1,\ldots,u_{k-1}\). Ketiga, verifikasi bahwa \(u_k\) ortogonal terhadap setiap \(u_j\) sebelumnya dan bahwa ruang bentang bagian awal tetap sama. Keempat, gunakan kebebasan linear masukan untuk menyimpulkan \(u_k\ne0\), lalu normalisasi dengan membagi \(u_k\) oleh \(\|u_k\|\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada hasil kali dalam standar di \(\mathbb{R}^3\), ambil \(v_1=(1,1,0)\) dan \(v_2=(1,0,1)\). Langkah 1: Tetapkan \(u_1=v_1\), sehingga \(\|u_1\|^2=2\) dan \(\langle v_2,u_1\rangle=1\). Langkah 2: Hitung \(u_2=v_2-\frac{1}{2}u_1=(1,0,1)-(\frac12,\frac12,0)=(\frac12,-\frac12,1)\). Hasil akhir: \(u_1\) dan \(u_2\) ortogonal, dengan \(\|u_2\|^2=\frac14+\frac14+1=\frac32\). Verifikasi: \(\langle u_1,u_2\rangle=\frac12-\frac12=0\), dan \(u_2\ne0\), sehingga normalisasinya sah. Latihan: Terapkan Gram–Schmidt pada \(v_1=(1,0)\) dan \(v_2=(1,1)\) di \(\mathbb{R}^2\) dengan hasil kali dalam standar, lalu tentukan vektor ortonormal yang dihasilkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika daftar masukan bergantung linear, residu dapat bernilai nol dan tidak boleh dinormalisasi. Subbab ini membahas prosedur eksak untuk daftar bebas linear, bukan algoritme numerik seperti pemfaktoran QR atau dekomposisi nilai singular.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur ini menggunakan norma dan ortogonalitas pada Subbab B serta rumus koefisien ortogonal pada Subbab D, dan hasilnya berguna untuk menyusun basis ortonormal dalam pembahasan proyeksi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Komplemen dan proyeksi ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menafsirkan dekomposisi ruang melalui hasil kali dalam yang telah dipilih dan membedakannya dari pelengkap aljabar umum. Seluruh hasil utama di sini berlaku pada ruang hasil kali dalam berdimensi hingga, kecuali jika dinyatakan lain.</p>

  <details>
  <summary><h3>A. Komplemen ortogonal sebagai subruang</h3></summary>

  <p><strong>Catatan:</strong> Kuantor untuk semua anggota U dapat diganti dengan pengujian pada suatu basis U setelah linearitas hasil kali dalam digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa komplemen ortogonal suatu subruang merupakan subruang dan menentukan komplemen tersebut melalui persamaan linear.</p>

  <h4>Poin bahasan</h4>
  <p>Komplemen ortogonal terdiri atas vektor yang ortogonal terhadap setiap anggota subruang yang ditinjau. Karena hasil kali dalam linear pada setiap argumennya untuk ruang real, cukup menguji keortogonalan terhadap semua vektor pada suatu basis subruang. Dimensi ruang ambien dan hasil kali dalam yang dipilih menentukan komplemen ortogonal tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang hasil kali dalam real dan U⊆V subruang. Komplemen ortogonal U didefinisikan sebagai U⊥={v∈V:⟨v,u⟩=0 untuk setiap u∈U}. Himpunan U⊥ merupakan subruang V: ia memuat vektor nol, tertutup terhadap penjumlahan, dan tertutup terhadap perkalian skalar. Jika U=span{u₁,…,uₖ}, maka v∈U⊥ tepat ketika ⟨v,uᵢ⟩=0 untuk i=1,…,k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tentukan suatu basis {u₁,…,uₖ} bagi U. Berikutnya, tuliskan persamaan ⟨v,uᵢ⟩=0 untuk setiap vektor basis uᵢ dan nyatakan persamaan tersebut dalam koordinat v. Selesaikan sistem persamaan linear yang diperoleh untuk menggambarkan semua v∈U⊥. Untuk membuktikan bahwa U⊥ subruang, periksa bahwa vektor nol memenuhi persamaan dan bahwa kombinasi linear vektor yang memenuhi persamaan itu juga memenuhinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan komplemen ortogonal U=span{(1,1,0)} di ℝ³ dengan hasil kali dalam baku. Langkah 1: Misalkan v=(a,b,c)∈ℝ³ dan gunakan basis u₁=(1,1,0) bagi U. Langkah 2: Syarat ⟨v,u₁⟩=0 memberikan a+b=0, sehingga b=−a dan c bebas. Hasil akhir: U⊥={(a,−a,c):a,c∈ℝ}. Verifikasi: Setiap v=(a,−a,c) memenuhi ⟨v,(1,1,0)⟩=a−a=0, dan setiap vektor U merupakan kelipatan (1,1,0). Latihan: Tentukan komplemen ortogonal span{(1,0,1)} di ℝ³ dengan hasil kali dalam baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komplemen ortogonal dalam ruang hasil kali dalam berdimensi hingga, bukan annihilator dalam ruang dual, meskipun kedua pengertian dapat ditulis sebagai himpunan solusi persamaan linear. Pembahasan tentang ruang berdimensi tak hingga memerlukan perhatian pada struktur tambahan dan tidak dicakup di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini menghubungkan hasil kali dalam dengan subruang serta menjadi dasar proyeksi dan dekomposisi pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi dari basis ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi bahwa hasil proyeksi berada di U dan sisanya ortogonal terhadap U memberikan alasan matematis bagi rumus proyeksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan dan membuktikan rumus proyeksi ortogonal ke subruang yang memiliki basis ortogonal.</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi ortogonal suatu vektor ke U harus berada di U, sedangkan selisih antara vektor semula dan proyeksinya harus berada di U⊥. Jika {u₁,…,uₖ} merupakan basis ortogonal U, koefisien setiap komponen proyeksi dapat dihitung secara terpisah. Setiap vektor basis yang digunakan harus tak nol agar penyebut dalam rumus tidak nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V ruang hasil kali dalam real berdimensi hingga, dan {u₁,…,uₖ} basis ortogonal bagi U⊆V dengan uᵢ≠0. Proyeksi ortogonal v∈V ke U didefinisikan oleh p<sub>U</sub>(v)=Σ<sub>i=1</sub><sup>k</sup>(⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩)uᵢ. Rumus ini memenuhi p<sub>U</sub>(v)∈U dan v−p<sub>U</sub>(v)∈U⊥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pilih basis ortogonal tak nol {u₁,…,uₖ} bagi U. Berikutnya, hitung koefisien ⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩ untuk setiap i, lalu kalikan setiap koefisien dengan uᵢ dan jumlahkan hasilnya. Setelah itu, hitung residual r=v−p<sub>U</sub>(v). Periksa bahwa hasil proyeksi merupakan kombinasi linear basis U dan bahwa ⟨r,uᵢ⟩=0 untuk setiap i; kedua pemeriksaan tersebut memastikan r∈U⊥.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan proyeksi v=(3,1,2) ke U=span{(1,1,0)} di ℝ³ dengan hasil kali dalam baku. Langkah 1: Ambil u₁=(1,1,0), sehingga ⟨v,u₁⟩=4 dan ⟨u₁,u₁⟩=2. Langkah 2: Hitung p<sub>U</sub>(v)=(4/2)(1,1,0)=(2,2,0), lalu residual r=v−p<sub>U</sub>(v)=(1,−1,2). Hasil akhir: p<sub>U</sub>(v)=(2,2,0). Verifikasi: Hasil proyeksi berada di U dan ⟨r,u₁⟩=1−1=0, sehingga r∈U⊥. Latihan: Hitung proyeksi (2,0,1) ke span{(1,0,1)} di ℝ³ dengan hasil kali dalam baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus yang diberikan mengandaikan basis ortogonal tersedia; basis umum perlu diortogonalkan terlebih dahulu atau ditangani dengan metode lain. Subbab ini hanya membahas proyeksi pada ruang berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Proses Gram–Schmidt dapat menyediakan basis ortogonal untuk rumus ini, sedangkan dekomposisi ortogonal dibahas pada subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.2; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.2.</p>

  </details>

  <details>
  <summary><h3>C. Peta proyeksi ortogonal dan idempoten</h3></summary>

  <p><strong>Catatan:</strong> Sifat idempoten saja tidak cukup untuk menyimpulkan bahwa suatu peta merupakan proyeksi ortogonal; jenis proyeksi harus ditetapkan dan dibuktikan melalui hasil kali dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan linearitas, sifat idempoten, citra, dan inti peta proyeksi ortogonal.</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi ortogonal ke U mengembalikan setiap vektor U tanpa mengubahnya dan mengirimkan setiap vektor U⊥ ke vektor nol. Peta tersebut linear dan idempoten, yaitu p<sub>U</sub>²=p<sub>U</sub>. Citra p<sub>U</sub> adalah U, sedangkan intinya adalah U⊥.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proyeksi ortogonal p<sub>U</sub>:V→V, berlaku p<sub>U</sub>(v)=p<sub>U</sub>(v)∈U dan v−p<sub>U</sub>(v)∈U⊥. Sifat idempoten berarti p<sub>U</sub>(p<sub>U</sub>(v))=p<sub>U</sub>(v) untuk setiap v∈V. Notasi im(p<sub>U</sub>) menyatakan citra dan ker(p<sub>U</sub>) menyatakan inti peta. Untuk U=span{(1,1)}⊆ℝ², matriks peta dalam basis baku adalah (1/2)[[1,1],[1,1]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, nyatakan proyeksi melalui rumusnya atau matriksnya dan periksa bahwa peta tersebut linear. Berikutnya, buktikan bahwa peta bertindak sebagai identitas pada U; sifat ini menunjukkan bahwa citranya sama dengan U dan bahwa petanya idempoten. Untuk menentukan inti, gunakan karakterisasi p<sub>U</sub>(v)=0 tepat ketika v−p<sub>U</sub>(v)=v∈U⊥. Terakhir, periksa apakah peta memang proyeksi ortogonal, sebab peta idempoten umum tidak harus memiliki inti yang ortogonal terhadap citranya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan citra, inti, dan sifat idempoten proyeksi ortogonal pada U=span{(1,1)}⊆ℝ². Langkah 1: Gunakan matriks P=(1/2)[[1,1],[1,1]], sehingga P(x,y)=((x+y)/2,(x+y)/2). Langkah 2: Citra P adalah span{(1,1)}; persamaan P(x,y)=(0,0) setara dengan x+y=0, sehingga inti P=span{(1,−1)}. Selain itu, P²=(1/4)[[2,2],[2,2]]=P. Hasil akhir: im(P)=span{(1,1)}, ker(P)=span{(1,−1)}, dan P idempoten. Verifikasi: P(3,1)=(2,2), P(2,2)=(2,2), dan (1,1)·(1,−1)=0. Latihan: Tentukan citra dan inti matriks (1/2)[[1,−1],[−1,1]], lalu periksa apakah matriks tersebut idempoten.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas proyeksi ortogonal dan membedakannya dari peta idempoten yang tidak semestinya ortogonal. Kajian umum tentang kesimetrian matriks proyeksi dan proyeksi ke subruang dengan basis tak ortogonal tidak dikembangkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan rumus proyeksi pada subbab B dengan dekomposisi ruang pada subbab D dan membedakannya dari proyeksi aljabar umum. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi V=U⊕U⊥ pada dimensi hingga</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali dalam positif definit menjamin bahwa irisan U dan U⊥ hanya memuat vektor nol, sehingga dekomposisi ortogonal bersifat unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap vektor pada ruang hasil kali dalam berdimensi hingga memiliki dekomposisi unik sebagai jumlah komponen di U dan U⊥.</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi ortogonal menghasilkan penulisan v=p<sub>U</sub>(v)+(v−p<sub>U</sub>(v)) dengan suku pertama di U dan suku kedua di U⊥. Irisan U∩U⊥ hanya berisi vektor nol karena hasil kali dalam bersifat positif definit. Kedua fakta tersebut menghasilkan jumlah langsung V=U⊕U⊥ dan menjamin keunikan setiap dekomposisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang hasil kali dalam real V berdimensi hingga dan subruang U⊆V, berlaku V=U⊕U⊥. Simbol ⊕ menyatakan jumlah langsung: setiap v∈V dapat ditulis secara unik sebagai v=u+w, dengan u∈U dan w∈U⊥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, bentuk p<sub>U</sub>(v) dengan rumus proyeksi ortogonal dan tetapkan u=p<sub>U</sub>(v) serta w=v−p<sub>U</sub>(v). Dengan demikian, u∈U dan w∈U⊥, sehingga V=U+U⊥. Berikutnya, jika x∈U∩U⊥, maka ⟨x,x⟩=0; kepositifan definit mengakibatkan x=0. Karena irisan kedua subruang hanya {0}, jumlahnya langsung dan penulisan setiap vektor bersifat unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: U=span{(1,1,0)}⊆ℝ³, dan v=(3,1,2). Langkah 1: Dari proyeksi pada subbab B, diperoleh p<sub>U</sub>(v)=(2,2,0)∈U. Langkah 2: Hitung v−p<sub>U</sub>(v)=(1,−1,2), dan periksa (1,−1,2)·(1,1,0)=0 sehingga residual berada di U⊥. Hasil akhir: (3,1,2)=(2,2,0)+(1,−1,2), dengan suku pertama di U dan suku kedua di U⊥. Verifikasi: Jika terdapat dua dekomposisi semacam itu, selisih komponen U berada di U∩U⊥={0}; karena itu kedua dekomposisi sama. Latihan: Uraikan (2,0,1) menjadi jumlah vektor di span{(1,1,0)} dan komplemen ortogonalnya di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema ini dinyatakan untuk ruang hasil kali dalam berdimensi hingga. Pada ruang hasil kali dalam berdimensi tak hingga, keberadaan proyeksi ke subruang tidak tertutup tidak dapat disimpulkan tanpa hipotesis tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Dekomposisi ini memperjelas bahwa pelengkap ortogonal yang ditentukan oleh hasil kali dalam berbeda dari pelengkap aljabar yang dapat bergantung pada pilihan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §6.2.</p>

  </details>

  <details>
  <summary><h3>E. Dimensi komplemen dan ortogonal ganda</h3></summary>

  <p><strong>Catatan:</strong> Hasil dimensi mengikuti dekomposisi ortogonal yang telah dibuktikan; kesamaan dimensi saja tidak menggantikan kebutuhan untuk membuktikan inklusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dimensi U⊥ adalah dimensi V dikurangi dimensi U dan bahwa komplemen ortogonal ganda dari U sama dengan U.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi langsung V=U⊕U⊥ memberikan penjumlahan dimensi dim V=dim U+dim U⊥. Setiap u∈U ortogonal terhadap semua vektor U⊥, sehingga U⊆(U⊥)⊥. Kesamaan dimensi kedua subruang kemudian membuktikan kesamaan U=(U⊥)⊥.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika V ruang hasil kali dalam real berdimensi hingga dan U⊆V subruang, maka dim U⊥=dim V−dim U dan (U⊥)⊥=U. Dimensi menyatakan banyaknya vektor dalam suatu basis, sedangkan komplemen ortogonal dihitung terhadap hasil kali dalam yang sama pada kedua operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, gunakan V=U⊕U⊥ untuk memperoleh dim V=dim U+dim U⊥. Berikutnya, untuk setiap u∈U dan w∈U⊥, gunakan simetri hasil kali dalam real untuk mendapatkan ⟨u,w⟩=0; akibatnya u∈(U⊥)⊥. Terakhir, gunakan rumus dimensi untuk memperoleh dim (U⊥)⊥=dim V−dim U⊥=dim U. Inklusi U⊆(U⊥)⊥ bersama kesamaan dimensi memastikan bahwa kedua subruang tersebut sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan U=span{(1,1,0)}⊆ℝ³ dengan hasil kali dalam baku. Langkah 1: Basis U memuat satu vektor tak nol, sehingga dim U=1 dan dim U⊥=3−1=2. Langkah 2: U⊆(U⊥)⊥, sedangkan dim (U⊥)⊥=3−2=1. Hasil akhir: dim U⊥=2 dan (U⊥)⊥=U. Verifikasi: U⊥={(a,−a,c):a,c∈ℝ}; syarat agar (x,y,z) ortogonal terhadap seluruh vektor ini memaksa z=0 dan x=y, sehingga (U⊥)⊥=span{(1,1,0)}=U. Latihan: Tentukan dimensi komplemen ortogonal suatu bidang melalui titik asal di ℝ⁴ dengan hasil kali dalam baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan dimensi dan ortogonal ganda ini menggunakan dimensi hingga serta hasil kali dalam positif definit. Pada dimensi tak hingga, argumen berdasarkan kesamaan dimensi tidak berlaku secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini merangkum konsekuensi dimensi dari dekomposisi pada subbab D dan menjadi landasan bagi kajian lanjutan tentang struktur spektral. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan ortogonalitas bergantung struktur</h3></summary>

  <p><strong>Catatan:</strong> Perubahan hasil kali dalam dapat mengubah komplemen ortogonal dan proyeksi tanpa mengubah ruang vektor maupun subruangnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan komplemen ortogonal suatu subruang untuk dua hasil kali dalam yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Ortogonalitas ditentukan oleh hasil kali dalam yang digunakan, bukan hanya oleh pasangan vektor dan ruang ambien. Hasil kali dalam berbobot positif dapat menghasilkan persamaan ortogonalitas yang berbeda dari hasil kali dalam baku. Karena itu, komplemen dan proyeksi harus dihitung ulang setiap kali struktur hasil kali dalam berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℝ², pertimbangkan hasil kali dalam berbobot ⟨(x,y),(a,b)⟩<sub>W</sub>=2xa+yb. Hasil kali ini positif definit karena ⟨(x,y),(x,y)⟩<sub>W</sub>=2x²+y²>0 untuk setiap (x,y)≠(0,0). Terhadap U=span{(1,1)}, syarat (x,y)∈U⊥<sub>W</sub> adalah 2x+y=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan hasil kali dalam yang berlaku secara eksplisit. Berikutnya, substitusikan vektor umum dari ruang ambien dan suatu basis subruang ke dalam hasil kali tersebut, lalu samakan hasilnya dengan nol. Selesaikan persamaan yang diperoleh untuk menentukan komplemen ortogonal. Jika membandingkan dua hasil kali dalam, ulangi pengujian dengan masing-masing rumus dan jangan menggunakan hasil dari satu rumus untuk menyimpulkan ortogonalitas pada rumus yang lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan ortogonalitas (1,−1) terhadap (1,1) pada hasil kali dalam baku dan hasil kali dalam berbobot ⟨(x,y),(a,b)⟩<sub>W</sub>=2xa+yb. Langkah 1: Pada hasil kali dalam baku, diperoleh (1,−1)·(1,1)=1−1=0. Langkah 2: Pada hasil kali dalam berbobot, diperoleh ⟨(1,−1),(1,1)⟩<sub>W</sub>=2(1)(1)+(−1)(1)=1; sedangkan ⟨(1,−2),(1,1)⟩<sub>W</sub>=2−2=0. Hasil akhir: (1,−1) ortogonal terhadap (1,1) pada hasil kali dalam baku, tetapi tidak pada hasil kali dalam berbobot; sebaliknya, (1,−2) ortogonal terhadap (1,1) pada hasil kali dalam berbobot. Verifikasi: Persamaan komplemen berbobot adalah 2x+y=0, yang dipenuhi oleh (1,−2) dan tidak dipenuhi oleh (1,−1). Latihan: Tentukan komplemen ortogonal span{(1,2)} di ℝ² untuk hasil kali dalam ⟨(x,y),(a,b)⟩=3xa+yb.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perubahan ortogonalitas akibat perubahan hasil kali dalam positif definit, bukan perubahan medan skalar. Pembahasan tentang representasi matriks umum hasil kali dalam berbobot tidak dikembangkan lebih lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membedakan pelengkap aljabar, yang ditentukan oleh struktur linear, dari komplemen ortogonal, yang juga bergantung pada hasil kali dalam. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Tugas integratif ruang dan peta</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji kemampuan pembaca menghubungkan basis, representasi, kernel, image, serat, dan isomorfisme dalam argumen yang menyebutkan secara jelas ruang vektor serta medan skalarnya.</p>

  <details>
  <summary><h3>A. Evaluasi, serat, dan quotient polinomial</h3></summary>

  <p><strong>Catatan:</strong> Berbagai deskripsi peta evaluasi perlu dihubungkan melalui pembuktian, bukan disajikan sebagai hasil yang terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kernel, image, seluruh serat, dan peta quotient dari peta evaluasi yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Peta evaluasi mengirim polinomial ke nilai-nilainya pada titik yang ditentukan. Kernel dan image menguraikan perilaku peta tersebut, sedangkan serat menjelaskan semua polinomial yang memiliki nilai evaluasi sama. Ruang quotient oleh kernel dapat dihubungkan secara alami dengan image peta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(P_2(\mathbb{R})=\{a+bt+ct^2:a,b,c\in\mathbb{R}\}\) dan \(E:P_2(\mathbb{R})\to\mathbb{R}^2\) didefinisikan oleh \(E(p)=(p(0),p(1))\). Kernel \(E\) adalah \(\ker E=\{p\in P_2(\mathbb{R}):E(p)=(0,0)\}\), sedangkan image-nya adalah \(\operatorname{im}E=\{E(p):p\in P_2(\mathbb{R})\}\). Serat di atas \(y\in\mathbb{R}^2\) ialah \(E^{-1}(y)=\{p:E(p)=y\}\), dan \(P_2(\mathbb{R})/\ker E\) menyatakan ruang kelas-kelas sisa modulo \(\ker E\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan \(p=a+bt+ct^2\), sehingga \(E(p)=(a,a+b+c)\). Kedua, selesaikan persamaan \(E(p)=y\) untuk menentukan image dan semua serat, serta selesaikan \(E(p)=(0,0)\) untuk memperoleh kernel. Ketiga, tunjukkan bahwa peta \([p]\mapsto E(p)\) terdefinisi dengan baik dan merupakan isomorfisme dari \(P_2(\mathbb{R})/\ker E\) ke \(\operatorname{im}E\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel, image, dan \(E^{-1}(1,3)\). Langkah 1: Untuk \(p=a+bt+ct^2\), persamaan \(E(p)=(0,0)\) memberikan \(a=0\) dan \(b+c=0\), sehingga \(p=c(t^2-t)\) dan \(\ker E=\operatorname{span}\{t^2-t\}\). Langkah 2: Untuk setiap \((u,v)\in\mathbb{R}^2\), polinomial \(p=u+(v-u)t\) memenuhi \(E(p)=(u,v)\), sehingga \(\operatorname{im}E=\mathbb{R}^2\); persamaan \(E(p)=(1,3)\) memberikan \(a=1\) dan \(b+c=2\). Hasil akhir: \(E^{-1}(1,3)=\{1+2t+s(t^2-t):s\in\mathbb{R}\}\), \(\dim\ker E=1\), dan \(\dim\operatorname{im}E=2\). Verifikasi: \(E(1+2t+s(t^2-t))=(1,3)\) untuk setiap \(s\in\mathbb{R}\), dan peta \([p]\mapsto E(p)\) adalah isomorfisme \(P_2(\mathbb{R})/\ker E\cong\mathbb{R}^2\). Latihan: Tentukan \(E^{-1}(2,5)\), lalu verifikasi bahwa dimensinya sebagai serat afin ditentukan oleh \(\dim\ker E\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi pada dua titik untuk polinomial berderajat paling tinggi dua serta konsekuensi linear-aljabarnya. Turunan dan integral polinomial tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel dan image menjadi dasar untuk memahami serat dan isomorfisme quotient, sedangkan representasi dalam basis standar memperjelas perhitungan peta. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.5.</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme polinomial dan matriks simetris</h3></summary>

  <p><strong>Catatan:</strong> Struktur yang dipertahankan harus disebutkan agar isomorfisme ruang vektor tidak keliru dianggap sebagai isomorfisme aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun isomorfisme eksplisit antara ruang polinomial dan ruang matriks simetris, lalu memeriksa peta dan pembaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap polinomial di \(P_2(\mathbb{R})\) ditentukan oleh tiga koefisien. Setiap matriks simetris berukuran \(2\times2\) juga ditentukan oleh tiga entri bebas. Pencocokan koefisien dengan entri tersebut menghasilkan isomorfisme ruang vektor, tetapi tidak dengan sendirinya mempertahankan perkalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan \(\operatorname{Sym}_2(\mathbb{R})=\{A\in\mathbb{R}^{2\times2}:A^{\mathsf T}=A\}\). Definisikan \(\Phi:P_2(\mathbb{R})\to\operatorname{Sym}_2(\mathbb{R})\) dengan \(\Phi(a+bt+ct^2)=\begin{bmatrix}a&b\\b&c\end{bmatrix}\). Peta ini dipandang sebagai peta ruang vektor atas medan \(\mathbb{R}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa bahwa penjumlahan polinomial dan perkalian skalar diterjemahkan menjadi operasi yang sama pada entri matriks. Kedua, tentukan pembalik dengan membaca entri: \(\Phi^{-1}\bigl(\begin{bmatrix}x&y\\y&z\end{bmatrix}\bigr)=x+yt+zt^2\). Ketiga, verifikasi kedua komposisi \(\Phi^{-1}\circ\Phi\) dan \(\Phi\circ\Phi^{-1}\) sebagai peta identitas pada domain masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung citra \(p(t)=1+2t+3t^2\) dan citra balik matriks \(\begin{bmatrix}4&-1\\-1&2\end{bmatrix}\). Langkah 1: Masukkan koefisien \(a=1\), \(b=2\), dan \(c=3\) ke definisi \(\Phi\). Langkah 2: Baca entri \(x=4\), \(y=-1\), dan \(z=2\) pada matriks untuk menerapkan \(\Phi^{-1}\). Hasil akhir: \(\Phi(p)=\begin{bmatrix}1&2\\2&3\end{bmatrix}\) dan \(\Phi^{-1}\bigl(\begin{bmatrix}4&-1\\-1&2\end{bmatrix}\bigr)=4-t+2t^2\). Verifikasi: Menerapkan \(\Phi^{-1}\) pada \(\Phi(p)\) menghasilkan \(1+2t+3t^2\), sedangkan menerapkan \(\Phi\) pada \(4-t+2t^2\) menghasilkan matriks semula. Latihan: Buktikan bahwa \(\Phi\) linear dan tentukan citra basis \(\{1,t,t^2\}\) dari \(P_2(\mathbb{R})\).</p>

  <h4>Batas Cakupan</h4>
  <p>Isomorfisme ini hanya menyatakan kesesuaian sebagai ruang vektor. Peta \(\Phi\) tidak dinyatakan mempertahankan perkalian polinomial ataupun perkalian matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan konsep basis, dimensi, dan peta linear pada dua jenis objek yang berbeda. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.6 dan §2.1.</p>

  </details>

  <details>
  <summary><h3>C. Tiga subruang dan jebakan irisan sepasang</h3></summary>

  <p><strong>Catatan:</strong> Contoh tiga subruang menunjukkan bahwa syarat irisan nol untuk setiap pasangan belum cukup untuk menjamin jumlah langsung tiga subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan dengan contoh bahwa irisan sepasang yang nol tidak menjamin jumlah langsung untuk tiga subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah beberapa subruang disebut langsung apabila setiap vektor dalam jumlah tersebut memiliki representasi sebagai jumlah komponen yang tunggal. Untuk tiga subruang, pemeriksaan irisan setiap pasangan saja tidak menjamin ketunggalan tersebut. Relasi yang melibatkan ketiga subruang dapat menggagalkan sifat jumlah langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam \(\mathbb{R}^2\), dengan basis standar \(e_1=(1,0)\) dan \(e_2=(0,1)\), tetapkan \(L_1=\operatorname{span}\{e_1\}\), \(L_2=\operatorname{span}\{e_2\}\), dan \(L_3=\operatorname{span}\{e_1+e_2\}\). Jumlah \(L_1+L_2+L_3\) disebut langsung jika dari \(u_1+u_2+u_3=0\), dengan \(u_i\in L_i\), selalu mengikuti \(u_1=u_2=u_3=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, periksa irisan setiap pasangan dengan menggunakan fakta bahwa ketiga garis tersebut memiliki arah yang berbeda. Kedua, tuliskan relasi \(e_1+e_2-(e_1+e_2)=0\) dengan satu suku dari masing-masing subruang. Ketiga, gunakan relasi nontrivial itu untuk menyimpulkan bahwa jumlahnya tidak langsung, lalu bandingkan dimensinya dengan jumlah dimensi masing-masing subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa irisan pasangan dan jumlah ketiga garis \(L_1,L_2,L_3\) tersebut. Langkah 1: Karena arah \(e_1\), \(e_2\), dan \(e_1+e_2\) tidak sekelipatan satu sama lain, diperoleh \(L_1\cap L_2=L_1\cap L_3=L_2\cap L_3=\{0\}\). Langkah 2: Relasi \(e_1+e_2-(e_1+e_2)=0\) memiliki suku-suku nonnol yang masing-masing berada di \(L_1,L_2,L_3\), sehingga representasi nol sebagai jumlah komponen tidak tunggal. Hasil akhir: \(L_1+L_2+L_3=\mathbb{R}^2\) berdimensi \(2\), bukan jumlah dimensi \(1+1+1=3\), dan jumlah ketiga subruang itu tidak langsung. Verifikasi: Vektor \(e_1+e_2\) dapat ditulis sebagai \(e_1+e_2\) dan juga sebagai \(0+0+(e_1+e_2)\), dengan pembagian komponen yang berbeda. Latihan: Berikan syarat yang melibatkan \(u_1,u_2,u_3\) dan setara dengan jumlah langsung \(L_1+L_2+L_3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas syarat jumlah langsung untuk sejumlah kecil subruang dan satu contoh penyangkal di \(\mathbb{R}^2\). Rumus dimensi untuk jumlah dua subruang tidak boleh diterapkan berulang kali tanpa memeriksa kondisi yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Ketunggalan representasi dalam jumlah langsung berkaitan erat dengan kebebasan linear dan dimensi. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §1.3 dan §1.6.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dengan basis perantara berbeda</h3></summary>

  <p><strong>Catatan:</strong> Label basis pada setiap ruang dapat mendeteksi kesalahan komposisi yang tidak terlihat hanya dari kesesuaian ukuran matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan matriks perubahan koordinat yang diperlukan ketika matriks peta pada komposisi menggunakan basis perantara yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks peta bergantung pada basis yang dipilih di domain dan kodomain. Dalam komposisi, basis kodomain peta pertama harus diselaraskan dengan basis domain peta kedua. Matriks perubahan koordinat menghubungkan kedua deskripsi koordinat tersebut sebelum perkalian matriks dilakukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta linear \(T:U\to V\) dan \(S:V\to W\), tulis \([T]_{C\leftarrow A}\) untuk matriks \(T\) dengan basis \(A\) di \(U\) dan basis \(C\) di \(V\). Jika \(C'\) adalah basis lain di \(V\), maka \([S\circ T]_{D\leftarrow A}=[S]_{D\leftarrow C'}P_{C'\leftarrow C}[T]_{C\leftarrow A}\), dengan \(P_{C'\leftarrow C}\) mengubah koordinat terhadap \(C\) menjadi koordinat terhadap \(C'\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, catat basis domain dan kodomain pada setiap matriks peta. Kedua, tentukan matriks perubahan koordinat dari basis keluaran peta pertama ke basis masukan peta kedua. Ketiga, kalikan matriks dalam urutan yang sesuai dengan urutan komposisi, lalu uji hasilnya pada suatu vektor untuk memastikan bahwa koordinat dan basisnya konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan \(V=\mathbb{R}^2\), \(T=I:V\to V\), \(S(x,y)=x\), dan \(B=((1,1),(1,-1))\). Gunakan basis standar untuk masukan \(T\), basis \(B\) untuk keluaran \(T\) sekaligus masukan \(S\), serta basis standar \(\{1\}\) untuk keluaran \(S\). Langkah 1: Karena koordinat terhadap basis \(B\) diperoleh dengan mengalikan invers matriks kolom \(B\), diperoleh \([T]_{B\leftarrow\mathrm{standar}}=\tfrac12\begin{bmatrix}1&1\\1&-1\end{bmatrix}\), sedangkan \([S]_{\mathrm{standar}\leftarrow B}=\begin{bmatrix}1&1\end{bmatrix}\). Langkah 2: Matriks perubahan koordinat dari \(B\) ke \(B\) adalah \(P_{B\leftarrow B}=I_2\), sehingga matriks komposisi dihitung sebagai \(\begin{bmatrix}1&1\end{bmatrix}I_2\,\tfrac12\begin{bmatrix}1&1\\1&-1\end{bmatrix}\). Hasil akhir: \([S\circ T]_{\mathrm{standar}\leftarrow\mathrm{standar}}=\begin{bmatrix}1&0\end{bmatrix}\). Verifikasi: Untuk \((x,y)\in\mathbb{R}^2\), komposisi langsung memberi \(S(T(x,y))=S(x,y)=x\), sesuai dengan matriks \(\begin{bmatrix}1&0\end{bmatrix}\). Latihan: Ubah basis masukan \(S\) menjadi basis standar dan jelaskan bagaimana matriks transisi yang berbeda memastikan komposisi tetap sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komposisi peta linear dan perubahan koordinat di antara dua basis pada ruang perantara yang sama. Perkalian matriks tanpa pemeriksaan basis tidak cukup untuk membuktikan bahwa matriks tersebut mewakili komposisi yang dimaksud.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan basis menghubungkan representasi matriks dengan peta linear yang tidak bergantung pada pilihan koordinat. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4 dan §4.7; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2022), §2.3 dan §2.5.</p>

  </details>

  <details>
  <summary><h3>E. Audit klaim universal dengan bukti dan penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Audit klaim memerlukan alasan matematis untuk setiap penilaian, bukan hanya jawaban benar atau salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengujian pada contoh dari bukti atau penyangkal yang memadai untuk klaim universal tentang ruang dan peta.</p>

  <h4>Poin bahasan</h4>
  <p>Klaim tentang sifat peta harus menyatakan domain, kodomain, medan, dan kuantor yang digunakan. Contoh yang memenuhi sebagian syarat tidak dengan sendirinya membuktikan klaim universal. Penyangkal yang memenuhi seluruh hipotesis tetapi menggagalkan kesimpulan cukup untuk menunjukkan bahwa klaim tersebut salah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta \(T:V\to W\) linear jika \(T(u+v)=T(u)+T(v)\) dan \(T(\lambda v)=\lambda T(v)\) untuk semua \(u,v\in V\) dan \(\lambda\in\mathbb{F}\). Peta injektif berarti \(T(u)=T(v)\) mengakibatkan \(u=v\), sedangkan peta surjektif berarti setiap \(w\in W\) memiliki prapeta di \(V\). Operator \(P:V\to V\) disebut idempoten jika \(P^2=P\), dan disebut proyeksi ortogonal apabila, selain idempoten, proyeksi tersebut ortogonal terhadap hasil kali dalam yang ditetapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, tuliskan klaim sebagai pernyataan dengan hipotesis dan kesimpulan yang eksplisit. Kedua, untuk membantahnya, pilih objek yang memenuhi hipotesis tetapi tidak memenuhi kesimpulan, lalu hitung sifat yang diperlukan secara langsung. Ketiga, jika klaim salah, rumuskan versi yang benar dengan hipotesis yang cukup dan buktikan versi tersebut dari definisi atau teorema yang berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa tiga klaim berikut, yaitu bahwa operator \(M:\mathbb{R}[t]\to\mathbb{R}[t]\) dengan \(M(p)=tp\) selalu surjektif jika injektif, bahwa \(f:\mathbb{R}\to\mathbb{R}\) dengan \(f(x)=x^2\) linear karena \(f(0)=0\), dan bahwa \(P:\mathbb{R}^2\to\mathbb{R}^2\) dengan \(P(x,y)=(x-y,0)\) merupakan proyeksi ortogonal standar. Langkah 1: Jika \(M(p)=0\), maka \(tp=0\) sebagai polinomial, sehingga \(p=0\); tetapi persamaan \(M(p)=1\) tidak mempunyai solusi polinomial. Langkah 2: Untuk \(f\), hitung \(f(1+1)=4\), sedangkan \(f(1)+f(1)=2\); untuk \(P\), hitung \(P(x-y,0)=(x-y,0)=P(x,y)\), sehingga \(P^2=P\), tetapi matriksnya \(\begin{bmatrix}1&-1\\0&0\end{bmatrix}\) tidak simetris. Hasil akhir: \(M\) injektif tetapi tidak surjektif, \(f\) tidak linear, dan \(P\) idempoten tetapi bukan proyeksi ortogonal terhadap hasil kali dalam standar. Verifikasi: Ketidakadaan prapeta bagi polinomial \(1\) membuktikan \(M\) tidak surjektif, kegagalan sifat penjumlahan membuktikan \(f\) tidak linear, dan matriks proyeksi ortogonal pada ruang hasil kali dalam standar harus simetris. Latihan: Tunjukkan bahwa setiap peta linear \(T:V\to W\) yang memiliki kernel \(\{0\}\) adalah injektif, dan berikan alasan mengapa hal itu saja tidak menjamin surjektivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menilai klaim dasar tentang linearitas, injektivitas, surjektivitas, dan proyeksi pada ruang yang dinyatakan. Definisi ruang, medan, dan hasil kali dalam tidak boleh diubah secara diam-diam untuk membenarkan klaim.</p>

  <h4>Keterkaitan</h4>
  <p>Audit klaim memakai definisi kernel, peta linear, dan proyeksi untuk membangun bukti maupun penyangkal yang tepat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §4.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A dan §6.C.</p>

  </details>

</details>
