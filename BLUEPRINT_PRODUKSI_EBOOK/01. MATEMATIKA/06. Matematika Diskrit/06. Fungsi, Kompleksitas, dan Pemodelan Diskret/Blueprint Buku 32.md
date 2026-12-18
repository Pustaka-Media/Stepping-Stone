<h1>Asimptotik dan Notasi Besar-O</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> notasi asimptotik sebagai gambaran laju tumbuh dan gagasan kompleksitas dasar — notasi O (batas atas), &Omega; (batas bawah), &Theta; (batas ketat), o dan &omega; (batas tegas), aturan penyederhanaan, urutan laju tumbuh fungsi umum, metode limit untuk perbandingan, pemodelan jumlah langkah dasar, serta notasi asimptotik pada rekursi dan kajian kasus pemilihan cara hitung. Analisis program serta algoritma nyata menjadi milik cabang Ilmu Komputer, analisis kompleksitas lanjut dan P–NP menjadi milik jenjang lanjut, dan teori barisan serta konvergensi menjadi milik cabang Kalkulus/Analisis Real.</p>

<p><strong>Sumber Utama:</strong> (1) Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed.), MIT Press, Ch. 3.1–3.2 — https://www.youseficlass.ir/wp-content/uploads/2023/07/Introduction.to_.Algorithms.4th.Leiserson.Stein_.Rivest.Cormen.MIT_.Press_.9780262046305.EBooksWorld.ir_.pdf; (2) Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed.), Addison-Wesley, Ch. 9.1–9.2 — https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Misc/Concrete%20Mathematics%20-%20A%20Foundation%20for%20Computer%20Science.pdf; (3) Rosen, K. H. (2012), <em>Discrete Mathematics and Its Applications</em> (7th ed.), McGraw-Hill, Ch. 3.2 — https://faculty.ksu.edu.sa/sites/default/files/mcgraw.hill_.discrete.mathematics.and_.its_.applications.7th.edition.jun_.2011_1.pdf.</p>

