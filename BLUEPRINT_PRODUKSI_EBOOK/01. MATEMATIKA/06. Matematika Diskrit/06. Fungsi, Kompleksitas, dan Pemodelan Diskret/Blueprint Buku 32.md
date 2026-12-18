<h1>Asimptotik dan Notasi Besar-O</h1>
<h2>Daftar Bab Buku 32</h2>
<p><strong>Batas Cakupan:</strong> Notasi besar-O, besar-Omega, dan besar-Theta sebagai ukuran laju tumbuh fungsi diskrit beserta aturan penyederhanaan, deret penjumlahan, perkalian, tabel laju tumbuh, dan rekurens sederhana. Analisis program serta algoritma nyata menjadi milik cabang Ilmu Komputer, analisis kompleksitas lanjut dan P-NP berada di jenjang lanjutan, serta fungsi lantai dan atap dibahas tuntas pada Buku 33.</p>

<details>
<summary><h2>Bab 1: Gagasan laju tumbuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membandingkan pertumbuhan dua fungsi f(n) dan g(n) saat ukuran masukan n membesar tanpa batas, sehingga pembaca memahami inti analisis asimptotik sebelum memasuki definisi formal.</p>
  <details>
  <summary><h3>A. Membandingkan dua fungsi saat n membesar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju pertumbuhan dua fungsi f(n) dan g(n) menggunakan tabel nilai untuk n = 1, 10, 100, dan 1.000.</p>
  <h4>Poin bahasan</h4><ul><li>Pengamatan nilai fungsi pada n kecil dibandingkan nilai fungsi pada n besar.</li><li>Konsep suku dominan yang mengendalikan pertumbuhan jangka panjang.</li><li>Perbedaan antara besar konstanta awal dan kemiringan laju tumbuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi bernilai positif f(n) dan g(n) dengan n in N, laju tumbuh diamati dari perilaku rasio f(n)/g(n) saat n menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung nilai f(n) dan g(n) untuk n = 1, 10, 100, 1.000; (2) amati di titik mana salah satu fungsi menyalip yang lain; (3) tentukan fungsi yang tumbuh lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan f(n) = 100n dan g(n) = n^2. Pada n=10: f=1.000 &gt; g=100. Pada n=100: keduanya sama (10.000). Pada n=1.000: f=100.000 &lt; g=1.000.000. Jadi g(n) tumbuh lebih cepat.<br><strong>Latihan:</strong> Pada nilai n berapa g(n) = 2n^2 mulai melampaui f(n) = 50n + 100? <strong>Kunci:</strong> Uji n=26: 2(676)=1.352 &lt; 1.400; uji n=27: 2(729)=1.458 &gt; 1.450. Jadi mulai n=27.</p>
  <h4>Batas Cakupan</h4><p>Belum menggunakan definisi formal epsilon-delta atau pembuktian batas atas O-besar (dibahas Bab 2).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi perilaku jangka panjang untuk seluruh definisi asimptotik pada Bab 2 dan 3. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menilai fungsi hanya pada n=1 atau n=5 sering menipu karena konstanta besar menutupi suku pangkat yang lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Titik silang dua fungsi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai bilangan bulat positif n0 tempat fungsi berorde lebih tinggi mulai selalu berada di atas fungsi berorde lebih rendah.</p>
  <h4>Poin bahasan</h4><ul><li>Penyelesaian pertidaksamaan f(n) &lt;= g(n) secara aljabar atau tabel uji.</li><li>Makna titik silang sebagai awal perilaku asimptotik.</li><li>Perbandingan suku linear, kuadrat, dan eksponensial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik silang n0 adalah bilangan bulat terkecil sedemikian rupa sehingga untuk setiap n &gt;= n0 berlaku g(n) &gt;= f(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) susun pertidaksamaan g(n) - f(n) &gt;= 0, (2) cari akar positif persamaan batas, (3) bulatkan ke atas ke bilangan bulat terdekat lalu verifikasi nilai n0 dan n0-1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan 2^n dan n^2. Untuk n=2: 4=4; n=3: 8&lt;9; n=4: 16=16; n=5: 32&gt;25. Jadi mulai n0=5 berlaku 2^n &gt; n^2.<br><strong>Latihan:</strong> Tentukan n0 terkecil sehingga 3n^2 &gt;= 12n + 15. <strong>Kunci:</strong> 3n^2 - 12n - 15 &gt;= 0 -&gt; n^2 - 4n - 5 &gt;= 0 -&gt; (n-5)(n+1) &gt;= 0. Jadi n0 = 5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi monoton naik untuk n &gt;= 1.</p>
  <h4>Keterkaitan</h4><p>Mengawali pencarian konstanta saksi n0 pada definisi O-besar Bab 2A. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena 2^3=8 &lt; 3^2=9 maka fungsi kuadrat lebih cepat daripada eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh konstanta dan suku kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa pengali konstanta dan suku berderajat rendah tidak mengubah kelas laju tumbuh saat n sangat besar.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio (a n^2 + b n + c) / n^2 menuju a saat n menuju tak hingga.</li><li>Perbedaan konstanta terhadap perubahan faktor 10x pada ukuran n.</li><li>Alasan analisis asimptotik mengabaikan suku minor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk f(n) = 5n^2 + 20n + 100 dan suku dominan 5n^2, rasio f(n) / (5n^2) = 1 + 4/n + 20/n^2 -&gt; 1 ketika n -&gt; infinity.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi setiap suku dengan suku berpangkat tertinggi, (2) hitung nilai setiap pecahan pada n=100 dan n=10.000, (3) amati kontribusi suku minor menyusut mendekati 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada f(n) = 2n^2 + 30n + 50, ketika n=1.000: 2n^2 = 2.000.000 (98,5%), 30n = 30.000 (1,48%), dan 50 (0,002%).<br><strong>Latihan:</strong> Hitung persentase kontribusi suku 10n pada g(n) = n^2 + 10n saat n=1.000. <strong>Kunci:</strong> 10.000 / 1.010.000 = 0,99%.</p>
  <h4>Batas Cakupan</h4><p>Dalam aplikasi nyata dengan n kecil, konstanta tetap penting (dibahas pada kajian kasus Bab 18).</p>
  <h4>Keterkaitan</h4><p>Melatari aturan penyederhanaan notasi O-besar pada Bab 4. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku +1000 selalu signifikan tanpa membandingkannya dengan nilai suku utama pada n besar.</p>
  </details>
  <details>
  <summary><h3>D. Dampak menggandakan ukuran masukan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor pengali nilai fungsi saat ukuran masukan n digandakan (n -&gt; 2n) untuk membedakan perilaku linear, kuadrat, dan eksponensial.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi linear: f(2n) = 2 f(n).</li><li>Fungsi kuadrat: f(2n) = 4 f(n).</li><li>Fungsi kubik: f(2n) = 8 f(n), dan eksponensial 2^{2n} = (2^n)^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penggandaan didefinisikan sebagai R(n) = f(2n) / f(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) substitusi 2n ke dalam rumus fungsi, (2) bagi f(2n) dengan f(n), (3) tafsirkan faktor kenaikan sebagai ciri orde tumbuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n) = 3n^2, f(2n) = 3(2n)^2 = 12n^2, sehingga R(n) = 4 (naik 4 kali lipat). Untuk g(n) = 2^n, g(2n) = 4^n = (2^n)^2.<br><strong>Latihan:</strong> Berapa faktor kenaikan f(n) = 7n^3 saat n digandakan menjadi 2n? <strong>Kunci:</strong> (2)^3 = 8 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau rasio n -&gt; 2n pada suku tunggal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman praktis tabel laju tumbuh Bab 5 dan Bab 10. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka menggandakan n pada fungsi n^2 hanya menggandakan hasilnya menjadi 2 kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Mengamati pertumbuhan logaritmik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perilaku fungsi log_2(n) yang tumbuh sangat lambat dan hanya bertambah 1 ketika n digandakan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi log_2(n) sebagai banyaknya kali n dapat dibagi 2 hingga mencapai 1.</li><li>Sifat log_2(2n) = log_2(n) + 1.</li><li>Perbandingan antara n dan log_2(n) pada n = 10^6 dan n = 10^9.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap basis b &gt; 1, log_b(n) tumbuh lebih lambat dari pangkat positif n^epsilon mana pun (epsilon &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) nyatakan n sebagai 2^k, (2) baca nilai log_2(n) = k, (3) amati bahwa dari n=1.024 ke n=1.048.576 nilai logaritma hanya naik dari 10 ke 20.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> log_2(1.024) = 10, log_2(1.048.576) = 20, log_2(1.073.741.824) = 30. Masukan naik satu juta kali lipat, tetapi nilai log_2 hanya naik 3 kali lipat dari 10 ke 30.<br><strong>Latihan:</strong> Jika log_2(n) = 16, berapa nilai log_2(8n)? <strong>Kunci:</strong> 16 + log_2(8) = 16 + 3 = 19.</p>
  <h4>Batas Cakupan</h4><p>Perubahan basis logaritma (konstanta pengali) dibahas pada Bab 4D.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penting saat menyusun urutan laju tumbuh di Bab 5. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira log_2(2n) sama dengan 2 log_2(n), padahal seharusnya log_2(n) + 1.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan prasyarat aljabar laju tumbuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau sifat pangkat dan logaritma dasar yang digunakan sepanjang pembuktian notasi asimptotik.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat pangkat: a^m a^n = a^{m+n} dan (a^m)^n = a^{mn}.</li><li>Sifat logaritma: log(ab) = log a + log b dan log(a^k) = k log a.</li><li>Pertidaksamaan dasar: untuk n &gt;= 1 berlaku 1 &lt;= n &lt;= n^2 &lt;= n^3.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan perubahan basis: log_a(n) = log_b(n) / log_b(a) untuk a, b &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi bentuk pangkat atau logaritma, (2) terapkan identitas penyederhanaan, (3) pastikan domain n &gt;= 1 agar semua nilai terdefinisi real.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> log_2(n^3) = 3 log_2(n), dan 2^{n+3} = 8 * 2^n.<br><strong>Latihan:</strong> Sederhanakan rasio log_10(n) / log_2(n). <strong>Kunci:</strong> 1 / log_2(10) = log_10(2) (konstanta sekitar 0,301).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti bab logaritma atau eksponen di cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memastikan prasyarat aljabar siap sebelum Bab 2. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menulis log(a + b) = log a + log b, padahal sifat penjumlahan hanya berlaku untuk logaritma perkalian log(ab).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi batas atas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan definisi formal notasi besar-O (Big-O) dengan pasangan saksi konstanta (C, k), serta melatih pembuktian langsung dan penyangkalan klaim O-besar.</p>
  <details>
  <summary><h3>A. Definisi formal besar-O</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan menafsirkan definisi formal f(x) = O(g(x)) dengan konstanta saksi C &gt; 0 dan titik ambang k.</p>
  <h4>Poin bahasan</h4><ul><li>Klaim: ada C &gt; 0 dan k sehingga |f(x)| &lt;= C |g(x)| untuk semua x &gt; k.</li><li>Makna simbol “=” pada O-besar sebagai keanggotaan kelas fungsi, bukan kesamaan simetris.</li><li>Fungsi C (pengali vertikal) dan k (batas mulai horizontal).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Didefinisikan f(x) adalah O(g(x)) jika terdapat konstanta C dan k sedemikian sehingga |f(x)| &lt;= C |g(x)| whenever x &gt; k. Pasangan (C, k) disebut saksi (witnesses).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis pertidaksamaan |f(x)| &lt;= C |g(x)|, (2) pilih k yang memudahkan penaksiran setiap suku minor dengan suku dominan, (3) jumlahkan koefisien untuk mendapatkan C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan f(x) = x^2 + 2x + 1 adalah O(x^2). Untuk x &gt; 1 berlaku 2x &lt; 2x^2 dan 1 &lt; x^2, sehingga 0 &lt; x^2 + 2x + 1 &lt; 4x^2. Jadi saksi (C, k) = (4, 1) sah.<br><strong>Latihan:</strong> Tentukan satu pasang saksi (C, k) untuk 3x^2 + 5x + 2 = O(x^2). <strong>Kunci:</strong> Untuk x &gt; 1: 3x^2 + 5x^2 + 2x^2 = 10x^2; saksi (10, 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau batas atas O-besar; batas bawah Omega dan batas ketat Theta dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Inti formal dari gagasan laju tumbuh Bab 1. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan klasik adalah mencoba memilih C dan k yang berlaku untuk x = 0 padahal definisi hanya menuntut berlaku untuk x &gt; k.</p>
  </details>
  <details>
  <summary><h3>B. Memilih pasangan saksi berbeda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa pasangan saksi (C, k) untuk satu pernyataan O-besar tidak tunggal dan dapat ditukar-tukar.</p>
  <h4>Poin bahasan</h4><ul><li>Memperbesar nilai k biasanya memungkinkan nilai C yang lebih kecil.</li><li>Memilih k = 1 memudahkan pembuktian cepat pada polinomial.</li><li>Keabsahan setiap pasangan saksi yang memenuhi pertidaksamaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika (C_1, k_1) adalah saksi sah untuk f(x) = O(g(x)), maka setiap pasangan (C_2, k_2) dengan C_2 &gt;= C_1 dan k_2 &gt;= k_1 juga merupakan saksi sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji k=1 dan hitung C terkecil, (2) uji k=10 untuk melihat bagaimana C menyusut, (3) verifikasi pertidaksamaan pada x &gt; k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk x^2 + 2x + 1 = O(x^2): pada k=1 diperoleh C=4. Pada k=2, 2x &lt;= x^2 dan 1 &lt;= x^2/4, sehingga x^2+2x+1 &lt;= 2,25 x^2 (saksi C=3, k=2 juga sah).<br><strong>Latihan:</strong> Cari saksi dengan C=2 untuk f(x) = x^2 + 2x + 1 = O(x^2). <strong>Kunci:</strong> Perlu 2x + 1 &lt;= x^2, benar untuk x &gt; 3 (uji x=3: 7&lt;=9). Saksi (2, 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut nilai C terkecil (infimum) kecuali diminta eksplisit oleh soal.</p>
  <h4>Keterkaitan</h4><p>Memperkuat fleksibilitas pembuktian Bab 2A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa bukti seorang teman salah hanya karena pasangan (C, k) yang dipilihnya berbeda dari kunci jawaban.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan pernyataan besar-O dengan limit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kriteria limit rasio lim_{n-&gt;inf} f(n)/g(n) untuk membuktikan f(n) = O(g(n)) secara cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Jika lim f(n)/g(n) = L dengan 0 &lt;= L &lt; infinity, maka f(n) = O(g(n)).</li><li>Khususnya, jika L = 0 maka f tumbuh jauh lebih lambat dari g (notasi o-kecil).</li><li>Pemanfaatan aturan L'Hopital hanya untuk fungsi kontinu pendamping bila diperlukan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan f(n), g(n) &gt; 0. Jika lim_{n-&gt;inf} f(n)/g(n) = L &lt; inf, maka terdapat k sehingga f(n)/g(n) &lt;= L + 1 untuk semua n &gt; k, sehingga f(n) = O(g(n)) dengan C = L + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bentuk rasio f(n)/g(n), (2) hitung limitnya saat n-&gt;inf, (3) simpulkan f = O(g) jika limit berhingga (0 atau konstanta positif).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Uji 7n^2 + 3n = O(n^2): lim (7n^2+3n)/n^2 = lim (7 + 3/n) = 7 &lt; inf, maka terbukti O(n^2).<br><strong>Latihan:</strong> Buktikan n = O(n^2) memakai kriteria limit. <strong>Kunci:</strong> lim n/n^2 = lim 1/n = 0 &lt; inf, terbukti benar.</p>
  <h4>Batas Cakupan</h4><p>Limit mungkin tidak ada meskipun f = O(g) (misalnya fungsi berosilasi f(n) = n(2 + sin n) = O(n)).</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti aljabar Bab 2A dengan metode kalkulus praktis. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan f bukan O(g) hanya karena limit f(n)/g(n) tidak ada akibat osilasi sinus atau kosinus.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan pernyataan besar-O itu salah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pembuktian kontradiksi untuk menunjukkan bahwa fungsi berorde tinggi tidak berada dalam kelas O fungsi berorde rendah.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi awal ada C dan k sehingga f(n) &lt;= C g(n) untuk semua n &gt; k.</li><li>Menemukan satu nilai n &gt; k yang melanggar pertidaksamaan (misalnya n &gt; C).</li><li>Menyatakan dengan tegas mengapa kontradiksi muncul.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan n^2 != O(n), andaikan ada C, k sehingga n^2 &lt;= C n untuk n &gt; k. Bagi kedua ruas dengan n &gt; 0 didapat n &lt;= C. Pilih n = max(k, C) + 1 untuk memperoleh kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyangkalan: (1) tulis asumsi adanya saksi (C, k), (2) sederhanakan pertidaksamaan untuk n &gt; max(k, 1), (3) tunjukkan batas atas konstan bagi n yang mustahil dipenuhi seluruh n &gt; k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan 2^n != O(n): dari 2^n &lt;= C n, atau ekuivalen 2^n/n &lt;= C. Karena lim 2^n/n = infinity, tidak ada konstanta C yang sanggup membatasinya.<br><strong>Latihan:</strong> Buktikan n^3 bukan O(n^2). <strong>Kunci:</strong> Andaikan n^3 &lt;= C n^2 -&gt; n &lt;= C untuk semua n &gt; k; kontradiksi saat memilih n = max(k, C) + 1.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal hanya untuk fungsi positif yang mudah dibandingkan.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan batas atas O-besar yang terlalu kecil. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyangkal n^2 = O(n) hanya dengan menguji satu angka tetap seperti n=100 tanpa melibatkan konstanta C sembarang.</p>
  </details>
  <details>
  <summary><h3>E. Memahami sifat batas atas yang longgar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa secara matematis n = O(n^2) dan n = O(n^3) sama-sama benar meskipun tidak ketat.</p>
  <h4>Poin bahasan</h4><ul><li>Notasi O menyatakan batas atas (&lt;=), bukan kesamaan laju.</li><li>Alasan praktis selalu memilih batas atas seketat mungkin.</li><li>Persiapan menuju notasi batas ketat Theta pada Bab 3.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap n &gt;= 1 berlaku n &lt;= 1 * n^2 &lt;= 1 * n^3, sehingga n in O(n^2) dan n in O(n^3) keduanya sah menurut definisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) bedakan antara “benar secara formal” dan “ketat/informatif”, (2) bila diminta kelas O paling tepat, pilih fungsi g(n) berorde paling rendah yang masih membatasi f(n).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika f(n) = 4n + 7, maka f(n) = O(n), f(n) = O(n^2), dan f(n) = O(2^n) semuanya benar, tetapi hanya O(n) yang ketat.<br><strong>Latihan:</strong> Di antara O(n^3), O(n log n), dan O(n^2), mana batas atas paling ketat untuk f(n) = 5n^2 + 3n? <strong>Kunci:</strong> O(n^2).</p>
  <h4>Batas Cakupan</h4><p>Definisi formal ketat Theta diberikan di Bab 3B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke kebutuhan batas bawah dan ketat pada Bab 3. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa f(n) = 3n + 1 bukan O(n^2) dengan alasan “pangkatnya berbeda”.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Notasi batas bawah dan batas ketat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi keluarga notasi asimptotik dengan memperkenalkan batas bawah besar-Omega (Omega) dan batas ketat besar-Theta (Theta) beserta sifat refleksif, simetris, dan transitifnya.</p>
  <details>
  <summary><h3>A. Definisi besar-Omega (batas bawah)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dan membuktikan batas bawah asimptotik f(x) = Omega(g(x)) menggunakan pasangan saksi (C, k).</p>
  <h4>Poin bahasan</h4><ul><li>Klaim: ada C &gt; 0 dan k sehingga |f(x)| &gt;= C |g(x)| untuk semua x &gt; k.</li><li>Sifat kebalikan: f = Omega(g) jika dan hanya jika g = O(f).</li><li>Interpretasi sebagai jaminan pertumbuhan minimal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f(x) = Omega(g(x)) berarti terdapat C &gt; 0 dan k sehingga |f(x)| &gt;= C |g(x)| untuk semua x &gt; k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) buang suku positif minor jika f(x) &gt;= suku utama, atau (2) kurangi suku negatif dengan pecahan dari suku utama untuk x cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan f(x) = 3x^2 - 5x = Omega(x^2). Untuk x &gt; 5 berlaku 5x &lt; x^2, jadi 3x^2 - 5x &gt; 2x^2. Saksi (C, k) = (2, 5).<br><strong>Latihan:</strong> Tentukan saksi (C, k) untuk 8x^3 + 5x^2 + 7 = Omega(x^3). <strong>Kunci:</strong> Untuk x &gt; 1, seluruh suku minor positif, maka f(x) &gt;= 8x^3; saksi (8, 1).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi non-negatif untuk n besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas atas O-besar Bab 2 menuju batas ketat Bab 3B. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuang suku bertanda negatif tanpa memastikan besar konstanta pengali di depan suku dominan tetap positif.</p>
  </details>
  <details>
  <summary><h3>B. Definisi besar-Theta (batas ketat)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan f(x) = Theta(g(x)) dengan menunjukkan f(x) sekaligus berada dalam O(g(x)) dan Omega(g(x)).</p>
  <h4>Poin bahasan</h4><ul><li>Ekuivalensi: f = Theta(g) iff f = O(g) dan f = Omega(g).</li><li>Bentuk apitan: C1 |g(x)| &lt;= |f(x)| &lt;= C2 |g(x)| untuk semua x &gt; k.</li><li>Klasifikasi eksak laju tumbuh dua fungsi setara.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f(x) = Theta(g(x)) jika terdapat konstanta positif C1, C2, dan k sehingga C1 |g(x)| &lt;= |f(x)| &lt;= C2 |g(x)| untuk setiap x &gt; k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) cari batas bawah C1 dan k1 untuk Omega, (2) cari batas atas C2 dan k2 untuk O, (3) ambil k = max(k1, k2).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n) = 4n^2 + 3n + 10 (n &gt;= 1): 4n^2 &lt;= f(n) &lt;= 17n^2. Jadi C1=4, C2=17, k=1 membuktikan f(n) = Theta(n^2).<br><strong>Latihan:</strong> Buktikan f(n) = (n^2)/2 - 3n = Theta(n^2). <strong>Kunci:</strong> Untuk n &gt; 12, 3n &lt; n^2/4 sehingga n^2/4 &lt;= f(n) &lt;= n^2/2; saksi (1/4, 1/2, 12).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas notasi kecil-o dan kecil-omega secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2 dan Bab 3A sebagai standar ketepatan laju tumbuh. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu saksi C cukup untuk membuktikan Theta tanpa memberikan batas bawah C1 dan batas atas C2.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria limit untuk Omega dan Theta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan limit rasio f(n)/g(n) untuk langsung membedakan O, Omega, dan Theta.</p>
  <h4>Poin bahasan</h4><ul><li>L = 0: hanya O (bukan Omega maupun Theta).</li><li>0 &lt; L &lt; infinity: berlaku sekaligus O, Omega, dan Theta.</li><li>L = infinity: hanya Omega (bukan O maupun Theta).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan lim_{n-&gt;inf} f(n)/g(n) = L. Jika 0 &lt; L &lt; inf, maka f(n) = Theta(g(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) hitung L = lim f(n)/g(n), (2) klasifikasikan menurut tiga kasus (0, positif berhingga, tak hingga).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n) = 5n^2 + 100n dan g(n) = 2n^2 + 1: L = 5/2 = 2,5 (positif berhingga), maka f(n) = Theta(g(n)).<br><strong>Latihan:</strong> Klasifikasikan hubungan n^2 terhadap n log_2(n) memakai limit! <strong>Kunci:</strong> lim n^2/(n log_2 n) = lim n/log_2 n = infinity, maka n^2 = Omega(n log_2 n).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat limit L ada (baik berhingga maupun tak hingga).</p>
  <h4>Keterkaitan</h4><p>Memperluas kriteria limit Bab 2C ke seluruh tiga notasi utama. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan L=0 sebagai tanda Theta padahal L=0 membuktikan batas atas ketat tidak tercapai (f tumbuh lebih lambat dari g).</p>
  </details>
  <details>
  <summary><h3>D. Sifat relasi O, Omega, dan Theta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat transitivitas, refleksivitas, simetri Theta, dan transpos antara O dan Omega.</p>
  <h4>Poin bahasan</h4><ul><li>Transitivitas berlaku untuk ketiga notasi: O, Omega, dan Theta.</li><li>Refleksivitas berlaku untuk ketiga notasi: f = Theta(f).</li><li>Simetri hanya berlaku pada Theta; untuk O dan Omega berlaku transpos (f=O(g) iff g=Omega(f)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika f = O(g) dan g = O(h), maka f = O(h). Jika f = Theta(g), maka g = Theta(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian rantai: (1) nyatakan hubungan berantai f1 = O(f2) dan f2 = O(f3), (2) kalikan konstanta saksi C1*C2 dan ambil k = max(k1, k2).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Karena log_2 n = O(n) dan n = O(n^2), oleh transitivitas langsung diperoleh log_2 n = O(n^2).<br><strong>Latihan:</strong> Apakah O bersifat simetris? Berikan contoh penyanggah! <strong>Kunci:</strong> Tidak; n = O(n^2) benar tetapi n^2 = O(n) salah.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau sifat dasar tanpa struktur orde parsial abstrak.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan perbandingan berantai pada urutan laju tumbuh di Bab 5. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Membalik pernyataan f = O(g) menjadi g = O(f) seolah-olah O bersifat simetris.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan tiga notasi pada satu fungsi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel klasifikasi O, Omega, dan Theta bagi satu fungsi sasaran terhadap lima fungsi pembanding.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi fungsi mana yang menjadi batas atas saja, bawah saja, atau batas ketat.</li><li>Verifikasi konsistensi antara hasil uji definisi dan uji limit.</li><li>Penggunaan simbol Ya/Tidak secara tegas pada setiap sel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f(n) = 3n^2 + 4n dibandingkan terhadap n, n log n, n^2, n^3, dan 2^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) tentukan orde dominan f(n) = n^2, (2) bandingkan pangkat setiap pembanding terhadap 2, (3) isi kolom O, Omega, Theta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n)=3n^2+4n:<br>vs n: O(Tidak), Omega(Ya), Theta(Tidak)<br>vs n^2: O(Ya), Omega(Ya), Theta(Ya)<br>vs n^3: O(Ya), Omega(Tidak), Theta(Tidak).<br><strong>Latihan:</strong> Isi baris untuk pembanding n^2 log n. <strong>Kunci:</strong> O(Ya), Omega(Tidak), Theta(Tidak).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembandingan fungsi polinomial-logaritmik-eksponensial sederhana.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2 dan 3 sebelum masuk ke aturan aljabar penyederhanaan Bab 4. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis Theta = Ya ketika hanya salah satu dari O atau Omega yang terpenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aturan menyederhanakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum aturan aljabar penting untuk menyederhanakan ekspresi asimptotik: membuang konstanta pengali, membuang suku minor, aturan penjumlahan, aturan perkalian, serta kesetaraan basis logaritma.</p>
  <details>
  <summary><h3>A. Membuang konstanta pengali</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan O(c * g(n)) menjadi O(g(n)) untuk setiap konstanta positif c.</p>
  <h4>Poin bahasan</h4><ul><li>Alasan formal: konstanta c dapat diserap ke dalam saksi C.</li><li>Kasus pengecualian: konstanta di dalam pangkat (2^{2n} tidak sama dengan O(2^n)).</li><li>Penerapan serupa untuk Omega dan Theta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap konstanta c &gt; 0 berlaku Theta(c * g(n)) = Theta(g(n)). Namun 2^{2n} = 4^n != O(2^n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pisahkan faktor konstanta positif yang berdiri sendiri sebagai pengali di luar, (2) hapus faktor tersebut dari notasi, (3) waspadai konstanta di dalam eksponen.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> O(100 n^3) = O(n^3) dan Theta(0,01 n) = Theta(n). Namun 3^{n+2} = 9 * 3^n = Theta(3^n), sedangkan 3^{2n} = 9^n bukan O(3^n).<br><strong>Latihan:</strong> Sederhanakan O(5 * 2^{n+3})! <strong>Kunci:</strong> 5 * 2^{n+3} = 40 * 2^n = O(2^n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstanta negatif pada definisi fungsi biaya.</p>
  <h4>Keterkaitan</h4><p>Aturan penyederhanaan paling awal yang dipakai di Bab 6-9. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menganggap O(2^{2n}) sama dengan O(2^n) karena “2 adalah konstanta”, padahal 2^{2n} = (2^n)^2.</p>
  </details>
  <details>
  <summary><h3>B. Membuang suku berorde lebih rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan seluruh suku minor dari penjumlahan fungsi untuk menyisakan satu suku dominan.</p>
  <h4>Poin bahasan</h4><ul><li>Jika f1 = O(f2), maka O(f1 + f2) = O(f2).</li><li>Menentukan suku dominan dengan membandingkan derajat atau kelas tumbuh.</li><li>Mempertahankan tanda suku dominan pada kasus Omega dan Theta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi positif f1 dan f2, f1 + f2 = Theta(max(f1, f2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uraikan semua suku yang dipisahkan tanda tambah, (2) identifikasi suku yang tumbuh paling cepat, (3) buang seluruh suku lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 7n^3 + 200n^2 + 50n log n + 10.000 = Theta(n^3).<br><strong>Latihan:</strong> Sederhanakan Theta(n log n + n^2 + 50n). <strong>Kunci:</strong> Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk jumlah suku berhingga yang tetap (independen terhadap n).</p>
  <h4>Keterkaitan</h4><p>Mendukung penyederhanaan polinomial (Bab 6) dan penjumlahan (Bab 7). <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuang suku minor pada jumlah yang memiliki n suku (misalnya 1 + 2 + ... + n bukan O(n), melainkan Theta(n^2)).</p>
  </details>
  <details>
  <summary><h3>C. Aturan penjumlahan dan perkalian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan dua pernyataan asimptotik menggunakan teorema penjumlahan max dan teorema perkalian.</p>
  <h4>Poin bahasan</h4><ul><li>Penjumlahan: jika f1=O(g1) dan f2=O(g2), maka f1+f2 = O(max(g1, g2)).</li><li>Perkalian: jika f1=O(g1) dan f2=O(g2), maka f1*f2 = O(g1 * g2).</li><li>Penerapan berulang untuk tiga fungsi atau lebih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f1 + f2 = O(max(|g1|, |g2|)) dan f1 * f2 = O(g1 * g2) dengan saksi C = C1+C2 (jumlah) atau C = C1*C2 (kali) dan k = max(k1, k2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan batas masing-masing komponen, (2) untuk penjumlahan pilih yang maksimum, (3) untuk perkalian kalikan kedua batasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (3n + 5)(n log n + 10) = O(n) * O(n log n) = O(n^2 log n).<br><strong>Latihan:</strong> Tentukan batas O paling ketat dari (n^2 + 4n) + (n^2 log n + 7). <strong>Kunci:</strong> max(n^2, n^2 log n) = n^2 log n, jadi O(n^2 log n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengurangan dua fungsi berorde sama yang dapat saling meniadakan (cancellation).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung analisis Bab 7 dan Bab 8. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan pengurangan O(f) - O(f) = 0, padahal selisih dua fungsi O(n^2) masih bisa berupa Theta(n^2) atau Theta(n).</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan basis logaritma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa log_a(n) dan log_b(n) memiliki orde Theta yang sama untuk setiap basis konstan a, b &gt; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus perubahan basis: log_a(n) = log_b(n) / log_b(a).</li><li>Karena 1 / log_b(a) adalah konstanta positif, rasio keduanya tetap konstan.</li><li>Alasan notasi O(log n) tidak mewajibkan penulisan basis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap a, b &gt; 1, log_a(n) = Theta(log_b(n)). Catatan: sifat ini TIDAK berlaku bila logaritma berada di dalam eksponen (2^{log_2 n} != Theta(2^{log_10 n})).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ganti log_a(n) menjadi log_b(n)/log_b(a), (2) serap faktor konstan ke notasi Theta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> log_10(n) = log_2(n) / log_2(10) ≈ 0,301 * log_2(n), jadi log_10(n) = Theta(log_2(n)). Namun 2^{log_2 n} = n sedangkan 2^{log_10 n} = n^{0,301} (berbeda!).<br><strong>Latihan:</strong> Sederhanakan O(n log_10 n). <strong>Kunci:</strong> O(n log n).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya bila basis a dan b adalah konstanta positif lebih dari 1.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan logaritma Bab 1E. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menghapus basis logaritma ketika logaritma tersebut berada di posisi pangkat seperti 2^{log_b n}.</p>
  </details>
  <details>
  <summary><h3>E. Menyederhanakan ekspresi campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyederhanaan ekspresi majemuk yang menggabungkan konstanta, logaritma, pangkat, dan perkalian sekaligus.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan eksekusi: sederhanakan dalam kurung -&gt; kalikan -&gt; buang suku minor -&gt; buang konstanta.</li><li>Verifikasi akhir menggunakan uji limit rasio.</li><li>Penulisan bentuk kanonik Theta paling rapi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi baku tidak memuat konstanta pengali, basis logaritma, maupun suku minor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) urai atau sederhanakan setiap faktor, (2) terapkan aturan perkalian dan penjumlahan, (3) pastikan hasil akhir dalam bentuk paling ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sederhanakan (5n log_10 n + 2n)(3n + 100) + 7n^2. Faktor pertama = Theta(n log n), faktor kedua = Theta(n), hasil kali = Theta(n^2 log n). Tambah 7n^2 tetap Theta(n^2 log n).<br><strong>Latihan:</strong> Sederhanakan 4n^2 + 3n * log_2(n^5) + 2^{log_2(n^3)}. <strong>Kunci:</strong> 2^{log_2(n^3)} = n^3, yang mendominasi 4n^2 dan 15n log n; hasil Theta(n^3).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ekspresi aljabar tertutup tanpa notasi sigma atau rekursi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketangkasan aljabar untuk Bab 5 hingga Bab 9. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyederhanakan identitas 2^{log_2(n^3)} = n^3 sebelum membandingkan suku dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Urutan laju yang umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun hierarki standar kelas laju tumbuh mulai dari konstan O(1) hingga faktorial O(n!) beserta bukti perbandingan antar kelas berurutan.</p>
  <details>
  <summary><h3>A. Konstan, logaritmik, dan linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga kelas laju tumbuh paling lambat: O(1), O(log n), dan O(n).</p>
  <h4>Poin bahasan</h4><ul><li>Hierarki: O(1) &lt; O(log n) &lt; O(n).</li><li>Perilaku masing-masing saat n naik dari 1.000 menjadi 1.000.000.</li><li>Bukti limit log_2(n) / n -&gt; 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>1 = o(log n), log n = o(n), artinya rasio suku kiri terhadap kanan menuju 0 saat n -&gt; infinity.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji rasio menggunakan L'Hopital: d/dn(ln n) / d/dn(n) = 1/n -&gt; 0, (2) bandingkan nilai numerik pada n = 10^6.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n = 1.000.000: konstanta = 1, log_2(n) ≈ 20, linear = 1.000.000.<br><strong>Latihan:</strong> Mana yang tumbuh lebih cepat: (log_2 n)^2 atau sqrt(n)? <strong>Kunci:</strong> sqrt(n) = n^{0,5} selalu mengalahkan setiap pangkat tetap dari log_2(n).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian perbandingan pangkat umum n^alpha dibahas pada Bab 5B.</p>
  <h4>Keterkaitan</h4><p>Membuka tangga urutan laju tumbuh standar. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira (log n)^{10} akan mengalahkan n^{0,1} untuk semua n; pada kenyataannya n^{0,1} pasti menang saat n cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Linearitm, kuadrat, dan kubik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan kelas n log n, n^2, dan n^3 secara tepat pada hierarki pertumbuhan.</p>
  <h4>Poin bahasan</h4><ul><li>Hierarki: n &lt; n log n &lt; n^2 &lt; n^3.</li><li>Mengapa n log n berada di antara linear dan kuadrat.</li><li>Perbandingan n^a vs n^b untuk sembarang 0 &lt; a &lt; b.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap 0 &lt; a &lt; b berlaku lim n^a / n^b = lim n^{a-b} = 0, sehingga n^a = o(n^b). Juga n log n = o(n^2) karena (log n)/n -&gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi kedua fungsi dengan faktor bersama n, (2) bandingkan sisanya (log n vs n).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan n log_2 n dan n^{1,5}: bagi dengan n menjadi log_2 n vs n^{0,5}. Karena log_2 n = o(n^{0,5}), maka n log_2 n tumbuh lebih lambat dari n^{1,5}.<br><strong>Latihan:</strong> Urutkan dari paling lambat: n^2, n^{1,2}, n log n, n^3. <strong>Kunci:</strong> n log n &lt; n^{1,2} &lt; n^2 &lt; n^3.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fungsi polinomial dan perkaliannya dengan logaritma.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan urutan Bab 5A menuju fungsi eksponensial Bab 5C. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Salah menempatkan n log n sebagai setara dengan n^2 saat menaksir kecepatan algoritma.</p>
  </details>
  <details>
  <summary><h3>C. Polinomial versus eksponensial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap fungsi eksponensial a^n (a &gt; 1) pada akhirnya mengalahkan seluruh polinomial n^d (d &gt; 0).</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan 1,01^n vs n^100 saat n sangat besar.</li><li>Perbedaan basis eksponensial: 2^n vs 3^n (tidak sama kelas Theta!).</li><li>Bukti dengan mengambil logaritma kedua ruas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap a &gt; 1 dan d &gt; 0 berlaku lim n^d / a^n = 0. Juga untuk 1 &lt; a &lt; b berlaku lim a^n / b^n = lim (a/b)^n = 0, sehingga 2^n = o(3^n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ambil log_2 kedua ruas bila angkanya rumit, (2) bandingkan d log_2(n) dengan n log_2(a), (3) karena n mendominasi log_2(n), eksponensial selalu menang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan 2^n dan 3^n: lim (2/3)^n = 0, jadi 2^n tumbuh jauh lebih lambat dari 3^n.<br><strong>Latihan:</strong> Mana tumbuh lebih cepat: n^{10} atau (1,5)^n? <strong>Kunci:</strong> (1,5)^n, karena basis 1,5 &gt; 1.</p>
  <h4>Batas Cakupan</h4><p>Batas kelayakan komputasi praktis dibahas singkat di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan jurang pertumbuhan antara kelas polinomial dan eksponensial. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 2^n dan 3^n keduanya sama-sama “eksponensial” sehingga dianggap berada di kelas Theta yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Eksponensial versus faktorial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa fungsi faktorial n! tumbuh lebih cepat dari fungsi eksponensial a^n untuk setiap konstanta a &gt; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio a^n / n! menuju 0 saat n menuju tak hingga.</li><li>Pendekatan Stirling: log_2(n!) = Theta(n log n).</li><li>Perbandingan n! terhadap n^n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua konstanta a &gt; 0 berlaku a^n = o(n!), dan n! = o(n^n). Menurut pendekatan logaritma Stirling, log(n!) = Theta(n log n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis faktorial sebagai perkalian 1*2*...*n, (2) bandingkan dengan a*a*...*a (n kali), (3) setelah indeks melebihi a, setiap faktor baru selalu lebih besar daripada a.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n=20: 2^20 = 1.048.576 sedangkan 20! ≈ 2,43 x 10^{18}.<br><strong>Latihan:</strong> Bandingkan laju tumbuh n! dan 10^n! <strong>Kunci:</strong> n! tumbuh lebih cepat karena setelah faktor ke-10 setiap pengali baru melebihi 10.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh rumus Stirling dengan integral tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi puncak tangga urutan laju tumbuh Bab 5. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira 100^n lebih cepat daripada n! hanya karena basis 100 terlihat sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengurutkan enam fungsi sekaligus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun enam fungsi campuran (log, akar, polinom, eksponensial, faktorial) dari laju tumbuh paling lambat ke paling cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan transformasi logaritma untuk membandingkan fungsi berbentuk pangkat rumit.</li><li>Verifikasi berpasangan pada dua fungsi yang berdekatan.</li><li>Penulisan rantai pertidaksamaan asimptotik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika f, g &gt;= 1 monoton, maka f &lt;&lt; g dapat diuji lewat log f &lt;&lt; log g bila perbedaannya bersifat eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pisahkan fungsi ke kelompok log, polinomial, eksponensial, dan super-eksponensial; (2) urutkan di dalam tiap kelompok; (3) gabungkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Urutkan: n!, 2^n, n^2, log_2 n, n log_2 n, sqrt(n). Hasil: log_2 n &lt; sqrt(n) &lt; n log_2 n &lt; n^2 &lt; 2^n &lt; n!.<br><strong>Latihan:</strong> Urutkan: n^n, 3^n, n^{3}, (log n)^3, 2^{2n}. <strong>Kunci:</strong> (log n)^3 &lt; n^3 &lt; 3^n &lt; 2^{2n} (=4^n) &lt; n^n.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fungsi positif monoton standar.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan seluruh hierarki Bab 5 sebelum masuk ke polinomial Bab 6. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah 2^{2n} menjadi 4^n sehingga salah menempatkannya di bawah 3^n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Notasi besar-O pada polinom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teorema batas atas dan ketat khusus pada fungsi polinomial berderajat d beserta contoh pembuktian saksi eksplisit.</p>
  <details>
  <summary><h3>A. Teorema orde polinomial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap polinomial berderajat d memiliki laju tumbuh Theta(n^d).</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan teorema untuk P(n) = a_d n^d + ... + a_1 n + a_0 dengan a_d &gt; 0.</li><li>Rumus saksi cepat: k = 1 dan C = sum |a_i|.</li><li>Mengapa suku derajat tertinggi d selalu menentukan orde.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika P(x) = a_d x^d + a_{d-1} x^{d-1} + ... + a_0 dengan a_d &gt; 0, maka P(x) = O(x^d) dengan saksi C = |a_d| + ... + |a_0| dan k = 1, serta P(x) = Theta(x^d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan koefisien tertinggi a_d tak nol, (2) untuk x &gt;= 1 ganti tiap x^i dengan x^d, (3) jumlahkan nilai mutlak koefisien sebagai C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk P(x) = 4x^3 - 2x^2 + 5x - 7: untuk x &gt; 1, |P(x)| &lt;= (4+2+5+7)x^3 = 18x^3. Jadi P(x) = O(x^3) dengan saksi (18, 1).<br><strong>Latihan:</strong> Tentukan saksi (C, 1) untuk Q(x) = 2x^4 + 3x^2 - x + 6 = O(x^4). <strong>Kunci:</strong> C = 2 + 3 + 1 + 6 = 12; saksi (12, 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk derajat d tetap (konstan) non-negatif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan penyederhanaan Bab 4 pada keluarga polinomial umum. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Melupakan nilai mutlak pada koefisien negatif sehingga jumlah saksi C terlalu kecil saat x mendekati 1.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial dengan koefisien negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas bawah Omega(x^d) saat terdapat suku minor bertanda negatif pada polinomial.</p>
  <h4>Poin bahasan</h4><ul><li>Trik mengambil setengah dari koefisien tertinggi: a_d/2.</li><li>Pemilihan k agar jumlah seluruh suku minor kurang dari (a_d/2) x^d.</li><li>Penggabungan batas bawah dan batas atas menjadi Theta(x^d).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan M = sum_{i=0}^{d-1} |a_i|. Untuk x &gt; max(1, 2M / a_d), berlaku P(x) &gt;= (a_d / 2) x^d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung a_d dan M = jumlah nilai mutlak koefisien minor, (2) tetapkan k = max(1, ceil(2M / a_d)), (3) simpulkan P(x) = Omega(x^d) dengan C1 = a_d/2.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> P(x) = 2x^2 - 10x - 4: a_d=2, M=14, maka 2M/a_d = 14. Untuk x &gt; 14: 10x+4 &lt;= 14x &lt; x^2, sehingga P(x) &gt;= x^2 (saksi C1=1, k=14).<br><strong>Latihan:</strong> Berikan saksi batas bawah untuk 4x^3 - 8x^2 = Omega(x^3). <strong>Kunci:</strong> Untuk x &gt; 4: 8x^2 &lt; 2x^3, jadi P(x) &gt;= 2x^3 (saksi C1=2, k=4).</p>
  <h4>Batas Cakupan</h4><p>Koefisien suku tertinggi a_d diasumsikan positif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti Bab 6A untuk kasus batas bawah. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena ada suku -1000x^2 maka polinomial 2x^3 - 1000x^2 tidak termasuk Omega(x^3).</p>
  </details>
  <details>
  <summary><h3>C. Hasil kali dan pangkat polinomial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde asimptotik hasil perkalian dan perpangkatan dua polinomial tanpa menjabarkan seluruh sukunya.</p>
  <h4>Poin bahasan</h4><ul><li>Derajat hasil kali = jumlah derajat: Theta(n^p) * Theta(n^q) = Theta(n^{p+q}).</li><li>Derajat hasil pangkat = p * k.</li><li>Mengabaikan suku minor di dalam tanda kurung sebelum mengalikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika P(n) berderajat p dan Q(n) berderajat q, maka P(n) Q(n) = Theta(n^{p+q}) dan (P(n))^k = Theta(n^{pk}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) identifikasi derajat p dan q masing-masing faktor, (2) jumlahkan p+q (atau kalikan pk), (3) tulis langsung hasil Theta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (3n^2 + 5n)(2n^3 - 4n + 1)^2 = Theta(n^2) * Theta((n^3)^2) = Theta(n^8).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n + 1)(n + 2)(n + 3). <strong>Kunci:</strong> Theta(n^3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjumlahan dua polinomial berderajat sama yang suku tertingginya saling menghapus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan perkalian Bab 4C khusus pada fungsi aljabar. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien dan menjumlahkan eksponen secara keliru menjadi n^{p*q} alih-alih n^{p+q}.</p>
  </details>
  <details>
  <summary><h3>D. Polinomial rasional (pecahan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju tumbuh hasil bagi dua polinomial P(n)/Q(n) berdasarkan selisih derajat pembilang dan penyebut.</p>
  <h4>Poin bahasan</h4><ul><li>Derajat p &gt; q: Theta(n^{p-q}).</li><li>Derajat p = q: Theta(1) (mendekati konstanta).</li><li>Derajat p &lt; q: menuju 0 (terbatas dalam O(1)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk P(n) berderajat p dan Q(n) berderajat q, lim P(n)/Q(n) bergantung pada p - q, sehingga P(n)/Q(n) = Theta(n^{p-q}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan derajat pembilang p dan penyebut q, (2) hitung p-q, (3) simpulkan orde Theta(n^{p-q}).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (6n^4 + 2n) / (3n^2 + 5) = Theta(n^{4-2}) = Theta(n^2).<br><strong>Latihan:</strong> Tentukan orde Theta dari (5n^3 + 7n^2) / (n^3 + 2n + 1). <strong>Kunci:</strong> Theta(n^{3-3}) = Theta(1).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan Q(n) tidak memiliki akar bulat positif besar di luar titik k.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis rasio dan pembulatan pecahan pada fungsi kompleks. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membagi 6n^4 dengan 3n^2 dan keliru menulis Theta(2n^2) tanpa membuang konstanta pengali 2.</p>
  </details>
  <details>
  <summary><h3>E. Latihan klasifikasi polinomial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan paket latihan penentuan saksi (C, k), derajat dominan, dan penyederhanaan polinomial rasional.</p>
  <h4>Poin bahasan</h4><ul><li>Latihan menentukan saksi O dan Omega secara eksplisit.</li><li>Latihan menentukan hasil kali polinomial dengan logaritma.</li><li>Pengecekan hasil dengan substitusi angka besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji akhir selalu memastikan nilai numerik C g(n) berada di atas f(n) untuk n = k+1 dan n = 10k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan derajat dominan, (2) hitung saksi C dan k, (3) uji dua titik verifikasi di atas k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n) = (2n^2 + 1)(n + 3), orde dominannya adalah 2n^3 sehingga Theta(n^3). Penjabaran: 2n^3 + 6n^2 + n + 3 &lt;= 12n^3 untuk n &gt; 1 (saksi C=12, k=1).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n^2 + 1) / (n + 1) + 4n log_2 n. <strong>Kunci:</strong> Pecahan = Theta(n); ditambah 4n log_2 n menghasilkan Theta(n log n).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas latihan ke fungsi irasional bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum masuk ke penjumlahan deret sigma di Bab 7. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa (n^2+1)/(n+1) harus selalu disederhanakan menjadi bentuk pembagian bersusun sebelum diketahui ordenya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Notasi besar-O pada penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menaksir laju tumbuh deret penjumlahan sigma menggunakan batas atas sederhana, rumus tertutup deret aritmatika/geometri, dan deret harmonik.</p>
  <details>
  <summary><h3>A. Batas atas cepat jumlah n suku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir sum_{i=1}^{n} a_i dengan mengalikan banyak suku n terhadap suku terbesarnya.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip dasar: sum_{i=1}^{n} i^k &lt;= n * n^k = n^{k+1}.</li><li>Kapan batas atas cepat sudah ketat (Theta) dan kapan terlalu longgar.</li><li>Penerapan pada deret i, i^2, i^3, dan log i.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap k &gt;= 0 berlaku sum_{i=1}^{n} i^k = O(n^{k+1}). Secara tepat nilainya adalah Theta(n^{k+1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung banyak suku penjumlahan, (2) cari batas atas tiap suku, (3) kalikan banyak suku dengan batas atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> sum_{i=1}^{n} i = 1+2+...+n &lt;= n+n+...+n = n^2, sehingga pasti O(n^2).<br><strong>Latihan:</strong> Tentukan batas atas cepat dari sum_{i=1}^{n} log_2(i). <strong>Kunci:</strong> Tiap suku &lt;= log_2(n), ada n suku, jadi O(n log n) (bahkan Theta(n log n)).</p>
  <h4>Batas Cakupan</h4><p>Tidak selalu ketat pada deret geometri yang suku-sukunya mengecil atau membesar eksponensial.</p>
  <h4>Keterkaitan</h4><p>Teknik estimasi sigma paling cepat sebelum memakai rumus tertutup. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas atas cepat pada sum_{i=0}^{n} 2^i menghasilkan O(n 2^n), padahal batas ketatnya adalah Theta(2^n).</p>
  </details>
  <details>
  <summary><h3>B. Deret aritmatika dan jumlah pangkat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus tertutup jumlah bilangan asli dan jumlah kuadrat untuk membuktikan batas ketat Theta.</p>
  <h4>Poin bahasan</h4><ul><li>sum_{i=1}^{n} i = n(n+1)/2 = Theta(n^2).</li><li>sum_{i=1}^{n} i^2 = n(n+1)(2n+1)/6 = Theta(n^3).</li><li>Metode membanting separuh suku bawah untuk batas bawah Omega.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk batas bawah: sum_{i=1}^{n} i &gt;= sum_{i=ceil(n/2)}^{n} i &gt;= (n/2)(n/2) = n^2/4 = Omega(n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tuliskan rumus tertutup deret, (2) ambil derajat tertinggi, (3) buang konstanta 1/2 atau 1/6.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> sum_{i=1}^{n} (3i + 2) = 3 * n(n+1)/2 + 2n = 1,5n^2 + 3,5n = Theta(n^2).<br><strong>Latihan:</strong> Tentukan orde Theta dari sum_{i=1}^{n} (2i^2 - i). <strong>Kunci:</strong> 2 * Theta(n^3) - Theta(n^2) = Theta(n^3).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pangkat bilangan bulat positif tetap.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti ketat bagi klaim Bab 7A. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa 1 + 2 + ... + n = O(n) karena tiap suku terlihat linear.</p>
  </details>
  <details>
  <summary><h3>C. Deret geometri naik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jumlah deret geometri dengan rasio r &gt; 1 selalu didominasi oleh suku terakhirnya.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus tertutup sum_{i=0}^{n} r^i = (r^{n+1} - 1) / (r - 1).</li><li>Implikasi: Theta(r^n) untuk r &gt; 1.</li><li>Mengapa rasio r &gt; 1 membuat seluruh suku sebelumnya kecil dibanding suku akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk r &gt; 1 tetap berlaku sum_{i=0}^{n} r^i = (r^{n+1} - 1)/(r - 1) = Theta(r^n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pastikan r adalah konstanta &gt; 1, (2) terapkan rumus tertutup, (3) buang konstanta 1/(r-1) dan suku -1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 1 + 2 + 4 + ... + 2^n = 2^{n+1} - 1 = Theta(2^n).<br><strong>Latihan:</strong> Tentukan orde Theta dari sum_{i=0}^{n} 3^i. <strong>Kunci:</strong> (3^{n+1} - 1)/2 = Theta(3^n).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan deret geometri turun (0 &lt; r &lt; 1) yang dibahas pada Bab 7D.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi taksiran longgar Bab 7A untuk deret eksponensial. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menulis sum_{i=0}^{n} 2^i = Theta(n * 2^n) karena lupa bahwa rasio r=2 membuat suku-suku awalnya mengecil geometris.</p>
  </details>
  <details>
  <summary><h3>D. Deret geometri turun dan deret harmonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku deret geometri turun (O(1)) dari deret harmonik (Theta(log n)).</p>
  <h4>Poin bahasan</h4><ul><li>Deret geometri turun (0 &lt; r &lt; 1): jumlahnya terbatas oleh 1/(1-r) = Theta(1).</li><li>Deret harmonik H_n = sum_{i=1}^{n} 1/i = Theta(ln n).</li><li>Bukti pengelompokan pangkat 2 untuk batas atas dan bawah H_n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sum_{i=0}^{n} r^i &lt; 1/(1-r) = Theta(1) untuk 0 &lt; r &lt; 1. Untuk H_n = 1 + 1/2 + ... + 1/n berlaku ln(n+1) &lt;= H_n &lt;= 1 + ln n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) periksa apakah rasio r &lt; 1 (hasil konstan), (2) untuk 1/i gunakan hasil baku H_n = Theta(log n).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 1 + 1/2 + 1/4 + ... + 1/2^n &lt; 2 = Theta(1). Sedangkan 1 + 1/2 + 1/3 + ... + 1/n = Theta(log n).<br><strong>Latihan:</strong> Berapa orde Theta dari sum_{i=1}^{n} (n / i)? <strong>Kunci:</strong> Keluarkan n: n * H_n = Theta(n log n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji konvergensi deret tak hingga umum seperti di cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk analisis perulangan bersarang dan pembagian berulang di Bab 9. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka H_n konvergen ke konstanta O(1) hanya karena sukunya 1/n menuju nol.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menaksir sigma campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde Theta dari beberapa penjumlahan sigma yang mengandung kombinasi polinomial, geometri, dan harmonik.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan sigma atas suku-sukunya.</li><li>Penentuan suku dominan di antara hasil masing-masing sigma.</li><li>Verifikasi menggunakan batas bawah dan atas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sum (a_i + b_i) = sum a_i + sum b_i = Theta(max(orde sum a_i, orde sum b_i)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) pecah sigma menjadi beberapa bagian sederhana, (2) cari Theta tiap bagian, (3) ambil bagian yang paling dominan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> sum_{i=1}^{n} (i + 1/i) = Theta(n^2) + Theta(log n) = Theta(n^2).<br><strong>Latihan:</strong> Tentukan orde Theta dari sum_{i=1}^{n} (2^i + i^3). <strong>Kunci:</strong> Theta(2^n) + Theta(n^4) = Theta(2^n).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas bawah i=1 dan atas i=n.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke perkalian dan faktorial Bab 8. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan orde menjadi O(n^2 log n) alih-alih mengambil maksimum O(n^2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Notasi besar-O pada perkalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan notasi O-besar pada hasil perkalian dua fungsi, perkalian berulang, faktorial n!, dan koefisien binomial sederhana.</p>
  <details>
  <summary><h3>A. Perkalian dua kelas fungsi berbeda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ketat hasil kali antara fungsi logaritma, pangkat, dan eksponensial.</p>
  <h4>Poin bahasan</h4><ul><li>Jika f=Theta(g) dan h=Theta(p), maka f*h = Theta(g*p).</li><li>Menulis bentuk perkalian paling rapi tanpa tanda kali ganda.</li><li>Perbandingan n log n vs n^2 vs n 2^n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perkalian menjaga kesetaraan asimptotik: Theta(g(n)) * Theta(p(n)) = Theta(g(n) p(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) sederhanakan tiap faktor secara terpisah, (2) kalikan bentuk kanoniknya, (3) gabungkan faktor sejenis (misal n^a * n^b = n^{a+b}).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (3n + 1)(2 log_2 n + 5) = Theta(n) * Theta(log n) = Theta(n log n).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n^2 + 3n)(4^n + n^5). <strong>Kunci:</strong> Theta(n^2 * 4^n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perkalian matriks atau algoritma Strassen.</p>
  <h4>Keterkaitan</h4><p>Memperdalam aturan perkalian Bab 4C untuk fungsi campuran. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira bahwa pada (n^2)(2^n), suku 2^n menelan n^2; itu hanya berlaku pada penjumlahan, bukan perkalian!</p>
  </details>
  <details>
  <summary><h3>B. Menaksir fungsi faktorial n!</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atas sederhana n! = O(n^n) dan orde logaritma log(n!) = Theta(n log n).</p>
  <h4>Poin bahasan</h4><ul><li>Batas atas langsung: n! = 1*2*...*n &lt;= n*n*...*n = n^n.</li><li>Batas bawah: n! &gt;= (n/2)^{n/2}.</li><li>Konsekuensi logaritma: log_2(n!) = Theta(n log n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>(n/2)^{n/2} &lt;= n! &lt;= n^n. Mengambil logaritma kedua ruas memberi (n/2) log(n/2) &lt;= log(n!) &lt;= n log n, jadi log(n!) = Theta(n log n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) untuk batas atas ganti seluruh faktor dengan n, (2) untuk logaritma ubah perkalian menjadi penjumlahan sigma log i, (3) simpulkan Theta(n log n).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Buktikan log_2(n!) = O(n log n): log_2(n!) = sum_{i=1}^{n} log_2(i) &lt;= n log_2(n).<br><strong>Latihan:</strong> Apakah n! = O(n^n) bernilai ketat (Theta)? <strong>Kunci:</strong> Tidak; rasio n!/n^n -&gt; 0 saat n -&gt; infinity.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan presisi tinggi Stirling hanya dikutip sebagai konteks.</p>
  <h4>Keterkaitan</h4><p>Sangat penting untuk menganalisis batas bawah perbandingan dan ruang permutasi. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan log(n!) = Theta(n log n) berarti n! = Theta(n^n); logaritma tidak menjaga kesetaraan eksponen seperti itu.</p>
  </details>
  <details>
  <summary><h3>C. Perkalian berulang dan koefisien binomial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde asimptotik koefisien binomial C(n, k) untuk k tetap.</p>
  <h4>Poin bahasan</h4><ul><li>C(n, 2) = n(n-1)/2 = Theta(n^2).</li><li>C(n, 3) = n(n-1)(n-2)/6 = Theta(n^3).</li><li>Pola umum C(n, k) = Theta(n^k) untuk k konstan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat k &gt;= 0 tetap berlaku C(n, k) = n(n-1)...(n-k+1) / k! = Theta(n^k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis k faktor perkalian di pembilang, (2) karena k konstan, k! adalah konstanta yang diserap, (3) hasilkan Theta(n^k).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Banyak pasangan dua simpul dalam graf lengkap n simpul adalah C(n, 2) = n(n-1)/2 = Theta(n^2).<br><strong>Latihan:</strong> Tentukan orde Theta dari C(n, 4) untuk n besar. <strong>Kunci:</strong> Theta(n^4).</p>
  <h4>Batas Cakupan</h4><p>Kasus k = n/2 (binomial tengah C(n, n/2) = Theta(2^n / sqrt(n))) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kombinatorika dengan notasi asimptotik. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap C(n, 2) tumbuh eksponensial karena menggunakan rumus faktorial n!/(2!(n-2)!).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh faktor logaritmik berulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pertumbuhan (log n)^k dengan n dan n log n pada perkalian fungsi.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat: n (log n)^2 tumbuh lebih lambat dari n^{1+epsilon} untuk epsilon &gt; 0 apa pun.</li><li>Perbandingan n (log n)^2 terhadap n^2.</li><li>Menjaga urutan pangkat logaritma saat mengalikan dua suku log.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>(log n)^a * (log n)^b = (log n)^{a+b}, bukan log(n^{a+b}) (yang setara (a+b) log n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bedakan (log n)^2 dari log(n^2) = 2 log n, (2) kalikan faktor polinomial dan logaritmik secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (n log n) * (log n) = n (log n)^2, sedangkan n log(n^2) = 2n log n = Theta(n log n).<br><strong>Latihan:</strong> Mana tumbuh lebih cepat: n (log_2 n)^3 atau n^{1,1}? <strong>Kunci:</strong> n^{1,1}, karena n^{0,1} selalu mengalahkan (log_2 n)^3 untuk n cukup besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi iterated logarithm log* n.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan aljabar logaritma yang sering muncul saat menganalisis algoritma rekursif (Bab 16). <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis (log n) * (log n) = 2 log n atau menyamakan (log n)^2 dengan log(n^2).</p>
  </details>
  <details>
  <summary><h3>E. Latihan perkalian fungsi gabungan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan hasil kali tiga faktor campuran menjadi satu notasi Theta kanonik.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi tiap faktor sebelum mengalikan.</li><li>Penerapan sifat logaritma dan eksponen secara disiplin.</li><li>Uji kewajaran hasil dengan membandingkan derajat total.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gabungkan pangkat n, pangkat log n, dan basis eksponen a^n ke dalam satu suku kanonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) sederhanakan setiap tanda kurung, (2) jumlahkan eksponen basis sama, (3) pastikan tidak ada konstanta tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> (2n + 3) * (log_2(n^4)) * C(n, 2) = Theta(n) * Theta(log n) * Theta(n^2) = Theta(n^3 log n).<br><strong>Latihan:</strong> Sederhanakan (n + log n) * (2^{n+1} + n^3). <strong>Kunci:</strong> Theta(n) * Theta(2^n) = Theta(n * 2^n).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis perulangan komputer nyata (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan manipulasi Bab 6-8 sebelum masuk ke algoritma sederhana Bab 9. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku log_2(n^4) dengan mengira hanya log_2(n) saja, lalu salah menulis n^2 alih-alih n^3 log n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Notasi besar-O pada algoritme sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan notasi besar-O secara konseptual dengan perhitungan banyak langkah dasar pada prosedur sederhana seperti pencarian linear, pencarian biner, dan perulangan bersarang.</p>
  <details>
  <summary><h3>A. Pencarian linear dan perulangan tunggal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak langkah perbandingan maksimum pada penelusuran satu arah sebanyak n elemen.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus terburuk: memeriksa seluruh n elemen satu per satu.</li><li>Model penghitungan operasi konstan O(1) di dalam badan perulangan.</li><li>Total waktu: n * O(1) = O(n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perulangan tunggal dari i = 1 sampai n dengan badan O(1) menjalankan T(n) = c_1 n + c_0 = Theta(n) langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung berapa kali perulangan berjalan pada kasus terburuk, (2) hitung biaya satu iterasi, (3) kalikan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mencari nilai terbesar dari daftar n bilangan memerlukan tepat n-1 perbandingan = Theta(n).<br><strong>Latihan:</strong> Jika satu iterasi memeriksa 3 syarat konstan, apa orde total untuk n elemen? <strong>Kunci:</strong> 3n = Theta(n).</p>
  <h4>Batas Cakupan</h4><p>Batas analisis dibatasi pada model hitung langkah konseptual, bukan optimasi bahasa pemrograman atau memori cache (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Memberi konteks terapan bagi notasi linear Bab 5A. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyangka jika ada 5 baris kode konstan di dalam satu perulangan n kali, kompleksitasnya berubah menjadi O(n^5).</p>
  </details>
  <details>
  <summary><h3>B. Pencarian biner (membelah dua)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa prosedur yang membelah ruang pencarian menjadi setengah di setiap langkah memiliki orde O(log n).</p>
  <h4>Poin bahasan</h4><ul><li>Ukuran masalah mengecil: n, n/2, n/4, ..., 1.</li><li>Jumlah langkah k memenuhi n / 2^k = 1 -&gt; k = log_2(n).</li><li>Perbandingan efisiensi dengan pencarian linear untuk n = 1.000.000.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T(n) = T(n/2) + O(1) menghasilkan jumlah iterasi maksimum floor(log_2 n) + 1 = Theta(log n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) catat syarat data harus terurut, (2) bagi ukuran ruang cari dengan 2 di setiap langkah, (3) hitung berapa pembagian sampai tersisa 1 elemen.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mencari 1 nama di daftar terurut 1.024 nama membutuhkan paling banyak 10-11 perbandingan (pencarian linear butuh hingga 1.024).<br><strong>Latihan:</strong> Paling banyak berapa pembelahan dua untuk daftar 1.000.000 elemen? <strong>Kunci:</strong> ceil(log_2(1.000.000)) = 20 langkah (2^{20} = 1.048.576).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung kasus terburuk tanpa implementasi kode nyata.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan makna praktis fungsi logaritmik Bab 1E dan 5A. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira pencarian biner tetap bisa diterapkan pada daftar acak yang belum diurutkan.</p>
  </details>
  <details>
  <summary><h3>C. Perulangan bersarang segi empat dan segitiga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jumlah langkah pada dua perulangan bersarang berukuran penuh (n x n) dan segitiga (sum_{i=1}^{n} i).</p>
  <h4>Poin bahasan</h4><ul><li>Perulangan penuh: n * n = Theta(n^2).</li><li>Perulangan segitiga (j berjalan dari i+1 ke n): n(n-1)/2 = Theta(n^2).</li><li>Mengapa faktor 1/2 tidak menurunkan orde kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sum_{i=1}^{n} sum_{j=1}^{n} 1 = n^2 = Theta(n^2), dan sum_{i=1}^{n} sum_{j=i+1}^{n} 1 = n(n-1)/2 = Theta(n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) nyatakan banyak iterasi sebagai sigma ganda, (2) evaluasi sigma dalam lalu sigma luar, (3) sederhanakan ke notasi Theta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Memeriksa semua pasangan unik dari n siswa untuk melihat tanggal lahir sama membutuhkan C(n, 2) = n(n-1)/2 = Theta(n^2) perbandingan.<br><strong>Latihan:</strong> Berapa orde total untuk tiga perulangan bersarang masing-masing dari 1 sampai n? <strong>Kunci:</strong> n * n * n = Theta(n^3).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan batas perulangan tidak melompat dengan kelipatan kali dua.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan deret aritmatika Bab 7B dengan penghitungan langkah. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira perulangan segitiga (j mulai dari i) memiliki kompleksitas O(n log n) alih-alih O(n^2).</p>
  </details>
  <details>
  <summary><h3>D. Perulangan berurutan vs bersarang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan dua perulangan dijumlahkan (berurutan) dan kapan dikalikan (bersarang).</p>
  <h4>Poin bahasan</h4><ul><li>Berurutan: jalankan O(f) lalu O(g) -&gt; O(max(f, g)).</li><li>Bersarang: di dalam tiap iterasi O(f) jalankan O(g) -&gt; O(f * g).</li><li>Contoh gabungan perulangan O(n) diikuti perulangan ganda O(n^2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Berurutan: T = T1 + T2 = O(max(T1, T2)). Bersarang: T = T1 * T2 = O(f * g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) gambar struktur blok secara garis besar, (2) gabungkan blok paralel dengan max, (3) gabungkan blok di dalam blok dengan kali.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mencari elemen minimum O(n) lalu memeriksa semua pasangan O(n^2) menghasilkan O(max(n, n^2)) = O(n^2). Sedangkan perulangan luar O(n) berisi pencarian biner O(log n) menghasilkan O(n log n).<br><strong>Latihan:</strong> Apa orde total dari perulangan luar yang menggandakan i (O(log n)) berisi perulangan dalam dari 1 sampai n (O(n))? <strong>Kunci:</strong> O(n log n).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pola kontrol dasar tanpa rekursi (dibahas di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan penjumlahan dan perkalian Bab 4C pada struktur langkah nyata. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan waktu dua prosedur yang sebenarnya dijalankan secara berurutan satu demi satu.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur efisiensi relatif dua prosedur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan waktu tumbuh dua rancangan prosedur untuk masalah yang sama saat n diperbesar 10 kali.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan n sebesar 10x menaikkan linear 10x, kuadrat 100x, dan kubik 1.000x.</li><li>Mengapa perubahan kecil dari O(n^2) ke O(n log n) berdampak masif di skala besar.</li><li>Penentuan batas ukuran n agar prosedur cepat mulai unggul.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio pertumbuhan untuk penskalaan 10x: linear 10, kuadrat 100, kubik 1.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung rasio T(10n)/T(n), (2) bandingkan hasil dua rancangan prosedur, (3) simpulkan dampak pada beban kerja nyata.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika prosedur A (O(n^2)) butuh 1 detik untuk n=1.000, maka untuk n=100.000 (100x lebih besar) ia butuh sekitar 100^2 = 10.000 detik (~2,8 jam).<br><strong>Latihan:</strong> Jika prosedur B (O(n^3)) butuh 2 detik untuk n=100, taksir waktunya untuk n=1.000. <strong>Kunci:</strong> 2 * (10)^3 = 2.000 detik (~33 menit).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan faktor overhead memori atau perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi numerik bagi tabel laju tumbuh Bab 10. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap prosedur A yang butuh 1 detik pada n=1.000 hanya akan butuh 100 detik pada n=100.000.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel laju tumbuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tabel perbandingan numerik untuk sembilan kelas laju tumbuh utama pada berbagai ukuran n sehingga pembaca memiliki acuan nyata tentang skala pertumbuhan.</p>
  <details>
  <summary><h3>A. Tabel nilai numerik f(n)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel nilai numerik untuk 1, log_2 n, n, n log_2 n, n^2, n^3, 2^n, dan n! pada n = 10, 100, dan 1.000.</p>
  <h4>Poin bahasan</h4><ul><li>Pengisian kolom terurut dari kelas paling lambat ke paling cepat.</li><li>Pemakaian notasi ilmiah saat nilai melampaui satu miliar.</li><li>Perbandingan skala antarbaris dan antarkolom.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk n = 10: log_2(10)≈3,32; n log_2 n≈33,2; n^2=100; n^3=1.000; 2^{10}=1.024; 10!=3.628.800.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung nilai eksak untuk n=10, (2) gunakan sifat pangkat 10 untuk n=100 dan n=1.000, (3) tandai sel yang melampaui 10^{30} sebagai astronomis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n = 100: log_2(100)≈6,64; n log_2 n≈664; n^2=10.000; n^3=1.000.000; 2^{100}≈1,27 x 10^{30}.<br><strong>Latihan:</strong> Hitung nilai n log_2(n) untuk n = 1.024! <strong>Kunci:</strong> 1.024 x 10 = 10.240.</p>
  <h4>Batas Cakupan</h4><p>Nilai desimal dibulatkan hingga dua angka signifikan untuk keterbacaan tabel.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan urutan abstrak Bab 5 menjadi angka konkret. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara 10^6 (satu juta) dan 10^{30} saat membaca tabel pertumbuhan eksponensial.</p>
  </details>
  <details>
  <summary><h3>B. Tabel ukuran maksimum n dalam batas waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran masukan n terbesar yang masih selesai diproses dalam waktu 1 detik pada laju 10^6 operasi/detik.</p>
  <h4>Poin bahasan</h4><ul><li>Model asumsi: 1 detik = 10^6 operasi dasar.</li><li>Menyelesaikan f(n) &lt;= 10^6 untuk tiap kelas kompleksitas.</li><li>Membandingkan n_maks antara O(n^2), O(n^3), dan O(2^n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk batas B = 10^6 operasi: O(n) -&gt; n=10^6; O(n^2) -&gt; n=1.000; O(n^3) -&gt; n=100; O(2^n) -&gt; n=19 (karena 2^{19}=524.288 &lt;= 10^6 &lt; 2^{20}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis persamaan f(n) = B, (2) balik fungsi (akar kuadrat, akar kubik, atau log_2), (3) bulatkan ke bawah ke bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk O(n!), 9! = 362.880 &lt;= 10^6 dan 10! = 3.628.800 &gt; 10^6, sehingga n_maks = 9.<br><strong>Latihan:</strong> Jika batas naik menjadi 10^8 operasi, berapa n_maks untuk O(n^2) dan O(2^n)? <strong>Kunci:</strong> O(n^2): 10.000; O(2^n): floor(log_2(10^8)) = 26.</p>
  <h4>Batas Cakupan</h4><p>Model teoretis tanpa memperhitungkan konstanta implementasi atau paralelisme CPU.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi asimptotik dengan batas kelayakan komputasi nyata. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke atas nilai n_maks pada O(2^n) sehingga melebihi batas operasi yang tersedia.</p>
  </details>
  <details>
  <summary><h3>C. Tabel efek percepatan perangkat keras 100x</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan seberapa besar n_maks meningkat apabila komputer dibuat 100 kali lebih cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Pada O(n): n_maks naik 100x.</li><li>Pada O(n^2): n_maks naik 10x.</li><li>Pada O(2^n): n_maks hanya bertambah +6 atau +7 (log_2(100) ≈ 6,64)!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika batas waktu naik dari B menjadi 100B, solusi 2^{n'} = 100 * 2^n memberi n' = n + log_2(100) ≈ n + 6,64.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) substitusi B -&gt; 100B ke rumus n_maks tiap kelas, (2) bandingkan pertambahan absolut dan rasio peningkatan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada O(n^2), n_maks naik dari 1.000 menjadi 10.000 (10x). Pada O(2^n), n_maks hanya naik dari 19 menjadi 26 (+7 elemen saja).<br><strong>Latihan:</strong> Berapa pertambahan n_maks untuk O(3^n) bila komputer 81x lebih cepat? <strong>Kunci:</strong> log_3(81) = 4 elemen saja.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas fundamental algoritma eksponensial terhadap kemajuan perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen kunci mengapa perbaikan orde algoritma jauh lebih ampuh daripada sekadar mempercepat mesin. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira komputer 100x lebih cepat selalu sanggup menyelesaikan masalah berukuran 100x lebih besar pada semua kelas algoritma.</p>
  </details>
  <details>
  <summary><h3>D. Membaca tabel dalam skala logaritmik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai log_10(f(n)) untuk membandingkan fungsi raksasa secara ringkas di satu halaman.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat: log_10(10^k) = k (menunjukkan jumlah digit angka).</li><li>Transformasi n^d -&gt; d log_10(n) dan a^n -&gt; n log_10(a).</li><li>Mengenali kemiringan linear vs eksponensial pada skala log.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk f(n) = 2^n, log_10(2^n) = n log_10(2) ≈ 0,301 n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ambil log_10 setiap angka besar, (2) bulatkan ke bilangan bulat terdekat untuk memperkirakan banyaknya digit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n=1.000: 2^{1000} memiliki log_10 ≈ 301 (sekitar 302 digit angka). Bandingkan dengan 1000^3 = 10^9 (hanya 10 digit).<br><strong>Latihan:</strong> Perkirakan banyaknya digit 2^{200}! <strong>Kunci:</strong> floor(200 * 0,301) + 1 = 61 digit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas plot log-log grafis lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembacaan angka ekstrem pada Bab 10A dan Bab 15. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira selisih 1 pada skala log_10 berarti selisih 1 unit, padahal berarti selisih faktor 10 kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpulkan pilihan kelas dari tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan ringkas dari tabel laju tumbuh untuk memilih kelas fungsi yang memenuhi batas operasi.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi batas waktu maksimum dan ukuran data sasaran.</li><li>Mencoret seluruh kelas yang melebihi anggaran langkah.</li><li>Memilih kelas yang masih menyisakan ruang aman pertumbuhan data.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelas g(n) layak bila n_maks(g) &gt;= n_target dengan cadangan margin pertumbuhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan n_target, (2) baca kolom n_maks pada tabel Bab 10B, (3) rekomendasikan kelas paling sederhana yang memenuhi n_target.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk n_target = 50.000 dan batas 10^6 langkah, O(n^2) gagal (n_maks=1.000), sedangkan O(n log n) dan O(n) layak.<br><strong>Latihan:</strong> Apakah O(n log_2 n) layak untuk n_target = 100.000 pada batas 10^6 langkah? <strong>Kunci:</strong> 100.000 * log_2(100.000) ≈ 1,66 x 10^6 &gt; 10^6 (melebihi sedikit; butuh sekitar 1,7 detik).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan kriteria jumlah langkah teoretis tanpa profil memori.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alur pengambilan keputusan untuk kajian kasus Bab 18. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memilih O(n^2) tanpa memeriksa apakah ukuran data di masa depan akan melampaui 1.000.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum notasi asimptotik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kesalahan paling sering dalam memanipulasi dan menafsirkan notasi O, Omega, dan Theta lengkap dengan contoh penyanggahnya.</p>
  <details>
  <summary><h3>A. Menganggap notasi O sebagai kesamaan simetris</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki kesalahpahaman bahwa f(n) = O(g(n)) berarti hal yang sama dengan g(n) = O(f(n)).</p>
  <h4>Poin bahasan</h4><ul><li>Sifat satu arah keanggotaan himpunan: f(n) in O(g(n)).</li><li>Contoh penyanggah langsung n = O(n^2) vs n^2 != O(n).</li><li>Penulisan yang lebih akurat memakai kata “adalah” atau simbol “in”.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f = O(g) hanya setara dengan g = Omega(f), bukan g = O(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) uji apakah g tumbuh lebih cepat dari f, (2) jika ya, nyatakan O(g) tidak bisa dibalik menjadi O(f), (3) gunakan Theta jika kesetaraan dua arah memang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Benar: 5n + 3 = O(n^2). Salah: O(n^2) = 5n + 3. Karena 5n+3 berada dalam himpunan O(n^2), tetapi O(n^2) memuat fungsi seperti n^2 yang bukan O(n).<br><strong>Latihan:</strong> Tentukan apakah 2^n = O(n!) dapat dibalik menjadi n! = O(2^n). <strong>Kunci:</strong> Salah; n! tumbuh lebih cepat dari 2^n.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan simbolik aljabar.</p>
  <h4>Keterkaitan</h4><p>Mengklarifikasi catatan simetri Bab 2A dan 3D. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan tanda “=” pada O-besar sebagai tanda sama dengan aljabar biasa yang boleh dibalik kiri-kanannya.</p>
  </details>
  <details>
  <summary><h3>B. Mempertahankan konstanta atau suku minor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi penulisan tidak baku seperti O(2n^2 + 5n) atau Theta(3n log n).</p>
  <h4>Poin bahasan</h4><ul><li>Penghilangan konstanta pengali positif dan suku minor dalam hasil akhir.</li><li>Pengecualian untuk konstanta di dalam eksponen (2^{2n} != O(2^n)).</li><li>Penerapan pada polinomial dan logaritma.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku: tulis O(n^2), bukan O(2n^2 + 5n); tulis O(n log n), bukan O(3n log_2 n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perapian: (1) cek setiap jawaban akhir O/Omega/Theta, (2) coret konstanta pengali terdepan, (3) coret suku minor berorde lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Perbaiki O(4n^2 + 100n + 50) menjadi O(n^2). Perbaiki Theta(1/2 n^2 - n/2) menjadi Theta(n^2).<br><strong>Latihan:</strong> Perbaiki penulisan O(7 * 3^{n+1} + n^5). <strong>Kunci:</strong> O(3^n).</p>
  <h4>Batas Cakupan</h4><p>Penulisan konstanta eksplisit hanya dipertahankan saat masih dalam tahap penurunan saksi (C, k).</p>
  <h4>Keterkaitan</h4><p>Menegakkan konsistensi Bab 4A-4B. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Membuang angka 2 di dalam eksponen O(2^{2n}) sehingga salah menjadi O(2^n).</p>
  </details>
  <details>
  <summary><h3>C. Mencampur kasus terburuk dan batas atas O</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara “kasus terburuk / kasus terbaik” (sifat input) dengan “O / Omega / Theta” (sifat batas fungsi).</p>
  <h4>Poin bahasan</h4><ul><li>Kasus terburuk bisa memiliki batas atas O, batas bawah Omega, maupun batas ketat Theta.</li><li>Kasus terbaik juga bisa dinyatakan dengan O, Omega, atau Theta.</li><li>Hindari kalimat keliru “O berarti kasus terburuk dan Omega berarti kasus terbaik”.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Input (terbaik / rata-rata / terburuk) dan arah batas (O / Omega / Theta) adalah dua sumbu klasifikasi yang independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perumusan: (1) sebutkan dulu kasus input yang dianalisis, (2) baru tulis notasi batas (O, Omega, atau Theta) untuk fungsi waktu kasus tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pencarian linear memiliki kasus terburuk Theta(n) (artinya juga O(n) dan Omega(n)) serta kasus terbaik Theta(1).<br><strong>Latihan:</strong> Mengapa kalimat “O(n) berarti selalu kasus terburuk” tidak tepat? <strong>Kunci:</strong> Karena kita juga boleh menulis bahwa kasus terbaik pencarian linear adalah O(1) atau O(n).</p>
  <h4>Batas Cakupan</h4><p>Hanya membedakan terminologi konseptual.</p>
  <h4>Keterkaitan</h4><p>Meluruskan miskonsepsi paling luas pada analisis kompleksitas dasar. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengajarkan bahwa O = worst case, Omega = best case, Theta = average case; ini secara matematis salah.</p>
  </details>
  <details>
  <summary><h3>D. Salah menyederhanakan penjumlahan n suku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkoreksi kesalahan klasik ketika menerapkan aturan O(f) + O(f) = O(f) secara berulang sebanyak n kali.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan O(f) + O(f) = O(f) hanya sah untuk jumlah suku tetap (konstan).</li><li>Untuk n suku berturut-turut, sum_{i=1}^{n} O(1) = O(n), bukan O(1).</li><li>Menggunakan bukti induksi atau sigma eksak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sum_{i=1}^{n} c_i &lt;= C n = O(n), bukan O(1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) hitung apakah banyak suku bergantung pada n, (2) jika bergantung pada n, gunakan teknik sigma Bab 7 alih-alih aturan penjumlahan dua suku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sum_{i=1}^{n} i, setiap suku memang O(n), tetapi karena ada n suku maka hasilnya Theta(n^2), bukan O(n).<br><strong>Latihan:</strong> Apa kesalahan argumen “0+1+2+...+n masing-masing O(n) maka totalnya O(n)”? <strong>Kunci:</strong> Menyerap n buah konstanta terpisah berarti faktor C berubah menjadi fungsi n, melanggar syarat C harus konstan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemisahan konstanta tetap dari variabel n.</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari kesalahan halus saat menganalisis rekursi dan sigma. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembuktian induksi palsu untuk “membuktikan” jumlah n suku O(1) bernilai O(1).</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan perbedaan log(n^2) vs (log n)^2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki kesalahan aljabar logaritma yang kerap muncul saat menyederhanakan kelas O.</p>
  <h4>Poin bahasan</h4><ul><li>log(n^2) = 2 log n = Theta(log n).</li><li>(log n)^2 = (log n)(log n) = Theta((log n)^2), tumbuh jauh lebih cepat dari log n.</li><li>Penggunaan tanda kurung yang jelas agar tidak ambigu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>log(n^k) = k log n = Theta(log n) untuk k tetap, sedangkan (log n)^k tidak dapat disederhanakan menjadi O(log n) untuk k &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) uji pada n=1.024 (log_2 n = 10): log_2(n^2)=20, (log_2 n)^2=100; (2) perhatikan bahwa rasionya membesar tanpa batas saat n-&gt;inf.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan f(n) = log_2(n^5) = 5 log_2(n) = Theta(log n) dengan g(n) = (log_2 n)^5 = Theta((log n)^5).<br><strong>Latihan:</strong> Sederhanakan O(n log_2(n^3) + n (log_2 n)^2). <strong>Kunci:</strong> O(n (log n)^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas logaritma basis tetap &gt; 1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringatan aljabar Bab 8D. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menulis log^2 n tanpa tahu apakah maksudnya (log n)^2 atau log(log n); selalu gunakan tanda kurung tegas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan menentukan orde</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan terstruktur menentukan kelas O, Omega, dan Theta dari berbagai bentuk fungsi aljabar, logaritma, penjumlahan sigma, dan perkalian.</p>
  <details>
  <summary><h3>A. Soal polinomial dan pecahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde Theta dan satu pasang saksi (C, k) untuk fungsi polinomial serta rasional.</p>
  <h4>Poin bahasan</h4><ul><li>Penentuan derajat tertinggi pembilang dan penyebut.</li><li>Pembuktian saksi eksplisit untuk dua fungsi.</li><li>Verifikasi menggunakan substitusi angka uji.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan teorema polinomial Bab 6A dan aturan hasil bagi Bab 6D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) cari derajat dominan, (2) tulis saksi C dan k, (3) uji dua titik n &gt; k.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(n) = (3n^4 + 2n^2) / (n + 1). Derajat pembilang 4, penyebut 1 -&gt; Theta(n^3).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n^3 + 4n)(2n + 5) / (n^2 + 1). <strong>Kunci:</strong> (n^4) / (n^2) = Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fungsi rasional satu variabel.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang Bab 6 secara langsung. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan konstanta sisa 3 atau 2 di dalam hasil Theta akhir.</p>
  </details>
  <details>
  <summary><h3>B. Soal fungsi logaritmik dan akar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde Theta bagi ekspresi yang memuat log_2(n), ln(n), sqrt(n), dan pangkat pecahan.</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan sifat n^a mengalahkan (log n)^b untuk a &gt; 0.</li><li>Konversi akar: sqrt(n) = n^{1/2}, akar kubik = n^{1/3}.</li><li>Penyerapan basis logaritma yang berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>log(n^k) = Theta(log n) dan n^a log^b n = o(n^c) untuk setiap c &gt; a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) ubah semua akar menjadi pangkat pecahan, (2) sederhanakan log(n^k), (3) ambil suku dominan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(n) = n^{0,5} + log_2(n^4) + 100. Karena n^{0,5} mendominasi log_2(n) dan konstanta, hasilnya Theta(sqrt(n)).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n^{1,5} log n + n^2) / sqrt(n). <strong>Kunci:</strong> Pembilang dominan n^2, dibagi n^{0,5} menghasilkan Theta(n^{1,5}).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi logaritma berulang log(log n).</p>
  <h4>Keterkaitan</h4><p>Melatih ulang Bab 4D dan Bab 5A-5B. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi n^{1,5} dengan sqrt(n) sebagai n^3 alih-alih n^1.</p>
  </details>
  <details>
  <summary><h3>C. Soal penjumlahan sigma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde Theta bagi empat variasi sigma aritmatika, geometri, dan harmonik.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi pola deret di dalam tanda sigma.</li><li>Pemilihan rumus tertutup atau batas atas-bawah cepat.</li><li>Penyerapan konstanta pengali hasil sigma.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan acuan Bab 7: sum i^k = Theta(n^{k+1}), sum r^i = Theta(r^n) (r&gt;1), sum 1/i = Theta(log n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) kenali pola i, (2) terapkan rumus tertutup, (3) sederhanakan ke Theta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> sum_{i=1}^{n} (i^2 + 3i) = Theta(n^3) + Theta(n^2) = Theta(n^3).<br><strong>Latihan:</strong> Tentukan orde Theta dari sum_{i=1}^{n} (2^i + 5/i). <strong>Kunci:</strong> Theta(2^n).</p>
  <h4>Batas Cakupan</h4><p>Batas indeks bawah selalu 1 atau 0 dan atas n.</p>
  <h4>Keterkaitan</h4><p>Mengkonsolidasikan seluruh teknik Bab 7. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pada sum_{i=1}^{n} 1/i, hasilnya Theta(log n) bukan Theta(1).</p>
  </details>
  <details>
  <summary><h3>D. Soal eksponensial dan faktorial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan ekspresi yang menggabungkan eksponen, konstanta pergeseran indeks, dan faktorial.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan a^{n+c} = a^c * a^n = Theta(a^n).</li><li>Pengenalan a^{2n} = (a^2)^n.</li><li>Perbandingan suku dominan antara eksponensial dan faktorial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n! mendominasi b^n untuk setiap b &gt; 0, dan n^n mendominasi n!.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ubah semua pangkat ke basis n tunggal, (2) buang konstanta pergeseran n+c, (3) pilih kelas tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(n) = 2^{n+5} + 3^n + 100 n^4. Karena 3^n mendominasi 2^n dan n^4, hasilnya Theta(3^n).<br><strong>Latihan:</strong> Tentukan orde Theta dari (n+1)! / n! + n^2. <strong>Kunci:</strong> (n+1) + n^2 = Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Gamma atau faktorial kontinu.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang Bab 4A dan Bab 5C-5D. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Mengira (n+1)! / n! tetap tumbuh faktorial padahal saling membatalkan menjadi n+1.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan uji nilai balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kembali jawaban latihan penentuan orde dengan menghitung rasio f(n)/g(n) pada dua nilai n besar.</p>
  <h4>Poin bahasan</h4><ul><li>Jika rasio mendekati konstanta positif stabil, klasifikasi Theta terkonfirmasi.</li><li>Jika rasio melonjak tajam, batas atas terlalu kecil.</li><li>Jika rasio merosot ke nol, batas atas terlalu longgar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji numerik cepat: bandingkan R(10) = f(10)/g(10) dan R(100) = f(100)/g(100).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) masukkan n=10 dan n=100 ke f(n)/g(n), (2) amati arah pergerakan rasio, (3) perbaiki orde bila rasio tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk f(n)=3n^2+5n dan dugaan g(n)=n^2: R(10)=3,5; R(100)=3,05 (stabil menuju 3 -&gt; benar!).<br><strong>Latihan:</strong> Jika R(10)=10 dan R(100)=100, apakah g(n) tepat? <strong>Kunci:</strong> Tidak; g(n) terlalu kecil (kurang faktor n).</p>
  <h4>Batas Cakupan</h4><p>Uji numerik melengkapi, bukan menggantikan, pembuktian formal.</p>
  <h4>Keterkaitan</h4><p>Menyediakan verifikasi mandiri sebelum masuk ke perbandingan dua laju Bab 13. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji numerik di n=10 sudah mutlak membuktikan sifat asimptotik untuk seluruh n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan membandingkan laju</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perbandingan langsung antara dua fungsi f dan g menggunakan tanda &lt;&lt; (lebih lambat), ~ / Theta (setara), atau &gt;&gt; (lebih cepat), serta penyusunan daftar panjang.</p>
  <details>
  <summary><h3>A. Pasangan fungsi mirip</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pasangan fungsi yang sering menjebak seperti 2^n vs 2^{n+1} dan n^{1/2} vs log^3 n.</p>
  <h4>Poin bahasan</h4><ul><li>Menyederhanakan dulu kedua fungsi sebelum membandingkan.</li><li>Memakai rasio f/g atau logaritma keduanya.</li><li>Membedakan setara Theta dari berbeda basis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f = Theta(g) bila 0 &lt; lim f/g &lt; infinity; f = o(g) bila lim f/g = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bentuk pecahan f(n)/g(n), (2) sederhanakan faktor bersama, (3) evaluasi limitnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 2^{n+1} / 2^n = 2 (konstan) -&gt; Theta. Sedangkan 2^{2n} / 2^n = 2^n -&gt; inf -&gt; 2^{2n} lebih cepat.<br><strong>Latihan:</strong> Bandingkan ln(n) dan log_2(n)! <strong>Kunci:</strong> Setara Theta karena rasio keduanya adalah konstanta ln(2) ≈ 0,693.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi monoton positif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan Bab 4 dan 5 pada kasus menjebak. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 2^{n+1} tumbuh jauh lebih cepat dari 2^n.</p>
  </details>
  <details>
  <summary><h3>B. Pasangan dengan logaritma kedua ruas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan transformasi log_2 untuk membandingkan dua fungsi berpangkat variabel seperti 2^{sqrt(n)} vs n^10.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan aman: bila f, g &gt;= 1 dan log f - log g -&gt; +infinity, maka f mendominasi g.</li><li>Penerapan pada fungsi berakar di dalam eksponen.</li><li>Peringatan bahwa log f = Theta(log g) belum tentu berarti f = Theta(g).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk membandingkan f(n) = 2^{sqrt(n)} dan g(n) = n^{10}, hitung log_2 f = sqrt(n) dan log_2 g = 10 log_2 n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) ambil log_2 kedua fungsi, (2) bandingkan selisih log_2 f - log_2 g, (3) tarik kesimpulan arah dominasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> sqrt(n) - 10 log_2 n -&gt; +infinity, jadi 2^{sqrt(n)} tumbuh jauh lebih cepat daripada n^{10}.<br><strong>Latihan:</strong> Bandingkan (log_2 n)^{log_2 n} dan n^2 menggunakan log_2! <strong>Kunci:</strong> log_2 kiri = (log_2 n)(log_2 log_2 n), kanan = 2 log_2 n. Karena log_2 log_2 n -&gt; inf, fungsi kiri lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan dominasi o-kecil, bukan membuktikan Theta.</p>
  <h4>Keterkaitan</h4><p>Teknik ampuh untuk membandingkan ekspresi pangkat-eksponen rumit. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 2^n dan 3^n setara karena log keduanya (n dan 1,585n) sama-sama Theta(n).</p>
  </details>
  <details>
  <summary><h3>C. Mengurutkan delapan fungsi campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun delapan fungsi dari berbagai kelas dalam satu rantai urutan tumbuh yang benar.</p>
  <h4>Poin bahasan</h4><ul><li>Pengelompokan awal berdasarkan kelas: konstanta, log, akar, linear, polinom, eksponensial, faktorial.</li><li>Pengecekan berpasangan pada tiap fungsi berdekatan.</li><li>Penulisan ulang dalam bentuk kanonik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan sifat transitivitas: jika a &lt; b dan b &lt; c maka a &lt; c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) klasifikasikan ke-8 fungsi ke 4 kelompok besar, (2) urutkan internal tiap kelompok, (3) cek perbatasan antar-kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Urutkan: 100, log n, sqrt(n), n, n log n, n^2, 2^n, n!.<br><strong>Latihan:</strong> Tempatkan 2^{2n} dan n^{3} pada urutan di atas! <strong>Kunci:</strong> n^2 &lt; n^3 &lt; 2^n &lt; 2^{2n} (=4^n) &lt; n!.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan fungsi Ackermann atau menara pangkat.</p>
  <h4>Keterkaitan</h4><p>Memperluas latihan Bab 5E. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan n^3 di atas 2^n karena melihat angka 3 lebih besar dari 2.</p>
  </details>
  <details>
  <summary><h3>D. Menemukan kelas yang sama (partisi Theta)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan sekumpulan fungsi menjadi beberapa kelas ekuivalensi Theta.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi-fungsi yang hanya berbeda konstanta atau suku minor digabung dalam satu kelompok.</li><li>Menuliskan satu wakil paling sederhana untuk tiap kelas.</li><li>Memastikan tidak ada dua kelompok berbeda yang sebenarnya setara.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi f dan g masuk kelas yang sama jika dan hanya jika f = Theta(g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) sederhanakan setiap fungsi ke bentuk kanonik, (2) kelompokkan yang bentuk kanoniknya identik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari {3n^2+1, 2^{log_2 n}, 5 log_10 n, n^2/2, 4 ln n, 7n}: kelas Theta(log n)={5 log_10 n, 4 ln n}, kelas Theta(n)={2^{log_2 n}, 7n}, kelas Theta(n^2)={3n^2+1, n^2/2}.<br><strong>Latihan:</strong> Masuk kelas mana fungsi sqrt(n^4 + 2n)? <strong>Kunci:</strong> Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan penyederhanaan standar Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melatih ketajaman mengenali identitas tersembunyi antar-ekspresi. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Gagal mengenali bahwa 2^{log_2 n} sebenarnya hanya n.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan silang perbandingan laju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan alasan singkat satu kalimat berbasis limit atau logaritma untuk tiap keputusan perbandingan.</p>
  <h4>Poin bahasan</h4><ul><li>Menuliskan bukti minimal pada setiap transisi urutan.</li><li>Memeriksa ulang kasus yang memiliki rasio osilasi atau konstanta besar.</li><li>Verifikasi akhir menggunakan substitusi nilai besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim f = o(g) didukung rasio f/g -&gt; 0 atau log f - log g -&gt; -infinity.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) periksa tiap pasangan bersebelahan pada jawaban urutan, (2) tulis alasan singkatnya, (3) pastikan tidak ada klaim tanpa dasar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mengapa (log_2 n)^2 = o(sqrt(n))? Karena dengan substitusi t = log_2 n, rasio menjadi t^2 / 2^{t/2} -&gt; 0 saat t -&gt; inf.<br><strong>Latihan:</strong> Berikan alasan singkat mengapa 2^{log_2 n} = o(n log_2 n). <strong>Kunci:</strong> 2^{log_2 n} = n, dan rasio n / (n log_2 n) = 1 / log_2 n -&gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Ringkas dan terfokus pada kejelasan argumen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketajaman analisis untuk soal cerita waktu proses Bab 14. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis alasan “terlihat lebih besar” tanpa rasio atau sifat pertumbuhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita waktu proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan notasi asimptotik pada soal cerita estimasi waktu komputasi, perbandingan dua metode perhitungan, dan penskalaan beban kerja.</p>
  <details>
  <summary><h3>A. Menaksir waktu saat n membesar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung taksiran waktu proses T(n2) dari data waktu T(n1) bila diketahui kelas kompleksitas metode.</p>
  <h4>Poin bahasan</h4><ul><li>Pola rasio: T(n2) ≈ T(n1) * (g(n2) / g(n1)).</li><li>Penerapan pada kelas linear, n log n, kuadrat, dan kubik.</li><li>Konversi detik ke menit, jam, atau hari agar bermakna.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan asumsi T(n) ≈ c * g(n), maka konstanta mesin c dieliminasi lewat T(n2) = T(n1) * [g(n2) / g(n1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan rumus kelas g(n), (2) hitung faktor rasio g(n2)/g(n1), (3) kalikan dengan T(n1) dan konversikan satuan waktu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Metode kuadrat butuh 4 detik untuk n=1.000. Untuk n=5.000 (naik 5x), waktunya ≈ 4 * 5^2 = 100 detik (1 menit 40 detik).<br><strong>Latihan:</strong> Jika metode kubik butuh 0,5 detik untuk n=100, berapa waktunya untuk n=400? <strong>Kunci:</strong> 0,5 * 4^3 = 32 detik.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan suku dominan sudah mengendalikan perilaku pada n1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rasio Bab 1D dalam konteks dunia nyata. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan waktu langsung dengan faktor kenaikan n padahal kelasnya kuadrat atau kubik.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan dua pilihan metode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pada ukuran data n berapa metode berorde lebih baik mulai mengalahkan metode sederhana berkonstanta kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Menyusun persamaan titik impas T_A(n) = T_B(n).</li><li>Menentukan rentang n tempat metode A lebih cepat vs metode B lebih cepat.</li><li>Keputusan praktis memilih metode sesuai ukuran data harian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik impas memenuhi T_A(n) = T_B(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis rumus waktu masing-masing metode, (2) cari n titik potong, (3) simpulkan metode unggul di bawah dan di atas titik potong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Metode A butuh 100n langkah, metode B butuh 2n^2 langkah. Titik potong: 100n = 2n^2 -&gt; n=50. Untuk n&lt;50 pilih B; untuk n&gt;50 pilih A.<br><strong>Latihan:</strong> Jika A butuh 50n log_2 n dan B butuh n^2, apakah A lebih cepat pada n=1.024? <strong>Kunci:</strong> A = 50 * 1.024 * 10 = 512.000; B = 1.048.576. Jadi A sudah dua kali lebih cepat!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbandingan dua model waktu deterministik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep titik silang Bab 1B ke keputusan praktis. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuang metode B (O(n^2)) padahal ukuran data yang diproses pengguna selalu di bawah 20.</p>
  </details>
  <details>
  <summary><h3>C. Dampak waktu pada metode eksponensial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan waktu drastis saat satu elemen baru ditambahkan pada prosedur O(2^n) atau O(n!).</p>
  <h4>Poin bahasan</h4><ul><li>O(2^n): menambah +1 pada n menggandakan waktu 2 kali lipat.</li><li>O(n!): menambah +1 pada n mengalikan waktu (n+1) kali lipat.</li><li>Pengertian ledakan kombinatorial dalam perencanaan sumber daya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk T(n) = c * 2^n berlaku T(n+k) = 2^k * T(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung selisih k = n2 - n1, (2) kalikan waktu awal dengan 2^k, (3) nyatakan dalam satuan jam/tahun bila angkanya besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Metode O(2^n) selesai dalam 1 detik untuk n=20. Untuk n=30 (tambah 10 elemen), waktunya ≈ 2^{10} = 1.024 detik (~17 menit).<br><strong>Latihan:</strong> Berapa lama waktu untuk n=40 pada kasus tersebut? <strong>Kunci:</strong> 2^{20} = 1.048.576 detik (~12,1 hari).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung proyeksi matematis tanpa teknik pemangkasan (pruning).</p>
  <h4>Keterkaitan</h4><p>Mempertegas jurang eksponensial Bab 5C dan 10C. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah n dari 20 ke 30 hanya menambah waktu 50% (dari 1 detik menjadi 1,5 detik).</p>
  </details>
  <details>
  <summary><h3>D. Memperkirakan n maksimum dengan batas tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjawab berapa banyak data yang masih sanggup diproses dalam waktu 1 jam apabila diketahui waktu untuk n1.</p>
  <h4>Poin bahasan</h4><ul><li>Menyamakan satuan batas waktu (misalnya 1 jam = 3.600 detik).</li><li>Menghitung faktor anggaran waktu R = B / T(n1).</li><li>Menggunakan invers fungsi g untuk mencari n2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk O(n^2): n2 = n1 * sqrt(B / T(n1)). Untuk O(n^3): n2 = n1 * (B / T(n1))^{1/3}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) konversi batas waktu ke detik, (2) bagi dengan T(n1), (3) ambil akar sesuai derajat kompleksitas lalu kalikan n1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Metode O(n^2) butuh 36 detik untuk n=1.000. Dalam batas 1 jam (3.600 detik), faktor anggaran = 100, sehingga n_maks = 1.000 * sqrt(100) = 10.000.<br><strong>Latihan:</strong> Jika metodenya O(n), berapa n_maks dalam 1 jam? <strong>Kunci:</strong> 1.000 * 100 = 100.000.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan proses tidak kehabisan memori sebelum batas waktu tercapai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan estimasi Bab 10B. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah 1 jam menjadi 3.600 detik sebelum membagi dengan waktu dalam detik.</p>
  </details>
  <details>
  <summary><h3>E. Menyimpulkan kelayakan operasional</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan singkat yang menggabungkan hasil perhitungan waktu, perbandingan metode, dan rekomendasi aksi.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan tegas apakah metode saat ini memenuhi target SLA waktu.</li><li>Saran pindah ke kelas fungsi lebih rendah bila data diproyeksikan tumbuh.</li><li>Pencantuman asumsi dan ukuran data batas aman.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan harus memuat: ukuran data sasaran, prediksi waktu, batas waktu, dan status (layak / tidak layak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan: (1) rangkum angka utama dalam 1 kalimat, (2) bandingkan dengan batas waktu, (3) beri satu rekomendasi jelas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan proyeksi data n=10.000 dan batas waktu 60 detik, metode O(n^2) yang butuh 100 detik dinyatakan tidak layak; beralihlah ke metode O(n log n) yang selesai di bawah 1 detik.<br><strong>Latihan:</strong> Apa rekomendasi jika data tetap n=50 dan metode O(n^2) hanya butuh 0,002 detik? <strong>Kunci:</strong> Pertahankan metode sederhana karena sudah sangat cepat dan jauh di bawah batas.</p>
  <h4>Batas Cakupan</h4><p>Terfokus pada penilaian waktu proses.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alur rekomendasi untuk kajian kasus Bab 18. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan angka mentah 100 detik tanpa menyatakan apakah itu melampaui batas waktu yang diminta soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir pertumbuhan data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan laju tumbuh asimptotik untuk memproyeksikan ukuran ruang penyimpanan, jumlah interaksi berpasangan, dan beban pertumbuhan data dari waktu ke waktu.</p>
  <details>
  <summary><h3>A. Pertumbuhan data linear vs kuadrat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban penyimpanan daftar transaksi (O(n)) dari beban matriks hubungan antar-pengguna (O(n^2)).</p>
  <h4>Poin bahasan</h4><ul><li>Penyimpanan n catatan: O(n).</li><li>Penyimpanan seluruh pasangan hubungan (n pengguna): C(n,2) = Theta(n^2).</li><li>Lonjakan kebutuhan ruang saat pengguna tumbuh 10x.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyak pasangan tak terarah antar n entitas adalah n(n-1)/2 = Theta(n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan apakah objek yang disimpan adalah entitas tunggal atau pasangan, (2) hitung rumus eksak untuk n sekarang dan n proyeksi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah platform dengan 1.000 pengguna menyimpan 1.000 profil (O(n)) tetapi hingga 499.500 potensi pasangan pertemanan (O(n^2)). Saat pengguna naik 10x ke 10.000, pasangan melonjak 100x menjadi hampir 50 juta.<br><strong>Latihan:</strong> Jika 1 profil butuh 1 KB dan 10.000 pengguna dicatat, berapa ruang untuk profil vs tabel seluruh pasangan (16 byte/pasangan)? <strong>Kunci:</strong> Profil ≈ 10 MB; pasangan ≈ 50 juta x 16 B ≈ 800 MB.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas struktur data graf jarang (adjacency list).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak praktis orde kuadrat pada kapasitas data. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan kapasitas tabel pasangan secara linear mengikuti pertumbuhan jumlah pengguna.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur efek pohon keputusan biner</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir pertumbuhan simpul pada struktur bercabang biner dengan kedalaman d (O(2^d)).</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah daun pada kedalaman d adalah 2^d.</li><li>Total seluruh simpul = 2^{d+1} - 1 = Theta(2^d).</li><li>Hubungan tinggi d terhadap total data n: d = Theta(log n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon biner penuh setinggi d memiliki 2^d daun dan 2^{d+1} - 1 total simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan kedalaman pohon d, (2) hitung 2^d untuk daun dan 2^{d+1}-1 untuk seluruh simpul.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menambah kedalaman pohon keputusan dari d=10 (1.024 daun) ke d=15 (32.768 daun) melipatgandakan data 32 kali lipat.<br><strong>Latihan:</strong> Berapa kedalaman minimum pohon biner agar memuat minimal 100.000 daun? <strong>Kunci:</strong> ceil(log_2(100.000)) = 17 (karena 2^{17} = 131.072).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat pertumbuhan jumlah simpul pohon penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan deret geometri Bab 7C ke pertumbuhan struktur data bercabang. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira tinggi pohon yang bertambah 5 level hanya menambah 50% simpul.</p>
  </details>
  <details>
  <summary><h3>C. Memproyeksikan kombinasi dan subset</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ledakan jumlah kemungkinan himpunan bagian (2^n) dan permutasi (n!) saat fitur atau objek bertambah.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah seluruh himpunan bagian dari n elemen: 2^n.</li><li>Jumlah seluruh susunan urutan dari n elemen: n!.</li><li>Kapan pendekatan pencacahan penuh menjadi mustahil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>|P(A)| = 2^{|A|} dan banyak permutasi = |A|!.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) kenali apakah masalah meminta subset (2^n) atau urutan (n!), (2) hitung nilainya untuk n proyeksi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 10 pilihan menu menghasilkan 2^{10} = 1.024 kombinasi. Menjadi 25 pilihan menu menghasilkan 33.554.432 kombinasi.<br><strong>Latihan:</strong> Berapa banyak urutan rute yang mungkin untuk mengunjungi 12 kota? <strong>Kunci:</strong> 12! = 479.001.600 urutan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik optimasi dinamis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kombinatorika dasar dengan kelas eksponensial dan faktorial Bab 5. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus subset (2^n) dengan rumus permutasi (n!) saat memproyeksikan skenario.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir kebutuhan tahunan dari pertumbuhan ganda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perilaku ukuran data yang berlipat ganda setiap periode tetap (misalnya setiap tahun).</p>
  <h4>Poin bahasan</h4><ul><li>Model pertumbuhan periodik: D(t) = D_0 * 2^{t/T}.</li><li>Kapan kapasitas hard disk penuh berdasarkan rasio kapasitas/data awal.</li><li>Perbandingan pertumbuhan linear (+k per tahun) vs eksponensial (x2 per tahun).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu hingga kapasitas M tercapai pada penggandaan tiap T tahun: t = T * log_2(M / D_0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi target M dengan ukuran awal D_0, (2) ambil log_2, (3) kalikan periode penggandaan T.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Data awal 1 TB berlipat ganda setiap 1 tahun. Kapasitas 64 TB akan penuh tepat dalam log_2(64) = 6 tahun.<br><strong>Latihan:</strong> Berapa lama lagi kapasitas penuh jika diperbesar menjadi 256 TB? <strong>Kunci:</strong> Hanya bertambah log_2(256/64) = 2 tahun (total 8 tahun).</p>
  <h4>Batas Cakupan</h4><p>Model sederhana tanpa kompresi data.</p>
  <h4>Keterkaitan</h4><p>Menerapkan logaritma Bab 1E untuk proyeksi pertumbuhan kapasitas. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar penyimpanan 4x lipat otomatis memperpanjang umur pemakaian 4x lipat pada pertumbuhan eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ringkasan proyeksi data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel proyeksi kapasitas untuk horizon 1, 3, dan 5 periode ke depan.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom: Periode, Jumlah Entitas n, Kebutuhan Linear, Kebutuhan Kuadrat.</li><li>Penandaan batas ambang kapasitas sistem.</li><li>Rekomendasi jadwal peningkatan infrastruktur.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan nilai proyeksi terhadap batas kapasitas B di setiap horizon waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung n untuk tiap horizon, (2) isi kolom linear dan kuadrat, (3) beri tanda jika melampaui B.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika n=100 (Batas 100.000 unit): n=200 (kuadrat=40.000, aman); n=400 (kuadrat=160.000, melampaui batas!).<br><strong>Latihan:</strong> Pada n berapa kebutuhan kuadrat tepat menyentuh batas 100.000? <strong>Kunci:</strong> sqrt(100.000) ≈ 316.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pelaporan proyeksi matematis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks sebelum menganalisis rekursi pada Bab 16. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan satuan byte/MB/GB di kepala kolom tabel proyeksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Notasi asimptotik pada rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan notasi besar-O dan Theta dari relasi rekurens sederhana menggunakan metode penjabaran berulang dan Teorema Master kasus dasar.</p>
  <details>
  <summary><h3>A. Rekurens pengurangan ukuran tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rekurens T(n) = T(n-1) + c dan T(n) = T(n-1) + n secara bertahap.</p>
  <h4>Poin bahasan</h4><ul><li>Penjabaran mundur hingga kondisi dasar T(1).</li><li>T(n) = T(n-1) + c -&gt; Theta(n).</li><li>T(n) = T(n-1) + n -&gt; Theta(n^2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T(n) = T(n-1) + g(n) menghasilkan T(n) = T(0) + sum_{i=1}^{n} g(i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) jabarkan 3 langkah pertama untuk melihat pola sigma, (2) hentikan saat argumen mencapai basis, (3) jumlahkan deret sigma.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> T(n) = T(n-1) + 2n dengan T(0)=1: T(n) = 1 + 2(1+2+...+n) = 1 + n(n+1) = Theta(n^2).<br><strong>Latihan:</strong> Tentukan Theta dari T(n) = T(n-1) + 5 dengan T(0)=3. <strong>Kunci:</strong> 3 + 5n = Theta(n).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rekurens linear satu cabang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan deret sigma Bab 7 dengan analisis rekursi. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira T(n) = T(n-1) + n hanya bernilai Theta(n) karena hanya ada satu panggilan rekursif.</p>
  </details>
  <details>
  <summary><h3>B. Rekurens pembagian dua satu cabang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan rekurens T(n) = T(n/2) + c dan T(n) = T(n/2) + n menggunakan pola pohon rekursi.</p>
  <h4>Poin bahasan</h4><ul><li>T(n) = T(n/2) + c memiliki log_2 n level -&gt; Theta(log n).</li><li>T(n) = T(n/2) + n menghasilkan deret geometri turun n + n/2 + n/4 + ... -&gt; Theta(n).</li><li>Kontras hasil bergantung pada biaya penggabungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T(n) = T(n/2) + n &lt;= n(1 + 1/2 + 1/4 + ...) &lt; 2n = Theta(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tuliskan biaya di level 0, 1, 2, ..., (2) jumlahkan semua level hingga basis n=1.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> T(n) = T(n/2) + 1 -&gt; 1+1+...+1 sebanyak log_2 n kali = Theta(log n). Sedangkan T(n) = T(n/2) + n -&gt; Theta(n).<br><strong>Latihan:</strong> Tentukan Theta dari T(n) = T(n/3) + n. <strong>Kunci:</strong> Deret geometri turun n(1+1/3+1/9+...) &lt; 1,5n = Theta(n).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan lantai/atap pada pembagian n/2 (dibahas di Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan deret geometri turun Bab 7D dengan rekursi. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menyangka T(n) = T(n/2) + n bernilai Theta(n log n) tanpa memeriksa bahwa ukuran masalah menyusut separuh setiap level.</p>
  </details>
  <details>
  <summary><h3>C. Rekurens dua cabang (Merge Sort)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan T(n) = 2 T(n/2) + n menjadi Theta(n log n) melalui penjumlahan biaya tiap level pohon rekursi.</p>
  <h4>Poin bahasan</h4><ul><li>Level 0: 1 masalah ukuran n (biaya n).</li><li>Level 1: 2 masalah ukuran n/2 (total biaya n).</li><li>Ada log_2 n level sehingga total biaya = n * log_2 n = Theta(n log n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada pohon rekursi T(n) = 2 T(n/2) + c n, setiap level ke-i menyumbang 2^i * c(n/2^i) = c n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung biaya satu level ke-i, (2) hitung tinggi pohon h = log_2 n, (3) kalikan biaya per level dengan tinggi pohon.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> T(n) = 2T(n/2) + 5n -&gt; biaya tiap level = 5n, tinggi = log_2 n -&gt; total = 5n log_2 n = Theta(n log n).<br><strong>Latihan:</strong> Apa orde Theta dari T(n) = 4T(n/2) + n? <strong>Kunci:</strong> Daun pohon berjumlah 4^{log_2 n} = n^2 yang mendominasi biaya level atas; Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan versi umum Teorema Master diberikan ringkas pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan inti antara matematika diskrit dan algoritma divide-and-conquer. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena ukuran tiap submasalah dibagi dua, total biaya pada level 1 berkurang menjadi n/2 padahal ada 2 cabang.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Teorema Master (tiga kasus)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus cepat Teorema Master untuk rekurens T(n) = a T(n/b) + Theta(n^d).</p>
  <h4>Poin bahasan</h4><ul><li>Kasus 1 (daun dominan): a &gt; b^d -&gt; Theta(n^{log_b a}).</li><li>Kasus 2 (seimbang): a = b^d -&gt; Theta(n^d log n).</li><li>Kasus 3 (akar dominan): a &lt; b^d -&gt; Theta(n^d).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a &gt;= 1, b &gt; 1, d &gt;= 0: bandingkan nilai a terhadap b^d untuk langsung menentukan Theta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) identifikasi parameter a, b, dan d; (2) hitung b^d; (3) cocokkan dengan salah satu dari tiga kasus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> T(n) = 2T(n/2) + n: a=2, b=2, d=1 -&gt; b^d = 2 = a (Kasus 2) -&gt; Theta(n log n).<br><strong>Latihan:</strong> Tentukan Theta dari T(n) = 3T(n/2) + n^2. <strong>Kunci:</strong> a=3, b=2, d=2 -&gt; b^d = 4 &gt; 3 (Kasus 3) -&gt; Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup bentuk polinomial f(n) = Theta(n^d) (tanpa kasus celah logaritma).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 16B dan 16C menjadi satu aturan praktis. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Memakai Teorema Master pada rekurens pengurangan T(n) = T(n-1) + n, padahal rumus hanya berlaku untuk pembagian n/b.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyelesaikan rekurens</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan lima soal rekurens campuran dengan memilih metode penjabaran atau Teorema Master.</p>
  <h4>Poin bahasan</h4><ul><li>Klasifikasi bentuk rekurens: pengurangan vs pembagian.</li><li>Pencocokan parameter (a, b, d).</li><li>Pengecekan kasus tepi a=1 dan d=0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pilih penjabaran untuk T(n-c) dan Teorema Master untuk a T(n/b) + n^d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) periksa argumen pemanggilan rekursif, (2) terapkan metode sesuai bentuk, (3) tulis bentuk Theta paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> T(n) = T(n/2) + 1: a=1, b=2, d=0 -&gt; b^d=1=a (Kasus 2) -&gt; Theta(n^0 log n) = Theta(log n).<br><strong>Latihan:</strong> Selesaikan T(n) = 2T(n/4) + n^{0,5}. <strong>Kunci:</strong> a=2, b=4, d=0,5 -&gt; b^d = 4^{0,5} = 2 = a (Kasus 2) -&gt; Theta(sqrt(n) log n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekurens multi-cabang dengan ukuran pembagian berbeda.</p>
  <h4>Keterkaitan</h4><p>Menutup bab rekursi sebelum latihan terpadu Bab 17. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk a=1 dan d=0, nilai n^0 log n disederhanakan menjadi Theta(log n).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan asimptotik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pembuktian saksi, aturan penyederhanaan, sigma, rekursi, dan tabel waktu proses dalam satu rangkaian latihan terpadu.</p>
  <details>
  <summary><h3>A. Membedah fungsi gabungan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai fungsi panjang yang memuat pecahan polinomial, logaritma, dan penjumlahan sigma.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan komponen aditif dan multiplikatif.</li><li>Penyederhanaan tiap komponen ke bentuk kanonik.</li><li>Pemilihan komponen dominan akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Terapkan urutan: sederhanakan sigma -&gt; sederhanakan pecahan -&gt; kalikan -&gt; ambil maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) beri label tiap bagian A, B, C; (2) cari Theta masing-masing; (3) gabungkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(n) = (sum_{i=1}^{n} i) * log_2(n) + 4n^{2,5}. Bagian pertama = Theta(n^2 log n); bagian kedua = Theta(n^{2,5}). Karena n^{2,5} mendominasi n^2 log n, hasil akhir Theta(n^{2,5}).<br><strong>Latihan:</strong> Cari Theta dari f(n) = 3^{log_3(n^2)} + sum_{i=0}^{n} 2^i. <strong>Kunci:</strong> n^2 + Theta(2^n) = Theta(2^n).</p>
  <h4>Batas Cakupan</h4><p>Latihan bersifat tertutup tanpa kode komputer.</p>
  <h4>Keterkaitan</h4><p>Menguji integrasi Bab 4, 6, 7, dan 8. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Salah membandingkan n^2 log n dengan n^{2,5} akibat melihat pangkat log sebagai pengali besar.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan dua arah O dan Omega</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti lengkap Theta dengan menuliskan pasangan saksi (C1, C2, k) secara formal.</p>
  <h4>Poin bahasan</h4><ul><li>Penentuan batas atas C2 untuk suku minor positif maupun negatif.</li><li>Penentuan batas bawah C1 dengan menjaga koefisien positif.</li><li>Verifikasi akhir pertidaksamaan apitan C1 g(n) &lt;= f(n) &lt;= C2 g(n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>C1 g(n) &lt;= f(n) &lt;= C2 g(n) untuk semua n &gt; k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) buktikan O lebih dulu, (2) buktikan Omega, (3) gabungkan dengan mengambil k = max(k1, k2).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(n) = 5n^2 + 3n - 4. Batas atas (n&gt;1): 5n^2+3n^2+0 &lt;= 8n^2 (C2=8, k=1). Batas bawah (n&gt;1): 5n^2 + 3n - 4 &gt;= 5n^2 - n^2 = 4n^2 (C1=4, k=1). Jadi Theta(n^2).<br><strong>Latihan:</strong> Cari saksi untuk f(n) = 2n^3 - 6n^2 (n&gt;k). <strong>Kunci:</strong> Atas: 2n^3 (C2=2, k=1). Bawah (n&gt;6): 6n^2 &lt; n^3 -&gt; f(n) &gt;= n^3 (C1=1, k=6).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi polinomial dan logaritmik standar.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan bukti formal Bab 2 dan 3. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggabungkan k1 dan k2 memakai nilai maksimum saat menyusun saksi Theta akhir.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan waktu dari dua rekurens</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rancangan prosedur rekursif mana yang tumbuh lebih lambat untuk n besar.</p>
  <h4>Poin bahasan</h4><ul><li>Menyelesaikan kedua rekurens menjadi bentuk Theta tertutup.</li><li>Membandingkan kedua orde hasil menggunakan hierarki Bab 5.</li><li>Menghitung faktor penghematan saat n digandakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan T1(n) dan T2(n) dengan Teorema Master lalu bandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan Theta(T1), (2) tentukan Theta(T2), (3) nyatakan mana yang lebih efisien secara asimptotik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rancangan A: T_A(n) = 4T_A(n/2) + n -&gt; Theta(n^2). Rancangan B: T_B(n) = 2T_B(n/2) + n -&gt; Theta(n log n). Jadi B jauh lebih cepat untuk n besar.<br><strong>Latihan:</strong> Bandingkan T_C(n) = 3T_C(n/2) + n^2 dan T_D(n) = 2T_D(n/2) + n^2! <strong>Kunci:</strong> Keduanya sama-sama Kasus 3 Teorema Master sehingga sama-sama Theta(n^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung faktor konstanta tersembunyi pada level dasar rekursi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16 dengan pemilihan metode Bab 14. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira T_C selalu lebih lambat daripada T_D hanya karena koefisien cabangnya 3 vs 2, padahal biaya penggabungan n^2 yang mendominasi keduanya.</p>
  </details>
  <details>
  <summary><h3>D. Audit kritis pernyataan salah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari dan memperbaiki pernyataan asimptotik yang salah pada sebuah ringkasan teknis.</p>
  <h4>Poin bahasan</h4><ul><li>Deteksi penyalahgunaan simetri O, pemeliharaan konstanta, dan salah basis eksponen.</li><li>Pemberian contoh penyanggah spesifik untuk tiap klaim salah.</li><li>Penulisan ulang menjadi pernyataan matematis sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim yang ditolak harus disertai alasan formal atau contoh penyanggah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) baca pernyataan satu per satu, (2) uji terhadap definisi dan aturan Bab 4, (3) koreksi menjadi bentuk tepat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Klaim salah: “2^{2n} = O(2^n) karena konstanta 2 dibuang”. Koreksi: salah, 2^{2n} = 4^n, rasio 4^n/2^n = 2^n -&gt; inf.<br><strong>Latihan:</strong> Audit klaim: “sum_{i=1}^{n} 1/i = O(1) karena 1/i menuju 0”. <strong>Kunci:</strong> Salah; deret harmonik H_n = Theta(log n) tidak terbatas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lima kesalahan klasik Bab 11.</p>
  <h4>Keterkaitan</h4><p>Melatih kejelian membaca bukti matematis. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menerima pernyataan “terlihat masuk akal” tanpa memeriksa apakah ada batas konstan C yang benar-benar ada.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ringkasan satu halaman asimptotik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengompilasi rumus kunci, hierarki kelas, Teorema Master, dan daftar periksa audit ke dalam satu ringkasan terpadu.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel 8 kelas utama dari O(1) hingga O(n!).</li><li>Aturan penjumlahan, perkalian, dan perubahan basis log.</li><li>Tiga kasus Teorema Master.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>1 &lt; log n &lt; sqrt(n) &lt; n &lt; n log n &lt; n^2 &lt; n^3 &lt; 2^n &lt; n! &lt; n^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis tangga urutan laju tumbuh, (2) cantumkan definisi saksi O/Omega/Theta, (3) cantumkan tiga kasus Teorema Master.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Cek ringkas sebelum ujian: bila ada n suku dalam sigma, jangan pakai aturan penjumlahan dua suku; bila membandingkan a^n vs b^n, periksa rasio (a/b)^n.<br><strong>Latihan:</strong> Tambahkan satu contoh aturan yang paling sering dilupakan dalam ringkasan Anda! <strong>Kunci:</strong> Misalnya log(n^2) = Theta(log n) tetapi (log n)^2 != Theta(log n).</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai panduan cepat sebelum kajian kasus penutup Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 1-17. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Menghafal daftar tanpa mengingat syarat keberlakuan masing-masing teorema.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemilihan cara hitung</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alat asimptotik untuk memilih strategi perhitungan terbaik pada sebuah kasus nyata pencarian dan pengolahan data berskala bertahap.</p>
  <details>
  <summary><h3>A. Membaca kebutuhan dan ukuran data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga skenario ukuran data (kecil n=50, menengah n=5.000, besar n=500.000) beserta batas waktu layanan.</p>
  <h4>Poin bahasan</h4><ul><li>Spesifikasi masalah: menghitung frekuensi kemunculan duplikat pada daftar n data.</li><li>Batas waktu sasaran: maksimal 1 detik (10^6 operasi/detik) pada komputer acuan.</li><li>Tiga kandidat metode: Metode X (O(n^2)), Metode Y (O(n log n)), Metode Z (O(n) teoretis dengan overhead konstanta besar).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model waktu: T_X(n) = 2n^2, T_Y(n) = 10n log_2 n, T_Z(n) = 500n (satuan: langkah dasar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) catat rumus waktu ketiga metode, (2) identifikasi batas 10^6 langkah, (3) siapkan tabel evaluasi untuk ketiga ukuran n.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n=50: T_X = 5.000, T_Y ≈ 2.820, T_Z = 25.000. Di skala kecil, overhead konstanta Z (500) membuatnya paling lambat!<br><strong>Latihan:</strong> Hitung T_X, T_Y, dan T_Z untuk n = 10! <strong>Kunci:</strong> T_X = 200; T_Y ≈ 332; T_Z = 5.000 (Metode X justru tercepat pada n=10!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemodelan analitis tanpa benchmark kode mesin tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengkonsolidasikan pentingnya menggabungkan notasi asimptotik dengan konstanta nyata. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoret Metode X (O(n^2)) tanpa menyadari ia yang tercepat pada n=10.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan titik impas antar metode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran n tempat Metode Y mengalahkan X, dan tempat Metode Z mulai mengalahkan Y.</p>
  <h4>Poin bahasan</h4><ul><li>Titik impas X vs Y: 2n^2 = 10n log_2 n -&gt; n = 5 log_2 n.</li><li>Titik impas Y vs Z: 10n log_2 n = 500n -&gt; log_2 n = 50 -&gt; n = 2^{50}!</li><li>Interpretasi mengapa metode O(n) berkonstanta 500 tidak selalu menang di dunia nyata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan 2n = 10 log_2 n (n ≈ 22) untuk X vs Y, dan log_2 n = 50 (n ≈ 1,13 x 10^{15}) untuk Y vs Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) samakan pasangan rumus, (2) bagi dengan faktor n bersama, (3) cari nilai n bulat yang memenuhi pertidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Antara Y (10n log_2 n) dan Z (500n): agar Z lebih cepat, perlu log_2 n &gt; 50, yang berarti lebih dari satu kuadriliun data (tidak realistis untuk satu mesin)!<br><strong>Latihan:</strong> Pada n = 5.000, bandingkan T_X, T_Y, dan T_Z! <strong>Kunci:</strong> T_X = 50.000.000 (gagal 1 detik); T_Y ≈ 614.000 (lulus!); T_Z = 2.500.000 (gagal 1 detik!).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kasus klasik di mana konstanta 500 membuat metode linear kalah dari n log n di seluruh skala praktis.</p>
  <h4>Keterkaitan</h4><p>Puncak pelajaran kritis tentang batas interpretasi notasi besar-O. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Memilih Metode Z hanya karena label “O(n) lebih baik dari O(n log n)” tanpa menghitung konstanta pengali 500.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa batas kelayakan waktu 1 detik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai metode mana yang masih lolos batas 10^6 langkah pada n=50, n=5.000, dan n=500.000.</p>
  <h4>Poin bahasan</h4><ul><li>Pengisian tabel lulus/gagal terhadap batas 10^6 langkah.</li><li>Perhitungan selisih waktu jika melebihi 1 detik.</li><li>Penentuan apakah diperlukan optimasi lebih lanjut pada n=500.000.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu (detik) = T(n) / 10^6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) bagi setiap nilai T(n) dengan 10^6, (2) bandingkan terhadap ambang 1,0 detik, (3) tandai metode lulus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada n=5.000: X butuh 50 detik, Y butuh 0,61 detik (lulus!), Z butuh 2,5 detik. Pada n=500.000: Y butuh ≈ 94,7 detik (10 * 500.000 * 18,93 / 10^6).<br><strong>Latihan:</strong> Berapa waktu Z pada n=500.000? <strong>Kunci:</strong> 500 * 500.000 / 10^6 = 250 detik (tetap lebih lambat dari Y!).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung satu skenario laju mesin 10^6 operasi/detik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 10B dan 14D. <strong>Sumber:</strong> Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian dengan 10^6 sehingga salah membaca angka langkah sebagai detik.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun rekomendasi bertingkat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis kebijakan pemilihan metode yang adaptif berdasarkan ukuran n masukan.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk n sangat kecil (n &lt;= 20): gunakan Metode X yang sederhana.</li><li>Untuk seluruh skala menengah hingga besar (20 &lt; n &lt;= 10^{15}): gunakan Metode Y (O(n log n)).</li><li>Menjelaskan alasan mengapa Metode Z ditolak kecuali konstantanya ditekan di bawah 200.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat agar Z mengalahkan Y pada n=5.000 (log_2 ≈ 12,3) ialah konstanta c_Z &lt; 10 * 12,3 = 123.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan: (1) rangkum aturan ambang n, (2) nyatakan metode terpilih beserta alasannya, (3) tuliskan target penurunan konstanta bila Z ingin dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tim berhasil memangkas overhead Metode Z dari 500 menjadi 50, maka pada n=5.000 waktunya turun menjadi 250.000 langkah (0,25 detik), mengalahkan Metode Y (0,61 detik).<br><strong>Latihan:</strong> Jika c_Z = 50, pada n berapa Z mulai mengalahkan Y (10n log_2 n)? <strong>Kunci:</strong> log_2 n = 5 -&gt; n = 32.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi dibatasi pada aspek waktu proses tanpa biaya memori.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus dengan keputusan teknis yang terukur dan masuk akal. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menulis rekomendasi kaku satu metode untuk semua ukuran data tanpa mencatat titik impas.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat rangkuman akhir dan batas buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 32 dengan tabel ringkasan perbandingan akhir dan arah kajian lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Rekapitulasi nilai X, Y, Z pada tiga skala ukuran data.</li><li>Penegasan bahwa analisis asimptotik harus dibaca bersama konstanta saat n terbatas.</li><li>Transisi ke Buku 33 (Fungsi Lantai dan Atap) untuk analisis pembulatan diskrit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan tepat = kelas asimptotik rendah + konstanta pengali wajar pada domain n sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) verifikasi ulang seluruh angka titik impas, (2) sajikan ringkasan rekomendasi 3 baris, (3) tandai batas akhir cakupan buku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rekapitulasi akhir: X unggul untuk n &lt;= 20, Y unggul untuk seluruh skala operasional (21 hingga 10^{15}), Z hanya layak jika c_Z &lt; 123.<br><strong>Latihan:</strong> Sebutkan satu alasan mengapa pemahaman fungsi lantai/atap (Buku 33) penting bagi kajian asimptotik rekursi! <strong>Kunci:</strong> Karena pembagian n/2 pada n ganjil menghasilkan floor(n/2) dan ceil(n/2).</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas algoritma program nyata dan teori P vs NP dibahas pada cabang Ilmu Komputer serta jenjang lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 18 bab Buku 32 secara lengkap dan koheren. <strong>Sumber:</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri studi kasus tanpa menyertakan batas ukuran n tempat kesimpulan berlaku.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Rujukan Utama</h2>
<ul>
  <li>Rosen, K. H. (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed., Bab 3). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 3). MIT Press. ISBN 978-0-262-04630-5.</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), <em>Concrete Mathematics</em> (2nd ed., Bab 9). Addison-Wesley. ISBN 978-0-201-55802-9.</li>
  <li>Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 2). Addison-Wesley.</li>
</ul>
