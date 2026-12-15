<h1>Deret Tak Hingga dan Uji Konvergensi</h1>

<p><strong>Catatan:</strong> Batas: deret tak hingga beserta seluruh uji konvergensinya, termasuk uji integral, uji banding, uji banding batas, deret p, uji rasio, uji akar, deret berganti tanda, konvergensi mutlak, dan taksiran galat deret; barisan dan limitnya dibangun pada Buku 29, deret pangkat dan operasinya menjadi milik Buku 31, deret Taylor menjadi milik Buku 32, aproksimasi numerik menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39.</p>

<p><strong>Daftar Pustaka Utama:</strong> (1) Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em>, OpenStax (§5.2 Infinite Series, §5.3 Divergence &amp; Integral Tests, §5.4 Comparison Tests, §5.5 Alternating Series, §5.6 Ratio &amp; Root Tests, §6.1 Power Series). (2) Dawkins, P. (2022). <em>Paul's Online Math Notes: Calculus II</em> (Series Basics, Convergence/Divergence, Special Series, Integral/Comparison/Alternating/Ratio/Root Tests, Strategy for Series). (3) Stewart, J. (2016). <em>Calculus: Early Transcendentals</em>, 8th ed. (§11.2-§11.7). (4) Bartle, R. G., &amp; Sherbert, D. R. (2011). <em>Introduction to Real Analysis</em>, 4th ed. (§3.7, §9.1-§9.2).</p>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Buku ini melanjutkan teori barisan dengan penjumlahan tak hingga. Rangkaiannya meliputi pengantar deret dan jumlah parsial, deret geometri, definisi kekonvergenan, sifat deret konvergen, syarat keharusan suku menuju nol, uji integral, uji perbandingan, uji banding batas, deret p, uji rasio, uji akar, peta keputusan pemilihan uji, deret berganti tanda, konvergensi mutlak, perbandingan nilai mutlak, kesalahan umum, latihan terpadu, deret fungsi, taksiran konstanta, serta studi kasus penentuan kekonvergenan.</p>