<details>
<summary><h2>Bab 1: Gagasan Laju Tumbuh Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perbandingan laju tumbuh fungsi sebagai dasar untuk memahami efisiensi secara asimptotik. Pembahasan dibatasi pada fungsi bernilai non-negatif untuk masukan bulat positif; analisis program nyata, kompleksitas lanjut, dan teori konvergensi tidak dibahas.</p>
  <details>
  <summary><h3>A. Mengapa Perilaku untuk n Besar Menentukan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa laju pertumbuhan, bukan waktu pada satu ukuran masukan, menjadi fokus gambaran efisiensi asimptotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa pertumbuhan jumlah langkah ketika ukuran masukan meningkat membantu membandingkan skala kerja, tanpa mengklaim waktu aktual sebuah program.</p>
  <h4>Poin bahasan</h4><p>Ukuran masukan dinyatakan dengan n. Perbandingan untuk n besar menonjolkan perbedaan laju pertumbuhan, sementara biaya perangkat keras, bahasa pemrograman, dan konstanta implementasi tidak menjadi fokus utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f(n) dapat memodelkan jumlah operasi dasar untuk ukuran masukan n. Perilaku asimptotik merangkum hubungan pertumbuhan fungsi saat n meningkat, dengan mengabaikan pengaruh yang tidak mengubah kelas pertumbuhannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan dua model f dan g, periksa nilai keduanya pada ukuran yang sama, lalu kaji apakah rasio f(n)/g(n) tetap terbatas, menuju nol, atau tumbuh tanpa batas. Kesimpulan tentang laju tumbuh tidak dengan sendirinya menentukan waktu aktual pada masukan kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan model n dan n² pada n = 10 dan n = 100. Nilainya berturut-turut 10 dan 100 untuk n, serta 100 dan 10.000 untuk n². Jelaskan mengapa selisih relatifnya meningkat ketika n bertambah.</p>
  <h4>Batas Cakupan</h4><p>Contoh berupa model fungsi, bukan pengukuran atau analisis program nyata. Analisis algoritma konkret dan model biaya implementasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Gagasan laju tumbuh menjadi landasan untuk notasi asimptotik dan perbandingan fungsi. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa fungsi dengan laju tumbuh lebih lambat selalu lebih cepat untuk setiap n. Kesimpulan asimptotik berlaku untuk perilaku ketika n cukup besar, bukan untuk semua ukuran masukan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Tabel Numerik f(n) untuk n = 10, 100, 1000</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan tabel nilai fungsi untuk memperlihatkan perbedaan pertumbuhan secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan membandingkan nilai beberapa fungsi pada ukuran masukan yang sama.</p>
  <h4>Poin bahasan</h4><p>Contoh fungsi yang dibandingkan ialah f(n) = n, g(n) = n log₂ n, dan h(n) = n². Logaritma berbasis 2 dipilih untuk menghitung nilai numerik; pemilihan basis tetap tidak mengubah kelas laju tumbuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n bilangan bulat positif, tabel nilai mencatat hasil evaluasi setiap fungsi pada n yang sama. Nilai n log₂ n pada tabel dibulatkan sampai tiga angka di belakang koma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap fungsi dengan mengganti n menggunakan 10, 100, dan 1000. Hasilnya: n = 10, 100, 1000; n log₂ n ≈ 33,219, 664,386, 9965,784; n² = 100, 10.000, 1.000.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan membandingkan kolom n = 1000, urutkan nilai ketiga fungsi dari yang terkecil ke terbesar. Periksa bahwa log₂ 1000 ≈ 9,966, sehingga 1000 log₂ 1000 ≈ 9965,784.</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya memperlihatkan nilai pada tiga masukan dan tidak membuktikan sendiri hubungan asimptotik untuk semua n.</p>
  <h4>Keterkaitan</h4><p>Tabel numerik memberi intuisi awal sebelum hubungan pertumbuhan dinyatakan secara formal. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan urutan laju tumbuh hanya dari beberapa nilai tabel. Nilai numerik membantu membangun intuisi, sedangkan klasifikasi asimptotik memerlukan definisi atau argumen matematis.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Konstanta Pengali dan Suku Berderajat Rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyederhanaan bentuk fungsi polinomial dalam gambaran laju tumbuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi suku yang menentukan laju tumbuh polinomial serta memahami peran konstanta pengali.</p>
  <h4>Poin bahasan</h4><p>Untuk polinomial dengan koefisien utama positif, suku berderajat tertinggi menentukan kelas pertumbuhan. Konstanta pengali positif mengubah skala nilai, tetapi tidak mengubah kelas asimptotik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(n) = aₖnᵏ + aₖ₋₁nᵏ⁻¹ + ⋯ + a₀, dengan aₖ &gt; 0 dan k bilangan bulat non-negatif, maka f(n) = Θ(nᵏ) untuk n bilangan bulat positif yang cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk polinomial tersebut, suku-suku berderajat di bawah k dapat dibatasi oleh konstanta kali nᵏ untuk n ≥ 1. Karena itu terdapat konstanta positif c₁ dan c₂ serta bilangan bulat positif n₀ sehingga c₁nᵏ ≤ f(n) ≤ c₂nᵏ untuk semua n ≥ n₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = 3n² + 5n + 7 dan n ≥ 1, berlaku 3n² ≤ f(n) ≤ 15n². Batas atas benar karena 5n ≤ 5n² dan 7 ≤ 7n², sehingga f(n) ≤ 3n² + 12n² = 15n². Maka f(n) = Θ(n²).</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan ini diterapkan pada fungsi polinomial dengan koefisien utama positif. Fungsi yang melibatkan pembatalan suku atau domain berbeda memerlukan pemeriksaan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Aturan suku dominan dan konstanta pengali digunakan saat menyederhanakan perbandingan asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku berderajat rendah sebelum memastikan suku berderajat tertinggi tidak saling membatalkan, atau menyatakan Θ tanpa memastikan batas atas dan bawah positif.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Konstanta Tetap Relevan pada n Kecil (Titik Silang)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa konstanta dapat memengaruhi perbandingan pada masukan kecil meskipun tidak mengubah kelas pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami titik silang dua model dan membedakan perbandingan pada ukuran tertentu dari perbandingan asimptotik.</p>
  <h4>Poin bahasan</h4><p>Jika f(n) = an + b dan g(n) = cn + d, titik silang diperoleh dengan menyelesaikan persamaan an + b = cn + d. Konstanta dapat menentukan fungsi mana yang lebih kecil sebelum titik silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang adalah nilai n yang membuat dua fungsi bernilai sama. Untuk fungsi linear dengan kemiringan berbeda, titik silang diperoleh dari n = (d − b)/(a − c), selama a ≠ c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n) = 100n + 1000 dan g(n) = 2n², persamaan kesamaan ialah 100n + 1000 = 2n², atau n² − 50n − 500 = 0. Akar positifnya adalah n = 25 + 15√5 ≈ 58,541; untuk bilangan bulat n, f(n) &gt; g(n) sampai n = 58 (f(58)=6800 &gt; g(58)=6728) dan g(n) &gt; f(n) mulai n = 59 (f(59)=6900 &lt; g(59)=6962).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa pada n = 10: f(10) = 2000 dan g(10) = 200. Pada n = 100: f(100) = 11.000 dan g(100) = 20.000. Jelaskan mengapa perbandingan berubah setelah titik silang.</p>
  <h4>Batas Cakupan</h4><p>Titik silang dalam contoh membandingkan dua model fungsi, bukan waktu pelaksanaan program. Nilai konstanta pada model nyata harus diperoleh dari konteks yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Perbandingan fungsi dan konstanta mendasari penggunaan batas asimptotik, yang berfokus pada n cukup besar. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa kelas pertumbuhan yang lebih rendah menjamin nilai lebih kecil pada setiap n. Konstanta dan suku tambahan dapat membuat urutan nilai berbeda pada masukan kecil.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Pertumbuhan Diskret vs Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan domain masukan diskret yang digunakan dalam buku dari perluasan fungsi ke variabel kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa model pertumbuhan dalam pembahasan dasar menggunakan ukuran masukan bulat, sementara perhitungan kontinu dapat membantu membandingkan fungsi tertentu.</p>
  <h4>Poin bahasan</h4><p>Fungsi diskret dievaluasi pada bilangan bulat positif n. Fungsi kontinu dapat dievaluasi pada bilangan real dalam domainnya. Untuk fungsi yang terdefinisi pada kedua domain, nilai pada bilangan bulat tetap dapat dibandingkan secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain diskret utama buku ini adalah ℕ₊ = {1, 2, 3, …}. Fungsi kontinu seperti x ↦ x² terdefinisi untuk x real, sedangkan model jumlah langkah lazimnya dievaluasi pada n ∈ ℕ₊.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x ≥ 1, berlaku x² ≥ x. Maka pada setiap n ∈ ℕ₊, n² ≥ n. Perbandingan diskret dapat menggunakan ketaksamaan kontinu ini, tetapi kesimpulan tetap diterapkan pada masukan dalam domain diskret yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ∈ ℕ₊, bandingkan 2ⁿ dan n. Verifikasi bahwa 2ⁿ ≥ n dengan induksi: benar pada n = 1; jika 2ⁿ ≥ n, maka 2ⁿ⁺¹ ≥ 2n ≥ n + 1 untuk n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke variabel real hanya digunakan sebagai alat perbandingan sederhana. Teori barisan, limit, dan konvergensi dibahas dalam Kalkulus atau Analisis Real, bukan dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Domain dan perbandingan fungsi menjadi dasar untuk membaca notasi asimptotik pada masukan bulat. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa penggunaan variabel kontinu mengubah domain model jumlah langkah, atau menerapkan rumus pada nilai yang tidak termasuk domain fungsi.</p>
  </details>
  <details>
  <summary><h3>F. Peta Notasi dan Domain Fungsi Non-Negatif dalam Buku Ini</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan domain dasar dan merangkum peran notasi asimptotik yang akan digunakan pada bab-bab berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali notasi O, Ω, Θ, o, dan ω sebagai cara menyatakan jenis batas pertumbuhan fungsi.</p>
  <h4>Poin bahasan</h4><p>Fungsi yang dibahas bernilai non-negatif pada ℕ₊. O menyatakan batas atas asimptotik, Ω batas bawah asimptotik, Θ batas atas dan bawah yang sepadan, o batas atas tegas, dan ω batas bawah tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f dan g bernilai non-negatif pada ℕ₊, f ∈ O(g) jika terdapat c &gt; 0 dan n₀ ∈ ℕ₊ sehingga f(n) ≤ cg(n) untuk semua n ≥ n₀. f ∈ Ω(g) jika terdapat c &gt; 0 dan n₀ ∈ ℕ₊ sehingga f(n) ≥ cg(n) untuk semua n ≥ n₀. f ∈ Θ(g) jika f ∈ O(g) dan f ∈ Ω(g). f ∈ o(g) jika untuk setiap c &gt; 0 terdapat n₀ ∈ ℕ₊ sehingga f(n) &lt; cg(n) untuk semua n ≥ n₀. f ∈ ω(g) jika untuk setiap c &gt; 0 terdapat n₀ ∈ ℕ₊ sehingga f(n) &gt; cg(n) untuk semua n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan menetapkan domain dan memastikan g(n) non-negatif untuk n yang cukup besar. Selanjutnya, pilih jenis batas yang hendak dinyatakan dan periksa ketaksamaan beserta kuantor dan konstanta yang disyaratkan definisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ∈ ℕ₊, n ∈ Θ(n), sebab n ≤ n ≤ n. Selain itu, n ∈ o(n²), sebab untuk setiap c &gt; 0, jika n ≥ ⌊1/c⌋ + 1 maka n &lt; cn². Tunjukkan bahwa n² ∈ Ω(n).</p>
  <h4>Batas Cakupan</h4><p>Notasi diterapkan pada fungsi non-negatif dengan domain masukan diskret yang dinyatakan. Analisis kompleksitas lanjut, kelas P–NP, dan teori konvergensi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Definisi formal ini menjadi peta untuk pembahasan aturan penyederhanaan dan perbandingan fungsi pada bab berikutnya. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan O dengan Θ, atau menghilangkan syarat “untuk semua n ≥ n₀”. O hanya menyatakan batas atas, sedangkan Θ memerlukan batas atas sekaligus batas bawah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi Batas Atas Besar-O</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi formal O sebagai batas atas asimptotik, saksi konstanta dan ambang, pembuktian serta penyangkalan klaim O, dan perbedaan antara batas atas yang longgar dan batas yang ketat. Fungsi dipandang pada bilangan bulat positif dan nilai mutlak digunakan bila fungsi dapat bernilai negatif.</p>
  <details>
  <summary><h3>A. Definisi Formal f(n)=O(g(n)) dengan Saksi (c, n_0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah kuantor dan syarat yang membentuk definisi formal notasi O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan f(n)=O(g(n)) sebagai pernyataan tentang batas atas yang berlaku mulai dari suatu ambang, bukan sebagai persamaan nilai fungsi.</p>
  <h4>Poin bahasan</h4><p>Untuk fungsi real f dan g pada bilangan bulat positif, dengan g(n)≥0 untuk semua n yang cukup besar, f(n)=O(g(n)) jika dan hanya jika terdapat konstanta c&gt;0 dan bilangan bulat n_0≥1 sehingga |f(n)|≤c g(n) untuk setiap n≥n_0. Pasangan (c,n_0) yang memenuhi syarat tersebut disebut saksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi f(n)=O(g(n)) menyatakan f∈O(g), dengan O(g) sebagai himpunan fungsi yang nilai mutlaknya dibatasi oleh kelipatan konstan g pada semua indeks yang cukup besar. Untuk fungsi tak-negatif, nilai mutlak pada f dapat dihilangkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan f(n)=O(g(n)), pilih c&gt;0 dan n_0≥1, lalu verifikasi |f(n)|≤c g(n) bagi setiap n≥n_0. Sebagai contoh, 3n+2=O(n): untuk n≥1 berlaku 3n+2≤5n, sehingga c=5 dan n_0=1 merupakan saksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa apakah 2n+7=O(n) dengan menguji c=9 dan n_0=1. Latihan: tentukan saksi eksplisit untuk 4n+3=O(n) dan verifikasi pertidaksamaan bagi semua n≥n_0.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi diskrit dan definisi batas atas asimptotik; pembuktian kompleksitas program nyata tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar untuk membandingkan laju tumbuh dan menyederhanakan batas asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap c dan n_0 harus unik, mengharuskan pertidaksamaan berlaku untuk semua n≥1, atau menafsirkan O sebagai kesamaan antara f dan g.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakunikan Pasangan Konstanta c dan Ambang n_0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah adanya lebih dari satu pasangan saksi untuk satu klaim O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa validitas klaim O tidak bergantung pada pemilihan satu pasangan konstanta dan ambang tertentu.</p>
  <h4>Poin bahasan</h4><p>Jika suatu pasangan (c,n_0) memenuhi definisi, pasangan lain juga dapat menjadi saksi selama konstanta dan ambangnya memenuhi pertidaksamaan yang diperlukan. Memperbesar c atau n_0 tidak selalu menghasilkan saksi; pertidaksamaan tetap harus diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi untuk f(n)=O(g(n)) adalah setiap pasangan (c,n_0) dengan c&gt;0 dan n_0≥1 yang memenuhi |f(n)|≤c g(n) untuk semua n≥n_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n)=3n+2 dan g(n)=n, pasangan (5,1) merupakan saksi karena 3n+2≤5n untuk n≥1. Pasangan (4,2) juga saksi karena 3n+2≤4n setara dengan 2≤n, yang benar untuk n≥2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n)=n+1 dan g(n)=n, pasangan (2,1) dan (3,1) sama-sama saksi, sebab n+1≤2n≤3n bagi setiap n≥1. Latihan: tentukan apakah (3,1) merupakan saksi untuk 2n+5=O(n).</p>
  <h4>Batas Cakupan</h4><p>Ketidakunikan saksi dibahas untuk definisi O; pemilihan konstanta optimal bukan sasaran utama notasi asimptotik.</p>
  <h4>Keterkaitan</h4><p>Keluwesan memilih saksi membantu menyusun pembuktian batas atas tanpa mengubah kelas pertumbuhan asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa saksi harus merupakan konstanta terkecil atau bahwa satu pasangan yang gagal membuktikan klaim berarti klaim tersebut salah.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Batas Atas Fungsi Polinom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membatasi polinom dengan suku berderajat tertinggi menggunakan saksi eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa polinom berderajat d dengan koefisien tetap memiliki batas atas O(n<sup>d</sup>) untuk n≥1.</p>
  <h4>Poin bahasan</h4><p>Untuk polinom p(n)=a_d n<sup>d</sup>+a<sub>d−1</sub>n<sup>d−1</sup>+⋯+a_0, dengan d≥0 dan koefisien real, nilai mutlak setiap suku dapat dibatasi menggunakan n<sup>i</sup>≤n<sup>d</sup> untuk 0≤i≤d dan n≥1.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat polinom taknol adalah pangkat tertinggi yang koefisiennya tidak nol. Pernyataan p(n)=O(n<sup>d</sup>) berarti terdapat c&gt;0 dan n_0≥1 sehingga |p(n)|≤c n<sup>d</sup> untuk setiap n≥n_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ketaksamaan segitiga, |p(n)|≤∑<sub>i=0</sub><sup>d</sup>|a_i|n<sup>i</sup>≤(∑<sub>i=0</sub><sup>d</sup>|a_i|)n<sup>d</sup> untuk n≥1. Jika jumlah koefisien mutlak positif, c=∑<sub>i=0</sub><sup>d</sup>|a_i| dan n_0=1 menjadi saksi. Jika polinomnya identik nol, setiap c&gt;0 dengan n_0=1 menjadi saksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p(n)=2n<sup>2</sup>−3n+4, berlaku |p(n)|≤2n<sup>2</sup>+3n+4≤9n<sup>2</sup> untuk n≥1. Jadi c=9 dan n_0=1 membuktikan p(n)=O(n<sup>2</sup>). Latihan: gunakan prosedur yang sama untuk 5n<sup>3</sup>−2n+1.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini membuktikan batas atas berdasarkan derajat polinom; pembahasan akar polinom dan metode analisis real tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Pembatasan polinom merupakan penerapan langsung definisi O untuk menggambarkan laju tumbuh suku dominan. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nilai mutlak saat koefisien negatif, menganggap n<sup>i</sup>≤n<sup>d</sup> berlaku untuk 0&lt;n&lt;1, atau tidak menyebutkan rentang n tempat pertidaksamaan berlaku.</p>
  </details>
  <details>
  <summary><h3>D. Membantah Klaim f(n)=O(g(n)) via Kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menyangkal klaim O dengan menunjukkan bahwa tidak mungkin ada saksi yang memenuhi definisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan asumsi adanya saksi (c,n_0) untuk memperoleh pertentangan dengan pertidaksamaan yang harus berlaku bagi semua n≥n_0.</p>
  <h4>Poin bahasan</h4><p>Penyangkalan f(n)=O(g(n)) menuntut bukti bahwa untuk setiap c&gt;0 dan setiap n_0≥1 terdapat n≥n_0 yang membuat |f(n)|&gt;c g(n). Satu pasangan saksi yang gagal tidak cukup untuk menyangkal klaim.</p>
  <h4>Definisi &amp; notasi</h4><p>Negasi definisi O, dengan g tak-negatif untuk n yang cukup besar, ialah ∀c&gt;0 ∀n_0≥1 ∃n≥n_0 sehingga |f(n)|&gt;c g(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klaim n<sup>2</sup>=O(n) salah. Andaikan ada saksi c&gt;0 dan n_0≥1. Pilih bilangan bulat n&gt;max{c,n_0}; maka n≥n_0 dan n&gt;c, sehingga n<sup>2</sup>&gt;cn. Ini bertentangan dengan syarat saksi n<sup>2</sup>≤cn.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk setiap bilangan bulat k≥0, klaim n<sup>k+1</sup>=O(n<sup>k</sup>) juga salah: untuk sembarang c&gt;0 dan n_0≥1, pilih bilangan bulat n&gt;max{c,n_0}; akibatnya n<sup>k+1</sup>&gt;c n<sup>k</sup>. Latihan: gunakan definisi untuk menguji apakah 2n=O(n<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya menyangkal klaim batas atas tertentu; perbandingan pertumbuhan umum melalui limit dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Negasi kuantor pada definisi O mengarahkan bentuk pembuktian kontradiksi dan pemilihan n yang melanggar batas. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya beberapa nilai n, menetapkan c tertentu lalu menyimpulkan klaim salah, atau memilih n tanpa memastikan n≥n_0.</p>
  </details>
  <details>
  <summary><h3>E. Batas Atas Longgar vs Ketat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan batas atas yang benar tetapi longgar dari deskripsi pertumbuhan yang ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa kebenaran f(n)=O(g(n)) tidak menyatakan bahwa g menggambarkan laju tumbuh f setepat mungkin.</p>
  <h4>Poin bahasan</h4><p>Jika f(n)=O(g(n)), maka g memberikan batas atas, tetapi mungkin tumbuh lebih cepat daripada f. Batas ketat Θ(g(n)) memerlukan sekaligus batas atas O(g(n)) dan batas bawah Ω(g(n)).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi tak-negatif, f(n)=Θ(g(n)) berarti terdapat c_1&gt;0, c_2&gt;0, dan n_0≥1 sehingga c_1g(n)≤f(n)≤c_2g(n) untuk semua n≥n_0. Batas O(g(n)) saja hanya menyatakan pertidaksamaan sisi atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n≥1, n+1≤2n≤2n<sup>2</sup>, sehingga n+1=O(n<sup>2</sup>) merupakan batas atas yang longgar. Selain itu, n≤n+1≤2n untuk n≥1, sehingga n+1=Θ(n); batas Θ ini lebih ketat dalam menggambarkan laju tumbuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n≥1, n=O(n<sup>2</sup>) benar, tetapi batas tersebut longgar karena n≤n<sup>2</sup> dan n<sup>2</sup> tumbuh lebih cepat daripada n. Latihan: buktikan 4n+3=Θ(n) dengan memilih konstanta untuk batas bawah dan batas atas.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan makna batas O dan Θ; pemeringkatan menyeluruh fungsi umum serta analisis kompleksitas lanjut tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Pembedaan batas atas dan batas ketat mencegah penafsiran O sebagai laju tumbuh yang selalu paling tepat. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut O sebagai batas ketat, menyimpulkan Θ(g(n)) hanya dari batas atas, atau menganggap batas atas yang longgar itu salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Notasi Batas Bawah Ω dan Batas Ketat Θ</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi formal Ω dan Θ, hubungan keduanya dengan O, pembuktian batas ketat untuk polinom berderajat d, serta perbedaan makna ketiga notasi. Fungsi yang dibahas bernilai real dan terdefinisi pada bilangan bulat positif; dalam definisi, fungsi yang dibandingkan diasumsikan akhirnya tak-negatif.</p>
  <details>
  <summary><h3>A. Definisi Formal Ω dan Dualitas terhadap O</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan Ω sebagai batas bawah asimptotik dan menjelaskan dualitasnya dengan O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa f(n)=Ω(g(n)) menyatakan f tidak tumbuh lebih lambat daripada g, hingga faktor konstanta, untuk n yang cukup besar.</p>
  <h4>Poin bahasan</h4><p>Konstanta positif, ambang n₀, ketaksamaan yang berlaku akhirnya, dan hubungan antara batas bawah Ω dengan batas atas O.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi f dan g yang akhirnya tak-negatif, f(n)=Ω(g(n)) jika dan hanya jika terdapat konstanta c&gt;0 dan bilangan bulat n₀≥1 sehingga 0≤c·g(n)≤f(n) untuk setiap n≥n₀. Secara dual, f(n)=Ω(g(n)) jika dan hanya jika g(n)=O(f(n)), dengan definisi O menggunakan konstanta positif dan ambang yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan f=Ω(g), pilih c&gt;0, lalu tentukan n₀ sehingga f(n)−c·g(n)≥0 untuk semua n≥n₀. Untuk memeriksa dualitas, tukar peran f dan g pada definisi O; syarat eventual nonnegativitas memastikan kedua ketaksamaan setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n≥1, 3n²+2n≥3n², sehingga 3n²+2n=Ω(n²) dengan c=3 dan n₀=1. Latihan: buktikan 5n+7=Ω(n) dengan c=5 dan n₀=1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas bawah asimptotik fungsi, bukan batas bawah kompleksitas masalah atau pembuktian optimalitas algoritma.</p>
  <h4>Keterkaitan</h4><p>Dualitas O dan Ω memberi cara menukar batas atas suatu perbandingan menjadi batas bawah perbandingan terbalik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Ω selalu berarti batas bawah ketat; Ω hanya menyatakan batas bawah, dan fungsi yang dibandingkan harus memenuhi syarat eventual nonnegativitas.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Formal Θ dengan c₁ dan c₂</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan batas ketat melalui batas bawah dan batas atas yang berlaku serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan definisi Θ untuk menyatakan bahwa dua fungsi memiliki laju tumbuh yang sama hingga faktor konstanta positif.</p>
  <h4>Poin bahasan</h4><p>Dua konstanta pengapit, satu ambang n₀ bersama, serta syarat ketaksamaan untuk setiap n≥n₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi f dan g yang akhirnya tak-negatif, f(n)=Θ(g(n)) jika dan hanya jika terdapat konstanta c₁&gt;0, c₂&gt;0, dan bilangan bulat n₀≥1 sehingga 0≤c₁·g(n)≤f(n)≤c₂·g(n) untuk setiap n≥n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Carilah c₁ untuk membuktikan batas bawah dan c₂ untuk membuktikan batas atas. Ambang n₀ harus dipilih agar kedua ketaksamaan berlaku sekaligus; jika masing-masing berlaku mulai dari n₁ dan n₂, gunakan n₀=max(n₁,n₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n≥1 berlaku 2n²≤2n²+3n≤5n², sebab 3n≤3n² dan 2n²+3n≤5n². Jadi, 2n²+3n=Θ(n²), dengan c₁=2, c₂=5, dan n₀=1. Latihan: tentukan konstanta yang membuktikan 4n+1=Θ(n).</p>
  <h4>Batas Cakupan</h4><p>Θ membandingkan laju tumbuh hingga faktor konstanta; notasi ini tidak menyatakan kesamaan nilai fungsi ataupun waktu eksekusi yang tepat.</p>
  <h4>Keterkaitan</h4><p>Definisi pengapit dengan dua konstanta membentuk dasar penggunaan Θ sebagai batas asimptotik ketat. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta nol atau negatif, atau memilih c₁ dan c₂ tanpa memastikan bahwa kedua ketaksamaan berlaku untuk semua n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi Θ = O ∩ Ω</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa batas ketat Θ merupakan gabungan syarat batas atas O dan batas bawah Ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menerapkan identitas Θ(g)=O(g)∩Ω(g) untuk fungsi yang memenuhi syarat nonnegativitas akhirnya.</p>
  <h4>Poin bahasan</h4><p>Implikasi dari Θ ke O dan Ω, implikasi balik dari O dan Ω ke Θ, serta penyatuan ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi f dan g yang akhirnya tak-negatif, f=Θ(g) jika dan hanya jika f=O(g) dan f=Ω(g). Dengan demikian, Θ(g)=O(g)∩Ω(g), dipahami sebagai himpunan fungsi yang memenuhi kedua relasi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika c₁g(n)≤f(n)≤c₂g(n) untuk n≥n₀, ketaksamaan kanan memberi f=O(g) dan ketaksamaan kiri memberi f=Ω(g). Sebaliknya, jika f=O(g) dengan konstanta c₂ dan ambang n₁, serta f=Ω(g) dengan konstanta c₁ dan ambang n₂, ambil n₀=max(n₁,n₂); kedua batas lalu berlaku serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 2n²≤2n²+3n≤5n² untuk n≥1, fungsi 2n²+3n sekaligus O(n²) dan Ω(n²), sehingga Θ(n²). Latihan: gunakan definisi O dan Ω untuk membuktikan bahwa 7n+4=Θ(n).</p>
  <h4>Batas Cakupan</h4><p>Identitas ini membahas relasi antarnotasi untuk fungsi dengan domain yang sama dan syarat eventual nonnegativitas, bukan identitas antarnilai fungsi.</p>
  <h4>Keterkaitan</h4><p>Pembacaan Θ sebagai pertemuan batas atas dan batas bawah menghubungkan definisi O, Ω, dan Θ dalam satu kerangka. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan f=Θ(g) hanya dari f=O(g); batas atas saja tidak menjamin adanya batas bawah yang sebanding.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian Θ untuk Polinom Berderajat d</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa polinom dengan koefisien utama positif memiliki laju tumbuh Θ(n<sup>d</sup>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pembuktian eksplisit dengan konstanta positif dan ambang yang menjamin batas atas serta batas bawah.</p>
  <h4>Poin bahasan</h4><p>Suku utama, pengendalian jumlah suku berderajat lebih rendah, dan pemilihan konstanta pengapit.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan P(n)=a<sub>d</sub>n<sup>d</sup>+∑<sub>k=0</sub><sup>d−1</sup>a<sub>k</sub>n<sup>k</sup>, dengan d bilangan bulat d≥0 dan a<sub>d</sub>&gt;0. Definisikan S=∑<sub>k=0</sub><sup>d−1</sup>|a<sub>k</sub>|; jika d=0, jumlah kosong ini bernilai 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n≥1, besar nilai sisa memenuhi |∑<sub>k=0</sub><sup>d−1</sup>a<sub>k</sub>n<sup>k</sup>|≤S·n<sup>d−1</sup> bila d≥1. Untuk d≥1, ambil n₀=max(1,⌈2S/a<sub>d</sub>⌉); maka S·n<sup>d−1</sup>≤(a<sub>d</sub>/2)n<sup>d</sup>, sehingga (a<sub>d</sub>/2)n<sup>d</sup>≤P(n)≤(a<sub>d</sub>+S)n<sup>d</sup> untuk n≥n₀. Untuk d=0, P(n)=a₀ dan P(n)=Θ(1) dengan c₁=c₂=a₀ serta n₀=1. Jadi, untuk setiap d≥0, P(n)=Θ(n<sup>d</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P(n)=3n²−4n+7, d=2, a<sub>d</sub>=3, dan S=11. Pilihan n₀=max(1,⌈22/3⌉)=8 memberi (3/2)n²≤P(n)≤14n² untuk n≥8; maka P(n)=Θ(n²). Latihan: tentukan nilai S dan ambang yang dihasilkan prosedur ini untuk n³+2n−5.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian berlaku bagi polinom berderajat d dengan koefisien utama positif pada bilangan bulat positif; pembahasan akar polinom dan konvergensi deret berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan suku utama dengan jumlah suku berderajat lebih rendah memperlihatkan cara mengendalikan pertumbuhan polinom secara asimptotik. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda suku-suku selain suku utama tanpa membatasi nilai mutlaknya, atau memakai ambang yang belum menjamin suku utama mendominasi jumlah seluruh suku sisanya.</p>
  </details>
  <details>
  <summary><h3>E. Menafsirkan Perbedaan O, Ω, dan Θ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum perbedaan makna ketiga notasi dalam satu kalimat yang presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pertukaran makna antara batas atas, batas bawah, dan batas ketat.</p>
  <h4>Poin bahasan</h4><p>Arti arah ketaksamaan, peran faktor konstanta, dan cakupan masing-masing notasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi yang akhirnya tak-negatif, O menyatakan batas atas asimptotik, Ω menyatakan batas bawah asimptotik, dan Θ menyatakan batas atas sekaligus batas bawah asimptotik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalimat ringkas: “f(n)=O(g(n)) berarti f tumbuh paling cepat seorde g, f(n)=Ω(g(n)) berarti f tumbuh paling lambat seorde g, sedangkan f(n)=Θ(g(n)) berarti f dan g tumbuh seorde yang sama hingga faktor konstanta positif.”</p>
  <h4>Contoh &amp; latihan</h4><p>Karena n≤n² untuk n≥1, n=O(n²); karena n²≥n untuk n≥1, n²=Ω(n); dan karena 2n²+3n=Θ(n²), batas atas dan bawahnya sama-sama seorde n². Latihan: tuliskan satu contoh yang memenuhi O tetapi tidak memenuhi Θ terhadap fungsi pembanding yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penafsiran ini berlaku untuk perbandingan laju tumbuh fungsi; penerapannya pada analisis program nyata dan pemilihan algoritma berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Pembedaan batas atas, batas bawah, dan batas ketat merupakan landasan notasi asimptotik dalam matematika diskrit. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut O sebagai batas ketat tanpa bukti Ω, atau menafsirkan Ω sebagai batas atas karena tertukar dengan arah ketaksamaannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aturan Menyederhanakan Notasi Asimptotik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan aljabar untuk merangkum laju tumbuh: penjumlahan, perkalian, pengabaian konstanta dan suku berorde lebih rendah, transitivitas, serta hubungan antara O dan Ω. Fungsi yang dibandingkan diasumsikan bernilai nonnegatif untuk semua n yang cukup besar.</p>
  <details>
  <summary><h3>A. Aturan penjumlahan max(g<sub>1</sub>, g<sub>2</sub>)</h3></summary>
  <p><strong>Catatan:</strong> Penjumlahan dua fungsi berorde O diringkas menggunakan fungsi yang tumbuh lebih cepat di antara keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas asimptotik untuk jumlah fungsi tanpa perlu mempertahankan setiap suku secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Jika f<sub>1</sub> ∈ O(g<sub>1</sub>) dan f<sub>2</sub> ∈ O(g<sub>2</sub>), maka f<sub>1</sub> + f<sub>2</sub> ∈ O(max(g<sub>1</sub>, g<sub>2</sub>)). Untuk fungsi nonnegatif, max(g<sub>1</sub>, g<sub>2</sub>) ≤ g<sub>1</sub> + g<sub>2</sub> ≤ 2 max(g<sub>1</sub>, g<sub>2</sub>), sehingga jumlah dan maksimum memiliki laju tumbuh yang sama hingga faktor konstanta.</p>
  <h4>Definisi &amp; notasi</h4><p>f ∈ O(g) berarti terdapat konstanta C &gt; 0 dan bilangan bulat n<sub>0</sub> ≥ 1 sehingga 0 ≤ f(n) ≤ Cg(n) untuk setiap n ≥ n<sub>0</sub>. Notasi max(g<sub>1</sub>, g<sub>2</sub>) menyatakan nilai yang lebih besar di antara kedua fungsi pada masukan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f<sub>1</sub>(n) ≤ C<sub>1</sub>g<sub>1</sub>(n) dan f<sub>2</sub>(n) ≤ C<sub>2</sub>g<sub>2</sub>(n) untuk n ≥ n<sub>0</sub>, maka f<sub>1</sub>(n) + f<sub>2</sub>(n) ≤ (C<sub>1</sub> + C<sub>2</sub>)max(g<sub>1</sub>(n), g<sub>2</sub>(n)). Karena itu, O(g<sub>1</sub>) + O(g<sub>2</sub>) ⊆ O(max(g<sub>1</sub>, g<sub>2</sub>)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, n<sup>2</sup> + 3n ≤ 4n<sup>2</sup>, sehingga n<sup>2</sup> + 3n ∈ O(max(n<sup>2</sup>, n)) = O(n<sup>2</sup>). Latihan: gunakan aturan ini untuk merangkum 5n<sup>3</sup> + 2n<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini membahas batas atas penjumlahan fungsi yang akhirnya nonnegatif; pembatalan suku bertanda berlawanan tidak tercakup dalam rumus tersebut.</p>
  <h4>Keterkaitan</h4><p>Aturan ini mendukung penyederhanaan jumlah suku dalam perkiraan laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah selalu sama dengan suku terbesar untuk setiap n; kesimpulan yang tepat adalah kesetaraan orde hingga faktor konstanta, bukan kesamaan nilai fungsi.</p>
  </details>
  <details>
  <summary><h3>B. Aturan perkalian O(g<sub>1</sub>)·O(g<sub>2</sub>)</h3></summary>
  <p><strong>Catatan:</strong> Hasil kali dua fungsi yang masing-masing memiliki batas atas O memiliki batas atas berupa hasil kali fungsi pembandingnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan batas asimptotik ketika dua faktor fungsi dikalikan.</p>
  <h4>Poin bahasan</h4><p>Jika f<sub>1</sub> ∈ O(g<sub>1</sub>) dan f<sub>2</sub> ∈ O(g<sub>2</sub>), dengan fungsi-fungsi yang terlibat nonnegatif untuk n yang cukup besar, maka f<sub>1</sub>f<sub>2</sub> ∈ O(g<sub>1</sub>g<sub>2</sub>). Konstanta pada kedua batas atas dikalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>O(g<sub>1</sub>)·O(g<sub>2</sub>) menyatakan himpunan hasil kali f<sub>1</sub>f<sub>2</sub> dengan f<sub>1</sub> ∈ O(g<sub>1</sub>) dan f<sub>2</sub> ∈ O(g<sub>2</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f<sub>1</sub>(n) ≤ C<sub>1</sub>g<sub>1</sub>(n) dan f<sub>2</sub>(n) ≤ C<sub>2</sub>g<sub>2</sub>(n) untuk n ≥ n<sub>0</sub>, maka f<sub>1</sub>(n)f<sub>2</sub>(n) ≤ C<sub>1</sub>C<sub>2</sub>g<sub>1</sub>(n)g<sub>2</sub>(n). Dengan demikian, O(g<sub>1</sub>)·O(g<sub>2</sub>) ⊆ O(g<sub>1</sub>g<sub>2</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, (2n)(3n<sup>2</sup>) = 6n<sup>3</sup> ∈ O(n·n<sup>2</sup>) = O(n<sup>3</sup>). Latihan: tentukan batas O bagi hasil kali 4n<sup>2</sup> dan 7n.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini memberikan batas atas hasil kali; aturan tersebut tidak dengan sendirinya menyatakan bahwa hasil kali berada dalam Θ(g<sub>1</sub>g<sub>2</sub>).</p>
  <h4>Keterkaitan</h4><p>Perkalian batas berguna untuk merangkum ekspresi yang tersusun atas faktor-faktor dengan laju tumbuh yang diketahui. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan batas Θ hanya dari dua batas O; kesimpulan Θ memerlukan pula batas bawah yang sesuai.</p>
  </details>
  <details>
  <summary><h3>C. Penghapusan konstanta pengali dan suku rendah</h3></summary>
  <p><strong>Catatan:</strong> Dalam klasifikasi laju tumbuh, faktor konstanta positif dan suku yang berorde lebih rendah dapat diabaikan ketika menentukan orde dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan ekspresi polinomial dengan mengidentifikasi suku yang menentukan laju tumbuh asimptotiknya.</p>
  <h4>Poin bahasan</h4><p>Untuk c &gt; 0, c g ∈ Θ(g). Jika f(n) = a<sub>k</sub>n<sup>k</sup> + a<sub>k−1</sub>n<sup>k−1</sup> + ⋯ + a<sub>0</sub>, dengan a<sub>k</sub> &gt; 0 dan koefisien tetap, maka f ∈ Θ(n<sup>k</sup>) pada domain bilangan bulat positif.</p>
  <h4>Definisi &amp; notasi</h4><p>f ∈ Θ(g) berarti terdapat konstanta c<sub>1</sub>, c<sub>2</sub> &gt; 0 dan n<sub>0</sub> ≥ 1 sehingga c<sub>1</sub>g(n) ≤ f(n) ≤ c<sub>2</sub>g(n) untuk setiap n ≥ n<sub>0</sub>. Suku rendah adalah suku yang lajunya lebih kecil daripada suku dominan saat n membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 1, n<sup>2</sup> ≤ n<sup>2</sup> + 3n + 2 ≤ 6n<sup>2</sup>, sehingga n<sup>2</sup> + 3n + 2 ∈ Θ(n<sup>2</sup>). Secara umum, tetapkan suku berderajat tertinggi, lalu buktikan batas bawah dan atas dengan konstanta positif yang berlaku untuk semua n ≥ n<sub>0</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, 5n<sup>3</sup> + 2n<sup>2</sup> memenuhi 5n<sup>3</sup> ≤ 5n<sup>3</sup> + 2n<sup>2</sup> ≤ 7n<sup>3</sup>; maka ekspresi itu berada dalam Θ(n<sup>3</sup>). Latihan: tentukan suku dominan dan orde Θ dari 4n<sup>4</sup> + 9n<sup>2</sup> + 1.</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan ini berlaku untuk konstanta tetap dan fungsi yang suku dominannya tidak dibatalkan oleh suku lain. Perbandingan laju tumbuh fungsi di luar bentuk tersebut memerlukan metode yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Dominasi suku tertinggi menjadi dasar penyederhanaan ekspresi polinomial dalam analisis laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus konstanta aditif atau faktor konstanta saat menyatakan nilai fungsi secara eksak; pengabaian itu berlaku untuk klasifikasi asimptotik, bukan untuk kesamaan numerik.</p>
  </details>
  <details>
  <summary><h3>D. Aturan transitivitas O, Ω, Θ</h3></summary>
  <p><strong>Catatan:</strong> Relasi batas asimptotik dapat dirangkai apabila fungsi perantara memenuhi batas yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan batas atas, batas bawah, atau batas ketat dari beberapa perbandingan yang telah diketahui.</p>
  <h4>Poin bahasan</h4><p>Jika f ∈ O(g) dan g ∈ O(h), maka f ∈ O(h). Jika f ∈ Ω(g) dan g ∈ Ω(h), maka f ∈ Ω(h). Jika f ∈ Θ(g) dan g ∈ Θ(h), maka f ∈ Θ(h). Semua pernyataan berlaku untuk fungsi yang memenuhi syarat eventual nonnegatif.</p>
  <h4>Definisi &amp; notasi</h4><p>f ∈ Ω(g) berarti terdapat c &gt; 0 dan n<sub>0</sub> ≥ 1 sehingga f(n) ≥ cg(n) untuk n ≥ n<sub>0</sub>. Relasi Θ menggabungkan batas atas O dan batas bawah Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk O, jika f(n) ≤ C<sub>1</sub>g(n) untuk n ≥ n<sub>1</sub> dan g(n) ≤ C<sub>2</sub>h(n) untuk n ≥ n<sub>2</sub>, maka f(n) ≤ C<sub>1</sub>C<sub>2</sub>h(n) untuk n ≥ max(n<sub>1</sub>, n<sub>2</sub>). Bukti Ω memakai perkalian batas bawah; bukti Θ menggabungkan kedua jenis batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, n ≤ n<sup>2</sup> dan n<sup>2</sup> ≤ n<sup>3</sup>, sehingga n ∈ O(n<sup>3</sup>). Selain itu, n<sup>3</sup> ∈ Ω(n<sup>2</sup>) dan n<sup>2</sup> ∈ Ω(n), sehingga n<sup>3</sup> ∈ Ω(n). Latihan: rangkai n<sup>2</sup> ∈ Θ(3n<sup>2</sup>) dan 3n<sup>2</sup> ∈ Θ(n<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Transitivitas tidak membenarkan pencampuran arah batas secara sembarang; setiap rantai harus mempertahankan arah O, Ω, atau Θ yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Transitivitas memungkinkan pembuktian perbandingan baru dari batas asimptotik yang telah ditetapkan. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan f ∈ O(g) dan g ∈ Ω(h) untuk langsung menyimpulkan f ∈ O(h); arah batas pada premis tersebut tidak membentuk rantai yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>E. Simetri transpos f = O(g) ⇔ g = Ω(f)</h3></summary>
  <p><strong>Catatan:</strong> Batas atas suatu fungsi terhadap fungsi lain dapat dinyatakan sebagai batas bawah fungsi pembanding terhadap fungsi semula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah bentuk pernyataan O menjadi pernyataan Ω yang ekuivalen, dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Untuk fungsi yang nonnegatif mulai suatu indeks, f ∈ O(g) jika dan hanya jika g ∈ Ω(f). Kesetaraan ini berasal dari pertidaksamaan yang sama, bukan dari kesamaan nilai f dan g.</p>
  <h4>Definisi &amp; notasi</h4><p>f ∈ O(g) berarti ∃c &gt; 0 dan n<sub>0</sub> ≥ 1 sehingga f(n) ≤ cg(n) untuk setiap n ≥ n<sub>0</sub>. g ∈ Ω(f) berarti ∃d &gt; 0 dan m<sub>0</sub> ≥ 1 sehingga g(n) ≥ df(n) untuk setiap n ≥ m<sub>0</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari f(n) ≤ cg(n), diperoleh g(n) ≥ (1/c)f(n); jadi pilih d = 1/c. Sebaliknya, dari g(n) ≥ df(n), diperoleh f(n) ≤ (1/d)g(n); jadi pilih c = 1/d. Indeks awal dapat dipilih sama dengan indeks awal pertidaksamaan asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, n ≤ n<sup>2</sup>, sehingga n ∈ O(n<sup>2</sup>) dan secara ekuivalen n<sup>2</sup> ∈ Ω(n). Latihan: ubah pernyataan 3n<sup>2</sup> ∈ O(5n<sup>3</sup>) ke bentuk Ω yang ekuivalen.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan ini menghubungkan O dan Ω saja; pernyataan tersebut tidak menyimpulkan Θ tanpa batas dalam arah sebaliknya.</p>
  <h4>Keterkaitan</h4><p>Hubungan antara O dan Ω membantu memilih arah perbandingan yang paling mudah dibuktikan. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan f ∈ O(g) ⇔ g ∈ Ω(f) sebagai f = g; relasi tersebut menyatakan kesetaraan jenis batas, bukan kesamaan fungsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Urutan Laju Tumbuh Fungsi Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan laju tumbuh fungsi standar saat n → ∞ untuk membantu membaca dan memilih orde asimptotik. Perbandingan dibatasi pada fungsi yang disebutkan; pembahasan algoritma nyata, kompleksitas lanjut, dan analisis konvergensi berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Hirarki Laju Tumbuh</h3></summary>
  <p><strong>Catatan:</strong> Hirarki berlaku untuk n bilangan bulat positif yang menuju tak hingga dan a konstanta tetap dengan 0 &lt; a &lt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan urutan pertumbuhan fungsi umum melalui perbandingan asimptotik.</p>
  <h4>Poin bahasan</h4><p>Untuk a tetap dengan 0 &lt; a &lt; 1, urutannya adalah 1 ≪ log n ≪ n<sup>a</sup> ≪ n ≪ n log n ≪ n<sup>2</sup> ≪ n<sup>3</sup> ≪ 2<sup>n</sup> ≪ n!. Simbol f ≪ g di sini berarti f = o(g), yakni f tumbuh lebih lambat daripada g.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi positif f dan g, f = o(g) apabila lim<sub>n→∞</sub> f(n)/g(n) = 0. Parameter a harus tetap, bukan fungsi n; karena itu n<sup>a</sup> berada di antara log n dan n untuk setiap a tetap dalam interval (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan berurutan dapat diperiksa dengan limit rasio. Contohnya, lim<sub>n→∞</sub> (log n)/n<sup>a</sup> = 0 dan lim<sub>n→∞</sub> n<sup>3</sup>/2<sup>n</sup> = 0; selain itu, 2<sup>n</sup>/n! → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutkan log n, n<sup>1/2</sup>, n log n, dan n<sup>2</sup> dari laju tumbuh paling lambat. Urutan yang benar ialah log n, n<sup>1/2</sup>, n log n, n<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Hirarki ini membandingkan fungsi standar dalam limit n → ∞, bukan waktu aktual program atau kinerja perangkat.</p>
  <h4>Keterkaitan</h4><p>Hirarki memberi konteks untuk notasi asimptotik dan perbandingan fungsi diskret. Sumber: Rosen (2012), Ch. 3.2; Cormen dkk. (2022), Ch. 3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap n<sup>a</sup> ≪ n berlaku untuk semua a; syaratnya ialah a tetap dan 0 &lt; a &lt; 1. Mengabaikan syarat n → ∞ juga dapat membuat perbandingan asimptotik disalahartikan sebagai perbandingan nilai untuk setiap n.</p>
  </details>
  <details>
  <summary><h3>B. Logaritma dengan Basis Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa pilihan basis tetap tidak mengubah orde asimptotik logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus ganti basis untuk membandingkan logaritma secara tepat.</p>
  <h4>Poin bahasan</h4><p>Untuk basis tetap a &gt; 0 dan b &gt; 0 dengan a ≠ 1 dan b ≠ 1, log<sub>a</sub> n = Θ(log<sub>b</sub> n) pada n &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi Θ menyatakan batas ketat: kedua fungsi saling membatasi hingga faktor konstanta positif untuk n yang cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus ganti basis memberi log<sub>a</sub> n = (ln n)/(ln a) dan log<sub>b</sub> n = (ln n)/(ln b). Akibatnya, log<sub>a</sub> n / log<sub>b</sub> n = ln b / ln a, yaitu konstanta positif, sehingga limit rasionya bukan nol dan berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 2 dan b = 10, log<sub>2</sub> n = (ln 10/ln 2)log<sub>10</sub> n, sehingga keduanya berorde Θ yang sama. Tentukan konstanta pengali dalam hubungan log<sub>3</sub> n dan log<sub>5</sub> n.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini berlaku untuk basis tetap yang sah; basis yang bergantung pada n tidak tercakup dalam aturan ini.</p>
  <h4>Keterkaitan</h4><p>Ganti basis memudahkan penyederhanaan orde logaritma dalam perbandingan laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai logaritma untuk basis berbeda, padahal yang sama adalah ordonya hingga faktor konstanta. Basis 1 tidak sah, dan basis nonpositif tidak memenuhi definisi logaritma real yang digunakan di sini.</p>
  </details>
  <details>
  <summary><h3>C. Polinom dan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan numerik ini mengilustrasikan perbedaan n<sup>2</sup> dan 2<sup>n</sup> pada tiga nilai n yang ditentukan; kesimpulan asimptotik memerlukan argumen limit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perbandingan nilai pada n tertentu dari pernyataan tentang laju tumbuh saat n → ∞.</p>
  <h4>Poin bahasan</h4><p>Untuk n = 10, n<sup>2</sup> = 100 dan 2<sup>n</sup> = 1.024. Untuk n = 20, nilainya 400 dan 1.048.576. Untuk n = 50, nilainya 2.500 dan 1.125.899.906.842.624. Pada ketiga nilai tersebut, 2<sup>n</sup> lebih besar daripada n<sup>2</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan n<sup>2</sup> = o(2<sup>n</sup>) berarti n<sup>2</sup>/2<sup>n</sup> → 0 saat n → ∞, bukan sekadar bahwa 2<sup>n</sup> lebih besar pada beberapa nilai n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio berurutan untuk r<sub>n</sub> = n<sup>2</sup>/2<sup>n</sup> adalah r<sub>n+1</sub>/r<sub>n</sub> = (n + 1)<sup>2</sup>/(2n<sup>2</sup>) → 1/2. Karena rasio tersebut akhirnya kurang dari suatu konstanta tetap di bawah 1, r<sub>n</sub> → 0; jadi n<sup>2</sup> = o(2<sup>n</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan argumen rasio berurutan untuk memeriksa bahwa n<sup>3</sup>/2<sup>n</sup> → 0. Pada langkahnya, rasio berturut-turut ialah (n + 1)<sup>3</sup>/(2n<sup>3</sup>) dan limitnya 1/2.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik pada tiga n tersebut hanya ilustrasi, bukan bukti umum; pembahasan dibatasi pada perbandingan fungsi, bukan analisis program.</p>
  <h4>Keterkaitan</h4><p>Perbandingan polinom dan eksponensial merupakan penerapan limit untuk menentukan dominasi asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan hubungan asimptotik hanya dari tabel bernilai hingga, atau menganggap nilai yang lebih besar pada sampel tertentu otomatis membuktikan dominasi untuk semua n.</p>
  </details>
  <details>
  <summary><h3>D. Eksponensial dengan Basis Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Untuk basis tetap 2 dan 3, subbab ini membandingkan laju tumbuh 2<sup>n</sup> dan 3<sup>n</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hubungan asimptotik dua fungsi eksponensial yang berbeda basis.</p>
  <h4>Poin bahasan</h4><p>Fungsi 3<sup>n</sup> tumbuh lebih cepat daripada 2<sup>n</sup>; secara tepat, 2<sup>n</sup> = o(3<sup>n</sup>).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi o berarti rasio fungsi pertama terhadap fungsi kedua menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasionya adalah 2<sup>n</sup>/3<sup>n</sup> = (2/3)<sup>n</sup>. Karena 0 &lt; 2/3 &lt; 1, limitnya saat n → ∞ adalah 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1, rasio 2<sup>n</sup>/3<sup>n</sup> = 2/3; untuk n = 2, rasionya 4/9. Tunjukkan bahwa untuk setiap n ≥ 1, rasio tersebut positif dan menurun karena setiap langkah mengalikannya dengan 2/3.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini untuk basis tetap 2 dan 3; perbandingan dengan basis yang berubah menurut n tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Limit rasio memberikan cara langsung untuk membandingkan eksponensial berbasis tetap. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham dkk. (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan basis hanya mengubah faktor konstanta; pada eksponen n, rasio (2/3)<sup>n</sup> tidak konstan dan menuju nol.</p>
  </details>
  <details>
  <summary><h3>E. Faktorial dan Batas Stirling</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pendekatan Stirling untuk menggambarkan skala pertumbuhan faktorial secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pendekatan asimptotik faktorial dan membandingkannya dengan eksponensial berbasis tetap.</p>
  <h4>Poin bahasan</h4><p>Untuk n bilangan bulat positif yang menuju tak hingga, rumus Stirling menyatakan n! ≈ √(2πn)(n/e)<sup>n</sup>, dengan rasio kedua ruas menuju 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara formal, n! ∼ √(2πn)(n/e)<sup>n</sup> berarti n! dibagi √(2πn)(n/e)<sup>n</sup> menuju 1 saat n → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Stirling menunjukkan bahwa n! tumbuh lebih cepat daripada c<sup>n</sup> untuk setiap konstanta tetap c &gt; 0, sebab n!/c<sup>n</sup> ∼ √(2πn)(n/(ec))<sup>n</sup> → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c = 2, rumus tersebut memberi n!/2<sup>n</sup> ∼ √(2πn)(n/(2e))<sup>n</sup> → ∞. Periksa bahwa faktor n/(2e) akhirnya lebih besar daripada 1 dan bertambah tanpa batas.</p>
  <h4>Batas Cakupan</h4><p>Stirling digunakan hanya sebagai pendekatan pertumbuhan; pembuktian galat rinci, deret asimptotik, dan penerapan pada analisis kompleksitas lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pendekatan Stirling melengkapi perbandingan faktorial dengan fungsi eksponensial dan membantu menafsirkan hirarki laju tumbuh. Sumber: Graham dkk. (1994), Ch. 9.1–9.2; Cormen dkk. (2022), Ch. 3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan tanda ≈ sebagai kesamaan tepat, atau menerapkan rumus Stirling sebagai identitas untuk n kecil. Kesetaraannya bersifat asimptotik ketika n menuju tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Notasi Batas Tegas Kecil-o dan Kecil-ω</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas notasi o dan ω sebagai batas asimptotik tegas, hubungan keduanya dengan O dan Ω, serta keterbatasan perbandingan ketika fungsi berosilasi. Pembahasan dibatasi pada fungsi bernilai riil yang terdefinisi untuk bilangan bulat positif dan pada kasus pembanding yang tidak nol untuk semua n yang cukup besar.</p>
  <details>
  <summary><h3>A. Definisi Formal o(g(n))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah definisi kuantor untuk menyatakan bahwa f tumbuh lebih lambat secara tegas daripada g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyatakan f(n) ∈ o(g(n)) dengan kuantor yang tepat dan membedakannya dari pernyataan batas atas asimptotik biasa.</p>
  <h4>Poin bahasan</h4><p>Definisi eventual, nilai mutlak untuk fungsi bertanda, syarat g tidak nol pada ekor domain, serta tafsir bahwa f relatif kecil terhadap g untuk setiap faktor positif yang ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g(n) ≠ 0 untuk semua n yang cukup besar, maka f(n) ∈ o(g(n)) apabila ∀c &gt; 0, ∃n₀ ∈ ℕ sehingga ∀n ≥ n₀, |f(n)| ≤ c|g(n)|. Notasi ini menyatakan hubungan antara dua fungsi, bukan nilai fungsi tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fungsi dengan g(n) ≠ 0 pada ekor domain, definisi tersebut setara dengan lim<sub>n→∞</sub> |f(n)/g(n)| = 0, jika limit itu ada. Periksa rasio, lalu tunjukkan bahwa nilainya dapat dibuat lebih kecil daripada setiap c &gt; 0 dengan memilih n₀ yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ∈ ℕ, n/n² = 1/n → 0, sehingga n ∈ o(n²). Latihan: buktikan dari definisi bahwa 1 ∈ o(n) dengan memilih n₀ bilangan bulat positif yang memenuhi n₀ ≥ 1/c.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas definisi untuk fungsi diskret dan kriteria limit rasio; teori umum barisan dan konvergensi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Definisi batas asimptotik tegas melengkapi notasi batas atas yang digunakan dalam analisis laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cukup menunjukkan |f(n)| ≤ c|g(n)| untuk satu nilai c saja; definisi menuntut pernyataan itu berlaku untuk setiap c &gt; 0, dengan n₀ yang boleh bergantung pada c.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Formal ω(g(n)) sebagai Dualitas o</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah definisi batas bawah tegas dan hubungannya dengan o melalui pertukaran peran fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan definisi formal ω dan menggunakan dualitasnya dengan o secara benar.</p>
  <h4>Poin bahasan</h4><p>Kuantor universal terhadap c, batas bawah eventual, nilai mutlak, dan relasi ω terhadap o.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g(n) ≠ 0 untuk semua n yang cukup besar, maka f(n) ∈ ω(g(n)) apabila ∀c &gt; 0, ∃n₀ ∈ ℕ sehingga ∀n ≥ n₀, |f(n)| ≥ c|g(n)|. Secara ekuivalen, f ∈ ω(g) jika dan hanya jika g ∈ o(f), dengan syarat fungsi pada penyebut tidak nol untuk semua n yang cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rasio f(n)/g(n) positif pada ekor domain dan lim<sub>n→∞</sub> f(n)/g(n) = ∞, maka f ∈ ω(g). Untuk definisi yang menggunakan nilai mutlak, gunakan lim<sub>n→∞</sub> |f(n)/g(n)| = ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena |n²/n| = n → ∞, berlaku n² ∈ ω(n). Latihan: verifikasi bahwa n³ ∈ ω(n²) dengan definisi kuantor, dengan memilih n₀ ≥ c.</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada perbandingan pertumbuhan dua fungsi; pembuktian sifat konvergensi limit secara umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Notasi ω menyatakan pertumbuhan yang secara tegas melampaui fungsi pembanding dan merupakan pasangan dual bagi o. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Membalik relasi dualitas: f ∈ ω(g) setara dengan g ∈ o(f), bukan f ∈ o(g).</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Tajam o vs O dan ω vs Ω</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan batas tegas dari batas yang tidak harus tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan implikasi antara notasi kecil dan notasi besar serta memberikan contoh yang membedakan keduanya.</p>
  <h4>Poin bahasan</h4><p>Setiap o(g) merupakan O(g), dan setiap ω(g) merupakan Ω(g), tetapi implikasi sebaliknya tidak berlaku secara umum.</p>
  <h4>Definisi &amp; notasi</h4><p>f ∈ O(g) berarti terdapat C &gt; 0 dan n₀ sehingga |f(n)| ≤ C|g(n)| untuk semua n ≥ n₀. f ∈ Ω(g) berarti terdapat c &gt; 0 dan n₀ sehingga |f(n)| ≥ c|g(n)| untuk semua n ≥ n₀. Notasi o dan ω menuntut perbandingan tegas untuk setiap konstanta positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi kuantor atau rasio |f(n)/g(n)|. Rasio yang menuju 0 menunjukkan o, rasio yang menuju tak hingga menunjukkan ω, sedangkan rasio yang terbatas di atas hanya mendukung O dan rasio yang dibatasi bawah oleh konstanta positif hanya mendukung Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>n ∈ O(n), tetapi n ∉ o(n), sebab |n/n| = 1 tidak menuju 0. Demikian pula n ∈ Ω(n), tetapi n ∉ ω(n), sebab rasio tersebut tidak menuju ∞. Latihan: tentukan hubungan n² terhadap n menggunakan keempat notasi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini membahas definisi laju tumbuh; pembuktian batas kompleksitas algoritma tertentu berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pembedaan batas ketat dan batas tegas membantu menafsirkan kelas pertumbuhan tanpa menyamakan batas atas dengan kesetaraan laju. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap O berarti pertumbuhan yang pasti lebih lambat, atau menganggap Ω berarti pertumbuhan yang pasti lebih cepat; kedua notasi itu mengizinkan laju yang sebanding.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa n = o(n²) tetapi n ≠ o(2n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan definisi o melalui rasio pada fungsi pangkat dan kelipatan konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan perubahan orde pertumbuhan dari perubahan faktor konstanta.</p>
  <h4>Poin bahasan</h4><p>Rasio n terhadap n² menuju 0, sedangkan rasio n terhadap 2n tetap konstan; faktor konstanta positif tidak mengubah orde pertumbuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ∈ ℕ positif, n ∈ o(n²) berarti lim<sub>n→∞</sub> n/n² = 0. Sebaliknya, n ∉ o(2n) karena definisi o mensyaratkan rasio menuju 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio secara langsung: n/n² = 1/n → 0, sedangkan n/(2n) = 1/2 untuk setiap n ≥ 1. Jadi n ∈ o(n²), tetapi n ∉ o(2n). Bahkan, n ∈ Θ(2n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, n³ ∈ o(5n⁴) karena n³/(5n⁴) = 1/(5n) → 0. Namun, 3n² ∉ o(7n²), sebab rasionya selalu 3/7. Latihan: bandingkan 4n dengan n² dan 4n dengan 9n.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada fungsi polinomial sederhana dan konstanta positif; perbandingan fungsi umum ditangani melalui kriteria limit pada subbab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menghubungkan definisi formal o dengan aturan bahwa faktor konstanta positif tidak mengubah kelas laju tumbuh. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan n ∈ o(2n) karena n lebih kecil daripada 2n; ketaksamaan dengan faktor tetap hanya menunjukkan O, bukan batas tegas o.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Fungsi yang Tak Dapat Dibandingkan (Berosilasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah fungsi positif yang berganti-ganti antara laju relatif lebih besar dan lebih kecil sehingga tidak ada dominasi O dalam salah satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengenali bahwa tidak semua pasangan fungsi dapat diurutkan dengan O atau Ω.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pada subsekuens indeks genap dan ganjil, kegagalan batas rasio eventual, serta ketiadaan hubungan O pada kedua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi f dan g tidak dapat dibandingkan dalam arti O apabila f ∉ O(g) dan g ∉ O(f). Contoh fungsi berosilasi pada n ∈ ℕ positif ialah f(n) = n jika n genap dan f(n) = n² jika n ganjil; g(n) = n² jika n genap dan g(n) = n jika n ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n genap, f(n)/g(n) = 1/n; untuk n ganjil, f(n)/g(n) = n. Karena rasio tidak terbatas di atas pada indeks ganjil, f ∉ O(g). Sebaliknya, g(n)/f(n) = n pada indeks genap, sehingga g ∉ O(f). Kedua fungsi positif untuk semua n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh tersebut, f ∉ O(g) dan g ∉ O(f); akibatnya, f juga tidak berada dalam Ω(g), dan g tidak berada dalam Ω(f). Latihan: verifikasi kegagalan setiap batas O dengan menunjukkan bahwa rasio yang bersangkutan tidak terbatas pada subsekuens indeks yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas perbandingan fungsi diskret yang tidak harus monoton; analisis terperinci fungsi berosilasi dan teori barisan tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Kasus ini menunjukkan bahwa notasi asimptotik tidak selalu menghasilkan urutan total antarfungsi, sekalipun setiap fungsi terdefinisi dan positif. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.2.</p>
  <h4>Kesalahan umum</h4><p>Menguji rasio hanya pada indeks genap atau hanya pada indeks ganjil; batas O harus berlaku untuk semua n yang cukup besar, termasuk kedua subsekuens.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Limit untuk Membandingkan Laju</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan limit rasio untuk membandingkan laju tumbuh fungsi pada bilangan bulat positif, termasuk penggunaan perluasan kontinu secara hati-hati. Fokusnya adalah klasifikasi asimptotik dasar; teori barisan dan konvergensi tidak dibahas.</p>
  <details>
  <summary><h3>A. Kriteria Limit Rasio</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan limit rasio sebagai alat untuk menentukan hubungan O, Ω, dan Θ, dengan asumsi fungsi bernilai positif mulai dari suatu indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hubungan laju tumbuh f dan g dari nilai limit L = lim<sub>n→∞</sub> f(n)/g(n), ketika limit tersebut ada.</p>
  <h4>Poin bahasan</h4><p>Jika L = 0, f tumbuh lebih lambat daripada g dan f(n) = o(g(n)). Jika 0 &lt; L &lt; ∞, kedua fungsi tumbuh seorde dan f(n) = Θ(g(n)). Jika L = ∞, f tumbuh lebih cepat daripada g dan f(n) = ω(g(n)). Dengan demikian, kasus terakhir juga memberikan g(n) = o(f(n)).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsikan f(n) &gt; 0 dan g(n) &gt; 0 untuk semua n yang cukup besar. Notasi f = o(g) berarti rasio f/g menuju 0; f = Θ(g) berarti rasio dibatasi dari atas dan bawah oleh konstanta positif; f = ω(g) berarti rasio f/g menuju ∞. Kesimpulan limit rasio tidak bergantung pada sejumlah berhingga nilai awal fungsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung atau sederhanakan f(n)/g(n), lalu tentukan limitnya. Limit 0 menyiratkan f = O(g), limit hingga positif menyiratkan f = Θ(g), dan limit ∞ menyiratkan f = Ω(g). Kriteria ini memberikan kesimpulan yang lebih kuat berupa o, Θ, atau ω sesuai kasusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = 3n² + 5n dan g(n) = n², diperoleh f(n)/g(n) = 3 + 5/n → 3. Karena 3 positif dan berhingga, f(n) = Θ(g(n)). Latihan: tentukan hubungan asimptotik n² dan n³ dengan menghitung limit rasionya.</p>
  <h4>Batas Cakupan</h4><p>Kriteria yang dibahas berlaku ketika limit rasio ada dan penyebut positif untuk n yang cukup besar. Limit yang tidak ada tidak dengan sendirinya menentukan bahwa kedua fungsi tidak berhubungan secara asimptotik.</p>
  <h4>Keterkaitan</h4><p>Kriteria rasio memperkuat penggunaan notasi asimptotik sebagai perbandingan laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan f = Θ(g) dari limit rasio yang bernilai 0 atau ∞ adalah keliru; kedua kasus itu menyatakan laju yang berbeda secara tegas. Kesimpulan juga memerlukan rasio yang terdefinisi untuk semua n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Aturan L’Hôpital secara Hati-hati</h3></summary>
  <p><strong>Catatan:</strong> Aturan L’Hôpital digunakan pada perluasan fungsi kontinu yang dapat diturunkan, bukan diterapkan langsung pada barisan tanpa memeriksa syaratnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aturan L’Hôpital untuk menghitung limit rasio yang sesuai, kemudian menerapkan hasilnya pada nilai fungsi di bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Aturan ini relevan untuk bentuk tak tentu 0/0 atau ∞/∞ pada fungsi real. Jika fungsi pembilang dan penyebut kontinu serta dapat diturunkan pada interval yang sesuai, penyebut tidak konstan, dan limit rasio turunannya ada, aturan dapat memberikan limit rasio fungsi asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi F dan G yang memenuhi hipotesis aturan pada lingkungan tak berhingga, jika F(x)/G(x) berbentuk ∞/∞ dan lim<sub>x→∞</sub> F′(x)/G′(x) = L, maka lim<sub>x→∞</sub> F(x)/G(x) = L. Bentuk 0/0 mengikuti aturan yang sama pada batas yang sesuai. Jika f(n) = F(n) dan g(n) = G(n) pada bilangan bulat positif, limit fungsi real tersebut memberi limit pada bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu bentuk tak tentu, keterdiferensialan, dan keberadaan limit turunan. Terapkan aturan hanya jika hipotesisnya terpenuhi; pengulangan aturan memerlukan pemeriksaan ulang pada setiap tahap. Contohnya, untuk x → ∞, x/ e<sup>x</sup> berbentuk ∞/∞ dan rasio turunannya 1/e<sup>x</sup> → 0, sehingga x/e<sup>x</sup> → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan perluasan kontinu F(x) = x² dan G(x) = e<sup>x</sup>, aturan L’Hôpital memberi F′(x)/G′(x) = 2x/e<sup>x</sup>. Penerapan sekali lagi menghasilkan 2/e<sup>x</sup> → 0; jadi n²/e<sup>n</sup> → 0. Latihan: gunakan perluasan kontinu untuk membandingkan n dengan n².</p>
  <h4>Batas Cakupan</h4><p>Aturan ini bukan prosedur untuk setiap limit dan tidak menggantikan pemeriksaan bentuk tak tentu maupun syarat keterdiferensialan. Pembahasan teori umum aturan L’Hôpital termasuk ranah Kalkulus.</p>
  <h4>Keterkaitan</h4><p>Limit rasio membantu menguji perbandingan asimptotik, sedangkan aturan L’Hôpital dapat menjadi alat hitung setelah hipotesis kalkulusnya dipastikan. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham dkk. (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Mengganti rasio fungsi dengan rasio turunannya tanpa bentuk 0/0 atau ∞/∞, atau tanpa memastikan syarat aturan, tidak dibenarkan. Limit pada bilangan bulat dapat diperoleh dari limit perluasan kontinu, tetapi hanya jika perluasan tersebut memang berimpit dengan fungsi pada bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>C. Logaritma untuk Membandingkan Pangkat Besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai logaritma untuk mengubah perbandingan fungsi berpangkat menjadi perbandingan eksponen, dengan mempertahankan syarat kepositifan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan perbandingan fungsi berbentuk pangkat atau eksponensial melalui logaritma yang monoton naik.</p>
  <h4>Poin bahasan</h4><p>Untuk fungsi positif, logaritma mempertahankan urutan dan mengubah pangkat menjadi perkalian. Perbandingan a<sup>n</sup> dan n<sup>k</sup>, dengan a &gt; 1 dan k &gt; 0 tetap, dapat dilakukan melalui n ln a dan k ln n. Perbandingan n<sup>a</sup> dan n<sup>b</sup>, dengan a dan b tetap, dapat dilakukan melalui a ln n dan b ln n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x &gt; 0, ln x terdefinisi dan monoton naik. Karena itu, membandingkan f(n) dan g(n) yang positif setara dengan membandingkan ln f(n) dan ln g(n); untuk rasio, ln(f(n)/g(n)) = ln f(n) − ln g(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f(n) = a<sup>n</sup> dan g(n) = n<sup>k</sup>, maka ln(f(n)/g(n)) = n ln a − k ln n. Untuk a &gt; 1, suku linear n ln a mendominasi k ln n, sehingga rasio menuju ∞. Jika f(n) = n<sup>a</sup> dan g(n) = n<sup>b</sup>, rasionya tepat n<sup>a−b</sup>; hasilnya menuju ∞ jika a &gt; b, menuju 0 jika a &lt; b, dan sama dengan 1 jika a = b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 2<sup>n</sup> dan n<sup>10</sup>, logaritma rasio adalah n ln 2 − 10 ln n. Karena (ln n)/n → 0 dan ln 2 &gt; 0, logaritma rasio menuju ∞; akibatnya 2<sup>n</sup>/n<sup>10</sup> → ∞. Latihan: bandingkan 5<sup>n</sup> dan 3<sup>n</sup> melalui logaritma rasionya.</p>
  <h4>Batas Cakupan</h4><p>Transformasi logaritma mensyaratkan fungsi positif. Perbandingan yang melibatkan tanda berubah atau fungsi yang tidak positif perlu ditangani dengan cara lain.</p>
  <h4>Keterkaitan</h4><p>Logaritma menghubungkan perbandingan eksponensial dengan pertumbuhan suku linear pada eksponen, yang berguna untuk klasifikasi asimptotik. Sumber: Graham dkk. (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Kesimpulan ln(f/g) → ∞ berarti f/g → ∞, bukan f/g menuju nilai hingga. Penggunaan logaritma pada fungsi yang tidak positif juga tidak sah dalam bilangan real.</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan Metode Limit pada Fungsi Berosilasi</h3></summary>
  <p><strong>Catatan:</strong> Limit rasio tidak dapat mengklasifikasikan hubungan dengan kriteria limit apabila rasio tersebut tidak konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali rasio berosilasi dan membedakan kegagalan kriteria limit dari ketiadaan hubungan O, Ω, atau Θ.</p>
  <h4>Poin bahasan</h4><p>Rasio f(n)/g(n) dapat memiliki subsekuens dengan nilai limit berbeda. Dalam keadaan itu, limit rasio tidak ada, sehingga kriteria pada Subbab A tidak langsung berlaku. Namun, batas atas dan bawah rasio masih dapat digunakan untuk menguji O, Ω, atau Θ secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi berosilasi dalam konteks ini apabila rasio f(n)/g(n) tidak mendekati satu nilai tunggal. Untuk fungsi positif, Θ tetap dapat dibuktikan jika rasio dibatasi dari atas dan dari bawah oleh konstanta positif, sekalipun rasionya tidak memiliki limit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua subsekuens atau lebih. Jika rasio mempunyai limit berbeda sepanjang subsekuens, limit keseluruhan tidak ada. Selanjutnya, untuk menguji Θ, cari konstanta c<sub>1</sub>, c<sub>2</sub> &gt; 0 dan indeks n<sub>0</sub> sehingga c<sub>1</sub> ≤ f(n)/g(n) ≤ c<sub>2</sub> untuk setiap n ≥ n<sub>0</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil f(n) = n(2 + (−1)<sup>n</sup>) dan g(n) = n untuk n ≥ 1. Rasionya 2 + (−1)<sup>n</sup>, bernilai 3 untuk n genap dan 1 untuk n ganjil; kedua subsekuens tersebut memiliki nilai berbeda, sehingga limit rasio tidak ada. Namun, 1 ≤ f(n)/g(n) ≤ 3, maka f(n) = Θ(g(n)).</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas osilasi diskret sederhana. Analisis rinci fungsi osilatori dan teori konvergensi barisan tidak termasuk dalam cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara limit rasio dan batas seragam mencegah kesimpulan berlebihan saat memakai notasi asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Limit rasio yang tidak ada bukan bukti bahwa hubungan Θ tidak ada. Sebaliknya, nilai rasio yang terbatas hanya pada sebagian indeks belum membuktikan batas seragam untuk semua n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Empat Pasangan Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Empat pasangan berikut menerapkan limit rasio pada polinomial dan fungsi eksponensial, dengan setiap kesimpulan diturunkan dari limit yang terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria limit, penggunaan logaritma, dan perbandingan polinomial dalam contoh yang hasilnya dapat diverifikasi langsung.</p>
  <h4>Poin bahasan</h4><p>Contoh mencakup rasio yang menuju 0, konstanta positif, dan ∞. Dengan demikian, hasilnya memperlihatkan hubungan o, Θ, dan ω pada empat pasangan fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua fungsi berikut didefinisikan untuk bilangan bulat n ≥ 1. Notasi f = o(g), f = Θ(g), dan f = ω(g) mengikuti definisi pada Subbab A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan rasio secara aljabar jika memungkinkan. Untuk pangkat eksponensial, ambil logaritma rasio dan tentukan tandanya serta perilakunya saat n → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>(1) f(n) = n² dan g(n) = n³: f(n)/g(n) = 1/n → 0, sehingga n² = o(n³). (2) f(n) = 3n² + 5n dan g(n) = n²: rasionya 3 + 5/n → 3, sehingga f = Θ(g). (3) f(n) = n³ dan g(n) = n²: rasionya n → ∞, sehingga f = ω(g). (4) f(n) = 2<sup>n</sup> dan g(n) = n<sup>10</sup>: logaritma rasionya n ln 2 − 10 ln n → ∞, sehingga f = ω(g). Latihan: hitung limit rasio n² + 1 terhadap n².</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada pasangan fungsi eksplisit dan tidak menganalisis jumlah operasi program nyata atau kompleksitas algoritma tertentu.</p>
  <h4>Keterkaitan</h4><p>Contoh-contoh ini merangkum perbandingan fungsi yang menjadi dasar notasi asimptotik dan pengantar gagasan kompleksitas dasar. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Pada pasangan (2), limitnya 3, bukan 0, sehingga kesimpulan yang tepat adalah Θ. Pada pasangan (4), dominasi eksponensial harus dibuktikan dengan limit atau logaritma rasio, bukan hanya berdasarkan bentuk penulisannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Deret dan Penjumlahan Dasar dalam Laju Tumbuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan penjumlahan dasar untuk menentukan laju tumbuh jumlah, dengan batas pada deret aritmetika, jumlah pangkat, deret geometri, bilangan harmonik, dan pembandingan integral; pembahasan konvergensi deret tak hingga tidak termasuk cakupan.</p>
  <details>
  <summary><h3>A. Jumlah Aritmetika</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan laju tumbuh jumlah bilangan bulat positif hingga n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menafsirkan identitas ∑_{k=1}^n k = n(n+1)/2 sebagai Θ(n²).</p>
  <h4>Poin bahasan</h4><p>Pasangan suku dari ujung deret, bentuk tertutup jumlah, dan pembandingan terhadap n².</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n bilangan bulat positif, S(n) = ∑_{k=1}^n k. Pernyataan S(n) = Θ(n²) berarti terdapat konstanta positif c₁, c₂, dan n₀ sehingga c₁n² ≤ S(n) ≤ c₂n² untuk setiap n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan suku pertama dengan suku terakhir: 1+n = 2+(n−1) = ⋯ = n+1. Maka S(n) = n(n+1)/2. Untuk n ≥ 1, n²/2 ≤ S(n) ≤ n², sehingga S(n) = Θ(n²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4, S(4) = 1+2+3+4 = 10 = 4·5/2. Latihan: gunakan bentuk tertutup untuk menunjukkan bahwa ∑_{k=1}^{2n} k = Θ(n²).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada penjumlahan bilangan bulat berurutan dan laju tumbuhnya, bukan analisis operasi program yang menghasilkan jumlah tersebut.</p>
  <h4>Keterkaitan</h4><p>Identitas ini menjadi contoh langsung penggunaan batas konstan untuk menyatakan laju tumbuh jumlah. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor 1/2 pada bentuk tertutup atau menyimpulkan bahwa S(n) = Θ(n), padahal S(n) sebanding dengan n².</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas laju tumbuh jumlah pangkat dengan eksponen tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa jumlah pangkat hingga n memiliki orde satu pangkat lebih tinggi daripada suku umumnya.</p>
  <h4>Poin bahasan</h4><p>Asumsi eksponen, batas bawah dari separuh suku terakhir, dan batas atas dari n suku yang masing-masing tidak melebihi nᵈ.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil d bilangan bulat tetap dengan d ≥ 0, dan definisikan P_d(n) = ∑_{k=1}^n kᵈ untuk n ≥ 1. Eksponen d tidak berubah ketika n bertambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena kᵈ ≤ nᵈ untuk 1 ≤ k ≤ n, P_d(n) ≤ n^{d+1}. Untuk n ≥ 2, terdapat sedikitnya n/2 bilangan bulat k dengan ⌈n/2⌉ ≤ k ≤ n; setiap suku tersebut memenuhi kᵈ ≥ (n/2)ᵈ. Jadi P_d(n) ≥ n^{d+1}/2^{d+1}. Dengan demikian, P_d(n) = Θ(n^{d+1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 2, n³/8 ≤ ∑_{k=1}^n k² ≤ n³ bagi n ≥ 2, sehingga jumlah kuadrat adalah Θ(n³). Latihan: terapkan batas yang sama pada d = 3.</p>
  <h4>Batas Cakupan</h4><p>Eksponen dibatasi pada bilangan bulat tetap d ≥ 0; eksponen yang bergantung pada n dan rumus koefisien terperinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pembandingan langsung antara banyaknya suku dan ukuran suku terbesar memberikan batas asimptotik tanpa memerlukan rumus jumlah tertutup. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah n suku berpangkat d tetap berorde nᵈ; faktor banyaknya suku menambah satu pangkat n.</p>
  </details>
  <details>
  <summary><h3>C. Deret Geometri Naik, Turun, dan Konstan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan laju tumbuh jumlah geometri untuk rasio positif tetap dalam tiga rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jumlah geometri yang didominasi suku terakhir, terbatas oleh konstanta, atau tumbuh linear.</p>
  <h4>Poin bahasan</h4><p>Jumlah hingga, rasio q tetap, serta kasus q &gt; 1, 0 &lt; q &lt; 1, dan q = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk q &gt; 0, tetapkan G_q(n) = ∑_{k=0}^{n−1} qᵏ. Rasio q dianggap tetap dan tidak bergantung pada n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika q ≠ 1, G_q(n) = (qⁿ−1)/(q−1); jika q = 1, G_1(n) = n. Untuk q &gt; 1, G_q(n) = Θ(qⁿ), sebab qⁿ⁻¹ ≤ G_q(n) ≤ qⁿ/(q−1). Untuk 0 &lt; q &lt; 1, 1 ≤ G_q(n) ≤ 1/(1−q), sehingga G_q(n) = Θ(1). Untuk q = 1, G_q(n) = Θ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 2, G_2(n) = 2ⁿ−1 = Θ(2ⁿ). Untuk q = 1/2, 1 ≤ G_{1/2}(n) &lt; 2, sehingga G_{1/2}(n) = Θ(1). Latihan: tentukan orde G_3(n) dan G_1(n).</p>
  <h4>Batas Cakupan</h4><p>Rasio dibatasi pada bilangan positif tetap; deret geometri dengan rasio negatif atau rasio yang berubah terhadap n tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Bentuk tertutup jumlah geometri menunjukkan bagaimana rasio menentukan laju tumbuh seluruh jumlah. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 9.2.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan jumlah untuk 0 &lt; q &lt; 1 sebagai Θ(qⁿ); jumlahnya justru tetap terbatas dan berorde Θ(1).</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan orde pertumbuhan jumlah kebalikan bilangan bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa H_n = ∑_{k=1}^n 1/k tumbuh berorde logaritmik.</p>
  <h4>Poin bahasan</h4><p>Definisi H_n, batas melalui integral, dan kesetaraan laju tumbuh logaritma dengan basis tetap lebih dari satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan harmonik ke-n didefinisikan sebagai H_n = ∑_{k=1}^n 1/k. Logaritma pada pernyataan orde dapat diambil berbasis e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 1, perbandingan integral memberi ln(n+1) ≤ H_n ≤ 1+ln n. Karena ln(n+1) ≥ ln n dan 1+ln n ≤ (1+1/ln 2)ln n untuk n ≥ 2, diperoleh H_n = Θ(ln n).</p>
  <h4>Contoh &amp; latihan</h4><p>H_4 = 1+1/2+1/3+1/4 = 25/12. Batas integralnya adalah ln 5 ≤ 25/12 ≤ 1+ln 4. Latihan: gunakan batas tersebut untuk menyatakan orde H_{n²} terhadap n.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas orde jumlah parsial H_n; pembuktian konvergensi deret tak hingga dan teori konvergensi tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Bilangan harmonik menghubungkan penjumlahan diskret dengan pertumbuhan logaritmik melalui pembandingan luas. Sumber: Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira H_n terbatas karena suku 1/k menuju nol; jumlah parsialnya tetap meningkat dan berorde Θ(log n).</p>
  </details>
  <details>
  <summary><h3>E. Integral Pembanding untuk Batas Atas dan Bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan fungsi menurun untuk mengapit jumlah diskret dengan integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembandingan integral untuk memperoleh batas atas dan bawah yang sah bagi jumlah suku positif.</p>
  <h4>Poin bahasan</h4><p>Monoton turun, persegi panjang pada selang satuan, serta penerapan pada jumlah kebalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan f kontinu, positif, dan menurun pada [1, n+1]. Sifat menurun berarti f(x) ≥ f(y) setiap kali 1 ≤ x ≤ y ≤ n+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap selang [k, k+1], f(x) ≤ f(k); pada [k−1, k], f(x) ≥ f(k). Penjumlahan luas selang tersebut menghasilkan ∫₁ⁿ⁺¹ f(x) dx ≤ ∑_{k=1}^n f(k) ≤ f(1)+∫₁ⁿ f(x) dx. Untuk f(x) = 1/x, diperoleh ln(n+1) ≤ H_n ≤ 1+ln n.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan f(x) = 1/x dan n = 4, ln 5 ≤ H_4 = 25/12 ≤ 1+ln 4. Latihan: terapkan bentuk pembandingan yang sama pada f(x) = 1/x² dan nyatakan batas seragam atas ∑_{k=1}^n 1/k².</p>
  <h4>Batas Cakupan</h4><p>Metode dibatasi pada pembandingan integral untuk fungsi positif menurun dan jumlah berhingga; kesimpulan tentang konvergensi deret tak hingga tidak dikembangkan.</p>
  <h4>Keterkaitan</h4><p>Pembandingan integral menyediakan teknik untuk menaksir jumlah tanpa menghitung setiap suku dan mendukung batas bilangan harmonik. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah pertidaksamaan yang sama untuk kedua batas tanpa memeriksa apakah fungsi dinilai di ujung kiri atau ujung kanan setiap selang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menaksir Banyak Langkah Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan banyak langkah dalam perhitungan abstrak dengan menghitung operasi elementer berbiaya konstan, lalu menyatakan laju pertumbuhannya menggunakan notasi asimptotik. Pembahasan tidak menganalisis program atau algoritma nyata.</p>
  <details>
  <summary><h3>A. Model Operasi Elementer Konstan O(1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung langkah elementer dengan asumsi setiap operasi yang dimodelkan memerlukan biaya tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna biaya konstan dan membedakan satu operasi elementer dari rangkaian tetap operasi elementer.</p>
  <h4>Poin bahasan</h4><p>Model biaya satuan; operasi abstrak seperti penjumlahan atau perbandingan yang masing-masing dihitung sebagai satu langkah; penjumlahan biaya sejumlah tetap operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi biaya T(n), T(n) ∈ O(1) jika terdapat konstanta c &gt; 0 dan n₀ ≥ 1 sehingga 0 ≤ T(n) ≤ c untuk setiap n ≥ n₀. Dalam model ini, satu operasi elementer berbiaya 1; jumlah tetap operasi elementer juga berbiaya O(1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suatu perhitungan memuat k operasi elementer, dengan k konstanta yang tidak bergantung pada n, jumlah langkahnya k = O(1). Model ini mengasumsikan operasi yang dihitung berbiaya satuan; model ini tidak menyatakan bahwa semua operasi pada perangkat nyata memiliki biaya yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan abstrak yang terdiri atas satu penjumlahan dan dua perbandingan memerlukan 3 langkah dalam model biaya satuan, sehingga biayanya O(1). Latihan: nyatakan biaya abstrak dari 5 operasi elementer yang jumlahnya tidak bergantung pada n.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model biaya abstrak, bukan biaya perangkat keras, ukuran representasi bilangan, atau analisis program nyata.</p>
  <h4>Keterkaitan</h4><p>Model biaya elementer menjadi dasar untuk menyatakan banyak langkah sebagai fungsi ukuran masukan. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa biaya O(1) selalu berarti tepat satu langkah; O(1) mencakup setiap biaya yang dibatasi oleh konstanta untuk n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Pola Pengulangan Tunggal O(n) dan Bersarang O(n²)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjumlahkan biaya pengulangan dengan batas yang ditentukan oleh n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak langkah pada pola pengulangan tunggal dan bersarang, termasuk pola bersarang dengan batas segitiga.</p>
  <h4>Poin bahasan</h4><p>Pengulangan dengan n iterasi; biaya tetap per iterasi; dua pengulangan masing-masing dengan n iterasi; penjumlahan biaya ketika batas pengulangan bagian dalam bergantung pada indeks bagian luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 1, pengulangan tunggal yang melakukan satu operasi per iterasi memiliki T(n) = n. Dua pengulangan bersarang yang masing-masing menjalankan n iterasi memiliki T(n) = n². Notasi Θ menyatakan batas atas dan bawah yang seorde.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengulangan tunggal: T(n) = ∑<sub>i=1</sub><sup>n</sup> 1 = n = Θ(n). Dua pengulangan bersarang: T(n) = ∑<sub>i=1</sub><sup>n</sup>∑<sub>j=1</sub><sup>n</sup> 1 = n² = Θ(n²). Untuk batas segitiga, ∑<sub>i=1</sub><sup>n</sup> i = n(n + 1)/2, sehingga jumlahnya Θ(n²).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika iterasi ke-i menjalankan i operasi, untuk 1 ≤ i ≤ n, jumlah langkahnya n(n + 1)/2. Karena n²/2 ≤ n(n + 1)/2 ≤ n² untuk n ≥ 1, jumlah tersebut Θ(n²). Latihan: hitung jumlah operasi untuk dua pengulangan penuh yang masing-masing memiliki n iterasi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pola penjumlahan langkah abstrak; pemetaan pola tersebut ke kode atau algoritma tertentu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penjumlahan batas pengulangan menghubungkan model langkah elementer dengan laju pertumbuhan fungsi. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan batas pengulangan tanpa memeriksa apakah batas bagian dalam bergantung pada indeks bagian luar, atau mengabaikan biaya operasi pada setiap iterasi.</p>
  </details>
  <details>
  <summary><h3>C. Pola Pembelahan Dua O(log n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jumlah pembelahan berulang menjadi setengah hingga ukuran mencapai satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan jumlah langkah pembelahan dua dan mengenali laju pertumbuhan logaritmiknya.</p>
  <h4>Poin bahasan</h4><p>Perubahan ukuran melalui pembagian dua; hubungan jumlah langkah dengan logaritma berbasis dua; kesetaraan laju logaritma dengan perubahan basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n bilangan bulat dengan n ≥ 2, pertimbangkan urutan ukuran n, ⌊n/2⌋, ⌊n/4⌋, dan seterusnya sampai ukuran tidak lebih dari 1. Log₂ n menyatakan logaritma n berbasis 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah pembelahan adalah ⌊log₂ n⌋. Sebab, setelah k pembelahan ukurannya ⌊n/2ᵏ⌋; ukuran itu tidak lebih dari 1 tepat ketika 2ᵏ &gt; n. Dengan demikian, jumlah langkah Θ(log₂ n), yang juga Θ(log n) untuk setiap basis logaritma tetap yang lebih besar dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 16, urutan ukurannya 16, 8, 4, 2, 1, sehingga diperlukan 4 pembelahan dan ⌊log₂ 16⌋ = 4. Latihan: tentukan jumlah pembelahan untuk n = 20; hasilnya ⌊log₂ 20⌋ = 4.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembelahan deterministik pada ukuran abstrak, bukan analisis pencarian atau algoritma nyata.</p>
  <h4>Keterkaitan</h4><p>Pola pembelahan dua memperlihatkan bagaimana perubahan ukuran secara multiplikatif menghasilkan banyak langkah logaritmik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap pembelahan mengurangi ukuran dengan selisih tetap, padahal ukuran dibagi dengan faktor tetap; mencampuradukkan basis logaritma dengan laju asimptotik.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Terburuk vs Kasus Terbaik pada Perhitungan Abstrak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan biaya minimum dan maksimum di antara pilihan perhitungan abstrak yang sama-sama tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan biaya kasus terbaik dan kasus terburuk dengan mendefinisikan himpunan pilihan perhitungan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Biaya tiap pilihan; minimum sebagai kasus terbaik; maksimum sebagai kasus terburuk; perbedaan kedua ukuran tersebut dari biaya rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan pada ukuran n terdapat himpunan tak kosong pilihan perhitungan P(n), dan C(p) adalah biaya pilihan p ∈ P(n). Biaya kasus terbaik ialah B(n) = min<sub>p∈P(n)</sub> C(p), sedangkan biaya kasus terburuk ialah W(n) = max<sub>p∈P(n)</sub> C(p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan P(n), hitung biaya C(p) untuk setiap pilihan, lalu ambil minimum dan maksimum. Jika dua pilihan abstrak berbiaya n dan n² untuk n ≥ 1, maka B(n) = n dan W(n) = n², sehingga B(n) ∈ Θ(n) dan W(n) ∈ Θ(n²).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil P(n) = {p₁, p₂}, dengan C(p₁) = n dan C(p₂) = n² untuk n ≥ 1. Karena n ≤ n², kasus terbaik berbiaya n dan kasus terburuk berbiaya n². Latihan: untuk biaya n dan 3n, tentukan biaya terbaik dan terburuk; keduanya berada di Θ(n).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya berlaku pada himpunan pilihan abstrak yang dinyatakan; probabilitas pilihan dan biaya rata-rata tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Pemisahan kasus terbaik dan terburuk menentukan fungsi biaya yang kemudian dapat dibandingkan dengan notasi asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut biaya terburuk sebagai biaya rata-rata, atau menentukan minimum dan maksimum tanpa menetapkan pilihan yang dibandingkan.</p>
  </details>
  <details>
  <summary><h3>E. Mengonversi Rumus Langkah ke Notasi Θ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyederhanakan rumus langkah dengan mempertahankan suku yang menentukan laju pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah rumus biaya eksplisit menjadi notasi Θ melalui pembatasan konstanta atau perbandingan limit.</p>
  <h4>Poin bahasan</h4><p>Dominasi suku berorde tertinggi pada polinom; pengabaian faktor konstanta positif; kriteria limit untuk dua fungsi positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi tak negatif f dan g yang positif untuk n cukup besar, f(n) ∈ Θ(g(n)) jika terdapat konstanta c₁ &gt; 0, c₂ &gt; 0, dan n₀ ≥ 1 sehingga c₁g(n) ≤ f(n) ≤ c₂g(n) untuk setiap n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n) = 3n² + 2n + 7 dan n ≥ 1, berlaku 3n² ≤ f(n) ≤ 12n², sehingga f(n) ∈ Θ(n²). Secara umum, jika lim<sub>n→∞</sub> f(n)/g(n) = L dengan 0 &lt; L &lt; ∞, maka f(n) ∈ Θ(g(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = 3n² + 2n + 7 dan g(n) = n², limit f(n)/g(n) = lim<sub>n→∞</sub>(3 + 2/n + 7/n²) = 3, sehingga f(n) ∈ Θ(n²). Latihan: tentukan kelas Θ dari 5n³ + 4n untuk n ≥ 1; hasilnya Θ(n³).</p>
  <h4>Batas Cakupan</h4><p>Metode limit digunakan di sini hanya untuk membandingkan laju pertumbuhan fungsi biaya; teori barisan dan pembuktian konvergensi merupakan cakupan Kalkulus atau Analisis Real.</p>
  <h4>Keterkaitan</h4><p>Pengubahan rumus langkah menjadi Θ merangkum laju pertumbuhan dengan batas atas dan bawah seorde. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku tanpa memastikan suku yang dipertahankan mendominasi, atau menyatakan Θ dari limit yang nol atau tak hingga tanpa analisis tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mengklasifikasikan Fungsi dan Tabel Perbandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun cara mengidentifikasi fungsi, membandingkan kelas pertumbuhannya, dan membaca tabel perbandingan dengan domain serta syarat yang jelas. Pembahasan dibatasi pada fungsi diskret untuk pemodelan laju tumbuh dan kompleksitas dasar, bukan analisis program nyata, kompleksitas lanjut, atau teori konvergensi.</p>
  <details>
  <summary><h3>A. Kolom identitas fungsi dan domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara menyatakan fungsi beserta domain dan asumsi yang diperlukan agar perbandingan laju tumbuh bermakna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi variabel, domain, basis logaritma, dan syarat keasimtotikan untuk setiap fungsi yang akan dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Gunakan variabel bilangan bulat positif n ∈ ℕ⁺ sebagai ukuran masukan. Untuk fungsi logaritma, tetapkan basis 2 dan batasi n ≥ 1. Fungsi √n, n, n log₂ n, n², 2ⁿ, dan n! juga didefinisikan pada n ∈ ℕ⁺. Fungsi konstan 1 bernilai 1 untuk setiap n ∈ ℕ⁺. Nyatakan secara terpisah domain fungsi dan syarat n ≥ n₀ yang berlaku dalam perbandingan asimtotik.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f: ℕ⁺ → ℝ≥0 memetakan ukuran masukan n ke nilai tak negatif. Untuk n! digunakan definisi n! = 1·2·…·n. Notasi log₂ n berarti logaritma berbasis 2; penggantian basis ke basis tetap lain hanya mengalikan fungsi dengan konstanta positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengisi identitas fungsi, tuliskan nama fungsi, rumus, domain, serta konvensi yang digunakan. Contoh: f(n) = n log₂ n, dengan n ∈ ℕ⁺. Ketika menyatakan hubungan asimtotik, sebutkan atau pastikan adanya ambang n₀ ∈ ℕ⁺ sehingga hubungan berlaku untuk setiap n ≥ n₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = √n, domain yang digunakan ialah ℕ⁺ dan f(n) ≥ 0. Untuk g(n) = log₂ n, domain yang sama memberi g(1) = 0 dan g(n) ≥ 0. Latihan: tuliskan identitas, domain, dan nilai pada n = 1 untuk h(n) = n!, lalu lakukan hal yang sama untuk p(n) = 1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas definisi fungsi pada bilangan real secara umum, teori barisan, ataupun konvergensi. Domain diskret dipilih karena ukuran masukan dan jumlah langkah dasar biasanya berupa bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Identifikasi fungsi dan penetapan domain menjadi prasyarat untuk membaca laju pertumbuhan serta notasi asimtotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan domain, mencampuradukkan n sebagai ukuran masukan dengan konstanta, atau memakai logaritma tanpa menyatakan basis dan domain. Dalam perbandingan asimtotik, perilaku pada nilai n yang terbatas tidak menggantikan syarat berlaku untuk semua n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Kolom kelas O, Ω, Θ, dan urutan laju</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan batas atas, batas bawah, batas ketat, dan batas tegas serta menghubungkannya dengan urutan pertumbuhan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan fungsi dengan notasi asimtotik secara tepat dan menyusun urutan laju tumbuh berdasarkan perilaku akhirnya.</p>
  <h4>Poin bahasan</h4><p>O menyatakan batas atas asimtotik, Ω menyatakan batas bawah asimtotik, dan Θ menyatakan batas ketat. Notasi o dan ω menyatakan batas atas dan batas bawah yang tegas. Urutan laju membandingkan fungsi ketika n membesar, bukan membandingkan nilai pada satu n tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi tak negatif f dan g, f(n) ∈ O(g(n)) jika terdapat c &gt; 0 dan n₀ ∈ ℕ⁺ sehingga f(n) ≤ c g(n) untuk setiap n ≥ n₀. f(n) ∈ Ω(g(n)) jika terdapat c &gt; 0 dan n₀ sehingga f(n) ≥ c g(n) untuk setiap n ≥ n₀. f(n) ∈ Θ(g(n)) jika terdapat c₁, c₂ &gt; 0 dan n₀ sehingga c₁g(n) ≤ f(n) ≤ c₂g(n) untuk setiap n ≥ n₀. f(n) ∈ o(g(n)) jika untuk setiap c &gt; 0 terdapat n₀ sehingga f(n) &lt; c g(n) untuk setiap n ≥ n₀. f(n) ∈ ω(g(n)) jika untuk setiap c &gt; 0 terdapat n₀ sehingga f(n) &gt; c g(n) untuk setiap n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fungsi positif yang perbandingannya memiliki limit, hitung L = lim<sub>n→∞</sub> f(n)/g(n). Jika L = 0, f ∈ o(g); jika 0 &lt; L &lt; ∞, f ∈ Θ(g); jika L = ∞, f ∈ ω(g). Dalam setiap kasus tersebut, f ∈ O(g) ketika limitnya 0 atau berhingga, dan f ∈ Ω(g) ketika limitnya positif atau tak hingga. Urutan fungsi umum adalah 1 ≺ log₂ n ≺ √n ≺ n ≺ n log₂ n ≺ n² ≺ 2ⁿ ≺ n!, dengan f ≺ g berarti f ∈ o(g).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = 3n + 2 dan g(n) = n, rasio f(n)/g(n) = 3 + 2/n memiliki limit 3; karena 0 &lt; 3 &lt; ∞, f ∈ Θ(g). Latihan: klasifikasikan f(n) = n dan g(n) = n² dengan uji rasio.</p>
  <h4>Batas Cakupan</h4><p>Uji limit digunakan sebagai metode perbandingan fungsi, bukan sebagai pembahasan teori barisan atau pembuktian umum teorema konvergensi. Urutan laju dibatasi pada fungsi-fungsi dasar yang tercantum dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Definisi O, Ω, dan Θ menyediakan bahasa untuk menyatakan batas pertumbuhan; o dan ω memperhalus perbandingan dengan membedakan laju yang benar-benar lebih kecil atau lebih besar. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f ∈ O(g) berarti f tumbuh tepat seperti g; klaim tersebut memerlukan Θ. Kesalahan lain ialah menukar arah perbandingan pada Ω atau menyimpulkan f ∈ Θ(g) hanya dari adanya batas atas.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan 8 fungsi umum dari 1 sampai n!</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan delapan fungsi dengan domain dan relasi asimtotik yang konsisten, dari fungsi konstan hingga faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menggunakan tabel fungsi acuan untuk membandingkan laju tumbuh secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Semua baris menggunakan n ∈ ℕ⁺ dan logaritma berbasis 2. Kolom urutan menyatakan hubungan tegas antara baris yang berurutan, sedangkan kolom kelas memberikan kelas Θ sebagai representasi laju fungsi pada baris tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol f ≺ g berarti f ∈ o(g), sehingga f tumbuh lebih lambat daripada g. Kolom kelas Θ menyatakan kelas ketat fungsi yang tercantum, bukan seluruh kelas O atau Ω yang juga mungkin memuatnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa domain, lalu bandingkan fungsi berurutan melalui rasio atau sifat pertumbuhannya. Tabel berikut berlaku untuk perbandingan asimtotik saat n → ∞.</p>
  <h4>Contoh &amp; latihan</h4><table><thead><tr><th>Urutan</th><th>Fungsi f(n)</th><th>Domain</th><th>Kelas ketat</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>n ∈ ℕ⁺</td><td>Θ(1)</td></tr><tr><td>2</td><td>log₂ n</td><td>n ∈ ℕ⁺</td><td>Θ(log₂ n)</td></tr><tr><td>3</td><td>√n</td><td>n ∈ ℕ⁺</td><td>Θ(√n)</td></tr><tr><td>4</td><td>n</td><td>n ∈ ℕ⁺</td><td>Θ(n)</td></tr><tr><td>5</td><td>n log₂ n</td><td>n ∈ ℕ⁺</td><td>Θ(n log₂ n)</td></tr><tr><td>6</td><td>n²</td><td>n ∈ ℕ⁺</td><td>Θ(n²)</td></tr><tr><td>7</td><td>2ⁿ</td><td>n ∈ ℕ⁺</td><td>Θ(2ⁿ)</td></tr><tr><td>8</td><td>n!</td><td>n ∈ ℕ⁺</td><td>Θ(n!)</td></tr></tbody></table><p>Urutan tegasnya ialah 1 ≺ log₂ n ≺ √n ≺ n ≺ n log₂ n ≺ n² ≺ 2ⁿ ≺ n!. Latihan: tentukan dua fungsi berturutan dalam tabel yang mengapit laju pertumbuhan n log₂ n.</p>
  <h4>Batas Cakupan</h4><p>Tabel ini memuat fungsi acuan dasar dan tidak dimaksudkan sebagai katalog semua fungsi yang mungkin. Relasi antara 2ⁿ dan n! adalah relasi akhirnya: 2ⁿ ≤ n! untuk setiap n ≥ 4, dan 2ⁿ &lt; n! untuk setiap n ≥ 5.</p>
  <h4>Keterkaitan</h4><p>Tabel merangkum hierarki pertumbuhan yang digunakan saat membandingkan fungsi kompleksitas dasar. Sumber: Cormen dkk. (2022), Ch. 3.2; Graham dkk. (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Membaca urutan tabel sebagai pernyataan bahwa setiap baris selalu bernilai lebih kecil untuk setiap n, atau mengabaikan bahwa relasi asimtotik hanya mensyaratkan perilaku untuk n yang cukup besar. Pada n = 1, misalnya, log₂ n = 0, sedangkan fungsi konstan 1 bernilai 1.</p>
  </details>
  <details>
  <summary><h3>D. Uji konsistensi antar baris tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah relasi yang diklaim antara pasangan fungsi selaras dengan definisi dan syarat asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi urutan fungsi dengan uji rasio dan memastikan bahwa klaim O, Ω, Θ, o, dan ω tidak bertentangan.</p>
  <h4>Poin bahasan</h4><p>Untuk fungsi positif, rasio f/g membantu menguji hubungan antarbaris. Limit nol mendukung f ∈ o(g), limit positif berhingga mendukung f ∈ Θ(g), dan limit tak hingga mendukung f ∈ ω(g). Konsistensi juga dapat diperiksa melalui transitivitas hubungan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi f ≺ g bersifat transitif: jika f ∈ o(g) dan g ∈ o(h), maka f ∈ o(h). Jika f ∈ Θ(g), pertukaran kedua fungsi tetap memberi g ∈ Θ(f). Namun, f ∈ O(g) saja tidak menyiratkan g ∈ O(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio untuk pasangan berurutan, lalu cocokkan hasilnya dengan klaim tabel. Sebagai pemeriksaan, (log₂ n)/√n → 0, √n/n → 0, dan (n log₂ n)/n² = (log₂ n)/n → 0. Untuk pasangan terakhir dalam tabel, n!/2ⁿ ≥ 1 untuk n ≥ 4; selain itu, (n + 1)!/2ⁿ⁺¹ dibagi n!/2ⁿ sama dengan (n + 1)/2, sehingga rasio n!/2ⁿ meningkat tanpa batas mulai dari nilai 5!/2⁵ = 3,75 pada n = 5 (dengan faktor pengali langkah berikutnya (n+1)/2 ≥ 3). Dengan demikian, 2ⁿ ∈ o(n!).</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio n/n² = 1/n → 0, jadi n ∈ o(n²), n ∈ O(n²), dan n ∉ Ω(n²). Latihan: gunakan rasio untuk memeriksa n log₂ n ≺ n², dengan identitas (n log₂ n)/n² = (log₂ n)/n.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan difokuskan pada fungsi dalam tabel dan relasi asimtotiknya. Pembuktian sifat analisis yang lebih umum serta kajian konvergensi di luar perbandingan fungsi tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Uji rasio memperkuat pembacaan tabel dan mencegah pencampuran batas atas dengan batas ketat. Sumber: Graham dkk. (1994), Ch. 9.1–9.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rasio yang meningkat pada sejumlah nilai awal dengan bukti limit tak hingga, atau menganggap relasi O dapat dibalik. Untuk n! dan 2ⁿ, argumen rasio berulang di atas menunjukkan bahwa perbandingan akhirnya memang menuju tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Menempatkan fungsi campuran seperti n log n + n<sup>1.5</sup></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan kelas fungsi campuran dengan mengidentifikasi suku yang mendominasi dan memverifikasi bahwa suku lain tidak mengubah kelas ketatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan fungsi yang terdiri atas beberapa suku tanpa menghilangkan ketergantungan pada domain dan konstanta positif.</p>
  <h4>Poin bahasan</h4><p>Untuk jumlah suku tak negatif yang jumlahnya tetap, suku dengan laju terbesar mendominasi kelas Θ. Fungsi n log₂ n + n<sup>1.5</sup> menjadi contoh perbandingan antara suku polinomial-logaritmik dan suku berpangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil f(n) = n log₂ n + n<sup>1.5</sup> untuk n ∈ ℕ⁺. Dominasi asimtotik berarti suku yang lebih kecil berada dalam o(suku yang lebih besar), sehingga jumlah kedua suku berada dalam Θ(suku yang lebih besar), selama suku-sukunya tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan suku pertama dengan suku kedua: (n log₂ n)/n<sup>1.5</sup> = (log₂ n)/√n → 0. Oleh karena itu n log₂ n ∈ o(n<sup>1.5</sup>). Untuk setiap n ≥ 1 berlaku 0 ≤ f(n) dan f(n) ≤ 2n<sup>1.5</sup>, sedangkan f(n) ≥ n<sup>1.5</sup>. Maka n<sup>1.5</sup> ≤ f(n) ≤ 2n<sup>1.5</sup> untuk setiap n ≥ 1, sehingga f ∈ Θ(n<sup>1.5</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, fungsi 7n² + 4n log₂ n + 9 memiliki semua suku tak negatif. Karena (n log₂ n)/n² = (log₂ n)/n → 0 dan 1/n² → 0, diperoleh 7n² ≤ 7n² + 4n log₂ n + 9 ≤ 20n² untuk n ≥ 1; jadi fungsi tersebut berada dalam Θ(n²). Latihan: tentukan kelas ketat 3n<sup>1.5</sup> + 2n log₂ n dengan membandingkan rasio kedua sukunya.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini diterapkan pada jumlah tetap suku tak negatif dalam fungsi dasar. Pembahasan tidak mencakup pembatalan suku bertanda, deret tak hingga, atau analisis kompleksitas lanjut.</p>
  <h4>Keterkaitan</h4><p>Pemilihan suku dominan menerapkan aturan penyederhanaan dan hierarki laju pertumbuhan untuk memperoleh kelas ketat fungsi campuran. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham dkk. (1994), Ch. 9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku dengan pangkat terbesar selalu dominan tanpa membandingkan faktor logaritmik, mengabaikan tanda suku, atau menyimpulkan Θ hanya dari satu batas. Klaim Θ memerlukan batas atas dan batas bawah yang berlaku untuk semua n yang cukup besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sifat Logaritma dan Eksponensial Asimptotik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan logaritma dan eksponensial dalam perbandingan laju tumbuh, termasuk faktorial, perubahan basis, serta fungsi kuasi-polinomial. Logaritma ditulis dengan basis tetap yang lebih besar dari 1, kecuali jika basis dinyatakan secara eksplisit.</p>
  <details>
  <summary><h3>A. Mengapa log(n!) = Θ(n log n)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan laju tumbuh logaritma faktorial melalui batas integral dan definisi Θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa logaritma faktorial tumbuh seorde dengan n log n, tanpa menganggap log(n!) sama dengan n log n.</p>
  <h4>Poin bahasan</h4><p>Gunakan log(n!) = ∑<sub>k=1</sub><sup>n</sup> log k dan sifat bahwa log x meningkat untuk x ≥ 1. Untuk logaritma natural, batas integral memberikan n ln n − n + 1 ≤ ln(n!) ≤ n ln n bagi n ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) = Θ(g(n)) berarti terdapat konstanta c<sub>1</sub>, c<sub>2</sub> &gt; 0 dan n<sub>0</sub> sehingga 0 ≤ c<sub>1</sub>g(n) ≤ f(n) ≤ c<sub>2</sub>g(n) untuk semua n ≥ n<sub>0</sub>. Perubahan dari ln ke log dengan basis tetap lebih besar dari 1 hanya mengalikan nilai dengan konstanta positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 5, n ln n − n + 1 ≥ ½n ln n, sebab ½n ln n ≥ n − 1. Bersama batas atas ln(n!) ≤ n ln n, diperoleh ½n ln n ≤ ln(n!) ≤ n ln n, sehingga ln(n!) = Θ(n ln n), dan karena itu log(n!) = Θ(n log n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5, batas tersebut memberi ½·5 ln 5 ≤ ln(5!) ≤ 5 ln 5; yakni kira-kira 4,02 ≤ 4,79 ≤ 8,05. Latihan: buktikan batas atas dengan membandingkan setiap suku ln k dengan ln n.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada orde asimptotik logaritma faktorial. Rumus Stirling dan penerapannya untuk pendekatan numerik terperinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Hasil ini menghubungkan penjumlahan logaritma dengan perbandingan laju tumbuh dan estimasi jumlah langkah dasar. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Mengganti log(n!) dengan n log n sebagai persamaan tepat mengabaikan selisih yang bertumbuh; kesimpulan yang benar di sini adalah kesetaraan orde Θ.</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan log(log n) vs akar n<sup>ε</sup></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan log(log n) dengan n<sup>ε</sup> untuk ε tetap positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa log(log n) tumbuh lebih lambat daripada setiap pangkat positif n<sup>ε</sup>.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dilakukan melalui rasio dan perubahan variabel t = ln n. Untuk n cukup besar, log(log n) terdefinisi dan bernilai positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ε &gt; 0 tetap, f(n) = o(g(n)) berarti lim<sub>n→∞</sub> f(n)/g(n) = 0. Basis logaritma yang tetap lebih besar dari 1 tidak mengubah kesimpulan orde.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan logaritma natural, tetapkan t = ln n sehingga t → ∞. Rasio ln(ln n)/n<sup>ε</sup> menjadi ln t/e<sup>εt</sup> dan menuju 0; misalnya, untuk t ≥ 1 berlaku ln t ≤ t, sedangkan t/e<sup>εt</sup> → 0. Jadi log(log n) = o(n<sup>ε</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ε = ½, diperoleh log(log n) = o(√n). Latihan: gunakan perubahan variabel yang sama untuk ε = 2.</p>
  <h4>Batas Cakupan</h4><p>ε dianggap konstanta positif yang tidak bergantung pada n. Kajian konvergensi barisan secara umum berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini memberi contoh penggunaan limit untuk menetapkan urutan laju tumbuh fungsi logaritmik dan pangkat. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Kesimpulan tidak berlaku dengan ε = 0, sebab n<sup>0</sup> = 1 dan log(log n) tidak menuju 0.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Basis Eksponen a<sup>log<sub>b</sub> n</sup> = n<sup>log<sub>b</sub> a</sup></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan identitas perubahan basis yang mengubah eksponen logaritmik menjadi pangkat dalam n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas a<sup>log<sub>b</sub> n</sup> = n<sup>log<sub>b</sub> a</sup> dengan syarat domain yang benar.</p>
  <h4>Poin bahasan</h4><p>Identitas berlaku untuk a &gt; 0, b &gt; 0, b ≠ 1, dan n &gt; 0. Bentuk ini berguna untuk mengenali pangkat polinomial ketika eksponen memuat logaritma n.</p>
  <h4>Definisi &amp; notasi</h4><p>log<sub>b</sub> x adalah pangkat y yang memenuhi b<sup>y</sup> = x, dengan b &gt; 0 dan b ≠ 1. Dalam notasi asimptotik, a dan b diperlakukan sebagai konstanta tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan y = log<sub>b</sub> n. Maka b<sup>y</sup> = n dan a<sup>log<sub>b</sub> n</sup> = a<sup>y</sup>. Karena log<sub>b</sub> a = z berarti b<sup>z</sup> = a, hasilnya setara dengan (b<sup>y</sup>)<sup>z</sup> = n<sup>z</sup> = n<sup>log<sub>b</sub> a</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 8 dan b = 2, log<sub>2</sub> 8 = 3, sehingga 8<sup>log<sub>2</sub> n</sup> = n<sup>3</sup>. Latihan: nyatakan 5<sup>log<sub>2</sub> n</sup> sebagai pangkat n.</p>
  <h4>Batas Cakupan</h4><p>Identitas dibahas untuk bilangan real positif dan basis tetap; kasus basis atau eksponen yang bergantung pada n tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Identitas ini menyederhanakan fungsi eksponensial-logaritmik menjadi pangkat sehingga orde pertumbuhannya dapat dibandingkan. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar a dan b tanpa mengubah hasil: identitas tersebut memerlukan eksponen log<sub>b</sub> n dan menghasilkan pangkat log<sub>b</sub> a.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Kuasi-Polinomial n<sup>log n</sup></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan n<sup>log n</sup> di antara fungsi polinomial dan fungsi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat laju tumbuh n<sup>log n</sup> dengan basis logaritma tetap dan lebih besar dari 1.</p>
  <h4>Poin bahasan</h4><p>Untuk basis logaritma b &gt; 1, identitas n<sup>log<sub>b</sub> n</sup> = b<sup>(log<sub>b</sub> n)<sup>2</sup></sup> memperlihatkan bentuk eksponensial kuadrat-logaritmiknya. Fungsi ini tumbuh lebih cepat daripada setiap n<sup>k</sup> dengan k tetap, tetapi lebih lambat daripada setiap c<sup>n</sup> dengan c &gt; 1 tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah kuasi-polinomial di sini merujuk pada n<sup>log<sub>b</sub> n</sup> untuk basis b &gt; 1 tetap. Pilihan basis mengubah fungsi dengan pangkat tetap: jika logaritma diubah basis, eksponen log<sub>b</sub> n hanya dikalikan konstanta positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk k tetap, log(n<sup>log<sub>b</sub> n</sup>/n<sup>k</sup>) = (log<sub>b</sub> n − k)log n, yang menuju ∞, sehingga n<sup>log<sub>b</sub> n</sup>/n<sup>k</sup> → ∞. Untuk c &gt; 1, log(n<sup>log<sub>b</sub> n</sup>/c<sup>n</sup>) = (log<sub>b</sub> n)log n − n log c → −∞, sehingga n<sup>log<sub>b</sub> n</sup>/c<sup>n</sup> → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan basis 2, n<sup>log<sub>2</sub> n</sup> = 2<sup>(log<sub>2</sub> n)<sup>2</sup></sup>. Untuk n = 16, nilainya 16<sup>4</sup> = 65.536. Latihan: tuliskan n<sup>log<sub>2</sub> n</sup> sebagai 2 berpangkat suatu fungsi logaritma.</p>
  <h4>Batas Cakupan</h4><p>Istilah dan perbandingan dibatasi pada basis tetap serta eksponen konstan k dan c. Analisis kompleksitas lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Posisi fungsi ini dalam urutan laju tumbuh membantu membandingkan model jumlah langkah dasar tanpa menganalisis program nyata. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>n<sup>log n</sup> bukan polinomial berderajat tetap; derajat efektif log n meningkat tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung 3 Identitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan tiga identitas logaritma dan eksponensial untuk menyederhanakan bentuk serta membaca lajunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengubahan bentuk fungsi menggunakan identitas yang sahih dan konstanta tetap.</p>
  <h4>Poin bahasan</h4><p>Contoh mencakup eksponen logaritmik, logaritma pangkat, dan pangkat logaritmik. Setiap transformasi mempertahankan domain positif yang diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam semua contoh, log<sub>2</sub> berarti logaritma berbasis 2 dan n adalah bilangan real positif. Identitas dasar yang digunakan ialah a<sup>log<sub>b</sub> n</sup> = n<sup>log<sub>b</sub> a</sup>, log<sub>b</sub>(x<sup>r</sup>) = r log<sub>b</sub> x untuk x &gt; 0, dan (b<sup>u</sup>)<sup>v</sup> = b<sup>uv</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas pertama: 3<sup>log<sub>2</sub> n</sup> = n<sup>log<sub>2</sub> 3</sup>. Identitas kedua: log<sub>2</sub>(8<sup>n</sup>) = n log<sub>2</sub> 8 = 3n. Identitas ketiga: n<sup>log<sub>2</sub> n</sup> = (2<sup>log<sub>2</sub> n</sup>)<sup>log<sub>2</sub> n</sup> = 2<sup>(log<sub>2</sub> n)<sup>2</sup></sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4, identitas pertama memberi 3<sup>log<sub>2</sub> 4</sup> = 3<sup>2</sup> = 9 = 4<sup>log<sub>2</sub> 3</sup>. Latihan: sederhanakan 5<sup>log<sub>3</sub> n</sup> dan log<sub>2</sub>(16<sup>n</sup>).</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya menggunakan identitas aljabar logaritma dan eksponensial untuk membandingkan bentuk fungsi; penerapan pada algoritma tertentu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Ketiga identitas menjadi perangkat penyederhanaan sebelum menentukan O, Ω, atau Θ bagi fungsi yang dibangun dari logaritma dan eksponensial. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggunakan logaritma dari bilangan nonpositif atau menghilangkan faktor n pada log<sub>2</sub>(8<sup>n</sup>); sifat pangkat memberi n log<sub>2</sub> 8, bukan sekadar log<sub>2</sub> 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Notasi Asimptotik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoreksi kekeliruan dalam membaca dan menuliskan notasi asimptotik, dengan menekankan perbedaan jenis batas, perlakuan terhadap eksponen, bentuk pernyataan, syarat definisi, dan pemeriksaan hasil.</p>
  <details>
  <summary><h3>A. Menyamakan O dengan Batas Ketat atau Kasus Terburuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan batas atas asimptotik dari batas ketat dan dari cara memilih kasus masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menafsirkan O(g(n)) sebagai batas atas asimptotik, bukan otomatis sebagai batas ketat atau ukuran kasus terburuk.</p>
  <h4>Poin bahasan</h4><p>Pernyataan f(n) ∈ O(g(n)) hanya menjamin adanya batas atas hingga faktor konstanta untuk n yang cukup besar. Batas ketat dinyatakan dengan Θ(g(n)), yang mensyaratkan batas atas dan batas bawah seorde. Kasus terburuk adalah pilihan skenario masukan dalam pemodelan, bukan makna simbol O itu sendiri; suatu fungsi biaya kasus terburuk tetap dapat dinyatakan dengan O, Ω, atau Θ sesuai batas yang terbukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi yang akhirnya non-negatif, f(n) ∈ O(g(n)) berarti terdapat c &gt; 0 dan n₀ &gt; 0 sehingga 0 ≤ f(n) ≤ c g(n) untuk setiap n ≥ n₀. Adapun f(n) ∈ Θ(g(n)) memerlukan konstanta c₁, c₂ &gt; 0 dan n₀ &gt; 0 sehingga c₁g(n) ≤ f(n) ≤ c₂g(n) untuk setiap n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan O, cari satu konstanta pengali positif dan satu ambang yang membuat ketaksamaan atas berlaku. Untuk membuktikan Θ, buktikan pula ketaksamaan bawah dengan konstanta positif. Jangan menyimpulkan Θ hanya dari bukti O.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n) = 3n + 2 dan n ≥ 1, berlaku 0 ≤ f(n) ≤ 5n, sehingga f(n) ∈ O(n). Selain itu, 3n ≤ f(n) untuk n ≥ 1, sehingga f(n) ∈ Θ(n). Latihan: tentukan apakah bukti f(n) ≤ 5n saja cukup untuk menyimpulkan f(n) ∈ Θ(n); jelaskan syarat yang masih diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada definisi batas asimptotik dan pembedaan istilah kasus. Penentuan kasus pada algoritma nyata dan analisis kinerja program termasuk kajian Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pembedaan O, Ω, dan Θ menjadi dasar untuk membaca klaim laju tumbuh pada subbab lain. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap O sebagai Θ, atau menganggap kata “terburuk” sudah terkandung dalam simbol O. Kedua anggapan itu keliru: jenis batas dan skenario yang dianalisis merupakan dua hal berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Menghapus Koefisien di dalam Eksponen 2<sup>2n</sup> vs 2<sup>n</sup></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa konstanta pengali pada eksponen dapat mengubah kelas laju tumbuh secara mendasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan pengabaian faktor konstanta di luar fungsi dari perubahan konstanta yang berada di dalam eksponen.</p>
  <h4>Poin bahasan</h4><p>Dalam notasi asimptotik, faktor konstanta positif di luar fungsi dapat diabaikan saat membandingkan kelas Θ, tetapi koefisien pada eksponen tidak boleh dihapus begitu saja. Identitas 2<sup>2n</sup> = 4<sup>n</sup> memperlihatkan laju yang berbeda dari 2<sup>n</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f(n) ∈ O(g(n)) memerlukan rasio f(n)/g(n) terbatas dari atas untuk n yang cukup besar, apabila g(n) positif. Perbandingan 2<sup>2n</sup>/2<sup>n</sup> = 2<sup>n</sup> tidak terbatas ketika n bertambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan eksponen menggunakan aturan pangkat terlebih dahulu, lalu bandingkan rasio fungsi. Karena 2<sup>2n</sup> = 4<sup>n</sup> dan 2<sup>2n</sup>/2<sup>n</sup> = 2<sup>n</sup> → ∞, maka 2<sup>2n</sup> ∉ O(2<sup>n</sup>). Sebaliknya, 2<sup>n</sup> ∈ O(2<sup>2n</sup>) untuk n ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan 7·2<sup>n</sup> dan 2<sup>n</sup>: rasionya selalu 7, sehingga keduanya seorde, yakni 7·2<sup>n</sup> ∈ Θ(2<sup>n</sup>). Latihan: sederhanakan 3<sup>2n</sup> dan bandingkan dengan 3<sup>n</sup> melalui rasionya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perbandingan fungsi eksponensial dasar. Analisis fungsi lebih lanjut dan kajian kompleksitas lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Ketelitian pada bentuk fungsi diperlukan sebelum menerapkan aturan penyederhanaan atau metode limit. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus angka 2 pada eksponen dan menyatakan 2<sup>2n</sup> ∈ Θ(2<sup>n</sup>). Perbandingan rasio menunjukkan bahwa klaim tersebut salah.</p>
  </details>
  <details>
  <summary><h3>C. Menempatkan O pada Sisi Kiri Persamaan secara Keliru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pernyataan keanggotaan kelas fungsi dari kesetaraan fungsi biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan klaim asimptotik secara tepat dan menghindari perlakuan O(g) sebagai satu fungsi tertentu.</p>
  <h4>Poin bahasan</h4><p>O(g) menyatakan suatu kelas fungsi yang dibatasi secara asimptotik oleh g. Bentuk yang jelas untuk klaim adalah f ∈ O(g), atau secara konvensional f = O(g) dengan makna asimptotik yang telah disepakati. Bentuk O(g) = f tidak tepat sebagai kesetaraan fungsi biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>O(g) = {f: terdapat c &gt; 0 dan n₀ &gt; 0 sehingga |f(n)| ≤ c|g(n)| untuk setiap n ≥ n₀}. Simbol ∈ menyatakan keanggotaan f dalam kelas tersebut; tanda = pada penulisan konvensional f = O(g) bukan kesetaraan titik demi titik antara f dan satu fungsi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penulisan formal yang tidak ambigu, nyatakan f ∈ O(g), f ∈ Ω(g), atau f ∈ Θ(g). Jika memakai bentuk f = O(g), jelaskan bahwa tanda sama dengan dipakai sebagai konvensi asimptotik, bukan kesetaraan fungsi biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Tulisan 3n + 2 ∈ O(n) menyatakan keanggotaan kelas dan benar. Tulisan O(n) = 3n + 2 memperlakukan kelas fungsi seolah-olah satu fungsi tunggal. Latihan: ubah klaim “n² = O(n³)” menjadi notasi keanggotaan yang eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup konvensi penulisan O, Ω, dan Θ, bukan teori himpunan fungsi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kelas fungsi mendukung penggunaan notasi asimptotik secara konsisten pada perbandingan laju tumbuh. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis O(g) = f tanpa menjelaskan bahwa O(g) adalah kelas fungsi, atau menafsirkan f = O(g) sebagai kesamaan nilai f(n) dan g(n). Notasi tersebut menyatakan batas pertumbuhan, bukan identitas nilai.</p>
  </details>
  <details>
  <summary><h3>D. Lupa Memeriksa n₀ &gt; 0 dan Fungsi Non-Negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan syarat ambang dan tanda fungsi dalam definisi batas asimptotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memeriksa domain, ambang n₀, dan syarat tanda sebelum menerapkan definisi O atau Θ.</p>
  <h4>Poin bahasan</h4><p>Dalam definisi pada bilangan bulat positif, n₀ harus merupakan ambang positif dan ketaksamaan harus berlaku untuk setiap n ≥ n₀. Bentuk definisi sederhana sering mengandaikan fungsi akhirnya non-negatif. Untuk fungsi bertanda, nilai mutlak memberi formulasi yang sesuai untuk batas atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi bernilai riil, f ∈ O(g) dapat didefinisikan dengan |f(n)| ≤ c|g(n)| untuk suatu c &gt; 0 dan n₀ &gt; 0, bagi semua n ≥ n₀. Jika f dan g akhirnya non-negatif, bentuk ini setara dengan definisi menggunakan 0 ≤ f(n) ≤ c g(n), dengan syarat g juga akhirnya non-negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan domain, pilih n₀ positif, lalu uji ketaksamaan untuk seluruh n ≥ n₀, bukan hanya untuk beberapa nilai awal. Jika menggunakan bentuk tanpa nilai mutlak, pastikan fungsi yang terlibat memenuhi asumsi non-negatif mulai dari ambang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n ≥ 1, berlaku 0 ≤ n + 1 ≤ 2n, sehingga n + 1 ∈ O(n) dengan c = 2 dan n₀ = 1. Untuk f(n) = −n, bentuk f(n) ≤ c n saja tidak menunjukkan batas atas bermakna; formulasi |f(n)| ≤ c|n| berlaku dengan c = 1 dan n₀ = 1. Latihan: tentukan c dan n₀ yang membuktikan n² + 3n ∈ O(n²) untuk n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas syarat definisi pada fungsi diskret satu variabel. Teori konvergensi barisan dan pembahasan analisis real bukan cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ambang dan tanda diperlukan dalam bukti langsung maupun perbandingan limit. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan n₀ = 0 ketika definisi menetapkan ambang positif, atau menerapkan ketaksamaan tanpa memeriksa tanda fungsi. Pilih ambang yang sah dan pastikan asumsi definisi terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri 5 Langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan yang dapat diterapkan sebelum menerima atau menulis klaim asimptotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengaudit klaim asimptotik secara sistematis berdasarkan makna simbol, bentuk fungsi, notasi, syarat, dan bukti.</p>
  <h4>Poin bahasan</h4><p>Lima langkah audit: (1) kenali apakah klaim menyatakan O, Ω, Θ, o, atau ω; (2) sederhanakan fungsi tanpa menghapus koefisien eksponen; (3) tulis hubungan sebagai keanggotaan kelas atau konvensi yang jelas; (4) periksa domain, tanda, c, dan n₀; (5) verifikasi dengan ketaksamaan atau rasio limit yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk g(n) &gt; 0 akhirnya, rasio f(n)/g(n) yang terbatas mendukung batas O, rasio yang dibatasi dari bawah oleh konstanta positif mendukung Ω, dan kedua batas sekaligus mendukung Θ. Limit rasio 0 mendukung o, sedangkan limit +∞ mendukung ω, dengan asumsi fungsi dan limit terdefinisi pada ekor domain yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit klaim f terhadap g dengan urutan berikut: tetapkan domain dan jenis batas; sederhanakan ekspresi; tulis f ∈ O(g), Ω(g), Θ(g), o(g), atau ω(g); cek syarat akhirnya positif atau gunakan nilai mutlak sesuai definisi; lalu berikan saksi konstanta dan ambang atau hitung limit rasio. Jangan memakai hasil limit tanpa memeriksa keberadaan limit dan syarat penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit klaim 2<sup>2n</sup> ∈ O(2<sup>n</sup>): langkah pertama mengenali batas atas; langkah kedua memperoleh rasio 2<sup>n</sup>; langkah ketiga menuliskan klaim keanggotaan; langkah keempat memastikan n ≥ 1 dan penyebut positif; langkah kelima melihat rasio menuju +∞. Kesimpulannya, klaim salah, bahkan 2<sup>2n</sup> ∈ ω(2<sup>n</sup>). Latihan: audit klaim n² + 1 ∈ Θ(n²) dengan menentukan konstanta dan ambang yang memenuhi batas atas serta batas bawah.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini ditujukan untuk fungsi diskret dasar dan pembuktian laju tumbuh. Analisis algoritma nyata, kompleksitas lanjut, dan masalah P–NP berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Audit lima langkah menggabungkan definisi batas, penyederhanaan, dan metode perbandingan yang telah diperkenalkan dalam pembahasan asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk aljabar yang tampak sederhana sudah menjadi bukti, atau memakai limit rasio tanpa memeriksa domain dan tanda penyebut. Setiap audit harus berakhir dengan alasan matematis yang memenuhi definisi batas yang dipilih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu: Membuktikan O, Ω, dan Θ</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pembuktian batas atas, batas bawah, dan batas ketat melalui saksi konstanta serta ambang indeks. Latihan dibatasi pada fungsi diskret sederhana dan tidak mencakup analisis algoritma nyata, kompleksitas lanjut, ataupun teori konvergensi.</p>
  <details>
  <summary><h3>A. Soal Dasar Polinom dengan Saksi (c, n₀)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembuktian langsung O, Ω, dan Θ untuk polinom dengan menyebutkan saksi yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih konstanta positif c dan bilangan bulat n₀ yang memenuhi definisi batas asimptotik untuk fungsi polinom.</p>
  <h4>Poin bahasan</h4><p>Dominasi suku berderajat tertinggi; pembatasan suku-suku berderajat lebih rendah; perbedaan saksi batas atas dan batas bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi nonnegatif f dan g yang terdefinisi pada bilangan bulat positif, f(n) ∈ O(g(n)) jika terdapat c &gt; 0 dan n₀ ≥ 1 sehingga f(n) ≤ c g(n) untuk setiap n ≥ n₀. Definisi Ω mengganti ≤ dengan ≥, sedangkan Θ mensyaratkan kedua batas tersebut, dengan konstanta dan ambang yang dapat berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n) = 3n² + 2n + 1 dan g(n) = n², berlaku n ≤ n² dan 1 ≤ n² untuk n ≥ 1. Maka f(n) ≤ 6n², sedangkan f(n) ≥ 3n². Saksi O adalah (c, n₀) = (6, 1), saksi Ω adalah (3, 1), dan keduanya membuktikan f ∈ Θ(n²).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: buktikan 4n³ + 2n + 7 ∈ Θ(n³) dengan saksi eksplisit. Untuk n ≥ 1, suku-suku n dan 1 tidak melebihi n³; karena itu batas atas dengan c = 13 dan n₀ = 1 berlaku. Batas bawah 4n³ ≤ 4n³ + 2n + 7 memberi saksi Ω dengan c = 4 dan n₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian menggunakan ketaksamaan elementer dan tidak memerlukan estimasi polinom yang lebih umum atau analisis program.</p>
  <h4>Keterkaitan</h4><p>Latihan menerapkan definisi formal O, Ω, dan Θ serta aturan perbandingan fungsi. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut Θ hanya karena suku berderajat tertinggi sama tanpa membuktikan kedua ketaksamaan; memberikan c tanpa memastikan c &gt; 0; atau tidak menyatakan n₀.</p>
  </details>
  <details>
  <summary><h3>B. Soal Pecahan Rasional dan Logaritma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan pembatas penyebut dan perbandingan logaritma pada fungsi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan kelas asimptotik fungsi pecahan rasional dan membandingkan logaritma dengan fungsi linear melalui ketaksamaan yang sah.</p>
  <h4>Poin bahasan</h4><p>Pembatasan pembilang dan penyebut untuk n ≥ 1; pengaruh perubahan basis logaritma; penentuan batas atas dan bawah secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a &gt; 1, logₐ n menyatakan logaritma n berbasis a. Perubahan basis memberi logₐ n = (log₂ n)/(log₂ a), dengan faktor 1/log₂ a yang positif dan tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 1, n² ≤ n² + 1 ≤ 2n² dan n ≤ n + 1 ≤ 2n. Jadi, bagi f(n) = (n² + 1)/(n + 1), diperoleh n/2 ≤ f(n) ≤ 2n; dengan demikian f ∈ Θ(n). Selain itu, untuk n ≥ 1 berlaku 0 ≤ log₂ n ≤ n, sehingga log₂ n ∈ O(n). Untuk n ≥ 2, log₂ n ≥ 1, tetapi ketaksamaan ini sendiri tidak membuktikan log₂ n ∈ Ω(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: buktikan (n² + 3n)/(n + 1) ∈ Θ(n) untuk n ≥ 1. Karena n² + 3n ≥ n² dan n + 1 ≤ 2n, hasil bagi sekurang-kurangnya n/2. Karena n² + 3n ≤ 4n² dan n + 1 ≥ n, hasil bagi paling banyak 4n. Saksi Θ dapat dipilih c₁ = 1/2, c₂ = 4, dan n₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Logaritma dibahas melalui identitas perubahan basis dan ketaksamaan elementer; pembuktian hasil pertumbuhan logaritma yang lebih lanjut berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4><p>Latihan menghubungkan definisi asimptotik dengan manipulasi fungsi rasional dan logaritma. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham dkk. (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Membagi ketaksamaan tanpa memastikan penyebut positif; mengabaikan faktor tetap akibat perubahan basis; atau menganggap log₂ n ≤ n sebagai bukti batas bawah linear.</p>
  </details>
  <details>
  <summary><h3>C. Soal Membantah Klaim Salah dengan Kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembantahan klaim batas asimptotik dengan mengandaikan definisi berlaku, lalu menunjukkan pertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membantah klaim O, Ω, atau Θ yang salah dengan menggunakan saksi hipotetis dan memilih indeks yang melanggar ketaksamaan.</p>
  <h4>Poin bahasan</h4><p>Negasi definisi O; pertumbuhan rasio; pemilihan n yang cukup besar; perbedaan satu arah dan dua arah pada Θ.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim f ∈ O(g) mengandaikan adanya c &gt; 0 dan n₀ sehingga f(n) ≤ c g(n) bagi setiap n ≥ n₀. Untuk membantahnya, cukup menunjukkan bahwa setiap pilihan c dan n₀ memiliki suatu n ≥ n₀ yang melanggar ketaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klaim n² ∈ O(n) salah. Jika klaim benar, terdapat c &gt; 0 dan n₀ ≥ 1 sehingga n² ≤ cn untuk semua n ≥ n₀, atau n ≤ c. Pilih bilangan bulat n ≥ max(n₀, ⌊c⌋ + 1); maka n &gt; c, bertentangan dengan n ≤ c. Jadi n² ∉ O(n), dan akibatnya n² ∉ Θ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: bantah klaim n ∈ O(log₂ n) melalui kontradiksi. Andaikan n ≤ c log₂ n untuk semua n ≥ n₀. Ambil n = 2ᵏ dengan k bilangan bulat positif. Klaim mengharuskan 2ᵏ ≤ ck. Untuk k ≥ 4, induksi memberi 2ᵏ ≥ k²: benar pada k = 4, dan 2k² ≥ (k + 1)² karena k² − 2k − 1 ≥ 0. Pilih k ≥ max(4, n₀, ⌊c⌋ + 1); maka k² &gt; ck, sehingga 2ᵏ &gt; ck, suatu kontradiksi.</p>
  <h4>Batas Cakupan</h4><p>Kontradiksi dibatasi pada klaim perbandingan fungsi dasar; tidak mencakup pembuktian batas kompleksitas kelas masalah.</p>
  <h4>Keterkaitan</h4><p>Negasi definisi asimptotik memberi cara formal untuk menunjukkan bahwa suatu batas tidak berlaku. Sumber: Rosen (2012), Ch. 3.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu nilai n yang gagal cukup untuk membantah klaim; memilih n tanpa menjamin n ≥ n₀; atau memakai rasio yang tidak terdefinisi pada domain yang sedang dibahas.</p>
  </details>
  <details>
  <summary><h3>D. Rubrik Koreksi Kelengkapan Saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan kriteria untuk menilai apakah pembuktian O, Ω, atau Θ lengkap dan dapat diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memeriksa kesesuaian saksi, domain, ketaksamaan, dan kesimpulan dalam pembuktian asimptotik.</p>
  <h4>Poin bahasan</h4><p>Keabsahan konstanta; ambang indeks; arah ketaksamaan; kecukupan bukti untuk notasi yang diklaim; keterlacakan setiap langkah aljabar.</p>
  <h4>Definisi &amp; notasi</h4><p>Saksi O terdiri atas c &gt; 0 dan n₀ sehingga f(n) ≤ c g(n) untuk semua n ≥ n₀. Saksi Ω memenuhi f(n) ≥ c g(n) pada rentang tersebut. Saksi Θ memerlukan satu saksi untuk masing-masing arah; pasangan konstanta dan ambangnya tidak harus sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik pemeriksaan: (1) nyatakan domain dan syarat g(n) yang memungkinkan perbandingan; (2) sebutkan c dan n₀ dengan c &gt; 0 serta n₀ dalam domain; (3) turunkan ketaksamaan untuk setiap n ≥ n₀; (4) pastikan arah ketaksamaan sesuai O atau Ω; (5) untuk Θ, buktikan kedua arah; (6) simpulkan notasi yang benar-benar telah dibuktikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa klaim 2n + 3 ∈ Θ(n). Untuk n ≥ 1, 2n ≤ 2n + 3, dan untuk n ≥ 3, 2n + 3 ≤ 3n. Jadi saksi Ω adalah (2, 1), saksi O adalah (3, 3), dan kesimpulan Θ sah dengan ambang bersama n₀ = 3.</p>
  <h4>Batas Cakupan</h4><p>Rubrik menilai bukti matematis fungsi, bukan kinerja implementasi atau kompleksitas program tertentu.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini merupakan penerapan langsung definisi formal dan pemisahan bukti batas atas serta batas bawah. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham dkk. (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Θ dari satu ketaksamaan; menggunakan n₀ yang tidak mencakup seluruh rentang yang diperlukan; atau menuliskan batas tanpa menguji syaratnya pada semua n ≥ n₀.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Memilih Pasangan (c, n₀) Terkecil yang Rapi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan saksi yang sah dari saksi yang dipilih secara minimal menurut konvensi optimasi yang dinyatakan terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih saksi sederhana dan menjelaskan arti “terkecil” agar pemilihan konstanta serta ambang tidak ambigu.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan n₀ pada c; ketergantungan c pada n₀; minimisasi leksikografis; pilihan saksi yang mudah diverifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk batas O, konvensi latihan ini meminimalkan c terlebih dahulu di antara bilangan bulat positif, lalu memilih n₀ terkecil yang memenuhi batas untuk c tersebut. Untuk batas Ω, latihan memaksimalkan c terlebih dahulu di antara bilangan bulat positif, lalu memilih n₀ terkecil. Konvensi ini menghindari anggapan bahwa semua pasangan (c, n₀) memiliki urutan alami yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n) = 2n + 3 dan g(n) = n, batas O dengan c = 3 berlaku tepat ketika n ≥ 3, sebab 2n + 3 ≤ 3n ⇔ n ≥ 3. Tidak ada bilangan bulat positif c &lt; 3 yang dapat berlaku untuk semua n ≥ n₀, karena 2n + 3 ≤ cn akan mengharuskan 3 ≤ (c − 2)n, yang mustahil jika c ≤ 2. Jadi pasangan O terkecil menurut konvensi ialah (3, 3). Untuk Ω, c = 2 berlaku bagi setiap n ≥ 1; tidak ada c bilangan bulat positif lebih besar dari 2 yang berlaku untuk semua n cukup besar. Pasangan Ω menurut konvensi ialah (2, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: tentukan pasangan menurut konvensi yang sama untuk f(n) = 5n + 2 dan g(n) = n. Jawaban: untuk O, c = 6 dan n₀ = 2, karena 5n + 2 ≤ 6n ⇔ n ≥ 2; c ≤ 5 tidak dapat memenuhi batas untuk semua n besar. Untuk Ω, c = 5 dan n₀ = 1, sebab 5n + 2 ≥ 5n untuk semua n ≥ 1, sedangkan c ≥ 6 tidak mungkin berlaku untuk semua n besar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan terkecil hanya bermakna relatif terhadap konvensi optimasi yang dinyatakan; bab ini tidak menetapkan satu urutan universal bagi pasangan konstanta dan ambang.</p>
  <h4>Keterkaitan</h4><p>Latihan memperkuat penggunaan saksi dalam definisi O dan Ω serta menunjukkan bahwa saksi dapat dipilih dengan tujuan pembuktian yang berbeda. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut pasangan “terkecil” tanpa aturan pembanding; menukar prioritas optimasi c dan n₀; atau menganggap saksi O dan Ω harus memakai konstanta yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu: Mengurutkan Laju Tumbuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perbandingan laju tumbuh fungsi melalui pengurutan, pengenalan kelas Θ, dan penggunaan limit serta logaritma. Semua perbandingan berlaku untuk n bilangan bulat positif yang cukup besar; pembahasan fungsi lantai dan atap dibatasi pada hubungan asimptotik dasar.</p>
  <details>
  <summary><h3>A. Mengurutkan 6 Fungsi Dasar dari Lambat ke Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengurutkan enam fungsi dasar berdasarkan laju tumbuh asimptotiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan fungsi konstan, logaritmik, akar, linear, linear-logaritmik, dan kuadratik saat n → ∞.</p>
  <h4>Poin bahasan</h4><p>Urutan yang harus diperiksa adalah 1, log₂ n, √n, n, n log₂ n, dan n². Perubahan basis logaritma dengan basis tetap lebih besar dari 1 hanya mengalikan fungsi dengan konstanta positif, sehingga tidak mengubah kelas Θ.</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) ∈ O(g(n)) menyatakan batas atas asimptotik, sedangkan f(n) ∈ Θ(g(n)) menyatakan batas ketat. Urutan dari lambat ke cepat ditulis dengan relasi o: 1 ≺ log₂ n ≺ √n ≺ n ≺ n log₂ n ≺ n², dengan notasi f ≺ g berarti f ∈ o(g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji urutan, bandingkan rasio fungsi berurutan. Limit 1/log₂ n, (log₂ n)/√n, 1/√n, 1/log₂ n, dan (log₂ n)/n masing-masing bernilai 0 saat n → ∞. Karena setiap limit rasio tersebut 0, setiap fungsi dalam urutan tumbuh lebih lambat daripada fungsi sesudahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutkan 1, log₂ n, √n, n, n log₂ n, dan n². Jawaban: 1 &lt; log₂ n &lt; √n &lt; n &lt; n log₂ n &lt; n² dalam arti laju tumbuh asimptotik. Periksa bagian akhir dengan limit (n log₂ n)/n² = (log₂ n)/n → 0.</p>
  <h4>Batas Cakupan</h4><p>Pengurutan berfokus pada fungsi elementer dan n → ∞; pembuktian limit formal dengan teknik Kalkulus dan analisis ketelitian numerik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Urutan laju tumbuh mendukung pengenalan batas asimptotik dan perbandingan fungsi. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap logaritma dengan basis berbeda memiliki laju tumbuh berbeda, atau menyimpulkan n log₂ n = Θ(n²) hanya karena keduanya mengandung n.</p>
  </details>
  <details>
  <summary><h3>B. Mengurutkan Fungsi Campuran Pangkat, Log, dan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengurutkan fungsi yang memadukan pangkat n, logaritma, dan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan fungsi campuran dengan menguraikan dominasi faktor pangkat, logaritma, dan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Untuk contoh  log₂² n, √n, n/log₂ n, n, n³, dan 2ⁿ, urutannya dari lambat ke cepat adalah log₂² n, √n, n/log₂ n, n, n³, 2ⁿ. Notasi log₂² n berarti (log₂ n)².</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(n)/g(n) → 0, maka f(n) = o(g(n)); khususnya f(n) ∈ O(g(n)). Pangkat logaritma tetap tumbuh lebih lambat daripada pangkat positif n, dan eksponensial 2ⁿ tumbuh lebih cepat daripada pangkat tetap n³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio fungsi berurutan: (log₂² n)/√n → 0, (log₂ n)/√n → 0, 1/log₂ n → 0, 1/n² → 0, dan n³/2ⁿ → 0. Untuk limit terakhir, rasio suku berurutan n³/2ⁿ memenuhi ((n + 1)³/2ⁿ⁺¹)/(n³/2ⁿ) = (1 + 1/n)³/2 → 1/2; karena limit rasio kurang dari 1, n³/2ⁿ → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Tempatkan n² log₂ n di antara n dan 2ⁿ. Karena (n² log₂ n)/n = n log₂ n → ∞, fungsi itu tumbuh lebih cepat daripada n; dan (n² log₂ n)/2ⁿ → 0, sehingga urutannya adalah n &lt; n² log₂ n &lt; 2ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada pangkat tetap, logaritma, dan eksponensial dengan basis tetap; analisis fungsi khusus dan perbandingan pada skala yang lebih lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menerapkan hierarki laju tumbuh dan alat estimasi asimptotik. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya koefisien atau nilai fungsi pada n kecil, serta mengira faktor logaritma dapat mengimbangi pertumbuhan eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Pasangan Fungsi Sekelas Θ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menguji apakah dua fungsi memiliki laju tumbuh yang sama hingga faktor konstanta positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengenali pasangan fungsi yang berada dalam kelas Θ yang sama dan membedakannya dari pasangan yang hanya memiliki batas atas bersama.</p>
  <h4>Poin bahasan</h4><p>Pasangan contoh: 3n² + 5n + 7 dan n²; n log₂ n + 4n dan n log₂ n; serta 2n dan n. Ketiga pasangan masing-masing berkelas Θ(n²), Θ(n log₂ n), dan Θ(n).</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) ∈ Θ(g(n)) jika terdapat konstanta c₁ &gt; 0, c₂ &gt; 0, dan n₀ sehingga 0 ≤ c₁g(n) ≤ f(n) ≤ c₂g(n) untuk setiap n ≥ n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pasangan positif, jika lim f(n)/g(n) = L dengan 0 &lt; L &lt; ∞, maka f(n) ∈ Θ(g(n)). Contohnya, (3n² + 5n + 7)/n² → 3 dan (n log₂ n + 4n)/(n log₂ n) → 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan kelas Θ dari 5n³ + 2n² + 9 dibandingkan n³. Rasio (5n³ + 2n² + 9)/n³ = 5 + 2/n + 9/n³ → 5, sehingga 5n³ + 2n² + 9 ∈ Θ(n³).</p>
  <h4>Batas Cakupan</h4><p>Pengujian menggunakan definisi Θ dan limit rasio untuk fungsi positif; klasifikasi fungsi bertanda yang berosilasi tidak menjadi bahasan.</p>
  <h4>Keterkaitan</h4><p>Definisi Θ merangkum batas atas dan bawah dengan orde yang sama. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f ∈ O(g) otomatis berarti f ∈ Θ(g), atau memasukkan konstanta pengali tetap sebagai perubahan kelas laju tumbuh.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan Memakai Metode Limit dan Log</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerapkan limit rasio dan logaritma untuk membandingkan fungsi yang bentuknya lebih rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih rasio yang tepat, menyederhanakannya, dan menarik kesimpulan O, Ω, Θ, o, atau ω dari limitnya.</p>
  <h4>Poin bahasan</h4><p>Untuk f(n), g(n) positif, limit f(n)/g(n) yang bernilai 0 menunjukkan f = o(g); limit hingga positif menunjukkan f = Θ(g); limit ∞ menunjukkan f = ω(g). Logaritma dapat mengubah perbandingan produk menjadi penjumlahan logaritma.</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) = ω(g(n)) berarti g(n) = o(f(n)). Untuk f(n) = n² dan g(n) = 2ⁿ, log₂(f(n)/g(n)) = 2 log₂ n − n; karena (log₂ n)/n → 0, selisih tersebut menuju −∞ dan f(n)/g(n) → 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk rasio f/g, sederhanakan, lalu evaluasi limit saat n → ∞. Jika pangkat atau produk membuat rasio sukar ditangani, gunakan logaritma: log(f/g) = log f − log g. Contoh lain, untuk f(n) = 2n dan g(n) = n, rasio selalu 2, sehingga f ∈ Θ(g).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan n log₂ n dan n¹·⁵. Rasionya adalah (log₂ n)/√n → 0, sehingga n log₂ n = o(n¹·⁵). Dengan logaritma natural, ln((n log₂ n)/n¹·⁵) = ln(log₂ n) − 0,5 ln n → −∞.</p>
  <h4>Batas Cakupan</h4><p>Limit digunakan sebagai alat perbandingan fungsi, bukan sebagai pengembangan teori konvergensi barisan atau pembuktian kalkulus yang mendalam.</p>
  <h4>Keterkaitan</h4><p>Metode limit menghubungkan perbandingan rasio dengan notasi asimptotik, sedangkan logaritma membantu menangani produk dan eksponensial. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Θ dari limit rasio 0 atau ∞, atau mengambil logaritma tanpa memastikan fungsi yang dibandingkan positif pada domain yang dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Tambahan Fungsi Lantai/Atap dalam O</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menggunakan batas sederhana untuk menunjukkan bahwa pembulatan ke bawah atau ke atas tidak mengubah orde asimptotik fungsi positif yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan batas O dan kesetaraan Θ untuk fungsi yang memuat lantai ⌊x⌋ atau atap ⌈x⌉.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap x real, berlaku x − 1 &lt; ⌊x⌋ ≤ x ≤ ⌈x⌉ &lt; x + 1. Karena itu, pembulatan mengubah nilai paling banyak kurang dari 1 pada setiap argumen.</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) ∈ O(g(n)) jika ada c &gt; 0 dan n₀ sehingga |f(n)| ≤ c|g(n)| untuk n ≥ n₀. Notasi ⌊x⌋ dan ⌈x⌉ masing-masing menyatakan bilangan bulat terbesar yang tidak melebihi x dan bilangan bulat terkecil yang tidak kurang dari x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 1, n − 1 &lt; ⌊n⌋ ≤ n dan n ≤ ⌈n⌉ &lt; n + 1; sebab n bilangan bulat, ⌊n⌋ = ⌈n⌉ = n. Untuk argumen bukan bilangan bulat, misalnya x = n/2, diperoleh n/2 − 1 &lt; ⌊n/2⌋ ≤ n/2 dan n/2 ≤ ⌈n/2⌉ &lt; n/2 + 1, sehingga ⌊n/2⌋, ⌈n/2⌉ ∈ O(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan ⌈n/2⌉ ∈ O(n) untuk n ≥ 1. Dari ⌈n/2⌉ &lt; n/2 + 1 ≤ 3n/2, pilih c = 3/2 dan n₀ = 1. Untuk latihan, tunjukkan ⌊n/3⌋ ∈ O(n) dengan memakai 0 ≤ ⌊n/3⌋ ≤ n/3 untuk n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup batas fungsi lantai dan atap dalam notasi O; tidak membahas distribusi bagian pecahan atau teori bilangan yang lebih lanjut.</p>
  <h4>Keterkaitan</h4><p>Batas pembulatan memberikan contoh langsung penggunaan konstanta dan ambang n₀ dalam definisi O. Sumber: Rosen (2012), Ch. 3.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ⌊x⌋ = x atau ⌈x⌉ = x untuk setiap x, serta memakai batas yang benar hanya untuk n besar tanpa menyatakan nilai n₀ yang memadai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Notasi Asimptotik dalam Penjumlahan dan Pendekatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan notasi asimptotik untuk menyatakan galat aproksimasi, merangkum pertumbuhan jumlah, membatasi jumlah dengan integral, dan membedakan kesetaraan asimptotik dari batas Θ. Kajian dibatasi pada fungsi dan jumlah diskret; teori konvergensi deret tak hingga tidak dibahas.</p>
  <details>
  <summary><h3>A. Menyatakan Galat Aproksimasi dengan O(1/n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menyatakan besar galat sebagai fungsi n dan menafsirkan konstanta pada batas O(1/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyatakan bahwa suatu pendekatan memiliki galat O(1/n), serta menjelaskan arti batas tersebut tanpa menganggapnya sebagai nilai galat yang tepat.</p>
  <h4>Poin bahasan</h4><p>Galat absolut didefinisikan sebagai E(n)=|f(n)−g(n)|. Pernyataan E(n)=O(1/n) berarti galat paling besar seorde 1/n untuk n yang cukup besar; pernyataan ini tidak menetapkan bahwa E(n)=1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>E(n)=O(1/n) jika terdapat konstanta c&gt;0 dan bilangan bulat n₀≥1 sehingga 0≤E(n)≤c/n untuk setiap n≥n₀. Konstanta c dan ambang n₀ boleh bergantung pada pendekatan yang dikaji, tetapi tidak bergantung pada n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan E(n)=O(1/n), tulis galatnya, lalu cari c&gt;0 dan n₀≥1 yang memenuhi nE(n)≤c untuk semua n≥n₀. Jika tersedia batas 0≤E(n)≤1/(2n) untuk semua n≥1, maka E(n)=O(1/n) dengan c=1/2 dan n₀=1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pendekatan Hₙ dengan ln n+γ, tetapkan E(n)=Hₙ−ln n−γ. Batas 0&lt;E(n)&lt;1/(2n) menunjukkan E(n)=O(1/n). Latihan: nyatakan c dan n₀ yang membuktikan E(n)=O(1/n) dari batas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas notasi galat dan ketergantungan konstanta, bukan penurunan deret asimptotik lengkap atau teori konvergensi.</p>
  <h4>Keterkaitan</h4><p>Batas galat memberikan cara ringkas untuk menyatakan ketelitian pendekatan ketika n membesar. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap O(1/n) berarti galat tepat sama dengan 1/n, atau menggunakan konstanta c yang berubah terhadap n, tidak memenuhi definisi.</p>
  </details>
  <details>
  <summary><h3>B. Notasi Θ di dalam Ekspresi Jumlah ∑ O(k)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan kesimpulan yang dapat ditarik dari suku O(k) dan dari suku Θ(k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menentukan batas atas jumlah suku yang masing-masing bertumbuh paling cepat seorde k, serta mengenali syarat tambahan untuk memperoleh batas Θ.</p>
  <h4>Poin bahasan</h4><p>Jumlah batas atas suku O(k) menghasilkan O(n²). Kesimpulan Θ(n²) memerlukan batas bawah yang sesuai, misalnya setiap suku nonnegatif juga memenuhi batas bawah seorde k.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika aₖ=O(k), maka terdapat c&gt;0 dan k₀≥1 sehingga |aₖ|≤ck untuk k≥k₀. Jika aₖ=Θ(k), terdapat c₁,c₂&gt;0 dan k₀≥1 sehingga c₁k≤aₖ≤c₂k untuk k≥k₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aₖ=O(k), penjumlahan batas atas memberi ∑ₖ₌₁ⁿ aₖ=O(n²), dengan jumlah suku awal berhingga diserap ke dalam konstanta. Jika aₖ=Θ(k) dan aₖ≥0 untuk k yang cukup besar, maka ∑ₖ₌₁ⁿ aₖ=Θ(n²), sebab ∑ₖ₌₁ⁿ k=n(n+1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aₖ=3k+2, berlaku 3k≤aₖ≤5k untuk k≥1, sehingga aₖ=Θ(k) dan ∑ₖ₌₁ⁿ(3k+2)=3n(n+1)/2+2n=Θ(n²). Sebaliknya, informasi aₖ=O(k) saja tidak menjamin batas bawah Θ(n²), sebagaimana ditunjukkan oleh aₖ=1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas jumlah hingga dengan suku yang dibatasi berdasarkan k; perilaku jumlah tak hingga tidak menjadi pokok bahasan.</p>
  <h4>Keterkaitan</h4><p>Penjumlahan batas per suku mengubah laju pertumbuhan suku menjadi batas pertumbuhan jumlah. Sumber: Cormen dkk. (2022), Ch. 3.1; Graham, Knuth, dan Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Dari aₖ=O(k) saja tidak dapat disimpulkan ∑ₖ₌₁ⁿaₖ=Θ(n²); notasi O hanya memberikan batas atas.</p>
  </details>
  <details>
  <summary><h3>C. Batas Atas Jumlah Tak Eksak via Integral</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membandingkan jumlah hingga fungsi meningkat dengan integral untuk memperoleh batas yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat memakai integral fungsi meningkat untuk membatasi jumlah diskret dan menyimpulkan laju pertumbuhannya.</p>
  <h4>Poin bahasan</h4><p>Jika f kontinu, nonnegatif, dan meningkat pada [1,n+1], luas di bawah grafik memberi batas bagi jumlah nilai f pada bilangan bulat. Batas integral dapat tidak sama dengan jumlah, tetapi cukup untuk menentukan orde pertumbuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f yang meningkat dan nonnegatif, ketaksamaan persegi panjang memberikan ∫₁ⁿf(x)dx≤∑ₖ₌₂ⁿf(k)≤∫₂ⁿ⁺¹f(x)dx. Dengan menambahkan f(1), batas atas untuk ∑ₖ₌₁ⁿf(k) menjadi f(1)+∫₂ⁿ⁺¹f(x)dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa f meningkat dan nonnegatif, lalu integralkan pada interval yang sesuai dan tambahkan suku awal bila diperlukan. Untuk f(x)=x, diperoleh ∫₁ⁿx dx≤∑ₖ₌₂ⁿk≤∫₂ⁿ⁺¹x dx; karena ∑ₖ₌₁ⁿk=n(n+1)/2, jumlah tersebut berorde Θ(n²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n≥2, ∑ₖ₌₂ⁿk≤∫₂ⁿ⁺¹x dx=((n+1)²−4)/2. Latihan: gunakan batas integral dan suku pertama untuk memperoleh batas atas jumlah ∑ₖ₌₁ⁿk.</p>
  <h4>Batas Cakupan</h4><p>Metode ini diterapkan pada fungsi meningkat dan nonnegatif di interval yang dinyatakan; pembahasan galat integral umum dan integrasi tak wajar dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan jumlah dan integral menghubungkan estimasi diskret dengan luas di bawah grafik tanpa mengidentikkan keduanya. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1; Cormen dkk. (2022), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas integral tanpa memastikan sifat meningkat dan nonnegatif, atau menghilangkan suku awal yang tidak tercakup oleh interval integral, dapat menghasilkan ketaksamaan yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Terhitung Galat Pendekatan Hₙ ≈ ln n + γ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menafsirkan batas eksplisit untuk galat pendekatan bilangan harmonik menggunakan konstanta Euler–Mascheroni γ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menggunakan batas galat untuk menyatakan pendekatan Hₙ=ln n+γ+O(1/n) dan menghitung batas galat untuk n tertentu.</p>
  <h4>Poin bahasan</h4><p>Bilangan harmonik didefinisikan Hₙ=∑ₖ₌₁ⁿ1/k, sedangkan γ=limₙ→∞(Hₙ−ln n). Batas 0&lt;Hₙ−ln n−γ&lt;1/(2n) berlaku untuk setiap bilangan bulat n≥1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan Eₙ=Hₙ−ln n−γ, ketaksamaan 0&lt;Eₙ&lt;1/(2n) menyatakan galat absolut karena Eₙ positif. Akibatnya, |Hₙ−(ln n+γ)|=O(1/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n tertentu, hitung pendekatan ln n+γ dan gunakan 1/(2n) sebagai batas atas galat. Pada n=10, galat memenuhi 0&lt;E₁₀&lt;1/20=0,05; batas ini tidak menyatakan bahwa galat tepat 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=1, H₁=1 dan batas memberi 0&lt;1−γ&lt;1/2, konsisten dengan 0,57&lt;γ&lt;0,58. Latihan: tentukan batas atas galat untuk n=100 menggunakan 1/(2n).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan batas galat yang telah dinyatakan dan tidak mengembangkan pembuktian penuh konstanta γ atau ekspansi asimptotik tingkat lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memperlihatkan bagaimana batas eksplisit O(1/n) mengukur ketelitian pendekatan jumlah harmonik. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis Hₙ=ln n+γ sebagai kesamaan tepat mengabaikan galat positif; menulis galat O(1/n) juga tidak menentukan tanda tanpa informasi tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan Pendekatan Asimptotik f(n) ~ g(n) dari Θ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan rasio yang menuju satu dari kesamaan orde pertumbuhan hingga faktor konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan f(n)~g(n) dari f(n)=Θ(g(n)) dan menentukan implikasi yang berlaku ketika fungsi bernilai positif.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan asimptotik mengharuskan rasio f(n)/g(n) menuju 1. Notasi Θ hanya mengharuskan rasio tersebut, untuk fungsi positif, berada di antara dua konstanta positif mulai dari n yang cukup besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk g(n)&gt;0 mulai dari n yang cukup besar, f(n)~g(n) jika limₙ→∞f(n)/g(n)=1. Sementara itu, f(n)=Θ(g(n)) jika terdapat c₁,c₂&gt;0 dan n₀ sehingga c₁g(n)≤f(n)≤c₂g(n) untuk semua n≥n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f(n)~g(n) dan g(n)&gt;0 mulai dari n tertentu, maka f(n)=Θ(g(n)): pilih c₁=1/2 dan c₂=3/2 setelah rasio berada di antara kedua konstanta itu. Arah sebaliknya tidak selalu benar karena batas Θ tidak mengharuskan rasio menuju 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n)=2n dan g(n)=n, berlaku f(n)=Θ(g(n)), tetapi f(n) tidak ~ g(n) karena rasionya selalu 2. Untuk f(n)=n+1 dan g(n)=n, berlaku f(n)~g(n), sebab rasionya 1+1/n menuju 1.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibahas untuk fungsi positif yang terdefinisi pada bilangan bulat positif; sifat konvergensi barisan rasio hanya digunakan sebagai kriteria definisi, bukan dikembangkan sebagai teori analisis real.</p>
  <h4>Keterkaitan</h4><p>Kesetaraan asimptotik memberikan informasi lebih kuat daripada Θ karena menentukan rasio limit, bukan sekadar batas faktor konstan. Sumber: Cormen dkk. (2022), Ch. 3.1; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f(n)=Θ(g(n)) berarti f(n)/g(n)→1 mencampuradukkan batas orde dengan kesetaraan asimptotik; contoh 2n dan n menunjukkan perbedaannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Notasi Asimptotik pada Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan notasi asimptotik untuk menaksir rekursi, memahami tiga kasus Teorema Master, dan menafsirkan pohon rekursi. Pembahasannya terbatas pada model dasar; analisis algoritma nyata, rekursi dengan pembelahan tak rata, dan teori kompleksitas lanjut tidak dibahas.</p>
  <details>
  <summary><h3>A. Menaksir Rekursi T(n)=T(n−1)+n dan T(n)=2T(n/2)+n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menaksir dua bentuk rekursi dasar melalui pengembangan bertahap dan pengenalan pola jumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperoleh orde pertumbuhan kedua rekursi dengan menyatakan kondisi ukuran masukan dan biaya dasar secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Rekursi T(n)=T(n−1)+n menyusut satu unit setiap langkah, sedangkan T(n)=2T(n/2)+n membagi masukan menjadi dua submasalah berukuran sama dan menambahkan biaya linear.</p>
  <h4>Definisi &amp; notasi</h4><p>T(n) menyatakan biaya untuk ukuran masukan n. Untuk rekursi pertama, ambil T(0)=Θ(1) dan n bilangan bulat positif. Untuk rekursi kedua, ambil n=2<sup>k</sup>, k bilangan bulat tak negatif, dan T(1)=Θ(1). O menyatakan batas atas asimptotik, sedangkan Θ menyatakan batas ketat asimptotik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengembangan rekursi pertama memberi T(n)=T(0)+∑<sub>j=1</sub><sup>n</sup>j=T(0)+n(n+1)/2=Θ(n²). Untuk rekursi kedua, tingkat ke-i memiliki 2<sup>i</sup> submasalah berukuran n/2<sup>i</sup>, sehingga biaya tingkat itu 2<sup>i</sup>(n/2<sup>i</sup>)=n. Ada log₂n tingkat internal dan biaya daun Θ(n), maka T(n)=Θ(n log₂n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=8 pada rekursi kedua, tingkat internal berbiaya 8 pada masing-masing 3 tingkat, dan terdapat 8 daun berbiaya Θ(1); jumlahnya Θ(8 log₂8). Latihan: kembangkan rekursi pertama sampai mencapai T(0), lalu tunjukkan jumlah yang muncul.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan ukuran masukan dan biaya dasar yang dinyatakan di atas. Pembulatan untuk ukuran bukan pangkat dua hanya dibahas jika diperlukan dan tidak mengubah orde pada model pembelahan seimbang.</p>
  <h4>Keterkaitan</h4><p>Penggunaan O dan Θ untuk menyatakan laju pertumbuhan mendasari penaksiran rekursi pada subbab ini. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap T(n)=T(n−1)+n berorde Θ(n), padahal penjumlahan biayanya menghasilkan Θ(n²); atau menghitung hanya satu jalur rekursi pada T(n)=2T(n/2)+n dan mengabaikan jumlah submasalah pada setiap tingkat.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal Tiga Kasus Teorema Master secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membandingkan biaya gabungan submasalah dengan biaya di luar pemanggilan rekursif pada bentuk baku Teorema Master.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengenali secara konseptual tiga kemungkinan perbandingan dalam rekursi T(n)=aT(n/b)+f(n).</p>
  <h4>Poin bahasan</h4><p>Untuk a≥1 dan b&gt;1, besaran pembandingnya ialah n<sup>log<sub>b</sub>a</sup>, yang mencerminkan kontribusi rekursif pada pohon seimbang. Tiga kasus membedakan apakah f(n) tumbuh lebih lambat, sebanding, atau lebih cepat daripada besaran tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus pertama berlaku bila f(n)=O(n<sup>log<sub>b</sub>a−ε</sup>) untuk suatu ε&gt;0, dengan hasil T(n)=Θ(n<sup>log<sub>b</sub>a</sup>). Kasus kedua berlaku bila f(n)=Θ(n<sup>log<sub>b</sub>a</sup> log<sup>k</sup>n) untuk k≥0, dengan hasil T(n)=Θ(n<sup>log<sub>b</sub>a</sup> log<sup>k+1</sup>n). Kasus ketiga berlaku bila f(n)=Ω(n<sup>log<sub>b</sub>a+ε</sup>) untuk suatu ε&gt;0 dan syarat regularity terpenuhi, dengan hasil T(n)=Θ(f(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p=log<sub>b</sub>a, lalu bandingkan f(n) dengan n<sup>p</sup>. Contoh dengan n pangkat dua: T(n)=2T(n/2)+1 memiliki p=1 dan f(n)=1, sehingga masuk kasus pertama dan T(n)=Θ(n). T(n)=2T(n/2)+n masuk kasus kedua dengan k=0, sehingga T(n)=Θ(n log n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(n)=4T(n/2)+n, p=2 dan f(n)=n, yang lebih lambat secara polinomial daripada n²; kasus pertama memberi T(n)=Θ(n²). Latihan: tentukan p dan kasus yang sesuai untuk T(n)=2T(n/2)+n².</p>
  <h4>Batas Cakupan</h4><p>Teorema Master berlaku pada bentuk baku dengan parameter tetap dan submasalah berukuran sama, disertai syarat kasus yang sesuai. Penerapan rinci untuk bentuk yang tidak memenuhi syarat tersebut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan fungsi dan penggunaan notasi asimptotik menjadi dasar untuk membaca kasus-kasus tersebut. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Teorema Master tanpa memeriksa bentuk rekursi dan syarat kasus; menyamakan batas Ω dengan hasil Θ; atau mengabaikan syarat tambahan pada kasus ketiga.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Syarat Regularity atau Pembelahan Tak Rata Keluar dari Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengenali kondisi yang membatasi penerapan langsung Teorema Master, bukan mengembangkan teorema alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi kapan kesimpulan Teorema Master tidak boleh digunakan tanpa pemeriksaan syarat tambahan.</p>
  <h4>Poin bahasan</h4><p>Pada kasus ketiga, syarat regularity yang lazim dipakai ialah a f(n/b)≤c f(n) untuk suatu konstanta c&lt;1 dan semua n yang cukup besar. Pembelahan tak rata, seperti T(n)=T(n/3)+T(2n/3)+f(n), bukan bentuk baku T(n)=aT(n/b)+f(n).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat “untuk semua n yang cukup besar” berarti terdapat n<sub>0</sub> sehingga ketaksamaan berlaku bagi setiap n≥n<sub>0</sub>. Konstanta c harus tetap dan memenuhi 0≤c&lt;1. Ketaksamaan ini membatasi pertumbuhan kontribusi rekursif pada kasus ketika f(n) mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memakai kasus ketiga, periksa apakah f(n)≥0 secara asimptotik, apakah ada ε&gt;0 dengan f(n)=Ω(n<sup>log<sub>b</sub>a+ε</sup>), dan apakah a f(n/b)≤c f(n) berlaku untuk suatu c&lt;1 dan semua n≥n<sub>0</sub>. Jika pembelahan tidak seragam atau syarat tersebut tidak terbukti, jangan menyimpulkan hasil dari Teorema Master.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(n)=2T(n/2)+n², f(n)=n² dan a f(n/2)=2(n/2)²=n²/2, sehingga syarat regularity berlaku dengan c=1/2. Sebaliknya, T(n)=T(n/3)+T(2n/3)+n memiliki ukuran submasalah berbeda dan tidak langsung memenuhi bentuk baku. Latihan: tentukan konstanta c untuk rekursi pertama.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan tanda batas penggunaan Teorema Master. Penyelesaian rekursi dengan pembelahan tak rata atau tanpa regularity melalui metode lain tidak dikembangkan.</p>
  <h4>Keterkaitan</h4><p>Notasi O, Ω, dan Θ memungkinkan syarat pertumbuhan dalam Teorema Master dinyatakan secara tepat, tetapi tidak menggantikan pemeriksaan bentuk rekursi. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembelahan tak rata dapat langsung disubstitusikan ke bentuk baku; menganggap syarat regularity otomatis terpenuhi karena f(n) tumbuh cepat; atau memilih c≥1.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan Pohon Rekursi untuk Batas Atas O</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memakai pohon rekursi untuk menjumlahkan biaya tingkat demi tingkat dan memperoleh batas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun jumlah biaya tiap tingkat dan menyatakan batas atas total dalam notasi O.</p>
  <h4>Poin bahasan</h4><p>Pohon rekursi menampilkan submasalah sebagai simpul, biaya nonrekursif sebagai biaya simpul, dan ukuran submasalah sebagai kedalaman. Batas atas total diperoleh dengan menjumlahkan batas atas biaya seluruh tingkat dan daun.</p>
  <h4>Definisi &amp; notasi</h4><p>O(g(n)) menyatakan bahwa biaya tidak melebihi suatu kelipatan tetap g(n) untuk semua n yang cukup besar. Untuk T(n)=2T(n/2)+n dengan n=2<sup>k</sup>, tingkat i memiliki 2<sup>i</sup> simpul berukuran n/2<sup>i</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya tingkat i adalah 2<sup>i</sup>·n/2<sup>i</sup>=n, untuk 0≤i&lt;log₂n. Maka biaya tingkat internal berjumlah n log₂n. Biaya daun berjumlah Θ(n), sehingga T(n)=O(n log₂n), dan karena biaya tiap tingkat serta daun juga memberi batas bawah sepadan, T(n)=Θ(n log₂n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=16, terdapat 4 tingkat internal, masing-masing berbiaya 16, serta 16 daun berbiaya Θ(1); totalnya Θ(16·4+16)=Θ(16 log₂16). Latihan: tuliskan banyak simpul dan biaya tingkat i untuk T(n)=2T(n/2)+n.</p>
  <h4>Batas Cakupan</h4><p>Pohon rekursi digunakan sebagai penaksir dan pembukti batas pada contoh terstruktur. Pembuktian formal untuk rekursi umum, biaya tingkat yang tidak seragam, dan analisis algoritma nyata tidak menjadi sasaran subbab ini.</p>
  <h4>Keterkaitan</h4><p>Penjumlahan biaya dalam pohon menghubungkan model rekursif dengan aturan penjumlahan laju pertumbuhan. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya tinggi pohon tanpa banyak simpul per tingkat; menghitung daun sebagai tingkat internal tambahan; atau menyatakan O sebagai batas ketat tanpa menunjukkan batas bawah.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Tiga Rekursi Umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membandingkan hasil penaksiran tiga rekursi umum dengan asumsi ukuran masukan yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih metode penaksiran sederhana dan menuliskan hasil dalam notasi Θ ketika batas atas dan bawah sepadan.</p>
  <h4>Poin bahasan</h4><p>Contoh mencakup rekursi penyusutan satu unit, pembelahan biner dengan biaya linear, dan pembelahan menjadi tiga submasalah berukuran setengah. Asumsi biaya dasar dan ukuran masukan dinyatakan agar perhitungan dapat diverifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil T(0)=Θ(1) untuk rekursi pertama. Untuk dua rekursi berikutnya, ambil n=2<sup>k</sup> dengan k bilangan bulat tak negatif dan T(1)=Θ(1). Θ menyatakan batas atas dan bawah yang seorde.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama, T(n)=T(n−1)+n menghasilkan T(n)=T(0)+n(n+1)/2=Θ(n²). Kedua, T(n)=2T(n/2)+n memiliki log₂n tingkat internal dengan biaya n per tingkat dan Θ(n) biaya daun, sehingga T(n)=Θ(n log₂n). Ketiga, T(n)=3T(n/2)+n memiliki p=log₂3&gt;1; biaya daun berorde n<sup>log₂3</sup>, sedangkan jumlah biaya nonrekursif tingkat internal berorde n<sup>log₂3</sup>, sehingga T(n)=Θ(n<sup>log₂3</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=8, rekursi pertama memberi jumlah tambahan 1+2+⋯+8=36 di samping T(0). Pada rekursi kedua, 3 tingkat internal masing-masing berbiaya 8. Latihan: jelaskan mengapa jumlah biaya tingkat internal pada rekursi ketiga tidak melampaui orde n<sup>log₂3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Ketiga hasil berlaku untuk model dan asumsi yang dinyatakan, bukan untuk semua rekursi dengan suku yang tampak serupa. Analisis algoritma nyata dan pembahasan kompleksitas lanjut tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Contoh menggabungkan penjumlahan biaya, perbandingan laju tumbuh, dan notasi batas asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan biaya daun, keliru menyamakan log₂3 dengan bilangan bulat, atau menyimpulkan Θ hanya dari satu batas tanpa membandingkan kontribusi seluruh rekursi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sintesis Asimptotik dan Kompleksitas Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum hubungan antara definisi notasi asimptotik, perbandingan laju tumbuh, dan pemodelan jumlah langkah dasar. Pembahasan berhenti pada kompleksitas dasar; analisis algoritma nyata, analisis kompleksitas lanjut, P–NP, serta teori barisan dan konvergensi berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Peta Implikasi Definisi, Perbandingan Fungsi, dan Analisis Langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan notasi asimptotik dengan metode limit dan pemodelan jumlah langkah, tanpa mengubah pernyataan batas menjadi klaim kesetaraan yang tidak didukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur dari definisi formal O, Ω, Θ, o, dan ω menuju perbandingan fungsi serta pemodelan pertumbuhan jumlah langkah.</p>
  <h4>Poin bahasan</h4><p>Untuk fungsi tak-negatif, O menyatakan batas atas asimptotik, Ω batas bawah, dan Θ batas atas serta bawah yang sepadan. Notasi o dan ω menyatakan batas tegas: f ∈ o(g) berarti f tumbuh lebih lambat daripada g, sedangkan f ∈ ω(g) berarti f tumbuh lebih cepat. Perbandingan melalui limit dapat membantu menentukan hubungan tersebut; model langkah kemudian disederhanakan dengan notasi yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f,g yang tak-negatif dan terdefinisi pada bilangan bulat positif, f ∈ O(g) jika terdapat c&gt;0 dan n₀ sehingga 0≤f(n)≤c g(n) untuk semua n≥n₀. f ∈ Ω(g) jika terdapat c&gt;0 dan n₀ sehingga 0≤c g(n)≤f(n) untuk semua n≥n₀. f ∈ Θ(g) jika f ∈ O(g) dan f ∈ Ω(g). f ∈ o(g) jika untuk setiap c&gt;0 terdapat n₀ sehingga f(n)&lt;c g(n) untuk semua n≥n₀; f ∈ ω(g) jika untuk setiap c&gt;0 terdapat n₀ sehingga c g(n)&lt;f(n) untuk semua n≥n₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(n),g(n)&gt;0 pada n yang cukup besar, jika limₙ→∞ f(n)/g(n)=0, maka f ∈ o(g); jika limitnya L dengan 0&lt;L&lt;∞, maka f ∈ Θ(g); jika limitnya ∞, maka f ∈ ω(g). Kegagalan limit tidak dengan sendirinya menentukan hubungan asimptotik. Untuk model langkah, nyatakan biaya per langkah, jumlah kemunculan langkah, dan jumlahkan biaya; baru setelah itu sederhanakan pertumbuhannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n≥1, f(n)=3n²+2n+1 dan g(n)=n² memenuhi f(n)/g(n)=3+2/n+1/n² → 3, sehingga f ∈ Θ(g). Latihan: bandingkan n log n dengan n² menggunakan limit hasil bagi dan nyatakan kesimpulan dalam notasi yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Contoh jumlah langkah bersifat matematis dan abstrak; tidak mencakup analisis implementasi, perangkat keras, struktur data, atau algoritma nyata.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi peta ringkas dari definisi menuju penggunaan notasi pada pertumbuhan fungsi dan analisis dasar. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap O sebagai batas ketat, menyimpulkan Θ hanya dari satu batas, atau menggunakan limit hasil bagi ketika penyebut tidak positif untuk n yang cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Lima Tahap Membandingkan Dua Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan prosedur terurut untuk membandingkan laju tumbuh dua fungsi dengan definisi atau limit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca memilih dan menerapkan metode perbandingan yang sahih.</p>
  <h4>Poin bahasan</h4><p>Protokol terdiri atas penetapan domain dan tanda, pemilihan rasio, evaluasi limit bila tersedia, penerjemahan hasil ke notasi, serta pemeriksaan kesimpulan terhadap definisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil f dan g tak-negatif, dengan g(n)&gt;0 untuk semua n yang cukup besar. Rasio r(n)=f(n)/g(n) digunakan untuk menguji perbandingan; hasilnya harus dibaca sebagai relasi asimptotik, bukan persamaan fungsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1: tetapkan domain dan pastikan g(n)&gt;0 akhirnya. Tahap 2: bentuk r(n)=f(n)/g(n). Tahap 3: hitung limit r(n), jika ada. Tahap 4: jika limit 0, simpulkan f ∈ o(g); jika limit L dengan 0&lt;L&lt;∞, simpulkan f ∈ Θ(g); jika limit ∞, simpulkan f ∈ ω(g). Tahap 5: verifikasi bahwa asumsi dan kesimpulan sesuai definisi. Jika limit tidak ada atau tidak dapat dihitung, gunakan definisi atau metode lain; jangan memaksakan klasifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(n)=n dan g(n)=n+1, dengan n≥1, f(n)/g(n)=n/(n+1) → 1; maka f ∈ Θ(g). Latihan: terapkan lima tahap pada f(n)=n dan g(n)=n² untuk n≥1.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini tidak membahas teknik limit tingkat lanjut atau teori konvergensi barisan secara umum.</p>
  <h4>Keterkaitan</h4><p>Rasio fungsi menghubungkan perbandingan laju tumbuh dengan notasi asimptotik, sedangkan prosedur tetap tunduk pada definisi formal. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Graham, Knuth, &amp; Patashnik (1994), Ch. 9.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap limit rasio yang tidak ada sebagai bukti bahwa kedua fungsi tak dapat dibandingkan, atau menyimpulkan Θ dari limit positif tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Bahasa Populer “Big-O” dan Ketepatan Formal Θ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pemakaian populer istilah “Big-O” dari klaim matematis tentang batas atas atau batas ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan ketika istilah Big-O dipakai secara longgar untuk menyebut laju tumbuh yang dianggap tepat.</p>
  <h4>Poin bahasan</h4><p>Secara formal, O(g) hanya menjamin batas atas asimptotik. Pernyataan Θ(g) menjamin bahwa fungsi sekaligus dibatasi atas dan bawah oleh kelipatan positif g, untuk n yang cukup besar. Karena itu, klaim “berorde Θ(g)” lebih tepat jika yang dimaksud adalah laju tumbuh ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f,g tak-negatif, f ∈ Θ(g) tepat ketika f ∈ O(g) dan f ∈ Ω(g). Relasi O bersifat inklusif: suatu fungsi dapat berada dalam O(g) meskipun tumbuh jauh lebih lambat daripada g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f(n)=n dan g(n)=n² untuk n≥1, maka f ∈ O(g), sebab n≤n²; tetapi f ∉ Θ(g), sebab n²/n=n → ∞. Untuk klaim batas ketat, buktikan kedua arah atau tunjukkan bahwa f(n)/g(n) menuju konstanta positif berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi 3n²+2n+1 berada dalam Θ(n²), sebab untuk n≥1 berlaku n²≤3n²+2n+1≤6n². Latihan: jelaskan mengapa n² ∈ O(n³) tidak membuktikan n² ∈ Θ(n³).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada makna formal notasi; konvensi pelaporan kinerja algoritma nyata tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini menjaga ketepatan saat menerjemahkan bahasa informal ke pernyataan batas asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut O sebagai “laju tumbuh tepat”, menganggap f ∈ O(g) berarti f ∈ Θ(g), atau menulis O(g)=f seolah-olah O(g) adalah satu fungsi tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Analisis Algoritma Ilmu Komputer dan Kelas P–NP</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan hubungan konseptual dengan Ilmu Komputer sambil menegaskan bahwa analisis algoritma nyata serta teori P–NP tidak menjadi materi bab ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan pemodelan jumlah langkah sebagai dasar konseptual untuk kajian algoritma, tanpa memasuki analisis implementasi atau kompleksitas lanjut.</p>
  <h4>Poin bahasan</h4><p>Dalam model abstrak, ukuran masukan n menjadi variabel, dan jumlah operasi dasar dinyatakan sebagai fungsi T(n). Notasi asimptotik merangkum pertumbuhan T(n), tetapi tidak dengan sendirinya menentukan biaya nyata. Kelas P–NP memerlukan definisi dan perangkat teori kompleksitas yang melampaui pembahasan ini.</p>
  <h4>Definisi &amp; notasi</h4><p>T(n) menyatakan jumlah langkah dalam model yang telah ditetapkan untuk masukan berukuran n. Pernyataan T(n) ∈ O(g(n)) hanya memberikan batas atas asimptotik dalam model tersebut; ia bukan klaim langsung tentang waktu eksekusi pada perangkat tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n≥1, model T(n)=4n+7 memenuhi T(n)≤11n, sehingga T(n) ∈ O(n); selain itu T(n)≥4n, sehingga T(n) ∈ Ω(n), dan karenanya T(n) ∈ Θ(n). Penghitungan ini mengandaikan bahwa setiap langkah yang dihitung memiliki biaya satuan dalam model abstrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model abstrak menghitung n operasi berbiaya satu dan satu operasi tambahan berbiaya satu, jumlahnya T(n)=n+1, yang berada dalam Θ(n) untuk n≥1. Latihan: tunjukkan batas atas dan bawah linear untuk T(n)=2n+5 pada n≥1.</p>
  <h4>Batas Cakupan</h4><p>Analisis program dan algoritma nyata menjadi ranah Ilmu Komputer. Definisi kelas P dan NP, reduksi, kelengkapan NP, serta pertanyaan P versus NP tidak dikembangkan di sini dan merupakan materi jenjang lanjut.</p>
  <h4>Keterkaitan</h4><p>Pemodelan fungsi jumlah langkah menjadi jembatan dari matematika diskrit menuju kajian kompleksitas algoritma, tanpa menggantikan analisis program yang kontekstual. Sumber: Rosen (2012), Ch. 3.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah langkah abstrak dengan waktu nyata, menganggap notasi O menentukan efisiensi praktis, atau menyimpulkan status P–NP hanya dari pertumbuhan satu fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Bebas Salah Konsep</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan definisi, asumsi, dan batas interpretasi sebelum menuliskan kesimpulan asimptotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar cek untuk menilai apakah pernyataan dan penyederhanaan asimptotik konsisten secara matematis.</p>
  <h4>Poin bahasan</h4><p>Periksa domain, tanda fungsi, kuantor pada definisi, jenis batas yang diklaim, syarat limit, asumsi model langkah, serta batas cakupan bidang.</p>
  <h4>Definisi &amp; notasi</h4><p>O berarti batas atas; Ω berarti batas bawah; Θ berarti batas atas dan bawah; o berarti batas atas tegas; ω berarti batas bawah tegas. Semua relasi dipahami untuk n yang cukup besar, bukan harus berlaku untuk setiap nilai awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menerima klaim, pastikan: (1) kuantor dan konstanta sesuai definisi; (2) c&gt;0 dan n₀ berada pada domain; (3) penyederhanaan mengabaikan hanya suku yang tidak mengubah kelas pertumbuhan; (4) limit rasio dipakai hanya dengan asumsi penyebut positif untuk n yang cukup besar; (5) kesimpulan menyebut O, Ω, Θ, o, atau ω secara tepat; (6) model langkah dinyatakan; dan (7) klaim tidak melampaui cakupan bab.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim “n²+5n ∈ Θ(n²)” benar: untuk n≥1, n²≤n²+5n≤6n². Klaim “n²+5n ∈ o(n²)” salah, sebab (n²+5n)/n²=1+5/n → 1, bukan 0. Latihan: gunakan daftar cek untuk menilai kedua klaim tersebut.</p>
  <h4>Batas Cakupan</h4><p>Daftar cek ini bukan pengganti pembuktian formal dan tidak mencakup analisis algoritma nyata, kompleksitas lanjut, P–NP, atau teori konvergensi.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan definisi dan notasi menyatukan kaidah perbandingan pertumbuhan dengan penggunaannya dalam penghitungan langkah dasar. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2; Rosen (2012), Ch. 3.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat “untuk n yang cukup besar”, memakai konstanta nol pada batas, menukar o dengan O, atau menganggap kesimpulan batas atas sebagai batas ketat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus: Pemilihan Cara Hitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tiga model jumlah operasi untuk menentukan pilihan yang lebih hemat pada skala input tertentu. Model diperlakukan sebagai fungsi biaya matematis; pembahasan tidak mengukur kinerja program nyata.</p>
  <details>
  <summary><h3>A. Skenario Tiga Metode Hitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan fungsi biaya dan asumsi perbandingannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga cara hitung dengan biaya berbeda dan membandingkannya menggunakan satuan operasi yang sama.</p>
  <h4>Poin bahasan</h4><p>Untuk ukuran input bulat n ≥ 1, diberikan T<sub>1</sub>(n) = 50n + 200, T<sub>2</sub>(n) = 5n log<sub>2</sub> n + 100, dan T<sub>3</sub>(n) = 0,5n<sup>2</sup>. Angka-angka tersebut adalah model biaya, bukan hasil pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>T<sub>i</sub>(n) menyatakan jumlah operasi model ke-i untuk input berukuran n. Nilai logaritma menggunakan basis 2; seluruh nilai T<sub>i</sub> dibandingkan dalam satuan operasi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap n yang ditetapkan, substitusikan n pada ketiga fungsi, hitung nilainya, lalu urutkan dari biaya terkecil ke terbesar. Pilihan berbiaya terkecil menurut model adalah argmin<sub>i∈{1,2,3}</sub> T<sub>i</sub>(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10, diperoleh T<sub>1</sub>(10) = 700, T<sub>2</sub>(10) = 50 log<sub>2</sub>10 + 100 ≈ 266,10, dan T<sub>3</sub>(10) = 50; model ketiga memberi biaya terkecil. Latihan: hitung dan urutkan ketiga biaya untuk n = 50.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak memasukkan waktu tetap perangkat, penggunaan memori, biaya implementasi, ataupun variasi masukan. Analisis program nyata berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Fungsi biaya menghubungkan jumlah operasi dengan laju tumbuh asimptotik. Sumber: Cormen dkk. (2022), Ch. 3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi biaya sebagai pengukuran empiris, mengabaikan konstanta pada evaluasi numerik, atau membandingkan nilai yang memakai satuan berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Evaluasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan nilai model pada lima ukuran input yang ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi biaya numerik dan mengamati bahwa urutan pilihan dapat berubah saat ukuran input meningkat.</p>
  <h4>Poin bahasan</h4><p>Nilai T<sub>2</sub> dihitung dengan logaritma basis 2. Hasil desimal dibulatkan sampai dua angka di belakang koma; nilai T<sub>1</sub> dan T<sub>3</sub> tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris menyatakan satu nilai n dan ketiga biaya model. Simbol ≈ menandai pembulatan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan T<sub>1</sub>(n) = 50n + 200, T<sub>2</sub>(n) = 5n log<sub>2</sub>n + 100, dan T<sub>3</sub>(n) = 0,5n<sup>2</sup>; evaluasi untuk n = 10, 50, 100, 1000, 10000.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel hasil: n = 10: T<sub>1</sub> = 700, T<sub>2</sub> ≈ 266,10, T<sub>3</sub> = 50; n = 50: T<sub>1</sub> = 2700, T<sub>2</sub> ≈ 1510,96, T<sub>3</sub> = 1250; n = 100: T<sub>1</sub> = 5200, T<sub>2</sub> ≈ 3421,93, T<sub>3</sub> = 5000; n = 1000: T<sub>1</sub> = 50200, T<sub>2</sub> ≈ 49928,92, T<sub>3</sub> = 500000; n = 10000: T<sub>1</sub> = 500200, T<sub>2</sub> ≈ 664485,62, T<sub>3</sub> = 50000000. Latihan: jelaskan perubahan metode berbiaya terkecil dari satu baris ke baris berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya mencakup lima nilai input dan tiga fungsi yang diberikan; tabel bukan bukti kinerja untuk semua ukuran input atau algoritma nyata.</p>
  <h4>Keterkaitan</h4><p>Evaluasi nilai fungsi melengkapi, tetapi tidak menggantikan, perbandingan laju tumbuh asimptotik. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan terlalu dini, salah memakai basis logaritma, atau menyimpulkan bahwa satu baris tabel menetapkan pilihan terbaik untuk semua n.</p>
  </details>
  <details>
  <summary><h3>C. Titik Silang T<sub>3</sub> vs T<sub>1</sub> dan T<sub>2</sub> vs T<sub>1</sub></h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencari nilai input positif ketika dua model memiliki biaya sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik silang secara aljabar dan menggunakan hasilnya untuk membandingkan kedua fungsi pada sisi yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Titik silang T<sub>3</sub> dan T<sub>1</sub> diperoleh dari persamaan kuadrat. Titik silang T<sub>2</sub> dan T<sub>1</sub> diperoleh dari persamaan logaritmik dan dinyatakan secara numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang positif adalah n &gt; 0 yang memenuhi T<sub>i</sub>(n) = T<sub>j</sub>(n). Untuk T<sub>2</sub>, logaritma tetap berbasis 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan T<sub>3</sub>(n) = T<sub>1</sub>(n) menjadi 0,5n<sup>2</sup> = 50n + 200, sehingga akar positifnya n = 50 + 10√29 ≈ 103,85. Karena selisihnya 0,5n<sup>2</sup> − 50n − 200, T<sub>3</sub> &lt; T<sub>1</sub> untuk 0 &lt; n &lt; 103,85 dan T<sub>3</sub> &gt; T<sub>1</sub> untuk n &gt; 103,85. Persamaan T<sub>2</sub>(n) = T<sub>1</sub>(n) setara dengan n log<sub>2</sub>n − 10n − 20 = 0; akar positifnya n ≈ 1037,77. Selisih T<sub>2</sub> − T<sub>1</sub> bernilai negatif sebelum akar tersebut dan positif sesudahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 1000, yang lebih kecil daripada titik silang T<sub>2</sub> dan T<sub>1</sub>, tabel menunjukkan T<sub>2</sub>(1000) ≈ 49928,92 &lt; T<sub>1</sub>(1000) = 50200. Latihan: gunakan persamaan selisih untuk menjelaskan arah pertidaksamaan pada n = 10000.</p>
  <h4>Batas Cakupan</h4><p>Akar numerik persamaan T<sub>2</sub> = T<sub>1</sub> merupakan pendekatan; kesimpulan perbandingan berlaku bagi fungsi model, bukan bagi implementasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Perbandingan melalui persamaan dan perubahan tanda memberi gambaran titik saat urutan biaya beralih. Sumber: Graham, Knuth, dan Patashnik (1994), Ch. 9.1–9.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik silang sebagai nilai bulat yang tepat, mengabaikan akar yang tidak positif, atau menyimpulkan arah perbandingan tanpa memeriksa tanda selisih.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Θ dan Rekomendasi Sesuai Skala Input</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan laju tumbuh asimptotik dari pilihan biaya pada input berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan ketiga fungsi dan menyusun rekomendasi yang mempertimbangkan ukuran input serta konstanta model.</p>
  <h4>Poin bahasan</h4><p>T<sub>1</sub> berada di Θ(n), T<sub>2</sub> di Θ(n log n), dan T<sub>3</sub> di Θ(n<sup>2</sup>). Ketika n membesar tanpa batas, T<sub>1</sub> akhirnya lebih kecil daripada T<sub>2</sub> dan T<sub>3</sub>; untuk n berhingga, konstanta dan suku tambahan memengaruhi pilihan.</p>
  <h4>Definisi &amp; notasi</h4><p>f(n) ∈ Θ(g(n)) berarti terdapat konstanta positif c<sub>1</sub>, c<sub>2</sub>, dan n<sub>0</sub> sehingga c<sub>1</sub>g(n) ≤ f(n) ≤ c<sub>2</sub>g(n) untuk setiap n ≥ n<sub>0</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk T<sub>1</sub>, suku dominan 50n memberi Θ(n); untuk T<sub>2</sub>, suku dominan 5n log<sub>2</sub>n memberi Θ(n log n); untuk T<sub>3</sub>, suku 0,5n<sup>2</sup> memberi Θ(n<sup>2</sup>). Rekomendasi pada lima ukuran dalam tabel: T<sub>3</sub> terkecil untuk n = 10 dan 50; T<sub>2</sub> terkecil untuk n = 100 dan 1000; T<sub>1</sub> terkecil untuk n = 10000. Untuk keputusan pada n lain, evaluasi ketiga fungsi secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 1000, T<sub>2</sub> lebih kecil daripada T<sub>1</sub> meskipun Θ(n log n) tumbuh lebih cepat daripada Θ(n). Latihan: bedakan alasan rekomendasi pada n = 1000 dari kesimpulan asimptotik saat n → ∞.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi Θ menjelaskan laju tumbuh, bukan ambang praktis universal. Pemilihan algoritma nyata memerlukan model dan pengukuran yang sesuai dengan konteksnya.</p>
  <h4>Keterkaitan</h4><p>Notasi Θ merangkum batas atas dan bawah dengan orde yang sama, sedangkan perbandingan berhingga tetap memerlukan evaluasi fungsi. Sumber: Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelas Θ menentukan pemenang pada setiap input, menghapus konstanta saat menghitung biaya numerik, atau menyamakan rekomendasi model dengan hasil pengukuran nyata.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Akhir untuk Pengambil Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan hasil perbandingan dalam empat blok informasi yang dapat ditindaklanjuti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas model, hasil numerik, ambang peralihan, dan rekomendasi dengan membedakan fakta matematis dari batas interpretasinya.</p>
  <h4>Poin bahasan</h4><p>Laporan akhir terdiri atas empat blok: model biaya; hasil evaluasi; klasifikasi dan titik silang; serta rekomendasi dan batas penggunaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang menunjukkan kesamaan biaya dua fungsi. Kelas Θ menunjukkan laju tumbuh ketika n membesar tanpa batas. Keduanya menjawab pertanyaan yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok 1—Model: T<sub>1</sub>(n) = 50n + 200, T<sub>2</sub>(n) = 5n log<sub>2</sub>n + 100, T<sub>3</sub>(n) = 0,5n<sup>2</sup>. Blok 2—Evaluasi: biaya terkecil di antara ketiga model adalah T<sub>3</sub> untuk n = 10 dan 50, T<sub>2</sub> untuk n = 100 dan 1000, serta T<sub>1</sub> untuk n = 10000. Blok 3—Laju dan peralihan: kelasnya berturut-turut Θ(n), Θ(n log n), dan Θ(n<sup>2</sup>); titik silang T<sub>3</sub> dengan T<sub>1</sub> berada pada n ≈ 103,85, sedangkan T<sub>2</sub> dengan T<sub>1</sub> pada n ≈ 1037,77. Blok 4—Keputusan: untuk input yang diuji, pilih model dengan nilai terkecil; untuk skala sangat besar, T<sub>1</sub> memiliki laju tumbuh paling rendah di antara ketiganya. Validasi terhadap konteks nyata tetap diperlukan sebelum keputusan implementasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: susun laporan empat blok untuk pembaca yang hanya memerlukan rekomendasi bagi n = 1000, dan cantumkan nilai biaya serta batas interpretasinya.</p>
  <h4>Batas Cakupan</h4><p>Laporan hanya menyimpulkan perbandingan matematis dari tiga fungsi yang ditentukan. Laporan tidak mengklaim waktu jalan, penggunaan sumber daya, atau keunggulan algoritma nyata.</p>
  <h4>Keterkaitan</h4><p>Penyajian hasil menggabungkan evaluasi fungsi biaya dengan klasifikasi pertumbuhan asimptotik. Sumber: Rosen (2012), Ch. 3.2; Cormen dkk. (2022), Ch. 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rekomendasi tanpa menyebut ukuran input, mencampur titik silang dengan batas asimptotik, atau menyatakan hasil model sebagai jaminan kinerja nyata.</p>
  </details>
</details>