<details>
<summary><h2>Bab 1: Pengantar Deret: Dari Barisan ke Penjumlahan Tak Hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan gagasan barisan pada Buku 29 ke penjumlahan suku-sukunya, sekaligus menetapkan notasi sigma, barisan jumlah parsial, dan kapan penjumlahan tak hingga bermakna secara analitis.</p>

  <details>
  <summary><h3>A. Notasi sigma dan suku umum deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan deret tak hingga menggunakan notasi sigma beserta batas indeks bawah dan suku umum a_k secara presisi tanpa ambiguitas pergeseran indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi notasi sigma: variabel indeks dummy k, batas bawah k = m, batas atas tak hingga, dan ekspresi suku umum a_k</li>
    <li>Mengubah penjumlahan berpola eksplisit menjadi bentuk sigma tertutup serta melakukan pergeseran indeks (index shifting)</li>
    <li>Memeriksa kesesuaian indeks awal terhadap tiga suku pertama deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret tak hingga ditulis ∑_{k=m}^{∞} a_k = a_m + a_{m+1} + a_{m+2} + ..., dengan m bilangan bulat tetap dan a_k suku ke-k. Variabel indeks k bersifat lokal (dummy), sehingga ∑_{k=1}^{∞} a_k = ∑_{j=0}^{∞} a_{j+1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi pola tanda, pembilang, dan penyebut pada suku ke-1, ke-2, dan ke-3. 2) Pilih indeks awal m (lazimnya 0 atau 1) lalu rumuskan a_k. 3) Substitusikan k = m, m+1, m+2 untuk memverifikasi kesamaan suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret 1/2 + 1/4 + 1/8 + ... memiliki suku umum 1/2^k untuk k ≥ 1, sehingga ditulis ∑_{k=1}^{∞} (1/2^k), atau ∑_{j=0}^{∞} (1/2^{j+1}) setelah geser indeks. Latihan: Tuliskan deret 1/3 - 1/9 + 1/27 - 1/81 + ... dalam notasi sigma mulai k = 1, lalu ubah agar indeks mulai dari j = 0. Kunci: ∑_{k=1}^{∞} (-1)^{k-1} / 3^k = ∑_{j=0}^{∞} (-1)^j / 3^{j+1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi notasi sigma dan pergeseran indeks; uji konvergensi deret belum dibahas dan diserahkan ke Bab 5-15.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan notasi barisan {a_n} dari Buku 29 Bab 1 dan menjadi bahasa baku seluruh Buku 30. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas indeks mulai k = 0 pada rumus a_k = (-1)^{k-1}/3^k sehingga suku pertamanya bernilai -3 bukan +1/3.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah parsial sebagai jembatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk barisan jumlah parsial {S_n} dari deret tak hingga dan memakainya sebagai jembatan menuju definisi limit penjumlahan tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jumlah parsial ke-n sebagai jumlahan berhingga S_n = ∑_{k=1}^{n} a_k</li>
    <li>Hubungan rekursif S_n - S_{n-1} = a_n untuk n ≥ 2 (dengan S_1 = a_1)</li>
    <li>Menghitung empat suku pertama {S_n} secara numerik dan mencari rumus tertutup S_n jika tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret ∑_{k=1}^{∞} a_k, barisan jumlah parsial {S_n} didefinisikan oleh S_n = a_1 + a_2 + ... + a_n = ∑_{k=1}^{n} a_k. Nilai suku dapat dipulihkan lewat a_n = S_n - S_{n-1} (n ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung S_1 = a_1, S_2 = S_1 + a_2, S_3 = S_2 + a_3, dst. 2) Amati pola aljabar S_n terhadap n. 3) Jika rumus tertutup S_n ditemukan, uji kebenarannya untuk n = 1 dan hitung S_n - S_{n-1} = a_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk deret ∑_{k=1}^{∞} 1/(k(k+1)), diperoleh S_1 = 1/2, S_2 = 2/3, S_3 = 3/4, dan secara umum S_n = n/(n+1). Uji balik: S_n - S_{n-1} = n/(n+1) - (n-1)/n = 1/(n(n+1)) = a_n. Latihan: Diketahui jumlah parsial suatu deret adalah S_n = (2n - 1)/(n + 3) untuk n ≥ 1; tentukan suku pertama a_1 dan suku umum a_n untuk n ≥ 2. Kunci: a_1 = S_1 = 1/4; untuk n ≥ 2, a_n = (2n-1)/(n+3) - (2n-3)/(n+2) = 7/((n+3)(n+2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menilai kekonvergenan limit S_n secara formal dengan epsilon-N; aspek limit dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep barisan dan limit dari Buku 29 Bab 2 untuk mendefinisikan deret pada Bab 3. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan S_n dengan a_n atau mengira a_n = S_n - S_{n-1} berlaku tanpa memeriksa kasus batas n = 1.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan deret dari barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara tegas antara barisan suku {a_n}, barisan jumlah parsial {S_n}, dan deret tak hingga ∑ a_n beserta perilaku kekonvergenannya masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan objek: barisan adalah daftar nilai terurut {a_n}, sedangkan deret adalah penjumlahan ∑ a_n yang dievaluasi lewat {S_n}</li>
    <li>Mengapa konvergensi {a_n} menuju 0 tidak menjamin konvergensi {S_n}</li>
    <li>Menafsirkan pasangan (a_n, S_n) pada grafik dan tabel numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan {a_n} konvergen berarti lim_{n→∞} a_n ada; deret ∑ a_n konvergen berarti lim_{n→∞} S_n = lim_{n→∞} ∑_{k=1}^{n} a_k ada dan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Saat menghadapi soal, identifikasi apakah yang ditanya limit suku a_n atau limit jumlah parsial S_n. 2) Cek apakah {a_n} konvergen (syarat awal), lalu pisahkan analisisnya dari kekonvergenan ∑ a_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 1/n, barisan {a_n} konvergen ke 0 (1, 1/2, 1/3, ...), tetapi deret ∑ 1/n memiliki jumlah parsial S_n = 1 + 1/2 + ... + 1/n yang tumbuh tanpa batas (divergen). Sebaliknya, pada a_n = 1/2^n, {a_n} konvergen ke 0 dan ∑ a_n konvergen ke 1. Latihan: Tentukan kekonvergenan barisan {a_n} dan deret ∑ a_n untuk a_n = n/(2n+1). Kunci: Barisan {a_n} konvergen ke 1/2, tetapi deret ∑ a_n divergen karena suku tidak menuju 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal divergensi deret harmonik ditunda ke Subbab 3C dan uji suku ke-n ke Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan kebingungan paling mendasar antara Buku 29 (barisan) dan Buku 30 (deret). Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Series - The Basics.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan 'deret 1/n konvergen ke 0' karena melihat lim_{n→∞} 1/n = 0, padahal itu limit barisannya, bukan jumlah deretnya.</p>

  </details>

  <details>
  <summary><h3>D. Sifat kelinieran pada penulisan deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat penjumlahan dan perkalian skalar pada notasi sigma berhingga (jumlah parsial) serta membedakannya dari kasus tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penjumlahan berhingga ∑_{k=1}^{n} (a_k ± b_k) = ∑_{k=1}^{n} a_k ± ∑_{k=1}^{n} b_k</li>
    <li>Aturan konstanta pengali ∑_{k=1}^{n} c·a_k = c ∑_{k=1}^{n} a_k</li>
    <li>Larangan memecah ∑ (a_k · b_k) menjadi (∑ a_k)(∑ b_k) dan larangan memecah deret tak hingga sebelum konvergensi terbukti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan asli n dan konstanta real c: ∑_{k=1}^{n} (c·a_k + b_k) = c ∑_{k=1}^{n} a_k + ∑_{k=1}^{n} b_k. Pemisahan tanda sigma tak hingga hanya sah jika kedua deret komponennya sudah diketahui konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan sifat linear pada jumlah parsial S_n terlebih dahulu. 2) Sederhanakan bentuk aljabar di dalam sigma bila perlu. 3) Jangan memisahkan deret tak hingga ∑ (a_k - b_k) sebelum memastikan masing-masing ∑ a_k dan ∑ b_k konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n suku pertama, ∑_{k=1}^{n} (3/2^k - 2/3^k) = 3 ∑_{k=1}^{n} (1/2)^k - 2 ∑_{k=1}^{n} (1/3)^k. Namun pada tak hingga, ∑_{k=1}^{∞} (1/k - 1/(k+1)) konvergen (teleskopik = 1), padahal tidak boleh dipecah menjadi ∑ 1/k - ∑ 1/(k+1) karena masing-masing divergen (∞ - ∞ tak tentu). Latihan: Sederhanakan S_n = ∑_{k=1}^{n} (4·(1/2)^k + 1/k - 1/(k+1)) menggunakan kelinieran jumlah parsial. Kunci: 4(1 - (1/2)^n) + (1 - 1/(n+1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat kelinieran penuh untuk deret konvergen tak hingga dibahas mendalam pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan manipulasi aljabar jumlah parsial sebelum mempelajari deret geometri di Bab 2 dan sifat konvergensi di Bab 4. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah ∑_{k=1}^{∞} (a_k - b_k) menjadi dua deret divergen lalu menyimpulkan selisihnya nol.</p>

  </details>

  <details>
  <summary><h3>E. Kapan penjumlahan tak hingga bermakna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan antara penjumlahan aljabar berhingga dan proses limit tak hingga, termasuk alasan mengapa pengelompokan tanda kurung tidak boleh dilakukan sembarangan pada deret divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa hukum asosiatif penjumlahan berhingga tidak otomatis berlaku pada deret tak hingga divergen (paradoks deret Grandi)</li>
    <li>Syarat agar suatu ekspresi penjumlahan tak hingga memiliki nilai tunggal yang konsisten</li>
    <li>Peran konvergensi barisan jumlah parsial dalam menyingkirkan ambiguitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi ∑_{k=1}^{∞} a_k bermakna sebagai bilangan real tunggal S jika dan hanya jika lim_{n→∞} S_n = S ada di ℝ. Jika {S_n} berosilasi atau tak terbatas, deret tidak memiliki jumlah biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis barisan jumlah parsial S_1, S_2, S_3, ... tanpa menyisipkan tanda kurung pengelompokan baru. 2) Periksa apakah {S_n} menuju satu nilai tunggal. 3) Tolak manipulasi pengelompokan jika deret belum terbukti konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada deret Grandi ∑_{k=0}^{∞} (-1)^k = 1 - 1 + 1 - 1 + ..., pengelompokan (1-1)+(1-1)+... memberi 0, sedangkan 1+(-1+1)+(-1+1)+... memberi 1. Karena jumlah parsialnya {1, 0, 1, 0, ...} tidak memiliki limit, deret ini divergen dan tak punya jumlah biasa. Latihan: Tunjukkan dengan barisan jumlah parsial bahwa ∑_{k=1}^{∞} cos(kπ) divergen dan jelaskan mengapa pengelompokan berpasangan (-1+1)+(-1+1)+... menyesatkan. Kunci: S_n = {-1, 0, -1, 0, ...} tak punya limit; pengelompokan mengubah barisan parsial menjadi barisan genap S_{2m} = 0 saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode penjumlahan Cesàro atau Abel; fokus pada konvergensi klasik Riemann/Cauchy.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan motivasi rigor sebelum masuk ke deret geometri pada Bab 2 dan definisi resmi pada Bab 3. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan manipulasi aljabar S = 1 - S pada deret divergen sehingga menyimpulkan 1 - 1 + 1 - 1 + ... = 1/2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Deret Geometri dan Rumus Jumlahnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji deret geometri secara tuntas: bentuk baku, penurunan rumus jumlah parsial, syarat mutlak |r| kurang dari 1 agar konvergen, serta penerapannya pada desimal berulang dan model lintasan fisik maupun finansial.</p>

  <details>
  <summary><h3>A. Bentuk deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali deret geometri dari rasio tetap antar-suku berurutan serta menentukan suku awal a dan rasio r meskipun indeks awal bukan 0 atau 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku ∑_{k=0}^{∞} a r^k dan ∑_{k=1}^{∞} a r^{k-1} (dengan a ≠ 0)</li>
    <li>Menghitung rasio r = a_{k+1} / a_k untuk menguji apakah suatu deret benar-benar geometri</li>
    <li>Menentukan suku awal efektif saat deret dimulai dari indeks k = m ≥ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑_{k=m}^{∞} c_k adalah deret geometri jika rasio c_{k+1}/c_k = r konstan untuk semua k ≥ m. Dalam bentuk baku ∑_{k=0}^{∞} a r^k, suku awalnya a dan rasionya r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio c_{k+1}/c_k dan pastikan bebas dari k. 2) Identifikasi suku pertama nyata dengan memasukkan indeks awal k = m ke rumus suku (bukan langsung menyalin koefisien di depan). 3) Catat nilai a_awal dan r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=2}^{∞} 5 · (-2/3)^k, rasio r = -2/3, sedangkan suku pertamanya (saat k = 2) adalah a_awal = 5 · (-2/3)^2 = 20/9. Latihan: Tentukan suku awal dan rasio deret ∑_{k=1}^{∞} 3^{k+1} / 4^{k-1}. Kunci: Untuk k=1 nilainya 3^2 / 4^0 = 9, dengan rasio r = 3/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret pangkat dengan variabel x; rasio r pada bab ini berupa bilangan real tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah barisan geometri (Buku 29) menjadi deret eksplisit pertama yang rumus jumlahnya dapat dihitung eksak pada Subbab 2B-2C. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suku awal deret ∑_{k=2}^{∞} 5(-2/3)^k adalah 5 alih-alih mengevaluasinya pada k = 2 (seharusnya 20/9).</p>

  </details>

  <details>
  <summary><h3>B. Rumus jumlah parsial geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menggunakan rumus jumlah parsial ke-n deret geometri untuk r ≠ 1 maupun kasus khusus r = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan aljabar S_n - r S_n = a - a r^n melalui penggeseran suku</li>
    <li>Rumus S_n = a(1 - r^n)/(1 - r) untuk r ≠ 1, dan S_n = n·a untuk r = 1</li>
    <li>Menghitung jumlah parsial berhingga untuk n kecil maupun bentuk simbolik n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S_n = ∑_{k=0}^{n-1} a r^k, maka untuk r ≠ 1 berlaku S_n = a(1 - r^n)/(1 - r), sedangkan untuk r = 1 berlaku S_n = n·a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan banyaknya suku pada penjumlahan berhingga (dari k=0 ke n-1 ada n suku; dari k=0 ke n ada n+1 suku). 2) Cek apakah r = 1. 3) Gunakan S_n = a_awal(1 - r^{banyak_suku})/(1 - r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah 5 suku pertama deret dengan a = 3 dan r = 2 adalah S_5 = 3(1 - 2^5)/(1 - 2) = 3(-31)/(-1) = 93. Latihan: Hitung jumlah S = ∑_{k=2}^{6} 4 · (1/2)^k. Kunci: Ada 5 suku (k=2..6), suku awal k=2 bernilai 1, r = 1/2 -> S = 1·(1 - (1/2)^5)/(1 - 1/2) = 2(31/32) = 31/16.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk r bilangan real dan jumlah suku berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama bagi syarat konvergensi |r| kurang dari 1 pada Subbab 2C. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung banyaknya suku antara indeks bawah m dan indeks atas n (menulis n - m alih-alih n - m + 1).</p>

  </details>

  <details>
  <summary><h3>C. Jumlah deret geometri tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kekonvergenan deret geometri tak hingga dari nilai |r| dan menghitung jumlah eksaknya bila |r| kurang dari 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengambil limit n→∞ pada S_n = a(1 - r^n)/(1 - r) saat |r| kurang dari 1 sehingga r^n → 0</li>
    <li>Membuktikan divergensi untuk |r| ≥ 1 (termasuk r = 1 dan r = -1)</li>
    <li>Rumus jumlah tak hingga S = suku_pertama / (1 - r)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri ∑_{k=0}^{∞} a r^k (a ≠ 0) konvergen jika dan hanya jika |r| kurang dari 1, dengan jumlah S = a / (1 - r). Jika |r| ≥ 1, deret divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung r dan periksa apakah |r| kurang dari 1. 2) Jika |r| ≥ 1, simpulkan divergen. 3) Jika |r| kurang dari 1, hitung suku pertama pada indeks awal lalu bagi dengan (1 - r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} (-3)^{k+1} / 4^{k-1} memiliki suku awal k=1 bernilai 9 dan r = -3/4. Karena |-3/4| = 3/4 kurang dari 1, deret konvergen dengan jumlah S = 9 / (1 - (-3/4)) = 9 / (7/4) = 36/7. Latihan: Tentukan apakah ∑_{k=0}^{∞} (e/π)^k dan ∑_{k=0}^{∞} (π/e)^k konvergen; jika ya, hitung jumlahnya. Kunci: e/π ≈ 0,865 kurang dari 1 -> konvergen ke 1/(1 - e/π) = π/(π - e); π/e lebih dari 1 -> divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nilai jumlah deret divergen di luar makna konvergensi klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi deret tolok ukur terpenting yang akan dipakai pada Uji Perbandingan (Bab 7) dan Deret Pangkat (Bab 18 &amp; Buku 31). Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus a/(1 - r) secara membabi buta ketika |r| ≥ 1, misalnya menulis 1 + 2 + 4 + 8 + ... = 1/(1-2) = -1.</p>

  </details>

  <details>
  <summary><h3>D. Deret geometri berulang dalam notasi desimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah bilangan desimal berulang menjadi pecahan rasional p/q menggunakan deret geometri tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguraikan desimal berulang sebagai penjumlahan suku-suku kelipatan 10^{-m}</li>
    <li>Memisahkan bagian desimal tak berulang di depan dari deret geometri yang berulang</li>
    <li>Membuktikan kesamaan 0,999... = 1 secara analitis melalui deret geometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desimal berulang berperiode d digit dapat ditulis sebagai suku awal x · 10^{-k} dengan rasio r = 10^{-d} (di mana 0 kurang dari r kurang dari 1), sehingga dijamin konvergen ke bilangan rasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan bagian bulat dan desimal tak berulang dari bagian berulang. 2) Nyatakan bagian berulang sebagai deret geometri dengan r = 10^{-panjang_periode}. 3) Hitung jumlahnya dengan a/(1-r) dan gabungkan dengan bagian depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,272727... = 27/100 + 27/10.000 + ... adalah deret geometri dengan a = 27/100 dan r = 1/100. Jumlahnya = (27/100)/(1 - 1/100) = 27/99 = 3/11. Untuk 0,999... = 9/10 + 9/100 + ... = (9/10)/(1 - 1/10) = 1. Latihan: Ubah 1,3454545... menjadi pecahan biasa paling sederhana. Kunci: 1,3 + (45/1000)/(1 - 1/100) = 13/10 + 45/990 = 13/10 + 1/22 = 148/110 = 74/55.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas desimal berulang basis 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan bukti ketat atas sifat bilangan rasional dan menutup kesenjangan intuisi tentang 0,999... = 1. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan 0,999... sedikit lebih kecil dari 1 karena mengira limit jumlah parsial tidak pernah mencapai nilai limitnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan: nilai sekarang dan panjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus jumlah deret geometri tak hingga pada masalah nyata seperti panjang lintasan bola memantul, nilai sekarang (present value) anuitas abadi, dan geometri fraktal Koch.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung total jarak vertikal pantulan bola h_0 + 2 ∑_{k=1}^{∞} h_0 r^k (membedakan jatuh pertama dan pantulan ganda naik-turun)</li>
    <li>Menghitung nilai sekarang aliran kas tetap abadi (perpetuity) PV = ∑_{k=1}^{∞} C/(1+i)^k = C/i</li>
    <li>Mengamati bagaimana keliling kepingan salju Koch divergen sementara luasnya konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola jatuh dari tinggi h_0 dengan koefisien pantulan tinggi r (0 kurang dari r kurang dari 1) menempuh jarak total D = h_0 + 2 h_0 r / (1 - r) = h_0 (1 + r)/(1 - r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar sketsa lintasan atau garis waktu pembayaran untuk mengidentifikasi suku yang muncul sekali vs dua kali. 2) Identifikasi rasio r dan pastikan |r| kurang dari 1. 3) Hitung jumlah deret geometri lalu tambahkan suku awal terpisah bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola dijatuhkan dari ketinggian 12 m dan memantul kembali 3/4 dari tinggi sebelumnya. Jarak total = 12 + 2(9 + 27/4 + ...) = 12 + 2 · 9/(1 - 3/4) = 12 + 72 = 84 m. Latihan: Suatu yayasan ingin memberi beasiswa abadi Rp10.000.000 setiap akhir tahun selamanya dengan bunga diskonto 5% per tahun (r = 1/1,05). Berapa dana abadi (nilai sekarang) yang harus disiapkan hari ini? Kunci: PV = (10.000.000/1,05) / (1 - 1/1,05) = 10.000.000 / 0,05 = Rp200.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Model fisik mengabaikan hambatan udara dan durasi tumbukan; model keuangan mengasumsikan suku bunga konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret geometri tak hingga dengan konsep peluruhan dan finansial yang pernah dikenalkan secara berhingga di Aritmatika, kini dalam bentuk tak hingga kalkulus. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan suku jatuh pertama h_0 dengan faktor 2, atau lupa mengalikan lintasan pantulan dengan faktor 2 (naik dan turun).</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan lazim pada deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis dan mengoreksi kesalahan umum dalam mengenali rasio, menggeser indeks awal, serta menyamakan deret hampir-geometri dengan deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi deret yang tampak seperti geometri tetapi rasionya bergantung pada n (misal n/2^n)</li>
    <li>Kesalahan memasukkan koefisien a sebagai suku awal padahal indeks mulai dari k = 1 atau k = 2</li>
    <li>Kesalahan tanda pada deret geometri berganti tanda r kurang dari 0 (1 - (-r) = 1 + |r|)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada S = a_awal / (1 - r), pembilang wajib berupa nilai suku tepat pada indeks awal penjumlahan, dan penyebutnya adalah (1 - r) dengan mempertahankan tanda asli r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji rasio dua pasang suku berurutan (a_2/a_1 dan a_3/a_2) untuk memastikan benar-benar konstan. 2) Evaluasi suku pertama pada indeks awal. 3) Cek tanda minus pada 1 - r saat r negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} 3(-1/2)^k, kesalahan umum ialah menulis S = 3 / (1 - 1/2) = 6. Perbaikan: suku pertama saat k=1 adalah -3/2 dan r = -1/2, sehingga S = (-3/2) / (1 - (-1/2)) = (-3/2)/(3/2) = -1. Latihan: Temukan kesalahan pada klaim bahwa ∑_{k=1}^{∞} k · (1/2)^k konvergen ke (1/2)/(1 - 1/2) = 1. Kunci: Rasio a_{k+1}/a_k = (k+1)/(2k) tidak konstan, sehingga bukan deret geometri (nilai sebenarnya 2, dihitung lewat turunan deret pangkat di Buku 31).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendiagnosis kesalahan seputar deret geometri; kekeliruan uji konvergensi umum dikumpulkan di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan pengendalian mutu sebelum masuk ke definisi formal kekonvergenan deret pada Bab 3. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Special Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah tanda r negatif menjadi positif saat menghitung penyebut (1 - r).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kekonvergenan dan Divergensi Deret: Definisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini meresmikan definisi konvergen dan divergen melalui limit barisan jumlah parsial serta mengujinya pada deret teleskopik, deret harmonik, dan deret berayun.</p>

  <details>
  <summary><h3>A. Definisi konvergen dan divergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan definisi resmi kekonvergenan serta kedivergenan deret tak hingga berdasarkan eksistensi limit berhingga barisan jumlah parsial {S_n}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi formal: ∑_{k=1}^{∞} a_k = S jika dan hanya jika lim_{n→∞} S_n = S ∈ ℝ</li>
    <li>Arti divergen: lim_{n→∞} S_n = +∞, -∞, atau tidak ada (berosilasi)</li>
    <li>Perbedaan antara divergen menuju tak hingga dan divergen karena berayun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑_{k=1}^{∞} a_k dikatakan konvergen ke jumlah S ∈ ℝ apabila barisan jumlah parsialnya {S_n} konvergen ke S (yakni ∀ε lebih dari 0, ∃N ∈ ℕ sehingga ∀n ≥ N, |S_n - S| kurang dari ε). Jika {S_n} divergen, deret dikatakan divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis rumus S_n = ∑_{k=1}^{n} a_k. 2) Cari lim_{n→∞} S_n dengan teknik limit barisan (Buku 29). 3) Jika limit berhingga S ada, simpulkan konvergen ke S; jika tidak, simpulkan divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=1}^{∞} (1/k - 1/(k+1)) memiliki S_n = 1 - 1/(n+1), sehingga lim_{n→∞} S_n = 1 (konvergen ke 1). Deret ∑_{k=1}^{∞} 1 memiliki S_n = n → ∞ (divergen). Latihan: Tentukan kekonvergenan deret yang jumlah parsialnya S_n = (3n² + 1)/(n² + 2n) dan sebutkan jumlahnya jika konvergen. Kunci: lim_{n→∞} S_n = 3, sehingga deret konvergen dengan jumlah 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal kriteria Cauchy untuk deret diuraikan mendalam pada Buku 39 (Landasan Formal Kekonvergenan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori limit barisan Buku 29 secara langsung sebagai definisi inti Buku 30. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari lim_{n→∞} a_n lalu menyimpulkan nilai limit itu sebagai jumlah deret.</p>

  </details>

  <details>
  <summary><h3>B. Deret teleskopik sebagai contoh definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan deret teleskopik melalui dekomposisi pecahan parsial atau sifat logaritma, lalu menentukan jumlah eksaknya dari limit jumlah parsial S_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali pola saling hapus beruntun (b_k - b_{k+1}) atau (b_k - b_{k+2}) pada S_n</li>
    <li>Memakai pecahan parsial untuk ekspresi rasional seperti 1/(k(k+2)) atau 1/(k² - 1)</li>
    <li>Menjaga suku-suku sisa di awal dan di akhir agar tidak salah mencoret pada S_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret teleskopik ∑_{k=1}^{∞} (b_k - b_{k+1}), jumlah parsialnya S_n = b_1 - b_{n+1}. Deret konvergen jika dan hanya jika lim_{n→∞} b_{n+1} = L ada dan berhingga, dengan jumlah b_1 - L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urai a_k menjadi selisih dua suku bergeser (misal dengan pecahan parsial). 2) Tulis 4 suku awal dan 3 suku akhir pada S_n untuk melihat pola pencoretan secara eksplisit. 3) Hitung lim_{n→∞} S_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} 2/(k(k+2)) = ∑_{k=1}^{∞} (1/k - 1/(k+2)). S_n = (1 - 1/3) + (1/2 - 1/4) + (1/3 - 1/5) + ... + (1/(n-1) - 1/(n+1)) + (1/n - 1/(n+2)) = 1 + 1/2 - 1/(n+1) - 1/(n+2). Limitnya = 3/2. Latihan: Hitung jumlah deret teleskopik ∑_{k=1}^{∞} ln(k/(k+1)) atau buktikan divergensinya. Kunci: S_n = ∑ (ln k - ln(k+1)) = -ln(n+1) → -∞, sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup dekomposisi pecahan parsial faktor linear tak berulang atau selisih logaritma/akar sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh non-geometri pertama yang dapat dihitung eksak langsung dari definisi Subbab 3A. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret semua suku kecuali suku pertama dan terakhir pada lompatan indeks 2 (misal 1/k - 1/(k+2)), padahal ada dua suku awal dan dua suku akhir yang tersisa.</p>

  </details>

  <details>
  <summary><h3>C. Deret harmonik: contoh divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan divergensi deret harmonik ∑_{k=1}^{∞} 1/k melalui pengelompokan suku berpangkat dua (bukti Oresme) dan memahami mengapa contoh ini krusial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi pengelompokan Oresme: 1 + 1/2 + (1/3 + 1/4) + (1/5 + 1/6 + 1/7 + 1/8) + ...</li>
    <li>Menunjukkan bahwa setiap kelompok bernilai lebih dari 1/2 sehingga S_{2^m} ≥ 1 + m/2 → ∞</li>
    <li>Makna konseptual: laju menuju nol sebesar 1/k masih terlalu lambat untuk konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret harmonik H = ∑_{k=1}^{∞} 1/k memenuhi S_{2^m} ≥ 1 + m/2 untuk setiap bilangan bulat m ≥ 0. Karena lim_{m→∞} S_{2^m} = ∞, deret harmonik divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan suku dari 2^{j-1}+1 sampai 2^j (ada 2^{j-1} suku). 2) Ganti setiap suku dengan suku terkecil di kelompoknya yaitu 1/2^j. 3) Jumlahkan batas bawah 1/2 untuk menyimpulkan S_{2^m} tak terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S_4 = 1 + 1/2 + (1/3 + 1/4) lebih dari 1 + 1/2 + (1/4 + 1/4) = 2; S_8 lebih dari 2,5; secara umum untuk mencapai jumlah parsial di atas 100 hanya perlu sekitar e^{100} suku, lambat namun pasti menuju tak hingga. Latihan: Buktikan bahwa deret ∑_{k=1}^{∞} 1/(2k) juga divergen dengan mengaitkannya pada deret harmonik. Kunci: Jumlah parsialnya ½ S_n → ∞, sehingga divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti divergensi memakai integral ∫_1^∞ (1/x) dx ditunda ke Bab 6 (Subbab 6D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh tandingan paling terkenal bahwa lim a_n = 0 tidak menjamin konvergensi (Bab 5) dan menjadi tolok ukur Uji Perbandingan (Bab 7-9). Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka deret harmonik konvergen karena pertumbuhan jumlah parsialnya sangat lambat saat diuji dengan kalkulator (misal S_{1000} ≈ 7,49).</p>

  </details>

  <details>
  <summary><h3>D. Sifat dasar: suku dan jumlah parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis hubungan timbal balik antara keterbatasan {S_n} pada deret suku tak negatif dan kekonvergenannya (Teorema Kemonotonan Jumlah Parsial).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a_k ≥ 0 untuk semua k, maka barisan {S_n} monoton naik (S_{n+1} ≥ S_n)</li>
    <li>Penerapan Teorema Kekonvergenan Monoton (Buku 29): deret suku tak negatif konvergen jika dan hanya jika {S_n} terbatas di atas</li>
    <li>Mengapa deret suku tak negatif hanya punya dua nasib: konvergen ke suatu nilai atau divergen ke +∞ (tak pernah berayun)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a_k ≥ 0 untuk semua k ≥ 1, maka S_1 ≤ S_2 ≤ S_3 ≤ ...; oleh karena itu ∑ a_k konvergen jika dan hanya jika terdapat M ∈ ℝ sehingga S_n ≤ M untuk semua n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah semua suku a_k ≥ 0. 2) Jika ya, cukup buktikan ada batas atas konstan M bagi S_n untuk menjamin konvergensi (atau buktikan S_n tak terbatas untuk divergensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} 1/k!, karena k! ≥ 2^{k-1} untuk k ≥ 1, maka S_n ≤ ∑_{k=1}^{n} (1/2)^{k-1} kurang dari 2. Karena suku positif dan S_n terbatas di atas oleh 2, deret pasti konvergen (meski tanpa rumus tertutup S_n). Latihan: Mengapa deret dengan a_k ≥ 0 tidak mungkin berosilasi seperti 1 - 1 + 1 - 1 + ...? Kunci: Karena S_{n+1} = S_n + a_{n+1} ≥ S_n membentuk barisan monoton naik, sehingga hanya bisa konvergen ke supremumnya atau menuju +∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk deret dengan suku bertanda tetap (atau mulai indeks tertentu bertanda tetap).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Teorema Kemonotonan Buku 29 Bab 4 dengan seluruh teori Uji Perbandingan dan Uji Integral di Bab 6-9. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan prinsip 'terbatas di atas maka konvergen' pada deret yang memiliki suku negatif dan positif bergantian.</p>

  </details>

  <details>
  <summary><h3>E. Deret yang jumlah parsialnya berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi deret yang divergen karena barisan jumlah parsialnya berosilasi (berayun di antara dua nilai atau tak berhingga tanpa menuju satu titik).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa subbarisan indeks genap {S_{2m}} dan indeks ganjil {S_{2m+1}} pada deret berayun</li>
    <li>Contoh deret divergen berayun: ∑ (-1)^k, ∑ cos(kπ/2), dan ∑ (-1)^k (k/(k+1))</li>
    <li>Membedakan ayunan yang meredam menuju satu limit (konvergen, misal deret berganti tanda tertentu) dari ayunan yang tetap lebar (divergen)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika barisan jumlah parsial {S_n} memiliki dua subbarisan dengan limit berbeda (misalnya lim S_{2m} ≠ lim S_{2m+1}), maka lim S_n tidak ada dan deret divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung S_1, S_2, S_3, S_4, S_5, S_6 untuk melihat pola osilasi. 2) Nyatakan S_{2m} dan S_{2m+1} secara terpisah. 3) Tunjukkan limit keduanya berbeda atau tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} sin(kπ/2) = 1 + 0 - 1 + 0 + 1 + 0 - ..., barisan jumlah parsialnya adalah {1, 1, 0, 0, 1, 1, 0, 0, ...} yang berulang tanpa henti (subbarisan S_{4m+1} = 1 dan S_{4m+3} = 0), sehingga divergen. Latihan: Tentukan barisan jumlah parsial ∑_{k=1}^{∞} ((-1)^k + (-1)^{k+1}/2) atau uji apakah ∑_{k=1}^{∞} (-1)^k · 2 konvergen. Kunci: Untuk ∑ (-1)^k · 2, S_{2m} = 0 dan S_{2m-1} = -2, jadi limit tak ada dan deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus deret berganti tanda yang meredam hingga konvergen dipelajari sistematis pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum jenis divergensi (divergen ke ±∞ vs berayun) dan mengantarkan uji suku ke-n pada Bab 5. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Convergence/Divergence of Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua deret yang tidak menuju +∞ atau -∞ pasti konvergen.</p>

  </details>

  <details>
  <summary><h3>F. Membaca definisi pada soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal konseptual yang memadukan definisi jumlah parsial S_n, suku umum a_n, dan penafsiran pernyataan benar-salah tentang kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan kekonvergenan dan jumlah deret jika yang diberikan adalah rumus S_n (bukan a_n)</li>
    <li>Memulihkan a_n dari S_n dan mengecek konsistensi lim a_n = 0 bila S_n konvergen</li>
    <li>Menilai pernyataan benar-salah tentang hubungan {a_n} dan {S_n}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika rumus S_n diberikan langsung, kekonvergenan dan jumlah deret ditentukan oleh lim_{n→∞} S_n, sedangkan suku deretnya diperoleh dari a_1 = S_1 dan a_n = S_n - S_{n-1} (n ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca soal dengan teliti: apakah rumus yang diberikan a_n atau S_n. 2) Jika S_n diberikan, langsung hitung lim_{n→∞} S_n untuk kekonvergenan. 3) Gunakan S_n - S_{n-1} hanya jika ditanya bentuk suku ke-n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika diketahui S_n = 2 - 3/(n+1), maka lim_{n→∞} S_n = 2, sehingga deret konvergen dengan jumlah 2 (jangan mencari ∑ (2 - 3/(n+1))!). Suku umumnya untuk n ≥ 2 adalah a_n = 3/n - 3/(n+1) = 3/(n(n+1)). Latihan: Diketahui S_n = ln((n+1)/n). Apakah deretnya konvergen? Jika ya, berapa jumlahnya dan berapa suku ke-3 (a_3)? Kunci: lim_{n→∞} ln(1 + 1/n) = ln 1 = 0, jadi deret konvergen dengan jumlah 0; a_3 = S_3 - S_2 = ln(4/3) - ln(3/2) = ln(8/9).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi definisi; aturan aljabar kombinasi dua deret dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan penguatan literasi soal sebelum masuk ke sifat aljabar deret konvergen pada Bab 4. Sumber: Stewart, Calculus: Early Transcendentals, 8th ed. (2016), §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan rumus S_n yang diberikan soal ke dalam uji suku ke-n atau uji rasio seolah-olah rumus itu adalah a_n.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Dasar Deret Konvergen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan sifat aljabar yang sah pada deret konvergen (kelinieran, pengubahan atau pengabaian sejumlah berhingga suku awal, serta indeks bergeser) sekaligus membatasi apa yang tidak boleh dilakukan pada deret divergen.</p>

  <details>
  <summary><h3>A. Kelinieran deret konvergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah kombinasi linear dua deret konvergen menggunakan sifat penjumlahan, pengurangan, dan perkalian konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema kelinieran: jika ∑ a_k = A dan ∑ b_k = B konvergen, maka ∑ (c a_k ± d b_k) = c A ± d B</li>
    <li>Bukti singkat melalui sifat limit jumlah parsial C_n = c A_n ± d B_n</li>
    <li>Memecah deret campuran menjadi kombinasi deret geometri atau teleskopik yang dikenal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑_{k=1}^{∞} a_k = A dan ∑_{k=1}^{∞} b_k = B keduanya konvergen di ℝ, maka untuk setiap c, d ∈ ℝ, deret ∑_{k=1}^{∞} (c·a_k + d·b_k) konvergen dan jumlahnya sama dengan c·A + d·B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah ekspresi suku menjadi kombinasi suku-suku yang lebih sederhana. 2) Pastikan masing-masing deret komponennya benar-benar konvergen terlebih dahulu. 3) Hitung jumlah tiap komponen lalu gabungkan secara linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung ∑_{k=1}^{∞} (3/2^k - 5/3^k). Karena ∑ 1/2^k = 1 dan ∑ 1/3^k = 1/2 keduanya deret geometri konvergen, jumlahnya = 3(1) - 5(1/2) = 1/2. Latihan: Hitung jumlah deret ∑_{k=1}^{∞} ((2^k + 3^k)/6^k). Kunci: Pecah menjadi ∑ (1/3)^k + ∑ (1/2)^k = (1/3)/(2/3) + (1/2)/(1/2) = 1/2 + 1 = 3/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk perkalian suku ∑ (a_k b_k) maupun pembagian suku ∑ (a_k / b_k).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas sifat linear berhingga (Subbab 1D) menjadi teorema resmi deret konvergen tak hingga. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan jumlah dua deret konvergen saat melihat perkalian suku ∑ (a_k · b_k).</p>

  </details>

  <details>
  <summary><h3>B. Suku hingga tidak mengubah kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan memanfaatkan fakta bahwa menambah, menghapus, atau mengubah sejumlah berhingga suku awal tidak mengubah status konvergen/divergen suatu deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan jumlah parsial ekor deret T_n = S_n - S_m terhadap jumlah parsial penuh S_n</li>
    <li>Mengapa indeks awal m boleh digeser ke m + K hanya untuk menguji konvergensi</li>
    <li>Peringatan penting: nilai jumlah S berubah bila suku awal diubah, meski status konvergensinya tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat tetap N ≥ 1, deret ∑_{k=1}^{∞} a_k konvergen jika dan hanya jika deret ekor ∑_{k=N+1}^{∞} a_k konvergen. Jika konvergen, ∑_{k=1}^{∞} a_k = S_N + ∑_{k=N+1}^{∞} a_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menguji konvergensi saja, abaikan sejumlah berhingga suku awal yang mengganggu (misal yang bertanda negatif atau berpenyebut nol). 2) Untuk menghitung jumlah eksak, wajib tambahkan kembali jumlah suku awal S_N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=1}^{∞} 1/(k+100) divergen karena merupakan ekor dari deret harmonik setelah membuang 100 suku pertama. Sebaliknya, ∑_{k=3}^{∞} (1/2)^k konvergen dengan jumlah (1/2)^3 / (1 - 1/2) = 1/4 (berbeda dari ∑_{k=0}^{∞} (1/2)^k = 2 karena kehilangan suku k=0, 1, 2 yang berjumlah 7/4). Latihan: Jika diketahui ∑_{k=1}^{∞} 1/k² = π²/6, tentukan nilai ∑_{k=4}^{∞} 1/k². Kunci: π²/6 - (1 + 1/4 + 1/9) = π²/6 - 49/36.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pengubahan atau penghapusan sejumlah BERHINGGA suku, bukan tak hingga suku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sah bagi syarat 'untuk semua k ≥ N' pada Uji Integral (Bab 6) dan Uji Perbandingan (Bab 7). Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ekor deret ∑_{k=3}^{∞} a_k memiliki nilai jumlah yang sama dengan ∑_{k=1}^{∞} a_k.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh pengabaian sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan deret sisa (ekor) R_N = S - S_N serta sifat bahwa R_N → 0 ketika N → ∞ untuk setiap deret konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sisa ke-N: R_N = ∑_{k=N+1}^{∞} a_k = S - S_N</li>
    <li>Pembuktian bahwa ∑ a_k konvergen ke S jika dan hanya jika lim_{N→∞} R_N = 0</li>
    <li>Kaitan konseptual R_N sebagai galat aproksimasi saat deret dipotong hingga suku ke-N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑_{k=1}^{∞} a_k = S konvergen, maka untuk setiap N ≥ 1, sisa ke-N adalah R_N = S - S_N = ∑_{k=N+1}^{∞} a_k, dan lim_{N→∞} R_N = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan S = S_N + R_N. 2) Gunakan sifat lim_{N→∞} S_N = S untuk menyimpulkan lim_{N→∞} R_N = 0. 3) Gunakan R_N untuk menyatakan ukuran galat pemotongan deret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (1/2)^k = 1, jumlah 4 suku pertama S_4 = 15/16, sehingga sisanya R_4 = 1 - 15/16 = 1/16 = ∑_{k=5}^{∞} (1/2)^k; makin besar N, R_N = (1/2)^N → 0. Latihan: Untuk deret ∑_{k=1}^{∞} 1/(k(k+1)) = 1, tentukan rumus eksplisit R_N dan nilai N terkecil agar |R_N| kurang dari 0,01. Kunci: S_N = N/(N+1), sehingga R_N = 1/(N+1); agar 1/(N+1) kurang dari 0,01, perlu N+1 lebih dari 100, jadi N = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran batas atas R_N menggunakan integral dan deret berganti tanda dibahas lebih rinci di Bab 6, 13, dan 19.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan gagasan analisis galat pemotongan yang akan dipakai pada Subbab 6E, 13E, dan Bab 19. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira R_N = 0 untuk N yang besar tetapi berhingga, padahal R_N hanya mendekati nol saat N → ∞.</p>

  </details>

  <details>
  <summary><h3>D. Sifat yang tidak boleh dipindahkan ke deret divergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali jebakan aljabar ketika sifat kelinieran diterapkan pada penjumlahan atau selisih yang melibatkan deret divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus Konvergen + Divergen = pasti Divergen (pembuktian dengan kontradiksi)</li>
    <li>Kasus Divergen + Divergen = bisa Konvergen maupun Divergen (tak dapat dipastikan langsung)</li>
    <li>Kasus c · Divergen untuk c ≠ 0 tetap Divergen, sedangkan c = 0 menghasilkan 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑ a_k konvergen dan ∑ b_k divergen, maka ∑ (a_k + b_k) pasti divergen. Namun jika ∑ a_k dan ∑ b_k keduanya divergen, ∑ (a_k + b_k) dapat konvergen maupun divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika salah satu komponen konvergen dan lainnya divergen, langsung simpulkan jumlahnya divergen. 2) Jika keduanya divergen, gabungkan sukunya ke dalam satu pecahan atau satu bentuk aljabar sebelum menguji konvergensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} (1/2^k + 1/k) pasti divergen karena ∑ 1/2^k konvergen dan ∑ 1/k divergen. Sebaliknya, ∑_{k=1}^{∞} (1/k - 1/(k+1)) adalah selisih dua deret divergen yang setelah digabung menjadi 1/(k(k+1)) ternyata konvergen ke 1. Latihan: Tentukan status kekonvergenan ∑_{k=1}^{∞} (1/3^k + (-1)^k) dan ∑_{k=1}^{∞} ((1 + 1/k) - 1). Kunci: Pertama divergen (konvergen + divergen); kedua = ∑ 1/k divergen (divergen - divergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perkalian Cauchy dua deret.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan logika ∞ - ∞ = 0 sebelum mempelajari Uji Divergensi di Bab 5. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Convergence/Divergence of Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa jumlah dua deret divergen pasti divergen, atau selisih dua deret divergen pasti nol.</p>

  </details>

  <details>
  <summary><h3>E. Sifat kelinieran pada deret yang berindeks bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan dua deret konvergen yang memiliki batas indeks awal berbeda dengan menyelaraskan indeksnya secara tepat sebelum menerapkan kelinieran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan batas bawah indeks dua deret dengan mengeluarkan suku awal atau menggeser indeks</li>
    <li>Menggabungkan ∑_{k=1}^{∞} a_k + ∑_{k=3}^{∞} b_k secara aman</li>
    <li>Memverifikasi kesamaan dua suku pertama hasil gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjumlahkan ∑_{k=m}^{∞} a_k dan ∑_{k=p}^{∞} b_k (keduanya konvergen, misal p lebih dari m), keluarkan (p - m) suku awal dari deret pertama menjadi ∑_{k=m}^{p-1} a_k + ∑_{k=p}^{∞} (a_k + b_k), atau geser indeks deret kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan batas bawah kedua sigma. 2) Samakan batas bawah melalui pelepasan suku awal atau substitusi indeks j = k - (p - m). 3) Terapkan kelinieran pada bagian sigma yang indeksnya sudah identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung ∑_{k=1}^{∞} (1/2)^k + ∑_{k=0}^{∞} (1/3)^k. Keluarkan suku k=0 dari deret kedua (= 1), sehingga menjadi 1 + ∑_{k=1}^{∞} ((1/2)^k + (1/3)^k) = 1 + 1 + 1/2 = 5/2. Latihan: Gabungkan ∑_{k=1}^{∞} 1/2^k - ∑_{k=2}^{∞} 1/2^{k-1} ke dalam satu sigma mulai k = 1 dengan menggeser indeks deret kedua. Kunci: Geser j = k - 1 pada deret kedua menjadi ∑_{j=1}^{∞} 1/2^j, sehingga selisihnya ∑_{k=1}^{∞} (1/2^k - 1/2^k) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penggeseran indeks bilangan bulat konstan pada deret konvergen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterampilan teknis penyelarasan indeks yang krusial bagi Deret Pangkat dan Deret Taylor (Buku 31-32). Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Series - The Basics.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggabungkan isi dua sigma berindeks awal berbeda tanpa mengeluarkan suku lebihnya atau menggeser rumus sukunya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Syarat Keharusan: Batas Suku ke-n Menuju Nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan Uji Divergensi (syarat perlu konvergensi: lim a_n = 0), menjelaskan kontraposisinya dengan tepat, dan menegaskan mengapa uji ini tidak pernah dapat membuktikan kekonvergenan.</p>

  <details>
  <summary><h3>A. Pernyataan uji divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Syarat Perlu Konvergensi dan kontraposisinya (Uji Divergensi / Uji Suku ke-n) secara logis dan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema: jika ∑_{k=1}^{∞} a_k konvergen, maka lim_{k→∞} a_k = 0 (dibuktikan lewat a_k = S_k - S_{k-1} → S - S = 0)</li>
    <li>Kontraposisi (Uji Divergensi): jika lim_{k→∞} a_k ≠ 0 atau tidak ada, maka ∑_{k=1}^{∞} a_k pasti divergen</li>
    <li>Peringatan logika: konvers pernyataan ('jika lim a_k = 0 maka konvergen') adalah SALAH</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑_{k=1}^{∞} a_k konvergen, maka lim_{k→∞} a_k = 0. Secara ekuivalen (Uji Divergensi): jika lim_{k→∞} a_k ≠ 0 atau limit tersebut tidak ada, maka ∑_{k=1}^{∞} a_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung lim_{k→∞} a_k. 2) Jika hasilnya bukan 0 atau limitnya tidak ada, langsung simpulkan deret DIVERGEN berdasarkan Uji Divergensi. 3) Jika hasilnya 0, nyatakan Uji Divergensi TIDAK MENENTUKAN dan lanjut ke uji lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena lim_{k→∞} S_k - S_{k-1} = S - S = 0 untuk setiap deret konvergen, deret ∑_{k=1}^{∞} k/(2k+1) memiliki lim a_k = 1/2 ≠ 0, sehingga pasti divergen. Latihan: Tunjukkan bahwa ∑_{k=1}^{∞} (1 + 1/k)^k divergen. Kunci: lim_{k→∞} (1 + 1/k)^k = e ≠ 0, sehingga divergen oleh Uji Divergensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai penyaring awal divergensi; jika lim a_k = 0, uji ini berhenti dan diserahkan ke Bab 6-15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang penyaring nomor satu pada peta keputusan uji deret (Bab 12). Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'konvergen karena lim a_n = 0' atau kebalikannya mengira jika lim a_n = 0 maka uji gagal membuktikan apa pun secara permanen.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan pada deret dengan suku tak menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Uji Divergensi pada berbagai deret rasional, eksponensial, akar, dan trigonometri yang limit sukunya tidak nol atau tak terhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung limit suku bentuk rasional (derajat pembilang ≥ derajat penyebut)</li>
    <li>Mengenali bentuk limit e, bentuk tak tentu 1^∞, serta suku trigonometri seperti sin(k) atau cos(1/k)</li>
    <li>Menyimpulkan divergensi seketika tanpa perlu membuang waktu pada uji rasio atau integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pembilang dan penyebut fungsi rasional P(k)/Q(k) berderajat sama, lim_{k→∞} a_k sama dengan rasio koefisien pangkat tertinggi (≠ 0), sehingga ∑ P(k)/Q(k) pasti divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi lim_{k→∞} a_k memakai aturan L'Hôpital, pembagian pangkat tertinggi, atau sifat fungsi. 2) Pastikan hasilnya ≠ 0 atau tak ada. 3) Tulis kesimpulan divergen beserta nilai limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} cos(1/k), saat k → ∞, 1/k → 0 sehingga cos(1/k) → cos(0) = 1 ≠ 0; deret divergen! Demikian pula ∑_{k=1}^{∞} k / √(k² + 1) memiliki lim a_k = 1 ≠ 0, divergen. Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} (3k² - 1)/(2k² + 5k) dan ∑_{k=1}^{∞} arctan(k). Kunci: Pertama memiliki lim = 3/2 ≠ 0 (divergen); kedua memiliki lim = π/2 ≠ 0 (divergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku yang melibatkan fungsi tak kontinu kecuali pada titik-titik bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah kejelian menghitung limit dari Buku 29 sebelum melangkah ke kasus ambigu lim a_k = 0 di Subbab 5C. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Convergence/Divergence of Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cos(1/k) menuju 0 karena 1/k menuju 0 (lupa bahwa cos(0) = 1).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa suku menuju nol belum cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara analitis dan melalui contoh tandingan mengapa syarat lim a_k = 0 hanyalah syarat perlu, bukan syarat cukup bagi konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan dua deret yang sama-sama memiliki lim a_k = 0: ∑ 1/k (divergen) vs ∑ 1/k² (konvergen)</li>
    <li>Contoh lain dengan lim a_k = 0 namun divergen: ∑ 1/√k dan ∑ 1/(k ln k)</li>
    <li>Analogi kesalahan logika P → Q tidak ekuivalen dengan Q → P</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan (lim_{k→∞} a_k = 0) TIDAK menjamin ∑ a_k konvergen. Contoh tandingan standar: a_k = 1/k memenuhi lim 1/k = 0, tetapi ∑_{k=1}^{∞} 1/k = +∞ (divergen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika mendapati lim_{k→∞} a_k = 0, tulis eksplisit: 'Uji Divergensi tidak memberikan kesimpulan (inconclusive)'. 2) Lanjutkan ke uji lain (Uji Integral, Perbandingan, Rasio, Akar, atau Kebergantian).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=1}^{∞} 1/√k memiliki suku menuju 0, tetapi jumlah parsialnya memenuhi S_n ≥ n · (1/√n) = √n → ∞, sehingga divergen. Latihan: Berikan satu contoh deret konvergen dan satu contoh deret divergen yang sama-sama memenuhi lim_{k→∞} a_k = 0, lalu jelaskan mengapa Uji Divergensi tidak membedakannya. Kunci: Contoh konvergen ∑ 1/k² atau ∑ 1/2^k; contoh divergen ∑ 1/k atau ∑ 1/√k. Uji Divergensi hanya mendeteksi kegagalan suku menuju 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal konvergensi ∑ 1/k² ditangguhkan ke Bab 6 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun kesadaran logika implikasi agar pembaca tidak terjebak kesalahan terbesar dalam bab deret (Bab 16A). Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan 'deret konvergen menurut Uji Divergensi karena lim a_k = 0'.</p>

  </details>

  <details>
  <summary><h3>D. Uji divergensi pada deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Uji Divergensi pada deret yang memuat faktor (-1)^k atau sin/cos berayun ketika besar suku |a_k| tidak menuju nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika lim_{k→∞} |a_k| ≠ 0 atau tidak ada, maka lim_{k→∞} a_k tidak mungkin 0</li>
    <li>Mengenali suku (-1)^k b_k dengan lim b_k = c ≠ 0 yang berosilasi antara +c dan -c</li>
    <li>Membedakan dari deret berganti tanda konvergen yang b_k-nya menuju 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan sifat limit nilai mutlak: lim_{k→∞} a_k = 0 jika dan hanya jika lim_{k→∞} |a_k| = 0. Oleh karena itu, jika lim_{k→∞} |a_k| ≠ 0 (atau tak ada), maka ∑ a_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada deret berganti tanda ∑ (-1)^k b_k, periksa lim_{k→∞} b_k terlebih dahulu. 2) Jika lim b_k ≠ 0, simpulkan deret divergen tanpa perlu memeriksa kemenurunan b_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k · (k/(k+1)), karena |a_k| = k/(k+1) → 1 ≠ 0, suku a_k berosilasi mendekati +1 dan -1 sehingga lim a_k tidak ada; deret divergen oleh Uji Divergensi. Latihan: Ujilah ∑_{k=1}^{∞} (-1)^{k+1} · √k / (√k + 2). Kunci: |a_k| = √k/(√k+2) → 1 ≠ 0, sehingga lim a_k tidak ada dan deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus saat lim |a_k| = 0 pada deret berganti tanda diserahkan ke Bab 13 (Uji Kebergantian).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat perlu ke kasus deret bertanda campuran sebelum masuk ke uji deret positif Bab 6-11 dan deret alternatif Bab 13. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Alternating Series Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa kemenurunan b_k pada Uji Kebergantian tanpa menyadari bahwa lim b_k = 1 ≠ 0 sehingga deret sudah pasti divergen.</p>

  </details>

  <details>
  <summary><h3>E. Langkah pertama yang wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pemeriksaan lim_{k→∞} a_k = 0 sebagai langkah diagnostik pertama pada setiap soal uji konvergensi sebelum memilih uji lanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa memeriksa lim a_k di awal menghemat waktu dan mencegah penerapan uji lain yang keliru</li>
    <li>Mengintegrasikan pemeriksaan awal ke alur kerja standar analisis deret</li>
    <li>Contoh soal yang tampak rumit bagi uji perbandingan tetapi selesai 1 baris lewat Uji Divergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur baku: untuk setiap ∑ a_k, langkah 1 selalu memeriksa apakah lim_{k→∞} a_k = 0. Hanya jika syarat ini terpenuhi (atau perlu ditelusuri lebih lanjut), barulah uji khusus Bab 6-15 digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati perilaku asimtotik suku ke-k secara cepat. 2) Jika terlihat tidak menuju nol, buktikan dengan limit dan hentikan analisis (divergen). 3) Jika menuju nol, catat sebagai sinyal lanjut ke peta uji (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (k^2 + 1) / (k^2 + 100k), jangan langsung memakai Uji Banding Batas dengan 1; cukup hitung lim a_k = 1 ≠ 0 dan simpulkan divergen dalam satu langkah. Latihan: Dari ketiga deret (i) ∑ k/e^k, (ii) ∑ e^k/k^2, (iii) ∑ ln(k)/(k+1), manakah yang langsung gugur oleh Uji Divergensi? Kunci: (ii) gugur karena e^k/k^2 → ∞ ≠ 0; sedangkan (i) → 0 dan (iii) → 0 memerlukan uji lanjutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan prioritas di antara uji integral, banding, rasio, dan akar (dibahas penuh pada Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi Bab 1-5 dan membuka rangkaian uji konvergensi deret positif yang dimulai dengan Uji Integral di Bab 6. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan Uji Integral atau Uji Banding pada deret yang sukunya tidak menuju nol, sehingga membuang waktu atau membuat kesalahan asumsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Uji Integral dan Kaitannya dengan Buku 12</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan kekonvergenan deret suku positif dengan integral tak wajar (Buku 12) melalui Uji Integral, termasuk syarat berlaku, bukti geometris jumlah Riemann, serta taksiran galat sisa R_N.</p>

  <details>
  <summary><h3>A. Syarat berlakunya uji integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi tiga syarat wajib fungsi f(x) agar Uji Integral sah diterapkan pada deret ∑_{k=N}^{∞} a_k dengan a_k = f(k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat mutlak pada selang [N, ∞): f(x) kontinu, f(x) positif (atau tak negatif), dan f(x) monoton turun (f'(x) ≤ 0)</li>
    <li>Menggunakan uji turunan pertama f'(x) kurang dari atau sama dengan 0 untuk membuktikan kemenurunan f(x) pada x ≥ N</li>
    <li>Mengapa fungsi tidak harus turun sejak x = 1, cukup untuk semua x ≥ N dengan suatu N ∈ ℕ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan a_k = f(k) untuk semua bilangan bulat k ≥ N. Uji Integral mensyaratkan pada [N, ∞) fungsi f bersifat: (1) kontinu, (2) positif (f(x) &gt; 0), dan (3) monoton turun (f(x₁) ≥ f(x₂) bila x₁ kurang dari x₂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti k dengan variabel real x untuk membentuk f(x). 2) Periksa kekontinuan dan kepositifan f(x) pada [N, ∞). 3) Hitung f'(x) dan tentukan nilai N sehingga f'(x) ≤ 0 untuk semua x ≥ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} k / e^k, pilih f(x) = x e^{-x}. Fungsi ini kontinu dan positif di [1, ∞). Turunannya f'(x) = (1 - x)e^{-x} ≤ 0 untuk x ≥ 1, sehingga ketiga syarat terpenuhi sejak N = 1. Untuk ∑ ln(k)/k, f'(x) = (1 - ln x)/x² ≤ 0 untuk x ≥ e ≈ 2,72, sehingga syarat terpenuhi mulai N = 3. Latihan: Tentukan nilai bilangan bulat terkecil N sehingga f(x) = x / (x² + 4) memenuhi ketiga syarat Uji Integral pada [N, ∞). Kunci: f'(x) = (4 - x²)/(x² + 4)² ≤ 0 saat x ≥ 2, jadi N = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi yang berosilasi seperti sin²(πx)/x² atau f(x) yang tidak monoton turun tidak boleh langsung diuji dengan Uji Integral.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan materi integral tak wajar dari Buku 12 dengan deret tak hingga Buku 30 sebelum menyatakan kesetaraan uji di Subbab 6B. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung integral ∫_1^∞ f(x) dx tanpa memeriksa apakah f(x) benar-benar turun (misal pada x/(x²+100) yang masih naik hingga x = 10).</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan uji dan arti kesetaraannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Uji Integral secara tepat dan memahami bahwa integral tak wajar hanya menentukan status konvergen/divergen, bukan nilai jumlah deretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan resmi: ∑_{k=N}^{∞} f(k) dan ∫_N^∞ f(x) dx keduanya bersama-sama konvergen atau bersama-sama divergen</li>
    <li>Mengapa nilai lim_{b→∞} ∫_N^b f(x) dx tidak sama dengan jumlah deret ∑_{k=N}^{∞} f(k)</li>
    <li>Menafsirkan selisih antara luas kurva integral dan jumlah persegi panjang deret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f kontinu, positif, dan turun pada [N, ∞) dengan a_k = f(k), maka: (1) Jika ∫_N^∞ f(x) dx konvergen, maka ∑_{k=N}^{∞} a_k konvergen; (2) Jika ∫_N^∞ f(x) dx divergen, maka ∑_{k=N}^{∞} a_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ketiga syarat Subbab 6A terpenuhi. 2) Hitung integral tak wajar lim_{b→∞} ∫_N^b f(x) dx. 3) Jika nilai limit berhingga ada, simpulkan deret konvergen (tanpa menyamakan jumlah deret dengan nilai integral); jika limit tak hingga, simpulkan divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} 1/(k² + 1), f(x) = 1/(x²+1) kontinu, positif, dan turun di [1, ∞). Nilai ∫_1^∞ dx/(x²+1) = lim_{b→∞} [arctan x]_1^b = π/2 - π/4 = π/4 (konvergen), sehingga deret konvergen (namun jumlah deretnya bukan π/4, melainkan sekitar 1,0767). Latihan: Ujilah ∑_{k=2}^{∞} 1/(k ln k) dengan Uji Integral. Kunci: ∫_2^∞ dx/(x ln x) = lim_{b→∞} [ln(ln x)]_2^b = +∞, sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fungsi yang tak memiliki antiturunan elementer (untuk itu digunakan Uji Perbandingan di Bab 7-8).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan syarat Subbab 6A dan mengantarkan bukti visual luas persegi panjang di Subbab 6C. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa jumlah deret ∑_{k=1}^{∞} 1/k² sama dengan ∫_1^∞ (1/x²) dx = 1 (padahal nilai eksak deretnya adalah π²/6 ≈ 1,6449).</p>

  </details>

  <details>
  <summary><h3>C. Bukti pengantar lewat persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan Uji Integral secara geometris dengan mengapit jumlah parsial deret di antara jumlah Riemann kiri (batas atas) dan jumlah Riemann kanan (batas bawah) fungsi monoton turun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi jumlah Riemann kanan: ∑_{k=N+1}^{n} f(k) ≤ ∫_N^n f(x) dx</li>
    <li>Konstruksi jumlah Riemann kiri: ∫_N^{n+1} f(x) dx ≤ ∑_{k=N}^{n} f(k)</li>
    <li>Menyimpulkan keterbatasan dan kemenotonan barisan jumlah parsial S_n dari ketaksamaan integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f positif dan turun pada [N, ∞): ∑_{k=N+1}^{n} f(k) ≤ ∫_N^n f(x) dx ≤ ∑_{k=N}^{n-1} f(k), atau S_n ≤ f(N) + ∫_N^n f(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada tiap selang [k-1, k] lebar 1, karena f turun maka f(k) ≤ f(x) ≤ f(k-1). 2) Integralkan dari N sampai n untuk memperoleh batas atas S_n dalam bentuk integral. 3) Integralkan pada [k, k+1] untuk memperoleh batas bawah S_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = 1/x², luas persegi panjang kanan di [1, 2], [2, 3], ..., [n-1, n] memberi 1/4 + 1/9 + ... + 1/n² ≤ ∫_1^n (1/x²) dx = 1 - 1/n kurang dari 1, sehingga S_n = 1 + (1/4 + ... + 1/n²) kurang dari 2 untuk semua n; karena S_n monoton naik dan terbatas di atas, deret konvergen. Latihan: Jelaskan batas bawah ∫_1^{n+1} (1/x) dx ≤ 1 + 1/2 + ... + 1/n untuk membuktikan divergensi deret harmonik. Kunci: ∫_1^{n+1} (1/x) dx = ln(n+1) ≤ S_n; karena ln(n+1) → ∞, maka S_n → ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti menggunakan sifat integral Riemann pada fungsi kontinu monoton turun (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan pembuktian bagi rumus taksiran sisa R_N pada Subbab 6E. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §9.2; OpenStax Calculus Vol. 2 (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah ketaksamaan jumlah Riemann kiri dan kanan sehingga batas atas dan batas bawah terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Uji integral pada deret harmonik dan deret p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan kekonvergenan seluruh keluarga deret-p (∑ 1/k^p) dan deret harmonik secara lengkap melalui evaluasi integral ∫_1^∞ x^{-p} dx.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus p = 1: ∫_1^∞ (1/x) dx = [ln x]_1^∞ = ∞ (divergen)</li>
    <li>Kasus p ≠ 1: ∫_1^∞ x^{-p} dx = lim_{b→∞} (b^{1-p} - 1)/(1 - p) yang konvergen ke 1/(p-1) bila p &gt; 1 dan divergen bila p kurang dari 1</li>
    <li>Generalisasi ke deret logaritmik ∑ 1/(k (ln k)^p)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret-p ∑_{k=1}^{∞} 1/k^p konvergen jika p &gt; 1 dan divergen jika p ≤ 1. Demikian pula ∑_{k=2}^{∞} 1/(k (ln k)^p) konvergen jika p &gt; 1 dan divergen jika p ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa nilai p pada bentuk 1/k^p (untuk p ≤ 0 bahkan langsung gugur oleh Uji Divergensi). 2) Untuk p &gt; 0, gunakan hasil integral ∫_1^∞ x^{-p} dx. 3) Terapkan substitusi u = ln x untuk keluarga 1/(k (ln k)^p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} 1/k^{3/2} konvergen karena ∫_1^∞ x^{-3/2} dx = [-2x^{-1/2}]_1^∞ = 2 (berhingga). Sebaliknya ∑_{k=2}^{∞} 1/(k (ln k)^2) konvergen karena ∫_2^∞ dx/(x (ln x)^2) = [-1/ln x]_2^∞ = 1/ln 2. Latihan: Ujilah kekonvergenan ∑_{k=2}^{∞} 1/(k √(ln k)) menggunakan Uji Integral. Kunci: p = 1/2 ≤ 1 pada u = ln x -> ∫_2^∞ u^{-1/2} du = [2√(ln x)]_2^∞ = +∞, sehingga divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan deret-p menggunakan Uji Integral; daftar lengkap terapan deret-p sebagai pembanding ada di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti formal bagi Bab 9 (Uji pangkat p) sekaligus menutup bukti kedua divergensi deret harmonik. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengintegralkan x^{-1} sebagai x^0 / 0 alih-alih ln x, atau lupa membalik tanda eksponen (1 - p) saat p &gt; 1.</p>

  </details>

  <details>
  <summary><h3>E. Taksiran sisa lewat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir galat pemotongan R_N = S - S_N dan batas apit nilai jumlah deret S menggunakan ketaksamaan integral pada ekor deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus batas apit sisa: ∫_{N+1}^∞ f(x) dx ≤ R_N ≤ ∫_N^∞ f(x) dx</li>
    <li>Rumus batas apit jumlah total: S_N + ∫_{N+1}^∞ f(x) dx ≤ S ≤ S_N + ∫_N^∞ f(x) dx</li>
    <li>Menentukan jumlah suku N minimal agar galat aproksimasi R_N kurang dari toleransi ε yang diminta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑_{k=1}^{∞} a_k = S konvergen dan f memenuhi syarat Uji Integral pada [N, ∞), maka sisa R_N = ∑_{k=N+1}^{∞} a_k memenuhi ∫_{N+1}^∞ f(x) dx ≤ R_N ≤ ∫_N^∞ f(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk mencari batas galat saat memakai S_N, hitung I(N) = ∫_N^∞ f(x) dx sehingga R_N ≤ I(N). 2) Untuk mencari N agar galat kurang dari ε, selesaikan I(N) kurang dari ε. 3) Untuk menaksir S lebih akurat, ambil rata-rata batas bawah dan batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} 1/k³, R_N ≤ ∫_N^∞ x^{-3} dx = 1/(2N²). Jika N = 10, galatnya kurang dari atau sama dengan 1/200 = 0,005; lebih tepatnya S_{10} + 1/(2·11²) ≤ S ≤ S_{10} + 1/(2·10²). Latihan: Berapa banyak suku N yang diperlukan agar aproksimasi S_N untuk ∑_{k=1}^{∞} 1/k^4 memiliki galat R_N kurang dari 0,001? Kunci: R_N ≤ ∫_N^∞ x^{-4} dx = 1/(3N³) kurang dari 0,001 -> N³ &gt; 1000/3 ≈ 333,3 -> N ≥ 7 (karena 7³ = 343).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk deret positif yang memenuhi syarat Uji Integral.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep sisa R_N (Subbab 4C) dengan perhitungan numerik praktis yang akan diperdalam pada Bab 19. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ∫_{N+1}^∞ f(x) dx sebagai batas atas galat R_N alih-alih batas bawah, sehingga berisiko melampaui toleransi galat.</p>

  </details>

  <details>
  <summary><h3>F. Pilihan antara uji integral dan uji lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menimbang kapan Uji Integral efektif dipakai dan kapan lebih bijak memilih Uji Perbandingan, Uji Rasio, atau Uji Akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Integral unggul saat suku memuat ln k atau bentuk yang mudah diintegralkan dengan substitusi/parsial (seperti 1/(k ln k) atau k e^{-k²})</li>
    <li>Uji Integral tidak praktis saat suku memuat faktorial k! atau akar/polinomial rumit yang susah diintegralkan</li>
    <li>Strategi beralih ke Uji Perbandingan bila antiturunan f(x) tidak elementer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria keputusan: gunakan Uji Integral jika f(x) elementer dan mudah diintegralkan (khususnya bentuk ln x / x atau x e^{-x²}); hindari jika f(x) memuat k! atau (-1)^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati bentuk a_k: apakah mengandung fungsi mudah diintegralkan? 2) Jika tidak mengandung antiturunan elementer (misal 1/(k³ + k + 1) atau e^{-k²}), langsung tinggalkan Uji Integral dan pindah ke Uji Perbandingan atau Rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=2}^{∞} 1/(k (ln k)³) sangat ideal untuk Uji Integral (substitusi u = ln x), sedangkan ∑_{k=1}^{∞} 1/(k³ + 2k + 5) jauh lebih cepat diselesaikan dengan Uji Perbandingan Batas terhadap 1/k³. Latihan: Pilih uji terbaik di antara Uji Integral, Uji Rasio, dan Uji Banding untuk (i) ∑ k e^{-k²} dan (ii) ∑ 2^k / k!. Kunci: (i) Uji Integral (substitusi u = x²); (ii) Uji Rasio (memuat faktorial k!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan lengkap seluruh uji disajikan pada peta keputusan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan kesadaran efisiensi memilih metode sebelum masuk ke Uji Perbandingan pada Bab 7. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Integral Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan integrasi pecahan parsial yang sangat panjang pada fungsi rasional seperti 1/(k^5 + k^2 + 1) padahal Uji Banding Batas hanya butuh 2 baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Perbandingan untuk Deret Nilai Positif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Uji Perbandingan Langsung (Direct Comparison Test) untuk deret bersuku tak negatif, mencakup pembuktian arah konvergen dan divergen, pemilihan deret pembanding, serta penyusunan ketaksamaan yang sah.</p>

  <details>
  <summary><h3>A. Pernyataan dua arah uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan membuktikan kedua arah Uji Perbandingan Langsung bagi deret suku tak negatif secara presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah konvergensi: jika 0 ≤ a_k ≤ b_k untuk k ≥ N dan ∑ b_k konvergen, maka ∑ a_k konvergen</li>
    <li>Arah divergensi: jika a_k ≥ b_k ≥ 0 untuk k ≥ N dan ∑ b_k divergen, maka ∑ a_k divergen</li>
    <li>Mengapa kedua arah wajib memenuhi a_k ≥ 0 dan b_k ≥ 0 (tak negatif) sejak indeks N tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 0 ≤ a_k ≤ b_k untuk semua k ≥ N. (1) Jika ∑_{k=N}^{∞} b_k konvergen, maka ∑_{k=N}^{∞} a_k konvergen. (2) Jika ∑_{k=N}^{∞} a_k divergen, maka ∑_{k=N}^{∞} b_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan a_k ≥ 0 dan b_k ≥ 0 untuk semua k ≥ N. 2) Tentukan dugaan akhir (konvergen atau divergen) dari suku dominan. 3) Jika menduga konvergen, cari pembanding LEBIH BESAR (a_k ≤ b_k) yang konvergen; jika menduga divergen, cari pembanding LEBIH KECIL (a_k ≥ b_k) yang divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} 1/(k² + 1), karena 0 kurang dari 1/(k²+1) ≤ 1/k² dan ∑ 1/k² konvergen, maka ∑ 1/(k²+1) konvergen. Sebaliknya untuk ∑_{k=2}^{∞} 1/(k - 1), karena 1/(k-1) ≥ 1/k &gt; 0 dan ∑ 1/k divergen, maka ∑ 1/(k-1) divergen. Latihan: Mengapa ketaksamaan 1/(k² - 1) ≥ 1/k² tidak bisa dipakai untuk menyimpulkan ∑_{k=2}^{∞} 1/(k² - 1) divergen atau konvergen? Kunci: Karena ∑ 1/k² konvergen; lebih besar dari deret konvergen tidak memberikan kesimpulan apa pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk deret bertanda tetap tak negatif; deret berganti tanda dibahas di Bab 13-15.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Teorema Kemonotonan Jumlah Parsial (Subbab 3D) dan menjadi dasar Uji Banding Batas di Bab 8. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembanding konvergen yang lebih kecil (a_k ≥ b_k konvergen) atau pembanding divergen yang lebih besar (a_k ≤ b_k divergen).</p>

  </details>

  <details>
  <summary><h3>B. Memilih pembanding yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kandidat deret pembanding baku (deret-p atau deret geometri) dari perilaku suku dominan pembilang dan penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan konstanta dan suku berderajat lebih rendah untuk menebak perilaku asimtotik a_k</li>
    <li>Mengenali pola pembanding deret-p (1/k^p) pada ekspresi aljabar/akar</li>
    <li>Mengenali pola pembanding deret geometri (r^k) pada ekspresi eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a_k = P(k)/Q(k) dengan suku dominan c·k^α di pembilang dan d·k^β di penyebut, kandidat pembanding alaminya adalah c'/k^{β - α}. Jika a_k memuat eksponensial a^k / (b^k + c), kandidat pembandingnya adalah (a/b)^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi suku tumbuh paling cepat di pembilang dan penyebut. 2) Bentuk deret tolok ukur b_k dari rasio suku dominan tersebut. 3) Uji kekonvergenan ∑ b_k dulu sebelum menyusun ketaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} √k / (k² + 3k + 1), suku dominan pembilang k^{1/2} dan penyebut k², sehingga kandidat pembanding adalah k^{1/2}/k² = 1/k^{3/2} (konvergen karena p = 3/2 &gt; 1). Untuk ∑_{k=1}^{∞} 3^k / (4^k - 2), kandidat pembandingnya adalah (3/4)^k (geometri konvergen). Latihan: Tentukan deret pembanding alami beserta status kekonvergenannya untuk ∑_{k=2}^{∞} (k + 1) / (k² √k - 1). Kunci: Rasio dominan k / k^{5/2} = 1 / k^{3/2}, deret-p dengan p = 3/2 &gt; 1 (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ketaksamaan langsung sulit dibuat karena tanda suku pengganggu berlawanan, beralih ke Bab 8 (Uji Banding Batas).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih intuisi asimtotik yang juga digunakan pada Bab 8 dan Bab 9. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembanding 1/k² untuk ∑ 1/(k³ + k) (sebenarnya masih sah konvergen, namun untuk ∑ k/(k³+1) memilih 1/k akan gagal karena 1/k divergen).</p>

  </details>

  <details>
  <summary><h3>C. Menyusun ketaksamaan yang sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanipulasi ketaksamaan pecahan dan fungsi dasar (seperti ln k, sin k, √k) secara aljabar untuk membuktikan a_k ≤ c·b_k atau a_k ≥ c·b_k sejak indeks N tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pecahan positif: memperbesar penyebut memperkecil pecahan; memperkecil penyebut memperbesar pecahan</li>
    <li>Batas fungsi klasik: |sin k| ≤ 1, ln k kurang dari k (bahkan ln k kurang dari k^ε untuk k cukup besar)</li>
    <li>Menangani penyebut pengurang seperti k² - 1 dengan batas setengahnya (k² - 1 ≥ ½ k² untuk k ≥ 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membatasi 1/(k^p - c) dari atas (c &gt; 0), cari N sehingga k^p - c ≥ ½ k^p (yakni k^p ≥ 2c), sehingga 1/(k^p - c) ≤ 2/k^p untuk semua k ≥ N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika ingin batas atas (konvergen): perbesar pembilang atau perkecil penyebut (tanpa membuat penyebut nol/negatif!). 2) Jika ingin batas bawah (divergen): perkecil pembilang atau perbesar penyebut. 3) Cek validitas ketaksamaan mulai indeks N tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=2}^{∞} 1/(k² - 1), langsung membuang -1 memberi 1/(k² - 1) &gt; 1/k² (arah salah untuk konvergen!). Trik benar: untuk k ≥ 2, k² - 1 ≥ k² - ¼ k² = ¾ k² (atau ≥ ½ k²), sehingga 1/(k² - 1) ≤ 2/k²; karena ∑ 2/k² konvergen, deret asal konvergen. Latihan: Susun ketaksamaan batas atas yang sah untuk membuktikan konvergensi ∑_{k=1}^{∞} (2 + sin k)/k². Kunci: Karena -1 ≤ sin k ≤ 1, maka 0 kurang dari (2 + sin k)/k² ≤ 3/k² untuk semua k ≥ 1; karena ∑ 3/k² konvergen, deret asal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketaksamaan rumit yang membutuhkan ekspansi deret Taylor (diserahkan ke Uji Banding Batas atau Buku 32).</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi kendala teknis paling umum dalam Uji Perbandingan Langsung dan memotivasi Uji Banding Batas pada Bab 8. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Comparison Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang suku pengurang di penyebut dan tetap menulis tanda ≤, misalnya menulis 1/(k² - 5) ≤ 1/k² (padahal 1/(k² - 5) lebih besar dari 1/k²).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan deret geometri konvergen maupun divergen sebagai pembanding untuk menguji deret eksponensial atau faktorial (seperti ∑ 1/k!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan ∑ 1/(2^k + k) dengan ∑ (1/2)^k</li>
    <li>Membandingkan ∑ 1/k! dengan deret geometri ∑ (1/2)^{k-1} menggunakan k! ≥ 2^{k-1}</li>
    <li>Membandingkan suku bertumbuh super-eksponensial seperti ∑ 1/k^k dengan ∑ (1/2)^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua k ≥ 1 berlaku k! ≥ 2^{k-1}, sehingga 0 kurang dari 1/k! ≤ (1/2)^{k-1}. Demikian pula untuk k ≥ 2 berlaku k^k ≥ 2^k, sehingga 1/k^k ≤ (1/2)^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan faktor demi faktor perkalian pada k! atau k^k terhadap 2^{k-1} atau c^k. 2) Terapkan ketaksamaan terbalik untuk penyebut positif. 3) Simpulkan konvergensi dari deret geometri pembanding dengan |r| kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} 1/(3^k + 2^k), jelas 0 kurang dari 1/(3^k + 2^k) ≤ 1/3^k = (1/3)^k. Karena ∑ (1/3)^k konvergen, deret asal konvergen. Untuk ∑_{k=1}^{∞} 1/k!, karena 1/k! ≤ (1/2)^{k-1}, deret konvergen dan jumlahnya ≤ 2. Latihan: Buktikan konvergensi ∑_{k=1}^{∞} (2^k + 1) / 5^k menggunakan Uji Perbandingan terhadap deret geometri. Kunci: Untuk k ≥ 1, 2^k + 1 ≤ 2^k + 2^k = 2 · 2^k, sehingga (2^k+1)/5^k ≤ 2 · (2/5)^k; karena ∑ 2(2/5)^k konvergen, deret asal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan faktorial lanjutan yang melibatkan rasio variabel (seperti k!/k^k) lebih ringkas memakai Uji Rasio (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret geometri Bab 2 dengan teknik pembuktian ketaksamaan sebelum masuk ke Bab 8. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah arah ketaksamaan saat membandingkan 1/(3^k - 2^k) dengan 1/3^k (seharusnya 3^k - 2^k ≥ 3^k - 3^{k-1} = (2/3)·3^k untuk k ≥ 1).</p>

  </details>

  <details>
  <summary><h3>E. Batas kemampuan uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi ketika Uji Perbandingan Langsung terlalu rumit atau gagal secara praktis sehingga perlu diganti oleh Uji Perbandingan Batas atau uji lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus deret dengan banyak suku bertanda berlawanan di pembilang dan penyebut (misal (k² - 3k + 1)/(k⁴ + 5k - 2))</li>
    <li>Kasus deret dengan faktor trigonometri berayun (sin k / k²) yang bukan deret positif</li>
    <li>Mengapa kegagalan menemukan ketaksamaan bukan berarti deret tidak konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Perbandingan Langsung hanya berlaku untuk deret tak negatif (a_k ≥ 0, b_k ≥ 0) dan menjadi tidak praktis bila tanda suku pengganggu berlawanan arah ketaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah semua suku ≥ 0 sejak N tertentu; jika ada suku negatif tak beraturan (seperti sin k), gunakan Uji Konvergensi Mutlak (Bab 15). 2) Jika suku positif tetapi ketaksamaan berbelit, beralih ke Uji Perbandingan Batas (Bab 8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (k + 1) / (k³ - 2k + 5), menyusun batas atas langsung memerlukan analisis kuadrat di penyebut dan pembilang sekaligus, padahal dengan Uji Banding Batas terhadap 1/k² limit rasionya langsung 1. Latihan: Jelaskan mengapa Uji Perbandingan Langsung tidak boleh dipakai langsung pada ∑_{k=1}^{∞} sin(k) / k² tanpa nilai mutlak. Kunci: Karena sin(k) bernilai positif dan negatif bergantian, sehingga syarat 0 ≤ a_k ≤ b_k tidak terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi atas keterbatasan ini langsung diberikan di Bab 8 (Uji Banding Batas) dan Bab 15 (Perbandingan Nilai Mutlak).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan transisi logis langsung menuju Uji Perbandingan Batas pada Bab 8. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Comparison Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 0 ≤ sin(k)/k² ≤ 1/k² padahal sin(k) sering bernilai negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji Perbandingan Asimtotik dan Bentuk Batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan Uji Perbandingan Batas (Limit Comparison Test) sebagai penyempurnaan Uji Perbandingan Langsung, lengkap dengan pemilihan suku dominan, perhitungan limit nisbah, dan kasus ekstrem L = 0 serta L = ∞.</p>

  <details>
  <summary><h3>A. Pernyataan uji perbandingan batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Uji Perbandingan Batas (LCT) untuk dua deret suku positif dan syarat nilai limit nisbah 0 kurang dari L kurang dari ∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib: a_k &gt; 0 dan b_k &gt; 0 untuk semua k ≥ N</li>
    <li>Hitung L = lim_{k→∞} (a_k / b_k)</li>
    <li>Jika 0 kurang dari L kurang dari ∞ (berhingga dan positif), maka ∑ a_k dan ∑ b_k memiliki nasib konvergensi yang SAMA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan a_k &gt; 0 dan b_k &gt; 0 untuk semua k ≥ N. Jika L = lim_{k→∞} (a_k / b_k) ada dengan 0 kurang dari L kurang dari ∞, maka ∑ a_k konvergen jika dan hanya jika ∑ b_k konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi a_k &gt; 0 dan b_k &gt; 0 sejak indeks N. 2) Pilih deret pembanding ∑ b_k yang sudah diketahui nasibnya. 3) Hitung L = lim_{k→∞} (a_k / b_k). 4) Jika 0 kurang dari L kurang dari ∞, simpulkan ∑ a_k mengikuti nasib ∑ b_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} (2k + 1) / (k³ + 4k + 5), pilih b_k = 1/k² (konvergen, p = 2 &gt; 1). Hitung L = lim_{k→∞} [(2k+1)/(k³+4k+5)] / (1/k²) = lim_{k→∞} (2k³+k²)/(k³+4k+5) = 2. Karena 0 kurang dari 2 kurang dari ∞, deret asal konvergen. Latihan: Gunakan Uji Perbandingan Batas untuk menguji ∑_{k=1}^{∞} 1 / √(k² + 5k). Kunci: Pilih b_k = 1/k (divergen); L = lim_{k→∞} k / √(k²+5k) = 1 (0 &lt; 1 &lt; ∞), sehingga deret asal divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku apabila a_k atau b_k bertanda negatif atau berosilasi tak terhingga di sekitar nol.</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi kesulitan ketaksamaan aljabar dari Bab 7 dan bergantung pada pengetahuan deret-p di Bab 9. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan LCT gagal ketika L = 2 karena mengira L harus sama dengan 1 (padahal sembarang bilangan positif berhingga L &gt; 0 sah).</p>

  </details>

  <details>
  <summary><h3>B. Memilih pembanding lewat suku dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan suku pembanding b_k secara sistematis dari suku berpangkat atau eksponensial tertinggi sehingga menghasilkan limit L yang positif dan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan suku dominan polinomial dan akar: abaikan suku berderajat lebih rendah di pembilang dan penyebut</li>
    <li>Aturan suku dominan eksponensial: 5^k mendominasi k^{100}; k! mendominasi 5^k</li>
    <li>Menangani ekspresi bentuk 1 - cos(1/k) atau sin(1/k) dengan ekuivalen asimtotik dasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembanding b_k yang ideal ialah rasio suku terkemuka pembilang dan penyebut: b_k ~ a_k sehingga lim_{k→∞} (a_k / b_k) = c ∈ (0, ∞). Khusus fungsi trigonometri sudut kecil: sin(1/k) ~ 1/k dan 1 - cos(1/k) ~ 1/(2k²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil suku tercepat di pembilang dan suku tercepat di penyebut. 2) Sederhanakan rasio keduanya menjadi bentuk c·k^{-p} atau r^k (bisa dibuang konstantanya agar rapi). 3) Pastikan pembagian a_k/b_k menghasilkan limit berhingga tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} sin(1/k), ambil b_k = 1/k (divergen). Karena lim_{k→∞} sin(1/k) / (1/k) = 1 ∈ (0, ∞), maka ∑ sin(1/k) divergen! Untuk ∑_{k=1}^{∞} (1 - cos(1/k)), ambil b_k = 1/k² (konvergen) karena lim (1 - cos(1/k))/(1/k²) = 1/2 ∈ (0, ∞), sehingga konvergen. Latihan: Tentukan pembanding b_k terbaik untuk ∑_{k=1}^{∞} (3k + 2^k) / (k² + 5^k) dan simpulkan kekonvergenannya. Kunci: Pembanding b_k = (2/5)^k (geometri konvergen); L = lim (3k/2^k + 1)/(k²/5^k + 1) = 1, sehingga deret asal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai limit standar kalkulus (sin u / u → 1) tanpa deret Taylor penuh (yang menjadi materi Buku 32).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 7B dari ketaksamaan kasar ke kesetaraan asimtotik yang jauh lebih kuat. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih b_k dengan pangkat yang salah (misal 1/k untuk 1/(k²+1)) lalu bingung saat mendapati L = 0.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung limit nisbah dengan benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung L = lim_{k→∞} (a_k / b_k) secara bebas kesalahan aljabar pada bentuk pecahan bertingkat, bentuk akar, dan bentuk L'Hôpital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah pembagian pecahan (a_k / b_k) menjadi perkalian kebalikan a_k · (1/b_k)</li>
    <li>Membagi pembilang dan penyebut dengan pangkat tertinggi k (memasukkan k² ke dalam akar √)</li>
    <li>Menggunakan aturan L'Hôpital untuk rasio fungsi transenden seperti ln(k) / k^ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengevaluasi lim_{k→∞} (a_k / b_k), nyatakan dalam variabel kontinu x bila menerapkan aturan L'Hôpital: lim_{x→∞} f(x)/g(x) = lim_{x→∞} f'(x)/g'(x) pada bentuk 0/0 atau ∞/∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis a_k · (1/b_k) dalam satu pecahan tunggal. 2) Faktorkan atau bagi dengan suku dominan. 3) Gunakan L'Hôpital hanya setelah memastikan bentuknya 0/0 atau ∞/∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji ∑_{k=1}^{∞} (√(k³ + 1)) / (3k² + 2) dengan b_k = 1/√k (divergen). L = lim [√(k³+1)/(3k²+2)] · √k = lim √(k⁴+k) / (3k²+2) = lim √(1 + 1/k³) / (3 + 2/k²) = 1/3 ∈ (0, ∞). Jadi deret divergen. Latihan: Hitung L untuk ∑_{k=1}^{∞} tan(1/k) dibanding b_k = 1/k, dan tentukan kekonvergenannya. Kunci: L = lim_{u→0+} (tan u)/u = 1 ∈ (0, ∞); karena ∑ 1/k divergen, ∑ tan(1/k) divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada teknik hitung limit barisan pada Buku 29.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan komputasi saat menghitung L dalam LCT sebelum masuk ke kasus khusus L = 0 dan L = ∞ di Subbab 8D. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Limit Comparison Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik b_k saat membagi a_k/b_k, atau keliru mengeluarkan k² dari √(k² + 1) menjadi k² alih-alih k.</p>

  </details>

  <details>
  <summary><h3>D. Kasus limit nol dan tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan dua kasus batas tambahan Uji Perbandingan Batas ketika L = 0 atau L = ∞ untuk tetap menarik kesimpulan yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus L = 0: a_k tumbuh jauh lebih kecil dari b_k; jika ∑ b_k KONVERGEN, maka ∑ a_k KONVERGEN</li>
    <li>Kasus L = ∞: a_k tumbuh jauh lebih besar dari b_k; jika ∑ b_k DIVERGEN, maka ∑ a_k DIVERGEN</li>
    <li>Kasus gagal: (L = 0 dan ∑ b_k divergen) atau (L = ∞ dan ∑ b_k konvergen) tidak memberi kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_k &gt; 0, b_k &gt; 0: (1) Jika lim (a_k/b_k) = 0 dan ∑ b_k konvergen, maka ∑ a_k konvergen. (2) Jika lim (a_k/b_k) = ∞ dan ∑ b_k divergen, maka ∑ a_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika L = 0, cek apakah ∑ b_k konvergen; jika ya, simpulkan ∑ a_k konvergen (jika ∑ b_k divergen, ganti b_k!). 2) Jika L = ∞, cek apakah ∑ b_k divergen; jika ya, simpulkan ∑ a_k divergen (jika ∑ b_k konvergen, ganti b_k!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=2}^{∞} ln(k) / k³, pilih b_k = 1/k² (konvergen). L = lim (ln k / k³) / (1/k²) = lim (ln k)/k = 0 (L'Hôpital). Karena L = 0 dan ∑ 1/k² konvergen, maka ∑ ln(k)/k³ konvergen! Sebaliknya, pada ∑_{k=2}^{∞} ln(k)/k dengan b_k = 1/k (divergen), L = lim ln(k) = ∞, sehingga deret divergen. Latihan: Ujilah ∑_{k=1}^{∞} e^{-k} · k^5 dengan membandingkannya terhadap b_k = (1/2)^k menggunakan kasus L = 0. Kunci: lim (k^5 / e^k) / (1/2)^k = lim k^5 / (e/2)^k = 0; karena ∑ (1/2)^k konvergen, deret asal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus L = 0 dan L = ∞ pada deret berosilasi tanda di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas daya jangkau LCT untuk deret logaritmik seperti ln(k)/k^p yang tak memiliki limit nisbah positif berhingga terhadap 1/k^q. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret divergen saat mendapat L = 0 dengan pembanding divergen ∑ 1/k, padahal kasus itu tak menentukan.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan uji batas dengan uji langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan Uji Perbandingan Batas lebih efisien daripada Uji Perbandingan Langsung dan kapan Uji Perbandingan Langsung justru lebih mudah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan Uji Batas: kebal terhadap konstanta pengganggu (+c atau -c) yang berlawanan tanda di pembilang dan penyebut</li>
    <li>Keunggulan Uji Langsung: langsung menyelesaikan kasus fungsi berosilasi terbatas seperti (2 + sin k)/k² yang tidak punya limit lim (a_k/b_k)</li>
    <li>Menggabungkan keduanya secara fleksibel dalam pembuktian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Perbandingan Batas memerlukan eksistensi lim_{k→∞} (a_k/b_k), sedangkan Uji Perbandingan Langsung hanya memerlukan ketaksamaan 0 ≤ a_k ≤ b_k atau a_k ≥ b_k ≥ 0 tanpa syarat adanya limit rasio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a_k memuat fungsi berosilasi terbatas (seperti sin² k atau 2 + (-1)^k) sehingga lim a_k/b_k tidak ada, pilih Uji Perbandingan Langsung. 2) Jika a_k berupa pecahan aljabar mulus dengan banyak suku tambah-kurang, pilih Uji Perbandingan Batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (3 + (-1)^k) / k², LCT terhadap 1/k² gagal karena lim (3 + (-1)^k) tidak ada; namun Uji Langsung memberi (3 + (-1)^k)/k² ≤ 4/k², langsung terbukti konvergen! Sebaliknya pada ∑_{k=1}^{∞} (k² - 4k + 7)/(k⁴ + 3k - 1), LCT terhadap 1/k² langsung memberi L = 1. Latihan: Pilih metode terbaik (Uji Langsung atau Uji Batas) dan selesaikan ∑_{k=1}^{∞} (cos² k + 1) / k^{3/2}. Kunci: Gunakan Uji Langsung karena cos² k berosilasi: 0 &lt; (cos² k + 1)/k^{3/2} ≤ 2/k^{3/2}, konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup deret berganti tanda yang mengubah tanda positif-negatif suku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman Bab 7 dan Bab 8 agar pembaca tak kaku memilih salah satu uji saja. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Limit Comparison Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Uji Perbandingan Batas pada ∑ (2 + cos k)/k² dengan menganggap lim (2 + cos k) = 2.</p>

  </details>

  <details>
  <summary><h3>F. Penerapan pada deret dengan campuran pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal LCT pada deret yang memadukan polinomial, bentuk akar bertingkat, pangkat pecahan, dan suku eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan derajat efektif pembilang dan penyebut yang mengandung √, ³√, dan pangkat pecahan</li>
    <li>Menangani deret eksponensial campuran seperti (2^k + k³) / (3^k + k⁴)</li>
    <li>Menyederhanakan penulisan bukti LCT yang ringkas dan sahih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ekspresi radikal ∑_{i} c_i k^{p_i} di dalam akar berpangkat m, derajat efektifnya adalah (max p_i) / m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah semua bentuk akar menjadi pangkat pecahan untuk melihat derajat dominan. 2) Bentuk pembanding b_k = k^{deg_pembilang - deg_penyebut} (atau r^k jika ada eksponensial dominan). 3) Hitung L = lim (a_k / b_k) dan cek p-nya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} ³√(k² + 1) / (k · √(k + 4)). Derajat efektif pembilang = 2/3; penyebut = 1 + 1/2 = 3/2. Jadi derajat efektif total = 2/3 - 3/2 = -5/6, sehingga pembanding b_k = 1/k^{5/6}. Karena L = 1 ∈ (0, ∞) dan p = 5/6 ≤ 1, deret divergen! Latihan: Tentukan kekonvergenan ∑_{k=1}^{∞} √(k + 1) / (k² + 5) dengan LCT. Kunci: b_k = 1/k^{3/2} (konvergen, p = 3/2 &gt; 1); L = lim √(1 + 1/k) / (1 + 5/k²) = 1, sehingga deret asal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Masih terbatas pada suku positif dengan kombinasi pangkat dan eksponensial; faktorial dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan kecakapan analisis aljabar penuh sebelum mengonsolidasikan seluruh sifat deret-p pada Bab 9. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan eksponen pada perkalian akar, misalnya menganggap k · √k = k^{1/2} alih-alih k^{3/2}.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Uji pangkat p</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengonsolidasikan Uji Deret-p (p-Series Test) sebagai tolok ukur tercepat setelah deret geometri, mencakup pangkat pecahan, deret-p tergeser, pemakaiannya sebagai pembanding, serta batas aplikasinya.</p>

  <details>
  <summary><h3>A. Bentuk deret p dan batas pemisahnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk baku deret-p, menyatakan syarat p &gt; 1 agar konvergen dan p ≤ 1 agar divergen, serta membedakannya dengan tegas dari deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku ∑_{k=1}^{∞} 1/k^p dengan p ∈ ℝ konstan (variabel k di basis, pangkat p tetap)</li>
    <li>Batas pemisah tajam p = 1: p &gt; 1 konvergen (misal p = 1,001), p ≤ 1 divergen (termasuk p = 1 harmonik)</li>
    <li>Perbedaan struktur fundamental antara deret-p (1/k^p) dan deret geometri (r^k)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret-p adalah ∑_{k=1}^{∞} 1/k^p dengan konstanta p ∈ ℝ. Deret ini KONVERGEN jika p &gt; 1, dan DIVERGEN jika p ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan basisnya adalah indeks k (bukan konstanta) dan pangkatnya p konstan (bukan k). 2) Tulis ulang k di penyebut dengan eksponen positif p. 3) Bandingkan p terhadap angka pemisah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} 1/k^{1,01} konvergen (p = 1,01 &gt; 1), sedangkan ∑_{k=1}^{∞} 1/k^{0,99} divergen (p = 0,99 ≤ 1). Adapun ∑_{k=1}^{∞} 1/2^k bukanlah deret-p melainkan deret geometri dengan r = 1/2. Latihan: Klasifikasikan tiap deret berikut sebagai deret-p (sebutkan p dan statusnya) atau bukan deret-p: (i) ∑ k^{-4/3}, (ii) ∑ (1/k)^k, (iii) ∑ k^{1/2}. Kunci: (i) deret-p, p = 4/3 &gt; 1 (konvergen); (ii) bukan deret-p (pangkat bergantung k, uji akar); (iii) deret-p, p = -1/2 ≤ 1 (divergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan jumlah eksak deret-p (seperti fungsi zeta Riemann ζ(2) = π²/6 atau ζ(4) = π⁴/90) secara analitis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyarikan hasil Uji Integral Subbab 6D menjadi uji berdiri sendiri dan melengkapi deret geometri Bab 2. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar aturan batas pemisah: menyangka syarat konvergensi deret-p adalah |p| kurang dari 1 (aturan deret geometri) atau p &gt; 0.</p>

  </details>

  <details>
  <summary><h3>B. Deret p pada pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah berbagai bentuk akar (√k, ³√k², k√k) dan pangkat negatif ke bentuk baku 1/k^p untuk menentukan kekonvergenannya seketika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi bentuk akar ⁿ√(k^m) = k^{m/n} dan perkalian k^a · k^b = k^{a+b}</li>
    <li>Mengidentifikasi pangkat negatif di pembilang: k^{-p} = 1/k^p</li>
    <li>Kasus deret dengan pangkat irasional positif seperti 1/k^π atau 1/k^{√2}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_k = 1 / (k^a · ⁿ√(k^m)) = 1 / k^{a + m/n}, nilai p = a + m/n; deret konvergen jika a + m/n &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah semua akar dan perkalian k menjadi satu pangkat tunggal k^q. 2) Pindahkan ke penyebut menjadi 1/k^{-q} sehingga p = -q. 3) Cek apakah p &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} 1 / (k · ³√k) = ∑ 1 / k^{4/3}, konvergen karena p = 4/3 &gt; 1. Sebaliknya ∑_{k=1}^{∞} √k / k = ∑ 1 / k^{1/2}, divergen karena p = 1/2 ≤ 1. Untuk ∑ 1 / k^{√2}, karena √2 ≈ 1,414 &gt; 1, konvergen. Latihan: Tentukan kekonvergenan ∑_{k=1}^{∞} 1 / ⁴√(k^5) dan ∑_{k=1}^{∞} k^{0,2} / k^{1,1}. Kunci: Pertama p = 5/4 &gt; 1 (konvergen); kedua = ∑ 1/k^{0,9} dengan p = 0,9 ≤ 1 (divergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pangkat rasional dan irasional konstan; pangkat yang bergantung pada k dibahas pada Uji Akar (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keterampilan eksponen rasional dari Aritmatika/Aljabar langsung di dalam Uji Deret-p. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Special Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengartikan 1/(k√k) sebagai p = 1/2 (divergen) alih-alih p = 3/2 (konvergen).</p>

  </details>

  <details>
  <summary><h3>C. Pemakaian deret p sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai deret-p secara sistematis sebagai deret tolok ukur dalam Uji Perbandingan Langsung maupun Uji Perbandingan Batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih nilai p yang tepat dari selisih derajat pembilang dan penyebut</li>
    <li>Memakai p = 1 (harmonik) saat selisih derajat ≤ 1 dan p &gt; 1 saat selisih derajat &gt; 1</li>
    <li>Trik memilih p antara 1 dan 2 (misal p = 3/2) untuk menjembatani deret dengan faktor ln k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret berbentuk a_k ~ C / k^α, gunakan pembanding deret-p dengan p = α. Khusus bentuk ln(k) / k^q dengan q &gt; 1, pilih p di antara 1 dan q (misalnya p = (1 + q)/2) karena ln(k) tumbuh lebih lambat dari k^{q - p}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan pangkat efektif α dari a_k. 2) Jika α tegas, uji dengan LCT memakai b_k = 1/k^α. 3) Jika memuat ln k di pembilang dan k^q (q &gt; 1) di penyebut, pilih p = (1+q)/2 lalu pakai LCT kasus L = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=2}^{∞} ln(k) / k^{5/2}, pilih b_k = 1/k^{7/4} (konvergen karena 7/4 &gt; 1). L = lim (ln k / k^{5/2}) / (1/k^{7/4}) = lim ln(k) / k^{3/4} = 0; jadi deret asal konvergen. Latihan: Gunakan deret-p sebagai pembanding untuk menguji ∑_{k=1}^{∞} (2k + 3) / (k³ + k + 1). Kunci: Bandingkan dengan b_k = 1/k² (konvergen, p=2 &gt; 1) lewat LCT -> L = 2 ∈ (0, ∞), sehingga konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi ini mengandalkan hasil Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret-p langsung dengan mesin penguji terpenting pada Bab 7-8. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih p = 2 untuk menguji ∑ ln(k)/k² (L = ∞ dengan pembanding konvergen, sehingga tak menentukan - seharusnya deret ∑ ln(k)/k² konvergen dengan memilih p = 3/2).</p>

  </details>

  <details>
  <summary><h3>D. Deret p yang digeser dan dikalikan konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kekonvergenan deret-p yang indeksnya digeser (1/(k + c)^p), dimulai dari k ≥ N, atau dikalikan konstanta tak nol c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekonvergenan ∑_{k=m}^{∞} c / (k + a)^p tetap konvergen untuk p &gt; 1 dan divergen untuk p ≤ 1 (selama k + a ≠ 0 untuk k ≥ m)</li>
    <li>Pembenaran melalui sifat pengubahan suku berhingga (Subbab 4B) dan kelinieran (Subbab 4A)</li>
    <li>Kasus kelipatan linier penyebut 1/(ak + b)^p dengan a &gt; 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk konstanta c ≠ 0, a &gt; 0, dan b ∈ ℝ sehingga ak + b &gt; 0 untuk semua k ≥ m, deret ∑_{k=m}^{∞} c / (ak + b)^p konvergen jika dan hanya jika p &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Abaikan pergeseran konstanta +b dan pengali konstanta c pada status kekonvergenan (pastikan penyebut tak pernah nol pada domain indeks). 2) Periksa nilai p saja. 3) Gunakan LCT terhadap 1/k^p bila perlu bukti formal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} 7 / (3k + 2)^{5/3} konvergen karena merupakan deret berbentuk c/(ak+b)^p dengan p = 5/3 &gt; 1 (secara formal LCT terhadap 1/k^{5/3} memberi L = 7/3^{5/3} &gt; 0). Sebaliknya ∑_{k=5}^{∞} 100 / (k - 4) divergen karena p = 1. Latihan: Tentukan kekonvergenan ∑_{k=3}^{∞} 5 / √(2k - 5). Kunci: Penyebut positif untuk k ≥ 3; berbentuk 5/(2k - 5)^{1/2} dengan p = 1/2 ≤ 1, sehingga divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengizinkan c = 0 atau nilai b yang membuat penyebut bernilai 0 pada suatu indeks k dalam penjumlahan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat dasar Bab 4 ke keluarga deret-p secara efisien. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Special Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pergeseran indeks seperti ∑ 1/(k + 1000) mengubah deret harmonik menjadi konvergen.</p>

  </details>

  <details>
  <summary><h3>E. Batas uji pangkat p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali jenis deret yang tidak dapat diselesaikan hanya dengan Uji Deret-p (seperti suku eksponensial, faktorial, logaritmik murni, atau berganti tanda).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Deret-p tidak berlaku jika pangkat bergantung pada k (misal 1/k^k atau 1/2^k)</li>
    <li>Uji Deret-p saja tidak memadai untuk ∑ 1/(k ln k) (p = 1 tetapi ada faktor ln k) - wajib pakai Uji Integral</li>
    <li>Deret berganti tanda (-1)^k / k^p pada 0 kurang dari p ≤ 1 konvergen (Bab 13), berbeda dari kasus positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Deret-p hanya menguji bentuk c / (ak + b)^p dengan eksponen p tetap dan suku bertanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika eksponen mengandung variabel k, beralih ke Uji Geometri, Rasio (Bab 10), atau Akar (Bab 11). 2) Jika terdapat faktor (-1)^k dengan 0 kurang dari p ≤ 1, lanjutkan ke Uji Kebergantian (Bab 13).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^{k-1} / k, p = 1 pada nilai mutlaknya (harmonik divergen), namun deret berganti tandanya sendiri konvergen ke ln 2 (konvergen bersyarat). Sedangkan pada ∑_{k=2}^{∞} 1 / (k (ln k)²), perbandingan terhadap 1/k memberi L = 0 dengan deret divergen (gagal!), sehingga harus memakai Uji Integral. Latihan: Mengapa Uji Deret-p tidak dapat langsung dipakai pada ∑_{k=1}^{∞} 1 / (k + 2^k)? Kunci: Karena penyebut didominasi suku eksponensial 2^k bukan pangkat tetap k^p; harus dibandingkan dengan deret geometri ∑ (1/2)^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan deret berganti tanda dan uji rasio/akar dilanjutkan pada Bab 10, 11, dan 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan peta batas yang jelas sebelum beralih ke dua uji kuat untuk faktorial dan eksponensial pada Bab 10-11. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3-§5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ∑ (-1)^k / √k divergen hanya karena melihat p = 1/2 ≤ 1 pada penyebutnya tanpa memperhatikan faktor (-1)^k.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Uji Rasio</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Uji Rasio (Ratio Test / Uji D'Alembert) sebagai alat utama untuk deret yang melibatkan faktorial, perkalian beruntun, dan eksponensial, termasuk analisis kasus konklusif L kurang dari 1, L lebih dari 1, dan kasus gagal L = 1.</p>

  <details>
  <summary><h3>A. Pernyataan uji rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Uji Rasio secara lengkap beserta tiga kemungkinan nilai limit L = lim_{k→∞} |a_{k+1} / a_k| dan maknanya terhadap konvergensi mutlak maupun divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio limit L = lim_{k→∞} |a_{k+1} / a_k| (dengan a_k ≠ 0 untuk k cukup besar)</li>
    <li>Tiga putusan: L kurang dari 1 (konvergen mutlak, otomatis konvergen), L lebih dari 1 atau L = ∞ (divergen), L = 1 (uji gagal / tak menentukan)</li>
    <li>Mengapa nilai mutlak wajib dipasang sehingga Uji Rasio dapat dipakai pada deret bertanda campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret ∑ a_k dengan a_k ≠ 0 (untuk k cukup besar), misalkan L = lim_{k→∞} |a_{k+1} / a_k|. (1) Jika L kurang dari 1, deret konvergen mutlak (dan konvergen). (2) Jika L lebih dari 1 atau L = ∞, deret divergen. (3) Jika L = 1, Uji Rasio tidak memberikan kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis |a_{k+1} / a_k| = |a_{k+1}| · |1/a_k|. 2) Sederhanakan faktor-faktor yang saling membagi sebelum mengambil limit k → ∞. 3) Bandingkan nilai L terhadap angka 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} k / 2^k, |a_{k+1}/a_k| = [(k+1)/2^{k+1}] · [2^k / k] = (k+1)/(2k) → L = 1/2 kurang dari 1, sehingga deret konvergen mutlak. Latihan: Tentukan nilai L dari Uji Rasio untuk ∑_{k=1}^{∞} 3^k / k² dan simpulkan kekonvergenannya. Kunci: |a_{k+1}/a_k| = 3 · k²/(k+1)² → L = 3 &gt; 1, sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal menggunakan perbandingan terhadap deret geometri secara penuh (diserahkan ke Buku 39 bila formal epsilon).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji utama untuk faktorial dan menyiapkan pemakaian pada jari-jari konvergensi deret pangkat di Bab 18 dan Buku 31. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar perbandingan rasio terbalik |a_k / a_{k+1}| sehingga kesimpulan L &lt; 1 dan L &gt; 1 menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Uji rasio pada deret dengan faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perbandingan faktorial seperti (k+1)!/k!, (2k+2)!/(2k)!, dan faktorial ganda dalam Uji Rasio tanpa kesalahan pencoretan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas inti: (k+1)! = (k+1)·k! dan (2(k+1))! = (2k+2)! = (2k+2)(2k+1)(2k)!</li>
    <li>Menangani suku perkalian beruntun seperti 1·3·5···(2k-1)</li>
    <li>Menghitung limit rasio yang melibatkan k! terhadap (2k)! atau (k!)²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam Uji Rasio faktorial: (k+1)! / k! = k + 1; (2k+2)! / (2k)! = (2k+2)(2k+1); dan ((k+1)!)² / (k!)² = (k+1)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti setiap k pada a_k dengan (k+1) memakai tanda kurung, misal 2k menjadi 2(k+1) = 2k + 2. 2) Uraikan faktorial yang lebih besar hingga muncul faktorial yang lebih kecil lalu coret. 3) Hitung limit polinomial atau pecahannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (k!)² / (2k)!. |a_{k+1}/a_k| = [(k+1)!² / (2k+2)!] · [(2k)! / k!²] = (k+1)² / ((2k+2)(2k+1)) = (k+1)/(2(2k+1)) → L = 1/4 kurang dari 1, konvergen! Latihan: Ujilah ∑_{k=1}^{∞} (2k)! / (k! · 5^k) dengan Uji Rasio. Kunci: |a_{k+1}/a_k| = (2k+2)(2k+1) / (5(k+1)) = 2(2k+1)/5 → ∞, sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada faktorial standar dan perkalian beruntun; deret Stirling untuk aproksimasi faktorial tak diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan khas Uji Rasio karena Uji Integral dan Banding sangat sulit menangani faktorial. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis (2k)! saat diganti k+1 menjadi (2k+1)! alih-alih (2(k+1))! = (2k+2)!.</p>

  </details>

  <details>
  <summary><h3>C. Uji rasio pada deret berpangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Uji Rasio pada deret yang mengandung kombinasi suku polinomial dan eksponensial c^k serta membandingkannya dengan Uji Geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan rasio eksponensial c^{k+1} / c^k = c</li>
    <li>Uji rasio pada deret berbentuk P(k) · r^k seperti ∑ k³ / 4^k</li>
    <li>Mengenali bentuk limit e = lim (1 + 1/k)^k yang muncul pada rasio k^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret ∑_{k=1}^{∞} P(k) r^k dengan P(k) polinomial tak nol dan r ≠ 0, lim_{k→∞} |a_{k+1}/a_k| = |r| · lim_{k→∞} |P(k+1)/P(k)| = |r|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan faktor eksponensial yang bersesuaian (c^{k+1}/c^k) dan faktor polinomial yang bersesuaian (P(k+1)/P(k)). 2) Hitung limit masing-masing. 3) Kalikan hasil limitnya dan bandingkan dengan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k · k² / 3^k, |a_{k+1}/a_k| = [(k+1)² / k²] · (1/3) → 1 · (1/3) = 1/3 kurang dari 1, sehingga konvergen mutlak. Pada ∑_{k=1}^{∞} k^k / k!, |a_{k+1}/a_k| = [(k+1)^{k+1} / (k+1)!] · [k! / k^k] = (1 + 1/k)^k → e ≈ 2,718 &gt; 1, divergen! Latihan: Tentukan kekonvergenan ∑_{k=1}^{∞} (2k + 1) · 3^k / 5^{k+1} dengan Uji Rasio. Kunci: L = (3/5) · lim (2k+3)/(2k+1) = 3/5 kurang dari 1, konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus variabel x pada x^k (deret pangkat), penerapannya dibahas pada Subbab 18C dan penuh di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah pengelompokan suku sejenis dan memunculkan kembali limit e dari Buku 29. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Ratio Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan (-1)^k dengan tanda nilai mutlak atau salah menghitung limit (1 + 1/k)^k sebagai 1.</p>

  </details>

  <details>
  <summary><h3>D. Uji rasio pada campuran pangkat dan faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan deret kompleks yang mencampurkan faktorial, pangkat eksponensial konstan, pangkat bergantung k (k^k), dan polinomial dalam satu ekspresi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rasio k^k / (k+1)^{k+1} = 1 / ((k+1)(1+1/k)^k) → 0</li>
    <li>Menangani ekspresi seperti (k!)² · 4^k / (2k)! yang memerlukan ketelitian batas nilai L terhadap 1</li>
    <li>Membandingkan laju tumbuh: ln k &lt;&lt; k^p &lt;&lt; c^k &lt;&lt; k! &lt;&lt; k^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki laju pertumbuhan asimtotik untuk k → ∞: ln k jauh lebih kecil dari k^p (p &gt; 0), jauh lebih kecil dari c^k (c &gt; 1), jauh lebih kecil dari k!, dan jauh lebih kecil dari k^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun |a_{k+1}/a_k| dengan mengelompokkan faktorial, eksponensial, dan k^k secara rapi. 2) Gunakan lim (1 + 1/k)^k = e bila muncul bentuk (1 + 1/k)^k. 3) Evaluasi limit akhir L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (k! · 3^k) / k^k. |a_{k+1}/a_k| = [(k+1)! · 3^{k+1} / (k+1)^{k+1}] · [k^k / (k! · 3^k)] = 3 · [k / (k+1)]^k = 3 / (1 + 1/k)^k → 3/e ≈ 1,1036 &gt; 1, sehingga deret divergen! Latihan: Bagaimana jika angka 3 diganti 2, yakni ∑_{k=1}^{∞} (k! · 2^k) / k^k? Kunci: L = 2/e ≈ 0,7358 kurang dari 1, sehingga konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk konstanta positif tetap di depan k! atau k^k.</p>
  <h4>Keterkaitan</h4>
  <p>Menampilkan contoh klasik di mana konstanta 2 vs 3 menentukan konvergensi lewat perbandingan terhadap bilangan e. Sumber: Stewart, Calculus: Early Transcendentals, 8th ed. (2016), §11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka (k/(k+1))^k menuju 1 karena k/(k+1) → 1 (mengabaikan pangkat k yang menghasilkan bentuk tak tentu 1^∞ = 1/e).</p>

  </details>

  <details>
  <summary><h3>E. Kasus gagal L sama dengan satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa L = 1 pada Uji Rasio tidak memberikan informasi apa pun dan mengidentifikasi deret apa yang selalu menghasilkan L = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dengan dua contoh bertolak belakang: ∑ 1/k (divergen, L = 1) dan ∑ 1/k² (konvergen, L = 1)</li>
    <li>Mengapa seluruh deret fungsi rasional P(k)/Q(k) dan deret bentuk akar aljabar selalu menghasilkan L = 1 pada Uji Rasio</li>
    <li>Langkah pemulihan: segera tinggalkan Uji Rasio dan beralih ke Uji Perbandingan Batas atau Uji Integral bila L = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika lim_{k→∞} |a_{k+1}/a_k| = 1, Uji Rasio GAGAL (inconclusive). Khususnya, untuk setiap fungsi rasional aljabar a_k = P(k)/Q(k) (dan akar polinomial), Uji Rasio selalu menghasilkan L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika mendapat L = 1, jangan menyimpulkan konvergen maupun divergen. 2) Segera ganti strategi: gunakan Uji Deret-p atau Uji Perbandingan Batas (untuk bentuk rasional/akar) atau Uji Integral (untuk ln k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} 1/k, L = lim k/(k+1) = 1; pada ∑_{k=1}^{∞} 1/k², L = lim k²/(k+1)² = 1. Meski sama-sama memberi L = 1, yang pertama divergen dan yang kedua konvergen! Latihan: Mengapa Uji Rasio tidak efektif untuk ∑_{k=1}^{∞} (k² + 3)/(k⁴ + 1), dan uji apa yang seharusnya dipakai? Kunci: Karena rasio dua fungsi rasional selalu memberi L = 1; gunakan Uji Perbandingan Batas terhadap 1/k² (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Uji Raabe (perluasan tingkat lanjut ketika L = 1) karena berada di luar cakupan standar kalkulus dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pemborosan waktu pada deret rasional dan menguatkan peta keputusan pada Bab 12. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan 'deret divergen karena L = 1' atau mencoba memaksa Uji Akar setelah Uji Rasio memberi L = 1 (keduanya sama-sama memberi L = 1 pada deret rasional).</p>

  </details>

  <details>
  <summary><h3>F. Memilih uji rasio secara tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri khas struktur suku yang menjadikan Uji Rasio pilihan terbaik serta menghindari pemakaiannya pada deret yang tak cocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu utama Uji Rasio: munculnya faktorial k!, perkalian beruntun (1·3·5···), atau campuran k^p · r^k</li>
    <li>Kapan TIDAK memakai Uji Rasio: deret rasional murni P(k)/Q(k), deret akar aljabar, atau deret berganti tanda (-1)^k / k^p</li>
    <li>Memadukan Uji Rasio dengan penulisan kesimpulan konvergensi mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan Uji Rasio sebagai pilihan pertama bila suku umum memuat faktorial (k!), perkalian berindeks, atau eksponensial c^k yang bergabung dengan k^p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pindai ekspresi a_k: ada faktorial atau c^k? 2) Jika ya, jalankan Uji Rasio. 3) Jika hanya aljabar pangkat k dan akar, lewati Uji Rasio dan pilih Uji Perbandingan Batas / Deret-p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k · 10^k / k!, kehadiran 10^k dan k! langsung menandakan Uji Rasio -> L = lim 10/(k+1) = 0 kurang dari 1 (konvergen mutlak). Sebaliknya pada ∑_{k=1}^{∞} (-1)^k / √k, langsung lewati Uji Rasio dan pakai Uji Kebergantian. Latihan: Manakah dari deret berikut yang paling tepat diuji dengan Uji Rasio: (a) ∑ 1/(k²+5), (b) ∑ k! / (2k+1)!, (c) ∑ (-1)^k / k? Kunci: (b) karena memuat faktorial; (a) pakai LCT, (c) pakai Uji Kebergantian.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan langsung efektivitas Uji Rasio vs Uji Akar dibahas pada Subbab 11D.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan kesiapan beralih ke Uji Akar di Bab 11. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Ratio Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Uji Rasio untuk setiap soal tanpa melihat struktur sukunya sehingga berulang kali terbentur kasus L = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Uji Akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan Uji Akar (Root Test / Uji Cauchy) untuk deret yang sukunya berbentuk pangkat bergantung k, meliputi penyederhanaan akar ke-k, perbandingan dengan Uji Rasio, serta kasus gagal L = 1.</p>

  <details>
  <summary><h3>A. Pernyataan uji akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Uji Akar (Root Test) menggunakan limit L = lim_{k→∞} |a_k|^{1/k} beserta tiga kategori putusannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi limit akar ke-k: L = lim_{k→∞} (|a_k|)^{1/k} = lim_{k→∞} ᵏ√|a_k|</li>
    <li>Tiga putusan: L kurang dari 1 (konvergen mutlak), L lebih dari 1 atau ∞ (divergen), L = 1 (tak menentukan)</li>
    <li>Keuntungan nilai mutlak sehingga berlaku juga untuk deret bertanda negatif atau berganti tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret ∑ a_k, misalkan L = lim_{k→∞} |a_k|^{1/k}. (1) Jika L kurang dari 1, deret konvergen mutlak (dan konvergen). (2) Jika L lebih dari 1 atau L = ∞, deret divergen. (3) Jika L = 1, Uji Akar tidak menentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai mutlak suku |a_k|. 2) Pangkatkan dengan 1/k. 3) Hitung limit L = lim_{k→∞} |a_k|^{1/k} dan bandingkan hasilnya dengan angka 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} ((-1)^k · 2^k) / 3^{k+1}, |a_k|^{1/k} = 2 / 3^{(k+1)/k} = 2 / (3 · 3^{1/k}) → 2/3 kurang dari 1, sehingga deret konvergen mutlak. Latihan: Gunakan Uji Akar untuk menguji ∑_{k=1}^{∞} (2k + 1)^k / k^{2k}. Kunci: |a_k|^{1/k} = (2k+1)/k² → L = 0 kurang dari 1, sehingga konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk umum limit superior (lim sup) pada Buku 30; kasus lim sup dibahas di Buku 39 (Landasan Formal).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Uji Rasio (Bab 10) sebagai uji khusus berbasis pertumbuhan eksponensial. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil nilai mutlak |a_k| sebelum memangkatkan 1/k sehingga kebingungan dengan akar bilangan negatif pada k genap.</p>

  </details>

  <details>
  <summary><h3>B. Menyederhanakan akar ke-k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan bentuk (|a_k|)^{1/k} secara aljabar untuk pangkat ak + b, polinomial berpangkat 1/k, dan suku eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat eksponen: (u^{ak+b})^{1/k} = u^{a + b/k} → u^a saat k → ∞</li>
    <li>Limit baku penting: lim_{k→∞} k^{1/k} = 1 dan lim_{k→∞} c^{1/k} = 1 (untuk c &gt; 0 konstan)</li>
    <li>Limit baku untuk faktor polinomial: lim_{k→∞} (P(k))^{1/k} = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap konstanta c &gt; 0 dan polinomial P(k) berderajat berhingga positif: lim_{k→∞} c^{1/k} = 1 dan lim_{k→∞} (P(k))^{1/k} = 1 (dibuktikan melalui ln y = (ln P(k))/k → 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah akar ke-k menjadi pangkat (1/k). 2) Distribusikan pangkat (1/k) ke masing-masing faktor perkalian/pembagian. 3) Gunakan lim k^{1/k} = 1 dan lim c^{1/k} = 1 untuk mengevaluasi limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (k² · 3^k) / 5^{k+2}, (|a_k|)^{1/k} = (k^{1/k})² · 3 / (5 · 5^{2/k}) → 1² · 3 / (5 · 1) = 3/5 kurang dari 1, konvergen. Latihan: Sederhanakan dan hitung lim_{k→∞} ((4k³ + 1) / (2k + 5)^k)^{1/k}. Kunci: (4k³+1)^{1/k} / (2k+5) → 1 / ∞ = 0 kurang dari 1 (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan faktorial (k!)^{1/k} (untuk faktorial selalu gunakan Uji Rasio di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai limit barisan standar dari Buku 29 untuk mempercepat komputasi Uji Akar. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Root Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lim_{k→∞} k^{1/k} = ∞ atau 0 alih-alih 1.</p>

  </details>

  <details>
  <summary><h3>C. Uji akar pada deret dengan pangkat bergantung k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan deret dengan bentuk (f(k))^k atau (f(k))^{k²} di mana pangkatnya bergantung pada k, termasuk bentuk tak tentu 1^∞ yang menghasilkan e^c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghilangkan pangkat k pada (g(k))^k menjadi g(k) langsung</li>
    <li>Menghitung ((g(k))^{k²})^{1/k} = (g(k))^k yang menghasilkan bentuk e^c saat g(k) → 1</li>
    <li>Contoh klasik ∑ (1 - 1/k)^{k²} atau ∑ (k/(k+1))^{k²}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a_k = (1 + c/k)^{k²}, maka |a_k|^{1/k} = (1 + c/k)^k → e^c. Deret konvergen jika e^c kurang dari 1 (yakni c kurang dari 0) dan divergen jika c ≥ 0 (untuk c = 0 atau bila perlu dicek via Uji Divergensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan seluruh suku atau bagian utamanya berpangkat kelipatan k atau k². 2) Terapkan pangkat 1/k untuk menurunkan pangkatnya. 3) Jika tersisa bentuk (1 + c/k)^k, evaluasi sebagai e^c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (k / (k + 2))^{k²}. |a_k|^{1/k} = (k/(k+2))^k = 1 / (1 + 2/k)^k → 1/e² ≈ 0,135 kurang dari 1, sehingga deret konvergen! Bandingkan dengan ∑ (k/(k+2))^k yang bahkan gugur di Uji Divergensi karena suku ke-k menuju e^{-2} ≠ 0. Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} ((3k + 1) / (4k - 1))^{2k} dengan Uji Akar. Kunci: |a_k|^{1/k} = ((3k+1)/(4k-1))² → (3/4)² = 9/16 kurang dari 1, sehingga konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pangkat bergantung k yang memunculkan rasio rasional atau bentuk e^c.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan mutlak Uji Akar pada bentuk pangkat k² di mana Uji Rasio sangat rumit dikerjakan. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lim_{k→∞} (k/(k+2))^{k²} dengan menurunkan pangkat k² sekaligus menulis hasilnya 1^{∞} = 1.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan uji akar dan uji rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kekuatan teoritis dan kepraktisan komputasi antara Uji Akar dan Uji Rasio dalam menangani berbagai jenis deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema kekuatan teoritis: setiap deret yang lolos Uji Rasio pasti lolos Uji Akar dengan nilai L yang sama, tetapi ada deret yang lolos Uji Akar meski Uji Rasionya gagal/tak ada limit</li>
    <li>Keunggulan praktis Uji Rasio: suku yang memuat faktorial k! dan perkalian beruntun</li>
    <li>Keunggulan praktis Uji Akar: suku berbentuk (f(k))^k atau deret dengan dua pola bergantian pada indeks ganjil/genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara teoritis, apabila lim |a_{k+1}/a_k| = L ada, maka lim |a_k|^{1/k} = L juga ada dan bernilai sama. Namun Uji Akar lebih kuat secara umum (contohnya pada deret berpola selang-seling r_1^k dan r_2^k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika terlihat faktorial k! atau perkalian 1·3···(2k-1) -> pilih Uji Rasio. 2) Jika terlihat pangkat k, 2k, atau k² membungkus pecahan -> pilih Uji Akar. 3) Jika ragu pada kombinasi c^k · P(k), keduanya sama kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (2k)! / (k!)², Uji Rasio langsung menyederhanakan faktorial menjadi L = 4 &gt; 1 (divergen), sedangkan Uji Akar sangat sulit karena ada (k!)^{1/k}. Sebaliknya pada ∑_{k=1}^{∞} (arctan(k) / 2)^k, Uji Akar langsung memberi lim (arctan k)/2 = π/4 kurang dari 1 (konvergen), jauh lebih ringkas daripada Uji Rasio. Latihan: Tentukan mana yang lebih cepat (Uji Rasio atau Uji Akar) untuk (i) ∑ (ln k)^k / k^k dan (ii) ∑ 5^k / (k+1)!. Kunci: (i) Uji Akar -> (ln k)/k → 0 (konvergen); (ii) Uji Rasio -> 5/(k+2) → 0 (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ketaksamaan lim inf |a_{n+1}/a_n| ≤ lim inf |a_n|^{1/n} ≤ lim sup |a_n|^{1/n} ≤ lim sup |a_{n+1}/a_n| diserahkan ke Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 dan Bab 11 sebagai bekal langsung menyusun peta keputusan pada Bab 12. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan Uji Akar pada deret yang memuat faktorial k! sehingga terjebak mencoba menghitung (k!)^{1/k}.</p>

  </details>

  <details>
  <summary><h3>E. Kasus gagal uji akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa Uji Akar juga gagal (L = 1) pada seluruh deret-p, deret rasional P(k)/Q(k), dan deret logaritmik, serta cara beralih ke uji yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa lim_{k→∞} (1/k^p)^{1/k} = (k^{1/k})^{-p} = 1 untuk SEMUA nilai p (baik p=1 divergen maupun p=2 konvergen)</li>
    <li>Kasus ketika Uji Divergensi tetap bisa menyelamatkan situasi walau Uji Akar memberi L = 1 (misal ∑ 1)</li>
    <li>Langkah pemulihan saat L = 1: pindah ke Uji Deret-p, Perbandingan Batas, Integral, atau Kebergantian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika lim_{k→∞} |a_k|^{1/k} = 1, Uji Akar TIDAK MENENTUKAN. Khususnya, untuk semua deret-p (∑ 1/k^p) dan fungsi rasional, Uji Akar selalu memberikan L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika Uji Akar menghasilkan L = 1, hentikan penggunaan Uji Akar (dan jangan ulangi dengan Uji Rasio karena pasti L = 1 juga). 2) Cek Uji Divergensi jika belum dilakukan. 3) Terapkan LCT / Deret-p / Integral / Kebergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (1/k²) dan ∑_{k=1}^{∞} (1/k), keduanya memiliki L = lim (k^{1/k})^{-p} = 1. Untuk yang pertama konvergen dan kedua divergen oleh Uji Deret-p. Bahkan pada ∑_{k=1}^{∞} k², Uji Akar memberi lim (k^{1/k})^2 = 1 (gagal!), padahal Uji Divergensi langsung menunjukkan k² → ∞ ≠ 0 (divergen). Latihan: Mengapa Uji Akar menghasilkan L = 1 pada ∑_{k=1}^{∞} (k + 1) / (k³ + 2), dan uji apa yang langsung menyelesaikannya? Kunci: Karena rasio polinomial pangkatnya tetap bukan eksponensial sehingga (a_k)^{1/k} → 1; selesaikan dengan LCT terhadap 1/k² (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Uji Raabe atau Uji Kummer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan kesadaran batas Uji Akar sebelum mensintesiskan seluruh uji di Bab 12. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Beralih ke Uji Rasio setelah Uji Akar menghasilkan L = 1 (atau sebaliknya), yang hanya membuang waktu karena hasilnya tetap L = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Membandingkan dan Memilih Uji: Peta Keputusan dan Tinjauan Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun strategi memilih uji konvergensi secara sistematis dan hemat langkah berdasarkan struktur aljabar suku ke-k, sekaligus merangkum seluruh uji Bab 2-11 beserta syarat dan batasnya.</p>

  <details>
  <summary><h3>A. Urutan pemeriksaan yang hemat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan alur pemeriksaan berurutan (saringan cepat) agar setiap deret diselesaikan dengan uji yang paling singkat dan paling minim risiko salah hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Pengenalan bentuk langsung (Deret Geometri r^k atau Deret-p 1/k^p)</li>
    <li>Langkah 2: Uji Divergensi (apakah lim a_k = 0?)</li>
    <li>Langkah 3: Pemilihan uji spesifik sesuai struktur (Kebergantian, Rasio/Akar, Banding/LCT, atau Integral)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur saringan 3-lapis: (1) Bentuk baku (Geometri / p-series) -> (2) Uji Divergensi (lim a_k ≠ 0?) -> (3) Uji struktural (Rasio untuk k!, Akar untuk (...)^k, LCT/Langsung untuk aljabar/akar, Integral untuk ln k, AST untuk (-1)^k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca a_k dan cek apakah merupakan deret geometri atau deret-p. 2) Cek secara mental apakah lim a_k = 0. 3) Pilih satu uji paling spesifik berdasarkan komponen dominan suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} k / (2k + 3), langsung berhenti di Langkah 2 (lim = 1/2 ≠ 0, divergen). Pada ∑_{k=1}^{∞} 3 / 5^k, berhenti di Langkah 1 (geometri r = 1/5, konvergen). Pada ∑_{k=1}^{∞} k² / 2^k, masuk Langkah 3 dan pilih Uji Rasio (L = 1/2, konvergen). Latihan: Urutkan 3 deret berikut menurut langkah berhentinya (Langkah 1, 2, atau 3): (a) ∑ 1/k^{3/2}, (b) ∑ (k+1)/k, (c) ∑ k!/3^k. Kunci: (a) Langkah 1 (deret-p); (b) Langkah 2 (Uji Divergensi, lim=1); (c) Langkah 3 (Uji Rasio).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada tahap ini deret berganti tanda baru diisyaratkan sebagai cabang ke Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mensintesiskan Bab 2, 5, 6, 7, 8, 9, 10, dan 11 menjadi satu prosedur kerja terpadu. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6; Dawkins (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan integral atau rasio panjang tanpa menyadari bahwa suku deretnya bahkan tidak menuju nol.</p>

  </details>

  <details>
  <summary><h3>B. Peta keputusan berdasarkan bentuk suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan ciri visual ekspresi a_k secara langsung ke uji konvergensi yang paling tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi rasional P(k)/Q(k) atau bentuk akar polinomial -> Uji Perbandingan Batas (LCT) terhadap 1/k^p</li>
    <li>Faktorial k! atau perkalian beruntun -> Uji Rasio</li>
    <li>Seluruh suku berpangkat k atau k² -> Uji Akar; suku memuat ln k mudah diintegralkan -> Uji Integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pemetaan cepat: (1) P(k)/Q(k) -> LCT; (2) c^k / k! atau k! -> Rasio; (3) (f(k))^k -> Akar; (4) f(k) dengan ln k atau e^{-k²} -> Integral; (5) (-1)^k b_k -> AST/Mutlak; (6) sin² k atau 2+(-1)^k -> Perbandingan Langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kata kunci visual pada a_k (faktorial, pangkat-k, rasional, logaritma, trigonometri, atau (-1)^k). 2) Rujuk peta keputusan untuk memilih uji utama dan uji cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (k + 1) / (k³ - k + 2), ciri rasional mengarahkan ke LCT dengan b_k = 1/k². Pada ∑_{k=1}^{∞} (2k / (3k + 1))^k, ciri pangkat-k mengarahkan ke Uji Akar (L = 2/3 &lt; 1). Latihan: Tentukan uji terbaik untuk masing-masing: (i) ∑ (2 + cos k) / k², (ii) ∑ k² · e^{-k³}, (iii) ∑ (k!)² / (3k)!. Kunci: (i) Perbandingan Langsung (≤ 3/k²); (ii) Uji Integral (substitusi u = x³); (iii) Uji Rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta keputusan ini berfungsi sebagai panduan cepat dan bukan hukum kaku bila dua uji sama-sama efektif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah kumpulan uji terpisah menjadi sistem pengambilan keputusan yang cepat bagi Bab 17 dan Bab 20. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu uji favorit untuk semua soal (misalnya Uji Rasio untuk soal rasional atau Uji Integral untuk soal faktorial).</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil uji yang tidak tegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi 'tidak menentukan' (inconclusive) pada setiap uji dan menentukan rencana cadangan (fallback) yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar kondisi gagal: Uji Divergensi (lim = 0), Uji Rasio/Akar (L = 1), LCT (L = 0 dengan pembanding divergen, atau L = ∞ dengan pembanding konvergen), Perbandingan Langsung (ketaksamaan salah arah)</li>
    <li>Mengapa hasil tak tegas TIDAK pernah berarti konvergen maupun divergen</li>
    <li>Memilih uji cadangan yang benar-benar memecah kebuntuan (misal dari Rasio L=1 ke LCT)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil tidak menentukan wajib diikuti pernyataan eksplisit bahwa uji tersebut gagal memberi kesimpulan, lalu dilanjutkan dengan uji lain yang bebas dari hambatan serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat hasil uji pertama yang gagal (misal L = 1 pada Uji Rasio). 2) Analisis penyebab kegagalan (misal pembanding terlalu besar/kecil pada LCT, atau deret bersifat rasional pada Uji Rasio). 3) Ganti uji atau ganti deret pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji ∑_{k=2}^{∞} 1 / (k ln k) dengan Uji Rasio memberi L = 1 (gagal), dan dengan LCT terhadap 1/k memberi L = 0 dengan deret divergen (juga gagal!). Uji yang memecahkan kebuntuan adalah Uji Integral: ∫_2^∞ dx/(x ln x) = ∞ (divergen). Latihan: Jika LCT pada ∑_{k=2}^{∞} ln(k) / k² terhadap pembanding 1/k² menghasilkan L = ∞, apakah kesimpulannya? Bagaimana cara memperbaikinya? Kunci: Tak menentukan (L = ∞ dengan pembanding konvergen); perbaiki dengan memilih pembanding 1/k^{3/2} (konvergen) sehingga L = lim (ln k)/k^{1/2} = 0 (konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus di mana semua uji elementer dasar gagal dan memerlukan ekspansi asimtotik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketangguhan analitis saat uji pertama menemui jalan buntu sebelum masuk ke deret berganti tanda di Bab 13. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang Uji Akar setelah Uji Rasio memberi L = 1, atau menyerah dan menulis deretnya divergen.</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan terpadu seluruh uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum syarat berlaku, syarat konvergen, syarat divergen, dan kasus gagal dari tujuh uji utama deret positif dalam satu kerangka perbandingan yang utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan syarat hipotesis: suku positif mutlak (Integral, LCT) vs tak negatif (Langsung) vs sembarang tanda (Divergensi, Rasio, Akar)</li>
    <li>Ringkasan apakah uji tersebut menghasilkan nilai jumlah eksak (hanya Geometri &amp; Teleskopik) atau hanya status konvergen/divergen</li>
    <li>Daftar pengecualian dan syarat ekor (mulai k ≥ N)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari seluruh uji Bab 2-11, hanya Deret Geometri dan Deret Teleskopik yang langsung memberikan nilai jumlah eksak S; Uji Integral, Banding, Deret-p, Rasio, dan Akar hanya menentukan status konvergensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah soal meminta status kekonvergenan saja atau juga nilai jumlah eksaknya. 2) Jika meminta nilai jumlah eksak, arahkan ke Geometri atau Teleskopik (atau kombinasi linearnya). 3) Jika meminta status saja, pilih uji dari matriks Bab 12B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} 1/(k²+k), jika ditanya konvergen/tidak cukup pakai LCT terhadap 1/k²; namun jika ditanya nilai jumlahnya, wajib diurai secara teleskopik menjadi 1/k - 1/(k+1) sehingga jumlah = 1. Latihan: Dari uji Geometri, Teleskopik, Integral, Perbandingan, Rasio, dan Akar, manakah yang wajib memeriksa kekontinuan dan kemenurunan fungsi, dan manakah yang bisa langsung memberi nilai jumlah deret? Kunci: Wajib cek kontinu &amp; turun = Uji Integral; langsung memberi nilai jumlah = Geometri dan Teleskopik.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Kebergantian dan Konvergensi Mutlak ditambahkan pada Bab 13-14 untuk melengkapi peta penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan seluruh materi Bab 1-11 sebelum memasuki deret bertanda campuran di Bab 13-15. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6 (Tabel Ringkasan Uji).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai L dari Uji Rasio atau nilai integral dari Uji Integral sebagai nilai jumlah deret S.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemilihan uji pada deret campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dan mengeksekusi uji yang tepat secara cepat pada sekumpulan deret campuran yang sengaja dirancang mirip secara visual namun berbeda struktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan deret mirip: ∑ 1/k², ∑ 1/2^k, ∑ k/2^k, ∑ 2^k/k!, dan ∑ 1/(k²+1)</li>
    <li>Menangani deret yang membutuhkan penyederhanaan aljabar awal sebelum diuji</li>
    <li>Menulis argumen lengkap dengan menyebut nama uji dan verifikasi syaratnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan deret mirip: (1) ∑ 1/k^k (Akar/Banding) vs ∑ 1/k² (Deret-p); (2) ∑ k/2^k (Rasio) vs ∑ k/(k²+1) (LCT); (3) ∑ (1 + 1/k)^k (Divergensi) vs ∑ (1 + 1/k)^{-k²} (Akar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perhatikan posisi variabel k (basis, eksponen, atau faktorial). 2) Tentukan uji tercepat. 3) Eksekusi perhitungan limit/ketaksamaan hingga tuntas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan (a) ∑_{k=1}^{∞} k / e^k dengan (b) ∑_{k=1}^{∞} e^k / k. Pada (a), Uji Rasio memberi L = 1/e kurang dari 1 (konvergen). Pada (b), Uji Divergensi langsung memberi lim e^k / k = ∞ ≠ 0 (divergen). Latihan: Pilih uji terbaik dan tentukan status konvergensi untuk: (i) ∑_{k=1}^{∞} (k + 2^k) / (k² + 3^k), (ii) ∑_{k=2}^{∞} 1 / (k √(ln k)). Kunci: (i) LCT terhadap (2/3)^k -> L = 1, konvergen; (ii) Uji Integral -> ∞, divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencampurkan deret berganti tanda secara intensif (latihannya di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ketangkasan pembaca menerapkan peta keputusan Subbab 12A-12B secara langsung. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Terkecoh tampilan visual sehingga menerapkan uji yang sama pada dua deret yang letak variabel k-nya berlawanan.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun catatan keputusan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang panduan ringkas pribadi (cheat sheet keputusan) berisi pemicu visual, syarat wajib, rumus uji, dan jebakan khas masing-masing uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur catatan keputusan: Pemicu -> Syarat -> Kriteria Konvergen/Divergen -> Kasus Gagal -> Jebakan</li>
    <li>Menambahkan satu contoh representatif dan satu contoh tandingan pada tiap uji</li>
    <li>Memakai catatan keputusan untuk mengecek kelengkapan bukti tertulis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keputusan yang sahih harus mencantumkan secara eksplisit syarat domain (misal positif, monoton turun, atau tidak nol) sebelum kriteria putusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan uji menjadi dua kategori: uji nilai jumlah eksak dan uji status konvergensi. 2) Tulis syarat hipotesis tiap uji dalam huruf tebal agar tidak terlewat saat ujian/penulisan bukti. 3) Cantumkan jalur keluar bila uji gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri catatan untuk Uji Integral: Pemicu = bentuk ln k atau substitusi integral mudah; Syarat = kontinu, positif, turun di [N, ∞); Putusan = ikuti ∫_N^∞ f(x) dx; Jebakan = hasil integral ≠ jumlah deret! Latihan: Lengkapi entri catatan keputusan untuk Uji Perbandingan Batas (LCT) dengan menyebutkan pemicu, syarat, 3 kondisi L, dan satu contoh jebakan. Kunci: Pemicu = P(k)/Q(k) atau akar; Syarat = a_k &gt; 0, b_k &gt; 0; Kondisi = 0 &lt; L &lt; ∞ (sama), L=0 &amp; ∑b_k konv (konv), L=∞ &amp; ∑b_k div (div); Jebakan = b_k tidak positif atau L=0 dengan ∑b_k divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan disusun untuk kebutuhan ringkasan konseptual dan audit mandiri Bab 1-12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian deret positif (Bab 6-12) dan menyiapkan perluasan ke deret berganti tanda pada Bab 13. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria putusan L &lt; 1 tanpa mencatat syarat mutlak atau membedakan apakah L berasal dari Rasio/Akar atau LCT.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Deret Alternatif dan Uji Kebergantian</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji deret berganti tanda (alternating series) beserta Teorema Leibniz (Uji Kebergantian), pembuktian kemenurunan b_k, batas galat aproksimasi |R_N| ≤ b_{N+1}, serta pengantar konvergensi bersyarat.</p>

  <details>
  <summary><h3>A. Bentuk deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk baku deret berganti tanda yang sukunya berselang-seling positif dan negatif, serta memisahkan faktor tanda dari besar suku positif b_k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku ∑_{k=1}^{∞} (-1)^{k-1} b_k atau ∑_{k=1}^{∞} (-1)^k b_k dengan b_k &gt; 0</li>
    <li>Mengenali bentuk lain yang menghasilkan tanda selang-seling, seperti cos(kπ) = (-1)^k dan sin((2k-1)π/2) = (-1)^{k-1}</li>
    <li>Membedakan deret berganti tanda sejati dari deret dengan tanda tak beraturan (seperti sin(k)/k²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda memiliki bentuk ∑_{k=1}^{∞} (-1)^{k-1} b_k atau ∑_{k=1}^{∞} (-1)^k b_k dengan b_k = |a_k| &gt; 0 untuk semua k ≥ N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa empat suku pertama untuk memastikan tandanya benar-benar bergantian (+, -, +, - atau -, +, -, +). 2) Ekstrak bagian positif b_k = |a_k|. 3) Pastikan b_k &gt; 0 untuk k ≥ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} cos(kπ) / √k, karena cos(kπ) = (-1)^k, deret ini adalah deret berganti tanda dengan b_k = 1/√k &gt; 0. Sebaliknya ∑_{k=1}^{∞} sin(k) / k² BUKAN deret berganti tanda sejati karena tanda sin(k) tidak berganti setiap satu langkah (misal sin 1 &gt; 0, sin 2 &gt; 0, sin 3 &gt; 0). Latihan: Tuliskan deret 1 - 1/4 + 1/9 - 1/16 + ... dalam bentuk sigma dan identifikasi b_k. Kunci: ∑_{k=1}^{∞} (-1)^{k-1} / k², dengan b_k = 1/k².</p>
  <h4>Batas Cakupan</h4>
  <p>Deret yang tandanya berubah tak beraturan (seperti sin k) ditangani lewat Konvergensi Mutlak pada Bab 14-15.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan deret bertanda campuran setelah deret positif tuntas di Bab 12. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap deret yang memuat sin(k) atau cos(k) adalah deret berganti tanda dan langsung memakai Uji Kebergantian.</p>

  </details>

  <details>
  <summary><h3>B. Syarat uji kebergantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan menerapkan Teorema Leibniz (Uji Kebergantian / Alternating Series Test) melalui dua syarat kecukupannya pada barisan b_k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1 (kemenurunan): b_{k+1} ≤ b_k untuk semua k ≥ N (barisan {b_k} monoton turun)</li>
    <li>Syarat 2 (limit nol): lim_{k→∞} b_k = 0</li>
    <li>Intuisi geometris jumlah parsial S_n yang berayun menjepit nilai limit S di antara S_{2m} dan S_{2m+1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Leibniz (AST): Deret berganti tanda ∑_{k=1}^{∞} (-1)^{k-1} b_k (dengan b_k &gt; 0) KONVERGEN apabila: (1) b_{k+1} ≤ b_k untuk semua k ≥ N, dan (2) lim_{k→∞} b_k = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan b_k = |a_k| &gt; 0. 2) Uji Syarat 2 (lim_{k→∞} b_k = 0) terlebih dahulu - jika gagal, langsung divergen oleh Uji Divergensi. 3) Buktikan Syarat 1 (b_{k+1} ≤ b_k untuk k ≥ N). 4) Simpulkan deret konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada deret harmonik berganti tanda ∑_{k=1}^{∞} (-1)^{k-1} / k, b_k = 1/k &gt; 0 memenuhi: (1) 1/(k+1) kurang dari 1/k untuk semua k ≥ 1, dan (2) lim_{k→∞} 1/k = 0. Maka menurut Uji Kebergantian, deret konvergen (diketahui jumlahnya ln 2). Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} (-1)^k · k / (k² + 1) menggunakan Uji Kebergantian. Kunci: b_k = k/(k²+1) memenuhi lim b_k = 0, dan f'(x) = (1 - x²)/(x²+1)² ≤ 0 untuk x ≥ 1 (turun), sehingga konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Kebergantian hanya membuktikan konvergensi; tidak membedakan konvergen mutlak vs bersyarat (dibahas di Subbab 13F dan Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji utama untuk deret berganti tanda dan langsung terhubung ke pembuktian kemenurunan di Subbab 13C. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa lim b_k = 0 tanpa membuktikan bahwa b_k monoton turun untuk k ≥ N.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan kemenurunan b_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar maupun kalkulus bahwa barisan b_k monoton turun (b_{k+1} ≤ b_k) untuk semua k ≥ N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode 1 (selisih langsung): menunjukkan b_k - b_{k+1} ≥ 0 untuk k ≥ N</li>
    <li>Metode 2 (rasio positif): menunjukkan b_{k+1} / b_k ≤ 1 untuk k ≥ N</li>
    <li>Metode 3 (turunan fungsi kontinu): mendefinisikan f(x) dengan f(k) = b_k dan menunjukkan f'(x) ≤ 0 untuk x ≥ N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan positif {b_k} monoton turun mulai N jika berlaku salah satu dari: (1) b_{k+1} - b_k ≤ 0, (2) b_{k+1}/b_k ≤ 1, atau (3) f'(x) ≤ 0 pada [N, ∞) untuk f(k) = b_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk pecahan sederhana (seperti 1/(2k+1)), bandingkan penyebut k+1 vs k secara langsung. 2) Untuk pecahan dengan k di pembilang dan penyebut (seperti k/(k²+4) atau (ln k)/k), gunakan turunan f'(x) ≤ 0. 3) Untuk faktorial atau pangkat, gunakan rasio b_{k+1}/b_k ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada b_k = ln(k) / k (k ≥ 2), ambil f(x) = ln(x)/x. f'(x) = (1 - ln x)/x² ≤ 0 saat ln x ≥ 1, yaitu x ≥ e ≈ 2,718. Jadi {b_k} turun untuk semua k ≥ 3! Pada b_k = 1/(k² + 1), penyebut (k+1)²+1 &gt; k²+1 langsung membuktikan b_{k+1} &lt; b_k. Latihan: Tunjukkan bahwa b_k = √k / (k + 4) monoton turun mulai indeks N tertentu, dan tentukan nilai N terkecilnya. Kunci: f(x) = x^{1/2}/(x+4) memberi f'(x) = (4 - x)/(2√x (x+4)²) ≤ 0 saat x ≥ 4, jadi turun untuk k ≥ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika {b_k} berosilasi kecil dan tidak monoton turun meskipun lim b_k = 0, Uji Kebergantian tidak berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan keterampilan turunan kalkulus diferensial untuk memvalidasi hipotesis Uji Kebergantian secara sahih. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Alternating Series Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek b_2 ≤ b_1 dan b_3 ≤ b_2 untuk beberapa suku awal lalu mengklaim terbukti monoton turun untuk semua k.</p>

  </details>

  <details>
  <summary><h3>D. Uji ini tidak membuktikan divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa kegagalan salah satu syarat Uji Kebergantian (khususnya b_k tidak monoton turun) TIDAK otomatis membuktikan deret divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa jika lim b_k ≠ 0, deret divergen oleh Uji Divergensi (bukan oleh Uji Kebergantian)</li>
    <li>Contoh tandingan deret dengan b_k tidak monoton turun namun tetap konvergen, vs contoh yang menjadi divergen</li>
    <li>Posisi logis Uji Kebergantian sebagai syarat cukup, bukan syarat perlu dan cukup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika b_k gagal memenuhi syarat monoton turun sementara lim b_k = 0, Uji Kebergantian menjadi TIDAK MENENTUKAN (inconclusive). Divergensi hanya dapat disimpulkan jika lim b_k ≠ 0 (melalui Uji Divergensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika lim b_k ≠ 0 -> simpulkan divergen oleh Uji Divergensi. 2) Jika lim b_k = 0 tetapi b_k tidak monoton turun -> pisahkan deret ganjil/genap atau cek konvergensi mutlak; jangan menyimpulkan divergen begitu saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertimbangkan deret berganti tanda dengan suku ganjil 1/k² dan suku genap -1/k³: 1 - 1/8 + 1/4 - 1/27 + 1/9 - 1/64 + ... Suku b_k tidak monoton turun (1/8 &lt; 1/4), sehingga Uji Kebergantian gagal! Namun deret ini tetap konvergen mutlak karena ∑ 1/k² dan ∑ 1/k³ keduanya konvergen. Sebaliknya jika suku ganjil 1/k dan suku genap -1/k², deretnya divergen (harmonik dikurangi konvergen). Latihan: Mengapa Uji Kebergantian tidak boleh dipakai pada ∑_{k=1}^{∞} (-1)^k · (2 + (-1)^k)/k, dan apakah deret itu konvergen atau divergen? Kunci: b_k = (2+(-1)^k)/k berayun (1, 3/2, 1/3, 3/4, ...) sehingga tidak turun; dengan memecahnya menjadi 2 ∑ (-1)^k/k (konvergen) + ∑ 1/k (divergen), deret total divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh konstruktif cukup menggunakan dua pola ganjil-genap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan logika dalam menafsirkan kegagalan syarat kemenurunan sebelum membahas taksiran galat di Subbab 13E. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Alternating Series Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'divergen oleh Uji Kebergantian' ketika b_k gagal monoton turun atau ketika lim b_k ≠ 0.</p>

  </details>

  <details>
  <summary><h3>E. Galat taksiran deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas atas galat pemotongan |R_N| = |S - S_N| pada deret berganti tanda yang memenuhi Teorema Leibniz dan menentukan N agar galat kurang dari toleransi ε.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Taksiran Deret Berganti Tanda: jika syarat AST dipenuhi, maka |R_N| = |S - S_N| ≤ b_{N+1}</li>
    <li>Tanda galat R_N sama dengan tanda suku pertama yang diabaikan a_{N+1} (S_N mengapit S dari atas dan bawah secara bergantian)</li>
    <li>Menentukan jumlah suku minimal N agar b_{N+1} kurang dari toleransi ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑_{k=1}^{∞} (-1)^{k-1} b_k = S memenuhi syarat Uji Kebergantian (b_{k+1} ≤ b_k dan b_k → 0), maka untuk setiap N ≥ 1, galat sisa R_N = S - S_N memenuhi |R_N| = |S - S_N| ≤ b_{N+1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi kedua syarat Uji Kebergantian terlebih dahulu. 2) Identifikasi besar suku pertama yang tidak ikut dijumlahkan, yaitu b_{N+1}. 3) Untuk mencari N agar |R_N| kurang dari ε, selesaikan ketaksamaan b_{N+1} kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^{k-1} / k!, jika kita menjumlahkan 4 suku pertama (S_4 = 1 - 1/2 + 1/6 - 1/24 = 15/24 = 0,625), maka galatnya tidak lebih dari suku ke-5: |R_4| ≤ b_5 = 1/5! = 1/120 ≈ 0,00833. Latihan: Berapa banyak suku N yang harus dijumlahkan pada ∑_{k=1}^{∞} (-1)^{k-1} / k² agar galat taksiran S_N kurang dari 0,001? Kunci: Perlu b_{N+1} = 1/(N+1)² &lt; 0,001 -> (N+1)² &gt; 1.000 -> N+1 ≥ 32 (karena 32² = 1.024) -> N = 31 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas galat |R_N| ≤ b_{N+1} HANYA sah apabila b_k monoton turun sejak indeks setelah N.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alat aproksimasi paling praktis untuk Bab 19 dan perhitungan deret Taylor di Buku 32. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan b_N alih-alih b_{N+1} sebagai batas galat untuk S_N, atau memakainya pada deret positif yang tidak berganti tanda.</p>

  </details>

  <details>
  <summary><h3>F. Membedakan konvergensi bersyarat dari mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan klasifikasi tiga jenis nasib deret bertanda campuran: konvergen mutlak, konvergen bersyarat, dan divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konvergen mutlak (∑ |a_k| konvergen) vs konvergen bersyarat (∑ a_k konvergen tetapi ∑ |a_k| divergen)</li>
    <li>Contoh tolok ukur: ∑ (-1)^{k-1}/k² (konvergen mutlak) vs ∑ (-1)^{k-1}/k (konvergen bersyarat)</li>
    <li>Gambaran awal mengapa konvergen bersyarat sangat peka terhadap urutan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ a_k disebut KONVERGEN MUTLAK jika ∑ |a_k| konvergen. Deret ∑ a_k disebut KONVERGEN BERSYARAT jika ∑ a_k konvergen namun ∑ |a_k| divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji ∑ |a_k| terlebih dahulu. 2) Jika ∑ |a_k| konvergen -> langsung konvergen mutlak. 3) Jika ∑ |a_k| divergen, uji ∑ a_k (misal dengan AST): jika konvergen -> konvergen bersyarat; jika divergen -> divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑_{k=1}^{∞} (-1)^{k-1} / √k konvergen menurut AST (b_k = 1/√k turun dan menuju 0), tetapi nilai mutlaknya ∑ 1/√k divergen (p = 1/2 ≤ 1). Jadi deret ini konvergen bersyarat. Latihan: Klasifikasikan status ∑_{k=1}^{∞} (-1)^k / k^{3/2} (konvergen mutlak, konvergen bersyarat, atau divergen). Kunci: Nilai mutlaknya ∑ 1/k^{3/2} konvergen (p = 3/2 &gt; 1), sehingga deret konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema penuh bahwa konvergen mutlak menjamin konvergen serta Teorema Penataan Ulang Riemann dibahas mendalam di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka pembahasan utama Bab 14 mengenai Konvergensi Mutlak. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'konvergen mutlak' padahal hanya menguji dengan Uji Kebergantian tanpa memeriksa ∑ |a_k|.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Konvergensi Mutlak dan Hubungannya dengan Kebergantian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan mengapa konvergensi mutlak lebih kuat daripada konvergensi biasa, menyajikan prosedur sistematis pengklasifikasian deret bertanda campuran, serta menjelaskan Teorema Penataan Ulang Riemann.</p>

  <details>
  <summary><h3>A. Definisi konvergensi mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi konvergensi mutlak ∑ |a_k| &lt; ∞ untuk deret dengan tanda sembarang (tidak harus berganti tanda teratur).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah sembarang deret bertanda campuran menjadi deret suku tak negatif ∑ |a_k|</li>
    <li>Mengapa konvergensi mutlak membuka akses kembali ke seluruh uji deret positif (Bab 6-11)</li>
    <li>Contoh deret bertanda tak beraturan seperti ∑ sin(k)/k² dan ∑ cos(k)/2^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑_{k=1}^{∞} a_k dikatakan konvergen mutlak apabila deret nilai mutlaknya ∑_{k=1}^{∞} |a_k| konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai mutlak setiap suku |a_k| ≥ 0. 2) Pilih uji deret positif yang cocok untuk ∑ |a_k| (LCT, Perbandingan Langsung, Integral, Rasio, atau Akar). 3) Jika ∑ |a_k| konvergen, nyatakan ∑ a_k konvergen mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} sin(k) / k², nilai mutlaknya memenuhi 0 ≤ |sin(k)| / k² ≤ 1/k². Karena ∑ 1/k² konvergen, maka ∑ |sin(k)/k²| konvergen, sehingga deret asal konvergen mutlak! Latihan: Buktikan bahwa ∑_{k=1}^{∞} (-1)^k · k / 3^k konvergen mutlak. Kunci: Gunakan Uji Rasio pada |a_k| = k/3^k -> L = 1/3 kurang dari 1, sehingga ∑ |a_k| konvergen (konvergen mutlak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Banach ℓ¹ secara abstrak; fokus pada deret bilangan real.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 13F menjadi metode universal untuk deret bertanda sembarang sebelum membuktikan implikasinya di Subbab 14B. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret bertanda tak beraturan tidak dapat diuji hanya karena gagal memenuhi bentuk (-1)^k b_k.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa mutlak lebih kuat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan Teorema Konvergensi Mutlak (jika ∑ |a_k| konvergen, maka ∑ a_k konvergen) serta menunjukkan batas ketaksamaan segitiga |∑ a_k| ≤ ∑ |a_k|.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti elegan lewat dekomposisi positif: 0 ≤ a_k + |a_k| ≤ 2|a_k|</li>
    <li>Menggunakan Uji Perbandingan untuk menunjukkan ∑ (a_k + |a_k|) konvergen, lalu mengurangkan ∑ |a_k| memakai kelinieran</li>
    <li>Ketaksamaan segitiga tak hingga: |∑_{k=1}^{∞} a_k| ≤ ∑_{k=1}^{∞} |a_k|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Jika ∑_{k=1}^{∞} |a_k| konvergen, maka ∑_{k=1}^{∞} a_k juga konvergen, dan berlaku |∑_{k=1}^{∞} a_k| ≤ ∑_{k=1}^{∞} |a_k|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perhatikan bahwa untuk setiap bilangan real a_k berlaku 0 ≤ a_k + |a_k| ≤ 2|a_k|. 2) Karena ∑ 2|a_k| konvergen, Uji Perbandingan menjamin ∑ (a_k + |a_k|) konvergen. 3) Karena a_k = (a_k + |a_k|) - |a_k|, kelinieran Bab 4 menjamin ∑ a_k konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena ∑ |cos(k)| / k² ≤ ∑ 1/k² = π²/6, kita langsung dijamin bahwa ∑ cos(k) / k² konvergen ke suatu bilangan real S dengan |S| ≤ π²/6, meskipun kita tidak tahu pola tanda cos(k) secara eksplisit. Latihan: Jika suatu deret memenuhi ∑_{k=1}^{∞} |a_k| = 5, apa yang dapat disimpulkan tentang kekonvergenan dan rentang nilai jumlah ∑_{k=1}^{∞} a_k? Kunci: Deret ∑ a_k pasti konvergen dengan jumlah S memenuhi -5 ≤ S ≤ 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Kebalikan teorema ini SALAH: ∑ a_k konvergen tidak menjamin ∑ |a_k| konvergen (itulah kasus konvergen bersyarat).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi teoritis mengapa menguji ∑ |a_k| sudah cukup untuk membuktikan konvergensi ∑ a_k. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §3.7; OpenStax Calculus Vol. 2 (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka bahwa jika ∑ |a_k| divergen, maka ∑ a_k otomatis ikut divergen.</p>

  </details>

  <details>
  <summary><h3>C. Memakai uji deret positif pada nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan Uji Rasio, Uji Akar, Uji Integral, dan Uji Perbandingan pada ∑ |a_k| untuk mengklasifikasikan deret sekaligus mengidentifikasi kapan uji gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran khusus Uji Rasio/Akar: jika L &lt; 1 otomatis konvergen mutlak; jika L &gt; 1 otomatis DIVERGEN (bukan sekadar gagal mutlak!)</li>
    <li>Mengapa jika L = 1 pada ∑ |a_k|, deret masih bisa konvergen mutlak, konvergen bersyarat, atau divergen</li>
    <li>Penerapan Uji Integral atau LCT pada |a_k| ketika Uji Rasio memberi L = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Uji Rasio atau Uji Akar pada ∑ a_k menghasilkan L &gt; 1, maka |a_k| tumbuh membesar sehingga lim a_k ≠ 0; oleh karena itu ∑ a_k sendiri DIVERGEN (tidak mungkin konvergen bersyarat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika mendapati bentuk faktorial atau pangkat-k pada deret bertanda campuran, langsung jalankan Uji Rasio/Akar. 2) Jika L &lt; 1 -> konvergen mutlak; jika L &gt; 1 -> divergen. 3) Jika L = 1, uji ∑ |a_k| dengan LCT/Integral untuk memisahkan mutlak vs perlu AST.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k · 2^k / k², Uji Rasio memberi L = 2 &gt; 1, langsung divergen (tidak mungkin konvergen bersyarat). Sebaliknya pada ∑_{k=2}^{∞} (-1)^k / (k (ln k)²), Uji Rasio memberi L = 1; dengan Uji Integral pada |a_k|, ∫_2^∞ dx/(x (ln x)²) = 1/ln 2 konvergen, jadi konvergen mutlak! Latihan: Klasifikasikan ∑_{k=1}^{∞} (-1)^k · (k + 1) / 2^k. Kunci: Uji Rasio memberi L = 1/2 &lt; 1, sehingga konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teknik Uji Perbandingan pada nilai mutlak diperdalam lagi pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Uji Rasio/Akar (Bab 10-11) dengan klasifikasi konvergensi mutlak dan bersyarat. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika ∑ |a_k| divergen oleh Uji Rasio (L &gt; 1), masih perlu menguji ∑ a_k dengan Uji Kebergantian untuk mengecek konvergensi bersyarat.</p>

  </details>

  <details>
  <summary><h3>D. Urutan pemeriksaan deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan protokol langkah demi langkah yang paling efisien untuk menentukan apakah deret bertanda campuran konvergen mutlak, konvergen bersyarat, atau divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Cek Uji Divergensi (lim |a_k| = 0?)</li>
    <li>Langkah 2: Uji ∑ |a_k| terlebih dahulu (dengan Rasio/Akar/LCT/Integral)</li>
    <li>Langkah 3: Hanya jika ∑ |a_k| divergen, barulah jalankan Uji Kebergantian pada ∑ a_k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur klasifikasi 3-tahap: (1) lim |a_k| ≠ 0 -> Divergen; (2) ∑ |a_k| konvergen -> Konvergen Mutlak; (3) ∑ |a_k| divergen dan AST terpenuhi -> Konvergen Bersyarat (jika AST gagal karena tak turun, periksa langsung limit parsialnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah |a_k| → 0; jika tidak, selesai (divergen). 2) Uji konvergensi ∑ |a_k|; jika konvergen, selesai (konvergen mutlak, tak perlu membuktikan b_k monoton turun!). 3) Jika ∑ |a_k| divergen, uji ∑ a_k dengan Uji Kebergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k / (k² + 4), langsung uji nilai mutlaknya: 1/(k²+4) ≤ 1/k², konvergen! Maka langsung selesai sebagai 'konvergen mutlak' tanpa perlu membuktikan kemenurunan b_k untuk AST. Latihan: Jalankan prosedur 3-tahap untuk mengklasifikasikan ∑_{k=2}^{∞} (-1)^k / (k ln k). Kunci: (1) |a_k| → 0; (2) Uji Integral pada 1/(k ln k) memberi ∞ (divergen); (3) Uji Kebergantian terpenuhi (turun dan menuju 0) -> Konvergen Bersyarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini mengasumsikan deret tidak memiliki suku nol tak berhingga yang memutus pola tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat langkah pembuktian dan mencegah kesalahan klasifikasi pada ujian maupun analisis teknis. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Absolute Convergence.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji Uji Kebergantian dulu pada ∑ (-1)^k / k³, lalu berhenti dengan menulis 'konvergen' tanpa melanjutkan uji ∑ |a_k| untuk mengetahui apakah mutlak atau bersyarat.</p>

  </details>

  <details>
  <summary><h3>E. Deret mutlak sebagai jaminan penataan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami Teorema Penataan Ulang Dirichlet dan Teorema Penataan Ulang Riemann sebagai perbedaan paling dramatis antara konvergensi mutlak dan konvergensi bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Dirichlet: setiap penataan ulang (rearrangement) suku deret konvergen mutlak tetap konvergen ke jumlah yang SAMA persis</li>
    <li>Teorema Riemann: suku-suku deret konvergen bersyarat dapat ditata ulang agar jumlahnya menjadi bilangan real apa pun, atau bahkan divergen ke +∞ / -∞</li>
    <li>Ilustrasi klasik penataan ulang deret harmonik berganti tanda 1 - 1/2 + 1/3 - 1/4 + ... = ln 2 menjadi 1/2 ln 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑ a_k konvergen mutlak ke S, maka untuk setiap permutasi (bijeksi) π: ℕ → ℕ, deret ∑ a_{π(k)} juga konvergen mutlak ke S. Jika ∑ a_k konvergen bersyarat, untuk setiap L ∈ ℝ ∪ {±∞}, ada permutasi π sehingga ∑ a_{π(k)} konvergen ke L (atau divergen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa status konvergensi sebelum menukar-nukar urutan penjumlahan suku. 2) Hanya lakukan penyusunan ulang atau pengelompokan suku secara bebas apabila deret sudah terbukti konvergen mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui H_alt = 1 - 1/2 + 1/3 - 1/4 + 1/5 - 1/6 + ... = ln 2. Jika kita tata ulang dengan mengambil 1 suku positif lalu 2 suku negatif: (1 - 1/2 - 1/4) + (1/3 - 1/6 - 1/8) + ... = (1/2 - 1/4) + (1/6 - 1/8) + ... = ½(1 - 1/2 + 1/3 - 1/4 + ...) = ½ ln 2! Jumlahnya berubah karena H_alt hanya konvergen bersyarat. Latihan: Mengapa deret ∑_{k=1}^{∞} (-1)^{k-1}/k² boleh dikelompokkan ulang suku positif dan negatifnya secara terpisah tanpa mengubah jumlahnya, sedangkan ∑ (-1)^{k-1}/k tidak boleh? Kunci: Karena ∑ (-1)^{k-1}/k² konvergen mutlak (masing-masing bagian positif dan negatifnya konvergen berhingga), sedangkan pada ∑ (-1)^{k-1}/k bagian positif dan negatifnya masing-masing divergen ke ±∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Riemann dengan konstruksi algoritma penataan ulang dibahas di Buku 39 (Landasan Formal).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan mendasar mengapa konvergensi mutlak sangat berharga dalam analisis dan komputasi numerik. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §9.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar-nukar urutan penjumlahan suku positif dan negatif pada deret konvergen bersyarat dan mengira hasil akhirnya pasti tetap sama.</p>

  </details>

  <details>
  <summary><h3>F. Menuliskan kesimpulan jenis konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kesimpulan tertulis yang lengkap, tepat istilah, dan mencantumkan uji pendukung untuk membedakan konvergen mutlak, konvergen bersyarat, dan divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kalimat kesimpulan standar: [Status] + [Nama Uji yang Memastikan] + [Verifikasi Syarat Utama]</li>
    <li>Perbedaan wajib penulisan: jangan hanya menulis 'konvergen' bila soal meminta klasifikasi lengkap</li>
    <li>Memeriksa konsistensi antara hasil uji nilai mutlak dan hasil uji deret asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan lengkap wajib menyebutkan salah satu dari tiga kategori baku: (1) Konvergen Mutlak, (2) Konvergen Bersyarat, atau (3) Divergen, disertai nama uji yang sah untuk masing-masing tahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan status ∑ |a_k| beserta ujinya. 2) Jika ∑ |a_k| divergen, nyatakan status ∑ a_k beserta ujinya. 3) Akhiri dengan satu kalimat putusan kategoris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penulisan yang tepat: 'Karena ∑ |(-1)^k / (k + 1)| = ∑ 1/(k+1) divergen oleh Uji Banding Batas terhadap ∑ 1/k, namun deret asal memenuhi b_k = 1/(k+1) monoton turun dan menuju 0 sehingga konvergen oleh Uji Kebergantian, maka deret ini KONVERGEN BERSYARAT.' Latihan: Koreksi kalimat kesimpulan berikut: 'Deret ∑ (-1)^k / k^3 konvergen menurut Uji Kebergantian karena 1/k^3 turun dan menuju 0.' Kunci: Kalimat tersebut kurang lengkap secara klasifikasi; seharusnya diuji ∑ 1/k^3 (p = 3 &gt; 1, konvergen) sehingga putusan tepatnya adalah KONVERGEN MUTLAK.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan format pelaporan standar yang dipakai pada Bab 17 dan Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan standar komunikasi matematis yang presisi sebelum memperdalam Uji Perbandingan Nilai Mutlak di Bab 15. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'konvergen mutlak karena memenuhi Uji Kebergantian' (Uji Kebergantian tidak pernah bisa membuktikan konvergensi mutlak).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Uji Perbandingan pada Nilai Mutlak Deret</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan penerapan Uji Perbandingan Langsung dan Uji Perbandingan Batas pada |a_k| untuk menangani deret yang mengandung fungsi trigonometri, tanda tak beraturan, dan suku campuran sebelum beralih ke kompilasi kesalahan di Bab 16.</p>

  <details>
  <summary><h3>A. Membentuk deret nilai mutlak pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan nilai mutlak pada setiap komponen a_k secara cermat dengan memanfaatkan ketaksamaan segitiga dan batas fungsi trigonometri maupun eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat |x · y| = |x| · |y| dan |(-1)^k| = 1</li>
    <li>Membatasi fungsi periodik: |sin(θ)| ≤ 1, |cos(θ)| ≤ 1, |arctan(x)| kurang dari π/2</li>
    <li>Memisahkan konstanta atau faktor positif di penyebut agar |a_k| ≥ 0 mudah dibaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membandingkan deret bertanda sembarang ∑ a_k, bentuk barisan tak negatif |a_k| menggunakan |x / y| = |x| / |y| (y ≠ 0) dan ketaksamaan segitiga |u + v| ≤ |u| + |v|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang tanda nilai mutlak pada a_k dan hilangkan (-1)^k menjadi 1. 2) Ganti faktor trigonometri terbatas seperti |sin(k)| atau |cos(k²)| dengan batas atasnya 1 (atau |arctan k| dengan π/2). 3) Pastikan hasilnya tetap berupa pecahan yang bisa dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_k = (cos(k²) - 2(-1)^k) / (k³ + 1), gunakan ketaksamaan segitiga: |a_k| ≤ (|cos(k²)| + 2|(-1)^k|) / (k³ + 1) ≤ (1 + 2) / (k³ + 1) = 3 / (k³ + 1) ≤ 3/k³. Latihan: Tentukan batas atas yang bersih untuk |a_k| pada a_k = (sin(3k) + (-1)^k · k) / (k^4 + 2). Kunci: |a_k| ≤ (1 + k) / (k^4 + 2) ≤ (k + k) / k^4 = 2/k³ untuk k ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik batas atas nilai mutlak hanya dapat membuktikan konvergensi mutlak (bukan divergensi!).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 7 dan Bab 14 untuk menangani fungsi-fungsi non-monoton yang tak terjangkau oleh AST. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketaksamaan terbalik dengan mengganti |sin(k)| oleh 1 pada pembilang saat ingin membuktikan divergensi.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan dengan deret p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan konvergensi mutlak deret bertanda campuran atau berosilasi dengan membandingkan |a_k| terhadap deret-p yang konvergen (p &gt; 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji ∑ sin(k) / k^p dan ∑ cos(k) / k^p untuk p &gt; 1</li>
    <li>Kasus deret dengan pangkat pecahan seperti |cos(k)| / (k√k + 1)</li>
    <li>Menangani suku pembilang polinomial bertanda campuran terhadap penyebut berderajat lebih tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat konstanta C &gt; 0 dan p &gt; 1 sehingga |a_k| ≤ C / k^p untuk semua k ≥ N, maka ∑ a_k konvergen mutlak (sehingga konvergen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batasi |a_k| dari atas hingga berbentuk konstanta dibagi polinomial/akar. 2) Sederhanakan hingga berbentuk C / k^p. 3) Pastikan p &gt; 1 dan simpulkan konvergen mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (arctan k · cos k) / (k^{5/2} + k). Karena |arctan k| kurang dari π/2 dan |cos k| ≤ 1, maka |a_k| ≤ (π/2) / k^{5/2}. Karena ∑ 1/k^{5/2} konvergen (p = 5/2 &gt; 1), deret asal konvergen mutlak. Latihan: Buktikan bahwa ∑_{k=1}^{∞} (-1)^k · √k / (k² + 3) konvergen mutlak dengan membandingkannya terhadap deret-p. Kunci: |a_k| = √k/(k²+3) ≤ √k/k² = 1/k^{3/2}; karena p = 3/2 &gt; 1, konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ∑ sin(k)/k (p = 1, tidak konvergen mutlak) memerlukan Uji Dirichlet dan berada di luar cakupan dasar Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 (Deret-p) dalam ranah nilai mutlak dan menyiapkan perbandingan geometri pada Subbab 15C. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4-§5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ∑ sin(k)/k divergen hanya karena |sin(k)/k| ≤ 1/k dan ∑ 1/k divergen (padahal ∑ sin(k)/k konvergen bersyarat!).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan dengan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan konvergensi mutlak deret bertanda campuran yang memuat eksponensial melalui perbandingan |a_k| terhadap deret geometri konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji deret seperti ∑ (sin k) / 2^k dan ∑ (-1)^k · cos(k) / e^k</li>
    <li>Menggabungkan faktorial atau akar dengan deret geometri pada nilai mutlaknya</li>
    <li>Menghitung batas atas mutlak jumlah deret |S| menggunakan jumlah deret geometri pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |a_k| ≤ C · r^k untuk semua k ≥ N dengan 0 ≤ r kurang dari 1, maka ∑ a_k konvergen mutlak, dan |∑_{k=N}^{∞} a_k| ≤ C · r^N / (1 - r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batasi faktor pembilang berosilasi atau polinomial oleh eksponensial yang tumbuh lebih lambat. 2) Bentuk perbandingan terhadap C · r^k dengan 0 ≤ r kurang dari 1. 3) Gunakan jumlah deret geometri pembanding bila diminta batas atas |S|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (2 sin k - 1) / 4^k, |a_k| ≤ (2|sin k| + 1) / 4^k ≤ 3 / 4^k = 3 · (1/4)^k. Karena ∑ 3(1/4)^k konvergen ke 3(1/4)/(1-1/4) = 1, deret asal konvergen mutlak dan |S| ≤ 1. Latihan: Tunjukkan bahwa ∑_{k=1}^{∞} cos(kπ/3) / 3^k konvergen mutlak dan tentukan batas atas |S|-nya. Kunci: |a_k| ≤ (1/3)^k, konvergen mutlak dengan |S| ≤ (1/3)/(1 - 1/3) = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rasio |r| &lt; 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil Bab 2 dan Subbab 14B untuk memperoleh tidak hanya status konvergensi, melainkan juga batas numerik jumlah deret. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.2 &amp; §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku k = 0 vs k = 1 saat menghitung batas atas jumlah deret pembanding geometri.</p>

  </details>

  <details>
  <summary><h3>D. Ketika perbandingan mutlak gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi ketika perbandingan terhadap nilai mutlak tidak menghasilkan kesimpulan (misalnya ∑ |a_k| divergen) dan menentukan langkah lanjutan yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: perbandingan memberi |a_k| ≤ 1/k (gagal karena batas atasnya divergen!)</li>
    <li>Kasus 2: ∑ |a_k| terbukti divergen, sehingga kemungkinan konvergen bersyarat masih terbuka</li>
    <li>Beralih ke Uji Kebergantian (Bab 13) atau Uji Divergensi jika pembandingan mutlak tidak konklusif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |a_k| ≤ b_k namun ∑ b_k divergen, uji tidak menentukan. Jika ∑ |a_k| terbukti divergen (misalnya |a_k| ≥ b_k divergen), itu HANYA menggugurkan konvergensi mutlak, belum membuktikan ∑ a_k divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika mendapati |a_k| ≤ 1/k, periksa apakah ada pangkat yang lebih tinggi tersembunyi; jika tidak, akui uji perbandingan mutlak tidak memadai. 2) Jika ∑ |a_k| divergen dan deret berbentuk (-1)^k b_k, langsung lanjut ke Uji Kebergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} (-1)^k / (k + sin² k), membatasi |a_k| ≤ 1/k gagal karena ∑ 1/k divergen; sebaliknya untuk k ≥ 1, |a_k| ≥ 1/(k + 1), sehingga ∑ |a_k| DIVERGEN (bukan konvergen mutlak!). Karena tanda bergantian dan (k + sin² k) tidak monoton naik? Cek: (k+1 + sin²(k+1)) - (k + sin² k) = 1 + sin²(k+1) - sin² k ≥ 1 + 0 - 1 = 0, jadi b_k = 1/(k + sin² k) tetap monoton turun dan menuju 0 -> KONVERGEN BERSYARAT oleh AST! Latihan: Mengapa |(-1)^k / (2k - 1)| ≤ 1/k gagal membuktikan konvergensi mutlak, dan bagaimana status sebenarnya deret tersebut? Kunci: |(-1)^k/(2k-1)| ≥ 1/(2k) sehingga ∑ |a_k| divergen; oleh AST deret asal konvergen, jadi Konvergen Bersyarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus sulit deret non-alternating dengan |a_k| ~ 1/k (seperti ∑ sin(k)/k) dicatat sebagai batas materi ke analisis lanjut (Uji Dirichlet).</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah ketelitian penalaran logika antara 'gagal membuktikan konvergen mutlak' dan 'divergen'. Sumber: Dawkins, Paul's Online Math Notes - Calculus II (2022), Absolute Convergence.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan deret divergen hanya karena ∑ |a_k| divergen atau karena |a_k| ≤ 1/k.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan bukti konvergensi mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun bukti tertulis konvergensi mutlak melalui uji perbandingan yang lengkap, ringkas, dan tahan audit (menyatakan ketaksamaan, indeks berlaku, nasib pembanding, dan kesimpulan ganda).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat elemen wajib bukti tertulis: (1) ketaksamaan |a_k| ≤ b_k berlaku untuk k ≥ N, (2) bukti ∑ b_k konvergen, (3) kesimpulan ∑ |a_k| konvergen oleh Uji Perbandingan, (4) kesimpulan ∑ a_k konvergen mutlak dan konvergen</li>
    <li>Menghindari lompatan logika tanpa menyebut nama uji</li>
    <li>Memastikan tidak ada klaim salah tentang nilai jumlah S kecuali diminta batas atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat bukti sahih: 'Untuk semua k ≥ N, 0 ≤ |a_k| ≤ b_k. Karena ∑ b_k konvergen [sebutkan alasan: deret-p / geometri], maka oleh Uji Perbandingan Langsung ∑ |a_k| konvergen. Jadi ∑ a_k konvergen mutlak, dan akibatnya ∑ a_k konvergen.'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis rantai ketaksamaan 0 ≤ |a_k| ≤ ... ≤ b_k disertai domain k ≥ N. 2) Nyatakan kekonvergenan ∑ b_k dengan alasannya (p &gt; 1 atau |r| &lt; 1). 3) Tarik kesimpulan konvergen mutlak dan konvergen berdasarkan Teorema Subbab 14B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh bukti lengkap untuk ∑_{k=1}^{∞} (-1)^k · cos(k) / (k² + 1): 'Untuk semua k ≥ 1, berlaku 0 ≤ |(-1)^k cos(k) / (k²+1)| ≤ 1/(k²+1) ≤ 1/k². Karena ∑_{k=1}^{∞} 1/k² adalah deret-p dengan p = 2 &gt; 1, deret tersebut konvergen. Oleh Uji Perbandingan Langsung, ∑ |a_k| konvergen, sehingga deret asal konvergen mutlak dan dengan demikian konvergen.' Latihan: Tulislah bukti lengkap konvergensi mutlak untuk ∑_{k=1}^{∞} sin(2k) / (k · 3^k). Kunci: Untuk k ≥ 1, 0 ≤ |sin(2k)/(k·3^k)| ≤ 1/(k·3^k) ≤ (1/3)^k; ∑ (1/3)^k konvergen (geometri, r=1/3 &lt; 1); oleh Uji Perbandingan ∑|a_k| konvergen -> deret asal konvergen mutlak (dan konvergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi standar penulisan bukti untuk seluruh soal analisis pada Bab 17 dan Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan membuka evaluasi kesalahan lazim di Bab 16. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ketaksamaan tanpa tanda nilai mutlak pada a_k yang bernilai negatif atau melupakan kesimpulan bahwa konvergen mutlak berimplikasi konvergen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum pada Deret Tak Hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah enam miskonsepsi paling sering terjadi saat menguji kekonvergenan deret tak hingga, lengkap dengan contoh penyangkal dan prosedur koreksinya.</p>

  <details>
  <summary><h3>A. Menyimpulkan konvergensi dari suku menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mematahkan kekeliruan logika konvers bahwa lim_{k→∞} a_k = 0 otomatis menjamin ∑ a_k konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan implikasi: konvergen → a_k → 0, bukan sebaliknya</li>
    <li>Contoh penyangkal klasik: deret harmonik ∑_{k=1}^{∞} 1/k</li>
    <li>Fungsi Uji Divergensi yang hanya mampu membuktikan divergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan (∑ a_k konvergen) ⇒ (lim_{k→∞} a_k = 0) benar, tetapi konversnya salah. Deret harmonik ∑ 1/k memiliki lim 1/k = 0 namun tetap divergen karena jumlah parsialnya tumbuh seperti ln N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung lim_{k→∞} a_k. 2) Jika hasilnya ≠ 0 atau tak ada, simpulkan divergen. 3) Jika hasilnya 0, nyatakan Uji Divergensi tidak menentukan dan lanjutkan ke uji lain (Integral, Banding, Rasio, atau Akar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} 1/√k, lim_{k→∞} 1/√k = 0, tetapi deret divergen karena merupakan deret-p dengan p = 1/2 ≤ 1. Latihan: Mengapa argumen 'karena lim_{k→∞} k/(k²+1) = 0 maka ∑ k/(k²+1) konvergen' keliru, dan bagaimana status sebenarnya? Kunci: Syarat a_k → 0 hanya syarat perlu, bukan cukup; melalui Uji Banding Batas dengan 1/k, lim (k/(k²+1))/(1/k) = 1 &gt; 0, sehingga deret sebenarnya divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju konvergensi barisan nol di luar kebutuhan uji deret dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali pelajaran Bab 5 dan Bab 3 agar pembaca tidak terjebak sesat pikir konvers. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'konvergen menurut Uji Divergensi karena limitnya 0'.</p>

  </details>

  <details>
  <summary><h3>B. Memakai uji rasio pada deret yang tidak cocok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi deret rasional dan aljabar yang selalu menghasilkan L = 1 pada Uji Rasio serta memilih uji pengganti yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan aljabar mengapa Uji Rasio memberi L = 1 pada suku rasional P(k)/Q(k)</li>
    <li>Pemborosan waktu saat memaksakan Uji Rasio pada deret-p atau fungsi akar</li>
    <li>Pengalihan cepat ke Uji Banding Batas atau Uji Integral</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang fungsi rasional a_k = P(k)/Q(k) berderajat berhingga, rasio |a_{k+1}/a_k| → 1 saat k → ∞, sehingga Uji Rasio selalu berakhir dengan putusan tak menentukan (L = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa struktur suku a_k terlebih dahulu. 2) Jika a_k hanya memuat polinomial dan akar aljabar tanpa faktor eksponensial c^k atau faktorial k!, lewati Uji Rasio. 3) Gunakan Uji Banding Batas terhadap pangkat dominan k^p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji ∑_{k=1}^{∞} (2k + 1)/(k³ + 5) dengan Uji Rasio menghasilkan L = 1 (gagal). Dengan Uji Banding Batas terhadap 1/k², rasio limitnya 2 &gt; 0 dan ∑ 1/k² konvergen, sehingga deret konvergen. Latihan: Tentukan uji yang tepat dan status kekonvergenan ∑_{k=1}^{∞} √k / (k² + 3). Kunci: Uji Rasio memberi L = 1 (tak menentukan); gunakan Uji Banding Batas dengan b_k = k^{1/2}/k² = 1/k^{3/2} (konvergen karena p = 3/2 &gt; 1), rasio limit = 1 &gt; 0, maka konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus khusus di mana Uji Raabe diperlukan saat L = 1; fokus pada penggantian uji baku kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peta keputusan Bab 12 untuk menghindari jalan buntu Uji Rasio. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira L = 1 pada Uji Rasio berarti deret divergen atau berhenti tanpa menguji ulang.</p>

  </details>

  <details>
  <summary><h3>C. Membalik arah uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahaya membalik pertidaksamaan pada Uji Perbandingan Langsung dan cara memperbaiki argumen dengan Uji Banding Batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat arah yang sah: 0 ≤ a_k ≤ b_k (b_k konvergen) dan 0 ≤ b_k ≤ a_k (b_k divergen)</li>
    <li>Mengapa a_k ≥ b_k dengan ∑ b_k konvergen tidak menghasilkan apa-apa</li>
    <li>Mengapa a_k ≤ b_k dengan ∑ b_k divergen tidak membuktikan konvergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 0 ≤ a_k ≤ b_k dan ∑ b_k divergen, deret ∑ a_k bisa konvergen maupun divergen. Sebaliknya, jika a_k ≥ b_k &gt; 0 dan ∑ b_k konvergen, ∑ a_k tetap tak dapat disimpulkan hanya dari pertidaksamaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan dugaan awal sifat deret (konvergen atau divergen). 2) Jika menduga konvergen, cari batas ATAS b_k yang konvergen (a_k ≤ b_k). 3) Jika menduga divergen, cari batas BAWAH b_k yang divergen (a_k ≥ b_k). 4) Jika pertidaksamaan berlawanan arah, beralihlah ke Uji Banding Batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=2}^{∞} 1/(k² - 1), karena 1/(k² - 1) &gt; 1/k², membandingkan dengan ∑ 1/k² yang konvergen tidak sah secara langsung. Perbaikan: pakai 1/(k² - 1) ≤ 2/k² untuk k ≥ 2, atau pakai Uji Banding Batas terhadap 1/k² (limit = 1 &gt; 0, konvergen). Latihan: Mengapa ketaksamaan 1/(k + 1) &lt; 1/k tidak cukup untuk menyimpulkan status ∑ 1/(k + 1), dan bagaimana cara membuktikannya? Kunci: ∑ 1/k divergen sehingga batas atas divergen tidak menentukan; bandingkan ke bawah 1/(k + 1) ≥ 1/(2k) untuk k ≥ 1 (divergen) atau pakai Uji Banding Batas dengan 1/k.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup deret bersuku positif; perbandingan nilai mutlak merujuk ke Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas logika Uji Perbandingan Langsung (Bab 7) dan solusinya pada Bab 8. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena 1/(k²-1) &gt; 1/k² dan ∑ 1/k² konvergen, maka ∑ 1/(k²-1) konvergen'.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan syarat uji akar dan uji integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh hipotesis awal (positif, kontinu, monoton turun untuk Uji Integral; nilai mutlak untuk Uji Akar) diverifikasi sebelum menarik kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat mutlak Uji Integral: f(x) &gt; 0, kontinu, dan tak naik pada [N, ∞)</li>
    <li>Bahaya menerapkan Uji Integral pada fungsi berosilasi seperti (sin x)/x</li>
    <li>Keharusan tanda mutlak pada Uji Akar serta kekeliruan limit e^c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Integral hanya sah apabila fungsi pengait f(x) memenuhi f(x) &gt; 0, kontinu, dan monoton turun pada [N, ∞). Sementara pada Uji Akar, mengabaikan nilai mutlak |a_k| atau salah mengevaluasi bentuk 1^∞ sering memicu kesimpulan keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebelum mengintegralkan, buktikan f'(x) ≤ 0 untuk x ≥ N dan periksa tidak ada asimtot tegak di [N, ∞). 2) Sebelum memangkatkan 1/k pada Uji Akar, pasang tanda mutlak |a_k| dan evaluasi bentuk (1 + c/k)^k dengan limit eksponensial baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = (sin² x)/x², f(x) tidak monoton turun meskipun integralnya berhingga; syarat turun harus dicek sebelum memakai Uji Integral secara langsung (lebih aman pakai Uji Perbandingan ≤ 1/x²). Latihan: Periksa syarat Uji Integral untuk a_k = k / (k² + 1) untuk k ≥ 1. Kunci: f(x) = x/(x²+1) positif dan kontinu pada [1, ∞); turunannya f'(x) = (1 - x²)/(x²+1)² ≤ 0 untuk x ≥ 1, sehingga ketiga syarat terpenuhi dan integralnya ∫_1^∞ x/(x²+1) dx = ∞ (divergen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan Uji Integral ke fungsi yang berosilasi teredam; kasus berosilasi ditangani lewat Uji Perbandingan atau Uji Dirichlet pada tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kedisiplinan verifikasi hipotesis dari Bab 6 dan Bab 11. Sumber: Stewart, Calculus: Early Transcendentals, 8th ed. (2016), §11.3 &amp; §11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung integral tak wajar tanpa memeriksa turunan f'(x) ≤ 0.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan memeriksa hanya b_k → 0 tanpa mengecek kemonotonan b_{k+1} ≤ b_k atau salah menukar syarat konvergensi mutlak dan bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keharusan dua syarat Uji Leibniz: b_{k+1} ≤ b_k (akhirnya) DAN lim b_k = 0</li>
    <li>Contoh penyangkal saat b_k → 0 tetapi tidak monoton turun</li>
    <li>Pembedaan tegas antara konvergen bersyarat dan konvergen mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret ∑ (-1)^{k+1} b_k dengan b_k &gt; 0, syarat lim b_k = 0 saja belum cukup; b_k juga harus monoton turun (b_{k+1} ≤ b_k) untuk k cukup besar. Selain itu, uji kebergantian tidak pernah dapat membuktikan konvergensi mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji ∑ |a_k| lebih dulu untuk mengecek konvergensi mutlak. 2) Jika ∑ |a_k| divergen, terapkan Uji Kebergantian pada b_k. 3) Buktikan b_{k+1} ≤ b_k (secara aljabar atau turunan f'(x) ≤ 0) dan lim_{k→∞} b_k = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=2}^{∞} (-1)^k · ln(k)/k, b_k = ln(k)/k → 0 dan f'(x) = (1 - ln x)/x² &lt; 0 untuk x &gt; e (berlaku untuk k ≥ 3), maka deret konvergen bersyarat (karena ∑ ln(k)/k &gt; ∑ 1/k divergen). Latihan: Apakah deret ∑_{k=1}^{∞} (-1)^k (2k / (3k + 1)) konvergen menurut Uji Kebergantian? Kunci: Tidak; lim b_k = 2/3 ≠ 0, sehingga deret langsung divergen menurut Uji Divergensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penataan ulang suku pada deret konvergen bersyarat (Teorema Riemann) secara pembuktian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkokoh konsep Bab 13 dan Bab 14 tentang hirarki konvergensi deret bertanda campuran. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan deret ∑ (-1)^k / k konvergen mutlak hanya karena memenuhi Uji Kebergantian.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan mencampur jumlah dan suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konsep suku ke-k (a_k), jumlah parsial ke-N (S_N), dan jumlah total deret (S) dalam perhitungan maupun penarikan kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan a_k → L versus S_N → S</li>
    <li>Kesalahan mengira hasil Uji Rasio/Akar L adalah nilai jumlah deret</li>
    <li>Kesalahan mengira lim a_k = 0 berarti jumlah deretnya sama dengan 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai limit L pada Uji Rasio atau Uji Akar hanya mengklasifikasikan sifat konvergensi (dibandingkan terhadap 1), bukan nilai jumlah deret S. Jumlah deret S = lim_{N→∞} S_N umumnya hanya bisa dihitung eksak pada deret geometri dan deret teleskopik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan simbol a_k (suku individual) dan S_N = ∑_{k=1}^N a_k (jumlah parsial). 2) Jangan pernah menyamakan L dari Uji Rasio/Akar dengan S. 3) Gunakan rumus a/(1-r) hanya jika deret terbukti geometrik dengan |r| &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} k/2^k, Uji Rasio memberi L = 1/2 &lt; 1 (konvergen), namun jumlah deretnya adalah 2, bukan 1/2. Latihan: Jika sebuah deret geometri ∑_{k=0}^{∞} 3·(1/4)^k diuji dengan Uji Akar, berapakah nilai L dan berapakah jumlah deret S yang sebenarnya? Kunci: Uji Akar memberi L = 1/4 (menunjukkan konvergen), sedangkan jumlah eksak deret geometri adalah S = 3 / (1 - 1/4) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik mencari jumlah eksak deret non-geometri menggunakan diferensiasi/integrasi deret pangkat (dibahas di Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah konseptual antara definisi jumlah parsial (Bab 1 &amp; Bab 3) dan nilai uji (Bab 10 &amp; Bab 11). Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Series Basics.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jumlah deret sama dengan L hasil Uji Rasio atau sama dengan limit suku ke-k.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Uji Konvergensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pemilihan uji konvergensi secara mandiri pada berbagai tipe deret campuran, mulai dari bentuk rasional hingga trigonometri, disertai justifikasi langkah demi langkah.</p>

  <details>
  <summary><h3>A. Latihan deret rasional dan akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kekonvergenan deret yang memuat fungsi rasional dan bentuk akar aljabar dengan Uji Banding Batas atau Uji Deret-p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan derajat efektif pembilang dan penyebut yang memuat akar</li>
    <li>Memilih deret pembanding 1/k^p yang tepat</li>
    <li>Menyimpulkan konvergen mutlak, konvergen, atau divergen dengan rapi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bentuk rasional/akar ∑ P(k)/Q(k) dengan derajat efektif pembilang d_P dan penyebut d_Q, perilaku asimtotiknya mengikuti 1/k^{d_Q - d_P}; deret konvergen jika d_Q - d_P &gt; 1 dan divergen jika d_Q - d_P ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi pangkat tertinggi k di pembilang dan penyebut (termasuk akar seperti √(k^3) = k^{3/2}). 2) Bentuk deret pembanding b_k = 1/k^{d_Q - d_P}. 3) Terapkan Uji Banding Batas dan periksa hasil limit c ∈ (0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} √(k + 1) / (k² + 3k + 2). Pangkat dominan adalah k^{1/2}/k² = 1/k^{3/2}. Dengan Uji Banding Batas terhadap ∑ 1/k^{3/2} (konvergen, p = 3/2 &gt; 1), limit rasionya adalah 1 &gt; 0, sehingga deret konvergen. Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} (2k + 3) / √(k⁵ + 4). Kunci: Pangkat dominan k / k^{5/2} = 1/k^{3/2}; dengan Uji Banding Batas terhadap ∑ 1/k^{3/2}, limit rasionya = 2 &gt; 0, maka deret konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup suku positif atau bertanda tetap pada bentuk aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7, Bab 8, dan Bab 9 secara terpadu. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan pangkat akar, misalnya menganggap √(k⁵ + 4) berderajat k^{5} bukan k^{5/2}.</p>

  </details>

  <details>
  <summary><h3>B. Latihan deret dengan faktorial dan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih secara tepat antara Uji Rasio dan Uji Akar pada deret yang memadukan faktorial k!, eksponensial c^k, serta pangkat bergantung k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai Uji Rasio (kehadiran faktorial k! atau (2k)!)</li>
    <li>Kapan memakai Uji Akar (bentuk keseluruhan berpangkat k atau k²)</li>
    <li>Penyederhanaan suku faktorial dan batas eksponensial e</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktorial (k!, (2k)!, k^k) paling efektif diselesaikan dengan Uji Rasio, sedangkan suku berbentuk (f(k))^k atau (f(k))^{k²} paling cepat diselesaikan dengan Uji Akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek keberadaan faktorial; jika ada, terapkan Uji Rasio dan sederhanakan (k+1)!/k! = k+1. 2) Jika seluruh suku berpangkat k atau k², terapkan Uji Akar. 3) Cek kasus batas L = 1 dengan Uji Divergensi jika muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (k!)² / (2k)!. Dengan Uji Rasio: |a_{k+1}/a_k| = ((k+1)!)²/(2k+2)! · (2k)!/(k!)² = (k+1)² / ((2k+2)(2k+1)) → 1/4 &lt; 1, sehingga konvergen mutlak. Latihan: Tentukan kekonvergenan ∑_{k=1}^{∞} (3^k · k!) / k^k menggunakan Uji Rasio. Kunci: |a_{k+1}/a_k| = 3 · (k/(k+1))^k → 3/e ≈ 1,1036 &gt; 1 (karena e ≈ 2,718), sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hampiran Stirling untuk k! pada tingkat analisis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan keterampilan Bab 10 dan Bab 11 pada soal campuran. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Ratio &amp; Root Tests.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru mengira (2(k+1))! sama dengan (2k+1)! padahal seharusnya (2k+2)! = (2k+2)(2k+1)(2k)!.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan deret bertanda campuran ke dalam kategori konvergen mutlak, konvergen bersyarat, atau divergen secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur tiga tahap klasifikasi: uji |a_k| → uji kebergantian → putusan akhir</li>
    <li>Verifikasi b_{k+1} ≤ b_k lewat selisih atau turunan</li>
    <li>Menangkap jebakan suku ke-k tidak menuju 0 di deret berganti tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi lengkap deret ∑ (-1)^k b_k selalu dimulai dari pemeriksaan ∑ |a_k|; jika divergen, barulah diperiksa syarat Uji Kebergantian (lim b_k = 0 dan b_k monoton turun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa lim b_k; jika ≠ 0, langsung simpulkan divergen. 2) Uji konvergensi mutlak ∑ b_k. 3) Jika ∑ b_k divergen, buktikan b_{k+1} ≤ b_k dan lim b_k = 0 untuk menyimpulkan konvergen bersyarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (-1)^{k+1} / (k + √k). Pertama, ∑ 1/(k + √k) divergen (Uji Banding Batas dengan 1/k memberi limit 1 &gt; 0). Kedua, b_k = 1/(k + √k) jelas turun dan menuju 0, sehingga deret konvergen bersyarat. Latihan: Klasifikasikan ∑_{k=1}^{∞} (-1)^k · k / (k² + 4) sebagai konvergen mutlak, konvergen bersyarat, atau divergen. Kunci: ∑ k/(k²+4) divergen (Uji Banding Batas dengan 1/k), b_k = k/(k²+4) turun untuk k ≥ 2 (turunan (4-x²)/(x²+4)² ≤ 0) dan menuju 0, jadi konvergen bersyarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup faktor osilasi (-1)^k dan (-1)^{k+1}, belum membahas deret umum berosilasi cos(kθ) yang memerlukan transformasi Abel.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penerapan penuh Bab 13 dan Bab 14. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan konvergen bersyarat tanpa mengecek apakah ∑ |a_k| sebenarnya sudah konvergen mutlak.</p>

  </details>

  <details>
  <summary><h3>D. Latihan deret trigonometri dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kekonvergenan deret yang memuat fungsi sin, cos, arctan, atau ln dengan kombinasi Uji Perbandingan, Uji Banding Batas, dan Uji Integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan batas trigonometri: |sin u| ≤ 1, |sin u| ≤ |u|, serta 0 &lt; arctan(k) &lt; π/2</li>
    <li>Pertumbuhan logaritma ln k yang lebih lambat dari k^ε (ε &gt; 0)</li>
    <li>Uji Integral pada bentuk 1/(k (ln k)^p)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku trigonometri berosilasi ditangani lewat ketaksamaan |sin x| ≤ 1 atau |sin x| ≤ |x| bersama Uji Perbandingan Nilai Mutlak, sedangkan suku logaritma dipecah melalui fakta bahwa ln k tumbuh lebih lambat dari sembarang pangkat k^ε (ε &gt; 0) atau melalui Uji Integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk sin/cos pada deret berosilasi, uji nilai mutlaknya terlebih dahulu memakai batas 1 atau sifat sin(1/k) ~ 1/k. 2) Untuk bentuk 1/(k(ln k)^p), gunakan Uji Integral dengan substitusi u = ln x. 3) Untuk ln k di pembilang/penyebut terhadap k^p, manfaatkan batas ln k &lt; k^ε untuk k besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=2}^{∞} 1 / (k (ln k)²). Dengan Uji Integral, ∫_2^∞ 1/(x (ln x)²) dx = [-1/ln x]_2^∞ = 1/ln 2 (berhingga), maka deret konvergen. Latihan: Tentukan kekonvergenan ∑_{k=1}^{∞} sin(1/k²) dan ∑_{k=1}^{∞} cos(k)/k². Kunci: Pertama, sin(1/k²) ~ 1/k² &gt; 0, dengan Uji Banding Batas terhadap ∑ 1/k² limitnya = 1 &gt; 0 (konvergen). Kedua, |cos(k)/k²| ≤ 1/k², oleh Uji Perbandingan Nilai Mutlak deret konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret ∑ sin(k)/k atau ∑ cos(k)/k yang memerlukan Uji Dirichlet (dibahas pada analisis lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 6, Bab 8, dan Bab 15 pada fungsi transenden. Sumber: Stewart, Calculus: Early Transcendentals, 8th ed. (2016), §11.4 &amp; §11.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lim_{k→∞} sin(k) = 0 atau menganggap ∑ ln(k)/k² divergen karena adanya ln(k).</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan alasan pemilihan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun argumen matematis yang terstruktur, lengkap dengan verifikasi syarat uji sebelum menyatakan putusan konvergen atau divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur bukti tiga bagian: identifikasi uji, verifikasi syarat, dan kesimpulan</li>
    <li>Menghindari pernyataan melompat tanpa dasar komputasi</li>
    <li>Memilih uji yang paling ringkas dan minim risiko error aljabar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban uji deret yang sah dalam penulisan akademik harus memuat: (1) nama uji yang dipilih, (2) pembuktian bahwa seluruh hipotesis uji terpenuhi, dan (3) perhitungan eksplisit yang mengarah pada putusan akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis nama uji di awal. 2) Verifikasi kondisi awal (positif, turun, atau kontinu bila disyaratkan). 3) Tampilkan perhitungan limit atau integral secara lengkap. 4) Akhiri dengan kalimat kesimpulan yang tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji ∑_{k=1}^{∞} (k + 1)/3^k: 'Pilih Uji Rasio. Hitung L = lim_{k→∞} |(k+2)/3^{k+1} · 3^k/(k+1)| = lim_{k→∞} (k+2)/(3(k+1)) = 1/3. Karena L = 1/3 &lt; 1, menurut Uji Rasio deret konvergen mutlak.' Latihan: Tuliskan alasan pemilihan uji dan kesimpulan lengkap untuk ∑_{k=1}^{∞} (5^k) / (k² + 1). Kunci: Gunakan Uji Divergensi: lim_{k→∞} 5^k/(k²+1) = ∞ ≠ 0 (karena pertumbuhan eksponensial 5^k mengalahkan polinomial k²+1, dapat dicek via aturan L'Hôpital dua kali), sehingga menurut Uji Divergensi deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada standar penulisan pembuktian kalkulus tingkat sarjana awal, bukan pembuktian formal epsilon-N.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peta keputusan Bab 12 menjadi komunikasi matematis tertulis yang rapi. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan kata 'konvergen' atau 'konvergen karena Uji Rasio' tanpa menuliskan nilai limit L dan perbandingannya terhadap 1.</p>

  </details>

  <details>
  <summary><h3>F. Latihan memeriksa jawaban sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan metode verifikasi silang (uji alternatif, cek suku awal, dan uji divergensi cepat) untuk memvalidasi kebenaran hasil uji konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi cepat dengan Uji Divergensi dan perilaku asimtotik</li>
    <li>Menggunakan uji kedua yang independen untuk mengonfirmasi kasus meragukan</li>
    <li>Mendeteksi kesalahan tanda, indeks awal, dan kesalahan aljabar limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan kekonvergenan yang benar harus konsisten di seluruh uji yang syaratnya terpenuhi; bila dua uji yang sah menghasilkan putusan bertentangan, pasti terdapat kesalahan perhitungan atau pelanggaran hipotesis pada salah satu uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu cek cepat lim a_k = 0 sebagai penyaring awal. 2) Cek ulang apakah pangkat efektif sesuai dengan kategori konvergensi (p &gt; 1 vs p ≤ 1). 3) Jika memungkinkan, verifikasi ulang memakai uji kedua yang berbeda (misal Banding Batas setelah Uji Integral).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang menyimpulkan ∑_{k=1}^{∞} k/(2k+1) konvergen melalui Uji Perbandingan yang salah. Cek silang dengan Uji Divergensi segera mengungkap lim k/(2k+1) = 1/2 ≠ 0, sehingga jawaban awal pasti salah. Latihan: Seseorang mengklaim ∑_{k=2}^{∞} 1/(k · ln k) konvergen karena mirip dengan ∑ 1/k^p. Lakukan cek silang untuk memverifikasi atau membantah klaim tersebut! Kunci: Klaim salah; melalui Uji Integral ∫_2^∞ 1/(x ln x) dx = [ln(ln x)]_2^∞ = ∞, deret ini sebenarnya divergen (tumbuh lebih lambat dari 1/k^p untuk setiap p &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi numerik berbasis komputer; seluruh pemeriksaan dilakukan secara analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan diagnostik Bab 16 sebagai kontrol kualitas mandiri sebelum masuk ke Bab 18-20. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu kali perhitungan tanpa mengecek ulang batas syarat uji atau perilaku suku besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Deret Fungsi dan Kekonvergenannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani deret bilangan konstan di Buku 30 menuju deret pangkat di Buku 31 dengan memperkenalkan konsep deret fungsi ∑ f_k(x) dan daerah kekonvergenan bergantung x.</p>

  <details>
  <summary><h3>A. Deret fungsi dan jumlah parsialnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas konsep deret bilangan ke deret yang suku-sukunya merupakan fungsi variabel x serta mendefinisikan jumlah parsial S_N(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum deret fungsi ∑_{k=1}^{∞} f_k(x)</li>
    <li>Jumlah parsial sebagai barisan fungsi S_N(x) = ∑_{k=1}^N f_k(x)</li>
    <li>Konvergensi titik demi titik (pointwise) pada nilai x tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan barisan fungsi {f_k(x)} pada suatu domain D, deret fungsi ∑_{k=1}^{∞} f_k(x) dikatakan konvergen di titik x_0 jika deret bilangan konstan ∑_{k=1}^{∞} f_k(x_0) konvergen. Jumlah parsial ke-N diberikan oleh S_N(x) = ∑_{k=1}^N f_k(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan nilai x tertentu (misalnya x = 0 atau x = 1) ke dalam f_k(x). 2) Perlakukan hasilnya sebagai deret bilangan biasa. 3) Evaluasi kekonvergenannya dengan uji deret yang telah dipelajari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk deret fungsi ∑_{k=0}^{∞} x^k, pada x = 1/2 deret menjadi ∑ (1/2)^k yang konvergen ke 2, sedangkan pada x = 2 deret menjadi ∑ 2^k yang divergen. Latihan: Tentukan nilai S_3(x) dan status konvergensi di x = 1 untuk deret fungsi ∑_{k=1}^{∞} x^k / k². Kunci: S_3(x) = x + x²/4 + x³/9; di x = 1, deret menjadi ∑ 1/k² yang konvergen (deret-p dengan p = 2 &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konvergensi titik demi titik (pointwise); konvergensi seragam (uniform convergence) merupakan materi Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret bilangan (Bab 1-17) dengan deret fungsi sebagai pintu gerbang ke Buku 31. Sumber: Bartle &amp; Sherbert, Introduction to Real Analysis, 4th ed. (2011), §9.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan variabel x seolah-olah selalu bernilai tetap positif saat menyederhanakan pangkat atau nilai mutlak.</p>

  </details>

  <details>
  <summary><h3>B. Daerah kekonvergenan deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan himpunan seluruh nilai x yang membuat sebuah deret fungsi ∑ f_k(x) konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi daerah kekonvergenan D_konv = {x ∈ ℝ : ∑ f_k(x) konvergen}</li>
    <li>Menemukan daerah kekonvergenan deret fungsi geometri ∑ (g(x))^k</li>
    <li>Menguji titik batas daerah secara terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah kekonvergenan suatu deret fungsi adalah himpunan semua bilangan real x yang membuat deret tersebut konvergen. Untuk deret berbentuk ∑ a·(g(x))^k, daerah kekonvergenannya ditentukan tepat oleh pertidaksamaan |g(x)| &lt; 1 (kecuali jika a = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika berbentuk geometrik ∑ (g(x))^k, selesaikan |g(x)| &lt; 1 untuk memperoleh selang terbuka. 2) Periksa titik ujung saat |g(x)| = 1 satu per satu. 3) Tuliskan daerah kekonvergenan akhir dalam notasi selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=0}^{∞} (2x - 1)^k konvergen jika dan hanya jika |2x - 1| &lt; 1, yakni -1 &lt; 2x - 1 &lt; 1 atau 0 &lt; x &lt; 1. Pada x = 0 dan x = 1 sukunya (-1)^k dan 1^k yang divergen, jadi daerah kekonvergenannya adalah (0, 1). Latihan: Tentukan daerah kekonvergenan deret fungsi ∑_{k=1}^{∞} (x / (x + 2))^k (untuk x ≠ -2). Kunci: Konvergen jika |x/(x+2)| &lt; 1 ⇔ |x| &lt; |x+2| ⇔ x² &lt; x² + 4x + 4 ⇔ 4x &gt; -4 ⇔ x &gt; -1. Jadi daerah kekonvergenannya adalah (-1, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daerah kekonvergenan di bidang bilangan kompleks; pembahasan dibatasi pada bilangan real ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep deret geometri (Bab 2) menjadi pertidaksamaan fungsi. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap x = 1 pada pertidaksamaan |g(x)| &lt; 1 ikut konvergen tanpa mengecek titik batas.</p>

  </details>

  <details>
  <summary><h3>C. Uji rasio pada deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Uji Rasio terhadap suku f_k(x) yang bergantung pada x untuk menemukan selang kekonvergenan mutlak dan memisahkan titik batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung L(x) = lim_{k→∞} |f_{k+1}(x) / f_k(x)| sebagai fungsi dari x</li>
    <li>Menyelesaikan pertidaksamaan L(x) &lt; 1 untuk konvergensi mutlak</li>
    <li>Menguji titik-titik di mana L(x) = 1 secara manual dengan uji lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memperlakukan x sebagai parameter tetap, Uji Rasio menghasilkan L(x) = lim_{k→∞} |f_{k+1}(x)/f_k(x)|. Deret konvergen mutlak untuk semua x dengan L(x) &lt; 1 dan divergen untuk semua x dengan L(x) &gt; 1; titik-titik yang memenuhi L(x) = 1 wajib diuji satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung L(x) sambil menjaga tanda mutlak di sekitar ekspresi x. 2) Selesaikan L(x) &lt; 1. 3) Substitusikan nilai x pembuat L(x) = 1 ke deret awal dan tentukan status tiap titik ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} x^k / k, L(x) = lim_{k→∞} |x^{k+1}/(k+1) · k/x^k| = |x|. Maka L(x) &lt; 1 memberi -1 &lt; x &lt; 1 (konvergen mutlak). Uji batas: di x = 1 menjadi ∑ 1/k (divergen); di x = -1 menjadi ∑ (-1)^k/k (konvergen bersyarat). Jadi selang kekonvergenannya [-1, 1). Latihan: Gunakan Uji Rasio untuk menemukan selang kekonvergenan ∑_{k=1}^{∞} (x - 3)^k / (k · 2^k). Kunci: L(x) = |x-3|/2 &lt; 1 ⇔ 1 &lt; x &lt; 5. Uji batas: x = 1 → ∑ (-1)^k/k (konvergen); x = 5 → ∑ 1/k (divergen). Selang kekonvergenan: [1, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan Uji Rasio dan Uji Akar pada bentuk deret fungsi sederhana; sifat aljabar jari-jari kekonvergenan dibahas mendalam di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Uji Rasio (Bab 10) untuk memproduksi selang kekonvergenan sebagai pengantar langsung Buku 31. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Power Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda mutlak pada |x| saat menyelesaikan L(x) &lt; 1 sehingga kehilangan separuh selang negatifnya.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi jumlah dan sifatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana deret fungsi yang konvergen pada domain D mendefinisikan sebuah fungsi baru f(x) = ∑_{k=1}^{∞} f_k(x) beserta nilai dan daerah asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi jumlah f(x) pada daerah kekonvergenannya</li>
    <li>Contoh eksplisit fungsi rasional yang diwakili deret geometri ∑ x^k = 1/(1-x)</li>
    <li>Pratinjau sifat kekontinuan dan operasi aljabar pada daerah konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah kekonvergenannya D, deret fungsi ∑_{k=1}^{∞} f_k(x) mendefinisikan sebuah fungsi bernilai real f(x) yang nilai di setiap x ∈ D adalah limit dari jumlah parsial S_N(x). Sebagai contoh dasar, f(x) = ∑_{k=0}^{∞} x^k = 1/(1 - x) untuk |x| &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan daerah kekonvergenan D terlebih dahulu agar f(x) terdefinisi sah. 2) Untuk deret geometri, nyatakan fungsi jumlahnya secara tertutup sebagai a(x)/(1 - r(x)). 3) Ingat bahwa rumus tertutup hanya berlaku pada D, bukan di luar D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=0}^{∞} (-1)^k x^{2k} memiliki rasio r = -x². Ia konvergen pada |x| &lt; 1 dan fungsi jumlahnya adalah f(x) = 1 / (1 - (-x²)) = 1 / (1 + x²). Meskipun 1/(1 + x²) terdefinisi di x = 2, deretnya tidak sama dengan 1/5 di x = 2 karena deret divergen di sana! Latihan: Nyatakan fungsi jumlah f(x) dan domain berlakunya untuk ∑_{k=0}^{∞} 3 · (x/2)^k. Kunci: f(x) = 3 / (1 - x/2) = 6 / (2 - x), berlaku khusus pada selang -2 &lt; x &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema turunan dan integral suku demi suku pada deret fungsi (materi inti Buku 31 dan Buku 39).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi representasi fungsi melalui deret tak hingga sebelum memasuki Buku 31 dan Buku 32. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §6.1-§6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai fungsi tertutup 1/(1-x) dengan deret ∑ x^k di luar selang (-1, 1), misalnya mengira 1 + 2 + 4 + ... = -1.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan deret fungsi dengan deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali struktur khusus deret pangkat ∑ c_k (x - a)^k sebagai subkelas utama dari deret fungsi dan menghubungkan Buku 30 ke Buku 31.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum deret pangkat berpusat di a: ∑_{k=0}^{∞} c_k (x - a)^k</li>
    <li>Perbedaan deret fungsi umum (misal ∑ sin(kx)/k²) dengan deret pangkat</li>
    <li>Peta jalan menuju Buku 31 (jari-jari, selang, turunan, dan integral deret pangkat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat berpusat di a adalah deret fungsi khusus berbentuk ∑_{k=0}^{∞} c_k (x - a)^k dengan koefisien c_k konstan. Berbeda dari deret fungsi umum yang daerah konvergensinya bisa terpecah, daerah kekonvergenan deret pangkat selalu berupa satu titik {a}, sebuah selang simetris di sekitar a, atau seluruh ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah setiap suku berbentuk koefisien konstan dikali (x - a)^k. 2) Identifikasi pusat deret a dan koefisien c_k. 3) Gunakan Uji Rasio atau Uji Akar seperti di Subbab C untuk menemukan batas daerahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deret ∑_{k=0}^{∞} (x - 2)^k / k! adalah deret pangkat berpusat di a = 2 dengan c_k = 1/k!, sedangkan ∑_{k=1}^{∞} cos(kx) / k² adalah deret fungsi (trigonometri) yang bukan deret pangkat. Latihan: Identifikasi pusat a, koefisien c_k, serta apakah deret ∑_{k=1}^{∞} (x + 1)^k / 5^k termasuk deret pangkat atau bukan! Kunci: Ya, ini deret pangkat dengan pusat a = -1, koefisien c_k = 1/5^k, dan konvergen pada |x+1| &lt; 5 yaitu (-6, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan definisi dan perbedaan struktural; seluruh teori lanjutan deret pangkat menjadi bahasan Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani akhir Buku 30 langsung ke awal Buku 31 (Deret Pangkat dan Radius Konvergensi). Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira deret seperti ∑ 1/(x^k + 1) atau ∑ x^{-k} merupakan deret pangkat standar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Aplikasi Menghitung Nilai Konstanta melalui Deret</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menghitung taksiran numerik konstanta matematika dan jumlah deret tak hingga konvergen secara terkendali dengan batas galat (error bound) yang terukur.</p>

  <details>
  <summary><h3>A. Menaksir jumlah dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah jumlah deret S menjadi jumlah parsial S_N dan sisa (remainder) R_N = S - S_N untuk mengendalikan galat hampiran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sisa ke-N: R_N = S - S_N = ∑_{k=N+1}^{∞} a_k</li>
    <li>Hubungan jumlah parsial dan ketelitian: |S - S_N| = |R_N| ≤ batas galat</li>
    <li>Menentukan N minimum agar |R_N| &lt; ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret konvergen dengan jumlah S, sisa ke-N adalah R_N = S - S_N = ∑_{k=N+1}^{∞} a_k. Jika dapat dibuktikan |R_N| ≤ B(N) dan dipilih N sehingga B(N) &lt; ε, maka S_N menghampiri S dengan galat kurang dari ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan nilai eksak sebagai S = S_N + R_N. 2) Cari rumus batas atas B(N) untuk |R_N| sesuai jenis deretnya. 3) Selesaikan pertidaksamaan B(N) &lt; ε untuk mendapatkan jumlah suku N yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu deret memiliki batas sisa |R_N| ≤ 1/(N+1)! dan kita ingin galat &lt; 0,001, cukup pilih N sehingga (N+1)! &gt; 1000. Karena 6! = 720 dan 7! = 5040 &gt; 1000, maka N = 6 sudah mencukupi. Latihan: Jika diketahui |R_N| ≤ 1/(2N²) untuk suatu deret, berapa nilai N terkecil agar galatnya kurang dari 0,01? Kunci: 1/(2N²) &lt; 1/100 ⇔ N² &gt; 50, sehingga N terkecil adalah 8 (karena 8² = 64 &gt; 50).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis galat pembulatan mesin (floating-point); pembahasan hanya mencakup galat pemotongan analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konvergensi deret (Bab 3) dengan komputasi nilai hampiran di Bab 19. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3 &amp; §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S_N pasti lebih kecil dari S pada semua jenis deret, padahal pada deret berganti tanda S_N bergantian lebih besar dan lebih kecil dari S.</p>

  </details>

  <details>
  <summary><h3>B. Taksiran deret geometri dan batas sisanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa R_N secara eksak pada deret geometri serta menggunakan perbandingan geometri untuk membatasi sisa deret yang didominasi oleh deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sisa eksak deret geometri: R_N = a · r^{N+1} / (1 - r) (mulai k = 0)</li>
    <li>Taksiran galat mutlak |R_N| = |a|·|r|^{N+1} / |1 - r|</li>
    <li>Membatasi sisa deret lain dengan deret geometri konvergen (misal melalui Uji Rasio)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret geometri ∑_{k=0}^{∞} a r^k dengan |r| &lt; 1, sisa setelah jumlah parsial S_N = ∑_{k=0}^N a r^k bernilai eksak R_N = a r^{N+1} / (1 - r). Jika suku berekor memenuhi |a_k| ≤ M r^k untuk k &gt; N, maka |R_N| ≤ M r^{N+1}/(1 - r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi suku pertama ekor a_{N+1} dan rasio r. 2) Hitung |R_N| = |a_{N+1}| / (1 - r) untuk deret geometri atau batas atasnya. 3) Tentukan N sehingga batas sisa lebih kecil dari toleransi yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=0}^{∞} (1/3)^k, untuk S_4 (5 suku pertama dari k=0 sampai 4), sisa eksaknya adalah R_4 = (1/3)^5 / (1 - 1/3) = (1/243) / (2/3) = 1/162 ≈ 0,00617. Latihan: Tentukan N terkecil sehingga jumlah parsial S_N = ∑_{k=0}^N (1/2)^k menghampiri jumlah eksak S = 2 dengan galat kurang dari 0,001! Kunci: |R_N| = (1/2)^{N+1} / (1 - 1/2) = (1/2)^N &lt; 0,001 ⇔ 2^N &gt; 1000, sehingga N = 10 (2^{10} = 1024).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk deret geometri atau deret dengan ekor yang terikat langsung oleh rasio konstan r &lt; 1.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan rumus jumlah deret geometri (Bab 2) untuk analisis galat. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Estimating the Value of a Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah indeks antara pangkat N dan N+1 pada rumus sisa saat deret dimulai dari k = 1 versus k = 0.</p>

  </details>

  <details>
  <summary><h3>C. Taksiran deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Teorema Estimasi Deret Berganti Tanda untuk menaksir jumlah deret sekaligus mengapit nilai eksaknya di antara dua jumlah parsial berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Estimasi Deret Berganti Tanda: |R_N| = |S - S_N| ≤ b_{N+1}</li>
    <li>Tanda sisa R_N mengikuti tanda suku pertama yang dibuang (-1)^{N+2} b_{N+1}</li>
    <li>Pengapitan nilai eksak: S berada di antara S_N dan S_{N+1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∑ (-1)^{k+1} b_k memenuhi syarat Uji Kebergantian (b_k &gt; 0, monoton turun, dan lim b_k = 0), maka galat pemotongan setelah suku ke-N dibatasi oleh suku pertama yang diabaikan: |S - S_N| ≤ b_{N+1}. Lebih jauh, S selalu terletak di antara S_N dan S_{N+1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan syarat Uji Kebergantian terpenuhi. 2) Untuk galat &lt; ε, selesaikan b_{N+1} &lt; ε untuk mencari N minimum. 3) Hitung S_N dan gunakan interval antara S_N dan S_{N+1} untuk menuliskan rentang nilai S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ∑_{k=1}^{∞} (-1)^{k+1}/k! (yang nilainya 1 - 1/e), agar galat &lt; 0,005, kita butuh 1/(N+1)! &lt; 0,005 ⇔ (N+1)! &gt; 200. Karena 5! = 120 dan 6! = 720, pilih N = 5. Nilai S_5 = 1 - 1/2 + 1/6 - 1/24 + 1/120 = 19/30 ≈ 0,6333, dan nilai eksaknya terletak di antara S_5 dan S_6 = 0,6319. Latihan: Berapa banyak suku (mulai k = 1) dari ∑_{k=1}^{∞} (-1)^{k+1}/k³ yang dibutuhkan agar taksirannya akurat hingga galat &lt; 0,001? Kunci: Butuh 1/(N+1)³ &lt; 0,001 ⇔ (N+1)³ &gt; 1000 ⇔ N + 1 &gt; 10, jadi butuh N = 10 suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku apabila barisan b_k tidak monoton turun.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan Bab 13 menjadi metode estimasi nilai numerik yang sangat praktis. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan b_N alih-alih suku pertama yang dibuang b_{N+1} sebagai batas galat.</p>

  </details>

  <details>
  <summary><h3>D. Taksiran deret p lewat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan Batas Sisa Uji Integral untuk menaksir jumlah deret bersuku positif monoton turun serta memperketat hampiran lewat nilai rata-rata batas bawah dan atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan batas sisa integral: ∫_{N+1}^∞ f(x) dx ≤ R_N ≤ ∫_N^∞ f(x) dx</li>
    <li>Mengapit nilai S: S_N + ∫_{N+1}^∞ f(x) dx ≤ S ≤ S_N + ∫_N^∞ f(x) dx</li>
    <li>Taksiran titik tengah (midpoint) untuk memangkas galat separuhnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f(x) positif, kontinu, dan monoton turun pada [1, ∞) dengan a_k = f(k) serta ∑ a_k konvergen ke S, maka sisa R_N = S - S_N memenuhi ∫_{N+1}^{∞} f(x) dx ≤ R_N ≤ ∫_N^{∞} f(x) dx. Batas atas galat S_N sendiri adalah ∫_N^{∞} f(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung S_N secara langsung. 2) Evaluasi integral tak wajar I(N) = ∫_N^∞ f(x) dx dan I(N+1) = ∫_{N+1}^∞ f(x) dx. 3) Apit nilai S dalam selang [S_N + I(N+1), S_N + I(N)], atau ambil titik tengahnya S_N + (I(N) + I(N+1))/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∑_{k=1}^{∞} 1/k², S_4 = 1 + 1/4 + 1/9 + 1/16 ≈ 1,4236. Karena ∫_N^∞ x^{-2} dx = 1/N, maka 1,4236 + 1/5 ≤ S ≤ 1,4236 + 1/4, yakni 1,6236 ≤ S ≤ 1,6736 (nilai eksak π²/6 ≈ 1,6449). Nilai tengahnya memberi 1,6486 (galat hanya ~0,0037!). Latihan: Gunakan batas atas sisa Uji Integral untuk menentukan N terkecil agar S_N pada ∑_{k=1}^{∞} 1/k³ memiliki galat S - S_N ≤ 0,005! Kunci: ∫_N^∞ x^{-3} dx = 1/(2N²) ≤ 0,005 = 1/200 ⇔ N² ≥ 100, sehingga N = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku apabila fungsi f(x) memenuhi ketiga syarat Uji Integral.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 6 dan Bab 9 dari sekadar uji kualitatif menjadi alat taksiran kuantitatif. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Estimating the Value of a Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selang apit [S_N + I(N+1), S_N + I(N)] langsung berlaku tanpa menjumlahkan S_N, atau menukar batas integral bawah N dan N+1.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir konstanta yang dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran konstanta matematika terkenal seperti e, ln 2, dan π/4 menggunakan deret konvergen standar lengkap dengan verifikasi batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran konstanta e ≈ ∑_{k=0}^N 1/k! beserta batas sisanya</li>
    <li>Taksiran ln 2 = ∑_{k=1}^{∞} (-1)^{k+1}/k lewat deret harmonik berganti tanda</li>
    <li>Taksiran π/4 = ∑_{k=0}^{∞} (-1)^k/(2k+1) lewat deret Leibniz-Madhava</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbagai konstanta irasional klasik muncul sebagai jumlah deret tak hingga: e = ∑_{k=0}^{∞} 1/k!, ln 2 = ∑_{k=1}^{∞} (-1)^{k+1}/k, dan π/4 = ∑_{k=0}^{∞} (-1)^k/(2k + 1). Kecepatan konvergensi masing-masing sangat memengaruhi jumlah suku yang dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih representasi deret konstanta yang sesuai. 2) Hitung beberapa suku pertama S_N. 3) Gunakan batas galat (deret geometri untuk ekor 1/k!, atau Uji Kebergantian untuk ln 2 dan π/4) guna menjamin ketelitian digit desimalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung e dengan S_5 = 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 = 163/60 ≈ 2,7167. Sisa R_5 = 1/6!(1 + 1/7 + 1/(7·8) + ...) &lt; 1/6!(1 + 1/7 + 1/7² + ...) = (1/720)(7/6) = 7/4320 ≈ 0,00162, sehingga 2,7167 &lt; e &lt; 2,7183. Latihan: Gunakan deret ln 2 = ∑_{k=1}^{∞} (-1)^{k+1}/k dengan N = 4 suku untuk menaksir ln 2 dan tentukan batas galat maksimumnya! Kunci: S_4 = 1 - 1/2 + 1/3 - 1/4 = 7/12 ≈ 0,5833, dengan batas galat |R_4| ≤ b_5 = 1/5 = 0,2 (menunjukkan deret ini sangat lambat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan asal penurunan deret Taylor untuk e, ln 2, dan arctan(1); penurunan resminya dibahas pada Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi deret Buku 30 dengan aplikasi konstanta matematika menjelang Buku 32 dan Buku 33. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5 &amp; §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua deret konvergen sama cepatnya untuk menghitung konstanta hingga 4 desimal.</p>

  </details>

  <details>
  <summary><h3>F. Memilih deret yang paling cepat konvergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju konvergensi berbagai jenis deret (faktorial vs eksponensial vs aljabar) dan memanfaatkan percepatan konvergensi sederhana untuk efisiensi komputasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hierarki kecepatan konvergensi: 1/k! jauh lebih cepat daripada r^k, dan r^k jauh lebih cepat daripada 1/k^p</li>
    <li>Mengapa ∑ (-1)^k/(2k+1) butuh ~500 suku untuk 3 desimal, sedangkan ∑ 1/k! hanya butuh ~7 suku</li>
    <li>Strategi memilih identitas deret alternatif agar komputasi jauh lebih singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju pengecilan sisa R_N menentukan efisiensi komputasi: deret harmonik berganti tanda memiliki galat O(1/N) (sangat lambat), deret geometri memiliki galat O(r^N) (cepat), dan deret berfaktorial memiliki galat O(1/N!) (sangat cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan suku sisa R_N antar dua kandidat deret untuk konstanta yang sama. 2) Hitung jumlah suku N yang dibutuhkan untuk mencapai toleransi galat ε = 10^{-3} atau 10^{-4}. 3) Pilih deret dengan pertumbuhan penyebut tercepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung π dengan galat &lt; 0,001, deret Leibniz π = 4∑ (-1)^k/(2k+1) butuh 4/(2N+3) &lt; 0,001 ⇔ N ≈ 2000 suku. Sebaliknya, rumus Machin berbasis arctan(1/5) (yang sukunya berorde (1/5)^{2k+1}) hanya butuh sekitar 3 suku untuk galat yang sama! Latihan: Bandingkan jumlah suku N agar galat &lt; 0,001 antara deret ∑_{k=1}^{∞} (-1)^{k+1}/k dan deret ∑_{k=1}^{∞} (-1)^{k+1}/(k · 2^k). Kunci: Deret pertama butuh 1/(N+1) &lt; 0,001 ⇔ N = 1000 suku; deret kedua butuh 1/((N+1)2^{N+1}) &lt; 0,001 ⇔ N = 7 suku (karena 8·2^8 = 2048 &gt; 1000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode percepatan deret lanjutan seperti transformasi Euler atau ekstrapolasi Richardson (dibahas di Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kesadaran efisiensi numerik sebagai jembatan ke Buku 33 (Aproksimasi Numerik). Sumber: Burden &amp; Faires, Numerical Analysis, 9th ed. (2011), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pemotongan deret lambat seperti ∑ 1/k² secara langsung untuk ketelitian 6 desimal (yang membutuhkan sejuta suku).</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menentukan Kekonvergenan Berbagai Deret</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan tujuh studi kasus terpadu yang mensimulasikan soal-soal kompleks nyata pada deret tak hingga serta membimbing penyusunan laporan analisis deret yang lengkap.</p>

  <details>
  <summary><h3>A. Kasus deret rasional berpangkat campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani deret dengan suku berbentuk kombinasi pangkat bulat, pecahan, dan konstanta aditif secara teliti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku dominan pada pembilang dan penyebut campuran</li>
    <li>Pengujian via Uji Banding Batas dengan deret-p yang tepat</li>
    <li>Pengecekan khusus kasus p = 1 yang sering tersamar oleh bentuk akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret rasional berpangkat campuran, pangkat efektif p = d_Q - d_P langsung menentukan sifat deret; pembuktian formalnya diselesaikan melalui Uji Banding Batas terhadap 1/k^p agar konstanta tambahan di penyebut tidak mengganggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan pangkat tertinggi k di pembilang dan penyebut. 2) Hitung selisih pangkat efektif p. 3) Gunakan Uji Banding Batas terhadap ∑ 1/k^p dan evaluasi limit rasionya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (k^{1/3} + 5) / (k^{4/3} + √k + 1). Derajat efektif pembilang 1/3, penyebut 4/3, selisihnya p = 4/3 - 1/3 = 1! Dengan Uji Banding Batas terhadap ∑ 1/k, limit rasionya = 1 &gt; 0, sehingga deret divergen. Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} (2k^{1/2} + 3) / (k² + k^{3/2} + 7). Kunci: Derajat efektif pembilang 1/2, penyebut 2, selisih p = 3/2 &gt; 1. Uji Banding Batas dengan ∑ 1/k^{3/2} memberi limit = 2 &gt; 0, sehingga deret konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada suku aljabar positif tanpa parameter variabel bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ketelitian analisis pangkat campuran dari Bab 8 dan Bab 9. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku akar kedua atau salah mengurangi eksponen pecahan sehingga menyangka p &gt; 1 padahal p = 1.</p>

  </details>

  <details>
  <summary><h3>B. Kasus deret berfaktorial dan berpangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan deret kompleks yang menggabungkan faktorial ganda/berlipat, eksponensial, dan bentuk k^k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi aljabar memecah (2k)! atau (3k)! pada Uji Rasio</li>
    <li>Kombinasi bentuk k^k dan k! yang memunculkan konstanta e</li>
    <li>Menangani suku campuran eksponensial di pembilang dan penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret yang memadukan faktorial (ak)! dan bentuk pangkat k^k, Uji Rasio menghasilkan faktor polinomial dalam k serta bentuk (1 + 1/k)^k → e; perbandingan hasil limit L terhadap 1 memberikan putusan konvergen mutlak atau divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan Uji Rasio dan uraikan (a(k+1))! menjadi hasil kali beberapa faktor di atas (ak)!. 2) Kelompokkan faktor pangkat eksponensial c^{k+1}/c^k = c. 3) Sederhanakan bentuk (k/(k+1))^k → 1/e lalu tentukan L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (3^k · k!) / (k + 1)^k. Pada Uji Rasio: |a_{k+1}/a_k| = 3 · (k+1) · (k+1)^k / (k+2)^{k+1} = 3 · ((k+1)/(k+2))^k = 3 / (1 + 1/(k+1))^k → 3/e ≈ 1,1036 &gt; 1, sehingga deret divergen. Latihan: Ujilah kekonvergenan ∑_{k=1}^{∞} (2^k · (k!)²) / (2k + 1)!. Kunci: |a_{k+1}/a_k| = 2(k+1)² / ((2k+3)(2k+2)) = (k+1)/(2k+3) → 1/2 &lt; 1, sehingga deret konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus kritis di mana L = 1 pada rasio faktorial seperti deret hipergeometrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Uji Rasio tingkat lanjut dari Bab 10. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Ratio Test.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru menulis ((k+1)!)/(k!) menjadi k atau lupa menjabarkan (2(k+1)+1)! = (2k+3)!.</p>

  </details>

  <details>
  <summary><h3>C. Kasus deret berganti tanda berpangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis konvergensi mutlak versus konvergensi bersyarat pada deret berganti tanda yang memuat akar dan pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tiga kondisi pada ∑ (-1)^k / (k^p + c)</li>
    <li>Menentukan rentang parameter p agar konvergen mutlak, konvergen bersyarat, atau divergen</li>
    <li>Pembuktian kemonotonan b_k pada fungsi berpangkat pecahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret keluarga ∑_{k=1}^{∞} (-1)^k / k^p: deret konvergen mutlak jika p &gt; 1, konvergen bersyarat jika 0 &lt; p ≤ 1, dan divergen jika p ≤ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa terlebih dahulu kasus nilai mutlak ∑ |a_k| memakai Uji Deret-p atau Uji Banding Batas. 2) Jika divergen (0 &lt; p ≤ 1), buktikan b_{k+1} ≤ b_k dan lim b_k = 0 untuk menyimpulkan konvergen bersyarat. 3) Jika p ≤ 0, nyatakan divergen via Uji Divergensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan status ∑_{k=1}^{∞} (-1)^k · (k^{1/3}) / (k + 2). Nilai mutlaknya berperilaku seperti 1/k^{2/3} (p = 2/3 ≤ 1, sehingga ∑ |a_k| divergen). Selanjutnya, f(x) = x^{1/3}/(x+2) memiliki f'(x) = (2 - 2x)/(3x^{2/3}(x+2)²) &lt; 0 untuk x &gt; 1 dan lim b_k = 0. Maka deret konvergen bersyarat. Latihan: Untuk nilai p berapa saja deret ∑_{k=1}^{∞} (-1)^{k+1} / (k^p + √k) konvergen mutlak, dan untuk nilai p berapa ia konvergen bersyarat? Kunci: Untuk k besar penyebut didominasi oleh k^{max(p, 1/2)}. Jadi deret konvergen mutlak jika p &gt; 1, dan konvergen bersyarat untuk semua p ≤ 1 (karena untuk p ≤ 1/2 penyebut didominasi √k sehingga p_efektif = 1/2 ∈ (0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk parameter real p pada deret pangkat pecahan bertanda alternatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 9, Bab 13, dan Bab 14 dalam analisis parametrik. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika p ≤ 0 pada kasus umum penyebut k^p + √k deret langsung divergen tanpa memperhatikan suku √k yang masih menahan penyebut menuju ∞.</p>

  </details>

  <details>
  <summary><h3>D. Kasus deret trigonometri dengan faktor berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konvergensi mutlak deret yang memuat suku sin(k), cos(k), atau (-1)^k cos(k) dengan kombinasi ketaksamaan dan sifat periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan |sin(k)| ≤ 1 dan |cos(k)| ≤ 1 pada pembilang</li>
    <li>Menangani bentuk trigonometri berargumen kecil seperti sin(1/k) dan 1 - cos(1/k)</li>
    <li>Memisahkan kasus yang bisa diselesaikan lewat Uji Banding Nilai Mutlak dari kasus divergensi osilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret trigonometri bertanda campuran seperti ∑ cos(k)/k^p untuk p &gt; 1 mudah dibuktikan konvergen mutlak lewat |cos(k)/k^p| ≤ 1/k^p. Sementara bentuk argumen mengecil seperti 1 - cos(1/k) dianalisis dengan limit baku (1 - cos u)/u² → 1/2 saat u → 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika argumen trigonometri tumbuh (seperti cos k), pasangkan nilai mutlak |cos k| ≤ 1 dan bandingkan terhadap ekor konvergen. 2) Jika argumen menuju 0 (seperti sin(1/k) atau 1 - cos(1/k)), gunakan Uji Banding Batas dengan pendekatan Taylor orde awal (sin u ~ u, 1 - cos u ~ u²/2). 3) Jika suku tidak menuju 0 (misal cos(k)), gunakan Uji Divergensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ujilah ∑_{k=1}^{∞} (1 - cos(1/k)). Karena suku-sukunya positif (1 - cos(1/k) &gt; 0) dan lim_{k→∞} (1 - cos(1/k)) / (1/k²) = 1/2 &gt; 0, maka menurut Uji Banding Batas terhadap ∑ 1/k² (konvergen), deret ini konvergen. Latihan: Tentukan status kekonvergenan ∑_{k=1}^{∞} (sin(k) + (-1)^k) / k^{3/2}. Kunci: Ambil nilai mutlak: |(sin(k) + (-1)^k) / k^{3/2}| ≤ 2 / k^{3/2}. Karena ∑ 2/k^{3/2} konvergen (p = 3/2 &gt; 1), menurut Uji Perbandingan Nilai Mutlak deret konvergen mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus kritis p = 1 pada ∑ sin(k)/k atau ∑ cos(k)/k berada di luar cakupan uji dasar Buku 30 (memerlukan Uji Dirichlet pada analisis lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan limit trigonometri kalkulus diferensial dengan uji deret Bab 8 dan Bab 15. Sumber: Stewart, Calculus: Early Transcendentals, 8th ed. (2016), §11.4 &amp; §11.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sin(k) atau cos(k) bernilai 0 atau menuju 0 saat k → ∞.</p>

  </details>

  <details>
  <summary><h3>E. Kasus taksiran jumlah dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan studi kasus estimasi jumlah deret hingga ketelitian desimal tertentu menggunakan kombinasi batas integral atau deret berganti tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan batas sisa terbaik sesuai sifat tanda suku deret</li>
    <li>Menghitung S_N secara presisi dan melaporkan rentang apit nilai eksak</li>
    <li>Memverifikasi bahwa galat total masih di bawah toleransi ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menaksir jumlah S suatu deret konvergen hingga galat kurang dari ε, langkah kunci adalah memilih batas sisa teoretis yang paling ketat (b_{N+1} untuk deret berganti tanda, atau ∫_N^∞ f(x) dx untuk deret positif monoton turun) guna menentukan N minimal sebelum menjumlahkan S_N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan deret konvergen dan identifikasi jenis batas sisanya. 2) Selesaikan pertidaksamaan batas sisa &lt; ε untuk menemukan N. 3) Hitung S_N secara teliti. 4) Laporkan nilai hampiran S ≈ S_N beserta selang keyakinan [S_N - ε, S_N + ε] atau batas apit eksaknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Taksirlah ∑_{k=1}^{∞} (-1)^{k+1} / (k² · 2^k) dengan galat kurang dari 0,002. Karena deret berganti tanda dan b_k = 1/(k² · 2^k) turun ke 0, butuh b_{N+1} &lt; 0,002. Cek k = 5: b_5 = 1/(25·32) = 1/800 = 0,00125 &lt; 0,002. Jadi cukup N = 4 suku: S_4 = 1/2 - 1/16 + 1/72 - 1/256 = 0,5 - 0,0625 + 0,01389 - 0,00391 = 0,44748, dengan galat ≤ 0,00125. Latihan: Berapa nilai N terkecil agar S_N menghampiri ∑_{k=1}^{∞} 1/k⁴ dengan galat kurang dari 0,001 menggunakan batas atas Uji Integral? Kunci: ∫_N^∞ x^{-4} dx = 1/(3N³) &lt; 0,001 ⇔ 3N³ &gt; 1000 ⇔ N³ &gt; 333,33, sehingga N = 7 (karena 7³ = 343).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan toleransi analitik; pembulatan angka desimal pada penghitungan S_N diasumsikan dijaga minimal dua digit lebih presisi dari ε.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan seluruh teknik Bab 19 pada kasus numerik nyata. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), §5.3 &amp; §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan suku-suku dalam S_N terlalu dini sehingga galat pembulatan menumpuk melebihi ε.</p>

  </details>

  <details>
  <summary><h3>F. Kasus deret yang menuntut dua uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani deret yang memerlukan rangkaian dua uji berurutan (misalnya Uji Nilai Mutlak diikuti Uji Rasio, atau Uji Integral diikuti Uji Perbandingan) agar kesimpulannya sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus klasik: uji |a_k| dulu lalu Uji Kebergantian (konvergensi bersyarat)</li>
    <li>Kasus campuran: penyederhanaan dengan Uji Banding sebelum Uji Integral atau Rasio</li>
    <li>Kasus L = 1 pada deret fungsi yang menuntut dua uji berbeda di kedua titik ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak deret tidak dapat dituntaskan oleh satu uji tunggal; misalnya, menentukan klasifikasi lengkap deret berganti tanda selalu menuntut minimal dua uji (satu uji pada ∑ |a_k| dan satu uji kebergantian pada ∑ a_k), sedangkan pada deret fungsi uji ujung selang sering membutuhkan kombinasi dua uji berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah masalah menjadi sub-tujuan berurutan (misal: cek konvergensi mutlak dulu, baru cek bersyarat; atau sederhanakan ekor dulu, baru pakai uji khusus). 2) Pastikan output dari uji pertama menjadi dasar yang sah bagi uji kedua. 3) Gabungkan hasil kedua uji dalam satu kesimpulan utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klasifikasikan ∑_{k=2}^{∞} (-1)^k / (k · ln k). Uji 1 (Nilai Mutlak via Uji Integral): ∫_2^∞ 1/(x ln x) dx = ∞, sehingga ∑ |a_k| divergen (tidak konvergen mutlak). Uji 2 (Uji Kebergantian): b_k = 1/(k ln k) positif, turun untuk k ≥ 2, dan lim b_k = 0, sehingga deret konvergen. Gabungan: deret konvergen bersyarat. Latihan: Tentukan selang kekonvergenan ∑_{k=2}^{∞} (x^k) / (k (ln k)²) dan sebutkan uji apa saja yang dipakai di setiap tahap! Kunci: Tahap 1 (Uji Rasio): L(x) = |x| &lt; 1 memberi (-1, 1). Tahap 2 (Titik batas x = 1): ∑ 1/(k(ln k)²) konvergen via Uji Integral (∫ 1/(x(ln x)²) dx = -1/ln x berhingga). Tahap 3 (Titik batas x = -1): konvergen mutlak via hasil Tahap 2. Selang kekonvergenan: [-1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian dua hingga tiga uji dalam kerangka kalkulus standar tanpa melibatkan uji tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersatukan seluruh peta keputusan Bab 12 dan teknik Bab 13-18. Sumber: Dawkins, Paul's Online Math Notes, Calculus II (2022), Strategy for Series.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah uji pertama gagal atau hanya memeriksa satu titik ujung pada analisis selang.</p>

  </details>

  <details>
  <summary><h3>G. Menyusun laporan analisis deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum hasil investigasi sebuah deret tak hingga ke dalam laporan analisis sistematis yang mencakup klasifikasi, bukti uji, dan taksiran nilai bila konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format baku laporan analisis deret: Identifikasi, Uji Awal, Bukti Konvergensi, Klasifikasi, dan Estimasi</li>
    <li>Menyajikan verifikasi hipotesis secara transparan dan dapat diperiksa ulang</li>
    <li>Penulisan kesimpulan akhir yang bebas ambiguitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis deret yang lengkap memuat lima komponen baku: (1) penulisan notasi sigma dan syarat domain/indeks, (2) penyaringan Uji Divergensi, (3) bukti utama dengan verifikasi penuh seluruh syarat uji, (4) klasifikasi akhir (konvergen mutlak, konvergen bersyarat, atau divergen), serta (5) rumus jumlah eksak atau taksiran S_N beserta batas galatnya jika konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis ulang deret dan identifikasi tipe sukunya (positif, berganti tanda, berparameter). 2) Lakukan pemeriksaan Uji Divergensi. 3) Jalankan uji penentu beserta seluruh syaratnya. 4) Tetapkan status final secara tegas dan tambahkan estimasi jumlah bila relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan untuk ∑_{k=1}^{∞} (-1)^{k+1} / 2^k: (1) Tipe: deret geometri berganti tanda, a = 1/2, r = -1/2. (2) Uji Divergensi: lim (-1)^{k+1}/2^k = 0 (lolos saringan awal). (3) Uji Mutlak: ∑ 1/2^k konvergen karena geometri |r| = 1/2 &lt; 1. (4) Klasifikasi: konvergen mutlak. (5) Nilai eksak: S = (1/2)/(1 - (-1/2)) = 1/3. Latihan: Susunlah lima komponen laporan analisis lengkap untuk deret ∑_{k=1}^{∞} (-1)^{k+1} / (k² + 1) (cukup taksir S_3 dengan batas galatnya untuk komponen 5). Kunci: (1) Deret berganti tanda, suku umum b_k = 1/(k²+1). (2) lim b_k = 0 (lolos saringan). (3) Uji Mutlak: ∑ 1/(k²+1) ≤ ∑ 1/k² konvergen (Uji Perbandingan). (4) Klasifikasi: konvergen mutlak. (5) Taksiran S_3 = 1/2 - 1/5 + 1/10 = 0,4 dengan batas galat |R_3| ≤ b_4 = 1/17 ≈ 0,0588.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 30 pada analisis deret bilangan dan pengantar deret fungsi sebelum melangkah ke deret pangkat di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak sintesis seluruh Buku 30 (Bab 1-19) dan bekal metode kerja menuju Buku 31-34. Sumber: Strang &amp; Herman, Calculus Volume 2, OpenStax (2016), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan kesimpulan konvergensi tanpa bukti uji atau melupakan klasifikasi mutlak vs bersyarat pada deret bertanda campuran.</p>

  </details>

</details>
